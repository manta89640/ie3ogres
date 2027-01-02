#!/usr/bin/env python3
"""Miniature Heaven (ミニチュアーヘブン), a solo wind dribble for Aphrodi."""

import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))
sys.path.insert(0, str(ROOT / "tools" / "mods"))

import hissatsu_kit as kit  # noqa: E402
import miniature_heaven_art as art  # noqa: E402
import teach_move as teach  # noqa: E402
from hissatsu_kit import (  # noqa: E402
    DATA, IDENTITY, add3, sub3, scale3, lerp, lerp3, smooth, span,
    ease_in, ease_out, pulse, clamp01, blend_rotation, shake,
)
from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import api, author, matanim  # noqa: E402

SLOT = 481
ACT = 109850
SOUND_BANK = "3D_9850"
NAME = "ミニチュアーヘブン"
DESCRIPTION = "[風/かぜ]\u3000ＴＰ４０\u3000[１人/ひとり]\nオフェンス[技/わざ]"
DEFAULT_PLAYER = 190   # アフロディ (Aphrodi — Zeus / Fire Dragon)
DEFAULT_SLOT = 3

KF = 24.0
SPEED = KF / 60
STRIDE = 14 / KF
T_CUT0 = 0.0
T_CUT1 = 24 / KF
T_CUT2 = T_CUT1 + 14 / KF
T_SMASH = T_CUT2 + 4 / KF
T_WHITE = T_SMASH + 9 / KF
T_CUT3 = T_SMASH + 13 / KF
LANDING = 60
HEAVEN_ORIG_FRAMES = LANDING + 6
HEAVEN_CUT3_KF = 35
HEAVEN_CUT4_KF = 28
HEAVEN_TOTAL_KF = HEAVEN_CUT3_KF + HEAVEN_CUT4_KF
T_CUT4 = T_CUT3 + HEAVEN_CUT3_KF / KF
T_CUT5 = T_CUT4 + HEAVEN_CUT4_KF / KF
T_END = T_CUT5 + 24 / KF

F_CUT0_S, F_CUT0_E = 0, 24
F_CUT1_S, F_CUT1_E = F_CUT0_E + 1, F_CUT0_E + 1 + 14
F_CUT2_S, F_CUT2_E = F_CUT1_E + 1, F_CUT1_E + 1 + 17
F_CUT3_S, F_CUT3_E = F_CUT2_E + 1, F_CUT2_E + 1 + HEAVEN_CUT3_KF
F_CUT4_S, F_CUT4_E = F_CUT3_E + 1, F_CUT3_E + 1 + HEAVEN_CUT4_KF
F_CUT5_S, F_CUT5_E = F_CUT4_E + 1, F_CUT4_E + 1 + 24
F_HEAVEN_LAND = F_CUT4_S + round((LANDING / HEAVEN_ORIG_FRAMES) * HEAVEN_TOTAL_KF) - HEAVEN_CUT3_KF

CUTS = [
    ("00", F_CUT0_S, F_CUT0_E),
    ("01", F_CUT1_S, F_CUT1_E),
    ("02", F_CUT2_S, F_CUT2_E),
    ("03", F_CUT3_S, F_CUT3_E),
    ("04", F_CUT4_S, F_CUT4_E),
    ("05", F_CUT5_S, F_CUT5_E),
]
TOTAL_FRAMES = F_CUT5_E + 1


def frame_time(f):
    if f <= F_CUT0_E:
        return lerp(T_CUT0, T_CUT1, span(f, F_CUT0_S, F_CUT0_E))
    if f <= F_CUT1_E:
        return lerp(T_CUT1, T_CUT2, span(f, F_CUT1_S, F_CUT1_E))
    if f <= F_CUT2_E:
        return lerp(T_CUT2, T_CUT3, span(f, F_CUT2_S, F_CUT2_E))
    if f <= F_CUT3_E:
        return lerp(T_CUT3, T_CUT4, span(f, F_CUT3_S, F_CUT3_E))
    if f <= F_CUT4_E:
        return lerp(T_CUT4, T_CUT5, span(f, F_CUT4_S, F_CUT4_E))
    return lerp(T_CUT5, T_END, span(f, F_CUT5_S, F_CUT5_E))


OPP_Z = 48.0
STRIKE_ROOT_Z = 14.0
BALL_SMASH_Z = 18.0
CONTACT = [-1.65, 2.0, BALL_SMASH_Z]
PASS_X = 14.5
EFFECTS = (1, 2)


_PCM_CACHE = {}


def _load_pcm(act_code, body_type):
    key = (act_code, body_type)
    if key not in _PCM_CACHE:
        _PCM_CACHE[key] = api.motion_json(f"model/char/pcm/pcm{act_code:06d}{body_type:02d}.pac/02.nsbca")["anims"][0]
    return _PCM_CACHE[key]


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
        "hip_x": abs(t["leg1L"][0]),
    }


def _interp_pose(p0, p1, u):
    keys = set(p0.keys()) | set(p1.keys())
    return {nm: lerp3(p0.get(nm, [0.0, 0.0, 0.0]), p1.get(nm, [0.0, 0.0, 0.0]), u) for nm in keys}


# Aurora Dribble loops over two strides. Counter-rotate the thighs to preserve its footwork.
DRIB_PCM = 101280
DRIB_LO, DRIB_HI = 49.0, 57.0
_UPRIGHT_WAIST = author.euler([-18.0, 0.0, 0.0])
_UPRIGHT_LEG   = author.euler([ 18.0, 0.0, 0.0])


def _sample_dribble_run(drib_joints, body_nodes, elapsed_sec, z_start):
    total_cycles = elapsed_sec / STRIDE
    cyc_idx = int(math.floor(total_cycles))
    cyc_frac = total_cycles - cyc_idx
    rf = lerp(DRIB_LO, DRIB_HI, cyc_frac)

    wt_lo = _sample_channel(drib_joints[2].get("t"), DRIB_LO, [0.0, 12.5, 141.7])
    wt_hi = _sample_channel(drib_joints[2].get("t"), DRIB_HI, [0.0, 12.5, 168.8])
    x_base = wt_lo[0]
    z_lo = wt_lo[2]
    dz_cycle = wt_hi[2] - z_lo

    wt = _sample_channel(drib_joints[2].get("t"), rf, body_nodes[2]["t"], is_rot=False)
    world_z = z_start + cyc_idx * dz_cycle + (wt[2] - z_lo)
    waist_t = [wt[0] - x_base, wt[1], world_z]

    rots = {}
    for j_idx, node in enumerate(body_nodes):
        nm = node["name"]
        if nm == "root":
            continue
        r0 = _sample_channel(drib_joints[j_idx].get("r"), rf, node["r"], is_rot=True)
        if nm == "waist":
            r0 = author.mul3(_UPRIGHT_WAIST, r0)
        elif nm in ("leg1L", "leg1R"):
            r0 = author.mul3(r0, _UPRIGHT_LEG)
        elif nm == "head" and rf < DRIB_LO + 4:
            # Aurora Dribble turns its head once. Continue the settled gaze across each stride.
            carry = _sample_channel(drib_joints[j_idx].get("r"), DRIB_HI + rf - DRIB_LO, node["r"], True)
            r0 = blend_rotation(carry, r0, smooth(span(rf, DRIB_LO + 2, DRIB_LO + 4)))
        rots[nm] = r0
    chest = author.mul3(rots["chest"], rots["waist"])
    forward = author.mul3(author.axis(0, 14), kit.transpose(chest))
    rots["head"] = blend_rotation(forward, rots["head"], .35)
    return waist_t, rots


def _sh00_frame(t):
    if t < T_CUT2:
        return lerp(14.0, 20.5, span(t, T_CUT1, T_CUT2))
    if t < T_SMASH:
        return lerp(20.5, 25.0, ease_in(span(t, T_CUT2, T_SMASH), 1.18))
    # sh00 holds the boot at the ball on frames 25–28.
    release = T_SMASH + 2 / KF
    if t < release:
        return lerp(25.0, 28.0, span(t, T_SMASH, release))
    return lerp(28.0, 39.0, ease_out(span(t, release, T_CUT3), 1.65))


