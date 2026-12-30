#!/usr/bin/env python3
"""Build ゲヘンナ・ザ・ハンド, a solo Fire catch."""

from math import cos, pi, sin

import hissatsu_kit as kit
import wall_sfx
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import (DATA, add3, basis, cross, ease_in, ease_out, lerp,
                          lerp3, pulse, scale3, shake, shake_dual, smooth, span, sub3, transpose, unit)
from nitro import author
from nitro.author import euler, mul3

SLOT, ACT, BANK = 493, 109720, "3D_9720"
NAME = "ゲヘンナ・ザ・ハンド"
OPEN, GRIP, IGNITE, SWING = 44, 81, 143, 141
WINDUP = 125
HIT, SURGE, LAND, SPLIT, REVEAL = 151, 177, 197, 207, 212
FAIL, BREAK, REBOUND, END = 232, 238, 249, 272
FRAMES = END + 1
CUTS = [("00", 8, 33), ("01", 34, 66), ("02", 75, 110), ("03", 123, 136),
        ("04", 137, HIT-1), ("05", HIT, SURGE-1), ("06", SURGE, SPLIT-1),
        ("07", SPLIT, FAIL-1), ("08", FAIL, BREAK+6), ("09", BREAK+7, END)]
EFFECTS = {1: (1, 2, 3, 4, 5), 2: range(1, 6), 3: (4, 5, 6, 7, 8, 9),
           4: (6, 7, 8, 9), 5: (7,)}
TITLE_Y = 161
FLOOR = [0, 0, 32]
BURIED, CONTACT = -.32, 16
FRACTURE = HIT+5
PALM_SCALE = 1.75
PALM_HEIGHT = 57 + 11*PALM_SCALE
BALL = "model/obj/ball_nsbmd/ball00000001.nsbmd"
GOAL = [0, 0, -500]


def ramp(f, start, end):
    return smooth(span(f, start, end))


def time(f):
    return f if f < FAIL else SPLIT + f - FAIL


def pack(folder, prefix, slot, files):
    path = DATA / folder
    code = ACT * 100 + slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(path / name, files)
    kit.add_pack_entries(path / "pack.json", [{"code": code, "file": name}])


def arm(joints, f, side, torso, upper, lower, twist):
    sign = 1 if side == "L" else -1
    def frame(direction):
        x = scale3(unit(direction), sign)
        z = unit(cross(x, [0, 1, -.14]))
        return basis(x, cross(z, x), z)

    shoulder, elbow = frame(upper), frame(lower)
    joints["arm1"+side]["r"][f] = mul3(shoulder, transpose(torso))
    joints["arm2"+side]["r"][f] = mul3(euler([twist, 0, 0]), mul3(elbow, transpose(shoulder)))


