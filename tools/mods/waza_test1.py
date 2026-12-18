#!/usr/bin/env python3
"""Mod recipe for the shoot hissatsu 技テスト１: an original kick-up, leap and overhead strike with a blue star-shedding
meteor, a dragon and a penguin flock. Usage: waza_test1.py [--give UNITNO] [--dry-run]; then `make mod`."""

import argparse
import json
import math
import shutil
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EDITOR = ROOT / "tools" / "editor"
sys.path.insert(0, str(EDITOR))

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import api, author, nsbmd  # noqa: E402

DATA = ROOT / "files" / "data_iz"
ACT = 109990
NAME = "技テスト１"
DESCRIPTION = "けりあげたボールを青い[流星/りゅうせい]に\n変え、ドラゴンとペンギンをしたがえてシュート！"
FRAMES = 140
CUTS = [("00", 0, 30), ("01", 30, 66), ("02", 66, 96), ("03", 96, 140)]
# Beats: flick contact, leap, ignition, strike contact, hit-stop end, impact in the goal.
FLICK, LEAP, IGNITE, STRIKE, RELEASE, IMPACT = 13, 31, 44, 70, 76, 112
GOAL_Z = 420.0

# Effect pacs of this act: eff<act*100+n>, and the meshes they borrow.
METEOR, DRAGON, PENGUINS = 1, 10, 11
MESH_SOURCES = {METEOR: "eff10050001", DRAGON: "eff10005010", PENGUINS: "eff10062010"}


# ---------------------------------------------------------------- choreography

def ball_path(f):
    """World position of the ball centre at frame f."""
    rest = [-2.3, 2.2, 3.0]
    apex = [-1.2, 70.0, 4.0]
    goal = [1.5, 9.0, GOAL_Z]
    if f <= FLICK:
        return rest
    if f <= 30:
        u = 1 - (1 - (f - FLICK) / (30 - FLICK)) ** 3
        return [rest[k] + (apex[k] - rest[k]) * u for k in range(3)]
    if f <= RELEASE:
        bob = 1.2 * math.sin((min(f, STRIKE) - 30) / 6)
        return [apex[0], apex[1] + bob, apex[2]]
    if f <= IMPACT:
        u = (f - RELEASE) / (IMPACT - RELEASE)
        start = [apex[0], apex[1] + 1.2 * math.sin((STRIKE - 30) / 6), apex[2]]
        return [start[k] + (goal[k] - start[k]) * u + (6 * math.sin(u * math.pi) if k == 1 else 0) for k in range(3)]
    return [goal[0], goal[1], goal[2] + 12 * (1 - 0.5 ** ((f - IMPACT) / 3))]


def ball_track():
    t = [ball_path(f) for f in range(FRAMES)]
    angle, spin = 0.0, []
    for f in range(FRAMES):
        speed = 0 if f < FLICK or STRIKE <= f < RELEASE or f >= IMPACT else 30 if f >= RELEASE else 16
        angle -= speed
        spin.append(author.euler([angle % 360, 0, 0]))
    return t, spin


STANCE = {
    "waist": [8, 0, 0], "chest": [10, 0, 0], "head": [-5, 0, 0],
    "arm1L": [0, 10, -65], "arm2L": [0, 0, -20], "arm1R": [0, -10, 65], "arm2R": [0, 0, 20],
    "leg1L": [-15, 0, 4], "leg2L": [25, 0, 0], "leg3L": [-10, 0, 0],
    "leg1R": [-15, 0, -4], "leg2R": [25, 0, 0], "leg3R": [-10, 0, 0],
}

