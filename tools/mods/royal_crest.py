#!/usr/bin/env python3
"""Mod recipe for ロイヤルクレスト (Royal Crest): late-game 3-player 山 shoot, evolution of ザ・クレスト.

6-cut high-speed choreography faithful to the design document (~5.5 s playback):
  00 (The Lift):   Solo Gouenji (L1) drives an explosive loft kick upward, imbuing the ball with blazing gold light (NO crest yet).
  01 (The Wait):   Ball arcs high on real gravity (G=142) while L2 & L3 blast into frame at full sprint and slam into coiled stances.
  02 (Rightmost):  Front-right hero angle on L3 — deep hip coil, tension beat, explosive inside-foot whip & impact!
  03 (Leftmost):   Front-left hero angle on L2 — deep hip coil, tension beat, explosive inside-foot whip & impact!
  04 (Centre/All): Symmetrical dead-center front shot — L1 rockets high & whips down-forward as all 3 boots slam simultaneously;
                   the ornate Royal Crest ERUPTS ONLY ON TRIPLE IMPACT -> 0.28 s blazing surge -> violent launch & heavy recoil!
  05 (Flight):     Rear-3/4 chase toward the goal — ball & 3D crest tear forward at 230+ u/s with thick, blazing streams of glowing
                   light roaring strictly back along the kick direction.
"""

import argparse
import math
import struct
import zlib

import hissatsu_kit as kit
import royal_crest_art as art
from hissatsu_kit import DATA, add3, sub3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 467
ACT = 109970
NAME = "ロイヤルクレスト"
DESCRIPTION = "[山/やま]\u3000ＴＰ６４\u3000[３人/さんにん]\nシュート[技/わざ]"
GOUENJI = 10
REPLACED = 195  # トライアングルＺ (keep ザ・クレスト in slot 466)

KF = 30
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


# Shared real physical gravity for ball loft & Gouenji's leap
G = 142.0
BALL_GROUND = [0.0, 2.2, 1.6]
BALL_PEAK_Y = 33.5
HIT = [0.0, 8.8, 4.6]

V_LOFT = math.sqrt(2.0 * G * (BALL_PEAK_Y - BALL_GROUND[1]))  # ~94.3 u/s
T_LIFT_STEP = 0.16
T_LIFT_PLANT = 0.34
T_LIFT_BACK = 0.42
T_LIFT_KICK = 0.54
T_LIFT_FOLLOW = 0.72
T_LIFT_RECOVER = 0.90

T_BALL_UP = V_LOFT / G  # ~0.664 s
T_BALL_DOWN = math.sqrt(2.0 * (BALL_PEAK_Y - HIT[1]) / G)  # ~0.590 s
T_BALL_APEX = T_LIFT_KICK + T_BALL_UP  # ~1.204 s
T_STRIKE = T_LIFT_KICK + T_BALL_UP + T_BALL_DOWN  # ~1.794 s (1.25 s crisp real gravity arc!)
T_RELEASE = T_STRIKE + 0.40  # ~2.194 s (0.40 s bombastic triple-impact power surge + double pulse!)

# Gouenji's explosive sky-leap for the center strike
T_TAKEOFF = T_STRIKE - 0.38  # ~1.414 s
T_AIR_COIL = T_STRIKE - 0.15  # ~1.644 s (0.15 s explosive downward whip!)
T_LAND = T_RELEASE + 0.38  # ~2.574 s

# Flankers (L2 left, L3 right) already planted in coiled ready stances -> weight shift -> deep coil -> full-extension whip!
T_FLANK_IN = 0.86
T_FLANK_STRIDE = 1.34
T_PLANT = 1.48
T_COCKED = 1.60
T_SWING = 1.64  # 0.154 s explosive cubic whip into T_STRIKE!

# 6 bombastic cuts (~5.0 s total playback): all 3 impact cuts spend 70%+ ON THE IMPACT itself!
CUT_TIMES = [
    ("00", 0.04, 0.86),                       # 0.82 s — Lift kick, imbuing ball with blazing gold light (NO crest!)
    ("01", 0.86, 1.62),                       # 0.76 s — Ball high in clear air; L2 & L3 blast in wide & plant!
    ("02", T_SWING, T_STRIKE + 0.33),         # 0.48 s — Rightmost (L3) whip -> CRUSHING ON-IMPACT HOLD!
    ("03", T_SWING, T_STRIKE + 0.33),         # 0.48 s — Leftmost (L2) whip -> CRUSHING ON-IMPACT HOLD!
    ("04", T_AIR_COIL - 0.06, T_LAND + 0.22), # 1.21 s — Centre (L1) + all 3 wide triangle -> SURGE -> DETONATION & HEAVY RECOIL!
    ("05", T_LAND + 0.22, 4.06),              # 1.27 s — Supersonic goal approach with blazing kick-aligned light streams!
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
CUT_MAP = {nn: (a, b) for nn, a, b in CUT_TIMES}
FRAMES = max(end for _, _, end in CUTS) + 2


# ---------------------------------------------------------------- ball

def drive(t):
    """Explosive compression push during the 0.40 s triple-kick power surge."""
    u = span(t, T_STRIKE, T_RELEASE)
    return 0.9 * ease_out(u * 4.0, 2.0) + 3.4 * (u ** 2.5)


def ball_path(t):
    if t <= T_LIFT_KICK:
        return list(BALL_GROUND)
    if t <= T_STRIKE:
        dt = t - T_LIFT_KICK
        y = BALL_GROUND[1] + V_LOFT * dt - 0.5 * G * dt * dt
        z = lerp(BALL_GROUND[2], HIT[2], ease_out(span(t, T_LIFT_KICK, T_BALL_APEX), 1.4))
        return [0.0, max(BALL_GROUND[1], y), z]
    if t <= T_RELEASE:
        u = span(t, T_STRIKE, T_RELEASE)
        trem = 0.14 * math.sin(t * 105.0)
        return [trem * 0.4, HIT[1] + 0.2 * u + trem, HIT[2] + drive(t)]
    # Supersonic late-game cannon drive straight toward goal (205 -> 295 u/s; ends ~z=445 right in front of net!)
    a = t - T_RELEASE
    y = HIT[1] + 0.2 + 2.0 * ease_out(a / 1.8, 1.8)
    z = HIT[2] + drive(T_RELEASE) + 195.0 * a + 28.0 * a * a
    return [0.0, y, z]


def ball_track():
    spin, scale, angle = [], [], 0.0
    for f in range(FRAMES):
        t = f / KF
        if T_LIFT_KICK <= t < T_STRIKE:
            angle -= 780.0 / KF
        elif T_STRIKE <= t < T_RELEASE:
            angle += 160.0 / KF
        elif t >= T_RELEASE:
            angle += 3000.0 / KF
        spin.append(author.euler([angle % 360.0, 0.0, 0.0]))
        if T_STRIKE <= t <= T_RELEASE:
            u = span(t, T_STRIKE, T_RELEASE)
            throb = 0.07 * pulse(t, T_STRIKE + 0.14, 0.03, 0.08)
            sq = 0.26 * ease_out(u * 4.5, 2.0) + throb
            scale.append([1.0 - 0.5 * sq, 1.0 + 0.42 * sq, 1.0 - sq])
        elif T_RELEASE < t <= T_RELEASE + 0.16:
            st = 0.38 * (1.0 - span(t, T_RELEASE, T_RELEASE + 0.16))
            scale.append([1.0 - 0.28 * st, 1.0 - 0.28 * st, 1.0 + st])
        else:
            scale.append([1.0, 1.0, 1.0])
    return [ball_path(f / KF) for f in range(FRAMES)], spin, scale


# ---------------------------------------------------------------- anatomical helpers & pole-vector leg IK

def arm(side, down, forward, elbow=24):
    """Strictly anatomical shoulder/elbow Euler helper (never dislocates or bends elbows backwards)."""
    down = max(8.0, min(68.0, down))
    forward = max(-38.0, min(64.0, forward))
    elbow = max(16.0, min(110.0, elbow))
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0.0, sign * forward, sign * down], f"arm2{side}": [0.0, sign * elbow, 0.0]}


def arms(inside, outside):
    return {**arm("L", *inside), **arm("R", *outside)}


def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    upper = -t["leg2L"][1]
    lower = -t["leg3L"][1]
    leg = upper + lower
    waist_y = t["waist"][1]
    hip_y = waist_y + t["leg1L"][1]
    hip_x = abs(t["leg1L"][0])
    arm_x = abs(t["arm1L"][0])
    scale = leg / 8.82
    # Wide exaggerated separation so inner kicking legs snap out nearly straight (full athletic extension) into the ball!
    extra_w = max(0.0, arm_x - 2.3) * 0.25
    flank_x = 2.2 + 0.96 * leg + hip_x + 1.2 * scale + extra_w
    return {
        "upper": upper, "lower": lower, "leg": leg, "scale": scale,
        "waist_y": waist_y, "hip_y": hip_y, "hip": hip_x, "x": flank_x,
    }


def safe_look_at(joints, f, target, max_pitch_up=26.0, max_pitch_down=24.0, max_yaw=40.0, weight=0.80):
    """Anatomically clamped neck look-at in chest-local frame — zero broken necks."""
    chest_world = author.mul3(author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f]), joints["root"]["r"][f])
    head = kit.world_point(joints, ["head", "chest", "waist", "root"], f)
    d_world = kit.unit(sub3(target, head))
    d = kit.apply3(d_world, kit.transpose(chest_world))
    yaw_deg = math.degrees(math.atan2(d[0], max(0.05, d[2]) if d[2] > -0.2 else d[2]))
    pitch_deg = -math.degrees(math.atan2(d[1], math.hypot(d[0], d[2])))
    yaw_deg = max(-max_yaw, min(max_yaw, yaw_deg))
    pitch_deg = max(-max_pitch_up, min(max_pitch_down, pitch_deg))
    want = author.euler([pitch_deg, yaw_deg, 0.0])
    return kit.blend_rotation(joints["head"]["r"][f], want, weight)


def solve_leg_ik(joints, side, f, target_root, pole_root, foot_frame_root=None,
                 air_foot_euler=None, air_weight=0.0):
    """Analytic pole-vector 2-bone leg IK in root space.
    Knee strictly flexes along local +X in [8 deg, 132 deg] toward `pole_root`, preventing sideways
    knee twists, hyperextension, and gimbal snaps even during 1,400 deg/s explosive kick whips."""
    waist = joints["waist"]
    thigh, shin, foot = (joints[part + side] for part in ("leg1", "leg2", "leg3"))
    hip = add3(kit.apply3(thigh["t"][f], waist["r"][f]), waist["t"][f])
    vec = sub3(target_root, hip)
    upper, lower = -shin["t"][f][1], -foot["t"][f][1]
    min_d = abs(upper - lower) + 0.45
    max_d = (upper + lower) * 0.992
    raw_d = math.sqrt(kit.dot(vec, vec))
    d = max(min_d, min(max_d, raw_d))
    direction = kit.scale3(vec, 1.0 / raw_d) if raw_d > 1e-5 else [0.0, -1.0, 0.0]

    pole = kit.unit(pole_root)
    proj = sub3(pole, kit.scale3(direction, kit.dot(pole, direction)))
    if kit.dot(proj, proj) < 0.04:
        alt = [0.0, 1.0, 0.2]
        proj = sub3(alt, kit.scale3(direction, kit.dot(alt, direction)))
    p_perp = kit.unit(proj)

    cos_a = max(-1.0, min(1.0, (upper * upper + d * d - lower * lower) / (2.0 * upper * d)))
    sin_a = math.sqrt(max(0.0, 1.0 - cos_a * cos_a))
    cos_b = max(-1.0, min(1.0, (upper * upper + lower * lower - d * d) / (2.0 * upper * lower)))
    flex = math.pi - math.acos(cos_b)
    flex = max(math.radians(8.0), min(math.radians(132.0), flex))

    t_dir = add3(kit.scale3(direction, cos_a), kit.scale3(p_perp, sin_a))
    y_axis = kit.scale3(t_dir, -1.0)
    z_raw = sub3(p_perp, kit.scale3(t_dir, kit.dot(p_perp, t_dir)))
    z_axis = kit.unit(z_raw)
    x_axis = kit.unit(kit.cross(y_axis, z_axis))
    z_axis = kit.cross(x_axis, y_axis)

    upper_rot = kit.basis(x_axis, y_axis, z_axis)
    knee_rot = author.euler([math.degrees(flex), 0.0, 0.0])
    hip_rot = author.mul3(upper_rot, kit.transpose(waist["r"][f]))
    shin_frame = author.mul3(knee_rot, upper_rot)

    ground_rot = (author.mul3(foot_frame_root, kit.transpose(shin_frame))
                  if foot_frame_root is not None else kit.transpose(shin_frame))
    if air_foot_euler is not None and air_weight > 0.0:
        air_rot = author.euler(air_foot_euler)
        foot_rot = air_rot if air_weight >= 1.0 else kit.blend_rotation(ground_rot, air_rot, air_weight)
    else:
        foot_rot = ground_rot

    thigh["r"][f] = hip_rot
    shin["r"][f] = knee_rot
    foot["r"][f] = foot_rot


