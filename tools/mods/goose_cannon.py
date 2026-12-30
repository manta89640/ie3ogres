#!/usr/bin/env python3
"""Goose Cannon (479). Run with --dry-run for animation PACs only, or without flags for the full move."""

import argparse
import math

import goose_cannon_art as art
import hissatsu_kit as kit
import teach_move as teach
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
from nitro import api, author, model  # noqa: E402

SLOT = 479
ACT = 109870
BLOCK_ACT = ACT + 9
NAME = "グースキャノン"
DESCRIPTION = "[風/かぜ]\u3000ＴＰ４０\u3000[１人/ひとり]\u3000ＳＢ\nディフェンス[技/わざ]"
DEFAULT_PLAYER = 2  # かぜまる (Wind DF/MF on Raimon / Inazuma Japan)
DEFAULT_SLOT = 3    # Replaces slot 3 on Kazemaru
SOUND_BANK = "3D_9870"

KF = 30
SPEED = 0.5
EFCT_HEADER = b"EFCT_20070702" + bytes(19)


def k(seconds):
    return round(seconds * KF)


T_CUT1 = 20 / KF
T_COCK_BACK = 25 / KF
T_COCK_FWD = 33 / KF
T_CUT2 = 44 / KF
T_AIM_LOCK = 54 / KF
T_FIRE = 69 / KF
T_BUTT = 77 / KF
T_CUT3 = 87 / KF
T_IMPACT = 109 / KF
T_CUT4 = 134 / KF
T_OPP_LAND = T_CUT4 + 0.22
T_CUT5 = 159 / KF
AFTER_LEN = 54 / KF
T_BLOCK_END = T_CUT5 + AFTER_LEN
T_SB_END = 136 / KF

SHARED_CUTS = [
    ("00", 0, k(T_CUT1)),
    ("01", k(T_CUT1), k(T_CUT2)),
]
BLOCK_CUTS = [
    ("02", k(T_CUT2), k(T_CUT3)),
    ("03", k(T_CUT3), k(T_CUT4)),
    ("04", k(T_CUT4), k(T_CUT5)),
    ("05", k(T_CUT5), k(T_BLOCK_END)),
]
BLOCK_FRAMES = BLOCK_CUTS[-1][2] + 1

SB_BASE = BLOCK_FRAMES + (BLOCK_FRAMES % 2)
SB_BRANCH_START = k(T_CUT2)


def sb_frame(t):
    return SB_BASE + (k(t) - SB_BRANCH_START)


SB_CUTS = [
    ("02_1", sb_frame(T_CUT2), sb_frame(T_CUT3)),
    ("03_1", sb_frame(T_CUT3), sb_frame(T_SB_END)),
]
ALL_CUTS = SHARED_CUTS + BLOCK_CUTS + SB_CUTS
TOTAL_FRAMES = SB_CUTS[-1][2] + 1

# Clip ends are inclusive. Only the camera has a continuation sample at each cut.
MOTION_CUTS = [(name, start, end if end in (BLOCK_FRAMES - 1, TOTAL_FRAMES - 1) else end - 1)
               for name, start, end in ALL_CUTS]

BALL_RADIUS = 2.0
IMPACT_Z_NORMAL = 96.0
IMPACT_Z_SB = 96.0
IMPACT_Y_SB = 22.0
LAUNCH_DISTANCE = 32.0


def frame_info(f):
    """Return (is_sb, t) where t is logical timeline seconds."""
    if f < SB_BASE:
        return False, f / KF
    return True, (SB_BRANCH_START + f - SB_BASE) / KF


# ---------------------------------------------------------------- defender & Goose kinematics

CAT_SCALE = 0.84
WAIST_REST = 12.48
SEAT_Z = -9.6
ROOT_LEAN = -45.0
GOOSE_SEAT = [11.4, 0., -6.7]
GOOSE_FACING = [-1., 0., .13]


def after_start(is_sb):
    return T_SB_END + 1.0 if is_sb else T_CUT5


