"""Build クラウンヘッド and its shoot-block variant for the custom-moves ROM."""

import math
import sys
from math import cos, pi

import hissatsu_kit as kit
import twin_raion_art as audio
import wall_sfx
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import (DATA, add3, ease_out, lerp, lerp3, pulse,
                          scale3, shake, shake_dual, smooth, span, sub3, transpose)
from nitro import author
from nitro.author import euler, mul3

SLOT, ACT, BANK = 494, 109710, "3D_9710"
NAME = "クラウンヘッド"
FLICK, LEAP, REVEAL, CROWN = 10, 45, 46, 62
SLAM, HIT, RELEASE, LAND = 78, 82, 91, 105
FLIGHT_SPEED = 1.3
CHASE, RUSH, END, INTERCEPT = 113, 140, 157, 158
CUTS = [("00", 0, 27), ("01", 28, HIT+1), ("02", HIT+2, 92),
        ("03", 93, CHASE-1), ("04", CHASE, RUSH-1), ("05", RUSH, END),
        ("06", INTERCEPT, INTERCEPT+29)]
FRAMES = CUTS[-1][2]+1
EFFECTS = {1: (1, 2, 3), 2: (2, 3, 4, 5, 6), 3: (0, 1, 3)}
SPEED = {"00": .40625, "02": .5, "03": .40625*FLIGHT_SPEED,
         "04": .5*FLIGHT_SPEED, "05": .5*FLIGHT_SPEED, "06": .40625}
HEAD = ["head", "chest", "waist", "root"]
BROW = [0, 3.65, 4.98]


def ramp(f, a, b):
    return smooth(span(f, a, b))


def jump(f):
    if f >= LAND:
        return 0
    t = span(f, LEAP, HIT)
    fall = span(f, RELEASE, LAND)
    drop = .15*max(0, f-HIT)
    return 36.55*t + 100*t*(1-t) - drop - (36.55-.15*(LAND-HIT))*fall**2


def body(f):
    z = (-2.4*(1-span(f, 0, FLICK))**2 + 1.4*ramp(f, FLICK, 32)
         - 1.55*pulse(f, 40, 7, 5) + 22*span(f, LEAP, HIT)
         + 1.3*ramp(f, SLAM, HIT) + 2.6*ramp(f, HIT+4, RELEASE)
         + 1.25*max(0, min(f, LAND)-RELEASE) + 1.4*ease_out(span(f, LAND, LAND+3), 2))
    return [0, jump(f), z]


def pitch(f):
    return (12 - 36*ramp(f, 9, 28) + 26*pulse(f, 40, 10, 6)
            - 19*ramp(f, 61, SLAM) + 66*span(f, SLAM, HIT)**2
            + 6*ramp(f, HIT+4, RELEASE) + 48*pulse(f, 98, 7, 7)
            - 32*ramp(f, 100, LAND) + 19*pulse(f, LAND+3, 3, 5))


def neck(f):
    arch = ramp(f, 54, SLAM)
    snap = span(f, SLAM, HIT)**1.75
    drive = ramp(f, HIT+4, RELEASE)
    finish = ease_out(span(f, RELEASE, 103), 2)
    return add3(body(f), [0, 19-4.2*arch+3.5*snap-1.1*drive-9.4*finish,
                          -7.3*arch+11.4*snap+1.8*drive+2.3*finish])


def on_head(f, point):
    return add3(neck(f), kit.apply3(point, euler([pitch(f), 0, 0])))


def compression(f):
    return ramp(f, HIT, HIT+2)*(1-ramp(f, RELEASE-2, RELEASE+1))


def contact(f):
    normal = kit.apply3([0, 0, 1], euler([pitch(f), 0, 0]))
    return add3(on_head(f, BROW), scale3(normal, 2.21-.91*compression(f)))


