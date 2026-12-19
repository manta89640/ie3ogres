#!/usr/bin/env python3
"""Mod recipe for ザ・クレスト (The Crest): a two-player 山 shoot. Gouenji and a partner meet a dropping ball with
simultaneous high kicks, the ball pulses with golden light, then flies at the goal behind a golden crest, leaving a
chemtrail from the point of impact. Usage: the_crest.py [--dry-run]; then `make mod`."""

import argparse
import math
import os

import crest_art
import hissatsu_kit as kit
from hissatsu_kit import DATA, add3, sub3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 466
ACT = 109980
BLOCK_ACT = ACT + 9
NAME = "ザ・クレスト"
DESCRIPTION = "[山/やま]\u3000ＴＰ４２\u3000[２人/ふたり]\u3000ＳＢ\nシュート[技/わざ]"
GOUENJI = 10
REPLACED = 262  # ばくねつストーム

KF = 30  # keyed frames per second; the clips play at 0.5, two screen frames per keyed frame
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


T_START, T_FINAL_STRIDE, T_PLANT, T_COCKED, T_SWING, T_CONTACT = 0.34, 0.80, 0.96, 1.03, 1.10, 1.26
PULSES = (T_CONTACT + 0.22, T_CONTACT + 0.46, T_CONTACT + 0.70)
T_RELEASE = T_CONTACT + 0.9
T_LAND = T_RELEASE + 0.36
CUT_TIMES = [("00", T_START + 0.04, T_FINAL_STRIDE + 0.02), ("01", T_FINAL_STRIDE + 0.02, T_RELEASE + 0.04), ("02", T_RELEASE + 0.04, T_RELEASE + 0.59),
             ("03", T_RELEASE + 0.59, T_RELEASE + 1.09)]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2]

BALL_START = [0.0, 34.0, 0.0]
HIT = [0.0, 10.0, 0.0]


# ---------------------------------------------------------------- ball

def drive(t):
    """How far both boots push the ball toward the goal while they hold it."""
    u = span(t, T_CONTACT, T_RELEASE)
    return 0.8 * ease_out(u * 4, 2) + 4.2 * u ** 3


def ball_path(t):
    if t <= T_CONTACT:
        u = t / T_CONTACT
        return [0.0, lerp(BALL_START[1], HIT[1], u ** 1.7), 0.0]
    if t <= T_RELEASE:
        return add3(HIT, [0.0, 0.0, drive(t)])
    a = t - T_RELEASE
    return [0.0, HIT[1] + 10.0 * (1 - math.exp(-a / 0.5)), drive(T_RELEASE) + 110 * a + 90 * a * a]


GOAL_Z = ball_path(CUT_TIMES[-1][2])[2] + 25.0


def ball_track():
    spin, scale, angle = [], [], 0.0
    for f in range(FRAMES):
        t = f / KF
        if t < T_CONTACT:
            angle += 540 / KF
        elif t > T_RELEASE:
            angle += 1400 / KF
        spin.append(author.euler([angle % 360.0, 0, 0]))
        throb = sum(pulse(t, p, 0.04, 0.12) for p in PULSES)
        if T_CONTACT <= t <= T_RELEASE:
            squeeze = 0.24 * ease_out(span(t, T_CONTACT, T_CONTACT + 0.05), 2) + 0.06 * throb
            scale.append([1.0 - squeeze, 1.0 + 0.4 * squeeze, 1.0 + 0.4 * squeeze])
        elif T_RELEASE < t <= T_RELEASE + 0.1:
            stretch = 0.3 * (1 - span(t, T_RELEASE, T_RELEASE + 0.1))
            scale.append([1.0 - 0.3 * stretch, 1.0 - 0.3 * stretch, 1.0 + stretch])
        else:
            scale.append([1.0, 1.0, 1.0])
    return [ball_path(f / KF) for f in range(FRAMES)], spin, scale


# ---------------------------------------------------------------- players

def arm(side, down, forward, elbow=20):
    """Shoulder lowered `down` degrees from the T-pose and swung `forward`, elbow bent forward."""
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0, sign * forward, sign * down], f"arm2{side}": [0, sign * elbow, 0]}


def arms(inside, outside):
    return {**arm("L", *inside), **arm("R", *outside)}


# Gouenji: screen-left, striking with his inside (left) leg; the partner is his mirror image. Seconds, local Euler.
# The run is layered on top; from the final stride the hips coil away, then uncoil through the strike.
KICK_KEYS = [
    (T_FINAL_STRIDE, {"waist": [18, 18, 8], "chest": [12, -10, 2], **arms((50, -40, 60), (40, 50, 70))}),
    (T_PLANT, {"waist": [14, 32, 18], "chest": [10, -18, 6], **arms((32, -70, 40), (8, 34, 30))}),
    (T_COCKED, {"waist": [10, 42, 24], "chest": [8, -26, 8], **arms((20, -86, 35), (-12, 22, 25))}),
    (T_SWING, {"waist": [12, 48, 26], "chest": [9, -30, 9], **arms((16, -92, 32), (-18, 26, 22))}),
    (T_CONTACT - 0.03, {"waist": [0, 12, 34], "chest": [-2, -6, 10], **arms((40, -24, 25), (-26, 10, 15))}),
    (T_CONTACT, {"waist": [-6, -6, 42], "chest": [-6, 8, 12], **arms((56, 30, 20), (-42, 0, 10))}),
    (T_CONTACT + 0.25, {"waist": [-10, -8, 46], "chest": [-8, 10, 13], **arms((58, 34, 18), (-48, -6, 10))}),
    (T_RELEASE - 0.02, {"waist": [-12, -10, 48], "chest": [-8, 10, 13], **arms((58, 36, 18), (-52, -6, 10))}),
    (T_RELEASE + 0.08, {"waist": [-4, -36, 38], "chest": [0, 16, 10], **arms((38, 52, 25), (-30, -22, 15))}),
    (T_RELEASE + 0.25, {"waist": [8, -20, 16], "chest": [6, 8, 6], **arms((54, 20, 35), (30, -10, 30))}),
    (T_LAND, {"waist": [18, -6, 4], "chest": [12, 0, 0], **arms((56, 24, 45), (56, 24, 45))}),
    (T_RELEASE + 0.65, {"waist": [4, 0, 0], "chest": [4, 0, 0], **arms((72, 8, 30), (72, 8, 30))}),
    (T_RELEASE + 1.10, {"waist": [2, 0, 0], "chest": [3, 0, 0], **arms((76, 4, 26), (76, 4, 26))}),
]
READY = {"waist": [8, 0, 0], "chest": [4, 0, 0], **arms((72, 8, 30), (72, 8, 30))}
RUN_LEAN = {"waist": [18, 0, 0], "chest": [6, 0, 0], **arms((68, 0, 85), (68, 0, 85))}
STEP = 0.2  # seconds per running step
# Ground contacts before the plant: (foot, contact, toe-off). Both stand until T_START, then two quick steps.
STANCES = [("plant", -0.6, T_START), ("kick", -0.6, 0.52), ("plant", 0.50, 0.60), ("kick", 0.70, T_FINAL_STRIDE)]
RUN_UP = 30.0
APPROACH = math.radians(35)