def keyed(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = smooth(span(t, t0, t1))
            return lerp3(v0, v1, u) if isinstance(v0, list) else lerp(v0, v1, u)
    return keys[-1][1]


def stance_z(t):
    return lerp(-3.5, 0.0, ease_out(span(t, 0.0, 0.42), 2.4)) if t < T_CUT1 else 0.0


def blown_z(tau):
    if tau < .34:
        return lerp(0., -7.6, smooth(span(tau, .026, .34)))
    return lerp(-7.6, SEAT_Z, ease_out(span(tau, 0.34, 0.62), 2.2))


def is_shoulder_cut(t, is_sb):
    return T_CUT2 <= t < after_start(is_sb)


def pump(t):
    antic = pulse(t, T_COCK_BACK - 0.12, 0.07, 0.07)
    pull = smooth(span(t, T_COCK_BACK - 0.08, T_COCK_BACK)) - smooth(span(t, T_COCK_BACK + 0.08, T_COCK_FWD - 0.05))
    snap = pulse(t, T_COCK_FWD, 0.08, 0.22)
    return pull - 0.25 * antic, snap


def kick(t):
    return pulse(t, T_FIRE + 0.05, 0.04, 0.30)


def salute(t_a):
    """0 dazed, 1 saluting; the hand overshoots the brow a little on the snap."""
    return ease_out(span(t_a, 0.16, 0.34), 2.6)


def dazed(tau):
    return 8.0 * math.sin((tau - 0.36) * 12.0) * smooth(span(tau, 0.34, 0.48))


def torso(t, is_sb, small=0.0, scale=1.0, waist_y=WAIST_REST, hip_y=-1.88):
    """Root, waist, chest and head transforms of the defender, plus the world waist position."""
    up = 1.0 if is_shoulder_cut(t, is_sb) else 0.0
    pull, snap = pump(t)
    if t < T_FIRE:
        heft = (1.0 - ease_out(span(t, 0.0, T_CUT1), 1.9)) if t < T_CUT1 else 0.0
        sh_in = (1.0 - ease_out(span(t, T_CUT2, T_CUT2 + 0.26), 2.0)) if t >= T_CUT2 else 0.0
        pre_hoist = smooth(span(t, T_COCK_FWD + 0.06, T_CUT2)) if T_CUT1 <= t < T_CUT2 else 0.0
        sway = math.sin(t * 7.5)
        yaw = -36.0 * up - 16.0 * heft + 9.0 * pull - 11.0 * snap - 12.0 * pre_hoist + 3.0 * sway
        pitch = 5.0 + 16.0 * heft + 8.0 * pull - 6.0 * snap + 9.0 * sh_in - 6.0 * pre_hoist + 2.5 * sway
        drop = 0.50 + 1.45 * heft + 0.62 * up + 0.55 * sh_in + 0.35 * pull + 0.40 * pre_hoist - small * (0.25 + .50 * up)
        brace = smooth(span(t, T_AIM_LOCK, T_FIRE - .02))
        drop += .85 * brace
        pitch += 10.0 * brace
        root_r = kit.yaw(yaw)
        root_t = [-0.36 * up - small * 0.34 * up, -drop * scale, stance_z(t)]
        return {
            "root_t": root_t, "root_r": root_r, "yaw": yaw,
            "waist_r": author.euler([pitch, -4.0 * up - 6.0 * pull + 4.0 * pre_hoist, 4.0 * up + 5.0 * snap]),
            "chest_r": author.euler([2.0 + 10.0 * heft + 6.0 * pull - 8.0 * pre_hoist, -11.0 * up - 12.0 * pull + 13.0 * snap, 5.0 * up + 3.0 * sway]),
            "head_r": author.euler([6.0 + 10.0 * heft - 10.0 * up + 8.0 * pull - 6.0 * snap - 5.0 * pre_hoist,
                                    46.0 * up + 12.0 * heft + 8.0 * pull, -12.0 * up + 7.0 * snap]),
            "waist_w": add3(apply3([0.0, waist_y, 0.0], root_r), root_t),
        }

    tau = t - T_FIRE
    t_a = t - after_start(is_sb)
    seat_y = 2.25 * scale - 0.93 * hip_y
    lean = keyed(tau, [(0.0, 0.0), (0.14, ROOT_LEAN - 14.0), (0.30, ROOT_LEAN)])
    blast = pulse(t, T_IMPACT + 0.06, 0.05, 0.32)
    blast_wob = math.sin((t - T_IMPACT) * 18.0) * smooth(span(t, T_IMPACT, T_IMPACT + 0.12)) * (1.0 - smooth(span(t, T_CUT4 + 0.25, T_CUT5)))
    if t_a >= 0.0:
        sal = salute(t_a)
        shake_h = 15.0 * math.sin((t_a - 0.04) * 42.0) * pulse(t_a, 0.10, 0.05, 0.08)
        settle_breath = math.sin(t_a * 8.5)
        yaw = lerp(2.0, 14.0, sal) + 3.5 * settle_breath
        pitch = lerp(18.0, 32.0, sal) + 4.0 * pulse(t_a, 0.36, 0.04, 0.12) + 2.5 * settle_breath
        twist, roll = lerp(-6.0, 6.0, sal), lerp(-5.0, 5.0, sal)
        chest = [lerp(2.0, 13.0, sal) - 6.0 * pulse(t_a, 0.34, 0.04, 0.14) + 2.0 * settle_breath, lerp(7.0, -7.0, sal), 3.0 * settle_breath]
        head = [lerp(12.0, -6.0, sal), lerp(8.0, -7.0, sal) + shake_h,
                lerp(dazed(0.46 + t_a), 11.0, smooth(span(t_a, 0.06, 0.34)))]
        waist_w = [0.25 * settle_breath, seat_y + 0.22 * sal, SEAT_Z]
    else:
        wob = math.sin(tau * 11.0) * smooth(span(tau, 0.36, 0.55))
        recover = smooth(span(t, T_CUT4, T_CUT5))
        yaw = keyed(tau, [(0.0, -36.0), (0.28, -22.0), (0.55, -14.0)]) - 10.0 * blast + 8.0 * wob + 14.0 * recover
        pitch = keyed(tau, [(0.0, 12.0), (0.07, 2.0), (0.14, -7.0), (0.30, 8.0), (0.38, 28.0), (0.48, 14.0), (0.60, 21.0)]) - 24.0 * blast + 7.0 * blast_wob + 5.0 * wob + 8.0 * recover
        twist = keyed(tau, [(0.0, -4.0), (0.18, 9.0), (0.36, -6.0), (0.55, 4.0)]) + 14.0 * blast + 6.0 * wob
        roll = keyed(tau, [(0.0, 4.0), (0.18, -9.0), (0.34, 8.0), (0.55, 0.0)]) - 12.0 * blast + 6.0 * blast_wob
        chest = [keyed(tau, [(0.0, 2.0), (0.05, -14.0), (0.18, -6.0), (0.34, 14.0), (0.44, 0.0), (0.56, 7.0)]) - 20.0 * blast + 6.0 * wob + 5.0 * recover,
                 keyed(tau, [(0.0, -11.0), (0.28, -3.0)]) + 12.0 * blast + 6.0 * blast_wob,
                 keyed(tau, [(0.0, 5.0), (0.28, 0.0)]) - 9.0 * blast]
        head = [keyed(tau, [(0.0, -4.0), (0.05, 22.0), (0.20, 6.0), (0.34, -20.0), (0.44, 13.0), (0.56, 5.0)]) + 18.0 * blast + 5.0 * wob,
                keyed(tau, [(0.0, 46.0), (0.22, 14.0), (0.46, 6.0)]) - 12.0 * blast_wob,
                keyed(tau, [(0.0, -12.0), (0.28, 3.0)]) + dazed(tau) + 10.0 * blast]
        h0 = waist_y - (1.77 - 0.75 * small) * scale
        air = span(tau, 0.0, 0.30)
        wy = lerp(h0, seat_y, ease_in(span(tau, 0.03, 0.30), 1.8))
        wy += scale * (0.65 * math.sin(math.pi * air) * (1.0 - air)
                       - 0.45 * pulse(tau, 0.32, 0.015, 0.05) + 0.55 * pulse(tau, 0.40, 0.05, 0.08)
                       + 0.85 * blast + 0.18 * wob)
        wz = blown_z(tau) - 1.45 * blast - 0.35 * smooth(span(t, T_IMPACT, T_CUT4))
        waist_w = [lerp(-0.36, 0.0, air) + 0.45 * blast_wob, wy, wz]
    return {
        "root_t": sub3(waist_w, [0.0, waist_y, 0.0]), "root_r": IDENTITY, "yaw": yaw,
        "waist_r": author.mul3(author.mul3(author.euler([pitch, twist, roll]), author.euler([lean, 0.0, 0.0])), kit.yaw(yaw)),
        "chest_r": author.euler(chest),
        "head_r": author.euler(head),
        "waist_w": waist_w,
    }


def chest_frame(t, is_sb):
    st = torso(t, is_sb)
    return st["waist_w"], author.mul3(author.mul3(st["chest_r"], st["waist_r"]), st["root_r"])


def held_goose_pose(t, is_sb):
    """Goose's torso while carried: chest hold, then braced on the right shoulder for the shot."""
    pull, snap = pump(t)
    rz = stance_z(t)
    if not is_shoulder_cut(t, is_sb):
        heft = 1.0 - ease_out(span(t, 0.0, 0.44), 2.5) if t < T_CUT1 else 0.0
        settle = pulse(t, 0.44, 0.10, 0.16) if t < T_CUT1 else 0.0
        pos = [0.15 + 1.05 * pull - .89 * snap - 0.4 * heft, 15.60 - 1.85 * heft + 0.38 * settle, rz + 5.15 - 0.6 * heft]
        rot = author.euler([-3.0 + 10.0 * heft - 6.0 * pull + 5.0 * snap, 88.0 - 12.0 * heft + 5.0 * pull - 6.0 * snap,
                            4.0 * pull - 3.0 * snap - 6.0 * heft])
        return pos, rot
    sh_in = 1.0 - ease_out(span(t, T_CUT2, T_CUT2 + 0.26), 2.5)
    aim = smooth(span(t, T_CUT2 + 0.10, T_AIM_LOCK))
    brace = pulse(t, T_FIRE - 0.06, 0.18, 0.08)
    load = smooth(span(t, T_AIM_LOCK, T_FIRE - .03))
    pos = [-4.85 - .65 * sh_in, 17.65 + 1.35*sh_in - .40*brace - .65*load, rz + 2.95 + .5*sh_in + .5*load]
    rot = author.euler([lerp(-4.0, -3.5 if is_sb else 6.0, aim) + 8.0 * sh_in, 4.0, -5.0 * sh_in])
    return pos, rot


_CLUTCH = {}


def _relative(pose, t, is_sb):
    origin, frame = chest_frame(t, is_sb)
    return apply3(sub3(pose[0], origin), transpose(frame)), author.mul3(pose[1], transpose(frame))


def hug(t):
    """0 braced on the shoulder, 1 hugged to the chest as the recoil throws the defender back."""
    return smooth(span(t - T_FIRE, 0.04, 0.24)) if t >= T_FIRE else 0.0


def goose_pose(t, is_sb):
    if t < T_FIRE:
        return held_goose_pose(t, is_sb)
    if is_sb not in _CLUTCH:
        shoulder = _relative(held_goose_pose(T_FIRE, is_sb), T_FIRE, is_sb)
        chest = _relative(held_goose_pose(T_CUT1 - 0.01, is_sb), T_CUT1 - 0.01, is_sb)
        _CLUTCH[is_sb] = shoulder, (add3(chest[0], [0.0, 0.4, 1.2]), chest[1])
    shoulder, chest = _CLUTCH[is_sb]
    h = hug(t)
    rel_pos = lerp3(shoulder[0], chest[0], h)
    rel_rot = blend_rotation(shoulder[1], chest[1], h)
    r = kick(t)
    rel_pos = add3(rel_pos, [-0.45 * r, 1.1 * r, -2.4 * r])
    rel_rot = author.mul3(author.euler([-24.0 * r, -5.0 * r, 8.0 * r]), rel_rot)
    origin, frame = chest_frame(t, is_sb)
    return add3(origin, apply3(rel_pos, frame)), author.mul3(rel_rot, frame)


def _attached(parent, local, angles=(0, 0, 0)):
    origin, rotation = parent[:2]
    return (add3(origin, apply3(scale3(local, CAT_SCALE), rotation)),
            author.mul3(author.euler(angles), rotation))


def _frame_neg_z(d, up_hint):
    z = scale3(unit(d), -1.0)
    x = unit(kit.cross(list(up_hint), z))
    return kit.basis(x, kit.cross(z, x), z)


def _frame_neg_y(d, fwd_hint):
    y = scale3(unit(d), -1.0)
    zf = scale3(unit(fwd_hint), -1.0)
    z = unit(sub3(zf, scale3(y, kit.dot(zf, y))))
    return kit.basis(kit.cross(y, z), y, z)


def neck_pose(body, head):
    chest = _attached(body, [0, .36, -2.92])[0]
    nape = _attached(head, [0, -.27, .57])[0]
    axis = sub3(nape, chest)
    return chest, _frame_neg_z(axis, body[1][3:6]), [CAT_SCALE, CAT_SCALE, math.hypot(*axis)]


def planted_paw(origin, target, pole, hind=False):
    knee = [0, -2.45, .55] if hind else [0, -2.60, -.20]
    toes = [0, -2.20, -.90] if hind else [0, -2.05, -.25]
    upper, lower = [CAT_SCALE * math.hypot(*bone) for bone in (knee, toes)]
    delta = sub3(target, origin)
    axis = unit(delta)
    reach = min(math.hypot(*delta), upper + lower)
    along = (upper**2 + reach**2 - lower**2) / (2 * reach)
    bend = unit(sub3(pole, scale3(axis, kit.dot(axis, pole))))
    joint = add3(origin, add3(scale3(axis, along), scale3(bend, math.sqrt(max(0, upper**2 - along**2)))))

    def segment(start, end, bone):
        rest = _frame_neg_y(bone, [0, 0, 1])
        pose = _frame_neg_y(sub3(end, start), pole)
        return start, author.mul3(transpose(rest), pose)

    return segment(origin, joint, knee), segment(joint, target, toes)


GROOM_LONG = .27
GROOM_SHORT = .78
GROOM_FINAL = 1.22


def grooming_dip(age):
    return (pulse(age, GROOM_LONG - .02, .32, .40)
            + .71*pulse(age, GROOM_SHORT - .03, .32, .32)
            + .91*pulse(age, GROOM_FINAL - .02, .30, .36))


def grooming_stroke(age):
    first = smooth(span(age, GROOM_LONG - .04, GROOM_LONG + .33))
    reset = smooth(span(age, .94, 1.26))
    second = smooth(span(age, GROOM_SHORT - .04, GROOM_SHORT + .25))
    last = smooth(span(age, GROOM_FINAL - .04, GROOM_FINAL + .28))
    sweep = first - .82*reset + .65*second - .76*smooth(span(age, 1.60, 1.89)) + .80*last
    for start, duration in ((GROOM_LONG, .29), (GROOM_SHORT, .21), (GROOM_FINAL, .24)):
        u = (age - start) / duration
        if -.40 <= u <= 1.48:
            extend = smooth(span(u, -.40, 0)) - smooth(span(u, 1., 1.48))
            curl = smooth(span(u, .65, 1.30))
            return sweep, extend, curl
    return sweep, 0., 0.


def waist_pose(body, rear):
    loin = _attached(rear, [0, .36, 1.60])[0]
    ribs = _attached(body, [0, .21, -.95])[0]
    axis = sub3(ribs, loin)
    up = add3(body[1][3:6], rear[1][3:6])
    return loin, _frame_neg_z(axis, up), [CAT_SCALE, CAT_SCALE, math.hypot(*axis)]


def grooming_head(parts, seat, age, tuck, dip, sweep, extend, curl):
    body = parts["cat_body"]
    contact = _attached(parts["cat_haunch"], art.under_tail(sweep))[0]
    neck = _attached(body, [0, .20, -3.37])[0]
    arc = pulse(age, .34, .22, .24) + .42*pulse(age, 1.11, .21, .20) + .31*pulse(age, 1.73, .14, .17)
    rest = add3(neck, apply3([.75, .43, 1.72], seat))
    folded = add3(contact, apply3([.49 + .12*sweep, 2.25 - .76*dip,
                                   2.51 + .54*arc - .34*sweep], seat))
    head_pos = lerp3(rest, folded, tuck)
    aim = apply3(sub3(contact, head_pos), transpose(seat))
    turn = smooth(span(age, .08, .56))
    yaw = lerp(62., 163. - math.degrees(math.atan2(aim[0], -aim[2])), turn)
    elevation = math.degrees(math.atan2(aim[1], math.hypot(aim[0], aim[2])))
    pitch = lerp(-18., elevation + 9 + 11*sweep, turn)
    roll = turn*(19 - 19*sweep)
    facing = author.mul3(author.euler([0, 0, roll]), author.euler([pitch, 180 + yaw, 0]))
    head = head_pos, author.mul3(facing, seat)
    parts["cat_neck"] = neck_pose(body, head)
    parts["cat_head"] = head
    closed = age >= .23
    parts["cat_lids"] = head if closed else (*head, [0., 0., 0.])

    mouth = _attached(head, [0, -.96, -2.14])[0]
    stroke = sub3(contact, mouth)
    tongue = _frame_neg_z(stroke, head[1][3:6])
    scale = [CAT_SCALE*(.94 + .42*extend), CAT_SCALE*(.8 + curl)*math.sqrt(extend), math.hypot(*stroke)*extend]
    parts["cat_tongue"] = mouth, tongue, scale if extend else [0., 0., 0.]
    for side, sign in (("l", 1), ("r", -1)):
        swivel = pulse(age, 1.02 if sign > 0 else 1.63, .08, .18)
        parts["cat_ear_" + side] = _attached(head, [1.35*sign, 1.36, -.28],
                                            [9 + 12*dip + 18*swivel, 11*sign*swivel, -sign*(9 + 15*swivel)])


def groom_rig(t, is_sb):
    age = t - after_start(is_sb)
    fwd = unit(GOOSE_FACING)
    right = unit(kit.cross([0, 1, 0], fwd))
    seat = kit.basis(right, [0, 1, 0], fwd)

    def point(x, y, z):
        return add3(GOOSE_SEAT, apply3([x, y, z], seat))

    sweep, extend, curl = grooming_stroke(age)
    dip = grooming_dip(age)
    shoulder = grooming_dip(age - .08)
    settle = smooth(span(age, 0, .32))
    tuck = smooth(span(age, .15, .54))
    relax = smooth(span(age, 1.72, 2.23))
    shift = -.34*settle
    pelvis = author.euler([115 + 6*settle - 3*relax, -146, 0])
    haunch = (point(shift-.10, 3.79, -1.10), author.mul3(pelvis, seat))
    back = author.mul3(kit.yaw(180), author.euler([-5 + 14*tuck + 4*shoulder - 2*relax, 4*tuck, -6*settle]))
    body = (point(shift-.05, 4.17 - .10*tuck - .14*shoulder, -.20), author.mul3(back, seat))
    parts = {"cat_haunch": haunch, "cat_body": body, "cat_waist": waist_pose(body, haunch)}

    lift = smooth(span(age, .09, .47))
    for side, sign in (("l", 1), ("r", -1)):
        front = _attached(body, [sign*1.04, -1.26, -2.55])[0]
        paw = point(-1.12 - sign*1.15, .19, 3.50 + .33*sign)
        elbow = apply3([-1.5, 0, -.41] if sign > 0 else [-.92, 0, -.26], seat)
        parts["cat_leg_f" + side], parts["cat_paw_f" + side] = planted_paw(front, paw, elbow)

        if sign > 0:
            pitch = 81 + 96*lift + 7*pulse(age, .47, .16, .27) + 2*sweep - 5*relax
            hip = _attached(haunch, [-1.62, -.27, 2.46])[0]
            abduct = 34 - 5*lift + 16*pulse(age, .25, .17, .18) - 3*shoulder
            swing = author.mul3(author.euler([-pitch, 0, 0]), seat)
            thigh = (hip, author.mul3(author.euler([0, 0, abduct]), swing))
            flex = smooth(span(age, .19, .56))
            hock = _attached(thigh, [0, -2.45, .55], [-23 - 5*flex - 6*shoulder + 6*relax, 0, -19*flex])
            hind = thigh, hock
        else:
            hip = _attached(haunch, [1.52, -.24, 2.76])[0]
            hind = planted_paw(hip, point(-3.25, .29, 1.51), apply3([-.78, -.46, -.71], seat), True)
        parts["cat_leg_b" + side], parts["cat_paw_b" + side] = hind

    grooming_head(parts, seat, age, tuck, dip, sweep, extend, curl)
    base = _attached(haunch, [0, -.31, 4.52])[0]
    sweep_tail = 8*settle - 5*smooth(span(age, 1.22, 1.78))
    tail = (base, author.mul3(author.euler([16, 137 + sweep_tail, 0]), seat))
    flick = 26*pulse(age, .69, .19, .35) - 22*pulse(age, 1.89, .12, .26)
    parts["cat_tail"] = tail
    parts["cat_tuft"] = _attached(tail, [0, 1.05, 4.60], [-6 - abs(flick)*.4, flick, 0])
    return parts


def goose_rig(t, is_sb):
    if t >= after_start(is_sb):
        return groom_rig(t, is_sb)
    up = 1.0 if is_shoulder_cut(t, is_sb) else 0.0
    pull, snap = pump(t)
    recoil = kick(t)
    tau = t - T_FIRE
    flail = smooth(span(tau, 0.02, 0.10)) * (1.0 - smooth(span(tau, 0.36, 0.60))) if tau > 0 else 0.0
    land = pulse(tau, T_BUTT - T_FIRE + .055, .045, .15)
    wiggle = math.sin(tau * 31.0) * flail
    heft = pulse(t, 0.36, 0.14, 0.22) if t < T_CUT1 else 0.0
    curious = smooth(span(t, .30, .66)) if t < T_CUT2 else 0.
    flick = pulse(t, T_COCK_FWD + 0.04, 0.08, 0.20)
    sh_in = pulse(t, T_CUT2 + 0.14, 0.10, 0.18)

    rack = -1.22 * pull + 1.02 * snap - .56 * recoil
    body = goose_pose(t, is_sb)
    rear = _attached(body, [0.0, 0.45 * pull, rack], [16.0 * pull - 7.0 * snap - 9.0 * recoil + 8.0 * land, 0.0, 0.0])

    if up < 0.5:
        head_x = -6.0 * heft - 12.0 * pull + 10.0 * flick
        head_y = lerp(24.0, 62.0, curious) - 22.0 * pull + 12.0 * flick
        head_z = 14.0 * curious - 18.0 * pull + 8.0 * flick
    else:
        head_x = 8.0 * sh_in + 18.0 * kick(t - 0.04) - 16.0 * flail + 14.0 * land
        head_y = 14.0 - 8.0 * sh_in + 10.0 * wiggle
        head_z = -6.0 * sh_in - 10.0 * recoil + 12.0 * flail
    turn = math.radians(head_y)
    head_pos = [-.74*math.sin(turn), 1.59 + .32*flick - .23*pull - .29*up + .17*land,
                -5.11 - .51*math.cos(turn) + .22*pull + .32*recoil]
    head = _attached(body, head_pos, [head_x, head_y, head_z])
    blink = T_COCK_FWD - .03 <= t < T_COCK_FWD + .07 or T_FIRE - .035 <= t < T_FIRE + .12
    parts = {"cat_body": body, "cat_haunch": rear, "cat_waist": waist_pose(body, rear), "cat_neck": neck_pose(body, head),
             "cat_head": head,
             "cat_lids": head if blink else (*head, [0., 0., 0.]),
             "cat_tongue": (head[0], head[1], [0.0, 0.0, 0.0])}

    brace = pulse(t, T_FIRE, .14, .16)
    for side, sign in (("l", 1), ("r", -1)):
        ear_back = -10*curious + 38*pull + 14*up + max(41*brace, 58*flail) + 16*sh_in
        ear_out = -sign * (0.62 * max(0.0, ear_back) - 6.0 * curious)
        parts["cat_ear_" + side] = _attached(head, [1.35 * sign, 1.36, -0.28], [ear_back, 0.0, ear_out])

        for pair, parent in (("f", body), ("b", rear)):
            hind = pair == "b"
            sway = ((-16.0 * heft if not hind else 18.0 * heft)
                    + ((11.0 * pull - 16.0 * snap) if hind else (-8.0 * pull + 8.0 * snap))
                    + (-21.0 * recoil if hind else -24.0 * recoil) + 14.0 * sh_in
                    + flail * ((-32.0 if hind else 44.0) + 10.0 * wiggle * sign))
            bend = (18.0 + 18.0 * heft + 24.0 * up + (28.0 * pull + 22.0 * snap if hind else 12.0 * pull)
                    + 15.0 * recoil - 19.0 * flail)
            anchor = [sign*1.30, -.47, 2.90] if hind else [sign*1.32, -.62, -2.93]
            spread = sign * (8 + 5*recoil + 24*flail)
            pivot = _attached(parent, anchor)[0]
            swing = author.euler([sway + (-10 if hind else 10), 0, 0])
            abduct = author.euler([0, 0, spread])
            leg = (pivot, author.mul3(author.mul3(abduct, swing), parent[1]))
            knee = [0.0, -2.45, 0.55] if hind else [0.0, -2.60, -0.20]
            parts["cat_leg_" + pair + side] = leg
            parts["cat_paw_" + pair + side] = _attached(leg, knee, [max(0.0, bend) if hind else -max(0.0, bend), 0.0, 0.0])

    tail_lock = smooth(span(t, T_COCK_FWD - 0.05, T_COCK_FWD + 0.07)) - smooth(span(t, T_FIRE, T_FIRE + 0.16))
    tail_angle = 12.0 - 16.0 * heft - 14.0 * pull - 82.0 * tail_lock + 38.0 * recoil - 30.0 * flail
    tail = _attached(rear, [0.0, 0.95, 4.35], [tail_angle, 20.0 * wiggle, 0.0])
    tip = 22*heft - 18*pull + 48*snap + 46*kick(t - .075) + 34*pulse(tau, .44, .09, .16)
    parts["cat_tail"] = tail
    parts["cat_tuft"] = _attached(tail, [0.0, 1.05, 4.6], [tip, 0.0, 0.0])
    return parts


def muzzle_world_pos(t, is_sb):
    return _attached(goose_rig(t, is_sb)["cat_haunch"], [0.0, 0.2, 4.98])[0]


def shell_world_pos(t, is_sb):
    start = muzzle_world_pos(T_FIRE, is_sb)
    target_y = IMPACT_Y_SB if is_sb else BALL_RADIUS + .3
    target_z = IMPACT_Z_SB if is_sb else IMPACT_Z_NORMAL
    end = [0.0, target_y, target_z - BALL_RADIUS]
    u = span(t, T_FIRE, T_IMPACT)
    pos = lerp3(start, end, ease_out(u, 1.12))
    if not is_sb:
        pos[1] += 2.6 * math.sin(math.pi * u)
    return pos


_VOLCANO_CACHE = {}


def _load_volcano(bt):
    if bt not in _VOLCANO_CACHE:
        _VOLCANO_CACHE[bt] = api.motion_json(f"model/char/pcm/pcm1023300{bt}.pac/02.nsbca")["anims"][0]
    return _VOLCANO_CACHE[bt]


def _sample_ch(arr, f_float, default, is_rot=False):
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
    return blend_rotation(arr[f0], arr[f1], u) if is_rot else lerp3(arr[f0], arr[f1], u)


RUN_LOOP = (51.0, 57.0)
RUN_SPEED = 42.0


def run_frame(t, rate):
    phase = (t * 15.0 * rate) % (RUN_LOOP[1] - RUN_LOOP[0])
    return RUN_LOOP[0] + phase


def opponent_volcano_mapping(t):
    """Map the continuous run, launch and landing to Volcano Cut frames with zero treadmill or teleports."""
    if t < T_IMPACT:
        return run_frame(t, 1.0), ("world", 0.0, 99.0 + RUN_SPEED * (T_IMPACT - t))
    if t < T_CUT4:
        tau = t - T_IMPACT
        return lerp(85.0, 90.0, ease_out(span(tau, 0.0, 0.48), 1.6)), ("offset", 0.0, 99.0 - 236.7)
    if t < T_CUT5:
        return lerp(91.0, 108.0, clamp01(span(t, T_CUT4, T_CUT5) / 0.88)), ("offset", -20.7, 8.0 + LAUNCH_DISTANCE)
    return 108.0, ("offset", -20.7, 8.0 + LAUNCH_DISTANCE)


def opp_waist_world_z(t):
    src_f, place = opponent_volcano_mapping(t)
    if place[0] == "world":
        return place[2]
    wt = _sample_ch(_load_volcano(0)["joints"][2].get("t"), src_f, [0.0, 12.0, 200.0])
    return wt[2] + place[2]


def build_opponent_joints(body_nodes, bt):
    """Retargets REAL Level-5 Volcano Cut (pcm102330) 22-joint animation 1:1 for body type `bt`,
    with smooth impact pose blend, Cut 4 crash hair dynamics, and Cut 5 dazed twitch."""
    vol = _load_volcano(bt)
    v_joints = vol["joints"]
    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(BLOCK_FRAMES)], "r": [n["r"]] * BLOCK_FRAMES}
              for n in body_nodes}

    T_HIT_BLEND = 0.14
    for f in range(BLOCK_FRAMES):
        t = f / KF
        src_f, place = opponent_volcano_mapping(t)
        hit_w = smooth(span(t, T_IMPACT, T_IMPACT + T_HIT_BLEND)) if T_IMPACT <= t < T_IMPACT + T_HIT_BLEND else 1.0
        for ji, node in enumerate(body_nodes):
            nm = node["name"]
            vj = v_joints[ji]
            if vj.get("t"):
                pt = _sample_ch(vj["t"], src_f, node["t"], is_rot=False)
                if nm == "waist" and T_IMPACT <= t < T_CUT4:
                    u = span(t, T_IMPACT, T_CUT4)
                    start = _sample_ch(vj["t"], run_frame(T_IMPACT, 1.), node["t"])
                    land = _sample_ch(vj["t"], 91., node["t"])
                    pt = lerp3([0., start[1], 99.], add3(land, [-20.7, 0., 8. + LAUNCH_DISTANCE]), u)
                    pt[1] += 54.0 * u * (1.0 - u)
                elif nm == "waist" and place[0] == "world":
                    pt = [place[1], pt[1], place[2]]
                elif nm == "waist":
                    pt = [pt[0] + place[1], pt[1], pt[2] + place[2]]
                if nm == "waist" and t >= T_CUT5:
                    ta = t - T_CUT5
                    pt = [pt[0], pt[1] + 0.18 * math.sin(ta * 10.0), pt[2]]
                joints[nm]["t"][f] = pt
            if vj.get("r"):
                rot = _sample_ch(vj["r"], src_f, node["r"], is_rot=True)
                if T_IMPACT <= t < T_IMPACT + T_HIT_BLEND:
                    run_r = _sample_ch(vj["r"], run_frame(t, 1.0), node["r"], is_rot=True)
                    rot = blend_rotation(run_r, rot, hit_w)
                if nm == "waist" and T_IMPACT + 0.08 <= t < T_CUT4:
                    flip = -360.0 * ease_out(span(t, T_IMPACT + 0.08, T_CUT4), 1.45)
                    rot = author.mul3(rot, author.euler([flip, 0.0, 0.0]))
                if t >= T_CUT5 and nm in ("chest", "head", "arm1L", "arm1R", "leg2L"):
                    ta = t - T_CUT5
                    tw = math.sin(ta * 11.5) * 9.0
                    if nm == "head":
                        rot = author.mul3(rot, author.euler([tw * 0.8, tw * 1.4, tw * 0.5]))
                    elif nm == "chest":
                        rot = author.mul3(rot, author.euler([tw * 0.9, 0.0, tw * 0.5]))
                    else:
                        rot = author.mul3(rot, author.euler([tw * 1.1, 0.0, 0.0]))
                if nm in ("hailL", "hairR", "hair_buck", "mant1", "mant2"):
                    if T_IMPACT <= t < T_CUT4:
                        gust = 16.0 * math.sin((t - T_IMPACT) * 16.0)
                        rot = author.mul3(rot, author.euler([gust, 0.0, gust * 0.3]))
                    elif T_CUT4 <= t < T_CUT5:
                        crash = 22.0 * pulse(t, T_OPP_LAND + 0.04, 0.08, 0.30)
                        whip = (11.0 + crash) * math.sin((t - T_CUT4) * 14.0)
                        rot = author.mul3(rot, author.euler([whip, 0.0, whip * 0.25]))
                    elif t >= T_CUT5:
                        w = 8.0 * math.sin((t - T_CUT5) * 11.0)
                        rot = author.mul3(rot, author.euler([w, 0.0, 0.0]))
                joints[nm]["r"][f] = rot
    return joints


