#!/usr/bin/env python3
"""Mod recipe for ファイアピラー (Fire Pillar): Fire (火) TP 29 Power 30 solo Block + Shoot Block.

Signature visual motif: "Sumi-e / Calligraphic Ink-Brush Fire" (orange core + outer scarlet edges,
bold sweeping brush-stroke flames, enso rings, dry-brush kasure bristles, and flying splatter embers).

Built to authentic Inazuma Eleven 3 sakuga standards:
  - 100% REAL Level-5 IE3 studio audio (raw unmodified IMA-ADPCM waves from 3D_2330 Volcano Cut,
    3D_2350 Super Shikofumi, 3D_2600 Jibashiri Kaen, and 3D_4270 Grand Fire — ZERO synth/AI audio).
  - 100% REAL Level-5 hand-animated 22-joint opponent knockback & turf-crash retargeted from
    pcm102330 (Volcano Cut) and authentic dribble-sprint forward retargeted from pcm102450
    (Road Roller Tackle) + bal10245000 across all 3 body types (M/L/S).
  - Biomechanically grounded martial-arts crane leg-lift & vertical bent-knee power stomp with
    real center-of-mass weight transfer, natural vanilla IE3 pacing, and authentic camera framing.

Usage: .venv/bin/python tools/mods/fire_hashira.py [--dry-run] [--player UNIT_OR_NAME]; then build ROM.
"""

import argparse
import math

import fire_hashira_art as art
import hissatsu_kit as kit
import stroke_head
import teach_move as teach
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    blend_rotation,
    clamp01,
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
from effects import nsbma, nsbta  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import api, author, model  # noqa: E402

SLOT = 480
ACT = 109860
BLOCK_ACT = ACT + 9
NAME = "ファイアピラー"
DESCRIPTION = "[火/ひ]\u3000ＴＰ２９\u3000[１人/ひとり]\u3000ＳＢ\nディフェンス[技/わざ]"
DEFAULT_PLAYER = 3      # かべやま (Raimon / Inazuma Japan DF)
DEFAULT_SLOT = 2
SOUND_BANK = "3D_9860"

KF = 30
SPEED = 0.5
EFCT_HEADER = b"EFCT_20070702" + bytes(19)


def k(seconds):
    return round(seconds * KF)


# ---------------------------------------------------------------- Authentic Vanilla IE3 Timeline (seconds, exact KF multiples)

# Shared Cut 00: Grounded shift -> weighted inside-leg crane lift + sole ignition -> tight anticipation coil
T_SHIFT_END = 3 / KF    # 0.10s: smooth weight transfer onto planted left leg
T_IGNITE = 9 / KF       # 0.30s: blazing calligraphic sole flames ignite under raised boot
T_LIFT_PEAK = 11 / KF   # 0.37s: weighted martial knee-raise & bent-elbow chin guard reach apex
T_LIFT_LOCK = 14 / KF   # 0.47s: natural follow-through settle into balanced stance
T_COIL = 19 / KF        # 0.63s: grounded anticipation coil loading downward stomp power
T_CUT1 = 27 / KF        # 0.90s: crisp Cut 00 -> Cut 01 boundary

# Cut 01 / 01_1: Explosive vertical bent-knee stomp slam -> blistering turf fire whip -> ground enso ignition
T_STOMP = 32 / KF       # 1.07s: explosive weighty downward slam straight beneath knee
T_STOMP_FREEZE = 35 / KF  # 1.17s: punchy 3-frame impact squash & hit-stop compression
T_SURGE_END = 45 / KF   # 1.50s: blistering turf fire slash rips to eruption zone & ignites swirling ground enso
T_CUT2 = 48 / KF        # 1.60s: Cut 01 -> Cut 02 boundary (0.70s cut)

# Cut 02 (Normal Block): Ground enso blazes -> Flame Pillar rockets skyward -> launches opponent aside
T_ERUPT = 50 / KF       # 1.67s: immediate explosive eruption straight out of the whip-pan
T_OPP_LAUNCH = 57 / KF  # 1.90s: opponent blasts skyward right as surging flame column slams past
T_PILLAR_FULL = 63 / KF # 2.10s: accelerating eruption reaches roaring calligraphic column
T_CUT3 = 91 / KF        # 3.03s: Cut 02 -> Cut 03 boundary (1.43s cut)

# Cut 03 (Normal Block): Opponent crashes flat on turf, smoke curls up, defender sprints forward with ball
T_BALL_TAKE = 105 / KF  # 3.50s: runner's stride taps & dribbles ball cleanly forward (synced to RoadRoller 04_df_s0)
T_BLOCK_END = 136 / KF  # 4.53s: crisp vanilla-paced finish (1.50s cut)

# Cut 02_1 (Shoot Block): Ground enso -> pillar rockets up -> enemy shot slams into pillar -> braced clash
T_SB_HIT = 72 / KF      # 2.40s
T_SB_END = 114 / KF     # 3.80s

CUT3_Z_SHIFT = -141.5   # Aligns RoadRoller 04_df_s0 start (142.0) directly to defender's Cut 02 z (~0.5) — zero teleport!

SHARED_CUTS = [
    ("00", 0, k(T_CUT1)),
]
BLOCK_CUTS = [
    ("01", k(T_CUT1), k(T_CUT2)),
    ("02", k(T_CUT2), k(T_CUT3)),
    ("03", k(T_CUT3), k(T_BLOCK_END)),
]
BLOCK_FRAMES = BLOCK_CUTS[-1][2] + 1

SB_BASE = BLOCK_FRAMES
SB_BRANCH_START = k(T_CUT1)
SB_CUTS = [
    ("01_1", SB_BASE, SB_BASE + (k(T_CUT2) - SB_BRANCH_START)),
    ("02_1", SB_BASE + (k(T_CUT2) - SB_BRANCH_START), SB_BASE + (k(T_SB_END) - SB_BRANCH_START)),
]
ALL_CUTS = SHARED_CUTS + BLOCK_CUTS + SB_CUTS
TOTAL_FRAMES = SB_CUTS[-1][2] + 1

BALL_RADIUS = 2.0
PILLAR_Z_NORMAL = 38.0
PILLAR_Z_SB = 34.0
SB_IMPACT_Y = 18.0
SB_IMPACT_Z = PILLAR_Z_SB + 5.2


def frame_info(f):
    if f < SB_BASE:
        return False, f / KF
    return True, T_CUT1 + (f - SB_BASE) / KF


def beat_frame(sec, is_sb):
    if (not is_sb) or sec < T_CUT1:
        return k(sec)
    return SB_BASE + (k(sec) - SB_BRANCH_START)


# ---------------------------------------------------------------- Level-5 Authentic Motion Sampler

_PCM_CACHE = {}
_BAL_CACHE = {}


def _load_pcm(act_code, body_type):
    key = (act_code, body_type)
    if key not in _PCM_CACHE:
        _PCM_CACHE[key] = api.motion_json(f"model/char/pcm/pcm{act_code}{body_type:02d}.pac/02.nsbca")["anims"][0]
    return _PCM_CACHE[key]


def _load_bal(act_code):
    if act_code not in _BAL_CACHE:
        _BAL_CACHE[act_code] = api.motion_json(f"model/pac/bal_pac/bal{act_code}00.pac/02.nsbca")["anims"][0]
    return _BAL_CACHE[act_code]


def _sample_channel(arr, f_float, default, is_rot=False):
    if not arr:
        return list(default)
    if isinstance(arr[0], (int, float)):
        return list(arr)
    n = len(arr)
    f0 = max(0, min(n - 1, int(math.floor(f_float))))
    f1 = min(n - 1, f0 + 1)
    u = clamp01(f_float - f0)
    if u < 1e-4 or f0 == f1:
        return list(arr[f0])
    if is_rot:
        return blend_rotation(arr[f0], arr[f1], u)
    return lerp3(arr[f0], arr[f1], u)


# ---------------------------------------------------------------- Player Skeleton & Grounded Martial Poses

def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    upper = -t["leg2L"][1]
    lower = -t["leg3L"][1]
    leg = upper + lower
    wy = t["waist"][1]
    ankle_y = wy + t["leg1L"][1] + t["leg2L"][1] + t["leg3L"][1]
    return {
        "upper": upper,
        "lower": lower,
        "leg": leg,
        "waist_y": wy,
        "ankle_y": ankle_y,
        "scale": leg / 8.82,
        "hip_x": abs(t["leg1L"][0]),
    }


def _interp_pose(p0, p1, u):
    keys = set(p0.keys()) | set(p1.keys())
    return {nm: lerp3(p0.get(nm, [0.0, 0.0, 0.0]), p1.get(nm, [0.0, 0.0, 0.0]), u) for nm in keys}


# Frame 0 athletic ready stance (both feet planted via IK, knees softly flexed)
POSE_READY = {
    "waist": [10.0, 8.0, 0.0],
    "chest": [6.0, -6.0, 0.0],
    "head":  [-10.0, -2.0, 0.0],
    "arm1L": [-12.0, 14.0, -64.0],
    "arm2L": [0.0, -54.0, 0.0],
    "arm1R": [-12.0, -14.0,  64.0],
    "arm2R": [0.0,  54.0, 0.0],
}

# Weight-shift beat onto left leg just as right knee begins driving up
POSE_SHIFT = {
    "waist": [8.0, 10.0, 4.0],
    "chest": [6.0, -8.0, -2.0],
    "head":  [-8.0, -2.0, -2.0],
    "arm1L": [-18.0, -16.0, -62.0],
    "arm2L": [0.0, -78.0, 0.0],
    "arm1R": [-18.0,  16.0,  62.0],
    "arm2R": [0.0,  78.0, 0.0],
}

# Subtle natural apex overshoot on the martial knee-raise
POSE_LIFT_OVERSHOOT = {
    "waist": [2.0, 12.0, 8.0],
    "chest": [2.0, -10.0, -5.0],
    "head":  [-4.0, -2.0, -3.0],
    "leg1R": [-128.0, -28.0, -22.0],
    "leg2R": [122.0, 0.0, 0.0],
    "leg3R": [-8.0, 0.0, 0.0],
    "arm1L": [-28.0, -44.0, -48.0],
    "arm2L": [0.0, -122.0, 0.0],
    "arm1R": [-28.0,  44.0,  48.0],
    "arm2R": [0.0,  122.0, 0.0],
}

# Panel 1 Locked Stance: Right inside leg lifted high & tucked cleanly under crotch (sole facing down
# for visible fire ignition), elbows bent with fists held naturally just under & flanking the chin.
POSE_HASHIRA_LIFT = {
    "waist": [5.0, 10.0, 7.0],
    "chest": [4.0, -8.0, -4.0],
    "head":  [-6.0, -2.0, -3.0],
    "leg1R": [-122.0, -26.0, -20.0],
    "leg2R": [116.0, 0.0, 0.0],
    "leg3R": [-6.0, 0.0, 0.0],
    "arm1L": [-24.0, -42.0, -50.0],
    "arm2L": [0.0, -118.0, 0.0],
    "arm1R": [-24.0,  42.0,  50.0],
    "arm2R": [0.0,  118.0, 0.0],
}

