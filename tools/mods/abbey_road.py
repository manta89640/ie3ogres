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
    ease_in,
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
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


T_CUT0 = 0.0
T_AURA = 14 / KF
T_ZEBRA = 16 / KF
T_WALK_START = 30 / KF
T_CUT1 = 40 / KF
STEP_FRAMES = 16
MARCH_STEPS = 7
T_AURA_HIT = T_WALK_START + 2 * STEP_FRAMES / KF
T_L4_LAND = T_AURA_HIT + 19 / KF
T_CUT2 = 3.0
T_CUT3 = 4.0
T_HOLD_A = T_WALK_START + MARCH_STEPS * STEP_FRAMES / KF
T_HOLD_B = T_HOLD_A + 22 / KF
EXIT_FRAMES = 12
EXIT_STEPS = 5
T_CUT4 = T_HOLD_B + (EXIT_STEPS * EXIT_FRAMES + 9) / KF
T_END = T_CUT4 + 1.30

CUT_TIMES = [
    ("00", T_CUT0, T_CUT1),
    ("01", T_CUT1, T_CUT2),
    ("02", T_CUT2, T_CUT3),
    ("03", T_CUT3, T_CUT4),
    ("04", T_CUT4, T_END),
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2] + 2

WALKER_SPACING = 15.8
CROSSING_Z_CENTER = 12.0
Z_ICONIC_L1 = CROSSING_Z_CENTER + WALKER_SPACING
STEP_LENGTH = 9.6
Z_START_L1 = Z_ICONIC_L1 - (MARCH_STEPS - 0.5) * STEP_LENGTH


def lead_walk_z(t):
    if t <= T_WALK_START:
        return Z_START_L1
    if t < T_HOLD_A:
        beat = (t - T_WALK_START) * KF / STEP_FRAMES
        if beat < 1.0:
            return Z_START_L1 + 0.5 * STEP_LENGTH * beat ** 2
        # Shift weight slowly onto the planted boot, then drive through the next step.
        beat -= 0.28 * math.sin(2 * math.pi * beat) / (2 * math.pi)
        remaining = MARCH_STEPS - beat
        return Z_ICONIC_L1 - STEP_LENGTH * remaining * (1 - max(0, 1 - remaining / 0.32) ** 2)
    if t <= T_HOLD_B:
        return Z_ICONIC_L1
    beat = (t - T_HOLD_B) * KF / EXIT_FRAMES
    return Z_ICONIC_L1 + STEP_LENGTH * beat * (1 - max(0, 1 - beat / 0.4) ** 2)


L4_START_Z = lead_walk_z(T_AURA_HIT) + 8.0
L4_START = (-4.5, 0.42, L4_START_Z)
L4_ROADSIDE = (-40.0, 0.0, L4_START_Z + 5.0)


def walker_position(slot_idx, t):
    return 0.0, lead_walk_z(t) - slot_idx * WALKER_SPACING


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


def brace_pose(lean, bow, shoulder, spread, elbow, twist):
    pose = {"waist": [lean * 0.30, 0, 0], "chest": [lean * 0.70, 0, 0], "head": [bow, 0, 0]}
    for side, sign in (("L", 1), ("R", -1)):
        pose["arm1" + side] = [twist, sign * shoulder, -sign * spread]
        pose["arm2" + side] = [0, -sign * elbow, 0]
    return pose


# Drop the head between the fists, drive the elbows down, then absorb the recoil.
BRACE_KEYS = [
    (0, 0.08, brace_pose(4, -4, 12, 54, 28, 0)),
    (5, 0.17, brace_pose(15, 7, 25, 32, 67, -16)),
    (11, 0.39, brace_pose(33, 20, -66, 69, 117, -16)),
    (14, 0.36, brace_pose(21, 12, -74, 70, 107, -12)),
    (17, 0.07, brace_pose(-21, -9, 37, 50, 66, -12)),
    (21, 0.16, brace_pose(-6, -3, 13, 65, 40, 0)),
    (25, 0.11, brace_pose(-10, 2, 21, 63, 44, 0)),
    (30, 0.24, brace_pose(15, -9, 10, 64, 56, 0)),
]


