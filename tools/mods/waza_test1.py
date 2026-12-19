#!/usr/bin/env python3
"""Mod recipe for the shoot hissatsu 技テスト１: an original kick-up, leap and overhead strike with a blue star-shedding
meteor, a dragon and a penguin flock. Usage: waza_test1.py [--give UNITNO] [--dry-run]; then `make mod`."""

import argparse
import json
import math
import shutil
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EDITOR = ROOT / "tools" / "editor"
sys.path.insert(0, str(EDITOR))

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import api, author, nsbmd  # noqa: E402

DATA = ROOT / "files" / "data_iz"
ACT = 109990
NAME = "技テスト１"
DESCRIPTION = "けりあげたボールを青い[流星/りゅうせい]に\n変え、ドラゴンとペンギンをしたがえてシュート！"
FRAMES = 136
SPEED = 0.25
CUTS = [
    ("00", 0, 16), ("01", 16, 39), ("02", 39, 60), ("03", 60, 69),
    ("04", 69, 76), ("05", 76, 93), ("06", 93, 106), ("07", 106, FRAMES),
]
KICK, LAUNCH, IGNITE, STRIKE, RELEASE, LAND = 11, 23, 40, 65, 68, 112
FLIGHT_END = CUTS[6][2]
GOAL_FRAME = FLIGHT_END + 7

GOAL_Z = 522.0
GOAL_HEIGHT = 15.0
SKY = 980.0
APEX = [2.2, SKY + 21.0, 3.7]

# Effect pacs of this act: eff<act*100+n>, and the meshes they borrow.
METEOR, DRAGON, PENGUINS = 1, 10, 11
MESH_SOURCES = {METEOR: "eff10050001", DRAGON: "eff10005010", PENGUINS: "eff10062010"}


# ---------------------------------------------------------------- choreography

def ease_out(u, p=3):
    return 1 - (1 - max(0.0, min(1.0, u))) ** p


def ease_in(u, p=2):
    return max(0.0, min(1.0, u)) ** p


def ball_path(f):
    rest = [-2.3, 3.2, 8.8]
    if f <= KICK:
        return rest
    if f <= IGNITE:
        u = (f - KICK) / (IGNITE - KICK)
        rise = u * (0.65 + u * (1.70 - 1.35 * u))
        return lerp3(rest, [APEX[0], APEX[1] + 9, 1.0], rise)
    if f < STRIKE:
        u = (f - IGNITE) / (STRIKE - IGNITE)
        fall = author.smooth(max(0.0, (f - (STRIKE - 3)) / 3))
        return [APEX[0], APEX[1] + 9 - 4 * u ** 2 - 5 * fall, 1 + (APEX[2] - 1) * author.smooth(u)]
    if f <= RELEASE:
        return list(APEX)
    # Keep flying through the cut. The goal line lies beyond the last visible sample.
    u = min(1.0, (f - RELEASE) / (GOAL_FRAME - RELEASE))
    drive = 0.13 * ease_out(u, 12) + 0.87 * u ** 1.95
    z = APEX[2] + (GOAL_Z - APEX[2]) * drive
    approach = GOAL_HEIGHT + 0.14 * (GOAL_Z - z)
    drop = (1 - u) ** 4 * (1 + 3.5 * u)
    return [APEX[0] * (1 - drive), approach + (APEX[1] - approach) * drop, z]


def travel(f):
    """Unit direction of the ball's flight at keyed frame f."""
    a, b = ball_path(f), ball_path(f + 0.5)
    d = [b[k] - a[k] for k in range(3)]
    n = math.sqrt(sum(x * x for x in d)) or 1.0
    return [x / n for x in d]


def facing(d):
    """Rotation turning +Z to direction d (pitch then yaw, the viewer's Euler order)."""
    pitch = math.degrees(math.asin(max(-1.0, min(1.0, -d[1]))))
    yaw = math.degrees(math.atan2(d[0], d[2]))
    return author.euler([pitch, yaw, 0])


def apply3(v, m):
    return [v[0] * m[j] + v[1] * m[3 + j] + v[2] * m[6 + j] for j in range(3)]


def squash(f):
    profile = (
        (KICK - 1, 0.06), (KICK, 0.32), (KICK + 1, -0.34), (KICK + 3, 0.0),
        (STRIKE - 1, 0.0), (STRIKE, 0.52), (STRIKE + 1, 0.52),
        (STRIKE + 2, 0.46), (RELEASE, 0.30), (RELEASE + 1, -0.30),
        (RELEASE + 2, -0.10), (RELEASE + 4, 0.0),
    )
    for (a, start), (b, end) in zip(profile, profile[1:]):
        if a <= f <= b:
            k = start + (end - start) * (f - a) / (b - a)
            return [1.0 + k * 0.52, 1.0 - k, 1.0 + k * 0.52]
    return [1.0, 1.0, 1.0]


def ball_track():
    spin = []
    angle = 0.0
    for f in range(FRAMES):
        if f <= STRIKE:
            angle = -1440.0 * ease_out((f - KICK) / (STRIKE - KICK), 2.4)
        elif RELEASE < f <= FLIGHT_END:
            angle -= 31.0 if f == RELEASE + 1 else 48.0 + 28.0 * (f - RELEASE) / (FLIGHT_END - RELEASE)
        spin.append(author.euler([angle % 360.0, 0, 0]))
    return [ball_path(f) for f in range(FRAMES)], spin


STANCE = {
    "waist": [6, 0, 0], "chest": [9, -9, 1], "head": [12, 7, -3],
    "arm1L": [0, -9, -58], "arm2L": [0, -22, -20], "arm3L": [0, 0, 0],
    "arm1R": [0, -11, 68], "arm2R": [0, 16, 12], "arm3R": [0, 0, 0],
    "leg1L": [-25, 0, 6], "leg2L": [33, 0, 0], "leg3L": [-15, 0, 0],
    "leg1R": [-18, 0, -6], "leg2R": [36, 0, 0], "leg3R": [-22, 0, 0],
    "mant1": [0, 0, 0], "mant2": [0, 0, 0],
}