# (frame, waist height offset, {joint: euler}): joints not named keep the previous key's value.
POSE_KEYS = [
    (0, -0.8, {}),
    (6, -0.8, {}),
    (10, -0.6, {"leg1R": [25, 0, -4], "leg2R": [55, 0, 0], "leg3R": [-5, 0, 0], "chest": [0, 0, 0],
                "arm1L": [0, 10, -35], "arm1R": [0, -10, 35]}),
    (FLICK, -0.4, {"leg1R": [-40, 0, -4], "leg2R": [20, 0, 0], "leg3R": [-30, 0, 0]}),
    (16, -0.3, {"leg1R": [-75, 0, -4], "leg2R": [20, 0, 0], "leg3R": [-40, 0, 0], "chest": [-8, 0, 0], "head": [-25, 0, 0]}),
    (22, -1.5, {"leg1R": [-20, 0, -4], "leg2R": [40, 0, 0], "leg3R": [-15, 0, 0], "head": [-40, 0, 0],
                "arm1L": [0, 10, -60], "arm1R": [0, -10, 60]}),
    (29, -4.0, {"waist": [22, 0, 0], "chest": [18, 0, 0], "leg1L": [-60, 0, 4], "leg2L": [100, 0, 0], "leg3L": [-45, 0, 0],
                "leg1R": [-60, 0, -4], "leg2R": [100, 0, 0], "leg3R": [-45, 0, 0], "arm1L": [0, 50, -50], "arm1R": [0, -50, 50],
                "head": [-30, 0, 0]}),
    (LEAP, -3.8, {}),
    (36, 22, {"waist": [-5, 0, 0], "chest": [-10, 0, 0], "leg1L": [10, 0, 2], "leg2L": [5, 0, 0], "leg3L": [25, 0, 0],
              "leg1R": [10, 0, -2], "leg2R": [5, 0, 0], "leg3R": [25, 0, 0], "arm1L": [0, -10, 70], "arm1R": [0, 10, -70],
              "head": [-35, 0, 0]}),
    (IGNITE, 47, {"waist": [-10, 0, 0], "leg1L": [-60, 0, 6], "leg2L": [100, 0, 0], "leg1R": [-60, 0, -6], "leg2R": [100, 0, 0],
                  "arm1L": [0, 0, 25], "arm1R": [0, 0, -25], "head": [-30, 0, 0]}),
    (54, 48, {"waist": [-35, 0, 0], "leg1L": [-70, 0, 6], "leg2L": [40, 0, 0], "leg1R": [20, 0, -6], "leg2R": [50, 0, 0],
              "arm1L": [0, 0, -20], "arm1R": [0, 0, 20]}),
    (63, 49, {"waist": [-80, 0, 0], "leg1L": [-100, 0, 6], "leg2L": [10, 0, 0], "leg1R": [25, 0, -6], "leg2R": [70, 0, 0],
              "arm1L": [0, 0, -50], "arm1R": [0, 0, 50], "head": [10, 0, 0]}),
    (67, 50, {"waist": [-100, 0, 0], "leg1L": [10, 0, 6], "leg2L": [30, 0, 0], "leg1R": [-25, 0, -6], "leg2R": [35, 0, 0]}),
    (STRIKE, 50, {"waist": [-110, 0, 0], "leg1R": [-55, 0, -6], "leg2R": [0, 0, 0], "leg3R": [-20, 0, 0]}),
    (RELEASE, 50, {}),
    (82, 47, {"waist": [-125, 0, 0], "leg1R": [-75, 0, -6], "leg2R": [10, 0, 0]}),
    (96, 22, {"waist": [-60, 0, 0], "leg1R": [-30, 0, -4], "leg2R": [30, 0, 0], "leg1L": [-30, 0, 4], "leg2L": [30, 0, 0],
              "head": [-10, 0, 0]}),
    (108, -2.5, {"waist": [15, 0, 0], "chest": [15, 0, 0], "leg1L": [-50, 0, 4], "leg2L": [90, 0, 0], "leg3L": [-35, 0, 0],
                 "leg1R": [-50, 0, -4], "leg2R": [90, 0, 0], "leg3R": [-35, 0, 0], "arm1L": [0, 20, -50], "arm1R": [0, -20, 50],
                 "head": [0, 0, 0]}),
    (122, -0.8, dict(STANCE, head=[0, 0, 0])),
]


def player_nsbca(body_nodes):
    names = [n["name"] for n in body_nodes]
    poses, heights = [], []
    current = dict(STANCE)
    for frame, height, change in POSE_KEYS:
        current = dict(current, **change)
        poses.append((frame, dict(current)))
        heights.append((frame, height))
    joints = []
    for i, node in enumerate(body_nodes):
        name = names[i]
        if name in ("root",) or i == 1:
            joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
            continue
        if name in STANCE or name in ("arm3L", "arm3R"):
            keys = [(f, p.get(name, [0, 0, 0])) for f, p in poses]
            r = [author.mul3(m, node["r"]) for m in author.rot_track(keys, FRAMES)]
        else:
            r = [node["r"]] * FRAMES
        if name == "waist":
            hy = author.track(heights, FRAMES)
            t = [[node["t"][0], node["t"][1] + h, node["t"][2]] for h in hy]
        else:
            t = [node["t"]] * FRAMES
        joints.append({"t": t, "r": r})
    return author.build_nsbca("pcm", FRAMES, joints)


