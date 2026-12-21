#!/usr/bin/env python3
"""Generate かえんいっぴつ, a solo Fire shot and Shoot Chain with ファイアはしら brush flames."""

import argparse
import math

import hissatsu_kit as kit
import kaen_ippitsu_art as art
import teach_move as teach
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    basis,
    blend_rotation,
    clamp01,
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
    unit,
)

from actscript.store import Store  # noqa: E402
from effects import nsbma, nsbta  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import api, author, model  # noqa: E402

SLOT = 483
ACT = 109830
CHAIN_ACT = ACT + 9
NAME = "かえんいっぴつ"
DESCRIPTION = "[火/ひ]\u3000ＴＰ３４\u3000[１人/ひとり]\u3000ＳＣ\nシュート[技/わざ]"
DEFAULT_PLAYER = 10     # ごうえんじ (Raimon / Inazuma Japan Fire FW)
DEFAULT_SLOT = 3
SOUND_BANK = "3D_9830"

KF = 30
SPEED = 0.5
EFCT_HEADER = b"EFCT_20070702" + bytes(19)


def k(seconds):
    return round(seconds * KF)


T_PIVOT_SET  = 0.38
T_SPIN_PEAK  = 2.26
T_PLANT_L    = 2.48
T_CUT1       = 2.76

T_LIFTOFF    = 3.04
T_WHIP_START = 4.02
T_CUT2       = 4.28

T_IMPACT     = 4.36
T_HITSTOP    = 4.58
T_CUT3       = 4.76

T_END        = 5.66

NORMAL_CUTS = [
    ("00", 0,         k(T_CUT1)),
    ("01", k(T_CUT1), k(T_CUT2)),
    ("02", k(T_CUT2), k(T_CUT3)),
    ("03", k(T_CUT3), k(T_END)),
]
NORMAL_FRAMES = NORMAL_CUTS[-1][2] + 1

SC_BASE = NORMAL_FRAMES
SC_CUTS = [
    ("00_1", SC_BASE,               SC_BASE + k(T_CUT1)),
    ("01_1", SC_BASE + k(T_CUT1),   SC_BASE + k(T_CUT2)),
]
ALL_BALL_CUTS = NORMAL_CUTS + SC_CUTS
TOTAL_BALL_FRAMES = SC_CUTS[-1][2] + 1

BALL_RADIUS = 2.0
N_GOAL_SLICES = 16
N_BOOT_SLICES = 5


def ball_frame_info(f):
    if f < SC_BASE:
        return False, f / KF
    return True, (f - SC_BASE) / KF


SHOT_P1 = [ 60.0,  76.0, 118.0]  # Launches boldly forward & upward-left from the flaming right boot!
SHOT_P2 = [ 34.0, 134.0, 300.0]  # Taut, athletic, whipping convex rounded arch (blistering speed, zero floatiness)!
SHOT_P3 = [-42.0,  32.0, 432.0]  # Slices cleanly into TOP-RIGHT quadrant of goal (92u BEFORE goal line!)


def make_shot_curve(impact_pos):
    p0 = list(impact_pos)

    def curve(u):
        u = clamp01(u)
        m = 1.0 - u
        return [
            (m ** 3) * p0[i]
            + 3.0 * (m ** 2) * u * SHOT_P1[i]
            + 3.0 * m * (u ** 2) * SHOT_P2[i]
            + (u ** 3) * SHOT_P3[i]
            for i in range(3)
        ]

    def tangent(u):
        u = clamp01(u)
        m = 1.0 - u
        d = [
            3.0 * (m ** 2) * (SHOT_P1[i] - p0[i])
            + 6.0 * m * u * (SHOT_P2[i] - SHOT_P1[i])
            + 3.0 * (u ** 2) * (SHOT_P3[i] - SHOT_P2[i])
            for i in range(3)
        ]
        return unit(d)

    return curve, tangent


def shot_progress(t):
    """Single continuous progress u in [0, 1] from T_HITSTOP (boot) -> T_END (top-right of goal).
    Explosive cannonball eruption in Cut 02 (u=0 -> 0.186 in 0.18s), then crisp 0.8x-paced
    whipping calligraphic arch in Cut 03 (u=0.186 -> 1.00 in 0.90s, ZERO teleport!)."""
    if t <= T_HITSTOP:
        return 0.0
    u_cut3 = 0.186
    if t < T_CUT3:
        return u_cut3 * span(t, T_HITSTOP, T_CUT3)
    s = span(t, T_CUT3, T_END)
    return clamp01(u_cut3 + (1.0 - u_cut3) * (0.85 * s + 0.15 * (s ** 1.35)))


def arc_width(u):
    u = clamp01(u)
    return 15.2 * (0.48 + 0.52 * ease_out(span(u, 0.0, 0.12), 1.6)) * (1.0 - 0.16 * u)


# ---------------------------------------------------------------- Level-5 Mirrored Bakunetsu Screw Loader

_SCREW_CACHE = {}
_MIRROR_SWAP = {
    "arm1L": "arm1R", "arm1R": "arm1L",
    "arm2L": "arm2R", "arm2R": "arm2L",
    "arm3L": "arm3R", "arm3R": "arm3L",
    "leg1L": "leg1R", "leg1R": "leg1L",
    "leg2L": "leg2R", "leg2R": "leg2L",
    "leg3L": "leg3R", "leg3R": "leg3L",
    "hailL": "hairR", "hairR": "hailL",
}


def _mirror_rot(m):
    return [
         m[0], -m[1], -m[2],
        -m[3],  m[4],  m[5],
        -m[6],  m[7],  m[8],
    ]


def _load_screw(body_type):
    if body_type not in _SCREW_CACHE:
        _SCREW_CACHE[body_type] = api.motion_json(
            f"model/char/pcm/pcm104220{body_type:02d}.pac/02.nsbca"
        )["anims"][0]
    return _SCREW_CACHE[body_type]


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


def screw_frame_at(t):
    """Map timeline t -> mirrored Bakunetsu Screw (pcm104220) frame:
      - T_LIFTOFF -> T_WHIP_START (0.94s): explosive climb into poised mid-air anticipation coil (f=55 -> 61.5)
      - T_WHIP_START -> T_IMPACT  (0.30s): LIGHTNING-FAST side-of-leg whip smash! (f=61.5 -> 65.5)
      - T_IMPACT -> T_HITSTOP     (0.52s): CRUSHING sakuga impact hit-stop drive! (f=65.5 -> 74.0)
      - T_HITSTOP -> T_CUT3+0.15  (0.51s): violent snap cross-body follow-through! (f=74.0 -> 82.0)
    """
    if t < T_WHIP_START:
        u = ease_out(span(t, T_LIFTOFF, T_WHIP_START), 1.4)
        return lerp(55.0, 61.5, u)
    if t < T_IMPACT:
        # Sharp whip acceleration (ease_in 1.9 so the final snap into the ball feels lightning-fast!)
        u = ease_in(span(t, T_WHIP_START, T_IMPACT), 1.9)
        return lerp(61.5, 65.5, u)
    if t < T_HITSTOP:
        u = span(t, T_IMPACT, T_HITSTOP)
        return lerp(65.5, 74.0, u)
    u = ease_out(span(t, T_HITSTOP, T_CUT3 + 0.06), 1.4)
    return lerp(74.0, 82.0, u)


# ---------------------------------------------------------------- Player Skeleton & Grounded Biomechanics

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
        "scale": leg / 8.83,
        "hip_x": abs(t["leg1L"][0]),
    }


def _interp_pose(p0, p1, u):
    keys = set(p0.keys()) | set(p1.keys())
    return {nm: lerp3(p0.get(nm, [0.0, 0.0, 0.0]), p1.get(nm, [0.0, 0.0, 0.0]), u) for nm in keys}


POSE_READY = {
    "waist": [10.0, -12.0, 0.0],
    "chest": [6.0, 12.0, 0.0],
    "head":  [-10.0, 0.0, 0.0],
    "arm1L": [-10.0, 18.0, -56.0],
    "arm2L": [0.0, -48.0, 0.0],
    "arm1R": [-10.0, -18.0, 56.0],
    "arm2R": [0.0, 48.0, 0.0],
}

POSE_SPIN_START = {
    "waist": [2.0, -6.0, 0.0],
    "chest": [1.0,  8.0, 0.0],
    "head":  [-2.0, -2.0, 0.0],
    # Figure-skating one-foot spin entry: wide open arms & free left leg out to gather angular momentum!
    "leg1L": [-28.0, 20.0, 26.0],
    "leg2L": [52.0, 0.0, 0.0],
    "leg3L": [28.0, 0.0, 0.0],
    "arm1L": [0.0, -18.0, -14.0],
    "arm2L": [0.0, -26.0, 0.0],
    "arm1R": [0.0,  18.0,  14.0],
    "arm2R": [0.0,  26.0, 0.0],
}