def keeper(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    waist = joints["waist"]
    scale = waist["t"][0][1] / 12.476
    ankle = waist["t"][0][1] + sum(joints[n+"L"]["t"][0][1] for n in ("leg1", "leg2", "leg3"))
    keys = [
        # Hips, torso, gaze, right arm and left arm in world space.
        (20, [0, 9.7, 0], [8, -2, 0], [7, 2, 0], [0, 0, 0], [-4, -9, 4], [-6, 6, 7], [5, -8, 5], [4, 6, 8]),
        (25, [-.4, 9, -.3], [8, -8, -2], [5, -8, -2], [1, 0, -2], [-5, -9, 3], [-6, 6, 7], [5, -8, 5], [4, 6, 8]),
        (31, [-1.1, 8, -.5], [11, -22, -5], [8, -16, -4], [5, -2, -4], [-6, -8, -3], [-6, 7, 6], [6, -4, 8], [1, 4, 8]),
        (34, [-1, 7.4, 0], [13, -18, -6], [9, -14, -6], [4, -1, -6], [-7, -7, -3], [-5, 8, 7], [6, -4, 8], [1, 3, 8]),
        (37, [.2, 8.4, 1], [9, 9, 3], [6, -8, 6], [-14, -8, 4], [-6, 3, 6], [1, 8, 5], [6, -3, -6], [7, -4, 0]),
        (41, [.4, 11.7, 1.4], [-15, -6, 9], [-16, -8, 7], [-40, -9, 5], [-1, 10, 2], [2, 10, 1], [7, -2, -4], [7, -4, 1]),
        (53, [.1, 10, 1.1], [-4, -8, 6], [-6, -8, 5], [-22, -8, 4], [-1, 10, 2], [2, 10, 1], [8, -4, -5], [6, -6, 1]),
        (75, [-.3, 10.2, .9], [-6, -10, 5], [-5, -10, 4], [-14, -6, 4], [-1, 10, 2], [2, 10, 1], [7, -3, -4], [5, -6, 2]),
        (81, [-.9, 8.4, .4], [4, 10, 2], [0, 9, 4], [-11, 4, -7], [-4, 7, 5], [3, 8, 1], [7, -5, 4], [0, -4, 8]),
        (86, [-.6, 7.6, .6], [10, 16, 4], [5, 14, 5], [-16, -2, -6], [-5, 5, 6], [2, 7, 3], [6, -5, 6], [-3, -3, 8]),
        (91, [-.2, 8.8, .8], [2, 4, 2], [-4, 4, 3], [-22, -6, -4], [-3, 9, 4], [3, 9, 2], [6, -4, 4], [-1, -2, 8]),
        (123, [-1.2, 7.2, -.3], [19, -12, -9], [13, -10, -7], [3, 1, -6], [-7, 2, -6], [-1, 8, 3], [4, -1, 9], [-4, 5, 8]),
        (128, [-1.5, 7.8, -.6], [4, -18, -6], [-9, -20, -7], [-9, 0, -5], [-6, 6, -6], [2, 9, 3], [4, 1, 8], [-2, 2, 9]),
        (137, [-1.2, 9.2, -.5], [-9, -25, 5], [-23, -23, 5], [-8, 0, 3], [-3, 8, -7], [2, 9, -4], [4, 4, 9], [-1, 3, 8]),
        (SWING+1, [-.5, 9.1, .2], [-6, -9, 8], [-20, -24, 8], [1, 1, 2], [-4, 8, -7], [0, 6, -9], [5, 1, 8], [-4, 2, 7]),
        (146, [.6, 8.8, 1.3], [12, 15, 10], [5, 2, 12], [6, 0, 4], [-4, 9, 4], [-2, 9, -4], [7, -5, 1], [3, -5, 8]),
        (149, [1.1, 8.3, 2], [19, 20, 6], [19, 14, 9], [14, -3, 4], [-2, 3, 9], [-1, 6, 8], [7, -3, -6], [8, -4, 1]),
        (HIT, [1.4, 7.1, 2.5], [27, 16, 3], [28, 16, 5], [18, -2, 4], [1, -4, 9], [1, -3, 9], [7, 1, -5], [8, -2, -4]),
        (HIT+2, [1.6, 6, 2.8], [37, 11, -2], [34, 15, 3], [26, -1, 1], [1, -7, 8], [2, -8, 8], [7, 5, -6], [8, 2, -4]),
        (HIT+10, [1, 7.2, 2.3], [31, 14, 5], [28, 13, 3], [27, 0, 0], [0, -6, 9], [0, -8, 8], [7, 2, -6], [6, 1, -5]),
        (HIT+20, [1, 8.2, 2.3], [20, 7, 2], [19, 9, 1], [20, 0, 0], [-1, -4, 8], [1, -5, 9], [6, 1, -7], [6, 3, -6]),
        (SURGE, [1, 6.9, 2.1], [33, 15, 5], [29, 14, 3], [30, 1, 1], [0, -7, 9], [1, -8, 7], [7, 3, -5], [6, 0, -6]),
        (LAND-8, [1, 8.2, 2.4], [19, 5, 5], [18, 9, 4], [14, 4, 2], [1, -2, 8], [0, -6, 8], [6, 0, -7], [7, 1, -5]),
        (LAND, [1.3, 5.8, 2.6], [40, 21, -7], [33, 16, -7], [42, -7, -4], [2, -9, 6], [1, -9, 4], [4, 6, -6], [6, 5, -5]),
        (LAND+5, [1.1, 7.4, 2], [29, 17, -6], [28, 13, -4], [28, -5, -4], [2, -8, 6], [0, -9, 7], [6, 3, -5], [8, 2, -3]),
        (SPLIT, [.9, 7.6, 1.9], [25, 14, -5], [23, 10, -3], [18, -4, -2], [1, -8, 7], [1, -9, 7], [6, 2, -6], [8, 1, -4]),
        (REVEAL+3, [.3, 9.2, 1.2], [10, 4, 1], [8, 2, 1], [8, 0, 0], [-3, -4, 7], [-1, 3, 8], [5, -6, -1], [6, -4, 4]),
        (REVEAL+11, [-.2, 10.4, .8], [-4, -10, 3], [-6, -12, 3], [-6, 4, 2], [-5, 4, 6], [-2, 8, 5], [6, -4, 3], [4, 2, 7]),
        (FAIL-1, [0, 9.8, 1.0], [2, -16, 2], [0, -14, 2], [-10, 8, 1], [-6, 2, 5], [-4, 9, 4], [5, -6, 4], [3, 4, 7]),
    ]
    poses = [kit.pose_track(list(zip([k[0] for k in keys], values)), FAIL) for values in list(zip(*keys))[1:]]
    for f in range(FRAMES):
        t = time(f)
        if f >= FAIL:
            base_idx = SPLIT
            hips, pelvis, chest, gaze, upper, lower, left, fore = [list(track[base_idx]) for track in poses]
            brace = ease_out(span(f, FAIL, BREAK), 1.6)
            brk = ease_out(span(f, BREAK, REBOUND), 1.5)
            hips = add3(hips, [0.4*sin(f*2.4)*brace, -1.2*brace + 1.8*brk, -0.8*brk])
            pelvis = add3(pelvis, [10*brace - 24*brk, 6*sin(f*2.1)*brace, -5*brk])
            chest = add3(chest, [12*brace - 28*brk, -8*brk, 4*cos(f*2.3)*brace])
            gaze = add3(gaze, [-8*brace - 14*brk, 0, 0])
            upper = add3(upper, [-2*brk, 5*brk, -2*brk])
            lower = add3(lower, [-1*brk, 6*brk, -1*brk])
            left = add3(left, [-2*brk, 4*brk, 2*brk])
            fore = add3(fore, [-1*brk, 5*brk, 2*brk])
        else:
            hips, pelvis, chest, gaze, upper, lower, left, fore = [track[t] for track in poses]
        flying = span(f, REBOUND, END)
        thrown = ease_out(span(f, REBOUND, REBOUND+9), 1.8)
        arc = sin(pi*flying)
        recoil = pulse(t, LAND, 2, 5) + pulse(t, HIT, 1, 4) - .64*pulse(t, HIT+12, 3, 5) - .8*pulse(t, HIT+21, 3, 5)
        recoil -= .8*pulse(t, SURGE, 2, 5) + 1.1*pulse(t, LAND-8, 3, 5)
        if f >= FAIL:
            recoil = -1.2*pulse(f, BREAK, 2, 5)
        tremor = sin(t*2.2)*(ramp(t, 79, 83)*(1-ramp(t, 88, 92)) + 1.7*ramp(t, HIT+5, HIT+10)*(1-ramp(t, LAND, LAND+5)))
        if f >= FAIL:
            tremor = 2.4*sin(f*2.8)*(1-thrown)
        joints["root"]["t"][f] = [-13*ease_out(flying, 1.7), 15*arc, -23*ease_out(flying, 1.6)]
        waist["t"][f] = scale3(hips, scale)
        w = euler(lerp3(pelvis, [-46-68*flying, -87*flying, -19-130*flying], thrown))
        c = euler(lerp3(add3(chest, [recoil*10, tremor, tremor*2]), [-22-14*arc, -24+16*sin(9*flying), 5+10*cos(9*flying)], thrown))
        torso = mul3(c, w)
        waist["r"][f], joints["chest"]["r"][f] = w, c
        head = mul3(euler(gaze), transpose(torso))
        joints["head"]["r"][f] = kit.blend_rotation(head, euler([-18-10*arc, 20*cos(6*flying), 12]), thrown)
        arm(joints, f, "R", torso, upper, add3(lower, [tremor*.66, 0, 0]), -30+110*ramp(t, 32, 41))
        arm(joints, f, "L", torso, left, fore, -38+13*ramp(t, 28, 37))
        for side, sign in (("L", 1), ("R", -1)):
            plant = ramp(t, 24, 35) if sign == 1 else 0
            step = pulse(t, 30, 6, 5) if sign == 1 else 0
            foot = [sign*(3.6+plant)*scale, ankle-.22*scale+step*1.35, (-1.6+6*plant)*scale]
            kit.place_foot(joints, side, f, foot,
                           foot_frame=euler([12*step, sign*15, 0]))
            if thrown:
                for joint, rot in (("leg1", [-44+34*sign*cos(11*flying), 0, sign*31]),
                                   ("leg2", [52+sign*30*arc, 0, 0]), ("leg3", [27, 0, 0]),
                                   ("arm1", [-46+22*sin(11*flying+sign), 42*sign, (33+18*cos(10*flying))*sign]),
                                   ("arm2", [0, (-18-24*sin(11*flying))*sign, 0])):
                    track = joints[joint+side]["r"]
                    track[f] = kit.blend_rotation(track[f], euler(rot), thrown)
        for n in ("hailL", "hairR", "hair_buck", "mant1", "mant2"):
            if n in joints:
                wind = 28*pulse(t, 44, 10, 17) + 42*pulse(t, SWING, 13, 10) + 56*pulse(t, 159, 6, 20)
                joints[n]["r"][f] = euler([wind+43*arc, 0, 3*sin(.6*t)])
    return joints


def drive(f):
    bite = ease_out(span(f, HIT, HIT+6), 2)+.33*pulse(f, HIT+1, 1, 3)
    resist = .085*pulse(f, HIT+12, 4, 3) + .13*pulse(f, HIT+21, 5, 3)
    resist += .11*pulse(f, SURGE, 4, 3) + .18*pulse(f, LAND-8, 5, 3)
    plunge = ease_in(span(f, LAND-6, LAND), 1.8)
    return .32*bite + .1*ramp(f, HIT+6, LAND-6) - resist + .58*plunge


# Center, wrist pitch, yaw, roll and scale. The shoulder leads the wrist through the turn.
SWEEP = kit.pose_track([
    (133, [0, 84, -26, 0, 90, 0, 1.75]),
    (137, [2, 86, -31, -8, 99, -4, 1.76]),
    (SWING, [5, 83, -38, -21, 111, -9, 1.79]),
    (144, [2, 87, -30, -17, 104, -12, 1.8]),
    (146, [-4, 87, -14, -1, 93, -8, 1.79]),
    (148, [-8, 78, 11, 28, 81, 2, 1.72]),
    (149, [-7, 68, 23, 49, 78, 6, 1.65]),
    (150, [-4, 52, 31, 73, 83, 4, 1.5]),
    (HIT, [0, 32.65, 33, 90, 90, 0, 1.28]),
    (HIT+1, [0, 0, 0, 97, 94, -3, 1.28]),
    (HIT+3, [0, 0, 0, 87, 89, 2, 1.28]),
    (FRACTURE, [0, 0, 0, 90, 90, 0, 1.28]),
], FRAMES)


def hand(f):
    rise = ease_out(span(f, 38, OPEN), 1.7)
    grip = ramp(f, GRIP-3, GRIP)
    load = ramp(f, 106, 114)
    lift = ease_out(span(f, WINDUP, 133), 2)
    jitter = grip*(1-load)*(1.1+.74*sin(f*.53))
    flare = pulse(f, OPEN, 3, 6)
    clench = pulse(f, GRIP, 2, 4)
    center = lerp3([-3, 22, 4], [-3, PALM_HEIGHT, 4], rise)
    center = add3(center, [sin(f*2.1)*jitter, 7*flare-11*clench+3*pulse(f, GRIP-4, 6, 3)-4*grip-21*load+cos(f*2.7)*jitter, -10*load])
    center = lerp3(center, SWEEP[133][:3], lift)
    turn = ramp(f, WINDUP, 133)
    rot = euler([0, 90*turn, 0])
    size = PALM_SCALE*rise + .15*flare + .18*clench - .24*load + .24*lift
    if f >= 133:
        x, y, z, pitch, yaw, bank, size = SWEEP[f]
        rot = mul3(kit.yaw(yaw), euler([pitch, 0, bank]))
        center = [x, y, z] if f < HIT else add3(ball(f), [0, 16.65, -1])
    rot = mul3(euler([-110*turn, 0, 0]), rot)
    return center, rot, size


def ball(f):
    t = time(f)
    if t < HIT:
        d = HIT-t
        return [0, CONTACT+.032*d, 34+min(260, 7.6*d)]
    if f >= FAIL:
        d = max(0, f-BREAK)
        height = BURIED + (2-BURIED)*ramp(d, 0, 4) + .68*min(18, d) + 3.2*sin(pi*span(d, 0, 16))
        return [4*ramp(f, REBOUND, REBOUND+8), height, 32-6.8*d]
    struggle = ramp(t, HIT+6, HIT+9)*(1-ramp(t, LAND-6, LAND))
    height = lerp(CONTACT, BURIED, drive(t)) + .36*struggle*sin(t*2.65)
    return [0, height, 32+2*(1-ramp(t, HIT, LAND))+.5*struggle*cos(t*2.2)]


def ball_scale(f):
    t = time(f)
    if t < HIT:
        u = ramp(t, 123, HIT-1)
        return [lerp(1.0, 0.92, u), lerp(1.0, 0.92, u), lerp(1.0, 1.18, u)]
    if f >= FAIL:
        burst = pulse(f, BREAK+2, 2, 7)
        flight = ramp(f, BREAK, BREAK+4)*(1-ramp(f, END-6, END))
        s_z = 1.0 + 0.28*max(burst, 0.78*flight)
        s_xy = 1.0 - 0.15*max(burst, 0.78*flight)
        return [s_xy, s_xy, s_z]
    hit_sq = pulse(t, HIT+2, 2, 5)
    clash_sq = ramp(t, HIT, HIT+3)*(1-ramp(t, LAND+1, LAND+6))
    w = max(hit_sq, 0.56*clash_sq)
    return [1.0+0.25*w, 1.0+0.25*w, 1.0-0.28*w]


def camera(f):
    if f < 34:
        u = ease_out(span(f, 8, 33), 1.6)
        return [-4-14*u, 15-4*u, 44-5*u], [-.7*u, 14.3-2.8*u, 1]
    if f < 75:
        u = .86*ease_out(span(f, 34, OPEN+1), 2) + .14*ramp(f, OPEN, 66)
        eye = [-6+4*u, lerp(18, 60, u), lerp(48, 238, u)]
        target = [-3, lerp(18, 69, u), 4]
        ed, ld = shake_dual(f, OPEN, 6.5, 4.5, 2.2, 8)
        return add3(eye, ed), add3(target, ld)
    if f < 123:
        u = smooth(span(f, 75, 110))
        eye = [lerp(82, 56, u), lerp(52, 64, u), lerp(196, 158, u)]
        target = [-2, lerp(68, 73, u), 4]
        ed, ld = shake_dual(f, GRIP, 6.8, 4.8, 2.2, 8)
        return add3(eye, ed), add3(target, ld)
    if f < 137:
        u = smooth(span(f, 123, 136))
        eye = [lerp(-42, -135, u), lerp(12, 16, u), lerp(62, 56, u)]
        target = [-1, lerp(13, 34, u), lerp(2, -2, u)]
        return eye, target
    if f < HIT:
        u = smooth(span(f, 137, HIT-1))
        eye = [lerp(96, 48, u), lerp(24, 18, u), lerp(88, 62, u)]
        target = [0, lerp(36, 22, u), lerp(8, 28, u)]
        return eye, target
    if f < SURGE:
        u = smooth(span(f, HIT, SURGE-1))
        eye = [lerp(-94, -74, u), lerp(10, 15, u), lerp(58, 92, u)]
        target = [0, lerp(22, 16, u), lerp(31, 32, u)]
        for beat, e_amp, l_amp in ((HIT, 8.0, 5.5), (HIT+12, 4.0, 3.0), (HIT+21, 5.0, 3.6)):
            ed, ld = shake_dual(f, beat, e_amp, l_amp, 2.2, 8)
            eye, target = add3(eye, ed), add3(target, ld)
        return eye, target
    if f < SPLIT:
        u = smooth(span(f, SURGE, SPLIT-1))
        eye = [lerp(76, 44, u), lerp(36, 14, u), lerp(88, 118, u)]
        target = [0, lerp(18, 9, u), 32]
        for beat, e_amp, l_amp in ((SURGE, 5.5, 4.0), (LAND-8, 4.5, 3.2), (LAND, 9.0, 6.8)):
            ed, ld = shake_dual(f, beat, e_amp, l_amp, 2.6, 10)
            eye, target = add3(eye, ed), add3(target, ld)
        return eye, target
    if f < FAIL:
        u = smooth(span(f, SPLIT, FAIL-1))
        eye = [lerp(-32, -16, u), lerp(12, 15.5, u), lerp(48, 36, u)]
        target = [lerp(0, -.5, u), lerp(11.5, 13.5, u), lerp(8, 3, u)]
        ed, ld = shake_dual(f, SPLIT, 3.5, 2.5, 2.0, 6)
        return add3(eye, ed), add3(target, ld)
    if f < BREAK+7:
        u = smooth(span(f, FAIL, BREAK+6))
        eye = [lerp(-42, -26, u), lerp(9, 13, u), lerp(82, 64, u)]
        target = [0, lerp(9, 13, u), lerp(32, 26, u)]
        ed, ld = shake_dual(f, BREAK, 8.2, 5.8, 2.8, 8)
        return add3(eye, ed), add3(target, ld)
    u = smooth(span(f, BREAK+7, END))
    eye = [lerp(52, 72, u), lerp(13, 20, u), lerp(24, -26, u)]
    target = [lerp(0, -5, u), lerp(13, 16, u), lerp(10, -32, u)]
    ed, ld = shake_dual(f, REBOUND, 7.6, 5.4, 2.8, 10)
    return add3(eye, ed), add3(target, ld)


def roll(f):
    if f < 34:
        return lerp(-6.0, 0.0, span(f, 8, 33))
    if f < 75:
        return lerp(2.0, 7.0, smooth(span(f, 34, 66)))
    if f < 123:
        return lerp(-14.0, -6.0, smooth(span(f, 75, 110)))
    if f < 137:
        return lerp(-16.0, -10.0, smooth(span(f, 123, 136)))
    if f < HIT:
        return lerp(10.0, 18.0, smooth(span(f, 137, HIT-1)))
    if f < SURGE:
        return lerp(-19.0, -9.0, smooth(span(f, HIT, SURGE-1)))
    if f < SPLIT:
        return lerp(16.0, -14.0, smooth(span(f, SURGE, SPLIT-1)))
    if f < FAIL:
        return lerp(-13.0, -4.0, smooth(span(f, SPLIT, FAIL-1)))
    if f < BREAK+7:
        return lerp(6.0, 18.0, smooth(span(f, FAIL, BREAK+6)))
    return lerp(-19.0, -4.0, smooth(span(f, BREAK+7, END)))


def clip_frames(slots=None):
    keys, ranges = [], []
    for n, a, b in CUTS:
        if slots is None or int(n) in slots:
            ranges.append((n, len(keys), len(keys)+b-a))
            keys.extend(range(a, b+1))
    return keys, ranges


def motion():
    keys, ranges = clip_frames()

    def clips(suffix):
        return kit.clip_table([(n+"_"+suffix, a, b) for n, a, b in ranges], .5)

    def animate(folder, prefix, slot, suffix, joints):
        tracks = [{channel:[track[f] for f in keys] for channel, track in joint.items()} for joint in joints.values()]
        data = author.build_nsbca(prefix, len(keys), tracks)
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    rig = "model/pac/cmr/cmr10010000.pac/00.nsbmd"
    cam = kit.camera_nsbca(kit.node_list(rig), ranges, lambda f: [add3(p, GOAL) for p in camera(keys[f])],
                            lambda f: roll(keys[f]))
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", cam),
                                    ("02.ctb", kit.camera_clip_table(ranges, .5))])
    for size in range(3):
        pose = keeper(size)
        chain = ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"]
        glove = [kit.world_point(pose, chain, f, [-1, 0, 0]) for f in range(FRAMES)]
        if size == 0:
            palms = glove
        else:
            for f in range(40):
                portrait = 1-ramp(f, 34, 40)
                if portrait:
                    offset = sub3(palms[f], glove[f])
                    pose["root"]["t"][f] = scale3(offset, portrait)
        pose["root"]["t"] = [add3(x, GOAL) for x in pose["root"]["t"]]
        animate("model/char/pcm", "pcm", size, "df_s0", pose)
    tracks = {n["name"]:dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES, s=[[1.0, 1.0, 1.0]]*FRAMES) for n in kit.node_list(BALL)}
    for f in range(FRAMES):
        tracks["waist"]["t"][f] = add3(ball(f), GOAL) if f < SPLIT or f >= FAIL else [0, -200, 0]
        spin = 42*min(time(f), HIT) + 6*max(0, time(f)-HIT) + 45*max(0, f-BREAK)
        tracks["waist"]["r"][f] = euler([spin, .17*spin, 0])
        tracks["waist"]["s"][f] = ball_scale(f)
    animate("model/pac/bal_pac", "bal", 1, "bl", tracks)
    return palms


