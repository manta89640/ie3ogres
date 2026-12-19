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

SPEED = 0.25
CUTS = [("00", 0, 28), ("01", 28, 45), ("02", 45, 68), ("03", 68, 98)]
FRAMES = CUTS[-1][2]
WINDUP, IMPACT, PULSES, PUSH, RELEASE, LANDING = 33, 36, (38, 41), 42, 44, 56

BALL_START = [0.0, 31.0, 0.0]
HIT = [0.0, 10.0, 0.0]


# ---------------------------------------------------------------- ball

def flight_distance(t):
    """Distance travelled toward the goal t keyed frames after the release: a heavy start, then ever faster."""
    if t <= 0:
        return 0.0
    return 2.5 * ease_out(t / 2, 2) + 0.8 * t + 0.12 * t * t + 0.0032 * max(0.0, t - 20) ** 3


def drive(f):
    u = span(f, IMPACT, RELEASE)
    return 0.55 * ease_out(u * 4, 2) + 4.05 * u ** 3


def ball_path(f):
    if f <= IMPACT:
        u = f / IMPACT
        drop = 0.55 * u + 0.45 * u * u
        return [0.0, lerp(BALL_START[1], HIT[1], drop), 0.0]
    if f <= RELEASE:
        return add3(HIT, [0.0, 0.0, drive(f)])
    t = f - RELEASE
    z = drive(RELEASE) + flight_distance(t)
    return [0.0, HIT[1] + 7.0 * ease_out(t / 30, 2), z]


def ball_track():
    spin, scale = [], []
    angle = 0.0
    for f in range(FRAMES):
        if f < IMPACT:
            angle += 9.0
        elif f > RELEASE:
            angle += 38.0 + 1.2 * (f - RELEASE)
        spin.append(author.euler([angle % 360.0, 0, 0]))
        squeeze = 0.0
        if IMPACT <= f <= RELEASE:
            squeeze = 0.18 + 0.05 * math.sin((f - IMPACT) * 1.9) + 0.12 * smooth((f - PUSH) / 2)
        elif RELEASE < f <= RELEASE + 3:
            squeeze = -0.22 * (1 - (f - RELEASE - 1) / 3)
        scale.append([1.0 - squeeze, 1.0 + 0.45 * squeeze, 1.0 + 0.45 * squeeze])
    return [ball_path(f) for f in range(FRAMES)], spin, scale


# ---------------------------------------------------------------- players

def arm(side, down, forward, elbow=20):
    """Shoulder lowered `down` degrees from the T-pose and swung `forward`, elbow bent forward."""
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0, sign * forward, sign * down], f"arm2{side}": [0, sign * elbow, 0]}


def arms(left, right):
    return {**arm("L", *left), **arm("R", *right)}


