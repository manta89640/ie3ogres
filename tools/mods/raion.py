#!/usr/bin/env python3
"""Mod recipe for らいおん (Raion): Wind (風) TP 38 Dribble hissatsu inspired by 雷音.

6-cut choreography (8.50 s playback, 30 keyed fps):
  00 (Kick Up):        Fluid athletic approach & extended straight-leg soccer loft-kick launching the ball
                       ~3x player height cleanly ahead of the player (zero kneeing, zero ball clipping).
  01 (Lion Grab):      Triple sky thunderbolts summon the sculpted golden electric lion; camera closes in
                       tightly on its wide-open fanged jaws snapping shut around the ball before it dives
                       to the turf wrapped in velocity-aligned diagonal lightning trails.
  02 (Focused Mount):  Intimate player-focused camera tracks Kidou sprinting to the lion's right flank,
                       coiling deep into a power launch crouch, exploding HIGH into the air above the lion's
                       back with dynamic takeoff bursts, and slamming solidly into the saddle as it dips.
  03 (Heavy Gallop):   Exaggerated rotary big-cat gallop with deep spine coil/stretch, swept-back directional
                       lightning slipstreams, rearward paw spark kickups, and dynamic cape/hair physics.
  04 (Clash & Leap):   Brutal collision blasts & electrocutes the opposition defender (L2) sideways in a
                       thunder explosion while the lion launches into a massive leap traced by curved
                       velocity-aligned lightning streams.
  05 (Dissipate/Land): Lion bursts into radiating lightning while Kidou holds his riding position mid-air;
                       gravity carries both down into a crisp ball bounce & weighty staggered athletic
                       landing with hero focus on Kidou and the ball.
"""

import argparse
import math
import struct
import zlib

import hissatsu_kit as kit
import raion_art as art
from hissatsu_kit import DATA, add3, sub3, scale3, lerp, lerp3, smooth, span, ease_in, ease_out, pulse

from actscript.store import Store  # noqa: E402
from gamedata import GameData  # noqa: E402
from nitro import author  # noqa: E402

SLOT = 468
ACT = 109960
NAME = "らいおん"
DESCRIPTION = "[風/かぜ]\u3000ＴＰ３８\u3000[１人/ひとり]\nオフェンス[技/わざ]"
KIDOU = 30
REPLACED = 104  # イリュージョンボール (Lv 1 dribble on Kidou)

KF = 30
SPEED = 0.5


def k(seconds):
    return round(seconds * KF)


def clamp_u(v):
    return max(0.0, min(1.0, v))


# Master timeline milestones (seconds)
BALL_START = [0.0, 2.2, 4.4]   # Cleanly in front of Kidou's plant stop (z=0.2..0.8) -> zero clipping!
BALL_APEX = [0.0, 66.0, 14.0]  # ~3x player height
BALL_GRAB_PT = [0.0, 65.8, 14.0]  # Exact hanging apex point where the lion's jaws clamp shut!
MOUTH_LOCAL = [0.0, -2.65, 7.85]  # Exact center between GPT lion's upper palate, lower lip & gleaming fangs!
JAW_CLAMP = 21.0                  # Lower jaw angle clamping cleanly onto underside of radius-2.0 ball!

T_STEP1 = 0.24
T_PLANT = 0.44
T_KICK = 0.60
T_KICK_RECOVER = 1.06

T_LION_SPAWN = 1.26
T_GRAB = 1.66          # Crisp jaw-snap bite clamping cleanly around the ball at apex!
T_BITE_HOLD = 2.00     # Full 0.34s dramatic hero close-up hold showcasing jaws clamped on the ball!
T_LION_LAND = 2.60     # Heavy front-then-hind crouched landing on turf

T_RUN_START = 2.78     # Kidou pushes off diagonally toward lion's right (-X) flank
T_CROUCH_LOAD = 3.16   # Deep explosive vertical-jump takeoff crouch beside lion's right flank!
T_VAULT = 3.24         # Explosive high leap launch off right boot with dust & lightning burst!
T_MOUNT_APEX = 3.52    # High soaring aerial apex well above the lion's mane & back!
T_MOUNT = 3.80         # Drops decisively astride saddle -> heavy lion crouch dip!
T_GALLOP = 4.04        # Ignition roar & explosive launch into heavy gallop!

T_COLLIDE = 5.94       # Collision hit-stop & electrocution blast on opposition player!
T_LEAP_GO = 6.04       # End of hit-stop -> explosive upward bounding leap launch!
T_DISSIPATE = 7.04     # Lion bursts into radiating lightning while Kidou stays in riding crouch!
T_DISS_END = 7.36

T_BALL_BOUNCE = 7.68
T_PLAYER_LAND = 7.72   # Staggered athletic touchdown right beside the ball!
T_BALL_SETTLE = 8.02
T_END = 8.50

# 6 cuts matching Page 2's timing bar (~15% kickup, ~20% lion grab close-up, ~65% mount/gallop/clash/leap/land)
CUT_TIMES = [
    ("00", 0.04, 1.22),  # Crisp athletic extended soccer loft-kick (~3x height, zero clipping!)
    ("01", 1.22, 2.90),  # Sky lightning -> TIGHT hero close-up on jaws clamping ball -> directional dive to crouch
    ("02", 2.90, 4.18),  # INTIMATE player-focused mount: deep launch crouch -> HIGH powerful jump -> saddle slam
    ("03", 4.18, 5.68),  # Exaggerated weighty electric rotary gallop + directional swept lightning
    ("04", 5.68, 6.96),  # Brutal collision electrocuting opposition aside while lion takes curved bounding leap
    ("05", 6.96, 8.50),  # Electric dissipation (player in riding pose) -> weighty staggered landing & ball focus
]
CUTS = [(nn, k(a), k(b)) for nn, a, b in CUT_TIMES]
CUT_MAP = {nn: (a, b) for nn, a, b in CUT_TIMES}
FRAMES = max(end for _, _, end in CUTS) + 2

LION_CROUCH_Z = 30.0
DEFENDER_Z = 218.0
DEFENDER_X0 = 0.0
T_DF_LAND = T_LEAP_GO + 0.54
LAND_PLAYER_X = -2.6
LAND_PLAYER_Z = 298.0
LAND_BALL_X = 4.6
LAND_BALL_Z = 301.0

STRIDES = 4
GALLOP_FREQ = STRIDES / (T_COLLIDE - T_GALLOP)


def _lion_mouth_offset(pitch, yaw, roll, flex, s=1.0):
    """Exact FK offset (mouth_world - root_pos) so the lion's open jaws align to 0.000 units with BALL_GRAB_PT!"""
    root_rot = author.euler([pitch, yaw, roll])
    def step(p, r, off, lrot):
        return add3(p, kit.apply3(scale3(off, s), r)), author.mul3(lrot, r)
    cp, cr = step([0.0, 0.0, 0.0], root_rot, [0.0, 0.4, 2.5], author.euler([-0.46 * flex, 0.0, 0.0]))
    np, nr = step(cp, cr, [0.0, 2.6, 8.2], author.euler([-22.0 + 0.35 * flex - 0.32 * pitch, 0.0, 0.0]))
    hp, hr = step(np, nr, [0.0, 2.2, 5.2], author.euler([16.0 - 0.28 * pitch, 0.0, 0.0]))
    return add3(hp, kit.apply3(scale3(MOUTH_LOCAL, s), hr))


def _lion_root_kinematics(t):
    """Root trajectory shared by the lion, rider, camera and ball."""
    if t < T_LION_SPAWN - 0.04:
        return {
            "pos": [0.0, 74.0, -20.0], "pitch": 0.0, "yaw": 0.0, "roll": 0.0, "flex": 0.0,
            "jaw": 68.0, "gphase": 0.0, "gw": 0.0, "cw": 0.0, "leap": -1.0,
            "pounce": -1.0, "alpha": 0.0, "scale": 0.0, "flash": 0.0, "ear_pin": 0.0,
        }

    roll = 0.0
    ear_pin = 0.0

    # Phase 1: Erupt from sky lightning -> jaws WIDE OPEN straight onto BALL_GRAB_PT -> crisp SNAP & hero bite hold!
    if t < T_BITE_HOLD:
        if t < T_GRAB:
            u = span(t, T_LION_SPAWN, T_GRAB)
            # Align mouth dead-on with BALL_GRAB_PT along a clean predatory lunge line so the ball enters cleanly
            # BETWEEN the wide-open upper & lower fangs with ZERO phasing through chin or nose!
            target_mouth = [
                lerp(-14.0, BALL_GRAB_PT[0], ease_out(u, 1.85)),
                lerp(BALL_GRAB_PT[1] + 5.5, BALL_GRAB_PT[1], ease_out(u, 1.65)),
                lerp(BALL_GRAB_PT[2] - 28.0, BALL_GRAB_PT[2], ease_out(u, 1.35)),
            ]
            body_pitch = lerp(4.0, 8.0, smooth(u))
            body_yaw = lerp(22.0, 0.0, ease_out(u, 1.85))
            spine_flex = lerp(-16.0, 12.0, smooth(u))
            # Keep jaws terrifyingly WIDE OPEN (68 deg) as ball enters mouth, then SNAP rapidly shut right at T_GRAB!
            snap_u = ease_in(span(t, T_GRAB - 0.11, T_GRAB), 2.4)
            jaw_open = lerp(68.0, 18.0, snap_u)
            pounce_u = u * 0.42
            alpha = 31.0 * smooth(span(t, T_LION_SPAWN, T_LION_SPAWN + 0.13))
            scale = lerp(0.55, 1.0, ease_out(span(t, T_LION_SPAWN, T_LION_SPAWN + 0.15), 2.0))
            pos = sub3(target_mouth, _lion_mouth_offset(body_pitch, body_yaw, 0.0, spine_flex, scale))
            flash = pulse(t, T_LION_SPAWN + 0.06, 0.04, 0.12) + pulse(t, T_GRAB, 0.02, 0.06)
            ear_pin = 0.6
        else:
            # Full 0.34s dramatic anime bite-clamp hold! Jaws overshoot-clamp (17.5 deg -> 21 deg) on the ball!
            bu = span(t, T_GRAB, T_BITE_HOLD)
            recoil = math.sin(min(1.0, bu * 2.2) * math.pi)
            target_mouth = [
                BALL_GRAB_PT[0],
                BALL_GRAB_PT[1] + 0.8 * math.sin(bu * math.pi) - 0.6 * ease_in(bu, 2.0),
                BALL_GRAB_PT[2] + 3.0 * ease_out(bu, 1.7),
            ]
            body_pitch = 8.0 - 5.5 * recoil + 4.0 * ease_in(bu, 2.0)
            body_yaw = 0.0
            spine_flex = 12.0 - 8.0 * bu
            # Crisp bite compression overshoot (18 -> 17.5 -> settle solidly at JAW_CLAMP=21.0 deg!)
            jaw_open = lerp(17.5, JAW_CLAMP, smooth(span(bu, 0.08, 0.38)))
            pounce_u = 0.42 + 0.10 * bu
            alpha = 31.0
            scale = 1.0
            pos = sub3(target_mouth, _lion_mouth_offset(body_pitch, body_yaw, 0.0, spine_flex, scale))
            flash = pulse(t, T_GRAB, 0.02, 0.12)
            ear_pin = 0.90
        return {
            "pos": pos, "pitch": body_pitch, "yaw": body_yaw, "roll": roll, "flex": spine_flex,
            "jaw": jaw_open, "gphase": 0.0, "gw": 0.0, "cw": 0.0, "leap": -1.0,
            "pounce": pounce_u, "alpha": alpha, "scale": scale, "flash": flash, "ear_pin": ear_pin,
        }

    # Phase 2: Heavy gravity dive to the pitch & forceful cushioned feline landing (exact continuity from T_BITE_HOLD!)
    if t < T_LION_LAND:
        u = span(t, T_BITE_HOLD, T_LION_LAND)
        end_mouth = [BALL_GRAB_PT[0], BALL_GRAB_PT[1] - 0.6, BALL_GRAB_PT[2] + 3.0]
        p0 = sub3(end_mouth, _lion_mouth_offset(12.0, 0.0, 0.0, 4.0, 1.0))
        y_land = 14.15
        pos = [
            0.0,
            lerp(p0[1], y_land, ease_in(u, 1.95)),
            lerp(p0[2], LION_CROUCH_Z, ease_out(u, 1.15)),
        ]
        body_pitch = lerp(12.0, 26.0, math.sin(math.pi * min(1.0, u * 1.05)))
        body_pitch = lerp(body_pitch, 3.0, smooth(span(u, .80, 1.0)))
        spine_flex = lerp(4.0, -12.0, smooth(span(u, .65, 1.0)))
        return {
            "pos": pos, "pitch": body_pitch, "yaw": 0.0, "roll": 0.0, "flex": spine_flex,
            "jaw": JAW_CLAMP, "gphase": 0.0, "gw": 0.0, "cw": 0.0, "leap": -1.0,
            "pounce": 0.52 + 0.48 * u, "alpha": 31.0, "scale": 1.0, "flash": 0.0, "ear_pin": 0.5,
        }

    if t < T_GALLOP:
        land_dip = pulse(t, T_LION_LAND + .10, .10, .24)
        mount_dip = pulse(t, T_MOUNT + .08, .08, .16)
        coil = smooth(span(t, T_MOUNT + .04, T_GALLOP))
        surge = span(t, T_GALLOP - .13, T_GALLOP)
        breath = .25 * math.sin((t-T_LION_LAND)*5.8)
        height = 14.15 + breath - 2.15*land_dip - 2.35*mount_dip
        height = lerp(height, 15.5, smooth(surge))
        pos = [0.0, height, LION_CROUCH_Z + 4.6*surge**2]
        body_pitch = 3.0 + 4.0*land_dip + 3.0*mount_dip - 9.0*coil
        spine_flex = -12.0 - 8.0*mount_dip + 18.0*coil
        watch_yaw = -6.0 * pulse(t, T_VAULT + .18, .26, .26)
        return {
            "pos": pos, "pitch": body_pitch, "yaw": watch_yaw, "roll": 0.0, "flex": spine_flex,
            "jaw": JAW_CLAMP, "gphase": 0.0, "gw": 0.0, "cw": 1.0 - .45*coil, "leap": -1.0,
            "pounce": -1.0, "alpha": 31.0, "scale": 1.0,
            "flash": pulse(t, T_LION_LAND, .02, .12) + pulse(t, T_MOUNT, .02, .10) + pulse(t, T_GALLOP, .06, .04),
            "ear_pin": .4 + .6*coil,
        }

    if t < T_COLLIDE:
        u_g = span(t, T_GALLOP, T_COLLIDE)
        phase = (t - T_GALLOP) * GALLOP_FREQ % 1
        angle = math.tau * (phase - .125)
        launch = smooth(span(t, T_GALLOP, T_GALLOP + .10))
        ram = smooth(span(t, T_COLLIDE - .20, T_COLLIDE))
        stride = launch * (1 - ram)
        dist_u = 0.24 * u_g + 0.76 * (u_g ** 1.24)
        height = 15.4 + 2.25 * math.cos(2 * angle) + 1.55 * math.cos(angle)
        pos = [
            0.78 * math.sin(angle) * stride + 1.4 * ram,
            lerp(lerp(15.5, height, launch), 13.2, ram),
            lerp(LION_CROUCH_Z + 4.6, DEFENDER_Z - 15.5, dist_u) + 2.4 * math.sin(angle) * stride,
        ]
        body_pitch = lerp(lerp(-8.0, 14.5 * math.sin(angle), launch), -16.0, ram)
        roll = 4.6 * math.sin(2 * angle) * stride - 6.5 * ram
        body_yaw = 2.4 * math.cos(angle) * stride - 9.0 * ram
        spine_flex = lerp(lerp(8.0, 28.0 * math.cos(angle), launch), -22.0, ram)
        return {
            "pos": pos, "pitch": body_pitch, "yaw": body_yaw, "roll": roll, "flex": spine_flex,
            "jaw": JAW_CLAMP, "gphase": phase, "gw": stride, "cw": 0.0, "leap": -1.0,
            "pounce": -1.0, "alpha": 31.0, "scale": 1.0,
            "flash": pulse(t, T_GALLOP, .02, .14), "ear_pin": 1.0,
        }

    if t < T_LEAP_GO:
        hu = span(t, T_COLLIDE, T_LEAP_GO)
        shudder = .65 * math.sin(hu * math.tau) * math.sin(hu * math.pi)
        return {
            "pos": [1.4 + shudder, 13.2 + 1.6 * hu, DEFENDER_Z - 15.5 + 3.0 * hu],
            "pitch": lerp(-16.0, -34.0, smooth(hu)), "yaw": lerp(-9.0, -4.0, smooth(hu)), "roll": lerp(-6.5, -9.0, smooth(hu)),
            "flex": lerp(-22.0, 16.0, smooth(hu)), "jaw": JAW_CLAMP, "gphase": 0.0, "gw": 0.0, "cw": 0.0,
            "leap": 0.05 * hu, "pounce": -1.0, "alpha": 31.0, "scale": 1.0, "flash": 1.0, "ear_pin": 1.0,
        }

    dt = t - T_LEAP_GO
    z_start = DEFENDER_Z - 12.5
    z = z_start + 72.0 * dt - 5.0 * dt * dt
    y_leap = 14.8 + 88.0 * dt - 65.5 * dt * dt
    x_leap = lerp(1.4, 0.0, smooth(span(dt, 0.0, 0.42)))
    body_pitch = lerp(-34.0, 18.0, smooth(span(dt, 0.0, 1.15)))
    body_yaw = lerp(-4.0, 0.0, smooth(span(dt, 0.0, 0.35)))
    roll = lerp(-9.0, 0.0, smooth(span(dt, 0.0, 0.40)))
    spine_flex = lerp(12.0, 22.0, smooth(span(dt, 0.0, 0.35)))
    spine_flex = lerp(spine_flex, -10.0, smooth(span(dt, 0.68, 1.15)))
    jaw_open = JAW_CLAMP if t < T_DISSIPATE else lerp(JAW_CLAMP, 48.0, span(t, T_DISSIPATE, T_DISS_END))
    leap_u = clamp_u(0.05 + dt / 1.05)

    if t < T_DISSIPATE:
        alpha, scale = 31.0, 1.0
        flash = pulse(t, T_LEAP_GO, 0.02, 0.14)
    elif t <= T_DISS_END:
        du = span(t, T_DISSIPATE, T_DISS_END)
        flash = pulse(t, T_DISSIPATE + 0.05, 0.04, 0.16)
        alpha = 28.0 * (1.0 - ease_in(du, 1.5))
        scale = 1.0 + 0.22 * ease_out(du, 1.8)
    else:
        alpha, scale, flash = 0.0, 0.0, 0.0

    return {
        "pos": [x_leap, max(12.0, y_leap), z], "pitch": body_pitch, "yaw": body_yaw, "roll": roll,
        "flex": spine_flex, "jaw": jaw_open, "gphase": 0.0, "gw": 0.0, "cw": 0.0, "leap": leap_u,
        "pounce": -1.0, "alpha": alpha, "scale": scale, "flash": flash, "ear_pin": 0.85,
    }


FOREARM = 6.35
SHIN = 5.15
METATARSUS = 3.65
PAW_HEIGHT = 1.75
SOLE_Y = .12

# Touchdown and release in fractions of one high-speed rotary sprint stride (45% airborne suspension!).
FOOTFALLS = {"fr": (.235, .420), "fl": (.325, .510), "bl": (.670, .855), "br": (.760, .945)}


