#!/usr/bin/env python3
"""Mod recipe for ダークレガシー (Dark Legacy): 林 (Wood) TP 50 solo Long Shoot (power 70, G growth).

5-cut choreography (30 keyed fps, SPEED=0.5, ~6.22 s) faithful to the storyboard:
  00 (Stomp & Launch):   Player lifts right knee high and stomps the turf; a black-cored purple void shockwave
                         blasts the ball straight up off the pitch (no flick-up).
  01 (Five Void Swirls): Player plants a wide power stance as five black-cored spiralling purple void swirls
                         appear in a semi-circular arch behind them while the ball hovers overhead.
  02 (Bicycle Kick):     Player leaps and inverts into an overhead bicycle kick as the five void swirls break
                         formation and sweep down in a curving cascade toward the player and ball.
  03 (Warped Space):     Tight close-up on the inverted player mid-bicycle kick; all five swirls fuse into one
                         evil black-cored warped space with dark-purple tendrils right before impact — the boot
                         slams home and the singularity completely swallows the ball (like 天空落とし).
  04 (Dark Legacy Beam): Distant-goal stadium staging (stage shifted back so the goal sits far downfield); a
                         massive deep-purple, white-speckled thick beam erupts from the impact point with flying
                         void shards and hurtles all the way down the pitch toward the distant goal.

Usage: dark_legacy.py [--dry-run]; then `make mod`."""

import argparse
import math
import struct
import zlib

import dark_legacy_art as art
import hissatsu_kit as kit
from hissatsu_kit import DATA, add3, sub3, scale3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 470
ACT = 109940
NAME = "ダークレガシー"
DESCRIPTION = "[林/はやし]\u3000ＴＰ５０\u3000[１人/ひとり]\u3000ロング\nシュート[技/わざ]"
KABEYAMA = 3
REPLACED = 117  # モグラフェイント (keeps ザ・ウォール Lv 1 on Kabeyama)

KF = 22.5
SPEED = 0.375  # exact 1536/4096 fx32: silky-smooth motion while keeping all 3 effect pacs well within DS RAM!


def k(seconds):
    return round(seconds * KF)


# Key timestamps (seconds) — grand, weighty 50-TP finisher pacing (~7.15 s) with biomechanical stomp, push-off takeoff & whip kick!
T_LIFT = 0.50           # Pelvis shifts over left foot -> sky-high right knee stomp apex (facing goal +Z)
T_STOMP = 0.74          # Thunderous stomp slams turf -> post-impact compression + void shockwave blasts ball up
T_CUT1 = 1.60           # Cut 01: Slow heavy recovery into wide stance; 5 spiralling void swirls fan open
T_SWIRL0 = 1.68         # First swirl opens (5 swirls cascade distinctly at 0.135 s spacing with 5 synced sounds!)
SWIRL_STEP = 0.135
T_TURN = 2.84           # Crisp 180° turnaround (back now facing the goal +Z!)
T_CUT2 = 3.22           # Cut 02: Deep compression crouch -> left-knee drive + right-leg turf push-off!
T_COMPRESS = 3.36       # Deepest crouch compression (hips, knees & ankles loaded)
T_LEAP = 3.44           # Left knee drives skyward while right foot pushes firmly against turf -> 5 orbs launch inward!
T_TOEOFF = 3.56         # Right toes leave turf LAST (seamless IK -> FK blend, zero boot teleport!)
T_CUT3 = 4.00           # Cut 03: Tight close-up — orbs slam into final merge as thigh accelerates & knee snaps!
T_COCK = 4.10           # Coiled tight: right heel folded to glutes, left leg elevated
T_ACCEL = 4.20          # Thigh drives upward FIRST while lower leg lags behind (true proximal-to-distal whip!)
T_IMPACT = 4.32         # EXACT moment orb merge completes -> rapid knee snap crushes warped space with instep!
T_PRESSURE = 4.78       # Dramatic 0.46 s hit-stop / pressure hold: boot locked in straining against overloading void!
T_FOLLOW = 4.92         # Violent follow-through blasting boot THROUGH the detonating singularity
T_CUT4 = 5.02           # Cut 04: Cuts right as the beam ERUPTS directly off his boot while he's still airborne!
T_HANG = 5.56           # Slow-motion midair recoil pushback right beside the erupting muzzle!
T_LAND = 6.56           # Much slower dramatic descent (~1.54 s!) onto staggered forearm -> back -> hip -> legs!
T_END = 7.64            # Epic finale fade-out (~7.64 s total)

CUT_TIMES = [
    ("00", 0.00, T_CUT1),
    ("01", T_CUT1, T_CUT2),
    ("02", T_CUT2, T_CUT3),
    ("03", T_CUT3, T_CUT4),
    ("04", T_CUT4, T_END),
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
FRAMES = CUTS[-1][2] + 1

# World anchor points
BALL_REST = [4.5, 2.2, 13.5]
IMPACT = [0.0, 31.5, 4.0]
GOAL_DISTANT = [0.0, 14.0, 420.0]   # Aims cleanly down the full pitch toward the distant goal!
BEAM_DIR = kit.unit(sub3(GOAL_DISTANT, IMPACT))


# ---------------------------------------------------------------- ball

def ball_path(t):
    if t < T_STOMP:
        return list(BALL_REST)
    if t < T_CUT1 + 0.20:
        # Launched STRAIGHT UP well in front & clear of player silhouette (ZERO body phasing or face overlap!)
        u = span(t, T_STOMP, T_CUT1 + 0.20)
        rise = ease_out(u, 2.3)
        y = lerp(BALL_REST[1], IMPACT[1] + 2.5, rise)
        return [BALL_REST[0], y, BALL_REST[2]]
    if t < T_IMPACT:
        # Once high overhead (y ~ 34), void gravity pulls the hovering ball cleanly back into IMPACT!
        u_pull = smooth(span(t, T_CUT3, T_IMPACT))
        u_ctr = smooth(span(t, T_CUT1 + 0.20, T_CUT2))
        x = lerp(BALL_REST[0], IMPACT[0], u_ctr)
        z = lerp(BALL_REST[2], IMPACT[2], u_ctr)
        hover = 1.6 * math.sin((t - T_CUT1) * 3.4) * (1.0 - 0.85 * u_pull)
        tremble = 0.25 * math.sin(t * 78.0) * smooth(span(t, T_CUT3 + 0.15, T_IMPACT))
        y = lerp(IMPACT[1] + 2.5, IMPACT[1], smooth(span(t, T_CUT2, T_CUT3 + 0.15))) + hover + tremble
        return [x + tremble * 0.6, y, z]
    return list(IMPACT)


def ball_track():
    pos, spin, scale = [], [], []
    angle = 0.0
    for f in range(FRAMES):
        t = f / KF
        pos.append(ball_path(t))
        if t < T_STOMP:
            rate = 0.0
        elif t < T_CUT3:
            rate = 540.0
        elif t < T_IMPACT:
            rate = lerp(540.0, 1400.0, span(t, T_CUT3, T_IMPACT))
        else:
            rate = 2000.0
        angle = (angle + rate / KF) % 360.0
        spin.append(author.euler([angle, (angle * 0.45) % 360.0, 0.0]))
        if t < T_IMPACT - 0.04:
            # Slight shockwave squash on launch
            pop = pulse(t, T_STOMP + 0.04, 0.03, 0.12)
            scale.append([1.0 - 0.15 * pop, 1.0 + 0.28 * pop, 1.0 - 0.15 * pop])
        elif t < T_IMPACT + 0.12:
            # Swallowed completely into the black-cored warped space on impact (like 天空落とし!)
            u = ease_in(span(t, T_IMPACT - 0.04, T_IMPACT + 0.10), 2.2)
            s = max(0.0, 1.0 - u)
            scale.append([s, s, s])
        else:
            scale.append([0.0, 0.0, 0.0])
    return pos, spin, scale


# ---------------------------------------------------------------- player (stomp -> summon -> bicycle kick -> land)

def arm(side, down, forward, elbow=20):
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0, sign * forward, sign * down], f"arm2{side}": [0, sign * elbow, 0]}


def arms(left, right):
    return {**arm("L", *left), **arm("R", *right)}


UPPER_KEYS = [
    # Cut 00: Heavy weight-shifted stomp! Opposite (left) arm pulls forward & shoulders counter-rotate against hips ->
    # thunderous downward drive -> post-impact shoulder/chest compression -> slow weighty recovery!
    (0.00, {"waist": [6, -4, 0], "chest": [4, 4, 0], **arms((64, 14, 34), (64, 12, 34))}),
    (T_LIFT, {"waist": [-14, -22, 10], "chest": [-8, 28, -6], **arms((12, 68, 52), (-16, -42, 44))}),
    (T_LIFT + 0.12, {"waist": [-16, -24, 12], "chest": [-10, 32, -6], **arms((8, 74, 56), (-20, -48, 48))}),
    (T_STOMP, {"waist": [18, 12, -4], "chest": [8, -14, -2], **arms((44, -36, 36), (40, 44, 42))}),
    # Post-impact follow-through: shoulders & torso continue compressing downward briefly AFTER boot contact!
    (T_STOMP + 0.12, {"waist": [26, 16, -6], "chest": [16, -16, -2], **arms((50, -46, 44), (48, 52, 48))}),
    (T_STOMP + 0.42, {"waist": [16, 6, -2], "chest": [8, -6, 0], **arms((48, -26, 30), (48, 22, 30))}),
    # Cut 01: Slow recovery into wide summoning stance -> sharp 180° turnaround (back to goal +Z!)
    (T_CUT1, {"waist": [6, 0, 0], "chest": [-6, 0, 0], **arms((46, -18, 22), (46, -18, 22))}),
    (T_TURN, {"waist": [8, 0, 0], "chest": [-8, 0, 0], **arms((42, -22, 20), (42, -22, 20))}),
    (T_CUT2, {"waist": [24, 10, 0], "chest": [14, -8, 0], **arms((54, 28, 52), (54, 22, 48))}),
    # Cut 02: Deep compression crouch -> both arms swing explosively UPWARD to drive backward rotation into horizontal flip!
    (T_COMPRESS, {"waist": [42, 0, 0], "chest": [26, 0, 0], **arms((64, -38, 66), (64, -38, 66))}),
    (T_LEAP, {"waist": [18, -6, -2], "chest": [6, 4, -2], **arms((-18, 66, 32), (-14, 58, 36))}),
    (T_TOEOFF, {"waist": [-28, -10, -4], "chest": [-12, 8, -2], **arms((-32, 48, 26), (-26, 36, 32))}),
    # Cut 03: Athletic near-horizontal silhouette (waist ~ -88..-92°, NOT over-bent -146°!) + asymmetric counterbalancing arms!
    (T_CUT3, {"waist": [-86, -14, -6], "chest": [-8, 12, -4], **arms((26, -38, 34), (-14, 26, 40))}),
    (T_COCK, {"waist": [-92, -18, -8], "chest": [-10, 16, -4], **arms((32, -46, 38), (-18, 34, 46))}),
    (T_ACCEL, {"waist": [-88, -4, -4], "chest": [-6, 6, -2], **arms((42, -18, 32), (10, 12, 34))}),
    (T_IMPACT, {"waist": [-80, 18, 4], "chest": [2, -14, 4], **arms((52, 38, 26), (34, -34, 28))}),
    # Hit-stop pressure hold: torso locked at peak strain against the compressing void singularity!
    (T_PRESSURE, {"waist": [-79, 20, 5], "chest": [4, -16, 5], **arms((53, 42, 25), (38, -36, 27))}),
    (T_FOLLOW, {"waist": [-76, 26, 8], "chest": [8, -20, 6], **arms((54, 48, 24), (44, -42, 26))}),
    (T_CUT4, {"waist": [-78, 26, 8], "chest": [8, -20, 6], **arms((54, 48, 24), (44, -42, 26))}),
    # Cut 04 slow-motion aerial recoil: held suspended right beside the erupting beam, visibly pushed back by its force!
    (T_HANG, {"waist": [-82, 20, 10], "chest": [10, -14, 8], **arms((44, 34, 30), (36, -30, 34))}),
    # Much slower descent -> staggered forearm -> upper back -> hip absorption with slight sideways roll!
    (T_LAND - 0.16, {"waist": [-84, 12, 18], "chest": [12, -8, 10], **arms((30, -16, 42), (18, 26, 62))}),
    (T_LAND, {"waist": [-88, 6, 14], "chest": [10, -4, 6], **arms((24, -32, 50), (22, 12, 68))}),
    (T_LAND + 0.22, {"waist": [-86, 2, 8], "chest": [18, -2, 4], **arms((28, -28, 54), (26, -8, 64))}),
    (T_LAND + 0.56, {"waist": [-78, 0, 4], "chest": [28, 0, 2], **arms((34, -22, 58), (34, -14, 60))}),
    (T_END, {"waist": [-74, 0, 2], "chest": [32, 0, 0], **arms((38, -20, 60), (36, -16, 60))}),
]


# Massively exaggerated high-knee stomp FK for right leg in Cut 00 (thigh hiked past horizontal -> violent axe-slam!)
STOMP_LEG_KEYS = [
    (0.00, {"leg1R": [0, 0, -4], "leg2R": [6, 0, 0], "leg3R": [0, 0, 0]}),
    (T_LIFT, {"leg1R": [-112, 0, -14], "leg2R": [104, 0, 0], "leg3R": [28, 0, 0]}),
    (T_LIFT + 0.12, {"leg1R": [-116, 0, -16], "leg2R": [108, 0, 0], "leg3R": [32, 0, 0]}),
    (T_STOMP, {"leg1R": [-18, 0, -10], "leg2R": [32, 0, 0], "leg3R": [-10, 0, 0]}),
]