def swing_point(hip, side, angle_deg, radius, rise):
    """Ankle on a smooth circular arc around kicking hip: angle=0 points inward at ball, + swings behind."""
    a = math.radians(angle_deg)
    return [hip[0] - side * radius * math.cos(a), hip[1] + rise, hip[2] - radius * math.sin(a)]


READY = {"waist": [12, 0, 0], "chest": [6, 0, 0], **arms((58, 14, 38), (58, 14, 38))}
RUN_LEAN = {"waist": [34, 0, 0], "chest": [12, 0, 0], **arms((44, 14, 92), (44, 14, 92))}
APPROACH = math.radians(52)


def run_direction(side):
    return [-side * math.sin(APPROACH), 0.0, math.cos(APPROACH)]


# ---------------------------------------------------------------- center player (L1: Gouenji / "3rd man")

CENTER_KEYS = [
    # Blistering run-in -> deep coil -> EXAGGERATED under-the-ball sky-loft kick -> high athletic follow-through!
    (0.00, {"waist": [22, 8, 0], "chest": [10, -8, 0], **arms((50, 30, 74), (50, -24, 74))}),
    (T_LIFT_STEP, {"waist": [20, -10, 0], "chest": [8, 10, 0], **arms((48, -22, 70), (48, 34, 70))}),
    (T_LIFT_PLANT, {"waist": [18, -30, -10], "chest": [6, 20, -4], **arms((32, 50, 50), (42, -36, 66))}),
    (T_LIFT_BACK, {"waist": [16, -38, -12], "chest": [6, 26, -6], **arms((22, 58, 42), (38, -38, 70))}),
    (T_LIFT_KICK, {"waist": [-10, 18, -8], "chest": [-6, -12, -4], **arms((40, -28, 52), (22, 56, 40))}),
    (T_LIFT_FOLLOW, {"waist": [-22, 32, -6], "chest": [-12, -18, -2], **arms((38, -36, 44), (16, 62, 32))}),
    # Locked-in athletic ready stance -> coiled spring-crouch (dead-square on the ball, zero side-to-side wobble!)
    (T_LIFT_RECOVER, {"waist": [14, 0, 0], "chest": [4, 0, 0], **arms((50, 22, 62), (50, 22, 62))}),
    (1.14, {"waist": [18, 0, 0], "chest": [6, 0, 0], **arms((48, -22, 74), (48, -22, 74))}),
    (T_TAKEOFF - 0.03, {"waist": [22, 0, 0], "chest": [6, 0, 0], **arms((44, -36, 80), (44, -36, 80))}),
    # EXPLOSIVE sky-leap & MASSIVE twisting aerial side-volley wind-up (root yaw opens -42 deg + waist -28 deg!)
    (T_TAKEOFF + 0.09, {"waist": [-8, -20, -10], "chest": [-4, 12, -4], **arms((30, 46, 46), (40, -30, 64))}),
    (T_AIR_COIL, {"waist": [-14, -28, -16], "chest": [-8, 18, -6], **arms((22, 54, 42), (34, -36, 68))}),
    # VIOLENT full-body sweeping whip across into top-center of ball at T_STRIKE!
    (T_STRIKE - 0.04, {"waist": [4, 6, -6], "chest": [2, -6, -2], **arms((40, 10, 48), (32, 24, 52))}),
    (T_STRIKE, {"waist": [14, 24, 6], "chest": [8, -14, 2], **arms((46, -32, 56), (26, 56, 44))}),
    (T_RELEASE, {"waist": [16, 28, 8], "chest": [10, -16, 4], **arms((46, -36, 58), (24, 60, 42))}),
    # Huge sweeping follow-through & VIOLENT Newton's-3rd-law blast-back + deep braced skid landing!
    (T_RELEASE + 0.14, {"waist": [-14, 34, 8], "chest": [-8, -18, 4], **arms((30, -36, 44), (24, 56, 38))}),
    (T_LAND - 0.04, {"waist": [12, 14, 2], "chest": [8, -6, 0], **arms((36, 32, 56), (36, -28, 56))}),
    (T_LAND + 0.10, {"waist": [36, 4, 0], "chest": [20, -2, 0], **arms((38, 44, 68), (38, -32, 68))}),
    (T_LAND + 0.34, {"waist": [22, 2, 0], "chest": [12, 0, 0], **arms((52, 20, 52), (52, -14, 52))}),
    (CUT_TIMES[-1][2], {"waist": [18, 2, 0], "chest": [10, 0, 0], **arms((56, 16, 46), (56, -10, 46))}),
]


def center_waist_offset(t):
    keys = [
        (0.00, -1.2), (T_LIFT_STEP, -1.6), (T_LIFT_PLANT, -2.5), (T_LIFT_KICK, -1.2), (T_LIFT_FOLLOW, -0.4),
        (T_LIFT_RECOVER, -2.0), (1.14, -3.4), (T_TAKEOFF - 0.08, -4.2),
        (T_TAKEOFF + 0.16, -0.2), (T_AIR_COIL, 0.0), (T_STRIKE, -0.2), (T_RELEASE, -0.4),
        (T_LAND - 0.04, -1.6), (T_LAND + 0.10, -4.8), (T_LAND + 0.34, -2.2), (CUT_TIMES[-1][2], -1.8),
    ]
    return author.track([(k(a), v) for a, v in keys], FRAMES)[min(FRAMES - 1, k(t))]


def center_jump_y(t, rig):
    """Higher, more dramatic vertical leap separating L1 cleanly above the crest & flankers with full leg extension."""
    peak_y = max(7.8, (HIT[1] + 2.0 + 0.80 * rig["leg"]) - rig["hip_y"])
    if t <= T_TAKEOFF or t >= T_LAND:
        return 0.0
    if t < T_STRIKE:
        u = span(t, T_TAKEOFF, T_STRIKE)
        return peak_y * (1.0 - (1.0 - u) ** 2.2)
    if t <= T_RELEASE:
        u = span(t, T_STRIKE, T_RELEASE)
        return peak_y * (1.0 + 0.04 * math.sin(math.pi * u))
    u = span(t, T_RELEASE, T_LAND)
    return peak_y * max(0.0, 1.0 - u ** 2.2)


def center_root_pos(t, rig):
    s = rig["scale"]
    x_lift = 1.6 * s
    z_lift = BALL_GROUND[2] - 0.62 * rig["leg"]
    z_crouch = -6.0 * s
    z_strike = HIT[2] - 0.50 * rig["leg"] - 1.1
    x_strike = 1.5 * s

    if t <= T_LIFT_PLANT:
        u = ease_out(span(t, 0.0, T_LIFT_PLANT), 1.4)
        return [x_lift, 0.0, lerp(-14.0 * s, z_lift, u)]
    if t <= T_LIFT_RECOVER:
        return [x_lift, 0.0, z_lift]
    if t <= T_TAKEOFF:
        u = smooth(span(t, T_LIFT_RECOVER, T_TAKEOFF - 0.12))
        return [lerp(x_lift, x_strike, u), 0.0, lerp(z_lift, z_crouch, u)]
    if t <= T_STRIKE:
        u = ease_out(span(t, T_TAKEOFF, T_STRIKE), 1.5)
        return [x_strike, center_jump_y(t, rig), lerp(z_crouch, z_strike, u)]
    if t <= T_RELEASE:
        return [x_strike, center_jump_y(t, rig), z_strike + 0.72 * drive(t)]
    # Heavy Newton's-3rd-law aerial blast-back + deep braced turf skid on landing!
    air_u = span(t, T_RELEASE, T_LAND)
    skid_u = ease_out(span(t, T_LAND, T_LAND + 0.30), 2.1)
    z0 = z_strike + 0.72 * drive(T_RELEASE)
    z = z0 - 11.2 * s * ease_out(air_u, 1.35) - 5.2 * s * skid_u
    return [x_strike, center_jump_y(t, rig), z]


def center_root_yaw(t):
    """Turn whole body open (-42 deg) on aerial ascent for a massive visible side-volley swing, then whip through (+14 deg)!"""
    if t <= T_TAKEOFF:
        return 0.0
    if t <= T_AIR_COIL:
        return -42.0 * ease_out(span(t, T_TAKEOFF, T_AIR_COIL), 1.6)
    if t <= T_STRIKE:
        return lerp(-42.0, 14.0, ease_in(span(t, T_AIR_COIL, T_STRIKE), 2.1))
    if t <= T_RELEASE:
        return lerp(14.0, 18.0, smooth(span(t, T_STRIKE, T_RELEASE)))
    if t <= T_RELEASE + 0.16:
        return lerp(18.0, 26.0, ease_out(span(t, T_RELEASE, T_RELEASE + 0.16), 1.8))
    if t <= T_LAND:
        return lerp(26.0, 0.0, smooth(span(t, T_RELEASE + 0.16, T_LAND)))
    return 0.0


