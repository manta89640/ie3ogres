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
WINDUP, IMPACT, PULSES, PUSH, RELEASE, LANDING = 31, 34, (37, 40), 42, 44, 56

BALL_START = [0.0, 31.0, 0.0]
HIT = [0.0, 10.0, 0.0]


# ---------------------------------------------------------------- ball

def flight_distance(t):
    """Distance travelled toward the goal t keyed frames after the release: a heavy start, then ever faster."""
    if t <= 0:
        return 0.0
    return 2.5 * ease_out(t / 2, 2) + 0.8 * t + 0.12 * t * t + 0.0032 * max(0.0, t - 20) ** 3


def ball_path(f):
    if f <= IMPACT:
        u = f / IMPACT
        drop = 0.55 * u + 0.45 * u * u
        return [0.0, lerp(BALL_START[1], HIT[1], drop), 0.0]
    if f <= RELEASE:
        return list(HIT)
    t = f - RELEASE
    z = flight_distance(t)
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


# Keys for Gouenji: screen-left, facing the camera, side-volleying with his inside (left) leg; the partner mirrors him.
# The hips coil away on the load and uncoil through the strike while the shoulders counter-rotate.
STANCE = {"waist": [6, 0, 0], "chest": [5, 0, 0], "head": [-16, 0, 0], "arm3L": [0, 0, 0], "arm3R": [0, 0, 0],
          "mant1": [0, 0, 0], "mant2": [0, 0, 0], **arms((74, 10, 30), (74, 10, 30))}
POSE_KEYS = [
    (0, {}),
    (10, {"head": [-22, 0, 4], **arms((72, 8, 32), (72, 8, 32))}),
    (22, {"waist": [8, 14, 10], "chest": [6, -8, 4], "head": [-14, -4, -8], **arms((60, 30, 45), (30, -6, 30))}),
    (WINDUP, {"waist": [10, 28, 22], "chest": [6, -16, 8], "head": [-8, -8, -16], **arms((55, 50, 55), (0, -10, 25))}),
    (IMPACT, {"waist": [0, -4, 36], "chest": [-4, 6, 12], "head": [6, 2, -28], **arms((40, -30, 25), (-30, 10, 12))}),
    (PUSH, {"waist": [-2, -6, 40], "chest": [-6, 8, 13], "head": [10, 2, -30], **arms((38, -34, 22), (-36, 10, 10))}),
    (RELEASE + 2, {"waist": [-4, -16, 42], "chest": [-6, 10, 13], "head": [2, 6, -24], **arms((36, -40, 20), (-42, 16, 10))}),
    (50, {"waist": [6, -10, 14], "chest": [3, 4, 6], "head": [-4, 2, -8], **arms((50, -10, 30), (20, 6, 25))}),
    (LANDING, {"waist": [14, -4, 2], "chest": [10, 0, 0], "head": [-8, 0, 0], **arms((56, 20, 45), (56, 20, 45))}),
    (62, {"waist": [2, 0, 0], "chest": [3, 0, 0], "head": [-4, 0, 0], **arms((76, 4, 28), (76, 6, 30))}),
    (68, {"waist": [2, 0, 0], "chest": [3, 0, 0], "head": [-4, 0, 0], **arms((78, 2, 24), (78, 4, 26))}),
]


def waist_drop(f):
    """Pelvis height change: settle onto the standing leg, rise through the strike, absorb the landing."""
    tremble = 0.08 * math.sin(f * 6.1) if IMPACT < f < RELEASE else 0.0
    return tremble + author.track([(0, -1.2), (12, -1.6), (22, -2.2), (WINDUP, -2.6), (IMPACT, -0.8), (PUSH, -0.6),
                                   (RELEASE + 2, -0.3), (50, -0.8), (LANDING, -3.0), (61, -1.4), (FRAMES, -1.1)], FRAMES)[f]


def outward(mirrored):
    """Sign of the kicker's side of the ball: Gouenji stands at -x (screen-left)."""
    return 1 if mirrored else -1


def body_rig(body_nodes):
    """Leg length and stance distance for one body type, so every body type's foot meets the ball."""
    t = {n["name"]: n["t"] for n in body_nodes}
    leg = -t["leg2L"][1] - t["leg3L"][1]
    return {"leg": leg, "x": 5.6 + 0.95 * leg}


def kicker_root(f, mirrored, rig):
    load = 0.6 * smooth(span(f, 14, WINDUP)) - 0.6 * smooth(span(f, RELEASE, LANDING))
    stride = 0.9 * smooth(span(f, 47, 54))
    return [outward(mirrored) * (rig["x"] + load), 0.0, stride]