def brace_at(f):
    for (a, depth_a, pose_a), (b, depth_b, pose_b) in zip(BRACE_KEYS, BRACE_KEYS[1:]):
        if f <= b:
            u = smooth(span(f, a, b))
            return lerp(depth_a, depth_b, u), _lerp_pose(pose_a, pose_b, u)
    return BRACE_KEYS[-1][1:]


def foot_target(phase, step, length, ankle_y, hip_x, weight, stride_index, travel):
    # Stance subtracts the root travel. The other boot stays high until the last four keys.
    swing = phase >= 1
    u = phase - int(swing)
    half = 0.5 * step
    if swing:
        lift = smooth(span(u, 0.0, 0.56)) * (1 - smooth(span(u, 0.73, 1.0)))
        sweep = smooth(span(u, 0.14, 0.94))
        z = lerp(-half, half, sweep)
        pitch = lerp(20, -12, sweep) + 21 * weight * pulse(u, 0.32, 0.32, 0.36)
        rise = lerp(0.75, 0.18, sweep) + length * lerp(0.19 * math.sin(math.pi * u), 0.44 * lift, weight)
    else:
        z = half - step * u
        heel = 1 - smooth(span(u, 0, 0.20))
        toe = smooth(span(u, 0.73, 1))
        pitch = 20 * toe - 12 * heel
        rise = 0.75 * toe + 0.18 * heel
    x = hip_x
    if stride_index < 1 or (stride_index < 2 and swing):
        # Start from a wide stance. Each foot narrows its track only while airborne.
        wide = 1 - smooth(span(u, 0, 0.86)) if swing else 1
        x += math.copysign(1.8 * wide, hip_x)
        if swing:
            if stride_index < 1:
                z += half * wide
            pitch *= 1 - wide
            rise -= 0.75 * wide
        else:
            z = -travel
            pitch = rise = 0
    return [x, ankle_y + rise, z + 0.25], pitch


def walker_track(body_nodes, slot_idx):
    joints = _init_joints(body_nodes)
    waist = joints["waist"]
    root = joints["root"]
    waist_y = waist["t"][0][1]
    hip = joints["leg1L"]["t"][0]
    length = -sum(joints[part]["t"][0][1] for part in ("leg2L", "leg3L"))
    ankle_y = waist_y + hip[1] - length
    # Fit whole steps to each skeleton so the last heel strike always lands on the cover.
    travel = Z_ICONIC_L1 - Z_START_L1
    steps = round(travel / (1.09 * length) + 0.5)
    step = travel / (steps - 0.5)
    for f in range(FRAMES):
        t = min(f / KF, T_CUT4)
        x, z = walker_position(slot_idx, t)
        root["t"][f] = [x, 0.42 * smooth(span(t, T_ZEBRA, T_ZEBRA + 0.12)), z]
        root["r"][f] = IDENTITY
        depth, brace = brace_at(f)
        distance = lead_walk_z(t) - Z_ICONIC_L1
        beat = distance / step
        if beat < 1 - steps:
            beat = -steps + math.sqrt(max(0, 2 * (distance + travel) / step))
        phase = (beat + (slot_idx != 1)) % 2
        weight = 1 - smooth(span(t, T_HOLD_A - 0.28, T_HOLD_A))
        walk = smooth(span(t, T_WALK_START, T_WALK_START + 0.32))
        cover = smooth(span(t, T_HOLD_A - 0.21, T_HOLD_A)) * (1 - smooth(span(t, T_HOLD_B, T_HOLD_B + 0.30)))
        swing = math.cos(math.pi * phase)
        load = pulse(phase % 1, 0.16, 0.16, 0.30) * weight
        stride = swing * (1.06, 0.92, 1.0)[slot_idx]
        lean = 4 + 6 * weight + 9 * load - 3 * cover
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
        _apply_pose(joints, f, _lerp_pose(brace, upper, walk))
        waist["t"][f][0] = -0.62 * math.sin(math.pi * phase) * walk
        waist["t"][f][2] = 0.38 * cover
        drop = 0.045 + 0.12 * swing ** 2 + weight * (0.05 + 0.13 * load)
        height = waist_y - length * lerp(depth, drop * (1 - cover), walk)
        feet = {}
        for side, sign in (("L", 1), ("R", -1)):
            joint = joints["leg1" + side]["t"][f]
            p = phase if side == "L" else (phase + 1) % 2
            target, pitch = foot_target(p, step, length, ankle_y, joint[0], weight, steps + beat, distance + travel)
            local = add3(waist["t"][f], kit.apply3(joint, waist["r"][f]))
            reach = -sum(joints[part + side]["t"][f][1] for part in ("leg2", "leg3"))
            dy = math.sqrt(max(0, (0.999 * reach) ** 2 - (target[0] - local[0]) ** 2 - (target[2] - local[2]) ** 2))
            height = min(height, target[1] + dy - (local[1] - waist_y))
            feet[side] = target, author.euler([pitch, sign * 12 * (1 - walk), 0])
        waist["t"][f][1] = height
        for side, (target, rotation) in feet.items():
            kit.place_foot(joints, side, f, target, foot_frame=rotation)
    return [joints[n["name"]] for n in body_nodes]



