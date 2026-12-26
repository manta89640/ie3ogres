#!/usr/bin/env python3
"""Mod recipe for アルティマハンド (Ultima Hand): Wood (林) TP 51 Power 90 solo Catch hissatsu.

Tight, punchy Level-5 anime 5-cut choreography (~7.65 s Catch / ~5.95 s Fail;
30 fps keeper/camera/ball/actively-glowing 3D hand with NSBTA scrolling & live NSBMA color pulse,
15 fps cosmic emerald dimension, high-speed UV-scrolling light streams, wrist vortex & 3D shards):

  Shared cuts (00..02, 0.00-4.20 s):
    00 (Incoming Ball Whip & Fist Clench, 0.00-1.25 s):
       Fast 0.65 s sweep straight down the pitch from the hurtling ball into a tight hero shot
       of the centered keeper coiling and snapping their right fist shut with shimmering emerald light.
    01 (Crisp Lunge Step, Arm Alignment & Glowing Hand Eruption, 1.25-2.55 s):
       Hard cut to dynamic low 3/4 front-right angle; keeper takes ONE crisp centered forward lunge
       step (+7.5 u) and fires their right arm UP & FORWARD unballing their fist — transforming the
       sky into a solid cosmic emerald aurora dimension as the silky-smooth, actively glowing emerald
       5-finger hand bursts from their palm and snaps wide open!
    02 (Streaming Radiant Light & Thunderous Impact, 2.55-4.20 s):
       Hard cut to dramatic front-left hero angle showcasing the actively pulsing emerald hand with
       10 high-speed UV-scrolling streams of light & 10 god-rays pouring out of its fingertips, then
       snaps to a crisp 3/4 side-clash angle as fullscreen speedlines kick in and the ball smashes
       squarely onto the front surface of the glowing palm (T_IMPACT = 3.82 s, zero phasing!).

  Success branch (case 0: cuts 03, 04):
    03 (Sustained Clash -> 5-Finger Curl -> Emphatic DEAD-STOP Hold -> Dissolve, 4.20-6.25 s):
       Hard cut to tight 3/4 clash angle: 0.38 s grinding collision -> 0.47 s powerful 5-finger curl
       wrapping tightly around the ball -> 0.65 s emphatic DEAD-STOP hold on the glowing clenched fist
       (blinding stop flash + crisp lock sound at 5.22 s, speedlines & spin freeze dead!) -> 0.55 s
       graceful luminous dissipation into swirling emerald light arcs.
    04 (Iconic "STOPPED!" Keeper Hero Shot, 6.25-7.65 s):
       Hard cut to clean, naturally proportioned medium 3/4 hero shot of the keeper leaning forward
       in front of the real goal holding the stopped soccer ball up at chest height in their
       outstretched right hand with a crisp victory catch glint and triumphant chime.

  Failure branch (case 1: cut 03_1, 0.00-1.75 s local):
    03_1 (Crystal Fracture -> Supernova Shatter Into 24 Shining Shards & Knockback):
       Ball grinds violently against the strained palm, bending the fingers back as razor crystal
       fracture bolts split across the palm; at 0.42 s the hand shatters with a true crystal-glass
       explosion into 24 tumbling 3D faceted shining shards as the ball rockets through and knocks
       the keeper violently airborne!

Run with --dry-run for animation packs only, or run without arguments and then `make mod`.
"""

import argparse
import math
import struct
import zlib

import hissatsu_kit as kit
import ultima_hand_art as art
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    apply3,
    basis,
    blend_rotation,
    cross,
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
    transpose,
    unit,
)

from actscript.store import Store  # noqa: E402
from effects import nsbma, nsbta  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author, effectmodel, nsbmd  # noqa: E402

SLOT = 474
ACT = 109920
NAME = "アルティマハンド"
DESCRIPTION = "[林/はやし]\u3000ＴＰ５１\u3000[１人/ひとり]\u3000キャッチ\nキーパー[技/わざ]"

ENDOU = 1
ENDOU_REPLACED = 425        # いかりのてっつい (event-only Lv 100 slot on Endou; keeps せいぎのてっけん & セブンシードバーン)
TACHIMUKAI = 2381
TACHIMUKAI_REPLACED = 428   # まおう・ザ・ハンド (event-only Lv 100 slot on Tachimukai)

SOUND_BANK = "3D_9920"

KF = 30
SPEED = 0.5
EF_KF = 15
EF_SPEED = 0.25


def k(seconds):
    return round(seconds * KF)


def ke(seconds):
    return round(seconds * EF_KF)


def rgb555(r, g, b):
    return (max(0, min(31, round(r))) | (max(0, min(31, round(g))) << 5) | (max(0, min(31, round(b))) << 10))


GK_Z = -500.0

# ---------------------------------------------------------------- tight, punchy Level-5 master timeline (seconds)

T_CUT1 = 1.20           # Cut 00 -> Cut 01 boundary
T_CUT2 = 2.22           # Cut 01 -> Cut 02 boundary (snappy reveal of giant hand before fast ball rush!)

T_COIL_START = 0.24     # Keeper coils sharply as camera whips from ball to keeper
T_COIL_PEAK = 0.98      # Right fist snapped shut with emerald spiral flare

T_STEP_START = 1.26     # Crisp single forward lunge begins right after Cut 01 hard cut
T_STEP_PLANT = 1.46     # Front cleat slams down into grounded forward lunge (+7.5 u)
T_EMIT = 1.48           # Right arm rockets UP & FORWARD unballing fist -> emerald sky & glowing hand erupt!
T_HAND_OPEN = 1.92      # Giant glowing hand explodes to heroic scale with all 5 fingers snapped wide open

T_SHOT_RUSH = 2.66      # Brief 0.44 s front-left light-stream showcase -> speedlines SNAP ON & cut to side-3/4 clash!
T_DRAW_BACK = 2.86      # Palm loaded behind the shoulder as the ball rushes in
T_IMPACT = 3.05         # Ball SMASHES squarely onto the front surface of the glowing palm!
T_SPLIT = 3.55          # Branch point (0.50 s explosive initial impact recoil before outcome cut)

# Success milestones (Cut 03: 3.55 -> 6.05 s; Cut 04: 6.05 -> 7.45 s)
T_CURL_START = 4.60     # Full 1.55 s fierce sustained ball-vs-palm clash before all 5 fingers SNAP shut!
T_CURL_CLOSED = 4.78    # Lightning-fast 0.18 s bear-trap curl slams shut — THAT snap kills the shot dead!
T_DEAD_STOP = 4.78      # INSTANT DEAD-STOP on finger closure: shockwave, clench SFX, speedlines & spin snap to ZERO!
T_DISSIPATE_START = 5.52  # Full 0.74 s emphatic dead-stop hold on the glowing clenched fist before dissolving!
T_DISSIPATE_END = 6.02  # Hand & emerald sky dissolve cleanly into swirling emerald arcs
T_SUCC_HOLD = 6.05      # Cut 04 begins: clean, naturally-proportioned 3/4 hero shot of keeper + stopped ball!
T_CATCH_SNAP = 6.14     # Crisp victory catch glint & triumphant chime!
T_END = 7.45            # End of success branch (1.40 s iconic "STOPPED!" hold)

# Failure milestones (local seconds after T_SPLIT — 1.20 s total fierce clash before shatter!)
FAIL_DUR = 1.95
FAIL_CRACK_DT = 0.34    # Razor crystal crack sound + blazing palm fracture lightning
FAIL_SHATTER_DT = 0.70  # True crystal-glass explosion + 24 tumbling 3D shining shards!
FAIL_NET_DT = 1.72      # Ball rockets straight through into the goal net

MAIN_CUTS = [
    ("00", k(0.00), k(T_CUT1)),
    ("01", k(T_CUT1), k(T_CUT2)),
    ("02", k(T_CUT2), k(T_SPLIT)),
    ("03", k(T_SPLIT), k(T_SUCC_HOLD)),
    ("04", k(T_SUCC_HOLD), k(T_END)),
]
F_FAIL_0 = MAIN_CUTS[-1][2] + 2
F_FAIL_1 = F_FAIL_0 + k(FAIL_DUR)
ALL_CUTS = MAIN_CUTS + [("03_1", F_FAIL_0, F_FAIL_1)]
FRAMES = F_FAIL_1 + 2

EF_MAIN_CUTS = [
    ("00", ke(0.00), ke(T_CUT1)),
    ("01", ke(T_CUT1), ke(T_CUT2)),
    ("02", ke(T_CUT2), ke(T_SPLIT)),
    ("03", ke(T_SPLIT), ke(T_SUCC_HOLD)),
    ("04", ke(T_SUCC_HOLD), ke(T_END)),
]
EF_FAIL_0 = EF_MAIN_CUTS[-1][2] + 2
EF_FAIL_1 = EF_FAIL_0 + ke(FAIL_DUR)
EF_ALL_CUTS = EF_MAIN_CUTS + [("03_1", EF_FAIL_0, EF_FAIL_1)]
EF_FRAMES = EF_FAIL_1 + 2

# Giant glowing emerald hand world anchor — DIRECTLY ALIGNED ahead of centered keeper's raised right arm!
# Cleanly proportioned (scale 1.20 = ~55 u tall) so ALL 5 fingertips & pouring light streams have generous anime framing!
HAND_PALM_HERO = [-1.5, 22.0, GK_Z + 40.0]    # z = -460.0
HAND_SCALE_HERO = 1.20
HAND_LOCAL_PALM_Y = 9.0
HAND_LOCAL_FRONT_Z = 5.67
BALL_SURFACE_GAP = 2.60


def is_fail_frame(f):
    return f >= F_FAIL_0


def fail_dt(f):
    return (f - F_FAIL_0) / KF


def ef_to_main_frame(ef):
    if ef >= EF_FAIL_0:
        return min(FRAMES - 1, F_FAIL_0 + round((ef - EF_FAIL_0) * (KF / EF_KF)))
    return min(F_FAIL_0 - 1, round(ef * (KF / EF_KF)))


def _clip_name(nn, suffix):
    if "_" in nn:
        head, tail = nn.split("_", 1)
        return f"{head}_{suffix}_{tail}"
    return f"{nn}_{suffix}"


def _aim_right_arm(chest_world_r, aim_dir_world):
    """Exact 3x3 rotation matrix for arm1R so the right arm (-X bone) aims directly along `aim_dir_world`."""
    d_local = apply3(unit(aim_dir_world), transpose(chest_world_r))
    x = scale3(d_local, -1.0)
    up_hint = apply3([0.0, 1.0, 0.0], transpose(chest_world_r))
    z = unit(cross(x, up_hint))
    y = cross(z, x)
    return basis(x, y, z)


# ---------------------------------------------------------------- keeper skeleton animation (22 joints + exact arm aim + grounded foot IK)

# Chest-space upper arm and forearm directions; +X points out from the body.
PALM_LOADED = (0.72, -0.10, -0.68, 0.10, 0.42, 0.90)
BRACE = (0.10, -0.22, 0.97, -0.72, 0.12, 0.68)
FIST_CRUSH = (0.62, -0.76, -0.18, 0.05, 0.45, 0.90)
FIST_LOW = (0.60, -0.70, -0.40, -0.10, 0.10, 0.99)


def _keeper_pose_main(t):
    """Snappy, grounded, centered Omega-energy keeper choreography."""
    p_coil = ease_out(span(t, T_COIL_START, T_COIL_PEAK), 2.1)
    p_ant = pulse(t, T_STEP_START + 0.04, 0.16, 0.12)
    p_lunge = ease_out(span(t, T_STEP_START, T_STEP_PLANT + 0.12), 2.4)
    p_emit_snap = pulse(t, T_EMIT + 0.06, 0.06, 0.22)
    p_step_lift = pulse(t, T_STEP_START + 0.10, 0.09, 0.09)

    p_imp_shock = pulse(t, T_IMPACT + 0.08, 0.05, 0.28)
    p_skid = ease_out(span(t, T_IMPACT, T_IMPACT + 0.44), 1.9)
    p_strain = smooth(span(t, T_IMPACT, T_IMPACT + 0.10)) * (1.0 - smooth(span(t, T_DEAD_STOP - 0.08, T_DEAD_STOP + 0.04)))
    p_curl_grip = ease_out(span(t, T_CURL_START, T_CURL_CLOSED), 2.1) * (1.0 - smooth(span(t, T_DISSIPATE_START + 0.08, T_SUCC_HOLD)))
    p_stop_clench = pulse(t, T_DEAD_STOP + 0.03, 0.04, 0.18)
    p_settle = smooth(span(t, T_DISSIPATE_START + 0.04, T_SUCC_HOLD + 0.02))
    p_catch_snap = pulse(t, T_CATCH_SNAP, 0.05, 0.16)

    # He drives the giant hand: load, slam into the ball, grind, then crush it with his own fist.
    load = smooth(span(t, T_CUT2 + 0.10, T_DRAW_BACK)) * (1.0 - ease_in(span(t, T_DRAW_BACK, T_IMPACT), 1.7))
    slam = ease_out(span(t, T_DRAW_BACK + 0.06, T_IMPACT + 0.04), 1.5) * (1.0 - p_settle)
    grind = slam * (1.0 - smooth(span(t, T_CURL_START - 0.10, T_CURL_CLOSED)))
    buckle = smooth(span(t, T_IMPACT + 0.10, T_CURL_START - 0.24)) * (1.0 - smooth(span(t, T_CURL_START - 0.24, T_CURL_START - 0.04)))
    crush = ease_in(span(t, T_CURL_START - 0.02, T_CURL_CLOSED), 1.6) * (1.0 - smooth(span(t, T_DISSIPATE_START, T_SUCC_HOLD - 0.04)))
    clench = crush * math.sin(t * 88.0) * (1.0 - smooth(span(t, T_DEAD_STOP + 0.10, T_DISSIPATE_START)))

    breath = math.sin(t * 2.8)
    vib = (math.sin(t * 94.0) + 0.42 * math.cos(t * 132.0)) * p_strain

    root_x = 0.0
    root_z = GK_Z + 7.5 * p_lunge - 3.5 * p_skid - 3.0 * buckle - 1.5 * load + 2.5 * crush + 2.0 * p_settle

    wy = (
        lerp(10.5, 8.7, p_coil)
        - 0.9 * p_ant
        + 0.4 * p_lunge
        - 0.65 * p_imp_shock
        - 0.35 * p_strain
        - 0.5 * load - 0.8 * grind - 0.7 * buckle - 1.7 * crush
        + 0.55 * p_settle
        - 0.25 * p_catch_snap
        + 0.04 * breath * (1.0 - p_strain)
    )
    wz = -0.7 * p_coil - 0.5 * p_ant + 1.3 * p_lunge - 1.1 * p_imp_shock + 0.8 * p_settle

    waist_x = (
        lerp(12.0, 20.0, p_coil) + 10.0 * p_ant - 6.0 * p_lunge + 4.0 * p_emit_snap
        - 12.0 * p_imp_shock - 4.0 * p_strain + 8.0 * p_settle + 3.0 * p_catch_snap
        - 8.0 * load + 14.0 * grind - 9.0 * buckle + 18.0 * crush + 2.6 * clench
    )
    waist_y = -32.0 * p_coil * (1.0 - p_lunge) - 8.0 * p_ant + 20.0 * p_lunge * (1.0 - p_settle) + 14.0 * p_settle
    waist_y += -46.0 * load + 8.0 * grind - 34.0 * crush
    waist_z = -4.0 * p_coil * (1.0 - p_lunge) + 3.0 * p_lunge * (1.0 - p_settle) + 2.0 * p_settle

    chest_x = lerp(8.0, 12.0, p_coil) + 6.0 * p_ant - 4.0 * p_lunge - 8.0 * p_imp_shock + 4.0 * p_settle
    chest_y = -18.0 * p_coil * (1.0 - p_lunge) + 12.0 * p_lunge * (1.0 - p_settle) + 8.0 * p_settle
    chest_x += -8.0 * load + 8.0 * grind + 6.0 * buckle + 14.0 * crush
    chest_y += -24.0 * load + 6.0 * grind - 18.0 * crush

    head_x = lerp(-12.0, -18.0, p_coil) - 6.0 * p_lunge + 6.0 * p_imp_shock - 10.0 * p_settle + 4.0 * p_catch_snap
    head_x += 12.0 * load - 14.0 * grind + 10.0 * buckle - 16.0 * crush
    head_y = -0.68 * (waist_y + chest_y)

    a1R_ready = [14.0, 26.0, 34.0]
    a2R_ready = [4.0, 74.0, 0.0]
    a3R_ready = [0.0, -8.0, 14.0]

    a1R_coil = [-18.0, -44.0, 14.0]
    a2R_coil = [14.0, 108.0, 0.0]
    a3R_coil = [0.0, 18.0, -24.0]

    a1R_euler = lerp3(a1R_ready, a1R_coil, p_coil)
    a1R_euler = add3(a1R_euler, [-10.0 * p_ant, -14.0 * p_ant, -6.0 * p_ant])

    arm_aim_w = p_lunge
    aim_dir = lerp3([-0.02, 0.34, 1.0], [-0.10, 0.24, 1.0], p_settle)
    aim_dir = add3(aim_dir, [0.04 * vib, -0.08 * p_imp_shock + 0.05 * p_emit_snap + 0.05 * p_catch_snap + 0.03 * vib, 0.0])

    a2R = lerp3(a2R_ready, a2R_coil, p_coil)
    a2R = add3(a2R, [0.0, 14.0 * p_ant, 0.0])
    a2R_target = [
        0.0,
        lerp(6.0, 16.0, p_settle) + 28.0 * p_curl_grip + 14.0 * p_stop_clench + 22.0 * p_imp_shock + 10.0 * p_strain + 22.0 * buckle + 2.6 * vib - 6.0 * p_catch_snap,
        0.0,
    ]
    a2R = lerp3(a2R, a2R_target, p_lunge)

    a3R = lerp3(a3R_ready, a3R_coil, p_coil)
    a3R = lerp3(a3R, [0.0, -6.0, -22.0 * (1.0 - p_settle) - 8.0 * p_settle], p_lunge)

    a1L_ready = [14.0, -26.0, -34.0]
    a2L_ready = [4.0, -74.0, 0.0]
    a3L_ready = [0.0, 8.0, -14.0]

    a1L_coil = [10.0, -58.0, -22.0]
    a2L_coil = [8.0, -92.0, 0.0]
    a3L_coil = [0.0, -10.0, 10.0]

    a1L_emit = [-24.0, 48.0, -26.0]
    a2L_emit = [0.0, -28.0, 0.0]
    a3L_emit = [0.0, 14.0, 12.0]

    a1L_hold = [-10.0, 26.0, -54.0]
    a2L_hold = [0.0, -52.0, 0.0]
    a3L_hold = [0.0, 10.0, 8.0]

    a1L = lerp3(a1L_ready, a1L_coil, p_coil)
    a2L = lerp3(a2L_ready, a2L_coil, p_coil)
    a3L = lerp3(a3L_ready, a3L_coil, p_coil)
    a1L = lerp3(a1L, a1L_emit, p_lunge)
    a2L = lerp3(a2L, a2L_emit, p_lunge)
    a3L = lerp3(a3L, a3L_emit, p_lunge)
    a1L = lerp3(a1L, a1L_hold, p_settle)
    a2L = lerp3(a2L, a2L_hold, p_settle)
    a3L = lerp3(a3L, a3L_hold, p_settle)

    blast_wind = (
        pulse(t, T_EMIT + 0.30, 0.10, 0.80) * 62.0
        + smooth(span(t, T_HAND_OPEN, T_HAND_OPEN + 0.35)) * (1.0 - smooth(span(t, T_DEAD_STOP, T_DISSIPATE_END))) * 38.0
        + pulse(t, T_IMPACT + 0.25, 0.08, 0.75) * 68.0
        + pulse(t, T_DEAD_STOP + 0.04, 0.04, 0.28) * 44.0
    )
    flutter = math.sin(t * 38.0) * (2.5 + 0.42 * blast_wind) * (1.0 - 0.75 * p_settle)

    fl_x = lerp(4.0, 3.1, p_lunge) + 0.2 * p_settle
    fl_y = 1.45 + 2.4 * p_step_lift + 1.6 * pulse(t, T_DRAW_BACK + 0.06, 0.12, 0.11)
    fl_z = lerp(0.8, 4.1, p_lunge) - 0.4 * p_settle

    fr_x = lerp(-4.0, -3.1, p_lunge) - 0.2 * p_settle
    fr_y = 1.45
    fr_z = lerp(-0.8, -3.7, p_lunge) + 0.4 * p_settle

    foot_yaw = lerp(18.0, 24.0, p_lunge) - 4.0 * p_settle

    return {
        "root_t": [root_x, 0.0, root_z],
        "waist_t": [0.0, wy, wz],
        "waist_r": [waist_x + 2.2 * vib, waist_y, waist_z + 1.8 * vib],
        "chest_r": [chest_x + 2.6 * vib, chest_y, -1.6 * vib],
        "head_r": [head_x + 1.8 * vib, head_y, 0.0],
        "arm1L": a1L, "arm2L": a2L, "arm3L": a3L,
        "arm1R_euler": a1R_euler, "arm1R_aim_dir": aim_dir, "arm1R_aim_w": arm_aim_w,
        "arm2R": a2R, "arm3R": a3R,
        "arm_goals": [(-1, PALM_LOADED, load), (1, BRACE, grind), (-1, FIST_CRUSH, crush), (1, FIST_LOW, crush)],
        "hair": [blast_wind * 0.85 + flutter * 0.35, 0.0, flutter * 0.45],
        "mant": [blast_wind + flutter, 0.0, 0.0],
        "footL": [fl_x, fl_y, fl_z],
        "footR": [fr_x, fr_y, fr_z],
        "foot_yaw": foot_yaw,
        "use_ik": True,
    }


