#!/usr/bin/env python3
"""Mod recipe for めっちゃレトロ ("So Retro"): Earth (山) TP 30 Power 50 solo gag Dribble hissatsu.

Literally recreates the viral 29-frame "So Retro" Mario GIF in proper Inazuma Eleven 3 3D:
  00 (IE3 Stadium Intro & Retro Warp, 0.00 -> 1.15 s):
     Normal IE3 3D stadium dribble setup as L1 approaches L2, strikes an earnest pose as the
     めっちゃレトロ banner slides in, and triggers an 8-bit coin/warp flash dropping into the
     cursed mismatched 3D side-scroller diorama.
  01 ("So Retro" GIF Part 1 — Stiff Jump, ? Block Bonk & Mushroom Sprout, 1.15 -> 3.05 s):
     Locked flat side-scroller telephoto camera over the dithered cyan sky, glossy NSMB green
     grass strip & warp pipe, and 8-bit orange ? block. At intentionally choppy GIF stepping,
     L1 floats diagonally up in a frozen pose to headbutt the ? block -> it snaps into a solid
     flat dark-maroon cube and the 3D SMB3 Super Mushroom emerges and slides right.
  02 ("So Retro" GIF Part 2 — Goomba Pancake Stomp & Cursed Vertical Stretch, 3.05 -> 5.05 s):
     L1 drifts stiffly down onto defender L2 (hunched like a Goomba), stomps L2 paper-thin
     straight through the floor, catches the falling mushroom on their head, flickers through
     the iconic shrink -> TALL -> normal -> SUPER TALL vertical stretch, and stiffly slides right!
  03 (Dynamic 3D Perspective Finale, 5.05 -> 6.65 s):
     Camera breaks out of 2D side-view into a dramatic low 3D hero tracking shot revealing the
     true 3D pipe, floating maroon cube, and grass platform receding behind absurdly tall
     vertically-stretched L1 gliding past with the soccer ball amid 8-bit stars & speed lines!

Usage: .venv/bin/python tools/mods/meccha_retro.py [--dry-run] [--player UNIT_OR_NAME]; then `make mod`.
"""

import argparse
import math

import hissatsu_kit as kit
import meccha_retro_art as art
import teach_move as teach
from hissatsu_kit import DATA, add3, sub3, scale3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse, clamp01

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 476
ACT = 109900
NAME = "めっちゃレトロ"
DESCRIPTION = "[山/やま]\u3000ＴＰ３０\u3000[１人/ひとり]\nオフェンス[技/わざ]"
DEFAULT_PLAYER = 12  # メガネ (目金 欠流)
SOUND_BANK = "3D_9900"

KF = 30
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


# Master timeline (seconds)
T_CUT0 = 0.00
T_FLASH = 0.96
T_CUT1 = 1.15
T_CUT2 = 3.05
T_CUT3 = 5.25
T_END = 7.15

