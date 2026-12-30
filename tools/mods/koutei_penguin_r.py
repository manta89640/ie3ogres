#!/usr/bin/env python3
"""皇帝ペンギンＲ combines the Penguin No. 2 summon with a Kaen Ippitsu aerial volley."""

import argparse
import json
import math

import hissatsu_kit as kit
import koutei_penguin_r_art as art
import stroke_head
import teach_move as teach
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    basis,
    blend_rotation,
    clamp01,
    cross,
    dot,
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

SLOT = 484
ACT = 109820
PARTNER_MOVE_ID = 483  # かえんいっぴつ (Kaen Ippitsu)
NAME = "皇帝ペンギンＲ"
DESCRIPTION = "[火/ひ]\u3000ＴＰ５８\u3000[２人/ふたり]\u3000ロング\nシュート[技/わざ]"
DEFAULT_PLAYER = 30    # きどう (Kidou Yuuto; Gouenji 10 knows 483!)
DEFAULT_SLOT = 3
SOUND_BANK = "3D_9820"

KF = 30
SPEED = 0.5
EFCT_HEADER = b"EFCT_20070702" + bytes(19)


def k(seconds):
    return round(seconds * KF)


F_CUT1, F_CUT2, F_CUT3, F_CUT4, F_CUT5, F_CUT6, F_END = 24, 44, 78, 110, 136, 162, 188
T_CUT1, T_CUT2, T_CUT3, T_CUT4, T_CUT5, T_CUT6, T_END = (
    f / KF for f in (F_CUT1, F_CUT2, F_CUT3, F_CUT4, F_CUT5, F_CUT6, F_END)
)
T_KICK1 = 54 / KF
T_WHIP_START = 101 / KF
T_IMPACT = 112 / KF
T_HITSTOP = 120 / KF
T_SONIC = 148 / KF
T_SECOND_RING = 154 / KF
KICK_POS = [-3.5, 2.1, 7.6]

CUTS = [
    ("00", 0,      F_CUT1),
    ("01", F_CUT1, F_CUT2),
    ("02", F_CUT2, F_CUT3),
    ("03", F_CUT3, F_CUT4),
    ("04", F_CUT4, F_CUT5),
    ("05", F_CUT5, F_CUT6),
    ("06", F_CUT6, F_END),
]
NORMAL_FRAMES = F_END + 1

BALL_RADIUS = 2.0
N_BOOT_SLICES = 5
N_GOAL_SLICES = 16
N_SMOKE_SEGS = 3

L2_SKY_BASE = [0.0, 134.0, 26.0]


# ---------------------------------------------------------------- Motion Samplers

_CACHE = {}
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


def _load_anim(rel):
    if rel not in _CACHE:
        _CACHE[rel] = api.motion_json(rel)["anims"][0]
    return _CACHE[rel]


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


def kp2_vanilla_frame(t):
    if t < T_CUT1:
        return lerp(1.0, 18.0, span(t, 0.0, T_CUT1))
    if t < T_CUT2:
        return lerp(19.0, 28.0, span(t, T_CUT1, T_CUT2))
    return lerp(29.0, 51.0, span(t, T_CUT2, T_CUT3))


def screw_frame_at(t):
    if t < T_WHIP_START:
        return lerp(43.0, 61.5, span(t, T_CUT3, T_WHIP_START))
    if t < T_IMPACT:
        return lerp(61.5, 65.8, ease_in(span(t, T_WHIP_START, T_IMPACT), 2.8))
    if t < T_IMPACT + 4 / KF:
        return lerp(65.8, 67.6, span(t, T_IMPACT, T_IMPACT + 4 / KF))
    if t < T_HITSTOP:
        return lerp(67.6, 74.2, ease_in(span(t, T_IMPACT + 4 / KF, T_HITSTOP), 1.6))
    return lerp(74.2, 82.0, ease_out(span(t, T_HITSTOP, T_CUT5), 1.5))


SHOT_P1 = [ 18.0, 142.0,  470.0]
SHOT_P2 = [ -6.0,  52.0,  950.0]
SHOT_P3 = [  0.0,  18.0, 1520.0]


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
    if t <= T_HITSTOP:
        return 0.0
    u_raw = span(t, T_HITSTOP, T_END)
    return 0.85 * u_raw + 0.15 * (u_raw ** 1.8)


def arc_width(u):
    """Bold, lush Kaen Ippitsu red calligraphic brushstroke width from sky-boot to goal."""
    u = clamp01(u)
    return 15.8 * (0.48 + 0.52 * ease_out(span(u, 0.0, 0.12), 1.6)) * (1.0 - 0.14 * u)


# ---------------------------------------------------------------- L1 & L2 Skeletons

def build_l1_joints(body_nodes, body_type=0):
    kp2 = _load_anim(f"model/char/pcm/pcm100390{body_type:02d}.pac/02.nsbca")["joints"]
    joints = {
        n["name"]: {"t": [list(n["t"]) for _ in range(NORMAL_FRAMES)],
                    "r": [n["r"]] * NORMAL_FRAMES}
        for n in body_nodes
    }
    for f in range(NORMAL_FRAMES):
        t = f / KF
        if t < T_CUT3:
            vf = kp2_vanilla_frame(t)
            for ji, n in enumerate(body_nodes):
                nm = n["name"]
                joints[nm]["t"][f] = _sample_channel(kp2[ji].get("t"), vf, n["t"], is_rot=False)
                joints[nm]["r"][f] = _sample_channel(kp2[ji].get("r"), vf, n["r"], is_rot=True)
        else:
            joints["root"]["t"][f] = [0.0, -260.0, -100.0]
            joints["root"]["r"][f] = IDENTITY
    return joints


def build_l2_joints(body_nodes, body_type=0):
    screw_joints = _load_anim(f"model/char/pcm/pcm104220{body_type:02d}.pac/02.nsbca")["joints"]
    name_to_idx = {n["name"]: i for i, n in enumerate(body_nodes)}
    base_wy = {n["name"]: n["t"][1] for n in body_nodes}["waist"]
    screw_ref_w = screw_joints[2]["t"][66]

    joints = {
        n["name"]: {"t": [list(n["t"]) for _ in range(NORMAL_FRAMES)],
                    "r": [n["r"]] * NORMAL_FRAMES}
        for n in body_nodes
    }
    for f in range(NORMAL_FRAMES):
        t = f / KF
        if t < T_CUT3 or t >= T_CUT5:
            joints["root"]["t"][f] = [0.0, -260.0, -100.0]
            joints["root"]["r"][f] = IDENTITY
            continue

        sf = screw_frame_at(t)
        u_glide = ease_out(span(t, T_CUT3, T_IMPACT), 1.6)
        u_recoil = ease_out(span(t, T_HITSTOP, T_CUT5), 1.5)
        rx = L2_SKY_BASE[0] + lerp(-5.0, 0.0, u_glide)
        ry = L2_SKY_BASE[1] + lerp(-3.0, 2.0, u_glide) - 4.0 * u_recoil
        rz = L2_SKY_BASE[2] + lerp(-6.0, 4.0, u_glide) - 2.5 * u_recoil
        joints["root"]["t"][f] = [rx, ry, rz]
        joints["root"]["r"][f] = IDENTITY

        for n in body_nodes:
            nm = n["name"]
            if nm == "root":
                continue
            src_nm = _MIRROR_SWAP.get(nm, nm)
            si = name_to_idx[src_nm]
            if nm == "waist":
                wt_raw = _sample_channel(screw_joints[2].get("t"), sf, n["t"], is_rot=False)
                joints["waist"]["t"][f] = [
                    -(wt_raw[0] - screw_ref_w[0]),
                    base_wy + (wt_raw[1] - screw_ref_w[1]),
                    wt_raw[2] - screw_ref_w[2],
                ]
            vr_raw = _sample_channel(screw_joints[si].get("r"), sf, n["r"], is_rot=True)
            joints[nm]["r"][f] = _mirror_rot(vr_raw)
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


