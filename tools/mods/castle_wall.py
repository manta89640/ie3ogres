#!/usr/bin/env python3
"""Mod recipe for キャッスルウォール (Castle Wall):
Earth (山) TP 30 Power 33 solo Block + Shoot Block (no body-size restriction, 改 growth).

Choreography:
  Normal Block (act 109840):
    00    Opponent dribbles boldly downfield (multiple authentic IE3 stride/dribble cycles).
    01    Camera zooms across to the user standing perpendicular to the opponent's path,
          turning their head sideways to lock eyes on the opponent.
    02    User executes an exaggerated weighty stomp (like ザ・ギャリソン) and snaps arms
          horizontally across their chest.
    03    A straight earth trench tears open from the user's boot across the lane; fractured
          turf slabs crack & tumble apart as a cool-grey English brick castle wall heaves up
          out of the split earth right beside the grounded user.
    04    Opponent slams into the wall's shockwave, flies backward, crashes onto the turf,
          and loses the ball while the crenellated castle wall looms behind them.

  Shoot Block (act 109849):
    00_1  Incoming shot streaks downfield with wind-slipstream ribbons.
    01_1  Camera zooms to the perpendicular user glancing over at the incoming shot.
    02    Shared stomp & crossed-arms snap.
    03    Shared split-earth trench & rising grey-brick English castle wall.
    04_1  Incoming shot rockets into the center of the castle wall, squashes and spins
          furiously against the stone with concentric grind swirls, shockwave rings,
          stone chips, and sparks (like ザ・ギャリソン) through fade-out.

Usage: .venv/bin/python tools/mods/castle_wall.py [--dry-run] [--player UNIT_OR_NAME]; then `make mod`.
"""

import argparse
import math

import castle_wall_art as art
import hissatsu_kit as kit
import teach_move as teach
import wall_sfx
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    apply3,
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
    sub3,
    transpose,
)

from actscript.store import Store  # noqa: E402
from effects import nsbma  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import api, author, effectmodel  # noqa: E402

SLOT = 482
ACT = 109840
BLOCK_ACT = ACT + 9
NAME = "キャッスルウォール"
DESCRIPTION = "[山/やま]\u3000ＴＰ３０\u3000[１人/ひとり]\u3000ＳＢ\nディフェンス[技/わざ]"
DEFAULT_PLAYER = 3   # 壁山 塀吾郎 (Kabeyama — keeps slot 0 ザ・ウォール & slot 3 ザ・ギャリソン)
DEFAULT_SLOT = 2
SOUND_BANK = "3D_9840"

KF = 30
SPEED = 0.5
EFCT_HEADER = b"EFCT_20070702" + b"\x00" * 19


def k(seconds):
    return round(seconds * KF)


# ---------------------------------------------------------------- Master Timeline (seconds, exact KF multiples)

# Normal Block (4 cuts: 00 -> 01 -> 02 -> 03; Cut 03 unites wall rise + user turn + opponent knockback & fall in ONE shot!)
T_CUT1 = 27 / KF        # 0.90s: End of opponent dribble cycles; begin zoom to perpendicular user
T_CUT2 = 52 / KF        # 1.73s: End of perpendicular glance (<1.80s DRIB_LEN -> zero mid-stride freeze!)
T_STOMP_PEAK = 61 / KF  # 2.03s: High knee-lift & anticipation coil apex
T_STOMP_HIT = 65 / KF   # 2.17s: Explosive downward boot slam!
T_CUT3 = 77 / KF        # 2.57s: Begin unified continuous hero shot: trench -> wall rise -> knockback -> fall!
T_TRENCH_START = 78 / KF  # 2.60s: Straight fissure tears open from user's boot across lane
T_WALL_RISE = 81 / KF   # 2.70s: Grey-brick castle wall begins heaving out of split earth
T_OPP_KNOCK = 90 / KF   # 3.00s: Wall bursts up in opponent's face -> shockwave blasts opponent backward!
T_WALL_PEAK = 100 / KF  # 3.33s: Wall hits slight overshoot peak
T_WALL_SETTLE = 105 / KF  # 3.50s: Wall settles solid onto foundation
T_OPP_LAND = 110 / KF   # 3.67s: Opponent crashes flat onto pitch turf with dust burst & thud
T_BLOCK_END = 136 / KF  # 4.53s: Crisp vanilla-paced monumental hero hold & fade-out

# Shoot Block unique cuts: 00_1 (incoming shot), 01_1 (zoom to user), 03_1 (clean wall rise), 04_1 (ball slams & spins!)
T_SB0_DUR = 24 / KF     # 0.80s: 00_1 incoming shot duration
T_SB1_DUR = 24 / KF     # 0.80s: 01_1 zoom to perpendicular user duration
T_SB3_DUR = 32 / KF     # 1.07s: 03_1 clean wall rise + two-step turn duration
T_SB4_HIT = 12 / KF     # 0.40s: 04_1 local time: ball slams squarely into center of wall
T_SB4_PULL = 26 / KF    # 0.87s: 04_1 local time: camera pulls to heroic wide-front spin hold
T_SB4_END = 52 / KF     # 1.73s: 04_1 local end (total SB ~ 5.23s!)

# Normal cuts sit at [0 .. BLOCK_FRAMES - 1] with strictly disjoint end frames (zero 1-frame cut-boundary bleed!)
NORMAL_CUTS = [
    ("00", 0, k(T_CUT1) - 1),
    ("01", k(T_CUT1), k(T_CUT2) - 1),
    ("02", k(T_CUT2), k(T_CUT3) - 1),
    ("03", k(T_CUT3), k(T_BLOCK_END)),
]
BLOCK_FRAMES = NORMAL_CUTS[-1][2] + 1

# Shoot Block unique cuts appended right after BLOCK_FRAMES (even-aligned for step=2 VFX)
SB0_START = BLOCK_FRAMES + (BLOCK_FRAMES % 2)
SB0_END = SB0_START + k(T_SB0_DUR)
SB1_START = SB0_END + 1 + ((SB0_END + 1) % 2)
SB1_END = SB1_START + k(T_SB1_DUR)
SB3_START = SB1_END + 1 + ((SB1_END + 1) % 2)
SB3_END = SB3_START + k(T_SB3_DUR)
SB4_START = SB3_END + 1 + ((SB3_END + 1) % 2)
SB4_END = SB4_START + k(T_SB4_END)

SB_UNIQUE_CUTS = [
    ("00_1", SB0_START, SB0_END),
    ("01_1", SB1_START, SB1_END),
    ("03_1", SB3_START, SB3_END),
    ("04_1", SB4_START, SB4_END),
]
ALL_CUTS = NORMAL_CUTS + SB_UNIQUE_CUTS
TOTAL_FRAMES = ALL_CUTS[-1][2] + 1

# World anchors (zero-teleport spatial layout!)
USER_X = 57.0                # Extra step away from the wall's right pier (x=+42.8) for clean breathing room!
USER_Z = art.WALL_Z_CENTER   # -4.0 (centered cleanly beside the wall's right end)
USER_YAW = -90.0             # Starts facing -X (perpendicular); pivots smoothly to 0 deg (+Z) as wall rises!
BALL_RADIUS = 2.0
SHOT_HIT_Y = 26.5            # Squarely in the clean central grey-brick masonry between the flanking pilasters!
WALL_OVERSHOOT = 1.8


def frame_region(f):
    """Classify unified frame f -> (region_tag, local_sec_or_normal_t)."""
    if f < BLOCK_FRAMES:
        return "normal", f / KF
    if SB0_START <= f <= SB0_END:
        return "sb0", (f - SB0_START) / KF
    if SB1_START <= f <= SB1_END:
        return "sb1", (f - SB1_START) / KF
    if SB3_START <= f <= SB3_END:
        return "sb3", (f - SB3_START) / KF
    if SB4_START <= f <= SB4_END:
        return "sb4", (f - SB4_START) / KF
    return "pad", 0.0


# ---------------------------------------------------------------- Wall Height & Tremor

def wall_y_at_normal_t(t):
    """Vertical offset of the grey-brick castle wall (0 = fully risen, -58 = underground)."""
    if t < T_WALL_RISE:
        return -58.0
    if t <= T_WALL_PEAK:
        u = ease_out(span(t, T_WALL_RISE, T_WALL_PEAK), 1.85)
        return lerp(-58.0, WALL_OVERSHOOT, u)
    if t <= T_WALL_SETTLE:
        return WALL_OVERSHOOT * (1.0 - smooth(span(t, T_WALL_PEAK, T_WALL_SETTLE)))
    return 0.0


def wall_transform(f):
    """Return (pos, visible) of the castle wall at unified frame f."""
    reg, lt = frame_region(f)
    if reg in ("normal", "sb3"):
        t = lt if reg == "normal" else (T_CUT3 + lt)
        if t < T_WALL_RISE - 0.01:
            return [0.0, -62.0, 0.0], False
        y = wall_y_at_normal_t(t)
        vib = 0.0
        if T_WALL_RISE <= t <= T_WALL_SETTLE + 0.14:
            vib = 0.85 * (1.0 - smooth(span(t, T_WALL_PEAK, T_WALL_SETTLE + 0.14)))
        elif reg == "normal" and T_OPP_KNOCK <= t <= T_OPP_KNOCK + 0.28:
            vib = 0.45 * (1.0 - span(t, T_OPP_KNOCK, T_OPP_KNOCK + 0.28))
        jx = vib * math.sin(f * 15.1)
        jz = vib * 0.55 * math.cos(f * 12.3)
        return [jx, y, jz], True
    if reg == "sb4":
        if lt >= T_SB4_HIT:
            imp = 1.0 + 1.45 * math.exp(-(lt - T_SB4_HIT) * 5.2)
            jx = 0.36 * imp * math.sin(f * 19.7)
            jy = 0.20 * imp * math.cos(f * 16.3)
            jz = -0.52 * math.exp(-(lt - T_SB4_HIT) * 6.0) + 0.22 * math.sin(f * 23.1)
            return [jx, jy, jz], True
        return [0.0, 0.0, 0.0], True
    return [0.0, -62.0, 0.0], False


def shot_contact(f):
    (x, y, z), _ = wall_transform(f)
    return [x, y + SHOT_HIT_Y, z + art.WALL_Z_FRONT]


# ---------------------------------------------------------------- Level-5 Authentic Motion Sampler (pcm102580 + pcm102680)

_PCM_CACHE = {}
_BAL_CACHE = {}

# Vanilla 102580 (スニーキングレイド) 00_at_s0 (f=181..208) + bal10258000 00_bl (f=1..28):
# 28 continuous vanilla frames (1.80s at 15fps) of authentic multi-cycle Level-5 soccer dribbling!
DRIB_ACT = 102580
DRIB_PCM_F0 = 181.0
DRIB_BAL_F0 = 1.0
DRIB_LEN = 27.0       # 181..208 (and ball 1..28)
DRIB_FPS = 15.0       # 1:1 authentic vanilla playback rate (speed=0.25 * 60fps = 15fps)
DRIB_OFF_X = -7.7
DRIB_OFF_Z = -102.0   # Cut 00: z 248 -> 144, Cut 01: 144 -> 62

# Cut 03 continuous approach into the rising wall: pcm102580 f=200.4..207.0 (0.44s = T_CUT3..T_OPP_KNOCK)
# Shifted so at f=207.0 (t=T_OPP_KNOCK), opponent arrives at EXACT z = 25.0 right in front of the rising wall!
CUT3_DRIB_F0 = 200.4
CUT3_DRIB_F_KNOCK = CUT3_DRIB_F0 + (T_OPP_KNOCK - T_CUT3) * DRIB_FPS  # = 207.0