def center_track(body_nodes):
    """100% continuous pole-vector IK for both legs — explosive athletic speed with zero teleports/breaks."""
    rig = body_rig(body_nodes)
    s, leg = rig["scale"], rig["leg"]

    current, keyed = dict(READY), []
    for sec, chg in CENTER_KEYS:
        current = dict(current, **chg)
        keyed.append((k(sec), dict(current)))
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keyed], FRAMES) for name in READY}

    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)], "r": [n["r"]] * FRAMES} for n in body_nodes}
    base_r = {n["name"]: n["r"] for n in body_nodes}
    for name, values in euler.items():
        joints[name]["r"] = [author.mul3(author.euler(v), base_r[name]) for v in values]

    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = center_root_pos(t, rig)
        joints["root"]["r"][f] = kit.yaw(center_root_yaw(t))
        w = joints["waist"]
        w["t"][f] = [0.0, w["t"][f][1] + center_waist_offset(t) * s, 0.0]

    def hip_world(side, f):
        off = add3(kit.apply3(joints["leg1" + side]["t"][f], joints["waist"]["r"][f]), joints["waist"]["t"][f])
        return add3(joints["root"]["t"][f], kit.apply3(off, joints["root"]["r"][f]))

    z_lift = BALL_GROUND[2] - 0.62 * leg
    lift_plant_L = [3.4 * s, 1.45, z_lift + 0.6 * s]
    lift_plant_R_end = [0.2 * s, 1.45, z_lift - 0.6 * s]
    crouch_L = [3.2 * s, 1.45, -4.6 * s]
    crouch_R = [-0.4 * s, 1.45, -5.8 * s]

    for f in range(FRAMES):
        t = f / KF
        root_t, root_r = joints["root"]["t"][f], joints["root"]["r"][f]
        hip_L = hip_world("L", f)
        hip_R = hip_world("R", f)

        def local(pt):
            return kit.apply3(sub3(pt, root_t), kit.transpose(root_r))

        # ---- LEFT LEG (fast run plant -> coiled spring crouch -> crisp mid-air tuck -> hard recoil landing)
        l_air = 0.0
        l_air_euler = [14.0, 0.0, 0.0]
        l_pole = [0.12, 0.16, 1.0]
        if t < T_LIFT_PLANT:
            u = span(t, 0.0, T_LIFT_PLANT)
            p_L = add3(lerp3([3.2 * s, 1.45, -13.0 * s], lift_plant_L, smooth(u)),
                       [0.0, 3.0 * s * math.sin(math.pi * u), 0.0])
            l_air = math.sin(math.pi * u) * 0.55
        elif t <= T_LIFT_RECOVER:
            p_L = lift_plant_L
        elif t <= T_TAKEOFF:
            u = smooth(span(t, T_LIFT_RECOVER, T_TAKEOFF - 0.16))
            p_L = add3(lerp3(lift_plant_L, crouch_L, u), [0.0, 1.8 * s * math.sin(math.pi * u), 0.0])
        elif t < T_LAND:
            tuck = [hip_L[0] + 0.5 * s, hip_L[1] - 0.54 * leg, hip_L[2] + 0.14 * leg]
            land_L = [root_t[0] + 1.8 * s, 1.45, root_t[2] + 0.9 * s]
            if t < T_TAKEOFF + 0.18:
                u = ease_out(span(t, T_TAKEOFF, T_TAKEOFF + 0.18), 1.8)
                p_L = lerp3(crouch_L, tuck, u)
                l_air = smooth(span(t, T_TAKEOFF, T_TAKEOFF + 0.10))
            elif t <= T_RELEASE + 0.10:
                p_L = tuck
                l_air = 1.0
            else:
                u = smooth(span(t, T_RELEASE + 0.10, T_LAND))
                p_L = lerp3(tuck, land_L, u)
                l_air = 1.0 - smooth(span(t, T_LAND - 0.08, T_LAND))
            l_air_euler = [26.0, 6.0, 0.0]
        else:
            p_L = [root_t[0] + 1.8 * s, 1.45, root_t[2] + 0.9 * s]

        solve_leg_ik(joints, "L", f, local(p_L), l_pole, foot_frame_root=kit.IDENTITY,
                     air_foot_euler=l_air_euler, air_weight=l_air)

        # ---- RIGHT LEG (fast approach -> deep coiled backswing -> EXPLOSIVE scoop whip ->
        #                 coiled crouch -> HIGH aerial backswing -> EXPLOSIVE 1,200 deg/s volley -> heavy landing!)
        r_air = 0.0
        r_air_euler = [12.0, -8.0, 0.0]
        r_pole = [-0.14, 0.20, 1.0]
        if t < T_LIFT_STEP:
            u = span(t, 0.0, T_LIFT_STEP)
            p_R = add3(lerp3([-0.2 * s, 1.45, -11.2 * s], [0.0, 1.45, -6.4 * s], smooth(u)),
                       [0.0, 2.4 * s * math.sin(math.pi * u), 0.0])
            r_air = math.sin(math.pi * u) * 0.45
        elif t < T_LIFT_BACK:
            u = smooth(span(t, T_LIFT_STEP, T_LIFT_BACK))
            back_pt = [hip_R[0] - 0.35 * s, hip_R[1] - 0.36 * leg, hip_R[2] - 0.74 * leg]
            p_R = lerp3([0.0, 1.45, -6.4 * s], back_pt, u)
            r_air = smooth(span(t, T_LIFT_STEP, T_LIFT_STEP + 0.14))
            r_air_euler = [lerp(8.0, 28.0, u), lerp(0.0, -6.0, u), 0.0]
            r_pole = [-0.10, lerp(0.18, -0.42, u), 0.90]
        elif t <= T_LIFT_KICK:
            # Explosive 0.12 s cubic whip DIGGING LOW UNDER the bottom-back of the ball so instep scoops cleanly into it!
            u = ease_in(span(t, T_LIFT_BACK, T_LIFT_KICK), 2.15)
            back_pt = [hip_R[0] - 0.35 * s, hip_R[1] - 0.36 * leg, hip_R[2] - 0.74 * leg]
            kick_pt = [0.0, 1.85, BALL_GROUND[2] - 1.30]
            p_R = lerp3(back_pt, kick_pt, u)
            p_R[1] -= 0.7 * s * math.sin(math.pi * u)
            r_air = 1.0
            r_air_euler = [lerp(28.0, -16.0, u), lerp(-6.0, -10.0, u), 0.0]
            r_pole = [-0.14, lerp(-0.42, 0.30, smooth(u)), 0.90]
        elif t <= T_LIFT_FOLLOW:
            # HUGE exaggerated skyward follow-through synchronized with ball launch vector (never overtakes the ball)!
            u = ease_out(span(t, T_LIFT_KICK, T_LIFT_FOLLOW), 1.55)
            kick_pt = [0.0, 1.85, BALL_GROUND[2] - 1.30]
            follow_pt = [0.2 * s, hip_R[1] + 0.36 * leg, hip_R[2] + 0.72 * leg]
            p_R = lerp3(kick_pt, follow_pt, u)
            r_air = 1.0
            r_air_euler = [lerp(-16.0, 20.0, u), -8.0, 0.0]
            r_pole = [-0.14, 0.65, 0.76]
        elif t <= T_LIFT_RECOVER:
            u = smooth(span(t, T_LIFT_FOLLOW, T_LIFT_RECOVER))
            follow_pt = [0.2 * s, hip_R[1] + 0.36 * leg, hip_R[2] + 0.72 * leg]
            p_R = lerp3(follow_pt, lift_plant_R_end, u)
            r_air = 1.0 - smooth(span(t, T_LIFT_RECOVER - 0.08, T_LIFT_RECOVER))
            r_air_euler = [10.0, -8.0, 0.0]
            r_pole = [-0.14, lerp(0.65, 0.20, u), 0.90]
        elif t <= T_TAKEOFF:
            u = smooth(span(t, T_LIFT_RECOVER, T_TAKEOFF - 0.16))
            p_R = add3(lerp3(lift_plant_R_end, crouch_R, u), [0.0, 1.6 * s * math.sin(math.pi * u), 0.0])
        elif t <= T_AIR_COIL:
            # HUGE sweeping side-volley chamber: right leg cocked WIDE out to his right-back & high!
            u = smooth(span(t, T_TAKEOFF, T_AIR_COIL))
            chamber = [hip_R[0] - 0.56 * leg, hip_R[1] - 0.18 * leg, hip_R[2] - 0.44 * leg]
            p_R = lerp3(crouch_R, chamber, u)
            r_air = smooth(span(t, T_TAKEOFF, T_TAKEOFF + 0.10))
            r_air_euler = [lerp(10.0, 32.0, u), -12.0, 0.0]
            r_pole = [-0.26, lerp(0.18, -0.30, u), 0.90]
        elif t <= T_STRIKE:
            # MASSIVE 130-deg sweeping aerial whip across & down into top-back of ball!
            u = ease_in(span(t, T_AIR_COIL, T_STRIKE), 2.10)
            chamber = [hip_R[0] - 0.56 * leg, hip_R[1] - 0.18 * leg, hip_R[2] - 0.44 * leg]
            strike_pt = [0.0, HIT[1] + 1.9, HIT[2] - 1.25]
            p_R = lerp3(chamber, strike_pt, u)
            # Wide sweeping outer-to-inner arc so the full kick swing reads huge across the front camera!
            p_R[0] -= 0.34 * leg * math.sin(math.pi * u)
            p_R[1] -= 0.18 * leg * math.sin(math.pi * u)
            r_air = 1.0
            r_air_euler = [lerp(32.0, 32.0, u), lerp(-12.0, -22.0, u), 0.0]
            r_pole = [-0.28, lerp(-0.30, 0.36, smooth(u)), 0.88]
        elif t <= T_RELEASE:
            trem = 0.10 * math.sin(t * 98.0)
            p_R = [0.0, HIT[1] + 1.9 + 0.15 * span(t, T_STRIKE, T_RELEASE) + trem, HIT[2] - 1.25 + drive(t)]
            r_air = 1.0
            r_air_euler = [32.0, -22.0, 0.0]
            r_pole = [-0.28, 0.36, 0.88]
        elif t <= T_RELEASE + 0.16:
            # Massive cross-body follow-through whipping leg all the way across to his left-forward!
            u = ease_out(span(t, T_RELEASE, T_RELEASE + 0.16), 2.1)
            rel_pt = [0.0, HIT[1] + 2.05, HIT[2] - 1.25 + drive(T_RELEASE)]
            ft_pt = [hip_R[0] + 0.50 * leg, hip_R[1] - 0.58 * leg, hip_R[2] + 0.54 * leg]
            p_R = lerp3(rel_pt, ft_pt, u)
            r_air = 1.0
            r_air_euler = [lerp(32.0, 16.0, u), lerp(-22.0, -8.0, u), 0.0]
            r_pole = [-0.12, 0.30, 0.94]
        elif t < T_LAND:
            u = smooth(span(t, T_RELEASE + 0.16, T_LAND))
            ft_pt = [hip_R[0] + 0.50 * leg, hip_R[1] - 0.58 * leg, hip_R[2] + 0.54 * leg]
            land_R = [root_t[0] - 1.8 * s, 1.45, root_t[2] - 0.9 * s]
            p_R = lerp3(ft_pt, land_R, u)
            r_air = 1.0 - smooth(span(t, T_LAND - 0.08, T_LAND))
            r_air_euler = [12.0, -6.0, 0.0]
        else:
            p_R = [root_t[0] - 1.8 * s, 1.45, root_t[2] - 0.9 * s]

        solve_leg_ik(joints, "R", f, local(p_R), r_pole, foot_frame_root=kit.IDENTITY,
                     air_foot_euler=r_air_euler, air_weight=r_air)

    for f in range(FRAMES):
        t = f / KF
        if t < T_RELEASE + 0.45:
            b = ball_path(min(t, T_RELEASE + 0.22))
            # During the Cut 01 wait & spring-crouch, lock gaze straight ahead & up at the ball (no side-to-side drift!)
            lock_in = smooth(span(t, T_LIFT_FOLLOW, T_LIFT_RECOVER)) * (1.0 - smooth(span(t, T_TAKEOFF - 0.04, T_TAKEOFF + 0.08)))
            gaze = [lerp(b[0], joints["root"]["t"][f][0], lock_in), b[1], b[2] + 6.0 * lock_in]
        else:
            gaze = [0.0, 11.0, 180.0]
        joints["head"]["r"][f] = safe_look_at(joints, f, gaze, max_pitch_up=28.0, max_yaw=42.0, weight=0.92)
    return [joints[n["name"]] for n in body_nodes]


# ---------------------------------------------------------------- flankers (L2 left, L3 right: players from ザ・クレスト)

FLANK_KEYS = [
    # Already planted & locked-in ready stance -> deep coil -> FULLY OUTSTRETCHED inside-foot blast -> heavy recoil!
    # Outward waist/chest Z tilt (+32 / +10 on L2, mirrored on L3) stretches the inner leg long for maximum power!
    (T_FLANK_IN, {"waist": [18, 10, 6], "chest": [8, -6, 2], **arms((54, -8, 60), (50, 14, 58))}),
    (T_FLANK_STRIDE, {"waist": [20, 18, 12], "chest": [8, -10, 4], **arms((46, -24, 62), (40, 24, 54))}),
    (T_PLANT, {"waist": [16, 28, 20], "chest": [8, -16, 6], **arms((40, -30, 58), (26, 32, 42))}),
    (T_COCKED, {"waist": [12, 36, 26], "chest": [6, -22, 10], **arms((36, -36, 54), (16, 28, 34))}),
    (T_SWING, {"waist": [12, 38, 28], "chest": [6, -24, 10], **arms((34, -38, 52), (14, 26, 32))}),
    (T_STRIKE - 0.04, {"waist": [0, 4, 30], "chest": [0, -4, 10], **arms((42, 8, 38), (18, -8, 30))}),
    (T_STRIKE, {"waist": [-8, -20, 32], "chest": [-4, 14, 10], **arms((38, 46, 30), (16, -32, 26))}),
    (T_RELEASE, {"waist": [-10, -24, 34], "chest": [-6, 16, 10], **arms((36, 50, 28), (16, -36, 26))}),
    (T_RELEASE + 0.14, {"waist": [-14, -40, 28], "chest": [-8, 22, 8], **arms((26, 60, 30), (20, -36, 30))}),
    (T_LAND, {"waist": [34, -22, 10], "chest": [18, 10, 4], **arms((38, 42, 62), (38, -28, 60))}),
    (T_LAND + 0.16, {"waist": [38, -14, 4], "chest": [22, 6, 2], **arms((40, 46, 66), (40, -26, 64))}),
    (T_LAND + 0.34, {"waist": [20, -10, 2], "chest": [10, 4, 0], **arms((54, 22, 48), (52, -12, 48))}),
    (CUT_TIMES[-1][2], {"waist": [16, -8, 0], "chest": [8, 2, 0], **arms((58, 16, 42), (56, -8, 42))}),
]


