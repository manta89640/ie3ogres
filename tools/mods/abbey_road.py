#!/usr/bin/env python3
"""Build アビイ・ロード (Abbey Road), a three-player Forest dribble.

Run .venv/bin/python tools/mods/abbey_road.py to install the move.
Use --refresh to update motion, effects, sound and script on an existing install.
"""

import argparse
import math

import abbey_road_art as art
import hissatsu_kit as kit
import teach_move as teach
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    ease_out,
    lerp,
    lerp3,
    pulse,
    smooth,
    span,
    sub3,
)

from actscript.store import Store  # noqa: E402
from effects import nsbma, nsbta  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author, effectmodel  # noqa: E402

SLOT = 485
ACT = 109810
NAME = "アビイ・ロード"
DESCRIPTION = "[林/はやし]\u3000ＴＰ３６\u3000３[人/にん]\nオフェンス[技/わざ]"
DEFAULT_PLAYER = 3088  # ポール・アップルトン (Knights of Queen Forest MF)
SOUND_BANK = "3D_9810"

KF = 30
SPRINT_SPEED = 0.625
WALK_SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


T_CUT0 = 16 / KF
T_AURA = 19 / KF
T_CUT1 = 40 / KF
STEP_FRAMES = 12
RUN_CONTACTS = (4, 11, 18, 25, 32, 38, 44, 50, 56, 62, 68, 74)
BRAKE_CONTACTS = (82, 86, 90, 95, 101, 108, 116, 125, 136)
CONTACTS = RUN_CONTACTS + BRAKE_CONTACTS
TOUCH_PHASE = 2 / 3
T_AURA_HIT = 62 / KF
T_CUT1B = (k(T_AURA_HIT) - 9) / KF
T_L4_LAND = T_AURA_HIT + 19 / KF
T_BRAKE = (RUN_CONTACTS[-1] + 2) / KF
T_ZEBRA = BRAKE_CONTACTS[1] / KF
T_WALK = (BRAKE_CONTACTS[-1] - STEP_FRAMES) / KF
T_CUT2 = T_L4_LAND + 2 / KF
T_CUT3 = 120 / KF
T_HOLD_A = BRAKE_CONTACTS[-1] / KF
T_HOLD_B = T_HOLD_A + 20 / KF
EXIT_FRAMES = 12
EXIT_STEPS = 3
T_END = T_HOLD_B + (EXIT_STEPS * EXIT_FRAMES) / KF

CUT_TIMES = [
    ("00", T_CUT0, T_CUT1),
    ("01", T_CUT1, T_CUT1B),
    ("02", T_CUT1B, T_CUT2),
    ("03", T_CUT2, T_CUT3),
    ("04", T_CUT3, T_HOLD_B),
    ("05", T_HOLD_B, T_END),
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2] + 2

WALKER_SPACING = 15.8
CROSSING_Z_CENTER = 12.0
Z_ICONIC_L1 = CROSSING_Z_CENTER + WALKER_SPACING
STEP_LENGTH = 9.6


def lead_walk_z(t):
    if t < T_HOLD_A:
        remaining = (T_HOLD_A - t) * KF / STEP_FRAMES
        weight_shift = smooth(span(t, T_WALK, T_HOLD_A))
        remaining -= 0.28 * weight_shift * math.sin(2 * math.pi * remaining) / (2 * math.pi)
        return Z_ICONIC_L1 - STEP_LENGTH * remaining * (1 - max(0, 1 - remaining / 0.32) ** 2)
    if t <= T_HOLD_B:
        return Z_ICONIC_L1
    beat = (t - T_HOLD_B) * KF / EXIT_FRAMES
    return Z_ICONIC_L1 + STEP_LENGTH * beat * (1 - max(0, 1 - beat / 0.4) ** 2)


def sprint_phase(f):
    hit = RUN_CONTACTS.index(k(T_AURA_HIT))
    for step, (start, end) in enumerate(zip(CONTACTS, CONTACTS[1:])):
        if f <= end:
            # Land each touch on a whole key, even as the stride time changes.
            touch = start + round((end - start) * TOUCH_PHASE)
            if f <= touch:
                return step - hit + TOUCH_PHASE * (f - start) / (touch - start)
            return step - hit + lerp(TOUCH_PHASE, 1, (f - touch) / (end - touch))
    return len(CONTACTS) - 1 - hit


def lead_z(t):
    if t >= T_WALK:
        return lead_walk_z(t)
    f = t * KF
    # Shed speed fastest on the first plants, easing into the walking cadence.
    braking = k(T_WALK) - k(T_BRAKE)
    if t >= T_BRAKE:
        remaining = (k(T_WALK) - f) ** 3 / (3 * braking ** 2)
    else:
        remaining = k(T_BRAKE) - f + braking / 3
    ramp = k(T_CUT1) - k(T_AURA)
    charging = min(ramp, max(0, k(T_CUT1) - f))
    before_burst = max(0, k(T_AURA) - f) + charging ** 2 / (2 * ramp)
    return lead_walk_z(t) - 2.80 * remaining + 0.65 * before_burst


L4_START_Z = lead_z(T_AURA_HIT) + 8.0
L4_START = (-4.5, 0.0, L4_START_Z)
L4_ROADSIDE = (-52.0, 0.0, L4_START_Z + 11.0)


def walker_position(slot_idx, t):
    f = t * KF
    spread = smooth(span(f, 24, 55))
    regroup = smooth(span(t, T_AURA_HIT, T_WALK - 0.8))
    cut = 3 * pulse(f, 15, 16, 18) - 4 * pulse(f, 47, 15, 14) + 4 * pulse(f, 67, 14, 22)
    x = (cut, lerp(-2, -11, spread), lerp(-9, 11, spread))[slot_idx] * (1 - regroup)
    gap = lerp(slot_idx * WALKER_SPACING, (0, 13, 16)[slot_idx], smooth(span(f, 35, 57)) * (1 - regroup))
    return x, lead_z(t) - gap


def _init_joints(body_nodes):
    joints = {}
    for node in body_nodes:
        joints[node["name"]] = {
            "t": [list(node["t"]) for _ in range(FRAMES)],
            "r": [list(node["r"]) for _ in range(FRAMES)],
        }
    return joints


def _apply_pose(joints, f, pose):
    for jname, angs in pose.items():
        if jname in joints:
            joints[jname]["r"][f] = author.euler(angs)


def _lerp_pose(a, b, u):
    keys = set(a) | set(b)
    return {k: lerp3(a.get(k, [0.0, 0.0, 0.0]), b.get(k, [0.0, 0.0, 0.0]), u) for k in keys}


POISE_STAND = {
    "waist": [2.0, 0.0, 0.0],
    "chest": [-1.0, 0.0, 0.0],
    "head":  [-3.0, 0.0, 0.0],
    "arm1L": [2.0, -4.0, -78.0],
    "arm2L": [0.0, -12.0, 0.0],
    "arm3L": [0.0, 0.0, 0.0],
    "arm1R": [2.0, 4.0, 78.0],
    "arm2R": [0.0, 12.0, 0.0],
    "arm3R": [0.0, 0.0, 0.0],
    "leg1L": [0.0, 0.0, 0.0],
    "leg2L": [0.0, 0.0, 0.0],
    "leg3L": [0.0, 0.0, 0.0],
    "leg1R": [0.0, 0.0, 0.0],
    "leg2R": [0.0, 0.0, 0.0],
    "leg3R": [0.0, 0.0, 0.0],
}


