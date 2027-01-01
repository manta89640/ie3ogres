"""ゲンジュウストーム • 風 60 TP solo defense. Run with .venv/bin/python, then make mod."""

import json
import sys
from math import pi, sin, sqrt

import castle_wall as wall
import hissatsu_kit as kit
import wall_sfx
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, IDENTITY, add3, ease_out, lerp3, pulse, scale3, shake, smooth, span, sub3
from nitro import author
import genjuu_storm_art as art

NAME = "ゲンジュウストーム"
SLOT, ACT, BANK = 491, 109740, "3D_9740"
CUTS = [
    ("00", 0, 23),
    ("01", 25, 58),
    ("02", 60, 80),
    ("03", 81, 126),
    ("04", 140, 166),
    ("05", 169, 207),
    ("06", 212, 261),
    ("07", 267, 316),
]
FRAMES = 334
CLAP, BURST, GLINT, ROAR, HIT, LAND, GREET = 47, 86, 151, 186, 226, 248, 290
DEFENSE = (1, 2, 3, 5, 7)
DRIBBLE = (0, 6)
EFFECTS = {1: (3, 4, 5, 7), 2: (1, 2, 3, 4, 5, 7), 3: (1, 2, 3, 4, 5, 6, 7)}


def ramp(f, a, b):
    return smooth(span(f, a, b))


def stride(f):
    return 181 + f * .48 if f < 24 else 207 + (min(f, HIT) - HIT) * .51


def field_point(point, f):
    return add3(point, [-7.35, 0, -155 if f < 24 else -73.12])


def opponent(nodes, size):
    j = wall.make_empty_joints(nodes, FRAMES)
    run = wall._load_pcm(102580, size)["joints"]
    fall = wall._load_pcm(102680, size)["joints"]
    for f in (*range(24), *range(212, 265)):
        u = ramp(f, HIT - 2, HIT + 2)
        key = 118 + 12 * span(f, HIT, LAND) + 10 * span(f, LAND, 261)
        for node, a, b in zip(nodes[1:], run[1:], fall[1:]):
            r = wall._sample_channel(a.get("r"), stride(f), node["r"], True)
            s = wall._sample_channel(b.get("r"), key, node["r"], True)
            j[node["name"]]["r"][f] = kit.blend_rotation(r, s, u)
        pos = field_point(wall._sample_channel(run[2]["t"], stride(f), []), f)
        recoil = sub3(wall._sample_channel(fall[2]["t"], key, []), fall[2]["t"][118])
        arc = sin(pi * span(f, HIT, LAND))
        launch = [recoil[0], 10.71 + recoil[1] + 21 * arc, 46 + 1.9 * recoil[2]]
        if HIT <= f < LAND:
            flip = 360 * ramp(f, HIT+1, LAND-1)
            spin = author.euler([flip, 14*arc, -29*arc])
            j["waist"]["r"][f] = author.mul3(j["waist"]["r"][f], spin)
        j["waist"]["t"][f] = lerp3(pos, launch, u)
    return j