POSE_KEYS = [
    (0, -1.0, {}),
    (4, -1.45, {"waist": [10, 0, 0], "chest": [11, -17, 4], "head": [9, 10, -3],
                "arm1L": [0, -21, -48], "arm1R": [0, -23, 56]}),
    (8, -2.55, {"waist": [11, 0, 0], "chest": [13, -29, 8], "head": [14, 21, -6],
                "leg1R": [28, 0, -9], "leg2R": [94, 0, 0], "leg3R": [18, 0, 0],
                "arm1L": [0, -49, -30], "arm2L": [0, -22, -11], "arm3L": [0, 9, -12],
                "arm1R": [0, -42, 39], "arm2R": [0, 25, 21], "arm3R": [0, 10, 16]}),
    (10, -2.86, {"waist": [7, 0, 0], "chest": [9, -16, 5], "head": [16, 6, -3],
                 "leg1R": [-32, 0, -9], "leg2R": [87, 0, 0], "leg3R": [-42, 0, 0]}),
    (KICK, -1.95, {"waist": [-4, 0, 0], "chest": [4, 3, 5], "head": [17, -6, 0],
                   "leg1R": [-47, 0, -11], "leg2R": [30, 0, 0], "leg3R": [-5, 0, 0],
                   "arm1L": [0, -12, -21], "arm1R": [0, 17, 41]}),
    (12, -0.91, {"waist": [-12, 0, 0], "chest": [2, 14, 5], "head": [2, -12, 0],
                 "leg1R": [-87, 0, -12], "leg2R": [31, 0, 0], "leg3R": [8, 0, 0],
                 "arm1L": [0, 18, -16], "arm1R": [0, 32, 39]}),
    (13, -0.83, {"waist": [-16, 0, 0], "chest": [1, 21, 4], "head": [-14, -17, 1],
                 "leg1R": [-106, 0, -9], "leg2R": [9, 0, 0], "leg3R": [7, 0, 0],
                 "arm1L": [0, 34, -18], "arm2L": [0, -16, -17],
                 "arm1R": [0, 38, 45], "arm2R": [0, 35, 13]}),
    (15, -1.0, {"waist": [-14, 0, 0], "chest": [0, 17, 4], "head": [-41, -14, -2],
                 "leg1R": [-99, 0, -8], "leg2R": [19, 0, 0], "leg3R": [17, 0, 0]}),
    (18, -1.35, {"waist": [-3, 0, 0], "chest": [-6, 8, 1], "head": [-55, -4, -1],
                 "leg1R": [-39, 0, -6], "leg2R": [70, 0, 0], "leg3R": [-13, 0, 0],
                 "arm1L": [0, -8, -43], "arm1R": [0, 21, 54]}),
    (21, -4.65, {"waist": [22, 0, 0], "chest": [11, -16, 3], "head": [-63, 13, 1],
                 "leg1R": [-73, 0, -8], "leg2R": [102, 0, 0], "leg3R": [-48, 0, 0],
                 "arm1L": [0, 26, -54], "arm1R": [0, -20, 61],
                 "arm2L": [0, -21, -24], "arm2R": [0, 23, 20]}),
    (22, -2.95, {"waist": [14, 0, 0], "chest": [5, -14, 2],
                 "arm1L": [0, 39, -58], "arm1R": [0, -36, 61]}),
    (LAUNCH, -0.8, {"waist": [4, 0, 0], "chest": [-5, -10, 0], "head": [-57, 8, 0],
                    "leg1L": [1, 0, 4], "leg2L": [6, 0, 0], "leg3L": [15, 0, 0],
                    "leg1R": [-42, 0, -8], "leg2R": [78, 0, 0], "leg3R": [-4, 0, 0],
                    "arm1L": [0, 18, -70], "arm1R": [0, -30, 62],
                    "arm2L": [0, -28, -13], "arm2R": [0, 15, 14]}),
    (26, 0.1, {"waist": [-6, 0, 0], "chest": [6, -15, 5], "head": [-60, 12, -5],
                "leg1L": [19, 0, 4], "leg2L": [12, 0, 0], "leg3L": [29, 0, 0],
                "leg1R": [-87, 0, -9], "leg2R": [117, 0, 0], "leg3R": [13, 0, 0],
                "arm1L": [0, 8, -71], "arm2L": [0, -41, -12], "arm3L": [0, -9, 2],
                "arm1R": [0, -35, 64], "arm2R": [0, 14, 15], "arm3R": [0, 9, 8],
                "mant1": [0, 0, -26], "mant2": [0, 0, 9]}),
    (32, 0.0, {"waist": [-10, 0, 0], "chest": [-6, -19, 4], "head": [-49, -7, -2],
                "leg1L": [16, 0, 3], "leg2L": [16, 0, 0], "leg3L": [31, 0, 0],
                "leg1R": [-45, 0, -7], "leg2R": [68, 0, 0], "leg3R": [21, 0, 0],
                "arm1L": [0, 12, -76], "arm2L": [0, -21, -8],
                "arm1R": [0, -24, 73], "arm2R": [0, 11, 8],
                "mant1": [0, 0, -13], "mant2": [0, 0, -11]}),
    (39, 0.0, {"waist": [-13, 0, 0], "chest": [-8, 6, -1], "head": [-43, -5, 1],
                "leg1L": [-24, 0, 6], "leg2L": [35, 0, 0], "leg3L": [10, 0, 0],
                "leg1R": [8, 0, -6], "leg2R": [58, 0, 0], "leg3R": [11, 0, 0],
                "arm1L": [0, 21, -60], "arm1R": [0, -16, 64]}),
    (44, 0.0, {"waist": [-27, 0, 0], "chest": [-9, 17, -5], "head": [-23, -15, 4],
                "leg1L": [-65, 0, 12], "leg2L": [72, 0, 0], "leg3L": [2, 0, 0],
                "leg1R": [26, 0, -8], "leg2R": [69, 0, 0], "leg3R": [15, 0, 0],
                "arm1L": [0, 9, -48], "arm1R": [0, -12, 45],
                "mant1": [0, 0, 6], "mant2": [0, 0, -8]}),
    (51, 0.0, {"waist": [-62, 0, 0], "chest": [-10, 22, -5], "head": [19, -21, 4],
                "leg1L": [-92, 0, 9], "leg2L": [44, 0, 0], "leg3L": [-20, 0, 0],
                "leg1R": [34, 0, -9], "leg2R": [83, 0, 0], "leg3R": [13, 0, 0],
                "arm1L": [0, -19, -26], "arm2L": [0, -20, -16],
                "arm1R": [0, -10, 31], "arm2R": [0, 24, 16]}),
    (58, 0.0, {"waist": [-88, 0, 0], "chest": [-3, 11, -7], "head": [43, -14, 6],
                "leg1L": [-119, 0, 8], "leg2L": [9, 0, 0], "leg3L": [-17, 0, 0],
                "leg1R": [46, 0, -7], "leg2R": [109, 0, 0], "leg3R": [23, 0, 0],
                "arm1L": [0, -37, -56], "arm1R": [0, -33, 39],
                "arm3L": [0, -12, 11], "arm3R": [0, 8, -13]}),
    (61, 0.0, {"waist": [-96, 0, 0], "chest": [3, -4, -5], "head": [46, 5, 5],
                "leg1L": [-121, 0, 10], "leg2L": [6, 0, 0],
                "leg1R": [40, 0, -7], "leg2R": [117, 0, 0]}),
    (63, 0.0, {"waist": [-102, 0, 0], "chest": [8, -14, 2], "head": [46, 11, -1],
                "leg1L": [-57, 0, 9], "leg2L": [35, 0, 0], "leg3L": [-3, 0, 0],
                "leg1R": [30, 0, -8], "leg2R": [116, 0, 0], "leg3R": [19, 0, 0],
                "arm1L": [0, -25, -66], "arm1R": [0, 2, 56]}),
    (64, 0.0, {"waist": [-107, 0, 0], "leg1L": [7, 0, 9], "leg2L": [55, 0, 0],
                "leg1R": [-21, 0, -7], "leg2R": [87, 0, 0], "leg3R": [-4, 0, 0]}),
    (STRIKE, 0.0, {"waist": [-112, 0, 0], "chest": [17, 9, 3], "head": [46, -9, -3],
                   "leg1L": [32, 0, 9], "leg2L": [50, 0, 0], "leg3L": [-10, 0, 0],
                   "leg1R": [-58, 0, -6], "leg2R": [0, 0, 0], "leg3R": [-18, 0, 0],
                   "arm1L": [0, -45, -44], "arm1R": [0, 36, 21],
                   "arm2L": [0, -11, -17], "arm2R": [0, 15, 17],
                   "mant1": [0, 0, -17], "mant2": [0, 0, 11]}),
    (RELEASE, 0.0, {}),
    (69, 0.0, {"waist": [-132, 0, 0], "chest": [23, 15, 6], "head": [43, -12, -5],
                "leg1L": [30, 0, 9], "leg2L": [79, 0, 0],
                "leg1R": [-91, 0, -6], "leg2R": [3, 0, 0], "leg3R": [-32, 0, 0],
                "arm1L": [0, -23, -28], "arm1R": [0, 41, 4]}),
    (70, 0.0, {"waist": [-145, 0, 0], "chest": [25, 16, 8], "head": [43, -15, -7],
                "leg1L": [25, 0, 9], "leg2L": [84, 0, 0],
                "leg1R": [-101, 0, -6], "leg2R": [12, 0, 0], "leg3R": [-28, 0, 0],
                "arm1L": [0, -11, -25], "arm1R": [0, 42, -6]}),
    (74, 0.0, {"waist": [-177, 0, 0], "chest": [20, 9, 1], "head": [31, -9, 0],
                "leg1L": [-17, 0, 7], "leg2L": [115, 0, 0], "leg3L": [-23, 0, 0],
                "leg1R": [-86, 0, -6], "leg2R": [50, 0, 0], "leg3R": [-32, 0, 0],
                "arm1L": [0, 19, -24], "arm1R": [0, 12, 18],
                "mant1": [0, 0, 18], "mant2": [0, 0, -14]}),
    (82, 0.0, {"waist": [-276, 0, 0], "chest": [24, 0, 0], "head": [23, 0, 0],
                "leg1L": [-96, 0, 7], "leg2L": [127, 0, 0], "leg3L": [-39, 0, 0],
                "leg1R": [-88, 0, -7], "leg2R": [121, 0, 0], "leg3R": [-42, 0, 0],
                "arm1L": [0, -32, -41], "arm1R": [0, 28, 36]}),
    (96, 0.0, {"waist": [-348, 0, 0], "chest": [6, 0, 0], "head": [7, 0, 0],
                "leg1L": [-27, 0, 8], "leg2L": [66, 0, 0], "leg3L": [-21, 0, 0],
                "leg1R": [-38, 0, -8], "leg2R": [45, 0, 0], "leg3R": [-14, 0, 0],
                "arm1L": [0, 23, -14], "arm1R": [0, -13, 19]}),
    (106, -0.2, {"waist": [-358, 0, 0], "chest": [4, -13, 3], "head": [14, 11, -2],
                 "leg1L": [14, 0, 7], "leg2L": [48, 0, 0], "leg3L": [19, 0, 0],
                 "leg1R": [-21, 0, -7], "leg2R": [12, 0, 0], "leg3R": [12, 0, 0],
                 "arm1L": [0, 12, -3], "arm2L": [0, -12, -14],
                 "arm1R": [0, -13, 9], "arm2R": [0, 15, 19],
                 "mant1": [0, 0, -27], "mant2": [0, 0, -11]}),
    (LAND, -1.05, {"waist": [-354, 0, 0], "chest": [10, -7, 2], "head": [10, 6, -2],
                   "leg1L": [-9, 0, 7], "leg2L": [38, 0, 0], "leg3L": [-28, 0, 0],
                   "leg1R": [-26, 0, -9], "leg2R": [32, 0, 0], "leg3R": [-10, 0, 0],
                   "arm1L": [0, 22, -22], "arm1R": [0, -17, 29]}),
    (114, -5.1, {"waist": [-330, 0, 0], "chest": [20, -17, 7], "head": [-12, 13, -5],
                 "arm1L": [0, 38, -31], "arm2L": [0, -11, -9],
                 "arm1R": [0, 29, 70], "arm2R": [0, 16, 22],
                 "mant1": [0, 0, 26], "mant2": [0, 0, -12]}),
    (117, -4.8, {"waist": [-332, 0, 0], "chest": [14, -15, 6], "head": [-33, 13, -4],
                 "arm1R": [0, 34, 66], "arm2R": [0, 24, 25]}),
    (122, -1.4, {"waist": [-357, 0, 0], "chest": [-5, 19, -3], "head": [1, -21, 1],
                 "arm1L": [0, 18, -48], "arm2L": [0, -12, -19],
                 "arm1R": [0, 46, 26], "arm2R": [0, 39, -34],
                 "mant1": [0, 0, -6], "mant2": [0, 0, 9]}),
    (125, -0.88, {"waist": [-363, 0, 0], "chest": [-5, 12, -2], "head": [3, -15, 0],
                  "arm1L": [0, 21, -60], "arm2L": [0, -11, -15],
                  "arm1R": [0, 18, -47], "arm2R": [0, 9, -39], "arm3R": [0, 0, 12]}),
    (129, -1.03, {"waist": [-360, 0, 0], "chest": [-4, 13, -1], "head": [3, -14, 0],
                  "arm1R": [0, 19, -34], "arm2R": [0, 9, -44], "arm3R": [0, 0, 7],
                  "mant1": [0, 0, 1], "mant2": [0, 0, 0]}),
]


