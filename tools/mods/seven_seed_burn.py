#!/usr/bin/env python3
"""Mod recipe for セブンシードバーン (Seven Seed Burn): Fire (火) TP 30 solo Catch hissatsu.

Deliberate 6-cut choreography (~9.45 s Catch / ~8.45 s Fail; 30 fps motion/camera, 15 fps effects):
  Shared cuts (00..03, 0.00-6.25 s):
    00 (Approach & Prayer, 1.65 s): Ball approaches from midfield; keeper plants stance in front of goal,
                                    bows head, and slowly clasps hands together in solemn prayer.
    01 (4-then-3 Dark Pods, 2.10 s): Memorable asymmetric reveal — first 4 dark obsidian diamond pods appear
                                     one-by-one (top-center + 3 viewer's left), dramatic pause, then final 3
                                     appear one-by-one on viewer's right, holding briefly on all 7 dark pods.
    02 (Arms Wide & Ignite, 1.45 s): Keeper lifts head, unclasps hands and throws arms wide; TP gauge drains;
                                     all 7 dark pods crack open and visibly IGNITE into dancing red & purple flames.
    03 (Converge & Impact, 1.05 s): All 7 blazing flame-seeds sweep inward along curved red & purple fire ribbons
                                    into the keeper's chest as the ball rockets in; keeper clamps both gloved hands
                                    squarely onto the ball at chest height (T_IMPACT = 6.12 s).
  Success branch (case 0: cuts 04, 05):
    04 (Red & Purple Inferno, 1.60 s): Authentic billowing red & purple anime fire walls, swirling flame vortices,
                                       and rolling fireballs erupt violently across the entire goal frame while the
                                       keeper braces wide locking the ball firmly between both hands.
    05 (Smoky Catch Hold, 1.60 s): Heroic close-medium shot of the keeper standing tall holding the ball squarely
                                   between both gloved palms at chest height as charcoal-ash smoke curls upward.
  Failure branch (case 1: cut 04_1, 2.20 s):
    04_1 (Breakthrough): Same red & purple inferno and double-hand strain, then the ball rips straight through the
                         flames into the back of the net while knocking the keeper violently sideways onto the turf
                         with the classic IE3 keeper fail sound.
"""

import argparse
import math
import struct
import zlib

import hissatsu_kit as kit
import seven_seed_burn_art as art
from hissatsu_kit import DATA, add3, sub3, scale3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 469
ACT = 109950
NAME = "セブンシードバーン"
DESCRIPTION = "[火/ひ]\u3000ＴＰ３０\u3000[１人/ひとり]\nキャッチ[技/わざ]"
ENDOU = 1
REPLACED = 410  # イジゲン・ザ・ハンド (Lv 100 event-only slot on Endou; keeps せいぎのてっけん)

KF = 30
SPEED = 0.5
EF_KF = 15
EF_SPEED = 0.25


def k(seconds):
    return round(seconds * KF)


def ke(seconds):
    return round(seconds * EF_KF)


# World coordinate frame matching vanilla IE3 keeper cutscenes (BurnOut 103450 / Tamashii 103520):
# Keeper stands at (0, 0, -500) facing +Z; goal line behind at z ~ -516, net back at z ~ -580.
GK_Z = -500.0
BALL_Y_OFFSET = 0.0  # ball00000001.nsbmd waist node has parent=None, so world Y maps 1:1!

# Deliberate, weighty anime timeline milestones (seconds)
T_PRAY_START = 0.52
T_PRAY_CLASP = 1.22

# Asymmetric 4-then-3 seed spawn timestamps (clear deliberate rhythm + dramatic pause between 4 and 3!)
# Order: 0=top-center, 1=upper-left, 2=mid-left, 3=lower-left  |  4=upper-right, 5=mid-right, 6=lower-right
SEED_SPAWN_T = [1.78, 2.02, 2.24, 2.44, 2.84, 3.06, 3.26]
# In DS camera space looking from +Z toward -Z, viewer's LEFT is -X and viewer's RIGHT is +X.
SEED_REST_POS = [
    [0.0,   27.4, GK_Z + 2.5],   # 0: top-center (above head, near crossbar)
    [-12.8, 22.2, GK_Z + 3.2],   # 1: upper-left (viewer's left)
    [-15.6, 14.4, GK_Z + 3.8],   # 2: mid-left
    [-12.0,  7.0, GK_Z + 3.2],   # 3: lower-left
    [12.8,  22.2, GK_Z + 3.2],   # 4: upper-right (viewer's right)
    [15.6,  14.4, GK_Z + 3.8],   # 5: mid-right
    [12.0,   7.0, GK_Z + 3.2],   # 6: lower-right
]
# 4 Red + 3 Purple alternating across the 7 seeds (crimson fire + royal purple shadow flames!)
SEED_COLOR = ["r", "p", "r", "p", "p", "r", "p"]

T_OPEN_START = 3.86
T_IGNITE = 4.08         # Arms snap wide -> all 7 dark pods burst into dancing red & purple flames!
T_CONV_START = 5.26     # All 7 burning flame-seeds sweep inward as ball rockets toward goal
T_IMPACT = 6.12         # Ball hits center + keeper clamps both gloved palms onto the ball!
T_SPLIT = 6.25          # End of shared cuts; branches into 04 (catch) vs 04_1 (fail)
T_ERUPT_END = 7.38      # Exact instant flames extinguish & ball emits smoke -> immediate portrait camera cut!
T_END = 9.08            # End of success branch (1.70 s heroic portrait hold & fade-out)

FAIL_DUR = 1.32         # Duration of failure branch 04_1: fades out right as keeper is knocked away (game then plays goal net scene!)
FAIL_BREAK_DT = 0.40    # Time after T_SPLIT when ball breaks through the flames!
FAIL_NET_DT = 1.15      # Ball blasts past keeper toward goal right as cutscene fades out

MAIN_CUTS = [
    ("00", k(0.00), k(1.65)),
    ("01", k(1.65), k(3.75)),
    ("02", k(3.75), k(5.20)),
    ("03", k(5.20), k(T_SPLIT)),
    ("04", k(T_SPLIT), k(T_ERUPT_END)),
    ("05", k(T_ERUPT_END), k(T_END)),
]
F_FAIL_0 = MAIN_CUTS[-1][2] + 2
F_FAIL_1 = F_FAIL_0 + k(FAIL_DUR)
ALL_CUTS = MAIN_CUTS + [("04_1", F_FAIL_0, F_FAIL_1)]
FRAMES = F_FAIL_1 + 2

EF_MAIN_CUTS = [
    ("00", ke(0.00), ke(1.65)),
    ("01", ke(1.65), ke(3.75)),
    ("02", ke(3.75), ke(5.20)),
    ("03", ke(5.20), ke(T_SPLIT)),
    ("04", ke(T_SPLIT), ke(T_ERUPT_END)),
    ("05", ke(T_ERUPT_END), ke(T_END)),
]
EF_FAIL_0 = EF_MAIN_CUTS[-1][2] + 2
EF_FAIL_1 = EF_FAIL_0 + ke(FAIL_DUR)
EF_ALL_CUTS = EF_MAIN_CUTS + [("04_1", EF_FAIL_0, EF_FAIL_1)]
EF_FRAMES = EF_FAIL_1 + 2


def is_fail_frame(f):
    return f >= F_FAIL_0


def fail_dt(f):
    return (f - F_FAIL_0) / KF


def ef_to_main_frame(ef):
    if ef >= EF_FAIL_0:
        return min(FRAMES - 1, F_FAIL_0 + round((ef - EF_FAIL_0) * (KF / EF_KF)))
    return min(F_FAIL_0 - 1, round(ef * (KF / EF_KF)))


# ---------------------------------------------------------------- keeper skeleton animation (22 joints + foot IK + exact palm tracking)