# True biomechanical proximal-to-distal whip bicycle kick + staggered back-landing (waist-local Euler degrees).
# Left leg (+X) spreads outward with +Z; Right leg (-X) spreads outward with -Z; -X swings thigh forward/up;
# leg2 +X bends knee naturally backward; leg3 +X points toes firmly for instep contact.
BIKE_LEG_KEYS = [
    # Takeoff push-off: left knee drives explosively skyward while right leg extends off the turf LAST!
    (T_LEAP, {
        "leg1L": [-68, 0,  8], "leg2L": [92, 0, 0], "leg3L": [24, 0, 0],
        "leg1R": [ 10, 0, -8], "leg2R": [22, 0, 0], "leg3R": [44, 0, 0],
    }),
    (T_TOEOFF, {
        "leg1L": [-86, 0, 12], "leg2L": [62, 0, 0], "leg3L": [42, 0, 0],
        "leg1R": [ 18, 0, -10], "leg2R": [16, 0, 0], "leg3R": [56, 0, 0],
    }),
    # Coil (T_CUT3 -> T_COCK): keep left leg elevated while folding right heel tight toward the glutes!
    (T_CUT3, {
        "leg1L": [-64, 0, 14], "leg2L": [44, 0, 0], "leg3L": [46, 0, 0],
        "leg1R": [ 26, 0, -14], "leg2R": [118, 0, 0], "leg3R": [60, 0, 0],
    }),
    (T_COCK, {
        "leg1L": [-48, 0, 14], "leg2L": [38, 0, 0], "leg3L": [44, 0, 0],
        "leg1R": [ 30, 0, -14], "leg2R": [126, 0, 0], "leg3R": [64, 0, 0],
    }),
    # Acceleration (T_ACCEL): drive RIGHT THIGH upward FIRST while lower leg LAGS tightly bent behind!
    (T_ACCEL, {
        "leg1L": [ 12, 0, 14], "leg2L": [30, 0, 0], "leg3L": [38, 0, 0],
        "leg1R": [-46, 0, -12], "leg2R": [112, 0, 0], "leg3R": [66, 0, 0],
    }),
    # Snap & Contact (T_IMPACT): rapid knee snap, firm instep, slight athletic knee bend (+16°)!
    (T_IMPACT, {
        "leg1L": [ 32, 0, 12], "leg2L": [22, 0, 0], "leg3L": [34, 0, 0],
        "leg1R": [-86, 0, -8],  "leg2R": [16, 0, 0], "leg3R": [72, 0, 0],
    }),
    # Hit-stop pressure hold (T_IMPACT -> T_PRESSURE): boot stays pressed firmly INTO the overloading void!
    (T_PRESSURE, {
        "leg1L": [ 34, 0, 12], "leg2L": [24, 0, 0], "leg3L": [32, 0, 0],
        "leg1R": [-92, 0, -8],  "leg2R": [15, 0, 0], "leg3R": [72, 0, 0],
    }),
    # Follow-through (T_FOLLOW -> T_HANG): blast right kicking leg straight through at the erupting beam muzzle!
    (T_FOLLOW, {
        "leg1L": [ 34, 0, 12], "leg2L": [24, 0, 0], "leg3L": [30, 0, 0],
        "leg1R": [-114, 0, -6], "leg2R": [18, 0, 0], "leg3R": [68, 0, 0],
    }),
    (T_CUT4, {
        "leg1L": [ 32, 0, 12], "leg2L": [26, 0, 0], "leg3L": [28, 0, 0],
        "leg1R": [-116, 0, -6], "leg2R": [20, 0, 0], "leg3R": [66, 0, 0],
    }),
    (T_HANG, {
        "leg1L": [ 14, 0, 12], "leg2L": [40, 0, 0], "leg3L": [26, 0, 0],
        "leg1R": [-100, 0, -10], "leg2R": [38, 0, 0], "leg3R": [52, 0, 0],
    }),
    # Staggered slow back-landing: legs stay airborne as forearm/back hit, then absorb last onto turf!
    (T_LAND, {
        "leg1L": [-42, 0, 14], "leg2L": [62, 0, 0], "leg3L": [22, 0, 0],
        "leg1R": [-66, 0, -14], "leg2R": [64, 0, 0], "leg3R": [26, 0, 0],
    }),
    (T_LAND + 0.28, {
        "leg1L": [-56, 0, 16], "leg2L": [86, 0, 0], "leg3L": [14, 0, 0],
        "leg1R": [-46, 0, -16], "leg2R": [78, 0, 0], "leg3R": [16, 0, 0],
    }),
    (T_END, {
        "leg1L": [-50, 0, 16], "leg2L": [82, 0, 0], "leg3L": [12, 0, 0],
        "leg1R": [-42, 0, -16], "leg2R": [72, 0, 0], "leg3R": [14, 0, 0],
    }),
]


def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    leg = -t["leg2L"][1] - t["leg3L"][1]
    waist_y = t["waist"][1]
    hip_x = abs(t["leg1L"][0])
    hip_y = t["leg1L"][1]
    return {"leg": leg, "waist_y": waist_y, "hip_x": hip_x, "hip_y": hip_y, "scale": leg / 8.82}


def look_at(joints, f, target):
    chest_world = author.mul3(author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f]), joints["root"]["r"][f])
    head = kit.world_point(joints, ["head", "chest", "waist", "root"], f)
    want = kit.aim(sub3(target, head))
    return author.mul3(want, kit.transpose(chest_world))


def player_track(body_nodes):
    rig = body_rig(body_nodes)
    leg = rig["leg"]
    hip_x = rig["hip_x"]
    scale = rig["scale"]
    floor_y = 1.35 * max(0.75, scale)

    joint_names = list(UPPER_KEYS[0][1].keys())
    euler = {name: kit.pose_track([(k(t), p[name]) for t, p in UPPER_KEYS], FRAMES) for name in joint_names}
    stomp_leg_names = list(STOMP_LEG_KEYS[0][1].keys())
    stomp_euler = {name: kit.pose_track([(k(t), p[name]) for t, p in STOMP_LEG_KEYS], FRAMES) for name in stomp_leg_names}
    bike_leg_names = list(BIKE_LEG_KEYS[0][1].keys())
    bike_euler = {name: kit.pose_track([(k(t), p[name]) for t, p in BIKE_LEG_KEYS], FRAMES) for name in bike_leg_names}

    joints = {}
    for node in body_nodes:
        name = node["name"]
        joints[name] = {"t": [list(node["t"]) for _ in range(FRAMES)], "r": [node["r"]] * FRAMES}
    for name, values in euler.items():
        node_r = next(n["r"] for n in body_nodes if n["name"] == name)
        joints[name]["r"] = [author.mul3(author.euler(v), node_r) for v in values]
    # Pre-populate clean anatomical FK bicycle kick & back-landing leg rotations from T_LEAP through T_END!
    for name, values in bike_euler.items():
        node_r = next(n["r"] for n in body_nodes if n["name"] == name)
        for f in range(k(T_LEAP), FRAMES):
            joints[name]["r"][f] = author.mul3(author.euler(values[f]), node_r)

    # Auto-align aerial_root (with root yaw = 180°, back to the goal +Z!) so the FK right boot strikes DEAD-CENTER
    # on IMPACT driving directly toward the goal (+Z) on ALL 3 body types (M/L/S!)
    f_imp = k(T_IMPACT)
    joints["root"]["t"][f_imp] = [0.0, 0.0, 0.0]
    joints["root"]["r"][f_imp] = kit.yaw(180.0)
    joints["waist"]["t"][f_imp] = [0.0, rig["waist_y"], 0.0]
    foot_rel_imp = kit.world_point(joints, ["leg3R", "leg2R", "leg1R", "waist", "root"], f_imp, (0.0, -1.2 * scale, 1.0 * scale))
    aerial_root = sub3(IMPACT, foot_rel_imp)
    aerial_root[1] = max(aerial_root[1], 14.5)

    for f in range(FRAMES):
        t = f / KF
        # Root yaw: face goal (+Z, 0°) for stomp & 5-swirl reveal -> sharp 180° turn (back to goal!) for bicycle kick
        # and stays at 180° as player realistically hits the turf on their back/shoulders!
        if t < T_TURN:
            yaw_deg = 0.0
        elif t < T_CUT2:
            yaw_deg = 180.0 * smooth(span(t, T_TURN, T_CUT2))
        else:
            yaw_deg = 180.0
        root_r = kit.yaw(yaw_deg)

        # Back-resting waist height off the turf (so torso lies cleanly on the pitch without clipping through the floor!)
        back_rest_y = max(3.6, 4.4 * scale)

        # Root world translation & pelvis dip:
        #   - Cut 00: clear weight shift OVER supporting left foot (+X) before lifting right knee, then heavy post-impact dip!
        #   - Cut 02: deep compression crouch -> real turf push-off (right toes leave last at T_TOEOFF) -> explosive arc!
        #   - Cut 04: staggered forearm -> upper back -> hip landing with slight sideways slide!
        if t < T_CUT2:
            # Shift pelvis clearly over left plant foot (+X) during high-knee stomp windup, then slam back down!
            shift_x = 2.8 * scale * pulse(t, T_LIFT + 0.06, 0.34, 0.24)
            root_t = [shift_x, 0.0, 0.0]
            lift_rise = 1.2 * scale * pulse(t, T_LIFT + 0.06, 0.26, 0.14)
            # Heavy downward drive that continues compressing briefly AFTER T_STOMP contact!
            stomp_dip = -5.0 * scale * pulse(t, T_STOMP + 0.10, 0.12, 0.48)
            stance_dip = -1.2 * scale * smooth(span(t, T_CUT1 - 0.10, T_CUT1 + 0.16))
            waist_dy = lift_rise + stomp_dip + stance_dip
        elif t < T_COMPRESS:
            u = smooth(span(t, T_CUT2, T_COMPRESS))
            root_t = [0.0, 0.0, lerp(0.0, 1.2, u)]
            waist_dy = lerp(-1.2 * scale, -4.8 * scale, u)
        elif t < T_TOEOFF:
            # Explosive vertical drive OFF the right foot! Right foot stays planted until T_TOEOFF!
            u = span(t, T_COMPRESS, T_TOEOFF)
            root_t = [0.0, lerp(0.0, 2.4 * scale, ease_in(u, 1.8)), lerp(1.2, 2.2, u)]
            waist_dy = lerp(-4.8 * scale, 0.4 * scale, ease_out(u, 1.6))
        elif t < T_IMPACT:
            # True ballistic parabola from T_TOEOFF peaking cleanly right at T_IMPACT!
            u = span(t, T_TOEOFF, T_IMPACT)
            y0 = 2.4 * scale
            root_t = [
                lerp(0.0, aerial_root[0], ease_out(u, 1.5)),
                lerp(y0, aerial_root[1], 1.0 - (1.0 - u) ** 2.1),
                lerp(2.2, aerial_root[2], ease_out(u, 1.5)),
            ]
            waist_dy = lerp(0.4 * scale, 0.0, smooth(span(t, T_TOEOFF, T_TOEOFF + 0.14)))
        elif t < T_PRESSURE:
            # Hit-stop impact pressure hold: body locked right on IMPACT with escalating micro-tremor strain!
            u_p = span(t, T_IMPACT, T_PRESSURE)
            amp = lerp(0.32, 0.52, u_p)
            tx = amp * math.sin(t * 115.0)
            ty = amp * 0.85 * math.cos(t * 140.0)
            root_t = add3(aerial_root, [tx, -0.25 * u_p + ty, -0.8 * u_p])
            waist_dy = 0.0
        elif t < T_CUT4:
            # Violent release through follow-through right as the singularity detonates into Cut 04!
            recoil = ease_out(span(t, T_PRESSURE, T_CUT4), 1.6)
            tremble = 0.28 * math.sin(t * 120.0)
            root_t = add3(aerial_root, [0.0, -0.25 - 0.55 * recoil + tremble, -0.8 - 1.6 * recoil])
            waist_dy = 0.0
        elif t < T_HANG:
            # Slow-motion midair recoil pushback right beside the erupting beam muzzle so his kick clearly CAUSES it!
            u = ease_out(span(t, T_CUT4, T_HANG), 1.7)
            tremble = 0.16 * math.sin(t * 88.0) * (1.0 - u)
            root_t = add3(aerial_root, [0.6 * scale * u, -0.8 - 2.2 * u + tremble, -2.4 - 9.6 * u])
            waist_dy = 0.0
        elif t < T_LAND:
            # Much slower dramatic descent (~1.04 s after hang!) onto forearm -> upper back/shoulders!
            u = span(t, T_HANG, T_LAND)
            start_r = add3(aerial_root, [0.6 * scale, -3.0, -12.0])
            end_r = [1.8 * scale, 0.0, -17.5]
            root_t = lerp3(start_r, end_r, ease_in(u, 1.35))
            root_t[1] = max(0.0, lerp(start_r[1], 0.0, u ** 1.55))
            waist_dy = lerp(0.0, back_rest_y - rig["waist_y"], smooth(u))
        else:
            # Staggered impact absorption: subtle turf recoil bounce + sideways-angled short turf slide!
            u_s = ease_out(span(t, T_LAND, T_LAND + 0.45), 2.2)
            bounce = 1.0 * scale * pulse(t, T_LAND + 0.09, 0.08, 0.14)
            root_t = [lerp(1.8 * scale, 2.6 * scale, u_s), bounce, lerp(-17.5, -21.0, u_s)]
            waist_dy = back_rest_y - rig["waist_y"]

        joints["root"]["t"][f] = root_t
        joints["root"]["r"][f] = root_r
        joints["waist"]["t"][f] = [0.0, rig["waist_y"] + waist_dy, 0.0]

        def local(pt):
            return kit.apply3(sub3(pt, root_t), kit.transpose(root_r))

        # Foot IK across grounded cuts (root-local: Left is +X, Right is -X!)
        l_plant = [hip_x + 1.3 * scale, floor_y, -0.6]
        r_ready = [-hip_x - 1.2 * scale, floor_y, 0.6]
        r_stomp = [-hip_x - 1.5 * scale, floor_y, 3.2]
        l_wide = [hip_x + 2.5 * scale, floor_y, -0.5]
        r_wide = [-hip_x - 2.5 * scale, floor_y, 0.7]
        l_land = [hip_x + 2.6 * scale, floor_y, -6.6]
        r_land = [-hip_x - 2.6 * scale, floor_y, -4.6]

        if t < T_CUT1:
            # Cut 00: Facing goal (+Z) — Left foot (+X) planted firmly; right leg (-X) hikes SKY-HIGH via FK then axe-slams!
            kit.place_foot(joints, "L", f, local(l_plant))
            if t < T_STOMP:
                for name in stomp_leg_names:
                    node_r = next(n["r"] for n in body_nodes if n["name"] == name)
                    joints[name]["r"][f] = author.mul3(author.euler(stomp_euler[name][f]), node_r)
            else:
                u = smooth(span(t, T_STOMP + 0.34, T_CUT1))
                r_pos = lerp3(r_stomp, r_wide, u)
                kit.place_foot(joints, "R", f, local(r_pos), foot_frame=kit.IDENTITY)

        elif t < T_TOEOFF + 0.12:
            # Cut 01 wide stance -> 180° pivot -> DEEP compression crouch -> CONTINUOUS push-off takeoff!
            # Left knee drives smoothly upward starting at T_COMPRESS (NEVER penetrates ground!);
            # Right foot stays planted pushing off the turf until T_TOEOFF, then blends smoothly into FK (ZERO teleport!).
            if t < T_TURN:
                kit.place_foot(joints, "L", f, l_wide)
                kit.place_foot(joints, "R", f, r_wide)
            elif t < T_CUT2:
                u_t = span(t, T_TURN, T_CUT2)
                step_lift = 1.6 * scale * math.sin(math.pi * u_t)
                kit.place_foot(joints, "L", f, [hip_x + 2.2 * scale, floor_y + step_lift * 0.4, -0.4])
                kit.place_foot(joints, "R", f, [-hip_x - 2.2 * scale, floor_y + step_lift, 0.5])
            elif t < T_COMPRESS:
                u_c = smooth(span(t, T_CUT2, T_COMPRESS))
                kit.place_foot(joints, "L", f, [hip_x + lerp(2.2, 1.7, u_c) * scale, floor_y, lerp(-0.4, -0.6, u_c)])
                kit.place_foot(joints, "R", f, [-hip_x - lerp(2.2, 1.6, u_c) * scale, floor_y, lerp(0.5, 0.4, u_c)])
            else:
                # Left leg: smoothly blends from grounded crouch (T_COMPRESS) into high upward knee drive (T_LEAP+)!
                if t < T_LEAP + 0.08:
                    w_l = 1.0 - smooth(span(t, T_COMPRESS, T_LEAP + 0.08))
                    # Lift left foot cleanly UP off the turf as it transitions into FK knee-drive!
                    u_lu = smooth(span(t, T_COMPRESS, T_LEAP + 0.08))
                    kit.place_foot(joints, "L", f, [hip_x + 1.7 * scale, floor_y + 4.2 * scale * u_lu, -0.6 + 2.6 * scale * u_lu], weight=w_l)
                # Right leg: stays firmly planted pushing against the turf until T_TOEOFF (toes leave LAST!),
                # then smoothly blends into FK coil over 0.12 s so boot velocity is 100% continuous!
                w_r = 1.0 if t <= T_TOEOFF else (1.0 - smooth(span(t, T_TOEOFF, T_TOEOFF + 0.12)))
                if w_r > 0.01:
                    u_push = smooth(span(t, T_COMPRESS, T_TOEOFF))
                    r_push_y = max(floor_y, floor_y - root_t[1] + 0.8 * scale * u_push)
                    r_toe = author.euler([42.0 * u_push, 0.0, 0.0])
                    kit.place_foot(joints, "R", f, [-hip_x - 1.6 * scale, r_push_y, 0.4 - 1.2 * scale * u_push],
                                   weight=w_r, foot_frame=r_toe)

        else:
            # Cuts 02-04: Clean anatomical FK bicycle kick AND back-landing already written above (never lands on feet!)
            pass

    # Head gaze: strictly natural neck angles! Zero look_at override during the 180° turn & landing spin-back,
    # and guard look_at so it ONLY blends when the target lies cleanly in front of the chest (never breaks neck!).
    for f in range(FRAMES):
        t = f / KF
        if t < T_STOMP:
            gaze, weight = [0.0, 14.0, 36.0], 0.40
        elif t < T_CUT1:
            u = smooth(span(t, T_STOMP, T_CUT1))
            gaze, weight = [0.0, lerp(14.0, 26.0, u), 32.0], 0.50
        elif t < T_TURN - 0.04:
            gaze, weight = [0.0, 22.0, 36.0], 0.55
        elif t < T_CUT2 + 0.08:
            # Let head turn cleanly WITH the shoulders during the 180° pivot (zero owl-neck!)
            continue
        elif t < T_CUT4:
            # Horizontal-athletic bicycle kick: tuck chin cleanly toward chest (+24°) keeping eyes locked on the ball!
            joints["head"]["r"][f] = author.mul3(author.euler([24.0, 0.0, 0.0]), joints["head"]["r"][f])
            continue
        else:
            # Back-landing on turf: natural chin-lift looking back/up at the dark beam without twisting neck!
            u_l = smooth(span(t, T_LAND, T_LAND + 0.30))
            joints["head"]["r"][f] = author.mul3(author.euler([lerp(-14.0, -24.0, u_l), 0.0, 0.0]), joints["head"]["r"][f])
            continue

        chest_world = author.mul3(author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f]), joints["root"]["r"][f])
        head_pos = kit.world_point(joints, ["head", "chest", "waist", "root"], f)
        to_gaze = kit.unit(sub3(gaze, head_pos))
        chest_fwd = chest_world[6:9]
        # Only track target if comfortably inside the natural forward cone of the shoulders!
        if kit.dot(chest_fwd, to_gaze) > 0.45:
            joints["head"]["r"][f] = kit.blend_rotation(joints["head"]["r"][f], look_at(joints, f, gaze), weight)

    return [joints[node["name"]] for node in body_nodes]