def waist_height(t):
    """Pelvis offset: a sprint bob, a deep load on the plant, the support leg driving up through the strike."""
    run = 0.0
    if t < T_FINAL_STRIDE:
        for _, contact, off in STANCES:
            if off - contact < 0.2:
                run += -1.5 * pulse(t, (contact + off) / 2, 0.07, 0.07)
    keys = [(0.0, -1.0), (T_START, -1.6), (T_FINAL_STRIDE, -0.6), (T_FINAL_STRIDE + 0.08, 0.2), (T_PLANT, -3.2),
            (T_COCKED, -3.6), (T_SWING, -3.8), (T_CONTACT, -0.9), (T_CONTACT + 0.25, -0.2), (T_RELEASE, 0.1), (T_RELEASE + 0.08, 0.3), (T_RELEASE + 0.25, -0.8), (T_LAND, -3.2),
            (T_RELEASE + 0.65, -1.4), (T_RELEASE + 1.1, -1.1)]
    base = author.track([(k(a), v) for a, v in keys], FRAMES)[min(FRAMES - 1, k(t))]
    tremble = 0.08 * math.sin(t * 92) if T_CONTACT < t < T_RELEASE else 0.0
    return base + run + tremble


def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    leg = -t["leg2L"][1] - t["leg3L"][1]
    scale = leg / 8.82
    return {"leg": leg, "scale": scale, "hip": abs(t["leg1L"][0]), "x": 3.0 + 2.4 * scale + 0.93 * leg}


def run_direction(side):
    return [-side * math.sin(APPROACH), 0.0, math.cos(APPROACH)]


def root_position(t, side, rig):
    plant = [side * rig["x"], 0.0, 0.6]
    d = run_direction(side)
    if t <= T_PLANT:
        s = -RUN_UP * (1 - ease_in(span(t, T_START, T_PLANT), 1.5))
        return add3(plant, kit.scale3(d, s))
    carry = 1.2 * ease_out(span(t, T_PLANT, T_PLANT + 0.15), 2)
    step = [0.0, 0.0, 2.2 * smooth(span(t, T_RELEASE + 0.2, T_LAND + 0.1))]
    return add3(add3(plant, kit.scale3(d, carry)), step)


def root_yaw(t, side):
    run = -side * math.degrees(APPROACH)
    return run * smooth(span(t, T_START - 0.1, T_START + 0.1)) * (1 - smooth(span(t, T_FINAL_STRIDE + 0.06, T_COCKED)))


def run_phase(t):
    return math.pi * (t - 0.55) / STEP


def look_at(joints, f, target):
    chest_world = author.mul3(author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f]), joints["root"]["r"][f])
    head = kit.world_point(joints, ["head", "chest", "waist", "root"], f)
    want = kit.aim(sub3(target, head))
    return author.mul3(want, kit.transpose(chest_world))


def swing_point(hip, side, angle, radius, rise):
    """Ankle on an arc around the kicking hip: angle 0 points at the ball, positive swings behind."""
    a = math.radians(angle)
    return [hip[0] - side * radius * math.cos(a), hip[1] + rise, hip[2] - radius * math.sin(a)]


