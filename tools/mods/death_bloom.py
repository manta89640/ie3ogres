#!/usr/bin/env python3
"""Mod recipe for デスブルーム (Death Bloom), a 林 long shoot. The ball rises spinning on witch vines in front of the
player; he leaps, kicks it with his rear leg (it bends and freezes inside a mirror shell), spins and strikes its side.
Dark green roots grow out of the impact point and push the ball across a cursed field, nightshade flowers blooming
along them. Usage: death_bloom.py [--dry-run]; then `make mod`."""

import argparse
import math
import os
import struct
import zlib
from typing import NamedTuple

import death_bloom_art as art
import hissatsu_kit as kit
import teach_move as teach
from hissatsu_kit import DATA, add3, sub3, scale3, lerp, lerp3, smooth, span, ease_in, ease_out, clamp01, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 475
ACT = 109910
NAME = "デスブルーム"
DESCRIPTION = "[林/はやし]　ＴＰ６１　[１人/ひとり]　ロング\nシュート[技/わざ]"
DEFAULT_PLAYER = 10  # ごうえんじ
SOUND_BANK = "3D_9910"

KF = 30  # keyed frames per second; clips play at 0.5, two screen frames per keyed frame
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


T_LIFT0, T_LIFT1, T_CROUCH, T_JUMP = 0.28, 1.02, 1.24, 1.54
T_COIL1, T_COCK1, T_K1, T_FREEZE = 2.08, 2.24, 2.34, 2.56
T_TUCK, T_COIL2, T_COCK2, T_K2, T_RELEASE = 2.78, 3.10, 3.22, 3.32, 3.64
T_SURGE1, T_SURGE2, T_LUNGE = 4.24, 4.86, 5.18
ACT_CUTS = [("00", 0.0, 1.88), ("01", 1.88, 3.00), ("02", 3.00, 3.92), ("03", 3.92, 4.64), ("04", 4.64, 5.16),
            ("05", 5.16, 5.66)]
A_END = ACT_CUTS[-1][2]
ACT_FRAMES = k(A_END) + 2


def act_cut_time(nn, edge=1):
    return next(c for c in ACT_CUTS if c[0] == nn)[edge]


# ---------------------------------------------------------------- ball path

BALL_R = 2.0
REST = [0.0, 2.0, 6.5]
HOVER = [0.0, 13.0, 9.0]
PIVOT = [0.0, 11.5, 0.0]
JUMP_SCALE = 2.5
BASE_RISE = 25.6
EXTRA_LIFT = BASE_RISE * (JUMP_SCALE - 1.0)
AIR = [0.0, 34.0 + EXTRA_LIFT, 9.0]
FROZEN = [0.0, 35.5 + EXTRA_LIFT, 17.0]
DRIVE = 1.6
START = add3(FROZEN, [0.0, 0.0, DRIVE])
VINE_TOP = HOVER[1] - BALL_R


def _burst(a, peak, rise, fall):
    if a < peak - rise * 2.5 or a > peak + fall * 3.0:
        return 0.0
    sigma = rise if a < peak else fall
    return math.exp(-((a - peak) / sigma) ** 2)


def shot_speed(a):
    tau = max(0.0, a - T_RELEASE)
    launch = 135.0 * math.exp(-tau / 0.16)
    surge1 = 54.0 * _burst(a, T_SURGE1, 0.07, 0.16)
    surge2 = 58.0 * _burst(a, T_SURGE2, 0.07, 0.16)
    break_free = 185.0 * ease_in(span(a, T_LUNGE, A_END), 1.6)
    return 202.0 + launch + surge1 + surge2 + break_free


def _distance_table(step=1 / 600):
    table, d, t = [0.0], 0.0, T_RELEASE
    while t < A_END + 0.2:
        d += shot_speed(t + step / 2) * step
        t += step
        table.append(d)
    return table, step


DIST, DIST_STEP = _distance_table()


def shot_dist(t):
    if t <= T_RELEASE:
        return 0.0
    x = (t - T_RELEASE) / DIST_STEP
    i = min(len(DIST) - 2, int(x))
    return lerp(DIST[i], DIST[i + 1], x - i)


D_END = shot_dist(A_END)


def _raw_path(w):
    sway = smooth(clamp01(w / 72.0))
    x = 20.0 * math.sin(2 * math.pi * w / 360.0) * sway
    dive = (START[1] - 11.2) * (1.0 - clamp01(w / 136.0)) ** 2.2
    wave = 2.4 * math.sin(w / 48.0) * smooth(clamp01((w - 70.0) / 100.0))
    lift = 3.2 * ease_in(clamp01((w - 340.0) / 130.0), 1.6)
    return [x, 11.2 + dive + wave + lift, START[2] + w]


def _path_table():
    s, w, prev = 0.0, 0.0, START
    table = [START]
    while s < D_END + 200:
        w += 0.25
        p = _raw_path(w)
        s += math.dist(p, prev)
        prev = p
        while len(table) <= s:
            table.append(p)
    return table


PATH = _path_table()


def path(s):
    s = max(0.0, s)
    i = min(len(PATH) - 2, int(s))
    return lerp3(PATH[i], PATH[i + 1], s - i)


def path_frame(s):
    tangent = kit.unit(sub3(path(s + 1.5), path(s - 1.5)) if s > 1.5 else sub3(path(3.0), path(0.0)))
    side = kit.unit(kit.cross([0.0, 1.0, 0.0], tangent))
    return tangent, side, kit.cross(tangent, side)


def ball_path(t, real_t=None):
    rt = t if real_t is None else real_t
    if t < T_LIFT0 + 0.2:
        tremble = 0.12 * math.sin(rt * 90) * span(t, T_LIFT0, T_LIFT0 + 0.2)
        return [REST[0] + tremble, REST[1], REST[2]]
    if t < T_LIFT1:
        u = span(t, T_LIFT0 + 0.2, T_LIFT1)
        sway = 0.7 * math.sin(t * 7.0) * math.sin(math.pi * u)
        return [sway, lerp(REST[1], HOVER[1], smooth(u)), lerp(REST[2], HOVER[2], smooth(u))]
    if t < T_K1:
        rise = smooth(span(t, T_CROUCH, T_COIL1))
        bob = 0.4 * math.sin((t - T_LIFT1) * 6.0) * (1 - rise)
        charge = span(t, act_cut_time("01", 1), T_K1)
        vib = 0.18 * charge * math.sin(rt * 110.0)
        draw = -0.35 * ease_out(span(t, T_COIL1, T_COCK1), 2)
        return add3(lerp3(HOVER, AIR, rise), [vib, bob + 0.12 * charge * math.cos(rt * 95.0), draw])
    if t < T_FREEZE:
        u = span(t, T_K1 + 0.03, T_FREEZE)
        return lerp3(add3(AIR, [0.0, 0.0, 0.6 * span(t, T_K1, T_K1 + 0.03)]), FROZEN, ease_out(u, 1.5))
    if t < T_K2:
        return list(FROZEN)
    if t < T_RELEASE:
        u = span(t, T_K2, T_RELEASE)
        u_rt = span(rt, real_time(T_K2), real_time(T_RELEASE))
        shake = 0.22 + 0.52 * ease_in(u_rt, 1.2)
        return add3(FROZEN, [shake * math.sin(rt * 155), shake * math.cos(rt * 170), DRIVE * ease_in(u, 2.0)])
    return path(shot_dist(t))


BALL_TILT = author.euler([0.0, 0.0, 22.0])


def ball_track():
    spin_y = spin_x = 0.0
    positions, rotations, scales = [], [], []
    frozen = None
    prev_a = 0.0
    for f in range(FRAMES):
        rt = f / KF
        a = action_time(rt)
        da = max(0.0, a - prev_a)
        prev_a = a
        positions.append(ball_path(a, rt))
        if a < T_K1:
            spin_y += (900.0 * smooth(span(a, T_LIFT0, T_LIFT1)) + 450.0 * span(a, T_CROUCH, T_K1)) * da
            rotation = author.mul3(author.euler([0.0, spin_y, 0.0]), BALL_TILT)
        elif a < T_FREEZE:
            spin_x += 1700.0 * da
            rotation = author.euler([spin_x, 0.0, 0.0])
        elif a < T_RELEASE:
            frozen = frozen or author.euler([spin_x, 0.0, 0.0])
            rotation = frozen
        else:
            spin_x += 2800.0 * da
            tangent, _, _ = path_frame(shot_dist(a))
            rotation = author.mul3(author.euler([spin_x, 0.0, 0.0]), kit.aim(tangent))
        rotations.append(rotation)
        scales.append(ball_scale(a, rt))
    return positions, rotations, scales


def ball_scale(t, real_t=None):
    rt = t if real_t is None else real_t
    if T_K1 <= t < T_K1 + 0.26:
        a = t - T_K1
        if a <= 0.015:
            return [1.68, 1.68, 0.34]
        u = span(a, 0.015, 0.26)
        wobble = math.cos(u * math.pi * 2.5) * (1 - u) ** 1.4
        return [1 + 0.68 * wobble, 1 + 0.68 * wobble, 1 - 0.66 * wobble]
    if T_K2 <= t < T_RELEASE:
        u_rt = span(rt, real_time(T_K2), real_time(T_RELEASE))
        throb = (0.06 + 0.09 * u_rt) * math.sin(rt * 95.0)
        return [0.46 - 0.08 * u_rt - throb, 1.50 + 0.12 * u_rt + throb, 1.50 + 0.12 * u_rt + throb]
    if T_RELEASE <= t < T_RELEASE + 0.18:
        u = span(t, T_RELEASE, T_RELEASE + 0.18)
        stretch = lerp(0.88, 0.55, ease_out(u, 1.4))
        return [1 - 0.34 * stretch, 1 - 0.34 * stretch, 1 + stretch]
    if t >= T_RELEASE + 0.18:
        surge = 0.20 * (_burst(t, T_SURGE1, 0.07, 0.16) + _burst(t, T_SURGE2, 0.07, 0.16)
                        + ease_in(span(t, T_LUNGE, A_END), 1.5))
        return [0.82 - 0.05 * surge, 0.82 - 0.05 * surge, 1.55 + surge]
    return [1.0, 1.0, 1.0]


# ---------------------------------------------------------------- the player

FOOT_Y = 1.45
LEFT_FOOT = [2.6, FOOT_Y, 0.5]
RIGHT_FOOT = [-2.6, FOOT_Y, -0.3]
CONTACT1 = [AIR[0], AIR[1], AIR[2] - BALL_R - 0.4]
CONTACT2 = [FROZEN[0], FROZEN[1], FROZEN[2] - BALL_R - 0.4]


def arm(side, down, forward, elbow=20):
    """Shoulder lowered `down` degrees from the T-pose and swung `forward`, elbow bent forward."""
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0, sign * forward, sign * down], f"arm2{side}": [0, sign * elbow, 0]}


def arms(left, right):
    return {**arm("L", *left), **arm("R", *right)}


BODY_KEYS = [
    (0.00, {"waist": [4, 0, 0], "chest": [-6, 0, 0], **arms((72, -6, 18), (72, 6, 18))}),
    (T_LIFT0, {"waist": [5, -6, 0], "chest": [-6, 4, 0], **arms((74, -10, 22), (60, 30, 14))}),
    (T_LIFT0 + 0.3, {"waist": [8, -12, 0], "chest": [2, 8, 0], **arms((76, -18, 28), (30, 72, 6))}),
    (T_LIFT1, {"waist": [-2, -14, 0], "chest": [-10, 10, 0], **arms((64, -30, 44), (-8, 82, 26))}),
    (T_CROUCH, {"waist": [26, 0, 0], "chest": [10, 0, 0], **arms((64, -46, 36), (64, -46, 36))}),
    (T_JUMP - 0.04, {"waist": [30, 0, 0], "chest": [12, 0, 0], **arms((68, -52, 40), (68, -52, 40))}),
    (T_JUMP + 0.12, {"waist": [-16, 0, 0], "chest": [-10, 0, 0], **arms((-62, 42, 16), (-62, 42, 16))}),
    (1.90, {"waist": [12, 18, -5], "chest": [8, -14, -3], **arms((24, 48, 44), (24, -46, 38))}),
    (T_COIL1, {"waist": [16, 28, -8], "chest": [12, -22, -5], **arms((16, 78, 44), (18, -80, 38))}),
    (T_COCK1, {"waist": [18, 34, -10], "chest": [14, -26, -6], **arms((12, 86, 48), (16, -88, 42))}),
    (T_K1, {"waist": [-34, -38, 12], "chest": [16, 28, 6], **arms((2, -68, 16), (6, 78, 12))}),
    (T_K1 + 0.18, {"waist": [-42, -52, 16], "chest": [18, 34, 8], **arms((-6, -80, 12), (-2, 86, 10))}),
    (T_TUCK, {"waist": [46, -10, 0], "chest": [28, 0, 0], **arms((48, 56, 118), (48, 56, 118))}),
    (T_TUCK + 0.18, {"waist": [42, 14, -6], "chest": [24, -10, -4], **arms((44, 52, 112), (44, 52, 112))}),
    (T_COIL2, {"waist": [16, 48, -10], "chest": [12, -38, -6], **arms((-10, 62, 34), (24, -66, 34))}),
    (T_COCK2, {"waist": [18, 58, -12], "chest": [14, -46, -8], **arms((-14, 70, 38), (22, -76, 36))}),
    (T_K2, {"waist": [-18, -28, 4], "chest": [10, 22, 4], **arms((-16, -42, 18), (20, 56, 18))}),
    (T_RELEASE - 0.03, {"waist": [-28, -48, 8], "chest": [16, 40, 6], **arms((-24, -58, 14), (14, 74, 14))}),
    (T_RELEASE + 0.20, {"waist": [-42, -66, 12], "chest": [-16, 26, 4], **arms((-48, -18, 24), (-40, 28, 24))}),
    (T_RELEASE + 0.36, {"waist": [-26, -44, 6], "chest": [-10, 14, 0], **arms((-24, 0, 38), (-18, 14, 38))}),
]
LEG_KEYS = [
    (0.00, {"leg1L": [-12, 0, 0], "leg2L": [8, 0, 0], "leg3L": [0, 0, 0],
            "leg1R": [14, 0, 0], "leg2R": [10, 0, 0], "leg3R": [0, 0, 0]}),
    (T_JUMP + 0.10, {"leg1L": [10, 0, 8], "leg2L": [8, 0, 0], "leg3L": [46, 0, 0],
                     "leg1R": [14, 0, -8], "leg2R": [10, 0, 0], "leg3R": [46, 0, 0]}),
    (1.90, {"leg1L": [-42, 0, 10], "leg2L": [68, 0, 0], "leg3L": [28, 0, 0],
            "leg1R": [24, 0, -10], "leg2R": [74, 0, 0], "leg3R": [32, 0, 0]}),
    (T_COIL1, {"leg1L": [-48, 0, 12], "leg2L": [72, 0, 0], "leg3L": [30, 0, 0],
               "leg1R": [38, 0, -14], "leg2R": [88, 0, 0], "leg3R": [36, 0, 0]}),
    (T_COCK1, {"leg1L": [-52, 0, 14], "leg2L": [76, 0, 0], "leg3L": [32, 0, 0],
               "leg1R": [46, 0, -16], "leg2R": [96, 0, 0], "leg3R": [38, 0, 0]}),
    (T_K1, {"leg1L": [24, 0, 12], "leg2L": [78, 0, 0], "leg3L": [36, 0, 0],
            "leg1R": [-94, 0, -4], "leg2R": [4, 0, 0], "leg3R": [44, 0, 0]}),
    (T_K1 + 0.18, {"leg1L": [30, 0, 14], "leg2L": [82, 0, 0], "leg3L": [34, 0, 0],
                   "leg1R": [-124, 0, -6], "leg2R": [14, 0, 0], "leg3R": [40, 0, 0]}),
    (T_TUCK, {"leg1L": [-104, 0, 8], "leg2L": [136, 0, 0], "leg3L": [34, 0, 0],
              "leg1R": [-100, 0, -8], "leg2R": [136, 0, 0], "leg3R": [34, 0, 0]}),
    (T_TUCK + 0.18, {"leg1L": [-98, 0, 8], "leg2L": [130, 0, 0], "leg3L": [34, 0, 0],
                     "leg1R": [-86, 0, -10], "leg2R": [126, 0, 0], "leg3R": [34, 0, 0]}),
    (T_COIL2, {"leg1L": [-66, 0, 10], "leg2L": [112, 0, 0], "leg3L": [36, 0, 0],
               "leg1R": [36, 0, -52], "leg2R": [114, 0, 0], "leg3R": [38, 0, 0]}),
    (T_COCK2, {"leg1L": [-70, 0, 12], "leg2L": [116, 0, 0], "leg3L": [38, 0, 0],
               "leg1R": [46, 0, -58], "leg2R": [122, 0, 0], "leg3R": [40, 0, 0]}),
    (T_RELEASE + 0.20, {"leg1L": [-48, 0, 14], "leg2L": [72, 0, 0], "leg3L": [32, 0, 0],
                        "leg1R": [-56, 0, -34], "leg2R": [28, 0, 0], "leg3R": [36, 0, 0]}),
    (T_RELEASE + 0.36, {"leg1L": [-36, 0, 8], "leg2L": [54, 0, 0], "leg3L": [24, 0, 0],
                        "leg1R": [-22, 0, -12], "leg2R": [42, 0, 0], "leg3R": [24, 0, 0]}),
]
HAIR_KEYS = [
    (0.00, {"hailL": [0, 0, 0], "hairR": [0, 0, 0], "hair_buck": [0, 0, 0], "mant1": [8, 0, 0], "mant2": [10, 0, 0]}),
    (T_LIFT1, {"hailL": [-14, 0, -14], "hairR": [-14, 0, 14], "hair_buck": [24, 0, 0], "mant1": [30, 0, 0],
               "mant2": [36, 0, 0]}),
    (T_JUMP + 0.14, {"hailL": [24, 0, -18], "hairR": [24, 0, 18], "hair_buck": [54, 0, 0], "mant1": [68, 0, 0],
                     "mant2": [76, 0, 0]}),
    (T_K1, {"hailL": [-34, -34, -28], "hairR": [-34, -34, 28], "hair_buck": [62, -34, 0], "mant1": [78, -34, 0],
            "mant2": [86, -40, 0]}),
    (T_TUCK + 0.1, {"hailL": [24, 28, -24], "hairR": [24, 28, 24], "hair_buck": [50, 30, 0], "mant1": [68, 32, 0],
                    "mant2": [78, 38, 0]}),
    (T_K2, {"hailL": [-38, 42, -38], "hairR": [-38, 42, 38], "hair_buck": [70, 42, 0], "mant1": [88, 42, 0],
            "mant2": [96, 50, 0]}),
    (T_RELEASE + 0.2, {"hailL": [-48, 60, -48], "hairR": [-48, 60, 48], "hair_buck": [82, 60, 0],
                       "mant1": [100, 60, 0], "mant2": [106, 68, 0]}),
]
# (seconds, yaw, pitch, roll) of the whole body about its centre of mass.
TURN_KEYS = [(0.0, 0, 0, 0), (T_LIFT1, -6, 0, 0), (T_JUMP, 0, 0, 0), (T_COIL1, -12, -10, -8), (T_COCK1, -18, -14, -10),
             (T_K1, 14, -18, 8), (T_K1 + 0.18, 26, -24, 14), (T_TUCK, 120, 38, -36), (T_TUCK + 0.18, 240, 36, -46),
             (T_COIL2, 326, 6, -54), (T_COCK2, 336, 4, -56), (T_K2, 362, 0, -54), (T_RELEASE - 0.03, 376, -4, -66),
             (T_RELEASE + 0.20, 412, -44, -46), (T_RELEASE + 0.36, 428, -52, -34)]


