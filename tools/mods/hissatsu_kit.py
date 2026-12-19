"""Building blocks for new hissatsu: pac files, joint maths and leg IK, camera rigs, billboards and banner lettering."""

import json
import math
import shutil
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))

from nitro import api, author  # noqa: E402

DATA = ROOT / "files" / "data_iz"
IDENTITY = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]


# ---------------------------------------------------------------- easing and vectors

def clamp01(u):
    return max(0.0, min(1.0, u))


def smooth(u):
    return author.smooth(clamp01(u))


def ease_out(u, p=3):
    return 1 - (1 - clamp01(u)) ** p


def ease_in(u, p=2):
    return clamp01(u) ** p


def span(f, start, end):
    return clamp01((f - start) / (end - start))


def lerp(a, b, u):
    return a + (b - a) * u


def lerp3(a, b, u):
    return [x + (y - x) * u for x, y in zip(a, b)]


def add3(a, b):
    return [x + y for x, y in zip(a, b)]


def sub3(a, b):
    return [x - y for x, y in zip(a, b)]


def scale3(a, k):
    return [x * k for x in a]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(v, w):
    return [v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0]]


def unit(v):
    length = math.sqrt(dot(v, v)) or 1.0
    return [x / length for x in v]


def apply3(v, m):
    """Row vector times a row-major 3x3 matrix, the engine's convention."""
    return [v[0] * m[j] + v[1] * m[3 + j] + v[2] * m[6 + j] for j in range(3)]


def transpose(m):
    return [m[j * 3 + i] for i in range(3) for j in range(3)]


def basis(x, y, z):
    """Rotation whose rows are the local axes expressed in the parent frame."""
    return list(x) + list(y) + list(z)


def yaw(degrees):
    return author.euler([0, degrees, 0])


def blend_rotation(a, b, u):
    x = unit(lerp3(a[:3], b[:3], u))
    z = unit(cross(x, lerp3(a[3:6], b[3:6], u)))
    return x + cross(z, x) + z


def shake(f, beat, amplitude, decay=1.4, length=6):
    if f < beat or f > beat + length:
        return [0.0, 0.0, 0.0]
    k = amplitude * math.exp(-(f - beat) / decay)
    return [k * math.sin(f * 7.3), k * math.cos(f * 5.1), k * math.sin(f * 3.7) * 0.5]


def pulse(f, beat, rise, fall):
    """0..1..0 envelope peaking at beat."""
    if f < beat - rise or f > beat + fall:
        return 0.0
    if f <= beat:
        return smooth((f - beat + rise) / rise) if rise else 1.0
    return 1.0 - smooth((f - beat) / fall)


# ---------------------------------------------------------------- poses and IK

def pose_track(keys, frames):
    """Per-frame Euler triples from [(frame, [x, y, z])] keys; velocity carries through keys that keep direction."""
    values = author.track(keys, frames)
    for i in range(1, len(keys) - 1):
        start, before = keys[i - 1]
        frame, angles = keys[i]
        end, after = keys[i + 1]
        for k, angle in enumerate(angles):
            incoming = (angle - before[k]) / (frame - start)
            outgoing = (after[k] - angle) / (end - frame)
            if incoming * outgoing <= 0:
                continue
            slope = 2 * incoming * outgoing / (incoming + outgoing)
            for f in range(start + 1, min(end, frames)):
                reach = frame - start if f < frame else end - frame
                values[f][k] += slope * (f - frame) * (1 - abs(f - frame) / reach) ** 2
    return values


def world_point(joints, chain, f, point=(0.0, 0.0, 0.0)):
    """Position of a point given in the last joint's frame, through the chain listed child first up to the root."""
    p = list(point)
    for name in chain:
        joint = joints[name]
        p = add3(apply3(p, joint["r"][f]), joint["t"][f])
    return p


