"""ぎんだんメテオ — solo long shot from orbit."""

import math
import sys

import hissatsu_kit as kit
import twin_raion_art as audio
from hissatsu_kit import (
    DATA, add3, apply3, blend_rotation, ease_out, lerp3, pulse, scale3,
    shake, shake_dual, smooth, span, sub3, transpose, unit,
)
from actscript.store import Store
from gamedata import GameData
from nitro import author

ACT = 109750
SLOT = 490
BANK = "3D_9750"
NAME = "ぎんだんメテオ"
HOP, CLAMP, LEAP, OPEN, HIT, RELEASE = 21, 30, 43, 126, 185, 191
FIRST = HOP - 6
CREST = 85
CUTS = [
    ("00", FIRST, 23), ("01", 24, 46), ("02", 47, CREST - 1), ("03", CREST, OPEN),
    ("04", 127, 154), ("05", 155, 180), ("06", 181, 201),
    ("07", 202, 228), ("08", 229, 262),
]
SPEED = (.375, .375, .5625, .8125, .625, .5, .5, .625, .625)
FRAMES = CUTS[-1][2] + 1
SKY = CUTS[-1][1]
DIVE = unit([0, -0.57, 1])
ORBIT_Z = -120
VIEW_DEPTH = 79
BREACH, REVEAL = 68, 74
EFFECTS = {1: range(2, 9), 2: range(7), 3: range(6, 9)}


def clip_table(clips):
    return author.build_ctb([(n, a, b, SPEED[int(n[:2])]) for n, a, b in clips])


def keys(*poses):
    return kit.pose_track([(p[0], list(p[1:])) for p in poses], FRAMES)


def orbit_position(x, y, z):
    return [x, y, ORBIT_Z + z]


def hop_height(f):
    split = CUTS[1][1]
    duration = (split - HOP) / SPEED[0] + (CLAMP - split) / SPEED[1]
    ticks = (min(f, split) - HOP) / SPEED[0] + max(0, f - split) / SPEED[1]
    return max(0, .5 * 98.1 * ticks * (duration - ticks) / 60 ** 2)


def ascent_tracks():
    carry = keys((0, 0, 2, 1.6), (LEAP, 0, 2, 1.6), (44, 0, 6, 1.6), (45, 0, 17, 1),
                 (46, 0, 28, .5), (47, 0, 41, 0), (60, 0, 175, -2), (BREACH, 0, 233, -2),
                 (85, 0, 289, 0), (101, 0, 296, 2), (116, 0, 298, 4), (OPEN, 0, 299, 6))
    for f, position in enumerate(carry):
        position[2] += ORBIT_Z * smooth(span(f, BREACH, 95))
    angles = keys((0, 0, 0, 0), (LEAP, 0, 0, 0), (44, 0, 27, -1), (45, 0, 76, -2),
                  (46, 0, 140, -3), (47, 0, 207, -4), (55, 0, 555, -5), (68, 0, 1150, 4),
                  (76, 0, 1510, 2), (84, 0, 1768, -2), (90, 0, 1785, 0),
                  (OPEN, 0, 1785, 0), (144, 0, 1800, 0))
    return carry, angles


CARRY, TWIST = ascent_tracks()


def compression(f):
    return (0.08, 0.38, 0.38, 0.38, 0.41, 0.23, 0)[f - HIT]


def strike(f):
    return add3(orbit_position(-2, 305, 25), scale3(DIVE, (0, 0.9, 0.9, 0.9, 1.2, 2.65, 5)[f - HIT]))


def impact(f):
    return add3(strike(f), scale3(DIVE, 1.95 * (1 - compression(f))))


DESCENT = keys((RELEASE - 1, *sub3(impact(RELEASE), scale3(DIVE, 10))),
               (RELEASE, *impact(RELEASE)), (202, -2, 251, 2), (218, -2, 221, 104),
               (232, -2, 190, 177), (244, -2, 146, 218), (256, -2, 88, 258),
               (266, -2, 33, 294))