# ---------------------------------------------------------------- ball trajectory

def ball_track():
    positions, rots, scales = [], [], []
    spin_ang = 0.0
    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)
        if not is_sb:
            if t < T_IMPACT:
                oz = opp_waist_world_z(t)
                lead = 4.6 + 1.6 * (math.sin(t * 11.0) ** 2)
                hop = 0.5 * abs(math.sin(t * 11.0))
                pos = [0.0, BALL_RADIUS + hop, max(IMPACT_Z_NORMAL, oz - lead)]
                spin_ang -= 18.0
                sc = [1.0, 1.0, 1.0]
            elif t < T_CUT5:
                u = span(t, T_IMPACT, T_CUT5)
                z = lerp(IMPACT_Z_NORMAL, 10.0, ease_out(u, 2.35))
                if u < 0.52:
                    y = BALL_RADIUS + 26.0 * math.sin(math.pi * (u / 0.52))
                elif u < 0.80:
                    y = BALL_RADIUS + 7.5 * math.sin(math.pi * ((u - 0.52) / 0.28))
                else:
                    y = BALL_RADIUS + 2.0 * math.sin(math.pi * ((u - 0.80) / 0.20))
                pos = [0.0, y, z]
                spin_ang -= 42.0 * (1.0 - 0.55 * u)
                sc = kit.ball_impact_scale(t, T_IMPACT + 0.02, squash=1.95, stretch=1.50, hold=0.14, launch_dur=0.24, axis="z")
            else:
                u = ease_out(span(t, T_CUT5, T_BLOCK_END), 1.8)
                back = 0.6 * pulse(t, T_CUT5 + 0.45, 0.06, 0.18)
                pos = [lerp(1.0, -4.4, u), BALL_RADIUS, lerp(10.0, -3.0, u) + back]
                spin_ang -= 16.0 * (1.0 - 0.5 * u)
                sc = [1.0, 1.0, 1.0]
        else:
            if t < T_IMPACT:
                u = span(t, T_CUT2, T_IMPACT)
                z = lerp(310.0, IMPACT_Z_SB, ease_in(u, 1.15))
                y = lerp(30.0, IMPACT_Y_SB, u)
                pos = [0.0, y, z]
                spin_ang -= 44.0
                sc = [0.92, 0.92, 1.24]
            else:
                tau = t - T_IMPACT
                z = IMPACT_Z_SB - 52.0 * tau + 6.0 * (1.0 - math.exp(-tau * 9.0))
                y = IMPACT_Y_SB - 5.0 * tau + 2.5 * math.sin(min(tau * 6.0, math.pi))
                pos = [1.5 * math.sin(tau * 3.0), max(BALL_RADIUS, y), z]
                spin_ang -= 36.0
                sc = kit.ball_impact_scale(t, T_IMPACT + 0.02, squash=2.05, stretch=1.55, hold=0.14, launch_dur=0.24, axis="z")
        positions.append(pos)
        rots.append(author.euler([spin_ang % 360.0, 0.0, 0.0]))
        scales.append(sc)
    return positions, rots, scales