def make_boot_arc_sampler(l2_joints):
    f0 = k(T_WHIP_START - 0.03)
    f1 = k(T_IMPACT)
    pts = [right_instep_world(l2_joints, f) for f in range(f0, f1 + 1)]
    n = max(1, len(pts) - 1)

    def sampler(u):
        u = clamp01(u)
        pos = u * n
        i0 = min(n - 1, int(math.floor(pos)))
        return lerp3(pts[i0], pts[i0 + 1], pos - i0)

    return sampler


# ---------------------------------------------------------------- Impact Geometry & Ball Tracks

def compute_impact_geometry(l2_joints):
    fi = k(T_IMPACT)
    boot_p = right_instep_world(l2_joints, fi)
    init_dir = unit(sub3(SHOT_P1, boot_p))
    impact_pos = add3(boot_p, scale3(init_dir, BALL_RADIUS * 0.72))
    shot_curve, shot_tangent = make_shot_curve(impact_pos)
    launch_dir = shot_tangent(0.0)
    return impact_pos, launch_dir, boot_p, shot_curve, shot_tangent


def climb_ball_pos(t, impact_pos):
    if t < T_CUT2:
        return [0.0, 2.0, 15.0]
    if t < T_KICK1:
        u = smooth(span(t, T_CUT2, T_KICK1))
        return lerp3([0.0, 2.0, 15.0], KICK_POS, u)
    if t < T_CUT3:
        u = span(t, T_KICK1, T_CUT3)
        ue = ease_out(u, 1.50)
        p0 = KICK_POS
        p1 = [-4.0, 68.0, 48.0]
        p2 = [-1.5, 124.0, 116.0]
        p3 = [2.0, 166.0, 178.0]
        m = 1.0 - ue
        return [
            (m ** 3) * p0[i] + 3.0 * (m ** 2) * ue * p1[i] + 3.0 * m * (ue ** 2) * p2[i] + (ue ** 3) * p3[i]
            for i in range(3)
        ]
    u = span(t, T_CUT3, T_IMPACT)
    ue = 0.30 * u + 0.70 * ease_out(u, 1.25)
    p0 = [-22.0, 38.0, -58.0]
    p1 = [-14.0, 96.0, -18.0]
    p2 = add3(impact_pos, [-6.0, -48.0, 16.0])
    p3 = list(impact_pos)
    m = 1.0 - ue
    return [
        (m ** 3) * p0[i] + 3.0 * (m ** 2) * ue * p1[i] + 3.0 * m * (ue ** 2) * p2[i] + (ue ** 3) * p3[i]
        for i in range(3)
    ]


def build_ball_tracks(l2_joints, impact_pos, launch_dir, shot_curve, shot_tangent):
    waist_t, waist_r, waist_s = [], [], []
    add_t, add_s = [], []

    spin_ang = 0.0
    for f in range(NORMAL_FRAMES):
        t = f / KF
        at = [0.0, 0.0, 0.0]
        asc = [1.0, 1.0, 1.0]
        wsc = [1.0, 1.0, 1.0]

        if t < T_KICK1:
            pos = climb_ball_pos(t, impact_pos)
            rot = IDENTITY
        elif t < T_IMPACT:
            pos = climb_ball_pos(t, impact_pos)
            p_next = climb_ball_pos(min(T_IMPACT, t + 0.03), impact_pos)
            vel = unit(sub3(p_next, pos))
            spin_ang = (spin_ang + 64.0) % 360.0
            rot = author.mul3(author.euler([0.0, 0.0, spin_ang]), kit.aim(vel))
            stretch = smooth(span(t, T_KICK1, T_KICK1 + 2 / KF)) * smooth(span(T_IMPACT - t, 0.0, 0.24))
            wsc = [1.0, 1.0, 1.0 + 0.45 * stretch]
        elif t < T_HITSTOP:
            u_hs = span(t, T_IMPACT, T_HITSTOP)
            crush = 0.72 + 0.36 * ease_out(u_hs, 1.8) - 0.16 * (u_hs ** 3)
            boot = right_instep_world(l2_joints, f)
            pos = add3(boot, scale3(launch_dir, BALL_RADIUS * (1.0 - 0.30 * crush)))
            spin_ang = (spin_ang + 18.0) % 360.0
            rot = author.mul3(author.euler([0.0, 0.0, spin_ang]), kit.aim(launch_dir))
            wsc = [1.0 + 0.34 * crush, 1.0 + 0.34 * crush, max(0.52, 1.0 - 0.44 * crush)]
        else:
            u_s = shot_progress(t)
            pos = shot_curve(u_s)
            tang = shot_tangent(u_s)
            spin_ang = (spin_ang + 95.0) % 360.0
            rot = author.mul3(author.euler([0.0, 0.0, spin_ang]), kit.aim(tang))
            u_str = ease_out(span(t, T_HITSTOP, T_HITSTOP + 0.14), 2.2)
            u_mach = smooth(span(t, T_SONIC, T_SONIC + 0.30))
            d_boost = lerp(1.06, 1.52, smooth(span(u_s, 0.12, 0.95)))
            wsc = [lerp(1.12, 1.28, u_str) * d_boost,
                   lerp(1.12, 1.28, u_str) * d_boost,
                   lerp(1.48, 2.25, u_str) * lerp(1.0, 1.28, u_mach) * d_boost]

        waist_t.append(pos)
        waist_r.append(rot)
        waist_s.append(wsc)
        add_t.append(at)
        add_s.append(asc)

    return waist_t, waist_r, waist_s, add_t, add_s


# ---------------------------------------------------------------- 5 Upright Red Arrows Penguins (Corkscrew -> Arrowhead!)

# The penguin model faces local +Y with its belly toward +Z.
def penguin_flight_rot(fwd, bank_deg=0.0):
    f_ax = unit(fwd)
    world_up = [0.0, 1.0, 0.0]
    if abs(dot(f_ax, world_up)) > 0.96:
        world_up = [0.0, 0.0, -1.0]
    right = unit(cross(world_up, f_ax))
    up = unit(cross(f_ax, right))
    if abs(bank_deg) > 1e-3:
        rad = math.radians(bank_deg)
        c, s = math.cos(rad), math.sin(rad)
        r_b = add3(scale3(right, c), scale3(up, s))
        u_b = add3(scale3(up, c), scale3(right, -s))
        right, up = r_b, u_b
    return list(right) + list(f_ax) + list(scale3(up, -1.0))


KP2_GROUND_P = [
    [ 20.0, 0.0, 21.0],
    [ 10.0, 0.0, 27.0],
    [  0.0, 0.0, 31.0],
    [-10.0, 0.0, 27.0],
    [-20.0, 0.0, 21.0],
]

CLIMB_V_OFFSETS = [
    ( 24.0, -21.0, -20.0),
    ( 12.0,  -9.0, -10.0),
    (  0.0,  10.0,  -3.0),
    (-12.0,  -9.0, -10.0),
    (-24.0, -21.0, -20.0),
]

# (side_offset, up_offset, trail_lag_u, base_bank_deg, corkscrew_radius, corkscrew_phase)
DIVE_FORMATION = [
    ( 19.5,  -2.5, 0.076, -18.0, 14.0,  0.0),       # p0: outer left wingman
    ( 10.0,   4.0, 0.048, -10.0,  7.5,  1.2),       # p1: inner left wingman
    (  0.0,  14.5, 0.028,   0.0,  3.5,  math.pi/2), # p2: center lead right behind the fiery ball!
    (-10.0,   4.0, 0.048,  10.0,  7.5,  4.3),       # p3: inner right wingman
    (-19.5,  -2.5, 0.076,  18.0, 14.0,  math.pi),   # p4: outer right wingman
]