def root_height(f):
    if f <= LAUNCH:
        return 0.0
    if f < IGNITE:
        return (SKY - 12) * ease_out((f - LAUNCH) / (IGNITE - LAUNCH), 2.6)
    if f < STRIKE:
        return SKY - 12 * ((STRIKE - f) / (STRIKE - IGNITE)) ** 2
    if f <= RELEASE:
        return SKY
    if f < CUTS[-1][1]:
        u = (f - RELEASE) / (CUTS[-1][1] - RELEASE)
        return 45 + (SKY - 45) * (1 - u * u) ** 1.5
    return 45 * (1 - ease_in((f - CUTS[-1][1]) / (LAND - CUTS[-1][1]), 1.2))


def root_turn(f):
    turn = author.smooth(max(0.0, min(1.0, (f - 26) / 15)))
    recover = author.smooth(max(0.0, min(1.0, (f - 77) / 25)))
    return author.euler([0, -180 * (turn + recover), 0])


def root_depth(f):
    approach = ease_out((f - LAUNCH) / (IGNITE - LAUNCH), 2)
    recover = author.smooth(max(0.0, min(1.0, (f - 78) / 28)))
    return 7.4 * (approach - recover)


def inverse_rotation(m):
    return [m[j * 3 + i] for i in range(3) for j in range(3)]


def place_foot(joints, side, f, target, weight):
    waist = joints["waist"]
    thigh, shin, foot = (joints[part + side] for part in ("leg1", "leg2", "leg3"))
    hip = apply3(thigh["t"][f], waist["r"][f])
    x, y, z = [v - p - h for v, p, h in zip(target, waist["t"][f], hip)]
    upper, lower = -shin["t"][f][1], -foot["t"][f][1]
    reach = math.hypot(x, y, z)
    cosine = (reach ** 2 - upper ** 2 - lower ** 2) / (2 * upper * lower)
    bend = math.acos(max(-1.0, min(1.0, cosine)))
    pitch = -math.atan2(z, math.hypot(x, y)) - math.atan2(lower * math.sin(bend), upper + lower * math.cos(bend))
    turn = math.atan2(x, -y)
    upper_rotation = author.euler([math.degrees(pitch), 0, math.degrees(turn)])
    knee = author.euler([math.degrees(bend), 0, 0])
    hip_rotation = author.mul3(upper_rotation, inverse_rotation(waist["r"][f]))
    ankle = inverse_rotation(author.mul3(knee, upper_rotation))
    for joint, rotation in ((thigh, hip_rotation), (shin, knee), (foot, ankle)):
        if weight < 1:
            rotation = blend_rotation(joint["r"][f], rotation, weight)
        joint["r"][f] = rotation


def unit(v):
    length = math.hypot(*v)
    return [x / length for x in v]


def cross(v, w):
    return [v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0]]


def blend_rotation(a, b, u):
    x = unit(lerp3(a[:3], b[:3], u))
    z = unit(cross(x, lerp3(a[3:6], b[3:6], u)))
    return x + cross(z, x) + z


def pose_rotations(keys):
    # Carry angular velocity through a pose, stopping on holds and reversals.
    values = author.track(keys, FRAMES)
    for i in range(1, len(keys) - 1):
        start, before = keys[i - 1]
        frame, angles = keys[i]
        end, after = keys[i + 1]
        for axis, angle in enumerate(angles):
            incoming = (angle - before[axis]) / (frame - start)
            outgoing = (after[axis] - angle) / (end - frame)
            if incoming * outgoing <= 0:
                continue
            slope = 2 * incoming * outgoing / (incoming + outgoing)
            for f in range(start + 1, end):
                span = frame - start if f < frame else end - frame
                weight = (1 - abs(f - frame) / span) ** 2
                values[f][axis] += slope * (f - frame) * weight
    return [author.euler(angles) for angles in values]


