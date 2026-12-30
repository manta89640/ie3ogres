#!/usr/bin/env python3
"""ツインらいおん (Twin Raion), a two-player Wind dribble for 50 TP."""


import argparse
import math

import hissatsu_kit as kit
import raion as base_raion
import twin_raion_art as art
from hissatsu_kit import DATA, add3, sub3, scale3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author, nsbca  # noqa: E402

SLOT = 486
ACT = 109790
NAME = "ツインらいおん"
DESCRIPTION = "[風/かぜ]\u3000ＴＰ５０\u3000[２人/ふたり]\nオフェンス[技/わざ]"
SOUND_BANK = "3D_9790"

KIDOU = 30
FUDOU = 3005
RAION_SLOT = 468

KF = 30
SPEED = 0.50

VFX_KF = 15
VFX_SPEED = VFX_KF / 60

LION_KF = 10
LION_SPEED = LION_KF / 60


def k(seconds):
    return round(seconds * KF)


def clamp_u(v):
    return max(0.0, min(1.0, v))


# Master timeline milestones (seconds)
T_ROAR_1 = 0.14
T_ROAR_2 = 0.34

T_PANIC_START = 50 / KF
T_COIL = 68 / KF
T_CROUCH = 2.42
T_POUNCE = 2.58
T_TRANSFORM = 2.70
T_HIT = 2.86
T_LAUNCH = 2.94
T_CUT4 = 95 / KF
T_BALL_HIDE = T_CUT4
T_DF_SLAM = 3 + 12 / VFX_KF  # 3.80 s
T_DF_BOUNCE = 3.98

T_REFORM = 123 / KF
T_DISSIPATE = 4.44
T_DISS_END = 4.64

T_PUSH = (4.50, 4.56)
FALL_GRAVITY = 300.0
T_BALL_BOUNCE = 5.02
T_LAND_L1 = 5.04
T_LAND_L2 = 5.10
T_BALL_SETTLE = 5.22
T_END = 5.40

