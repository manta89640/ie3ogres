#!/usr/bin/env python3
"""Generate The Garrison, a three-player Earth Block and Shoot Block (TP 62).
Run with --dry-run for animation packs only, or run without arguments and then make mod."""

import argparse
import math

import hissatsu_kit as kit
import the_garrison_art as art
import wall_sfx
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

# Shared opening: 3 energized angled portraits (0.33s each) -> Wide Stomp -> Single Fortress Rise
T_PORTRAIT_L_END = 10 / KF
T_PORTRAIT_R_END = 20 / KF
T_PORTRAIT_C_END = 31 / KF
T_STOMP_PEAK = 41 / KF
T_STOMP_HIT = 46 / KF
T_CUT_RISE_START = 59 / KF
T_RISE_START = 61 / KF
T_RISE_PEAK = 83 / KF
T_RISE_SETTLE = 89 / KF

# Normal Block: Cut 05 attacker crashes into ALREADY-RISEN fortress (no double ascent!) + Cut 06 crisp 0.80s hero sweep
T_CUT5_START = 93 / KF
T_BLOCK_KNOCK = 105 / KF
T_BLOCK_LAND = 120 / KF
T_CUT6_START = 131 / KF
T_BLOCK_END = 155 / KF

# Shoot Block branch local seconds (starts after BLOCK_FRAMES)
T_SB_HIT = 20 / KF
T_SB_CUT6 = 38 / KF
T_SB_END = 65 / KF

SHARED_CUTS = [
    ("00", 0, k(T_PORTRAIT_L_END) - 1),                   # Left partner energized portrait
    ("01", k(T_PORTRAIT_L_END), k(T_PORTRAIT_R_END) - 1), # Right partner energized portrait
    ("02", k(T_PORTRAIT_R_END), k(T_PORTRAIT_C_END) - 1), # Center user energized portrait
    ("03", k(T_PORTRAIT_C_END), k(T_CUT_RISE_START) - 1), # Wide stomp + horizontal arm cross
    ("04", k(T_CUT_RISE_START), k(T_CUT5_START) - 1),     # Single dramatic castle rise!
]
BLOCK_CUTS = [
    ("05", k(T_CUT5_START), k(T_CUT6_START) - 1),         # Enemy crashes into the already-risen fortress!
    ("06", k(T_CUT6_START), k(T_BLOCK_END)),              # Crisp 0.80 s sweeping monumental hero hold!
]
BLOCK_FRAMES = BLOCK_CUTS[-1][2] + 1