POSE_SPIN_FAST = {
    "waist": [1.0, 0.0, 0.0],
    "chest": [1.0, 0.0, 0.0],
    "head":  [-2.0, 0.0, 0.0],
    # Classic figure-skater one-foot spin tuck: tall straight standing right leg, left leg in neat passe
    # right beside standing shin, arms drawn horizontally across chest for maximum angular velocity!
    "leg1L": [-66.0, 32.0, -14.0],
    "leg2L": [108.0, 0.0, 0.0],
    "leg3L": [42.0, 0.0, 0.0],
    "arm1L": [0.0, -56.0, -10.0],
    "arm2L": [0.0, -108.0, 0.0],
    "arm1R": [0.0,  56.0,  16.0],
    "arm2R": [0.0,  108.0, 0.0],
}

POSE_PLANT_CROUCH = {
    "waist": [26.0, 16.0, 6.0],
    "chest": [14.0, -14.0, -4.0],
    "head":  [-26.0, 2.0, 0.0],
    "leg1R": [34.0, -8.0, -20.0],
    "leg2R": [70.0, 0.0, 0.0],
    "leg3R": [22.0, 0.0, 0.0],
    "arm1L": [-22.0, 26.0, -46.0],
    "arm2L": [0.0, -60.0, 0.0],
    "arm1R": [-18.0, -32.0, 42.0],
    "arm2R": [0.0, 56.0, 0.0],
}

POSE_LAND_RECOVER = {
    "waist": [16.0, -8.0, 0.0],
    "chest": [8.0, 8.0, 0.0],
    "head":  [-14.0, 0.0, 0.0],
    "arm1L": [-14.0, 16.0, -52.0],
    "arm2L": [0.0, -46.0, 0.0],
    "arm1R": [-14.0, -16.0, 52.0],
    "arm2R": [0.0, 46.0, 0.0],
}


def player_spin_yaw(t):
    """Deliberate start -> relentlessly accelerating 7.5-revolution (2700 deg -> snaps to 2880 deg = 8*360 = +Z!)
    whirlwind pivot spin on the ball of the flame-wrapped right foot!"""
    if t < T_PIVOT_SET:
        u = ease_in(span(t, 0.0, T_PIVOT_SET), 1.8)
        return lerp(0.0, 75.0, u)
    if t < T_SPIN_PEAK:
        u = span(t, T_PIVOT_SET, T_SPIN_PEAK)
        u_acc = 0.12 * u + 0.88 * (u ** 1.75)
        return lerp(75.0, 2720.0, u_acc)
    if t < T_PLANT_L:
        u = ease_out(span(t, T_SPIN_PEAK, T_PLANT_L), 2.1)
        return lerp(2720.0, 2880.0, u)
    return 2880.0


def player_leap_y(t):
    """Explosive upward push-off off unwrapped left leg -> poised apex into whip smash -> immediate drop!"""
    if t < T_LIFTOFF:
        return 0.0
    if t < T_WHIP_START:
        u = span(t, T_LIFTOFF, T_WHIP_START)
        return 30.0 * ease_out(u, 3.0)
    if t < T_HITSTOP:
        return 30.0
    if t < T_CUT3:
        u = span(t, T_HITSTOP, T_CUT3)
        return 30.0 - 5.0 * ease_in(u, 1.8)
    u = span(t, T_CUT3, T_CUT3 + 0.55)
    return lerp(25.0, 0.0, ease_in(u, 1.8))


