"""Build マルチプライドライブ, a solo Forest shot, and its in-game effects."""

import math
import sys

import hissatsu_kit as kit
import twin_raion_art as audio
import multiply_drive_art as art
from hissatsu_kit import (
    DATA, add3, blend_rotation, cross, dot, ease_out,
    lerp, lerp3, pulse, scale3, shake, shake_dual, smooth, span, sub3, transpose, unit,
)
from actscript.store import Store
from gamedata import GameData
from nitro import author

ACT = 109760
SLOT = 489
BANK = "3D_9760"
NAME = "マルチプライドライブ"
CUTS = [
    ("00", 0, 31), ("01", 32, 60), ("02", 61, 94), ("03", 95, 138),
    ("04", 139, 162), ("05", 163, 181), ("06", 182, 221), ("07", 222, 239),
]
FRAMES = CUTS[-1][2] + 1
TOUCHES = (13, 42, 78)
GRAB, TWIST, BREAK = 103, 121, 131
JUMP, HIT, RELEASE = 152, 168, 174
SPEED = (.5625, .625, .625, .425, .75, .5, .8125, .625)


def clip_table(clips):
    return author.build_ctb([(n, a, b, SPEED[int(n[:2])]) for n, a, b in clips])


def compression(f):
    return (0.0, 0.34, 0.34, 0.34, 0.44, 0.32, 0.0)[f - HIT]


def strike_point(f):
    z = (19.12, 19.9, 19.9, 19.9, 20.9, 22.6, 25.09)[f - HIT]
    return [-2, 23 - 0.23 * size(f), z]


def curve(u):
    rise = math.sin(math.pi * min(u / 0.88, 1)) ** 2
    return [-2 - 9 * u, 23 + 64 * rise + 75 * u * (1 - u) ** 4 - 9 * u, 27 + 495 * u]


def progress(f):
    if f <= 182:
        return 0.168 * span(f, RELEASE, 182) ** 1.04
    if f <= 222:
        return lerp(0.168, 0.82, span(f, 182, 222))
    return lerp(.82, 1.0, span(f, 222, 239) ** 1.08)


def ball(f):
    if f >= RELEASE:
        return curve(progress(f))
    if f >= HIT:
        return add3(strike_point(f), scale3([0, 0.23, 1.91 * (1 - compression(f))], size(f)))
    for a, b, start, end, height in [
        (0, 13, [-1, 13, 7], [-2, 6, 7], 1.8),
        (13, 42, [-2, 6, 7], [2, 9, 10], 12),
        (42, 78, [2, 9, 10], [-2, 14, 16], 23),
        (78, HIT, [-2, 14, 16], [-2, 23, 34.4], 88),
    ]:
        if f <= b:
            t = span(f, a, b)
            return add3(lerp3(start, end, t), [0, height * 4 * t * (1 - t), 0])


def size(f):
    if f >= RELEASE:
        return 1
    if f >= HIT:
        return 8 - 7 * span(f, HIT + 4, RELEASE) ** 2
    return 1 + sum((2 ** i) * ease_out(span(f, beat, beat + 7), 2) for i, beat in enumerate(TOUCHES))


def ball_track():
    track = {"t": [], "r": [], "s": []}
    for f in range(FRAMES):
        r = author.euler([f * 26, f * 6, -f * 3])
        scale = [size(f)] * 3
        if f >= RELEASE:
            u = progress(f)
            r = author.mul3(author.axis(2, f * 59), kit.aim(sub3(curve(u + 0.001), curve(u))))
            if f >= 222:
                scale = [0.82, 0.82, 1.72]
            else:
                scale = [1, 1, 1 + 1.35 * pulse(f, RELEASE + 2, 2, 14)]
        elif f >= HIT:
            r = author.axis(2, 12 * min(f, HIT + 1))
            depth = 1 - compression(f)
            width = depth ** -0.38
            scale = scale3([width, width, depth], size(f))
        else:
            press = sum(pulse(f, beat, 2, 3) for beat in TOUCHES)
            scale = scale3([1 + 0.12 * press, 1 - 0.20 * press, 1 + 0.1 * press], size(f))
        for key, value in zip(track, (ball(f), r, scale)):
            track[key].append(value)
    return track