def _cut0_z_start(drib_joints, sh00_joints, body_nodes):
    sh_rt = _sample_channel(sh00_joints[0].get("t"), _sh00_frame(T_CUT1), [0.0, 0.0, 0.0])
    sh_wt = _sample_channel(sh00_joints[2].get("t"), _sh00_frame(T_CUT1), [0.0, 12.5, 0.0])
    target_z = STRIKE_ROOT_Z + sh_rt[2] + sh_wt[2]
    wt_end, _ = _sample_dribble_run(drib_joints, body_nodes, T_CUT1 - T_CUT0, 0.0)
    return target_z - wt_end[2]


_BODY_NODES_M = None


def _nodes_m():
    global _BODY_NODES_M
    if _BODY_NODES_M is None:
        _BODY_NODES_M = api.model_json("model/char/pbb/pbb970000.nsbmd")["nodes"]
    return _BODY_NODES_M


def attacker_world_pos_m(t):
    drib = _load_pcm(DRIB_PCM, 0)["joints"]
    sh00 = _load_pcm(20000, 0)["joints"]
    nodes = _nodes_m()
    if t < T_CUT1:
        z0 = _cut0_z_start(drib, sh00, nodes)
        wt, _ = _sample_dribble_run(drib, nodes, max(0.0, t - T_CUT0), z0)
        return wt
    if t < T_CUT3:
        sf = _sh00_frame(t)
        rt = _sample_channel(sh00[0].get("t"), sf, [0.0, 0.0, 0.0])
        wt = _sample_channel(sh00[2].get("t"), sf, [0.0, 12.0, 0.0])
        return [rt[0] + wt[0], rt[1] + wt[1], STRIKE_ROOT_Z + rt[2] + wt[2]]
    if t < T_CUT5:
        return [0.0, -280.0, 0.0]
    wt, _ = _sample_dribble_run(drib, nodes, t - T_CUT5, 0.0)
    offset, turn = escape_path(t)
    return add3(offset, kit.apply3(wt, turn))


def escape_path(t):
    u = span(t, T_CUT5, T_END)
    return [PASS_X - 5.5 * smooth(u), 0.0, OPP_Z - 3.0], kit.yaw(-5 * (1 - u))


def build_attacker_joints(body_nodes, body_type=0):
    drib = _load_pcm(DRIB_PCM, body_type)["joints"]
    sh00 = _load_pcm(20000, body_type)["joints"]
    z0_cut0 = _cut0_z_start(drib, sh00, body_nodes)

    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(TOTAL_FRAMES)],
                          "r": [n["r"]] * TOTAL_FRAMES}
              for n in body_nodes}

    cut0_end_snap = None

    for f in range(TOTAL_FRAMES):
        t = frame_time(f)

        if f <= F_CUT0_E:
            wt, rots = _sample_dribble_run(drib, body_nodes, max(0.0, t - T_CUT0), z0_cut0)
            joints["root"]["t"][f] = [0.0, 0.0, 0.0]
            joints["root"]["r"][f] = IDENTITY
            joints["waist"]["t"][f] = wt
            for nm, r in rots.items():
                joints[nm]["r"][f] = r
            continue

        if f <= F_CUT2_E:
            if cut0_end_snap is None:
                prev_f = max(0, f - 1)
                cut0_end_snap = {
                    "waist_t": list(joints["waist"]["t"][prev_f]),
                    "rots": {n["name"]: joints[n["name"]]["r"][prev_f] for n in body_nodes},
                }
            sf = _sh00_frame(t)
            u_blend = smooth(span(t, T_CUT1, T_CUT1 + 0.12))
            rt = _sample_channel(sh00[0].get("t"), sf, [0.0, 0.0, 0.0], is_rot=False)
            wt = _sample_channel(sh00[2].get("t"), sf, body_nodes[2]["t"], is_rot=False)
            sh_waist = [rt[0] + wt[0], rt[1] + wt[1], STRIKE_ROOT_Z + rt[2] + wt[2]]
            joints["root"]["t"][f] = [0.0, 0.0, 0.0]
            joints["root"]["r"][f] = IDENTITY
            joints["waist"]["t"][f] = lerp3(cut0_end_snap["waist_t"], sh_waist, u_blend)
            for j_idx, node in enumerate(body_nodes):
                nm = node["name"]
                if nm == "root":
                    continue
                vr = _sample_channel(sh00[j_idx].get("r"), sf, node["r"], is_rot=True)
                joints[nm]["r"][f] = blend_rotation(cut0_end_snap["rots"][nm], vr, u_blend) if u_blend < 1.0 else vr
            if body_type == 2:
                # The small rig has a shorter boot and the ball track is shared.
                reach = smooth(span(t, T_SMASH - 0.13, T_SMASH)) * (1 - smooth(span(t, T_SMASH + 2 / KF, T_SMASH + 0.23)))
                joints["waist"]["t"][f][2] += reach * 1.55
            coil = pulse(t, T_CUT2, 0.32, T_SMASH - T_CUT2)
            whip = pulse(t, T_SMASH + 0.21, 0.12, 0.30)
            for nm, angles in {
                "chest": [-9 * coil, 17 * coil - 12 * whip, -7 * coil],
                "head": [7 * coil, -14 * coil + 10 * whip, 5 * coil],
                "arm1L": [0, 0, 16 * coil - 9 * whip],
                "arm1R": [0, 0, -20 * coil + 14 * whip],
            }.items():
                rotations = joints[nm]["r"]
                rotations[f] = author.mul3(rotations[f], author.euler(angles))
            continue

        if f <= F_CUT4_E:
            # Keep Aphrodi actively running offstage under the heaven terrace during the defender's illusion.
            wt, rots = _sample_dribble_run(drib, body_nodes, max(0.0, t - T_CUT3), 0.0)
            joints["root"]["t"][f] = [0.0, -280.0, 0.0]
            joints["root"]["r"][f] = IDENTITY
            joints["waist"]["t"][f] = wt
            for nm, r in rots.items():
                joints[nm]["r"][f] = r
            continue

        wt, rots = _sample_dribble_run(drib, body_nodes, t - T_CUT5, 0.0)
        joints["root"]["t"][f], joints["root"]["r"][f] = escape_path(t)
        joints["waist"]["t"][f] = wt
        for nm, r in rots.items():
            joints[nm]["r"][f] = r

    return joints


OPP_ALERT = {
    "waist": [12.0, -8.0, 0.0],
    "chest": [6.0, 8.0, 0.0],
    "head":  [-12.0, 0.0, 0.0],
    "arm1L": [-16.0, -14.0, -56.0],
    "arm2L": [0.0, -52.0, 0.0],
    "arm1R": [-16.0,  14.0,  56.0],
    "arm2R": [0.0,  52.0, 0.0],
}

OPP_NERVOUS = {
    "waist": [18.0, -14.0, 2.0],
    "chest": [10.0, 12.0, -2.0],
    "head":  [-22.0, 2.0, 0.0],
    "arm1L": [-36.0, -48.0, -34.0],
    "arm2L": [0.0, -96.0, 0.0],
    "arm1R": [-38.0,  46.0,  36.0],
    "arm2R": [0.0,  94.0, 0.0],
}

OPP_BLINDED = {
    "waist": [-8.0, -6.0, 0.0],
    "chest": [-6.0, 6.0, 0.0],
    "head":  [8.0, -8.0, 4.0],
    "arm1L": [-76.0, -54.0, -18.0],
    "arm2L": [0.0, -118.0, 0.0],
    "arm1R": [-72.0,  50.0,  22.0],
    "arm2R": [0.0,  112.0, 0.0],
}