def _keeper_pose_main(t):
    """Bombastic Inazuma Eleven anime keeper choreography with 100% grounded foot IK:
    steady planted prayer -> deep coiled squat + grounded sky-roar arms-wide ignition
    -> brutal 12-unit cleat skid & chest-height catch stop -> proud grounded smoking hold!"""
    # 1) Natural athletic GK ready crouch -> smooth rise into straight-legged solemn prayer clasp!
    p_pray_ant = pulse(t, T_PRAY_START + 0.22, 0.22, 0.20)
    p_pray = ease_out(span(t, T_PRAY_START + 0.16, T_PRAY_CLASP - 0.14), 2.1)
    p_step_in = smooth(span(t, T_PRAY_START + 0.02, T_PRAY_CLASP - 0.16))
    p_stand_up = smooth(span(t, T_PRAY_START + 0.12, T_PRAY_CLASP - 0.06))

    # 2) Deep coiled crouch BEFORE arms-wide ignition, then EXPLOSIVE grounded sky-roar snap!
    p_coil = pulse(t, T_OPEN_START + 0.06, 0.24, 0.16)
    p_open = ease_out(span(t, T_IGNITE - 0.12, T_IGNITE + 0.12), 2.3)
    p_open_burst = pulse(t, T_IGNITE + 0.08, 0.08, 0.26)

    # 3) Fierce counter-lunge catching the converging rocket ball
    p_conv = ease_in(span(t, T_CONV_START + 0.16, T_IMPACT), 2.1)

    # 4) Chest-height high-resistance catch:
    #    - Heavy 12-unit backward cleat skid as rocket slams into gloves (6.12 -> 6.56 s)
    #    - Intense straining resistance at chest height (6.12 -> 7.05 s)
    #    - Firm clamping stop as ball's spin dies and flames extinguish right at T_ERUPT_END (7.00 -> 7.45 s)!
    p_skid = ease_out(span(t, T_IMPACT, T_IMPACT + 0.44), 1.9)
    p_hit_shock = pulse(t, T_IMPACT + 0.14, 0.08, 0.36)
    p_strain = smooth(span(t, T_IMPACT, T_IMPACT + 0.12)) * (1.0 - smooth(span(t, T_IMPACT + 0.85, T_ERUPT_END - 0.12)))
    p_stop = smooth(span(t, T_IMPACT + 0.85, T_ERUPT_END - 0.06)) * (1.0 - smooth(span(t, T_ERUPT_END - 0.04, T_ERUPT_END + 0.18)))
    p_end = ease_out(span(t, T_ERUPT_END - 0.06, T_ERUPT_END + 0.22), 2.0)

    breath = math.sin(t * 3.0)
    vib = (math.sin(t * 88.0) + 0.4 * math.cos(t * 124.0)) * p_strain

    # Keep the still poses alive: breathing, a start at each seed, and the caught ball's weight.
    praying = smooth(span(t, T_PRAY_CLASP - 0.10, T_PRAY_CLASP + 0.20)) * (1.0 - smooth(span(t, T_OPEN_START - 0.30, T_OPEN_START - 0.10)))
    starts = [pulse(t, spawn + 0.07, 0.07, 0.26) for spawn in SEED_SPAWN_T]
    start = praying * max(starts)
    glance = praying * sum(p * rest[0] / 15.6 for p, rest in zip(starts, SEED_REST_POS))
    sway = praying * math.sin((t - T_PRAY_CLASP) * 4.2)
    roaring = p_open * (1.0 - smooth(span(t, T_CONV_START, T_CONV_START + 0.20)))
    heave = roaring * math.sin((t - T_IGNITE) * 10.5)
    holding = smooth(span(t, T_ERUPT_END + 0.12, T_ERUPT_END + 0.36))
    pant = holding * math.sin((t - T_ERUPT_END) * 7.4) * lerp(1.0, 0.62, span(t, T_ERUPT_END, T_END))
    weight = pulse(t, T_ERUPT_END + 0.26, 0.18, 0.34)

    # 12-unit backward cleat skid on impact, holding strong as the ball stops dead in Endou's hands!
    root_z_skid = -12.0 * p_skid + 2.0 * p_stop + 2.0 * p_end

    # Strictly grounded Burn-Out-style wide & gritty pelvis heights (max leg length 8.82, FOOT_Y=1.45):
    # Cut 00 start: Low wide gritty GK ready crouch (wy=9.1, stance_x=5.2) -> smoothly rises into prayer
    # Cut 00 end & Cut 01: Tall straight standing legs while praying (wy=12.14, stance_x=1.9, ZERO knee bend!)
    # Cut 02: Deep 7.3 coil squat -> wide gritty 9.1 Burn-Out sky-roar (stance_x=5.6, BOTH cleats glued to grass!)
    # Cut 03-04: Brutal low wide 7.8 gritty catch brace (stance_x=6.0!) -> Cut 05: Sturdy wide 10.2 portrait stance (stance_x=4.6)!
    wy = (
        lerp(9.10, 12.14, p_stand_up)
        - 4.40 * p_coil
        - 3.04 * p_open
        - 1.10 * p_conv
        - 0.45 * p_hit_shock
        - 0.25 * p_strain
        + 0.45 * p_stop
        + 2.25 * p_end
        + 0.02 * breath * p_open
        - 0.12 * (praying + sway) - 0.30 * start
        + 0.16 * heave
        - 0.80 * weight + 0.24 * pant
    )
    wz = (
        0.0
        - 0.8 * p_coil
        + 0.6 * p_open
        + 0.8 * p_conv
        - 1.4 * p_hit_shock
        - 0.6 * p_strain
        + 0.8 * p_stop
        - 0.8 * p_end
    )

    # Alert forward-leaning GK ready stance -> tall solemn prayer -> bombastic coil & sky-roar arch -> catch & portrait!
    waist_x = (
        lerp(18.0, 4.0, p_stand_up)
        + 26.0 * p_coil
        - 24.0 * p_open
        - 10.0 * p_open_burst
        + 22.0 * p_conv
        - 16.0 * p_hit_shock
        - 5.0 * p_strain
        + 4.0 * p_stop
        - 4.0 * p_end
        + 1.6 * sway - 1.5 * start
        + 7.0 * weight + 2.4 * pant
    )
    chest_x = (
        lerp(14.0, 8.0, p_pray)
        + 20.0 * p_coil
        - 26.0 * p_open
        - 10.0 * p_open_burst
        + 16.0 * p_conv
        - 12.0 * p_hit_shock
        - 4.0 * p_strain
        + 4.0 * p_stop
        - 4.0 * p_end
        - 3.4 * sway - 6.0 * start
        - 3.0 * heave
        + 6.0 * weight - 7.5 * pant
    )
    head_x = (
        lerp(-18.0, 26.0, p_pray)
        + 18.0 * p_coil
        - 52.0 * p_open
        - 14.0 * p_open_burst
        + 22.0 * p_conv
        - 10.0 * p_hit_shock
        + 6.0 * p_strain
        - 4.0 * p_stop
        + 2.0 * p_end
        + 1.6 * sway - 9.0 * start
        + 2.4 * heave
        + 5.0 * weight + 4.0 * pant
    )
    waist_y = (12.0 * p_conv + 4.0 * p_stop) * (1.0 - p_end)

    # Arm Euler conventions (T-pose along +X for L, -X for R):
    # arm1L: -Z lowers arm, -Y swings arm forward; arm2L: -Y bends elbow inward toward chest.
    # Natural alert goalkeeper ready pose: wide gritty frame, elbows out & bent, gloves raised ready!
    a1_ready = [14.0, -28.0, -32.0]
    a2_ready = [6.0, -82.0, 0.0]
    a3_ready = [0.0, 8.0, -18.0]

    # Tight palm-to-palm prayer clasp right in front of upper chest/chin!
    a1_pray = [28.0, -54.0, -50.0]
    a2_pray = [14.0, -126.0, 0.0]
    a3_pray = [0.0, 12.0, 34.0]

    # BOMBASTIC arms thrown FAR WIDE & BACK beyond 180° (chest bursting open as all 7 pods erupt into fire!)
    a1_wide = [-22.0, 44.0, 10.0]
    a2_wide = [0.0, -8.0, 0.0]
    a3_wide = [0.0, -18.0, 24.0]

    # Strong chest-height double-hand catch: arms extended forward clamping snugly around the ball at chest level!
    a1_catch = [-14.0, -58.0, -10.0]
    a2_catch = [4.0, -54.0, 0.0]
    a3_catch = [0.0, -14.0, -8.0]

    # Heroic end hold for the fade-out: arms boldly OUTSTRETCHED forward gripping the smoking ball cleanly below chin!
    a1_hold = [30.0, -70.0, -56.0]
    a2_hold = [0.0, -20.0, 0.0]
    a3_hold = [0.0, -14.0, -6.0]

    a1L = lerp3(a1_ready, a1_pray, p_pray)
    a2L = lerp3(a2_ready, a2_pray, p_pray)
    a3L = lerp3(a3_ready, a3_pray, p_pray)

    a1L = add3(a1L, [0.0, 32.0 * p_pray_ant, 18.0 * p_pray_ant])
    a2L = add3(a2L, [0.0, 40.0 * p_pray_ant, 0.0])

    a1L = add3(a1L, [10.0 * p_coil, -12.0 * p_coil, -8.0 * p_coil])
    a1L = lerp3(a1L, a1_wide, p_open)
    a2L = lerp3(a2L, a2_wide, p_open)
    a3L = lerp3(a3L, a3_wide, p_open)

    a1L = add3(a1L, [-10.0 * p_open_burst, 18.0 * p_open_burst, 12.0 * p_open_burst])

    a1L = lerp3(a1L, a1_catch, p_conv)
    a2L = lerp3(a2L, a2_catch, p_conv)
    a3L = lerp3(a3L, a3_catch, p_conv)

    # Chest-height impact compression & resistance vibration -> firm clamping stop holding the ball steady!
    a1L = add3(a1L, [
        6.0 * p_hit_shock + 4.0 * p_strain + 2.8 * vib,
        22.0 * p_hit_shock + 12.0 * p_strain - 6.0 * p_stop + 2.4 * vib,
        -8.0 * p_hit_shock - 4.0 * p_strain,
    ])
    a2L = add3(a2L, [0.0, -28.0 * p_hit_shock - 18.0 * p_strain + 6.0 * p_stop - 3.6 * vib, 0.0])

    a1L = lerp3(a1L, a1_hold, p_end)
    a2L = lerp3(a2L, a2_hold, p_end)
    a3L = lerp3(a3L, a3_hold, p_end)

    a1L = add3(a1L, [0.0, 3.0 * heave, 3.5 * heave - 9.0 * weight - 3.6 * pant])

    a1R = [a1L[0], -a1L[1], -a1L[2]]
    a2R = [a2L[0], -a2L[1], -a2L[2]]
    a3R = [a3L[0], -a3L[1], -a3L[2]]

    blast_wind = (
        pulse(t, T_IGNITE + 0.18, 0.08, 0.65) * 44.0
        + pulse(t, T_IMPACT + 0.45, 0.12, 1.40) * 72.0
    )
    flutter = math.sin(t * 36.0) * (3.5 + 0.45 * blast_wind)

    # 100% grounded Burn-Out-style wide gritty stance:
    # Wide 5.2 GK ready -> steps neatly in to straight-legged 1.9 prayer -> slams WIDE to 5.6 on ignition ->
    # brutal wide 6.0 gritty catch brace -> sturdy wide 4.6 portrait hold (with natural toe-out yaw!).
    p_wide_step = ease_out(span(t, T_OPEN_START - 0.10, T_IGNITE + 0.06), 1.8)
    stance_x = lerp(5.2, 1.9, p_step_in) + 3.7 * p_wide_step + 0.4 * p_conv - 1.4 * p_end
    foot_yaw = lerp(22.0, 4.0, p_step_in) + 20.0 * p_wide_step + 4.0 * p_conv - 8.0 * p_end
    footL = [stance_x, 1.45, lerp(0.6, 0.25, p_step_in) + 0.35 * p_wide_step + 0.9 * p_conv - 1.0 * p_end]
    footR = [-stance_x, 1.45, lerp(-0.5, 0.25, p_step_in) - 0.55 * p_wide_step - 0.9 * p_conv + 1.0 * p_end]

    return {
        "root_z": GK_Z + root_z_skid,
        "waist_t": [0.0, wy, wz],
        "waist_r": [waist_x + 2.4 * vib, waist_y, 2.2 * vib],
        "chest_r": [chest_x + 2.8 * vib, -waist_y * 0.65 + 4.0 * glance, -1.8 * vib],
        "head_r": [head_x + 2.0 * vib, -waist_y * 0.35 + 13.0 * glance, 0.0],
        "arm1L": a1L, "arm2L": a2L, "arm3L": a3L,
        "arm1R": a1R, "arm2R": a2R, "arm3R": a3R,
        "hair": [blast_wind * 0.8 + flutter * 0.35, 0.0, flutter * 0.45],
        "mant": [blast_wind + flutter, 0.0, 0.0],
        "footL": footL, "footR": footR, "foot_yaw": foot_yaw,
        "use_ik": True,
    }


