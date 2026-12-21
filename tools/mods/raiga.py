#!/usr/bin/env python3
"""Mod recipe for らいが (Raiga / 雷牙): Wind (風) TP 40 solo Shoot hissatsu.

No shoot-block, long-shot, or shoot-chain flags (flags = 0).

5-cut choreography (7.72 s playback, 30 keyed fps):
  00 (Kick Up, Lion Present): Player runs in and lofts the ball high cleanly ahead (as in Raion) while
                              the sculpted golden electric lion is ALREADY present beside him on the turf.
  01 (Thunder Roar Charge):   The ball stays suspended high in mid-air while the lion rears up and unleashes
                              a thunderous roar directly at it; sonic/electric roar rings and crackling arcs
                              pour into the hovering ball as it visibly surges with volatile electric power.
  02 (Ferocious Aerial Smash): Player coils low, explodes high into the air behind the suspended ball, winds
                              up fiercely, and absolutely smashes the ball with an extended power instep kick.
  03 (Impact Hold & Absorb):  Shot is held hard on impact for ~2 s (boot driving into the trembling squashed
                              ball) while the lion erupts into PURE ELECTRICITY and streams along helical
                              lightning bolts directly into the held ball, overloading it to critical mass.
  04 (Release & Hero Watch):  Player snaps follow-through to let the ball fly; it rockets toward goal trailed
                              by massive, powerful 3D electricity streams & thunder rings while the camera
                              holds CLOSE to the player watching his thunder shot hurtle toward goal.
"""

import argparse
import math
import struct
import zlib

import hissatsu_kit as kit
import raiga_art as art
import raion as base_raion
from hissatsu_kit import DATA, add3, sub3, scale3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 477
ACT = 109890
NAME = "らいが"
DESCRIPTION = "[風/かぜ]\u3000ＴＰ４０\u3000[１人/ひとり]\nシュート[技/わざ]"
KIDOU = 30
REPLACED = 241  # 皇帝ペンギン３ごう (Lv 100 event-only slot on Kidou; keeps らいおん in slot 0!)

KF = 30
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


def clamp_u(v):
    return max(0.0, min(1.0, v))


# Master spatial anchors & timeline milestones (seconds)
BALL_START = [0.0, 2.2, 4.4]
BALL_SUSPEND = [0.0, 56.0, 18.0]
BALL_RELEASE_POS = [0.0, 56.6, 19.8]
BALL_GOAL_END = [0.0, 15.0, 405.0]
ROAR_MOUTH_POS = [11.5, 55.8, 17.2]  # Dead-level with BALL_SUSPEND; lion on LEFT (+X), ball on RIGHT (0) from -Z camera!

T_STEP1 = 0.24
T_PLANT = 0.44
T_KICK = 0.60
T_LION_JUMP = 0.88        # Lion launches EXPLOSIVELY off turf right after kick-up and rockets high into the sky!
T_KICK_RECOVER = 1.04
T_LION_APEX = 1.50        # Lion crests high & whips into airborne position beside BALL_SUSPEND BEFORE Cut 01!

T_APEX = 1.48             # Ball reaches high BALL_SUSPEND (y=56) right as lion arrives beside it!
T_ROAR_INHALE = 1.62      # Cut 01 opens: lion rears head back gathering lightning in its jaws (0.16s anticipation!)
T_ROAR_START = 1.78       # VIOLENT HEAD THRUST + MASSIVE WIDE-OPEN (76 deg) LION ROAR exploding rightward into ball!
T_ROAR_PEAK = 2.40        # Peak roar intensity: concentric energy rings holding & charging the ball
T_CHARGE_FULL = 3.06      # Ball reaches full roaring electric charge by end of Cut 01
T_ROAR_END = 4.28         # Lion stays roaring dynamically ALL THE WAY through Cut 02 smash impact into electrification!

T_COIL = 3.24             # Player coils deep into explosive vertical jump crouch
T_JUMP = 3.34             # Explosive sky-high leap straight up to y=56 behind the suspended ball!
T_WINDUP = 3.82           # Mid-air ferocious wind-up: torso twisted, kicking leg cocked way back
T_SMASH = 4.04            # Brutal full-power instep smash connects with the ball while lion is STILL ROARING!

T_ELECTRIFY = 4.24        # Airborne roaring lion lunges & erupts into pure cyan-white electricity!
T_LION_VANISH = 4.82      # Lion's solid form dissolves 100% into lightning streams
T_STREAM_END = 5.88       # Final surge of lion's pure electricity slams into the held ball!
T_CONTRACT = 5.90         # Violent split-second implosion/contraction + breathless silence right before release!

T_RELEASE = 6.12          # White-hot flash + deafening lightning crack + immediate brutal gigavolt acceleration!
T_PLAYER_LAND = 6.56      # Crisp athletic landing close to camera watching gigavolt discharge tear across stadium!
T_END = 8.04