def reaction_tracks(body_nodes, body_type):
    frames = HEAVEN_ORIG_FRAMES + 39
    wind = _load_pcm(101530, body_type)["joints"]
    wall = _load_pcm(102000, body_type)["joints"]

    upper = {n["name"]: (i, n["r"]) for i, n in enumerate(body_nodes)
             if n["name"] in ("waist", "chest", "head") or n["name"].startswith("arm")}

    def sample(source, frame):
        return {name: _sample_channel(source[i].get("r"), frame, rest, is_rot=True)
                for name, (i, rest) in upper.items()}

    def blend(a, b, u):
        return {name: blend_rotation(a[name], b[name], u) for name in a}

    def key_pose(angles):
        return {name: author.euler(angles[name]) if name in angles else rest for name, (_, rest) in upper.items()}

    shield = key_pose(OPP_BLINDED)
    reach = key_pose({
        "waist": [-6, 4, -2], "chest": [-13, 10, -6], "head": [-38, 16, 6],
        "arm1L": [-47, -31, -14], "arm2L": [0, -16, 0],
        "arm1R": [-54, 44, 5], "arm2R": [0, 18, 0],
    })
    poses = []
    for f in range(frames):
        if f <= 51:
            # Wind God's Dance, from the first sidelong glance through the rising turn.
            frame = 149 + 14 * span(f, 4, 46)
            pose = sample(wind, frame)
            pose["waist"] = author.mul3(pose["waist"], kit.yaw(-199 + 11 * smooth(span(f, 25, 37))))
            first = pulse(f, 16, 11, 14)
            second = pulse(f, 39, 13, 9)
            pose["chest"] = author.mul3(author.axis(0, -10), pose["chest"])
            pose["head"] = author.mul3(author.axis(0, -19 * first + 26 * second), pose["head"])
            pose["arm1L"] = author.mul3(pose["arm1L"], author.axis(2, 23 * pulse(f, 21, 10, 8) - 23 * second))
            pose["arm1R"] = author.mul3(pose["arm1R"], author.euler([0, 24 * second, 21 * first - 30 * second]))
            pose["arm2R"] = author.mul3(author.axis(1, 17 * second), pose["arm2R"])
            pose = blend(shield, pose, smooth(span(f, 0, 10)))
            pose = blend(pose, reach, smooth(span(f, 42, 51)))
        else:
            # The Wall, 03_at_s0. Keep the braced sit and turn to watch the escape.
            source = 42 + 6 * smooth(span(f, LANDING, LANDING + 13))
            pose = sample(wall, source)
            lean = 13 * pulse(f, 64, 4, 9) - (0, 8, 5)[body_type] * smooth(span(f, 60, 64))
            pose["chest"] = author.mul3(author.axis(0, lean), pose["chest"])
            follower = smooth(span(f, LANDING + 3, HEAVEN_ORIG_FRAMES + 14))
            chin = 18 + 18 * pulse(f, 64, 5, 9) + 13 * follower
            pose["head"] = author.mul3(author.euler([chin, -21 - 62 * follower, 0]), pose["head"])
            for name in pose:
                start = 52 if name.endswith("L") else 51
                u = smooth(span(f, start, LANDING))
                mid = blend_rotation(reach[name], pose[name], .5)
                pose[name] = (blend_rotation(reach[name], mid, 2 * u) if u < .5 else
                              blend_rotation(mid, pose[name], 2 * u - 1))
        poses.append(pose)

    def track(*keys):
        return kit.pose_track([(f, list(v)) for f, *v in keys], frames)

    weight = track((0, 0, -.16, .18), (7, -.55, -.08, .23), (12, -.16, .02, .12),
                   (16, .84, .09, .19), (20, 1.02, .12, .11), (25, .76, .08, .17),
                   (30, .08, -.02, .10), (34, -.86, .04, .21), (39, -1, .08, .11),
                   (45, -.77, .02, .22), (50, -.16, -.10, .09))
    return poses, weight


def bend_limb(delta, pole, a, b):
    direction = kit.unit(delta)
    distance = min(math.hypot(*delta), a + b - .005)
    along = (a*a + distance*distance - b*b) / (2 * distance)
    axis = kit.unit(kit.cross(pole, direction))
    bend = kit.cross(direction, axis)
    upper = add3(scale3(direction, along), scale3(bend, math.sqrt(max(0, a*a - along*along))))
    return axis, scale3(upper, -1/a), scale3(sub3(upper, scale3(direction, distance)), 1/b)


def brace_hand(joints):
    landing = F_HEAVEN_LAND
    a = -joints["arm2R"]["t"][landing][0]
    b = -joints["arm3R"]["t"][landing][0]
    chain = ["arm1R", "chest", "waist"]
    shoulder = kit.world_point(joints, chain, landing)
    target = [shoulder[0] - .45 * a, .28 * b, shoulder[2] - .34 * b]

    def align(x, original):
        z = kit.unit(kit.cross(x, original[3:6]))
        return kit.basis(x, kit.cross(z, x), z)

    for f in range(landing, TOTAL_FRAMES):
        chest = author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f])
        upper = author.mul3(joints["arm1R"]["r"][f], chest)
        lower = author.mul3(joints["arm2R"]["r"][f], upper)
        palm = author.mul3(joints["arm3R"]["r"][f], lower)
        delta = sub3(target, kit.world_point(joints, chain, f))
        _, arm_x, forearm_x = bend_limb(delta, scale3(upper[:3], -1), a, b)
        arm, forearm = align(arm_x, upper), align(forearm_x, lower)
        for name, child, parent in (("arm1R", arm, chest), ("arm2R", forearm, arm), ("arm3R", palm, forearm)):
            joints[name]["r"][f] = author.mul3(child, kit.transpose(parent))

    for name in ("arm1R", "arm2R", "arm3R"):
        rotations = joints[name]["r"]
        for f in range(landing - 3, landing):
            rotations[f] = blend_rotation(rotations[f], rotations[landing], smooth(span(f, landing - 4, landing)))


def place_falling_leg(joints, f, frame, side, plant, yaw, seated, seat_height, leg):
    upper, lower, boot = ["leg" + n + side for n in "123"]
    final = [0, seat_height, -.84 * leg]
    rotation = seated["waist"]
    for name in (upper, lower, boot):
        final = add3(final, kit.apply3(joints[name]["t"][f], rotation))
        rotation = author.mul3(seated[name], rotation)
    delay = 2 if side == "R" else 0
    slide = smooth(span(frame, 50 + delay, LANDING + 4 + delay))
    ankle = lerp3(plant, final, slide)
    lift = pulse(frame, LANDING + 1 + delay, 9, 6)
    ankle[1] += leg * (.32 if side == "L" else .19) * lift
    ankle[0] -= .07 * leg * slide
    foot = blend_rotation(kit.yaw(yaw), rotation, slide)

    hip = kit.world_point(joints, [upper, "waist"], f)
    a, b = -joints[lower]["t"][f][1], -joints[boot]["t"][f][1]
    pole = [.22 if side == "L" else -.22, slide, 1 - slide]
    axis, thigh_y, shin_y = bend_limb(sub3(ankle, hip), pole, a, b)
    thigh = kit.basis(axis, thigh_y, kit.cross(axis, thigh_y))
    shin = kit.basis(axis, shin_y, kit.cross(axis, shin_y))
    joints[upper]["r"][f] = author.mul3(thigh, kit.transpose(joints["waist"]["r"][f]))
    joints[lower]["r"][f] = author.mul3(shin, kit.transpose(thigh))
    joints[boot]["r"][f] = author.mul3(foot, kit.transpose(shin))


