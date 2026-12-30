#!/usr/bin/env python3
"""Mod recipe for わがあしもとへ (Waga Ashimoto e): Fire (火) TP 33 Power 36 solo Block hissatsu.

Concept ("the butterfly effect" — flipping fate):
  00 (Normal Dribble Cold Open, 0.00 -> 1.16 s):
     Clean stadium pitch, zero VFX, no banner. The opponent (L1) dribbles forward with Level-5's
     Jibashiri Kaen (pcm102600 + bal10260001) close-control stride, zero foot-skating, and exact
     alternating footstep / ball-touch SFX synced to actual foot plants and ball contacts.
  01 (Sudden Faceplant & Loose Ball, 1.16 -> 2.46 s):
     Wider side-3/4 shot opens on a clean planted stride before the snag; hips overtake the
     planted foot into Kagenui's forward faceplant onto the turf with a clear grass gap to the
     escaping ball.
  02 (Super Close-Up Ball Roll & Foot Stop, 2.46 -> 3.64 s):
     Ultra-close ground-level tracking shot follows the rolling ball across the grass until the
     user's (L2) right boot drops smoothly into frame and pins it flush on top. Compact rubber
     knock stands alone for 150 ms before a crystalline high bell note and 「わがあしもとへ」.
  03 (Zoom-Out Reveal & Morpho Butterfly Swarm, 3.64 -> 6.84 s):
     Smoothly zooms out to a serene full-body hold with subtle chin lift as 10 articulated 3D
     Morpho butterflies (led by one rising from near the boot) gently fade & glow into view.

Usage: .venv/bin/python tools/mods/waga_ashimoto.py [--dry-run] [--player UNIT_OR_NAME]; then `make mod`.
"""

import argparse
import math
import random
import struct
import zlib

import death_bloom as db
import hissatsu_kit as kit
import teach_move as teach
import waga_ashimoto_art as art
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    apply3,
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
    transpose,
    unit,
)

from actscript.store import Store  # noqa: E402
from effects import nsbma  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author, effectmodel  # noqa: E402

SLOT = 478
ACT = 109880
NAME = "わがあしもとへ"
DESCRIPTION = "[火/ひ]\u3000ＴＰ３３\u3000[１人/ひとり]\nディフェンス[技/わざ]"
DEFAULT_PLAYER = 5      # くりまつ (Fire DF on starting Raimon / Inazuma Japan)
DEFAULT_SLOT = 1        # Replaces すいせいシュート; keeps まぼろしドリブル & ディフェンスプラス
SOUND_BANK = "3D_9880"

KF = 30
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


# ---------------------------------------------------------------- master timeline (seconds)

T_CUT0 = 0.00
T_TAP1 = 0.34           # Opponent first normal dribble touch
T_TAP2 = 0.68           # Opponent second normal dribble touch
T_CUT1 = 26 / KF        # Cut 01: exact frame boundary -> wider side-3/4 angle -> trip & faceplant
T_TRIP = 34 / KF        # Mid-stride catch on nothing -> hips overtake planted foot
T_FACEPLANT = 45 / KF   # SPLAT flat on face onto the turf (Kagenui f133)
T_BOUNCE_END = 52 / KF  # Settles flat on grass
T_CUT2 = 62 / KF        # Cut 02: super close-up camera on rolling ball
T_FOOT_LIFT = 68 / KF   # User lifts right foot effortlessly above approaching ball
T_FOOT_DROP = 75 / KF   # User lowers cleat squarely down onto ball
T_STOP = 80 / KF        # DEAD STOP! Sole pins ball (compact rubber knock -> high bell note + banner)
T_CUT3 = 97 / KF        # Cut 03: bold low-angle hero reveal & Morpho butterfly swarm
T_ZOOM_DONE = 123 / KF  # Full-body heroic framing reached; subtle chin lift settles
T_END = 145 / KF        # Tight, kinetic hero hold with sweeping camera & wind-blown hair

CUT_TIMES = [
    ("00", T_CUT0, T_CUT1),
    ("01", T_CUT1, T_CUT2),
    ("02", T_CUT2, T_CUT3),
    ("03", T_CUT3, T_END),
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2] + 1

BALL_RADIUS = 2.0
BALL_STOP_Z = 32.0
BALL_STOP_POS = [0.0, BALL_RADIUS, BALL_STOP_Z]


# ---------------------------------------------------------------- Level-5 Jibashiri Kaen (dribble) & Kagenui (faceplant) samplers

_JIBASHIRI_CACHE = {}
_JIBASHIRI_BALL_CACHE = None
_KAGENUI_CACHE = {}
JIBA_F0 = 71.0
JIBA_FPS = 15.0  # Exact authored speed 0.25 at 60 fps -> 1:1 zero-skate stride velocity!
JIBA_F_TRIP = JIBA_F0 + JIBA_FPS * T_TRIP  # 92.6 (right after R plant #3 at f91..93!)


def _load_jibashiri(body_type):
    if body_type not in _JIBASHIRI_CACHE:
        from nitro import api
        _JIBASHIRI_CACHE[body_type] = api.motion_json(f"model/char/pcm/pcm102600{body_type:02d}.pac/02.nsbca")["anims"][0]
    return _JIBASHIRI_CACHE[body_type]


def _load_jibashiri_ball():
    global _JIBASHIRI_BALL_CACHE
    if _JIBASHIRI_BALL_CACHE is None:
        from nitro import api
        _JIBASHIRI_BALL_CACHE = api.motion_json("model/pac/bal_pac/bal10260001.pac/02.nsbca")["anims"][0]
    return _JIBASHIRI_BALL_CACHE


def _load_kagenui(body_type):
    if body_type not in _KAGENUI_CACHE:
        from nitro import api
        _KAGENUI_CACHE[body_type] = api.motion_json(f"model/char/pcm/pcm102080{body_type:02d}.pac/02.nsbca")["anims"][0]
    return _KAGENUI_CACHE[body_type]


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


def _jiba_anchor(body_type=0):
    """Anchor offsets mapping Jibashiri Kaen's -Z run 1:1 (exact rigid 180° Y-rotation) onto world +Z
    with the runner reaching world z = -11.5 at T_TRIP (zero foot skating on all 3 body types!)."""
    jib = _load_jibashiri(body_type)
    rt_t = jib["joints"][0].get("t")
    w_t = jib["joints"][2].get("t")
    rt_trip = _sample_channel(rt_t, JIBA_F_TRIP, [0.0, 0.0, 0.0])
    w_samples = [_sample_channel(w_t, JIBA_F0 + i, [0.0, 11.4, 0.0])[0] for i in range(23)]
    wx_mean = sum(w_samples) / len(w_samples)
    return rt_trip[0], rt_trip[2], wx_mean


def _opp_world_z(t, body_type=0):
    """Exact world +Z of the opponent root: 1:1 rigid Jibashiri Kaen velocity before T_TRIP, then
    stumble forward into Kagenui's turf faceplant at z = -4.5 -> -3.0."""
    if t < T_TRIP:
        jib = _load_jibashiri(body_type)
        _, rt_z_trip, _ = _jiba_anchor(body_type)
        jf = JIBA_F0 + JIBA_FPS * t
        rt_z = _sample_channel(jib["joints"][0].get("t"), jf, [0.0, 0.0, 0.0])[2]
        return (rt_z_trip - rt_z) - 11.5
    if t < T_FACEPLANT:
        u = span(t, T_TRIP, T_FACEPLANT)
        return lerp(-11.5, -4.5, ease_out(u, 1.5))
    u = ease_out(span(t, T_FACEPLANT, T_BOUNCE_END), 2.0)
    return lerp(-4.5, -3.0, u)


# ---------------------------------------------------------------- ball trajectory & spin

def _jiba_ball_pos(t):
    """Exact rigid 180° Y-rotated Jibashiri Kaen ball (bal10260001) aligned 1:1 with pcm10260000:
    genuine velocity impulse & lift on right-foot contacts (k=8 @ 0.533 s, k=18 @ 1.200 s), zero overlap!"""
    ba = _load_jibashiri_ball()
    rx0, rt_z_trip0, wx_mean0 = _jiba_anchor(0)
    bf = 1.0 + JIBA_FPS * t
    bp = _sample_channel(ba["joints"][2].get("t"), bf, [rx0, 1.30, rt_z_trip0])
    # Rigid 180° rotation around Y matching opponent's world frame:
    # In Jibashiri: world_x_runner = rx0 - wx_mean0; rotating 180° flips both x and z identically!
    x = -(bp[0] - (rx0 - wx_mean0))
    y = BALL_RADIUS + max(0.0, bp[1] - 1.30273)
    z = (rt_z_trip0 - bp[2]) - 11.5
    return [x, y, z]


def ball_path(t):
    if t < T_TRIP:
        return _jiba_ball_pos(t)

    if t < T_STOP:
        # Seamless escape straight from Jibashiri's ball state at T_TRIP (already cleanly ahead of runner!)
        # Ease-out (1 - u)^1.65 keeps a clear green grass strip ahead of the faceplanted attacker!
        start = _jiba_ball_pos(T_TRIP)
        u = span(t, T_TRIP, T_STOP)
        progress = 1.0 - (1.0 - u) ** 1.65
        z = lerp(start[2], BALL_STOP_Z, progress)
        x = lerp(start[0], 0.0, smooth(span(u, 0.0, 0.55)))
        # Settle smoothly from start[1] onto turf (y = BALL_RADIUS) over the first 0.22 s
        y = lerp(start[1], BALL_RADIUS, smooth(span(t, T_TRIP, T_TRIP + 0.22)))
        return [x, y, z]

    return list(BALL_STOP_POS)