def build_attacker_joints(body_nodes, body_type=0):
    rig = body_rig(body_nodes)
    leg = rig["leg"]
    base_wy = rig["waist_y"]
    ankle_y = rig["ankle_y"]
    hip_x = rig["hip_x"]

    screw_joints = _load_screw(body_type)["joints"]
    name_to_idx = {n["name"]: i for i, n in enumerate(body_nodes)}
    screw_ref_w = screw_joints[2]["t"][66]

    def wy_drop(drop_frac):
        return base_wy - drop_frac * leg

    fr_pivot = [0.0, ankle_y + 0.62, 0.0]
    fl_ready = [hip_x * 1.15, ankle_y, -0.06 * leg]
    fr_ready = [-hip_x * 1.15, ankle_y, 0.04 * leg]
    fl_plant = [hip_x * 1.32, ankle_y, 0.14 * leg]

    joints = {
        n["name"]: {"t": [list(n["t"]) for _ in range(NORMAL_FRAMES)],
                    "r": [n["r"]] * NORMAL_FRAMES}
        for n in body_nodes
    }

    def snap_ik_leg(side, wx, drop_f, wz, pose_dict, target, foot_rot):
        tmp = {n["name"]: {"t": [list(n["t"])], "r": [n["r"]]} for n in body_nodes}
        tmp["waist"]["t"][0] = [wx, wy_drop(drop_f), wz]
        for nm, ang in pose_dict.items():
            if nm in tmp:
                tmp[nm]["r"][0] = author.euler(ang)
        kit.place_foot(tmp, side, 0, target, 1.0, foot_rot)
        return {nm: tmp[nm]["r"][0] for nm in (f"leg1{side}", f"leg2{side}", f"leg3{side}")}

    r_pivot_rots = snap_ik_leg(
        "R", 0.94 * hip_x, -0.035, 0.0, POSE_SPIN_FAST,
        fr_pivot, author.euler([24.0, 0.0, 0.0]),
    )
    liftoff_snap = None
    cut3_snap = None

    for f in range(NORMAL_FRAMES):
        t = f / KF
        ryaw = player_spin_yaw(t)
        ly = player_leap_y(t)

        # ---- Cut 01 (airborne) & Cut 02: REAL Level-5 Mirrored Bakunetsu Screw Side-of-Leg Smash! ----
        if T_LIFTOFF <= t < T_CUT3:
            if liftoff_snap is None:
                pf = max(0, f - 1)
                liftoff_snap = {
                    "waist_t": list(joints["waist"]["t"][pf]),
                    "rots": {n["name"]: joints[n["name"]]["r"][pf] for n in body_nodes},
                }
            sf = screw_frame_at(t)
            u_bl = ease_out(span(t, T_LIFTOFF, T_LIFTOFF + 0.26), 1.6)
            joints["root"]["t"][f] = [0.0, ly, 4.0 * ease_out(span(t, T_LIFTOFF, T_IMPACT), 2.2)]
            joints["root"]["r"][f] = IDENTITY
            for n in body_nodes:
                nm = n["name"]
                if nm == "root":
                    continue
                src_nm = _MIRROR_SWAP.get(nm, nm)
                si = name_to_idx[src_nm]
                if nm == "waist":
                    wt_raw = _sample_channel(screw_joints[2].get("t"), sf, n["t"], is_rot=False)
                    screw_wt = [
                        -(wt_raw[0] - screw_ref_w[0]),
                        base_wy + (wt_raw[1] - screw_ref_w[1]),
                        wt_raw[2] - screw_ref_w[2],
                    ]
                    joints["waist"]["t"][f] = lerp3(liftoff_snap["waist_t"], screw_wt, u_bl)
                vr_raw = _sample_channel(screw_joints[si].get("r"), sf, n["r"], is_rot=True)
                vr = _mirror_rot(vr_raw)
                joints[nm]["r"][f] = blend_rotation(liftoff_snap["rots"][nm], vr, u_bl) if u_bl < 1.0 else vr
            continue

        # ---- Cut 03: Clean continuous landing recovery on turf (zero teleport!) ----
        if t >= T_CUT3:
            if cut3_snap is None:
                pf = max(0, f - 1)
                cut3_snap = {
                    "root_t": list(joints["root"]["t"][pf]),
                    "waist_t": list(joints["waist"]["t"][pf]),
                    "rots": {n["name"]: joints[n["name"]]["r"][pf] for n in body_nodes},
                }
            u = smooth(span(t, T_CUT3, T_CUT3 + 0.75))
            joints["root"]["t"][f] = lerp3(cut3_snap["root_t"], [0.0, 0.0, 0.0], u)
            joints["root"]["r"][f] = IDENTITY
            joints["waist"]["t"][f] = lerp3(cut3_snap["waist_t"], [0.0, wy_drop(0.12), 0.0], u)
            for n in body_nodes:
                nm = n["name"]
                if nm == "root":
                    continue
                tgt = author.euler(POSE_LAND_RECOVER[nm]) if nm in POSE_LAND_RECOVER else n["r"]
                joints[nm]["r"][f] = blend_rotation(cut3_snap["rots"][nm], tgt, u)
            continue

        # ---- Cut 00 & Cut 01 Push-Off: Deliberate Shift -> Blistering Ball-of-Foot Spin -> Left Plant -> Push-Off! ----
        wx = 0.0
        wz = 0.0
        drop = 0.10
        ik_l = None
        ik_r = None
        foot_l = kit.yaw(8.0)
        foot_r = author.euler([24.0, 0.0, 0.0])
        blend_l_fk = None
        blend_r_fk = None

        if t < T_PIVOT_SET:
            u = smooth(span(t, 0.0, T_PIVOT_SET))
            pose = _interp_pose(POSE_READY, POSE_SPIN_START, u)
            wx = lerp(0.0, 0.90 * hip_x, u)
            drop = lerp(0.10, -0.02, u)
            ik_r = lerp3(fr_ready, fr_pivot, u)
            foot_r = author.euler([lerp(0.0, 24.0, u), 0.0, 0.0])
            if u < 0.45:
                ul = u / 0.45
                ik_l = [fl_ready[0], ankle_y + 0.12 * leg * ease_in(ul, 1.8), fl_ready[2]]
                foot_l = author.euler([lerp(0.0, 18.0, ul), 8.0, 0.0])
            else:
                blend_l_fk = (span(u, 0.45, 1.0), POSE_SPIN_START)

        elif t < T_SPIN_PEAK:
            # Natural figure-skating one-foot spin: open entry (0.38->0.88s) -> smooth limb pull-in
            # across chest + passe leg (0.88->1.52s) -> razor-centered high-RPM spin (1.52->2.26s)!
            u_pull = smooth(span(t, T_PIVOT_SET + 0.46, T_PIVOT_SET + 1.18))
            pose = _interp_pose(POSE_SPIN_START, POSE_SPIN_FAST, u_pull)
            wx = lerp(0.90 * hip_x, 0.94 * hip_x, u_pull)
            drop = lerp(-0.02, -0.035, u_pull)
            ik_r = fr_pivot
            foot_r = author.euler([24.0, 0.0, 0.0])

        elif t < T_PLANT_L:
            u = smooth(span(t, T_SPIN_PEAK, T_PLANT_L))
            pose = _interp_pose(POSE_SPIN_FAST, POSE_PLANT_CROUCH, u * 0.55)
            wx = lerp(0.94 * hip_x, 0.62 * hip_x, u)
            wz = lerp(0.0, 0.04 * leg, u)
            drop = lerp(-0.035, 0.24, u)
            ik_r = fr_pivot
            foot_r = author.euler([lerp(24.0, 14.0, u), 0.0, 0.0])
            if u >= 0.38:
                ul = smooth(span(u, 0.38, 1.0))
                ik_l = [fl_plant[0], lerp(ankle_y + 0.30 * leg, ankle_y, ul), fl_plant[2]]
                foot_l = author.euler([lerp(22.0, 0.0, ul), 8.0, 0.0])

        elif t < T_CUT1:
            u = ease_in(span(t, T_PLANT_L, T_CUT1), 1.45)
            pose = _interp_pose(
                _interp_pose(POSE_SPIN_FAST, POSE_PLANT_CROUCH, 0.55),
                POSE_PLANT_CROUCH,
                u,
            )
            wx = lerp(0.62 * hip_x, 0.72 * hip_x, u)
            wz = lerp(0.04 * leg, 0.08 * leg, u)
            drop = lerp(0.24, 0.40, u)
            ik_l = fl_plant
            foot_l = kit.yaw(8.0)
            blend_r_fk = (u, POSE_PLANT_CROUCH)

        else:
            # T_CUT1 -> T_LIFTOFF (0.26s): EXPLOSIVE PUSH-OFF off the floor with the unwrapped LEFT leg!
            u = ease_in(span(t, T_CUT1, T_LIFTOFF), 1.65)
            pose = {nm: list(v) for nm, v in POSE_PLANT_CROUCH.items()}
            pose["waist"][0] = lerp(26.0, -6.0, u)
            pose["waist"][2] = lerp(6.0, -28.0, u)
            pose["leg1R"][0] = lerp(34.0, 56.0, u)
            wx = lerp(0.72 * hip_x, 0.30 * hip_x, u)
            wz = lerp(0.08 * leg, 0.02 * leg, u)
            drop = lerp(0.40, 0.02, u)
            ik_l = [fl_plant[0], ankle_y + 0.72 * ease_in(u, 1.8), fl_plant[2]]
            foot_l = author.euler([lerp(0.0, 30.0, u), 8.0, 0.0])

        wind = 1.5 * smooth(span(t, T_PIVOT_SET, T_SPIN_PEAK)) * (1.0 - smooth(span(t, T_SPIN_PEAK, T_PLANT_L)))
        flut = math.sin(t * 42.0) * 14.0 * clamp01(wind)
        pose["hailL"] = [18.0 * wind + flut, 0.0, 14.0 * wind]
        pose["hairR"] = [18.0 * wind - flut, 0.0, -14.0 * wind]
        pose["hair_buck"] = [26.0 * wind + flut, 0.0, 0.0]
        pose["mant1"] = [28.0 * wind + flut * 0.7, 0.0, 0.0]
        pose["mant2"] = [22.0 * wind - flut * 0.7, 0.0, 0.0]

        joints["root"]["t"][f] = [0.0, 0.0, 0.0]
        joints["root"]["r"][f] = kit.yaw(ryaw)
        joints["waist"]["t"][f] = [wx, wy_drop(drop), wz]
        for nm, ang in pose.items():
            if nm in joints:
                joints[nm]["r"][f] = author.euler(ang)

        if ik_r is not None:
            kit.place_foot(joints, "R", f, ik_r, 1.0, foot_r)
        elif blend_r_fk is not None:
            ub, target_pose = blend_r_fk
            for nm in ("leg1R", "leg2R", "leg3R"):
                joints[nm]["r"][f] = blend_rotation(r_pivot_rots[nm], author.euler(target_pose[nm]), ub)

        if ik_l is not None:
            kit.place_foot(joints, "L", f, ik_l, 1.0, foot_l)
        elif blend_l_fk is not None:
            ub, target_pose = blend_l_fk
            tmp_l = snap_ik_leg("L", wx, drop, wz, POSE_READY, fl_ready, kit.yaw(8.0))
            for nm in ("leg1L", "leg2L", "leg3L"):
                joints[nm]["r"][f] = blend_rotation(tmp_l[nm], author.euler(target_pose[nm]), ub)

    return joints


def right_ankle_world(joints, f):
    return kit.world_point(joints, ["leg3R", "leg2R", "leg1R", "waist", "root"], f, [0.0, 0.0, 0.0])


def right_knee_world(joints, f):
    return kit.world_point(joints, ["leg2R", "leg1R", "waist", "root"], f, [0.0, 0.0, 0.0])


def right_instep_world(joints, f):
    return kit.world_point(joints, ["leg3R", "leg2R", "leg1R", "waist", "root"], f, [0.0, -0.55, 1.65])


def right_leg_basis(joints, f):
    ankle = right_ankle_world(joints, f)
    knee = right_knee_world(joints, f)
    y_ax = unit(sub3(knee, ankle))
    ref = [0.0, 0.0, 1.0] if abs(y_ax[2]) < 0.9 else [1.0, 0.0, 0.0]
    x_ax = unit(cross(y_ax, ref))
    z_ax = cross(x_ax, y_ax)
    return ankle, basis(x_ax, y_ax, z_ax)


def make_boot_arc_sampler(ref_joints):
    f0 = k(T_WHIP_START - 0.04)
    f1 = k(T_IMPACT)
    pts = [right_instep_world(ref_joints, f) for f in range(f0, f1 + 1)]
    n = max(1, len(pts) - 1)

    def sampler(u):
        u = clamp01(u)
        pos = u * n
        i0 = min(n - 1, int(math.floor(pos)))
        frac = pos - i0
        return lerp3(pts[i0], pts[i0 + 1], frac)

    return sampler


# ---------------------------------------------------------------- Ball Choreography (ZERO TELEPORT!)

def compute_impact_geometry(ref_joints):
    """Anchor IMPACT_POS flush against the side of the flaming right boot at T_IMPACT,
    and set initial launch_dir directly to the tangent of the unified Bezier shot curve!"""
    fi = k(T_IMPACT)
    boot_p = right_instep_world(ref_joints, fi)
    # Initial tangent direction toward SHOT_P1 (drives boldly outward-left +X and forward +Z!)
    init_dir = unit(sub3(SHOT_P1, boot_p))
    impact_pos = add3(boot_p, scale3(init_dir, BALL_RADIUS * 0.72))
    shot_curve, shot_tangent = make_shot_curve(impact_pos)
    launch_dir = shot_tangent(0.0)
    return impact_pos, launch_dir, boot_p, shot_curve, shot_tangent