def player_track(body_nodes, mirrored):
    side = 1 if mirrored else -1
    kick, plant = ("R", "L") if mirrored else ("L", "R")
    rig = body_rig(body_nodes)
    swap = {"L": "R", "R": "L"}

    def joint_name(name):
        return name[:-1] + swap[name[-1]] if mirrored and name[:-1] in ("arm1", "arm2", "arm3") else name

    def mirror(e):
        return [e[0], -e[1], -e[2]] if mirrored else e

    current, keyed = dict(RUN_LEAN), []
    for seconds, change in KICK_KEYS:
        current = dict(current, **change)
        keyed.append((k(seconds), dict(current)))
    keyed[:0] = [(0, dict(READY)), (k(T_START), dict(READY)), (k(0.6), dict(RUN_LEAN)), (k(T_FINAL_STRIDE - 0.06), dict(RUN_LEAN))]
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keyed], FRAMES) for name in RUN_LEAN}

    for f in range(FRAMES):
        t = f / KF
        running = smooth(span(t, T_START, T_START + 0.12)) * (1 - smooth(span(t, T_FINAL_STRIDE - 0.04, T_FINAL_STRIDE + 0.06)))
        c = run_phase(t)
        pump = 52 * math.cos(c) * running
        euler["waist"][f] = add3(euler["waist"][f], [0, 12 * math.cos(c) * running, 0])
        euler["chest"][f] = add3(euler["chest"][f], [0, -20 * math.cos(c) * running, 0])
        euler["arm1L"][f] = add3(euler["arm1L"][f], [0, pump, 0])
        euler["arm1R"][f] = add3(euler["arm1R"][f], [0, pump, 0])

    joints = {}
    for node in body_nodes:
        name = node["name"]
        joints[name] = {"t": [list(node["t"]) for _ in range(FRAMES)], "r": [node["r"]] * FRAMES}
    for name, values in euler.items():
        target = joint_name(name)
        node_r = next(n["r"] for n in body_nodes if n["name"] == target)
        joints[target]["r"] = [author.mul3(author.euler(mirror(v)), node_r) for v in values]

    width = rig["hip"] + 0.3
    d = run_direction(side)
    lateral = kit.unit(kit.cross([0.0, 1.0, 0.0], d))
    plant_spot = [side * (rig["x"] + rig["hip"] + 0.9 * rig["scale"]), 1.45, 0.6]
    land_spot = [side * (rig["x"] - 2.0 * rig["scale"]), 1.45, 3.2]
    run_yaw = kit.yaw(-side * math.degrees(APPROACH))
    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = root_position(t, side, rig)
        joints["root"]["r"][f] = kit.yaw(root_yaw(t, side))
        waist = joints["waist"]
        waist["t"][f] = [0.0, waist["t"][f][1] + waist_height(t) * rig["scale"], 0.0]

    def hip_world(f):
        offset = add3(kit.apply3(joints["leg1" + kick]["t"][f], joints["waist"]["r"][f]), joints["waist"]["t"][f])
        return add3(joints["root"]["t"][f], kit.apply3(offset, joints["root"]["r"][f]))

    def stance_spot(contact, off, which):
        centre = root_position((contact + off) / 2, side, rig)
        left = (which == "kick") != mirrored
        spread = kit.scale3(lateral, width if left else -width)
        return [centre[0] + spread[0] + d[0], 1.45, centre[2] + spread[2] + d[2]]

    def gait(which, t):
        """Run-up foot: planted through each stance, an arc between them (a virtual stance precedes the first)."""
        own = [(c, o) for w, c, o in STANCES if w == which]
        own.insert(0, (own[0][0] - 2 * STEP, own[0][1] - 2 * STEP))
        for c, o in own:
            if c <= t <= o:
                return stance_spot(c, o, which)
        before = [(c, o) for c, o in own if o < t]
        after = [(c, o) for c, o in own if c > t]
        if not after:
            return None
        (c0, o0), (c1, o1) = before[-1], after[0]
        u = span(t, o0, c1)
        p = lerp3(stance_spot(c0, o0, which), stance_spot(c1, o1, which), smooth(u))
        return add3(p, [0.0, 5.0 * rig["scale"] * math.sin(math.pi * u), 0.0])

    hip_c = hip_world(k(T_CONTACT))
    contact = [side * 3.0, HIT[1] + 0.3, -1.6]
    dx = abs(hip_c[0] - contact[0])
    reach = min(math.hypot(dx, contact[2] - hip_c[2]), rig["leg"] * 0.985)
    contact_angle = math.degrees(math.atan2(hip_c[2] - contact[2], dx))
    last_plant = [(c, o) for w, c, o in STANCES if w == "plant"][-1]
    for f in range(FRAMES):
        t = f / KF
        root_t, root_r = joints["root"]["t"][f], joints["root"]["r"][f]

        def local(point):
            return kit.apply3(sub3(point, root_t), kit.transpose(root_r))

        if t < T_PLANT:
            spot = gait("plant", t)
            if spot is None:
                u = span(t, last_plant[1], T_PLANT)
                spot = add3(lerp3(stance_spot(*last_plant, "plant"), plant_spot, smooth(u)),
                            [0.0, 4.5 * rig["scale"] * math.sin(math.pi * u), 0.0])
            kit.place_foot(joints, plant, f, local(spot), foot_frame=author.mul3(run_yaw, kit.transpose(root_r)))
        else:
            pivot = 34 * smooth(span(t, T_COCKED, T_CONTACT)) * (1 - smooth(span(t, T_RELEASE + 0.2, T_RELEASE + 0.6)))
            toes = 22 * smooth(span(t, T_CONTACT, 1.4)) * (1 - smooth(span(t, T_RELEASE, T_RELEASE + 0.2)))
            rise = 0.7 * rig["scale"] * toes / 22
            foot = author.mul3(author.euler([toes, side * pivot, 0]), kit.transpose(root_r))
            kit.place_foot(joints, plant, f, local(add3(plant_spot, [0.0, rise, 0.0])), foot_frame=foot)

        hip = hip_world(f)
        target, point, facing = None, 0.0, [0.0, 0.0, 1.0]
        if t < T_FINAL_STRIDE:
            target = gait("kick", t)
        elif t <= T_COCKED:
            u = span(t, T_FINAL_STRIDE, T_COCKED)
            cocked = swing_point(hip, side, 100, 0.5 * rig["leg"], -0.8)
            target = lerp3(stance_spot(0.70, T_FINAL_STRIDE, "kick"), cocked, ease_out(u, 2))
            point, facing = 45 * u, [0.0, 0.0, -1.0]
        elif t <= T_SWING:
            u = smooth(span(t, T_COCKED, T_SWING))
            target = swing_point(hip, side, lerp(100, 108, u), 0.5 * rig["leg"], lerp(-0.8, -0.2, u))
            point, facing = 45, [0.0, 0.0, -1.0]
        elif t <= T_CONTACT:
            u = span(t, T_SWING, T_CONTACT)
            angle = lerp(108, contact_angle, ease_in(u, 1.5))
            radius = lerp(0.5 * rig["leg"], reach, u ** 3.0)
            target = swing_point(hip, side, angle, radius, lerp(-0.2, HIT[1] + 0.3 - hip[1], u))
            point, facing = lerp(45, 66, u), [-side * 0.6, 0.0, 1.0]
        elif t <= T_RELEASE:
            tremble = 0.1 * math.sin(t * 85)
            target = [side * (3.0 - 0.3 * span(t, T_RELEASE - 0.2, T_RELEASE)), HIT[1] + 0.3 + tremble, drive(t) - 1.6]
            point, facing = 66, [-side * 0.5, 0.0, 1.0]
        elif t <= T_RELEASE + 0.1:
            u = ease_out(span(t, T_RELEASE, T_RELEASE + 0.1), 2)
            target = swing_point(hip, side, lerp(contact_angle, -52, u), reach * lerp(1.0, 0.96, u),
                                 lerp(HIT[1] + 0.3 - hip[1], 3.2, u))
            point, facing = 60, [-side * 0.3, 0.4, 1.0]
        elif t <= T_RELEASE + 0.25:
            u = smooth(span(t, T_RELEASE + 0.1, T_RELEASE + 0.25))
            target = swing_point(hip, side, lerp(-52, -40, u), reach * lerp(0.96, 0.78, u), lerp(3.2, -5.0, u))
            point = lerp(60, 30, u)
        elif t <= T_LAND:
            u = smooth(span(t, T_RELEASE + 0.25, T_LAND))
            start = swing_point(hip, side, -40, reach * 0.78, -5.0)
            target = add3(lerp3(start, land_spot, u), [0.0, 1.2 * math.sin(math.pi * u), 0.0])
            point = lerp(30, 0, u)
        else:
            target = land_spot
        if t < T_FINAL_STRIDE:
            kit.place_foot(joints, kick, f, local(target), foot_frame=author.mul3(run_yaw, kit.transpose(root_r)))
            continue
        kit.place_foot(joints, kick, f, local(target))
        if point > 0:
            _, shin = kit.leg_frames(joints, kick, f)
            down = kit.apply3([0.0, -1.0, 0.0], shin)
            kit.place_foot(joints, kick, f, local(target),
                           foot_frame=kit.pointed_foot(down, kit.apply3(facing, kit.transpose(root_r)), point))

    for f in range(FRAMES):
        t = f / KF
        gaze = ball_path(min(t, T_RELEASE + 0.3)) if t < T_RELEASE + 0.5 else [0.0, 12.0, 80.0]
        joints["head"]["r"][f] = kit.blend_rotation(joints["head"]["r"][f], look_at(joints, f, gaze), 0.85)
    return [joints[node["name"]] for node in body_nodes]