def camera_at(f):
    is_sb, t = frame_info(f)

    if t < T_CUT1:
        u = ease_out(span(t, 0.0, T_CUT1), 1.9)
        eye = lerp3([-26.0, 11.8, 37.0], [-14.0, 16.8, 29.5], u)
        look = lerp3([0.8, 13.8, 3.0], [0.2, 16.0, 4.8], u)
        return eye, look

    if t < T_CUT2:
        u_in = ease_out(span(t, T_CUT1, T_COCK_FWD + 0.08), 2.0)
        u_hold = smooth(span(t, T_COCK_FWD + 0.08, T_CUT2))
        eye = lerp3([11.5, 17.8, 26.5], [4.0, 15.6, 22.8], u_in)
        eye = add3(eye, [-2.8 * u_hold, 0.6 * u_hold, -1.6 * u_hold])
        look = lerp3([-.05, 15.9, 5.2], [-.50, 15.9, 5.0], u_in)
        ed1, ld1 = kit.shake_dual(f, k(T_COCK_BACK), 0.9, 0.5, decay=1.8, length=5)
        ed2, ld2 = kit.shake_dual(f, k(T_COCK_FWD), 1.5, 0.9, decay=2.0, length=7)
        eye = add3(add3(eye, ed1), ed2)
        look = add3(add3(look, ld1), ld2)
        return eye, look

    if t < T_CUT3:
        aim = ease_out(span(t, T_CUT2, T_AIM_LOCK), 1.9)
        charge = smooth(span(t, T_AIM_LOCK, T_FIRE))
        eye = lerp3([-14.5, 21.4, -25.0], [-11.5, 19.2, -19.2], aim)
        eye = add3(eye, [0.0, -0.5 * charge, 2.2 * charge])
        look = [-1.6, (20.4 if is_sb else 14.2) - 1.6 * kick(t), lerp(29.0, 44.0, aim)]
        fire = k(T_FIRE) if not is_sb else sb_frame(T_FIRE)
        ed, ld = kit.shake_dual(f, fire, 2.4, 1.5, decay=2.4, length=9)
        eye, look = add3(eye, ed), add3(look, ld)
        if t >= T_FIRE:
            tau = t - T_FIRE
            body = torso(t, is_sb)["waist_w"]
            wide = ease_out(span(tau, 0.0, 0.14), 2.2)
            eye_wide = lerp3(eye, [-16.0, 20.0, -43.0], wide)
            look_wide = lerp3(look, [0.0, 6.6, 6.0], wide)
            centre = [0.0, 0.0, -6.0]
            start = sub3(eye_wide, centre)
            a0, r0 = math.atan2(start[0], start[2]), math.hypot(start[0], start[2])
            a1, r1 = math.atan2(-40.0, 10.0), math.hypot(-40.0, 10.0)
            orbit = smooth(span(tau, 0.16, T_CUT3 - T_FIRE))
            ang, rad = lerp(a0, a1, orbit), lerp(r0, r1, orbit)
            height = lerp(eye_wide[1], 11.0, orbit) - 1.8 * smooth(span(tau, 0.42, T_CUT3 - T_FIRE))
            eye = add3(centre, [rad * math.sin(ang), height, rad * math.cos(ang)])
            eye = add3(eye, [-1.5 * kick(t), 1.0 * kick(t), -2.0 * kick(t)])
            look = lerp3(look_wide, [0.0, 0.7 * body[1] + 3.2, body[2] + 1.5], orbit)
            beat = k(T_BUTT) if not is_sb else sb_frame(T_BUTT)
            ed2, ld2 = kit.shake_dual(f, beat, 2.0, 1.1, decay=2.0, length=8)
            eye, look = add3(eye, ed2), add3(look, ld2)
        return eye, look

    exp_end = T_SB_END + 0.1 if is_sb else T_CUT4
    if t < exp_end:
        imp_z = IMPACT_Z_SB if is_sb else IMPACT_Z_NORMAL
        imp_y = IMPACT_Y_SB if is_sb else 6.5
        if t < T_IMPACT:
            sh = shell_world_pos(t, is_sb)
            ride = add3(sh, [13.0, 1.5, -21.0])
            ride_look = add3(sh, [0.0, 0.2, 6.0])
            frame_it = smooth(span(t, T_IMPACT - 0.30, T_IMPACT))
            eye = lerp3(ride, [40.0, imp_y + 5.0, imp_z - 11.0], frame_it)
            look = lerp3(ride_look, [0.0, imp_y, imp_z], frame_it)
        else:
            u = ease_out(span(t, T_IMPACT, exp_end), 1.65)
            eye = lerp3([40.0, imp_y + 5.0, imp_z - 11.0], [106.0, imp_y + 18.0, imp_z - 74.0], u)
            look = lerp3([0.0, imp_y, imp_z], [0.0, imp_y + 14.0, imp_z + 6.0], u)
            beat = k(T_IMPACT) if not is_sb else SB_BASE + (k(T_IMPACT) - SB_BRANCH_START)
            ed, ld = kit.shake_dual(f, beat, 4.4, 2.4, decay=3.2, length=12)
            eye, look = add3(eye, ed), add3(look, ld)
        return eye, look

    if not is_sb and t < T_CUT5:
        u = ease_out(span(t, T_CUT4, T_CUT5), 1.6)
        eye = lerp3([-34.0, 19.0, 86.0], [-20.0, 9.5, 96.0], u)
        look = lerp3([0.0, 13.5, 102.0], [0.0, 4.2, 112.0], u)
        eye[2] += LAUNCH_DISTANCE
        look[2] += LAUNCH_DISTANCE
        ed, ld = kit.shake_dual(f, k(T_OPP_LAND), 3.2, 1.8, decay=2.2, length=8)
        eye, look = add3(eye, ed), add3(look, ld)
        return eye, look

    t_a = t - after_start(is_sb)
    u = ease_out(span(t_a, 0.0, AFTER_LEN), 1.45)
    eye = lerp3([-6.5, 12.6, 33.0], [4.5, 8.8, 22.8], u)
    look = lerp3([4.7, 8.6, -10.5], [4.2, 8.1, -10.0], u)
    return eye, look