def place_foot(joints, side, f, target, weight=1.0, foot_frame=None):
    """Two-bone IK: put the ankle of leg `side` at `target` (root-local). The foot keeps its root-space orientation,
    or takes `foot_frame` (a root-space rotation)."""
    waist = joints["waist"]
    thigh, shin, foot = (joints[part + side] for part in ("leg1", "leg2", "leg3"))
    hip = add3(apply3(thigh["t"][f], waist["r"][f]), waist["t"][f])
    x, y, z = sub3(target, hip)
    upper, lower = -shin["t"][f][1], -foot["t"][f][1]
    reach = min(math.sqrt(x * x + y * y + z * z), (upper + lower) * 0.9995)
    cosine = (reach ** 2 - upper ** 2 - lower ** 2) / (2 * upper * lower)
    bend = math.acos(max(-1.0, min(1.0, cosine)))
    pitch = -math.atan2(z, math.hypot(x, y)) - math.atan2(lower * math.sin(bend), upper + lower * math.cos(bend))
    turn = math.atan2(x, -y)
    upper_rotation = author.euler([math.degrees(pitch), 0, math.degrees(turn)])
    knee = author.euler([math.degrees(bend), 0, 0])
    hip_rotation = author.mul3(upper_rotation, transpose(waist["r"][f]))
    shin_frame = author.mul3(knee, upper_rotation)
    foot_rotation = author.mul3(foot_frame, transpose(shin_frame)) if foot_frame is not None else transpose(shin_frame)
    for joint, rotation in ((thigh, hip_rotation), (shin, knee), (foot, foot_rotation)):
        joint["r"][f] = blend_rotation(joint["r"][f], rotation, weight) if weight < 1 else rotation


def leg_frames(joints, side, f):
    """Root-space rotations of the thigh and shin of leg `side`."""
    thigh = author.mul3(joints["leg1" + side]["r"][f], joints["waist"]["r"][f])
    return thigh, author.mul3(joints["leg2" + side]["r"][f], thigh)


def pointed_foot(shin_down, facing, point_degrees):
    """Foot rotation for a shin pointing `shin_down`: the top of the foot turns toward `facing` and the toes point
    `point_degrees` from the neutral right angle toward the shin line."""
    s = unit(shin_down)
    p = unit(sub3(facing, scale3(s, dot(facing, s))))
    a = math.radians(point_degrees)
    toes = add3(scale3(p, math.cos(a)), scale3(s, math.sin(a)))
    top = add3(scale3(s, -math.cos(a)), scale3(p, math.sin(a)))
    return basis(cross(top, toes), top, toes)


# ---------------------------------------------------------------- cameras and billboards

def camera_nsbca(rig_nodes, cuts, camera_at, roll_degrees):
    """cuts: [(clip, start, end)]; each cut gets one extra frame continuing its last camera move (the camera clips
    are padded), so the camera does not freeze while the objects play out their final frame."""
    shots = []
    for _, start, end in cuts:
        cut = [(*camera_at(f), math.radians(roll_degrees(f))) for f in range(start, end)]
        (eye, target, roll), (eye0, target0, _) = cut[-1], cut[-2] if len(cut) > 1 else cut[-1]
        cut.append((add3(eye, sub3(eye, eye0)), add3(target, sub3(target, target0)), roll))
        shots.extend(cut)
    frames = len(shots)
    joints = []
    for node in rig_nodes:
        if node["name"] == "eye":
            t = [eye for eye, _, _ in shots]
        elif node["name"] == "lookat":
            t = [target for _, target, _ in shots]
        elif node["name"] == "roll":
            t = [[math.sin(a), math.cos(a), 0] for _, _, a in shots]
        else:
            t = [node["t"]] * frames
        joints.append({"t": t, "r": [node["r"]] * frames})
    return author.build_nsbca("cmr", frames, joints)


def billboard(position, eye, spin=0.0, up=(0.0, 1.0, 0.0)):
    """Rotation turning a quad in the local XY plane (front +Z) to face the eye, spun by `spin` degrees."""
    z = unit(sub3(eye, position))
    x = unit(cross(list(up), z))
    if abs(dot(x, x) - 1) > 1e-3:
        x = [1.0, 0.0, 0.0]
    y = cross(z, x)
    a = math.radians(spin)
    c, s = math.cos(a), math.sin(a)
    return basis(add3(scale3(x, c), scale3(y, s)), add3(scale3(y, c), scale3(x, -s)), z)


def ribbon(origin, end, eye):
    """Rotation for a strip along local +Y from origin to end, turned about its axis to face the eye."""
    axis = unit(sub3(end, origin))
    across = unit(cross(axis, sub3(eye, origin)))
    return basis(across, axis, cross(across, axis))


def aim(direction, up=(0.0, 1.0, 0.0)):
    """Rotation turning local +Z to `direction`."""
    z = unit(direction)
    x = unit(cross(list(up), z))
    return basis(x, cross(z, x), z)


# ---------------------------------------------------------------- files

def write_pac(directory: Path, slots):
    if directory.exists():
        shutil.rmtree(directory)
    directory.mkdir(parents=True)
    for name, data in slots:
        (directory / name).write_bytes(data)