def keys(*poses):
    return kit.pose_track([(p[0], list(p[1:])) for p in poses], FRAMES)


def wrist_turn(f):
    return smooth(span(f, TWIST - 5, TWIST))


def grip(joints, f, side, weight):
    twist = wrist_turn(f)
    sign = 1 if side == "L" else -1
    upper, fore, hand = [joints["arm" + n + side] for n in "123"]
    shoulder = upper["t"][f]
    a, b = abs(fore["t"][f][0]), abs(hand["t"][f][0])
    span_arm = a + b
    shoulder_extra = max(0, abs(shoulder[0]) - 0.5 * span_arm)
    draw = smooth(span(f, GRAB + 2, TWIST - 5))
    thrust = smooth(span(f, BREAK - 3, BREAK))
    height = -0.14 - 0.18 * draw + 0.47 * twist - 0.27 * thrust
    forward = 0.69 - 0.18 * draw + 0.11 * twist + 0.12 * thrust
    target = [(0.09 + 0.10 * twist - 0.06 * draw) * span_arm, shoulder[1] + height * span_arm,
              span_arm * (forward - sign * 0.065) - shoulder_extra]
    if side == "R":
        target[0] -= 0.11 * span_arm
        target[1] -= 0.12 * span_arm
    reach = sub3(target, shoulder)
    length = min(math.hypot(*reach), 0.995 * span_arm)
    direction = unit(reach)
    pole = [sign, -0.72 + sign * 1.38 * twist, 0]
    outward = unit(sub3(pole, scale3(direction, dot(pole, direction))))
    along = (a * a - b * b + length * length) / (2 * length)
    elbow = add3(scale3(direction, along), scale3(outward, math.sqrt(max(0, a * a - along * along))))
    x = scale3(unit(elbow), sign)
    z = unit(sub3(direction, scale3(x, dot(direction, x))))
    bend = math.acos((length * length - a * a - b * b) / (2 * a * b))
    upper_rot = kit.basis(x, cross(z, x), z)
    fore_rot = author.axis(1, -sign * math.degrees(bend))
    if side == "R":
        palm = unit([-0.83, -0.58, 0.19])
        normal = unit(cross(palm, [0, 1, 0]))
        grasp = kit.basis(palm, cross(normal, palm), normal)
        hand_rot = author.mul3(grasp, transpose(author.mul3(fore_rot, upper_rot)))
    else:
        hand_rot = author.euler([52 - 162 * twist, -18, 4])
    for joint, rot in [(upper, upper_rot), (fore, fore_rot), (hand, hand_rot)]:
        joint["r"][f] = blend_rotation(joint["r"][f], rot, weight)


