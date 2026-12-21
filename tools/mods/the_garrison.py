#!/usr/bin/env python3
"""Generate The Garrison, a three-player Earth Block and Shoot Block (TP 62).
Run with --dry-run for animation packs only, or run without arguments and then make mod."""

import argparse
import math
import struct
import zlib

import hissatsu_kit as kit
import the_garrison_art as art
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    ease_in,
    ease_out,
    lerp,
    lerp3,
    pulse,
    shake,
    smooth,
    span,
)

from actscript.store import Store  # noqa: E402
from effects import nsbma  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author, effectmodel  # noqa: E402

SLOT = 473
ACT = 109930
BLOCK_ACT = ACT + 9
NAME = "ザ・ギャリソン"
DESCRIPTION = "[山/やま]\u3000ＴＰ６２\u3000３[人/にん]\u3000ＳＢ\nディフェンス[技/わざ]"
KABEYAMA = 3
REPLACED = 392  # ザ・マウンテン (Lv 35 slot on Kabeyama; keeps ザ・ウォール and ダークレガシー)
SOUND_BANK = "3D_9930"

KF = 30
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


# ---------------------------------------------------------------- master timeline

# Shared opening: 3 angled portraits (Left -> Right -> Center) -> Wide Stomp -> Castle Rise
T_PORTRAIT_L_END = 0.70
T_PORTRAIT_R_END = 1.18
T_PORTRAIT_C_END = 1.72
T_STOMP_PEAK = 2.10
T_STOMP_HIT = 2.30
T_CUT_RISE_START = 2.94
T_RISE_START = 3.00
T_RISE_PEAK = 4.10
T_RISE_SETTLE = 4.32

# Normal Block: Cut 05 ground-level eruption right in front of enemy (falls AS castle rises!) + Cut 06 2.50s hero hold
T_CUT5_START = 4.82
T_C5_RISE_START = 4.87
T_C5_RISE_PEAK = 5.87
T_C5_RISE_SETTLE = 6.09
T_BLOCK_KNOCK = 5.23
T_BLOCK_LAND = 5.95
T_CUT6_START = 6.54
T_BLOCK_END = 9.04

# Shoot Block branch local seconds (starts after BLOCK_FRAMES)
T_SB_HIT = 0.72
T_SB_CUT6 = 1.35
T_SB_END = 2.75

SHARED_CUTS = [
    ("00", 0, k(T_PORTRAIT_L_END) - 1),                   # Left partner angled portrait
    ("01", k(T_PORTRAIT_L_END), k(T_PORTRAIT_R_END) - 1), # Right partner angled portrait
    ("02", k(T_PORTRAIT_R_END), k(T_PORTRAIT_C_END) - 1), # Center user angled portrait
    ("03", k(T_PORTRAIT_C_END), k(T_CUT_RISE_START) - 1), # Wide stomp + horizontal arm cross
    ("04", k(T_CUT_RISE_START), k(T_CUT5_START) - 1),     # Castle rise, camera tracks 3 players straight up (disjoint end -> zero blink!)
]
BLOCK_CUTS = [
    ("05", k(T_CUT5_START), k(T_CUT6_START) - 1),         # Enemy falls AS castle erupts!
    ("06", k(T_CUT6_START), k(T_BLOCK_END)),              # 2.50 s breathing monumental hero hold!
]
BLOCK_FRAMES = BLOCK_CUTS[-1][2] + 1

SB_BASE = BLOCK_FRAMES + (BLOCK_FRAMES % 2)  # even-aligned for step=2 VFX with zero frame rounding lag!
SB_CUTS = [
    ("05_1", SB_BASE, SB_BASE + k(T_SB_CUT6) - 1),
    ("06_1", SB_BASE + k(T_SB_CUT6), SB_BASE + k(T_SB_END)),
]
ALL_CUTS = SHARED_CUTS + BLOCK_CUTS + SB_CUTS
TOTAL_FRAMES = SB_CUTS[-1][2] + 1

CASTLE_Z_USER = -10.0
RISE_OVERSHOOT = 2.2
BALL_RADIUS = 2.0
SHOT_HEIGHT = 62.0


# ---------------------------------------------------------------- castle height & rumble

def castle_y_at_time(t):
    """Vertical position of the castle base (0 = fully risen, -126 = underground).
    Cut 04 tracks the players rising; Cut 05 shows the simultaneous ground-level eruption right in front of the enemy."""
    if t < T_CUT5_START:
        if t <= T_RISE_PEAK:
            rise = ease_out(span(t, T_RISE_START, T_RISE_PEAK), 1.9)
            return lerp(-126.0, RISE_OVERSHOOT, rise)
        return RISE_OVERSHOOT * (1.0 - smooth(span(t, T_RISE_PEAK, T_RISE_SETTLE)))
    if t < T_CUT6_START:
        if t <= T_C5_RISE_PEAK:
            rise = ease_out(span(t, T_C5_RISE_START, T_C5_RISE_PEAK), 1.85)
            return lerp(-118.0, RISE_OVERSHOOT, rise)
        return RISE_OVERSHOOT * (1.0 - smooth(span(t, T_C5_RISE_PEAK, T_C5_RISE_SETTLE)))
    return 0.0


def castle_transform(f):
    """Return (pos, visible) of the castle at unified frame f."""
    if f < SB_BASE:
        t = f / KF
        y = castle_y_at_time(t)
        if t < T_RISE_START - 0.02:
            return [0.0, -132.0, 0.0], False
        vib = 0.0
        if T_RISE_START <= t <= T_RISE_SETTLE + 0.15:
            vib = 0.9 * (1.0 - smooth(span(t, T_RISE_PEAK, T_RISE_SETTLE + 0.15)))
        elif T_C5_RISE_START <= t <= T_C5_RISE_SETTLE + 0.15:
            vib = 1.0 * (1.0 - smooth(span(t, T_C5_RISE_PEAK, T_C5_RISE_SETTLE + 0.15)))
        jx = vib * math.sin(f * 13.7)
        jz = vib * 0.6 * math.cos(f * 11.3)
        return [jx, y, jz], True
    else:
        t_sb = (f - SB_BASE) / KF
        if t_sb >= T_SB_HIT:
            imp = 1.0 + 1.4 * math.exp(-(t_sb - T_SB_HIT) * 5.0)
            jx = 0.38 * imp * math.sin(f * 19.3)
            jy = 0.22 * imp * math.cos(f * 16.1)
            jz = -0.55 * math.exp(-(t_sb - T_SB_HIT) * 6.0) + 0.24 * math.sin(f * 23.0)
            return [jx, jy, jz], True
        return [0.0, 0.0, 0.0], True


def defender_position(f, x, deck_height):
    (dx, dy, dz), visible = castle_transform(f)
    if not visible or dy + deck_height <= 0.0:
        return [x, 0.0, CASTLE_Z_USER]
    return [x + dx, dy + deck_height, CASTLE_Z_USER + dz]


def shot_contact(f):
    (x, y, z), _ = castle_transform(f)
    return [x, y + SHOT_HEIGHT, z + art.CASTLE_Z_FRONT]


# ---------------------------------------------------------------- camera choreography

def camera_at(f):
    if f < k(T_PORTRAIT_L_END):
        # Cut 00: Left partner angled headshot/bust portrait
        u = ease_out(span(f / KF, 0.0, T_PORTRAIT_L_END), 1.6)
        lx = -art.TOWER_X
        eye = lerp3([lx + 13.0, 17.8, CASTLE_Z_USER + 24.5], [lx + 10.2, 18.8, CASTLE_Z_USER + 19.5], u)
        look = [lx, 19.0, CASTLE_Z_USER]
        return eye, look

    if f < k(T_PORTRAIT_R_END):
        # Cut 01: Right partner mirrored angled headshot/bust portrait
        u = ease_out(span(f / KF, T_PORTRAIT_L_END, T_PORTRAIT_R_END), 1.6)
        rx = art.TOWER_X
        eye = lerp3([rx - 13.0, 17.8, CASTLE_Z_USER + 24.5], [rx - 10.2, 18.8, CASTLE_Z_USER + 19.5], u)
        look = [rx, 19.0, CASTLE_Z_USER]
        return eye, look

    if f < k(T_PORTRAIT_C_END):
        # Cut 02: Center / main user rock-solid heroic low-angle push-in (no lateral pan!)
        u = ease_out(span(f / KF, T_PORTRAIT_R_END, T_PORTRAIT_C_END), 1.6)
        eye = lerp3([0.0, 15.8, CASTLE_Z_USER + 30.5], [0.0, 17.6, CASTLE_Z_USER + 23.0], u)
        look = [0.0, 19.8, CASTLE_Z_USER]
        return eye, look

    if f < k(T_CUT_RISE_START):
        # Cut 03: Symmetrical low-angle wide shot framing all 3 defenders as the outer 2 stomp hard & cross arms
        t = f / KF
        u = smooth(span(t, T_PORTRAIT_C_END, T_CUT_RISE_START))
        eye = lerp3([0.0, 13.5, 118.0], [0.0, 11.5, 132.0], u)
        look = lerp3([0.0, 14.5, CASTLE_Z_USER], [0.0, 14.0, CASTLE_Z_USER], u)
        eye = add3(eye, shake(f, k(T_STOMP_HIT), 3.6, decay=3.2, length=12))
        look = add3(look, shake(f, k(T_STOMP_HIT), 1.8, decay=3.0, length=10))
        return eye, look

    if f < k(T_CUT5_START):
        # Cut 04: CAMERA FOLLOWS THE 3 PLAYERS STRAIGHT UP as the castle rockets skyward beneath them!
        t = f / KF
        y_top = max(0.0, castle_y_at_time(t) + art.ARCH_Y_CREST)
        u_pan = smooth(span(t, T_CUT_RISE_START, T_CUT5_START))
        u_climb = smooth(span(t, T_RISE_START, T_RISE_SETTLE))
        eye = [
            lerp(-14.0, 14.0, u_pan),
            y_top + lerp(12.0, -4.0, u_climb),
            lerp(122.0, 166.0, u_climb),
        ]
        look = [
            0.0,
            y_top + lerp(14.0, 10.0, u_climb),
            CASTLE_Z_USER,
        ]
        if T_RISE_START <= t <= T_RISE_PEAK + 0.16:
            amp = 2.4 * (1.0 - 0.35 * span(t, T_RISE_START, T_RISE_PEAK))
            eye = add3(eye, [amp * math.sin(f * 11.3), amp * 0.85 * math.cos(f * 9.1), 0.0])
            look = add3(look, [amp * 0.45 * math.cos(f * 8.3), amp * 0.45 * math.sin(f * 10.7), 0.0])
        eye = add3(eye, shake(f, k(T_RISE_PEAK), 4.0, decay=3.4, length=12))
        return eye, look

    if f < k(T_CUT6_START):
        # Cut 05 (Normal Block): Ground-level shot — enemy dribbles in and falls backward AS the castle erupts up!
        t = f / KF
        u = smooth(span(t, T_CUT5_START, T_CUT6_START - 0.05))
        eye = lerp3([36.0, 12.0, 122.0], [50.0, 18.0, 152.0], u)
        look = lerp3([0.0, 14.0, 56.0], [-4.0, 26.0, 48.0], u)
        if T_C5_RISE_START <= t <= T_C5_RISE_PEAK + 0.12:
            amp = 2.6 * (1.0 - 0.35 * span(t, T_C5_RISE_START, T_C5_RISE_PEAK))
            eye = add3(eye, [amp * math.sin(f * 12.1), amp * 0.8 * math.cos(f * 9.7), 0.0])
        eye = add3(eye, shake(f, k(T_BLOCK_KNOCK), 4.2, decay=3.4, length=12))
        eye = add3(eye, shake(f, k(T_BLOCK_LAND), 2.2, decay=2.4, length=8))
        return eye, look

    if f < SB_BASE:
        # Cut 06 (Normal Block Finale): Breathing monumental hero hold (2.50 s)!
        t = f / KF
        u_ease = ease_out(span(t, T_CUT6_START, T_CUT6_START + 1.00), 2.4)
        u_drift = span(t, T_CUT6_START + 1.00, T_BLOCK_END)
        eye = lerp3([-34.0, 15.0, 224.0], [-14.0, 22.0, 250.0], u_ease)
        eye = add3(eye, [4.0 * u_drift, 1.5 * u_drift, 4.0 * u_drift])
        look = lerp3([0.0, 56.0, 12.0], [0.0, 62.0, -2.0], u_ease)
        return eye, look

    if f < SB_BASE + k(T_SB_CUT6):
        # Cut 05_1 (Shoot Block): Whip-track behind incoming shot as it rockets into the center of the castle wall!
        t_sb = (f - SB_BASE) / KF
        if t_sb < T_SB_HIT:
            u = ease_in(span(t_sb, 0.0, T_SB_HIT), 1.35)
            eye = lerp3([-26.0, 44.0, 350.0], [-36.0, 38.0, 128.0], u)
            look = lerp3([0.0, 52.0, 225.0], shot_contact(f), u)
        else:
            u = ease_out(span(t_sb, T_SB_HIT, T_SB_CUT6), 2.0)
            eye = lerp3([-36.0, 38.0, 128.0], [-22.0, 42.0, 156.0], u)
            look = shot_contact(f)
            eye = add3(eye, shake(f, SB_BASE + k(T_SB_HIT), 5.2, decay=4.2, length=16))
            look = add3(look, shake(f, SB_BASE + k(T_SB_HIT), 2.2, decay=3.6, length=12))
        return eye, look

    # Cut 06_1 (Shoot Block Finale): Square-on monumental front hero shot — ball spinning furiously through fade-out!
    t_sb = (f - SB_BASE) / KF
    u = smooth(span(t_sb, T_SB_CUT6, T_SB_END))
    eye = lerp3([0.0, 44.0, 264.0], [0.0, 48.0, 236.0], u)
    look = [0.0, 70.0, 0.0]
    rumble = 0.85
    eye = add3(eye, [rumble * math.sin(f * 17.3), rumble * 0.7 * math.cos(f * 14.1), 0.0])
    return eye, look