def lettering():
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    banner = banners / f"mbv_c{SLOT}.png"
    plate = plates / f"mbd_c{SLOT:08d}.png"
    glyphs = [(401, (22, 44), (18, 28)), (234, (6, 27), (8, 18)), (401, (44, 63), (29, 35)),
              (140, (30, 49), (18, 26)), (401, (63, 158), (35, 78))]
    title = [kit.cut_glyph(banners/f"mbv_c{i}.png", kit.BANNER_INK, *a) for i, a, b in glyphs]
    menu = [kit.cut_glyph(plates/f"mbd_c{i:08d}.png", kit.PLATE_INK, *b) for i, a, b in glyphs]
    kit.banner_png(banner, banners/"mbv_c426.png", title, [2, 2, 2, 2], cell=192)
    kit.plate_png(plate, plates/"mbd_c00000426.png", menu, [1, 1, 1, 1], start=8)
    banner.with_suffix(".json").write_bytes((banners/"mbv_c481.json").read_bytes())
    kit.add_pack_entries(banners/"pack.json", [{"name":f"mbv_c{SLOT}.pac_", "file":banner.name}])
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        prev = f"    'mbd_c{SLOT-1:08d}.png',\n"
        assert prev in text
        path.write_text(text.replace(prev, prev + f"    '{plate.name}',\n"))