def player_nsbca(body_nodes):
    return author.build_nsbca("pcm", FRAMES, player_track(body_nodes))


# ---------------------------------------------------------------- camera (faithful to all 5 storyboard panels)

def camera_at(t):
    if t < T_CUT1:
        # Cut 00 (Panel 1): Low dramatic angle showcasing the sky-high stomp windup, violent slam & massive shockwave!
        u = span(t, 0.0, T_CUT1)
        slam_punch = pulse(t, T_STOMP + 0.04, 0.04, 0.22)
        j = kit.shake(t * KF, T_STOMP * KF, 4.2, decay=3.2, length=14)
        eye = [lerp(-24.0, -16.0, u) + j[0], lerp(9.0, 6.2, smooth(span(t, T_LIFT, T_STOMP))) + j[1],
               lerp(44.0, 48.0, u) - 5.0 * slam_punch + j[2]]
        look_y = lerp(10.5, 22.0, ease_out(span(t, T_STOMP, T_CUT1), 2.0))
        return eye, [0.0, look_y + 0.4 * j[1], 3.0]

    if t < T_CUT2:
        # Cut 01 (Panel 2): Iconic symmetrical front framing — player centered beneath all 5 purple void swirls!
        u = span(t, T_CUT1, T_CUT2)
        j = kit.shake(t * KF, T_SWIRL0 * KF, 0.7, decay=2.4, length=10)
        eye = [lerp(-3.0, 3.0, smooth(u)) + j[0], lerp(13.5, 16.5, u) + j[1], lerp(58.0, 74.0, ease_out(u, 1.8)) + j[2]]
        return eye, [0.0, lerp(18.5, 22.5, u), -4.0]

    if t < T_CUT3:
        # Cut 02 (Panel 3): Slightly wider dynamic 3/4 shot framing full takeoff, back-to-goal flip & converging orbs!
        u = span(t, T_CUT2, T_CUT3)
        eye = [lerp(48.0, 42.0, smooth(u)), lerp(14.0, 24.0, smooth(u)), lerp(18.0, 16.0, u)]
        return eye, [0.0, lerp(15.0, 27.0, ease_out(u, 1.5)), 2.0]

    if t < T_CUT4:
        # Cut 03 (Panel 4): Slightly wider bicycle-kick framing so full inverted body, boot & warped explosion read cleanly!
        push = ease_in(span(t, T_CUT3, T_IMPACT), 1.8)
        hold_u = smooth(span(t, T_IMPACT, T_CUT4))
        punch = pulse(t, T_IMPACT + 0.02, 0.02, 0.24)
        j = kit.shake(t * KF, T_IMPACT * KF, 4.8, decay=2.4, length=16)
        # Rising pressure-overload camera tremor during the hold right before the beam erupts!
        p_amp = 1.45 * ease_in(span(t, T_IMPACT + 0.14, T_CUT4), 1.4)
        pj = [p_amp * math.sin(t * 92.0), p_amp * 0.8 * math.cos(t * 118.0), p_amp * 0.6 * math.sin(t * 78.0)]
        eye = [lerp(45.0, 38.0, push) - 2.4 * punch - 2.8 * hold_u + j[0] + pj[0],
               lerp(25.0, 29.0, push) + 1.0 * hold_u + j[1] + pj[1],
               lerp(25.0, 21.0, push) - 1.4 * punch - 1.4 * hold_u + j[2] + pj[2]]
        return eye, [0.0, lerp(25.0, 28.5, push) + 0.35 * (j[1] + pj[1]), 3.0]

    # Cut 04 (Panel 5): Opens tightly framing Kabeyama STILL SUSPENDED AT THE MUZZLE as the dark 3D beam blasts
    # directly off his kicking boot and blows him backward in slow-motion, then dollies forward with the roaring beam!
    u = span(t, T_CUT4, T_END)
    j = kit.shake(t * KF, T_CUT4 * KF, 3.6, decay=3.0, length=16)
    surge = ease_in(span(u, 0.34, 1.0), 1.45)
    eye_x = lerp(-38.0, -22.0, smooth(u)) + j[0]
    eye_y = lerp(29.0, 35.0, smooth(u)) + j[1]
    eye_z = lerp(-36.0, -48.0, smooth(span(u, 0.0, 0.34))) + 112.0 * surge + j[2]
    target_z = lerp(42.0, 260.0, smooth(u))
    target_y = lerp(26.0, 16.0, smooth(u))
    return [eye_x, eye_y, eye_z], [0.0, target_y, target_z]


def camera_roll(t):
    keys = [
        (0.00, 0.0), (T_STOMP, -3.5), (T_CUT1 - 0.02, 0.0),
        (T_CUT1, 0.0), (T_CUT2 - 0.02, 0.0),
        (T_CUT2, 4.0), (T_CUT3 - 0.02, -5.0),
        (T_CUT3, -7.5), (T_IMPACT, 6.0), (T_CUT4 - 0.02, 3.0),
        (T_CUT4, -4.0), (T_CUT4 + 0.50, -1.5), (T_END, 0.0),
    ]
    return author.track([(k(a), v) for a, v in keys], FRAMES)[min(FRAMES - 1, k(t))]


# ---------------------------------------------------------------- 3D geometry helpers for effects

VOID_SWIRLS, WARPED_SPACE, VOID_BEAM = 1, 2, 3
EFFECTS = (VOID_SWIRLS, WARPED_SPACE, VOID_BEAM)
HIDDEN = [0.0, 0.0, 0.0]


def square(size=1.0, colour=(1.0, 1.0, 1.0)):
    h = size / 2.0
    return [[((-h, -h, 0), (0, 1), colour), ((h, -h, 0), (1, 1), colour),
             ((h, h, 0), (1, 0), colour), ((-h, h, 0), (0, 0), colour)]]


def ground_quad(size=1.0, colour=(1.0, 1.0, 1.0)):
    """Horizontal quad in XZ plane facing +Y."""
    h = size / 2.0
    return [[((-h, 0, -h), (0, 1), colour), ((h, 0, -h), (1, 1), colour),
             ((h, 0, h), (1, 0), colour), ((-h, 0, h), (0, 0), colour)]]


def strip(colour=(1.0, 1.0, 1.0)):
    """Unit strip along +Y: x -0.5..0.5, y 0..1."""
    return [[((-0.5, 0, 0), (0, 1), colour), ((0.5, 0, 0), (1, 1), colour),
             ((0.5, 1, 0), (1, 0), colour), ((-0.5, 1, 0), (0, 0), colour)]]