DEF_BRACE_POSE = {
    "waist": [20.0, 0.0, 0.0],
    "chest": [8.0, 0.0, 0.0],
    "head":  [-18.0, 0.0, 0.0],
    "arm1L": [6.0, -34.0, -56.0],
    "arm2L": [0.0, -42.0, 0.0],
    "arm1R": [6.0, 34.0, 56.0],
    "arm2R": [0.0, 42.0, 0.0],
    "leg1L": [-28.0, 0.0, 10.0],
    "leg2L": [46.0, 0.0, 0.0],
    "leg3L": [-18.0, 0.0, 0.0],
    "leg1R": [-28.0, 0.0, -10.0],
    "leg2R": [46.0, 0.0, 0.0],
    "leg3R": [-18.0, 0.0, 0.0],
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


def def_scratch_pose(scratch_wiggle, look_yaw):
    return {
        "waist": [-10.0, 0.0, 3.0],
        "chest": [6.0, -4.0, 4.0],
        "head":  [6.0 + 3.0 * scratch_wiggle, look_yaw, 12.0 + 4.0 * scratch_wiggle],
        # Left arm resting casually on the grass beside L4
        "arm1L": [24.0, 22.0, -62.0],
        "arm2L": [0.0, -14.0, 0.0],
        "arm3L": [0.0, 0.0, 0.0],
        "arm1R": [-92.0 + 4.0 * scratch_wiggle, 12.0, -48.0 - 3.0 * scratch_wiggle],
        "arm2R": [0.0, 88.0 + 9.0 * scratch_wiggle, 0.0],
        "arm3R": [0.0, 8.0 * scratch_wiggle, -10.0],
        # Clean splayed sitting legs on grass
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


def defender_track(body_nodes):
    joints = _init_joints(body_nodes)
    root = joints["root"]
    waist_y = joints["waist"]["t"][0][1]
    leg_length = -sum(joints[n]["t"][0][1] for n in ("leg2L", "leg3L"))
    seat = 3.05
    hit = k(T_AURA_HIT)
    land = k(T_L4_LAND)
    poses = [
        (0, DEF_BRACE_POSE),
        (3, fall_pose((0, 0, 8), (-21, -12, 9), (29, 6, -5),
                      (-45, 15, 52), (-24, 49, 72), (-23, 46, -14, 16), (-30, 48, -12, 7))),
        (7, fall_pose((-18, 0, 10), (-14, -14, 2), (-8, 14, -6),
                      (-33, -38, 23), (-54, 5, 32), (-14, 51, 13, 14), (-56, 64, 18, 8))),
        (12, fall_pose((-26, 0, 5), (-8, -6, -3), (10, 9, 2),
                       (-10, -23, 18), (-43, -15, 29), (-30, 34, 6, 12), (-73, 43, 10, 6))),
        (land - hit - 2, fall_pose((-19, 0, -6), (2, 10, -2), (15, -8, 3),
                                    (21, 34, 19), (-38, 15, 33), (-67, 32, -6, 16), (-82, 23, 0, 9))),
        (land - hit + 1, fall_pose((-23, 0, -7), (-9, 6, 4), (22, -4, 0),
                                    (29, 61, 24), (-29, 34, 40), (-74, 22, -5, 14), (-90, 20, -5, 9))),
        (land - hit + 5, fall_pose((-12, 0, -2), (18, -4, -2), (12, 5, 0),
                                    (20, 65, 24), (-16, 50, 51), (-81, 24, 5, 14), (-90, 36, 4, 10))),
        (land - hit + 13, DEF_SIT_WATCH),
    ]
    tracks = {name: kit.pose_track([(hit + dt, list(pose[name])) for dt, pose in poses], FRAMES)
              for name in DEF_BRACE_POSE}
    launch = waist_y - 0.12 * leg_length
    flight = land - hit
    slide_frames = 6
    for f in range(FRAMES):
        t = f / KF
        if f < hit:
            brace = smooth(span(t, T_CUT1, T_AURA_HIT - 0.08))
            root["t"][f] = [L4_START[0], 0.42 * smooth(span(t, T_ZEBRA, T_ZEBRA + 0.12)), L4_START_Z]
            root["r"][f] = kit.yaw(154)
            joints["waist"]["t"][f][1] = lerp(waist_y, launch, brace)
            _apply_pose(joints, f, _lerp_pose(POISE_STAND, DEF_BRACE_POSE, brace))
        elif t < T_CUT4:
            # Constant lateral velocity in flight, then a short friction slide.
            u = span(f, hit, land)
            slide = ease_out(span(f, land, land + slide_frames), 2)
            travel = (flight * u + 0.5 * slide_frames * slide) / (flight + 0.5 * slide_frames)
            root["t"][f] = lerp3(L4_START, L4_ROADSIDE, travel)
            yaw = 154 - 30 * smooth(span(f, hit + 1, land + 3))
            root["r"][f] = kit.yaw(yaw)
            height = lerp(launch, seat, u) + 20 * u * (1 - u)
            height += 0.65 * pulse(f, land + 2, 2, 4)
            joints["waist"]["t"][f][1] = height
            pose = {name: track[f] for name, track in tracks.items()}
            pose["head"][1] -= 54 * smooth(span(t, T_CUT2, T_CUT3 + 0.18))
            _apply_pose(joints, f, pose)
        else:
            root["t"][f] = list(L4_ROADSIDE)
            root["r"][f] = kit.yaw(124)
            joints["waist"]["t"][f][1] = seat
            u_raise = smooth(span(t, T_CUT4 + 0.08, T_CUT4 + 0.36))
            wiggle = math.sin((t - (T_CUT4 + 0.34)) * 2.0 * math.pi * 3.0) if t >= T_CUT4 + 0.34 else 0.0
            look_yaw = lerp(-18.0, 14.0, smooth(span(t, T_CUT4 + 0.38, T_CUT4 + 1.05)))
            _apply_pose(joints, f, _lerp_pose(DEF_SIT_WATCH, def_scratch_pose(wiggle, look_yaw), u_raise))

        if f >= land - 5:
            for side in ("L", "R"):
                support_heel(joints, side, f)

    return [joints[n["name"]] for n in body_nodes]


def player_nsbca(body_nodes):
    """Pack all 4 player animations (L1, L2, L3, L4) into one pcm NSBCA."""
    t_l1 = walker_track(body_nodes, 0)
    t_l2 = walker_track(body_nodes, 1)
    t_l3 = walker_track(body_nodes, 2)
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
    ahead = lerp(6.2, 10.1, smooth(span(t, T_CUT2, T_CUT3)))
    return [0.0, 2.45 + 0.25 * math.sin(t * 5.0), lead_walk_z(t) + ahead]


def ball_track():
    t_list, r_list, s_list = [], [], []
    spin_ang = 0.0
    prev_z = ball_position(0)[2]
    for f in range(FRAMES):
        t = f / KF
        if t < T_CUT4:
            pos = ball_position(t)
        else:
            pos = [0.0, 2.4, 145.0]
        dz = pos[2] - prev_z
        prev_z = pos[2]
        spin_ang += dz * 22.0
        t_list.append(pos)
        r_list.append(author.euler([spin_ang, 0.0, 0.0]))
        s_list.append([1.0, 1.0, 1.0])
    return t_list, r_list, s_list



def aura_intensity(t):
    rise = smooth(span(t, T_AURA - 1 / KF, T_AURA + 0.21))
    dissipate = 1.0 - smooth(span(t, T_HOLD_A - 0.18, T_HOLD_A + 0.10))
    return rise * dissipate


def camera_at(cut_nn, t):
    if cut_nn == "00":
        u = smooth(span(t, T_CUT0, T_CUT1))
        z = lead_walk_z(t)
        return [lerp(-30, -35, u), lerp(15, 17, u), z + lerp(32, 29, u)], [0, 12, z - 12]
    if cut_nn == "01":
        u = smooth(span(t, T_CUT1, T_CUT2))
        follow = smooth(span(t, T_AURA_HIT - 0.14, T_L4_LAND + 0.10))
        eye = [lerp(-25, -46, follow), lerp(15, 19, u), L4_START_Z + lerp(46, 66, follow)]
        look = [lerp(-2, -20, follow), lerp(12, 10.5, follow), L4_START_Z + lerp(-7, 4, follow)]
        return eye, look

    eye = [-66, 14.8, CROSSING_Z_CENTER]
    look = [0, 13.4, CROSSING_Z_CENTER]
    if cut_nn == "02":
        u = smooth(span(t, T_CUT2 + 0.20, T_CUT3))
        start_eye = [L4_ROADSIDE[0] - 20, 12.5, L4_ROADSIDE[2] - 14]
        start_look = [-6, 11.5, L4_ROADSIDE[2] + 9]
        return lerp3(start_eye, eye, u), lerp3(start_look, look, u)
    if cut_nn == "03":
        return eye, look

    u = smooth(span(t, T_CUT4, T_END))
    eye = [L4_ROADSIDE[0] + lerp(24.0, 22.0, u), lerp(12.2, 11.8, u), L4_ROADSIDE[2] - lerp(19.0, 17.0, u)]
    look = [L4_ROADSIDE[0] + 0.0, 9.8, L4_ROADSIDE[2] + 0.5]
    return eye, look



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
    road = Part("road", "abbey_road", art.crossing_pad_mesh(), poly_id=1, depthUpdate=True, repeat=(True, True))
    zebra = Part("zebra", "abbey_zebra", art.zebra_stripes_mesh(), poly_id=2, depthUpdate=True)
    pole_l = Part("pole_l", "abbey_beacon", art.belisha_pole_mesh(), poly_id=3, depthUpdate=True)
    pole_r = Part("pole_r", "abbey_beacon", art.belisha_pole_mesh(), poly_id=4, depthUpdate=True)
    globe_l = Part("globe_l", "abbey_globe", art.belisha_globe_mesh(), poly_id=5, depthUpdate=True, emissive=True)
    globe_r = Part("globe_r", "abbey_globe", art.belisha_globe_mesh(), poly_id=6, depthUpdate=True, emissive=True)

    beacon_l_pos = [32.0, 0.0, CROSSING_Z_CENTER - 52.0]
    beacon_r_pos = [32.0, 0.0, CROSSING_Z_CENTER + 52.0]

    for f in range(FRAMES):
        t = f / KF
        if t < T_ZEBRA:
            continue

        u_mat = smooth(span(t, T_ZEBRA, T_ZEBRA + 0.38))
        a_stage = 31 if t < T_CUT4 else round(lerp(31, 20, smooth(span(t, T_CUT4 + 0.25, T_END))))
        road.show(f, [0.0, 0.0, 0.0], IDENTITY, [lerp(0.12, 1.0, u_mat), 1.0, 1.0], round(a_stage * u_mat))
        zebra.show(f, [0.0, 0.0, 0.0], IDENTITY, [lerp(0.10, 1.0, ease_out(u_mat, 1.8)), 1.0, 1.0], round(a_stage * u_mat))

        u_pole = ease_out(span(t, T_ZEBRA + 0.10, T_ZEBRA + 0.45), 2.0)
        py = lerp(-28.0, 0.0, u_pole)
        if u_pole > 0.01:
            pole_l.show(f, [beacon_l_pos[0], py, beacon_l_pos[2]], IDENTITY, 1.0, a_stage)
            pole_r.show(f, [beacon_r_pos[0], py, beacon_r_pos[2]], IDENTITY, 1.0, a_stage)
            g_pulse = 0.94 + 0.11 * math.sin(t * 7.5)
            globe_l.show(f, [beacon_l_pos[0], py, beacon_l_pos[2]], IDENTITY, g_pulse, a_stage)
            globe_r.show(f, [beacon_r_pos[0], py, beacon_r_pos[2]], IDENTITY, g_pulse, a_stage)

    return [road, zebra, pole_l, pole_r, globe_l, globe_r]


def shared_aura_effect():
    p_outer = [
        Part(f"au_o{i}", "aura_psy", art.tapered_aura_bell_mesh(10.4, 8.6, 4.4, 34.5),
             poly_id=10 + i, depthUpdate=False, cull="back", repeat=(True, True),
             scroll_v=1.9, scroll_u=0.25 if i % 2 == 0 else -0.25, emissive=True)
        for i in range(3)
    ]
    p_inner = [
        Part(f"au_i{i}", "aura_psy", art.tapered_aura_bell_mesh(7.0, 5.6, 3.0, 28.5),
             poly_id=13 + i, depthUpdate=False, repeat=(True, True),
             scroll_v=2.7, scroll_u=-0.35 if i % 2 == 0 else 0.35, emissive=True)
        for i in range(3)
    ]
    shared_dome = Part("sh_dome", "aura_psy", art.shared_aura_dome_mesh(),
                       poly_id=16, depthUpdate=False, cull="back", repeat=(True, True),
                       scroll_v=1.6, scroll_u=0.18, emissive=True)
    floor_pool = Part("fl_pool", "aura_ring", art.ground_aura_pool_mesh(22.0, 36.0),
                      poly_id=17, depthUpdate=False, repeat=(True, False), scroll_u=0.45, emissive=True)

    # Summoning vertical light pillars (Cut 00)
    pillars = [
        Part(f"pil{i}", "aura_psy", art.summon_pillar_mesh(8.5, 88.0),
             poly_id=18 + i, depthUpdate=False, repeat=(True, True), scroll_v=2.8, emissive=True)
        for i in range(3)
    ]

    psy_rings = [
        Part(f"psyr{i}", "aura_ring", art.aura_ring_mesh(10.0, 26.0),
             poly_id=21 + i, depthUpdate=False, repeat=(True, False), scroll_u=0.7 * (1 if i % 2 == 0 else -1), emissive=True)
        for i in range(3)
    ]
    ring_sum = Part("ring_sum", "aura_ring", art.aura_ring_mesh(10.0, 30.0),
                    poly_id=24, depthUpdate=False, repeat=(True, False), emissive=True)
    press_dome = Part("press_d", "aura_ring", art.pressure_wave_dome_mesh(22.0, 18.0),
                      poly_id=25, depthUpdate=False, repeat=(True, False), scroll_u=1.0, emissive=True)

    for f in range(FRAMES):
        t = f / KF
        if t >= T_CUT4:
            continue

        for i, pil in enumerate(pillars):
            t0 = T_AURA + i / KF
            if t0 <= t <= t0 + 0.72:
                env = pulse(t, t0 + 0.11, 0.14, 0.48)
                px, pz = walker_position(i, t)
                sc_xz = lerp(1.30, 0.60, span(t, t0, t0 + 0.72))
                pil.show(f, [px, 0.2, pz], author.euler([0.0, t * 90.0 + i * 110.0, 0.0]), [sc_xz, 1.0, sc_xz], 29.0 * env)

        if T_ZEBRA - 0.04 <= t <= T_ZEBRA + 0.68:
            u = span(t, T_ZEBRA - 0.04, T_ZEBRA + 0.68)
            sc = lerp(0.35, 3.6, ease_out(u, 1.6))
            _, z_mid = walker_position(1, t)
            ring_sum.show(f, [0.0, 0.75, z_mid], author.euler([0.0, t * 55.0, 0.0]), [sc, 1.0, sc], 30.0 * (1.0 - ease_in(u, 1.5)))

        aura_env = aura_intensity(t)
        push_surge = 0.38 * pulse(t, T_AURA_HIT, 0.30, 0.45)

        if aura_env > 0.01:
            for i in range(3):
                px, pz = walker_position(i, t)
                throb = 1.0 + 0.09 * math.sin(t * 9.5 + i * 2.1)
                diss_expand = 1.0 + 0.25 * smooth(span(t, T_HOLD_A - 0.18, T_HOLD_A + 0.10))
                sc_o = (1.02 + push_surge * 0.35) * throb * diss_expand
                sc_oy = (1.02 + push_surge * 0.25) * (1.0 + 0.06 * math.cos(t * 8.2 + i))
                a_o = min(26.0, (21.0 + 4.5 * push_surge) * aura_env)
                a_i = min(18.0, (9.5 + 4.5 * push_surge) * aura_env)
                p_outer[i].show(f, [px, 0.50, pz], author.euler([0.0, t * 72.0 * (1 if i % 2 == 0 else -1) + i * 120.0, 0.0]),
                                [sc_o, sc_oy, sc_o], a_o)
                p_inner[i].show(f, [px, 0.55, pz], author.euler([0.0, -t * 98.0 + i * 75.0, 0.0]),
                                [sc_o * 0.94, sc_oy * 1.04, sc_o * 0.94], a_i)

            u_sh = smooth(span(t, T_AURA, 0.85)) * aura_env
            x_mid, z_mid = walker_position(1, t)
            step_phase = (f - k(T_WALK_START)) % STEP_FRAMES
            stomp = pulse(step_phase, 2, 2, 8) if f >= k(T_WALK_START) + STEP_FRAMES else 0
            throb = 1.0 + 0.07 * math.sin(t * 7.8)
            diss_expand = 1.0 + 0.22 * smooth(span(t, T_HOLD_A - 0.18, T_HOLD_A + 0.10))
            sc_x = (1.00 + push_surge * 0.42) * throb * diss_expand
            sc_y = 1.00 + push_surge * 0.28
            shared_dome.show(f, [x_mid, 0.55, z_mid], IDENTITY, [sc_x, sc_y, 1.05 * throb * diss_expand],
                             min(25.0, (20.0 + 4.5 * push_surge) * u_sh))
            floor_pool.show(f, [x_mid, 0.65, z_mid], IDENTITY, [sc_x * (1.05 + 0.32 * stomp), 1.0, (1.06 + 0.14 * stomp) * diss_expand],
                            min(24.0, (16 + 8 * stomp + 5.0 * push_surge) * u_sh))

        if t >= 0.55 and aura_env > 0.01:
            _, z_mid = walker_position(1, t)
            tilts = ((16.0, 0.0, 10.0), (-14.0, 0.0, -12.0), (0.0, 0.0, 0.0))
            heights = (13.0, 17.0, 0.80)
            for idx, pr in enumerate(psy_rings):
                cyc = ((t - 0.55) * 1.35 + idx / 3.0) % 1.0
                sc = lerp(0.55, 2.35 + 0.45 * push_surge, ease_out(cyc, 1.35))
                a = 21.0 * (1.0 - cyc) * smooth(min(1.0, cyc * 6.0)) * aura_env
                tx, ty, tz = tilts[idx]
                pr.show(f, [0.0, heights[idx], z_mid], author.euler([tx, ty + cyc * 90.0, tz]), [sc, 1.0, sc * 1.35], a)

        if T_AURA_HIT - 0.10 <= t <= T_AURA_HIT + 0.35:
            u = span(t, T_AURA_HIT - 0.10, T_AURA_HIT + 0.35)
            _, z_l1 = walker_position(0, t)
            wz = lerp(z_l1 + 2.0, L4_START_Z + 18.0, ease_out(u, 1.45))
            sc = lerp(0.35, 1.60, ease_out(u, 1.4))
            a = 15.0 * math.sin(u * math.pi) ** 1.4
            press_dome.show(f, [0.0, 13.5, wz], author.euler([0.0, 0.0, t * 140.0]), [sc, sc * 0.90, sc], a)

    return p_outer + p_inner + [shared_dome, floor_pool] + pillars + psy_rings + [ring_sum, press_dome]


def atmosphere_and_payoff_effect():
    motes = [Part(f"mote{i}", "aura_mote", art.billboard_quad(5.4, 5.4), poly_id=28 + i, depthUpdate=False, emissive=True)
             for i in range(10)]
    ball_halo = Part("bhalo", "aura_mote", art.billboard_quad(8.2, 8.2), poly_id=38, depthUpdate=False, emissive=True)
    diss_flash = Part("bloom", "aura_mote", art.billboard_quad(74.0, 42.0), poly_id=39, depthUpdate=False, emissive=True)

    for f in range(FRAMES):
        t = f / KF
        cut_nn = "00" if t < T_CUT1 else ("01" if t < T_CUT2 else ("02" if t < T_CUT3 else ("03" if t < T_CUT4 else "04")))
        eye, _ = camera_at(cut_nn, t)

        if t < T_CUT4:
            _, z_mid = walker_position(1, t)
            mote_env = smooth(span(t, T_AURA, T_AURA + 0.22)) * (1.0 - smooth(span(t, T_HOLD_A - 0.10, T_HOLD_A + 0.35)))
            if mote_env > 0.01:
                for i, mt in enumerate(motes):
                    phase = (t * 0.78 + i * 0.137) % 1.0
                    ang = i * 1.9 + t * 1.2
                    ox = math.cos(ang) * (9.5 + (i % 3) * 6.0)
                    oz = z_mid + ((i - 4.5) * 6.5) + math.sin(ang) * 4.0
                    oy = lerp(1.5, 40.0, phase)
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
        "abbey_road": art.tarmac_texture,
        "abbey_zebra": art.zebra_texture,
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
    return model, kit.clip_table(ranges, SPEED), motion, fades, uv_anim


EFFECTS = (1, 2, 3)


def clips(suffix, camera=False):
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)
    ranges, at = [], 0
    for nn, start, end in CUTS:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, SPEED)