def build_penguin_system(impact_pos, shot_curve, shot_tangent):
    kp2_peng = _load_anim("effect3d/eff/eff10039010.pac/03.nsbca")["joints"]

    def dive_formation_pos(pi, t):
        u_ball = shot_progress(t)
        side_off, up_off, lag_u, _, cork_r, cork_ph = DIVE_FORMATION[pi]
        if t < T_HITSTOP:
            u_pre = span(t, T_CUT4, T_HITSTOP)
            u_p = lerp(-lag_u - 0.14, -lag_u, ease_out(u_pre, 1.3))
        else:
            u_p = u_ball - lag_u

        if u_p >= 0.0:
            base_pt = shot_curve(u_p)
            tang = shot_tangent(u_p)
        else:
            tang = shot_tangent(0.0)
            base_pt = add3(shot_curve(0.0), scale3(tang, u_p * 340.0))

        w_up = [0.0, 1.0, 0.0]
        right = unit(cross(w_up, tang))
        up = unit(cross(tang, right))

        u_open = smooth(span(t, T_HITSTOP, T_CUT5 + 0.18))
        u_lock = smooth(span(t, T_SONIC + 0.10, T_CUT6 + 0.25))
        cork_env = math.sin(math.pi * clamp01(span(t, T_CUT5 - 0.10, T_CUT6 + 0.18)))
        cork_ang = cork_ph + span(t, T_CUT5 - 0.10, T_CUT6 + 0.25) * math.radians(210.0)
        cx = cork_r * cork_env * math.cos(cork_ang)
        cy = cork_r * 0.72 * cork_env * math.sin(cork_ang)

        spread = lerp(0.42, lerp(1.36, 0.92, u_lock), u_open)
        cam_clear = add3(scale3(right, lerp(22.0, 0.0, u_open)), scale3(up, lerp(16.0, 0.0, u_open)))
        pt = add3(
            add3(base_pt, cam_clear),
            add3(scale3(right, side_off * spread + cx), scale3(up, up_off * spread + cy)),
        )
        if t >= T_CUT5:
            pt[1] = max(7.5, pt[1])
        return pt

    def pos_at(pi, t):
        if t < T_CUT1:
            return [KP2_GROUND_P[pi][0], -50.0, KP2_GROUND_P[pi][2]]
        if t < T_CUT2:
            vf = kp2_vanilla_frame(t)
            return _sample_channel(kp2_peng[pi + 1].get("t"), vf, KP2_GROUND_P[pi], is_rot=False)
        if t < T_CUT3:
            bp = climb_ball_pos(t, impact_pos)
            vx, vy, vz = CLIMB_V_OFFSETS[pi]
            u_form = smooth(span(t, T_CUT2, T_CUT3))
            swoop_x = vx * (1.0 + 0.28 * math.sin(math.pi * u_form))
            target = [bp[0] + swoop_x, max(2.5, bp[1] + vy), bp[2] + vz]
            u_go = smooth(span(t, T_KICK1, T_KICK1 + 0.34))
            g0 = KP2_GROUND_P[pi]
            hop = [g0[0], g0[1] + 2.5 * math.sin(math.pi * u_go), g0[2] + 4.0 * u_go]
            return lerp3(hop, target, u_go)
        if t < T_CUT4:
            u = span(t, T_CUT3, T_CUT4)
            bp = climb_ball_pos(t, impact_pos)
            fan = 1.0 + 0.85 * ease_out(span(u, 0.20, 1.0), 1.5)
            # Keep -X wingmen cleanly behind the Cut 03 camera plane (never brushing the lens!)
            side_base = [22.0, 12.0, 0.0, -7.0, -13.0][pi]
            y_off = [-12.0, -5.0, 16.0, -6.0, -14.0][pi]
            z_off = [-24.0, -16.0, -20.0, -26.0, -36.0][pi]
            arch_y = 20.0 * smooth(span(u, 0.30, 1.0)) if pi == 2 else 6.0 * smooth(span(u, 0.40, 1.0))
            return [
                bp[0] + side_base * fan,
                bp[1] + y_off + arch_y,
                bp[2] + z_off + 20.0 * ease_in(u, 1.5),
            ]
        return dive_formation_pos(pi, t)

    joints = [{"t": [[0.0, 0.0, 0.0]] * NORMAL_FRAMES,
               "r": [IDENTITY] * NORMAL_FRAMES,
               "s": [[1.0, 1.0, 1.0]] * NORMAL_FRAMES}]

    for pi in range(5):
        jt, jr, js = [], [], []
        for f in range(NORMAL_FRAMES):
            t = f / KF
            p = pos_at(pi, t)
            if t < T_CUT1:
                jt.append(p)
                jr.append(IDENTITY)
                js.append([0.0, 0.0, 0.0])
            elif t < T_CUT2:
                vf = kp2_vanilla_frame(t)
                r = _sample_channel(kp2_peng[pi + 1].get("r"), vf, IDENTITY, is_rot=True)
                s = _sample_channel(kp2_peng[pi + 1].get("s"), vf, [1.0, 1.0, 1.0], is_rot=False)
                jt.append(p)
                jr.append(r)
                js.append(s)
            else:
                if t < T_CUT3:
                    ta, tb = max(T_CUT2, t - 0.03), min(T_CUT3 - 0.001, t + 0.03)
                elif t < T_CUT4:
                    ta, tb = max(T_CUT3, t - 0.03), min(T_CUT4 - 0.001, t + 0.03)
                else:
                    ta, tb = max(T_CUT4, t - 0.03), min(T_END, t + 0.03)
                dv = sub3(pos_at(pi, tb), pos_at(pi, ta))
                if math.sqrt(dot(dv, dv)) < 0.05:
                    dv = [0.0, 0.5, 1.0]
                if t >= T_CUT4:
                    cork_env = math.sin(math.pi * clamp01(span(t, T_CUT5 - 0.10, T_CUT6 + 0.18)))
                    bank = DIVE_FORMATION[pi][3] + ([-32.0, -18.0, 0.0, 18.0, 32.0][pi] * cork_env)
                else:
                    bank = [-14.0, -7.0, 0.0, 7.0, 14.0][pi]
                r_flt = penguin_flight_rot(dv, bank_deg=bank)
                if t < T_KICK1 + 0.16:
                    vf = kp2_vanilla_frame(T_CUT2)
                    r0 = _sample_channel(kp2_peng[pi + 1].get("r"), vf, IDENTITY, is_rot=True)
                    r = blend_rotation(r0, r_flt, smooth(span(t, T_KICK1, T_KICK1 + 0.16)))
                else:
                    r = r_flt
                sc = 1.15 if t < T_CUT5 else (1.08 if t < T_CUT6 else lerp(1.24, 1.40, smooth(span(t, T_CUT6, T_END))))
                jt.append(p)
                jr.append(r)
                js.append([sc, sc, sc])
        joints.append({"t": jt, "r": jr, "s": js})

    return joints, pos_at


# ---------------------------------------------------------------- Level-5 Cinematic 7-Cut Camera & Roll