def roll_degrees(f):
    is_sb, t = frame_info(f)
    if t < T_CUT1:
        return lerp(-6.0, -10.5, ease_out(span(t, 0.0, T_CUT1), 1.8))
    if t < T_CUT2:
        return lerp(7.0, 12.0, smooth(span(t, T_CUT1, T_COCK_FWD))) + 3.0 * pulse(t, T_COCK_FWD, 0.04, 0.14)
    if t < T_CUT3:
        base = lerp(-8.0, -12.0, smooth(span(t, T_CUT2, T_FIRE)))
        return lerp(base - 5.5 * kick(t), -6.0, smooth(span(t, T_FIRE + 0.12, T_CUT3)))
    if t < (T_SB_END + 0.1 if is_sb else T_CUT4):
        if t < T_IMPACT:
            return lerp(10.0, 15.0, smooth(span(t, T_CUT3, T_IMPACT)))
        tau = t - T_IMPACT
        return lerp(-15.5, -8.0, smooth(span(tau, 0.0, 0.65))) + 4.5 * math.sin(tau * 42.0) * math.exp(-tau * 4.5)
    if not is_sb and t < T_CUT5:
        return lerp(12.5, 6.0, smooth(span(t, T_CUT4, T_CUT5)))
    t_a = t - after_start(is_sb)
    return lerp(-8.5, -3.5, smooth(span(t_a, 0.0, AFTER_LEN)))


# ---------------------------------------------------------------- defender IK

def body_rig(body_nodes):
    t = {n["name"]: n["t"] for n in body_nodes}
    leg = -t["leg2L"][1] - t["leg3L"][1]
    return {"leg": leg, "waist_y": t["waist"][1], "scale": leg / 8.82}


def cradle(joints, side, f, cat, up):
    sign = 1 if side == "L" else -1
    upper, lower, hand = (joints["arm" + n + side] for n in "123")
    chest = IDENTITY
    for name in ("chest", "waist", "root"):
        chest = author.mul3(chest, joints[name]["r"][f])
    shoulder = kit.world_point(joints, ("arm1" + side, "chest", "waist", "root"), f)
    a = math.hypot(*lower["t"][f])
    b = math.hypot(*hand["t"][f])
    short = clamp01((3.0 - b) / .57)
    if side == "R":
        support = cat["cat_body"]
        grip = [-.31 + .48*up, -1.79 + .10*up, -1.58 + .28*up]
    else:
        support = cat["cat_haunch"]
        grip = [-.31 + .56*up, -1.29, 2.03 - .37*up]
        grip = lerp3(grip, [.54, -1.24, 1.03], short*up)
    palm = unit(lerp3(support[1][3:6], [0., 1., 0.], .49))
    contact = _attached(support, grip)[0]
    carry = apply3([-sign*.44, 0., 1.], chest)
    toward = unit(lerp3(carry, unit(sub3(contact, shoulder)), .63))
    fingers = unit(sub3(toward, scale3(palm, kit.dot(toward, palm))))
    wrist = sub3(contact, add3(scale3(fingers, 1.22), scale3(palm, .42)))

    delta = sub3(wrist, shoulder)
    axis = unit(delta)
    reach = math.hypot(*delta)
    extra = max(0., reach - (a+b-.04))
    shrug = min(extra, .36 + .36*short)
    upper["t"][f] = add3(upper["t"][f], apply3(scale3(axis, shrug), transpose(chest)))
    reach = min(a+b-.02, max(abs(a-b)+.02, reach-shrug))
    run = (a*a + reach*reach - b*b) / (2*reach)
    _, t = frame_info(f)
    brace = 1 - smooth(span(t, T_FIRE + .22, T_FIRE + .48)) if t >= T_CUT2 else 0.
    pole = lerp3([sign*.68, -1., -.30], [-1., 0., -.43] if side == "R" else [1., 0., 1.], brace)
    bend = unit(sub3(pole, scale3(axis, kit.dot(axis, pole))))
    elbow = add3(scale3(axis, run), scale3(bend, math.sqrt(max(0., a*a - run*run))))
    fore = sub3(scale3(axis, reach), elbow)

    def frame(direction, hint):
        x = scale3(unit(direction), sign)
        z = unit(kit.cross(x, hint))
        return kit.basis(x, kit.cross(z, x), z)

    # The hand's flat face is local -Y. Keep it against the coat as the elbow opens.
    cup = .21 + min(.61, extra-shrug)
    hand_rot = frame(add3(fingers, scale3(palm, cup)), scale3(palm, -1.))

    def follow(rotation, segment):
        x = scale3(unit(segment), sign)
        bisector = add3(rotation[:3], x)
        y = sub3(rotation[3:6], scale3(bisector, kit.dot(rotation[3:6], x) / kit.dot(bisector, x)))
        return frame(segment, y)

    lower_rot = follow(hand_rot, fore)
    upper_rot = follow(chest, elbow)
    upper["r"][f] = author.mul3(upper_rot, transpose(chest))
    lower["r"][f] = author.mul3(lower_rot, transpose(upper_rot))
    hand["r"][f] = author.mul3(hand_rot, transpose(lower_rot))


def arm_ik(joints, side, f, target, pole):
    """Two-bone arm IK in world space; the elbow bends toward `pole` and its hinge always opens forward."""
    sign = 1 if side == "L" else -1
    upper, lower, hand = (joints["arm" + n + side] for n in "123")
    chest = IDENTITY
    for name in ("chest", "waist", "root"):
        chest = author.mul3(chest, joints[name]["r"][f])
    shoulder = kit.world_point(joints, ("arm1" + side, "chest", "waist", "root"), f)
    delta = sub3(target, shoulder)
    axis = unit(delta)
    a = math.hypot(*lower["t"][f])
    b = math.hypot(*hand["t"][f]) + min(1.0, 0.32 * a)
    reach = min(a + b - 0.02, max(abs(a - b) + 0.02, math.hypot(*delta)))
    run = (a * a + reach * reach - b * b) / (2 * reach)
    side_dir = unit(sub3(pole, scale3(axis, kit.dot(pole, axis))))
    elbow = add3(scale3(axis, run), scale3(side_dir, math.sqrt(max(0.0, a * a - run * run))))
    fore = sub3(scale3(axis, reach), elbow)
    hinge = kit.cross(unit(elbow), unit(fore))
    if math.hypot(*hinge) < 1e-3:
        hinge = kit.cross(unit(elbow), side_dir)
    hinge = unit(hinge)

    def frame(direction, y):
        vx = scale3(unit(direction), sign)
        vy = unit(sub3(y, scale3(vx, kit.dot(y, vx))))
        return kit.basis(vx, vy, kit.cross(vx, vy))

    u_rot = frame(elbow, hinge)
    if kit.dot(unit(fore), apply3([0.0, 0.0, 1.0], u_rot)) < 0:
        u_rot = frame(elbow, scale3(hinge, -1.0))
        hinge = scale3(hinge, -1.0)
    l_rot = frame(fore, hinge)
    upper["r"][f] = author.mul3(u_rot, transpose(chest))
    lower["r"][f] = author.mul3(l_rot, transpose(u_rot))
    hand["r"][f] = IDENTITY


def leg_ik(joints, side, f, ankle, knee_dir, foot_rot):
    """Two-bone leg IK in world space: the knee juts toward `knee_dir`, the foot takes the world rotation."""
    thigh, shin, foot = (joints[part + side] for part in ("leg1", "leg2", "leg3"))
    waist = author.mul3(joints["waist"]["r"][f], joints["root"]["r"][f])
    hip = kit.world_point(joints, ("leg1" + side, "waist", "root"), f)
    upper, lower = -shin["t"][f][1], -foot["t"][f][1]
    delta = sub3(ankle, hip)
    axis = unit(delta)
    reach = min((upper + lower) * 0.999, max(abs(upper - lower) + 0.05, math.hypot(*delta)))
    run = (upper * upper + reach * reach - lower * lower) / (2 * reach)
    out = unit(sub3(knee_dir, scale3(axis, kit.dot(knee_dir, axis))))
    knee = add3(scale3(axis, run), scale3(out, math.sqrt(max(0.0, upper * upper - run * run))))
    shin_vec = sub3(scale3(axis, reach), knee)

    x = unit(kit.cross(out, axis))

    def frame(bone):
        y = scale3(unit(bone), -1.0)
        return kit.basis(x, y, kit.cross(x, y))

    thigh_w, shin_w = frame(knee), frame(shin_vec)
    thigh["r"][f] = author.mul3(thigh_w, transpose(waist))
    shin["r"][f] = author.mul3(shin_w, transpose(thigh_w))
    foot["r"][f] = author.mul3(foot_rot, transpose(shin_w))