def flank_waist_offset(t):
    keys = [
        (0.0, -1.8), (T_FLANK_IN, -2.0), (T_FLANK_STRIDE, -2.4),
        (T_PLANT, -2.9), (T_COCKED, -3.0), (T_SWING, -3.0),
        (T_STRIKE, -0.8), (T_RELEASE, -0.5), (T_RELEASE + 0.14, -0.4),
        (T_LAND, -4.0), (T_LAND + 0.16, -4.4), (T_LAND + 0.34, -2.0), (CUT_TIMES[-1][2], -1.6),
    ]
    trem = 0.08 * math.sin(t * 102.0) if T_STRIKE < t < T_RELEASE else 0.0
    return author.track([(k(a), v) for a, v in keys], FRAMES)[min(FRAMES - 1, k(t))] + trem


def flank_root_pos(f, side, rig):
    """Hidden through Cut 00 (<= CUTS[0][2]); already planted in ready stance on Cut 01, coils wide & blasts outstretched!"""
    if f <= CUTS[0][2]:
        return [side * 220.0, -400.0, 400.0]
    t = f / KF
    s = rig["scale"]
    plant = [side * rig["x"], 0.0, HIT[2] - 1.0]
    # Subtle athletic weight-shift outward onto the plant foot as they coil, then controlled lunge keeping inner leg outstretched!
    shift_out = side * 0.65 * s * smooth(span(t, T_FLANK_IN + 0.10, T_PLANT)) * (1.0 - smooth(span(t, T_SWING, T_STRIKE)))
    lunge_in = -side * 0.55 * s * ease_in(span(t, T_SWING, T_STRIKE), 1.6)
    pos = [plant[0] + shift_out + lunge_in, 0.0, plant[2]]
    if t > T_STRIKE:
        fwd = 1.4 * s * smooth(span(t, T_STRIKE, T_RELEASE))
        # Massive blast-back recoil skid outward & backward after the triple detonation!
        rec = ease_out(span(t, T_RELEASE, T_LAND + 0.20), 1.9)
        pos = add3(pos, [side * 9.2 * rec * s, 0.0, fwd - 12.2 * rec * s])
    return pos


def flank_root_yaw(t, side):
    # Locked-in ready stance facing inward-forward -> opens slightly into coil -> snaps through impact!
    coil = smooth(span(t, T_FLANK_STRIDE, T_COCKED)) * (1.0 - ease_in(span(t, T_SWING, T_STRIKE), 1.8))
    return -side * (14.0 + 10.0 * coil)


def flank_track(body_nodes, mirrored):
    side = 1 if mirrored else -1
    kick, plant = ("R", "L") if mirrored else ("L", "R")
    rig = body_rig(body_nodes)
    s, leg = rig["scale"], rig["leg"]
    swap = {"L": "R", "R": "L"}

    def joint_name(name):
        return name[:-1] + swap[name[-1]] if mirrored and name[:-1] in ("arm1", "arm2", "arm3") else name

    def mirror(e):
        return [e[0], -e[1], -e[2]] if mirrored else e

    current, keyed = dict(READY), []
    for sec, chg in FLANK_KEYS:
        current = dict(current, **chg)
        keyed.append((k(sec), dict(current)))
    keyed[:0] = [(0, dict(keyed[0][1]))]
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keyed], FRAMES) for name in READY}

    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)], "r": [n["r"]] * FRAMES} for n in body_nodes}
    for name, values in euler.items():
        target = joint_name(name)
        node_r = next(n["r"] for n in body_nodes if n["name"] == target)
        joints[target]["r"] = [author.mul3(author.euler(mirror(v)), node_r) for v in values]

    plant_spot = [side * (rig["x"] + rig["hip"] + 1.15 * s), 1.45, HIT[2] - 1.1]
    ready_kick_spot = [side * (rig["x"] - rig["hip"] - 1.05 * s), 1.45, HIT[2] - 0.5]
    land_spot = [side * (rig["x"] - 1.25 * s), 1.45, HIT[2] + 0.5]

    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = flank_root_pos(f, side, rig)
        joints["root"]["r"][f] = kit.yaw(flank_root_yaw(t, side))
        w = joints["waist"]
        w["t"][f] = [0.0, w["t"][f][1] + flank_waist_offset(t) * s, 0.0]

    def hip_world(f):
        offset = add3(kit.apply3(joints["leg1" + kick]["t"][f], joints["waist"]["r"][f]), joints["waist"]["t"][f])
        return add3(joints["root"]["t"][f], kit.apply3(offset, joints["root"]["r"][f]))

    hip_c = hip_world(k(T_STRIKE))
    contact = [side * 2.0, HIT[1], HIT[2] - 0.4]
    dx = abs(hip_c[0] - contact[0])
    reach = min(math.hypot(dx, contact[2] - hip_c[2]), leg * 0.985)
    contact_angle = math.degrees(math.atan2(hip_c[2] - contact[2], dx))

    for f in range(FRAMES):
        t = f / KF
        if f <= CUTS[0][2]:
            continue
        root_t, root_r = joints["root"]["t"][f], joints["root"]["r"][f]

        def local(pt):
            return kit.apply3(sub3(pt, root_t), kit.transpose(root_r))

        # ---- SUPPORT (OUTSIDE) FOOT — planted rock-solid from ready stance through strike, then skids back on recoil!
        plant_pole = [side * 0.14, 0.22, 1.0]
        rec = ease_out(span(t, T_RELEASE, T_LAND + 0.20), 1.9)
        skid_plant = add3(plant_spot, [side * 9.2 * rec * s, 0.0, -12.2 * rec * s])
        pivot = 28.0 * smooth(span(t, T_PLANT, T_STRIKE)) * (1.0 - 0.35 * rec)
        toes = 14.0 * smooth(span(t, T_STRIKE, T_STRIKE + 0.08)) * (1.0 - smooth(span(t, T_RELEASE, T_LAND)))
        rise = 0.45 * s * toes / 14.0
        roll_edge = side * (14.0 * smooth(span(t, T_PLANT, T_STRIKE)) * (1.0 - rec) + 8.0 * rec)
        foot_frame = author.mul3(author.euler([toes, side * pivot, roll_edge]), kit.transpose(root_r))
        solve_leg_ik(joints, plant, f, local(add3(skid_plant, [0.0, rise, 0.0])), plant_pole,
                     foot_frame_root=foot_frame)

        # ---- KICKING (INSIDE) FOOT: coiled ready stance -> deep chamber -> tension beat -> FULLY OUTSTRETCHED blast!
        hip = hip_world(f)
        rec_k = ease_out(span(t, T_RELEASE, T_LAND + 0.20), 1.9)
        skid_land = add3(land_spot, [side * 9.2 * rec_k * s, 0.0, -12.2 * rec_k * s])
        k_air = 0.0
        k_euler = [18.0, -side * 16.0, 0.0]

        if t < T_FLANK_STRIDE:
            foot_frame = author.mul3(author.euler([0.0, -side * 12.0, 0.0]), kit.transpose(root_r))
            solve_leg_ik(joints, kick, f, local(ready_kick_spot), [-side * 0.12, 0.22, 1.0],
                         foot_frame_root=foot_frame)
            continue
        elif t <= T_COCKED:
            u = ease_out(span(t, T_FLANK_STRIDE, T_COCKED), 1.7)
            cocked = swing_point(hip, side, 102.0, 0.56 * leg, -0.22 * leg)
            target = lerp3(ready_kick_spot, cocked, u)
            k_air = smooth(span(t, T_FLANK_STRIDE, T_FLANK_STRIDE + 0.14))
            k_euler = [lerp(12.0, 26.0, u), -side * lerp(8.0, 16.0, u), 0.0]
            kick_pole = [-side * lerp(0.12, 0.20, u), lerp(0.22, -0.32, u), 0.90]
            foot_frame = author.mul3(author.euler([0.0, -side * 14.0, 0.0]), kit.transpose(root_r))
        elif t <= T_SWING:
            # Razor-sharp coiled tension beat storing maximum whip torque!
            u = smooth(span(t, T_COCKED, T_SWING))
            target = swing_point(hip, side, lerp(102.0, 108.0, u), 0.56 * leg, lerp(-0.22 * leg, -0.18 * leg, u))
            k_air = 1.0
            k_euler = [26.0, -side * 16.0, 0.0]
            kick_pole = [-side * 0.20, -0.32, 0.90]
            foot_frame = author.mul3(author.euler([0.0, -side * 14.0, 0.0]), kit.transpose(root_r))
        elif t <= T_STRIKE:
            # EXPLOSIVE 0.154 s whip snapping inner leg out to FULL EXTENSION into the side of the ball!
            u = span(t, T_SWING, T_STRIKE)
            angle = lerp(108.0, contact_angle, ease_in(u, 1.85))
            radius = lerp(0.56 * leg, reach, ease_in(u, 1.65))
            rise = lerp(-0.18 * leg, HIT[1] - hip[1], smooth(u))
            target = swing_point(hip, side, angle, radius, rise)
            k_air = 1.0
            k_euler = [lerp(26.0, 22.0, u), -side * lerp(16.0, 22.0, u), 0.0]
            kick_pole = [-side * lerp(0.20, 0.34, u), lerp(-0.26, 0.44, u), 0.88]
            foot_frame = author.mul3(author.euler([0.0, -side * 14.0, 0.0]), kit.transpose(root_r))
        elif t <= T_RELEASE:
            trem = 0.10 * math.sin(t * 96.0)
            target = [side * (2.0 - 0.15 * span(t, T_STRIKE, T_RELEASE)),
                      HIT[1] + 0.2 * span(t, T_STRIKE, T_RELEASE) + trem,
                      HIT[2] - 0.4 + drive(t)]
            k_air = 1.0
            k_euler = [22.0, -side * 22.0, 0.0]
            kick_pole = [-side * 0.30, 0.52, 0.82]
            foot_frame = author.mul3(author.euler([0.0, -side * 14.0, 0.0]), kit.transpose(root_r))
        elif t <= T_RELEASE + 0.16:
            # Violent follow-through whipping hard across & forward!
            u = ease_out(span(t, T_RELEASE, T_RELEASE + 0.16), 2.1)
            rel_start = [side * 1.9, HIT[1] + 0.2, HIT[2] - 0.5 + drive(T_RELEASE)]
            ft_end = swing_point(hip, side, -48.0, reach * 0.88, -0.18 * leg)
            target = lerp3(rel_start, ft_end, u)
            k_air = 1.0
            k_euler = [lerp(22.0, 14.0, u), -side * lerp(22.0, 10.0, u), 0.0]
            kick_pole = [-side * 0.24, 0.58, 0.78]
            foot_frame = author.mul3(author.euler([0.0, -side * 14.0, 0.0]), kit.transpose(root_r))
        elif t <= T_LAND:
            u = smooth(span(t, T_RELEASE + 0.16, T_LAND))
            ft_end = swing_point(hip, side, -48.0, reach * 0.88, -0.18 * leg)
            target = add3(lerp3(ft_end, skid_land, u), [0.0, 1.2 * s * math.sin(math.pi * u), 0.0])
            k_air = 1.0 - smooth(span(t, T_LAND - 0.08, T_LAND))
            k_euler = [10.0, -side * 6.0, 0.0]
            kick_pole = [-side * 0.14, 0.40, 0.90]
            foot_frame = author.mul3(author.euler([0.0, -side * 14.0, 0.0]), kit.transpose(root_r))
        else:
            target = skid_land
            kick_pole = [-side * 0.10, 0.22, 0.96]
            foot_frame = author.mul3(author.euler([0.0, -side * 14.0, 0.0]), kit.transpose(root_r))

        solve_leg_ik(joints, kick, f, local(target), kick_pole, foot_frame_root=foot_frame,
                     air_foot_euler=k_euler, air_weight=k_air)

    for f in range(FRAMES):
        t = f / KF
        if f <= CUTS[0][2]:
            continue
        gaze = ball_path(min(t, T_RELEASE + 0.22)) if t < T_RELEASE + 0.45 else [0.0, 11.0, 180.0]
        joints["head"]["r"][f] = safe_look_at(joints, f, gaze)
    return [joints[n["name"]] for n in body_nodes]