# Torso rotations are local. The head tracks the ball in world space.
POSE_KEYS = [
    # frame, pelvis, chest, gaze, striking-side arm, supporting-side arm
    (0, [14, 17, 1], [9, -14, 2], [-20, 35, 0], (65, 31, 66), (55, -36, 35)),
    (10, [15, 6, 3], [9, 19, 4], [-16, 39, 2], (56, -39, 42), (62, 38, 73)),
    (15, [11, 23, -3], [10, -19, -4], [-12, 42, -4], (64, 30, 70), (51, -42, 43)),
    (19, [18, 21, -5], [13, -10, -5], [-3, 48, -6], (59, 18, 59), (54, -23, 51)),
    (22, [15, 9, 5], [13, 13, 6], [0, 53, 1], (43, -29, 35), (56, 10, 64)),
    (25, [14, -5, 13], [10, 21, 7], [6, 55, 6], (58, 22, 63), (46, -18, 49)),
    (29, [9, -19, 18], [5, 27, 6], [14, 58, 9], (52, 45, 68), (30, -36, 31)),
    (WINDUP, [3, -31, 24], [8, 24, 8], [14, 59, 14], (62, 57, 66), (14, -38, 27)),
    (IMPACT - 1, [2, -8, 32], [8, 5, 8], [18, 60, 17], (59, 26, 50), (3, -17, 33)),
    (IMPACT, [-5, 14, 37], [2, -9, 9], [22, 59, 19], (55, -14, 30), (-16, 4, 37)),
    (IMPACT + 1, [-6, 21, 41], [-6, -20, 10], [25, 54, 22], (48, -38, 23), (-27, 22, 41)),
    (40, [2, 11, 34], [3, -11, 8], [19, 56, 15], (55, -25, 40), (-14, 13, 46)),
    (PUSH, [6, 6, 32], [5, -6, 7], [17, 54, 14], (61, -14, 52), (-8, 6, 55)),
    (RELEASE, [-4, 24, 40], [-4, -19, 8], [19, 48, 18], (51, -34, 27), (-24, 22, 36)),
    (46, [-10, 36, 43], [-5, -27, 9], [15, 38, 21], (44, -43, 24), (-32, 31, 28)),
    (49, [0, 28, 29], [3, -19, 5], [10, 26, 13], (48, -26, 34), (-8, 22, 39)),
    (53, [14, 11, 5], [13, -7, 4], [4, 17, 4], (52, 7, 56), (32, -10, 40)),
    (LANDING, [19, 7, -4], [16, 5, -3], [-3, 13, -4], (61, 29, 63), (47, -30, 38)),
    (61, [9, 10, 1], [4, -2, 1], [-5, 9, 1], (71, 4, 37), (68, -5, 38)),
    (68, [5, 9, 0], [4, -2, 0], [-2, 6, 0], (77, -4, 24), (74, 1, 26)),
]


def body_tracks(mirrored):
    tracks = {}
    for frame, waist, chest, gaze, inside, outside in POSE_KEYS:
        delay = int(mirrored and (10 <= frame <= 29 or 49 <= frame <= 61))
        pose = {"waist": waist, "chest": chest, "head": gaze, **arms(inside, outside)}
        for name, angles in pose.items():
            if mirrored:
                if name.startswith("arm"):
                    name = name[:-1] + ("L" if name[-1] == "R" else "R")
                angles = [angles[0], -angles[1], -angles[2]]
            tracks.setdefault(name, []).append((frame + delay, angles))
    return {name: [author.euler(v) for v in kit.pose_track(keys, FRAMES)] for name, keys in tracks.items()}