CUT_RATES = {"00": .62, "01": .72, "02": .78, "03": .9, "04": .86, "05": .64}
CUT_TIMES = [
    ("00", 0.00, 0.90),        # Twin Charge
    ("01", 0.90, T_PANIC_START),  # Storm Gallop
    ("02", T_PANIC_START, T_COIL),  # Panic
    ("03", T_COIL, T_CUT4),    # Lightning Transform & Impact
    ("04", T_CUT4, T_REFORM),  # Thunder Launch & Slam
    ("05", T_REFORM, T_END),   # Re-form, landing & forward push-dribble exit
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
CUT_MAP = {nn: (a, b) for nn, a, b in CUT_TIMES}
FRAMES = max(end for _, _, end in CUTS) + 2

VFX_CUTS = [(nn, round(a * VFX_KF), round(b * VFX_KF)) for nn, a, b in CUT_TIMES]
VFX_FRAMES = max(end for _, _, end in VFX_CUTS) + 2
IMPACT_START = round(T_COIL * VFX_KF)
IMPACT_CUTS = [(nn, max(0, a - IMPACT_START), max(1, b - IMPACT_START)) for nn, a, b in VFX_CUTS]
IMPACT_FRAMES = VFX_FRAMES - IMPACT_START

LION_CUTS = []
for cut, start, end in CUT_TIMES:
    # Keep the panic close-up clear of interpolation from either adjacent lion pose.
    inset = 1 if cut == "02" else 0
    LION_CUTS.append((cut, round(start * LION_KF) + inset, round(end * LION_KF) - inset))
LION_FRAMES = max(end for _, _, end in LION_CUTS) + 2

# World geometry
LION_X = (14.5, -14.5)  # index 0 = L1 Kidou (+X, ball in jaws), index 1 = L2 Fudou (-X)
GALLOP_Z0 = -18.0
GALLOP_Z_COIL = 216.0
DEFENDER_Z = 246.0
DEFENDER_SLAM_Z = 299.0
DEFENDER_SKID = 6.5
SLAM_CENTER_Z = DEFENDER_SLAM_Z + 10

REFORM_Y = 74.0
REFORM_Z = 380.0

LAND_Z = REFORM_Z + 48.0
LAND_L1 = [11.5, 0.0, LAND_Z]
LAND_L2 = [-11.5, 0.0, LAND_Z + 2.5]
LAND_BALL_X = 16.5
LAND_BALL_Z = LAND_Z + 3.0

MOUTH_LOCAL = base_raion.MOUTH_LOCAL
JAW_CLAMP = base_raion.JAW_CLAMP
FOREARM = base_raion.FOREARM
SHIN = base_raion.SHIN
METATARSUS = base_raion.METATARSUS
PAW_HEIGHT = base_raion.PAW_HEIGHT
SOLE_Y = base_raion.SOLE_Y
FOOTFALLS = base_raion.FOOTFALLS

GALLOP_STRIDES = 5
GALLOP_FREQ = GALLOP_STRIDES / T_CROUCH
PHASE_OFF = (0.0, 0.14)

LION_NODES = [
    "torso_chest", "torso_hip", "neck", "mane_core", "head_upper", "jaw_lower",
    "leg_fl_u", "leg_fr_u", "leg_bl_u", "leg_br_u",
    "leg_fl_l", "leg_fr_l", "leg_bl_l", "leg_br_l",
    "paw_fr", "paw_fl", "hock_bl", "paw_bl", "hock_br", "paw_br",
    "tail_base", "tail_tip", "mane_outer",
]


# ---------------------------------------------------------------- Twin Lion Kinematics & IK

def _lion_root_kinematics(idx, t):
    x_base = LION_X[idx]
    sgn = 1.0 if idx == 0 else -1.0
    p_off = PHASE_OFF[idx]

    # Phase 1: Full-speed rotary gallop from frame 0 -> T_COIL
    if t < T_COIL:
        u = span(t, 0.0, T_CROUCH)
        phase = (t * GALLOP_FREQ + p_off) % 1.0
        angle = math.tau * (phase - 0.125)
        dist_u = 0.84 * u + 0.16 * (u ** 1.25)
        z = lerp(GALLOP_Z0, GALLOP_Z_COIL, dist_u) + 2.6 * math.sin(angle)
        height = 15.6 + 2.35 * math.cos(2 * angle) + 1.65 * math.cos(angle)
        x = x_base + 0.85 * math.sin(angle) * sgn
        body_pitch = 15.0 * math.sin(angle)
        roll = 4.8 * math.sin(2 * angle) * sgn
        body_yaw = 2.6 * math.cos(angle) * sgn
        spine_flex = 29.0 * math.cos(angle)
        if idx == 0:
            jaw = JAW_CLAMP
            roar_fl = pulse(t, T_ROAR_1, 0.05, 0.25)
        else:
            roar_env = pulse(t, T_ROAR_2 + 0.10, 0.10, 0.34)
            jaw = lerp(22.0, 56.0, roar_env)
            roar_fl = roar_env
        return {
            "pos": [x, height, z], "pitch": body_pitch, "yaw": body_yaw, "roll": roll,
            "flex": spine_flex, "jaw": jaw, "gphase": phase, "gw": 1.0,
            "alpha": 31.0, "scale": 1.0, "flash": roar_fl, "mode": "gallop",
        }

    # Land on the forepaws, gather the hind legs, then spring into the flash.
    if t < T_TRANSFORM:
        crouch = smooth(span(t, T_COIL, T_CROUCH))
        spring = smooth(span(t, T_CROUCH, T_POUNCE))
        flight = span(t, T_POUNCE, T_TRANSFORM)
        z = GALLOP_Z_COIL - 11 + 8 * ease_out(span(t, T_COIL, T_CROUCH))
        z += 15 * ease_in(span(t, T_CROUCH, T_TRANSFORM), 1.5)
        height = 16 - 6.5 * crouch + 8 * spring + 1.5 * flight
        body_pitch = 3 + 9 * crouch - 26 * spring + 8 * flight
        spine_flex = 10 - 24 * crouch + 30 * spring
        return {
            "pos": [x_base, height, z], "pitch": body_pitch, "yaw": -6 * sgn * spring,
            "roll": sgn * (5 * crouch - 10 * spring), "flex": spine_flex,
            "jaw": JAW_CLAMP if idx == 0 else 32 - 16 * crouch + 40 * spring,
            "gphase": 0.0, "gw": 0.0, "alpha": 31 - 21 * flight ** 2,
            "scale": 1.0 + .12 * flight, "flash": .3 + .7 * spring, "mode": "coil",
        }

    # Phase 2b: Surge smoothly through lightning impact through the end of Cut 3 (zero boundary teleport!).
    if t <= T_CUT4 + 1e-4:
        su = span(t, T_TRANSFORM, T_CUT4)
        z = lerp(GALLOP_Z_COIL + 12.0, DEFENDER_Z + 22.0, ease_out(su, 1.25))
        height = lerp(19.0, 28.0, smooth(su))
        return {
            "pos": [x_base * lerp(1.0, 0.80, su), height, z], "pitch": lerp(-14.0, -24.0, su),
            "yaw": -4.0 * sgn * (1.0 - su), "roll": -8.0 * sgn * (1.0 - su),
            "flex": lerp(16.0, 22.0, su), "jaw": JAW_CLAMP if idx == 0 else 56.0,
            "gphase": 0.0, "gw": 0.0, "alpha": max(0.0, 10.0 * (1.0 - ease_in(su, 1.5))),
            "scale": 1.0 + 0.12 * (1.0 - su), "flash": 1.0 - 0.5 * su, "mode": "sky",
        }

    # Phase 3: Hidden strictly across Cut 4 (T_CUT4 -> T_REFORM)
    if t < T_REFORM:
        return {
            "pos": [x_base, REFORM_Y, REFORM_Z], "pitch": -20.0, "yaw": 0.0, "roll": 0.0,
            "flex": 12.0, "jaw": JAW_CLAMP, "gphase": 0.0, "gw": 0.0,
            "alpha": 0.0, "scale": 0.0, "flash": 0.0, "mode": "hidden",
        }

    # Phase 4: Re-form mid-air strictly on Cut 5 kf 0 -> final roar -> burst into radiating lightning
    if t <= T_DISS_END:
        dt = t - T_REFORM
        u_in = smooth(span(t, T_REFORM, T_REFORM + 0.12))
        z = REFORM_Z + 44.0 * dt
        y = REFORM_Y + 24.0 * dt - 48.0 * dt * dt
        body_pitch = lerp(-28.0, 14.0, smooth(span(dt, 0.0, 0.54)))
        spine_flex = lerp(22.0, -10.0, smooth(span(dt, 0.0, 0.54)))
        if idx == 0:
            jaw = JAW_CLAMP if t < T_DISSIPATE else lerp(JAW_CLAMP, 52.0, span(t, T_DISSIPATE, T_DISS_END))
        else:
            jaw = lerp(58.0, 32.0, smooth(span(dt, 0.08, 0.32)))
            if t >= T_DISSIPATE:
                jaw = lerp(32.0, 58.0, span(t, T_DISSIPATE, T_DISS_END))
        if t < T_DISSIPATE:
            alpha = lerp(16.0, 31.0, u_in)
            scale = lerp(0.75, 1.0, ease_out(u_in, 1.8))
            flash = pulse(t, T_REFORM + 0.04, 0.04, 0.14)
        else:
            du = span(t, T_DISSIPATE, T_DISS_END)
            alpha = 29.0 * (1.0 - ease_in(du, 1.5))
            scale = 1.0 + 0.25 * ease_out(du, 1.8)
            flash = pulse(t, T_DISSIPATE + 0.03, 0.03, 0.14)
        return {
            "pos": [x_base * lerp(1.0, 0.85, span(dt, 0.0, 0.54)), max(18.0, y), z],
            "pitch": body_pitch, "yaw": 0.0, "roll": 0.0, "flex": spine_flex,
            "jaw": jaw, "gphase": 0.0, "gw": 0.0,
            "alpha": alpha, "scale": scale, "flash": flash, "mode": "sky",
        }

    return {
        "pos": [x_base, 24.0, REFORM_Z + 32.0], "pitch": 14.0, "yaw": 0.0, "roll": 0.0,
        "flex": -10.0, "jaw": 48.0, "gphase": 0.0, "gw": 0.0,
        "alpha": 0.0, "scale": 0.0, "flash": 0.0, "mode": "hidden",
    }


def _build_contacts(idx):
    p_off = PHASE_OFF[idx]
    out = {}
    for code, (touch, leave) in FOOTFALLS.items():
        front = code[0] == "f"
        side = 1 if code[1] == "l" else -1
        list_c = []
        for stride in range(-1, GALLOP_STRIDES + 1):
            start = (stride + touch - p_off) / GALLOP_FREQ
            end = (stride + leave - p_off) / GALLOP_FREQ
            if end < -0.25 or start > T_COIL + 0.10:
                continue
            mid_t = max(0.0, min(T_COIL - 0.01, (start + end) * 0.5))
            mid = _lion_root_kinematics(idx, mid_t)["pos"]
            track = side * (3.35 if front else 6.95)
            list_c.append((start, end, [mid[0] + track, SOLE_Y, mid[2] + (9.25 if front else -10.6)]))
        out[code] = list_c
    return out


CONTACTS = [_build_contacts(0), _build_contacts(1)]


def _paw_goal(idx, t, code, origin, kin):
    front = code[0] == "f"
    side = 1 if code[1] == "l" else -1
    scale = kin["scale"]
    if kin["mode"] == "sky":
        dt = t - T_REFORM
        flight = smooth(span(dt, 0.0, 0.65))
        reach = lerp(7.0, 12.5, flight) if front else lerp(-13.5, -8.5, flight)
        drop = lerp(5.5, 8.2, flight) if front else lerp(8.0, 11.0, flight)
        target = add3(origin, scale3([side * 1.6, -drop, reach + side], scale))
        pitch = lerp(42.0, 6.0, flight) if front else 60.0
        return target, pitch

    if kin["mode"] == "coil":
        lead = side * (1 - 2 * idx)
        plant = [LION_X[idx] + side * 6, SOLE_Y, GALLOP_Z_COIL + (8 if front else -13) + lead]
        if front:
            land = smooth(span(t, T_COIL, T_CROUCH - .08))
            lift = smooth(span(t, T_CROUCH, T_POUNCE))
            reach = smooth(span(t, T_CROUCH + .08, T_TRANSFORM))
            target = add3(origin, [side * (2 + lift), -8 + 5 * reach + lead, 5 + 7 * reach + lead])
            airborne = 1 - land + lift
            return lerp3(plant, target, airborne), 36 * airborne - 44 * reach
        gather = smooth(span(t, T_COIL, T_CROUCH))
        push = smooth(span(t, T_CROUCH + .10, T_TRANSFORM))
        trailing = add3(origin, [side * 1.5, -9, -11 + lead])
        airborne = 1 - gather + push
        return lerp3(plant, trailing, airborne), 48 * airborne

    contacts = CONTACTS[idx][code]
    for i, (start, end, plant) in enumerate(contacts):
        if start <= t <= end:
            return plant, 0.0
        if i + 1 < len(contacts):
            next_start, _, following = contacts[i + 1]
            if end < t < next_start:
                u = span(t, end, next_start)
                arc = math.sin(math.pi * u) ** 2
                target = lerp3(plant, following, smooth(u))
                if front:
                    target[0] -= side * 1.15 * pulse(u, 0.22, 0.22, 0.34)
                else:
                    target[0] += side * 1.80 * pulse(u, 0.78, 0.32, 0.22)
                recover = smooth(span(u, 0.32, 0.68))
                sweep = lerp(3.4, 6.8, recover) if front else lerp(7.2, 3.8, recover)
                target[2] -= sweep * math.sin(math.tau * u) * math.sin(math.pi * u)
                target[1] += (7.6 if front else 6.2) * arc
                pitch = 62.0 * pulse(u, 0.36, 0.36, 0.36) - 18.0 * pulse(u, 0.8, 0.2, 0.2)
                return target, pitch
    # Fallback just before first contact or after last
    reach = 9.5 if front else -10.0
    return [kin["pos"][0] + side * 4.5, SOLE_Y + 2.5, kin["pos"][2] + reach], 15.0


def _leg_pose(idx, t, code, origin, kin, parts):
    front = code[0] == "f"
    scale = kin["scale"]
    goal, curl = _paw_goal(idx, t, code, origin, kin)
    paw_rot = author.axis(0, curl)
    ankle = add3(goal, [0.0, scale * PAW_HEIGHT, 0.0])
    tip_drop = max(4.67 * paw_rot[5], -1.3 * paw_rot[5], 0.0)
    ankle[1] = max(ankle[1], SOLE_Y + scale * (PAW_HEIGHT * paw_rot[4] + tip_drop))
    dx, dy, dz = scale3(sub3(ankle, origin), 1.0 / scale)
    roll = math.degrees(math.atan2(dx, -dy))
    down = math.hypot(dx, dy)
    upper, lower = (7.6, FOREARM) if front else (8.0, SHIN)
    if not front:
        extension = smooth(span(math.hypot(down, dz), 7.5, 16.0))
        hock = math.atan2(-dz, down) - math.radians(lerp(48.0, 16.0, extension))
        down -= METATARSUS * math.cos(hock)
        dz += METATARSUS * math.sin(hock)
    distance = math.hypot(down, dz)
    reach = min(upper + lower - 0.02, max(abs(upper - lower) + 0.02, distance))
    cosine = (reach ** 2 - upper ** 2 - lower ** 2) / (2.0 * upper * lower)
    bend = math.acos(max(-1.0, min(1.0, cosine))) * (-1 if front else 1)
    pitch = math.atan2(-dz, down) - math.atan2(lower * math.sin(bend), upper + lower * cosine)

    def segment(name, point, angle, length):
        rotation = author.euler([math.degrees(angle), 0.0, roll])
        parts[name] = (point, rotation, [scale] * 3)
        return add3(point, kit.apply3([0.0, -length * scale, 0.0], rotation))

    knee = segment(f"leg_{code}_u", origin, pitch, upper)
    wrist = segment(f"leg_{code}_l", knee, pitch + bend, lower)
    if not front:
        wrist = segment(f"hock_{code}", wrist, hock, METATARSUS)
    parts[f"paw_{code}"] = (wrist, paw_rot, [scale] * 3)
    return add3(wrist, kit.apply3([0.0, -PAW_HEIGHT * scale, 0.8 * scale], paw_rot))


def lion_skeleton(idx, t):
    kin = _lion_root_kinematics(idx, t)
    s = kin["scale"]
    if s <= 1e-4:
        return {"visible": False, "kin": kin, "parts": {}, "mouth": kin["pos"],
                "saddle": [kin["pos"][0], kin["pos"][1] + 4.5, kin["pos"][2]],
                "saddle_rot": kit.IDENTITY, "paws": {}}

    root_pos = kin["pos"]
    root_rot = author.euler([kin["pitch"], kin["yaw"], kin["roll"]])

    def child_tf(parent_p, parent_r, local_off, local_rot):
        wp = add3(parent_p, kit.apply3(scale3(local_off, s), parent_r))
        wr = author.mul3(local_rot, parent_r)
        return wp, wr

    flex = kin["flex"]
    chest_p, chest_r = child_tf(root_pos, root_rot, [0.0, 0.4, 2.5], author.euler([-0.46 * flex, 0.0, 0.0]))
    hip_p, hip_r = child_tf(root_pos, root_rot, [0.0, 0.2, -3.5], author.euler([0.54 * flex, 0.0, 0.0]))

    gallop_head_bob = -7.5 * math.sin(kin["gphase"] * math.tau) * kin["gw"]
    neck_pitch = -22.0 + 0.35 * flex - 0.32 * kin["pitch"] + gallop_head_bob
    neck_p, neck_r = child_tf(chest_p, chest_r, [0.0, 2.6, 8.2], author.euler([neck_pitch, 0.0, 0.0]))

    head_pitch = 16.0 - 0.28 * kin["pitch"] - 0.4 * gallop_head_bob
    head_p, head_r = child_tf(neck_p, neck_r, [0.0, 2.2, 5.2], author.euler([head_pitch, 0.0, 0.0]))

    mane_flare = 1.0 + 0.12 * kin["flash"] + (0.06 * math.sin(t * 28.0 + idx * 1.7) * kin["gw"])
    mane_c_p, mane_c_r = child_tf(neck_p, neck_r, [0.0, 1.0, 1.8], author.euler([15.0, 0.0, 0.0]))
    mane_o_p, mane_o_r = child_tf(neck_p, neck_r, [0.0, 1.4, 3.8], author.euler([11.0, 0.0, 0.0]))
    jaw_p, jaw_r = child_tf(head_p, head_r, [0.0, -1.6, 1.6], author.euler([kin["jaw"], 0.0, 0.0]))

    mouth_pos = add3(head_p, kit.apply3(scale3(MOUTH_LOCAL, s), head_r))
    saddle_pos = add3(chest_p, kit.apply3(scale3([0.0, 4.7, -3.2], s), chest_r))

    parts = {
        "torso_chest": (chest_p, chest_r, [s, s, s]),
        "torso_hip":   (hip_p, hip_r, [s, s, s]),
        "neck":        (neck_p, neck_r, [s, s, s]),
        "mane_core":   (mane_c_p, mane_c_r, [s * (0.98 + 0.04 * mane_flare)] * 3),
        "mane_outer":  (mane_o_p, mane_o_r, [s * mane_flare, s * mane_flare, s * (0.96 + 0.08 * mane_flare)]),
        "head_upper":  (head_p, head_r, [s, s, s]),
        "jaw_lower":   (jaw_p, jaw_r, [s, s, s]),
    }

    paws = {}
    for code in FOOTFALLS:
        side = 1 if code[1] == "l" else -1
        if code[0] == "f":
            origin, _ = child_tf(chest_p, chest_r, [4.5 * side, -1.6, 5.8], kit.IDENTITY)
        else:
            origin, _ = child_tf(hip_p, hip_r, [4.2 * side, -1.0, -6.2], kit.IDENTITY)
        paws[code] = _leg_pose(idx, t, code, origin, kin, parts)

    tail_wave1 = 26.0 * math.sin(t * 14.0 + idx * 2.1)
    tail_wave2 = 34.0 * math.sin(t * 14.0 - 1.2 + idx * 2.1)
    tail_pitch1 = lerp(-16.0, -14.0 + 18.0 * math.sin(kin["gphase"] * math.tau - 0.8), kin["gw"])
    if kin["mode"] == "sky":
        tail_pitch1 = -30.0
    t1_p, t1_r = child_tf(hip_p, hip_r, [0.0, 2.2, -9.2], author.euler([tail_pitch1, tail_wave1 * 0.45, 0.0]))
    t2_p, t2_r = child_tf(t1_p, t1_r, [0.0, 0.0, -7.2], author.euler([14.0 + 0.35 * tail_wave2, tail_wave2 * 0.65, 0.0]))
    parts["tail_base"] = (t1_p, t1_r, [s, s, s])
    parts["tail_tip"] = (t2_p, t2_r, [s, s, s])

    return {
        "visible": True, "kin": kin, "parts": parts,
        "mouth": mouth_pos, "saddle": saddle_pos, "saddle_rot": chest_r, "paws": paws,
    }


LION_CACHE = [[lion_skeleton(idx, f / KF) for f in range(FRAMES)] for idx in (0, 1)]


def lion_at(idx, t):
    return LION_CACHE[idx][max(0, min(FRAMES - 1, round(t * KF)))]


# ---------------------------------------------------------------- Ball trajectory

def ball_path(t):
    if t <= T_CUT4 + 1e-4:
        return lion_at(0, t)["mouth"]
    if t < T_REFORM - 1e-4:
        return [0.0, -96.0, DEFENDER_Z]
    if t <= T_DISSIPATE:
        return lion_at(0, t)["mouth"]
    rel = lion_skeleton(0, T_DISSIPATE)["mouth"]
    if t <= T_BALL_BOUNCE:
        u = span(t, T_DISSIPATE, T_BALL_BOUNCE)
        y = lerp(rel[1], 2.2, u * u) + 5.0 * u * (1.0 - u)
        x = lerp(rel[0], LAND_BALL_X, smooth(u))
        z = lerp(rel[2], LAND_BALL_Z, ease_out(u, 1.25))
        return [x, max(2.2, y), z]
    if t <= T_BALL_SETTLE:
        u = span(t, T_BALL_BOUNCE, T_BALL_SETTLE)
        hop = 7.2 * 4.0 * u * (1.0 - u)
        x = lerp(LAND_BALL_X, LAND_BALL_X - 0.5, u)
        z = lerp(LAND_BALL_Z, LAND_BALL_Z + 4.5, ease_out(u, 1.35))
        return [x, 2.2 + hop, z]
    u = span(t, T_BALL_SETTLE, T_END)
    return [LAND_BALL_X - 0.5 - 0.6 * u, 2.2 + 1.2 * math.sin(u * math.pi),
            LAND_BALL_Z + 4.5 + 14.0 * ease_in(u, 1.2)]


def ball_track():
    pos_all, spin_all, scale_all, clip_ranges = [], [], [], []
    angle = 0.0
    for nn, start, end in CUTS:
        first = len(pos_all)
        hidden = (nn == "04")
        for f in range(start, end + 1):
            t = f / KF
            if hidden:
                pos_all.append([0.0, -96.0, DEFENDER_Z])
                spin_all.append(author.euler([angle % 360.0, 0.0, 0.0]))
                scale_all.append([0.01, 0.01, 0.01])
            else:
                if t <= T_CUT4 + 1e-4 or (T_REFORM - 1e-4 <= t < T_DISSIPATE):
                    angle += 420.0 / KF
                elif T_DISSIPATE <= t < T_BALL_SETTLE:
                    angle += 780.0 / KF
                else:
                    angle += 660.0 / KF
                pos_all.append(ball_path(t))
                spin_all.append(author.euler([angle % 360.0, 0.0, 0.0]))
                sc = kit.ball_impact_scale(t, T_HIT, squash=1.48, stretch=1.34, hold=0.10, launch_dur=0.18, axis="z")
                if sc == [1.0, 1.0, 1.0]:
                    sq = max(0.28 * pulse(t, T_BALL_BOUNCE, 0.02, 0.07), 0.16 * pulse(t, T_BALL_SETTLE, 0.02, 0.06))
                    sc = [1.0 + 0.52 * sq, 1.0 - sq, 1.0 + 0.52 * sq]
                scale_all.append(sc)
        last = len(pos_all) - 1
        clip_ranges.append((f"{nn}_bl", first, last))
    return pos_all, spin_all, scale_all, clip_ranges


# ---------------------------------------------------------------- Riders (L1 Kidou, L2 Fudou)

def _rider_keys(idx):
    t_land = T_LAND_L1 if idx == 0 else T_LAND_L2
    push = T_PUSH[idx]
    sgn = 1.0 if idx == 0 else -1.0
    arms = base_raion.arms

    def reach(high, low):
        """Throw one arm overhead and trail the other."""
        sides = (("L", -1, high), ("R", 1, low)) if idx == 0 else (("L", -1, low), ("R", 1, high))
        return {f"arm{part}{side}": [0, sign * forward, sign * down] if part == 1 else [0, sign * elbow, 0]
                for side, sign, (down, forward, elbow) in sides for part in (1, 2)}

    return [
        (0.00,          {"waist": [40, 8*sgn, 0],  "chest": [16, -8*sgn, 0], **arms((30, 60, 58), (30, 54, 54))}),
        (0.90,          {"waist": [36, -8*sgn, 0], "chest": [14, 8*sgn, 0],  **arms((28, 54, 52), (30, 60, 58))}),
        (T_COIL,        {"waist": [42, 6*sgn, 0],  "chest": [16, -6*sgn, 0], **arms((28, 60, 60), (28, 60, 60))}),
        (T_TRANSFORM,   {"waist": [50, -6*sgn, 0], "chest": [20, 6*sgn, 0],  **arms((26, 64, 72), (26, 64, 72))}),
        (T_HIT,         {"waist": [34, 8*sgn, 0],  "chest": [12, -8*sgn, 0], **arms((24, 52, 58), (24, 62, 64))}),
        (T_REFORM,      {"waist": [30, 0, 0],      "chest": [12, 0, 0],      **arms((30, 56, 48), (30, 56, 48))}),
        (push - 0.14,   {"waist": [34, 0, 0],      "chest": [14, 0, 0],      **arms((34, 48, 44), (34, 48, 44))}),
        (push - 0.02,   {"waist": [48, 0, 0],      "chest": [22, 0, 0],      **arms((46, -32, 40), (46, -32, 40))}),
        (push + 0.08,   {"waist": [-4, 5*sgn, 0],  "chest": [-10, 0, 0],     **reach((-42, 30, 28), (-20, 34, 34))}),
        (push + 0.20,   {"waist": [36, 10*sgn, 5*sgn], "chest": [27, -6*sgn, 0], **arms((44, 50, 78), (40, 44, 70))}),
        (push + 0.30,   {"waist": [30, 12*sgn, 5*sgn], "chest": [20, -8*sgn, 0], **arms((38, 40, 70), (34, 34, 64))}),
        (push + 0.42,   {"waist": [4, -10*sgn, -5*sgn], "chest": [-6, 8*sgn, 0], **reach((-46, 16, 36), (30, -28, 48))}),
        (t_land - 0.04, {"waist": [14, -4*sgn, 0], "chest": [6, 4*sgn, 0],   **reach((-24, 22, 40), (24, -18, 44))}),
        (t_land,        {"waist": [26, -8*sgn, 2*sgn], "chest": [12, 6*sgn, 0], **arms((40, 30, 56), (38, -20, 58))}),
        (t_land + 0.12, {"waist": [36, -12*sgn, 3*sgn], "chest": [18, 8*sgn, 2*sgn], **arms((44, -22, 62), (34, 44, 44))}),
        (T_END,         {"waist": [20, 14*sgn, 0], "chest": [8, -10*sgn, 0], **arms((48, 32, 64), (48, -22, 62))}),
    ]


def rider_root_pos(idx, t, rig):
    s = rig["scale"]
    t_land = T_LAND_L1 if idx == 0 else T_LAND_L2
    land_pt = LAND_L1 if idx == 0 else LAND_L2

    if t <= T_CUT4 + 1e-4:
        lk = lion_at(idx, t)
        sad, kin = lk["saddle"], lk["kin"]
        jockey_lag = -1.35 * math.cos(kin["gphase"] * math.tau - 0.85) * kin["gw"]
        return [sad[0], sad[1] - rig["hip_y"] + 1.5 * s + jockey_lag, sad[2]]

    if t < T_REFORM:
        return [LION_X[idx], -94.0, DEFENDER_Z]

    if t <= T_DISSIPATE:
        lk = lion_at(idx, t)
        sad = lk["saddle"]
        return [sad[0], sad[1] - rig["hip_y"] + 1.5 * s, sad[2]]

    lk_rel = lion_skeleton(idx, T_DISSIPATE)
    rel_p = [lk_rel["saddle"][0], lk_rel["saddle"][1] - rig["hip_y"] + 1.5 * s, lk_rel["saddle"][2]]
    if t < t_land:
        push = T_PUSH[idx]
        rel_p[1] -= 22.0 * (min(t, push) - T_DISSIPATE)
        air, flight = max(0.0, t - push), t_land - push
        rise = 0.5 * FALL_GRAVITY * flight - rel_p[1] / flight
        u = span(t, T_DISSIPATE, t_land)
        return [lerp(rel_p[0], land_pt[0], u), rel_p[1] + rise * air - 0.5 * FALL_GRAVITY * air * air,
                lerp(rel_p[2], land_pt[2], u)]

    u_out = span(t, t_land, T_END)
    skid = 4.6 * ease_out(span(t, t_land, t_land + 0.14), 2.0) + 12.5 * ease_in(span(u_out, 0.30, 1.0), 1.3)
    hop = 0.8 * math.sin(math.pi * span(u_out, 0.35, 1.0)) if u_out > 0.35 else 0.0
    return [land_pt[0], hop, land_pt[2] + skid]


def rider_track(idx, body_nodes):
    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)],
                          "r": [list(n["r"]) for _ in range(FRAMES)]} for n in body_nodes}
    rig = base_raion.body_rig(body_nodes)
    s, hip_x, ankle_h = rig["scale"], rig["hip"], rig["ankle_h"]
    t_land = T_LAND_L1 if idx == 0 else T_LAND_L2
    sgn = 1.0 if idx == 0 else -1.0

    # Apply pose keys
    pose_keys = _rider_keys(idx)
    names = sorted({nm for _, p in pose_keys for nm in p})
    for nm in names:
        keys = [(k(t), p[nm]) for t, p in pose_keys if nm in p]
        for f, eul in enumerate(kit.pose_track(keys, FRAMES)):
            joints[nm]["r"][f] = author.euler(eul)

    push = T_PUSH[idx]
    lead = "L" if idx == 0 else "R"
    air_feet, air_toes = {}, {}
    for side, sign, z_off, t_touch in (("L", 1.0, -2.2, t_land + 0.04), ("R", -1.0, 2.6, t_land)):
        tuck = (3.7, 2.6) if side == lead else (4.6, 0.4)
        air_feet[side] = kit.pose_track([(k(t), [sign * x, rig["hip_y"] - y * s, z * s]) for t, x, y, z in (
            (push, 5.5 * max(0.85, s), 4.4, -2.0),
            (push + 0.08, hip_x + 0.8 * s, 8.3, -3.0),
            (push + 0.20, hip_x + 0.9 * s, *tuck),
            (push + 0.30, hip_x + 1.0 * s, tuck[0] + 0.3, tuck[1]),
            (push + 0.42, hip_x + 1.4 * s, 7.6 if side == lead else 5.6, 0.6 * z_off))]
            + [(k(t_touch), [sign * (hip_x + 1.5 * s), ankle_h, z_off * s])], FRAMES)
        air_toes[side] = kit.pose_track([(k(t), [pitch, 0.0, 0.0]) for t, pitch in (
            (push, 20.0), (push + 0.08, 52.0), (push + 0.24, 24.0), (t_touch, 2.0))], FRAMES)

    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = rider_root_pos(idx, t, rig)
        yaw_deg = 0.0
        if t >= t_land + 0.08:
            yaw_deg = lerp(0.0, -14.0 * sgn, smooth(span(t, t_land + 0.08, t_land + 0.48)))
        joints["root"]["r"][f] = kit.yaw(yaw_deg)

        dy = -0.9 - 5.4 * pulse(t, t_land + 0.12, 0.12, 0.40) - 2.0 * pulse(t, push, 0.18, 0.08)
        if t >= t_land + 0.42:
            dy = lerp(dy, -1.4, smooth(span(t, t_land + 0.42, t_land + 0.65)))
        joints["waist"]["t"][f][1] = rig["waist_y"] + dy * s

        if t < T_COIL:
            kin = lion_at(idx, t)["kin"]
            ang = kin["gphase"] * math.tau
            pump_x = 15.0 * math.sin(ang - 0.45) * kin["gw"]
            roll_z = 7.5 * math.sin(ang + 0.3) * kin["gw"] * sgn
            twist_y = 9.0 * math.cos(ang) * kin["gw"] * sgn
            joints["waist"]["r"][f] = author.mul3(author.euler([pump_x, twist_y * 0.5, roll_z]), joints["waist"]["r"][f])
            joints["chest"]["r"][f] = author.mul3(author.euler([-0.4 * pump_x, -twist_y, -0.5 * roll_z]), joints["chest"]["r"][f])
            for side, s_el in (("L", -1.0), ("R", 1.0)):
                flex_el = s_el * (16.0 * math.sin(ang - 0.45)) * kin["gw"]
                joints[f"arm2{side}"]["r"][f] = author.mul3(author.euler([0.0, flex_el, 0.0]), joints[f"arm2{side}"]["r"][f])
        elif T_CUT4 <= t < T_REFORM:
            # Keep offstage flight limbs animated smoothly so no clip contains static dead frames.
            ang = t * 14.0
            joints["waist"]["r"][f] = author.mul3(author.euler([12.0 * math.sin(ang), 6.0 * math.cos(ang), 0.0]), joints["waist"]["r"][f])
            joints["chest"]["r"][f] = author.mul3(author.euler([-8.0 * math.sin(ang), -8.0 * math.cos(ang), 0.0]), joints["chest"]["r"][f])

        rp = joints["root"]["t"][f]
        rr_inv = kit.transpose(joints["root"]["r"][f])

        def to_local(wp):
            return kit.apply3(sub3(wp, rp), rr_inv)

        if t < push:
            w_out = 5.5 * max(0.85, s)
            y_loc = rig["hip_y"] - 4.4 * s
            z_b = -2.0 * s
            if t < T_COIL:
                kin = lion_at(idx, t)["kin"]
                y_loc += 0.65 * math.sin(kin["gphase"] * math.tau) * kin["gw"]
                z_b += 0.55 * math.cos(kin["gphase"] * math.tau) * kin["gw"]
            for side, sign in (("L", 1.0), ("R", -1.0)):
                base_raion.solve_leg_ik(joints, side, f, [sign * w_out, y_loc, z_b], [sign * 0.62, 0.28, 0.72],
                                        air_foot_euler=[20.0, -sign * 10.0, 0.0], air_weight=1.0)
        elif t < t_land + 0.04:
            for side, sign, t_touch in (("L", 1.0, t_land + 0.04), ("R", -1.0, t_land)):
                u = smooth(span(t, push, push + 0.22))
                pole = [sign * lerp(0.62, 0.18, u), lerp(0.28, 0.34, u), lerp(0.72, 0.92, u)]
                base_raion.solve_leg_ik(joints, side, f, air_feet[side][f], pole, air_foot_euler=air_toes[side][f],
                                        air_weight=1.0 - smooth(span(t, t_touch - 0.10, t_touch)))
        else:
            u_push = span(t, t_land + 0.10, T_END)
            for side, sign, z_off in (("L", 1.0, -2.2), ("R", -1.0, 2.6)):
                step_z = 3.6 * s * math.sin((u_push * 1.25 + (0.0 if side == "L" else 0.5)) * math.tau) * smooth(u_push)
                step_y = max(0.0, 2.5 * s * math.sin((u_push * 1.25 + (0.0 if side == "L" else 0.5)) * math.tau)) * smooth(u_push)
                wf = [rp[0] + sign * (hip_x + 1.5 * s), ankle_h + step_y, rp[2] + z_off * s * (1.0 - 0.5 * u_push) + step_z]
                base_raion.solve_leg_ik(joints, side, f, to_local(wf), [sign * 0.18, 0.34, 0.92],
                                        air_foot_euler=[16.0, 0.0, 0.0], air_weight=clamp_u(step_y / (2.0 * s)))

        # Gaze
        if t < T_DISSIPATE:
            gaze = [0.0, 14.0, DEFENDER_Z + 140.0]
        elif t < t_land + 0.25:
            bp = ball_path(t)
            gaze = [bp[0], bp[1] + 2.0, max(bp[2], rp[2] + 8.0)]
        else:
            gaze = [0.0, 12.0, LAND_L1[2] + 60.0]
        joints["head"]["r"][f] = base_raion.safe_look_at(joints, f, gaze)

    # Secondary cape & hair physics
    bind = {n["name"]: list(n["r"]) for n in body_nodes}
    for f in range(FRAMES):
        t = f / KF
        p0 = joints["root"]["t"][max(0, f - 1)]
        p1 = joints["root"]["t"][min(FRAMES - 1, f + 1)]
        speed = math.hypot(p1[0] - p0[0], p1[2] - p0[2]) * (KF * 0.5)
        vel_y = (p1[1] - p0[1]) * (KF * 0.5)
        billow = min(66.0, 8.0 + speed * 0.50 + max(0.0, -vel_y) * 0.65)
        if t < T_DISS_END:
            billow = max(billow, 58.0)
        fl1 = (4.5 + 0.07 * speed) * math.sin(t * 18.0 + idx * 1.4)
        fl2 = (7.5 + 0.12 * speed) * math.sin(t * 18.0 - 1.1 + idx * 1.4)
        sway = 4.5 * math.sin(t * 9.5 + idx)
        m1 = max(4.0, min(68.0, billow + fl1))
        m2 = max(-10.0, min(44.0, 0.36 * billow + fl2))
        hd = max(0.0, min(38.0, 0.40 * billow + 0.45 * fl1))
        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(author.euler([0.0, sway, m1]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(author.euler([0.0, sway * 0.8, m2]), bind["mant2"])
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(author.euler([0.0, 0.0, hd]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = author.mul3(author.euler([0.0, 0.0, sign * 0.25 * hd]), bind[side])

    return [joints[n["name"]] for n in body_nodes]


# ---------------------------------------------------------------- Opponent (L3: Panic -> Blasted Spinning -> Smoking)

def _hands_on_head(tremble=0.0):
    return {
        "arm1L": [-85.0 + tremble, -20.0, 50.0],
        "arm2L": [0.0, -115.0, 0.0],
        "arm1R": [-85.0 - tremble, 20.0, -50.0],
        "arm2R": [0.0, 115.0, 0.0],
    }


DEFENDER_KEYS = [
    (0.00,             {"waist": [10, 0, 0],    "chest": [4, 0, 0],    **base_raion.arms((54, 16, 46), (54, 16, 46))}),
    (T_PANIC_START - 0.04, {"waist": [12, 0, 0], "chest": [6, 0, 0],   **base_raion.arms((50, 20, 52), (50, 20, 52))}),
    (T_PANIC_START + 0.22, {"waist": [-14, 0, 0], "chest": [-10, 0, 0], **_hands_on_head(0.0)}),
    (T_PANIC_START + 0.44, {"waist": [-16, 4, -3], "chest": [-10, -4, 3], **_hands_on_head(4.0)}),
    (T_COIL + 0.18,    {"waist": [-18, -4, 3],  "chest": [-12, 4, -3], **_hands_on_head(-4.0)}),
    (T_HIT - 0.08,     {"waist": [8, -4, 4],    "chest": [7, 4, 0], "head": [6, 0, 0], **_hands_on_head()}),
    (T_HIT + 0.04,     {"waist": [-15, 0, 4],   "chest": [-12, 0, 0], "head": [-12, 0, 0], **base_raion.arms((8, 6, 18), (8, -8, 20))}),
    (T_LAUNCH + 0.10,  {"waist": [-14, 8, -4],  "chest": [-8, 7, 0], "head": [-9, 5, 0], **base_raion.arms((18, 28, 24), (30, 12, 18))}),
    (T_LAUNCH + 0.28,  {"waist": [24, -9, 5],   "chest": [16, 4, 0], "head": [17, -6, 0], **base_raion.arms((48, 18, 74), (35, 28, 76))}),
    (T_LAUNCH + 0.48,  {"waist": [10, 12, 3],   "chest": [6, -6, 0], "head": [6, 8, 0], **base_raion.arms((22, 28, 52), (45, 26, 86))}),
    (T_LAUNCH + 0.66,  {"waist": [-9, -7, 3],   "chest": [-4, 6, 1], "head": [-5, -8, 0], **base_raion.arms((8, -14, 24), (15, -18, 35))}),
    (T_DF_SLAM - 0.06, {"waist": [9, 2, 0],     "chest": [6, 0, 0], "head": [18, 0, 0], **base_raion.arms((12, 16, 24), (23, 8, 30))}),
    (T_DF_SLAM,        {"waist": [0, 0, 0],     "chest": [0, 0, 0], "head": [3, 0, 0], **base_raion.arms((21, 4, 15), (31, 2, 20))}),
    (T_DF_SLAM + 0.10, {"waist": [9, 0, -2],    "chest": [9, 0, 0], "head": [13, -5, 0], **base_raion.arms((27, 28, 44), (28, 17, 37))}),
    (T_DF_BOUNCE,      {"waist": [1, 0, 0],     "chest": [0, 0, 0], "head": [2, -12, 0], **base_raion.arms((32, 1, 18), (38, 0, 16))}),
    (T_REFORM,         {"waist": [1, 0, 0],     "chest": [0, 0, 0], "head": [2, -18, 0], **base_raion.arms((30, 0, 14), (40, 0, 14))}),
]


ZAPS = (T_HIT + 0.06, T_LAUNCH + 0.16, T_LAUNCH + 0.36, T_LAUNCH + 0.56, T_DF_SLAM - 0.12)
AFTERSHOCKS = (T_DF_BOUNCE, T_LAND_L2 + 0.06, T_END - 0.16, T_END - 0.06)


def shock(t):
    return max(pulse(t, beat, .055, .12) for beat in ZAPS)


def aftershock(t):
    return max((1 - .16 * i) * pulse(t, beat, .06, .14) for i, beat in enumerate(AFTERSHOCKS))


def defender_world_pos(t):
    retreat = smooth(span(t, T_PANIC_START + 0.04, T_PANIC_START + 0.44))
    return [0, 0, DEFENDER_Z + 3.2 * retreat]


def defender_center(t):
    contact = DEFENDER_Z + 3.2
    if t < T_LAUNCH:
        recoil = smooth(span(t, T_HIT, T_LAUNCH))
        return [0, 7 + 5 * recoil, contact + 4 * recoil]
    if t < T_DF_SLAM:
        u = span(t, T_LAUNCH, T_DF_SLAM)
        height = lerp(12, 3, u) + 46 * 4 * u * (1 - u)
        return [0, height, lerp(contact + 4, SLAM_CENTER_Z, u)]
    dt = t - T_DF_SLAM
    bounce = 0
    for start, length, height in ((0, .18, 4.2), (.18, .12, .85)):
        u = span(dt, start, start + length)
        bounce += height * 4 * u * (1 - u)
    return [0, 3 + bounce, SLAM_CENTER_Z + DEFENDER_SKID * ease_out(span(dt, 0, .28), 2)]


def defender_rotation(t):
    if t < T_LAUNCH:
        return author.euler([-22 * smooth(span(t, T_HIT, T_LAUNCH)), 180, 0])
    if t < T_DF_SLAM:
        u = span(t, T_LAUNCH, T_DF_SLAM)
        # Spin fastest in the tuck. Carry angular momentum through the extension.
        spin = .47 * u + .53 * smooth(span(u, .07, .69))
        pitch = -22 - 428 * spin
        twist = math.sin(math.pi * u)
        return author.euler([pitch, 180 + 42 * twist, 16 * math.sin(math.tau * u) - 7 * shock(t)])
    rock = pulse(t, T_DF_SLAM + 0.10, .10, .10) - .28 * pulse(t, T_DF_BOUNCE, .06, .07)
    return author.euler([-90 + 8 * rock, 180, 0])


def electrify(joints, f, t):
    zap = shock(t)
    twitch = aftershock(t)
    if not zap and not twitch:
        return
    side = 1 if min(range(len(ZAPS)), key=lambda i: abs(t - ZAPS[i])) % 2 == 0 else -1
    for name, angles in (("waist", [-12, 0, 6 * side]), ("chest", [-13, 5 * side, -8 * side]),
                         ("head", [-14, -9 * side, 7 * side])):
        rot = joints[name]["r"]
        rot[f] = author.mul3(author.euler(scale3(angles, zap - .34 * twitch)), rot[f])
    for suffix, sign in (("L", 1), ("R", -1)):
        strength = zap * (.90 + .10 * sign * side)
        shoulder = joints["arm1" + suffix]["r"]
        elbow = joints["arm2" + suffix]["r"]
        wrist = joints["arm3" + suffix]["r"]
        shoulder[f] = kit.blend_rotation(shoulder[f], author.euler([-55, -sign * 9, sign * (23 + 15 * sign * side)]), strength)
        shoulder[f] = author.mul3(author.axis(1, -sign * 14 * twitch), shoulder[f])
        elbow[f] = kit.blend_rotation(elbow[f], author.axis(1, -sign * (46 + 26 * sign * side)), strength)
        wrist[f] = author.axis(2, -sign * (38 * strength + 17 * twitch))


def grip_head(joints, f, suffix, sign, weight):
    arm, forearm, hand = (joints[f"arm{i}{suffix}"] for i in (1, 2, 3))
    upper = abs(forearm["t"][f][0])
    lower = abs(hand["t"][f][0]) + .9
    head = joints["head"]
    palm = add3(head["t"][f], kit.apply3([sign * 2.55, 3.05, .85], head["r"][f]))
    reach = sub3(palm, arm["t"][f])
    axis = kit.unit(reach)
    pole = [sign, 0, .72]
    bend = kit.unit(sub3(pole, scale3(axis, kit.dot(pole, axis))))
    distance = min(upper + lower - .01, math.sqrt(kit.dot(reach, reach)))
    along = (upper ** 2 - lower ** 2 + distance ** 2) / (2 * distance)
    elbow = add3(scale3(axis, along), scale3(bend, math.sqrt(upper ** 2 - along ** 2)))
    x = scale3(elbow, sign / upper)
    y = kit.unit(kit.cross(sub3(reach, elbow), x))
    flex = math.acos((distance ** 2 - upper ** 2 - lower ** 2) / (2 * upper * lower))
    arm["r"][f] = kit.blend_rotation(arm["r"][f], kit.basis(x, y, kit.cross(x, y)), weight)
    forearm["r"][f] = kit.blend_rotation(forearm["r"][f], author.axis(1, -sign * math.degrees(flex)), weight)


def defender_track(body_nodes):
    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)],
                          "r": [list(n["r"]) for _ in range(FRAMES)]} for n in body_nodes}
    rig = base_raion.body_rig(body_nodes)
    s, ankle_h, hip_x = rig["scale"], rig["ankle_h"], rig["hip"]

    names = sorted({nm for _, p in DEFENDER_KEYS for nm in p})
    for nm in names:
        keys = [(k(t), p[nm]) for t, p in DEFENDER_KEYS if nm in p]
        for f, eul in enumerate(kit.pose_track(keys, FRAMES)):
            joints[nm]["r"][f] = author.euler(eul)

    for f in range(FRAMES):
        t = f / KF
        panic = smooth(span(t, T_PANIC_START + 0.06, T_PANIC_START + 0.30))
        brace = smooth(span(t, T_COIL + 0.24, T_HIT - 0.06))
        recoil = smooth(span(t, T_HIT, T_LAUNCH))
        knees = lerp(1.3 + 2.3 * panic + 1.1 * brace, .8, recoil)
        waist = joints["waist"]
        waist["t"][f][1] = rig["waist_y"] - knees * s
        if t < T_HIT:
            waist["t"][f][0] = .38 * panic * math.sin(t * 26)
            joints["head"]["r"][f] = author.euler([8 * panic + 10 * brace, 6 * panic * math.sin(t * 12), 0])
        electrify(joints, f, t)
        rot = defender_rotation(t)
        joints["root"]["r"][f] = rot
        if t < T_HIT:
            joints["root"]["t"][f] = defender_world_pos(t)
        else:
            pivot = kit.apply3([0, rig["hip_y"] - .8 * s, 0], rot)
            centered = sub3(defender_center(t), pivot)
            joints["root"]["t"][f] = lerp3(defender_world_pos(t), centered, recoil)

        for suffix, sign in (("L", 1), ("R", -1)):
            if t < T_HIT:
                grip = smooth(span(t, T_PANIC_START + 0.08, T_PANIC_START + 0.26)) * (1 - smooth(span(t, T_HIT - 0.06, T_HIT)))
                if grip:
                    grip_head(joints, f, suffix, sign, grip)
                step = span(t, T_PANIC_START + (0.04 if sign == 1 else 0.24), T_PANIC_START + (0.24 if sign == 1 else 0.44))
                lift = math.sin(math.pi * step)
                z = 3.2 * (smooth(span(t, T_PANIC_START + 0.04, T_PANIC_START + 0.44)) - smooth(step)) - sign * 1.6
                target = [sign * (hip_x + (1.4 + 1.4 * smooth(step)) * s), ankle_h + lift * 2 * s, z]
                base_raion.solve_leg_ik(joints, suffix, f, target, [sign * .18, .24, .94])
                continue
            if t < T_DF_SLAM:
                zap = shock(t)
                tuck = pulse(t, T_LAUNCH + 0.34 + .05 * sign, .22, .30) * (1 - .65 * zap)
                kick = sign * math.sin((t - T_HIT) * 11) * (1 - zap)
                trail = pulse(t, T_LAUNCH + 0.14, .12, .18)
                brace = smooth(span(t, T_DF_SLAM - 0.18, T_DF_SLAM))
                stretch = 8 - 4.4 * tuck + .8 * kick - 1.5 * brace
                spread = 1.6 + 1.6 * zap
                reach = .6 + 3.2 * tuck + 2.2 * kick - 2 * trail + 3.5 * brace
                toe = 14 + 18 * zap
            else:
                twitch = aftershock(t - (.04 if sign == 1 else 0))
                bounce = pulse(t, T_DF_SLAM + 0.08 + .02 * sign, .14, .15)
                stretch = 8.45 - 2.5 * bounce - 1.2 * twitch
                spread = 1.8
                reach = .2 + (5.3 + sign) * bounce + 1.5 * twitch
                toe = 10 + 22 * twitch
            target = [sign * (hip_x + spread * s), rig["hip_y"] - (.8 + stretch) * s, reach * s]
            base_raion.solve_leg_ik(joints, suffix, f, target, [sign * .22, .32, .92],
                                     air_foot_euler=[toe, sign * 12, 0], air_weight=1)

    return [joints[n["name"]] for n in body_nodes]