def foot_target(phase, step, length, ankle_y, hip_x, weight, brake=None):
    # Stance subtracts the root travel. The other boot stays high until the last four keys.
    swing = phase >= 1
    u = phase - int(swing)
    half = 0.5 * step
    if swing:
        lift = smooth(span(u, 0.0, 0.56)) * (1 - smooth(span(u, 0.73, 1.0)))
        sweep = smooth(span(u, 0.14, 0.94))
        z = lerp(-half, half, sweep)
        if brake:
            z = lerp(brake["back"], brake["forward"], sweep)
        pitch = lerp(20, -12, sweep) + 21 * weight * pulse(u, 0.32, 0.32, 0.36)
        rise = lerp(0.75, 0.18, sweep) + length * lerp(0.19 * math.sin(math.pi * u), 0.44 * lift, weight)
        if brake:
            carry = brake["carry"]
            pitch += 28 * carry
            rise += length * carry * 0.58
            z -= length * carry * 0.18
    else:
        z = half - step * u
        if brake:
            hip_x += brake["lateral"]
            z = brake["support"]
            u = brake["roll"]
        heel = 1 - smooth(span(u, 0, 0.20))
        toe = smooth(span(u, 0.73, 1))
        pitch = 20 * toe - 12 * heel
        rise = 0.75 * toe + 0.18 * heel
        if brake:
            rise += brake["release"]
    return [hip_x, ankle_y + rise, z + 0.25], pitch


def braking_step(slot, f, x, z, length, step):
    # The support boot stays on the road while the hips travel over it.
    roots = [walker_position(slot, contact / KF) for contact in BRAKE_CONTACTS]
    distances = [b[1] - a[1] for a, b in zip(roots, roots[1:])]
    reach = 0.52 * length
    plants = [min(0.5 * distance, reach) for distance in distances]
    plants[-1] = min(distances[-1] - step / 2, 0.68 * length)
    plants.append(step / 2)
    i = next(i for i, end in enumerate(BRAKE_CONTACTS[1:]) if f < end)
    x0, z0 = roots[i]
    travel = z - z0
    stance = min(distances[i], plants[i] + reach)
    roll = span(travel, 0, stance)
    release = smooth(span(travel, stance, distances[i])) if stance < distances[i] else 0
    lift = math.sin(math.pi * release) if i == len(distances) - 1 else release
    back = max(-reach, plants[i - 1] - distances[i - 1]) if i else -reach
    progress = travel / distances[i]
    return i + progress, {
        "carry": 1 - smooth(span(progress, 0, 0.55)) if i == 0 else 0,
        "lateral": (lerp(x0, roots[i + 1][0], 0.40) - x) * (1 - release),
        "support": plants[i] - min(stance, travel),
        "release": lift * length * 0.22,
        "roll": roll,
        "back": back,
        "forward": plants[i + 1],
    }


def sprint_stride(joints, nodes, run, slot, f, ankle_y):
    t = f / KF
    blend = (1 - smooth(span(t, T_BRAKE, T_WALK))) ** 2
    if not blend:
        return

    # Triple Dash's opening pair of strides, from left contact through right contact and back.
    phase = sprint_phase(f) + (0, 0.87, 0.25)[slot]
    sample = 1 + (6 + 6 * phase) % 12
    lo = int(sample)
    u = sample - lo
    push = smooth(span(t, T_AURA, T_CUT1))
    lean = 7 + 6 * push + 3 * pulse(phase % 1, 0.18, 0.18, 0.36)
    for node, track in zip(nodes, run):
        name = node["name"]
        if f >= BRAKE_CONTACTS[0] and name.startswith("leg"):
            continue
        if name == "root" or not isinstance(track["r"], list):
            continue
        rotation = kit.blend_rotation(track["r"][lo], track["r"][lo + 1], u)
        if name == "chest":
            rotation = author.mul3(rotation, author.axis(0, lean))
        elif name == "head":
            rotation = author.mul3(rotation, author.axis(0, -0.85 * lean))
        elif name in ("leg1L", "leg1R"):
            drive = math.cos(math.pi * (phase + 0.24))
            rotation = author.mul3(rotation, author.axis(0, (-8 if name == "leg1L" else 8) * drive))
        joint = joints[name]
        joint["r"][f] = kit.blend_rotation(joint["r"][f], rotation, blend)

    waist = joints["waist"]["t"][f]
    waist[0] = lerp(waist[0], lerp(run[2]["t"][lo][0], run[2]["t"][lo + 1][0], u), blend)
    if f >= BRAKE_CONTACTS[0]:
        return
    ankles = [kit.world_point(joints, ["leg3" + s, "leg2" + s, "leg1" + s, "waist"], f) for s in "LR"]
    contact = waist[1] + ankle_y - min(p[1] for p in ankles)
    lift = math.sin(math.pi * phase) ** 2
    flight = nodes[2]["t"][1] - 1.25 + 1.45 * lift
    waist[1] = lerp(waist[1], max(contact, flight), blend)
    x, z = walker_position(slot, t + 1 / KF)
    prev_x, prev_z = walker_position(slot, t - 1 / KF)
    joints["root"]["r"][f] = kit.yaw(blend * math.degrees(math.atan2(x - prev_x, z - prev_z)))


def crossing_reveal(t):
    return smooth(span(t, T_ZEBRA, BRAKE_CONTACTS[3] / KF))