def make_camera(impact_pos, shot_curve):
    kp2_cmr = _load_anim("model/pac/cmr/cmr10039000.pac/01.nsbca")["joints"]

    def camera_at(f):
        t = f / KF

        # Cut 00 & Cut 01: Authentic Koutei Penguin No. 2 camera
        if t < T_CUT2:
            vf = kp2_vanilla_frame(t)
            eye = _sample_channel(kp2_cmr[1].get("t"), vf, [0.0, 10.0, 35.0], is_rot=False)
            look = _sample_channel(kp2_cmr[3].get("t"), vf, [0.0, 12.0, 10.0], is_rot=False)
            if t < T_CUT1:
                u0 = span(t, 0.0, T_CUT1)
                eye = add3(eye, [-1.6 * u0, 0.6 * u0, -1.2 * u0])
            else:
                ed, ld = kit.shake_dual(f, k(T_CUT1) + 1, 2.0, 1.4, decay=2.2, length=8)
                eye, look = add3(eye, ed), add3(look, ld)
            return eye, look

        if t < T_CUT3:
            ball = climb_ball_pos(t, impact_pos)
            windup = smooth(span(t, T_CUT2, T_KICK1))
            chase = ease_out(span(t, T_KICK1, T_CUT3), 1.5)
            offset = lerp3([-54.0, 16.0, -16.0], [-28.0, 6.0, -4.0], windup)
            offset = lerp3(offset, [-19.0, -32.0, -108.0], chase)
            eye = add3(ball, offset)
            look = add3(ball, [0.0, lerp(9.0 - 6.5 * windup, -7.0, chase), -6.0 * (1.0 - windup)])
            ed, ld = kit.shake_dual(f, k(T_KICK1), 2.8, 2.0, decay=2.2, length=8)
            return add3(eye, ed), add3(look, ld)

        if t < T_CUT4:
            if t < T_WHIP_START:
                u = ease_out(span(t, T_CUT3, T_WHIP_START), 1.55)
                eye = lerp3([L2_SKY_BASE[0] - 46.0, L2_SKY_BASE[1] + 2.0, L2_SKY_BASE[2] + 44.0],
                            [L2_SKY_BASE[0] - 36.0, L2_SKY_BASE[1] + 18.0, L2_SKY_BASE[2] + 38.0], u)
                look = lerp3([L2_SKY_BASE[0] - 2.0, L2_SKY_BASE[1] + 12.0, L2_SKY_BASE[2] - 2.0],
                             [L2_SKY_BASE[0], L2_SKY_BASE[1] + 18.0, L2_SKY_BASE[2] + 4.0], u)
            else:
                u = ease_in(span(t, T_WHIP_START, T_CUT4), 1.8)
                eye = lerp3([L2_SKY_BASE[0] - 36.0, L2_SKY_BASE[1] + 18.0, L2_SKY_BASE[2] + 38.0],
                            [impact_pos[0] - 32.0, impact_pos[1] + 4.0, impact_pos[2] + 18.0], u)
                look = lerp3([L2_SKY_BASE[0], L2_SKY_BASE[1] + 18.0, L2_SKY_BASE[2] + 4.0],
                             [impact_pos[0] + 2.0, impact_pos[1] - 1.5, impact_pos[2] - 1.0], u)
            return eye, look

        if t < T_CUT5:
            close = smooth(span(t, T_CUT4, T_IMPACT))
            recoil = ease_out(span(t, T_IMPACT, T_HITSTOP), 2.2)
            release = ease_out(span(t, T_HITSTOP, T_CUT5), 1.6)
            eye = add3(impact_pos, [-39.0 + 12.0 * close - 10.0 * recoil, -2.0, 9.0])
            eye = lerp3(eye, add3(impact_pos, [-62.0, 6.0, -13.0]), release)
            look = add3(impact_pos, [1.0, -1.4, 1.6])
            look = lerp3(look, shot_curve(shot_progress(t)), release * 0.72)
            for beat, e_amp, l_amp in ((k(T_IMPACT), 4.0, 2.8), (k(T_HITSTOP), 3.4, 2.4)):
                ed, ld = kit.shake_dual(f, beat, e_amp, l_amp, decay=2.4, length=8)
                eye, look = add3(eye, ed), add3(look, ld)
            return eye, look

        if t < T_CUT6:
            bp = shot_curve(shot_progress(t))
            p0 = shot_curve(shot_progress(T_CUT5))
            u = span(t, T_CUT5, T_CUT6)
            chase_p = lerp3(p0, bp, 0.72)
            offset = lerp3([58.0, 28.0, -86.0], [26.0, 22.0, -28.0], smooth(u))
            eye = add3(chase_p, offset)
            look = lerp3(bp, SHOT_P3, lerp(0.05, 0.14, u))
            ed, ld = kit.shake_dual(f, k(T_SONIC), 4.2, 3.0, decay=2.2, length=8)
            return add3(eye, ed), add3(look, ld)

        u = span(t, T_CUT6, T_END)
        u_e = ease_out(u, 1.15)
        bp = shot_curve(shot_progress(t))
        p0 = shot_curve(shot_progress(T_CUT6))
        eye = lerp3([p0[0] - 68.0, p0[1] + 24.0, p0[2] - 28.0],
                    [-42.0, 22.0, lerp(p0[2], SHOT_P3[2], 0.56)], u_e)
        look = lerp3(bp, SHOT_P3, lerp(0.04, 0.30, u_e))
        ed, ld = kit.shake_dual(f, k(T_CUT6), 2.8, 1.8, decay=2.2, length=8)
        rumble = [
            0.70 * math.sin(t * 78.0),
            0.50 * math.cos(t * 92.0),
            0.0,
        ]
        eye = add3(add3(eye, ed), rumble)
        look = add3(look, ld)
        return eye, look

    def camera_roll(f):
        t = f / KF
        if t < T_CUT1:
            return lerp(0.0, -4.0, smooth(span(t, 0.0, T_CUT1)))
        if t < T_CUT2:
            return lerp(5.0, -5.0, smooth(span(t, T_CUT1, T_CUT2)))
        if t < T_CUT3:
            return lerp(0.0, -14.0, smooth(span(t, T_KICK1, T_CUT3)))
        if t < T_CUT4:
            return lerp(12.0, -17.0, smooth(span(t, T_CUT3, T_CUT4)))
        if t < T_CUT5:
            if t < T_HITSTOP:
                return lerp(-22.0, -16.0, span(t, T_CUT4, T_HITSTOP))
            return lerp(-16.0, -6.0, ease_out(span(t, T_HITSTOP, T_CUT5), 2.0))
        if t < T_CUT6:
            return lerp(-14.0, 10.0, smooth(span(t, T_CUT5, T_CUT6)))
        return lerp(-14.0, 4.0, smooth(span(t, T_CUT6, T_END)))

    return camera_at, camera_roll


# ---------------------------------------------------------------- Build Motion, Camera, Ball & Penguin Pacs