def player_nsbca(body_nodes):
    current = dict(STANCE)
    poses, heights = [], []
    for frame, height, change in POSE_KEYS:
        current = dict(current, **change)
        poses.append((frame, current))
        heights.append((frame, height))
    waist_heights = author.track(heights, FRAMES)
    shift = author.track([(0, [0, 0]), (8, [0.85, 0.1]), (KICK, [0.67, 1.15]),
                          (15, [0.95, 0.74]), (21, [0.18, -1.0]), (LAUNCH, [0.45, 0.1]),
                          (28, [0, 0]), (106, [0, 0]), (LAND, [-0.46, 0.0]),
                          (114, [-0.63, -0.82]), (122, [-0.12, 0.35]), (129, [0, 0])], FRAMES)
    joints = {}
    for node in body_nodes:
        name = node["name"]
        t, r = [node["t"]] * FRAMES, [node["r"]] * FRAMES
        x, y, z = node["t"]
        if name == "root":
            t = [[x, y + root_height(f), z + root_depth(f)] for f in range(FRAMES)]
            r = [author.mul3(root_turn(f), node["r"]) for f in range(FRAMES)]
        if name == "waist":
            scale = (y - 3.6) / (12.48 - 3.6)
            t = [[x + dx, y - 0.8 + (h + 0.8) * scale, z + dz] for h, (dx, dz) in zip(waist_heights, shift)]
        if name in STANCE:
            keys = [(f, pose[name]) for f, pose in poses]
            r = [author.mul3(m, node["r"]) for m in pose_rotations(keys)]
        joints[name] = {"t": t, "r": r}

    waist = joints["waist"]
    foot = [0.0, 0.0, 0.0]
    for name in ("leg3R", "leg2R", "leg1R", "waist", "root"):
        joint = joints[name]
        local = apply3(foot, joint["r"][STRIKE])
        foot = [a + b for a, b in zip(local, joint["t"][STRIKE])]
    correction = [b - a for a, b in zip(foot, APEX)]
    lift = author.track([(44, 0.0), (STRIKE, 1.0), (RELEASE, 1.0), (82, 0.0)], FRAMES)
    for f in range(45, 82):
        local = apply3(correction, inverse_rotation(joints["root"]["r"][f]))
        waist["t"][f] = [v + lift[f] * delta for v, delta in zip(waist["t"][f], local)]

    left = author.track([(LAUNCH, 1.0), (26, 0.0), (LAND - 2, 0.0), (LAND + 1, 1.0)], FRAMES)
    right = author.track([(4, 1.0), (8, 0.0), (17, 0.0), (20, 1.0), (22, 1.0),
                          (25, 0.0), (LAND - 4, 0.0), (LAND, 1.0)], FRAMES)
    width = joints["leg1L"]["t"][0][0] + 0.73
    for f in range(FRAMES):
        landing = f > RELEASE
        if left[f]:
            place_foot(joints, "L", f, [width, 1.45, -1.40 if landing else 0.55], left[f])
        if right[f]:
            place_foot(joints, "R", f, [-width, 1.45, 1.55 if landing else -0.9], right[f])
    place_foot(joints, "R", KICK, ball_path(KICK), 1.0)
    return author.build_nsbca("pcm", FRAMES, [joints[node["name"]] for node in body_nodes])


def orbit(u, a0, a1, radius, height, centre):
    a = math.radians(a0 + (a1 - a0) * author.smooth(u))
    return [centre[0] + radius * math.sin(a), height, centre[2] + radius * math.cos(a)]


def lerp3(a, b, u):
    return [a[k] + (b[k] - a[k]) * u for k in range(3)]


def shake(f, beat, amplitude):
    if f < beat or f > beat + 4:
        return [0.0, 0.0, 0.0]
    k = amplitude * math.exp(-(f - beat) / 1.3)
    return [k * math.sin(f * 7.3), k * math.cos(f * 5.1), k * math.sin(f * 3.7) * 0.5]


def frame_subject(eye, subject, right, up):
    """Offset the subject in the view plane, in fractions of camera distance."""
    dx, dy, dz = [v - e for v, e in zip(subject, eye)]
    horizontal = math.hypot(dx, dz)
    distance = math.hypot(horizontal, dy)
    side = right * distance / horizontal
    target = [subject[0] + dz * side + dx * dy * up / horizontal,
              subject[1] - horizontal * up,
              subject[2] - dx * side + dz * dy * up / horizontal]
    return eye, target


def camera_at(f):
    b = ball_path(f)
    h, depth = root_height(f), root_depth(f)
    if f < CUTS[0][2]:
        load = ease_out(f / KICK, 2)
        rise = ease_out((f - KICK) / 3, 2)
        j = shake(f, KICK, 0.85)
        eye = [-49 + 3 * load - 22 * rise, 7 - 4 * rise + j[1], 32 - 7 * load + 7 * rise + j[2]]
        return eye, [-1, 11.8 - 0.35 * load + 5.2 * rise, 2.0]
    if f < CUTS[1][2]:
        rise = ease_out((f - LAUNCH) / 10, 2)
        sweep = ease_out((f - LAUNCH) / (IGNITE - LAUNCH), 1.4)
        load = 2.3 * math.exp(-((f - 22) / 1.6) ** 2)
        lead = 5 * ease_in((f - 33) / 5, 2)
        drag = 6.4 * ease_out(f - LAUNCH, 2) * (1 - ease_out((f - LAUNCH - 1) / 9, 2))
        pull = ease_out((f - LAUNCH) / 2, 2)
        radius = 59 + 12 * pull - 7 * rise + 2 * lead
        eye = orbit(sweep, -58, -88, radius, h + 4 - 17 * rise, [0, 0, depth])
        return eye, [0, h + 12 + load - drag + 1.5 * sweep + lead, depth + 0.8]
    if f < CUTS[2][2]:
        u = (f - CUTS[2][1]) / (CUTS[2][2] - CUTS[2][1])
        gap = max(0.0, b[1] - h - 25)
        radius = 65 + 2.07 * gap
        eye = orbit(u, -134, -82, radius, h + 16 + 0.41 * gap + 10 * u, [0, 0, 6])
        return eye, [0, h + 16.2 + 0.50 * gap, 6]
    if f < CUTS[3][2]:
        push = ease_in((f - STRIKE + 2) / 2, 2)
        recoil = ease_out((f - STRIKE) / 3, 2)
        j = shake(f, STRIKE, 1.45)
        eye = [-64 + 24 * push - 4 * recoil + j[0], SKY + 20 - 4 * push + j[1],
               4 - 12 * push + j[2]]
        return eye, [1, SKY + 17.8 - 2.6 * push, 7]
    if f < CUTS[4][2]:
        u = (f - CUTS[4][1]) / (CUTS[4][2] - CUTS[4][1])
        player = [0, h + 12, depth]
        span = math.dist(player, b)
        target = lerp3(player, b, 0.44 + 0.15 * math.exp(-u * 11) + 0.08 * u)
        eye = orbit(u, -84, -113, 46 + 1.74 * span, target[1] + 8 - 0.12 * span, target)
        return eye, target
    if f < CUTS[5][2]:
        u = (f - CUTS[5][1]) / (CUTS[5][2] - CUTS[5][1] - 1)
        m = facing(travel(f))
        turn = u ** 5
        offset = apply3([-167 + 103 * u - 118 * turn, 114 - 57 * u, 195 - 64 * u - 114 * turn], m)
        eye = [p + v for p, v in zip(b, offset)]
        sweep = 0.55 * ease_out(u, 4) + 0.25 * u + 0.20 * u ** 4
        return frame_subject(eye, b, -0.02 + 0.06 * sweep, 0.013 - 0.058 * sweep)
    if f < CUTS[6][2]:
        u = (f - CUTS[6][1]) / (FLIGHT_END - CUTS[6][1])
        settle = ease_out(u, 1.6)
        eye = [-98 - 23 * settle, 98 - 60 * settle, GOAL_Z - 554 + 246 * settle]
        return frame_subject(eye, b, -0.122 + 0.090 * u, 0.078 - 0.122 * u)
    u = author.smooth(min(1.0, (f - CUTS[-1][1]) / 21))
    settle = 3 * math.exp(-((f - 115) / 3.3) ** 2)
    j = shake(f, LAND, 1.15)
    fall = ease_in((f - CUTS[-1][1]) / (LAND - CUTS[-1][1]), 3)
    catch = ease_out((f - LAND) / 4, 2)
    lag = -5 + 10 * fall - 5 * catch
    eye = orbit(u, 53, 14, 69 - 10 * catch - 5 * u, 6 + h * 0.75 + 2 * u, [0, 0, 0])
    return [a + b for a, b in zip(eye, j)], [0, h + 11.6 + lag - settle + 0.2 * u, 0]