def player_track(body_nodes, mirrored):
    kick, plant, side = ("R", "L", 1) if mirrored else ("L", "R", -1)
    turns = body_tracks(mirrored)
    joints = {n["name"]: {"t": [n["t"]] * FRAMES, "r": turns.get(n["name"], [n["r"]] * FRAMES)} for n in body_nodes}
    waist = joints["waist"]
    height = waist["t"][0][1]
    leg = -sum(joints[j + kick]["t"][0][1] for j in ("leg2", "leg3"))
    scale = leg / 8.82
    hip_width = abs(joints["leg1L"]["t"][0][0])
    distance = 3.5 + hip_width + 0.91 * leg - 2.45 * (1 - scale)
    delay = int(mirrored)

    # Travel over the support foot, coil low, then throw the hips into the hit.
    shifts = kit.pose_track([
        (0, [8, -1.5, -29]), (10 + delay, [5.6, -1.9, -17.3]), (14 + delay, [4.3, -0.4, -12.7]),
        (17 + delay, [3.25, -1.95, -9.3]), (20 + delay, [2.3, -1.35, -5.65]),
        (22 + delay, [1.75, -2.3, -3.1]), (24 + delay, [1.5, -3.45, -1.9]),
        (29 + delay, [1.1, -1.6, -1.1]), (WINDUP, [1.55, -2.6, -1.65]),
        (IMPACT - 1, [0.65, -1.6, -0.85]), (IMPACT, [0, -0.93, -0.45]), (IMPACT + 1, [-0.3, -1.24, -0.12]),
        (40, [0.02, -1.65, 0.12]), (PUSH, [0.12, -1.72, 0.42]),
        (RELEASE, [-0.48, -1.15, 1.6]), (46, [-0.65, -1.25, 2.05]), (49, [-0.15, -1.25, 1.55]),
        (53, [-0.18, -1.45, 1.3]), (LANDING + delay, [-0.85, -3.35, 1.7]),
        (62 + delay, [-0.56, -1.15, 1.35]), (68, [-0.45, -1.42, 1.25]),
    ], FRAMES)
    ankle = 1.45
    support = distance + hip_width + 0.75 * scale
    rest = [distance - hip_width + 2.65 * scale, ankle, -4.6 * scale]
    landed = [distance - hip_width - 1.25 * scale, ankle, 3.15 * scale]
    contact = [(f, [2.77 - 0.35 * span(f, PUSH, RELEASE), HIT[1] - 0.23, drive(f) - 2.0])
               for f in range(IMPACT, RELEASE + 1)]
    swing = kit.pose_track([
        (6, [rest[0] + 4 * scale, ankle, -20 * scale]), (10 + delay, [rest[0] + 4 * scale, ankle, -20 * scale]),
        (14 + delay, [rest[0] + 1.9 * scale, ankle + 4.5 * scale, -15 * scale]),
        (17 + delay, rest), (24 + delay, rest),
        (27 + delay, [rest[0] - 1.1 * scale, ankle + 2.75 * scale, -6.6 * scale]),
        (30 + delay, [rest[0] - 2.8 * scale, ankle + 4.8 * scale, -7.1 * scale]),
        (WINDUP, [rest[0] - 4.1 * scale, ankle + 5.75 * scale, -6.45 * scale]),
        (34, [rest[0] - 4.75 * scale, ankle + 5.7 * scale, -5.25 * scale]),
        (IMPACT - 1, [lerp(rest[0], 2.77, 0.55), 8.55, -3.85 * scale]),
        *contact,
        (46, [distance - hip_width - 5.8 * scale, 10.0, 6.6 * scale]),
        (48, [distance - hip_width - 4.5 * scale, 9.45, 6.85 * scale]),
        (51 + delay, [landed[0] - 0.75 * scale, ankle + 3.5 * scale, 4.45 * scale]),
        (53 + delay, landed),
    ], FRAMES)
    foot_angles = kit.pose_track([
        (10 + delay, [0, 0, 0]), (14 + delay, [43, 0, 0]), (17 + delay, [0, 0, 0]),
        (24 + delay, [0, 0, 0]), (28 + delay, [40, 10, 3]), (WINDUP, [49, 15, 5]),
        (IMPACT - 1, [26, 28, 25]), (IMPACT, [13, 29, 48]), (PUSH, [10, 32, 46]),
        (RELEASE, [8, 34, 42]), (47, [-17, 28, 32]), (50, [8, 14, 16]), (53 + delay, [0, 0, 0]),
    ], FRAMES)
    support_path = kit.pose_track([
        (6, [6, 2, -22]), (10 + delay, [4.6, 0, -13]), (14 + delay, [4.6, 0, -13]),
        (18 + delay, [2.9, 4.2, -11.3]), (20 + delay, [1.2, 2.4, -4.5]),
        (22 + delay, [0, 0, 0.2]),
    ], FRAMES)
    for f, (shift, drop, stride) in enumerate(shifts):
        torso = author.mul3(joints["chest"]["r"][f], waist["r"][f])
        joints["head"]["r"][f] = author.mul3(turns["head"][f], kit.transpose(torso))
        root = [side * (distance + shift * scale), 0.0, stride * scale]
        joints["root"]["t"][f] = root
        waist["t"][f] = [0.0, height + drop * scale, 0.0]

        offset, lift, depth = support_path[f]
        base = [side * (support + offset * scale), ankle + lift * scale, depth * scale]
        turn = 16 * smooth(span(f, 24, 32)) + 24 * smooth(span(f, 32, IMPACT)) - 27 * smooth(span(f, 48, 61))
        hip = kit.apply3(joints["leg1" + plant]["t"][f], waist["r"][f])
        dx, dy, dz = sub3(sub3(base, root), hip)
        ceiling = dy + math.sqrt(max(0, (leg * 0.996) ** 2 - dx * dx - dz * dz))
        waist["t"][f][1] = min(waist["t"][f][1], ceiling)
        kit.place_foot(joints, plant, f, sub3(base, root), foot_frame=author.euler([lift * 7, side * turn, 0]))
        x, y, z = swing[f]
        pitch, yaw, roll = foot_angles[f]
        foot = author.euler([pitch, -side * yaw, -side * roll])
        kit.place_foot(joints, kick, f, sub3([side * x, y, z], root), foot_frame=foot)
    return [joints[node["name"]] for node in body_nodes]