def _footfalls(code):
    front = code[0] == "f"
    side = 1 if code[1] == "l" else -1
    x = side * (5.1 if front else 4.8)
    z = LION_CROUCH_Z + (10.8 if front else -10.5) + side*.7
    land = T_LION_LAND + (0 if front else .067)
    release = T_GALLOP + {"fr": -.115, "fl": -.073, "bl": -.035, "br": .015}[code]
    yield land, release, [x, SOLE_Y, z]
    touch, leave = FOOTFALLS[code]
    for stride in range(STRIDES):
        start = T_GALLOP + (stride+touch)/GALLOP_FREQ
        end = T_GALLOP + (stride+leave)/GALLOP_FREQ
        if not front and stride == STRIDES-1:
            start += .060
            end = T_LEAP_GO - (.040 if code == "bl" else 0)
        mid = _lion_root_kinematics((start+end)*.5)["pos"]
        track = side * (3.35 if front else 6.95)
        yield start, end, [.45*mid[0]+track, SOLE_Y, mid[2]+(9.25 if front else -10.6)]


CONTACTS = {code: list(_footfalls(code)) for code in FOOTFALLS}


def _paw_goal(t, code, origin, kin):
    front = code[0] == "f"
    side = 1 if code[1] == "l" else -1
    scale = kin["scale"]
    contacts = CONTACTS[code]
    land, _, plant = contacts[0]
    if t < land:
        u = smooth(span(t, land-.16, land))
        reach = (11 if front else -10) + side
        drop = 7 if front else 9
        target = add3(origin, scale3([side*1.4, -drop, reach], scale))
        return lerp3(target, plant, u), (1-u)*(12 if front else 52)

    for i, (_, end, plant) in enumerate(contacts):
        if t <= end:
            return plant, 0.0
        if i+1 == len(contacts):
            break
        touch, _, following = contacts[i+1]
        if t < touch:
            u = span(t, end, touch)
            arc = math.sin(math.pi*u)**2
            target = lerp3(plant, following, smooth(u))
            # The hind feet pass outside the forefeet in the gathered suspension.
            if front and i:
                target[0] -= side*1.15*pulse(u, .22, .22, .34)
            if not front:
                target[0] += side*1.8*pulse(u, .78, .32, .22)
            recover = smooth(span(u, .32, .68))
            sweep = lerp(3.4, 6.8, recover) if front else lerp(7.2, 3.8, recover)
            target[2] -= sweep*math.sin(math.tau*u)*math.sin(math.pi*u)
            target[1] += (7.4 if front else 6.0)*arc
            pitch = 62*pulse(u, .36, .36, .36) - 18*pulse(u, .8, .2, .2)
            return target, pitch

    push = smooth(span(t, end, min(end+.24, T_LEAP_GO+.095)))
    flight = smooth(span(t, T_LEAP_GO, T_LEAP_GO+.62))
    reach = lerp(5.5, 12, flight) if front else lerp(-13, -8, flight)
    drop = lerp(5, 8, flight) if front else lerp(8, 11, flight)
    target = add3(origin, scale3([side*1.6, -drop, reach+side], scale))
    pitch = lerp(45, 4, flight) if front else 62
    goal = lerp3(plant, target, push)
    if front:
        goal[0] -= side*1.85*pulse(t, end+.075, .075, .11)
    return goal, pitch*push


def _leg_pose(t, code, origin, kin, parts):
    """Solve in the plane of the shoulder or hip and the planted foot."""
    scale = kin["scale"]
    goal, curl = _paw_goal(t, code, origin, kin)
    return place_paw(code, origin, scale, goal, curl, parts)


def place_paw(code, origin, scale, goal, curl, parts):
    front = code[0] == "f"
    paw_rot = author.axis(0, curl)
    ankle = add3(goal, [0, scale*PAW_HEIGHT, 0])
    tip_drop = max(4.67*paw_rot[5], -1.3*paw_rot[5], 0)
    ankle[1] = max(ankle[1], SOLE_Y + scale*(PAW_HEIGHT*paw_rot[4]+tip_drop))
    dx, dy, dz = scale3(sub3(ankle, origin), 1/scale)
    roll = math.degrees(math.atan2(dx, -dy))
    down = math.hypot(dx, dy)
    upper, lower = (7.6, FOREARM) if front else (8.0, SHIN)
    if not front:
        extension = smooth(span(math.hypot(down, dz), 7.5, 16))
        hock = math.atan2(-dz, down) - math.radians(lerp(48, 16, extension))
        down -= METATARSUS*math.cos(hock)
        dz += METATARSUS*math.sin(hock)
    distance = math.hypot(down, dz)
    reach = min(upper + lower - .02, max(abs(upper-lower) + .02, distance))
    cosine = (reach**2 - upper**2 - lower**2) / (2*upper*lower)
    bend = math.acos(cosine) * (-1 if front else 1)
    pitch = math.atan2(-dz, down) - math.atan2(lower*math.sin(bend), upper+lower*cosine)

    def segment(name, point, angle, length):
        rotation = author.euler([math.degrees(angle), 0, roll])
        parts[name] = (point, rotation, [scale]*3)
        return add3(point, kit.apply3([0, -length*scale, 0], rotation))

    knee = segment(f"leg_{code}_u", origin, pitch, upper)
    wrist = segment(f"leg_{code}_l", knee, pitch+bend, lower)
    if not front:
        wrist = segment(f"hock_{code}", wrist, hock, METATARSUS)
    parts[f"paw_{code}"] = (wrist, paw_rot, [scale]*3)
    return add3(wrist, kit.apply3([0, -PAW_HEIGHT*scale, .8*scale], paw_rot))


def lion_skeleton(t):
    """World transforms for the 23 lion parts, mouth, saddle and soles."""
    kin = _lion_root_kinematics(t)
    s = kin["scale"]
    if s <= 1e-4:
        return {"visible": False, "kin": kin, "parts": {}, "mouth": BALL_APEX, "saddle": [0.0, 18.0, LION_CROUCH_Z],
                "saddle_rot": kit.IDENTITY, "paws": {}}

    root_pos = kin["pos"]
    root_rot = author.euler([kin["pitch"], kin["yaw"], kin["roll"]])

    def child_tf(parent_p, parent_r, local_off, local_rot):
        wp = add3(parent_p, kit.apply3(scale3(local_off, s), parent_r))
        wr = author.mul3(local_rot, parent_r)
        return wp, wr

    flex = kin["flex"]
    chest_p, chest_r = child_tf(root_pos, root_rot, [0.0, 0.4, 2.5], author.euler([-0.46 * flex, 0.0, 0.0]))
    hip_p, hip_r = child_tf(root_pos, root_rot, [0.0, 0.2, -3.5], author.euler([0.54 * flex, 0.0, 0.0]))

    gallop_head_bob = -7.5 * math.sin(kin["gphase"] * 2.0 * math.pi) * kin["gw"]
    neck_pitch = -22.0 + 0.35 * flex - 0.32 * kin["pitch"] + gallop_head_bob
    neck_p, neck_r = child_tf(chest_p, chest_r, [0.0, 2.6, 8.2], author.euler([neck_pitch, 0.0, 0.0]))

    head_pitch = 16.0 - 0.28 * kin["pitch"] - 0.4 * gallop_head_bob
    head_p, head_r = child_tf(neck_p, neck_r, [0.0, 2.2, 5.2], author.euler([head_pitch, 0.0, 0.0]))

    mane_flare = 1.0 + 0.11 * kin["flash"] + (0.05 * math.sin(t * 28.0) * kin["gw"])
    mane_c_p, mane_c_r = child_tf(neck_p, neck_r, [0.0, 1.0, 1.8], author.euler([15.0, 0.0, 0.0]))
    mane_o_p, mane_o_r = child_tf(neck_p, neck_r, [0.0, 1.4, 3.8], author.euler([11.0, 0.0, 0.0]))

    jaw_p, jaw_r = child_tf(head_p, head_r, [0.0, -1.6, 1.6], author.euler([kin["jaw"], 0.0, 0.0]))

    mouth_pos = add3(head_p, kit.apply3(scale3(MOUTH_LOCAL, s), head_r))

    saddle_pos = add3(chest_p, kit.apply3(scale3([0.0, 4.7, -3.2], s), chest_r))
    saddle_rot = chest_r

    parts = {
        "torso_chest": (chest_p, chest_r, [s, s, s]),
        "torso_hip":   (hip_p, hip_r, [s, s, s]),
        "neck":        (neck_p, neck_r, [s, s, s]),
        "mane_core":   (mane_c_p, mane_c_r, [s * (0.98 + 0.04 * mane_flare)] * 3),
        "mane_outer":  (mane_o_p, mane_o_r, [s * mane_flare, s * mane_flare, s * (0.96 + 0.08 * mane_flare)]),
        "head_upper":  (head_p, head_r, [s, s, s]),
        "jaw_lower":   (jaw_p, jaw_r, [s, s, s]),
    }

    paws = {}
    for code in FOOTFALLS:
        side = 1 if code[1] == "l" else -1
        if code[0] == "f":
            origin, _ = child_tf(chest_p, chest_r, [4.5*side, -1.6, 5.8], kit.IDENTITY)
        else:
            origin, _ = child_tf(hip_p, hip_r, [4.2*side, -1.0, -6.2], kit.IDENTITY)
        paws[code] = _leg_pose(t, code, origin, kin, parts)

    tail_wave1 = 26.0 * math.sin(t * 14.0)
    tail_wave2 = 34.0 * math.sin(t * 14.0 - 1.2)
    tail_pitch1 = lerp(-16, -14 + 18*math.sin(kin["gphase"]*math.tau-.8), kin["gw"])
    tail_pitch1 = lerp(tail_pitch1, 12, smooth(span(t, T_COLLIDE-.22, T_LEAP_GO)))
    tail_pitch1 = lerp(tail_pitch1, -32, smooth(span(t, T_LEAP_GO, T_LEAP_GO+.38)))
    t1_p, t1_r = child_tf(hip_p, hip_r, [0.0, 2.2, -9.2], author.euler([tail_pitch1, tail_wave1 * 0.45, 0.0]))
    t2_p, t2_r = child_tf(t1_p, t1_r, [0.0, 0.0, -7.2], author.euler([14.0 + 0.35 * tail_wave2, tail_wave2 * 0.65, 0.0]))
    parts["tail_base"] = (t1_p, t1_r, [s, s, s])
    parts["tail_tip"] = (t2_p, t2_r, [s, s, s])

    return {
        "visible": True, "kin": kin, "parts": parts,
        "mouth": mouth_pos, "saddle": saddle_pos, "saddle_rot": saddle_rot, "paws": paws,
    }


LION_CACHE = [lion_skeleton(f / KF) for f in range(FRAMES)]


def lion_at(t):
    idx = max(0, min(FRAMES - 1, round(t * KF)))
    return LION_CACHE[idx]


def orient_along_dir(vel, roll_deg=0.0):
    """Orthonormal right-handed 3x3 basis whose local +Z points strictly along `vel` (local -Z trails behind!)."""
    fwd = kit.unit(vel)
    ref = [0.0, 1.0, 0.0] if abs(fwd[1]) < 0.92 else [1.0, 0.0, 0.0]
    right = kit.unit(kit.cross(ref, fwd))
    up = kit.cross(fwd, right)
    base = kit.basis(right, up, fwd)
    return author.mul3(author.euler([0.0, 0.0, roll_deg]), base) if roll_deg else base


# ---------------------------------------------------------------- ball trajectory

def ball_path(t):
    if t <= T_KICK:
        return list(BALL_START)
    if t <= T_GRAB:
        u = span(t, T_KICK, T_GRAB)
        peak_u = min(1.0, u / 0.88)
        y = BALL_START[1] + (BALL_APEX[1] - BALL_START[1]) * (1.0 - (1.0 - peak_u) ** 2.2)
        if u > 0.88:
            # Gently hangs at apex -> arrives at exact BALL_GRAB_PT (65.8) right as the lion's open jaws snap shut!
            y = lerp(BALL_APEX[1], BALL_GRAB_PT[1], ((u - 0.88) / 0.12) ** 2)
        z = lerp(BALL_START[2], BALL_GRAB_PT[2], ease_out(u, 1.45))
        return [0.0, y, z]
    if t <= T_DISSIPATE:
        # Exact C0/C1 lock inside the lion's clamped jaws (mouth_world(T_GRAB) == BALL_GRAB_PT to 0.000 units!)
        return lion_skeleton(t)["mouth"]
    rel = lion_skeleton(T_DISSIPATE)["mouth"]
    if t <= T_BALL_BOUNCE:
        u = span(t, T_DISSIPATE, T_BALL_BOUNCE)
        y = lerp(rel[1], 2.2, u * u) + 5.6 * u * (1.0 - u)
        x = lerp(rel[0], LAND_BALL_X, smooth(u))
        z = lerp(rel[2], LAND_BALL_Z, ease_out(u, 1.25))
        return [x, max(2.2, y), z]
    if t <= T_BALL_SETTLE:
        u = span(t, T_BALL_BOUNCE, T_BALL_SETTLE)
        hop = 7.8 * 4.0 * u * (1.0 - u)
        x = lerp(LAND_BALL_X, LAND_BALL_X - 0.6, u)
        z = lerp(LAND_BALL_Z, LAND_BALL_Z + 4.4, ease_out(u, 1.35))
        return [x, 2.2 + hop, z]
    u = span(t, T_BALL_SETTLE, T_END)
    mini = 1.9 * 4.0 * clamp_u(u / 0.42) * (1.0 - clamp_u(u / 0.42)) if u < 0.42 else 0.0
    return [LAND_BALL_X - 0.6 - 0.4 * ease_out(u, 1.8), 2.2 + mini, LAND_BALL_Z + 4.4 + 2.0 * ease_out(u, 2.2)]


def ball_track():
    spin, scale, angle = [], [], 0.0
    for f in range(FRAMES):
        t = f / KF
        if T_KICK <= t < T_GRAB:
            angle -= 1040.0 / KF
        elif T_GRAB <= t < T_DISSIPATE:
            angle += 0.0
        elif T_DISSIPATE <= t < T_BALL_SETTLE:
            angle += 780.0 / KF
        elif t >= T_BALL_SETTLE:
            angle += 260.0 * (1.0 - span(t, T_BALL_SETTLE, T_END)) / KF
        spin.append(author.euler([angle % 360.0, 0.0, 0.0]))
        sq_k = 0.24 * pulse(t, T_KICK, 0.02, 0.08)
        # Visceral vertical jaw-bite compression right as the lion's fangs clamp down on the ball!
        sq_g = 0.28 * pulse(t, T_GRAB + 0.02, 0.02, 0.14)
        sq_b = 0.28 * pulse(t, T_BALL_BOUNCE, 0.02, 0.07) + 0.12 * pulse(t, T_BALL_SETTLE, 0.02, 0.06)
        sq = max(sq_k, sq_g, sq_b)
        scale.append([1.0 + 0.52 * sq, 1.0 - sq, 1.0 + 0.52 * sq])
    return [ball_path(f / KF) for f in range(FRAMES)], spin, scale


# ---------------------------------------------------------------- anatomical helpers & pole-vector leg IK

def arm(side, down, forward, elbow=24):
    """Strictly anatomical shoulder/elbow Euler helper.
    down in [8, 68], forward in [-42, 66], elbow in [14, 112]."""
    down = max(8.0, min(68.0, down))
    forward = max(-42.0, min(66.0, forward))
    elbow = max(14.0, min(112.0, elbow))
    sign = 1 if side == "R" else -1
    return {f"arm1{side}": [0.0, sign * forward, sign * down], f"arm2{side}": [0.0, sign * elbow, 0.0]}


def arms(left, right):
    return {**arm("L", *left), **arm("R", *right)}


def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    upper = -t["leg2L"][1]
    lower = -t["leg3L"][1]
    leg = upper + lower
    waist_y = t["waist"][1]
    hip_y = waist_y + t["leg1L"][1]
    hip_x = abs(t["leg1L"][0])
    ankle_h = max(1.2, hip_y - leg)
    return {
        "upper": upper, "lower": lower, "leg": leg, "scale": leg / 8.82,
        "waist_y": waist_y, "hip_y": hip_y, "hip": hip_x, "ankle_h": ankle_h,
    }


def safe_look_at(joints, f, target, max_pitch_up=34.0, max_pitch_down=22.0, max_yaw=38.0, weight=0.78):
    chest_world = author.mul3(author.mul3(joints["chest"]["r"][f], joints["waist"]["r"][f]), joints["root"]["r"][f])
    head = kit.world_point(joints, ["head", "chest", "waist", "root"], f)
    d_world = kit.unit(sub3(target, head))
    d = kit.apply3(d_world, kit.transpose(chest_world))
    yaw_deg = math.degrees(math.atan2(d[0], max(0.08, d[2]) if d[2] > -0.2 else d[2]))
    pitch_deg = -math.degrees(math.atan2(d[1], math.hypot(d[0], d[2])))
    yaw_deg = max(-max_yaw, min(max_yaw, yaw_deg))
    pitch_deg = max(-max_pitch_up, min(max_pitch_down, pitch_deg))
    want = author.euler([pitch_deg, yaw_deg, 0.0])
    return kit.blend_rotation(joints["head"]["r"][f], want, weight)


def solve_leg_ik(joints, side, f, target_root, pole_root, foot_frame_root=None,
                 air_foot_euler=None, air_weight=0.0):
    """Analytic pole-vector 2-bone leg IK in root space.
    IMPORTANT IE3 COORDINATE SIGN: Left (L) is +X, Right (R) is -X!
    Knee strictly flexes along local +X in [8 deg, 128 deg] toward `pole_root`."""
    waist = joints["waist"]
    thigh, shin, foot = (joints[part + side] for part in ("leg1", "leg2", "leg3"))
    hip = add3(kit.apply3(thigh["t"][f], waist["r"][f]), waist["t"][f])
    vec = sub3(target_root, hip)
    upper, lower = -shin["t"][f][1], -foot["t"][f][1]
    min_d = abs(upper - lower) + 0.45
    max_d = (upper + lower) * 0.990
    raw_d = math.sqrt(kit.dot(vec, vec))
    d = max(min_d, min(max_d, raw_d))
    direction = scale3(vec, 1.0 / raw_d) if raw_d > 1e-5 else [0.0, -1.0, 0.0]

    pole = kit.unit(pole_root)
    proj = sub3(pole, scale3(direction, kit.dot(pole, direction)))
    if kit.dot(proj, proj) < 0.04:
        alt = [0.0, 1.0, 0.2]
        proj = sub3(alt, scale3(direction, kit.dot(alt, direction)))
    p_perp = kit.unit(proj)

    cos_a = max(-1.0, min(1.0, (upper * upper + d * d - lower * lower) / (2.0 * upper * d)))
    sin_a = math.sqrt(max(0.0, 1.0 - cos_a * cos_a))
    cos_b = max(-1.0, min(1.0, (upper * upper + lower * lower - d * d) / (2.0 * upper * lower)))
    flex = max(math.radians(8.0), min(math.radians(128.0), math.pi - math.acos(cos_b)))

    t_dir = add3(scale3(direction, cos_a), scale3(p_perp, sin_a))
    y_axis = scale3(t_dir, -1.0)
    x_axis = kit.unit(kit.cross(p_perp, direction))
    z_axis = kit.cross(x_axis, y_axis)

    upper_rot = kit.basis(x_axis, y_axis, z_axis)
    knee_rot = author.euler([math.degrees(flex), 0.0, 0.0])
    hip_rot = author.mul3(upper_rot, kit.transpose(waist["r"][f]))
    shin_frame = author.mul3(knee_rot, upper_rot)

    ground_rot = (author.mul3(foot_frame_root, kit.transpose(shin_frame))
                  if foot_frame_root is not None else kit.transpose(shin_frame))
    if air_foot_euler is not None and air_weight > 0.0:
        air_rot = author.euler(air_foot_euler)
        foot_rot = air_rot if air_weight >= 1.0 else kit.blend_rotation(ground_rot, air_rot, air_weight)
    else:
        foot_rot = ground_rot

    thigh["r"][f] = hip_rot
    shin["r"][f] = knee_rot
    foot["r"][f] = foot_rot