def tendril_polygons(length=1.0, width=0.22, segs=7, curve_amp=0.22, twist=0.8, colour=(1.0, 1.0, 1.0)):
    """Crossed-plane curved 3D jagged warped-space tendril radiating along +Y."""
    polys = []
    pts = []
    for i in range(segs + 1):
        u = i / segs
        x = curve_amp * math.sin(u * math.pi * 1.65) * u
        z = curve_amp * 0.75 * math.cos(u * math.pi * 1.4 + twist) * u
        pts.append((x * length, u * length, z * length))
    for plane in range(2):
        ang = plane * (math.pi / 2.0)
        nx, nz = math.cos(ang), math.sin(ang)
        for i in range(segs):
            u0, u1 = i / segs, (i + 1) / segs
            w0 = width * length * (1.0 - 0.65 * u0) * 0.5
            w1 = width * length * (1.0 - 0.65 * u1) * 0.5
            p0, p1 = pts[i], pts[i + 1]
            a0 = (p0[0] - nx * w0, p0[1], p0[2] - nz * w0)
            b0 = (p0[0] + nx * w0, p0[1], p0[2] + nz * w0)
            a1 = (p1[0] - nx * w1, p1[1], p1[2] - nz * w1)
            b1 = (p1[0] + nx * w1, p1[1], p1[2] + nz * w1)
            polys.append([(a0, (0.0, 1.0 - u0), colour), (b0, (1.0, 1.0 - u0), colour),
                          (b1, (1.0, 1.0 - u1), colour), (a1, (0.0, 1.0 - u1), colour)])
    return polys


def beam_width_profile(u, w0, w_mid, w1, rise=0.10, tail=0.78):
    if u <= rise:
        return lerp(w0, w_mid, ease_out(u / rise, 1.6))
    if u >= tail:
        return lerp(w_mid, w1, ((u - tail) / (1.0 - tail)) ** 1.3)
    return w_mid


def capsule_beam_polygons(radius, length, v_rep=4.0, sides=10, nose_rings=3, body_segs=6, tail_segs=2, shade=True):
    """True 3D closed capsule beam along -Z: rounded hemisphere nose (+Z tip) -> thick body -> closed tapered tail,
    with baked directional 3D cylindrical lighting (lit upper ridge, shadowed underbelly) so it reads unmistakably 3D!"""
    # Build (z, r, v_coord) rings from nose tip (z = +radius*1.25) down to closed tail tip (z = -length)
    rings = []
    nose_len = radius * 1.35
    for i in range(nose_rings + 1):
        a = (i / nose_rings) * (math.pi * 0.5)  # 0 = nose tip, pi/2 = equator
        z = nose_len * math.cos(a)
        r = radius * math.sin(a)
        rings.append((z, r, (1.0 - math.cos(a)) * 0.35))
    body_len = length * 0.84
    for i in range(1, body_segs + 1):
        u = i / body_segs
        z = -u * body_len
        r = radius * lerp(1.0, 0.88, u)
        rings.append((z, r, 0.35 + u * v_rep))
    for i in range(1, tail_segs + 1):
        u = i / tail_segs
        z = -body_len - u * (length - body_len)
        r = radius * 0.88 * (1.0 - u)
        rings.append((z, r, 0.35 + v_rep + u * 0.45))

    polys = []
    for s in range(sides):
        a0 = 2.0 * math.pi * s / sides
        a1 = 2.0 * math.pi * (s + 1) / sides
        c0x, c0y = math.cos(a0), math.sin(a0)
        c1x, c1y = math.cos(a1), math.sin(a1)
        u0 = (s / sides) * 2.0
        u1 = ((s + 1) / sides) * 2.0
        # Baked 3D cylindrical directional shading (light from upper-left +Y/-X; deep shadow on bottom underbelly!)
        if shade:
            lit0 = 0.5 + 0.5 * (0.78 * c0y - 0.38 * c0x)
            lit1 = 0.5 + 0.5 * (0.78 * c1y - 0.38 * c1x)
            col0 = (lerp(0.30, 1.00, lit0), lerp(0.24, 0.96, lit0), lerp(0.55, 1.00, lit0))
            col1 = (lerp(0.30, 1.00, lit1), lerp(0.24, 0.96, lit1), lerp(0.55, 1.00, lit1))
        else:
            col0 = col1 = (1.0, 1.0, 1.0)
        for i in range(len(rings) - 1):
            z0, r0, v0 = rings[i]
            z1, r1, v1 = rings[i + 1]
            p00 = (c0x * r0, c0y * r0, z0)
            p10 = (c1x * r0, c1y * r0, z0)
            p11 = (c1x * r1, c1y * r1, z1)
            p01 = (c0x * r1, c0y * r1, z1)
            polys.append([(p00, (u0, v0), col0), (p10, (u1, v0), col1),
                          (p11, (u1, v1), col1), (p01, (u0, v1), col0)])
    return polys


def beam_column_polygons(w0, w_mid, w1, length, v_rep, planes=3, angle_offset=0.0, segs=12,
                         w_amp=0.6, w_freq=2.6, col_head=(1.0, 1.0, 1.0), col_tail=(0.86, 0.72, 1.0)):
    """Volumetric multi-plane thick energy column extending along -Z from its leading head."""
    us = [(i / segs) ** 1.25 for i in range(segs + 1)]
    pts = [
        (w_amp * math.sin(w_freq * u * math.pi) * math.sin(math.pi * u),
         w_amp * 0.7 * math.cos(w_freq * 0.9 * u * math.pi) * math.sin(math.pi * u),
         -u * length)
        for u in us
    ]
    ws = [beam_width_profile(u, w0, w_mid, w1) for u in us]
    cols = [tuple(lerp(a, b, u ** 1.2) for a, b in zip(col_head, col_tail)) for u in us]
    polys = []
    for k_p in range(planes):
        ang = angle_offset + math.pi * k_p / planes
        n = (math.cos(ang), math.sin(ang), 0.0)
        for i in range(segs):
            p0, p1 = pts[i], pts[i + 1]
            v0, v1 = us[i] * v_rep, us[i + 1] * v_rep
            h0, h1 = ws[i] * 0.5, ws[i + 1] * 0.5
            c0, c1 = cols[i], cols[i + 1]
            a0, b0 = add3(p0, scale3(n, -h0)), add3(p0, scale3(n, h0))
            a1, b1 = add3(p1, scale3(n, -h1)), add3(p1, scale3(n, h1))
            polys.append([(a0, (0.0, v0), c0), (b0, (1.0, v0), c0), (b1, (1.0, v1), c1), (a1, (0.0, v1), c1)])
    return polys


def helix_stream_polygons(specs, length, segs=12):
    """Thick crossed-plane 3D spiraling purple/white void ribbons coiling along -Z."""
    us = [(i / segs) ** 1.25 for i in range(segs + 1)]
    polys = []
    for (ang0, r0, r_mid, r1, turns, w_amp, w_freq, w0, w_mid, w1, v_rep, col_head, col_tail) in specs:
        pts, ws, cols = [], [], []
        for u in us:
            rad = beam_width_profile(u, r0, r_mid, r1, rise=0.16, tail=0.76)
            rad += w_amp * math.sin(w_freq * u * math.pi + ang0) * math.sin(math.pi * u)
            ang = ang0 + turns * 2.0 * math.pi * u
            pts.append((rad * math.cos(ang), rad * math.sin(ang), -u * length))
            ws.append(beam_width_profile(u, w0, w_mid, w1, rise=0.14, tail=0.76))
            cols.append(tuple(lerp(a, b, u ** 1.2) for a, b in zip(col_head, col_tail)))
        for i in range(segs):
            p0, p1 = pts[i], pts[i + 1]
            v0, v1 = us[i] * v_rep, us[i + 1] * v_rep
            tangent = kit.unit(sub3(p1, p0))
            ref = [0.0, 1.0, 0.0] if abs(tangent[1]) < 0.9 else [1.0, 0.0, 0.0]
            n1 = kit.unit(kit.cross(tangent, ref))
            n2 = kit.unit(kit.cross(tangent, n1))
            h0, h1 = ws[i] * 0.5, ws[i + 1] * 0.5
            c0, c1 = cols[i], cols[i + 1]
            for n in (n1, n2):
                a0, b0 = add3(p0, scale3(n, -h0)), add3(p0, scale3(n, h0))
                a1, b1 = add3(p1, scale3(n, -h1)), add3(p1, scale3(n, h1))
                polys.append([(a0, (0.0, v0), c0), (b0, (1.0, v0), c0), (b1, (1.0, v1), c1), (a1, (0.0, v1), c1)])
    return polys


def dome_mesh(radius=14.0, bulge=11.0, columns=10, rows=7):
    """Ferocious rounded leading wavefront dome for the front tip of the void beam (+Z forward)."""
    def vertex(i, j):
        u, v = i / columns, j / rows
        nx, ny = 2 * u - 1, 1 - 2 * v
        r2 = min(1.0, nx * nx + ny * ny)
        r = math.sqrt(r2)
        if r > 1e-5:
            scale = math.sin(r * math.pi * 0.5) / r
            x, y = nx * scale * radius, ny * scale * radius
        else:
            x = y = 0.0
        z = bulge * (1.0 - r2) - bulge * 0.35
        return (x, y, z), (u, v), (1.0, 1.0, 1.0)
    return [[vertex(i, j + 1), vertex(i + 1, j + 1), vertex(i + 1, j), vertex(i, j)]
            for j in range(rows) for i in range(columns)]


class Part:
    def __init__(self, name, texture, polygons, poly_id, scroll_v=0.0, max_alpha=29, **material):
        self.name, self.texture, self.polygons, self.poly_id = name, texture, polygons, poly_id
        self.scroll_v, self.max_alpha, self.material = scroll_v, max_alpha, material
        self.t = [[0.0, 0.0, 0.0] for _ in range(FRAMES)]
        self.r = [kit.IDENTITY] * FRAMES
        self.s = [HIDDEN] * FRAMES
        self.alpha = [0] * FRAMES

    def show(self, f, t, r, s, alpha):
        self.t[f], self.r[f] = list(t), r
        self.s[f] = [s, s, s] if isinstance(s, (int, float)) else list(s)
        self.alpha[f] = max(0, min(self.max_alpha, round(alpha)))

    def billboard(self, f, t, eye, size, alpha, spin=0.0):
        self.show(f, t, kit.billboard(t, eye, spin), [size, size, 1.0], alpha)


# ---------------------------------------------------------------- Effect 1: Stomp Shockwave + 5 Spiralling Void Swirls

# Semi-circular arch behind the player (left -> top -> right, matching Panel 2!)
ARCH_ANGLES = [-70.0, -35.0, 0.0, 35.0, 70.0]


def swirl_arch_pos(i):
    ang = math.radians(ARCH_ANGLES[i])
    return [27.0 * math.sin(ang), 18.0 + 23.0 * math.cos(ang), -15.0 - 2.0 * abs(i - 2)]


def swirl_sweep_pos(i, u):
    """Panel 3 curving cascade: all 5 swirls arc cleanly BEHIND & OVER the player's body (zero phasing!) into IMPACT."""
    stagger = i * 0.075
    p = clamp01_local((u - stagger * 0.45) / (1.0 - stagger * 0.45))
    start = swirl_arch_pos(i)
    # Control point sweeps wide & HIGH above/behind the inverting player (never through torso at y~18, z~0!)
    side = -1.0 if i < 2 else (1.0 if i > 2 else -0.45)
    ctrl = [side * (24.0 - 4.0 * abs(i - 2)), 36.0 + 3.5 * abs(i - 2), -14.0 + 2.0 * i]
    inv = 1.0 - p
    x = inv * inv * start[0] + 2.0 * inv * p * ctrl[0] + p * p * IMPACT[0]
    y = inv * inv * start[1] + 2.0 * inv * p * ctrl[1] + p * p * IMPACT[1]
    z = inv * inv * start[2] + 2.0 * inv * p * ctrl[2] + p * p * IMPACT[2]
    # Tight inward spiral right around IMPACT (well above player torso!)
    if p > 0.62:
        sp = (p - 0.62) / 0.38
        ang = i * 1.2566 + sp * 4.2
        rad = 6.5 * (1.0 - sp)
        x += rad * math.cos(ang)
        y += abs(rad * math.sin(ang)) * 0.8 + 1.5 * (1.0 - sp)
    return [x, y, z]


def clamp01_local(v):
    return 0.0 if v < 0.0 else (1.0 if v > 1.0 else v)