def roll_degrees(f):
    if f < k(T_PORTRAIT_L_END):
        return -5.5
    if f < k(T_PORTRAIT_R_END):
        return 5.5
    if f < k(T_PORTRAIT_C_END):
        return 0.0
    if f < k(T_CUT5_START):
        return 0.0
    if f < k(T_CUT6_START):
        return 2.6 * pulse(f / KF, T_BLOCK_KNOCK, 0.12, 0.55)
    if f < SB_BASE:
        return 0.0
    t_sb = (f - SB_BASE) / KF
    if t_sb < T_SB_CUT6:
        return 3.2 * pulse(t_sb, T_SB_HIT, 0.10, 0.45)
    return 0.0


# ---------------------------------------------------------------- ball trajectory

def ball_track():
    pos, rot, scl = [], [], []
    spin_x = spin_z = 0.0
    for f in range(TOTAL_FRAMES):
        if f < k(T_CUT5_START):
            pos.append([0.0, -150.0, 0.0])
            rot.append(IDENTITY)
            scl.append([1.0, 1.0, 1.0])
        elif f < SB_BASE:
            t = f / KF
            if t < T_BLOCK_KNOCK:
                u = span(t, T_CUT5_START, T_BLOCK_KNOCK)
                z = lerp(74.0, 38.0, u)
                bounce = abs(math.sin(u * math.pi * 2.5)) * 2.4
                pos.append([1.2 * math.sin(u * 8.0), BALL_RADIUS + bounce, z])
                spin_x -= 420.0 / KF
                rot.append(author.euler([spin_x % 360.0, 0.0, 0.0]))
                scl.append([1.0, 1.0, 1.0])
            else:
                u = span(t, T_BLOCK_KNOCK, T_BLOCK_LAND + 0.55)
                z = lerp(38.0, 62.0, ease_out(u, 2.2))
                x = lerp(1.0, -6.5, ease_out(u, 1.8))
                if u < 0.48:
                    by = BALL_RADIUS + 9.5 * math.sin((u / 0.48) * math.pi)
                elif u < 0.78:
                    by = BALL_RADIUS + 3.6 * math.sin(((u - 0.48) / 0.30) * math.pi)
                else:
                    by = BALL_RADIUS
                pos.append([x, by, z])
                spin_x += 340.0 * (1.0 - u) / KF
                rot.append(author.euler([spin_x % 360.0, 0.0, 0.0]))
                scl.append([1.0, 1.0, 1.0])
        else:
            t_sb = (f - SB_BASE) / KF
            if t_sb < T_SB_HIT:
                u = ease_in(span(t_sb, 0.0, T_SB_HIT), 1.45)
                z = lerp(285.0, art.CASTLE_Z_FRONT + BALL_RADIUS, u)
                y = lerp(46.0, SHOT_HEIGHT, u) + 5.0 * math.sin(u * math.pi) - BALL_RADIUS
                pos.append([0.0, y, z])
                spin_x -= 1650.0 / KF
                spin_z += 900.0 / KF
                rot.append(author.euler([spin_x % 360.0, 0.0, spin_z % 360.0]))
                scl.append([0.92, 0.92, 1.38])
            else:
                dt = t_sb - T_SB_HIT
                spin_x -= 2100.0 / KF
                spin_z += 1450.0 / KF
                rotation = author.euler([spin_x % 360.0, 0.0, spin_z % 360.0])
                squash = 0.22 + 0.05 * math.sin(dt * 42.0)
                scale = [1.0 + squash * 0.75, 1.0 + squash * 0.75, 1.0 - squash]
                depth = BALL_RADIUS * math.hypot(*(s * z for s, z in zip(scale, rotation[2::3])))
                pos.append(add3(shot_contact(f), [0.0, -BALL_RADIUS, depth]))
                rot.append(rotation)
                scl.append(scale)
    return pos, rot, scl


# ---------------------------------------------------------------- player animations (all 3 body types!)

def arm(side, down, forward, elbow=20, roll=0):
    """Shoulder lowered `down` deg from T-pose, swung `forward`, elbow bent forward."""
    s = 1 if side == "R" else -1
    return {
        f"arm1{side}": [roll, s * forward, s * down],
        f"arm2{side}": [0, s * elbow, 0],
    }


def arms(left, right):
    return {**arm("L", *left), **arm("R", *right)}


def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    leg = -t["leg2L"][1] - t["leg3L"][1]
    return {"leg": leg, "scale": leg / 8.82, "hip": abs(t["leg1L"][0])}


def make_empty_joints(body_nodes, frames):
    return {
        node["name"]: {
            "t": [list(node["t"]) for _ in range(frames)],
            "r": [node["r"]] * frames,
        }
        for node in body_nodes
    }


def apply_eulers(joints, body_nodes, euler_map):
    for name, values in euler_map.items():
        node_r = next(n["r"] for n in body_nodes if n["name"] == name)
        joints[name]["r"] = [author.mul3(author.euler(v), node_r) for v in values]


def add_wind_hair(joints, body_nodes, frames, intensity_fn):
    for jname, base_x, amp in (("hailL", -10, 14), ("hairR", -10, 14), ("hair_buck", -14, 18), ("mant1", -12, 18), ("mant2", -10, 16)):
        if jname not in joints:
            continue
        node_r = next(n["r"] for n in body_nodes if n["name"] == jname)
        for f in range(frames):
            w = intensity_fn(f)
            if w <= 0.01:
                continue
            ang = base_x * w + amp * w * math.sin(f * 0.55 + (1.2 if "R" in jname else 0.0))
            joints[jname]["r"][f] = author.mul3(author.euler([ang, 0.0, 0.0]), node_r)