def init_player_joints(body_nodes):
    return {n["name"]: {"t": [list(n["t"]) for _ in range(FRAMES)],
                        "r": [list(n["r"]) for _ in range(FRAMES)]} for n in body_nodes}


def apply_pose_keys(joints, pose_keys):
    names = sorted({nm for _, p in pose_keys for nm in p})
    for nm in names:
        keys = [(k(t), p[nm]) for t, p in pose_keys if nm in p]
        for f, eul in enumerate(kit.pose_track(keys, FRAMES)):
            joints[nm]["r"][f] = author.euler(eul)


def animate_cape_and_hair(joints, body_nodes, is_attacker=True):
    """Fluid secondary wind & inertia physics for Kidou's red cape (mant1/mant2) and hair (hair_buck/hailL/hairR)!"""
    bind = {n["name"]: list(n["r"]) for n in body_nodes}
    for f in range(FRAMES):
        t = f / KF
        p0 = joints["root"]["t"][max(0, f - 1)]
        p1 = joints["root"]["t"][min(FRAMES - 1, f + 1)]
        vel_y = (p1[1] - p0[1]) * (KF * 0.5)
        speed = math.hypot(p1[0] - p0[0], p1[2] - p0[2]) * (KF * 0.5)

        if is_attacker:
            # Cape billows dramatically backward on high-speed runs AND snaps down/back on the explosive high mount jump!
            jump_drag = max(0.0, vel_y) * 0.35 + max(0.0, -vel_y) * 0.65
            billow = min(66.0, 8.0 + speed * 0.52 + jump_drag)
            if T_GALLOP <= t <= T_DISS_END:
                billow = max(billow, 56.0)
            flutter1 = (4.0 + 0.07 * speed) * math.sin(t * 17.5)
            flutter2 = (7.0 + 0.13 * speed) * math.sin(t * 17.5 - 1.1) + 3.5 * math.sin(t * 29.0)
            sway = 4.5 * math.sin(t * 9.0)
            m1_deg = max(4.0, min(68.0, billow + flutter1))
            m2_deg = max(-10.0, min(44.0, 0.36 * billow + flutter2))
            hair_deg = max(0.0, min(38.0, 0.40 * billow + 0.45 * flutter1))
        else:
            billow = min(62.0, 6.0 + speed * 0.85)
            flutter1 = 6.0 * math.sin(t * 22.0) if speed > 10 else 1.5 * math.sin(t * 5.0)
            m1_deg = max(2.0, min(68.0, billow + flutter1))
            m2_deg = max(-8.0, min(42.0, 0.4 * billow + 1.2 * flutter1))
            hair_deg = max(0.0, min(38.0, 0.45 * billow))
            sway = 0.0

        if "mant1" in joints:
            joints["mant1"]["r"][f] = author.mul3(author.euler([0.0, sway, m1_deg]), bind["mant1"])
        if "mant2" in joints:
            joints["mant2"]["r"][f] = author.mul3(author.euler([0.0, sway * 0.8, m2_deg]), bind["mant2"])
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = author.mul3(author.euler([0.0, 0.0, hair_deg]), bind["hair_buck"])
        for side, sign in (("hailL", 1.0), ("hairR", -1.0)):
            if side in joints:
                joints[side]["r"][f] = author.mul3(author.euler([0.0, 0.0, sign * 0.25 * hair_deg]), bind[side])


# ---------------------------------------------------------------- attacker player (L1: Kidou — crisp kick & HUGE mount jump!)

ATTACKER_KEYS = [
    # 1. Athletic approach -> deep soccer plant -> crisp extended lofted chip-kick (ZERO ball clipping!)
    (0.00,           {"waist": [16, 8, 0],    "chest": [8, -6, 0],   **arms((52, 24, 62), (54, -18, 58))}),
    (T_STEP1,        {"waist": [14, -10, 0],  "chest": [6, 8, 0],    **arms((50, -14, 60), (48, 26, 56))}),
    # Plant beside & behind the ball: left arm out wide for soccer balance, right arm coiled back!
    (T_PLANT,        {"waist": [14, -24, 6],  "chest": [6, 16, 3],   **arms((30, 46, 38), (44, -36, 56))}),
    # Crisp boot-meets-ball impact -> clean backward lean follow-through (arms well clear of rising ball!)
    (T_KICK,         {"waist": [-6, 10, 4],   "chest": [-4, -8, 2],  **arms((36, -18, 42), (34, 34, 38))}),
    (T_KICK + 0.20,  {"waist": [-16, 22, 3],  "chest": [-8, -12, 0], **arms((40, -30, 42), (34, 38, 34))}),
    (T_KICK_RECOVER, {"waist": [6, 4, 0],     "chest": [-2, -2, 0],  **arms((56, 12, 38), (56, 10, 36))}),

    # 2. Diagonal flank sprint -> DEEP explosive launch crouch -> SOARING HIGH JUMP -> heavy saddle slam!
    (T_LION_LAND + 0.02, {"waist": [14, 4, 0],    "chest": [6, -2, 0],   **arms((54, 16, 46), (54, 14, 46))}),
    (T_RUN_START,        {"waist": [22, -8, -2],  "chest": [10, 8, 0],   **arms((48, -22, 74), (48, 30, 72))}),
    (T_RUN_START + 0.20, {"waist": [24, 10, 2],   "chest": [10, -8, 0],  **arms((48, 32, 76), (50, -24, 74))}),
    # DEEP EXPLOSIVE JUMP COIL! Torso folds low, BOTH arms cocked dramatically back ready to hurl upward!
    (T_CROUCH_LOAD,  {"waist": [40, 18, 4],   "chest": [18, -8, 2],  **arms((44, -38, 76), (44, -38, 76))}),
    # EXPLOSIVE LAUNCH DRIVE! Chest opens upright & BOTH arms hurl forcefully skyward!
    (T_VAULT + 0.08, {"waist": [8, 12, -2],   "chest": [-8, -6, 0],  **arms((16, 60, 32), (16, 56, 36))}),
    # SOARING AERIAL APEX high above the lion's back — poised forward reaching for the fiery mane!
    (T_MOUNT_APEX,   {"waist": [24, 6, -4],   "chest": [10, -4, -2], **arms((22, 62, 44), (24, 58, 42))}),
    # Heavy decisive drop onto the lion's back -> deep athletic jockey impact absorption!
    (T_MOUNT,        {"waist": [38, 0, 0],    "chest": [16, 0, 0],   **arms((30, 62, 62), (30, 62, 62))}),
    (T_MOUNT + 0.12, {"waist": [44, 0, 0],    "chest": [18, 0, 0],   **arms((32, 62, 68), (32, 62, 68))}),

    # 3. Thunderous electric gallop -> brutal collision -> soaring leap -> electric dissipation -> landing!
    (T_GALLOP + 0.08,    {"waist": [40, 0, 0],    "chest": [16, 0, 0],   **arms((32, 60, 58), (32, 60, 58))}),
    (T_GALLOP + 0.91,    {"waist": [38, 0, 0],    "chest": [14, 0, 0],   **arms((30, 58, 54), (30, 58, 54))}),
    (T_COLLIDE,          {"waist": [44, -6, -3],  "chest": [18, 6, 0],   **arms((28, 62, 66), (28, 62, 66))}),
    (T_LEAP_GO + 0.41,   {"waist": [28, 0, 0],    "chest": [10, 0, 0],   **arms((32, 54, 46), (32, 54, 46))}),
    (T_DISSIPATE,    {"waist": [32, 0, 0],    "chest": [12, 0, 0],   **arms((34, 48, 44), (34, 48, 44))}),
    (T_DISS_END,     {"waist": [28, 0, 0],    "chest": [10, 0, 0],   **arms((34, 34, 42), (34, 34, 42))}),
    (T_PLAYER_LAND - 0.06, {"waist": [18, -4, 0], "chest": [8, 4, 0],  **arms((42, 22, 48), (40, -14, 52))}),
    (T_PLAYER_LAND,        {"waist": [26, -8, 2], "chest": [12, 6, 0], **arms((40, 30, 56), (38, -20, 58))}),
    (T_PLAYER_LAND + 0.16, {"waist": [36, -12, 4],"chest": [18, 8, 2], **arms((44, -22, 62), (34, 44, 44))}),
    (T_PLAYER_LAND + 0.48, {"waist": [18, 10, 0], "chest": [6, -6, 0], **arms((50, 18, 46), (48, -12, 44))}),
    (T_END,                {"waist": [14, 12, 0], "chest": [4, -8, 0], **arms((54, 16, 40), (52, -10, 38))}),
]


def attacker_root_pos(t, rig):
    """100% continuous, gravity-faithful world position of Kidou across all 6 cuts."""
    s = rig["scale"]
    # 1. Grounded approach stopping cleanly BEHIND BALL_START (z=4.4) -> ZERO clipping with rising ball!
    if t < T_RUN_START:
        if t < T_PLANT:
            u = span(t, 0.0, T_PLANT)
            return [0.0, 0.0, lerp(-12.6, 0.2, ease_out(u, 1.35))]
        if t < T_KICK + 0.26:
            u = span(t, T_PLANT, T_KICK + 0.26)
            return [0.0, 0.0, lerp(0.2, 1.1, smooth(u))]
        u = smooth(span(t, T_KICK + 0.26, T_RUN_START))
        return [lerp(0.0, -5.8, u), 0.0, lerp(1.1, 6.5, u)]

    # 2. Aggressive diagonal sprint cleanly up beside lion's RIGHT (-X) flank -> brakes into deep jump coil!
    if t < T_VAULT:
        if t < T_CROUCH_LOAD:
            u = span(t, T_RUN_START, T_CROUCH_LOAD)
            x = lerp(-5.8, -9.2, smooth(u))
            z = lerp(6.5, 21.2, ease_out(u, 1.15))
            y = 0.85 * abs(math.sin(u * 2.0 * math.pi)) * (1.0 - smooth(span(u, 0.78, 1.0)))
            return [x, y, z]
        # Grounded explosive takeoff load coil!
        u = span(t, T_CROUCH_LOAD, T_VAULT)
        return [-9.2, 0.0, lerp(21.2, 21.6, smooth(u))]

    # 3. EXAGGERATED HIGH, POWERFUL ANIME MOUNT LEAP! Rockets way above lion's back, then plunges onto saddle!
    if t < T_MOUNT:
        u = span(t, T_VAULT, T_MOUNT)
        sad = lion_skeleton(T_MOUNT)["saddle"]
        sad_root_y = sad[1] - rig["hip_y"] + 1.5 * s
        x = lerp(-9.2, sad[0], ease_out(u, 1.15))
        z = lerp(21.6, sad[2], ease_out(u, 1.15))
        # True explosive upward ballistic jump peaking ~19.5 units above lerp line (soaring well above lion's back!)
        jump_arc = 19.5 * (4.0 * u * (1.0 - u)) ** 0.90
        y = lerp(0.0, sad_root_y, u) + jump_arc
        return [x, y, z]

    # 4. Riding dynamically astride the lion through HEAVY drop dip, explosive gallop & giant leap!
    if t <= T_DISSIPATE:
        lk = lion_skeleton(t)
        sad = lk["saddle"]
        kin = lk["kin"]
        jockey_lag = -1.35 * math.cos(kin["gphase"] * 2.0 * math.pi - 0.85) * kin["gw"]
        mount_settle = -2.0 * pulse(t, T_MOUNT + 0.08, 0.05, 0.18)
        root_y = sad[1] - rig["hip_y"] + 1.5 * s + jockey_lag + mount_settle
        return [sad[0], root_y, sad[2]]

    # 5. Mid-air electric dissipation (holds riding crouch!) -> real parabolic descent to turf beside ball!
    lk_rel = lion_skeleton(T_DISSIPATE)
    rel_p = [lk_rel["saddle"][0], lk_rel["saddle"][1] - rig["hip_y"] + 1.5 * s, lk_rel["saddle"][2]]
    if t < T_PLAYER_LAND:
        u = span(t, T_DISSIPATE, T_PLAYER_LAND)
        y = lerp(rel_p[1], 0.0, u * u) + 6.4 * u * (1.0 - u)
        x = lerp(rel_p[0], LAND_PLAYER_X, smooth(u))
        z = lerp(rel_p[2], LAND_PLAYER_Z, ease_out(u, 1.25))
        return [x, max(0.0, y), z]

    # 6. Weighty forward-momentum turf skid decelerating cleanly beside the settled ball!
    skid = 4.8 * ease_out(span(t, T_PLAYER_LAND, T_PLAYER_LAND + 0.34), 2.3)
    return [LAND_PLAYER_X, 0.0, LAND_PLAYER_Z + skid]


def attacker_root_yaw(t):
    if t < T_RUN_START:
        return lerp(0.0, -14.0, smooth(span(t, T_KICK_RECOVER + 0.2, T_RUN_START)))
    if t < T_VAULT:
        return lerp(-14.0, 28.0, smooth(span(t, T_RUN_START, T_CROUCH_LOAD)))
    if t < T_MOUNT:
        return lerp(28.0, 0.0, smooth(span(t, T_VAULT, T_MOUNT)))
    if t >= T_PLAYER_LAND + 0.08:
        return lerp(0.0, 16.0, smooth(span(t, T_PLAYER_LAND + 0.08, T_PLAYER_LAND + 0.48)))
    return 0.0