def sample_track_at(values, a):
    x = max(0.0, min(len(values) - 1.0001, a * KF))
    i = int(x)
    u = x - i
    p0, p1 = values[i], values[i + 1]
    return lerp3(p0, p1, u) if isinstance(p0, (list, tuple)) else lerp(p0, p1, u)


WAIST_DROP_TRACK = author.track([(k(a), v) for a, v in (
    (0.0, -0.6), (T_LIFT0, -0.9), (T_LIFT1, -0.4),
    (T_CROUCH, -5.5), (T_JUMP - 0.04, -6.1), (T_JUMP + 0.04, 0.8), (T_JUMP + 0.12, 0.0)
)], ACT_FRAMES)
TURN_TRACK = author.track([(k(a), [y, p, r]) for a, y, p, r in TURN_KEYS], ACT_FRAMES)


def waist_drop(a):
    return sample_track_at(WAIST_DROP_TRACK, a)


def turn(a):
    yaw, pitch, roll = sample_track_at(TURN_TRACK, a)
    return author.mul3(author.mul3(author.axis(2, roll), author.axis(0, pitch)), author.axis(1, yaw))


def look_at(joints, f, target):
    chest = author.mul3(author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f]), joints["root"]["r"][f])
    head = kit.world_point(joints, ["head", "chest", "waist", "root"], f)
    d = kit.apply3(kit.unit(sub3(target, head)), kit.transpose(chest))
    yaw_deg = max(-42.0, min(42.0, math.degrees(math.atan2(d[0], max(0.05, d[2]) if d[2] > -0.2 else d[2]))))
    pitch_deg = max(-26.0, min(24.0, -math.degrees(math.atan2(d[1], math.hypot(d[0], d[2])))))
    return author.euler([pitch_deg, yaw_deg, 0.0])


def player_track(nodes):
    rest = {n["name"]: n for n in nodes}
    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)], "r": [n["r"]] * FRAMES} for n in nodes}
    action_times = [action_time(f / KF) for f in range(FRAMES)]
    raw_tracks = {}
    for keys in (BODY_KEYS, LEG_KEYS, HAIR_KEYS):
        current, keyed = {}, []
        for seconds, change in keys:
            current = dict(current, **change)
            keyed.append((k(seconds), dict(current)))
        for name in current:
            if name not in joints:
                continue
            raw_track = kit.pose_track([(f, pose[name]) for f, pose in keyed if name in pose], ACT_FRAMES)
            raw_tracks[name] = raw_track
            joints[name]["r"] = [author.mul3(author.euler(sample_track_at(raw_track, a)), rest[name]["r"])
                                 for a in action_times]

    waist_y = rest["waist"]["t"][1]
    leg = -rest["leg2R"]["t"][1] - rest["leg3R"]["t"][1]
    rig_scale = leg / 8.82
    foot_l = [LEFT_FOOT[0] * rig_scale, FOOT_Y, LEFT_FOOT[2] * rig_scale]
    foot_r = [RIGHT_FOOT[0] * rig_scale, FOOT_Y, RIGHT_FOOT[2] * rig_scale]

    def drop_at(a, rt=None):
        if a >= T_JUMP + 0.12:
            return 0.0
        d = waist_drop(a) * rig_scale
        if rt is not None and T_CROUCH <= a < T_JUMP - 0.02:
            u_c = span(a, T_CROUCH, T_JUMP - 0.02)
            d += (0.08 + 0.14 * u_c) * math.sin(rt * 95.0) * rig_scale
        return d

    for f, a in enumerate(action_times):
        joints["waist"]["t"][f] = [0.0, waist_y + drop_at(a, f / KF), 0.0]

    def hip_offset_at(a, side):
        waist_r = author.mul3(author.euler(sample_track_at(raw_tracks["waist"], a)), rest["waist"]["r"])
        waist_t = [0.0, waist_y + drop_at(a), 0.0]
        return add3(kit.apply3(rest["leg1" + side]["t"], waist_r), waist_t)

    def hip_offset(f, side):
        waist = joints["waist"]
        return add3(kit.apply3(joints["leg1" + side]["t"][f], waist["r"][f]), waist["t"][f])

    def centre_for_hip(a, side, hip_target):
        return sub3(hip_target, kit.apply3(sub3(hip_offset_at(a, side), PIVOT), turn(a)))

    reach = 0.985 * leg
    c1 = centre_for_hip(T_K1, "R", sub3(CONTACT1, [0.0, 0.0, reach]))
    c2 = centre_for_hip(T_K2, "R", add3(CONTACT2, [reach, 0.0, 0.0]))
    stand = list(PIVOT)
    # Share the kick contacts across rigs and put the extra rise in the airborne recoil.
    rise = max(c1[1] + 1.4, c2[1] + 2.5) - EXTRA_LIFT - stand[1]
    recoil = max(0.0, (rise - BASE_RISE) * (JUMP_SCALE - 1.0))
    centre_keys = [(0.0, stand), (T_JUMP, stand), (T_COIL1, add3(c1, [-0.8, 0.8, -2.6])),
                   (T_COCK1, add3(c1, [-1.0, 1.0, -3.0])), (T_K1, c1),
                   (T_K1 + 0.18, add3(c1, [0.8, 1.4 + recoil, -1.6])), (T_TUCK + 0.10, add3(lerp3(c1, c2, 0.55), [0.0, 1.4, 0.0])),
                   (T_COIL2, add3(c2, [2.4, 0.8, -3.4])), (T_COCK2, add3(c2, [2.8, 0.8, -3.8])),
                   (T_K2, c2), (T_RELEASE - 0.02, add3(c2, [0.5, -0.2, -0.8])),
                   (T_RELEASE + 0.20, add3(c2, [12.5, 2.5 + recoil, -14.5])),
                   (T_RELEASE + 0.36, add3(c2, [16.5, -2.0, -19.0]))]
    centre_track = author.track([(k(a), v) for a, v in centre_keys], ACT_FRAMES)

    def centre(a, rt):
        if a <= T_JUMP:
            return stand
        if a <= T_COIL1:
            u = span(a, T_JUMP, T_COIL1)
            apex = add3(c1, [-0.8, 0.8, -2.6])
            flat = lerp3(stand, apex, smooth(u))
            return [flat[0], lerp(stand[1], apex[1], ease_out(u, 2.6)), flat[2]]
        base = sample_track_at(centre_track, a)
        if T_K2 <= a < T_RELEASE:
            u_h = span(rt, real_time(T_K2), real_time(T_RELEASE))
            amp = 0.16 + 0.38 * ease_in(u_h, 1.2)
            base = add3(base, [amp * math.sin(rt * 145), amp * 0.6 * math.cos(rt * 160), amp * 0.5 * math.sin(rt * 125)])
        return base

    hidden = [0.0, -3000.0, 0.0]
    cut2_end = CUTS[2][2]
    hs_windows = []
    acc_hs = 0.0
    for at_hs, dur_hs in HIT_STOPS:
        hs_windows.append((at_hs + acc_hs, at_hs + acc_hs + dur_hs))
        acc_hs += dur_hs
    for f in range(FRAMES):
        rt = f / KF
        a = action_times[f]
        r = turn(a)
        joints["root"]["r"][f] = r
        joints["root"]["t"][f] = hidden if f > cut2_end else sub3(centre(a, rt), kit.apply3(PIVOT, r))
        for hs_s, hs_e in hs_windows:
            if hs_s <= rt < hs_e:
                u_hs = span(rt, hs_s, hs_e)
                joints["waist"]["r"][f] = author.mul3(author.euler([4.5 * u_hs, -4.0 * u_hs, 2.0 * u_hs]), joints["waist"]["r"][f])
                joints["chest"]["r"][f] = author.mul3(author.euler([3.5 * u_hs, 3.0 * u_hs, 0.0]), joints["chest"]["r"][f])
                joints["leg2R"]["r"][f] = author.mul3(author.euler([-5.0 * u_hs, 0.0, 0.0]), joints["leg2R"]["r"][f])
                break

    def local(f, point):
        return kit.apply3(sub3(point, joints["root"]["t"][f]), kit.transpose(joints["root"]["r"][f]))

    def hip_world(f, side):
        return add3(joints["root"]["t"][f], kit.apply3(hip_offset(f, side), joints["root"]["r"][f]))

    for f in range(FRAMES):
        rt = f / KF
        a = action_times[f]
        if a < T_JUMP + 0.06:
            w = 1.0 - smooth(span(a, T_JUMP - 0.02, T_JUMP + 0.06))
            push = smooth(span(a, T_JUMP - 0.05, T_JUMP + 0.02))
            heel_lift = 0.75 * rig_scale * push
            foot_frame = author.euler([26.0 * push, 0.0, 0.0]) if push > 0.01 else None
            kit.place_foot(joints, "L", f, local(f, add3(foot_l, [0.0, heel_lift, 0.0])), weight=w, foot_frame=foot_frame)
            kit.place_foot(joints, "R", f, local(f, add3(foot_r, [0.0, heel_lift, 0.0])), weight=w, foot_frame=foot_frame)
        hip = hip_world(f, "R")
        target, weight, facing, point = None, 1.0, [0.0, 0.0, 1.0], 60
        if T_COCK1 <= a <= T_K1 + 0.20:
            if a <= T_K1:
                u = span(a, T_COCK1, T_K1)
                angle, radius = lerp(-70, 90, ease_in(u, 2.2)), lerp(0.50 * leg, reach, ease_in(u, 2.2))
                weight = smooth(span(a, T_COCK1, T_COCK1 + 0.03))
            else:
                u = span(a, T_K1, T_K1 + 0.20)
                angle, radius = lerp(90, 134, ease_out(u, 2.0)), reach
                weight = 1.0 - smooth(span(a, T_K1 + 0.12, T_K1 + 0.20))
            ang = math.radians(angle)
            target = add3(hip, [0.0, -radius * math.cos(ang), radius * math.sin(ang)])
            if T_K1 <= a <= T_K1 + 0.02:
                target = CONTACT1
        elif T_COCK2 - 0.03 <= a <= T_RELEASE + 0.16:
            if a <= T_K2:
                u = span(a, T_COCK2 - 0.03, T_K2)
                angle, radius = lerp(-80, 0, ease_in(u, 2.2)), lerp(0.55 * leg, reach, ease_in(u, 2.2))
                weight = smooth(span(a, T_COCK2 - 0.03, T_COCK2))
            elif a <= T_RELEASE:
                u_h = span(a, T_K2, T_RELEASE)
                buckle = 0.11 * math.sin(math.pi * clamp01(u_h * 1.05))
                angle, radius = 6 * u_h, reach * (1.0 - buckle)
            else:
                u = span(a, T_RELEASE, T_RELEASE + 0.16)
                angle, radius = lerp(6, 72, ease_out(u, 2.0)), reach * lerp(1.0, 0.88, u)
                weight = 1.0 - smooth(span(a, T_RELEASE + 0.08, T_RELEASE + 0.16))
            ang = math.radians(angle)
            target = add3(hip, [-radius * math.cos(ang), 0.0, radius * math.sin(ang)])
            facing = [-1.0, 0.0, 0.0]
            if T_K2 <= a <= T_RELEASE:
                u_h = span(a, T_K2, T_RELEASE)
                buckle = 0.10 * math.sin(math.pi * clamp01(u_h * 1.05))
                ball = ball_path(a, rt)
                contact_pt = add3(ball, [0.0, 0.0, -BALL_R - 0.4])
                vec = sub3(contact_pt, hip)
                target = add3(hip, scale3(vec, 1.0 - buckle))
        if target is None:
            continue
        kit.place_foot(joints, "R", f, local(f, target), weight=weight)
        _, shin = kit.leg_frames(joints, "R", f)
        down = kit.apply3([0.0, -1.0, 0.0], shin)
        foot = kit.pointed_foot(down, kit.apply3(facing, kit.transpose(joints["root"]["r"][f])), point)
        kit.place_foot(joints, "R", f, local(f, target), weight=weight, foot_frame=foot)

    for f in range(FRAMES):
        rt = f / KF
        if f > cut2_end:
            continue
        gaze = ball_path(min(action_times[f], T_RELEASE + 0.25), rt)
        joints["head"]["r"][f] = kit.blend_rotation(joints["head"]["r"][f], look_at(joints, f, gaze), 0.8)
    return joints