def to_local(point, root_t, root_r):
    return kit.apply3(sub3(point, root_t), kit.transpose(root_r))


CONTACT = [3.1, HIT[1] + 0.4, -1.7]  # Gouenji's ankle at contact, mirrored for the partner: the ball's rear-side quarter


def swing_point(rig, mirrored, angle, radius, rise):
    """Ankle on a horizontal arc around the kicking hip; angle 0 points at the ball, positive swings behind."""
    out = outward(mirrored)
    hip = [out * (rig["x"] - 2.4), HIT[1] + 0.6, 0.0]
    a = math.radians(angle)
    return [hip[0] - out * radius * math.cos(a), hip[1] + rise, hip[2] - radius * math.sin(a)]


def contact_arc(rig):
    dx = rig["x"] - 2.4 - CONTACT[0]
    return math.degrees(math.atan2(-CONTACT[2], dx)), math.hypot(dx, CONTACT[2])


def kick_target(f, mirrored, rig):
    """World position of the inside ankle while that leg is off the ground, and the foot's pointing (0 = relaxed)."""
    out = outward(mirrored)
    contact_angle, reach = contact_arc(rig)
    reach = min(reach, rig["leg"] * 0.985)
    rest = [out * (rig["x"] - 2.2), 1.45, 0.2]
    chamber = swing_point(rig, mirrored, 52, 0.73 * rig["leg"], -2.4)
    if f <= 20 or f >= 52:
        return None, 0.0
    if f <= WINDUP:
        u = ease_out(span(f, 20, WINDUP), 2)
        lift = [0.0, 2.2 * math.sin(math.pi * u * 0.5), 0.0]
        return add3(lerp3(rest, chamber, u), lift), 20 * u
    if f <= IMPACT:
        u = span(f, WINDUP, IMPACT)
        angle = lerp(52, contact_angle, ease_in(u, 1.3))
        radius = lerp(0.73 * rig["leg"], reach, u ** 2.2)
        return swing_point(rig, mirrored, angle, radius, lerp(-2.4, HIT[1] + 0.4 - (HIT[1] + 0.6), ease_out(u, 2))), lerp(20, 64, u)
    if f <= RELEASE:
        tremble = 0.12 * math.sin(f * 5.7)
        push = 0.25 * smooth(span(f, PUSH, RELEASE))
        return [out * CONTACT[0], CONTACT[1] + tremble, CONTACT[2] + push], 64.0
    if f <= RELEASE + 3:
        u = ease_out(span(f, RELEASE, RELEASE + 3), 2)
        return swing_point(rig, mirrored, lerp(contact_angle, -42, u), lerp(reach, reach * 0.92, u), lerp(-0.2, 1.4, u)), 60.0
    through = swing_point(rig, mirrored, -42, reach * 0.92, 1.4)
    down = [out * (rig["x"] - 2.6), 1.45, 2.6]
    u = smooth(span(f, RELEASE + 3, 52))
    return add3(lerp3(through, down, u), [0.0, 1.5 * math.sin(math.pi * u), 0.0]), lerp(60, 10, u)


def plant_pivot(f, mirrored):
    """The standing foot turns out on the strike to let the hip open, and back as the body settles."""
    turn = 34 * smooth(span(f, WINDUP - 1, IMPACT)) * (1 - smooth(span(f, 50, LANDING + 4)))
    return kit.yaw(turn if mirrored else -turn)