def attacker_track(body_nodes):
    joints = init_player_joints(body_nodes)
    rig = body_rig(body_nodes)
    s, hip_x, ankle_h = rig["scale"], rig["hip"], rig["ankle_h"]

    apply_pose_keys(joints, ATTACKER_KEYS)

    def waist_dy(t):
        dy = -0.9
        dy -= 1.5 * pulse(t, T_PLANT, 0.14, 0.18)
        # Deep athletic jump-load compression right before explosive vault takeoff!
        dy -= 4.4 * pulse(t, T_CROUCH_LOAD, 0.14, 0.10)
        dy -= 4.2 * pulse(t, T_PLAYER_LAND + 0.16, 0.14, 0.38)
        if t >= T_PLAYER_LAND + 0.42:
            dy = lerp(dy, -1.6, smooth(span(t, T_PLAYER_LAND + 0.42, T_PLAYER_LAND + 0.65)))
        return dy * s

    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = attacker_root_pos(t, rig)
        joints["root"]["r"][f] = kit.yaw(attacker_root_yaw(t))
        joints["waist"]["t"][f][1] = rig["waist_y"] + waist_dy(t)
        if T_GALLOP <= t <= T_COLLIDE:
            kin = lion_at(t)["kin"]
            ang = kin["gphase"] * 2.0 * math.pi
            pump_x = 13.5 * math.sin(ang - 0.45) * kin["gw"]
            roll_z = 5.5 * math.sin(ang + 0.3) * kin["gw"]
            joints["waist"]["r"][f] = author.mul3(author.euler([pump_x, 0.0, roll_z]), joints["waist"]["r"][f])
            for side, sgn in (("L", -1.0), ("R", 1.0)):
                flex_el = sgn * (13.0 * math.sin(ang - 0.45)) * kin["gw"]
                joints[f"arm2{side}"]["r"][f] = author.mul3(author.euler([0.0, flex_el, 0.0]), joints[f"arm2{side}"]["r"][f])

    # Solve 100% UNCROSSED pole-vector leg IK on EVERY frame!
    # IE3 COORDINATE SIGN: LEFT (L) = +X, RIGHT (R) = -X!
    for f in range(FRAMES):
        t = f / KF
        rp = joints["root"]["t"][f]
        rr_inv = kit.transpose(joints["root"]["r"][f])

        def to_local(world_pt):
            return kit.apply3(sub3(world_pt, rp), rr_inv)

        # ---- Phase A: Crisp athletic extended straight-leg soccer loft-kick (0.00 -> T_RUN_START) ----
        if t < T_RUN_START:
            # LEFT leg (L = +X!): strides cleanly & plants solidly beside & behind the ball at z=2.5!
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
                u = smooth(span(t, T_KICK + 0.28, T_RUN_START))
                lf = [lerp(2.4 * s, rp[0] + (hip_x + 0.6 * s), u),
                      ankle_h + 1.8 * math.sin(math.pi * u), lerp(2.5, rp[2] - 0.5, u)]
                la = math.sin(math.pi * u) * 0.6
            solve_leg_ik(joints, "L", f, to_local(lf), [0.14, 0.25, 0.96],
                         air_foot_euler=[14.0, 0.0, 0.0], air_weight=la)

            # RIGHT leg (R = -X!): full soccer backswing -> low circular pendulum sweep -> STRAIGHT extended follow-through!
            hip_r_loc = add3(kit.apply3(joints["leg1R"]["t"][f], joints["waist"]["r"][f]), joints["waist"]["t"][f])
            r_ext = 0.968 * rig["leg"]  # Guarantees clean straight kicking leg (~18-22 deg natural knee flex, ZERO kneeing!)
            p_hit_world = [-0.25, 2.1, BALL_START[2] - 0.55]

            if t < T_STEP1:
                rf_loc = to_local([-(hip_x + 0.5 * s), ankle_h, -10.8])
                ra = 0.0
                rpole = [-0.12, 0.25, 0.96]
            elif t < T_PLANT:
                u = smooth(span(t, T_STEP1, T_PLANT))
                rf_loc = to_local([-(hip_x + 0.9 * s), lerp(ankle_h, ankle_h + 4.8 * s, u), lerp(-10.8, rp[2] - 5.2 * s, u)])
                ra = u
                rpole = [-0.14, lerp(0.25, 0.02, u), 0.96]
            elif t < T_KICK:
                # Curved pendulum downswing sweeping cleanly UNDER the hip into the underside of the ball!
                u = span(t, T_PLANT, T_KICK)
                p_back = [-(hip_x + 0.9 * s), ankle_h + 4.8 * s, rp[2] - 5.2 * s]
                wx = lerp(p_back[0], p_hit_world[0], ease_in(u, 1.4))
                wy = lerp(p_back[1], p_hit_world[1], ease_out(u, 1.35)) - 1.2 * s * math.sin(math.pi * u)
                wz = lerp(p_back[2], p_hit_world[2], ease_in(u, 1.55))
                rf_loc = to_local([wx, max(1.6, wy), wz])
                ra = 1.0
                rpole = [-0.14, lerp(0.02, 0.44, smooth(u)), lerp(0.96, 0.89, smooth(u))]
            elif t < T_KICK + 0.24:
                # TRUE STRAIGHT-LEG SOCCER FOLLOW-THROUGH sweeping along circular hip arc of radius 0.968*leg!
                u = ease_out(span(t, T_KICK, T_KICK + 0.24), 1.85)
                hit_loc = to_local(p_hit_world)
                ang0 = math.atan2(hit_loc[2] - hip_r_loc[2], max(0.5, hip_r_loc[1] - hit_loc[1]))
                ang = lerp(ang0, math.radians(76.0), u)
                rf_loc = [
                    lerp(hit_loc[0], -(hip_x + 0.55 * s), u),
                    hip_r_loc[1] - r_ext * math.cos(ang),
                    hip_r_loc[2] + r_ext * math.sin(ang),
                ]
                ra = 1.0
                rpole = [-0.14, lerp(0.44, 0.86, u), lerp(0.89, 0.50, u)]
            elif t < T_KICK_RECOVER + 0.16:
                # Smooth pendulum lower back down to turf!
                u = smooth(span(t, T_KICK + 0.24, T_KICK_RECOVER + 0.16))
                end_ang = math.radians(76.0)
                start_loc = [-(hip_x + 0.55 * s), hip_r_loc[1] - r_ext * math.cos(end_ang), hip_r_loc[2] + r_ext * math.sin(end_ang)]
                land_loc = to_local([rp[0] - (hip_x + 0.6 * s), ankle_h, rp[2] + 0.8])
                rf_loc = lerp3(start_loc, land_loc, u)
                ra = 1.0 - u
                rpole = [-0.14, lerp(0.86, 0.25, u), lerp(0.50, 0.96, u)]
            else:
                rf_loc = to_local([rp[0] - (hip_x + 0.6 * s), ankle_h, rp[2] + 0.8])
                ra = 0.0
                rpole = [-0.14, 0.25, 0.96]
            solve_leg_ik(joints, "R", f, rf_loc, rpole,
                         air_foot_euler=[32.0, 0.0, 0.0], air_weight=ra)

        # ---- Phase B: Diagonal flank sprint -> deep explosive vertical-jump takeoff coil! ----
        elif t < T_VAULT:
            if t < T_CROUCH_LOAD:
                u = span(t, T_RUN_START, T_CROUCH_LOAD)
                env = math.sin(math.pi * u) ** 0.80
                for side, sign, ph_off, z_init in (("L", 1.0, 0.0, -0.5), ("R", -1.0, 0.5, 0.5)):
                    ph = u * 1.5 + ph_off
                    stride_z = 3.4 * s * math.sin(ph * 2.0 * math.pi) * env + z_init * (1.0 - smooth(span(u, 0.0, 0.26)))
                    lift = max(0.0, 2.6 * s * math.sin(ph * 2.0 * math.pi)) * env
                    loc = [sign * (hip_x + 0.6 * s), ankle_h + lift, stride_z]
                    solve_leg_ik(joints, side, f, loc, [sign * 0.14, 0.25, 0.96],
                                 air_foot_euler=[18.0, 0.0, 0.0], air_weight=clamp_u(lift / (2.2 * s)))
            else:
                # Deep planted vertical-jump coil: L slightly ahead ready to drive up, R anchored solidly to spring!
                u = smooth(span(t, T_CROUCH_LOAD, T_VAULT))
                solve_leg_ik(joints, "L", f, [hip_x + 1.4 * s, ankle_h, lerp(0.8 * s, 1.4 * s, u)], [0.18, 0.28, 0.94])
                solve_leg_ik(joints, "R", f, [-(hip_x + 1.4 * s), ankle_h, lerp(-1.2 * s, -1.6 * s, u)], [-0.18, 0.28, 0.94])

        # ---- Phase C: EXAGGERATED HIGH MOUNT JUMP -> Uncrossed Riding Straddle -> Mid-air Riding Pose! ----
        elif t < T_DISS_END + 0.04:
            if t < T_MOUNT:
                u = span(t, T_VAULT, T_MOUNT)
                w_sad = 5.5 * max(0.85, s)
                y_sad = rig["hip_y"] - 4.4 * s
                z_sad = -2.0 * s

                # 3-stage athletic high-jump leg choreography (100% UNCROSSED: L always +X, R always -X!):
                # Stage 1 (0.00..0.34): Explosive takeoff — Left knee drives HIGH upward/forward, Right push leg extends FULLY straight behind!
                # Stage 2 (0.34..0.72): High soaring apex — Left leg sweeps wide & high over lion's back, Right draws into wide airborne straddle!
                # Stage 3 (0.72..1.00): Decisive drop onto lion's saddle!
                l_start  = [hip_x + 1.4 * s, ankle_h, 1.4 * s]
                l_launch = [hip_x + 2.8 * s, rig["hip_y"] - 3.0 * s, 2.8 * s]   # Explosive high driving knee!
                l_apex   = [w_sad + 1.6 * s, rig["hip_y"] - 2.6 * s, 0.4 * s]   # Clears high & wide over lion's back!
                l_end    = [w_sad,           y_sad,                  z_sad]

                r_start  = [-(hip_x + 1.4 * s), ankle_h, -1.6 * s]
                r_launch = [-(hip_x + 1.4 * s), rig["hip_y"] - 8.2 * s, -3.2 * s]  # Powerful straight push-off leg!
                r_apex   = [-(w_sad + 0.8 * s), rig["hip_y"] - 3.6 * s, -1.6 * s]
                r_end    = [-w_sad,             y_sad,                   z_sad]

                if u < 0.32:
                    lu = smooth(u / 0.32)
                    l_loc = lerp3(l_start, l_launch, lu)
                    r_loc = lerp3(r_start, r_launch, lu)
                    pl = [lerp(0.18, 0.36, lu), lerp(0.28, 0.44, lu), lerp(0.94, 0.82, lu)]
                    pr = [-lerp(0.18, 0.24, lu), lerp(0.28, 0.16, lu), lerp(0.94, 0.95, lu)]
                    r_foot_deg = lerp(12.0, 38.0, lu)  # Pointed toe on explosive launch!
                    aw = smooth(span(u, 0.0, 0.16))
                elif u < 0.72:
                    lu = smooth((u - 0.32) / 0.40)
                    l_loc = lerp3(l_launch, l_apex, lu)
                    r_loc = lerp3(r_launch, r_apex, lu)
                    pl = [lerp(0.36, 0.64, lu), lerp(0.44, 0.36, lu), lerp(0.82, 0.68, lu)]
                    pr = [-lerp(0.24, 0.56, lu), lerp(0.16, 0.30, lu), lerp(0.95, 0.76, lu)]
                    r_foot_deg = lerp(38.0, 24.0, lu)
                    aw = 1.0
                else:
                    lu = smooth((u - 0.72) / 0.28)
                    l_loc = lerp3(l_apex, l_end, lu)
                    r_loc = lerp3(r_apex, r_end, lu)
                    pl = [lerp(0.64, 0.62, lu), lerp(0.36, 0.28, lu), lerp(0.68, 0.72, lu)]
                    pr = [-lerp(0.56, 0.62, lu), lerp(0.30, 0.28, lu), lerp(0.76, 0.72, lu)]
                    r_foot_deg = lerp(24.0, 20.0, lu)
                    aw = 1.0

                solve_leg_ik(joints, "L", f, l_loc, pl, air_foot_euler=[26.0, -10.0, 0.0], air_weight=aw)
                solve_leg_ik(joints, "R", f, r_loc, pr, air_foot_euler=[r_foot_deg, 10.0, 0.0], air_weight=aw)
            else:
                w_out = 5.5 * max(0.85, s)
                y_loc = rig["hip_y"] - 4.4 * s
                z_b = -2.0 * s
                if T_GALLOP <= t <= T_COLLIDE:
                    kin = lion_at(t)["kin"]
                    y_loc += 0.65 * math.sin(kin["gphase"] * 2.0 * math.pi) * kin["gw"]
                    z_b += 0.55 * math.cos(kin["gphase"] * 2.0 * math.pi) * kin["gw"]
                for side, sign in (("L", 1.0), ("R", -1.0)):
                    solve_leg_ik(joints, side, f, [sign * w_out, y_loc, z_b], [sign * 0.62, 0.28, 0.72],
                                 air_foot_euler=[20.0, -sign * 10.0, 0.0], air_weight=1.0)

        # ---- Phase D: Staggered athletic descent & weighty landing right beside the ball! ----
        elif t < T_PLAYER_LAND + 0.06:
            for side, sign, z_off, t_touch in (("L", 1.0, -2.2, T_PLAYER_LAND + 0.06), ("R", -1.0, 2.6, T_PLAYER_LAND)):
                u = smooth(span(t, T_DISS_END + 0.04, t_touch))
                ride_loc = [sign * 5.5 * max(0.85, s), rig["hip_y"] - 4.4 * s, -2.0 * s]
                land_loc = [sign * (hip_x + 1.5 * s), ankle_h, z_off * s]
                target_loc = lerp3(ride_loc, land_loc, u)
                pole = [sign * lerp(0.62, 0.18, u), lerp(0.28, 0.34, u), lerp(0.72, 0.92, u)]
                solve_leg_ik(joints, side, f, target_loc, pole,
                             air_foot_euler=[lerp(20.0, 4.0, u), 0.0, 0.0], air_weight=1.0 - u)
        else:
            for side, sign, z_off in (("L", 1.0, -2.2), ("R", -1.0, 2.6)):
                world_foot = [rp[0] + sign * (hip_x + 1.5 * s), ankle_h, rp[2] + z_off * s]
                solve_leg_ik(joints, side, f, to_local(world_foot), [sign * 0.18, 0.34, 0.92])

    for f in range(FRAMES):
        t = f / KF
        rp = joints["root"]["t"][f]
        bp = ball_path(t)
        g_ball = [bp[0], bp[1], max(bp[2], rp[2] + 8.0)]
        g_sad = lion_at(t)["saddle"]
        g_ahead = [0.0, 14.0, DEFENDER_Z + 140.0]
        g_hero = [LAND_BALL_X + 4.0, 12.0, LAND_BALL_Z + 45.0]
        if t < T_LION_LAND:
            gaze = g_ball
        elif t < T_MOUNT:
            gaze = lerp3(g_ball, g_sad, smooth(span(t, T_LION_LAND, T_LION_LAND + 0.22)))
        elif t < T_DISSIPATE:
            gaze = lerp3(g_sad, g_ahead, smooth(span(t, T_MOUNT, T_MOUNT + 0.22)))
        elif t < T_PLAYER_LAND + 0.26:
            gaze = lerp3(g_ahead, [bp[0], bp[1] + 2.0, max(bp[2], rp[2] + 8.0)],
                         smooth(span(t, T_DISSIPATE, T_DISSIPATE + 0.24)))
        else:
            gaze = lerp3([bp[0], bp[1] + 2.0, max(bp[2], rp[2] + 8.0)], g_hero,
                         smooth(span(t, T_PLAYER_LAND + 0.26, T_PLAYER_LAND + 0.52)))
        joints["head"]["r"][f] = safe_look_at(joints, f, gaze)

    animate_cape_and_hair(joints, body_nodes, is_attacker=True)
    return [joints[n["name"]] for n in body_nodes]


# ---------------------------------------------------------------- defender player (L2: Opposition — brutal smash!)

DEFENDER_KEYS = [
    (0.00,             {"waist": [12, 0, 0],    "chest": [6, 0, 0],    **arms((54, 16, 46), (54, 16, 46))}),
    (T_COLLIDE - 0.64, {"waist": [18, 0, 0],    "chest": [8, 0, 0],    **arms((48, 24, 58), (48, 24, 58))}),
    (T_COLLIDE - 0.12, {"waist": [32, -12, 0],  "chest": [16, 10, 0],  **arms((28, 52, 74), (28, 52, 74))}),
    (T_COLLIDE + 0.04, {"waist": [-36, 22, -18],"chest": [-20, 14, -10],**arms((14, -36, 30), (14, 48, 28))}),
    (T_LEAP_GO + 0.14, {"waist": [-38, -20, 18],"chest": [-18, -14, 10],**arms((12, 42, 46), (14, -34, 40))}),
    (T_LEAP_GO + 0.38, {"waist": [-26, 18, -14],"chest": [-12, 10, -8], **arms((16, -30, 54), (16, 42, 48))}),
    (T_DF_LAND,        {"waist": [-14, 8, 8],   "chest": [-8, -6, 6],   **arms((20, 34, 44), (22, -26, 48))}),
    (T_DF_LAND + 0.24, {"waist": [-10, 4, 4],   "chest": [-6, 0, 2],    **arms((24, 24, 38), (24, -22, 42))}),
    (T_END,            {"waist": [-8, 2, 2],    "chest": [-4, 0, 0],    **arms((26, 20, 34), (26, -18, 38))}),
]


def defender_world_pos(t):
    """Shared brutal forward-and-sideways smash trajectory for the opposition defender & electrocution VFX."""
    if t < T_COLLIDE:
        return [DEFENDER_X0, 0.0, DEFENDER_Z]
    if t < T_LEAP_GO:
        hu = span(t, T_COLLIDE, T_LEAP_GO)
        zap = 1.10 * math.sin(t * 120.0)
        return [
            lerp(DEFENDER_X0, -5.5, ease_out(hu, 1.3)) + zap,
            2.4 * ease_out(hu, 1.3),
            lerp(DEFENDER_Z, DEFENDER_Z + 4.5, ease_out(hu, 1.3)),
        ]
    if t < T_DF_LAND:
        u = span(t, T_LEAP_GO, T_DF_LAND)
        x = lerp(-5.5, -38.0, ease_out(u, 1.25))
        z = lerp(DEFENDER_Z + 4.5, DEFENDER_Z + 32.0, ease_out(u, 1.25))
        y = lerp(2.4, 2.2, u) + 19.5 * 4.0 * u * (1.0 - u)
        zap = 1.25 * math.sin(t * 115.0) * (1.0 - 0.30 * u)
        return [x + zap, y, z]
    su = ease_out(span(t, T_DF_LAND, T_DF_LAND + 0.52), 2.1)
    x = lerp(-38.0, -52.0, su)
    z = lerp(DEFENDER_Z + 32.0, DEFENDER_Z + 42.0, su)
    dt_l = t - T_DF_LAND
    if dt_l < 0.22:
        bu = dt_l / 0.22
        bounce = 5.8 * 4.0 * bu * (1.0 - bu)
    elif dt_l < 0.36:
        bu = (dt_l - 0.22) / 0.14
        bounce = 1.8 * 4.0 * bu * (1.0 - bu)
    else:
        bounce = 0.0
    return [x, 2.2 + bounce, z]


def defender_track(body_nodes):
    joints = init_player_joints(body_nodes)
    rig = body_rig(body_nodes)
    s, ankle_h, hip_x = rig["scale"], rig["ankle_h"], rig["hip"]

    apply_pose_keys(joints, DEFENDER_KEYS)

    for f in range(FRAMES):
        t = f / KF
        joints["root"]["t"][f] = defender_world_pos(t)
        if t < T_COLLIDE:
            brace = smooth(span(t, T_COLLIDE - 0.59, T_COLLIDE - 0.10))
            joints["root"]["r"][f] = kit.yaw(180.0 - 10.0 * brace)
            joints["waist"]["t"][f][1] = rig["waist_y"] - (1.0 + 2.6 * brace) * s
        elif t < T_LEAP_GO:
            hu = smooth(span(t, T_COLLIDE, T_LEAP_GO))
            joints["root"]["r"][f] = author.euler([-26.0 * hu, 170.0 + 28.0 * hu, 16.0 * hu])
            joints["waist"]["t"][f][1] = rig["waist_y"] - lerp(3.6, 1.4, hu) * s
        elif t < T_DF_LAND:
            u = span(t, T_LEAP_GO, T_DF_LAND)
            yaw_deg = 198.0 + 352.0 * ease_out(u, 1.18)
            pitch_deg = lerp(-26.0, -78.0, smooth(u)) - 22.0 * math.sin(math.pi * u)
            roll_deg = lerp(16.0, 6.0, smooth(u)) + 44.0 * math.sin(math.pi * u * 1.15)
            joints["root"]["r"][f] = author.euler([pitch_deg, yaw_deg, roll_deg])
            joints["waist"]["t"][f][1] = rig["waist_y"] - lerp(1.4, 0.8, smooth(u)) * s
        else:
            su = smooth(span(t, T_DF_LAND, T_DF_LAND + 0.36))
            yaw_deg = 550.0 + 26.0 * ease_out(span(t, T_DF_LAND, T_DF_LAND + 0.48), 1.8)
            pitch_deg = lerp(-78.0, -82.0, su) + 12.0 * pulse(t, T_DF_LAND + 0.11, 0.08, 0.11)
            roll_deg = lerp(6.0, 0.0, su)
            joints["root"]["r"][f] = author.euler([pitch_deg, yaw_deg, roll_deg])
            joints["waist"]["t"][f][1] = rig["waist_y"] - (0.8 * s)

        if t < T_COLLIDE:
            brace = smooth(span(t, T_COLLIDE - 0.59, T_COLLIDE - 0.10))
            l_loc = [hip_x + 1.5 * s + 1.0 * brace, ankle_h, -1.8 * s]
            r_loc = [-(hip_x + 1.5 * s + 1.0 * brace), ankle_h, 2.4 * s]
            solve_leg_ik(joints, "L", f, l_loc, [0.16, 0.28, 0.94])
            solve_leg_ik(joints, "R", f, r_loc, [-0.16, 0.28, 0.94])
        elif t < T_DF_LAND:
            u = span(t, T_COLLIDE, T_DF_LAND)
            flail = math.sin(u * 3.5 * math.pi)
            start_l = [hip_x + 2.5 * s, ankle_h, -1.8 * s]
            start_r = [-(hip_x + 2.5 * s), ankle_h, 2.4 * s]
            air_l = [hip_x + 2.4 * s, rig["hip_y"] - (5.4 + 1.5 * flail) * s, (2.8 + 1.8 * flail) * s]
            air_r = [-(hip_x + 2.4 * s), rig["hip_y"] - (5.6 - 1.5 * flail) * s, (-2.0 - 1.6 * flail) * s]
            end_l = [hip_x + 2.0 * s, ankle_h + 1.2 * s, 2.2 * s]
            end_r = [-(hip_x + 2.2 * s), ankle_h + 1.6 * s, 1.4 * s]
            w_in = smooth(span(u, 0.0, 0.18))
            w_out = smooth(span(u, 0.78, 1.0))
            l_loc = lerp3(lerp3(start_l, air_l, w_in), end_l, w_out)
            r_loc = lerp3(lerp3(start_r, air_r, w_in), end_r, w_out)
            solve_leg_ik(joints, "L", f, l_loc, [0.24, 0.38, 0.89], air_foot_euler=[28.0, 0.0, 0.0], air_weight=w_in)
            solve_leg_ik(joints, "R", f, r_loc, [-0.24, 0.36, 0.90], air_foot_euler=[24.0, 0.0, 0.0], air_weight=w_in)
        else:
            su = smooth(span(t, T_DF_LAND, T_DF_LAND + 0.36))
            twitch = 0.6 * math.sin(t * 24.0) * (1.0 - su)
            l_loc = [hip_x + 2.0 * s, ankle_h + (1.2 - 0.5 * su + twitch) * s, (2.2 - 0.6 * su) * s]
            r_loc = [-(hip_x + 2.2 * s), ankle_h + (1.6 - 0.7 * su - twitch) * s, (1.4 - 0.4 * su) * s]
            solve_leg_ik(joints, "L", f, l_loc, [0.24, 0.34, 0.91], air_foot_euler=[22.0, 0.0, 0.0], air_weight=1.0)
            solve_leg_ik(joints, "R", f, r_loc, [-0.24, 0.34, 0.91], air_foot_euler=[18.0, 0.0, 0.0], air_weight=1.0)

    animate_cape_and_hair(joints, body_nodes, is_attacker=False)
    return [joints[n["name"]] for n in body_nodes]