def player(nodes):
    j = {n["name"]: {"t": [n["t"]] * FRAMES, "r": [n["r"]] * FRAMES} for n in nodes}
    hip = j["leg1L"]["t"][0]
    leg = -sum(j[n]["t"][0][1] for n in ("leg2L", "leg3L"))
    waist = j["waist"]["t"][0][1]
    ankle = waist + hip[1] - leg
    torso = keys(
        (0, 16, -14, -7), (9, 34, -32, -17), (16, -22, 22, 18), (23, -6, 9, 7),
        (37, 31, 38, 17), (45, -32, -29, -22), (54, -5, -14, -7), (73, 41, -38, -22),
        (81, -44, 31, 19), (89, -14, 10, 6), (95, 2, -18, -7),
        (99, -11, -43, -14), (GRAB, 19, 6, 7), (GRAB + 2, 22, 11, 9), (110, 10, -14, 2),
        (116, 23, -39, -13), (TWIST, -6, 53, 15), (TWIST + 2, -9, 58, 17), (128, 4, 41, 10),
        (BREAK, 17, -6, -6), (134, -20, -43, -17), (138, -10, -40, -13),
        (140, 6, -28, -14), (147, 38, -43, -14),
        (154, 6, -40, -9), (162, -33, -54, 6), (166, -24, -29, 12),
        (169, -17, 16, 17), (174, -10, 22, 20), (179, 38, 87, 31),
        (190, 45, 119, 6), (201, 24, 152, 0), (212, 10, 174, -5), (221, 18, 186, -2))
    gaze = keys((0, 27, 0, 0), (13, 33, 0, 0), (26, 10, 0, 0), (40, 31, 0, 0),
                (58, -26, 0, 0), (76, 19, 0, 0), (89, -49, 0, 0), (99, 6, -14, -9),
                (GRAB, 32, 0, 0), (GRAB + 2, 34, 3, 0), (111, 19, -9, 0), (116, 30, -23, 0),
                (TWIST, -5, 18, 4), (124, -7, 22, 5), (128, 6, 10, 0), (BREAK, 14, -2, 0),
                (135, -29, -13, -4), (149, -43, 0, 0),
                (162, -16, 0, 0), (170, 4, 0, 0), (182, 16, 35, 0), (205, 8, 12, 0), (221, -4, -6, 0))
    arms = keys(
        (0, 46, 27, 54, 54, -28, 23), (9, 17, 46, 41, 38, -46, 32),
        (16, 35, -39, 35, 5, 18, 44), (25, 50, -25, 31, 30, 29, 33),
        (36, 32, -49, 21, 19, 38, 65), (46, -8, 26, 42, 33, -54, 32),
        (57, 30, 15, 58, 43, -28, 28), (70, 28, 40, 64, 23, -61, 22),
        (82, 12, -57, 27, -35, 19, 51), (95, 38, 16, 45, 53, -18, 26),
        (99, 31, 38, 88, -55, -12, 43), (102, 33, 36, 82, -32, 9, 46),
        (128, 5, 37, 85, 35, 28, 70), (132, -9, 24, 38, 26, 22, 33),
        (134, -52, -21, 6, 28, -41, 12), (139, -30, -37, 19, 17, -45, 25),
        (148, 39, -62, 22, 24, -54, 32),
        (155, -41, 20, 30, -17, -22, 31), (163, -24, 56, 41, 33, -54, 26),
        (169, 11, -28, 35, -12, 24, 46), (175, 21, -37, 31, -21, 31, 63),
        (182, 39, -50, 24, 9, 68, 70), (201, 45, 10, 20, 56, 16, 48),
        (212, 22, -26, 36, 32, -14, 34), (221, 38, 8, 24, 46, 12, 28))
    drive = keys((0, 0, 0, 0), (7, 0.7, -0.23, 0), (16, 1.3, -0.05, 0.7),
                 (24, 0.6, -0.08, 1), (35, -1, -0.27, 1.2), (46, -1.4, -0.04, 2.1),
                 (57, 0, -0.08, 2.3), (70, 1, -0.36, 2.8), (81, 1.1, 0.02, 3.8),
                 (95, 0, -0.17, 4.2), (99, -1, -0.08, 4.1), (GRAB, 0.6, -0.34, 4.5),
                 (GRAB + 2, 0.7, -0.36, 4.55), (110, -0.6, -0.22, 4.1), (116, -1.7, -0.39, 3.8),
                 (TWIST, 1.8, -0.11, 4.4), (TWIST + 2, 1.9, -0.13, 4.45), (128, 1.3, -0.24, 4.1),
                 (BREAK, 0, -0.33, 4.9), (134, -1.1, -0.08, 4.2), (141, 0.5, -0.18, 4.2),
                 (148, 1.3, -0.51, 4.8), (JUMP, 0.9, 0, 5.5),
                 (162, 0, 0, 7.2), (175, 0, 0, 9.3), (190, 0, -0.34, 18),
                 (205, 0.4, -0.16, 20.5), (221, 0.2, -0.08, 22.0))
    right = keys((0, 0, 0, 0), (9, 0, 1.2, -3.4), (13, 0, 1.6, 4.9), (17, 0, 4.7, 5.8),
                 (25, 0, 0, 1.5), (60, 0, 0, 1.5), (73, 0, 1.9, -2.8),
                 (78, 0, 6.9, 8), (82, 0, 10.2, 8.5), (95, 0, 0, 3), (147, 0, 0, 3), (154, 0, 4, 0))
    left = keys((0, 0, 0, 0), (27, 0, 0, 0), (38, 0, 1.7, -2.8),
                (42, 0, 3, 6.5), (46, 0, 6.3, 7.7), (56, 0, 0, 3.8), (152, 0, 0, 3.8))
    swing = keys((145, -25, 85, 10, -44, 68, 12), (156, 25, 96, 65, -98, 106, 29),
                 (162, 63, 94, 55, -120, 102, 24), (165, 36, 109, 58, -93, 123, 34),
                 (HIT, -97, 29, 72, -22, 104, 60), (RELEASE, -108, 24, 76, 0, 99, 65),
                 (178, -145, 9, 53, 38, 86, 51), (189, -68, 78, 30, 12, 41, 20),
                 (205, -22, 52, 14, -18, 46, 16), (221, -8, 22, 8, -4, 18, 6))
    for f, (lean, yaw, roll) in enumerate(torso):
        x, drop, z = drive[f]
        leap = span(f, JUMP, 184)
        lift = 4 * leap * (1 - leap) * (24 - waist)
        j["waist"]["t"][f] = [x, waist + drop * leg + lift, z]
        j["waist"]["r"][f] = author.euler([lean * 0.56, yaw * 0.65, roll * 0.5])
        j["chest"]["r"][f] = author.euler([lean * 0.44, yaw * 0.35, roll * 0.5])
        j["head"]["r"][f] = author.euler([gaze[f][0] - lean, gaze[f][1] - yaw, -roll * 0.58])
        wind = 9 + 12 * math.sin(f * 0.37) + 26 * pulse(f, 86, 12, 20) + 49 * pulse(f, 166, 26, 35)
        wind += 37 * pulse(f, GRAB + 1, 4, 7) + 53 * pulse(f, TWIST + 1, 5, 8) + 65 * pulse(f, BREAK + 3, 4, 10)
        for name, k in (("mant1", 1), ("mant2", 0.54), ("hair_buck", 0.32)):
            j[name]["r"][f] = author.mul3(author.axis(2, wind * k), j[name]["r"][f])
        for side, sign, offsets, foot in (("L", 1, arms[f][:3], left[f]), ("R", -1, arms[f][3:], right[f])):
            down, forward, bend = offsets
            j["arm1" + side]["r"][f] = author.euler([0, -sign * forward, -sign * down])
            j["arm2" + side]["r"][f] = author.axis(1, -sign * bend)
            if 95 <= f < BREAK + 3:
                start = 95 if side == "L" else GRAB - 3
                close = span(f, start, GRAB)
                weight = (smooth(close) if side == "L" else close ** 2) * (1 - smooth(span(f, BREAK, BREAK + 3)))
                grip(j, f, side, weight)
            target = [sign * (hip[0] + 0.44), ankle + foot[1], foot[2]]
            angle = -16 * sum(pulse(f, beat, 5, 6) for beat in ([42] if sign > 0 else [13, 78]))
            kit.place_foot(j, side, f, target, foot_frame=author.euler([angle, sign * 6, 0]))
            air = smooth(span(f, 151 if sign > 0 else 146, 156))
            if air:
                thigh, knee, toe = swing[f][3:] if sign > 0 else swing[f][:3]
                facing = author.euler([thigh, max(0, yaw - 24), sign * 12])
                rots = [author.mul3(facing, transpose(j["waist"]["r"][f])), author.axis(0, knee), author.axis(0, toe)]
                for i, rot in enumerate(rots, 1):
                    limb = j[f"leg{i}{side}"]["r"]
                    limb[f] = blend_rotation(limb[f], rot, air)
    for joint in j.values():
        for f, frac in ((HIT + 2, 0.18), (HIT + 3, 0.40)):
            joint["t"][f] = lerp3(joint["t"][HIT + 1], joint["t"][RELEASE], frac)
            joint["r"][f] = blend_rotation(joint["r"][HIT + 1], joint["r"][RELEASE], frac)
    for f in range(156, 192):
        key = min(RELEASE, max(HIT, f))
        boot = kit.world_point(j, ["leg3R", "leg2R", "leg1R", "waist"], key, [0, 0.45, 2])
        delta = sub3(strike_point(key), boot)
        weight = smooth(span(f, 156, HIT)) * (1 - smooth(span(f, 181, 191)))
        j["root"]["t"][f] = scale3(delta, weight)
    return j