# Exaggerated high anticipation coil right before the explosive downward stomp
POSE_COIL = {
    "waist": [-8.0, 20.0, 10.0],
    "chest": [-8.0, -14.0, -7.0],
    "head":  [10.0, -6.0, -3.0],
    "leg1R": [-140.0, -32.0, -24.0],
    "leg2R": [128.0, 0.0, 0.0],
    "leg3R": [-12.0, 0.0, 0.0],
    "arm1L": [-40.0, -52.0, -40.0],
    "arm2L": [0.0, -134.0, 0.0],
    "arm1R": [-40.0,  52.0,  40.0],
    "arm2R": [0.0,  134.0, 0.0],
}

# Panel 2 Explosive Grounded Vertical Stomp Impact (deep bent knees ~78 deg, fierce torso slam & arms driving down!)
POSE_STOMP_IMPACT = {
    "waist": [22.0, -14.0, -3.0],
    "chest": [14.0, 14.0, 3.0],
    "head":  [-24.0, 0.0, 0.0],
    "arm1L": [-12.0, 36.0, -36.0],
    "arm2L": [0.0, -38.0, 0.0],
    "arm1R": [-14.0, -40.0,  34.0],
    "arm2R": [0.0,  42.0, 0.0],
}

# Grounded stomp follow-through watching the fire surge ignite the ground enso (seamless into Cut 02!)
POSE_STOMP_FOLLOW = {
    "waist": [14.0, -14.0, 0.0],
    "chest": [8.0, 14.0, 0.0],
    "head":  [-16.0, 2.0, 0.0],
    "arm1L": [-20.0, -24.0, -46.0],
    "arm2L": [0.0, -68.0, 0.0],
    "arm1R": [-12.0, -28.0,  50.0],
    "arm2R": [0.0,  86.0, 0.0],
}

# Normal Block Cut 02: Grounded martial command raise channeling the erupting Fire Pillar skyward
POSE_ERUPT_COMMAND = {
    "waist": [8.0, -16.0, 0.0],
    "chest": [-4.0, 16.0, 0.0],
    "head":  [-8.0, 2.0, 0.0],
    "arm1L": [-24.0, -44.0, -46.0],
    "arm2L": [0.0, -78.0, 0.0],
    "arm1R": [-106.0, -34.0,  30.0],
    "arm2R": [0.0,  42.0, 0.0],
}

# Panel 4 (Shoot Block): Low grounded bent-knee braced guard stance
POSE_SB_GUARD = {
    "waist": [14.0, -18.0, 0.0],
    "chest": [6.0, 18.0, 0.0],
    "head":  [-14.0, 4.0, 0.0],
    "arm1L": [-44.0, -68.0, -28.0],
    "arm2L": [0.0, -84.0, 0.0],
    "arm1R": [-56.0, -48.0,  44.0],
    "arm2R": [0.0,  94.0, 0.0],
}

# Heavy shockwave brace on Shoot-Block impact
POSE_SB_IMPACT_BRACE = {
    "waist": [22.0, -24.0, 0.0],
    "chest": [12.0, 22.0, 0.0],
    "head":  [-20.0, 6.0, 0.0],
    "arm1L": [-58.0, -84.0, -20.0],
    "arm2L": [0.0, -100.0, 0.0],
    "arm1R": [-70.0, -62.0,  36.0],
    "arm2R": [0.0,  112.0, 0.0],
}


def defender_world_z(t, is_sb):
    if is_sb:
        if t < T_SB_HIT:
            return 0.0
        # Genuine heavy shockwave skid-back only when the enemy shot slams into the pillar
        rec = ease_out(span(t, T_SB_HIT, T_SB_HIT + 0.16), 2.2)
        return -2.4 * rec + 0.22 * math.sin((t - T_SB_HIT) * 32.0)
    return 0.0