def player_nsbca(body_nodes):
    tracks = [player_track(body_nodes, False), player_track(body_nodes, True)]
    return author.build_nsbca("pcm", 2 * FRAMES, [{"t": a["t"] + b["t"], "r": a["r"] + b["r"]} for a, b in zip(*tracks)])


# ---------------------------------------------------------------- camera

def ease_in_out(u):
    return 0.5 - 0.5 * math.cos(math.pi * kit.clamp01(u))


def camera_at(t):
    debug = os.environ.get("CREST_CAMERA")
    if debug:
        return [float(v) for v in debug.split(",")], [0.0, 10.0, 0.0]
    b = ball_path(t)
    a0, a1 = CUT_TIMES[0][1:], CUT_TIMES[1][1:]
    if t < CUT_TIMES[0][2]:
        u = span(t, *a0)
        return [2 - 4 * u, 4.5 + u, 80 - 12 * ease_out(u, 2)], [0.0, lerp(19.0, 12.5, smooth(u)), -8 + 6 * u]
    if t < CUT_TIMES[1][2]:
        push = ease_in(span(t, a1[0], T_CONTACT), 1.6)
        punch = pulse(t, T_CONTACT + 0.03, 0.03, 0.25)
        drift = smooth(span(t, T_CONTACT, T_RELEASE))
        recoil = ease_out(span(t, T_RELEASE - 0.02, a1[1]), 2)
        j = kit.shake(t * KF, T_CONTACT * KF, 1.6, decay=3.0, length=14)
        angle = math.radians(-12 + 12 * push + 8 * drift)
        radius = 64 - 20 * push - 8 * punch + 3 * drift + 8 * recoil
        eye = [radius * math.sin(angle) + j[0], 4.5 + 1.0 * push + j[1], radius * math.cos(angle) + j[2]]
        return eye, [0.0, 11.0 + 0.3 * j[1], drive(t) * 0.8]
    if t < CUT_TIMES[2][2]:
        z = b[2]
        j = kit.shake(t * KF, T_RELEASE * KF, 1.0, decay=3.0, length=12)
        return [1.8 + j[0], b[1] - 2.5 + j[1], 30 + 0.83 * z + j[2]], [0.0, b[1] - 0.5, z * 0.9]
    u = span(t, *CUT_TIMES[3][1:])
    lag = 32 + 6 * u
    return [-2.0 + 2.5 * u, max(5.0, b[1] - 2.5 - 2.5 * u), b[2] - lag], [0.0, b[1] - 1.0, b[2] + 70]


def camera_roll(t):
    keys = [(0.0, 0.0), (CUT_TIMES[1][1] - 0.02, -1.5), (CUT_TIMES[1][1], 5.0), (T_CONTACT, -4.0), (T_RELEASE, 2.0), (CUT_TIMES[2][1], -3.0),
            (CUT_TIMES[3][1] - 0.02, 2.0), (CUT_TIMES[3][1], 4.0), (CUT_TIMES[3][2], 0.0)]
    return author.track([(k(a), v) for a, v in keys], FRAMES)[min(FRAMES - 1, k(t))]


# ---------------------------------------------------------------- effects

STRIKE, CREST, TRAIL, GOAL = 1, 2, 3, 4  # effect pacs eff<act*100+n>
EFFECTS = (STRIKE, CREST, TRAIL, GOAL)
HIDDEN = [0.0, 0.0, 0.0]
GOAL_W, GOAL_H, GOAL_D = 130.0, 44.0, 36.0
GOLD_TINT = (1.0, 0.84, 0.48)