def walker_track(body_nodes, slot_idx, run):
    joints = _init_joints(body_nodes)
    waist = joints["waist"]
    root = joints["root"]
    waist_y = waist["t"][0][1]
    hip = joints["leg1L"]["t"][0]
    length = -sum(joints[part]["t"][0][1] for part in ("leg2L", "leg3L"))
    ankle_y = waist_y + hip[1] - length
    # Fit whole steps to each skeleton so the last heel strike always lands on the cover.
    travel = 6.5 * STEP_LENGTH
    steps = round(travel / (1.09 * length) + 0.5)
    step = travel / (steps - 0.5)
    for f in range(FRAMES):
        t = min(f / KF, T_END)
        x, z = walker_position(slot_idx, t)
        inside = art.CROSSING_HALF_LENGTH - abs(z - CROSSING_Z_CENTER)
        ground = art.CROSSING_HEIGHT * crossing_reveal(t) * smooth(span(inside, -step / 2, step / 2))
        root["t"][f] = [x, ground, z]
        root["r"][f] = IDENTITY
        if f < BRAKE_CONTACTS[0]:
            sprint_stride(joints, body_nodes, run, slot_idx, f, ankle_y)
            approach = smooth(span(f, k(T_BRAKE) + 1, BRAKE_CONTACTS[0]))
            if approach:
                side = "L" if slot_idx == 1 else "R"
                hip_x = joints["leg1" + side]["t"][f][0]
                kit.place_foot(joints, side, f, [hip_x, ankle_y + 0.6, 0.52 * length],
                               approach, foot_frame=author.axis(0, -12))
            continue
        brake = None
        if f < k(T_HOLD_A):
            beat, brake = braking_step(slot_idx, f, x, z, length, step)
        else:
            beat = (lead_walk_z(t) - Z_ICONIC_L1) / step
        phase = (beat + (slot_idx != 1)) % 2
        weight = 1 - smooth(span(t, T_WALK - 0.45, T_HOLD_A))
        cover = smooth(span(t, T_HOLD_A - 0.21, T_HOLD_A)) * (1 - smooth(span(t, T_HOLD_B, T_HOLD_B + 0.30)))
        swing = math.cos(math.pi * phase)
        load = pulse(phase % 1, 0.16, 0.16, 0.30) * weight
        stride = swing * (1.06, 0.92, 1.0)[slot_idx]
        lean = 4 + 6 * weight + 9 * load - 3 * cover
        brace = pulse(f, BRAKE_CONTACTS[5] + 2, 19, 18)
        if brake:
            lean -= 22 * brace + 5 * load
        upper = {
            "waist": [lean * 0.45, -9 * swing, 3.5 * math.sin(math.pi * phase)],
            "chest": [lean * 0.55, (18 + 8 * weight) * swing, -2.5 * math.sin(math.pi * phase)],
            "head": [-lean * 0.84, -(9 + 8 * weight) * swing, 0],
        }
        for side, sign in (("L", 1), ("R", -1)):
            arm = (26 + 18 * weight - (13, 3, 5)[slot_idx] * cover) * stride
            elbow = 10 + 20 * weight + (11 + 18 * weight) * max(0, -sign * stride)
            upper["arm1" + side] = [0, arm + sign * elbow * 0.36, -sign * (80 - 12 * weight)]
            upper["arm2" + side] = [0, -sign * elbow, 0]
        _apply_pose(joints, f, upper)
        waist["t"][f][0] = -0.62 * math.sin(math.pi * phase)
        waist["t"][f][2] = 0.38 * cover
        sprint_stride(joints, body_nodes, run, slot_idx, f, ankle_y)
        drop = 0.045 + 0.12 * swing ** 2 + weight * (0.05 + 0.13 * load)
        if brake:
            drop += 0.10 * brace * load - 0.08 * load
        height = waist_y - length * drop * (1 - cover)
        feet = {}
        for side in "LR":
            joint = joints["leg1" + side]["t"][f]
            p = phase if side == "L" else (phase + 1) % 2
            target, pitch = foot_target(p, step, length, ankle_y, joint[0], weight, brake)
            local = add3(waist["t"][f], kit.apply3(joint, waist["r"][f]))
            reach = -sum(joints[part + side]["t"][f][1] for part in ("leg2", "leg3"))
            dy = math.sqrt(max(0, (0.999 * reach) ** 2 - (target[0] - local[0]) ** 2 - (target[2] - local[2]) ** 2))
            height = min(height, target[1] + dy - (local[1] - waist_y))
            feet[side] = target, author.euler([pitch, 0, 0])
        waist["t"][f][1] = height
        for side, (target, rotation) in feet.items():
            kit.place_foot(joints, side, f, target, foot_frame=rotation)
        # Keep subtle breeze/stride hair motion and breath alive through crosswalk & exit.
        breeze = 18.0 * math.sin(t * 14.0 + slot_idx * 1.4) + 6.0 * math.cos(t * 21.0)
        stride_bob = (18.0 if t >= T_HOLD_B else 9.0) * math.sin(math.pi * phase)
        if T_HOLD_A <= t <= T_HOLD_B:
            breath = 2.0 * math.sin((t - T_HOLD_A) * math.tau / max(0.1, T_HOLD_B - T_HOLD_A))
            joints["chest"]["r"][f] = author.mul3(joints["chest"]["r"][f], author.euler([breath, 0.0, 0.0]))
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.euler([0.0, 0.0, max(4.0, 18.0 + 0.65 * breeze + abs(stride_bob))])
        for hname, hsign in (("hailL", 1.0), ("hairR", -1.0)):
            if hname in joints:
                joints[hname]["r"][f] = author.euler([0.0, 0.0, hsign * (10.0 + 0.55 * breeze)])
    return [joints[n["name"]] for n in body_nodes]



DEF_BRACE_POSE = {
    "waist": [20.0, 0.0, 0.0],
    "chest": [8.0, 0.0, 0.0],
    "head":  [-18.0, 0.0, 0.0],
    "arm1L": [6.0, -34.0, -56.0],
    "arm2L": [0.0, -42.0, 0.0],
    "arm1R": [6.0, 34.0, 56.0],
    "arm2R": [0.0, 42.0, 0.0],
    "leg1L": [-66.0, 3.0, 8.0],
    "leg2L": [54.0, 0.0, 0.0],
    "leg3L": [-9.0, 12.0, -11.0],
    "leg1R": [-48.0, -3.0, -8.0],
    "leg2R": [62.0, 0.0, 0.0],
    "leg3R": [-34.0, -7.0, 15.0],
}

DEF_SIT_WATCH = {
    "waist": [-10.0, 0.0, 0.0],
    "chest": [6.0, 0.0, 0.0],
    "head":  [-8.0, 0.0, 0.0],
    "arm1L": [24.0, 22.0, -62.0],
    "arm2L": [0.0, -14.0, 0.0],
    "arm1R": [24.0, -22.0, 62.0],
    "arm2R": [0.0, 14.0, 0.0],
    "leg1L": [-84.0, 18.0, 12.0],
    "leg2L": [20.0, 0.0, 0.0],
    "leg3L": [14.0, 0.0, 0.0],
    "leg1R": [-84.0, -18.0, -12.0],
    "leg2R": [20.0, 0.0, 0.0],
    "leg3R": [14.0, 0.0, 0.0],
}


def fall_pose(waist, chest, head, left_arm, right_arm, left_leg, right_leg):
    pose = {"waist": waist, "chest": chest, "head": head}
    for side, sign, arm, leg in (("L", 1, left_arm, left_leg), ("R", -1, right_arm, right_leg)):
        swing, spread, elbow = arm
        thigh, bend, ankle, splay = leg
        pose["arm1" + side] = [0, sign * swing, -sign * spread]
        pose["arm2" + side] = [0, -sign * elbow, 0]
        pose["leg1" + side] = [thigh, 0, sign * splay]
        pose["leg2" + side] = [bend, 0, 0]
        pose["leg3" + side] = [ankle, 0, 0]
    return pose


def support_heel(joints, side, f):
    chain = ["leg3" + side, "leg2" + side, "leg1" + side, "waist"]
    ankle = kit.world_point(joints, chain, f)
    if ankle[1] >= 1.65:
        return
    # Rotate the leg about its hip to keep the heel on the turf without changing knee bend.
    hip = kit.world_point(joints, chain[2:], f)
    _, y, z = sub3(ankle, hip)
    angle = math.atan2(y, z) - math.asin((1.65 - hip[1]) / math.hypot(y, z))
    thigh, _ = kit.leg_frames(joints, side, f)
    raised = author.mul3(thigh, author.axis(0, math.degrees(angle)))
    joints["leg1" + side]["r"][f] = author.mul3(raised, kit.transpose(joints["waist"]["r"][f]))