def camera(f):
    if f < 32:
        t = span(f, 0, 31)
        eye = lerp3([-34, 26, 31], [-40, 11, 31], t)
        aim = [0, 11.5 + 2.2 * smooth(span(f, 16, 27)), 6]
    elif f < 61:
        t = span(f, 32, 60)
        eye = lerp3([45, 32, 22], [66, 12, 21], t)
        aim = [1, 9.6 + 13 * smooth(span(f, 42, 57)), 8]
    elif f < 95:
        t = ease_out(span(f, 61, 78))
        up = span(f, 78, 94)
        eye = add3(lerp3([-62, 28, 22], [-56, 25, 14], t), [-33 * up, 4 * up, -13 * up])
        aim = [0, 20 - 8 * t + 31 * up, 9 + up * 7]
    elif f < 139:
        t = 0.25 * ease_out(span(f, 95, GRAB)) + 0.75 * smooth(span(f, 112, 125))
        push = 4 * pulse(f, GRAB, 3, 9) + 3 * pulse(f, TWIST, 4, 9) - 9 * ease_out(span(f, BREAK, 135))
        eye = lerp3([-22, 17, 48], [17, 9, 42], t)
        eye[2] -= push
        aim = [0, 12.4 + t * 2.7 - 1.6 * pulse(f, 116, 6, 5), 5.5]
    elif f < 163:
        t = smooth(span(f, 139, 162))
        eye = lerp3([-42, 54, 22], [-73, 11, 7], t)
        aim = lerp3([0, 5, 21], [0, 35, 19], t)
    elif f < 182:
        punch = ease_out(span(f, 163, HIT + 1))
        recoil = ease_out(span(f, RELEASE, 181))
        eye = [-61 + 18 * punch - 30 * recoil, 23 - 4 * punch + 5 * recoil, 7 + 5 * punch]
        aim = [0, 26 - 2.4 * punch, 21 - 3 * punch]
        if f >= RELEASE:
            travel = sub3(ball(f), ball(RELEASE))
            eye = add3(eye, scale3(travel, 0.54))
            aim = add3(aim, scale3(travel, 0.84))
    elif f < 222:
        t = span(f, 182, 221)
        eye = [-224 - 286 * t, 55, 87 + 117 * t]
        aim = [0, 52 + 5 * math.sin(t * math.pi), 87 + 117 * t]
    else:
        t = span(f, 222, 239)
        p = ball(f)
        eye = add3(p, lerp3([-28, 6, 46], [-4, 0, -14], t))
        aim = add3(p, [0, 0, -5 * (1 - t)])
    for beat, force in [(13, 1.4), (42, 2.0), (78, 3.2), (GRAB, 2.5), (TWIST, 2.8), (BREAK, 3.6),
                        (JUMP, 2.8), (HIT, 6.2), (RELEASE, 6.8), (222, 2.8)]:
        e_sh, l_sh = shake_dual(f, beat, force, force * 0.68, decay=1.9, length=7)
        eye = add3(eye, e_sh)
        if beat in (42, 78, GRAB, TWIST, BREAK, HIT, RELEASE, 222):
            aim = add3(aim, l_sh)
    return eye, aim