def build_ball_tracks(ref_joints, impact_pos, launch_dir, shot_curve, shot_tangent):
    """Build 100% CONTINUOUS ball00000001 tracks (ZERO teleports anywhere!):
      - Cut 00 -> Cut 01: Rising whirlwind orbit around the spinning player (Normal) or far-midfield
        incoming chained shot curving into the vortex (Shoot Chain), arriving dead-center at `impact_pos`.
      - Cut 02 Hit-Stop (T_IMPACT -> T_HITSTOP): Locked flush against the driving right boot while squashing.
      - Cut 02 Launch + Cut 03 Arc (T_HITSTOP -> T_END): ONE SINGLE CONTINUOUS BEZIER CURVE `shot_curve(u)`
        from u = 0.0 (boot!) -> u = 1.0 (top-right quadrant of goal, 112u before goal line) — ZERO teleport!
    """
    waist_t, waist_r, waist_s = [], [], []
    add_t, add_s = [], []

    # Cut 00: Rapid 4.0-rev rising whirlwind orbit finishing right in front-right at T_CUT1 (100% in-frame!),
    # Cut 01: Snappy visible upward loft right in front-right of the leaping kicker straight into `impact_pos`
    # (NEVER ducking off-screen or behind his legs!).
    exit_pos = [-12.5, 16.0, 10.0]
    exit_r = math.hypot(exit_pos[0], exit_pos[2])
    exit_ang = math.atan2(exit_pos[2], exit_pos[0])
    start_ang = exit_ang - math.radians(1440.0)  # 4.0 blistering whirlwind revolutions during Cut 00!

    def normal_orbit_pos(t):
        if t < 0.22:
            r = 14.5
            ang = start_ang
            return [r * math.cos(ang), BALL_RADIUS + 0.3, r * math.sin(ang)]
        if t < T_CUT1:
            u = span(t, 0.22, T_CUT1)
            u_ang = 0.14 * u + 0.86 * (u ** 1.48)
            ang = lerp(start_ang, exit_ang, u_ang)
            r = lerp(14.6, exit_r, smooth(u))
            y_u = 0.12 * u + 0.88 * (u ** 1.50)
            return [r * math.cos(ang), lerp(BALL_RADIUS + 0.3, exit_pos[1], y_u), r * math.sin(ang)]
        # Cut 01 (T_CUT1 -> T_IMPACT): Clean visible rising loft right in front-right into exact strike pocket!
        u = span(t, T_CUT1, T_IMPACT)
        p0 = exit_pos
        p1 = [-14.0, 32.0, 12.0]
        p2 = [impact_pos[0] - 3.0, impact_pos[1] - 3.0, impact_pos[2] + 2.5]
        p3 = list(impact_pos)
        u_e = ease_out(u, 1.35)
        m = 1.0 - u_e
        return [
            (m ** 3) * p0[i] + 3.0 * (m ** 2) * u_e * p1[i] + 3.0 * m * (u_e ** 2) * p2[i] + (u_e ** 3) * p3[i]
            for i in range(3)
        ]

    def chain_in_pos(t):
        orbit_p = normal_orbit_pos(t)
        t_merge = T_CUT1
        if t >= t_merge:
            return orbit_p
        u = span(t, 0.0, t_merge)
        entry_p = normal_orbit_pos(t_merge)
        p0 = [-96.0, 22.0, -110.0]
        p1 = [-48.0, 20.0, -48.0]
        p2 = [entry_p[0] - 14.0, entry_p[1] - 4.0, entry_p[2] - 20.0]
        m = 1.0 - u
        bez = [
            (m ** 3) * p0[i] + 3 * (m ** 2) * u * p1[i] + 3 * m * (u ** 2) * p2[i] + (u ** 3) * entry_p[i]
            for i in range(3)
        ]
        ub = smooth(span(u, 0.72, 1.0))
        return lerp3(bez, orbit_p, ub)

    spin_ang = 0.0
    for f in range(TOTAL_BALL_FRAMES):
        is_sc, t = ball_frame_info(f)
        pf = min(NORMAL_FRAMES - 1, f if not is_sc else (f - SC_BASE))
        at = [0.0, 0.0, 0.0]
        asc = [1.0, 1.0, 1.0]
        wsc = [1.0, 1.0, 1.0]

        if t < T_IMPACT:
            pos = chain_in_pos(t) if is_sc else normal_orbit_pos(t)
            spin_spd = 42.0 + 76.0 * smooth(span(t, 0.24, T_IMPACT))
            spin_ang = (spin_ang + spin_spd) % 360.0
            rot = author.euler([spin_ang, (spin_ang * 0.7) % 360.0, 0.0])
            if is_sc and t < T_CUT1:
                p_next = chain_in_pos(min(T_IMPACT, t + 0.04))
                vel = unit(sub3(p_next, pos))
                rot = kit.aim(vel)
                wsc = [0.94, 0.94, lerp(1.65, 1.0, smooth(span(t, 1.6, T_CUT1)))]

        elif t < T_HITSTOP:
            # Crushing sakuga hit-stop: ball locked flush against the flaming side of the right boot!
            u = span(t, T_IMPACT, T_HITSTOP)
            boot_now = right_instep_world(ref_joints, pf)
            vib = 0.38 * math.sin((t - T_IMPACT) * 145.0)
            # Smoothly converges to exact `impact_pos` right as T_HITSTOP fires so u=0.0 is 100% continuous!
            p_boot = add3(boot_now, scale3(launch_dir, BALL_RADIUS * 0.72))
            p_lock = lerp3(p_boot, impact_pos, smooth(span(u, 0.70, 1.0)))
            pos = add3(p_lock, [vib * 0.35 * (1.0 - u), vib * 0.30 * (1.0 - u), 0.0])
            rot = kit.aim(launch_dir)
            sq = 0.44 + 0.06 * math.sin(u * math.pi * 4.0)
            wsc = [1.46, 1.46, 1.0]
            at = [0.0, 0.0, -0.8]
            asc = [1.20, 1.20, sq]

        else:
            # UNIFIED ZERO-TELEPORT EXPLOSIVE FLIGHT (0.18s violent eruption -> 0.76s blistering whipping arch!)
            u_s = shot_progress(t)
            pos = shot_curve(u_s)
            tang = shot_tangent(u_s)
            rot = kit.aim(tang)
            u_str = ease_out(span(t, T_HITSTOP, T_HITSTOP + 0.05), 2.4)
            # Instant bullet-streak stretch + anime distance boost so the speeding ball hits like a cannonball!
            d_boost = lerp(1.0, 1.58, smooth(span(u_s, 0.16, 1.0)))
            wsc = [lerp(1.10, 1.24, u_str) * d_boost,
                   lerp(1.10, 1.24, u_str) * d_boost,
                   lerp(1.60, 2.75, u_str) * d_boost]

        waist_t.append(pos)
        waist_r.append(rot)
        waist_s.append(wsc)
        add_t.append(at)
        add_s.append(asc)

    return waist_t, waist_r, waist_s, add_t, add_s


# ---------------------------------------------------------------- Cinematic Sakuga Camera & Roll