def square(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size / 2
    return [[((-h, -h, 0), (0, 1), colour), ((h, -h, 0), (1, 1), colour), ((h, h, 0), (1, 0), colour), ((-h, h, 0), (0, 0), colour)]]


def strip(colour):
    """Unit strip along +Y for ribbons: x -0.5..0.5, y 0..1."""
    return [[((-0.5, 0, 0), (0, 1), colour), ((0.5, 0, 0), (1, 1), colour), ((0.5, 1, 0), (1, 0), colour), ((-0.5, 1, 0), (0, 0), colour)]]


def shield_mesh(width=8.0, height=9.4, columns=8, rows=9, bulge=1.1):
    """The crest: a gently convex grid over the shield texture, facing +Z."""
    def vertex(i, j):
        u, v = i / columns, j / rows
        x, y = (u - 0.5) * width, (0.5 - v) * height
        z = bulge * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2)
        return (x, y, z), (u, v), (1.0, 1.0, 1.0)
    return [[vertex(i, j + 1), vertex(i + 1, j + 1), vertex(i + 1, j), vertex(i, j)] for j in range(rows) for i in range(columns)]


def box(x0, y0, z0, x1, y1, z1):
    c = (1.0, 1.0, 1.0)
    faces = [((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)), ((x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1)),
             ((x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1)), ((x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)),
             ((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)), ((x0, y0, z1), (x1, y0, z1), (x1, y0, z0), (x0, y0, z0))]
    return [[(p, uv, c) for p, uv in zip(face, ((0, 1), (1, 1), (1, 0), (0, 0)))] for face in faces]


def net_panel(corners, repeat):
    c = (1.0, 1.0, 1.0)
    ru, rv = repeat
    return [[(corners[0], (0, rv), c), (corners[1], (ru, rv), c), (corners[2], (ru, 0), c), (corners[3], (0, 0), c)]]


class Part:
    def __init__(self, name, texture, polygons, poly_id, **material):
        self.name, self.texture, self.polygons, self.poly_id, self.material = name, texture, polygons, poly_id, material
        self.t = [[0.0, 0.0, 0.0] for _ in range(FRAMES)]
        self.r = [kit.IDENTITY] * FRAMES
        self.s = [HIDDEN] * FRAMES
        self.alpha = [0] * FRAMES

    def show(self, f, t, r, s, alpha):
        self.t[f], self.r[f] = list(t), r
        self.s[f] = [s, s, s] if isinstance(s, (int, float)) else list(s)
        self.alpha[f] = max(0, min(31, round(alpha)))

    def billboard(self, f, t, eye, size, alpha, spin=0.0):
        self.show(f, t, kit.billboard(t, eye, spin), [size, size, 1.0], alpha)


def camera_frame(eye, target):
    z = kit.unit(sub3(eye, target))
    x = kit.unit(kit.cross([0.0, 1.0, 0.0], z))
    return x, kit.cross(z, x), z


def travel(t):
    if t <= T_RELEASE:
        return [0.0, 0.0, 1.0]
    return kit.unit(sub3(ball_path(t + 1 / 60), ball_path(t)))