CUT_TIMES = [
    ("00", T_CUT0, T_CUT1),
    ("01", T_CUT1, T_CUT2),
    ("02", T_CUT2, T_CUT3),
    ("03", T_CUT3, T_END),
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
CUT_MAP = {nn: (a, b) for nn, a, b in CUT_TIMES}
FRAMES = CUTS[-1][2] + 2

# 29 discrete GIF frames (F000 .. F028) across Cut 01 + Cut 02 (1.15s -> 5.25s = 4.10s)
# Slight extra hold on the pancake stomp (F016-F017) & growth flicker (F022-F025) so every gag beat lands!
N_GIF = 29
GIF_WEIGHTS = [
    1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.15,          # F000..F006: stiff jump & ? block bonk
    1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0,      # F007..F014: maroon block + mushroom rise & slide
    1.1, 1.35, 1.55, 1.05, 1.0, 1.1,             # F015..F020: Goomba pancake stomp (extra crisp!) + mushroom drop
    1.05, 1.15, 1.20, 1.15, 1.25,                # F021..F025: shrink -> TALL -> normal -> SUPER TALL flicker
    0.95, 0.95, 1.0,                             # F026..F028: stiff slide right!
]
_GIF_CUM = [0.0]
for _w in GIF_WEIGHTS:
    _GIF_CUM.append(_GIF_CUM[-1] + _w)
_GIF_TOTAL = _GIF_CUM[-1]

# World layout coordinates (side-scroller view from -X looking +X: +Z goes LEFT -> RIGHT!)
PIPE_Z = -22.0
QBLOCK_Z = 10.0
QBLOCK_Y = 44.0
QBLOCK_SIZE = 13.4
MARIO_START_Z = 0.0
GOOMBA_Z = 29.0
BALL_WAIT_Z = 42.0


def gif_time(gf):
    idx = max(0, min(N_GIF, int(math.floor(gf))))
    frac = gf - idx
    if idx >= N_GIF:
        return T_CUT3
    c0, c1 = _GIF_CUM[idx], _GIF_CUM[idx + 1]
    return T_CUT1 + (T_CUT3 - T_CUT1) * ((c0 + frac * (c1 - c0)) / _GIF_TOTAL)


def gif_step(t):
    """Quantized GIF frame index 0..28 for t in [T_CUT1, T_CUT3)."""
    if t < T_CUT1:
        return -1
    if t >= T_CUT3:
        return N_GIF
    u = ((t - T_CUT1) / (T_CUT3 - T_CUT1)) * _GIF_TOTAL
    for i in range(N_GIF):
        if u < _GIF_CUM[i + 1]:
            return i
    return N_GIF - 1


# ---------------------------------------------------------------- exact 29-frame GIF state table

def mario_gif_state(gf):
    """Return (z, y, scale_xyz) for L1 on discrete GIF frame gf (0..28)."""
    # F000..F005: Stiff diagonal float up from grass into bottom of `?` block!
    if gf <= 5:
        u = gf / 5.0
        z = lerp(MARIO_START_Z, QBLOCK_Z, u)
        y = lerp(0.0, 13.5, u)  # Head top ~y=38.0 bonks block bottom at y=37.3!
        return z, y, [1.0, 1.0, 1.0]
    # F006: Brief hold right under bumped `?` block
    if gf == 6:
        return QBLOCK_Z + 1.0, 13.0, [1.0, 1.0, 1.0]
    # F007..F014: Awkward stiff diagonal float across toward Goomba's head!
    if gf <= 14:
        u = (gf - 6) / 8.0
        z = lerp(QBLOCK_Z + 1.0, GOOMBA_Z, u)
        y = lerp(13.0, 20.0, min(1.0, u * 1.15)) if gf <= 11 else lerp(20.0, 18.5, (gf - 11) / 3.0)
        return z, y, [1.0, 1.0, 1.0]
    # F015..F018: Goomba pancake stomp descent onto grass!
    if gf == 15:
        return GOOMBA_Z, 17.5, [1.0, 1.0, 1.0]
    if gf == 16:
        return GOOMBA_Z, 9.2, [1.0, 1.0, 1.0]
    if gf == 17:
        return GOOMBA_Z, 1.8, [1.0, 1.0, 1.0]
    # F018..F021: Stands completely frozen on the grass waiting for mushroom to land on head!
    if gf <= 21:
        return GOOMBA_Z, 0.0, [1.0, 1.0, 1.0]
    # F022..F025: Iconic cursed vertical stretch flicker (shrink -> TALL -> normal -> SUPER TALL!)
    if gf == 22:
        return GOOMBA_Z, 0.0, [1.0, 0.78, 1.0]
    if gf == 23:
        return GOOMBA_Z, 0.0, [0.92, 1.68, 0.92]
    if gf == 24:
        return GOOMBA_Z, 0.0, [1.0, 1.0, 1.0]
    if gf == 25:
        return GOOMBA_Z, 0.0, [0.88, 1.86, 0.88]
    # F026..F028: Giant vertically-stretched L1 stiffly slides right!
    u = (gf - 25) / 3.0
    return lerp(GOOMBA_Z, 59.0, u), 0.0, [0.88, 1.86, 0.88]


def goomba_gif_state(gf):
    """Return (z, y, scale_xyz) for defender L2 on discrete GIF frame gf (0..28)."""
    if gf <= 15:
        creep = lerp(GOOMBA_Z + 3.0, GOOMBA_Z, min(1.0, gf / 4.0))
        return creep, 0.0, [1.10, 0.88, 1.10]
    if gf == 16:
        return GOOMBA_Z, 0.0, [1.55, 0.42, 1.55]
    if gf == 17:
        return GOOMBA_Z, 0.0, [1.98, 0.07, 1.98]
    # F018+: Squashed clean through the floor and vanished!
    return GOOMBA_Z, -50.0, [0.0, 0.0, 0.0]


def mushroom_gif_state(gf):
    """Return (visible, z, y) for the 3D SMB3 Super Mushroom on GIF frame gf (0..28)."""
    if gf < 7 or gf >= 21:
        return False, QBLOCK_Z, QBLOCK_Y
    # F007..F010: Rises straight out of the top of the flat dark-maroon block (Z-buffer clips lower half!)
    if gf <= 10:
        u = (gf - 7) / 3.0
        return True, QBLOCK_Z, lerp(QBLOCK_Y + 1.0, QBLOCK_Y + 13.0, u)
    # F011..F014: Slides stiffly horizontally to the right until directly over Goomba/Mario!
    if gf <= 14:
        u = (gf - 10) / 4.0
        return True, lerp(QBLOCK_Z, GOOMBA_Z, u), QBLOCK_Y + 13.0
    # F015..F020: Falls straight down vertically onto L1's head!
    u = (gf - 14) / 6.0
    return True, GOOMBA_Z, lerp(QBLOCK_Y + 13.0, 28.0, u)


# ---------------------------------------------------------------- ball trajectory

def ball_track():
    t_list, r_list, s_list = [], [], []
    spin_ang = 0.0
    prev_z = 5.0
    for f in range(FRAMES):
        t = f / KF
        if t < T_CUT1:
            # Cut 00: Normal IE3 dribble tap in front of L1 on the stadium pitch
            u = smooth(span(t, 0.0, 0.72))
            z = lerp(-4.0, 5.5, u)
            y = 2.2 + 1.2 * abs(math.sin(u * math.pi * 2.0)) * (1.0 - 0.5 * u)
            pos = [0.0, y, z]
            sc = [1.0, 1.0, 1.0]
        elif t < T_CUT3:
            # Cuts 01..02: Sits innocently on the retro grass just past the Goomba, then pushed along by tall L1!
            gf = gif_step(t)
            if gf <= 25:
                z = BALL_WAIT_Z
            else:
                mz, _, _ = mario_gif_state(gf)
                z = max(BALL_WAIT_Z, mz + 5.0)
            pos = [0.0, 2.2, z]
            sc = [1.0, 1.0, 1.0]
        else:
            # Cut 03: Rolling cleanly in front of tall stretched L1 as they slide away taking a bow!
            u = span(t, T_CUT3, T_END)
            z = lerp(64.5, 134.0, u)
            y = 2.2 + 0.35 * abs(math.sin(u * math.pi * 5.0))
            pos = [0.0, y, z]
            sc = [1.0, 1.0, 1.0]

        dz = pos[2] - prev_z
        prev_z = pos[2]
        spin_ang += dz * 24.0
        t_list.append(pos)
        r_list.append(author.euler([spin_ang, 0.0, 0.0]))
        s_list.append(sc)
    return t_list, r_list, s_list


# ---------------------------------------------------------------- player animations (L1 Attacker & L2 Defender)

def _init_joints(body_nodes):
    joints = {}
    for node in body_nodes:
        joints[node["name"]] = {
            "t": [list(node["t"]) for _ in range(FRAMES)],
            "r": [list(node["r"]) for _ in range(FRAMES)],
        }
    return joints


def _apply_pose(joints, f, pose):
    for jname, angs in pose.items():
        if jname in joints:
            joints[jname]["r"][f] = author.euler(angs)


def _lerp_pose(a, b, u):
    keys = set(a) | set(b)
    return {k: lerp3(a.get(k, [0.0, 0.0, 0.0]), b.get(k, [0.0, 0.0, 0.0]), u) for k in keys}


# Authentic rigid SMB1 "Mario" standing/mid-stride pose (hilariously frozen throughout Cuts 01-02!)
MARIO_FROZEN_POSE = {
    "waist": [4.0, 0.0, 0.0],
    "chest": [2.0, 0.0, 0.0],
    "head":  [-4.0, 0.0, 0.0],
    # Stiff blocky side-scroller arms angled slightly down & out like the 8-bit sprite!
    "arm1L": [0.0, -18.0, -52.0],
    "arm2L": [0.0, -24.0, 0.0],
    "arm3L": [0.0, 0.0, 0.0],
    "arm1R": [0.0, 22.0, 52.0],
    "arm2R": [0.0, 22.0, 0.0],
    "arm3R": [0.0, 0.0, 0.0],
    # Rigid awkward tiny-step legs (never moving a muscle as he floats through the air!)
    "leg1L": [-22.0, 0.0, 0.0],
    "leg2L": [14.0, 0.0, 0.0],
    "leg3L": [8.0, 0.0, 0.0],
    "leg1R": [18.0, 0.0, 0.0],
    "leg2R": [10.0, 0.0, 0.0],
    "leg3R": [-12.0, 0.0, 0.0],
}

# Cut 00: Earnest heroic IE3 stance before snapping into the cursed retro GIF!
HERO_DRIBBLE_A = {
    "waist": [14.0, -10.0, 0.0],
    "chest": [8.0, 12.0, 0.0],
    "head":  [-12.0, -4.0, 0.0],
    "arm1L": [10.0, -28.0, -58.0],
    "arm2L": [0.0, -55.0, 0.0],
    "arm1R": [-10.0, 20.0, 62.0],
    "arm2R": [0.0, 48.0, 0.0],
    "leg1L": [-32.0, 0.0, 0.0],
    "leg2L": [42.0, 0.0, 0.0],
    "leg3L": [-10.0, 0.0, 0.0],
    "leg1R": [20.0, 0.0, 0.0],
    "leg2R": [24.0, 0.0, 0.0],
    "leg3R": [-16.0, 0.0, 0.0],
}

HERO_POSE = {
    "waist": [-4.0, 16.0, 0.0],
    "chest": [-4.0, -10.0, 0.0],
    "head":  [-8.0, -8.0, 0.0],
    # Classic triumphant IE3 fist-up / point pose right before the retro gag!
    "arm1L": [-14.0, -35.0, -62.0],
    "arm2L": [0.0, -72.0, 0.0],
    "arm1R": [10.0, 18.0, -18.0],
    "arm2R": [0.0, 26.0, 0.0],
    "leg1L": [-12.0, 0.0, -6.0],
    "leg2L": [16.0, 0.0, 0.0],
    "leg3L": [-4.0, 0.0, 0.0],
    "leg1R": [10.0, 0.0, 6.0],
    "leg2R": [14.0, 0.0, 0.0],
    "leg3R": [-10.0, 0.0, 0.0],
}

# Cut 03: Theatrical formal stage bow while rigidly sliding away at 1.86x vertical stretch!
TALL_BOW_READY = {
    "waist": [0.0, 0.0, 0.0],
    "chest": [0.0, 0.0, 0.0],
    "head":  [0.0, 0.0, 0.0],
    "arm1L": [0.0, -18.0, -56.0],
    "arm2L": [0.0, -18.0, 0.0],
    "arm1R": [0.0, 22.0, 56.0],
    "arm2R": [0.0, 22.0, 0.0],
    "leg1L": [0.0, 0.0, 0.0],
    "leg2L": [0.0, 0.0, 0.0],
    "leg3L": [0.0, 0.0, 0.0],
    "leg1R": [0.0, 0.0, 0.0],
    "leg2R": [0.0, 0.0, 0.0],
    "leg3R": [0.0, 0.0, 0.0],
}

TALL_BOW_POSE = {
    # Deep deadpan formal bow straight forward (+Z) WITHOUT changing direction!
    "waist": [52.0, 0.0, 0.0],
    "chest": [34.0, 0.0, 0.0],
    "head":  [14.0, 0.0, 0.0],
    # Polite formal arms tucked cleanly at sides/waist (zero awkward twisting!)
    "arm1L": [10.0, -14.0, -72.0],
    "arm2L": [0.0, -24.0, 0.0],
    "arm3L": [0.0, 0.0, 0.0],
    "arm1R": [10.0, 14.0, 72.0],
    "arm2R": [0.0, 24.0, 0.0],
    "arm3R": [0.0, 0.0, 0.0],
    # Feet neatly together, completely frozen, sliding straight forward off-screen!
    "leg1L": [-4.0, 0.0, 0.0],
    "leg2L": [6.0, 0.0, 0.0],
    "leg3L": [-2.0, 0.0, 0.0],
    "leg1R": [-4.0, 0.0, 0.0],
    "leg2R": [6.0, 0.0, 0.0],
    "leg3R": [-2.0, 0.0, 0.0],
}

# Defender L2 "Goomba" grumpy stiff squat stance!
GOOMBA_POSE = {
    "waist": [20.0, 0.0, 0.0],
    "chest": [14.0, 0.0, 0.0],
    "head":  [-24.0, 0.0, 0.0],
    "arm1L": [14.0, -16.0, -64.0],
    "arm2L": [0.0, -44.0, 0.0],
    "arm1R": [14.0, 16.0, 64.0],
    "arm2R": [0.0, 44.0, 0.0],
    "leg1L": [-28.0, 0.0, -12.0],
    "leg2L": [52.0, 0.0, 0.0],
    "leg3L": [-24.0, 0.0, 0.0],
    "leg1R": [-28.0, 0.0, 12.0],
    "leg2R": [52.0, 0.0, 0.0],
    "leg3R": [-24.0, 0.0, 0.0],
}


def attacker_track(body_nodes):
    joints = _init_joints(body_nodes)
    root = joints["root"]
    root["s"] = [[1.0, 1.0, 1.0] for _ in range(FRAMES)]
    waist_y0 = body_nodes[2]["t"][1]

    for f in range(FRAMES):
        t = f / KF
        if t < T_CUT1:
            # Cut 00: Normal IE3 stadium dribble into earnest heroic stance
            u_run = smooth(span(t, 0.0, 0.62))
            u_pose = smooth(span(t, 0.50, 0.86))
            z = lerp(-9.0, 0.0, u_run)
            bob = abs(math.sin(u_run * math.pi * 2.0)) * 1.1 * (1.0 - u_pose)
            root["t"][f] = [0.0, bob, z]
            root["r"][f] = author.euler([0.0, lerp(0.0, -10.0, u_pose), 0.0])
            root["s"][f] = [1.0, 1.0, 1.0]
            joints["waist"]["t"][f][1] = waist_y0 - 1.2 * (1.0 - u_pose)
            _apply_pose(joints, f, _lerp_pose(HERO_DRIBBLE_A, HERO_POSE, u_pose))
        elif t < T_CUT3:
            # Cuts 01..02: EXACT quantized 29-frame GIF motion & completely frozen Mario sprite pose!
            gf = gif_step(t)
            z, y, sc = mario_gif_state(gf)
            root["t"][f] = [0.0, y, z]
            root["r"][f] = author.euler([0.0, 0.0, 0.0])
            root["s"][f] = sc
            joints["waist"]["t"][f][1] = waist_y0 - 0.5
            _apply_pose(joints, f, MARIO_FROZEN_POSE)
        else:
            # Cut 03: Absurdly tall vertically-stretched L1 keeps sliding forward (+Z) and bows deeply WITHOUT changing direction!
            u_slide = span(t, T_CUT3, T_END)
            u_ready = smooth(span(t, T_CUT3 + 0.18, T_CUT3 + 0.45))
            u_bow = smooth(span(t, T_CUT3 + 0.40, T_CUT3 + 0.95))
            z = lerp(59.0, 128.0, u_slide)
            root["t"][f] = [0.0, 0.0, z]
            root["r"][f] = author.euler([0.0, 0.0, 0.0])  # Stay facing straight +Z (zero direction change!)
            root["s"][f] = [0.88, 1.86, 0.88]
            joints["waist"]["t"][f][1] = waist_y0 - 0.5 * u_bow
            base_pose = _lerp_pose(MARIO_FROZEN_POSE, TALL_BOW_READY, u_ready)
            _apply_pose(joints, f, _lerp_pose(base_pose, TALL_BOW_POSE, u_bow))
    return [joints[n["name"]] for n in body_nodes]


def defender_track(body_nodes):
    joints = _init_joints(body_nodes)
    root = joints["root"]
    root["s"] = [[1.0, 1.0, 1.0] for _ in range(FRAMES)]
    waist_y0 = body_nodes[2]["t"][1]

    for f in range(FRAMES):
        t = f / KF
        if t < T_CUT1:
            # Cut 00: Defender squared up on the stadium pitch facing L1 (-Z)
            u = smooth(span(t, 0.0, 0.70))
            root["t"][f] = [0.0, 0.0, lerp(42.0, 32.0, u)]
            root["r"][f] = author.euler([0.0, 180.0, 0.0])
            root["s"][f] = [1.0, 1.0, 1.0]
            joints["waist"]["t"][f][1] = waist_y0 - 1.8
            _apply_pose(joints, f, GOOMBA_POSE)
        elif t < T_CUT3:
            # Cuts 01..02: Quantized Goomba -> squashed -> pancake -> vanished through the floor!
            gf = gif_step(t)
            z, y, sc = goomba_gif_state(gf)
            root["t"][f] = [0.0, y, z]
            root["r"][f] = author.euler([0.0, 180.0, 0.0])
            root["s"][f] = sc
            joints["waist"]["t"][f][1] = waist_y0 - 2.0
            _apply_pose(joints, f, GOOMBA_POSE)
        else:
            # Cut 03: Still vanished beneath the retro grass!
            root["t"][f] = [0.0, -50.0, GOOMBA_Z]
            root["r"][f] = author.euler([0.0, 180.0, 0.0])
            root["s"][f] = [0.0, 0.0, 0.0]
            _apply_pose(joints, f, GOOMBA_POSE)
    return [joints[n["name"]] for n in body_nodes]


def player_nsbca(body_nodes):
    t_at = attacker_track(body_nodes)
    t_df = defender_track(body_nodes)
    merged = []
    for a, d in zip(t_at, t_df):
        rec = {"t": a["t"] + d["t"], "r": a["r"] + d["r"]}
        if "s" in a or "s" in d:
            sa = a.get("s", [[1.0, 1.0, 1.0]] * FRAMES)
            sd = d.get("s", [[1.0, 1.0, 1.0]] * FRAMES)
            rec["s"] = sa + sd
        merged.append(rec)
    return author.build_nsbca("pcm", 2 * FRAMES, merged)


# ---------------------------------------------------------------- cinematography (hybrid IE3 3D + locked 2D GIF + 3D finale!)

def camera_at(cut_nn, t):
    # Cut 00: Dynamic low IE3 3D hero stadium push-in!
    if cut_nn == "00":
        u = smooth(span(t, T_CUT0, T_CUT1))
        eye = [lerp(-28.0, -18.5, u), lerp(10.5, 13.5, u), lerp(16.0, 21.0, u)]
        look = [0.0, lerp(12.0, 14.5, u), lerp(0.0, 1.5, u)]
        return eye, look

    # Cuts 01 & 02: LOCKED FLAT SIDE-SCROLLER TELEPHOTO CAMERA (exact 4:3 framing of retro-mario.gif!)
    # Camera at -X looking toward +X so +Z runs LEFT -> RIGHT across the screen!
    if cut_nn in ("01", "02"):
        # Tiny comic bump shake ONLY on block headbutt (F006) & Goomba stomp (F016)!
        j = [0.0, 0.0, 0.0]
        gf = gif_step(t)
        if gf == 6:
            j = [0.0, 1.3, 0.0]
        elif gf == 16:
            j = [0.0, -1.5, 0.0]
        eye = [-112.0 + j[0], 30.0 + j[1], 13.0 + j[2]]
        look = [0.0, 30.0, 13.0]
        return eye, look

    # Cut 03: DRAMATIC 3D PERSPECTIVE REVEAL!
    # Camera tracks tall L1 at first, then eases off so L1 visibly slides away taking a deep theatrical bow!
    u = smooth(span(t, T_CUT3, T_END))
    lz_cam = lerp(59.0, 102.0, ease_out(span(t, T_CUT3, T_END), 1.45))
    eye = [lerp(-64.0, -56.0, u), lerp(24.0, 22.0, u), lz_cam + lerp(52.0, 48.0, u)]
    look = [lerp(-2.0, 0.0, u), lerp(21.0, 20.5, u), lz_cam - lerp(10.0, 6.0, u)]
    return eye, look


def camera_roll(cut_nn, t):
    if cut_nn == "03":
        u = smooth(span(t, T_CUT3, T_END))
        return lerp(-3.5, -1.5, u)
    return 0.0


# ---------------------------------------------------------------- 3D effect pacs

class Part:
    def __init__(self, name, texture, polygons, poly_id, frames=FRAMES, **material):
        self.name = name
        self.texture = texture
        self.polygons = polygons
        self.poly_id = poly_id
        self.material = material
        self.t = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.r = [kit.IDENTITY for _ in range(frames)]
        self.s = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.alpha = [0 for _ in range(frames)]

    def show(self, f, pos, rot=None, scale=(1.0, 1.0, 1.0), alpha=31):
        self.t[f] = list(pos)
        self.r[f] = kit.IDENTITY if rot is None else rot
        self.s[f] = [scale, scale, scale] if isinstance(scale, (int, float)) else list(scale)
        self.alpha[f] = max(0, min(31, int(round(alpha))))

    def billboard(self, f, pos, eye, scale, alpha, spin=0.0):
        self.show(f, pos, kit.billboard(pos, eye, spin=spin), scale, alpha)


def stage_diorama_effect():
    """eff10990001: Dithered cyan sky dome, 3D glossy NSMB grass platform (side + top), and 3D glossy green warp pipe!"""
    sky = Part("sky", "retro_sky", art.sky_dome_mesh(), poly_id=1, depthUpdate=True, repeat=(True, False))
    grass_side = Part("grass_side", "retro_grass", art.grass_strip_side_mesh(half_x=22.0, depth=20.0), poly_id=2, depthUpdate=True, repeat=(True, False))
    grass_top = Part("grass_top", "retro_gtop", art.grass_strip_top_mesh(half_x=22.0), poly_id=3, depthUpdate=True, repeat=(True, True))
    pipe = Part("pipe", "retro_pipe", art.warp_pipe_mesh(body_r=10.2, body_h=21.0, rim_r=11.8, rim_h=7.5), poly_id=4, depthUpdate=True)

    for f in range(FRAMES):
        t = f / KF
        if t < T_CUT1:
            continue
        sky.show(f, [0.0, 0.0, 30.0], kit.IDENTITY, 1.0, 31)
        grass_side.show(f, [0.0, 0.0, 0.0], kit.IDENTITY, 1.0, 31)
        grass_top.show(f, [0.0, 0.0, 0.0], kit.IDENTITY, 1.0, 31)
        pipe.show(f, [0.0, 0.0, PIPE_Z], kit.IDENTITY, 1.0, 31)
    return [sky, grass_side, grass_top, pipe]


def props_and_fx_effect():
    """eff10990002: 8-bit ? block, solid maroon used block, 3D extruded SMB3 mushroom, pixel stars, speed bars & flash!"""
    qblk = Part("qblk", "q_block", art.qblock_mesh(QBLOCK_SIZE), poly_id=5, depthUpdate=True)
    ublk = Part("ublk", "used_blk", art.used_block_mesh(QBLOCK_SIZE), poly_id=6, depthUpdate=True)
    shrm = Part("shrm", "retro_shrm", art.mushroom_voxel_mesh(size=12.8, depth=7.0), poly_id=7, depthUpdate=True)

    # 8-bit pixel stars (6 particles reused across block hit, Goomba stomp, power-up & finale!)
    stars = [Part(f"star{i}", "retro_star", art.sprite_card_mesh(6.8, 6.8), poly_id=10 + i, depthUpdate=False)
             for i in range(6)]
    # Blocky 8-bit speed streaks for Cut 03 3D tall-player finale
    streaks = [Part(f"spd{i}", "retro_bar", art.speed_streak_mesh(26.0, 1.6, rgb=(1.0, 0.98, 0.72) if i % 2 else (0.72, 0.96, 1.0)),
                    poly_id=18 + i, depthUpdate=False) for i in range(6)]
    # White/cyan retro transition flash card right at Cut 00 -> Cut 01 warp
    flash = Part("flash", "retro_bar", art.sprite_card_mesh(80.0, 60.0, rgb=(0.86, 0.97, 1.0)),
                 poly_id=26, depthUpdate=False)

    t_bonk = gif_time(6)
    t_stomp = gif_time(16)
    t_grow = gif_time(21)

    for f in range(FRAMES):
        t = f / KF
        cut_nn = "00" if t < T_CUT1 else ("01" if t < T_CUT2 else ("02" if t < T_CUT3 else "03"))
        eye, look = camera_at(cut_nn, t)

        # Cut 00 -> Cut 01 retro warp flash!
        if T_FLASH <= t < T_CUT1 + 0.14:
            u_fl = pulse(t, T_CUT1 - 0.02, 0.14, 0.15)
            fwd = kit.unit(sub3(look, eye))
            fpos = add3(eye, scale3(fwd, 18.0))
            flash.billboard(f, fpos, eye, 1.2, 29 * u_fl)

        if t < T_CUT1:
            continue

        gf = gif_step(t) if t < T_CUT3 else N_GIF

        # 1. `?` block (F000..F006) -> bumps up on F006 -> instantly turns into flat dark-maroon cube (F007..end)!
        if gf <= 6:
            by = QBLOCK_Y + (3.4 if gf == 6 else 0.0)
            qblk.show(f, [0.0, by, QBLOCK_Z], kit.IDENTITY, 1.0, 31)
        else:
            ublk.show(f, [0.0, QBLOCK_Y, QBLOCK_Z], kit.IDENTITY, 1.0, 31)

        # 2. 3D extruded SMB3 Super Mushroom (F007..F020)!
        if t < T_CUT3:
            vis, mz, my = mushroom_gif_state(gf)
            if vis:
                shrm.show(f, [0.0, my, mz], kit.IDENTITY, 1.0, 31)

        # 3. Crisp 8-bit pixel star bursts (block bonk, Goomba stomp, power-up growth, finale!)
        for i, st in enumerate(stars):
            ang = i * (2.0 * math.pi / len(stars)) + 0.35
            if t_bonk <= t < t_bonk + 0.36:
                u = span(t, t_bonk, t_bonk + 0.36)
                r = lerp(4.0, 16.0, ease_out(u, 2.0))
                pos = [-6.0, QBLOCK_Y - 5.0 + r * math.sin(ang), QBLOCK_Z + r * math.cos(ang)]
                st.billboard(f, pos, eye, lerp(0.9, 0.45, u), 30 * (1.0 - u), spin=u * 90.0)
            elif t_stomp <= t < t_stomp + 0.40:
                u = span(t, t_stomp, t_stomp + 0.40)
                r = lerp(3.5, 19.0, ease_out(u, 2.0))
                pos = [-6.0, 3.0 + abs(math.sin(ang)) * r * 0.75, GOOMBA_Z + math.cos(ang) * r]
                st.billboard(f, pos, eye, lerp(1.05, 0.4, u), 30 * (1.0 - u), spin=-u * 120.0)
            elif t_grow <= t < t_grow + 0.72:
                u = span(t, t_grow, t_grow + 0.72)
                r = lerp(6.0, 22.0, ease_out(u, 1.5))
                pos = [-7.0, 22.0 + math.sin(ang + u * 3.0) * 18.0, GOOMBA_Z + math.cos(ang + u * 3.0) * r]
                st.billboard(f, pos, eye, lerp(1.1, 0.55, u), 30 * (1.0 - u * u), spin=u * 150.0)
            elif t >= T_CUT3:
                u = span(t, T_CUT3, T_END)
                lz = lerp(59.0, 128.0, u)
                phase = (u * 2.2 + i * 0.31) % 1.0
                pos = [
                    math.cos(ang * 2.0) * 18.0 + 6.0,
                    12.0 + ((i * 11) % 34) + 5.0 * math.sin(u * 10.0 + i),
                    lz + lerp(24.0, -24.0, phase),
                ]
                a = 28 * math.sin(phase * math.pi)
                st.billboard(f, pos, eye, 0.85, a, spin=phase * 180.0)

        # 4. Blocky 8-bit speed streaks zooming cleanly past tall stretched L1 in Cut 03 (clear of maroon cube!)
        if t >= T_CUT3:
            u = span(t, T_CUT3, T_END)
            lz = lerp(59.0, 128.0, u)
            offsets = [(-26, 10), (20, 14), (-30, 26), (24, 34), (-22, 42), (18, 24)]
            for i, sp in enumerate(streaks):
                ox, oy = offsets[i]
                phase = (u * 2.8 + i * 0.19) % 1.0
                pz = lz + lerp(30.0, -26.0, phase)
                a = 22 * math.sin(phase * math.pi)
                sp.show(f, [ox, oy, pz], kit.IDENTITY, [1.0, 1.0, 1.15], a)

    return [qblk, ublk, shrm] + stars + streaks + [flash]


def effect_files(code, parts):
    from effects import nsbma
    from nitro import effectmodel

    name = f"eff{code:08d}"
    tex_builders = {
        "retro_sky": art.sky_texture,
        "retro_grass": art.grass_texture,
        "retro_gtop": art.grass_top_texture,
        "retro_pipe": art.pipe_texture,
        "q_block": art.qblock_texture,
        "used_blk": art.used_block_texture,
        "retro_shrm": art.mushroom_texture,
        "retro_star": art.pixel_fx_texture,
        "retro_bar": art.pixel_flash_texture,
    }
    textures = [tex_builders[n]() for n in sorted({p.texture for p in parts})]
    model = effectmodel.build(
        name,
        [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
          "alpha": 31 if p.material.get("depthUpdate") else 28, **p.material} for p in parts],
        textures,
    )
    joints = [{"t": [[0.0, 0.0, 0.0]] * FRAMES, "r": [kit.IDENTITY] * FRAMES}]
    joints += [{"t": p.t, "r": p.r, "s": p.s} for p in parts]
    motion = author.build_nsbca("eff", FRAMES, joints)

    def const(value):
        return {"info": 0x2000 | FRAMES, "const": value}

    materials = [{
        "name": p.name,
        "diffuse": const(0x7FFF),
        "ambient": const(0x7FFF),
        "specular": const(0),
        "emission": const(0),
        "alpha": {"info": FRAMES, "data": list(p.alpha)},
    } for p in parts]
    fades = nsbma.encode({
        "format": "nsbma",
        "version": 1,
        "anims": [{"name": name, "frames": FRAMES, "flag": 1, "materials": materials}],
    })
    return model, motion, fades