def camera_nsbca(rig_nodes):
    roll = author.track([(0, -1.5), (KICK, -2), (16, 0), (LAUNCH, 0), (39, -4),
                         (53, 3), (60, 5), (STRIKE, 1.0), (69, -5), (75, 1),
                         (92, 4), (93, 0), (LAND, -1.5), (125, 0)], FRAMES)

    shots = []
    for _, start, end in CUTS:
        shots.extend((*camera_at(f), math.radians(roll[f])) for f in range(start, end))
        shots.append(shots[-1])  # Hold the outgoing shot through its last fractional frame.
    frames = len(shots)
    joints = []
    for node in rig_nodes:
        if node["name"] == "eye":
            t = [eye for eye, _, _ in shots]
        elif node["name"] == "lookat":
            t = [target for _, target, _ in shots]
        elif node["name"] == "roll":
            t = [[math.sin(a), math.cos(a), 0] for _, _, a in shots]
        else:
            t = [node["t"]] * frames
        joints.append({"t": t, "r": [node["r"]] * frames})
    return author.build_nsbca("cmr", frames, joints)


HIDDEN = [0.0, 0.0, 0.0]
WHITE_TEXTURES = {"eff100500_03", "eff100500_06", "eff100500_10"}
GLOW = 12 | 20 << 5 | 31 << 10  # light blue emission (BGR555) on the meteor's materials


def meteor_size(f):
    if f <= IGNITE or f > FLIGHT_END:
        return 0.0
    if f < IGNITE + 2:
        return 1.26 * ease_out((f - IGNITE) / 2, 2)
    if f < IGNITE + 6:
        return 1.26 - 0.34 * author.smooth((f - IGNITE - 2) / 4)
    if f < STRIKE:
        return 0.92 - 0.32 * ease_in((f - IGNITE - 6) / (STRIKE - IGNITE - 6), 2)
    if f <= RELEASE:
        return 0.58 + 0.23 * (f - STRIKE) / (RELEASE - STRIKE)
    if f < RELEASE + 4:
        return 1.24 - 0.24 * author.smooth((f - RELEASE - 1) / 3)
    return 1.0 + 0.33 * ease_out((f - RELEASE - 4) / 9, 2)


def shockwave(f):
    if f < STRIKE:
        return 1.0
    if f <= STRIKE + 1:
        return 0.36
    if f <= RELEASE:
        return 0.36 + 1.14 * ease_out((f - STRIKE - 1) / (RELEASE - STRIKE - 1), 2)
    if f < RELEASE + 5:
        return 1.0 + 0.92 * (1.0 - ease_out((f - RELEASE - 1) / 4, 2))
    return 1.0


def ribbon_rotation(origin, end, eye):
    # The long quads run along local Y and only draw their front face.
    axis = unit([v - p for v, p in zip(end, origin)])
    across = unit(cross(axis, [v - p for v, p in zip(eye, origin)]))
    return across + axis + cross(across, axis)


def speed_ribbon(index, ball, eye):
    height = 720 if index in (2, 5) else 860
    translations = list(ball)
    rotations = [author.euler([0, 0, 0])] * FRAMES
    scales = [HIDDEN] * FRAMES
    pair, flank = divmod(index, 2)
    side = -1 if flank == 0 else 1
    lane = 10.5 + 4.6 * pair
    launch_speed = root_height(LAUNCH + 1) - root_height(LAUNCH)
    for f in range(LAUNCH, CUTS[1][2]):
        speed = (root_height(f + 1) - root_height(f)) / launch_speed
        age = (f - LAUNCH + pair + 3 * flank) % 6
        h, z = root_height(f), root_depth(f)
        right = unit([eye[f][2] - z, 0, -eye[f][0]])
        offset = side * (lane + 0.42 * age)
        origin = [offset * right[0], h + 33 - 11 * age, z + offset * right[2]]
        translations[f] = origin
        rotations[f] = ribbon_rotation(origin, [origin[0], origin[1] + 1, origin[2]], eye[f])
        if f > LAUNCH and 0 < age < 5 and speed > 0.1:
            scales[f] = [0.010 + 0.005 * speed, (7 + 15 * speed) / height, 1.0]

    for f in range(RELEASE, FLIGHT_END + 1):
        origin = ball[f]
        if flank == 0:
            age = (1.35, 2.2, 3.25)[pair]
            end = ball_path(max(RELEASE, f - age))
            width = (0.13, 0.085, 0.05)[pair]
        else:
            age = (f - RELEASE + index) % 6
            distance = 12 + 6 * pair + 2.8 * age
            angle = index * 2.4 + (f - age) * 0.5
            direction = facing(travel(f))
            offset = apply3([distance * math.cos(angle), distance * math.sin(angle), 0], direction)
            origin = [p + v for p, v in zip(ball_path(max(RELEASE, f - 0.61 * age)), offset)]
            end = [p + v for p, v in zip(ball_path(max(RELEASE, f - 0.61 * age - 1.25)), offset)]
            width = 0.034
            if f <= RELEASE + 3 or age in (0, 5) or min(origin[1], end[1]) < 2:
                width = 0.0
        translations[f] = origin
        length = math.dist(origin, end)
        if length > 0.01:
            rotations[f] = ribbon_rotation(origin, end, eye[f])
            if width:
                scales[f] = [width, length / height, 1.0]
    rotations[RELEASE] = rotations[RELEASE + 1]
    return {"t": translations, "r": rotations, "s": scales}