def main_defender_track(body_nodes):
    """Main User (center): rides composed atop the central stone arch (y = 0 -> 122), then
    dramatically puffs their chest out right as the foe is about to fall over / ball is about to hit the castle!"""
    frames = TOTAL_FRAMES
    rig = body_rig(body_nodes)
    joints = make_empty_joints(body_nodes, frames)

    PROUD_READY = {
        "waist": [2, 0, 0], "chest": [-2, 0, 0], "head": [-2, 0, 0],
        **arms((60, 4, 20), (60, 4, 20)),
    }
    PROUD_POISED = {
        "waist": [-2, 0, 0], "chest": [-5, 0, 0], "head": [-4, 0, 0],
        **arms((52, -6, 18), (52, -6, 18)),
    }
    # Brief crisp anticipation inhale tuck right before throwing shoulders back & puffing chest out!
    PROUD_INHALE = {
        "waist": [6, 0, 0], "chest": [8, 0, 0], "head": [4, 0, 0],
        **arms((56, 14, 34), (56, 14, 34)),
    }
    # Exaggerated heroic chest-puff right as foe is about to fall / shot is about to slam castle!
    PROUD_CHEST_PUFF = {
        "waist": [-12, 0, 0], "chest": [-28, 0, 0], "head": [-14, 0, 0],
        **arms((28, -36, 10), (28, -36, 10)),
    }
    PROUD_PUFF_HOLD = {
        "waist": [-10, 0, 0], "chest": [-22, 0, 0], "head": [-10, 0, 0],
        **arms((32, -28, 12), (32, -28, 12)),
    }
    PROUD_PUFF_LOOK_DOWN = {
        "waist": [-10, 0, 0], "chest": [-24, 0, 0], "head": [8, 0, 0],
        **arms((30, -32, 10), (30, -32, 10)),
    }

    keys = [
        (0, PROUD_READY),
        (k(T_PORTRAIT_R_END), PROUD_READY),
        (k(T_PORTRAIT_C_END), PROUD_POISED),
        (k(T_STOMP_HIT), PROUD_POISED),
        (k(T_CUT_RISE_START), PROUD_POISED),
        (k(T_RISE_SETTLE), PROUD_POISED),
        # Normal Block: poised as castle starts rising in Cut 05 -> inhale -> PUFF CHEST OUT right as foe is about to fall!
        (k(T_CUT5_START), PROUD_POISED),
        (k(T_BLOCK_KNOCK - 0.24), PROUD_INHALE),
        (k(T_BLOCK_KNOCK - 0.04), PROUD_CHEST_PUFF),
        (k(T_BLOCK_KNOCK + 0.36), PROUD_PUFF_LOOK_DOWN),
        (k(T_CUT6_START), PROUD_CHEST_PUFF),
        (k(T_CUT6_START + 0.55), PROUD_PUFF_HOLD),
        (BLOCK_FRAMES - 1, PROUD_PUFF_HOLD),
        # Shoot Block: poised as shot flies in -> inhale -> PUFF CHEST OUT right as ball is about to hit the castle!
        (SB_BASE, PROUD_POISED),
        (SB_BASE + k(T_SB_HIT - 0.28), PROUD_INHALE),
        (SB_BASE + k(T_SB_HIT - 0.04), PROUD_CHEST_PUFF),
        (SB_BASE + k(T_SB_HIT + 0.35), PROUD_PUFF_HOLD),
        (SB_BASE + k(T_SB_CUT6), PROUD_CHEST_PUFF),
        (SB_BASE + k(T_SB_CUT6 + 0.45), PROUD_PUFF_HOLD),
        (frames - 1, PROUD_PUFF_HOLD),
    ]
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keys], frames) for name in PROUD_READY}
    for f in range(frames):
        t = f / KF
        euler["chest"][f] = add3(euler["chest"][f], [-1.4 * math.sin(t * 2.8), 0.0, 0.0])
    apply_eulers(joints, body_nodes, euler)

    stance_x = rig["hip"] + 1.45 * rig["scale"]
    for f in range(frames):
        joints["root"]["t"][f] = defender_position(f, 0.0, art.ARCH_Y_CREST)
        joints["root"]["r"][f] = IDENTITY
        dip = 0.0
        if f < SB_BASE:
            t = f / KF
            dip = -1.1 * pulse(t, T_RISE_START + 0.08, 0.08, 0.18) - 1.3 * pulse(t, T_RISE_PEAK + 0.05, 0.06, 0.20)
        else:
            t_sb = (f - SB_BASE) / KF
            dip = -1.2 * pulse(t_sb, T_SB_HIT + 0.04, 0.05, 0.20)
        joints["waist"]["t"][f] = [0.0, joints["waist"]["t"][f][1] + (dip - 0.5) * rig["scale"], 0.0]
        kit.place_foot(joints, "L", f, [stance_x, 1.45, 0.4])
        kit.place_foot(joints, "R", f, [-stance_x, 1.45, -0.4])

    def wind(f):
        if f < SB_BASE:
            t = f / KF
            return 0.15 + 0.85 * pulse(t, T_RISE_START + 0.6, 0.5, 0.9) + 0.35 * smooth(span(t, T_RISE_PEAK - 0.1, T_CUT5_START))
        return 0.55 + 0.45 * pulse((f - SB_BASE) / KF, T_SB_HIT + 0.1, 0.1, 0.8)

    add_wind_hair(joints, body_nodes, frames, wind)
    return joints


def partner_defender_track(body_nodes, side):
    """Flanking Partner (side = -1 screen-left tower x=-46, +1 screen-right tower x=+46):
    angled focus portrait, stomps outer foot hard, crosses arms horizontally across chest, rides straight up atop tower."""
    frames = TOTAL_FRAMES
    rig = body_rig(body_nodes)
    joints = make_empty_joints(body_nodes, frames)

    stomp_leg = "R" if side < 0 else "L"
    plant_leg = "L" if side < 0 else "R"

    PORTRAIT = {
        "waist": [4, -side * 6, 0], "chest": [4, -side * 8, 0], "head": [-2, -side * 12, 0],
        **arms((62, 18, 42), (62, 18, 42)),
    }
    READY = {
        "waist": [6, 0, 0], "chest": [4, 0, 0], "head": [0, 0, 0],
        **arms((68, 12, 28), (68, 12, 28)),
    }
    STOMP_UP = {
        "waist": [12, side * 14, -side * 8], "chest": [8, -side * 10, -side * 4], "head": [2, 0, 0],
        **arms((52, 26, 52), (52, 26, 52)),
    }
    STOMP_SLAM = {
        "waist": [22, side * 8, side * 5], "chest": [14, -side * 6, side * 3], "head": [6, 0, 0],
        **arms((44, -22, 28), (44, -22, 28)),
    }
    # FK-verified horizontal crossed arms across chest (right forearm cleanly tucked just below left forearm)
    ARMS_CROSSED = {
        "waist": [-4, -side * 6, 0], "chest": [-7, side * 4, 0], "head": [-3, 0, 0],
        "arm1L": [75, -45, -75], "arm2L": [0, -95, 0],
        "arm1R": [75, 40, 80],   "arm2R": [0, 90, 0],
    }
    ARMS_CROSSED_HIGH = {
        "waist": [-6, -side * 8, 0], "chest": [-10, side * 5, 0], "head": [6, 0, 0],
        "arm1L": [75, -45, -75], "arm2L": [0, -95, 0],
        "arm1R": [75, 40, 80],   "arm2R": [0, 90, 0],
    }

    keys = [
        (0, PORTRAIT),
        (k(T_PORTRAIT_R_END), PORTRAIT),
        (k(T_PORTRAIT_C_END), READY),
        (k(T_PORTRAIT_C_END + 0.12), READY),
        (k(T_STOMP_PEAK), STOMP_UP),
        (k(T_STOMP_HIT - 0.04), STOMP_UP),
        (k(T_STOMP_HIT), STOMP_SLAM),
        (k(T_STOMP_HIT + 0.16), STOMP_SLAM),
        (k(T_STOMP_HIT + 0.50), ARMS_CROSSED),
        (k(T_CUT_RISE_START), ARMS_CROSSED),
        (k(T_RISE_SETTLE), ARMS_CROSSED),
        (k(T_CUT5_START), ARMS_CROSSED_HIGH),
        (BLOCK_FRAMES - 1, ARMS_CROSSED_HIGH),
        (SB_BASE, ARMS_CROSSED),
        (SB_BASE + k(T_SB_HIT), ARMS_CROSSED_HIGH),
        (frames - 1, ARMS_CROSSED),
    ]
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keys], frames) for name in READY}
    apply_eulers(joints, body_nodes, euler)

    base_x = side * art.TOWER_X
    hip_x = rig["hip"] + 1.4 * rig["scale"]
    for f in range(frames):
        joints["root"]["t"][f] = defender_position(f, base_x, art.TOWER_Y_DECK + 4.0)
        joints["root"]["r"][f] = IDENTITY

        dip = -0.6
        if f < SB_BASE:
            t = f / KF
            dip += 0.8 * pulse(t, T_STOMP_PEAK, 0.20, 0.16)
            dip -= 3.2 * pulse(t, T_STOMP_HIT + 0.04, 0.06, 0.28)
            dip -= 1.3 * pulse(t, T_RISE_START + 0.14, 0.08, 0.18)
            dip -= 1.4 * pulse(t, T_RISE_PEAK + 0.05, 0.06, 0.20)
        else:
            t_sb = (f - SB_BASE) / KF
            dip -= 1.2 * pulse(t_sb, T_SB_HIT + 0.04, 0.05, 0.20)
        joints["waist"]["t"][f] = [0.0, joints["waist"]["t"][f][1] + dip * rig["scale"], 0.0]

        stomp_sign = -1 if stomp_leg == "R" else 1
        plant_sign = -stomp_sign
        if k(T_PORTRAIT_C_END) <= f < k(T_STOMP_HIT + 0.48):
            t = f / KF
            if t < T_STOMP_HIT:
                lift = ease_out(span(t, T_PORTRAIT_C_END + 0.08, T_STOMP_PEAK), 1.8) * (
                    1.0 - ease_in(span(t, T_STOMP_PEAK + 0.04, T_STOMP_HIT), 2.4)
                )
                stomp_pos = [
                    stomp_sign * (hip_x + 2.4 * rig["scale"] * span(t, T_PORTRAIT_C_END + 0.10, T_STOMP_HIT)),
                    1.45 + 9.2 * rig["scale"] * lift,
                    1.8 * rig["scale"] * lift,
                ]
            else:
                settle = smooth(span(t, T_STOMP_HIT + 0.20, T_STOMP_HIT + 0.48))
                stomp_pos = [
                    stomp_sign * lerp(hip_x + 2.4 * rig["scale"], hip_x, settle),
                    1.45,
                    0.0,
                ]
        else:
            stomp_pos = [stomp_sign * hip_x, 1.45, 0.0]
        kit.place_foot(joints, stomp_leg, f, stomp_pos)
        kit.place_foot(joints, plant_leg, f, [plant_sign * hip_x, 1.45, 0.0])

    def wind(f):
        if f < SB_BASE:
            t = f / KF
            return 0.15 + 0.85 * pulse(t, T_RISE_START + 0.6, 0.45, 0.9) + 0.35 * smooth(span(t, T_RISE_PEAK - 0.1, T_CUT5_START))
        return 0.50 + 0.45 * pulse((f - SB_BASE) / KF, T_SB_HIT + 0.1, 0.1, 0.8)

    add_wind_hair(joints, body_nodes, frames, wind)
    return joints