CUT_TIMES = [
    ("00", 0.04, 1.62),   # Crisp loft-kick + BOMBASTIC full-height lion sky-leap & mid-air whip-around to y=56!
    ("01", 1.62, 3.16),   # Dynamic hero focus: LION ON LEFT roaring straight RIGHT into suspended ball on RIGHT!
    ("02", 3.16, 4.22),   # Hero two-shot: roaring lion on LEFT, player sky-leaping & smashing ball on RIGHT!
    ("03", 4.22, 6.10),   # Sustained impact hold while roaring lion lunges & transforms 100% into pure electricity entering ball
    ("04", 6.10, 8.04),   # Explosive release + close-up slightly-overhead hero watch as shot hurtles to goal
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
CUT_MAP = {nn: (a, b) for nn, a, b in CUT_TIMES}
FRAMES = max(end for _, _, end in CUTS) + 2

PLAYER_LAND_POS = [0.0, 0.0, 13.5]

# Reuse Raion's exact sculpted lion limb dimensions & footfall constants
FOREARM = base_raion.FOREARM
SHIN = base_raion.SHIN
METATARSUS = base_raion.METATARSUS
PAW_HEIGHT = base_raion.PAW_HEIGHT
SOLE_Y = base_raion.SOLE_Y
MOUTH_LOCAL = base_raion.MOUTH_LOCAL


# ---------------------------------------------------------------- Lion kinematics (already present -> sky-leap -> level roar -> electrify!)

def _lion_mouth_offset(pitch, yaw, roll, flex, neck_extra, head_extra, s=1.0):
    """Exact FK offset (mouth_world - root_pos) so airborne roaring mouth aligns dead-level with BALL_SUSPEND!"""
    root_rot = author.euler([pitch, yaw, roll])
    def step(p, r, off, lrot):
        return add3(p, kit.apply3(scale3(off, s), r)), author.mul3(lrot, r)
    cp, cr = step([0.0, 0.0, 0.0], root_rot, [0.0, 0.4, 2.5], author.euler([-0.46 * flex, 0.0, 0.0]))
    np, nr = step(cp, cr, [0.0, 2.6, 8.2], author.euler([-22.0 + 0.35 * flex - 0.30 * pitch + neck_extra, 0.0, 0.0]))
    hp, hr = step(np, nr, [0.0, 2.2, 5.2], author.euler([16.0 - 0.28 * pitch + head_extra, 0.0, 0.0]))
    return add3(hp, kit.apply3(scale3(MOUTH_LOCAL, s), hr))


def _lion_root_kinematics(t):
    """Lion coils deep, rockets explosively skyward with an athletic high crest & mid-air whip-around,
    then dynamically lunges, claws & roars horizontally rightward into the ball before turning into pure electricity!"""
    roar_pitch, roar_yaw, roar_flex = -4.0, -84.0, 18.0
    roar_neck, roar_head = -2.0, 0.0
    roar_root_base = sub3(ROAR_MOUTH_POS, _lion_mouth_offset(roar_pitch, roar_yaw, 0.0, roar_flex, roar_neck, roar_head, 1.06))

    if t > T_LION_VANISH + 0.14:
        return {
            "pos": [roar_root_base[0] - 11.0, roar_root_base[1] + 2.0, roar_root_base[2] + 1.0],
            "pitch": -10.0, "yaw": -96.0, "roll": 0.0,
            "flex": 24.0, "jaw": 76.0, "neck_extra": -2.0, "head_extra": 0.0,
            "alpha": 0.0, "scale": 0.0, "flash": 0.0, "roar": 0.0, "elec": 1.0, "air": 1.0, "jump_u": 1.0,
        }

    # Phase 0A (0.00 -> T_LION_JUMP): Already present on turf -> DEEP PREDATORY SPRING COIL!
    if t < T_LION_JUMP:
        coil = smooth(span(t, T_KICK + 0.02, T_LION_JUMP))
        breath = 0.25 * math.sin(t * 5.2)
        pos = [lerp(13.8, 17.5, coil), 14.8 + breath - 4.4 * coil, lerp(-1.5, 2.5, coil)]
        pitch = lerp(2.0, 16.0, coil)
        yaw = lerp(-16.0, -34.0, coil)
        flex = lerp(-6.0, -28.0, coil)
        jaw = lerp(16.0, 40.0, coil)
        return {
            "pos": pos, "pitch": pitch, "yaw": yaw, "roll": 0.0,
            "flex": flex, "jaw": jaw, "neck_extra": lerp(4.0, -10.0, coil), "head_extra": lerp(-4.0, -12.0, coil),
            "alpha": 31.0, "scale": 1.0, "flash": 0.15 + 0.45 * coil, "roar": 0.0, "elec": 0.0, "air": 0.0, "jump_u": 0.0,
        }

    # Phase 0B (T_LION_JUMP -> T_LION_APEX): BOMBASTIC ROCKET SKY-BOUND -> HIGH CREST OVERSHOOT -> MID-AIR WHIP!
    if t < T_LION_APEX:
        u = span(t, T_LION_JUMP, T_LION_APEX)
        p0 = [17.5, 10.4, 2.5]
        # Explosive ballistic launch (steep upward burst, high dramatic crest overshoot +12 units above roar height, slams into apex!)
        xy_u = ease_out(u, 1.55)
        pos = lerp3(p0, roar_root_base, xy_u)
        pos[1] = lerp(p0[1], roar_root_base[1], ease_out(u, 2.15)) + 13.5 * (math.sin(math.pi * u) ** 1.15)
        # Steep skyward nose-up pitch (-54 deg!) -> whips sharply level & banks dynamically mid-air!
        launch_pitch = -54.0 * math.sin(math.pi * min(1.0, u * 1.15))
        pitch = lerp(launch_pitch, roar_pitch - 12.0, smooth(span(u, 0.58, 1.0)))
        yaw = lerp(-34.0, roar_yaw, smooth(span(u, 0.22, 0.96)))
        roll = -18.0 * math.sin(math.pi * u)
        flex = lerp(34.0, -10.0, smooth(span(u, 0.55, 1.0)))
        jaw = lerp(42.0, 56.0, smooth(u))
        return {
            "pos": pos, "pitch": pitch, "yaw": yaw, "roll": roll,
            "flex": flex, "jaw": jaw, "neck_extra": lerp(-12.0, -8.0, smooth(u)), "head_extra": lerp(-10.0, -6.0, smooth(u)),
            "alpha": 31.0, "scale": lerp(1.0, 1.06, smooth(u)), "flash": 0.85, "roar": 0.0, "elec": 0.0,
            "air": smooth(span(u, 0.0, 0.22)), "jump_u": u,
        }

    # Phase 0C (T_LION_APEX -> T_ROAR_START): VIOLENT ROAR ANTICIPATION (rears head & chest WAY BACK -> snaps forward!)
    if t < T_ROAR_START:
        inhale = smooth(span(t, T_LION_APEX, T_ROAR_INHALE + 0.08))
        snap = ease_in(span(t, T_ROAR_INHALE + 0.08, T_ROAR_START), 1.8)
        back = inhale * (1.0 - snap)
        pos = [
            roar_root_base[0] + 4.8 * back - 1.6 * snap,
            roar_root_base[1] + 4.2 * back - 1.2 * snap,
            roar_root_base[2] - 1.2 * back,
        ]
        pitch = roar_pitch - 20.0 * back + 8.0 * snap
        flex = roar_flex - 30.0 * back + 14.0 * snap
        jaw = lerp(38.0, 78.0, snap)
        return {
            "pos": pos, "pitch": pitch, "yaw": roar_yaw, "roll": 6.0 * back - 4.0 * snap,
            "flex": flex, "jaw": jaw, "neck_extra": -12.0 * back + 4.0 * snap, "head_extra": -14.0 * back + 4.0 * snap,
            "alpha": 31.0, "scale": 1.06 + 0.05 * snap, "flash": 0.65 + 0.35 * snap, "roar": snap, "elec": 0.0,
            "air": 1.0, "jump_u": 1.0,
        }

    # Phase 1 & 2 (T_ROAR_START -> T_ELECTRIFY): BOMBASTIC DYNAMIC AIRBORNE ROAR (surging, lunging, prowling on thunder!)
    if t < T_ELECTRIFY:
        dt = t - T_ROAR_START
        thrust = pulse(t, T_ROAR_START + 0.06, 0.06, 0.22)
        impact_jolt = pulse(t, T_SMASH + 0.03, 0.03, 0.14)
        # Dynamic prowling air-surge: heavy energetic chest-heave, forward-back lunges & predatory banking!
        surge_x = -2.2 * thrust - 1.8 * math.sin(dt * 4.8) + 0.40 * math.sin(t * 52.0)
        surge_y = -1.2 * thrust + 2.6 * math.sin(dt * 6.4) - 1.2 * impact_jolt
        surge_z = 1.4 * math.cos(dt * 5.2)
        pos = [
            roar_root_base[0] + surge_x,
            roar_root_base[1] + surge_y,
            roar_root_base[2] + surge_z,
        ]
        pitch = roar_pitch + 8.5 * thrust + 6.5 * math.cos(dt * 6.4) - 5.0 * impact_jolt + 1.6 * math.sin(t * 48.0)
        yaw = roar_yaw + 5.5 * math.sin(dt * 4.2)
        roll = -7.5 * math.sin(dt * 5.4) - 4.0 * thrust
        flex = roar_flex + 12.0 * thrust + 11.0 * math.sin(dt * 6.4)
        jaw = 76.0 + 5.0 * math.sin(t * 38.0)
        return {
            "pos": pos, "pitch": pitch, "yaw": yaw, "roll": roll,
            "flex": flex, "jaw": jaw,
            "neck_extra": roar_neck + 5.0 * thrust - 4.0 * math.sin(dt * 6.4),
            "head_extra": roar_head + 3.0 * thrust + 2.2 * math.sin(t * 48.0),
            "alpha": 31.0, "scale": 1.06 + 0.06 * thrust,
            "flash": 0.55 + 0.45 * max(thrust, 0.5 + 0.5 * math.sin(dt * 12.0)), "roar": 1.0, "elec": 0.0,
            "air": 1.0, "jump_u": 1.0,
        }

    # Phase 3 (T_ELECTRIFY -> 4.96): FEROCIOUS ELECTRIC LUNGE RIGHTWARD INTO HELD BALL -> DISSOLVES 100% INTO LIGHTNING!
    eu = span(t, T_ELECTRIFY, T_LION_VANISH + 0.14)
    surge_u = ease_in(span(t, T_ELECTRIFY, T_LION_VANISH + 0.10), 1.4)
    shudder = 0.95 * math.sin(t * 115.0) * (1.0 - 0.20 * eu)
    pos = [
        lerp(roar_root_base[0], roar_root_base[0] - 11.5, surge_u) + shudder,
        lerp(roar_root_base[1], roar_root_base[1] + 1.5, surge_u) + 0.55 * math.cos(t * 98.0),
        lerp(roar_root_base[2], roar_root_base[2] + 1.2, surge_u),
    ]
    pitch = lerp(roar_pitch, -10.0, surge_u)
    yaw = lerp(roar_yaw, -92.0, surge_u)
    flex = lerp(roar_flex, 28.0, surge_u)
    jaw = 78.0
    fade_u = span(t, T_ELECTRIFY + 0.14, T_LION_VANISH + 0.06)
    alpha = 31.0 * (1.0 - ease_in(fade_u, 1.45))
    scale = 1.06 + 0.22 * ease_out(fade_u, 1.45)
    return {
        "pos": pos, "pitch": pitch, "yaw": yaw, "roll": -10.0 * surge_u,
        "flex": flex, "jaw": jaw, "neck_extra": roar_neck, "head_extra": roar_head,
        "alpha": alpha, "scale": scale, "flash": 1.0, "roar": 1.0 - eu, "elec": eu, "air": 1.0, "jump_u": 1.0,
    }


def _lion_paw_target(t, code, origin, kin):
    """Deep spring coil -> full stretched sky-launch -> aggressive clawing & treading mid-air roar pose!"""
    front = code[0] == "f"
    side = 1 if code[1] == "l" else -1
    s = kin["scale"]
    yaw_r = math.radians(kin["yaw"])
    cy, sy = math.cos(yaw_r), math.sin(yaw_r)

    lx = side * (4.9 if front else 4.7)
    lz = (10.4 if front else -10.2) + side * 0.5
    coil = smooth(span(t, T_KICK + 0.02, T_LION_JUMP))
    base_cx = lerp(13.8, 17.5, coil)
    base_cz = lerp(-1.5, 2.5, coil)
    plant = [
        base_cx + lx * cy + lz * sy,
        SOLE_Y,
        base_cz - lx * sy + lz * cy,
    ]

    air = kin["air"]
    if air <= 1e-4:
        return plant, 0.0

    # 1. During explosive rocket jump (jump_u < 1): forepaws stretch HIGH forward-up, hind legs whip straight back!
    ju = kin.get("jump_u", 1.0)
    if ju < 1.0:
        stretch = math.sin(math.pi * ju)
        if front:
            air_reach = lerp(10.5, 13.5, stretch)
            air_drop = lerp(6.8, 2.2, stretch)
            air_lat = side * lerp(3.0, 4.2, stretch)
            curl = lerp(24.0, -18.0, stretch)
        else:
            air_reach = lerp(-11.0, -14.8, stretch)
            air_drop = lerp(8.5, 11.0, stretch)
            air_lat = side * 2.4
            curl = lerp(54.0, 74.0, stretch)
    else:
        # 2. During dynamic airborne roar: fierce alternating big-cat claw slashes & powerful hind-leg air-treading!
        ph = (t - T_LION_APEX) * 7.8 + (0.0 if side > 0 else math.pi)
        claw_burst = pulse(t, T_ROAR_START + 0.08, 0.08, 0.24)
        if front:
            air_reach = 9.5 + 3.6 * math.sin(ph) + 3.8 * claw_burst
            air_drop = 6.2 - 2.6 * math.cos(ph) - 2.4 * claw_burst
            air_lat = side * (3.6 + 1.8 * claw_burst + 0.9 * math.sin(ph))
            curl = 18.0 - 22.0 * math.sin(ph) - 24.0 * claw_burst
        else:
            air_reach = -10.8 + 3.4 * math.sin(ph + 1.2)
            air_drop = 8.4 + 2.4 * math.cos(ph + 1.2)
            air_lat = side * (2.6 + 0.7 * math.cos(ph))
            curl = 52.0 + 16.0 * math.sin(ph + 1.2)

    air_off = [
        air_lat * cy + air_reach * sy,
        -air_drop,
        -air_lat * sy + air_reach * cy,
    ]
    target = add3(origin, scale3(air_off, s))
    return lerp3(plant, target, air), air * curl


def _solve_lion_leg(t, code, origin, kin, parts):
    """Exact 2/3-bone feline leg IK in the yawed plane of the lion."""
    front = code[0] == "f"
    scale = kin["scale"]
    goal, curl = _lion_paw_target(t, code, origin, kin)
    yaw_rot = kit.yaw(kin["yaw"])
    yaw_inv = kit.transpose(yaw_rot)
    paw_rot = author.mul3(author.axis(0, curl), yaw_rot)
    ankle = add3(goal, [0.0, scale * PAW_HEIGHT, 0.0])
    ankle[1] = max(ankle[1], SOLE_Y + scale * PAW_HEIGHT)

    # Solve IK in lion's yaw-aligned local frame so legs bend cleanly forward/back at any yaw!
    d_loc = scale3(kit.apply3(sub3(ankle, origin), yaw_inv), 1.0 / scale)
    dx, dy, dz = d_loc
    roll = math.degrees(math.atan2(dx, -dy))
    down = math.hypot(dx, dy)
    upper, lower = (7.6, FOREARM) if front else (8.0, SHIN)
    if not front:
        extension = smooth(span(math.hypot(down, dz), 7.5, 16.0))
        hock = math.atan2(-dz, down) - math.radians(lerp(48.0, 16.0, extension))
        down -= METATARSUS * math.cos(hock)
        dz += METATARSUS * math.sin(hock)
    distance = math.hypot(down, dz)
    reach = min(upper + lower - 0.02, max(abs(upper - lower) + 0.02, distance))
    cosine = max(-1.0, min(1.0, (reach ** 2 - upper ** 2 - lower ** 2) / (2.0 * upper * lower)))
    bend = math.acos(cosine) * (-1 if front else 1)
    pitch = math.atan2(-dz, down) - math.atan2(lower * math.sin(bend), upper + lower * math.cos(bend))

    def segment(name, point, angle, length):
        local_r = author.euler([math.degrees(angle), 0.0, roll])
        world_r = author.mul3(local_r, yaw_rot)
        parts[name] = (point, world_r, [scale] * 3)
        return add3(point, kit.apply3([0.0, -length * scale, 0.0], world_r))

    knee = segment(f"leg_{code}_u", origin, pitch, upper)
    wrist = segment(f"leg_{code}_l", knee, pitch + bend, lower)
    if not front:
        wrist = segment(f"hock_{code}", wrist, hock, METATARSUS)
    parts[f"paw_{code}"] = (wrist, paw_rot, [scale] * 3)
    return add3(wrist, kit.apply3([0.0, -PAW_HEIGHT * scale, 0.8 * scale], paw_rot))


def lion_skeleton(t):
    """World transforms for all 23 sculpted lion parts + mouth & anchor centers."""
    kin = _lion_root_kinematics(t)
    s = kin["scale"]
    if s <= 1e-4 or kin["alpha"] <= 0.1:
        return {
            "visible": False, "kin": kin, "parts": {},
            "mouth": [8.2, 28.0, 15.5], "chest": [8.2, 25.5, 12.0],
            "head": [8.2, 28.0, 14.5], "hip": [10.0, 23.0, 9.0], "paws": {},
        }

    root_pos = kin["pos"]
    root_rot = author.euler([kin["pitch"], kin["yaw"], kin["roll"]])

    def child_tf(parent_p, parent_r, local_off, local_rot):
        wp = add3(parent_p, kit.apply3(scale3(local_off, s), parent_r))
        wr = author.mul3(local_rot, parent_r)
        return wp, wr

    flex = kin["flex"]
    chest_p, chest_r = child_tf(root_pos, root_rot, [0.0, 0.4, 2.5], author.euler([-0.46 * flex, 0.0, 0.0]))
    hip_p, hip_r = child_tf(root_pos, root_rot, [0.0, 0.2, -3.5], author.euler([0.54 * flex, 0.0, 0.0]))

    neck_pitch = -22.0 + 0.35 * flex - 0.30 * kin["pitch"] + kin["neck_extra"]
    neck_p, neck_r = child_tf(chest_p, chest_r, [0.0, 2.6, 8.2], author.euler([neck_pitch, 0.0, 0.0]))

    head_pitch = 16.0 - 0.28 * kin["pitch"] + kin["head_extra"]
    head_p, head_r = child_tf(neck_p, neck_r, [0.0, 2.2, 5.2], author.euler([head_pitch, 0.0, 0.0]))

    mane_flare = 1.0 + 0.14 * kin["roar"] + 0.12 * kin["flash"] + 0.04 * math.sin(t * 28.0) * (kin["roar"] + kin["elec"])
    mane_c_p, mane_c_r = child_tf(neck_p, neck_r, [0.0, 1.0, 1.8], author.euler([15.0, 0.0, 0.0]))
    mane_o_p, mane_o_r = child_tf(neck_p, neck_r, [0.0, 1.4, 3.8], author.euler([11.0, 0.0, 0.0]))

    jaw_p, jaw_r = child_tf(head_p, head_r, [0.0, -1.6, 1.6], author.euler([kin["jaw"], 0.0, 0.0]))
    mouth_pos = add3(head_p, kit.apply3(scale3(MOUTH_LOCAL, s), head_r))

    parts = {
        "torso_chest": (chest_p, chest_r, [s, s, s]),
        "torso_hip":   (hip_p, hip_r, [s, s, s]),
        "neck":        (neck_p, neck_r, [s, s, s]),
        "mane_core":   (mane_c_p, mane_c_r, [s * (0.98 + 0.05 * mane_flare)] * 3),
        "mane_outer":  (mane_o_p, mane_o_r, [s * mane_flare, s * mane_flare, s * (0.96 + 0.10 * mane_flare)]),
        "head_upper":  (head_p, head_r, [s, s, s]),
        "jaw_lower":   (jaw_p, jaw_r, [s, s, s]),
    }

    paws = {}
    for code in ("fl", "fr", "bl", "br"):
        side = 1 if code[1] == "l" else -1
        if code[0] == "f":
            origin, _ = child_tf(chest_p, chest_r, [4.5 * side, -1.6, 5.8], kit.IDENTITY)
        else:
            origin, _ = child_tf(hip_p, hip_r, [4.2 * side, -1.0, -6.2], kit.IDENTITY)
        paws[code] = _solve_lion_leg(t, code, origin, kin, parts)

    tail_freq = 12.0 + 10.0 * kin["roar"]
    tail_wave1 = (20.0 + 14.0 * kin["roar"]) * math.sin(t * tail_freq)
    tail_wave2 = (28.0 + 18.0 * kin["roar"]) * math.sin(t * tail_freq - 1.1)
    t1_p, t1_r = child_tf(hip_p, hip_r, [0.0, 2.2, -9.2], author.euler([-16.0 - 10.0 * kin["roar"], tail_wave1 * 0.45, 0.0]))
    t2_p, t2_r = child_tf(t1_p, t1_r, [0.0, 0.0, -7.2], author.euler([12.0 + 0.35 * tail_wave2, tail_wave2 * 0.65, 0.0]))
    parts["tail_base"] = (t1_p, t1_r, [s, s, s])
    parts["tail_tip"] = (t2_p, t2_r, [s, s, s])

    return {
        "visible": True, "kin": kin, "parts": parts,
        "mouth": mouth_pos, "chest": chest_p, "head": head_p, "hip": hip_p, "paws": paws,
    }


LION_CACHE = [lion_skeleton(f / KF) for f in range(FRAMES)]


def lion_at(t):
    return LION_CACHE[max(0, min(FRAMES - 1, round(t * KF)))]


# ---------------------------------------------------------------- Ball trajectory

def ball_path(t):
    if t <= T_KICK:
        return list(BALL_START)
    if t <= T_APEX:
        u = span(t, T_KICK, T_APEX)
        y = BALL_START[1] + (BALL_SUSPEND[1] - BALL_START[1]) * (1.0 - (1.0 - u) ** 2.35)
        z = lerp(BALL_START[2], BALL_SUSPEND[2], ease_out(u, 1.55))
        return [0.0, y, z]
    if t < T_SMASH:
        # Suspended in mid-air being powered up by the lion's roar -> subtle energized levitation & tremble!
        charge = smooth(span(t, T_ROAR_START, T_CHARGE_FULL))
        hover = 0.55 * math.sin((t - T_APEX) * 7.5)
        vib = 0.28 * charge * math.sin(t * 74.0)
        return [vib, BALL_SUSPEND[1] + hover + 0.18 * charge * math.cos(t * 62.0), BALL_SUSPEND[2]]
    if t < T_RELEASE:
        # Held on ferocious boot impact while lion's pure electricity floods into the ball!
        hu = span(t, T_SMASH, T_RELEASE)
        elec_surge = smooth(span(t, T_ELECTRIFY + 0.25, T_RELEASE))
        vib_amp = 0.32 + 0.52 * elec_surge
        vx = vib_amp * math.sin(t * 108.0)
        vy = vib_amp * 0.75 * math.cos(t * 92.0)
        p = lerp3(BALL_SUSPEND, BALL_RELEASE_POS, ease_in(hu, 1.35))
        return [p[0] + vx, p[1] + vy, p[2]]
    # Immediate, brutal gigavolt acceleration tearing steeply down into center-screen corridor straight at the goal!
    fu = span(t, T_RELEASE, T_END)
    dist_u = 0.44 * ease_out(fu, 1.55) + 0.56 * fu
    drop_u = ease_out(fu, 2.35)
    x = 0.0
    y = lerp(BALL_RELEASE_POS[1], BALL_GOAL_END[1], drop_u)
    z = lerp(BALL_RELEASE_POS[2], BALL_GOAL_END[2], dist_u)
    return [x, y, z]


def ball_track():
    spin, scale, angle = [], [], 0.0
    for f in range(FRAMES):
        t = f / KF
        if T_KICK <= t < T_APEX:
            angle -= 980.0 / KF
        elif T_APEX <= t < T_SMASH:
            charge = smooth(span(t, T_ROAR_START, T_CHARGE_FULL))
            angle -= (760.0 + 960.0 * charge) / KF
        elif T_SMASH <= t < T_RELEASE:
            angle += 1450.0 / KF
        elif t >= T_RELEASE:
            angle += 2400.0 / KF
        spin.append(author.euler([angle % 360.0, 0.0, 0.0]))

        if T_SMASH <= t < T_RELEASE:
            # Viscerally compressed/squashed flat along Z against the player's smashing boot!
            hu = span(t, T_SMASH, T_RELEASE)
            elec_swell = 0.14 * smooth(span(t, T_ELECTRIFY + 0.30, T_RELEASE))
            pulse_sq = 0.06 * math.sin(t * 68.0)
            sq_z = 0.34 + 0.08 * math.sin(hu * math.pi) + pulse_sq
            sc_xy = 1.0 + 0.24 + elec_swell + 0.05 * math.sin(t * 68.0)
            scale.append([sc_xy, sc_xy, max(0.54, 1.0 - sq_z + elec_swell * 0.4)])
        elif t >= T_RELEASE:
            # High-speed aerodynamic stretch along Z as it rockets toward goal!
            fu = span(t, T_RELEASE, T_RELEASE + 0.24)
            st = lerp(0.45, 0.18, smooth(fu))
            scale.append([1.0 - 0.12 * st, 1.0 - 0.12 * st, 1.0 + st])
        else:
            sq_k = 0.24 * pulse(t, T_KICK, 0.02, 0.08)
            roar_p = 0.10 * smooth(span(t, T_ROAR_START, T_CHARGE_FULL)) * (0.5 + 0.5 * math.sin(t * 32.0))
            scale.append([1.0 + 0.50 * sq_k + roar_p, 1.0 - sq_k + roar_p, 1.0 + 0.50 * sq_k + roar_p])
    return [ball_path(f / KF) for f in range(FRAMES)], spin, scale


# ---------------------------------------------------------------- Player choreography (Raion kick -> Aerial Power Smash -> Close-Up Hero Watch!)

arms = base_raion.arms
body_rig = base_raion.body_rig
solve_leg_ik = base_raion.solve_leg_ik
safe_look_at = base_raion.safe_look_at


def init_player_joints(body_nodes):
    return {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)],
                        "r": [list(n["r"]) for _ in range(FRAMES)]} for n in body_nodes}


def apply_pose_keys(joints, pose_keys):
    names = sorted({nm for _, p in pose_keys for nm in p})
    for nm in names:
        keys = [(k(t), p[nm]) for t, p in pose_keys if nm in p]
        for f, eul in enumerate(kit.pose_track(keys, FRAMES)):
            joints[nm]["r"][f] = author.euler(eul)