def build_defender_joints(body_nodes):
    rig = body_rig(body_nodes)
    joints = {n["name"]: {"t": [list(n["t"]) for _ in range(TOTAL_FRAMES)], "r": [n["r"]] * TOTAL_FRAMES}
              for n in body_nodes}
    scale = rig["scale"]
    small = clamp01((4.25 - joints["arm1L"]["t"][0][1]) / 0.47)
    hip = {s: joints["leg1" + s]["t"][0] for s in "LR"}
    ankle_h = rig["waist_y"] + hip["L"][1] - rig["leg"]

    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)
        up = 1.0 if is_shoulder_cut(t, is_sb) else 0.0
        st = torso(t, is_sb, small, scale, rig["waist_y"], hip["L"][1])
        joints["root"]["t"][f] = st["root_t"]
        joints["root"]["r"][f] = st["root_r"]
        joints["waist"]["r"][f] = st["waist_r"]
        joints["chest"]["r"][f] = st["chest_r"]
        joints["head"]["r"][f] = st["head_r"]
        tau = t - T_FIRE
        t_a = t - after_start(is_sb)
        body_yaw = kit.yaw(st["yaw"])
        ww = st["waist_w"]

        for side, sign in (("L", 1), ("R", -1)):
            stand = [hip[side][0] + sign * (0.58 + 0.82 * up) - 0.36 * up, ankle_h, 0.25 + sign * 2.22 * up]
            stand_rot = kit.yaw(12 * sign - 16 * up)
            if t < T_FIRE:
                foot = add3(stand, [0.0, 0.0, stance_z(t)])
                root = joints["root"]["r"][f]
                kit.place_foot(joints, side, f, apply3(sub3(foot, joints["root"]["t"][f]), transpose(root)), 1.0,
                               author.mul3(stand_rot, transpose(root)))
                continue
            seat_fwd = 7.7 if side == "L" else 8.5
            seat = add3([ww[0], 0.6 * ankle_h, ww[2]], apply3([sign * 1.25 * scale, 0.0, seat_fwd * scale], body_yaw))
            seat_rot = author.mul3(author.euler([-68.0, 0.0, 0.0]), kit.yaw(st["yaw"] + 16 * sign))
            seat_knee = apply3([sign * 0.45, 1.0, 0.25], body_yaw)
            if t_a >= 0.0:
                ankle, foot_rot, knee_dir = seat, seat_rot, seat_knee
            else:
                air = add3(ww, apply3([sign * 1.0 * scale, 0.4 * scale, 6.4 * scale], body_yaw))
                air_rot = author.mul3(author.euler([-38.0, 0.0, 0.0]), kit.yaw(st["yaw"] + 10 * sign))
                release = .025 if side == "L" else .09
                u1 = smooth(span(tau, release, release + .14))
                u2 = ease_in(span(tau, .23, .35 + .022 * sign), 1.6)
                ankle = lerp3(lerp3(stand, air, u1), seat, u2)
                ankle[1] += scale * 0.9 * pulse(tau, 0.41 + 0.03 * sign, 0.05, 0.09)
                foot_rot = blend_rotation(blend_rotation(stand_rot, air_rot, u1), seat_rot, u2)
                knee_dir = unit(lerp3(apply3([sign * 0.2, 0.15, 1.0], body_yaw), seat_knee, u1))
            leg_ik(joints, side, f, ankle, knee_dir, foot_rot)

        if t_a < 0.0:
            cat = goose_rig(t, is_sb)
            grip = up * (1.0 - hug(t))
            joints["chest"]["t"][f] = [-.32*small*grip, .67*small*grip, .21*small*grip]
            for side in "LR":
                cradle(joints, side, f, cat, grip)
        else:
            sal = salute(t_a)
            head_w = ("head", "chest", "waist", "root")
            brow = kit.world_point(joints, head_w, f, [-2.9 * scale, 1.7 * scale, 2.4 * scale])
            knee = kit.world_point(joints, ("leg2R", "leg1R", "waist", "root"), f, [0.0, 0.6, 0.6])
            arc = apply3([-2.4 * scale, 1.2 * scale, 1.6 * scale], body_yaw)
            target = add3(lerp3(knee, brow, sal), scale3(arc, math.sin(math.pi * sal)))
            target = add3(target, scale3(apply3([0.0, 0.0, 0.6 * scale], body_yaw), pulse(t_a, 0.47, 0.02, 0.10)))
            arm_ik(joints, "R", f, target, apply3([-1.0, lerp(-0.6, 0.7, sal), lerp(0.4, 0.3, sal)], body_yaw))
            prop = add3([ww[0], 0.55, ww[2]], apply3([3.2 * scale, 0.0, -3.4 * scale], body_yaw))
            arm_ik(joints, "L", f, prop, apply3([0.7, 0.0, -1.0], body_yaw))

        flutter = (
            6.0 * math.sin(t * 14.0)
            + 14.0 * pump(t)[1]
            + 28.0 * kick(t - 0.04)
            + 20.0 * pulse(tau, T_BUTT - T_FIRE + 0.04, 0.03, 0.14)
            + 28.0 * pulse(t, T_IMPACT + 0.06, 0.05, 0.30)
        )
        for name in ("hailL", "hairR", "hair_buck", "mant1", "mant2"):
            if name in joints:
                joints[name]["r"][f] = author.mul3(joints[name]["r"][f], author.euler([flutter, 0.0, 0.0]))
    return joints