def ball(f):
    if f <= OPEN:
        return CARRY[f]
    if f < HIT:
        t = span(f, OPEN, HIT)
        return add3(lerp3(CARRY[OPEN], impact(HIT), t), scale3([-8, 9, 16], t * (1 - t)))
    if f <= RELEASE:
        return impact(f)
    return DESCENT[f]


def direction(f):
    if f <= RELEASE:
        return DIVE
    return unit(sub3(ball(min(f + 1, FRAMES - 1)), ball(f - 1)))


def ball_track():
    track = {"t": [], "r": [], "s": []}
    for f in range(FRAMES):
        squash = pulse(f, CLAMP, 2, 6)
        rot = author.euler(TWIST[f])
        scale = [1 - 0.18 * squash, 1 + 0.1 * squash, 1 + 0.1 * squash]
        if OPEN < f < HIT:
            rot = author.euler([-(f - OPEN) * 6, TWIST[OPEN][1] + (f - OPEN) * 3, 0])
        if f >= HIT:
            rot = author.mul3(author.axis(2, max(f - RELEASE, 0) * 44), kit.aim(direction(f)))
            if f <= RELEASE:
                depth = 1 - compression(f)
            elif f < 202:
                depth = 1 + 0.83 * pulse(f, 194, 3, 10)
            else:
                depth = 1.68
            scale = [depth ** -0.42, depth ** -0.42, depth]
            if f < SKY:
                scale = scale3(scale, approach_scale(f))
        for key, value in zip(track, (ball(f), rot, scale)):
            track[key].append(value)
    return track


def approach_scale(f):
    return 1 - .16 * smooth(span(f, 207, SKY - 1))


EARTH_RADIUS = 30
ENTRY_CENTER = add3(ball(SKY - 1), scale3(unit([-14, -25, 14]), EARTH_RADIUS * 1.08))


def earth_position(f):
    eye, aim = camera(f)
    u = span(f, 85, OPEN)
    enter = (1 - span(f, REVEAL, 91)) ** 2
    offset = apply3([.178 - .045 * u + .40 * enter, .043 - .049 * u - .22 * enter, -1],
                    kit.billboard(aim, eye))
    return add3(eye, scale3(offset, VIEW_DEPTH))


def spin_arm(sign, upper, forearm):
    upper = unit([sign * upper[0], *upper[1:]])
    forearm = unit([sign * forearm[0], *forearm[1:]])
    bend = kit.dot(upper, forearm)
    x = scale3(upper, sign)
    z = unit(sub3(forearm, scale3(upper, bend)))
    return kit.basis(x, kit.cross(z, x), z), author.axis(1, -sign * math.degrees(math.acos(bend)))