def enemy_attacker_track(body_nodes):
    """Enemy Attacker (Normal Block cuts 05 & 06): dribbles boldly toward the castle, gets blasted
    backward by the seismic shockwave AS the castle rises, and falls onto the ground in front of the fortress!"""
    frames = BLOCK_FRAMES
    rig = body_rig(body_nodes)
    joints = make_empty_joints(body_nodes, frames)

    RUN = {
        "waist": [20, 0, 0], "chest": [10, 0, 0], "head": [-8, 0, 0],
        **arms((66, 0, 82), (66, 0, 82)),
    }
    SHOCK = {
        "waist": [-26, 8, 0], "chest": [-22, -6, 0], "head": [-24, 0, 0],
        **arms((-24, 34, 36), (-20, 28, 32)),
    }
    AIR_TUMBLE = {
        "waist": [-64, 14, -8], "chest": [-26, -8, 6], "head": [-18, 0, 0],
        **arms((-10, 48, 44), (-14, 42, 48)),
    }
    FALLEN = {
        "waist": [-68, 12, -4], "chest": [16, -6, 4], "head": [22, -8, 0],
        **arms((44, -38, 22), (56, 24, 58)),
    }
    FALLEN_SETTLE = {
        "waist": [-62, 10, -3], "chest": [20, -4, 3], "head": [16, -6, 0],
        **arms((42, -34, 24), (58, 28, 54)),
    }

    keys = [
        (0, RUN),
        (k(T_CUT5_START), RUN),
        (k(T_BLOCK_KNOCK - 0.04), RUN),
        (k(T_BLOCK_KNOCK + 0.08), SHOCK),
        (k((T_BLOCK_KNOCK + T_BLOCK_LAND) * 0.5), AIR_TUMBLE),
        (k(T_BLOCK_LAND), FALLEN),
        (k(T_BLOCK_LAND + 0.52), FALLEN_SETTLE),
        (frames - 1, FALLEN_SETTLE),
    ]
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keys], frames) for name in RUN}
    for f in range(k(T_CUT5_START), k(T_BLOCK_KNOCK)):
        t = f / KF
        phase = (t - T_CUT5_START) * 15.0
        pump = 46.0 * math.sin(phase)
        euler["arm1L"][f] = add3(euler["arm1L"][f], [0, pump, 0])
        euler["arm1R"][f] = add3(euler["arm1R"][f], [0, pump, 0])
        euler["waist"][f] = add3(euler["waist"][f], [0, 10.0 * math.sin(phase), 0])
    apply_eulers(joints, body_nodes, euler)

    hip_x = rig["hip"] + 0.9 * rig["scale"]
    for f in range(frames):
        t = f / KF
        if t < T_CUT5_START:
            joints["root"]["t"][f] = [0.0, -150.0, 120.0]
            joints["root"]["r"][f] = kit.yaw(180.0)
            continue

        if t < T_BLOCK_KNOCK:
            u = span(t, T_CUT5_START, T_BLOCK_KNOCK)
            z = lerp(80.0, 44.0, u)
            phase = (t - T_CUT5_START) * 15.0
            bob = -1.2 * abs(math.sin(phase))
            joints["root"]["t"][f] = [0.0, 0.0, z]
            joints["root"]["r"][f] = kit.yaw(180.0)
            joints["waist"]["t"][f] = [0.0, joints["waist"]["t"][f][1] + (bob - 1.0) * rig["scale"], 0.0]
            sL = math.sin(phase)
            sR = -sL
            kit.place_foot(joints, "L", f, [hip_x, 1.45 + max(0.0, sL) * 4.5 * rig["scale"], sL * 5.2 * rig["scale"]])
            kit.place_foot(joints, "R", f, [-hip_x, 1.45 + max(0.0, sR) * 4.5 * rig["scale"], sR * 5.2 * rig["scale"]])
        elif t < T_BLOCK_LAND:
            u = span(t, T_BLOCK_KNOCK, T_BLOCK_LAND)
            z = lerp(44.0, 82.0, ease_out(u, 1.45))
            x = lerp(0.0, 5.5, u)
            arc_y = 12.5 * math.sin(u * math.pi)
            joints["root"]["t"][f] = [x, arc_y, z]
            joints["root"]["r"][f] = kit.yaw(180.0 + 18.0 * u)
            joints["waist"]["t"][f] = [0.0, joints["waist"]["t"][f][1] * lerp(1.0, 0.42, u), 0.0]
            kit.place_foot(joints, "L", f, [hip_x + 1.8, 3.0 + 3.5 * math.sin(u * math.pi), 6.5 * rig["scale"]])
            kit.place_foot(joints, "R", f, [-hip_x - 1.2, 2.2 + 2.0 * math.sin(u * math.pi), 5.0 * rig["scale"]])
        else:
            u = span(t, T_BLOCK_LAND, T_BLOCK_LAND + 0.55)
            z = lerp(82.0, 90.0, ease_out(u, 2.2))
            x = lerp(5.5, 7.0, ease_out(u, 2.0))
            bounce_y = 1.6 * math.sin(span(t, T_BLOCK_LAND, T_BLOCK_LAND + 0.16) * math.pi) if t < T_BLOCK_LAND + 0.16 else 0.0
            joints["root"]["t"][f] = [x, bounce_y, z]
            joints["root"]["r"][f] = kit.yaw(198.0 + 6.0 * ease_out(u, 2.0))
            joints["waist"]["t"][f] = [0.0, 3.4 * rig["scale"], 0.0]
            kit.place_foot(joints, "L", f, [hip_x + 2.2 * rig["scale"], 1.8, 9.5 * rig["scale"]])
            kit.place_foot(joints, "R", f, [-hip_x - 0.8 * rig["scale"], 1.8, 7.8 * rig["scale"]])
    return joints


def concat_tracks(tracks):
    out = []
    for i in range(len(tracks[0])):
        t, r = [], []
        for tr in tracks:
            t.extend(tr[i]["t"])
            r.extend(tr[i]["r"])
        out.append({"t": t, "r": r})
    return out