def ball_track():
    positions = [ball_path(f / KF) for f in range(FRAMES)]
    spin, scale = [], []
    angle = 0.0
    prev_z = positions[0][2]
    for f in range(FRAMES):
        t = f / KF
        z = positions[f][2]
        if t < T_STOP:
            dz = max(0.0, z - prev_z)
            # True physical rolling angular displacement (degrees = dz / R * 180 / pi)
            angle += (dz / BALL_RADIUS) * (180.0 / math.pi)
        prev_z = z
        spin.append(author.euler([angle % 360.0, 0.0, 0.0]))

        # Crisp volume-preserving rubber pancake squash right when the user's cleat pins the ball
        scale.append(kit.ball_impact_scale(t, T_STOP + 0.02, squash=1.62, stretch=1.12, hold=0.14, launch_dur=0.12, axis="y"))
    return positions, spin, scale


# ---------------------------------------------------------------- player skeleton helpers

def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    leg = -t["leg2L"][1] - t["leg3L"][1]
    waist_y = t["waist"][1]
    scale = leg / 8.82
    return {
        "leg": leg,
        "waist_y": waist_y,
        "scale": scale,
        "hip_x": abs(t["leg1L"][0]),
        "hip_y_off": t["leg1L"][1],
    }


def arm(side, down, forward, elbow=24):
    """Shoulder lowered `down` deg from T-pose and swung `forward` deg, elbow bent `elbow` deg."""
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0, sign * forward, sign * down], f"arm2{side}": [0, sign * elbow, 0]}


def arms(left, right):
    return {**arm("L", *left), **arm("R", *right)}


def look_at(joints, f, target):
    chest_world = author.mul3(author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f]), joints["root"]["r"][f])
    head = kit.world_point(joints, ["head", "chest", "waist", "root"], f)
    want = kit.aim(sub3(target, head))
    return author.mul3(want, transpose(chest_world))


# ---------------------------------------------------------------- L1: Opponent (Jibashiri Kaen Dribble -> Kagenui Faceplant!)

def opp_root_z(t):
    return _opp_world_z(t, 0)