def player_nsbca(body_nodes):
    tracks = [player_track(body_nodes, False), player_track(body_nodes, True)]
    joints = []
    for a, b in zip(*tracks):
        joints.append({"t": a["t"] + b["t"], "r": a["r"] + b["r"]})
    return author.build_nsbca("pcm", 2 * FRAMES, joints)


# ---------------------------------------------------------------- camera

def ease_in_out(u):
    return 0.5 - 0.5 * math.cos(math.pi * kit.clamp01(u))


def camera_at(f):
    debug = os.environ.get("CREST_CAMERA")
    if debug:
        eye = [float(v) for v in debug.split(",")]
        return eye, [0.0, 10.0, 0.0]
    b = ball_path(f)
    if f < CUTS[0][2]:
        reveal = ease_in_out(span(f, 4, 15))
        settle = smooth(span(f, 19, CUTS[0][2]))
        close = [3.0, b[1] - 6.0, 24.0]
        wide = [23.0 - 34.0 * smooth(span(f, 10, 28)), 10.0 - 6.0 * settle, 80 - 7 * settle]
        target = lerp3(b, [0.2, 14.5 + 0.2 * (b[1] - 20), 0.0], reveal)
        return lerp3(close, wide, reveal), target
    if f < CUTS[1][2]:
        punch = ease_out(span(f, IMPACT - 1, IMPACT + 1), 2) - 0.7 * smooth(span(f, PUSH, RELEASE + 1))
        j = kit.shake(f, IMPACT, 1.3)
        angle = math.radians(-32 + 14 * smooth(span(f, 28, IMPACT)) + 36 * smooth(span(f, IMPACT, RELEASE)))
        radius = 72 - 18 * punch
        eye = [radius * math.sin(angle) + j[0], 4.0 + 1.5 * punch + j[1], radius * math.cos(angle) + j[2]]
        return eye, [0.0, 11.5 - 0.6 * punch + 0.3 * j[1], b[2] * 0.85]
    if f < CUTS[2][2]:
        z = b[2]
        rush = ease_in(span(f, CUTS[2][2] - 4, CUTS[2][2]), 2)
        j = kit.shake(f, RELEASE, 0.9)
        eye = [1.8 + j[0], 7.2 + 0.03 * z + j[1], 40 + 0.86 * z - 12 * rush + j[2]]
        return eye, [0.0, lerp(HIT[1] + 1.5, b[1], 0.8), z * 0.9]
    u = span(f, CUTS[3][1], CUTS[3][2])
    lag = 24 + 72 * ease_in(u, 1.3)
    eye = [-3.0 + 2.5 * u, b[1] + 4.0 + 6.0 * u, b[2] - lag]
    return eye, [0.0, b[1] + 1.5 * (1 - u), b[2] + 60]


def camera_roll(f):
    return author.track([(0, 0), (CUTS[0][2] - 1, -1.5), (CUTS[1][1], 6), (IMPACT, -4), (RELEASE, 3),
                         (CUTS[2][1], -3), (CUTS[2][2] - 1, 2), (CUTS[3][1], 4), (FRAMES - 1, 0)], FRAMES)[f]