def build_motion_pacs():
    body_rigs = [kit.node_list(f"model/char/pbb/pbb00{i:02d}00.nsbmd") for i in range(3)]
    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")

    # 1. Camera pac (cmr10993000.pac)
    cmr_nodes = kit.node_list("model/pac/cmr/cmr10200000.pac/00.nsbmd")
    cmr_mesh = (DATA / "model" / "pac" / "cmr" / "cmr10200000.pac" / "00.nsbmd").read_bytes()
    cmr_clips, cursor = [], 0
    for nn, start, end in ALL_CUTS:
        length = end - start + 1  # camera_nsbca appends 1 extra continuation frame per cut
        cname = f"{nn[:2]}_cm{nn[2:]}"
        cmr_clips.append((cname, cursor, cursor + length - 1))
        cursor += length
    cmr_nsbca = kit.camera_nsbca(cmr_nodes, ALL_CUTS, camera_at, roll_degrees)
    kit.write_pac(
        DATA / "model" / "pac" / "cmr" / f"cmr{ACT}00.pac",
        [("00.nsbmd", cmr_mesh), ("01.nsbca", cmr_nsbca), ("02.ctb", kit.clip_table(cmr_clips, SPEED))],
    )
    kit.add_pack_entries(
        DATA / "model" / "pac" / "cmr" / "pack.json",
        [{"code": ACT * 100, "file": f"cmr{ACT}00.pac"}],
    )

    # 2. Ball pac (bal10993000.pac — block moves use load_ball 0, 0 -> code = ACT * 100!)
    bpos, brot, bscl = ball_track()
    bal_clips = [(f"{nn[:2]}_bl{nn[2:]}", s, e) for nn, s, e in ALL_CUTS]
    ball_joints = make_empty_joints(ball_nodes, TOTAL_FRAMES)
    ball_joints["waist"] = {"t": bpos, "r": brot, "s": bscl}
    bal_nsbca = author.build_nsbca("bal", TOTAL_FRAMES, list(ball_joints.values()))
    kit.write_pac(
        DATA / "model" / "pac" / "bal_pac" / f"bal{ACT}00.pac",
        [("00.bin", b""), ("01.ctb", kit.clip_table(bal_clips, SPEED)), ("02.nsbca", bal_nsbca),
         ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
    )
    kit.add_pack_entries(
        DATA / "model" / "pac" / "bal_pac" / "pack.json",
        [{"code": ACT * 100, "file": f"bal{ACT}00.pac"}],
    )

    # 3. Player motion pacs for ALL 3 body types (00=M, 01=L, 02=S)!
    pcm_entries = []
    for body_type, body_nodes in enumerate(body_rigs):
        names = [n["name"] for n in body_nodes]
        t_main = main_defender_track(body_nodes)
        t_left = partner_defender_track(body_nodes, -1)
        t_right = partner_defender_track(body_nodes, 1)
        t_enemy = enemy_attacker_track(body_nodes)

        def to_list(jdict):
            return [jdict[nm] for nm in names]

        combined = concat_tracks([to_list(t_main), to_list(t_left), to_list(t_right), to_list(t_enemy)])
        total_p = len(combined[0]["t"])

        clips = []
        for tag, offset, cut_list in (
            ("df_s0", 0, ALL_CUTS),
            ("df_s1", TOTAL_FRAMES, ALL_CUTS),
            ("df_s2", TOTAL_FRAMES * 2, ALL_CUTS),
            ("at_s0", TOTAL_FRAMES * 3, SHARED_CUTS + BLOCK_CUTS),
        ):
            for nn, s, e in cut_list:
                cname = f"{nn[:2]}_{tag}{nn[2:]}"
                clips.append((cname, offset + s, offset + e))

        pcm_nsbca = author.build_nsbca("pcm", total_p, combined)
        fname = f"pcm{ACT}{body_type:02d}.pac"
        kit.write_pac(
            DATA / "model" / "char" / "pcm" / fname,
            [("00.bin", b""), ("01.ctb", kit.clip_table(clips, SPEED)), ("02.nsbca", pcm_nsbca),
             ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
        )
        pcm_entries.append({"code": ACT * 100 + body_type, "file": fname})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", pcm_entries)


# ---------------------------------------------------------------- 3D Effect Pacs

EFCT_HEADER = b"EFCT_20070702" + b"\x00" * 19


class Part:
    def __init__(self, name, texture, polygons, poly_id, max_alpha=29, **material):
        self.name, self.texture, self.polygons = name, texture, polygons
        self.poly_id, self.max_alpha, self.material = poly_id, max_alpha, material
        self.t = [[0.0, 0.0, 0.0]] * TOTAL_FRAMES
        self.r = [IDENTITY] * TOTAL_FRAMES
        self.s = [[0.0, 0.0, 0.0]] * TOTAL_FRAMES
        self.alpha = [0] * TOTAL_FRAMES

    def show(self, f, t, r, s, alpha):
        self.t[f] = list(t)
        self.r[f] = r
        self.s[f] = list(s) if isinstance(s, (list, tuple)) else [s, s, s]
        self.alpha[f] = max(0, min(self.max_alpha, round(alpha)))

    def billboard(self, f, t, eye, size, alpha, spin=0.0):
        self.show(f, t, kit.billboard(t, eye, spin), [size, size, 1.0], alpha)


def write_effect_pac(slot_num, model_name, parts, tex_names, step=1):
    textures = art.build_textures(tex_names)
    model_bytes = effectmodel.build(
        model_name,
        [{
            "name": p.name,
            "texture": p.texture,
            "polygons": p.polygons,
            "polyId": p.poly_id,
            "alpha": p.max_alpha,
            **p.material,
        } for p in parts],
        textures,
    )
    idxs = list(range(0, TOTAL_FRAMES, step))
    nframes = len(idxs)
    ef_speed = SPEED / step
    joints = [{"t": [[0.0, 0.0, 0.0]] * nframes, "r": [IDENTITY] * nframes, "s": [[1.0, 1.0, 1.0]] * nframes}]
    joints += [{"t": [p.t[i] for i in idxs], "r": [p.r[i] for i in idxs], "s": [p.s[i] for i in idxs]} for p in parts]
    nsbca_bytes = author.build_nsbca(model_name, nframes, joints)

    def const(v):
        return {"info": 0x2000 | nframes, "const": v}

    mats = [{
        "name": p.name,
        "diffuse": const(0x7FFF),
        "ambient": const(0x7FFF),
        "specular": const(0),
        "emission": const(0),
        "alpha": {"info": nframes, "data": [p.alpha[i] for i in idxs]},
    } for p in parts]
    nsbma_bytes = nsbma.encode({
        "format": "nsbma", "version": 1,
        "anims": [{"name": model_name, "frames": nframes, "flag": 1, "materials": mats}],
    })

    clips = [(f"{nn[:2]}_ef{nn[2:]}", s // step, min(nframes - 1, e // step)) for nn, s, e in ALL_CUTS]
    fname = f"eff{ACT * 100 + slot_num}.pac"
    kit.write_pac(
        DATA / "effect3d" / "eff" / fname,
        [("00.efct", EFCT_HEADER), ("01.nsbmd", model_bytes), ("02.ctb", kit.clip_table(clips, ef_speed)),
         ("03.nsbca", nsbca_bytes), ("04.nsbma", nsbma_bytes), ("05.bin", b""), ("06.bin", b"")],
    )
    return {"code": ACT * 100 + slot_num, "file": fname}


def build_effect_pacs():
    eyes = [camera_at(f)[0] for f in range(TOTAL_FRAMES)]
    entries = []

    # ---- Effect 1: Full-3D Opaque Old English Stone Castle ----
    stone_mat = {"cull": "front", "repeat": (True, True)}
    trim_mat = {"cull": "front", "repeat": (True, True)}
    flat_mat = {"cull": "front", "repeat": (False, False)}
    castle_parts = [
        Part("curtain_wall", "stone_wall", art.build_curtain_wall(), 16, max_alpha=31, **stone_mat),
        Part("center_arch", "stone_trim", art.build_center_arch(), 17, max_alpha=31, **trim_mat),
        Part("tower_left", "stone_wall", art.build_tower(-1), 18, max_alpha=31, **stone_mat),
        Part("tower_right", "stone_wall", art.build_tower(1), 19, max_alpha=31, **stone_mat),
        Part("windows", "window_slit", art.build_lookout_windows(), 20, max_alpha=31, **flat_mat),
        Part("gate_frame", "stone_trim", art.build_gate_frame(), 21, max_alpha=31, **trim_mat),
        Part("iron_gate", "iron_gate", art.build_iron_portcullis(), 22, max_alpha=31, **flat_mat),
    ]
    for f in range(TOTAL_FRAMES):
        pos, vis = castle_transform(f)
        if vis:
            for p in castle_parts:
                p.show(f, pos, IDENTITY, 1.0, 31)
    entries.append(write_effect_pac(
        1, "garrison_castle", castle_parts,
        ["stone_wall", "stone_trim", "window_slit", "iron_gate"],
    ))

    # ---- Effect 2: Ground Breakup — Cracks, 3D Upturned Turf Slabs, Flying Boulders ----
    crack_mesh = art.build_ground_quad(1.0)
    slab_mesh = art.build_turf_slab_mesh()
    boulder_mesh = art.build_boulder_mesh()

    crack_l = Part("crack_l", "earth_crack", crack_mesh, 24, max_alpha=28, cull="none")
    crack_r = Part("crack_r", "earth_crack", crack_mesh, 25, max_alpha=28, cull="none")
    crack_c = Part("crack_c", "earth_crack", crack_mesh, 26, max_alpha=28, cull="none")

    # 6 bold upturned 3D broken earth/turf slabs heaving around the castle's left, front, and right perimeter!
    slab_specs = [
        (-65.0, 9.0,  -32.0,  36.0, 1.65, 1.50, 1.30, 0.00),
        (-50.0, 16.0, -14.0,  40.0, 1.50, 1.35, 1.20, 0.04),
        (-30.0, 11.0,  -8.0,  34.0, 1.35, 1.20, 1.15, 0.08),
        (65.0,  9.0,   32.0,  36.0, 1.65, 1.50, 1.30, 0.01),
        (50.0,  16.0,  14.0,  40.0, 1.50, 1.35, 1.20, 0.05),
        (30.0,  11.0,   8.0,  34.0, 1.35, 1.20, 1.15, 0.09),
    ]
    slabs = [Part(f"slab_{i}", "turf_slab", slab_mesh, 18 + (i % 4), max_alpha=31, cull="front")
             for i in range(len(slab_specs))]

    # 6 chunky 3D boulders erupting cleanly from underground, bouncing once, and staying permanently resting on the pitch!
    # (Never vanish, never scale to 0, never teleport while onscreen!)
    boulder_specs = [
        (-54.0, 8.0,  -22.0, 62.0, 26.0, 1.40, 0.02, 240.0),
        (-28.0, 10.0, -14.0, 74.0, 36.0, 1.20, 0.07, -300.0),
        (-10.0,  9.0,  -8.0, 80.0, 46.0, 1.15, 0.11, -260.0),
        (22.0,  8.0,   14.0, 74.0, 38.0, 1.20, 0.04, 310.0),
        (54.0,  8.0,   22.0, 62.0, 26.0, 1.40, 0.03, 250.0),
        (38.0,  12.0,  18.0, 68.0, 44.0, 1.15, 0.15, -270.0),
    ]
    boulders = [Part(f"rock_{i}", "stone_chunk", boulder_mesh, 20 + (i % 3), max_alpha=31, cull="front")
                for i in range(len(boulder_specs))]

    def boulder_state(age, bx0, bz0, vx, vy, vz, bsc, wsp):
        g = 135.0
        y0 = -3.5
        y_rest = 2.0 * bsc
        disc = max(0.0, vy * vy - 2.0 * g * (y_rest - y0))
        t_land = (vy + math.sqrt(disc)) / g
        t_bounce = 0.28
        if age < t_land:
            px = bx0 + vx * age
            py = y0 + vy * age - 0.5 * g * age * age
            pz = bz0 + vz * age
            ang = age
        elif age < t_land + t_bounce:
            u = (age - t_land) / t_bounce
            slide = ease_out(u, 1.8) * 0.16
            px = bx0 + vx * (t_land + slide)
            py = y_rest + 3.2 * bsc * math.sin(u * math.pi)
            pz = bz0 + vz * (t_land + slide)
            ang = t_land + slide * 0.65
        else:
            px = bx0 + vx * (t_land + 0.16)
            py = y_rest
            pz = bz0 + vz * (t_land + 0.16)
            ang = t_land + 0.16 * 0.65
        rot = author.euler([(wsp * ang) % 360.0, (wsp * 0.7 * ang) % 360.0, 0.0])
        return [px, py, pz], rot

    for f in range(TOTAL_FRAMES):
        if f < SB_BASE:
            t = f / KF
            if t >= T_STOMP_HIT:
                u = ease_out(span(t, T_STOMP_HIT, T_STOMP_HIT + 0.32), 2.5)
                sz = lerp(6.0, 34.0, u)
                crack_l.show(f, [-art.TOWER_X, 0.35, CASTLE_Z_USER], author.euler([0, 18, 0]), [sz, 1.0, sz], 28)
                crack_r.show(f, [art.TOWER_X, 0.35, CASTLE_Z_USER], author.euler([0, -24, 0]), [sz, 1.0, sz], 28)
            if t >= T_RISE_START - 0.10:
                u = ease_out(span(t, T_RISE_START - 0.10, T_RISE_PEAK), 2.0)
                sx = lerp(18.0, 96.0, u)
                sz = lerp(12.0, 48.0, u)
                crack_c.show(f, [0.0, 0.42, 4.0], IDENTITY, [sx, 1.0, sz], 28)
            # Upturned 3D grass-free raw earth/bedrock slabs heaving smoothly from underground and staying permanently wedged!
            for slab, (sx0, sz0, yaw_d, tilt_d, scx, scy, scz, dly) in zip(slabs, slab_specs):
                if T_CUT5_START <= t < T_CUT6_START:
                    if t >= T_C5_RISE_START + dly:
                        u = ease_out(span(t, T_C5_RISE_START + dly, T_C5_RISE_START + dly + 0.42), 2.3)
                        py = lerp(-16.0, -0.5, u)
                        rot = author.euler([tilt_d * u, yaw_d, 0.0])
                        slab.show(f, [sx0, py, sz0], rot, [scx, scy * (0.4 + 0.6 * u), scz], 31)
                elif t >= T_RISE_START + dly:
                    u = ease_out(span(t, T_RISE_START + dly, T_RISE_START + dly + 0.45), 2.4)
                    py = lerp(-16.0, -0.5, u)
                    rot = author.euler([tilt_d * u, yaw_d, 0.0])
                    slab.show(f, [sx0, py, sz0], rot, [scx, scy * (0.4 + 0.6 * u), scz], 31)
            # Boulders erupt from underground, arc, bounce once, and REST PERMANENTLY ON THE PITCH through Cut 06!
            for rock, (bx0, bz0, vx, vy, vz, bsc, dly, wsp) in zip(boulders, boulder_specs):
                t0_rock = (T_C5_RISE_START + dly) if (t >= T_CUT5_START) else (T_RISE_START + dly)
                age = t - t0_rock
                if age >= 0.0:
                    pos_r, rot_r = boulder_state(age, bx0, bz0, vx, vy, vz, bsc, wsp)
                    rock.show(f, pos_r, rot_r, bsc, 31)
        else:
            # Shoot Block: ground cracks, upturned slabs, and 2 landed base boulders stay permanently around castle base!
            crack_l.show(f, [-art.TOWER_X, 0.35, CASTLE_Z_USER], author.euler([0, 18, 0]), [34.0, 1.0, 34.0], 28)
            crack_r.show(f, [art.TOWER_X, 0.35, CASTLE_Z_USER], author.euler([0, -24, 0]), [34.0, 1.0, 34.0], 28)
            crack_c.show(f, [0.0, 0.42, 4.0], IDENTITY, [96.0, 1.0, 48.0], 28)
            for slab, (sx0, sz0, yaw_d, tilt_d, scx, scy, scz, _) in zip(slabs, slab_specs):
                slab.show(f, [sx0, -0.5, sz0], author.euler([tilt_d, yaw_d, 0.0]), [scx, scy, scz], 31)
            for idx in (0, 4):
                bx0, bz0, vx, vy, vz, bsc, _, wsp = boulder_specs[idx]
                pos_r, rot_r = boulder_state(9.0, bx0, bz0, vx, vy, vz, bsc, wsp)
                boulders[idx].show(f, pos_r, rot_r, bsc, 31)
            # 4 high-speed stone chips blasting off the ball contact point all the way OFF-SCREEN before recycling inside the swirl core!
            t_sb = (f - SB_BASE) / KF
            if t_sb >= T_SB_HIT:
                hit_x, hit_y, hit_z = shot_contact(f)
                chip_dirs = [(-175.0, 62.0), (175.0, 58.0), (-155.0, 95.0), (160.0, 92.0)]
                for ci, idx in enumerate((1, 2, 3, 5)):
                    rock = boulders[idx]
                    cycle = 1.08 + 0.08 * (ci % 2)
                    phase = ((t_sb - T_SB_HIT) + ci * 0.27) % cycle
                    cvx, cvy = chip_dirs[ci]
                    px = hit_x + cvx * phase
                    py = hit_y + cvy * phase - 42.0 * phase * phase
                    pz = hit_z + 18.0 * phase
                    # Smooth emerge from 0 inside bright central swirl, stay full size until completely offscreen (|x| > 165)!
                    emerge = smooth(span(phase, 0.0, 0.07))
                    sc = 0.36 * emerge
                    rot = author.euler([(phase * 520.0 + ci * 70) % 360.0, (phase * 340.0) % 360.0, 0.0])
                    if sc > 0.02:
                        rock.show(f, [px, py, pz], rot, sc, 31)

    entries.append(write_effect_pac(
        2, "garrison_earth", [crack_l, crack_r, crack_c] + slabs + boulders,
        ["earth_crack", "turf_slab", "stone_chunk"], step=3,
    ))

    # ---- Effect 3: Dust Plumes, Seismic Shockwaves & Shoot-Block Ball-Grind Energy ----
    gquad = art.build_ground_quad(1.0)
    bquad = art.build_billboard_quad(1.0)
    squad = art.build_spark_quad()

    ring_l = Part("stomp_ring_l", "quake_ring", gquad, 27, max_alpha=28, cull="none")
    ring_r = Part("stomp_ring_r", "quake_ring", gquad, 28, max_alpha=28, cull="none")
    ring_e0 = Part("quake_ring_0", "quake_ring", gquad, 29, max_alpha=28, cull="none")
    ring_e1 = Part("quake_ring_1", "quake_ring", gquad, 30, max_alpha=28, cull="none")
    dusts = [Part(f"dust_{i}", "dust_puff", bquad, 24 + (i % 4), max_alpha=26, cull="none") for i in range(6)]
    swirl_0 = Part("sb_swirl_0", "grind_swirl", bquad, 29, max_alpha=28, cull="none")
    swirl_1 = Part("sb_swirl_1", "grind_swirl", bquad, 30, max_alpha=28, cull="none")
    sb_ring_0 = Part("sb_ring_0", "quake_ring", bquad, 27, max_alpha=28, cull="none")
    sb_ring_1 = Part("sb_ring_1", "quake_ring", bquad, 28, max_alpha=28, cull="none")
    sparks = [Part(f"spark_{i}", "stone_spark", squad, 31, max_alpha=29, cull="none") for i in range(4)]
    air_cone_o = Part("air_cone_o", "air_cone", art.build_air_cone_mesh(52.0, 1.6, 6.0, 0.8), 26, max_alpha=26, cull="none", repeat=(True, False))
    air_cone_i = Part("air_cone_i", "air_cone", art.build_air_cone_mesh(36.0, 1.2, 3.8, 0.5), 27, max_alpha=28, cull="none", repeat=(True, False))
    air_rings = [Part(f"air_ring_{i}", "air_ring", bquad, 28 + i, max_alpha=26, cull="none") for i in range(3)]

    dust_bases = [
        (-58.0, 14.0, 0.00), (-30.0, 16.0, 0.05), (-8.0, 14.0, 0.09),
        (12.0,  14.0, 0.07), (34.0,  16.0, 0.04), (58.0, 14.0, 0.02),
    ]

    for f in range(TOTAL_FRAMES):
        eye = eyes[f]
        if f < SB_BASE:
            t = f / KF
            # Twin stomp shockwaves at T_STOMP_HIT!
            if T_STOMP_HIT <= t <= T_STOMP_HIT + 0.55:
                u = span(t, T_STOMP_HIT, T_STOMP_HIT + 0.55)
                sc = lerp(6.0, 48.0, ease_out(u, 2.2))
                al = 28.0 * (1.0 - u) ** 1.3
                ring_l.show(f, [-art.TOWER_X, 1.0, CASTLE_Z_USER], author.euler([0, u * 40, 0]), [sc, 1.0, sc], al)
                ring_r.show(f, [art.TOWER_X, 1.0, CASTLE_Z_USER], author.euler([0, -u * 40, 0]), [sc, 1.0, sc], al)
            # Massive castle-eruption seismic shockwaves!
            for idx, (ring, t0, dur, rmax) in enumerate((
                (ring_e0, T_RISE_START, 1.10, 155.0),
                (ring_e1, T_RISE_START + 0.28, 1.15, 175.0),
            )):
                if t0 <= t <= t0 + dur:
                    u = span(t, t0, t0 + dur)
                    sc = lerp(22.0, rmax, ease_out(u, 1.9))
                    al = 28.0 * smooth(span(u, 0.0, 0.10)) * (1.0 - u) ** 1.25
                    ring.show(f, [0.0, 1.2 + idx * 0.4, 2.0], author.euler([0, (1 if idx == 0 else -1) * u * 35, 0]), [sc, 1.0, sc], al)
            # Normal Block enemy knockback shockwave blast!
            if T_BLOCK_KNOCK <= t <= T_BLOCK_KNOCK + 0.75:
                u = span(t, T_BLOCK_KNOCK, T_BLOCK_KNOCK + 0.75)
                sc = lerp(14.0, 125.0, ease_out(u, 2.0))
                al = 28.0 * (1.0 - u) ** 1.4
                ring_e0.show(f, [0.0, 2.2, 24.0], author.euler([0, u * 45, 0]), [sc, 1.0, sc], al)

            # Billowing warm Mega-Quake dust clouds during stomp, Cut 04 rise, Cut 05 rise + enemy fall, and Cut 06 hold!
            for i, (dp, (dx, dz, dly)) in enumerate(zip(dusts, dust_bases)):
                if T_STOMP_HIT <= t < T_CUT_RISE_START and i < 4:
                    u = span(t, T_STOMP_HIT, T_CUT_RISE_START)
                    side_s = -1 if i < 2 else 1
                    ox = side_s * art.TOWER_X + (10.0 if i % 2 else -10.0) * (0.4 + u)
                    oy = 4.0 + 14.0 * ease_out(u, 1.6)
                    oz = CASTLE_Z_USER + 6.0 + 8.0 * u
                    dp.billboard(f, [ox, oy, oz], eye, lerp(6.0, 18.0, u), 22.0 * (1.0 - u) ** 1.2, side_s * u * 55.0)
                elif T_RISE_START + dly <= t < T_CUT5_START:
                    u = span(t, T_RISE_START + dly, T_CUT5_START)
                    px = dx * (1.0 + 0.35 * u)
                    py = 14.0 + 78.0 * ease_out(u, 1.4) + 10.0 * (i % 3)
                    pz = dz + 24.0 * u
                    sz = lerp(16.0, 44.0, ease_out(u, 1.4))
                    al = 24.0 * smooth(span(u, 0.0, 0.14)) * (1.0 - smooth(span(u, 0.62, 1.0)))
                    dp.billboard(f, [px, py, pz], eye, sz, al, (1 if i % 2 else -1) * u * 65.0 + i * 33.0)
                elif T_CUT5_START <= t < T_CUT6_START:
                    if i < 4 and t >= T_C5_RISE_START + dly:
                        u = span(t, T_C5_RISE_START + dly, T_CUT6_START)
                        px = dx * (1.0 + 0.28 * u)
                        py = 8.0 + 30.0 * ease_out(u, 1.5)
                        pz = dz + 24.0 * u
                        al = 25.0 * smooth(span(u, 0.0, 0.12)) * (1.0 - 0.55 * u)
                        dp.billboard(f, [px, py, pz], eye, lerp(14.0, 38.0, u), al, (1 if i % 2 else -1) * u * 60.0 + i * 31.0)
                    elif i >= 4 and T_BLOCK_LAND <= t <= T_CUT6_START:
                        u = span(t, T_BLOCK_LAND, T_CUT6_START)
                        ang = (i - 4) * math.pi + 0.4
                        px = 6.5 + math.cos(ang) * lerp(4.0, 22.0, ease_out(u, 1.8))
                        py = 3.5 + 8.0 * ease_out(u, 1.6)
                        pz = 84.0 + math.sin(ang) * lerp(4.0, 18.0, ease_out(u, 1.8))
                        dp.billboard(f, [px, py, pz], eye, lerp(8.0, 20.0, u), 22.0 * (1.0 - u) ** 1.3, u * 70.0)
                elif t >= T_CUT6_START and i < 4:
                    u = span(t, T_CUT6_START, T_BLOCK_END)
                    px = dx * (1.08 + 0.16 * u)
                    py = 10.0 + 12.0 * u + 3.0 * (i % 2)
                    pz = dz + 8.0 + 14.0 * u
                    al = 14.0 * (1.0 - 0.65 * u)
                    dp.billboard(f, [px, py, pz], eye, 30.0 + 10.0 * u, al, i * 47.0 + u * 35.0)
        else:
            # Shoot Block: swirling concentric impact rings, pulsing shockwaves, stone sparks & dust!
            t_sb = (f - SB_BASE) / KF
            # Ambient lingering base dust around fortress
            for i in range(4):
                dx, dz, _ = dust_bases[i]
                dusts[i].billboard(
                    f, [dx * 1.05, 10.0 + 5.0 * math.sin(t_sb * 0.8 + i), dz + 8.0],
                    eye, 28.0, 12.0, i * 41.0 + t_sb * 14.0,
                )
            if t_sb < T_SB_HIT:
                u = ease_in(span(t_sb, 0.0, T_SB_HIT), 1.45)
                bz = lerp(285.0, art.CASTLE_Z_FRONT + BALL_RADIUS, u)
                by = lerp(46.0, SHOT_HEIGHT, u) + 5.0 * math.sin(u * math.pi)
                bc = [0.0, by, bz]
                air_cone_o.show(f, bc, author.euler([0.0, 0.0, (t_sb * 560.0) % 360.0]), [1.0, 1.0, 1.0], 25.0)
                air_cone_i.show(f, bc, author.euler([0.0, 0.0, (-t_sb * 820.0) % 360.0]), [1.0, 1.0, 1.0], 28.0)
                for i, ar in enumerate(air_rings):
                    cyc = 0.30
                    ph = ((t_sb + i * (cyc / 3.0)) % cyc) / cyc
                    rz = bc[2] + lerp(3.5, 34.0, ph)
                    sc = lerp(3.5, 9.8, ease_out(ph, 1.5))
                    al = 25.0 * smooth(span(ph, 0.0, 0.14)) * (1.0 - ph) ** 1.3
                    ar.show(f, [bc[0], bc[1], rz], author.euler([0.0, 0.0, (ph * 90.0 + i * 50.0) % 360.0]), [sc, sc, 1.0], al)
            if t_sb >= T_SB_HIT:
                dt = t_sb - T_SB_HIT
                hit_x, hit_y, hit_z = shot_contact(f)
                pop = smooth(span(dt, 0.0, 0.10))
                # Tight concentric spinning vortex rings centered on the ball — cleanly in front of wall (z>=+1.8)
                # and strictly inside the open curtain wall between towers (|x|<31.5) & above gate lintel (y>44.5)!
                s0 = (10.5 + 1.4 * math.sin(dt * 18.0)) * pop
                s1 = (15.5 + 1.8 * math.cos(dt * 14.0)) * pop
                swirl_0.show(
                    f, [hit_x, hit_y, hit_z + 1.8],
                    author.euler([0.0, 0.0, (dt * 340.0) % 360.0]),
                    [s0, s0, 1.0], 28.0 * pop,
                )
                swirl_1.show(
                    f, [hit_x, hit_y, hit_z + 2.4],
                    author.euler([0.0, 0.0, (-dt * 260.0) % 360.0]),
                    [s1, s1, 1.0], 23.0 * pop,
                )
                # Repeating impact shockwave rings pulsing outward across the open stone wall face (never clipping towers/gate!)
                for idx, sring in enumerate((sb_ring_0, sb_ring_1)):
                    age = dt - idx * 0.27
                    if age >= 0.0:
                        ph = (age % 0.54) / 0.54
                        sc = lerp(6.0, 17.0, ease_out(ph, 1.8))
                        al = 25.0 * smooth(span(ph, 0.0, 0.10)) * (1.0 - ph) ** 1.4
                        sring.show(
                            f, [hit_x, hit_y, hit_z + 2.8 + idx * 0.4],
                            author.euler([0.0, 0.0, (ph * 60.0 * (1 if idx == 0 else -1)) % 360.0]),
                            [sc, sc, 1.0], al,
                        )
                # Stone dust bursting outward from the ball contact point (forward along +Z, clear of wall)
                for i in range(4, 6):
                    cyc = 0.68
                    ph = ((dt + (i - 4) * 0.34) % cyc) / cyc
                    ang = (i - 4) * math.pi + 0.35 + dt * 1.4
                    rad = lerp(5.0, 16.0, ease_out(ph, 1.6))
                    px = hit_x + math.cos(ang) * rad
                    py = hit_y + math.sin(ang) * rad
                    pz = hit_z + 3.4 + 10.0 * ph
                    al = 20.0 * smooth(span(ph, 0.0, 0.14)) * (1.0 - ph) ** 1.35
                    dusts[i].billboard(f, [px, py, pz], eye, lerp(6.0, 14.0, ph), al, ph * 90.0 + i * 50.0)
                # 4 crackling radial stone-friction sparks shooting off the contact point!
                for i, sp in enumerate(sparks):
                    cyc = 0.32 + 0.05 * (i % 2)
                    ph = ((dt + i * 0.08) % cyc) / cyc
                    ang = i * (2.0 * math.pi / 4.0) + math.floor((dt + i * 0.08) / cyc) * 1.1
                    r0 = lerp(4.0, 14.0, ease_out(ph, 1.6))
                    r1 = r0 + lerp(11.0, 5.0, ph)
                    p0 = [hit_x + math.cos(ang) * r0, hit_y + math.sin(ang) * r0, hit_z + 3.6]
                    p1 = [hit_x + math.cos(ang) * r1, hit_y + math.sin(ang) * r1, hit_z + 6.2]
                    al = 29.0 * (1.0 - ph) ** 1.2
                    sp.show(f, p0, kit.ribbon(p0, p1, eye), [2.4, max(1.0, r1 - r0), 1.0], al)

    entries.append(write_effect_pac(
        3, "garrison_vfx",
        [ring_l, ring_r, ring_e0, ring_e1] + dusts + [swirl_0, swirl_1, sb_ring_0, sb_ring_1]
        + sparks + [air_cone_o, air_cone_i] + air_rings,
        ["quake_ring", "dust_puff", "grind_swirl", "stone_spark", "air_cone", "air_ring"], step=2,
    ))
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- custom composite SEW audio bank

SOUND_SPECS = [
    ("cut_hit1",  "3D_2680", 6,  127,  0, 0.06),  # Portrait 1 (Left): crisp punch (1.9 KB)
    ("cut_hit2",  "3D_2680", 6,  127,  3, 0.05),  # Portrait 2 (Right): stepped +3 semitones
    ("cut_boom",  "3D_2680", 5,  127,  0, 0.32),  # Portrait 3 (Center): climactic deep boom with smooth tail (16.1 KB)
    ("stomp",     "3D_006",  52, 126,  0, 0.34),  # Twin-foot earth stomp slam (14.9 KB)
    ("rise",      "3D_006",  58, 126,  0, 0.42),  # Colossal stone wall eruption (19.8 KB)
    ("quake",     "3D_2560", 5,  122,  0, 0.36),  # Deep seismic rumble sustain (12.7 KB)
    ("knock",     "3D_2680", 8,  122,  0, 0.18),  # Shockwave blast knocking enemy back (6.2 KB)
    ("thud",      "3D_2680", 9,  122,  0, 0.24),  # Enemy crashing onto ground turf (7.6 KB)
    ("sb_whoosh", "3D_2680", 10, 124,  0, 0.36),  # Shoot Block incoming shot whoosh (17.9 KB)
    ("sb_snap",   "3D_2680", 11, 127,  0, 0.05),  # Shoot Block ball-hits-wall snap (1.7 KB)
    ("sb_grind",  "3D_2560", 7,  126,  0, 0.52),  # Shoot Block continuous grind fading silky-smooth to black (30.5 KB)
]
SOUND_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SOUND_SPECS)}

BLOCK_CUES = [
    ("00", 0.20,                 "cut_hit1"),
    ("01", T_PORTRAIT_L_END,     "cut_hit2"),
    ("02", T_PORTRAIT_R_END,     "cut_boom"),
    ("03", T_STOMP_HIT - 0.06,   "stomp"),
    ("04", T_RISE_START,         "rise"),
    ("04", T_RISE_START + 0.55,  "quake"),
    ("05", T_C5_RISE_START,      "rise"),
    ("05", T_BLOCK_KNOCK - 0.06, "knock"),
    ("05", T_BLOCK_LAND - 0.07,  "thud"),
]

SB_CUES = [
    ("00", 0.20,                 "cut_hit1"),
    ("01", T_PORTRAIT_L_END,     "cut_hit2"),
    ("02", T_PORTRAIT_R_END,     "cut_boom"),
    ("03", T_STOMP_HIT - 0.06,   "stomp"),
    ("04", T_RISE_START,         "rise"),
    ("04", T_RISE_START + 0.55,  "quake"),
    ("05_1", 0.00,               "sb_whoosh"),
    ("05_1", T_SB_HIT - 0.08,    "sb_snap"),
    ("05_1", T_SB_HIT,           "sb_grind"),
]


def _extract_sample(archive, entries, bank_name, sample_id):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    blob = archive.read(sz)
    _, _, swd_start, swd_size = struct.unpack_from("<4I", blob)
    swd = blob[swd_start:swd_start + swd_size]
    nbwavi, _ = struct.unpack_from("<HH", swd, 0x46)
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
    _, pos, lbeg, llen = struct.unpack_from("<4I", wentry, 0x20)
    pcm = swd[pcmd + 16 + pos:pcmd + 16 + pos + (lbeg + llen) * 4]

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
        new_splits.append(bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48]))

        notes = []
        for idx, spec in enumerate(specs):
            _, src_bank, smpl_id, vel = spec[:4]
            pitch_semi = spec[4] if len(spec) > 4 else 0
            fade_s = spec[5] if len(spec) > 5 else 0.0
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _extract_sample(archive, entries, src_bank, smpl_id)
            dur_s = kit.dse_sample_dur(wentry, len(pcm)) / (2.0 ** (pitch_semi / 12.0))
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
                s[22] = max(0, min(127, midi_key - pitch_semi))
                s[26] = 0
                new_splits.append(s)
            notes.append((midi_key, vel, dur_s, fade_s))

        pcmd_len = len(pcmd_buf)
        pcmd_padded = bytes(pcmd_buf) + bytes(-len(pcmd_buf) % 16)

        nbwavi = len(w_entries)
        wbody = bytearray((2 * nbwavi + 15) & ~15)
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
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SED={len(cues)}B, SWD={len(waves) / 1024:.1f}K, {nbwavi} cues)")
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