def player(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    waist = joints["waist"]
    height = waist["t"][0][1]
    hip = joints["leg1L"]["t"][0][0]

    def pose(name, *keys):
        joints[name]["r"] = [euler(v) for v in kit.pose_track([(f, list(v)) for f, *v in keys], FRAMES)]

    pose("waist", (0, 12, -9, 4), (6, 5, 17, 6), (16, -14, -22, 9), (28, -5, -12, 4),
         (40, 34, -16, 7), (46, -6, 13, -6), (53, -10, 7, 1), (65, -19, -9, 3),
         (SLAM, -31, -13, 3), (80, -18, -7, 0), (HIT, 14, 5, -2), (87, 15, 6, -2),
         (RELEASE, 26, 7, -5), (98, 64, 14, -9), (LAND, 13, -8, 3),
         (LAND+3, 36, -11, 5), (115, 9, 0, 0))
    pose("chest", (0, 12, 12, 0), (7, 4, -32, -8), (16, -8, 29, 2), (28, -4, 14, 3),
         (40, 25, 22, -4), (46, -9, -22, 3), (53, -11, 4, 1), (65, -23, 12, -4),
         (SLAM, -32, 18, -3), (80, -17, 7, 3), (HIT, 17, -7, 2), (88, 18, -8, 3),
         (RELEASE, 24, -11, 3), (98, 28, -19, 6), (LAND, 9, 13, -1),
         (LAND+3, 19, 15, -4), (115, 4, 4, 0))
    for side, sign in (("R", -1), ("L", 1)):
        lead = int(side == "R")
        pose("arm1"+side, (0, 0, 39, -sign*48), (9, 6, 43, -sign*19), (17, 0, -42, -sign*23),
             (30, 0, -sign*12, -sign*66), (40, -11, sign*77, -sign*53),
             (44, 0, -sign*43, -sign*62), (48, 10, -sign*(67-31*lead), sign*(35-83*lead)),
             (56, 5, -sign*32, -sign*(26+lead*21)), (66, -5, -sign*14, -sign*(8+lead*8)),
             (SLAM, 0, -sign*51, sign*4),
             (HIT, 0, sign*43, -sign*27), (88, 0, sign*46, -sign*23),
             (94, 10, sign*77, -sign*7), (99, 5, sign*41, sign*22),
             (LAND, 0, -sign*(61-74*lead), -sign*30), (LAND+3, 0, -sign*42, -sign*51),
             (115, 0, sign*9, -sign*65))
        pose("arm2"+side, (3, 0, -sign*66, sign*18), (13, 0, -sign*29, sign*3),
             (40, 0, -sign*19, sign*5), (46, 0, -sign*39, sign*(54-34*lead)), (55, 0, -sign*43, sign*26),
             (66, 0, -sign*43, sign*9), (SLAM, 0, -sign*42, sign*30),
             (HIT, 0, -sign*14, sign*8), (96, 0, -sign*8, sign*3),
             (LAND, 0, -sign*37, sign*23), (115, 0, -sign*19, sign*4))
        pose("leg1"+side, (42, -27, 0, sign*9), (45, 14-73*lead, 0, sign*8),
             (50, 26-124*lead, 0, sign*13), (60, 38-56*lead, 0, sign*11),
             (SLAM, 65-10*lead, 0, sign*13),
             (HIT, -42-21*lead, 0, sign*8), (88, -48-21*lead, 0, sign*9),
             (95, -62-17*lead, 0, sign*13), (99, -24-30*lead, 0, sign*13),
             (103, -19-52*lead, 0, sign*9))
        pose("leg2"+side, (41, 79, 0, 0), (45, 72*lead+3, 0, 0), (50, 41+57*lead, 0, 0), (61, 92, 0, 0),
             (SLAM, 101+13*lead, 0, 0), (HIT, 22+17*lead, 0, 0), (92, 9, 0, 0),
             (100, 71-18*lead, 0, 0), (LAND, 48, 0, 0))
        pose("leg3"+side, (38, 9, 0, 0), (46, 47, 0, 0), (66, 38, 0, 0),
             (85, 17, 0, 0), (100, 41, 0, 0))

    flick = kit.pose_track([(0, [-1.4, 5, -4]), (5, [-2, 4, -3]), (8, [-2.1, 1.9, .15]),
                            (10, [-1.8, 1.76, 2.2]), (13, [-1.6, 5, 5.8]), (17, [-1.5, 8, 6.7]),
                            (26, [-1.8, 5, 1.9]), (34, [-2.2, 1.78, -1.5]),
                            (41, [-2.2, 1.78, -1.5]), (45, [-2, 5, 2.3])], FRAMES)
    fit = [0, -1.32, .21] if size == 1 else [0, 0, 0]
    for f in range(INTERCEPT):
        joints["root"]["t"][f] = body(f)
        drop = 1.85*pulse(f, 7, 7, 8) + (3.4 if size == 2 else 4.7)*pulse(f, 41, 10, 4)
        drop += 1.25*ramp(f, 101, LAND) + (2.2 if size == 2 else 3.1)*pulse(f, LAND+3, 3, 7)
        waist["t"][f] = [1.05*pulse(f, 13, 11, 12), height-drop+1.6*ramp(f, 43, LEAP)*(1-ramp(f, LEAP, 50)), 0]
        chest = mul3(joints["chest"]["r"][f], waist["r"][f])
        joints["head"]["r"][f] = mul3(euler([pitch(f), 0, 0]), transpose(chest))
        lag = max(0, f - 2)
        drag = (pitch(f) - pitch(lag)) * 1.45 + 32*pulse(f, LEAP+3, 4, 8) + 46*pulse(f, HIT+2, 3, 9) - 28*pulse(f, LAND+2, 3, 7)
        for nm, k_hair, side_z in (("hair_buck", 0.9, 0.0), ("hailL", 0.65, -0.4), ("hairR", 0.65, 0.4),
                                   ("mant1", 1.15, 0.0), ("mant2", 0.85, 0.0)):
            if nm in joints:
                joints[nm]["r"][f] = mul3(euler([drag * k_hair, 0, drag * side_z]), joints[nm]["r"][f])
        if f <= LEAP+1:
            push = ramp(f, 43, LEAP)
            ankle = [hip+.65, 1.78+1.6*push-jump(f), .65+.95*push-body(f)[2]]
            kit.place_foot(joints, "L", f, ankle, 1-ramp(f, LEAP, 47), euler([45*push, 0, 0]))
            toe = pulse(f, FLICK, 5, 8)
            kit.place_foot(joints, "R", f, flick[f], 1-ramp(f, 41, LEAP),
                           euler([13*toe-21*pulse(f, 12, 5, 7), -49*toe, -8*toe]))
        if LEAP < f < LAND:
            correction = sub3(on_head(f, fit), kit.world_point(joints, HEAD, f))
            align = ramp(f, LEAP, LEAP+7)*(1-ramp(f, 98, LAND))
            joints["root"]["t"][f] = add3(body(f), scale3(correction, align))
        if f >= LAND-5:
            remaining = body(LAND)[2]-body(f)[2]
            rear = 1.6*(1-ramp(f, LAND, LAND+1))
            kit.place_foot(joints, "R", f, [-hip-.65, 1.78, remaining+2.2],
                           ramp(f, LAND-5, LAND), kit.yaw(-9))
            kit.place_foot(joints, "L", f, [hip+.65, 1.78+rear, remaining-.9],
                           ramp(f, LAND-5, LAND+1), kit.yaw(9))
    for f in range(INTERCEPT, FRAMES):
        for joint in joints.values():
            joint["t"][f] = joint["t"][28]
            joint["r"][f] = joint["r"][28]
    return joints


def ball(f):
    if f < FLICK:
        return [-1.9, 2, 5.75-.9*(1-span(f, 0, FLICK))**2]
    if f < HIT:
        u = span(f, FLICK, HIT)
        return [lerp(-1.9, 0, u), lerp(2, contact(HIT)[1], u)+155*u*(1-u),
                lerp(5.75, contact(HIT)[2], u)]
    if f <= RELEASE:
        return contact(f)
    if f <= END:
        if f < CHASE:
            dt = f-RELEASE
            return add3(contact(RELEASE), [0, -.59*dt, 3.3*dt+.22*dt*dt])
        if f < RUSH:
            return [0, 46-.73*(f-CHASE), -190+16.5*(f-CHASE)]
        return [0, 38-.37*(f-RUSH), -180+20.0*(f-RUSH)]
    return lerp3([0, 32, 247], [0, 48, 140], span(f, INTERCEPT, FRAMES))


# Eye and aim offsets share one uninterrupted track from the plant to contact.
EYE = kit.pose_track([(28, [-42, 6, 30]), (40, [-37, 3, 23]), (45, [-42, 2, 27]),
                      (50, [-31, -7, 32]), (57, [-7, 10, 32]), (61, [-3, 16, 29]),
                      (68, [-22, 12, 25]), (75, [-48, 7, 15]), (HIT, [-39, 16, -1])], FRAMES)
AIM = kit.pose_track([(28, [0, 12, 1]), (40, [0, 8, 1]), (45, [0, 10, 1]),
                      (50, [0, 15, 1]), (57, [0, 22, -1]), (62, [0, 22, -3]),
                      (69, [0, 19, -3]), (76, [0, 18, 1]), (HIT, [0, 18.5, 6])], FRAMES)


def _impact_jolt(f, beat, eye_amp, look_amp, length=8):
    if f < beat or f > beat + length:
        return [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
    dt = f - beat
    sgn = 1.0 if (dt % 2 == 0) else -1.0
    env = math.exp(-dt / 2.6)
    e = [eye_amp * env * sgn, eye_amp * 0.72 * env * (-sgn if dt % 3 == 0 else sgn), eye_amp * 0.35 * env * sgn]
    l = [look_amp * env * (-sgn), look_amp * 0.80 * env * sgn, look_amp * 0.30 * env * (-sgn)]
    return e, l


def camera(f):
    if f < 28:
        u = ease_out(span(f, 0, 17))
        lift = ramp(f, 9, 27)
        eye = [14+10*u, 3+11*lift, 23-18*u]
        e_sh, l_sh = shake_dual(f, FLICK, 1.2, 0.8, decay=1.8, length=7)
        return add3(eye, e_sh), add3([-1, 4.7+15*lift, 3+lift*4], l_sh)
    if f < HIT+2:
        e1, l1 = shake_dual(f, LEAP, 2.4, 1.7, decay=2.0, length=8)
        e2, l2 = _impact_jolt(f, LEAP, 1.8, 1.2, length=6)
        e3, l3 = _impact_jolt(f, HIT, 3.6, 2.6, length=8)
        return add3(add3(body(f), EYE[f]), add3(add3(e1, e2), e3)), add3(add3(body(f), AIM[f]), add3(add3(l1, l2), l3))
    if f < 93:
        e1, l1 = _impact_jolt(f, HIT, 4.2, 3.0, length=10)
        e2, l2 = _impact_jolt(f, RELEASE, 4.4, 3.2, length=6)
        eye = [-44+8*ramp(f, HIT, 89), 47, 46]
        target = [0, 55.7-3.7*ramp(f, 86, RELEASE), 32+4*ramp(f, 86, RELEASE)]
        return add3(eye, add3(e1, e2)), add3(target, add3(l1, l2))
    if f < CHASE:
        u = span(f, 93, CHASE)
        eye = [-50-95*u, 43-11*u, 56+75*u]
        target = lerp3([0, 47-26*u, 38], ball(f), .52 + .42*u)
        e1, l1 = _impact_jolt(f, 93, 4.5, 3.2, length=8)
        e2, l2 = _impact_jolt(f, LAND, 2.2, 1.5, length=6)
        return add3(eye, add3(e1, e2)), add3(target, add3(l1, l2))
    if f < RUSH:
        u = span(f, CHASE, RUSH)
        e_sh, l_sh = shake_dual(f, CHASE, 1.4, 1.1, decay=1.8, length=6)
        return add3(add3(ball(f), [-46+18*u, -6+9*u, 36-22*u]), e_sh), add3(add3(ball(f), [0, 0, -6+4*u]), l_sh)
    if f <= END:
        u = span(f, RUSH, END)
        eye = lerp3([-34, 6, 36], [-16, 2, -22], u)
        aim = lerp3([0, -1.5, 7], [0, 1, -4.5], u)
        e_sh, l_sh = shake_dual(f, RUSH, 1.6, 1.2, decay=1.8, length=6)
        return add3(add3(ball(f), eye), e_sh), add3(add3(ball(f), aim), l_sh)
    u = span(f, INTERCEPT, FRAMES)
    return add3(ball(f), [-25-9*u, 3, -118+118*ease_out(u, 1.6)]), add3(ball(f), [0, 0, 10*u])


def roll(f):
    return (-8*pulse(f, 17, 17, 11) + 10*pulse(f, 50, 8, 10) - 7*pulse(f, 65, 7, 5)
            - 14*pulse(f, SLAM, 9, 5) + 17*pulse(f, HIT+1, 3, 7)
            + 20*pulse(f, 95, 5, 18) - 16*pulse(f, 120, 7, 20) + 14*pulse(f, 148, 8, 10))


def pack(folder, prefix, slot, files):
    code = ACT*100 + slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(DATA / folder / name, files)
    kit.add_pack_entries(DATA / folder / "pack.json", [{"code": code, "file": name}])


def clips(suffix, cuts=CUTS):
    return author.build_ctb([(n+suffix, a, b, SPEED.get(n, .5)) for n, a, b in cuts])


def motion():
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", data),
                                    ("02.ctb", clips("_cm"))])

    def animate(folder, prefix, slot, suffix, joints):
        data = author.build_nsbca(prefix, FRAMES, list(joints.values()))
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    for size in range(3):
        animate("model/char/pcm", "pcm", size, "_at_s0", player(size))
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    waist = joints["waist"]
    waist["s"] = []
    spin = kit.IDENTITY
    for f in range(FRAMES):
        waist["t"][f] = ball(f)
        if f <= FLICK:
            spin = euler([f*2, 0, 0])
        elif f < HIT:
            spin = mul3(spin, euler([-17, 4, 0]))
        elif f <= RELEASE:
            spin = euler([pitch(f), 0, 0])
        else:
            spin = mul3(spin, euler([49, 4, 0]))
        crush = compression(f)
        streak = pulse(f, RELEASE+4, 3, 16)
        size = 1+.19*pulse(f, HIT, 16, 13)
        waist["s"].append(scale3([1+.19*crush, 1+.19*crush, 1-.34*crush], size))
        if streak:
            waist["s"][f] = [1, 1, 1+1.02*streak]
            spin = euler([4, 0, 36*f])
        elif CHASE <= f <= END:
            waist["s"][f] = [0.84, 0.84, 1.62]
            spin = euler([4, 0, 42*f])
        waist["r"][f] = spin
    animate("model/pac/bal_pac", "bal", 1, "_bl", joints)