def player_nsbca(body_nodes):
    t0 = center_track(body_nodes)
    t1 = flank_track(body_nodes, False)
    t2 = flank_track(body_nodes, True)
    return author.build_nsbca("pcm", 3 * FRAMES,
                              [{"t": a["t"] + b["t"] + c["t"], "r": a["r"] + b["r"] + c["r"]}
                               for a, b, c in zip(t0, t1, t2)])


# ---------------------------------------------------------------- camera (faithful to design doc, high-energy staging)

def camera_at(cut_nn, t):
    b = ball_path(t)
    a, c_end = CUT_MAP[cut_nn]
    u = span(t, a, c_end)

    # Cut 00 (Panel 1): Aggressive low 3/4 side-front shot — Gouenji cleanly left-center, blazing imbued ball shoots up right-center!
    if cut_nn == "00":
        j = kit.shake(t * KF, T_LIFT_KICK * KF, 1.5, decay=2.6, length=8)
        eye = [lerp(-34.0, -30.0, smooth(u)) + j[0], lerp(7.5, 12.2, smooth(u)) + j[1], lerp(14.0, 18.0, smooth(u)) + j[2]]
        look = [lerp(0.2, -0.5, smooth(u)), lerp(7.5, 16.5, ease_out(u, 1.4)), lerp(-0.5, 2.2, smooth(u))]
        return eye, look

    # Cut 01 (Panel 3): Tight heroic focus on locked-in Gouenji -> dramatic zoom-out revealing L2 & L3 coiled & ready on both flanks!
    if cut_nn == "01":
        z_u = smooth(span(t, a + 0.08, c_end))
        eye = [0.0, lerp(11.0, 7.0, z_u), lerp(20.0, 82.0, z_u)]
        look = [0.0, lerp(15.2, 13.5, z_u), lerp(-3.0, 1.0, z_u)]
        return eye, look

    # Cut 02 (Panel 4): ON-IMPACT Front-Right hero cut on RIGHTMOST (L3) — violent punch-in & shake RIGHT ON IMPACT!
    if cut_nn == "02":
        j = kit.shake(t * KF, T_STRIKE * KF, 2.8, decay=2.8, length=12)
        p = ease_in(span(t, a, T_STRIKE), 1.5)
        hold_u = span(t, T_STRIKE, c_end)
        trem = [0.45 * math.sin(t * 82.0), 0.35 * math.cos(t * 68.0), 0.0] if t >= T_STRIKE else [0.0, 0.0, 0.0]
        eye = [lerp(45.0, 36.5, p) - 2.0 * hold_u + j[0] + trem[0],
               lerp(13.6, 12.2, p) + j[1] + trem[1],
               lerp(51.0, 43.0, p) - 2.0 * hold_u + j[2]]
        look = [lerp(6.5, 4.0, smooth(u)), lerp(12.8, 12.0, smooth(u)), lerp(3.8, 5.2, smooth(u))]
        return eye, look

    # Cut 03 (Panel 5): ON-IMPACT Front-Left hero cut on LEFTMOST (L2) — exact mirror of Cut 02!
    if cut_nn == "03":
        j = kit.shake(t * KF, T_STRIKE * KF, 2.8, decay=2.8, length=12)
        p = ease_in(span(t, a, T_STRIKE), 1.5)
        hold_u = span(t, T_STRIKE, c_end)
        trem = [0.45 * math.sin(t * 82.0), 0.35 * math.cos(t * 68.0), 0.0] if t >= T_STRIKE else [0.0, 0.0, 0.0]
        eye = [lerp(-45.0, -36.5, p) + 2.0 * hold_u + j[0] + trem[0],
               lerp(13.6, 12.2, p) + j[1] + trem[1],
               lerp(51.0, 43.0, p) - 2.0 * hold_u + j[2]]
        look = [lerp(-6.5, -4.0, smooth(u)), lerp(12.8, 12.0, smooth(u)), lerp(3.8, 5.2, smooth(u))]
        return eye, look

    # Cut 04 (Panel 6): Symmetrical Dead-Center FRONT hero shot — WIDE 3-player triangle, L1 high above -> SURGE -> DETONATION!
    if cut_nn == "04":
        j = add3(kit.shake(t * KF, T_STRIKE * KF, 2.8, decay=3.0, length=12),
                 kit.shake(t * KF, T_RELEASE * KF, 3.2, decay=3.2, length=14))
        if t <= T_STRIKE:
            p = ease_in(span(t, a, T_STRIKE), 1.5)
            eye = [j[0], lerp(14.5, 13.0, p) + j[1], lerp(70.0, 58.0, p) + j[2]]
            look = [0.0, lerp(14.0, 13.0, p), lerp(2.5, 4.4, p)]
            return eye, look
        if t <= T_RELEASE:
            s_u = span(t, T_STRIKE, T_RELEASE)
            trem = [0.65 * math.sin(t * 84.0), 0.50 * math.cos(t * 70.0), 0.0]
            eye = [j[0] + trem[0], lerp(13.0, 12.4, s_u) + j[1] + trem[1], lerp(58.0, 54.0, smooth(s_u)) + j[2]]
            look = [0.0, 12.8 + 0.25 * j[1], 4.4 + 0.5 * drive(t)]
            return eye, look
        # Pull smoothly UP & BACK with a landing thud shake so all 3 recoiling players' deep braced skids own the frame!
        land_j = kit.shake(t * KF, T_LAND * KF, 1.5, decay=3.0, length=8)
        r_u = ease_out(span(t, T_RELEASE, c_end), 1.6)
        eye = [lerp(0.0, -5.0, r_u) + j[0] + land_j[0], lerp(12.4, 21.0, r_u) + j[1] + land_j[1], lerp(54.0, 76.0, r_u) + j[2] + land_j[2]]
        look = [0.0, lerp(12.8, 10.5, r_u), lerp(5.0, -2.5, r_u)]
        return eye, look

    # Cut 05 (Panel 7): Sweeping rear-3/4 chase — ball & 3D crest on center-right tearing at goal, BLAZING streams filling left 65%!
    j = kit.shake(t * KF, a * KF, 1.5, decay=3.2, length=12)
    wobble = [0.35 * math.sin(t * 36.0), 0.25 * math.cos(t * 29.0), 0.0]
    eye = [lerp(-40.0, -23.0, smooth(u)) + j[0] + wobble[0],
           b[1] + lerp(7.0, 2.8, smooth(u)) + j[1] + wobble[1],
           b[2] - lerp(48.0, 36.0, smooth(u)) + j[2]]
    look = [lerp(13.0, 1.0, smooth(u)), b[1] + 0.6, b[2] + lerp(-2.0, 38.0, smooth(u))]
    return eye, look


def camera_roll(cut_nn, t):
    a, c_end = CUT_MAP[cut_nn]
    u = span(t, a, c_end)
    if cut_nn == "00":
        return lerp(-2.5, 2.0, smooth(u))
    if cut_nn == "01":
        return 0.0
    if cut_nn == "02":
        return lerp(7.0, 2.0, smooth(u))
    if cut_nn == "03":
        return lerp(-7.0, -2.0, smooth(u))
    if cut_nn == "04":
        return lerp(0.0, -3.5, smooth(span(t, T_RELEASE, c_end))) if t > T_RELEASE else 0.0
    return lerp(4.0, 0.0, smooth(u))


def primary_eye(f):
    t = f / KF
    for nn in ("00", "01", "04", "05"):
        a, b = CUT_MAP[nn]
        if a <= t <= b:
            return camera_at(nn, t)[0]
    return camera_at("04", t)[0]


# ---------------------------------------------------------------- effects

STRIKE, CREST, STREAMS = 1, 2, 3
EFFECTS = (STRIKE, CREST, STREAMS)
HIDDEN = [0.0, 0.0, 0.0]
GOLD_TINT = (1.0, 0.90, 0.54)
WHITE_GOLD = (1.0, 0.97, 0.84)