def void_swirls_effect(eyes):
    shock_ground = Part("shock_gnd", "dl_shock_ring", ground_quad(1.0), 10)
    shock_inner = Part("shock_in", "dl_shock_ring", ground_quad(1.0), 11)
    launch_ring = Part("launch_rng", "dl_shock_ring", ground_quad(1.0), 12)
    launch_glow = Part("launch_glw", "dl_glow", square(1.0), 13)
    dusts = [Part(f"dust{i}", "dl_dust", square(1.0), 14 + i) for i in range(4)]

    swirls = [Part(f"swirl{i}", "dl_swirl", square(1.0), 18 + i) for i in range(5)]
    halos = [Part(f"shalo{i}", "dl_shock_ring", square(1.0), 23 + i) for i in range(5)]
    trails = [Part(f"strail{i}", "dl_tendril", strip((0.88, 0.72, 1.0)), 28 + i) for i in range(5)]
    motes = [Part(f"mote{i}", "dl_shard", square(1.0), 33 + (i % 4)) for i in range(8)]

    for f in range(FRAMES):
        t = f / KF
        eye = eyes[f]
        b = ball_path(t)

        # Cut 00: MASSIVE earth-shattering bluish-purple void shockwave launching the ball!
        if T_STOMP <= t <= T_STOMP + 0.72:
            u = span(t, T_STOMP, T_STOMP + 0.68)
            r_outer = lerp(6.0, 68.0, ease_out(u, 2.1))
            shock_ground.show(f, [-1.5, 0.45, 3.2], kit.yaw(180.0 * u), [r_outer, 1.0, r_outer], 29 * (1.0 - u) ** 1.0)
            u2 = span(t, T_STOMP + 0.04, T_STOMP + 0.56)
            if 0.0 < u2 < 1.0:
                r_in = lerp(5.0, 48.0, ease_out(u2, 1.9))
                shock_inner.show(f, [-1.5, 0.75, 3.2], kit.yaw(-220.0 * u2), [r_in, 1.0, r_in], 29 * (1.0 - u2))
            # Dramatic upward void shock-ring + bright blast glow under the ball as it rockets skyward!
            u3 = span(t, T_STOMP, T_STOMP + 0.54)
            if u3 < 1.0:
                ry = lerp(1.2, b[1] - 1.5, ease_out(u3, 1.7))
                rr = lerp(6.0, 24.0, ease_out(u3, 1.7))
                launch_ring.show(f, [BALL_REST[0], ry, BALL_REST[2]], kit.yaw(300.0 * u3), [rr, 1.0, rr], 29 * (1.0 - u3))
                launch_glow.billboard(f, [-1.0, 4.0 + 6.0 * u3, 4.5], eye, lerp(18.0, 38.0, u3), 29 * (1.0 - u3) ** 1.2)

            for i, part in enumerate(dusts):
                ang = math.radians(i * 90.0 + 35.0)
                dist = 4.0 + 16.0 * ease_out(u, 1.9)
                pos = [-1.5 + math.cos(ang) * dist, 2.2 + 7.5 * ease_out(u, 1.9), 3.2 + math.sin(ang) * dist]
                part.billboard(f, pos, eye, lerp(7.0, 18.0, ease_out(u, 1.9)), 27 * (1.0 - u) ** 1.2, 95.0 * u * (1 if i % 2 else -1))

        # Ambient dark-purple wisps rising with the launched ball in Cuts 00-02
        if T_STOMP + 0.05 <= t < T_CUT3:
            for i, part in enumerate(motes):
                cycle = 0.55 + 0.07 * (i % 3)
                age = ((t - T_STOMP) / cycle + i / len(motes)) % 1.0
                ang = i * 2.39996 + 3.2 * age
                rad = 3.2 + 5.5 * (1.0 - age) if t < T_CUT2 else 6.0 * (1.0 - age) + 1.5
                pos = add3(b, [math.cos(ang) * rad, (age - 0.5) * 9.0, math.sin(ang) * rad])
                part.billboard(f, pos, eye, (1.8 + 1.8 * (1.0 - age)), 26 * math.sin(math.pi * age), 240.0 * t + i * 45)

        # Cuts 01-03: The FIVE spiralling black-cored bluish-purple void swirls!
        # They stay in the arch until T_LEAP, then accelerate rapidly so they COMPLETE merging right at T_IMPACT!
        if T_SWIRL0 <= t <= T_IMPACT + 0.02:
            for i in range(5):
                born = T_SWIRL0 + i * SWIRL_STEP
                if t < born:
                    continue
                pop = ease_out(span(t, born, born + 0.16), 2.5)
                if t < T_LEAP:
                    pos = swirl_arch_pos(i)
                    pos[1] += 0.9 * math.sin(t * 4.5 + i * 1.1)
                    sz = 13.8 * pop * (1.0 + 0.06 * math.sin(t * 8.0 + i))
                    alpha = 29 * pop
                else:
                    # Accelerate inward from T_LEAP -> T_IMPACT so the merge finishes at the EXACT moment of kick impact!
                    u_raw = span(t, T_LEAP, T_IMPACT)
                    u_sw = ease_in(u_raw, 1.35)
                    pos = swirl_sweep_pos(i, u_sw)
                    prev = swirl_sweep_pos(i, max(0.0, u_sw - 0.14))
                    merge_fade = 1.0 - smooth(span(u_raw, 0.84, 1.0))
                    sz = lerp(13.8, 5.0, ease_in(u_raw, 1.6))
                    alpha = 29 * merge_fade
                    if u_sw > 0.04 and merge_fade > 0.05:
                        seg = sub3(pos, prev)
                        seg_len = math.sqrt(kit.dot(seg, seg))
                        if seg_len > 0.5:
                            trails[i].show(f, prev, kit.ribbon(prev, pos, eye),
                                           [lerp(5.5, 2.8, u_sw), seg_len * 1.35, 1.0],
                                           24 * smooth(span(u_sw, 0.04, 0.16)) * merge_fade)

                spin_dir = 1.0 if i % 2 == 0 else -1.0
                if alpha > 0.5:
                    swirls[i].billboard(f, pos, eye, sz, alpha, spin_dir * (280.0 * (t - born) + i * 52.0))
                    halos[i].billboard(f, pos, eye, sz * 1.24, alpha * 0.72, -spin_dir * (190.0 * (t - born) + i * 35.0))

    return [shock_ground, shock_inner, launch_ring, launch_glow] + dusts + swirls + halos + trails + motes


# ---------------------------------------------------------------- Effect 2: Combined Evil Warped Space (Cut 03)

def warped_space_effect(eyes):
    warp_veil = Part("warp_veil", "dl_glow", square(1.0, (0.55, 0.25, 0.85)), 40)
    warp_core = Part("warp_core", "dl_warped_core", square(1.0), 41)
    plane_a = Part("warp_pla", "dl_swirl", square(1.0), 42)
    plane_b = Part("warp_plb", "dl_swirl", square(1.0), 43)
    # 8 jagged 3D dark-purple warped-space tendrils radiating wildly around the singularity (Panel 4!)
    tendril_dirs = [
        (0.0, 0.0, 22.0), (0.0, 48.0, 68.0), (0.0, 95.0, 118.0), (0.0, 140.0, 162.0),
        (0.0, 190.0, -142.0), (0.0, 235.0, -96.0), (0.0, 285.0, -48.0), (0.0, 328.0, -16.0),
    ]
    tendrils = [
        Part(f"tend{i}", "dl_tendril",
             tendril_polygons(length=1.0, width=0.22 + 0.04 * (i % 2), segs=6,
                              curve_amp=0.24 + 0.06 * (i % 3), twist=i * 0.9),
             44 + i)
        for i in range(8)
    ]
    imp_ring0 = Part("impr0", "dl_shock_ring", square(1.0), 52)
    imp_ring1 = Part("impr1", "dl_shock_ring", square(1.0), 53)
    imp_ring2 = Part("impr2", "dl_shock_ring", square(1.0), 54)
    imp_flash = Part("impfl", "dl_glow", square(1.0, (1.0, 0.90, 1.0)), 55)
    implodes = [Part(f"impl{i}", "dl_shard", square(1.0), 56 + (i % 4)) for i in range(10)]
    # Explosive radial anime hit-spark rays & 4-point impact flash stars bursting outward on T_IMPACT!
    rays = [Part(f"iray{i}", "dl_tendril", strip((1.0, 0.94, 1.0) if i % 2 == 0 else (0.78, 0.62, 1.0)),
                 60 + (i % 4)) for i in range(10)]
    istars = [Part(f"istar{i}", "dl_star", square(1.0), 60 + (i % 4)) for i in range(8)]

    # Warped space builds rapidly as the 5 orbs collide in Cut 03, reaching full evil fusion at the EXACT beat T_IMPACT!
    t_warp_start = T_CUT3 - 0.02
    for f in range(FRAMES):
        t = f / KF
        eye = eyes[f]
        if t < t_warp_start or f > k(T_CUT4):
            continue

        fuse = ease_in(span(t, t_warp_start, T_IMPACT), 1.35)
        swallow = smooth(span(t, T_IMPACT - 0.05, T_IMPACT + 0.06))
        imp_spike = pulse(t, T_IMPACT + 0.04, 0.03, 0.30)
        # Rising pressure overload during the hit-stop hold (T_IMPACT -> T_CUT4): core compresses then SWELLS HUGE!
        press_u = span(t, T_IMPACT, T_CUT4)
        overload = ease_in(press_u, 1.55)
        post_fade = 1.0

        throb = 1.0 + (0.12 + 0.14 * overload) * math.sin(t * (28.0 + 36.0 * overload)) + 0.06 * math.cos(t * 46.0)
        # Brief crush pinch on T_IMPACT, then massive unstable swelling up to critical mass at T_CUT4!
        pinch = 1.0 - 0.22 * pulse(t, T_IMPACT + 0.06, 0.05, 0.16) + 0.65 * overload
        core_sz = lerp(6.0, 22.0, fuse) * throb * lerp(1.0, 1.35, swallow) * pinch
        trem_pos = add3(IMPACT, [0.85 * overload * math.sin(t * 110.0),
                                 0.85 * overload * math.cos(t * 135.0), 0.0]) if t >= T_IMPACT else IMPACT
        if t < T_CUT4:
            # Dark sinister void backdrop glow behind the warped space
            warp_veil.billboard(f, sub3(trem_pos, scale3(kit.unit(sub3(eye, trem_pos)), 2.5)),
                                eye, core_sz * (2.15 + 0.70 * max(imp_spike, overload)), 26 * fuse * post_fade, 30.0 * t)
        warp_core.billboard(f, trem_pos, eye, core_sz, 29 * fuse * post_fade, -195.0 * (t - T_CUT3) - 240.0 * overload)

        # Two tilted 3D counter-rotating vortex planes give true volumetric depth to the warped space!
        rot_a = author.euler([28.0 + 18.0 * math.sin(t * 5.0), 35.0 * (t - T_CUT3), 240.0 * (t - T_CUT3) + 280.0 * overload])
        rot_b = author.euler([-34.0 + 14.0 * math.cos(t * 6.0), -42.0 * (t - T_CUT3) + 65.0, -290.0 * (t - T_CUT3) - 320.0 * overload])
        plane_a.show(f, trem_pos, rot_a, [core_sz * 1.18, core_sz * 1.18, 1.0], 25 * fuse * post_fade)
        plane_b.show(f, trem_pos, rot_b, [core_sz * 0.96, core_sz * 0.96, 1.0], 23 * fuse * post_fade)

        # 8 writhing jagged dark-purple & black warped-space tendrils violently spiking outward on T_IMPACT & overload!
        for i, part in enumerate(tendrils):
            rx, ry, rz = tendril_dirs[i]
            wiggle = (18.0 + 14.0 * overload) * math.sin(t * (18.0 + 16.0 * overload) + i * 1.3)
            r_t = author.euler([rx + wiggle * 0.6, ry + 65.0 * (t - T_CUT3), rz + wiggle])
            boost = 1.0 + 0.65 * max(imp_spike, overload)
            t_len = lerp(7.0, 23.0, fuse) * (0.82 + 0.25 * math.sin(t * 19.0 + i * 2.1)) * boost
            t_wid = lerp(7.0, 17.0, fuse) * (1.0 + 0.35 * max(imp_spike, overload))
            part.show(f, trem_pos, r_t, [t_wid, t_len, t_wid], 28 * fuse * post_fade)

        to_eye = kit.unit(sub3(eye, trem_pos))
        right = kit.unit(kit.cross([0.0, 1.0, 0.0], to_eye))
        up = kit.cross(to_eye, right)

        # Pre-impact: void shards sucked inward; AT T_IMPACT: supersonic outward shrapnel burst + overload sparks!
        if t < T_IMPACT:
            for i, part in enumerate(implodes):
                cycle = 0.34 + 0.04 * (i % 3)
                age = ((t - T_CUT3) / cycle + i / len(implodes)) % 1.0
                ang = i * 2.39996 + 2.6 * age
                rad = (22.0 + 5.0 * math.sin(i * 1.9)) * ((1.0 - age) ** 1.45) + 2.0
                pos = add3(IMPACT, add3(scale3(right, math.cos(ang) * rad), scale3(up, math.sin(ang) * rad)))
                part.billboard(f, pos, eye, (2.2 + 2.4 * (1.0 - age)) * fuse, 28 * math.sin(math.pi * age) * fuse,
                               math.degrees(ang) + 90.0)
        else:
            # Two waves during the 0.70 s hold: primary boot-impact detonation (0..0.44 s), then critical-mass flare!
            u_b = span(t, T_IMPACT, T_IMPACT + 0.44)
            u_b2 = span(t, T_IMPACT + 0.36, T_CUT4 + 0.02)
            for i, part in enumerate(implodes):
                wave = u_b if (u_b < 1.0 or i % 2 == 0) else u_b2
                ang = i * 0.6283 + 0.18 * (i % 3) + (0.35 if wave is u_b2 else 0.0)
                z_bias = 0.45 * math.sin(i * 2.1)
                dir3 = kit.unit(add3(add3(scale3(right, math.cos(ang)), scale3(up, math.sin(ang))), scale3(to_eye, z_bias)))
                spd = 38.0 + 20.0 * ((i * 7) % 5) / 4.0
                rad = 2.5 + spd * ease_out(wave, 2.3)
                pos = add3(trem_pos, scale3(dir3, rad))
                sz = lerp(5.8, 2.6, wave) * (1.18 if i % 2 == 0 else 0.92)
                part.billboard(f, pos, eye, sz, 29 * (1.0 - wave) ** 0.85, math.degrees(ang) + 240.0 * wave)

            # 10 razor-sharp radial anime hit-spark blast rays exploding on T_IMPACT & pulsing on pressure overload!
            for i, part in enumerate(rays):
                u_r = u_b if u_b < 0.92 else span(t, T_PRESSURE - 0.08, T_CUT4 + 0.04)
                ang = i * (2.0 * math.pi / len(rays)) + 0.12 * (i % 2) + (0.28 if u_b >= 0.92 else 0.0)
                z_bias = 0.30 * math.cos(i * 1.7)
                dir3 = kit.unit(add3(add3(scale3(right, math.cos(ang)), scale3(up, math.sin(ang))), scale3(to_eye, z_bias)))
                r_in = lerp(2.0, 24.0, ease_out(u_r, 1.8))
                r_out = lerp(18.0, 62.0 + 14.0 * (i % 3), ease_out(u_r, 2.6))
                p0 = add3(trem_pos, scale3(dir3, r_in))
                p1 = add3(trem_pos, scale3(dir3, r_out))
                seg_len = max(1.0, r_out - r_in)
                wid = lerp(6.4, 1.8, u_r) * (1.2 if i % 2 == 0 else 0.85)
                part.show(f, p0, kit.ribbon(p0, p1, eye), [wid, seg_len, 1.0], 29 * (1.0 - u_r) ** 0.95)

            # 8 blazing 4-point impact burst stars snapping outward across the impact zone!
            for i, part in enumerate(istars):
                u_s = u_b if u_b < 0.92 else u_b2
                ang = i * (2.0 * math.pi / len(istars)) + 0.39 + (0.25 if u_b >= 0.92 else 0.0)
                rad = lerp(5.0, 42.0 + 10.0 * (i % 2), ease_out(u_s, 2.5))
                pos = add3(trem_pos, add3(scale3(right, math.cos(ang) * rad), scale3(up, math.sin(ang) * rad)))
                tw = 0.75 + 0.25 * math.sin(t * 52.0 + i * 1.5)
                part.billboard(f, pos, eye, lerp(13.5, 4.5, u_s) * tw, 29 * (1.0 - u_s) ** 0.9, 180.0 * u_s + i * 30.0)

        # Blinding detonation flash + triple multi-axis 3D shockwave rings on T_IMPACT & critical-mass overload!
        if T_IMPACT <= t <= T_IMPACT + 0.44:
            u = span(t, T_IMPACT, T_IMPACT + 0.44)
            imp_ring0.billboard(f, trem_pos, eye, lerp(8.0, 74.0, ease_out(u, 2.4)), 29 * (1.0 - u) ** 0.95, 160.0 * u)
            imp_ring1.show(f, trem_pos, author.euler([55.0, 25.0, 180.0 * u]),
                           [lerp(10.0, 82.0, ease_out(u, 2.3))] * 2 + [1.0], 29 * (1.0 - u) ** 1.0)
            imp_flash.billboard(f, trem_pos, eye, lerp(56.0, 18.0, ease_out(u, 1.6)), 29 * (1.0 - u) ** 1.15, -95.0 * u)
        elif t > T_IMPACT + 0.44:
            # Final critical-mass overload flash building right into Cut 04 beam eruption!
            u_ov = span(t, T_IMPACT + 0.44, T_CUT4)
            imp_ring0.billboard(f, trem_pos, eye, lerp(10.0, 72.0, ease_out(u_ov, 2.0)), 29 * (1.0 - 0.35 * u_ov), -190.0 * u_ov)
            imp_flash.billboard(f, trem_pos, eye, lerp(18.0, 62.0, ease_in(u_ov, 1.4)), 29 * smooth(u_ov), 120.0 * u_ov)
        if T_IMPACT + 0.05 <= t <= T_IMPACT + 0.56:
            u2 = span(t, T_IMPACT + 0.05, T_IMPACT + 0.56)
            imp_ring2.show(f, trem_pos, author.euler([-48.0, -35.0, -170.0 * u2]),
                           [lerp(8.0, 78.0, ease_out(u2, 2.1))] * 2 + [1.0], 28 * (1.0 - u2))

    return ([warp_veil, warp_core, plane_a, plane_b] + tendrils
            + [imp_ring0, imp_ring1, imp_ring2, imp_flash] + implodes + rays + istars)