def _cut3_drib_z_off():
    wt = _sample_channel(_load_pcm(DRIB_ACT, 0)["joints"][2].get("t"), CUT3_DRIB_F_KNOCK, [0.0, 12.5, 0.0], is_rot=False)
    return 25.0 - wt[2]


def _load_pcm(act_code, body_type):
    key = (act_code, body_type)
    if key not in _PCM_CACHE:
        _PCM_CACHE[key] = api.motion_json(f"model/char/pcm/pcm{act_code}{body_type:02d}.pac/02.nsbca")["anims"][0]
    return _PCM_CACHE[key]


def _load_bal(act_code):
    if act_code not in _BAL_CACHE:
        _BAL_CACHE[act_code] = api.motion_json(f"model/pac/bal_pac/bal{act_code}00.pac/02.nsbca")["anims"][0]
    return _BAL_CACHE[act_code]


def _drib_opp_z(t):
    """Exact world Z of the vanilla pcm102580 opponent at time t (0..T_CUT2)."""
    vf = min(DRIB_PCM_F0 + DRIB_LEN, DRIB_PCM_F0 + t * DRIB_FPS)
    wt = _sample_channel(_load_pcm(DRIB_ACT, 0)["joints"][2].get("t"), vf, [0.0, 12.5, 0.0], is_rot=False)
    return wt[2] + DRIB_OFF_Z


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


# ---------------------------------------------------------------- Camera Choreography

def _apply_dual(eye, look, f, beat_f, eye_amp, look_amp, decay=2.8, length=10):
    ed, ld = kit.shake_dual(f, beat_f, eye_amp, look_amp, decay=decay, length=length)
    return add3(eye, ed), add3(look, ld)


def camera_at(f):
    reg, lt = frame_region(f)

    if reg == "normal":
        t = lt
        if t < T_CUT1:
            # Cut 00: Low dynamic tracking angle ahead of opponent dribbling downfield (100% vanilla pcm102580 cycles!)
            u = span(t, 0.0, T_CUT1)
            opp_z = _drib_opp_z(t)
            eye = [lerp(18.0, 26.0, u), lerp(11.5, 13.5, u), opp_z - 36.0]
            look = [0.0, 11.8, opp_z + 1.0]
            return eye, look

        if t < T_CUT2:
            # Cut 01: Wide establish of lane + user on right, whip-zooming smoothly onto perpendicular user glancing over!
            u = ease_out(span(t, T_CUT1, T_CUT2), 2.15)
            eye = lerp3([12.0, 16.5, 76.0], [USER_X - 19.0, 18.0, USER_Z + 23.0], u)
            look = lerp3([14.0, 13.5, 24.0], [USER_X - 1.5, 17.8, USER_Z + 0.5], u)
            return eye, look

        if t < T_CUT3:
            # Cut 02: Dramatic low front-right hero cut (>=65 deg jump from Cut 01!) framing user's weighty stomp!
            u = smooth(span(t, T_CUT2, T_CUT3))
            eye = lerp3([USER_X - 38.0, 7.5, USER_Z - 14.0], [USER_X - 44.0, 11.5, USER_Z - 20.0], u)
            look = lerp3([USER_X - 2.0, 9.6, USER_Z], [USER_X - 3.0, 11.2, USER_Z], u)
            eye, look = _apply_dual(eye, look, f, k(T_STOMP_HIT), 4.6, 2.8, decay=3.2, length=11)
            return eye, look

        # Cut 03 (UNIFIED ZERO-TELEPORT HERO SHOT!):
        u_sweep = smooth(span(t, T_CUT3, T_OPP_LAND + 0.20))
        u_rise = smooth(span(t, T_WALL_RISE, T_WALL_SETTLE + 0.10))
        u_drift = span(t, T_OPP_LAND + 0.20, T_BLOCK_END)
        eye = [
            lerp(36.0, -8.0, u_sweep) + 14.0 * u_drift,
            lerp(13.5, 22.0, u_rise) + 4.5 * u_drift,
            lerp(116.0, 152.0, u_sweep) + 12.0 * u_drift,
        ]
        look = [
            lerp(18.0, 10.0, u_sweep) - 2.0 * u_drift,
            lerp(10.5, 21.0, u_rise) + 1.5 * u_drift,
            lerp(24.0, 12.0, u_sweep),
        ]
        if T_TRENCH_START <= t <= T_WALL_PEAK + 0.12:
            amp = 2.4 * (1.0 - 0.35 * span(t, T_WALL_RISE, T_WALL_PEAK))
            eye = add3(eye, [amp * math.sin(f * 7.3), amp * 0.85 * math.cos(f * 5.7), 0.0])
            look = add3(look, [amp * 0.55 * math.cos(f * 6.9), amp * 0.55 * math.sin(f * 8.3), 0.0])
        eye, look = _apply_dual(eye, look, f, k(T_OPP_KNOCK), 4.8, 3.2, decay=3.5, length=12)
        eye, look = _apply_dual(eye, look, f, k(T_WALL_PEAK), 3.4, 2.2, decay=3.0, length=9)
        eye, look = _apply_dual(eye, look, f, k(T_OPP_LAND), 2.8, 1.8, decay=2.5, length=8)
        return eye, look

    if reg == "sb3":
        # Cut 03_1 (Shoot Block): Clean wide hero front-3/4 framing trench tear + wall rise + user two-step turn!
        t = T_CUT3 + lt
        u_pan = smooth(span(t, T_CUT3, T_CUT3 + T_SB3_DUR))
        u_rise = smooth(span(t, T_WALL_RISE, T_WALL_SETTLE))
        eye = [
            lerp(48.0, 18.0, u_pan),
            lerp(13.0, 22.0, u_rise),
            lerp(94.0, 146.0, u_rise),
        ]
        look = [
            lerp(26.0, 10.0, u_pan),
            lerp(8.0, 24.5, u_rise),
            art.WALL_Z_FRONT,
        ]
        if T_TRENCH_START <= t <= T_WALL_PEAK + 0.14:
            amp = 2.4 * (1.0 - 0.35 * span(t, T_WALL_RISE, T_WALL_PEAK))
            eye = add3(eye, [amp * math.sin(f * 7.3), amp * 0.85 * math.cos(f * 5.7), 0.0])
            look = add3(look, [amp * 0.55 * math.cos(f * 6.9), amp * 0.55 * math.sin(f * 8.3), 0.0])
        eye, look = _apply_dual(eye, look, f, SB3_START + k(T_WALL_PEAK - T_CUT3), 3.8, 2.4, decay=3.2, length=11)
        return eye, look

    if reg == "sb0":
        u = span(lt, 0.0, T_SB0_DUR)
        bz = lerp(240.0, 125.0, u)
        eye = [lerp(-22.0, -30.0, u), lerp(20.0, 24.0, u), bz - 42.0]
        look = [0.0, 26.0, bz + 8.0]
        return eye, look

    if reg == "sb1":
        u = ease_out(span(lt, 0.0, T_SB1_DUR), 2.1)
        eye = lerp3([20.0, 22.0, 72.0], [USER_X - 18.0, 18.2, USER_Z + 22.0], u)
        look = lerp3([12.0, 20.0, 32.0], [USER_X - 1.5, 18.0, USER_Z + 0.5], u)
        return eye, look

    if reg == "sb4":
        if lt < T_SB4_HIT:
            u = ease_in(span(lt, 0.0, T_SB4_HIT), 1.35)
            eye = lerp3([-18.0, 32.0, 232.0], [-10.0, 26.5, 136.0], u)
            look = lerp3([4.0, 27.0, 150.0], [10.0, SHOT_HIT_Y, art.WALL_Z_FRONT], u)
        elif lt < T_SB4_PULL:
            u = ease_out(span(lt, T_SB4_HIT, T_SB4_PULL), 2.0)
            eye = lerp3([-10.0, 26.5, 136.0], [2.0, 28.0, 148.0], u)
            look = lerp3([10.0, SHOT_HIT_Y, art.WALL_Z_FRONT], [12.5, 25.0, art.WALL_Z_FRONT], u)
            eye, look = _apply_dual(eye, look, f, SB4_START + k(T_SB4_HIT), 5.4, 3.4, decay=4.0, length=14)
        else:
            u = smooth(span(lt, T_SB4_PULL, T_SB4_END))
            eye = lerp3([2.0, 28.0, 148.0], [13.0, 30.0, 162.0], u)
            look = lerp3([12.5, 25.0, art.WALL_Z_FRONT], [13.5, 24.5, art.WALL_Z_FRONT], u)
            rumble = 0.85
            eye = add3(eye, [rumble * math.sin(f * 7.3), rumble * 0.7 * math.cos(f * 5.7), 0.0])
            look = add3(look, [rumble * 0.5 * math.cos(f * 6.9), rumble * 0.5 * math.sin(f * 8.3), 0.0])
        return eye, look

    return [0.0, 20.0, 120.0], [0.0, 20.0, 0.0]


def roll_degrees(f):
    reg, lt = frame_region(f)
    if reg == "normal":
        if lt < T_CUT1:
            return lerp(-7.0, -2.5, span(lt, 0.0, T_CUT1))
        if lt < T_CUT2:
            return lerp(-4.0, 8.5, smooth(span(lt, T_CUT1, T_CUT2)))
        if lt < T_CUT3:
            if lt < T_STOMP_HIT:
                return lerp(-9.5, -14.5, ease_in(span(lt, T_CUT2, T_STOMP_HIT), 1.8))
            return lerp(16.0, 5.5, ease_out(span(lt, T_STOMP_HIT, T_CUT3), 2.0))
        return lerp(-11.5, -4.5, smooth(span(lt, T_CUT3, T_BLOCK_END))) + 24.0 * pulse(lt, T_OPP_KNOCK, 0.12, 0.42)
    if reg == "sb0":
        return -9.5
    if reg == "sb1":
        return lerp(-4.0, 8.5, smooth(span(lt, 0.0, T_SB1_DUR)))
    if reg == "sb3":
        return lerp(-12.0, 6.5, smooth(span(lt, 0.0, T_SB3_DUR)))
    if reg == "sb4":
        return lerp(-8.0, 5.0, smooth(span(lt, 0.0, T_SB4_END))) + 14.0 * pulse(lt, T_SB4_HIT, 0.08, 0.40)
    return 0.0


# ---------------------------------------------------------------- Ball Trajectory