def player(nodes):
    j = {n["name"]: {"t": [n["t"]] * FRAMES, "r": [n["r"]] * FRAMES} for n in nodes}
    waist = j["waist"]["t"][0][1]
    leg = -sum(j[n]["t"][0][1] for n in ("leg2L", "leg3L"))
    torso = keys(
        (FIRST, 29, -5, 0), (17, 44, -5, 0), (HOP, 1, -5, 0), (26, 6, 0, 0),
        (30, 15, -4, 0), (34, 46, -13, 0), (39, 56, -22, 0), (43, -5, 8, 0),
        (47, -5, 10, 0), (56, -2, 1, 0), (76, -2, 1, 0), (87, 5, -5, 2),
        (104, -12, -16, -6), (116, 4, -24, 4), (123, 12, -14, 2),
        (139, 16, -26, 4), (154, -8, -41, -5),
        (171, -30, -56, -15), (180, -44, -68, -20), (183, -19, -43, 9),
        (186, 4, 18, 35), (191, 17, 35, 43), (197, 63, 126, 38),
        (207, 31, 210, 10), (218, 12, 265, -8), (228, -4, 310, -4))
    gaze = keys((FIRST, 28, 0, 0), (17, 23, 0, 0), (HOP, 3, 0, 0), (28, 30, 0, 0),
                (38, 14, 0, 0), (48, -20, 0, 0), (75, -13, 0, 0), (91, 4, 5, 0),
                (117, 11, 7, 0), (135, 30, -7, 0), (154, 20, -10, 0), (168, 9, -12, 0),
                (179, 0, -14, 4), (191, 23, -6, 12), (203, 18, 123, 13), (228, 6, 165, 4))
    arms = keys(
        (FIRST, 51, -24, 21, 51, -24, 21),
        (17, 55, -42, 22, 55, -42, 22), (HOP, 29, 40, 32, 29, 40, 32),
        (25, 8, 32, 28, 8, 32, 28), (30, 26, 11, 20, 26, 11, 20),
        (37, 41, -42, 19, 41, -42, 19), (43, 31, 43, 42, 31, 43, 42),
        (88, 29, -11, 19, 29, -11, 19), (105, 8, 24, 44, 14, -32, 36),
        (117, 26, -24, 28, 38, 12, 26), (123, 35, -12, 22, 35, -12, 22),
        (138, 11, 13, 33, 21, -37, 26), (154, -16, 39, 39, 28, -52, 36),
        (172, -26, 52, 24, 32, -46, 32), (180, -36, 62, 18, 40, -58, 38),
        (186, 14, -22, 31, -33, 24, 46), (192, 29, -53, 17, -38, 42, 33),
        (200, -1, -38, 21, 14, 59, 46), (211, 32, 12, 31, 50, -2, 31),
        (220, 12, -28, 42, 24, 34, 44), (228, 28, 16, 22, 42, -18, 26))
    drive = keys((36, .18, -.34, -.92, .1, -.69, -.64),
                 (40, .19, -.91, -.28, 0, -.86, .39),
                 (43, .17, -.64, .74, -.34, .38, .86),
                 (46, .1, -.48, .83, -.78, .56, .12),
                 (51, .08, -.86, .5, -.77, .58, .22),
                 (77, .08, -.86, .5, -.77, .58, .22),
                 (84, .84, -.42, .31, .68, -.21, .55))
    stance = keys((FIRST, 0, -.24, -1), (17, 0, -.4, -1.2),
                  (HOP, 0, -.06, -.45), (CLAMP, 0, -.06, 0), (33, 0, -.44, -.9),
                  (39, 0, -.57, -1.3), (41, 0, -.40, -.9), (LEAP, 0, -.03, 0),
                  (57, 0, -.03, 1), (83, 0, -.08, 0), (105, 0, -.24, -.4),
                  (116, 0, -.08, .2), (OPEN, 0, -.16, -.4))
    flight = keys((OPEN, 0, 307, 4), (140, 0, 311, 3), (156, 1, 314.8, 6),
                  (164, 1, 315.2, 8), (175, 0, 314, 12), (185, 0, 311, 17),
                  (193, 0, 308, 21), (209, 0, 288, 38), (228, 0, 266, 56))
    flight = [orbit_position(*p) for p in flight]
    swing = keys((OPEN, -20, 37, 32, -20, 37, 32), (140, 7, 53, 43, -39, 94, 41),
                 (155, 35, 83, 58, -65, 114, 49),
                 (171, 52, 82, 58, -82, 116, 40), (180, 66, 92, 66, -96, 126, 46), (182, 34, 107, 67, -72, 119, 41),
                 (185, -68, 25, 65, 16, 94, 56), (191, -80, 21, 68, 29, 76, 61),
                 (196, -157, 12, 57, 11, 68, 52), (207, -48, 69, 35, -18, 25, 31),
                 (218, -14, 44, 20, -42, 62, 24), (228, -32, 28, 12, -12, 34, 14))
    for f, (lean, yaw, tilt) in enumerate(torso):
        root = author.euler(TWIST[f])
        x, drop, z = stance[f]
        air = smooth(span(f, OPEN, 140))
        position = [x, waist - 2 + leg * drop + hop_height(f), z - 1.6]
        j["root"]["r"][f] = root
        j["root"]["t"][f] = lerp3(CARRY[f], flight[f], air)
        j["waist"]["t"][f] = lerp3(position, [0, 0, 0], air)
        j["waist"]["r"][f] = author.euler([lean * .52, yaw * .60, tilt * .56])
        j["chest"]["r"][f] = author.euler([lean * .48, yaw * .40, tilt * .44])
        j["head"]["r"][f] = author.euler([gaze[f][0] - lean, gaze[f][1] - yaw, gaze[f][2] - tilt * .7])
        if 81 <= f < OPEN + 7:
            neck = kit.world_point(j, ["head", "chest", "waist", "root"], f)
            look = kit.aim(sub3(earth_position(min(f, OPEN)), neck))
            chest = author.mul3(j["chest"]["r"][f], author.mul3(j["waist"]["r"][f], root))
            focus = smooth(span(f, 81, 85)) * (1 - smooth(span(f, OPEN, OPEN + 7)))
            j["head"]["r"][f] = blend_rotation(j["head"]["r"][f], author.mul3(look, transpose(chest)), focus)
        wind = 8 + 12 * math.sin(.39 * f) + 50 * pulse(f, 57, 16, 36) + 34 * pulse(f, HIT, 23, 17)
        for name, k in (("mant1", 1), ("mant2", .55), ("hair_buck", .39)):
            j[name]["r"][f] = author.mul3(author.axis(2, wind * k), j[name]["r"][f])
        for side, sign, offsets in (("L", 1, arms[f][:3]), ("R", -1, arms[f][3:])):
            down, forward, bend = offsets
            j["arm1" + side]["r"][f] = author.euler([0, -sign * forward, -sign * down])
            j["arm2" + side]["r"][f] = author.axis(1, -sign * bend)
            if 32 <= f <= 88:
                weight = smooth(span(f, 32, 36)) * (1 - smooth(span(f, 84, 88)))
                stagger = smooth(span(f, 42, 48)) * (1 - smooth(span(f, 77, 84)))
                forearm = add3(drive[f][3:], [.11 * stagger, sign * .29 * stagger, 0])
                pair = spin_arm(sign, drive[f][:3], forearm)
                for index, turn in enumerate(pair, 1):
                    limb = j[f"arm{index}{side}"]["r"]
                    limb[f] = blend_rotation(limb[f], turn, weight)
            gather = smooth(span(f, 23, CLAMP))
            pitch = 34 * smooth(span(f, 41, 47))
            toe = apply3([0, .21, 1.6], author.axis(0, pitch))
            foot = [sign * (2.93 + 2 * smooth(span(f, OPEN - 3, OPEN + 5)) + 1.62 * (1 - gather) - .27 * pulse(f, 30, 2, 5)),
                    hop_height(f) * 1.23 - toe[1], -toe[2]]
            kit.place_foot(j, side, f, foot, foot_frame=author.axis(0, pitch))
            if air:
                thigh, knee, toe = swing[f][3:] if sign > 0 else swing[f][:3]
                facing = author.euler([thigh, max(0, yaw - 34), sign * (12 + 9 * pulse(f, 141, 12, 17))])
                rots = [author.mul3(facing, transpose(j["waist"]["r"][f])), author.axis(0, knee), author.axis(0, toe)]
                for i, rot in enumerate(rots, 1):
                    limb = j[f"leg{i}{side}"]["r"]
                    limb[f] = blend_rotation(limb[f], rot, air)
    for joint in j.values():
        for f, frac in ((HIT + 2, 0.18), (HIT + 3, 0.40)):
            joint["t"][f] = lerp3(joint["t"][HIT + 1], joint["t"][RELEASE], frac)
            joint["r"][f] = blend_rotation(joint["r"][HIT + 1], joint["r"][RELEASE], frac)
    for f in range(172, 204):
        key = min(RELEASE, max(HIT, f))
        boot = kit.world_point(j, ["leg3R", "leg2R", "leg1R", "waist"], key, [0, .45, 2])
        target = sub3(strike(key), boot)
        base = j["root"]["t"][f] if HIT <= f <= RELEASE else flight[key]
        offset = sub3(target, base)
        weight = smooth(span(f, 172, HIT)) * (1 - smooth(span(f, 193, 203)))
        j["root"]["t"][f] = add3(j["root"]["t"][f], scale3(offset, weight))
    return j