# ---------------------------------------------------------------- Effect 3: Deep Purple White-Speckled Beam (Cut 04)

BEAM_MAX_LEN = 250.0


def void_beam_effect(eyes):
    # TRUE 3D VOLUMETRIC ANIME CANNON BEAM:
    #   1. 100% OPAQUE 3D vertex-shaded closed capsule core (writes Z-buffer, lit top / shadowed underbelly,
    #      rounded 3D hemisphere blast nose, closed tapered tail — ZERO hollow seams!)
    #   2. Counter-rotating 3D translucent outer speckled plasma capsule (1.22x radius -> real 3D parallax!)
    #   3. Two Z-occluded 3D helical energy ribbons spiralling AROUND the solid opaque core (passing in front & behind!)
    #   4. 5 receding 3D circular Mach shock-rings rushing along the beam shaft in true 3D perspective!
    #   5. Muzzle warped portal + expanding shock-rings + flying 3D outer shards & 4-point white stars!
    core_3d = Part("core_3d", "dl_beam_core3d",
                   capsule_beam_polygons(radius=10.5, length=BEAM_MAX_LEN, v_rep=4.2, sides=10, shade=True),
                   10, scroll_v=-4.4, max_alpha=31, repeat=(True, True))
    sheath_3d = Part("sheath_3d", "dl_beam_speckles",
                     capsule_beam_polygons(radius=13.2, length=BEAM_MAX_LEN, v_rep=4.8, sides=10, shade=False),
                     11, scroll_v=-6.0, repeat=(True, True))
    aura_3d = Part("aura_3d", "dl_beam_rim",
                   capsule_beam_polygons(radius=15.8, length=BEAM_MAX_LEN, v_rep=3.6, sides=8, shade=False),
                   12, scroll_v=-3.4, repeat=(True, True))

    # Z-occluded 3D helices wrapping physically around the opaque core cylinder!
    helix_a_specs = [
        (math.radians(a), 11.8, 13.8, 7.0, 2.6, 0.6, 2.4, 5.2, 7.6, 4.0, 5.0, (1.0, 0.98, 1.0), (0.76, 0.68, 1.0))
        for a in (0, 180)
    ]
    helix_a = Part("helix_a", "dl_beam_speckles", helix_stream_polygons(helix_a_specs, BEAM_MAX_LEN, segs=9),
                   13, scroll_v=-5.2, repeat=(False, True))
    helix_b_specs = [
        (math.radians(a), 12.6, 15.0, 8.0, -2.2, 0.7, 2.2, 4.8, 7.0, 3.6, 4.5, (0.86, 0.80, 1.0), (0.52, 0.42, 0.94))
        for a in (90, 270)
    ]
    helix_b = Part("helix_b", "dl_beam_rim", helix_stream_polygons(helix_b_specs, BEAM_MAX_LEN, segs=9),
                   14, scroll_v=-3.8, repeat=(False, True))

    # 5 true 3D perspective Mach shock-rings sliding back along the beam shaft!
    mach_rings = [Part(f"mach{i}", "dl_shock_ring", square(1.0), 15 + i) for i in range(5)]

    # Lingering black-cored warped muzzle rift, blinding muzzle flash & expanding impact rings at IMPACT!
    muzzle_core = Part("muz_core", "dl_warped_core", square(1.0), 20)
    muzzle_flash = Part("muz_fl", "dl_glow", square(1.0, (1.0, 0.90, 1.0)), 21)
    muzzle_r0 = Part("muz_r0", "dl_shock_ring", square(1.0), 22)
    muzzle_r1 = Part("muz_r1", "dl_shock_ring", square(1.0), 23)
    # Explosive muzzle blast streaks & shrapnel bursting out of IMPACT right off Kabeyama's boot!
    mrays = [Part(f"mray{i}", "dl_tendril", strip((1.0, 0.94, 1.0) if i % 2 == 0 else (0.76, 0.62, 1.0)),
                  24 + (i % 4)) for i in range(8)]
    mbust = [Part(f"mbst{i}", "dl_star" if i % 2 == 0 else "dl_shard", square(1.0), 28 + (i % 4)) for i in range(8)]

    # 10 flying outer void shards + 6 twinkling 4-point white stars flanking the 3D beam!
    shards = [Part(f"shard{i}", "dl_shard", square(1.0), 32 + (i % 6)) for i in range(10)]
    stars = [Part(f"star{i}", "dl_star", square(1.0), 38 + (i % 4)) for i in range(6)]
    land_dusts = [Part(f"ldust{i}", "dl_dust", square(1.0), 42 + i) for i in range(4)]

    rot_beam = kit.aim(BEAM_DIR)
    across = kit.unit(kit.cross([0.0, 1.0, 0.0], BEAM_DIR))
    up_b = kit.cross(BEAM_DIR, across)

    # Because eff3 is frame-sliced to Cut 04 only (Cut 03 plays pure-hidden frame 0!), we start cleanly right on k(T_CUT4)!
    for f in range(k(T_CUT4), FRAMES):
        t = f / KF
        eye = eyes[f]
        dt = t - T_CUT4
        vis = smooth(span(dt, 0.0, 0.05))

        # Beam erupts DIRECTLY out of IMPACT (right off his kicking boot!) and hurtles downfield toward the distant goal!
        beam_origin = IMPACT
        head_dist = 18.0 + 104.0 * dt + 4.5 * dt * dt
        tail_dist = max(0.0, head_dist - BEAM_MAX_LEN)
        head_pos = add3(beam_origin, scale3(BEAM_DIR, head_dist))

        len_s = min(1.0, max(0.08, head_dist / BEAM_MAX_LEN))
        rad_s = lerp(0.74, 1.06, ease_out(span(dt, 0.0, 0.16), 1.8)) + 0.04 * math.sin(t * 32.0)

        # Keep baked top/bottom 3D directional lighting world-aligned on core_3d (no Z-spin flipping shadow upside-down!)
        core_3d.show(f, head_pos, rot_beam, [rad_s, rad_s, len_s], 31)
        sheath_3d.show(f, head_pos, author.mul3(author.euler([0, 0, 115.0 * dt]), rot_beam),
                       [rad_s, rad_s, len_s], 26 * vis)
        aura_3d.show(f, head_pos, author.mul3(author.euler([0, 0, -70.0 * dt]), rot_beam),
                     [rad_s, rad_s, len_s], 18 * vis)
        helix_a.show(f, head_pos, author.mul3(author.euler([0, 0, 185.0 * dt]), rot_beam),
                     [rad_s, rad_s, len_s], 28 * vis)
        helix_b.show(f, head_pos, author.mul3(author.euler([0, 0, -145.0 * dt]), rot_beam),
                     [rad_s, rad_s, len_s], 24 * vis)

        # 5 true 3D Mach shock-rings rushing down the beam shaft in perspective!
        for i, part in enumerate(mach_rings):
            age = (dt * 1.9 + i / len(mach_rings)) % 1.0
            d_ring = lerp(head_dist - 8.0, tail_dist + 12.0, age)
            if d_ring < 4.0:
                continue
            r_pos = add3(IMPACT, scale3(BEAM_DIR, d_ring))
            r_sz = lerp(26.0, 44.0, ease_out(age, 1.6)) * rad_s
            part.show(f, r_pos, author.mul3(author.euler([0, 0, (180 if i % 2 else -180) * age]), rot_beam),
                      [r_sz, r_sz, 1.0], 26 * math.sin(math.pi * age) * vis)

        # Lingering black-cored warped muzzle rift, detonation flash & expanding shock-rings at IMPACT!
        if dt < 1.10:
            u_m = span(dt, 0.0, 1.10)
            muzzle_core.billboard(f, IMPACT, eye, lerp(30.0, 11.0, u_m), 29 * (1.0 - u_m) ** 1.1, -220.0 * dt)
        if dt < 0.34:
            u_mf = span(dt, 0.0, 0.34)
            muzzle_flash.billboard(f, IMPACT, eye, lerp(54.0, 16.0, ease_out(u_mf, 1.8)), 29 * (1.0 - u_mf) ** 1.3, 95.0 * u_mf)
        if dt < 0.48:
            u_r0 = span(dt, 0.0, 0.48)
            muzzle_r0.show(f, IMPACT, author.mul3(author.euler([0, 0, 140.0 * u_r0]), rot_beam),
                           [lerp(14.0, 72.0, ease_out(u_r0, 2.2))] * 2 + [1.0], 29 * (1.0 - u_r0))
        if 0.06 <= dt < 0.58:
            u_r1 = span(dt, 0.06, 0.58)
            muzzle_r1.show(f, add3(IMPACT, scale3(BEAM_DIR, 14.0)),
                           author.mul3(author.euler([0, 0, -160.0 * u_r1]), rot_beam),
                           [lerp(12.0, 66.0, ease_out(u_r1, 2.1))] * 2 + [1.0], 28 * (1.0 - u_r1))

        # Explosive muzzle blast rays & radial spark shrapnel tearing outward off Kabeyama's boot as the beam erupts!
        if dt < 0.52:
            u_mr = span(dt, 0.0, 0.52)
            for i, part in enumerate(mrays):
                ang = i * (2.0 * math.pi / len(mrays)) + 0.25
                fwd_k = 0.55 if i % 2 == 0 else -0.20
                dir3 = kit.unit(add3(add3(scale3(across, math.cos(ang)), scale3(up_b, math.sin(ang))),
                                     scale3(BEAM_DIR, fwd_k)))
                r_in = lerp(4.0, 26.0, ease_out(u_mr, 1.7))
                r_out = lerp(22.0, 68.0 + 12.0 * (i % 2), ease_out(u_mr, 2.5))
                p0 = add3(IMPACT, scale3(dir3, r_in))
                p1 = add3(IMPACT, scale3(dir3, r_out))
                part.show(f, p0, kit.ribbon(p0, p1, eye),
                          [lerp(6.4, 1.8, u_mr), max(1.0, r_out - r_in), 1.0], 29 * (1.0 - u_mr) ** 1.1)
        if dt < 0.72:
            u_mb = span(dt, 0.0, 0.72)
            for i, part in enumerate(mbust):
                ang = i * (2.0 * math.pi / len(mbust)) + 0.52
                fwd_k = 0.65 if i % 3 != 0 else -0.35
                dir3 = kit.unit(add3(add3(scale3(across, math.cos(ang)), scale3(up_b, math.sin(ang))),
                                     scale3(BEAM_DIR, fwd_k)))
                rad = lerp(6.0, 52.0 + 16.0 * (i % 3), ease_out(u_mb, 2.3))
                pos = add3(IMPACT, scale3(dir3, rad))
                sz = lerp(11.0 if i % 2 == 0 else 6.8, 3.0, u_mb)
                part.billboard(f, pos, eye, sz, 29 * (1.0 - u_mb) ** 1.0, 220.0 * u_mb + i * 40.0)

        # 10 flying outer void shards streaking alongside the 3D beam!
        for i, part in enumerate(shards):
            cycle = 0.50 + 0.05 * (i % 4)
            age = (dt / cycle + i / len(shards)) % 1.0
            along = lerp(tail_dist + 8.0, head_dist - 6.0, (1.0 - age * 0.72 + (i % 5) * 0.14) % 1.0)
            ang = i * 2.39996 + 1.2 * dt
            radial = 16.5 + 8.0 * (0.4 + 0.6 * ((i * 7) % 5) / 4.0) + 4.0 * ease_out(age, 1.5)
            base_pt = add3(IMPACT, scale3(BEAM_DIR, along))
            pos = add3(base_pt, add3(scale3(across, math.cos(ang) * radial), scale3(up_b, math.sin(ang) * radial)))
            tip = add3(pos, scale3(BEAM_DIR, 12.0 + 7.0 * (i % 3)))
            part.show(f, pos, kit.ribbon(pos, tip, eye),
                      [2.8 + 1.2 * (i % 2), 14.0 + 9.0 * (i % 3), 1.0],
                      28 * math.sin(math.pi * age) * vis)

        # 6 crisp 4-point white cosmic star sparkles flanking the 3D beam!
        for i, part in enumerate(stars):
            cycle = 0.60 + 0.08 * (i % 3)
            age = (dt / cycle + i / len(stars)) % 1.0
            along = lerp(tail_dist + 16.0, head_dist - 10.0, ((i * 0.29 + dt * 0.65) % 1.0))
            ang = i * 1.9 + 0.8 * dt
            radial = 15.0 + 11.0 * ((i % 3) / 2.0)
            base_pt = add3(IMPACT, scale3(BEAM_DIR, along))
            pos = add3(base_pt, add3(scale3(across, math.cos(ang) * radial), scale3(up_b, math.sin(ang) * radial)))
            twinkle = 0.55 + 0.45 * math.sin(t * 28.0 + i * 2.1)
            part.billboard(f, pos, eye, (5.5 + 3.5 * (i % 2)) * twinkle, 29 * math.sin(math.pi * age) * vis, 60.0 * t)

        # Athletic turf landing dust puffs right around Kabeyama's slow-mo back-landing spot (-17.5 Z)!
        if T_LAND <= t <= T_LAND + 0.48:
            u_ld = span(t, T_LAND, T_LAND + 0.48)
            for i, part in enumerate(land_dusts):
                ang = math.radians(i * 90.0 + 45.0)
                dist = 3.5 + 10.0 * ease_out(u_ld, 2.0)
                pos = [1.5 + math.cos(ang) * dist, 1.5 + 4.2 * ease_out(u_ld, 2.0), -17.5 + math.sin(ang) * dist]
                part.billboard(f, pos, eye, lerp(5.0, 14.0, ease_out(u_ld, 2.0)), 24 * (1.0 - u_ld) ** 1.3, 70.0 * u_ld)

    return ([core_3d, sheath_3d, aura_3d, helix_a, helix_b] + mach_rings
            + [muzzle_core, muzzle_flash, muzzle_r0, muzzle_r1] + mrays + mbust + shards + stars + land_dusts)