def defender_centre_of_mass(joints, f):
    # Approximate limb masses at the elbows and knees, with the rest split between waist and neck.
    torso = ["chest", "waist", "root"]
    centre = kit.scale3(kit.world_point(joints, torso, f), 0.40)
    centre = add3(centre, kit.scale3(kit.world_point(joints, ["head"] + torso, f), 0.24))
    for side in ("L", "R"):
        elbow = kit.world_point(joints, ["arm2" + side, "arm1" + side] + torso, f)
        knee = kit.world_point(joints, ["leg2" + side, "leg1" + side, "waist", "root"], f)
        centre = add3(centre, add3(kit.scale3(elbow, 0.05), kit.scale3(knee, 0.13)))
    return centre


def defender_track(body_nodes):
    joints = _init_joints(body_nodes)
    root = joints["root"]
    waist_y = joints["waist"]["t"][0][1]
    hip = joints["leg1L"]["t"][0]
    leg_length = -sum(joints[n]["t"][0][1] for n in ("leg2L", "leg3L"))
    ankle_y = waist_y + hip[1] - leg_length
    seat = 3.05
    hit = k(T_AURA_HIT)
    land = k(T_L4_LAND)
    flight = land - hit
    slide_frames = 8
    retained_speed = 0.70
    skid_distance = 0.5 * slide_frames * retained_speed
    poses = [
        (0, DEF_BRACE_POSE),
        (2, fall_pose((5, 0, 6), (-27, -13, 10), (32, 8, -6),
                      (-40, 61, 31), (-31, 69, 51), (-53, 35, 5, 18), (-46, 56, -6, 7))),
        (5, fall_pose((-17, 0, 12), (-28, -17, 4), (6, 14, -7),
                      (-51, -9, 20), (-69, 12, 35), (-11, 29, 23, 20), (-58, 72, 16, 6))),
        (9, fall_pose((-36, 0, 9), (-15, -7, -4), (-9, 7, 2),
                      (-12, -43, 14), (-45, -21, 19), (-9, 32, 21, 16), (-73, 66, 18, 8))),
        (14, fall_pose((-39, 0, 0), (3, 8, -5), (18, -5, 5),
                       (24, -6, 16), (-36, -19, 24), (-35, 33, 9, 15), (-80, 39, 4, 8))),
        (flight, fall_pose((-31, 0, -6), (9, 7, 2), (21, -4, 0),
                           (39, 57, 22), (-35, 23, 33), (-73, 22, -3, 16), (-89, 20, -8, 10))),
        (flight + 2, fall_pose((-34, 0, -5), (-4, 3, 3), (28, 0, 0),
                               (28, 66, 27), (-17, 40, 32), (-82, 18, 2, 16), (-96, 17, -9, 10))),
        (flight + 6, fall_pose((-12, 0, -2), (29, -6, -3), (13, 6, 0),
                               (19, 63, 24), (-32, 57, 51), (-82, 27, 6, 14), (-91, 36, 4, 10))),
        (flight + 15, DEF_SIT_WATCH),
    ]
    tracks = {name: kit.pose_track([(hit + dt, list(pose[name])) for dt, pose in poses], FRAMES)
              for name in DEF_BRACE_POSE}
    launch = waist_y - 0.16 * leg_length
    for f in range(FRAMES):
        t = f / KF
        if f <= hit:
            brace = smooth(span(t, T_CUT1, T_AURA_HIT - 0.08))
            root["t"][f] = list(L4_START)
            root["r"][f] = kit.yaw(143)
            joints["waist"]["t"][f][1] = lerp(waist_y - 0.03 * leg_length, launch, brace)
            _apply_pose(joints, f, _lerp_pose(POISE_STAND, DEF_BRACE_POSE, brace))
            for side, sign in (("L", 1), ("R", -1)):
                foot = [sign * (hip[0] + 0.13 * leg_length), ankle_y, hip[2] + sign * 0.17 * leg_length]
                kit.place_foot(joints, side, f, foot, foot_frame=kit.yaw(sign * 14))
        else:
            u = span(f, hit, land)
            slide = ease_out(span(f, land, land + slide_frames), 2)
            travel = (flight * u + skid_distance * slide) / (flight + skid_distance)
            root["t"][f] = lerp3(L4_START, L4_ROADSIDE, travel)
            yaw = 143 - 39 * ease_out(u, 2) + 20 * smooth(span(f, land, land + 12))
            root["r"][f] = kit.yaw(yaw)
            height = lerp(launch, seat, u)
            rebound = span(f, land, land + 4)
            height += 2.2 * rebound * (1 - rebound)
            joints["waist"]["t"][f][1] = height
            pose = {name: track[f] for name, track in tracks.items()}
            pose["head"][1] -= 54 * smooth(span(t, T_CUT2, T_HOLD_A))
            _apply_pose(joints, f, pose)
        if f >= land:
            for side in ("L", "R"):
                support_heel(joints, side, f)

    # Keep the centre of mass ballistic as the limbs swing and the torso tips back.
    start = defender_centre_of_mass(joints, hit)
    end = defender_centre_of_mass(joints, land)
    for f in range(hit + 1, land):
        u = (f - hit) / flight
        target = lerp3(start, end, u)
        target[1] += 40 * u * (1 - u)
        root["t"][f] = add3(root["t"][f], sub3(target, defender_centre_of_mass(joints, f)))

    return [joints[n["name"]] for n in body_nodes]


def player_nsbca(body_nodes, body_type):
    """Pack all 4 player animations (L1, L2, L3, L4) into one pcm NSBCA."""
    run = kit.api.motion_json(f"model/char/pcm/pcm1013500{body_type}.pac/02.nsbca")["anims"][0]["joints"]
    t_l1 = walker_track(body_nodes, 0, run)
    t_l2 = walker_track(body_nodes, 1, run)
    t_l3 = walker_track(body_nodes, 2, run)
    t_l4 = defender_track(body_nodes)
    merged = []
    for a, b, c, d in zip(t_l1, t_l2, t_l3, t_l4):
        rec = {"t": a["t"] + b["t"] + c["t"] + d["t"], "r": a["r"] + b["r"] + c["r"] + d["r"]}
        if any("s" in tr for tr in (a, b, c, d)):
            ones = [[1.0, 1.0, 1.0]] * FRAMES
            rec["s"] = a.get("s", ones) + b.get("s", ones) + c.get("s", ones) + d.get("s", ones)
        merged.append(rec)
    return author.build_nsbca("pcm", 4 * FRAMES, merged)



def ball_position(t):
    x, z = walker_position(0, t)
    ahead = lerp(8.6, 10.1, smooth(span(t, BRAKE_CONTACTS[4] / KF, T_HOLD_A)))
    y = 2.45 + 0.25 * math.sin(t * 5.0)
    drive = (1 - smooth(span(t, T_BRAKE, T_WALK))) ** 2
    beat = sprint_phase(t * KF) - TOUCH_PHASE
    u = beat % 1
    bounce = 4 * u * (1 - u)
    x += drive * (walker_position(0, t + 2 / KF)[0] - x - 1.85 * math.cos(math.pi * beat))
    return [x, lerp(y, 2.6 + 0.9 * bounce, drive), z + lerp(ahead, 8.1 + 4.0 * bounce, drive)]