def ball_track():
    j = wall.make_empty_joints(kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd"), FRAMES)
    j["waist"]["t"] = [[0, -180, 0]] * FRAMES
    j["waist"]["s"] = [[1.0, 1.0, 1.0]] * FRAMES
    src = wall._load_bal(102580)["joints"][1]
    for f in (*range(24), *range(212, 265)):
        key = stride(f) - 180
        pos = field_point(wall._sample_channel(src["t"], key, []), f)
        rot = wall._sample_channel(src["r"], key, IDENTITY, True)
        sc = [1.0, 1.0, 1.0]
        if f >= HIT - 2:
            sc = kit.ball_impact_scale(f / 30.0, HIT / 30.0, squash=1.60, stretch=1.42, hold=0.14, launch_dur=0.22, axis="z")
        if f > HIT:
            t = f - HIT
            bounce = sum(h * sin(pi * span(t, a, b)) for a, b, h in ((0, 18, 11), (18, 29, 4), (29, 36, 1.4)))
            pos = add3(pos, [17 * ease_out(t / 39), bounce, 51 * ease_out(t / 39, 1.6)])
            rot = author.euler([-32 * t, 13 * t, 0])
        j["waist"]["t"][f], j["waist"]["r"][f], j["waist"]["s"][f] = pos, rot, sc
    return j


def reach_hand(j, side, sign, f, weight, target=None):
    upper, lower, hand = (j[f"arm{i}{side}"] for i in (1, 2, 3))
    shoulder = upper["t"][f]
    a, b = abs(lower["t"][f][0]), abs(hand["t"][f][0])
    if target is None:
        target = [sign * .59, shoulder[1] - .1, (a + b) * .70]
    offset = sub3(target, shoulder)
    length = min(a + b - .001, sqrt(kit.dot(offset, offset)))
    axis = kit.unit(offset)
    offset = scale3(axis, length)
    normal = kit.unit(kit.cross(axis, [sign * .8, -1, 0]))
    along = (a*a - b*b + length*length) / (2 * length)
    elbow = add3(scale3(axis, along), scale3(kit.cross(normal, axis), sqrt(a*a - along*along)))

    def basis(direction):
        x = scale3(kit.unit(direction), sign)
        y = kit.unit(kit.cross([0, 0, 1], x))
        return kit.basis(x, y, kit.cross(x, y))

    arm = basis(elbow)
    fore = author.mul3(basis(sub3(offset, elbow)), kit.transpose(arm))
    for joint, rot in ((upper, arm), (lower, fore)):
        joint["r"][f] = kit.blend_rotation(joint["r"][f], rot, weight)


def defender(nodes, size):
    j = wall.make_empty_joints(nodes, FRAMES)
    rig = wall.body_rig(nodes)

    def sweep(*poses):
        return kit.pose_track([(key, list(angles)) for key, *angles in poses], FRAMES)

    # Hip transfer, compression and stride along the line of play.
    weight = sweep(
        (24, -.5, .23, 0), (33, -.6, .31, .5), (41, .7, .06, -1.2),
        (47, 0, .31, 1), (51, 0, .38, 1.3), (64, 0, .26, .4), (79, 0, .48, -.6),
        (86, 0, .04, 0), (94, -.4, .18, .7), (106, -.9, .34, .9), (122, .3, .2, .4),
        (161, -1, .25, .5), (170, -2, .43, .7), (178, 1.6, .12, -2.8),
        (180, 2.1, .11, -3.4), (186, -1.1, .32, 2.9), (190, -1.9, .56, 3.6),
        (197, -1.1, .31, 1.4), (211, -.6, .24, .2), (265, -1.7, .34, .9), (274, 0, .15, 0),
        (281, .45, .23, .6), (289, 0, .11, 0), (299, 0, .17, .35),
        (314, 0, .20, .5), (333, 0, .14, .35))
    torso = sweep(
        (24, 21, 23, -5), (33, 30, 15, -3), (41, -20, -14, 7),
        (47, 12, 2, 0), (51, 22, 5, -3), (64, 9, 0, 0), (79, 44, -8, 4),
        (86, -28, 0, 0), (93, -16, -12, 3), (106, 18, 22, -5), (117, -7, -18, 5), (140, 4, 4, 2),
        (161, 21, 35, -6), (170, 42, 31, -8), (178, -36, -19, 8), (180, -55, -26, 9),
        (183, -49, -18, 7), (186, 12, 3, -4), (190, 72, 16, -12), (198, 34, 6, -7),
        (211, 18, -8, 4), (265, 33, 15, -9), (272, 2, -51, 5), (280, -11, -21, 8),
        (289, -9, 0, 0), (300, 9, 0, 3), (314, 13, 3, 5), (333, 9, 0, 3))
    arm = sweep(
        (24, 65, 9, 29), (32, 73, 26, 38), (41, -27, -24, 12), (45, -8, 28, 19),
        (47, 22, 59, 58), (78, 34, 52, 74), (83, 4, 42, 25), (87, -30, -21, 8),
        (96, -8, -16, 12), (106, 48, 36, 68), (117, 1, -5, 11), (140, 18, -12, 17),
        (165, 65, 54, 108), (170, 75, 58, 68), (176, -15, -28, 21), (181, -54, 59, 37),
        (183, -58, 57, 31), (186, -24, 69, 18), (190, 49, 32, 9),
        (194, 35, -34, 10), (200, -14, -47, 11), (211, 4, -23, 19),
        (265, 8, -32, 11), (274, 65, 12, 44), (281, 38, -9, 16), (289, -12, 38, 24),
        (300, 19, 59, 31), (333, 19, 59, 31))
    for f in range(FRAMES):
        shift, sink, drive = weight[f]
        bend, twist, bank = torso[f]
        turn = ramp(f, 266, 282)
        reach = ramp(f, 281, GREET)
        sink += (0, .19, -.13)[size] * reach
        approach = (.48, .17, 1.44)[size] * ramp(f, 271, 283)
        j["root"]["r"][f] = kit.yaw(-180 * turn)
        j["root"]["t"][f] = [0, 0, -approach]
        j["waist"]["t"][f] = [shift * rig["scale"], rig["leg"] * (.97 - sink) + 2.75, drive * rig["scale"]]
        pose = {"waist": [bend * .43, twist * .39, bank * .47],
                "chest": [bend * .57, twist * .61, bank * .53],
                "head": [-bend * .78 - 21 * turn + 31 * reach - 23 * pulse(f, 181, 11, 7) - 10 * pulse(f, 187, 3, 11),
                         -twist * .74 - 32 * pulse(f, 271, 7, 10), -bank * .54 - 10 * reach]}
        for side, sign in (("L", 1), ("R", -1)):
            drag = .32 * pulse(f, 179, 12, 7)
            down, forward, elbow = arm[f + round(3 * sign * drag)]
            pose.update(wall.arm(side, down + sign * 24 * drag, forward + sign * 25 * drag, elbow))
        for name, angles in pose.items():
            j[name]["r"][f] = author.euler(angles)
        for side, sign in (("L", 1), ("R", -1)):
            close = ramp(f, 45, CLAP) - ramp(f, 79, 85)
            if close:
                reach_hand(j, side, sign, f, close)
            if reach:
                pos, rot, _ = art.head_pose(f)
                grip = [-sign * 3.05, -.9, 19.7] if size == 2 else [-sign * 4.05, .88 + .62*sign, 18.4]
                point = add3(pos, kit.apply3(grip, rot))
                for part in ("root", "waist", "chest"):
                    bone = j[part]
                    point = kit.apply3(sub3(point, bone["t"][f]), kit.transpose(bone["r"][f]))
                reach_hand(j, side, sign, f, reach, point)
            knee = pulse(f, 180, 8, 6) if side == "R" else 0
            pivot = pulse(f, 275 + sign * 3, 5, 5)
            wide = 2.13 + .55 * ramp(f, 170, 182) - 1.3 * ramp(f, 265, 282)
            if size == 2:
                wide -= .55 * pulse(f, 188, 10, 17)
            z = -sign * (1.7 + 1.5 * pulse(f, 188, 6, 25) - .95*turn) + 3 * knee
            kit.place_foot(j, side, f, [sign * (rig["hip"] + wide), 1.45 + 4.9*knee + 2*pivot, z],
                           foot_frame=author.euler([16*knee, sign * 19, 0]))
    wall.add_wind_hair(j, nodes, FRAMES, lambda f: .32 + .68 * pulse(f, BURST, 22, 34) + pulse(f, ROAR, 12, 27))
    return j


def _dual_cam(eye, look, f, beat, eye_amp, look_amp=None, decay=2.4, length=10):
    ed, ld = kit.shake_dual(f, beat, eye_amp, look_amp, decay=decay, length=length)
    return add3(eye, ed), add3(look, ld)


def camera(f):
    if f < 24:
        z = field_point(wall._sample_channel(wall._load_pcm(102580, 0)["joints"][2]["t"], stride(f), []), f)[2]
        return [25 - f * .87, 4 + .4 * f, z - 41], [0, 9, z - 7]
    if f < 60:
        u = ease_out(span(f, 31, 52), 1.6)
        snap = pulse(f, CLAP, 5, 8)
        eye = [28 - 40 * u, 6 + 10 * u, 50 - 8 * u - 14 * snap]
        look = [0, 13 + 1.6 * u - 2 * pulse(f, 50, 4, 7), 2]
        return _dual_cam(eye, look, f, CLAP, 2.8, 1.8, decay=2.0, length=6)
    if f < 81:
        u = ease_out(span(f, 64, 80), 1.7)
        return [24 - 48 * u, 43 + 87 * u, 43 - 7 * u], [0, 5, -18 * u]
    if f < 140:
        widen = ease_out(span(f, 81, 106), 1.7)
        arc = ramp(f, 92, 106)
        eye = [24 - 76 * widen - 18 * arc, 5 + 22 * widen + 10 * arc, 47 + 55 * widen - 30 * arc]
        look = [0, 13 + 25 * widen + 6 * arc + 4 * pulse(f, 96, 10, 10), -23 * widen - 4 * arc]
        return _dual_cam(eye, look, f, BURST, 5.5, 3.6, decay=3.2, length=12)
    if f < 169:
        u = ease_out(span(f, 140, 169), 1.4)
        pos, _, _ = art.head_pose(f)
        return add3(pos, [52 - 9 * u, 11 - 5 * u, 5 + 16 * u]), add3(pos, [5, 3, 5])
    if f < 212:
        pull = ramp(f, 171, 181)
        swing = ramp(f, 182, 190)
        follow = ease_out(span(f, 190, 196), 1.5)
        eye = [98 + 41*pull - 43*swing - 15*follow, 17+11*pull-18*swing, 40+6*pull+17*swing+32*follow]
        look = [0, 30 + 7*pull - 15*swing + 3*follow, -17 - 16*pull + 45*swing + 4*follow]
        return _dual_cam(eye, look, f, ROAR, 8.2, 5.8, decay=3.2, length=11)
    if f < 265:
        u = span(f, 218, HIT)
        v = ease_out(span(f, HIT, 252), 1.5)
        eye = [61 + u * 5 + 16 * v, 12 + 10 * u - 7 * v, 119 - 48 * u + 9 * v]
        z = 39 + 4.6 * max(0, HIT - f)
        if f >= HIT:
            z = 44 + 42 * span(f, HIT, LAND) + 22 * ease_out(span(f, LAND, LAND+13))
        look = [0, 12 + 14 * pulse(f, 237, 11, 12) - 6 * v, z]
        eye, look = _dual_cam(eye, look, f, HIT, 8.2, 5.4, decay=3.8, length=14)
        return _dual_cam(eye, look, f, LAND, 4.2, 2.8, decay=2.4, length=7)
    u = smooth(span(f, 278, 293))
    return [72 - 36 * u, 11 + 9 * u, 36 - 42 * u], [0, 22 - 3.0 * u, -12 + 4.5 * u]


def roll(f):
    if f < 24:
        return -7.5 + 14.5 * span(f, 4, 23)
    if f < 60:
        return -6.0 + 18.0 * smooth(span(f, 31, CLAP)) - 9.0 * smooth(span(f, CLAP, 52))
    if f < 81:
        return -12.0 + 18.0 * smooth(span(f, 64, 80))
    if f < 140:
        return 14.5 - 24.0 * smooth(span(f, 81, 106)) + 3.0 * pulse(f, BURST, 4, 8)
    if f < 212:
        return -12.0 + 28.0 * smooth(span(f, 171, ROAR)) - 10.0 * smooth(span(f, ROAR, 196))
    if f < 265:
        return -8.0 + 26.0 * pulse(f, HIT, 7, 9) - 6.0 * smooth(span(f, HIT + 6, 252))
    return -9.0 + 13.0 * smooth(span(f, 278, 293))


def pack(folder, prefix, index, slots):
    path = DATA / folder
    code = ACT * 100 + index
    name = f"{prefix}{code}.pac"
    kit.write_pac(path / name, slots)
    kit.add_pack_entries(path / "pack.json", [{"code": code, "file": name}])


def motion():
    rig = "model/pac/cmr/cmr10200000.pac/00.nsbmd"
    cam = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll)

    def clips(suffix):
        return kit.clip_table([(n + suffix, a, b) for n, a, b in CUTS], .5)

    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA / rig).read_bytes()), ("01.nsbca", cam), ("02.ctb", kit.camera_clip_table(CUTS, .5))])

    def animate(folder, prefix, index, ctb, joints):
        data = author.build_nsbca(prefix, len(joints[0]["t"]), joints)
        pack(folder, prefix, index, [("00.bin", b""), ("01.ctb", ctb), ("02.nsbca", data),
                                     ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    animate("model/pac/bal_pac", "bal", 0, clips("_bl"), list(ball_track().values()))
    for size in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{size:02d}00.nsbmd")
        tracks = [{"t": [], "r": []} for n in nodes]
        ranges = []
        for role, poses, active in (("df", defender(nodes, size), DEFENSE), ("at", opponent(nodes, size), DRIBBLE)):
            for n, a, b in CUTS:
                start = len(tracks[0]["t"])
                if int(n) not in active:
                    for i, dest in enumerate(tracks):
                        dest["t"].append([0, -180, 0] if i == 0 else nodes[i]["t"])
                        dest["r"].append(nodes[i]["r"])
                    ranges.append((f"{n}_{role}_s0", start, start))
                    continue
                keys = range(a, b + 1)
                for dest, node in zip(tracks, nodes):
                    for channel in dest:
                        dest[channel].extend(poses[node["name"]][channel][k] for k in keys)
                ranges.append((f"{n}_{role}_s0", start, start + len(keys) - 1))
        animate("model/char/pcm", "pcm", size, kit.clip_table(ranges, .5), tracks)


def lettering():
    glyphs = [
        ("ゲン", 401, (24, 63), (18, 36)),
        ("ジュ", 255, (57, 90), (33, 47)),
        ("ウ", 343, (4, 23), (9, 17)),
        ("ストーム", 189, (81, 154), (45, 76)),
    ]
    assert "".join(g[0] for g in glyphs) == NAME
    banners, plates = wall.BANNERS, wall.PLATES
    banner = banners / f"mbv_c{SLOT}.png"
    pieces = [kit.cut_glyph(banners / f"mbv_c{i:03d}.png", kit.BANNER_INK, *b) for _, i, b, _ in glyphs]
    assert kit.lay_out(pieces, [1] * 3, 0)[1] <= 188
    kit.banner_png(banner, banners / "mbv_c189.png", pieces, [1] * 3, cell=192)
    meta = json.loads((banners / "mbv_c189.json").read_text())
    meta["Cells"][0]["w"] = 192
    banner.with_suffix(".json").write_text(json.dumps(meta, indent=2) + "\n")
    kit.add_pack_entries(banners / "pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    pieces = [kit.cut_glyph(plates / f"mbd_c{i:08d}.png", kit.PLATE_INK, *p) for _, i, _, p in glyphs]
    plate = f"mbd_c{SLOT:08d}.png"
    kit.plate_png(plates / plate, plates / "mbd_c00000189.png", pieces, [1] * 3)
    path = plates / "meson.build"
    text = path.read_text()
    if plate not in text:
        before = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        assert before in text
        path.write_text(text.replace(before, before + f"    '{plate}',\n"))


# Each cue plays once. Offsets inside the layers are seconds from the animation key.
SCORE = [
    (4, "stride", 0.23, 65, 0.10, 16364, [("4050", 8, 1.03, 1, 0)]),
    (12, "dribble", 0.23, 78, 0.10, 16364, [("2480", 10, .86, 1, 0), ("2680", 3, .97, .56, .044)]),
    (20, "step", 0.21, 62, 0.10, 16364, [("4050", 9, 1.19, 1, 0)]),
    (31, "gather", 0.48, 76, 0.17, 16000, [("4070", 3, 1.24, 1, 0)]),
    (43, "swing", 0.31, 89, 0.14, 18000, [("3290", 0, 1.14, 1, 0)]),
    (CLAP, "clap", 0.57, 120, 0.26, 22050, [("3290", 5, 1.24, 1, 0), ("3550", 7, 1.09, .77, .017)]),
    (50, "ripple", 0.72, 80, 0.29, 18000, [("1460", 1, .98, 1, 0), ("1460", 4, .8, .36, .32)]),
    (66, "undertow", 0.89, 94, 0.27, 16364, [("4170", 1, 1.22, .91, 0), ("0450", 0, 1.17, .75, .12)]),
    (81, "open", 0.35, 84, 0.15, 18000, [("0450", 3, 1.36, .86, 0), ("1460", 2, .95, .6, .028)]),
    (BURST, "breach", 1.07, 122, 0.39, 18000, [("113", 242, .85, 1, 0), ("4170", 2, .84, 1, .046),
                                      ("0450", 2, 1.43, .59, .17)]),
    (99, "call", 1.65, 105, 0.66, 14000, [("2480", 7, .63, .89, 0), ("4050", 5, .69, .57, .06)]),
    (118, "wash", 0.90, 75, 0.48, 18000, [("4170", 4, 1.26, .64, 0), ("1460", 5, .77, .53, .093)]),
    (GLINT, "glint", 0.82, 92, 0.46, 22050, [("3260", 9, 1.08, 1, 0), ("4120", 3, .79, .38, .017)]),
    (173, "inhale", 0.90, 90, 0.31, 22050, [("3550", 5, 1.37, .94, 0), ("0450", 4, 1.57, .68, .08)]),
    (ROAR, "roar", 1.47, 121, 0.48, 18000, [("3290", 3, .71, 1, 0), ("4070", 6, .81, .72, .06),
                                     ("3550", 6, .7, .54, .01)]),
    (192, "surge", 0.98, 103, 0.34, 16364, [("0450", 1, 1.02, 1, 0), ("4170", 0, .84, .62, .081)]),
    (HIT, "smash", 0.96, 127, 0.42, 18000, [("0450", 6, .96, .84, 0), ("2680", 11, .91, 1.42, 0),
                                   ("2560", 6, 1.04, 1.04, .022), ("4170", 5, .97, .46, .07)]),
    (LAND, "land", 0.76, 100, 0.44, 16364, [("2680", 5, 1.32, .86, 0), ("2480", 9, .81, .89, 0),
                                   ("4170", 3, 1.06, .46, .031)]),
    (279, "settle", 0.67, 57, 0.34, 16364, [("1460", 3, .61, 1, 0), ("0450", 7, 1.24, .29, .05)]),
    (GREET, "greeting", 1.17, 69, 0.57, 14000, [("2480", 8, .74, .65, 0), ("4420", 2, .94, .32, .12)]),
]
SOUNDS = [(name, seconds, volume, fade, layers) for _, name, seconds, volume, fade, _, layers in SCORE]
SOUND_RATES = {name: rate for _, name, _, _, _, rate, _ in SCORE}
CUES = [(frame, name) for frame, name, *_ in SCORE]


@kit.gate_draws
def script():
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    " + c for c in commands)

    add("set &L1, op_4011(1, 0)", "set &L2, op_4011(2, 0)", "set &L4, op_4012(2)",
        "fade_out 1", f"op_304a {ACT}", "op_3047", f'load_se_bank 2, "{BANK}"',
        "if eq(op_4003(L1), 1) {", "    op_3074 5", "}")
    players = [("L1", 2, "at", DRIBBLE), ("L2", 1, "df", DEFENSE)]
    for player, kind, _, _ in players:
        add(f"create_player {player}, 0, {kind}", f"load_player_motion {player}, 0",
            f"set_player_pos {player}, 0, 0.0, 0.0, 0.0")
    add("wait_chars_loaded &", "load_ball 0, 0", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0",
        "load_effect 0, 0, 4", "set_effect_mode 0, 4", "set_effect_pos 0, 128.0, 96.0, -150.0",
        "set_effect_scale 0, 8.0", 'play_effect_clip 0, "00", 1')
    for slot in EFFECTS:
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -300.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 370, 162",
        "show_sprite 0, 1", "op_3087 0, 50, 0", "op_3078 L2", "op_3079",
        "nameplate_create 0, L2, L4", "nameplate_show 1", "setup_end &",
        'set &L3, sub(op_4005("07_cm"), 12)', "fade_in 1 &")
    sounds = {s[0]: i for i, s in enumerate(SOUNDS, 1)}
    for n, start, end in CUTS:
        cut = int(n)
        add("timeline 0 {", "    at_frame 0 {")
        add(f"        set_effect_mode 0, {4 if cut in (0, 3, 5, 6) else 0} &")
        for player, _, role, active in players:
            add(f'        play_player_clip {player}, 0, "{n}_{role}_s0" &',
                f"        op_3083 {player}, 0, {int(cut in active)} &")
        add(f'        play_ball_clip 0, "{n}_bl" &', f"        op_3081 0, {int(cut in DRIBBLE)} &")
        for slot, active in EFFECTS.items():
            if cut in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
            else:
                add(f"        set_effect_pos {slot}, 0.0, -300.0, 0.0 &")
        add(f'        op_3048 "{n}_cm" &', "    }")
        # DSE begins playback three display frames before the corresponding 3D key.
        events = [(2 * (t - start) + (0 if cut == 0 else 3), f"play_se 2, {sounds[name]} &")
                  for t, name in CUES if start <= t <= end]
        if cut == 1:
            events += [(6, "move_sprite 0, 128, 162, 14")]
        if cut == 2:
            events += [(4, "op_3077 1 &")]
        if cut == 6:
            events += [(44, "move_sprite 0, -115, 162, 16")]
        lines.append(wall._format_at_frames(events).rstrip())
        if cut == 7:
            add("    at_frame L3 {", "        fade_out 1", "    }")
        add("}")
    add("if eq(op_4013(), 1) {", "    play_se 0, 31 &", "}", "else 1 {", "    play_se 0, 32 &", "}",
        "free_player L1, 0", "free_player L2, 0", "free_ball 0", *(f"free_effect {i}" for i in range(4)),
        "free_sprite 0", "nameplate_destroy", "switch op_401a() {", "    case 2, 1, 2, 8",
        "    op_304d L1, L2", "    break 2", "}", "op_304c")
    return "\n".join(lines) + "\n}\n"


def main():
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("name", "category", "actCode")):
        raise ValueError(f"CMD {SLOT} is occupied")
    commands[SLOT] = dict(commands[394], id=SLOT, name=NAME, actCode=ACT, growthType=103, tpCost=60, power=100,
                          description="[風/かぜ]　ＴＰ６０　[１人/ひとり]\nディフェンス[技/わざ]")
    game.save_commands(commands)
    lettering()
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    wall_sfx.install_bank(BANK, SOUNDS, rates=SOUND_RATES)
    motion()
    art.build(sys.modules[__name__])


if __name__ == "__main__":
    main()