def _keeper_pose_fail(dt):
    """Bombastic failure branch (04_1): violent resistance skid -> whiplash breakthrough -> full 185-deg airborne
    corkscrew knockback launch sideways as the ball rips through the red-purple flames!"""
    if dt < FAIL_BREAK_DT:
        base = _keeper_pose_main(T_SPLIT + dt)
        s = smooth(span(dt, 0.0, FAIL_BREAK_DT))
        base["waist_t"][2] -= 3.5 * s
        base["waist_r"][0] -= 16.0 * s
        base["chest_r"][0] -= 12.0 * s
        return base

    # Full anime knockback launch: sudden whiplash snap -> hurled high airborne in a violent 185-deg sideways corkscrew!
    u = span(dt, FAIL_BREAK_DT, FAIL_DUR)
    u_blast = ease_out(u, 1.35)
    u_whip = ease_out(span(dt, FAIL_BREAK_DT, FAIL_BREAK_DT + 0.18), 2.2)
    air_arc = math.sin(min(1.0, span(dt, FAIL_BREAK_DT, FAIL_DUR + 0.08)) * math.pi)
    kick_osc = math.sin((dt - FAIL_BREAK_DT) * 14.0)

    wx = lerp(0.0, -36.0, u_blast)
    wy = lerp(8.8, 7.5, u_blast) + 12.5 * air_arc
    wz = lerp(-4.0, -34.0, u_blast)

    # Full corkscrew sideways tumble!
    pitch = lerp(-24.0, -98.0, u_blast) - 18.0 * u_whip
    yaw = lerp(0.0, -118.0, u_blast)
    roll = lerp(0.0, 185.0, ease_in(u, 1.15))

    # Arms blown violently wide & upward in shock recoil
    u_arm = ease_out(span(dt, FAIL_BREAK_DT, FAIL_BREAK_DT + 0.28), 2.0)
    a1L = lerp3([4.0, -74.0, -22.0], [-64.0, 56.0, 32.0], u_arm)
    a2L = lerp3([6.0, -24.0, 0.0], [0.0, -14.0, 0.0], u_arm)
    a1R = lerp3([4.0, 74.0, 22.0], [-48.0, -52.0, -24.0], u_arm)
    a2R = lerp3([6.0, 24.0, 0.0], [0.0, 22.0, 0.0], u_arm)

    # Legs scissoring wildly through mid-air!
    l1L = [lerp(-24.0, -82.0, air_arc) + 18.0 * kick_osc, 0.0, 34.0 * u_blast]
    l2L = [lerp(36.0, 96.0, air_arc), 0.0, 0.0]
    l1R = [lerp(-16.0, -38.0, air_arc) - 22.0 * kick_osc, 0.0, -32.0 * u_blast]
    l2R = [lerp(28.0, 70.0, air_arc), 0.0, 0.0]

    return {
        "root_z": GK_Z - 7.5,
        "waist_t": [wx, wy, wz],
        "waist_r": [pitch, yaw, roll],
        "chest_r": [-34.0 * u_blast, -28.0 * u_blast, 24.0 * u_blast],
        "head_r": [-38.0 * u_blast, 42.0 * u_blast, -24.0 * u_blast],
        "arm1L": a1L, "arm2L": a2L, "arm3L": [0.0, 0.0, 0.0],
        "arm1R": a1R, "arm2R": a2R, "arm3R": [0.0, 0.0, 0.0],
        "leg1L": l1L, "leg2L": l2L, "leg3L": [38.0 * air_arc, 0.0, 0.0],
        "leg1R": l1R, "leg2R": l2R, "leg3R": [34.0 * air_arc, 0.0, 0.0],
        "hair": [84.0 * u_blast, 0.0, 38.0 * air_arc],
        "mant": [98.0 * u_blast, 0.0, 44.0 * air_arc],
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
        joints["root"]["t"][f] = [0.0, 0.0, p.get("root_z", GK_Z)]
        joints["root"]["r"][f] = kit.IDENTITY

        wt = p["waist_t"]
        joints["waist"]["t"][f] = [wt[0] * scale_y, wt[1] * scale_y, wt[2] * scale_y]
        joints["waist"]["r"][f] = author.euler(p["waist_r"])
        joints["chest"]["r"][f] = author.euler(p["chest_r"])
        joints["head"]["r"][f] = author.euler(p["head_r"])

        for jn in ("arm1L", "arm2L", "arm3L", "arm1R", "arm2R", "arm3R"):
            joints[jn]["r"][f] = author.euler(p[jn])
        for jn in ("hailL", "hairR", "hair_buck"):
            if jn in joints:
                joints[jn]["r"][f] = author.euler(p["hair"])
        for jn in ("mant1", "mant2"):
            if jn in joints:
                joints[jn]["r"][f] = author.euler(p["mant"])

        if p["use_ik"]:
            fy = p.get("foot_yaw", 0.0)
            kit.place_foot(joints, "L", f, [p["footL"][0] * scale_y, p["footL"][1] * scale_y, p["footL"][2] * scale_y],
                           foot_frame=kit.yaw(fy) if fy else None)
            kit.place_foot(joints, "R", f, [p["footR"][0] * scale_y, p["footR"][1] * scale_y, p["footR"][2] * scale_y],
                           foot_frame=kit.yaw(-fy) if fy else None)
        else:
            for jn in ("leg1L", "leg2L", "leg3L", "leg1R", "leg2R", "leg3R"):
                joints[jn]["r"][f] = author.euler(p[jn])

    # Peel the keeper out of the planted stance, arms first and boots last, without sinking into the turf.
    first = F_FAIL_0 + k(FAIL_BREAK_DT)
    planted = {name: {c: track[c][first - 1] for c in "tr"} for name, track in joints.items()}
    soles = [(["leg3" + s, "leg2" + s, "leg1" + s, "waist", "root"], point)
             for s in "LR" for point in ((0.0, -1.78, 1.75), (0.0, -1.78, -0.8))]
    turf = min(kit.world_point(joints, chain, first - 1, point)[1] for chain, point in soles)
    for f in range(first, first + 9):
        for name, track in joints.items():
            delay, length = (1, 8) if name.startswith("leg") else (0, 4) if name.startswith("arm") else (0, 6)
            u = smooth(span(f + 1 - first, delay, delay + length))
            track["r"][f] = kit.blend_rotation(planted[name]["r"], track["r"][f], u)
            track["t"][f] = lerp3(planted[name]["t"], track["t"][f], u)
        sunk = turf - min(kit.world_point(joints, chain, f, point)[1] for chain, point in soles)
        joints["waist"]["t"][f][1] += max(0.0, sunk)

    return joints


def compute_palm_centers(joints_m):
    """Exact world-space midpoint between Endou's left and right gloved palms at every frame!"""
    chain_l = ("arm3L", "arm2L", "arm1L", "chest", "waist", "root")
    chain_r = ("arm3R", "arm2R", "arm1R", "chest", "waist", "root")
    mids = []
    for f in range(FRAMES):
        pl = kit.world_point(joints_m, chain_l, f, (1.1, 0.0, 0.0))
        pr = kit.world_point(joints_m, chain_r, f, (-1.1, 0.0, 0.0))
        mid = scale3(add3(pl, pr), 0.5)
        mids.append(mid)
    return mids


# Populated once in main() from the real M-body skeleton so ball & effects lock dead-center into the keeper's hands!
PALM_CENTERS = []


def hand_target(f):
    return PALM_CENTERS[min(max(0, f), FRAMES - 1)]


# ---------------------------------------------------------------- ball trajectory (locked straight into palms on catch!)

def ball_world_at_frame(f):
    """Ball center in world space (before subtracting BALL_Y_OFFSET) plus (spin_rate_x, squash_z)."""
    hand = hand_target(f)
    if is_fail_frame(f):
        dt = fail_dt(f)
        if dt < FAIL_BREAK_DT:
            jitter = 0.42 * math.sin(dt * 92.0)
            push = smooth(span(dt, 0.0, FAIL_BREAK_DT)) * 2.8
            return [hand[0] + jitter, hand[1] + 0.25 * math.cos(dt * 78.0), hand[2] + 0.4 - push], 950.0, 0.86
        # Ball blasts straight past the keeper through the shattered flames (cutscene fades out before net bounce!)
        start_b = hand_target(F_FAIL_0 + k(FAIL_BREAK_DT) - 1)
        u = ease_out(span(dt, FAIL_BREAK_DT, FAIL_DUR), 1.25)
        bx = lerp(start_b[0], 11.5, u)
        by = lerp(start_b[1], 16.0, u)
        bz = lerp(start_b[2] - 2.4, -552.0, u)
        return [bx, by, bz], 1650.0, 1.20

    t = f / KF
    hit_hand = hand_target(k(T_IMPACT))
    if t < 0.72:
        # Cut 00 opening: Blistering high-speed rocket ball streaks right across camera foreground toward Endou!
        u = span(t, 0.0, 0.72)
        bx = lerp(-18.0, -2.5, ease_out(u, 1.3))
        by = lerp(16.0, 14.0, u)
        bz = lerp(GK_Z + 125.0, GK_Z + 44.0, ease_in(u, 1.15))
        return [bx, by, bz], 2200.0, 1.28
    if t < 5.52:
        # Held far out in midfield during prayer & seed ignition so Cut 03 rocket approach hits with massive velocity!
        return [0.0, hit_hand[1] + 1.5, GK_Z + 225.0], 2400.0, 1.30
    if t < T_IMPACT:
        # Cut 03 climax: Rocket ball screams 225 units straight into Endou's gloves in 0.60 s with heavy stretch!
        u = ease_in(span(t, 5.52, T_IMPACT), 1.35)
        return [0.0, lerp(hit_hand[1] + 1.5, hit_hand[1], u), lerp(GK_Z + 225.0, hit_hand[2] + 0.4, u)], 2600.0, 1.32
    if t < T_ERUPT_END:
        # Locked inside Endou's straining gloves — violent spin & vibration during resistance, killed dead at T_ERUPT_END!
        res_env = 1.0 - smooth(span(t, T_IMPACT + 0.82, T_ERUPT_END - 0.04))
        tremor_x = 0.55 * math.sin(t * 95.0) * res_env
        tremor_y = 0.35 * math.cos(t * 112.0) * res_env
        spin = lerp(2200.0, 0.0, smooth(span(t, T_IMPACT + 0.72, T_ERUPT_END - 0.03)))
        sq = lerp(0.76, 1.0, smooth(span(t, T_IMPACT + 0.76, T_ERUPT_END - 0.03)))
        return [hand[0] + tremor_x, hand[1] + tremor_y, hand[2] + 0.4], spin, sq
    # Cut 05 (success end): Ball sits DEAD CENTER clamped between Endou's two gloved hands!
    return [hand[0], hand[1], hand[2] + 0.4], 0.0, 1.0


def ball_track():
    ts, rs, ss = [], [], []
    angle = 0.0
    for f in range(FRAMES):
        pos, spin_deg_s, sq = ball_world_at_frame(f)
        angle += spin_deg_s / KF
        ts.append([pos[0], pos[1] - BALL_Y_OFFSET, pos[2]])
        rs.append(author.euler([angle, 0.0, 0.0]))
        inv = 1.0 / math.sqrt(max(0.5, sq))
        ss.append([inv, inv, sq])
    return ts, rs, ss


# ---------------------------------------------------------------- seed positions (4-then-3 -> ignite -> converge)

def seed_world_at(i, f):
    """Returns (pos, u_conv, a_pod, a_flame) for seed i (0..6) at main frame f."""
    rest = SEED_REST_POS[i]
    spawn_t = SEED_SPAWN_T[i]

    if is_fail_frame(f):
        return list(hand_target(k(T_IMPACT))), 1.0, 0.0, 0.0

    t = f / KF
    if t < spawn_t:
        return list(rest), 0.0, 0.0, 0.0

    bob_y = 0.48 * math.sin((t - spawn_t) * 3.6 + i * 1.1)
    bob_x = 0.24 * math.cos((t - spawn_t) * 2.7 + i * 0.9)
    pos = [rest[0] + bob_x, rest[1] + bob_y, rest[2]]

    if t < T_IGNITE:
        pop = smooth(span(t, spawn_t, spawn_t + 0.14))
        return pos, 0.0, pop, 0.0

    if t < T_CONV_START:
        # Dark pod stays visibly glowing/charred inside the dancing flame (scales slightly smaller) so it truly looks
        # like the SEED ITSELF caught fire!
        pod_vis = lerp(1.0, 0.72, smooth(span(t, T_IGNITE, T_IGNITE + 0.25)))
        flame_in = smooth(span(t, T_IGNITE, T_IGNITE + 0.14))
        flare = pulse(t, T_IGNITE + 0.10, 0.08, 0.34) * 1.6
        out_dir = kit.unit([rest[0], rest[1] - 14.5, 0.0])
        pos = add3(pos, scale3(out_dir, flare))
        return pos, 0.0, pod_vis, flame_in

    if t < T_IMPACT + 0.08:
        u = ease_in(span(t, T_CONV_START, T_IMPACT), 2.1)
        target = hand_target(k(T_IMPACT))
        base = lerp3(pos, target, u)
        swirl_ang = math.pi * u
        perp_x = -(rest[1] - 14.5) * 0.15 * math.sin(swirl_ang)
        perp_y = rest[0] * 0.11 * math.sin(swirl_ang)
        z_arc = 5.5 * math.sin(swirl_ang)
        cur = [base[0] + perp_x, base[1] + perp_y, base[2] + z_arc]
        fade = 1.0 - smooth(span(t, T_IMPACT, T_IMPACT + 0.08))
        return cur, u, 0.65 * fade, fade

    return list(hand_target(k(T_IMPACT))), 1.0, 0.0, 0.0


# ---------------------------------------------------------------- camera choreography (unhurried, dramatic anime framing)

def camera_at_frame(f):
    if is_fail_frame(f):
        dt = fail_dt(f)
        if dt < FAIL_BREAK_DT:
            j = kit.shake(dt * KF, 0.0, 2.0, decay=4.5, length=14)
            return [6.0 + j[0], 12.0 + j[1], GK_Z + 56.0 + j[2]], [0.0, 14.0, GK_Z + 2.0]
        # Dramatic whip-pan camera tracking Endou's high airborne corkscrew launch sideways!
        u = ease_out(span(dt, FAIL_BREAK_DT, FAIL_DUR), 1.4)
        j = kit.shake((dt - FAIL_BREAK_DT) * KF, 0.0, 3.2, decay=4.5, length=18)
        eye = [lerp(18.0, 26.0, u) + j[0], lerp(11.0, 14.5, u) + j[1], lerp(GK_Z + 44.0, GK_Z + 18.0, u) + j[2]]
        look = [lerp(-4.0, -24.0, u), lerp(12.5, 14.5, u), lerp(GK_Z - 6.0, GK_Z - 28.0, u)]
        return eye, look

    t = f / KF
    # Cut 00 (0.00-1.65 s): Deliberate sweep from angled midfield shot into serene centered front view of prayer!
    if t < 1.65:
        u = smooth(span(t, 0.0, 1.55))
        eye = [lerp(-26.0, 0.0, u), lerp(15.5, 13.4, u), lerp(GK_Z + 72.0, GK_Z + 43.0, u)]
        look = [lerp(-6.0, 0.0, u), lerp(14.2, 14.6, u), lerp(GK_Z + 8.0, GK_Z + 1.0, u)]
        return eye, look

    # Cut 01 (1.65-3.75 s): Unhurried framing of keeper + goal arch for the asymmetric 4-then-3 dark pod reveal!
    if t < 3.75:
        u = span(t, 1.65, 3.75)
        pan_x = lerp(-5.5, 3.5, smooth(span(t, 2.45, 3.25)))
        pan_x = lerp(pan_x, 0.0, smooth(span(t, 3.25, 3.75)))
        eye = [pan_x, lerp(14.6, 16.0, u), lerp(GK_Z + 49.0, GK_Z + 63.0, smooth(u))]
        look = [pan_x * 0.25, 16.5, GK_Z + 1.0]
        return eye, look

    # Cut 02 (3.75-5.20 s): Full 7-seed arch framing as keeper throws arms wide and all 7 pods burst into flames!
    if t < 5.20:
        u = span(t, 3.75, 5.20)
        punch = pulse(t, T_IGNITE + 0.08, 0.06, 0.30) * 5.0
        j = kit.shake(t * KF, T_IGNITE * KF, 1.6, decay=3.5, length=12)
        eye = [lerp(-4.0, 4.0, u) + j[0], 14.4 - 1.0 * smooth(span(t, T_IGNITE, 5.20)) + j[1],
               lerp(GK_Z + 61.0, GK_Z + 66.0, u) - punch + j[2]]
        look = [0.0, 16.2, GK_Z + 1.0]
        return eye, look

    # Cut 03 (5.20-6.25 s): Kinetic angled zoom-in as the 7 burning flame-seeds & ball converge into Endou's hands!
    if t < T_SPLIT:
        u = ease_in(span(t, 5.20, T_IMPACT), 1.4)
        j = kit.shake(t * KF, T_IMPACT * KF, 2.2, decay=3.5, length=10)
        eye = [lerp(18.0, 8.0, u) + j[0], lerp(16.0, 13.0, u) + j[1], lerp(GK_Z + 64.0, GK_Z + 40.0, u) + j[2]]
        look = [0.0, lerp(15.5, 13.8, u), GK_Z + 3.0]
        return eye, look

    # Cut 04 (6.25-7.45 s, SUCCESS): Intense low-angle resistance camera — jolts back with Endou's 12-unit cleat skid,
    # framing the ball & straining gloves squarely at chest height until the exact instant the shot is stopped!
    if t < T_ERUPT_END:
        u = span(t, T_SPLIT, T_ERUPT_END)
        skid_z = -12.0 * ease_out(span(t, T_IMPACT, T_IMPACT + 0.44), 1.9) + 2.0 * smooth(span(t, T_IMPACT + 0.85, T_ERUPT_END - 0.06))
        j = kit.shake(t * KF, T_SPLIT * KF, 2.8, decay=7.0, length=34)
        eye = [lerp(16.0, -12.0, ease_out(u, 1.2)) + j[0], lerp(11.4, 13.6, u) + j[1],
               GK_Z + skid_z + lerp(36.0, 48.0, ease_out(u, 1.5)) + j[2]]
        look = [0.0, 13.6, GK_Z + skid_z + 2.5]
        return eye, look

    # Cut 05 (7.38-9.08 s, SUCCESS END): IMMEDIATE cut as smoke bursts out to a slightly different heroic 3/4 angle & closer portrait,
    # showing Endou's face crystal-clear with outstretched arms & wide gritty stance as charcoal smoke billows behind!
    u = smooth(span(t, T_ERUPT_END, T_END))
    skid_final = -8.0
    eye = [lerp(13.5, 9.5, u), lerp(14.2, 15.0, u), GK_Z + skid_final + lerp(30.5, 26.5, u)]
    look = [lerp(0.5, 0.2, u), lerp(13.8, 14.5, u), GK_Z + skid_final + 3.0]
    return eye, look


def camera_roll_at_frame(f):
    if is_fail_frame(f):
        dt = fail_dt(f)
        return lerp(-3.0, 10.0, smooth(span(dt, FAIL_BREAK_DT, FAIL_BREAK_DT + 0.48))) * (1.0 - 0.5 * span(dt, 1.1, FAIL_DUR))
    t = f / KF
    if t < 1.65:
        return lerp(-3.5, 0.0, smooth(span(t, 0.0, 1.2)))
    if t < 3.75:
        return 0.0
    if t < 5.20:
        return 3.2 * pulse(t, T_IGNITE + 0.10, 0.08, 0.45)
    if t < T_SPLIT:
        return lerp(2.0, -4.5, span(t, 5.20, T_IMPACT))
    if t < T_ERUPT_END:
        return lerp(-4.0, 2.0, span(t, T_SPLIT, T_ERUPT_END))
    return 0.0


# ---------------------------------------------------------------- 3D effect meshes & authentic Red/Purple fire

SEEDS_EFF, FIRE_EFF, SMOKE_EFF = 1, 2, 3
EFFECTS = (SEEDS_EFF, FIRE_EFF, SMOKE_EFF)
HIDDEN = [0.0, 0.0, 0.0]


def square(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size * 0.5
    return [[((-h, -h, 0), (0, 1), colour), ((h, -h, 0), (1, 1), colour),
             ((h, h, 0), (1, 0), colour), ((-h, h, 0), (0, 0), colour)]]


def flame_quad(width=1.0, height=1.45, colour=(1.0, 1.0, 1.0)):
    """Upward-anchored dancing flame billboard (bottom near seed center, flame licks tall upward along +Y!)."""
    hw = width * 0.5
    return [[((-hw, -height * 0.30, 0), (0, 1), colour), ((hw, -height * 0.30, 0), (1, 1), colour),
             ((hw, height * 0.70, 0), (1, 0), colour), ((-hw, height * 0.70, 0), (0, 0), colour)]]


def diamond_pod_mesh(radius=1.75, height=2.85):
    """Sculpted 3D 4-sided faceted diamond seed pod (bipyramid along Y)."""
    top = (0.0, height, 0.0)
    bot = (0.0, -height, 0.0)
    ring_pts = [(radius, 0.0, 0.0), (0.0, 0.0, radius), (-radius, 0.0, 0.0), (0.0, 0.0, -radius)]
    polys = []
    for i in range(4):
        a, b = ring_pts[i], ring_pts[(i + 1) % 4]
        c_top = (1.0, 0.96, 0.96) if i % 2 == 0 else (0.76, 0.72, 0.80)
        c_bot = (0.68, 0.64, 0.72) if i % 2 == 0 else (0.52, 0.48, 0.58)
        polys.append([(a, (0.0, 0.5), c_top), (b, (1.0, 0.5), c_top), (top, (0.5, 0.0), (1.0, 1.0, 1.0))])
        polys.append([(b, (1.0, 0.5), c_bot), (a, (0.0, 0.5), c_bot), (bot, (0.5, 1.0), (0.55, 0.50, 0.62))])
    return polys


def flame_vortex_mesh(r_bot=7.5, r_top=22.0, height=34.0, segs=12, u_rep=2.0):
    """Open-ended flaring 3D cylinder/cone wall of roaring anime fire (Level-5 Burn Out / Fire Tornado style!).
    Scrolls horizontally in U (transS) so the jagged upward-licking flame tongues swirl & roar!"""
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        u0 = u_rep * i / segs
        u1 = u_rep * (i + 1) / segs
        p00 = (r_bot * math.cos(a0), 0.0, r_bot * math.sin(a0))
        p10 = (r_bot * math.cos(a1), 0.0, r_bot * math.sin(a1))
        # Subtle waist curve for organic billowing fire column
        r_mid = lerp(r_bot, r_top, 0.58) * 1.08
        p0m = (r_mid * math.cos(a0), height * 0.48, r_mid * math.sin(a0))
        p1m = (r_mid * math.cos(a1), height * 0.48, r_mid * math.sin(a1))
        p01 = (r_top * math.cos(a0), height, r_top * math.sin(a0))
        p11 = (r_top * math.cos(a1), height, r_top * math.sin(a1))
        c_b, c_m, c_t = (1.0, 1.0, 1.0), (1.0, 0.96, 0.94), (0.94, 0.88, 0.92)
        polys.append([(p00, (u0, 1.0), c_b), (p10, (u1, 1.0), c_b), (p1m, (u1, 0.5), c_m), (p0m, (u0, 0.5), c_m)])
        polys.append([(p0m, (u0, 0.5), c_m), (p1m, (u1, 0.5), c_m), (p11, (u1, 0.0), c_t), (p01, (u0, 0.0), c_t)])
    return polys


def flame_curtain_mesh(width=34.0, height=34.0, curve_z=7.5, segs=6, u_rep=1.5):
    """Wide curved 3D sheet of roaring upward-licking anime flames spanning across the goal mouth!"""
    polys = []
    for i in range(segs):
        t0, t1 = i / segs, (i + 1) / segs
        x0, x1 = (t0 - 0.5) * width, (t1 - 0.5) * width
        z0 = -curve_z * (2 * t0 - 1) ** 2
        z1 = -curve_z * (2 * t1 - 1) ** 2
        u0, u1 = t0 * u_rep, t1 * u_rep
        polys.append([
            ((x0, 0.0, z0), (u0, 1.0), (1.0, 1.0, 1.0)),
            ((x1, 0.0, z1), (u1, 1.0), (1.0, 1.0, 1.0)),
            ((x1, height, z1 + 3.0), (u1, 0.0), (0.96, 0.92, 0.95)),
            ((x0, height, z0 + 3.0), (u0, 0.0), (0.96, 0.92, 0.95)),
        ])
    return polys


def ribbon_strip(colour=(1.0, 1.0, 1.0)):
    """Unit crossed-strip along +Y (y=0 tail -> y=1 head) for converging fiery seed trails."""
    return [
        [((-0.5, 0, 0), (0, 1), colour), ((0.5, 0, 0), (1, 1), colour),
         ((0.5, 1, 0), (1, 0), colour), ((-0.5, 1, 0), (0, 0), colour)],
        [((0, 0, -0.5), (0, 1), colour), ((0, 0, 0.5), (1, 1), colour),
         ((0, 1, 0.5), (1, 0), colour), ((0, 1, -0.5), (0, 0), colour)],
    ]


class Part:
    def __init__(self, name, texture, polygons, poly_id, scroll_u=0.0, scroll_v=0.0, **material):
        self.name, self.texture, self.polygons, self.poly_id = name, texture, polygons, poly_id
        self.scroll_u, self.scroll_v, self.material = scroll_u, scroll_v, material
        self.t = [[0.0, 0.0, 0.0] for _ in range(EF_FRAMES)]
        self.r = [kit.IDENTITY] * EF_FRAMES
        self.s = [HIDDEN] * EF_FRAMES
        self.alpha = [0] * EF_FRAMES

    def show(self, ef, t, r, s, alpha):
        self.t[ef], self.r[ef] = list(t), r
        self.s[ef] = [s, s, s] if isinstance(s, (int, float)) else list(s)
        self.alpha[ef] = max(0, min(31, round(alpha)))

    def billboard(self, ef, t, eye, size, alpha, spin=0.0, sx=None, sy=None):
        w = size if sx is None else sx
        h = size if sy is None else sy
        self.show(ef, t, kit.billboard(t, eye, spin), [w, h, 1.0], alpha)


def seeds_effect(eyes):
    """Effect 1: 7 dark obsidian diamond pods -> spawn/ignite rings -> REAL licking red/purple flames -> fire ribbons."""
    pods = [Part(f"pod{i}", "ssb_pod", diamond_pod_mesh(1.75, 2.85), 10 + i) for i in range(7)]
    rings = [Part(f"ring{i}", f"ssb_ring_{SEED_COLOR[i]}", square(1.0), 17 + i) for i in range(7)]
    flames = [Part(f"flm{i}", f"ssb_sflm_{SEED_COLOR[i]}", flame_quad(1.0, 1.45), 24 + i) for i in range(7)]
    ribbons = [Part(f"rib{i}", f"ssb_rib_{SEED_COLOR[i]}", ribbon_strip(), 31 + i) for i in range(7)]

    for ef in range(EF_FRAMES):
        mf = ef_to_main_frame(ef)
        if is_fail_frame(mf):
            continue
        t = mf / KF
        eye = eyes[mf]
        for i in range(7):
            pos, u_conv, a_pod, a_flm = seed_world_at(i, mf)
            spawn_t = SEED_SPAWN_T[i]

            # 1) Dark obsidian diamond pod — spins solemnly while praying, then stays burning inside its flame crown!
            if a_pod > 0.01:
                pop = ease_out(span(t, spawn_t, spawn_t + 0.16), 2.2)
                ignite_shrink = lerp(1.0, 0.72, smooth(span(t, T_IGNITE, T_IGNITE + 0.20)))
                sc = lerp(0.15, 1.0, pop) * ignite_shrink
                spin_rate = 100.0 if t < T_IGNITE else 260.0
                rot = author.euler([10.0 * math.sin(t * 2.5 + i), (t - spawn_t) * spin_rate + i * 51.0, 6.0 * math.cos(t * 2.0 + i)])
                pods[i].show(ef, pos, rot, sc, 30 * a_pod)

            # 2) Crisp spawn flash ring + ignition burst ring!
            if spawn_t <= t <= spawn_t + 0.32:
                u_r = span(t, spawn_t, spawn_t + 0.32)
                rings[i].billboard(ef, pos, eye, lerp(2.0, 12.5, ease_out(u_r, 2.0)), 28 * (1.0 - u_r) ** 1.3, u_r * 90)
            elif T_IGNITE <= t <= T_IGNITE + 0.38:
                u_r = span(t, T_IGNITE, T_IGNITE + 0.38)
                rings[i].billboard(ef, pos, eye, lerp(3.5, 18.0, ease_out(u_r, 2.0)), 30 * (1.0 - u_r) ** 1.2, -u_r * 120)

            # 3) REAL dancing licking teardrop flame wrapping each ignited seed (flickers & stretches upward like a torch!)
            if a_flm > 0.01:
                flicker_x = 1.0 + 0.14 * math.sin(t * 32.0 + i * 2.3)
                flicker_y = 1.0 + 0.24 * math.sin(t * 26.0 + i * 1.7 + 0.8)
                sway_deg = 8.0 * math.sin(t * 18.0 + i * 1.9)
                ignite_burst = 1.0 + 0.45 * pulse(t, T_IGNITE + 0.08, 0.06, 0.22)
                base_w = 6.8 * flicker_x * ignite_burst * (1.0 - 0.15 * u_conv)
                base_h = 8.2 * flicker_y * ignite_burst * (1.0 - 0.12 * u_conv)
                # Slightly forward of the pod so the licking flame visibly engulfs the dark diamond!
                fpos = [pos[0], pos[1] + 0.5, pos[2] + 0.4]
                flames[i].billboard(ef, fpos, eye, 1.0, 30 * a_flm, spin=sway_deg, sx=base_w, sy=base_h)

            # 4) Curling red & purple fire ribbon trailing behind each streaking ignited seed!
            if T_CONV_START <= t <= T_IMPACT + 0.08:
                prev_pos, _, _, _ = seed_world_at(i, max(0, mf - 3))
                delta = sub3(pos, prev_pos)
                dist = math.sqrt(kit.dot(delta, delta))
                if dist > 0.15:
                    tail = sub3(pos, scale3(kit.unit(delta), min(19.0, dist * 4.0 + 4.5)))
                    rot_r = kit.ribbon(tail, pos, eye)
                    length = math.sqrt(kit.dot(sub3(pos, tail), sub3(pos, tail)))
                    fade = smooth(span(t, T_CONV_START, T_CONV_START + 0.08)) * (1.0 - smooth(span(t, T_IMPACT, T_IMPACT + 0.08)))
                    ribbons[i].show(ef, tail, rot_r, [3.8, length, 3.8], 29 * fade)

    return pods + rings + flames + ribbons


def fire_jet_mesh(r_bot=1.8, r_top=8.5, length=26.0, segs=8, u_rep=1.5):
    """Focused 3D tapering fire jet streaming radially OUTWARD from the ball-catch point along +Y!"""
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        u0 = u_rep * i / segs
        u1 = u_rep * (i + 1) / segs
        r_mid = lerp(r_bot, r_top, 0.55) * 1.12
        # Slight organic curl toward the tip so jets feel like roaring whipped fire, not stiff cones!
        p00 = (r_bot * math.cos(a0), 0.0, r_bot * math.sin(a0))
        p10 = (r_bot * math.cos(a1), 0.0, r_bot * math.sin(a1))
        p0m = (r_mid * math.cos(a0) + 1.2, length * 0.48, r_mid * math.sin(a0))
        p1m = (r_mid * math.cos(a1) + 1.2, length * 0.48, r_mid * math.sin(a1))
        p01 = (r_top * math.cos(a0) + 3.2, length, r_top * math.sin(a0) - 2.0)
        p11 = (r_top * math.cos(a1) + 3.2, length, r_top * math.sin(a1) - 2.0)
        c_b, c_m, c_t = (1.0, 1.0, 1.0), (1.0, 0.96, 0.94), (0.94, 0.88, 0.92)
        polys.append([(p00, (u0, 1.0), c_b), (p10, (u1, 1.0), c_b), (p1m, (u1, 0.5), c_m), (p0m, (u0, 0.5), c_m)])
        polys.append([(p0m, (u0, 0.5), c_m), (p1m, (u1, 0.5), c_m), (p11, (u1, 0.0), c_t), (p01, (u0, 0.0), c_t)])
    return polys


def fire_eruption_effect(eyes):
    """Effect 2: Focused purple-outlined crimson-red fire STREAMING violently outward from the exact ball-catch point!
    Leaves the keeper's straining silhouette and the goal frame clearly visible around the fire blast."""
    # 1) Twin counter-rotating deflection fire cones centered RIGHT ON THE BALL-CATCH POINT, flaring backward (-Z)
    # around the keeper's arms like an intense fire shock-cone deflecting off the gloves!
    cone_p = Part("cone_p", "ssb_wall_p", flame_vortex_mesh(r_bot=2.8, r_top=14.5, height=22.0, segs=10, u_rep=2.0),
                  10, scroll_u=2.2, repeat=(True, False))
    cone_r = Part("cone_r", "ssb_wall_r", flame_vortex_mesh(r_bot=2.2, r_top=11.5, height=18.0, segs=10, u_rep=2.0),
                  11, scroll_u=-2.6, repeat=(True, False))

    # 2) 6 Roaring curling 3D fire jets streaming radially outward & backward directly from the ball-catch point!
    jet_specs = [
        # (name, tex, pitch_x, yaw_y, roll_z, length, scroll_u)
        ("jet_r0", "ssb_wall_r", -22,  14,  48, 25.0,  2.4),  # upper-left stream
        ("jet_r1", "ssb_wall_r", -22, -14, -48, 25.0, -2.4),  # upper-right stream
        ("jet_p0", "ssb_wall_p", -28,  18,  84, 24.0, -2.1),  # wide-left jet
        ("jet_p1", "ssb_wall_p", -28, -18, -84, 24.0,  2.1),  # wide-right jet
        ("jet_r2", "ssb_wall_r", -18,   0,  16, 23.0,  2.7),  # high-left licking plume
        ("jet_p2", "ssb_wall_p", -18,   0, -18, 23.0, -2.7),  # high-right licking plume
    ]
    jets = [
        Part(nm, tx, fire_jet_mesh(r_bot=1.8, r_top=7.5, length=L, segs=8, u_rep=1.5), 12 + idx,
             scroll_u=su, repeat=(True, False))
        for idx, (nm, tx, _, _, _, L, su) in enumerate(jet_specs)
    ]

    # 3) 6 Rolling boiling purple-red fireball puffs streaming directly out of the ball-catch contact point!
    billow_specs = [
        # (name, tex, dir_x, dir_y, dir_z, base_sz, reach, delay)
        ("blw_p0", "ssb_blw_p", -0.95,  0.45, -0.55, 9.5, 22.0, 0.00),
        ("blw_p1", "ssb_blw_p",  0.95,  0.45, -0.55, 9.5, 22.0, 0.03),
        ("blw_p2", "ssb_blw_p",  0.00,  0.98, -0.45, 10.5, 20.0, 0.06),
        ("blw_r0", "ssb_blw_r", -0.85,  0.15, -0.40, 8.2, 18.0, 0.01),
        ("blw_r1", "ssb_blw_r",  0.85,  0.15, -0.40, 8.2, 18.0, 0.04),
        ("blw_r2", "ssb_blw_r",  0.00,  0.88, -0.35, 8.8, 17.0, 0.07),
    ]
    billows = [Part(nm, tx, square(1.0), 18 + idx) for idx, (nm, tx, *_) in enumerate(billow_specs)]

    # 4) Intense impact flash core & staggered Red + Purple heat shock rings centered on the ball!
    core = Part("core_flash", "ssb_core", square(1.0), 25)
    wave_r = Part("wave_r", "ssb_ring_r", square(1.0), 26)
    wave_p = Part("wave_p", "ssb_ring_p", square(1.0), 27)

    # 5) Fail breakthrough trailing flame cones ripping behind the ball into the net!
    brk_r = Part("brk_r", "ssb_wall_r", flame_vortex_mesh(r_bot=2.8, r_top=11.0, height=24.0, segs=8, u_rep=1.5),
                 28, scroll_u=2.8, repeat=(True, False))
    brk_p = Part("brk_p", "ssb_wall_p", flame_vortex_mesh(r_bot=3.8, r_top=14.0, height=28.0, segs=8, u_rep=1.5),
                 29, scroll_u=-2.4, repeat=(True, False))

    for ef in range(EF_FRAMES):
        mf = ef_to_main_frame(ef)
        eye = eyes[mf]

        if is_fail_frame(mf):
            dt = fail_dt(mf)
            age = (T_SPLIT - T_IMPACT) + dt
            origin = hand_target(mf) if dt < FAIL_BREAK_DT else hand_target(F_FAIL_0 + k(FAIL_BREAK_DT) - 1)
            shatter_fade = 1.0 - smooth(span(dt, FAIL_BREAK_DT + 0.06, FAIL_BREAK_DT + 0.65))
            if shatter_fade > 0.01:
                grow = ease_out(span(age, 0.0, 0.26), 1.8)
                blow = 1.0 + 0.55 * smooth(span(dt, FAIL_BREAK_DT, FAIL_BREAK_DT + 0.45))
                # Cones anchored right on the ball-glove contact point, flaring backward (-Z)!
                rot_cp = author.mul3(author.euler([0, age * 160, 0]), author.euler([-90.0, 0.0, 0.0]))
                rot_cr = author.mul3(author.euler([0, -age * 200, 0]), author.euler([-90.0, 0.0, 0.0]))
                cone_p.show(ef, origin, rot_cp, [1.0 * grow * blow, 1.05 * grow * blow, 1.0 * grow * blow], 28 * shatter_fade)
                cone_r.show(ef, origin, rot_cr, [0.95 * grow * blow, 1.0 * grow * blow, 0.95 * grow * blow], 29 * shatter_fade)
                for idx, (jt, (_, _, px, py, rz, _, _)) in enumerate(zip(jets, jet_specs)):
                    rot_j = author.euler([px - 18.0 * smooth(span(dt, FAIL_BREAK_DT, FAIL_BREAK_DT + 0.35)), py, rz + 8.0 * math.sin(age * 10 + idx)])
                    jt.show(ef, origin, rot_j, [0.95 * grow * blow, 1.05 * grow * blow, 0.95 * grow * blow], 28 * shatter_fade)
                for idx, (blw, (_, _, dx, dy, dz, bsz, rch, dly)) in enumerate(zip(billows, billow_specs)):
                    ub = ease_out(span(age, dly, dly + 0.65), 1.5)
                    bp = [origin[0] + dx * rch * ub * blow, origin[1] + dy * rch * ub, origin[2] + dz * rch * ub]
                    blw.billboard(ef, bp, eye, bsz * lerp(0.5, 1.4, ub), 27 * shatter_fade, (90 if idx % 2 else -90) * age)
                core.billboard(ef, origin, eye, 18.0 * blow, 28 * shatter_fade)
            if FAIL_BREAK_DT <= dt <= FAIL_NET_DT + 0.55:
                bpos, _, _ = ball_world_at_frame(mf)
                vis_b = smooth(span(dt, FAIL_BREAK_DT, FAIL_BREAK_DT + 0.08)) * (1.0 - smooth(span(dt, FAIL_NET_DT, FAIL_NET_DT + 0.55)))
                rot_r = author.mul3(author.euler([0, dt * 320, 0]), author.euler([90.0, 0.0, 0.0]))
                rot_p = author.mul3(author.euler([0, -dt * 260, 0]), author.euler([90.0, 0.0, 0.0]))
                brk_r.show(ef, bpos, rot_r, [1.0, 1.15, 1.0], 29 * vis_b)
                brk_p.show(ef, bpos, rot_p, [1.1, 1.25, 1.1], 27 * vis_b)
            continue

        t = mf / KF
        if t < T_IMPACT or t > T_ERUPT_END + 0.10:
            continue

        age = t - T_IMPACT
        grow = ease_out(span(age, 0.0, 0.24), 1.9)
        # Fire smoothly extinguishes & shrinks back right into the cut at T_ERUPT_END (6.95 -> 7.38 s)!
        fade = 1.0 - smooth(span(t, T_ERUPT_END - 0.42, T_ERUPT_END))
        extinguish_scale = lerp(1.0, 0.30, smooth(span(t, T_ERUPT_END - 0.40, T_ERUPT_END)))
        origin, _, _ = ball_world_at_frame(mf)
        throb = 1.0 + 0.12 * math.sin(age * 24.0)

        # 1) Twin counter-rotating deflection fire cones streaming backward (-Z) RIGHT OUT OF THE BALL-CATCH POINT!
        cone_origin = [origin[0], origin[1], origin[2] - 0.8]
        rot_cp = author.mul3(author.euler([0.0, age * 140.0, 0.0]), author.euler([-90.0, 0.0, 0.0]))
        rot_cr = author.mul3(author.euler([0.0, -age * 180.0, 0.0]), author.euler([-90.0, 0.0, 0.0]))
        cone_p.show(ef, cone_origin, rot_cp, [lerp(0.35, 1.08, grow) * extinguish_scale, lerp(0.30, 1.12, grow) * throb * extinguish_scale, lerp(0.35, 1.08, grow) * extinguish_scale], 28 * fade)
        cone_r.show(ef, cone_origin, rot_cr, [lerp(0.30, 0.96, grow) * extinguish_scale, lerp(0.28, 1.05, grow) * (1.0 + 0.10 * math.cos(age * 28.0)) * extinguish_scale, lerp(0.30, 0.96, grow) * extinguish_scale], 29 * fade)

        # 2) 6 Focused curling 3D fire jets blasting radially outward & slightly backward from the ball!
        for idx, (jt, (_, _, px, py, rz, _, _)) in enumerate(zip(jets, jet_specs)):
            stagger = (idx % 3) * 0.03
            ug = ease_out(span(age, stagger, stagger + 0.26), 1.9)
            if ug <= 0.01:
                continue
            whip = 8.0 * math.sin(age * 13.0 + idx * 1.5)
            pulse_l = 1.0 + 0.14 * math.sin(age * 22.0 + idx * 0.9)
            rot_j = author.euler([px + whip * 0.4, py + whip * 0.5, rz + whip])
            sx = lerp(0.35, 1.0, ug) * extinguish_scale
            sy = lerp(0.22, 1.08, ug) * pulse_l * extinguish_scale
            jt.show(ef, cone_origin, rot_j, [sx, sy, sx], 28 * fade)

        # 3) Rolling boiling crimson-violet fireball clouds streaming directly outward from the ball!
        for idx, (blw, (_, _, dx, dy, dz, bsz, rch, dly)) in enumerate(zip(billows, billow_specs)):
            if age < dly:
                continue
            cyc = ((age - dly) * 1.35) % 1.0
            ub = ease_out(cyc, 1.35)
            bp = [
                origin[0] + dx * lerp(2.5, rch, ub) + 1.2 * math.sin(age * 12.0 + idx),
                origin[1] + dy * lerp(1.0, rch, ub) + 2.5 * cyc,
                origin[2] + dz * lerp(1.5, rch, ub),
            ]
            a_cyc = smooth(span(cyc, 0.0, 0.16)) * (1.0 - smooth(span(cyc, 0.62, 1.0)))
            blw.billboard(ef, bp, eye, bsz * lerp(0.45, 1.25, ub), 27 * fade * a_cyc, (85 if idx % 2 else -85) * age + idx * 41)

        # 4) Crisp brief impact flash right at the ball + Red & Purple shockwave rings!
        core_fade = (1.0 - smooth(span(age, 0.08, 0.40))) * fade
        if core_fade > 0.01:
            core.billboard(ef, origin, eye, lerp(10.0, 26.0, ease_out(span(age, 0.0, 0.16), 2.0)), 30 * core_fade)

        for w_part, delay, reach in ((wave_r, 0.00, 56.0), (wave_p, 0.10, 52.0)):
            if delay <= age <= delay + 0.48:
                uw = span(age, delay, delay + 0.48)
                w_part.billboard(ef, origin, eye, lerp(5.0, reach, ease_out(uw, 2.0)), 29 * (1.0 - uw) ** 1.3, uw * 60.0)

    return [cone_p, cone_r] + jets + billows + [core, wave_r, wave_p, brk_r, brk_p]


def smoke_and_embers_effect(eyes):
    """Effect 3: Prayer mystic circle, red & purple embers, heavy billowing charcoal smoke on the catch, and fail dust."""
    pray = Part("pray_ring", "ssb_pray", square(1.0), 10)
    embers = [Part(f"emb{i}", f"ssb_spk_{('r', 'p')[i % 2]}", square(1.0), 12 + i) for i in range(4)]
    smokes = [Part(f"smk{i}", "ssb_smoke", square(1.0), 18 + i) for i in range(12)]
    dusts = [Part(f"dst{i}", "ssb_smoke", square(1.0), 32 + i) for i in range(3)]

    for ef in range(EF_FRAMES):
        mf = ef_to_main_frame(ef)
        eye = eyes[mf]
        if is_fail_frame(mf):
            dt = fail_dt(mf)
            for i, d in enumerate(dusts):
                start_d = 0.85 + i * 0.14
                if start_d <= dt <= start_d + 0.85:
                    ud = span(dt, start_d, start_d + 0.85)
                    px = lerp(-12.0 - i * 3.5, -25.0 - i * 3.0, ud)
                    py = lerp(2.2, 9.5 + i * 1.4, ease_out(ud, 1.6))
                    pz = GK_Z - lerp(15.0 + i * 3.0, 30.0 + i * 2.5, ud)
                    d.billboard(ef, [px, py, pz], eye, lerp(5.0, 15.0, ud), 26 * (1.0 - ud) ** 1.25, i * 45 + ud * 60)
            for i, e in enumerate(embers):
                if dt <= 1.35:
                    ue = span(dt, 0.0, 1.35)
                    ang = i * 2.39996
                    r_xy = 8.0 + 26.0 * ease_out(ue, 1.6)
                    pos = [r_xy * math.cos(ang), max(2.0, 13.5 + r_xy * 0.55 * math.sin(ang)), GK_Z - 4.0 - 54.0 * ue]
                    e.billboard(ef, pos, eye, lerp(4.2, 1.6, ue), 28 * (1.0 - ue))
            continue

        t = mf / KF
        # 1) Solemn mystic 7-point ground circle beneath Endou during prayer & ignition!
        if T_PRAY_START <= t <= T_IMPACT + 0.10:
            fin = smooth(span(t, T_PRAY_START, T_PRAY_CLASP))
            fout = 1.0 - smooth(span(t, T_IMPACT - 0.15, T_IMPACT + 0.10))
            flare = 1.0 + 0.25 * smooth(span(t, T_IGNITE, T_IGNITE + 0.28))
            rot_g = author.mul3(author.euler([0.0, 0.0, (t - T_PRAY_START) * 24.0]), author.euler([-90.0, 0.0, 0.0]))
            pray.show(ef, [0.0, 0.6, GK_Z], rot_g, [26.0 * flare, 26.0 * flare, 1.0], 26 * fin * fout)

        # 2) Rising red & purple embers from ignition through inferno and trailing softly into the catch!
        if T_IGNITE <= t <= T_END:
            for i, e in enumerate(embers):
                phase = ((t - T_IGNITE) * (0.68 + 0.10 * (i % 3)) + i * 0.27) % 1.0
                ang = i * 2.39996 + t * 1.3
                erupt_boost = 1.0 + 1.4 * pulse(t, T_IMPACT + 0.45, 0.14, 1.30)
                rad = (5.0 + 14.0 * phase) * erupt_boost
                px = rad * math.cos(ang)
                py = 4.0 + 25.0 * phase + 3.5 * math.sin(ang * 2.0)
                pz = GK_Z + 4.0 + 7.0 * math.sin(ang)
                vis = smooth(span(t, T_IGNITE, T_IGNITE + 0.22)) * (1.0 - 0.60 * smooth(span(t, T_ERUPT_END, T_END)))
                twinkle = 0.65 + 0.35 * abs(math.sin(t * 18.0 + i * 1.7))
                sz = lerp(3.8, 1.5, phase) * (1.3 if t < T_ERUPT_END else 0.85) * twinkle
                e.billboard(ef, [px, py, pz], eye, sz, 29 * vis * math.sin(phase * math.pi), t * 110 + i * 33)

        # 4) Cleat skid dust puffs kicking up from Endou's boots during his violent 9.5-unit backward catch resistance skid!
        if T_IMPACT <= t <= T_IMPACT + 0.95:
            for i, d in enumerate(dusts):
                start_d = T_IMPACT + i * 0.12
                if start_d <= t <= start_d + 0.65:
                    ud = span(t, start_d, start_d + 0.65)
                    side = 1.0 if i % 2 == 0 else -1.0
                    px = side * lerp(4.2, 11.5, ud)
                    py = lerp(1.5, 6.8 + i * 1.0, ease_out(ud, 1.6))
                    pz = GK_Z - lerp(2.0 + i * 2.5, 9.5 + i * 1.5, ud)
                    d.billboard(ef, [px, py, pz], eye, lerp(4.0, 11.0, ud), 26 * (1.0 - ud) ** 1.3, side * ud * 75 + i * 40)

        # 3) Heavy billowing charcoal-ash smoke bursts out RIGHT on the Cut 04->05 cut (T_ERUPT_END), keeping Endou's face 100% clear!
        smoke_start = T_ERUPT_END - 0.04
        if smoke_start <= t <= T_END:
            vis_s = smooth(span(t, smoke_start, smoke_start + 0.14))
            extinguish_boost = 1.0 + 0.35 * pulse(t, T_ERUPT_END + 0.10, 0.12, 0.42)
            bpos, _, _ = ball_world_at_frame(mf)
            keeper_z = GK_Z - 10.5
            for i, smk in enumerate(smokes):
                side = 1.0 if i % 2 == 0 else -1.0
                if i < 4:
                    # 4 ball-edge wisps curling strictly off the outer left/right sides of the ball (below chin level!)
                    age = ((t - smoke_start) * 0.78 + i * 0.25) % 1.0
                    px = bpos[0] + side * lerp(2.8, 7.6 + (i // 2) * 1.2, ease_out(age, 1.2)) + 0.6 * math.sin(age * 6.0 + i)
                    py = bpos[1] + lerp(-0.8, 2.2 + (i // 2) * 0.6, ease_out(age, 1.15))
                    pz = bpos[2] - 2.2
                    sz = lerp(4.0, 7.0, ease_out(age, 1.25)) * extinguish_boost
                    alpha = 26 * vis_s * smooth(span(age, 0.0, 0.14)) * (1.0 - smooth(span(age, 0.66, 1.0)))
                else:
                    # 8 thick rising anime smoke billows strictly BEHIND Endou (z <= -514.5) & fanning left/right!
                    j = i - 4
                    age = ((t - smoke_start) * (0.56 + 0.06 * (j % 3)) + j * 0.125) % 1.0
                    px = side * lerp(4.4, 14.0 + (j % 3) * 1.8, ease_out(age, 1.15)) + 1.2 * math.sin(age * 5.0 + j)
                    py = bpos[1] + lerp(-1.2, 12.2 + (j % 3) * 1.6, age)
                    pz = keeper_z - 4.5 - 1.8 * (j % 3)
                    sz = lerp(8.8, 17.2, ease_out(age, 1.2)) * extinguish_boost
                    alpha = 29 * vis_s * smooth(span(age, 0.0, 0.12)) * (1.0 - smooth(span(age, 0.68, 1.0)))
                smk.billboard(ef, [px, py, pz], eye, sz, alpha, side * age * 52.0 + i * 31.0)

    return [pray] + embers + smokes + dusts


def effect_files(code, parts):
    from effects import nsbma, nsbta
    from nitro import effectmodel

    name = f"eff{code:08d}"
    textures = art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(
        name,
        [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
          "alpha": 31, **p.material} for p in parts],
        textures,
    )
    joints = [{"t": [[0.0, 0.0, 0.0]] * EF_FRAMES, "r": [kit.IDENTITY] * EF_FRAMES}]
    joints += [{"t": p.t, "r": p.r, "s": p.s} for p in parts]
    motion = author.build_nsbca("eff", EF_FRAMES, joints)

    def const(value):
        return {"info": 0x2000 | EF_FRAMES, "const": value}

    materials = [
        {"name": p.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF),
         "specular": const(0), "emission": const(0),
         "alpha": {"info": EF_FRAMES, "data": list(p.alpha)}}
        for p in parts
    ]
    fades = nsbma.encode({"format": "nsbma", "version": 1,
                          "anims": [{"name": name, "frames": EF_FRAMES, "flag": 1, "materials": materials}]})
    ta_mats = []
    for p in parts:
        if p.scroll_u != 0.0 or p.scroll_v != 0.0:
            mat = {
                "name": p.name,
                "scaleS": {"last": EF_FRAMES, "flags": 48, "const": 4096},
                "scaleT": {"last": EF_FRAMES, "flags": 48, "const": 4096},
                "rotation": {"last": EF_FRAMES, "flags": 32, "const": 0x10000000},
            }
            if p.scroll_u != 0.0:
                mat["transS"] = {"last": EF_FRAMES, "flags": 0,
                                 "data": [round((p.scroll_u * (ef / EF_KF)) * 4096) for ef in range(EF_FRAMES)]}
            else:
                mat["transS"] = {"last": EF_FRAMES, "flags": 48, "const": 0}
            if p.scroll_v != 0.0:
                mat["transT"] = {"last": EF_FRAMES, "flags": 0,
                                 "data": [round((p.scroll_v * (ef / EF_KF)) * 4096) for ef in range(EF_FRAMES)]}
            else:
                mat["transT"] = {"last": EF_FRAMES, "flags": 48, "const": 0}
            ta_mats.append(mat)
    uv_anim = (nsbta.encode({"format": "nsbta", "version": 1,
                             "anims": [{"name": name, "frames": EF_FRAMES, "flag": 1, "mode": 3, "materials": ta_mats}]})
               if ta_mats else b"")
    return model, motion, fades, uv_anim


def _clip_name(nn, suffix):
    if nn.endswith("_1"):
        base = nn[:-2]
        return f"{base}_{suffix}_1"
    return f"{nn}_{suffix}"


def clips(suffix, camera=False, effect=False):
    if effect:
        return kit.clip_table([(_clip_name(nn, suffix), start, end) for nn, start, end in EF_ALL_CUTS], EF_SPEED)
    if not camera:
        return kit.clip_table([(_clip_name(nn, suffix), start, end) for nn, start, end in ALL_CUTS], SPEED)
    ranges, at = [], 0
    for nn, start, end in ALL_CUTS:
        ranges.append((_clip_name(nn, suffix), at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, SPEED)


def build_effect_pacs():
    eyes = [camera_at_frame(f)[0] for f in range(FRAMES)]
    builders = {
        SEEDS_EFF: lambda: seeds_effect(eyes),
        FIRE_EFF: lambda: fire_eruption_effect(eyes),
        SMOKE_EFF: lambda: smoke_and_embers_effect(eyes),
    }
    efct = (DATA / "effect3d" / "eff" / "eff10345001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        model, motion, fades, uv_anim = effect_files(code, builder())
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", clips("ef", effect=True)),
                            ("03.nsbca", motion), ("04.nsbma", fades), slot5, ("06.bin", b"")])
        entries.append({"code": code, "file": pac.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


def build_motion_pacs():
    global PALM_CENTERS
    # Build M-body keeper joints first so exact palm centers lock the ball squarely between the keeper's gloved hands!
    m_nodes = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    m_joints = build_keeper_joints(m_nodes)
    PALM_CENTERS = compute_palm_centers(m_joints)

    # Sanity print of palm separation & grounded IK reach across every grounded frame!
    chain_l = ("arm3L", "arm2L", "arm1L", "chest", "waist", "root")
    chain_r = ("arm3R", "arm2R", "arm1R", "chest", "waist", "root")
    for lbl, fcheck in (("pray", k(2.0)), ("catch", k(T_SPLIT + 0.5)), ("hold", k(T_ERUPT_END + 0.8))):
        pl = kit.world_point(m_joints, chain_l, fcheck, (1.1, 0.0, 0.0))
        pr = kit.world_point(m_joints, chain_r, fcheck, (-1.1, 0.0, 0.0))
        gap = math.sqrt(kit.dot(sub3(pl, pr), sub3(pl, pr)))
        print(f"  [{lbl:5s}] palmL={[round(x,1) for x in pl]} palmR={[round(x,1) for x in pr]} gap={gap:.2f} mid={[round(x,1) for x in PALM_CENTERS[fcheck]]}")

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
        kit.write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", clips("df_s0")),
                                ("02.nsbca", author.build_nsbca("pcm", FRAMES, [joints[n["name"]] for n in nodes])),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)

    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    cmr_data = kit.camera_nsbca(rig_nodes, ALL_CUTS, camera_at_frame, camera_roll_at_frame)
    kit.write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()), ("01.nsbca", cmr_data), ("02.ctb", clips("cm", camera=True))])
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


# ---------------------------------------------------------------- composite keeper & fire sound bank

SOUND_BANK = "3D_9950"
SAMPLE_SPECS = [
    ("seed_chime",    "3D_034",  338),  # Meteor Attack: crisp resonant chime (pitched across 7 rising notes!)
    ("prayer_whoosh", "3D_3450",   3),  # Burn Out: solemn mystic energy gather
    ("ignite_burst",  "3D_3450",   5),  # Burn Out: sharp fire ignition flare when arms open wide
    ("converge_rush", "3D_3450",   6),  # Burn Out: rushing suction swoosh as 7 seeds converge
    ("fire_eruption", "3D_3450",   7),  # Burn Out: massive roaring inferno eruption!
    ("catch_impact",  "3D_4270",   9),  # Grand Fire: heavy thunderous impact blast
    ("catch_settle",  "3D_3520",  14),  # Tamashii the Hand: catch success smoking finish!
    ("fail_break",    "3D_3520",  11),  # Classic IE3 keeper breakthrough / FAIL sound
    ("fail_knock",    "3D_3450",   9),  # Burn Out: breakthrough knockback burst!
]

SEQ_SPECS = [
    ("chime0",        "seed_chime",    -3, 114, 0.00),
    ("chime1",        "seed_chime",    -1, 116, 0.00),
    ("chime2",        "seed_chime",     1, 118, 0.00),
    ("chime3",        "seed_chime",     4, 122, 0.00),
    ("chime4",        "seed_chime",     6, 122, 0.00),
    ("chime5",        "seed_chime",     8, 124, 0.00),
    ("chime6",        "seed_chime",    11, 127, 0.00),
    ("prayer_whoosh", "prayer_whoosh",  0, 120, 0.10),
    ("ignite_burst",  "ignite_burst",   0, 127, 0.14),
    ("converge_rush", "converge_rush",  0, 124, 0.12),
    ("fire_eruption", "fire_eruption",  0, 127, 0.22),
    ("catch_impact",  "catch_impact",   0, 126, 0.18),
    ("catch_settle",  "catch_settle",   0, 122, 0.00),
    ("fail_break",    "fail_break",     0, 127, 0.00),
    ("fail_knock",    "fail_knock",     0, 126, 0.00),
]
SEQ_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SEQ_SPECS)}