def ball_track():
    drib_bal = _load_bal(DRIB_ACT)["joints"][1]
    c3_z_off = _cut3_drib_z_off()
    # Exact ball position at moment of knockback (T_OPP_KNOCK) so loose bounce begins with ZERO jump!
    bf_knock = DRIB_BAL_F0 + (CUT3_DRIB_F_KNOCK - DRIB_PCM_F0)
    bp_k = _sample_channel(drib_bal.get("t"), bf_knock, [0.0, BALL_RADIUS, 0.0], is_rot=False)
    knock_bx = bp_k[0] + DRIB_OFF_X
    knock_bz = bp_k[2] + c3_z_off

    pos, rot, scl = [], [], []
    spin_x = spin_z = 0.0
    for f in range(TOTAL_FRAMES):
        reg, lt = frame_region(f)
        if reg == "normal":
            t = lt
            if t < T_CUT2:
                # Cuts 00 & 01: 100% verbatim vanilla bal10258000 (00_bl f=1..28), frame-locked to pcm102580!
                bf = min(DRIB_BAL_F0 + DRIB_LEN, DRIB_BAL_F0 + t * DRIB_FPS)
                bp = _sample_channel(drib_bal.get("t"), bf, [0.0, BALL_RADIUS, 0.0], is_rot=False)
                br = _sample_channel(drib_bal.get("r"), bf, IDENTITY, is_rot=True)
                pos.append([bp[0] + DRIB_OFF_X, bp[1], bp[2] + DRIB_OFF_Z])
                rot.append(br)
                scl.append([1.0, 1.0, 1.0])
            elif t < T_CUT3:
                # Cut 02: Ball hidden safely off-camera while stomp plays
                pos.append([0.0, -150.0, 0.0])
                rot.append(IDENTITY)
                scl.append([1.0, 1.0, 1.0])
            elif t < T_OPP_KNOCK:
                # Cut 03 opening: Opponent dribbles visibly into rising wall with verbatim vanilla ball!
                bf = DRIB_BAL_F0 + (CUT3_DRIB_F0 - DRIB_PCM_F0) + (t - T_CUT3) * DRIB_FPS
                bp = _sample_channel(drib_bal.get("t"), bf, [0.0, BALL_RADIUS, 0.0], is_rot=False)
                br = _sample_channel(drib_bal.get("r"), bf, IDENTITY, is_rot=True)
                pos.append([bp[0] + DRIB_OFF_X, bp[1], bp[2] + c3_z_off])
                rot.append(br)
                scl.append(kit.ball_impact_scale(t, T_OPP_KNOCK, squash=1.60, stretch=1.42, hold=0.14, launch_dur=0.22, axis="z"))
            else:
                # Cut 03 knockback: Ball squashes on wall crash, pops continuously off boot, bounces & rolls loose!
                u = span(t, T_OPP_KNOCK, T_BLOCK_END)
                bx = lerp(knock_bx, -22.0, ease_out(u, 1.65))
                bz = lerp(knock_bz, 66.0, ease_out(u, 1.75))
                if u < 0.38:
                    by = BALL_RADIUS + 12.0 * math.sin((u / 0.38) * math.pi)
                elif u < 0.66:
                    by = BALL_RADIUS + 4.8 * math.sin(((u - 0.38) / 0.28) * math.pi)
                elif u < 0.88:
                    by = BALL_RADIUS + 1.8 * math.sin(((u - 0.66) / 0.22) * math.pi)
                else:
                    by = BALL_RADIUS
                pos.append([bx, by, bz])
                spin_x += 460.0 * (1.0 - 0.65 * u) / KF
                spin_z -= 280.0 * (1.0 - 0.65 * u) / KF
                rot.append(author.euler([spin_x % 360.0, 0.0, spin_z % 360.0]))
                scl.append(kit.ball_impact_scale(t, T_OPP_KNOCK, squash=1.60, stretch=1.42, hold=0.14, launch_dur=0.22, axis="z"))
        elif reg == "sb0":
            # Cut 00_1: Incoming shot streaks hard along -Z with elongated velocity stretch!
            u = span(lt, 0.0, T_SB0_DUR)
            bz = lerp(240.0, 125.0, u)
            by = 26.0 + 1.5 * math.sin(u * math.pi) - BALL_RADIUS
            pos.append([0.0, by, bz])
            spin_x -= 1750.0 / KF
            spin_z += 950.0 / KF
            rot.append(author.euler([spin_x % 360.0, 0.0, spin_z % 360.0]))
            scl.append([0.92, 0.92, 1.36])
        elif reg == "sb1":
            pos.append([0.0, -150.0, 0.0])
            rot.append(IDENTITY)
            scl.append([1.0, 1.0, 1.0])
        elif reg == "sb4":
            # Cut 04_1: Shot rockets into wall center, then squashes & spins DEAD-CENTER inside the circular spin swirl!
            # (ball00000001.nsbmd sphere center sits +BALL_RADIUS above waist origin, so subtract BALL_RADIUS!)
            if lt < T_SB4_HIT:
                u = ease_in(span(lt, 0.0, T_SB4_HIT), 1.4)
                bz = lerp(198.0, art.WALL_Z_FRONT + BALL_RADIUS, u)
                by = lerp(24.0, SHOT_HIT_Y, u) + 3.0 * math.sin(u * math.pi) - BALL_RADIUS
                pos.append([0.0, by, bz])
                spin_x -= 1750.0 / KF
                spin_z += 960.0 / KF
                rot.append(author.euler([spin_x % 360.0, 0.0, spin_z % 360.0]))
                scl.append([0.92, 0.92, 1.38])
            else:
                dt = lt - T_SB4_HIT
                spin_x -= 2150.0 / KF
                spin_z += 1500.0 / KF
                rotation = author.euler([spin_x % 360.0, 0.0, spin_z % 360.0])
                squash = 0.22 + 0.05 * math.sin(dt * 44.0)
                scale = [1.0 + squash * 0.75, 1.0 + squash * 0.75, 1.0 - squash]
                depth = BALL_RADIUS * math.hypot(*(s * z for s, z in zip(scale, rotation[2::3])))
                pos.append(add3(shot_contact(f), [0.0, -BALL_RADIUS, depth]))
                rot.append(rotation)
                scl.append(scale)
        else:
            pos.append([0.0, -150.0, 0.0])
            rot.append(IDENTITY)
            scl.append([1.0, 1.0, 1.0])
    return pos, rot, scl


# ---------------------------------------------------------------- Player Animations (all 3 body types M/L/S!)

def arm(side, down, forward, elbow=20, roll=0):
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


def _interp_pose(p0, p1, u):
    keys = set(p0.keys()) | set(p1.keys())
    return {nm: lerp3(p0.get(nm, [0.0, 0.0, 0.0]), p1.get(nm, [0.0, 0.0, 0.0]), u) for nm in keys}


def add_wind_hair(joints, body_nodes, frames, intensity_fn):
    for jname, base_x, amp in (("hailL", -10, 14), ("hairR", -10, 14), ("hair_buck", -14, 18), ("mant1", -12, 18), ("mant2", -10, 16)):
        if jname not in joints:
            continue
        node_r = next(n["r"] for n in body_nodes if n["name"] == jname)
        for f in range(frames):
            w = intensity_fn(f)
            if w <= 0.01:
                continue
            ang = base_x * w + amp * w * math.sin(f * 0.58 + (1.2 if "R" in jname else 0.0))
            joints[jname]["r"][f] = author.mul3(author.euler([ang, 0.0, 0.0]), node_r)


