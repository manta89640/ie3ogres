#!/usr/bin/env python3
"""Generate らいおうインフェルノ (雷王インフェルノ): TP 67 Fire 3P Ultimate Shoot with a lion pair and a かえんいっぴつ finisher.

A driven pass sends the lions around the helpers and in behind the ball.
The lions flank a midair scissor volley and discharge into the departing shot.
"""

import argparse
import math
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))
sys.path.insert(0, str(ROOT / "tools" / "mods"))

import animation
from goose_cannon import arm_ik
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
from nitro import author, effectmodel, motion, nsbca  # noqa: E402

SLOT = 487
ACT = 109780
NAME = "らいおうインフェルノ"
DESCRIPTION = "[火/ひ]\u3000ＴＰ６７\u3000３[人/にん]\nシュート[技/わざ]"
RAION_SLOT = 468
KAEN_IPPITSU_SLOT = 483
SOUND_BANK = art.SOUND_BANK

DEFAULT_CASTER = 10      # ごうえんじ
DEFAULT_PARTNER2 = 3004  # ヒロト (taught らいおん alongside きどう unit 30)

KF = 30
SPEED = 0.5
VFX_KF = 15
VFX_SPEED = 0.25
EFFECT_SCALE = 64.0
EFCT_HEADER = b"EFCT_20070702" + bytes(19)


def k(sec):
    return round(sec * KF)


T_POINT = 18 / KF
T_PASS = 11 / VFX_KF
T_LION_DASH = T_PASS
T_CUT1 = 20 / VFX_KF
T_CUT2 = 30 / VFX_KF
T_LAUNCH = 36 / VFX_KF
LEAP_FRAME = k(T_LAUNCH) + 20
T_LEAP = LEAP_FRAME / KF
T_LION_LEAP = (LEAP_FRAME + 8) / KF
T_SKY_CHASE = (LEAP_FRAME + 16) / KF
T_APEX = (LEAP_FRAME + 30) / KF
T_ROAR = (LEAP_FRAME + 36) / KF
T_LUNGE = (LEAP_FRAME + 42) / KF
T_WHIP = (LEAP_FRAME + 50) / KF
T_COIL = T_WHIP - 6 / KF
T_AIR_KICK = T_WHIP - 1 / VFX_KF
T_DRIVE = T_WHIP + 3 / KF
T_IMPACT = (LEAP_FRAME + 56) / KF
T_HITSTOP = (LEAP_FRAME + 62) / KF
T_BURST = (LEAP_FRAME + 64) / KF
T_CUT5 = (LEAP_FRAME + 72) / KF
T_CUT6 = (LEAP_FRAME + 92) / KF
T_END = (LEAP_FRAME + 112) / KF

CUT_TIMES = [
    ("00", 0.00,        T_CUT1),
    ("01", T_CUT1,      T_CUT2),
    ("02", T_CUT2,      T_SKY_CHASE),
    ("03", T_SKY_CHASE, T_ROAR),
    ("04", T_ROAR,      T_CUT5),
    ("05", T_CUT5,      T_CUT6),
    ("06", T_CUT6,      T_END),
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2] + 1
VFX_CUTS = [(nn, round(a * VFX_KF), round(b * VFX_KF)) for nn, a, b in CUT_TIMES]
VFX_FRAMES = VFX_CUTS[-1][2] + 1

# Key world positions
PARTNER_Z = -242.0
PARTNER_X = 9.5
CASTER_Z0 = 140.0
APEX_Y = 405.0
APEX_Z = 154.0
IMPACT_PT = [-2.5, APEX_Y + 12, APEX_Z + 11]
PASS_FROM = [-PARTNER_X - 3.0, 2.2, PARTNER_Z + 5.1]
RECEIVE = [-3.9, 5.2, CASTER_Z0 + 4.7]

GOAL = [0, 18, 1280]
SHOT_AXIS = unit(sub3(GOAL, IMPACT_PT))


@lru_cache(maxsize=1)
def pass_path():
    strike = k(T_PASS)
    receive = k(T_LAUNCH)
    dur = receive - strike
    keys = [
        (strike - 8, [0, 0, -5]), (strike, [0, 0, 0]),
        (strike + max(2, round(dur * 0.04)), [3.8, .2, 24]),
        (strike + max(4, round(dur * 0.12)), [12, 1.5, 58]),
        (strike + max(8, round(dur * 0.24)), [17, 2.9, 110]),
        (strike + max(14, round(dur * 0.42)), [20, 3.3, 182]),
        (strike + max(24, round(dur * 0.68)), [14, 2.7, 282]),
        (receive - 6, [5.5, 1.8, 344]),
        (receive - 2, [4.8, 2.6, 372]),
        (receive, sub3(RECEIVE, PASS_FROM)),
    ]
    # Keep the incoming tangent for the release, but hold the ball still until contact.
    path = kit.pose_track(keys, receive + 1)
    return [add3(PASS_FROM, path[max(f, strike)]) for f in range(receive + 1)]


def ball_path(t):
    if t < T_LAUNCH:
        frame = max(0, t * KF)
        i = min(int(frame), len(pass_path()) - 2)
        return lerp3(pass_path()[i], pass_path()[i + 1], frame - i)
    if t < T_APEX:
        rise = span(t, T_LAUNCH, T_APEX)
        return [lerp(RECEIVE[0], IMPACT_PT[0], rise),
                lerp(RECEIVE[1], IMPACT_PT[1] + 17, ease_out(rise, 2)),
                lerp(RECEIVE[2], IMPACT_PT[2], rise)]
    if t < T_IMPACT:
        u = span(t, T_APEX, T_IMPACT)
        return add3(IMPACT_PT, [0, 17 * (1 - u * u), 0])
    if t <= T_HITSTOP:
        carry = volley_carry()
        frame = (t - T_IMPACT) * KF
        i = min(int(frame), len(carry) - 2)
        return lerp3(carry[i], carry[i + 1], frame - i)
    u = span(t, T_HITSTOP, T_END)
    flight = 0.78 * u + 0.22 * (u ** 1.75)
    launch = volley_carry()[-1]
    return lerp3(launch, GOAL, flight)


def cut_samples(cuts, double_rate=()):
    # Each clip owns its endpoint.
    samples, ranges = [], []
    for nn, start, end in cuts:
        first = len(samples)
        if nn in double_rate:
            samples.extend(f * .5 for f in range(start * 2, end * 2))
        else:
            samples.extend(range(start, end))
        samples.append(end)
        ranges.append((nn, first, len(samples) - 1))
    return samples, ranges


def shot_charge(t):
    flight = span(t, T_HITSTOP, T_END)
    finish = smooth(span(t, T_CUT6, T_END - .1))
    return .6 * flight + .4 * finish


def build_ball_track(samples):
    pos, rot, sc = [], [], []
    for f in samples:
        t = f / KF
        p = ball_path(t)
        pos.append(p)
        if t < T_LAUNCH:
            age = max(0, t - T_PASS)
            drive = smooth(span(age, 0, .06)) * (1 - smooth(span(t, T_LAUNCH - .14, T_LAUNCH)))
            squash = pulse(t, T_PASS, .035, .06)
            rot.append(author.euler([max(t, T_PASS) * 820, 0, 460 * age]))
            sc.append([1 + .16 * squash, 1 + .16 * squash, 1 - .32 * squash + .08 * drive])
        elif t < T_LAUNCH + .2:
            stretch = pulse(t, T_LAUNCH + 1 / KF, 1 / KF, .16)
            squash = 1 - span(t, T_LAUNCH, T_LAUNCH + 1 / KF)
            width = 1 + .18 * squash - .15 * stretch
            rot.append(author.axis(1, 840 * (t - T_LAUNCH)))
            sc.append([width, 1 - .3 * squash + 1.4 * stretch, width])
        elif t < T_IMPACT:
            rot.append(author.euler([t * 540.0, t * 220.0, t * 160.0]))
            diameter = lerp(1, 1.26, smooth(span(t, T_ROAR, T_WHIP)))
            sc.append([diameter] * 3)
        elif t < T_HITSTOP:
            squash = .34 * pulse(t, T_IMPACT + .05, .10, .16) + .16 * span(t, T_IMPACT, T_HITSTOP)
            rot.append(kit.aim(SHOT_AXIS))
            sc.append(scale3([1 + .95 * squash, 1 + .95 * squash, max(0.46, 1 - 1.32 * squash)], 1.26))
        else:
            spin = author.axis(2, t * 1800 % 360)
            rot.append(author.mul3(spin, kit.aim(SHOT_AXIS)))
            sc.append(scale3([0.84, 0.84, 1.88], lerp(1.05, 1.55, shot_charge(t))))
    return pos, rot, sc


# ---------------------------------------------------------------- Twin Golden Electric Lions

STRIDES = 5
RUN_DURATION = 74 / KF
STRIDE_HZ = STRIDES / RUN_DURATION
STRIDE_OFFSET = -.10
OUTSIDE_LANE = 45
CHASE_LANE = 13
RUN_START = PARTNER_Z - 33
RUN_END = CASTER_Z0 - 9
RUN_SPEED = (RUN_END - RUN_START) / RUN_DURATION


def run_elapsed(t):
    # Stretch the chase between cuts so the final approach stays locked to takeoff.
    delay = T_LION_LEAP - T_LION_DASH - RUN_DURATION
    return t - T_LION_DASH - delay * smooth(span(t, T_CUT1, T_LAUNCH))


def run_position(elapsed, side):
    z = RUN_START + RUN_SPEED * elapsed
    turn = smooth(span(z, PARTNER_Z + 66, PARTNER_Z + 159))
    return side * lerp(OUTSIDE_LANE, CHASE_LANE, turn), z


def heading(elapsed, side):
    before, _ = run_position(elapsed - .025, side)
    after, _ = run_position(elapsed + .025, side)
    return math.degrees(math.atan2(after - before, .05 * RUN_SPEED))


def kick_camera_yaw(t):
    return lerp(-16, -57, smooth(span(t, T_SKY_CHASE, T_COIL)))