def strike_effect(eyes):
    parts = [Part("core", "crest_glow", square(1.0, GOLD_TINT), 10), Part("rays_a", "crest_rays", square(1.0, GOLD_TINT), 11),
             Part("rays_b", "crest_rays", square(1.0, (1.0, 0.92, 0.66)), 12)]
    rings = [(T_CONTACT, 70, 0.3)] + [(p, 48, 0.24) for p in PULSES] + [(T_RELEASE, 96, 0.3)]
    parts += [Part(f"ring{i}", "crest_ring", square(1.0, (1.0, 0.9, 0.6)), 13 + i) for i in range(len(rings))]
    sparks = [Part(f"spark{i}", "crest_spark", square(), 18) for i in range(8)]
    dusts = [Part(f"dust{i}", "crest_dust", square(), 19 + i % 2) for i in range(6)]
    core, rays_a, rays_b = parts[:3]
    plant_x, land_x = 15.9, 11.6
    for f in range(FRAMES):
        t = f / KF
        eye, b = eyes[f], ball_path(t)
        throb = sum(pulse(t, p, 0.04, 0.14) for p in PULSES)
        if T_CONTACT <= t <= T_RELEASE + 0.3:
            pop = 18 * (1 - smooth(span(t, T_CONTACT, T_CONTACT + 0.12)))
            squeeze = smooth(span(t, T_RELEASE - 0.22, T_RELEASE))
            burst = smooth(span(t, T_RELEASE, T_RELEASE + 0.05))
            fade = 1 - span(t, T_RELEASE + 0.05, T_RELEASE + 0.3)
            size = lerp(20 + pop + 12 * throb, 8, squeeze) + 46 * burst + 14 * span(t, T_RELEASE + 0.05, T_RELEASE + 0.3)
            core.billboard(f, b, eye, size, (24 + 7 * max(throb, 1 - span(t, T_CONTACT, T_CONTACT + 0.12), burst)) * fade)
            ray = lerp(48 + 20 * (1 - span(t, T_CONTACT, T_CONTACT + 0.12)) + 14 * throb, 16, squeeze) + 56 * burst
            rays_a.billboard(f, b, eye, ray, (22 + 8 * throb + 6 * burst) * fade, 60 * (t - T_CONTACT))
            rays_b.billboard(f, b, eye, ray * 0.68, (18 + 10 * throb) * fade, 20 - 100 * (t - T_CONTACT))
        for part, (start, reach, length) in zip(parts[3:], rings):
            if start <= t <= start + length:
                u = span(t, start, start + length)
                part.billboard(f, b, eye, lerp(6, reach, ease_out(u, 2)), 31 * (1 - u) ** 1.2)
        right, up, _ = camera_frame(eye, b)
        for i, part in enumerate(sparks):
            for start, origin, forward in ((T_CONTACT, ball_path(T_CONTACT), 0.0), (T_RELEASE, ball_path(T_RELEASE), 40.0)):
                if start <= t <= start + 0.3:
                    u = span(t, start, start + 0.3)
                    a = math.radians(i * 45 + 22 * (start == T_RELEASE) + 9 * math.sin(i * 2.3))
                    reach = (26 + 6 * math.sin(i * 1.7)) * ease_out(u, 3)
                    offset = add3(kit.scale3(right, math.cos(a) * reach), kit.scale3(up, math.sin(a) * reach))
                    position = add3(add3(origin, offset), [0.0, 0.0, forward * ease_out(u, 2)])
                    part.billboard(f, position, eye, 3.4 * (1 - 0.6 * u), 31 * (1 - u ** 1.5), 300 * u)
        for i, part in enumerate(dusts):
            side = -1 if i % 2 == 0 else 1
            start, x, z = ((T_PLANT, plant_x, 0.6), (T_CONTACT, plant_x, 0.6), (T_LAND, land_x, 3.2))[i // 2]
            if start <= t <= start + 0.45:
                u = span(t, start, start + 0.45)
                position = [side * (x + 3.0 * u), 1.6 + 3.4 * ease_out(u, 2), z]
                size = lerp(4.0, 14 if start == T_CONTACT else 11, ease_out(u, 2))
                part.billboard(f, position, eye, size, 24 * (1 - u) ** 1.3, 60 * u * side)
    return parts + sparks + dusts


def crest_frame(t):
    direction = travel(t)
    return add3(ball_path(t), kit.scale3(direction, 3.4)), kit.aim(direction), direction


def crest_effect(eyes):
    shield = Part("shield", "crest_shield", shield_mesh(), 30)
    halo = Part("halo", "crest_glow", square(16.0, GOLD_TINT), 31)
    aura = Part("aura", "crest_glow", square(1.0, GOLD_TINT), 32)
    rings = [Part(f"form{i}", "crest_ring", square(), 33 + i) for i in range(2)]
    glints = [Part(f"glint{i}", "crest_spark", square(), 35) for i in range(2)]
    shed = [Part(f"shed{i}", "crest_spark", square(1.0, GOLD_TINT), 36) for i in range(6)]
    grow_keys = [(T_RELEASE, 0.0), (T_RELEASE + 0.04, 0.85), (T_RELEASE + 0.08, 1.28), (T_RELEASE + 0.16, 0.94),
                 (T_RELEASE + 0.24, 1.0)]
    grow = author.track([(k(a), v) for a, v in grow_keys], FRAMES, ease=lambda u: u)
    cycle = 0.2
    for f in range(FRAMES):
        t = f / KF
        eye, b = eyes[f], ball_path(t)
        if t >= T_CONTACT:
            hold = t <= T_RELEASE
            aura.billboard(f, b, eye, (13 if hold else 10) + 1.4 * math.sin(t * 25), 22 if hold else 18)
        if t < T_RELEASE:
            continue
        position, rotation, direction = crest_frame(t)
        size = grow[f] * (1 + 0.025 * math.sin(t * 20))
        if size > 0:
            shield.show(f, position, rotation, size, 30)
            halo.show(f, sub3(position, kit.scale3(direction, 1.2)), rotation, size * (1 + 0.06 * math.sin(t * 13)), 15)
        for i, part in enumerate(rings):
            start = T_RELEASE + 0.05 * i
            if start <= t <= start + 0.2:
                u = span(t, start, start + 0.2)
                part.show(f, position, rotation, [lerp(4, 36 + 10 * i, ease_out(u, 2))] * 2 + [1.0], 31 * (1 - u))
        for i, part in enumerate(glints):
            twinkle = max(0.0, math.sin(t * 12 + i * 2.4)) ** 6
            corner = add3(position, kit.apply3([(-1 if i else 1) * 3.6 * size, 4.1 * size, 0.5], rotation))
            if t >= T_RELEASE + 0.12 and twinkle > 0.02:
                part.billboard(f, corner, eye, 6.5 * twinkle, 31, 600 * t)
        for i, part in enumerate(shed):
            age = ((t - T_RELEASE) / cycle + i / 6) % 1.0
            born = t - age * cycle
            if born < T_RELEASE + 0.08:
                continue
            spawn_position, spawn_rotation, _ = crest_frame(born)
            a = math.radians(i * 60 + 15)
            rim = add3(spawn_position, kit.apply3([3.9 * math.cos(a), 4.3 * math.sin(a), 0.0], spawn_rotation))
            drift = kit.scale3(kit.unit(sub3(rim, spawn_position)), 5.0 * age)
            part.billboard(f, add3(rim, drift), eye, 2.6 * (1 - age), 31 * (1 - age))
    return [shield, halo, aura] + rings + glints + shed


STREAMS = [(0, 3.4, 15.0, 29), (math.pi * 0.5, 2.0, 9.0, 24), (math.pi * 1.5, 2.0, 9.0, 24)]
SEGMENTS = 12
TRAIL_LENGTH = 360.0


def trail_colour(i):
    if i < 4:
        return tuple(lerp(g, 1.0, i / 4) for g in GOLD_TINT)
    return tuple(lerp(1.0, c, span(i, 4, SEGMENTS)) for c in (0.9, 0.92, 0.98))


def path_points(t):
    """Ball positions from the release point to now, as (distance behind the head, point)."""
    head = sub3(ball_path(t), kit.scale3(travel(t), 2.2))
    points, distance, previous = [(0.0, head)], 0.0, head
    tau = t - 1 / 120
    while tau > T_RELEASE and distance < TRAIL_LENGTH:
        p = ball_path(tau)
        distance += math.dist(p, previous)
        points.append((distance, p))
        previous = p
        tau -= 1 / 120
    if distance < TRAIL_LENGTH:
        anchor = ball_path(T_RELEASE)
        distance += math.dist(anchor, previous)
        points.append((distance, anchor))
    return points


def point_at(points, d):
    for (d0, p0), (d1, p1) in zip(points, points[1:]):
        if d <= d1:
            return lerp3(p0, p1, (d - d0) / (d1 - d0) if d1 > d0 else 0.0)
    return points[-1][1]


def trail_effect(eyes):
    parts = []
    for s, (phase, width, widest, alpha) in enumerate(STREAMS):
        for i in range(SEGMENTS):
            parts.append(Part(f"trail{s}_{i}", "crest_vapour", strip(trail_colour(i)), 40 + s, repeat=(False, True)))
    for f in range(k(T_RELEASE) + 1, FRAMES):
        t = f / KF
        eye = eyes[f]
        points = path_points(t)
        length = points[-1][0]
        direction = travel(t)
        across = kit.unit(kit.cross([0.0, 1.0, 0.0], direction))
        lift = kit.cross(direction, across)
        appear = span(t, T_RELEASE, T_RELEASE + 0.08)

        def position(stream, d):
            phase, _, _, _ = STREAMS[stream]
            base = point_at(points, d)
            wave = 0.012 * d * math.sin(0.09 * d - 9 * t + stream * 2.1)
            if stream == 0:
                return add3(base, kit.scale3(across, wave + 0.2 * math.sqrt(d) * math.sin(0.05 * d + 4.5 * t)))
            radius = min(4.5, 0.6 + 0.045 * d)
            angle = phase + 0.08 * d + 5.2 * t
            offset = add3(kit.scale3(across, radius * math.cos(angle) + wave), kit.scale3(lift, radius * math.sin(angle)))
            return add3(base, offset)

        for s, (phase, width, widest, alpha) in enumerate(STREAMS):
            for i in range(SEGMENTS):
                a0, a1 = (i / SEGMENTS) ** 1.5, ((i + 1) / SEGMENTS) ** 1.5
                d0, d1 = a0 * length, a1 * length
                start, end = position(s, d1), position(s, d0)
                span_length = math.dist(start, end)
                if span_length < 0.05:
                    continue
                w = min(widest, width + (0.06 if s == 0 else 0.04) * d0)
                fade = alpha * (1 - 0.45 * a0) * appear
                parts[s * SEGMENTS + i].show(f, start, kit.ribbon(start, end, eye), [w, span_length, 1.0], fade)
    return parts


def goal_effect():
    w, h, d, t = GOAL_W / 2, GOAL_H, GOAL_D, 1.6
    frame = box(-w - t, 0, -t / 2, -w, h + t, t / 2) + box(w, 0, -t / 2, w + t, h + t, t / 2) + box(-w - t, h, -t / 2, w + t, h + t, t / 2)
    back_h = h * 0.82
    net = (net_panel([(-w, 0, d), (w, 0, d), (w, back_h, d), (-w, back_h, d)], (GOAL_W / 8, back_h / 8))
           + net_panel([(-w, h, 0), (w, h, 0), (w, back_h, d), (-w, back_h, d)], (GOAL_W / 8, d / 8))
           + net_panel([(-w, 0, 0), (-w, 0, d), (-w, back_h, d), (-w, h, 0)], (d / 8, h / 8))
           + net_panel([(w, 0, d), (w, 0, 0), (w, h, 0), (w, back_h, d)], (d / 8, h / 8)))
    parts = [Part("frame", "crest_post", frame, 50), Part("net", "crest_net", net, 51, repeat=(True, True))]
    for f in range(CUTS[3][1], FRAMES):
        for part in parts:
            part.show(f, [0.0, 0.0, GOAL_Z], kit.IDENTITY, 1.0, 31 if part.name == "frame" else 24)
    return parts


def effect_files(code, parts):
    from effects import nsbma
    from nitro import effectmodel

    name = f"eff{code:08d}"
    textures = crest_art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(name, [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
                                      "alpha": 31, **p.material} for p in parts], textures)
    joints = [{"t": [[0.0, 0.0, 0.0]] * FRAMES, "r": [kit.IDENTITY] * FRAMES}]
    joints += [{"t": p.t, "r": p.r, "s": p.s} for p in parts]
    motion = author.build_nsbca("eff", FRAMES, joints)

    def const(value):
        return {"info": 0x2000 | FRAMES, "const": value}

    materials = [{"name": p.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF), "specular": const(0),
                  "emission": const(0), "alpha": {"info": FRAMES, "data": list(p.alpha)}} for p in parts]
    fades = nsbma.encode({"format": "nsbma", "version": 1, "anims": [{"name": name, "frames": FRAMES, "flag": 1, "materials": materials}]})
    return model, motion, fades