def ball_track():
    t_list, r_list, s_list = [], [], []
    spin_ang = 0.0
    prev_z = ball_position(0)[2]
    for f in range(FRAMES):
        t = f / KF
        pos = ball_position(t)
        dz = pos[2] - prev_z
        prev_z = pos[2]
        spin_ang += dz * 22.0 + (2.5 if T_HOLD_A <= t <= T_HOLD_B else 0.0)
        t_list.append(pos)
        r_list.append(author.euler([spin_ang, 0.0, 0.0]))
        sc = kit.ball_impact_scale(t, T_AURA_HIT, squash=1.48, stretch=1.36, hold=0.14, launch_dur=0.22, axis="z")
        if sc == [1.0, 1.0, 1.0]:
            tap = max(
                pulse(t, T_HOLD_B + 0.04, 0.03, 0.09) * 0.24,
                max((pulse(t, cf / KF, 0.02, 0.06) for cf in RUN_CONTACTS[::2]), default=0.0) * 0.16,
            )
            sc = [1.0 + 0.5 * tap, 1.0 - tap, 1.0 + 0.5 * tap]
        s_list.append(sc)
    return t_list, r_list, s_list



def aura_intensity(t):
    rise = smooth(span(t, T_CUT0, T_AURA + 0.55))
    dissipate = 1.0 - smooth(span(t, T_BRAKE, T_WALK))
    return rise * dissipate


def camera_at(cut_nn, t):
    if cut_nn == "00":
        u = smooth(span(t, T_CUT0, T_CUT1))
        z = lead_z(t)
        return [lerp(-79, -66, u), lerp(11.5, 6.5, u), z + lerp(-9, -22, u)], [0, 10.5, z - lerp(15, 11, u)]
    if cut_nn == "01":
        u = smooth(span(t, T_CUT1, T_CUT1B))
        z = lead_z(t)
        return [lerp(-44, -36, u), lerp(5.2, 7.6, u), z + lerp(24, 15, u)], [0, 10.0, z - lerp(5, 2, u)]
    if cut_nn == "02":
        u = smooth(span(t, T_CUT1B, T_CUT2))
        follow = smooth(span(t, T_AURA_HIT - 0.14, T_L4_LAND + 0.10))
        lift = 4.5 * pulse(t, T_AURA_HIT + 0.23, 0.32, 0.40)
        eye = [lerp(16, 8, follow), lerp(13, 19.5, u), L4_START_Z + lerp(50, 128, follow)]
        look = [lerp(-2, -15, follow), lerp(11, 10.5, follow) + lift, L4_START_Z + lerp(-7, 33, follow)]
        f = t * KF
        e_hit, l_hit = kit.shake_dual(f, k(T_AURA_HIT), 4.2, 2.5, decay=2.4, length=10)
        e_land, l_land = kit.shake_dual(f, k(T_L4_LAND), 3.2, 1.8, decay=2.0, length=8)
        for beat, amp in ((k(T_AURA_HIT), 3.8), (k(T_L4_LAND), 2.4)):
            dt = f - beat
            if 0 <= dt <= 5:
                sgn = 1.0 if int(round(f)) % 2 == 0 else -1.0
                k_j = amp * math.exp(-dt / 2.2)
                e_hit = add3(e_hit, [sgn * k_j, -sgn * k_j * 0.7, 0.0])
                l_hit = add3(l_hit, [-sgn * k_j * 0.55, sgn * k_j * 0.45, 0.0])
        return add3(eye, add3(e_hit, e_land)), add3(look, add3(l_hit, l_land))
    if cut_nn == "03":
        u = smooth(span(t, T_CUT2, T_CUT3))
        z = lead_z(t) - WALKER_SPACING + 4.0
        eye = [lerp(-74, -46, u), lerp(10.5, 16.5, u), z + lerp(-24, 34, u)]
        look = [0.0, lerp(11.5, 12.8, u), z + lerp(2, 6, u)]
        return eye, look
    if cut_nn == "04":
        u_in = smooth(span(t, T_CUT3, T_HOLD_A))
        u_hold = span(t, T_HOLD_A, T_HOLD_B)
        eye = [lerp(-71.0, -64.0, u_in) + 9.5 * u_hold, lerp(14.0, 14.8, u_in) + 0.7 * u_hold,
               CROSSING_Z_CENTER + lerp(-5.0, 0.0, u_in) + 1.8 * u_hold]
        look = [0.0, lerp(12.8, 13.4, u_in) + 0.4 * u_hold, CROSSING_Z_CENTER + lerp(-2.0, 0.0, u_in)]
        return eye, look

    u = smooth(span(t, T_HOLD_B, T_END))
    z = lead_z(t) - WALKER_SPACING * 0.5
    eye = [lerp(36.0, 46.0, u), lerp(10.5, 15.5, u), z + lerp(44.0, 26.0, u)]
    look = [0.0, lerp(12.0, 13.2, u), z + lerp(4.0, 8.0, u)]
    return eye, look


def camera_roll(cut_nn, t):
    if cut_nn == "00":
        return lerp(-5.5, -10.5, smooth(span(t, T_CUT0, T_CUT1)))
    if cut_nn == "01":
        return lerp(9.0, 12.5, smooth(span(t, T_CUT1, T_CUT1B)))
    if cut_nn == "02":
        return -15.5 * pulse(t, T_AURA_HIT + 0.08, 0.14, 0.42)
    if cut_nn == "03":
        return lerp(11.0, 4.0, smooth(span(t, T_CUT2, T_CUT3)))
    if cut_nn == "04":
        return lerp(2.5, -3.5, smooth(span(t, T_CUT3, T_HOLD_B)))
    return lerp(11.5, 6.0, smooth(span(t, T_HOLD_B, T_END)))


class Part:
    def __init__(self, name, texture, polygons, poly_id, frames=FRAMES, scroll_u=0.0, scroll_v=0.0, emissive=False, **material):
        self.name = name
        self.texture = texture
        self.polygons = polygons
        self.poly_id = poly_id
        self.scroll_u = scroll_u
        self.scroll_v = scroll_v
        self.emissive = emissive
        self.material = material
        self.t = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.r = [IDENTITY for _ in range(frames)]
        self.s = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.alpha = [0 for _ in range(frames)]

    def show(self, f, pos, rot=None, scale=(1.0, 1.0, 1.0), alpha=31):
        self.t[f] = list(pos)
        self.r[f] = IDENTITY if rot is None else rot
        self.s[f] = [scale, scale, scale] if isinstance(scale, (int, float)) else list(scale)
        self.alpha[f] = max(0, min(31, int(round(alpha))))

    def billboard(self, f, pos, eye, scale, alpha, spin=0.0):
        self.show(f, pos, kit.billboard(pos, eye, spin=spin), scale, alpha)