def make_camera(impact_pos, shot_curve):
    def camera_at(f):
        t = f / KF

        # Cut 00 (2.60s): Dynamic low-to-medium hero orbit around the accelerating ball-of-foot spin,
        # pushing in sharply on the grounded unwrapped left-foot plant & spring crouch!
        if t < T_CUT1:
            if t < T_SPIN_PEAK:
                u = smooth(span(t, 0.0, T_SPIN_PEAK))
                ang = lerp(math.radians(-38.0), math.radians(36.0), u)
                rad = lerp(47.0, 37.0, u)
                eye = [rad * math.sin(ang), lerp(14.5, 11.2, u), rad * math.cos(ang)]
                look = [0.0, lerp(11.0, 12.2, u), 0.0]
            else:
                u = ease_in(span(t, T_SPIN_PEAK, T_CUT1), 1.6)
                eye = lerp3([21.7, 11.2, 29.9], [26.0, 8.8, 28.0], u)
                look = lerp3([0.0, 12.2, 0.0], [0.0, 10.5, 1.0], u)
            eye = add3(eye, shake(t, T_PIVOT_SET, 0.9, decay=0.16, length=0.26))
            return eye, look

        # Cut 01 (0.68s): Explosive upward whip-track on the left-leg push-off -> athletic rising Bakunetsu
        # Screw coil (keeping BOTH kicker & ball 100% inside the frame from frame 0, ZERO hovering!)
        if t < T_CUT2:
            if t < T_WHIP_START:
                u = ease_out(span(t, T_CUT1, T_WHIP_START), 2.0)
                eye = lerp3([-36.0, 14.0, 36.0], [-32.0, 40.0, 44.0], u)
                look = lerp3([-2.0, 14.0, 3.0], [-2.0, 44.0, 6.0], u)
            else:
                u = ease_in(span(t, T_WHIP_START, T_CUT2), 1.6)
                eye = lerp3([-32.0, 40.0, 44.0], [-28.0, 45.0, 38.0], u)
                look = lerp3([-2.0, 44.0, 6.0], [impact_pos[0] + 2.0, impact_pos[1] - 1.5, impact_pos[2] - 2.0], u)
            eye = add3(eye, shake(t, T_LIFTOFF, 1.3, decay=0.10, length=0.18))
            return eye, look

        # Cut 02 (0.52s): Tight bone-crushing hit-stop on the -X side, then camera holds near kicker with
        # violent launch recoil shake so the ball & flame stroke BLOW PAST SCREEN-RIGHT at rocket speed!
        if t < T_CUT3:
            if t < T_HITSTOP:
                u = ease_out(span(t, T_CUT2, T_HITSTOP), 1.6)
                eye = lerp3([impact_pos[0] - 28.0, impact_pos[1] - 1.0, impact_pos[2] + 5.0],
                            [impact_pos[0] - 32.0, impact_pos[1] + 0.5, impact_pos[2] + 3.0], u)
                look = [impact_pos[0] + 3.5, impact_pos[1] - 3.0, impact_pos[2] + 3.5]
            else:
                u = ease_out(span(t, T_HITSTOP, T_CUT3), 1.4)
                bp_now = shot_curve(shot_progress(t))
                eye = lerp3([impact_pos[0] - 32.0, impact_pos[1] + 0.5, impact_pos[2] + 3.0],
                            [impact_pos[0] - 35.0, impact_pos[1] + 1.5, impact_pos[2] - 1.0], u)
                look = lerp3([impact_pos[0] + 3.5, impact_pos[1] - 3.0, impact_pos[2] + 3.5], bp_now, u * 0.12)
            eye = add3(eye, shake(t, T_IMPACT, 4.2, decay=0.14, length=0.28))
            eye = add3(eye, shake(t, T_HITSTOP, 4.6, decay=0.08, length=0.18))
            return eye, look

        # Cut 03 (0.76s): Blistering match-on-action wide stadium view on the SAME -X side!
        # Ball rips in from screen-left moving LEFT-TO-RIGHT & UPWARD, whips across a taut, rounded
        # calligraphic arch at full cannonball velocity, and slams toward TOP-RIGHT of goal!
        u = span(t, T_CUT3, T_END)
        u_ease = ease_out(u, 1.15)
        eye = lerp3([-76.0, 58.0, -74.0], [-64.0, 51.0, -34.0], u_ease)
        look = lerp3([-10.0, 50.0, 440.0], [-18.0, 41.0, 470.0], u_ease)
        eye = add3(eye, shake(t, T_CUT3, 1.6, decay=0.09, length=0.18))
        return eye, look

    def camera_roll(f):
        t = f / KF
        if t < T_CUT1:
            return lerp(-4.0, 5.0, smooth(span(t, 0.0, T_CUT1)))
        if t < T_CUT2:
            return lerp(7.0, -8.0, smooth(span(t, T_CUT1, T_CUT2)))
        if t < T_CUT3:
            if t < T_HITSTOP:
                return lerp(-12.0, -9.0, span(t, T_CUT2, T_HITSTOP))
            return lerp(-9.0, -4.0, ease_out(span(t, T_HITSTOP, T_CUT3), 2.0))
        return lerp(-2.0, 0.0, smooth(span(t, T_CUT3, T_END)))

    return camera_at, camera_roll


# ---------------------------------------------------------------- Build Motion, Camera & Ball Pacs