def player_nsbca(nodes):
    joints = player_track(nodes)
    return author.build_nsbca("pcm", FRAMES, [joints[n["name"]] for n in nodes])


# ---------------------------------------------------------------- roots

ROOT_STEP = 22.0
MASK_SPAN = 8.0
MASK_SIGN = float(os.environ.get("DB_MASK_SIGN", "1"))
LIGHT = kit.unit([-0.35, 0.85, 0.4])
BARK_SHADOW, BARK_MID, BARK_LIT = (0.49, 0.43, 0.68), (0.85, 0.82, 0.82), (1.0, 1.0, 0.98)
S_MAX = D_END + 4.0


def bark_colour(normal, s, seed, flute=0.0, burl=0.0):
    lambert = max(0.0, kit.dot(normal, LIGHT))
    mottle = 0.72 + 0.42 * art.fbm((s / 110.0) % 1.0, (seed * 0.37 + normal[0] * 0.23 + normal[2] * 0.17) % 1.0,
                                   seed=seed + 3, freq=8, octaves=2)
    relief = lerp(0.72, 1.14, 0.5 + 0.5 * flute) * (1.0 + 0.36 * burl)
    if lambert < 0.5:
        colour = lerp3(BARK_SHADOW, BARK_MID, lambert / 0.5)
    else:
        colour = lerp3(BARK_MID, BARK_LIT, (lambert - 0.5) / 0.5)
    return tuple(min(1.0, c * mottle * relief) for c in colour)


class Root:
    """One root: a centre line by arc length, a radius profile, and a growth front over time."""

    def __init__(self, name, centre, radius, front, length, sides, seed):
        self.name, self.centre, self.radius, self.front = name, centre, radius, front
        self.length, self.sides, self.seed = length, sides, seed

    def tangent(self, s):
        a, b = max(0.0, s - 1.0), min(self.length, s + 1.0)
        return kit.unit(sub3(self.centre(b), self.centre(a)))

    def surface(self, s, angle):
        """Point on the bark at arc length s, `angle` around the root (0 = up), and its outward normal."""
        tangent = self.tangent(s)
        side = kit.unit(kit.cross([0.0, 1.0, 0.0], tangent))
        up = kit.cross(tangent, side)
        normal = add3(scale3(up, math.cos(angle)), scale3(side, math.sin(angle)))
        return add3(self.centre(s), scale3(normal, self.radius(s))), normal


def bulges(s, seed, amount):
    first, gap = 15.0 + seed * 6.5, 34.0 + seed * 3.5
    knots = sum(math.exp(-((s - (first + gap * i)) / 5.5) ** 2) for i in range(int((900 - first) / gap)))
    jitter = 0.07 * math.sin(s * 0.39 + seed * 3.1) + 0.05 * math.cos(s * 0.73 + seed * 1.7)
    return 1.0 + amount * (0.55 * math.sin(s / 21.0 + seed) + 0.35 * math.sin(s / 8.5 + seed * 2.3)) + 0.43 * knots + jitter


def coil_profile(index, s, wind=1.0, flare=0.0):
    phase, base, swing = (0.4, 26.5, 6.5) if index == 1 else (3.4, 29.5, 7.5)
    ramp = smooth(clamp01(s / 44.0))
    knot = math.sin(s / 16.0 + phase) * math.sin(s / 31.0)
    radius = ramp * (base + flare + swing * math.sin(s / 47.0 + phase) + 4.2 * knot)
    angle = phase + wind * 2 * math.pi * s / (188.0 + 5 * index) + 0.58 * math.sin(s / 53.0 + phase) + 0.21 * knot
    return radius, angle


def coil(index):
    def centre(s):
        _, side, up = path_frame(s)
        flare = 19.0 * smooth(span(s, D_STOP - 72.0, D_STOP))
        radius, angle = coil_profile(index, s, flare=flare)
        lift = 6.0 * smooth(clamp01(s / 44.0))
        offset = add3(scale3(up, radius * math.cos(angle) + lift), scale3(side, radius * math.sin(angle)))
        point = add3(path(s), offset)
        point[1] = max(point[1], 4.0 + 1.2 * index)
        return point
    return centre


SPINE_R = 12.6


def spine_radius(s):
    return lerp(2.8, SPINE_R, smooth(clamp01(s / 24.0))) * bulges(s, 0.4, 0.09)


TIP_GAP = BALL_R + 0.3
D_STOP = D_END - 78.0
TRUNKS = [
    Root("spine", path, spine_radius, lambda t: min(shot_dist(t) - TIP_GAP - 1.8 * SPINE_R, D_STOP), D_STOP + 4.0, 6, 1),
    Root("coil_a", coil(1), lambda s: lerp(1.6, 10.6, smooth(clamp01(s / 26.0))) * bulges(s, 1.7, 0.12),
         lambda t: min(shot_dist(t) - 26.0, D_STOP - 16.0), D_STOP - 4.0, 5, 2),
    Root("coil_b", coil(2), lambda s: lerp(1.6, 9.8, smooth(clamp01(s / 26.0))) * bulges(s, 3.1, 0.12),
         lambda t: min(shot_dist(t) - 32.0, D_STOP - 24.0), D_STOP - 10.0, 5, 3),
]


def _branch(parent, s_fork, kind, length, r0, out_angle, rate, seed):
    host = TRUNKS[parent]
    origin, out = host.surface(s_fork, out_angle)
    origin = sub3(origin, scale3(out, host.radius(s_fork) * 0.6))
    tangent = host.tangent(s_fork)
    if kind == "dive":
        p1 = add3(origin, add3(scale3(tangent, length * 0.3), scale3(out, length * 0.3)))
        p3 = add3(origin, add3(scale3(tangent, length * 0.55), scale3(out, length * 0.25)))
        p3[1] = -14.0
        p2 = add3(p3, [0.0, length * 0.35, 0.0])
    elif kind == "sky":
        p1 = add3(origin, add3(scale3(tangent, length * 0.25), scale3(out, length * 0.35)))
        p3 = add3(origin, add3(scale3(tangent, length * 0.7), [0.0, length * 0.55, 0.0]))
        p2 = add3(p3, add3(scale3(out, length * 0.45), [0.0, -length * 0.2, 0.0]))
    else:
        p1 = add3(origin, add3(scale3(tangent, length * 0.2), scale3(out, length * 0.45)))
        p3 = add3(origin, add3(scale3(tangent, length * 0.8), scale3(out, length * 0.35)))
        p2 = add3(p3, scale3(out, length * 0.35))
    controls = [origin, p1, p2, p3]
    samples, total, prev = [origin], [0.0], origin
    for i in range(1, 241):
        u = i / 240
        point = [sum(c[j] * w for c, w in zip(controls, ((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3)))
                 for j in range(3)]
        total.append(total[-1] + math.dist(point, prev))
        samples.append(point)
        prev = point

    def centre(s):
        s = max(0.0, min(total[-1], s))
        i = next((j for j in range(1, len(total)) if total[j] >= s), len(total) - 1)
        u = (s - total[i - 1]) / max(1e-6, total[i] - total[i - 1])
        return lerp3(samples[i - 1], samples[i], u)

    full = total[-1]

    def radius(s):
        return r0 * (1.0 - 0.78 * clamp01(s / full) ** 1.4) * bulges(s, seed, 0.08)

    start = next(f / KF for f in range(ACT_FRAMES) if host.front(f / KF) >= s_fork)
    distance = shot_dist(start)

    def front(t):
        return max(-1.0, min(full + 2.0, (shot_dist(t) - distance) * rate))

    return Root(f"branch{seed}", centre, radius, front, full, 4, 10 + seed)


BRANCHES = [_branch(1, 78.0, "dive", 96.0, 7.2, 1.5, 1.18, 1), _branch(2, 152.0, "sky", 132.0, 7.4, 0.5, 1.24, 2),
            _branch(1, 252.0, "dive", 112.0, 7.2, -1.6, 1.30, 3), _branch(0, 338.0, "sweep", 142.0, 8.0, 1.3, 1.36, 4)]
ROOTS = TRUNKS + BRANCHES


def time_ball_reaches(d):
    return next((f / KF for f in range(ACT_FRAMES) if shot_dist(f / KF) >= d), A_END)


def time_front_reaches(root, s):
    for f in range(ACT_FRAMES):
        if root.front(f / KF) >= s:
            return f / KF
    return A_END + 1.0


def ground_hits():
    """(action_time, point, direction) where each diving branch breaks the ground."""
    hits = []
    for root in BRANCHES:
        s = next((x * 0.5 for x in range(int(root.length * 2)) if root.centre(x * 0.5)[1] <= 0.0), None)
        if s is not None:
            hits.append((time_front_reaches(root, s), root.centre(s), root.tangent(s)))
    return hits


GROUND_HITS = ground_hits()
HIT_STOPS = sorted([(T_K1, 3 / KF), (T_K2, 3 / KF), (T_RELEASE, 3 / KF)])


def real_time(a):
    """First real time when action time reaches `a` (at the start of any hit-stop held at `a`)."""
    return a + sum(dur for at, dur in HIT_STOPS if a > at + 1e-6)


def action_time(t):
    """Action time at real time `t`; freezes flat for the duration of each hit-stop."""
    acc = 0.0
    for at, dur in HIT_STOPS:
        start = at + acc
        if t < start:
            return t - acc
        if t < start + dur:
            return at
        acc += dur
    return t - acc


CUT_TIMES = [(nn, real_time(a), real_time(b)) for nn, a, b in ACT_CUTS]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2] + 1
T_END = CUT_TIMES[-1][2]


def cut_time(nn, edge=1):
    return next(c for c in CUT_TIMES if c[0] == nn)[edge]


def sky_radius(a):
    return 620.0 if a < act_cut_time("01", 1) or a >= act_cut_time("04", 1) else 355.0


def rootlets(root, s, angle, v_base):
    origin, out = root.surface(s, angle)
    radius = root.radius(s)
    axis = root.tangent(s)
    side = kit.unit(kit.cross(axis, out))
    length = radius * (2.6 + 0.7 * math.sin(s))
    base = sub3(origin, scale3(out, 0.45 * radius))
    knee = add3(origin, scale3(add3(out, scale3(axis, 0.5)), 0.39 * length))
    elbow = add3(knee, scale3(add3(axis, scale3(side, 0.46)), 0.37 * length))
    end = add3(elbow, scale3(add3(out, scale3(axis, 0.53)), 0.33 * length))
    fork = add3(knee, scale3(sub3(out, side), 0.27 * length))
    polys = []

    def collar(pos, thickness, along):
        ring = []
        for i in range(4):
            a = math.tau * (i % 3) / 3 + angle
            n = add3(scale3(side, math.cos(a)), scale3(sub3(out, axis), 0.71 * math.sin(a)))
            ring.append((add3(pos, scale3(n, radius * thickness)), (i / 3, (s + along - v_base) / MASK_SPAN),
                         bark_colour(n, s, root.seed)))
        return ring

    start = collar(base, 0.47, 0)
    middle = collar(knee, 0.26, 4)
    tip = collar(elbow, 0.14, 7)
    for j in range(3):
        for left, right in ((start, middle), (middle, tip)):
            polys.append([left[j], left[j + 1], right[j + 1], right[j]])
        for ring, point in ((middle, fork), (tip, end)):
            polys.append([ring[j], ring[j + 1], (point, (0.3, (s + 10 - v_base) / MASK_SPAN), (1, 0.94, 0.82))])
    return polys


def tube_polygons(root, s_a, s_b, step, v_base):
    rings, s = [], s_a
    while s < s_b - 1e-6:
        rings.append(s)
        s += step
    rings.append(s_b)
    n = root.sides
    lobes = 3 if n >= 6 else 2
    vein_u = (art.VEIN_COLUMN + 0.5) / len(art.BARK_GRAIN)
    thorn_stride = 6 if n >= 6 else 99
    polys = []
    frames = []
    for index, s in enumerate(rings):
        tangent = root.tangent(s)
        side = kit.unit(kit.cross([0.0, 1.0, 0.0], tangent))
        up = kit.cross(tangent, side)
        twist = s * 0.033 + 0.57 * math.sin(s / 25.0 + root.seed) + root.seed
        v = (s - v_base) / MASK_SPAN
        burl_ring = max(0.0, math.sin(s / 18.0 + root.seed * 2.1)) ** 4
        burl_ang = s * 0.11 + root.seed
        verts = []
        for j in range(n + 1):
            a_local = 2 * math.pi * j / n
            a = a_local + twist
            normal = add3(scale3(up, math.cos(a)), scale3(side, math.sin(a)))
            flute = math.cos(lobes * a_local)
            burl = burl_ring * max(0.0, math.cos(a_local - burl_ang))
            lump = 1.0 + 0.13 * flute + 0.09 * math.sin(2 * a_local + s / 15.0 + root.seed) + 0.36 * burl
            position = add3(root.centre(s), scale3(normal, root.radius(s) * lump))
            grain = j / n + 0.056 * math.sin(2 * a_local + s / 11.0) + 0.14 * burl
            verts.append((position, (grain, v), bark_colour(normal, s, root.seed, flute, burl)))
        frames.append(verts)
        if n >= 5 and index == 3 and s + 10 < s_b and (root.seed + round(s_a * SEGMENTS / root.length)) % 2:
            angle = root.seed * 2.4 + 0.047 * s
            polys.extend(rootlets(root, s, angle, v_base))
        if index % thorn_stride == 2 and 0 < index < len(rings) - 1:
            a = 2 * math.pi * ((index * 0.37 + root.seed * 0.23) % 1.0)
            normal = add3(scale3(up, math.cos(a)), scale3(side, math.sin(a)))
            r = root.radius(s)
            base = add3(root.centre(s), scale3(normal, r * 0.88))
            tip = add3(base, add3(scale3(normal, r * 0.8), scale3(tangent, r * 0.55)))
            across = kit.unit(kit.cross(normal, tangent))
            dark, glow = (0.28, 0.29, 0.23), (0.88, 1.0, 0.71)
            for w in (across, normal):
                polys.append([(add3(base, scale3(w, r * 0.22)), (vein_u, v), dark),
                              (sub3(base, scale3(w, r * 0.22)), (vein_u, v), dark), (tip, (vein_u, v), glow)])
    for r in range(len(rings) - 1):
        for j in range(n):
            a, b, c, d = frames[r][j], frames[r][j + 1], frames[r + 1][j + 1], frames[r + 1][j]
            polys.append([a, b, c, d])
    return polys