ATTACKER_KEYS = [
    # 1. Exact Raion athletic approach -> plant -> crisp loft-kick!
    (0.00,           {"waist": [16, 8, 0],    "chest": [8, -6, 0],   **arms((52, 24, 62), (54, -18, 58))}),
    (T_STEP1,        {"waist": [14, -10, 0],  "chest": [6, 8, 0],    **arms((50, -14, 60), (48, 26, 56))}),
    (T_PLANT,        {"waist": [14, -24, 6],  "chest": [6, 16, 3],   **arms((30, 46, 38), (44, -36, 56))}),
    (T_KICK,         {"waist": [-6, 10, 4],   "chest": [-4, -8, 2],  **arms((36, -18, 42), (34, 34, 38))}),
    (T_KICK + 0.20,  {"waist": [-16, 22, 3],  "chest": [-8, -12, 0], **arms((40, -30, 42), (34, 38, 34))}),
    (T_KICK_RECOVER, {"waist": [6, 4, 0],     "chest": [-2, -2, 0],  **arms((56, 12, 38), (56, 10, 36))}),

    # 2. Watching the lion roar & charge the suspended ball -> deep explosive launch coil!
    (T_ROAR_PEAK,    {"waist": [10, 14, 0],   "chest": [-8, 6, 0],   **arms((52, 16, 44), (50, 10, 46))}),
    (T_COIL,         {"waist": [42, -10, 0],  "chest": [18, 6, 0],   **arms((40, -38, 76), (40, -38, 76))}),
    (T_JUMP + 0.12,  {"waist": [6, -16, 4],   "chest": [-10, 10, 2], **arms((16, 58, 32), (18, 50, 38))}),

    # 3. Mid-air FEROCIOUS WIND-UP (body arched & twisted wide open, arms coiled for torque!)
    (T_WINDUP,       {"waist": [-14, -34, 14],"chest": [-12, 22, 8], **arms((18, 56, 44), (24, -40, 62))}),

    # 4. EXTREME POWER INSTEP SMASH & SUSTAINED IMPACT HOLD (straining into the ball with absolute ferocity!)
    (T_SMASH,        {"waist": [-20, 24, -18],"chest": [-10, -14, -8],**arms((26, -34, 52), (24, 52, 42))}),
    (T_SMASH + 0.18, {"waist": [-22, 26, -20],"chest": [-12, -16, -8],**arms((24, -36, 56), (22, 56, 46))}),
    (T_LION_VANISH,  {"waist": [-24, 28, -22],"chest": [-14, -18, -8],**arms((22, -38, 60), (20, 60, 50))}),
    (T_RELEASE - 0.04,{"waist": [-26, 30, -24],"chest": [-16, -20, -10],**arms((20, -40, 64), (18, 64, 54))}),

    # 5. EXPLOSIVE RELEASE FOLLOW-THROUGH -> Heroic athletic landing watching shot hurtle to goal!
    (T_RELEASE + 0.16,{"waist": [-28, 38, -12],"chest": [-14, -22, -6],**arms((34, -40, 38), (22, 62, 30))}),
    (T_PLAYER_LAND - 0.08,{"waist": [18, 12, 0],"chest": [6, -6, 0],  **arms((44, 22, 50), (42, -16, 50))}),
    (T_PLAYER_LAND,   {"waist": [32, 8, 2],   "chest": [14, -4, 0],  **arms((40, 30, 58), (38, -24, 56))}),
    (T_PLAYER_LAND + 0.24,{"waist": [16, -6, 0],"chest": [4, 6, 0],  **arms((52, 16, 44), (50, -12, 42))}),
    (T_END,           {"waist": [12, -8, 0],  "chest": [2, 8, 0],    **arms((54, 14, 38), (52, -10, 36))}),
]


def attacker_root_pos(t, rig):
    s = rig["scale"]
    hip_y = rig["hip_y"]

    # 1. Grounded approach & kick-up (identical clean clearance to Raion!)
    if t < T_COIL - 0.18:
        if t < T_PLANT:
            u = span(t, 0.0, T_PLANT)
            return [0.0, 0.0, lerp(-12.6, 0.2, ease_out(u, 1.35))]
        if t < T_KICK + 0.26:
            u = span(t, T_PLANT, T_KICK + 0.26)
            return [0.0, 0.0, lerp(0.2, 1.1, smooth(u))]
        u = smooth(span(t, T_KICK + 0.26, T_COIL - 0.18))
        return [lerp(0.0, 1.4, u), 0.0, lerp(1.1, 3.2, u)]

    # 2. Grounded jump coil crouch
    if t < T_JUMP:
        u = smooth(span(t, T_COIL - 0.18, T_JUMP))
        return [lerp(1.4, 2.0, u), 0.0, lerp(3.2, 4.2, u)]

    # 3. Explosive vertical aerial leap directly up behind BALL_SUSPEND!
    hold_y = BALL_SUSPEND[1] - hip_y + 0.2 * s
    hold_z = BALL_SUSPEND[2] - 10.1 * s
    hold_x = 2.4 * s
    if t < T_SMASH:
        u = span(t, T_JUMP, T_SMASH)
        arc = 3.2 * math.sin(math.pi * u)
        x = lerp(2.0, hold_x, smooth(u))
        y = lerp(0.0, hold_y, ease_out(u, 1.85)) + arc
        z = lerp(4.2, hold_z, ease_out(u, 1.35))
        return [x, y, z]

    # 4. Sustained mid-air impact hold: driving powerfully with fully extended leg into the vibrating ball!
    if t < T_RELEASE:
        bp = ball_path(t)
        hu = span(t, T_SMASH, T_RELEASE)
        elec_surge = smooth(span(t, T_ELECTRIFY + 0.25, T_RELEASE))
        vib = (0.22 + 0.32 * elec_surge) * math.sin(t * 102.0)
        return [
            hold_x + 0.35 * hu + vib * 0.7,
            bp[1] - hip_y + 0.2 * s + vib * 0.45,
            bp[2] - 10.1 * s + 0.40 * hu,
        ]

    # 5. Explosive release follow-through -> smooth parabolic landing at PLAYER_LAND_POS!
    rel_root = [hold_x + 0.35, BALL_RELEASE_POS[1] - hip_y + 0.2 * s, BALL_RELEASE_POS[2] - 10.1 * s + 0.40]
    if t < T_PLAYER_LAND:
        u = span(t, T_RELEASE, T_PLAYER_LAND)
        # Brief heroic hang during kick snap, then clean athletic drop to turf
        y = lerp(rel_root[1], 0.0, u ** 1.65) + 3.2 * u * (1.0 - u)
        x = lerp(rel_root[0], PLAYER_LAND_POS[0], smooth(u))
        z = lerp(rel_root[2], PLAYER_LAND_POS[2], ease_out(u, 1.35))
        return [x, max(0.0, y), z]

    # 6. Grounded heroic stance close to the camera watching the electrified shot hurtle to goal!
    skid = 1.6 * ease_out(span(t, T_PLAYER_LAND, T_PLAYER_LAND + 0.28), 2.2)
    return [PLAYER_LAND_POS[0], 0.0, PLAYER_LAND_POS[2] + skid]


def attacker_root_yaw(t):
    if t < T_JUMP:
        return lerp(0.0, 12.0, smooth(span(t, T_ROAR_START, T_COIL)))
    if t < T_WINDUP:
        return lerp(12.0, -18.0, smooth(span(t, T_JUMP, T_WINDUP)))
    if t < T_SMASH:
        return lerp(-18.0, 14.0, ease_in(span(t, T_WINDUP, T_SMASH), 1.6))
    if t < T_RELEASE:
        return 14.0 + 4.0 * span(t, T_SMASH, T_RELEASE)
    if t < T_PLAYER_LAND:
        return lerp(18.0, -24.0, smooth(span(t, T_RELEASE + 0.06, T_PLAYER_LAND)))
    return lerp(-24.0, -28.0, smooth(span(t, T_PLAYER_LAND, T_PLAYER_LAND + 0.35)))