def player_motion(body_nodes):
    actors = (rider_track(0, body_nodes), rider_track(1, body_nodes), defender_track(body_nodes))
    frames, clips = [], []
    for actor, role in enumerate(("at_s0", "at_s1", "df_s0")):
        for nn, start, end in CUTS:
            # Hide off-camera actors strictly on cut boundaries (kf 0) with full-rate tracks.
            hidden_root = (nn in ("00", "01")) if role == "df_s0" else (nn in ("02", "04"))
            first = len(frames)
            for f in range(start, end + 1):
                frames.append((actor, f, hidden_root))
            last = len(frames) - 1
            clips.append((f"{nn}_{role}", first, last, SPEED * CUT_RATES.get(nn, 1)))
    joints = []
    for i, node in enumerate(body_nodes):
        rest_root = [0.0, -96.0, DEFENDER_Z]
        is_root = (node["name"] == "root")
        joints.append({
            "t": [rest_root if (hidden and is_root) else actors[a][i]["t"][f] for a, f, hidden in frames],
            "r": [actors[a][i]["r"][f] for a, f, _ in frames],
        })
    return author.build_ctb(clips), author.build_nsbca("pcm", len(frames), joints)


# ---------------------------------------------------------------- Cinematography

def _dual_jolt(f, beat, eye_amp, look_amp, decay=2.4, length=10):
    e_d, l_d = kit.shake_dual(f, beat, eye_amp, look_amp, decay=decay, length=length)
    dt = f - beat
    if 0 <= dt <= 5:
        sgn = 1.0 if int(round(f)) % 2 == 0 else -1.0
        k_j = eye_amp * 0.65 * math.exp(-dt / 2.2)
        e_d = add3(e_d, [sgn * k_j, -sgn * k_j * 0.65, 0.0])
        l_d = add3(l_d, [-sgn * k_j * 0.55, sgn * k_j * 0.45, 0.0])
    return e_d, l_d