def lettering():
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    banner = banners / f"mbv_c{SLOT}.png"
    plate = plates / f"mbd_c{SLOT:08d}.png"
    parts = [(290, (71, 108), (38, 54)), (392, (64, 110), (32, 49)), (304, (92, 151), (50, 77))]
    letters = [kit.cut_glyph(banners / f"mbv_c{i}.png", kit.BANNER_INK, *x) for i, x, _ in parts]
    menu = [kit.cut_glyph(plates / f"mbd_c{i:08d}.png", kit.PLATE_INK, *y) for i, _, y in parts]
    kit.banner_png(banner, banners/"mbv_c304.png", letters, [4, 4])
    banner.with_suffix(".json").write_bytes((banners/"mbv_c304.json").read_bytes())
    kit.add_pack_entries(banners/"pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    mark = kit.cut_glyph(plates/"mbd_c00000304.png", {kit.PLATE_MARK}, 0, 112)
    kit.plate_png(plate, plates/"mbd_c00000304.png", menu, [2, 2], mark=mark)
    path = plates / "meson.build"
    text = path.read_text()
    if plate.name not in text:
        prev = f"    'mbd_c{SLOT-1:08d}.png',\n"
        assert prev in text
        path.write_text(text.replace(prev, prev + f"    '{plate.name}',\n"))


SOUNDS = [
    ("boot", .21, 87, .08, [("1350", 11, 1, 1, 0)]),
    ("set", .22, 94, .09, [("1350", 12, 1, 1, 0)]),
    ("steel", .68, 113, .32, [("010", 52, 1.13, 1, 0), ("015", 51, .81, .8, .012)]),
    ("strain", .43, 100, .17, [("0950", 3, 1.33, 1, 0), ("3450", 3, 1.43, .63, .02)]),
    ("crack", .33, 120, .18, [("1350", 16, .96, 1, 0), ("0950", 2, 1.25, .84, 0)]),
    ("plant", .28, 96, .13, [("4050", 8, .74, 1, 0), ("2680", 3, .89, .53, .01)]),
    ("swing", .27, 90, .11, [("4220", 5, 1.18, 1, 0)]),
    ("flick", .36, 103, .17, [("2480", 10, 1.31, 1, 0), ("4050", 1, 1.26, .65, 0), ("2330", 6, 1.42, .58, .03)]),
    ("hop", .47, 109, .21, [("4020", 1, 1.17, 1, 0), ("4270", 9, 1.16, .54, 0)]),
    ("rise", .7, 88, .27, [("3450", 3, 1.18, 1, 0), ("4070", 3, 1.2, .55, .03)]),
    ("draw", .5, 89, .18, [("3450", 6, 1.15, 1, 0), ("2330", 1, 1.09, .63, 0)]),
    ("crown", .29, 92, .07, [("1260", 17, 1.65, 1, 0), ("3600", 3, 1.45, .65, 0)]),
    ("glint", .48, 65, .27, [("015", 51, 1.3, 1, 0)]),
    ("whip", .32, 111, .16, [("3290", 0, 1.24, 1, 0), ("4220", 5, 1.35, .87, .03)]),
    ("head", .49, 127, .28, [("0950", 4, .96, 1, 0), ("4050", 1, .89, .76, 0), ("2680", 11, .93, .72, 0)]),
    ("blast", .71, 121, .37, [("0950", 5, 1.04, 1, 0), ("2610", 4, 1.07, .84, 0)]),
    ("flight", 2.1/FLIGHT_SPEED, 101, .58/FLIGHT_SPEED, [("111", 200, .77, 1, 0), ("064", 291, .52, .65, 0)]),
    ("incoming", 1.12, 91, .33, [("064", 291, 1.11, 1, 0)]),
]
CUES = [
    (2, "boot"), (6, "swing"), (FLICK, "flick"), (16, "rise"), (27, "draw"),
    (34, "set"), (39, "plant"), (43, "swing"), (LEAP, "hop"), (LEAP, "crack"), (47, "rise"),
    (REVEAL+5, "crown"), (CROWN, "steel"), (CROWN+3, "glint"), (69, "strain"), (74, "draw"),
    (SLAM, "whip"), (HIT, "head"), (HIT, "crack"), (HIT+3, "strain"),
    (RELEASE, "blast"), (RELEASE, "flight"), (INTERCEPT, "incoming"), (INTERCEPT+25, "swing")
]


def ring_metal(cue):
    name, data, rate, velocity = cue
    samples = kit.dse_decode_adpcm(data)
    mix = samples.copy()
    peak = max(map(abs, samples))
    tuning = 1.5 if name == "glint" else 1
    for hz, gain in ((988, .48), (1494, .43), (2650, .31), (3890, .13)):
        decay = 1 - 9/rate
        feedback = 2*decay*cos(2*pi*hz*tuning/rate)
        previous = current = 0
        response = []
        for i, value in enumerate(samples):
            strike = value*max(0, 1-i/(.043*rate))
            previous, current = current, strike + feedback*current - decay**2*previous
            response.append(current)
        level = gain*peak/max(map(abs, response))
        mix = [x+y*level for x, y in zip(mix, response)]
    return name, kit.dse_encode_adpcm(audio.normalise(mix, 24100)), rate, velocity


def sounds():
    rates = {name:22050 if name in ("head", "blast", "steel", "flick") else 16364 for name, *_ in SOUNDS}
    peaks = {"crack": 21100, "plant": 18900, "strain": 19100, "flick": 24600, "rise": 21400,
             "swing": 19300, "flight": 22200, "incoming": 21300, "steel": 24000, "draw": 20800,
             "crown": 23700, "blast": 24800, "hop": 23500}
    directory = DATA / "sound"
    cues = wall_sfx.render_bank(directory, SOUNDS, rates=rates, peaks=peaks, reverb=False)
    cues = [ring_metal(cue) if cue[0] in ("steel", "glint") else cue for cue in cues]
    audio.install_bank(directory, BANK, cues, tune_to_rate=True)


@kit.gate_draws
def script(block):
    y = 135 if block else 162
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    "+c for c in commands)

    add("set &L1, op_4009()", "set &L3, op_400b()", "fade_out 1", f"op_304a {ACT}", "op_3047",
        f'load_se_bank 2, "{BANK}"', "if eq(op_4003(L1), 2) {", "    op_3074 5", "}",
        "create_player L1, 0, 1", "load_player_motion L1, 0", "set_player_pos L1, 0, 0.0, 0.0, 0.0",
        "load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0",
        "load_effect 0, 0, 4", "set_effect_mode 0, 4", "set_effect_pos 0, 128.0, 96.0, -150.0",
        "set_effect_scale 0, 8.0", 'play_effect_clip 0, "00", 1')
    for i in EFFECTS:
        add(f"load_effect {i}, {i}", f"set_effect_pos {i}, 0.0, -400.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', f"set_sprite_pos 0, 360, {y}", "show_sprite 0, 1",
        "op_3087 0, 50, 0")
    if block:
        add('load_sprite 1, "mbv_c004"', "set_sprite_pos 1, 256, 157", "show_sprite 1, 1")
    add("op_3078 L1", "op_3079", "nameplate_create 0, L1, L3", "nameplate_show 1", "setup_end &",
        'set &L2, sub(op_4005("05_cm"), 10)', "fade_in 1 &")
    sounds = {s[0]:i for i, s in enumerate(SOUNDS, 1)}
    for cut in [6 if block else 0, 1, 2, 3, 4, 5]:
        n, first, last = CUTS[cut]
        add("timeline 0 {", "    at_frame 0 {")
        if cut not in (4, 5):
            add(f'        play_player_clip L1, 0, "{n}_at_s0" &',
                f"        op_3083 L1, 0, {int(cut in (0, 1, 3))} &")
        add(f'        play_ball_clip 0, "{n}_bl" &', f"        op_3081 0, {int(cut==0)} &",
            f"        set_effect_mode 0, {0 if cut in (0, 1) else 4} &")
        for slot, active in EFFECTS.items():
            if cut in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
            else:
                add(f"        set_effect_pos {slot}, 0.0, -400.0, 0.0 &")
        add(f'        op_3048 "{n}_cm" &', "    }")
        speed = SPEED.get(n, .5)
        events = [(max(1, round((f-first)/speed)-1), f"play_se 2, {sounds[name]} &")
                  for f, name in CUES if first <= f <= last]
        if cut in (0, 6):
            events.append((21, f"move_sprite 0, 128, {y}, 17"))
        if cut == 1 and block:
            events.append((round((REVEAL-first)/speed), "move_sprite 1, 48, 157, 10"))
        if cut == 1:
            events.append((round((HIT-first)/speed), "op_3077 3 &"))
        if cut == 5:
            events.append((3, f"move_sprite 0, -104, {y}, 16"))
            if block:
                events.append((3, "move_sprite 1, -160, 157, 16"))
        for tick, command in sorted(events):
            add(f"    at_frame {tick} {{", "        "+command, "    }")
        if cut == 5:
            add("    at_frame L2 {", "        fade_out 1", "    }")
        add("}")
        if cut == 3:
            add("free_player L1, 0")
    add("free_ball 0", *(f"free_effect {i}" for i in range(4)), "free_sprite 0")
    if block:
        add("free_sprite 1")
    add("nameplate_destroy", "op_304c")
    return "\n".join(lines)+"\n}\n"


def main():
    import crown_head_art

    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    commands[SLOT] = dict(commands[304], id=SLOT, name=NAME, actCode=ACT, growthType=202, actCodeAlt=ACT+9,
                          tpCost=29, power=36, description="[山/やま]　ＴＰ２９　[１人/ひとり]　ＳＢ\nシュート[技/わざ]")
    game.save_commands(commands)
    lettering()
    motion()
    crown_head_art.build(sys.modules[__name__])
    store = Store()
    for code in (ACT, ACT+9):
        (store.save if code in store.codes() else store.create)(code, script(code!=ACT))
    sounds()


if __name__ == "__main__":
    main()