def animate_cape_and_hair(joints, body_nodes):
    """High-energy wind & thunder-blast secondary physics for cape & hair (intense whipping during hold & shot release!)."""
    bind = {n["name"]: list(n["r"]) for n in body_nodes}
    for f in range(FRAMES):
        t = f / KF
        p0 = joints["root"]["t"][max(0, f - 1)]
        p1 = joints["root"]["t"][min(FRAMES - 1, f + 1)]
        vel_y = (p1[1] - p0[1]) * (KF * 0.5)
        speed = math.hypot(p1[0] - p0[0], p1[2] - p0[2]) * (KF * 0.5)

        roar_gale = 28.0 * lion_at(t)["kin"]["roar"]
        hold_gale = 48.0 * smooth(span(t, T_SMASH, T_SMASH + 0.16)) * (1.0 - smooth(span(t, T_RELEASE + 0.35, T_END)))
        release_blast = 22.0 * pulse(t, T_RELEASE + 0.10, 0.08, 0.90)
        jump_drag = max(0.0, vel_y) * 0.30 + max(0.0, -vel_y) * 0.55

        billow = min(68.0, 8.0 + speed * 0.48 + jump_drag + roar_gale + hold_gale + release_blast)
        freq = 18.0 + 16.0 * (1.0 if T_SMASH <= t <= T_RELEASE + 0.8 else 0.0)
        flutter1 = (5.0 + 0.10 * billow) * math.sin(t * freq)
        flutter2 = (8.0 + 0.16 * billow) * math.sin(t * freq - 1.1) + 4.0 * math.sin(t * 33.0)
        sway = 5.5 * math.sin(t * 11.0)

        m1_deg = max(4.0, min(70.0, billow + flutter1))
        m2_deg = max(-10.0, min(46.0, 0.38 * billow + flutter2))
        hair_deg = max(0.0, min(40.0, 0.42 * billow + 0.48 * flutter1))

        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(author.euler([0.0, sway, m1_deg]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(author.euler([0.0, sway * 0.8, m2_deg]), bind["mant2"])
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(author.euler([0.0, 0.0, hair_deg]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = author.mul3(author.euler([0.0, 0.0, sign * 0.26 * hair_deg]), bind[side])


def attacker_track(body_nodes):
    joints = init_player_joints(body_nodes)
    rig = body_rig(body_nodes)
    s, hip_x, ankle_h = rig["scale"], rig["hip"], rig["ankle_h"]

    apply_pose_keys(joints, ATTACKER_KEYS)

    def waist_dy(t):
        dy = -0.9
        dy -= 1.5 * pulse(t, T_PLANT, 0.14, 0.18)
        dy -= 4.6 * pulse(t, T_COIL, 0.14, 0.10)
        dy -= 4.0 * pulse(t, T_PLAYER_LAND + 0.08, 0.10, 0.32)
        if t >= T_PLAYER_LAND + 0.36:
            dy = lerp(dy, -1.3, smooth(span(t, T_PLAYER_LAND + 0.36, T_PLAYER_LAND + 0.62)))
        return dy * s

    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = attacker_root_pos(t, rig)
        joints["root"]["r"][f] = kit.yaw(attacker_root_yaw(t))
        joints["waist"]["t"][f][1] = rig["waist_y"] + waist_dy(t)

    # Solve 100% clean pole-vector leg IK across every single frame!
    for f in range(FRAMES):
        t = f / KF
        rp = joints["root"]["t"][f]
        rr_inv = kit.transpose(joints["root"]["r"][f])

        def to_local(world_pt):
            return kit.apply3(sub3(world_pt, rp), rr_inv)

        # ---- Phase A: Exact Raion straight-leg soccer loft-kick (0.00 -> T_COIL - 0.18) ----
        if t < T_COIL - 0.18:
            # Left plant leg
            if t < T_STEP1:
                u = smooth(span(t, 0.0, T_STEP1))
                lf = [hip_x + 0.6 * s, ankle_h + 2.0 * math.sin(math.pi * u), lerp(-13.4, -5.6, u)]
                la = math.sin(math.pi * u) * 0.8
            elif t < T_PLANT:
                u = smooth(span(t, T_STEP1, T_PLANT))
                lf = [lerp(hip_x + 0.6 * s, 2.4 * s, u), ankle_h + 2.0 * math.sin(math.pi * u), lerp(-5.6, 2.5, u)]
                la = math.sin(math.pi * u) * 0.8
            elif t < T_KICK + 0.28:
                rise = 0.4 * pulse(t, T_KICK + 0.14, 0.08, 0.14)
                lf = [2.4 * s, ankle_h + rise, 2.5]
                la = clamp_u(rise)
            else:
                u = smooth(span(t, T_KICK + 0.28, T_COIL - 0.18))
                lf = [lerp(2.4 * s, rp[0] + (hip_x + 1.0 * s), u),
                      ankle_h + 1.6 * math.sin(math.pi * u), lerp(2.5, rp[2] + 1.0, u)]
                la = math.sin(math.pi * u) * 0.5
            solve_leg_ik(joints, "L", f, to_local(lf), [0.14, 0.25, 0.96],
                         air_foot_euler=[14.0, 0.0, 0.0], air_weight=la)

            # Right straight-leg loft kick
            hip_r_loc = add3(kit.apply3(joints["leg1R"]["t"][f], joints["waist"]["r"][f]), joints["waist"]["t"][f])
            r_ext = 0.968 * rig["leg"]
            p_hit_world = [-0.25, 2.1, BALL_START[2] - 0.55]

            if t < T_STEP1:
                rf_loc = to_local([-(hip_x + 0.5 * s), ankle_h, -10.8])
                ra, rpole = 0.0, [-0.12, 0.25, 0.96]
            elif t < T_PLANT:
                u = smooth(span(t, T_STEP1, T_PLANT))
                rf_loc = to_local([-(hip_x + 0.9 * s), lerp(ankle_h, ankle_h + 4.8 * s, u), lerp(-10.8, rp[2] - 5.2 * s, u)])
                ra, rpole = u, [-0.14, lerp(0.25, 0.02, u), 0.96]
            elif t < T_KICK:
                u = span(t, T_PLANT, T_KICK)
                p_back = [-(hip_x + 0.9 * s), ankle_h + 4.8 * s, rp[2] - 5.2 * s]
                wx = lerp(p_back[0], p_hit_world[0], ease_in(u, 1.4))
                wy = lerp(p_back[1], p_hit_world[1], ease_out(u, 1.35)) - 1.2 * s * math.sin(math.pi * u)
                wz = lerp(p_back[2], p_hit_world[2], ease_in(u, 1.55))
                rf_loc = to_local([wx, max(1.6, wy), wz])
                ra, rpole = 1.0, [-0.14, lerp(0.02, 0.44, smooth(u)), lerp(0.96, 0.89, smooth(u))]
            elif t < T_KICK + 0.24:
                u = ease_out(span(t, T_KICK, T_KICK + 0.24), 1.85)
                hit_loc = to_local(p_hit_world)
                ang0 = math.atan2(hit_loc[2] - hip_r_loc[2], max(0.5, hip_r_loc[1] - hit_loc[1]))
                ang = lerp(ang0, math.radians(76.0), u)
                rf_loc = [
                    lerp(hit_loc[0], -(hip_x + 0.55 * s), u),
                    hip_r_loc[1] - r_ext * math.cos(ang),
                    hip_r_loc[2] + r_ext * math.sin(ang),
                ]
                ra, rpole = 1.0, [-0.14, lerp(0.44, 0.86, u), lerp(0.89, 0.50, u)]
            elif t < T_KICK_RECOVER + 0.16:
                u = smooth(span(t, T_KICK + 0.24, T_KICK_RECOVER + 0.16))
                end_ang = math.radians(76.0)
                start_loc = [-(hip_x + 0.55 * s), hip_r_loc[1] - r_ext * math.cos(end_ang), hip_r_loc[2] + r_ext * math.sin(end_ang)]
                land_loc = to_local([rp[0] - (hip_x + 0.8 * s), ankle_h, rp[2] - 0.6])
                rf_loc = lerp3(start_loc, land_loc, u)
                ra, rpole = 1.0 - u, [-0.14, lerp(0.86, 0.25, u), lerp(0.50, 0.96, u)]
            else:
                rf_loc = to_local([rp[0] - (hip_x + 1.0 * s), ankle_h, rp[2] - 1.2])
                ra, rpole = 0.0, [-0.14, 0.25, 0.96]
            solve_leg_ik(joints, "R", f, rf_loc, rpole, air_foot_euler=[32.0, 0.0, 0.0], air_weight=ra)

        # ---- Phase B: Deep explosive takeoff coil ----
        elif t < T_JUMP:
            u = smooth(span(t, T_COIL - 0.18, T_JUMP))
            solve_leg_ik(joints, "L", f, [hip_x + 1.4 * s, ankle_h, lerp(1.0 * s, 1.8 * s, u)], [0.18, 0.30, 0.93])
            solve_leg_ik(joints, "R", f, [-(hip_x + 1.4 * s), ankle_h, lerp(-1.2 * s, -1.8 * s, u)], [-0.18, 0.30, 0.93])

        # ---- Phase C: Ferocious Aerial Leap -> Wind-Up -> SMASH -> Impact Hold -> Explosive Follow-Through ----
        elif t < T_RELEASE + 0.16:
            bp = ball_path(t)
            ball_contact_world = [bp[0], bp[1] - 0.15, bp[2] - 2.35]

            # Left balance/spring leg: drives up hard on jump, then tucks powerfully underneath/back for aerial volley balance!
            if t < T_WINDUP:
                u = smooth(span(t, T_JUMP, T_WINDUP))
                l_loc = lerp3([hip_x + 1.4 * s, ankle_h, 1.8 * s], [hip_x + 2.8 * s, rig["hip_y"] - 4.2 * s, 2.2 * s], u)
                pl = [0.30, 0.38, 0.87]
            elif t < T_SMASH:
                u = smooth(span(t, T_WINDUP, T_SMASH))
                l_loc = lerp3([hip_x + 2.8 * s, rig["hip_y"] - 4.2 * s, 2.2 * s],
                              [hip_x + 3.2 * s, rig["hip_y"] - 5.2 * s, -2.8 * s], u)
                pl = [0.36, 0.24, 0.90]
            else:
                l_loc = [hip_x + 3.2 * s, rig["hip_y"] - 5.2 * s, -2.8 * s]
                pl = [0.36, 0.24, 0.90]
            solve_leg_ik(joints, "L", f, l_loc, pl, air_foot_euler=[26.0, 0.0, 0.0], air_weight=1.0)

            # Right kicking leg: extends on launch -> COCKS WAY BACK -> WHIPS STRAIGHT INTO BALL -> HOLDS SOLIDLY -> SNAPS THROUGH!
            r_cocked = [-(hip_x + 2.6 * s), rig["hip_y"] - 4.4 * s, -6.2 * s]
            r_contact = to_local(ball_contact_world)
            if t < T_WINDUP:
                u = smooth(span(t, T_JUMP, T_WINDUP))
                r_loc = lerp3([-(hip_x + 1.4 * s), ankle_h, -1.8 * s], r_cocked, u)
                rpole = [-0.26, 0.05, 0.96]
                r_fdeg = lerp(20.0, 42.0, u)
            elif t < T_SMASH:
                # Lightning-fast ferocious whip from cocked-back into exact back of ball!
                u = ease_in(span(t, T_WINDUP, T_SMASH), 2.1)
                mid_dip = -2.0 * s * math.sin(math.pi * u)
                r_loc = lerp3(r_cocked, r_contact, u)
                r_loc[1] += mid_dip
                rpole = [-0.22, lerp(0.08, 0.72, u), lerp(0.96, 0.65, u)]
                r_fdeg = lerp(42.0, 38.0, u)
            elif t < T_RELEASE:
                # Locked solidly onto the back of the compressed vibrating ball!
                r_loc = r_contact
                rpole = [-0.22, 0.76, 0.61]
                r_fdeg = 38.0
            else:
                # Explosive follow-through snapping high & forward as the ball rockets off the boot!
                u = ease_out(span(t, T_RELEASE, T_RELEASE + 0.16), 1.8)
                r_follow = [-(hip_x + 0.4 * s), rig["hip_y"] + 4.4 * s, 7.2 * s]
                r_loc = lerp3(r_contact, r_follow, u)
                rpole = [-0.18, 0.88, 0.44]
                r_fdeg = 42.0
            solve_leg_ik(joints, "R", f, r_loc, rpole, air_foot_euler=[r_fdeg, 0.0, 0.0], air_weight=1.0)

        # ---- Phase D: Athletic descent & heroic grounded wide stance watching ball hurtle to goal! ----
        elif t < T_PLAYER_LAND + 0.04:
            u = smooth(span(t, T_RELEASE + 0.16, T_PLAYER_LAND))
            l_start = [hip_x + 3.2 * s, rig["hip_y"] - 5.2 * s, -2.8 * s]
            r_start = [-(hip_x + 0.4 * s), rig["hip_y"] + 4.4 * s, 7.2 * s]
            l_end = [hip_x + 1.8 * s, ankle_h, 2.2 * s]
            r_end = [-(hip_x + 1.8 * s), ankle_h, -2.4 * s]
            solve_leg_ik(joints, "L", f, lerp3(l_start, l_end, u), [0.22, 0.34, 0.91],
                         air_foot_euler=[lerp(24.0, 4.0, u), 0.0, 0.0], air_weight=1.0 - u)
            solve_leg_ik(joints, "R", f, lerp3(r_start, r_end, u), [-0.22, 0.34, 0.91],
                         air_foot_euler=[lerp(36.0, 4.0, u), 0.0, 0.0], air_weight=1.0 - u)
        else:
            for side, sign, z_off in (("L", 1.0, 2.2), ("R", -1.0, -2.4)):
                wf = [rp[0] + sign * (hip_x + 1.8 * s), ankle_h, rp[2] + z_off * s]
                solve_leg_ik(joints, side, f, to_local(wf), [sign * 0.20, 0.34, 0.91])

    # Head tracking: ball -> roaring lion & charging ball -> locked fiercely on ball -> watching ball hurtle to goal!
    for f in range(FRAMES):
        t = f / KF
        bp = ball_path(t)
        if t < T_ROAR_START:
            gaze = [bp[0], bp[1], max(bp[2], 10.0)]
        elif t < T_JUMP:
            gaze = lerp3(BALL_SUSPEND, lion_at(t)["head"], 0.22 * lion_at(t)["kin"]["roar"])
        elif t < T_RELEASE:
            gaze = bp
        else:
            # Watch the hurtling ball fly straight toward goal!
            gaze = [bp[0], max(16.0, bp[1]), max(bp[2], 90.0)]
        joints["head"]["r"][f] = safe_look_at(joints, f, gaze, max_pitch_up=40.0, max_yaw=42.0, weight=0.84)

    animate_cape_and_hair(joints, body_nodes)
    return [joints[n["name"]] for n in body_nodes]


def player_nsbca(body_nodes):
    return author.build_nsbca("pcm", FRAMES, attacker_track(body_nodes))


# ---------------------------------------------------------------- Cinematography

def camera_at(cut_nn, t):
    b = ball_path(t)
    lk = lion_at(t)
    a, c_end = CUT_MAP[cut_nn]
    u = span(t, a, c_end)

    # Cut 00: Low 3/4 kick-up -> BOMBASTIC sweeping sky-track following the lion's explosive full-height rocket jump!
    if cut_nn == "00":
        j = add3(kit.shake(t * KF, T_KICK * KF, 1.3, decay=2.8, length=8),
                 kit.shake(t * KF, T_LION_JUMP * KF, 3.2, decay=2.8, length=11))
        rise = smooth(span(t, T_LION_JUMP - 0.06, T_LION_APEX + 0.06))
        eye = [
            lerp(-40.0, -28.0, rise) + j[0],
            lerp(10.5, 48.0, ease_out(rise, 1.45)) + j[1],
            lerp(22.0, -20.0, rise) + j[2],
        ]
        look = [
            lerp(4.8, 12.0, rise),
            lerp(12.5, 57.5, ease_out(rise, 1.40)) - 2.0 * smooth(span(rise, 0.72, 1.0)),
            lerp(1.5, 16.5, rise),
        ]
        return eye, look

    # Cut 01: BOMBASTIC HERO ROAR — LION ON LEFT (+X), BALL ON RIGHT (0), camera on -Z side facing toward goal!
    # Sweeps & punches IN hard on the violent roar thrust (T_ROAR_START), then orbits dynamically around the roaring beast!
    if cut_nn == "01":
        roar_vib = 0.95 * lk["kin"]["roar"] * math.sin(t * 82.0)
        j = kit.shake(t * KF, T_ROAR_START * KF, 3.6, decay=3.0, length=13)
        if t < T_ROAR_START:
            # Quick tense pull-in during lion's head rear-back anticipation!
            au = smooth(span(t, a, T_ROAR_START))
            eye = [lerp(-14.5, -12.0, au) + j[0], lerp(48.0, 51.0, au) + j[1], lerp(-24.0, -21.0, au) + j[2]]
            look = [lerp(11.5, 10.5, au), lerp(55.5, 56.0, au), lerp(16.5, 17.0, au)]
            return eye, look
        ru = span(t, T_ROAR_START, c_end)
        punch = ease_out(span(ru, 0.0, 0.22), 2.2)
        orbit = smooth(span(ru, 0.16, 1.0))
        eye = [
            lerp(-12.0, -5.5, punch) + lerp(0.0, -7.5, orbit) + j[0] + roar_vib * 0.55,
            lerp(51.0, 53.5, punch) + lerp(0.0, 4.5, orbit) + j[1] + roar_vib * 0.65,
            lerp(-21.0, -14.5, punch) + lerp(0.0, -4.5, orbit) + j[2],
        ]
        look = [
            lerp(10.5, 9.5, punch) + lerp(0.0, -1.2, orbit),
            lerp(56.0, 55.8, punch),
            lerp(17.0, 17.6, punch),
        ]
        return eye, look

    # Cut 02: FRONT-3/4 HERO STRIKE CAMERA (+Z side!) showing Kidou's face, goggles & ferocious aerial strike
    # properly while framing the still-roaring lion beside the ball at the same height!
    if cut_nn == "02":
        j = add3(kit.shake(t * KF, T_JUMP * KF, 1.5, decay=2.4, length=7),
                 kit.shake(t * KF, T_SMASH * KF, 4.2, decay=2.8, length=10))
        if t < T_SMASH:
            lu = ease_out(span(t, a, T_SMASH), 1.45)
            eye = [
                lerp(-28.0, -16.5, lu) + j[0],
                lerp(22.0, 53.0, lu) + j[1],
                lerp(52.0, 59.0, lu) + j[2],
            ]
            look = [
                lerp(5.5, 7.5, lu),
                lerp(28.0, 54.8, lu),
                lerp(13.0, 16.5, lu),
            ]
            return eye, look
        eye = [-16.5 + j[0], 53.5 + j[1], 59.5 + j[2]]
        look = [7.5, 55.0, 16.5]
        return eye, look

    # Cut 03: Seamless FRONT-3/4 continuation (+Z side!) showing Kidou's face & straining kick-hold properly
    # while the roaring lion beside the ball lunges & erupts 100% into pure electricity pouring into the ball!
    if cut_nn == "03":
        elec_shk = 0.65 * smooth(span(t, T_ELECTRIFY + 0.12, T_RELEASE)) * math.sin(t * 98.0)
        j = add3(kit.shake(t * KF, T_ELECTRIFY * KF, 2.4, decay=2.8, length=10),
                 kit.shake(t * KF, T_LION_VANISH * KF, 3.0, decay=3.0, length=12))
        if t < T_LION_VANISH + 0.35:
            su = smooth(span(t, a, T_LION_VANISH + 0.35))
            eye = [
                lerp(-16.5, -19.0, su) + j[0] + elec_shk * 0.55,
                lerp(53.5, 54.5, su) + j[1] + elec_shk * 0.55,
                lerp(59.5, 61.0, su) + j[2],
            ]
            look = [
                lerp(7.5, 6.2, su),
                lerp(55.0, 55.5, su),
                lerp(16.5, 17.0, su),
            ]
            return eye, look
        pu = ease_out(span(t, T_LION_VANISH + 0.35, c_end), 1.45)
        eye = [
            lerp(-19.0, -25.0, pu) + j[0] + elec_shk * 0.65,
            lerp(54.5, 55.5, pu) + j[1] + elec_shk * 0.65,
            lerp(61.0, 44.0, pu) + j[2],
        ]
        look = [
            lerp(6.2, 0.8, pu),
            lerp(55.5, 56.0, pu),
            lerp(17.0, 18.0, pu),
        ]
        return eye, look

    # Cut 04: Clean release framing (ball NEVER clips off top or behind TP bar!) -> heroic over-the-shoulder close-up
    # watching the colossal gigavolt lightning discharge & continuous channel tear across the stadium toward goal!
    j = add3(kit.shake(t * KF, T_RELEASE * KF, 5.2, decay=2.8, length=14),
             add3(kit.shake(t * KF, (T_RELEASE + 0.40) * KF, 2.4, decay=2.4, length=9),
                  kit.shake(t * KF, T_PLAYER_LAND * KF, 1.0, decay=2.2, length=6)))
    if t < T_PLAYER_LAND + 0.02:
        lu = smooth(span(t, a, T_PLAYER_LAND + 0.02))
        eye = [
            lerp(-26.0, -14.2, lu) + j[0],
            lerp(48.0, 20.0, lu) + j[1],
            lerp(-14.0, -5.5, lu) + j[2],
        ]
        look = [
            lerp(0.8, 4.2, lu),
            lerp(54.0, 22.0, lu),
            lerp(48.0, 148.0, lu),
        ]
        return eye, look
    wu = smooth(span(t, T_PLAYER_LAND + 0.02, c_end))
    eye = [
        lerp(-13.8, -12.0, wu) + j[0],
        lerp(20.0, 20.4, wu) + j[1],
        lerp(-5.5, -1.5, wu) + j[2],
    ]
    look = [
        lerp(4.2, 5.5, wu),
        lerp(23.0, 20.5, wu),
        lerp(145.0, 210.0, wu),
    ]
    return eye, look


def camera_roll(cut_nn, t):
    if cut_nn == "00":
        return 10.5 * pulse(t, T_LION_JUMP + 0.14, 0.14, 0.36) - 6.0 * smooth(span(t, T_LION_APEX - 0.12, CUT_MAP["00"][1]))
    if cut_nn == "01":
        return -9.5 * pulse(t, T_ROAR_START + 0.08, 0.08, 0.55) - 4.0 * lk_roar_val(t)
    if cut_nn == "02":
        return 9.5 * pulse(t, T_SMASH, 0.20, 0.14)
    if cut_nn == "03":
        return -8.0 * pulse(t, T_LION_VANISH, 0.25, 0.65)
    if cut_nn == "04":
        return 6.0 * pulse(t, T_RELEASE + 0.04, 0.06, 0.35)
    return 0.0


def lk_roar_val(t):
    return lion_at(t)["kin"]["roar"]


def primary_eye(f):
    t = f / KF
    for nn, start, end in CUTS:
        if start <= f < end:
            return camera_at(nn, t)[0]
    return camera_at(CUTS[-1][0], t)[0]


# ---------------------------------------------------------------- 3D Effect mesh helpers

class Part:
    def __init__(self, name, texture, polygons, poly_id, scroll_v=0.0, frames=FRAMES, **material):
        self.name = name
        self.texture = texture
        self.polygons = polygons
        self.poly_id = poly_id
        self.scroll_v = scroll_v
        self.material = material
        self.t = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.r = [kit.IDENTITY for _ in range(frames)]
        self.s = [[0.0, 0.0, 0.0] for _ in range(frames)]
        self.alpha = [0] * frames

    def show(self, f, pos, rot, scale, alpha, max_alpha=28):
        a = max(0, min(max_alpha, round(alpha)))
        if a <= 0:
            return
        self.t[f] = list(pos)
        self.r[f] = list(rot)
        self.s[f] = [scale, scale, scale] if isinstance(scale, (int, float)) else list(scale)
        self.alpha[f] = a

    def billboard(self, f, pos, eye, scale, alpha, spin=0.0):
        self.show(f, pos, kit.billboard(pos, eye, spin), scale, alpha)
square = base_raion.square
ground_quad = base_raion.ground_quad
cross_quad_3d = base_raion.cross_quad_3d
zigzag_bolt_3d = base_raion.zigzag_bolt_3d
bolt_cage_mesh = base_raion.bolt_cage_mesh
crackle_arc_mesh = base_raion.crackle_arc_mesh
burst_star_mesh = base_raion.burst_star_mesh
launch_burst_mesh = base_raion.launch_burst_mesh
orient_along_dir = base_raion.orient_along_dir


def helical_stream_mesh(length=22.0, radius=2.6, turns=1.6, segs=8, width=3.4, phase=0.0,
                        taper_tail=True, rgb=(0.86, 0.98, 1.0)):
    """Crooked helical 3D lightning stream along local -Z (0 -> -length), built for fast NSBTA V-scrolling!"""
    pts = []
    for i in range(segs + 1):
        u = i / segs  # 0 = head (z=0), 1 = tail (z=-length)
        z = -u * length
        ang = phase + u * turns * math.tau
        rad = radius * (0.28 + 0.72 * (u ** 0.70))
        # Add sharp jagged lightning kinks so it reads as fierce electricity, never a smooth tube!
        kink_r = 0.45 * radius * math.sin(i * 3.7 + phase * 2.1) * math.sin(math.pi * u)
        pts.append([(rad + kink_r) * math.cos(ang), (rad + kink_r) * math.sin(ang), z])

    polys = []
    for i in range(segs):
        u0, u1 = i / segs, (i + 1) / segs
        w0 = width * (lerp(1.15, 0.55, u0) if taper_tail else 1.0)
        w1 = width * (lerp(1.15, 0.55, u1) if taper_tail else 1.0)
        p0, p1 = pts[i], pts[i + 1]
        d = sub3(p1, p0)
        ax = kit.unit(d)
        ref = [0.0, 1.0, 0.0] if abs(ax[1]) < 0.85 else [1.0, 0.0, 0.0]
        ut = kit.unit(kit.cross(ax, ref))
        vt = kit.cross(ax, ut)
        v0, v1 = u0 * 2.0, u1 * 2.0
        for side_v in (ut, vt):
            o0, o1 = scale3(side_v, w0 * 0.5), scale3(side_v, w1 * 0.5)
            polys.append([
                (sub3(p0, o0), (0.0, v0), rgb),
                (add3(p0, o0), (1.0, v0), rgb),
                (add3(p1, o1), (1.0, v1), rgb),
                (sub3(p1, o1), (0.0, v1), rgb),
            ])
    return polys


def spear_corona_mesh(length=32.0, radius=11.5, rgb=(1.0, 1.0, 1.0)):
    """Enormous jagged forward-pointed gigavolt spearhead enveloping the football along local -Z."""
    polys = []
    for k_i in range(4):
        ang = k_i * (math.pi / 4.0)
        c, s = math.cos(ang), math.sin(ang)
        p_tip = (0.0, 0.0, 7.5)
        p_a = (-radius * c, -radius * s, -length)
        p_b = (radius * c, radius * s, -length)
        p_ma = (-radius * 0.72 * c, -radius * 0.72 * s, -length * 0.28)
        p_mb = (radius * 0.72 * c, radius * 0.72 * s, -length * 0.28)
        polys.append([(p_tip, (0.5, 0.0), rgb), (p_ma, (0.0, 0.45), rgb), (p_mb, (1.0, 0.45), rgb)])
        polys.append([(p_ma, (0.0, 0.45), rgb), (p_a, (0.0, 1.0), rgb), (p_b, (1.0, 1.0), rgb), (p_mb, (1.0, 0.45), rgb)])
    return polys


def channel_bolt_mesh(length=30.0, amp=3.8, width=10.5, segs=8, seed=0.0, fork=True, rgb=(1.0, 1.0, 1.0)):
    """Violently jagged 3D gigavolt lightning conduit along local -Z (0 = head -> -length = tail), tiled for NSBTA V-scroll!"""
    pts = [[0.0, 0.0, 0.0]]
    for i in range(1, segs):
        u = i / segs
        env = math.sin(math.pi * u) ** 0.60
        sx = 1.0 if ((i + int(seed * 7)) % 2 == 0) else -1.0
        sy = 1.0 if ((i + int(seed * 13)) % 2 == 1) else -1.0
        kx = sx * amp * env * (0.60 + 0.40 * abs(math.sin(i * 4.1 + seed * 3.7)))
        ky = sy * amp * 0.85 * env * (0.50 + 0.50 * abs(math.cos(i * 5.7 + seed * 2.9)))
        pts.append([kx, ky, -u * length])
    pts.append([0.0, 0.0, -length])

    polys = []
    for i in range(segs):
        u0, u1 = i / segs, (i + 1) / segs
        p0, p1 = pts[i], pts[i + 1]
        d = sub3(p1, p0)
        ax = kit.unit(d)
        ref = [0.0, 1.0, 0.0] if abs(ax[1]) < 0.85 else [1.0, 0.0, 0.0]
        ut = kit.unit(kit.cross(ax, ref))
        vt = kit.cross(ax, ut)
        v0, v1 = u0 * 3.0, u1 * 3.0
        w0 = width * lerp(1.18, 0.82, u0)
        w1 = width * lerp(1.18, 0.82, u1)
        for side_v in (ut, vt):
            o0, o1 = scale3(side_v, w0 * 0.5), scale3(side_v, w1 * 0.5)
            polys.append([
                (sub3(p0, o0), (0.0, v0), rgb),
                (add3(p0, o0), (1.0, v0), rgb),
                (add3(p1, o1), (1.0, v1), rgb),
                (sub3(p1, o1), (0.0, v1), rgb),
            ])
    if fork:
        for fi in (2, 4, 6):
            if fi >= len(pts) - 1:
                continue
            orig = pts[fi]
            sgn = 1.0 if (fi + int(seed * 5)) % 2 == 0 else -1.0
            fdir = kit.unit([sgn * 0.85, (0.55 if fi == 4 else -0.45), -0.45])
            fmid = add3(orig, scale3(fdir, 5.5))
            fend = add3(fmid, scale3(kit.unit([sgn * 0.9, -0.35, -0.35]), 5.0))
            polys += cross_quad_3d(fmid, orig, width * 0.52, rgb)
            polys += cross_quad_3d(fend, fmid, width * 0.36, rgb)
    return polys


def ground_strike_bolt_mesh(seed=0.0, rgb=(0.88, 0.99, 1.0)):
    """Forked secondary lightning bolt striking down from local (0, 26, 0) straight into the turf at (0, 0, 0)!"""
    return (zigzag_bolt_3d([0.0, 26.0, 0.0], [0.0, 0.0, 0.0], segs=4, amp=4.8, width=5.4, seed=seed, fork=True, rgb=rgb)
            + zigzag_bolt_3d([1.5, 18.0, 1.0], [-7.5, 0.0, 3.0], segs=3, amp=2.6, width=3.2, seed=seed + 3.1, fork=False, rgb=(1.0, 0.96, 0.58)))


def debris_fountain_mesh(rgb=(1.0, 1.0, 1.0)):
    """Crossed upright turf debris + electric spark burst kicking up off the grass on ground strike."""
    h = 4.0
    return [
        [((-h, 0.0, 0.0), (0.0, 1.0), rgb), ((h, 0.0, 0.0), (1.0, 1.0), rgb),
         ((h, 2 * h, 0.0), (1.0, 0.0), rgb), ((-h, 2 * h, 0.0), (0.0, 0.0), rgb)],
        [((0.0, 0.0, -h), (0.0, 1.0), rgb), ((0.0, 0.0, h), (1.0, 1.0), rgb),
         ((0.0, 2 * h, h), (1.0, 0.0), rgb), ((0.0, 2 * h, -h), (0.0, 0.0), rgb)],
    ]


def curved_arc_mesh(seed=0.0, width=3.2, rgb=(0.86, 0.98, 1.0)):
    """Unit-length (0 -> +Z = 10.0) jagged crooked 3D lightning bridge for connecting lion -> ball!"""
    return zigzag_bolt_3d([0.0, 0.0, 0.0], [0.0, 0.0, 10.0], segs=4, amp=1.65, width=width, seed=seed, fork=True, rgb=rgb)


# ---------------------------------------------------------------- Effect 1: Sculpted Golden Electric Lion (eff10989001)

def lion_effect():
    opaque = {"cull": "front", "depthUpdate": False}
    parts = [
        Part("torso_chest", "lion_fur", base_raion.build_lion_torso_chest(), 16, **opaque),
        Part("torso_hip", "lion_fur", base_raion.build_lion_torso_hip(), 16, **opaque),
        Part("neck", "lion_fur", base_raion.build_lion_neck(), 16, **opaque),
        Part("mane_core", "lion_mane_core", base_raion.build_lion_mane_core(), 16, **opaque),
        Part("head_upper", "lion_face", base_raion.build_lion_head(), 16, **opaque),
        Part("jaw_lower", "lion_face", base_raion.build_lion_jaw(), 16, **opaque),
    ]
    for level, builder, front, hind in (
        ("u", base_raion.build_lion_upper_leg, (7.6, 2.6), (8.0, 2.9)),
        ("l", base_raion.build_lion_lower_leg, (FOREARM, 1.60), (SHIN, 1.65)),
    ):
        for code in ("fl", "fr", "bl", "br"):
            is_front = code.startswith("f")
            mesh = builder(*(front if is_front else hind), is_front=is_front)
            parts.append(Part(f"leg_{code}_{level}", "lion_fur", mesh, 16, **opaque))
    for code in ("fl", "fr", "bl", "br"):
        if code[0] == "b":
            parts.append(Part(f"hock_{code}", "lion_fur", base_raion.build_lion_hock(), 16, **opaque))
        parts.append(Part(f"paw_{code}", "lion_fur", base_raion.build_lion_paw(code[0] == "f"), 16, **opaque))
    parts.extend([
        Part("tail_base", "lion_fur", base_raion.build_lion_tail_base(), 16, **opaque),
        Part("tail_tip", "lion_mane_core", base_raion.build_lion_tail_tip(), 16, **opaque),
        Part("mane_outer", "lion_mane", base_raion.build_lion_mane(), 30, cull="none", depthUpdate=False),
    ])
    by_name = {p.name: p for p in parts}

    for f in range(FRAMES):
        lk = LION_CACHE[f]
        if not lk["visible"]:
            continue
        kin = lk["kin"]
        a_base = kin["alpha"]
        mane_a = min(28.0, a_base * 0.92 + 2.5 * kin["flash"])
        for nm, (pos, rot, sc) in lk["parts"].items():
            is_glow = (nm == "mane_outer")
            by_name[nm].show(f, pos, rot, sc, mane_a if is_glow else a_base, max_alpha=28 if is_glow else 31)

    return parts


# ---------------------------------------------------------------- Effect 2: Roar Power-Up, Ball Aura, Smash Impact & Crackles (eff10989002)

def _crackle_rand(seed):
    v = math.sin(seed * 12.9898 + 78.233) * 43758.5453
    return v - math.floor(v)


def roar_and_impact_effect():
    """30 fps Roar shockwaves, suspended ball electric power-up, ferocious smash impact hold & mid-air crackles!"""
    kick_rg  = Part("kick_rg",  "dust_ring",   ground_quad(8, (1.0, 0.96, 0.78)), 30)
    kick_sp  = Part("kick_sp",  "elec_flash",  square(8, (0.90, 0.98, 1.0)),      31)
    jmp_rg   = Part("jmp_rg",   "dust_ring",   ground_quad(8, (1.0, 0.96, 0.80)), 32)
    jmp_sp   = Part("jmp_sp",   "elec_bolt_a", launch_burst_mesh((0.86, 0.98, 1.0)), 33)

    # 4 sonic/electric roar shockwave rings traveling from lion's open jaws -> suspended ball!
    roar_rings = [Part(f"roar_r{i}", "roar_ring" if i % 2 == 0 else "elec_ring",
                       square(8, (1.0, 0.95, 0.65) if i % 2 == 0 else (0.82, 0.98, 1.0)), 34 + i)
                  for i in range(4)]
    roar_arcs = [Part(f"roar_a{i}", "elec_bolt_a" if i != 1 else "elec_bolt_b",
                      curved_arc_mesh(seed=i * 2.3 + 0.5, width=2.4,
                                      rgb=(0.86, 0.98, 1.0) if i != 1 else (1.0, 0.96, 0.62)), 38 + i)
                 for i in range(3)]

    # Multi-layered blazing electric aura around the charging -> held -> flying ball!
    ball_core = Part("ball_cr", "charge_orb",  square(8, (0.86, 0.99, 1.0)), 41)
    ball_halo = Part("ball_hl", "elec_ring",   square(8, (1.0, 0.95, 0.60)), 42)
    ball_fl   = Part("ball_fl", "elec_flash",  square(8, (1.0, 0.99, 0.88)), 43)
    b_cage_c  = Part("b_cg_c",  "elec_cluster", bolt_cage_mesh(6, 4.6, 4.6, 5.2, 2.2, 0.4, (0.84, 0.98, 1.0)), 44)
    b_cage_g  = Part("b_cg_g",  "elec_bolt_b",  bolt_cage_mesh(5, 4.2, 4.2, 4.8, 2.0, 3.7, (1.0, 0.96, 0.62)), 45)

    # Smash impact + repeating pressure shockwaves during the ~2s impact hold!
    imp_fl    = Part("imp_fl",  "elec_flash",  square(8, (1.0, 0.99, 0.86)), 46)
    imp_r0    = Part("imp_r0",  "elec_ring",   square(8, (0.82, 0.98, 1.0)), 47)
    imp_r1    = Part("imp_r1",  "roar_ring",   square(8, (1.0, 0.95, 0.62)), 48)
    imp_br    = Part("imp_br",  "elec_bolt_a", burst_star_mesh(8, 2.5, 22.0, 4.4, 0.7, (0.86, 0.98, 1.0)), 49)

    # 8 crisp world-locked mid-air electric crackles around the lion & player!
    arcs = [Part(f"arc_{i}", ("elec_bolt_a", "elec_cluster", "elec_bolt_b")[i % 3],
                 crackle_arc_mesh(i % 5, (1.0, 0.96, 0.62) if i % 3 == 2 else (0.84, 0.98, 1.0)), 50 + i)
            for i in range(8)]

    # Staggered world-locked mid-air crackles (period=6, life=2 -> snappy static flashes, zero streaking!)
    period = 6
    for slot, part in enumerate(arcs):
        f0 = 2 + (slot % period)
        b_idx = 0
        while f0 < k(T_RELEASE + 0.10):
            t0 = f0 / KF
            h0 = _crackle_rand(slot * 31.7 + b_idx * 17.3 + 1.1)
            h1 = _crackle_rand(slot * 47.1 + b_idx * 23.9 + 2.3)
            h2 = _crackle_rand(slot * 61.3 + b_idx * 29.1 + 3.7)
            h3 = _crackle_rand(slot * 73.9 + b_idx * 41.7 + 5.1)
            lk = LION_CACHE[f0]
            if t0 < T_LION_VANISH and lk["visible"] and (slot % 2 == 0 or t0 < T_SMASH):
                anc = lk["chest"] if h0 < 0.5 else lk["head"]
                pos = [anc[0] + lerp(-10.0, 10.0, h1), max(3.0, anc[1] + lerp(-5.0, 11.0, h2)), anc[2] + lerp(-8.0, 8.0, h3)]
                sc = lerp(0.70, 1.15, h0) * (1.25 if t0 >= T_ELECTRIFY else 1.0)
                peak = 27.0 if t0 >= T_ROAR_START else 21.0
            elif t0 >= T_SMASH - 0.15:
                bp = ball_path(t0)
                pos = [bp[0] + lerp(-9.5, 9.5, h1), bp[1] + lerp(-8.5, 8.5, h2), bp[2] + lerp(-7.0, 7.0, h3)]
                sc = lerp(0.75, 1.30, h0)
                peak = 28.0
            else:
                pos = None
            if pos is not None:
                rot = author.euler([lerp(-70, 70, h1), lerp(0, 360, h2), lerp(-80, 80, h3)])
                for df, a_val in enumerate((peak, peak * 0.80)):
                    if f0 + df < FRAMES:
                        part.show(f0 + df, pos, rot, sc, a_val)
            f0 += period
            b_idx += 1

    kick_pos = [0.0, 0.5, BALL_START[2]]
    spark_pos = [0.0, 3.0, BALL_START[2]]
    jmp_pos = [2.0, 0.5, 4.2]

    for f in range(FRAMES):
        t = f / KF
        eye = primary_eye(f)
        bp = ball_path(t)
        lk = LION_CACHE[f]

        # 1. Kick-up turf ring & spark
        if T_KICK <= t <= T_KICK + 0.36:
            u = span(t, T_KICK, T_KICK + 0.36)
            kick_rg.show(f, kick_pos, kit.IDENTITY, lerp(0.75, 3.0, ease_out(u, 2.0)), 26 * (1.0 - u))
        if T_KICK - 0.02 <= t <= T_KICK + 0.16:
            u = span(t, T_KICK - 0.02, T_KICK + 0.16)
            kick_sp.billboard(f, spark_pos, eye, lerp(1.0, 3.0, ease_out(u, 2.0)), 28 * (1.0 - u), f * 14.0)

        # 2. Lion THUNDER ROAR concentric shockwave rings & crackling arcs holding the ball suspended in place!
        if T_ROAR_START <= t <= T_ROAR_END + 0.08:
            roar_env = smooth(span(t, T_ROAR_START, T_ROAR_START + 0.14)) * (1.0 - smooth(span(t, T_ROAR_END - 0.08, T_ROAR_END + 0.08)))
            mouth = lk["mouth"]
            to_ball = sub3(bp, mouth)
            r_orient = orient_along_dir(to_ball, 0.0)
            for idx, ring in enumerate(roar_rings):
                # Bold concentric sonic/electric roar rings blasting from jaws & wrapping around the suspended ball!
                cyc = ((t - T_ROAR_START) * 2.45 + idx * 0.25) % 1.0
                r_pos = lerp3(mouth, bp, lerp(0.16, 1.04, cyc))
                r_sc = lerp(0.50, 2.25, ease_out(cyc, 1.25))
                r_a = 26.0 * roar_env * math.sin(math.pi * cyc) ** 0.55
                ring.show(f, r_pos, author.mul3(author.euler([0.0, 0.0, f * 14.0 + idx * 90.0]), r_orient), r_sc, r_a)

            for idx, r_arc in enumerate(roar_arcs):
                if (f + idx * 2) % 3 != 0:
                    start_p = mouth if idx == 0 else add3(mouth, [(-2.6 if idx == 1 else 2.8), 1.4, -1.6])
                    dv = sub3(bp, start_p)
                    dlen = max(1.0, math.sqrt(kit.dot(dv, dv)))
                    a_rot = orient_along_dir(dv, (f * 57.0 + idx * 120.0) % 360.0)
                    r_arc.show(f, start_p, a_rot, [0.95, 0.95, dlen / 10.0], 27.0 * roar_env)

        # 3. Suspended Ball Power-Up -> Crisp Overloaded Hold -> VIOLENT CONTRACTION right before T_RELEASE!
        # (Cut 04 gigavolt flight aura lives in eff3 so eff2 stays compact & strictly sliced to Cuts 00-03!)
        if T_ROAR_START + 0.10 <= t < T_RELEASE:
            charge_u = smooth(span(t, T_ROAR_START + 0.10, T_CHARGE_FULL))
            hold_u = smooth(span(t, T_SMASH, T_SMASH + 0.12))
            absorb_u = smooth(span(t, T_ELECTRIFY + 0.22, T_CONTRACT))
            implode_u = ease_in(span(t, T_CONTRACT, T_RELEASE), 1.8)

            if t < T_SMASH:
                core_sc = lerp(0.45, 1.35, charge_u) * (1.0 + 0.08 * math.sin(t * 42.0))
                halo_sc = lerp(0.60, 1.65, charge_u) * (1.0 + 0.10 * math.cos(t * 36.0))
                core_a = lerp(8.0, 22.0, charge_u)
                cage_sc = lerp(0.55, 1.25, charge_u)
            else:
                # Overloads fiercely as lion electricity pours in, then VIOLENTLY CONTRACTS into a white-hot pinpoint!
                core_sc = lerp(lerp(1.30, 2.15, absorb_u), 0.72, implode_u) * (1.0 + 0.10 * math.sin(t * 64.0))
                halo_sc = lerp(lerp(1.65, 2.55, absorb_u), 0.42, implode_u) * (1.0 + 0.12 * math.cos(t * 54.0))
                core_a = lerp(21.0, 28.0, implode_u)
                cage_sc = lerp(lerp(1.30, 2.45, absorb_u), 0.45, implode_u)

            to_eye = kit.unit(sub3(eye, bp))
            glow_p = sub3(bp, scale3(to_eye, 0.9))
            ball_core.billboard(f, glow_p, eye, core_sc, core_a, f * 22.0)
            ball_halo.billboard(f, glow_p, eye, halo_sc, core_a * 0.85, -f * 16.0)
            if charge_u > 0.45 or hold_u > 0.0:
                fl_sc = core_sc * (0.90 + 0.35 * implode_u + 0.22 * math.sin(t * 52.0))
                ball_fl.billboard(f, glow_p, eye, fl_sc, core_a * (0.72 + 0.28 * implode_u), f * 29.0)

            if (f // 2) % 2 == 0:
                b_cage_c.show(f, bp, author.euler([(f * 53) % 360, (f * 79) % 360, 0.0]), cage_sc, 28.0)
            else:
                b_cage_g.show(f, bp, author.euler([(f * 67) % 360, (f * 41) % 360, 0.0]), cage_sc * 0.96, 27.0)

        # 4. BOMBASTIC takeoff crater & towering lightning burst for lion sky-jump (T_LION_JUMP) + player leap (T_JUMP)!
        if T_LION_JUMP <= t <= T_LION_JUMP + 0.44:
            u = span(t, T_LION_JUMP, T_LION_JUMP + 0.44)
            lion_jmp_pos = [17.5, 0.5, 2.5]
            jmp_rg.show(f, lion_jmp_pos, kit.IDENTITY, lerp(1.6, 6.4, ease_out(u, 1.6)), 28 * (1.0 - u))
        if T_LION_JUMP - 0.02 <= t <= T_LION_JUMP + 0.34:
            u = span(t, T_LION_JUMP - 0.02, T_LION_JUMP + 0.34)
            jmp_sp.show(f, [17.5, 0.5, 2.5], kit.yaw(-34.0), [lerp(1.4, 2.4, ease_out(u, 1.5)), lerp(1.6, 3.2, ease_out(u, 1.4)), lerp(1.4, 2.4, ease_out(u, 1.5))], 28 * (1.0 - u))
        if T_LION_JUMP <= t <= T_LION_JUMP + 0.26:
            u = span(t, T_LION_JUMP, T_LION_JUMP + 0.26)
            imp_fl.billboard(f, [17.5, 8.0, 2.5], eye, lerp(2.0, 5.2, ease_out(u, 1.8)), 26 * (1.0 - u), f * 24.0)
            imp_br.show(f, [17.5, 8.0, 2.5], author.euler([f * 20.0, f * 44.0, 0.0]), lerp(0.8, 1.9, ease_out(u, 1.5)), 28 * (1.0 - u))
        # Roar thrust detonation right at T_ROAR_START as the lion slams its jaws wide open!
        if T_ROAR_START - 0.02 <= t <= T_ROAR_START + 0.24:
            u = span(t, T_ROAR_START - 0.02, T_ROAR_START + 0.24)
            mp = lk["mouth"]
            imp_fl.billboard(f, mp, eye, lerp(1.6, 4.4, ease_out(u, 1.9)), 27 * (1.0 - u), f * 28.0)
            imp_br.show(f, mp, author.euler([f * 26.0, f * 52.0, 0.0]), lerp(0.6, 1.65, ease_out(u, 1.5)), 28 * (1.0 - u))
        if T_JUMP <= t <= T_JUMP + 0.34:
            u = span(t, T_JUMP, T_JUMP + 0.34)
            jmp_rg.show(f, jmp_pos, kit.IDENTITY, lerp(0.8, 3.4, ease_out(u, 1.8)), 27 * (1.0 - u))
        if T_JUMP - 0.02 <= t <= T_JUMP + 0.20:
            u = span(t, T_JUMP - 0.02, T_JUMP + 0.20)
            jmp_sp.show(f, jmp_pos, kit.IDENTITY, lerp(0.85, 1.45, ease_out(u, 1.7)), 28 * (1.0 - u))

        # 5. Crisp punchy SMASH IMPACT + tight pressure shockwave rings during hold (NEVER fogging out player!)
        if T_SMASH - 0.02 <= t <= T_SMASH + 0.18:
            u = span(t, T_SMASH - 0.02, T_SMASH + 0.18)
            cp = [bp[0], bp[1], bp[2] - 1.2]
            imp_fl.billboard(f, cp, eye, lerp(1.5, 3.4, ease_out(u, 2.0)), 25 * (1.0 - u), f * 28.0)
            imp_br.show(f, cp, author.euler([f * 24.0, f * 48.0, 0.0]), lerp(0.55, 1.35, ease_out(u, 1.6)), 28 * (1.0 - u))

        if T_SMASH <= t < T_RELEASE:
            absorb_boost = 1.0 + 0.34 * smooth(span(t, T_ELECTRIFY + 0.20, T_RELEASE))
            c0 = ((t - T_SMASH) * 2.4) % 1.0
            c1 = ((t - T_SMASH) * 2.4 + 0.5) % 1.0
            p_r0 = [bp[0], bp[1], bp[2] + 0.5 - 2.4 * c0]
            p_r1 = [bp[0], bp[1], bp[2] + 0.5 - 2.4 * c1]
            imp_r0.show(f, p_r0, author.euler([0.0, 0.0, f * 14.0]), lerp(0.95, 2.50 * absorb_boost, ease_out(c0, 1.5)), 19 * (1.0 - c0))
            imp_r1.show(f, p_r1, author.euler([0.0, 0.0, -f * 18.0]), lerp(0.85, 2.20 * absorb_boost, ease_out(c1, 1.5)), 18 * (1.0 - c1))

    parts = [kick_rg, kick_sp, jmp_rg, jmp_sp, *roar_rings, *roar_arcs,
             ball_core, ball_halo, ball_fl, b_cage_c, b_cage_g,
             imp_fl, imp_r0, imp_r1, imp_br, *arcs]
    for part in parts:
        visible = [f for f, alpha in enumerate(part.alpha) if alpha]
        if not visible:
            continue
        for f in range(FRAMES):
            if not part.alpha[f]:
                nearest = min(visible, key=lambda key: abs(key - f))
                part.t[f], part.r[f] = part.t[nearest], part.r[nearest]
    return parts


# ---------------------------------------------------------------- Effect 3: Lion Electrification + GIGAVOLT Cut 04 Discharge (eff10989003, sliced strictly to Cuts 03-04!)

def electrify_and_flight_effect():
    """30 fps Lion-to-pure-electricity transformation + violent contraction -> COLOSSAL GIGAVOLT LIGHTNING DISCHARGE
    with brilliant white core, saturated electric-blue edges, branching golden arcs, continuous thick lightning channel
    stretching all the way back toward Kidou, expanding thunder shockwaves, and secondary turf-striking bolts + debris!"""
    # 1. Pure-electricity phantom engulfing the lion as it dissolves (Cut 03)
    el_hd  = Part("el_hd",  "charge_orb",   square(8, (0.84, 0.99, 1.0)), 12)
    el_ch  = Part("el_ch",  "charge_orb",   square(8, (0.72, 0.97, 1.0)), 13)
    el_fl  = Part("el_fl",  "elec_flash",   square(8, (1.0, 0.99, 0.92)), 14)
    el_cg0 = Part("el_cg0", "elec_cluster", bolt_cage_mesh(7, 8.8, 7.6, 18.0, 3.8, 0.9, (0.84, 0.99, 1.0)), 15)
    el_cg1 = Part("el_cg1", "elec_cluster", bolt_cage_mesh(6, 8.2, 7.2, 16.0, 3.4, 4.3, (1.0, 0.92, 0.38)), 16)
    el_br  = Part("el_br",  "elec_cluster", burst_star_mesh(10, 3.0, 26.0, 5.4, 0.5, (0.86, 0.99, 1.0)), 17)

    # 2. Five blazing crooked lightning streams + 2 racing plasma orbs pouring from dissolved lion INTO held ball!
    in_streams = [
        Part(f"in_st{i}", "elec_stream",
             helical_stream_mesh(length=14.0, radius=1.9 + 0.35 * (i % 3), turns=1.15, segs=6, width=3.0,
                                 phase=i * 1.25, taper_tail=False,
                                 rgb=(0.90, 0.99, 1.0) if i % 3 != 2 else (1.0, 0.92, 0.36)),
             18 + i, scroll_v=-5.8, repeat=(False, True))
        for i in range(5)
    ]
    in_orbs = [Part(f"in_ob{i}", "charge_orb" if i == 0 else "elec_flash",
                    square(8, (0.90, 0.99, 1.0) if i == 0 else (1.0, 0.98, 0.72)), 23 + i)
               for i in range(2)]

    # 3. White-hot release detonation at T_RELEASE!
    rel_fl = Part("rel_fl", "elec_flash",   square(8, (1.0, 1.0, 1.0)),      25)
    rel_r0 = Part("rel_r0", "elec_ring",    square(8, (0.85, 0.99, 1.0)),    26)
    rel_r1 = Part("rel_r1", "elec_ring",    square(8, (1.0, 0.92, 0.42)),    27)
    rel_br = Part("rel_br", "elec_cluster", burst_star_mesh(10, 3.0, 34.0, 6.8, 0.2, (0.92, 0.99, 1.0)), 28)

    # 4. GIGAVOLT LEADING HEAD (the football buried inside a colossal, razor-sharp thunderbolt spearhead!)
    fl_core = Part("fl_cor", "charge_orb",   square(8, (0.98, 1.0, 1.0)), 29)
    fl_spr  = Part("fl_spr", "gigavolt_core", spear_corona_mesh(length=28.0, radius=9.5, rgb=(1.0, 1.0, 1.0)),
                   30, scroll_v=-12.0, repeat=(False, True))
    fl_hc   = Part("fl_hc",  "elec_cluster", bolt_cage_mesh(8, 9.2, 9.2, 13.0, 3.2, 0.6, (0.86, 0.99, 1.0)), 31)
    fl_hg   = Part("fl_hg",  "elec_cluster", bolt_cage_mesh(7, 10.2, 10.2, 13.0, 2.8, 3.4, (1.0, 0.91, 0.36)), 32)

    # 5. CONTINUOUS CRISP GIGAVOLT LIGHTNING CHANNEL stretching unbroken from Kidou's foreground corridor to `bp`!
    ch_core = Part("ch_cor", "gigavolt_core", channel_bolt_mesh(length=30.0, amp=2.2, width=7.2, segs=9, seed=1.1, fork=True, rgb=(1.0, 1.0, 1.0)),
                   33, scroll_v=-11.5, repeat=(False, True))
    ch_e0   = Part("ch_e0",  "elec_stream",   helical_stream_mesh(length=30.0, radius=3.4, turns=2.4, segs=12, width=3.8, phase=0.0, taper_tail=False, rgb=(0.76, 0.97, 1.0)),
                   34, scroll_v=-13.0, repeat=(False, True))
    ch_e1   = Part("ch_e1",  "elec_stream",   helical_stream_mesh(length=30.0, radius=5.0, turns=1.8, segs=12, width=3.4, phase=2.6, taper_tail=False, rgb=(0.70, 0.95, 1.0)),
                   35, scroll_v=-11.5, repeat=(False, True))
    ch_g0   = Part("ch_g0",  "elec_stream",   channel_bolt_mesh(length=30.0, amp=5.8, width=3.0, segs=8, seed=2.7, fork=True, rgb=(1.0, 0.93, 0.36)),
                   36, scroll_v=-13.5, repeat=(False, True))
    ch_g1   = Part("ch_g1",  "elec_stream",   channel_bolt_mesh(length=30.0, amp=6.8, width=2.7, segs=8, seed=5.9, fork=True, rgb=(1.0, 0.88, 0.30)),
                   37, scroll_v=-12.0, repeat=(False, True))

    # 6. Expanding mid-air thunder shockwave rings along the flight corridor!
    wake_rings = [Part(f"fl_w{i}", "elec_ring",
                       square(8, (0.84, 0.99, 1.0) if i % 2 == 0 else (1.0, 0.92, 0.40)), 38 + i)
                  for i in range(3)]

    # 7. ENVIRONMENTAL IMPACT: Secondary bolts striking the turf + glowing craters + kicking turf debris!
    gr_b0 = Part("gr_b0", "gigavolt_core", ground_strike_bolt_mesh(1.4), 41)
    gr_b1 = Part("gr_b1", "elec_stream",   ground_strike_bolt_mesh(4.9), 42)
    gr_s0 = Part("gr_s0", "elec_ring",     ground_quad(8, (0.78, 0.97, 1.0)), 43)
    gr_s1 = Part("gr_s1", "elec_ring",     ground_quad(8, (1.0, 0.96, 0.62)), 44)
    gr_d0 = Part("gr_d0", "turf_debris",   debris_fountain_mesh((1.0, 1.0, 1.0)), 45)
    gr_d1 = Part("gr_d1", "turf_debris",   debris_fountain_mesh((1.0, 1.0, 1.0)), 46)

    lk_vanish = lion_skeleton(T_LION_VANISH - 0.06)
    lion_diss_center = list(lk_vanish["chest"])
    lion_diss_head = list(lk_vanish["head"])
    lion_diss_hip = list(lk_vanish["hip"])

    # Precompute wake ring trigger times along the flight path (z = 85, 185, 290)
    wake_times = []
    for wz in (85.0, 185.0, 290.0):
        t_hit = T_RELEASE + 0.08
        for fi in range(k(T_RELEASE), FRAMES):
            if ball_path(fi / KF)[2] >= wz:
                t_hit = fi / KF
                break
        wake_times.append((t_hit, ball_path(t_hit)))

    # 4 staggered secondary ground-strike lightning bolts slamming into the pitch left & right of the channel!
    ground_strikes = [
        (T_RELEASE + 0.28, -16.0,  74.0, 0),
        (T_RELEASE + 0.54,  24.0, 128.0, 1),
        (T_RELEASE + 0.84, -24.0, 192.0, 0),
        (T_RELEASE + 1.14,  28.0, 260.0, 1),
    ]

    for f in range(FRAMES):
        t = f / KF
        eye = primary_eye(f)
        bp = ball_path(t)
        lk = LION_CACHE[f]

        # ---- 1. Lion erupts into PURE ELECTRICITY (Cut 03) ----
        if T_ELECTRIFY - 0.04 <= t <= T_LION_VANISH + 0.24:
            up_u = smooth(span(t, T_ELECTRIFY - 0.04, T_LION_VANISH - 0.08))
            dn_u = 1.0 - smooth(span(t, T_LION_VANISH + 0.00, T_LION_VANISH + 0.24))
            env = up_u * dn_u
            hd_p = lk["head"] if lk["visible"] else lion_diss_head
            ch_p = lk["chest"] if lk["visible"] else lion_diss_center

            el_hd.billboard(f, hd_p, eye, lerp(1.0, 2.5, up_u), 26.0 * env, f * 24.0)
            el_ch.billboard(f, ch_p, eye, lerp(1.3, 3.0, up_u), 26.0 * env, -f * 18.0)

            if f % 2 == 0:
                el_cg0.show(f, ch_p, author.euler([lk["kin"]["pitch"], lk["kin"]["yaw"] + (f * 37) % 360, 0.0]),
                            lerp(0.88, 1.35, up_u), 28.0 * env)
            else:
                el_cg1.show(f, ch_p, author.euler([lk["kin"]["pitch"], lk["kin"]["yaw"] - (f * 43) % 360, 0.0]),
                            lerp(0.88, 1.30, up_u), 28.0 * env)

            if T_LION_VANISH - 0.12 <= t <= T_LION_VANISH + 0.22:
                bu = span(t, T_LION_VANISH - 0.12, T_LION_VANISH + 0.22)
                el_fl.billboard(f, ch_p, eye, lerp(1.6, 4.0, ease_out(bu, 1.8)), 26.0 * (1.0 - bu), f * 30.0)
                el_br.show(f, ch_p, author.euler([f * 23.0, f * 49.0, 0.0]), lerp(0.55, 1.40, ease_out(bu, 1.6)), 28.0 * (1.0 - bu))

        # ---- 2. Lion's pure electricity STREAMS DIRECTLY INTO HELD BALL -> violent contraction at T_CONTRACT! ----
        if T_ELECTRIFY + 0.18 <= t < T_RELEASE:
            drain_u = smooth(span(t, T_LION_VANISH + 0.18, T_STREAM_END + 0.12))
            implode_u = ease_in(span(t, T_CONTRACT, T_RELEASE), 1.7)
            src_anchors = (lion_diss_head, lion_diss_center, lion_diss_hip)
            for idx, st in enumerate(in_streams):
                t_st0 = T_ELECTRIFY + 0.18 + idx * 0.045
                if t < t_st0:
                    continue
                su = span(t, t_st0, T_RELEASE)
                a_env = smooth(span(su, 0.0, 0.14)) * (1.0 - implode_u * 0.92)
                src0 = src_anchors[idx % 3]
                # Tail sucks all the way into the ball during contraction!
                tail_p = lerp3(src0, bp, min(0.95, drain_u * 0.65 + implode_u * 0.35))
                tip_u = ease_out(span(su, 0.0, 0.24), 1.6)
                head_p = lerp3(tail_p, bp, tip_u)
                vec = sub3(head_p, tail_p)
                vlen = max(1.0, math.sqrt(kit.dot(vec, vec)))
                rot = orient_along_dir(vec, (f * (22.0 + idx * 5.0) + idx * 72.0) % 360.0)
                rad_sc = lerp(0.85, 1.35, math.sin(math.pi * min(1.0, su * 1.1))) * (1.0 - 0.55 * implode_u)
                st.show(f, head_p, rot, [rad_sc, rad_sc, vlen / 14.0], 28.0 * a_env)

            for idx, orb in enumerate(in_orbs):
                if t >= T_CONTRACT + 0.08:
                    continue
                cyc = ((t - (T_ELECTRIFY + 0.20)) * 2.35 + idx * 0.5) % 1.0
                src0 = src_anchors[idx % 3]
                p_lin = lerp3(src0, bp, ease_in(cyc, 1.25))
                ang = cyc * math.tau + idx * math.pi
                arc_r = 4.2 * math.sin(math.pi * cyc)
                p_cur = [p_lin[0] + arc_r * math.cos(ang), p_lin[1] + arc_r * math.sin(ang), p_lin[2]]
                o_a = 27.0 * math.sin(math.pi * cyc) ** 0.5 * (1.0 - smooth(span(t, T_STREAM_END - 0.12, T_CONTRACT + 0.08)))
                orb.billboard(f, p_cur, eye, lerp(1.45, 0.72, cyc), o_a, f * 32.0)

        # ---- 3. WHITE-HOT RELEASE EXPLOSION + COLOSSAL GIGAVOLT DISCHARGE & CONTINUOUS CHANNEL (Cut 04!) ----
        if T_RELEASE - 0.02 <= t <= T_RELEASE + 0.36:
            u = span(t, T_RELEASE - 0.02, T_RELEASE + 0.36)
            rp = list(BALL_RELEASE_POS)
            rel_fl.billboard(f, rp, eye, lerp(3.0, 7.2, ease_out(u, 1.8)), 28.0 * (1.0 - u), f * 28.0)
            rel_r0.show(f, rp, author.euler([0.0, 0.0, f * 14.0]), lerp(1.6, 6.8, ease_out(u, 1.5)), 28.0 * (1.0 - u))
            rel_r1.show(f, [rp[0], rp[1] - 1.5, rp[2] + 4.0], author.euler([0.0, 0.0, -f * 18.0]),
                        lerp(1.4, 5.6, ease_out(u, 1.6)), 28.0 * (1.0 - u))
            rel_br.show(f, rp, author.euler([f * 23.0, f * 47.0, 0.0]), lerp(0.65, 1.55, ease_out(u, 1.4)), 28.0 * (1.0 - u))

        if t >= T_RELEASE:
            fu = span(t, T_RELEASE, T_END)
            fade_end = 1.0 - smooth(span(t, T_END - 0.20, T_END))
            grow = ease_out(span(t, T_RELEASE, T_RELEASE + 0.22), 1.6)
            # Scale UP the gigavolt head with distance so it stays colossal & imposing all the way to goal!
            dist_boost = lerp(1.0, 2.35, fu)

            bp_next = ball_path(min(T_END, t + 1.0 / KF))
            vel = sub3(bp_next, bp)
            if kit.dot(vel, vel) < 1e-4:
                vel = [0.0, -0.1, 1.0]

            # A. Blinding Gigavolt Leading Head cleanly enveloping the football!
            to_eye_b = kit.unit(sub3(eye, bp))
            fl_core.billboard(f, add3(bp, scale3(to_eye_b, 2.2)), eye,
                              lerp(2.6, 5.4, fu) * (1.0 + 0.14 * math.sin(t * 78.0)), 28.0 * fade_end, f * 31.0)
            fl_spr.show(f, bp, orient_along_dir(vel, (f * 36.0) % 360.0),
                        [1.15 * dist_boost, 1.15 * dist_boost, min(2.6, max(0.50, (bp[2] - 19.0) / 26.0)) * lerp(1.0, 1.45, fu)],
                        28.0 * fade_end)
            # Violently crackling cyan-white & branching golden lightning cages around the leading head!
            fl_hc.show(f, bp, author.euler([(f * 59) % 360, (f * 83) % 360, 0.0]),
                       1.10 * dist_boost * (1.0 + 0.18 * math.sin(t * 62.0)), 28.0 * fade_end)
            fl_hg.show(f, bp, author.euler([(f * 71) % 360, (f * 47) % 360, 0.0]),
                       1.18 * dist_boost * (1.0 + 0.18 * math.cos(t * 56.0)), 28.0 * fade_end)

            # B. CONTINUOUS CRISP GIGAVOLT LIGHTNING CHANNEL stretching unbroken from Kidou's launch corridor to `bp`!
            # Anchor settles cleanly past Kidou's right shoulder ([1.5, 21.0, 36.0]) so the channel NEVER clips the camera
            # lens and reads as a razor-sharp white-core / electric-blue / branching-gold thunderbolt across the stadium!
            anc_u = smooth(span(t, T_RELEASE, T_PLAYER_LAND + 0.12))
            ch_origin = [lerp(0.0, 1.5, anc_u), lerp(52.0, 21.0, anc_u), lerp(22.0, 36.0, anc_u)]
            ch_vec = sub3(bp, ch_origin)
            ch_len = max(8.0, math.sqrt(kit.dot(ch_vec, ch_vec)))
            ch_z_sc = ch_len / 30.0
            rad_ch = lerp(0.95, 1.25, grow) * lerp(1.0, 1.22, fu)
            throb = 1.0 + 0.18 * math.sin(t * 68.0)

            # Brilliant white-hot jagged central plasma conduit (dead-center bright core!)
            ch_core.show(f, bp, orient_along_dir(ch_vec, (f * 67.0) % 360.0),
                         [rad_ch * 1.18 * throb, rad_ch * 1.18 * throb, ch_z_sc], 28.0 * fade_end)
            # Saturated electric-blue counter-writhing outer lightning conduits!
            ch_e0.show(f, bp, orient_along_dir(ch_vec, (f * 34.0) % 360.0),
                       [rad_ch * 1.12, rad_ch * 1.12, ch_z_sc], 28.0 * fade_end)
            ch_e1.show(f, bp, orient_along_dir(ch_vec, (-f * 29.0 + 140.0) % 360.0),
                       [rad_ch * 1.24, rad_ch * 1.24, ch_z_sc], 27.0 * fade_end)
            # Razor-sharp branching golden lightning arcs ripping outward from the core!
            ch_g0.show(f, bp, orient_along_dir(ch_vec, (f * 83.0) % 360.0),
                       [rad_ch * 1.20, rad_ch * 1.20, ch_z_sc], (28.0 if f % 2 == 0 else 22.0) * fade_end)
            ch_g1.show(f, bp, orient_along_dir(ch_vec, (-f * 73.0 + 90.0) % 360.0),
                       [rad_ch * 1.28, rad_ch * 1.28, ch_z_sc], (28.0 if f % 2 == 1 else 22.0) * fade_end)

            # C. Expanding thunder shockwave rings bursting along the channel!
            for idx, (wt, wp) in enumerate(wake_times):
                if wt <= t <= wt + 0.72:
                    wu = span(t, wt, wt + 0.72)
                    wake_rings[idx].show(f, wp, author.euler([0.0, 0.0, (f * 16.0 * (1 if idx % 2 == 0 else -1)) % 360.0]),
                                         lerp(2.2, 8.2, ease_out(wu, 1.45)), 28.0 * (1.0 - wu))

            # D. ENVIRONMENTAL IMPACT: Secondary bolts striking turf, scorching light rings & flying turf debris!
            for st_t, sx, sz, slot_i in ground_strikes:
                if st_t <= t <= st_t + 0.56:
                    gu = span(t, st_t, st_t + 0.56)
                    bolt_p = gr_b0 if slot_i == 0 else gr_b1
                    scorch_p = gr_s0 if slot_i == 0 else gr_s1
                    deb_p = gr_d0 if slot_i == 0 else gr_d1
                    # Bolt flashes fiercely connecting down from main discharge into grass!
                    if gu < 0.52:
                        bu = gu / 0.52
                        bolt_p.show(f, [sx, 0.2, sz], kit.yaw((f * 73 + slot_i * 110) % 360),
                                    [lerp(1.0, 1.6, bu), lerp(1.2, 1.5, bu), lerp(1.0, 1.6, bu)],
                                    28.0 * (1.0 - bu * 0.5))
                    # Glowing electric scorch ring illuminating the pitch around the strike!
                    scorch_p.show(f, [sx, 0.5, sz], kit.IDENTITY, lerp(2.2, 8.6, ease_out(gu, 1.5)), 28.0 * (1.0 - gu))
                    # Turf chunks & sparks erupting skyward off the grass!
                    deb_p.show(f, [sx, 0.6 + 5.5 * ease_out(gu, 1.5), sz], kit.yaw(slot_i * 45.0 + gu * 90.0),
                               lerp(2.2, 6.2, ease_out(gu, 1.5)), 28.0 * (1.0 - gu))

    parts = [el_hd, el_ch, el_fl, el_cg0, el_cg1, el_br,
             *in_streams, *in_orbs,
             rel_fl, rel_r0, rel_r1, rel_br,
             fl_core, fl_spr, fl_hc, fl_hg,
             ch_core, ch_e0, ch_e1, ch_g0, ch_g1,
             *wake_rings,
             gr_b0, gr_b1, gr_s0, gr_s1, gr_d0, gr_d1]
    for part in parts:
        visible = [f for f, alpha in enumerate(part.alpha) if alpha]
        if not visible:
            continue
        for f in range(FRAMES):
            if not part.alpha[f]:
                nearest = min(visible, key=lambda key: abs(key - f))
                part.t[f], part.r[f] = part.t[nearest], part.r[nearest]
    return parts


# ---------------------------------------------------------------- Build RAM-sliced NSBMD / NSBCA / NSBMA / NSBTA pacs

EFFECTS = (1, 2, 3)


def effect_files(code, parts, active_cuts, step=1):
    """Slice effect animation strictly to `active_cuts` (+ 1 pure-hidden frame 0 for inactive cuts),
    guaranteeing total eff1+eff2+eff3 RAM stays well below the DS effect heap limit (~350 KB)!"""
    from effects import nsbma, nsbta
    from nitro import effectmodel

    active_set = set(active_cuts)
    frame_map = [None]  # local frame 0 = hidden frame for inactive cuts
    ctb_ranges = []
    for nn, start, end in CUTS:
        if nn in active_set:
            loc_start = len(frame_map)
            gframes = list(range(start, end + 1, step))
            if gframes[-1] != end:
                gframes.append(end)
            frame_map.extend(gframes)
            ctb_ranges.append((f"{nn}_ef", loc_start, len(frame_map) - 1))
        else:
            ctb_ranges.append((f"{nn}_ef", 0, 0))
    n_frames = len(frame_map)

    name = f"eff{code:08d}"
    textures = art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(name, [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
                                      "alpha": 31 if p.poly_id == 16 else 28, **p.material} for p in parts], textures)
    joints = [{"t": [[0.0, 0.0, 0.0]] * n_frames, "r": [kit.IDENTITY] * n_frames}]
    for p in parts:
        joints.append({
            "t": [[0.0, 0.0, 0.0] if gf is None else p.t[gf] for gf in frame_map],
            "r": [kit.IDENTITY if gf is None else p.r[gf] for gf in frame_map],
            "s": [[0.0, 0.0, 0.0] if gf is None else p.s[gf] for gf in frame_map],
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
    ctb_data = kit.clip_table(ctb_ranges, SPEED / step)
    return model, motion, fades, uv_anim, ctb_data


def clips(suffix, camera=False):
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in CUTS], SPEED)
    ranges, at = [], 0
    for nn, start, end in CUTS:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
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
        joints.append({"t": t, "r": [node["r"]] * frames})
    return author.build_nsbca("cmr", frames, joints)


def build_effect_pacs():
    builders = {
        1: (("00", "01", "02", "03"), 2, lion_effect),                  # 15 fps smooth NSBCA interp saves ~48 KB!
        2: (("00", "01", "02", "03"), 2, roar_and_impact_effect),       # 15 fps cuts RAM in half!
        3: (("03", "04"),             1, electrify_and_flight_effect),  # 30 fps dedicated Cut 03-04 gigavolt discharge!
    }
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    grand_total = 0
    for n, (active_cuts, step, builder) in builders.items():
        code = ACT * 100 + n
        model, motion, fades, uv_anim, ctb_data = effect_files(code, builder(), active_cuts, step=step)
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", ctb_data),
                            ("03.nsbca", motion), ("04.nsbma", fades), slot5, ("06.bin", b"")])
        tot = sum(fp.stat().st_size for fp in pac.iterdir() if fp.is_file())
        grand_total += tot
        print(f"  {pac.name}: {tot / 1024:.1f} KB (nsbmd={len(model)/1024:.1f}K, nsbca={len(motion)/1024:.1f}K)")
        entries.append({"code": code, "file": pac.name})
    print(f"  TOTAL effect pacs: {grand_total / 1024:.1f} KB")
    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


def build_motion_pacs():
    rig = DATA / "model" / "pac" / "cmr" / "cmr10010000.pac" / "00.nsbmd"
    cmr_dir = DATA / "model" / "pac" / "cmr" / f"cmr{ACT * 100:08d}.pac"
    rig_nodes = kit.node_list(str(rig.relative_to(DATA)))
    kit.write_pac(cmr_dir, [("00.nsbmd", rig.read_bytes()),
                            ("01.nsbca", camera_motion(rig_nodes)),
                            ("02.ctb", clips("cm", camera=True))])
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

    entries = []
    for body_type in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body_type:02}00.nsbmd")
        pcm_dir = DATA / "model" / "char" / "pcm" / f"pcm{ACT * 100 + body_type:08d}.pac"
        kit.write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", clips("at_s0")), ("02.nsbca", player_nsbca(nodes)),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- Composite thunder-fang sound bank (5 precision-synced arcs!)

SOUND_BANK = "3D_9890"


def _ms(dt_seconds):
    return max(0, round(dt_seconds * 1000))


# Trigger timestamps for each of the 5 unbroken cut cues (zero Bank-2 chokes; every sub-hit derived from T_*!)
T_SFX_00 = T_PLANT - 0.02       # 0.42 s: plant -> loft-kick -> BOMBASTIC lion sky-jump explosion!
T_SFX_01 = T_ROAR_INHALE        # 1.62 s: Cut 01 opens with sharp inhale snap -> HUGE roar explosion right on T_ROAR_START (1.78s)!
T_SFX_02 = T_JUMP - 0.02        # 3.32 s: player sky-leap + distant roar -> heavy smash impact (peak dead-on T_SMASH)!
T_SFX_03 = T_ELECTRIFY + 0.14   # 4.38 s: lets smash crunch ring 340ms cleanly -> lion electrifies -> unbroken crescendo to T_RELEASE!
T_SFX_04 = T_RELEASE - 0.02     # 6.10 s: cataclysmic thunder-cannon shot release + howling flight stream + landing thud!

# Layer tuple: (src_bank, smpl_id, offset_ms, gain[, pitch[, max_ms[, ramp]]])
SOUND_MIXES = [
    # 1 (Cut 00): foot plant -> loft-kick + static snap -> BOMBASTIC lion sky-jump boom + thunder crack + electric leap!
    ("kick_leap", [
        ("3D_4270", 11, _ms(T_PLANT - T_SFX_00),             0.90),
        ("3D_065", 288, _ms(T_KICK - T_SFX_00 - 0.01),       1.25),
        ("3D_1360", 16, _ms(T_KICK - T_SFX_00 + 0.01),       0.78, 1.08, 250),
        ("3D_0780",  1, _ms(T_LION_JUMP - T_SFX_00 - 0.04),  1.15, 0.86, 360),  # Huge explosive big-cat launch boom!
        ("3D_4050",  1, _ms(T_LION_JUMP - T_SFX_00),         1.00, 1.04, 265),  # Thunder crack on turf takeoff!
        ("3D_1360", 15, _ms(T_LION_JUMP - T_SFX_00 + 0.01),  1.12, 1.02, 560),  # Roaring skyward leap whoosh!
    ]),
    # 2 (Cut 01): Quick electric inhale snap -> MASSIVE THUNDEROUS LION ROAR + THUNDER CRACK right on T_ROAR_START!
    ("roar_charge", [
        ("3D_1360", 14,   0, 0.85, 1.18, 180),                                  # Tense electric inhale snap on head rear-back
        ("3D_4000",  6, _ms(T_ROAR_START - T_SFX_01 - 0.01), 1.38, 1.00, 1380), # Massive lion roar dead-on violent head thrust!
        ("3D_4050",  1, _ms(T_ROAR_START - T_SFX_01),        0.96, 1.00,  265), # Crisp thunder crack on roar blast!
        ("3D_4050",  6, _ms(T_ROAR_START - T_SFX_01 + 0.16), 0.92, 1.06, 1040, "up"),  # Electric surge building into ball
        ("3D_1360", 13, _ms(T_ROAR_START - T_SFX_01 + 0.30), 0.86, 1.12, 1080, "up"),  # High-voltage charge crescendo!
    ]),
    # 3 (Cut 02): Player takeoff + sky-leap whoosh + distant still-roaring lion -> DEVASTATING SMASH PEAK dead-on T_SMASH!
    ("jump_smash", [
        ("3D_4270", 11, _ms(T_JUMP - T_SFX_02),              0.88, 1.05, 200),  # Player takeoff push-off thud
        ("3D_1360", 15, _ms(T_JUMP - T_SFX_02 + 0.01),       0.98, 1.08, 560),  # Sky-high leap whoosh
        ("3D_4000",  6, _ms(T_JUMP - T_SFX_02),              0.52, 1.02, 660),  # Lion still roaring in background!
        # heavy_kick & kick_snap peak at +59ms -> fire 50ms before T_SMASH so peak crunch lands DEAD-ON visual contact!
        ("3D_0780",  1, _ms(T_SMASH - T_SFX_02 - 0.05),      1.38, 0.92, 440),  # Heavy cannon smash thump!
        ("3D_4300",  3, _ms(T_SMASH - T_SFX_02 - 0.05),      1.18, 0.96, 340),  # Razor boot-to-ball strike snap!
        ("3D_4050",  1, _ms(T_SMASH - T_SFX_02 - 0.01),      1.00, 1.02, 265),  # Instant thunder crack right on contact!
    ]),
    # 4 (Cut 03): Lion erupts into pure electricity -> intense rising overload -> cuts HARD to 120ms SILENCE at T_CONTRACT!
    ("lion_electrify", [
        ("3D_4050",  7,   0, 1.08, 1.06,  840),                                 # Explosive lion-to-electricity burst!
        ("3D_1360", 14, 180, 0.92, 1.10,  340),                                 # Sharp jagged lightning snap!
        ("3D_4050",  6, _ms(T_LION_VANISH - T_SFX_03),       1.08, 1.12, _ms(T_CONTRACT + 0.08 - T_LION_VANISH), "up"),
        ("3D_1360", 13, _ms(T_LION_VANISH - T_SFX_03 + 0.06),1.26, 1.22, _ms(T_CONTRACT + 0.08 - T_LION_VANISH - 0.06), "up"),
    ]),
    # 5 (Cut 04): Breaks 120ms silence -> DEAFENING LIGHTNING CRACK + SUSTAINED ELECTRICAL TEARING + ROLLING THUNDER + turf strikes!
    ("shot_release", [
        ("3D_4050",  1,   0, 1.48, 0.96,  265),                                 # DEAFENING lightning crack right on white-hot flash!
        ("3D_4050",  7,   0, 1.38, 0.92, 1400),                                 # Colossal thunderclap detonation!
        ("3D_0850", 12,   0, 1.15, 0.98, 1700),                                 # Deep seismic thunderboom!
        ("3D_4050",  0,   0, 1.12, 1.04, 1640),                                 # Rolling thunderstorm roar across stadium!
        ("3D_1360", 13,  40, 0.96, 1.10, 1880),                                 # Sustained high-voltage electrical tearing!
        ("3D_4050",  1, 350, 0.98, 1.06,  265),                                 # Secondary turf-strike lightning crack #1!
        ("3D_4050",  1, 660, 0.92, 0.94,  265),                                 # Secondary turf-strike lightning crack #2!
        ("3D_4270", 11, _ms(T_PLAYER_LAND - T_SFX_04 - 0.02), 0.72, 1.00, 210), # Turf landing thud underneath!
    ]),
]
SOUND_INDEX = {name: i + 1 for i, (name, _) in enumerate(SOUND_MIXES)}

CUES = [
    ("00", T_SFX_00, "kick_leap"),
    ("01", T_SFX_01, "roar_charge"),
    ("02", T_SFX_02, "jump_smash"),
    ("03", T_SFX_03, "lion_electrify"),
    ("04", T_SFX_04, "shot_release"),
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


def _mix_layers(archive, entries, layers):
    base_we, base_pcm, base_splits = _extract_sample(archive, entries, layers[0][0], layers[0][1])
    base_rate = struct.unpack_from("<I", base_we, 0x20)[0]
    decoded, max_len = [], 0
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
    mixed = [int(round(32767.0 * math.tanh(v / 28000.0))) for v in acc]
    adpcm = _encode_ima_adpcm(mixed)
    nwords = len(adpcm) // 4
    we = bytearray(base_we)
    struct.pack_into("<I", we, 0x28, 1)
    struct.pack_into("<I", we, 0x2C, max(1, nwords - 1))
    return we, adpcm, base_splits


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

        notes = []
        for idx, (_, layers) in enumerate(mixes):
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _mix_layers(archive, entries, layers)
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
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
                s[24] = 127
                s[26] = 0
                new_splits.append(s)
            notes.append((midi_key, 127))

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
        kgrp_chunk = bytearray(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)])
        if kgrp_len >= 16:
            kgrp_chunk[16 + 8 + 2] = 16
        kgrp_chunk = bytes(kgrp_chunk)
        pcmd_chunk = struct.pack("<4s3I", b"pcmd", 0x04150000, 0x10, pcmd_len) + pcmd_padded
        eod_chunk = tpl_swd[-16:]

        swd_hdr = bytearray(tpl_swd[:0x50])
        swd_total = 0x50 + len(wavi_chunk) + len(prgi_chunk) + len(kgrp_chunk) + len(pcmd_chunk) + len(eod_chunk)
        struct.pack_into("<I", swd_hdr, 8, swd_total)
        swd_hdr[0x20:0x30] = (f"{bank}.SWD\0".encode() + b"\xaa" * 16)[:16]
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
        clean_prefix = bytes.fromhex("01000000e37fa81e00ac00e07fa0")
        for index, (note, velocity) in enumerate(notes, 1):
            struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
            header = bytearray(tpl_sed[track:track + 64])
            payload = clean_prefix + bytes([note // 12, velocity, 0x60 + note % 12, 250, 0x92, 250]) + b"\x98" * 4
            payload += b"\x98" * (-len(payload) % 4)
            struct.pack_into("<I", header, 60, len(payload))
            cues += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues, 8, len(cues))
        cues = bytes(cues).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves)) + cues + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves)/1024:.1f}K, {nbwavi} cues)")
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
    pkh.write_bytes(b"".join(struct.pack("<4I", k_i, *entries[k_i]) for k_i in sorted(entries)))