def meteor_nsbca(nodes):
    ball, spin = ball_track()
    grow = [meteor_size(f) for f in range(FRAMES)]
    eye = [camera_at(f)[0] for f in range(FRAMES)]
    billboards = []
    for e, b in zip(eye, ball):
        delta = [a - p for a, p in zip(e, b)]
        distance = math.sqrt(sum(x * x for x in delta)) or 1.0
        billboards.append(facing([x / distance for x in delta]))

    approach = CUTS[6][1]
    billboards[approach] = blend_rotation(billboards[approach - 1], billboards[approach], 0.66)

    joints = []
    star_index = 0
    ribbons = ("c_16_3", "c_17_10", "c_18_7", "c_19_11", "c_20_12", "c_21_9")
    for i, node in enumerate(nodes):
        name = node["name"]
        t, r, s = [node["t"]] * FRAMES, [node["r"]] * FRAMES, [HIDDEN] * FRAMES
        if i == 0:
            s = [[1.0, 1.0, 1.0]] * FRAMES
        elif name == "a_16_space_01":
            t = ball
            r = [author.mul3(author.euler([0, (f * 23) % 360, 0]), m)
                 for f, m in enumerate(spin)]
            s = [[v * 0.018 * g * (1 + 0.05 * math.sin(f * 0.7)) for v in squash(f)]
                 for f, g in enumerate(grow)]
            for f in range(RELEASE + 1, FLIGHT_END + 1):
                stretch = 1.18 + 0.55 * math.exp(-(f - RELEASE - 1) / 2.0)
                radius = 0.018 * grow[f]
                r[f] = author.mul3(author.euler([0, 0, 42 * (f - RELEASE)]), facing(travel(f)))
                s[f] = [radius / math.sqrt(stretch), radius / math.sqrt(stretch), radius * stretch]
        elif name in ribbons:
            joints.append(speed_ribbon(ribbons.index(name), ball, eye))
            continue
        elif name.startswith("c_") and node["s"][0] < 0.5:
            t = ball
            r = [author.mul3(author.euler([0, 0, (f * (10 + i % 5) + i * 43) % 360]), m)
                 for f, m in enumerate(billboards)]
            s = [[0.24 * g * shockwave(f)] * 3 for f, g in enumerate(grow)]
        elif name.startswith("s_"):
            k = star_index
            star_index += 1
            t, r, s = [], [], []
            start = IGNITE + k % 8
            life = 9
            for f in range(FRAMES):
                age = (f - start) % life
                born = f - age
                if f < start or f > FLIGHT_END:
                    t.append(ball[f])
                    s.append(HIDDEN)
                else:
                    moving = f > RELEASE
                    sample = max(RELEASE, f - age * (0.40 + 0.12 * (k % 3))) if moving else f
                    centre = ball_path(sample)
                    angle = k * 2.4 + born * 0.18
                    radius = (3.2 if moving else 1.15) * age + 2.5
                    offset = [radius * math.cos(angle), radius * math.sin(angle), 0.0]
                    if moving:
                        offset = apply3(offset, facing(travel(sample)))
                    else:
                        offset = apply3(offset, billboards[f])
                    t.append([a + b for a, b in zip(centre, offset)])
                    contact = 0.30 if STRIKE <= f < RELEASE else 1.0
                    size = (1.85 if moving else 0.88) * math.sin(math.pi * age / (life - 1)) * contact
                    s.append([size] * 3 if size >= 0.015 else HIDDEN)
                r.append(author.mul3(author.euler([0, 0, (f * 24 + k * 31) % 360]), billboards[f]))
        joints.append({"t": t, "r": r, "s": s})
    return author.build_nsbca("meteor", FRAMES, joints)


def swap_red_blue(c):
    return (c & 0x83E0) | (c & 31) << 10 | (c >> 10) & 31


def blue_flares(model_bytes: bytes) -> bytes:
    """Swaps red and blue in every palette but the sphere's (orange fire becomes blue), once per palette range."""
    from nitro import nsbtx

    data = bytearray(model_bytes)
    tex0 = nsbtx.read_tex0(bytes(data), nsbtx.find_tex0(bytes(data)))
    starts = sorted(set(tex0["palettes"].values())) + [tex0["palSize"]]
    sphere = tex0["palettes"]["s_cross_01"]
    for begin, end in zip(starts, starts[1:]):
        if begin == sphere:
            continue
        for at in range(tex0["palData"] + begin, tex0["palData"] + end, 2):
            struct.pack_into("<H", data, at, swap_red_blue(struct.unpack_from("<H", data, at)[0]))
    for model in nsbmd.parse(bytes(data))["models"]:
        for shape in model["shapes"]:
            pos, dl = 0, shape["dl"]
            while pos + 4 <= len(dl):
                ops = dl[pos : pos + 4]
                pos += 4
                for op in ops:
                    if op == 0x20:
                        at = shape["dlAt"] + pos
                        struct.pack_into("<I", data, at, swap_red_blue(struct.unpack_from("<I", data, at)[0] & 0x7FFF))
                    pos += 4 * nsbmd.GX_ARGS[op]
    return bytes(data)


def opaque_materials(source_pac: Path) -> bytes:
    """The source's NSBMA held at full alpha with a light blue glow; materials on white palettes, which take
    their colour from the material, get red and blue swapped too."""
    from effects import nsbma

    model = api.model_json(str((source_pac / "01.nsbmd").relative_to(DATA)))
    white = {m["name"] for m in model["materials"] if m["texture"] and m["texture"]["name"] in WHITE_TEXTURES}
    doc = nsbma.decode((source_pac / "04.nsbma").read_bytes())
    anim = doc["anims"][0]
    anim["frames"] = FRAMES
    for mat in anim["materials"]:
        for channel in ("diffuse", "ambient", "specular", "emission", "alpha"):
            track = mat[channel]
            value = 31 if channel == "alpha" else GLOW if channel == "emission" else track.get("const", (track.get("data") or [0])[0])
            if channel in ("diffuse", "ambient") and mat["name"] in white:
                value = swap_red_blue(value)
            mat[channel] = {"info": 0x2000 | FRAMES, "const": value}
    return nsbma.encode(doc)


def escort(f, radius, phase, lag=0.0, along=0.0):
    sample = max(RELEASE, min(FLIGHT_END, f) - lag)
    centre = ball_path(sample)
    heading = facing(travel(sample))
    close = author.smooth(max(0, min(1, (f - FLIGHT_END + 11) / 11)))
    width = radius * (1.0 - 0.70 * close)
    offset = apply3([width * math.cos(phase), width * math.sin(phase), along - 10 * close], heading)
    return [p + v for p, v in zip(centre, offset)], heading


def burst(f, start, size):
    if f <= start or f > FLIGHT_END:
        return 0.0
    if f <= start + 3:
        return size * 1.21 * ease_out((f - start) / 3, 2)
    return size * (1.21 - 0.21 * author.smooth(min(1.0, (f - start - 3) / 3)))


def dragon_nsbca(nodes):
    appear = [burst(f, CUTS[5][1] - 1, 0.82) for f in range(FRAMES)]
    path = [escort(f, 21.0, math.pi / 2, lag=0.35, along=-16.0) for f in range(FRAMES)]
    snap = author.track([(73, 0.0), (78, 37.0), (83, 3.0), (94, 8.0),
                         (102, 32.0), (FLIGHT_END, 12.0)], FRAMES)
    joints = []
    for node in nodes:
        name = node["name"]
        t, r = [node["t"]] * FRAMES, [node["r"]] * FRAMES
        s = [[1.0, 1.0, 1.0]] * FRAMES
        if name == "Output":
            t = [p for p, _ in path]
            r = [author.mul3(author.euler([0, 3 * math.cos(f * 0.37), 0]), m)
                 for f, (_, m) in enumerate(path)]
            s = [[a] * 3 for a in appear]
        elif name.startswith("c") and name[1:].isdigit() and name != "c0":
            n = int(name[1:])
            r = [author.mul3(author.euler([8 * math.cos((f - RELEASE) * 0.47 - n * 0.54),
                                          18 * math.sin((f - RELEASE) * 0.61 - n * 0.76), 0]),
                             node["r"]) for f in range(FRAMES)]
        elif name == "jaw":
            r = [author.mul3(author.euler([0, 0, -7 - snap[f] - 6 * max(0.0, math.sin(f * 0.68))]),
                             node["r"]) for f in range(FRAMES)]
        elif name == "move_back":
            s = [HIDDEN] * FRAMES
        joints.append({"t": t, "r": r, "s": s})
    return author.build_nsbca("dragon", FRAMES, joints)


FLOCK = {
    "penguin6": (0, -17, 21), "penguin1": (-18, -16, 35), "penguin2": (18, -16, 35),
    "penguin3": (-34, -10, 53), "penguin4": (34, -10, 53), "penguin5": (0, -25, 59),
}