def cone_polygons(sides=5, outer=False, joined=False):
    profile = [(-0.18, 0.90, 0.0, 0.0), (0.25, 0.66, -0.04, -0.09), (0.69, 0.28, 0.12, 0.12), (1.0, 0.0, 0.29, 0.35)]
    if outer:
        profile = [(-0.12, 0.96, 0.0, 0.0), (0.20, 0.8, 0.18, 0.38), (0.46, 0.55, 0.11, 0.73),
                   (0.72, 0.33, -0.11, 0.48), (0.88, 0.18, -0.04, 0.23), (1, 0, 0, 0)]
    if joined and outer:
        profile[1:-1] = [(0.20, 0.86, 0.18, 0.48), (0.46, 0.62, 0.13, 1.00),
                         (0.72, 0.36, -0.12, 0.72), (0.88, 0.18, -0.08, 0.32)]
    if joined:
        profile[:1] = [(-0.25, 0, 0, 0), (-0.16, 0.82, 0, 0), (0.0, 1.09, 0, 0)]
    polys = []
    for (z0, r0, x0, y0), (z1, r1, x1, y1) in zip(profile, profile[1:]):
        for j in range(sides):
            ring = []
            for z, r, ox, oy, jj in ((z0, r0, x0, y0, j), (z0, r0, x0, y0, j + 1),
                                     (z1, r1, x1, y1, j + 1), (z1, r1, x1, y1, j)):
                a = 2 * math.pi * jj / sides
                flute = math.cos(3 * a)
                rf = r * (1.0 + 0.16 * flute)
                zt = clamp01((z + 0.18) / 1.18)
                tip_hi = max(0.0, (zt - 0.45) / 0.55) ** 1.6 * 0.36
                normal = kit.unit([math.cos(a), math.sin(a) + 0.25, 0.35])
                colour = lerp3(bark_colour(normal, zt * 18.0, 5, flute=flute), (0.94, 1.0, 0.84), tip_hi)
                ring.append(((ox + rf * math.cos(a), oy + rf * math.sin(a), z), (jj / sides, 1.0 - zt), tuple(colour)))
            if r0 == 0.0:
                ring = ring[1:]
            elif r1 == 0.0:
                ring = ring[:3]
            polys.append(ring)
    return polys


# ---------------------------------------------------------------- flowers

def flower_polygons():
    polys = []
    cup = 0.54
    stations = [
        (0.08, 0.13, 0.00, 0.98, (0.48, 0.30, 0.60)),
        (0.42, 0.36, cup * 0.66, 0.66, (0.95, 0.76, 1.0)),
        (0.73, 0.32, cup * 1.00, 0.34, (1.00, 0.88, 1.00)),
        (1.00, 0.00, cup * 0.49, 0.02, (0.94, 0.78, 1.00)),
    ]
    for i in range(5):
        a = 2 * math.pi * i / 5 + math.radians(18.0)
        out, across = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

        def vertex(station, w):
            radius, half, z, v, col = station
            x = out[0] * radius + across[0] * half * w
            y = out[1] * radius + across[1] * half * w
            fold = 0.085 * math.sin(i * 2.4 + w) * radius
            return (x, y, z + fold), (0.25 + 0.22 * w, v), col

        s0, s1, s2, s3 = stations
        polys.append([vertex(s0, -1), vertex(s0, 1), vertex(s1, 1), vertex(s1, -1)])
        polys.append([vertex(s1, -1), vertex(s1, 1), vertex(s2, 1), vertex(s2, -1)])
        polys.append([vertex(s2, -1), vertex(s2, 1), vertex(s3, 0)])
    stamen_base, stamen_tip = (0.70, 0.88, 0.34), (1.0, 1.0, 0.90)
    for j in range(5):
        a0, a1 = 2 * math.pi * j / 5, 2 * math.pi * (j + 1) / 5
        u0, u1 = 0.54 + 0.42 * (j / 5), 0.54 + 0.42 * ((j + 1) / 5)
        polys.append([((0.22 * math.cos(a0), 0.22 * math.sin(a0), 0.06), (u0, 0.96), stamen_base),
                      ((0.22 * math.cos(a1), 0.22 * math.sin(a1), 0.06), (u1, 0.96), stamen_base),
                      ((0.0, 0.0, 0.66), (0.5 * (u0 + u1), 0.04), stamen_tip)])
    return polys


def _flower_specs():
    specs = []
    # Rich camera-facing blooms along +side (+X) & crest for Cuts 03/04, plus bilateral blooms framing Cut 05.
    for host, first, count in ((0, 56.0, 7), (1, 76.0, 5), (2, 102.0, 4)):
        gap = (D_STOP - 30.0 - first) / max(1, count - 1)
        for i in range(count):
            s = first + gap * i + 6 * math.sin(i * 1.7 + host)
            angle = [1.25, 0.55, 1.55, 0.90, -0.75, 1.40, -1.25][(i + host * 2) % 7]
            size = [20.5, 24.0, 19.5, 25.5, 22.0, 21.0][(i * 2 + host) % 6]
            specs.append((TRUNKS[host], s, angle, size, 0.015 + 0.02 * ((i + host) % 3)))
    for branch, frac, angle, size in ((BRANCHES[1], 0.52, 0.8, 17.5), (BRANCHES[3], 0.42, 0.9, 21.0),
                                      (BRANCHES[3], 0.78, -0.4, 19.0)):
        specs.append((branch, branch.length * frac, angle, size, 0.05))
    return specs


FLOWERS = _flower_specs()
CROWN = [
    (TRUNKS[0], D_STOP + 0.5 * SPINE_R, None, 22.0, 0.00),
    (TRUNKS[1], D_STOP - 10.0, 0.45, 27.0, 0.02),
    (TRUNKS[2], D_STOP - 10.0, -0.45, 27.0, 0.03),
    (TRUNKS[1], D_STOP - 20.0, 1.05, 26.0, 0.04),
    (TRUNKS[2], D_STOP - 20.0, -1.05, 26.0, 0.05),
]


# ---------------------------------------------------------------- camera

def look(eye, target):
    return list(eye), list(target)


def _punch_recoil(t, beat, punch_in=0.22, recoil=0.12, rise=0.05, hold=0.10, fall=0.26):
    """Positive punch-in at `beat`, held briefly across hit-stop, followed by negative recoil overshoot."""
    dt = t - beat
    if dt < -rise or dt > hold + fall:
        return 0.0
    if dt < 0.0:
        return punch_in * ease_in(1.0 + dt / rise, 1.8)
    if dt <= hold:
        return punch_in
    u = (dt - hold) / fall
    return lerp(punch_in, -recoil, ease_out(min(1.0, u * 1.8), 2.0)) * (1.0 - smooth(span(u, 0.55, 1.0)))


def _roll_kick(t, beat, deg, decay=0.14):
    dt = t - beat
    if dt < 0.0 or dt > decay * 5.0:
        return 0.0
    return deg * math.exp(-dt / decay) * math.cos(dt * 26.0)


def _cut_start_t(idx):
    return CUTS[idx][1] / KF - 1e-6


def camera_at(t):
    a = action_time(t)
    if t < _cut_start_t(1):
        u = span(a, 0.0, T_LIFT1)
        c = span(a, T_LIFT1, T_CROUCH + 0.12)
        j = span(a, T_JUMP + 0.01, act_cut_time("01", 1))
        eye = lerp3([-17.0, 8.5, 46.0], [-13.0, 11.2, 34.0], smooth(u))
        # Drop low to an unobstructed 3/4 side-profile angle so the deeply bent legs own the frame above the banner.
        eye = lerp3(eye, [-31.0, 6.8, 17.5], smooth(c))
        crouch_trem = [0.0, 0.0, 0.0]
        if T_CROUCH <= a < T_JUMP:
            uc = span(a, T_CROUCH, T_JUMP)
            amp = 0.12 + 0.24 * ease_in(uc, 1.4)
            crouch_trem = [amp * math.sin(t * 110.0), amp * 0.7 * math.cos(t * 125.0), 0.0]
        e_sh, l_sh = kit.shake_dual(t * KF, real_time(T_JUMP) * KF, 2.5, 1.6, decay=2.2, length=12)
        eye = add3(eye, add3(crouch_trem, e_sh))
        target = lerp3([0.0, 9.0, 4.0], [0.0, 12.8, 6.0], smooth(u))
        target = lerp3(target, [0.0, 7.6, 1.0], smooth(c))
        # Whip skyward cleanly on launch so his full body stays centered from push-off into the night sky.
        rise = ease_out(span(a, T_JUMP, T_COIL1), 2.5)
        eye = add3(eye, [6.0 * rise, EXTRA_LIFT * rise * 0.85 + 16.0 * ease_out(j, 1.8), 16.0 * rise])
        target = lerp3(target, [0.0, 32.0, 6.0], ease_out(j, 2.0))
        target[1] += EXTRA_LIFT * rise
        return look(eye, add3(target, l_sh))
    if t < _cut_start_t(2):
        u = span(a, act_cut_time("01", 1), T_K1)
        orbit = smooth(span(a, T_FREEZE, act_cut_time("02", 1)))
        eye = lerp3([44.0, 24.0, -2.0], [37.0, 28.0, 2.5], smooth(u))
        eye = lerp3(eye, [40.0, 32.0, 26.0], orbit)
        target = lerp3([0.0, 33.5, 4.5], [1.0, 35.5, 6.5], smooth(u))
        target = lerp3(target, [2.0, 33.5, 12.0], orbit)
        eye[1] += EXTRA_LIFT * (0.86 + 0.14 * smooth(u))
        target[1] += EXTRA_LIFT * ease_out(span(a, T_JUMP, T_COIL1), 2.2)
        zoom = _punch_recoil(t, real_time(T_K1), punch_in=0.20, recoil=0.12, rise=0.04, hold=0.10, fall=0.28)
        target = add3(target, [0, 1.7, -1.2])
        eye = lerp3(eye, target, zoom - 0.17)
        e_sh, l_sh = kit.shake_dual(t * KF, real_time(T_K1) * KF, 3.6, 2.5, decay=2.4, length=14)
        return look(add3(eye, e_sh), add3(target, l_sh))
    if t < _cut_start_t(3):
        hit = [4.0, 34.5 + EXTRA_LIFT, 15.0]
        u = span(a, act_cut_time("02", 1), T_K2)
        hold = smooth(span(a, T_K2, T_RELEASE))
        eye_hold = lerp3([32.0, 44.0 + EXTRA_LIFT, 49.0], [26.0, 41.0 + EXTRA_LIFT, 42.0], smooth(u))
        eye_hold = lerp3(eye_hold, [22.5, 39.5 + EXTRA_LIFT, 37.5], hold)
        if a <= T_RELEASE:
            target = hit
            z2 = _punch_recoil(t, real_time(T_K2), punch_in=0.18, recoil=0.06, rise=0.04, hold=0.10, fall=0.20)
            zr = _punch_recoil(t, real_time(T_RELEASE), punch_in=0.16, recoil=0.04, rise=0.03, hold=0.10, fall=0.14)
            eye = lerp3(eye_hold, target, z2 + zr - 0.08)
        else:
            # Begin following the ball the exact instant it leaves the foot, diving ahead-side so roots fill behind it.
            b = ball_path(a, t)
            after = span(a, T_RELEASE, act_cut_time("03", 1))
            p = ease_out(after, 1.5)
            rel_start = sub3(eye_hold, START)
            rel_chase = [32.0, -7.5, 36.0]
            eye = add3(b, lerp3(rel_start, rel_chase, p))
            eye[1] = max(6.0, eye[1])
            target = add3(b, lerp3([2.0, 0.0, -3.0], [-2.0, 3.5, -14.0], p))
        strain_sh = [0.0, 0.0, 0.0]
        if real_time(T_K2) <= t < real_time(T_RELEASE):
            uh = span(t, real_time(T_K2), real_time(T_RELEASE))
            amp = 0.25 + 0.75 * ease_in(uh, 1.5)
            strain_sh = [amp * math.sin(t * 115), amp * math.cos(t * 130), 0.0]
        e1, l1 = kit.shake_dual(t * KF, real_time(T_K2) * KF, 3.2, 2.3, decay=2.2, length=10)
        e2, l2 = kit.shake_dual(t * KF, real_time(T_RELEASE) * KF, 4.8, 3.4, decay=2.5, length=14)
        return look(add3(eye, add3(add3(e1, e2), strain_sh)), add3(target, add3(add3(l1, l2), scale3(strain_sh, 0.5))))
    if t < _cut_start_t(4):
        # Cut 03: Low worm's-eye oncoming front-3/4 track — roots tower overhead and bleed off-screen; blooms burst toward lens.
        d = shot_dist(a)
        u = span(a, act_cut_time("03", 1), act_cut_time("04", 1))
        ahead = lerp(74.0, 38.0, smooth(u))
        flank = lerp(24.0, 44.0, smooth(u))
        height = lerp(6.2, 11.2, smooth(u))
        _, side, _ = path_frame(d)
        eye = add3(path(d + ahead), scale3(side, flank))
        eye[1] = height
        target = add3(path(max(0.0, d - lerp(10.0, 24.0, smooth(u)))), [0.0, lerp(4.0, 8.5, smooth(u)), 0.0])
        e_sh, l_sh = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
        for when, _, _ in GROUND_HITS:
            es, ls = kit.shake_dual(t * KF, real_time(when) * KF, 5.2, 3.4, decay=2.4, length=12)
            e_sh, l_sh = add3(e_sh, es), add3(l_sh, ls)
            dt_g = t - real_time(when)
            if 0.0 <= dt_g < 0.26:
                e_sh = add3(e_sh, [0.0, -5.5 * math.exp(-dt_g * 12.0) * math.sin(dt_g * 40.0), 0.0])
        es, ls = kit.shake_dual(t * KF, real_time(T_SURGE1) * KF, 4.0, 2.8, decay=2.2, length=10)
        return look(add3(eye, add3(e_sh, es)), add3(target, add3(l_sh, ls)))
    if t < _cut_start_t(5):
        # Cut 04: Dramatic high-angle diving swoop — shows the entire coiling root-forest & blooming flowers tearing toward goal!
        d = shot_dist(a)
        u = span(a, act_cut_time("04", 1), act_cut_time("05", 1))
        ahead = lerp(6.0, 30.0, smooth(u))
        flank = lerp(62.0, 47.0, smooth(u))
        height = lerp(54.0, 22.0, smooth(u))
        _, side, _ = path_frame(d)
        eye = add3(path(max(0.0, d + ahead)), scale3(side, flank))
        eye[1] = height
        target = add3(path(max(0.0, d + lerp(-16.0, 4.0, smooth(u)))), [0.0, lerp(5.0, 3.0, smooth(u)), 0.0])
        wobble = [0.45 * math.sin(t * 42.0), 0.35 * math.cos(t * 35.0), 0.0]
        e_sh, l_sh = kit.shake_dual(t * KF, real_time(T_SURGE2) * KF, 4.2, 2.9, decay=2.2, length=10)
        e_sh = add3(wobble, e_sh)
        for when, _, _ in GROUND_HITS:
            es, ls = kit.shake_dual(t * KF, real_time(when) * KF, 4.6, 3.0, decay=2.2, length=10)
            e_sh, l_sh = add3(e_sh, es), add3(l_sh, ls)
        return look(add3(eye, e_sh), add3(target, l_sh))
    # Cut 05: Low apocalyptic oncoming finale — flared root canopy & giant blooming wreath fill frame as ball detonates into lens!
    u = span(a, act_cut_time("05", 1), A_END)
    d = shot_dist(a)
    _, side, up = path_frame(D_END)
    anchor = path(D_END + lerp(18.0, 1.0, ease_out(u, 1.3)))
    eye = add3(anchor, add3(scale3(side, lerp(18.0, 1.5, ease_out(u, 1.5))), scale3(up, lerp(-3.0, 1.5, smooth(u)))))
    eye[1] = max(6.2, eye[1])
    target = add3(path(max(0.0, D_STOP - lerp(12.0, -4.0, smooth(u)))), [0.0, lerp(7.0, 4.0, smooth(u)), 0.0])
    e_sh, l_sh = kit.shake_dual(t * KF, real_time(T_LUNGE) * KF, 4.5, 3.0, decay=2.4, length=14)
    return look(add3(eye, e_sh), add3(target, l_sh))