def build_defender_joints(body_nodes, body_type=0):
    """Build all 22 animated joints for Defender:
    - Cuts 00, 01, 02 & Shoot Block: Biomechanically grounded martial crane-lift & vertical bent-knee
      power stomp using real ankle_y (~1.77) and leg-scaled waist drop across all 3 body types (M/L/S).
    - Cut 03 (Normal Block): 100% REAL Level-5 hand-animated dribble-sprint retargeted from
      pcm102450 (Road Roller Tackle 04_df_s0 [80..102]) across all 3 body types (M/L/S)!
    """
    rig = body_rig(body_nodes)
    leg = rig["leg"]
    base_wy = rig["waist_y"]
    ankle_y = rig["ankle_y"]
    hip_x = rig["hip_x"]
    rr_joints = _load_pcm(102450, body_type)["joints"]

    def wy_drop(drop_frac):
        return base_wy - drop_frac * leg

    # Anchored turf foot targets (scaled cleanly to each body type's real hip width & leg length)
    fl_ready = [ hip_x * 1.15, ankle_y, -0.06 * leg]
    fr_ready = [-hip_x * 1.15, ankle_y,  0.04 * leg]
    fl_plant = [ hip_x * 1.18, ankle_y, -0.10 * leg]
    # Vertical stomp landing spot: wide & squarely underneath the bent right knee (NEVER outstretched!)
    fr_stomp = [-hip_x * 1.52, ankle_y,  0.18 * leg]

    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(TOTAL_FRAMES)],
                          "r": [n["r"]] * TOTAL_FRAMES}
              for n in body_nodes}

    # Precompute exact right-leg joint rotations at:
    #   (1) T_SHIFT_END (for seamless FK lift start off the turf), and
    #   (2) T_STOMP impact (for seamless FK downward stomp straight into planted IK — zero knee snap!).
    tmp = {n["name"]: {"t": [list(n["t"])], "r": [n["r"]]} for n in body_nodes}
    tmp["waist"]["t"][0] = [0.65 * hip_x, wy_drop(0.14), 0.0]
    for nm, ang in POSE_SHIFT.items():
        if nm in tmp:
            tmp[nm]["r"][0] = author.euler(ang)
    fr_shift = [fr_ready[0], ankle_y + 0.08 * leg, fr_ready[2] + 0.04 * leg]
    kit.place_foot(tmp, "R", 0, fr_shift, 1.0, kit.yaw(-8.0))
    shift_r_rots = {nm: tmp[nm]["r"][0] for nm in ("leg1R", "leg2R", "leg3R")}

    tmp["waist"]["t"][0] = [-0.15 * hip_x, wy_drop(0.38), 0.06 * leg]
    for nm, ang in POSE_STOMP_IMPACT.items():
        if nm in tmp:
            tmp[nm]["r"][0] = author.euler(ang)
    kit.place_foot(tmp, "R", 0, fr_stomp, 1.0, kit.yaw(-14.0))
    stomp_r_rots = {nm: tmp[nm]["r"][0] for nm in ("leg1R", "leg2R", "leg3R")}

    # Per-body-type z-shift so RoadRoller 04_df_s0 starts at the EXACT Cut 02 waist z (0.06 * leg) with zero teleport!
    rr_start_z = rr_joints[2]["t"][80][2]
    df_cut3_z_shift = (0.06 * leg) - rr_start_z
    cut2_end_snap = None

    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)

        # ---- Normal Block Cut 03: Seamless Push-Off -> 100% REAL Level-5 RoadRoller 04_df_s0 Dribble-Sprint! ----
        if (not is_sb) and t >= T_CUT3:
            if cut2_end_snap is None:
                prev_f = max(0, f - 1)
                cut2_end_snap = {
                    "waist_t": list(joints["waist"]["t"][prev_f]),
                    "rots": {n["name"]: joints[n["name"]]["r"][prev_f] for n in body_nodes},
                }
            u_raw = span(t, T_CUT3, T_BLOCK_END)
            # Smooth acceleration out of grounded stance (zero instantaneous velocity jump!)
            u_prog = u_raw * (0.45 + 0.55 * ease_out(span(u_raw, 0.0, 0.22), 1.6))
            rf = lerp(80.0, 102.0, clamp01(u_prog))
            u_blend = smooth(span(t, T_CUT3, T_CUT3 + 0.26))
            joints["root"]["t"][f] = [0.0, 0.0, 0.0]
            joints["root"]["r"][f] = IDENTITY
            for j_idx, node in enumerate(body_nodes):
                nm = node["name"]
                if nm == "root":
                    continue
                if j_idx == 2:
                    wt = _sample_channel(rr_joints[2].get("t"), rf, node["t"], is_rot=False)
                    rr_wt = [wt[0], wt[1], wt[2] + df_cut3_z_shift]
                    joints["waist"]["t"][f] = lerp3(cut2_end_snap["waist_t"], rr_wt, u_blend)
                vr = _sample_channel(rr_joints[j_idx].get("r"), rf, node["r"], is_rot=True)
                joints[nm]["r"][f] = blend_rotation(cut2_end_snap["rots"][nm], vr, u_blend) if u_blend < 1.0 else vr
            continue

        # ---- Cuts 00, 01, 02 & Shoot Block: Grounded Martial Lift + Vertical Bent-Knee Stomp ----
        rz = defender_world_z(t, is_sb)
        wx = 0.0
        wz = 0.0
        drop = 0.08
        ik_l = fl_plant
        ik_r = None
        yaw_l = 8.0
        yaw_r = -14.0

        lift_r_blend = None
        stomp_r_blend = None
        if t < T_SHIFT_END:
            u = smooth(span(t, 0.0, T_SHIFT_END))
            pose = _interp_pose(POSE_READY, POSE_SHIFT, u)
            wx = lerp(0.0, 0.65 * hip_x, u)
            drop = lerp(0.10, 0.14, u)
            ik_l = lerp3(fl_ready, fl_plant, u)
            # Right foot gently begins unloading & peeling up off the turf
            ik_r = [fr_ready[0], ankle_y + 0.08 * leg * ease_in(u, 2.0), fr_ready[2] + 0.04 * leg * u]
            yaw_r = -8.0
        elif t < T_LIFT_PEAK:
            u = ease_out(span(t, T_SHIFT_END, T_LIFT_PEAK), 2.1)
            pose = _interp_pose(POSE_SHIFT, POSE_LIFT_OVERSHOOT, u)
            wx = lerp(0.65 * hip_x, 0.72 * hip_x, u)
            drop = lerp(0.14, 0.07, u)
            lift_r_blend = u
        elif t < T_LIFT_LOCK:
            u = ease_out(span(t, T_LIFT_PEAK, T_LIFT_LOCK), 2.0)
            pose = _interp_pose(POSE_LIFT_OVERSHOOT, POSE_HASHIRA_LIFT, u)
            wx = 0.72 * hip_x
            drop = lerp(0.07, 0.09, u)
        elif t < T_COIL:
            age = t - T_LIFT_LOCK
            u_c = smooth(span(t, T_LIFT_LOCK, T_COIL))
            br = math.sin(age * 10.0)
            pose = _interp_pose(POSE_HASHIRA_LIFT, POSE_COIL, 0.30 * u_c)
            pose["chest"][0] += 3.2 * br
            pose["leg1R"][0] -= 4.0 * br
            pose["arm1L"][2] += 3.5 * br
            pose["arm1R"][2] -= 3.5 * br
            wx = 0.72 * hip_x + 0.06 * hip_x * math.sin(age * 7.5)
            drop = lerp(0.09, 0.12, u_c) + 0.018 * br
        elif t < T_CUT1:
            u = ease_in(span(t, T_COIL, T_CUT1), 1.7)
            pose = _interp_pose(POSE_HASHIRA_LIFT, POSE_COIL, u)
            wx = 0.72 * hip_x
            drop = lerp(0.09, 0.18, u)
        elif t < T_STOMP:
            # EXPLOSIVE VERTICAL BENT-KNEE POWER STOMP (smooth FK joint blend -> exact planted IK, ZERO knee snap!)
            u = span(t, T_CUT1, T_STOMP)
            u_down = ease_in(u, 2.5)
            u_body = ease_in(u, 2.0)
            pose = _interp_pose(POSE_COIL, POSE_STOMP_IMPACT, u_body)
            wx = lerp(0.72 * hip_x, -0.15 * hip_x, u_body)
            wz = lerp(0.0, 0.06 * leg, u_body)
            drop = lerp(0.18, 0.38, u_down)
            stomp_r_blend = u_down
        elif t < T_STOMP_FREEZE:
            # Heavy anime impact compression squash & shockwave hit-stop (feet 100% locked on grass!)
            u = span(t, T_STOMP, T_STOMP_FREEZE)
            squash = math.sin(math.pi * u)
            sh = 2.4 * math.sin((t - T_STOMP) * 105.0) * (1.0 - 0.5 * u)
            pose = {nm: list(v) for nm, v in POSE_STOMP_IMPACT.items()}
            pose["chest"][0] += sh + 5.0 * squash
            pose["arm1L"][1] += sh
            pose["arm1R"][1] -= sh
            wx = -0.15 * hip_x
            wz = 0.06 * leg
            drop = 0.38 + 0.05 * squash - 0.07 * u
            ik_r = fr_stomp
        elif t < T_CUT2:
            # Smooth grounded follow-through into Cut 02 (identical ending pose -> Cut 02 starts seamlessly!)
            u = ease_out(span(t, T_STOMP_FREEZE, T_CUT2), 1.8)
            pose = _interp_pose(POSE_STOMP_IMPACT, POSE_STOMP_FOLLOW, u)
            wx = lerp(-0.15 * hip_x, -0.05 * hip_x, u)
            wz = 0.06 * leg
            drop = lerp(0.31, 0.25, u)
            ik_r = fr_stomp
        elif not is_sb:
            # Normal Block Cut 02: Seamless rise from POSE_STOMP_FOLLOW into active martial command raise,
            # driving torso & arms vigorously as the pillar erupts before smoothly loading into Cut 03!
            u_rise = ease_out(span(t, T_ERUPT, T_ERUPT + 0.30), 2.0)
            u_drive = smooth(span(t, T_ERUPT + 0.28, T_CUT3 - 0.34))
            u_prep = smooth(span(t, T_CUT3 - 0.34, T_CUT3))
            gust = pulse(t, T_ERUPT + 0.22, 0.08, 1.05) * (1.0 - u_prep)
            surge_osc = math.sin((t - T_ERUPT) * 14.0) * (1.0 - u_prep)
            cmd_pose = _interp_pose(POSE_STOMP_FOLLOW, POSE_ERUPT_COMMAND, u_rise)
            pose = _interp_pose(cmd_pose, POSE_READY, u_prep)
            pose["waist"][0] -= 6.0 * u_drive * (1.0 - u_prep) + 3.5 * surge_osc
            pose["waist"][1] -= 16.0 * u_drive * (1.0 - u_prep)
            pose["chest"][0] -= 9.0 * gust + 8.0 * u_drive * (1.0 - u_prep) + 4.5 * surge_osc
            pose["chest"][1] += 14.0 * u_drive * (1.0 - u_prep)
            pose["head"][0] -= 6.0 * gust + 3.0 * surge_osc
            pose["arm1R"][0] -= 22.0 * u_drive * (1.0 - u_prep) + 10.0 * surge_osc
            pose["arm2R"][1] += 18.0 * u_drive * (1.0 - u_prep) + 8.0 * surge_osc
            pose["arm1L"][1] -= 18.0 * u_drive * (1.0 - u_prep) - 8.0 * surge_osc
            pose["arm2L"][1] -= 14.0 * u_drive * (1.0 - u_prep)
            wx = lerp(-0.05 * hip_x, 0.0, u_prep) - 0.14 * hip_x * u_drive * (1.0 - u_prep)
            wz = 0.06 * leg + 0.06 * leg * u_drive * (1.0 - u_prep)
            drop = lerp(lerp(0.25, 0.21, u_rise), 0.16, u_prep) - 0.05 * u_drive * (1.0 - u_prep)
            ik_r = fr_stomp
        else:
            # Shoot Block Cut 02_1: Seamless from POSE_STOMP_FOLLOW -> Pillar Guard -> heavy impact brace!
            u_grd = ease_out(span(t, T_CUT2, T_PILLAR_FULL), 2.0)
            base_sb = _interp_pose(POSE_STOMP_FOLLOW, POSE_SB_GUARD, u_grd)
            brace = ease_out(span(t, T_SB_HIT - 0.02, T_SB_HIT + 0.12), 2.5) * (
                0.90 + 0.10 * math.sin((t - T_SB_HIT) * 22.0) if t >= T_SB_HIT else 1.0
            )
            pose = _interp_pose(base_sb, POSE_SB_IMPACT_BRACE, clamp01(brace))
            if t >= T_SB_HIT:
                trem = 2.4 * math.sin(t * 76.0)
                pose["chest"][1] += trem
                pose["arm1L"][1] += trem
                pose["arm1R"][0] += trem * 0.6
            wx = -0.05 * hip_x
            wz = lerp(0.06 * leg, -0.02 * leg, clamp01(brace))
            drop = lerp(0.25, 0.33, clamp01(brace))
            ik_r = fr_stomp

        wind_blast = (
            1.0 * pulse(t, T_IGNITE + 0.06, 0.05, 0.25)
            + 1.6 * pulse(t, T_STOMP + 0.06, 0.04, 0.32)
            + 1.8 * pulse(t, T_ERUPT + 0.12, 0.06, 0.95)
            + (2.0 * ease_out(span(t, T_SB_HIT, T_SB_HIT + 0.10), 2.0) if (is_sb and t >= T_SB_HIT) else 0.0)
        )
        flutter = math.sin(t * 32.0) * 12.0 * clamp01(wind_blast)
        pose["hailL"] = [16.0 * wind_blast + flutter, 0.0, 12.0 * wind_blast]
        pose["hairR"] = [16.0 * wind_blast - flutter, 0.0, -12.0 * wind_blast]
        pose["hair_buck"] = [24.0 * wind_blast + flutter, 0.0, 0.0]
        pose["mant1"] = [26.0 * wind_blast + flutter * 0.7, 0.0, 0.0]
        pose["mant2"] = [20.0 * wind_blast - flutter * 0.7, 0.0, 0.0]

        joints["root"]["t"][f] = [0.0, 0.0, rz]
        joints["root"]["r"][f] = IDENTITY
        joints["waist"]["t"][f] = [wx, wy_drop(drop), wz]
        for nm, ang in pose.items():
            if nm in joints:
                joints[nm]["r"][f] = author.euler(ang)

        # Always plant the standing left foot squarely on the grass (zero floating/underground!)
        kit.place_foot(joints, "L", f, ik_l, 1.0, kit.yaw(yaw_l))
        if lift_r_blend is not None:
            for nm in ("leg1R", "leg2R", "leg3R"):
                joints[nm]["r"][f] = blend_rotation(shift_r_rots[nm], author.euler(POSE_LIFT_OVERSHOOT[nm]), lift_r_blend)
        elif stomp_r_blend is not None:
            for nm in ("leg1R", "leg2R", "leg3R"):
                joints[nm]["r"][f] = blend_rotation(author.euler(POSE_COIL[nm]), stomp_r_rots[nm], stomp_r_blend)
        elif ik_r is not None:
            kit.place_foot(joints, "R", f, ik_r, 1.0, kit.yaw(yaw_r))

    return joints


def defender_right_sole_world(joints, f):
    return kit.world_point(joints, ["leg3R", "leg2R", "leg1R", "waist", "root"], f, [0.0, -1.65, 1.15])


# ---------------------------------------------------------------- L1: Opponent (100% REAL Level-5 Volcano Cut Knockback!)

def _opp_volcano_frame_and_offset(cut_nn, f):
    """Map (cut_nn, frame f) -> (volcano_pcm_frame, world_x_offset, world_y_add, world_z_offset).
    Per-cut dispatch eliminates shared-boundary 1-frame rig snaps between Cut 00/01 and Cut 02/03.
    """
    t = f / KF
    f_cut1, f_launch, f_cut3 = k(T_CUT1), k(T_OPP_LAUNCH), k(T_CUT3)
    z_off_approach = (PILLAR_Z_NORMAL + 2.0) - 184.91821  # lands opponent at z=40.0 on f=82
    if cut_nn == "00":
        # Hidden offstage via op_3083 0 during Cut 00; smooth continuous approach stride (zero wrap snap)
        vf = lerp(66.0, 79.0, clamp01(f / max(1, f_cut1)))
        return vf, 2.5, 0.0, z_off_approach
    if cut_nn == "01" or (cut_nn == "02" and f < f_launch):
        u = span(f, f_cut1, f_launch)
        vf = lerp(66.0, 82.0, u)
        return vf, 2.5, 0.0, z_off_approach
    if cut_nn == "02":
        # Blasts smoothly upward & aside from pillar (z=40) to exact Cut 03 plummet start (18.33, 31.89, 42.00)
        u = span(f, f_launch, f_cut3)
        vf = lerp(82.0, 90.0, ease_out(u, 1.15))
        x_off = lerp(2.5, 18.32739 - (-2.82129), smooth(u))
        z_off = lerp(z_off_approach, 42.0 - 283.78857, ease_out(u, 1.15))
        y_add = (31.89478 - 21.89771) * u + 3.5 * math.sin(math.pi * u)
        return vf, x_off, y_add, z_off
    # Cut 03: Volcano Cut 91..108 — plummets from (18.33, 31.89, 42.00) flat onto turf at (17.7, 2.9, 54.9)
    u = clamp01((t - T_CUT3) / 1.10)
    vf = lerp(91.0, 108.0, u)
    return vf, -3.0, 0.0, 42.0 - 89.90259