def _cue_events(cut_nn, cut_start_frame, cues, sb=False):
    ev = []
    for nn, seconds, sound in cues:
        if nn != cut_nn:
            continue
        frame_val = (SB_BASE + seconds * KF) if (sb and nn.endswith("_1")) else (seconds * KF)
        tick = max(0, round((frame_val - cut_start_frame) / SPEED))
        ev.append((tick, f"play_se 2, {SOUND_INDEX[sound]} &"))
    return ev


def _format_at_frames(events):
    out = []
    for tick, stmt in sorted(events, key=lambda x: x[0]):
        out.append(f"        at_frame {tick} {{\n            {stmt}\n        }}\n")
    return "".join(out)


# ---------------------------------------------------------------- act scripts (Block + Shoot Block)

def block_act_script():
    cuts = SHARED_CUTS + BLOCK_CUTS
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(1, 0)
    set &L2, op_4011(2, 0)
    set &L3, op_408b(L2, {SLOT}, 0)
    set &L4, op_408b(L2, {SLOT}, 1)
    set &L6, op_4012(2)
    fade_out 1
    op_304a {ACT}
    op_3047
    load_se_bank 2, "{SOUND_BANK}"
    if eq(op_4003(L1), 1) {{
        op_3074 5
    }}
    create_player L1, 0, 2
    load_player_motion L1, 0
    set_player_pos L1, 0, 0.0, 0.0, 0.0
    create_player L2, 0, 1
    load_player_motion L2, 0
    set_player_pos L2, 0, 0.0, 0.0, 0.0
    create_player L3, 0, 2
    load_player_motion L3, 0
    set_player_pos L3, 0, 0.0, 0.0, 0.0
    create_player L4, 0, 2
    load_player_motion L4, 0
    set_player_pos L4, 0, 0.0, 0.0, 0.0
    wait_chars_loaded &
    load_ball 0, 0
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    load_effect 1, 1
    set_effect_pos 1, 0.0, 0.0, 0.0
    load_effect 2, 2
    set_effect_pos 2, 0.0, 0.0, 0.0
    load_effect 3, 3
    set_effect_pos 3, 0.0, 0.0, 0.0
    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 360, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L2
    op_3079
    nameplate_create 0, L2, L6
    nameplate_show 1
    setup_end &
    set &L5, sub(op_4005("06_cm"), 12)
    fade_in 1 &"""]

    for nn, start, _ in cuts:
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_df_s0" &',
            f'            play_player_clip L3, 0, "{nn}_df_s1" &',
            f'            play_player_clip L4, 0, "{nn}_df_s2" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
            f'            play_effect_clip 1, "{nn}_ef", 2 &',
            f'            play_effect_clip 2, "{nn}_ef", 2 &',
            f'            play_effect_clip 3, "{nn}_ef", 2 &',
            f'            op_3048 "{nn}_cm" &',
        ]
        if nn == "00":
            body += [
                "            op_3083 L1, 0, 0 &",
                "            op_3081 0, 0 &",
            ]
        elif nn == "04":
            body += [
                "            op_3083 L2, 0, 0 &",
                "            op_3083 L3, 0, 0 &",
                "            op_3083 L4, 0, 0 &",
            ]
        elif nn == "05":
            body += [
                "            op_3083 L1, 0, 1 &",
                "            op_3081 0, 1 &",
            ]
        ev = _cue_events(nn, start, BLOCK_CUES, sb=False)
        if nn == "02":
            ev.append((8, "move_sprite 0, 128, 162, 20"))
        if nn == "03":
            ev.append((max(0, round((T_STOMP_HIT * KF - start) / SPEED)), "op_3077 1 &"))
        if nn == "06":
            ev.append((92, "move_sprite 0, -104, 162, 20"))
        extras = _format_at_frames(ev)
        if nn == "06":
            extras += "        at_frame L5 {\n            fade_out 1\n        }\n"
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extras + "    }")

    lines.append("""    if eq(op_4013(), 1) {
        play_se 0, 31 &
    }
    else 1 {
        play_se 0, 32 &
    }
    free_player L1, 0
    free_player L2, 0
    free_player L3, 0
    free_player L4, 0
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
    free_effect 3
    free_sprite 0
    nameplate_destroy
    switch op_401a() {
        case 2, 1, 2, 8
        op_304d L1, L2
        break 2
    }
    op_304c
}""")
    return "\n".join(lines) + "\n"


def shoot_block_act_script(force_block_success=False):
    cuts = SHARED_CUTS + SB_CUTS
    if force_block_success:
        sb_outcome_block = """    op_3070 "ブロック 成功"
    load_sprite 1, "mbv_c004\""""
    else:
        sb_outcome_block = """    if eq(op_4119(), 1) {
        op_3070 "ブロック シュートをパワーダウン"
        load_sprite 1, "mbv_c002"
    }
    else 1
    if eq(op_4119(), 2) {
        op_3070 "ブロック 成功"
        load_sprite 1, "mbv_c004"
    }"""
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(2, 0)
    set &L2, op_408b(L1, {SLOT}, 0)
    set &L3, op_408b(L1, {SLOT}, 1)
    set &L5, op_4012(2)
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
    load_ball 0, 0
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    load_effect 1, 1
    set_effect_pos 1, 0.0, 0.0, 0.0
    load_effect 2, 2
    set_effect_pos 2, 0.0, 0.0, 0.0
    load_effect 3, 3
    set_effect_pos 3, 0.0, 0.0, 0.0
    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 360, 135
    show_sprite 0, 1
    op_3087 0, 50, 0
{sb_outcome_block}
    set_sprite_pos 1, 256, 157
    show_sprite 1, 1
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L5
    nameplate_show 1
    setup_end &
    set &L4, sub(op_4005("06_cm_1"), 14)
    fade_in 1 &"""]

    for nn, start, _ in cuts:
        base, suf = nn[:2], nn[2:]
        body = [
            f'            play_player_clip L1, 0, "{base}_df_s0{suf}" &',
            f'            play_player_clip L2, 0, "{base}_df_s1{suf}" &',
            f'            play_player_clip L3, 0, "{base}_df_s2{suf}" &',
            f'            play_ball_clip 0, "{base}_bl{suf}" &',
            f'            play_effect_clip 1, "{base}_ef{suf}", 2 &',
            f'            play_effect_clip 2, "{base}_ef{suf}", 2 &',
            f'            play_effect_clip 3, "{base}_ef{suf}", 2 &',
            f'            op_3048 "{base}_cm{suf}" &',
        ]
        if nn == "00":
            body.append("            op_3081 0, 0 &")
        elif nn == "04":
            body += [
                "            op_3083 L1, 0, 0 &",
                "            op_3083 L2, 0, 0 &",
                "            op_3083 L3, 0, 0 &",
            ]
        elif nn == "05_1":
            body.append("            op_3081 0, 1 &")
        ev = _cue_events(nn, start, SB_CUES, sb=True)
        if nn == "02":
            ev.append((8, "move_sprite 0, 128, 135, 20"))
        if nn == "03":
            ev.append((max(0, round((T_STOMP_HIT * KF - start) / SPEED)), "op_3077 1 &"))
        if nn == "05_1":
            ev.append((36, "move_sprite 1, 48, 157, 10"))
        if nn == "06_1":
            ev.append((38, "move_sprite 0, -104, 135, 20"))
            ev.append((38, "move_sprite 1, -160, 157, 20"))
        extras = _format_at_frames(ev)
        if nn == "06_1":
            extras += "        at_frame L4 {\n            fade_out 1\n        }\n"
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extras + "    }")

    lines.append("""    free_player L1, 0
    free_player L2, 0
    free_player L3, 0
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
    free_effect 3
    free_sprite 0
    free_sprite 1
    nameplate_destroy
    if eq(op_4119(), 2) {
        op_4060 L1
    }
    op_304c
}""")
    return "\n".join(lines) + "\n"


def save_scripts(preview_sb=False):
    store = Store()
    primary = shoot_block_act_script(force_block_success=True) if preview_sb else block_act_script()
    for code, text in ((ACT, primary), (BLOCK_ACT, shoot_block_act_script())):
        if code in store.codes():
            store.save(code, text)
        else:
            store.create(code, text)


# ---------------------------------------------------------------- name banner & list plate (with Shoot Block B mark)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
# (glyphs, source hissatsu, banner x-range, plate x-range):
# 208 ザ・ギャラクシー, 132 ハリケーンアロー, 243 オーディンソード
LETTERS = [
    ("ザ・ギャ", 208, (6, 77),  (9, 39)),
    ("リ",      132, (27, 41), (19, 26)),
    ("ソ",      243, (97, 114), (49, 57)),
    ("ン",      132, (81, 99), (44, 52)),
]
BANNER_GAPS = [2, 2, 2]
PLATE_GAPS = [1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols)
                     for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols)
                    for _, src, _, cols in LETTERS]

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c208.png", banner_glyphs, BANNER_GAPS)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c208.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])

    # Shoot Block superscript 'B' mark (index 5 on The Wall mbd_c00000120.png / mbd_c00000145.png)
    sb_mark = kit.cut_glyph(PLATES / "mbd_c00000120.png", {kit.PLATE_MARK}, 0, 112)
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000120.png",
                  plate_glyphs, PLATE_GAPS, mark=sb_mark)

    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = (text.replace(previous, previous + entry) if previous in text
                else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry))
        meson.write_text(text)


# ---------------------------------------------------------------- hissatsu entry & Kabeyama assignment

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[382]  # メガウォール (multi-player Block + Shoot Block template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 6,         # Block / Defense
        "element": 4,          # 山 (Earth)
        "tpCost": 62,
        "power": 110,
        "conditionIdx": 0,     # No restrictions!
        "partnerCount": 2,     # 3 players total
        "partner1Param": 23,   # Any teammate (max TP >= 1)
        "partner1Value": 1,
        "partner2Param": 23,   # Any teammate (max TP >= 1)
        "partner2Value": 1,
        "flags": 2,            # Shoot Block (block move)
        "growthType": 203,     # 真 growth (like The Mountain)
        "actCode": ACT,
        "actCodeAlt": BLOCK_ACT,
    })
    commands[SLOT] = entry

    kabeyama = next(p for p in doc["players"] if p.get("unitNo") == KABEYAMA)
    index = next((i for i in range(4) if kabeyama[f"learn{i}Command"] in (REPLACED, SLOT)), None)
    if index is None:
        raise ValueError("Kabeyama no longer has expected slot to replace")
    kabeyama[f"learn{index}Command"] = SLOT
    kabeyama[f"learn{index}Level"] = 1
    if kabeyama["tpLv1"] < 99:
        kabeyama["tpLv1"] = 99
    if kabeyama["tpLv99"] < 140:
        kabeyama["tpLv99"] = 140
    return game.save(doc)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    parser.add_argument("--preview-sb", action="store_true", help="temporarily point act 109930 at the Shoot Block script for capture")
    args = parser.parse_args()
    if args.preview_sb:
        save_scripts(preview_sb=True)
        print(f"preview-sb: wrote Shoot Block script to act {ACT}")
        return
    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    written = add_hissatsu()
    build_name_images()
    install_composite_cue_bank(SOUND_BANK, SOUND_SPECS)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT} / {BLOCK_ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