MAIN_CUES = [
    ("00", T_PRAY_START + 0.06, "prayer_whoosh"),
    ("01", SEED_SPAWN_T[0],     "chime0"),
    ("01", SEED_SPAWN_T[1],     "chime1"),
    ("01", SEED_SPAWN_T[2],     "chime2"),
    ("01", SEED_SPAWN_T[3],     "chime3"),
    ("01", SEED_SPAWN_T[4],     "chime4"),
    ("01", SEED_SPAWN_T[5],     "chime5"),
    ("01", SEED_SPAWN_T[6],     "chime6"),
    ("02", T_IGNITE - 0.02,     "ignite_burst"),
    ("03", T_CONV_START + 0.02, "converge_rush"),
    ("03", T_IMPACT - 0.02,     "catch_impact"),
    ("04", T_SPLIT + 0.02,      "fire_eruption"),
    ("04", T_IMPACT + 0.96,     "catch_impact"),
    ("05", T_ERUPT_END + 0.08,  "catch_settle"),
]
FAIL_CUES = [
    (0.02,                 "fire_eruption"),
    (FAIL_BREAK_DT - 0.02, "fail_break"),
    (FAIL_BREAK_DT + 0.02, "fail_knock"),
]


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
    splits = [bytearray(pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48])
              for si in range(nspl)
              if pbody[p0 + 0x30 + si * 48 + 4] > 0
              and struct.unpack_from("<H", pbody, p0 + 0x30 + si * 48 + 18)[0] == sample_id]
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
        next_key = 80
        for idx, (sname, src_bank, smpl_id) in enumerate(SAMPLE_SPECS):
            wentry, pcm, splits = _extract_sample(archive, entries, src_bank, smpl_id)
            if sname == "seed_chime":
                sr = struct.unpack_from("<I", wentry, 0x20)[0]
                pcm = kit.dse_extend_chime_tail(pcm, sr, target_sec=0.88)
                struct.pack_into("<II", wentry, 0x28, 1, len(pcm) // 4 - 1)
            sample_dur_sec[sname] = kit.dse_sample_dur(wentry, len(pcm))
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
            if sname == "seed_chime":
                lo, hi, root_k = 48, 76, 60
            else:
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
                s[26] = 0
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
        kgrp_chunk = kit.dse_raise_kgrp_polyphony(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)], 16)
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
            payload = kit.dse_cue_payload(prefix, note, velocity, dur_s, fade_s)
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