def square(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size / 2.0
    return [[((-h, -h, 0), (0, 1), colour), ((h, -h, 0), (1, 1), colour),
             ((h, h, 0), (1, 0), colour), ((-h, h, 0), (0, 0), colour)]]


def strip(colour=(1.0, 1.0, 1.0)):
    """Unit ribbon strip along +Y: x in -0.5..0.5, y in 0..1."""
    return [[((-0.5, 0, 0), (0, 1), colour), ((0.5, 0, 0), (1, 1), colour),
             ((0.5, 1, 0), (1, 0), colour), ((-0.5, 1, 0), (0, 0), colour)]]


def shield_mesh(width=13.4, height=11.6, columns=10, rows=9, bulge=4.0):
    """Sculpted aerodynamic Gothic Royal Escutcheon with central keel ridge, facing +Z."""
    def vertex(i, j):
        u, v = i / columns, j / rows
        nx, ny = 2 * u - 1, 1 - 2 * v
        x, y = nx * (width / 2), ny * (height / 2)
        r2 = min(1.35, nx * nx + ny * ny)
        keel = 0.90 * (1.0 - abs(nx)) * (1.0 - 0.5 * ny * ny)
        z = bulge * (1.0 - 0.72 * r2) + keel
        return (x, y, z), (u, v), (1.0, 1.0, 1.0)
    return [[vertex(i, j + 1), vertex(i + 1, j + 1), vertex(i + 1, j), vertex(i, j)]
            for j in range(rows) for i in range(columns)]


def wings_mesh(width=24.0, height=16.5, columns=10, rows=6, sweep=4.6):
    """Swept-back 3D Royal Energy Wings flanking the escutcheon, angled heroically back along -Z."""
    def vertex(i, j):
        u, v = i / columns, j / rows
        nx, ny = 2 * u - 1, 1 - 2 * v
        x, y = nx * (width / 2), ny * (height / 2)
        z = -sweep * (abs(nx) ** 1.4) + 1.0 * (1.0 - abs(ny))
        return (x, y, z), (u, v), (1.0, 1.0, 1.0)
    return [[vertex(i, j + 1), vertex(i + 1, j + 1), vertex(i + 1, j), vertex(i, j)]
            for j in range(rows) for i in range(columns)]


def sleek_stream_polygons(specs, segs=14):
    """Build thick, blazing, kick-aligned 3D crossed-plane light streams trailing STRICTLY along -Z.
    High-power thickness with gentle aerodynamic undulation (< 3 deg slope) — NEVER sprays sideways!"""
    polys = []
    for (ang, r0, r_flare, w_amp, w_freq, w_phase, w0, wm, w1, length, v_rep, col) in specs:
        ca, sa = math.cos(ang), math.sin(ang)
        ta, tb = -sa, ca

        def pt(u):
            z = -u * length
            rad = r0 + r_flare * (u ** 0.85)
            wave_env = math.sin(math.pi * min(1.0, u * 1.15)) * (u ** 0.65)
            wave_r = w_amp * wave_env * math.sin(w_freq * u * math.pi + w_phase)
            wave_t = w_amp * 0.72 * wave_env * math.cos(w_freq * 0.9 * u * math.pi + w_phase * 1.2)
            x = (rad + wave_r) * ca + wave_t * ta
            y = (rad + wave_r) * sa + wave_t * tb
            return (x, y, z)

        def width(u):
            if u < 0.20:
                return lerp(w0, wm, smooth(u / 0.20))
            return lerp(wm, w1, ((u - 0.20) / 0.80) ** 1.2)

        pts = [pt(i / segs) for i in range(segs + 1)]
        ws = [width(i / segs) for i in range(segs + 1)]
        for i in range(segs):
            p0, p1 = pts[i], pts[i + 1]
            v0, v1 = (i / segs) * v_rep, ((i + 1) / segs) * v_rep
            tangent = kit.unit(sub3(p1, p0))
            ref = [0.0, 1.0, 0.0] if abs(tangent[1]) < 0.9 else [1.0, 0.0, 0.0]
            n1 = kit.unit(kit.cross(tangent, ref))
            n2 = kit.unit(kit.cross(tangent, n1))
            h0, h1 = ws[i] * 0.5, ws[i + 1] * 0.5
            for n in (n1, n2):
                a0 = add3(p0, kit.scale3(n, -h0))
                b0 = add3(p0, kit.scale3(n, h0))
                b1 = add3(p1, kit.scale3(n, h1))
                a1 = add3(p1, kit.scale3(n, -h1))
                polys.append([(a0, (0.0, v0), col), (b0, (1.0, v0), col),
                              (b1, (1.0, v1), col), (a1, (0.0, v1), col)])
    return polys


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
        self.alpha[f] = max(0, min(29, round(alpha)))

    def billboard(self, f, t, eye, size, alpha, spin=0.0):
        self.show(f, t, kit.billboard(t, eye, spin), [size, size, 1.0], alpha)


def camera_frame(eye, target):
    z = kit.unit(sub3(eye, target))
    x = kit.unit(kit.cross([0.0, 1.0, 0.0], z))
    return x, kit.cross(z, x), z


def travel(t):
    if t <= T_RELEASE:
        return [0.0, 0.0, 1.0]
    return kit.unit(sub3(ball_path(t + 1.0 / 60.0), ball_path(t)))


def strike_effect(eyes):
    """Blazing golden ball light on lift, massive triple-impact shockwaves, rays, spark bursts & heavy dust clouds."""
    core = Part("core", "royal_glow", square(1.0, GOLD_TINT), 10)
    rays_a = Part("rays_a", "royal_rays", square(1.0, GOLD_TINT), 11)
    rays_b = Part("rays_b", "royal_rays", square(1.0, WHITE_GOLD), 12)
    flash = Part("flash", "royal_glow", square(1.0, WHITE_GOLD), 13)
    ring_spec = [
        (T_LIFT_KICK, 22, 0.26),
        (T_STRIKE, 58, 0.28),
        (T_STRIKE + 0.18, 48, 0.24),
        (T_RELEASE, 88, 0.32),
    ]
    rings = [Part(f"ring{i}", "royal_ring", square(1.0, WHITE_GOLD), 14 + i) for i in range(len(ring_spec))]
    sparks = [Part(f"spark{i}", "royal_spark", square(1.0, WHITE_GOLD if i % 2 == 0 else GOLD_TINT), 18 + i % 2) for i in range(6)]
    dusts = [Part(f"dust{i}", "royal_dust", square(), 20 + i % 2) for i in range(7)]
    motes = [Part(f"mote{i}", "royal_spark", square(1.0, WHITE_GOLD), 22 + i % 2) for i in range(6)]

    for f in range(FRAMES):
        t = f / KF
        eye, b = eyes[f], ball_path(t)

        if T_LIFT_KICK <= t <= T_RELEASE + 0.34:
            imbue = smooth(span(t, T_LIFT_KICK, T_LIFT_KICK + 0.05))
            sky = smooth(span(t, CUT_TIMES[1][1], CUT_TIMES[1][1] + 0.06)) * (1.0 - smooth(span(t, CUT_TIMES[1][2] - 0.06, CUT_TIMES[1][2])))
            surge = smooth(span(t, T_STRIKE, T_STRIKE + 0.05))
            burst = smooth(span(t, T_RELEASE, T_RELEASE + 0.04))
            fade = 1.0 - span(t, T_RELEASE + 0.05, T_RELEASE + 0.34)
            size = (8.0 + 5.5 * sky + 8.5 * surge + 14.0 * burst) * imbue
            core.billboard(f, b, eye, size, (25 + 4 * max(sky, surge, burst)) * imbue * fade)
            ray_sz = (12.5 + 12.0 * sky + 16.0 * surge + 26.0 * burst) * imbue
            rays_a.billboard(f, b, eye, ray_sz, (24 + 5 * max(sky, surge, burst)) * imbue * fade, 76 * (t - T_LIFT_KICK))
            rays_b.billboard(f, b, eye, ray_sz * 0.74, (22 + 6 * max(sky, surge, burst)) * imbue * fade, 28 - 115 * (t - T_LIFT_KICK))

        f_pop = max(pulse(t, T_STRIKE + 0.02, 0.02, 0.07), pulse(t, T_RELEASE + 0.02, 0.02, 0.08))
        if f_pop > 0.02:
            flash.billboard(f, add3(b, [0.0, 0.0, 2.5]), eye, 18.0 + 18.0 * f_pop, 22 * f_pop)

        for part, (start, reach, length) in zip(rings, ring_spec):
            if start <= t <= start + length:
                u = span(t, start, start + length)
                if start == T_LIFT_KICK:
                    part.show(f, add3(b, [0.0, 0.4, 0.8]), author.euler([72, 0, 0]),
                              [lerp(4.0, reach, ease_out(u, 2.0))] * 2 + [1.0], 29 * (1.0 - u) ** 1.15)
                else:
                    pos = add3(b, [0.0, 0.0, 3.6])
                    part.show(f, pos, kit.aim(travel(t)),
                              [lerp(6.0, reach, ease_out(u, 2.0))] * 2 + [1.0], 29 * (1.0 - u) ** 1.1)

        dust_spots = [
            (T_LIFT_PLANT, 3.4, -1.9),
            (T_TAKEOFF, 1.5, -5.2),
            (T_PLANT, -16.5, 3.2),
            (T_PLANT, 16.5, 3.2),
            (T_RELEASE + 0.02, -20.0, -3.0),
            (T_RELEASE + 0.02, 20.0, -3.0),
            (T_LAND, 1.5, -12.0),
        ]
        for i, (part, (start, x, z)) in enumerate(zip(dusts, dust_spots)):
            if start <= t <= start + 0.50:
                u = span(t, start, start + 0.50)
                is_recoil = start >= T_RELEASE
                pos = [x + (4.5 if x >= 0 else -4.5) * u, 1.6 + (5.2 if is_recoil else 4.2) * ease_out(u, 2.0), z - (4.0 * u if is_recoil else 0.0)]
                part.billboard(f, pos, eye, lerp(5.5, 18.5 if is_recoil else 15.0, ease_out(u, 2.0)), 27 * (1.0 - u) ** 1.2, 70 * u * (1 if i % 2 else -1))

        right, up, _ = camera_frame(eye, b)
        # Bombastic radial golden spark bursts flying out on lift kick, triple impact, and release!
        for i, part in enumerate(sparks):
            for start, origin, reach_s in ((T_LIFT_KICK, ball_path(T_LIFT_KICK), 16.0),
                                           (T_STRIKE, ball_path(T_STRIKE), 34.0),
                                           (T_RELEASE, ball_path(T_RELEASE), 44.0)):
                if start <= t <= start + 0.30:
                    u = span(t, start, start + 0.30)
                    a_s = math.radians(i * 60 + 25 * (start == T_RELEASE) + 12 * math.sin(i * 2.1))
                    r_s = (reach_s + 6.0 * math.sin(i * 1.7)) * ease_out(u, 2.5)
                    off_s = add3(kit.scale3(right, math.cos(a_s) * r_s), kit.scale3(up, math.sin(a_s) * r_s))
                    part.billboard(f, add3(origin, off_s), eye, (3.6 + 2.4 * (1.0 - u)), 29 * (1.0 - u ** 1.4), 340 * u)

        if T_LIFT_KICK + 0.05 <= t <= T_RELEASE:
            for i, part in enumerate(motes):
                cycle = 0.34 + 0.05 * (i % 3)
                age = ((t - T_LIFT_KICK) / cycle + i / len(motes)) % 1.0
                angle = i * 2.39996 + 3.0 * age
                radius = (13.0 + 4.0 * math.sin(i * 1.4)) * (1.0 - age) ** 1.3 + 1.8
                off = add3(kit.scale3(right, math.cos(angle) * radius), kit.scale3(up, math.sin(angle) * radius))
                twinkle = 0.75 + 0.25 * math.sin(t * 46 + i)
                part.billboard(f, add3(b, off), eye, (2.0 + 2.4 * (1.0 - age)) * twinkle, 29 * math.sin(math.pi * age), 260 * t)

    return [core, rays_a, rays_b, flash] + rings + sparks + dusts + motes


def crest_frame(t):
    direction = travel(t)
    return add3(ball_path(t), kit.scale3(direction, 3.8)), kit.aim(direction), direction


def crest_effect(eyes):
    """Grand Ornate Royal Crest: appears ONLY ON TRIPLE IMPACT (T_STRIKE), erupting with massive late-game presence!"""
    shield = Part("shield", "royal_shield", shield_mesh(13.4, 11.6, 10, 9, 4.0), 30)
    wings = Part("wings", "royal_wings", wings_mesh(24.0, 16.5, 10, 6, 4.6), 31)
    halo_ring = Part("halo_ring", "royal_halo", square(20.5, WHITE_GOLD), 32)
    back_glow = Part("back_glow", "royal_glow", square(16.0, GOLD_TINT), 33)
    aura = Part("aura", "royal_glow", square(1.0, GOLD_TINT), 34)
    form_ring = Part("form0", "royal_ring", square(1.0, WHITE_GOLD), 35)
    shed = [Part(f"shed{i}", "royal_spark", square(1.0, WHITE_GOLD), 36 + i % 2) for i in range(5)]

    # STRICTLY ZERO until T_STRIKE — erupts explosively RIGHT ON TRIPLE IMPACT across all 3 impact camera cuts!
    grow_keys = [
        (0.0, 0.0), (T_STRIKE - 0.01, 0.0),
        (T_STRIKE + 0.07, 1.28), (T_STRIKE + 0.18, 1.18),
        (T_RELEASE, 1.26), (T_RELEASE + 0.14, 1.18), (CUT_TIMES[-1][2], 1.24),
    ]
    grow = author.track([(k(a), v) for a, v in grow_keys], FRAMES, ease=lambda u: u)
    cycle = 0.38

    for f in range(FRAMES):
        t = f / KF
        eye, b = eyes[f], ball_path(t)
        if t >= T_LIFT_KICK:
            sky = smooth(span(t, CUT_TIMES[1][1], CUT_TIMES[1][1] + 0.06)) * (1.0 - smooth(span(t, CUT_TIMES[1][2] - 0.06, CUT_TIMES[1][2])))
            sz = (7.8 + 4.8 * sky if t < T_STRIKE else 13.5) + 1.2 * math.sin(t * 28.0)
            aura.billboard(f, b, eye, sz, 26 if t < T_STRIKE else 24)

        # CREST ERUPTS ONLY ON TRIPLE IMPACT!
        if t < T_STRIKE:
            continue
        position, rotation, direction = crest_frame(t)
        size = grow[f] * (1.0 + 0.025 * math.sin(t * 24.0))
        if size > 0.01:
            shield.show(f, position, rotation, size, 29)
            wing_pos = sub3(position, kit.scale3(direction, 1.6))
            wing_rot = author.mul3(author.euler([0.0, 0.0, 5.5 * math.sin(t * 11.0)]), rotation)
            wings.show(f, wing_pos, wing_rot, size * (1.02 + 0.03 * math.sin(t * 16.0)), 29)
            halo_pos = sub3(position, kit.scale3(direction, 2.4))
            halo_rot = author.mul3(author.euler([0.0, 0.0, 72.0 * (t - T_STRIKE)]), rotation)
            halo_ring.show(f, halo_pos, halo_rot, size * (1.02 + 0.04 * math.sin(t * 14.0)), 28)
            back_glow.show(f, sub3(position, kit.scale3(direction, 2.8)), rotation, size * 1.10, 18)

        if T_STRIKE <= t <= T_STRIKE + 0.28:
            u = span(t, T_STRIKE, T_STRIKE + 0.28)
            form_ring.show(f, position, rotation, [lerp(6.0, 58.0, ease_out(u, 2.0))] * 2 + [1.0], 29 * (1.0 - u))

        for i, part in enumerate(shed):
            age = ((t - T_STRIKE) / cycle + i / len(shed)) % 1.0
            born = t - age * cycle
            if born < T_STRIKE + 0.05:
                continue
            sp, sr, _ = crest_frame(born)
            a = math.radians(i * 72 + 30)
            rim = add3(sp, kit.apply3([8.2 * math.cos(a), 6.8 * math.sin(a), -1.0], sr))
            drift = kit.scale3(kit.unit(sub3(rim, sp)), 11.5 * ease_out(age, 2.0))
            twinkle = max(0.35, math.sin(t * 36 + i * 1.9)) ** 2
            part.billboard(f, add3(rim, drift), eye, (2.8 + 3.4 * (1.0 - age)) * twinkle, 29 * (1.0 - age) ** 0.7, 320 * t + i * 45)

    return [shield, wings, halo_ring, back_glow, aura, form_ring] + shed


def streams_effect(eyes):
    """OVERWHELMING, BLAZING LATE-GAME-POWER LIGHT STREAMS flowing STRICTLY along the kick direction (-Z)!
    4 dense luminous ribbon layers + supersonic light spears + sonic shockwave rings + huge starlight glints."""
    # Thick, blazing, radiant late-game streams with sleek < 3 deg aerodynamic spread strictly along -Z!
    core_specs = [(0.0, 0.0, 0.0, 1.0, 1.5, 0.0, 8.2, 11.8, 3.0, 210.0, 4.0, WHITE_GOLD)]
    streams_a_specs = [
        (math.radians(a), 2.0, 5.4, 2.3, 2.4, a * 0.05, 4.8, 7.0, 1.5, 210.0, 4.0, WHITE_GOLD)
        for a in (0, 90, 180, 270)
    ]
    streams_b_specs = [
        (math.radians(a), 2.4, 7.6, 3.0, 2.8, a * 0.06 + 1.3, 4.4, 6.4, 1.3, 198.0, 4.0, GOLD_TINT)
        for a in (45, 135, 225, 315)
    ]
    streams_in_specs = [
        (math.radians(a), 1.6, 3.4, 1.4, 3.6, a * 0.04 + 0.7, 3.4, 5.0, 1.0, 188.0, 4.5, WHITE_GOLD)
        for a in (22, 112, 202, 292)
    ]

    core_beam = Part("core_beam", "royal_beam", sleek_stream_polygons(core_specs, segs=13), 40,
                     scroll_v=-5.4, repeat=(False, True))
    streams_a = Part("streams_a", "royal_stream", sleek_stream_polygons(streams_a_specs, segs=13), 41,
                     scroll_v=-4.6, repeat=(False, True))
    streams_b = Part("streams_b", "royal_stream", sleek_stream_polygons(streams_b_specs, segs=13), 42,
                     scroll_v=-3.8, repeat=(False, True))
    streams_in = Part("streams_in", "royal_stream", sleek_stream_polygons(streams_in_specs, segs=12), 43,
                      scroll_v=-6.0, repeat=(False, True))
    streaks = [Part(f"streak{i}", "royal_streak", strip(WHITE_GOLD), 44 + i % 2) for i in range(4)]
    wake_rings = [Part(f"wring{i}", "royal_ring", square(1.0, WHITE_GOLD), 46 + i) for i in range(4)]
    glints = [Part(f"glint{i}", "royal_glint", square(1.0, WHITE_GOLD if i % 2 == 0 else GOLD_TINT), 50 + i % 2)
              for i in range(5)]

    z_origin = ball_path(T_RELEASE)[2] + 32.0

    for f in range(FRAMES):
        t = f / KF
        eye, b = eyes[f], ball_path(t)
        if t <= T_RELEASE + 0.14:
            continue

        direction = travel(t)
        rot_base = kit.aim(direction)
        across = kit.unit(kit.cross([0.0, 1.0, 0.0], direction))
        lift = kit.cross(direction, across)
        dist_traveled = max(0.0, b[2] - z_origin)

        if dist_traveled > 1.5:
            # Proportional XY/Z scaling -> sleek blazing comet wake from frame 1, ZERO sideways spikes!
            len_s = min(1.0, dist_traveled / 195.0)
            rad_s = min(1.08, 0.30 + 0.78 * (len_s ** 0.70)) * (1.0 + 0.04 * math.sin(t * 28.0))
            vis = smooth(span(t, T_RELEASE + 0.03, T_RELEASE + 0.16))
            anchor = sub3(b, kit.scale3(direction, 1.2))

            r_core = author.mul3(author.euler([0.0, 0.0, 90.0 * (t - T_RELEASE)]), rot_base)
            core_beam.show(f, anchor, r_core, [rad_s, rad_s, len_s], 29 * vis)

            r_a = author.mul3(author.euler([0.0, 0.0, 26.0 * (t - T_RELEASE)]), rot_base)
            streams_a.show(f, anchor, r_a, [rad_s, rad_s, len_s], 29 * vis)

            r_b = author.mul3(author.euler([0.0, 0.0, -22.0 * (t - T_RELEASE)]), rot_base)
            streams_b.show(f, anchor, r_b, [rad_s * 1.04, rad_s * 1.04, len_s * 0.96], 28 * vis)

            r_in = author.mul3(author.euler([0.0, 0.0, 120.0 * (t - T_RELEASE)]), rot_base)
            streams_in.show(f, anchor, r_in, [rad_s * 0.95, rad_s * 0.95, len_s], 29 * vis)

            # High-speed blazing white light spears racing strictly back along -Z!
            s_cycle = 0.34
            for i, part in enumerate(streaks):
                age = ((t - T_RELEASE) / s_cycle + i / len(streaks)) % 1.0
                if t - T_RELEASE < 0.05:
                    continue
                lag_head = 3.0 + min(dist_traveled - 4.0, 145.0 * age)
                seg_len = min(lag_head, 36.0 + 24.0 * (1.0 - age))
                if seg_len < 3.0 or lag_head < seg_len:
                    continue
                ang = i * (2.0 * math.pi / len(streaks)) + 0.6 * math.sin(t * 4.0 + i)
                rad = 2.4 + 5.8 * ease_out(age, 1.3)
                off = add3(kit.scale3(across, math.cos(ang) * rad), kit.scale3(lift, math.sin(ang) * rad * 0.8))
                head = add3(sub3(b, kit.scale3(direction, lag_head - seg_len)), off)
                tail = add3(sub3(b, kit.scale3(direction, lag_head)), off)
                alpha = 29 * smooth(span(age, 0.0, 0.10)) * (1.0 - age) ** 0.6
                part.show(f, tail, kit.ribbon(tail, head, eye), [3.2 + 2.0 * (1.0 - age), seg_len, 1.0], alpha)

            # Peeling golden shockwave rings left behind along the flight line
            r_cycle = 0.42
            for i, part in enumerate(wake_rings):
                age = ((t - T_RELEASE) / r_cycle + i / len(wake_rings)) % 1.0
                born = t - age * r_cycle
                if born < T_RELEASE + 0.06:
                    continue
                rp = ball_path(born)
                sz = lerp(9.0, 30.0, ease_out(age, 1.7))
                part.show(f, rp, kit.aim(travel(born)), [sz, sz, 1.0], 28 * (1.0 - age) ** 1.1)

            # Large radiant celestial glints blazing along the wake
            g_cycle = 0.54
            for i, part in enumerate(glints):
                age = ((t - T_RELEASE) / g_cycle + i / len(glints)) % 1.0
                born = t - age * g_cycle
                if born < T_RELEASE + 0.08:
                    continue
                bp = ball_path(born)
                a = i * 2.39996 + 2.2 * age
                rad = 3.0 + 7.5 * ease_out(age, 1.5)
                off = add3(kit.scale3(across, math.cos(a) * rad), kit.scale3(lift, math.sin(a) * rad * 0.78))
                twinkle = 0.68 + 0.32 * abs(math.sin(t * 30 + i * 2.0))
                size = lerp(11.0, 22.0 + 4.0 * (i % 3), ease_out(age, 1.5)) * twinkle
                alpha = 29 * smooth(span(age, 0.0, 0.07)) * (1.0 - 0.65 * age)
                part.billboard(f, add3(bp, off), eye, size, alpha, (170 if i % 2 else -170) * age + i * 42)

    return [core_beam, streams_a, streams_b, streams_in] + streaks + wake_rings + glints


def effect_files(code, parts):
    from effects import nsbma, nsbta
    from nitro import effectmodel

    name = f"eff{code:08d}"
    textures = art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(name, [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
                                      "alpha": 29, **p.material} for p in parts], textures)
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
    builders = {STRIKE: lambda: strike_effect(eyes), CREST: lambda: crest_effect(eyes), STREAMS: lambda: streams_effect(eyes)}
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        model, motion, fades, uv_anim = effect_files(code, builder())
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", clips("ef")), ("03.nsbca", motion),
                            ("04.nsbma", fades), slot5, ("06.bin", b"")])
        tot = sum(f.stat().st_size for f in pac.iterdir() if f.is_file())
        print(f"  {pac.name}: {tot / 1024:.1f} KB (nsbmd={len(model)/1024:.1f}K, nsbca={len(motion)/1024:.1f}K, nsbta={len(uv_anim)/1024:.1f}K)")
        entries.append({"code": code, "file": pac.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- pacs

def clips(suffix, camera=False):
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)
    ranges, at = [], 0
    for nn, start, end in CUTS:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, SPEED)