def build_opponent_joints(body_nodes, body_type=0):
    rig = body_rig(body_nodes)
    leg = rig["leg"]
    base_wy = rig["waist_y"]
    ankle_y = rig["ankle_y"]
    hip_x = rig["hip_x"]

    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(TOTAL_FRAMES)],
                          "r": [n["r"]] * TOTAL_FRAMES}
              for n in body_nodes}

    fl_def = [ hip_x * 1.25, ankle_y, -0.10 * leg]
    fr_def = [-hip_x * 1.25, ankle_y,  0.14 * leg]

    reactions, weight = reaction_tracks(body_nodes, body_type)
    stride = .19 * leg
    left = [(0, fl_def, 10), (8, [hip_x + 1.10 * stride, ankle_y, .23 * leg], 38),
            (37, [hip_x + .08 * stride, ankle_y, -.12 * leg], 5)]
    right = [(0, fr_def, -12), (26, [-hip_x - 1.04 * stride, ankle_y, .16 * leg], -36)]
    wall = _load_pcm(102000, body_type)["joints"]
    seat_height = _sample_channel(wall[2].get("t"), 48, body_nodes[2]["t"])[1]
    seated = {node["name"]: _sample_channel(wall[i].get("r"), 48, node["r"], is_rot=True)
              for i, node in enumerate(body_nodes)}

    def footsteps(frame, keys):
        pos, yaw = keys[0][1:]
        for start, target, turn in keys[1:]:
            if frame <= start:
                break
            u = span(frame, start, start + 7)
            pos = lerp3(pos, target, smooth(u))
            pos[1] += .17 * leg * math.sin(u * math.pi)
            yaw = lerp(yaw, turn, smooth(u))
        return pos, yaw

    for f in range(TOTAL_FRAMES):
        t = frame_time(f)
        if f <= F_CUT2_E:
            frame = 0
        elif f <= F_CUT4_E:
            frame = round(span(t, T_CUT3, T_CUT5) * HEAVEN_ORIG_FRAMES)
        else:
            frame = HEAVEN_ORIG_FRAMES + round((t - T_CUT5) * KF)
        joints["root"]["t"][f] = [0.0, 0.0, OPP_Z]
        joints["root"]["r"][f] = kit.yaw(180.0)
        if f <= F_CUT2_E:
            guard = smooth(span(t, T_CUT1 - 0.16, T_CUT1 + 0.29))
            recoil = ease_out(span(t, T_SMASH, T_SMASH + 0.15))
            brace = pulse(t, T_CUT2 - 0.06, 0.23, 0.23)
            settle = pulse(t, T_SMASH + 0.27, 0.14, 0.28)
            pose = _interp_pose(_interp_pose(OPP_ALERT, OPP_NERVOUS, guard), OPP_BLINDED, recoil)
            pose["chest"][0] += 9 * brace - 12 * pulse(t, T_SMASH + 0.12, 0.12, 0.2)
            drop = 0.12 + 0.06 * guard + 0.13 * brace + 0.09 * settle
            wx = hip_x * (0.36 * math.sin(8 * t) * (1 - guard) + 0.63 * brace)
            wz = leg * (0.10 * brace - 0.16 * recoil)
            fl, fr, yaw_l, yaw_r = fl_def, fr_def, 10, -12
            rotations = {name: author.euler(angles) for name, angles in pose.items()}
        else:
            rotations = reactions[frame]
            shift, depth, drop = weight[frame]
            wx, wz = stride * shift, leg * depth
            fl, yaw_l = footsteps(frame, left)
            fr, yaw_r = footsteps(frame, right)

        wy = base_wy - drop * leg
        if frame >= 50:
            fall = span(frame, 50, LANDING)
            wy = lerp(wy, seat_height, fall * fall) + .065 * leg * pulse(frame, LANDING + 2, 2, 4)
            wx = lerp(wx, -.07 * leg, smooth(fall))
            wz = lerp(wz, -.84 * leg, smooth(span(frame, 49, LANDING + 3)))
        joints["waist"]["t"][f] = [wx, wy, wz]
        for name, rotation in rotations.items():
            joints[name]["r"][f] = rotation
        if "hailL" in joints:
            joints["hailL"]["r"][f] = author.euler([0.0, 0.0, 3.0 * math.sin(t * 4.0)])
        if "hairR" in joints:
            joints["hairR"]["r"][f] = author.euler([0.0, 0.0, -3.0 * math.sin(t * 4.0)])

        for side, plant, yaw in (("L", fl, yaw_l), ("R", fr, yaw_r)):
            if frame <= 50:
                kit.place_foot(joints, side, f, plant, 1.0, kit.yaw(yaw))
            else:
                place_falling_leg(joints, f, frame, side, plant, yaw, seated, seat_height, leg)

    brace_hand(joints)
    return joints


def dribble_ball(t, elapsed):
    p = attacker_world_pos_m(t)
    phase = elapsed / STRIDE
    tap = (2 * phase + 0.16) % 1
    bounce = 4 * tap * (1 - tap)
    return [p[0] + 1.25 * math.cos(math.tau * phase), 2.0 + 0.78 * bounce,
            p[2] + 8.0 + 2.3 * bounce]


def kick_camera(t):
    u = span(t, T_CUT2, T_CUT3)
    swing = 0.24 * u + 0.76 * smooth(span(t, T_SMASH - 0.06, T_CUT3))
    eye = lerp3([-44.0, 14.2, 39.0], [-21.0, 12.6, 59.0], swing)
    target = lerp3([0.0, 8.8, 18.0], [0.0, 10.4, 25.0], swing)
    return eye, target


def ball_world_pos(t):
    if t < T_CUT1:
        return dribble_ball(t, t)
    if t < T_SMASH:
        start = dribble_ball(T_CUT1 - 1e-4, T_CUT1)
        u = ease_out(span(t, T_CUT1, T_CUT1 + 0.47), 1.65)
        return lerp3(start, CONTACT, u)
    if t < T_CUT3:
        travel = span(t, T_SMASH + 1 / KF, T_CUT3)
        eye, target = kick_camera(T_CUT3)
        # Keep the foreground glow clear of the DS near clip plane.
        near = add3(eye, scale3(kit.unit(sub3(target, eye)), 13.0))
        position = lerp3(CONTACT, near, travel)
        position[1] += 3.45 * math.sin(math.pi * travel) + 2.0 * travel
        return position
    if t < T_CUT5:
        return [0.0, -280.0, 0.0]
    return dribble_ball(t, t - T_CUT5)


def build_ball_nsbca():
    j2_t, j2_r, j2_s = [], [], []
    spin_x = 0.0
    prev_z = ball_world_pos(0.0)[2]
    for f in range(TOTAL_FRAMES):
        t = frame_time(f)
        if F_CUT3_S <= f <= F_CUT4_E:
            p = [0.0, -280.0, 0.0]
        else:
            t_q = min(t, T_CUT3 - 1e-4) if f <= F_CUT2_E else max(t, T_CUT5 + 1e-4)
            p = ball_world_pos(t_q)
        dz = p[2] - prev_z if (f <= F_CUT2_E or f > F_CUT5_S) else 0.0
        prev_z = p[2]
        if f <= F_CUT2_E and t >= T_SMASH:
            spin_x += 36.0
        else:
            spin_x += (dz / 12.56) * 360.0
        j2_t.append([p[0], p[1], p[2]])
        j2_r.append(author.euler([spin_x, 0.0, 0.0]))
        sc = kit.ball_impact_scale(t, T_SMASH, squash=1.48, stretch=1.36, hold=0.12, launch_dur=0.20, axis="z")
        if sc == [1.0, 1.0, 1.0] and (f <= F_CUT0_E or f >= F_CUT5_S):
            phase = ((t if f <= F_CUT0_E else t - T_CUT5) / STRIDE) * 2.0
            tap = pulse(phase % 1.0, 0.84, 0.12, 0.14) * 0.16
            sc = [1.0 + 0.5 * tap, 1.0 - tap, 1.0 + 0.5 * tap]
        j2_s.append(sc)

    joints = [
        {"t": [[0.0, 0.0, 0.0]] * TOTAL_FRAMES, "r": [IDENTITY] * TOTAL_FRAMES, "s": [[1.0, 1.0, 1.0]] * TOTAL_FRAMES},
        {"t": [[0.0, 2.0, 0.0]] * TOTAL_FRAMES, "r": [IDENTITY] * TOTAL_FRAMES, "s": [[1.0, 1.0, 1.0]] * TOTAL_FRAMES},
        {"t": j2_t,                             "r": j2_r,                     "s": j2_s},
        {"t": [[0.0, 0.0, 0.0]] * TOTAL_FRAMES, "r": [IDENTITY] * TOTAL_FRAMES, "s": [[1.0, 1.0, 1.0]] * TOTAL_FRAMES},
    ]
    return author.build_nsbca("bal10985001", TOTAL_FRAMES, joints)


def _impact_jolt(f, beat, eye_amp, look_amp, decay=2.2, length=8):
    e_d, l_d = kit.shake_dual(f, beat, eye_amp, look_amp, decay=decay, length=length)
    dt = f - beat
    if 0 <= dt <= 5:
        sgn = 1.0 if int(round(f)) % 2 == 0 else -1.0
        k_j = eye_amp * 0.72 * math.exp(-dt / 2.2)
        e_d = add3(e_d, [sgn * k_j, -sgn * k_j * 0.65, 0.0])
        l_d = add3(l_d, [-sgn * k_j * 0.55, sgn * k_j * 0.45, 0.0])
    return e_d, l_d


