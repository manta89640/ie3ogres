#!/usr/bin/env python3
"""Generate らいおうインフェルノ (雷王インフェルノ): TP 67 Fire 3P Ultimate Shoot requiring 2x らいおん users.

A driven pass sends the lions around the helpers and in behind the ball.
The run becomes a single bound, then a double lightning strike on the overhead kick.
"""

import argparse
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))
sys.path.insert(0, str(ROOT / "tools" / "mods"))

import hissatsu_kit as kit
import kaen_ippitsu_art as ki_art
import raiou_inferno_art as art
import raion as raion_mod
import raion_art as r_art
import teach_move as teach
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    clamp01,
    ease_in,
    ease_out,
    lerp,
    lerp3,
    pulse,
    scale3,
    shake,
    smooth,
    span,
    sub3,
    unit,
)

from actscript.store import Store  # noqa: E402
from effects import nsbma, nsbta  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author, effectmodel, nsbca  # noqa: E402

SLOT = 487
ACT = 109780
NAME = "らいおうインフェルノ"
DESCRIPTION = "[火/ひ]\u3000ＴＰ６７\u3000３[人/にん]\nシュート[技/わざ]"
RAION_SLOT = 468
SOUND_BANK = art.SOUND_BANK

DEFAULT_CASTER = 10      # ごうえんじ
DEFAULT_PARTNER2 = 3004  # ヒロト (taught らいおん alongside きどう unit 30)

KF = 30
SPEED = 0.5
VFX_KF = 15
VFX_SPEED = 0.25
EFCT_HEADER = b"EFCT_20070702" + bytes(19)


def k(sec):
    return round(sec * KF)


T_POINT = 12 / KF
T_PASS = 14 / KF
T_LION_DASH = T_PASS
T_CUT1 = 18 / VFX_KF
T_CUT2 = 28 / VFX_KF
T_CHIP = 65 / KF
T_LEAP = 69 / KF
T_LION_LEAP = 41 / VFX_KF
T_CUT3 = 50 / VFX_KF
T_CUT4 = 80 / VFX_KF
T_ROAR = T_CUT4 + .44
T_WHIP = T_CUT4 + .64
T_IMPACT = 93 / VFX_KF
T_HITSTOP = 99 / VFX_KF
T_CUT5 = 112 / VFX_KF
T_CUT6 = 144 / VFX_KF
T_END = 164 / VFX_KF

CUT_TIMES = [
    ("00", 0.00,   T_CUT1),
    ("01", T_CUT1, T_CUT2),
    ("02", T_CUT2, T_CUT3),
    ("03", T_CUT3, T_CUT4),
    ("04", T_CUT4, T_CUT5),
    ("05", T_CUT5, T_CUT6),
    ("06", T_CUT6, T_END),
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2] + 1
VFX_CUTS = [(nn, round(a * VFX_KF), round(b * VFX_KF)) for nn, a, b in CUT_TIMES]
VFX_FRAMES = VFX_CUTS[-1][2] + 1

# Key world positions
PARTNER_Z = -125.0
PARTNER_X = 9.5
CASTER_Z0 = 140.0
APEX_Y    = 1055.0
APEX_Z    = 154.0
IMPACT_PT = [-2.5, 1072.0, 162.0]
PASS_FROM = [-PARTNER_X + 3.0, 2.2, PARTNER_Z + 5.1]
RECEIVE = [-2.7, 2.2, CASTER_Z0 + 5.0]

# Cut 05 sky-drop coordinates (real stadium visible at y=0, goal at z~455!)
DROP_USER_POS0 = [0.0, 405.0, 18.0]
DROP_BALL_P0   = [0.0, 362.0, 101.0]
DROP_BALL_P1   = [0.0, 298.0, 175.0]
DROP_BALL_P2   = [0.0, 175.0, 285.0]
DROP_BALL_P3   = [0.0, 76.0,  365.0]

# Cut 06 final goal-mouth dive
FINAL_BALL_P0  = [0.0, 185.0, 295.0]
FINAL_BALL_P1  = [0.0, 18.0,  458.0]


def bezier3(p0, p1, p2, p3, u):
    om = 1.0 - u
    return [
        om**3 * p0[i] + 3 * om**2 * u * p1[i] + 3 * om * u**2 * p2[i] + u**3 * p3[i]
        for i in range(3)
    ]


def drop_ball_pos(u):
    return bezier3(DROP_BALL_P0, DROP_BALL_P1, DROP_BALL_P2, DROP_BALL_P3, u)


def drop_progress(t):
    u = span(t, T_CUT5, T_CUT6)
    return clamp01(0.18 * u + 0.82 * (u ** 1.38))


def final_ball_pos(t):
    u = span(t, T_CUT6, T_END)
    u_acc = clamp01(0.28 * u + 0.72 * (u ** 1.25))
    return lerp3(FINAL_BALL_P0, FINAL_BALL_P1, u_acc)


# ---------------------------------------------------------------- Ball Choreography

def ball_path(t):
    if t < T_CHIP:
        u = span(t, T_PASS, T_CHIP)
        p = lerp3(PASS_FROM, RECEIVE, u + .13 * u * (1 - u))
        bounce = u / .70 if u < .70 else (u - .70) / .30
        p[1] += (5.6 if u < .70 else 1.4) * 4 * bounce * (1 - bounce)
        return p
    if t < T_CUT3:
        u = span(t, T_CHIP, T_CUT3)
        y = caster_root_pos(t)[1] + lerp(2.2, 40, ease_out(u, 2.4))
        z = lerp(RECEIVE[2], APEX_Z - 2.0, smooth(u))
        return [IMPACT_PT[0], y, z]
    if t < T_CUT4:
        u = span(t, T_CUT3, T_CUT4)
        y = lerp(305.0, IMPACT_PT[1], ease_out(u, 1.25))
        z = lerp(APEX_Z - 2.0, IMPACT_PT[2], smooth(u))
        return [IMPACT_PT[0], y, z]
    if t < T_IMPACT:
        u = span(t, T_CUT4, T_IMPACT)
        # Subtle hang bob at the sky apex
        bob = 2.2 * math.sin(u * math.pi)
        return [IMPACT_PT[0], IMPACT_PT[1] + bob, IMPACT_PT[2]]
    if t < T_HITSTOP:
        hu = span(t, T_IMPACT, T_HITSTOP)
        jit = 0.85 * math.sin(hu * math.tau * 4.0)
        return [IMPACT_PT[0] + jit, IMPACT_PT[1] - 0.6 * hu, IMPACT_PT[2] + 1.2 * hu]
    if t < T_CUT5:
        u = span(t, T_HITSTOP, T_CUT5)
        u_a = ease_in(u, 1.45)
        return [
            lerp(IMPACT_PT[0], 0, u_a),
            lerp(IMPACT_PT[1], IMPACT_PT[1] - 320.0, u_a),
            lerp(IMPACT_PT[2], IMPACT_PT[2] + 240.0, u_a),
        ]
    if t < T_CUT6:
        return drop_ball_pos(drop_progress(t))
    return final_ball_pos(t)


def cut_samples(cuts):
    # Never interpolate into the next shot's coordinate system.
    samples, ranges = [], []
    for nn, start, end in cuts:
        first = len(samples)
        samples.extend(range(start, end))
        samples.append(end - 1 if nn in ("04", "05") else end)
        ranges.append((nn, first, len(samples) - 1))
    return samples, ranges


def build_ball_track(samples):
    pos, rot, sc = [], [], []
    for f in samples:
        t = f / KF
        p = ball_path(t)
        pos.append(p)
        if t < T_CHIP:
            age = max(0, t - T_PASS)
            drive = smooth(span(age, 0, .06)) * (1 - smooth(span(t, T_CHIP - .14, T_CHIP)))
            squash = pulse(t, T_PASS, .035, .06)
            rot.append(author.axis(2, 920 * age))
            sc.append([1 + .16 * squash, 1 + .16 * squash, 1 - .32 * squash + .52 * drive])
        elif t < T_IMPACT:
            rot.append(author.euler([t * 540.0, t * 220.0, t * 160.0]))
            sc.append([1.0, 1.0, 1.0])
        elif t < T_HITSTOP:
            hu = span(t, T_IMPACT, T_HITSTOP)
            sq = 1.0 + 0.34 * math.sin(hu * math.pi)
            rot.append(author.euler([-52.0, 0.0, hu * 720.0]))
            sc.append([sq, 1.0 / sq, sq])
        else:
            if f in (k(T_CUT5) - 1, k(T_CUT6) - 1, k(T_END)):
                vel = sub3(p, ball_path(t - 1 / KF))
            else:
                vel = sub3(ball_path(t + 1 / KF), p)
            if math.sqrt(kit.dot(vel, vel)) > 1e-4:
                aim_r = kit.aim(vel)
                rot.append(author.mul3(author.euler([0.0, 0.0, (t * 1440.0) % 360.0]), aim_r))
                sc.append([0.92, 0.92, 1.42])
            else:
                rot.append(IDENTITY)
                sc.append([1.0, 1.0, 1.0])
    return pos, rot, sc


# ---------------------------------------------------------------- Twin Golden Electric Lions

STRIDE_HZ = 3.65
OUTSIDE_LANE = 29
CHASE_LANE = 13
RUN_START = PARTNER_Z - 33
RUN_END = CASTER_Z0 - 9
RUN_SPEED = (RUN_END - RUN_START) / (T_LION_LEAP - T_LION_DASH)


def run_position(t, side):
    z = RUN_START + RUN_SPEED * (t - T_LION_DASH)
    turn = smooth(span(z, PARTNER_Z + 6, PARTNER_Z + 78))
    return side * lerp(OUTSIDE_LANE, CHASE_LANE, turn), z


def heading(t, side):
    before, _ = run_position(t - .025, side)
    after, _ = run_position(t + .025, side)
    return math.degrees(math.atan2(after - before, .05 * RUN_SPEED))