def stage_crossing_effect():
    road = Part("road", "abbey_road", art.crossing_pad_mesh(), poly_id=1, depthUpdate=True, repeat=(False, True))
    pole_l = Part("pole_l", "abbey_beacon", art.belisha_pole_mesh(), poly_id=3, depthUpdate=True)
    pole_r = Part("pole_r", "abbey_beacon", art.belisha_pole_mesh(), poly_id=4, depthUpdate=True)
    globe_l = Part("globe_l", "abbey_globe", art.belisha_globe_mesh(), poly_id=5, depthUpdate=True, emissive=True)
    globe_r = Part("globe_r", "abbey_globe", art.belisha_globe_mesh(), poly_id=6, depthUpdate=True, emissive=True)

    center = [0.0, 0.0, CROSSING_Z_CENTER]
    beacon_l_pos = [32.0, 0.0, CROSSING_Z_CENTER - art.CROSSING_HALF_LENGTH]
    beacon_r_pos = [32.0, 0.0, CROSSING_Z_CENTER + art.CROSSING_HALF_LENGTH]

    for f in range(FRAMES):
        t = f / KF
        if t < T_ZEBRA:
            continue

        u_mat = crossing_reveal(t)
        road.show(f, center, IDENTITY, [lerp(0.12, 1.0, u_mat), 1.0, 1.0], round(31 * u_mat))

        u_pole = ease_out(span(t, T_ZEBRA + 0.10, T_ZEBRA + 0.45), 2.0)
        py = lerp(-28.0, 0.0, u_pole)
        if u_pole > 0.01:
            pole_l.show(f, [beacon_l_pos[0], py, beacon_l_pos[2]], IDENTITY, 1.0, 31)
            pole_r.show(f, [beacon_r_pos[0], py, beacon_r_pos[2]], IDENTITY, 1.0, 31)
            g_pulse = 0.94 + 0.11 * math.sin(t * 7.5)
            globe_l.show(f, [beacon_l_pos[0], py, beacon_l_pos[2]], IDENTITY, g_pulse, 31)
            globe_r.show(f, [beacon_r_pos[0], py, beacon_r_pos[2]], IDENTITY, g_pulse, 31)

    return [road, pole_l, pole_r, globe_l, globe_r]


def shared_aura_effect():
    trails = [
        Part(f"wake{i}", "aura_psy", art.sprint_aura_mesh(45, 8.5, 10.4),
             poly_id=10 + i, depthUpdate=False, repeat=(True, True), scroll_v=1.95, emissive=True)
        for i in range(3)
    ]
    cores = [
        Part(f"core{i}", "aura_psy", art.sprint_aura_mesh(29, 5, 6.8),
             poly_id=13 + i, depthUpdate=False, cull="back", repeat=(True, True), scroll_v=2.85, emissive=True)
        for i in range(3)
    ]
    floor_pool = Part("fl_pool", "aura_ring", art.ground_aura_pool_mesh(22, 36),
                      poly_id=17, depthUpdate=False, repeat=(True, False), scroll_u=0.45, emissive=True)
    ring_sum = Part("ring_sum", "aura_ring", art.aura_ring_mesh(10, 30),
                    poly_id=24, depthUpdate=False, repeat=(True, False), emissive=True)
    press_dome = Part("press_d", "aura_ring", art.pressure_wave_dome_mesh(22, 18),
                      poly_id=25, depthUpdate=False, repeat=(True, False), scroll_u=1.0, emissive=True)

    for f in range(k(T_WALK)):
        t = f / KF
        charge = aura_intensity(t)
        surge = pulse(t, T_AURA_HIT, 0.30, 0.45)
        for i, (trail, core) in enumerate(zip(trails, cores)):
            x, z = walker_position(i, t)
            prev_x, prev_z = walker_position(i, t - 0.4)
            heading = kit.yaw(math.degrees(math.atan2(x - prev_x, z - prev_z)))
            width = 0.58 + 0.42 * charge + 0.16 * surge
            length = 0.25 + 1.05 * charge + 0.25 * surge + 0.07 * math.sin(t * 18 + i * 2)
            trail.show(f, [x, 11, z], heading, [width, width, length], 21 * charge)
            core.show(f, [x, 11, z - 4], heading, [width, width, length], 20 * charge)

        z_mid = lead_z(t) - WALKER_SPACING
        if T_AURA <= t <= T_CUT1:
            u = span(t, T_AURA, T_CUT1)
            sc = lerp(0.35, 2.3, ease_out(u, 1.6))
            ring_sum.show(f, [0, 0.75, z_mid], kit.yaw(t * 55), [sc, 1, sc], 30 * pulse(u, 0.3, 0.3, 0.7))
        stomp = pulse(sprint_phase(f) % 1, 0.16, 0.16, 0.80)
        floor_pool.show(f, [0, 0.65, z_mid - 6 * stomp], IDENTITY, [1 + 0.12 * stomp, 1, 1 + 0.24 * stomp],
                        (13 + 10 * stomp + 4 * surge) * charge)

        if T_AURA_HIT - 0.10 <= t <= T_AURA_HIT + 0.35:
            u = span(t, T_AURA_HIT - 0.10, T_AURA_HIT + 0.35)
            _, z_l1 = walker_position(0, t)
            wz = lerp(z_l1 + 2.0, L4_START_Z + 18.0, ease_out(u, 1.45))
            sc = lerp(0.35, 1.60, ease_out(u, 1.4))
            a = 15.0 * math.sin(u * math.pi) ** 1.4
            press_dome.show(f, [0.0, 13.5, wz], author.euler([0.0, 0.0, t * 140.0]), [sc, sc * 0.90, sc], a)

    return trails + cores + [floor_pool, ring_sum, press_dome]


def atmosphere_and_payoff_effect():
    motes = [Part(f"mote{i}", "aura_mote", art.billboard_quad(5.4, 5.4), poly_id=28 + i, depthUpdate=False, emissive=True)
             for i in range(10)]
    ball_halo = Part("bhalo", "aura_mote", art.billboard_quad(8.2, 8.2), poly_id=38, depthUpdate=False, emissive=True)
    diss_flash = Part("bloom", "aura_mote", art.billboard_quad(74.0, 42.0), poly_id=39, depthUpdate=False, emissive=True)

    for f in range(FRAMES):
        t = f / KF
        cut_nn = next((nn for nn, a, b in CUT_TIMES if t < b), CUT_TIMES[-1][0])
        eye, _ = camera_at(cut_nn, t)

        mote_env = smooth(span(t, T_AURA, T_AURA + 0.22)) * (1.0 - smooth(span(t, T_BRAKE, T_WALK + 0.15)))
        if mote_env > 0.01:
            for i, mt in enumerate(motes):
                phase = (t * 1.75 + i * 0.137) % 1.0
                ox, oz = walker_position(i % 3, t - phase * 0.55)
                ox += 6 * math.cos(i * 2.4)
                oy = 11 + 8 * math.sin(i * 1.9 + phase * 0.8)
                sc = lerp(0.65, 1.20, math.sin(phase * math.pi)) * (0.85 + 0.30 * (i % 2))
                a = 23.0 * math.sin(phase * math.pi) * mote_env
                mt.billboard(f, [ox, oy, oz], eye, sc, a, spin=phase * 60.0)

        bpos = ball_position(t)
        if mote_env > 0.01:
            ball_halo.billboard(f, bpos, eye, 0.92 + 0.12 * math.sin(t * 7.0), 20.0 * mote_env, spin=t * 55.0)

        if T_HOLD_A - 0.18 <= t <= T_HOLD_A + 0.24:
            env = pulse(t, T_HOLD_A, 0.18, 0.24)
            diss_flash.billboard(f, [14.0, 15.0, CROSSING_Z_CENTER], eye, lerp(0.85, 1.25, env), 17.0 * env)

    return motes + [ball_halo, diss_flash]