def camera_at(f):
    t = frame_time(f)

    if f <= F_CUT0_E:
        u = span(t, T_CUT0, T_CUT1)
        p = attacker_world_pos_m(min(t, T_CUT1 - 1e-4))
        b = ball_world_pos(min(t, T_CUT1 - 1e-4))
        eye = [
            lerp(-32.0, -40.0, smooth(u)),
            lerp(11.5, 14.0, smooth(u)),
            lerp(p[2] + 34.0, p[2] + 42.0, smooth(u)),
        ]
        target = [
            lerp(p[0], 0.0, u * 0.4),
            lerp(9.0, 10.5, smooth(u)),
            lerp(p[2] + 5.5, b[2] + 3.0, smooth(u)),
        ]
        return eye, target

    if f <= F_CUT1_E:
        u = span(t, T_CUT1, T_CUT2)
        eye = [
            lerp(90.0, 70.0, smooth(u)),
            lerp(15.5, 13.5, smooth(u)),
            lerp(24.0, 29.5, smooth(u)),
        ]
        target = [
            0.0,
            lerp(12.2, 11.6, smooth(u)),
            lerp(17.0, 29.0, smooth(u)),
        ]
        return eye, target

    if f <= F_CUT2_E:
        eye, target = kick_camera(t)
        f_smash = round(lerp(F_CUT2_S, F_CUT2_E, span(T_SMASH, T_CUT2, T_CUT3)))
        e_d, l_d = _impact_jolt(f, f_smash, 3.4, 2.4, decay=2.2, length=8)
        return add3(eye, e_d), add3(target, l_d)

    if f <= F_CUT3_E:
        u = span(f, F_CUT3_S, F_CUT3_E)
        angle = math.radians(lerp(-18.0, 14.0, smooth(u)))
        dist = lerp(35.0, 48.0, u)
        look = pulse(u, 0.45, 0.25, 0.25)
        eye = [math.sin(angle) * dist, lerp(14.5, 12.0, u), OPP_Z - math.cos(angle) * dist]
        target = [-2.5 * look, lerp(16.5, 14.0, u), OPP_Z]
        return eye, target

    if f <= F_CUT4_E:
        u = span(f, F_CUT4_S, F_CUT4_E)
        fall = smooth(span(f, F_HEAVEN_LAND - 5, F_HEAVEN_LAND + 2))
        angle = math.radians(lerp(38.0, 21.0, smooth(u)))
        dist = lerp(46.0, 32.0, smooth(u))
        focus = OPP_Z + 6.0 * fall
        eye = [math.sin(angle) * dist, lerp(19.0, 10.5, smooth(u)) + 3.0 * fall, focus - math.cos(angle) * dist]
        target = [0.0, lerp(14.0, 7.0, fall), focus]
        e_d, l_d = _impact_jolt(f, F_HEAVEN_LAND, 3.0, 2.0, decay=2.0, length=6)
        return add3(eye, e_d), add3(target, l_d)

    u = span(t, T_CUT5, T_END)
    p = attacker_world_pos_m(t)
    follow = smooth(u)
    focus = lerp(OPP_Z + 3, p[2] + 6, follow)
    return [lerp(-56, -34, follow), lerp(14.5, 8.2, follow), focus + lerp(24, 17, follow)], [lerp(6, 9, follow), lerp(8, 11.5, follow), focus]


def roll_degrees(f):
    t = frame_time(f)
    if f <= F_CUT0_E:
        return lerp(-4.0, -8.5, smooth(span(t, T_CUT0, T_CUT1)))
    if F_CUT1_S <= f <= F_CUT1_E:
        return lerp(6.5, 12.0, smooth(span(t, T_CUT1, T_CUT2)))
    if F_CUT2_S <= f <= F_CUT2_E:
        return -4.0 - 11.5 * pulse(t, T_SMASH + 0.08, 0.14, 0.34)
    if F_CUT3_S <= f <= F_CUT3_E:
        return lerp(5.0, -4.5, smooth(span(f, F_CUT3_S, F_CUT3_E)))
    if F_CUT4_S <= f <= F_CUT4_E:
        return lerp(-5.0, -8.0, smooth(span(f, F_CUT4_S, F_CUT4_E)))
    return lerp(11.0, 4.5, smooth(span(t, T_CUT5, T_END)))


def build_alpha_nsbma(name, part_names, alphas_by_part, n_frames=None):
    """Build canon DS NSBMA matching eff10164001 (version=1, flag=1, white diffuse/ambient, per-frame alpha 0..31)."""
    if n_frames is None:
        n_frames = TOTAL_FRAMES
    materials = []
    c_info = 0x2000 | n_frames
    for pname in part_names:
        seq = [max(0, min(31, int(round(a)))) for a in alphas_by_part[pname]]
        if len(set(seq)) == 1:
            a_trk = {"const": seq[0], "info": c_info}
        else:
            a_trk = {"data": seq, "info": n_frames}
        materials.append({
            "name": pname,
            "diffuse":  {"const": 0x7FFF, "info": c_info},
            "ambient":  {"const": 0x7FFF, "info": c_info},
            "specular": {"const": 0x0000, "info": c_info},
            "emission": {"const": 0x0000, "info": c_info},
            "alpha":    a_trk,
        })
    return matanim.nsbma.encode({
        "version": 1,
        "anims": [{"name": name, "frames": n_frames, "flag": 1, "materials": materials}],
    })