def build_motion_pacs():
    # 1. Camera pac
    rig_nodes = kit.node_list("model/pac/cmr/cmr10993000.pac/00.nsbmd")
    cmr_nsbmd = (DATA / "model" / "pac" / "cmr" / "cmr10993000.pac" / "00.nsbmd").read_bytes()
    cmr_nsbca = kit.camera_nsbca(rig_nodes, ALL_CUTS, camera_at, roll_degrees)
    cmr_clips = []
    pos = 0
    for nn, s, e in ALL_CUTS:
        length = (e - s) + 1
        cmr_clips.append((f"{nn[:2]}_cm{nn[2:]}", pos, pos + length - 1))
        pos += length
    cmr_name = f"cmr{ACT * 100}.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "cmr" / cmr_name,
        [("00.nsbmd", cmr_nsbmd), ("01.nsbca", cmr_nsbca), ("02.ctb", kit.clip_table(cmr_clips, SPEED))],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "cmr" / "pack.json", [{"code": ACT * 100, "file": cmr_name}])

    # 2. Ball pac
    ball_nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    bal_pos, bal_rot, bal_sc = ball_track()
    ball_joints = []
    for node in ball_nodes:
        if node["name"] == "waist":
            ball_joints.append({"t": bal_pos, "r": bal_rot, "s": bal_sc})
        else:
            ball_joints.append({"t": [node["t"]] * TOTAL_FRAMES, "r": [node["r"]] * TOTAL_FRAMES})
    bal_nsbca = author.build_nsbca("bal", TOTAL_FRAMES, ball_joints)
    bal_clips = [(f"{nn[:2]}_bl{nn[2:]}", s, e) for nn, s, e in MOTION_CUTS]
    bal_name = f"bal{ACT}01.pac"
    kit.write_pac(
        DATA / "model" / "pac" / "bal_pac" / bal_name,
        [("00.bin", b""), ("01.ctb", kit.clip_table(bal_clips, SPEED)), ("02.nsbca", bal_nsbca),
         ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
    )
    kit.add_pack_entries(DATA / "model" / "pac" / "bal_pac" / "pack.json", [{"code": ACT * 100 + 1, "file": bal_name}])

    # 3. Player motion pacs (body types 0=M, 1=L, 2=S)
    pcm_entries = []
    for bt in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{bt:02}00.nsbmd")
        df_j = build_defender_joints(nodes)
        at_j = build_opponent_joints(nodes, bt)
        combined = []
        for n in nodes:
            nm = n["name"]
            combined.append({
                "t": df_j[nm]["t"] + at_j[nm]["t"],
                "r": df_j[nm]["r"] + at_j[nm]["r"],
            })
        pcm_nsbca = author.build_nsbca("pcm", TOTAL_FRAMES + BLOCK_FRAMES, combined)
        clips = []
        for nn, s, e in MOTION_CUTS:
            clips.append((f"{nn[:2]}_df_s0{nn[2:]}", s, e))
        for nn, s, e in MOTION_CUTS:
            if s < BLOCK_FRAMES:
                clips.append((f"{nn}_at_s0", TOTAL_FRAMES + s, TOTAL_FRAMES + e))
        pname = f"pcm{ACT}{bt:02d}.pac"
        kit.write_pac(
            DATA / "model" / "char" / "pcm" / pname,
            [("00.bin", b""), ("01.ctb", kit.clip_table(clips, SPEED)), ("02.nsbca", pcm_nsbca),
             ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")],
        )
        pcm_entries.append({"code": ACT * 100 + bt, "file": pname})
    kit.add_pack_entries(DATA / "model" / "char" / "pcm" / "pack.json", pcm_entries)


# ---------------------------------------------------------------- 3D effect pacs

class Track:
    def __init__(self, name, max_alpha=31):
        self.name = name
        self.max_alpha = max_alpha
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

    clips = [(f"{nn[:2]}_ef{nn[2:]}", s // step, e // step) for nn, s, e in MOTION_CUTS]
    fname = f"eff{ACT * 100 + slot_num}.pac"
    kit.write_pac(
        DATA / "effect3d" / "eff" / fname,
        [("00.efct", EFCT_HEADER), ("01.nsbmd", nsbmd_bytes), ("02.ctb", kit.clip_table(clips, ef_speed)),
         ("03.nsbca", nsbca_bytes), ("04.nsbma", nsbma_bytes), ("05.bin", b""), ("06.bin", b"")],
    )
    return {"code": ACT * 100 + slot_num, "file": fname}


def build_level5_explosion_pac(slot_num, eyes, step=2):
    """Retarget the Fake Bomber effect with double-sided, camera-facing cards."""
    import struct
    src = DATA / "effect3d" / "eff" / "eff10232001.pac"
    dec = model.decode((src / "01.nsbmd").read_bytes())
    mdl = dec["models"][0]
    mdl_name = mdl["name"]

    for mat in mdl["materials"]:
        rec = bytearray(mat["record"])
        poly = struct.unpack_from("<I", rec, 12)[0]
        poly = (poly & ~(3 << 6)) | (3 << 6)
        struct.pack_into("<I", rec, 12, poly)
        mat["record"] = bytes(rec)
    nsbmd_bytes = model.build(dec)
    node_names = [n["name"] for n in mdl["nodes"]]
    mat_names = [m["name"] for m in mdl["materials"]]

    idxs = list(range(0, TOTAL_FRAMES, step))
    nframes = len(idxs)
    ef_speed = SPEED / step

    # Default all nodes hidden at origin (except root `out` and parent `_10_bom` at identity!)
    jt = {nm: [[0.0, 0.0, 0.0] for _ in range(nframes)] for nm in node_names}
    jr = {nm: [IDENTITY] * nframes for nm in node_names}
    js = {nm: [[0.0, 0.0, 0.0] for _ in range(nframes)] for nm in node_names}
    for parent_nm in ("out", "_10_bom"):
        js[parent_nm] = [[1.0, 1.0, 1.0] for _ in range(nframes)]

    ma = {nm: [0] * nframes for nm in mat_names}


    smoke_nodes = [
        ("_21_smo_21", "Material426", (-26.0, 14.0, -14.0), 0.00),
        ("_22_smo_22", "Material425", ( 28.0, 16.0, -10.0), 0.04),
        ("_23_smo_23", "Material1",   (-32.0, 12.0,  18.0), 0.08),
        ("_24_smo_24", "Material5",   ( 30.0, 13.0,  22.0), 0.06),
        ("_25_smo_25", "Material2",   ( -8.0, 32.0, -22.0), 0.10),
        ("_26_smo_26", "Material6",   ( 14.0, 28.0,  24.0), 0.02),
        ("_27_smo_27", "Material427", (  0.0, 44.0,   4.0), 0.12),
    ]

    rot_xz_to_xy = author.euler([90.0, 0.0, 0.0])

    for k_i, f in enumerate(idxs):
        is_sb, t = frame_info(f)
        eye = eyes[f]


        exp_end = T_SB_END + 0.1 if is_sb else T_CUT4
        if T_IMPACT <= t < exp_end:
            dt = t - T_IMPACT
            cz = IMPACT_Z_SB if is_sb else IMPACT_Z_NORMAL
            by = IMPACT_Y_SB if is_sb else 0.0

            if dt < .08:
                u = dt / .08
                p = [0., by + (0 if is_sb else 3.), cz]
                s_fl = .17
                jt["_40_flash_26"][k_i] = p
                jr["_40_flash_26"][k_i] = kit.billboard(p, eye, u * 70.0)
                js["_40_flash_26"][k_i] = [s_fl, s_fl, s_fl]
                ma["Material437"][k_i] = round(31.0 * (1.0 - u) ** 1.15)

            # Fiery ground-blast glow scorching the turf (`_00_ref_22` -> Material436)
            if not is_sb and dt < 1.45:
                u = dt / 1.45
                s_rf = lerp(.5, 3.9, ease_out(u, 2.0))
                jt["_00_ref_22"][k_i] = [0.0, 1.0, cz]
                jr["_00_ref_22"][k_i] = IDENTITY
                js["_00_ref_22"][k_i] = [s_rf, 1.0, s_rf]
                ma["Material436"][k_i] = round(30.0 * clamp01((1.0 - u) * 1.5))

            center = by if is_sb else 4.
            fire_specs = [
                ("_30_expls_25", "explosion_fire5", ( 0., center, cz), 0.00, 1.05, 3.45,  22.0),
                ("_20_expls_24", "explosion_fire6", (-6., center + 9., cz + 4.), 0.06, .45, 2.25, -28.0),
                ("_10_expls_23", "explosion_fire7", (  2., center + 16., cz - 2.), 0.12, .38, 2.0,  18.0),
            ]
            for nm, mat_nm, pos0, delay, s0, s1, spin_rate in fire_specs:
                age = dt - delay
                if age >= 0.0:
                    u = clamp01(age / (1.60 if is_sb else 1.45))
                    eu = ease_out(u, 2.2)
                    p = [pos0[0], pos0[1] + 10.0 * eu, pos0[2]]
                    sc = lerp(s0, s1, ease_out(age/.66, 2.1))
                    jt[nm][k_i] = p
                    jr[nm][k_i] = author.mul3(rot_xz_to_xy, kit.billboard(p, eye, spin_rate * age))
                    js[nm][k_i] = [sc, sc, sc]
                    ma[mat_nm][k_i] = round(31.0 * clamp01(1.36 - 1.62*u))


            for idx_s, (nm, mat_nm, (vx, vy, vz), delay) in enumerate(smoke_nodes):
                age = dt - delay
                if age >= 0.0:
                    u = clamp01(age / (1.65 if is_sb else 1.48))
                    eu = ease_out(u, 1.7)
                    p = [vx * (0.4 + 1.4 * eu), by + vy * (0.35 + 1.2 * eu), cz + vz * (0.4 + 1.4 * eu)]
                    sc = lerp(.22, 1.95, eu)
                    jt[nm][k_i] = p
                    jr[nm][k_i] = kit.billboard(p, eye, (idx_s * 50 + age * 40) % 360)
                    js[nm][k_i] = [sc, sc, 1.0]
                    ma[mat_nm][k_i] = round(24.0 * clamp01(age / 0.16) * clamp01((1.0 - u) * 1.45))

        elif T_BUTT - 0.01 <= t < T_CUT3:
            age = t - (T_BUTT - 0.01)
            u = clamp01(age / 0.42)
            eu = ease_out(u, 1.8)
            for idx_s, (nm, mat_nm, dx, dz) in enumerate([
                ("_21_smo_21", "Material426", -4.5, -1.0),
                ("_22_smo_22", "Material425", 4.5, -2.0),
                ("_23_smo_23", "Material1", 0.0, -4.0),
                ("_24_smo_24", "Material5", -1.5, 2.5),
            ]):
                p = [dx * (0.3 + eu), 1.2 + 2.6 * eu, -8.2 + dz * (0.3 + eu)]
                sc = lerp(0.55, 1.45, eu)
                jt[nm][k_i] = p
                jr[nm][k_i] = kit.billboard(p, eye, idx_s * 70 + age * 60)
                js[nm][k_i] = [sc, sc, 1.0]
                ma[mat_nm][k_i] = round(26.0 * clamp01(age / 0.06) * (1.0 - u))

        elif not is_sb and T_OPP_LAND <= t < T_CUT5:
            age = t - T_OPP_LAND
            u = clamp01(age / 0.85)
            eu = ease_out(u, 1.8)
            for idx_s, (nm, mat_nm, dx, dz) in enumerate([
                ("_21_smo_21", "Material426", -8.0, -4.0),
                ("_22_smo_22", "Material425",  8.0,  2.0),
                ("_23_smo_23", "Material1",    0.0,  8.0),
            ]):
                p = [dx * (0.3 + eu), 2.8 + 4.5 * eu, 105.0 + LAUNCH_DISTANCE + dz * (0.3 + eu)]
                sc = lerp(1.0, 2.4, eu)
                jt[nm][k_i] = p
                jr[nm][k_i] = kit.billboard(p, eye, idx_s * 70 + age * 40)
                js[nm][k_i] = [sc, sc, 1.0]
                ma[mat_nm][k_i] = round(26.0 * (1.0 - u))

    joints = [{"t": jt[nm], "r": jr[nm], "s": js[nm]} for nm in node_names]
    nsbca_bytes = author.build_nsbca(mdl_name, nframes, joints)

    def const(v):
        return {"info": 0x2000 | nframes, "const": v}

    mats = [{
        "name": nm,
        "diffuse": const(0x7FFF),
        "ambient": const(0x7FFF),
        "specular": const(0),
        "emission": const(0),
        "alpha": {"info": nframes, "data": ma[nm]},
    } for nm in mat_names]
    nsbma_bytes = nsbma.encode({
        "format": "nsbma", "version": 1,
        "anims": [{"name": mdl_name, "frames": nframes, "flag": 1, "materials": mats}],
    })

    clips = [(f"{nn[:2]}_ef{nn[2:]}", s // step, e // step) for nn, s, e in MOTION_CUTS]
    fname = f"eff{ACT * 100 + slot_num}.pac"
    kit.write_pac(
        DATA / "effect3d" / "eff" / fname,
        [("00.efct", EFCT_HEADER), ("01.nsbmd", nsbmd_bytes), ("02.ctb", kit.clip_table(clips, ef_speed)),
         ("03.nsbca", nsbca_bytes), ("04.nsbma", nsbma_bytes), ("05.bin", b""), ("06.bin", b"")],
    )
    return {"code": ACT * 100 + slot_num, "file": fname}


def build_effect_pacs():
    eyes = [camera_at(f)[0] for f in range(TOTAL_FRAMES)]
    entries = []

    cat = {name: Track(name) for name in goose_rig(0, False)}
    cat_smoke = Track("cat_smoke", 24)
    shadow = Track("cat_shadow", 13)
    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)
        if is_sb or not (T_CUT4 <= t < T_CUT5):
            rig = goose_rig(t, is_sb)
            for name, pose in rig.items():
                cat[name].show(f, pose[0], pose[1], pose[2] if len(pose) > 2 else CAT_SCALE)

        if not is_sb and t >= T_CUT5:
            shadow.show(f, add3(GOOSE_SEAT, [-1.10, .12, .06]), author.euler([-90, 0, 0]))

        if not is_sb and t >= T_CUT5 + 0.08:
            age = t - (T_CUT5 + 0.08)
            muz = _attached(rig["cat_haunch"], [-.45, -.70, 4.32])[0]
            s_pos = [muz[0] + 0.35 * math.sin(age * 4.0), muz[1] + 2.6 + 2.8 * age, muz[2]]
            al = 22.0 * clamp01(age / 0.18) * clamp01(1.0 - max(0.0, age - 0.65) / 0.55)
            if al > 1.0:
                cat_smoke.show(f, s_pos, kit.billboard(s_pos, eyes[f], 6.0 * math.sin(age * 3.0)),
                               [.78 + .35*age, .84 + .52*age, 1.0], al)

    entries.append(write_effect_pac(
        1, "goose_cat", art.build_cat_pac_nsbmd(),
        [*cat.values(), shadow, cat_smoke],
        step=1,
    ))


    sh_body = Track("shell_body", 31)
    sh_jacket = Track("shell_jacket", 25)
    wakes = [Track(f"shell_wake{i}", 25) for i in (1, 2, 3)]
    muz_star = Track("muzzle_star", 30)
    muz_cone = Track("muzzle_cone", 27)
    ch_ring1 = Track("charge_ring1", 25)
    ch_ring2 = Track("charge_ring2", 25)
    xhair = Track("crosshair", 28)
    sb_cone = Track("sb_streak1", 26)
    sb_ring = Track("sb_streak2", 25)
    wind_blast = Track("wind_blast_ring", 27)
    clods = [Track(f"turf_{i}") for i in range(len(art.TURF_VELOCITIES))]

    for f in range(TOTAL_FRAMES):
        is_sb, t = frame_info(f)
        eye = eyes[f]

        # Crisp Wind glint right at Goose's rear on shotgun lock-forward (NO shell falling on the floor!)
        if T_COCK_FWD <= t < T_COCK_FWD + 0.30:
            u = span(t, T_COCK_FWD, T_COCK_FWD + 0.30)
            muz = muzzle_world_pos(t, is_sb)
            ch_ring1.show(f, muz, kit.billboard(muz, eye, u * 160.0), 0.45 + 0.95 * u, 24.0 * (1.0 - u))


        if T_CUT2 + 0.12 <= t < T_FIRE:
            u = span(t, T_CUT2 + 0.12, T_FIRE)
            muz = muzzle_world_pos(t, is_sb)
            ch_ring1.show(f, muz, kit.billboard(muz, eye, u * 360.0), lerp(1.9, 0.40, u), 23.0 * math.sin(math.pi * u) ** 0.5)
            ch_ring2.show(f, muz, kit.billboard(muz, eye, -u * 480.0), lerp(1.4, 0.25, ease_in(u, 1.5)), 21.0 * clamp01(u * 2.0))

            if t >= T_CUT2 + 0.22:
                u_x = ease_out(span(t, T_CUT2 + 0.22, T_AIM_LOCK), 2.5)
                if is_sb:
                    u_b = span(t, T_CUT2, T_IMPACT)
                    tgt = [0.0, lerp(30.0, IMPACT_Y_SB, u_b), lerp(310.0, IMPACT_Z_SB, ease_in(u_b, 1.15))]
                else:
                    oz = opp_waist_world_z(t)
                    tgt = [0.0, BALL_RADIUS + 2.0, max(IMPACT_Z_NORMAL, oz - 5.0)]
                sc_x = lerp(3.6, 2.5 if is_sb else 1.55, u_x) * (1.0 + 0.18 * pulse(t, T_AIM_LOCK, 0.04, 0.10))
                xhair.show(f, tgt, kit.billboard(tgt, eye, lerp(90.0, 0.0, u_x)), sc_x, 27.0 * clamp01((t - (T_CUT2 + 0.22)) / 0.14))


        if T_FIRE <= t < T_FIRE + 0.36:
            u = span(t, T_FIRE, T_FIRE + 0.36)
            muz = muzzle_world_pos(T_FIRE, is_sb)
            dir_v = unit(sub3([0.0, IMPACT_Y_SB if is_sb else 4.0, IMPACT_Z_SB if is_sb else IMPACT_Z_NORMAL], muz))
            rot_aim = kit.aim(dir_v)
            muz_star.show(f, muz, kit.billboard(muz, eye, u * 150.0), lerp(1.2, 3.0, ease_out(u, 2.5)), 30.0 * (1.0 - u) ** 1.15)
            muz_cone.show(f, muz, rot_aim, [lerp(0.9, 2.1, u), lerp(0.9, 2.1, u), lerp(1.0, 2.4, u)], 26.0 * (1.0 - u) ** 1.2)


        # Keep the final shell key at contact so interpolation never pulls it below the pitch.
        if T_FIRE <= t <= T_IMPACT:
            spos = shell_world_pos(t, is_sb)
            snext = shell_world_pos(min(T_IMPACT, t + 0.02), is_sb)
            dir_v = unit(sub3(snext, shell_world_pos(max(T_FIRE, t - .02), is_sb)))
            rot_s = author.mul3(author.euler([0.0, 0.0, (t - T_FIRE) * 760.0]), kit.aim(dir_v))
            sc_sh = 1.18 if t >= T_CUT3 else 0.92
            sh_body.show(f, spos, rot_s, sc_sh, 31)
            sh_jacket.show(f, spos, rot_s, [sc_sh * 1.05, sc_sh * 1.05, sc_sh * 1.35], 24)
            for idx, wk in enumerate(wakes):
                lag = 0.05 + idx * 0.08
                if t - T_FIRE > lag:
                    wpos = shell_world_pos(t - lag, is_sb)
                    wsc = 0.65 + 0.42 * idx
                    wk.show(f, wpos, kit.aim(dir_v), [wsc, wsc, 1.0], 23 - idx * 5)


        if is_sb and T_CUT2 <= t < T_IMPACT:
            u_b = span(t, T_CUT2, T_IMPACT)
            bpos = [0.0, lerp(30.0, IMPACT_Y_SB, u_b), lerp(310.0, IMPACT_Z_SB, ease_in(u_b, 1.15))]
            rot_in = author.mul3(author.euler([0.0, 0.0, t * 840.0]), kit.aim([0.0, -0.04, -1.0]))
            sb_cone.show(f, bpos, rot_in, [1.65, 1.65, 2.3], 25)
            sb_ring.show(f, add3(bpos, [0.0, 0.0, 4.0]), kit.aim([0.0, 0.0, -1.0]), 1.75, 23)


        if T_IMPACT <= t < T_IMPACT + 1.05:
            u = span(t, T_IMPACT, T_IMPACT + 1.05)
            cz = IMPACT_Z_SB if is_sb else IMPACT_Z_NORMAL
            cy = IMPACT_Y_SB if is_sb else 2.2
            s_w = lerp(.25, 2.35, ease_out(u, 2.0))
            rot_w = author.euler([-16.0 if is_sb else 0.0, -u * 140.0, 0.0])
            wind_blast.show(f, [0.0, cy, cz], rot_w, [s_w, 1.0, s_w], 27.0 * (1.0 - u) ** 1.15)
            if u < .53:
                ring = [0., cy, cz]
                ch_ring1.show(f, ring, kit.billboard(ring, eye, -240*u),
                              lerp(.6, 12., ease_out(u/.53, 1.8)), 25*(1 - u/.53))

        if not is_sb and T_IMPACT <= t < T_CUT4:
            for i, (track, velocity) in enumerate(zip(clods, art.TURF_VELOCITIES)):
                age = t - T_IMPACT - .02*i
                if age < 0:
                    continue
                x, y, z = scale3(velocity, age)
                height = y - 84*age**2
                if height > 0:
                    spin = author.euler([age*(430 + i*70), i*61, -age*560])
                    track.show(f, [x, height, IMPACT_Z_NORMAL + z], spin, min(.85 + .14*i, height))

    entries.append(write_effect_pac(
        2, "goose_shell", art.build_shell_pac_nsbmd(),
        [sh_body, sh_jacket] + wakes + [muz_star, muz_cone, ch_ring1, ch_ring2, xhair, sb_cone, sb_ring, wind_blast] + clods,
        step=2,
    ))


    entries.append(build_level5_explosion_pac(3, eyes, step=2))

    kit.add_pack_entries(DATA / "effect3d" / "eff" / "pack.json", entries)


SHARED_CUES = [
    ("01", T_COCK_BACK, "cock_back"),
    ("01", T_COCK_FWD, "cock_fwd"),
    ("02", T_AIM_LOCK, "aim_lock"),
    ("02", T_FIRE, "cannon_fire"),
    ("02", T_FIRE, "shell_fly"),
    ("02", T_BUTT, "butt_thud"),
    ("03", T_IMPACT, "explosion"),
]
BLOCK_CUES = SHARED_CUES + [
    ("04", T_OPP_LAND, "opp_splat"),
    ("05", T_CUT5 + .26, "salute_ting"),
    ("05", T_CUT5 + GROOM_LONG, "groom_long"),
    ("05", T_CUT5 + GROOM_SHORT, "groom_short"),
]
SOUND_INDEX = {name: i for i, name in enumerate(dict.fromkeys(cue[2] for cue in BLOCK_CUES), 1)}


def _cue_events(cut_nn, cut_start_t, cues):
    events = []
    for cut, time, name in cues:
        if cut != cut_nn[:2]:
            continue
        # The impact flash starts on the shake tick, one tick ahead of the motion sample.
        tick = round((time - cut_start_t) * KF / SPEED)
        if name != "explosion":
            tick += 1
        events.append((tick, f"play_se 2, {SOUND_INDEX[name]} &"))
    return events


def _format_at_frames(events):
    return "".join(f"        at_frame {tick} {{\n            {stmt}\n        }}\n"
                   for tick, stmt in sorted(events, key=lambda x: x[0]))


# ---------------------------------------------------------------- Act Scripts (Normal Block & Shoot Block)

def block_act_script():
    cut_starts = {"00": 0.0, "01": T_CUT1, "02": T_CUT2, "03": T_CUT3, "04": T_CUT4, "05": T_CUT5}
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
    load_ball 0, 1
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
    nameplate_create 0, L2, L6
    nameplate_show 1
    setup_end &
    set &L5, sub(op_4005("05_cm"), 12)
    fade_in 1 &"""]

    for nn, _, _ in SHARED_CUTS + BLOCK_CUTS:
        body = [
            f'            play_player_clip L1, 0, "{nn}_at_s0" &',
            f'            play_player_clip L2, 0, "{nn}_df_s0" &',
            f'            play_ball_clip 0, "{nn}_bl" &',
            f'            play_effect_clip 1, "{nn}_ef", 2 &',
            f'            play_effect_clip 2, "{nn}_ef", 2 &',
            f'            play_effect_clip 3, "{nn}_ef", 2 &',
            f'            op_3048 "{nn}_cm" &',
        ]
        ev = _cue_events(nn, cut_starts[nn], BLOCK_CUES)
        if nn == "00":
            body += [
                "            op_3083 L1, 0, 0 &",
                "            op_3081 0, 0 &",
            ]
            ev.append((8, "move_sprite 0, 128, 162, 18"))
        elif nn == "02":
            body += ["            op_3083 L1, 0, 1 &", "            op_3081 0, 1 &"]
            fire_tick = round((T_FIRE - T_CUT2) * KF / SPEED)
            ev.append((fire_tick, "set_effect_mode 0, 4 &"))
            ev.append((fire_tick, 'play_effect_clip 0, "00", 1 &'))
            ev.append((fire_tick, "op_3077 1 &"))
        elif nn == "03":
            body.append("            set_effect_mode 0, 0 &")
            imp_tick = round((T_IMPACT - T_CUT3) * KF / SPEED)
            ev.append((imp_tick, "op_3077 1 &"))
        elif nn == "05":
            ev.append((6, "move_sprite 0, -104, 162, 14"))
        extras = _format_at_frames(ev)
        if nn == "05":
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
    cut_starts = {"00": 0.0, "01": T_CUT1, "02_1": T_CUT2, "03_1": T_CUT3}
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
    load_ball 0, 1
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
    set &L4, sub(op_4005("03_cm_1"), 12)
    fade_in 1 &"""]

    for nn, _, _ in SHARED_CUTS + SB_CUTS:
        base, suf = nn[:2], nn[2:]
        body = [
            f'            play_player_clip L1, 0, "{base}_df_s0{suf}" &',
            f'            play_ball_clip 0, "{base}_bl{suf}" &',
            f'            play_effect_clip 1, "{base}_ef{suf}", 2 &',
            f'            play_effect_clip 2, "{base}_ef{suf}", 2 &',
            f'            play_effect_clip 3, "{base}_ef{suf}", 2 &',
            f'            op_3048 "{base}_cm{suf}" &',
        ]
        ev = _cue_events(nn, cut_starts[nn], SHARED_CUES)
        if nn == "00":
            body.append("            op_3081 0, 0 &")
            ev.append((8, "move_sprite 0, 128, 162, 18"))
        elif nn == "02_1":
            body.append("            op_3081 0, 1 &")
            fire_tick = round((T_FIRE - T_CUT2) * KF / SPEED)
            ev.append((fire_tick, "set_effect_mode 0, 4 &"))
            ev.append((fire_tick, 'play_effect_clip 0, "00", 1 &'))
            ev.append((fire_tick, "op_3077 1 &"))
        elif nn == "03_1":
            body.append("            set_effect_mode 0, 0 &")
            imp_tick = round((T_IMPACT - T_CUT3) * KF / SPEED)
            ev.append((imp_tick, "op_3077 1 &"))
            ev.append((imp_tick - 12, "move_sprite 0, 128, 135, 12"))
            ev.append((imp_tick + 4, "move_sprite 1, 48, 157, 10"))
        extras = _format_at_frames(ev)
        if nn == "03_1":
            extras += "        at_frame L4 {\n            fade_out 1\n        }\n"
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
        if eq(op_4003(L1), 1) {
            play_se 0, 31 &
        }
        else 1 {
            play_se 0, 32 &
        }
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
# (glyphs, banner_src, banner_cols, plate_src, plate_cols):
# 146 グレネードショット, 113 スーパースキャン, 453 ゴッドキャノン
LETTERS = [
    ("グ",       146, (5, 25),   146, (8, 16)),
    ("ー",       146, (57, 74),  113, (17, 24)),
    ("ス",       113, (8, 27),   113, (8, 17)),
    ("キャノン", 453, (58, 130), 453, (30, 65)),
]
BANNER_GAPS = [1, 1, 1]
PLATE_GAPS = [1, 1, 1]


def build_name_images():
    banner_glyphs = [kit.cut_glyph(BANNERS / f"mbv_c{bsrc:03d}.png", kit.BANNER_INK, *bcols)
                     for _, bsrc, bcols, _, _ in LETTERS]
    plate_glyphs = [kit.cut_glyph(PLATES / f"mbd_c{psrc:08d}.png", kit.PLATE_INK, *pcols)
                    for _, _, _, psrc, pcols in LETTERS]

    banner = BANNERS / f"mbv_c{SLOT:03d}.png"

    kit.banner_png(banner, BANNERS / "mbv_c208.png", banner_glyphs, BANNER_GAPS)
    banner.with_suffix(".json").write_text((BANNERS / "mbv_c208.json").read_text())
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


# ---------------------------------------------------------------- Hissatsu command registration

def add_hissatsu(player_arg=None):
    game = GameData()
    doc = game.load()
    commands = doc["commands"]
    target = commands[SLOT]
    if target["actCode"] != ACT and (target["name"] or target["category"] or target["actCode"]):
        raise ValueError(f"command {SLOT} is already occupied")
    template = commands[133]  # スピニングカット (solo Wind Block + Shoot Block template)
    entry = dict(template)
    entry.update({
        "id": SLOT,
        "name": NAME,
        "description": DESCRIPTION,
        "category": 6,        # Block / Defense
        "element": 1,         # 風 (Wind)
        "tpCost": 40,
        "power": 52,
        "conditionIdx": 0,    # No restrictions
        "partnerCount": 0,    # Solo
        "partner1Param": 0,
        "partner1Value": 0,
        "partner2Param": 0,
        "partner2Value": 0,
        "flags": 2,           # Shoot Block (block move)
        "growthType": 202,    # 真 growth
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

    build_motion_pacs()
    build_effect_pacs()
    if args.dry_run:
        print("animation pacs written")
        return

    written = add_hissatsu(args.player)
    build_name_images()
    art.install_sound_bank(DATA / "sound", SOUND_BANK, SOUND_INDEX, T_IMPACT - T_FIRE)
    save_scripts()
    print(f"{NAME}: hissatsu {SLOT}, act {ACT} / {BLOCK_ACT}; data written: {', '.join(written)}")


if __name__ == "__main__":
    main()