# ---------------------------------------------------------------- build effect, motion, ball & camera pacs

def clips(suffix):
    return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)


def effect_files(code, parts, active_cuts):
    """Build effect pac files sliced strictly to `active_cuts` (+ 1 pure-hidden frame 0 for inactive cuts),
    cutting DS effect RAM in half so rich impact explosions & the 3D beam ALWAYS load with huge headroom!"""
    from effects import nsbma, nsbta
    from nitro import effectmodel

    active_set = set(active_cuts)
    frame_map = [None]  # local frame 0 = pure-hidden frame (used by all inactive cuts)
    ctb_ranges = []
    for nn, start, end in CUTS:
        if nn in active_set:
            loc_start = len(frame_map)
            frame_map.extend(range(start, end + 1))
            ctb_ranges.append((f"{nn}_ef", loc_start, len(frame_map) - 1))
        else:
            ctb_ranges.append((f"{nn}_ef", 0, 0))
    n_frames = len(frame_map)

    name = f"eff{code:08d}"
    textures = art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(name, [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
                                      "alpha": p.max_alpha, **p.material} for p in parts], textures)
    joints = [{"t": [[0.0, 0.0, 0.0]] * n_frames, "r": [kit.IDENTITY] * n_frames}]
    for p in parts:
        joints.append({
            "t": [[0.0, 0.0, 0.0] if gf is None else p.t[gf] for gf in frame_map],
            "r": [kit.IDENTITY if gf is None else p.r[gf] for gf in frame_map],
            "s": [HIDDEN if gf is None else p.s[gf] for gf in frame_map],
        })
    motion = author.build_nsbca("eff", n_frames, joints)

    def const(value):
        return {"info": 0x2000 | n_frames, "const": value}

    materials = [{
        "name": p.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF), "specular": const(0),
        "emission": const(0),
        "alpha": {"info": n_frames, "data": [0 if gf is None else p.alpha[gf] for gf in frame_map]},
    } for p in parts]
    fades = nsbma.encode({"format": "nsbma", "version": 1,
                          "anims": [{"name": name, "frames": n_frames, "flag": 1, "materials": materials}]})
    ta_mats = []
    for p in parts:
        if p.scroll_v != 0.0:
            data = [0 if gf is None else round((p.scroll_v * (gf / KF)) * 4096) for gf in frame_map]
            ta_mats.append({
                "name": p.name,
                "scaleS": {"last": n_frames, "flags": 48, "const": 4096},
                "scaleT": {"last": n_frames, "flags": 48, "const": 4096},
                "rotation": {"last": n_frames, "flags": 32, "const": 0x10000000},
                "transS": {"last": n_frames, "flags": 48, "const": 0},
                "transT": {"last": n_frames, "flags": 0, "data": data},
            })
    uv_anim = (nsbta.encode({"format": "nsbta", "version": 1,
                             "anims": [{"name": name, "frames": n_frames, "flag": 1, "mode": 3, "materials": ta_mats}]})
               if ta_mats else b"")
    ctb = kit.clip_table(ctb_ranges, SPEED)
    return model, motion, fades, uv_anim, ctb


def build_effect_pacs():
    eyes = [camera_at(f / KF)[0] for f in range(FRAMES)]
    builders = {
        VOID_SWIRLS:  (("00", "01", "02", "03"), lambda: void_swirls_effect(eyes)),
        WARPED_SPACE: (("03",),                  lambda: warped_space_effect(eyes)),
        VOID_BEAM:    (("04",),                  lambda: void_beam_effect(eyes)),
    }
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, (active_cuts, builder) in builders.items():
        code = ACT * 100 + n
        model, motion, fades, uv_anim, ctb = effect_files(code, builder(), active_cuts)
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", ctb), ("03.nsbca", motion),
                            ("04.nsbma", fades), slot5, ("06.bin", b"")])
        entries.append({"code": code, "file": pac.name})
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


def build_motion_pacs():
    # Camera rig
    cam_src = DATA / "model" / "pac" / "cmr" / "cmr10098000.pac"
    cam_nodes = kit.node_list("model/pac/cmr/cmr10098000.pac/00.nsbmd")
    cam_ranges, offset = [], 0
    for nn, start, end in CUTS:
        cam_ranges.append((f"{nn}_cm", offset, offset + end - start))
        offset += end - start + 1
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    kit.write_pac(cmr_dir, [
        ("00.nsbmd", (cam_src / "00.nsbmd").read_bytes()),
        ("01.nsbca", kit.camera_nsbca(cam_nodes, CUTS, lambda f: camera_at(f / KF), lambda f: camera_roll(f / KF))),
        ("02.ctb", kit.clip_table(cam_ranges, SPEED)),
    ])
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_dir.name}])

    # Ball animation
    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    t, spin, scale = ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": t, "r": spin, "s": scale})
        else:
            ball_joints.append({"t": [node["t"]] * FRAMES, "r": [node["r"]] * FRAMES})
    bal_dir = DATA / "model" / "pac" / "bal_pac" / f"bal{ACT * 100 + 1:08d}.pac"
    kit.write_pac(bal_dir, [("00.bin", b""), ("01.ctb", clips("bl")),
                            ("02.nsbca", author.build_nsbca("bal", FRAMES, ball_joints)),
                            ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_dir.name}])

    # Player motion for all 3 body types (0=M, 1=L Kabeyama!, 2=S)
    entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        kit.write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", clips("at_s0")), ("02.nsbca", player_nsbca(nodes)),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- composite dark-void sound bank

SOUND_BANK = "3D_9940"
# 5 cohesive dark-void cues mapped 1-to-1 to the 5 dramatic arcs of Dark Legacy — zero Bank-2 mid-sound cutoffs!
# Layer tuple: (src_bank, smpl_id, offset_ms, gain[, pitch[, max_ms[, ramp]]])
#   ramp: None, "up" (crescendo swell), or "fade_in" (smooth 80ms attack)
SOUND_MIXES = [
    # 1: Crushing heavy seismic ground stomp + punchy shockwave ball launch (T_STOMP = 0.74 s)
    ("stomp_hit", [
        ("3D_2560", 5,  0, 1.15),
        ("3D_4430", 4, 25, 0.85),
    ]),
    # 2: FIVE distinct ascending dark-void portal spawns synced 1-to-1 with all 5 orbs (0, 135, 270, 405, 540 ms)
    ("swirls_5x", [
        ("3D_4390", 6,   0, 0.85, 0.88, 280), ("3D_1470", 9,   0, 0.55, 0.90, 180),
        ("3D_4390", 6, 135, 0.88, 0.95, 280), ("3D_1470", 9, 135, 0.58, 0.97, 180),
        ("3D_4390", 6, 270, 0.92, 1.02, 280), ("3D_1470", 9, 270, 0.62, 1.04, 180),
        ("3D_4390", 6, 405, 0.96, 1.10, 280), ("3D_1470", 9, 405, 0.66, 1.12, 180),
        ("3D_4390", 6, 540, 1.05, 1.19, 580), ("3D_1470", 9, 540, 0.72, 1.20, 320),
    ]),
    # 3: Unbroken 0.92 s leap + 5-orb dark gravity vortex merge crescendoing straight into T_IMPACT (3.44 -> 4.32 s)!
    ("orb_merge", [
        ("3D_3390", 2,   0, 0.95, 1.00, 460),          # Black Hole crisp takeoff air/void whoosh
        ("3D_4390", 3,   0, 1.20, 1.25, 940, "up"),    # Dark Matter rising gravity vortex crescendoing into merge!
        ("3D_3390", 3, 280, 0.75, 1.05, 660, "up"),    # Black Hole gravitational suction tightening right before impact!
    ]),
    # 4: Boot SLAM on T_IMPACT (4.32 s) -> immediate 0.70 s rising dark-void pressure overload right into T_CUT4 (5.02 s)!
    ("kick_pressure", [
        ("3D_0780", 1,   0, 1.30, 0.92, 420),          # Universe Blast heavy deep cosmic kick thump right at 0 ms!
        ("3D_4300", 3,   0, 1.05, 0.95, 300),          # Astro Gate crisp boot-on-ball strike snap right at 0 ms!
        ("3D_3410", 8,  90, 0.95, 1.10, 660, "up"),    # Wormhole ominous dark spatial pressure rising during the hold!
        ("3D_0850", 6, 140, 0.90, 1.05, 610, "up"),    # Supernova energy overload crescendoing into beam eruption!
    ]),
    # 5: ONE unified dark-void beam eruption at 0 ms (T_CUT4 = 5.02 s) with unbroken 2.40 s sustain (+ turf thud at 1.54 s)!
    ("beam_release", [
        ("3D_1470",  7,    0, 0.95, 1.00, 1490),       # Killer Fields sinister dark-field beam core right on release!
        ("3D_0850", 12,    0, 0.92, 0.96, 1750),       # Supernova devastating beam-release detonation blast!
        ("3D_3390",  4,    0, 0.68, 0.95, 1780),       # Black Hole deep menacing void-gravity rumble underneath!
        ("3D_0780",  3,    0, 0.78, 1.00, 2370),       # Universe Blast unbroken 2.37 s continuous beam sustain!
        ("3D_4270", 11, 1540, 0.70, 1.00,  220),       # Subtle athletic turf back-landing mixed underneath (zero cutoff!)
    ]),
]
SOUND_INDEX = {name: i + 1 for i, (name, _) in enumerate(SOUND_MIXES)}

# Pre-lead by ~3 frames (0.04 s) to compensate for DS mixer latency so every sound hits dead-on its visual beat!
CUES = [
    ("00", T_STOMP - 0.04, "stomp_hit"),
    ("01", T_SWIRL0 - 0.03, "swirls_5x"),
    ("02", T_LEAP - 0.03, "orb_merge"),
    ("03", T_IMPACT - 0.04, "kick_pressure"),
    ("04", T_CUT4, "beam_release"),
]

_IMA_INDEX = (-1, -1, -1, -1, 2, 4, 6, 8, -1, -1, -1, -1, 2, 4, 6, 8)
_IMA_STEP = (
    7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31,
    34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143,
    157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658,
    724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024,
    3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487, 12635, 13899,
    15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767,
)


