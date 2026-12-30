"""ゼアルビヨンド. Generate the Fire shot, then build the custom-moves ROM."""

import json
import sys
from functools import cache
from math import cos, pi, sin

import hissatsu_kit as kit
import wall_sfx
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import (DATA, add3, blend_rotation, ease_out, lerp, lerp3,
                          pulse, scale3, shake, smooth, span, sub3, transpose, unit)
from nitro import author
from nitro.author import euler, mul3
import zeal_beyond_art as art

NAME = "ゼアルビヨンド"
SLOT, ACT, BANK = 492, 109730, "3D_9730"
CROSS, ASCEND, AWAKEN = 91, 101, 119
TUCK, EXTEND, HIT, RELEASE = 173, 176, 181, 188
TRACK, RUSH, END = RELEASE+12, RELEASE+26, RELEASE+44
CUTS = [("00", 26, 43), ("01", 44, 65), ("02", 72, 100), ("03", 101, 123),
        ("04", 144, 159), ("05", 164, TRACK-1), ("06", TRACK, RUSH-1), ("07", RUSH, END)]
FRAMES = END + 1
IMPACT = [-1.8, 62, 12]
SOLE = [0, -1.785, 1.15]
FLIGHT_SPEED = 20.0
EFFECTS = {1: range(6), 2: range(1, 6), 3: range(5, 8), 4: range(3, 6)}
HEAD = ["head", "chest", "waist", "root"]


def ramp(f, start, end):
    return smooth(span(f, start, end))


FIRST_TOUCH, STEP, PACE = 7, 19, .255
TOUCHES = range(FIRST_TOUCH, 65, STEP)
TOE_LENGTH = (4.47, 4.58, 3.73)


def stride(f):
    brake = span(f, 64, 82)
    return PACE * (min(f, 64) - 73 + 9 * brake * (2-brake))


@cache
def walk_cycle(size):
    path = f"model/char/pcm/pcm1011900{size}.pac/02.nsbca"
    poses = kit.api.motion_json(path)["anims"][0]["joints"]
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    return {n["name"]: p["r"] for n, p in zip(nodes, poses)}