RISE_CAMERA = keys((LEAP, -15, 0, 50, 0, 8.5), (46, -22, -14, 59, 0, 6.5),
                   (52, -19, -23, 62, 0, 7), (61, 9, -16, 61, 0, 8),
                   (71, 88, -5, 57, 1, 9), (80, 155, 10, 58, 7, 8),
                   (90, 175, 14, 56, 10, 7), (OPEN, 180, 11, 51, 8, 7))
CHASE = keys((RELEASE, -52, 11.5, -3, 2, 6.6, -12),
             (202, -92, 35, -46, 0, 11, -17), (216, -53, 6, -23, 0, 3, -6),
             (229, -91, -22, 9, 0, -11, 13), (243, -77, -8, 17, 0, -3, 2),
             (254, -59, -8, 9, 0, 4, -7), (264, -42, -7, -8, 0, 7, -8))


def camera(f):
    p = ball(f)
    if f < 24:
        t = smooth(span(f, FIRST, 23))
        eye = lerp3([-12, 9, 51], [-6, 5, 49], t)
        aim = [0, 10 + 2 * t, 0]
    elif f < 47:
        t = smooth(span(f, 24, 41))
        rise = smooth(span(f, 33, 46))
        eye = add3(p, [-6 + 11 * t - 18 * rise, 3 - 3 * t, 30 - 13 * t + 31 * rise])
        aim = add3(p, [0, 1.15 - t + 8.35 * rise, 0])
    elif f < CREST:
        angle, height, distance, shift, target = RISE_CAMERA[f]
        orbit = author.axis(1, angle + 62)
        eye = add3(p, apply3([0, height - 6, distance * 0.78], orbit))
        aim = add3(p, apply3([shift, target, -3 * smooth(span(f, BREACH, 90))], orbit))
    elif f < 127:
        angle, height, distance, shift, target = RISE_CAMERA[f]
        orbit = author.axis(1, angle - 8)
        eye = add3(p, apply3([0, height + 6, distance * 1.12], orbit))
        aim = add3(p, apply3([shift, target, -3 * smooth(span(f, BREACH, 90))], orbit))
    elif f < 155:
        t = smooth(span(f, 127, 154))
        angle = math.radians(26 + 42 * t)
        distance = 56 - 4 * math.sin(t * math.pi)
        aim = orbit_position(*lerp3([0, 306, 6], [0, 311, 12], t))
        eye = add3(aim, [-distance * math.sin(angle), 8 - 8 * math.sin(t * math.pi), distance * math.cos(angle)])
    elif f < 181:
        t = smooth(span(f, 155, 180))
        angle = math.radians(-38 - 32 * t)
        distance = 36 + 6 * t
        aim = orbit_position(*lerp3([0, 310, 10], [0, 313, 15], t))
        eye = add3(aim, [-distance * math.sin(angle), -4 + 6 * t, distance * math.cos(angle)])
    elif f < RELEASE:
        punch = ease_out(span(f, 181, HIT + 1))
        eye = orbit_position(-52 + 8 * punch, 326 - 8 * punch, 34 + 6 * punch)
        aim = orbit_position(0, 313 - 1.6 * punch - 3.2 * span(f, 188, 191), 15 + 4 * punch)
    elif 202 <= f < SKY:
        t = span(f, 202, 228)
        eye = add3(p, [-25 - 24 * t, 10 + 16 * t, -65 - 50 * t ** 2])
        aim = lerp3(p, ENTRY_CENTER, .16 + .24 * t)
    else:
        eye = add3(p, CHASE[f][:3])
        aim = add3(p, CHASE[f][3:])
    for beat, force in [(CLAMP, 1.8), (LEAP, 3.8), (52, 2.0),
                        (HIT, 4.2), (RELEASE, 5.4), (202, 2.8), (SKY, 3.4)]:
        e_sh, l_sh = shake_dual(f, beat, force, force * 0.68, decay=1.9, length=7)
        eye = add3(eye, e_sh)
        aim = add3(aim, l_sh)
    return eye, aim