def camera_at(cut_nn, t):
    a, c_end = CUT_MAP[cut_nn]
    u = span(t, a, c_end)
    l0 = lion_at(0, t)["kin"]["pos"]
    l1 = lion_at(1, t)["kin"]["pos"]
    mid_z = 0.5 * (l0[2] + l1[2])

    # Rise past the manes to reveal both riders.
    if cut_nn == "00":
        e1, l1_d = _dual_jolt(t * KF, T_ROAR_1 * KF, 2.2, 1.5, decay=2.4, length=8)
        e2, l2_d = _dual_jolt(t * KF, T_ROAR_2 * KF, 2.0, 1.4, decay=2.4, length=8)
        thump = max((pulse(t, st, 0.02, 0.09) for idx in (0, 1) for st, _, _ in CONTACTS[idx]["fr"]), default=0.0)
        eye = add3([lerp(8.0, -8.0, smooth(u)), lerp(19.0, 52.0, smooth(u)) - 1.8 * thump,
                    mid_z + lerp(92.0, 82.0, smooth(u))], add3(e1, e2))
        look = add3([0.0, 16.0, mid_z + 4.0], add3(l1_d, l2_d))
        return eye, look

    # Cut 01: Close side tracking sweeping round to a dramatic rear-3/4 chase angle!
    if cut_nn == "01":
        thump = max((pulse(t, st, 0.02, 0.09) for idx in (0, 1) for st, _, _ in CONTACTS[idx]["bl"]), default=0.0)
        ang = lerp(math.radians(38.0), math.radians(146.0), smooth(u))
        rad = lerp(83.0, 78.0, smooth(u))
        eye = [rad * math.sin(ang), lerp(44.0, 25.0, smooth(u)) - 1.6 * thump, mid_z + rad * math.cos(ang)]
        look = [0.0, 16.0, mid_z + 8.0]
        return eye, look

    if cut_nn == "02":
        dp = defender_world_pos(t)
        if u < 0.38:
            su = smooth(u / 0.38)
            eye = [lerp(0.0, -8.0, su), lerp(24.0, 17.5, su), lerp(DEFENDER_Z - 62.0, DEFENDER_Z - 32.0, su)]
            look = [0.0, lerp(14.5, 17.4, su), dp[2]]
            return eye, look
        pu = ease_out((u - 0.38) / 0.62, 1.75)
        shiver = 0.55 * math.sin(t * 54.0) * pu
        eye = [lerp(-8.0, 6.5, pu) + shiver, lerp(17.5, 16.5, pu), lerp(DEFENDER_Z - 32.0, DEFENDER_Z - 23.5, pu)]
        look = [dp[0], 17.4, dp[2]]
        return eye, look

    # Swing high enough to separate the two bolts before contact (moving continuously from kf 0!).
    if cut_nn == "03":
        e1, l1_d = _dual_jolt(t * KF, T_TRANSFORM * KF, 2.6, 1.8, decay=2.2, length=7)
        e2, l2_d = _dual_jolt(t * KF, T_HIT * KF, 5.2, 3.6, decay=2.6, length=12)
        sweep = 0.20 * u + 0.80 * smooth(span(t, a, T_HIT + 0.08))
        rise = smooth(span(t, T_HIT, c_end))
        eye = add3([-68.0 * sweep - 8.0 * u, 20.0 + 30.0 * sweep - 16.0 * rise,
                    DEFENDER_Z + lerp(69.0, 31.0, sweep)], add3(e1, e2))
        center = defender_center(t)
        follow = smooth(span(t, T_HIT - 0.14, T_LAUNCH))
        leap = pulse(t, T_POUNCE + 0.06, 0.20, 0.18)
        look = add3([0.0, lerp(13.0 + 9.0 * leap, center[1], follow),
                     lerp(DEFENDER_Z - 11.0 + 7.0 * leap, center[2], follow)], add3(l1_d, l2_d))
        return eye, look

    # Follow the hip through the flip, then hold the turf in frame without stalling.
    if cut_nn == "04":
        e_s, l_s = _dual_jolt(t * KF, T_DF_SLAM * KF, 4.6, 3.2, decay=2.6, length=10)
        center = defender_center(t)
        fall = smooth(span(t, lerp(a, T_DF_SLAM, 0.42), T_DF_SLAM))
        swing = smooth(span(t, a, c_end))
        eye = add3([lerp(46.0, 56.0, swing), lerp(39.0, 16.0, fall) - 2.0 * u,
                    lerp(SLAM_CENTER_Z - 65.0, SLAM_CENTER_Z - 20.0, swing)], e_s)
        look = add3([0.0, max(5.0, center[1] + 1.0), center[2] + lerp(4.0, -1.0, fall)], l_s)
        return eye, look

    # Follow both riders, easing across the staggered footfalls into forward carry-out.
    rig = {"scale": 1.0, "hip_y": 10.6}
    mid = [0.0, 0.0, 0.0]
    for offset, weight in ((-.08, .25), (0, .5), (.08, .25)):
        sample = max(T_REFORM + .03, t + offset)
        riders = [rider_root_pos(i, sample, rig) for i in (0, 1)]
        pair = lerp3(*riders, .5)
        pair[1] += .3 * abs(riders[0][1] - riders[1][1])
        mid = add3(mid, scale3(pair, weight))

    arc = smooth(span(t, a, T_DISS_END))
    descend = smooth(span(t, T_DISSIPATE, T_LAND_L2))
    settle = smooth(span(t, T_LAND_L1, c_end))
    look_z = lerp(mid[2] + 4.0, LAND_Z + 6.0 * settle, descend)
    look = [0.0, mid[1] + 8.0 + 3.0 * descend - settle, look_z]
    eye = [lerp(-18.0, -27.0, arc) + 20.0 * descend + 8.0 * settle,
           mid[1] + lerp(-16.0, 16.0, smooth(span(t, T_REFORM, T_DISS_END))) + 4.0 * descend,
           lerp(mid[2] + 95.0 - 14.0 * arc, LAND_Z + 73.0, descend) - 6.0 * settle
           + 12.0 * pulse(t, T_LAND_L1 - .04, .34, .30)]
    for beat, e_amp, l_amp, length in ((T_REFORM, 2.2, 1.4, 7), (T_DISSIPATE, 3.6, 2.4, 9),
                                       (T_LAND_L1, 2.2, 1.5, 7), (T_LAND_L2, 1.6, 1.1, 6)):
        e_d, l_d = _dual_jolt(t * KF, beat * KF, e_amp, l_amp, decay=2.4, length=length)
        eye = add3(eye, e_d)
        look = add3(look, l_d)
    return eye, look