def player_clips():
    ranges = []
    for slot, offset in (("s0", 0), ("s1", FRAMES), ("s2", 2 * FRAMES)):
        ranges += [(f"{nn}_at_{slot}", start + offset, end + offset) for nn, start, end in CUTS]
    return kit.clip_table(ranges, SPEED)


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


# ---------------------------------------------------------------- composite custom sound bank

SOUND_BANK = "3D_9970"
SOUND_SPECS = [
    ("lift_kick",     "3D_034",  340, 124, 0.16),  # Shared w/ ザ・クレスト: punchy heavy kick impact
    ("crest_chime",   "3D_034",  338, 122, 0.00),  # Shared w/ ザ・クレスト: golden crystalline chime (extended shimmer tail)
    ("plant_snap",    "3D_4270",  11, 118, 0.04),  # Grand Fire: crisp athletic foot-plant / landing snap
    ("flank_burst",   "3D_4380",   0, 124, 0.00),  # God Cannon: heroic arrival rush swoosh
    ("strike_crack",  "3D_4290",   1, 127, 0.05),  # Chaos Break: razor-sharp kinetic strike impact
    ("crest_ignite",  "3D_0940",   5, 127, 0.22),  # God Break: divine cathedral Royal Crest eruption
    ("launch_boom",   "3D_4270",   9, 127, 0.20),  # Grand Fire: thunderous triple-kick cannon launch blast
    ("light_streams", "3D_4420",  10, 127, 0.00),  # Prime Legend: roaring celestial light-beam stream
    ("jet_whoosh",    "3D_4260",  15, 127, 0.24),  # Jet Stream: heavy aerodynamic jet-stream goal rush
]
SOUND_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SOUND_SPECS)}