def defender_track(body_nodes, body_type=0):
    """Main User (grounded right beside the +X end of the wall, facing -X perpendicular to opponent!):
      - Cut 01 / 01_1: Stoic perpendicular stance, turns head sharply left (+Z) to look over at opponent/shot.
      - Cut 02: Turns head back toward wall line (-X), shifts weight onto right leg, lifts left knee high
                with exaggerated coil, stomps down hard (like ザ・ギャリソン), snaps into crossed arms!
      - Cut 03 / 04 / 04_1: Stands grounded right beside the grey-brick castle wall with arms horizontally
                crossed cleanly in front of chest (body-type-tuned clearance for M/L/S!), glancing at opponent/ball!
    """
    frames = TOTAL_FRAMES
    rig = body_rig(body_nodes)
    joints = make_empty_joints(body_nodes, frames)

    # Body-type-tuned horizontal crossed arms: extra forward reach for Body L (chunky torso) so forearms never clip jersey!
    if body_type == 1:
        cross_arms = {
            "arm1L": [58.0, -58.0, -68.0], "arm2L": [0.0, -86.0, 0.0],
            "arm1R": [58.0,  54.0,  72.0], "arm2R": [0.0,  82.0, 0.0],
        }
    else:
        cross_arms = {
            "arm1L": [68.0, -50.0, -72.0], "arm2L": [0.0, -90.0, 0.0],
            "arm1R": [68.0,  45.0,  76.0], "arm2R": [0.0,  86.0, 0.0],
        }

    # Perpendicular stance, glancing sharply LEFT (+Y -> world +Z) at the approaching opponent/shot!
    GLANCE_START = {
        "waist": [4.0, 6.0, 0.0],
        "chest": [4.0, 14.0, 0.0],
        "head":  [-4.0, 52.0, 0.0],
        **arms((66, 12, 26), (66, 10, 24)),
    }
    GLANCE_LOCK = {
        "waist": [5.0, 8.0, 0.0],
        "chest": [3.0, 18.0, 0.0],
        "head":  [-6.0, 62.0, 0.0],
        **arms((64, 16, 34), (64, 12, 28)),
    }
    # Exaggerated high martial knee-lift coil (near/left leg lifts high toward the trench line!)
    STOMP_UP = {
        "waist": [-4.0, -18.0, -10.0],
        "chest": [-4.0, 14.0, -5.0],
        "head":  [4.0, 16.0, 0.0],
        **arms((42, 34, 62), (46, 28, 54)),
    }
    # Explosive downward stomp impact (deep torso slam, arms thrust back/out for heavy momentum!)
    STOMP_SLAM = {
        "waist": [26.0, -10.0, 6.0],
        "chest": [16.0, 10.0, 4.0],
        "head":  [-8.0, 6.0, 0.0],
        **arms((38, -28, 28), (40, -24, 28)),
    }
    # Horizontal crossed arms across chest with zero torso clipping
    ARMS_CROSSED = {
        "waist": [-4.0, -4.0, 0.0],
        "chest": [-6.0, 4.0, 0.0],
        "head":  [-4.0, 10.0, 0.0],
        **cross_arms,
    }
    # Grounded beside the risen castle wall, now turned forward (+Z) facing incoming opponent/shot with arms crossed!
    ARMS_CROSSED_WATCH = {
        "waist": [-4.0, -4.0, 0.0],
        "chest": [-7.0,  4.0, 0.0],
        "head":  [-3.0,  0.0, 0.0],
        **cross_arms,
    }
    # Shoot Block impact brace (facing straight +Z toward incoming shot, subtle proud chin-up + recoil!)
    ARMS_CROSSED_BRACE = {
        "waist": [-7.0, -4.0, -2.0],
        "chest": [-10.0, 4.0, -2.0],
        "head":  [-8.0,  0.0,  0.0],
        **cross_arms,
    }

    hip_x = rig["hip"] + 1.35 * rig["scale"]
    sc = rig["scale"]
    base_wy = next(n["t"][1] for n in body_nodes if n["name"] == "waist")
    node_rs = {n["name"]: n["r"] for n in body_nodes}

    # Exact world foot anchors for biomechanical two-step 90-deg turn (-90 deg/-X -> 0 deg/+Z):
    # Before turn (yaw=-90): L is at (USER_X - 0.6s, 1.45, USER_Z + hip_x), R is at (USER_X + 0.6s, 1.45, USER_Z - hip_x)
    # After turn  (yaw=  0): L is at (USER_X + hip_x, 1.45, USER_Z + 0.6s), R is at (USER_X - hip_x, 1.45, USER_Z - 0.6s)
    W_L_PERP = [USER_X - 0.6 * sc, 1.45, USER_Z + hip_x]
    W_R_PERP = [USER_X + 0.6 * sc, 1.45, USER_Z - hip_x]
    W_L_FWD = [USER_X + hip_x, 1.45, USER_Z + 0.6 * sc]
    W_R_FWD = [USER_X - hip_x, 1.45, USER_Z - 0.6 * sc]
    T_TURN_S = T_WALL_RISE + 0.14
    T_TURN_E = T_WALL_SETTLE + 0.12

    for f in range(frames):
        reg, lt = frame_region(f)
        root_pos = [USER_X, 0.0, USER_Z]
        yaw_deg = USER_YAW
        use_world_feet = False
        w_l = list(W_L_PERP)
        w_r = list(W_R_PERP)
        foot_yaw_l = USER_YAW
        foot_yaw_r = USER_YAW
        turn_dip = 0.0
        turn_sway_x = 0.0

        if reg in ("normal", "sb3"):
            t_eff = lt if reg == "normal" else (T_CUT3 + lt)
            if t_eff >= T_TURN_S:
                use_world_feet = True
                u = clamp01(span(t_eff, T_TURN_S, T_TURN_E))
                if u < 0.48:
                    # Step 1: Left foot stays 100% LOCKED as standing anchor; Right foot LIFTS & swings around 90 deg!
                    u1 = smooth(u / 0.48)
                    yaw_deg = lerp(-90.0, -28.0, u1)
                    w_l = list(W_L_PERP)
                    foot_yaw_l = -90.0  # glued flat on turf — zero twisting in place!
                    w_r = lerp3(W_R_PERP, W_R_FWD, u1)
                    # Arc outward slightly so swinging right leg clears planted left leg cleanly
                    w_r[0] -= 2.2 * sc * math.sin(u1 * math.pi)
                    w_r[1] = 1.45 + 4.4 * sc * math.sin(u1 * math.pi)
                    foot_yaw_r = lerp(-90.0, 0.0, u1)
                    turn_dip = -0.75 * math.sin(u1 * math.pi)
                    turn_sway_x = 1.1 * sc * math.sin(u1 * math.pi)  # natural weight shift over planted left leg
                elif u < 0.54:
                    # Brief crisp double-support weight transfer onto newly planted right foot!
                    yaw_deg = -28.0
                    w_l = list(W_L_PERP)
                    w_r = list(W_R_FWD)
                    foot_yaw_l = -90.0
                    foot_yaw_r = 0.0
                    turn_dip = -0.95
                else:
                    # Step 2: Right foot stays 100% LOCKED on turf; Left foot LIFTS & steps into final +Z stance!
                    u2 = smooth((u - 0.54) / 0.46)
                    yaw_deg = lerp(-28.0, 0.0, u2)
                    w_r = list(W_R_FWD)
                    foot_yaw_r = 0.0  # glued flat on turf — zero sliding or twisting!
                    w_l = lerp3(W_L_PERP, W_L_FWD, u2)
                    w_l[2] += 1.6 * sc * math.sin(u2 * math.pi)
                    w_l[1] = 1.45 + 3.8 * sc * math.sin(u2 * math.pi)
                    foot_yaw_l = lerp(-90.0, 0.0, u2)
                    turn_dip = -0.65 * math.sin(u2 * math.pi) - 0.70 * pulse(u2, 0.95, 0.12, 0.12)
                    turn_sway_x = -0.9 * sc * math.sin(u2 * math.pi)  # natural weight shift over planted right leg
        elif reg == "sb4":
            use_world_feet = True
            yaw_deg = 0.0
            w_l = list(W_L_FWD)
            w_r = list(W_R_FWD)
            foot_yaw_l = 0.0
            foot_yaw_r = 0.0

        root_rot = kit.yaw(yaw_deg)
        joints["root"]["t"][f] = root_pos
        joints["root"]["r"][f] = root_rot

        dip = -0.55 + turn_dip
        stomp_pos = [hip_x, 1.45, 0.6 * sc]
        plant_pos = [-hip_x, 1.45, -0.6 * sc]

        if reg == "normal":
            t = lt
            if t < T_CUT1:
                u = smooth(span(t, 0.0, T_CUT1))
                pose = _interp_pose(GLANCE_START, GLANCE_LOCK, 0.35 * u)
                pose["chest"] = add3(pose["chest"], [-2.2 * math.sin(t * 4.5), 4.0 * u, 0.0])
                pose["head"] = add3(pose["head"], [0.0, 6.0 * u, 0.0])
            elif t < T_CUT2:
                u = ease_out(span(t, T_CUT1, T_CUT2), 1.45)
                pose = _interp_pose(GLANCE_START, GLANCE_LOCK, 0.25 + 0.75 * u)
                pose["waist"] = add3(pose["waist"], [8.0 * u, 10.0 * u, -3.0 * u])
                pose["chest"] = add3(pose["chest"], [-3.5 * math.sin(t * 6.0), 12.0 * u, 2.0 * u])
                pose["head"] = add3(pose["head"], [-4.0 * u, 10.0 * u, 0.0])
                pose["arm1L"] = add3(pose["arm1L"], [-18.0 * u, 14.0 * u, 6.0 * u])
                pose["arm1R"] = add3(pose["arm1R"], [-18.0 * u, -14.0 * u, -6.0 * u])
                pose["arm2L"] = add3(pose["arm2L"], [0.0, -16.0 * u, 0.0])
                pose["arm2R"] = add3(pose["arm2R"], [0.0, 16.0 * u, 0.0])
                dip -= 0.9 * u
            elif t < T_CUT3:
                # Cut 02: Lift left foot high -> explosive downward stomp -> snap into horizontal crossed arms!
                if t < T_STOMP_PEAK:
                    u = smooth(span(t, T_CUT2, T_STOMP_PEAK))
                    pose = _interp_pose(GLANCE_LOCK, STOMP_UP, u)
                elif t < T_STOMP_HIT:
                    u = ease_in(span(t, T_STOMP_PEAK + 0.03, T_STOMP_HIT), 2.3)
                    pose = _interp_pose(STOMP_UP, STOMP_SLAM, u)
                elif t < T_STOMP_HIT + 0.14:
                    pose = dict(STOMP_SLAM)
                else:
                    u = ease_out(span(t, T_STOMP_HIT + 0.14, T_CUT3 - 0.02), 1.7)
                    pose = _interp_pose(STOMP_SLAM, ARMS_CROSSED, u)

                dip += 1.1 * pulse(t, T_STOMP_PEAK, 0.22, 0.14)
                dip -= 3.6 * pulse(t, T_STOMP_HIT + 0.03, 0.05, 0.24)
                if t < T_STOMP_HIT:
                    lift = ease_out(span(t, T_CUT2 + 0.04, T_STOMP_PEAK), 1.7) * (
                        1.0 - ease_in(span(t, T_STOMP_PEAK + 0.03, T_STOMP_HIT), 2.5)
                    )
                    step_fwd = span(t, T_CUT2 + 0.06, T_STOMP_HIT)
                    stomp_pos = [
                        hip_x + 2.0 * rig["scale"] * step_fwd,
                        1.45 + 10.2 * rig["scale"] * lift,
                        (0.6 + 3.0 * step_fwd) * rig["scale"],
                    ]
                else:
                    settle = smooth(span(t, T_STOMP_HIT + 0.14, T_CUT3))
                    stomp_pos = [
                        lerp(hip_x + 1.8 * rig["scale"], hip_x, settle),
                        1.45,
                        lerp(3.2, 0.6, settle) * rig["scale"],
                    ]
            else:
                # Cut 03: Active commanding posture beside rising wall — flares brace on eruption, locks arms crossed,
                # turns torso dynamically into the shockwave and holds athletic chest-swell through fade-out!
                u = smooth(span(t, T_TURN_S, T_TURN_E))
                pose = _interp_pose(ARMS_CROSSED, ARMS_CROSSED_WATCH, u)
                flare = pulse(t, T_OPP_KNOCK, 0.18, 0.34)
                settle_p = ease_out(span(t, T_WALL_PEAK, T_BLOCK_END), 1.4)
                br = math.sin((t - T_CUT3) * 8.0)
                pose["waist"] = add3(pose["waist"], [-12.0 * flare + 9.0 * settle_p + 2.5 * br, 16.0 * flare - 12.0 * settle_p, -6.0 * flare])
                pose["chest"] = add3(pose["chest"], [-14.0 * flare - 11.0 * settle_p - 4.5 * br, -14.0 * flare + 10.0 * settle_p, 4.0 * flare])
                pose["head"] = add3(pose["head"], [6.0 * flare - 6.0 * settle_p, -10.0 * flare + 8.0 * settle_p, 0.0])
                pose["arm1L"] = add3(pose["arm1L"], [-24.0 * flare - 8.0 * settle_p + 4.5 * br, -18.0 * flare - 12.0 * settle_p, 18.0 * flare + 5.0 * settle_p])
                pose["arm1R"] = add3(pose["arm1R"], [-24.0 * flare - 8.0 * settle_p + 4.5 * br,  18.0 * flare + 12.0 * settle_p, -18.0 * flare - 5.0 * settle_p])
                pose["arm2L"] = add3(pose["arm2L"], [0.0, 26.0 * flare - 10.0 * settle_p, 0.0])
                pose["arm2R"] = add3(pose["arm2R"], [0.0, -26.0 * flare + 10.0 * settle_p, 0.0])
                dip -= 1.2 * pulse(t, T_WALL_RISE + 0.08, 0.08, 0.22)
                dip -= 1.1 * pulse(t, T_WALL_PEAK + 0.04, 0.06, 0.20)
                dip += 0.85 * br * settle_p
        elif reg == "sb3":
            t = T_CUT3 + lt
            u = smooth(span(t, T_TURN_S, T_TURN_E))
            pose = _interp_pose(ARMS_CROSSED, ARMS_CROSSED_WATCH, u)
            flare = pulse(t, T_WALL_PEAK, 0.22, 0.30)
            pose["waist"] = add3(pose["waist"], [-10.0 * flare, 12.0 * flare, -4.0 * flare])
            pose["chest"] = add3(pose["chest"], [-12.0 * flare - 2.4 * math.sin(t * 5.2), -10.0 * flare, 0.0])
            pose["arm1L"] = add3(pose["arm1L"], [-20.0 * flare, -14.0 * flare, 14.0 * flare])
            pose["arm1R"] = add3(pose["arm1R"], [-20.0 * flare,  14.0 * flare, -14.0 * flare])
            dip -= 1.0 * pulse(t, T_WALL_RISE + 0.08, 0.08, 0.22)
            dip -= 0.9 * pulse(t, T_WALL_PEAK + 0.04, 0.06, 0.18)
        elif reg == "sb0":
            pose = dict(GLANCE_START)
        elif reg == "sb1":
            u = ease_out(span(lt, 0.0, 0.55), 1.8)
            pose = _interp_pose(GLANCE_START, GLANCE_LOCK, u)
            pose["chest"] = add3(pose["chest"], [-1.2 * math.sin(lt * 3.2), 0.0, 0.0])
        elif reg == "sb4":
            u = ease_out(span(lt, T_SB4_HIT - 0.02, T_SB4_HIT + 0.16), 2.2)
            pose = _interp_pose(ARMS_CROSSED_WATCH, ARMS_CROSSED_BRACE, u)
            dip -= 1.0 * pulse(lt, T_SB4_HIT + 0.04, 0.05, 0.24)
            pose["chest"] = add3(pose["chest"], [-1.4 * math.sin(lt * 3.4), 0.0, 0.0])
        else:
            pose = dict(ARMS_CROSSED)

        for nm, ang in pose.items():
            if nm in joints:
                joints[nm]["r"][f] = author.mul3(author.euler(ang), node_rs[nm])

        joints["waist"]["t"][f] = [turn_sway_x, base_wy + dip * rig["scale"], 0.0]
        if use_world_feet:
            inv_root = transpose(root_rot)
            loc_l = apply3(sub3(w_l, root_pos), inv_root)
            loc_r = apply3(sub3(w_r, root_pos), inv_root)
            kit.place_foot(joints, "L", f, loc_l, 1.0, kit.yaw(foot_yaw_l - yaw_deg))
            kit.place_foot(joints, "R", f, loc_r, 1.0, kit.yaw(foot_yaw_r - yaw_deg))
        else:
            kit.place_foot(joints, "L", f, stomp_pos)
            kit.place_foot(joints, "R", f, plant_pos)

    def wind(f):
        reg, lt = frame_region(f)
        if reg in ("normal", "sb3"):
            t = lt if reg == "normal" else (T_CUT3 + lt)
            return (
                0.15
                + 0.70 * pulse(t, T_STOMP_HIT + 0.06, 0.06, 0.30)
                + 0.95 * pulse(t, T_WALL_RISE + 0.30, 0.25, 0.75)
                + (0.30 * pulse(t, T_OPP_KNOCK + 0.10, 0.10, 0.55) if reg == "normal" else 0.0)
            )
        if reg == "sb4":
            return 0.45 + 0.65 * ease_out(span(lt, T_SB4_HIT, T_SB4_HIT + 0.14), 1.8)
        return 0.15

    add_wind_hair(joints, body_nodes, frames, wind)
    return joints