def _lion_kin(t, side):
    if t < T_LION_DASH:
        return {"visible": False, "pos": [0, 0, -72], "scale": 0.0}

    if t <= T_LION_LEAP:
        elapsed = run_elapsed(t)
        x, z = run_position(elapsed, side)
        phase = (elapsed * STRIDE_HZ + STRIDE_OFFSET + side * .025) % 1
        angle = math.tau * (phase - .34)
        yaw = heading(elapsed, side)
        settle = smooth(span(t, T_LION_LEAP - .13, T_LION_LEAP))
        size = lerp(.86, 1, smooth(span(t, T_LION_DASH, T_CUT1)))
        y = lerp(13.6 - 1.35 * math.cos(2 * angle) - 1.75 * math.cos(angle - .74), 10.8, settle)
        a = 31 * smooth(span(t, T_LION_DASH + .065, T_LION_DASH + .27))
        hind = 31 * smooth(span(t, T_LION_DASH + .20, T_LION_DASH + .40))
        return {
            "visible": True, "pos": [x, y * size, z],
            "pitch": lerp(9 * math.cos(angle), -14, settle),
            "yaw": yaw, "roll": 1.8 * math.sin(angle) * (1 - settle) - .35 * yaw,
            "flex": lerp(19 * math.sin(angle), -10, settle), "jaw": 32 + 7 * math.sin(t * 10),
            "gphase": phase, "gw": 1 - settle, "leap": -1, "alpha": a, "hind_alpha": hind, "scale": size,
        }

    if t < T_SKY_CHASE:
        u = span(t, T_LION_LEAP, T_SKY_CHASE)
        push = smooth(span(u, 0, .31))
        height = lerp(10.8, caster_root_pos(t)[1] - 21, ease_out(u, 2.6))
        pos = [side * lerp(CHASE_LANE, 21, smooth(u)), height, lerp(RUN_END, APEX_Z - 6, ease_out(u, 2))]
        return {
            "visible": True, "pos": pos,
            "pitch": lerp(-14, -69, push), "yaw": -side * 8, "roll": -side * 10 * push,
            "flex": lerp(-10, 8, push), "jaw": 44,
            "gphase": 0, "gw": 0, "leap": push, "alpha": 31, "hind_alpha": 31, "scale": 1,
        }

    if t < T_APEX:
        u = span(t, T_SKY_CHASE, T_APEX)
        turn = smooth(u)
        angle = kick_camera_yaw(t)
        lane = side * (21 + turn + 4 * math.sin(u * math.pi))
        offset = [lane, lerp(-21, -6, turn), lerp(0, -3, turn)]
        pivot = [0, caster_root_pos(t)[1], lerp(APEX_Z - 6, APEX_Z, turn)]
        pos = add3(pivot, kit.apply3(offset, kit.yaw(angle * turn)))
        return {
            "visible": True, "pos": pos,
            "pitch": lerp(-69, -76, turn),
            "yaw": lerp(-side * 8, angle - side * 50, turn),
            "roll": -side * lerp(10, 8, turn),
            "flex": 8 * (1 - turn), "jaw": lerp(44, 52, turn),
            "gphase": 0.0, "gw": 0.0, "leap": 1.0,
            "alpha": 31, "hind_alpha": 31, "scale": 1.0,
        }

    if t < T_IMPACT:
        rise = span(t, T_APEX, T_LUNGE)
        shoulders = smooth(span(t, T_LUNGE - 2 / VFX_KF, T_COIL))
        hips = smooth(span(t, T_LUNGE, T_AIR_KICK))
        tuck = smooth(span(t, T_LUNGE - .18, T_COIL))
        drive = smooth(span(t, T_COIL, T_WHIP))
        flight = span(t, T_COIL, T_IMPACT)
        angle = kick_camera_yaw(t)
        lane = side * lerp(22, 33 + 2.5 * side, ease_out(rise, 1.6))
        apex = [lane - side * (4 * shoulders + 6 * hips),
                lerp(-6, 47 + side, rise) - 3 * drive, lerp(-3, -34, rise)]
        dive_pitch = 14 if side < 0 else 33
        pivot = add3([0, APEX_Y, APEX_Z], kit.apply3(apex, kit.yaw(angle)))
        head = lerp3(pivot, ball_path(t), flight ** 1.48)
        return {
            "visible": True, "pos": head,
            "pitch": -76 + 47 * (shoulders + hips) + dive_pitch * drive,
            "yaw": angle - side * (50 + 34 * rise),
            "roll": -side * (8 - 6 * rise),
            "flex": -74 * (shoulders - hips), "jaw": 52 + 16 * rise - 41 * flight,
            "gphase": 0, "gw": 0, "leap": 1, "tuck": tuck, "drive": drive,
            "hip_drive": smooth(span(t, T_COIL, T_AIR_KICK)),
            "hock_drive": smooth(span(t, T_COIL + 1 / VFX_KF, T_WHIP)),
            "alpha": 31, "hind_alpha": 31, "scale": 1 - .34 * rise - .22 * flight,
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
    chest_p, chest_r = child_tf(root_pos, root_rot, [0.0, 0.4, 2.5], author.euler([-0.46 * flex, 0, 0.0]))
    hip_p, hip_r = child_tf(root_pos, root_rot, [0.0, 0.2, -3.5], author.euler([0.54 * flex, 0, 0.0]))

    gallop_bob = -7.5 * math.sin(kin["gphase"] * math.tau) * kin["gw"]
    neck_pitch = -22.0 + 0.35 * flex - 0.26 * kin["pitch"] + gallop_bob
    neck_p, neck_r = child_tf(chest_p, chest_r, [0.0, 2.6, 8.2], author.euler([neck_pitch, 0, 0.0]))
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
            stance = min(release - land, .16)
            swing = span(phase, stance, 1)
            elapsed = run_elapsed(t)
            plant = elapsed + (stance / 2 - phase) / STRIDE_HZ
            def footprint(time):
                x, z = run_position(time, side)
                step = [sign * (4 if front else 5.4) * s, 0, (8 if front else -9) * s]
                return add3([x, raion_mod.SOLE_Y, z], kit.apply3(step, kit.yaw(heading(time, side))))
            goal = lerp3(footprint(plant), footprint(plant + 1 / STRIDE_HZ), smooth(swing))
            goal[1] += 7.3 * s * math.sin(math.pi * swing)**2
            goal[2] -= 1.7 * s * math.sin(math.tau * swing) * math.sin(math.pi * swing)
            goal = lerp3(footprint(elapsed), goal, kin["gw"])
            curl = 41 * pulse(swing, .41, .33, .38) * kin["gw"]
            raion_mod.place_paw(code, origin, s, goal, curl, parts)
            continue

        reach = kin["leap"]
        upper = lerp(28, -65 + sign * 4, reach) if front else lerp(-38, 76, reach)
        lower = lerp(-68, -24, reach) if front else lerp(78, 25, reach)
        hock = -36
        if "tuck" in kin:
            tuck, drive = kin["tuck"], kin["drive"]
            if front:
                upper += 124 * tuck
                lower -= 108 * tuck
            else:
                upper += -116 * tuck + 124 * kin["hip_drive"]
                lower += 107 * tuck - 116 * drive
                hock += -63 * tuck + 84 * kin["hock_drive"]
        segments = [(f"leg_{code}_u", upper, 7.6 if front else 8),
                    (f"leg_{code}_l", lower, raion_mod.FOREARM if front else raion_mod.SHIN)]
        if not front:
            segments.append((f"hock_{code}", hock, raion_mod.METATARSUS))
        for name, pitch, length in segments:
            frame = author.mul3(author.axis(0, pitch), frame)
            parts[name] = (origin, frame, [s] * 3)
            origin = add3(origin, kit.apply3([0, -length * s, 0], frame))
        paw = author.mul3(author.axis(0, (80 if front else 26) * reach), frame)
        parts[f"paw_{code}"] = (origin, paw, [s] * 3)

    tw1 = 26.0 * math.sin(t * 15.0 + side) * kin["gw"]
    tw2 = 34.0 * math.sin(t * 15.0 + side - 1.2) * kin["gw"]
    tw1 += side * (68 * pulse(t, T_COIL, .31, .24) - 73 * pulse(t, T_WHIP + .07, .22, .31))
    tw2 += side * (63 * pulse(t, T_COIL + .09, .31, .22) - 68 * pulse(t, T_IMPACT, .19, .26))
    t1_p, t1_r = child_tf(hip_p, hip_r, [0.0, 2.2, -9.2], author.euler([-22.0, tw1 * 0.45, 0.0]))
    t2_p, t2_r = child_tf(t1_p, t1_r, [0.0, 0.0, -7.2], author.euler([16.0 + 0.35 * tw2, tw2 * 0.65, 0.0]))
    parts["tail_base"] = (t1_p, t1_r, [s, s, s])
    parts["tail_tip"] = (t2_p, t2_r, [s, s, s])

    if t > T_SKY_CHASE:
        shift = scale3(sub3(root_pos, head_p), smooth(span(t, T_SKY_CHASE, T_APEX)))
        parts = {name: (add3(pos, shift), rot, scale) for name, (pos, rot, scale) in parts.items()}
        head_p = parts["head_upper"][0]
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
        hair = round(max(0, min(40, .42 * billow + .4 * fl1)))
        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(author.euler([0, round(3 * math.sin(t * 10)), round(m1)]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(author.euler([0, round(2 * math.sin(t * 10)), round(m2)]), bind["mant2"])
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(author.euler([0.0, 0.0, hair]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = author.mul3(author.euler([0.0, 0.0, sign * 0.25 * hair]), bind[side])


def caster_root_pos(t):
    if t < T_LEAP:
        return [0.0, 0.0, CASTER_Z0]
    if t < T_SKY_CHASE:
        u = span(t, T_LEAP, T_SKY_CHASE)
        return [0, 198 * (.68 * u + .32 * u * u), lerp(CASTER_Z0, 148, smooth(u))]
    if t < T_APEX:
        u = span(t, T_SKY_CHASE, T_APEX)
        return [0, lerp(198, APEX_Y, ease_out(u, 1.36)), lerp(148, APEX_Z - 8, u)]
    u = span(t, T_APEX, T_IMPACT)
    fall = max(0, t - T_HITSTOP)
    return [0, APEX_Y + 18 * u * (1 - u) - 23 * fall - 36 * fall**2,
            APEX_Z - 8 * (1 - u) + 12 * fall + 3 * ease_out(span(fall, 0, .18), 2)]


INSTEP = [0, -.65, 1.55]
CASTER_KEYS = [
    (T_CUT2, {"waist": [16, -12, -4], "chest": [11, 4, -6], **_arms((44, 21, 62), (31, -25, 44))}),
    (T_LAUNCH - .27, {"waist": [42, -48, -14], "chest": [26, 14, 5], **_arms((3, 59, 59), (-17, -68, 27))}),
    (T_LAUNCH - .13, {"waist": [43, -47, -17], "chest": [30, 11, 8], **_arms((-14, 66, 56), (-32, -80, 13))}),
    (T_LAUNCH - .06, {"waist": [14, -16, -15], "chest": [26, -9, 8], **_arms((-19, 41, 72), (1, -62, 42))}),
    (T_LAUNCH, {"waist": [-21, 18, -9], "chest": [2, -28, 8], **_arms((9, -7, 54), (32, -13, 78))}),
    (T_LAUNCH + .10, {"waist": [-48, 39, -5], "chest": [-24, -16, 4], **_arms((17, -72, 21), (3, 66, 51))}),
    (T_LAUNCH + .20, {"waist": [-44, 49, -8], "chest": [-25, -11, 2], **_arms((7, -79, 18), (-9, 67, 38))}),
    (T_LAUNCH + .30, {"waist": [-9, 31, -9], "chest": [-12, -9, 4], **_arms((14, -63, 25), (26, 32, 58))}),
    (T_LAUNCH + .43, {"waist": [29, 13, -6], "chest": [9, -11, 3], **_arms((26, -39, 37), (42, -12, 73))}),
    (T_LEAP - .20, {"waist": [35, 10, -5], "chest": [13, -9, 2], **_arms((23, -46, 32), (37, -24, 69))}),
    (T_LEAP - .10, {"waist": [47, 5, -4], "chest": [20, -8, 0], **_arms((12, -66, 23), (22, -49, 51))}),
    (T_LEAP - .07, {"waist": [38, 1, 1], "chest": [29, -5, 1], **_arms((4, -82, 19), (11, -75, 28))}),
    (T_LEAP, {"waist": [1, -4, 3], "chest": [17, 7, -4], **_arms((51, 8, 87), (45, -24, 63))}),
    (T_LEAP + .13, {"waist": [-18, -21, 7], "chest": [-16, 4, -11], **_arms((-41, 72, 28), (25, -48, 94))}),
    (T_LEAP + .37, {"waist": [-7, -42, 12], "chest": [-7, 17, -3], **_arms((-67, 38, 12), (37, -68, 72))}),
    (T_SKY_CHASE, {"waist": [13, -31, 5], "chest": [16, 31, 9], **_arms((-29, 36, 42), (42, -39, 94))}),
    (T_SKY_CHASE + .27, {"waist": [34, 12, -17], "chest": [22, -33, -7], **_arms((29, 66, 89), (11, -61, 51))}),
    (T_APEX, {"waist": [17, -15, -14], "chest": [16, 10, 2], **_arms((17, 43, 82), (-22, -50, 46))}),
    (T_ROAR, {"waist": [-18, -48, 2], "chest": [8, 29, 18], **_arms((-13, 57, 59), (19, -81, 97))}),
    (T_COIL, {"waist": [-34, -58, 15], "chest": [-18, 48, 19], **_arms((-32, 73, 27), (37, -91, 115))}),
    (T_WHIP, {"waist": [-58, -35, 7], "chest": [-28, 3, 11], **_arms((-51, 43, 17), (13, -71, 60))}),
    (T_DRIVE, {"waist": [-71, 3, -18], "chest": [-26, -31, -3], **_arms((-39, 24, 19), (-6, -64, 23))}),
    (T_IMPACT, {"waist": [-42, 24, -18], "chest": [-17, -41, -12], **_arms((-12, 15, 29), (4, -49, 24))}),
    (T_IMPACT + .07, {"waist": [-36, 28, -21], "chest": [-12, -34, -11], **_arms((-12, 29, 38), (13, -63, 32))}),
    (T_HITSTOP, {"waist": [-34, 31, -22], "chest": [-5, -33, -14], **_arms((-2, 20, 47), (17, -64, 49))}),
    (T_HITSTOP + .10, {"waist": [-3, 68, -53], "chest": [34, -2, -18], **_arms((39, -62, 32), (5, 17, 76))}),
    (T_HITSTOP + .23, {"waist": [32, 94, -71], "chest": [36, 14, -12], **_arms((4, -44, 28), (33, 48, 101))}),
    (T_CUT5, {"waist": [45, 128, -80], "chest": [27, -4, 6], **_arms((-24, -16, 38), (26, 3, 76))}),
    (T_CUT5 + .35, {"waist": [27, 144, -46], "chest": [9, -21, 12], **_arms((-35, 28, 33), (3, -31, 32))}),
    (T_CUT6, {"waist": [11, 108, -22], "chest": [14, -31, 6], **_arms((8, -33, 18), (12, 30, 40))}),
    (T_END, {"waist": [8, 0, 0], "chest": [6, 0, 0], **_arms((30, -16, 25), (30, 14, 25))}),
]


def leg_pose(left, right):
    pose = {}
    for side, (thigh, knee, ankle, spread) in (("L", left), ("R", right)):
        pose[f"leg1{side}"] = [thigh, 0, spread]
        pose[f"leg2{side}"] = [knee, 0, 0]
        pose[f"leg3{side}"] = [ankle, 0, 0]
    return pose


LEG_KEYS = [
    (T_LEAP, leg_pose((-19, 22, 24, 6), (14, 20, 29, -4))),
    (T_LEAP + .13, leg_pose((-43, 68, 36, 8), (22, 18, 41, -8))),
    (T_LEAP + .37, leg_pose((-98, 119, 30, 13), (14, 11, 46, -8))),
    (T_SKY_CHASE, leg_pose((-112, 105, 31, 23), (2, 31, 37, -9))),
    (T_SKY_CHASE + .27, leg_pose((-125, 126, 8, 24), (-33, 100, 27, -19))),
    (T_APEX, leg_pose((-115, 121, 18, 22), (17, 57, 42, -14))),
    (T_ROAR, leg_pose((-107, 104, 31, 17), (56, 92, 36, -18))),
    (T_COIL, leg_pose((-113, 66, 20, 15), (64, 109, 42, -15))),
    (T_WHIP, leg_pose((-91, 17, 25, 21), (49, 118, 47, -12))),
    (T_DRIVE, leg_pose((-7, 12, 34, 18), (-64, 137, 35, -12))),
    (T_IMPACT - 2 / KF, leg_pose((21, 16, 34, 20), (-114, 130, 41, -19))),
    (T_IMPACT - 1 / KF, leg_pose((47, 23, 35, 18), (-132, 72, 43, -16))),
    (T_IMPACT, leg_pose((68, 34, 32, 19), (-73, 17, 41, -15))),
    (T_IMPACT + .07, leg_pose((65, 69, 26, 19), (-79, 27, 35, -15))),
    (T_HITSTOP, leg_pose((62, 87, 23, 21), (-72, 9, 44, -15))),
    (T_HITSTOP + .10, leg_pose((40, 106, 36, 24), (-103, 18, 43, -17))),
    (T_HITSTOP + .23, leg_pose((14, 113, 26, 28), (-101, 48, 28, -24))),
    (T_CUT5, leg_pose((-31, 106, 14, 16), (-108, 107, 24, -17))),
    (T_CUT5 + .35, leg_pose((-70, 96, 21, 15), (6, 76, 39, -10))),
    (T_CUT6, leg_pose((-26, 59, 30, 7), (25, 52, 25, -6))),
    (T_END, leg_pose((-12, 39, 30, 5), (-15, 35, 25, -6))),
]


def caster_pose(body_nodes):
    joints = _init_joints(body_nodes)
    rig = raion_mod.body_rig(body_nodes)
    s, hip_x, ankle_h = rig["scale"], rig["hip"], rig["ankle_h"]
    _apply_keys(joints, CASTER_KEYS)
    _apply_keys(joints, LEG_KEYS)

    contact_frame = k(T_LAUNCH)
    weight = kit.pose_track([
        (k(T_CUT2), [0, -1.4, -.7]), (contact_frame - 7, [2.4, -4.9, -1.5]),
        (contact_frame - 4, [2.3, -5.4, -1.25]), (contact_frame - 2, [1.35, -4.6, -1.5]),
        (contact_frame, [.45, -1.8, -.95]), (contact_frame + 3, [1.1, -1, -.4]),
        (contact_frame + 6, [1.4, -1.45, .7]), (contact_frame + 9, [1.55, -2, .3]),
        (contact_frame + 13, [.85, -3.9, -.4]), (LEAP_FRAME - 5, [.63, -4.1, -.5]),
        (LEAP_FRAME - 3, [.4, -5.2, -.7]), (LEAP_FRAME - 2, [.2, -4.8, -.8]),
        (LEAP_FRAME, [0, -.8, 0]),
    ], FRAMES)
    launch_foot = kit.pose_track([
        (k(T_CUT2), [-hip_x - s, 0, -s, 0]),
        (contact_frame - 7, [-1.8 * s, 10.25 * s, -8.5 * s, 104]),
        (contact_frame - 4, [-2.2 * s, 7.9 * s, -8.1 * s, 89]),
        (contact_frame - 3, [-1.85 * s, 4.05 * s, -6.4 * s, 70]),
        (contact_frame - 2, [-1.8 * s, 1.22 * s, -3.4 * s, 36]),
        (contact_frame - 1, [-2.9, .03, .9, 4]),
        (contact_frame, [RECEIVE[0], 1.25, 3, -15]),
        (contact_frame + 1, [-4 * s, 6.1 * s, 8.55 * s, -34]),
        (contact_frame + 2, [-3.9 * s, 10.4 * s, 10.5 * s, -56]),
        (contact_frame + 4, [-3.4 * s, 16.7 * s, 7.6 * s, -73]),
        (contact_frame + 6, [-3.1 * s, 16.6 * s, 8 * s, -69]),
        (contact_frame + 9, [-2.65 * s, 9.4 * s, 8.5 * s, -25]),
        (contact_frame + 12, [-hip_x - s, .8 * s, .6 * s, 8]),
        (contact_frame + 13, [-hip_x - s, 0, -s, 0]),
        (LEAP_FRAME - 2, [-hip_x - s, 0, -s, 0]),
        (LEAP_FRAME, [-hip_x - s, .5 * s, -1.8 * s, 18]),
    ], FRAMES)
    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = caster_root_pos(t)
        joints["root"]["r"][f] = IDENTITY
        x, y, z = weight[f]
        joints["waist"]["t"][f] = [x * s, rig["waist_y"] + y * s, z * s]
        if t <= T_LEAP:
            x, y, z, pitch = launch_foot[f]
            ankle = [x, ankle_h + y, z]
            hip = kit.world_point(joints, ["leg1R", "waist"], f)
            knee = kit.cross(sub3(ankle, hip), [1, 0, .18])
            raion_mod.solve_leg_ik(joints, "L", f, [hip_x + 1.4 * s, ankle_h, 1.2 * s], [.2, .28, .94])
            raion_mod.solve_leg_ik(joints, "R", f, ankle, knee,
                                   foot_frame_root=author.axis(0, pitch))

    root = joints["root"]["t"]
    drive = kit.pose_track([
        (k(T_APEX), [0, 0, 0]), (k(T_ROAR), [0, .4, -.8]),
        (k(T_COIL), [0, 1.1, -4.1]), (k(T_WHIP), [0, 1.6, -5.2]),
        (k(T_DRIVE), [0, 2.8, -3.5]), (k(T_IMPACT), [0, 0, 0]),
        (k(T_IMPACT) + 2, [-.45, -.45, 1]), (k(T_HITSTOP) - 2, [-.9, -.9, 1.9]),
        (k(T_HITSTOP), [-1.1, -2.4, 3.45]),
    ], FRAMES)
    contact = sub3(IMPACT_PT, scale3(SHOT_AXIS, 2.5))
    alignment = sub3(contact, kit.world_point(joints, BOOT_CHAIN, k(T_IMPACT), INSTEP))
    for f in range(k(T_APEX), FRAMES):
        weight = smooth(span(f / KF, T_APEX, T_COIL))
        root[f] = add3(root[f], add3(drive[f], scale3(alignment, weight)))
    return joints


@lru_cache(maxsize=1)
def volley_carry():
    joints = caster_pose(kit.node_list("model/char/pbb/pbb000000.nsbmd"))
    return [add3(kit.world_point(joints, BOOT_CHAIN, f, INSTEP), scale3(SHOT_AXIS, 2.5))
            for f in range(k(T_IMPACT), k(T_HITSTOP) + 1)]


def build_caster_track(body_nodes):
    joints = caster_pose(body_nodes)
    root = joints["root"]["t"]
    shift = [0, 0, 0]
    for f in range(FRAMES):
        t = f / KF
        bp = ball_path(t)
        if T_IMPACT <= t <= T_HITSTOP:
            contact = sub3(bp, scale3(SHOT_AXIS, 2.5))
            shift = sub3(contact, kit.world_point(joints, BOOT_CHAIN, f, INSTEP))
        root[f] = add3(root[f], shift)
        rising = smooth(span(t, T_LAUNCH, T_LAUNCH + .13)) * (1 - smooth(span(t, T_SKY_CHASE + .3, T_APEX)))
        lead = 1 - smooth(span(t, T_SKY_CHASE - .2, T_SKY_CHASE + .2))
        gaze = [bp[0], max(14, bp[1]), bp[2] + 12 * lead]
        focus = smooth(span(t, T_WHIP, T_IMPACT)) * (1 - smooth(span(t, T_CUT5, T_CUT6)))
        joints["head"]["r"][f] = raion_mod.safe_look_at(
            joints, f, gaze, max_pitch_down=42 + 24 * focus, max_yaw=38 - 32 * rising, weight=.78 + .22 * focus)

    _animate_secondary(joints, body_nodes, lambda t: 48.0 if T_LEAP <= t <= T_CUT6 else 10.0)
    return [joints[n["name"]] for n in body_nodes]


def load_passing_leg(joints, body_nodes, plant, backswing):
    rig = raion_mod.body_rig(body_nodes)
    scale, hip = rig["scale"], rig["hip"]
    stance = _init_joints(body_nodes)
    _apply_keys(stance, [
        (0, {"waist": [10, -6, 0], "chest": [7, 4, -2], **_arms((46, -12, 39), (49, 9, 42))}),
        (.26, {"waist": [18, -15, 5], "chest": [12, 12, -5], **_arms((35, -38, 36), (32, 33, 54))}),
        (.45, {"waist": [32, -29, 9], "chest": [17, 19, -8], **_arms((9, -46, 19), (12, 45, 39))}),
    ])
    rear = add3(plant, [-2 * hip - 1.4 * scale, 0, -3.5 * scale])
    for f in range(backswing):
        load = smooth(span(f, 0, backswing - 7))
        swing = smooth(span(f, backswing - 8, backswing))
        stance["waist"]["t"][f] = add3(plant, [
            -hip - scale * (.7 - 1.35 * load),
            rig["waist_y"] - plant[1] - scale * (1.15 + 1.8 * load),
            -scale * (1.7 + .7 * load),
        ])
        raion_mod.solve_leg_ik(stance, "L", f, plant, [.16, .25, 1])
        raion_mod.solve_leg_ik(stance, "R", f, rear, [-.2, .25, 1])
        stance["head"]["r"][f] = raion_mod.safe_look_at(stance, f, sub3(PASS_FROM, joints["root"]["t"][f]))
        for name, joint in joints.items():
            joint["r"][f] = kit.blend_rotation(stance[name]["r"][f], joint["r"][backswing], swing)


def land_passer(joints, body_nodes, contact):
    rig = raion_mod.body_rig(body_nodes)
    scale, hip = rig["scale"], rig["hip"]
    landing = _init_joints(body_nodes)
    touch = contact + 13
    _apply_keys(landing, [
        (T_PASS + .22, {"waist": [14, 39, 8], "chest": [19, -47, -8], **_arms((17, 31, 68), (22, -36, 42))}),
        (touch / KF, {"waist": [17, 18, -6], "chest": [9, -26, 6], **_arms((46, 22, 59), (36, -34, 27))}),
        ((touch + 3) / KF, {"waist": [25, 14, -4], "chest": [12, -20, 5], **_arms((56, 9, 52), (48, -39, 23))}),
        (T_CUT1, {"waist": [8, 11, 0], "chest": [3, -9, 0], **_arms((70, 4, 25), (67, -12, 29))}),
    ])
    end_x, _, end_z = joints["waist"]["t"][k(T_CUT1)]
    center = [end_x, rig["waist_y"], end_z + 11]
    weight = kit.pose_track([
        (contact + 7, [0, 8, -12]), (touch - 3, [-.5, 3.5, -4]),
        (touch, [-.9, -1.5, -1.7]), (touch + 3, [-.6, -3.1, -.4]),
        (k(T_CUT1), [0, -1.3, 0]),
    ], FRAMES)
    for f in range(contact + 7, k(T_CUT1) + 1):
        blend = smooth(span(f, contact + 6, touch))
        x, y, z = weight[f]
        landing["waist"]["t"][f] = add3(center, [x * scale, y * scale, z * scale])
        for side, sign, down in (("R", -1, touch), ("L", 1, touch + 3)):
            lift = 1 - smooth(span(f, down - 6, down))
            foot = [center[0] + sign * (hip + scale), rig["ankle_h"] + 3 * scale * lift,
                    center[2] - sign * scale * (2.3 + 3 * lift)]
            raion_mod.solve_leg_ik(landing, side, f, foot, [sign * .2, .2, 1],
                                   foot_frame_root=author.axis(0, sign * 30 * lift))
        waist = joints["waist"]["t"]
        waist[f] = lerp3(waist[f], landing["waist"]["t"][f], blend)
        for name, pose in landing.items():
            if name not in ("root", "head"):
                rotations = joints[name]["r"]
                rotations[f] = kit.blend_rotation(rotations[f], pose["r"][f], blend)
        joints["head"]["r"][f] = raion_mod.safe_look_at(joints, f, ball_path(f / KF), weight=blend)


def build_passer_track(body_nodes, body_type):
    directory = f"model/char/pcm/pcm1015900{body_type}.pac"
    records = animation.read_ctb(f"{directory}/01.ctb")["records"]
    _, start, end, speed = next(row["args"] for row in records if row["args"][:1] == ["00_at_s1"])
    source = motion.decode((DATA / directory / "02.nsbca").read_bytes())["anims"][0]["joints"]
    joints = _init_joints(body_nodes)
    contact = k(T_PASS)
    # Air Ride's second attacker strikes on sample 21 of the opening clip.
    strike = start // author.FX + 21
    stride = speed / (author.FX * SPEED)
    last = end // author.FX
    backswing = contact - 8
    for node, track in zip(body_nodes, source, strict=True):
        name = node["name"]
        rotations = track["r"]
        if not isinstance(rotations, list):
            continue
        for f in range(backswing, k(T_CUT1) + 1):
            frame = min(last, strike + (f - contact) * stride)
            i = min(int(frame), last - 1)
            u = frame - i
            joints[name]["r"][f] = kit.blend_rotation(rotations[i], rotations[i + 1], u)
            if name == "waist":
                joints[name]["t"][f] = lerp3(track["t"][i], track["t"][i + 1], u)

    boot = kit.world_point(joints, BOOT_CHAIN, contact, INSTEP)
    offset = sub3(PASS_FROM, boot)
    offset[2] -= math.sqrt(2.3 ** 2 - offset[1] ** 2)
    offset[1] = 0
    support = ["leg3L", "leg2L", "leg1L", "waist"]
    plant = kit.world_point(joints, support, contact)
    joints["root"]["t"] = [list(offset) for _ in range(FRAMES)]
    load_passing_leg(joints, body_nodes, plant, backswing)
    for f in range(k(T_CUT1) + 1):
        waist = joints["waist"]["t"][f]
        lock = 1 - smooth(span(f, contact, contact + 2))
        if f > contact:
            waist[0] = lerp(joints["waist"]["t"][contact][0], waist[0], .29)
        drift = sub3(plant, kit.world_point(joints, support, f))
        waist[:] = add3(waist, scale3(drift, lock))
    land_passer(joints, body_nodes, contact)
    return [joints[n["name"]] for n in body_nodes]


def build_signal_track(body_nodes):
    joints = _init_joints(body_nodes)
    rig = raion_mod.body_rig(body_nodes)
    scale = rig["scale"]
    upper = math.hypot(*joints["arm2R"]["t"][0])
    reach = upper + math.hypot(*joints["arm3R"]["t"][0]) + min(1, .32 * upper)
    point = k(T_POINT)
    contact = k(T_PASS)
    poses = [
        (0, [10, -8, 2], [4, -6, 1], (57, 6, 38)),
        (7, [12, -11, 3], [5, -9, 2], (52, 10, 42)),
        (11, [16, -17, 5], [6, -14, 3], (41, 24, 56)),
        (point - 5, [7, -16, 1], [-5, -15, -3], (33, 19, 45)),
        (point - 3, [9, -9, 0], [-5, -14, -4], (33, 16, 45)),
        (point - 1, [16, 9, -3], [2, 4, -5], (51, -19, 46)),
        (point, [19, 14, -3], [6, 13, -4], (62, -32, 47)),
        (point + 2, [20, 14, -3], [6, 14, -3], (67, -36, 44)),
        (contact + 7, [19, 13, -3], [6, 13, -3], (66, -34, 45)),
        (contact + 13, [10, 1, 0], [3, 0, 0], (57, -7, 32)),
        (k(T_CUT1), [7, -2, 0], [1, -2, 0], (63, 1, 24)),
    ]
    _apply_keys(joints, [(f / KF, {"waist": hips, "chest": chest, **_arm("L", *left)})
                         for f, hips, chest, left in poses])
    gesture = kit.pose_track([
        (0, [-1.7, -4.6, 3.5]), (6, [-2.2, -3.9, 3.5]), (9, [-4.7, -1.2, 2.7]),
        (point - 7, [-5.3, 2.6, .9]), (point - 5, [-4.1, 5.1, -.95]),
        (point - 4, [-3.6, 5.65, -1.15]), (point - 3, [-3.25, 6.1, .25]),
        (point - 2, [-2.45, 5.95, 3.35]), (point - 1, [-1.1, 3.6, 6.55]),
        (point, [-.15, .85, 7.8]), (point + 2, [-.15, .24, 7.8]),
        (contact + 7, [-.15, .16, 7.8]), (contact + 11, [-1.4, -2.5, 5.8]),
        (contact + 15, [-2, -5.7, 3.1]), (k(T_CUT1), [-1.9, -5.9, 2.8]),
    ], FRAMES)
    weight = kit.pose_track([
        (0, [.1, -1.25, 0]), (6, [.2, -1.33, 0]), (10, [.85, -2.35, -.55]),
        (13, [1, -1.45, -.8]), (point - 3, [.6, -1.4, -.5]), (point, [-1.1, -2.4, 1.55]),
        (point + 2, [-1.28, -2.6, 1.84]), (contact + 7, [-1.17, -2.42, 1.7]),
        (contact + 13, [-.32, -1.38, .3]), (k(T_CUT1), [-.2, -1.2, .25]),
    ], FRAMES)
    left = [rig["hip"] + scale, rig["ankle_h"], -scale]
    right = [-rig["hip"] - scale, rig["ankle_h"], 1.4 * scale]
    for f in range(FRAMES):
        joints["root"]["t"][f] = [PARTNER_X, 0, PARTNER_Z]
        joints["waist"]["t"][f] = add3([0, rig["waist_y"], 0], scale3(weight[f], scale))
        raion_mod.solve_leg_ik(joints, "L", f, left, [.2, .28, .94], foot_frame_root=IDENTITY)
        raion_mod.solve_leg_ik(joints, "R", f, right, [-.16, .28, .94], foot_frame_root=IDENTITY)
        shoulder = kit.world_point(joints, ["arm1R", "chest", "waist", "root"], f)
        arm_ik(joints, "R", f, add3(shoulder, scale3(gesture[f], reach / 7.8)), [-.72, -1, -.55])
        joints["head"]["r"][f] = raion_mod.safe_look_at(joints, f, [0, 16, CASTER_Z0], weight=.94)

    _animate_secondary(joints, body_nodes, lambda t: 54.0 * pulse(t, T_LION_DASH + 0.35, 0.18, 0.55))
    return [joints[n["name"]] for n in body_nodes]


BOOT_CHAIN = ["leg3R", "leg2R", "leg1R", "waist", "root"]


def player_tracks(body_nodes, reference, body_type):
    t_s0 = build_caster_track(body_nodes)
    caster = dict(zip((n["name"] for n in body_nodes), t_s0))
    for f in range(k(T_LEAP), k(T_IMPACT)):
        t = f / KF
        weight = smooth(span(t, T_LEAP, T_LEAP + .1)) * (1 - smooth(span(t, T_WHIP, T_IMPACT)))
        if t <= T_WHIP:
            delta = sub3(kit.world_point(reference, BOOT_CHAIN, f), kit.world_point(caster, BOOT_CHAIN, f))
        root = caster["root"]["t"]
        root[f] = add3(root[f], scale3(delta, weight))
    return build_passer_track(body_nodes, body_type), t_s0, build_signal_track(body_nodes)


def player_nsbca(tracks, suffix):
    frames, clips = [], []
    for nn, start, end in CUTS:
        visible = nn in ("02", "03", "04") if suffix == "b0" else nn == "00"
        stride = 1
        first = len(frames)
        if visible:
            frames.extend(range(start, end, stride))
            frames.append(end)
        else:
            rest = start if suffix == "b0" else k(T_CUT1)
            frames.extend([rest, rest])
        clips.append((f"{nn}_at_{suffix}", first, len(frames) - 1, SPEED / stride))
    joints = [{key: [joint[key][f] for f in frames] for key in ("t", "r")} for joint in tracks]
    return author.build_ctb(clips), author.build_nsbca("pcm", len(frames), joints)


def _alt_jolt(f, beat, amp, decay=2.2, length=6):
    if f < beat or f > beat + length:
        return [0.0, 0.0, 0.0]
    s = ((-1) ** int(round(f))) * amp * math.exp(-(f - beat) / decay)
    return [s, -0.75 * s, 0.35 * s]


def camera_at(cut_nn, t):
    f = t * KF
    if cut_nn == "00":
        pull = smooth(span(t, T_PASS + .035, T_PASS + .36))
        advance = span(t, T_PASS + .24, T_CUT1)
        signal = smooth(span(t, 0, T_POINT))
        eye = [lerp(-29 - 10 * signal, 6, pull) + 1.6 * advance, 12 - 2 * signal + 5 * pull - 8 * advance,
               PARTNER_Z + lerp(60 - 9 * signal, 153, pull) + 37 * advance]
        height = lerp(12.5, 6.7, pull) - 3.8 * pulse(t, T_PASS + .08, .22, .2)
        target = [lerp(-2 - signal, 7, pull), height, PARTNER_Z + 2 + 73 * advance]
        ed, ld = kit.shake_dual(f, T_PASS * KF, 3.4, 2.2, decay=2.4, length=8)
        ed = add3(ed, _alt_jolt(f, T_PASS * KF, 2.2))
        return add3(eye, ed), add3(target, ld)
    if cut_nn == "01":
        u = span(t, T_CUT1, T_CUT2)
        _, z = run_position(run_elapsed(t), 1)
        dive = smooth(span(u, .12, .9))
        focus = lerp(z, ball_path(t)[2], lerp(.54, .53, u))
        eye = [lerp(-18, -118, smooth(u)), lerp(88, 10, dive), focus + lerp(104, 84, u)]
        return eye, [2, 8, focus - 5 * (1 - dive)]

    if cut_nn == "02":
        cp = caster_root_pos(t)
        if t < T_LEAP:
            u = 0.35 * span(t, T_CUT2, T_LEAP) + 0.65 * smooth(span(t, T_CUT2, T_LEAP))
            eye = lerp3([54, 8, CASTER_Z0 + 28], [44, 10, CASTER_Z0 + 34], u)
            target = [0, 10 + 2 * u, CASTER_Z0 + 1]
            ed, ld = kit.shake_dual(f, T_LAUNCH * KF, 3.4, 2.4, decay=2.3, length=8)
            ed = add3(ed, _alt_jolt(f, T_LAUNCH * KF, 2.2))
            return add3(eye, ed), add3(target, ld)
        pull = smooth(span(t, T_LEAP, T_SKY_CHASE))
        chase = smooth(span(t, T_LION_LEAP, T_SKY_CHASE))
        gap = max(0, cp[1] - _lion_kin(t, 1)["pos"][1])
        depth = lerp(34, 84, pull) + 0.55 * max(0, gap - 10)
        center = cp[1] * 0.72 + 10 + 4 * pull + 3 * pulse(t, T_LEAP + .12, .12, .24)
        eye = [lerp(44, 38, pull), center - 2 - 22 * pull - 6 * chase, cp[2] + depth + 14 * chase]
        target = [0, cp[1] + 10 + 6 * chase, cp[2] + 1 + 4 * chase]
        ed, ld = kit.shake_dual(f, T_LEAP * KF, 3.0, 2.0, decay=2.3, length=7)
        return add3(eye, ed), add3(target, ld)

    if cut_nn == "03":
        cp = caster_root_pos(t)
        u = span(t, T_SKY_CHASE, T_ROAR)
        climb = smooth(span(t, T_SKY_CHASE, T_APEX))
        rise = smooth(span(t, T_APEX, T_ROAR))
        focus = add3(cp, lerp3([0, 6, 2], [-2.5, 14, 10], climb))
        target = lerp3(focus, add3(IMPACT_PT, [0, 12, -5]), rise)
        angle = lerp(52.0, 18.0, 0.35 * u + 0.65 * smooth(u))
        offset = lerp3([0, -48, 128], [0, -18, 92], 0.35 * u + 0.65 * smooth(u))
        eye = add3(target, kit.apply3(offset, kit.yaw(angle)))
        ed, ld = kit.shake_dual(f, T_APEX * KF, 2.8, 2.0, decay=2.2, length=7)
        return add3(eye, ed), add3(target, ld)

    if cut_nn == "04":
        if t < T_HITSTOP:
            rise = smooth(span(t, T_ROAR, T_COIL))
            swing = smooth(span(t, T_COIL, T_IMPACT))
            focus = add3(IMPACT_PT, [0, 11 - 6 * rise, -6])
            contact = sub3(ball_path(t), scale3(SHOT_AXIS, 1.25))
            target = lerp3(focus, contact, swing)
            offset = lerp3([0, -8, 86], [0, 18, 52], swing)
            eye = add3(target, kit.apply3(offset, kit.yaw(kick_camera_yaw(t))))
            ed, ld = kit.shake_dual(f, T_IMPACT * KF, 4.8, 3.4, decay=2.4, length=8)
            ed = add3(ed, _alt_jolt(f, T_IMPACT * KF, 3.4))
            return add3(eye, ed), add3(target, ld)
        elapsed = t - T_HITSTOP
        pull = 1 - (1 + 6.5 * elapsed) * math.exp(-6.5 * elapsed)
        yaw = math.radians(-33 + 46 * pull)
        pitch = lerp(math.atan2(18, 52), math.radians(34), pull)
        distance = lerp(math.hypot(18, 52), 124, smooth(span(elapsed, 0, T_CUT5 - T_HITSTOP)))
        lead = 1.25 + 18 * smooth(span(elapsed, 0, T_CUT5 - T_HITSTOP))
        look = sub3(ball_path(t), scale3(SHOT_AXIS, lead))
        depth = distance * math.cos(pitch)
        eye = add3(look, [-depth * math.cos(yaw), distance * math.sin(pitch), -depth * math.sin(yaw)])
        ed, ld = kit.shake_dual(f, T_HITSTOP * KF, 4.8, 3.6, decay=2.5, length=8)
        ed = add3(ed, _alt_jolt(f, T_HITSTOP * KF, 3.2))
        return add3(eye, ed), add3(look, ld)

    if cut_nn == "05":
        u = span(t, T_CUT5, T_CUT6)
        bp = ball_path(t)
        b0 = ball_path(T_CUT5)
        chase = lerp3(b0, bp, 0.42)
        eye = add3(chase, [lerp(110.0, 52.0, u), lerp(48.0, 18.0, u), lerp(110.0, 42.0, u)])
        look = add3(bp, [0, lerp(-8.0, 4.0, u), lerp(14.0, -8.0, u)])
        ed, ld = kit.shake_dual(f, T_CUT5 * KF + 1, 4.0, 2.8, decay=2.2, length=7)
        ed = add3(ed, _alt_jolt(f, T_CUT5 * KF + 1, 2.6))
        return add3(eye, ed), add3(look, ld)

    u = span(t, T_CUT6, T_END)
    bp = ball_path(t)
    b0 = ball_path(T_CUT6)
    chase = lerp3(b0, bp, 0.40)
    eye = add3(chase, [lerp(-116.0, -34.0, u), lerp(22.0, 6.0, u), lerp(96.0, 16.0, u)])
    look = add3(bp, [0, lerp(-18.0, 3.0, u), lerp(24.0, -6.0, u)])
    e1, l1 = kit.shake_dual(f, T_CUT6 * KF + 1, 3.6, 2.6, decay=2.2, length=7)
    e2, l2 = kit.shake_dual(f, (T_END - .22) * KF, 3.6, 2.4, decay=2.4, length=7)
    return add3(add3(eye, e1), e2), add3(add3(look, l1), l2)


def camera_roll(cut_nn, t):
    if cut_nn == "00":
        return lerp(-4.0, 8.0, smooth(span(t, 0.0, T_CUT1)))
    if cut_nn == "01":
        return lerp(-14.0, -8.0, smooth(span(t, T_CUT1, T_CUT2)))
    if cut_nn == "02":
        return lerp(6.0, -16.0, smooth(span(t, T_CUT2, T_SKY_CHASE)))
    if cut_nn == "03":
        return lerp(16.0, -14.0, smooth(span(t, T_SKY_CHASE, T_ROAR)))
    if cut_nn == "04":
        if t < T_HITSTOP:
            return lerp(-18.0, -22.0, smooth(span(t, T_ROAR, T_IMPACT)))
        return lerp(-22.0, 14.0, ease_out(span(t, T_HITSTOP, T_CUT5), 1.8))
    if cut_nn == "05":
        return lerp(16.0, -12.0, smooth(span(t, T_CUT5, T_CUT6)))
    return lerp(-16.0, 6.0, smooth(span(t, T_CUT6, T_END)))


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

    def show(self, f, pos, rot=IDENTITY, sc=1.0, alpha=None, keep_scale=False):
        a = self.max_alpha if alpha is None else max(0, min(self.max_alpha, round(alpha)))
        if a <= 0 and not keep_scale:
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


def _write_eff_pac(slot_num, model_name, parts_spec, textures, tracks, nframes=VFX_FRAMES, kf=VFX_KF, cuts=VFX_CUTS, speed=VFX_SPEED,
                   double_rate=(), samples=None):
    # Local coordinates keep the full animation rate while fitting DS fx16 tracks.
    for part in parts_spec:
        # Keep both the scale and its reciprocal in fx16 without changing the rendered size.
        factor = {"spark_l": 2, "spark_r": 2, "shock": 2, "cinders": 4}.get(part["name"], 1)
        track = tracks[part["name"]]
        track.s = [scale3(s, factor) for s in track.s]
        part["polygons"] = [[(scale3(pos, 1 / (EFFECT_SCALE * factor)), uv, rgb) for pos, uv, rgb in polygon]
                            for polygon in part["polygons"]]
    nsbmd = effectmodel.build(model_name, parts_spec, textures)
    for tr in tracks.values():
        tr.finalize()
    ordered = [tracks[p["name"]] for p in parts_spec]
    joints = [{"t": [[0.0, 0.0, 0.0]] * nframes, "r": [IDENTITY] * nframes, "s": [[EFFECT_SCALE] * 3] * nframes}]
    joints += [{"t": [scale3(p, 1 / EFFECT_SCALE) for p in tr.t], "r": tr.r, "s": tr.s} for tr in ordered]
    motion = nsbca.parse(author.build_nsbca(model_name, nframes, joints))
    for node in motion["anims"][0]["nodes"]:
        for axis in node.get("t", []):
            if "values" in axis and all(-32768 <= v <= 32767 for v in axis["values"]):
                axis["fx16"] = True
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
    times = [f / kf for f in (samples if samples is not None else range(nframes))]
    for tr in ordered:
        if tr.scroll_u != 0.0 or tr.scroll_v != 0.0:
            mat = {
                "name": tr.name,
                "scaleS": {"last": nframes, "flags": 48, "const": 4096},
                "scaleT": {"last": nframes, "flags": 48, "const": 4096},
                "rotation": {"last": nframes, "flags": 32, "const": 0x10000000},
                "transS": ({"last": nframes, "flags": 0, "data": [round(tr.scroll_u * t * 4096) for t in times]}
                           if tr.scroll_u != 0.0 else {"last": nframes, "flags": 48, "const": 0}),
                "transT": ({"last": nframes, "flags": 0, "data": [round(tr.scroll_v * t * 4096) for t in times]}
                           if tr.scroll_v != 0.0 else {"last": nframes, "flags": 48, "const": 0}),
            }
            ta_mats.append(mat)
    nsbta_bytes = (
        nsbta.encode({"format": "nsbta", "version": 1,
                      "anims": [{"name": model_name, "frames": nframes, "flag": 1, "mode": 3, "materials": ta_mats}]})
        if ta_mats else b""
    )
    slot5 = ("05.nsbta", nsbta_bytes) if nsbta_bytes else ("05.bin", b"")
    clip_list = [(f"{nn}_ef", s, min(nframes - 1, e), speed * (2 if nn in double_rate else 1))
                 for nn, s, e in cuts]
    code = ACT * 100 + slot_num
    pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
    kit.write_pac(pac, [
        ("00.efct", EFCT_HEADER), ("01.nsbmd", nsbmd), ("02.ctb", author.build_ctb(clip_list)),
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


LION_START_TICK = round(T_LION_DASH * KF / SPEED) + round(1 / VFX_SPEED)
# A delayed ACT cue advances one player sample on its first update.
LION_START_F = (LION_START_TICK - 1 / SPEED) * VFX_SPEED
LION_FIRST_F = int(LION_START_F)
LION_END_F = round(T_IMPACT * VFX_KF) + 2 - LION_FIRST_F
LION_CUTS = [
    (nn, max(s, LION_START_F) - LION_FIRST_F, min(LION_END_F - 1, e - LION_FIRST_F)) if nn in ("00", "01", "02", "03", "04") else (nn, 0, 1)
    for nn, s, e in VFX_CUTS
]


def build_lion_pac(slot_num, side, lion_tex):
    specs = _lion_parts_spec()
    tracks = {p["name"]: Track(p["name"], LION_END_F, 28 if p["name"] == "mane_outer" else 31) for p in specs}
    for f in range(LION_END_F):
        t = (f + LION_FIRST_F) / VFX_KF
        lk = _lion_parts_at(t, side)
        if not lk["visible"]:
            continue
        kin = lk["kin"]
        for nm, (pos, rot, sc) in lk["parts"].items():
            a = kin["hind_alpha"] if nm in HIND_PARTS else kin["alpha"]
            if t >= T_WHIP:
                start = T_WHIP if nm in HIND_PARTS else T_WHIP + 1 / VFX_KF
                collapse = smooth(span(t, start, T_IMPACT))
                pos = lerp3(pos, lk["head"], collapse)
                sc = scale3(sc, 1 - collapse)
            if nm == "mane_outer":
                a = min(28.0, a * 0.92)
            tracks[nm].show(f, pos, rot, sc, a)
    return _write_eff_pac(slot_num, f"ri_lion{slot_num}", specs, lion_tex, tracks,
                          nframes=LION_END_F, kf=VFX_KF, cuts=LION_CUTS, speed=VFX_SPEED)


# ---------------------------------------------------------------- Effect 3: Unified Calligraphic Fire + Electric Lightning + Plasma

def _p(name, texture, polygons, poly_id, repeat=(False, False)):
    return {"name": name, "texture": texture, "polygons": polygons, "alpha": 31, "cull": "none",
            "polyId": poly_id, "repeat": repeat}


def ball_wakes():
    # One shared track. Flatten Z for the wind disc and Y for the vertical streak.
    white = (1, 1, 1)
    disc = [(pos, (u, v / 4), rgb) for pos, (u, v), rgb in raion_mod.square(9.2)[0]]
    streak = [((-4, 0, 0), (0, .5), white), ((-5, 0, -100), (0, 1), white),
              ((5, 0, -100), (1, 1), white), ((4, 0, 0), (1, .5), white)]
    return [disc, streak]


def discharge_lion(tracks, f, t, side, tag, eye, bp):
    if t < T_AIR_KICK:
        return
    launch = _lion_parts_at(T_AIR_KICK, side)["parts"]
    trail = lerp3(launch["paw_bl"][0], launch["paw_br"][0], .5)
    if t <= T_WHIP:
        burst = span(t, T_AIR_KICK, T_WHIP)
        width = .33 + .12 * burst
        scale = [width, .66 + .52 * burst, width]
        tracks[f"spark_{tag}"].show(f, trail, kit.billboard(trail, eye, spin=side * 14), scale, 31 - 12 * burst)
    if t < T_WHIP:
        return
    flight = span(t, T_COIL, T_IMPACT)
    drain = smooth(span(t, T_IMPACT + 1 / VFX_KF, T_BURST))
    origin = lerp3(trail, bp, .68 * drain)
    if side < 0:
        origin = add3(origin, scale3(kit.billboard(bp, eye)[:3], 9 * flight * (1 - drain)))
    if t < T_IMPACT:
        tip = _lion_parts_at(t, side)["head"]
    else:
        tip = add3(bp, scale3(unit(sub3(origin, bp)), 3.2))
    frame = kit.aim(sub3(tip, origin), up=sub3(eye, tip))
    width = 1.15 * (1 - .28 * flight) * (1 - .5 * drain)
    length = math.dist(origin, tip)
    tracks[f"streak_{tag}"].show(f, origin, frame, [width, width, length / 100], 31)
    spin = side * (f * 37)
    if T_WHIP + 1 / VFX_KF < t <= T_IMPACT:
        flare = pulse(t, T_IMPACT - 1 / VFX_KF, .13, .08)
        spark = add3(tip, scale3(unit(sub3(eye, tip)), 4 * (1 - flight)))
        tracks[f"spark_{tag}"].show(f, spark, kit.billboard(spark, eye, spin=spin), .08 + .36 * flare, 31)
    cage = author.mul3(author.axis(2, spin), frame)
    radius = .28 + .88 * (1 - flight) + .83 * smooth(span(t, T_IMPACT, T_HITSTOP))
    tracks[f"cage_{tag}"].show(f, tip, cage, radius, 31)
    power = width * (.54 + .1 * math.sin(f * 4 + side))
    tracks[f"fork_{tag}"].show(f, origin, cage, [power, power, length / 32], 31)


def shot_flight(tracks, f, t, eye, bp):
    launch = volley_carry()[-1]
    axis = unit(sub3(GOAL, launch))
    distance = math.dist(bp, launch)
    charge = shot_charge(t)
    formation = .9 * distance
    growth = smooth(span(formation, 0, 72))
    ignition = smooth(span(formation, 0, 46))
    length = min(distance, 157 + 110 * charge) * (.48 + .52 * growth)
    size = .17 + .48 * ease_out(span(formation, 0, 100), 2) + .57 * charge
    frame = kit.aim(axis, up=sub3(eye, bp))
    opening = smooth(span(formation, 0, 92))
    flare = smooth(span(t, T_CUT6 - .06, T_END))
    width = size * (.5 + .5 * opening + .36 * flare) * (.36 + .64 * growth)
    for name in ("shot_trail", "embers", "bolt0", "bolt1"):
        glow = growth if name == "embers" else ignition
        tracks[name].show(f, bp, frame, [width, width, length / 100], 1 + 30 * glow)
    for i in range(2):
        age = ((t - T_BURST) * 1.25 + .5 * i) % 1
        wave = size * (21 + 38 * ease_out(age, 2))
        origin = add3(bp, scale3(axis, size * 10 - length * .52 * age ** 2))
        tracks[f"bow{i}"].show(f, origin, frame, wave, 21 * growth * math.sin(math.pi * age) ** .75, keep_scale=True)

    diameter = lerp(6, 9 + (43 - 7 * flare) * size, ignition)
    tracks["shot_head"].show(f, bp, kit.billboard(bp, eye, up=axis), diameter / 32, 12 + 19 * ignition)


def build_vfx_pac(ref_joints):
    specs = [
        _p("storm", "ri_storm", raion_mod.square(112, (.49, .50, .60)), 27),
        _p("leg_coil0", "ki_flame", ki_art.spin_ribbon(2.0, 3.6, 0.0, 9.2, 6.2, 1.35, 0.0, 18), 1),
        _p("leg_coil1", "ki_flame", ki_art.spin_ribbon(2.2, 3.8, 0.4, 7.6, 4.8, 1.10, math.pi, 16), 2),
        # Ground takeoff fire-inkstroke burst
        _p("takeoff_enso", "ki_ens_sc", ki_art.ground_quad(18.0, 18.0, y=0.4), 3),
        # LONG calligraphic fire trails during stratospheric climb (strictly z in [0..100]!)
        _p("climb_tr0", "ki_ip_red", art.thick_wave_ribbon(100.0, 9.5, amp_x=4.5, amp_y=4.0, waves=2.0, phase=0.0, segs=12), 4, repeat=(False, True)),
        _p("climb_tr1", "ki_rib_sc", art.thick_wave_ribbon(100.0, 7.5, amp_x=6.0, amp_y=5.0, waves=2.4, phase=2.2, segs=12), 5, repeat=(False, True)),
        _p("shock", "ri_plasma", art.pressure_wave(), 28),
        _p("kick_arc", "ki_rib_sc", art.kick_arc_mesh(radius=10, width=6, segs=12, sweep=-96), 6, repeat=(False, True)),
        # Crushing Fire + Electricity PLASMA Impact Detonation!
        _p("imp_rays",  "ki_imp_r",    ki_art.billboard_quad(22.0, 22.0), 7),
        _p("imp_core",  "ri_plasma",   ki_art.billboard_quad(16.0, 16.0), 8),
        # Twin lion electric cages & streaks (gallop + partial-electric climb!)
        _p("cage_l",    "elec_bolt_a", raion_mod.bolt_cage_mesh(6, 11.5, 9.5, 26.0, 4.2, seed=1.1), 12),
        _p("cage_r",    "elec_bolt_b", raion_mod.bolt_cage_mesh(6, 11.5, 9.5, 26.0, 4.2, seed=4.3), 13),
        _p("streak_l",  "elec_bolt_a", art.jagged_stream_3d(100.0, 7.0, amp=10.0, segs=8, seed=2.2), 14),
        _p("streak_r",  "elec_bolt_b", art.jagged_stream_3d(100.0, 7.0, amp=10.0, segs=8, seed=5.4), 15),
        *[_p(f"spark_{tag}", "ri_plasma", raion_mod.square(22), 31 + i)
          for i, tag in enumerate(("l", "r"))],
        *[_p(f"fork_{tag}", tex, raion_mod.zigzag_bolt_3d(
            [0, 0, 0], [0, 0, 32], segs=6, amp=6, width=7, seed=3.7 + i), 33 + i)
          for i, (tag, tex) in enumerate((("l", "ri_arc_a"), ("r", "ri_arc_b")))],
        _p("shot_trail", "ri_brush", art.shot_trail(), 17, repeat=(True, True)),
        *[_p(f"bow{i}", "ri_bow", art.bow_wave(), 19 + i) for i in range(2)],
        *[_p(f"bolt{i}", tex, art.shot_bolt(side, rim_radius=10), 21 + i, repeat=(False, True))
          for i, (tex, side) in enumerate((("ri_edge_a", -1), ("ri_edge_b", 1)))],
        _p("embers", "ri_embers", art.flame_edges(), 24, repeat=(False, True)),
        _p("shot_head", "ri_head", art.shot_head(), 18, repeat=(False, True)),
        _p("cinders", "ki_ember", art.cinders(), 25),
        _p("pass_wake", "ri_wake", ball_wakes(), 26),
        _p("ball_orb",  "ri_plasma",   raion_mod.square(15.0), 23),
    ]
    for part in specs:
        part["quadStrips"] = True
        part["depthUpdate"] = part["name"] == "shot_trail"
    scrolls = {
        "climb_tr0": -10.5, "climb_tr1": -12.0, "kick_arc": -11.0,
        "shot_trail": -3.6, "shot_head": -1.16, "embers": -1.15, "bolt0": -1.63, "bolt1": -1.94,
    }
    flight_cuts = ("05", "06")
    samples, ranges = cut_samples(VFX_CUTS, flight_cuts)
    tracks = {p["name"]: Track(p["name"], len(samples), 31, scroll_v=scrolls.get(p["name"], 0.0)) for p in specs}
    chain_r_knee  = ["leg2R", "leg1R", "waist", "root"]

    for f, sample in enumerate(samples):
        t = sample / VFX_KF
        pf = min(FRAMES - 1, round(t * KF))
        nn = next(name for name, first, last in ranges if first <= f <= last)
        eye, aim = camera_at(nn, t)
        bp = ball_path(t)

        if T_PASS <= t < T_PASS + .26:
            u = span(t, T_PASS, T_PASS + .26)
            tracks["imp_rays"].show(f, PASS_FROM, kit.billboard(PASS_FROM, eye, spin=72 * u),
                                    .25 + .50 * ease_out(u, 2), 31 * (1 - u))
        if T_PASS < t < T_LAUNCH:
            age = t - T_PASS
            wind = smooth(span(age, 0, .21)) * (1 - smooth(span(t, T_LAUNCH - .25, T_LAUNCH)))
            center = add3(bp, scale3(unit(sub3(eye, bp)), 2.35))
            size = .8 + .21 * wind + .06 * math.sin(25 * age)
            tracks["pass_wake"].show(f, center, kit.billboard(center, eye, spin=age * 610),
                                     [size, size, 0], 31 * wind)

        if T_LAUNCH <= t < T_LAUNCH + .33:
            age = t - T_LAUNCH
            flash = add3(RECEIVE, scale3(unit(sub3(RECEIVE, eye)), 2.5))
            burst = clamp01(age / .16)
            tracks["imp_rays"].show(f, flash, kit.billboard(flash, eye, spin=12 + 16 * burst),
                                    .42 + .41 * burst, 31 * (1 - burst))
            tracks["imp_core"].show(f, flash, kit.billboard(flash, eye), .29 + .14 * burst,
                                    31 * (1 - burst) ** 2)
            spread = ease_out(age / .33, 2)
            upward = kit.aim([0, 1, 0], up=sub3(eye, RECEIVE))
            tracks["shock"].show(f, RECEIVE, upward, .12 + .56 * spread, 31 * (1 - age / .26))
            tracks["cinders"].show(f, RECEIVE, upward, [.47 * spread, .34 * spread, .86 * age],
                                   31 * (1 - (age / .33) ** 2))

        if T_LAUNCH <= t < T_LAUNCH + .2:
            direction = sub3(bp, RECEIVE)
            rot = kit.aim(direction if t > T_LAUNCH else [0, 1, 0], up=sub3(eye, bp))
            fade = smooth(span(t, T_LAUNCH + .04, T_LAUNCH + .2))
            length = math.dist(bp, RECEIVE) * (1 - .32 * fade)
            tracks["pass_wake"].show(f, bp, rot, [.91 - .47 * fade, 0, length / 100], 31 * (1 - fade))

        if nn in ("03", "04"):
            opacity = smooth(span(t, T_SKY_CHASE, T_SKY_CHASE + 2 / VFX_KF)) * (1 - smooth(span(t, T_HITSTOP - 1 / VFX_KF, T_BURST)))
            pan = span(t, T_SKY_CHASE, T_CUT5)
            depth = math.dist(eye, aim) + 95
            center = add3(eye, scale3(unit(sub3(aim, eye)), depth))
            frame = kit.billboard(center, eye)
            center = add3(center, scale3(frame[:3], depth * lerp(.105, -.105, pan)))
            size = [depth / 93, depth / 125, 1]
            tracks["storm"].show(f, center, frame, size, 31 * opacity, keep_scale=True)

        # The wake folds forward into a strike from each jaw.
        for side, tag in ((-1, "r"), (1, "l")):
            lk = _lion_kin(t, side)
            if T_PASS - .38 <= t < T_PASS + .27:
                charge = span(t, T_PASS - .38, T_PASS + .27)
                x, z = run_position(run_elapsed(max(t, T_PASS)), side)
                center = [x, 11, z]
                size = lerp(.24, 1.32, ease_out(charge, 2))
                tracks[f"cage_{tag}"].show(f, center, author.axis(2, side * t * 715), size, 31)
                core = add3(center, [0, 3, 16])
                flash = pulse(t, T_PASS + .135, .16, .12)
                orb, diameter = ("imp_core", 32) if side < 0 else ("ball_orb", 15)
                tracks[orb].show(f, core, kit.billboard(core, eye, spin=side * 570 * t),
                                 (4 + 27 * flash) / diameter, 31 * flash)
                source = add3(center, [side * 9, 43, -8])
                tracks[f"streak_{tag}"].show(f, source, kit.aim(sub3(center, source)),
                                              [size, size, .45], 31)
                continue
            if T_ROAR < t <= T_HITSTOP:
                discharge_lion(tracks, f, t, side, tag, eye, bp)
                continue
            if lk["visible"] and lk["alpha"] > 2.0:
                lp = lk["pos"]
                lrot = author.euler([lk["pitch"], lk["yaw"], lk["roll"]])
                boost = 1 + .4 * smooth(span(t, T_SKY_CHASE, T_APEX)) - .56 * smooth(span(t, T_APEX, T_IMPACT))
                a_c = min(lk["alpha"], 27 * (.72 + .28 * math.sin(t * 44 + side)) * boost)
                tracks[f"cage_{tag}"].show(f, lp, author.mul3(author.euler([0, 0, (t * 460 * side) % 360]), lrot),
                                           [1.05 * boost, 1.05 * boost, 1.15 * boost], a_c)
                # Trailing jagged lightning stream behind each lion (especially fierce as they turn into electricity!)
                tail_len = lerp(66, 110, smooth(span(t, T_SKY_CHASE, T_APEX)))
                fwd = kit.apply3([0.0, 0.0, 1.0], lrot)
                st_orig = sub3(lp, scale3(fwd, tail_len))
                st_rot = kit.aim(fwd, up=(0.0, 0.0, 1.0) if abs(fwd[1]) > 0.85 else (0.0, 1.0, 0.0))
                tracks[f"streak_{tag}"].show(f, st_orig, author.mul3(author.euler([0, 0, (t * 320 * side) % 360]), st_rot),
                                             [1.0 * boost, 1.0 * boost, tail_len / 100.0], min(31.0, 28.0 * boost))

        if T_CUT2 <= t < T_CUT5:
            ankle = kit.world_point(ref_joints, BOOT_CHAIN, pf)
            knee = kit.world_point(ref_joints, chain_r_knee, pf)
            up_leg = unit(sub3(knee, ankle))
            ref = [1.0, 0.0, 0.0] if abs(up_leg[0]) < 0.85 else [0.0, 0.0, 1.0]
            lx = unit(kit.cross(up_leg, ref))
            lz = kit.cross(lx, up_leg)
            leg_rot = kit.basis(lx, up_leg, lz)
            fade = 1 - smooth(span(t, T_BURST + .07, T_CUT5))
            boost = 1 - .17 * smooth(span(t, T_APEX, T_IMPACT))
            boost += .10 * pulse(t, T_HITSTOP, .10, .16)
            for i, alpha in enumerate((31, 26)):
                rot = author.mul3(kit.yaw(t * 420.0 + i * 160.0), leg_rot)
                tracks[f"leg_coil{i}"].show(f, ankle, rot, [boost, .76 * boost, boost], alpha * fade)

        # 3. Explosive ground fire burst at T_LEAP
        if T_LEAP - 0.06 <= t <= T_SKY_CHASE:
            u = span(t, T_LEAP - 0.06, T_LEAP + 0.65)
            if u < 1.0:
                a = 31.0 * (1.0 - ease_in(u, 1.5))
                tracks["takeoff_enso"].show(f, [0.0, 0.4, CASTER_Z0], kit.yaw(t * 240.0), lerp(0.5, 2.4, ease_out(u, 2.0)), a)

        if T_LEAP + 0.05 <= t < T_HITSTOP:
            ankle = kit.world_point(ref_joints, BOOT_CHAIN, pf)
            env = smooth(span(t, T_LEAP + 0.05, T_LEAP + 0.28)) * (1 - smooth(span(t, T_IMPACT, T_HITSTOP)))
            tr_len = lerp(35.0, 134.0, smooth(span(t, T_LEAP, T_SKY_CHASE + 0.60)))
            tail_pt = [ankle[0], max(2.0, ankle[1] - tr_len), ankle[2] - 4.0]
            gather = smooth(span(t, T_APEX - .18, T_COIL))
            sweep = smooth(span(t, T_AIR_KICK, T_IMPACT))
            trail = lerp3([0, -32, -16], [5, -12, -17], sweep)
            tail_pt = lerp3(tail_pt, add3(ankle, trail), gather)
            width = 1 - .52 * gather - .21 * sweep
            knee = kit.world_point(ref_joints, chain_r_knee, pf)
            tip = lerp3(ankle, knee, .70 - .48 * gather)
            seg_vec = sub3(tip, tail_pt)
            actual_len = math.sqrt(kit.dot(seg_vec, seg_vec))
            if actual_len > 6.0:
                rot = kit.aim(seg_vec, up=(0.0, 0.0, 1.0))
                for i, (nm, w_sc, spin) in enumerate((("climb_tr0", 1.32, 0.0), ("climb_tr1", 1.0, 150.0))):
                    r_i = author.mul3(author.euler([0.0, 0.0, spin + t * 220.0]), rot)
                    tracks[nm].show(f, tail_pt, r_i, [w_sc * width, w_sc * width, actual_len / 100.0], (31.0 - 3 * i) * env)

        if T_WHIP <= t < T_HITSTOP:
            u = span(t, T_WHIP, T_HITSTOP)
            hip = kit.world_point(ref_joints, ["leg1R", "waist", "root"], pf)
            ankle = kit.world_point(ref_joints, BOOT_CHAIN, pf)
            dy, dz = ankle[1] - hip[1], ankle[2] - hip[2]
            angle = -90 - math.degrees(math.atan2(dy, dz))
            tracks["kick_arc"].show(f, hip, author.axis(0, angle), math.hypot(dy, dz) / 10,
                                     31 * math.sin(u * math.pi) ** .55)
        if T_IMPACT <= t <= T_HITSTOP:
            flash = add3(bp, scale3(unit(sub3(bp, eye)), 4))
            u = span(t, T_IMPACT, T_HITSTOP)
            tracks["shock"].show(f, flash, kit.billboard(flash, eye), .21 + .74 * ease_out(u, 2), 31 * (1 - u))
            bloom = span(t, T_IMPACT, T_IMPACT + 1 / VFX_KF)
            tracks["imp_rays"].show(f, flash, kit.billboard(flash, eye, spin=22 * u), (.92 - .46 * u) * bloom, 31)
            tracks["ball_orb"].show(f, flash, kit.billboard(flash, eye), .85 * bloom, 29)
        if t >= T_HITSTOP:
            shot_flight(tracks, f, t, eye, bp)

    return _write_eff_pac(3, "ri_vfx", specs, art.make_vfx_textures(), tracks,
                          nframes=len(samples), cuts=ranges, double_rate=flight_cuts, samples=samples)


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
        # Load only the acting player's clips on teams with different body types.
        for role, (suffix, tracks) in enumerate(zip(("s0", "b0", "b1"), player_tracks(nodes, ref_joints, body_type))):
            code = (ACT + role) * 100 + body_type
            pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{code:08d}.pac"
            player_clips, motion = player_nsbca(tracks, suffix)
            kit.write_pac(pcm_dir, [
                ("00.bin", b""), ("01.ctb", player_clips), ("02.nsbca", motion),
                ("03.bin", b""), ("04.bin", b""), ("05.bin", b""),
            ])
            pcm_entries.append({"code": code, "file": pcm_dir.name})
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
    ("00", T_PASS - .36,     "elec_surge"),
    ("00", T_POINT,          "cmd_snap"),
    ("00", T_PASS,           "kick_smash"),
    ("00", T_LION_DASH + .18, "lion_roar"),
    ("01", T_CUT1,           "elec_surge"),
    # Cut 02: かえんいっぴつ leg spiral + skyward leap!
    ("02", T_CUT2 + 0.04,    "fire_ignite"),
    ("02", T_LAUNCH,         "cmd_snap"),
    ("02", T_LAUNCH + 2 / KF, "leap_whoosh"),
    ("02", T_LEAP,           "leap_whoosh"),
    ("02", T_LEAP + 0.04,    "fire_ignite"),
    ("02", T_LION_LEAP,      "elec_surge"),
    # Cut 03: Sky ascent + lion roar
    ("03", T_SKY_CHASE,      "leap_whoosh"),
    ("03", T_SKY_CHASE + .20, "thunder_crack"),
    ("03", T_APEX,           "fire_ignite"),
    ("03", T_APEX + .06,     "lion_roar"),
    # Cut 04: Scissor volley climax
    ("04", T_ROAR + .04,     "elec_surge"),
    ("04", T_WHIP,           "leap_whoosh"),
    ("04", T_IMPACT,         "kick_smash"),
    ("04", T_HITSTOP,        "shot_roar"),
    ("04", T_BURST,          "elec_shock"),
    ("05", T_CUT5 + .10,     "thunder_crack"),
    ("05", T_CUT5 + .35,     "elec_surge"),
    ("05", T_CUT5 + .52,     "thunder_crack"),
    ("06", T_CUT6,           "shot_roar"),
    ("06", T_CUT6 + .28,     "thunder_crack"),
    ("06", T_END - .18,      "kick_smash"),
]


def paw_cues():
    front = min(land for code, (land, _) in raion_mod.FOOTFALLS.items() if code.startswith("f"))
    for stride in range(STRIDES):
        touchdown = (stride + front - STRIDE_OFFSET) / STRIDE_HZ
        cue = next(f / VFX_KF for f in range(VFX_FRAMES) if run_elapsed(f / VFX_KF) >= touchdown)
        if cue == T_LAUNCH:
            continue
        cut = next(nn for nn, start, end in CUT_TIMES if start <= cue < end)
        yield cut, cue, "paw_thud"


CUES.extend(paw_cues())
CUES.sort(key=lambda cue: cue[1])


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
    load_player_motion L2, 0, 0, {ACT + 1}
    set_player_pos L2, 0, 0.0, 0.0, 0.0
    create_player L3, 0, 2
    load_player_motion L3, 0, 0, {ACT + 2}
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
    set &L4, sub(op_4005("{last}_cm"), 8)
    fade_in 1 &"""]

    for i, (nn, s_frame, _) in enumerate(CUTS):
        body = []
        if nn == "00":
            body.extend([
                f'            play_player_clip L1, 0, "{nn}_at_s0" &',
                f'            play_player_clip L3, 0, "{nn}_at_b1" &',
            ])
        elif nn in ("02", "03", "04"):
            body.append(f'            play_player_clip L2, 0, "{nn}_at_b0" &')
        body.append(f'            play_ball_clip 0, "{nn}_bl" &')
        # Playing both invisible lions during the wind-up causes uneven frame pacing.
        if nn in ("01", "02", "03", "04"):
            body.extend(f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in (1, 2))
        body.append(f'            play_effect_clip 3, "{nn}_ef", 2 &')
        if nn == "01":
            body.extend(f"            set_player_pos L{n}, 0, 0.0, -700.0, 0.0 &" for n in (1, 3))
            body.extend(f"            op_3083 L{n}, 0, 0 &" for n in (1, 3))
        elif nn == "02":
            body.append("            set_player_pos L2, 0, 0.0, 0.0, 0.0 &")
        elif nn == "05":
            body.append("            set_player_pos L2, 0, 0.0, -700.0, 0.0 &")
            body.append("            op_3083 L2, 0, 0 &")
            body.append("            op_3081 0, 1 &")
        body.append(f'            op_3048 "{nn}_cm" &')

        extra = ""
        if nn == "00":
            extra = (
                f"        at_frame {round(T_LION_DASH * KF / SPEED)} {{\n"
                "            move_sprite 0, 128, 162, 16 &\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
                f"        at_frame {LION_START_TICK} {{\n"
                '            play_effect_clip 1, "00_ef", 2 &\n'
                '            play_effect_clip 2, "00_ef", 2 &\n'
                "        }\n"
            )
        elif nn == "02":
            t_leap_tick = round((T_LEAP * KF - s_frame) / SPEED)
            extra = (
                "        at_frame 0 {\n            set_effect_mode 0, 0 &\n        }\n"
                f"        at_frame {t_leap_tick} {{\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
            )
        elif nn == "03":
            extra = (
                "        at_frame 0 {\n"
                "            op_3071 0.0, 2000.0, 0.0, 0.0 &\n"
                "            op_3083 L2, 0, 0 &\n"
                "            op_3081 0, 0 &\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
            )
        elif nn == "04":
            release_tick = round((T_HITSTOP * KF - s_frame) / SPEED)
            extra = (
                "        at_frame 0 {\n"
                "            set_effect_mode 0, 0 &\n"
                "        }\n"
                f"        at_frame {release_tick} {{\n"
                "            op_3071 0.0, 0.0, 0.0, 0.0 &\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "            op_3077 3 &\n"
                "        }\n"
            )
        elif nn == "05":
            extra = (
                "        at_frame 0 {\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
            )
        elif nn == "06":
            extra = (
                "        at_frame 0 {\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
                "        at_frame 12 {\n            move_sprite 0, -104, 162, 16\n        }\n"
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
    trims = {"ら": (4,), "い": (3, 4), "う": (2,), "イ": (2,), "ェ": (1,), "ル": (5,), "ノ": (1,)}
    p_glyphs = [kit.narrow_glyph(kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols),
                                trims.get(char, ())) for char, src, _, cols in LETTERS]
    assert kit.lay_out(p_glyphs, PLATE_GAPS, 9)[1] <= 78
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
    commands = game.load_commands()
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
        "partner1Param": 14,
        "partner1Value": KAEN_IPPITSU_SLOT,
        "partner2Param": 0,  # The lion pair is checked together by CLogicThink.
        "partner2Value": 0,
        "flags": 0,
        "growthType": 2,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    return game.save_commands(commands)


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