def orbit(f, start, end, a0, a1, radius, height, centre):
    u = author.smooth((f - start) / (end - start))
    a = math.radians(a0 + (a1 - a0) * u)
    return [centre[0] + radius * math.sin(a), height, centre[2] + radius * math.cos(a)]


def camera_nsbca(rig_nodes):
    """Four cuts: feet close-up tilting after the ball, worm's-eye leap and orbit, strike close-up and chase,
    reverse shot from the goal mouth."""
    ball = [ball_path(f) for f in range(FRAMES)]
    eye, look = [], []
    for f in range(FRAMES):
        b = ball[f]
        if f < 30:
            u = author.smooth(max(0.0, (f - 14) / 16))
            eye.append([16 + 6 * u, 4 + 8 * u, 22 + 6 * u])
            look.append([-2, 4 + (b[1] - 4) * u * 0.8, 2 + 2 * u])
        elif f < IGNITE:
            u = author.smooth((f - 30) / (IGNITE - 30))
            eye.append([-20 + 4 * u, 3 + 10 * u, -18 - 4 * u])
            look.append([0, 26 + 42 * u, 4])
        elif f < 66:
            eye.append(orbit(f, IGNITE, 66, -150, -70, 42, 60 + 8 * author.smooth((f - IGNITE) / 22), [0, 0, 4]))
            look.append([-1, 66, 4])
        elif f < RELEASE:
            u = (f - 66) / (RELEASE - 66)
            eye.append([28 - 6 * u, 74, -8 + 2 * u])
            look.append([-1, 69, 4])
        elif f < 96:
            u = author.smooth(min(1.0, (f - RELEASE) / 6))
            near = [22, 75, -6]
            chase = [b[0] + 24, b[1] + 14, b[2] - 60]
            eye.append([near[k] + (chase[k] - near[k]) * u for k in range(3)])
            look.append([b[0], b[1], b[2] + 30 * u])
        else:
            eye.append([-16, 12, GOAL_Z + 34])
            target = b if f <= IMPACT else ball[IMPACT]
            look.append([target[0], target[1] + 2, target[2]])
    joints = []
    for node in rig_nodes:
        if node["name"] == "eye":
            joints.append({"t": eye, "r": [node["r"]] * FRAMES})
        elif node["name"] == "lookat":
            joints.append({"t": look, "r": [node["r"]] * FRAMES})
        else:
            joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    return author.build_nsbca("cmr", FRAMES, joints)


HIDDEN = [0.0, 0.0, 0.0]
WHITE_TEXTURES = {"eff100500_03", "eff100500_06", "eff100500_10"}
GLOW = 12 | 20 << 5 | 31 << 10  # light blue emission (BGR555) on the meteor's materials


def meteor_size(f):
    """Ignition pop at the leap's peak, a pulse on the strike, gone on impact."""
    if f < IGNITE or f >= IMPACT + 4:
        return 0.0
    if f < IGNITE + 6:
        return 1.3 * (f - IGNITE) / 6
    if f < IGNITE + 10:
        return 1.3 - 0.3 * (f - IGNITE - 6) / 4
    if STRIKE <= f < RELEASE:
        return 1.0 + 0.35 * math.sin(math.pi * (f - STRIKE) / (RELEASE - STRIKE))
    if f >= IMPACT:
        return 1.0 + (f - IMPACT) * 0.6
    return 1.0