def build_opponent_joints(body_nodes, body_type=0):
    """Retargets Level-5's REAL hand-animated 22-joint Volcano Cut (pcm102330) per-cut (no shared-frame snaps)
    across all 3 body types! Returns (joints_dict, cut_ranges_list)."""
    volc = _load_pcm(102330, body_type)["joints"]
    joints = {n["name"]: {"t": [], "r": []} for n in body_nodes}
    at_ranges = []

    for nn, s, e in SHARED_CUTS + BLOCK_CUTS:
        start_idx = len(joints["root"]["t"])
        for f in range(s, e + 1):
            t = f / KF
            vf, x_off, y_add, z_off = _opp_volcano_frame_and_offset(nn, f)
            joints["root"]["t"].append([0.0, 0.0, 0.0])
            joints["root"]["r"].append(IDENTITY)

            for j_idx, node in enumerate(body_nodes):
                nm = node["name"]
                if nm == "root":
                    continue
                if j_idx == 2:
                    wt = _sample_channel(volc[2].get("t"), vf, node["t"], is_rot=False)
                    joints["waist"]["t"].append([wt[0] + x_off, max(2.2, wt[1] + y_add), wt[2] + z_off])
                else:
                    joints[nm]["t"].append(list(node["t"]))
                vr = _sample_channel(volc[j_idx].get("r"), vf, node["r"], is_rot=True)
                # Subtle post-impact recoil/groan settle after hitting the turf so L1 never locks stiff
                if nn == "03" and (t - T_CUT3) > 0.72 and nm in ("chest", "head", "arm1L", "arm1R", "leg2R"):
                    age = (t - T_CUT3) - 0.72
                    wob = math.sin(age * 8.5) * 14.0 * math.exp(-age * 0.7)
                    vr = author.mul3(author.euler([wob, wob * 0.45, 0.0]), vr)
                joints[nm]["r"].append(vr)
        end_idx = len(joints["root"]["t"]) - 1
        at_ranges.append((f"{nn}_at_s0", start_idx, end_idx))

    return joints, at_ranges


def _opp_ball_anchor_z(t):
    u = span(t, T_CUT1, T_OPP_LAUNCH)
    return lerp(86.0, PILLAR_Z_NORMAL + 2.0, u)


# ---------------------------------------------------------------- Ball Choreography

def ball_track():
    rr_bal = _load_bal(102450)["joints"][1]["t"]
    positions, rots, scales = [], [], []
    spin_ang = 0.0
    f_cut1, f_launch, f_cut3 = k(T_CUT1), k(T_OPP_LAUNCH), k(T_CUT3)
    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)
        if not is_sb:
            if f < f_cut1:
                oz = 86.0 + (T_CUT1 - t) * 18.0
                lead = 4.5 + 1.8 * (math.sin(t * 13.0) ** 2)
                hop = 0.60 * abs(math.sin(t * 13.0))
                pos = [0.3 * math.sin(t * 6.0), BALL_RADIUS + hop, oz - lead]
                spin_ang -= 14.0
                sc = [1.0, 1.0, 1.0]
            elif f < f_launch:
                oz = _opp_ball_anchor_z(t)
                lead = 4.5 + 1.8 * (math.sin(t * 13.0) ** 2)
                hop = 0.60 * abs(math.sin(t * 13.0))
                pos = [0.3 * math.sin(t * 6.0), BALL_RADIUS + hop, oz - lead]
                spin_ang -= 16.0
                sc = kit.ball_impact_scale(t, T_OPP_LAUNCH, squash=1.60, stretch=1.42, hold=0.14, launch_dur=0.22, axis="y")
            elif f < f_cut3:
                # Arcs cleanly out of the erupting pillar straight into RoadRoller Cut 03 entry (7.0, 7.9, 39.5)
                u = span(t, T_OPP_LAUNCH, T_CUT3)
                end_b = rr_bal[20]
                x = lerp(0.0, end_b[0], ease_out(u, 1.4))
                z = lerp(PILLAR_Z_NORMAL - 2.0, end_b[2] + CUT3_Z_SHIFT, smooth(u))
                y = lerp(BALL_RADIUS, end_b[1], u) + 14.0 * math.sin(math.pi * u)
                pos = [x, y, z]
                spin_ang += 26.0 * (1.0 - 0.35 * u)
                sc = kit.ball_impact_scale(t, T_OPP_LAUNCH, squash=1.60, stretch=1.42, hold=0.14, launch_dur=0.22, axis="y")
            else:
                # 100% REAL Level-5 RoadRoller ball track (bal10245000 [20..42]) synced with smooth start!
                u_raw = span(t, T_CUT3, T_BLOCK_END)
                u_prog = u_raw * (0.45 + 0.55 * ease_out(span(u_raw, 0.0, 0.22), 1.6))
                bf = lerp(20.0, 42.0, clamp01(u_prog))
                bp = _sample_channel(rr_bal, bf, [0.0, BALL_RADIUS, 0.0], is_rot=False)
                pos = [bp[0], max(BALL_RADIUS, bp[1]), bp[2] + CUT3_Z_SHIFT]
                spin_ang += 26.0
                sc = [1.0, 1.0, 1.0]
        else:
            # Shoot Block: Blistering aerial shot rockets into the flame pillar & grinds through fade-out!
            if t < T_CUT1:
                pos = [0.0, 34.0, 220.0]
                sc = [1.0, 1.0, 1.0]
            elif t < T_SB_HIT:
                u = span(t, T_CUT1, T_SB_HIT)
                z = lerp(215.0, SB_IMPACT_Z, ease_in(u, 1.25))
                y = lerp(31.0, SB_IMPACT_Y, u)
                pos = [0.0, y, z]
                spin_ang -= 54.0
                sc = [0.88, 0.88, 1.32]
            else:
                age = t - T_SB_HIT
                vib_x = 0.65 * math.sin(age * 88.0)
                vib_y = 0.55 * math.cos(age * 74.0)
                bore = -1.8 * ease_out(span(age, 0.0, 0.30), 2.2) + 0.5 * math.sin(age * 28.0)
                pos = [vib_x, SB_IMPACT_Y + vib_y, SB_IMPACT_Z + bore]
                spin_ang -= 60.0
                sq = 0.30 + 0.09 * math.sin(age * 52.0)
                sc = [1.0 + sq, 1.0 + sq, 1.0 - sq * 1.2]
        positions.append(pos)
        rots.append(author.euler([spin_ang % 360.0, 0.0, 0.0]))
        scales.append(sc)
    return positions, rots, scales


# ---------------------------------------------------------------- Authentic Vanilla IE3 Camera & Roll

def _apply_dual(eye, look, f, beat_f, eye_amp, lookat_amp, decay=2.4, length=9):
    ed, ld = kit.shake_dual(f, beat_f, eye_amp, lookat_amp, decay=decay, length=length)
    return add3(eye, ed), add3(look, ld)


def camera_at(f):
    is_sb, t = frame_info(f)

    # Cut 00 (Shared): Hero front-3/4 glide-in on the martial leg lift & sole ignition -> tight anticipation push
    if t < T_CUT1:
        if t < T_LIFT_LOCK:
            u = ease_out(span(t, 0.0, T_LIFT_LOCK), 2.0)
            eye = lerp3([-24.0, 10.0, 42.0], [-16.0, 11.2, 34.0], u)
            look = lerp3([0.0, 10.8, 0.0], [-0.5, 11.2, 0.8], u)
        elif t < T_COIL:
            u = smooth(span(t, T_LIFT_LOCK, T_COIL))
            eye = lerp3([-16.0, 11.2, 34.0], [-20.0, 12.2, 36.0], u)
            look = lerp3([-0.5, 11.2, 0.8], [-0.5, 11.4, 0.8], u)
        else:
            u = ease_in(span(t, T_COIL, T_CUT1), 1.6)
            eye = lerp3([-20.0, 12.2, 36.0], [-15.0, 9.5, 31.0], u)
            look = lerp3([-0.5, 11.4, 0.8], [-0.5, 10.6, 0.8], u)
        eye, look = _apply_dual(eye, look, f, beat_frame(T_IGNITE, is_sb), 1.8, 1.1, decay=2.2, length=7)
        return eye, look

    # Cut 01 / 01_1: BOMBASTIC worm's-eye punch-in on the explosive vertical stomp ->
    # high-speed low-angle WHIP-PAN skimming along the roaring turf fire straight to the opponent!
    if t < T_CUT2:
        if t < T_STOMP_FREEZE:
            u = ease_in(span(t, T_CUT1, T_STOMP), 1.8)
            eye = lerp3([-38.0, 11.2, 16.0], [-26.5, 6.0, 13.5], u)
            look = lerp3([-0.5, 11.0, 1.5], [-1.0, 7.2, 3.0], u)
        else:
            u = ease_out(span(t, T_STOMP_FREEZE, T_CUT2), 2.3)
            if not is_sb:
                eye = lerp3([-26.5, 6.0, 13.5], [-42.0, 8.8, 52.0], u)
                look = lerp3([-1.0, 7.2, 3.0], [2.0, 10.5, PILLAR_Z_NORMAL + 4.0], ease_out(span(t, T_STOMP_FREEZE, T_CUT2), 2.8))
            else:
                eye = lerp3([-26.5, 6.0, 13.5], [-48.0, 10.5, 48.0], u)
                look = lerp3([-1.0, 7.2, 3.0], [0.0, 14.5, PILLAR_Z_SB + 14.0], ease_out(span(t, T_STOMP_FREEZE, T_CUT2), 2.8))
        eye, look = _apply_dual(eye, look, f, beat_frame(T_STOMP, is_sb), 5.4, 3.6, decay=2.8, length=9)
        return eye, look

    # Normal Block Cut 02: Bombastic low-to-high eruption angle showing grounded Defender (left), clear turf gap,
    # towering calligraphic Flame Pillar (center, z=38), and Opponent launched skyward (right)
    if not is_sb and t < T_CUT3:
        if t < T_PILLAR_FULL:
            u = ease_out(span(t, T_CUT2, T_PILLAR_FULL), 1.9)
            eye = lerp3([-60.0, 11.0, 14.0], [-88.0, 24.5, 26.0], u)
            look = lerp3([0.0, 8.5, PILLAR_Z_NORMAL - 4.0], [4.0, 23.5, PILLAR_Z_NORMAL - 4.0], u)
        else:
            u = smooth(span(t, T_PILLAR_FULL, T_CUT3))
            eye = lerp3([-88.0, 24.5, 26.0], [-96.0, 28.5, 36.0], u)
            look = lerp3([4.0, 23.5, PILLAR_Z_NORMAL - 4.0], [9.0, 25.0, PILLAR_Z_NORMAL + 2.0], u)
        eye, look = _apply_dual(eye, look, f, beat_frame(T_ERUPT, False), 5.6, 3.8, decay=3.2, length=12)
        eye, look = _apply_dual(eye, look, f, beat_frame(T_OPP_LAUNCH, False), 4.4, 3.0, decay=2.8, length=10)
        return eye, look

    # Normal Block Cut 03: Authentic Level-5 RoadRoller 04_cm-style front-3/4 tracking shot!
    if not is_sb:
        u_raw = span(t, T_CUT3, T_BLOCK_END)
        u_prog = u_raw * (0.45 + 0.55 * ease_out(span(u_raw, 0.0, 0.22), 1.6))
        eye = lerp3([-26.0, 12.5, 56.0], [-21.0, 12.0, 130.0], clamp01(u_prog))
        look = lerp3([5.0, 11.2, 16.0], [1.0, 10.5, 90.0], clamp01(u_prog))
        eye, look = _apply_dual(eye, look, f, beat_frame(T_CUT3 + 7 / KF, False), 2.4, 1.5, decay=2.2, length=7)
        return eye, look

    # Shoot Block Cut 02_1: Wide Panel 4 framing with Defender braced (left) & Flame Pillar clash (center)
    if t < T_SB_HIT:
        u = ease_out(span(t, T_CUT2, T_SB_HIT), 1.8)
        eye = lerp3([-74.0, 15.5, 16.0], [-82.0, 21.0, 26.0], u)
        look = lerp3([0.0, 11.0, PILLAR_Z_SB - 6.0], [0.0, 19.5, PILLAR_Z_SB - 5.0], u)
    else:
        u = ease_out(span(t, T_SB_HIT, T_SB_END), 1.6)
        eye = lerp3([-74.0, 20.5, 28.0], [-68.0, 23.0, 38.0], u)
        look = lerp3([0.0, 19.5, PILLAR_Z_SB - 5.0], [0.0, 20.0, PILLAR_Z_SB - 4.0], u)
        rumble = 0.95 * (1.0 - 0.30 * u)
        eye = add3(eye, [rumble * math.sin(f * 7.3), rumble * math.cos(f * 5.7), 0.0])
        look = add3(look, [rumble * 0.55 * math.cos(f * 6.9), rumble * 0.55 * math.sin(f * 8.3), 0.0])
    eye, look = _apply_dual(eye, look, f, beat_frame(T_ERUPT, True), 3.6, 2.4, decay=2.8, length=10)
    eye, look = _apply_dual(eye, look, f, beat_frame(T_SB_HIT, True), 5.2, 3.5, decay=3.6, length=14)
    return eye, look


