"""Build パシフィックステイト. Pass the Pacific State 12" preview as --audio to refresh the music."""

import argparse
import struct
import subprocess
import sys
from array import array
from math import asin, atan2, degrees, hypot, pi, sin, sqrt, tanh, tau

import hissatsu_kit as kit
import pacific_state_art as art
from abbey_road_art import ie3_wave
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, add3, lerp3, pulse, smooth, span, sub3
from kaen_ippitsu_art import _extract_raw_wave
from nitro import author
from nitro.author import euler
from twin_raion_art import install_bank

SLOT, ACT, BANK = 503, 109660, "3D_9660"
NAME = "パシフィックステイト"
CUTS = [("00", 0, 31), ("01", 32, 47), ("02", 48, 69),
        ("03", 70, 112), ("04", 113, 158)]
FRAMES = CUTS[-1][2]+1
EFFECTS = {1: range(1, 5), 2: range(5), 3: range(3, 5)}
TRAP, FLICK, POP, LIFT, HIT, RELEASE, SKIP = 25, 29, 44, 68, 87, 93, 122
CONTACT = [2, 48, 23]
BOOT = ["leg3R", "leg2R", "leg1R", "waist", "root"]
HEEL = [0, -.95, -.7]
INSTEP = [0, -.25, 2.45]
SCOOP = [2.7, 4.5, 5.7]
JUGGLE = [-2.7, 5.35, 7.65]


def ramp(f, start, end):
    return smooth(span(f, start, end))


def beat(f):
    return max(pulse(f, round(i*14.5), 2, 10) for i in range(13))


def drive(f):
    u = span(f, HIT, RELEASE)
    return [0, -.8*u, 3.0*u]


def ball(f):
    if f < TRAP:
        return [-3+6.6*ramp(f, 5, 16)-.9*ramp(f, 17, TRAP), 2,
                4.4+1.5*ramp(f, 5, 16)-2.8*ramp(f, 17, 23)]
    if f <= FLICK:
        u = span(f, TRAP, FLICK)
        return [SCOOP[0], 2+2.5*u**3, 3.1+2.6*u*u]
    if f <= POP:
        u = span(f, FLICK, POP)
        return add3(lerp3(SCOOP, JUGGLE, u), [0, 46*u*(1-u), 31*u*(1-u)])
    if f <= HIT:
        u = span(f, POP, HIT)
        return add3(lerp3(JUGGLE, CONTACT, u), [-4*sin(pi*u), 120*u*(1-u), 3*sin(pi*u)])
    if f <= RELEASE:
        trem = 0.32 * sin(f * 3.9)
        return add3(add3(CONTACT, drive(f)), [trem, 0.25 * sin(f * 4.7), 0.0])
    down = span(f, RELEASE, SKIP)
    up = span(f, SKIP, FRAMES-1)
    dt = f - RELEASE
    origin = add3(CONTACT, lerp3(drive(RELEASE), [0, 0, 0], down))
    return add3(origin, [10*sin(.12*dt)*sin(pi*dt/68), -46*down**1.25+32*up*(1-.82*up), 16.5*dt + 0.11*dt*dt])


def deck(f):
    u = span(f, 49, LIFT)
    bank = 10*sin(2*pi*u)
    return [-5*sin(pi*u)*(1-u**4), 6*u**3, 10*u*u], euler([-19*u*u, -65*u, bank])