def _keeper_pose_fail(dt):
    """Failure branch (03_1): desperate resistance -> crystal shatter whiplash -> violent airborne knockback."""
    if dt < FAIL_SHATTER_DT:
        base = _keeper_pose_main(T_SPLIT + dt)
        s = smooth(span(dt, 0.0, FAIL_SHATTER_DT))
        jitter = math.sin(dt * 120.0) * 3.8 * s
        base["waist_t"][2] -= 3.0 * s
        base["waist_r"][0] -= 16.0 * s - jitter
        base["chest_r"][0] -= 12.0 * s + jitter
        return base

    u = span(dt, FAIL_SHATTER_DT, FAIL_DUR)
    u_blast = ease_out(u, 1.35)
    u_whip = ease_out(span(dt, FAIL_SHATTER_DT, FAIL_SHATTER_DT + 0.16), 2.2)
    air_arc = math.sin(min(1.0, span(dt, FAIL_SHATTER_DT, FAIL_DUR + 0.10)) * math.pi)
    kick_osc = math.sin((dt - FAIL_SHATTER_DT) * 15.0)

    wx = lerp(0.0, 38.0, u_blast)
    wy = lerp(8.6, 7.2, u_blast) + 14.5 * air_arc
    wz = lerp(-3.0, -38.0, u_blast)

    pitch = lerp(-20.0, -104.0, u_blast) - 18.0 * u_whip
    yaw_a = lerp(16.0, 128.0, u_blast)
    roll = lerp(0.0, -195.0, ease_in(u, 1.15))

    u_arm = ease_out(span(dt, FAIL_SHATTER_DT, FAIL_SHATTER_DT + 0.25), 2.0)
    a1L = lerp3([-24.0, 48.0, -26.0], [-62.0, 52.0, 34.0], u_arm)
    a2L = lerp3([0.0, -28.0, 0.0], [0.0, -14.0, 0.0], u_arm)
    a1R = lerp3([-14.0, 62.0, -16.0], [-56.0, -54.0, -28.0], u_arm)
    a2R = lerp3([4.0, 24.0, 0.0], [0.0, 18.0, 0.0], u_arm)

    l1L = [lerp(-22.0, -80.0, air_arc) + 18.0 * kick_osc, 0.0, 32.0 * u_blast]
    l2L = [lerp(32.0, 94.0, air_arc), 0.0, 0.0]
    l1R = [lerp(-14.0, -36.0, air_arc) - 22.0 * kick_osc, 0.0, -34.0 * u_blast]
    l2R = [lerp(24.0, 68.0, air_arc), 0.0, 0.0]

    return {
        "root_t": [0.0, 0.0, GK_Z + 4.0],
        "waist_t": [wx, wy, wz],
        "waist_r": [pitch, yaw_a, roll],
        "chest_r": [-32.0 * u_blast, 26.0 * u_blast, -22.0 * u_blast],
        "head_r": [-38.0 * u_blast, -40.0 * u_blast, 24.0 * u_blast],
        "arm1L": a1L, "arm2L": a2L, "arm3L": [0.0, 0.0, 0.0],
        "arm1R_euler": a1R, "arm1R_aim_dir": [0.0, 0.0, 1.0], "arm1R_aim_w": 0.0,
        "arm2R": a2R, "arm3R": [0.0, 0.0, 0.0],
        "leg1L": l1L, "leg2L": l2L, "leg3L": [36.0 * air_arc, 0.0, 0.0],
        "leg1R": l1R, "leg2R": l2R, "leg3R": [32.0 * air_arc, 0.0, 0.0],
        "hair": [88.0 * u_blast, 0.0, -38.0 * air_arc],
        "mant": [102.0 * u_blast, 0.0, -44.0 * air_arc],
        "use_ik": False,
    }


def build_keeper_joints(body_nodes):
    joints = {
        node["name"]: {"t": [list(node["t"]) for _ in range(FRAMES)], "r": [list(node["r"]) for _ in range(FRAMES)]}
        for node in body_nodes
    }
    base_waist_y = next(n["t"][1] for n in body_nodes if n["name"] == "waist")
    scale_y = base_waist_y / 12.476

    for f in range(FRAMES):
        p = _keeper_pose_fail(fail_dt(f)) if is_fail_frame(f) else _keeper_pose_main(f / KF)
        joints["root"]["t"][f] = list(p["root_t"])
        joints["root"]["r"][f] = IDENTITY

        wt = p["waist_t"]
        joints["waist"]["t"][f] = [wt[0] * scale_y, wt[1] * scale_y, wt[2] * scale_y]
        wr = author.euler(p["waist_r"])
        cr = author.euler(p["chest_r"])
        joints["waist"]["r"][f] = wr
        joints["chest"]["r"][f] = cr
        joints["head"]["r"][f] = author.euler(p["head_r"])

        for jn in ("arm1L", "arm2L", "arm3L"):
            joints[jn]["r"][f] = author.euler(p[jn])

        r_euler = author.euler(p["arm1R_euler"])
        w_aim = p["arm1R_aim_w"]
        if w_aim > 1e-4:
            chest_world = author.mul3(cr, wr)
            r_aim = _aim_right_arm(chest_world, p["arm1R_aim_dir"])
            joints["arm1R"]["r"][f] = r_aim if w_aim >= 0.999 else blend_rotation(r_euler, r_aim, w_aim)
        else:
            joints["arm1R"]["r"][f] = r_euler
        joints["arm2R"]["r"][f] = author.euler(p["arm2R"])
        joints["arm3R"]["r"][f] = author.euler(p["arm3R"])
        for sign, directions, weight in p.get("arm_goals", ()):
            if weight > 0.0:
                kit.pose_arm(joints, sign, f, directions, weight)

        for jn in ("hailL", "hairR", "hair_buck"):
            if jn in joints:
                joints[jn]["r"][f] = author.euler(p["hair"])
        for jn in ("mant1", "mant2"):
            if jn in joints:
                joints[jn]["r"][f] = author.euler(p["mant"])

        if p["use_ik"]:
            fy = p.get("foot_yaw", 0.0)
            kit.place_foot(
                joints, "L", f,
                [p["footL"][0] * scale_y, p["footL"][1] * scale_y, p["footL"][2] * scale_y],
                foot_frame=kit.yaw(fy) if fy else None,
            )
            kit.place_foot(
                joints, "R", f,
                [p["footR"][0] * scale_y, p["footR"][1] * scale_y, p["footR"][2] * scale_y],
                foot_frame=kit.yaw(-fy * 0.5) if fy else None,
            )
        else:
            for jn in ("leg1L", "leg2L", "leg3L", "leg1R", "leg2R", "leg3R"):
                joints[jn]["r"][f] = author.euler(p[jn])
    return joints


_REF_RIGHT_HAND = None
_REF_RIGHT_BALL = None


def _compute_ref_hand_tracks(m_joints):
    global _REF_RIGHT_HAND, _REF_RIGHT_BALL
    chain = ("arm3R", "arm2R", "arm1R", "chest", "waist", "root")
    _REF_RIGHT_HAND = [kit.world_point(m_joints, chain, f, (-1.2, 0.0, 0.0)) for f in range(FRAMES)]
    _REF_RIGHT_BALL = [add3(kit.world_point(m_joints, chain, f, (-1.9, 0.0, 0.0)), [-0.1, 0.1, 1.2]) for f in range(FRAMES)]


def right_fist_at(f):
    return _REF_RIGHT_HAND[max(0, min(FRAMES - 1, f))]


def right_catch_ball_at(f):
    return _REF_RIGHT_BALL[max(0, min(FRAMES - 1, f))]


# ---------------------------------------------------------------- actively glowing articulated 3D emerald hand (eff1, 30 fps)

def hand_state_at(f):
    """Return (origin, rot_euler_deg, scale, palm_center, palm_front, wrist_world, curl, splay, alpha, glow_01)."""
    if not is_fail_frame(f):
        t = f / KF
        if t < T_EMIT - 0.04:
            p = right_fist_at(f)
            return p, [0.0, 0.0, 0.0], 0.0, p, p, p, 1.0, 0.0, 0, 0.0

        u_emit = ease_out(span(t, T_EMIT, T_HAND_OPEN), 2.4)
        u_scale = ease_out(span(t, T_EMIT, T_HAND_OPEN + 0.08), 2.2)
        u_unball = ease_out(span(t, T_EMIT + 0.04, T_HAND_OPEN - 0.04), 2.6)

        u_imp = pulse(t, T_IMPACT + 0.08, 0.04, 0.24)
        u_push = ease_out(span(t, T_IMPACT, T_CURL_START), 1.9)
        u_curl_ant = pulse(t, T_CURL_START - 0.03, 0.06, 0.04)
        u_curl = ease_out(span(t, T_CURL_START, T_CURL_CLOSED), 2.5)
        u_stop_pop = pulse(t, T_DEAD_STOP + 0.02, 0.03, 0.14)
        u_diss = smooth(span(t, T_DISSIPATE_START, T_DISSIPATE_END))

        if t >= T_DISSIPATE_END + 0.04:
            p = right_catch_ball_at(f)
            return p, [0.0, 0.0, 0.0], 0.0, p, p, p, 1.0, 0.0, 0, 0.0

        # Cleanly proportioned (1.20 open -> 1.04 curled fist) with crisp snap pop on instant finger closure!
        scale = lerp(0.16, HAND_SCALE_HERO, u_scale) + 0.07 * u_imp + 0.04 * u_curl_ant - 0.16 * u_curl + 0.09 * u_stop_pop
        scale = lerp(scale, 0.42, ease_in(u_diss, 1.4))

        fist_p = right_fist_at(f)
        palm_hero = [
            HAND_PALM_HERO[0],
            HAND_PALM_HERO[1] + 0.7 * math.sin(t * 5.0) * (1.0 - u_curl) - 1.0 * u_push + 0.6 * u_curl,
            HAND_PALM_HERO[2] - 6.0 * u_push + 2.6 * u_curl
            - 5.0 * smooth(span(t, T_CUT2 + 0.10, T_DRAW_BACK)) + 8.0 * ease_in(span(t, T_DRAW_BACK, T_IMPACT), 1.7),
        ]
        palm_center = lerp3(fist_p, palm_hero, u_emit)
        if u_diss > 0.0:
            palm_center = lerp3(palm_center, right_catch_ball_at(f), u_diss)

        if T_IMPACT <= t < T_DEAD_STOP:
            j = 1.15 * (1.0 - 0.35 * u_curl)
            palm_center = add3(palm_center, [j * math.sin(f * 27.0), j * 0.8 * math.cos(f * 21.0), 0.0])

        rx = lerp(10.0, -4.0, u_unball) - 12.0 * u_imp + 14.0 * u_curl
        ry = lerp(-12.0, 4.0, u_unball) - 8.0 * u_curl
        rz = lerp(12.0, 4.0, u_unball) - 6.0 * u_curl

        curl = max(-0.10, min(1.0, (1.0 - u_unball) - 0.10 * u_curl_ant + 0.86 * u_curl + 0.10 * u_stop_pop))
        splay = u_unball * (1.0 + 0.14 * u_curl_ant - 0.84 * u_curl)

        # Active glow intensity (0..1): breathing living radiance + blinding surges on emit, impact, and dead-stop!
        heartbeat = 0.52 + 0.24 * math.sin(t * 16.0) + 0.12 * math.cos(t * 27.0)
        flare = max(pulse(t, T_EMIT + 0.10, 0.08, 0.30), u_imp, u_stop_pop)
        glow_01 = min(1.0, heartbeat + 0.55 * flare)

        # 100% solid opaque 3D hand (alpha=31) during visible hold so ZERO goal-net or ghost-Endou bleed-through occurs!
        a_in = ease_out(span(t, T_EMIT - 0.02, T_EMIT + 0.10), 1.8)
        a_out = 1.0 - ease_in(u_diss, 1.3)
        a_val = a_in * a_out
        alpha = 31 if a_val >= 0.94 else round(30 * a_val)

        rot_m = author.euler([rx, ry, rz])
        origin = sub3(palm_center, apply3([0.0, HAND_LOCAL_PALM_Y * scale, 0.0], rot_m))
        palm_front = add3(origin, apply3([0.0, HAND_LOCAL_PALM_Y * scale, HAND_LOCAL_FRONT_Z * scale], rot_m))
        wrist_world = add3(origin, apply3([0.0, -2.5 * scale, 0.0], rot_m))
        return origin, [rx, ry, rz], scale, palm_center, palm_front, wrist_world, curl, splay, alpha, glow_01

    # Failure branch (03_1)
    dt = fail_dt(f)
    if dt >= FAIL_SHATTER_DT:
        p = list(HAND_PALM_HERO)
        return p, [0.0, 0.0, 0.0], 0.0, p, p, p, 0.0, 1.0, 0, 0.0

    u = ease_in(span(dt, 0.0, FAIL_SHATTER_DT), 1.5)
    scale = HAND_SCALE_HERO + 0.08 + 0.12 * u
    vib = 2.4 * (0.40 + 0.60 * u)
    palm_center = [
        HAND_PALM_HERO[0] + vib * math.sin(f * 31.0),
        HAND_PALM_HERO[1] - 1.0 + vib * math.cos(f * 23.0),
        HAND_PALM_HERO[2] - 5.0 - 8.5 * u,
    ]
    rx = -14.0 - 24.0 * u
    ry = 4.0 + 10.0 * math.sin(f * 17.0) * u
    rz = 4.0 + 8.0 * math.cos(f * 19.0) * u
    rot_m = author.euler([rx, ry, rz])
    origin = sub3(palm_center, apply3([0.0, HAND_LOCAL_PALM_Y * scale, 0.0], rot_m))
    palm_front = add3(origin, apply3([0.0, HAND_LOCAL_PALM_Y * scale, HAND_LOCAL_FRONT_Z * scale], rot_m))
    wrist_world = add3(origin, apply3([0.0, -2.5 * scale, 0.0], rot_m))
    glow_01 = 1.0 if (dt > FAIL_CRACK_DT and (f % 2 == 0)) else 0.72
    return origin, [rx, ry, rz], scale, palm_center, palm_front, wrist_world, -0.32 * u, 1.15, 31, glow_01