def roll(f):
    return (8 * pulse(f, 13, 15, 16) - 11 * pulse(f, 43, 12, 16) + 12 * pulse(f, 79, 17, 15)
            - 13 * pulse(f, 116, 15, 6) + 12 * pulse(f, TWIST + 1, 5, 10) - 13 * pulse(f, BREAK + 3, 4, 8)
            - 18 * pulse(f, 156, 16, 16)
            + 20 * pulse(f, 175, 7, 7) - 14 * pulse(f, 202, 18, 18) - 21 * pulse(f, 235, 14, 9))


def pack(folder, prefix, index, slots):
    path = DATA / folder
    code = ACT * 100 + index
    name = f"{prefix}{code}.pac"
    kit.write_pac(path / name, slots)
    kit.add_pack_entries(path / "pack.json", [{"code": code, "file": name}])


def fit_wrist_shot(joints, reference):
    # The three rigs share one effect track. Frame each from the planted feet for this cut.
    pivot = [0, 0, 4.2]
    poses = [(sub3(art.wrist_point(joints, "L", f), pivot), sub3(art.wrist_point(reference, "L", f), pivot))
             for f in range(GRAB, BREAK + 1)]
    scale = sum(dot(a, b) for a, b in poses) / sum(dot(a, a) for a, _ in poses)
    _, start, end = CUTS[3]
    root = joints["root"]
    root["s"] = [[1] * 3] * FRAMES
    for f in range(start, end + 1):
        root["s"][f] = [scale] * 3
        root["t"][f] = scale3(pivot, 1 - scale)