def player(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}

    def keys(*poses):
        return kit.pose_track([(f, list(v)) for f, *v in poses], FRAMES)

    def pose(name, *poses):
        joints[name]["r"] = [euler(v) for v in keys(*poses)]

    pose("waist", (0, 19, -16, -5), (9, 13, 21, 9), (16, 26, 32, 3), (24, 30, 4, -8),
         (31, -12, -24, 8), (36, 10, -14, 3), (41, -4, -30, 7), (47, -19, 22, -15),
         (53, 9, 23, 4), (65, 44, -22, 12), (68, 6, -18, 8), (74, 29, 16, -23),
         (78, 63, 18, -12), (83, 86, -14, 6), (85, 126, -6, 2), (HIT, 164, 4, 0),
         (90, 178, 12, 6), (RELEASE, 194, 18, 10), (101, 258, 28, 18), (112, 316, 14, 8))
    pose("chest", (0, 14, 33, 5), (14, 5, -30, 6), (24, 11, -14, -9), (30, -8, 38, 8),
         (36, 4, 17, -4), (42, 1, 27, 2), (47, -11, -28, 5), (58, 9, 27, -8), (66, 22, 48, 11),
         (73, -14, -15, -14), (79, -24, -22, -10), (84, -30, 14, -8), (86, -18, -6, 2),
         (HIT, 12, -22, 8), (90, 20, -28, 12), (RELEASE, 28, -32, 14),
         (101, 34, -16, 18), (112, 18, 10, 6))
    pose("head", (0, -5, -17, 0), (18, -6, 20, 6), (29, 22, -7, 3), (34, -4, 20, -10),
         (39, 8, -33, 11), (44, 28, -19, 8), (51, -13, -37, -9), (64, -58, 14, -11),
         (71, -33, 13, -4), (79, -39, -11, 6), (84, -42, -16, 6), (HIT, 14, -10, 4),
         (RELEASE, 24, -18, -4), (102, 12, -22, -10), (112, 4, -8, 0))
    pose("arm1R", (0, 0, -42, 27), (15, 0, 48, 35), (26, 0, 17, 59), (32, 0, -34, 19),
         (36, 0, -22, 28), (40, 0, 28, 4), (44, 0, -51, 13), (54, 0, 25, 29), (64, 0, -49, 38),
         (70, 0, 51, -24), (76, 0, 18, -63), (84, 0, -34, -22), (HIT, 0, -48, 36),
         (RELEASE, 0, -56, 52), (102, 0, 18, 56), (112, 0, -24, 34))
    pose("arm2R", (0, 0, 39, 0), (23, 0, 68, 0), (30, 0, 27, -38), (34, 0, 4, -122),
         (37, 0, 1, -125), (43, 0, 17, -6), (56, 0, 43, 6), (65, 0, 77, 0), (72, 0, 33, -8),
         (83, 0, 72, -10), (HIT, 0, 22, 0), (RELEASE, 0, 46, -6), (102, 0, 78, 0), (112, 0, 42, 0))
    pose("arm1L", (0, 0, -31, -29), (15, 0, 17, -4), (27, 0, 46, -19), (33, 0, -35, 28),
         (37, 0, 15, -30), (41, 0, 38, -37), (46, 0, -42, 23), (55, 0, 28, -4), (63, 0, -49, -38),
         (70, 0, 24, -13), (76, 0, -41, 44), (83, 0, 28, 32), (HIT, 0, 48, -28),
         (RELEASE, 0, 56, -42), (102, 0, -34, -38), (112, 0, 14, -22))
    pose("arm2L", (0, 0, -57, 0), (17, 0, -17, 0), (26, 0, -37, 8), (35, 0, -12, 7),
         (42, 0, -46, 31), (51, 0, -17, -8), (66, 0, -71, 7), (72, 0, -40, 0),
         (83, 0, -20, 8), (HIT, 0, -64, 14), (RELEASE, 0, -82, 18), (102, 0, -90, 10), (112, 0, -48, 6))
    pose("arm3L", (0, 0, 0, 0), (34, 25, 0, 16), (42, -13, 0, -18), (64, 32, 13, -10), (79, -30, -12, 21), (102, 0, 0, 0))
    pose("arm3R", (0, 0, 0, 0), (34, -13, 35, -22), (46, -23, -12, 18), (68, 34, 15, 27), (102, 0, 0, 0))
    for side, sign in (("L", 1), ("R", -1)):
        # Snap-extension double-kick: deep coil (83-84) -> explosive hip & knee extension into HIT (87) -> live drive to RELEASE (93)!
        pose("leg1"+side, (66, -27, 0, 5*sign), (72, -28-52*sign, 0, 19*sign),
             (76, 4-36*sign, 0, 22*sign), (81, -18, 0, 12*sign),
             (84, -32, 0, 6*sign), (HIT, 26, 0, 0), (RELEASE, 42, 0, 4*sign),
             (102, -48-34*sign, 0, 16*sign), (112, -26-18*sign, 0, 10*sign))
        pose("leg2"+side, (66, 41, 0, 0), (73, 63+36*sign, 0, 0), (78, 45+19*sign, 0, 0),
             (83, 106, 0, 0), (85, 88, 0, 0), (HIT, 12, 0, 0),
             (RELEASE, 6, 0, 0), (102, 64+38*sign, 0, 0), (112, 42+22*sign, 0, 0))
        pose("leg3"+side, (66, 0, 0, 0), (74, 41, 0, 0), (83, 46, 0, 0),
             (HIT, 28, 0, 0), (RELEASE, 34, 0, 0), (102, 48, 0, 0), (112, 18, 0, 0))
        thigh = joints["leg1"+side]
        leg = ["leg3"+side, "leg2"+side, "leg1"+side]
        ankle = joints["leg3"+side]["r"]
        for f in range(HIT-2, RELEASE+2):
            close = pulse(f, HIT, 3, RELEASE-HIT+2)
            toe = author.mul3(author.axis(1, 11*sign*close), ankle[f])
            hip = thigh["t"][f]
            x, y, _ = sub3(kit.world_point(joints, leg, f), hip)
            offset = sign*1.06-hip[0]-kit.apply3(HEEL, toe)[0]
            ratio = max(-0.98, min(0.98, offset / max(1e-3, hypot(x, y))))
            turn = degrees(asin(ratio)-atan2(x, -y))*close
            knee = joints["leg2"+side]["r"][f]
            shin = author.mul3(knee, thigh["r"][f])
            thigh["r"][f] = author.mul3(thigh["r"][f], author.axis(2, turn))
            ankle[f] = author.mul3(author.mul3(toe, shin), kit.transpose(author.mul3(knee, thigh["r"][f])))
    weight = keys((0, 1, -2, .5), (9, 1.3, -1.7, 1), (14, -.4, -2.9, .6), (17, -1.2, -2.4, 1.3), (24, -1, -3, .8),
                  (30, -.4, -1.4, 1), (36, .4, -.9, .3), (42, 1.1, -3.5, 1.4), (47, 1, -1.5, 1.1),
                  (55, -.1, -2, 0), (61, 0, -2.5, .1), (65, 0, -4.6, .2),
                  (66, 0, -4.3, .18), (67, 0, -3.1, .1), (LIFT, 0, -.8, 0))
    scoop = []
    for f in range(TRAP, FLICK+1):
        rise = .7+1.2*span(f, TRAP, FLICK)**3
        contact = sub3(ball(f), [0, rise, sqrt(2.04**2-rise**2)])
        scoop.append((f, *sub3(contact, INSTEP)))
    feet = {
        "R": keys((0, -3, 5.45, 3.2), (5, -3, 5.45, 3.2), (10, -.15, 5.45, 3.84),
                  (12, -1.1, 4.9, 1.9), (14, -2.1, 1.55, .2), (38, -2.1, 1.55, .2),
                  (40, -2.7, 2.3, -1.5), (42, -3, 1.8, -.3), (43, -2.9, 2.35, 2.6),
                  (POP, -2.7, 3.7, 4.45), (46, -3.4, 7.75, 6.2), (49, -3.6, 6.1, 4.7),
                  (53, -3, 1.55, .2), (67, -3, 1.55, .2)),
        "L": keys((0, 2.4, 1.55, .5), (14, 2.4, 1.55, .5), (16, 3.7, 5.8, 3.8),
                  (17, 3.6, 5.45, 4.7), (21, 2.8, 5.45, 2.1), (23, 2.8, 4.55, -1.74),
                  *scoop, (30, 3.1, 5.3, 4.15), (31, 3.5, 7.35, 5.25), (34, 2.3, 1.55, .6),
                  (55, 2.3, 1.55, .6), (62, 3, 1.55, .4), (67, 3, 1.55, .4))}
    root = joints["root"]
    hip = joints["waist"]["t"][0]
    for f in range(LIFT+1):
        base, rot = deck(f)
        root["t"][f] = add3(base, kit.apply3(weight[f], rot))
        root["r"][f] = rot
        for side in "LR":
            kit.place_foot(joints, side, f, sub3(feet[side][f], weight[f]))
    origin = kit.world_point(joints, ["waist", "root"], LIFT)
    target = add3(CONTACT, [-1.06, -.3, -1.72])
    strike = sub3(target, kit.world_point(joints, BOOT[:-1], HIT, HEEL))
    end = add3(strike, hip)
    for f in range(LIFT+1, CUTS[3][2]+1):
        t = f-LIFT
        if f <= HIT:
            u = t/(HIT-LIFT)
            center = lerp3(origin, end, u)
            center[0] += 1.5*sin(pi*u)
            center[1] += 37*u*(1-u)
        elif f <= RELEASE:
            u = span(f, HIT, RELEASE)
            center = add3(end, drive(f))
            center[1] -= 0.6 * u
        else:
            u = span(f, RELEASE, CUTS[3][2])
            center = add3(add3(end, drive(RELEASE)), [-3.5*u, -16.0*u*u, -8.0*u])
        root["r"][f] = euler([-19*(1-ramp(t, 0, 7)), -65+65*ramp(t, 0, 13), 0])
        root["t"][f] = sub3(center, kit.apply3(hip, root["r"][f]))
        for side in "LR":
            for bone in ("leg1", "leg2", "leg3"):
                rotation = joints[bone+side]["r"]
                rotation[f] = kit.blend_rotation(rotation[LIFT], rotation[f], ramp(t, 0, 3))
    # Reactive ocean-gale hair & cape physics!
    bind = {n["name"]: list(n["r"]) for n in nodes}
    for f in range(FRAMES):
        leap_g = 34.0 * pulse(f, LIFT + 6, 6, 16)
        kick_g = 52.0 * pulse(f, HIT + 2, 4, 18)
        billow = min(68.0, 10.0 + 12.0 * beat(f) + leap_g + kick_g)
        fl = (7.0 + 0.16 * billow) * sin(f * 0.80)
        hdeg = max(0.0, min(46.0, 0.54 * billow + 0.54 * fl))
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(euler([0.0, 0.0, hdeg]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = author.mul3(euler([0.0, 0.0, sign * 0.34 * hdeg]), bind[side])
        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(euler([0.0, 6.0 * sin(f * 0.45), min(68.0, billow + fl)]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(euler([0.0, 5.0 * sin(f * 0.52 + 1.2), min(46.0, 0.42 * billow + 1.3 * fl)]), bind["mant2"])
    return joints


def camera(f):
    pos = ball(f)
    if f < 32:
        # Cut 00: Continuous moving orbit right from kf 0!
        u = span(f, 0, 31)
        je, jl = kit.shake_dual(f, 17, 1.2, 0.9, decay=2.0, length=6)
        eye = add3([-16+28*u, 5+7*u, 22-5*u], je)
        focus = add3(lerp3([0, 4, 4], pos, .58), jl)
        return eye, focus
    if f < 48:
        # Cut 01: Decisive 70° cut to ocean/sky stage & pop!
        u = span(f, 32, 47)
        je, jl = kit.shake_dual(f, POP, 1.6, 1.2, decay=2.0, length=6)
        eye = add3([-21-20*u, 8+6*sin(pi*u), 42-16*u-12*ramp(f, 40, POP)], je)
        return eye, add3(lerp3([-7, 14-2*ramp(f, 39, POP), 0], pos, .43), jl)
    if f < 70:
        # Cut 02: Dynamic turntable deck & crouch takeoff!
        base, _ = deck(f)
        je, jl = kit.shake_dual(f, LIFT, 2.2, 1.6, decay=2.0, length=6)
        eye = add3(add3(base, [-44-6*span(f, 48, 69), 10+16*ramp(f, 49, 69), 34+52*ramp(f, 48, 66)]), je)
        focus = add3(lerp3(add3(base, [-12, 6, 0]), pos, .44), jl)
        return eye, focus
    if f < CUTS[4][1]:
        # Cut 03: BOLD REAL CUT (>70° jump!) right-side low-angle aerial climax with heavy dual impact shake!
        u = span(f, 70, HIT)
        push = span(f, HIT, RELEASE)
        follow = span(f, RELEASE, CUTS[3][2])
        je1, jl1 = kit.shake_dual(f, HIT, 3.6, 3.0, decay=2.4, length=9)
        je2, jl2 = kit.shake_dual(f, RELEASE, 4.2, 3.4, decay=2.2, length=10)
        je, jl = add3(je1, je2), add3(jl1, jl2)
        eye = add3([52-18*u-10*push-20*follow, 32+14*u+4*push-6*follow, 24+16*u-10*push+44*follow], je)
        target = add3([2-2*follow, 38+10*u-6*follow, 16+8*u+6*push+85*follow], jl)
        return eye, target
    # Cut 04: Merged dynamic left-side ocean barrel skim chase (>75° cut jump, zero CONT-SPLIT!)
    u = span(f, CUTS[4][1], FRAMES-1)
    je1, jl1 = kit.shake_dual(f, CUTS[4][1], 2.8, 2.2, decay=2.2, length=8)
    je2, jl2 = kit.shake_dual(f, SKIP, 3.2, 2.4, decay=2.2, length=9)
    je, jl = add3(je1, je2), add3(jl1, jl2)
    b0 = ball(CUTS[4][1])
    eye = add3([-54+28*u, 18-8*u+6*sin(pi*u), b0[2]+40+460*u], je)
    target = add3([pos[0]*0.3, max(4.0, pos[1]), pos[2]+16*u], jl)
    return eye, target


def roll(f):
    if f < 32:
        return kit.lerp(-4.0, 8.0, span(f, 0, 31))
    if f < 48:
        return kit.lerp(-10.0, 12.0, span(f, 32, 47))
    if f < 70:
        return kit.lerp(14.0, -16.0, span(f, 48, 69))
    if f < CUTS[4][1]:
        return kit.lerp(-22.0, 18.0, smooth(span(f, 70, RELEASE)))
    return kit.lerp(20.0, 8.0, span(f, CUTS[4][1], FRAMES-1))


def pack(folder, prefix, slot, files):
    code = ACT*100+slot
    path = DATA/folder/f"{prefix}{code}.pac"
    kit.write_pac(path, files)
    kit.add_pack_entries(path.parent/"pack.json", [dict(code=code, file=path.name)])


def clips(suffix, cuts=CUTS):
    return kit.clip_table([(n+suffix, a, b) for n, a, b in cuts], .5)


def motion():
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", data),
                                    ("02.ctb", kit.camera_clip_table(CUTS, .5))])

    def animate(folder, prefix, slot, suffix, joints):
        data = author.build_nsbca(prefix, FRAMES, list(joints.values()))
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    for size in range(3):
        animate("model/char/pcm", "pcm", size, "_at_s0", player(size))
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    joints["waist"]["s"] = []
    for f in range(FRAMES):
        bounce = .16*max(pulse(f, tick, 1, 3) for tick in (17, FLICK, POP, SKIP))
        joints["waist"]["t"][f] = ball(f)
        if f >= TRAP:
            spin = lerp3(SCOOP, JUGGLE, span(f, FLICK, POP)) if FLICK < f < POP else ball(f)
            joints["waist"]["r"][f] = euler([29*spin[2]-24*max(0, min(POP, f)-FLICK), 9*f,
                                             -28*spin[0]+22*max(0, f-POP)])
        if HIT-3 <= f <= RELEASE:
            contact_spin = -28*CONTACT[0]+22*(HIT-POP)
            rotation = joints["waist"]["r"][f]
            joints["waist"]["r"][f] = kit.blend_rotation(rotation, author.axis(2, contact_spin), ramp(f, HIT-4, HIT))
        if HIT - 1 <= f <= RELEASE:
            # Progressive deepening pancake squash during live hit-stop (up to ~3.2x!)
            u_sq = span(f, HIT - 1, RELEASE)
            env = smooth(span(u_sq, 0.0, 0.35)) * (0.86 + 0.14 * sin(u_sq * pi * 2.2))
            depth = kit.lerp(1.0, 0.44, env)
            radius = 1.0 / sqrt(max(0.25, depth))
            joints["waist"]["s"].append([radius, radius, depth])
        elif f > RELEASE:
            # Crisp 90-degree flip into sustained high-speed aerodynamic stretch!
            s_vec = kit.ball_impact_scale(f / 30.0, HIT / 30.0, squash=2.55, stretch=2.0,
                                          hold=(RELEASE - HIT) / 30.0, launch_dur=0.25, axis="z")
            sustain = smooth(span(f, RELEASE + 4, CUTS[4][1] + 4))
            sc = lerp3(s_vec, [0.76, 0.76, 1.82], sustain)
            joints["waist"]["s"].append([sc[0] + bounce, sc[1] - bounce, sc[2]])
        else:
            joints["waist"]["s"].append([1.0 + bounce, 1.0 - bounce, 1.0])
    rotations = joints["waist"]["r"]
    for f in reversed(range(TRAP)):
        dx, _, dz = sub3(ball(f+1), ball(f))
        heading = degrees(atan2(dx, dz))
        roll_back = author.mul3(author.axis(1, -heading), author.axis(0, -degrees(hypot(dx, dz)/2)))
        rotations[f] = author.mul3(rotations[f+1], author.mul3(roll_back, author.axis(1, heading)))
    animate("model/pac/bal_pac", "bal", 1, "_bl", joints)


def lettering():
    banners = DATA/"pic3d/script/mbv_c"
    plates = DATA/"pic2d/cmd/mbd_c"
    banner = banners/f"mbv_c{SLOT}.png"
    plate = plates/f"mbd_c{SLOT:08d}.png"
    title_parts = [(172, 38, 57), (293, 99, 114), (172, 4, 18), (293, 83, 96), (383, 112, 125),
                   (383, 126, 140), (385, 83, 114), (379, 74, 88), (250, 98, 109)]
    plate_parts = [(157, 9, 18), (280, 53, 59), (389, 9, 15), (293, 46, 51), (383, 55, 61),
                   (383, 62, 68), (385, 45, 51), (418, 54, 60), (156, 39, 51)]
    letters = [kit.cut_glyph(banners/f"mbv_c{i}.png", kit.BANNER_INK, a, b) for i, a, b in title_parts]
    menu = [kit.cut_glyph(plates/f"mbd_c{i:08d}.png", kit.PLATE_INK, a, b) for i, a, b in plate_parts]
    kit.banner_png(banner, banners/"mbv_c157.png", letters, [1, 1, 1, 1, 2, 2, 1, 1])
    banner.with_suffix(".json").write_bytes((banners/"mbv_c157.json").read_bytes())
    kit.add_pack_entries(banners/"pack.json", [dict(name=f"mbv_c{SLOT}.pac_", file=banner.name)])
    patriot = plates/"mbd_c00000157.png"
    long_shot = kit.cut_glyph(patriot, {4}, 0, 112)
    kit.plate_png(plate, patriot, menu, [1]*8, start=8, mark=long_shot)
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        previous = next(line for line in reversed(text.splitlines()) if "mbd_c0" in line)
        path.write_text(text.replace(previous, previous+f"\n    '{plate.name}',"))


SEA_IN = CUTS[1][1]
BREAKER_IN = 48
SURF_IN = SEA_IN-16
WATER = {
    # Animation frame, Tsunami Boost wave index, speed, seconds and gain.
    "swell": (SURF_IN, 0, 1.00, .88, .89),
    "wash": (POP-5, 2, 1.02, 1.80, .48),
    "break": (BREAKER_IN, 1, 1.10, .87, .64),
    "spray": (LIFT-6, 3, 1.00, .62, .89),
    "curl": (LIFT+2, 4, 1.56, .81, .73),
    "burst": (HIT, 5, 1.12, .62, .46),
    "launch": (RELEASE+2, 6, .94, .59, .51),
    "tube": (SKIP-5, 7, .86, 1.18, .82),
}
SOUND_NAMES = ["music", "flick", "tap", "strike", "surf", "leap", "launch", "skim"]
CUES = [
    (0, "music"),
    (10, "tap"),
    (17, "flick"),
    (SURF_IN, "surf"),
    (FLICK, "flick"),
    (POP, "tap"),
    (56, "tap"),
    (LIFT - 2, "leap"),
    (83, "flick"),
    (HIT, "strike"),
    (RELEASE, "launch"),
    (SKIP, "skim"),
    (138, "skim"),
]
PHRASE_START = 19.28
PHRASE_SECONDS = (FRAMES-1)/30


def surf_frame(frame):
    # The cutscene advances by one extra animation key at each cut after the sea appears.
    return frame-SURF_IN-sum(start <= frame for _, start, _ in CUTS[2:])


def surf_layers(archive, entries):
    for name, (frame, sample, speed, duration, gain) in WATER.items():
        pcm = ie3_wave(archive, entries, "0450", sample, speed, duration)
        scale = gain/max(map(abs, pcm))
        yield name, surf_frame(frame), [v*scale for v in pcm]


def surf_mix(archive, entries, rate):
    # Playing each layer separately steals the music voice during the curl.
    mix = [0.0]*round(surf_frame(FRAMES)*rate/30)
    for _, start, layer in surf_layers(archive, entries):
        offset = round(start*rate/30)
        for i, value in enumerate(layer[:len(mix)-offset], offset):
            mix[i] += value
    return [tanh(1.35*v)*min(1, (len(mix)-1-i)/(.12*rate)) for i, v in enumerate(mix)]


def sound(source):
    rate = 22050
    folder = DATA/"sound"
    index = {key: (pos, size, flags) for key, pos, size, flags in
             struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
    entries = {key: entry[:2] for key, entry in index.items()}
    if source:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", source, "-ac", "1", "-ar", str(rate),
                                       "-f", "s16le", "-"])
        recording = array("h", raw)
    effects = {"flick": ("2330", 5, 1.18, .22, 84),
               "strike": ("4050", 1, 1.04, .38, 92),
               "tap": ("2680", 5, 1.35, .17, 84),
               "leap": ("0450", 3, 1.14, .32, 86),
               "launch": ("4050", 1, 0.94, .44, 96),
               "skim": ("0450", 6, 1.06, .38, 86)}
    cues = []
    with (folder/"sound.pkb").open("rb") as archive:
        for i, name in enumerate(SOUND_NAMES):
            if name == "music":
                if not source:
                    _, data, _ = _extract_raw_wave(archive, index, BANK, i)
                    cues.append((name, data, rate, 113))
                    continue
                start = round(PHRASE_START*rate)
                length = round(rate*PHRASE_SECONDS)
                if start+length > len(recording):
                    raise ValueError("Expected the 30 second preview of track 1577869095")
                tail = round(rate*.25)
                pcm = [v*min(1, i/100, (length-1-i)/tail) for i, v in enumerate(recording[start:start+length])]
                velocity = 113
            elif name == "surf":
                pcm = surf_mix(archive, entries, rate)
                velocity = 91
            else:
                bank, sample, speed, duration, velocity = effects[name]
                pcm = ie3_wave(archive, entries, bank, sample, speed, duration)
            gain = 30200/max(map(abs, pcm))
            cues.append((name, kit.dse_encode_adpcm([round(v*gain) for v in pcm]), rate, velocity))
    install_bank(folder, BANK, cues, tune_to_rate=True, long_notes=True)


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
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -600.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 166", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L4", "nameplate_show 1",
        "setup_end &", f'set &L3, sub(op_4005("{CUTS[-1][0]}_cm"), 7)', "fade_in 1 &")
    events = {17: ["move_sprite 0, 128, 166, 16 &"],
              HIT: ["set_effect_mode 0, 4 &", 'play_effect_clip 0, "00", 1 &']}
    # Compensate for the cut boundaries measured in the 60 Hz recording.
    offsets = {"tap": 1, "surf": -1}
    for f, name in CUES:
        idx = SOUND_NAMES.index(name) + 1
        events.setdefault(f+offsets.get(name, 0), []).append(f"play_se 2, {idx} &")
    for n, start, end in CUTS:
        add("timeline 0 {", "    at_frame 0 {")
        if int(n) < 4:
            add(f'        play_player_clip L1, 0, "{n}_at_s0" &')
        add(f'        play_ball_clip 0, "{n}_bl" &')
        if n == "01":
            add("        op_3071 0.0, 2000.0, 0.0, 0.0 &", "        op_3081 0, 0 &", "        op_3083 L1, 0, 0 &")
        if n == "04":
            add("        op_3077 3 &", "        set_player_pos L1, 0, 0.0, -500.0, 0.0 &",
                "        set_effect_mode 0, 4 &",
                "        move_sprite 0, -104, 166, 16 &")
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
        add(f'        op_3048 "{n}_cm" &', "    }")
        for f, commands in sorted(events.items()):
            if start <= f <= end:
                add(f"    at_frame {2*(f-start)} {{", *("        "+cmd for cmd in commands), "    }")
        if n == CUTS[-1][0]:
            add("    at_frame L3 {", "        fade_out 1", "    }")
        add("}")
    add("free_player L1, 0", "free_ball 0", "free_effect 0", *(f"free_effect {s}" for s in EFFECTS),
        "free_sprite 0", "nameplate_destroy", "op_304c")
    return "\n".join(lines)+"\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audio")
    args = parser.parse_args()
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    sound(args.audio)
    motion()
    art.build(sys.modules[__name__])
    lettering()
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    commands[SLOT] = dict(commands[475], id=SLOT, name=NAME, actCode=ACT, element=1, tpCost=40, power=60,
                          description="[風/かぜ]　ＴＰ４０　[１人/ひとり]　ロング\nシュート[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