def _lion_kin(t, side):
    if t < T_LION_DASH:
        return {"visible": False, "pos": [0, 0, -72], "scale": 0.0}

    if t <= T_LION_LEAP:
        x, z = run_position(t, side)
        phase = ((t - T_LION_DASH) * STRIDE_HZ + side * .09) % 1
        angle = math.tau * (phase - .34)
        yaw = heading(t, side)
        settle = smooth(span(t, T_LION_LEAP - .13, T_LION_LEAP))
        size = lerp(.86, 1, smooth(span(t, T_LION_DASH, T_CUT1)))
        y = lerp(12.9 - 1.2 * math.cos(2 * angle), 10.8, settle)
        a = 31 * smooth(span(t, T_LION_DASH, T_LION_DASH + .08))
        return {
            "visible": True, "pos": [x, y * size, z],
            "pitch": lerp(7 * math.cos(angle), -14, settle),
            "yaw": yaw, "roll": 1.8 * math.sin(angle) * (1 - settle) - .35 * yaw,
            "flex": lerp(15 * math.sin(angle), -10, settle), "jaw": 32 + 7 * math.sin(t * 10),
            "gphase": phase, "gw": 1 - settle, "leap": -1, "alpha": a, "hind_alpha": a, "scale": size,
        }

    if t < T_CUT3:
        u = span(t, T_LION_LEAP, T_CUT3)
        push = smooth(span(u, 0, .31))
        height = lerp(10.8, caster_root_pos(t)[1] - 21, ease_out(u, 2.6))
        pos = [side * lerp(CHASE_LANE, 21, smooth(u)), height, lerp(RUN_END, APEX_Z - 6, ease_out(u, 2))]
        return {
            "visible": True, "pos": pos,
            "pitch": lerp(-14, -69, push), "yaw": -side * 8, "roll": -side * 10 * push,
            "flex": lerp(-10, 8, push), "jaw": 44,
            "gphase": 0, "gw": 0, "leap": push, "alpha": 31, "hind_alpha": 31, "scale": 1,
        }

    if t < T_CUT4:
        u = span(t, T_CUT3, T_CUT4)
        x = side * (21.0 + 3.5 * math.sin(u * math.pi))
        z = lerp(APEX_Z - 6.0, APEX_Z - 4.0, smooth(u))
        y = caster_root_pos(t)[1] - 21
        flicker = 0.5 + 0.5 * math.sin(t * 42.0 + side * 1.7)
        # Hindquarters partially dissolve into electricity (alpha drops 31 -> 11..18)
        hind_a = lerp(31.0, 11.0 + 7.0 * flicker, smooth(span(u, 0.15, 0.95)))
        return {
            "visible": True, "pos": [x, y, z],
            "pitch": lerp(-69, -53, smooth(u)),
            "yaw": -side * 10.0, "roll": -side * (12.0 + 6.0 * math.sin(t * 5.0)),
            "flex": lerp(8, 14, smooth(u)), "jaw": lerp(42.0, 56.0, u),
            "gphase": 0.0, "gw": 0.0, "leap": 1.0,
            "alpha": 31, "hind_alpha": hind_a, "scale": 1.0,
        }

    # Keep the faces opaque until the jaws close in on the ball.
    if t <= T_IMPACT + 0.24:
        u_conv = smooth(span(t, T_CUT4, T_IMPACT))
        x = side * lerp(21, 23, u_conv)
        y = lerp(APEX_Y - 21, IMPACT_PT[1] - 3, ease_out(u_conv, 1.4))
        z = lerp(APEX_Z - 4, APEX_Z - 11, u_conv)
        roar_u = smooth(span(t, T_ROAR - 0.12, T_ROAR + 0.14))
        jaw = lerp(42.0, 68.0, roar_u)
        diss_u = span(t, T_IMPACT, T_IMPACT + .16)
        flicker = 0.5 + 0.5 * math.sin(t * 55.0 + side)
        front_a = 31 * (1 - smooth(diss_u))
        hind_a = (13.0 + 6.0 * flicker) * (1.0 - ease_in(span(t, T_ROAR, T_IMPACT + 0.06), 1.3))
        sc = 1 - .85 * smooth(diss_u)
        x, y, z = lerp3([x, y, z], IMPACT_PT, smooth(diss_u))
        return {
            "visible": front_a > 0.5, "pos": [x, y, z],
            "pitch": lerp(-53, 6, ease_out(u_conv, 1.3)),
            "yaw": -side * lerp(10, 22, u_conv),
            "roll": -side * lerp(14.0, 6.0, u_conv),
            "flex": lerp(14, -14, roar_u), "jaw": jaw,
            "gphase": 0.0, "gw": 0.0, "leap": 1.0,
            "alpha": front_a, "hind_alpha": max(0.0, hind_a), "scale": sc,
        }

    return {
        "visible": False, "pos": [side * 12.0, IMPACT_PT[1], IMPACT_PT[2]],
        "pitch": 0.0, "yaw": 0.0, "roll": 0.0, "flex": 0.0, "jaw": 68.0,
        "gphase": 0.0, "gw": 0.0, "leap": 1.0, "alpha": 0.0, "hind_alpha": 0.0, "scale": 0.0,
    }


def _lion_parts_at(t, side):
    """Compute world transforms for all 23 sculpted lion parts at time t."""
    kin = _lion_kin(t, side)
    if not kin["visible"] or kin["scale"] <= 1e-4:
        return {"visible": False, "kin": kin, "parts": {}, "head": kin["pos"]}

    s = kin["scale"]
    root_pos = kin["pos"]
    root_rot = author.euler([kin["pitch"], kin["yaw"], kin["roll"]])

    def child_tf(parent_p, parent_r, local_off, local_rot):
        wp = add3(parent_p, kit.apply3(scale3(local_off, s), parent_r))
        wr = author.mul3(local_rot, parent_r)
        return wp, wr

    flex = kin["flex"]
    chest_p, chest_r = child_tf(root_pos, root_rot, [0.0, 0.4, 2.5], author.euler([-0.46 * flex, 0.0, 0.0]))
    hip_p, hip_r = child_tf(root_pos, root_rot, [0.0, 0.2, -3.5], author.euler([0.54 * flex, 0.0, 0.0]))

    gallop_bob = -7.5 * math.sin(kin["gphase"] * math.tau) * kin["gw"]
    neck_pitch = -22.0 + 0.35 * flex - 0.26 * kin["pitch"] + gallop_bob
    neck_p, neck_r = child_tf(chest_p, chest_r, [0.0, 2.6, 8.2], author.euler([neck_pitch, 0.0, 0.0]))
    head_pitch = 16.0 - 0.22 * kin["pitch"] - 0.35 * gallop_bob
    head_p, head_r = child_tf(neck_p, neck_r, [0.0, 2.2, 5.2], author.euler([head_pitch, 0.0, 0.0]))

    mane_flare = 1.06 + 0.06 * math.sin(t * 30.0 + side)
    mane_c_p, mane_c_r = child_tf(neck_p, neck_r, [0.0, 1.0, 1.8], author.euler([15.0, 0.0, 0.0]))
    mane_o_p, mane_o_r = child_tf(neck_p, neck_r, [0.0, 1.4, 3.8], author.euler([11.0, 0.0, 0.0]))
    jaw_p, jaw_r = child_tf(head_p, head_r, [0.0, -1.6, 1.6], author.euler([kin["jaw"], 0.0, 0.0]))

    parts = {
        "torso_chest": (chest_p, chest_r, [s, s, s]),
        "torso_hip":   (hip_p, hip_r, [s, s, s]),
        "neck":        (neck_p, neck_r, [s, s, s]),
        "mane_core":   (mane_c_p, mane_c_r, [s * 1.02] * 3),
        "mane_outer":  (mane_o_p, mane_o_r, [s * mane_flare, s * mane_flare, s * 1.04]),
        "head_upper":  (head_p, head_r, [s, s, s]),
        "jaw_lower":   (jaw_p, jaw_r, [s, s, s]),
    }

    for code, (land, release) in raion_mod.FOOTFALLS.items():
        front = code[0] == "f"
        sign = 1 if code[1] == "l" else -1
        parent = (chest_p, chest_r) if front else (hip_p, hip_r)
        offset = [4.5 * sign, -1.6, 5.8] if front else [4.2 * sign, -1, -6.2]
        origin, frame = child_tf(*parent, offset, IDENTITY)
        if kin["leap"] < 0:
            phase = (kin["gphase"] - land) % 1
            stance = release - land
            swing = span(phase, stance, 1)
            plant = t + (stance / 2 - phase) / STRIDE_HZ
            def footprint(time):
                x, z = run_position(time, side)
                step = [sign * (4 if front else 5.4) * s, 0, (8 if front else -9) * s]
                return add3([x, raion_mod.SOLE_Y, z], kit.apply3(step, kit.yaw(heading(time, side))))
            goal = lerp3(footprint(plant), footprint(plant + 1 / STRIDE_HZ), smooth(swing))
            goal[1] += 6.5 * s * math.sin(math.pi * swing)**2
            goal[2] -= 3.5 * s * math.sin(math.tau * swing) * math.sin(math.pi * swing)
            goal = lerp3(footprint(t), goal, kin["gw"])
            curl = 41 * pulse(swing, .41, .33, .38) * kin["gw"]
            raion_mod.place_paw(code, origin, s, goal, curl, parts)
            continue

        reach = kin["leap"]
        upper = lerp(28, -65 + sign * 4, reach) if front else lerp(-38, 76, reach)
        lower = lerp(-68, -24, reach) if front else lerp(78, 25, reach)
        segments = [(f"leg_{code}_u", upper, 7.6 if front else 8),
                    (f"leg_{code}_l", lower, raion_mod.FOREARM if front else raion_mod.SHIN)]
        if not front:
            segments.append((f"hock_{code}", -36, raion_mod.METATARSUS))
        for name, pitch, length in segments:
            frame = author.mul3(author.axis(0, pitch), frame)
            parts[name] = (origin, frame, [s] * 3)
            origin = add3(origin, kit.apply3([0, -length * s, 0], frame))
        paw = author.mul3(author.axis(0, (80 if front else 26) * reach), frame)
        parts[f"paw_{code}"] = (origin, paw, [s] * 3)

    tw1 = 26.0 * math.sin(t * 15.0 + side) * kin["gw"]
    tw2 = 34.0 * math.sin(t * 15.0 + side - 1.2) * kin["gw"]
    t1_p, t1_r = child_tf(hip_p, hip_r, [0.0, 2.2, -9.2], author.euler([-22.0, tw1 * 0.45, 0.0]))
    t2_p, t2_r = child_tf(t1_p, t1_r, [0.0, 0.0, -7.2], author.euler([16.0 + 0.35 * tw2, tw2 * 0.65, 0.0]))
    parts["tail_base"] = (t1_p, t1_r, [s, s, s])
    parts["tail_tip"] = (t2_p, t2_r, [s, s, s])

    return {"visible": True, "kin": kin, "parts": parts, "head": head_p}