def camera_roll(cut_nn, t):
    if cut_nn == "00":
        return lerp(-6.0, 5.5, smooth(span(t, *CUT_MAP["00"])))
    if cut_nn == "01":
        return lerp(7.0, -9.5, smooth(span(t, *CUT_MAP["01"])))
    if cut_nn == "02":
        return 7.5 * pulse(t, T_COIL - 0.14, 0.30, 0.25)
    if cut_nn == "03":
        return -16.8 * pulse(t, T_HIT + 0.06, 0.10, 0.38)
    if cut_nn == "04":
        return 11.5 * pulse(t, T_DF_SLAM + 0.04, 0.08, 0.26)
    if cut_nn == "05":
        return -9.5 * pulse(t, T_DISSIPATE + 0.06, 0.08, 0.32)
    return 0.0


def primary_eye(f):
    t = f / KF
    for nn, start, end in CUTS:
        if start <= f < end:
            return camera_at(nn, t)[0]
    return camera_at(CUTS[-1][0], t)[0]


# ---------------------------------------------------------------- 3D Effect Meshes & Part Container

class Part:
    def __init__(self, name, texture, polygons, poly_id, scroll_v=0.0, frames=FRAMES, **material):
        self.name = name
        self.texture = texture
        self.polygons = polygons
        self.poly_id = poly_id
        self.scroll_v = scroll_v
        self.material = material
        self.t = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.r = [kit.IDENTITY for _ in range(frames)]
        self.s = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.alpha = [0] * frames

    def show(self, f, pos, rot, scale, alpha, max_alpha=28):
        a = max(0, min(max_alpha, round(alpha)))
        if a <= 0:
            return
        self.t[f] = list(pos)
        self.r[f] = list(rot)
        self.s[f] = [scale, scale, scale] if isinstance(scale, (int, float)) else list(scale)
        self.alpha[f] = a

    def billboard(self, f, pos, eye, scale, alpha, spin=0.0):
        self.show(f, pos, kit.billboard(pos, eye, spin), scale, alpha)


def lightning_strip(points, width, color):
    edges = []
    for x, z, thickness in points:
        half = thickness * width * .5
        edges.append([((x - half, 0, z), (0, 1), color), ((x + half, 0, z), (1, 1), color)])
    return [[*a, (b[1][0], (1, 0), color), (b[0][0], (0, 0), color)] for a, b in zip(edges, edges[1:])]


def twin_bolt(length, width, idx):
    color = (.62, .94, 1) if idx == 0 else (1, .84, .36)
    points = [(0, 0, .05), (-4, .26, .85), (5, .32, .94), (-5, .57, 1.05),
              (4, .63, 1.18), (-1, .91, .85), (0, 1, .04)]
    path = [(x, length * z, w) for x, z, w in points]
    fork = [(-13, .22 * length, .04), (-7, .39 * length, .38), (-11, .40 * length, .32), path[3]]
    return lightning_strip(path, width, color) + lightning_strip(fork, width * .6, color)


def shock_arcs(idx):
    color = (.58, .94, 1) if idx == 0 else (1, .87, .32)
    bolts = []
    for side in (-1, 1):
        offset = 1.6 * side * (-1 if idx else 1)
        path = [(side * x, y + offset, w) for x, y, w in (
            (2, -12, .06), (7, -5, .8), (4, -4, .7), (10, 3, 1),
            (6, 2, .95), (8, 9, .75), (3, 13, .06))]
        bolts += lightning_strip(path, 3.8, color)
    return bolts


def bridge_arc_mesh(width=4.2, seed=0.0, rgb=(0.86, 0.98, 1.0)):
    """Jagged horizontal lightning bridge spanning -14.5..+14.5 between the two galloping lions."""
    return base_raion.zigzag_bolt_3d([-13.0, 0.0, 0.0], [13.0, 0.0, 0.0], segs=4, amp=3.2, width=width, seed=seed, fork=True, rgb=rgb)


def speed_tunnel_mesh():
    # Taper both ends so the reverse angle still fills the frame.
    walls = []

    def edge(i, radius, z, v):
        angle = math.tau * i / 16
        tint = (.42, .48, .66) if not radius else (1, 1, 1)
        return ((radius * math.cos(angle), radius * math.sin(angle), z), (i / 4, v), tint)

    for i in range(16):
        for sign in (-1, 1):
            a = edge(i, 132, 132 * sign, 1.5 * sign)
            b = edge(i + 1, 132, 132 * sign, 1.5 * sign)
            walls.append([a, b, edge(i + .5, 0, 234 * sign, 0)])
        walls.append([edge(i, 132, -132, -1.5), edge(i + 1, 132, -132, -1.5),
                      edge(i + 1, 132, 132, 1.5), edge(i, 132, 132, 1.5)])
    return walls


# ---------------------------------------------------------------- Lion models

def _compress_scale_fx16(motion_bytes):
    doc = nsbca.parse(motion_bytes)
    for node in doc["anims"][0]["nodes"]:
        for channel in node.get("s", []):
            if "values" in channel:
                channel["fx16"] = all(-32768 <= v < 32768 for pair in channel["values"] for v in pair)
    return nsbca.build(doc)