EFFECTS = (1, 2)


def clips(suffix, camera=False):
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)
    ranges, at = [], 0
    for nn, start, end in CUTS:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, SPEED)


def player_clips():
    ranges = [(f"{nn}_at_s0", start, end) for nn, start, end in CUTS]
    ranges += [(f"{nn}_df_s0", start + FRAMES, end + FRAMES) for nn, start, end in CUTS]
    return kit.clip_table(ranges, SPEED)


def camera_motion(rig_nodes):
    shots = []
    for nn, start, end in CUTS:
        cut = [(*camera_at(nn, f / KF), math.radians(camera_roll(nn, f / KF))) for f in range(start, end)]
        (eye, target, roll), (eye0, target0, _) = cut[-1], cut[-2] if len(cut) > 1 else cut[-1]
        cut.append((add3(eye, sub3(eye, eye0)), add3(target, sub3(target, target0)), roll))
        shots.extend(cut)
    frames = len(shots)
    joints = []
    for node in rig_nodes:
        if node["name"] == "eye":
            t = [eye for eye, _, _ in shots]
        elif node["name"] == "lookat":
            t = [target for _, target, _ in shots]
        elif node["name"] == "roll":
            t = [[math.sin(a), math.cos(a), 0.0] for _, _, a in shots]
        else:
            t = [node["t"]] * frames
        # Force identity rotation on all rig joints so cmr10010000's tilted bind pose never skews the horizon!
        joints.append({"t": t, "r": [kit.IDENTITY] * frames})
    return author.build_nsbca("cmr", frames, joints)


