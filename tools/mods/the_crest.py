#!/usr/bin/env python3
"""Mod recipe for ザ・クレスト (The Crest): a two-player 山 shoot. Gouenji and a partner meet a dropping ball with
simultaneous high kicks, the ball pulses with golden light, then flies at the goal behind a golden crest, leaving a
chemtrail from the point of impact. Usage: the_crest.py [--dry-run]; then `make mod`."""

import argparse
import math
import os
import struct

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


T_START, T_FINAL_STRIDE, T_PLANT, T_COCKED, T_SWING, T_CONTACT = 0.24, 0.78, 0.94, 1.02, 1.10, 1.26
PULSES = (T_CONTACT + .15, T_CONTACT + .36)
T_RELEASE = T_CONTACT + .52
T_SKID = T_RELEASE + 0.18
T_LAND = T_RELEASE + 0.36
CUTS = [
    ("00", 0, 24),
    ("01", 24, 66),
    ("02", 66, 90),
    ("03", 90, 120),
]
CUT_TIMES = [(nn, a / KF, b / KF) for nn, a, b in CUTS]
CUT_MAP = {nn: (a, b) for nn, a, b in CUT_TIMES}
FRAMES = CUTS[-1][2] + 1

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
    height = HIT[1] + 5.0 * ease_out(a / 2.20, 2.2)
    return [0.0, height, drive(T_RELEASE) + 170.0 * a + 17.0 * a * a]




def ball_track():
    spin, scale, angle = [], [], 0.0
    for f in range(FRAMES):
        t = f / KF
        if t < T_CONTACT:
            angle += 540 / KF
        elif t <= T_RELEASE:
            angle += 360 / KF
        else:
            angle += 2400 / KF
        spin.append(author.euler([angle % 360.0, 0, 0]))
        scale.append(kit.crest_ball_scale(t, T_CONTACT, T_RELEASE))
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
    (T_CONTACT + 0.10, {"waist": [-14, -14, 48], "chest": [-12, 16, 16], **arms((64, 42, 18), (-50, -10, 10))}),
    (T_RELEASE - 0.02, {"waist": [-20, -24, 54], "chest": [-16, 22, 18], **arms((70, 50, 16), (-56, -16, 12))}),
    (T_RELEASE + 0.08, {"waist": [-16, -48, 46], "chest": [-14, 20, 14], **arms((34, 62, 22), (-36, -30, 14))}),
    (T_RELEASE + 0.22, {"waist": [10, -28, 22], "chest": [8, 10, 8], **arms((44, 42, 40), (22, -26, 36))}),
    (T_LAND, {"waist": [44, -14, 8], "chest": [28, 6, 4], **arms((38, 56, 56), (34, -30, 50))}),
    (T_LAND + 0.24, {"waist": [28, -4, 2], "chest": [14, 14, 0], **arms((48, 30, 38), (40, -10, 38))}),
    (T_LAND + 0.50, {"waist": [8, 12, -4], "chest": [-2, 26, -2], **arms((58, 0, 24), (54, 18, 24))}),
    (T_LAND + 0.80, {"waist": [-6, 26, -8], "chest": [-12, 36, -4], **arms((64, -22, 18), (62, 34, 20))}),
    (CUT_TIMES[-1][2], {"waist": [-10, 30, -8], "chest": [-14, 40, -4], **arms((66, -26, 16), (64, 38, 18))}),
]
READY = {"waist": [8, 0, 0], "chest": [4, 0, 0], **arms((72, 8, 30), (72, 8, 30))}
RUN_LEAN = {"waist": [18, 0, 0], "chest": [6, 0, 0], **arms((68, 0, 85), (68, 0, 85))}
STEP = 0.2  # seconds per running step
# Ground contacts before the plant: (foot, contact, toe-off). Both stand until T_START, then two quick steps.
STANCES = [("plant", -0.6, T_START), ("kick", -0.6, 0.44), ("plant", 0.42, 0.56), ("kick", 0.64, T_FINAL_STRIDE)]
RUN_UP = 30.0
APPROACH = math.radians(35)