def penguin_nsbca(nodes):
    joints = []
    for node in nodes:
        name = node["name"]
        t, r = [node["t"]] * FRAMES, [node["r"]] * FRAMES
        s = [[1.0, 1.0, 1.0]] * FRAMES
        if name in FLOCK:
            k = list(FLOCK).index(name)
            side, height, back = FLOCK[name]
            radius, phase = math.hypot(side, height), math.atan2(height, side)
            path = [escort(f, radius, phase, lag=0.25, along=-back) for f in range(FRAMES)]
            t = [p for p, _ in path]
            r = [author.mul3(author.euler([90 + 8 * math.sin(f * 0.51 - k * 0.6),
                                          7 * math.cos(f * 0.45 + k), 15 * math.sin(f * 0.63 + k * 0.7)]), m)
                 for f, (_, m) in enumerate(path)]
            s = [[burst(f, RELEASE + 7 + 0.70 * k, 1.22 if k == 0 else 1.10)] * 3
                 for f in range(FRAMES)]
        elif name == "rot_kuchi":
            r = [author.mul3(author.euler([-22 * max(0.0, math.sin(f * 0.77)), 0, 0]), node["r"])
                 for f in range(FRAMES)]
        joints.append({"t": t, "r": r, "s": s})
    return author.build_nsbca("penguins", FRAMES, joints)


def clips(suffix, speed=SPEED):
    ranges = []
    for i, (nn, start, end) in enumerate(CUTS):
        pad = i if suffix == "cm" else 0
        ranges.append((f"{nn}_{suffix}", start + pad, end + pad, speed))
    return author.build_ctb(ranges)


# ---------------------------------------------------------------- files

def write_pac(directory: Path, slots):
    if directory.exists():
        shutil.rmtree(directory)
    directory.mkdir(parents=True)
    for name, data in slots:
        (directory / name).write_bytes(data)