def tapered_limb(rows):
    rings = []
    for y, width, rear, front, v in rows:
        rings.append([((x * width, y, z), (u, v), (1, 1, 1))
                      for x, z, u in ((-1, front, .9), (1, front, .9), (1, rear, .1), (-1, rear, .1))])
    faces = [rings[0], rings[-1][::-1]]
    for a, b in zip(rings, rings[1:]):
        faces.extend([a[i-1], b[i-1], b[i], a[i]] for i in range(4))
    return faces


def twin_lion_model(name):
    from nitro import effectmodel

    # Leave geometry for the third player and lightning when both lions fill the screen.
    meshes = {part.name: part for part in base_raion.lion_effect()}
    for code in FOOTFALLS:
        front = code.startswith("f")
        length = FOREARM if front else SHIN
        meshes[f"leg_{code}_u"].polygons = tapered_limb([
            (2.3, 1.7, -2, 2.3, .02), (-1, 2.4 if front else 2.7, -3.2, 3.3, .28),
            (-8.4, 1.4, -1.6, 1.6, .67)])
        meshes[f"leg_{code}_l"].polygons = tapered_limb([
            (.62, 1.4, -1.5, 1.5, .22), (-length - .55, 1.1, -1.2, 1.2, .7)])
        if not front:
            meshes[f"paw_{code}"].polygons = tapered_limb([
                (.55, 1.2, -1.25, 1.25, .66), (1.38 - PAW_HEIGHT, 2.15, -1.54, 3.35, .77),
                (-PAW_HEIGHT, 2.1, -1.29, 3.9, .89)])
    meshes["tail_tip"].polygons = base_raion._coat_mesh([
        (-9.8, .45, .25, 1.65, .94), (-6.3, 2.2, -1.8, 2.4, .54), (.4, .68, -.64, .64, .01)])
    parts = [meshes[n] for n in LION_NODES]
    textures = art.build(sorted({p.texture for p in parts}))
    return effectmodel.build(name, [
        {"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
         "alpha": 28 if p.name == "mane_outer" else 31, **p.material} for p in parts], textures)


def build_lion_pac(idx, code):
    from effects import nsbma

    src_pac = DATA / "effect3d" / "eff" / "eff10996001.pac"
    efct = (src_pac / "00.efct").read_bytes()
    name = f"eff{code:08d}"
    model_bytes = twin_lion_model(name)

    nf = LION_FRAMES
    t_map = {nm: [[0.0, 0.0, 0.0] for _ in range(nf)] for nm in LION_NODES}
    r_map = {nm: [kit.IDENTITY for _ in range(nf)] for nm in LION_NODES}
    s_map = {nm: [[0.0, 0.0, 0.0] for _ in range(nf)] for nm in LION_NODES}
    a_map = {nm: [0] * nf for nm in LION_NODES}

    for f in range(nf):
        t = f / LION_KF
        if CUT_MAP["02"][0] < t < T_COIL:
            continue
        lk = lion_at(idx, t)
        if not lk["visible"]:
            continue
        kin = lk["kin"]
        a_base = kin["alpha"]
        mane_a = min(28.0, a_base * 0.90 + 2.5 * kin["flash"])
        for nm, (pos, rot, sc) in lk["parts"].items():
            # Keep the tunnel and HUD within the DS geometry budget in the three-player shot.
            if kin["mode"] == "coil" and nm.startswith(("tail_", "torso_hip", "leg_b", "paw_b", "hock_")):
                continue
            is_glow = (nm == "mane_outer")
            a = max(0, min(28 if is_glow else 31, round(mane_a if is_glow else a_base)))
            if a <= 0:
                continue
            t_map[nm][f] = list(pos)
            r_map[nm][f] = list(rot)
            s_map[nm][f] = list(sc)
            a_map[nm][f] = a

    for nm in LION_NODES:
        vis = [f for f, a in enumerate(a_map[nm]) if a]
        if not vis:
            continue
        for f in range(nf):
            if not a_map[nm][f]:
                near = min(vis, key=lambda v: abs(v - f))
                t_map[nm][f] = t_map[nm][near]
                r_map[nm][f] = r_map[nm][near]

    joints = [{"t": [[0.0, 0.0, 0.0]] * nf, "r": [kit.IDENTITY] * nf}]
    joints += [{"t": t_map[nm], "r": r_map[nm], "s": s_map[nm]} for nm in LION_NODES]
    motion = _compress_scale_fx16(author.build_nsbca("eff", nf, joints))

    def const(val):
        return {"info": 0x2000 | nf, "const": val}

    materials = [{"name": nm, "diffuse": const(0x7FFF), "ambient": const(0x7FFF), "specular": const(0),
                  "emission": const(0), "alpha": {"info": nf, "data": a_map[nm]}} for nm in LION_NODES]
    fades = nsbma.encode({"format": "nsbma", "version": 1,
                          "anims": [{"name": name, "frames": nf, "flag": 1, "materials": materials}]})
    return efct, model_bytes, motion, fades


# ---------------------------------------------------------------- Effect 3: Twin Zigzag Bolts, Gallop Crackles & Paw Sparks (15fps)

def _crackle_rand(seed):
    v = math.sin(seed * 12.9898 + 78.233) * 43758.5453
    return v - math.floor(v)