def walking_pose(walk, name, f):
    # Heaven's Time, the weight transfer across cuts 02 and 03. Mirror each return step.
    time = (f - FIRST_TOUCH - 3) / STEP
    step = int(time // 1)

    def sample(index):
        mirror = index % 2
        part = name
        if mirror and name[-1] in "LR":
            part = name[:-1] + ("R" if name[-1] == "L" else "L")
        at = 18 + 12 * span(time-index, 0, 1)
        lo = int(at)
        keys = walk[part]
        rot = blend_rotation(keys[lo], keys[lo+1], at-lo)
        if mirror:
            rot = [-v if i in (1, 2, 3, 6) else v for i,v in enumerate(rot)]
        return rot

    u = time - step
    if u < .12:
        return blend_rotation(sample(step-1), sample(step), ramp(u, -.12, .12))
    if u > .88:
        return blend_rotation(sample(step), sample(step+1), ramp(u, .88, 1.12))
    return sample(step)


def footprint(touch, hip, sign, toe):
    if touch > TOUCHES[-1]:
        return [sign * (hip + .55), 1.78, -.8]
    width = hip + .55 if touch == TOUCHES[-1] else .5 * hip + .82
    return [sign * width, 1.78, stride(touch) + 6.98 - toe]


def walk_foot(f, hip, sign, toe):
    first = FIRST_TOUCH + (STEP if sign > 0 else 0)
    previous = first + 2*STEP * ((f - first - 3) // (2*STEP))
    previous = min(previous, 64 if sign > 0 else 83)
    start = footprint(previous, hip, sign, toe)
    end = footprint(previous+2*STEP, hip, sign, toe)
    finish = previous+2*STEP > TOUCHES[-1]
    if previous >= TOUCHES[-1]:
        return sub3(start, [0,0,stride(f)]), kit.yaw(sign*8)
    u = span(f, previous+STEP+3, 81 if finish else previous+2*STEP+3)
    swing = sin(pi*u)
    pos = lerp3(start, end, smooth(u))
    pos[0] += sign * .36 * swing
    pos[1] += (.72 if finish else 1.15)*swing
    pos[2] -= stride(f)
    heel = pulse(u, .26, .26, .42)
    pitch = 12*heel - 5*pulse(u, .82, .19, .18)
    yaw = sign * (4 - 11*pulse(u, .78, .53, .22))
    if finish or previous+2*STEP == TOUCHES[-1]:
        yaw = lerp(yaw, sign*8, smooth(u))
    return pos, euler([pitch, yaw, 0])


def dribble(f):
    beat = (f - FIRST_TOUCH) // STEP
    tap = FIRST_TOUCH + beat * STEP
    side = 1 if beat % 2 else -1
    last = tap == TOUCHES[-1]
    u = span(f, tap, 82 if last else tap+STEP)
    travel = u * (1 + (1 if last else .76)*(1-u))
    z = stride(tap) + 8.1
    forward = lerp(z, 6.5 if last else z + STEP*PACE, travel)
    across = lerp(1.18*side, -1.8 if last else -1.18*side, travel)
    hop = span(f, tap, tap+7)
    return [across, 2 + (.10 if last else .24)*4*hop*(1-hop), forward]


def lift(f):
    return 52 * ease_out(span(f, 99, 135), 2.1) + 2 * sin((f - 135) * .065) * ramp(f, 135, 150)


def folded_arm(joints, side, sign, f, weight):
    if not weight:
        return
    arm = joints["arm1" + side]
    forearm = joints["arm2" + side]
    shoulder = arm["t"][f][0]*sign
    reach = joints["arm3"+side]["t"][f][0]*sign
    length = forearm["t"][f][0]*sign
    wide = shoulder > length
    elbow = (.78 if wide else .71)*reach
    dx = elbow - shoulder
    dy = (-.44 if wide else -.59)*length + sign*(.88 if wide else .58)
    dz = (length**2-dx**2-dy**2)**.5
    protract = (2.08 if wide else .58) + .17*sign
    arm["t"][f] = add3(arm["t"][f], [0, 0, protract*weight])
    upper = unit([sign*dx, dy, dz])
    lower = unit([-sign, .26-.06*sign, .36-.14*sign])
    normal = scale3(unit(kit.cross(upper, lower)), -sign)

    def orient(direction):
        x = scale3(direction, sign)
        return kit.basis(x, normal, kit.cross(x, normal))

    a = orient(upper)
    b = mul3(orient(lower), transpose(a))
    for joint, target in ((arm, a), (forearm, b)):
        joint["r"][f] = blend_rotation(joint["r"][f], target, weight)
    joints["arm3"+side]["r"][f] = euler([0, -sign*28*weight, sign*3*weight])


def player(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]] * FRAMES, r=[n["r"]] * FRAMES) for n in nodes}
    waist = joints["waist"]
    height = waist["t"][0][1]
    walk = walk_cycle(size)
    hip = joints["leg1L"]["t"][0][0]

    def pose(name, *keys):
        joints[name]["r"] = [euler(v) for v in kit.pose_track(keys, FRAMES)]

    pose("waist", (70, [0, 0, 0]), (81, [-6, -17, 5]), (96, [21, 7, -4]), (106, [-14, -8, 4]),
         (115, [-6, 10, -4]), (AWAKEN, [-18, -14, 6]), (126, [-8, 8, -3]), (144, [8, -10, 4]),
         (152, [4, 14, -6]), (163, [15, -36, -7]), (169, [-14, -50, -16]), (173, [-36, -45, -22]),
         (177, [-40, -31, -16]), (HIT, [-17, 9, -10]), (HIT+3, [-12, 18, -7]),
         (RELEASE, [-6, 28, -4]), (RELEASE+5, [22, 58, 12]), (RELEASE+12, [38, 104, 32]))
    pose("chest", (68, [3, 0, 0]), (80, [-12, -10, 4]), (91, [4, 11, 1]), (97, [14, 1, 2]),
         (106, [-14, -10, -4]), (115, [-6, 12, 4]), (AWAKEN, [-22, -16, -6]), (126, [-8, 10, 3]),
         (144, [12, 14, 5]), (152, [10, -22, -9]), (163, [-16, 30, 5]),
         (171, [26, 36, 6]), (176, [25, 22, 11]), (HIT, [-12, -28, -14]),
         (HIT+3, [-18, -42, -16]), (RELEASE, [-4, -34, -8]),
         (RELEASE+10, [28, -46, 12]))
    pose("leg1R", (98, [1, 0, -6]), (108, [14, -6, -12]), (AWAKEN, [-12, -4, -8]),
         (144, [-22, -4, -10]), (154, [-56, 2, -15]), (164, [-87, -6, -12]))
    pose("leg2R", (98, [5, 0, 0]), (110, [42, 0, 0]), (AWAKEN, [22, 0, 0]), (144, [34, 0, 0]),
         (156, [66, 0, 0]), (164, [88, 0, 0]), (171, [108, 0, 0]), (176, [111, 0, 0]),
         (178, [105, 0, 0]), (179, [95, 0, 0]), (180, [75, 0, 0]), (HIT, [0, 0, 0]),
         (RELEASE, [0, 0, 0]), (RELEASE+5, [22, 0, 0]), (RELEASE+12, [68, 0, 0]))
    pose("leg3R", (97, [0, 0, 0]), (118, [46, 0, 0]), (158, [46, 0, 0]), (165, [38, 0, 0]),
         (171, [-26, 0, 0]), (176, [-38, 0, 0]), (179, [-40, 0, 0]), (180, [-37, 0, 0]),
         (HIT, [0, 0, 0]), (RELEASE, [0, 0, 0]), (RELEASE+10, [52, 0, -5]))
    drive = kit.pose_track([
        (160, [30, -6, -8]), (163, [44, -8, -10]), (165, [36, -9, -11]), (172, [-130, -12, -9]), (176, [-138, -8, -7]),
        (178, [-139, -5, -4]), (179, [-136, -2, -2]), (180, [-129, -1, -1]),
        (HIT, [-90, 0, 0]), (RELEASE, [-90, 0, 0]), (RELEASE+5, [-118, 6, 8]),
        (RELEASE+12, [-74, 54, 17])], FRAMES)
    pose("leg1L", (98, [3, 0, 6]), (110, [-24, 0, 12]), (AWAKEN, [12, 0, 10]), (144, [-12, 0, 10]),
         (154, [8, 2, 16]), (165, [14, 2, 20]), (172, [32, 1, 15]), (177, [49, 7, 17]),
         (HIT, [14, 6, 20]), (HIT+4, [38, 4, 16]), (RELEASE, [24, -8, 10]), (RELEASE+10, [58, -10, 7]))
    pose("leg2L", (98, [8, 0, 0]), (112, [54, 0, 0]), (AWAKEN, [24, 0, 0]), (144, [42, 0, 0]),
         (156, [22, 0, 0]), (173, [64, 0, 0]), (HIT, [60, 0, 0]), (HIT+4, [46, 0, 0]),
         (RELEASE, [72, 0, 0]), (RELEASE+10, [88, 0, 0]))
    pose("leg3L", (99, [3, 0, 0]), (118, [42, 0, 0]), (170, [9, 0, 0]), (HIT+3, [51, 0, 0]), (RELEASE+5, [22, 0, 0]))
    pose("arm1L", (65, [0, -6, -77]), (79, [8, 12, -38]), (85, [0, -39, -25]), (91, [0, -78, -46]),
         (106, [6, -64, -36]), (AWAKEN, [-12, -26, -12]), (126, [0, -66, -38]),
         (144, [6, -68, -40]), (152, [10, -44, -22]), (165, [0, -49, -18]), (175, [1, -29, 26]),
         (HIT, [4, -29, 2]), (HIT+4, [10, -18, -16]), (RELEASE, [6, -44, -18]), (RELEASE+10, [0, 58, -29]))
    pose("arm1R", (65, [0, 6, 77]), (81, [12, -38, 52]), (86, [0, 15, 45]), (91, [0, 78, 46]),
         (106, [6, 64, 36]), (AWAKEN, [-12, 26, 12]), (126, [0, 66, 38]),
         (144, [6, 68, 40]), (152, [10, 44, 22]), (159, [10, -38, 48]), (167, [5, -58, 36]),
         (175, [0, -47, 46]), (HIT, [8, -56, 40]), (HIT+4, [12, -76, 18]),
         (RELEASE, [4, -61, 43]), (RELEASE+4, [0, 8, 46]), (RELEASE+10, [0, 65, 10]))
    pose("arm2L", (75, [0, -18, 1]), (81, [0, -45, 28]), (86, [0, -49, 37]),
         (108, [0, -56, 44]), (AWAKEN, [0, -24, 16]), (144, [0, -48, 42]),
         (154, [0, -36, 66]), (165, [0, -36, 55]), (175, [0, -67, 8]), (HIT, [0, -65, 4]),
         (HIT+4, [0, -46, 16]), (RELEASE, [0, -84, 35]), (RELEASE+9, [0, -10, 0]))
    pose("arm2R", (75, [0, 18, 0]), (82, [0, 31, -13]), (87, [0, 63, -18]),
         (108, [0, 68, -24]), (AWAKEN, [0, 26, -10]), (144, [0, 60, -18]),
         (154, [0, 74, 4]), (167, [0, 52, -2]), (176, [0, 59, -20]), (HIT, [0, 62, -12]),
         (HIT+4, [0, 32, -6]), (RELEASE, [0, 86, -36]), (RELEASE+4, [0, 87, -19]), (RELEASE+9, [0, 53, 0]))
    for f in range(FRAMES):
        walking = 1 - ramp(f, 68, 81)
        phase = pi * (f - FIRST_TOUCH - 3) / STEP
        bob = (.56 + .32 * cos(2 * phase)) * walking
        crouch = pulse(f, 96, 7, 6)
        if walking:
            for name in ("waist", "chest", "arm1L", "arm2L", "arm1R", "arm2R"):
                track = joints[name]["r"]
                track[f] = blend_rotation(track[f], walking_pose(walk, name, f), walking)
        w = waist["r"][f]
        chest = joints["chest"]
        pitch = 9 - 13*ramp(f, 47, 54) + 25*crouch - 12*pulse(f, 105, 5, 13) + 17*pulse(f, 137, 16, 12)
        gaze = euler([pitch + 12*ramp(f, 171, 182)+7*pulse(f, 187, 4, 7), -4*walking, 8*pulse(f, 175, 17, 9)])
        head = mul3(gaze, transpose(mul3(chest["r"][f], w)))
        joints["head"]["r"][f] = blend_rotation(head, euler([-7, 5, -5]), ramp(f, RELEASE-3, RELEASE+12))
        gather = ramp(f, 83, CROSS)*(1-ramp(f, 149, 160))
        drop = 2.55*crouch + (1.3*gather if size == 1 else 0)
        waist["t"][f] = [-sin(phase)*.48*walking, height - bob - .14 - drop, 0]
        for side, sign in (("R", -1), ("L", 1)):
            if f <= 101:
                pos, angle = walk_foot(f, hip, sign, TOE_LENGTH[size])
                kit.place_foot(joints, side, f, pos, 1-ramp(f, 97, 101), angle)
            lead = 2 if side == "L" else 0
            # Fold arms cleanly during crouch/cross, then release into dynamic aerial surge!
            folded_arm(joints, side, sign, f, ramp(f, 84-lead, CROSS-lead)*(1-ramp(f, 100-lead, 109-lead)))

        if f >= 160:
            thigh = joints["leg1R"]["r"]
            swing = mul3(euler(drive[f]), transpose(w))
            thigh[f] = swing
        root = [0, lift(f), stride(f)]
        joints["root"]["t"][f] = root
        if size == 2:
            root[1] += (12.48-height)*gather
        if 44 <= f < 66 or 135 <= f < 160:
            neck = kit.world_point(joints, HEAD, f)
            root[1] += 19 + lift(f) - neck[1]
            if size == 1:
                weight = 1-ramp(f, 149, 160)
                root[1] -= (2.1 if f < 66 else .85)*weight
                root[2] -= 3.2*weight
        correction = ramp(f, 152, TUCK)
        root[1] += (12.48 - height)*correction
    leg = ["leg3R", "leg2R", "leg1R", "waist", "root"]
    offsets = {}
    for f in range(TUCK, RELEASE+1):
        extension = span(f, EXTEND, HIT)
        target = sub3(ball(max(f, HIT)), [0, 0, 2+9.6*(1-extension**2.6)])
        offsets[f] = sub3(target, kit.world_point(joints, leg, f, SOLE))
    for f in range(159, FRAMES):
        adjust = offsets[max(TUCK, min(f, RELEASE))]
        delta = scale3(adjust, ramp(f, 160, TUCK))
        delta[2] -= 5*ease_out(span(f, RELEASE, RELEASE+8), 2)
        delta[1] -= 7*ramp(f, RELEASE, TRACK-1)
        joints["root"]["t"][f] = add3(joints["root"]["t"][f], delta)
    check_kick(joints, leg, size)
    # Reactive hair & cape drag driven by leap, awakening surge, and kick impact!
    bind = {n["name"]: list(n["r"]) for n in nodes}
    for f in range(FRAMES):
        asc = 38.0 * pulse(f, 112, 12, 18)
        awake = 34.0 * pulse(f, AWAKEN, 6, 16)
        kick_g = 52.0 * pulse(f, HIT + 2, 4, 14)
        billow = min(68.0, 10.0 + asc + awake + kick_g)
        fl = (7.0 + 0.16 * billow) * sin(f * 0.82)
        hdeg = max(0.0, min(46.0, 0.54 * billow + 0.54 * fl))
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = mul3(euler([0.0, 0.0, hdeg]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = mul3(euler([0.0, 0.0, sign * 0.34 * hdeg]), bind[side])
        if "mant1" in joints:
            joints["mant1"]["r"][f] = mul3(euler([0.0, 6.0 * sin(f * 0.48), min(68.0, billow + fl)]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = mul3(euler([0.0, 5.0 * cos(f * 0.55), min(46.0, 0.42 * billow + 1.3 * fl)]), bind["mant2"])
    return joints


def check_kick(joints, leg, size):
    for f in range(TUCK, RELEASE+1):
        sole = kit.world_point(joints, leg, f, SOLE)
        toe = kit.world_point(joints, leg, f, [0, SOLE[1], TOE_LENGTH[size]])
        knee = kit.world_point(joints, leg[1:], f)
        if max(abs(sole[i]-IMPACT[i]) for i in (0, 1)) > .001:
            raise ValueError(f"Rig {size}, frame {f}: sole left the shot line")
        if f <= EXTEND and min(knee[1], toe[1]) <= sole[1]:
            raise ValueError(f"Rig {size}, frame {f}: knee or toes dropped during the tuck")
        if f >= HIT:
            hip = kit.world_point(joints, leg[2:], f)
            ankle = kit.world_point(joints, leg, f)
            depth = ball(f)[2]-2
            if max(abs(p[1]-hip[1]) for p in (knee, ankle)) > .001 or max(
                    abs(p[2]-depth) for p in (sole, toe)) > .001:
                raise ValueError(f"Rig {size}, frame {f}: lost full extension or flat sole contact")


def ball(f):
    if f < 82:
        return dribble(f)
    if f < HIT:
        up = ease_out(span(f, 99, 136), 2.1)
        draw = ramp(f, 152, 180)
        return [-1.8, 2+58*up+2*draw + 2*pulse(f, 150, 15, 19), 6.5+2.5*up+3*draw]
    if f <= RELEASE:
        push = 2.0 * ramp(f, HIT, RELEASE)
        return add3(IMPACT, [0, 0, push])
    df = f - RELEASE
    return add3(IMPACT, [0, 0, 2.0 + 16.5 * df + 0.16 * df * df])


def camera(f):
    z = stride(f)
    if f < 44:
        u = span(f, 26, 44)
        return [-22 + 16*u, 4 + 5*u, z+18+24*u], [0, 5.6+6.0*u, z+4.5-1.5*u]
    if f < 66:
        u = ease_out(span(f, 44, 66), 1.6)
        return [18-12*u, 16+4*u, z+22-6*u], [0, 19.0-.6*u, z+1]
    if f < 101:
        u = span(f, 72, 101)
        je, jl = kit.shake_dual(f, CROSS, 2.2, 1.6, decay=2.0, length=8)
        return add3([28 - 44*u, 14 - 11*u, 46 - 10*u], je), add3([0, 14 + 3*u, 0], jl)
    if f < 135:
        # Cut 03 (101..123): continuous upward tracking orbit + awakening shake (zero camera freeze!)
        u = span(f, 101, 123)
        y = lift(f)
        je, jl = kit.shake_dual(f, AWAKEN, 3.0, 2.4, decay=2.2, length=8)
        eye = add3([-36 + 54*u, 10 + 36*u, 38 + 48*u], je)
        return eye, add3([0, 14 + y*.95, 0], jl)
    if f < 160:
        # Cut 04 (144..159): bold real angle cut (high-right hero framing) into unfolding coil!
        u = span(f, 144, 159)
        eye = [32 - 14*u, lift(f) + 22 - 8*u, 22 + 18*u]
        return eye, [0, lift(f) + 18 - 3*u, 1]
    if f < TRACK:
        # Cut 05 (164..199): continuous push-in through hit-stop + strong dual lookat+eye impact shake!
        pre = span(f, 164, HIT)
        hold = span(f, HIT, RELEASE)
        post = ease_out(span(f, RELEASE, TRACK), 1.25)
        je1, jl1 = kit.shake_dual(f, HIT, 3.6, 3.0, decay=2.4, length=9)
        je2, jl2 = kit.shake_dual(f, RELEASE, 4.2, 3.4, decay=2.2, length=10)
        je, jl = add3(je1, je2), add3(jl1, jl2)
        eye = add3([-54+10*pre+8*hold-42*post, 60+5*pre-2*hold-4*post, 20-16*pre-8*hold+65*post], je)
        target = add3([0, 64-2.4*pre+.4*post, 4+4*hold+120*post], jl)
        return eye, target
    b = ball(f)
    if f < RUSH:
        # Cut 06 (200..214): bold right-side high-speed chase!
        u = span(f, TRACK, RUSH)
        je, jl = kit.shake_dual(f, TRACK, 2.8, 2.2, decay=2.2, length=8)
        b0 = ball(TRACK)
        eye = add3([52 - 18*u, 60 + 8*u, b0[2] + 35 + 160*u], je)
        target = add3([0, 62, b[2] + 10*u], jl)
        return eye, target
    # Cut 07 (215..232): bold cross-side comet finale!
    u = span(f, RUSH, END)
    je, jl = kit.shake_dual(f, RUSH, 2.4, 1.8, decay=2.2, length=7)
    b0 = ball(RUSH)
    eye = add3([-46 + 22*u, 54 + 12*u, b0[2] + 120 + 210*u], je)
    target = add3([0, 62, b[2] + 18*u], jl)
    return eye, target


def roll(f):
    if f < 44:
        return lerp(-4.0, 6.0, span(f, 26, 44))
    if f < 66:
        return lerp(8.0, -6.0, span(f, 44, 66))
    if f < 101:
        return lerp(-10.0, 14.0, span(f, 72, 101))
    if f < 135:
        return lerp(16.0, -18.0, span(f, 101, 123))
    if f < 160:
        return lerp(-14.0, 16.0, span(f, 144, 159))
    if f < TRACK:
        return lerp(-22.0, 18.0, smooth(span(f, 164, RELEASE)))
    if f < RUSH:
        return lerp(20.0, 10.0, span(f, TRACK, RUSH))
    return lerp(-18.0, -6.0, span(f, RUSH, END))


def pack(folder, prefix, slot, files):
    path = DATA / folder
    code = ACT * 100 + slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(path / name, files)
    kit.add_pack_entries(path / "pack.json", [{"code": code, "file": name}])


def motion():
    def clips(suffix):
        return kit.clip_table([(n + suffix, a, b) for n, a, b in CUTS], .5)

    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    camera_data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA / rig).read_bytes()),
                                    ("01.nsbca", camera_data), ("02.ctb", kit.camera_clip_table(CUTS, .5))])

    def animate(folder, prefix, slot, suffix, joints):
        data = author.build_nsbca(prefix, FRAMES, list(joints.values()))
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    for size in range(3):
        animate("model/char/pcm", "pcm", size, "_at_s0", player(size))
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    tracks = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    squash = []
    spin = kit.IDENTITY
    for f in range(FRAMES):
        tracks["waist"]["t"][f] = ball(f)
        if f and f <= 82:
            dx, _, dz = sub3(ball(f), ball(f-1))
            spin = mul3(spin, euler([dz*90/pi, 0, -dx*90/pi]))
        elif f >= 99:
            spin = mul3(spin, euler([24 if f <= RELEASE else 78, 8, 0]))
        tracks["waist"]["r"][f] = spin
        if f < HIT - 1:
            squash.append([1.0, 1.0, 1.0])
        elif f <= RELEASE:
            u = span(f, HIT - 1, RELEASE)
            env = smooth(span(u, 0.0, 0.35)) * (0.88 + 0.12 * sin(u * pi * 2.5))
            along = lerp(1.0, 0.44, env)
            perp = 1.0 / (max(0.25, along) ** 0.5)
            squash.append([perp, perp, along])
        else:
            s_vec = kit.ball_impact_scale(f / 30.0, HIT / 30.0, squash=2.55, stretch=2.0,
                                          hold=(RELEASE - HIT) / 30.0, launch_dur=0.25, axis="z")
            sustain = smooth(span(f, RELEASE + 4, TRACK + 4))
            squash.append(lerp3(s_vec, [0.76, 0.76, 1.82], sustain))
    tracks["waist"]["s"] = squash
    animate("model/pac/bal_pac", "bal", 1, "_bl", tracks)