SB_BASE = BLOCK_FRAMES + (BLOCK_FRAMES % 2)  # even-aligned for step=2 VFX with zero frame rounding lag!
SB_HIT_FRAME = SB_BASE + k(T_SB_HIT)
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
    Rises ONCE in Cut 04 and stays firmly risen through Cuts 05 & 06 (zero duplicate ascent!)."""
    if t <= T_RISE_PEAK:
        rise = ease_out(span(t, T_RISE_START, T_RISE_PEAK), 1.85)
        return lerp(-126.0, RISE_OVERSHOOT, rise)
    if t < T_RISE_SETTLE:
        return RISE_OVERSHOOT * (1.0 - smooth(span(t, T_RISE_PEAK, T_RISE_SETTLE)))
    if T_BLOCK_KNOCK <= t <= T_BLOCK_KNOCK + 0.22:
        return -1.4 * pulse(t, T_BLOCK_KNOCK + 0.04, 0.03, 0.16)
    return 0.0


def castle_transform(f):
    """Return (pos, visible) of the castle at unified frame f."""
    if f < SB_BASE:
        t = f / KF
        y = castle_y_at_time(t)
        if t < T_RISE_START - 0.02:
            return [0.0, -132.0, 0.0], False
        vib = 0.0
        if T_RISE_START <= t <= T_RISE_SETTLE + 0.10:
            vib = 0.95 * (1.0 - smooth(span(t, T_RISE_PEAK, T_RISE_SETTLE + 0.10)))
        elif T_BLOCK_KNOCK <= t <= T_BLOCK_KNOCK + 0.30:
            vib = 1.15 * (1.0 - smooth(span(t, T_BLOCK_KNOCK, T_BLOCK_KNOCK + 0.30)))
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
        # Cut 00: Left partner brisk angled bust snap
        u = ease_out(span(f / KF, 0.0, T_PORTRAIT_L_END), 1.6)
        lx = -art.TOWER_X
        eye = lerp3([lx + 15.0, 16.8, CASTLE_Z_USER + 26.5], [lx + 9.5, 18.8, CASTLE_Z_USER + 17.5], u)
        look = [lx, 18.8, CASTLE_Z_USER]
        return eye, look

    if f < k(T_PORTRAIT_R_END):
        # Cut 01: Right partner mirrored brisk angled bust snap
        u = ease_out(span(f / KF, T_PORTRAIT_L_END, T_PORTRAIT_R_END), 1.6)
        rx = art.TOWER_X
        eye = lerp3([rx - 15.0, 16.8, CASTLE_Z_USER + 26.5], [rx - 9.5, 18.8, CASTLE_Z_USER + 17.5], u)
        look = [rx, 18.8, CASTLE_Z_USER]
        return eye, look

    if f < k(T_PORTRAIT_C_END):
        # Cut 02: Center / main user heroic low-angle 3/4 push-in
        u = ease_out(span(f / KF, T_PORTRAIT_R_END, T_PORTRAIT_C_END), 1.6)
        eye = lerp3([12.5, 14.2, CASTLE_Z_USER + 31.0], [7.5, 17.4, CASTLE_Z_USER + 20.5], u)
        look = [0.0, 19.6, CASTLE_Z_USER]
        return eye, look

    if f < k(T_CUT_RISE_START):
        # Cut 03: Bold wide low-angle side-3/4 framing all 3 defenders as the outer 2 stomp hard & cross arms
        t = f / KF
        u = smooth(span(t, T_PORTRAIT_C_END, T_CUT_RISE_START))
        eye = lerp3([-52.0, 10.5, 106.0], [-36.0, 12.5, 122.0], u)
        look = lerp3([0.0, 14.5, CASTLE_Z_USER], [0.0, 14.0, CASTLE_Z_USER], u)
        ed, ld = kit.shake_dual(f, k(T_STOMP_HIT), 4.2, 2.2, decay=3.0, length=10)
        return add3(eye, ed), add3(look, ld)

    if f < k(T_CUT5_START):
        # Cut 04: Bold opposite-side crane tracking the 3 defenders straight up as the castle erupts ONCE!
        t = f / KF
        y_top = max(0.0, castle_y_at_time(t) + art.ARCH_Y_CREST)
        u_pan = span(t, T_CUT_RISE_START, T_CUT5_START)
        u_climb = smooth(span(t, T_RISE_START, T_RISE_SETTLE))
        eye = [
            lerp(56.0, 26.0, u_pan),
            y_top + lerp(8.0, -8.0, u_climb) + lerp(0.0, 6.0, u_pan),
            lerp(116.0, 168.0, u_pan),
        ]
        look = [
            0.0,
            y_top + lerp(14.0, 10.0, u_climb),
            CASTLE_Z_USER,
        ]
        if T_RISE_START <= t <= T_RISE_PEAK + 0.14:
            amp = 2.6 * (1.0 - 0.30 * span(t, T_RISE_START, T_RISE_PEAK))
            eye = add3(eye, [amp * math.sin(f * 11.3), amp * 0.85 * math.cos(f * 9.1), 0.0])
            look = add3(look, [amp * 0.50 * math.cos(f * 8.3), amp * 0.50 * math.sin(f * 10.7), 0.0])
        ed, ld = kit.shake_dual(f, k(T_RISE_PEAK), 4.2, 2.1, decay=3.0, length=10)
        return add3(eye, ed), add3(look, ld)

    if f < k(T_CUT6_START):
        # Cut 05 (Normal Block): Bold ground-level opposite-3/4 shot — enemy slams into the ALREADY-RISEN fortress!
        t = f / KF
        u = span(t, T_CUT5_START, T_CUT6_START)
        eye = lerp3([-44.0, 10.5, 118.0], [-56.0, 18.5, 148.0], u)
        look = lerp3([0.0, 14.0, 56.0], [4.0, 24.0, 52.0], u)
        ed1, ld1 = kit.shake_dual(f, k(T_BLOCK_KNOCK), 4.6, 2.5, decay=3.0, length=11)
        ed2, ld2 = kit.shake_dual(f, k(T_BLOCK_LAND), 2.8, 1.5, decay=2.4, length=8)
        return add3(add3(eye, ed1), ed2), add3(add3(look, ld1), ld2)

    if f < SB_BASE:
        # Cut 06 (Normal Block Finale): Brisk 0.80 s sweeping monumental hero pull-out (high eSpd4 throughout!)
        t = f / KF
        u = ease_out(span(t, T_CUT6_START, T_BLOCK_END), 1.45)
        eye = lerp3([44.0, 16.0, 206.0], [8.0, 28.0, 258.0], u)
        look = lerp3([0.0, 52.0, 14.0], [0.0, 68.0, -4.0], u)
        return eye, look

    if f < SB_BASE + k(T_SB_CUT6):
        # Cut 05_1 (Shoot Block): Whip-track behind incoming shot as it rockets into the center of the castle wall!
        t_sb = (f - SB_BASE) / KF
        if t_sb < T_SB_HIT:
            u = ease_in(span(t_sb, 0.0, T_SB_HIT), 1.35)
            eye = lerp3([-26.0, 44.0, 340.0], [-36.0, 38.0, 128.0], u)
            look = lerp3([0.0, 52.0, 225.0], shot_contact(f), u)
        else:
            u = ease_out(span(t_sb, T_SB_HIT, T_SB_CUT6), 1.8)
            eye = lerp3([-36.0, 38.0, 128.0], [-18.0, 44.0, 162.0], u)
            look = shot_contact(f)
            ed, ld = kit.shake_dual(f, SB_BASE + k(T_SB_HIT), 5.4, 2.6, decay=3.8, length=14)
            eye, look = add3(eye, ed), add3(look, ld)
        return eye, look

    # Cut 06_1 (Shoot Block Finale): Square-on monumental front hero sweep — ball spinning furiously!
    t_sb = (f - SB_BASE) / KF
    u = span(t_sb, T_SB_CUT6, T_SB_END)
    eye = lerp3([18.0, 42.0, 268.0], [-6.0, 52.0, 228.0], u)
    look = [0.0, 70.0, 0.0]
    rumble = 0.95
    eye = add3(eye, [rumble * math.sin(f * 17.3), rumble * 0.7 * math.cos(f * 14.1), 0.0])
    return eye, look


def roll_degrees(f):
    t = f / KF
    if f < k(T_PORTRAIT_L_END):
        return lerp(-10.5, -14.5, span(t, 0.0, T_PORTRAIT_L_END))
    if f < k(T_PORTRAIT_R_END):
        return lerp(10.5, 14.5, span(t, T_PORTRAIT_L_END, T_PORTRAIT_R_END))
    if f < k(T_PORTRAIT_C_END):
        return lerp(-8.5, -12.5, span(t, T_PORTRAIT_R_END, T_PORTRAIT_C_END))
    if f < k(T_CUT_RISE_START):
        return lerp(10.0, 15.0, smooth(span(t, T_PORTRAIT_C_END, T_STOMP_HIT))) + 3.0 * pulse(t, T_STOMP_HIT, 0.04, 0.16)
    if f < k(T_CUT5_START):
        return lerp(-15.5, -8.5, smooth(span(t, T_CUT_RISE_START, T_CUT5_START)))
    if f < k(T_CUT6_START):
        return lerp(11.0, 16.5, smooth(span(t, T_CUT5_START, T_BLOCK_KNOCK + 0.04))) - 6.0 * smooth(span(t, T_BLOCK_KNOCK + 0.10, T_CUT6_START))
    if f < SB_BASE:
        return lerp(-13.5, -5.5, smooth(span(t, T_CUT6_START, T_BLOCK_END)))
    t_sb = (f - SB_BASE) / KF
    if t_sb < T_SB_CUT6:
        return lerp(11.0, 16.5, smooth(span(t_sb, 0.0, T_SB_HIT)))
    return lerp(-12.0, -5.0, smooth(span(t_sb, T_SB_CUT6, T_SB_END)))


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
                z = lerp(76.0, 34.0, u)
                bounce = abs(math.sin(u * math.pi * 2.5)) * 2.4
                pos.append([1.2 * math.sin(u * 8.0), BALL_RADIUS + bounce, z])
                spin_x -= 640.0 / KF
                rot.append(author.euler([spin_x % 360.0, 0.0, 0.0]))
                scl.append(kit.ball_impact_scale(t, T_BLOCK_KNOCK + 0.01, squash=1.62, stretch=1.42, hold=0.12, launch_dur=0.20, axis="z"))
            else:
                u = span(t, T_BLOCK_KNOCK, T_BLOCK_END)
                z = lerp(34.0, 74.0, ease_out(u, 2.2))
                x = lerp(1.0, 30.0, ease_out(u, 2.0))
                if u < 0.42:
                    by = BALL_RADIUS + 15.0 * math.sin((u / 0.42) * math.pi)
                elif u < 0.72:
                    by = BALL_RADIUS + 4.8 * math.sin(((u - 0.42) / 0.30) * math.pi)
                else:
                    by = BALL_RADIUS + 1.4 * math.sin(((u - 0.72) / 0.28) * math.pi)
                pos.append([x, by, z])
                spin_x += 720.0 * (1.0 - 0.55 * u) / KF
                rot.append(author.euler([spin_x % 360.0, 0.0, 0.0]))
                scl.append(kit.ball_impact_scale(t, T_BLOCK_KNOCK + 0.01, squash=1.62, stretch=1.42, hold=0.12, launch_dur=0.20, axis="z"))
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

def arm(side, down, forward, elbow=20, roll=0, forearm_roll=0):
    """Shoulder lowered `down` deg from T-pose, swung `forward`, elbow bent forward."""
    s = 1 if side == "R" else -1
    return {
        f"arm1{side}": [roll, s * forward, s * down],
        f"arm2{side}": [forearm_roll, s * elbow, 0],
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


def defender_finish(guard, brace, recover, draw, lock, settle, delay=0):
    keys = []
    for base, hit, wide, tempo in (
        (0, T_BLOCK_KNOCK, T_CUT6_START, 0.48),
        (SB_BASE, T_SB_HIT, T_SB_CUT6, 0.45),
    ):
        if base:
            keys.append((base, guard))
        keys.extend([
            (base + k(hit - 0.10), guard),
            (base + k(hit + 0.06 + delay * 0.2), brace),
            (base + k(wide + delay * 0.3), recover),
            (base + k(wide + delay * 0.3 + 0.30 * tempo), draw),
            (base + k(wide + delay * 0.3 + 0.65 * tempo), lock),
            (base + k(wide + delay * 0.3 + 1.25 * tempo), settle),
            ((TOTAL_FRAMES if base else BLOCK_FRAMES) - 1, settle),
        ])
    return keys


def main_defender_track(body_nodes):
    """Energized portrait snap, pull the arch out of the ground, then brace atop the risen fortress."""
    frames = TOTAL_FRAMES
    rig = body_rig(body_nodes)
    joints = make_empty_joints(body_nodes, frames)

    def pose(waist, chest, gaze, reach):
        return {
            "waist": [waist, 0, 0], "chest": [chest, 0, 0], "head": [gaze - waist - chest, 0, 0],
            **arms(reach, reach),
        }

    ready = pose(8, 6, 0, (66, 12, 34))
    snap_in = pose(-6, -10, 4, (36, -18, 56))
    poised = pose(-2, -5, 4, (52, -6, 22))
    crouch = pose(16, 20, 6, (72, 14, 68, -50, -110))
    pull = pose(3, 3, 6, (48, 30, 82, -55, -100))
    press = pose(-3, -3, 6, (8, 28, 78, -66, -100))
    raised = pose(-4, -8, 8, (-54, 12, 14, -84, -90))
    stretch = pose(-2, -5, 10, (-68, 9, 10, -82, -86))
    sweep = pose(3, 4, 11, (-12, 10, 26, -58, -54))
    catch_weight = pose(16, 15, 12, (46, -14, 52, -32))
    guard = pose(5, 3, 12, (55, -8, 42, -26))
    brace = pose(14, 12, 12, (36, 18, 66, -28))
    recover = pose(7, 6, 12, (41, 4, 32))
    draw = pose(1, -2, 12, (12, -16, 60, -28))
    lock = pose(8, 7, 12, (65, -15, 25, -20))
    settle = pose(-1, -4, 12, (48, -6, 36))

    crouch_frame = k(T_STOMP_HIT + 0.20)
    lift_frame = k(T_RISE_START - 0.04)
    pull_frame = k(T_RISE_START + 0.10)
    press_frame = k(T_RISE_START + 0.24)
    keys = [
        (0, ready),
        (k(T_PORTRAIT_L_END), snap_in),
        (k(T_PORTRAIT_R_END), ready),
        (k(T_PORTRAIT_R_END + 0.14), snap_in),
        (k(T_PORTRAIT_C_END), poised),
        (k(T_STOMP_PEAK), ready),
        (k(T_STOMP_HIT), poised),
        (crouch_frame, crouch),
        (lift_frame, crouch),
        (pull_frame, pull),
        (press_frame, press),
        (k(T_RISE_START + 0.45), raised),
        (k(T_RISE_PEAK - 0.06), stretch),
        (k(T_RISE_PEAK + 0.08), sweep),
        (k(T_RISE_SETTLE + 0.04), catch_weight),
        (k(T_CUT5_START) - 1, guard),
        *defender_finish(guard, brace, recover, draw, lock, settle),
    ]
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keys], frames) for name in ready}
    for f in range(frames):
        t = f / KF
        euler["chest"][f] = add3(euler["chest"][f], [-2.5 * math.sin(t * 5.2), 0.0, 0.0])
    apply_eulers(joints, body_nodes, euler)

    squat = author.track([
        (k(T_STOMP_HIT), 0.0), (crouch_frame, 1.0), (lift_frame, 1.0),
        (pull_frame, 0.35), (press_frame, 0.0),
    ], frames)
    stance_x = rig["hip"] + 1.45 * rig["scale"]
    for f in range(frames):
        joints["root"]["t"][f] = defender_position(f, 0.0, art.ARCH_Y_CREST)
        joints["root"]["r"][f] = IDENTITY
        t = f / KF if f < SB_BASE else (f - SB_BASE) / KF
        impact = t - (T_BLOCK_KNOCK if f < SB_BASE else T_SB_HIT)
        landing = pulse(f / KF, T_RISE_SETTLE + 0.04, 0.16, 0.28)
        dip = -2.8 * squat[f] - 2.6 * landing - 2.2 * pulse(impact, 0.06, 0.12, 0.36)
        joints["waist"]["t"][f] = [
            0.0, joints["waist"]["t"][f][1] + (dip - 0.5) * rig["scale"],
            -(1.5 * squat[f] + 1.2 * landing) * rig["scale"],
        ]
        kit.place_foot(joints, "L", f, [stance_x, 1.45, 0.4])
        kit.place_foot(joints, "R", f, [-stance_x, 1.45, -0.4])

    def wind(f):
        if f < SB_BASE:
            t = f / KF
            return 0.40 + 0.85 * pulse(t, T_RISE_START + 0.40, 0.35, 0.65) + 0.45 * pulse(t, T_BLOCK_KNOCK + 0.05, 0.08, 0.35)
        return 0.55 + 0.55 * pulse((f - SB_BASE) / KF, T_SB_HIT + 0.1, 0.1, 0.7)

    add_wind_hair(joints, body_nodes, frames, wind)
    return joints


def partner_defender_track(body_nodes, side):
    """Energized portrait arm-cross snap -> twin stomp -> active arm-brace ride -> fortress hold."""
    frames = TOTAL_FRAMES
    rig = body_rig(body_nodes)
    joints = make_empty_joints(body_nodes, frames)

    stomp_leg = "R" if side < 0 else "L"
    plant_leg = "L" if side < 0 else "R"

    PORTRAIT_OPEN = {
        "waist": [10, -side * 16, side * 5], "chest": [8, -side * 16, side * 4], "head": [-4, -side * 20, 0],
        **arms((44, 6, 30), (44, 6, 30)),
    }
    PORTRAIT_SNAP = {
        "waist": [-4, side * 8, -side * 4], "chest": [-4, side * 10, -side * 3], "head": [2, -side * 6, 0],
        **arms((68, 36, 78), (68, 36, 78)),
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
        "waist": [24, side * 10, side * 6], "chest": [16, -side * 8, side * 4], "head": [6, 0, 0],
        **arms((40, -24, 28), (40, -24, 28)),
    }

    def stance(pitch, turn, lean, gaze, outer=None, inner=None):
        if outer is None:
            reach = arms((75, 45, 95, 75), (80, 40, 90, 75))
        else:
            reach = arms(inner, outer) if side < 0 else arms(outer, inner)
        return {
            "waist": [pitch * 0.45, -side * turn * 0.4, side * lean],
            "chest": [pitch * 0.55, -side * turn * 0.6, 0],
            "head": [gaze - pitch, side * (turn - 14), -side * lean * 0.7],
            **reach,
        }

    crossed = stance(-11, 2, 0, -14)
    ride = stance(12, 16, 6, 2, (58, 28, 72, 42), (62, 34, 80, 48))
    climb = stance(-6, 22, 6, 6, (44, 18, 56, 24), (50, 26, 66, 30))
    balance = stance(6, 10, -9, 12, (66, 40, 88, 62), (70, 38, 86, 60))
    land = stance(28, 18, 9, 14, (54, 16, 58, 18), (58, 28, 72, 36))
    guard = stance(8, 28, 3, 15, (68, 42, 92, 68), (74, 38, 88, 68))
    brace = stance(22, 16, -5, 19, (32, 6, 37), (38, 32, 79, -26))
    recover = stance(12, 24, 6, 16, (50, -12, 35), (55, 14, 45))
    draw = stance(2, 10, -3, 10, (22, 18, 54, 12), (42, 34, 68, 35))
    lock = stance(8, 20, 2, 18, (64, 38, 86, 62), (68, 36, 84, 62))
    settle = stance(-3, 12, 0, 10, (52, 22, 64, 38), (58, 24, 66, 40))
    delay = 0.05 if side < 0 else 0.14
    landing_time = T_RISE_SETTLE + delay * 0.4

    keys = [
        (0, PORTRAIT_OPEN),
        (k(T_PORTRAIT_L_END * 0.55), PORTRAIT_SNAP),
        (k(T_PORTRAIT_L_END), PORTRAIT_OPEN),
        (k(T_PORTRAIT_L_END + (T_PORTRAIT_R_END - T_PORTRAIT_L_END) * 0.55), PORTRAIT_SNAP),
        (k(T_PORTRAIT_R_END), PORTRAIT_OPEN),
        (k(T_PORTRAIT_C_END), READY),
        (k(T_STOMP_PEAK), STOMP_UP),
        (k(T_STOMP_HIT - 0.03), STOMP_UP),
        (k(T_STOMP_HIT), STOMP_SLAM),
        (k(T_STOMP_HIT + 0.12), STOMP_SLAM),
        (k(T_STOMP_HIT + 0.34), crossed),
        (k(T_CUT_RISE_START), crossed),
        (k(T_RISE_START + 0.10), ride),
        (k(T_RISE_START + 0.36 + delay), climb),
        (k(T_RISE_PEAK - 0.10 + delay * 0.5), balance),
        (k(landing_time), land),
        (k(T_CUT5_START) - 1, guard),
        *defender_finish(guard, brace, recover, draw, lock, settle, delay),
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
            dip += 0.8 * pulse(t, T_STOMP_PEAK, 0.16, 0.12)
            dip -= 3.2 * pulse(t, T_STOMP_HIT + 0.03, 0.05, 0.22)
            dip -= 1.4 * pulse(t, T_RISE_START + 0.10, 0.07, 0.14)
            dip -= 2.3 * pulse(t, landing_time, 0.18, 0.32)
            impact = t - T_BLOCK_KNOCK
        else:
            impact = (f - SB_BASE) / KF - T_SB_HIT
        dip -= 1.8 * pulse(impact, 0.05 + delay * 0.2, 0.10, 0.32)
        joints["waist"]["t"][f] = [0.0, joints["waist"]["t"][f][1] + dip * rig["scale"], 0.0]

        stomp_sign = -1 if stomp_leg == "R" else 1
        plant_sign = -stomp_sign
        if k(T_PORTRAIT_C_END) <= f < k(T_STOMP_HIT + 0.34):
            t = f / KF
            if t < T_STOMP_HIT:
                lift = ease_out(span(t, T_PORTRAIT_C_END + 0.04, T_STOMP_PEAK), 1.8) * (
                    1.0 - ease_in(span(t, T_STOMP_PEAK + 0.03, T_STOMP_HIT), 2.4)
                )
                stomp_pos = [
                    stomp_sign * (hip_x + 2.4 * rig["scale"] * span(t, T_PORTRAIT_C_END + 0.05, T_STOMP_HIT)),
                    1.45 + 9.2 * rig["scale"] * lift,
                    1.8 * rig["scale"] * lift,
                ]
            else:
                settle_s = smooth(span(t, T_STOMP_HIT + 0.12, T_STOMP_HIT + 0.34))
                stomp_pos = [
                    stomp_sign * lerp(hip_x + 2.4 * rig["scale"], hip_x, settle_s),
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
            return 0.40 + 0.85 * pulse(t, T_RISE_START + 0.40, 0.35, 0.65) + 0.45 * pulse(t, T_BLOCK_KNOCK + 0.05, 0.08, 0.35)
        return 0.50 + 0.55 * pulse((f - SB_BASE) / KF, T_SB_HIT + 0.1, 0.1, 0.7)

    add_wind_hair(joints, body_nodes, frames, wind)
    return joints


def enemy_attacker_track(body_nodes):
    """Enemy Attacker: active sprint approach -> slams into risen fortress -> airborne crash with hair physics -> dazed twitch."""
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
    FALLEN_RECOIL = {
        "waist": [-54, 6, -2], "chest": [26, 6, -2], "head": [8, 10, 4],
        **arms((34, -22, 34), (48, 34, 66)),
    }
    FALLEN_SETTLE = {
        "waist": [-62, 12, -4], "chest": [14, -6, 4], "head": [20, -10, -2],
        **arms((46, -36, 20), (60, 22, 50)),
    }

    keys = [
        (0, RUN),
        (k(T_CUT5_START), RUN),
        (k(T_BLOCK_KNOCK - 0.04), RUN),
        (k(T_BLOCK_KNOCK + 0.07), SHOCK),
        (k((T_BLOCK_KNOCK + T_BLOCK_LAND) * 0.5), AIR_TUMBLE),
        (k(T_BLOCK_LAND), FALLEN),
        (k(T_CUT6_START + 0.28), FALLEN_RECOIL),
        (frames - 1, FALLEN_SETTLE),
    ]
    euler = {name: kit.pose_track([(f, p[name]) for f, p in keys], frames) for name in RUN}
    for f in range(k(T_BLOCK_KNOCK)):
        t = f / KF
        phase = t * 15.0
        pump = 46.0 * math.sin(phase)
        euler["arm1L"][f] = add3(euler["arm1L"][f], [0, pump, 0])
        euler["arm1R"][f] = add3(euler["arm1R"][f], [0, pump, 0])
        euler["waist"][f] = add3(euler["waist"][f], [0, 10.0 * math.sin(phase), 0])
    apply_eulers(joints, body_nodes, euler)

    hip_x = rig["hip"] + 0.9 * rig["scale"]
    for f in range(frames):
        t = f / KF
        if t < T_CUT5_START:
            phase = t * 15.0
            bob = -1.2 * abs(math.sin(phase))
            joints["root"]["t"][f] = [0.0, -150.0, 120.0 - 10.0 * t]
            joints["root"]["r"][f] = kit.yaw(180.0)
            joints["waist"]["t"][f] = [0.0, joints["waist"]["t"][f][1] + (bob - 1.0) * rig["scale"], 0.0]
            sL = math.sin(phase)
            sR = -sL
            kit.place_foot(joints, "L", f, [hip_x, 1.45 + max(0.0, sL) * 4.5 * rig["scale"], sL * 5.2 * rig["scale"]])
            kit.place_foot(joints, "R", f, [-hip_x, 1.45 + max(0.0, sR) * 4.5 * rig["scale"], sR * 5.2 * rig["scale"]])
            continue

        if t < T_BLOCK_KNOCK:
            u = span(t, T_CUT5_START, T_BLOCK_KNOCK)
            z = lerp(80.0, 42.0, u)
            phase = t * 15.0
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
            z = lerp(42.0, 82.0, ease_out(u, 1.45))
            x = lerp(0.0, 5.5, u)
            arc_y = 13.0 * math.sin(u * math.pi)
            joints["root"]["t"][f] = [x, arc_y, z]
            joints["root"]["r"][f] = kit.yaw(180.0 + 18.0 * u)
            joints["waist"]["t"][f] = [0.0, joints["waist"]["t"][f][1] * lerp(1.0, 0.42, u), 0.0]
            kit.place_foot(joints, "L", f, [hip_x + 1.8, 3.0 + 3.5 * math.sin(u * math.pi), 6.5 * rig["scale"]])
            kit.place_foot(joints, "R", f, [-hip_x - 1.2, 2.2 + 2.0 * math.sin(u * math.pi), 5.0 * rig["scale"]])
        else:
            u = span(t, T_BLOCK_LAND, T_BLOCK_END)
            z = lerp(82.0, 91.0, ease_out(u, 2.0))
            x = lerp(5.5, 7.2, ease_out(u, 1.8))
            bounce_y = 1.8 * math.sin(span(t, T_BLOCK_LAND, T_BLOCK_LAND + 0.16) * math.pi) if t < T_BLOCK_LAND + 0.16 else 0.0
            joints["root"]["t"][f] = [x, bounce_y, z]
            joints["root"]["r"][f] = kit.yaw(198.0 + 6.0 * ease_out(u, 2.0))
            joints["waist"]["t"][f] = [0.0, (3.4 + 0.35 * math.sin((t - T_BLOCK_LAND) * 8.0)) * rig["scale"], 0.0]
            kit.place_foot(joints, "L", f, [hip_x + 2.2 * rig["scale"], 1.8, 9.5 * rig["scale"]])
            kit.place_foot(joints, "R", f, [-hip_x - 0.8 * rig["scale"], 1.8, 7.8 * rig["scale"]])

    def attacker_hair(f):
        t = f / KF
        if t < T_BLOCK_KNOCK:
            return 0.55
        return 0.45 + 1.45 * pulse(t, T_BLOCK_KNOCK + 0.05, 0.06, 0.35) + 1.15 * pulse(t, T_BLOCK_LAND + 0.04, 0.06, 0.28)

    add_wind_hair(joints, body_nodes, frames, attacker_hair)
    return joints


def player_motion(body_nodes):
    """Sample all cuts smoothly at full or half rate so no actor is a frozen 1-kf statue."""
    actors = [
        ("df_s0", main_defender_track(body_nodes), "02"),
        ("df_s1", partner_defender_track(body_nodes, -1), "00"),
        ("df_s2", partner_defender_track(body_nodes, 1), "01"),
        ("at_s0", enemy_attacker_track(body_nodes), None),
    ]
    clips = []
    samples = []
    for role, track, portrait in actors:
        attacker = role == "at_s0"
        for cut, start, end in (SHARED_CUTS + BLOCK_CUTS if attacker else ALL_CUTS):
            span_frames = end - start
            if cut in ("00", "01", "02", "03", "05"):
                steps = span_frames
            else:
                steps = max(6, round(span_frames / 2))
            first = len(samples)
            samples.extend((track, start + round(i * span_frames / steps)) for i in range(steps + 1))
            clips.append((f"{cut[:2]}_{role}{cut[2:]}", first, first + steps, SPEED * steps / span_frames))

    joints = [
        {channel: [track[node["name"]][channel][frame] for track, frame in samples] for channel in ("t", "r")}
        for node in body_nodes
    ]
    return author.build_ctb(clips), author.build_nsbca("pcm", len(samples), joints)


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
        pcm_ctb, pcm_nsbca = player_motion(body_nodes)
        fname = f"pcm{ACT}{body_type:02d}.pac"
        kit.write_pac(
            DATA / "model" / "char" / "pcm" / fname,
            [("00.bin", b""), ("01.ctb", pcm_ctb), ("02.nsbca", pcm_nsbca),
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
        # Flat particles need no scale track on the axis perpendicular to their surface.
        hidden = [float(all(v[0][axis] == 0 for poly in polygons for v in poly)) for axis in range(3)]
        self.s = [hidden] * TOTAL_FRAMES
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


def launch_chips(parts, velocities):
    origin = shot_contact(SB_HIT_FRAME)
    for chip, (vx, vy, vz, size) in zip(parts, velocities, strict=True):
        for f in range(SB_HIT_FRAME, SB_CUTS[0][2] + 1):
            t = (f - SB_HIT_FRAME + 1) / KF
            position = add3(origin, [vx * t, vy * t - 95 * t * t, 2 + vz * t])
            rotation = author.euler([vy * 6 * t, vx * 5 * t, vz * 9 * t])
            chip.show(f, position, rotation, [size, size * 0.65, size * 0.82], 31)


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
            # Upturned 3D raw earth/bedrock slabs heave ONCE in Cut 04 and remain wedged through Cuts 05 & 06!
            for slab, (sx0, sz0, yaw_d, tilt_d, scx, scy, scz, dly) in zip(slabs, slab_specs):
                if t >= T_RISE_START + dly:
                    u = ease_out(span(t, T_RISE_START + dly, T_RISE_START + dly + 0.42), 2.4)
                    py = lerp(-16.0, -0.5, u)
                    rot = author.euler([tilt_d * u, yaw_d, 0.0])
                    slab.show(f, [sx0, py, sz0], rot, [scx, scy * (0.4 + 0.6 * u), scz], 31)
            # Boulders erupt ONCE in Cut 04, bounce, and rest permanently around the risen fortress through Cut 06!
            for rock, (bx0, bz0, vx, vy, vz, bsc, dly, wsp) in zip(boulders, boulder_specs):
                age = t - (T_RISE_START + dly)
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

    launch_chips([boulders[i] for i in (1, 2, 3, 5)], [
        (-123, 67, 43, 0.57), (98, 105, 54, 0.46), (-76, -36, 53, 0.36), (142, -20, 31, 0.61),
    ])

    entries.append(write_effect_pac(
        2, "garrison_earth", [crack_l, crack_r, crack_c] + slabs + boulders,
        ["earth_crack", "turf_slab", "stone_chunk"], step=3,
    ))

    # ---- Effect 3: Dust, shockwaves and masonry ----
    gquad = art.build_ground_quad(1.0)
    bquad = art.build_billboard_quad(1.0)

    ring_l = Part("stomp_ring_l", "quake_ring", gquad, 27, max_alpha=28, cull="none")
    ring_r = Part("stomp_ring_r", "quake_ring", gquad, 28, max_alpha=28, cull="none")
    ring_e0 = Part("quake_ring_0", "quake_ring", gquad, 29, max_alpha=28, cull="none")
    ring_e1 = Part("quake_ring_1", "quake_ring", gquad, 30, max_alpha=28, cull="none")
    dusts = [Part(f"dust_{i}", "dust_puff", bquad, 24 + (i % 4), max_alpha=26, cull="none") for i in range(6)]
    fracture = Part("sb_fracture", "earth_crack", bquad, 28, max_alpha=30, cull="none")
    plumes = [Part(f"sb_dust_{i}", "dust_puff", bquad, 29 + i, max_alpha=30, cull="none") for i in range(3)]
    chips = [Part(f"sb_chip_{i}", "stone_chunk", boulder_mesh, 20 + i, max_alpha=31, cull="front")
             for i in range(4)]
    launch_chips(chips, [
        (-47, 121, 26, 0.37), (147, 48, 36, 0.32), (-157, 4, 38, 0.44), (60, -57, 45, 0.40),
    ])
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
                    if i < 4 and t >= T_BLOCK_KNOCK:
                        u = span(t, T_BLOCK_KNOCK, T_CUT6_START)
                        px = dx * (0.55 + 0.45 * u)
                        py = 8.0 + 26.0 * ease_out(u, 1.5)
                        pz = 28.0 + 20.0 * u
                        al = 25.0 * smooth(span(u, 0.0, 0.12)) * (1.0 - 0.65 * u)
                        dp.billboard(f, [px, py, pz], eye, lerp(12.0, 34.0, u), al, (1 if i % 2 else -1) * u * 60.0 + i * 31.0)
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
            t_sb = (f - SB_BASE) / KF
            # Ambient lingering base dust around fortress
            for i in range(4):
                dx, dz, _ = dust_bases[i]
                dusts[i].billboard(
                    f, [dx * 1.05, 10.0 + 5.0 * math.sin(t_sb * 0.8 + i), dz + 8.0],
                    eye, 28.0, 12.0, i * 41.0 + t_sb * 14.0,
                )
            if f < SB_HIT_FRAME:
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
            else:
                age = (f - SB_HIT_FRAME) / KF
                hit = shot_contact(f)
                if f == SB_HIT_FRAME:
                    # Keep the trail on the ball as its last visible sample interpolates out.
                    for trail in (air_cone_o, air_cone_i, *air_rings):
                        trail.t[f] = add3(hit, [0, 0, BALL_RADIUS])
                radius = lerp(10, 18, ease_out(span(age, 0, 0.15)))
                fracture.show(f, add3(hit, [0, 0, 0.4]), IDENTITY, [radius, radius, 1], 30)
                for i, (dx, dy) in enumerate(((-22, 8), (18, 11), (6, -15))):
                    phase = span(age, 0, 0.50 + 0.05 * i)
                    drift = ease_out(phase, 2.2)
                    pos = add3(hit, [dx * drift, dy * drift - 5 * phase**2, 1.5 + 9 * phase])
                    plumes[i].billboard(f, pos, eye, lerp(10, 23, drift),
                                        30 * (1 - smooth(phase)), i * 113 + 50 * phase)

    entries.append(write_effect_pac(
        3, "garrison_vfx",
        [ring_l, ring_r, ring_e0, ring_e1] + dusts + [fracture] + plumes + chips
        + [air_cone_o, air_cone_i] + air_rings,
        ["quake_ring", "dust_puff", "earth_crack", "stone_chunk", "air_cone", "air_ring"], step=2,
    ))
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# Cue, duration, velocity, fade and layers (bank, sample, speed, gain, delay).
SOUND_SPECS = [
    ("cut_hit1", 0.49, 106, 0.29, [
        ("2680", 6, 0.93, 1.0, 0),
        ("2680", 4, 1.14, 0.45, 0.025),
    ]),
    ("cut_hit2", 0.50, 110, 0.28, [
        ("2680", 6, 1.10, 1.0, 0),
        ("2680", 4, 1.27, 0.52, 0.025),
    ]),
    ("cut_boom", 1.10, 116, 0.44, [
        ("2680", 5, 0.93, 1.0, 0),
        ("006", 57, 1.12, 0.64, 0.10),
    ]),
    ("stomp", 1.08, 124, 0.48, [
        ("006", 52, 0.93, 1.0, 0),
        ("2680", 6, 0.81, 0.78, 0.03),
        ("2670", 7, 0.83, 0.54, 0.17),
    ]),
    ("rise", 1.45, 111, 0.60, [
        ("006", 58, 0.87, 0.88, 0),
        ("006", 54, 1.04, 0.74, 0.12),
        ("2560", 6, 0.97, 0.60, 0.45),
    ]),
    ("lock", 1.04, 117, 0.64, [
        ("2560", 5, 0.91, 1.0, 0),
        ("2680", 14, 0.88, 0.80, 0.06),
    ]),
    ("knock", 0.63, 116, 0.38, [
        ("2680", 8, 0.89, 0.90, 0),
        ("2680", 4, 1.07, 0.76, 0.02),
    ]),
    ("thud", 0.86, 117, 0.48, [
        ("2680", 9, 0.88, 1.0, 0),
        ("006", 53, 0.97, 0.58, 0.04),
    ]),
    ("fortress", 2.28, 113, 1.09, [
        ("2680", 5, 0.76, 0.83, 0),
        ("006", 54, 0.93, 0.72, 0.06),
        ("2680", 15, 0.79, 0.52, 0.92),
    ]),
    ("sb_whoosh", 0.80, 109, 0.14, [("2680", 10, 1.20, 1.0, 0)]),
    wall_sfx.shot_impact(2.02),
]
SOUND_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SOUND_SPECS)}

SHARED_CUES = [
    ("00", 0.08, "cut_hit1"),
    ("01", T_PORTRAIT_L_END, "cut_hit2"),
    ("02", T_PORTRAIT_R_END, "cut_boom"),
    ("03", T_STOMP_HIT - 0.03, "stomp"),
    ("04", T_RISE_START, "rise"),
    ("04", T_RISE_PEAK - 0.03, "lock"),
]
BLOCK_CUES = SHARED_CUES + [
    ("05", T_BLOCK_KNOCK - 0.03, "knock"),
    ("05", T_BLOCK_LAND - 0.03, "thud"),
    ("06", T_CUT6_START, "fortress"),
]
SB_CUES = SHARED_CUES + [
    ("05_1", 0.00, "sb_whoosh"),
    ("05_1", T_SB_HIT - 0.03, "shot"),
]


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
            ev.append((4, "move_sprite 0, 128, 162, 16"))
        if nn == "03":
            stomp_tick = max(0, round((T_STOMP_HIT * KF - start) / SPEED))
            ev.append((stomp_tick, "set_effect_mode 0, 4 &"))
            ev.append((stomp_tick, 'play_effect_clip 0, "00", 1 &'))
            ev.append((stomp_tick, "op_3077 1 &"))
        if nn == "05":
            body.append("            set_effect_mode 0, 0 &")
        if nn == "06":
            ev.append((20, "move_sprite 0, -104, 162, 16"))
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
            ev.append((4, "move_sprite 0, 128, 135, 16"))
        if nn == "03":
            stomp_tick = max(0, round((T_STOMP_HIT * KF - start) / SPEED))
            ev.append((stomp_tick, "set_effect_mode 0, 4 &"))
            ev.append((stomp_tick, 'play_effect_clip 0, "00", 1 &'))
            ev.append((stomp_tick, "op_3077 1 &"))
        if nn == "05_1":
            body.append("            set_effect_mode 0, 0 &")
            ev.append((30, "move_sprite 1, 48, 157, 10"))
        if nn == "06_1":
            ev.append((20, "move_sprite 0, -104, 135, 16"))
            ev.append((20, "move_sprite 1, -160, 157, 16"))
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
    return game.save_commands(commands) + game.save_players(doc["players"])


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
    wall_sfx.install_bank(SOUND_BANK, SOUND_SPECS)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT} / {BLOCK_ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