def build_effect1_anims(part_names):
    n_f = F_CUT2_E + 2
    joints = {nm: {"t": [[0.0, 0.0, 0.0]] * n_f, "r": [IDENTITY] * n_f, "s": [[0.0, 0.0, 0.0]] * n_f}
              for nm in part_names}
    alphas = {nm: [0] * n_f for nm in part_names}
    cam_eyes = [camera_at(f)[0] for f in range(F_CUT2_E + 1)]

    spark_seeds = [
        (i * math.tau / 6.0, 4.2 + (i % 3) * 1.6, 2.5 + (i % 3) * 1.0, 1.0 if i % 2 == 0 else -1.0)
        for i in range(6)
    ]

    for f in range(n_f):
        if f > F_CUT2_E:
            continue
        t = frame_time(f)
        eye = cam_eyes[f]
        b = ball_world_pos(min(t, T_CUT3 - 1e-4))
        to_cam = kit.unit(sub3(eye, b))

        if t < T_SMASH:
            charge = smooth(span(t, 0.08, 1.45))
            wings = smooth(span(t, 0.18, 1.60))
            tension = smooth(span(t, T_CUT1, T_CUT2))
            snap = smooth(span(t, T_CUT2, T_SMASH))
            pos = sub3(b, scale3(to_cam, 1.8))
            size = (0.42 + 0.76 * wings + 0.20 * tension) * (1 - 0.48 * snap)
            core = add3(b, scale3(to_cam, 2.5))
            for name, center, scale, alpha in (
                ("aura_vague", pos, 0.5 + 0.8 * charge, 20 * charge),
                ("wing_halo", pos, size, 30 * smooth(span(t, 0.18, 0.96))),
                ("charge_core", core, 0.55 + 0.48 * charge + 0.22 * tension, 16 * charge + 8 * tension + 7 * snap),
            ):
                joints[name]["t"][f] = center
                joints[name]["r"][f] = kit.billboard(center, eye)
                joints[name]["s"][f] = [scale] * 3
                alphas[name][f] = round(alpha)

            joints["ground_halo"]["t"][f] = [b[0], 0, b[2]]
            joints["ground_halo"]["r"][f] = kit.yaw(t * 38)
            joints["ground_halo"]["s"][f] = [size, 1, size]
            alphas["ground_halo"][f] = round(10 * charge)

        if T_CUT1 <= t < T_SMASH + 0.05:
            u_w = smooth(span(t, T_CUT1, T_CUT1 + 0.22)) * (1.0 - smooth(span(t, T_SMASH - 0.04, T_SMASH + 0.05)))
            for i in range(4):
                cyc = ((t - T_CUT1) * 2.0 + i * 0.25) % 1.0
                ang = i * math.tau / 4.0 + t * 2.2
                rad = lerp(15.0, 2.5, ease_in(cyc, 1.4))
                pos = [b[0] + math.cos(ang) * rad, b[1] + 2.5 + math.sin(ang) * rad * 0.65, b[2] + math.sin(ang) * rad * 0.45]
                dir_in = sub3(b, pos)
                joints[f"streak{i}"]["t"][f] = pos
                joints[f"streak{i}"]["r"][f] = kit.ribbon(pos, add3(pos, dir_in), eye)
                sc_len = lerp(1.25, 0.45, cyc)
                joints[f"streak{i}"]["s"][f] = [0.90, sc_len, 0.90]
                alphas[f"streak{i}"][f] = int(round(26 * u_w * math.sin(cyc * math.pi)))

        if t >= T_SMASH:
            dt = t - T_SMASH
            anchor = CONTACT
            toward_eye = kit.unit(sub3(eye, anchor))
            flash = pulse(dt, 0.035, 0.12, 0.19)
            bloom = smooth(span(dt, 0.32, 0.54))
            if dt < 0.25:
                center = add3(anchor, scale3(toward_eye, 7))
                size = 1.10 + 0.53 * ease_out(span(dt, 0, 0.22))
            else:
                center = add3(b, scale3(to_cam, 2.6))
                size = 0.26 + 1.36 * bloom
            joints["contact"]["t"][f] = center
            joints["contact"]["r"][f] = kit.billboard(center, eye)
            joints["contact"]["s"][f] = [size] * 3
            alphas["contact"][f] = round(31 * max(flash, bloom))

            joints["ball_light"]["t"][f] = add3(b, scale3(to_cam, 3.1))
            joints["ball_light"]["r"][f] = kit.billboard(b, eye)
            joints["ball_light"]["s"][f] = [1.0 + 0.15 * flash + 0.58 * bloom] * 3
            alphas["ball_light"][f] = 31

            for i in range(2):
                ring = f"kick_ring{i}"
                u = span(dt, i * 0.065, 0.48 + i * 0.1)
                joints[ring]["t"][f] = anchor
                joints[ring]["r"][f] = author.euler([12 + i * 66, -22, dt * 60])
                joints[ring]["s"][f] = [0.14 + 3.6 * ease_out(u, 1.7)] * 3
                alphas[ring][f] = round(30 * (1 - smooth(u)))

            for i, name in enumerate(("rays_outer", "rays_inner")):
                u = span(dt, 0, 0.42 + 0.10 * i)
                joints[name]["t"][f] = add3(anchor, scale3(toward_eye, 4))
                joints[name]["r"][f] = kit.billboard(anchor, eye, (1 - 2 * i) * 18 * u)
                joints[name]["s"][f] = [0.59 + ease_out(u) * (0.62 + 0.32 * i)] * 3
                alphas[name][f] = round(31 * (1 - smooth(u)))

            for i, (scale, alpha) in enumerate([
                (0.35 + 0.91 * ease_out(span(dt, 0, 0.32)), 1 - smooth(span(dt, 0.20, 0.43))),
                (0.42 + 2.95 * ease_in(span(dt, 0.06, 0.60)), 0.8 + 0.2 * math.cos(dt * 12)),
            ]):
                name = f"blast_star{i}"
                pos = add3(anchor, [0, 6 * ease_out(span(dt, 0, 0.4)), 0])
                joints[name]["t"][f] = pos
                joints[name]["r"][f] = kit.billboard(pos, eye)
                joints[name]["s"][f] = [scale] * 3
                alphas[name][f] = round(31 * alpha)

        if 0.65 <= t < T_CUT3:
            u_sp = smooth(span(t, 0.65, 1.20))
            for i, (ang0, r0, h0, sgn) in enumerate(spark_seeds):
                if t < T_SMASH:
                    ang = ang0 + sgn * t * 3.0
                    rad = r0 * (1.0 + 0.25 * smooth(span(t, T_CUT1, T_CUT2)))
                    y_off = 0.5 + ((t * 2.6 + i * 0.37) % 1.0) * (h0 + 3.5)
                    pos = [b[0] + math.cos(ang) * rad, b[1] + y_off, b[2] + math.sin(ang) * rad]
                    twinkle = 0.55 + 0.45 * math.sin(t * 14.0 + i * 1.9)
                    sc = (0.55 + 0.45 * twinkle) * u_sp
                    alp = int(round(29 * u_sp * twinkle))
                else:
                    ub = ease_out(span(t, T_SMASH, T_CUT3), 1.5)
                    ang = ang0 + sgn * t * 4.2
                    rad = lerp(r0, r0 + 34.0, ub)
                    pos = add3(CONTACT, [math.cos(ang) * rad, 2 + ub * (10 + (i % 3) * 5), math.sin(ang) * rad])
                    sc = lerp(1.5, 0.55, ub)
                    alp = int(round(31 * (1.0 - ub * 0.55)))
                joints[f"spark{i}"]["t"][f] = pos
                joints[f"spark{i}"]["r"][f] = kit.billboard(pos, eye, t * 75.0 * sgn)
                joints[f"spark{i}"]["s"][f] = [sc, sc, sc]
                alphas[f"spark{i}"][f] = alp

    nsbca_joints = [{"t": [[0.0, 0.0, 0.0]] * n_f, "r": [IDENTITY] * n_f, "s": [[1.0, 1.0, 1.0]] * n_f}]
    for nm in part_names:
        nsbca_joints.append(joints[nm])
    ctb1 = kit.clip_table([
        ("00_ef", F_CUT0_S, F_CUT0_E),
        ("01_ef", F_CUT1_S, F_CUT1_E),
        ("02_ef", F_CUT2_S, F_CUT2_E),
        ("03_ef", F_CUT2_E + 1, F_CUT2_E + 1),
        ("04_ef", F_CUT2_E + 1, F_CUT2_E + 1),
        ("05_ef", F_CUT2_E + 1, F_CUT2_E + 1),
    ], SPEED)
    return author.build_nsbca("mh_eff01", n_f, nsbca_joints), build_alpha_nsbma("mh_eff01", part_names, alphas, n_f), ctb1