def opponent_track(body_nodes, body_type=0):
    """Opponent Attacker (Normal Block only, all 3 body types M/L/S — ZERO TELEPORTS!):
      - Cuts 00 & 01: Verbatim Level-5 multi-cycle dribbling from pcm102580 (181..208).
      - Cut 02: Off-camera while user stomps.
      - Cut 03 (unified shot!): Opponent VISIBLY dribbles straight into the tearing trench / rising castle wall
                (pcm102580 200.4..207.0), then smoothly crossfades at T_OPP_KNOCK=3.44s into verbatim Level-5
                pcm102680 (118..140) shockwave knockback, airborne flip, turf crash, bounce, and flat sprawl!
    """
    drib = _load_pcm(DRIB_ACT, body_type)["joints"]
    mtn = _load_pcm(102680, body_type)["joints"]
    frames = BLOCK_FRAMES
    joints = make_empty_joints(body_nodes, frames)

    # Knockback + turf-crash in pcm102680: frames 118.0 .. 140.0
    w118 = mtn[2]["t"][118]
    Z_SHIFT_FALL = 25.0 - w118[2]
    X_SHIFT_FALL = -w118[0]
    c3_z_off = _cut3_drib_z_off()
    # Crossfade window around T_OPP_KNOCK (0.10s = 3 keyframes) so dribble -> knockback has zero snap!
    T_XF0 = T_OPP_KNOCK - 0.05
    T_XF1 = T_OPP_KNOCK + 0.05

    for f in range(frames):
        t = f / KF
        joints["root"]["t"][f] = [0.0, 0.0, 0.0]
        joints["root"]["r"][f] = IDENTITY

        if t < T_CUT2:
            # Cuts 00 & 01: Verbatim vanilla Level-5 dribbling from pcm102580 (f=181..208)
            vf = min(DRIB_PCM_F0 + DRIB_LEN, DRIB_PCM_F0 + t * DRIB_FPS)
            for j_idx, node in enumerate(body_nodes):
                nm = node["name"]
                if nm == "root":
                    continue
                joints[nm]["r"][f] = _sample_channel(drib[j_idx].get("r"), vf, node["r"], is_rot=True)
                if j_idx == 2:
                    wt = _sample_channel(drib[2].get("t"), vf, node["t"], is_rot=False)
                    joints["waist"]["t"][f] = [wt[0] + DRIB_OFF_X, wt[1], wt[2] + DRIB_OFF_Z]
        elif t < T_CUT3:
            # Cut 02: Off-camera while user stomps
            joints["root"]["t"][f] = [0.0, -150.0, 120.0]
        elif t <= T_XF0:
            # Cut 03 opening (3.00..3.39s): Opponent visibly dribbles straight up to the rising wall!
            vf = min(DRIB_PCM_F0 + DRIB_LEN, CUT3_DRIB_F0 + (t - T_CUT3) * DRIB_FPS)
            for j_idx, node in enumerate(body_nodes):
                nm = node["name"]
                if nm == "root":
                    continue
                joints[nm]["r"][f] = _sample_channel(drib[j_idx].get("r"), vf, node["r"], is_rot=True)
                if j_idx == 2:
                    wt = _sample_channel(drib[2].get("t"), vf, node["t"], is_rot=False)
                    joints["waist"]["t"][f] = [wt[0] + DRIB_OFF_X, wt[1], wt[2] + c3_z_off]
        elif t < T_XF1:
            # Smooth 0.10s crossfade from vanilla dribble -> vanilla wall-shockwave knockback!
            w = smooth(span(t, T_XF0, T_XF1))
            vf_d = min(DRIB_PCM_F0 + DRIB_LEN, CUT3_DRIB_F0 + (t - T_CUT3) * DRIB_FPS)
            u_f = clamp01(span(t, T_XF0, T_OPP_LAND + 0.36))
            vf_f = lerp(118.0, 140.0, u_f)
            for j_idx, node in enumerate(body_nodes):
                nm = node["name"]
                if nm == "root":
                    continue
                rd = _sample_channel(drib[j_idx].get("r"), vf_d, node["r"], is_rot=True)
                rf = _sample_channel(mtn[j_idx].get("r"), vf_f, node["r"], is_rot=True)
                joints[nm]["r"][f] = blend_rotation(rd, rf, w)
                if j_idx == 2:
                    td = _sample_channel(drib[2].get("t"), vf_d, node["t"], is_rot=False)
                    tf = _sample_channel(mtn[2].get("t"), vf_f, node["t"], is_rot=False)
                    pd = [td[0] + DRIB_OFF_X, td[1], td[2] + c3_z_off]
                    pf = [tf[0] + X_SHIFT_FALL, max(2.0, tf[1]), tf[2] + Z_SHIFT_FALL]
                    joints["waist"]["t"][f] = lerp3(pd, pf, w)
        else:
            # Cut 03 knockback & fall: Authentic Level-5 knockback, flip, turf crash, bounce & lively turf recoil!
            u = clamp01(span(t, T_XF0, T_OPP_LAND + 0.56))
            vf = lerp(118.0, 140.0, u)
            for j_idx, node in enumerate(body_nodes):
                nm = node["name"]
                if nm == "root":
                    continue
                vr = _sample_channel(mtn[j_idx].get("r"), vf, node["r"], is_rot=True)
                if t > T_OPP_LAND + 0.26 and nm in ("chest", "head", "arm1L", "arm1R", "leg2R"):
                    age = t - (T_OPP_LAND + 0.26)
                    wob = math.sin(age * 9.0) * 14.0 * math.exp(-age * 0.75)
                    vr = author.mul3(author.euler([wob, wob * 0.45, 0.0]), vr)
                joints[nm]["r"][f] = vr
                if j_idx == 2:
                    wt = _sample_channel(mtn[2].get("t"), vf, node["t"], is_rot=False)
                    joints["waist"]["t"][f] = [wt[0] + X_SHIFT_FALL, max(2.0, wt[1]), wt[2] + Z_SHIFT_FALL]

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

    # 1. Camera pac (cmr10984000.pac)
    cmr_nodes = kit.node_list("model/pac/cmr/cmr10200000.pac/00.nsbmd")
    cmr_mesh = (DATA / "model" / "pac" / "cmr" / "cmr10200000.pac" / "00.nsbmd").read_bytes()
    cmr_clips, cursor = [], 0
    for nn, start, end in ALL_CUTS:
        length = end - start + 1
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

    # 2. Ball pac (bal10984000.pac — block moves use load_ball 0, 0 -> code = ACT * 100!)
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
        t_df = defender_track(body_nodes, body_type)
        t_at = opponent_track(body_nodes, body_type)

        def to_list(jdict):
            return [jdict[nm] for nm in names]

        combined = concat_tracks([to_list(t_df), to_list(t_at)])
        total_p = len(combined[0]["t"])

        clips = []
        for nn, s, e in ALL_CUTS:
            clips.append((f"{nn[:2]}_df_s0{nn[2:]}", s, e))
        for nn, s, e in NORMAL_CUTS:
            # Cut 02 hides L1 via op_3083 0; use a 1-frame offstage clip (matching vanilla & genjuu_storm)
            if nn == "02":
                clips.append((f"{nn[:2]}_at_s0{nn[2:]}", TOTAL_FRAMES + s, TOTAL_FRAMES + s))
            else:
                clips.append((f"{nn[:2]}_at_s0{nn[2:]}", TOTAL_FRAMES + s, TOTAL_FRAMES + e))

        pcm_nsbca = author.build_nsbca("pcm", total_p, combined)
        fname = f"pcm{ACT}{body_type:02d}.pac"
        kit.write_pac(
            DATA / "model" / "char" / "pcm" / fname,
            [("00.bin", b""), ("01.ctb", kit.clip_table(clips, SPEED)), ("02.nsbca", pcm_nsbca),
             ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
        )
        pcm_entries.append({"code": ACT * 100 + body_type, "file": fname})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", pcm_entries)
    return bpos


# ---------------------------------------------------------------- 3D Effect Pacs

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


def build_effect_pacs(bal_pos):
    eyes = [camera_at(f)[0] for f in range(TOTAL_FRAMES)]
    entries = []

    # ---- Effect 1: Full-3D Opaque Cool-Grey English Brick Castle Wall ----
    brick_mat = {"cull": "front", "repeat": (True, True)}
    flat_mat = {"cull": "front", "repeat": (False, False)}
    wall_parts = [
        Part("wall_body", "grey_brick", art.build_wall_body(), 16, max_alpha=31, **brick_mat),
        Part("wall_crown", "grey_trim", art.build_wall_battlements(), 17, max_alpha=31, **brick_mat),
        Part("wall_slits", "arrow_slit", art.build_arrow_slits(), 18, max_alpha=31, **flat_mat),
    ]
    for f in range(TOTAL_FRAMES):
        pos, vis = wall_transform(f)
        if vis:
            for p in wall_parts:
                p.show(f, pos, IDENTITY, 1.0, 31)
    entries.append(write_effect_pac(
        1, "cwall_mesh", wall_parts,
        ["grey_brick", "grey_trim", "arrow_slit"],
    ))

    # ---- Effect 2: Split-Earth Trench Fissure, Tumbling 3D Turf Slabs & Flying Stone Debris ----
    gquad = art.build_ground_quad(1.0)
    slab_mesh = art.build_turf_slab_mesh()
    chunk_mesh = art.build_boulder_mesh()

    stomp_crack = Part("stomp_crack", "stomp_crack", gquad, 24, max_alpha=28, cull="none")
    trench_crack = Part("trench_crack", "trench_crack", gquad, 25, max_alpha=29, cull="none")

    # 8 chunky 3D turf/soil slabs lining BOTH front (+Z) and back (-Z) lips of the tearing trench!
    # Wave delay starts near the user's boot (x=+36 -> -36) so the ground visibly tears outward across the lane!
    # (x0, z_start, z_dir, yaw_deg, scx, scy, scz, delay_s, flip_vel)
    slab_specs = [
        (34.0,   4.5,  1.0,  -8.0, 1.15, 1.05, 1.05, 0.00, 1.0),
        (14.0,   5.2,  1.0,   6.0, 1.25, 1.12, 1.10, 0.05, 1.0),
        (-10.0,  5.0,  1.0,  -5.0, 1.25, 1.12, 1.08, 0.10, 1.0),
        (-34.0,  4.6,  1.0,  10.0, 1.15, 1.05, 1.05, 0.15, 1.0),
        (30.0, -12.5, -1.0,  12.0, 1.12, 1.02, 1.02, 0.02, -1.0),
        (8.0,  -13.0, -1.0,  -7.0, 1.22, 1.08, 1.05, 0.07, -1.0),
        (-14.0,-12.8, -1.0,   9.0, 1.22, 1.08, 1.05, 0.12, -1.0),
        (-35.0,-12.4, -1.0, -11.0, 1.12, 1.02, 1.02, 0.16, -1.0),
    ]
    slabs = [Part(f"slab_{i}", "turf_slab", slab_mesh, 19 + (i % 4), max_alpha=31, cull="front")
             for i in range(len(slab_specs))]

    # 6 angular grey rock/brick debris chunks erupting out of the trench and bouncing to rest on the grass!
    chunk_specs = [
        (32.0,  6.0,  10.0, 56.0, 22.0, 0.92, 0.04, 280.0),
        (16.0,  7.0,   5.0, 68.0, 32.0, 0.85, 0.09, -310.0),
        (-4.0,  7.0,  -6.0, 72.0, 36.0, 0.88, 0.13, 290.0),
        (-24.0, 6.5, -12.0, 64.0, 28.0, 0.86, 0.17, -270.0),
        (-38.0, 6.0, -16.0, 54.0, 20.0, 0.90, 0.21, 250.0),
        (22.0,  8.0,   8.0, 60.0, 40.0, 0.78, 0.11, -330.0),
    ]
    chunks = [Part(f"chunk_{i}", "brick_chunk", chunk_mesh, 20 + (i % 3), max_alpha=31, cull="front")
              for i in range(len(chunk_specs))]

    def slab_motion(age, sx0, sz0, z_dir, yaw_d, scx, scy, scz, flip_s):
        """Canon IE3 jagged broken-earth mound heaves smoothly straight out of the split trench and wedges firmly along the plinth!"""
        t_heave = 0.38
        if age < t_heave:
            u = ease_out(age / t_heave, 2.2)
            px = sx0
            py = lerp(-12.5, -0.4, u)
            pz = sz0 + z_dir * lerp(0.0, 4.2, u)
            pitch = flip_s * lerp(4.0, 32.0, u)
            roll = (1 if sx0 >= 0 else -1) * 8.0 * u
        else:
            px = sx0
            py = -0.4
            pz = sz0 + z_dir * 4.2
            pitch = flip_s * 32.0
            roll = (1 if sx0 >= 0 else -1) * 8.0
        return [px, py, pz], author.euler([pitch, yaw_d, roll])

    def chunk_state(age, bx0, bz0, vx, vy, vz, bsc, wsp):
        g = 145.0
        y0 = -2.5
        y_rest = 1.6 * bsc
        disc = max(0.0, vy * vy - 2.0 * g * (y_rest - y0))
        t_land = (vy + math.sqrt(disc)) / g
        t_bounce = 0.24
        if age < t_land:
            px = bx0 + vx * age
            py = y0 + vy * age - 0.5 * g * age * age
            pz = bz0 + vz * age
            ang = age
        elif age < t_land + t_bounce:
            u = (age - t_land) / t_bounce
            slide = ease_out(u, 1.8) * 0.14
            px = bx0 + vx * (t_land + slide)
            py = y_rest + 2.8 * bsc * math.sin(u * math.pi)
            pz = bz0 + vz * (t_land + slide)
            ang = t_land + slide * 0.65
        else:
            px = bx0 + vx * (t_land + 0.14)
            py = y_rest
            pz = bz0 + vz * (t_land + 0.14)
            ang = t_land + 0.14 * 0.65
        return [px, py, pz], author.euler([(wsp * ang) % 360.0, (wsp * 0.7 * ang) % 360.0, 0.0])

    for f in range(TOTAL_FRAMES):
        reg, lt = frame_region(f)
        if reg in ("normal", "sb3"):
            t = lt if reg == "normal" else (T_CUT3 + lt)
            if t >= T_STOMP_HIT:
                u = ease_out(span(t, T_STOMP_HIT, T_STOMP_HIT + 0.28), 2.4)
                sz = lerp(5.0, 17.0, u)
                stomp_crack.show(f, [USER_X - 2.0, 0.32, USER_Z + 2.2], author.euler([0, 22, 0]), [sz, 1.0, sz], 28)
            if t >= T_TRENCH_START:
                # Trench rips straight across the lane from near user's boot (x=+53) to left end (x=-48)!
                u = ease_out(span(t, T_TRENCH_START, T_TRENCH_START + 0.28), 1.8)
                right_x = 53.0
                left_x = lerp(47.0, -48.5, u)
                cx = 0.5 * (left_x + right_x)
                half_len = 0.5 * (right_x - left_x)
                half_w = lerp(6.0, 20.5, ease_out(span(t, T_TRENCH_START, T_WALL_RISE + 0.25), 1.9))
                trench_crack.show(f, [cx, 0.40, art.WALL_Z_CENTER], IDENTITY, [half_len, 1.0, half_w], 29)
            for slab, (sx0, sz0, z_dir, yaw_d, scx, scy, scz, dly, flip_s) in zip(slabs, slab_specs):
                age = t - (T_TRENCH_START + dly)
                if age >= 0.0:
                    sp, sr = slab_motion(age, sx0, sz0, z_dir, yaw_d, scx, scy, scz, flip_s)
                    emerge = ease_out(span(age, 0.0, 0.14), 2.0)
                    slab.show(f, sp, sr, [scx, scy * (0.45 + 0.55 * emerge), scz], 31)
            for rock, (bx0, bz0, vx, vy, vz, bsc, dly, wsp) in zip(chunks, chunk_specs):
                age = t - (T_WALL_RISE + dly)
                if age >= 0.0:
                    rp, rr = chunk_state(age, bx0, bz0, vx, vy, vz, bsc, wsp)
                    rock.show(f, rp, rr, bsc, 31)
        elif reg == "sb4":
            # Shoot Block: stomp crack, straight trench, settled broken-earth ridges & 2 base chunks stay permanently!
            stomp_crack.show(f, [USER_X - 2.0, 0.32, USER_Z + 2.2], author.euler([0, 22, 0]), [17.0, 1.0, 17.0], 28)
            trench_crack.show(f, [2.2, 0.40, art.WALL_Z_CENTER], IDENTITY, [50.8, 1.0, 20.5], 29)
            for slab, (sx0, sz0, z_dir, yaw_d, scx, scy, scz, _, flip_s) in zip(slabs, slab_specs):
                sp, sr = slab_motion(5.0, sx0, sz0, z_dir, yaw_d, scx, scy, scz, flip_s)
                slab.show(f, sp, sr, [scx, scy, scz], 31)
            for idx in (0, 4):
                bx0, bz0, vx, vy, vz, bsc, _, wsp = chunk_specs[idx]
                rp, rr = chunk_state(9.0, bx0, bz0, vx, vy, vz, bsc, wsp)
                chunks[idx].show(f, rp, rr, bsc, 31)
            # 4 high-speed grey stone chips blasting off the ball spin contact cleanly off-screen!
            if lt >= T_SB4_HIT:
                hit_x, hit_y, hit_z = shot_contact(f)
                chip_dirs = [(-155.0, 56.0), (155.0, 52.0), (-138.0, 86.0), (142.0, 82.0)]
                for ci, idx in enumerate((1, 2, 3, 5)):
                    rock = chunks[idx]
                    cycle = 1.04 + 0.08 * (ci % 2)
                    phase = ((lt - T_SB4_HIT) + ci * 0.26) % cycle
                    cvx, cvy = chip_dirs[ci]
                    px = hit_x + cvx * phase
                    py = hit_y + cvy * phase - 40.0 * phase * phase
                    pz = hit_z + 18.0 * phase
                    emerge = smooth(span(phase, 0.0, 0.07))
                    sc = 0.34 * emerge
                    rot = author.euler([(phase * 520.0 + ci * 70) % 360.0, (phase * 340.0) % 360.0, 0.0])
                    if sc > 0.02:
                        rock.show(f, [px, py, pz], rot, sc, 31)

    entries.append(write_effect_pac(
        2, "cwall_earth", [stomp_crack, trench_crack] + slabs + chunks,
        ["stomp_crack", "trench_crack", "turf_slab", "brick_chunk"], step=2,
    ))

    # ---- Effect 3: Dust Puffs Along Wall Base, Seismic Rings, Incoming Shot Streaks & SB Grind VFX ----
    bquad = art.build_billboard_quad(1.0)
    squad = art.build_spark_quad()

    ring_stomp = Part("stomp_ring", "quake_ring", gquad, 27, max_alpha=28, cull="none")
    ring_erupt0 = Part("erupt_ring_0", "quake_ring", gquad, 28, max_alpha=28, cull="none")
    ring_erupt1 = Part("erupt_ring_1", "quake_ring", gquad, 29, max_alpha=28, cull="none")
    # 7 billowing dust clouds rolling all along the wall's base (like the puffs drawn in the sketch!)
    dusts = [Part(f"dust_{i}", "dust_puff", bquad, 24 + (i % 4), max_alpha=26, cull="none") for i in range(7)]
    swirl_0 = Part("sb_swirl_0", "grind_swirl", bquad, 29, max_alpha=28, cull="none")
    swirl_1 = Part("sb_swirl_1", "grind_swirl", bquad, 30, max_alpha=28, cull="none")
    sb_ring_0 = Part("sb_ring_0", "quake_ring", bquad, 27, max_alpha=28, cull="none")
    sb_ring_1 = Part("sb_ring_1", "quake_ring", bquad, 28, max_alpha=28, cull="none")
    sparks = [Part(f"spark_{i}", "stone_spark", squad, 31, max_alpha=29, cull="none") for i in range(4)]
    air_cone_o = Part("air_cone_o", "air_cone", art.build_air_cone_mesh(48.0, 1.6, 5.8, 0.8), 26, max_alpha=26, cull="none", repeat=(True, False))
    air_cone_i = Part("air_cone_i", "air_cone", art.build_air_cone_mesh(34.0, 1.2, 3.6, 0.5), 27, max_alpha=28, cull="none", repeat=(True, False))
    air_rings = [Part(f"air_ring_{i}", "air_ring", bquad, 28 + i, max_alpha=26, cull="none") for i in range(3)]
    streaks = [Part(f"streak_{i}", "shot_streak", squad, 25 + i, max_alpha=26, cull="none") for i in range(2)]

    # Dust positions spanning the full width of the castle wall base (right-to-left wave from user's boot!)
    dust_bases = [
        (36.0,  11.0, 0.00),
        (22.0,  12.5, 0.04),
        (8.0,   12.0, 0.08),
        (-6.0,  12.5, 0.11),
        (-20.0, 12.0, 0.14),
        (-34.0, 11.5, 0.17),
        (0.0,   10.5, 0.09),
    ]

    for f in range(TOTAL_FRAMES):
        eye = eyes[f]
        reg, lt = frame_region(f)
        if reg in ("normal", "sb3"):
            t = lt if reg == "normal" else (T_CUT3 + lt)
            # Stomp shockwave ring + crisp dust kick-up right under user's left boot!
            if T_STOMP_HIT <= t <= T_STOMP_HIT + 0.44:
                u = span(t, T_STOMP_HIT, T_STOMP_HIT + 0.44)
                sc = lerp(4.0, 34.0, ease_out(u, 2.2))
                ring_stomp.show(f, [USER_X - 2.0, 0.9, USER_Z + 2.2], author.euler([0, u * 45, 0]),
                                [sc, 1.0, sc], 28.0 * (1.0 - u) ** 1.35)
                for i in range(3):
                    ang = (i - 1) * 1.1 + 2.7
                    px = USER_X - 2.0 + math.cos(ang) * lerp(3.0, 14.0, ease_out(u, 1.7))
                    py = 3.0 + 9.0 * ease_out(u, 1.6)
                    pz = USER_Z + 2.2 + math.sin(ang) * lerp(3.0, 12.0, ease_out(u, 1.7))
                    dusts[i].billboard(f, [px, py, pz], eye, lerp(5.0, 14.0, u), 22.0 * (1.0 - u) ** 1.25, u * 60.0 + i * 40.0)

            # Seismic shockwaves expanding across the lane as the grey-brick castle wall heaves up!
            for idx, (ring, t0, dur, rmax) in enumerate((
                (ring_erupt0, T_WALL_RISE, 0.90, 96.0),
                (ring_erupt1, T_WALL_RISE + 0.22, 0.92, 112.0),
            )):
                if t0 <= t <= t0 + dur:
                    u = span(t, t0, t0 + dur)
                    sc = lerp(14.0, rmax, ease_out(u, 1.9))
                    al = 27.0 * smooth(span(u, 0.0, 0.10)) * (1.0 - u) ** 1.3
                    ring.show(f, [0.0, 1.1 + idx * 0.35, art.WALL_Z_FRONT],
                              author.euler([0, (1 if idx == 0 else -1) * u * 35, 0]), [sc, 1.0, sc], al)

            # Opponent shockwave knockback ring (Normal Block Cut 03 at T_OPP_KNOCK)!
            if reg == "normal" and T_OPP_KNOCK <= t <= T_OPP_KNOCK + 0.65:
                u = span(t, T_OPP_KNOCK, T_OPP_KNOCK + 0.65)
                sc = lerp(10.0, 82.0, ease_out(u, 2.0))
                ring_stomp.show(f, [0.0, 1.8, 18.0], author.euler([0, u * 45, 0]),
                                [sc, 1.0, sc], 28.0 * (1.0 - u) ** 1.4)

            # Lush billowing warm sandy-tan dust puffs along the wall base + opponent turf-crash burst!
            if T_TRENCH_START <= t:
                for i in range(5):
                    dx, dz, dly = dust_bases[i]
                    if t >= T_TRENCH_START + dly:
                        u = span(t, T_TRENCH_START + dly, T_BLOCK_END)
                        u_er = span(t, T_TRENCH_START + dly, T_WALL_SETTLE + 0.25)
                        px = dx * (1.0 + 0.14 * u_er)
                        py = 5.5 + 16.0 * ease_out(u_er, 1.45) + 3.0 * (i % 3) + 4.0 * u
                        pz = dz + 10.0 * u_er + 4.0 * u
                        sz = lerp(10.0, 23.0, ease_out(u_er, 1.5)) + 4.0 * u
                        al = 24.0 * smooth(span(u_er, 0.0, 0.14)) * (1.0 - 0.68 * smooth(span(t, T_WALL_SETTLE, T_BLOCK_END)))
                        dusts[i].billboard(f, [px, py, pz], eye, sz, al, (1 if i % 2 else -1) * u_er * 55.0 + i * 37.0)
                if reg == "normal" and T_OPP_LAND <= t <= T_OPP_LAND + 0.72:
                    u = span(t, T_OPP_LAND, T_OPP_LAND + 0.72)
                    for j in range(2):
                        dp = dusts[5 + j]
                        ang = j * math.pi + 0.45
                        px = 3.0 + math.cos(ang) * lerp(3.0, 18.0, ease_out(u, 1.8))
                        py = 3.2 + 7.5 * ease_out(u, 1.6)
                        pz = 58.0 + math.sin(ang) * lerp(3.0, 14.0, ease_out(u, 1.8))
                        dp.billboard(f, [px, py, pz], eye, lerp(6.0, 16.0, u), 22.0 * (1.0 - u) ** 1.3, u * 65.0)
                elif t < T_WALL_SETTLE + 0.25:
                    for i in (5, 6):
                        dx, dz, dly = dust_bases[i]
                        if t >= T_TRENCH_START + dly:
                            u = span(t, T_TRENCH_START + dly, T_WALL_SETTLE + 0.25)
                            px = dx * (1.0 + 0.14 * u)
                            py = 5.5 + 17.0 * ease_out(u, 1.45)
                            pz = dz + 10.0 * u
                            al = 23.0 * smooth(span(u, 0.0, 0.14)) * (1.0 - smooth(span(u, 0.60, 1.0)))
                            dusts[i].billboard(f, [px, py, pz], eye, lerp(10.0, 22.0, u), al, u * 50.0 + i * 33.0)
        elif reg == "sb0":
            # Cut 00_1: Proper 3D aerodynamic slipstream cone + inner core + 3 shedding Mach rings + wind ribbons!
            bp = bal_pos[f]
            bc = [bp[0], bp[1] + BALL_RADIUS, bp[2]]
            air_cone_o.show(f, bc, author.euler([0.0, 0.0, (lt * 520.0) % 360.0]), [1.0, 1.0, 1.0], 24.0)
            air_cone_i.show(f, bc, author.euler([0.0, 0.0, (-lt * 760.0) % 360.0]), [1.0, 1.0, 1.0], 27.0)
            for i, ar in enumerate(air_rings):
                cyc = 0.36
                ph = ((lt + i * (cyc / 3.0)) % cyc) / cyc
                rz = bc[2] + lerp(3.5, 34.0, ph)
                sc = lerp(3.4, 9.6, ease_out(ph, 1.5))
                al = 25.0 * smooth(span(ph, 0.0, 0.14)) * (1.0 - ph) ** 1.3
                ar.show(f, [bc[0], bc[1], rz], author.euler([0.0, 0.0, (ph * 90.0 + i * 50.0) % 360.0]), [sc, sc, 1.0], al)
            for i, st in enumerate(streaks):
                off_x = (1 if i == 0 else -1) * 2.4
                off_y = (1 if i == 0 else -1) * 1.5
                p0 = [bc[0] + off_x, bc[1] + off_y, bc[2] + 1.0]
                p1 = [bc[0] + off_x * 1.8, bc[1] + off_y * 1.8, bc[2] + 44.0]
                st.show(f, p0, kit.ribbon(p0, p1, eye), [5.0, 43.0, 1.0], 24.0)
        elif reg == "sb4":
            # Cut 04_1: Full 3D aerodynamic air trail before impact, then ザ・ギャリソン ball-grind swirls, rings, dust & sparks!
            for i in range(4):
                dx, dz, _ = dust_bases[i]
                dusts[i].billboard(
                    f, [dx * 1.02, 6.5 + 3.0 * math.sin(lt * 0.9 + i), dz + 4.0],
                    eye, 18.0, 11.0, i * 41.0 + lt * 14.0,
                )
            if lt < T_SB4_HIT:
                bp = bal_pos[f]
                bc = [bp[0], bp[1] + BALL_RADIUS, bp[2]]
                air_cone_o.show(f, bc, author.euler([0.0, 0.0, (lt * 560.0) % 360.0]), [1.0, 1.0, 1.0], 25.0)
                air_cone_i.show(f, bc, author.euler([0.0, 0.0, (-lt * 800.0) % 360.0]), [1.0, 1.0, 1.0], 28.0)
                for i, ar in enumerate(air_rings):
                    cyc = 0.30
                    ph = ((lt + i * (cyc / 3.0)) % cyc) / cyc
                    rz = bc[2] + lerp(3.5, 30.0, ph)
                    sc = lerp(3.4, 9.2, ease_out(ph, 1.5))
                    al = 25.0 * smooth(span(ph, 0.0, 0.14)) * (1.0 - ph) ** 1.3
                    ar.show(f, [bc[0], bc[1], rz], author.euler([0.0, 0.0, (ph * 90.0 + i * 50.0) % 360.0]), [sc, sc, 1.0], al)
                for i, st in enumerate(streaks):
                    off_x = (1 if i == 0 else -1) * 2.2
                    p0 = [bc[0] + off_x, bc[1], bc[2] + 1.0]
                    p1 = [bc[0] + off_x * 1.6, bc[1], bc[2] + 40.0]
                    st.show(f, p0, kit.ribbon(p0, p1, eye), [4.8, 39.0, 1.0], 24.0)
            else:
                dt = lt - T_SB4_HIT
                hit_x, hit_y, hit_z = shot_contact(f)
                pop = smooth(span(dt, 0.0, 0.09))
                # Tight concentric spinning vortex rings centered squarely on the clean central brick face (|x| < 18)!
                s0 = (9.5 + 1.3 * math.sin(dt * 19.0)) * pop
                s1 = (14.2 + 1.6 * math.cos(dt * 14.5)) * pop
                swirl_0.show(
                    f, [hit_x, hit_y, hit_z + 1.8],
                    author.euler([0.0, 0.0, (dt * 350.0) % 360.0]),
                    [s0, s0, 1.0], 28.0 * pop,
                )
                swirl_1.show(
                    f, [hit_x, hit_y, hit_z + 2.4],
                    author.euler([0.0, 0.0, (-dt * 265.0) % 360.0]),
                    [s1, s1, 1.0], 23.0 * pop,
                )
                # Repeating impact shockwave rings pulsing cleanly across central wall bay
                for idx, sring in enumerate((sb_ring_0, sb_ring_1)):
                    age = dt - idx * 0.26
                    if age >= 0.0:
                        ph = (age % 0.52) / 0.52
                        sc = lerp(5.5, 16.0, ease_out(ph, 1.8))
                        al = 25.0 * smooth(span(ph, 0.0, 0.10)) * (1.0 - ph) ** 1.4
                        sring.show(
                            f, [hit_x, hit_y, hit_z + 2.8 + idx * 0.4],
                            author.euler([0.0, 0.0, (ph * 60.0 * (1 if idx == 0 else -1)) % 360.0]),
                            [sc, sc, 1.0], al,
                        )
                # Stone dust puffs bursting forward off the ball grind contact
                for i in range(4, 7):
                    cyc = 0.66
                    ph = ((dt + (i - 4) * 0.22) % cyc) / cyc
                    ang = (i - 4) * (2.0 * math.pi / 3.0) + 0.35 + dt * 1.3
                    rad = lerp(4.5, 14.5, ease_out(ph, 1.6))
                    px = hit_x + math.cos(ang) * rad
                    py = hit_y + math.sin(ang) * rad
                    pz = hit_z + 3.2 + 9.0 * ph
                    al = 19.0 * smooth(span(ph, 0.0, 0.14)) * (1.0 - ph) ** 1.35
                    dusts[i].billboard(f, [px, py, pz], eye, lerp(5.5, 13.0, ph), al, ph * 85.0 + i * 50.0)
                # 4 crackling radial friction sparks shooting off the spinning ball!
                for i, sp in enumerate(sparks):
                    cyc = 0.30 + 0.05 * (i % 2)
                    ph = ((dt + i * 0.075) % cyc) / cyc
                    ang = i * (2.0 * math.pi / 4.0) + math.floor((dt + i * 0.075) / cyc) * 1.1
                    r0 = lerp(3.8, 13.0, ease_out(ph, 1.6))
                    r1 = r0 + lerp(10.5, 4.8, ph)
                    p0 = [hit_x + math.cos(ang) * r0, hit_y + math.sin(ang) * r0, hit_z + 3.5]
                    p1 = [hit_x + math.cos(ang) * r1, hit_y + math.sin(ang) * r1, hit_z + 6.0]
                    al = 29.0 * (1.0 - ph) ** 1.2
                    sp.show(f, p0, kit.ribbon(p0, p1, eye), [2.2, max(1.0, r1 - r0), 1.0], al)

    entries.append(write_effect_pac(
        3, "cwall_vfx",
        [ring_stomp, ring_erupt0, ring_erupt1] + dusts + [swirl_0, swirl_1, sb_ring_0, sb_ring_1]
        + sparks + [air_cone_o, air_cone_i] + air_rings + streaks,
        ["quake_ring", "dust_puff", "grind_swirl", "stone_spark", "shot_streak", "air_cone", "air_ring"], step=1,
    ))
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


# Cue, duration, velocity, fade and layers (bank, sample, speed, gain, delay).
SOUND_SPECS = [
    ("drib_tap", 0.23, 68, 0.09, [("006", 55, 0.87, 1.0, 0)]),
    ("zoom_hit", 0.98, 103, 0.37, [
        ("2670", 4, 0.92, 1.0, 0),
        ("2680", 4, 1.10, 0.87, 0.015),
    ]),
    ("windup", 0.65, 94, 0.12, [("006", 51, 1.05, 1.0, 0)]),
    ("stomp", 0.96, 123, 0.62, [
        ("006", 52, 1.0, 1.0, 0),
        ("2680", 6, 0.92, 0.78, 0.01),
        ("2680", 7, 1.06, 0.55, 0.09),
    ]),
    ("trench_rip", 0.77, 93, 0.49, [
        ("2670", 7, 1.03, 1.0, 0),
        ("006", 53, 1.16, 0.88, 0.065),
    ]),
    ("wall_rise", 1.21, 98, 0.72, [
        ("006", 58, 1.03, 0.84, 0),
        ("2670", 6, 1.07, 0.78, 0.10),
    ]),
    ("lock", 1.56, 99, 1.12, [
        ("2560", 5, 0.98, 0.94, 0),
        ("006", 54, 1.10, 0.86, 0.04),
    ]),
    ("knock", 0.72, 117, 0.48, [
        ("2680", 8, 1.0, 0.91, 0),
        ("2680", 4, 1.20, 0.75, 0.02),
    ]),
    ("thud", 1.39, 114, 0.84, [
        ("2680", 9, 0.95, 1.0, 0),
        ("2680", 14, 0.95, 0.75, 0.055),
        ("2680", 15, 0.92, 0.50, 0.39),
    ]),
    ("sb_whoosh", 0.92, 103, 0.35, [("2680", 10, 1.02, 1.0, 0)]),
    ("approach", 0.49, 108, 0.09, [("2670", 3, 1.65, 1.0, 0)]),
    wall_sfx.shot_impact(1.55),
]
SOUND_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SOUND_SPECS)}