SOUNDS = [
    ("gather", .52, 90, .2, [("3450", 3, .83, 1, 0), ("3550", 3, .8, .7, .09)]),
    ("swing", .46, 91, .19, [("3550", 6, .84, 1, 0), ("2330", 6, 1.08, .84, .03)]),
    ("plant", .36, 107, .18, [("4050", 8, .78, 1, 0), ("2680", 3, .75, .8, .01)]),
    ("summon", .87, 111, .29, [("3690", 3, 1.08, 1, 0), ("3450", 5, .88, .75, .03)]),
    ("flare", .78, 88, .34, [("3550", 5, 1.12, 1, 0), ("3550", 3, 1.23, .71, .035)]),
    ("draw", .58, 96, .24, [("3450", 6, 1.16, 1, 0), ("2330", 1, .92, .71, .045)]),
    ("grip", .55, 125, .25, [("3550", 7, .79, 1, 0), ("3690", 4, .86, .91, .01), ("4050", 1, 1.18, .4, .06)]),
    ("grind", .76, 79, .34, [("3520", 4, .77, .82, 0), ("4270", 10, .68, .82, .05)]),
    ("vent", .56, 76, .21, [("3520", 14, 1.17, 1, 0), ("3450", 6, 1.38, .58, .02)]),
    ("ignite", .83, 112, .33, [("3450", 5, .94, 1, 0), ("4270", 9, 1.06, .93, .03)]),
    ("inferno", 1.34, 105, .43, [("4270", 10, .52, 1, 0), ("3450", 3, .74, .8, .09)]),
    ("fly", .72, 92, .21, [("3290", 0, .93, 1, 0), ("3550", 5, .98, .82, .02)]),
    ("whip", .51, 107, .17, [("3450", 6, 1.05, 1, 0), ("3550", 5, 1.22, .74, .04)]),
    ("eruption", 1.0, 117, .34, [("4270", 9, .91, 1, 0), ("3450", 5, .81, .75, .03)]),
    ("quake", 1.27, 118, .55, [("4270", 9, .74, 1, 0), ("4050", 2, .85, .79, .014), ("4270", 10, .55, .71, .064)]),
    ("steam", .91, 73, .53, [("3450", 6, .69, .71, 0), ("3450", 8, 1.2, .68, .01)]),
    ("ash", 1.49, 62, .95, [("3450", 8, .91, 1, 0)]),
    ("brace", .59, 103, .24, [("4050", 8, .76, 1, 0), ("3450", 3, .88, .75, .025)]),
    ("rip", .74, 116, .35, [("4270", 9, 1.3, .78, 0), ("2680", 5, 1.1, .73, .02)]),
    ("fail", .97, 124, .31, [("3520", 11, 1, 1, 0)]),
]
CUES = [(20, "gather"), (26, "draw"), (33, "swing"), (35, "plant"), (38, "summon"), (43, "rip"),
        (46, "flare"), (OPEN+4, "draw"), (GRIP-6, "swing"), (GRIP, "grip"), (84, "grind"), (86, "vent"), (88, "vent"),
        (90, "draw"), (123, "brace"), (129, "flare"), (SWING, "whip"), (IGNITE, "ignite"),
        (HIT, "eruption"), (HIT+2, "inferno"), (HIT+12, "flare"), (HIT+21, "inferno"),
        (SURGE, "ignite"), (SURGE+4, "inferno"), (LAND-8, "flare"),
        (LAND, "quake"), (LAND+3, "inferno"), (LAND+6, "eruption"), (LAND+8, "steam"),
        (SPLIT+4, "ash"), (REVEAL+4, "ash"), (FAIL+2, "vent"), (BREAK, "rip"), (BREAK+3, "fly"),
        (REBOUND, "fail")]