def opponent_track(body_nodes, body_type=0):
    """0.00 -> T_TRIP: rigid 1:1 Jibashiri Kaen close-control dribble (pcm102600) with zero foot-skating
    and authentic natural waist sway/head motion.
    T_TRIP -> T_CUT2: seamless transition into Kagenui's (pcm102080) iconic forward faceplant!"""
    jib = _load_jibashiri(body_type)
    kag = _load_kagenui(body_type)
    j_joints = jib["joints"]
    k_joints = kag["joints"]
    _, _, wx_mean = _jiba_anchor(body_type)

    joints = {}
    for node in body_nodes:
        joints[node["name"]] = {"t": [list(node["t"]) for _ in range(FRAMES)], "r": [node["r"]] * FRAMES}

    flip_yaw = kit.yaw(180.0)
    # In Jibashiri Kaen (00_at_s0), root.r = yaw(180) runs along -Z; rotating the whole scene 180° sets
    # root.r = IDENTITY (facing +Z!). In Kagenui (01/02_at_s0), root.r = IDENTITY runs along -Z, so we
    # rotate Kagenui's waist by yaw(180) locally so BOTH motions share root.r = IDENTITY seamlessly!
    T_BLEND0 = T_TRIP
    T_BLEND1 = T_TRIP + 0.16  # 1.60 s: smooth snag pitch from Jibashiri R-plant -> Kagenui faceplant entry

    for f in range(FRAMES):
        t = f / KF
        oz = _opp_world_z(t, body_type)
        joints["root"]["t"][f] = [0.0, 0.0, oz]
        joints["root"]["r"][f] = IDENTITY

        if t < T_BLEND0:
            jf = JIBA_F0 + JIBA_FPS * t
            kf_src, wb = 126.0, 0.0
        elif t < T_BLEND1:
            u = span(t, T_BLEND0, T_BLEND1)
            jf = JIBA_F_TRIP + JIBA_FPS * (t - T_BLEND0) * 0.45
            kf_src = lerp(128.5, 130.5, u)
            wb = smooth(u)
        elif t < T_CUT2:
            jf = JIBA_F_TRIP
            if t < T_FACEPLANT:
                kf_src = lerp(130.5, 133.5, span(t, T_BLEND1, T_FACEPLANT))
            else:
                kf_src = lerp(133.5, 155.0, span(t, T_FACEPLANT, T_CUT2))
            wb = 1.0
        else:
            jf = JIBA_F_TRIP
            kf_src = 155.0
            wb = 1.0

        groan = smooth(span(t, T_CUT2, T_CUT2 + 0.14)) if t >= T_CUT2 else 0.0
        g_phase = max(0.0, t - T_CUT2)
        g_lift = math.sin(g_phase * 6.2)
        g_push = math.cos(g_phase * 6.2)

        for ji, node in enumerate(body_nodes):
            name = node["name"]
            if ji == 0:
                continue
            jj = j_joints[ji]
            kj = k_joints[ji]

            rj = _sample_channel(jj.get("r"), jf, node["r"], is_rot=True)
            rk = _sample_channel(kj.get("r"), kf_src, node["r"], is_rot=True)
            if name == "waist":
                # Kagenui runs along -Z with identity root; apply yaw(180) to Kagenui's waist so it faces +Z!
                rk = author.mul3(rk, flip_yaw)
            rot = rj if wb <= 0.0 else (rk if wb >= 1.0 else blend_rotation(rj, rk, wb))
            if groan > 0.0:
                if name == "waist":
                    rot = author.mul3(author.euler([11.0 * groan * g_lift, 9.0 * groan * g_push, 7.0 * groan * g_lift]), rot)
                elif name == "chest":
                    rot = author.mul3(author.euler([-16.0 * groan * (0.5 + 0.5 * g_lift), 12.0 * groan * g_push, 6.0 * groan * g_lift]), rot)
                elif name == "head":
                    rot = author.mul3(author.euler([-16.0 * groan * g_lift, 18.0 * groan * g_push, 7.0 * groan * g_lift]), rot)
                elif name in ("arm1L", "arm1R"):
                    s_arm = 1.0 if name.endswith("L") else -1.0
                    rot = author.mul3(author.euler([18.0 * groan * g_push, s_arm * 14.0 * groan * g_lift, s_arm * 16.0 * groan * g_push]), rot)
                elif name in ("arm2L", "arm2R", "leg2L", "leg2R"):
                    rot = author.mul3(author.euler([16.0 * groan * g_lift, 0.0, 0.0]), rot)
                elif name in ("hailL", "hairR", "hair_buck", "mant1", "mant2"):
                    rot = author.mul3(author.euler([14.0 * groan * math.sin(g_phase * 10.5), 0.0, 0.0]), rot)
            joints[name]["r"][f] = rot

            if name == "waist":
                tj = _sample_channel(jj.get("t"), jf, node["t"])
                tk = _sample_channel(kj.get("t"), kf_src, node["t"])
                # Preserve Jibashiri's exact natural waist sway & stride Z (subtract only body-type mean X!)
                wj = [tj[0] - wx_mean, tj[1], tj[2]]
                wk = [0.0, tk[1] + 0.45 * groan * (0.5 + 0.5 * g_lift), 0.0]
                joints[name]["t"][f] = wj if wb <= 0.0 else (wk if wb >= 1.0 else lerp3(wj, wk, wb))
            else:
                tj = _sample_channel(jj.get("t"), jf, node["t"])
                tk = _sample_channel(kj.get("t"), kf_src, node["t"])
                joints[name]["t"][f] = tj if wb <= 0.0 else (tk if wb >= 1.0 else lerp3(tj, tk, wb))

    # Foot-lock planted feet during the Jibashiri dribble (0..T_TRIP) so planted-foot Z drift is < 0.2 u!
    n_drib = k(T_TRIP)
    for side in ("L", "R"):
        chain = ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"]
        pts = [kit.world_point(joints, chain, f) for f in range(n_drib)]
        # Find contiguous ground-stance spans (ankle y < 2.55)
        stances, cur = [], []
        for f, p in enumerate(pts):
            if p[1] < 2.55:
                cur.append(f)
            elif cur:
                stances.append(cur)
                cur = []
        if cur:
            stances.append(cur)
        for st in stances:
            if len(st) < 2:
                continue
            mid = st[len(st) // 2]
            anchor_x, anchor_z = pts[mid][0], pts[mid][2]
            for f in st:
                # Preserve foot's natural Y roll while locking world X/Z dead-solid to the turf!
                rt_t = joints["root"]["t"][f]
                target_local = [anchor_x - rt_t[0], pts[f][1], anchor_z - rt_t[2]]
                # Preserve original foot orientation in root space
                _, shin = kit.leg_frames(joints, side, f)
                foot_orig = author.mul3(joints["leg3" + side]["r"][f], shin)
                kit.place_foot(joints, side, f, target_local, weight=0.92, foot_frame=foot_orig)

    return [joints[node["name"]] for node in body_nodes]


# ---------------------------------------------------------------- L2: User / Defender (Calm Foot-Stop & Morpho Reveal!)

def user_root_z(rig):
    """Distance behind BALL_STOP_Z scaled to leg length so Small, Medium, and Large players all
    rest their right cleat comfortably & naturally on top of the stopped ball!"""
    return BALL_STOP_Z + 3.05 + 0.25 * rig["leg"]


def user_track(body_nodes):
    rig = body_rig(body_nodes)
    joints = {}
    for node in body_nodes:
        joints[node["name"]] = {"t": [list(node["t"]) for _ in range(FRAMES)], "r": [node["r"]] * FRAMES}

    node_r = {n["name"]: n["r"] for n in body_nodes}
    base_waist_y = rig["waist_y"]
    uz = user_root_z(rig)
    # Align user's right hip directly behind world x=0 (facing -Z, local -hip_x maps to world +hip_x,
    # so placing root at world x = -hip_x aligns the right leg straight onto the ball with ZERO knee twist!)
    ux = -rig["hip_x"] * 0.90

    # User faces -Z (towards the incoming ball & camera): root_yaw = 180 deg!
    user_keys = [
        # Poised athletic ready stance watching the attacker approach
        (0.00,               {"waist": [4, 10, -2],  "chest": [3, -10, 2],  "head": [8, -4, 0],   **arms((74, 6, 22),  (74, 6, 22))}),
        (T_CUT1,             {"waist": [7, 4, 2],    "chest": [5, -6, -1],  "head": [11, 2, 0],   **arms((70, 12, 28), (68, 10, 26))}),
        (T_FACEPLANT,        {"waist": [2, -6, 3],   "chest": [0, 6, -2],   "head": [14, 0, -2],  **arms((72, 6, 20),  (66, 16, 32))}),
        (T_FOOT_LIFT,        {"waist": [8, 8, -3],   "chest": [5, -8, 2],   "head": [16, -2, 0],  **arms((64, 18, 36), (62, 16, 30))}),
        # Expressive weight-shift & balance lean as right cleat lifts and stamps cleanly onto the ball
        (T_FOOT_DROP,        {"waist": [14, -10, 5], "chest": [7, 9, -4],   "head": [18, -4, 2],  **arms((54, 26, 44), (56, 22, 34))}),
        (T_STOP,             {"waist": [10, -14, 6], "chest": [4, 12, -5],  "head": [15, -3, 2],  **arms((60, 22, 40), (52, 20, 32))}),
        # Cut 03 Bold Hero Reveal: confident shoulder turn, relaxed poise flourish, cool chin lift!
        (T_CUT3 + 0.14,      {"waist": [10, -18, 5], "chest": [-5, 16, -4], "head": [6, -6, -2],   **arms((62, 26, 48), (52, 16, 30))}),
        (T_CUT3 + 0.52,      {"waist": [2, 6, -3],   "chest": [-10, -4, 3], "head": [-4, -8, -4],  **arms((44, 38, 66), (66, -4, 18))}),
        (T_ZOOM_DONE + 0.16, {"waist": [8, -16, 5],  "chest": [-12, 16, -4],"head": [-14, -4, -4], **arms((58, 20, 44), (46, 26, 48))}),
        (T_END,              {"waist": [1, 4, -2],   "chest": [-4, -6, 2],  "head": [-8, 2, 0],    **arms((70, 10, 28), (62, 6, 20))}),
    ]
    tracked_names = ["waist", "chest", "head", "arm1L", "arm2L", "arm1R", "arm2R"]
    euler = {
        name: kit.pose_track([(k(sec), pose[name]) for sec, pose in user_keys], FRAMES)
        for name in tracked_names
    }

    # Active athletic poise & breathing micro-motion so L2 never reads as a frozen statue
    for f in range(FRAMES):
        t = f / KF
        breath = math.sin(t * 6.0)
        sway_c = math.cos(t * 6.0)
        euler["waist"][f][1] += 4.5 * sway_c
        euler["chest"][f][0] += 5.0 * breath
        euler["arm1L"][f][2] -= 6.5 * breath
        euler["arm1R"][f][2] += 6.5 * sway_c

    for name in tracked_names:
        joints[name]["r"] = [author.mul3(author.euler(v), node_r[name]) for v in euler[name]]

    # Wind-reactive secondary hair & cape motion across all cuts (calm breeze -> cleat-stop snap -> Morpho draft)
    for jname, phase_off in (("hailL", 0.0), ("hairR", 1.1), ("hair_buck", 2.0), ("mant1", 0.5), ("mant2", 1.5)):
        if jname not in joints:
            continue
        base_r = node_r[jname]
        for f in range(FRAMES):
            t = f / KF
            stop_gust = 24.0 * pulse(t, T_STOP + 0.05, 0.06, 0.28)
            rev_wind = 18.0 * smooth(span(t, T_CUT3, T_CUT3 + 0.25))
            breeze = 9.0 + rev_wind + stop_gust
            ang_x = -0.35 * breeze + breeze * math.sin(t * 9.5 + phase_off)
            ang_z = 0.25 * breeze * math.cos(t * 7.2 + phase_off)
            joints[jname]["r"][f] = author.mul3(author.euler([ang_x, 0.0, ang_z]), base_r)

    # Root position & expressive weight-shift on waist height
    user_rot = kit.yaw(180.0)
    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = [ux, 0.0, uz]
        joints["root"]["r"][f] = user_rot
        shift = smooth(span(t, T_FOOT_LIFT, T_STOP + 0.12))
        stomp_dip = 0.85 * pulse(t, T_STOP + 0.03, 0.05, 0.18)
        dip = (0.45 + 0.30 * (1.0 - rig["scale"])) * shift + stomp_dip
        breath_y = 0.22 * math.sin(t * 5.2)
        sway_x = 0.25 * math.sin(t * 4.4)
        joints["waist"]["t"][f] = [0.32 * rig["scale"] * shift + sway_x, base_waist_y - dip + breath_y, 0.0]

    # Exact leg IK for BOTH feet (in root-local coordinates where +Z points toward BALL_STOP_Z!):
    ball_local_z = uz - BALL_STOP_Z
    # Ball center is at y = BALL_RADIUS (2.0), top of ball is y = 4.0 -> ankle at y = 5.65 places
    # the bottom of the cleat sole FLUSH on top of the ball with zero clipping!
    ball_top_ankle_y = 2.0 * BALL_RADIUS + 1.65

    left_plant = [rig["hip_x"] + 0.85 * rig["scale"], 1.52, -1.25 * rig["scale"]]
    right_stand = [-rig["hip_x"] * 0.90, 1.52, 0.10 * rig["scale"]]
    right_lifted = [-rig["hip_x"] * 0.90, ball_top_ankle_y + 2.55, ball_local_z - 0.65]
    right_on_ball = [-rig["hip_x"] * 0.90, ball_top_ankle_y, ball_local_z - 0.15]

    for f in range(FRAMES):
        t = f / KF
        # Planted left foot: solidly planted back & clear of the Cut 02 rolling ball close-up
        kit.place_foot(joints, "L", f, left_plant, foot_frame=author.euler([0.0, 12.0, 0.0]))

        # Right foot: calm stand -> effortless lift -> crisp step straight down onto ball crown -> hold!
        if t < T_FOOT_LIFT:
            r_target = right_stand
            r_foot_rot = author.euler([0.0, -4.0, 0.0])
        elif t < T_FOOT_DROP:
            u = ease_out(span(t, T_FOOT_LIFT, T_FOOT_DROP), 1.8)
            r_target = lerp3(right_stand, right_lifted, u)
            r_target[1] += 0.45 * math.sin(math.pi * u)
            r_foot_rot = author.euler([lerp(0.0, 14.0, u), -4.0, 0.0])
        elif t < T_STOP:
            u = ease_in(span(t, T_FOOT_DROP, T_STOP), 1.7)
            r_target = lerp3(right_lifted, right_on_ball, u)
            r_foot_rot = author.euler([lerp(14.0, 5.0, u), -3.0, 0.0])
        else:
            sq = pulse(t, T_STOP + 0.03, 0.03, 0.13)
            r_target = [right_on_ball[0], right_on_ball[1] - 0.30 * sq, right_on_ball[2]]
            r_foot_rot = author.euler([5.0, -3.0, 0.0])
        kit.place_foot(joints, "R", f, r_target, foot_frame=r_foot_rot)

    # Head gaze: watches rolling ball approach in Cut 02, then turns coolly toward camera + subtle chin lift in Cut 03!
    for f in range(FRAMES):
        t = f / KF
        if t < T_CUT3:
            gaze = ball_path(t)
            w = 0.55 * smooth(span(t, T_CUT2, T_CUT2 + 0.20))
        else:
            # Blend from watching ball -> camera, then ease off gaze weight slightly so the subtle chin lift reads!
            u = smooth(span(t, T_CUT3 + 0.10, T_ZOOM_DONE - 0.15))
            lift = smooth(span(t, T_ZOOM_DONE - 0.15, T_ZOOM_DONE + 0.35))
            cam_eye, _ = camera_at(t)
            gaze_high = add3(cam_eye, [0.0, 7.5 * lift, 0.0])
            gaze = lerp3(BALL_STOP_POS, gaze_high, u)
            w = lerp(0.70, 0.42, lift)
        if w > 1e-3:
            joints["head"]["r"][f] = blend_rotation(joints["head"]["r"][f], look_at(joints, f, gaze), w)

    return [joints[node["name"]] for node in body_nodes]


def player_nsbca(body_nodes, body_type=0):
    tracks = [opponent_track(body_nodes, body_type), user_track(body_nodes)]
    return author.build_nsbca(
        "pcm",
        2 * FRAMES,
        [{"t": a["t"] + b["t"], "r": a["r"] + b["r"]} for a, b in zip(*tracks)],
    )


# ---------------------------------------------------------------- camera choreography

def _impact_jolt(f_idx, beat_f, eye_amp, look_amp, decay=2.4, length=8):
    ed, ld = kit.shake_dual(f_idx, beat_f, eye_amp, look_amp, decay=decay, length=length)
    dt = f_idx - beat_f
    if 0.0 <= dt <= length:
        env = math.exp(-dt / decay)
        alt = 1.0 if int(round(f_idx)) % 2 == 0 else -1.0
        ed = add3(ed, [alt * eye_amp * 0.48 * env, -alt * eye_amp * 0.36 * env, 0.0])
        ld = add3(ld, [-alt * look_amp * 0.42 * env, alt * look_amp * 0.35 * env, 0.0])
    return ed, ld


def camera_at(t):
    b = ball_path(t)
    eps = 1e-4

    # Cut 00: Dynamic front-3/4 dribble tracking shot with clean headroom
    if t < T_CUT1 - eps:
        u = span(t, T_CUT0, T_CUT1)
        oz = opp_root_z(t)
        eye = [lerp(18.0, 14.0, u), lerp(12.8, 11.4, u), oz + lerp(36.0, 31.0, u)]
        target = [0.0, lerp(11.6, 10.8, u), oz + 2.5]
        return eye, target

    # Cut 01: Wider side-3/4 camera keeping tall attacker inside frame -> snag -> faceplant with dual shake
    if t < T_CUT2 - eps:
        u = span(t, T_CUT1, T_CUT2)
        oz = opp_root_z(t)
        ed, ld = _impact_jolt(t * KF, T_FACEPLANT * KF, 2.6, 1.7, decay=2.5, length=9)
        pan = smooth(span(t, T_FACEPLANT - 0.04, T_CUT2))
        eye = [
            lerp(-40.5, -30.0, u) + ed[0],
            lerp(13.8, 8.8, u) + ed[1],
            lerp(oz + 12.0, b[2] + 4.5, pan) + ed[2],
        ]
        target = [
            0.0 + ld[0],
            lerp(11.4, 4.4, smooth(span(t, T_TRIP, T_FACEPLANT + 0.08))) + ld[1],
            lerp(oz + 4.5, lerp(oz + 5.0, b[2], 0.72), pan) + ld[2],
        ]
        return eye, target

    # Cut 02: Super close ground-level tracking shot on rolling ball -> cleat pins it dead with dual impact shake
    if t < T_CUT3 - eps:
        u_roll = span(t, T_CUT2, T_STOP)
        u_hold = smooth(span(t, T_STOP, T_CUT3))
        ed, ld = _impact_jolt(t * KF, T_STOP * KF, 2.1, 1.4, decay=2.2, length=8)
        eye = [
            lerp(11.2, 9.2, u_roll) + lerp(0.0, 2.4, u_hold) + ed[0],
            lerp(3.0, 3.6, u_roll) + lerp(0.0, 0.9, u_hold) + ed[1],
            b[2] - lerp(7.2, 9.2, u_roll) - lerp(0.0, 3.0, u_hold) + ed[2],
        ]
        target = [
            0.0 + ld[0],
            lerp(2.2, 3.8, smooth(span(t, T_FOOT_DROP - 0.08, T_STOP + 0.08))) + ld[1],
            b[2] + lerp(0.2, 0.8, u_hold) + ld[2],
        ]
        return eye, target

    # Cut 03: BOLD REAL CUT (opposite low-angle hero sweep) pulling out smoothly through the Morpho swarm!
    u_zoom = ease_out(span(t, T_CUT3, T_ZOOM_DONE), 1.85)
    u_drift = span(t, T_ZOOM_DONE, T_END)

    start_eye = [-19.5, 4.6, BALL_STOP_Z - 14.5]
    end_eye = [-13.5, 13.6, BALL_STOP_Z - 42.0]
    eye = lerp3(start_eye, end_eye, u_zoom)
    eye[0] += lerp(0.0, 12.5, u_drift)
    eye[1] += lerp(0.0, 2.0, u_drift)
    eye[2] += lerp(0.0, -6.5, u_drift)

    start_tgt = [0.0, 4.6, BALL_STOP_Z + 1.2]
    end_tgt = [-0.8, 11.6, BALL_STOP_Z + 3.6]
    target = lerp3(start_tgt, end_tgt, u_zoom)
    target[1] += lerp(0.0, 0.8, u_drift)
    return eye, target


def camera_roll(t):
    eps = 1e-4
    if t < T_CUT1 - eps:
        return lerp(-6.5, -9.5, span(t, T_CUT0, T_CUT1))
    if t < T_CUT2 - eps:
        return lerp(8.5, -14.5, smooth(span(t, T_CUT1, T_FACEPLANT + 0.06))) + 3.0 * pulse(t, T_FACEPLANT, 0.04, 0.20)
    if t < T_CUT3 - eps:
        return lerp(11.0, -15.5, smooth(span(t, T_CUT2, T_STOP + 0.04))) + 2.5 * pulse(t, T_STOP, 0.04, 0.16)
    return lerp(15.0, 5.5, smooth(span(t, T_CUT3, T_END)))


# ---------------------------------------------------------------- effects (Morpho butterflies + fate-flip atmosphere!)

EFF_INNER_BF = 1   # 7 hero 3D articulated Morpho butterflies orbiting close around user's head/torso/ball
EFF_OUTER_BF = 2   # 7 outer/parallax 3D articulated Morpho butterflies spiraling wider & gliding through frame
EFF_ATMOS = 3      # Subtle twilight-blue fate veil, blue-white ripples, scale motes, fate glint & turf dust
EFFECTS = (EFF_INNER_BF, EFF_OUTER_BF, EFF_ATMOS)
HIDDEN = [0.0, 0.0, 0.0]


def square(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size / 2.0
    return [[((-h, -h, 0), (0, 1), colour), ((h, -h, 0), (1, 1), colour),
             ((h, h, 0), (1, 0), colour), ((-h, h, 0), (0, 0), colour)]]


def ground_quad(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size / 2.0
    return [[((-h, 0, -h), (0, 1), colour), ((h, 0, -h), (1, 1), colour),
             ((h, 0, h), (1, 0), colour), ((-h, 0, h), (0, 0), colour)]]


class Part:
    def __init__(self, name, texture, polygons, poly_id, **material):
        self.name = name
        self.texture = texture
        self.polygons = polygons
        self.poly_id = poly_id
        self.material = material
        self.t = [[0.0, 0.0, 0.0] for _ in range(FRAMES)]
        self.r = [IDENTITY] * FRAMES
        self.s = [HIDDEN] * FRAMES
        self.alpha = [0] * FRAMES

    def show(self, f, t, r, s, alpha):
        self.t[f] = list(t)
        self.r[f] = r
        self.s[f] = [s, s, s] if isinstance(s, (int, float)) else list(s)
        self.alpha[f] = max(0, min(31, round(alpha)))

    def billboard(self, f, t, eye, size, alpha, spin=0.0):
        self.show(f, t, kit.billboard(t, eye, spin), [size, size, 1.0], alpha)


# 14 carefully choreographed 3D Morpho butterflies surrounding the user (matching the sketch!)
# Each spec: (born_delay, radius, y_base, y_rise, orbit_deg0, orbit_speed_deg, bob_amp, flap_hz, phase, scale, pitch_bias)
# Center of orbit is around the user at [0.0, 0.0, BALL_STOP_Z + 3.6]
# 10 curated 3D Morpho butterflies — airy, spacious distribution across low/mid/high/background
# (zero clumping, zero face/body overlap, zero TP-bar crop). Already mid-flight at full wingspan,
# subtly fading & glowing into view ("ohhh... he was activating his ability!").
USER_CENTER_Z = BALL_STOP_Z + 3.8

INNER_BUTTERFLIES = [
    ("lead", 0.02,  -4.8,  5.6, BALL_STOP_Z - 0.6,  -10.4, 16.2, USER_CENTER_Z - 1.2, 6.2, 0.0, 1.12, 24.0),
    ("orb",  0.12,  +8.2,  6.8, USER_CENTER_Z - 1.4,  1.6, 1.4, 2.2, 1.15, 0.7, 6.4, 1.06, 22.0),
    ("orb",  0.20, -12.8, 11.4, USER_CENTER_Z - 0.8,  2.0, 1.6, 2.4, 1.05, 1.8, 5.9, 1.14, 22.0),
    ("orb",  0.28, +11.0, 14.0, USER_CENTER_Z - 0.6,  2.0, 1.6, 2.4, 1.00, 2.8, 6.1, 1.12, 20.0),
    ("orb",  0.36,  -8.8, 19.6, USER_CENTER_Z + 1.4,  1.8, 1.1, 2.2, 1.10, 3.8, 6.5, 1.06, 20.0),
]

OUTER_BUTTERFLIES = [
    ("orb",  0.16,  +8.4, 19.4, USER_CENTER_Z + 1.2,  1.8, 1.1, 2.2, 1.08, 0.5, 6.4, 1.06, 20.0),
    ("orb",  0.24, -16.4, 17.6, USER_CENTER_Z - 2.6,  2.2, 1.5, 2.8, 0.96, 1.6, 5.6, 1.18, 22.0),
    ("orb",  0.32, +15.2, 10.6, USER_CENTER_Z - 2.0,  2.0, 1.7, 2.6, 1.04, 2.9, 5.8, 1.14, 22.0),
    ("orb",  0.40, -15.4,  8.2, USER_CENTER_Z - 2.2,  2.0, 1.7, 2.6, 1.06, 4.2, 6.0, 1.14, 24.0),
    ("orb",  0.48,  -1.0, 17.8, USER_CENTER_Z + 9.2,  4.8, 1.4, 1.8, 0.92, 5.1, 5.9, 1.04, 16.0),
]

ALL_BUTTERFLIES = INNER_BUTTERFLIES + OUTER_BUTTERFLIES
BF_REVEAL_START = T_CUT3 + 0.02
BF_FADE_DUR = 0.42


def _butterfly_pos(spec, t):
    """Evaluate a butterfly's continuous 3D flight position at global time t (already in motion
    before it fades into visibility so it never feels spawned from a standstill!)."""
    mode = spec[0]
    born = BF_REVEAL_START + spec[1]
    dt = max(0.0, t - born)
    if mode == "lead":
        _, _, x0, y0, z0, x1, y1, z1, _, phase, _, _ = spec
        u = ease_out(clamp01(dt / 1.25), 1.80)
        arc_x = -2.6 * math.sin(math.pi * u)
        arc_z = -1.4 * math.sin(math.pi * u)
        drift_t = max(0.0, dt - 1.25)
        x = lerp(x0, x1, u) + arc_x + 1.6 * math.sin(drift_t * 1.4 + phase)
        y = lerp(y0, y1, u) + 0.9 * math.sin(dt * 2.8 + phase)
        z = lerp(z0, z1, u) + arc_z + 1.8 * math.cos(drift_t * 1.1)
        return [x, min(20.6, y), z]

    _, _, cx, cy, cz, ax, ay, az, freq, phase, _, _, _ = spec
    # Use global (t - T_CUT3) so every butterfly is already gliding smoothly mid-arc as it fades in!
    wt = (t - T_CUT3) * freq + phase
    x = cx + ax * math.sin(wt)
    y = min(20.8, cy + ay * math.sin(wt * 1.3 + 0.6) + 0.8 * ease_out(clamp01((t - T_CUT3) / 2.2), 1.4))
    z = cz + az * math.cos(wt * 0.85)
    # Keep defender silhouette 100% clear whenever a butterfly is on the camera side
    if z < USER_CENTER_Z + 3.5 and -7.4 < x < 5.6:
        x = -7.6 if (x + 1.0) < 0.0 else 5.8
    return [x, y, z]


def butterfly_effect(specs, poly_id_base):
    left_mesh = art.butterfly_wing_mesh(-1, span=2.55, chord=3.45)
    right_mesh = art.butterfly_wing_mesh(1, span=2.55, chord=3.45)
    parts = []
    pairs = []
    for i, spec in enumerate(specs):
        p_l = Part(f"bf{i}_L", "morpho_wing", left_mesh, poly_id_base + i * 2)
        p_r = Part(f"bf{i}_R", "morpho_wing", right_mesh, poly_id_base + i * 2 + 1)
        parts.extend([p_l, p_r])
        pairs.append((p_l, p_r, spec))

    for f in range(k(T_CUT3), FRAMES):
        t = f / KF
        for p_l, p_r, spec in pairs:
            born_delay = spec[1]
            if spec[0] == "lead":
                flap_hz, phase, sc, pitch_bias = spec[8], spec[9], spec[10], spec[11]
            else:
                phase, flap_hz, sc, pitch_bias = spec[9], spec[10], spec[11], spec[12]
            born = BF_REVEAL_START + born_delay
            if t < born:
                continue
            dt = t - born
            pos = _butterfly_pos(spec, t)
            nxt = _butterfly_pos(spec, t + 0.04)
            vel = sub3(nxt, pos)
            fwd = unit(vel)

            body_rot = author.mul3(author.euler([-pitch_bias, 0.0, 0.0]), kit.aim(fwd))

            # Continuous natural wingbeat phase (already flapping as it shimmers into view!)
            w_phase = 2.0 * math.pi * flap_hz * (t - T_CUT3) + phase
            flap_deg = 12.0 + 48.0 * math.sin(w_phase) - 7.0 * math.sin(2.0 * w_phase)

            # Subtle ethereal fade-in at full natural wingspan (0.94 -> 1.00, NO cartoonish pop-scale!)
            fade_dur = 0.42 if spec[0] == "lead" else BF_FADE_DUR
            fade_in = smooth(clamp01(dt / fade_dur))
            fade_out = 1.0 - smooth(span(t, T_END - 0.30, T_END))
            cur_scale = sc * lerp(0.94, 1.0, fade_in)
            cur_alpha = 31.0 * fade_in * fade_out

            rot_l = author.mul3(author.euler([0.0, 0.0, -flap_deg]), body_rot)
            rot_r = author.mul3(author.euler([0.0, 0.0, flap_deg]), body_rot)
            p_l.show(f, pos, rot_l, cur_scale, cur_alpha)
            p_r.show(f, pos, rot_r, cur_scale, cur_alpha)

    return parts


def atmosphere_effect(eyes, targets):
    # Subtle fate-flip atmosphere (NO ring particles!):
    # Twilight backdrop veil + soft glow behind defender + per-butterfly soft ethereal glow-in halos
    # that shimmer gently RIGHT as each butterfly becomes visible + drifting scale motes + turf dust!
    veil = Part("fate_veil", "fate_veil", square(1.0, (0.85, 0.92, 1.0)), 40)
    flash = Part("fate_flash", "morpho_glow", square(1.0, (0.85, 0.96, 1.0)), 41)
    hero_glow = Part("hero_glow", "morpho_glow", square(1.0, (0.72, 0.92, 1.0)), 42)
    # 14 soft luminous reveal halos — one per Morpho butterfly, glowing subtly as each materializes!
    bf_glints = [Part(f"glint{i}", "morpho_glow", square(1.0, (0.76, 0.95, 1.0)), 43 + (i % 5))
                 for i in range(len(ALL_BUTTERFLIES))]
    motes = [Part(f"mote{i}", "morpho_mote", square(1.0, (0.86, 0.96, 1.0)), 48 + (i % 5)) for i in range(12)]
    dusts = [Part(f"dust{i}", "turf_dust", square(1.0, (0.96, 0.95, 0.88)), 53 + (i % 4)) for i in range(8)]

    for f in range(FRAMES):
        t = f / KF
        eye, tgt = eyes[f], targets[f]

        # 1. Opponent faceplant turf dust puffs
        if T_FACEPLANT <= t <= T_FACEPLANT + 0.56:
            u = span(t, T_FACEPLANT, T_FACEPLANT + 0.56)
            for i in range(6):
                ang = math.radians(i * 60.0 + 18.0)
                reach = lerp(1.5, 6.4 + (i % 2) * 1.4, ease_out(u, 2.0))
                pos = [
                    math.cos(ang) * reach * 0.95,
                    1.0 + 3.2 * ease_out(u, 1.8),
                    -3.2 + math.sin(ang) * reach * 0.85,
                ]
                size = lerp(2.8, 7.6, ease_out(u, 1.8))
                dusts[i].billboard(f, pos, eye, size, 22.0 * (1.0 - u) ** 1.35, (65 if i % 2 else -65) * u)

        # 2. Grounded turf dust puffs right as the user's cleat stops the ball dead
        if T_STOP <= t <= T_STOP + 0.44:
            u = span(t, T_STOP, T_STOP + 0.44)
            for j, side in enumerate((-1.0, 1.0)):
                pos = [side * lerp(1.6, 4.4, ease_out(u, 2.0)), 0.8 + 1.4 * ease_out(u, 2.0), BALL_STOP_Z - 0.5]
                dusts[6 + j].billboard(f, pos, eye, lerp(1.8, 4.2, ease_out(u, 2.0)), 18.0 * (1.0 - u) ** 1.4, 50 * u * side)

        # Very subtle pale-cyan perception glint at T_STOP + delicate shimmer entering Cut 03
        fl_stop = pulse(t, T_STOP + 0.03, 0.03, 0.14)
        fl_rev = pulse(t, T_CUT3 + 0.12, 0.08, 0.30)
        fl = max(fl_stop * 0.40, fl_rev * 0.55)
        if fl > 0.02:
            fwd = unit(sub3(tgt, eye))
            flash_pos = add3(eye, scale3(fwd, 9.5))
            flash.billboard(f, flash_pos, eye, 24.0, 13.0 * fl)

        # 3. Cut 03 subtle twilight fate-flip atmosphere + per-butterfly soft ethereal glow-in!
        if t >= T_CUT3:
            u_in = smooth(span(t, T_CUT3, T_CUT3 + 0.78))
            u_out = 1.0 - smooth(span(t, T_END - 0.30, T_END))
            env = u_in * u_out

            veil_pos = [-1.0, 22.0, USER_CENTER_Z + 24.0]
            veil.billboard(f, veil_pos, eye, 156.0, 10.5 * env)

            glow_pos = [-1.0, 13.4, USER_CENTER_Z + 4.5]
            glow_sz = lerp(14.0, 30.0, u_in) + 1.4 * math.sin(t * 3.8)
            hero_glow.billboard(f, glow_pos, eye, glow_sz, 10.5 * env)

            # Per-butterfly soft luminous cyan-blue glow halo blooming gently AS each Morpho fades in!
            for i, spec in enumerate(ALL_BUTTERFLIES):
                born = BF_REVEAL_START + spec[1]
                gl_dur = 0.52 if spec[0] == "lead" else 0.78
                if born - 0.06 <= t <= born + gl_dur:
                    # Smooth bell curve peaking right as the butterfly shimmers past 50% opacity
                    g_env = pulse(t, born + gl_dur * 0.36, gl_dur * 0.36, gl_dur * 0.64)
                    bpos = _butterfly_pos(spec, max(t, born))
                    sc_ref = spec[10] if spec[0] == "lead" else spec[11]
                    sz = sc_ref * lerp(5.2, 9.2, ease_out(span(t, born - 0.06, born + gl_dur), 1.6))
                    bf_glints[i].billboard(f, bpos, eye, sz, 18.0 * g_env * u_out)

            # 12 delicate drifting cyan-white scale motes spread evenly around the scene
            cycle = 1.65
            for i, part in enumerate(motes):
                age = ((t - T_CUT3) / cycle + i / len(motes)) % 1.0
                ang = i * 2.39996 + 0.7 * age
                rad = 8.2 + 8.5 * ((i % 4) / 3.0) + 1.0 * math.sin(t * 2.0 + i)
                mx = -1.0 + math.cos(ang) * rad
                my = 4.5 + 15.0 * age + 1.8 * (i % 4)
                mz = USER_CENTER_Z - math.sin(ang) * rad * 0.72
                if mz < USER_CENTER_Z + 2.5 and -6.4 < mx < 4.6:
                    mz = USER_CENTER_Z + 5.5
                twinkle = 0.55 + 0.45 * math.sin(t * 14.0 + i * 2.1)
                a = 22.0 * math.sin(math.pi * age) * twinkle * env
                part.billboard(f, [mx, my, mz], eye, (0.9 + 1.0 * (1.0 - age)) * (0.8 + 0.3 * twinkle), a, 70.0 * t + i * 35.0)

    return [veil, flash, hero_glow] + bf_glints + motes + dusts


def effect_files(code, parts):
    name = f"eff{code:08d}"
    textures = art.build_textures(sorted({p.texture for p in parts}))
    model = effectmodel.build(
        name,
        [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
          "alpha": 31, **p.material} for p in parts],
        textures,
    )
    joints = [{"t": [[0.0, 0.0, 0.0]] * FRAMES, "r": [IDENTITY] * FRAMES}]
    joints += [{"t": p.t, "r": p.r, "s": p.s} for p in parts]
    motion = author.build_nsbca("eff", FRAMES, joints)

    def const(value):
        return {"info": 0x2000 | FRAMES, "const": value}

    materials = [
        {"name": p.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF),
         "specular": const(0), "emission": const(0),
         "alpha": {"info": FRAMES, "data": list(p.alpha)}}
        for p in parts
    ]
    fades = nsbma.encode({
        "format": "nsbma",
        "version": 1,
        "anims": [{"name": name, "frames": FRAMES, "flag": 1, "materials": materials}],
    })
    return model, motion, fades


def build_effect_pacs():
    cams = [camera_at(f / KF) for f in range(FRAMES)]
    eyes = [c[0] for c in cams]
    targets = [c[1] for c in cams]
    builders = {
        EFF_INNER_BF: lambda: butterfly_effect(INNER_BUTTERFLIES, 10),
        EFF_OUTER_BF: lambda: butterfly_effect(OUTER_BUTTERFLIES, 25),
        EFF_ATMOS: lambda: atmosphere_effect(eyes, targets),
    }
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        model, motion, fades = effect_files(code, builder())
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        kit.write_pac(pac, [
            ("00.efct", efct),
            ("01.nsbmd", model),
            ("02.ctb", clips("ef")),
            ("03.nsbca", motion),
            ("04.nsbma", fades),
            ("05.bin", b""),
            ("06.bin", b""),
        ])
        entries.append({"code": code, "file": pac.name})
        print(f"  {pac.name}: nsbmd={len(model)/1024:.1f}KB nsbca={len(motion)/1024:.1f}KB")
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# ---------------------------------------------------------------- motion pacs (cmr, bal, pcm)

def clips(suffix, camera=False):
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)
    ranges, at = [], 0
    for nn, start, end in CUTS:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, SPEED)