def camera_roll(f):
    """Purposeful vanilla IE3 Dutch roll (16-17 deg peaks on stomp & eruption)."""
    is_sb, t = frame_info(f)
    if t < T_CUT1:
        if t < T_LIFT_LOCK:
            return lerp(-8.5, -4.0, ease_out(span(t, 0.0, T_LIFT_LOCK), 2.0))
        if t < T_COIL:
            return lerp(-4.0, 3.0, smooth(span(t, T_LIFT_LOCK, T_COIL)))
        return lerp(3.0, 8.0, ease_in(span(t, T_COIL, T_CUT1), 1.6))
    if t < T_CUT2:
        if t < T_STOMP:
            return lerp(11.0, 16.5, ease_in(span(t, T_CUT1, T_STOMP), 2.0))
        if t < T_STOMP_FREEZE:
            return lerp(16.5, -6.0, ease_out(span(t, T_STOMP, T_STOMP_FREEZE), 2.2))
        return lerp(-6.0, -17.0, ease_out(span(t, T_STOMP_FREEZE, T_CUT2), 2.2))
    if not is_sb and t < T_CUT3:
        return lerp(-15.5, -3.0, smooth(span(t, T_CUT2, T_CUT3)))
    if not is_sb:
        return lerp(-9.5, -2.5, smooth(span(t, T_CUT3, T_BLOCK_END)))
    if t < T_SB_HIT:
        return lerp(-8.0, -3.0, span(t, T_CUT2, T_SB_HIT))
    return lerp(13.5, 4.5, ease_out(span(t, T_SB_HIT, T_SB_END), 1.8))


# ---------------------------------------------------------------- Build Motion, Camera & Ball Pacs