# ---------------------------------------------------------------- effects

STRIKE, CREST, TRAIL, GOAL = 1, 2, 3, 4  # effect pacs eff<act*100+n>
EFFECTS = (STRIKE, CREST, TRAIL, GOAL)
HIDDEN = [0.0, 0.0, 0.0]
GOAL_Z = 520.0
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


def travel(f):
    if f <= RELEASE:
        return [0.0, 0.0, 1.0]
    return kit.unit(sub3(ball_path(f + 0.5), ball_path(f)))


def strike_effect(eyes):
    parts = [Part("core", "crest_glow", square(1.0, GOLD_TINT), 10), Part("rays_a", "crest_rays", square(1.0, GOLD_TINT), 11),
             Part("rays_b", "crest_rays", square(1.0, (1.0, 0.92, 0.66)), 12)]
    rings = [(IMPACT, 64, 5), (PULSES[0], 46, 4), (PULSES[1], 46, 4), (RELEASE, 92, 5)]
    parts += [Part(f"ring{i}", "crest_ring", square(1.0, (1.0, 0.9, 0.6)), 13 + i) for i in range(len(rings))]
    sparks = [Part(f"spark{i}", "crest_spark", square(), 17) for i in range(8)]
    dusts = [Part(f"dust{i}", "crest_dust", square(), 18 + i % 2) for i in range(4)]
    core, rays_a, rays_b = parts[:3]
    for f in range(FRAMES):
        eye = eyes[f]
        b = ball_path(f)
        throb = sum(pulse(f, p, 0.7, 2.2) for p in PULSES)
        if IMPACT <= f <= RELEASE + 5:
            pop = 16 * (1 - smooth(span(f, IMPACT, IMPACT + 2)))
            squeeze = smooth(span(f, PUSH, RELEASE))
            burst = smooth(span(f, RELEASE, RELEASE + 1))
            fade = 1 - span(f, RELEASE + 1, RELEASE + 5)
            size = lerp(20 + pop + 12 * throb, 9, squeeze) + 42 * burst + 14 * span(f, RELEASE + 1, RELEASE + 5)
            core.billboard(f, b, eye, size, (24 + 7 * max(throb, 1 - span(f, IMPACT, IMPACT + 2), burst)) * fade)
            ray = lerp(46 + 18 * (1 - span(f, IMPACT, IMPACT + 2)) + 14 * throb, 18, squeeze) + 52 * burst
            rays_a.billboard(f, b, eye, ray, (22 + 8 * throb + 6 * burst) * fade, 3.5 * (f - IMPACT))
            rays_b.billboard(f, b, eye, ray * 0.68, (18 + 10 * throb) * fade, 20 - 6 * (f - IMPACT))
        for part, (start, reach, length) in zip(parts[3:], rings):
            if start <= f <= start + length:
                u = span(f, start, start + length)
                part.billboard(f, b, eye, lerp(6, reach, ease_out(u, 2)), 31 * (1 - u) ** 1.2)
        right, up, _ = camera_frame(eye, b)
        for i, part in enumerate(sparks):
            for start, origin, forward in ((IMPACT, HIT, 0.0), (RELEASE, ball_path(RELEASE), 34.0)):
                if start <= f <= start + 6:
                    u = span(f, start, start + 6)
                    a = math.radians(i * 45 + 22 * (start == RELEASE) + 9 * math.sin(i * 2.3))
                    reach = (24 + 6 * math.sin(i * 1.7)) * ease_out(u, 2.5)
                    offset = add3(kit.scale3(right, math.cos(a) * reach), kit.scale3(up, math.sin(a) * reach))
                    position = add3(add3(origin, offset), [0.0, 0.0, forward * ease_out(u, 2)])
                    part.billboard(f, position, eye, 3.4 * (1 - 0.6 * u), 31 * (1 - u ** 1.5), 30 * u)
        for i, part in enumerate(dusts):
            side = -1 if i % 2 == 0 else 1
            for start, x, z in ((IMPACT, 15.6, 0.2), (53, 10.3, 3.15)):
                if i // 2 == (0 if start == IMPACT else 1) and start <= f <= start + 9:
                    u = span(f, start, start + 9)
                    position = [side * (x + 2.5 * u), 1.6 + 3.2 * ease_out(u, 2), z]
                    part.billboard(f, position, eye, lerp(3.5, 13, ease_out(u, 2)), 24 * (1 - u) ** 1.3, 25 * u * side)
    return parts + sparks + dusts