def roll(f):
    return (-16 * pulse(f, 46, 9, 14) + 15 * pulse(f, 66, 13, 19)
            + 12 * pulse(f, 104, 16, 18) + 14 * pulse(f, 147, 20, 13)
            - 21 * pulse(f, 178, 21, 9) + 18 * pulse(f, 198, 10, 15)
            - 16 * pulse(f, 226, 20, 23) + 13 * pulse(f, 252, 14, 18))


def pack(folder, prefix, index, slots):
    path = DATA / folder
    code = ACT * 100 + index
    name = f"{prefix}{code}.pac"
    kit.write_pac(path / name, slots)
    kit.add_pack_entries(path / "pack.json", [{"code": code, "file": name}])


def motion():
    def clips(suffix):
        return clip_table([(n + suffix, a - FIRST, b - FIRST) for n, a, b in CUTS])

    def animate(folder, prefix, index, suffix, joints):
        tracks = [{key: values[FIRST:] for key, values in joint.items()} for joint in joints.values()]
        data = author.build_nsbca(prefix, FRAMES - FIRST, tracks)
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
        animate("model/char/pcm", "pcm", body, "_at_s0", joints)


def spin_layers():
    layers = [("4390", 3, .99, .43, 0)]
    for turn, pitch in enumerate((2.42, 2.55, 2.68, 2.63, 2.36)):
        angle = 180 + 360 * turn
        passing = next(f for f in range(LEAP, CREST) if TWIST[f][1] >= angle)
        delay = round(1000 * (passing - CUTS[2][1]) / (60 * SPEED[2]))
        layers.append(("4450", 3, pitch, .89, delay))
        layers.append(("4470", 0, pitch * .65, .81, delay + 65))
    return layers