def add_pack_entries(pack_json: Path, entries):
    doc = json.loads(pack_json.read_text(encoding="utf-8"))
    key = "code" if "code" in doc["entries"][0] else "name"
    names = {e["file"] for e in entries}
    doc["entries"] = [e for e in doc["entries"] if e["file"] not in names] + entries
    if key == "code":
        doc["entries"].sort(key=lambda e: e["code"])
    pack_json.write_text(json.dumps(doc, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")


def node_list(rel):
    return api.model_json(rel)["nodes"]


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = node_list(str(rig.relative_to(DATA)))
    write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()), ("01.nsbca", camera_nsbca(rig_nodes)), ("02.ctb", clips("cm"))])
    add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    ball_nodes = node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t, spin = ball_track()
    ball_joints = []
    for i, node in enumerate(ball_nodes):
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin, "s": [squash(f) for f in range(FRAMES)]})
        else:
            ball_joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    write_pac(bal_dir, [("00.bin", b""), ("01.ctb", clips("bl")), ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
                        ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
    add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    entries = []
    for body_type in range(3):
        nodes = node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", clips("at_s0")), ("02.nsbca", player_nsbca(nodes)),
                            ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


def build_effect_pacs():
    builders = {METEOR: meteor_nsbca, DRAGON: dragon_nsbca, PENGUINS: penguin_nsbca}
    entries = []
    for n, source in MESH_SOURCES.items():
        src = DATA / "effect3d" / "eff" / f"{source}.pac"
        nodes = node_list(f"effect3d/eff/{source}.pac/01.nsbmd")
        code = ACT * 100 + n
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        materials = ("04.nsbma", opaque_materials(src)) if (src / "04.nsbma").exists() else ("04.bin", b"")
        model = (src / "01.nsbmd").read_bytes()
        if n == METEOR:
            model = blue_flares(model)
        write_pac(pac, [("00.efct", (src / "00.efct").read_bytes()), ("01.nsbmd", model),
                        ("02.ctb", clips("ef")), ("03.nsbca", builders[n](nodes)),
                        materials, ("05.bin", b""), ("06.bin", b"")])
        entries.append({"code": code, "file": pac.name})
    add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


SOUND_BANK = "3D_999"
# MIDI key and velocity for each one-shot in the 3D_034 instrument.
SOUNDS = {
    "flick": (81, 118), "jump": (95, 104), "ignite": (86, 110),
    "charge": (88, 105), "strike": (91, 127), "release": (89, 119),
    "rush": (86, 88), "land": (84, 119),
}


def sound_bank(source):
    sed_start, _, wave_start, wave_size = struct.unpack_from("<4I", source)
    sed = source[sed_start:wave_start]
    track = struct.unpack_from("<H", sed, 64 + 2 * 415)[0]
    if sed[track + 48:track + 52] != b"trk " or sed[-16:-12] != b"eoc ":
        raise ValueError("unexpected 3D_034 sound bank")
    count = len(SOUNDS) + 1
    cues = bytearray(sed[:64]) + bytearray((2 * count + 15) & ~15)
    struct.pack_into("<H", cues, 48, count)
    for index, (key, velocity) in enumerate(SOUNDS.values(), 1):
        struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
        # Retain the patch, pan and tempo. Each sequence starts its own note on tick zero.
        header = bytearray(sed[track:track + 64])
        payload = sed[track + 64:track + 78] + bytes([key // 12, velocity, 0x60 + key % 12, 180, 0x92, 180])
        payload += b"\x98" * 4
        struct.pack_into("<I", header, 60, len(payload))
        cues += header + payload + sed[-16:]
    struct.pack_into("<I", cues, 8, len(cues))
    waves = source[wave_start:wave_start + wave_size]
    header = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves))
    return header + (cues + waves).replace(b"3D_034.", SOUND_BANK.encode() + b".")


def build_sound_bank():
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    offset, size, _ = entries[zlib.crc32(b"3d_034.sew")]
    key = zlib.crc32(f"{SOUND_BANK.lower()}.sew".encode())
    with pkb.open("r+b") as archive:
        archive.seek(offset)
        bank = sound_bank(archive.read(size))
        if key in entries:
            offset, size, _ = entries[key]
            archive.seek(offset)
            existing = archive.read(size)
            if existing == bank:
                return
            if existing[48:58] != b"3D_999.SED":
                raise ValueError("sound bank name already used")
            if size == len(bank):
                archive.seek(offset)
                archive.write(bank)
                return
        offset = archive.seek(0, 2)
        archive.write(bank)
        archive.write(bytes(-len(bank) % 16))
    entries[key] = (offset, len(bank), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))


def sound_cue(cut, frame, sound):
    tick = round((frame - CUTS[cut][1]) / SPEED)
    index = list(SOUNDS).index(sound) + 1
    return f"        at_frame {tick} {{\n            play_se 2, {index} &\n        }}"


def act_script(command_id):
    return f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L3, op_400b()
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
    load_effect 1, {METEOR}
    set_effect_pos 1, 0.0, 0.0, 0.0
    load_effect 2, {DRAGON}
    set_effect_pos 2, 0.0, 0.0, 0.0
    load_effect 3, {PENGUINS}
    set_effect_pos 3, 0.0, 0.0, 0.0
    setup_begin &
    load_sprite 0, "mbv_c{command_id:03d}"
    set_sprite_pos 0, 360, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L3
    nameplate_show 1
    setup_end &
    set &L2, sub(op_4005("07_cm"), 16)
    fade_in 1 &
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "00_at_s0" &
            play_ball_clip 0, "00_bl" &
            op_3048 "00_cm" &
        }}
{sound_cue(0, KICK, "flick")}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "01_at_s0" &
            play_ball_clip 0, "01_bl" &
            play_effect_clip 1, "01_ef", 2 &
            op_3048 "01_cm" &
        }}
{sound_cue(1, LAUNCH, "jump")}
        at_frame 30 {{
            move_sprite 0, 128, 162, 14
        }}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "02_at_s0" &
            play_ball_clip 0, "02_bl" &
            play_effect_clip 1, "02_ef", 2 &
            op_3048 "02_cm" &
        }}
{sound_cue(2, IGNITE + 1, "ignite")}
        at_frame 56 {{
            move_sprite 0, -104, 162, 14
        }}
{sound_cue(2, STRIKE - 10, "charge")}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "03_at_s0" &
            play_ball_clip 0, "03_bl" &
            set_effect_mode 0, 4 &
            play_effect_clip 0, "00", 1 &
            play_effect_clip 1, "03_ef", 2 &
            op_3048 "03_cm" &
        }}
{sound_cue(3, STRIKE, "strike")}
        at_frame 22 {{
            fade_out 33, 1
            fade_in 33, 5 &
        }}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "04_at_s0" &
            play_ball_clip 0, "04_bl" &
            set_effect_mode 0, 0 &
            play_effect_clip 1, "04_ef", 2 &
            play_effect_clip 2, "04_ef", 2 &
            op_3048 "04_cm" &
            op_3077 3 &
        }}
{sound_cue(4, RELEASE + 1, "release")}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "05_at_s0" &
            play_ball_clip 0, "05_bl" &
            play_effect_clip 1, "05_ef", 2 &
            play_effect_clip 2, "05_ef", 2 &
            play_effect_clip 3, "05_ef", 2 &
            op_3048 "05_cm" &
        }}
{sound_cue(5, 87, "rush")}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "06_at_s0" &
            play_ball_clip 0, "06_bl" &
            play_effect_clip 1, "06_ef", 2 &
            play_effect_clip 2, "06_ef", 2 &
            play_effect_clip 3, "06_ef", 2 &
            op_3048 "06_cm" &
        }}
    }}
    timeline 0 {{
        at_frame 0 {{
            play_player_clip L1, 0, "07_at_s0" &
            play_ball_clip 0, "07_bl" &
            op_3048 "07_cm" &
        }}
{sound_cue(7, LAND, "land")}
        at_frame L2 {{
            fade_out 1
        }}
    }}
    free_player L1, 0
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
    free_effect 3
    free_sprite 0
    nameplate_destroy
    op_304c
}}
"""


# ---------------------------------------------------------------- banner sprite

def write_png(path: Path, width, height, indices, palette):
    rows = b"".join(b"\0" + bytes((indices[y * width + x] << 4) | indices[y * width + x + 1] for x in range(0, width, 2))
                    for y in range(height))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    plte = b"".join(bytes(c) for c in palette)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 4, 3, 0, 0, 0))
                     + chunk(b"PLTE", plte) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


BANNER_TEXT = "わざテスト１"
# Source command and ink bounds for the banner and the touch-screen button.
GLYPH_SOURCES = {
    "わ": (173, (46, 64), (25, 34)),
    "ざ": (116, (11, 29), (9, 19)),
    "テ": (150, (31, 49), (20, 28)),
    "ス": (122, (71, 89), (38, 47)),
    "ト": (131, (69, 82), (38, 45)),
    "１": (145, (95, 104), (48, 52)),
}


def read_png(path: Path):
    data = path.read_bytes()
    pos, idat, palette = 8, b"", []
    while pos < len(data):
        size, kind = struct.unpack(">I4s", data[pos : pos + 8])
        body = data[pos + 8 : pos + 8 + size]
        if kind == b"IHDR":
            width, height, depth = struct.unpack(">IIB", body[:9])
        elif kind == b"PLTE":
            palette = [tuple(body[i : i + 3]) for i in range(0, size, 3)]
        elif kind == b"IDAT":
            idat += body
        pos += 12 + size
    raw = zlib.decompress(idat)
    stride = (width * depth + 7) // 8
    rows, prev, at = [], bytearray(stride), 0
    for _ in range(height):
        kind, line = raw[at], bytearray(raw[at + 1 : at + 1 + stride])
        at += 1 + stride
        for x in range(stride):
            a, b, c = (line[x - 1] if x else 0), prev[x], (prev[x - 1] if x else 0)
            if kind == 1:
                line[x] = (line[x] + a) & 255
            elif kind == 2:
                line[x] = (line[x] + b) & 255
            elif kind == 3:
                line[x] = (line[x] + (a + b) // 2) & 255
            elif kind == 4:
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append([(line[x >> 1] >> (0 if x & 1 else 4)) & 15 for x in range(width)])
        prev = line
    return width, height, rows, palette


def build_banner(command_id):
    directory = DATA / "pic3d" / "script" / "mbv_c"
    template = directory / "mbv_c150.png"
    width, height, _, palette = read_png(template)
    pixels = [0] * (width * height)
    cell_width = 23
    left = (160 - cell_width * len(BANNER_TEXT)) // 2
    for char in BANNER_TEXT:
        source, (start, end), _ = GLYPH_SOURCES[char]
        _, _, rows, _ = read_png(directory / f"mbv_c{source:03d}.png")
        offset = left + (cell_width - (end - start)) // 2
        for y, row in enumerate(rows):
            for x in range(start - 2, end + 2):
                pixels[y * width + offset + x - start] = row[x]
        left += cell_width
    out = directory / f"mbv_c{command_id:03d}.png"
    write_png(out, width, height, pixels, palette)
    meta = json.loads(template.with_suffix(".json").read_text())
    out.with_suffix(".json").write_text(json.dumps(meta, indent=4) + "\n")
    add_pack_entries(DATA / "pic3d" / "script" / "mbv_c" / "pack.json",
                     [{"name": f"mbv_c{command_id:03d}.pac_", "file": out.name}])


def build_button(command_id):
    directory = DATA / "pic2d" / "cmd" / "mbd_c"
    ink = set()
    left = 9
    for char in BANNER_TEXT:
        source, _, (start, end) = GLYPH_SOURCES[char]
        width, height, rows, palette = read_png(directory / f"mbd_c{source:08d}.png")
        ink.update(y * width + left + x - start for y, row in enumerate(rows) for x in range(start, end) if row[x] == 9)
        left += end - start + 2
    pixels = [0] * (width * height)
    for index in ink:
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                pixels[index + dy * width + dx] = 15
    for index in ink:
        for shift in (1, width, width + 1):
            pixels[index + shift] = 7
    for index in ink:
        pixels[index] = 9
    write_png(directory / f"mbd_c{command_id:08d}.png", width, height, pixels, palette)


# ---------------------------------------------------------------- hissatsu entry

def add_hissatsu(give):
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    slot = 465
    target = commands[slot]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {slot} is already occupied")
    if commands[4]["actCode"] == ACT:
        commands[4] = dict(doc["blankCommand"], id=4)
        for player in doc["players"]:
            for index in range(4):
                field = f"learn{index}Command"
                if player[field] == 4:
                    player[field] = slot
    template = next(c for c in commands if c["id"] == 150)
    entry = dict(template)
    entry.update({"id": slot, "name": NAME, "description": DESCRIPTION, "category": 7, "element": 1, "tpCost": 40, "power": 60,
                  "actCode": ACT, "actCodeAlt": 0, "partnerCount": 0})
    commands[slot] = entry
    if give:
        player = next(p for p in doc["players"] if p.get("unitNo") == give)
        index = next((i for i in range(4) if player[f"learn{i}Command"] == slot), 3)
        player[f"learn{index}Command"] = slot
        player[f"learn{index}Level"] = 1
    written = game.save(doc)
    return slot, written


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--give", type=int, help="unitNo of a player who learns the move at Lv1 (learn slot 4)")
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    args = parser.parse_args()
    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    slot, written = add_hissatsu(args.give)
    build_sound_bank()
    build_banner(slot)
    build_button(slot)
    store = Store()
    text = act_script(slot)
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)
    print(f"{NAME}: hissatsu {slot}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