def crest_frame(f):
    direction = travel(f)
    return add3(ball_path(f), kit.scale3(direction, 3.4)), kit.aim(direction), direction


def crest_effect(eyes):
    shield = Part("shield", "crest_shield", shield_mesh(), 30)
    halo = Part("halo", "crest_glow", square(16.0, GOLD_TINT), 31)
    aura = Part("aura", "crest_glow", square(1.0, GOLD_TINT), 32)
    rings = [Part(f"form{i}", "crest_ring", square(), 33 + i) for i in range(2)]
    glints = [Part(f"glint{i}", "crest_spark", square(), 35) for i in range(2)]
    shed = [Part(f"shed{i}", "crest_spark", square(1.0, GOLD_TINT), 36) for i in range(6)]
    grow_keys = [(RELEASE, 0.0), (RELEASE + 1, 0.85), (RELEASE + 2, 1.28), (RELEASE + 4, 0.94), (RELEASE + 6, 1.0)]
    grow = author.track(grow_keys, FRAMES, ease=lambda u: u)
    for f in range(FRAMES):
        eye = eyes[f]
        b = ball_path(f)
        if f >= IMPACT:
            hold = IMPACT <= f <= RELEASE
            aura.billboard(f, b, eye, (13 if hold else 10) + 1.4 * math.sin(f * 1.7), 22 if hold else 18)
        if f < RELEASE:
            continue
        position, rotation, direction = crest_frame(f)
        size = grow[f] * (1 + 0.025 * math.sin(f * 1.3))
        if size > 0:
            shield.show(f, position, rotation, size, 30)
            halo.show(f, sub3(position, kit.scale3(direction, 1.2)), rotation, size * (1 + 0.06 * math.sin(f * 0.9)), 15)
        for i, part in enumerate(rings):
            start = RELEASE + i
            if start <= f <= start + 4:
                u = span(f, start, start + 4)
                part.show(f, position, rotation, [lerp(4, 36 + 10 * i, ease_out(u, 2))] * 2 + [1.0], 31 * (1 - u))
        for i, part in enumerate(glints):
            twinkle = max(0.0, math.sin(f * 0.8 + i * 2.4)) ** 6
            corner = add3(position, kit.apply3([(-1 if i else 1) * 3.6 * size, 4.1 * size, 0.5], rotation))
            if f >= RELEASE + 3 and twinkle > 0.02:
                part.billboard(f, corner, eye, 6.5 * twinkle, 31, 40 * f)
        for i, part in enumerate(shed):
            age = (f - RELEASE + i) % 6
            born = f - age
            if born < RELEASE + 2:
                continue
            spawn_position, spawn_rotation, spawn_direction = crest_frame(born)
            a = math.radians(i * 60 + 15)
            rim = add3(spawn_position, kit.apply3([3.9 * math.cos(a), 4.3 * math.sin(a), 0.0], spawn_rotation))
            drift = kit.scale3(kit.unit(sub3(rim, spawn_position)), 0.8 * age)
            part.billboard(f, add3(rim, drift), eye, 2.6 * (1 - age / 6), 31 * (1 - age / 6))
    return [shield, halo, aura] + rings + glints + shed