def defender_sparks(arcs, flashes):
    # The field effect has one shared track for all three sizes.
    nodes = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    joints = dict(zip((n["name"] for n in nodes), defender_track(nodes)))
    chains = []
    for side in ("L", "R"):
        chains.extend([
            ["arm3" + side, "arm2" + side, "arm1" + side, "chest", "waist", "root"],
            ["arm1" + side, "chest", "waist", "root"],
            ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"],
        ])
    for f in range(round(T_HIT * VFX_KF), VFX_FRAMES):
        t = f / VFX_KF
        pulse_power = max(shock(t), aftershock(t), pulse(t, T_DF_SLAM, .08, .15))
        grounded = t >= T_DF_SLAM
        if grounded and not pulse_power:
            continue
        eye = primary_eye(k(t))
        center = defender_center(t)
        for i, (part, chain) in enumerate(zip(arcs, chains)):
            age = (f + i) % 3
            if age == 2 and pulse_power < .45:
                continue
            tip = kit.world_point(joints, chain, min(FRAMES - 1, k(t)))
            outward = kit.unit(sub3(tip, center))
            pos = add3(tip, scale3(outward, 1 + 2 * age))
            pos = add3(pos, scale3(kit.unit(sub3(eye, tip)), 2))
            pos[1] = max(1.4, pos[1])
            power = pulse_power if grounded else .65 + .35 * pulse_power
            tilt = 165 * _crackle_rand(37 * i + f)
            part.billboard(f, pos, eye, .5 + .33 * power, (30 - age * 6) * power, tilt)
            if i % 3 == f % 3 and pulse_power > .2:
                flashes[i // 3].billboard(f, pos, eye, 1.1 * pulse_power, 27 * pulse_power, tilt)


def lightning_and_bolts_effect():
    NF = VFX_FRAMES

    def pair(prefix, length, width, poly_id, scroll, halo=False):
        textures = ("beam_halo", "beam_halo") if halo else ("beam_core", "beam_gold")
        return [Part(f"{prefix}{i}", tex, twin_bolt(length, width, i), poly_id + i,
                     scroll_v=scroll, frames=NF, repeat=(False, True)) for i, tex in enumerate(textures)]

    bolt_g0, bolt_g1 = pair("bolt_g", 90, 22, 30, -8)
    bolt_h0, bolt_h1 = pair("bolt_h", 90, 28, 32, -6, True)
    bolt_s0, bolt_s1 = pair("bolt_s", 125, 24, 34, -9)
    bolt_sh0, bolt_sh1 = pair("bolt_sh", 125, 31, 36, -7, True)

    br0 = Part("br_0", "elec_bolt_a",  bridge_arc_mesh(4.6, 0.7, (0.86, 0.99, 1.0)), 38, frames=NF)
    br1 = Part("br_1", "elec_bolt_b",  bridge_arc_mesh(4.2, 3.1, (1.0, 0.96, 0.62)), 39, frames=NF)

    arc_specs = [
        ("arc_0", "elec_bolt_a",  0, (0.84, 0.98, 1.0)),
        ("arc_1", "elec_cluster", 2, (0.84, 0.98, 1.0)),
        ("arc_2", "elec_bolt_b",  1, (1.0,  0.97, 0.62)),
        ("arc_3", "elec_bolt_a",  4, (0.84, 0.98, 1.0)),
        ("arc_4", "elec_cluster", 0, (0.84, 0.98, 1.0)),
        ("arc_5", "elec_bolt_b",  3, (1.0,  0.97, 0.62)),
    ]
    arcs = [Part(nm, tex, base_raion.crackle_arc_mesh(var, rgb), 41 + i, frames=NF) for i, (nm, tex, var, rgb) in enumerate(arc_specs)]

    paw_rings = [Part(f"paw_r{i}", "elec_ring", base_raion.ground_quad(8, (.82, .98, 1)), 47 + i, frames=NF)
                 for i in (0, 1)]
    sprays = [Part(f"paw_sp{i}", tex, base_raion.paw_spray_mesh((.86, .98, 1)), 49 + i, frames=NF)
              for i, tex in enumerate(("elec_bolt_a", "elec_bolt_b"))]

    # Transform flash orbs on both lions
    tr_fl0 = Part("tr_fl0", "elec_flash", base_raion.square(8, (1.0, 0.99, 0.88)), 54, frames=NF)
    tr_fl1 = Part("tr_fl1", "elec_flash", base_raion.square(8, (1.0, 0.99, 0.88)), 55, frames=NF)

    tunnel = Part("slipstream", "speed_tunnel", speed_tunnel_mesh(), 56, scroll_v=-1.25,
                  frames=NF, repeat=(True, True))
    for f in range(round(CUT_MAP["04"][0] * VFX_KF) + 1):
        t = f / VFX_KF
        z = min(DEFENDER_Z, GALLOP_Z0 + (GALLOP_Z_COIL - GALLOP_Z0) * t / T_CROUCH)
        tunnel.show(f, [0, 18, z], kit.IDENTITY, 1, 31, max_alpha=31)

    # Alternating discharges run from each mane back over the flank.
    for slot, part in enumerate(arcs):
        idx = slot // 3
        side = 1 if idx == 0 else -1
        for f in range(VFX_FRAMES):
            age = (f - slot) % 3
            t = f / VFX_KF
            lion = lion_at(idx, t)
            if age == 2 or not lion["visible"] or CUT_MAP["02"][0] <= t < T_COIL or t >= T_DISSIPATE:
                continue
            seed = (f - age) * 7 + slot
            height = lerp(-6.0, 8.0, _crackle_rand(seed))
            offset = [side * (11.5 + 3.0 * age), height + age * 2.0, 12.0 - 13.0 * age]
            pos = add3(lion["kin"]["pos"], offset)
            tilt = lerp(-45.0, 45.0, _crackle_rand(seed + 1))
            part.billboard(f, pos, primary_eye(k(t)), 1.42 - 0.25 * age, 28 - 9 * age, tilt)

    for idx, (ring, spray) in enumerate(zip(paw_rings, sprays)):
        for code in ("fr", "bl"):
            for strike, _, plant in CONTACTS[idx][code]:
                if not 0 <= strike < CUT_MAP["01"][1]:
                    continue
                start = round(strike * VFX_KF)
                pos = [plant[0], .5, plant[2] + .8]
                for age in range(3):
                    f = start + age
                    ring.show(f, pos, kit.IDENTITY, (1.1, 2.9, 4.2)[age], (28, 21, 8)[age])
                    if age < 2:
                        spray.show(f, pos, kit.IDENTITY, .9 + .4 * age, 28 - 14 * age)

    sky_dir = kit.unit([0.0, 0.72, 0.70])

    for f in range(NF):
        t = f / VFX_KF
        eye = primary_eye(k(t))

        # Bridge the two manes on alternating keys.
        if .15 <= t < CUT_MAP["01"][1] or T_COIL <= t < T_TRANSFORM:
            p0 = lion_at(0, t)["kin"]["pos"]
            p1 = lion_at(1, t)["kin"]["pos"]
            mid = lerp3(p0, p1, 0.5)
            for bi, br in enumerate((br0, br1)):
                if (f + bi * 2) % 3 == 0:
                    bp = [mid[0], mid[1] + lerp(-2.0, 6.0, _crackle_rand(f * 3.1 + bi)), mid[2] + lerp(-6.0, 6.0, _crackle_rand(f * 5.7 + bi))]
                    rot = author.euler([lerp(-25.0, 25.0, _crackle_rand(f + bi * 7.0)), lerp(-12.0, 12.0, _crackle_rand(f * 2.3 + bi)), 0.0])
                    br.show(f, bp, rot, 1.05, 28.0)

        if T_TRANSFORM - .14 <= t <= T_TRANSFORM + .14:
            env = pulse(t, T_TRANSFORM, .14, .14)
            for idx, fl in enumerate((tr_fl0, tr_fl1)):
                pos = [LION_X[idx], 19.0, GALLOP_Z_COIL + 12.0]
                fl.billboard(f, pos, eye, lerp(2.0, 5.0, env), 28 * env, f * 24 * (1 - 2 * idx))

        def discharge(pair, pos, direction, length, alpha):
            rot = kit.aim(direction, sub3(eye, pos))
            scale = [1 + .09 * math.sin(f * 2.2), 1, max(.04, length)]
            core, glow = pair
            core.show(f, pos, rot, scale, 31 * alpha, max_alpha=31)
            glow.show(f, pos, rot, scale, 16 * alpha)

        if T_TRANSFORM - .04 <= t < T_HIT + .24:
            approach = span(t, T_TRANSFORM - .04, T_HIT)
            exit_u = span(t, T_HIT, T_HIT + .24)
            length = .56 * approach + .44 * ease_out(exit_u, 2)
            for idx, pair in enumerate(((bolt_g0, bolt_h0), (bolt_g1, bolt_h1))):
                x = lerp(14.5, 9.0, smooth(approach)) * (1 - 2 * idx)
                pos = [x, lerp(19, 13.5, approach), GALLOP_Z_COIL - 17 * approach + 30 * exit_u]
                discharge(pair, pos, [0, 0, 1], length, 1 - smooth(exit_u))

        for idx, pair in enumerate(((bolt_s0, bolt_sh0), (bolt_s1, bolt_sh1))):
            if T_HIT <= t <= T_CUT4:
                u = span(t, T_HIT, T_CUT4)
                pos = add3([LION_X[idx], 12, DEFENDER_Z + 3], scale3(sky_dir, 76 * u ** 2))
                discharge(pair, pos, sky_dir, ease_out(u, 1.7), 1 - smooth(span(u, .62, 1)))
            elif T_REFORM - 0.08 <= t < T_REFORM + .16:
                u = span(t, T_REFORM - 0.08, T_REFORM + .16)
                pos = [LION_X[idx], REFORM_Y - 58, REFORM_Z - 58]
                discharge(pair, pos, sky_dir, .68 * ease_out(span(u, 0, .55), 2), 1 - smooth(span(u, .55, 1)))

    defender_sparks(arcs, (tr_fl0, tr_fl1))
    parts = [tunnel, bolt_g0, bolt_g1, bolt_h0, bolt_h1, bolt_s0, bolt_s1, bolt_sh0, bolt_sh1,
             br0, br1, *arcs, *paw_rings, *sprays, tr_fl0, tr_fl1]
    for p in parts:
        vis = [f for f, a in enumerate(p.alpha) if a]
        if not vis:
            continue
        for f in range(NF):
            if not p.alpha[f]:
                near = min(vis, key=lambda v: abs(v - f))
                p.t[f], p.r[f] = p.t[near], p.r[near]
    return parts


# ---------------------------------------------------------------- Effect 4: Impact, Electrocution, Burst, Landing & Smoke (15fps)

def impact_burst_smoke_effect():
    NF = IMPACT_FRAMES
    hit_flash = Part("hit_fl",  "elec_flash",   base_raion.square(1.0, (1.0, 0.99, 0.86)), 30, frames=NF)
    hit_orb   = Part("hit_orb", "elec_orb",     base_raion.square(1.0, (0.86, 0.98, 1.0)), 31, frames=NF)
    hit_r0    = Part("hit_r0",  "elec_ring",    base_raion.square(1.0, (0.80, 0.98, 1.0)), 32, frames=NF)
    hit_r1    = Part("hit_r1",  "elec_ring",    base_raion.square(1.0, (1.0, 0.94, 0.58)), 33, frames=NF)
    hit_burst = Part("hit_br",  "elec_cluster", base_raion.burst_star_mesh(9, 2.0, 31.0, 6.0, 0.3, (0.86, 0.98, 1.0)), 34, frames=NF)

    zap_a = Part("zap_a", "beam_core", shock_arcs(0), 35, frames=NF)
    zap_b = Part("zap_b", "beam_gold", shock_arcs(1), 36, frames=NF)

    diss_fl0 = Part("diss_f0", "elec_flash",   base_raion.square(1.0, (1.0, 0.98, 0.86)), 37, frames=NF)
    diss_fl1 = Part("diss_f1", "elec_flash",   base_raion.square(1.0, (1.0, 0.98, 0.86)), 38, frames=NF)
    diss_r0  = Part("diss_r0", "elec_ring",    base_raion.square(1.0, (0.80, 0.98, 1.0)), 39, frames=NF)
    diss_r1  = Part("diss_r1", "elec_ring",    base_raion.square(1.0, (1.0, 0.94, 0.58)), 40, frames=NF)
    diss_b0  = Part("diss_b0", "elec_cluster", base_raion.burst_star_mesh(8, 3.0, 34.0, 7.2, 0.0, (0.82, 0.98, 1.0)), 41, frames=NF)
    diss_b1  = Part("diss_b1", "elec_bolt_b",  base_raion.burst_star_mesh(8, 3.5, 30.0, 6.6, 0.4, (1.0, 0.94, 0.60)), 42, frames=NF)

    # Slam crater, landing dust & spark rings
    scorch   = Part("scorch",  "scorch",       base_raion.ground_quad(1.0, (1.0, 1.0, 1.0)), 43, frames=NF)
    land_r0  = Part("land_r0", "dust_ring",    base_raion.ground_quad(1.0, (1.0, 0.96, 0.84)), 44, frames=NF)
    land_r1  = Part("land_r1", "elec_ring",    base_raion.ground_quad(1.0, (0.86, 0.98, 1.0)), 45, frames=NF)
    land_sp  = Part("land_sp", "elec_bolt_a",  base_raion.burst_star_mesh(6, 2.5, 16.0, 4.0, 1.1, (0.86, 0.98, 1.0)), 46, frames=NF)

    smokes = [Part(f"smk_{i}", "smoke_a" if i % 2 == 0 else "smoke_b",
                   base_raion.square(1.0, (0.92, 0.92, 0.94)), 47 + i, frames=NF) for i in range(6)]

    diss_p0 = list(lion_skeleton(0, T_DISSIPATE)["kin"]["pos"])
    diss_p1 = list(lion_skeleton(1, T_DISSIPATE)["kin"]["pos"])

    for f in range(NF):
        t = (f + IMPACT_START) / VFX_KF
        eye = primary_eye(k(t))

        if T_HIT - 0.04 <= t <= T_HIT + 0.32:
            u = span(t, T_HIT - 0.04, T_HIT + 0.32)
            cp = [0.0, 14.0, DEFENDER_Z + 2.0]
            hit_flash.billboard(f, cp, eye, lerp(28.0, 86.0, ease_out(u, 2.0)), 30 * (1.0 - u), f * 26.0)
            hit_orb.billboard(f, cp, eye, lerp(20.0, 62.0, ease_out(u, 1.9)),   29 * (1.0 - u), -f * 18.0)
            hit_r0.billboard(f, cp, eye, lerp(18.0, 88.0, ease_out(u, 1.6)),    30 * (1.0 - u), f * 12.0)
            hit_r1.billboard(f, cp, eye, lerp(12.0, 66.0, ease_out(u, 1.8)),    29 * (1.0 - u), -f * 16.0)
            hit_burst.show(f, cp, author.euler([f * 31.0, f * 53.0, 0.0]), lerp(0.55, 1.75, ease_out(u, 1.55)), 30 * (1.0 - u))

        if T_HIT <= t < T_DF_SLAM + .18 or aftershock(t) > 0:
            center = defender_center(t)
            up = defender_rotation(t)[3:6]
            normal = kit.unit(sub3(eye, center))
            projected = sub3(up, scale3(normal, kit.dot(up, normal)))
            facing = kit.aim(kit.unit(projected), normal)
            strength = max(shock(t), aftershock(t), pulse(t, T_DF_SLAM, .08, .13))
            for i, arc in enumerate((zap_a, zap_b)):
                bright = (f + i) % 2 == 0
                alpha = (24 if bright else 5) + strength * (7 if bright else 16)
                if t >= T_DF_SLAM:
                    alpha *= strength
                spread = .91 + .26 * strength + .12 * i
                arc.show(f, center, facing, [spread, 1, 1.04 - .12 * i], alpha, max_alpha=31)
            if T_HIT + .32 < t < T_DF_SLAM:
                back = add3(center, scale3(kit.unit(sub3(center, eye)), 6))
                hit_orb.billboard(f, back, eye, 28 + strength * 10, 8 + 18 * strength, f * 23)

        if t >= T_DF_SLAM:
            sc_fade = smooth(span(t, T_DF_SLAM, T_DF_SLAM + 0.12))
            scorch.show(f, [0.0, 0.45, SLAM_CENTER_Z + DEFENDER_SKID], kit.IDENTITY, 30.0, 25.0 * sc_fade)
        if T_DF_SLAM <= t <= T_DF_SLAM + 0.48:
            u = span(t, T_DF_SLAM, T_DF_SLAM + 0.48)
            cp = [0.0, 0.6, SLAM_CENTER_Z]
            land_r0.show(f, cp, kit.IDENTITY, lerp(10.0, 48.0, ease_out(u, 1.7)), 29 * (1.0 - u))
            land_r1.show(f, cp, kit.IDENTITY, lerp(8.0, 38.0, ease_out(u, 1.8)), 27 * (1.0 - u))
            land_sp.show(f, [0.0, 3.8, SLAM_CENTER_Z], author.euler([0.0, f * 67.0, 0.0]),
                         lerp(0.70, 1.65, ease_out(u, 1.6)), 29 * (1.0 - u))

        # Re-form flash at T_REFORM
        if T_REFORM - 0.06 <= t <= T_REFORM + 0.34:
            u = span(t, T_REFORM - 0.06, T_REFORM + 0.34)
            for idx, (fl, rg) in enumerate(((diss_fl0, diss_r0), (diss_fl1, diss_r1))):
                p_r = [LION_X[idx], REFORM_Y, REFORM_Z]
                fl.billboard(f, p_r, eye, lerp(18.0, 46.0, ease_out(u, 1.8)), 28 * (1.0 - u), f * 22.0)
                rg.billboard(f, p_r, eye, lerp(12.0, 52.0, ease_out(u, 1.6)), 27 * (1.0 - u), -f * 14.0)

        if T_DISSIPATE - 0.04 <= t <= T_DISS_END + 0.34:
            u = span(t, T_DISSIPATE - 0.04, T_DISS_END + 0.34)
            fl_u = span(t, T_DISSIPATE - 0.04, T_DISSIPATE + 0.34)
            for orig, fl, rg, br in ((diss_p0, diss_fl0, diss_r0, diss_b0), (diss_p1, diss_fl1, diss_r1, diss_b1)):
                c = [orig[0], orig[1] - 5.0 * u * u, orig[2] + 22.0 * ease_out(u, 1.5)]
                if fl_u < 1.0:
                    fl.billboard(f, c, eye, lerp(18.0, 56.0, ease_out(fl_u, 2.0)), 28 * (1.0 - fl_u), f * 24.0)
                    rg.billboard(f, c, eye, lerp(14.0, 64.0, ease_out(fl_u, 1.6)), 28 * (1.0 - fl_u), -f * 12.0)
                sc_b = lerp(0.45, 1.55, ease_out(u, 1.5))
                br.show(f, c, author.euler([f * 23.0, f * 47.0, 0.0]), sc_b, 28.0 * (1.0 - u))

        # Landing dust & spark rings for L1 & L2
        if T_LAND_L1 <= t <= T_LAND_L1 + 0.46:
            u = span(t, T_LAND_L1, T_LAND_L1 + 0.46)
            land_r0.show(f, [LAND_L1[0], 0.5, LAND_L1[2] + 2.0], kit.IDENTITY, lerp(7.0, 32.0, ease_out(u, 1.8)), 27 * (1.0 - u))
            land_sp.show(f, [LAND_L1[0], 3.0, LAND_L1[2] + 2.0], author.euler([0.0, f * 59.0, 0.0]), lerp(0.55, 1.30, ease_out(u, 1.7)), 27 * (1.0 - u))
        if T_LAND_L2 <= t <= T_LAND_L2 + 0.46:
            u = span(t, T_LAND_L2, T_LAND_L2 + 0.46)
            land_r1.show(f, [LAND_L2[0], 0.5, LAND_L2[2] + 2.0], kit.IDENTITY, lerp(7.0, 32.0, ease_out(u, 1.8)), 27 * (1.0 - u))

        if t >= T_DF_SLAM + .12:
            dt_s = t - (T_DF_SLAM + 0.12)
            cycle = 1.25
            for i, smk in enumerate(smokes):
                age = (dt_s - i * cycle / len(smokes)) % cycle
                u = age / cycle
                if dt_s < i * cycle / len(smokes):
                    continue
                x_off = (i - 2.5) * 2.0 + 2.4 * math.sin(u * math.tau + i * 1.3)
                z_off = (i % 3 - 1) * 2.5 + 1.4 * math.cos(u * math.tau + i)
                y_pos = 3.2 + 32.0 * ease_out(u, 1.15)
                sc_s = lerp(9.0, 23.0, ease_out(u, 1.2))
                al = 27.0 * smooth(span(u, 0.0, 0.16)) * (1.0 - smooth(span(u, 0.58, 1.0)))
                smk.billboard(f, [x_off, y_pos, defender_center(t)[2] + z_off], eye, sc_s, al, u * 45.0 * (1 if i % 2 else -1))

    parts = [hit_flash, hit_orb, hit_r0, hit_r1, hit_burst, zap_a, zap_b,
             diss_fl0, diss_fl1, diss_r0, diss_r1, diss_b0, diss_b1,
             scorch, land_r0, land_r1, land_sp, *smokes]
    for p in parts:
        vis = [f for f, a in enumerate(p.alpha) if a]
        if not vis:
            continue
        for f in range(NF):
            if not p.alpha[f]:
                near = min(vis, key=lambda v: abs(v - f))
                p.t[f], p.r[f] = p.t[near], p.r[near]
    return parts


# ---------------------------------------------------------------- Build Pacs

EFFECTS = ((1, 1), (2, 2), (3, 3), (4, 4))


def clips(suffix, camera=False, cuts=CUTS, speed=SPEED):
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in cuts], speed, CUT_RATES)
    ranges, at = [], 0
    for nn, start, end in cuts:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, speed, CUT_RATES)