def player_nsbca(body_nodes):
    t_at = attacker_track(body_nodes)
    t_df = defender_track(body_nodes)
    return author.build_nsbca("pcm", 2 * FRAMES,
                              [{"t": a["t"] + d["t"], "r": a["r"] + d["r"]}
                               for a, d in zip(t_at, t_df)])


# ---------------------------------------------------------------- cinematography (crisp kick, focused grab, soaring mount!)

def camera_at(cut_nn, t):
    b = ball_path(t)
    lk = lion_at(t)
    a, c_end = CUT_MAP[cut_nn]
    u = span(t, a, c_end)

    # Cut 00: Crisp low side-3/4 shot framing full soccer backswing, clean boot-to-ball strike & straight follow-through!
    if cut_nn == "00":
        j = kit.shake(t * KF, T_KICK * KF, 1.3, decay=2.8, length=8)
        tilt = smooth(span(t, T_KICK + 0.14, c_end))
        eye = [lerp(-33.5, -34.0, tilt) + j[0], lerp(8.8, 12.2, tilt) + j[1], lerp(13.0, 26.0, tilt) + j[2]]
        look = [0.0, lerp(10.8, min(60.0, b[1] * 0.88), tilt), lerp(2.2, b[2], tilt)]
        return eye, look

    # Cut 01: SHOWPIECE HERO CLOSE-UP ON THE LION'S JAWS CLAMPING THE BALL -> pulls out into heavy electric dive!
    if cut_nn == "01":
        # Sharp tight impact punch right at T_GRAB (fast decay so the clamped jaws stay crystal-clear!)
        j = add3(kit.shake(t * KF, T_GRAB * KF, 1.8, decay=2.2, length=7),
                 kit.shake(t * KF, T_LION_LAND * KF, 2.6, decay=3.2, length=11))
        if t < T_GRAB:
            # Opens framing hanging ball + sky thunder behind, then PUSHES IN TIGHT onto the open jaws swallowing the ball!
            su = ease_in(span(t, a, T_GRAB), 1.35)
            eye = [
                lerp(24.5, 18.0, su) + j[0],
                lerp(BALL_GRAB_PT[1] - 3.5, BALL_GRAB_PT[1] - 1.5, su) + j[1],
                lerp(BALL_GRAB_PT[2] + 16.5, BALL_GRAB_PT[2] + 10.5, su) + j[2],
            ]
            look = [
                lerp(-1.5, BALL_GRAB_PT[0], su),
                lerp(BALL_GRAB_PT[1] + 0.4, BALL_GRAB_PT[1] + 0.5, su),
                lerp(BALL_GRAB_PT[2] - 4.0, BALL_GRAB_PT[2] - 1.6, su),
            ]
            return eye, look
        if t < T_BITE_HOLD:
            # HERO BITE CLOSE-UP HOLD: tight 3/4 side-front orbit locked dead-center on the jaws clamped around the ball!
            bu = smooth(span(t, T_GRAB, T_BITE_HOLD))
            mp = lk["mouth"]
            eye = [
                mp[0] + lerp(18.0, 21.5, bu) + j[0],
                mp[1] + lerp(-1.5, -0.4, bu) + j[1],
                mp[2] + lerp(10.5, 7.2, bu) + j[2],
            ]
            look = [mp[0], mp[1] + 0.5, mp[2] - 1.6]
            return eye, look
        # Pull smoothly back as lion dives heavily & slams into a coiled crouch on the pitch!
        du = smooth(span(t, T_BITE_HOLD, c_end))
        lp = lk["kin"]["pos"]
        mp_end = [BALL_GRAB_PT[0], BALL_GRAB_PT[1] - 0.6, BALL_GRAB_PT[2] + 3.0]
        eye = [lerp(mp_end[0] + 21.5, 58.0, ease_out(du, 1.25)) + j[0],
               lerp(mp_end[1] - 0.4, 17.0, ease_out(du, 1.35)) + j[1],
               lerp(mp_end[2] + 7.2, LION_CROUCH_Z + 44.0, du) + j[2]]
        look = [0.0, lerp(mp_end[1] + 0.5, lp[1] + 1.5, ease_out(du, 1.15)),
                lerp(mp_end[2] - 1.6, lp[2] + 11.5, ease_out(du, 1.15))]
        return eye, look

    # Cut 02: INTIMATE PLAYER-FOCUSED HIGH-JUMP MOUNT CAMERA!
    # Drops low on launch coil, surges UPWARD WITH Kidou to frame his huge jump apex cleanly, then slams into saddle!
    if cut_nn == "02":
        j = add3(kit.shake(t * KF, T_VAULT * KF, 1.2, decay=2.6, length=6),
                 add3(kit.shake(t * KF, T_MOUNT * KF, 2.2, decay=3.0, length=9),
                      kit.shake(t * KF, T_GALLOP * KF, 1.8, decay=3.0, length=8)))
        kp = attacker_root_pos(t, {"scale": 1.0, "hip_y": 10.6})
        lp = lk["kin"]["pos"]
        if t < T_VAULT:
            # Close low dramatic shot on Kidou sprinting in & coiling deep beside lion's flank!
            cu = smooth(span(t, a, T_VAULT))
            eye = [
                kp[0] + lerp(-22.0, -25.0, cu) + j[0],
                kp[1] + lerp(11.0, 7.8, cu) + j[1],
                kp[2] + lerp(-12.0, -9.5, cu) + j[2],
            ]
            look = [
                lerp(kp[0] + 3.0, kp[0] + 4.5, cu),
                kp[1] + lerp(10.5, 10.0, cu),
                lerp(kp[2] + 6.0, kp[2] + 6.5, cu),
            ]
            return eye, look
        if t < T_MOUNT:
            # Tracks Kidou soaring HIGH above the lion's back! Steps cleanly back on launch so his whole body & jump burst stay framed!
            ju = span(t, T_VAULT, T_MOUNT)
            apex_bell = math.sin(math.pi * ju)
            pull = ease_out(ju, 1.7)
            eye = [
                kp[0] + lerp(-25.0, -34.0, pull) - 5.5 * apex_bell + j[0],
                kp[1] + lerp(8.5, 16.5, smooth(ju)) - 1.5 * apex_bell + j[1],
                kp[2] + lerp(-9.5, -5.0, smooth(ju)) + j[2],
            ]
            look = [
                lerp(kp[0] + 4.0, lp[0] + 1.0, smooth(ju)),
                kp[1] + lerp(11.8, 12.2, smooth(ju)) - 1.0 * apex_bell,
                lerp(kp[2] + 6.0, lp[2] + 4.0, smooth(ju)),
            ]
            return eye, look
        # After slamming solidly into saddle: hero swing framing BOTH Kidou & roaring lion igniting forward!
        su = smooth(span(t, T_MOUNT, c_end))
        eye = [lerp(-34.0, -48.0, su) + j[0], lerp(kp[1] + 16.5, 26.5, su) + j[1],
               lerp(kp[2] - 5.0, lp[2] + 28.0, su) + j[2]]
        look = [lp[0], lerp(kp[1] + 12.2, lp[1] + 9.0, su), lerp(lp[2] + 4.0, lp[2] + 6.5, su)]
        return eye, look

    # Cut 03: Low blazing front-side gallop tracking camera hugging the asphalt with heavy paw-thump shock!
    if cut_nn == "03":
        lp = lk["kin"]["pos"]
        g_thump = max(pulse(t, strike, .022, .10)
                      for code in ("fr", "bl") for strike, _, _ in CONTACTS[code][1:])
        thump_y = -g_thump * 2.2
        side_x = lerp(42.0, 36.0, smooth(u)) + g_thump * 0.9
        eye_y = lerp(9.5, 11.4, smooth(u)) + thump_y
        eye_z = lp[2] + lerp(48.0, 41.0, smooth(u))
        eye = [side_x, eye_y, eye_z]
        look = [lp[0], lp[1] + 4.2, lp[2] + 9.0]
        return eye, look

    # Cut 04: Low hero impact framing bracing defender -> DEAD-CENTER RAM -> defender hurled across foreground while lion leaps!
    if cut_nn == "04":
        j = add3(kit.shake(t * KF, T_COLLIDE * KF, 5.4, decay=3.1, length=16),
                 kit.shake(t * KF, T_DF_LAND * KF, 2.2, decay=3.0, length=8))
        lp = lk["kin"]["pos"]
        if t < T_LEAP_GO + 0.04:
            cu = span(t, a, T_LEAP_GO + 0.04)
            eye = [lerp(-25.0, -40.0, smooth(cu)) + j[0], lerp(9.5, 13.5, smooth(cu)) + j[1],
                   lerp(DEFENDER_Z + 44.0, DEFENDER_Z + 56.0, smooth(cu)) + j[2]]
            look = [lerp(0.0, -5.0, smooth(cu)), lerp(12.5, 17.5, smooth(cu)), lerp(DEFENDER_Z - 12.0, DEFENDER_Z + 6.0, smooth(cu))]
            return eye, look
        lu = ease_out(span(t, T_LEAP_GO + 0.04, c_end), 1.95)
        eye = [lerp(-40.0, -104.0, lu) + j[0], lerp(13.5, 26.0, lu) + j[1], lerp(DEFENDER_Z + 56.0, lp[2] + 68.0, lu) + j[2]]
        look = [lerp(-5.0, -8.0, smooth(span(lu, 0.0, 0.55))), lerp(17.5, lp[1] * 0.68 + 4.5, lu), lerp(DEFENDER_Z + 6.0, lp[2] + 5.0, lu)]
        look[0] = lerp(look[0], -1.0, smooth(span(lu, 0.72, 1.0)))
        return eye, look

    # Cut 05: Mid-air electric dissipation (player in riding pose!) -> weighty staggered landing -> hero focus on Kidou & ball!
    j = add3(kit.shake(t * KF, T_DISSIPATE * KF, 2.5, decay=3.2, length=11),
             kit.shake(t * KF, T_PLAYER_LAND * KF, 1.8, decay=2.8, length=9))
    kp = attacker_root_pos(t, {"scale": 1.0, "hip_y": 10.6})
    if t < T_PLAYER_LAND:
        du = smooth(span(t, a, T_PLAYER_LAND))
        eye = [lerp(-54.0, -37.0, du) + j[0], lerp(33.0, 14.5, ease_out(du, 1.25)) + j[1],
               lerp(kp[2] + 44.0, LAND_PLAYER_Z + 40.0, du) + j[2]]
        look = [lerp(0.0, 1.2, du), lerp(kp[1] + 20.0, 12.0, du), lerp(kp[2] + 3.0, LAND_PLAYER_Z + 3.0, du)]
        return eye, look
    fu = ease_out(span(t, T_PLAYER_LAND, c_end), 1.6)
    eye = [lerp(-37.0, -23.0, fu) + j[0], lerp(14.5, 10.8, fu) + j[1], lerp(LAND_PLAYER_Z + 40.0, LAND_PLAYER_Z + 35.0, fu) + j[2]]
    look = [lerp(1.2, 1.2, fu), lerp(12.0, 10.0, fu), lerp(LAND_PLAYER_Z + 3.0, LAND_PLAYER_Z + 4.8, fu)]
    return eye, look


def camera_roll(cut_nn, t):
    if cut_nn == "01":
        return -9.5 * pulse(t, T_GRAB + 0.06, 0.16, 0.44)
    if cut_nn == "02":
        return 6.5 * pulse(t, T_MOUNT_APEX, 0.24, 0.28)
    if cut_nn == "03":
        return lerp(4.0, 9.5, smooth(span(t, CUT_MAP["03"][0], CUT_MAP["03"][1])))
    if cut_nn == "04":
        return -13.5 * pulse(t, T_COLLIDE + 0.10, 0.12, 0.65)
    if cut_nn == "05":
        return 5.5 * pulse(t, T_DISSIPATE + 0.08, 0.08, 0.40)
    return 0.0


def primary_eye(f):
    t = f / KF
    for nn, start, end in CUTS:
        if start <= f < end:
            return camera_at(nn, t)[0]
    return camera_at(CUTS[-1][0], t)[0]


# ---------------------------------------------------------------- 3D mesh builders (Sculpted Regal Spirit Lion + Directional VFX)

_WHITE = (1.0, 1.0, 1.0)
_RECT = ((0, 0), (0, 1), (1, 1), (1, 0))


def _panel(points, uv, tint=_WHITE):
    return [(point, texel, tint) for point, texel in zip(points, uv, strict=True)]


def _mirror(half):
    mirrored = []
    for poly in half:
        winding = [poly[0], *poly[:0:-1]]
        mirrored.append([((-x, y, z), uv, rgb) for (x, y, z), uv, rgb in winding])
    return half + mirrored


def _coat_mesh(sections, vertical=False, ruff=False):
    """Half profiles run from spine to belly, or from toe to heel on a limb."""
    profile = ((0, 1), (.77, .86), (1, .5), (.71, .13), (0, 0))
    if vertical:
        profile = ((0, 1), (1, .79), (.87, .2), (0, 0))
    rows = []
    for station, width, low, high, u in sections:
        row = []
        for lateral, height in profile:
            x = width * lateral
            d = lerp(low, high, height)
            pos = (x, station, d) if vertical else (x, d, station)
            uv = (height, u) if vertical else (u, .88*(1-height))
            if ruff:
                uv = (u, .06 + .55*abs(2*height-1))
            row.append((pos, uv, _WHITE))
        rows.append(row)
    half = []
    for a, b in zip(rows, rows[1:]):
        for i in range(len(profile)-1):
            half.append([a[i], b[i], b[i+1], a[i+1]])
    for row, reverse in ((rows[0], False), (rows[-1], True)):
        cap = row[::-1] if reverse else row
        half.append(cap[:4])
        if len(cap) == 5:
            half.append([cap[0], cap[3], cap[4]])
    return _mirror(half)


def build_lion_torso_chest():
    return _coat_mesh([
        (-6.2, 3.1, -2.0, 4.2, .03), (-3.2, 3.65, -2.9, 4.7, .20),
        (1.5, 4.85, -5.0, 5.5, .45), (6.3, 5.6, -6.7, 6.0, .72),
        (9.4, 4.7, -5.9, 5.4, .90), (11.4, 3.0, -3.9, 4.6, .99),
    ])


def build_lion_torso_hip():
    return _coat_mesh([
        (-10.8, 2.3, -1.5, 3.3, .01), (-8.6, 4.6, -4.1, 5.2, .15),
        (-5.1, 5.0, -4.7, 5.65, .38), (-1.2, 3.95, -3.0, 4.9, .69),
        (2.1, 3.42, -2.25, 4.65, .88), (5.2, 2.96, -2.2, 4.25, .99),
    ])


def build_lion_neck():
    return _coat_mesh([
        (-1.6, 4.4, -5.4, 4.0, .06), (2.8, 4.8, -5.1, 5.0, .55),
        (6.4, 3.45, -2.7, 4.8, .98),
    ])


def _spike(base, tip, uv, tip_uv, tint=_WHITE):
    """Wind a closed pyramid from its base and ridge direction."""
    centre = [sum(axis)/len(base) for axis in zip(*base)]
    normal = kit.cross(sub3(base[1], base[0]), sub3(base[2], base[0]))
    if kit.dot(normal, sub3(tip, centre)) < 0:
        base, uv = base[::-1], uv[::-1]
    ring = _panel(base, uv, tint)
    return [ring[::-1]] + [[ring[i-1], v, (tip, tip_uv, _WHITE)] for i, v in enumerate(ring)]


def _lock(root, tip, width, depth):
    x, y, z = root
    side = kit.unit([-y, x, 0])
    across = scale3(side, width)
    ridge = scale3(kit.unit(kit.cross(side, sub3(tip, root))), depth)
    base = [sub3(root, across), add3(root, ridge), add3(root, across), sub3(root, ridge)]
    return _spike([tuple(p) for p in base], tip, [(0, .15), (.5, 0), (1, .15), (.5, .1)], (.59, .99), (1, .88, .78))


def build_lion_mane_core():
    core = _coat_mesh([
        (-5.2, 4.9, -6.3, 4.7, .06), (-1.0, 7.3, -8.1, 6.9, .48),
        (2.4, 6.6, -6.8, 6.5, .81), (4.65, 4.4, -4.5, 5.2, .98),
    ], ruff=True)
    locks = []
    for root, tip, width, depth in (
        ((1.6, 5.2, 2.4), (3.1, 9.0, -4.7), 2.35, 2.0),
        ((4.6, 4.1, 1.7), (7.9, 7.1, -5.5), 2.4, 2.25),
        ((5.9, 1.8, 2.3), (9.4, 4.0, -6.9), 2.55, 2.1),
        ((5.8, -.8, 2.9), (10.3, -.6, -4.9), 2.45, 1.95),
        ((5.4, -3.4, 1.8), (9.1, -5.7, -5.8), 2.55, 2.2),
        ((3.6, -5.1, 1.9), (6.55, -9.2, -4.0), 2.6, 2.05),
        ((1.45, -5.9, 2.1), (2.15, -11.2, -2.7), 2.15, 2.45),
        ((4.0, .5, 4.2), (8.35, 1.7, 1.35), 1.8, 1.5),
        ((4.1, -1.55, 4.05), (7.4, -4.25, .75), 2.1, 1.4),
    ):
        locks += _lock(root, tip, width, depth)
    crest = _lock((0, 5.6, 3.8), (0, 8.6, -1.6), 2.5, 1.7)
    bib = _lock((0, -5.15, 3.15), (0, -10.05, .75), 2.75, 1.7)
    return core + _mirror(locks) + crest + bib


def _fin(root, tip, across):
    return _panel([tuple(sub3(root, across)), tuple(sub3(tip, across)),
                   tuple(add3(tip, across)), tuple(add3(root, across))], _RECT)


def build_lion_mane():
    half = []
    for root, tip, across in (
        ((1.1, 5.0, 1.6), (2.3, 10.3, -7.0), (2.8, -.3, 0)),
        ((3.8, 4.3, .7), (6.8, 9.2, -8.7), (2.4, -1.3, 0)),
        ((5.2, 2.8, .9), (10.0, 6.1, -7.8), (1.5, -2.4, 0)),
        ((5.8, .9, .8), (11.2, 2.3, -9.5), (.6, -3, 0)),
        ((5.8, -1.2, 1.1), (11.6, -2.2, -7.3), (-.4, -2.7, 0)),
        ((4.8, -3.2, .6), (9.6, -7.9, -8.4), (-2, -2.2, 0)),
        ((3.0, -5.1, .1), (6.2, -11.4, -5.1), (-2.6, -1, 0)),
        ((1.2, -5.4, .7), (1.1, -12.3, -3.0), (-2.2, 0, 0)),
        ((4.2, .1, 3.3), (9.4, 3.0, -.4), (.4, 1.75, .1)),
        ((4.0, -.9, 3.5), (8.6, -3.65, .2), (.5, -1.75, .4)),
        ((3.1, -2.7, 2.8), (6.7, -7.0, .1), (1.7, .7, 0)),
        ((5.4, -2.0, -2.6), (8.4, -.3, -11.6), (.3, 2.1, 0)),
    ):
        half.append(_fin(root, tip, across))
    return _mirror(half)


def _tex(x, y):
    return ((x+.5)/64, (y+.5)/64)


def _ink(index):
    return _tex(index*2+.5, 60)


def _painted(points, colour):
    if isinstance(colour, int):
        return _panel(points, [_ink(colour)] * len(points))
    x0, y0, x1, y1 = colour
    return _panel(points, [_tex(x0, y0), _tex(x1, y0), _tex(x1, y1), _tex(x0, y1)])