def player_clips():
    ranges = []
    # L1 (attacker/opponent) plays NN_at_s0; L2 (defender/user) plays NN_df_s0
    ranges += [(f"{nn}_at_s0", start, end) for nn, start, end in CUTS]
    ranges += [(f"{nn}_df_s0", start + FRAMES, end + FRAMES) for nn, start, end in CUTS]
    return kit.clip_table(ranges, SPEED)


def camera_motion(rig_nodes):
    data = kit.camera_nsbca(rig_nodes, CUTS, lambda f: camera_at(f / KF), lambda f: camera_roll(f / KF))
    frames = struct.unpack_from("<H", data, data.index(b"J\0AC") + 4)[0]
    if frames != sum(end - start + 1 for _, start, end in CUTS):
        raise ValueError(f"camera motion has {frames} frames, clip table disagrees")
    return data


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    kit.write_pac(cmr_dir, [
        ("00.nsbmd", rig.read_bytes()),
        ("01.nsbca", camera_motion(rig_nodes)),
        ("02.ctb", clips("cm", camera=True)),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    # load_ball 0, 0 -> ball00000000.nsbmd (3 nodes: null3, waist, ball_mdl) & bal<ACT>00.pac
    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000000.nsbmd")
    t, spin, squash = ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin, "s": squash})
        else:
            ball_joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100:08d}.pac"
    kit.write_pac(bal_dir, [
        ("00.bin", b""),
        ("01.ctb", clips("bl")),
        ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
        ("03.bin", b""),
        ("04.bin", b""),
        ("05.bin", b""),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100, "file": bal_dir.name}])

    entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        kit.write_pac(pcm_dir, [
            ("00.bin", b""),
            ("01.ctb", player_clips()),
            ("02.nsbca", player_nsbca(nodes, body_type)),
            ("03.bin", b""),
            ("04.bin", b""),
            ("05.bin", b""),
        ])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- bespoke zero-overlap SEW sound bank (3D_9880.SEW)
