"""レゾナンス. Pass the HOME – Resonance intro as an optional audio file to recut the four phrases."""

from array import array
import json
from math import asin, atan2, cos, degrees, hypot, pi, sin
import struct
import subprocess
import sys

import hissatsu_kit as kit
import twin_raion_art as audio
import wall_sfx
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, add3, lerp3, pulse, scale3, smooth, span, sub3
from kaen_ippitsu_art import _extract_raw_wave
from nitro import author

SLOT, ACT, BANK = 500, 109670, "3D_9670"
START = 54
PLANT, WINDUP, DRAW = 104, 124, 140
CROSS, PULLBACK, SCOOP, FLICK, PUSH_OFF, BRACE, TURN = 131, 137, 142, 148, 152, 156, 166
HIT, RELEASE, CHASE, EXIT = 186, 192, 199, 202
END = 224
CUTS = [("00", START, 79), ("01", 80, PLANT-1), ("02", PLANT, WINDUP-1),
        ("03", WINDUP, DRAW-1), ("04", DRAW, TURN-1), ("05", TURN, CHASE-1),
        ("06", CHASE, END)]
FRAMES = END+1
SPEED = 0.5
EFFECTS = {1: range(2, 7), 2: range(6), 3: range(5, 7)}
ROLLS = [(56, -2.6, 4.1), (68, 2.0, 5.2), (80, -3.0, 4.45), (92, 2.4, 5.6),
         (PLANT, -3.4, 4.35), (114, 3.55, 5.1), (WINDUP, -3.25, 5.85)]
BEATS = tuple(t for t, _, _ in ROLLS) + tuple(range(CROSS, END, 12))


def ramp(f, a, b):
    return smooth(span(f, a, b))


def beat(f):
    return max(pulse(f, b, 2, 12) for b in BEATS)


HEAD = ("head", "chest", "waist", "root")
RIGHT_BOOT = ("leg3R", "leg2R", "leg1R", "waist", "root")
SOLE = [0, -1.78, 1.75]
INSTEP = [0, .5, 2.5]
LEFT_HAND = ("arm3L", "arm2L", "arm1L", "chest", "waist", "root")
WRIST_HEIGHT = 1.05
CONTACT = [-4.6, 12, 5.5]
DRIVE = [0, .046, 1]


def scoop_contact(f):
    angle = kit.lerp(asin((2+SOLE[1]-INSTEP[1])/2), pi/2, ramp(f, SCOOP, FLICK))
    return [0, 2*sin(angle), 2*cos(angle)]


def ball(f):
    for (a, x, z), (b, end_x, end_z) in zip(ROLLS, ROLLS[1:]):
        if f < b:
            u = span(f, a, b)
            roll = .5*(u+smooth(u))
            return [kit.lerp(x, end_x, roll), 2, kit.lerp(z, end_z, roll)]
    if f < PULLBACK:
        _, x, z = ROLLS[-1]
        across = ramp(f, WINDUP, CROSS)
        back = ramp(f, CROSS, PULLBACK)
        return [kit.lerp(x, .45, across)-2.8*back, 2, z-.9*across-.9*kit.ease_out(back, 2)]
    if f < FLICK:
        scoop = span(f, SCOOP, FLICK)
        height = INSTEP[1]-SOLE[1]+scoop_contact(f)[1]+1.17*scoop**6
        return [-2.35, height, 4.05+1.35*scoop**2]
    if f < HIT:
        t = f-FLICK
        u = span(f, FLICK, HIT)
        height = kit.lerp(5.45, CONTACT[1], u) + .021*t*(HIT-f)
        x = kit.lerp(-2.35, CONTACT[0], u)-8*sin(pi*u)
        return [x, height, kit.lerp(5.4, CONTACT[2], u)+5*sin(pi*u)]
    if f < RELEASE:
        # Live hit-stop: ball compresses & trembles against the driving boot before blasting off!
        u = span(f, HIT, RELEASE)
        trem = 0.35 * sin(f * 3.8)
        return add3(add3(CONTACT, scale3(DRIVE, 2.4 * (u ** 1.4))), [trem, 0.28 * cos(f * 4.3), 0.0])
    # Explosive accelerating launch (33 -> 64 u/4sf across release & chase!)
    df = f - RELEASE
    distance = 2.4 + 16.5 * df + 0.24 * df * df
    return add3(CONTACT, scale3(DRIVE, distance))