def lettering():
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    banner = banners / f"mbv_c{SLOT}.png"
    plate = plates / f"mbd_c{SLOT:08d}.png"

    def glyphs(menu):
        def cut(i, x, y):
            if menu:
                return kit.cut_glyph(plates / f"mbd_c{i:08d}.png", kit.PLATE_INK, *y)
            return kit.cut_glyph(banners / f"mbv_c{i}.png", kit.BANNER_INK, *x)

        # IE3 has no standalone ヨ in the command list. Use the bars of エ as a weight guide.
        e = cut(446, (41, 64), (22, 33))
        top, bottom = min(y for x,y in e), max(y for x,y in e)
        width, thickness = (8, 2) if menu else (16, 5)
        middle = (top+bottom+1-thickness)//2
        yo = {(x,y): 9 if menu else 15 for x in range(width) for y in range(top, bottom+1)
              if x >= width-thickness or y < top+thickness or y > bottom-thickness or middle <= y < middle+thickness}
        return [cut(471, (46,67), (27,38)), cut(327, (48,89), (26,47)),
                cut(247, (6,28), (8,19)), yo, cut(446, (64,105), (33,52))]

    kit.banner_png(banner, banners / "mbv_c189.png", glyphs(False), [2, 2, 2, 2])
    meta = json.loads((banners / "mbv_c189.json").read_text())
    banner.with_suffix(".json").write_text(json.dumps(meta, indent=2) + "\n")
    kit.add_pack_entries(banners / "pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    kit.plate_png(plate, plates / "mbd_c00000189.png", glyphs(True), [1, 1, 1, 1])
    path = plates / "meson.build"
    text = path.read_text()
    if plate.name not in text:
        prev = f"    'mbd_c{SLOT-1:08d}.png',\n"
        assert prev in text
        path.write_text(text.replace(prev, prev + f"    '{plate.name}',\n"))


SOUNDS = [
    ("touch", .18, 88, .07, [("1490", 5, 1.18, 1, 0), ("4450", 9, 1.12, .31, 0)]),
    ("touch_back", .19, 92, .07, [("1490", 5, .99, 1, 0), ("3510", 6, 1.14, .38, .005)]),
    ("step", .18, 71, .09, [("1470", 16, 1.09, .9, 0), ("1490", 4, 1.16, .6, 0)]),
    ("plant", .26, 103, .10, [("2530", 5, .87, 1, 0), ("4440", 1, 1.16, .73, .01)]),
    ("heart", .49, 98, .14, [("1490", 10, .62, 1, 0), ("1490", 5, .78, .71, .16)]),
    ("stir", 1.42, 91, .29, [("3540", 4, .82, 1, 0), ("4450", 7, .95, .52, .04)]),
    ("snarl", .88, 108, .21, [("3540", 1, 1.19, 1, 0), ("1470", 7, .82, .47, .18)]),
    ("surge", .79, 106, .24, [("4450", 14, 1.18, 1, 0), ("2530", 3, 1.36, .71, .09)]),
    ("fold", .42, 102, .13, [("2530", 1, 1.37, 1, 0), ("3510", 8, 1.21, 1.45, .095)]),
    ("cross", .41, 119, .17, [("3510", 4, 1.16, 1, 0), ("4390", 6, 1.09, .97, .009)]),
    ("rise", .68, 89, .21, [("3450", 3, 1.23, 1, 0), ("4070", 3, 1.06, .39, 0)]),
    ("spread", .4, 94, .16, [("2330", 1, 1.11, 1, 0), ("2330", 6, .87, .72, 0)]),
    ("spring", .54, 118, .26, [("4020", 1, 1.08, 1, 0), ("4270", 9, .86, .85, .008)]),
    ("torrent", .92, 100, .41, [("2530", 3, 1.07, .85, 0), ("014", 53, .92, .84, 0)]),
    ("rush", .38, 92, .16, [("3290", 0, .93, 1, 0), ("3550", 6, 1.22, .53, 0)]),
    ("roar", 1.69, 106, .26, [("4060", 11, .77, 1, 0), ("3540", 4, .92, .76, .27),
                            ("4060", 4, 1.08, .56, .58)]),
    ("draw", .49, 92, .18, [("3450", 6, 1.05, .89, 0), ("2330", 1, .92, .68, 0)]),
    ("whip", .29, 109, .12, [("4220", 5, 1.29, 1, 0), ("2330", 6, 1.17, .88, .026)]),
    ("kick", .46, 127, .23, [("4050", 1, 1.16, 1.12, 0), ("3690", 4, .95, 1, 0), ("2680", 11, 1.17, 1.21, 0)]),
    ("strain", .4, 95, .09, [("3520", 4, 1.12, .7, 0), ("3450", 3, 1.56, 1, 0)]),
    ("break", .74, 127, .33, [("4270", 9, .84, 1, 0), ("014", 56, 1.13, .88, 0), ("2680", 12, 1.22, .6, .015)]),
    ("flight", .96, 93, .4, [("4020", 6, 1.06, 1, 0), ("014", 53, 1.31, .53, .11)]),
    ("pass", .54, 102, .22, [("4020", 4, 1.33, 1, 0), ("4220", 5, 1.27, .79, .012)]),
    ("final", .73, 117, .23, [("4020", 6, 1.34, .9, 0), ("4270", 10, .96, 1, .112)]),
]
TOUCH_SOUNDS = ("touch", "touch_back")
CUES = [(f, TOUCH_SOUNDS[i % 2]) for i, f in enumerate(TOUCHES)]
CUES += [(f+3, "step") for f in TOUCHES]
CUES += [
    (2,"stir"), (12,"heart"), (32,"heart"), (42,"snarl"), (51,"heart"),
    (65,"surge"), (70,"heart"), (81,"plant"), (83,"fold"), (CROSS,"cross"),
    (ASCEND,"spring"), (105,"torrent"), (AWAKEN-11,"roar"),
    (153,"spread"), (157,"rush"), (162,"rise"),
    (169,"draw"), (178,"whip"), (HIT,"kick"), (HIT+3,"strain"), (RELEASE+1,"break"),
    (RELEASE+4,"flight"), (RELEASE+13,"rush"), (TRACK,"pass"), (TRACK+10,"flight"),
    (RUSH,"rush"), (END-13,"final")]

# Advance by the attack time in display frames.
ATTACK = {"touch": 1, "touch_back": 1, "plant": 1, "heart": 2, "cross": 1,
          "rush": 3, "kick": 1, "draw": 3, "pass": 3}


def sounds():
    rates = {name: 22050 if name in ("kick", "break", "whip") else 16364 for name, *_ in SOUNDS}
    peaks = {"step": 20300, "rise": 21000, "strain": 22500, "flight": 23600}
    wall_sfx.install_bank(BANK, SOUNDS, rates=rates, peaks=peaks, reverb=False)


def script():
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    " + c for c in commands)

    add("set &L1, op_4009()", "set &L3, op_400b()", "fade_out 1", f"op_304a {ACT}", "op_3047",
        f'load_se_bank 2, "{BANK}"', "if eq(op_4003(L1), 2) {", "    op_3074 5", "}")
    for i in (0, 1):
        add(f"create_player L1, {i}, {73+i}", f"load_player_motion L1, {i}",
            f"set_player_pos L1, {i}, 0.0, -400.0, 0.0")
    add("wait_chars_loaded &", "load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0",
        "load_effect 0, 0, 4", "set_effect_mode 0, 4", "set_effect_pos 0, 128.0, 96.0, -150.0",
        "set_effect_scale 0, 8.0", 'play_effect_clip 0, "00", 1')
    for slot in EFFECTS:
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -400.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L3", "nameplate_show 1",
        "setup_end &", 'set &L2, sub(op_4005("07_cm"), 10)', "fade_in 1 &")
    sound = {s[0]: i for i, s in enumerate(SOUNDS, 1)}
    for n, start, end in CUTS:
        cut = int(n)
        form = int(start >= AWAKEN)
        add("timeline 0 {", "    at_frame 0 {")
        for i in (0, 1):
            y = 0 if i == form and cut < 6 else -400
            add(f"        set_player_pos L1, {i}, 0.0, {y}.0, 0.0 &",
                f"        op_3083 L1, {i}, {int(i == 0 and cut < 3)} &")
        if cut < 6:
            add(f'        play_player_clip L1, {form}, "{n}_at_s0" &')
        add(f'        play_ball_clip 0, "{n}_bl" &',
            f"        op_3081 0, {int(cut < 3)} &", f"        set_effect_mode 0, {4 if cut in (3,6,7) else 0} &")
        if cut in (4, 6):
            height = 2000 if cut == 4 else 0
            add(f"        op_3071 0.0, {height}.0, 0.0, 0.0 &")
        for slot, active in EFFECTS.items():
            if cut in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
            else:
                add(f"        set_effect_pos {slot}, 0.0, -400.0, 0.0 &")
        if cut == 3:
            add('        play_player_clip L1, 1, "03_at_s0" &')
        add(f'        op_3048 "{n}_cm" &', "    }")
        events = [(max(1, 2*(f-start) - ATTACK.get(name, 0)), f"play_se 2, {sound[name]} &")
                  for f, name in CUES if start <= f <= end]
        if cut == 3:
            finish = 2*(AWAKEN-start)
            events.extend([(finish-32, "set_player_pos L1, 1, 0.0, 0.0, 0.1875 &"),
                           (finish, "set_player_pos L1, 0, 0.0, -400.0, 0.0 &"),
                           (finish, "set_player_pos L1, 1, 0.0, 0.0, 0.0 &")])
        if cut == 1:
            events.append((1, "move_sprite 0, 128, 162, 18"))
        if cut == 5:
            events += [(2*(HIT-start), "op_3077 3 &"), (2*(RELEASE-start), "set_effect_mode 0, 4 &")]
        if cut == 6:
            events.append((8, "move_sprite 0, -104, 162, 16"))
        for tick, command in sorted(events):
            add(f"    at_frame {tick} {{", "        " + command, "    }")
        if cut == 7:
            add("    at_frame L2 {", "        fade_out 1", "    }")
        add("}")
    add("free_player L1, 0", "free_player L1, 1", "free_ball 0", "free_effect 0",
        *(f"free_effect {i}" for i in EFFECTS), "free_sprite 0", "nameplate_destroy", "op_304c")
    return "\n".join(lines) + "\n}\n"


def main():
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} is occupied")
    commands[SLOT] = dict(commands[316], id=SLOT, name=NAME, actCode=ACT, power=104, tpCost=59,
                          description="[火/ひ]　ＴＰ５９　[１人/ひとり]\nシュート[技/わざ]")
    game.save_commands(commands)
    lettering()
    motion()
    art.build(sys.modules[__name__])
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    sounds()


if __name__ == "__main__":
    main()