#
# Neutral audition catalogue of raw game waves used here (0% overlap with any other custom mod):
#   3D_2600 / 7  (32728 Hz, 0.21 s): bright cleat grass step A (left foot plant, bit-exact copy)
#   3D_2600 / 8  (32728 Hz, 0.21 s): bright cleat grass step B (right foot plant, bit-exact copy)
#   3D_2600 / 9  (32728 Hz, 0.14 s): low hollow ball dribble "pon" touch (bit-exact copy)
#   2D_000 / 17  (32728 Hz, 0.26 s): short dry grassy shoe scuff / cleat brush
#   2D_000 / 2   (32728 Hz, 0.37 s): low dry hollow turf thump / blunt body hit
#   2D_000 / 4   (32728 Hz, 0.12 s): very short muted low pat / soft turf bounce
#   2D_000 / 12  (32728 Hz, 0.23 s): compact rubber football knock
#   3D_2540 / 1  (32728 Hz, 0.70 s): soft airy ethereal shimmer lift (no harsh hit)
#   3D_3360 / 8  (24546 Hz, 1.73 s): airy sparkle flutter (0.32..1.08 s) before heavy hit at ~1.14 s
#
# IMPORTANT: SED prefix omits the template's 0x89 (12-tick = 125 ms) lead-in pause so EVERY cue
# fires at exact tick 0 (0.0 ms latency!). Dribble steps & ball touch are bit-exact native 32728 Hz
# ADPCM waves fired individually from at_frame on the actual measured foot plants & ball contact.