def meteor_nsbca(nodes):
    """Blue sphere on the ball from the ignition, flares around it, stars streaming behind it in flight."""
    ball = [ball_path(f) for f in range(FRAMES)]
    grow = [meteor_size(f) for f in range(FRAMES)]
    joints = []
    star_index = 0
    for i, node in enumerate(nodes):
        name = node["name"]
        t, r, s = [node["t"]] * FRAMES, [node["r"]] * FRAMES, [HIDDEN] * FRAMES
        if i == 0:
            s = [[1.0, 1.0, 1.0]] * FRAMES
        elif name == "a_16_space_01":
            t = ball
            r = [author.euler([0, (f * 9) % 360, (f * 4) % 360]) for f in range(FRAMES)]
            s = [[0.026 * g * (1 + 0.06 * math.sin(f / 2))] * 3 for f, g in enumerate(grow)]
        elif name.startswith("c_") and node["s"][0] < 0.5:
            t = ball
            r = [author.euler([0, 0, (f * (7 + i) + i * 40) % 360]) for f in range(FRAMES)]
            s = [[0.4 * g] * 3 for g in grow]
        elif name.startswith("s_"):
            k = star_index
            star_index += 1
            out, sizes = [], []
            for f in range(FRAMES):
                life = 24
                if f < RELEASE or f >= IMPACT + life:
                    out.append(ball[f])
                    sizes.append(HIDDEN)
                    continue
                age = (f - RELEASE + 2 * k) % life
                born = ball[max(RELEASE, min(IMPACT, f - age))]
                ang = k * 2.4
                out.append([born[0] + math.cos(ang) * age * 1.1, born[1] + math.sin(ang) * age * 1.1 + 2, born[2] - age * 0.6])
                sizes.append([5.0 * (1 - age / life) ** 0.5] * 3)
            t, s = out, sizes
            r = [author.euler([0, 0, (f * 9 + k * 30) % 360]) for f in range(FRAMES)]
        elif name == "b_star_a01":
            t = ball
            r = [author.euler([0, (f * 6) % 360, 0]) for f in range(FRAMES)]
            s = [HIDDEN] * FRAMES
        joints.append({"t": t, "r": r, "s": s})
    return author.build_nsbca("meteor", FRAMES, joints)


def swap_red_blue(c):
    return (c & 0x83E0) | (c & 31) << 10 | (c >> 10) & 31


def blue_flares(model_bytes: bytes) -> bytes:
    """Swaps red and blue in every palette but the sphere's (orange fire becomes blue), once per palette range."""
    from nitro import nsbtx

    data = bytearray(model_bytes)
    tex0 = nsbtx.read_tex0(bytes(data), nsbtx.find_tex0(bytes(data)))
    starts = sorted(set(tex0["palettes"].values())) + [tex0["palSize"]]
    sphere = tex0["palettes"]["s_cross_01"]
    for begin, end in zip(starts, starts[1:]):
        if begin == sphere:
            continue
        for at in range(tex0["palData"] + begin, tex0["palData"] + end, 2):
            struct.pack_into("<H", data, at, swap_red_blue(struct.unpack_from("<H", data, at)[0]))
    for model in nsbmd.parse(bytes(data))["models"]:
        for shape in model["shapes"]:
            pos, dl = 0, shape["dl"]
            while pos + 4 <= len(dl):
                ops = dl[pos : pos + 4]
                pos += 4
                for op in ops:
                    if op == 0x20:
                        at = shape["dlAt"] + pos
                        struct.pack_into("<I", data, at, swap_red_blue(struct.unpack_from("<I", data, at)[0] & 0x7FFF))
                    pos += 4 * nsbmd.GX_ARGS[op]
    return bytes(data)


def opaque_materials(source_pac: Path) -> bytes:
    """The source's NSBMA held at full alpha with a light blue glow; materials on white palettes, which take
    their colour from the material, get red and blue swapped too."""
    from effects import nsbma

    model = api.model_json(str((source_pac / "01.nsbmd").relative_to(DATA)))
    white = {m["name"] for m in model["materials"] if m["texture"] and m["texture"]["name"] in WHITE_TEXTURES}
    doc = nsbma.decode((source_pac / "04.nsbma").read_bytes())
    anim = doc["anims"][0]
    anim["frames"] = FRAMES
    for mat in anim["materials"]:
        for channel in ("diffuse", "ambient", "specular", "emission", "alpha"):
            track = mat[channel]
            value = 31 if channel == "alpha" else GLOW if channel == "emission" else track.get("const", (track.get("data") or [0])[0])
            if channel in ("diffuse", "ambient") and mat["name"] in white:
                value = swap_red_blue(value)
            mat[channel] = {"info": 0x2000 | FRAMES, "const": value}
    return nsbma.encode(doc)