# ---------------------------------------------------------------- ball trajectory (zero-phasing surface-locked!)

def ball_pos_at(f):
    if not is_fail_frame(f):
        t = f / KF
        if t < T_CUT1:
            u = span(t, 0.0, T_CUT1)
            return [
                lerp(-3.0, -1.5, u),
                lerp(27.0, 23.0, u) + 1.4 * math.sin(u * math.pi),
                lerp(-160.0, -310.0, ease_out(u, 1.25)),
            ]
        if t < T_SHOT_RUSH:
            return [HAND_PALM_HERO[0], HAND_PALM_HERO[1] + 2.0, -235.0]

        _, _, _, _, palm_front, _, _, _, _, _ = hand_state_at(f)
        contact_pos = add3(palm_front, [0.0, 0.0, BALL_SURFACE_GAP])

        if t < T_IMPACT:
            u = ease_in(span(t, T_SHOT_RUSH, T_IMPACT), 1.45)
            return lerp3([HAND_PALM_HERO[0], HAND_PALM_HERO[1] + 2.0, -235.0], contact_pos, u)
        if t < T_DISSIPATE_START:
            vib = 0.0 if t >= T_DEAD_STOP else 1.05 * (1.0 - 0.5 * smooth(span(t, T_CURL_START, T_CURL_CLOSED)))
            return add3(contact_pos, [vib * math.sin(f * 29.0), vib * 0.7 * math.cos(f * 23.0), 0.0])
        if t < T_DISSIPATE_END:
            u = smooth(span(t, T_DISSIPATE_START, T_DISSIPATE_END))
            return lerp3(contact_pos, right_catch_ball_at(f), u)
        return right_catch_ball_at(f)

    dt = fail_dt(f)
    if dt < FAIL_SHATTER_DT:
        _, _, _, _, palm_front, _, _, _, _, _ = hand_state_at(f)
        vib = 1.4 * (0.4 + 0.6 * span(dt, 0.0, FAIL_SHATTER_DT))
        return add3(palm_front, [vib * math.sin(f * 27.0), vib * math.cos(f * 21.0), BALL_SURFACE_GAP - 0.4])
    shatter_start = [HAND_PALM_HERO[0], HAND_PALM_HERO[1] - 1.0, HAND_PALM_HERO[2] - 10.0]
    u = ease_in(span(dt, FAIL_SHATTER_DT, FAIL_NET_DT), 1.25)
    return [lerp(shatter_start[0], -3.0, u), lerp(shatter_start[1], 18.5, u), lerp(shatter_start[2], -570.0, u)]


def build_ball_track():
    positions, spins, squashes = [], [], []
    spin_angle = 0.0
    for f in range(FRAMES):
        pos = ball_pos_at(f)
        positions.append(pos)
        if not is_fail_frame(f):
            t = f / KF
            if t < T_IMPACT:
                rate = 34.0
            elif t < T_CURL_START:
                rate = 44.0
            elif t < T_DEAD_STOP:
                rate = lerp(44.0, 0.0, ease_out(span(t, T_CURL_START, T_DEAD_STOP), 1.6))
            else:
                rate = 0.0
            imp_hit = pulse(t, T_IMPACT + 0.04, 0.03, 0.16)
            clash_sq = smooth(span(t, T_IMPACT, T_IMPACT + 0.06)) * (1.0 - smooth(span(t, T_CURL_START, T_CURL_CLOSED)))
            sq_amt = min(0.34, 0.22 * imp_hit + 0.18 * clash_sq)
            sq = [1.0 + 0.85 * sq_amt, 1.0 + 0.85 * sq_amt, 1.0 - sq_amt]
        else:
            dt = fail_dt(f)
            rate = 46.0 if dt >= FAIL_SHATTER_DT else 44.0
            sh_sq = pulse(dt, FAIL_SHATTER_DT, 0.08, 0.14)
            clash_sq = 0.22 if dt < FAIL_SHATTER_DT else 0.0
            sq = [1.0 + 0.18 * clash_sq - 0.16 * sh_sq, 1.0 + 0.18 * clash_sq - 0.16 * sh_sq, 1.0 - 0.22 * clash_sq + 0.30 * sh_sq]
        spin_angle += rate
        spins.append(author.euler([spin_angle, 0.0, spin_angle * 0.32]))
        squashes.append(sq)
    return positions, spins, squashes


def build_emerald_hand_pac():
    """Build eff10992001.pac: silky-smooth actively glowing 3D emerald hand at 30 fps
    with live 04.nsbma color pulsing AND live 05.nsbta energy-wave UV scrolling!"""
    nsbmd_bytes = art.build_emerald_hand_nsbmd(f"eff{ACT * 100 + 1:08d}")
    parsed = nsbmd.parse(nsbmd_bytes)["models"][0]
    nodes = parsed["nodes"]

    joints = [{
        "t": [list(nd["t"]) for _ in range(FRAMES)],
        "r": [list(nd["r"]) for _ in range(FRAMES)],
        "s": [list(nd["s"]) for _ in range(FRAMES)],
    } for nd in nodes]

    alpha_track = []
    diffuse_track = []
    for f in range(FRAMES):
        origin, hrot, sc, _, _, _, curl, splay, alpha, glow_01 = hand_state_at(f)
        alpha_track.append(alpha)
        # Live breathing emerald-to-blinding-white surface radiance!
        r_c = lerp(18, 31, glow_01)
        g_c = lerp(29, 31, glow_01)
        b_c = lerp(22, 31, glow_01)
        diffuse_track.append(rgb555(r_c, g_c, b_c))

        joints[1]["t"][f] = origin
        joints[1]["r"][f] = author.euler(hrot)
        joints[1]["s"][f] = [sc, sc, sc]

        c_clamped = max(-0.35, min(1.0, curl))
        a11_e = [lerp(34.0, 58.0, c_clamped), lerp(-14.0, -6.0, c_clamped), lerp(-56.0, -34.0, c_clamped)]
        a12_e = [lerp(-16.0, -8.0, c_clamped), lerp(-4.0, -8.0, c_clamped), lerp(-14.0, 74.0, c_clamped)]
        joints[2]["r"][f] = author.euler(a11_e)
        joints[3]["r"][f] = author.euler(a12_e)

        finger_specs = [
            (4,  5,  -28.0, -10.0,  -8.0,  76.0,  -16.0,  94.0),
            (6,  7,   -2.0,  -2.0,  -4.0,  70.0,  -18.0,  92.0),
            (8,  9,   24.0,   4.0,  -6.0,  76.0,  -16.0, 100.0),
            (10, 11,  44.0,  12.0,  -2.0,  84.0,  -14.0, 104.0),
        ]
        for idx_base, idx_tip, z_open, z_curl, x1_open, x1_curl, x2_open, x2_curl in finger_specs:
            stagger = (idx_base - 4) * 0.03
            cf = max(-0.35, min(1.0, c_clamped + stagger * max(0.0, c_clamped)))
            z_ang = lerp(z_curl, z_open, max(0.0, min(1.2, splay)))
            joints[idx_base]["r"][f] = author.euler([lerp(x1_open, x1_curl, cf), 0.0, z_ang])
            joints[idx_tip]["r"][f] = author.euler([lerp(x2_open, x2_curl, cf), 0.0, 0.0])

    # 04.nsbma: const diffuse/ambient (matching all vanilla IE3 effects) + per-frame alpha!
    ma_doc = {
        "format": "nsbma",
        "version": 1,
        "anims": [{
            "name": f"eff{ACT * 100 + 1:08d}",
            "frames": FRAMES,
            "flag": 1,
            "materials": [{
                "name": "godhand",
                "diffuse":  {"info": 0x2000 | FRAMES, "const": 0x7FFF},
                "ambient":  {"info": 0x2000 | FRAMES, "const": 0x7FFF},
                "specular": {"info": 0x2000 | FRAMES, "const": 0},
                "emission": {"info": 0x2000 | FRAMES, "const": 0},
                "alpha":    {"info": FRAMES, "data": alpha_track},
            }],
        }],
    }
    nsbma_bytes = nsbma.encode(ma_doc)

    nsbca_bytes = author.build_nsbca(f"eff{ACT * 100 + 1:08d}", FRAMES, joints)
    ctb_bytes = kit.clip_table([(_clip_name(nn, "ef"), s, e) for nn, s, e in ALL_CUTS], speed=SPEED)
    efct_bytes = b"EFCT_20070702" + bytes(19)

    pac_dir = DATA / "effect3d" / "eff" / f"eff{ACT * 100 + 1:08d}.pac"
    kit.write_pac(pac_dir, [
        ("00.efct", efct_bytes),
        ("01.nsbmd", nsbmd_bytes),
        ("02.ctb", ctb_bytes),
        ("03.nsbca", nsbca_bytes),
        ("04.nsbma", nsbma_bytes),
        ("05.bin", b""),
        ("06.bin", b""),
    ])
    return {"code": ACT * 100 + 1, "file": pac_dir.name}


# ---------------------------------------------------------------- decisive, one-directional Level-5 anime camera cuts!

# Off to the side, so the keeper stays in frame behind the hand through the clash and the crush.
CLASH_EYE = [-60.0, 17.0, -424.0]
CLASH_LOOK = [-1.0, 19.0, GK_Z + 30.0]


def camera_at_frame(f):
    if not is_fail_frame(f):
        t = f / KF
        if t < T_CUT1:
            # Cut 00 (1.20 s): Fast 0.68 s whip straight down the pitch from ball -> tight push-in on fist clench!
            u_whip = ease_out(span(t, 0.0, 0.68), 2.3)
            u_push = smooth(span(t, 0.68, T_CUT1))
            bpos = ball_pos_at(f)
            gk_fist = add3(right_fist_at(f), [1.2, 1.4, 0.0])
            eye = [
                lerp(8.0, -14.0, u_whip) - 3.0 * u_push,
                lerp(27.0, 14.2, u_whip) - 0.6 * u_push,
                lerp(-140.0, -456.0, u_whip) - 5.0 * u_push,
            ]
            look = lerp3(bpos, lerp3([0.0, 14.0, GK_Z], gk_fist, 0.45), smooth(span(t, 0.08, 0.64)))
            eye = add3(eye, shake(f, k(T_COIL_PEAK - 0.08), 1.4, decay=2.0, length=6))
            return eye, look

        if t < T_CUT2:
            # Cut 01 (1.02 s): HARD CUT to low 3/4 front-right angle -> snappy pull-back revealing the lunging keeper
            # + raised aligned arm + erupting giant glowing emerald hand!
            u_coil = smooth(span(t, T_CUT1, T_EMIT))
            u_pull = ease_out(span(t, T_EMIT, T_CUT2 - 0.04), 2.2)
            eye = [
                lerp(-26.0, -30.0, u_coil) + lerp(0.0, -12.0, u_pull),
                lerp(13.5, 12.5, u_coil) + lerp(0.0, 9.0, u_pull),
                lerp(-456.0, -452.0, u_coil) + lerp(0.0, 82.0, u_pull),
            ]
            look = [
                lerp(0.0, -1.0, u_pull),
                lerp(14.5, 22.0, u_pull),
                lerp(GK_Z + 6.0, GK_Z + 32.0, u_pull),
            ]
            eye = add3(eye, shake(f, k(T_STEP_PLANT), 2.8, decay=2.8, length=8))
            eye = add3(eye, shake(f, k(T_EMIT + 0.03), 5.0, decay=3.0, length=12))
            look = add3(look, shake(f, k(T_EMIT + 0.03), 2.2, decay=2.8, length=10))
            return eye, look

        if t < T_SPLIT:
            # Cut 02 (1.33 s):
            # 2.22..2.66 s: Brief 0.44 s punchy front-left hero showcase of the glowing hand & streaming light!
            # 2.66..3.55 s: SHARP SNAP CUT to crisp 3/4 side-clash angle as speedlines kick in and the ball
            #               rockets across the frame and SMASHES squarely onto the front of the palm (3.05 s)!
            if t < T_SHOT_RUSH:
                u = smooth(span(t, T_CUT2, T_SHOT_RUSH))
                eye = lerp3([34.0, 17.5, -366.0], [26.0, 19.5, -378.0], u)
                look = lerp3([-1.5, 23.0, GK_Z + 36.0], [-1.5, 23.5, GK_Z + 38.0], u)
                return eye, look
            u_imp = ease_out(span(t, T_SHOT_RUSH, T_IMPACT + 0.12), 1.7)
            eye = lerp3([-66.0, 19.5, -414.0], CLASH_EYE, u_imp)
            look = lerp3([-1.5, 19.5, GK_Z + 34.0], CLASH_LOOK, u_imp)
            eye = add3(eye, shake(f, k(T_IMPACT), 6.5, decay=3.4, length=14))
            look = add3(look, shake(f, k(T_IMPACT), 2.8, decay=3.0, length=12))
            if t >= T_IMPACT + 0.10:
                eye = add3(eye, [1.1 * math.sin(f * 24.0), 0.9 * math.cos(f * 20.0), 0.0])
            return eye, look

        if t < T_SUCC_HOLD:
            # Cut 03 (2.05 s — SUCCESS): Fierce 3/4 clash -> snappy camera punch-in on the lightning-fast 0.18 s
            # finger curl slam -> dead-stop impact jolt & emphatic 0.78 s clenched-fist hold -> smooth dissolve!
            u_clash = smooth(span(t, T_SPLIT, T_CURL_START))
            u_curl = ease_out(span(t, T_CURL_START, T_CURL_CLOSED), 2.3)
            u_hold = smooth(span(t, T_CURL_CLOSED, T_DISSIPATE_START))
            u_diss = smooth(span(t, T_DISSIPATE_START, T_SUCC_HOLD))

            eye1 = lerp3(CLASH_EYE, [-56.0, 15.0, -427.0], u_clash)
            eye2 = lerp3(eye1, [-56.0, 15.0, -422.0], u_curl)
            eye3 = lerp3(eye2, [-53.0, 15.0, -425.0], u_hold)
            eye = lerp3(eye3, [-25.0, 16.0, -444.0], u_diss)

            look = lerp3(CLASH_LOOK, [-1.0, 18.0, GK_Z + 31.0], u_curl)
            look = lerp3(look, [-0.5, 15.5, GK_Z + 10.0], u_diss)

            if t < T_DEAD_STOP:
                amp = 1.15 * (1.0 - 0.3 * u_curl)
                eye = add3(eye, [amp * math.sin(f * 25.0), amp * 0.8 * math.cos(f * 21.0), 0.0])
            eye = add3(eye, shake(f, k(T_DEAD_STOP), 5.2, decay=3.0, length=10))
            return eye, look

        # Cut 04 (1.40 s — SUCCESS): HARD CUT to clean, naturally-proportioned medium 3/4 hero shot (~46 u distance!)
        # framing Endou leaning forward in front of the real goal holding the stopped ball proudly at chest height!
        u = ease_out(span(t, T_SUCC_HOLD, T_END), 1.4)
        eye = lerp3([23.0, 16.0, -446.0], [18.0, 15.5, -452.0], u)
        bpos = right_catch_ball_at(f)
        look = lerp3([0.0, 14.8, GK_Z + 8.0], bpos, 0.36)
        eye = add3(eye, shake(f, k(T_CATCH_SNAP), 1.0, decay=1.8, length=5))
        return eye, look

    # Failure branch (03_1): Tight side-3/4 clash -> violent crystal shatter shake -> wide knockback reveal!
    dt = fail_dt(f)
    u_strain = smooth(span(dt, 0.0, FAIL_SHATTER_DT))
    u_after = ease_out(span(dt, FAIL_SHATTER_DT, FAIL_DUR), 1.85)
    eye = lerp3(CLASH_EYE, [-54.0, 15.0, -426.0], u_strain)
    eye = lerp3(eye, [16.0, 24.0, -346.0], u_after)
    look = lerp3(CLASH_LOOK, [14.0, 18.0, GK_Z + 12.0], u_after)
    eye = add3(eye, shake(f, F_FAIL_0 + k(FAIL_CRACK_DT), 3.6, decay=2.5, length=9))
    eye = add3(eye, shake(f, F_FAIL_0 + k(FAIL_SHATTER_DT), 8.5, decay=4.2, length=18))
    look = add3(look, shake(f, F_FAIL_0 + k(FAIL_SHATTER_DT), 3.8, decay=3.6, length=15))
    return eye, look