def _skull(rows, paints, rear, front):
    half = []
    for a, b, colours in zip(rows[:-1], rows[1:], paints, strict=True):
        for i, colour in enumerate(colours):
            half.append(_painted([a[i], b[i], b[i+1], a[i+1]], colour))
    for row, colours, flip in ((rows[0], rear, False), (rows[-1], front, True)):
        for i, colour in enumerate(colours, 1):
            points = [row[0], row[i], row[i+1]]
            half.append(_painted(points[::-1] if flip else points, colour))
    return half


def _fang(x, y, z, length, spread):
    base = [(x-spread, y, z), (x, y, z+.65), (x+spread, y, z), (x, y, z-.7)]
    return _spike(base, (x-.05, y+length, z-.36), [_ink(c) for c in (30, 31, 31, 20)], _ink(31))


def _ear():
    outline = [(2.55, 4.5, 2.6), (3.55, 3.6, 2.6), (5.5, 4.5, 2.1),
               (5.85, 5.95, 1.85), (5.25, 6.95, 1.8), (4.0, 7.05, 1.9), (2.95, 6.1, 2.2)]
    rim = [(p, _tex(32 + (p[0]-2.55)*4.5, 32 + (7.05-p[1])*4.3), _WHITE) for p in outline]
    half = []
    for i, v in enumerate(rim):
        half.append([rim[i-1], v, ((4.25, 5.5, 2.23), _tex(40, 40), _WHITE)])
        half.append(_painted([v[0], rim[i-1][0], (4.7, 5.68, -.21)], 6))
    return half


def build_lion_head():
    skull = [
        [(0, 4, -2.8), (2.85, 3.8, -2.8), (3.9, 2.9, -2.8), (4.1, .2, -2.8),
         (3.3, -2.75, -2.8), (0, -3.4, -2.8)],
        [(0, 5.8, 2.0), (3.25, 5.1, 2.2), (4.65, 4.15, 2.95), (4.85, .1, 3.4),
         (3.65, -2.35, 3.2), (0, -2.45, 3.2)],
        [(0, 4.35, 5.8), (.75, 3.85, 6.15), (.98, 3.45, 6.36), (1.02, .18, 6.48),
         (.86, -.38, 6.25), (0, -.36, 6.25)],
    ]
    half = _skull(skull, [
        [10, (41, 0, 62, 8), (41, 8, 62, 22), (41, 22, 62, 31), 13],
        [10, (41, 1, 62, 12), (0, 0, 39, 31), (40, 19, 63, 31), 22],
    ], [7, 7, 6, 6], [10, 9, 8, 11])
    brow = [(4.5, 4.0, 3.02), (1.0, 3.32, 6.42), (1.1, 2.86, 6.58), (4.4, 3.56, 3.15)]
    half += _spike(brow, (2.8, 3.85, 5.72), [_ink(i) for i in (10, 11, 5, 6)], _ink(12))
    half += _ear()
    cheek = [(3.21, .04, 5.04), (3.88, .55, 3.83), (4.26, -1.54, 3.2), (3.22, -1.75, 4.48)]
    half += _spike(cheek, (5.77, -.88, 2.86), [_ink(i) for i in (14, 9, 6, 13)], _ink(15))

    pads = [
        [(0, 2.45, 4.65), (2.45, 1.3, 4.65), (3.3, .46, 4.65), (3.0, -1.12, 4.65),
         (2.2, -1.3, 4.65), (0, -.98, 4.65)],
        [(0, 2.18, 7.55), (1.74, 1.73, 7.55), (3.12, .95, 7.55), (3.33, -.64, 7.55),
         (2.39, -.89, 7.55), (0, .08, 7.55)],
        [(0, 1.8, 9.12), (1.65, 1.69, 9.16), (2.68, .98, 9.11), (2.84, -.49, 9.03),
         (1.88, -.76, 9.32), (0, -.28, 9.06)],
    ]
    half += _skull(pads, [
        [9, 8, (0, 32, 10, 54), 1, 23],
        [10, 14, (10, 32, 18, 54), 1, 25],
    ], [7, 13, 23, 23], [])
    a, b, c, d, e, f = pads[-1]
    half += [_painted([c, b, a, f], (13, 33, 31, 38)),
             _panel([d, c, f, e], [_tex(14, 52), _tex(14, 33), _tex(31, 49), _tex(23, 54)])]
    nose = [(0, 1.93, 9.56), (0, .26, 9.72), (1.58, .94, 9.65), (1.87, 1.8, 9.39)]
    half.append(_panel(nose, [_tex(63, 32), _tex(63, 47), _tex(49, 42), _tex(48, 32)]))
    back = [(0, 1.94, 8.3), (0, .31, 8.3), (1.47, 1.1, 8.3), (1.66, 1.73, 8.3)]
    half.append(_painted(back[::-1], 1))
    for i in range(1, 4):
        half.append(_painted([nose[i], back[i], back[(i+1)%4], nose[(i+1)%4]], (0, 1, 29)[i-1]))
    half += _fang(2.68, -.62, 8.05, -2.85, .49)
    half += _fang(2.8, -.89, 5.55, -1.25, .35)
    throat = [
        [(0, -1.1, 1.7), (2.47, -1.5, 1.7), (2.38, -3.2, 1.7), (0, -3.4, 1.7)],
        [(0, -1.48, 3.45), (2.54, -1.7, 3.45), (2.31, -3.05, 3.45), (0, -3.28, 3.45)],
    ]
    a, b, c, d = throat[0]
    e, f, g, h = throat[1]
    half += [_painted([a, e, f, b], 22), _painted([b, f, g, c], 24),
             _painted([c, g, h, d], 22), _painted([a, b, c, d], 22), _painted([h, g, f, e], 22)]
    return _mirror(half)


def build_lion_jaw():
    rows = [
        [(0, .65, 0), (1.8, .62, 0), (2.65, .35, 0), (2.8, -.68, 0), (1.9, -1.4, 0), (0, -1.58, 0)],
        [(0, -.18, 3.4), (1.55, 0, 3.4), (2.55, .22, 3.4), (2.86, -.65, 3.4),
         (2.05, -1.5, 3.4), (0, -1.68, 3.4)],
        [(0, -1.08, 5.95), (1.6, -.66, 5.95), (2.56, .08, 5.95), (2.77, -.89, 5.95),
         (1.96, -1.96, 5.95), (0, -2.11, 5.95)],
        [(0, -.47, 7.4), (1.38, -.18, 7.4), (2.31, .06, 7.4), (2.45, -.84, 7.4),
         (1.72, -1.59, 7.4), (0, -1.92, 7.4)],
    ]
    half = _skull(rows, [[22, 24, 1, 13, 14], [24, 25, 1, 14, 15], [26, 27, 1, 15, 15]],
                  [23, 23, 13, 13], [25, 1, 15, 15])
    for band, (y0, y1) in enumerate(((48, 50), (50, 53), (53, 55))):
        half[band*5] = _panel([rows[band][0], rows[band+1][0], rows[band+1][1], rows[band][1]],
                               [_tex(48, y0), _tex(48, y1), _tex(62, y1), _tex(62, y0)])
    half += _fang(2.47, -.33, 6.78, 2.03, .46)
    half += _fang(2.44, -.12, 4.42, .97, .32)
    return _mirror(half)


def build_lion_upper_leg(length=7.6, thick=2.6, is_front=True):
    if is_front:
        profile = [(2.3, .68, -1.9, 2.3), (-.7, 1, -3.1, 3.25),
                   (-length*.58, .82, -3.0, 1.58), (-length-.48, .56, -1.66, 1.24)]
    else:
        profile = [(2.35, .74, -2.56, 2.39), (-.85, 1, -3.52, 3.62),
                   (-length*.57, .87, -1.78, 3.4), (-length-.5, .53, -1.3, 1.83)]
    limb = _coat_mesh([(y, thick*w, rear, front, v)
                       for (y, w, rear, front), v in zip(profile, (.02, .24, .43, .67))], vertical=True)
    elbow = -length*.68
    base = [(-1.25, elbow, -1.5), (0, elbow+1.55, -1.65), (1.25, elbow, -1.5), (0, elbow-1.5, -.75)]
    tip = (0, elbow-.65, -4.9 if is_front else -3.9)
    return limb + _spike(base, tip, [(.1, .5), (.25, .29), (.48, .5), (.27, .65)], (.38, .85))


def build_lion_lower_leg(length=FOREARM, thick=1.60, is_front=True):
    back = -.48 if is_front else -.22
    return _coat_mesh([
        (.62, thick, -1.55, 1.56, .22),
        (-length*.47, thick*.8, back-1.36, back+1.34, .46),
        (-length-.55, thick*.72, -1.18, 1.18, .7),
    ], vertical=True)


def build_lion_hock():
    return _coat_mesh([
        (.66, 1.28, -1.57, 1.12, .42),
        (-METATARSUS-.5, 1.05, -1.02, 1.1, .72),
    ], vertical=True)


def build_lion_paw(is_front=True):
    width = 2.47 if is_front else 2.23
    sole = -PAW_HEIGHT
    foot = _coat_mesh([
        (.55, 1.22, -1.25, 1.25, .66),
        (sole+1.38, width, -1.54, 3.35, .765),
        (sole, width*.94, -1.29, 3.59, .846),
    ], vertical=True)
    for toe in (-1, 0, 1):
        x, z = toe*1.39, 3.16 - .55*abs(toe)
        base = [(x-.72, sole+.06, z), (x+.72, sole+.06, z), (x, sole+1.32, z+.28)]
        foot += _spike(base, (x*1.13, sole+.03, z+1.51), [(.06, .9), (.19, .9), (.12, .91)], (.125, .99))
    return foot


def build_lion_tail_base():
    return _coat_mesh([(-7.6, .62, -.62, .62, .02), (-3.4, .75, -.49, 1.01, .48),
                       (.6, 1.04, -1.04, 1.04, .98)])


def build_lion_tail_tip():
    tail = _coat_mesh([(-8.1, 1.48, -.85, 2.25, .9), (-6.1, 1.78, -1.7, 1.94, .52),
                       (-3.7, .59, -.77, .41, .2), (.4, .63, -.63, .63, .01)])
    tail += _lock((0, .69, -7.65), (0, 3.26, -10.4), 1.65, 1.53)
    tail += _mirror(_lock((.97, .22, -6.32), (2.42, .23, -9.82), 1.31, 1.13))
    tail += _lock((0, -.78, -6.9), (0, -1.3, -9.9), 1.1, .94)
    return tail


def square(size=1.0, rgb=(1.0, 1.0, 1.0)):
    h = size * 0.5
    return [[((-h, -h, 0.0), (0.0, 1.0), rgb), ((h, -h, 0.0), (1.0, 1.0), rgb),
             ((h, h, 0.0), (1.0, 0.0), rgb), ((-h, h, 0.0), (0.0, 0.0), rgb)]]


def ground_quad(size=1.0, rgb=(1.0, 1.0, 1.0)):
    h = size * 0.5
    return [[((-h, 0.0, -h), (0.0, 1.0), rgb), ((h, 0.0, -h), (1.0, 1.0), rgb),
             ((h, 0.0, h), (1.0, 0.0), rgb), ((-h, 0.0, h), (0.0, 0.0), rgb)]]


def cross_quad_3d(p0, p1, width, rgb=(1.0, 1.0, 1.0)):
    """Two orthogonal crossed 3D quads along segment p0 (tail, v=1) -> p1 (leading head, v=0)!"""
    d = sub3(p1, p0)
    ln = math.sqrt(kit.dot(d, d))
    if ln < 1e-4:
        return []
    ax = scale3(d, 1.0 / ln)
    ref = [0.0, 1.0, 0.0] if abs(ax[1]) < 0.85 else [1.0, 0.0, 0.0]
    u = kit.unit(kit.cross(ax, ref))
    v = kit.cross(ax, u)
    hw = width * 0.5
    polys = []
    for side_v in (u, v):
        o = scale3(side_v, hw)
        a0, b0 = sub3(p0, o), add3(p0, o)
        a1, b1 = sub3(p1, o), add3(p1, o)
        polys.append([(a0, (0.0, 1.0), rgb), (b0, (1.0, 1.0), rgb), (b1, (1.0, 0.0), rgb), (a1, (0.0, 0.0), rgb)])
    return polys