CUES = [
    ("00", T_LIFT_PLANT, "plant_snap"),
    ("00", T_LIFT_KICK, "lift_kick"),
    ("00", T_LIFT_KICK + 0.05, "crest_chime"),
    ("01", T_FLANK_IN + 0.04, "flank_burst"),
    ("01", T_PLANT, "plant_snap"),
    ("02", T_STRIKE, "launch_boom"),
    ("02", T_STRIKE + 0.02, "crest_ignite"),
    ("03", T_STRIKE, "launch_boom"),
    ("03", T_STRIKE + 0.02, "crest_ignite"),
    ("04", T_STRIKE, "launch_boom"),
    ("04", T_STRIKE + 0.02, "crest_ignite"),
    ("04", T_RELEASE, "launch_boom"),
    ("04", T_RELEASE + 0.03, "light_streams"),
    ("04", T_LAND, "plant_snap"),
    ("05", CUT_TIMES[5][1] + 0.03, "jet_whoosh"),
]


def _extract_sample(archive, entries, bank_name, sample_id):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(sz)
    _, _, swd_off, swd_sz = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_sz]
    nbwavi, nbprgi = struct.unpack_from("<HH", swd, 0x46)
    wavi = swd.find(b"wavi")
    prgi = swd.find(b"prgi")
    pcmd = swd.find(b"pcmd")
    wlen = struct.unpack_from("<I", swd, wavi + 12)[0]
    wbody = swd[wavi + 16:wavi + 16 + wlen]
    wptrs = struct.unpack_from(f"<{nbwavi}H", wbody, 0)
    wentry = None
    for p in wptrs:
        if p and struct.unpack_from("<H", wbody, p + 2)[0] == sample_id:
            wentry = bytearray(wbody[p:p + 64])
            break
    if wentry is None:
        raise ValueError(f"sample {sample_id} not found in {bank_name}")
    rate, pos, lbeg, llen = struct.unpack_from("<4I", wentry, 0x20)
    nbytes = (lbeg + llen) * 4
    pcm = swd[pcmd + 16 + pos:pcmd + 16 + pos + nbytes]

    splits = []
    plen = struct.unpack_from("<I", swd, prgi + 12)[0]
    pbody = swd[prgi + 16:prgi + 16 + plen]
    p0 = struct.unpack_from("<H", pbody, 0)[0]
    _, nspl = struct.unpack_from("<HH", pbody, p0)
    for si in range(nspl):
        s = bytearray(pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48])
        if s[4] > 0 and struct.unpack_from("<H", s, 18)[0] == sample_id:
            splits.append(s)
    if not splits:
        s = bytearray(pbody[p0 + 0x30 + 48:p0 + 0x30 + 96])
        s[24] = 0x40
        splits = [s]
    return wentry, pcm, splits


def install_composite_cue_bank(bank, specs, template_bank="3D_4420"):
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    t_off, t_sz, _ = entries[zlib.crc32(f"{template_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())

    with pkb.open("r+b") as archive:
        archive.seek(t_off)
        tpl = archive.read(t_sz)
        sed_start, _, swd_start, swd_size = struct.unpack_from("<4I", tpl)
        tpl_sed = tpl[sed_start:swd_start]
        tpl_swd = tpl[swd_start:swd_start + swd_size]

        w_entries, new_splits, pcmd_buf = [], [], bytearray()
        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        null_split = bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48])
        new_splits.append(null_split)

        notes = []
        for idx, spec in enumerate(specs):
            cname, src_bank, smpl_id, vel = spec[:4]
            fade_s = spec[4] if len(spec) > 4 else 0.0
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _extract_sample(archive, entries, src_bank, smpl_id)
            if cname == "crest_chime":
                sr = struct.unpack_from("<I", wentry, 0x20)[0]
                pcm = kit.dse_extend_chime_tail(pcm, sr, target_sec=0.90)
                struct.pack_into("<II", wentry, 0x28, 1, len(pcm) // 4 - 1)
            dur_s = kit.dse_sample_dur(wentry, len(pcm))
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
            for s in splits:
                s = bytearray(s)
                s[1] = len(new_splits) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, idx)
                s[22] = midi_key
                s[26] = 0
                new_splits.append(s)
            notes.append((midi_key, vel, dur_s, fade_s))

        pcmd_len = len(pcmd_buf)
        pcmd_padded = bytes(pcmd_buf) + bytes(-len(pcmd_buf) % 16)

        nbwavi = len(w_entries)
        wptr_size = (2 * nbwavi + 15) & ~15
        wbody = bytearray(wptr_size)
        for i, we in enumerate(w_entries):
            struct.pack_into("<H", wbody, 2 * i, len(wbody))
            wbody += we
        wavi_len = len(wbody)
        wavi_chunk = struct.pack("<4s3I", b"wavi", 0x04150000, 0x10, wavi_len) + bytes(wbody)

        struct.pack_into("<H", prog0_hdr, 2, len(new_splits))
        pbody = bytearray(16)
        struct.pack_into("<H", pbody, 0, 16)
        pbody += prog0_hdr
        for s in new_splits:
            pbody += s
        prgi_len = len(pbody)
        prgi_chunk = struct.pack("<4s3I", b"prgi", 0x04150000, 0x10, prgi_len) + bytes(pbody)

        kgrp_pos = tpl_swd.find(b"kgrp")
        kgrp_len = struct.unpack_from("<I", tpl_swd, kgrp_pos + 12)[0]
        kgrp_chunk = kit.dse_raise_kgrp_polyphony(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)], 16)
        pcmd_chunk = struct.pack("<4s3I", b"pcmd", 0x04150000, 0x10, pcmd_len) + pcmd_padded
        eod_chunk = tpl_swd[-16:]

        swd_hdr = bytearray(tpl_swd[:0x50])
        swd_total = 0x50 + len(wavi_chunk) + len(prgi_chunk) + len(kgrp_chunk) + len(pcmd_chunk) + len(eod_chunk)
        struct.pack_into("<I", swd_hdr, 8, swd_total)
        name_bytes = f"{bank}.SWD\0".encode()
        swd_hdr[0x20:0x30] = (name_bytes + b"\xaa" * 16)[:16]
        struct.pack_into("<I", swd_hdr, 0x40, pcmd_len)
        struct.pack_into("<H", swd_hdr, 0x46, nbwavi)
        struct.pack_into("<H", swd_hdr, 0x48, 1)
        struct.pack_into("<H", swd_hdr, 0x4C, wavi_len)
        waves = bytes(swd_hdr) + wavi_chunk + prgi_chunk + kgrp_chunk + pcmd_chunk + eod_chunk

        src_cnt = struct.unpack_from("<H", tpl_sed, 48)[0]
        track = struct.unpack_from("<H", tpl_sed, 64 + 2 * (src_cnt - 1))[0]
        count = len(notes) + 1
        cues = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues, 48, count)
        prefix = tpl_sed[track + 64:track + 79]
        for index, (note, velocity, dur_s, fade_s) in enumerate(notes, 1):
            struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
            header = bytearray(tpl_sed[track:track + 64])
            payload = kit.dse_cue_payload(prefix, note, velocity, dur_s, fade_s)
            struct.pack_into("<I", header, 60, len(payload))
            cues += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues, 8, len(cues))
        cues = bytes(cues).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        header = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves))
        data = header + cues + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SED={len(cues)}B, SWD={len(waves)/1024:.1f}K, {nbwavi} cues)")
        if len(waves) > 138000:
            raise ValueError(f"SWDL too large ({len(waves)}B > 138KB DS limit)")

        if key in entries:
            e_off, e_sz, _ = entries[key]
            archive.seek(e_off)
            if archive.read(e_sz) == data:
                return
            if e_sz == len(data):
                archive.seek(e_off)
                archive.write(data)
                return
        e_off = archive.seek(0, 2)
        archive.write(data)
        archive.write(bytes(-len(data) % 16))
    entries[key] = (e_off, len(data), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))


def sound_cues(cut):
    nn, start, _ = CUTS[cut]
    lines = []
    for cut_nn, seconds, sound in CUES:
        if cut_nn != nn:
            continue
        frame = seconds * KF
        tick = max(0, round((frame - start) / SPEED))
        lines.append(f"        at_frame {tick} {{\n            play_se 2, {SOUND_INDEX[sound]} &\n        }}\n")
    return "".join(lines)


# ---------------------------------------------------------------- act script

def act_script():
    last = CUTS[-1][0]
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L5, op_400b()
    set &L2, op_408b(L1, {SLOT}, 0)
    set &L3, op_408b(L1, {SLOT}, 1)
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
    create_player L3, 0, 1
    load_player_motion L3, 0
    set_player_pos L3, 0, 0.0, 0.0, 0.0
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
    set_sprite_pos 0, 360, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L5
    nameplate_show 1
    setup_end &
    set &L4, sub(op_4005("{last}_cm"), 10)
    fade_in 1 &"""]
    for i, (nn, _, _) in enumerate(CUTS):
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_at_s1" &',
            f'            play_player_clip L3, 0, "{nn}_at_s2" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
        ]
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        if i == 0:
            body += ["            op_3083 L2, 0, 0 &", "            op_3083 L3, 0, 0 &"]
        elif i == 1:
            body += ["            op_3083 L2, 0, 1 &", "            op_3083 L3, 0, 1 &"]
        body.append(f'            op_3048 "{nn}_cm" &')
        extra = ""
        if i == 0:
            extra = "        at_frame 0 {\n            move_sprite 0, 128, 162, 20\n        }\n"
        elif nn in ("02", "03", "04"):
            tick = max(0, round((T_STRIKE * KF - CUTS[i][1]) / SPEED))
            extra = (
                "        at_frame 0 {\n"
                "            set_effect_mode 0, 0 &\n"
                "        }\n"
                f"        at_frame {tick} {{\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
            )
        elif i == len(CUTS) - 1:
            extra = (
                "        at_frame 0 {\n            op_3077 3 &\n        }\n"
                "        at_frame 6 {\n            move_sprite 0, -104, 162, 20\n        }\n"
                "        at_frame L4 {\n            fade_out 1\n        }\n"
            )
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extra + sound_cues(i) + "    }")
    frees = ("    free_player L1, 0\n    free_player L2, 0\n    free_player L3, 0\n    free_ball 0\n    free_effect 0\n"
             + "".join(f"    free_effect {n}\n" for n in EFFECTS)
             + "    free_sprite 0\n    nameplate_destroy\n    op_304c\n}\n")
    lines.append(frees)
    return "\n".join(lines)


def save_scripts():
    store = Store()
    text = act_script()
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)


# ---------------------------------------------------------------- name banner and list plate

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("ロ", 109, (138, 154), (66, 74)),
    ("イ", 145, (11, 28), (9, 17)),
    ("ヤ", 239, (124, 139), (63, 70)),
    ("ル", 195, (116, 132), (60, 68)),
    ("ク", 208, (99, 116), (49, 58)),
    ("レ", 131, (87, 102), (46, 55)),
    ("ス", 262, (82, 101), (46, 55)),
    ("ト", 262, (103, 117), (55, 62)),
]
BANNER_GAPS = [2, 2, 2, 2, 2, 2, 2]
PLATE_GAPS = [1, 1, 1, 1, 1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols) for _, src, _, cols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c208.png", banner_glyphs, BANNER_GAPS)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c208.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000208.png", plate_glyphs, PLATE_GAPS)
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
    template = commands[208]  # ザ・ギャラクシー (3-player shoot, no SB)
    entry = dict(template)
    entry.update({
        "id": SLOT, "name": NAME, "description": DESCRIPTION, "category": 7, "element": 4, "tpCost": 64,
        "power": 103, "conditionIdx": 0, "partnerCount": 2, "partner1Param": 23, "partner1Value": 1,
        "partner2Param": 23, "partner2Value": 1, "flags": 0, "growthType": 201,
        "actCode": ACT, "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    gouenji = next(p for p in doc["players"] if p.get("unitNo") == GOUENJI)
    index = next((i for i in range(4) if gouenji[f"learn{i}Command"] in (REPLACED, SLOT)), None)
    if index is None:
        raise ValueError("Gouenji no longer has slot for ロイヤルクレスト")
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
    install_composite_cue_bank(SOUND_BANK, SOUND_SPECS)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