def camera_roll_at_frame(f):
    if not is_fail_frame(f):
        t = f / KF
        if t < T_CUT1:
            return lerp(-6.0, 3.0, smooth(span(t, 0.0, 0.82)))
        if t < T_CUT2:
            return lerp(4.5, -3.0, smooth(span(t, T_CUT1, T_CUT2 - 0.06)))
        if t < T_SHOT_RUSH:
            return -3.0
        if t < T_SPLIT:
            return 4.5
        if t < T_SUCC_HOLD:
            return lerp(4.5, 0.0, smooth(span(t, T_CURL_START, T_DISSIPATE_END)))
        return 0.0
    dt = fail_dt(f)
    return lerp(4.5, -10.0, ease_out(span(dt, FAIL_SHATTER_DT, FAIL_DUR), 1.7))


# ---------------------------------------------------------------- eff2: emerald dimension + live NSBTA scrolling light streams + wrist vortex + active glow (15 fps)

def build_eff2_pac():
    """Build eff10992002.pac with high-speed 05.nsbta UV-scrolling light streams, swirling aurora sky,
    wrist energy vortex, active pulsing halos, sustained impact rings, and dead-stop shockwaves."""
    textures = art.build_eff2_textures()
    parts = []
    scroll_specs = {}  # part_name -> (scroll_u, scroll_v)

    def add_part(name, tex, polys, poly_id=0, repeat=(False, False), alpha=29, depth_update=False, scroll=(0.0, 0.0)):
        parts.append({
            "name": name, "texture": tex, "polygons": polys,
            "alpha": alpha, "cull": "none", "polyId": poly_id, "depthUpdate": depth_update,
            "repeat": repeat,
        })
        if scroll != (0.0, 0.0):
            scroll_specs[name] = scroll

    # 0) SPECIAL BACKGROUND: 100% SOLID OPAQUE cosmic emerald aurora sky dome (slowly swirling via NSBTA!)
    add_part("bg_dome", "uh_bg", art.sky_cylinder_backdrop(radius=168.0, y_bottom=-10.0, y_top=175.0, segs=16),
             poly_id=1, repeat=(True, False), alpha=31, depth_update=True, scroll=(0.07, 0.0))
    add_part("g_aura", "uh_ring", art.quad_xz(62.0, 62.0), poly_id=2)
    # Surging energy projection beam connecting keeper's open right hand straight into the glowing hand's wrist!
    add_part("arm_link", "uh_str_a", art.ray_quad(1.0, 9.0), poly_id=3, repeat=(False, True), scroll=(0.0, -3.2))

    # 0b) Compact glowing wrist energy vortex connecting arm seamlessly into the hand's wrist (never fogs keeper!)
    add_part("wr_fl", "uh_core", art.quad_xy(18.0, 18.0), poly_id=4)
    add_part("wr_sw", "uh_swirl", art.quad_xy(24.0, 24.0), poly_id=5)

    # 1) Fist charge core + 3 charge spiral arcs (Cut 00)
    add_part("fist_core", "uh_core", art.quad_xy(13.0, 13.0), poly_id=6)
    for i in range(3):
        add_part(f"chg_sw{i}", "uh_swirl", art.quad_xy(15.0, 15.0), poly_id=7 + i)

    # 2) Emission flash + ground step shockwave ring + wrist burst ring (Cut 01)
    add_part("emit_fl", "uh_core", art.quad_xy(30.0, 30.0), poly_id=10)
    add_part("step_rg", "uh_ring", art.quad_xz(24.0, 24.0), poly_id=11)
    add_part("emit_rg", "uh_ring", art.quad_xy(34.0, 34.0), poly_id=12)

    # 3) Radiant starburst halos strictly BEHIND the solid 3D hand (30 total parts in eff2 <= 31-part engine limit!)
    add_part("h_halo1", "uh_halo", art.quad_xy(50.0, 50.0), poly_id=13)
    add_part("h_halo2", "uh_halo", art.quad_xy(38.0, 38.0), poly_id=14)

    # 4) 10 HIGH-SPEED UV-SCROLLING POURING WAVY STREAMS OF LIGHT (live NSBTA scrolling outward!)
    stream_specs = [
        ("str0", "uh_str_a", [-15.0,  24.0, -3.0], [ 12.0,  16.0,  42.0], 78.0, 13.5, 5.8, 3.6, 0.0, -2.6),
        ("str1", "uh_str_b", [ -1.0,  29.0, -3.0], [ -6.0, -10.0,   4.0], 82.0, 14.5, 6.2, 3.8, 1.2, -3.1),
        ("str2", "uh_str_a", [ 14.0,  22.0, -3.0], [ 10.0, -20.0, -46.0], 76.0, 13.5, 5.6, 3.4, 2.4, -2.8),
        ("str3", "uh_str_b", [-19.0,   7.0, -2.0], [  8.0,  24.0,  82.0], 74.0, 13.0, 5.2, 3.2, 3.6, -2.5),
        ("str4", "uh_str_a", [ 19.0,   5.0, -2.0], [  6.0, -24.0, -82.0], 70.0, 13.0, 5.0, 3.2, 4.8, -2.9),
        ("str5", "uh_str_b", [ -8.0, -10.0, -3.0], [-12.0,  14.0, 134.0], 64.0, 12.0, 4.6, 2.8, 5.7, -2.4),
        ("str6", "uh_str_b", [-13.0,  19.0,  1.5], [ 24.0,  18.0,  58.0], 62.0, 11.0, 4.5, 3.0, 0.6, -3.3),
        ("str7", "uh_str_a", [ 12.0,  18.0,  1.5], [ 22.0, -18.0, -58.0], 60.0, 11.0, 4.4, 3.0, 2.0, -3.0),
        ("str8", "uh_str_b", [-15.0,  -1.0,  1.5], [ 18.0,  22.0, 102.0], 56.0, 10.5, 4.2, 2.8, 3.3, -2.7),
        ("str9", "uh_str_a", [  5.0,  26.0,  1.5], [ 24.0,   4.0, -22.0], 64.0, 11.5, 4.6, 3.0, 4.4, -3.4),
    ]
    for idx, (nm, tx, _, _, ln, wd, wx, wz, ph, spd) in enumerate(stream_specs):
        add_part(nm, tx, art.curved_stream_ribbon(ln, wd, wx, wz, cycles=1.6, phase=ph, segs=7),
                 poly_id=15 + idx, repeat=(False, True), scroll=(0.0, spd))

    # 5) 6 Evenly-spaced radial god-rays flaring outward from behind the hand's perimeter (30 parts total <= 31!)
    ray_specs = [
        ("ray0",   15.0, 20.0,  10.0, 68.0, 8.8, 0.0),
        ("ray1",   75.0, 18.0,  -8.0, 62.0, 8.2, 1.0),
        ("ray2",  135.0, 17.0,  12.0, 56.0, 7.8, 2.1),
        ("ray3", -165.0, 16.0, -10.0, 52.0, 7.5, 3.1),
        ("ray4", -105.0, 18.0,  10.0, 62.0, 8.2, 4.2),
        ("ray5",  -45.0, 20.0,  -8.0, 66.0, 8.6, 5.2),
    ]
    for idx, (nm, _, _, _, ln, wd, _) in enumerate(ray_specs):
        add_part(nm, "uh_ray", art.ray_quad(ln, wd), poly_id=25 + idx)

    nsbmd_bytes = effectmodel.build(f"eff{ACT * 100 + 2:08d}", parts, textures)

    joint_map = {"out": {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[1.0, 1.0, 1.0]] * EF_FRAMES}}
    alphas = {}
    for pt in parts:
        joint_map[pt["name"]] = {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[0.0, 0.0, 0.0]] * EF_FRAMES}
        alphas[pt["name"]] = [0] * EF_FRAMES

    def set_part(name, ef, pos, rot, sc, a, max_a=29):
        if a <= 0 or (isinstance(sc, (int, float)) and sc <= 1e-4):
            joint_map[name]["s"][ef] = [0.0, 0.0, 0.0]
            alphas[name][ef] = 0
            return
        joint_map[name]["t"][ef] = list(pos)
        joint_map[name]["r"][ef] = rot
        joint_map[name]["s"][ef] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        alphas[name][ef] = max(0, min(max_a, round(a)))

    for ef in range(EF_FRAMES):
        mf = ef_to_main_frame(ef)
        fail = ef >= EF_FAIL_0
        t = (T_SPLIT + (ef - EF_FAIL_0) / EF_KF) if fail else (ef / EF_KF)
        dt = (ef - EF_FAIL_0) / EF_KF if fail else 0.0
        eye, _ = camera_at_frame(mf)
        fist = right_fist_at(mf)
        bpos = ball_pos_at(mf)
        _, _, h_sc, palm, palm_front, wrist_w, _, _, h_alpha, glow_01 = hand_state_at(mf)

        # ---- 0) SPECIAL EMERALD DIMENSION BACKDROP & GROUND AURA ----
        if not fail:
            bg_env = ease_out(span(t, T_EMIT - 0.06, T_EMIT + 0.30), 1.8) * (1.0 - smooth(span(t, T_DISSIPATE_START + 0.04, T_DISSIPATE_END + 0.04)))
        else:
            bg_env = 1.0 - smooth(span(dt, FAIL_SHATTER_DT + 0.68, FAIL_DUR))

        if bg_env > 0.02:
            dome_pos = [0.0, 0.0, GK_Z + 70.0]
            set_part("bg_dome", ef, dome_pos, author.euler([0.0, t * 6.0, 0.0]), 1.0, 31 if bg_env >= 0.90 else 30 * bg_env, max_a=31)
            ga_pos = [0.0, 1.2, GK_Z + 20.0]
            set_part("g_aura", ef, ga_pos, author.euler([0.0, t * 52.0, 0.0]), (0.85 + 0.16 * math.sin(t * 10.0)) * bg_env, 24 * bg_env)

        # ---- 0b) Surging energy beam & wrist vortex connecting Endou's hand seamlessly into the giant emerald hand ----
        if not fail and T_EMIT <= t <= T_DISSIPATE_START and h_sc > 0.20:
            l_env = ease_out(span(t, T_EMIT, T_EMIT + 0.14), 1.8) * (1.0 - smooth(span(t, T_CURL_CLOSED, T_DISSIPATE_START)))
            d_vec = sub3(wrist_w, fist)
            dist = math.sqrt(sum(c * c for c in d_vec))
            if l_env > 0.02 and dist > 2.0:
                set_part("arm_link", ef, fist, kit.ribbon(fist, wrist_w, eye), [0.80 + 0.18 * glow_01, dist + 2.0, 0.80 + 0.18 * glow_01], 21 * l_env)
            if l_env > 0.02:
                s_r = h_sc / HAND_SCALE_HERO
                set_part("wr_fl", ef, wrist_w, kit.billboard(wrist_w, eye, spin=t * 140.0), (0.78 + 0.18 * glow_01) * s_r, 17 * l_env)
                set_part("wr_sw", ef, wrist_w, kit.billboard(wrist_w, eye, spin=-t * 240.0), (0.85 + 0.15 * math.sin(t * 14.0)) * s_r, 20 * l_env)

        # ---- 1) Fist charge core + 3 spiral arcs (Cut 00) ----
        if not fail and T_COIL_START - 0.08 <= t <= T_EMIT + 0.10:
            env = smooth(span(t, T_COIL_START, T_COIL_PEAK - 0.16)) * (1.0 - smooth(span(t, T_EMIT, T_EMIT + 0.10)))
            sc_c = (0.50 + 0.72 * env) * (0.90 + 0.14 * math.sin(t * 28.0))
            set_part("fist_core", ef, fist, kit.billboard(fist, eye, spin=t * 160.0), sc_c, 28 * env)
            for i in range(3):
                ang = t * (310.0 + i * 65.0) + i * 120.0
                r_sw = (1.35 - 0.56 * env) * (0.85 + 0.22 * math.sin(t * 12.0 + i * 2.1))
                set_part(f"chg_sw{i}", ef, fist, kit.billboard(fist, eye, spin=ang), r_sw * env, 26 * env)

        # ---- 2) Step shockwave ring & emission burst (Cut 01) ----
        if not fail and T_STEP_PLANT - 0.02 <= t <= T_STEP_PLANT + 0.42:
            u = span(t, T_STEP_PLANT, T_STEP_PLANT + 0.42)
            set_part("step_rg", ef, [3.1, 1.5, GK_Z + 7.5 + 4.1], author.euler([0.0, u * 95.0, 0.0]), lerp(0.35, 2.4, ease_out(u, 2.0)), 26 * (1.0 - ease_in(u, 1.3)))

        if not fail and T_EMIT - 0.02 <= t <= T_EMIT + 0.34:
            u = span(t, T_EMIT, T_EMIT + 0.34)
            set_part("emit_fl", ef, palm, kit.billboard(palm, eye, spin=t * 190.0), lerp(0.45, 2.2, ease_out(u, 2.4)), 24 * (1.0 - ease_in(u, 1.5)))
            set_part("emit_rg", ef, palm, author.euler([0.0, 0.0, u * 120.0]), lerp(0.35, 2.9, ease_out(u, 1.9)), 24 * (1.0 - ease_in(u, 1.3)))

        # ---- 3) ACTIVE PULSING RADIANT GLOW HALOS STRICTLY BEHIND SOLID HAND + 10 SCROLLING LIGHT STREAMS + 10 GOD-RAYS ----
        hand_vis = (h_alpha / 31.0) if h_sc > 0.18 else 0.0
        if hand_vis > 0.02:
            s_ratio = h_sc / HAND_SCALE_HERO
            view_dir = unit(sub3(eye, palm))
            # Place compact halos strictly BEHIND the upper hand along view_dir so the hand glows without fogging Endou!
            p_glow = 0.90 + 0.22 * glow_01
            halo1_p = add3(palm, add3([0.0, 3.5, 0.0], scale3(view_dir, -10.5)))
            halo2_p = add3(palm, add3([0.0, 2.5, 0.0], scale3(view_dir, -7.5)))
            set_part("h_halo1", ef, halo1_p, kit.billboard(halo1_p, eye, spin=t * 42.0), 1.15 * s_ratio * p_glow, (13 + 6 * glow_01) * hand_vis)
            set_part("h_halo2", ef, halo2_p, kit.billboard(halo2_p, eye, spin=-t * 68.0), 1.05 * s_ratio * (0.94 + 0.20 * glow_01), (15 + 6 * glow_01) * hand_vis)

            if not fail:
                s_env = ease_out(span(t, T_EMIT + 0.08, T_HAND_OPEN + 0.12), 1.7) * (1.0 - smooth(span(t, T_DISSIPATE_START - 0.10, T_DISSIPATE_START + 0.12)))
            else:
                s_env = 1.0 if dt < FAIL_SHATTER_DT else 0.0

            if s_env > 0.02:
                for nm, _, off, eul, _, _, _, _, ph, _ in stream_specs:
                    anc = add3(palm, scale3(off, s_ratio))
                    sway_x = 12.0 * math.sin(t * 5.8 + ph)
                    sway_z = 14.0 * math.cos(t * 5.0 + ph * 1.3)
                    rot = author.euler([eul[0] + sway_x, eul[1], eul[2] + sway_z])
                    len_pulse = 0.92 + 0.24 * math.sin(t * 7.5 + ph)
                    set_part(nm, ef, anc, rot, [0.95 * s_ratio, len_pulse * s_ratio * s_env, 0.95 * s_ratio], 26 * s_env * hand_vis)

                # On DEAD-STOP hold, flare the god-rays outward like blazing beams bursting between the clenched fingers!
                stop_boost = 1.0 + 0.65 * pulse(t, T_DEAD_STOP + 0.06, 0.04, 0.38) if not fail else 1.0
                for nm, ang_z, rad, tilt_x, _, _, ph in ray_specs:
                    rad_r = math.radians(ang_z + t * 18.0)
                    anc = add3(palm, add3([math.sin(-rad_r) * rad * s_ratio, math.cos(rad_r) * rad * s_ratio + 2.5, 0.0], scale3(view_dir, -6.5)))
                    flicker = 0.72 + 0.38 * (0.5 + 0.5 * math.sin(t * 22.0 + ph))
                    rot = author.euler([tilt_x, 0.0, ang_z + t * 18.0 + 5.0 * math.sin(t * 8.0 + ph)])
                    set_part(nm, ef, anc, rot, [0.88 * s_ratio, flicker * stop_boost * s_ratio * s_env, 0.88 * s_ratio], min(27, 22 * stop_boost) * s_env * flicker * hand_vis)

    nsbca_bytes = author.build_nsbca(f"eff{ACT * 100 + 2:08d}", EF_FRAMES, [joint_map["out"]] + [joint_map[p["name"]] for p in parts])
    ma_doc = {
        "format": "nsbma",
        "version": 1,
        "anims": [{
            "name": f"eff{ACT * 100 + 2:08d}",
            "frames": EF_FRAMES,
            "flag": 1,
            "materials": [{
                "name": p["name"],
                "diffuse":  {"info": 8345, "const": 0x7FFF},
                "ambient":  {"info": 8345, "const": 0x7FFF},
                "specular": {"info": 8345, "const": 0},
                "emission": {"info": 8345, "const": 0},
                "alpha":    {"info": EF_FRAMES, "data": alphas[p["name"]]},
            } for p in parts],
        }],
    }
    nsbma_bytes = nsbma.encode(ma_doc)

    # 05.nsbta: HIGH-SPEED UV SCROLLING on all 10 light streams, arm energy beam, and emerald aurora sky!
    ta_mats = []
    for nm, (su, sv) in scroll_specs.items():
        mat = {
            "name": nm,
            "scaleS":   {"last": EF_FRAMES, "flags": 48, "const": 4096},
            "scaleT":   {"last": EF_FRAMES, "flags": 48, "const": 4096},
            "rotation": {"last": EF_FRAMES, "flags": 32, "const": 0x10000000},
            "transS":   {"last": EF_FRAMES, "flags": 0, "data": [round((su * (ef / EF_KF)) * 4096) for ef in range(EF_FRAMES)]} if su else {"last": EF_FRAMES, "flags": 48, "const": 0},
            "transT":   {"last": EF_FRAMES, "flags": 0, "data": [round((sv * (ef / EF_KF)) * 4096) for ef in range(EF_FRAMES)]} if sv else {"last": EF_FRAMES, "flags": 48, "const": 0},
        }
        ta_mats.append(mat)
    nsbta_bytes = nsbta.encode({
        "format": "nsbta",
        "version": 1,
        "anims": [{"name": f"eff{ACT * 100 + 2:08d}", "frames": EF_FRAMES, "flag": 1, "mode": 3, "materials": ta_mats}],
    })

    ctb_bytes = kit.clip_table([(_clip_name(nn, "ef"), s, e) for nn, s, e in EF_ALL_CUTS], speed=EF_SPEED)
    efct_bytes = b"EFCT_20070702" + bytes(19)

    pac_dir = DATA / "effect3d" / "eff" / f"eff{ACT * 100 + 2:08d}.pac"
    kit.write_pac(pac_dir, [
        ("00.efct", efct_bytes),
        ("01.nsbmd", nsbmd_bytes),
        ("02.ctb", ctb_bytes),
        ("03.nsbca", nsbca_bytes),
        ("04.nsbma", nsbma_bytes),
        ("05.nsbta", nsbta_bytes),
        ("06.bin", b""),
    ])
    return {"code": ACT * 100 + 2, "file": pac_dir.name}