def build_motion_pacs():
    cmr_nsbmd = (DATA / "model" / "pac" / "cmr" / "cmr10235000.pac" / "00.nsbmd").read_bytes()
    cmr_nodes = kit.node_list("model/pac/cmr/cmr10235000.pac/00.nsbmd")
    cmr_nsbca = kit.camera_nsbca(cmr_nodes, ALL_CUTS, camera_at, camera_roll)
    cmr_name = f"cmr{ACT * 100}.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "cmr" / cmr_name,
        [("00.nsbmd", cmr_nsbmd), ("01.nsbca", cmr_nsbca), ("02.ctb", kit.camera_clip_table(ALL_CUTS, SPEED))],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_name}])

    # Ball pac: load_ball 0, 0 -> ball00000000.nsbmd (3 nodes) & bal<ACT>00.pac!
    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000000.nsbmd")
    bal_pos, bal_rot, bal_sc = ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": bal_pos, "r": bal_rot, "s": bal_sc})
        else:
            ball_joints.append({"t": [node["t"]] * TOTAL_FRAMES, "r": [node["r"]] * TOTAL_FRAMES})
    bal_nsbca = author.build_nsbca("bal", TOTAL_FRAMES, ball_joints)
    bal_clips = [(f"{nn[:2]}_bl{nn[2:]}", s, e) for nn, s, e in ALL_CUTS]
    bal_name = f"bal{ACT}00.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "bal_pac" / bal_name,
        [("00.bin", b""), ("01.ctb", kit.clip_table(bal_clips, SPEED)), ("02.nsbca", bal_nsbca),
         ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100, "file": bal_name}])

    # Player motion pacs (all 3 body types: 0=M, 1=L, 2=S)
    pcm_entries = []
    ref_df_joints = None
    for bt in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{bt:02}00.nsbmd")
        df_j = build_defender_joints(nodes, body_type=bt)
        if bt == 0:
            ref_df_joints = df_j
        at_j, at_ranges = build_opponent_joints(nodes, body_type=bt)
        at_len = len(at_j["root"]["t"])
        combined = []
        for n in nodes:
            nm = n["name"]
            combined.append({
                "t": df_j[nm]["t"] + at_j[nm]["t"],
                "r": df_j[nm]["r"] + at_j[nm]["r"],
            })
        pcm_nsbca = author.build_nsbca("pcm", TOTAL_FRAMES + at_len, combined)
        clips = []
        for nn, s, e in ALL_CUTS:
            clips.append((f"{nn[:2]}_df_s0{nn[2:]}", s, e))
        for cname, s, e in at_ranges:
            clips.append((cname, TOTAL_FRAMES + s, TOTAL_FRAMES + e))
        pname = f"pcm{ACT}{bt:02d}.pac"
        kit.write_pac(
            DATA / "model" / "char" / "pcm" / pname,
            [("00.bin", b""), ("01.ctb", kit.clip_table(clips, SPEED)), ("02.nsbca", pcm_nsbca),
             ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
        )
        pcm_entries.append({"code": ACT * 100 + bt, "file": pname})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", pcm_entries)
    return ref_df_joints, bal_pos


# ---------------------------------------------------------------- 3D Effect Animation Builder

class Track:
    def __init__(self, name, max_alpha=31, scroll_u=0.0, scroll_v=0.0):
        self.name = name
        self.max_alpha = max_alpha
        self.scroll_u = scroll_u
        self.scroll_v = scroll_v
        self.t = [[0.0, -500.0, 0.0] for _ in range(TOTAL_FRAMES)]
        self.r = [IDENTITY] * TOTAL_FRAMES
        self.s = [[0.0, 0.0, 0.0] for _ in range(TOTAL_FRAMES)]
        self.a = [0] * TOTAL_FRAMES

    def show(self, f, pos, rot=IDENTITY, sc=1.0, alpha=None):
        self.t[f] = list(pos)
        self.r[f] = rot
        self.s[f] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        self.a[f] = self.max_alpha if alpha is None else max(0, min(self.max_alpha, round(alpha)))


def write_effect_pac(slot_num, model_name, nsbmd_bytes, tracks, step=1):
    dec = model.decode(nsbmd_bytes)
    node_names = [n["name"] for n in dec["models"][0]["nodes"][1:]]
    by_name = {tr.name: tr for tr in tracks}
    ordered = [by_name[nm] for nm in node_names]

    idxs = list(range(0, TOTAL_FRAMES, step))
    nframes = len(idxs)
    ef_speed = SPEED / step
    ef_kf = KF / step
    joints = [{"t": [[0.0, 0.0, 0.0]] * nframes, "r": [IDENTITY] * nframes, "s": [[1.0, 1.0, 1.0]] * nframes}]
    joints += [{"t": [tr.t[i] for i in idxs], "r": [tr.r[i] for i in idxs], "s": [tr.s[i] for i in idxs]} for tr in ordered]
    nsbca_bytes = author.build_nsbca(model_name, nframes, joints)

    def const(v):
        return {"info": 0x2000 | nframes, "const": v}

    mats = [{
        "name": tr.name,
        "diffuse": const(0x7FFF),
        "ambient": const(0x7FFF),
        "specular": const(0),
        "emission": const(0),
        "alpha": {"info": nframes, "data": [tr.a[i] for i in idxs]},
    } for tr in ordered]
    nsbma_bytes = nsbma.encode({
        "format": "nsbma", "version": 1,
        "anims": [{"name": model_name, "frames": nframes, "flag": 1, "materials": mats}],
    })

    # Blistering high-speed 05.nsbta UV texture scrolling — transforms fire into a roaring upward inferno!
    ta_mats = []
    for tr in ordered:
        if tr.scroll_u != 0.0 or tr.scroll_v != 0.0:
            mat = {
                "name": tr.name,
                "scaleS": {"last": nframes, "flags": 48, "const": 4096},
                "scaleT": {"last": nframes, "flags": 48, "const": 4096},
                "rotation": {"last": nframes, "flags": 32, "const": 0x10000000},
            }
            if tr.scroll_u != 0.0:
                mat["transS"] = {"last": nframes, "flags": 0,
                                 "data": [round((tr.scroll_u * (ef / ef_kf)) * 4096) for ef in range(nframes)]}
            else:
                mat["transS"] = {"last": nframes, "flags": 48, "const": 0}
            if tr.scroll_v != 0.0:
                mat["transT"] = {"last": nframes, "flags": 0,
                                 "data": [round((tr.scroll_v * (ef / ef_kf)) * 4096) for ef in range(nframes)]}
            else:
                mat["transT"] = {"last": nframes, "flags": 48, "const": 0}
            ta_mats.append(mat)
    nsbta_bytes = (
        nsbta.encode({"format": "nsbta", "version": 1,
                      "anims": [{"name": model_name, "frames": nframes, "flag": 1, "mode": 3, "materials": ta_mats}]})
        if ta_mats else b""
    )
    slot5 = ("05.nsbta", nsbta_bytes) if nsbta_bytes else ("05.bin", b"")

    clips = [(f"{nn[:2]}_ef{nn[2:]}", s // step, min(nframes - 1, e // step)) for nn, s, e in ALL_CUTS]
    fname = f"eff{ACT * 100 + slot_num}.pac"
    kit.write_pac(
        DATA / "effect3d" / "eff" / fname,
        [("00.efct", EFCT_HEADER), ("01.nsbmd", nsbmd_bytes), ("02.ctb", kit.clip_table(clips, ef_speed)),
         ("03.nsbca", nsbca_bytes), ("04.nsbma", nsbma_bytes), slot5, ("06.bin", b"")],
    )
    return {"code": ACT * 100 + slot_num, "file": fname}


def build_effect_pacs(ref_df_joints, bal_pos):
    nsbmd1, nsbmd2, eff1_names, eff2_names = art.build_effect_nsbmds()
    eyes = [camera_at(f)[0] for f in range(TOTAL_FRAMES)]

    # Blistering anime inferno UV scroll speeds (6.2 - 8.8 full texture tiles/sec — genuine roaring fire speed!)
    SCROLL1 = {
        "sole_lick0": (0.0, 6.4), "sole_lick1": (0.0, 7.2), "sole_lick2": (0.0, 6.8), "sole_lick3": (0.0, 7.4),
        "stomp_fang0": (0.0, 7.0), "stomp_fang1": (0.0, 7.8),
        "turf_stk0": (0.0, 7.4), "turf_stk1": (0.0, 8.4),
        "surge_crest0": (0.0, 7.2), "surge_crest1": (0.0, 8.0), "surge_crest2": (0.0, 7.6), "surge_crest3": (0.0, 8.4),
    }
    SCROLL2 = {
        "pil_core": (1.4, 8.4), "pil_outer": (-1.6, 6.6),
        "collar0": (0.0, 7.6), "collar1": (0.0, 8.4),
        "rib0": (0.0, 7.2), "rib1": (0.0, 8.2), "rib2": (0.0, 7.6), "rib3": (0.0, 8.8),
        "sb_wingL": (0.0, 7.2), "sb_wingR": (0.0, 8.0), "sb_wingU": (0.0, 7.6),
        "sb_shot": (2.0, 7.5),
    }

    e1 = {nm: Track(nm, 31, *SCROLL1.get(nm, (0.0, 0.0))) for nm in eff1_names}

    SMOKE_SPECS = [
        (-2.8,  0.0, 0.00, 12.0, -1.6, 0.96,  1),
        ( 3.2,  1.8, 0.12, 10.6,  1.8, 0.90, -1),
        ( 0.4, -2.2, 0.24, 13.0,  0.6, 1.08,  1),
        (-4.0,  2.6, 0.36,  9.8, -1.2, 0.84, -1),
        ( 2.2, -1.4, 0.48, 11.4,  1.4, 0.96,  1),
        (-0.8,  3.0, 0.62, 10.8, -0.5, 0.82, -1),
    ]

    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)
        eye = eyes[f]
        pillar_z = PILLAR_Z_SB if is_sb else PILLAR_Z_NORMAL

        # 1. Explosive sole ignition flames (T_IGNITE -> T_STOMP + 0.06)
        if T_IGNITE <= t <= T_STOMP + 0.06:
            sole_p = defender_right_sole_world(ref_df_joints, f)
            u_in = ease_out(span(t, T_IGNITE, T_IGNITE + 0.10), 2.8)
            u_burst = 1.0 + 0.45 * pulse(t, T_IGNITE + 0.04, 0.04, 0.16)
            u_coil = 1.0 + 0.32 * smooth(span(t, T_COIL, T_CUT1))
            u_out = 1.0 - span(t, T_STOMP, T_STOMP + 0.06) if t > T_STOMP else 1.0
            a_sole = 31.0 * u_in * u_out
            e1["sole_enso"].show(
                f,
                [sole_p[0], max(0.35, sole_p[1] - 0.55), sole_p[2]],
                rot=author.euler([16.0, (t * 360.0) % 360.0, -14.0]),
                sc=1.18 * u_in * u_burst * u_coil,
                alpha=a_sole,
            )
            for idx in range(4):
                ang = idx * 90.0 + (t * 480.0)
                rad = 1.9 * u_in
                ox = rad * math.cos(math.radians(ang))
                oz = rad * math.sin(math.radians(ang))
                flk = 0.80 + 0.42 * math.sin(t * 54.0 + idx * 1.7)
                e1[f"sole_lick{idx}"].show(
                    f,
                    [sole_p[0] + ox, max(0.2, sole_p[1] - 1.1), sole_p[2] + oz],
                    rot=author.euler([14.0, ang + 45.0, 0.0]),
                    sc=[0.96 * u_in * u_coil, 1.28 * u_in * u_burst * u_coil * flk, 0.96 * u_in * u_coil],
                    alpha=a_sole,
                )

        # 2. EXPLOSIVE STOMP SHOCKWAVE + TWIN UPWARD CALLIGRAPHIC FIRE FANGS (erupting straight from stomped boot!)
        if T_STOMP <= t <= T_CUT2 + 0.12:
            stomp_pos = [-2.5, 0.35, 1.8]
            u_st = span(t, T_STOMP, T_CUT2 + 0.12)
            e1["stomp_enso"].show(
                f, stomp_pos,
                rot=kit.yaw((t * 240.0) % 360.0),
                sc=lerp(0.35, 1.85, ease_out(u_st, 2.5)),
                alpha=31.0 * (1.0 - ease_in(u_st, 1.6)),
            )
            if t <= T_STOMP + 0.26:
                uf = span(t, T_STOMP, T_STOMP + 0.26)
                e1["stomp_flash"].show(
                    f, [-2.5, 4.2, 1.8],
                    rot=kit.billboard([-2.5, 4.2, 1.8], eye, spin=uf * 110.0),
                    sc=lerp(0.45, 1.55, ease_out(uf, 2.5)),
                    alpha=31.0 * (1.0 - uf),
                )
            if t <= T_STOMP + 0.42:
                ug = span(t, T_STOMP, T_STOMP + 0.42)
                fg_sc = lerp(0.30, 1.28, ease_out(ug, 2.4))
                fg_a = 31.0 * (1.0 - ease_in(span(ug, 0.35, 1.0), 1.5))
                e1["stomp_fang0"].show(
                    f, [-4.5, 0.4, 1.8],
                    rot=author.euler([16.0, -35.0, 26.0]),
                    sc=[fg_sc, fg_sc * 1.2, fg_sc], alpha=fg_a,
                )
                e1["stomp_fang1"].show(
                    f, [-0.5, 0.4, 1.8],
                    rot=author.euler([16.0, 35.0, -26.0]),
                    sc=[fg_sc, fg_sc * 1.2, fg_sc], alpha=fg_a,
                )

        # 3. Blistering calligraphic fire-brush slash + ROARING 3D DOMINO-CHAIN OF TURF FLAME CRESTS!
        if T_STOMP + 0.02 <= t <= T_ERUPT + 0.22:
            u_go = ease_out(span(t, T_STOMP + 0.02, T_SURGE_END), 1.8)
            u_fade = 1.0 - smooth(span(t, T_ERUPT, T_ERUPT + 0.22))
            z_scale = max(0.08, u_go * ((pillar_z - 1.8) / 36.0))
            e1["turf_stk0"].show(
                f, [-0.8, 0.25, 1.8],
                rot=IDENTITY,
                sc=[1.08 + 0.30 * math.sin(t * 64.0), 1.30, z_scale],
                alpha=31.0 * u_fade,
            )
            e1["turf_stk1"].show(
                f, [0.4, 0.38, 1.8],
                rot=kit.yaw(5.0 * math.sin(t * 48.0)),
                sc=[1.22, 1.45, max(0.06, z_scale * 0.96)],
                alpha=29.0 * u_fade,
            )
            front = [0.0, 3.2, lerp(1.8, pillar_z, u_go)]
            strength = smooth(span(u_go, 0.0, 0.3)) * (1.0 - smooth(span(t, T_SURGE_END, T_ERUPT)))
            e1["surge_head"].show(f, front, rot=kit.billboard(front, eye), alpha=31 * strength)

            for idx in range(4):
                frac = (idx + 0.45) / 4.0
                cz = lerp(3.8, pillar_z - 2.0, frac)
                cx = (-1.8 if idx % 2 == 0 else 1.8)
                t_c0 = lerp(T_STOMP + 0.04, T_SURGE_END - 0.16, idx / 3.0)
                t_c1 = t_c0 + 0.44
                if t_c0 <= t <= t_c1:
                    uc = span(t, t_c0, t_c1)
                    sc_y = lerp(0.12, 1.25, ease_out(span(uc, 0.0, 0.36), 2.4)) * (1.0 - 0.35 * ease_in(span(uc, 0.55, 1.0), 1.5))
                    sc_xz = lerp(0.55, 1.15, ease_out(span(uc, 0.0, 0.40), 2.0))
                    a_c = 31.0 * ease_out(span(uc, 0.0, 0.12), 1.8) * (1.0 - ease_in(span(uc, 0.50, 1.0), 1.5))
                    yaw_c = -18.0 if idx % 2 == 0 else 18.0
                    e1[f"surge_crest{idx}"].show(
                        f, [cx, 0.2, cz],
                        rot=author.euler([16.0, yaw_c + 8.0 * math.sin(t * 48.0 + idx), 0.0]),
                        sc=[sc_xz, sc_y, sc_xz],
                        alpha=a_c * u_fade,
                    )

        # 4. Aftermath scorch mark & rising curls of ukiyo-e smoke from former pillar spot (Normal Block Cut 03)!
        if (not is_sb) and t >= T_CUT3 - 0.16:
            t_smoke0 = T_CUT3 - 0.16
            u_sc = span(t, t_smoke0, T_BLOCK_END)
            e1["scorch_ring"].show(
                f, [0.0, 0.22, pillar_z],
                rot=kit.yaw(22.0),
                sc=1.18,
                alpha=22.0 * (1.0 - 0.60 * u_sc),
            )
            for idx, (dx, dz, delay, rise, drift, bsc, sdir) in enumerate(SMOKE_SPECS):
                ts = t - (t_smoke0 + delay)
                if ts < 0.0:
                    continue
                life = 1.75
                us = ts / life
                if us >= 1.0:
                    continue
                px = dx + drift * us + 1.1 * math.sin(ts * 4.2 + idx)
                py = 3.0 + rise * (us ** 0.85)
                pz = pillar_z + dz
                sc_sm = bsc * lerp(0.60, 1.55, ease_out(us, 1.5))
                a_sm = 29.0 * smooth(span(us, 0.0, 0.14)) * (1.0 - ease_in(span(us, 0.58, 1.0), 1.6))
                e1[f"smoke{idx}"].show(
                    f, [px, py, pz],
                    rot=kit.billboard([px, py, pz], eye, spin=sdir * (18.0 * idx + ts * 40.0)),
                    sc=sc_sm, alpha=a_sm,
                )

    # ---- Effect 2: Colossal Calligraphic Flame Pillar + Ground Burst Crown + Spiraling Ribbons + Shoot-Block Clash ----
    e2 = {nm: Track(nm, 31, *SCROLL2.get(nm, (0.0, 0.0))) for nm in eff2_names}

    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)
        eye = eyes[f]
        pillar_z = PILLAR_Z_SB if is_sb else PILLAR_Z_NORMAL

        # Stage 1: Ground calligraphic enso ring ignites & swirls violently as the turf slash arrives (T_SURGE_END - 0.06)!
        t_ring_on = T_SURGE_END - 0.06
        t_pil_fade0 = (T_CUT3 - 0.05) if not is_sb else (T_SB_END + 1.0)
        t_pil_end = (T_CUT3 + 0.28) if not is_sb else (T_SB_END + 2.0)
        if t_ring_on <= t <= t_pil_end:
            u_ring = ease_out(span(t, t_ring_on, T_ERUPT + 0.06), 2.0)
            u_die = smooth(span(t, t_pil_fade0, t_pil_end))
            age_r = t - t_ring_on
            sb_flare = (0.20 + 0.09 * math.sin((t - T_SB_HIT) * 32.0)) * ease_out(span(t, T_SB_HIT, T_SB_HIT + 0.10), 2.4) if (is_sb and t >= T_SB_HIT) else 0.0
            alpha_ring = 31.0 * u_ring * (1.0 - ease_in(u_die, 1.3))
            e2["pil_base"].show(
                f, [0.0, 0.42, pillar_z],
                rot=kit.yaw((age_r * 340.0) % 360.0),
                sc=lerp(0.25, 1.25, u_ring) * (1.0 + 0.14 * math.sin(age_r * 26.0) + sb_flare) * (1.0 - 0.4 * u_die),
                alpha=alpha_ring,
            )
            e2["pil_base2"].show(
                f, [0.0, 0.30, pillar_z],
                rot=kit.yaw((-age_r * 260.0) % 360.0),
                sc=lerp(0.32, 1.40, u_ring) * (1.0 + 0.12 * math.cos(age_r * 22.0) + sb_flare),
                alpha=alpha_ring * 0.92,
            )

        # Stage 2: UNMISTAKABLE ACCELERATING PILLAR FORMATION (0.46s) + ROARING CALLIGRAPHIC INFERNO!
        if T_ERUPT - 0.06 <= t <= t_pil_end:
            age = t - T_ERUPT
            u_die = smooth(span(t, t_pil_fade0, t_pil_end))
            sb_flare = (0.26 + 0.14 * math.sin((t - T_SB_HIT) * 56.0)) * ease_out(span(t, T_SB_HIT, T_SB_HIT + 0.08), 2.4) if (is_sb and t >= T_SB_HIT) else 0.0
            alpha_main = 31.0 * (1.0 - ease_in(u_die, 1.3))
            y_lift = 14.0 * (u_die ** 1.5)
            flk_core = 1.0 + 0.14 * math.sin(age * 54.0)
            flk_out = 1.0 + 0.18 * math.cos(age * 46.0)

            # 2a. Roaring 3D base flame-collar crowns erupt FIRST from the ground enso — ZERO flat bottom seam!
            u_col = ease_out(span(t, T_ERUPT - 0.06, T_ERUPT + 0.22), 2.0)
            c_flk0 = 1.0 + 0.16 * math.sin(t * 48.0)
            c_flk1 = 1.0 + 0.16 * math.cos(t * 44.0)
            e2["collar0"].show(
                f, [0.0, 0.2, pillar_z],
                rot=kit.yaw((t * 320.0) % 360.0),
                sc=[lerp(0.45, 1.08, u_col) * (c_flk0 + sb_flare) * (1.0 - 0.45 * u_die),
                    lerp(0.12, 1.15, u_col) * c_flk0,
                    lerp(0.45, 1.08, u_col) * (c_flk0 + sb_flare) * (1.0 - 0.45 * u_die)],
                alpha=alpha_main * ease_out(span(t, T_ERUPT - 0.06, T_ERUPT + 0.02), 1.5),
            )
            e2["collar1"].show(
                f, [0.0, 0.1, pillar_z],
                rot=kit.yaw((-t * 260.0) % 360.0),
                sc=[lerp(0.42, 1.12, u_col) * (c_flk1 + sb_flare) * (1.0 - 0.45 * u_die),
                    lerp(0.10, 1.08, u_col) * c_flk1,
                    lerp(0.42, 1.12, u_col) * (c_flk1 + sb_flare) * (1.0 - 0.45 * u_die)],
                alpha=alpha_main * 0.94 * ease_out(span(t, T_ERUPT - 0.04, T_ERUPT + 0.04), 1.5),
            )

            # 2b. Incandescent furnace core VISIBLY ROCKETS SKYWARD (accelerating curve: knee -> chest -> head -> sky!)
            if age >= 0.0:
                u_core_lin = span(t, T_ERUPT, T_ERUPT + 0.34)
                u_core_ht = u_core_lin ** 1.38
                rad_core = lerp(0.50, 1.04, ease_out(u_core_lin, 1.6)) * (flk_core + sb_flare) * (1.0 - 0.55 * u_die)
                ht_core = lerp(0.05, 1.12, u_core_ht) * (1.0 + 0.28 * u_die)
                e2["pil_core"].show(
                    f, [0.0, y_lift, pillar_z],
                    rot=kit.yaw((age * 460.0) % 360.0),
                    sc=[rad_core, ht_core, rad_core],
                    alpha=alpha_main * ease_out(span(age, 0.0, 0.06), 1.5),
                )

            # 2c. Openwork calligraphic brush mantle surges upward right behind the core!
            if age >= 0.06:
                u_out_lin = span(t, T_ERUPT + 0.06, T_ERUPT + 0.42)
                u_out_ht = u_out_lin ** 1.32
                rad_out = lerp(0.48, 1.08, ease_out(u_out_lin, 1.5)) * (flk_out + sb_flare) * (1.0 - 0.55 * u_die)
                ht_out = lerp(0.06, 1.08, u_out_ht) * (1.0 + 0.28 * u_die)
                e2["pil_outer"].show(
                    f, [0.0, y_lift * 0.7, pillar_z],
                    rot=kit.yaw((-age * 380.0) % 360.0),
                    sc=[rad_out, ht_out, rad_out],
                    alpha=alpha_main * 0.96 * ease_out(span(age, 0.06, 0.12), 1.5),
                )

            if 0.0 <= age <= 0.46:
                ub = span(age, 0.0, 0.46)
                e2["pil_burst"].show(
                    f, [0.0, 0.50, pillar_z],
                    rot=kit.yaw((age * 320.0) % 360.0),
                    sc=lerp(0.35, 1.96, ease_out(ub, 2.2)),
                    alpha=31.0 * (1.0 - ease_in(ub, 1.4)),
                )

            # 2d. 4 heroic wide sweeping 3D calligraphic flame-waves cascade upward & flare dramatically outward!
            for idx in range(4):
                r_delay = 0.08 + idx * 0.04
                if age < r_delay:
                    continue
                u_rib_lin = span(age, r_delay, r_delay + 0.30)
                u_rib_ht = u_rib_lin ** 1.30
                sign = 1.0 if (idx % 2 == 0) else -1.0
                spd = 420.0 + 55.0 * (idx % 2)
                phase_y = (age * 54.0 + idx * 9.0) % 20.0
                r_sc = lerp(0.50, 1.06, ease_out(u_rib_lin, 1.5)) * (1.0 + 0.18 * math.sin(age * 52.0 + idx * 1.5) + sb_flare) * (1.0 - 0.55 * u_die)
                r_ht = lerp(0.06, 1.08, u_rib_ht) * (1.0 + 0.25 * u_die)
                e2[f"rib{idx}"].show(
                    f, [0.0, y_lift + phase_y * 0.42 * u_rib_lin - 1.5, pillar_z],
                    rot=kit.yaw((sign * age * spd + idx * 90.0) % 360.0),
                    sc=[r_sc, r_ht * (0.94 + 0.12 * (idx % 2)), r_sc],
                    alpha=alpha_main * 0.96 * ease_out(span(age, r_delay, r_delay + 0.06), 1.5),
                )

            if age >= 0.04:
                for ridx, rspd in ((0, 420.0), (1, -480.0)):
                    cycle = (age * 3.1 + ridx * 0.5) % 1.0
                    e2[f"splat_ring{ridx}"].show(
                        f, [0.0, lerp(-2.0, 68.0 * clamp01(age / 0.36), cycle), pillar_z],
                        rot=kit.yaw((age * rspd) % 360.0),
                        sc=lerp(0.84, 1.48, cycle) * (1.0 + sb_flare),
                        alpha=alpha_main * math.sin(math.pi * cycle),
                    )

        # Shoot Block ONLY: Incoming shot speed cone + Sustained Explosive Ball-Impacts-Pillar Clash!
        if is_sb:
            bp = bal_pos[f]
            if T_CUT1 <= t < T_SB_HIT:
                e2["shot_head"].show(f, bp, rot=kit.billboard(bp, eye), alpha=31)
                e2["sb_shot"].show(
                    f, bp,
                    rot=author.euler([0.0, 0.0, (t * 560.0) % 360.0]),
                    sc=1.10, alpha=26.0,
                )
            if t >= T_SB_HIT:
                imp_pos = [0.0, SB_IMPACT_Y, SB_IMPACT_Z]
                age_i = t - T_SB_HIT
                p_cyc = (age_i * 2.6) % 1.0
                e2["sb_core"].show(
                    f, imp_pos,
                    rot=kit.billboard(imp_pos, eye, spin=(age_i * 260.0) % 360.0),
                    sc=0.92 + 0.48 * math.sin(age_i * 28.0) ** 2 + 0.40 * (1.0 - span(age_i, 0.0, 0.22)),
                    alpha=31.0,
                )
                e2["sb_ring"].show(
                    f, [0.0, SB_IMPACT_Y, SB_IMPACT_Z + 1.0],
                    rot=author.euler([0.0, 0.0, (age_i * 240.0) % 360.0]),
                    sc=lerp(0.45, 1.65, ease_out(p_cyc, 2.0)),
                    alpha=31.0 * (1.0 - ease_in(p_cyc, 1.3)),
                )
                w_in = ease_out(span(age_i, 0.0, 0.12), 2.6)
                w_flk = 0.92 + 0.20 * math.sin(age_i * 32.0)
                w_sc = 1.12 * w_in * w_flk
                e2["sb_wingL"].show(
                    f, [0.8, SB_IMPACT_Y + 1.8, SB_IMPACT_Z + 1.0],
                    rot=author.euler([58.0 + 7.0 * math.sin(age_i * 22.0), 26.0, -18.0]),
                    sc=[w_sc * 0.85, w_sc * 1.12, w_sc * 0.85], alpha=31.0,
                )
                e2["sb_wingR"].show(
                    f, [-0.8, SB_IMPACT_Y - 1.8, SB_IMPACT_Z + 1.0],
                    rot=author.euler([118.0 - 7.0 * math.cos(age_i * 22.0), -26.0, 18.0]),
                    sc=[w_sc * 0.85, w_sc * 1.08, w_sc * 0.85], alpha=31.0,
                )
                e2["sb_wingU"].show(
                    f, [0.0, SB_IMPACT_Y + 2.2, SB_IMPACT_Z + 0.8],
                    rot=author.euler([38.0 + 9.0 * math.sin(age_i * 24.0), 0.0, 0.0]),
                    sc=[w_sc * 0.80, w_sc * 1.15, w_sc * 0.80], alpha=30.0,
                )

    entries = [
        write_effect_pac(1, "fh_eff01", nsbmd1, list(e1.values()), step=1),
        write_effect_pac(2, "fh_eff02", nsbmd2, list(e2.values()), step=1),
    ]
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- Real IE3 Audio Cue Mapping & Act Scripts

SOUND_INDEX = {name: idx for idx, (name, _, _, _) in enumerate(art.REAL_IE3_CUES, 1)}

BLOCK_CUES = [
    ("00", 0.04,              "stance_snap"),   # 3D_2330 w6: crisp IE3 martial snap
    ("00", T_IGNITE - 0.02,   "sole_ignite"),   # 3D_2330 w1: Volcano Cut fire ignition whoosh!
    ("01", T_STOMP - 0.02,    "heavy_stomp"),   # 3D_2350 w5: Super Shikofumi thunderous stomp slam!
    ("01", T_STOMP + 0.16,    "turf_surge"),    # 3D_2600 w2: Jibashiri Kaen ground fire surge!
    ("02", T_ERUPT - 0.02,    "pillar_erupt"),  # 3D_2330 w4: Volcano Cut colossal flame pillar roar!
    ("02", T_OPP_LAUNCH,      "knock_boom"),    # 3D_4270 w10: Grand Fire bombastic knockback boom!
    ("03", T_CUT3 + 0.16,     "stance_snap"),   # 3D_2330 w6: opponent turf crash thud
    ("03", T_BALL_TAKE - 0.02,"ball_pickup"),   # 3D_2330 w5: crisp IE3 ball leap-take kick!
]

SB_CUES = [
    ("00",   0.04,             "stance_snap"),
    ("00",   T_IGNITE - 0.02,  "sole_ignite"),
    ("01_1", T_STOMP - 0.02,   "heavy_stomp"),
    ("01_1", T_STOMP + 0.16,   "turf_surge"),
    ("02_1", T_ERUPT - 0.02,   "pillar_erupt"),
    ("02_1", T_SB_HIT - 0.02,  "sb_clash"),     # 3D_2330 w9: Volcano Cut Shoot-Block collision blast!
    ("02_1", T_SB_HIT,         "knock_boom"),   # 3D_4270 w10: layered heavy impact boom!
]


def _cue_events(cut_nn, cut_start_t, cues):
    ev = []
    for nn, sec, sound in cues:
        if nn != cut_nn:
            continue
        tick = max(0, round((sec - cut_start_t) * KF / SPEED))
        ev.append((tick, f"play_se 2, {SOUND_INDEX[sound]} &"))
    return ev


def _format_at_frames(events):
    return "".join(f"        at_frame {tick} {{\n            {stmt}\n        }}\n"
                   for tick, stmt in sorted(events, key=lambda x: x[0]))


def block_act_script():
    cut_starts = {"00": 0.0, "01": T_CUT1, "02": T_CUT2, "03": T_CUT3}
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(1, 0)
    set &L2, op_4011(2, 0)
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
    wait_chars_loaded &
    load_ball 0, 0
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 4
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    play_effect_clip 0, "00", 1
    load_effect 1, 1
    set_effect_pos 1, 0.0, 0.0, 0.0
    load_effect 2, 2
    set_effect_pos 2, 0.0, 0.0, 0.0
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
    set &L5, sub(op_4005("03_cm"), 10)
    fade_in 1 &"""]

    for nn, _, _ in SHARED_CUTS + BLOCK_CUTS:
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
            f'            play_effect_clip 1, "{nn}_ef", 2 &',
            f'            play_effect_clip 2, "{nn}_ef", 2 &',
            f'            op_3048 "{nn}_cm" &',
        ]
        ev = _cue_events(nn, cut_starts[nn], BLOCK_CUES)
        if nn == "00":
            body += ["            op_3083 L1, 0, 0 &", "            op_3081 0, 0 &"]
            ign_tick = round(T_IGNITE * KF / SPEED)
            ev.append((ign_tick, "op_3077 1 &"))
            ev.append((ign_tick + 2, "move_sprite 0, 128, 162, 16"))
        elif nn == "01":
            body += ["            op_3083 L1, 0, 1 &", "            op_3081 0, 1 &"]
            st_tick = round((T_STOMP - T_CUT1) * KF / SPEED)
            ev.append((st_tick, "op_3077 1 &"))
        elif nn == "02":
            er_tick = round((T_ERUPT - T_CUT2) * KF / SPEED)
            ev.append((er_tick, "op_3077 1 &"))
        elif nn == "03":
            body.append("            set_effect_mode 0, 0 &")
            ev.append((44, "move_sprite 0, -104, 162, 18"))
        extras = _format_at_frames(ev)
        if nn == "03":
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
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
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


def shoot_block_act_script():
    cut_starts = {"00": 0.0, "01_1": T_CUT1, "02_1": T_CUT2}
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(2, 0)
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
    wait_chars_loaded &
    load_ball 0, 0
    load_ball_motion 0
    set_ball_pos 0, 0.0, 0.0, 0.0
    load_effect 0, 0, 4
    set_effect_mode 0, 4
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    play_effect_clip 0, "00", 1
    load_effect 1, 1
    set_effect_pos 1, 0.0, 0.0, 0.0
    load_effect 2, 2
    set_effect_pos 2, 0.0, 0.0, 0.0
    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 360, 135
    show_sprite 0, 1
    op_3087 0, 50, 0
    if eq(op_4119(), 1) {{
        op_3070 "ブロック シュートをパワーダウン"
        load_sprite 1, "mbv_c002"
    }}
    else 1
    if eq(op_4119(), 2) {{
        op_3070 "ブロック 成功"
        load_sprite 1, "mbv_c004"
    }}
    set_sprite_pos 1, 256, 157
    show_sprite 1, 1
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L5
    nameplate_show 1
    setup_end &
    set &L4, sub(op_4005("02_cm_1"), 10)
    fade_in 1 &"""]

    for nn, _, _ in SHARED_CUTS + SB_CUTS:
        base, suf = nn[:2], nn[2:]
        body = [
            f'            play_player_clip L1, 0, "{base}_df_s0{suf}" &',
            f'            play_ball_clip 0, "{base}_bl{suf}" &',
            f'            play_effect_clip 1, "{base}_ef{suf}", 2 &',
            f'            play_effect_clip 2, "{base}_ef{suf}", 2 &',
            f'            op_3048 "{base}_cm{suf}" &',
        ]
        ev = _cue_events(nn, cut_starts[nn], SB_CUES)
        if nn == "00":
            body.append("            op_3081 0, 0 &")
            ign_tick = round(T_IGNITE * KF / SPEED)
            ev.append((ign_tick, "op_3077 1 &"))
            ev.append((ign_tick + 2, "move_sprite 0, 128, 135, 16"))
        elif nn == "01_1":
            body.append("            op_3081 0, 1 &")
            st_tick = round((T_STOMP - T_CUT1) * KF / SPEED)
            ev.append((st_tick, "op_3077 1 &"))
        elif nn == "02_1":
            er_tick = round((T_ERUPT - T_CUT2) * KF / SPEED)
            hit_tick = round((T_SB_HIT - T_CUT2) * KF / SPEED)
            ev.append((er_tick, "op_3077 1 &"))
            ev.append((hit_tick, "op_3077 1 &"))
            ev.append((hit_tick + 4, "move_sprite 1, 48, 157, 10"))
            ev.append((hit_tick + 56, "move_sprite 0, -104, 135, 16"))
            ev.append((hit_tick + 56, "move_sprite 1, -160, 157, 16"))
        extras = _format_at_frames(ev)
        if nn == "02_1":
            extras += "        at_frame L4 {\n            fade_out 1\n        }\n"
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extras + "    }")

    lines.append("""    free_player L1, 0
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
    free_sprite 0
    free_sprite 1
    nameplate_destroy
    if eq(op_4119(), 2) {
        op_4060 L1
    }
    op_304c
}""")
    return "\n".join(lines) + "\n"