def player_clips():
    ranges = [(f"{nn}_at_s0", start, end) for nn, start, end in CUTS]
    ranges += [(f"{nn}_at_b0", start + FRAMES, end + FRAMES) for nn, start, end in CUTS]
    ranges += [(f"{nn}_at_b1", start + 2 * FRAMES, end + 2 * FRAMES) for nn, start, end in CUTS]
    ranges += [(f"{nn}_df_s0", start + 3 * FRAMES, end + 3 * FRAMES) for nn, start, end in CUTS]
    return kit.clip_table(ranges, SPEED)


def camera_motion(rig_nodes):
    shots = []
    for nn, start, end in CUTS:
        cut = [camera_at(nn, f / KF) for f in range(start, end)]
        (eye, target), (eye0, target0) = cut[-1], cut[-2] if len(cut) > 1 else cut[-1]
        cut.append((add3(eye, sub3(eye, eye0)), add3(target, sub3(target, target0))))
        shots.extend(cut)
    frames = len(shots)
    joints = []
    for node in rig_nodes:
        if node["name"] == "eye":
            t = [eye for eye, _ in shots]
        elif node["name"] == "lookat":
            t = [target for _, target in shots]
        elif node["name"] == "roll":
            t = [[0, 1, 0]] * frames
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
            ("02.nsbca", player_nsbca(nodes)),
            ("03.bin", b""),
            ("04.bin", b""),
            ("05.bin", b""),
        ])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