# ---------------------------------------------------------------- Solo Shoot Act Script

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
    set &L3, sub(op_4005("{last}_cm"), 14)
    fade_in 1 &"""]

    for i, (nn, start, _) in enumerate(CUTS):
        events = []
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
        ]
        body += [f'            play_effect_clip {n}, "{nn}_ef", 2 &' for n in EFFECTS]
        body.append(f'            op_3048 "{nn}_cm" &')
        events.append((0, "0", body))

        if i == 0:
            events.append((10, "10", ["            move_sprite 0, 128, 162, 20"]))
            tick_lj = max(0, round((T_LION_JUMP * KF - start) / SPEED))
            events.append((tick_lj, str(tick_lj), ["            op_3077 1 &"]))
        elif nn == "01":
            tick_rr = max(0, round((T_ROAR_START * KF - start) / SPEED))
            events.append((tick_rr, str(tick_rr), ["            op_3077 1 &"]))
        elif nn == "02":
            tick_sm = max(0, round((T_SMASH * KF - start) / SPEED))
            events.append((tick_sm, str(tick_sm), ["            op_3077 1 &"]))
        elif nn == "03":
            tick_sp = max(0, round((T_LION_VANISH * KF - start) / SPEED))
            events.append((tick_sp, str(tick_sp), [
                "            set_effect_mode 0, 4 &",
                '            play_effect_clip 0, "00", 1 &',
            ]))
        elif i == len(CUTS) - 1:
            events.append((0, "0", ["            op_3077 3 &"]))
            events.append((18, "18", ["            set_effect_mode 0, 0 &"]))
            events.append((22, "22", ["            op_3077 1 &"]))
            events.append((26, "26", ["            move_sprite 0, -104, 162, 20"]))
            events.append((40, "40", ["            op_3077 1 &"]))
            events.append((9999, "L3", ["            fade_out 1"]))

        for cut_nn, seconds, sound in CUES:
            if cut_nn != nn:
                continue
            tick = max(0, round((seconds * KF - start) / SPEED))
            events.append((tick, str(tick), [f"            play_se 2, {SOUND_INDEX[sound]} &"]))

        events.sort(key=lambda e: e[0])
        blocks = "".join(f"        at_frame {expr} {{\n" + "\n".join(ev_lines) + "\n        }\n"
                         for _, expr, ev_lines in events)
        lines.append("    timeline 0 {\n" + blocks + "    }")

    frees = "    free_player L1, 0\n    free_ball 0\n    free_effect 0\n"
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


# ---------------------------------------------------------------- Name banner & list plate (らいが)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("ら", 178, (64, 88),  (31, 41)),  # こがらし
    ("い", 129, (90, 115), (45, 55)),  # かげぬい
    ("が", 178, (30, 62),  (17, 31)),  # こがらし
]
BANNER_GAPS = [7, 7]
PLATE_GAPS = [2, 2]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{src:03d}.png", kit.BANNER_INK, *cols) for _, src, cols, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{src:08d}.png", kit.PLATE_INK, *cols) for _, src, _, cols in LETTERS]
    banner = BANNERS / f"mbv_c{SLOT:03d}.png"
    kit.banner_png(banner, BANNERS / "mbv_c129.png", banner_glyphs, BANNER_GAPS, cell=120)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c129.json").read_text())
    kit.add_pack_entries(BANNERS / "pack.json", [{"name": f"mbv_c{SLOT:03d}.pac_", "file": banner.name}])
    kit.plate_png(PLATES / f"mbd_c{SLOT:08d}.png", PLATES / "mbd_c00000129.png", plate_glyphs, PLATE_GAPS)
    meson = PLATES / "meson.build"
    text = meson.read_text()
    entry = f"    'mbd_c{SLOT:08d}.png',\n"
    if entry not in text:
        previous = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        text = (text.replace(previous, previous + entry) if previous in text
                else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry))
        meson.write_text(text)


# ---------------------------------------------------------------- Hissatsu table & Kidou assignment

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[249]  # メガロドン (1-player Wind Shoot, TP 40, power 60, flags 0)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 7,         # Shoot
        "element": 1,          # 風 (Wind)
        "tpCost": 40,          # Similar TP cost to Raion (38)
        "power": 60,
        "conditionIdx": 0,
        "partnerCount": 0,
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 0,            # No shoot block / long shot / shoot chain
        "growthType": 101,
        "actCode": ACT,
        "actCodeAlt": 0,
    })
    commands[SLOT] = entry

    kidou = next(p for p in doc["players"] if p.get("unitNo") == KIDOU)
    index = next((i for i in range(4) if kidou[f"learn{i}Command"] in (REPLACED, SLOT)), None)
    if index is None:
        raise ValueError("Kidou no longer has expected slot for らいが")
    kidou[f"learn{index}Command"] = SLOT
    kidou[f"learn{index}Level"] = 1
    kidou[f"learn{index}Grade"] = 0
    if kidou["tpLv1"] < 99:
        kidou["tpLv1"] = 99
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