# Key, action, duration, velocity and IE3 layers (bank, wave, pitch, gain, delay in ms).
CUES = [
    (HOP, "hop", .39, 104, [("4270", 11, 1.12, .85, 0), ("2310", 7, 2.15, 1.07, 0)]),
    (CLAMP, "trap", .28, 97, [("000", 107, .96, .91, 0), ("0500", 4, 1.32, .23, 3)]),
    (34, "gather", .45, 75, [("4010", 4, 1.45, .88, 0)]),
    (LEAP, "takeoff", .42, 106, [("0850", 5, 1.31, .72, 0), ("000", 105, 1.14, .47, 0)]),
    (LEAP + 1, "spin", 1.25, 106, spin_layers()),
    (BREACH, "breach", .33, 71, [("0920", 7, 1.23, .63, 0)]),
    (CREST, "weightless", .42, 73, [("4470", 1, .92, .87, 0)]),
    (136, "draw", .34, 65, [("4470", 0, .94, .79, 0)]),
    (155, "windup", .87, 84, [("0920", 10, 1.27, .87, 0)]),
    (181, "swing", .16, 89, [("4470", 0, 1.55, .92, 0)]),
    (HIT, "strike", .23, 127, [("4470", 4, .82, .93, 0), ("035", 312, .84, .78, 0),
                               ("000", 108, .89, .83, 3)]),
    (RELEASE, "launch", 1.01, 120, [("0920", 12, 1.18, .80, 0), ("0500", 2, 1.18, .53, 12)]),
    (221, "entry", 1.16, 89, [("0500", 6, 1.18, .72, 0), ("4010", 4, 1.21, .44, 440)]),
]