def _decode_ima_adpcm(data):
    pred, step_idx = struct.unpack_from("<hB", data, 0)
    step_idx = max(0, min(88, step_idx))
    out = [pred]
    for b in data[4:]:
        for nib in (b & 0xF, (b >> 4) & 0xF):
            step = _IMA_STEP[step_idx]
            diff = step >> 3
            if nib & 1:
                diff += step >> 2
            if nib & 2:
                diff += step >> 1
            if nib & 4:
                diff += step
            pred = max(-32768, min(32767, pred - diff if (nib & 8) else pred + diff))
            step_idx = max(0, min(88, step_idx + _IMA_INDEX[nib]))
            out.append(pred)
    return out


def _encode_ima_adpcm(samples):
    if not samples:
        return b"\x00\x00\x00\x00"
    pred = max(-32768, min(32767, int(samples[0])))
    step_idx = 0
    out = bytearray(struct.pack("<hBB", pred, step_idx, 0))
    nibbles = []
    for s in samples[1:]:
        step = _IMA_STEP[step_idx]
        diff = int(s) - pred
        nib = 0
        if diff < 0:
            nib = 8
            diff = -diff
        delta = step >> 3
        if diff >= step:
            nib |= 4
            diff -= step
            delta += step
        if diff >= (step >> 1):
            nib |= 2
            diff -= step >> 1
            delta += step >> 1
        if diff >= (step >> 2):
            nib |= 1
            delta += step >> 2
        pred = max(-32768, min(32767, pred - delta if (nib & 8) else pred + delta))
        step_idx = max(0, min(88, step_idx + _IMA_INDEX[nib]))
        nibbles.append(nib)
    if len(nibbles) & 1:
        nibbles.append(0)
    for i in range(0, len(nibbles), 2):
        out.append(nibbles[i] | (nibbles[i + 1] << 4))
    if len(out) % 4:
        out += bytes(-len(out) % 4)
    return bytes(out)


def _mix_layers(archive, entries, layers):
    """Mix (bank, smpl_id, offset_ms, gain[, pitch[, max_ms]]) layers into a single DS IMA-ADPCM sample."""
    base_we, base_pcm, base_splits = _extract_sample(archive, entries, layers[0][0], layers[0][1])
    if len(layers) == 1 and len(layers[0]) == 4 and abs(layers[0][3] - 1.0) < 1e-3 and layers[0][2] == 0:
        return base_we, base_pcm, base_splits

    base_rate = struct.unpack_from("<I", base_we, 0x20)[0]
    decoded = []
    max_len = 0
    for layer in layers:
        bank, sid, off_ms, gain = layer[:4]
        pitch = layer[4] if len(layer) > 4 else 1.0
        max_ms = layer[5] if len(layer) > 5 else None
        ramp = layer[6] if len(layer) > 6 else None
        we, raw, _ = _extract_sample(archive, entries, bank, sid)
        rate = struct.unpack_from("<I", we, 0x20)[0]
        pcm = _decode_ima_adpcm(raw)
        step = (rate / base_rate) * pitch if base_rate > 0 else pitch
        if abs(step - 1.0) > 1e-3:
            n = max(1, int(len(pcm) / step))
            resamp = []
            for i in range(n):
                pos = i * step
                i0 = min(len(pcm) - 1, int(pos))
                i1 = min(len(pcm) - 1, i0 + 1)
                frac = pos - i0
                resamp.append(pcm[i0] * (1.0 - frac) + pcm[i1] * frac)
            pcm = resamp
        if max_ms is not None:
            cap = int(base_rate * max_ms / 1000.0)
            if len(pcm) > cap:
                pcm = list(pcm[:cap])
                fade = min(len(pcm), int(base_rate * 0.045))
                for i in range(fade):
                    pcm[len(pcm) - fade + i] *= (fade - 1 - i) / max(1, fade)
        if ramp == "up" and pcm:
            pcm = list(pcm)
            n = len(pcm)
            for i in range(n):
                u = i / max(1, n - 1)
                pcm[i] *= (0.18 + 1.02 * (u ** 1.25))
        off = int(base_rate * off_ms / 1000.0)
        max_len = max(max_len, off + len(pcm))
        decoded.append((off, gain, pcm))

    acc = [0.0] * max_len
    for off, gain, pcm in decoded:
        for i, v in enumerate(pcm):
            acc[off + i] += v * gain
    # Soft-clip saturation keeps explosive transients LOUD without harsh wrap-around distortion!
    mixed = [int(round(32767.0 * math.tanh(v / 28000.0))) for v in acc]
    adpcm = _encode_ima_adpcm(mixed)
    nwords = len(adpcm) // 4
    we = bytearray(base_we)
    struct.pack_into("<I", we, 0x28, 1)
    struct.pack_into("<I", we, 0x2C, max(1, nwords - 1))
    return we, adpcm, base_splits


def _extract_sample(archive, entries, bank_name, sample_id):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(sz)
    _, _, swd_off, swd_sz = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_sz]
    nbwavi, _ = struct.unpack_from("<HH", swd, 0x46)
    wavi = swd.find(b"wavi")
    prgi = swd.find(b"prgi")
    pcmd = swd.find(b"pcmd")
    wlen = struct.unpack_from("<I", swd, wavi + 12)[0]
    wbody = swd[wavi + 16:wavi + 16 + wlen]
    wptrs = struct.unpack_from(f"<{nbwavi}H", wbody, 0)
    wentry = None
    for p in wptrs:
        if p and struct.unpack_from("<H", wbody, p + 2)[0] == sample_id:
            wentry = bytearray(wbody[p:p + 64])
            break
    if wentry is None:
        raise ValueError(f"sample {sample_id} not found in {bank_name}")
    _, pos, lbeg, llen = struct.unpack_from("<4I", wentry, 0x20)
    pcm = swd[pcmd + 16 + pos:pcmd + 16 + pos + (lbeg + llen) * 4]

    splits = []
    plen = struct.unpack_from("<I", swd, prgi + 12)[0]
    pbody = swd[prgi + 16:prgi + 16 + plen]
    p0 = struct.unpack_from("<H", pbody, 0)[0]
    _, nspl = struct.unpack_from("<HH", pbody, p0)
    for si in range(nspl):
        s = bytearray(pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48])
        if s[4] > 0 and struct.unpack_from("<H", s, 18)[0] == sample_id:
            splits.append(s)
    if not splits:
        s = bytearray(pbody[p0 + 0x30 + 48:p0 + 0x30 + 96])
        s[24] = 0x40
        splits = [s]
    return wentry, pcm, splits


def install_composite_cue_bank(bank, mixes, template_bank="3D_4420"):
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

        sound_fades = {
            "stomp_hit": 0.16,
            "swirls_5x": 0.16,
            "orb_merge": 0.06,
            "kick_pressure": 0.06,
            "beam_release": 0.00,
        }

        notes = []
        for idx, (cname, layers) in enumerate(mixes):
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _mix_layers(archive, entries, layers)
            dur_s = kit.dse_sample_dur(wentry, len(pcm))
            fade_s = sound_fades.get(cname, 0.0)
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
            # Ensure every cue plays full centered stereo (both pan=0 and pan=127 splits)!
            if len(splits) == 1 and splits[0][25] in (0, 64):
                splits[0][25] = 0
                s_right = bytearray(splits[0])
                s_right[25] = 127
                splits.append(s_right)
            for s in splits:
                s = bytearray(s)
                s[1] = len(new_splits) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, idx)
                s[22] = midi_key
                s[26] = 0
                new_splits.append(s)
            notes.append((midi_key, 127, dur_s, fade_s))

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
        kgrp_chunk = kit.dse_raise_kgrp_polyphony(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)], 16)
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
        # Clean 0-latency max-volume 1-note SED prefix (removes 3D_4420's 9-tick 0x89 delay!)
        clean_prefix = bytes.fromhex("01000000e37fa81e00ac00e07fa0")
        for index, (note, velocity, dur_s, fade_s) in enumerate(notes, 1):
            struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
            header = bytearray(tpl_sed[track:track + 64])
            payload = kit.dse_cue_payload(clean_prefix, note, velocity, dur_s, fade_s)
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


def sound_cues(cut):
    nn, start, _ = CUTS[cut]
    lines = []
    for cut_nn, seconds, sound in CUES:
        if cut_nn != nn:
            continue
        tick = max(0, round((seconds * KF - start) / SPEED))
        lines.append(f"        at_frame {tick} {{\n            play_se 2, {SOUND_INDEX[sound]} &\n        }}\n")
    return "".join(lines)


# ---------------------------------------------------------------- act script

def act_script():
    last = CUTS[-1][0]
    effect_setup = "".join(f"    load_effect {n}, {n}\n    set_effect_pos {n}, 0.0, 0.0, 0.0\n" for n in EFFECTS)
    lines = [f"""function 1, 4097 {{
    set &L1, op_4009()
    set &L4, op_400b()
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
    set &L3, sub(op_4005("{last}_cm"), 18)
    fade_in 1 &"""]

    for i, (nn, start, _) in enumerate(CUTS):
        events = []  # (sort_key, frame_expr, lines)
        body = [f'            play_player_clip L1, 0, "{nn}_at_s0" &']
        if i < len(CUTS) - 1:
            body.append(f'            play_ball_clip 0, "{nn}_bl" &')
        else:
            # Cut 04: ball is completely swallowed inside the void beam (like 天空落とし!)
            body.append("            free_ball 0")
            body.append("            op_3081 0, 0 &")
            # Keep default stage origin (midfield!) so player & camera stay cleanly inside every field with distant goal ahead!
            body.append("            op_3071 0.0, 0.0, 0.0, 0.0 &")
            body.append("            op_3083 L1, 0, 1 &")
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        body.append(f'            op_3048 "{nn}_cm" &')
        events.append((0, "0", body))

        if i == 0:
            events.append((0, "0", ["            move_sprite 0, 128, 162, 20"]))
        elif i == 2:
            events.append((12, "12", ["            op_3083 L1, 0, 0 &", "            op_3081 0, 0 &"]))
        elif i == 3:
            tick_imp = max(0, round((T_IMPACT * KF - start) / SPEED))
            events.append((tick_imp, str(tick_imp), [
                "            set_effect_mode 0, 4 &",
                '            play_effect_clip 0, "00", 1 &',
            ]))
        elif i == len(CUTS) - 1:
            events.append((0, "0", ["            op_3077 3 &"]))
            events.append((8, "8", ["            move_sprite 0, -104, 162, 20"]))
            events.append((14, "14", ["            set_effect_mode 0, 0 &"]))
            events.append((9999, "L3", ["            fade_out 1"]))

        for cut_nn, seconds, sound in CUES:
            if cut_nn != nn:
                continue
            tick = max(0, round((seconds * KF - start) / SPEED))
            events.append((tick, str(tick), [f"            play_se 2, {SOUND_INDEX[sound]} &"]))

        # Sort strictly by timeline frame so every at_frame fires on its exact tick!
        events.sort(key=lambda e: e[0])
        blocks = "".join(f"        at_frame {expr} {{\n" + "\n".join(ev_lines) + "\n        }\n"
                         for _, expr, ev_lines in events)
        lines.append("    timeline 0 {\n" + blocks + "    }")

    frees = "    free_player L1, 0\n    free_effect 0\n"
    frees += "".join(f"    free_effect {n}\n" for n in EFFECTS)
    frees += "    free_sprite 0\n    nameplate_destroy\n    op_304c\n}\n"
    lines.append(frees)
    return "\n".join(lines)


def save_scripts():
    store = Store()
    text = act_script()
    if ACT in store.codes():
        store.save(ACT, text)
    else:
        store.create(ACT, text)


# ---------------------------------------------------------------- name banner & list plate (with Long Shoot L mark)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
# (glyphs, source hissatsu, banner x-range, plate x-range):
# 217 ダークトルネード, 131 ホーントレイン, 284 ガニメデプロトン, 208 ザ・ギャラクシー
LETTERS = [
    ("ダーク", 217, (10, 63), (8, 37)),
    ("レ",    131, (84, 103), (45, 55)),
    ("ガ",    284, (4, 28), (8, 18)),
    ("シー",  208, (116, 155), (57, 75)),
]
BANNER_GAPS = [3, 3, 3]
PLATE_GAPS = [1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols)
                     for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols)
                    for _, src, _, cols in LETTERS]

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c217.png", banner_glyphs, BANNER_GAPS)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c217.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])

    # Long Shoot superscript 'L' mark (palette index 4 on Excalibur mbd_c00000233.png)
    long_mark = kit.cut_glyph(PLATES / "mbd_c00000233.png", {4}, 0, 112)
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000233.png",
                  plate_glyphs, PLATE_GAPS, mark=long_mark)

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
    template = commands[233]  # エクスカリバー (solo Long Shoot template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 7,         # Shoot
        "element": 2,          # 林 (Wood)
        "tpCost": 50,
        "power": 70,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 1,            # Long Shoot
        "growthType": 1,       # G2 -> G3 -> G4 -> G5
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry

    kabeyama = next(p for p in doc["players"] if p.get("unitNo") == KABEYAMA)
    index = next((i for i in range(4) if kabeyama[f"learn{i}Command"] in (REPLACED, SLOT)), None)
    if index is None:
        raise ValueError("Kabeyama no longer has expected slot to replace")
    kabeyama[f"learn{index}Command"] = SLOT
    kabeyama[f"learn{index}Level"] = 1
    kabeyama["tpLv1"] = 99
    if kabeyama["tpLv99"] < 140:
        kabeyama["tpLv99"] = 140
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
    install_composite_cue_bank(SOUND_BANK, SOUND_MIXES)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