# ---------------------------------------------------------------- eff3: Failure shatter cracks + 24 shining 3D energy shards (15 fps)

def build_eff3_pac():
    """Build eff10992003.pac (29 parts <= 31-part limit): Failure palm fracture cracks, shatter supernova burst,
    and 24 sharp 3D faceted emerald & mint-white shining energy shards exploding radially."""
    textures = art.build_eff3_textures()
    parts = []

    def add_part(name, tex, polys, poly_id=0):
        parts.append({
            "name": name, "texture": tex, "polygons": polys,
            "alpha": 29, "cull": "none", "polyId": poly_id, "depthUpdate": False,
        })

    for i in range(3):
        add_part(f"crk{i}", "uh_crack", art.quad_xy(26.0, 44.0), poly_id=1 + i)

    add_part("sh_core", "uh_score", art.quad_xy(58.0, 58.0), poly_id=4)
    add_part("sh_ring", "uh_sring", art.quad_xy(62.0, 62.0), poly_id=5)

    shard_specs = []
    for i in range(24):
        ang = (i / 24.0) * 2.0 * math.pi + 0.19 * math.sin(i * 3.7)
        ring_r = 4.5 + (i % 4) * 5.8
        ox = math.cos(ang) * ring_r * 0.95
        oy = math.sin(ang) * ring_r * 1.25 + 3.0
        oz = ((i % 3) - 1) * 3.5

        speed = 64.0 + (i % 5) * 22.0 + (16.0 if i % 2 == 0 else 0.0)
        vx = math.cos(ang) * speed * (0.95 + 0.25 * math.sin(i * 2.3))
        vy = math.sin(ang) * speed * 0.88 + 26.0 + (i % 3) * 14.0
        vz = 42.0 * math.cos(i * 1.9) + (28.0 if i % 4 == 0 else -16.0)

        length = 10.5 + (i % 4) * 4.2
        width = 4.6 + (i % 3) * 1.8
        thick = 2.8 + (i % 2) * 1.2
        asym = 0.22 if i % 2 == 0 else -0.18
        tex = "uh_shd_b" if i % 2 == 0 else "uh_shd_a"

        spin = (
            (340.0 + (i % 5) * 95.0) * (1 if i % 2 == 0 else -1),
            (280.0 + (i % 4) * 110.0) * (1 if i % 3 == 0 else -1),
            (410.0 + (i % 3) * 120.0),
        )
        nm = f"shd{i:02d}"
        add_part(nm, tex, art.crystal_shard_mesh(length, width, thick, asym), poly_id=6 + i)
        shard_specs.append((nm, (ox, oy, oz), (vx, vy, vz), spin, i * 0.85))

    nsbmd_bytes = effectmodel.build(f"eff{ACT * 100 + 3:08d}", parts, textures)

    joint_map = {"out": {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[1.0, 1.0, 1.0]] * EF_FRAMES}}
    alphas = {}
    for pt in parts:
        joint_map[pt["name"]] = {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[0.0, 0.0, 0.0]] * EF_FRAMES}
        alphas[pt["name"]] = [0] * EF_FRAMES

    def set_part(name, ef, pos, rot, sc, a):
        if a <= 0 or (isinstance(sc, (int, float)) and sc <= 1e-4):
            joint_map[name]["s"][ef] = [0.0, 0.0, 0.0]
            alphas[name][ef] = 0
            return
        joint_map[name]["t"][ef] = list(pos)
        joint_map[name]["r"][ef] = rot
        joint_map[name]["s"][ef] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        alphas[name][ef] = max(0, min(29, round(a)))

    shatter_center = [HAND_PALM_HERO[0], HAND_PALM_HERO[1] - 1.0, HAND_PALM_HERO[2] - 13.5]
    # The burst starts on the 15 fps key before the 30 fps hand disappears.
    burst = int(FAIL_SHATTER_DT * EF_KF) / EF_KF

    for ef in range(EF_FAIL_0, EF_FRAMES):
        mf = ef_to_main_frame(ef)
        dt = (ef - EF_FAIL_0) / EF_KF
        eye, _ = camera_at_frame(mf)

        if FAIL_CRACK_DT <= dt <= FAIL_SHATTER_DT + 0.08:
            u = span(dt, FAIL_CRACK_DT, FAIL_SHATTER_DT)
            _, _, _, _, palm_front_now, _, _, _, _, _ = hand_state_at(mf)
            cpos = add3(palm_front_now if dt < FAIL_SHATTER_DT else shatter_center, [0.0, 0.0, 1.2])
            for i in range(3):
                ang_z = -38.0 + i * 42.0
                sc_c = lerp(0.35, 1.45, ease_out(u, 2.0)) * (1.0 if dt < FAIL_SHATTER_DT else 1.35)
                set_part(f"crk{i}", ef, cpos, author.euler([0.0, 0.0, ang_z]), sc_c, 29)

        if burst <= dt <= FAIL_SHATTER_DT + 0.62:
            u = span(dt, burst, FAIL_SHATTER_DT + 0.62)
            set_part("sh_core", ef, shatter_center, kit.billboard(shatter_center, eye, spin=u * 210.0),
                     lerp(0.60, 3.4, ease_out(u, 2.4)), 29 * (1.0 - ease_in(u, 1.45)))
            set_part("sh_ring", ef, shatter_center, author.euler([0.0, 0.0, u * 140.0]),
                     lerp(0.45, 3.8, ease_out(u, 2.0)), 29 * (1.0 - ease_in(u, 1.25)))

        if dt >= burst:
            tau = dt - burst
            drag_t = (1.0 - math.exp(-tau * 1.45)) / 1.45
            fade = 1.0 - ease_in(span(tau, 0.72, FAIL_DUR - FAIL_SHATTER_DT), 1.4)
            for nm, (ox, oy, oz), (vx, vy, vz), (sx, sy, sz), ph in shard_specs:
                px = shatter_center[0] + ox + vx * drag_t
                py = max(2.0, shatter_center[1] + oy + vy * drag_t - 40.0 * tau * tau)
                pz = shatter_center[2] + oz + vz * drag_t
                rot = author.euler([sx * tau + ph * 57.0, sy * tau + ph * 31.0, sz * tau])
                glint = 0.74 + 0.26 * math.sin(tau * 30.0 + ph * 3.0)
                sc_s = (1.00 + 0.25 * glint) * lerp(1.0, 0.55, span(tau, 0.55, FAIL_DUR - FAIL_SHATTER_DT))
                set_part(nm, ef, [px, py, pz], rot, sc_s, 29 * fade * (0.78 + 0.22 * glint))

    nsbca_bytes = author.build_nsbca(f"eff{ACT * 100 + 3:08d}", EF_FRAMES, [joint_map["out"]] + [joint_map[p["name"]] for p in parts])
    ma_doc = {
        "format": "nsbma",
        "version": 1,
        "anims": [{
            "name": f"eff{ACT * 100 + 3:08d}",
            "frames": EF_FRAMES,
            "flag": 1,
            "materials": [{
                "name": p["name"],
                "diffuse":  {"info": 0x2000 | EF_FRAMES, "const": 0x7FFF},
                "ambient":  {"info": 0x2000 | EF_FRAMES, "const": 0x7FFF},
                "specular": {"info": 0x2000 | EF_FRAMES, "const": 0},
                "emission": {"info": 0x2000 | EF_FRAMES, "const": 0},
                "alpha":    {"info": EF_FRAMES, "data": alphas[p["name"]]},
            } for p in parts],
        }],
    }
    nsbma_bytes = nsbma.encode(ma_doc)
    ctb_bytes = kit.clip_table([(_clip_name(nn, "ef"), s, e) for nn, s, e in EF_ALL_CUTS], speed=EF_SPEED)
    efct_bytes = b"EFCT_20070702" + bytes(19)

    pac_dir = DATA / "effect3d" / "eff" / f"eff{ACT * 100 + 3:08d}.pac"
    kit.write_pac(pac_dir, [
        ("00.efct", efct_bytes),
        ("01.nsbmd", nsbmd_bytes),
        ("02.ctb", ctb_bytes),
        ("03.nsbca", nsbca_bytes),
        ("04.nsbma", nsbma_bytes),
        ("05.bin", b""),
        ("06.bin", b""),
    ])
    return {"code": ACT * 100 + 3, "file": pac_dir.name}