ROLL_TRACK = author.track([
    (0, 0.0), (k(real_time(T_CROUCH)), -6.0), (k(real_time(T_JUMP)), 5.0), (CUTS[1][1] - 1, 2.0),
    (CUTS[1][1], 11.0), (k(real_time(T_K1)), -9.0), (CUTS[2][1] - 1, 4.0),
    (CUTS[2][1], -10.0), (k(real_time(T_RELEASE)), -10.0), (CUTS[3][1] - 1, -12.0),
    (CUTS[3][1], -14.0), (CUTS[4][1] - 1, -6.0),
    (CUTS[4][1], 14.0), (CUTS[5][1] - 1, 5.0),
    (CUTS[5][1], -12.0), (FRAMES - 1, 4.0)], FRAMES)


def camera_roll(t):
    base = sample_track_at(ROLL_TRACK, t)
    kicks = (
        _roll_kick(t, real_time(T_JUMP), 6.5, 0.14)
        + _roll_kick(t, real_time(T_K1), -11.5, 0.14)
        + _roll_kick(t, real_time(T_K2), 11.0, 0.14)
        + _roll_kick(t, real_time(T_RELEASE), -11.5, 0.16)
        + _roll_kick(t, real_time(T_SURGE1), 7.5, 0.12)
        + _roll_kick(t, real_time(T_SURGE2), -8.0, 0.12)
        + _roll_kick(t, real_time(T_LUNGE), 9.0, 0.14)
    )
    for when, _, _ in GROUND_HITS:
        kicks += _roll_kick(t, real_time(when), -8.0, 0.13)
    return base + kicks


# ---------------------------------------------------------------- effect parts

HIDDEN = [0.0, 0.0, 0.0]
_POLY_IDS = iter(range(1, 64))


class Part:
    def __init__(self, name, texture, polygons, opaque=False, repeat=(False, False), scroll=None):
        self.name, self.texture, self.polygons = name, texture, polygons
        self.poly_id = 0 if opaque else next(_POLY_IDS)
        self.repeat, self.scroll = repeat, scroll
        self.t = [[0.0, 0.0, 0.0] for _ in range(FRAMES)]
        self.r = [kit.IDENTITY] * FRAMES
        self.s = [HIDDEN] * FRAMES
        self.alpha = [0] * FRAMES
        self.uv = [(0.0, 0.0)] * FRAMES

    def show(self, f, t, r, s, alpha=31, uv=None):
        alpha = max(0, min(31, round(alpha)))
        if alpha < 1:
            return
        self.t[f], self.r[f], self.alpha[f] = list(t), r, alpha
        self.s[f] = [s, s, s] if isinstance(s, (int, float)) else list(s)
        if uv is not None:
            self.uv[f] = uv

    def billboard(self, f, t, eye, size, alpha, spin=0.0):
        self.show(f, t, kit.billboard(t, eye, spin), [size, size, 1.0], alpha)

    def ribbon(self, f, a, b, eye, width, alpha):
        length = math.dist(a, b)
        if length > 1e-3:
            self.show(f, a, kit.ribbon(a, b, eye), [width, length, 1.0], alpha)