def zigzag_bolt_3d(p0, p1, segs=4, amp=3.0, width=4.0, seed=0.0, fork=True, rgb=(1.0, 1.0, 1.0)):
    """Genuine crooked, jagged 3D lightning polyline from trailing p0 -> origin p1 with sharp 3D kinks & forks!
    Flows overall in the straight-ish p1->p0 direction WITHOUT looking like a straight laser rod!"""
    d = sub3(p1, p0)
    ln = math.sqrt(kit.dot(d, d))
    if ln < 1e-4:
        return []
    ax = scale3(d, 1.0 / ln)
    ref = [0.0, 1.0, 0.0] if abs(ax[1]) < 0.85 else [1.0, 0.0, 0.0]
    u_tr = kit.unit(kit.cross(ax, ref))
    v_tr = kit.cross(ax, u_tr)

    pts = [list(p0)]
    for i in range(1, segs):
        t = i / segs
        base = lerp3(p0, p1, t)
        env = math.sin(math.pi * t) ** 0.72
        s_u = 1.0 if ((i + int(seed * 7)) % 2 == 0) else -1.0
        s_v = 1.0 if ((i + int(seed * 13)) % 2 == 1) else -1.0
        ku = s_u * amp * env * (0.58 + 0.42 * abs(math.sin(i * 4.3 + seed * 5.1)))
        kv = s_v * amp * 0.78 * env * (0.45 + 0.55 * abs(math.cos(i * 6.1 + seed * 3.7)))
        pts.append(add3(base, add3(scale3(u_tr, ku), scale3(v_tr, kv))))
    pts.append(list(p1))

    polys = []
    for k_i in range(segs):
        w_seg = width * lerp(0.76, 1.08, (k_i + 0.5) / segs)
        polys += cross_quad_3d(pts[k_i], pts[k_i + 1], w_seg, rgb)

    if fork and segs >= 3:
        idx = max(1, segs // 2)
        origin = pts[idx]
        s_f = 1.0 if int(seed * 11) % 2 == 0 else -1.0
        f_dir = kit.unit(add3(scale3(ax, -0.72), add3(scale3(u_tr, s_f * 0.64), scale3(v_tr, -s_f * 0.34))))
        f_len = ln * 0.34
        f_mid = add3(origin, add3(scale3(f_dir, f_len * 0.52), scale3(v_tr, s_f * amp * 0.38)))
        f_end = add3(origin, scale3(f_dir, f_len))
        polys += cross_quad_3d(f_mid, origin, width * 0.72, rgb)
        polys += cross_quad_3d(f_end, f_mid, width * 0.58, rgb)
    return polys


def bolt_cage_mesh(n_bolts=6, rx=10.0, ry=8.5, z_span=26.0, width=3.4, seed=0.0, rgb=(0.86, 0.98, 1.0)):
    """Single-span sharp angular lightning arcs snapping around a volume (zero worm tiling)."""
    polys = []
    for i in range(n_bolts):
        s = seed + i * 17.3
        a0 = (i / n_bolts) * 2.0 * math.pi + 0.4 * math.sin(s)
        a1 = a0 + 1.15 + 0.75 * math.cos(s * 1.7)
        z0 = ((i % 3) - 1.0) * (z_span * 0.34) + 2.0 * math.sin(s * 2.3)
        z1 = z0 + (6.5 + 5.0 * abs(math.cos(s))) * (1.0 if i % 2 == 0 else -1.0)
        p0 = [rx * math.cos(a0), ry * math.sin(a0), z0]
        p1 = [rx * 1.08 * math.cos(a1), ry * 1.08 * math.sin(a1), z1]
        polys += cross_quad_3d(p0, p1, width, rgb)
    return polys


def crackle_arc_mesh(variant, rgb=(0.86, 0.98, 1.0)):
    """Bold, razor-sharp 3D mid-air electric crackle shapes (1-2 clean crossed spans each, zero ribbon tiling)."""
    if variant == 0:
        return (cross_quad_3d([-7.6, -2.8, -2.2], [7.6, 2.8, 2.2], 4.6, rgb)
                + cross_quad_3d([0.5, 0.3, 0.0], [5.2, 6.0, -1.6], 2.8, rgb))
    if variant == 1:
        return (cross_quad_3d([-6.8, 2.6, -2.0], [0.0, 0.0, 0.0], 4.2, rgb)
                + cross_quad_3d([0.0, 0.0, 0.0], [6.6, 4.4, 2.2], 3.9, rgb))
    if variant == 2:
        return (cross_quad_3d([-7.0, -3.6, 1.4], [7.0, 3.6, -1.4], 4.9, rgb)
                + cross_quad_3d([-3.2, 4.6, 1.8], [3.6, -4.0, -1.4], 3.2, rgb))
    if variant == 3:
        return (cross_quad_3d([-6.0, -3.6, -1.2], [0.8, 1.4, 0.6], 4.0, rgb)
                + cross_quad_3d([0.8, 1.4, 0.6], [6.4, -2.2, 1.8], 3.8, rgb))
    return (cross_quad_3d([-5.4, 2.4, -1.4], [5.4, -2.4, 1.4], 3.8, rgb)
            + cross_quad_3d([-0.4, 0.0, 0.0], [-3.8, -4.8, 1.2], 2.6, rgb))


def burst_star_mesh(n_bolts=8, r_in=2.5, r_out=26.0, width=4.6, seed=0.0, rgb=(0.86, 0.98, 1.0)):
    polys = []
    for i in range(n_bolts):
        ang = (i / n_bolts) * 2.0 * math.pi + seed
        elev = (0.48 if i % 2 == 0 else -0.32) + 0.22 * math.sin(i * 2.3 + seed)
        dv = kit.unit([math.cos(ang), elev, math.sin(ang)])
        p0 = scale3(dv, r_in)
        p1 = scale3(dv, r_out * (0.85 + 0.30 * abs(math.cos(i * 1.9 + seed))))
        polys += cross_quad_3d(p0, p1, width, rgb)
    return polys


def sky_storm_mesh(rgb=(0.86, 0.98, 1.0)):
    """Three sharp forked lightning strikes converging onto the mane crest."""
    polys = []
    polys += zigzag_bolt_3d([-36, 58, -32], [0, 0, 0], segs=2, amp=5.0, width=10.5, seed=1.1, fork=True, rgb=rgb)
    polys += zigzag_bolt_3d([26, 56, -18], [0, 0, 0], segs=2, amp=4.5, width=9.0,  seed=3.7, fork=True, rgb=rgb)
    polys += zigzag_bolt_3d([-15, 64, 24], [0, 0, 0], segs=2, amp=4.2, width=8.5,  seed=6.2, fork=True, rgb=rgb)
    return polys


def paw_spray_mesh(rgb=(0.86, 0.98, 1.0)):
    """Sharp snapping lightning sparks kicking upward & back off driving paw strikes."""
    spans = [
        ((0.0, 1.2, 1.0), (0.0, 11.5, -14.0), 3.4),
        ((-1.4, 1.0, 0.8), (-6.8, 9.0, -12.5), 3.0),
        ((1.4, 1.0, 0.8), (6.8, 9.0, -12.5), 3.0),
        ((-2.0, 0.6, 0.5), (-9.0, 4.5, -10.5), 2.6),
        ((2.0, 0.6, 0.5), (9.0, 4.5, -10.5), 2.6),
    ]
    polys = []
    for p0, p1, w in spans:
        polys += cross_quad_3d(list(p0), list(p1), w, rgb)
    return polys


def launch_burst_mesh(rgb=(0.86, 0.98, 1.0)):
    """Sharp upward-snapping electric takeoff arcs under Kidou's boot at T_VAULT."""
    spans = [
        ((-1.8, 0.5, -1.8), (-6.2, 15.5, -4.5), 3.2),
        ((1.8, 0.5, -1.8), (6.4, 14.8, -3.8), 3.2),
        ((0.0, 0.5, 1.8), (1.0, 17.0, 5.5), 3.4),
        ((-2.6, 0.5, 0.8), (-8.0, 11.0, 3.8), 2.8),
        ((2.6, 0.5, 0.8), (8.0, 11.0, 3.8), 2.8),
    ]
    polys = []
    for p0, p1, w in spans:
        polys += cross_quad_3d(list(p0), list(p1), w, rgb)
    return polys


# ---------------------------------------------------------------- Part container for effects

VFX_KF = 15
VFX_SPEED = 0.25
VFX_CUTS = [(nn, round(a * VFX_KF), round(b * VFX_KF)) for nn, a, b in CUT_TIMES]
VFX_FRAMES = max(end for _, _, end in VFX_CUTS) + 2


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


# ---------------------------------------------------------------- Effect 1: Sculpted 3D Regal Spirit Lion (eff10996001)

def lion_effect():
    opaque = {"cull": "front", "depthUpdate": False}
    parts = [
        Part("torso_chest", "lion_fur", build_lion_torso_chest(), 16, **opaque),
        Part("torso_hip", "lion_fur", build_lion_torso_hip(), 16, **opaque),
        Part("neck", "lion_fur", build_lion_neck(), 16, **opaque),
        Part("mane_core", "lion_mane_core", build_lion_mane_core(), 16, **opaque),
        Part("head_upper", "lion_face", build_lion_head(), 16, **opaque),
        Part("jaw_lower", "lion_face", build_lion_jaw(), 16, **opaque),
    ]
    for level, builder, front, hind in (
        ("u", build_lion_upper_leg, (7.6, 2.6), (8.0, 2.9)),
        ("l", build_lion_lower_leg, (FOREARM, 1.60), (SHIN, 1.65)),
    ):
        for code in ("fl", "fr", "bl", "br"):
            is_front = code.startswith("f")
            mesh = builder(*(front if is_front else hind), is_front=is_front)
            parts.append(Part(f"leg_{code}_{level}", "lion_fur", mesh, 16, **opaque))
    for code in FOOTFALLS:
        if code[0] == "b":
            parts.append(Part(f"hock_{code}", "lion_fur", build_lion_hock(), 16, **opaque))
        parts.append(Part(f"paw_{code}", "lion_fur", build_lion_paw(code[0] == "f"), 16, **opaque))
    parts.extend([
        Part("tail_base", "lion_fur", build_lion_tail_base(), 16, **opaque),
        Part("tail_tip", "lion_mane_core", build_lion_tail_tip(), 16, **opaque),
        Part("mane_outer", "lion_mane", build_lion_mane(), 30, cull="none", depthUpdate=False),
    ])
    by_name = {p.name: p for p in parts}

    for f in range(FRAMES):
        lk = LION_CACHE[f]
        if not lk["visible"]:
            continue
        kin = lk["kin"]
        a_base = kin["alpha"]
        mane_a = min(28.0, a_base * 0.90 + 2.5 * kin["flash"])
        for nm, (pos, rot, sc) in lk["parts"].items():
            is_glow = (nm == "mane_outer")
            by_name[nm].show(f, pos, rot, sc, mane_a if is_glow else a_base, max_alpha=28 if is_glow else 31)

    return parts


def _crackle_rand(seed):
    v = math.sin(seed * 12.9898 + 78.233) * 43758.5453
    return v - math.floor(v)


def _crackle_spawn(f0, slot, burst_idx):
    """Freeze a single mid-air discharge in WORLD space around the lion at spawn frame f0.
    Never tracks or bends with the lion after spawning — crackles in place and vanishes fast."""
    t = f0 / KF
    lion = LION_CACHE[f0]
    kin = lion["kin"]
    if not lion["visible"] or kin["alpha"] < 8.0 or t > T_DISSIPATE - 0.06:
        return None

    in_bite = (T_GRAB - 0.14 <= t <= T_BITE_HOLD + 0.04)
    in_crouch = (T_LION_LAND <= t < T_MOUNT)
    in_mount_jump = (T_CROUCH_LOAD - 0.06 <= t < T_MOUNT)
    if in_bite and (slot % 4 != 0):
        return None
    if in_crouch and (slot % 2 == 1):
        return None

    h0 = _crackle_rand(slot * 31.7 + burst_idx * 17.3 + 1.1)
    h1 = _crackle_rand(slot * 47.1 + burst_idx * 23.9 + 2.3)
    h2 = _crackle_rand(slot * 61.3 + burst_idx * 29.1 + 3.7)
    h3 = _crackle_rand(slot * 73.9 + burst_idx * 41.7 + 5.1)
    h4 = _crackle_rand(slot * 89.3 + burst_idx * 53.3 + 7.9)

    p_prev = LION_CACHE[max(0, f0 - 2)]["kin"]["pos"]
    dp = sub3(kin["pos"], p_prev)
    spd = math.sqrt(kit.dot(dp, dp)) * (KF / 2.0)
    fast = (spd > 28.0) and (t >= T_BITE_HOLD)
    eye = primary_eye(f0)
    cam_side = 1.0 if eye[0] >= kin["pos"][0] else -1.0
    # Bias 72% toward the camera-facing side & open silhouette edges so discharges are never hidden behind the torso!
    side = cam_side if h0 < 0.72 else -cam_side
    if in_mount_jump:
        side = 1.0  # Keep Kidou's high-jump silhouette on -X clean!

    # Choose an air-gap anchor around the lion's silhouette (never blocking the lion's face!)
    zone = int(h1 * (5 if fast else 3))
    if in_bite:
        p_ref, r_ref, sc_ref = lion["parts"]["mane_core"]
        off = [side * lerp(8.5, 13.5, h2), lerp(-1.0, 8.5, h3), lerp(-7.5, -2.5, h4)]
        pos = add3(p_ref, kit.apply3(scale3(off, sc_ref[0]), r_ref))
    elif zone == 0:
        p_ref, r_ref, sc_ref = lion["parts"]["mane_core"]
        off = [side * lerp(8.0, 14.0, h2), lerp(0.5, 11.0, h3), lerp(-6.5, 0.5, h4)]
        pos = add3(p_ref, kit.apply3(scale3(off, sc_ref[0]), r_ref))
    elif zone == 1:
        p_ref, r_ref, sc_ref = lion["parts"]["torso_chest"]
        off = [side * lerp(7.5, 14.0, h2), lerp(-2.5, 9.0, h3), lerp(-4.5, 3.5, h4)]
        pos = add3(p_ref, kit.apply3(scale3(off, sc_ref[0]), r_ref))
    elif zone == 2:
        p_ref, r_ref, sc_ref = lion["parts"]["torso_hip"]
        off = [side * lerp(6.5, 13.5, h2), lerp(-2.0, 10.5, h3), lerp(-10.5, 1.5, h4)]
        pos = add3(p_ref, kit.apply3(scale3(off, sc_ref[0]), r_ref))
    elif zone == 3:
        code = ("fl", "fr", "bl", "br")[int(h2 * 4) % 4]
        paw_p = lion["paws"][code]
        pos = [paw_p[0] + side * lerp(2.0, 5.5, h3), max(2.4, paw_p[1] + lerp(1.5, 7.5, h4)), paw_p[2] + lerp(-4.0, 1.5, h0)]
    else:
        # Open mid-air wake just behind the lion's mane, back & haunches — stays frozen as he rockets away!
        p_ref, r_ref, sc_ref = lion["parts"]["torso_hip"]
        off = [side * lerp(2.0, 12.5, h2), lerp(-1.5, 10.0, h3), lerp(-16.0, -5.5, h4)]
        pos = add3(p_ref, kit.apply3(scale3(off, sc_ref[0]), r_ref))

    pos[1] = max(2.0, pos[1])
    rot = author.euler([lerp(-70.0, 70.0, h2), lerp(0.0, 360.0, h3), lerp(-85.0, 85.0, h4)])
    base_sc = lerp(0.70, 0.94, h1) if (in_bite or in_crouch) else lerp(0.95, 1.40, h1)
    scale = base_sc * kin["scale"]
    # Ultra-snappy 2-keyframe flash (0.067s = 4 display frames at 60fps!) -> crisp crackle & instant vanish!
    life = 2
    peak = 26.0 if in_bite else 28.0
    return pos, rot, scale, life, peak


def lightning_aura_effect():
    """30 fps world-locked mid-air electric crackles + impact bursts:
    Every discharge around the lion freezes in mid-air where it fired, crackles for 2-3 keyframes
    (0.067-0.100s), and vanishes cleanly — NEVER bending or dragging along behind his body!"""
    spawn_storm = Part("spawn_st", "elec_cluster", sky_storm_mesh(), 30)
    spawn_orb   = Part("spawn_ob", "elec_orb",     square(8, (.90, .98, 1.0)), 31)
    kick_ring   = Part("kick_rg",  "dust_ring",    ground_quad(8, (1.0, 0.96, 0.78)), 32)
    kick_spark  = Part("kick_sp",  "elec_flash",   square(8, (0.90, 0.98, 1.0)),    33)

    grab_flash  = Part("grab_fl",  "elec_flash",   square(8, (1.0, 0.98, 0.84)),    34)
    grab_ring   = Part("grab_rg",  "elec_ring",    square(8, (0.82, 0.98, 1.0)),    35)
    grab_burst  = Part("grab_br",  "elec_bolt_a",  burst_star_mesh(6, 5.0, 16.0, 3.2, .4), 36)

    # 14 independent world-locked mid-air electric crackle emitters (10 vivid cyan + 4 bright electric gold!)
    arc_specs = [
        ("arc_0",  "elec_bolt_a",  0, (0.84, 0.98, 1.0)),
        ("arc_1",  "elec_cluster", 2, (0.84, 0.98, 1.0)),
        ("arc_2",  "elec_bolt_b",  1, (1.0,  0.97, 0.62)),
        ("arc_3",  "elec_bolt_a",  4, (0.84, 0.98, 1.0)),
        ("arc_4",  "elec_cluster", 0, (0.84, 0.98, 1.0)),
        ("arc_5",  "elec_bolt_b",  3, (1.0,  0.97, 0.62)),
        ("arc_6",  "elec_bolt_a",  2, (0.84, 0.98, 1.0)),
        ("arc_7",  "elec_cluster", 4, (0.84, 0.98, 1.0)),
        ("arc_8",  "elec_bolt_b",  1, (1.0,  0.97, 0.62)),
        ("arc_9",  "elec_bolt_a",  3, (0.84, 0.98, 1.0)),
        ("arc_10", "elec_cluster", 0, (0.84, 0.98, 1.0)),
        ("arc_11", "elec_bolt_a",  1, (0.84, 0.98, 1.0)),
        ("arc_12", "elec_bolt_b",  2, (1.0,  0.97, 0.62)),
        ("arc_13", "elec_cluster", 3, (0.84, 0.98, 1.0)),
    ]
    arcs = [Part(nm, tex, crackle_arc_mesh(var, rgb), 37 + idx)
            for idx, (nm, tex, var, rgb) in enumerate(arc_specs)]

    # Ground paw shockwaves + sharp snapping paw lightning sparks!
    paw_r0 = Part("paw_r0", "elec_ring",   ground_quad(8, (0.82, 0.98, 1.0)), 51)
    paw_r1 = Part("paw_r1", "dust_ring",   ground_quad(8, (1.0, 0.96, 0.80)), 52)
    paw_sp = Part("paw_sp", "elec_bolt_a", paw_spray_mesh((0.86, 0.98, 1.0)), 53)
    jmp_sp = Part("jmp_sp", "elec_bolt_a", launch_burst_mesh((0.86, 0.98, 1.0)), 54)

    # Schedule staggered world-locked mid-air crackles (period=6, life=2 -> 4 dead frames between spawns, 0 motion!)
    period = 6
    f_start = k(T_LION_SPAWN)
    f_end = k(T_DISSIPATE)
    for slot, part in enumerate(arcs):
        offset = slot % period
        burst_idx = 0
        f0 = f_start + offset
        while f0 < f_end:
            spawn = _crackle_spawn(f0, slot, burst_idx)
            if spawn is not None:
                pos, rot, sc, life, peak = spawn
                alphas = [peak, peak * 0.84]
                for df, a_val in enumerate(alphas):
                    if f0 + df < FRAMES:
                        part.show(f0 + df, pos, rot, sc, a_val)
            f0 += period
            burst_idx += 1

    paw_events = [
        (T_LION_LAND, [0.0, .5, LION_CROUCH_Z + 10.8], 36.0, .38),
        (T_VAULT, [-9.2, .5, 21.6], 26.0, .28),
        (T_MOUNT, [0.0, .5, LION_CROUCH_Z + 2.0], 30.0, .26),
        (T_GALLOP, [0.0, .5, LION_CROUCH_Z - 10.5], 34.0, .22),
    ]
    for code in ("fr", "bl"):
        for strike, _, plant in CONTACTS[code][1:]:
            paw_events.append((strike, [plant[0], .5, plant[2]+.8], 36.0, .22))
    paw_events.append((T_COLLIDE-.02, [0.0, .5, DEFENDER_Z-2.0], 46.0, .36))
    paw_events.sort()

    kick_pos = [0, .5, BALL_START[2]]
    spark_pos = [0, 3, BALL_START[2]]
    vault_pos = [-9.2, .4, 21.6]
    for f, lion in enumerate(LION_CACHE):
        t = f / KF
        eye = primary_eye(f)

        if T_KICK <= t <= T_KICK + 0.36:
            u = span(t, T_KICK, T_KICK + 0.36)
            kick_ring.show(f, kick_pos, kit.IDENTITY, lerp(.75, 3, ease_out(u, 2.0)), 26 * (1.0 - u))
        if T_KICK - 0.02 <= t <= T_KICK + 0.16:
            u = span(t, T_KICK - 0.02, T_KICK + 0.16)
            kick_spark.billboard(f, spark_pos, eye, lerp(1, 3, ease_out(u, 2.0)), 28 * (1.0 - u), f * 12.0)

        if CUT_MAP["01"][0] <= t < T_LION_SPAWN + .20:
            pos, rot, scale = lion["parts"]["mane_core"]
            crown = add3(pos, kit.apply3(scale3([0, 5.6, -1.6], scale[0]), rot))
            crown[1] += 5 * (1 - span(t, CUT_MAP["01"][0], T_LION_SPAWN + .02))
            sweep = smooth(span(t, T_LION_SPAWN, T_LION_SPAWN + .20))
            strike = author.euler([-64 * sweep, lerp(-30, 18, sweep), 12 * sweep])
            flash = pulse(t, T_LION_SPAWN + .02, .04, .12)
            spawn_storm.show(f, crown, strike, lerp(1, .20, sweep), (18 + 10 * flash) * (1 - sweep**2))
            spawn_orb.billboard(f, crown, eye, 1 + 1.6 * flash, (8 + 16 * flash) * (1 - sweep), -50 * sweep)

        if T_GRAB <= t < T_GRAB + .18:
            u = span(t, T_GRAB, T_GRAB + .18)
            impact = sub3(lion["mouth"], scale3(kit.unit(sub3(eye, lion["mouth"])), 3.5))
            grab_flash.billboard(f, impact, eye, lerp(1.25, 2.75, ease_out(u)), 25 * (1 - span(u, 0, .4)))
            grab_ring.billboard(f, impact, eye, lerp(1.25, 4.75, ease_out(u, 1.5)), 26 * (1 - u), -36 * u)
            fan = author.mul3(author.axis(0, 90), kit.billboard(impact, eye, -36 * u))
            grab_burst.show(f, impact, fan, lerp(.75, 1.35, ease_out(u, 1.6)), 28 * (1 - u))

        if T_VAULT - 0.02 <= t <= T_VAULT + 0.16:
            u = span(t, T_VAULT - 0.02, T_VAULT + 0.16)
            jmp_sp.show(f, vault_pos, kit.yaw(28.0), lerp(0.85, 1.30, ease_out(u, 1.8)), 28.0 * (1.0 - u))

        active_ev = [(ev_t, ev_p, max_sz, dur) for ev_t, ev_p, max_sz, dur in paw_events if ev_t <= t <= ev_t + dur]
        if active_ev:
            ev_t, ev_p, max_sz, dur = active_ev[-1]
            u = span(t, ev_t, ev_t + dur)
            paw_r0.show(f, ev_p, kit.IDENTITY, lerp(7, max_sz, ease_out(u, 1.7)) / 8, 28 * (1.0 - u))
            paw_r1.show(f, ev_p, kit.IDENTITY, lerp(5.0, max_sz * 0.85, ease_out(u, 2.0)) / 8, 24 * (1.0 - u))
            if u < 0.58 and abs(ev_t - T_VAULT) > 0.05:
                pu = u / 0.58
                paw_sp.show(f, ev_p, kit.IDENTITY, lerp(0.85, 1.40, ease_out(pu, 1.7)), 28 * (1.0 - pu))

    parts = [spawn_storm, spawn_orb, kick_ring, kick_spark, grab_flash, grab_ring, grab_burst,
             *arcs, paw_r0, paw_r1, paw_sp, jmp_sp]
    # Keep every emitter frozen in place across fade-in / fade-out transitions (zero streaking!).
    for part in parts:
        visible = [f for f, alpha in enumerate(part.alpha) if alpha]
        if not visible:
            continue
        for f in range(FRAMES):
            if not part.alpha[f]:
                nearest = min(visible, key=lambda key: abs(key - f))
                part.t[f], part.r[f] = part.t[nearest], part.r[nearest]
    # Share translation keys for co-located event emitters.
    spawn_orb.t = spawn_storm.t
    grab_flash.t = grab_ring.t
    paw_sp.t = paw_r0.t
    return parts


# ---------------------------------------------------------------- Effect 3: Collision Electrocution, 16-Bolt Dissipation & Landing FX

def clash_dissipate_land_effect():
    """Supercharged 15fps collision thunder explosion, directional defender electrocution trail,
    16-bolt mid-air dissipation burst, and crackling player+ball landing FX!"""
    NF = VFX_FRAMES
    hit_flash  = Part("hit_fl",  "elec_flash",   square(1.0, (1.0, 0.98, 0.86)),    30, frames=NF)
    hit_orb    = Part("hit_orb", "elec_orb",     square(1.0, (0.86, 0.98, 1.0)),    31, frames=NF)
    hit_ring0  = Part("hit_r0",  "elec_ring",    square(1.0, (0.80, 0.98, 1.0)),    32, frames=NF)
    hit_ring1  = Part("hit_r1",  "elec_ring",    square(1.0, (1.0, 0.94, 0.58)),    33, frames=NF)
    hit_burst  = Part("hit_br",  "elec_cluster", burst_star_mesh(10, 2.0, 40.0, 8.2, 0.3, (0.86, 0.98, 1.0)), 34, frames=NF)

    # Sharp alternating electrocution crackles snapping around the blasted defender (zero dragged ribbons!)
    zap_a = Part("zap_a", "elec_cluster", bolt_cage_mesh(5, 5.8, 8.8, 9.0, 3.6, 0.5, (0.84, 0.98, 1.0)), 35, frames=NF)
    zap_b = Part("zap_b", "elec_bolt_b",  bolt_cage_mesh(5, 5.6, 8.4, 8.5, 3.2, 4.1, (1.0,  0.96, 0.60)), 36, frames=NF)

    diss_flash = Part("diss_fl", "elec_flash",   square(1.0, (1.0, 0.98, 0.86)),    37, frames=NF)
    diss_orb   = Part("diss_ob", "elec_orb",     square(1.0, (0.86, 0.98, 1.0)),    38, frames=NF)
    diss_ring  = Part("diss_rg", "elec_ring",    square(1.0, (0.80, 0.98, 1.0)),    39, frames=NF)
    diss_b_c   = Part("diss_bc", "elec_cluster", burst_star_mesh(8, 3.0, 34.0, 7.2, 0.0, (0.82, 0.98, 1.0)), 40, frames=NF)
    diss_b_g   = Part("diss_bg", "elec_bolt_b",  burst_star_mesh(8, 3.5, 30.0, 6.6, 0.4, (1.0, 0.94, 0.60)), 41, frames=NF)

    land_ring = Part("land_rg", "dust_ring",   ground_quad(1.0, (1.0, 0.96, 0.84)), 42, frames=NF)
    ball_ring = Part("ball_rg", "elec_ring",   ground_quad(1.0, (0.86, 0.98, 1.0)), 43, frames=NF)
    land_spks = Part("land_sp", "elec_bolt_a", burst_star_mesh(6, 2.5, 14.0, 3.8, 1.1, (0.86, 0.98, 1.0)), 44, frames=NF)

    diss_origin = list(lion_skeleton(T_DISSIPATE)["kin"]["pos"])

    def _def_pos(t_q):
        p = defender_world_pos(t_q)
        y_off = 9.5 if t_q < T_DF_LAND else 3.5
        return [p[0], p[1] + y_off, p[2]]

    for f in range(NF):
        t = f / VFX_KF
        eye = primary_eye(min(FRAMES - 1, round(t * KF)))

        if T_COLLIDE - 0.04 <= t <= T_COLLIDE + 0.50:
            u = span(t, T_COLLIDE - 0.04, T_COLLIDE + 0.50)
            cp = [DEFENDER_X0, 13.0, DEFENDER_Z - 1.5]
            hit_flash.billboard(f, cp, eye, lerp(24.0, 72.0, ease_out(u, 2.0)), 30 * (1.0 - u), f * 26.0)
            hit_orb.billboard(f, cp, eye, lerp(18.0, 54.0, ease_out(u, 1.9)),   29 * (1.0 - u), -f * 18.0)
            hit_ring0.billboard(f, cp, eye, lerp(16.0, 78.0, ease_out(u, 1.6)), 30 * (1.0 - u), f * 12.0)
            hit_ring1.billboard(f, cp, eye, lerp(10.0, 58.0, ease_out(u, 1.8)), 29 * (1.0 - u), -f * 16.0)
            hit_burst.show(f, cp, author.euler([f * 31.0, f * 53.0, 0.0]), lerp(0.50, 1.65, ease_out(u, 1.55)), 30 * (1.0 - u))

        if T_COLLIDE <= t <= T_COLLIDE + 1.05:
            dp = _def_pos(t)
            fade = 1.0 - smooth(span(t, T_DF_LAND + 0.06, T_COLLIDE + 1.05))
            if f % 4 == 0:
                zap_a.show(f, dp, author.euler([(f * 61) % 360, (f * 83) % 360, 0.0]), 1.02, 28.0 * fade)
            elif f % 4 == 2:
                zap_b.show(f, dp, author.euler([(f * 73) % 360, (f * 47) % 360, 0.0]), 0.98, 27.0 * fade)

        # Brutal asphalt crash crater & spark spray right where the opposition slams into the street!
        if T_DF_LAND <= t <= T_DF_LAND + 0.42:
            u = span(t, T_DF_LAND, T_DF_LAND + 0.42)
            crash_p = [-38.0, 0.6, DEFENDER_Z + 32.0]
            land_ring.show(f, crash_p, kit.IDENTITY, lerp(8.0, 42.0, ease_out(u, 1.7)), 29 * (1.0 - u))
            ball_ring.show(f, crash_p, kit.IDENTITY, lerp(6.0, 34.0, ease_out(u, 1.8)), 27 * (1.0 - u))
            land_spks.show(f, [-38.0, 3.5, DEFENDER_Z + 32.0], author.euler([0.0, f * 67.0, 0.0]),
                           lerp(0.65, 1.55, ease_out(u, 1.6)), 29 * (1.0 - u))

        if T_DISSIPATE - 0.04 <= t <= T_DISS_END + 0.34:
            u = span(t, T_DISSIPATE - 0.04, T_DISS_END + 0.34)
            center = [diss_origin[0], diss_origin[1] - 6.0 * u * u, diss_origin[2] + 26.0 * ease_out(u, 1.5)]
            fl_u = span(t, T_DISSIPATE - 0.04, T_DISSIPATE + 0.34)
            if fl_u < 1.0:
                diss_flash.billboard(f, center, eye, lerp(18.0, 58.0, ease_out(fl_u, 2.0)), 28 * (1.0 - fl_u), f * 24.0)
                diss_orb.billboard(f, center, eye, lerp(14.0, 44.0, ease_out(fl_u, 1.8)),   27 * (1.0 - fl_u), -f * 16.0)
                diss_ring.billboard(f, center, eye, lerp(14.0, 66.0, ease_out(fl_u, 1.6)),  28 * (1.0 - fl_u), -f * 12.0)
            sc_b = lerp(0.45, 1.55, ease_out(u, 1.5))
            diss_b_c.show(f, center, author.euler([f * 23.0, f * 47.0, 0.0]), sc_b, 28.0 * (1.0 - u))
            diss_b_g.show(f, center, author.euler([-f * 29.0, f * 61.0, 0.0]), sc_b * 0.95, 27.0 * (1.0 - u))

        if T_BALL_BOUNCE <= t <= T_BALL_BOUNCE + 0.38:
            u = span(t, T_BALL_BOUNCE, T_BALL_BOUNCE + 0.38)
            ball_ring.show(f, [LAND_BALL_X, 0.5, LAND_BALL_Z], kit.IDENTITY, lerp(4.0, 20.0, ease_out(u, 1.9)), 27 * (1.0 - u))

        if T_PLAYER_LAND <= t <= T_PLAYER_LAND + 0.48:
            u = span(t, T_PLAYER_LAND, T_PLAYER_LAND + 0.48)
            land_ring.show(f, [LAND_PLAYER_X, 0.5, LAND_PLAYER_Z + 2.4], kit.IDENTITY,
                           lerp(7.0, 34.0, ease_out(u, 1.8)), 27 * (1.0 - u))
            land_spks.show(f, [LAND_PLAYER_X, 3.0, LAND_PLAYER_Z + 2.4], author.euler([0.0, f * 59.0, 0.0]),
                           lerp(0.55, 1.35, ease_out(u, 1.7)), 27 * (1.0 - u))

    parts = [hit_flash, hit_orb, hit_ring0, hit_ring1, hit_burst, zap_a, zap_b,
             diss_flash, diss_orb, diss_ring, diss_b_c, diss_b_g, land_ring, ball_ring, land_spks]
    for part in parts:
        visible = [f for f, alpha in enumerate(part.alpha) if alpha]
        if not visible:
            continue
        for f in range(NF):
            if not part.alpha[f]:
                nearest = min(visible, key=lambda key: abs(key - f))
                part.t[f], part.r[f] = part.t[nearest], part.r[nearest]
    return parts


# ---------------------------------------------------------------- build NSBMD / NSBCA / NSBMA / NSBTA pacs

EFFECTS = (1, 2, 3)


def effect_files(code, parts, nframes=FRAMES, kf=KF):
    from effects import nsbma, nsbta
    from nitro import effectmodel

    name = f"eff{code:08d}"
    textures = art.build(sorted({p.texture for p in parts}))
    model = effectmodel.build(name, [{"name": p.name, "texture": p.texture, "polygons": p.polygons, "polyId": p.poly_id,
                                      "alpha": 31 if p.poly_id == 16 else 28, **p.material} for p in parts], textures)
    joints = [{"t": [[0.0, 0.0, 0.0]] * nframes, "r": [kit.IDENTITY] * nframes}]
    joints += [{"t": p.t, "r": p.r, "s": p.s} for p in parts]
    motion = author.build_nsbca("eff", nframes, joints)
    if code == ACT * 100 + 2:
        # Eight-unit quads keep scale and inverse scale in fx16 range at full frame rate.
        from nitro import nsbca
        doc = nsbca.parse(motion)
        for node in doc["anims"][0]["nodes"]:
            for channel in node.get("s", []):
                if "values" in channel:
                    channel["fx16"] = all(-32768 <= v < 32768 for pair in channel["values"] for v in pair)
        motion = nsbca.build(doc)

    def const(value):
        return {"info": 0x2000 | nframes, "const": value}

    materials = [{"name": p.name, "diffuse": const(0x7FFF), "ambient": const(0x7FFF), "specular": const(0),
                  "emission": const(0), "alpha": {"info": nframes, "data": list(p.alpha)}} for p in parts]
    fades = nsbma.encode({"format": "nsbma", "version": 1,
                          "anims": [{"name": name, "frames": nframes, "flag": 1, "materials": materials}]})

    ta_mats = []
    for p in parts:
        if p.scroll_v != 0.0:
            data = [round((p.scroll_v * (f / kf)) * 4096) for f in range(nframes)]
            ta_mats.append({
                "name": p.name,
                "scaleS": {"last": nframes, "flags": 48, "const": 4096},
                "scaleT": {"last": nframes, "flags": 48, "const": 4096},
                "rotation": {"last": nframes, "flags": 32, "const": 0x10000000},
                "transS": {"last": nframes, "flags": 48, "const": 0},
                "transT": {"last": nframes, "flags": 0, "data": data},
            })
    uv_anim = (nsbta.encode({"format": "nsbta", "version": 1,
                             "anims": [{"name": name, "frames": nframes, "flag": 1, "mode": 3, "materials": ta_mats}]})
               if ta_mats else b"")
    return model, motion, fades, uv_anim


def clips(suffix, camera=False, cuts=CUTS, speed=SPEED):
    if not camera:
        return kit.clip_table([(f"{nn}_{suffix}", start, end) for nn, start, end in cuts], speed)
    ranges, at = [], 0
    for nn, start, end in cuts:
        ranges.append((f"{nn}_{suffix}", at, at + end - start))
        at += end - start + 1
    return kit.clip_table(ranges, speed)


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
        joints.append({"t": t, "r": [node["r"]] * frames})
    return author.build_nsbca("cmr", frames, joints)


def build_effect_pacs():
    builders = {
        1: (lion_effect,                 FRAMES,     KF,     CUTS,     SPEED),
        2: (lightning_aura_effect,       FRAMES,     KF,     CUTS,     SPEED),
        3: (clash_dissipate_land_effect, VFX_FRAMES, VFX_KF, VFX_CUTS, VFX_SPEED),
    }
    efct = (DATA / "effect3d" / "eff" / "eff10098001.pac" / "00.efct").read_bytes()
    entries = []
    for n, (builder, nf, kf, c_list, spd) in builders.items():
        code = ACT * 100 + n
        model, motion, fades, uv_anim = effect_files(code, builder(), nframes=nf, kf=kf)
        pac = DATA / "effect3d" / "eff" / f"eff{code:08d}.pac"
        slot5 = ("05.nsbta", uv_anim) if uv_anim else ("05.bin", b"")
        kit.write_pac(pac, [("00.efct", efct), ("01.nsbmd", model), ("02.ctb", clips("ef", cuts=c_list, speed=spd)),
                            ("03.nsbca", motion), ("04.nsbma", fades), slot5, ("06.bin", b"")])
        tot = sum(fp.stat().st_size for fp in pac.iterdir() if fp.is_file())
        print(f"  {pac.name}: {tot / 1024:.1f} KB (nsbmd={len(model)/1024:.1f}K, nsbca={len(motion)/1024:.1f}K)")
        entries.append({"code": code, "file": pac.name})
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
        kit.write_pac(pcm_dir, [("00.bin", b""), ("01.ctb", player_clips()), ("02.nsbca", player_nsbca(nodes)),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        entries.append({"code": ACT * 100 + body_type, "file": pcm_dir.name})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", entries)


# ---------------------------------------------------------------- composite thunder & lion sound bank

SOUND_BANK = "3D_9960"
SOUND_SPECS = [
    ("kick_up",       "3D_065",  288, 124, 0.03),  # Zigzag Spark: punchy ball chip-kick thump
    ("foot_snap",     "3D_4270",  11, 120, 0.04),  # Grand Fire: crisp athletic foot plant & landing thud
    ("thunder_crack", "3D_4050",   1,  96, 0.08),  # Thunder Beast: crisp sky lightning crack layered under the roar
    ("lion_roar",     "3D_4000",   6, 127, 0.12),  # Tiger Drive: deep, thunderous, unmistakable big-cat lion roar (1.90s)!
    ("elec_surge",    "3D_4050",   6, 126, 0.20),  # Thunder Beast: crackling electric beast surge
    ("dash_whoosh",   "3D_1360",  15, 124, 0.14),  # Lightning Accel: electric high-speed gallop rush
    ("elec_shock",    "3D_4050",   7, 127, 0.00),  # Thunder Beast: thunderous collision & electrocution blast
    ("zap_burst",     "3D_1360",  14, 118, 0.10),  # Lightning Accel: sharp electric zap
    ("zap_snap",      "3D_1360",  16, 114, 0.14),  # Lightning Accel: crisp crackling static snap
]
SOUND_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SOUND_SPECS)}

CUES = [
    ("00", T_PLANT,            "foot_snap"),
    ("00", T_KICK,             "kick_up"),
    ("00", T_KICK + 0.04,      "zap_snap"),
    ("01", T_LION_SPAWN,       "lion_roar"),
    ("01", T_LION_SPAWN + 0.04,"thunder_crack"),
    ("01", T_GRAB,             "zap_burst"),
    ("01", T_LION_LAND,        "foot_snap"),
    ("01", T_LION_LAND + 0.02, "thunder_crack"),
    ("02", T_VAULT,            "foot_snap"),
    ("02", T_VAULT + 0.02,     "zap_burst"),
    ("02", T_MOUNT,            "foot_snap"),
    ("02", T_MOUNT + 0.02,     "zap_snap"),
    ("02", T_GALLOP,           "elec_surge"),
    ("03", CUT_TIMES[3][1] + 0.04, "dash_whoosh"),
    ("03", CUT_TIMES[3][1] + 0.18, "foot_snap"),
    ("03", CUT_TIMES[3][1] + 0.44, "zap_snap"),
    ("03", CUT_TIMES[3][1] + 0.66, "foot_snap"),
    ("03", CUT_TIMES[3][1] + 0.86, "dash_whoosh"),
    ("03", CUT_TIMES[3][1] + 1.14, "foot_snap"),
    ("03", CUT_TIMES[3][1] + 1.28, "zap_burst"),
    ("04", T_COLLIDE - 0.02,   "elec_shock"),
    ("04", T_COLLIDE,          "thunder_crack"),
    ("04", T_LEAP_GO,          "lion_roar"),
    ("04", T_DF_LAND,          "foot_snap"),
    ("04", T_DF_LAND + 0.02,   "zap_snap"),
    ("05", T_DISSIPATE,        "zap_burst"),
    ("05", T_DISSIPATE + 0.06, "thunder_crack"),
    ("05", T_BALL_BOUNCE,      "kick_up"),
    ("05", T_PLAYER_LAND,      "foot_snap"),
    ("05", T_PLAYER_LAND + 0.04, "zap_snap"),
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


def install_composite_cue_bank(bank, specs, template_bank="3D_4420"):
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
        for idx, spec in enumerate(specs):
            cue_name, src_bank, smpl_id, vel = spec[:4]
            fade_s = spec[4] if len(spec) > 4 else 0.0
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _extract_sample(archive, entries, src_bank, smpl_id)
            dur_s = kit.dse_sample_dur(wentry, len(pcm))
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
            for s in splits:
                s = bytearray(s)
                s[1] = len(new_splits) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, idx)
                s[22] = midi_key
                s[26] = 0  # Use kgrp 0 (poly=255) so overlapping cues (thunder + lion roar + zap) NEVER kill each other!
                if cue_name == "lion_roar":
                    s[24] = 127  # Max split volume so the lion roar cuts clearly over BGM!
                new_splits.append(s)
            notes.append((midi_key, vel, dur_s, fade_s))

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
        kgrp_chunk = bytearray(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)])
        if kgrp_len >= 16:
            kgrp_chunk[16 + 8 + 2] = 16  # Raise kgrp 1 polyphony from 2 -> 16 as well!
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
        extra = ""
        if i == 0:
            extra = "        at_frame 12 {\n            move_sprite 0, 128, 162, 20\n        }\n"
        elif nn == "03":
            extra = (
                "        at_frame 0 {\n"
                "            set_effect_mode 0, 4 &\n"
                '            play_effect_clip 0, "00", 1 &\n'
                "        }\n"
            )
        elif nn == "04":
            tick_hit = max(0, round((T_COLLIDE * KF - CUTS[i][1]) / SPEED))
            extra = f"        at_frame {tick_hit} {{\n            op_3077 1 &\n        }}\n"
        elif i == len(CUTS) - 1:
            tick_off = max(0, round((T_DISS_END * KF - CUTS[i][1]) / SPEED))
            extra = (
                f"        at_frame {tick_off} {{\n"
                "            set_effect_mode 0, 0 &\n"
                "        }\n"
                "        at_frame 4 {\n"
                "            move_sprite 0, -104, 162, 20\n"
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


# ---------------------------------------------------------------- name banner & list plate (らいおん)

BANNERS = DATA / "pic3d" / "script" / "mbv_c"
PLATES = DATA / "pic2d" / "cmd" / "mbd_c"
LETTERS = [
    ("ら", 178, (64, 88),  (31, 41)),  # こがらし
    ("い", 129, (90, 115), (45, 55)),  # かげぬい
    ("お", 135, (5, 30),   (7, 20)),   # おんりょう
    ("ん", 135, (34, 58),  (20, 30)),  # おんりょう
]
BANNER_GAPS = [7, 7, 7]
PLATE_GAPS = [2, 2, 2]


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
        text = text.replace(previous, previous + entry) if previous in text else text.replace("mbd_c_png_files = files(\n", "mbd_c_png_files = files(\n" + entry)
        meson.write_text(text)


# ---------------------------------------------------------------- hissatsu logic table & Kidou assignment

def add_hissatsu():
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[325]  # オーロラドリブル (1-player Wind dribble, TP 39, power 48)
    entry = dict(template)
    entry.update({
        "id": SLOT, "name": NAME, "description": DESCRIPTION, "category": 5, "element": 1, "tpCost": 38,
        "power": 48, "conditionIdx": 0, "partnerCount": 0, "partner1Param": 0, "partner1Value": 0,
        "partner2Param": 0, "partner2Value": 0, "flags": 0, "growthType": 101,
        "actCode": ACT, "actCodeAlt": 0,
    })
    commands[SLOT] = entry
    kidou = next(p for p in doc["players"] if p.get("unitNo") == KIDOU)
    index = next((i for i in range(4) if kidou[f"learn{i}Command"] in (REPLACED, SLOT)), None)
    if index is None:
        raise ValueError("Kidou no longer has slot for らいおん")
    kidou[f"learn{index}Command"] = SLOT
    kidou[f"learn{index}Level"] = 1
    kidou[f"learn{index}Grade"] = 0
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
    install_composite_cue_bank(SOUND_BANK, SOUND_SPECS)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