def player_track(body_nodes, mirrored):
    """Joint tracks for one kicker; the partner is mirrored (left and right swapped)."""
    rig = body_rig(body_nodes)
    swap = {"L": "R", "R": "L"}

    def joint_name(name):
        if mirrored and name[-1] in swap and name[:-1] in ("arm1", "arm2", "arm3", "leg1", "leg2", "leg3"):
            return name[:-1] + swap[name[-1]]
        return name

    def mirror(e):
        return [e[0], -e[1], -e[2]] if mirrored else e

    current = dict(STANCE)
    keyed = []
    for frame, change in POSE_KEYS:
        current = dict(current, **change)
        keyed.append((frame, dict(current)))
    rotations = {}
    for name in STANCE:
        rotations[joint_name(name)] = [author.euler(mirror(v)) for v in kit.pose_track([(f, p[name]) for f, p in keyed], FRAMES)]
    joints = {}
    for node in body_nodes:
        name = node["name"]
        t, r = [node["t"]] * FRAMES, [node["r"]] * FRAMES
        if name == "root":
            t = [kicker_root(f, mirrored, rig) for f in range(FRAMES)]
            r = [kit.IDENTITY] * FRAMES
        elif name == "waist":
            x, y, z = node["t"]
            scale = (y - 3.6) / (12.48 - 3.6)
            t = [[x, y + waist_drop(f) * scale, z] for f in range(FRAMES)]
        if name in rotations:
            r = [author.mul3(m, node["r"]) for m in rotations[name]]
        joints[name] = {"t": t, "r": list(r)}

    kick = "R" if mirrored else "L"
    plant = "L" if mirrored else "R"
    width = abs(joints["leg1L"]["t"][0][0]) + 0.5
    inside = width if kick == "L" else -width
    inward = [-outward(mirrored), 0.0, 0.0]
    previous = None
    for f in range(FRAMES):
        root_t, root_r = joints["root"]["t"][f], joints["root"]["r"][f]
        kit.place_foot(joints, plant, f, [-inside * 1.35, 1.45, 0.2], foot_frame=plant_pivot(f, mirrored))
        target, point = kick_target(f, mirrored, rig)
        if target is None:
            landed = f >= 52
            kit.place_foot(joints, kick, f, [inside * 1.1, 1.45, 1.4 if landed else 0.2])
            previous = None
            continue
        local = to_local(target, root_t, root_r)
        kit.place_foot(joints, kick, f, local)
        _, shin = kit.leg_frames(joints, kick, f)
        down = kit.apply3([0.0, -1.0, 0.0], shin)
        motion = sub3(local, previous) if previous else [0.0, 0.0, 1.0]
        facing = add3(kit.scale3(kit.unit(motion), 0.6), [0.0, 0.0, 1.0]) if dot3(motion, motion) > 1e-4 else [0.0, 0.0, 1.0]
        if IMPACT <= f <= RELEASE:
            facing = add3([0.0, 0.0, 1.0], kit.scale3(inward, 0.5))
        kit.place_foot(joints, kick, f, local, foot_frame=kit.pointed_foot(down, facing, point))
        previous = local
    return [joints[node["name"]] for node in body_nodes]


def dot3(a, b):
    return sum(x * y for x, y in zip(a, b))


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
        wide = [1.0 - 3.0 * settle, 4.0 + 1.0 * settle, 84 - 10 * settle]
        target = lerp3(b, [0.2, 14.5 + 0.2 * (b[1] - 20), 0.0], reveal)
        return lerp3(close, wide, reveal), target
    if f < CUTS[1][2]:
        u = span(f, CUTS[1][1], CUTS[1][2])
        punch = ease_out(span(f, IMPACT - 1, IMPACT + 1), 2) - 0.7 * smooth(span(f, PUSH, RELEASE + 1))
        j = kit.shake(f, IMPACT, 1.3)
        angle = math.radians(-14 + 24 * smooth(span(f, IMPACT, RELEASE)) - 4 * (1 - smooth(span(f, CUTS[1][1], IMPACT))))
        radius = 72 - 18 * punch
        eye = [radius * math.sin(angle) + j[0], 4.0 + 1.5 * punch + j[1], radius * math.cos(angle) + j[2]]
        return eye, [0.0, 11.5 - 0.6 * punch + 0.3 * j[1], 0.0]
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
            for start, origin, forward in ((IMPACT, HIT, 0.0), (RELEASE, HIT, 34.0)):
                if start <= f <= start + 6:
                    u = span(f, start, start + 6)
                    a = math.radians(i * 45 + 22 * (start == RELEASE) + 9 * math.sin(i * 2.3))
                    reach = (24 + 6 * math.sin(i * 1.7)) * ease_out(u, 2.5)
                    offset = add3(kit.scale3(right, math.cos(a) * reach), kit.scale3(up, math.sin(a) * reach))
                    position = add3(add3(origin, offset), [0.0, 0.0, forward * ease_out(u, 2)])
                    part.billboard(f, position, eye, 3.4 * (1 - 0.6 * u), 31 * (1 - u ** 1.5), 30 * u)
        for i, part in enumerate(dusts):
            side = -1 if i % 2 == 0 else 1
            for start, x, z in ((IMPACT, 17.4, 0.3), (52, 11.6, 2.6)):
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
SOUNDS = {"swish": (95, 96), "strike": (91, 127), "pulse": (88, 104), "release": (89, 124), "crest": (86, 112),
          "rush": (86, 92), "land": (84, 100)}
CUES = [(WINDUP - 2, "swish"), (IMPACT, "strike"), (PULSES[0], "pulse"), (PULSES[1], "pulse"), (RELEASE, "release"),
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
    set_effect_mode 0, 4
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    play_effect_clip 0, "00", 1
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