def motion():
    def clips(suffix):
        return clip_table([(n + suffix, a, b) for n, a, b in CUTS])

    def animate(folder, prefix, index, suffix, joints):
        data = author.build_nsbca(prefix, FRAMES, list(joints.values()))
        pack(folder, prefix, index, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                     ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    cam = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA / rig).read_bytes()), ("01.nsbca", cam),
                                    ("02.ctb", clips("_cm"))])
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    tracks = {n["name"]: {"t": [n["t"]] * FRAMES, "r": [n["r"]] * FRAMES} for n in nodes}
    tracks["waist"] = ball_track()
    animate("model/pac/bal_pac", "bal", 1, "_bl", tracks)
    for body in range(3):
        joints = player(kit.node_list(f"model/char/pbb/pbb00{body:02d}00.nsbmd"))
        if body == 0:
            reference = joints
        else:
            fit_wrist_shot(joints, reference)
        animate("model/char/pcm", "pcm", body, "_at_s0", joints)
    return reference


# Contact frame, cue, seconds, velocity, then (IE3 bank, wave, speed, gain, delay in ms).
CUES = [
    (TOUCHES[0], "two", 0.31, 105, [("000", 107, 1.10, 0.98, 0), ("4000", 4, 1.28, 0.44, 43)]),
    (TOUCHES[1], "four", 0.37, 112, [("070", 246, 1.06, 0.93, 0), ("0790", 6, 1.74, 0.52, 39)]),
    (TOUCHES[2], "eight", 0.55, 118, [("0790", 5, 0.94, 0.92, 0), ("000", 103, 1.42, 0.74, 48)]),

    (GRAB - 3, "sweep", 0.15, 98, [("4130", 3, 2.1, 0.92, 0)]),
    (GRAB, "clamp", 0.24, 119, [("2680", 6, 0.91, 0.94, 0), ("4330", 2, 0.88, 0.77, 5)]),
    (GRAB + 5, "wind", 0.64, 103, [("2680", 10, 1.59, 0.95, 0), ("070", 241, 2.85, 0.28, 8)]),
    (TWIST, "twist", 0.25, 110, [("2680", 11, 1.06, 0.93, 0), ("4180", 1, 1.58, 0.84, 0)]),
    (BREAK, "multiply", 0.36, 116, [("4330", 3, 1.15, 0.90, 0), ("0790", 3, 0.91, 0.87, 0)]),

    (JUMP, "spring", 0.29, 99, [("070", 243, 1.13, 0.72, 0), ("2310", 7, 1.85, 0.87, 0)]),
    (HIT - 3, "swing", 0.11, 102, [("4000", 5, 2.20, 0.95, 0)]),
    (HIT, "crack", 0.155, 125, [("000", 108, 0.92, 0.99, 0), ("0790", 8, 1.23, 0.93, 0),
                                ("2680", 5, 1.04, 1.00, 3)]),
    (RELEASE, "cannon", 0.56, 125, [("0550", 1, 1.12, 1.00, 0), ("0950", 4, 0.95, 0.95, 5),
                                     ("0790", 9, 0.79, 0.72, 18)]),
    (182, "curve", 0.84, 99, [("4260", 3, 1.06, 0.78, 0), ("0550", 0, 1.22, 0.61, 327)]),
    (222, "rush", 0.51, 117, [("0550", 6, 1.1, 0.89, 0), ("4260", 6, 1.03, 0.68, 12)]),
]