def effect_files(code, parts, nframes=FRAMES, kf=KF):
    from effects import nsbma, nsbta
    from nitro import effectmodel

    name = f"eff{code:08d}"
    textures = art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(
        name,
        [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
          "alpha": 28, **p.material} for p in parts],
        textures,
    )
    joints = [{"t": [[0.0, 0.0, 0.0]] * nframes, "r": [kit.IDENTITY] * nframes}]
    joints += [{"t": p.t, "r": p.r, "s": p.s} for p in parts]
    motion = _compress_scale_fx16(author.build_nsbca("eff", nframes, joints))

    def const(value):
        return {"info": 0x2000 | nframes, "const": value}

    materials = [{"name": p.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF), "specular": const(0),
                  "emission": const(0), "alpha": {"info": nframes, "data": list(p.alpha)}} for p in parts]
    fades = nsbma.encode({"format": "nsbma", "version": 1,
                          "anims": [{"name": name, "frames": nframes, "flag": 1, "materials": materials}]})

    ta_mats = []
    for p in parts:
        if p.scroll_v != 0.0:
            data = [round((p.scroll_v * (f / kf)) * 4096) for f in range(nframes)]
            ta_mats.append({
                "name": p.name,
                "scaleS": {"last": nframes, "flags": 48, "const": 4096},
                "scaleT": {"last": nframes, "flags": 48, "const": 4096},
                "rotation": {"last": nframes, "flags": 32, "const": 0x10000000},
                "transS": {"last": nframes, "flags": 48, "const": 0},
                "transT": {"last": nframes, "flags": 0, "data": data},
            })
    uv_anim = (nsbta.encode({"format": "nsbta", "version": 1,
                             "anims": [{"name": name, "frames": nframes, "flag": 1, "mode": 3, "materials": ta_mats}]})
               if ta_mats else b"")
    return model, motion, fades, uv_anim


def build_effect_pacs():
    entries = []
    for idx in (0, 1):
        code = ACT * 100 + (idx + 1)
        efct, model, motion, fades = build_lion_pac(idx, code)
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", clips("ef", cuts=LION_CUTS, speed=LION_SPEED)),
                            ("03.nsbca", motion), ("04.nsbma", fades), ("05.bin", b""), ("06.bin", b"")])
        tot = sum(fp.stat().st_size for fp in pac.iterdir() if fp.is_file())
        print(f"  {pac.name}: {tot / 1024:.1f} KB (nsbmd={len(model)/1024:.1f}K, nsbca={len(motion)/1024:.1f}K)")
        entries.append({"code": code, "file": pac.name})

    efct = (DATA / "effect3d" / "eff" / "eff10996001.pac" / "00.efct").read_bytes()
    for n, (builder, nf, kf, c_list, spd) in (
        (3, (lightning_and_bolts_effect, VFX_FRAMES, VFX_KF, VFX_CUTS, VFX_SPEED)),
        (4, (impact_burst_smoke_effect, IMPACT_FRAMES, VFX_KF, IMPACT_CUTS, VFX_SPEED)),
    ):
        code = ACT * 100 + n
        model, motion, fades, uv_anim = effect_files(code, builder(), nframes=nf, kf=kf)
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", clips("ef", cuts=c_list, speed=spd)),
                            ("03.nsbca", motion), ("04.nsbma", fades), slot5, ("06.bin", b"")])
        tot = sum(fp.stat().st_size for fp in pac.iterdir() if fp.is_file())
        print(f"  {pac.name}: {tot / 1024:.1f} KB (nsbmd={len(model)/1024:.1f}K, nsbca={len(motion)/1024:.1f}K)")
        entries.append({"code": code, "file": pac.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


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
    return author.build_nsbca("cmr", frames, joints)


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    kit.write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()),
                            ("01.nsbca", camera_motion(rig_nodes)),
                            ("02.ctb", clips("cm", camera=True))])
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t, spin, squash, bal_clips = ball_track()
    bal_frames = len(t)
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin, "s": squash})
        else:
            ball_joints.append({"t": [node["t"]] * bal_frames, "r": [node["r"]] * bal_frames})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    kit.write_pac(bal_dir, [("00.bin", b""), ("01.ctb", kit.clip_table(bal_clips, SPEED, CUT_RATES)),
                            ("02.nsbca", author.build_nsbca("bal", bal_frames, ball_joints)),
                            ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        table, motion = player_motion(nodes)
        kit.write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", table), ("02.nsbca", motion),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- Sound Cues & 2P Act Script

SOUND_NAMES = ("roar", "thunder", "paw", "zap", "snap", "surge", "streak", "boom", "slam", "fizz", "burst", "land", "ball")
SOUND_INDEX = {name: i + 1 for i, name in enumerate(SOUND_NAMES)}

CUES = [
    # Cut 00: Twin Charge
    ("00", 0.04,       "surge"),
    ("00", T_ROAR_1,   "roar"),
    ("00", T_ROAR_1 + 0.04, "thunder"),
    ("00", T_ROAR_2,   "roar"),
    ("00", 0.24,       "paw"),
    ("00", 0.42,       "zap"),
    ("00", 0.56,       "paw"),
    ("00", 0.68,       "snap"),
    ("00", 0.80,       "paw"),
    ("00", 0.86,       "surge"),

    # Cut 01: Storm Gallop
    ("01", 0.94,       "streak"),
    ("01", 1.04,       "paw"),
    ("01", 1.16,       "zap"),
    ("01", 1.28,       "paw"),
    ("01", 1.40,       "snap"),
    ("01", 1.50,       "paw"),
    ("01", 1.58,       "surge"),

    # Cut 02: Panic
    ("02", T_PANIC_START + 0.06, "thunder"),
    ("02", T_PANIC_START + 0.20, "snap"),
    ("02", T_PANIC_START + 0.36, "zap"),
    ("02", T_PANIC_START + 0.50, "paw"),

    # Cut 03: Lightning Transform & Impact
    ("03", T_COIL + 0.04, "snap"),
    ("03", T_CROUCH,      "surge"),
    ("03", T_TRANSFORM,   "streak"),
    ("03", T_TRANSFORM + 0.03, "zap"),
    ("03", T_HIT - 0.02,  "boom"),
    ("03", T_HIT + 0.02,  "thunder"),
    ("03", T_HIT + 0.16,  "streak"),

    # Cut 04: Thunder Launch & Slam
    ("04", ZAPS[2],       "zap"),
    ("04", ZAPS[3],       "snap"),
    ("04", ZAPS[4],       "zap"),
    ("04", T_DF_SLAM,     "slam"),
    ("04", T_DF_SLAM + 0.04, "thunder"),
    ("04", T_DF_BOUNCE,   "fizz"),

    # Cut 05: Re-form through landing & carry-out
    ("05", T_REFORM,      "streak"),
    ("05", T_REFORM + 0.04, "roar"),
    ("05", T_REFORM + 0.10, "zap"),
    ("05", T_DISSIPATE,   "burst"),
    ("05", T_DISSIPATE + 0.05, "thunder"),
    ("05", T_BALL_BOUNCE, "ball"),
    ("05", T_LAND_L1,     "land"),
    ("05", T_LAND_L2,     "land"),
    ("05", AFTERSHOCKS[1], "snap"),
    ("05", T_BALL_SETTLE, "ball"),
    ("05", AFTERSHOCKS[2], "fizz"),
]


def sound_cues(cut):
    nn, start, _ = CUTS[cut]
    lines = []
    for cut_nn, seconds, sound in CUES:
        if cut_nn != nn:
            continue
        tick = max(0, round((seconds * KF - start) / (SPEED * CUT_RATES.get(nn, 1))))
        lines.append(f"        at_frame {tick} {{\n            play_se 2, {SOUND_INDEX[sound]} &\n        }}\n")
    return "".join(lines)


def act_script():
    last = CUTS[-1][0]
    effect_setup = "".join(f"    load_effect {slot}, {idx}\n    set_effect_pos {slot}, 0.0, 0.0, 0.0\n" for slot, idx in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(1, 0)
    set &L3, op_4011(2, 0)
    set &L4, op_4012(1)
    fade_out 1
    op_304a {ACT}
    op_3047
    load_se_bank 2, "{SOUND_BANK}"
    set &L2, op_408b(L1, {SLOT}, 0)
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
    nameplate_create 0, L1, L4
    nameplate_show 1
    setup_end &
    set &L5, sub(op_4005("{last}_cm"), 10)
    fade_in 1 &"""]

    for i, (nn, start, _) in enumerate(CUTS):
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_at_s1" &',
            f'            play_player_clip L3, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
        ]
        body += [f'            play_effect_clip {slot}, "{nn}_ef", 2 &' for slot, _ in EFFECTS]
        body.append(f'            op_3048 "{nn}_cm" &')
        extra = ""
        if nn == "00":
            extra = (
                "        at_frame 0 {\n"
                "            op_3071 0.0, 2000.0, 0.0, 0.0 &\n"
                "            op_3083 L1, 0, 0 &\n"
                "            op_3083 L2, 0, 0 &\n"
                "            op_3083 L3, 0, 0 &\n"
                "            op_3081 0, 0 &\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
                "        at_frame 12 {\n"
                "            move_sprite 0, 128, 162, 20\n"
                "        }\n"
            )
        elif nn == "03":
            tick_hit = max(0, round((T_HIT * KF - start) / (SPEED * CUT_RATES.get(nn, 1))))
            extra = (
                f"        at_frame {tick_hit} {{\n"
                "            op_3077 1 &\n"
                "        }\n"
            )
        elif nn == "04":
            extra = (
                "        at_frame 0 {\n"
                "            op_3071 0.0, 0.0, 0.0, 0.0 &\n"
                "            op_3083 L3, 0, 1 &\n"
                "            set_effect_mode 0, 0 &\n"
                "        }\n"
            )
        elif nn == last:
            shadows = round(((T_BALL_BOUNCE - .30) * KF - start) / (SPEED * CUT_RATES.get(nn, 1)))
            extra = (
                f"        at_frame {shadows} {{\n"
                "            op_3083 L1, 0, 1 &\n"
                "            op_3083 L2, 0, 1 &\n"
                "            op_3083 L3, 0, 1 &\n"
                "            op_3081 0, 1 &\n"
                "        }\n"
                f"        at_frame {shadows + 6} {{\n"
                "            move_sprite 0, -104, 162, 20\n"
                "        }\n"
                "        at_frame L5 {\n"
                "            fade_out 1\n"
                "        }\n"
            )
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extra + sound_cues(i) + "    }")

    lines.append(
        "    if eq(op_4013(), 1) {\n"
        "        play_se 0, 31 &\n"
        "    }\n"
        "    else 1 {\n"
        "        play_se 0, 32 &\n"
        "    }\n"
        "    free_player L1, 0\n"
        "    free_player L2, 0\n"
        "    free_player L3, 0\n"
        "    free_ball 0\n"
        "    free_effect 0\n"
        + "".join(f"    free_effect {slot}\n" for slot, _ in EFFECTS)
        + "    free_sprite 0\n"
        "    nameplate_destroy\n"
        "    switch op_401a() {\n"
        "        case 2, 1, 2, 8\n"
        "        op_304d L1, L3\n"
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


# ---------------------------------------------------------------- Name Banner & List Plate (ツインらいおん)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("ツ", 142, (8, 28),   (8, 17)),   # ツインブースト
    ("イ", 142, (28, 48),  (17, 26)),  # ツインブースト
    ("ン", 142, (48, 68),  (26, 36)),  # ツインブースト
    ("ら", 178, (64, 88),  (31, 41)),  # こがらし
    ("い", 129, (90, 115), (45, 55)),  # かげぬい
    ("お", 135, (5, 30),   (7, 20)),   # おんりょう
    ("ん", 135, (34, 58),  (20, 30)),  # おんりょう
]
BANNER_GAPS = [5, 5, 6, 5, 5, 5]
PLATE_GAPS = [2, 2, 2, 2, 2, 2]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols) for _, src, _, cols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c142.png", banner_glyphs, BANNER_GAPS, cell=160)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c142.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000142.png", plate_glyphs, PLATE_GAPS)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = text.replace(previous, previous + entry) if previous in text else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry)
        meson.write_text(text)


# ---------------------------------------------------------------- Hissatsu Logic Table & Teaching

def add_hissatsu():
    game = GameData()
    commands = game.load_commands()
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[325]  # オーロラドリブル (Wind dribble)
    entry = dict(template)
    entry.update({
        "id": SLOT, "name": NAME, "description": DESCRIPTION, "category": 5, "element": 1, "tpCost": 50,
        "power": 72, "conditionIdx": 0, "partnerCount": 1, "partner1Param": 23, "partner1Value": 1,
        "partner2Param": 0, "partner2Value": 0, "flags": 0, "growthType": 101,
        "actCode": ACT, "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    return game.save_commands(commands)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    parser.add_argument("--refresh", action="store_true", help="rebuild animation, sound and act script only")
    args = parser.parse_args()
    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    if not args.refresh:
        written = add_hissatsu()
        build_name_images()
    else:
        written = []
    cues = art.twin_raion_sfx(DATA / "sound")
    art.install_bank(DATA / "sound", SOUND_BANK, cues)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written) if written else 'refreshed'}")


if __name__ == "__main__":
    main()