BAKE_SR = 24546

# Bit-exact native 32728 Hz vanilla waves copied directly without resampling or re-encoding:
RAW_COPIES = {
    "step_a": ("3D_2600", 7, 122, 0),   # Left-foot plant (bright cleat crunch A)
    "step_b": ("3D_2600", 8, 124, 1),   # Right-foot plant (bright cleat crunch B, +1 st natural variation)
    "touch":  ("3D_2600", 9, 126, 0),   # Low hollow ball dribble touch ("pon")
}

SOUND_ORDER = [
    "step_a",           # 1: bit-exact 3D_2600/7 left-foot plant (32728 Hz)
    "step_b",           # 2: bit-exact 3D_2600/8 right-foot plant (32728 Hz)
    "touch",            # 3: bit-exact 3D_2600/9 ball dribble touch (32728 Hz)
    "trip_scuff",       # 4: shoe snag scuff + brief air (saves weight for landing)
    "turf_impact",      # 5: dry turf thump + grass skid + quiet settling pat
    "ball_roll",        # 6: low textured grass roll swelling near camera, cuts off DEAD on T_STOP!
    "ball_stop",        # 7: compact rubber football knock (stands alone ~150 ms!)
    "fate_note1",       # 8: single crystalline high D6 bell note (9 ticks after ball_stop)
    "morpho_lift",      # 9: soft airy lift (3D_2540/1 + early pre-hit slice of 3D_3360/8)
    "morpho_wings",     # 10: uneven fading soft wingbeats + two delicate answering notes (A6 -> D7)
]
SOUND_INDEX = {name: i + 1 for i, name in enumerate(SOUND_ORDER)}