def build_effect2_anims(part_names):
    cut3_len = F_CUT3_E - F_CUT3_S + 1
    cut4_len = F_CUT4_E - F_CUT4_S + 1
    heaven_frames = cut3_len + cut4_len
    n_f = 1 + heaven_frames
    joints = {nm: {"t": [[0.0, 0.0, 0.0]] * n_f, "r": [IDENTITY] * n_f, "s": [[0.0, 0.0, 0.0]] * n_f}
              for nm in part_names}
    alphas = {nm: [0] * n_f for nm in part_names}
    left = kit.pose_track([
        (0, [-16, 29, -6]), (11, [-9, 21, -4]), (16, [-11, 19, -2]),
        (22, [-10, 16, -4]), (31, [-17, 10, -7]), (48, [-23, 4, -11]),
        (64, [-32, 28, -8]),
    ], HEAVEN_ORIG_FRAMES + 1)
    right = kit.pose_track([
        (0, [21, 38, 0]), (22, [16, 26, -4]), (30, [10, 18, -4]),
        (36, [12, 21, -1]), (43, [10, 16, -3]), (49, [1, 24, -5]),
        (55, [-7, 32, -7]), (64, [-10, 45, -6]),
    ], HEAVEN_ORIG_FRAMES + 1)

    for step_idx in range(heaven_frames):
        f = step_idx + 1
        src_f = F_CUT3_S + step_idx if step_idx < cut3_len else F_CUT4_S + (step_idx - cut3_len)
        idx = min(HEAVEN_ORIG_FRAMES, round(step_idx * HEAVEN_ORIG_FRAMES / max(1, heaven_frames - 1)))
        dt = idx / KF
        eye = camera_at(src_f)[0]
        for name in ("sky", "terrace", "columns", "capitals", "inlay", "shadow", "column_shadows"):
            joints[name]["t"][f] = [0, 0, OPP_Z]
            joints[name]["s"][f] = [1, 1, 1]
            alphas[name][f] = 31
        joints["sky"]["s"][f] = [1, 1.4, 1]
        alphas["shadow"][f] = 28
        joints["palace"]["t"][f] = [0, 72, OPP_Z + 260]
        joints["clouds"]["t"][f] = [20 - 14 * dt, -19, OPP_Z + 170]
        for name in ("palace", "clouds"):
            joints[name]["s"][f] = [1, 1, 1]
            alphas[name][f] = 31

        joints["shadow"]["t"][f] = [0, 0, OPP_Z + 5 * smooth(span(idx, 49, LANDING + 3))]

        feathers = [left[idx], right[idx]]
        for i, (x, y, z, fall) in enumerate(art.DRIFTING_FEATHERS, start=2):
            phase = dt * 4.8 + i * 2.4
            lift = smooth(span(idx, 41, 63))
            feathers.append([x + 2.5 * math.sin(phase) + .9 * math.sin(phase * 2),
                             y - fall * dt + .8 * math.cos(phase * 2) + lift * (23 + i),
                             z + 2 * math.cos(phase)])

        for i, (x, y, z) in enumerate(feathers):
            phase = dt * 4.8 + i * 2.4
            pos = [x, y, OPP_Z + z]
            name = f"feather{i}"
            joints[name]["t"][f] = pos
            joints[name]["r"][f] = kit.billboard(pos, eye, 54 * math.sin(phase + .6) + 22 * (-1)**i)
            joints[name]["s"][f] = [.48 + .52 * abs(math.cos(phase)), 1, 1]
            alphas[name][f] = 31

        for i in range(art.GLINT_COUNT):
            name = f"mote{i}"
            phase = i * 2.40
            rise = (i * .38 + dt * (.17 + .045 * (i % 4))) % 1
            radius = 9 + (i * 17 % 19)
            pos = [radius * math.cos(phase + dt * 0.27), 1 + rise * 31,
                   OPP_Z + 0.57 * radius * math.sin(phase + dt * 0.27)]
            twinkle = (0.5 + 0.5 * math.sin(phase + dt * (5 + i % 4))) ** 2
            fade = smooth(span(rise, 0, 0.12)) * (1 - smooth(span(rise, 0.85, 1)))
            if i in (4, 9) and idx >= LANDING:
                drift = ease_out(span(idx, LANDING, LANDING + 12))
                side = 1 if i == 4 else -1
                pos = [side * (5 + 11 * drift), 1 + (6 + side * 2) * drift, OPP_Z + 4]
                fade = pulse(idx, LANDING + 2, 2, 4)
            joints[name]["t"][f] = pos
            joints[name]["r"][f] = kit.billboard(pos, eye, 10 * math.sin(dt + phase))
            joints[name]["s"][f] = [0.87 + .81 * twinkle] * 3
            alphas[name][f] = round((21 + 10 * twinkle) * fade)

    nsbca_joints = [{"t": [[0.0, 0.0, 0.0]] * n_f, "r": [IDENTITY] * n_f, "s": [[1.0, 1.0, 1.0]] * n_f}]
    for nm in part_names:
        nsbca_joints.append(joints[nm])
    ctb2 = kit.clip_table([
        ("00_ef", 0, 0),
        ("01_ef", 0, 0),
        ("02_ef", 0, 0),
        ("03_ef", 1, cut3_len),
        ("04_ef", cut3_len + 1, heaven_frames),
        ("05_ef", 0, 0),
    ], SPEED)
    return author.build_nsbca("mh_eff02", n_f, nsbca_joints), build_alpha_nsbma("mh_eff02", part_names, alphas, n_f), ctb2


def build_motion_pacs():
    pcm_dir = DATA / "model" / "char" / "pcm"
    pcm_entries = []
    for bt in (0, 1, 2):
        body_nodes = api.model_json(f"model/char/pbb/pbb970{bt}00.nsbmd")["nodes"]
        at_j = build_attacker_joints(body_nodes, body_type=bt)
        df_j = build_opponent_joints(body_nodes, body_type=bt)

        all_f = TOTAL_FRAMES * 2
        merged = []
        for n in body_nodes:
            nm = n["name"]
            merged.append({
                "t": at_j[nm]["t"] + df_j[nm]["t"],
                "r": at_j[nm]["r"] + df_j[nm]["r"],
                "s": [[1.0, 1.0, 1.0]] * all_f,
            })

        clips = []
        for nn, s, e in CUTS:
            clips.append((f"{nn}_at_s0", s, e))
        for nn, s, e in CUTS:
            clips.append((f"{nn}_df_s0", TOTAL_FRAMES + s, TOTAL_FRAMES + e))

        ctb_bytes = kit.clip_table(clips, SPEED)
        bca_bytes = author.build_nsbca(f"pcm{ACT}{bt:02d}", all_f, merged)
        pac_name = f"pcm{ACT}{bt:02d}.pac"
        kit.write_pac(pcm_dir / pac_name, [
            ("00.bin", b""),
            ("01.ctb", ctb_bytes),
            ("02.nsbca", bca_bytes),
            ("03.bin", b""),
            ("04.bin", b""),
            ("05.bin", b""),
        ])
        pcm_entries.append({"code": ACT * 100 + bt, "file": pac_name})
    kit.add_pack_entries(pcm_dir / "pack.json", pcm_entries)

    bal_dir = DATA / "model" / "pac" / "bal_pac"
    bal_ctb = kit.clip_table([(f"{nn}_bl", s, e) for nn, s, e in CUTS], SPEED)
    bal_bca = build_ball_nsbca()
    bal_pac = f"bal{ACT}01.pac"
    kit.write_pac(bal_dir / bal_pac, [
        ("00.bin", b""),
        ("01.ctb", bal_ctb),
        ("02.nsbca", bal_bca),
        ("03.bin", b""),
        ("04.bin", b""),
        ("05.bin", b""),
    ])
    kit.add_pack_entries(bal_dir / "pack.json", [{"code": ACT * 100 + 1, "file": bal_pac}])

    cmr_dir = DATA / "model" / "pac" / "cmr"
    tpl_cmr_nsbmd = (cmr_dir / "cmr10119000.pac" / "00.nsbmd").read_bytes()
    rig_nodes = api.model_json("model/pac/cmr/cmr10119000.pac/00.nsbmd")["nodes"]
    cmr_cuts = [(f"{nn}_cm", s, e) for nn, s, e in CUTS]
    cmr_bca = kit.camera_nsbca(rig_nodes, cmr_cuts, camera_at, roll_degrees)
    cmr_ranges = []
    pos = 0
    for name, s, e in cmr_cuts:
        length = e - s
        cmr_ranges.append((name, pos, pos + length))
        pos += length + 1
    cmr_ctb = kit.clip_table(cmr_ranges, SPEED)
    cmr_pac = f"cmr{ACT}00.pac"
    kit.write_pac(cmr_dir / cmr_pac, [
        ("00.nsbmd", tpl_cmr_nsbmd),
        ("01.nsbca", cmr_bca),
        ("02.ctb", cmr_ctb),
    ])
    kit.add_pack_entries(cmr_dir / "pack.json", [{"code": ACT * 100, "file": cmr_pac}])


def build_effect_pacs():
    eff_dir = DATA / "effect3d" / "eff"
    efct_hdr = b"EFCT_20070702" + b"\x00" * 19
    nsbmd1, nsbmd2, parts1, parts2 = art.build_effect_nsbmds()

    bca1, bma1, ctb1 = build_effect1_anims(parts1)
    bca2, bma2, ctb2 = build_effect2_anims(parts2)

    entries = []
    for n, nsbmd, ctb_b, bca, bma in ((1, nsbmd1, ctb1, bca1, bma1), (2, nsbmd2, ctb2, bca2, bma2)):
        pac_name = f"eff{ACT * 100 + n}.pac"
        kit.write_pac(eff_dir / pac_name, [
            ("00.efct",  efct_hdr),
            ("01.nsbmd", nsbmd),
            ("02.ctb",   ctb_b),
            ("03.nsbca", bca),
            ("04.nsbma", bma),
            ("05.bin",   b""),
            ("06.bin",   b""),
        ])
        entries.append({"code": ACT * 100 + n, "file": pac_name})
    kit.add_pack_entries(eff_dir / "pack.json", entries)


SOUND_INDEX = {name: i + 1 for i, (name, _, _, _) in enumerate(art.REAL_IE3_CUES)}

