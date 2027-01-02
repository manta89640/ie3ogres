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

from hissatsu_fill import budget_effect  # noqa: E402
from hissatsu_visibility import gate_draws  # noqa: E402,F401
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


def shake_dual(f, beat, eye_amp, lookat_amp=None, decay=1.8, length=8):
    """Synchronized dual-channel (eye_delta, lookat_delta) camera shake for vanilla-grade impact punch."""
    if f < beat or f > beat + length:
        return [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
    if lookat_amp is None:
        lookat_amp = eye_amp * 0.65
    dt = f - beat
    ke = eye_amp * math.exp(-dt / decay)
    kl = lookat_amp * math.exp(-dt / decay)
    eye_d = [ke * math.sin(f * 7.3 + 0.4), ke * math.cos(f * 5.7), ke * math.sin(f * 4.1) * 0.45]
    look_d = [kl * math.cos(f * 6.9), kl * math.sin(f * 8.3 + 0.7), kl * math.cos(f * 3.9) * 0.35]
    return eye_d, look_d


def crest_ball_scale(t, contact, release):
    press = smooth(span(t, contact, contact + .07)) * (1 - smooth(span(t, release - .07, release)))
    snap = pulse(t, release + .05, .05, .14)
    depth = 1 - .09 * press + .12 * snap
    width = 1 / math.sqrt(depth)
    return [width, width, depth]


def ball_impact_scale(t, hit_t, squash=1.65, stretch=1.45, hold=0.14, launch_dur=0.22, axis="z"):
    """Volume-preserving ball squash-on-contact transitioning into flight elongation along `axis`."""
    if t < hit_t - 0.03:
        return [1.0, 1.0, 1.0]
    if t < hit_t + hold:
        u = clamp01((t - (hit_t - 0.03)) / (hold + 0.03))
        env = math.sin(u * math.pi)
        along = lerp(1.0, 1.0 / (squash ** 0.67), env)
        perp = 1.0 / math.sqrt(max(0.25, along))
    elif t < hit_t + hold + launch_dur:
        u = clamp01((t - (hit_t + hold)) / launch_dur)
        env = math.sin(u * math.pi)
        along = lerp(1.0, stretch ** 0.67, env)
        perp = 1.0 / math.sqrt(max(0.25, along))
    else:
        return [1.0, 1.0, 1.0]
    if axis == "y":
        return [perp, along, perp]
    if axis == "x":
        return [along, perp, perp]
    return [perp, perp, along]


def unwrap_euler_track(track):
    """Unwrap sequential [rx, ry, rz] degree triples to prevent 360-degree gimbal flips."""
    if not track:
        return track
    out = [list(track[0])]
    for angles in track[1:]:
        prev = out[-1]
        cur = []
        for a, p in zip(angles, prev):
            d = (a - p + 180.0) % 360.0 - 180.0
            cur.append(p + d)
        out.append(cur)
    return out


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

def camera_nsbca(rig_nodes, cuts, camera_at, roll_degrees, *, orient_eye=False):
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
        rotations = [node["r"]] * frames
        if orient_eye and node["name"] == "eye":
            rotations = [billboard(target, eye) for eye, target, _ in shots]
        joints.append({"t": t, "r": rotations})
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
    if directory.stem.startswith("eff") and directory.stem[3:].isdigit():
        slots = list(budget_effect(int(directory.stem[3:]), slots))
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


def clip_table(ranges, speed, rates=None):
    rates = rates or {}
    return author.build_ctb([(name, start, end, speed * rates.get(name[:2], 1))
                             for name, start, end in ranges])


def camera_clip_table(cuts, speed, suffix="cm"):
    """Clip table whose frame offsets match kit.camera_nsbca's 1-frame-per-cut padding."""
    ranges, offset = [], 0
    for nn, start, end in cuts:
        clip_name = f"{nn[:2]}_{suffix}{nn[2:]}" if len(nn) > 2 else f"{nn}_{suffix}"
        length = end - start
        ranges.append((clip_name, offset, offset + length))
        offset += length + 1
    return clip_table(ranges, speed)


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


def narrow_glyph(glyph, columns):
    return {(x - sum(col < x for col in columns), y): ink
            for (x, y), ink in glyph.items() if x not in columns}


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


def banner_cell(width, columns):
    """Keep the base title centred while bringing evolution icons close to its outline."""
    left, right = min(columns), width - 1 - max(columns)
    if min(left, right) < 0:
        raise ValueError("Banner lettering extends outside its cell")
    inset = max(0, min(left, right) - 4) if max(left, right) > 10 else 0
    return {"x": inset, "y": 0, "w": width - 2 * inset, "h": 32}


def banner_png(out: Path, template: Path, glyphs, gaps, cell=160):
    """Cut-scene name banner (mbv_c): the game's white lettering with a 5x5 black outline, centred in the shown cell."""
    width, height, _, palette = read_png(template)
    _, end = lay_out(glyphs, gaps, 0)
    ink, _ = lay_out(glyphs, gaps, (cell - end) // 2)
    pixels = letter(width, height, ink, [(SQUARE5, BANNER_OUTLINE)])
    columns = {i % width for i, color in enumerate(pixels) if color}
    meta = json.loads(template.with_suffix(".json").read_text())
    meta["Cells"] = [banner_cell(cell, columns)]
    write_png(out, width, height, pixels, palette)
    out.with_suffix(".json").write_text(json.dumps(meta, indent=4))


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

_IMA_INDEX = (-1, -1, -1, -1, 2, 4, 6, 8, -1, -1, -1, -1, 2, 4, 6, 8)
_IMA_STEP = (
    7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66,
    73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449,
    494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272,
    2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493,
    10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767,
)


def dse_decode_adpcm(data):
    pred, idx = struct.unpack_from("<hH", data, 0)
    idx = max(0, min(88, idx))
    out = [pred]
    for b in data[4:]:
        for nib in (b & 0xF, (b >> 4) & 0xF):
            step = _IMA_STEP[idx]
            diff = step >> 3
            if nib & 1:
                diff += step >> 2
            if nib & 2:
                diff += step >> 1
            if nib & 4:
                diff += step
            pred = max(-32768, min(32767, pred - diff if (nib & 8) else pred + diff))
            idx = max(0, min(88, idx + _IMA_INDEX[nib]))
            out.append(pred)
    return out


def dse_encode_adpcm(samples):
    pred = max(-32768, min(32767, int(samples[0])))
    idx = 0
    out = bytearray(struct.pack("<hH", pred, idx))
    body = list(samples[1:])
    rem = (-len(body)) % 8
    if rem:
        body.extend([0] * rem)
    nibs = []
    for x in body:
        diff = int(x) - pred
        nib = 0
        if diff < 0:
            nib = 8
            diff = -diff
        step = _IMA_STEP[idx]
        vpdiff = step >> 3
        if diff >= step:
            nib |= 4
            diff -= step
            vpdiff += step
        step >>= 1
        if diff >= step:
            nib |= 2
            diff -= step
            vpdiff += step
        step >>= 1
        if diff >= step:
            nib |= 1
            vpdiff += step
        pred = max(-32768, min(32767, pred - vpdiff if (nib & 8) else pred + vpdiff))
        idx = max(0, min(88, idx + _IMA_INDEX[nib]))
        nibs.append(nib)
    for i in range(0, len(nibs), 2):
        out.append(nibs[i] | (nibs[i + 1] << 4))
    return bytes(out)


def dse_extend_chime_tail(pcm_adpcm, sr, target_sec=0.92):
    """Extend a mid-slice chime with a crystalline shimmer decay tail fading cleanly to zero."""
    dry = dse_decode_adpcm(pcm_adpcm)
    tail_len = max(len(dry), int(target_sec * sr))
    buf = [0.0] * tail_len
    taper_n = min(len(dry), int(0.14 * sr))
    taper_start = len(dry) - taper_n
    for i, x in enumerate(dry):
        g = math.cos(((i - taper_start) / max(1, taper_n)) * math.pi * 0.5) if i >= taper_start else 1.0
        buf[i] += x * g
    for delay_s, gain in ((0.037, 0.30), (0.067, 0.24), (0.109, 0.18), (0.157, 0.12)):
        d = int(delay_s * sr)
        for i in range(d, tail_len):
            buf[i] += buf[i - d] * gain
    fade_n = min(tail_len, int(0.30 * sr))
    fade_start = tail_len - fade_n
    for i in range(fade_start, tail_len):
        u = (i - fade_start) / max(1, fade_n - 1)
        buf[i] *= math.pow(1.0 - u, 2.3)
    peak = max(abs(x) for x in buf) or 1.0
    scale = min(1.0, 31500.0 / peak)
    return dse_encode_adpcm([max(-32768, min(32767, int(x * scale))) for x in buf])


def dse_sample_dur(wentry, pcm_len):
    sr = struct.unpack_from("<I", wentry, 0x20)[0]
    return (1 + max(0, pcm_len - 4) * 2) / max(1, sr)


def dse_raise_kgrp_polyphony(kgrp_chunk, poly=16):
    buf = bytearray(kgrp_chunk)
    kgrp_len = struct.unpack_from("<I", buf, 12)[0]
    if kgrp_len >= 16:
        buf[16 + 8 + 2] = poly
    return bytes(buf)


def dse_cue_payload(prefix, note, velocity, dur_sec, fade_sec=0.0, ticks_per_sec=96.0):
    """Build a DSE SED cue payload with smooth 2-stage exponential DSE_SeqVolumeFade (0xE2) before raw PCM EOF."""
    total_ticks = max(8, round(dur_sec * ticks_per_sec))
    note_ticks = min(250, max(12, total_ticks + 12))
    # Strip any stray single-byte pre-delay (0x80..0x8F) from template prefix before octave opcode (0xA0)
    if len(prefix) >= 2 and prefix[-1] == 0xA0 and 0x80 <= prefix[-2] <= 0x8F:
        prefix = prefix[:-2] + b"\xA0"

    def wait_bytes(ticks):
        ticks = max(1, ticks)
        return bytes([0x92, ticks]) if ticks <= 250 else struct.pack("<BH", 0x93, ticks)

    if fade_sec > 0.0:
        fade_ticks = max(4, min(total_ticks - 3, round(fade_sec * ticks_per_sec)))
        hold_ticks = max(2, total_ticks - fade_ticks - 2)
        # 2-stage exponential-feeling curve: drop to ~38% volume in first 45%, then glide smoothly to 0 in last 55%
        f1 = max(2, round(fade_ticks * 0.45))
        f2 = max(2, fade_ticks - f1)
        mid_vol = max(8, round(0x7C * 0.36))
        payload = (
            prefix
            + bytes([note // 12, velocity, 0x60 + note % 12, note_ticks])
            + wait_bytes(hold_ticks)
            + bytes([0xE2, f1 & 0xFF, (f1 >> 8) & 0xFF, mid_vol])
            + wait_bytes(f1)
            + bytes([0xE2, f2 & 0xFF, (f2 >> 8) & 0xFF, 0])
            + wait_bytes(f2 + 4)
            + b"\x98" * 4
        )
    else:
        payload = prefix + bytes([note // 12, velocity, 0x60 + note % 12, note_ticks]) + wait_bytes(note_ticks) + b"\x98" * 4
    payload += b"\x98" * (-len(payload) % 4)
    return payload


def _swd_key_durations(swd):
    wavi, prgi = swd.find(b"wavi"), swd.find(b"prgi")
    nbwavi = struct.unpack_from("<H", swd, 0x46)[0]
    wbody = swd[wavi + 16:wavi + 16 + struct.unpack_from("<I", swd, wavi + 12)[0]]
    wmap = {}
    for p in struct.unpack_from(f"<{nbwavi}H", wbody, 0):
        if p:
            we = wbody[p:p + 64]
            sid = struct.unpack_from("<H", we, 2)[0]
            sr, _, lbeg, llen = struct.unpack_from("<4I", we, 0x20)
            wmap[sid] = (1 + max(0, (lbeg + llen) * 4 - 4) * 2) / max(1, sr)
    pbody = swd[prgi + 16:prgi + 16 + struct.unpack_from("<I", swd, prgi + 12)[0]]
    p0 = struct.unpack_from("<H", pbody, 0)[0]
    _, nspl = struct.unpack_from("<HH", pbody, p0)
    kdur = {}
    for si in range(nspl):
        s = pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48]
        lo, hi, sid, root = s[4], s[5], struct.unpack_from("<H", s, 18)[0], s[22]
        if lo > 0 and sid in wmap:
            for k in range(lo, hi + 1):
                kdur[k] = wmap[sid] / (2.0 ** ((k - root) / 12.0))
    return kdur


def cue_bank(source, bank, notes, source_bank="3D_034", fades=None, raise_poly=False):
    """A sound bank whose sequences 1..n each play one note (key, velocity) on the source bank's instrument."""
    sed_start, _, wave_start, wave_size = struct.unpack_from("<4I", source)
    sed = source[sed_start:wave_start]
    track = struct.unpack_from("<H", sed, 64 + 2 * 415)[0]
    if sed[track + 48:track + 52] != b"trk " or sed[-16:-12] != b"eoc ":
        raise ValueError(f"unexpected {source_bank} sound bank")
    waves = bytearray(source[wave_start:wave_start + wave_size])
    kdur = _swd_key_durations(waves) if fades is not None else {}
    if raise_poly:
        kgrp_pos = waves.find(b"kgrp")
        if kgrp_pos > 0:
            kgrp_len = struct.unpack_from("<I", waves, kgrp_pos + 12)[0]
            if kgrp_len >= 16:
                waves[kgrp_pos + 16 + 8 + 2] = 16
    count = len(notes) + 1
    cues = bytearray(sed[:64]) + bytearray((2 * count + 15) & ~15)
    struct.pack_into("<H", cues, 48, count)
    prefix = sed[track + 64:track + 78]
    for index, (key, velocity) in enumerate(notes, 1):
        struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
        header = bytearray(sed[track:track + 64])
        if fades is not None:
            fade_s = fades[index - 1]
            dur_s = kdur.get(key, 1.8)
            payload = dse_cue_payload(prefix, key, velocity, dur_s, fade_s)
        else:
            payload = prefix + bytes([key // 12, velocity, 0x60 + key % 12, 180, 0x92, 180]) + b"\x98" * 4
        struct.pack_into("<I", header, 60, len(payload))
        cues += header + payload + sed[-16:]
    struct.pack_into("<I", cues, 8, len(cues))
    waves = bytes(waves)
    header = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves))
    return header + (cues + waves).replace(f"{source_bank}.".encode(), f"{bank}.".encode())


def install_cue_bank(bank, notes, source_bank="3D_034", fades=None, raise_poly=False):
    """Adds (or updates in place) the bank `bank` in sound.pkb/pkh."""
    def build(source):
        return cue_bank(source, bank, notes, source_bank, fades=fades, raise_poly=raise_poly)

    install_derived_bank(bank, source_bank, build)


def install_derived_bank(bank, source_bank, build):
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    offset, size, _ = entries[zlib.crc32(f"{source_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())
    with pkb.open("r+b") as archive:
        archive.seek(offset)
        data = build(archive.read(size))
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