def build_effect_pacs():
    builders = {
        1: stage_diorama_effect,
        2: props_and_fx_effect,
    }
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, builder in builders.items():
        code = ACT * 100 + n
        model, motion, fades = effect_files(code, builder())
        eff_dir = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        kit.write_pac(eff_dir, [
            ("00.efct", efct),
            ("01.nsbmd", model),
            ("02.ctb", clips("ef")),
            ("03.nsbca", motion),
            ("04.nsbma", fades),
            ("05.bin", b""),
        ])
        entries.append({"code": code, "file": eff_dir.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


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

    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t, spin, squash = ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin, "s": squash})
        else:
            ball_joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    kit.write_pac(bal_dir, [
        ("00.bin", b""),
        ("01.ctb", clips("bl")),
        ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
        ("03.bin", b""),
        ("04.bin", b""),
        ("05.bin", b""),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        kit.write_pac(pcm_dir, [
            ("00.bin", b""),
            ("01.ctb", player_clips()),
            ("02.nsbca", player_nsbca(nodes)),
            ("03.bin", b""),
            ("04.bin", b""),
            ("05.bin", b""),
        ])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- authentic Super Mario Bros. 1 NES audio cues

CHIPTUNE_CUES = art.load_smb1_sfx()
SOUND_INDEX = {c[0]: i + 1 for i, c in enumerate(CHIPTUNE_CUES)}

CUES = [
    ("00", T_FLASH - 0.04,       "retro_warp"),
    ("01", gif_time(1),          "retro_jump"),
    ("01", gif_time(5.4),        "retro_bonk"),
    ("01", gif_time(7.0),        "retro_sprout"),
    ("02", gif_time(15.8),       "retro_stomp"),
    ("02", gif_time(21.0),       "retro_powerup"),
    ("03", T_CUT3 + 0.30,        "retro_fanfare"),
]


def sound_cues(cut):
    nn, start, _ = CUTS[cut]
    lines = []
    for cut_nn, seconds, sound in CUES:
        if cut_nn != nn:
            continue
        tick = max(0, round((seconds * KF - start) / SPEED))
        lines.append(f"        at_frame {tick} {{\n            play_se 2, {SOUND_INDEX[sound]} &\n        }}\n")
    return "".join(lines)


# ---------------------------------------------------------------- dribble act script

def act_script():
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
    set &L3, sub(op_4005("{last}_cm"), 10)
    fade_in 1 &"""]

    for i, (nn, _, _) in enumerate(CUTS):
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
        ]
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        body.append(f'            op_3048 "{nn}_cm" &')
        if nn == "00":
            body += [
                "            op_3071 0.0, 0.0, 0.0, 0.0 &",
                "            op_3083 L1, 0, 1 &",
                "            op_3083 L2, 0, 1 &",
                "            op_3081 0, 1 &",
            ]
        elif nn == "01":
            # Hide stadium pitch & ground shadows as we snap into the 3D "So Retro" side-scroller diorama!
            body += [
                "            op_3071 0.0, 2000.0, 0.0, 0.0 &",
                "            op_3083 L1, 0, 0 &",
                "            op_3083 L2, 0, 0 &",
                "            op_3081 0, 0 &",
            ]
        extra = ""
        if i == 0:
            extra = "        at_frame 6 {\n            move_sprite 0, 128, 162, 16\n        }\n"
        elif nn == "01":
            # Slide the name banner cleanly off-screen & drain TP the EXACT moment L1 jumps!
            tick_jump = max(0, round((gif_time(1) * KF - CUTS[i][1]) / SPEED))
            extra = (
                "        at_frame 0 {\n"
                "            move_sprite 0, -120, 162, 12\n"
                "        }\n"
                f"        at_frame {tick_jump} {{\n"
                "            op_3077 1 &\n"
                "        }\n"
            )
        elif i == len(CUTS) - 1:
            extra = (
                "        at_frame 4 {\n"
                "            set_sprite_pos 0, 360, 162\n"
                "            move_sprite 0, 128, 162, 14\n"
                "        }\n"
                "        at_frame L3 {\n"
                "            fade_out 1\n"
                "        }\n"
            )
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extra + sound_cues(i) + "    }")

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


# ---------------------------------------------------------------- name banner & list plate (めっちゃレトロ)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("め", 137, (55, 80),  (31, 40)),  # かごめかごめ
    ("っ", 164, (31, 49),  (19, 26)),  # ねっけつパンチ
    ("ち", 405, (2, 22),   (18, 26)),  # banner: ちゃぶだいがえし / plate: つちだるま (205)
    ("ゃ", 405, (22, 37),  (68, 75)),  # banner: ちゃぶだいがえし / plate: かえんほうしゃ (406)
    ("レ", 131, (85, 103), (45, 54)),  # ホーントレイン
    ("ト", 131, (67, 84),  (37, 45)),  # ホーントレイン
    ("ロ", 127, (71, 91),  (37, 46)),  # サイクロン
]
PLATE_SRCS = [137, 164, 205, 406, 131, 131, 127]
BANNER_GAPS = [2, 2, 1, 4, 3, 3]
PLATE_GAPS = [1, 1, 1, 2, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{psrc:08d}.png", kit.PLATE_INK, *cols)
                    for (_, _, _, cols), psrc in zip(LETTERS, PLATE_SRCS)]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c137.png", banner_glyphs, BANNER_GAPS, cell=160)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c137.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000129.png", plate_glyphs, PLATE_GAPS)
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


# ---------------------------------------------------------------- hissatsu logic table & default learner

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[325]  # オーロラドリブル (1-player dribble template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 5,       # hissatsu dribble
        "element": 4,        # Earth (山)
        "tpCost": 30,
        "power": 50,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 0,
        "growthType": 101,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    return game.save(doc)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build the animation files")
    parser.add_argument("--player", default=str(DEFAULT_PLAYER), help="player unitNo or name to teach めっちゃレトロ to")
    args = parser.parse_args()

    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return

    art.install_chiptune_bank(DATA / "sound", SOUND_BANK, CHIPTUNE_CUES)
    save_scripts()
    build_name_images()
    written = add_hissatsu()
    print(f"wrote {NAME} (slot {SLOT}, act {ACT}, Earth TP 30 Pow 50): {', '.join(written)}")
    if args.player:
        res = teach.teach_move(args.player, SLOT, level=1)
        print(f"taught {res['cmd_name']} ({res['cmd_id']}) to {res['nickname']} ({res['unitNo']}) slot {res['slot']}")


if __name__ == "__main__":
    main()