def save_scripts():
    store = Store()
    for code, text in ((ACT, block_act_script()), (BLOCK_ACT, shoot_block_act_script())):
        if code in store.codes():
            store.save(code, text)
        else:
            store.create(code, text)


# ---------------------------------------------------------------- Name Banner & List Plate (with B mark)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("ファイア", 143, (4, 70),   (9, 40)),
    ("ピ",       133, (24, 44),  (17, 27)),
    ("ラー",     122, (30, 69),  (18, 37)),
]
BANNER_GAPS = [3, 2]
PLATE_GAPS = [1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols)
                     for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols)
                    for _, src, _, cols in LETTERS]

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c143.png", banner_glyphs, BANNER_GAPS)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c143.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])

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


# ---------------------------------------------------------------- Hissatsu Command Registration

def add_hissatsu(player_arg=None):
    game = GameData()
    commands = game.load_commands()
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[373]  # スーパーしこふみ (solo Fire Block + Shoot Block template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 6,        # Block / Defense
        "element": 3,         # 火 (Fire)
        "tpCost": 29,
        "power": 30,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 2,           # Shoot Block (block move)
        "growthType": 202,    # V2 / V3 growth
        "actCode": ACT,
        "actCodeAlt": BLOCK_ACT,
    })
    commands[SLOT] = entry
    written = game.save_commands(commands)

    if player_arg is not None:
        teach.teach_move(player_arg, SLOT, slot_idx=DEFAULT_SLOT, level=1, min_tp=80)
    return written


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build animation pacs")
    parser.add_argument("--player", type=str, default=None, help="unitNo or player name to teach move to")
    args = parser.parse_args()

    ref_df_joints, bal_pos = build_motion_pacs()
    build_effect_pacs(ref_df_joints, bal_pos)
    if args.dry_run:
        print("animation pacs written")
        return

    written = add_hissatsu(args.player)
    build_name_images()
    art.install_real_ie3_sound_bank(DATA / "sound", SOUND_BANK)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT} / {BLOCK_ACT}; real IE3 SEW {SOUND_BANK} installed; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