def check_cues():
    knockback = {("3520", 11), ("3450", 9), ("3550", 9)}
    layers = {name: samples for name, *_, samples in SOUNDS}
    hits = [(f, name) for f, name in CUES for bank, sample, *_ in layers[name]
            if (bank, sample) in knockback]
    if hits != [(REBOUND, "fail")] or REBOUND < FAIL:
        raise ValueError("Keeper knockback must play once on the failed catch at keeper contact")
    for frame, name in CUES:
        if not any(a <= frame <= b for _, a, b in CUTS):
            raise ValueError(f"{name} falls outside the active clips at frame {frame}")


def script():
    check_cues()
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    " + c for c in commands)

    add("set &L1, op_401b()", "set &L4, op_400c()", "set &L2, op_400d()", "fade_out 1",
        f"op_304a {ACT}", "op_3047", f'load_se_bank 2, "{BANK}"', "if eq(op_4003(L1), 2) {",
        "    op_3074 5", "}", "create_player L1, 0, 1", "load_player_motion L1, 0",
        "set_player_pos L1, 0, 0.0, 0.0, 0.0", "load_ball 0, 1", "load_ball_motion 0",
        "set_ball_pos 0, 0.0, 0.0, 0.0", "load_effect 0, 0, 4", "set_effect_mode 0, 0",
        "set_effect_pos 0, 128.0, 96.0, -150.0", "set_effect_scale 0, 8.0")
    for slot in EFFECTS:
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -400.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', f"set_sprite_pos 0, 128, {TITLE_Y}", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L4", "nameplate_show 1",
        "setup_end &", "fade_in 1 &")
    sounds = {s[0]:i for i, s in enumerate(SOUNDS, 1)}
    for n, start, end in CUTS:
        cut = int(n)
        if cut == 7:
            add("if ne(L2, 0) {", '    set &L3, sub(op_4005("07_cm"), 10)')
        if cut == 8:
            add("}", "else 1 {", '    set &L3, sub(op_4005("09_cm"), 10)')
        add("timeline 0 {", "    at_frame 0 {", f'        play_player_clip L1, 0, "{n}_df_s0" &',
            f'        play_ball_clip 0, "{n}_bl" &', f"        op_3081 0, {int(cut in (4, 5, 6, 8, 9))} &",
            f"        set_effect_mode 0, {4 if cut in (1, 3, 4, 5, 6, 8, 9) else 0} &")
        if cut in (1, 3, 4, 5, 6, 8, 9):
            add('        play_effect_clip 0, "00", 1 &')
        for slot, active in EFFECTS.items():
            if cut in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
            else:
                add(f"        set_effect_pos {slot}, 0.0, -400.0, 0.0 &")
        add(f'        op_3048 "{n}_cm" &', "    }")
        events = [(2*(f-start)+(3 if cut else 0), f"play_se 2, {sounds[name]} &")
                  for f, name in CUES if start <= f <= end]
        if cut == 1:
            events.append((8, "op_3077 2 &"))
        if start <= LAND <= end:
            events.append((2*(LAND-start)+3, f"move_sprite 0, -104, {TITLE_Y}, 9"))
        for tick, command in sorted(events):
            add(f"    at_frame {tick} {{", "        "+command, "    }")
        if cut in (7, 9):
            add("    at_frame L3 {", "        fade_out 1", "    }")
        add("}")
    add("}", "free_player L1, 0", "free_ball 0", "free_effect 0", *(f"free_effect {i}" for i in EFFECTS),
        "free_sprite 0", "nameplate_destroy", "op_304c")
    return "\n".join(lines) + "\n}\n"


def install():
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} is occupied")
    commands[SLOT] = dict(commands[426], id=SLOT, name=NAME, actCode=ACT)
    game.save_commands(commands)
    lettering()
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    rates = {name: 22050 if name in ("grip", "eruption", "brace", "fail") else 14700 for name, *_ in SOUNDS}
    peaks = {"gather": 12500, "swing": 13500, "plant": 16000, "summon": 19200, "flare": 10600,
             "draw": 11900, "grip": 20700, "grind": 10500, "vent": 12400, "ignite": 21100,
             "inferno": 15400, "fly": 12500, "whip": 16900, "eruption": 20300, "quake": 16900,
             "steam": 16700, "ash": 11700, "brace": 15700, "rip": 15500, "fail": 22300}
    wall_sfx.install_bank(BANK, SOUNDS, rates=rates, peaks=peaks, reverb=False)


if __name__ == "__main__":
    import gehenna_art
    install()
    gehenna_art.build(motion())