STREAMS = [(0, 3.4, 15.0, 29), (math.pi * 0.5, 2.0, 9.0, 24), (math.pi * 1.5, 2.0, 9.0, 24)]
SEGMENTS = 12
TRAIL_LENGTH = 320.0


def trail_colour(i):
    if i < 4:
        return tuple(lerp(g, 1.0, i / 4) for g in GOLD_TINT)
    return tuple(lerp(1.0, c, span(i, 4, SEGMENTS)) for c in (0.9, 0.92, 0.98))


def path_points(f):
    """Ball positions from the release (the impact point) to now, as (distance behind the head, point)."""
    head = sub3(ball_path(f), kit.scale3(travel(f), 2.2))
    points, distance, previous = [(0.0, head)], 0.0, head
    tau = f - 0.25
    while tau > RELEASE and distance < TRAIL_LENGTH:
        p = ball_path(tau)
        distance += math.dist(p, previous)
        points.append((distance, p))
        previous = p
        tau -= 0.25
    if distance < TRAIL_LENGTH:
        distance += math.dist(HIT, previous)
        points.append((distance, list(HIT)))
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
    for f in range(RELEASE + 1, FRAMES):
        eye = eyes[f]
        points = path_points(f)
        length = points[-1][0]
        direction = travel(f)
        across = kit.unit(kit.cross([0.0, 1.0, 0.0], direction))
        lift = kit.cross(direction, across)
        appear = span(f, RELEASE, RELEASE + 2)

        def position(stream, d):
            phase, _, _, _ = STREAMS[stream]
            base = point_at(points, d)
            wave = 0.012 * d * math.sin(0.09 * d - 0.6 * f + stream * 2.1)
            if stream == 0:
                return add3(base, kit.scale3(across, wave + 0.2 * math.sqrt(d) * math.sin(0.05 * d + 0.3 * f)))
            radius = min(4.5, 0.6 + 0.045 * d)
            angle = phase + 0.08 * d + 0.35 * f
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
    eyes = [camera_at(f)[0] for f in range(FRAMES)]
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
                            ("01.nsbca", kit.camera_nsbca(rig_nodes, CUTS, camera_at, camera_roll)),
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
CUES = [(22, "land"), (WINDUP - 2, "swish"), (IMPACT, "strike"), (PULSES[0], "pulse"), (PULSES[1], "pulse"), (RELEASE, "release"),
        (RELEASE + 2, "crest"), (50, "rush"), (53, "land"), (CUTS[3][1] + 2, "rush")]


def sound_cues(cut):
    _, start, end = CUTS[cut]
    lines = []
    for frame, sound in CUES:
        if start <= frame < end:
            tick = round((frame - start) / SPEED)
            lines.append(f"        at_frame {tick} {{\n            play_se 2, {list(SOUNDS).index(sound) + 1} &\n        }}\n")
    return "".join(lines)


# ---------------------------------------------------------------- act script

def act_script(block=False):
    banner_y = 135 if block else 162
    tag_setup = ('    load_sprite 1, "mbv_c004"\n    set_sprite_pos 1, 256, 157\n    show_sprite 1, 1\n' if block else "")
    tag_in = "        at_frame 50 {\n            move_sprite 1, 48, 157, 10\n        }\n" if block else ""
    tag_out = "        at_frame 70 {\n            move_sprite 1, -160, 157, 20\n        }\n" if block else ""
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
            tick = round((IMPACT - CUTS[i][1]) / SPEED)
            extra = (f"        at_frame {tick} {{\n            set_effect_mode 0, 4 &\n"
                     '            play_effect_clip 0, "00", 1 &\n        }\n')
        if i == 2:
            body.append("            set_effect_mode 0, 0 &")
        if i == len(CUTS) - 1:
            extra = ("        at_frame 0 {\n            op_3077 3 &\n        }\n"
                     f"        at_frame 40 {{\n            move_sprite 0, -104, {banner_y}, 20\n        }}\n" + tag_out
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