def build_eff4_pac():
    """Build eff10992004.pac (30 parts <= 31-part engine limit — 100% of parts render!):
      - Sustained ball-to-palm impact shockwaves & dead-stop lock ring
      - Recall dissipation swirls & radiant double energy ring blooming from keeper's hand in Cut 04
      - 9 subtle kinetic power particles spraying from the ball during collision & sustained hold
      - 11 mystical floating emerald stardust orbs & 4-point diamond glints throughout the entire move."""
    textures = art.build_eff4_textures()
    parts = []

    def add_part(name, tex, polys, poly_id=0):
        parts.append({
            "name": name, "texture": tex, "polygons": polys,
            "alpha": 29, "cull": "none", "polyId": poly_id, "depthUpdate": False,
        })

    # 1) Ball-to-palm impact shockwaves & contact flash (3 parts)
    add_part("imp_rg1", "uh_ering", art.quad_xy(34.0, 34.0), poly_id=1)
    add_part("imp_rg2", "uh_sring", art.quad_xy(30.0, 30.0), poly_id=2)
    add_part("imp_fl",  "uh_core",  art.quad_xy(18.0, 18.0), poly_id=3)

    # 2) Emphatic DEAD-STOP shockwave ring & burst (2 parts)
    add_part("stop_rg", "uh_sring", art.quad_xy(48.0, 48.0), poly_id=4)
    add_part("stop_fl", "uh_core",  art.quad_xy(26.0, 26.0), poly_id=5)

    # 3) Recall dissipation swirls + Cut 04 hand-recall double energy ring + victory glint (5 parts)
    add_part("dis_sw0",  "uh_swirl", art.quad_xy(24.0, 24.0), poly_id=6)
    add_part("dis_sw1",  "uh_swirl", art.quad_xy(20.0, 20.0), poly_id=7)
    add_part("rec_rg1",  "uh_ering", art.quad_xy(24.0, 24.0), poly_id=8)
    add_part("rec_rg2",  "uh_sring", art.quad_xy(18.0, 18.0), poly_id=9)
    add_part("catch_gl", "uh_glint", art.quad_xy(13.0, 13.0), poly_id=10)

    # 4) 9 subtle kinetic power particles spraying radially from the ball during impact & sustained hold (9 parts)
    ball_pt_specs = []
    for i in range(9):
        nm = f"bp{i:02d}"
        tex = "uh_glint" if i % 2 == 0 else "uh_mote"
        sz = 6.4 if i % 2 == 0 else 5.6
        add_part(nm, tex, art.quad_xy(sz, sz), poly_id=11 + i)
        ang = (i / 9.0) * 2.0 * math.pi + 0.22 * math.sin(i * 2.7)
        period = 0.36 + (i % 3) * 0.07
        phase = (i / 9.0) * period
        speed = 19.0 + (i % 3) * 7.0
        z_kick = 3.0 + (i % 3) * 2.2
        ball_pt_specs.append((nm, ang, period, phase, speed, z_kick))

    # 5) 11 mystical floating emerald stardust orbs & shimmering diamond glints throughout the move (11 parts)
    myst_specs = []
    for i in range(11):
        nm = f"mp{i:02d}"
        tex = "uh_mote" if i % 3 != 0 else "uh_glint"
        sz = 7.4 if i % 3 != 0 else 6.8
        add_part(nm, tex, art.quad_xy(sz, sz), poly_id=20 + i)
        ang0 = (i / 11.0) * 2.0 * math.pi + 0.31 * math.cos(i * 1.9)
        r_mult = 0.42 + 0.58 * ((i * 7) % 11) / 10.0
        y_off = ((i * 5) % 11) / 10.0
        spd_ang = (0.72 + (i % 4) * 0.28) * (1 if i % 2 == 0 else -1)
        rise_spd = 8.0 + (i % 4) * 3.2
        myst_specs.append((nm, ang0, r_mult, y_off, spd_ang, rise_spd, i * 1.13))

    assert len(parts) <= 30, f"eff4 has {len(parts)} parts (must be <= 30 so all nodes 0..30 render on DS)"
    nsbmd_bytes = effectmodel.build(f"eff{ACT * 100 + 4:08d}", parts, textures)

    joint_map = {"out": {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[1.0, 1.0, 1.0]] * EF_FRAMES}}
    alphas = {}
    for pt in parts:
        joint_map[pt["name"]] = {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[0.0, 0.0, 0.0]] * EF_FRAMES}
        alphas[pt["name"]] = [0] * EF_FRAMES

    def set_part(name, ef, pos, rot, sc, a):
        if a <= 0 or (isinstance(sc, (int, float)) and sc <= 1e-4):
            joint_map[name]["s"][ef] = [0.0, 0.0, 0.0]
            alphas[name][ef] = 0
            return
        joint_map[name]["t"][ef] = list(pos)
        joint_map[name]["r"][ef] = rot
        joint_map[name]["s"][ef] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        alphas[name][ef] = max(0, min(29, round(a)))

    shatter_center = [HAND_PALM_HERO[0], HAND_PALM_HERO[1] - 1.0, HAND_PALM_HERO[2] - 13.5]

    for ef in range(EF_FRAMES):
        mf = ef_to_main_frame(ef)
        fail = ef >= EF_FAIL_0
        t = (T_SPLIT + (ef - EF_FAIL_0) / EF_KF) if fail else (ef / EF_KF)
        dt = (ef - EF_FAIL_0) / EF_KF if fail else 0.0
        eye, _ = camera_at_frame(mf)
        fist = right_fist_at(mf)
        bpos = ball_pos_at(mf)
        _, _, h_sc, palm, palm_front, _, _, _, _, _ = hand_state_at(mf)

        # ---- 1) SUSTAINED BALL-TO-PALM IMPACT SHOCKWAVES ----
        if T_IMPACT - 0.02 <= t <= T_CURL_CLOSED and (not fail or dt < FAIL_SHATTER_DT):
            clash_env = 1.0 - smooth(span(t, T_CURL_START, T_CURL_CLOSED))
            cpos = add3(palm_front, [0.0, 0.0, 2.2])
            for idx_r, period, phase in ((1, 0.34, 0.0), (2, 0.34, 0.17)):
                tau = t - T_IMPACT + phase
                if tau >= 0.0:
                    u_r = (tau % period) / period
                    set_part(f"imp_rg{idx_r}", ef, cpos, author.euler([0.0, 0.0, u_r * 130.0 + idx_r * 45.0]),
                             lerp(0.24, 1.85, ease_out(u_r, 1.9)), 24 * (1.0 - ease_in(u_r, 1.25)) * clash_env)
            fl_sc = (0.55 + 0.25 * math.sin(t * 42.0)) * clash_env + 0.70 * pulse(t, T_IMPACT + 0.04, 0.03, 0.14)
            set_part("imp_fl", ef, add3(cpos, [0.0, 0.0, 0.5]), kit.billboard(cpos, eye, spin=-t * 210.0), fl_sc, 21 * clash_env)

        # ---- 2) EMPHATIC DEAD-STOP LOCK SHOCKWAVE ----
        if not fail and T_DEAD_STOP - 0.02 <= t <= T_DEAD_STOP + 0.38:
            u = span(t, T_DEAD_STOP, T_DEAD_STOP + 0.38)
            spos = add3(palm_front, [0.0, 0.0, 2.4])
            set_part("stop_rg", ef, spos, author.euler([0.0, 0.0, u * 125.0]), lerp(0.32, 2.5, ease_out(u, 2.1)), 25 * (1.0 - ease_in(u, 1.3)))
            if u < 0.45:
                uf = u / 0.45
                set_part("stop_fl", ef, spos, kit.billboard(spos, eye, spin=uf * 140.0), lerp(0.40, 1.45, ease_out(uf, 2.4)), 20 * (1.0 - ease_in(uf, 1.5)))

        # ---- 3) RECALL DISSIPATION SWIRLS + CUT 04 HAND-RECALL DOUBLE ENERGY RING + VICTORY GLINT ----
        if not fail and T_DISSIPATE_START - 0.10 <= t <= T_SUCC_HOLD + 0.12:
            u_sw = smooth(span(t, T_DISSIPATE_START - 0.10, T_DISSIPATE_START + 0.10)) * (1.0 - smooth(span(t, T_DISSIPATE_END - 0.10, T_SUCC_HOLD + 0.10)))
            if u_sw > 0.02:
                u_in = span(t, T_DISSIPATE_START, T_SUCC_HOLD + 0.10)
                for i in range(2):
                    ang = t * (270.0 + i * 95.0) + i * 160.0
                    set_part(f"dis_sw{i}", ef, bpos, kit.billboard(bpos, eye, spin=ang), lerp(1.30, 0.36, u_in), 22 * u_sw)

        if not fail and T_SUCC_HOLD - 0.04 <= t <= T_SUCC_HOLD + 0.80:
            u1 = span(t, T_SUCC_HOLD - 0.02, T_SUCC_HOLD + 0.68)
            u2 = span(t, T_SUCC_HOLD + 0.07, T_SUCC_HOLD + 0.78)
            ring_center = add3(lerp3(fist, bpos, 0.48), [0.0, 0.0, 0.4])
            if 0.0 < u1 < 1.0:
                sc1 = lerp(0.24, 1.95, ease_out(u1, 2.1))
                a1 = 26 * math.sin(min(1.0, u1 * 3.5) * math.pi * 0.5) * (1.0 - ease_in(u1, 1.35))
                set_part("rec_rg1", ef, ring_center, kit.billboard(ring_center, eye, spin=u1 * 115.0), sc1, a1)
            if 0.0 < u2 < 1.0:
                sc2 = lerp(0.20, 1.55, ease_out(u2, 2.0))
                a2 = 22 * math.sin(min(1.0, u2 * 3.5) * math.pi * 0.5) * (1.0 - ease_in(u2, 1.4))
                set_part("rec_rg2", ef, ring_center, kit.billboard(ring_center, eye, spin=-u2 * 145.0), sc2, a2)

        if not fail and T_CATCH_SNAP - 0.02 <= t <= T_CATCH_SNAP + 0.44:
            u = span(t, T_CATCH_SNAP - 0.02, T_CATCH_SNAP + 0.44)
            gpos = add3(bpos, [0.0, 0.3, 2.4])
            set_part("catch_gl", ef, gpos, kit.billboard(gpos, eye, spin=u * 70.0), math.sin(u * math.pi) ** 0.75 * 1.15, 25 * math.sin(u * math.pi))

        # ---- 4) SUBTLE KINETIC POWER PARTICLES SPRAYING FROM THE BALL DURING COLLISION & SUSTAINED HOLD ----
        in_ball_clash = (
            (not fail and T_IMPACT - 0.02 <= t <= T_DISSIPATE_START + 0.08)
            or (fail and dt < FAIL_SHATTER_DT)
        )
        if in_ball_clash:
            if not fail:
                clash_pow = 1.0 - 0.55 * smooth(span(t, T_CURL_START, T_DEAD_STOP + 0.06))
                stop_burst = pulse(t, T_DEAD_STOP + 0.02, 0.03, 0.24)
                fade_out = 1.0 - smooth(span(t, T_DISSIPATE_START - 0.18, T_DISSIPATE_START + 0.08))
                env_bp = max(0.0, (clash_pow + 0.65 * stop_burst) * fade_out)
            else:
                env_bp = 1.15

            if env_bp > 0.02:
                for nm, ang, period, phase, speed, z_kick in ball_pt_specs:
                    tau = (t - T_IMPACT + phase) % period
                    u_p = tau / period
                    a_cur = ang + 0.42 * math.sin(t * 4.5 + phase * 10.0)
                    rad = 3.2 + speed * ease_out(u_p, 1.50) * (0.76 if (not fail and t >= T_CURL_CLOSED) else 1.0)
                    px = bpos[0] + math.cos(a_cur) * rad
                    py = bpos[1] + math.sin(a_cur) * rad + 2.4 * (u_p * u_p)
                    pz = bpos[2] + 3.0 + z_kick * ease_out(u_p, 1.4)
                    life = math.sin(u_p * math.pi) ** 0.65
                    twk = 0.76 + 0.24 * math.sin(t * 34.0 + phase * 17.0)
                    sc_p = lerp(0.95, 0.36, u_p) * (0.85 + 0.25 * (not fail and t < T_CURL_START))
                    set_part(nm, ef, [px, py, pz], kit.billboard([px, py, pz], eye, spin=t * 150.0 + ang * 57.0),
                             sc_p, 24 * life * twk * min(1.10, env_bp))

        # ---- 5) MYSTICAL FLOATING EMERALD STARDUST & DIAMOND SPARKLES THROUGHOUT THE ENTIRE MOVE ----
        if not fail:
            if 0.28 <= t <= T_END - 0.08:
                if t < T_CUT1:
                    # Cut 00: delicate mystical stardust spirals inward into Endou's charging fist
                    u_c = span(t, 0.28, T_CUT1)
                    m_env = math.sin(min(1.0, u_c * 3.0) * math.pi * 0.5)
                    for nm, ang0, r_mult, y_off, spd_ang, _, ph in myst_specs:
                        u_cyc = (u_c * 1.35 + y_off) % 1.0
                        rad = lerp(16.5 * r_mult + 3.0, 2.0, ease_in(u_cyc, 1.3))
                        a_m = ang0 + t * spd_ang * 2.3
                        px = fist[0] + math.cos(a_m) * rad
                        py = fist[1] + (y_off - 0.45) * 13.0 * (1.0 - 0.72 * u_cyc)
                        pz = fist[2] + math.sin(a_m) * rad * 0.45 + 4.0
                        twk = 0.62 + 0.38 * math.sin(t * 20.0 + ph * 2.3)
                        life = math.sin(u_cyc * math.pi) ** 0.60
                        set_part(nm, ef, [px, py, pz], kit.billboard([px, py, pz], eye, spin=t * 80.0 + ph * 40.0),
                                 lerp(0.56, 0.28, u_cyc) * (0.80 + 0.25 * twk), 23 * m_env * life * twk)

                elif t < T_SUCC_HOLD:
                    # Cuts 01..03: mystical emerald stardust & sparkles floating around the giant hand & cosmic sky
                    u_dis = smooth(span(t, T_DISSIPATE_START, T_DISSIPATE_END))
                    m_env = smooth(span(t, T_CUT1, T_CUT1 + 0.30)) * (1.0 - 0.20 * u_dis)
                    for nm, ang0, r_mult, y_off, spd_ang, rise_spd, ph in myst_specs:
                        a_m = ang0 + t * spd_ang * (1.0 + 1.4 * u_dis)
                        base_r = lerp(15.0 + 26.0 * r_mult, 4.0 + 8.0 * r_mult, u_dis)
                        rise_y = ((y_off * 44.0 + t * rise_spd) % 44.0) - 15.0
                        anchor = lerp3(palm, fist, u_dis * 0.85)
                        px = anchor[0] + math.cos(a_m) * base_r
                        py = max(2.5, anchor[1] + rise_y * (1.0 - 0.55 * u_dis))
                        pz = anchor[2] + 8.5 + math.sin(a_m) * base_r * 0.38
                        twk = 0.56 + 0.44 * math.sin(t * 18.0 + ph * 2.7)
                        sc_m = (0.68 + 0.45 * r_mult) * (0.82 + 0.25 * twk) * (1.0 - 0.32 * u_dis)
                        set_part(nm, ef, [px, py, pz], kit.billboard([px, py, pz], eye, spin=t * 70.0 + ph * 45.0),
                                 sc_m, (18 + 9 * twk) * m_env)

                else:
                    # Cut 04: serene mystical motes blooming with the hand-recall ring & floating upward around Endou!
                    u4 = span(t, T_SUCC_HOLD, T_END - 0.08)
                    m_env = math.sin(min(1.0, u4 * 5.0) * math.pi * 0.5) * (1.0 - ease_in(span(u4, 0.58, 1.0), 1.3))
                    for nm, ang0, r_mult, y_off, spd_ang, rise_spd, ph in myst_specs:
                        a_m = ang0 + t * spd_ang * 0.85
                        rad = 2.8 + 12.5 * r_mult + 5.2 * ease_out(u4, 1.5)
                        rise_y = ((y_off * 18.0 + (t - T_SUCC_HOLD) * (rise_spd * 0.65)) % 18.0) - 6.0
                        px = bpos[0] + math.cos(a_m) * rad
                        py = max(2.0, bpos[1] + rise_y)
                        pz = bpos[2] + 3.0 + math.sin(a_m) * rad * 0.38
                        twk = 0.56 + 0.44 * math.sin(t * 16.0 + ph * 2.9)
                        sc_m = (0.38 + 0.28 * r_mult) * (0.82 + 0.24 * twk)
                        set_part(nm, ef, [px, py, pz], kit.billboard([px, py, pz], eye, spin=t * 55.0 + ph * 35.0),
                                 sc_m, (18 + 9 * twk) * m_env)
        else:
            if dt < FAIL_SHATTER_DT:
                for nm, ang0, r_mult, y_off, spd_ang, rise_spd, ph in myst_specs:
                    a_m = ang0 + t * spd_ang * 1.6
                    rad = 14.0 + 22.0 * r_mult
                    rise_y = ((y_off * 38.0 + t * rise_spd) % 38.0) - 14.0
                    px = palm[0] + math.cos(a_m) * rad
                    py = max(2.5, palm[1] + rise_y)
                    pz = palm[2] + 7.5 + math.sin(a_m) * rad * 0.40
                    twk = 0.55 + 0.45 * math.sin(t * 24.0 + ph * 2.5)
                    set_part(nm, ef, [px, py, pz], kit.billboard([px, py, pz], eye, spin=t * 95.0 + ph * 40.0),
                             (0.65 + 0.40 * r_mult), (17 + 8 * twk))
            else:
                tau = dt - FAIL_SHATTER_DT
                fade = 1.0 - ease_in(span(tau, 0.55, FAIL_DUR - FAIL_SHATTER_DT), 1.3)
                for nm, ang0, r_mult, y_off, spd_ang, _, ph in myst_specs:
                    spd_out = 28.0 + 36.0 * r_mult
                    px = shatter_center[0] + math.cos(ang0) * (6.0 + spd_out * ease_out(min(1.0, tau / 1.1), 1.5))
                    py = max(2.2, shatter_center[1] + (y_off - 0.35) * 28.0 + math.sin(ang0 * 2.0) * 18.0 * tau - 12.0 * tau * tau)
                    pz = shatter_center[2] + 6.0 + math.sin(ang0) * (6.0 + spd_out * 0.65 * ease_out(min(1.0, tau / 1.1), 1.5))
                    twk = 0.55 + 0.45 * math.sin(tau * 26.0 + ph * 3.1)
                    set_part(nm, ef, [px, py, pz], kit.billboard([px, py, pz], eye, spin=tau * 150.0 + ph * 45.0),
                             (0.58 + 0.36 * r_mult) * (0.75 + 0.25 * twk), 22 * fade * twk)

    nsbca_bytes = author.build_nsbca(f"eff{ACT * 100 + 4:08d}", EF_FRAMES, [joint_map["out"]] + [joint_map[p["name"]] for p in parts])
    ma_doc = {
        "format": "nsbma",
        "version": 1,
        "anims": [{
            "name": f"eff{ACT * 100 + 4:08d}",
            "frames": EF_FRAMES,
            "flag": 1,
            "materials": [{
                "name": p["name"],
                "diffuse":  {"info": 0x2000 | EF_FRAMES, "const": 0x7FFF},
                "ambient":  {"info": 0x2000 | EF_FRAMES, "const": 0x7FFF},
                "specular": {"info": 0x2000 | EF_FRAMES, "const": 0},
                "emission": {"info": 0x2000 | EF_FRAMES, "const": 0},
                "alpha":    {"info": EF_FRAMES, "data": alphas[p["name"]]},
            } for p in parts],
        }],
    }
    nsbma_bytes = nsbma.encode(ma_doc)
    ctb_bytes = kit.clip_table([(_clip_name(nn, "ef"), s, e) for nn, s, e in EF_ALL_CUTS], speed=EF_SPEED)
    efct_bytes = b"EFCT_20070702" + bytes(19)

    pac_dir = DATA / "effect3d" / "eff" / f"eff{ACT * 100 + 4:08d}.pac"
    kit.write_pac(pac_dir, [
        ("00.efct", efct_bytes),
        ("01.nsbmd", nsbmd_bytes),
        ("02.ctb", ctb_bytes),
        ("03.nsbca", nsbca_bytes),
        ("04.nsbma", nsbma_bytes),
        ("05.bin", b""),
        ("06.bin", b""),
    ])
    return {"code": ACT * 100 + 4, "file": pac_dir.name}