STOMP_CUES = [
    ("02", 0.00, "windup"),
    ("02", T_STOMP_HIT - T_CUT2 - 0.03, "stomp"),
]


def wall_cues(cut):
    return [
        (cut, T_TRENCH_START - T_CUT3, "trench_rip"),
        (cut, T_WALL_RISE - T_CUT3, "wall_rise"),
        (cut, T_WALL_PEAK - T_CUT3 - 0.03, "lock"),
    ]


BLOCK_CUES = [
    ("00", 0.16, "drib_tap"),
    ("00", 0.44, "drib_tap"),
    ("00", 0.72, "drib_tap"),
    ("01", 0.04, "zoom_hit"),
    *STOMP_CUES,
    *wall_cues("03"),
    ("03", T_OPP_KNOCK - T_CUT3 - 0.03, "knock"),
    ("03", T_OPP_LAND - T_CUT3 - 0.03, "thud"),
]

SB_CUES = [
    ("00_1", 0.02, "sb_whoosh"),
    ("01_1", 0.04, "zoom_hit"),
    *STOMP_CUES,
    *wall_cues("03_1"),
    ("04_1", 0.00, "approach"),
    ("04_1", T_SB4_HIT - 0.03, "shot"),
]


def _cue_events(cut_nn, cues):
    ev = []
    for nn, offset_s, sound in cues:
        if nn != cut_nn:
            continue
        tick = max(0, round(offset_s * KF / SPEED))
        ev.append((tick, f"play_se 2, {SOUND_INDEX[sound]} &"))
    return ev