def add_pack_entries(pack_json: Path, entries):
    doc = json.loads(pack_json.read_text(encoding="utf-8"))
    key = "code" if "code" in doc["entries"][0] else "name"
    files = {e["file"] for e in entries}
    doc["entries"] = [e for e in doc["entries"] if e["file"] not in files] + entries
    if key == "code":
        doc["entries"].sort(key=lambda e: e["code"])
    pack_json.write_text(json.dumps(doc, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")


def node_list(rel):
    return api.model_json(rel)["nodes"]


def clip_table(ranges, speed):
    return author.build_ctb([(name, start, end, speed) for name, start, end in ranges])


# ---------------------------------------------------------------- 4bpp PNGs and banner lettering

def write_png(path: Path, width, height, indices, palette):
    rows = b"".join(b"\0" + bytes((indices[y * width + x] << 4) | indices[y * width + x + 1] for x in range(0, width, 2))
                    for y in range(height))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    plte = b"".join(bytes(c) for c in palette)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 4, 3, 0, 0, 0))
                     + chunk(b"PLTE", plte) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


def read_png(path: Path):
    """Indexed PNG -> (width, height, rows of palette indices, palette)."""
    data = path.read_bytes()
    pos, idat, palette = 8, b"", []
    while pos < len(data):
        size, kind = struct.unpack(">I4s", data[pos : pos + 8])
        body = data[pos + 8 : pos + 8 + size]
        if kind == b"IHDR":
            width, height, depth = struct.unpack(">IIB", body[:9])
        elif kind == b"PLTE":
            palette = [tuple(body[i : i + 3]) for i in range(0, size, 3)]
        elif kind == b"IDAT":
            idat += body
        pos += 12 + size
    raw = zlib.decompress(idat)
    stride = (width * depth + 7) // 8
    rows, prev, at = [], bytearray(stride), 0
    for _ in range(height):
        kind, line = raw[at], bytearray(raw[at + 1 : at + 1 + stride])
        at += 1 + stride
        for x in range(stride):
            a, b, c = (line[x - 1] if x else 0), prev[x], (prev[x - 1] if x else 0)
            if kind == 1:
                line[x] = (line[x] + a) & 255
            elif kind == 2:
                line[x] = (line[x] + b) & 255
            elif kind == 3:
                line[x] = (line[x] + (a + b) // 2) & 255
            elif kind == 4:
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        if depth == 8:
            rows.append(list(line[:width]))
        else:
            rows.append([(line[x >> 1] >> (0 if x & 1 else 4)) & 15 for x in range(width)])
        prev = line
    return width, height, rows, palette


# ---------------------------------------------------------------- hissatsu name lettering

BANNER_INK, BANNER_OUTLINE = {15, 2, 3}, 1
PLATE_INK, PLATE_OUTLINE, PLATE_SHADOW, PLATE_MARK = {9}, 15, 7, 5
SQUARE5 = [(dx, dy) for dx in range(-2, 3) for dy in range(-2, 3)]


def ink_components(rows, ink):
    """8-connected components of the ink pixels: [{(x, y): index}]."""
    height, width = len(rows), len(rows[0])
    seen, out = set(), []
    for y in range(height):
        for x in range(width):
            if rows[y][x] not in ink or (x, y) in seen:
                continue
            stack, component = [(x, y)], {}
            seen.add((x, y))
            while stack:
                px, py = stack.pop()
                component[(px, py)] = rows[py][px]
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        q = (px + dx, py + dy)
                        if 0 <= q[0] < width and 0 <= q[1] < height and q not in seen and rows[q[1]][q[0]] in ink:
                            seen.add(q)
                            stack.append(q)
            out.append(component)
    return out


def cut_glyph(path: Path, ink, x0, x1):
    """Ink pixels of the components whose centre lies in columns x0..x1, shifted to start at column 0."""
    _, _, rows, _ = read_png(path)
    pixels = {}
    for component in ink_components(rows, ink):
        centre = sum(x for x, _ in component) / len(component)
        if x0 <= centre < x1:
            pixels.update(component)
    left = min(x for x, _ in pixels)
    return {(x - left, y): v for (x, y), v in pixels.items()}


def lay_out(glyphs, gaps, start):
    placed, x = {}, start
    for i, glyph in enumerate(glyphs):
        placed.update({(gx + x, gy): v for (gx, gy), v in glyph.items()})
        x += max(gx for gx, _ in glyph) + 1 + (gaps[i] if i < len(gaps) else 0)
    return placed, x


def letter(width, height, ink, layers):
    """layers: [(offsets, index)] drawn first to last around the ink, then the ink on top."""
    pixels = [0] * (width * height)
    for offsets, index in layers:
        for (x, y) in ink:
            for dx, dy in offsets:
                if 0 <= x + dx < width and 0 <= y + dy < height:
                    pixels[(y + dy) * width + x + dx] = index
    for (x, y), v in ink.items():
        if 0 <= x < width and 0 <= y < height:
            pixels[y * width + x] = v
    return pixels


def banner_png(out: Path, template: Path, glyphs, gaps, cell=160):
    """Cut-scene name banner (mbv_c): the game's white lettering with a 5x5 black outline, centred in the shown cell."""
    width, height, _, palette = read_png(template)
    _, end = lay_out(glyphs, gaps, 0)
    ink, _ = lay_out(glyphs, gaps, (cell - end) // 2)
    write_png(out, width, height, letter(width, height, ink, [(SQUARE5, BANNER_OUTLINE)]), palette)


def plate_png(out: Path, template: Path, glyphs, gaps, start=9, mark=None):
    """Hissatsu list plate (mbd_c): red lettering, 5x5 white outline, grey shadow; `mark` adds the shoot-block B."""
    width, height, _, palette = read_png(template)
    ink, end = lay_out(glyphs, gaps, start)
    pixels = letter(width, height, ink, [(SQUARE5, PLATE_OUTLINE), ([(1, 0), (0, 1), (1, 1)], PLATE_SHADOW)])
    if mark:
        shift = end + 1 - min(x for x, _ in mark)
        moved = {(x + shift, y): v for (x, y), v in mark.items()}
        for (x, y) in moved:
            for dx, dy in [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]:
                if 0 <= x + dx < width and 0 <= y + dy < height and pixels[(y + dy) * width + x + dx] == 0:
                    pixels[(y + dy) * width + x + dx] = PLATE_OUTLINE
        for (x, y), v in moved.items():
            pixels[y * width + x] = v
    write_png(out, width, height, pixels, palette)


# ---------------------------------------------------------------- sound cues

def cue_bank(source, bank, notes, source_bank="3D_034"):
    """A sound bank whose sequences 1..n each play one note (key, velocity) on the source bank's instrument."""
    sed_start, _, wave_start, wave_size = struct.unpack_from("<4I", source)
    sed = source[sed_start:wave_start]
    track = struct.unpack_from("<H", sed, 64 + 2 * 415)[0]
    if sed[track + 48:track + 52] != b"trk " or sed[-16:-12] != b"eoc ":
        raise ValueError(f"unexpected {source_bank} sound bank")
    count = len(notes) + 1
    cues = bytearray(sed[:64]) + bytearray((2 * count + 15) & ~15)
    struct.pack_into("<H", cues, 48, count)
    for index, (key, velocity) in enumerate(notes, 1):
        struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
        header = bytearray(sed[track:track + 64])
        payload = sed[track + 64:track + 78] + bytes([key // 12, velocity, 0x60 + key % 12, 180, 0x92, 180]) + b"\x98" * 4
        struct.pack_into("<I", header, 60, len(payload))
        cues += header + payload + sed[-16:]
    struct.pack_into("<I", cues, 8, len(cues))
    waves = source[wave_start:wave_start + wave_size]
    header = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves))
    return header + (cues + waves).replace(f"{source_bank}.".encode(), f"{bank}.".encode())


def install_cue_bank(bank, notes, source_bank="3D_034"):
    """Adds (or updates in place) the bank `bank` in sound.pkb/pkh."""
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    offset, size, _ = entries[zlib.crc32(f"{source_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())
    with pkb.open("r+b") as archive:
        archive.seek(offset)
        data = cue_bank(archive.read(size), bank, notes, source_bank)
        if key in entries:
            offset, size, _ = entries[key]
            archive.seek(offset)
            existing = archive.read(size)
            if existing == data:
                return
            if existing[48:48 + len(bank) + 4] != f"{bank}.SED".encode():
                raise ValueError(f"sound bank name {bank} already used")
            if size == len(data):
                archive.seek(offset)
                archive.write(data)
                return
        offset = archive.seek(0, 2)
        archive.write(data)
        archive.write(bytes(-len(data) % 16))
    entries[key] = (offset, len(data), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))