def build_eff5_pac():
    """Build eff10992005.pac (30 parts <= 31-part engine limit): dedicated dense, refined energy dissipation!
      - Recall dissolve (Cut 03 end, 5.52..6.05 s): 18 luminous stardust/diamond flakes peeling off the giant
        clenched emerald fist (half spiraling into the keeper's glove, half ascending into the sky), 6 sleek
        vertical evaporating light filaments, and 2 soft ripple rings releasing stored energy.
      - Hero afterglow (Cut 04, 6.05..7.45 s): rich curtain of 28 refined emerald motes, diamond sparkles,
        rising light filaments, and a delayed outer mystic energy ripple + ground aura wave dispersing from
        Endou's outstretched hand & stopped ball."""
    textures = art.build_eff5_textures()
    parts = []

    def add_part(name, tex, polys, poly_id=0):
        parts.append({
            "name": name, "texture": tex, "polygons": polys,
            "alpha": 29, "cull": "none", "polyId": poly_id, "depthUpdate": False,
        })

    # 1) 18 refined dissolving stardust motes & diamond glints (18 parts)
    dissip_specs = []
    for i in range(18):
        nm = f"rd{i:02d}"
        is_glint = (i % 3 == 0)
        tex = "uh_rglint" if is_glint else "uh_rmote"
        sz = 5.6 if is_glint else 6.4
        add_part(nm, tex, art.quad_xy(sz, sz), poly_id=1 + i)
        ang0 = (i / 18.0) * 2.0 * math.pi + 0.27 * math.sin(i * 2.3)
        r_frac = 0.25 + 0.75 * ((i * 5 + 3) % 18) / 17.0
        y_seed = ((i * 7 + 2) % 18) / 17.0
        spd_ang = (1.1 + (i % 5) * 0.35) * (1 if i % 2 == 0 else -1)
        rise_v = 11.0 + (i % 6) * 4.2
        inward = (i % 2 == 0)  # Half spiral inward into keeper's glove, half drift & evaporate outward/upward!
        dissip_specs.append((nm, ang0, r_frac, y_seed, spd_ang, rise_v, inward, i * 0.93))

    # 2) 6 sleek ascending vertical evaporating light wisps (6 parts)
    wisp_specs = []
    for i in range(6):
        nm = f"rw{i:02d}"
        add_part(nm, "uh_rwisp", art.quad_xy(4.2, 16.5), poly_id=19 + i)
        ang0 = (i / 6.0) * 2.0 * math.pi + 0.42
        r_frac = 0.35 + 0.65 * ((i * 3 + 1) % 6) / 5.0
        phase = i / 6.0
        wisp_specs.append((nm, ang0, r_frac, phase))

    # 3) 2 soft release ripple rings (2 parts: giant fist release in Cut 03 + delayed outer Cut 04 mystic ripple & ground wave)
    add_part("rr00", "uh_rring",  art.quad_xy(32.0, 32.0), poly_id=25)
    add_part("rr01", "uh_rsring", art.quad_xz(30.0, 30.0), poly_id=26)

    # 4) 4 close-range radiant glove/ball micro-sparkles drifting directly off Endou's hand in Cut 04 (4 parts)
    glove_specs = []
    for i in range(4):
        nm = f"rf{i:02d}"
        add_part(nm, "uh_rglint" if i % 2 == 0 else "uh_rmote", art.quad_xy(4.4, 4.4), poly_id=27 + i)
        glove_specs.append((nm, i * (math.pi * 0.5) + 0.35, 0.25 * i))

    assert len(parts) <= 30, f"eff5 has {len(parts)} parts (must be <= 30)"
    nsbmd_bytes = effectmodel.build(f"eff{ACT * 100 + 5:08d}", parts, textures)

    joint_map = {"out": {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[1.0, 1.0, 1.0]] * EF_FRAMES}}
    alphas = {}
    for pt in parts:
        joint_map[pt["name"]] = {"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [IDENTITY] * EF_FRAMES, "s": [[0.0, 0.0, 0.0]] * EF_FRAMES}
        alphas[pt["name"]] = [0] * EF_FRAMES

    def set_part(name, ef, pos, rot, sc, a):
        if a <= 0 or (isinstance(sc, (int, float)) and sc <= 1e-4):
            joint_map[name]["s"][ef] = [0.0, 0.0, 0.0]
            alphas[name][ef] = 0
            return
        joint_map[name]["t"][ef] = list(pos)
        joint_map[name]["r"][ef] = rot
        joint_map[name]["s"][ef] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        alphas[name][ef] = max(0, min(29, round(a)))

    for ef in range(EF_FAIL_0):
        mf = ef_to_main_frame(ef)
        t = ef / EF_KF
        if t < T_DISSIPATE_START - 0.14 or t > T_END - 0.04:
            continue
        eye, _ = camera_at_frame(mf)
        fist = right_fist_at(mf)
        bpos = ball_pos_at(mf)
        _, _, _, palm, _, _, _, _, _, _ = hand_state_at(mf)

        # ---- PHASE 1: GIANT CLENCHED HAND DISSOLVING INTO DENSE REFINED ENERGY (5.38..6.05 s) ----
        if t < T_SUCC_HOLD:
            u = span(t, T_DISSIPATE_START - 0.10, T_SUCC_HOLD)
            env = math.sin(min(1.0, u * 3.8) * math.pi * 0.5) * (1.0 - 0.18 * ease_in(span(u, 0.72, 1.0), 1.3))
            # Soft release ring expanding from the dissolving giant fist + ground ripple beneath Endou
            if u > 0.05:
                u_r = span(t, T_DISSIPATE_START - 0.04, T_SUCC_HOLD)
                set_part("rr00", ef, palm, kit.billboard(palm, eye, spin=u_r * 90.0),
                         lerp(0.55, 2.35, ease_out(u_r, 1.8)), 22 * math.sin(u_r * math.pi) ** 0.7)
                set_part("rr01", ef, [0.0, 1.6, GK_Z + 18.0], author.euler([0.0, u_r * 110.0, 0.0]),
                         lerp(0.50, 2.20, ease_out(u_r, 1.7)), 19 * math.sin(u_r * math.pi) ** 0.7)

            for nm, ang0, r_frac, y_seed, spd_ang, rise_v, inward, ph in dissip_specs:
                a_cur = ang0 + u * spd_ang * (3.6 if inward else 1.8)
                if inward:
                    # Peel off giant fist surface & spiral gracefully INTO Endou's outstretched glove!
                    start_p = add3(palm, [math.cos(ang0) * (8.0 + 13.0 * r_frac), (y_seed - 0.45) * 20.0, math.sin(ang0) * 9.0 + 5.0])
                    end_p = add3(fist, [math.cos(a_cur) * 2.5, (y_seed - 0.5) * 3.0, 2.5])
                    p_cur = lerp3(start_p, end_p, ease_in(u, 1.25))
                    # Add helical swirl perpendicular to path
                    sw = math.sin(u * math.pi) * (5.0 + 6.0 * r_frac)
                    p_cur = add3(p_cur, [math.cos(a_cur) * sw, math.sin(a_cur) * sw * 0.65, 3.0])
                    sc_d = lerp(1.05, 0.46, u) * (0.75 + 0.35 * r_frac)
                else:
                    # Peel off giant fist & evaporate outward + skyward like refined glowing emerald stardust!
                    rad = 6.0 + 11.0 * r_frac + (14.0 + 16.0 * r_frac) * ease_out(u, 1.55)
                    px = palm[0] + math.cos(a_cur) * rad
                    py = max(2.2, palm[1] + (y_seed - 0.35) * 18.0 + rise_v * (u * 0.95))
                    pz = palm[2] + 7.5 + math.sin(a_cur) * rad * 0.38
                    p_cur = [px, py, pz]
                    sc_d = lerp(0.95, 0.52, u) * (0.72 + 0.38 * r_frac)
                twk = 0.60 + 0.40 * math.sin(t * 24.0 + ph * 2.8)
                set_part(nm, ef, p_cur, kit.billboard(p_cur, eye, spin=t * 115.0 + ph * 45.0),
                         sc_d * (0.82 + 0.24 * twk), (21 + 8 * twk) * env)

            # 6 sleek vertical light wisps peeling skyward off the dissolving giant fist!
            for nm, ang0, r_frac, phase in wisp_specs:
                u_w = (u * 1.25 + phase * 0.35) % 1.0
                rad = 5.0 + 15.0 * r_frac + 6.0 * u_w
                wx = palm[0] + math.cos(ang0 + u * 1.1) * rad
                wy = palm[1] - 4.0 + 26.0 * ease_out(u_w, 1.4)
                wz = palm[2] + 6.5 + math.sin(ang0 + u * 1.1) * rad * 0.35
                # Face camera horizontally while staying upright vertically!
                to_eye = unit([eye[0] - wx, 0.0, eye[2] - wz])
                yaw = math.degrees(math.atan2(to_eye[0], to_eye[2]))
                life_w = math.sin(u_w * math.pi) ** 0.7
                set_part(nm, ef, [wx, wy, wz], author.euler([0.0, yaw, 0.0]),
                         [0.85, lerp(0.65, 1.35, u_w), 0.85], 23 * env * life_w)

        # ---- PHASE 2: CUT 04 REFINED ENERGY AFTERGLOW & DISPERSION FROM KEEPER'S HAND (6.05..7.45 s) ----
        else:
            u4 = span(t, T_SUCC_HOLD, T_END - 0.04)
            # Crisp delayed outer mystic halo ring + subtle ground ripple radiating from Endou's stance!
            if 0.08 <= u4 <= 0.76:
                ur = span(u4, 0.08, 0.76)
                rc = add3(lerp3(fist, bpos, 0.45), [0.0, 0.0, 0.2])
                set_part("rr00", ef, rc, kit.billboard(rc, eye, spin=-ur * 95.0),
                         lerp(0.28, 1.75, ease_out(ur, 1.9)), 20 * math.sin(min(1.0, ur * 4.0) * math.pi * 0.5) * (1.0 - ease_in(ur, 1.35)))
            if u4 <= 0.72:
                ug = span(u4, 0.0, 0.72)
                set_part("rr01", ef, [0.0, 1.4, GK_Z + 9.0], author.euler([0.0, ug * 120.0, 0.0]),
                         lerp(0.22, 1.45, ease_out(ug, 1.9)), 21 * math.sin(min(1.0, ug * 4.5) * math.pi * 0.5) * (1.0 - ease_in(ug, 1.3)))

            # 18 fine luminous emerald motes & diamond glints bursting softly out of Endou's glove & drifting upward!
            env_m = math.sin(min(1.0, u4 * 6.0) * math.pi * 0.5) * (1.0 - ease_in(span(u4, 0.52, 1.0), 1.35))
            for nm, ang0, r_frac, y_seed, spd_ang, rise_v, inward, ph in dissip_specs:
                a_cur = ang0 + u4 * spd_ang * 1.4
                # Smooth outward bloom from the hand + gentle vertical float across the hero frame!
                rad_out = (2.2 + 7.5 * r_frac) + (6.5 + 14.0 * r_frac) * ease_out(u4, 1.55)
                px = bpos[0] + math.cos(a_cur) * rad_out
                py = max(1.8, bpos[1] + (y_seed - 0.50) * 10.0 + (rise_v * 0.75) * ease_out(u4, 1.25))
                pz = bpos[2] + 1.8 + math.sin(a_cur) * rad_out * 0.42
                twk = 0.52 + 0.48 * math.sin(t * 20.0 + ph * 3.1)
                sc_d = (0.34 + 0.34 * r_frac) * lerp(1.10, 0.55, u4) * (0.80 + 0.25 * twk)
                set_part(nm, ef, [px, py, pz], kit.billboard([px, py, pz], eye, spin=t * 95.0 + ph * 40.0),
                         sc_d, (19 + 10 * twk) * env_m)

            # 6 slender vertical light wisps rising softly around Endou & his outstretched hand!
            env_w = math.sin(min(1.0, u4 * 5.0) * math.pi * 0.5) * (1.0 - ease_in(span(u4, 0.40, 0.92), 1.3))
            if env_w > 0.02:
                for nm, ang0, r_frac, phase in wisp_specs:
                    u_w = span(u4, phase * 0.14, min(1.0, phase * 0.14 + 0.72))
                    if 0.0 < u_w < 1.0:
                        rad = 2.5 + 10.5 * r_frac + 4.0 * u_w
                        wx = bpos[0] + math.cos(ang0 + u4 * 0.8) * rad
                        wy = max(3.5, bpos[1] - 4.0 + 18.0 * ease_out(u_w, 1.35))
                        wz = bpos[2] + 1.5 + math.sin(ang0 + u4 * 0.8) * rad * 0.40
                        to_eye = unit([eye[0] - wx, 0.0, eye[2] - wz])
                        yaw = math.degrees(math.atan2(to_eye[0], to_eye[2]))
                        life_w = math.sin(u_w * math.pi) ** 0.7
                        set_part(nm, ef, [wx, wy, wz], author.euler([0.0, yaw, 0.0]),
                                 [0.45, lerp(0.35, 0.78, u_w), 0.45], 21 * env_w * life_w)

            # 4 intimate close-range diamond sparkles peeling directly off Endou's glove & the ball!
            env_g = math.sin(min(1.0, u4 * 6.0) * math.pi * 0.5) * (1.0 - ease_in(span(u4, 0.45, 0.96), 1.3))
            for nm, ang0, delay in glove_specs:
                u_g = (u4 * 1.45 + delay) % 1.0
                rad = 1.8 + 4.8 * ease_out(u_g, 1.5)
                gx = bpos[0] + math.cos(ang0 + t * 2.2) * rad
                gy = bpos[1] + 0.5 + 7.5 * ease_out(u_g, 1.3)
                gz = bpos[2] + 2.2 + math.sin(ang0 + t * 2.2) * rad * 0.35
                life_g = math.sin(u_g * math.pi) ** 0.65
                set_part(nm, ef, [gx, gy, gz], kit.billboard([gx, gy, gz], eye, spin=t * 140.0 + ang0 * 57.0),
                         lerp(0.62, 0.28, u_g), 25 * env_g * life_g)

    nsbca_bytes = author.build_nsbca(f"eff{ACT * 100 + 5:08d}", EF_FRAMES, [joint_map["out"]] + [joint_map[p["name"]] for p in parts])
    ma_doc = {
        "format": "nsbma",
        "version": 1,
        "anims": [{
            "name": f"eff{ACT * 100 + 5:08d}",
            "frames": EF_FRAMES,
            "flag": 1,
            "materials": [{
                "name": p["name"],
                "diffuse":  {"info": 0x2000 | EF_FRAMES, "const": 0x7FFF},
                "ambient":  {"info": 0x2000 | EF_FRAMES, "const": 0x7FFF},
                "specular": {"info": 0x2000 | EF_FRAMES, "const": 0},
                "emission": {"info": 0x2000 | EF_FRAMES, "const": 0},
                "alpha":    {"info": EF_FRAMES, "data": alphas[p["name"]]},
            } for p in parts],
        }],
    }
    nsbma_bytes = nsbma.encode(ma_doc)
    ctb_bytes = kit.clip_table([(_clip_name(nn, "ef"), s, e) for nn, s, e in EF_ALL_CUTS], speed=EF_SPEED)
    efct_bytes = b"EFCT_20070702" + bytes(19)

    pac_dir = DATA / "effect3d" / "eff" / f"eff{ACT * 100 + 5:08d}.pac"
    kit.write_pac(pac_dir, [
        ("00.efct", efct_bytes),
        ("01.nsbmd", nsbmd_bytes),
        ("02.ctb", ctb_bytes),
        ("03.nsbca", nsbca_bytes),
        ("04.nsbma", nsbma_bytes),
        ("05.bin", b""),
        ("06.bin", b""),
    ])
    return {"code": ACT * 100 + 5, "file": pac_dir.name}


# ---------------------------------------------------------------- build motion, camera, ball & effect pacs

def clips(suffix, camera=False):
    if camera:
        items, offset = [], 0
        for nn, start, end in ALL_CUTS:
            length = end - start
            items.append((_clip_name(nn, suffix), offset, offset + length))
            offset += length + 1
        return kit.clip_table(items, speed=SPEED)
    return kit.clip_table([(_clip_name(nn, suffix), s, e) for nn, s, e in ALL_CUTS], speed=SPEED)


def build_motion_pacs():
    m_nodes = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    m_joints = build_keeper_joints(m_nodes)
    _compute_ref_hand_tracks(m_joints)

    f_emit = k(T_HAND_OPEN + 0.2)
    f_hold = k(T_SUCC_HOLD + 0.4)
    print(f"  [arm  ] emit palm={[round(x, 1) for x in right_fist_at(f_emit)]} -> hand={[round(x, 1) for x in HAND_PALM_HERO]}")
    print(f"  [hold ] catch palm={[round(x, 1) for x in right_fist_at(f_hold)]}, ball={[round(x, 1) for x in right_catch_ball_at(f_hold)]}")

    max_leg = -m_joints["leg2L"]["t"][0][1] - m_joints["leg3L"]["t"][0][1]
    worst_ratio, worst_f, worst_foot_err = 0.0, 0, 0.0
    for f in range(F_FAIL_0):
        p = _keeper_pose_main(f / KF)
        for side, tgt in (("L", p["footL"]), ("R", p["footR"])):
            hip = kit.world_point(m_joints, ("leg1" + side, "waist"), f)
            ankle = kit.world_point(m_joints, ("leg3" + side, "leg2" + side, "leg1" + side, "waist"), f)
            ratio = math.sqrt(sum((a - b) ** 2 for a, b in zip(tgt, hip))) / max_leg
            err = abs(ankle[1] - tgt[1])
            if ratio > worst_ratio:
                worst_ratio, worst_f = ratio, f
            if err > worst_foot_err:
                worst_foot_err = err
    print(f"  [feet ] max_reach/leg={worst_ratio:.3f} (at f={worst_f}, t={worst_f/KF:.2f}s), max_ankle_y_err={worst_foot_err:.4f}")
    assert worst_ratio < 0.998 and worst_foot_err < 0.05, f"Foot IK over-extended: ratio={worst_ratio:.3f} at f={worst_f}"

    entries = []
    for body_type in range(3):
        nodes = m_nodes if body_type == 0 else kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        joints = m_joints if body_type == 0 else build_keeper_joints(nodes)
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        kit.write_pac(pcm_dir, [
            ("00.bin", b""),
            ("01.ctb", clips("df_s0")),
            ("02.nsbca", author.build_nsbca("pcm", FRAMES, [joints[n["name"]] for n in nodes])),
            ("03.bin", b""), ("04.bin", b""), ("05.bin", b""),
        ])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)

    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    cmr_data = kit.camera_nsbca(rig_nodes, ALL_CUTS, camera_at_frame, camera_roll_at_frame)
    kit.write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()), ("01.nsbca", cmr_data), ("02.ctb", clips("cm", camera=True))])
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t_pos, spin, squash = build_ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": t_pos, "r": spin, "s": squash})
        else:
            ball_joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    kit.write_pac(bal_dir, [
        ("00.bin", b""),
        ("01.ctb", clips("bl")),
        ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
        ("03.bin", b""), ("04.bin", b""), ("05.bin", b""),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])


def build_effect_pacs():
    entries = [
        build_emerald_hand_pac(),
        build_eff2_pac(),
        build_eff3_pac(),
        build_eff4_pac(),
        build_eff5_pac(),
    ]
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- 100% AUDITIONED, FRAME-SYNCED SOUND BANK (3D_9920.SEW)

SAMPLE_SPECS = [
    ("fist_charge",   "3D_3550",  3),   # God Catch (0.78s): shimmering radiant light charge swell!
    ("step_snap",     "3D_3550",  6),   # God Catch (0.40s): crisp punchy step/lunge snap!
    ("hand_emit",     "3D_3690",  3),   # Omega the Hand (1.63s): monumental hand manifestation roar + flare!
    ("light_streams", "3D_3550",  5),   # God Catch (0.96s): radiant streaming light whoosh!
    ("ball_impact",   "3D_3690",  4),   # Omega the Hand (0.59s): THUNDEROUS ball-to-palm impact slam!
    ("clash_strain",  "3D_3520",  4),   # Tamashii (0.95s): high-tension surging energy grinding clash!
    ("dead_stop",     "3D_3550",  7),   # God Catch (0.31s): razor-sharp clench / catch lock snap!
    ("catch_finish",  "3D_3260",  9),   # Aurora Curtain (32kHz -> 1.02s shimmer tail): pure radiant chime on recall finish!
    ("palm_crack",    "3D_3460",  3),   # Ice Block (0.47s): razor-sharp crystalline fracture crack!
    ("shard_shatter", "3D_3460",  6),   # Ice Block (1.14s): TRUE shattering crystal glass explosion!
    ("fail_break",    "3D_3550",  9),   # God Catch (0.65s, 32kHz): crisp classic IE3 keeper failure "ba-bao!" sound!
]

# (cue_name, sample_name, semitone_offset, velocity, dse_fade_out_sec)
SEQ_SPECS = [
    ("fist_charge",   "fist_charge",    0, 122, 0.14),
    ("step_snap",     "step_snap",      0, 122, 0.08),
    ("hand_emit",     "hand_emit",      0, 127, 0.18),
    ("light_streams", "light_streams",  0, 122, 0.16),
    ("ball_impact",   "ball_impact",    0, 127, 0.12),
    ("clash_strain",  "clash_strain",   0, 124, 0.18),
    ("dead_stop",     "dead_stop",      0, 127, 0.10),
    ("catch_finish",  "catch_finish",   0, 125, 0.00),
    ("palm_crack",    "palm_crack",     0, 126, 0.10),
    ("shard_shatter", "shard_shatter",  0, 127, 0.00),
    ("fail_break",    "fail_break",     0, 127, 0.00),
]
SEQ_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SEQ_SPECS)}