def cut_events(start, end):
    sounds = [
        (2, "gather"),
        (k(T_AURA), "aura"),
        (k(T_AURA_HIT), "knock"),
        (k(T_L4_LAND), "land"),
        (k(T_HOLD_A), "pose"),
        (k(T_CUT4) + 11, "puzzle"),
    ]
    for step in range(1, MARCH_STEPS):
        frame = k(T_WALK_START) + step * STEP_FRAMES
        if frame != k(T_AURA_HIT):
            sounds.append((frame, "stomp_l" if step % 2 else "stomp_r"))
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
            tick = round((frame - start) / SPEED)
            lines.append(f"        at_frame {tick} {{\n")
            lines.extend(f"            {command}\n" for command in commands)
            lines.append("        }\n")
    return "".join(lines)


def act_script():
    last = CUTS[-1][0]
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
    set_player_pos L4, 0, 0.0, 0.0, 0.0
    wait_chars_loaded &
    load_ball 0, 1
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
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
    set &L5, sub(op_4005("{last}_cm"), 10)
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

        extra = cut_events(start, end)
        if nn == last:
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
    doc = game.load()
    commands = doc["commands"]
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
        "growthType": 102,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    return game.save(doc)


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
        res = teach.teach_move(args.player, SLOT, level=1)
        print(f"taught {res['cmd_name']} ({res['cmd_id']}) to {res['nickname']} ({res['unitNo']}) slot {res['slot']}")


if __name__ == "__main__":
    main()