def build_effect_pacs():
    eyes = [camera_at(f / KF)[0] for f in range(FRAMES)]
    builders = {STRIKE: lambda: strike_effect(eyes), CREST: lambda: crest_effect(eyes), TRAIL: lambda: trail_effect(eyes),
                GOAL: goal_effect}
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        model, motion, fades = effect_files(code, builder())
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", clips("ef")), ("03.nsbca", motion),
                            ("04.nsbma", fades), ("05.bin", b""), ("06.bin", b"")])
        entries.append({"code": code, "file": pac.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- pacs

def clips(suffix, offset=0, camera=False):
    return kit.clip_table([(f"{nn}_{suffix}", start + offset + (i if camera else 0), end + offset + (i if camera else 0))
                           for i, (nn, start, end) in enumerate(CUTS)], SPEED)


def player_clips():
    ranges = []
    for slot, offset in (("s0", 0), ("s1", FRAMES)):
        ranges += [(f"{nn}_at_{slot}", start + offset, end + offset) for nn, start, end in CUTS]
    return kit.clip_table(ranges, SPEED)


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    kit.write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()),
                            ("01.nsbca", kit.camera_nsbca(rig_nodes, CUTS, lambda f: camera_at(f / KF), lambda f: camera_roll(f / KF))),
                            ("02.ctb", clips("cm", camera=True))])
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t, spin, squash = ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin, "s": squash})
        else:
            ball_joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    kit.write_pac(bal_dir, [("00.bin", b""), ("01.ctb", clips("bl")), ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
                            ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        kit.write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", player_clips()), ("02.nsbca", player_nsbca(nodes)),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- sound

SOUND_BANK = "3D_998"
# One-shots on the 3D_034 instrument: (MIDI key, velocity).
SOUNDS = {"swish": (95, 96), "strike": (91, 120), "pulse": (88, 92), "release": (89, 106), "crest": (86, 88),
          "rush": (86, 92), "land": (84, 100)}
CUES = [(T_PLANT, "land"), (T_SWING + 0.02, "swish"), (T_CONTACT, "strike"), *[(p, "pulse") for p in PULSES],
        (T_RELEASE, "release"), (T_RELEASE + 0.06, "crest"), (T_RELEASE + 0.14, "rush"), (CUT_TIMES[3][1] + 0.06, "rush")]


def sound_cues(cut):
    _, start, end = CUTS[cut]
    lines = []
    for seconds, sound in CUES:
        frame = seconds * KF
        if start <= frame < end:
            tick = round((frame - start) / SPEED)
            lines.append(f"        at_frame {tick} {{\n            play_se 2, {list(SOUNDS).index(sound) + 1} &\n        }}\n")
    return "".join(lines)


# ---------------------------------------------------------------- act script

def act_script(block=False):
    banner_y = 135 if block else 162
    tag_setup = ('    load_sprite 1, "mbv_c004"\n    set_sprite_pos 1, 256, 157\n    show_sprite 1, 1\n' if block else "")
    tag_in = "        at_frame 50 {\n            move_sprite 1, 48, 157, 10\n        }\n" if block else ""
    tag_out = "        at_frame 6 {\n            move_sprite 1, -160, 157, 20\n        }\n" if block else ""
    last = CUTS[-1][0]
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L4, op_400b()
    set &L2, op_408b(L1, {SLOT}, 0)
    fade_out 1
    op_304a {BLOCK_ACT if block else ACT}
    op_3047
    load_se_bank 2, "{SOUND_BANK}"
    if eq(op_4003(L1), 2) {{
        op_3074 5
    }}
    create_player L1, 0, 1
    load_player_motion L1, 0
    set_player_pos L1, 0, 0.0, 0.0, 0.0
    create_player L2, 0, 1
    load_player_motion L2, 0
    set_player_pos L2, 0, 0.0, 0.0, 0.0
    load_ball 0, 1
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
{effect_setup}    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 360, {banner_y}
    show_sprite 0, 1
{tag_setup}    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L4
    nameplate_show 1
    setup_end &
    set &L3, sub(op_4005("{last}_cm"), 10)
    fade_in 1 &"""]
    for i, (nn, _, _) in enumerate(CUTS):
        body = [f'            play_player_clip L1, 0, "{nn}_at_s0" &',
                f'            play_player_clip L2, 0, "{nn}_at_s1" &',
                f'            play_ball_clip 0, "{nn}_bl" &']
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        body.append(f'            op_3048 "{nn}_cm" &')
        extra = ""
        if i == 0:
            extra = f"        at_frame 0 {{\n            move_sprite 0, 128, {banner_y}, 20\n        }}\n" + tag_in
        if i == 1:
            tick = round((T_CONTACT * KF - CUTS[i][1]) / SPEED)
            extra = (f"        at_frame {tick} {{\n            set_effect_mode 0, 4 &\n"
                     '            play_effect_clip 0, "00", 1 &\n        }\n')
        if i == len(CUTS) - 1:
            extra = ("        at_frame 0 {\n            op_3077 3 &\n        }\n"
                     f"        at_frame 6 {{\n            move_sprite 0, -104, {banner_y}, 20\n        }}\n" + tag_out
                     + "        at_frame L3 {\n            fade_out 1\n        }\n")
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extra + sound_cues(i) + "    }")
    frees = "    free_player L1, 0\n    free_player L2, 0\n    free_ball 0\n    free_effect 0\n"
    frees += "".join(f"    free_effect {n}\n" for n in EFFECTS) + "    free_sprite 0\n"
    if block:
        frees += "    free_sprite 1\n"
    lines.append(frees + "    nameplate_destroy\n    op_304c\n}\n")
    return "\n".join(lines)


def save_scripts():
    store = Store()
    for code, text in ((ACT, act_script()), (BLOCK_ACT, act_script(block=True))):
        if code in store.codes():
            store.save(code, text)
        else:
            store.create(code, text)


# ---------------------------------------------------------------- name banner and list plate

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
# (glyphs, source hissatsu, ink columns of the banner, of the plate): ザ・ギャラクシー, ホーントレイン, ばくねつストーム
LETTERS = [("ザ・", 208, (6, 37), (9, 21.5)), ("ク", 208, (99, 116), (49, 58)), ("レ", 131, (87, 102), (46, 55)),
           ("ス", 262, (82, 101), (46, 55)), ("ト", 262, (103, 117), (55, 62))]
BANNER_GAPS, PLATE_GAPS = [5, 3, 3, 3], [1, 1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols) for _, src, _, cols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c208.png", banner_glyphs, BANNER_GAPS)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c208.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    mark = kit.cut_glyph(PLATES / "mbd_c00000145.png", {kit.PLATE_MARK}, 0, 112)
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000208.png", plate_glyphs, PLATE_GAPS, mark=mark)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = text.replace(previous, previous + entry) if previous in text else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry)
        meson.write_text(text)


# ---------------------------------------------------------------- hissatsu entry

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[145]
    entry = dict(template)
    entry.update({"id": SLOT, "name": NAME, "description": DESCRIPTION, "category": 7, "element": 4, "tpCost": 42,
                  "power": 65, "conditionIdx": 0, "partnerCount": 1, "partner1Param": 23, "partner1Value": 1,
                  "partner2Param": 0, "partner2Value": 0, "flags": 4, "growthType": 201,
                  "actCode": ACT, "actCodeAlt": BLOCK_ACT})
    commands[SLOT] = entry
    gouenji = next(p for p in doc["players"] if p.get("unitNo") == GOUENJI)
    index = next((i for i in range(4) if gouenji[f"learn{i}Command"] in (REPLACED, SLOT)), None)
    if index is None:
        raise ValueError("Gouenji no longer learns ばくねつストーム")
    gouenji[f"learn{index}Command"] = SLOT
    gouenji[f"learn{index}Level"] = 1
    return game.save(doc)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    args = parser.parse_args()
    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    written = add_hissatsu()
    build_name_images()
    kit.install_cue_bank(SOUND_BANK, list(SOUNDS.values()))
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, acts {ACT}/{BLOCK_ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