def sound_bank():
    rate = 21000
    folder = DATA / "sound"
    entries = audio._bank_entries(folder)
    cues = []
    with (folder / "sound.pkb").open("rb") as archive:
        for _, name, seconds, velocity, layers in CUES:
            mix = [0.0] * round(seconds * rate)
            for bank, index, speed, gain, ms in layers:
                wave = audio.ie3_wave(archive, entries, bank, index, rate, speed)
                start = round(ms * rate / 1000)
                length = min(len(wave), len(mix) - start)
                fade = min(length // 3, round(0.095 * rate))
                for i in range(length):
                    mix[start + i] += wave[i] * gain * smooth((length - 1 - i) / fade)
            decay = {"takeoff": .29, "weightless": .32, "launch": .25, "entry": .31}.get(name)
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
    set_sprite_pos 0, 352, 170
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L3
    nameplate_show 1
    setup_end &
    set &L2, sub(op_4005("{CUTS[-1][0]}_cm"), 9)
    fade_in 1 &""")
    events = [(CLAMP, "move_sprite 0, 128, 166, 15 &"), (FIRST, "op_3081 0, 0 &"),
              (LEAP, "op_3083 L1, 0, 0 &"), (HOP, "set_effect_mode 0, 4 &"),
              (REVEAL, "set_effect_mode 0, 0 &"), (RELEASE, "op_3077 3 &"),
              (194, "set_effect_mode 0, 4 &"), (243, "move_sprite 0, -120, 166, 12 &")]

    for n, start, end in CUTS:
        commands = []
        if n != "08":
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
        for index, (key, *_) in enumerate(CUES, 1):
            if start <= key <= end:
                # Measured onset leads visible contact by one 30 Hz render step.
                delay = 2 if key in (CLAMP, LEAP, HIT, RELEASE) else 0
                tick = round((key - start) / SPEED[int(n)]) + delay
                ticks.setdefault(tick, []).append(f"play_se 2, {index} &")
        out.append("    timeline 0 {")
        for tick, actions in sorted(ticks.items()):
            out.append(f"        at_frame {tick} {{")
            out.extend("            " + a for a in actions)
            out.append("        }")
        if n == CUTS[-1][0]:
            out.extend(["        at_frame L2 {", "            fade_out 1", "        }"])
        out.append("    }")
        if n == "07":
            out.append("    free_player L1, 0")
    out += ["    free_ball 0"]
    out.extend(f"    free_effect {s}" for s in [0, *EFFECTS])
    out += ["    free_sprite 0", "    nameplate_destroy", "    op_304c", "}"]
    return "\n".join(out) + "\n"


def lettering():
    glyphs = [
        ("ぎ", 422, (42, 61), (27, 37)), ("ん", 135, (34, 58), (20, 30)),
        ("だ", 205, (63, 85), (27, 38)), ("ん", 135, (34, 58), (20, 30)),
        ("メテオ", 150, (9, 71), (9, 37)),
    ]
    assert "".join(g[0] for g in glyphs) == NAME
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    banner = banners / f"mbv_c{SLOT}.png"
    letters = [kit.cut_glyph(banners / f"mbv_c{n}.png", kit.BANNER_INK, *b) for _, n, b, _ in glyphs]
    kit.banner_png(banner, banners / "mbv_c217.png", letters, [2, 2, 2, 3])
    banner.with_suffix(".json").write_bytes((banners / "mbv_c217.json").read_bytes())
    kit.add_pack_entries(banners / "pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    plate = f"mbd_c{SLOT:08d}.png"
    template = plates / "mbd_c00000233.png"
    mark = kit.cut_glyph(template, {4}, 0, 112)
    small = [kit.cut_glyph(plates / f"mbd_c{n:08d}.png", kit.PLATE_INK, *cols) for _, n, _, cols in glyphs]
    kit.plate_png(plates / plate, template, small, [1, 1, 1, 1], mark=mark)
    meson = plates / "meson.build"
    text = meson.read_text()
    if plate not in text:
        anchor = f"    'mbd_c{SLOT - 1:08d}.png',"
        assert anchor in text
        meson.write_text(text.replace(anchor, anchor + f"\n    '{plate}',"))


def main():
    import gindan_meteor_art as art

    game = GameData()
    commands = game.load_commands()
    current = commands[SLOT]
    if current["actCode"] != ACT and (current["name"] or current["actCode"] or current["category"]):
        raise ValueError(f"Command {SLOT} occupied")
    store = Store()
    if current["actCode"] != ACT and ACT in store.codes():
        raise ValueError(f"Act {ACT} occupied")
    motion()
    art.build(sys.modules[__name__])
    lettering()
    sound_bank()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    commands[SLOT] = dict(commands[302], id=SLOT, name=NAME, actCode=ACT, growthType=101, element=4,
                          description="[山/やま]　ＴＰ４４　[１人/ひとり]　ロング\nシュート[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