# Exact timeline cue sheet (cut_nn, seconds, cue_name) — tick 0 attack latency!
# Jibashiri Kaen 00_at_s0 at 15.0 fps plants at:
#   k=0 (0.00 s R), k=5 (0.333 s L), k=10 (0.667 s R), k=15 (1.000 s L), k=20 (1.333 s R)
# and contacts the ball with the right foot at k=8 (0.533 s) and k=18 (1.200 s).
CUES = [
    ("00", 0.02,                 "step_b"),          # R plant #1
    ("00", 0.35,                 "step_a"),          # L plant #1
    ("00", 0.55,                 "touch"),           # R-foot ball touch #1
    ("00", 0.68,                 "step_b"),          # R plant #2
    ("01", 1.02,                 "step_a"),          # L plant #2 (planted stride before snag)
    ("01", T_TRIP,               "trip_scuff"),      # Snag scuff + air right at T_TRIP
    ("01", T_FACEPLANT,          "turf_impact"),     # Dry turf thump + grass skid right ON T_FACEPLANT
    ("01", T_FACEPLANT + 0.24,   "ball_roll"),       # Rolls cleanly up to T_STOP
    ("02", T_STOP,               "ball_stop"),       # Compact rubber knock RIGHT ON sole contact
    ("02", T_STOP + 0.15,        "fate_note1"),      # Single crystalline high D6 bell note
    ("03", T_CUT3 + 0.02,        "morpho_lift"),     # Soft ethereal lift as lead butterfly glows into view
    ("03", T_CUT3 + 0.24,        "morpho_wings"),    # Soft uneven fading wingbeats + two answering bell notes
]


def _extract_raw_entry(archive, entries, bank_name, sample_id):
    """Return (wentry_bytes64, raw_adpcm_bytes) bit-exact from a vanilla SEW bank."""
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    blob = archive.read(sz)
    _, _, swd_start, swd_size = struct.unpack_from("<4I", blob)
    swd = blob[swd_start:swd_start + swd_size]
    nbwavi, _ = struct.unpack_from("<HH", swd, 0x46)
    wavi, pcmd = swd.find(b"wavi"), swd.find(b"pcmd")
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
    return wentry, pcm


def _extract_raw_wave(archive, entries, bank_name, sample_id):
    """Return (sample_rate, float_samples [-1..1]) decoded from a vanilla SEW bank."""
    wentry, pcm = _extract_raw_entry(archive, entries, bank_name, sample_id)
    sr = struct.unpack_from("<I", wentry, 0x20)[0]
    return sr, [x / 32768.0 for x in kit.dse_decode_adpcm(pcm)]


def _render_cues(archive, entries):
    """Synthesize and pre-mix the 7 bespoke non-standard cues at BAKE_SR (24546 Hz)."""
    rng = random.Random(478)
    raw_cache = {}

    def get_wave(bank, sid):
        key = (bank, sid)
        if key not in raw_cache:
            raw_cache[key] = _extract_raw_wave(archive, entries, bank, sid)
        return raw_cache[key]

    def make_buf(duration):
        return [0.0] * max(32, round(duration * BAKE_SR))

    def add_wave(buf, at, bank, sid, gain, speed=1.0, offset=0.0, length=10.0, fade=0.03):
        sr, data = get_wave(bank, sid)
        avail = max(0.0, (len(data) / sr - offset) / speed)
        dur = min(length, avail)
        start = round(at * BAKE_SR)
        n = round(dur * BAKE_SR)
        for j in range(n):
            idx = start + j
            if idx < 0 or idx >= len(buf):
                continue
            t = j / BAKE_SR
            src_f = (offset + t * speed) * sr
            i0 = min(len(data) - 1, max(0, int(src_f)))
            i1 = min(len(data) - 1, i0 + 1)
            frac = src_f - i0
            val = data[i0] + (data[i1] - data[i0]) * frac
            env = min(1.0, t * 500.0, (dur - t) / max(0.004, fade))
            buf[idx] += val * gain * env

    def add_brush(buf, at, dur, gain, k_lp, thin=0.022):
        start = round(at * BAKE_SR)
        n = round(dur * BAKE_SR)
        v = b = 0.0
        for j in range(n):
            idx = start + j
            if idx < 0 or idx >= len(buf):
                continue
            v += k_lp * (rng.uniform(-1.0, 1.0) - v)
            b += thin * (v - b)
            env = math.sin(math.pi * (j / max(1, n))) ** 1.4
            buf[idx] += gain * (v - b) * env

    def add_bell(buf, at, hz, level, dur=1.25):
        start = round(at * BAKE_SR)
        n = round(dur * BAKE_SR)
        partials = ((1.0, 1.0, 0.40), (2.007, 0.36, 0.19), (2.984, 0.15, 0.16), (4.29, 0.07, 0.06), (1.004, 0.44, 0.44))
        for j in range(n):
            idx = start + j
            if idx < 0 or idx >= len(buf):
                continue
            t = j / BAKE_SR
            env = min(1.0, t / 0.012, (dur - t) / 0.12)
            s = 0.0
            for mult, vol, life in partials:
                s += vol * math.sin(2.0 * math.pi * hz * mult * t) * math.exp(-t / life)
            buf[idx] += level * s * env

    out = {}

    # 4. trip_scuff: short shoe snag scuff (2D_000 / 17 sped up) + brief air, saving weight for landing!
    b = make_buf(0.44)
    add_brush(b, 0.00, 0.12, 0.28, 0.36)
    add_wave(b, 0.02, "2D_000", 17, 0.46, speed=1.26, length=0.22, fade=0.03)
    add_brush(b, 0.16, 0.22, 0.24, 0.20)
    out["trip_scuff"] = b

    # 5. turf_impact: dry turf thump (2D_000 / 2 trimmed to 240 ms) + grass scuff (17) + quiet settling pat (4)
    b = make_buf(0.44)
    add_brush(b, 0.00, 0.20, 0.30, 0.28)
    add_wave(b, 0.000, "2D_000", 2, 0.72, speed=1.16, length=0.24, fade=0.035)
    add_wave(b, 0.022, "2D_000", 17, 0.44, speed=0.85, length=0.22, fade=0.035)
    add_wave(b, 0.205, "2D_000", 4, 0.28, speed=0.78, length=0.14, fade=0.025)
    out["turf_impact"] = b

    # 6. ball_roll: very low textured grass roll swelling near the low camera, cutting off DEAD right at T_STOP!
    roll_dur = max(0.20, T_STOP - (T_FACEPLANT + 0.24))
    b = make_buf(roll_dur)
    for j in range(9):
        t_p = 0.04 + 0.095 * j + 0.004 * j * j
        if t_p < roll_dur - 0.03:
            swell = 0.065 + 0.080 * math.sin((t_p / roll_dur) * math.pi * 0.85)
            add_wave(b, t_p, "2D_000", 4, swell, speed=0.78 + rng.random() * 0.14,
                     length=min(0.13, roll_dur - t_p), fade=0.02)
    for j in range(30):
        t_b = j * (roll_dur / 31.0)
        if t_b < roll_dur - 0.02:
            swell = 0.05 + 0.14 * math.sin((t_b / roll_dur) * math.pi * 0.90) * (0.55 + 0.45 * rng.random())
            add_brush(b, t_b, min(0.068, roll_dur - t_b), swell, 0.24)
    add_brush(b, max(0.0, roll_dur - 0.19), 0.17, 0.20, 0.30)
    gate_n = min(len(b), round(0.008 * BAKE_SR))
    for k_g in range(gate_n):
        b[len(b) - 1 - k_g] *= k_g / max(1, gate_n)
    out["ball_roll"] = b

    # 7. ball_stop: compact rubber football knock (2D_000 / 12 + warm sub-knock 2D_000 / 4), stands ALONE 150 ms!
    b = make_buf(0.26)
    add_wave(b, 0.000, "2D_000", 12, 0.88, speed=1.035, length=0.23, fade=0.025)
    add_wave(b, 0.008, "2D_000", 4, 0.42, speed=1.35, length=0.11, fade=0.02)
    out["ball_stop"] = b

    # 8. fate_note1: ONE clear delicate crystalline D6 bell note (~150 ms / 9 ticks after ball_stop)
    b = make_buf(1.18)
    add_bell(b, 0.00, 1174.66, 0.24, dur=1.16)
    out["fate_note1"] = b

    # 9. morpho_lift: soft airy lift (3D_2540 / 1 low + early clean slice of 3D_3360 / 8 faded BEFORE the 1.14 s hit!)
    b = make_buf(1.06)
    add_wave(b, 0.02, "3D_2540", 1, 0.34, speed=1.06, length=0.72, fade=0.14)
    add_wave(b, 0.00, "3D_3360", 8, 0.26, speed=0.84, offset=0.32, length=0.84, fade=0.22)
    out["morpho_lift"] = b

    # 10. morpho_wings: uneven organic fading soft wingbeats + two delicate answering high bell notes (A6 -> D7)
    b = make_buf(1.78)
    for j, wt in enumerate((0.02, 0.17, 0.31, 0.62, 0.77, 0.99, 1.35, 1.49)):
        g_main = 0.19 if j < 4 else (0.14 if j < 6 else 0.09)
        add_brush(b, wt, 0.10, g_main, 0.35, thin=0.055)
        add_brush(b, wt + 0.068, 0.068, g_main * 0.48, 0.35, thin=0.048)
    add_bell(b, 0.16, 1760.00, 0.19, dur=1.18)
    add_bell(b, 0.29, 2349.32, 0.11, dur=1.10)
    out["morpho_wings"] = b

    return out