# ---------------------------------------------------------------- keeper act script (success + fail branches)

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


def act_script():
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)

    def shared_cuts_blocks():
        out = []
        for nn, start, _ in MAIN_CUTS[:4]:
            extra = ""
            if nn == "00":
                extra = "            at_frame 22 {\n                move_sprite 0, 128, 162, 20\n            }\n"
            elif nn == "01":
                # Drain TP gauge right as the first obsidian seed appears!
                tick_tp = max(0, round((SEED_SPAWN_T[0] * KF - start) / SPEED))
                extra = f"            at_frame {tick_tp} {{\n                op_3077 2 &\n            }}\n"
            elif nn == "03":
                # Snap fullscreen speed lines ON right as the rocket ball screams across 225 units toward Endou!
                tick_spd = max(0, round((5.52 * KF - start) / SPEED))
                extra = (
                    f"            at_frame {tick_spd} {{\n"
                    "                set_effect_mode 0, 4 &\n"
                    '                play_effect_clip 0, "00", 1 &\n'
                    "            }\n"
                )
            out.append(_timeline_block(nn, start, extra, _sound_lines_main(nn, start)))
        return "\n".join(out)

    c4_nn, c4_s, _ = MAIN_CUTS[4]
    c5_nn, c5_s, _ = MAIN_CUTS[5]
    succ_04_extra = (
        "            at_frame 0 {\n"
        "                set_effect_mode 0, 4 &\n"
        '                play_effect_clip 0, "00", 1 &\n'
        "            }\n"
    )
    succ_05_extra = (
        "            at_frame 0 {\n"
        "                set_effect_mode 0, 0 &\n"
        "            }\n"
        "            at_frame 24 {\n"
        "                move_sprite 0, -104, 162, 20\n"
        "            }\n"
        "            at_frame L3 {\n"
        "                fade_out 1\n"
        "            }\n"
    )
    succ_tail = (
        _timeline_block(c4_nn, c4_s, succ_04_extra, _sound_lines_main(c4_nn, c4_s))
        + "\n"
        + _timeline_block(c5_nn, c5_s, succ_05_extra, _sound_lines_main(c5_nn, c5_s))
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
        "            at_frame 22 {\n"
        "                move_sprite 0, -104, 162, 20\n"
        "            }\n"
        "            at_frame L3 {\n"
        "                fade_out 1\n"
        "            }\n"
    )
    fail_tail = _timeline_block("04_1", F_FAIL_0, fail_extra, fail_sounds)

    return f"""function 1, 4097 {{
    set &L1, op_401b()
    set &L4, op_400c()
    if ne(op_400d(), 0) {{
        set &L2, 0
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
        set &L3, sub(op_4005("05_cm"), 10)
        fade_in 1 &
{shared_cuts_blocks()}
{succ_tail}
        break 2
        case 2, 1
        set &L3, sub(op_4005("04_cm_1"), 10)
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


def save_scripts():
    store = Store()
    text = act_script()
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)


# ---------------------------------------------------------------- name banner & list plate (セブンシードバーン)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
BANNER_LETTERS = [
    ("セ", 105, (120, 138)),  # ダッシュアクセル
    ("ブ", 115, (3, 22)),     # ブーストグライダー
    ("ン", 423, (53, 72)),    # バーンアウト
    ("シ", 105, (42, 61)),    # ダッシュアクセル
    ("ー", 423, (33, 50)),    # バーンアウト
    ("ド", 161, (72, 88)),    # トルネードキャッチ
    ("バ", 423, (9, 32)),     # バーンアウト
    ("ー", 423, (33, 50)),    # バーンアウト
    ("ン", 423, (53, 72)),    # バーンアウト
]
# Condensed narrow glyphs from 9-10 char vanilla menu plates so the tag matches vanilla width (~65 px) & leaves room for grade!
PLATE_LETTERS = [
    ("セ", 293, (9, 16)),     # セキュリティショット (7 px)
    ("ブ", 288, (48, 56)),    # ユニバースブラスト   (8 px)
    ("ン", 426, (64, 69)),    # タマシイ・ザ・ハンド (5 px)
    ("シ", 293, (52, 59)),    # セキュリティショット (7 px)
    ("ー", 389, (24, 29)),    # フローズンスティール (5 px)
    ("ド", 297, (71, 77)),    # ワイバーンブリザード (6 px)
    ("バ", 287, (9, 18)),     # バタフライドリーム   (9 px)
    ("ー", 389, (24, 29)),    # フローズンスティール (5 px)
    ("ン", 426, (64, 69)),    # タマシイ・ザ・ハンド (5 px)
]
BANNER_GAPS = [2, 2, 2, 2, 2, 2, 2, 2]
PLATE_GAPS = [1, 1, 1, 1, 1, 1, 1, 1]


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
        text = text.replace(previous, previous + entry) if previous in text else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry)
        meson.write_text(text)


# ---------------------------------------------------------------- hissatsu logic table & Endou assignment

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[423]  # バーンアウト (1-player Fire catch)
    entry = dict(template)
    entry.update({
        "id": SLOT, "name": NAME, "description": DESCRIPTION, "category": 8, "element": 3, "tpCost": 30,
        "power": 30, "conditionIdx": 0, "partnerCount": 0, "partner1Param": 0, "partner1Value": 0,
        "partner2Param": 0, "partner2Value": 0, "catchType": 0, "flags": 0, "growthType": 201,
        "actCode": ACT, "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    endou = next(p for p in doc["players"] if p.get("unitNo") == ENDOU)
    index = next((i for i in range(4) if endou[f"learn{i}Command"] in (REPLACED, SLOT)), None)
    if index is None:
        raise ValueError("Endou no longer has slot for セブンシードバーン")
    endou[f"learn{index}Command"] = SLOT
    endou[f"learn{index}Level"] = 1
    endou[f"learn{index}Grade"] = 0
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
    install_composite_cue_bank(SOUND_BANK)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