def build_motion_pacs():
    nodes_m = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    l1_ref = build_l1_joints(nodes_m, body_type=0)
    l2_ref = build_l2_joints(nodes_m, body_type=0)
    impact_pos, launch_dir, _, shot_curve, shot_tangent = compute_impact_geometry(l2_ref)

    cmr_nsbmd = (DATA / "model" / "pac" / "cmr" / "cmr10002000.pac" / "00.nsbmd").read_bytes()
    cmr_nodes = kit.node_list("model/pac/cmr/cmr10002000.pac/00.nsbmd")
    camera_at, camera_roll = make_camera(impact_pos, shot_curve)
    cmr_nsbca = kit.camera_nsbca(cmr_nodes, CUTS, camera_at, camera_roll)
    cmr_clips = []
    cmr_cur = 0
    for nn, s, e in CUTS:
        dur = e - s
        cmr_clips.append((f"{nn}_cm", cmr_cur, cmr_cur + dur - 1))
        cmr_cur += dur + 1
    cmr_name = f"cmr{ACT * 100}.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "cmr" / cmr_name,
        [("00.nsbmd", cmr_nsbmd), ("01.nsbca", cmr_nsbca), ("02.ctb", kit.clip_table(cmr_clips, SPEED))],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_name}])

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    bal_t, bal_r, bal_s, add_t, add_s = build_ball_tracks(l2_ref, impact_pos, launch_dir, shot_curve, shot_tangent)
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": bal_t, "r": bal_r, "s": bal_s})
        elif node["name"] == "add":
            ball_joints.append({"t": add_t, "r": [node["r"]] * NORMAL_FRAMES, "s": add_s})
        else:
            ball_joints.append({"t": [node["t"]] * NORMAL_FRAMES, "r": [node["r"]] * NORMAL_FRAMES})
    bal_nsbca = author.build_nsbca("bal", NORMAL_FRAMES, ball_joints)
    bal_clips = [(f"{nn}_bl", s, e - 1) for nn, s, e in CUTS]
    bal_name = f"bal{ACT}01.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "bal_pac" / bal_name,
        [("00.bin", b""), ("01.ctb", kit.clip_table(bal_clips, SPEED)), ("02.nsbca", bal_nsbca),
         ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_name}])

    pcm_entries = []
    total_pcm_frames = NORMAL_FRAMES * 2
    for bt in range(3):
        nodes = nodes_m if bt == 0 else kit.node_list(f"model/char/pbb/pbb00{bt:02}00.nsbmd")
        j1 = l1_ref if bt == 0 else build_l1_joints(nodes, body_type=bt)
        j2 = l2_ref if bt == 0 else build_l2_joints(nodes, body_type=bt)
        if bt:
            for joints, ref, start, end, beat in (
                (j1, l1_ref, F_CUT2, F_CUT3, T_KICK1),
                (j2, l2_ref, F_CUT3, F_CUT5, T_IMPACT),
            ):
                offset = sub3(right_instep_world(ref, k(beat)), right_instep_world(joints, k(beat)))
                if joints is j1:
                    offset[1] = 0.0
                for f in range(start, end):
                    joints["root"]["t"][f] = add3(joints["root"]["t"][f], offset)
        combined = [
            {"t": j1[n["name"]]["t"] + j2[n["name"]]["t"],
             "r": j1[n["name"]]["r"] + j2[n["name"]]["r"]}
            for n in nodes
        ]
        pcm_nsbca = author.build_nsbca("pcm", total_pcm_frames, combined)
        clips = (
            [(f"{nn}_at_s0", s, e - 1) for nn, s, e in CUTS]
            + [(f"{nn}_at_s1", NORMAL_FRAMES + s, NORMAL_FRAMES + e - 1) for nn, s, e in CUTS]
        )
        pname = f"pcm{ACT}{bt:02d}.pac"
        kit.write_pac(
            DATA / "model" / "char" / "pcm" / pname,
            [("00.bin", b""), ("01.ctb", kit.clip_table(clips, SPEED)), ("02.nsbca", pcm_nsbca),
             ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
        )
        pcm_entries.append({"code": ACT * 100 + bt, "file": pname})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", pcm_entries)

    peng_joints, peng_pos_at = build_penguin_system(impact_pos, shot_curve, shot_tangent)
    peng_nsbmd = art.build_red_arrows_penguin_nsbmd()
    peng_nsbca = author.build_nsbca("out_e10", NORMAL_FRAMES, peng_joints)
    peng_clips = [(f"{nn}_ef", s, e - 1) for nn, s, e in CUTS]
    peng_name = f"eff{ACT * 100 + 10}.pac"
    kit.write_pac(
        DATA / "effect3d" / "eff" / peng_name,
        [("00.efct", EFCT_HEADER), ("01.nsbmd", peng_nsbmd), ("02.ctb", kit.clip_table(peng_clips, SPEED)),
         ("03.nsbca", peng_nsbca), ("04.bin", b""), ("05.bin", b""), ("06.bin", b"")],
    )
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", [{"code": ACT * 100 + 10, "file": peng_name}])

    return l2_ref, impact_pos, launch_dir, shot_curve, shot_tangent, bal_t, bal_s, camera_at, peng_pos_at


# ---------------------------------------------------------------- 3D Effect Animation Builder

class Track:
    def __init__(self, name, nframes, max_alpha=31, scroll_u=0.0, scroll_v=0.0,
                 const_pos=None, const_rot=None):
        self.name = name
        self.max_alpha = max_alpha
        self.scroll_u = scroll_u
        self.scroll_v = scroll_v
        base_t = list(const_pos) if const_pos is not None else [0.0, -500.0, 0.0]
        base_r = const_rot if const_rot is not None else IDENTITY
        self.t = [list(base_t) for _ in range(nframes)]
        self.r = [base_r] * nframes
        self.s = [[0.0, 0.0, 0.0] for _ in range(nframes)]
        self.a = [0] * nframes

    def show(self, f, pos, rot=IDENTITY, sc=1.0, alpha=None):
        self.t[f] = list(pos)
        self.r[f] = rot
        self.s[f] = [sc, sc, sc] if isinstance(sc, (int, float)) else list(sc)
        self.a[f] = self.max_alpha if alpha is None else max(0, min(self.max_alpha, round(alpha)))


def write_effect_pac(slot_num, model_name, nsbmd_bytes, tracks, cuts, nframes, eff_speed=SPEED, eff_kf=KF):
    dec = model.decode(nsbmd_bytes)
    node_names = [n["name"] for n in dec["models"][0]["nodes"][1:]]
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
                                 "data": [round((tr.scroll_u * (ef / eff_kf)) * 4096) for ef in range(nframes)]}
            else:
                mat["transS"] = {"last": nframes, "flags": 48, "const": 0}
            if tr.scroll_v != 0.0:
                mat["transT"] = {"last": nframes, "flags": 0,
                                 "data": [round((tr.scroll_v * (ef / eff_kf)) * 4096) for ef in range(nframes)]}
            else:
                mat["transT"] = {"last": nframes, "flags": 48, "const": 0}
            ta_mats.append(mat)
    nsbta_bytes = (
        nsbta.encode({"format": "nsbta", "version": 1,
                      "anims": [{"name": model_name, "frames": nframes, "flag": 1, "mode": 3, "materials": ta_mats}]})
        if ta_mats else b""
    )
    slot5 = ("05.nsbta", nsbta_bytes) if nsbta_bytes else ("05.bin", b"")

    clips = [(f"{nn}_ef", s, min(nframes - 1, e - 1)) for nn, s, e in cuts]
    fname = f"eff{ACT * 100 + slot_num}.pac"
    kit.write_pac(
        DATA / "effect3d" / "eff" / fname,
        [("00.efct", EFCT_HEADER), ("01.nsbmd", nsbmd_bytes), ("02.ctb", kit.clip_table(clips, eff_speed)),
         ("03.nsbca", nsbca_bytes), ("04.nsbma", nsbma_bytes), slot5, ("06.bin", b"")],
    )
    return {"code": ACT * 100 + slot_num, "file": fname}


def _place_ribbon_seg(track, f, p_head, p_tail, eye, width_sc=1.0, alpha=28.0):
    d = sub3(p_tail, p_head)
    dist = math.sqrt(dot(d, d))
    if dist < 0.8:
        return
    rot = kit.ribbon(p_head, p_tail, eye)
    track.show(f, p_head, rot=rot, sc=[width_sc, dist, 1.0], alpha=alpha)