def square(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size / 2
    return [[((-h, -h, 0), (0, 1), colour), ((h, -h, 0), (1, 1), colour), ((h, h, 0), (1, 0), colour),
             ((-h, h, 0), (0, 0), colour)]]


def floor_square(colour=(1.0, 1.0, 1.0)):
    return [[((-0.5, 0, 0.5), (0, 1), colour), ((0.5, 0, 0.5), (1, 1), colour), ((0.5, 0, -0.5), (1, 0), colour),
             ((-0.5, 0, -0.5), (0, 0), colour)]]


def strip(colour=(1.0, 1.0, 1.0)):
    return [[((-0.5, 0, 0), (0, 1), colour), ((0.5, 0, 0), (1, 1), colour), ((0.5, 1, 0), (1, 0), colour),
             ((-0.5, 1, 0), (0, 0), colour)]]


def sphere_polygons(sides=8, bands=5, shade=None, u_rep=2.0, v_rep=1.0):
    polys = []
    for b in range(bands):
        for j in range(sides):
            quad = []
            for bb, jj in ((b, j), (b, j + 1), (b + 1, j + 1), (b + 1, j)):
                lat = math.pi * (bb / bands - 0.5)
                lon = 2 * math.pi * jj / sides
                p = (math.cos(lat) * math.cos(lon), math.sin(lat), math.cos(lat) * math.sin(lon))
                colour = shade(p) if shade else (1.0, 1.0, 1.0)
                quad.append((p, (u_rep * jj / sides, v_rep * bb / bands), colour))
            polys.append(quad)
    return polys


def sky_polygons():
    bands = [(-90, 1, 0.22), (-13, 1, 0.38), (2, 0.67, 0.55), (17, 0.34, 0.82),
             (32, 0, 0.64), (53, 0.23, 0.40), (90, 0, 0.22)]
    sides = 20

    def point(j, band):
        angle, v, shade = band
        lat, lon = math.radians(angle), math.tau * j / sides - math.radians(119)
        longitude = 4 * j / sides
        u = 1 - abs(1 - longitude) if longitude <= 2 else 0.60 * (1 - abs(3 - longitude))
        if longitude >= 2:
            shade *= 0.71
        return ((math.cos(lat) * math.cos(lon), math.sin(lat), math.cos(lat) * math.sin(lon)),
                (u, v), (0.86 * shade, shade, min(1, 1.09 * shade)))

    return [[point(i, a), point(i + 1, a), point(i + 1, b), point(i, b)]
            for a, b in zip(bands, bands[1:]) for i in range(sides)]


def aura_polygons(front):
    def point(j, top):
        a = math.pi * (j / 10 - 0.5)
        x, depth = math.sin(a), math.cos(a)
        y = -10.0 - depth * (2 if front else 0)
        if top:
            y = 13 - 17 * depth if front else 17 + 4 * depth
        radius = 12.7 if top else 8.5
        return ((radius * x, y, (6 if front else -9) * depth), (j / 10, 1 - top), (1, 1, 1))

    return [[point(i, 0), point(i + 1, 0), point(i + 1, 1), point(i, 1)] for i in range(10)]


def helix_vine(phase, turns=1.25, segments=13, sides=3):
    def centre(s_u):
        a = phase + 2 * math.pi * turns * s_u
        r = 4.0 - 1.4 * s_u
        return [r * math.cos(a), VINE_TOP * s_u, REST[2] + r * math.sin(a) + 0.5 * s_u]

    lengths, prev = [0.0], centre(0.0)
    for i in range(1, segments + 1):
        p = centre(i / segments)
        lengths.append(lengths[-1] + math.dist(p, prev))
        prev = p
    polys = []
    rings = []
    for i in range(segments + 1):
        u = i / segments
        c = centre(u)
        tangent = kit.unit(sub3(centre(min(1.0, u + 0.01)), centre(max(0.0, u - 0.01))))
        side = kit.unit(kit.cross([0.0, 0.0, 1.0] if abs(tangent[2]) < 0.9 else [1.0, 0.0, 0.0], tangent))
        up = kit.cross(tangent, side)
        radius = 0.62 - 0.32 * u
        ring = []
        for j in range(sides + 1):
            a = 2 * math.pi * j / sides
            n = add3(scale3(side, math.cos(a)), scale3(up, math.sin(a)))
            ring.append((add3(c, scale3(n, radius)), (2.0 * j / sides, lengths[i] / MASK_SPAN), bark_colour(n, i * 5.0, 7)))
        rings.append(ring)
    for i in range(segments):
        for j in range(sides):
            polys.append([rings[i][j], rings[i][j + 1], rings[i + 1][j + 1], rings[i + 1][j]])
    return polys, lengths[-1]


VINE_LENGTH = helix_vine(0.0)[1]


def mask_offset(front, v_base):
    return MASK_SIGN * (0.5 - (front - v_base) / MASK_SPAN)


def crown_polygons(sides=10, height=1.0):
    polys = []
    for j in range(sides):
        a0, a1 = 2 * math.pi * j / sides, 2 * math.pi * (j + 1) / sides
        polys.append([((math.cos(a0), math.sin(a0), 0.0), (j / sides * 2, 1.0), (1, 1, 1)),
                      ((math.cos(a1), math.sin(a1), 0.0), ((j + 1) / sides * 2, 1.0), (1, 1, 1)),
                      ((1.6 * math.cos(a1), 1.6 * math.sin(a1), height), ((j + 1) / sides * 2, 0.0), (1, 1, 1)),
                      ((1.6 * math.cos(a0), 1.6 * math.sin(a0), height), (j / sides * 2, 0.0), (1, 1, 1))])
    return polys


def flame_cone_polygons(sides=8, segments=3, tint=(1.0, 1.0, 1.0), seed=0.0):
    """Organic twisted witch-fire shroud plus radial flame fins: reads as jagged fire from side and head-on."""
    polys = []
    # Twisted jagged flame sleeve (narrow nose around ball, asymmetric flaring tongues trailing along -Z)
    stations = [(0.06, 0.16, 0.85), (-0.22, 0.56, 1.0), (-0.62, 0.82, 0.86), (-1.0, 0.48, 0.36)]
    rings = []
    for i, (z_base, r_base, shade) in enumerate(stations):
        u_s = i / segments
        v = 2.0 * (1.0 - u_s)
        col = tuple(c * shade for c in tint)
        ring = []
        for j in range(sides + 1):
            a = 2 * math.pi * j / sides + u_s * 0.7 + seed
            tongue = 1.0 + 0.28 * math.sin(3 * a + seed + i * 0.9) + 0.18 * math.cos(5 * a - seed)
            r = r_base * (1.0 if i == 0 else tongue)
            z = z_base - (0.18 * (j % 2) if i == segments else 0.0)
            ring.append(((r * math.cos(a), r * math.sin(a), z), (2.5 * j / sides, v), col))
        rings.append(ring)
    for i in range(segments):
        for j in range(sides):
            polys.append([rings[i][j], rings[i][j + 1], rings[i + 1][j + 1], rings[i + 1][j]])
    # Radial licking flame fins tapering to pointed tips so head-on camera sees jagged fire with no boxy edges
    fins = 5
    for k_fin in range(fins):
        a = 2 * math.pi * k_fin / fins + seed * 0.7
        ca, sa = math.cos(a), math.sin(a)
        tx, ty = -sa, ca
        reach = 0.96 + 0.26 * (k_fin % 2)
        c0 = tuple(c * 1.0 for c in tint)
        c1 = tuple(c * 0.92 for c in tint)
        c2 = tuple(c * 0.45 for c in tint)
        w1 = 0.12 * math.sin(k_fin * 1.9 + 1)
        w2 = 0.18 * math.sin(k_fin * 1.9 + 2)
        p0_in = (ca * 0.12, sa * 0.12, 0.04)
        p0_out = (ca * 0.44, sa * 0.44, -0.06)
        p1_in = (ca * 0.26, sa * 0.26, -0.34)
        p1_out = (ca * reach * 0.86 + tx * w1, sa * reach * 0.86 + ty * w1, -0.44)
        p2_tip = (ca * reach + tx * w2, sa * reach + ty * w2, -0.96)
        polys.append([(p0_in, (0.1, 2.0), c0), (p0_out, (0.9, 2.0), c0),
                      (p1_out, (0.9, 1.0), c1), (p1_in, (0.1, 1.0), c1)])
        polys.append([(p1_in, (0.1, 1.0), c1), (p1_out, (0.9, 1.0), c1), (p2_tip, (0.5, 0.0), c2)])
    return polys


def shard_polygons():
    return [[((-0.4, -0.5, 0), (0.1, 1), (1, 1, 1)), ((0.4, -0.5, 0), (0.9, 1), (1, 1, 1)), ((0.0, 0.6, 0), (0.5, 0.05), (1, 1, 1))]]


def camera_basis(eye, target):
    z = kit.unit(sub3(eye, target))
    x = kit.unit(kit.cross([0.0, 1.0, 0.0], z))
    return x, kit.cross(z, x), z


# ---------------------------------------------------------------- effect 1: world and build-up

def world_effect(eyes, targets):
    sky = Part("sky", "db_sky", sky_polygons(), opaque=True)
    sigil = Part("sigil", "db_sigil", floor_square())
    player = player_track(kit.node_list("model/char/pbb/pbb000000.nsbmd"))
    back_fire = Part("spirit", "db_wisp", aura_polygons(False), repeat=(True, False), scroll=(0.44, 0))
    front_fire = Part("veil", "db_wisp", aura_polygons(True), repeat=(True, False), scroll=(-0.65, 0))
    vines = []
    for i in range(3):
        polys, _ = helix_vine(2 * math.pi * i / 3)
        vines.append(Part(f"vine{i}", "db_bark", polys, opaque=True, repeat=(True, False)))
    petals = [Part(f"petal{i}", "db_leaf", square()) for i in range(6)]
    dusts = [Part(f"dust{i}", "db_dust", square()) for i in range(2)]
    cracks = [Part(f"crack{i}", "db_crack", floor_square()) for i in range(2)]
    debris = [Part(f"debris{i}", "db_debris", square()) for i in range(5)]
    bolts = [Part(f"bolt{i}", "db_bolt", strip()) for i in range(2)]

    petal_starts = [[-26.0, 14.0, 18.0], [22.0, 18.0, 24.0], [-30.0, 6.0, -4.0], [28.0, 9.0, 6.0], [-12.0, 20.0, 30.0],
                    [14.0, 4.0, 32.0]]
    for f in range(FRAMES):
        rt = f / KF
        t = action_time(rt)
        eye, target = eyes[f], targets[f]
        radius = sky_radius(t)
        rotation = 1.6 * t
        if act_cut_time("03", 1) <= t < act_cut_time("04", 1):
            rotation = 158 + 1.6 * t
        sky.show(f, eye, kit.yaw(rotation), radius, 31)

        if T_CROUCH <= t < T_RELEASE + 0.12:
            charge = smooth(span(t, T_CROUCH, T_JUMP + 0.19))
            fade = 1.0 - smooth(span(t, T_K2 + 0.10, T_RELEASE + 0.12))
            surge = max(pulse(t, beat, 0.10, 0.18) for beat in (T_JUMP, T_K1, T_K2))
            centre = kit.world_point(player, ("root",), f, PIVOT)
            facing = kit.billboard(centre, eye)
            width = (0.76 + 0.24 * charge + 0.13 * surge) * (0.65 + 0.35 * fade)
            height = (0.46 + 0.54 * charge + 0.13 * surge + 0.055 * math.sin(t * 24))
            back_fire.show(f, centre, facing, [width, height, 1], (26 + 5 * surge) * charge * fade)
            front_fire.show(f, centre, facing, [width, height, 1], (17 + 5 * surge) * charge * fade)

        if T_LIFT0 - 0.1 <= t < T_JUMP + 0.30:
            grow = ease_out(span(t, T_LIFT0 - 0.1, T_LIFT0 + 0.4), 2)
            flash = pulse(t, T_JUMP, 0.04, 0.16)
            fade = 1 - span(t, T_JUMP + 0.08, T_JUMP + 0.30)
            size = 26.0 * grow + 24.0 * flash
            sigil.show(f, [REST[0], 0.12, REST[2] * (1.0 - 0.5 * flash)], kit.yaw(-t * 40.0), [size, 1.0, size], (14 + 12 * grow + 5 * flash) * fade)
        for i, vine in enumerate(vines):
            front = VINE_LENGTH * span(t, T_LIFT0 + 0.03 * i, T_LIFT1 - 0.05) ** 0.8
            if t >= T_LIFT1 + 0.04:
                front = VINE_LENGTH * (1 - ease_in(span(t, T_LIFT1 + 0.04, T_CROUCH + 0.04), 1.6))
            if front > 0.3 and t < T_CROUCH + 0.06:
                vine.show(f, [0.0, 0.0, 0.0], kit.IDENTITY, 1.0, uv=(0.0, mask_offset(front, 0.0)))

        for i, petal in enumerate(petals):
            start = petal_starts[i]
            if t < 0.62:
                position = add3(start, [3.0 * t * (1 if i % 2 else -1), -4.0 * t, 1.5 * t])
            elif t < 0.72:
                position = add3(start, [3.0 * 0.62 * (1 if i % 2 else -1), -4.0 * 0.62, 1.5 * 0.62])
            else:
                u = ease_in(span(t, 0.72, 1.18 + 0.03 * i), 2.2)
                held = add3(start, [3.0 * 0.62 * (1 if i % 2 else -1), -4.0 * 0.62, 1.5 * 0.62])
                ball = ball_path(t, rt)
                a = u * 2.4 + i
                swirl = [math.cos(a) * 5.0 * (1 - u), 0.0, math.sin(a) * 5.0 * (1 - u)]
                position = add3(lerp3(held, ball, u), swirl)
                if u >= 0.98:
                    continue
            spin = 140 * t + 60 * i if t < 0.62 or t >= 0.72 else 140 * 0.62 + 60 * i
            size = 2.6 * (1 - 0.6 * span(t, 0.9, 1.2))
            petal.billboard(f, position, eye, size, 30 * span(t, 0.0, 0.12), spin)

        events = [(T_JUMP, [0.0, 1.0, 0.0], 0)] + [(when, point, 1) for when, point, _ in GROUND_HITS]
        for when, point, kind in events:
            if when <= t <= when + 0.55:
                u = span(t, when, when + 0.55)
                for i, dust in enumerate(dusts):
                    side = -1 if i == 0 else 1
                    spread = (10.5 if kind == 0 else 16.0) * ease_out(u, 2)
                    position = [point[0] + side * spread, 2.0 + (5.5 if kind == 0 else 10.0) * ease_out(u, 2), point[2]]
                    dust.billboard(f, position, eye, (14.0 if kind == 0 else 24.0) * lerp(0.55, 1.25, ease_out(u, 2)),
                                   28 * (1 - u) ** 1.15, 75 * u * side)
        if T_JUMP <= t <= T_JUMP + 0.48:
            a_j = t - T_JUMP
            for j, chunk in enumerate(debris):
                angle = j * math.tau / len(debris) + 0.35
                speed = 18.0 + 6.0 * (j % 3)
                position = [math.cos(angle) * speed * a_j, 0.8 + 30.0 * a_j - 68.0 * a_j * a_j,
                            math.sin(angle) * speed * a_j]
                if position[1] > -0.5:
                    chunk.billboard(f, position, eye, 2.4 + 0.9 * (j % 2), 30, 420 * a_j + j * 55)
        for i, (when, point, direction) in enumerate(GROUND_HITS[:2]):
            if t >= when:
                u = ease_out(span(t, when, when + 0.18), 2)
                yaw = math.degrees(math.atan2(direction[0], direction[2]))
                cracks[i].show(f, [point[0], 0.15, point[2]], kit.yaw(yaw), [34.0 * u, 1.0, 48.0 * u], 26 * (1 - 0.4 * span(t, when + 0.4, when + 1.6)))
            if when <= t <= when + 0.75:
                a = t - when
                for j, chunk in enumerate(debris):
                    angle = j * math.tau / len(debris) + i
                    speed = 26.0 + 8.0 * (j % 3)
                    position = [point[0] + math.cos(angle) * speed * a * 0.9, 1.0 + 48.0 * a - 60.0 * a * a,
                                point[2] + math.sin(angle) * speed * a * 0.6 - 10 * a]
                    if position[1] > -1.0:
                        chunk.billboard(f, position, eye, 3.2 + 1.2 * (j % 2), 31, 400 * a + j * 50)

        if act_cut_time("03", 1) <= t < A_END:
            right, up, back = camera_basis(eye, target)
            bolt_beats = [
                (0, act_cut_time("03", 1) + 0.18, -135.0),
                (0, act_cut_time("05", 1) + 0.12, -115.0),
                (1, act_cut_time("05", 1) + 0.06, 125.0),
            ]
            for bi, when, lateral in bolt_beats:
                flash = max(0.0, 1 - abs(t - when) / 0.08)
                if flash > 0:
                    base = add3(target, add3(scale3(back, -210.0), scale3(right, lateral)))
                    base[1] = -20.0
                    tip = add3(base, [22.0 * (1 if bi else -1), 270.0, 0.0])
                    bolts[bi].ribbon(f, base, tip, eye, 52.0, 31 * flash)
    return [sky, sigil, back_fire, front_fire] + vines + petals + dusts + cracks + debris + bolts


# ---------------------------------------------------------------- effect 2: the ball's witch fire

class Flame(NamedTuple):
    name: str
    tint: tuple
    seed: float
    scroll: tuple
    spin: float
    radius: float
    length: float
    alpha: int
    lead: float

    def mesh(self):
        return flame_cone_polygons(tint=self.tint, seed=self.seed)


FIRE_LAYERS = (
    Flame("inner", (.42, 1, .34), 0, (.9, -2.6), 210, 11.5, 28, 18, 1.2),
    Flame("outer", (.94, .42, 1), 1.9, (-.7, -1.9), -155, 17.5, 39, 12, 1.6),
)


MOTE_PERIOD = .5
MOTE_COUNT = 4


def mote_age(t, i):
    return ((t-T_RELEASE)/MOTE_PERIOD+i/MOTE_COUNT) % 1


def mote_pose(i, age, origin, side, up):
    a = i * 2.4
    drift = add3(scale3(side, math.cos(a) * 9.0 * age), scale3(up, math.sin(a) * 7.0 * age))
    return add3(origin, drift), 3.2 * (1 - 0.5 * age), 31 * (1 - age) ** 0.8


def ball_effect(eyes, targets):
    core = Part("core", "db_glow", square(1.0, (0.65, 1.0, 0.55)))
    flare = Part("flare", "db_aura", square(1.0, (1.0, 0.92, 1.0)))
    flames = [Part(layer.name, "db_flame", layer.mesh(), repeat=(True, True), scroll=layer.scroll)
              for layer in FIRE_LAYERS]
    motes = [Part(f"mote{i}", "db_spark", square()) for i in range(MOTE_COUNT)]
    crown = Part("crown", "db_crown", crown_polygons(), repeat=(True, False))
    star = Part("star", "db_spark", square())
    ring1 = Part("ring1", "db_ring", square())
    shell = Part("shell", "db_shell", sphere_polygons(8, 5), repeat=(True, True))
    cracks = Part("cracks", "db_crack", sphere_polygons(8, 5, u_rep=2.0, v_rep=1.0), repeat=(True, True))
    streaks = [Part(f"streak{i}", "db_glow", strip((0.9, 0.7, 1.0))) for i in range(4)]
    shards = [Part(f"shard{i}", "db_shard", shard_polygons()) for i in range(6)]
    ring2 = Part("ring2", "db_ring", square())

    release_point = ball_path(T_RELEASE)
    for f in range(FRAMES):
        rt = f / KF
        t = action_time(rt)
        eye = eyes[f]
        b = ball_path(t, rt)
        throb = 0.5 + 0.5 * math.sin(t * 24)
        if T_LIFT0 + 0.2 <= t < T_RELEASE:
            charge = smooth(span(t, T_LIFT0 + 0.2, T_LIFT1)) * (1 + 0.7 * span(t, T_K2, T_RELEASE))
            coil_pulse = 3.5 * pulse(t, T_COCK1, 0.16, 0.10)
            core.billboard(f, b, eye, (5.5 + 1.0 * throb) * charge + 6.5 * span(t, T_K2, T_RELEASE) + coil_pulse, 21 * min(1.0, charge))
        elif t >= T_RELEASE:
            d = shot_dist(t)
            tangent, _, _ = path_frame(d)
            burst = 1 - span(t, T_RELEASE, T_RELEASE + 0.25)
            core.billboard(f, b, eye, 14.5 + 2.5 * throb + 14.0 * burst, 27)
            flare.billboard(f, sub3(b, scale3(tangent, 0.8)), eye, 31.0 + 5.0 * throb + 22 * burst, 24, t * 180)
            grow = ease_out(span(t, T_RELEASE, T_RELEASE + 0.2), 2)
            rotation = kit.aim(tangent)
            for flame, layer in zip(flames, FIRE_LAYERS):
                rot = author.mul3(author.euler([0, 0, t * layer.spin]), rotation)
                flame.show(f, add3(b, scale3(tangent, layer.lead)), rot,
                           [layer.radius * grow, layer.radius * grow, layer.length * grow], layer.alpha)
            for i, mote in enumerate(motes):
                age = mote_age(t, i)
                born = t - age * MOTE_PERIOD
                if born < T_RELEASE + 0.05:
                    continue
                origin = ball_path(born)
                _, side, up = path_frame(shot_dist(born))
                pos, size, alpha = mote_pose(i, age, origin, side, up)
                mote.billboard(f, pos, eye, size, alpha, 300 * t)

        if T_LIFT0 + 0.3 <= t < T_JUMP + 0.12:
            grow = ease_out(span(t, T_LIFT0 + 0.3, T_LIFT1), 2) * (1 - ease_in(span(t, T_JUMP - 0.05, T_JUMP + 0.12), 2))
            facing = kit.billboard(b, eye)
            ring1.show(f, b, author.mul3(author.euler([38, 0, t * 220]), facing), [11.0 * grow, 11.0 * grow, 1.0], 26)
            ring2.show(f, b, author.mul3(author.euler([-34, 20, -t * 280]), facing), [14.0 * grow, 14.0 * grow, 1.0], 20)
        if T_K1 <= t <= T_K1 + 0.32:
            u = span(t, T_K1, T_K1 + 0.32)
            rotation = kit.aim([0.0, 0.0, 1.0])
            crown.show(f, add3(CONTACT1, [0.0, 0.0, 1.0]), author.mul3(author.euler([0, 0, 40 * u]), rotation),
                       [3.5 + 9.5 * ease_out(u, 2), 3.5 + 9.5 * ease_out(u, 2), 5.0 + 9.0 * u], 30 * (1 - u) ** 1.3)
            ring1.billboard(f, CONTACT1, eye, lerp(5.0, 36.0, ease_out(u, 2.5)), 31 * (1 - u))
        for when, size in ((T_K1, 24.0), (T_K2, 22.0), (T_RELEASE, 40.0)):
            if when <= t <= when + 0.16:
                u = span(t, when, when + 0.16)
                star.billboard(f, b if when != T_RELEASE else release_point, eye, size * (1 + 0.5 * u), 31 * (1 - u), 45 * u)

        if T_FREEZE <= t < T_RELEASE:
            snap = 1.0 + 0.5 * (1 - ease_out(span(t, T_FREEZE, T_FREEZE + 0.1), 2))
            u_h = span(rt, real_time(T_K2), real_time(T_RELEASE))
            strain = (0.08 + 0.18 * u_h) * math.sin(rt * 115) if t >= T_K2 else 0.0
            shell.show(f, b, author.euler([20, t * 25, 10]), 3.3 * snap + strain, 17 + 7 * span(t, T_K2, T_RELEASE))
            if t >= T_K2:
                u = span(t, T_K2, T_RELEASE)
                cracks.show(f, b, author.euler([20, t * 25, 10]), 3.45 + strain, 10 + 21 * u ** 0.75)
        if T_K2 + 0.02 <= t < T_RELEASE:
            u = span(t, T_K2 + 0.02, T_RELEASE)
            right, up, _ = camera_basis(eye, b)
            for i, streak in enumerate(streaks):
                cycle = (u * 3 + i / 4) % 1.0
                a = math.radians(45 + 90 * i + 20 * u)
                direction = add3(scale3(right, math.cos(a)), scale3(up, math.sin(a)))
                far = lerp(30.0, 5.0, ease_in(cycle, 1.5))
                near = max(3.5, far - 14.0)
                streak.ribbon(f, add3(b, scale3(direction, near)), add3(b, scale3(direction, far)), eye, 2.2,
                              26 * math.sin(math.pi * cycle))
        if T_RELEASE <= t <= T_RELEASE + 0.45:
            a = t - T_RELEASE
            u = a / 0.45
            for i, shard in enumerate(shards):
                angle = i * 1.047 + 0.4
                direction = kit.unit([math.cos(angle), math.sin(angle) * 0.8, 0.3 * math.sin(angle * 2)])
                position = add3(release_point, scale3(direction, 4.0 + 62.0 * ease_out(u, 1.8)))
                shard.show(f, position, author.euler([400 * a + i * 60, 300 * a, i * 30]), 3.4 * (1 - 0.4 * u), 30 * (1 - u))
            ring2.billboard(f, release_point, eye, lerp(10.0, 82.0, ease_out(u, 2.2)), 31 * (1 - u) ** 1.1)
            # Blazing cursed impact cone shrouding the root origin so no empty rear stump is ever visible on launch.
            if u < 0.82:
                uc = u / 0.82
                rot0 = kit.aim(path_frame(2.0)[0])
                crown.show(f, sub3(release_point, scale3(path_frame(2.0)[0], 4.0)),
                           author.mul3(author.euler([0, 0, -140 * uc]), rot0),
                           [lerp(12.0, 26.0, ease_out(uc, 1.8)), lerp(12.0, 26.0, ease_out(uc, 1.8)),
                            lerp(16.0, 38.0, ease_out(uc, 1.8))], 30 * (1 - uc) ** 1.2)
    return [core, flare] + flames + motes + [crown, star, ring1, shell, cracks] + streaks + shards + [ring2]


# ---------------------------------------------------------------- effect 3: roots

SEGMENTS = 4
ROOT_START = 0.0


def roots_effect(eyes, targets):
    parts, reveals = [], []
    for root in TRUNKS:
        bounds = [root.length * i / SEGMENTS for i in range(SEGMENTS + 1)]
        bounds[0] = ROOT_START
        for i in range(SEGMENTS):
            part = Part(f"{root.name}{i}", "db_bark", tube_polygons(root, bounds[i], bounds[i + 1], ROOT_STEP, bounds[i]),
                        opaque=True, repeat=(True, False))
            parts.append(part)
            reveals.append((part, root, bounds[i], bounds[i + 1]))
    for root in BRANCHES:
        part = Part(root.name, "db_bark", tube_polygons(root, 0.0, root.length, 11.5, 0.0), opaque=True, repeat=(True, False))
        parts.append(part)
        reveals.append((part, root, 0.0, root.length))
    cones = [(Part(f"tip_{root.name}", "db_tip", cone_polygons(outer=root in TRUNKS[1:]),
                   opaque=True, repeat=(True, False)), root) for root in ROOTS]
    samples = {id(part): [(root.centre(x), root.radius(x)) for x in [s_a + (s_b - s_a) * i / 12 for i in range(13)]]
               for part, root, s_a, s_b in reveals}

    for f in range(FRAMES):
        t = action_time(f / KF)
        if t < T_RELEASE:
            continue
        for part, root, s_a, s_b in reveals:
            front = root.front(t)
            if front <= s_a:
                continue
            if min(math.dist(eyes[f], c) - r for c, r in samples[id(part)]) > sky_radius(t) - 4.0:
                continue
            part.show(f, [0.0, 0.0, 0.0], kit.IDENTITY, 1.0, uv=(0.0, mask_offset(min(front, s_b + 3.0), s_a)))
        for cone, root in cones:
            front = root.front(t)
            if root is TRUNKS[0]:
                distance = min(shot_dist(t) - TIP_GAP, D_STOP + 2 * SPINE_R)
                if distance <= ROOT_START:
                    continue
                start = max(ROOT_START, front)
                centre = root.centre(start)
                radius = root.radius(start) * smooth(clamp01((distance - ROOT_START) / 22.0))
                target = path(distance)
                cone.show(f, centre, kit.aim(sub3(target, centre)), [radius, radius, math.dist(target, centre)])
            elif (ROOT_START if root in TRUNKS else 0.0) < front < root.length - 1.0:
                radius = root.radius(front)
                centre = root.centre(front)
                if root in TRUNKS[1:]:
                    reach = min(shot_dist(t), D_STOP + 2 * SPINE_R)
                    target = path(reach - (8.0 if root is TRUNKS[1] else 12.0))
                    outward = sub3(centre, path(front))
                    direction = sub3(target, centre)
                    rotation = kit.aim(direction, kit.unit(outward))
                    radius *= smooth(clamp01((front - ROOT_START) / 16.0))
                    length = math.dist(centre, target)
                else:
                    rotation = kit.aim(root.tangent(front))
                    length = 2.8 * radius * smooth(clamp01(front / 10.0))
                cone.show(f, centre, rotation, [radius, radius, length])
    return parts + [cone for cone, _ in cones]


# ---------------------------------------------------------------- effect 4: nightshade flowers

def bloom_scale(t, start, size):
    u = (t - start) / 0.30
    if u <= 0:
        return None
    if u < 0.24:
        g = ease_out(u / 0.24, 2.0)
        return [size * 0.22 * g, size * 0.22 * g, size * 1.28 * g], 85.0
    if u < 0.38:
        p = smooth(span(u, 0.24, 0.38))
        return [size * lerp(0.22, 0.34, p), size * lerp(0.22, 0.34, p), size * lerp(1.28, 1.36, p)], lerp(85.0, 72.0, p)
    v = span(u, 0.38, 1.0)
    open_ = ease_out(v, 2.2)
    over = 1.0 + 0.16 * math.sin(math.pi * v) * (1 - v)
    xy = lerp(0.34, 1.0, open_) * over
    return [size * xy, size * xy, size * lerp(1.36, 0.90, open_)], 72.0 * (1 - open_)


def flowers_effect(eyes, targets):
    mesh = flower_polygons()
    parts = []
    for index, (host, s, angle, size, delay) in enumerate(CROWN + FLOWERS):
        part = Part(f"flower{index}", "db_petal", mesh, opaque=True)
        crown = index < len(CROWN)
        if angle is None:
            position, facing = path(s), host.tangent(D_STOP)
        else:
            position, normal = host.surface(s, angle)
            position = add3(position, scale3(normal, 1.4))
            facing = (kit.unit(add3(TRUNKS[0].tangent(D_STOP), scale3(normal, 0.32))) if crown
                      else kit.unit(add3(normal, scale3(host.tangent(s), 0.55))))
        start = (act_cut_time("05", 1) - 0.03 + delay) if crown else time_front_reaches(host, s) + delay
        base = kit.aim(facing)
        for f in range(FRAMES):
            t = action_time(f / KF)
            bloom = bloom_scale(t, start, size)
            if bloom is None or math.dist(eyes[f], position) - size > sky_radius(t):
                continue
            scale, twist = bloom
            sway = 4.0 * math.sin(t * 3 + index)
            part.show(f, position, author.mul3(author.euler([0, 0, twist + sway + index * 37]), base), scale)
        parts.append(part)
    return parts


# ---------------------------------------------------------------- effect files

WORLD, BALL_FX, ROOTS_FX, FLOWERS_FX = 1, 2, 3, 4
EFFECTS = (WORLD, BALL_FX, ROOTS_FX, FLOWERS_FX)
ACTIVE = {WORLD: ("00", "01", "02", "03", "04", "05"), BALL_FX: ("00", "01", "02", "03", "04", "05"),
          ROOTS_FX: ("02", "03", "04", "05"), FLOWERS_FX: ("02", "03", "04", "05")}


FX = 4096


def _sparse(values, tolerance, error, interpolate):
    """A channel sampled every 4th or 2nd frame when the engine's interpolation stays within `tolerance`."""
    from nitro.motion import sample_track

    frames = len(values)
    for step in (4, 2):
        last = (frames - 1) - (frames - 1) % step
        samples = values[0:last + 1:step] + values[last + 1:]
        rebuilt = sample_track(samples, frames, step, last, interpolate)
        if all(error(a, b) <= tolerance for a, b in zip(values, rebuilt)):
            return {"step": step, "lastInterp": last, "values": samples}
    return {"step": 1, "lastInterp": frames - 1, "values": list(values)}


def compact_nsbca(name, frames, joints):
    """Like author.build_nsbca, but translation and scale tracks are stored sparsely where that is lossless enough,
    and as 16-bit arrays when their values fit."""
    from nitro import motion, nsbca

    def number(a, b, u):
        return a + (b - a) * u

    def pair(a, b, u):
        return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]

    nodes = []
    for index, joint in enumerate(joints):
        tag, node = index << 24, {}
        node["t"] = []
        for axis, bit in enumerate(nsbca.CONST_T):
            values = [round(p[axis] * FX) for p in joint["t"]]
            if len(set(values)) == 1:
                tag |= bit
                node["t"].append({"const": values[0]})
                continue
            chan = _sparse(values, 0.08 * FX, lambda a, b: abs(a - b), number)
            chan["values"] = [round(v) for v in chan["values"]]
            chan["fx16"] = all(-0x8000 <= v <= 0x7FFF for v in chan["values"])
            node["t"].append(chan)
        raws = [motion.encode_rotation(m) for m in joint["r"]]
        if all(raw == raws[0] for raw in raws):
            tag |= nsbca.CONST_R
            node["r"] = {"const": raws[0]}
        else:
            node["r"] = {"step": 1, "lastInterp": frames - 1, "values": raws}
        if "s" not in joint:
            tag |= nsbca.IDENTITY_S
        else:
            node["s"] = []
            for axis, bit in enumerate(nsbca.CONST_S):
                values = [[round(s[axis] * FX), min(0x7FFF, round(FX / s[axis])) if round(s[axis] * FX) else 0]
                          for s in joint["s"]]
                if all(v == values[0] for v in values):
                    tag |= bit
                    node["s"].append({"const": values[0]})
                    continue
                peak = max(abs(v[0]) for v in values) or 1

                def scale_error(a, b):
                    if a[0] == 0 or min(abs(a[0]), abs(b[0])) <= abs(a[0]) and abs(b[0]) <= abs(a[0]) and b[0] * a[0] >= 0:
                        return 0 if (a[0] == 0 or abs(a[0] - b[0]) <= 0.6 * abs(a[0])) else abs(a[0] - b[0])
                    return abs(a[0] - b[0])
                chan = _sparse(values, 0.015 * peak, scale_error, pair)
                chan["values"] = [[round(a), round(b)] for a, b in chan["values"]]
                chan["fx16"] = all(-0x8000 <= x <= 0x7FFF for v in chan["values"] for x in v)
                node["s"].append(chan)
        nodes.append({"tag": tag, **node})
    return nsbca.build({"version": 1, "anims": [{"name": name, "frames": frames, "flags": 1, "nodes": nodes}]})