def effect_files(code, parts):
    name = f"eff{code:08d}"
    tex_builders = {
        "abbey_road": art.crossing_texture,
        "abbey_beacon": art.belisha_texture,
        "abbey_globe": art.amber_globe_texture,
        "aura_psy": art.aura_psycho_texture,
        "aura_ring": art.aura_ring_texture,
        "aura_mote": art.aura_mote_texture,
        "comic_qmark": art.comic_qmark_texture,
    }
    textures = [tex_builders[n]() for n in sorted({p.texture for p in parts})]
    model = effectmodel.build(
        name,
        [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
          "alpha": 31 if p.material.get("depthUpdate") else 29,
          "emission": 0x7FFF if p.emissive else 0, **p.material} for p in parts],
        textures,
    )
    # Leave one hidden key after the fade. Mixed body types need room for three motion packs.
    last_visible = max(f for part in parts for f, alpha in enumerate(part.alpha) if alpha)
    frames = min(FRAMES, last_visible + 2)
    ranges = [(f"{nn}_ef", min(start, frames - 1), min(end, frames - 1)) for nn, start, end in CUTS]
    joints = [{"t": [[0.0, 0.0, 0.0]] * frames, "r": [IDENTITY] * frames}]
    joints += [{"t": p.t[:frames], "r": p.r[:frames], "s": p.s[:frames]} for p in parts]
    motion = author.build_nsbca("eff", frames, joints)

    def const(value):
        return {"info": 0x2000 | frames, "const": value}

    materials = [{
        "name": p.name,
        "diffuse": const(0x7FFF),
        "ambient": const(0x7FFF),
        "specular": const(0),
        "emission": const(0x7FFF if p.emissive else 0),
        "alpha": {"info": frames, "data": p.alpha[:frames]},
    } for p in parts]
    fades = nsbma.encode({
        "format": "nsbma",
        "version": 1,
        "anims": [{"name": name, "frames": frames, "flag": 1, "materials": materials}],
    })

    ta_mats = []
    for p in parts:
        if p.scroll_u != 0.0 or p.scroll_v != 0.0:
            mat = {
                "name": p.name,
                "scaleS": {"last": frames, "flags": 48, "const": 4096},
                "scaleT": {"last": frames, "flags": 48, "const": 4096},
                "rotation": {"last": frames, "flags": 32, "const": 0x10000000},
            }
            if p.scroll_u != 0.0:
                mat["transS"] = {"last": frames, "flags": 0,
                                 "data": [round((p.scroll_u * (ef / KF)) * 4096) for ef in range(frames)]}
            else:
                mat["transS"] = {"last": frames, "flags": 48, "const": 0}
            if p.scroll_v != 0.0:
                mat["transT"] = {"last": frames, "flags": 0,
                                 "data": [round((p.scroll_v * (ef / KF)) * 4096) for ef in range(frames)]}
            else:
                mat["transT"] = {"last": frames, "flags": 48, "const": 0}
            ta_mats.append(mat)
    uv_anim = (
        nsbta.encode({"format": "nsbta", "version": 1,
                      "anims": [{"name": name, "frames": frames, "flag": 1, "mode": 3, "materials": ta_mats}]})
        if ta_mats else b""
    )
    return model, clip_table(ranges), motion, fades, uv_anim


EFFECTS = (1, 2, 3)


def cut_speed(nn):
    return SPRINT_SPEED if nn in ("00", "01", "02") else WALK_SPEED


def clip_table(ranges):
    return author.build_ctb([(name, start, end, cut_speed(name[:2])) for name, start, end in ranges])


def clips(suffix, camera=False):
    if not camera:
        return clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS])
    ranges, at = [], 0
    for nn, start, end in CUTS:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return clip_table(ranges)


def player_clips():
    ranges = [(f"{nn}_at_s0", start, end) for nn, start, end in CUTS]
    ranges += [(f"{nn}_at_b0", start + FRAMES, end + FRAMES) for nn, start, end in CUTS]
    ranges += [(f"{nn}_at_b1", start + 2 * FRAMES, end + 2 * FRAMES) for nn, start, end in CUTS]
    ranges += [(f"{nn}_df_s0", start + 3 * FRAMES, end + 3 * FRAMES) for nn, start, end in CUTS]
    return clip_table(ranges)


def camera_motion(rig_nodes):
    shots = []
    for nn, start, end in CUTS:
        cut = [(*camera_at(nn, f / KF), math.radians(camera_roll(nn, f / KF))) for f in range(start, end)]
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
        joints.append({"t": t, "r": [IDENTITY] * frames})
    return author.build_nsbca("cmr", frames, joints)