def install_baked_cue_bank(bank, template_bank="3D_4420"):
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    t_off, t_sz, _ = entries[zlib.crc32(f"{template_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())

    with pkb.open("r+b") as archive:
        cues_pcm = _render_cues(archive, entries)

        archive.seek(t_off)
        tpl = archive.read(t_sz)
        sed_start, _, swd_start, swd_size = struct.unpack_from("<4I", tpl)
        tpl_sed = tpl[sed_start:swd_start]
        tpl_swd = tpl[swd_start:swd_start + swd_size]

        wavi_tpl = tpl_swd.find(b"wavi")
        wbody_tpl = tpl_swd[wavi_tpl + 16:wavi_tpl + 16 + struct.unpack_from("<I", tpl_swd, wavi_tpl + 12)[0]]
        w0_ptr = struct.unpack_from("<H", wbody_tpl, 0)[0]
        base_we = wbody_tpl[w0_ptr:w0_ptr + 64]

        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        new_splits = [bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48])]
        base_split = pbody_tpl[p0_tpl + 0x30 + 48:p0_tpl + 0x30 + 96]

        w_entries, pcmd_buf, notes = [], bytearray(), []
        for idx, name in enumerate(SOUND_ORDER):
            midi_key = 60 + idx * 2
            if name in RAW_COPIES:
                # Copy vanilla 32728 Hz ADPCM wave bit-exact without resampling or re-encoding!
                src_bank, src_sid, vel, pitch_semi = RAW_COPIES[name]
                we, adpcm = _extract_raw_entry(archive, entries, src_bank, src_sid)
                struct.pack_into("<H", we, 2, idx)
                struct.pack_into("<I", we, 0x24, len(pcmd_buf))
                w_entries.append(we)
                pcmd_buf += adpcm
                if len(pcmd_buf) % 4:
                    pcmd_buf += bytes(-len(pcmd_buf) % 4)
            else:
                floats = cues_pcm[name]
                pcm16 = [int(round(31200.0 * math.tanh(x * 1.12))) for x in floats]
                adpcm = kit.dse_encode_adpcm(pcm16)
                if len(adpcm) % 4:
                    adpcm += bytes(-len(adpcm) % 4)
                nwords = len(adpcm) // 4
                we = bytearray(base_we)
                struct.pack_into("<H", we, 2, idx)
                struct.pack_into("<I", we, 0x20, BAKE_SR)
                struct.pack_into("<I", we, 0x24, len(pcmd_buf))
                struct.pack_into("<I", we, 0x28, 1)
                struct.pack_into("<I", we, 0x2C, max(1, nwords - 1))
                w_entries.append(we)
                pcmd_buf += adpcm
                vel, pitch_semi = 127, 0

            s = bytearray(base_split)
            s[1] = len(new_splits) - 1
            s[4] = s[5] = s[6] = s[7] = midi_key
            struct.pack_into("<H", s, 18, idx)
            s[22] = max(0, min(127, midi_key - pitch_semi))
            s[23] = 0         # zero detune (exact native sample rate & bell frequencies!)
            s[24] = 127       # full clean split volume
            s[25] = 64        # dead-center stereo pan
            new_splits.append(s)
            notes.append((midi_key, vel))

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
        kgrp_chunk = tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)]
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
        # Tick-0 SED prefix: omits the 0x89 (12-tick = 125 ms) lead-in pause from 3D_4420!
        prefix = bytes([0x01, 0x00, 0x00, 0x00, 0xE3, 0x7A, 0xA8, 0x1E, 0x00, 0xAC, 0x00, 0xE0, 0x7F, 0xA0])
        for index, (note, velocity) in enumerate(notes, 1):
            struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
            header = bytearray(tpl_sed[track:track + 64])
            payload = prefix + bytes([note // 12, velocity, 0x60 + note % 12, 250, 0x92, 250]) + b"\x98" * 4
            payload += b"\x98" * (-len(payload) % 4)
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


# ---------------------------------------------------------------- act script (solo Block)

def _format_at_frames(events):
    out = []
    for tick, stmt in sorted(events, key=lambda x: x[0]):
        out.append(f"        at_frame {tick} {{\n            {stmt}\n        }}\n")
    return "".join(out)


def block_act_script():
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(1, 0)
    set &L2, op_4011(2, 0)
    set &L4, op_4012(2)
    fade_out 1
    op_304a {ACT}
    op_3047
    load_se_bank 2, "{SOUND_BANK}"
    if eq(op_4003(L1), 1) {{
        op_3074 5
    }}
    create_player L1, 0, 1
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
    nameplate_create 0, L2, L4
    nameplate_show 1
    setup_end &
    set &L3, sub(op_4005("03_cm"), 12)
    fade_in 1 &"""]

    for nn, start, _ in CUTS:
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
            f'            play_effect_clip 1, "{nn}_ef", 2 &',
            f'            play_effect_clip 2, "{nn}_ef", 2 &',
            f'            play_effect_clip 3, "{nn}_ef", 2 &',
            f'            op_3048 "{nn}_cm" &',
        ]
        ev = []
        for c_nn, sec, sound in CUES:
            if c_nn == nn:
                tick = max(0, round((sec * KF - start) / SPEED))
                ev.append((tick, f"play_se 2, {SOUND_INDEX[sound]} &"))

        # Name banner & speedlines punchline right as the user's cleat pins the ball!
        if nn == "02":
            stop_tick = max(0, round((T_STOP * KF - start) / SPEED))
            ev.append((stop_tick, "set_effect_mode 0, 4 &"))
            ev.append((stop_tick, 'play_effect_clip 0, "00", 1 &'))
            ev.append((stop_tick, "move_sprite 0, 128, 162, 16"))
        if nn == "03":
            body.append("            set_effect_mode 0, 0 &")
            ev.append((10, "op_3077 1 &"))
            ev.append((66, "move_sprite 0, -104, 162, 16"))

        extras = _format_at_frames(ev)
        if nn == "03":
            extras += "        at_frame L3 {\n            fade_out 1\n        }\n"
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


def save_scripts():
    store = Store()
    text = block_act_script()
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)


# ---------------------------------------------------------------- name banner & list plate (わがあしもとへ)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
# (char, source_cmd, banner_x_range, plate_x_range):
#   173 まきわりチョップ (わ)
#   166 ゆがむくうかん   (が — main stroke + dakuten)
#   273 あびせげり       (あ)
#   102 しっぷうダッシュ (し)
#   126 くものいと       (も, と)
#   210 ヘブンズタイム   (へ/ヘ)
LETTERS = [
    ("わ", 173, (44, 65),  (24, 34)),
    ("が", 166, (29, 56),  (17, 30)),
    ("あ", 273, (10, 32),  (8, 18)),
    ("し", 102, (1, 19),   (8, 17)),
    ("も", 126, (28, 49),  (16, 26)),
    ("と", 126, (99, 119), (49, 58)),
    ("へ", 210, (8, 28),   (8, 17)),
]
BANNER_GAPS = [2, 2, 2, 2, 2, 2]
PLATE_GAPS = [1, 1, 1, 1, 1, 1]


def build_name_images():
    banner_glyphs = [
        kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols)
        for _, src, cols, _ in LETTERS
    ]
    plate_glyphs = [
        kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols)
        for _, src, _, cols in LETTERS
    ]

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c208.png", banner_glyphs, BANNER_GAPS)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c208.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])

    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000126.png", plate_glyphs, PLATE_GAPS)

    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = (text.replace(previous, previous + entry) if previous in text
                else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry))
        meson.write_text(text)


# ---------------------------------------------------------------- hissatsu entry & player learnset

def add_hissatsu(player_spec=DEFAULT_PLAYER, slot_idx=DEFAULT_SLOT):
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[126]  # くものいと (vanilla TP 33 Power 36 solo Block, 改/真 growth)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 6,         # Block / Defense
        "element": 3,          # 火 (Fire)
        "tpCost": 33,
        "power": 36,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 0,
        "growthType": 201,     # 改/真 growth
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    written = game.save_commands(commands)
    if player_spec is not None:
        res = teach.teach_move(player_spec, SLOT, slot_idx=slot_idx, level=1, min_tp=66)
        print(f"  taught {NAME} to {res['unitNo']} {res['nickname']} (slot {res['slot']})")
    return written


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation pacs")
    parser.add_argument("--player", default=None,
                        help="player unitNo or Japanese name to teach わがあしもとへ")
    parser.add_argument("--slot", type=int, default=DEFAULT_SLOT,
                        help="explicit learn slot 0..3 on the player (default: 1)")
    args = parser.parse_args()

    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return
    written = add_hissatsu(args.player, args.slot)
    build_name_images()
    install_baked_cue_bank(SOUND_BANK)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