def _format_at_frames(events):
    out = []
    for tick, stmt in sorted(events, key=lambda x: x[0]):
        out.append(f"        at_frame {tick} {{\n            {stmt}\n        }}\n")
    return "".join(out)


# ---------------------------------------------------------------- Act Scripts (Block + Shoot Block)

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
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    play_effect_clip 0, "00", 1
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

    for nn, _, _ in NORMAL_CUTS:
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
            f'            play_effect_clip 1, "{nn}_ef", 2 &',
            f'            play_effect_clip 2, "{nn}_ef", 2 &',
            f'            play_effect_clip 3, "{nn}_ef", 2 &',
            f'            op_3048 "{nn}_cm" &',
        ]
        if nn == "02":
            body += [
                "            set_effect_mode 0, 4 &",
                "            op_3083 L1, 0, 0 &",
                "            op_3081 0, 0 &",
            ]
        elif nn == "03":
            body += [
                "            set_effect_mode 0, 4 &",
                "            op_3083 L1, 0, 1 &",
                "            op_3081 0, 1 &",
            ]
        else:
            body.append("            set_effect_mode 0, 0 &")
        ev = _cue_events(nn, BLOCK_CUES)
        if nn == "01":
            ev.append((12, "move_sprite 0, 128, 162, 18"))
        elif nn == "02":
            st_tick = round((T_STOMP_HIT - T_CUT2) * KF / SPEED)
            ev.append((st_tick, "op_3077 1 &"))
        elif nn == "03":
            ev.append((round((T_OPP_KNOCK - T_CUT3) * KF / SPEED), "op_3077 1 &"))
            ev.append((round((T_BLOCK_END - T_CUT3 - 0.50) * KF / SPEED), "move_sprite 0, -104, 162, 18"))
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