def build_effect_pacs(l2_joints, impact_pos, launch_dir, shot_curve, shot_tangent, bal_t, bal_s, camera_at, peng_pos_at):
    boot_arc_fn = make_boot_arc_sampler(l2_joints)
    boot_arc_eye = camera_at(k((T_WHIP_START + T_IMPACT) * 0.5))[0]

    def goal_arc_eye_fn(u_mid):
        if u_mid < 0.14:
            return [impact_pos[0] - 44.0, impact_pos[1] + 4.0, impact_pos[2] - 4.0]
        p = shot_curve(u_mid)
        if u_mid < 0.45:
            return [p[0] - 32.0, p[1] + 24.0, p[2] - 80.0]
        return [p[0] - 52.0, p[1] + 22.0, p[2] - 90.0]

    nsbmd1, nsbmd2, eff1_names, eff2_names, boot_slices, goal_slices = art.build_effect_nsbmds(
        boot_arc_fn, boot_arc_eye, N_BOOT_SLICES,
        shot_curve, arc_width, goal_arc_eye_fn, N_GOAL_SLICES,
        n_smoke_segs=N_SMOKE_SEGS,
    )
    eyes = [camera_at(f)[0] for f in range(NORMAL_FRAMES)]

    SCROLL1 = {}
    for pi in range(5):
        for si in range(N_SMOKE_SEGS):
            SCROLL1[f"smk_p{pi}_{si}"] = (0.0, -7.2 - si * 0.8)

    SCROLL2 = {
        "ball_wrap0": (0.0, -13.0), "ball_wrap1": (0.0, -14.5),
        "shot_cone":  (2.4, -14.0),
    }
    for i in range(N_BOOT_SLICES):
        SCROLL2[f"karc_seg{i}"] = (0.0, -9.0)
    for i in range(1, N_GOAL_SLICES):
        SCROLL2[f"arc_seg{i}"] = (0.0, -7.6)

    # Half-rate effects keep the two banks within the Event3D memory budget.
    EFF_KF = KF // 2
    EFF_SPEED = SPEED / 2.0
    EFF_CUTS = [(nn, s // 2, e // 2) for nn, s, e in CUTS]
    EFF_FRAMES = F_END // 2 + 1

    e1 = {nm: Track(nm, EFF_FRAMES, 31, *SCROLL1.get(nm, (0.0, 0.0))) for nm in eff1_names}

    SEG_LAGS = [(0.00, 0.10), (0.09, 0.22), (0.21, 0.36)]

    for ef in range(EFF_FRAMES):
        f = min(NORMAL_FRAMES - 1, ef * 2)
        t = ef / EFF_KF
        eye = eyes[f]

        # 1. Turf eruption puffs in Cut 01
        if T_CUT1 + 0.02 <= t <= T_CUT2 + 0.14:
            u_g = span(t, T_CUT1 + 0.02, T_CUT2 + 0.14)
            for gi, gx, gz in ((0, -14.0, 17.0), (1, 0.0, 26.0), (2, 14.0, 17.0)):
                age = clamp01(u_g * 1.15 - gi * 0.06)
                if age > 0.0:
                    sc = lerp(0.45, 1.55, ease_out(age, 2.0))
                    al = 28.0 * (1.0 - ease_in(span(age, 0.45, 1.0), 1.5))
                    e1[f"gburst_{gi}"].show(
                        ef, [gx, lerp(1.5, 6.5, age), gz],
                        rot=kit.billboard([gx, 4.0, gz], eye, spin=age * 90.0 * (1 if gi % 2 == 0 else -1)),
                        sc=sc, alpha=al,
                    )

        # 2. L1 upward kick flash in Cut 02
        if T_KICK1 - 0.02 <= t <= T_KICK1 + 0.26:
            age = span(t, T_KICK1 - 0.02, T_KICK1 + 0.26)
            kp = KICK_POS
            e1["kick1_burst"].show(
                ef, kp,
                rot=kit.billboard(kp, eye, spin=age * 180.0),
                sc=lerp(0.35, 1.65, ease_out(age, 2.4)),
                alpha=30.0 * (1.0 - ease_in(span(age, 0.45, 1.0), 1.5)),
            )

        if t >= T_CUT2:
            if t < T_CUT3:
                t_floor = T_CUT2
                smoke_w = 1.05
                u_in = ease_out(span(t, T_KICK1 - 0.04, T_KICK1 + 0.12), 1.8)
            elif t < T_CUT4:
                t_floor = T_CUT3
                smoke_w = 1.15
                u_in = ease_out(span(t, T_CUT3, T_CUT3 + 0.12), 1.8)
            else:
                t_floor = T_CUT4
                smoke_w = lerp(1.05, 1.38, smooth(span(t, T_HITSTOP, T_END)))
                u_in = ease_out(span(t, T_CUT4, T_CUT4 + 0.12), 1.8)

            if u_in > 0.01:
                for pi in range(5):
                    for si, (lag0, lag1) in enumerate(SEG_LAGS):
                        t0 = max(t_floor, t - lag0)
                        t1 = max(t_floor, t - lag1)
                        if t0 - t1 < 0.015:
                            continue
                        p0 = peng_pos_at(pi, t0)
                        p1 = peng_pos_at(pi, t1)
                        al = (28.0 - si * 4.5) * u_in
                        _place_ribbon_seg(e1[f"smk_p{pi}_{si}"], ef, p0, p1, eye, width_sc=smoke_w, alpha=al)

    # Constant transforms keep static ribbon slices compact in NSBCA.
    static_tr = {sf["name"]: (sf["origin"], sf["basis"]) for sf in boot_slices + goal_slices}
    e2 = {}
    for nm in eff2_names:
        cp, cr = static_tr.get(nm, (None, None))
        e2[nm] = Track(nm, EFF_FRAMES, 31, *SCROLL2.get(nm, (0.0, 0.0)), const_pos=cp, const_rot=cr)

    sonic_u0 = shot_progress(T_SONIC)
    sonic_p0, sonic_t0 = shot_curve(sonic_u0), shot_tangent(sonic_u0)
    sonic_u1 = shot_progress(T_SECOND_RING)
    sonic_p1, sonic_t1 = shot_curve(sonic_u1), shot_tangent(sonic_u1)

    for ef in range(EFF_FRAMES):
        f = min(NORMAL_FRAMES - 1, ef * 2)
        t = ef / EFF_KF
        eye = eyes[f]
        bp = bal_t[f]

        if T_KICK1 <= t < T_KICK1 + 0.2:
            age = span(t, T_KICK1, T_KICK1 + 0.2)
            e2["impact_rays"].show(
                ef, KICK_POS, rot=kit.billboard(KICK_POS, eye, spin=32.0 * age),
                sc=lerp(0.52, 1.05, ease_out(age)), alpha=31 * (1.0 - age),
            )

        if T_CUT3 <= t < T_HITSTOP + 0.2:
            ankle, leg_rot = right_leg_basis(l2_joints, f)
            ignite = ease_out(span(t, T_CUT3, T_CUT3 + 0.18))
            fade = 1.0 - smooth(span(t, T_HITSTOP, T_HITSTOP + 0.2))
            charge = smooth(span(t, T_WHIP_START, T_IMPACT))
            angle = (t - T_CUT3) * 245.0 + 120.0 * charge
            radius = ignite * (1.08 + 0.32 * charge)
            for i, alpha in enumerate((31, 26)):
                phase = angle + i * 18.0 * math.sin(t * 9.0)
                rot = author.mul3(kit.yaw(phase), leg_rot)
                e2[f"leg_coil{i}"].show(
                    ef, ankle, rot=rot, sc=[radius, ignite, radius], alpha=alpha * ignite * fade,
                )

        if T_WHIP_START - 0.03 <= t <= T_IMPACT + 0.16:
            u_boot = span(t, T_WHIP_START - 0.03, T_IMPACT)
            u_fade = 1.0 - smooth(span(t, T_IMPACT, T_IMPACT + 0.16))
            for sf in boot_slices:
                u0, u1 = sf["u0"], sf["u1"]
                if u_boot <= u0 + 0.005:
                    continue
                grow = clamp01((u_boot - u0) / (u1 - u0))
                age_behind = max(0.0, u_boot - u1)
                a_k = 31.0 * (1.0 - 0.50 * smooth(span(age_behind, 0.40, 0.95))) * u_fade
                e2[sf["name"]].show(ef, sf["origin"], rot=sf["basis"], sc=[1.0, 1.0, max(0.05, grow)], alpha=a_k)

        if T_IMPACT <= t < T_HITSTOP + 0.27:
            age = t - T_IMPACT
            flash = 1.0 - smooth(span(age, 0.0, 0.16))
            release = pulse(t, T_HITSTOP, 0.06, 0.24)
            spread = ease_out(span(age, 0.0, 0.36), 1.8)
            front = unit(sub3(eye, impact_pos))
            e2["impact_rays"].show(
                ef, impact_pos, rot=kit.billboard(impact_pos, eye, spin=age * 80.0),
                sc=0.74 + 0.57 * spread + 0.34 * release, alpha=31 * max(flash, release),
            )
            e2["impact_core"].show(
                ef, add3(impact_pos, scale3(front, 3.0)),
                rot=kit.billboard(impact_pos, eye, spin=-age * 125.0),
                sc=0.78 + 0.44 * spread, alpha=19 * flash + 17 * release,
            )
            normal = unit(lerp3(launch_dir, front, 0.47))
            e2["impact_enso"].show(
                ef, impact_pos, rot=author.mul3(author.euler([0.0, 0.0, age * 260.0]), kit.aim(normal)),
                sc=lerp(0.30, 1.2, spread), alpha=31 * (1.0 - smooth(span(age, 0.14, 0.40))),
            )
            e2["impact_splat"].show(
                ef, add3(impact_pos, [0.0, -2.0, 0.0]), rot=kit.yaw(age * 215.0),
                sc=lerp(0.36, 1.67, spread), alpha=31 * (1.0 - smooth(span(age, 0.18, 0.48))),
            )

        if t >= T_IMPACT:
            u_b = shot_progress(t)
            tang = shot_tangent(u_b) if t >= T_HITSTOP else launch_dir
            u_ign = ease_out(span(t, T_HITSTOP - 0.08, T_HITSTOP + 0.08))
            d_sc = lerp(1.06, 1.52, smooth(span(u_b, 0.14, 0.95)))
            a_wrap = 30.0 * u_ign

            r_wrap0 = author.mul3(author.euler([0.0, 0.0, (t * 960.0) % 360.0]), kit.aim(tang))
            r_wrap1 = author.mul3(author.euler([0.0, 0.0, (-t * 840.0) % 360.0]), kit.aim(tang))
            e2["ball_wrap0"].show(ef, bp, rot=r_wrap0, sc=[d_sc * 1.20, d_sc * 1.20, d_sc * 1.40], alpha=a_wrap)
            e2["ball_wrap1"].show(ef, bp, rot=r_wrap1, sc=[d_sc * 1.30, d_sc * 1.30, d_sc * 1.52], alpha=a_wrap * 0.94)

            rot, size = stroke_head.ball_pose(bp, eye, tang, bal_s[f], BALL_RADIUS, arc_width(u_b))
            e2["ball_head"].show(ef, bp, rot=rot, sc=size, alpha=a_wrap)

            if t >= T_SONIC - 0.04:
                u_cone = ease_out(span(t, T_SONIC - 0.04, T_SONIC + 0.18), 2.0)
                back_rot = kit.aim(scale3(tang, -1.0))
                e2["shot_cone"].show(
                    ef, add3(bp, scale3(tang, 2.5)),
                    rot=author.mul3(author.euler([0.0, 0.0, (t * 740.0) % 360.0]), back_rot),
                    sc=[d_sc * 1.05, d_sc * 1.05, d_sc * 1.25],
                    alpha=28.0 * u_cone,
                )

        if t >= T_CUT3:
            for i in range(2):
                age = ((ef - F_CUT3 // 2 + i * 4) % 8) / 7.0
                glow = smooth(span(age, 0.0, 0.20)) * (1.0 - smooth(span(age, 0.62, 1.0)))
                if t < T_IMPACT:
                    origin = add3(ankle, [0.0, 6.0 * age, 0.0])
                    spread = 0.34 + 0.33 * age
                    rot = kit.yaw(angle + i * 137.5)
                    glow *= ignite
                else:
                    trail = 30.0 * age * smooth(span(t, T_HITSTOP, T_HITSTOP + 0.2))
                    origin = add3(bp, scale3(tang, -trail))
                    spread = d_sc * (0.51 + 0.62 * age)
                    rot = penguin_flight_rot(tang, 310.0 * t + 137.5 * i)
                e2[f"ball_embers{i}"].show(
                    ef, origin, rot=rot, sc=[spread, 1.45, spread], alpha=31 * glow,
                )

        if T_SONIC <= t <= T_SONIC + 0.4:
            u_r0 = span(t, T_SONIC, T_SONIC + 0.4)
            e2["sonic_ring0"].show(
                ef, sonic_p0,
                rot=author.mul3(author.euler([0.0, 0.0, (u_r0 * 220.0) % 360.0]), kit.aim(sonic_t0)),
                sc=lerp(0.42, 1.55, ease_out(u_r0, 2.4)),
                alpha=31.0 * (1.0 - ease_in(span(u_r0, 0.30, 1.0), 1.4)),
            )
        if T_SECOND_RING <= t <= T_CUT6:
            u_r1 = span(t, T_SECOND_RING, T_CUT6)
            e2["sonic_ring1"].show(
                ef, sonic_p1,
                rot=author.mul3(author.euler([0.0, 0.0, (-u_r1 * 240.0) % 360.0]), kit.aim(sonic_t1)),
                sc=lerp(0.42, 1.55, ease_out(u_r1, 2.3)),
                alpha=31.0 * (1.0 - ease_in(span(u_r1, 0.30, 1.0), 1.4)),
            )

        if t >= T_HITSTOP:
            u_ball = shot_progress(t)
            for sf in goal_slices:
                u0, u1 = sf["u0"], sf["u1"]
                if u_ball <= u0 + 0.001:
                    continue
                grow = clamp01((u_ball - u0) / (u1 - u0))
                age_behind = max(0.0, u_ball - u1)
                w_tap = 1.0 - 0.10 * smooth(span(age_behind, 0.58, 0.98))
                a_seg = 31.0 * (1.0 - 0.16 * smooth(span(age_behind, 0.68, 0.99)))
                e2[sf["name"]].show(
                    ef, sf["origin"], rot=sf["basis"],
                    sc=[w_tap, w_tap, max(0.04, grow)],
                    alpha=a_seg,
                )

    entries = [
        write_effect_pac(1, "kpr_eff01", nsbmd1, list(e1.values()), EFF_CUTS, EFF_FRAMES, EFF_SPEED, EFF_KF),
        write_effect_pac(2, "kpr_eff02", nsbmd2, list(e2.values()), EFF_CUTS, EFF_FRAMES, EFF_SPEED, EFF_KF),
    ]
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- Audio Cues & 7-Cut Act Script

SOUND_INDEX = {name: idx for idx, (name, _, _, _) in enumerate(art.REAL_IE3_CUES, 1)}

CUES = [
    (0.0, "summon_rush"),
    (13 / KF, "whistle"),
    (T_CUT1, "turf_burst"),
    (T_KICK1, "kick1_launch"),
    (T_KICK1 + 11 / KF, "penguin_soar"),
    (T_CUT3, "sky_whoosh"),
    (T_WHIP_START, "leg_arc"),
    (T_IMPACT, "kick_smash"),
    (T_IMPACT + 2 / KF, "impact_boom"),
    (T_HITSTOP, "shot_roar"),
    (T_CUT5, "penguin_soar"),
    (T_SONIC, "impact_boom"),
    (T_SECOND_RING, "flame_sweep"),
    (T_CUT6, "shot_roar"),
]


def _cue_events(start, end):
    # Event3D renders contact two display ticks after the corresponding script frame.
    for seconds, sound in CUES:
        frame = k(seconds)
        if start <= frame < end:
            tick = round((frame - start) / SPEED) + 2
            yield tick, f"play_se 2, {SOUND_INDEX[sound]} &"


def _format_at_frames(events):
    return "".join(
        f"        at_frame {tick} {{\n            {stmt}\n        }}\n"
        for tick, stmt in sorted(events, key=lambda x: x[0])
    )


def build_act_script():
    lines = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L5, op_400b()
    set &L2, op_408b(L1, {SLOT}, 0)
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
    load_effect 3, 10
    set_effect_pos 3, 0.0, 0.0, 0.0
    setup_begin &
    load_sprite 0, "mbv_c{SLOT:03d}"
    set_sprite_pos 0, 360, 162
    show_sprite 0, 1
    op_3087 0, 50, 0
    op_3078 L1
    op_3079
    nameplate_create 0, L1, L5
    nameplate_show 1
    setup_end &
    set &L4, sub(op_4005("06_cm"), 12)
    fade_in 1 &"""]

    for nn, start, end in CUTS:
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_at_s1" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
            f'            play_effect_clip 1, "{nn}_ef", 2 &',
            f'            play_effect_clip 2, "{nn}_ef", 2 &',
            f'            play_effect_clip 3, "{nn}_ef", 2 &',
            f'            op_3048 "{nn}_cm" &',
        ]
        ev = list(_cue_events(start, end))
        if nn == "00":
            body.append("            set_effect_mode 0, 0 &")
            body.append("            op_3071 0.0, 0.0, 0.0, 0.0 &")
            body.append("            op_3083 L1, 0, 1 &")
            body.append("            op_3083 L2, 0, 0 &")
            body.append("            op_3081 0, 1 &")
            ev.append((12, "move_sprite 0, 128, 162, 18"))
        elif nn == "02":
            ev.append((round((k(T_KICK1) - start) / SPEED), "op_3077 1 &"))
        elif nn == "03":
            body.append("            op_3083 L1, 0, 0 &")
            body.append("            op_3083 L2, 0, 0 &")
            body.append("            op_3081 0, 0 &")
        elif nn == "04":
            imp_tick = round((T_IMPACT - T_CUT4) * KF / SPEED)
            ev.append((imp_tick, "set_effect_mode 0, 4 &"))
            ev.append((imp_tick, "op_3077 3 &"))
        elif nn == "05":
            body.append("            set_effect_mode 0, 0 &")
            sonic_tick = round((T_SONIC - T_CUT5) * KF / SPEED)
            ev.append((sonic_tick, "op_3077 2 &"))
        elif nn == "06":
            body.append("            set_effect_mode 0, 4 &")
            body.append("            op_3077 2 &")
            ev.append((16, "move_sprite 0, -104, 162, 16"))
        extras = _format_at_frames(ev)
        if nn == "06":
            extras += "        at_frame L4 {\n            fade_out 1\n        }\n"
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extras + "    }")

    lines.append("""    op_3071 0.0, 0.0, 0.0, 0.0 &
    free_player L1, 0
    free_player L2, 0
    free_ball 0
    free_effect 0
    free_effect 1
    free_effect 2
    free_effect 3
    free_sprite 0
    nameplate_destroy
    op_304c
}""")
    return "\n".join(lines) + "\n"


def save_script():
    store = Store()
    text = build_act_script()
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)


# ---------------------------------------------------------------- Name Banner & List Plate

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"


def build_name_images():
    b_kp = kit.cut_glyph(BANNERS / "mbv_c320.png", kit.BANNER_INK, 6, 120)
    b_r  = kit.cut_glyph(BANNERS / "mbv_c451.png", kit.BANNER_INK, 8, 23)

    p_kp = kit.cut_glyph(PLATES / "mbd_c00000320.png", kit.PLATE_INK, 9, 58)
    p_r  = kit.cut_glyph(PLATES / "mbd_c00000451.png", kit.PLATE_INK, 9, 16)
    l_mark = kit.cut_glyph(PLATES / "mbd_c00000451.png", {4}, 59, 67)

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c320.png", [b_kp, b_r], [2])
    bmeta = json.loads((BANNERS / "mbv_c320.json").read_text())
    bmeta["Cells"][0]["w"] = 160
    banner.with_suffix(".json").write_text(json.dumps(bmeta, indent=4) + "\n")
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])

    kit.plate_png(
        PLATES / f"mbd_c{SLOT:08d}.png",
        PLATES / "mbd_c00000451.png",
        [p_kp, p_r],
        [2],
        mark=l_mark,
    )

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
    template = commands[209]
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 7,
        "element": 3,
        "tpCost": 58,
        "power": 99,
        "conditionIdx": 0,
        "partnerCount": 1,
        "partner1Param": 14,
        "partner1Value": PARTNER_MOVE_ID,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 1,
        "growthType": 202,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    written = game.save_commands(commands)

    if player_arg is not None:
        teach.teach_move(player_arg, SLOT, slot_idx=DEFAULT_SLOT, level=1, min_tp=90)
    return written


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true", help="only print timeline & geometry sanity check")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--animation-only", action="store_true", help="preserve player data and nameplates")
    mode.add_argument("--player", default=None, help="unit ID or player name to teach the move to")
    args = ap.parse_args()

    nodes_m = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    l2_ref = build_l2_joints(nodes_m, body_type=0)
    imp, ldir, boot, sc, _ = compute_impact_geometry(l2_ref)
    print(f"Koutei Penguin R ({NAME}) — slot {SLOT}, act {ACT}, bank {SOUND_BANK}")
    print(f"  NORMAL_FRAMES={NORMAL_FRAMES} ({T_END:.2f}s, 7 cuts), partner requires cmd {PARTNER_MOVE_ID} (かえんいっぴつ)")
    print(f"  Sky impact boot={tuple(round(x, 2) for x in boot)}, impact_pos={tuple(round(x, 2) for x in imp)}, launch_dir={tuple(round(x, 2) for x in ldir)}")
    print(f"  Ball at T_CUT5 (u={shot_progress(T_CUT5):.3f}): {tuple(round(x, 2) for x in sc(shot_progress(T_CUT5)))}")
    print(f"  Ball at T_SONIC (u={shot_progress(T_SONIC):.3f}): {tuple(round(x, 2) for x in sc(shot_progress(T_SONIC)))}")
    print(f"  Ball at T_CUT6 (u={shot_progress(T_CUT6):.3f}): {tuple(round(x, 2) for x in sc(shot_progress(T_CUT6)))}")
    if args.dry_run:
        return

    build_effect_pacs(*build_motion_pacs())
    art.install_sound_bank(DATA / "sound", SOUND_BANK)
    save_script()
    if not args.animation_only:
        build_name_images()
        add_hissatsu(args.player)
    print("Done! Build with `ninja -C build ie3ogre.jp.nds` and test via tools/mods/test_hissatsu_debug.py.")


if __name__ == "__main__":
    main()