MAIN_CUES = [
    ("00", 0.42,                "fist_charge"),
    ("01", T_STEP_PLANT - 0.02, "step_snap"),
    ("01", T_EMIT,              "hand_emit"),
    ("02", T_CUT2 + 0.03,       "light_streams"),
    ("02", T_IMPACT - 0.02,     "ball_impact"),
    ("03", T_SPLIT + 0.02,      "clash_strain"),
    ("03", T_DEAD_STOP - 0.02,  "dead_stop"),
    ("04", T_CATCH_SNAP - 0.02, "catch_finish"),
]
FAIL_CUES = [
    (FAIL_CRACK_DT - 0.02,      "palm_crack"),
    (FAIL_SHATTER_DT - 0.02,    "shard_shatter"),
    (FAIL_SHATTER_DT + 0.36,    "fail_break"),
]

_IMA_INDEX = (-1, -1, -1, -1, 2, 4, 6, 8, -1, -1, -1, -1, 2, 4, 6, 8)
_IMA_STEP = (
    7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66,
    73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449,
    494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272,
    2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493,
    10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767,
)


def _decode_ima_adpcm(data):
    pred, idx = struct.unpack_from("<hH", data, 0)
    idx = max(0, min(88, idx))
    out = [pred]
    for b in data[4:]:
        for nib in (b & 0xF, (b >> 4) & 0xF):
            step = _IMA_STEP[idx]
            diff = step >> 3
            if nib & 1:
                diff += step >> 2
            if nib & 2:
                diff += step >> 1
            if nib & 4:
                diff += step
            pred = max(-32768, min(32767, pred - diff if (nib & 8) else pred + diff))
            idx = max(0, min(88, idx + _IMA_INDEX[nib]))
            out.append(pred)
    return out


def _encode_ima_adpcm(samples):
    pred = max(-32768, min(32767, int(samples[0])))
    idx = 0
    out = bytearray(struct.pack("<hH", pred, idx))
    body = list(samples[1:])
    rem = (-len(body)) % 8
    if rem:
        body.extend([0] * rem)
    nibs = []
    for x in body:
        diff = int(x) - pred
        nib = 0
        if diff < 0:
            nib = 8
            diff = -diff
        step = _IMA_STEP[idx]
        vpdiff = step >> 3
        if diff >= step:
            nib |= 4
            diff -= step
            vpdiff += step
        step >>= 1
        if diff >= step:
            nib |= 2
            diff -= step
            vpdiff += step
        step >>= 1
        if diff >= step:
            nib |= 1
            vpdiff += step
        pred = max(-32768, min(32767, pred - vpdiff if (nib & 8) else pred + vpdiff))
        idx = max(0, min(88, idx + _IMA_INDEX[nib]))
        nibs.append(nib)
    for i in range(0, len(nibs), 2):
        out.append(nibs[i] | (nibs[i + 1] << 4))
    return bytes(out)


def _extend_chime_tail(pcm_adpcm, sr, target_sec=1.02):
    """Extend a mid-slice chime with a crystalline shimmer decay tail to exact zero."""
    dry = _decode_ima_adpcm(pcm_adpcm)
    tail_len = int(target_sec * sr)
    buf = [0.0] * tail_len
    taper_n = int(0.14 * sr)
    taper_start = len(dry) - taper_n
    for i, x in enumerate(dry):
        g = math.cos(((i - taper_start) / taper_n) * math.pi * 0.5) if i >= taper_start else 1.0
        buf[i] += x * g
    for delay_s, gain in ((0.037, 0.32), (0.067, 0.25), (0.109, 0.20), (0.157, 0.14)):
        d = int(delay_s * sr)
        for i in range(d, tail_len):
            buf[i] += buf[i - d] * gain
    fade_n = int(0.32 * sr)
    fade_start = tail_len - fade_n
    for i in range(fade_start, tail_len):
        u = (i - fade_start) / max(1, fade_n - 1)
        buf[i] *= math.pow(1.0 - u, 2.3)
    peak = max(abs(x) for x in buf) or 1.0
    scale = min(1.0, 31500.0 / peak)
    return _encode_ima_adpcm([max(-32768, min(32767, int(x * scale))) for x in buf])


def _extract_sample(archive, entries, bank_name, sample_id):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(sz)
    _, _, swd_off, swd_sz = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_sz]
    nbwavi, _ = struct.unpack_from("<HH", swd, 0x46)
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
    _, nspl = struct.unpack_from("<HH", pbody, p0)
    splits = [
        bytearray(pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48])
        for si in range(nspl)
        if pbody[p0 + 0x30 + si * 48 + 4] > 0
        and struct.unpack_from("<H", pbody, p0 + 0x30 + si * 48 + 18)[0] == sample_id
    ]
    if not splits:
        s = bytearray(pbody[p0 + 0x30 + 48:p0 + 0x30 + 96])
        s[24] = 0x40
        splits = [s]
    return wentry, pcm, splits


def install_composite_cue_bank(bank, template_bank="3D_4420"):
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

        sample_root_key = {}
        sample_dur_sec = {}
        next_key = 60
        for idx, (sname, src_bank, smpl_id) in enumerate(SAMPLE_SPECS):
            wentry, pcm, splits = _extract_sample(archive, entries, src_bank, smpl_id)
            sr = struct.unpack_from("<I", wentry, 0x20)[0]
            if sname == "catch_finish":
                pcm = _extend_chime_tail(pcm, sr, target_sec=0.96)
                struct.pack_into("<II", wentry, 0x28, 1, len(pcm) // 4 - 1)
            sample_dur_sec[sname] = (1 + (len(pcm) - 4) * 2) / max(1, sr)
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
            lo = hi = root_k = next_key
            next_key += 2
            sample_root_key[sname] = root_k
            for s in splits:
                s = bytearray(s)
                s[1] = len(new_splits) - 1
                s[4] = s[6] = lo
                s[5] = s[7] = hi
                struct.pack_into("<H", s, 18, idx)
                s[22] = root_k
                new_splits.append(s)

        notes = [
            (sample_root_key[sname] + semi, vel, sample_dur_sec[sname] / (2.0 ** (semi / 12.0)), fade_s)
            for _, sname, semi, vel, fade_s in SEQ_SPECS
        ]

        pcmd_len = len(pcmd_buf)
        pcmd_padded = bytes(pcmd_buf) + bytes(-len(pcmd_buf) % 16)
        nbwavi = len(w_entries)
        wbody = bytearray((2 * nbwavi + 15) & ~15)
        for i, we in enumerate(w_entries):
            struct.pack_into("<H", wbody, 2 * i, len(wbody))
            wbody += we
        wavi_chunk = struct.pack("<4s3I", b"wavi", 0x04150000, 0x10, len(wbody)) + bytes(wbody)

        struct.pack_into("<H", prog0_hdr, 2, len(new_splits))
        pbody = bytearray(16)
        struct.pack_into("<H", pbody, 0, 16)
        pbody += prog0_hdr
        for s in new_splits:
            pbody += s
        prgi_chunk = struct.pack("<4s3I", b"prgi", 0x04150000, 0x10, len(pbody)) + bytes(pbody)

        kgrp_pos = tpl_swd.find(b"kgrp")
        kgrp_len = struct.unpack_from("<I", tpl_swd, kgrp_pos + 12)[0]
        kgrp_chunk = tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)]
        pcmd_chunk = struct.pack("<4s3I", b"pcmd", 0x04150000, 0x10, pcmd_len) + pcmd_padded
        eod_chunk = tpl_swd[-16:]

        swd_hdr = bytearray(tpl_swd[:0x50])
        swd_total = 0x50 + len(wavi_chunk) + len(prgi_chunk) + len(kgrp_chunk) + len(pcmd_chunk) + len(eod_chunk)
        struct.pack_into("<I", swd_hdr, 8, swd_total)
        swd_hdr[0x20:0x30] = (f"{bank}.SWD\0".encode() + b"\xaa" * 16)[:16]
        struct.pack_into("<I", swd_hdr, 0x40, pcmd_len)
        struct.pack_into("<H", swd_hdr, 0x46, nbwavi)
        struct.pack_into("<H", swd_hdr, 0x48, 1)
        struct.pack_into("<H", swd_hdr, 0x4C, len(wbody))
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
            # DSE tempo 0x001E runs at ~96 ticks/sec; apply DSE_SeqVolumeFade (0xE2) on mid-slice tails.
            note_ticks = min(250, max(16, round(dur_s * 96) + 8))
            if fade_s > 0.0:
                fade_ticks = max(4, round(fade_s * 96))
                hold_ticks = max(2, round(dur_s * 96) - fade_ticks - 2)
                payload = (
                    prefix
                    + bytes([note // 12, velocity, 0x60 + note % 12, note_ticks])
                    + bytes([0x92, hold_ticks])
                    + bytes([0xE2, fade_ticks & 0xFF, (fade_ticks >> 8) & 0xFF, 0])
                    + bytes([0x92, min(250, fade_ticks + 4)])
                    + b"\x98" * 4
                )
            else:
                payload = prefix + bytes([note // 12, velocity, 0x60 + note % 12, note_ticks, 0x92, note_ticks]) + b"\x98" * 4
            payload += b"\x98" * (-len(payload) % 4)
            struct.pack_into("<I", header, 60, len(payload))
            cues += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues, 8, len(cues))
        cues = bytes(cues).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves)) + cues + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves)/1024:.1f}K, {nbwavi} waves, {len(notes)} cues)")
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


# ---------------------------------------------------------------- keeper act script (success + failure branches)

EFFECTS = (1, 2, 3, 4, 5)


def _sound_lines_main(nn, cut_start):
    lines = []
    for c_nn, sec, sname in MAIN_CUES:
        if c_nn != nn:
            continue
        tick = max(0, round((sec * KF - cut_start) / SPEED))
        lines.append(f"            at_frame {tick} {{\n                play_se 2, {SEQ_INDEX[sname]} &\n            }}\n")
    return "".join(lines)


def _timeline_block(nn, cut_start, extra="", sound_lines=""):
    df_clip = _clip_name(nn, "df_s0")
    bl_clip = _clip_name(nn, "bl")
    ef_clip = _clip_name(nn, "ef")
    cm_clip = _clip_name(nn, "cm")
    body = [
        f'                play_player_clip L1, 0, "{df_clip}" &',
        f'                play_ball_clip 0, "{bl_clip}" &',
    ]
    body += [f'                play_effect_clip {n}, "{ef_clip}", 2 &' for n in EFFECTS]
    body.append(f'                op_3048 "{cm_clip}" &')
    return (
        "        timeline 0 {\n"
        "            at_frame 0 {\n"
        + "\n".join(body)
        + "\n            }\n"
        + extra
        + sound_lines
        + "        }"
    )


def act_script(preview_fail=False):
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)

    def shared_cuts_blocks():
        out = []
        for nn, start, _ in MAIN_CUTS[:3]:
            extra = ""
            if nn == "00":
                extra = "            at_frame 16 {\n                move_sprite 0, 128, 162, 20\n            }\n"
            elif nn == "01":
                tick_tp = max(0, round((T_EMIT * KF - start) / SPEED))
                extra = f"            at_frame {tick_tp} {{\n                op_3077 2 &\n            }}\n"
            elif nn == "02":
                tick_spd = max(0, round((T_SHOT_RUSH * KF - start) / SPEED))
                extra = (
                    f"            at_frame {tick_spd} {{\n"
                    "                set_effect_mode 0, 4 &\n"
                    '                play_effect_clip 0, "00", 1 &\n'
                    "            }\n"
                )
            out.append(_timeline_block(nn, start, extra, _sound_lines_main(nn, start)))
        return "\n".join(out)

    c3_nn, c3_s, _ = MAIN_CUTS[3]
    c4_nn, c4_s, _ = MAIN_CUTS[4]
    tick_spd_off = max(0, round((T_DEAD_STOP * KF - c3_s) / SPEED))
    succ_03_extra = (
        "            at_frame 0 {\n"
        "                set_effect_mode 0, 4 &\n"
        '                play_effect_clip 0, "00", 1 &\n'
        "            }\n"
        f"            at_frame {tick_spd_off} {{\n"
        "                set_effect_mode 0, 0 &\n"
        "            }\n"
    )
    succ_04_extra = (
        "            at_frame 0 {\n"
        "                set_effect_mode 0, 0 &\n"
        "            }\n"
        "            at_frame 28 {\n"
        "                move_sprite 0, -104, 162, 20\n"
        "            }\n"
        "            at_frame L3 {\n"
        "                fade_out 1\n"
        "            }\n"
    )
    succ_tail = (
        _timeline_block(c3_nn, c3_s, succ_03_extra, _sound_lines_main(c3_nn, c3_s))
        + "\n"
        + _timeline_block(c4_nn, c4_s, succ_04_extra, _sound_lines_main(c4_nn, c4_s))
    )

    fail_sounds = "".join(
        f"            at_frame {max(0, round((dt * KF) / SPEED))} {{\n                play_se 2, {SEQ_INDEX[sname]} &\n            }}\n"
        for dt, sname in FAIL_CUES
    )
    fail_extra = (
        "            at_frame 0 {\n"
        "                set_effect_mode 0, 4 &\n"
        '                play_effect_clip 0, "00", 1 &\n'
        "            }\n"
        "            at_frame 24 {\n"
        "                move_sprite 0, -104, 162, 20\n"
        "            }\n"
        "            at_frame L3 {\n"
        "                fade_out 1\n"
        "            }\n"
    )
    fail_tail = _timeline_block("03_1", F_FAIL_0, fail_extra, fail_sounds)

    branch_l2 = "1" if preview_fail else "0"
    return f"""function 1, 4097 {{
    set &L1, op_401b()
    set &L4, op_400c()
    if ne(op_400d(), 0) {{
        set &L2, {branch_l2}
        load_se_bank 2, "{SOUND_BANK}"
    }}
    else 1 {{
        set &L2, 1
        load_se_bank 2, "{SOUND_BANK}"
    }}
    fade_out 1
    op_304a {ACT}
    op_3047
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
    switch L2 {{
        case 2, 0
        set &L3, sub(op_4005("04_cm"), 10)
        fade_in 1 &
{shared_cuts_blocks()}
{succ_tail}
        break 2
        case 2, 1
        set &L3, sub(op_4005("03_cm_1"), 10)
        fade_in 1 &
{shared_cuts_blocks()}
{fail_tail}
        break 2
    }}
    free_player L1, 0
    free_ball 0
    free_effect 0
{"".join(f"    free_effect {n}\n" for n in EFFECTS)}    free_sprite 0
    nameplate_destroy
    op_304c
}}
"""


def save_scripts(preview_fail=False):
    store = Store()
    text = act_script(preview_fail=preview_fail)
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)


# ---------------------------------------------------------------- name banner & list plate (アルティマハンド)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"

BANNER_LETTERS = [
    ("ア", 105, (83, 100)),
    ("ル", 105, (140, 156)),
    ("テ", 293, (65, 82)),
    ("ィ", 293, (83, 96)),
    ("マ", 182, (5, 20)),
    ("ハ", 443, (100, 119)),
    ("ン", 443, (120, 137)),
    ("ド", 443, (141, 156)),
]
PLATE_LETTERS = [
    ("ア", 105, (41, 49)),
    ("ル", 105, (68, 77)),
    ("テ", 293, (38, 45)),
    ("ィ", 293, (46, 51)),
    ("マ", 182, (9, 17)),
    ("ハ", 443, (55, 62)),
    ("ン", 443, (63, 69)),
    ("ド", 443, (70, 77)),
]
BANNER_GAPS = [2, 2, 1, 2, 2, 2, 2]
PLATE_GAPS = [1, 1, 1, 1, 1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols in BANNER_LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols) for _, src, cols in PLATE_LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c115.png", banner_glyphs, BANNER_GAPS, cell=192)
    banner.with_suffix(".json").write_text(
        '{\n    "GXTexSizeS": 5,\n    "GXTexSizeT": 2,\n    "GXTexFmt": 3,\n    "Cells": [\n'
        '        {\n            "x": 0,\n            "y": 0,\n            "w": 192,\n            "h": 32\n        }\n'
        '    ]\n}\n'
    )
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000115.png", plate_glyphs, PLATE_GAPS, start=9)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = (
            text.replace(previous, previous + entry)
            if previous in text
            else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry)
        )
        meson.write_text(text)


# ---------------------------------------------------------------- hissatsu logic table & Endou + Tachimukai assignment

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[443]
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 8,
        "element": 2,
        "tpCost": 51,
        "power": 90,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "catchType": 0,
        "flags": 0,
        "growthType": 1,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry

    for unit_no, replaced_id, label in (
        (ENDOU, ENDOU_REPLACED, "Endou"),
        (TACHIMUKAI, TACHIMUKAI_REPLACED, "Tachimukai"),
    ):
        player = next(p for p in doc["players"] if p.get("unitNo") == unit_no)
        index = next((i for i in range(4) if player[f"learn{i}Command"] in (replaced_id, SLOT)), None)
        if index is None:
            raise ValueError(f"{label} (unitNo {unit_no}) no longer has slot {replaced_id} for {NAME}")
        player[f"learn{index}Command"] = SLOT
        player[f"learn{index}Level"] = 1
        player[f"learn{index}Grade"] = 0

    return game.save(doc)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    parser.add_argument("--preview-fail", action="store_true", help="temporarily route both outcomes to fail branch for video capture")
    args = parser.parse_args()
    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    written = add_hissatsu()
    build_name_images()
    install_composite_cue_bank(SOUND_BANK)
    save_scripts(preview_fail=args.preview_fail)
    print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