def sound_bank():
    rate = 22050
    folder = DATA / "sound"
    entries = audio._bank_entries(folder)
    cues = []
    with (folder / "sound.pkb").open("rb") as archive:
        for frame, name, seconds, velocity, layers in CUES:
            # The sharp attacks lead their contact flashes by one display frame in melonDS.
            delay = round(rate / 60) if frame in (*TOUCHES, GRAB, BREAK, JUMP, HIT, RELEASE) else 0
            mix = [0.0] * (delay + round(seconds * rate))
            for bank, index, speed, gain, ms in layers:
                wave = audio.ie3_wave(archive, entries, bank, index, rate, speed)
                start = delay + round(ms * rate / 1000)
                length = min(len(wave), len(mix) - start)
                fade = min(length // 3, round(0.095 * rate))
                for i in range(length):
                    mix[start + i] += wave[i] * gain * smooth((length - 1 - i) / fade)
            if name == "wind":
                for i in range(len(mix)):
                    mix[i] *= 0.34 + 0.99 * smooth(i / len(mix))
            decay = {"cannon": 0.36, "rush": 0.27, "curve": 0.23, "eight": 0.24}.get(name)
            if decay:
                length = round(rate * decay)
                for i in range(length):
                    mix[-1 - i] *= smooth(i / length)
            pcm = [round(25200 * math.tanh(sample / 31500)) for sample in mix]
            cues.append((name, kit.dse_encode_adpcm(pcm), rate, velocity))
    audio.install_bank(folder, BANK, cues)


@kit.gate_draws
def script():
    out = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L3, op_400b()
    fade_out 1
    op_304a {ACT}
    op_3047
    load_se_bank 2, "{BANK}"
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
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    play_effect_clip 0, "00", 1"""]
    for slot in EFFECTS:
        out.append(f"    load_effect {slot}, {slot}")
    out.append(f"""    setup_begin &
    load_sprite 0, "mbv_c{SLOT}"
    set_sprite_pos 0, 352, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L3
    nameplate_show 1
    setup_end &
    set &L2, sub(op_4005("07_cm"), 5)
    fade_in 1 &""")
    events = [(0, "move_sprite 0, 128, 162, 14 &"), (TOUCHES[2], "set_effect_mode 0, 4 &"),
              (95, "set_effect_mode 0, 0 &"), (BREAK, "set_effect_mode 0, 4 &"),
              (139, "set_effect_mode 0, 0 &"), (JUMP, "op_3083 L1, 0, 0 &"),
              (0, "op_3081 0, 0 &"), (HIT, "set_effect_mode 0, 4 &"),
              (RELEASE, "op_3077 3 &"), (RELEASE, "move_sprite 0, -120, 162, 12 &"),
              (182, "set_effect_mode 0, 0 &"), (222, "set_effect_mode 0, 4 &")]
    events += [(f, f"play_se 2, {index} &") for index, (f, *_) in enumerate(CUES, 1)]
    for n, start, end in CUTS:
        commands = []
        if n != "07":
            commands.append(f'play_player_clip L1, 0, "{n}_at_s0" &')
        commands.append(f'play_ball_clip 0, "{n}_bl" &')
        for slot, active in EFFECTS.items():
            if int(n) in active:
                commands += [f"set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'play_effect_clip {slot}, "{n}_ef", 2 &']
            else:
                commands.append(f"set_effect_pos {slot}, 0.0, -700.0, 0.0 &")
        commands.append(f'op_3048 "{n}_cm" &')
        ticks = {0: commands}
        for f, action in events:
            if start <= f <= end:
                ticks.setdefault(round((f - start) / SPEED[int(n)]), []).append(action)
        out.append("    timeline 0 {")
        for tick, actions in sorted(ticks.items()):
            out.append(f"        at_frame {tick} {{")
            out.extend("            " + a for a in actions)
            out.append("        }")
        if n == "07":
            out.extend(["        at_frame L2 {", "            fade_out 1", "        }"])
        out.append("    }")
        if n == "06":
            out.append("    free_player L1, 0")
    out += ["    free_ball 0"]
    out.extend(f"    free_effect {s}" for s in [0, *EFFECTS])
    out += ["    free_sprite 0", "    nameplate_destroy", "    op_304c", "}"]
    return "\n".join(out) + "\n"


def lettering():
    letters = [
        ("マ", 182, 5, 20), ("ル", 104, 140, 157),
        ("チ", 118, 102, 118), ("プライ", 457, 4, 56),
        ("ド", 143, 140, 158), ("ラ", 275, 107, 122),
        ("イ", 104, 2, 19), ("ブ", 115, 3, 22),
    ]
    assert "".join(c for c, *_ in letters) == NAME
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    glyphs = [kit.cut_glyph(banners / f"mbv_c{src}.png", kit.BANNER_INK, left, right)
              for _, src, left, right in letters]
    gaps = [1] * (len(letters) - 1)
    assert kit.lay_out(glyphs, gaps, 0)[1] <= 188
    banner = banners / f"mbv_c{SLOT}.png"
    kit.banner_png(banner, banners / "mbv_c104.png", glyphs, gaps, cell=192)
    banner.with_suffix(".json").write_text((banners / "mbv_c104.json").read_text().replace('"w": 160', '"w": 192'))
    kit.add_pack_entries(banners / "pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    menu = {
        "マ": (111, 53, 60), "ル": (104, 68, 77), "チ": (170, 70, 77),
        "プ": (170, 9, 17), "ラ": (167, 57, 63), "イ": (167, 64, 70),
        "ド": (297, 71, 77), "ブ": (288, 48, 56),
    }
    trims = {"マ": (3,), "ル": (5,), "チ": (2,), "プ": (1, 2), "ラ": (2,), "ブ": (2,)}
    glyphs = []
    for char in NAME:
        src, left, right = menu[char]
        glyph = kit.cut_glyph(plates / f"mbd_c{src:08}.png", kit.PLATE_INK, left, right)
        glyphs.append(kit.narrow_glyph(glyph, trims.get(char, ())))
    gaps = [1] * (len(glyphs) - 1)
    assert kit.lay_out(glyphs, gaps, 9)[1] <= 78
    plate = f"mbd_c{SLOT:08}.png"
    kit.plate_png(plates / plate, plates / "mbd_c00000104.png", glyphs, gaps)
    meson = plates / "meson.build"
    text = meson.read_text()
    if plate not in text:
        previous = max(int(p.stem[5:]) for p in plates.glob("mbd_c*.png") if int(p.stem[5:]) < SLOT)
        anchor = f"    'mbd_c{previous:08}.png',"
        assert anchor in text
        meson.write_text(text.replace(anchor, anchor + f"\n    '{plate}',"))


EFFECTS = art.ACTIVE


def main():
    game = GameData()
    commands = game.load_commands()
    current = commands[SLOT]
    if current["actCode"] != ACT and (current["name"] or current["actCode"] or current["category"]):
        raise ValueError(f"Command {SLOT} occupied")
    store = Store()
    if current["actCode"] != ACT and ACT in store.codes():
        raise ValueError(f"Act {ACT} occupied")
    joints = motion()
    art.build(sys.modules[__name__], joints)
    lettering()
    sound_bank()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    commands[SLOT] = dict(commands[276], id=SLOT, name=NAME, actCode=ACT, growthType=201,
                          element=2, description="[林/はやし]　ＴＰ５２　[１人/ひとり]\nシュート[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