def shoot_block_act_script():
    sb_sequence = ["00_1", "01_1", "02", "03_1", "04_1"]
    lines = [f"""function 1, 4097 {{
    set &L1, op_4011(2, 0)
    set &L3, op_4012(2)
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
    set_effect_mode 0, 0
    set_effect_pos 0, 128.0, 96.0, -150.0
    set_effect_scale 0, 8.0
    play_effect_clip 0, "00", 1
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
    nameplate_create 0, L1, L3
    nameplate_show 1
    setup_end &
    set &L2, sub(op_4005("04_cm_1"), 12)
    fade_in 1 &"""]

    for nn in sb_sequence:
        base, suf = nn[:2], nn[2:]
        body = [
            f'            play_player_clip L1, 0, "{base}_df_s0{suf}" &',
            f'            play_ball_clip 0, "{base}_bl{suf}" &',
            f'            play_effect_clip 1, "{base}_ef{suf}", 2 &',
            f'            play_effect_clip 2, "{base}_ef{suf}", 2 &',
            f'            play_effect_clip 3, "{base}_ef{suf}", 2 &',
            f'            op_3048 "{base}_cm{suf}" &',
        ]
        if nn == "01_1":
            body += ["            set_effect_mode 0, 0 &", "            op_3081 0, 0 &"]
        elif nn == "04_1":
            body += ["            set_effect_mode 0, 4 &", "            op_3081 0, 1 &"]
        elif nn in ("02", "03_1"):
            body.append("            set_effect_mode 0, 4 &")
        else:
            body.append("            set_effect_mode 0, 0 &")
        ev = _cue_events(nn, SB_CUES)
        if nn == "01_1":
            ev.append((10, "move_sprite 0, 128, 135, 18"))
        elif nn == "02":
            ev.append((round((T_STOMP_HIT - T_CUT2) * KF / SPEED), "op_3077 1 &"))
        elif nn == "04_1":
            hit_tick = round(T_SB4_HIT * KF / SPEED)
            ev.append((hit_tick, "op_3077 1 &"))
            ev.append((hit_tick + 6, "move_sprite 1, 48, 157, 10"))
            ev.append((hit_tick + 58, "move_sprite 0, -104, 135, 18"))
            ev.append((hit_tick + 58, "move_sprite 1, -160, 157, 18"))
        extras = _format_at_frames(ev)
        if nn == "04_1":
            extras += "        at_frame L2 {\n            fade_out 1\n        }\n"
        lines.append("    timeline 0 {\n        at_frame 0 {\n" + "\n".join(body) + "\n        }\n" + extras + "    }")

    lines.append("""    free_player L1, 0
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
# Banner uses full-width glyphs (176px cell); menu plate uses condensed 9-char SB glyphs (<=85px with B mark!)
BANNER_LETTERS = [
    ("キャッ", 161, (90, 137)),
    ("ス",     113, (74, 92)),
    ("ル",     120, (109, 128)),
    ("ウ",     120, (49, 67)),
    ("ォ",     120, (70, 85)),
    ("ー",     120, (89, 107)),
    ("ル",     120, (109, 128)),
]
BANNER_GAPS = [2, 2, 2, 2, 2, 2]

# Condensed menu plate glyphs: 161 トルネードキャッチ (キャッ), 379 アステロイドベルト (ス), 390 ロックウォールダム (ル, ウォール)
PLATE_LETTERS = [
    ("キャッ",   161, (47, 68)),
    ("ス",       379, (17, 24)),
    ("ル",       390, (52, 60)),
    ("ウォール", 390, (32, 60)),
]
PLATE_GAPS = [1, 1, 1]


def build_name_images():
    import json
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols)
                     for _, src, cols in BANNER_LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols)
                    for _, src, cols in PLATE_LETTERS]

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c161.png", banner_glyphs, BANNER_GAPS, cell=176)
    meta = json.loads((BANNERS / "mbv_c161.json").read_text())
    meta["Cells"][0]["w"] = 176
    banner.with_suffix(".json").write_text(json.dumps(meta, indent=2) + "\n")
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])

    # Shoot Block superscript 'B' mark (index 5 on The Wall mbd_c00000120.png)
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


# ---------------------------------------------------------------- Command Registration

def add_hissatsu(player_arg=None, slot_arg=None):
    game = GameData()
    commands = game.load_commands()
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[120]  # ザ・ウォール (solo Earth Block + Shoot Block template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 6,        # Block / Defense
        "element": 4,         # 山 (Earth)
        "tpCost": 30,
        "power": 33,
        "conditionIdx": 0,    # No body-size restriction (usable by S/M/L!)
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 2,           # Shoot Block (block move)
        "growthType": 103,    # 改 growth (like The Wall)
        "actCode": ACT,
        "actCodeAlt": BLOCK_ACT,
    })
    commands[SLOT] = entry
    written = game.save_commands(commands)

    if player_arg is not None:
        target_slot = slot_arg if slot_arg is not None else DEFAULT_SLOT
        teach.teach_move(player_arg, SLOT, slot_idx=target_slot, level=1, min_tp=80)
    return written


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="only build animation pacs")
    parser.add_argument("--player", type=str, default=None, help="unitNo or player name to teach move to")
    parser.add_argument("--slot", type=int, default=None, help="learn slot 0..3 on target player")
    args = parser.parse_args()

    bal_pos = build_motion_pacs()
    build_effect_pacs(bal_pos)
    if args.dry_run:
        print("animation pacs written")
        return

    written = add_hissatsu(args.player, args.slot)
    build_name_images()
    wall_sfx.install_bank(SOUND_BANK, SOUND_SPECS)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT} / {BLOCK_ACT}; SEW {SOUND_BANK} installed; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