def scale_unit(part):
    """Power-of-two mesh scale that keeps the part's scale track (and its inverse) inside 16-bit fixed point."""
    sizes = [abs(v) for s in part.s for v in s if abs(v) > 1e-6]
    if not sizes:
        return 1.0
    unit = 1.0
    while max(sizes) / unit >= 7.9:
        unit *= 2
    while max(sizes) / (unit / 2) < 3.9:
        unit /= 2
    return unit


def hold_hidden(part):
    """While a part is hidden its position and rotation copy the nearest shown frame, so its tracks stay smooth."""
    shown = [f for f in range(FRAMES) if part.s[f] != HIDDEN]
    if not shown:
        return
    for f in range(FRAMES):
        if part.s[f] == HIDDEN:
            near = min(shown, key=lambda g: (abs(g - f), g < f))
            part.t[f], part.r[f], part.alpha[f] = part.t[near], part.r[near], part.alpha[near]


def effect_files(code, parts, active_cuts):
    from effects import nsbma, nsbta
    from nitro import effectmodel

    for p in parts:
        hold_hidden(p)
        unit = scale_unit(p)
        if unit != 1.0:
            p.polygons = [[(scale3(pos, unit), uv, colour) for pos, uv, colour in poly] for poly in p.polygons]
            p.s = [scale3(s, 1 / unit) for s in p.s]

    frame_map, ranges = [None], []
    for nn, start, end in CUTS:
        if nn in active_cuts:
            first = len(frame_map)
            frame_map.extend(list(range(start, end)) + [end - 1])
            ranges.append((f"{nn}_ef", first, len(frame_map) - 1))
        else:
            ranges.append((f"{nn}_ef", 0, 0))
    frames = len(frame_map)
    name = f"eff{code:08d}"
    textures = art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(name, [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
                                      "alpha": 31, "repeat": p.repeat} for p in parts], textures)

    def at(values, g, empty):
        return empty if g is None else values[g]

    first = frame_map[1]
    joints = [{"t": [[0.0, 0.0, 0.0]] * frames, "r": [kit.IDENTITY] * frames}]
    joints += [{"t": [p.t[first if g is None else g] for g in frame_map], "r": [p.r[first if g is None else g] for g in frame_map],
                "s": [at(p.s, g, HIDDEN) for g in frame_map]} for p in parts]
    motion = compact_nsbca("eff", frames, joints)

    def const(value):
        return {"info": 0x2000 | frames, "const": value}

    materials = [{"name": p.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF), "specular": const(0),
                  "emission": const(0), "alpha": {"info": frames, "data": [p.alpha[first if g is None else g] for g in frame_map]}}
                 for p in parts]
    fades = nsbma.encode({"format": "nsbma", "version": 1, "anims": [{"name": name, "frames": frames, "flag": 1,
                                                                      "materials": materials}]})
    uv_mats = []
    for p in parts:
        if p.scroll is None and all(uv == (0.0, 0.0) for uv in p.uv):
            continue
        offsets = []
        for g in frame_map:
            if g is None:
                offsets.append((0.0, 0.0))
            elif p.scroll is not None:
                a_g = action_time(g / KF)
                offsets.append((p.scroll[0] * a_g, p.scroll[1] * a_g))
            else:
                offsets.append(p.uv[g])
        channel = {"last": frames, "flags": 48, "const": 0}
        uv_mats.append({"name": p.name, "scaleS": {"last": frames, "flags": 48, "const": 4096},
                        "scaleT": {"last": frames, "flags": 48, "const": 4096},
                        "rotation": {"last": frames, "flags": 32, "const": 0x10000000},
                        "transS": {"last": frames, "flags": 0, "data": [round(s * 4096) for s, _ in offsets]}
                        if any(s for s, _ in offsets) else channel,
                        "transT": {"last": frames, "flags": 0, "data": [round(v * 4096) for _, v in offsets]}
                        if any(v for _, v in offsets) else dict(channel)})
    uv_anim = (nsbta.encode({"format": "nsbta", "version": 1, "anims": [{"name": name, "frames": frames, "flag": 1,
                                                                          "mode": 3, "materials": uv_mats}]})
               if uv_mats else b"")
    return model, motion, fades, uv_anim, kit.clip_table(ranges, SPEED)


def camera_track():
    return [camera_at(f / KF) for f in range(FRAMES)]


MAX_PARTS = 24


def build_effect_pacs():
    track = camera_track()
    eyes, targets = [e for e, _ in track], [t for _, t in track]
    builders = {WORLD: world_effect, BALL_FX: ball_effect, ROOTS_FX: roots_effect, FLOWERS_FX: flowers_effect}
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        parts = builder(eyes, targets)
        if len(parts) > MAX_PARTS:
            raise ValueError(f"effect {n} has {len(parts)} parts; the engine draws only the first {MAX_PARTS}")
        model, motion, fades, uv_anim, ctb = effect_files(code, parts, ACTIVE[n])
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", ctb), ("03.nsbca", motion),
                            ("04.nsbma", fades), slot5, ("06.bin", b"")])
        entries.append({"code": code, "file": pac.name})
        polys = sum(len(p.polygons) for p in parts)
        print(f"  {pac.name}: {len(parts)} parts, {polys} polygons, model {len(model) / 1024:.1f} KB, "
              f"motion {len(motion) / 1024:.1f} KB")
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- motion pacs

def clips(suffix):
    return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    kit.write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()),
                            ("01.nsbca", kit.camera_nsbca(rig_nodes, CUTS, lambda f: camera_at(f / KF),
                                                          lambda f: camera_roll(f / KF))),
                            ("02.ctb", kit.camera_clip_table(CUTS, SPEED))])
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t, spin, scale = ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin, "s": scale})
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
        kit.write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", clips("at_s0")), ("02.nsbca", player_nsbca(nodes)),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- sound

def _ms(seconds):
    return round(seconds * 1000)


# (bank, sample, offset ms, gain, pitch, max ms, mode); modes: "trim" starts at the transient, "up" swells in.
SOUND_MIXES = [
    ("curse", [("3D_067", 81, 0, 0.95, 0.94, 1500)]),
    ("lift", [("3D_091", 188, 0, 1.0, 0.96, 900, "up")]),
    ("leap", [("3D_019", 51, 0, 1.1, 1.0, 320, "trim"), ("3D_4450", 3, 60, 0.7, 1.05, 360)]),
    ("kick1", [("3D_4370", 4, 0, 1.3, 1.0, 300, "trim"), ("3D_054", 38, 10, 1.1, 0.94, 400, "trim")]),
    ("freeze", [("3D_0630", 5, 0, 1.0, 1.1, 650, "trim")]),
    ("spin", [("3D_4450", 3, 0, 0.9, 0.94, 560, "up")]),
    ("kick2", [("3D_4450", 4, 0, 1.4, 0.96, 200, "trim"), ("3D_0460", 5, 0, 1.0, 0.94, 180, "trim"),
               ("3D_2590", 1, 90, 0.6, 0.74, 220, "up")]),
    ("release", [("3D_3540", 2, 0, 1.15, 0.94, 560, "trim"), ("3D_2590", 1, 0, 1.15, 0.94, 780, "trim"),
                 ("3D_2340", 1, 220, 0.85, 0.92, 640, "trim")]),
    ("rupture", [("3D_019", 51, 0, 1.2, 0.94, 460, "trim"), ("3D_0790", 1, 0, 1.05, 0.92, 760, "trim")]),
    ("groan", [("3D_2680", 5, 0, 0.95, 0.9, 900, "trim"), ("3D_0630", 5, 420, 0.6, 1.0, 500)]),
    ("surge", [("3D_0460", 5, 0, 1.25, 0.88, 220, "trim"), ("3D_2680", 5, 20, 0.95, 0.94, 320, "trim")]),
    ("finale", [("3D_2590", 1, 0, 0.9, 0.86, 600, "trim"), ("3D_4370", 4, 640, 1.5, 0.94, 380, "trim"),
                ("3D_3540", 1, 660, 1.2, 0.94, 520, "trim")]),
]
SOUND_INDEX = {name: i + 1 for i, (name, _) in enumerate(SOUND_MIXES)}