SOUND_TIMELINE = [
    ("00", 0.14, "holy_swell"),
    ("00", 0.62, "windup_glint"),
    ("01", T_CUT1 + 0.10, "plant_step"),
    ("01", T_CUT1 + 0.22, "windup_whoosh"),
    ("01", T_CUT2 - 0.14, "windup_glint"),
    ("02", T_SMASH, "smash_kick"),
    ("02", T_SMASH + 2 / KF, "whiteout_blast"),
    ("03", T_CUT3 + 0.04, "heaven_chime"),
    ("03", T_CUT3 + 0.98, "heaven_bell"),
    ("04", T_CUT4 + (F_HEAVEN_LAND - F_CUT4_S) / KF, "plant_step"),
    ("05", T_CUT5 + 0.04, "reality_snap"),
]
for cut, start, taps in [("00", T_CUT0, 3), ("05", T_CUT5, 3)]:
    for tap_index in range(taps):
        beat = start + (tap_index + 0.84) * STRIDE / 2
        SOUND_TIMELINE.append((cut, beat, f"drib_tap{1 + tap_index % 2}"))


def sound_cues(cut_idx):
    nn, s_k, e_k = CUTS[cut_idx]
    t0 = [T_CUT0, T_CUT1, T_CUT2, T_CUT3, T_CUT4, T_CUT5][cut_idx]
    t1 = [T_CUT1, T_CUT2, T_CUT3, T_CUT4, T_CUT5, T_END][cut_idx]
    lines = []
    for cnn, sec, cname in sorted(SOUND_TIMELINE):
        if cnn != nn:
            continue
        u = span(sec, t0, t1)
        tick = max(0, round(u * (e_k - s_k) / SPEED))
        lines.append(f"        at_frame {tick} {{\n            play_se 2, {SOUND_INDEX[cname]} &\n        }}\n")
    return "".join(lines)


@kit.gate_draws
def act_script():
    """Canon Level-5 solo dribble act script (modeled on Heaven's Time 101190 / Angel Ball 101640)."""
    last = CUTS[-1][0]
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(1, 0)
    set &L2, op_4011(2, 0)
    set &L4, op_4012(1)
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
    create_player L2, 0, 1
    load_player_motion L2, 0
    set_player_pos L2, 0, 0.0, 0.0, 0.0
    wait_chars_loaded &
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
    set &L3, sub(op_4005("{last}_cm"), 12)
    fade_in 1 &"""]

    for i, (nn, s_k, e_k) in enumerate(CUTS):
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
        ]
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        body.append(f'            op_3048 "{nn}_cm" &')

        extra = ""
        if nn == "00":
            body += [
                "            op_3071 0.0, 0.0, 0.0, 0.0 &",
                "            op_3083 L1, 0, 1 &",
                "            op_3083 L2, 0, 1 &",
                "            op_3081 0, 1 &",
            ]
            extra = "        at_frame 14 {\n            move_sprite 0, 128, 162, 18\n        }\n"
        elif nn == "02":
            tick_smash = max(0, round(span(T_SMASH, T_CUT2, T_CUT3) * (e_k - s_k) / SPEED))
            tick_white = max(0, round(span(T_WHITE, T_CUT2, T_CUT3) * (e_k - s_k) / SPEED))
            extra = (
                f"        at_frame {tick_smash} {{\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "            op_3077 1 &\n"
                "        }\n"
                f"        at_frame {tick_white} {{\n"
                "            move_sprite 0, -120, 162, 12 &\n"
                "            fade_out 33, 10 &\n"
                "        }\n"
            )
        elif nn == "03":
            body += [
                "            set_effect_mode 0, 0 &",
                "            op_3071 0.0, 2000.0, 0.0, 0.0 &",
                "            op_3083 L1, 0, 0 &",
                "            op_3083 L2, 0, 0 &",
                "            op_3081 0, 0 &",
                "            fade_in 33, 10 &",
            ]
        elif nn == "04":
            extra = (
                f"        at_frame {round((F_HEAVEN_LAND - F_CUT4_S) / SPEED)} {{\n"
                "            fade_out 33, 10 &\n"
                "        }\n"
            )
        elif nn == "05":
            body += [
                "            op_3071 0.0, 0.0, 0.0, 0.0 &",
                "            op_3083 L1, 0, 1 &",
                "            op_3083 L2, 0, 1 &",
                "            op_3081 0, 1 &",
                "            fade_in 33, 8 &",
            ]
            extra = (
                "        at_frame L3 {\n"
                "            fade_out 1\n"
                "        }\n"
            )

        lines.append(
            "    timeline 0 {\n"
            "        at_frame 0 {\n" + "\n".join(body) + "\n        }\n"
            + extra
            + sound_cues(i)
            + "    }"
        )

    lines.append(
        "    if eq(op_4013(), 1) {\n"
        "        play_se 0, 31 &\n"
        "    }\n"
        "    else 1 {\n"
        "        play_se 0, 32 &\n"
        "    }\n"
        "    op_3071 0.0, 0.0, 0.0, 0.0 &\n"
        "    free_player L1, 0\n"
        "    free_player L2, 0\n"
        "    free_ball 0\n"
        "    free_effect 0\n"
        + "".join(f"    free_effect {n}\n" for n in EFFECTS)
        + "    free_sprite 0\n"
        "    nameplate_destroy\n"
        "    switch op_401a() {\n"
        "        case 2, 1, 2, 8\n"
        "        op_304d L1, L2\n"
        "        break 2\n"
        "    }\n"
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


BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"

LETTERS = [
    ("ミ", 255, (4, 21),    255, (9, 16)),   # ミラージュシュート
    ("ニ", 133, (45, 61),   333, (26, 32)),  # スピニングカット / ライトニングアクセル
    ("チ", 118, (102, 118), 268, (22, 29)),  # カマイタチ / トカチェフボンバー
    ("ュ", 104, (35, 47),   104, (24, 29)),  # イリュージョンボール
    ("ア", 105, (83, 100),  379, (9, 16)),   # ダッシュアクセル / アステロイドベルト
    ("ー", 104, (49, 62),   104, (30, 35)),  # イリュージョンボール
    ("ヘ", 210, (9, 28),    210, (9, 17)),   # ヘブンズタイム
    ("ブ", 210, (31, 51),   288, (48, 56)),  # ヘブンズタイム / ユニバースブラスト
    ("ン", 210, (53, 71),   104, (48, 54)),  # ヘブンズタイム / イリュージョンボール
]
BANNER_GAPS = [2, 2, 1, 2, 2, 2, 2, 2]
PLATE_GAPS  = [1, 1, 1, 1, 1, 1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{bsrc:03d}.png", kit.BANNER_INK, *bcols)
                     for _, bsrc, bcols, _, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{psrc:08d}.png", kit.PLATE_INK, *pcols)
                    for _, _, _, psrc, pcols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c210.png", banner_glyphs, BANNER_GAPS, cell=192)
    meta = json.loads((BANNERS / "mbv_c210.json").read_text())
    meta["Cells"][0]["w"] = 192
    banner.with_suffix(".json").write_text(json.dumps(meta, indent=4))
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000210.png", plate_glyphs, PLATE_GAPS)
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


def add_hissatsu():
    game = GameData()
    commands = game.load_commands()
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[325]  # Canon オーロラドリブル (1-player Wind dribble template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 5,       # Hissatsu Dribble
        "element": 1,        # Wind (風)
        "tpCost": 40,
        "power": 52,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 0,
        "growthType": 101,   # 改/真 growth (matches canon Heaven's Time & Aurora Dribble)
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    return game.save_commands(commands)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation & effect pacs")
    parser.add_argument("--player", default=str(DEFAULT_PLAYER), help="unitNo or name to teach ミニチュアーヘブン to")
    parser.add_argument("--slot", type=int, default=DEFAULT_SLOT, help="learn slot (0..3) on the player")
    args = parser.parse_args()

    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation & effect pacs written")
        return

    sew_bytes = art.install_real_ie3_sound_bank(DATA / "sound", SOUND_BANK)
    save_scripts()
    build_name_images()
    written = add_hissatsu()
    print(f"wrote {NAME} (slot {SLOT}, act {ACT}, Wind TP 40 Pow 52, SEW {sew_bytes}B): {', '.join(written)}")
    if args.player:
        players = GameData().load_players()
        unit = next((p for p in players if str(p.get("unitNo")) == str(args.player)), None)
        if not unit or SLOT not in [unit.get(f"learn{i}Command") for i in range(4)]:
            res = teach.teach_move(args.player, SLOT, slot_idx=args.slot, level=1, min_tp=80)
            print(f"taught {res['cmd_name']} ({res['cmd_id']}) to {res['nickname']} ({res['unitNo']}) slot {res['slot']}")


if __name__ == "__main__":
    main()