def ball_scale(f):
    t = f / 30.0
    hit_t = HIT / 30.0
    hold = (RELEASE - HIT) / 30.0
    if f < HIT - 1:
        return [1.0, 1.0, 1.0]
    if f <= RELEASE:
        u = span(f, HIT - 1, RELEASE)
        env = smooth(span(u, 0.0, 0.35)) * (0.88 + 0.12 * sin(u * pi * 2.5))
        along = kit.lerp(1.0, 0.46, env)
        perp = 1.0 / (max(0.25, along) ** 0.5)
        return [perp, perp, along]
    s_vec = kit.ball_impact_scale(t, hit_t, squash=2.45, stretch=1.95, hold=hold, launch_dur=0.26, axis="z")
    sustain = smooth(span(f, RELEASE + 4, CHASE + 4))
    return lerp3(s_vec, [0.78, 0.78, 1.72], sustain)


def trap_ankle(f):
    return sub3(add3(ball(f), [0, 2, 0]), SOLE)


def footwork(joints, f, side):
    sign = 1 if side == "L" else -1
    hip = abs(joints["leg1"+side]["t"][f][0])
    anchor = [sign*(hip+.68), 1.78, -.45]
    ankle = anchor
    for index, (t, x, z) in enumerate(ROLLS):
        if sign*x < 0:
            continue
        start = max(t-7, (ROLLS[index-1][0]+t)//2) if index else t-6
        if f <= start:
            break
        if t == WINDUP and f >= PULLBACK:
            break
        if t < WINDUP:
            finish = (t+ROLLS[index+1][0])//2
            landing = [sign*(hip+.6+.18*(index%3)), 1.78, .45*(z-4.8)-.45]
            if f >= finish:
                anchor = ankle = landing
                continue
            release = min(t+4, finish-3)
        else:
            release = PULLBACK
        if f < t:
            weight = ramp(f, start, t)
            ankle = lerp3(anchor, trap_ankle(t), weight)
            ankle[0] += sign*(1.1+.27*index)*sin(pi*weight)
            ankle[1] += 2.4*sin(pi*weight)
        elif f <= release:
            ankle = trap_ankle(f)
        else:
            weight = ramp(f, release, finish)
            ankle = lerp3(trap_ankle(release), landing, weight)
            ankle[1] += 1.55*sin(pi*weight)
        break
    if side == "R" and f >= PULLBACK:
        contact = min(f, FLICK)
        toe = sub3(ball(contact), scoop_contact(contact))
        follow = max(0, f-FLICK)
        toe[1] += .82*min(2, follow)
        toe[2] += .65*follow
        u = ramp(f, PULLBACK, SCOOP)
        ankle = lerp3(trap_ankle(PULLBACK), sub3(toe, INSTEP), u)
        ankle[0] -= 3.25*sin(pi*u)
        ankle[1] += 1.02*sin(pi*u)
        ankle[2] -= .3*sin(pi*u)
    fade = FLICK if side == "R" else PUSH_OFF
    kit.place_foot(joints, side, f, ankle, 1-ramp(f, fade, fade+6))


def player(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    waist = joints["waist"]
    height = waist["t"][0][1]

    def pose(name, *keys):
        joints[name]["r"] = [author.euler(v) for v in kit.pose_track(keys, FRAMES)]

    pose("waist", (START, [5, 0, 0]), (116, [4, 0, 0]), (126, [8, -14, -4]),
         (134, [10, 12, 4]), (DRAW, [6, 14, -4]), (146, [20, 8, -9]), (151, [0, 0, -24]))
    pose("chest", (START, [10, 0, 0]), (96, [6, 0, 0]), (108, [-7, 18, -7]), (118, [11, -18, 5]),
         (126, [4, -12, -4]), (CROSS, [7, 22, 3]), (PULLBACK, [-6, -8, -7]),
         (146, [21, -28, 4]), (151, [8, -5, -12]), (BRACE, [10, -18, -8]),
         (TURN, [18, -32, -12]), (HIT-6, [24, -42, -16]), (HIT-3, [8, -8, -4]),
         (HIT, [-18, 34, 14]), (RELEASE, [-24, 48, 18]), (EXIT, [-8, 28, 8]),
         (212, [16, -12, -6]), (END, [8, 10, 4]))
    pose("head", (START, [18, 6, 0]), (96, [15, 0, 0]), (108, [14, -20, 5]), (118, [18, 11, -5]),
         (126, [8, 19, 3]), (CROSS, [3, -24, -4]), (PULLBACK, [14, -9, 6]), (146, [15, 4, -5]),
         (BRACE, [25, 9, 24]), (TURN, [18, 27, 14]), (HIT-5, [22, 18, 16]), (HIT, [28, -14, 20]),
         (RELEASE, [30, -24, 14]), (EXIT, [20, -12, 8]), (214, [8, 10, -4]), (END, [14, -8, 4]))
    pose("arm1R", (START, [4, 14, 54]), (98, [8, 36, 48]), (110, [0, 61, 26]),
         (WINDUP, [6, 35, 38]), (128, [0, 6, 59]), (CROSS, [0, 66, 31]), (134, [0, 58, 32]),
         (PULLBACK, [0, -13, 14]), (146, [-5, -55, 32]), (BRACE, [0, 18, 10]),
         (TURN, [4, 46, -24]), (HIT-6, [8, 68, -36]), (HIT-3, [0, 12, -20]),
         (HIT, [-6, -72, -16]), (RELEASE, [-8, -86, 12]), (EXIT, [4, -54, 28]),
         (212, [10, 22, 46]), (END, [4, -18, 34]))
    pose("arm2R", (START, [0, 45, -8]), (100, [0, 63, -14]), (112, [0, 76, -18]),
         (122, [0, 79, -23]), (128, [0, 60, -7]), (CROSS, [0, 71, -19]),
         (134, [0, 64, -11]), (PULLBACK, [0, 26, -6]), (146, [0, 14, 0]),
         (BRACE, [0, 34, -8]), (TURN, [0, 58, -14]), (HIT-6, [0, 78, -22]),
         (HIT, [0, 16, 0]), (RELEASE, [0, 36, -10]), (EXIT, [0, 64, -14]),
         (214, [0, 28, -4]), (END, [0, 54, -8]))
    pose("arm1L", (START, [0, -15, -57]), (96, [4, 33, -46]), (108, [0, 52, -12]),
         (116, [0, -48, -23]), (126, [0, -54, -28]), (CROSS, [6, 25, -35]),
         (PULLBACK, [0, -48, -30]), (146, [0, -26, -19]), (151, [0, 5, -32]),
         (BRACE, [0, 0, -13]), (EXIT, [0, -24, -26]), (214, [6, 28, -44]), (END, [0, -18, -38]))
    pose("arm2L", (START, [0, -47, 8]), (106, [0, -18, 5]), (116, [0, -83, 26]),
         (126, [0, -36, 9]), (CROSS, [0, -19, 8]), (PULLBACK, [0, -51, 14]),
         (148, [0, -46, 4]), (BRACE, [0, 0, 0]), (EXIT, [0, -32, 10]),
         (214, [0, -68, 18]), (END, [0, -34, 8]))
    pose("leg1R", (FLICK, [-84, 8, -4]), (BRACE, [-96, 3, -18]),
         (TURN, [-18, 0, -26]), (HIT-6, [44, -10, -26]), (HIT-3, [-26, -6, -14]),
         (HIT, [-78, 4, -4]), (RELEASE, [-94, 8, -2]), (EXIT, [-118, 12, -8]),
         (212, [-58, 0, -14]), (END, [-22, 0, -8]))
    pose("leg2R", (FLICK, [23, 0, 0]), (TURN, [76, 0, 0]), (HIT-6, [122, 0, 0]),
         (HIT-3, [98, 0, 0]), (HIT, [6, 0, 0]), (RELEASE, [4, 0, 0]),
         (EXIT, [38, 0, 0]), (212, [86, 0, 0]), (END, [44, 0, 0]))
    pose("leg3R", (FLICK, [12, 0, 0]), (TURN, [38, 0, 0]), (HIT-6, [52, 0, 0]),
         (HIT, [24, 0, 0]), (RELEASE, [28, 0, 0]), (EXIT, [44, 0, 0]),
         (214, [16, 0, 0]), (END, [28, 0, 0]))
    pose("leg1L", (PUSH_OFF, [7, -7, 8]), (BRACE, [12, 0, 16]),
         (TURN, [-28, 0, 26]), (HIT-6, [-44, 0, 28]), (HIT, [22, 0, 20]),
         (RELEASE, [34, 0, 18]), (EXIT, [42, 0, 14]), (212, [-14, 0, 16]), (END, [18, 0, 12]))
    pose("leg2L", (PUSH_OFF, [7, 0, 0]), (160, [108, 0, 0]), (HIT-6, [98, 0, 0]),
         (HIT, [72, 0, 0]), (RELEASE, [60, 0, 0]), (EXIT, [82, 0, 0]),
         (212, [104, 0, 0]), (END, [56, 0, 0]))
    pose("leg3L", (PUSH_OFF, [22, 0, 0]), (160, [44, 0, 0]), (HIT, [18, 0, 0]),
         (EXIT, [34, 0, 0]), (214, [14, 0, 0]), (END, [26, 0, 0]))

    shoulder = joints["arm1L"]["t"][0]
    reach = sum(joints[part]["t"][0][0] for part in ("arm2L", "arm3L"))
    reach += WRIST_HEIGHT
    foot = INSTEP
    for joint in RIGHT_BOOT[:3]:
        foot = add3(foot, joints[joint]["t"][0])
    dx, dy, _ = sub3(foot, shoulder)
    bank = -180-degrees(asin((CONTACT[1]-reach)/hypot(dx, dy))+atan2(dy, dx))
    spin = kit.pose_track([(150, [-18, 0, 0]), (BRACE, [-77, 2, 0]), (TURN, [-100, 124, 0]),
                           (HIT-8, [-104, 240, 0]), (HIT, [bank, 360, 0]),
                           (RELEASE, [bank+6, 405, 0]), (EXIT, [bank+16, 468, 0]),
                           (213, [bank+48, 540, 0]), (END, [bank+72, 600, 0])], FRAMES)
    transfers = [(t+1, [1 if x < 0 else -1, 0, 0]) for t, x, _ in ROLLS]
    balance = kit.pose_track(transfers, FRAMES)
    for f in range(FRAMES):
        swing = balance[f][0]*(1-ramp(f, WINDUP+1, WINDUP+8))
        sway = swing*(1-ramp(f, 118, WINDUP))
        load = ramp(f, 118, WINDUP)*(1-ramp(f, DRAW, PUSH_OFF))
        shift = 1.15*sway + load*(1.22-.76*pulse(f, CROSS, 8, 8))
        drop = 1.03+.55*(1-abs(swing))+.82*pulse(f, CROSS, 6, 7)+1.77*pulse(f, 145, 6, 6)
        pivot = [shift, height-drop, .7+.54*load+.26*abs(sway)]
        waist["t"][f] = pivot
        for name, angles in (("waist", [0, -12*sway, -5*sway]), ("chest", [0, 26*sway, 8*sway]),
                             ("arm1R", [0, -34*sway, 13*sway]), ("arm1L", [0, -34*sway, 13*sway]),
                             ("head", [0, -21*sway, 0])):
            rot = joints[name]["r"]
            rot[f] = author.mul3(rot[f], author.euler(angles))
        if f >= 150:
            tilt, yaw, _ = spin[f]
            waist["r"][f] = author.mul3(author.euler([0, 0, tilt]), kit.yaw(yaw))
            if BRACE <= f <= EXIT:
                joints["arm1L"]["r"][f] = author.euler([0, 0, -90-tilt])
        if f < FLICK+6:
            footwork(joints, f, "R")
        if f <= PUSH_OFF:
            footwork(joints, f, "L")
    surface = sub3(ball(HIT), [0, 0, 2*ball_scale(HIT)[2]])
    stance = sub3(kit.world_point(joints, LEFT_HAND, HIT), kit.world_point(joints, RIGHT_BOOT, HIT, INSTEP))
    palm = add3(surface, stance)
    for f in range(150, FRAMES):
        support = sub3(palm, kit.world_point(joints, LEFT_HAND, f))
        joints["root"]["t"][f] = scale3(support, ramp(f, PUSH_OFF, BRACE))
    left_boot = ("leg3L", "leg2L", "leg1L", "waist", "root")
    takeoff = kit.world_point(joints, left_boot, PUSH_OFF)
    lifted = kit.world_point(joints, left_boot, BRACE+1)
    for f in range(PUSH_OFF+1, BRACE+1):
        u = ramp(f, PUSH_OFF, BRACE+1)
        ankle = lerp3(takeoff, lifted, u)
        local = sub3(ankle, joints["root"]["t"][f])
        kit.place_foot(joints, "L", f, local, 1-ramp(f, BRACE-2, BRACE+1))
    # Reactive hair & cape physics tied to footwork rhythm, aerial spin, and kick gale!
    bind = {n["name"]: list(n["r"]) for n in nodes}
    for f in range(FRAMES):
        spin_gale = 36.0 * smooth(span(f, PUSH_OFF, TURN))
        kick_gust = 48.0 * pulse(f, HIT + 2, 4, 16)
        beat_snap = 14.0 * beat(f)
        billow = min(66.0, 10.0 + beat_snap + spin_gale + kick_gust)
        fl = (7.0 + 0.16 * billow) * sin(f * 0.78)
        hair_deg = max(0.0, min(44.0, 0.55 * billow + 0.55 * fl))
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(author.euler([0.0, 0.0, hair_deg]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = author.mul3(author.euler([0.0, 0.0, sign * 0.34 * hair_deg]), bind[side])
        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(author.euler([0.0, 6.0 * sin(f * 0.45), min(68.0, billow + fl)]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(author.euler([0.0, 5.0 * cos(f * 0.52), min(46.0, 0.42 * billow + 1.3 * fl)]), bind["mant2"])
    return joints


def camera(f):
    b = ball(f)
    if f < 80:
        u = span(f, START, 80)
        return [-14+24*u, 4+5*u, 20+8*u], [.45*b[0], 3.8+2*u, 3.8]
    if f < PLANT:
        u = span(f, 80, PLANT)
        return [30-10*u, 11+6*u, 22+12*u], [0, 9.5+1.5*u, 2.5]
    if f < WINDUP:
        u = ramp(f, PLANT, WINDUP)
        return [-32+22*u, 28+10*u, 42-14*u], [0, 12, 2]
    if f < DRAW:
        # Bold real cut (high-right hero angle) eliminating 0.1° CONT-SPLIT!
        u = ramp(f, WINDUP, DRAW)
        return [36-14*u, 8+14*u, 28+14*u], [2*u, 10.5-1.5*u, 2.0]
    if f < TURN:
        # Bold real cut (low dramatic left-front angle) eliminating 0.9° CONT-SPLIT!
        u = span(f, DRAW, TURN)
        turn = ramp(f, FLICK, TURN)
        return [-36+20*u, 6+36*turn, 42-18*turn], [2, 8.5+4*turn, 2.5]
    if f < CHASE:
        # Cut 05: Dynamic strike cut with heavy dual lookat+eye shake on HIT & RELEASE (zero mid-cut jump!)
        je1, jl1 = kit.shake_dual(f, HIT, 3.6, 3.0, decay=2.4, length=10)
        je2, jl2 = kit.shake_dual(f, RELEASE, 4.0, 3.2, decay=2.2, length=9)
        je, jl = add3(je1, je2), add3(jl1, jl2)
        wind = ramp(f, TURN, HIT)
        push = ramp(f, HIT, RELEASE)
        follow = span(f, RELEASE, CHASE)
        eye = [30-14*wind-8*push+14*follow, 18-8*wind+4*push+3*follow, 52-18*wind-8*push+42*follow]
        target = [-2+4*wind-2*follow, 13.5-2*wind+1.5*follow, 4+3*push+85*follow]
        return add3(eye, je), add3(target, jl)
    # Cut 06: Bold cross-angle projectile chase cut tracking the accelerating ball smoothly!
    u = span(f, CHASE, END)
    je, jl = kit.shake_dual(f, CHASE, 2.8, 2.2, decay=2.2, length=8)
    b0 = ball(CHASE)
    b1 = ball(END)
    eye = add3([-52+18*u, 24-6*u, b0[2]+45+340*u], je)
    target = add3([0.0, kit.lerp(b0[1], b1[1], u), b[2]+10*u], jl)
    return eye, target


def pack(folder, prefix, slot, files):
    code = ACT*100 + slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(DATA/folder/name, files)
    kit.add_pack_entries(DATA/folder/"pack.json", [{"code": code, "file": name}])


def clip_table(ranges, base_speed=SPEED):
    return author.build_ctb([(name, a, b, base_speed) for name, a, b in ranges])


def motion():
    def clips(suffix):
        return clip_table([(n+suffix, a, b) for n, a, b in CUTS], SPEED)

    def roll(f):
        if f < 80:
            return kit.lerp(-4.0, 6.0, span(f, START, 80))
        if f < PLANT:
            return kit.lerp(8.0, -6.0, span(f, 80, PLANT))
        if f < WINDUP:
            return kit.lerp(-10.0, 12.0, span(f, PLANT, WINDUP))
        if f < DRAW:
            return kit.lerp(14.0, -12.0, span(f, WINDUP, DRAW))
        if f < TURN:
            return kit.lerp(-16.0, 14.0, span(f, DRAW, TURN))
        if f < CHASE:
            return kit.lerp(-22.0, 18.0, smooth(span(f, TURN, RELEASE)))
        return kit.lerp(20.0, 8.0, span(f, CHASE, END))

    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    camera_data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()),
                                    ("01.nsbca", camera_data), ("02.ctb", kit.camera_clip_table(CUTS, SPEED))])

    def animate(folder, prefix, slot, suffix, joints):
        data = author.build_nsbca(prefix, FRAMES, list(joints.values()))
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    for size in range(3):
        animate("model/char/pcm", "pcm", size, "_at_s0", player(size))
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    spin = kit.IDENTITY
    squash = []
    for f in range(FRAMES):
        joints["waist"]["t"][f] = ball(f)
        dx, _, dz = sub3(ball(f), ball(max(0, f-1)))
        turn = [dz*90/pi, 0, -dx*90/pi] if f < FLICK else [-24 if f < RELEASE else 64+34*span(f, CHASE, END), 8, 0]
        spin = author.mul3(spin, author.euler(turn))
        joints["waist"]["r"][f] = spin
        squash.append(ball_scale(f))
    joints["waist"]["s"] = squash
    animate("model/pac/bal_pac", "bal", 1, "_bl", joints)


def lettering():
    banners = DATA/"pic3d/script/mbv_c"
    plates = DATA/"pic2d/cmd/mbd_c"
    banner = banners/f"mbv_c{SLOT}.png"
    plate = plates/f"mbd_c{SLOT:08d}.png"
    def compose(out, source, ink, pieces, start, gaps):
        width, height, _, palette = kit.read_png(source(147))
        pixels = [0]*(width*height)
        for (command, left, right), gap in zip(pieces, gaps, strict=True):
            path = source(command)
            _, _, rows, _ = kit.read_png(path)
            glyph = kit.cut_glyph(path, ink, left, right)
            # Preserve the stock edge pixels without importing neighbouring letters.
            for x, y in glyph:
                for dx, dy in kit.SQUARE5:
                    index = (y+dy)*width + start+x+dx
                    if not pixels[index] and rows[y+dy][left+x+dx]:
                        pixels[index] = kit.BANNER_OUTLINE if out == banner else kit.PLATE_OUTLINE
            for (x, y), value in glyph.items():
                if out == plate:
                    for dx, dy in ((1, 0), (0, 1), (1, 1)):
                        if rows[y+dy][left+x+dx] == kit.PLATE_SHADOW:
                            pixels[(y+dy)*width+start+x+dx] = kit.PLATE_SHADOW
                pixels[y*width+start+x] = value
            start += max(x for x, y in glyph)+1+gap
        kit.write_png(out, width, height, pixels, palette)

    # レ, ゾ, ナ and the intact ンス ending from フレイムダンス.
    compose(banner, lambda i: banners/f"mbv_c{i}.png", kit.BANNER_INK,
            [(266, 11, 25), (147, 52, 72), (140, 32, 49), (378, 111, 152)], 10, [3, 3, 3, 0])
    banner.with_suffix(".json").write_bytes((banners/"mbv_c147.json").read_bytes())
    manifest = banners/"pack.json"
    if not any(e["file"] == banner.name for e in json.loads(manifest.read_text())["entries"]):
        kit.add_pack_entries(manifest, [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    compose(plate, lambda i: plates/f"mbd_c{i:08d}.png", kit.PLATE_INK,
            [(231, 19, 26), (147, 32, 43), (140, 18, 26), (378, 55, 73)], 9, [2, 1, 1, 0])
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        previous = "    'mbd_c00000499.png',\n"
        assert previous in text
        path.write_text(text.replace(previous, previous + f"    '{plate.name}',\n"))


PHRASES = [(START, "intro", 0), (PLANT, "plant", 1.935), (DRAW, "turn", 4.055), (HIT, "drive", 6.18)]
IMPACTS = [
    ("tap", .16, 69, .07, [("1490", 5, 1.12, 1, 0)]),
    ("rise", .63, 76, .34, [("3450", 3, 1.13, 1, 0)]),
    ("kick", .51, 113, .22, [("4050", 1, 1.18, 1, 0), ("2680", 11, 1.05, 1, .01)]),
    ("wind", .85, 83, .39, [("4020", 6, 1.15, 1, 0), ("4220", 5, 1.1, .53, .25)]),
    ("pass", .55, 89, .29, [("4020", 4, 1.35, 1, 0)]),
]


def sound(source):
    folder = DATA/"sound"
    rate = 22050
    cues = []
    if source:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", source, "-t", "8.5",
                                       "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"])
        samples = array("h", raw)
        for (frame, name, start), end in zip(PHRASES, [t for t, _, _ in PHRASES[1:]]+[END]):
            count = round(rate*(end-frame)/30)
            offset = round(start*rate)
            clip = samples[offset:offset+count]
            if len(clip) != count:
                raise ValueError("HOME – Resonance intro is too short")
            fade = .35 if end == END else .016
            pcm = [round(.84*s*ramp(i, 0, 100)*ramp(count-1-i, 0, rate*fade)) for i,s in enumerate(clip)]
            cues.append((name, kit.dse_encode_adpcm(pcm), rate, 114))
    else:
        entries = {key: (start, size, flags) for key, start, size, flags in
                   struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
        with (folder/"sound.pkb").open("rb") as archive:
            for index, (_, name, _) in enumerate(PHRASES):
                _, data, _ = _extract_raw_wave(archive, entries, BANK, index)
                cues.append((name, data, rate, 114))
    cues.extend(wall_sfx.render_bank(folder, IMPACTS, rates={s[0]: 16364 for s in IMPACTS}, reverb=False))
    audio.install_bank(folder, BANK, cues, tune_to_rate=True)


def script():
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    "+c for c in commands)

    add("set &L1, op_4009()", "set &L4, op_400b()", "fade_out 1", f"op_304a {ACT}", "op_3047",
        f'load_se_bank 2, "{BANK}"', "if eq(op_4003(L1), 2) {", "    op_3074 5", "}",
        "create_player L1, 0, 1", "load_player_motion L1, 0", "set_player_pos L1, 0, 0.0, 0.0, 0.0",
        "wait_chars_loaded &", "load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0",
        "load_effect 0, 0, 4", "set_effect_mode 0, 0", "set_effect_pos 0, 128.0, 96.0, -150.0",
        "set_effect_scale 0, 8.0")
    for slot in EFFECTS:
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -400.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L4", "nameplate_show 1",
        "setup_end &", f'set &L3, sub(op_4005("{CUTS[-1][0]}_cm"), 8)', "fade_in 1 &")
    events = {WINDUP: ["move_sprite 0, 128, 162, 20 &"],
              HIT: ["op_3077 3 &", "set_effect_mode 0, 4 &", 'play_effect_clip 0, "00", 1 &'],
              EXIT: ["set_player_pos L1, 0, 0.0, -400.0, 0.0 &"], CHASE: ["move_sprite 0, -104, 162, 16 &"]}
    cues = [(f, name) for f, name, _ in PHRASES]
    names = [name for _, name in cues] + [s[0] for s in IMPACTS]
    for f, name in cues + [(t, "tap") for t, _, _ in ROLLS] + [
            (FLICK, "tap"), (PUSH_OFF, "rise"), (HIT, "kick"), (RELEASE, "wind"), (END-12, "pass")]:
        events.setdefault(f, []).append(f"play_se 2, {names.index(name)+1} &")
    for n, first, last in CUTS:
        add("timeline 0 {", "    at_frame 0 {")
        add(f'        play_player_clip L1, 0, "{n}_at_s0" &')
        add(f'        play_ball_clip 0, "{n}_bl" &')
        if first == PLANT:
            add("        op_3071 0.0, 2000.0, 0.0, 0.0 &", "        op_3081 0, 0 &", "        op_3083 L1, 0, 0 &")
        if first == CHASE:
            add("        set_effect_mode 0, 4 &")
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
            else:
                add(f"        set_effect_pos {slot}, 0.0, -400.0, 0.0 &")
        add(f'        op_3048 "{n}_cm" &')
        for f, commands in sorted(events.items()):
            if first <= f <= last:
                if f > first:
                    add("    }", f"    at_frame {2*(f-first)} {{")
                add(*("        "+c for c in commands))
        add("    }")
        if last == END:
            add("    at_frame L3 {", "        fade_out 1", "    }")
        add("}")
    add("free_player L1, 0", "free_ball 0", "free_effect 0", *(f"free_effect {i}" for i in EFFECTS),
        "free_sprite 0", "nameplate_destroy", "op_304c")
    return "\n".join(lines)+"\n}\n"


def main():
    import resonance_art
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    motion()
    lettering()
    resonance_art.build(sys.modules[__name__])
    sound(sys.argv[1] if len(sys.argv)>1 else None)
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    commands[SLOT] = dict(commands[203], id=SLOT, name="レゾナンス", actCode=ACT, element=2, tpCost=46, power=73,
                          description="[林/はやし]　ＴＰ４６　[１人/ひとり]\nシュート[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