def waist_height(t):
    """Pelvis offset: sprint bob, deep load on plant, drive through strike, heavy recoil into low crouch and rise."""
    run = 0.0
    if t < T_FINAL_STRIDE:
        for _, contact, off in STANCES:
            if off - contact < 0.2:
                run += -1.5 * pulse(t, (contact + off) / 2, 0.07, 0.07)
    keys = [(0.0, -1.0), (T_START, -1.6), (T_FINAL_STRIDE, -0.6), (T_FINAL_STRIDE + 0.08, 0.2), (T_PLANT, -3.2),
            (T_COCKED, -3.6), (T_SWING, -3.8), (T_CONTACT, -0.9), (T_CONTACT + 0.12, -0.3), (T_RELEASE, 0.2),
            (T_RELEASE + 0.08, 0.8), (T_RELEASE + 0.22, -1.4), (T_LAND, -5.8), (T_LAND + 0.26, -4.4),
            (T_LAND + 0.56, -2.2), (T_LAND + 0.90, -1.2), (CUT_TIMES[-1][2], -1.0)]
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
    recoil = ease_out(span(t, T_RELEASE, T_LAND + 0.06), 2.0)
    kickback = [side * 5.0 * rig["scale"] * recoil, 0.0, -8.0 * rig["scale"] * recoil]
    return add3(add3(plant, kit.scale3(d, carry)), kickback)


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
    skid_plant = [plant_spot[0] + side * 5.6 * rig["scale"], 1.45, plant_spot[2] - 8.4 * rig["scale"]]
    land_spot = [side * (rig["x"] + 2.4 * rig["scale"]), 1.45, 0.6 - 4.4 * rig["scale"]]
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
        elif t <= T_RELEASE:
            pivot = 34 * smooth(span(t, T_COCKED, T_CONTACT))
            toes = 22 * smooth(span(t, T_CONTACT, 1.4))
            rise = 0.7 * rig["scale"] * toes / 22
            foot = author.mul3(author.euler([toes, side * pivot, 0]), kit.transpose(root_r))
            kit.place_foot(joints, plant, f, local(add3(plant_spot, [0.0, rise, 0.0])), foot_frame=foot)
        elif t <= T_LAND:
            u = ease_out(span(t, T_RELEASE, T_LAND), 2.0)
            spot = add3(lerp3(plant_spot, skid_plant, u), [0.0, 1.6 * rig["scale"] * math.sin(math.pi * u), 0.0])
            foot = author.mul3(author.euler([16 * (1 - u), side * lerp(34, 18, u), 0]), kit.transpose(root_r))
            kit.place_foot(joints, plant, f, local(spot), foot_frame=foot)
        else:
            foot = author.mul3(author.euler([0, side * 18, 0]), kit.transpose(root_r))
            kit.place_foot(joints, plant, f, local(skid_plant), foot_frame=foot)

        hip = hip_world(f)
        target, point, facing = None, 0.0, [0.0, 0.0, 1.0]
        if t < T_FINAL_STRIDE:
            target = gait("kick", t)
        elif t <= T_COCKED:
            u = span(t, T_FINAL_STRIDE, T_COCKED)
            cocked = swing_point(hip, side, 100, 0.5 * rig["leg"], -0.8)
            target = lerp3(stance_spot(0.64, T_FINAL_STRIDE, "kick"), cocked, ease_out(u, 2))
            point, facing = 36 * u, [-side * 0.35, 0.0, 1.0]
        elif t <= T_SWING:
            u = smooth(span(t, T_COCKED, T_SWING))
            target = swing_point(hip, side, lerp(100, 108, u), 0.5 * rig["leg"], lerp(-0.8, -0.2, u))
            point, facing = lerp(36, 46, u), [-side * 0.48, 0.0, 1.0]
        elif t <= T_CONTACT:
            u = span(t, T_SWING, T_CONTACT)
            angle = lerp(108, contact_angle, ease_in(u, 1.5))
            radius = lerp(0.5 * rig["leg"], reach, u ** 3.0)
            target = swing_point(hip, side, angle, radius, lerp(-0.2, HIT[1] + 0.3 - hip[1], u))
            point, facing = lerp(46, 66, u), [-side * 0.6, 0.0, 1.0]
        elif t <= T_RELEASE:
            tremble = 0.1 * math.sin(t * 85)
            target = [side * (3.0 - 0.3 * span(t, T_RELEASE - 0.2, T_RELEASE)), HIT[1] + 0.3 + tremble, drive(t) - 1.6]
            point, facing = 66, [-side * 0.5, 0.0, 1.0]
        elif t <= T_RELEASE + 0.14:
            u = ease_out(span(t, T_RELEASE, T_RELEASE + 0.14), 2)
            target = swing_point(hip, side, lerp(contact_angle, -58, u), reach * lerp(1.0, 0.96, u),
                                 lerp(HIT[1] + 0.3 - hip[1], 3.8, u))
            point, facing = 64, [-side * 0.3, 0.4, 1.0]
        elif t <= T_LAND:
            u = smooth(span(t, T_RELEASE + 0.14, T_LAND))
            start = swing_point(hip, side, -58, reach * 0.96, 3.8)
            target = add3(lerp3(start, land_spot, u), [0.0, 1.4 * math.sin(math.pi * u), 0.0])
            point = lerp(64, 0, u)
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

    bind = {n["name"]: n["r"] for n in body_nodes}
    for f in range(FRAMES):
        t = f / KF
        gaze = ball_path(min(t, T_RELEASE + 0.3)) if t < T_RELEASE + 0.5 else [0.0, 12.0, 180.0]
        joints["head"]["r"][f] = kit.blend_rotation(joints["head"]["r"][f], look_at(joints, f, gaze), 0.85)
        gust = (14.0 * smooth(span(t, T_START, T_PLANT))
                + 38.0 * pulse(t, T_CONTACT + 0.04, 0.08, 0.16)
                + 46.0 * pulse(t, T_RELEASE + 0.04, 0.06, 0.34))
        whip = gust + 8.0 * math.sin(t * 28.0) * (0.4 + 0.6 * smooth(span(t, T_CONTACT, T_LAND + 0.6)))
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(author.euler([0.0, 0.0, max(0.0, whip)]), bind["hair_buck"])
        for hname, hsign in (("hailL", 1.0), ("hairR", -1.0)):
            if hname in joints:
                joints[hname]["r"][f] = author.mul3(author.euler([0.0, 0.0, hsign * 0.35 * max(0.0, whip)]), bind[hname])
        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(author.euler([0.0, 4.0 * math.sin(t * 18.0), max(4.0, whip * 1.15)]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(author.euler([0.0, 3.0 * math.sin(t * 18.0 - 0.8), max(0.0, whip * 0.65)]), bind["mant2"])
    return [joints[node["name"]] for node in body_nodes]


def player_nsbca(body_nodes):
    tracks = [player_track(body_nodes, False), player_track(body_nodes, True)]
    return author.build_nsbca("pcm", 2 * FRAMES, [{"t": a["t"] + b["t"], "r": a["r"] + b["r"]} for a, b in zip(*tracks)])


# ---------------------------------------------------------------- camera

def ease_in_out(u):
    return 0.5 - 0.5 * math.cos(math.pi * kit.clamp01(u))


def camera_at(cut_nn, f):
    t = f / KF
    debug = os.environ.get("CREST_CAMERA")
    if debug:
        return [float(v) for v in debug.split(",")], [0.0, 10.0, 0.0]
    b = ball_path(t)
    a, c_end = CUT_MAP[cut_nn]
    u = span(t, a, c_end)
    if cut_nn == "00":
        return [12.0 - 16.0 * u, 5.5 + 1.5 * u, 78.0 - 14.0 * ease_out(u, 2)], [0.0, lerp(20.0, 12.0, smooth(u)), -8.0 + 6.0 * u]
    if cut_nn == "01":
        push = ease_in(span(t, a, T_CONTACT), 1.6)
        punch = pulse(t, T_CONTACT + 0.03, 0.03, 0.14)
        drift = smooth(span(t, T_CONTACT, T_RELEASE))
        recoil = ease_out(span(t, T_RELEASE, c_end), 2.0)
        e1, l1 = kit.shake_dual(f, k(T_CONTACT), 4.0, 2.8, decay=2.4, length=8)
        e2, l2 = kit.shake_dual(f, k(T_RELEASE), 4.6, 3.2, decay=2.5, length=8)
        je, jl = add3(e1, e2), add3(l1, l2)
        angle = math.radians(-58.0 + 48.0 * push + 14.0 * drift + 16.0 * recoil)
        radius = 74.0 - 20.0 * push - 6.0 * punch + 5.0 * drift + 24.0 * recoil
        eye = [radius * math.sin(angle) + je[0], 4.2 + 2.2 * push - 1.2 * recoil + je[1], radius * math.cos(angle) + je[2]]
        look = [jl[0], 11.0 - 2.0 * recoil + jl[1], drive(min(t, T_RELEASE)) * 0.8 + 14.0 * recoil + jl[2]]
        return eye, look
    if cut_nn == "02":
        b0 = ball_path(a)
        chase_z = b0[2] + (b[2] - b0[2]) * 0.44
        je, jl = kit.shake_dual(f, CUTS[2][1], 3.2, 2.2, decay=2.2, length=7)
        eye = [lerp(-78.0, -28.0, u) + je[0], b[1] + lerp(-5.0, 6.0, u) + je[1], chase_z + lerp(58.0, 18.0, u) + je[2]]
        look = [jl[0], b[1] + 0.8 + jl[1], b[2] - 8.0 + jl[2]]
        return eye, look
    b0 = ball_path(a)
    chase_z = b0[2] + (b[2] - b0[2]) * 0.82
    je, jl = kit.shake_dual(f, CUTS[3][1], 3.0, 2.0, decay=2.2, length=7)
    eye = [lerp(56.0, 20.0, u) + je[0], b[1] + lerp(16.0, 4.0, u) + je[1], chase_z - lerp(52.0, 22.0, u) + je[2]]
    look = [jl[0], b[1] + 0.5 + jl[1], b[2] + 12.0 + jl[2]]
    return eye, look


def camera_roll(cut_nn, f):
    t = f / KF
    a, c_end = CUT_MAP[cut_nn]
    u = smooth(span(t, a, c_end))
    if cut_nn == "00":
        return lerp(-4.0, 6.0, u)
    if cut_nn == "01":
        if t < T_CONTACT:
            return lerp(14.0, -20.0, ease_in(span(t, a, T_CONTACT), 1.5))
        if t < T_RELEASE:
            return lerp(-20.0, -14.0, span(t, T_CONTACT, T_RELEASE))
        return lerp(-14.0, 16.0, ease_out(span(t, T_RELEASE, c_end), 1.8))
    if cut_nn == "02":
        return lerp(-18.0, 8.0, u)
    return lerp(16.0, -6.0, u)


def primary_eye(f):
    for nn, s, e in CUTS:
        if s <= f < e:
            return camera_at(nn, f)[0]
    return camera_at(CUTS[-1][0], f)[0]


# ---------------------------------------------------------------- effects

STRIKE, CREST, TRAIL = 1, 2, 3  # effect pacs eff<act*100+n>
EFFECTS = (STRIKE, CREST, TRAIL)
HIDDEN = [0.0, 0.0, 0.0]
GOLD_TINT = (1.0, 0.84, 0.48)


def square(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size / 2
    return [[((-h, -h, 0), (0, 1), colour), ((h, -h, 0), (1, 1), colour), ((h, h, 0), (1, 0), colour), ((-h, h, 0), (0, 0), colour)]]


def strip(colour):
    """Unit strip along +Y for ribbons: x -0.5..0.5, y 0..1."""
    return [[((-0.5, 0, 0), (0, 1), colour), ((0.5, 0, 0), (1, 1), colour), ((0.5, 1, 0), (1, 0), colour), ((-0.5, 1, 0), (0, 0), colour)]]


def shield_mesh(width=13.6, height=11.0, columns=10, rows=9, bulge=4.2):
    """The crest: a wide, rounded aerodynamic dome wrapping the front of the ball, facing +Z."""
    def vertex(i, j):
        u, v = i / columns, j / rows
        nx, ny = 2 * u - 1, 1 - 2 * v
        x, y = nx * (width / 2), ny * (height / 2)
        r2 = min(1.35, nx * nx + ny * ny)
        z = bulge * (1.0 - 0.72 * r2)
        return (x, y, z), (u, v), (1.0, 1.0, 1.0)
    return [[vertex(i, j + 1), vertex(i + 1, j + 1), vertex(i + 1, j), vertex(i, j)] for j in range(rows) for i in range(columns)]


class Part:
    def __init__(self, name, texture, polygons, poly_id, scroll_v=0.0, **material):
        self.name, self.texture, self.polygons, self.poly_id = name, texture, polygons, poly_id
        self.scroll_v, self.material = scroll_v, material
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
    dusts = [Part(f"dust{i}", "crest_dust", square(), 19 + i % 2) for i in range(8)]
    motes = [Part(f"mote{i}", "crest_spark", square(1.0, GOLD_TINT), 21) for i in range(14)]
    core, rays_a, rays_b = parts[:3]
    plant_x, skid_x, land_x = 15.9, 21.5, 16.2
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
            start, x, z = ((T_PLANT, plant_x, 0.6), (T_CONTACT, plant_x, 0.6),
                           (T_SKID, skid_x, -9.2), (T_LAND, land_x, -3.2))[i // 2]
            if start <= t <= start + 0.50:
                u = span(t, start, start + 0.50)
                drift = -4.0 * u if start in (T_SKID, T_LAND) else 0.0
                position = [side * (x + 3.4 * u), 1.6 + 4.2 * ease_out(u, 2), z + drift]
                size = lerp(4.5, 16 if start in (T_CONTACT, T_SKID) else 13, ease_out(u, 2))
                part.billboard(f, position, eye, size, 26 * (1 - u) ** 1.3, 70 * u * side)
        if T_CONTACT + 0.05 <= t <= T_RELEASE:
            for i, part in enumerate(motes):
                cycle = 0.42 + 0.06 * (i % 3)
                age = ((t - T_CONTACT) / cycle + i / len(motes)) % 1.0
                angle = i * 2.39996 + 2.2 * age
                radius = (15 + 5 * math.sin(i * 1.3)) * (1 - age) ** 1.4 + 1.5
                offset = add3(kit.scale3(right, math.cos(angle) * radius), kit.scale3(up, math.sin(angle) * radius))
                twinkle = 0.7 + 0.3 * math.sin(t * 40 + i)
                part.billboard(f, add3(b, offset), eye, (1.4 + 1.8 * (1 - age)) * twinkle, 31 * math.sin(math.pi * age), 200 * t)
    return parts + sparks + dusts + motes


def crest_frame(t):
    direction = travel(t)
    return add3(ball_path(t), kit.scale3(direction, 1.8)), kit.aim(direction), direction


def crest_effect(eyes):
    shield = Part("shield", "crest_shield", shield_mesh(), 30)
    halo = Part("halo", "crest_glow", square(16.0, GOLD_TINT), 31)
    aura = Part("aura", "crest_glow", square(1.0, GOLD_TINT), 32)
    rings = [Part(f"form{i}", "crest_ring", square(), 33 + i) for i in range(2)]
    glints = [Part(f"glint{i}", "crest_spark", square(), 35) for i in range(2)]
    shed = [Part(f"shed{i}", "crest_spark", square(1.0, GOLD_TINT), 36) for i in range(16)]
    grow_keys = [(T_RELEASE, 0.0), (T_RELEASE + 0.04, 0.85), (T_RELEASE + 0.08, 1.28), (T_RELEASE + 0.16, 0.94),
                 (T_RELEASE + 0.24, 1.0)]
    grow = author.track([(k(a), v) for a, v in grow_keys], FRAMES, ease=lambda u: u)
    cycle = 0.45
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
            age = ((t - T_RELEASE) / cycle + i / len(shed)) % 1.0
            born = t - age * cycle
            if born < T_RELEASE + 0.08:
                continue
            spawn_position, spawn_rotation, _ = crest_frame(born)
            a = math.radians(i * 137.5)
            rim = add3(spawn_position, kit.apply3([4.2 * math.cos(a), 4.6 * math.sin(a), -1.0], spawn_rotation))
            drift = kit.scale3(kit.unit(sub3(rim, spawn_position)), 7.0 * ease_out(age, 2))
            twinkle = max(0.25, math.sin(t * 30 + i * 1.7)) ** 2
            part.billboard(f, add3(rim, drift), eye, (1.8 + 2.4 * (1 - age)) * twinkle, 31 * (1 - age) ** 0.7, 300 * t + i * 40)
    return [shield, halo, aura] + rings + glints + shed


TRAIL_MESH_LENGTH = 240.0
TRAIL_NOSE_LENGTH = 4.0
IMPACT_PUFFS = 3
WAKE_PUFFS = 9
WHITE_GOLD = (1.0, 0.99, 0.90)
WARM_GOLD = (1.0, 0.90, 0.56)


def trail_width_profile(u, w0, w_mid, w1, rise=0.14, tail=0.72):
    if u <= rise:
        return lerp(w0, w_mid, ease_out(u / rise, 1.8))
    if u >= tail:
        return lerp(w_mid, w1, ((u - tail) / (1.0 - tail)) ** 1.4)
    return w_mid


def beam_column_polygons(w0, w_mid, w1, length, v_rep, planes=3, angle_offset=0.0, segs=12,
                         w_amp=0.5, w_freq=2.4, col_head=WHITE_GOLD, col_tail=WARM_GOLD):
    """Volumetric multi-plane energy column along -Z with dense near-ball segmentation."""
    us = [(i / segs) ** 1.5 for i in range(segs + 1)]
    pts = [
        (w_amp * math.sin(w_freq * u * math.pi) * math.sin(math.pi * u),
         w_amp * 0.7 * math.cos(w_freq * 0.9 * u * math.pi) * math.sin(math.pi * u),
         -u * length)
        for u in us
    ]
    ws = [trail_width_profile(u, w0, w_mid, w1) for u in us]
    cols = [tuple(lerp(a, b, u ** 1.3) for a, b in zip(col_head, col_tail)) for u in us]
    polys = []
    for k_p in range(planes):
        ang = angle_offset + math.pi * k_p / planes
        n = (math.cos(ang), math.sin(ang), 0.0)
        for i in range(segs):
            p0, p1 = pts[i], pts[i + 1]
            v0, v1 = us[i] * v_rep, us[i + 1] * v_rep
            h0, h1 = ws[i] * 0.5, ws[i + 1] * 0.5
            c0, c1 = cols[i], cols[i + 1]
            a0, b0 = add3(p0, kit.scale3(n, -h0)), add3(p0, kit.scale3(n, h0))
            a1, b1 = add3(p1, kit.scale3(n, -h1)), add3(p1, kit.scale3(n, h1))
            polys.append([(a0, (0.0, v0), c0), (b0, (1.0, v0), c0), (b1, (1.0, v1), c1), (a1, (0.0, v1), c1)])
    return polys


def helix_stream_polygons(specs, length, segs=12):
    """Thick crossed-plane 3D spiraling energy ribbons along -Z."""
    us = [(i / segs) ** 1.5 for i in range(segs + 1)]
    polys = []
    for (ang0, r0, r_mid, r1, turns, w_amp, w_freq, w0, w_mid, w1, v_rep, col_head, col_tail) in specs:
        pts, ws, cols = [], [], []
        for u in us:
            rad = trail_width_profile(u, r0, r_mid, r1, rise=0.22, tail=0.72)
            rad += w_amp * math.sin(w_freq * u * math.pi + ang0) * math.sin(math.pi * u)
            ang = ang0 + turns * 2.0 * math.pi * u
            pts.append((rad * math.cos(ang), rad * math.sin(ang), -u * length))
            ws.append(trail_width_profile(u, w0, w_mid, w1, rise=0.16, tail=0.74))
            cols.append(tuple(lerp(a, b, u ** 1.3) for a, b in zip(col_head, col_tail)))
        for i in range(segs):
            p0, p1 = pts[i], pts[i + 1]
            v0, v1 = us[i] * v_rep, us[i + 1] * v_rep
            tangent = kit.unit(sub3(p1, p0))
            ref = [0.0, 1.0, 0.0] if abs(tangent[1]) < 0.9 else [1.0, 0.0, 0.0]
            n1 = kit.unit(kit.cross(tangent, ref))
            n2 = kit.unit(kit.cross(tangent, n1))
            h0, h1 = ws[i] * 0.5, ws[i + 1] * 0.5
            c0, c1 = cols[i], cols[i + 1]
            for n in (n1, n2):
                a0, b0 = add3(p0, kit.scale3(n, -h0)), add3(p0, kit.scale3(n, h0))
                a1, b1 = add3(p1, kit.scale3(n, -h1)), add3(p1, kit.scale3(n, h1))
                polys.append([(a0, (0.0, v0), c0), (b0, (1.0, v0), c0), (b1, (1.0, v1), c1), (a1, (0.0, v1), c1)])
    return polys


def round_trail_nose(polygons):
    def vertex(edge, angle):
        (x, y, z), (u, v), colour = edge
        radius = math.cos(angle)
        advance = TRAIL_NOSE_LENGTH * math.sin(angle)
        return (x * radius, y * radius, z * radius + advance), (u, v - advance / 48), colour

    nose = []
    for left, right, _, _ in polygons:
        if left[1][1] != 0:
            continue
        a, b = left, right
        for angle in (math.pi / 6, math.pi / 3, math.radians(80)):
            front_a, front_b = vertex(left, angle), vertex(right, angle)
            nose.append([front_a, front_b, b, a])
            a, b = front_a, front_b
    return nose + polygons


def trail_effect(eyes):
    outer_beam = Part("outer_beam", "crest_mantle",
                      beam_column_polygons(7.2, 14.4, 6.4, TRAIL_MESH_LENGTH, v_rep=5.0, planes=3,
                                           angle_offset=math.pi / 6, segs=12, w_amp=0.55, w_freq=2.2,
                                           col_head=(1.0, 0.95, 0.72), col_tail=(1.0, 0.82, 0.42)),
                      40, scroll_v=-3.2, repeat=(False, True))
    surge_specs = [
        (math.radians(a), 2.6, 5.1, 2.2, 0.65, 1.0, 3.2, 3.2, 5.4, 2.1, 5.5, (1.0, 0.95, 0.70), (1.0, 0.84, 0.44))
        for a in (45, 135, 225, 315)
    ]
    surge_flares = Part("surge_flares", "crest_vapour", helix_stream_polygons(surge_specs, TRAIL_MESH_LENGTH, segs=10),
                        41, scroll_v=-5.4, repeat=(False, True))
    helix_b_specs = [
        (math.radians(a), 2.2, 4.6, 2.7, -2.1, 0.65, 2.8, 3.8, 6.4, 3.2, 5.0, (1.0, 0.92, 0.60), (1.0, 0.80, 0.38))
        for a in (90, 270)
    ]
    helix_b = Part("helix_b", "crest_vapour", helix_stream_polygons(helix_b_specs, TRAIL_MESH_LENGTH, segs=12),
                   42, scroll_v=-2.9, repeat=(False, True))
    helix_a_specs = [
        (math.radians(a), 1.9, 4.2, 2.4, 2.4, 0.55, 2.6, 4.0, 6.8, 3.5, 5.0, WHITE_GOLD, (1.0, 0.90, 0.56))
        for a in (0, 180)
    ]
    helix_a = Part("helix_a", "crest_vapour", helix_stream_polygons(helix_a_specs, TRAIL_MESH_LENGTH, segs=12),
                   43, scroll_v=-3.9, repeat=(False, True))
    core_beam = Part("core_beam", "crest_beam",
                     beam_column_polygons(5.2, 10.2, 4.2, TRAIL_MESH_LENGTH, v_rep=5.0, planes=3,
                                          angle_offset=0.0, segs=12, w_amp=0.35, w_freq=2.6,
                                          col_head=(1.0, 1.0, 0.96), col_tail=(1.0, 0.96, 0.80)),
                     44, scroll_v=-4.5, repeat=(False, True))
    beams = [outer_beam, surge_flares, helix_b, helix_a, core_beam]
    for beam in beams:
        beam.polygons = round_trail_nose(beam.polygons)

    impact = [Part(f"imp{i}", "crest_plume", square(1.0, GOLD_TINT if i == 0 else (1.0, 0.96, 0.88)), 46 + i)
              for i in range(IMPACT_PUFFS)]
    wake = [Part(f"wake{i}", "crest_plume", square(1.0, (1.0, 0.97, 0.90) if i % 3 == 0 else (0.96, 0.97, 1.0)),
                 49 + i % 6) for i in range(WAKE_PUFFS)]
    origin = ball_path(T_RELEASE)
    for f in range(k(T_RELEASE) + 1, FRAMES):
        t = f / KF
        eye = eyes[f]
        b = ball_path(t)
        direction = travel(t)
        across = kit.unit(kit.cross([0.0, 1.0, 0.0], direction))
        lift = kit.cross(direction, across)
        appear = span(t, T_RELEASE, T_RELEASE + 0.04)

        chord = sub3(b, origin)
        dist = math.sqrt(kit.dot(chord, chord))
        if dist >= 0.5:
            chord_dir = kit.unit(chord)
            blend = smooth(span(dist, TRAIL_MESH_LENGTH, TRAIL_MESH_LENGTH + 80.0))
            axis_dir = kit.unit(lerp3(chord_dir, direction, blend))
            rot_base = kit.aim(axis_dir)
            len_s = min(1.0, dist / (TRAIL_MESH_LENGTH + TRAIL_NOSE_LENGTH))
            head = sub3(b, kit.scale3(axis_dir, TRAIL_NOSE_LENGTH * len_s))
            dt = t - T_RELEASE
            rad_s = lerp(0.46, 1.0, ease_out(span(t, T_RELEASE, T_RELEASE + 0.24), 1.8)) + 0.04 * math.sin(t * 32)
            vis = smooth(span(t, T_RELEASE, T_RELEASE + 0.06))

            r_outer = author.mul3(author.euler([0, 0, -52.0 * dt]), rot_base)
            outer_beam.show(f, head, r_outer, [rad_s, rad_s, len_s], 17 * vis)

            r_surge = author.mul3(author.euler([0, 0, 44.0 * dt]), rot_base)
            surge_flares.show(f, head, r_surge, [rad_s * 1.02, rad_s * 1.02, len_s * 0.98], 15 * vis)

            r_hb = author.mul3(author.euler([0, 0, -118.0 * dt]), rot_base)
            helix_b.show(f, head, r_hb, [rad_s, rad_s, len_s], 18 * vis)

            r_ha = author.mul3(author.euler([0, 0, 148.0 * dt]), rot_base)
            helix_a.show(f, head, r_ha, [rad_s, rad_s, len_s], 20 * vis)

            r_core = author.mul3(author.euler([0, 0, 108.0 * dt]), rot_base)
            core_beam.show(f, head, r_core, [rad_s, rad_s, len_s], 22 * vis)

        age_hit = t - T_RELEASE
        for i, part in enumerate(impact):
            u = span(age_hit, 0.0, 1.5)
            a = math.radians(i * 120 + 25)
            spread = 3.0 + 9.0 * ease_out(u, 2.2)
            pos = add3(origin, [math.cos(a) * spread, math.sin(a) * spread * 0.6 + 1.0 * u, 3.0 * i + 4.0 * ease_out(u, 2)])
            twinkle = 0.65 + 0.35 * math.sin(t * 28 + i * 2.1)
            size = lerp(10.0, 20.0 + 3.0 * (i % 2), ease_out(u, 2.0)) * twinkle
            part.billboard(f, pos, eye, size, 24 * (1 - 0.72 * u) * appear, (90 if i % 2 else -90) * age_hit + i * 45)

        cycle = 0.95
        for i, part in enumerate(wake):
            age = ((t - T_RELEASE) / cycle + i / WAKE_PUFFS) % 1.0
            born = t - age * cycle
            if born < T_RELEASE + 0.01:
                continue
            bp = ball_path(born)
            a = i * 2.39996 + 2.2 * age
            drift = 3.4 + 8.0 * ease_out(age, 1.8)
            offset = add3(kit.scale3(across, math.cos(a) * drift), kit.scale3(lift, math.sin(a) * drift * 0.85))
            pos = add3(bp, offset)
            twinkle = 0.55 + 0.45 * abs(math.sin(t * 24 + i * 1.9))
            size = lerp(7.5, 16.5 + 3.5 * (i % 3), ease_out(age, 1.6)) * twinkle
            alpha = 25 * smooth(span(age, 0.0, 0.06)) * (1 - 0.68 * age)
            part.billboard(f, pos, eye, size, alpha, (140 if i % 2 else -140) * age + i * 37)
    return beams + impact + wake


def effect_files(code, parts):
    from effects import nsbma, nsbta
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
    ta_mats = []
    for p in parts:
        if p.scroll_v != 0.0:
            data = [round((p.scroll_v * (f / KF)) * 4096) for f in range(FRAMES)]
            ta_mats.append({
                "name": p.name,
                "scaleS": {"last": FRAMES, "flags": 48, "const": 4096},
                "scaleT": {"last": FRAMES, "flags": 48, "const": 4096},
                "rotation": {"last": FRAMES, "flags": 32, "const": 0x10000000},
                "transS": {"last": FRAMES, "flags": 48, "const": 0},
                "transT": {"last": FRAMES, "flags": 0, "data": data},
            })
    uv_anim = (nsbta.encode({"format": "nsbta", "version": 1,
                             "anims": [{"name": name, "frames": FRAMES, "flag": 1, "mode": 3, "materials": ta_mats}]})
               if ta_mats else b"")
    return model, motion, fades, uv_anim


def build_effect_pacs():
    eyes = [primary_eye(f) for f in range(FRAMES)]
    builders = {STRIKE: lambda: strike_effect(eyes), CREST: lambda: crest_effect(eyes), TRAIL: lambda: trail_effect(eyes)}
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        model, motion, fades, uv_anim = effect_files(code, builder())
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", clips("ef")), ("03.nsbca", motion),
                            ("04.nsbma", fades), slot5, ("06.bin", b"")])
        entries.append({"code": code, "file": pac.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- pacs

def clips(suffix, camera=False):
    """Clip ranges per cut. Object motions are indexed by keyed frame; the camera motion holds only the cuts' own
    frames, each followed by one padding frame (see kit.camera_nsbca)."""
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)
    ranges, at = [], 0
    for nn, start, end in CUTS:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, SPEED)


def player_clips():
    ranges = []
    for slot, offset in (("s0", 0), ("s1", FRAMES)):
        ranges += [(f"{nn}_at_{slot}", start + offset, end + offset) for nn, start, end in CUTS]
    return kit.clip_table(ranges, SPEED)


def camera_motion(rig_nodes):
    shots = []
    for nn, start, end in CUTS:
        cut = [(*camera_at(nn, f), math.radians(camera_roll(nn, f))) for f in range(start, end)]
        (eye, target, roll), (eye0, target0, _) = cut[-1], cut[-2] if len(cut) > 1 else cut[-1]
        cut.append((add3(eye, sub3(eye, eye0)), add3(target, sub3(target, target0)), roll))
        shots.extend(cut)
    frames = len(shots)
    joints = []
    for node in rig_nodes:
        if node["name"] == "eye":
            t = [eye for eye, _, _ in shots]
        elif node["name"] == "lookat":
            t = [target for _, target, _ in shots]
        elif node["name"] == "roll":
            t = [[math.sin(a), math.cos(a), 0.0] for _, _, a in shots]
        else:
            t = [node["t"]] * frames
        joints.append({"t": t, "r": [node["r"]] * frames})
    data = author.build_nsbca("cmr", frames, joints)
    if frames != sum(end - start + 1 for _, start, end in CUTS):
        raise ValueError(f"camera motion has {frames} frames, its clip table expects a different count")
    return data


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    kit.write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()),
                            ("01.nsbca", camera_motion(rig_nodes)),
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
SOUND_FADES = {"swish": 0.10, "strike": 0.18, "pulse": 0.18, "release": 0.18, "crest": 0.16, "rush": 0.16, "land": 0.0}
CUES = [(T_PLANT, "land"), (T_SWING + 0.02, "swish"), (T_CONTACT, "strike"), *[(p, "pulse") for p in PULSES],
        (T_RELEASE, "release"), (T_RELEASE + 0.06, "crest"), (T_RELEASE + 0.14, "rush"),
        (CUT_TIMES[2][1] + 0.04, "crest"), (CUT_TIMES[3][1] + 0.06, "rush")]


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

@kit.gate_draws
def act_script(block=False):
    banner_y = 135 if block else 162
    tag_setup = ('    load_sprite 1, "mbv_c004"\n    set_sprite_pos 1, 256, 157\n    show_sprite 1, 1\n' if block else "")
    tag_in = "        at_frame 10 {\n            move_sprite 1, 48, 157, 10\n        }\n" if block else ""
    tag_out = "        at_frame 6 {\n            move_sprite 1, -160, 157, 20\n        }\n" if block else ""
    last = CUTS[-1][0]
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L4, op_400b()
    set &L2, op_408b(L1, {SLOT}, 0)
    fade_out 1
    op_304a {ACT}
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
    set &L3, sub(op_4005("{last}_cm"), 14)
    fade_in 1 &"""]
    for i, (nn, _, _) in enumerate(CUTS):
        if i < len(CUTS) - 1:
            body = [f'            play_player_clip L1, 0, "{nn}_at_s0" &',
                    f'            play_player_clip L2, 0, "{nn}_at_s1" &',
                    f'            play_ball_clip 0, "{nn}_bl" &']
        else:
            body = ["            op_3083 L1, 0, 0 &",
                    "            op_3083 L2, 0, 0 &",
                    "            set_player_pos L1, 0, 0.0, -500.0, 0.0 &",
                    "            set_player_pos L2, 0, 0.0, -500.0, 0.0 &",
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
    commands = game.load_commands()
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
    return game.save_commands(commands)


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
    kit.install_cue_bank(SOUND_BANK, list(SOUNDS.values()), fades=[SOUND_FADES[k] for k in SOUNDS], raise_poly=True)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, acts {ACT}/{BLOCK_ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