def sound_cues():
    cues = [(0.04, "curse"), (real_time(T_LIFT0), "lift"), (real_time(T_JUMP), "leap"), (real_time(T_K1), "kick1"),
            (real_time(T_FREEZE), "freeze"), (real_time(T_FREEZE + 0.12), "spin"), (real_time(T_K2), "kick2"),
            (real_time(T_RELEASE), "release"), (real_time(T_SURGE1), "surge"), (real_time(T_SURGE2), "surge"),
            (cut_time("04", 1) + 0.04, "groan"), (real_time(T_LUNGE), "surge"), (cut_time("05", 1) + 0.02, "finale")]
    cues += [(real_time(when), "rupture") for when, _, _ in GROUND_HITS if real_time(when) < T_END - 0.25]
    return sorted(cues)


_IMA_INDEX = (-1, -1, -1, -1, 2, 4, 6, 8, -1, -1, -1, -1, 2, 4, 6, 8)


def _extract_sample(archive, entries, bank_name, sample_id):
    off, size, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(size)
    _, _, swd_off, swd_size = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_size]
    nbwavi = struct.unpack_from("<H", swd, 0x46)[0]
    wavi, prgi, pcmd = swd.find(b"wavi"), swd.find(b"prgi"), swd.find(b"pcmd")
    wbody = swd[wavi + 16:wavi + 16 + struct.unpack_from("<I", swd, wavi + 12)[0]]
    wentry = None
    for p in struct.unpack_from(f"<{nbwavi}H", wbody, 0):
        if p and struct.unpack_from("<H", wbody, p + 2)[0] == sample_id:
            wentry = bytearray(wbody[p:p + 64])
            break
    if wentry is None:
        raise ValueError(f"sample {sample_id} not found in {bank_name}")
    _, pos, lbeg, llen = struct.unpack_from("<4I", wentry, 0x20)
    pcm = swd[pcmd + 16 + pos:pcmd + 16 + pos + (lbeg + llen) * 4]
    pbody = swd[prgi + 16:prgi + 16 + struct.unpack_from("<I", swd, prgi + 12)[0]]
    p0 = struct.unpack_from("<H", pbody, 0)[0]
    nspl = struct.unpack_from("<HH", pbody, p0)[1]
    splits = [bytearray(pbody[p0 + 0x30 + i * 48:p0 + 0x30 + (i + 1) * 48]) for i in range(nspl)]
    splits = [s for s in splits if s[4] > 0 and struct.unpack_from("<H", s, 18)[0] == sample_id]
    if not splits:
        s = bytearray(pbody[p0 + 0x30 + 48:p0 + 0x30 + 96])
        s[24] = 0x40
        splits = [s]
    return wentry, pcm, splits


def _mix_layers(archive, entries, layers, out_rate=22050):
    base_entry, _, base_splits = _extract_sample(archive, entries, layers[0][0], layers[0][1])
    decoded, length = [], 0
    for layer in layers:
        bank, sid, off_ms, gain = layer[:4]
        pitch = layer[4] if len(layer) > 4 else 1.0
        max_ms = layer[5] if len(layer) > 5 else None
        mode = layer[6] if len(layer) > 6 else None
        entry, raw, _ = _extract_sample(archive, entries, bank, sid)
        rate = struct.unpack_from("<I", entry, 0x20)[0]
        pcm = kit.dse_decode_adpcm(raw)
        if mode == "trim" and pcm:
            peak = max(abs(x) for x in pcm) or 1
            onset = next((i for i, x in enumerate(pcm) if abs(x) > 0.22 * peak), 0)
            pcm = pcm[max(0, onset - int(rate * 0.006)):]
        step = rate / out_rate * pitch
        if abs(step - 1.0) > 1e-3:
            n = max(1, int(len(pcm) / step))
            pcm = [pcm[min(len(pcm) - 1, int(i * step))] * (1 - (i * step) % 1) +
                   pcm[min(len(pcm) - 1, int(i * step) + 1)] * ((i * step) % 1) for i in range(n)]
        if max_ms is not None and len(pcm) > out_rate * max_ms // 1000:
            pcm = list(pcm[:out_rate * max_ms // 1000])
            fade = min(len(pcm), int(out_rate * 0.045))
            for i in range(fade):
                pcm[len(pcm) - fade + i] *= (fade - 1 - i) / max(1, fade)
        if mode == "up" and pcm:
            pcm = [x * (0.16 + 1.04 * (i / max(1, len(pcm) - 1)) ** 1.25) for i, x in enumerate(pcm)]
        off = int(out_rate * off_ms / 1000)
        if callable(mode):
            pcm = [x * mode((off + i) / out_rate) for i, x in enumerate(pcm)]
        length = max(length, off + len(pcm))
        decoded.append((off, gain, pcm))
    mixed = [0.0] * length
    for off, gain, pcm in decoded:
        for i, v in enumerate(pcm):
            mixed[off + i] += v * gain
    adpcm = kit.dse_encode_adpcm([int(round(32767.0 * math.tanh(v / 28000.0))) for v in mixed])
    entry = bytearray(base_entry)
    struct.pack_into("<I", entry, 0x20, out_rate)
    struct.pack_into("<I", entry, 0x28, 1)
    struct.pack_into("<I", entry, 0x2C, max(1, len(adpcm) // 4 - 1))
    return entry, adpcm, base_splits


def install_composite_cue_bank(bank, mixes, template_bank="3D_4420"):
    """A sound bank whose cue n plays mix n at its authored speed: each mix is one sample built from layered samples
    of the game's banks, keyed so the instrument plays it untransposed."""
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    t_off, t_size, _ = entries[zlib.crc32(f"{template_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())
    with pkb.open("r+b") as archive:
        archive.seek(t_off)
        template = archive.read(t_size)
        sed_start, _, swd_start, swd_size = struct.unpack_from("<4I", template)
        tpl_sed, tpl_swd = template[sed_start:swd_start], template[swd_start:swd_start + swd_size]
        prgi = tpl_swd.find(b"prgi")
        pbody = tpl_swd[prgi + 16:prgi + 16 + struct.unpack_from("<I", tpl_swd, prgi + 12)[0]]
        p0 = struct.unpack_from("<H", pbody, 0)[0]
        program = bytearray(pbody[p0:p0 + 0x30])
        splits_out = [bytearray(pbody[p0 + 0x30:p0 + 0x60])]
        waves_out, pcm_out, notes = [], bytearray(), []
        for index, (_, layers) in enumerate(mixes):
            midi_key = 60 + index * 2
            entry, pcm, splits = _mix_layers(archive, entries, layers)
            struct.pack_into("<H", entry, 2, index)
            struct.pack_into("<I", entry, 0x24, len(pcm_out))
            waves_out.append(entry)
            pcm_out += pcm + bytes(-len(pcm) % 4)
            if len(splits) == 1 and splits[0][25] in (0, 64):
                splits[0][25] = 0
                right = bytearray(splits[0])
                right[25] = 127
                splits.append(right)
            for s in splits:
                s = bytearray(s)
                s[1] = len(splits_out) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, index)
                struct.pack_into("<Bbbb", s, 20, 42, 0, midi_key, 53 - midi_key)
                splits_out.append(s)
            notes.append((midi_key, 127))
        wbody = bytearray((2 * len(waves_out) + 15) & ~15)
        for i, entry in enumerate(waves_out):
            struct.pack_into("<H", wbody, 2 * i, len(wbody))
            wbody += entry
        wavi = struct.pack("<4s3I", b"wavi", 0x04150000, 0x10, len(wbody)) + bytes(wbody)
        struct.pack_into("<H", program, 2, len(splits_out))
        prog = bytearray(16)
        struct.pack_into("<H", prog, 0, 16)
        prog += program + b"".join(splits_out)
        prgi_chunk = struct.pack("<4s3I", b"prgi", 0x04150000, 0x10, len(prog)) + bytes(prog)
        kgrp = tpl_swd.find(b"kgrp")
        kgrp_len = struct.unpack_from("<I", tpl_swd, kgrp + 12)[0]
        kgrp_chunk = tpl_swd[kgrp:kgrp + 16 + ((kgrp_len + 15) & ~15)]
        pcmd = struct.pack("<4s3I", b"pcmd", 0x04150000, 0x10, len(pcm_out)) + bytes(pcm_out) + bytes(-len(pcm_out) % 16)
        header = bytearray(tpl_swd[:0x50])
        struct.pack_into("<I", header, 8, 0x50 + len(wavi) + len(prgi_chunk) + len(kgrp_chunk) + len(pcmd) + 16)
        header[0x20:0x30] = (f"{bank}.SWD\0".encode() + b"\xaa" * 16)[:16]
        struct.pack_into("<I", header, 0x40, len(pcm_out))
        struct.pack_into("<H", header, 0x46, len(waves_out))
        struct.pack_into("<H", header, 0x48, 1)
        struct.pack_into("<H", header, 0x4C, len(wbody))
        waves = bytes(header) + wavi + prgi_chunk + kgrp_chunk + pcmd + tpl_swd[-16:]
        count = struct.unpack_from("<H", tpl_sed, 48)[0]
        track = struct.unpack_from("<H", tpl_sed, 64 + 2 * (count - 1))[0]
        cues = bytearray(tpl_sed[:64]) + bytearray((2 * (len(notes) + 1) + 15) & ~15)
        struct.pack_into("<H", cues, 48, len(notes) + 1)
        prefix = bytes.fromhex("01000000e37fa81e00ac00e07fa0")
        for index, (note, velocity) in enumerate(notes, 1):
            struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
            track_header = bytearray(tpl_sed[track:track + 64])
            payload = prefix + bytes([note // 12, velocity, 0x60 + note % 12, 250, 0x92, 250]) + b"\x98" * 4
            payload += b"\x98" * (-len(payload) % 4)
            struct.pack_into("<I", track_header, 60, len(payload))
            cues += track_header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues, 8, len(cues))
        cues = bytes(cues).replace(f"{template_bank}.".encode(), f"{bank}.".encode())
        data = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves)) + cues + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB, {len(waves_out)} cues")
        if len(waves) > 138000:
            raise ValueError(f"sound bank too large ({len(waves)} bytes)")
        if key in entries:
            e_off, e_size, _ = entries[key]
            archive.seek(e_off)
            if archive.read(e_size) == data:
                return
            if e_size == len(data):
                archive.seek(e_off)
                archive.write(data)
                return
        e_off = archive.seek(0, 2)
        archive.write(data)
        archive.write(bytes(-len(data) % 16))
    entries[key] = (e_off, len(data), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", key_, *entries[key_]) for key_ in sorted(entries)))


# ---------------------------------------------------------------- act script

def act_script():
    last = CUTS[-1][0]
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L4, op_400b()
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
    load_ball 0, 1
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
{effect_setup}    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 360, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L4
    nameplate_show 1
    setup_end &
    set &L3, sub(op_4005("{last}_cm"), 6)
    fade_in 1 &"""]
    flashes = [real_time(T_K1), real_time(T_K2)]
    release_rt = real_time(T_RELEASE)
    for i, (nn, start, end) in enumerate(CUTS):
        events = []
        body = []
        if i <= 2:
            body.append(f'            play_player_clip L1, 0, "{nn}_at_s0" &')
        body.append(f'            play_ball_clip 0, "{nn}_bl" &')
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        if i == 0:
            body.append("            op_3071 0.0, 0.0, 0.0, 0.0 &")
        body.append(f'            op_3048 "{nn}_cm" &')
        events.append((0, "0", body))
        if i == 0:
            events.append((10, "10", ["            move_sprite 0, 128, 162, 20"]))
        if nn == "03":
            events.append((8, "8", ["            move_sprite 0, -104, 162, 16"]))
        if i == len(CUTS) - 1:
            events.append((0, "0", ["            op_3077 3 &"]))
        for when in flashes:
            tick = round((when * KF - start) / SPEED)
            if start <= when * KF < end:
                events.append((tick, str(tick), ["            set_effect_mode 0, 4 &", '            play_effect_clip 0, "00", 1 &']))
                events.append((tick + 14, str(tick + 14), ["            set_effect_mode 0, 0 &"]))
        if start <= release_rt * KF < end:
            tick = round((release_rt * KF - start) / SPEED)
            events.append((tick, str(tick), ["            set_effect_mode 0, 4 &", '            play_effect_clip 0, "00", 1 &']))
        for when, sound in sound_cues():
            if start <= when * KF < end:
                tick = round((when * KF - start) / SPEED)
                events.append((tick, str(tick), [f"            play_se 2, {SOUND_INDEX[sound]} &"]))
        if i == len(CUTS) - 1:
            events.append((9999, "L3", ["            fade_out 1"]))
        events.sort(key=lambda e: e[0])
        blocks = "".join(f"        at_frame {expr} {{\n" + "\n".join(body_lines) + "\n        }\n"
                         for _, expr, body_lines in events)
        lines.append("    timeline 0 {\n" + blocks + "    }")
        if i == 2:
            lines.append("    free_player L1, 0")
    frees = "    free_ball 0\n    free_effect 0\n" + "".join(f"    free_effect {n}\n" for n in EFFECTS)
    lines.append(frees + "    free_sprite 0\n    nameplate_destroy\n    op_304c\n}\n")
    return "\n".join(lines)


def save_scripts():
    store = Store()
    if ACT in store.codes():
        store.save(ACT, act_script())
    else:
        store.create(ACT, act_script())


# ---------------------------------------------------------------- name banner, list plate, command entry

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
# (glyphs, source hissatsu, ink columns of the banner, of the plate)
LETTERS = [("デス", 458, (6, 49), (7, 29)), ("ブ", 210, (30, 52), (17, 28)), ("ルー", 211, (108, 145), (53, 72)),
           ("ム", 210, (131, 152), (65, 75))]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols) for _, src, _, cols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c210.png", banner_glyphs, [3, 3, 3])
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c210.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    mark = kit.cut_glyph(PLATES / "mbd_c00000233.png", {4}, 0, 112)
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000233.png", plate_glyphs, [1, 1, 1], mark=mark)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = text.replace(previous, previous + entry) if previous in text else \
            text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry)
        meson.write_text(text)


def add_hissatsu():
    game = GameData()
    commands = game.load_commands()
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    entry = dict(commands[233])
    entry.update({"id": SLOT, "name": NAME, "description": DESCRIPTION, "category": 7, "element": 2, "tpCost": 61,
                  "power": 113, "conditionIdx": 0, "partnerCount": 0, "partner1Param": 0, "partner1Value": 0,
                  "partner2Param": 0, "partner2Value": 0, "flags": 1, "growthType": 102, "actCode": ACT, "actCodeAlt": 0})
    commands[SLOT] = entry
    return game.save_commands(commands)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    parser.add_argument("--player", default=None, help="unitNo or name of the player who learns it")
    parser.add_argument("--slot", type=int, default=0, help="learn slot 0..3 on that player")
    args = parser.parse_args()
    print(f"  shot: {D_END:.0f} u in {T_END - T_RELEASE:.2f} s; ground hits at "
          f"{', '.join(f'{when:.2f}s' for when, _, _ in GROUND_HITS)}")
    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    install_composite_cue_bank(SOUND_BANK, SOUND_MIXES)
    save_scripts()
    build_name_images()
    written = add_hissatsu()
    if args.player is not None:
        res = teach.teach_move(args.player, SLOT, slot_idx=args.slot, level=1, min_tp=120)
        print(f"{NAME}: hissatsu {SLOT}, act {ACT}; taught to {res['nickname']} ({res['unitNo']}) slot {res['slot']}; "
              f"data written: {', '.join(written)}")
    else:
        print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