def build_effect_pacs():
    builders = {
        1: stage_crossing_effect,
        2: shared_aura_effect,
        3: atmosphere_and_payoff_effect,
    }
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        model, table, motion, fades, uv_anim = effect_files(code, builder())
        eff_dir = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(eff_dir, [
            ("00.efct", efct),
            ("01.nsbmd", model),
            ("02.ctb", table),
            ("03.nsbca", motion),
            ("04.nsbma", fades),
            slot5,
            ("06.bin", b""),
        ])
        entries.append({"code": code, "file": eff_dir.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    kit.write_pac(cmr_dir, [
        ("00.nsbmd", rig.read_bytes()),
        ("01.nsbca", camera_motion(rig_nodes)),
        ("02.ctb", clips("cm", camera=True)),
    ])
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
    kit.write_pac(bal_dir, [
        ("00.bin", b""),
        ("01.ctb", clips("bl")),
        ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
        ("03.bin", b""),
        ("04.bin", b""),
        ("05.bin", b""),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        kit.write_pac(pcm_dir, [
            ("00.bin", b""),
            ("01.ctb", player_clips()),
            ("02.nsbca", player_nsbca(nodes, body_type)),
            ("03.bin", b""),
            ("04.bin", b""),
            ("05.bin", b""),
        ])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


def cut_events(nn, start, end):
    sounds = [
        (k(T_CUT0) + 1, "rush"),
        (k(T_AURA_HIT) - round(0.49 * 60 * SPRINT_SPEED), "rip"),
        (k(T_AURA_HIT), "knock"),
        (k(T_L4_LAND), "land"),
        (BRAKE_CONTACTS[1], "dash_l"),
        (BRAKE_CONTACTS[2], "dash_r"),
        (BRAKE_CONTACTS[3], "dash_l"),
        (BRAKE_CONTACTS[4], "step_r"),
        (BRAKE_CONTACTS[5], "stomp_l"),
        (BRAKE_CONTACTS[6], "step_r"),
        (BRAKE_CONTACTS[7], "step_l"),
        (k(T_HOLD_A), "pose"),
    ]
    for step, frame in enumerate(RUN_CONTACTS, start=-RUN_CONTACTS.index(k(T_AURA_HIT))):
        if frame < k(T_AURA_HIT):
            sounds.append((frame, "dash_l" if step % 2 else "dash_r"))

    for step in range(1, EXIT_STEPS + 1):
        sounds.append((k(T_HOLD_B) + step * EXIT_FRAMES, "step_l" if step % 2 else "step_r"))

    events = {
        k(T_AURA): ["op_3077 1 &", "move_sprite 0, 128, 166, 10"],
        k(T_HOLD_B): ["move_sprite 0, -120, 166, 10"],
    }
    for frame, name in sounds:
        index = art.CUE_NAMES.index(name) + 1
        events.setdefault(frame, []).insert(0, f"play_se 2, {index} &")
    lines = []
    for frame, commands in sorted(events.items()):
        if start <= frame < end:
            tick = round((frame - start) / cut_speed(nn))
            lines.append(f"        at_frame {tick} {{\n")
            lines.extend(f"            {command}\n" for command in commands)
            lines.append("        }\n")
    return "".join(lines)


@kit.gate_draws
def act_script():
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(1, 0)
    set &L4, op_4011(2, 0)
    set &L2, op_408b(L1, {SLOT}, 0)
    set &L3, op_408b(L1, {SLOT}, 1)
    set &L6, op_4012(1)
    fade_out 1
    op_304a {ACT}
    op_3047
    load_se_bank 2, "{SOUND_BANK}"
    if eq(op_4003(L1), 2) {{
        op_3074 5
    }}
    create_player L1, 0, 2
    load_player_motion L1, 0
    set_player_pos L1, 0, 0.0, 0.0, 0.0
    create_player L2, 1, 2
    load_player_motion L2, 1
    set_player_pos L2, 1, 0.0, 0.0, 0.0
    create_player L3, 2, 2
    load_player_motion L3, 2
    set_player_pos L3, 2, 0.0, 0.0, 0.0
    create_player L4, 0, 2
    load_player_motion L4, 0
    set_player_pos L4, 0, 0.0, 0.0, 12.0
    wait_chars_loaded &
    load_ball 0, 1
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
{effect_setup}    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 340, 166
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L6
    nameplate_show 1
    setup_end &
    set &L5, sub(op_4005("{CUTS[-1][0]}_cm"), 10)
    fade_in 1 &"""]

    for nn, start, end in CUTS:
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 1, "{nn}_at_b0" &',
            f'            play_player_clip L3, 2, "{nn}_at_b1" &',
            f'            play_player_clip L4, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
        ]
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        body.append(f'            op_3048 "{nn}_cm" &')
        if nn == "00":
            body += [
                "            op_3071 0.0, 0.0, 0.0, 0.0 &",
                "            op_3083 L1, 0, 1 &",
                "            op_3083 L2, 1, 1 &",
                "            op_3083 L3, 2, 1 &",
                "            op_3083 L4, 0, 1 &",
                "            op_3081 0, 1 &",
            ]
        elif nn == "01":
            body += [
                "            set_player_pos L4, 0, 0.0, 0.0, 0.0 &",
                "            set_effect_mode 0, 4 &",
                '            play_effect_clip 0, "00", 1 &',
            ]
        elif nn == "03":
            body.append("            set_effect_mode 0, 0 &")
        elif nn == "05":
            body += [
                "            set_effect_mode 0, 4 &",
                '            play_effect_clip 0, "00", 1 &',
            ]
        extra = cut_events(nn, start, end)
        if nn == CUTS[-1][0]:
            extra += "        at_frame L5 {\n            fade_out 1\n        }\n"
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extra + "    }")

    lines.append(
        "    if eq(op_4013(), 1) {\n"
        "        play_se 0, 31 &\n"
        "    }\n"
        "    else 1 {\n"
        "        play_se 0, 32 &\n"
        "    }\n"
        "    op_3071 0.0, 0.0, 0.0, 0.0 &\n"
        "    free_player L1, 0\n"
        "    free_player L2, 1\n"
        "    free_player L3, 2\n"
        "    free_player L4, 0\n"
        "    free_ball 0\n"
        "    free_effect 0\n"
        + "".join(f"    free_effect {n}\n" for n in EFFECTS)
        + "    free_sprite 0\n"
        "    nameplate_destroy\n"
        "    switch op_401a() {\n"
        "        case 2, 1, 2, 8\n"
        "        op_304d L1, L4\n"
        "        break 2\n"
        "    }\n"
        "    op_304c\n"
        "}\n"
    )
    return "\n".join(lines)


def save_scripts():
    store = Store()
    text = act_script()
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)



BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("ア", 124, (9, 29),    (8, 17)),   # アースクェイク
    ("ビ", 247, (6, 27),    (8, 18)),   # ビッグバン
    ("イ", 104, (2, 19),    (8, 16)),   # イリュージョンボール
    ("・", 120, (32, 43),   (20, 24)),  # ザ・ウォール
    ("ロ", 127, (71, 90),   (37, 46)),  # サイクロン
    ("ー", 124, (29, 49),   (17, 26)),  # アースクェイク
    ("ド", 143, (140, 158), (69, 78)),  # ファイアトルネード
]
BANNER_GAPS = [2, 2, 2, 2, 2, 2]
PLATE_GAPS = [1, 1, 1, 1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *bcols) for _, src, bcols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *pcols) for _, src, _, pcols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c124.png", banner_glyphs, BANNER_GAPS, cell=160)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c124.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000124.png", plate_glyphs, PLATE_GAPS)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = (
            text.replace(previous, previous + entry)
            if previous in text
            else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry)
        )
        meson.write_text(text)



def add_hissatsu():
    game = GameData()
    commands = game.load_commands()
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[332]  # トリプルダッシュ (3-player dribble template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 5,         # hissatsu dribble (オフェンス技)
        "element": 2,          # Forest (林)
        "tpCost": 36,
        "power": 52,
        "conditionIdx": 0,
        "partnerCount": 2,     # 3-player move
        "partner1Param": 23,   # any partner with TP >= 1
        "partner1Value": 1,
        "partner2Param": 23,
        "partner2Value": 1,
        "flags": 0,
        "growthType": 202,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    return game.save_commands(commands)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    parser.add_argument("--refresh", action="store_true", help="update an installed move without editing the roster")
    parser.add_argument("--player", default=str(DEFAULT_PLAYER), help="player unitNo or name to teach アビイ・ロード to")
    args = parser.parse_args()

    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return

    cues = art.abbey_road_sfx(DATA / "sound")
    art.install_abbey_sew_bank(DATA / "sound", SOUND_BANK, cues)
    save_scripts()
    if args.refresh:
        return
    build_name_images()
    written = add_hissatsu()
    print(f"wrote {NAME} (slot {SLOT}, act {ACT}, Forest TP 36 Pow 52, 3-player): {', '.join(written)}")
    if args.player:
        players = GameData().load_players()
        unit = next((p for p in players if str(p.get("unitNo")) == str(args.player)), None)
        if not unit or SLOT not in [unit.get(f"learn{i}Command") for i in range(4)]:
            res = teach.teach_move(args.player, SLOT, level=1)
            print(f"taught {res['cmd_name']} ({res['cmd_id']}) to {res['nickname']} ({res['unitNo']}) slot {res['slot']}")


if __name__ == "__main__":
    main()