def follow(f, offset, lag):
    b = ball_path(min(IMPACT, max(RELEASE, f - lag)))
    return [b[0] + offset[0], b[1] + offset[1], b[2] + offset[2]]


def burst(f, start, size):
    """Pops out with an overshoot after the release and vanishes at the impact."""
    if f < start or f >= IMPACT:
        return 0.0
    u = (f - start) / 6
    if u < 1:
        return size * 1.2 * u
    return size * max(1.0, 1.2 - 0.4 * (u - 1))


def dragon_nsbca(nodes):
    appear = [burst(f, RELEASE + 2, 0.55) for f in range(FRAMES)]
    joints = []
    for node in nodes:
        name = node["name"]
        t, r = [node["t"]] * FRAMES, [node["r"]] * FRAMES
        s = [[1.0, 1.0, 1.0]] * FRAMES
        if name == "Output":
            t = [follow(f, [-20, 14, 8], 1) for f in range(FRAMES)]
            s = [[a, a, a] for a in appear]
        elif name.startswith("c") and name[1:].isdigit() and name != "c0":
            n = int(name[1:])
            r = [author.mul3(author.euler([0, 18 * math.sin(f / 3 - n * 0.9), 0]), node["r"]) for f in range(FRAMES)]
        elif name == "jaw":
            r = [author.mul3(author.euler([0, 0, -20 - 15 * math.sin(f / 3)]), node["r"]) for f in range(FRAMES)]
        elif name == "move_back":
            s = [HIDDEN] * FRAMES
        joints.append({"t": t, "r": r, "s": s})
    return author.build_nsbca("dragon", FRAMES, joints)


FLOCK = {"penguin6": [-12, -8, 2], "penguin1": [-6, -10, -8], "penguin2": [-20, -10, -8],
         "penguin3": [0, -12, -18], "penguin4": [-26, -12, -18], "penguin5": [-13, -14, -26]}


def penguin_nsbca(nodes):
    appear = [burst(f, RELEASE + 5, 1.3) for f in range(FRAMES)]
    joints = []
    for node in nodes:
        name = node["name"]
        t, r, s = [node["t"]] * FRAMES, [node["r"]] * FRAMES, [[1.0, 1.0, 1.0]] * FRAMES
        if name == "out_e10":
            s = [[a, a, a] for a in appear]
            t = [[0, 0, 0]] * FRAMES
        elif name in FLOCK:
            k = list(FLOCK).index(name)
            off = FLOCK[name]
            t = [[v / max(a, 0.01) for v in follow(f, [off[0], off[1] + 1.5 * math.sin(f / 3 + k), off[2]], 1)]
                 for f, a in enumerate(appear)]
            r = [author.euler([90, 0, 8 * math.sin(f / 2 + k)]) for f in range(FRAMES)]
        elif name == "kuchi":
            r = [author.mul3(author.euler([-25 * max(0, math.sin(f / 2)), 0, 0]), node["r"]) for f in range(FRAMES)]
        joints.append({"t": t, "r": r, "s": s})
    return author.build_nsbca("penguins", FRAMES, joints)