# ---------------------------------------------------------------- Player Motion (L1 Caster, L2/L3 Partners)

def _arm(side, down, forward, elbow=24):
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0.0, sign * forward, sign * down], f"arm2{side}": [0.0, sign * elbow, 0.0]}


def _arms(left, right):
    return {**_arm("L", *left), **_arm("R", *right)}


def _init_joints(body_nodes):
    return {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)],
                        "r": [list(n["r"]) for _ in range(FRAMES)]} for n in body_nodes}


def _apply_keys(joints, pose_keys):
    names = sorted({nm for _, p in pose_keys for nm in p})
    for nm in names:
        keys = [(k(t), p[nm]) for t, p in pose_keys if nm in p]
        for f, eul in enumerate(kit.pose_track(keys, FRAMES)):
            joints[nm]["r"][f] = author.euler(eul)


def _animate_secondary(joints, body_nodes, wind_boost_fn):
    bind = {n["name"]: list(n["r"]) for n in body_nodes}
    for f in range(FRAMES):
        t = f / KF
        p0 = joints["root"]["t"][max(0, f - 1)]
        p1 = joints["root"]["t"][min(FRAMES - 1, f + 1)]
        vy = (p1[1] - p0[1]) * (KF * 0.5)
        spd = math.hypot(p1[0] - p0[0], p1[2] - p0[2]) * (KF * 0.5)
        boost = wind_boost_fn(t)
        billow = min(68.0, 8.0 + spd * 0.45 + abs(vy) * 0.14 + boost)
        fl1 = (4.5 + 0.06 * billow) * math.sin(t * 20.0)
        fl2 = (7.5 + 0.10 * billow) * math.sin(t * 20.0 - 1.1)
        m1 = max(4.0, min(68.0, billow + fl1))
        m2 = max(-10.0, min(46.0, 0.40 * billow + fl2))
        hair = max(0.0, min(40.0, 0.42 * billow + 0.4 * fl1))
        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(author.euler([0.0, 3.0 * math.sin(t * 10.0), m1]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(author.euler([0.0, 2.0 * math.sin(t * 10.0), m2]), bind["mant2"])
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(author.euler([0.0, 0.0, hair]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = author.mul3(author.euler([0.0, 0.0, sign * 0.25 * hair]), bind[side])


def caster_root_pos(t):
    if t < T_LEAP:
        return [0.0, 0.0, CASTER_Z0]
    if t < T_CUT3:
        u = span(t, T_LEAP, T_CUT3)
        return [0.0, 265 * (.36 * u + .64 * u**1.85), lerp(CASTER_Z0, 148.0, smooth(u))]
    if t < T_CUT4:
        u = span(t, T_CUT3, T_CUT4)
        return [0.0, lerp(265.0, APEX_Y, ease_out(u, 1.12)), lerp(148.0, APEX_Z, smooth(u))]
    if t < T_CUT5:
        # Sky apex hang -> slight recoil drift after overhead kick
        u_rec = smooth(span(t, T_HITSTOP, T_CUT5))
        return [0.0, APEX_Y + 6.0 * math.sin(span(t, T_CUT4, T_IMPACT) * math.pi) - 10.0 * u_rec,
                APEX_Z - 6.0 * u_rec]
    if t < T_CUT6:
        # Cut 05: Hanging & gently falling high above the tiny stadium!
        u = span(t, T_CUT5, T_CUT6)
        return [
            0.0,
            lerp(DROP_USER_POS0[1], DROP_USER_POS0[1] - 58.0, ease_in(u, 1.45)),
            lerp(DROP_USER_POS0[2], DROP_USER_POS0[2] - 8.0, smooth(u)),
        ]
    return [0.0, DROP_USER_POS0[1] - 65.0, DROP_USER_POS0[2] - 10.0]


CASTER_KEYS = [
    # Ready stance with flaming right leg coiled
    (0.00,         {"waist": [14, -18, 0],  "chest": [6, 12, 0],   **_arms((46, 26, 52), (48, -24, 58))}),
    (T_CUT2,       {"waist": [16, -22, 0],  "chest": [8, 16, 0],   **_arms((40, 32, 48), (44, -28, 62))}),
    # Quick chip-loft + deep explosive crouch coil!
    (T_CHIP,       {"waist": [-6, 12, 2],   "chest": [-4, -8, 0],  **_arms((34, -18, 40), (32, 36, 36))}),
    (T_LEAP - 0.04,{"waist": [38, 0, 0],    "chest": [18, 0, 0],   **_arms((44, -36, 76), (44, -36, 76))}),
    # EXPLOSIVE SKYWARD LAUNCH! Stretched heroic ascent
    (T_LEAP + 0.16,{"waist": [-10, 0, 0],   "chest": [-12, 0, 0],  **_arms((16, 56, 30), (16, 56, 30))}),
    (T_CUT3,       {"waist": [-14, -8, 0],  "chest": [-10, 6, 0],  **_arms((24, 48, 38), (28, -22, 46))}),
    (T_CUT4 - 0.10,{"waist": [-18, -12, 0], "chest": [-12, 8, 0],  **_arms((26, 44, 40), (26, -26, 48))}),
    # Cut 04: Swing UP into dramatic INVERTED OVERHEAD BICYCLE KICK!
    (T_CUT4 + 0.35,{"waist": [-74, 0, 0],   "chest": [-18, 0, 0],  **_arms((22, 40, 36), (22, 40, 36))}),
    (T_WHIP,       {"waist": [-118, -10, 4],"chest": [-26, 6, 0],  **_arms((18, -28, 32), (24, 44, 38))}),
    # Overhead whip IMPACT! Right flaming leg explodes up through the ball!
    (T_IMPACT,     {"waist": [-126, 12, 6], "chest": [-22, -10, 0],**_arms((20, -34, 28), (22, 50, 32))}),
    (T_HITSTOP,    {"waist": [-130, 16, 8], "chest": [-20, -12, 0],**_arms((22, -36, 30), (22, 52, 30))}),
    (T_CUT5 - 0.04,{"waist": [-116, 8, 4],  "chest": [-16, -6, 0], **_arms((26, -24, 36), (26, 40, 34))}),
    # Cut 05: Hanging & slowly unfolding/falling high in the sky watching the colossal shot plummet!
    (T_CUT5,       {"waist": [-82, 6, 4],   "chest": [-14, -4, 0], **_arms((24, -22, 38), (26, 36, 36))}),
    (T_CUT5 + 1.05,{"waist": [-54, 4, 2],   "chest": [-8, -2, 0],  **_arms((26, -16, 40), (28, 28, 38))}),
    (T_CUT6,       {"waist": [-32, 0, 0],   "chest": [-4, 0, 0],   **_arms((30, -10, 42), (30, 22, 40))}),
    (T_END,        {"waist": [-24, 0, 0],   "chest": [-2, 0, 0],   **_arms((32, -8, 42),  (32, 20, 40))}),
]


def build_caster_track(body_nodes):
    joints = _init_joints(body_nodes)
    rig = raion_mod.body_rig(body_nodes)
    s, hip_x, ankle_h = rig["scale"], rig["hip"], rig["ankle_h"]
    _apply_keys(joints, CASTER_KEYS)

    for f in range(FRAMES):
        t = f / KF
        rp = caster_root_pos(t)
        joints["root"]["t"][f] = rp
        joints["root"]["r"][f] = IDENTITY
        # Deep crouch right before leap
        dy = -0.8 - 4.4 * pulse(t, T_LEAP - 0.04, 0.14, 0.10)
        joints["waist"]["t"][f][1] = rig["waist_y"] + dy * s


        # Leg choreography
        if t < T_LEAP:
            # Grounded stance + snappy chip kick at T_CHIP
            ra = pulse(t, T_CHIP, 0.10, 0.14)
            lf = [hip_x + 1.4 * s, ankle_h, 1.2 * s]
            rf = [-(hip_x + 1.2 * s), ankle_h + .6 * s * ra, lerp(-1.4 * s, 2.6 * s, ra)]
            raion_mod.solve_leg_ik(joints, "L", f, lf, [0.16, 0.28, 0.94])
            raion_mod.solve_leg_ik(joints, "R", f, rf, [-0.14, 0.36, 0.92],
                                   foot_frame_root=author.axis(0, -12 * ra))
        elif t < T_CUT4:
            # Skyward rocket climb: left knee tucked high, right flaming leg stretched downward trailing fire!
            u = smooth(span(t, T_LEAP, T_LEAP + 0.35))
            joints["leg1L"]["r"][f] = author.euler([lerp(-20.0, -78.0, u), 0.0, 4.0])
            joints["leg2L"]["r"][f] = author.euler([lerp(20.0, 96.0, u), 0.0, 0.0])
            joints["leg3L"]["r"][f] = author.euler([26.0, 0.0, 0.0])
            joints["leg1R"]["r"][f] = author.euler([lerp(12.0, 22.0, u), 0.0, -4.0])
            joints["leg2R"]["r"][f] = author.euler([lerp(16.0, 14.0, u), 0.0, 0.0])
            joints["leg3R"]["r"][f] = author.euler([36.0, 0.0, 0.0])
        elif t < T_CUT5:
            # Overhead bicycle kick!
            if t < T_WHIP:
                u = smooth(span(t, T_CUT4, T_WHIP))
                # Left leg pumps forward as scissor counterbalance, right leg cocks back!
                joints["leg1L"]["r"][f] = author.euler([lerp(-78.0, -96.0, u), 0.0, 6.0])
                joints["leg2L"]["r"][f] = author.euler([lerp(96.0, 82.0, u), 0.0, 0.0])
                joints["leg3L"]["r"][f] = author.euler([24.0, 0.0, 0.0])
                joints["leg1R"]["r"][f] = author.euler([lerp(22.0, 42.0, u), 0.0, -6.0])
                joints["leg2R"]["r"][f] = author.euler([lerp(14.0, 84.0, u), 0.0, 0.0])
                joints["leg3R"]["r"][f] = author.euler([32.0, 0.0, 0.0])
            elif t < T_IMPACT:
                u = ease_in(span(t, T_WHIP, T_IMPACT), 1.6)
                # VIOLENT OVERHEAD SCISSOR WHIP! Right flaming leg snaps straight up-forward!
                joints["leg1L"]["r"][f] = author.euler([lerp(-96.0, 26.0, u), 0.0, 6.0])
                joints["leg2L"]["r"][f] = author.euler([lerp(82.0, 62.0, u), 0.0, 0.0])
                joints["leg3L"]["r"][f] = author.euler([22.0, 0.0, 0.0])
                joints["leg1R"]["r"][f] = author.euler([lerp(42, -20, u), 0.0, -4.0])
                joints["leg2R"]["r"][f] = author.euler([lerp(84.0, 10.0, u), 0.0, 0.0])
                joints["leg3R"]["r"][f] = author.euler([38.0, 0.0, 0.0])
            else:
                u = smooth(span(t, T_HITSTOP, T_CUT5))
                joints["leg1L"]["r"][f] = author.euler([lerp(26.0, -18.0, u), 0.0, 6.0])
                joints["leg2L"]["r"][f] = author.euler([lerp(62.0, 56.0, u), 0.0, 0.0])
                joints["leg3L"]["r"][f] = author.euler([22.0, 0.0, 0.0])
                joints["leg1R"]["r"][f] = author.euler([lerp(-20, 34, u), 0.0, -4.0])
                joints["leg2R"]["r"][f] = author.euler([lerp(10.0, 22.0, u), 0.0, 0.0])
                joints["leg3R"]["r"][f] = author.euler([38.0, 0.0, 0.0])
        else:
            # Cut 05-06: Hanging & slowly falling high above the stadium!
            u = smooth(span(t, T_CUT5, T_CUT6))
            joints["leg1L"]["r"][f] = author.euler([lerp(-30.0, -48.0, u), 0.0, 6.0])
            joints["leg2L"]["r"][f] = author.euler([lerp(62.0, 74.0, u), 0.0, 0.0])
            joints["leg3L"]["r"][f] = author.euler([20.0, 0.0, 0.0])
            joints["leg1R"]["r"][f] = author.euler([lerp(34, -24, u), 0.0, -6.0])
            joints["leg2R"]["r"][f] = author.euler([lerp(18.0, 44.0, u), 0.0, 0.0])
            joints["leg3R"]["r"][f] = author.euler([30.0, 0.0, 0.0])

        # Head gaze toward ball / goal
        bp = ball_path(t)
        if t < T_CUT3:
            gaze = [bp[0], max(14.0, bp[1]), bp[2] + 12.0]
        elif t < T_CUT5:
            gaze = bp
        else:
            gaze = [0.0, 20.0, 440.0]
        joints["head"]["r"][f] = raion_mod.safe_look_at(joints, f, gaze)

    toe = kit.world_point(joints, BOOT_CHAIN, k(T_IMPACT), [0, -1, 2])
    contact_offset = sub3(add3(IMPACT_PT, [0, 1.9, 0]), toe)
    for f in range(k(T_WHIP - .18), k(T_CUT5)):
        t = f / KF
        weight = smooth(span(t, T_WHIP - .18, T_IMPACT)) * (1 - smooth(span(t, T_HITSTOP, T_CUT5)))
        joints["root"]["t"][f] = add3(joints["root"]["t"][f], scale3(contact_offset, weight))

    _animate_secondary(joints, body_nodes, lambda t: 48.0 if T_LEAP <= t <= T_CUT6 else 10.0)
    return [joints[n["name"]] for n in body_nodes]


def build_partner_track(body_nodes, side):
    joints = _init_joints(body_nodes)
    rig = raion_mod.body_rig(body_nodes)
    s, hip_x, ankle_h = rig["scale"], rig["hip"], rig["ankle_h"]
    if side < 0:
        keys = [
            (0, [8, 8, 0], (48, 24, 32), (48, -24, 42)),
            (.34, [23, -36, -10], (24, 48, 46), (28, -42, 42)),
            (T_PASS, [11, 18, -14], (38, -26, 28), (18, 42, 24)),
            (.57, [-12, 44, -10], (24, -42, 18), (26, 54, 40)),
            (.97, [14, 12, 0], (52, -18, 32), (46, 28, 24)),
        ]
    else:
        keys = [
            (0, [13, -21, 8], (54, 35, 55), (54, -18, 76)),
            (6 / KF, [-7, -16, -14], (45, 48, 48), (-59, -12, 30)),
            (9 / KF, [-9, -13, -16], (42, 38, 38), (-61, -8, 24)),
            (T_POINT, [15, 12, 4], (36, -58, 30), (-32, 33, 2)),
            (T_PASS, [22, 23, 9], (34, -63, 28), (-10, 26, 2)),
            (.90, [13, 15, 5], (48, -48, 24), (-22, 33, 2)),
            (1.20, [10, 8, 0], (56, -12, 28), (18, 46, 24)),
        ]
    _apply_keys(joints, [(t, {"waist": waist, **_arms(left, right)}) for t, waist, left, right in keys])
    kick = kit.pose_track([(k(t), v) for t, v in [
        (0, [3, 0, -1]), (.34, [3, 5.8, -7.8]), (.40, [3, 3, -6]), (T_PASS, [3.3, .2, 2.6]),
        (.56, [3.6, 8.8, 8.7]), (.68, [4, 7.6, 7.9]), (.98, [3, 0, 2])]], FRAMES)
    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = [side * PARTNER_X, 0.0, PARTNER_Z]
        crouch = 1.1 + pulse(t, .32, .22, .22) if side < 0 else .4 + 1.6 * pulse(t, T_PASS, .16, .42)
        joints["waist"]["t"][f][1] = rig["waist_y"] - s * crouch
        left = [hip_x + s, ankle_h, -s]
        if side < 0:
            x, y, z = kick[f]
            left = [x * s, ankle_h + y * s, z * s]
        raion_mod.solve_leg_ik(joints, "L", f, left, [.16, .28, .94])
        raion_mod.solve_leg_ik(joints, "R", f, [-hip_x - s, ankle_h, 1.4 * s], [-.16, .28, .94])
        joints["head"]["r"][f] = raion_mod.safe_look_at(joints, f, [0, 16, CASTER_Z0])

    _animate_secondary(joints, body_nodes, lambda t: 54.0 * pulse(t, T_LION_DASH + 0.35, 0.18, 0.55))
    return [joints[n["name"]] for n in body_nodes]


BOOT_CHAIN = ["leg3R", "leg2R", "leg1R", "waist", "root"]


def player_nsbca(body_nodes, reference):
    t_s0 = build_caster_track(body_nodes)
    caster = dict(zip((n["name"] for n in body_nodes), t_s0))
    for f in range(k(T_LEAP), k(T_CUT4 + .32)):
        t = f / KF
        weight = smooth(span(t, T_LEAP, T_LEAP + .1)) * (1 - smooth(span(t, T_CUT4 + .1, T_CUT4 + .32)))
        delta = sub3(kit.world_point(reference, BOOT_CHAIN, f), kit.world_point(caster, BOOT_CHAIN, f))
        root = caster["root"]["t"]
        root[f] = add3(root[f], scale3(delta, weight))
    actors = [t_s0, build_partner_track(body_nodes, -1), build_partner_track(body_nodes, 1)]
    frames = []
    clips = []
    for actor, suffix in enumerate(("s0", "b0", "b1")):
        for nn, start, end in CUTS:
            visible = nn == "00" if actor else nn in ("02", "03", "04", "05")
            stride = 1 if nn in ("02", "04") or (actor and nn == "00") else 2
            first = len(frames)
            if visible:
                frames.extend((actor, f) for f in range(start, end, stride))
                frames.append((actor, end - stride if nn in ("04", "05") else end))
            else:
                rest = k(T_CUT1) if actor else start
                frames.extend([(actor, rest)] * 2)
            clips.append((f"{nn}_at_{suffix}", first, len(frames) - 1, SPEED / stride))
    joints = [{key: [actors[a][i][key][f] for a, f in frames] for key in ("t", "r")}
              for i in range(len(body_nodes))]
    return author.build_ctb(clips), author.build_nsbca("pcm", len(frames), joints)


# ---------------------------------------------------------------- Cinematography (GREAT HEIGHT & SPEED!)

def camera_at(cut_nn, t):
    if cut_nn == "00":
        pull = smooth(span(t, T_PASS - .07, T_PASS + .32))
        advance = span(t, T_PASS + .26, T_CUT1)
        eye = [lerp(-12, 6, pull), 8 + 7 * pull + 34 * advance,
               PARTNER_Z + lerp(51, 114, pull) + 91 * advance]
        target = [0, lerp(11.8, 8, pull), PARTNER_Z + 2 + 108 * advance]
        return add3(eye, shake(t * KF, T_PASS * KF, 1.35, decay=5, length=7)), target
    if cut_nn == "01":
        u = smooth(span(t, T_CUT1, T_CUT2))
        _, z = run_position(t, 1)
        focus = lerp(z, ball_path(t)[2], .42)
        eye = [lerp(-75, -123, u), lerp(54, 19, u), focus + lerp(91, 48, u)]
        return eye, [0, 10, focus]

    if cut_nn == "02":
        cp = caster_root_pos(t)
        if t < T_LEAP:
            u = smooth(span(t, T_CUT2, T_LEAP))
            eye = lerp3([-46, 8, CASTER_Z0 + 49], [-26, 9, CASTER_Z0 + 43], u)
            return eye, [0, 10, CASTER_Z0 - 4]
        pull = smooth(span(t, T_LEAP, T_LION_LEAP - .04))
        chase = smooth(span(t, T_LION_LEAP, T_CUT3))
        gap = max(0, cp[1] - _lion_kin(t, 1)["pos"][1])
        depth = lerp(43, 107, pull) + 1.68 * max(0, gap - 10)
        center = cp[1] + 10 + 5 * pull - .5 * gap
        eye = [lerp(-26, -44, pull), center - 1 - 27 * pull - 8 * chase, cp[2] + depth]
        return eye, [0, center, cp[2] - 4 * (1 - chase)]
    if cut_nn == "03":
        u = smooth(span(t, T_CUT3, T_CUT4))
        cp = caster_root_pos(t)
        eye = add3(cp, [lerp(-42, 26, u), lerp(79, 18, u), lerp(76, 93, u)])
        return eye, cp

    # Keep the scissor kick visible between the two heads.
    if cut_nn == "04":
        if t < T_IMPACT:
            u = smooth(span(t, T_CUT4, T_IMPACT))
            eye = add3(IMPACT_PT, [lerp(28, -17, u), lerp(17, 1, u), lerp(91, 78, u)])
            return eye, add3(IMPACT_PT, [0, lerp(-16, -5, u), 0])
        if t < T_HITSTOP:
            u = span(t, T_IMPACT, T_HITSTOP)
            eye = lerp3([-19.5, IMPACT_PT[1] + 1, IMPACT_PT[2] + 78],
                        [-52.0, IMPACT_PT[1] - 2.0, IMPACT_PT[2] + 14.0], smooth(u))
            look = [0.0, IMPACT_PT[1] + 2.0, IMPACT_PT[2]]
            sh = shake(t * KF, T_IMPACT * KF, 3.2, decay=5.0, length=18)
            return add3(eye, sh), add3(look, scale3(sh, 0.5))
        u = ease_out(span(t, T_HITSTOP, T_CUT5), 1.6)
        bp = ball_path(t)
        eye = lerp3([-52.0, IMPACT_PT[1] - 2.0, IMPACT_PT[2] + 14.0],
                    [-72.0, IMPACT_PT[1] + 18.0, IMPACT_PT[2] - 22.0], u)
        look = lerp3([0.0, IMPACT_PT[1] + 2.0, IMPACT_PT[2]], bp, 0.88 * u)
        sh = shake(t * KF, T_HITSTOP * KF, 2.4, decay=3.5, length=14)
        return add3(eye, sh), look

    if cut_nn == "05":
        u = span(t, T_CUT5, T_CUT6)
        cp = caster_root_pos(t)
        bp = ball_path(t)
        eye = [
            lerp(-104, -135, smooth(u)),
            cp[1] + lerp(36, 75, smooth(u)),
            cp[2] + lerp(-89, -95, smooth(u)),
        ]
        look = lerp3(cp, bp, lerp(.32, .68, smooth(u)))
        sh = shake(t * KF, (T_CUT5 + 0.05) * KF, 1.1, decay=12.0, length=60)
        return add3(eye, sh), look

    # Cut 06: Pitchside low-angle finale tracking the blazing plasma-fire-lightning meteor straight into the goal mouth!
    u = span(t, T_CUT6, T_END)
    bp = ball_path(t)
    eye = lerp3([-105, 18, 417], [-74, 8, 489], smooth(u))
    look = add3(bp, [0, 12, -15])
    sh = shake(t * KF, T_CUT6 * KF, 2.0, decay=9.0, length=42)
    return add3(eye, sh), add3(look, scale3(sh, 0.35))


def camera_roll(cut_nn, t):
    if cut_nn == "01":
        return -7.5
    if cut_nn == "02":
        return lerp(0.0, -9.0, smooth(span(t, T_LEAP, T_CUT3)))
    if cut_nn == "03":
        return -8.0 * math.sin(span(t, T_CUT3, T_CUT4) * math.pi)
    if cut_nn == "04":
        return lerp(-6.0, 12.0, smooth(span(t, T_WHIP, T_HITSTOP)))
    if cut_nn == "05":
        return 6.0
    if cut_nn == "06":
        return -8.5
    return 0.0


def camera_eye_at(t):
    for nn, a, b in CUT_TIMES:
        if t < b or nn == CUT_TIMES[-1][0]:
            return camera_at(nn, t)[0]
    return camera_at("06", t)[0]


# ---------------------------------------------------------------- VFX Track Container & PAC Writer

class Track:
    def __init__(self, name, nframes=VFX_FRAMES, max_alpha=31, scroll_u=0.0, scroll_v=0.0):
        self.name = name
        self.max_alpha = max_alpha
        self.scroll_u = scroll_u
        self.scroll_v = scroll_v
        self.t = [[0.0, 0.0, 0.0] for _ in range(nframes)]
        self.r = [IDENTITY] * nframes
        self.s = [[0.0, 0.0, 0.0] for _ in range(nframes)]
        self.a = [0] * nframes
        self.vis = [False] * nframes

    def show(self, f, pos, rot=IDENTITY, sc=1.0, alpha=None):
        a = self.max_alpha if alpha is None else max(0, min(self.max_alpha, round(alpha)))
        if a <= 0:
            return
        self.t[f] = list(pos)
        self.r[f] = list(rot)
        self.s[f] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        self.a[f] = a
        self.vis[f] = True

    def finalize(self):
        n = len(self.vis)
        vis_idx = [i for i, v in enumerate(self.vis) if v]
        if not vis_idx:
            return
        last = vis_idx[0]
        for i in range(n):
            if self.vis[i]:
                last = i
            else:
                nxt = next((j for j in vis_idx if j > i), last)
                ref = nxt if (i < vis_idx[0] or (nxt - i) < (i - last)) else last
                self.t[i] = list(self.t[ref])
                self.r[i] = list(self.r[ref])


def _write_eff_pac(slot_num, model_name, parts_spec, textures, tracks, nframes=VFX_FRAMES, kf=VFX_KF, cuts=VFX_CUTS, speed=VFX_SPEED):
    nsbmd = effectmodel.build(model_name, parts_spec, textures)
    for tr in tracks.values():
        tr.finalize()
    ordered = [tracks[p["name"]] for p in parts_spec]
    joints = [{"t": [[0.0, 0.0, 0.0]] * nframes, "r": [IDENTITY] * nframes, "s": [[1.0, 1.0, 1.0]] * nframes}]
    joints += [{"t": tr.t, "r": tr.r, "s": tr.s} for tr in ordered]
    motion = nsbca.parse(author.build_nsbca(model_name, nframes, joints))
    for node in motion["anims"][0]["nodes"]:
        for axis in node.get("s", []):
            if "values" in axis and all(-32768 <= v <= 32767 for pair in axis["values"] for v in pair):
                axis["fx16"] = True
    motion_bytes = nsbca.build(motion)

    def const(v):
        return {"info": 0x2000 | nframes, "const": v}

    mats = [{
        "name": tr.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF),
        "specular": const(0), "emission": const(0), "alpha": {"info": nframes, "data": tr.a},
    } for tr in ordered]
    nsbma_bytes = nsbma.encode({
        "format": "nsbma", "version": 1,
        "anims": [{"name": model_name, "frames": nframes, "flag": 1, "materials": mats}],
    })

    ta_mats = []
    for tr in ordered:
        if tr.scroll_u != 0.0 or tr.scroll_v != 0.0:
            mat = {
                "name": tr.name,
                "scaleS": {"last": nframes, "flags": 48, "const": 4096},
                "scaleT": {"last": nframes, "flags": 48, "const": 4096},
                "rotation": {"last": nframes, "flags": 32, "const": 0x10000000},
                "transS": ({"last": nframes, "flags": 0, "data": [round((tr.scroll_u * (ef / kf)) * 4096) for ef in range(nframes)]}
                           if tr.scroll_u != 0.0 else {"last": nframes, "flags": 48, "const": 0}),
                "transT": ({"last": nframes, "flags": 0, "data": [round((tr.scroll_v * (ef / kf)) * 4096) for ef in range(nframes)]}
                           if tr.scroll_v != 0.0 else {"last": nframes, "flags": 48, "const": 0}),
            }
            ta_mats.append(mat)
    nsbta_bytes = (
        nsbta.encode({"format": "nsbta", "version": 1,
                      "anims": [{"name": model_name, "frames": nframes, "flag": 1, "mode": 3, "materials": ta_mats}]})
        if ta_mats else b""
    )
    slot5 = ("05.nsbta", nsbta_bytes) if nsbta_bytes else ("05.bin", b"")
    clip_list = [(f"{nn}_ef", s, min(nframes - 1, e)) for nn, s, e in cuts]
    code = ACT * 100 + slot_num
    pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
    kit.write_pac(pac, [
        ("00.efct", EFCT_HEADER), ("01.nsbmd", nsbmd), ("02.ctb", kit.clip_table(clip_list, speed)),
        ("03.nsbca", motion_bytes), ("04.nsbma", nsbma_bytes), slot5, ("06.bin", b""),
    ])
    tot = sum(fp.stat().st_size for fp in pac.iterdir() if fp.is_file())
    print(f"  {pac.name}: {tot / 1024:.1f} KB (nsbmd={len(nsbmd)/1024:.1f}K, nsbca={len(motion_bytes)/1024:.1f}K)")
    return {"code": code, "file": pac.name}


# ---------------------------------------------------------------- Effect 1 & 2: Sculpted Golden Lions

HIND_PARTS = {"torso_hip", "leg_bl_u", "leg_bl_l", "hock_bl", "paw_bl",
              "leg_br_u", "leg_br_l", "hock_br", "paw_br", "tail_base", "tail_tip"}


def _lion_parts_spec():
    opaque = {"cull": "front", "depthUpdate": False, "alpha": 31, "polyId": 16}
    specs = [
        {"name": "torso_chest", "texture": "lion_fur",       "polygons": raion_mod.build_lion_torso_chest(), **opaque},
        {"name": "torso_hip",   "texture": "lion_fur",       "polygons": raion_mod.build_lion_torso_hip(),   **opaque},
        {"name": "neck",        "texture": "lion_fur",       "polygons": raion_mod.build_lion_neck(),        **opaque},
        {"name": "mane_core",   "texture": "lion_mane_core", "polygons": raion_mod.build_lion_mane_core(),   **opaque},
        {"name": "head_upper",  "texture": "lion_face",      "polygons": raion_mod.build_lion_head(),        **opaque},
        {"name": "jaw_lower",   "texture": "lion_face",      "polygons": raion_mod.build_lion_jaw(),         **opaque},
    ]
    for level, builder, front, hind in (
        ("u", raion_mod.build_lion_upper_leg, (7.6, 2.6), (8.0, 2.9)),
        ("l", raion_mod.build_lion_lower_leg, (raion_mod.FOREARM, 1.60), (raion_mod.SHIN, 1.65)),
    ):
        for code in ("fl", "fr", "bl", "br"):
            is_f = code[0] == "f"
            specs.append({"name": f"leg_{code}_{level}", "texture": "lion_fur",
                          "polygons": builder(*(front if is_f else hind), is_front=is_f), **opaque})
    for code in ("fl", "fr", "bl", "br"):
        if code[0] == "b":
            specs.append({"name": f"hock_{code}", "texture": "lion_fur", "polygons": raion_mod.build_lion_hock(), **opaque})
        specs.append({"name": f"paw_{code}", "texture": "lion_fur", "polygons": raion_mod.build_lion_paw(code[0] == "f"), **opaque})
    specs.extend([
        {"name": "tail_base",  "texture": "lion_fur",       "polygons": raion_mod.build_lion_tail_base(), **opaque},
        {"name": "tail_tip",   "texture": "lion_mane_core", "polygons": raion_mod.build_lion_tail_tip(),  **opaque},
        {"name": "mane_outer", "texture": "lion_mane",      "polygons": raion_mod.build_lion_mane(),
         "cull": "none", "depthUpdate": False, "alpha": 28, "polyId": 30},
    ])
    return specs


LION_END_F = min(VFX_FRAMES - 1, round((T_IMPACT + 0.30) * VFX_KF) + 2)
LION_CUTS = [(nn, s, e) if nn in ("00", "01", "02", "03", "04") else (nn, 0, 1) for nn, s, e in VFX_CUTS]


def build_lion_pac(slot_num, side, lion_tex):
    specs = _lion_parts_spec()
    tracks = {p["name"]: Track(p["name"], LION_END_F, 28 if p["name"] == "mane_outer" else 31) for p in specs}
    for f in range(LION_END_F):
        t = f / VFX_KF
        lk = _lion_parts_at(t, side)
        if not lk["visible"]:
            continue
        kin = lk["kin"]
        for nm, (pos, rot, sc) in lk["parts"].items():
            a = kin["hind_alpha"] if nm in HIND_PARTS else kin["alpha"]
            if nm == "mane_outer":
                a = min(28.0, a * 0.92)
            tracks[nm].show(f, pos, rot, sc, a)
    return _write_eff_pac(slot_num, f"ri_lion{slot_num}", specs, lion_tex, tracks,
                          nframes=LION_END_F, kf=VFX_KF, cuts=LION_CUTS, speed=VFX_SPEED)


# ---------------------------------------------------------------- Effect 3: Unified Calligraphic Fire + Electric Lightning + Plasma

def _p(name, texture, polygons, poly_id, repeat=(False, False)):
    return {"name": name, "texture": texture, "polygons": polygons, "alpha": 31, "cull": "none",
            "polyId": poly_id, "repeat": repeat}


def pass_streaks():
    strokes = []
    for offset, length, width in ((-1.35, 29, .36), (0, 42, .64), (1.5, 34, .4)):
        tail = offset * 2.6
        strokes.append([((x, 0, z), (.5, .5), (.82, .96, 1))
                        for x, z in ((offset - width, 0), (tail - .04, -length),
                                     (tail + .04, -length), (offset + width, 0))])
    return strokes


def build_vfx_pac(ref_joints):
    specs = [
        # かえんいっぴつ kicking-leg fire-inkstroke spiral!
        _p("leg_coil0", "ki_flame", ki_art.spin_ribbon(2.0, 3.6, 0.0, 9.2, 6.2, 1.35, 0.0, 18), 1),
        _p("leg_coil1", "ki_flame", ki_art.spin_ribbon(2.2, 3.8, 0.4, 7.6, 4.8, 1.10, math.pi, 16), 2),
        # Ground takeoff fire-inkstroke burst
        _p("takeoff_enso", "ki_ens_sc", ki_art.ground_quad(18.0, 18.0, y=0.4), 3),
        # LONG calligraphic fire trails during stratospheric climb (strictly z in [0..100]!)
        _p("climb_tr0", "ki_ip_red", art.thick_wave_ribbon(100.0, 9.5, amp_x=4.5, amp_y=4.0, waves=2.0, phase=0.0, segs=12), 4, repeat=(False, True)),
        _p("climb_tr1", "ki_rib_sc", art.thick_wave_ribbon(100.0, 7.5, amp_x=6.0, amp_y=5.0, waves=2.4, phase=2.2, segs=12), 5, repeat=(False, True)),
        # Overhead kick brush-fire slash arc
        _p("kick_arc", "ki_rib_sc", art.kick_arc_mesh(radius=15.0, width=9.0, segs=12), 6, repeat=(False, True)),
        # Crushing Fire + Electricity PLASMA Impact Detonation!
        _p("imp_rays",  "ki_imp_r",    ki_art.billboard_quad(22.0, 22.0), 7),
        _p("imp_core",  "ri_plasma",   ki_art.billboard_quad(16.0, 16.0), 8),
        _p("imp_enso",  "ki_ens_sc",   ki_art.billboard_quad(24.0, 24.0), 9),
        _p("pls_ring",  "elec_ring",   raion_mod.square(36.0), 10),
        _p("pls_star",  "elec_bolt_a", raion_mod.burst_star_mesh(8, 3.0, 36.0, 5.8, seed=0.0), 11),
        # Twin lion electric cages & streaks (gallop + partial-electric climb!)
        _p("cage_l",    "elec_bolt_a", raion_mod.bolt_cage_mesh(6, 11.5, 9.5, 26.0, 4.2, seed=1.1), 12),
        _p("cage_r",    "elec_bolt_b", raion_mod.bolt_cage_mesh(6, 11.5, 9.5, 26.0, 4.2, seed=4.3), 13),
        _p("streak_l",  "elec_bolt_a", art.jagged_stream_3d(100.0, 7.0, amp=10.0, segs=8, seed=2.2), 14),
        _p("streak_r",  "elec_bolt_b", art.jagged_stream_3d(100.0, 7.0, amp=10.0, segs=8, seed=5.4), 15),
        *[_p(f"drop_f{i}", tex, art.plasma_trail(lane), 17 + i, repeat=(False, True))
          for i, (lane, tex) in enumerate(((0, "ki_ip_red"), (-1, "ki_rib_sc"), (1, "ki_rib_or")))],
        *[_p(f"drop_e{i}", tex, art.plasma_trail(lane, bolt=True), 20 + i)
          for i, (lane, tex) in enumerate(((-1, "elec_bolt_a"), (1, "elec_bolt_b")))],
        _p("cinders", "ki_ember", art.cinders(), 22),
        _p("pass_wake", "ri_plasma", pass_streaks(), 26),
        _p("corona", "ki_halo", raion_mod.square(35), 25),
        # Blazing Plasma-Electric Ball Orb & Cage!
        _p("ball_orb",  "ri_plasma",   raion_mod.square(15.0), 23),
        _p("ball_cage", "elec_bolt_a", raion_mod.bolt_cage_mesh(6, 8.0, 8.0, 14.0, 3.6, seed=7.7), 24),
    ]
    scrolls = {
        "climb_tr0": -10.5, "climb_tr1": -12.0, "kick_arc": -11.0,
        "drop_f0": -4.5, "drop_f1": -5.7, "drop_f2": -3.8,
    }
    samples, ranges = cut_samples(VFX_CUTS)
    tracks = {p["name"]: Track(p["name"], len(samples), 31, scroll_v=scrolls.get(p["name"], 0.0)) for p in specs}
    chain_r_knee  = ["leg2R", "leg1R", "waist", "root"]

    for f, sample in enumerate(samples):
        t = sample / VFX_KF
        pf = min(FRAMES - 1, round(t * KF))
        eye = camera_eye_at(t)
        bp = ball_path(t)

        if T_PASS <= t < T_PASS + .26:
            u = span(t, T_PASS, T_PASS + .26)
            tracks["imp_rays"].show(f, PASS_FROM, kit.billboard(PASS_FROM, eye, spin=72 * u),
                                    .25 + .50 * ease_out(u, 2), 31 * (1 - u))
        if T_PASS < t < T_CHIP:
            wake = ball_path(max(T_PASS, t - .26))
            rot = kit.aim(sub3(bp, wake), up=sub3(eye, bp))
            tracks["pass_wake"].show(f, bp, rot, [1, 1, (bp[2] - wake[2]) / 42], 24)

        # The wake folds forward into a strike from each jaw.
        for side, tag in ((-1, "r"), (1, "l")):
            lk = _lion_kin(t, side)
            if lk["visible"] and lk["alpha"] > 2.0:
                lp = lk["pos"]
                lrot = author.euler([lk["pitch"], lk["yaw"], lk["roll"]])
                boost = 1.0 + 0.55 * smooth(span(t, T_CUT3, T_IMPACT))
                a_c = min(lk["alpha"], 27 * (.72 + .28 * math.sin(t * 44 + side)) * boost)
                tracks[f"cage_{tag}"].show(f, lp, author.mul3(author.euler([0, 0, (t * 460 * side) % 360]), lrot),
                                           [1.05 * boost, 1.05 * boost, 1.15 * boost], a_c)
                # Trailing jagged lightning stream behind each lion (especially fierce as they turn into electricity!)
                tail_len = lerp(66, 110, smooth(span(t, T_CUT3, T_CUT4)))
                fwd = kit.apply3([0.0, 0.0, 1.0], lrot)
                st_orig = sub3(lp, scale3(fwd, tail_len))
                if t >= T_ROAR:
                    merge = smooth(span(t, T_ROAR, T_IMPACT))
                    head = _lion_parts_at(t, side)["head"]
                    st_orig = lerp3(st_orig, head, merge)
                    strike = sub3(lerp3(lp, IMPACT_PT, merge), st_orig)
                    tail_len = max(.1, math.sqrt(kit.dot(strike, strike)))
                    fwd = scale3(strike, 1 / tail_len)
                st_rot = kit.aim(fwd, up=(0.0, 0.0, 1.0) if abs(fwd[1]) > 0.85 else (0.0, 1.0, 0.0))
                tracks[f"streak_{tag}"].show(f, st_orig, author.mul3(author.euler([0, 0, (t * 320 * side) % 360]), st_rot),
                                             [1.0 * boost, 1.0 * boost, tail_len / 100.0], min(31.0, 28.0 * boost))

        # 2. かえんいっぴつ kicking-leg fire-inkstroke spiral (Cut 02 -> Cut 05)
        if T_CUT2 <= t <= T_CUT5 + 1.20:
            ankle = kit.world_point(ref_joints, BOOT_CHAIN, pf)
            knee = kit.world_point(ref_joints, chain_r_knee, pf)
            up_leg = unit(sub3(knee, ankle))
            ref = [1.0, 0.0, 0.0] if abs(up_leg[0]) < 0.85 else [0.0, 0.0, 1.0]
            lx = unit(kit.cross(up_leg, ref))
            lz = kit.cross(lx, up_leg)
            leg_rot = kit.basis(lx, up_leg, lz)
            fade = 1.0 - smooth(span(t, T_CUT5 + 0.40, T_CUT5 + 1.20))
            boost = 1.0 + 0.30 * pulse(t, T_IMPACT, 0.25, 0.35)
            for i, alpha in enumerate((31, 26)):
                rot = author.mul3(kit.yaw(t * 420.0 + i * 160.0), leg_rot)
                tracks[f"leg_coil{i}"].show(f, ankle, rot, [boost, boost, boost], alpha * fade)

        # 3. Explosive ground fire burst at T_LEAP
        if T_LEAP - 0.06 <= t <= T_CUT3:
            u = span(t, T_LEAP - 0.06, T_LEAP + 0.65)
            if u < 1.0:
                a = 31.0 * (1.0 - ease_in(u, 1.5))
                tracks["takeoff_enso"].show(f, [0.0, 0.4, CASTER_Z0], kit.yaw(t * 240.0), lerp(0.5, 2.4, ease_out(u, 2.0)), a)

        # Overlap the shin coil to cover interpolation between effect keys.
        if T_LEAP + 0.05 <= t <= T_CUT4 + 0.20:
            ankle = kit.world_point(ref_joints, BOOT_CHAIN, pf)
            env = smooth(span(t, T_LEAP + 0.05, T_LEAP + 0.28)) * (1.0 - smooth(span(t, T_CUT4 - 0.15, T_CUT4 + 0.20)))
            tr_len = lerp(35.0, 134.0, smooth(span(t, T_LEAP, T_CUT3 + 0.60)))
            tail_pt = [ankle[0], max(2.0, ankle[1] - tr_len), ankle[2] - 4.0]
            knee = kit.world_point(ref_joints, chain_r_knee, pf)
            tip = lerp3(ankle, knee, .70)
            seg_vec = sub3(tip, tail_pt)
            actual_len = math.sqrt(kit.dot(seg_vec, seg_vec))
            if actual_len > 6.0:
                rot = kit.aim(seg_vec, up=(0.0, 0.0, 1.0))
                for i, (nm, w_sc, spin) in enumerate((("climb_tr0", 1.32, 0.0), ("climb_tr1", 1.0, 150.0))):
                    r_i = author.mul3(author.euler([0.0, 0.0, spin + t * 220.0]), rot)
                    tracks[nm].show(f, tail_pt, r_i, [w_sc, w_sc, actual_len / 100.0], (31.0 - 3 * i) * env)

        # 5. Overhead kick fire-inkstroke slash arc (Cut 04)
        if T_WHIP - 0.08 <= t <= T_HITSTOP + 0.14:
            u = span(t, T_WHIP - 0.08, T_HITSTOP + 0.14)
            a = 31.0 * smooth(span(u, 0.0, 0.18)) * (1.0 - smooth(span(u, 0.68, 1.0)))
            tracks["kick_arc"].show(f, [0.0, IMPACT_PT[1] - 8.0, IMPACT_PT[2] - 4.0],
                                    author.euler([lerp(-25.0, 35.0, u), 0.0, 0.0]), lerp(0.85, 1.30, u), a)

        # 6. CRUSHING Fire + Electricity PLASMA Impact Detonation (Cut 04)
        if T_IMPACT <= t <= T_CUT5 - 0.02:
            age = t - T_IMPACT
            u_imp = span(t, T_IMPACT, T_CUT5 - 0.02)
            kick_p = 1.0 + 0.35 * pulse(t, T_HITSTOP, 0.03, 0.14)
            a_r = 31.0 * (1.0 - ease_in(span(u_imp, 0.55, 1.0), 1.4))
            tracks["imp_rays"].show(f, IMPACT_PT, kit.billboard(IMPACT_PT, eye, spin=age * 160.0),
                                    lerp(.45, 1.20, ease_out(span(age, 0.0, 0.14), 2.6)) * kick_p, a_r)
            tracks["imp_core"].show(f, IMPACT_PT, kit.billboard(IMPACT_PT, eye, spin=-age * 240.0),
                                    lerp(.45, 1.05, ease_out(span(age, 0.0, 0.12), 2.5)) * kick_p, a_r)
            tracks["imp_enso"].show(f, IMPACT_PT, kit.billboard(IMPACT_PT, eye, spin=age * 280.0),
                                    lerp(0.35, 1.85, ease_out(u_imp, 2.0)), 30.0 * (1.0 - ease_in(u_imp, 1.3)))
            tracks["pls_ring"].show(f, IMPACT_PT, kit.billboard(IMPACT_PT, eye, spin=-age * 260.0),
                                    lerp(0.45, 2.20, ease_out(u_imp, 2.0)), a_r)
            tracks["pls_star"].show(f, IMPACT_PT, author.euler([age * 200.0, age * 280.0, 0.0]),
                                    lerp(.40, 1.25, ease_out(u_imp, 2.2)), a_r)

        if t >= T_HITSTOP:
            if t < T_CUT5:
                direction = unit([0, -320, 240])
                length = lerp(10, 265, ease_out(span(t, T_HITSTOP, T_CUT5), 1.4))
            elif t < T_CUT6:
                direction = unit(sub3(DROP_BALL_P3, DROP_BALL_P0))
                length = lerp(56, 334, drop_progress(t))
            else:
                direction = unit(sub3(FINAL_BALL_P1, FINAL_BALL_P0))
                length = 220
            origin = sub3(bp, scale3(direction, length))
            frame = kit.aim(direction, up=sub3(eye, bp))
            size = lerp(.56, 1.05, drop_progress(t)) if T_CUT5 <= t < T_CUT6 else .72
            scale = [size, size, length / 100]
            for i in range(3):
                twist = 14 * math.sin(7 * t + i) + 9 * (i - 1)
                rot = author.mul3(author.axis(2, twist), frame)
                tracks[f"drop_f{i}"].show(f, origin, rot, scale, 31)
            for i in range(2):
                twist = 22 * math.sin(23 * t + 3 * i)
                rot = author.mul3(author.axis(2, twist), frame)
                tracks[f"drop_e{i}"].show(f, origin, rot, scale, 24 + 7 * math.sin(33 * t + 3 * i))
            tracks["cinders"].show(f, origin, author.mul3(author.axis(2, 230 * t), frame), scale, 30)
            orb = add3(bp, scale3(unit(sub3(bp, eye)), 2))
            tracks["corona"].show(f, orb, kit.billboard(orb, eye, spin=t * 430), 1.2 * size, 31)
            tracks["ball_orb"].show(f, orb, kit.billboard(orb, eye, spin=-t * 640),
                                    (1.65 + .13 * math.sin(t * 24)) * size, 31)
            tracks["ball_cage"].show(f, bp, author.euler([t * 420, t * 560, 0]), 1.52 * size, 30)

    return _write_eff_pac(3, "ri_vfx", specs, art.make_vfx_textures(), tracks, nframes=len(samples), cuts=ranges)


# ---------------------------------------------------------------- Build Motion, Camera, Ball & Effect PACs

def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))

    samples, ranges = cut_samples(CUTS)
    shots = []
    for nn, s, e in CUTS:
        cut = [(*camera_at(nn, f / KF), math.radians(camera_roll(nn, f / KF))) for f in range(s, e)]
        (eye, target, roll), (eye0, target0, _) = cut[-1], cut[-2] if len(cut) > 1 else cut[-1]
        cut.append((add3(eye, sub3(eye, eye0)), add3(target, sub3(target, target0)), roll))
        shots.extend(cut)
    c_frames = len(shots)
    c_joints = []
    for node in rig_nodes:
        if node["name"] == "eye":
            t = [eye for eye, _, _ in shots]
        elif node["name"] == "lookat":
            t = [target for _, target, _ in shots]
        elif node["name"] == "roll":
            t = [[math.sin(a), math.cos(a), 0.0] for _, _, a in shots]
        else:
            t = [node["t"]] * c_frames
        c_joints.append({"t": t, "r": [node["r"]] * c_frames})
    kit.write_pac(cmr_dir, [
        ("00.nsbmd", rig.read_bytes()),
        ("01.nsbca", author.build_nsbca("cmr", c_frames, c_joints)),
        ("02.ctb", kit.clip_table([(f"{nn}_cm", s, e) for nn, s, e in ranges], SPEED)),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    bt, br, bs = build_ball_track(samples)
    b_joints = [
        {"t": bt, "r": br, "s": bs} if node["name"] == "waist"
        else {"t": [node["t"]] * len(samples), "r": [node["r"]] * len(samples)}
        for node in ball_nodes
    ]
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    kit.write_pac(bal_dir, [
        ("00.bin", b""), ("01.ctb", kit.clip_table([(f"{nn}_bl", s, e) for nn, s, e in ranges], SPEED)),
        ("02.nsbca", author.build_nsbca("bal", len(samples), b_joints)),
        ("03.bin", b""), ("04.bin", b""), ("05.bin", b""),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    ref_joints = None
    pcm_entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        if body_type == 0:
            t_s0 = build_caster_track(nodes)
            ref_joints = {n["name"]: j for n, j in zip(nodes, t_s0)}
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        player_clips, motion = player_nsbca(nodes, ref_joints)
        kit.write_pac(pcm_dir, [
            ("00.bin", b""), ("01.ctb", player_clips), ("02.nsbca", motion),
            ("03.bin", b""), ("04.bin", b""), ("05.bin", b""),
        ])
        pcm_entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", pcm_entries)
    return ref_joints


def build_effect_pacs(ref_joints):
    lion_tex = r_art.build(["lion_fur", "lion_mane_core", "lion_face", "lion_mane"])
    entries = [
        build_lion_pac(1, side=+1, lion_tex=lion_tex),
        build_lion_pac(2, side=-1, lion_tex=lion_tex),
        build_vfx_pac(ref_joints),
    ]
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- Act Script & Frame-Exact IE3 SFX Cues

CUES = [
    # Pass and signal
    ("00", T_POINT,          "cmd_snap"),
    ("00", T_PASS,           "kick_smash"),
    ("00", T_LION_DASH + .12, "lion_roar"),
    ("00", T_LION_DASH + 0.04, "elec_surge"),
    # Cut 01: Twin lions electric gallop!
    ("01", T_CUT1,           "elec_surge"),
    ("01", T_CUT1 + .24,     "thunder_crack"),
    ("01", T_CUT1 + .48,     "cmd_snap"),
    # Cut 02: かえんいっぴつ leg spiral + skyward leap!
    ("02", T_CUT2 + 0.04,    "fire_ignite"),
    ("02", T_CHIP,           "cmd_snap"),
    ("02", T_LEAP,           "leap_whoosh"),
    ("02", T_LEAP + 0.04,    "fire_ignite"),
    ("02", T_LION_LEAP,      "elec_surge"),
    # Climb
    ("03", T_CUT3 + 0.06,    "leap_whoosh"),
    ("03", T_CUT3 + 0.35,    "elec_surge"),
    ("03", T_CUT3 + 0.95,    "thunder_crack"),
    ("03", T_CUT3 + 1.35,    "fire_ignite"),
    # Cut 04: Overhead kick + double lion roar + CRUSHING PLASMA IMPACT!
    ("04", T_ROAR,           "lion_roar"),
    ("04", T_ROAR + 0.04,    "thunder_crack"),
    ("04", T_WHIP,           "leap_whoosh"),
    ("04", T_IMPACT,         "kick_smash"),
    ("04", T_IMPACT + 0.02,  "elec_shock"),
    ("04", T_HITSTOP,        "shot_roar"),
    # Cut 05: Extended vertigo sky drop!
    ("05", T_CUT5 + 0.04,    "elec_surge"),
    ("05", T_CUT5 + 0.35,    "shot_roar"),
    ("05", T_CUT5 + 0.85,    "thunder_crack"),
    ("05", T_CUT5 + 1.30,    "fire_ignite"),
    # Cut 06: Pitchside finale meteor dive!
    ("06", T_CUT6 + 0.02,    "elec_shock"),
    ("06", T_CUT6 + 0.04,    "shot_roar"),
    ("06", T_CUT6 + 0.55,    "kick_smash"),
]


def _sound_cues(cut_idx):
    nn, start, _ = CUTS[cut_idx]
    lines = []
    for cut_nn, sec, sound in CUES:
        if cut_nn != nn:
            continue
        tick = max(0, round((sec * KF - start) / SPEED))
        lines.append(f"        at_frame {tick} {{\n            play_se 2, {art.SOUND_INDEX[sound]} &\n        }}\n")
    return "".join(lines)


def act_script():
    last = CUTS[-1][0]
    eff_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in (1, 2, 3))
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
    create_player L2, 0, 2
    load_player_motion L2, 0
    set_player_pos L2, 0, 0.0, 0.0, 0.0
    create_player L3, 0, 2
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
{eff_setup}    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 360, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L5
    nameplate_show 1
    setup_end &
    set &L4, sub(op_4005("{last}_cm"), 12)
    fade_in 1 &"""]

    for i, (nn, s_frame, _) in enumerate(CUTS):
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_at_b0" &',
            f'            play_player_clip L3, 0, "{nn}_at_b1" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
        ]
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in (1, 2, 3)]
        if nn == "02":
            body.extend(f"            set_player_pos L{n}, 0, 0.0, -700.0, 0.0 &" for n in (2, 3))
        if nn == "04":
            body.append("            op_3083 L1, 0, 0 &")
            body.append("            op_3081 0, 0 &")
        elif nn == "05":
            body.append("            op_3083 L1, 0, 0 &")
            body.append("            op_3081 0, 1 &")
        body.append(f'            op_3048 "{nn}_cm" &')

        extra = ""
        if nn == "00":
            extra = (
                "        at_frame 40 {\n            move_sprite 0, 128, 162, 20\n        }\n"
                f"        at_frame {round((T_LION_DASH * KF) / SPEED)} {{\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
            )
        elif nn == "02":
            t_leap_tick = max(0, round((T_LEAP * KF - s_frame) / SPEED))
            extra = (
                "        at_frame 0 {\n            set_effect_mode 0, 0 &\n        }\n"
                f"        at_frame {t_leap_tick} {{\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
            )
        elif nn == "04":
            t_imp_tick = max(0, round((T_IMPACT * KF - s_frame) / SPEED))
            extra = (
                "        at_frame 0 {\n            set_effect_mode 0, 0 &\n        }\n"
                f"        at_frame {t_imp_tick} {{\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "            op_3077 3 &\n"
                "        }\n"
            )
        elif nn == "05":
            extra = "        at_frame 0 {\n            set_effect_mode 0, 0 &\n        }\n"
        elif nn == "06":
            extra = (
                "        at_frame 0 {\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
                "        at_frame 12 {\n"
                "            move_sprite 0, -104, 162, 20\n"
                "        }\n"
                "        at_frame L4 {\n"
                "            fade_out 1\n"
                "        }\n"
            )
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extra + _sound_cues(i) + "    }")

    lines.append(
        "    free_player L1, 0\n"
        "    free_player L2, 0\n"
        "    free_player L3, 0\n"
        "    free_ball 0\n"
        "    free_effect 0\n"
        "    free_effect 1\n"
        "    free_effect 2\n"
        "    free_effect 3\n"
        "    free_sprite 0\n"
        "    nameplate_destroy\n"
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


# ---------------------------------------------------------------- Name Banner & List Plate (らいおうインフェルノ)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("ら", 346, (28, 48),   (17, 26)),  # ならくおとし
    ("い", 322, (60, 80),   (33, 42)),  # とうめいフェイント
    ("お", 283, (109, 128), (55, 63)),  # イナズマ１ごうおとし (native 10-char condensed!)
    ("う", 283, (94, 109),  (49, 55)),  # イナズマ１ごうおとし (native 10-char condensed!)
    ("イ", 322, (111, 127), (56, 64)),  # とうめいフェイント
    ("ン", 322, (127, 143), (64, 71)),  # とうめいフェイント
    ("フ", 322, (80, 95),   (42, 49)),  # とうめいフェイント
    ("ェ", 322, (96, 110),  (49, 56)),  # とうめいフェイント
    ("ル", 104, (140, 157), (68, 77)),  # イリュージョンボール (native 10-char condensed!)
    ("ノ", 309, (2, 17),    (8, 15)),   # ノーザンインパクト (native 9-char condensed!)
]
BANNER_GAPS = [0, 0, 0, 0, 0, 0, 0, 0, 0]
PLATE_GAPS  = [1, 1, 1, 1, 1, 1, 0, 1, 1]


def build_name_images():
    b_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols, _ in LETTERS]
    p_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols) for _, src, _, cols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c104.png", b_glyphs, BANNER_GAPS, cell=160)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c104.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000104.png", p_glyphs, PLATE_GAPS, start=9)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = (text.replace(previous, previous + entry) if previous in text
                else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry))
        meson.write_text(text)


# ---------------------------------------------------------------- Hissatsu Command Registration

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[247]  # ビッグバン (TP 67 Fire 3P Shoot, power 120)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 7,         # Shoot
        "element": 3,          # 火 (Fire)
        "tpCost": 67,
        "power": 120,
        "conditionIdx": 0,
        "partnerCount": 2,     # 3P move
        "partner1Param": 14,   # Partner 1 must know hissatsu 468 (らいおん)
        "partner1Value": RAION_SLOT,
        "partner2Param": 14,   # Partner 2 must know hissatsu 468 (らいおん)
        "partner2Value": RAION_SLOT,
        "flags": 0,
        "growthType": 2,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    written = game.save(doc)
    # Teach らいおうインフェルノ to Gouenji (10) & らいおん to Hiroto (3004) so 2x らいおん users exist!
    teach.teach_move(str(DEFAULT_CASTER), SLOT, slot_idx=1, level=1, min_tp=120)
    teach.teach_move(str(DEFAULT_PARTNER2), RAION_SLOT, slot_idx=0, level=1, min_tp=90)
    return written


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true", help="only build animation pacs")
    args = ap.parse_args()
    print(f"Building {NAME} (slot {SLOT}, act {ACT}, {T_END:.2f}s / {FRAMES}f)...")
    ref_joints = build_motion_pacs()
    build_effect_pacs(ref_joints)
    if args.dry_run:
        print("Dry-run complete (animation pacs written).")
        return
    art.install_sound_bank()
    save_scripts()
    build_name_images()
    written = add_hissatsu()
    print(f"Done! {NAME} installed (slot {SLOT}, act {ACT}); data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