def build_motion_pacs():
    nodes_m = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    ref_joints = build_attacker_joints(nodes_m, body_type=0)
    impact_pos, launch_dir, _, shot_curve, shot_tangent = compute_impact_geometry(ref_joints)

    cmr_nsbmd = (DATA / "model" / "pac" / "cmr" / "cmr10002000.pac" / "00.nsbmd").read_bytes()
    cmr_nodes = kit.node_list("model/pac/cmr/cmr10002000.pac/00.nsbmd")
    camera_at, camera_roll = make_camera(impact_pos, shot_curve)
    cmr_nsbca = kit.camera_nsbca(cmr_nodes, NORMAL_CUTS, camera_at, camera_roll)
    cmr_clips = [(f"{nn}_cm", s, e) for nn, s, e in NORMAL_CUTS]
    cmr_name = f"cmr{ACT * 100}.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "cmr" / cmr_name,
        [("00.nsbmd", cmr_nsbmd), ("01.nsbca", cmr_nsbca), ("02.ctb", kit.clip_table(cmr_clips, SPEED))],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_name}])

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    bal_t, bal_r, bal_s, add_t, add_s = build_ball_tracks(ref_joints, impact_pos, launch_dir, shot_curve, shot_tangent)
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": bal_t, "r": bal_r, "s": bal_s})
        elif node["name"] == "add":
            ball_joints.append({"t": add_t, "r": [node["r"]] * TOTAL_BALL_FRAMES, "s": add_s})
        else:
            ball_joints.append({"t": [node["t"]] * TOTAL_BALL_FRAMES, "r": [node["r"]] * TOTAL_BALL_FRAMES})
    bal_nsbca = author.build_nsbca("bal", TOTAL_BALL_FRAMES, ball_joints)
    bal_clips = [(f"{nn[:2]}_bl{nn[2:]}", s, e) for nn, s, e in ALL_BALL_CUTS]
    bal_name = f"bal{ACT}01.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "bal_pac" / bal_name,
        [("00.bin", b""), ("01.ctb", kit.clip_table(bal_clips, SPEED)), ("02.nsbca", bal_nsbca),
         ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_name}])

    pcm_entries = []
    for bt in range(3):
        nodes = nodes_m if bt == 0 else kit.node_list(f"model/char/pbb/pbb00{bt:02}00.nsbmd")
        at_j = ref_joints if bt == 0 else build_attacker_joints(nodes, body_type=bt)
        combined = [{"t": at_j[n["name"]]["t"], "r": at_j[n["name"]]["r"]} for n in nodes]
        pcm_nsbca = author.build_nsbca("pcm", NORMAL_FRAMES, combined)
        clips = [(f"{nn}_at_s0", s, e) for nn, s, e in NORMAL_CUTS]
        pname = f"pcm{ACT}{bt:02d}.pac"
        kit.write_pac(
            DATA / "model" / "char" / "pcm" / pname,
            [("00.bin", b""), ("01.ctb", kit.clip_table(clips, SPEED)), ("02.nsbca", pcm_nsbca),
             ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
        )
        pcm_entries.append({"code": ACT * 100 + bt, "file": pname})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", pcm_entries)

    return ref_joints, impact_pos, launch_dir, shot_curve, bal_t, camera_at


# ---------------------------------------------------------------- 3D Effect Animation Builder

class Track:
    def __init__(self, name, nframes, max_alpha=31, scroll_u=0.0, scroll_v=0.0):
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
        self.t[f] = list(pos)
        self.r[f] = rot
        self.s[f] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        self.a[f] = self.max_alpha if alpha is None else max(0, min(self.max_alpha, round(alpha)))
        self.vis[f] = True

    def finalize(self):
        """Eliminate ALL half-frame NSBCA teleports on appear/disappear at SPEED=0.5!
        Every hidden frame inherits the translation & rotation of its nearest visible frame
        (while scale=[0,0,0] and alpha=0 keep it invisible), so NO effect EVER flies in from
        underground (y=-500) or snaps orientation mid-cut!"""
        n = len(self.vis)
        vis_idx = [i for i, v in enumerate(self.vis) if v]
        if not vis_idx:
            return
        # Forward-fill after each visible frame, and back-fill before the first visible frame
        last = vis_idx[0]
        for i in range(n):
            if self.vis[i]:
                last = i
            else:
                # Pick whichever visible frame is closer (previous or next) so appear & disappear stay locked in place!
                nxt = next((j for j in vis_idx if j > i), last)
                ref = nxt if (i < vis_idx[0] or (nxt - i) < (i - last)) else last
                self.t[i] = list(self.t[ref])
                self.r[i] = self.r[ref]


def write_effect_pac(slot_num, model_name, nsbmd_bytes, tracks, cuts, nframes):
    dec = model.decode(nsbmd_bytes)
    node_names = [n["name"] for n in dec["models"][0]["nodes"][1:]]
    for tr in tracks:
        tr.finalize()
    by_name = {tr.name: tr for tr in tracks}
    ordered = [by_name[nm] for nm in node_names]

    joints = [{"t": [[0.0, 0.0, 0.0]] * nframes, "r": [IDENTITY] * nframes, "s": [[1.0, 1.0, 1.0]] * nframes}]
    joints += [{"t": tr.t, "r": tr.r, "s": tr.s} for tr in ordered]
    nsbca_bytes = author.build_nsbca(model_name, nframes, joints)

    def const(v):
        return {"info": 0x2000 | nframes, "const": v}

    mats = [{
        "name": tr.name,
        "diffuse": const(0x7FFF),
        "ambient": const(0x7FFF),
        "specular": const(0),
        "emission": const(0),
        "alpha": {"info": nframes, "data": tr.a},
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
            }
            if tr.scroll_u != 0.0:
                mat["transS"] = {"last": nframes, "flags": 0,
                                 "data": [round((tr.scroll_u * (ef / KF)) * 4096) for ef in range(nframes)]}
            else:
                mat["transS"] = {"last": nframes, "flags": 48, "const": 0}
            if tr.scroll_v != 0.0:
                mat["transT"] = {"last": nframes, "flags": 0,
                                 "data": [round((tr.scroll_v * (ef / KF)) * 4096) for ef in range(nframes)]}
            else:
                mat["transT"] = {"last": nframes, "flags": 48, "const": 0}
            ta_mats.append(mat)
    nsbta_bytes = (
        nsbta.encode({"format": "nsbta", "version": 1,
                      "anims": [{"name": model_name, "frames": nframes, "flag": 1, "mode": 3, "materials": ta_mats}]})
        if ta_mats else b""
    )
    slot5 = ("05.nsbta", nsbta_bytes) if nsbta_bytes else ("05.bin", b"")

    clips = [(f"{nn[:2]}_ef{nn[2:]}", s, min(nframes - 1, e)) for nn, s, e in cuts]
    fname = f"eff{ACT * 100 + slot_num}.pac"
    kit.write_pac(
        DATA / "effect3d" / "eff" / fname,
        [("00.efct", EFCT_HEADER), ("01.nsbmd", nsbmd_bytes), ("02.ctb", kit.clip_table(clips, SPEED)),
         ("03.nsbca", nsbca_bytes), ("04.nsbma", nsbma_bytes), slot5, ("06.bin", b"")],
    )
    return {"code": ACT * 100 + slot_num, "file": fname}


def build_effect_pacs(ref_joints, impact_pos, launch_dir, shot_curve, bal_t, camera_at):
    boot_arc_fn = make_boot_arc_sampler(ref_joints)
    boot_arc_eye = camera_at(k((T_WHIP_START + T_IMPACT) * 0.5))[0]

    # Per-slice eye reference along the unified curve:
    # Both Cut 02 (-40..-46, 51, 10..4) and Cut 03 (-76..-66, 62..56, -74..-42) sit on the SAME -X side,
    # so every single brushstroke slice faces BOTH cameras squarely with lush full width!
    def goal_arc_eye_fn(u_mid):
        if u_mid < 0.18:
            return [-42.0, 52.0, 8.0]
        return lerp3([-76.0, 58.0, -74.0], [-64.0, 51.0, -34.0], clamp01((u_mid - 0.16) / 0.84))

    nsbmd1, nsbmd2, eff1_names, eff2_names, boot_slices, wind_slices, goal_slices = art.build_effect_nsbmds(
        boot_arc_fn, boot_arc_eye, N_BOOT_SLICES,
        shot_curve, arc_width, goal_arc_eye_fn, N_GOAL_SLICES,
    )
    eyes = [camera_at(f)[0] for f in range(NORMAL_FRAMES)]

    SCROLL1 = {"ball_air": (0.0, 2.0), "chain_cone": (2.2, 10.5), "chain_flame": (-1.8, 9.5)}
    SCROLL2 = {}
    for i in range(N_BOOT_SLICES):
        SCROLL2[f"karc_seg{i}"] = (0.0, -9.2)
    for i in range(len(wind_slices)):
        SCROLL2[f"kwnd_seg{i}"] = (0.0, -13.5)
    for i in range(1, N_GOAL_SLICES):
        SCROLL2[f"arc_seg{i}"] = (0.0, -11.5)

    e1 = {nm: Track(nm, TOTAL_BALL_FRAMES, 31, *SCROLL1.get(nm, (0.0, 0.0))) for nm in eff1_names}

    for f in range(TOTAL_BALL_FRAMES):
        is_sc, t = ball_frame_info(f)
        pf = min(NORMAL_FRAMES - 1, f if not is_sc else (f - SC_BASE))
        eye = eyes[pf]
        bp = bal_t[f]

        flow = 0.27 * player_spin_yaw(t) + 195.0 * t
        if T_PIVOT_SET - 0.08 <= t <= T_CUT3 + 0.08:
            ankle, leg_rot = right_leg_basis(ref_joints, pf)
            ignite = ease_out(span(t, T_PIVOT_SET - 0.08, T_PIVOT_SET + 0.16), 2.2)
            fade = 1.0 - smooth(span(t, T_HITSTOP + 0.06, T_CUT3 + 0.08))
            charge = smooth(span(t, T_LIFTOFF, T_WHIP_START))
            strike = pulse(t, T_IMPACT, 0.24, 0.34)
            radius = ignite * (1.0 + 0.12 * charge + 0.24 * strike)
            scale = [radius, ignite * (1.0 + 0.12 * strike), radius]
            angle = flow + 245.0 * t + 120.0 * charge
            for i, alpha in enumerate((31, 26)):
                phase = angle + i * 18.0 * math.sin(t * 9.0)
                rot = author.mul3(kit.yaw(phase), leg_rot)
                e1[f"leg_coil{i}"].show(f, ankle, rot=rot, sc=scale, alpha=alpha * ignite * fade)

            draft = pulse(t, T_LIFTOFF + 0.07, 0.31, 0.54)
            if draft > 0:
                rot = author.mul3(kit.yaw(angle + 60.0 * t), leg_rot)
                e1["leg_wisp"].show(f, ankle, rot=rot, sc=0.88 + 0.12 * draft, alpha=15 * draft)

        if T_PIVOT_SET - 0.04 <= t <= T_LIFTOFF:
            gather = ease_out(span(t, T_PIVOT_SET - 0.04, T_PIVOT_SET + 0.34), 2.0)
            speed = smooth(span(t, T_PIVOT_SET, T_SPIN_PEAK))
            release = smooth(span(t, T_SPIN_PEAK, T_CUT1))
            strength = gather * (1.0 - release)
            radius = (0.48 + 0.32 * gather + 0.20 * speed) * (1.0 + 0.18 * release)
            height = 0.65 + 0.38 * speed + 0.32 * release
            for i, alpha in enumerate((24, 16)):
                e1[f"pivot_enso{i}"].show(
                    f, [0.0, 0.25, 0.0], rot=kit.yaw(flow * (0.72 - 0.2 * i)),
                    sc=radius, alpha=alpha * strength,
                )
                phase = flow + i * 22.0 * math.sin(t * 5.2)
                e1[f"vortex_fl{i}"].show(
                    f, [0.0, 1.4 * release, 0.0], rot=kit.yaw(phase),
                    sc=[radius, height, radius], alpha=(31 - 3 * i) * strength,
                )
            e1["air_swirl0"].show(
                f, [0.0, 0.0, 0.0], rot=kit.yaw(flow * 0.81 + 70.0 * t),
                sc=[radius, height, radius], alpha=(13 + 8 * speed) * strength,
            )
            e1["outer_flick"].show(
                f, [0.0, 0.0, 0.0], rot=kit.yaw(flow * 0.85 + 83.0 * t),
                sc=[radius, height, radius], alpha=29 * speed * strength,
            )

            # Stagger the three showers and hide both ends of each cycle before recycling.
            drift = 1.0 - smooth(span(t, T_PLANT_L, T_LIFTOFF))
            for i in range(3):
                age = ((pf - k(T_PIVOT_SET) + 8 * i) % 24) / 23.0
                glow = smooth(span(age, 0.0, 0.18)) * (1.0 - smooth(span(age, 0.59, 1.0)))
                spread = (0.78 + 0.37 * age) * (0.81 + 0.19 * speed)
                lift = 4.2 + age * (9.0 + 4.5 * speed)
                e1[f"embers{i}"].show(
                    f, [0.0, lift, 0.0], rot=kit.yaw(flow * (0.58 + 0.08 * i) + i * 137.5),
                    sc=[spread, 1.0, spread], alpha=31 * glow * gather * drift,
                )

        if 0.24 <= t <= T_IMPACT + 0.04:
            u_b = ease_out(span(t, 0.24, 0.54), 1.8)
            u_bo = 1.0 - smooth(span(t, T_IMPACT - 0.04, T_IMPACT + 0.04))
            a_b = 29.0 * u_b * u_bo
            e1["ball_air"].show(
                f, bp,
                rot=author.euler([16.0, flow + 360.0 * t, -14.0]),
                sc=1.02 * u_b,
                alpha=a_b * 0.62,
            )
            e1["ball_flame"].show(
                f, bp,
                rot=kit.billboard(bp, eye, spin=(t * 960.0) % 360.0),
                sc=0.94 * u_b * (1.0 + 0.055 * math.sin(t * 19.0)),
                alpha=a_b,
            )

        if is_sc and t < T_CUT1 + 0.20:
            f_next = min(TOTAL_BALL_FRAMES - 1, f + 1)
            vel = unit(sub3(bal_t[f_next], bp))
            a_ch = 28.0 * (1.0 - smooth(span(t, T_CUT1 - 0.30, T_CUT1 + 0.20)))
            back_rot = kit.aim(scale3(vel, -1.0))
            e1["chain_cone"].show(
                f, bp,
                rot=author.mul3(author.euler([0.0, 0.0, (t * 620.0) % 360.0]), back_rot),
                sc=1.10, alpha=a_ch,
            )
            e1["chain_flame"].show(
                f, bp,
                rot=author.mul3(author.euler([0.0, 0.0, (-t * 540.0) % 360.0]), back_rot),
                sc=0.96, alpha=a_ch * 0.90,
            )

    e2 = {nm: Track(nm, NORMAL_FRAMES, 31, *SCROLL2.get(nm, (0.0, 0.0))) for nm in eff2_names}

    for f in range(NORMAL_FRAMES):
        t = f / KF
        eye = eyes[f]
        bp = bal_t[f]

        if T_WHIP_START - 0.04 <= t <= T_HITSTOP + 0.10:
            u_boot = span(t, T_WHIP_START - 0.04, T_IMPACT)
            u_fade = 1.0 - smooth(span(t, T_HITSTOP, T_HITSTOP + 0.10))
            for sf in boot_slices:
                u0, u1 = sf["u0"], sf["u1"]
                if u_boot <= u0 + 0.005:
                    continue
                grow = clamp01((u_boot - u0) / (u1 - u0))
                age_behind = max(0.0, u_boot - u1)
                a_k = 31.0 * (1.0 - 0.45 * smooth(span(age_behind, 0.40, 0.95))) * u_fade
                e2[sf["name"]].show(
                    f, sf["origin"],
                    rot=sf["basis"],
                    sc=[1.0, 1.0, max(0.05, grow)],
                    alpha=a_k,
                )
            for sf in wind_slices:
                u0, u1 = sf["u0"], sf["u1"]
                if u_boot <= u0 + 0.005:
                    continue
                grow = clamp01((u_boot - u0) / (u1 - u0))
                age_behind = max(0.0, u_boot - u1)
                a_w = 14.0 * (1.0 - 0.40 * smooth(span(age_behind, 0.45, 0.98))) * u_fade
                e2[sf["name"]].show(
                    f, sf["origin"],
                    rot=sf["basis"],
                    sc=[1.15, 1.15, max(0.05, grow)],
                    alpha=a_w,
                )

        # 2. Panel 3 Crushing Impact Starburst Rays, Flash, Shockwave Enso & Splatter + Launch Detonation Kick!
        if T_IMPACT <= t <= T_CUT3 - 0.01:
            age = t - T_IMPACT
            u_imp = span(t, T_IMPACT, T_CUT3 - 0.01)
            launch_kick = 1.0 + 0.34 * pulse(t, T_HITSTOP, 0.02, 0.10)
            r_sc = lerp(0.42, 1.40, ease_out(span(age, 0.0, 0.10), 3.0)) * launch_kick
            r_a = 31.0 * (1.0 - ease_in(span(u_imp, 0.65, 1.0), 1.5))
            e2["impact_rays"].show(
                f, impact_pos,
                rot=kit.billboard(impact_pos, eye, spin=age * 115.0),
                sc=r_sc, alpha=r_a,
            )
            e2["impact_core"].show(
                f, impact_pos,
                rot=kit.billboard(impact_pos, eye, spin=-age * 180.0),
                sc=lerp(0.58, 1.32, ease_out(span(age, 0.0, 0.09), 2.8)) * launch_kick * (1.0 - 0.25 * u_imp),
                alpha=31.0 * (1.0 - ease_in(span(u_imp, 0.58, 1.0), 1.4)),
            )
            # Bounded crimson shockwave enso (stays crisp around impact, NEVER clips camera lens!)
            e2["impact_enso"].show(
                f, add3(impact_pos, scale3(launch_dir, 2.5)),
                rot=author.mul3(author.euler([0.0, 0.0, (age * 300.0) % 360.0]), kit.aim(launch_dir)),
                sc=lerp(0.28, 1.05, ease_out(u_imp, 2.2)),
                alpha=30.0 * (1.0 - ease_in(span(u_imp, 0.50, 1.0), 1.4)),
            )
            e2["impact_splat"].show(
                f, add3(impact_pos, [0.0, -5.0, 0.0]),
                rot=kit.yaw((age * 280.0) % 360.0),
                sc=lerp(0.42, 1.25, ease_out(u_imp, 2.0)),
                alpha=28.0 * (1.0 - ease_in(span(u_imp, 0.50, 1.0), 1.5)),
            )

        # 3. Blazing crimson-orange brush-tip halo tucked slightly BEHIND ball so ball NEVER disappears/occludes!
        if t >= T_HITSTOP:
            u_b_sc = shot_progress(t)
            tang_now = unit(sub3(shot_curve(min(1.0, u_b_sc + 0.01)), bp)) if u_b_sc < 0.99 else launch_dir
            away_cam = unit(sub3(bp, eye))
            halo_pos = add3(bp, add3(scale3(tang_now, -2.4), scale3(away_cam, 1.6)))
            a_head = 23.0 * ease_out(span(t, T_HITSTOP, T_HITSTOP + 0.03), 2.2)
            sc_head = lerp(0.95, 1.32, smooth(span(u_b_sc, 0.16, 1.0)))
            e2["ball_head"].show(
                f, halo_pos,
                rot=kit.billboard(halo_pos, eye, spin=(t * 720.0) % 360.0),
                sc=sc_head * (1.0 + 0.10 * math.sin(t * 70.0)),
                alpha=a_head,
            )

        if t >= T_HITSTOP:
            u_ball = shot_progress(t)
            u_head = min(1.0, u_ball + 0.002)
            for sf in goal_slices:
                u0, u1 = sf["u0"], sf["u1"]
                if u_head <= u0 + 0.001:
                    continue
                grow = clamp01((u_head - u0) / (u1 - u0))
                age_behind = max(0.0, u_head - u1)
                w_tap = 1.0 - 0.10 * smooth(span(age_behind, 0.55, 0.98))
                a_seg = 31.0 * (1.0 - 0.16 * smooth(span(age_behind, 0.65, 0.99)))
                e2[sf["name"]].show(
                    f, sf["origin"],
                    rot=sf["basis"],
                    sc=[w_tap, w_tap, max(0.04, grow)],
                    alpha=a_seg,
                )

    entries = [
        write_effect_pac(1, "ki_eff01", nsbmd1, list(e1.values()), ALL_BALL_CUTS, TOTAL_BALL_FRAMES),
        write_effect_pac(2, "ki_eff02", nsbmd2, list(e2.values()), NORMAL_CUTS, NORMAL_FRAMES),
    ]
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- Audio Cues & Act Scripts (Frame-Exact Sync!)

SOUND_INDEX = {name: idx for idx, (name, _, _, _) in enumerate(art.REAL_IE3_CUES, 1)}

NORMAL_CUES = [
    ("00", 0.00,               "stance_snap"),   # Deliberate shift onto ball of right foot
    ("00", T_PIVOT_SET - 0.04, "spin_ignite"),   # Flames ignite & wrap up right leg!
    ("00", T_PIVOT_SET + 0.18, "vortex_spin"),   # Accelerating whirlwind spin roar (part 1)
    ("00", 1.48,               "vortex_spin"),   # Peak-RPM whirlwind roar (part 2, zero audio gap!)
    ("00", T_PLANT_L,          "stance_snap"),   # Heavy grounded plant of unwrapped left foot!
    ("01", T_LIFTOFF - 0.04,   "leap_whoosh"),   # Explosive left-leg push-off skyward!
    ("01", T_WHIP_START - 0.04,"leg_arc"),       # Lightning Bakunetsu Screw side-leg whip sweep!
    ("02", T_IMPACT,           "kick_smash"),    # EXACT frame side of flaming right leg collides with ball!
    ("02", T_IMPACT,           "impact_boom"),   # Layered heavy Grand Fire impact boom!
    ("02", T_HITSTOP,          "shot_roar"),     # EXACT frame ball detonates off boot with flame stroke!
    ("03", T_CUT3 + 0.18,      "spin_ignite"),   # Blistering fiery brush-slash roar across Cut 03!
]

CHAIN_CUES = [
    ("00", 0.10,               "chain_in"),      # Shoot Chain incoming ball streaks across midfield!
    ("00", T_PIVOT_SET - 0.04, "spin_ignite"),
    ("00", T_PIVOT_SET + 0.18, "vortex_spin"),
    ("00", 1.48,               "vortex_spin"),
    ("00", 1.68,               "chain_in"),      # Chained ball whips into the spinning vortex!
    ("00", T_PLANT_L,          "stance_snap"),
    ("01", T_LIFTOFF - 0.04,   "leap_whoosh"),
    ("01", T_WHIP_START - 0.04,"leg_arc"),
    ("02", T_IMPACT,           "kick_smash"),
    ("02", T_IMPACT,           "impact_boom"),
    ("02", T_HITSTOP,          "shot_roar"),
    ("03", T_CUT3 + 0.18,      "spin_ignite"),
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
    return "".join(
        f"        at_frame {tick} {{\n            {stmt}\n        }}\n"
        for tick, stmt in sorted(events, key=lambda x: x[0])
    )


def build_act_script(is_chain=False):
    cut_starts = {"00": 0.0, "01": T_CUT1, "02": T_CUT2, "03": T_CUT3}
    cues = CHAIN_CUES if is_chain else NORMAL_CUES
    banner_y = 135 if is_chain else 162

    chain_sprite_setup = (
        '    load_sprite 1, "mbv_c003"\n'
        '    set_sprite_pos 1, 256, 157\n'
        '    show_sprite 1, 1\n'
        if is_chain else ""
    )
    chain_sprite_free = "    free_sprite 1\n" if is_chain else ""

    lines = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L3, op_400b()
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
    load_ball 0, 1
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
    set_sprite_pos 0, 360, {banner_y}
    show_sprite 0, 1
{chain_sprite_setup}    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L3
    nameplate_show 1
    setup_end &
    set &L2, sub(op_4005("03_cm"), 7)
    fade_in 1 &"""]

    for nn, _, _ in NORMAL_CUTS:
        sc_suf = "_1" if (is_chain and nn in ("00", "01")) else ""
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_ball_clip 0, "{nn}_bl{sc_suf}" &',
            f'            play_effect_clip 1, "{nn}_ef{sc_suf}", 2 &',
            f'            play_effect_clip 2, "{nn}_ef", 2 &',
            f'            op_3048 "{nn}_cm" &',
        ]
        ev = _cue_events(nn, cut_starts[nn], cues)
        if nn == "00":
            body.append("            set_effect_mode 0, 0 &")
            ev.append((18, f"move_sprite 0, 128, {banner_y}, 18"))
            if is_chain:
                ev.append((34, "move_sprite 1, 48, 157, 10"))
        elif nn == "02":
            imp_tick = round((T_IMPACT - T_CUT2) * KF / SPEED)
            ev.append((imp_tick, "set_effect_mode 0, 4 &"))
            ev.append((imp_tick, "op_3077 3 &"))
        elif nn == "03":
            body.append("            set_effect_mode 0, 0 &")
            ev.append((14, f"move_sprite 0, -104, {banner_y}, 16"))
            if is_chain:
                ev.append((14, "move_sprite 1, -160, 157, 16"))
        extras = _format_at_frames(ev)
        if nn == "03":
            extras += "        at_frame L2 {\n            fade_out 1\n        }\n"
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extras + "    }")

    lines.append(f"""    free_player L1, 0
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
    free_sprite 0
{chain_sprite_free}    nameplate_destroy
    op_304c
}}""")
    return "\n".join(lines) + "\n"


def save_scripts():
    store = Store()
    for code, is_chain in ((ACT, False), (CHAIN_ACT, True)):
        text = build_act_script(is_chain=is_chain)
        if code in store.codes():
            store.save(code, text)
        else:
            store.create(code, text)


# ---------------------------------------------------------------- Name Banner & List Plate (with blue C mark!)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"


def _compose_pi(hi_glyph, is_banner):
    g = dict(hi_glyph)
    max_x = max(x for x, _ in g)
    if is_banner:
        ring = [
            (0, 0), (1, 0), (2, 0), (3, 0), (4, 0),
            (0, 1), (1, 1),         (3, 1), (4, 1),
            (0, 2), (1, 2),         (3, 2), (4, 2),
            (0, 3), (1, 3), (2, 3), (3, 3), (4, 3),
        ]
        ox, oy = max_x - 2, 3
        ink_val = 15
    else:
        ring = [
            (0, 0), (1, 0), (2, 0),
            (0, 1),         (2, 1),
            (0, 2), (1, 2), (2, 2),
        ]
        ox, oy = max_x, 2
        g.pop((ox + 1, oy + 1), None)
        ink_val = 9
    for dx, dy in ring:
        g[(ox + dx, oy + dy)] = ink_val
    return g


def build_name_images():
    b_kaen = kit.cut_glyph(BANNERS / "mbv_c406.png", kit.BANNER_INK, 10, 71)
    b_i    = kit.cut_glyph(BANNERS / "mbv_c153.png", kit.BANNER_INK, 25, 45)
    b_soku = kit.cut_glyph(BANNERS / "mbv_c102.png", kit.BANNER_INK, 22, 39)
    b_pi   = _compose_pi(kit.cut_glyph(BANNERS / "mbv_c144.png", kit.BANNER_INK, 3, 21), is_banner=True)
    b_tsu  = kit.cut_glyph(BANNERS / "mbv_c144.png", kit.BANNER_INK, 72, 88)

    p_kaen = kit.cut_glyph(PLATES / "mbd_c00000406.png", kit.PLATE_INK, 8, 39)
    p_i    = kit.cut_glyph(PLATES / "mbd_c00000153.png", kit.PLATE_INK, 18, 27)
    p_soku = kit.cut_glyph(PLATES / "mbd_c00000102.png", kit.PLATE_INK, 17, 24)
    p_pi   = _compose_pi(kit.cut_glyph(PLATES / "mbd_c00000144.png", kit.PLATE_INK, 8, 18), is_banner=False)
    p_tsu  = kit.cut_glyph(PLATES / "mbd_c00000144.png", kit.PLATE_INK, 40, 48)

    banner_glyphs = [b_kaen, b_i, b_soku, b_pi, b_tsu]
    plate_glyphs = [p_kaen, p_i, p_soku, p_pi, p_tsu]

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c143.png", banner_glyphs, [4, 2, 2, 2])
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c143.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])

    sc_mark = kit.cut_glyph(PLATES / "mbd_c00000143.png", {13}, 75, 95)
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000143.png",
                  plate_glyphs, [1, 1, 1, 1], mark=sc_mark)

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
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[143]  # ファイアトルネード (solo Fire Shoot + Shoot Chain template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 7,        # Shoot
        "element": 3,         # 火 (Fire)
        "tpCost": 34,
        "power": 47,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 8,           # Shoot Chain (SC)
        "growthType": 102,    # 改 / 真
        "actCode": ACT,
        "actCodeAlt": CHAIN_ACT,
    })
    commands[SLOT] = entry
    written = game.save(doc)

    target_player = player_arg if player_arg is not None else str(DEFAULT_PLAYER)
    teach.teach_move(target_player, SLOT, slot_idx=DEFAULT_SLOT, level=1, min_tp=80)
    return written


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true", help="only print timeline & geometry sanity check")
    ap.add_argument("--player", default=None, help="unit ID or player name to teach the move to")
    args = ap.parse_args()

    nodes_m = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    ref_j = build_attacker_joints(nodes_m, body_type=0)
    imp, ldir, boot, sc, _ = compute_impact_geometry(ref_j)
    print(f"Kaen Ippitsu ({NAME}) — slot {SLOT}, act {ACT}/{CHAIN_ACT}, bank {SOUND_BANK}")
    print(f"  NORMAL_FRAMES={NORMAL_FRAMES} ({T_END:.2f}s), TOTAL_BALL_FRAMES={TOTAL_BALL_FRAMES}")
    print(f"  Impact boot={tuple(round(x, 2) for x in boot)}, impact_pos={tuple(round(x, 2) for x in imp)}, launch_dir={tuple(round(x, 2) for x in ldir)}")
    print(f"  Ball at T_CUT3 (u={shot_progress(T_CUT3):.3f}): {tuple(round(x, 2) for x in sc(shot_progress(T_CUT3)))}")
    if args.dry_run:
        return

    ref_joints, impact_pos, launch_dir, shot_curve, bal_t, camera_at = build_motion_pacs()
    build_effect_pacs(ref_joints, impact_pos, launch_dir, shot_curve, bal_t, camera_at)
    art.install_real_ie3_sound_bank(DATA / "sound", SOUND_BANK)
    save_scripts()
    build_name_images()
    add_hissatsu(args.player)
    print("Done! Build with `ninja -C build ie3ogre.jp.nds` and test via tools/mods/test_hissatsu_debug.py.")


if __name__ == "__main__":
    main()