def clips(suffix, speed=1.0):
    return author.build_ctb([(f"{nn}_{suffix}", a, b, speed) for nn, a, b in CUTS])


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
    names = {e["file"] for e in entries}
    doc["entries"] = [e for e in doc["entries"] if e["file"] not in names] + entries
    if key == "code":
        doc["entries"].sort(key=lambda e: e["code"])
    pack_json.write_text(json.dumps(doc, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")


def node_list(rel):
    return api.model_json(rel)["nodes"]


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = node_list(str(rig.relative_to(DATA)))
    write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()), ("01.nsbca", camera_nsbca(rig_nodes)), ("02.ctb", clips("cm"))])
    add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    ball_nodes = node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t, spin = ball_track()
    ball_joints = []
    for i, node in enumerate(ball_nodes):
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin})
        else:
            ball_joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    write_pac(bal_dir, [("00.bin", b""), ("01.ctb", clips("bl")), ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
                        ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
    add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    entries = []
    for body_type in range(3):
        nodes = node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", clips("at_s0")), ("02.nsbca", player_nsbca(nodes)),
                            ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


def build_effect_pacs():
    builders = {METEOR: meteor_nsbca, DRAGON: dragon_nsbca, PENGUINS: penguin_nsbca}
    entries = []
    for n, source in MESH_SOURCES.items():
        src = DATA / "effect3d" / "eff" / f"{source}.pac"
        nodes = node_list(f"effect3d/eff/{source}.pac/01.nsbmd")
        code = ACT * 100 + n
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        materials = ("04.nsbma", opaque_materials(src)) if (src / "04.nsbma").exists() else ("04.bin", b"")
        model = (src / "01.nsbmd").read_bytes()
        if n == METEOR:
            model = blue_flares(model)
        write_pac(pac, [("00.efct", (src / "00.efct").read_bytes()), ("01.nsbmd", model),
                        ("02.ctb", clips("ef")), ("03.nsbca", builders[n](nodes)),
                        materials, ("05.bin", b""), ("06.bin", b"")])
        entries.append({"code": code, "file": pac.name})
    add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


def act_script(command_id):
    return f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L3, op_400b()
    fade_out 1
    op_304a {ACT}
    op_3047
    load_se_bank 2, "3D_034"
    if eq(op_4003(L1), 2) {{
        op_3074 5
    }}
    create_player L1, 0, 1
    load_player_motion L1, 0
    set_player_pos L1, 0, 0.0, 0.0, 0.0
    load_ball 0, 1
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 4
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    load_effect 1, {METEOR}
    set_effect_pos 1, 0.0, 0.0, 0.0
    load_effect 2, {DRAGON}
    set_effect_pos 2, 0.0, 0.0, 0.0
    load_effect 3, {PENGUINS}
    set_effect_pos 3, 0.0, 0.0, 0.0
    setup_begin &
    load_sprite 0, "mbv_c{command_id:03d}"
    set_sprite_pos 0, 360, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L3
    nameplate_show 1
    setup_end &
    set &L2, sub(op_4005("03_cm"), 12)
    fade_in 1 &
    play_se 2, 415 &
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "00_at_s0" &
            play_ball_clip 0, "00_bl" &
            op_3048 "00_cm" &
        }}
        at_frame 8 {{
            move_sprite 0, 128, 162, 14
        }}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "01_at_s0" &
            play_ball_clip 0, "01_bl" &
            play_effect_clip 1, "01_ef", 2 &
            op_3048 "01_cm" &
        }}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "02_at_s0" &
            play_ball_clip 0, "02_bl" &
            play_effect_clip 0, "00", 1 &
            play_effect_clip 1, "02_ef", 2 &
            play_effect_clip 2, "02_ef", 2 &
            play_effect_clip 3, "02_ef", 2 &
            op_3048 "02_cm" &
        }}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "03_at_s0" &
            play_ball_clip 0, "03_bl" &
            play_effect_clip 1, "03_ef", 2 &
            play_effect_clip 2, "03_ef", 2 &
            play_effect_clip 3, "03_ef", 2 &
            op_3048 "03_cm" &
        }}
        at_frame 4 {{
            move_sprite 0, -104, 162, 12
        }}
        at_frame L2 {{
            fade_out 1
        }}
    }}
    free_player L1, 0
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
    free_effect 3
    free_sprite 0
    nameplate_destroy
    op_304c
}}
"""


# ---------------------------------------------------------------- banner sprite

def write_png(path: Path, width, height, indices, palette):
    rows = b"".join(b"\0" + bytes((indices[y * width + x] << 4) | indices[y * width + x + 1] for x in range(0, width, 2))
                    for y in range(height))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    plte = b"".join(bytes(c) for c in palette)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 4, 3, 0, 0, 0))
                     + chunk(b"PLTE", plte) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


BANNER_TEXT = "わざテスト１"
# Glyph cells cut from the game's own name banners: character -> (hissatsu whose banner has it, its text).
GLYPH_SOURCES = {"わ": (173, "まきわりチョップ"), "ざ": (116, "ざんぞう"), "テ": (150, "メテオアタック"),
                 "ス": (122, "キラースライド"), "ト": (131, "ホーントレイン"), "１": (145, "イナズマ１ごう")}
GLYPH_WIDTH = 20


def read_png(path: Path):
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
        rows.append([(line[x >> 1] >> (0 if x & 1 else 4)) & 15 for x in range(width)])
        prev = line
    return width, height, rows, palette


def glyph_cell(command_id, text, char):
    """The columns of one character in a banner, assuming the text fills its ink span in equal cells."""
    path = DATA / "pic3d" / "script" / "mbv_c" / f"mbv_c{command_id:03d}.png"
    width, height, rows, palette = read_png(path)
    cell_w = json.loads(path.with_suffix(".json").read_text())["Cells"][0]["w"]
    ink = [x for x in range(min(cell_w, width)) if any(rows[y][x] for y in range(height))]
    x0, x1 = ink[0], ink[-1] + 1
    step = (x1 - x0) / len(text)
    i = text.index(char)
    a, b = round(x0 + i * step) - 2, round(x0 + (i + 1) * step) + 2
    inked = [x for x in range(a, b) if any(rows[y][x] for y in range(height))]
    runs, start = [], inked[0]
    for prev, x in zip(inked, inked[1:] + [None]):
        if x != prev + 1:
            runs.append((start, prev + 1))
            start = x
    a, b = max(runs, key=lambda r: r[1] - r[0])
    if b - a > step * 1.15:
        a, b = round(x0 + i * step) + 1, round(x0 + (i + 1) * step)
    return [[palette[rows[y][x]] if rows[y][x] else None for x in range(a, b)] for y in range(height)]


def build_banner(command_id):
    """The name banner in the game's banner lettering: わざテスト１ composed from glyphs of existing banners."""
    template = DATA / "pic3d" / "script" / "mbv_c" / "mbv_c150.png"
    _, _, _, palette = read_png(template)
    nearest = lambda rgb: min(range(1, len(palette)), key=lambda i: sum((p - q) ** 2 for p, q in zip(palette[i], rgb)))
    width, height = 256, 32
    pixels = [0] * (width * height)
    left = (160 - GLYPH_WIDTH * len(BANNER_TEXT)) // 2
    for k, char in enumerate(BANNER_TEXT):
        cell = glyph_cell(*GLYPH_SOURCES[char], char)
        offset = left + k * GLYPH_WIDTH + (GLYPH_WIDTH - len(cell[0])) // 2
        for y in range(height):
            for x, rgb in enumerate(cell[y]):
                if rgb is not None and 0 <= offset + x < 160:
                    pixels[y * width + offset + x] = nearest(rgb)
    out = DATA / "pic3d" / "script" / "mbv_c" / f"mbv_c{command_id:03d}.png"
    write_png(out, width, height, pixels, palette + [(0, 0, 0)] * (16 - len(palette)))
    meta = json.loads(template.with_suffix(".json").read_text())
    out.with_suffix(".json").write_text(json.dumps(meta, indent=4) + "\n")
    add_pack_entries(DATA / "pic3d" / "script" / "mbv_c" / "pack.json",
                     [{"name": f"mbv_c{command_id:03d}.pac_", "file": out.name}])


# ---------------------------------------------------------------- hissatsu entry

def add_hissatsu(give):
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    free = next((c for c in commands if c["actCode"] == ACT), None) or next(
        c for c in commands if c["id"] and not c["name"] and not c["category"] and not c["actCode"])
    slot = free["id"]
    template = next(c for c in commands if c["id"] == 150)
    entry = dict(template)
    entry.update({"id": slot, "name": NAME, "description": DESCRIPTION, "category": 7, "element": 1, "tpCost": 40, "power": 60,
                  "actCode": ACT, "actCodeAlt": 0, "partnerCount": 0})
    commands[commands.index(free)] = entry
    if give:
        player = next(p for p in doc["players"] if p.get("unitNo") == give)
        player["learn3Command"] = slot
        player["learn3Level"] = 1
    written = game.save(doc)
    return slot, written


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--give", type=int, help="unitNo of a player who learns the move at Lv1 (learn slot 4)")
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    args = parser.parse_args()
    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    slot, written = add_hissatsu(args.give)
    build_banner(slot)
    store = Store()
    text = act_script(slot)
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)
    print(f"{NAME}: hissatsu {slot}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
