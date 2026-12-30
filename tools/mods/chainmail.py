"""チェインメイル, a lofted one-two with a chain-bound defender."""

from math import pi, sin, sqrt
from typing import ClassVar

import chainmail_sfx as sfx
import hissatsu_kit as kit
import midgame_shops
from field_moves import GLYPHS, Move, body, lettering, rig, run
from gamedata import GameData
from hissatsu_kit import add3, cross, lerp3, pulse, scale3, span, sub3, unit
from nitro.author import euler, mul3
from zeal_beyond import TOE_LENGTH, ramp

NAME = "チェインメイル"
SLOT, ACT, MANUAL = 509, 109570, 876
CHIP, CLAP, TUG, TRAP = 24, 48, 78, 111
OPEN_HANDS = CLAP + 7
PASS, TAKE, FALL, END = 139, 151, 218, 249
START = [-1.8, 2.16, -24.76]
CUSHION = [-9, 2.35, 39]
RELAY = [-6.9, 2.15, 45.9]
RETURN = [10, 2.14, 43]
DEFENDER = [0, 0, 5]
LEFT, RIGHT, CINCH = 175, 189, 204


def face(joints, name, f, angles, weight=1):
    rotations = joints[name]["r"]
    rotations[f] = kit.blend_rotation(rotations[f], euler(angles), weight)


def clap(j, size, f, side, sign, weight):
    upper, lower, hand = (j[part + side] for part in ("arm1", "arm2", "arm3"))
    shoulder = upper["t"][f]
    a, b = abs(lower["t"][f][0]), abs(hand["t"][f][0])
    wind = ramp(f, CLAP - 14, CLAP - 5)
    strike = span(f, CLAP - 6, CLAP) ** 2
    rebound = ramp(f, OPEN_HANDS, OPEN_HANDS + 5)
    drive = ramp(f, OPEN_HANDS + 2, OPEN_HANDS + 10)
    reach = a + b
    ready = [
        shoulder[0] + sign * a * (0.45 + 0.82 * wind),
        shoulder[1] - a * (1.08 - 0.73 * wind) + sign * 0.38,
        reach * (0.66 - 0.23 * wind),
    ]
    impact = [sign * 0.35, shoulder[1] - a * 0.29 + (-1.3, -2.45, 1.32)[size], reach * 0.59]
    target = lerp3(ready, impact, strike)
    target[0] += sign * (0.52 * a * rebound + 0.72 * a * drive)
    target[1] -= a * (0.13 * rebound + drive * (0.7 + 0.45 * sign))
    target[2] -= a * (drive * (0.75 + 0.64 * sign) - 0.16 * pulse(f, CLAP - 2, 3, 2))
    delta = sub3(target, shoulder)
    length = sqrt(kit.dot(delta, delta))
    along = (a * a - b * b + length * length) / (2 * length)
    direction = unit(delta)
    bend = unit(cross(cross(direction, [sign * (0.75 + 0.72 * strike), -1, -0.24]), direction))
    elbow = add3(scale3(direction, along), scale3(bend, sqrt(max(0, a * a - along * along))))
    parent = kit.IDENTITY
    fingers = [-sign * (0.44 * (1 - strike) + 0.015), 0.49 + 0.52 * wind + 0.42 * strike - drive, 1]
    for bone, vector in ((upper, elbow), (lower, sub3(delta, elbow)), (hand, fingers)):
        axis = scale3(unit(vector), sign)
        z = unit(cross(axis, [0, 1, 0] if bone is not hand else [-1, 0, 0]))
        basis = kit.basis(axis, cross(z, axis), z)
        bone["r"][f] = kit.blend_rotation(bone["r"][f], kit.author.mul3(basis, kit.transpose(parent)), weight)
        parent = basis


def clear_turf(j, size, first, last):
    for side in "LR":
        foot = "leg3" + side
        for f in range(first, last):
            ankle = kit.world_point(j, [foot, "leg2" + side, "leg1" + side, "waist"], f)
            _, shin = kit.leg_frames(j, side, f)
            sole = mul3(j[foot]["r"][f], shin)
            toe = sole[6:9]
            floor = (0.84 - ankle[1]) / TOE_LENGTH[size]
            if toe[1] < floor and abs(toe[2]) < 0.69 and (f < 17 or f > 145):
                j["waist"]["t"][f][1] += (floor - toe[1]) * TOE_LENGTH[size]
                continue
            if toe[1] < floor:
                forward = scale3(unit([toe[0], 0, toe[2]]), sqrt(1 - floor * floor))
                forward[1] = floor
                axis = unit(cross(sole[3:6], forward))
                j[foot]["r"][f] = mul3(kit.basis(axis, cross(forward, axis), forward), kit.transpose(shin))


def kick(j, size, f, beat, weight, plant, strike, scoop):
    t = f - beat
    load = ramp(t, -12, -4)
    drive = ramp(t, -6, 2)
    turn = ramp(t, -4, 4)
    follow = ramp(t, 0, 7)
    length = (1, 0.84, 0.66)[size]
    h = rig(size)[2]["t"][1]
    height = h - (1.26 + 0.88 * load - 1.17 * drive - 0.13 * follow - 0.55 * pulse(t, 0, 4, 4)) * length
    height += 0.4 * length * follow
    hip = [0.2 + 0.33 * load - 0.72 * turn, height, length * (-1.35 + 2.0 * drive + 0.7 * follow)]
    j["waist"]["t"][f] = lerp3(j["waist"]["t"][f], hip, weight)
    twist = -26 * load + (39 if scoop else 46) * drive + 6 * follow
    lean = 10 + 8 * load - (34 if scoop else 12) * drive + 9 * follow
    face(j, "waist", f, [lean, twist, 8 * load - 3 * follow], weight)
    face(j, "chest", f, [7 - 8 * turn + 12 * follow, 43 * load - 86 * turn, -4 + 10 * load - 19 * follow], weight)
    face(j, "head", f, [12 - 34 * follow if scoop else 19 - 15 * drive, -12 * load + 14 * turn, -7], weight)
    arms = ramp(t, -3, 5)
    face(j, "arm1L", f, [0, -61 * load + 102 * arms, -34 + 29 * load - 14 * arms], weight)
    face(j, "arm1R", f, [0, -49 * load + 106 * arms, 56 - 36 * load + 14 * arms], weight)
    face(j, "arm2L", f, [0, -37 + 16 * arms, -11], weight)
    face(j, "arm2R", f, [0, 27 + 29 * arms, 8], weight)
    lag = pulse(t, 4, 5, 8)
    for part in ("hair_buck", "hailL", "hairR", "mant1"):
        face(j, part, f, [14 * lag, -18 * lag, 5 * lag], weight)
    kit.place_foot(j, "L", f, plant, weight, kit.yaw(12 if scoop else -13))
    toe_yaw = 0 if scoop else -19
    contact = sub3(strike, kit.apply3([0, 0, TOE_LENGTH[size]], kit.yaw(toe_yaw)))
    if t == 0:
        if scoop:
            contact[2] += (0.3, 0.2, -0.05)[size]
            contact[0] += 0.35 if size == 2 else 0
        kit.place_foot(j, "R", f, contact, 1, euler([-3 if scoop else 0, toe_yaw, 0]))
        return
    if t < 0:
        whip = ramp(t, -6, 0)
        extend = ramp(t, -3, 0)
        thigh = 6 + 12 * load - 61 * whip
        knee = 94 + 20 * load - 68 * extend + 11 * pulse(t, -3, 3, 2)
        ankle = 18 * load - 45 * whip + 14 * extend
        splay = -12 + 5 * whip if scoop else -21 + 14 * whip
        foot_yaw = toe_yaw * whip
    else:
        rise = kit.ease_out(span(t, 0, 7), 1.68)
        relax = ramp(t, 6, 15)
        thigh = -39 - (57 if scoop else 37) * rise + 29 * relax
        knee = 41 - 27 * rise + 33 * relax
        ankle = -9 + (42 if scoop else 36) * rise - 25 * relax
        splay = -8 + (6 if scoop else 14) * rise
        foot_yaw = toe_yaw * (1 - rise)
    upper = euler([thigh, 0, splay])
    hip_turn = mul3(upper, kit.transpose(j["waist"]["r"][f]))
    for joint, target in (("leg1R", hip_turn), ("leg2R", euler([knee, 0, 0])), ("leg3R", euler([ankle, foot_yaw, 0]))):
        channel = j[joint]["r"]
        if 0 < t < 3:
            target = kit.blend_rotation(channel[beat], target, 0.61 if t == 1 else 0.94)
        channel[f] = kit.blend_rotation(channel[f], target, weight)


def attacker(size):
    j = body(size, END)
    height = j["waist"]["t"][0][1]
    for f in range(END):
        if f < 67:
            stride = span(f, 57, 67)
            z = -32.5 - 1.72 * max(0, 18 - f) + 5 * stride**2
            run(j, size, f, f - 7 if f < 40 else f - 57, 2 * stride**2, z)
            weight = ramp(f, 10, 18)
            if not weight:
                continue
            plant = [2.05, 1.78, 1.55]
            kick(j, size, f, CHIP, weight, plant, [-1.8, 1.9, 6.68], True)
            if f < 30:
                continue
            settle = ramp(f, 30, 42)
            spring = ramp(f, OPEN_HANDS, 64)
            rest = height - (0.19, 0.24, 0.34)[size]
            hip = [0.3 - 0.55 * settle, rest - 0.46 * pulse(f, 40, 5, 7) - 1.24 * spring, 2.56 + 0.46 * spring]
            j["waist"]["t"][f] = lerp3(j["waist"]["t"][f], hip, settle)
            face(j, "waist", f, [3 + spring * 10, -6, 0], settle)
            face(
                j,
                "chest",
                f,
                [
                    -8 + 12 * pulse(f, CLAP + 1, 6, 10) + spring * 20,
                    6 + 13 * pulse(f, 41, 8, 7) - 14 * spring,
                    -4 * pulse(f, 42, 7, 6),
                ],
                settle,
            )
            face(j, "head", f, [-12 + 5 * spring, 3, 0], settle)
            kit.place_foot(j, "L", f, plant, 1, kit.yaw(12))
            kit.place_foot(j, "R", f, [-2.23, 1.78, 3.85], settle, kit.yaw(-6))
            for side, sign in (("L", 1), ("R", -1)):
                clap(j, size, f, side, sign, ramp(f, 30, 39))
            if f >= 59:
                run_out = ramp(f, 59, 67)
                jog(j, size, f, f - 57, run_out)
            continue
        u = span(f, 67, TAKE)
        x = 2 + 10 * ramp(f, 67, 102)
        z = -27.5 + 66.5 * (0.65 * u + 0.35 * u * u) + max(0, f - TAKE) * 1.18
        run(j, size, f, 10 + (f - 67) * 72 / (TAKE - 67), x, z)
        j["root"]["r"][f] = kit.yaw(24 * pulse(f, 84, 18, 18))
        receive = pulse(f, TAKE, 6, 7)
        face(j, "head", f, [8, -38, 0], pulse(f, 144, 32, 19))
        face(j, "chest", f, [11, -24, 6], receive)
        foot = [-1.25, 2.14, RETURN[2] - z - 2.5 + 1.65 * ramp(f, TAKE, TAKE + 4)]
        kit.place_foot(j, "R", f, foot, receive, kit.yaw(-42))
    clear_turf(j, size, 8, 68)
    clear_turf(j, size, TAKE - 7, TAKE + 8)
    return j


def jog(j, size, f, phase, weight):
    moving = body(size, 1)
    run(moving, size, 0, phase, 0, 0)
    for key, node in j.items():
        if key != "root":
            for channel, blend in (("t", lerp3), ("r", kit.blend_rotation)):
                node[channel][f] = blend(node[channel][f], moving[key][channel][0], weight)


def partner(size):
    j = body(size, END)
    pivot = [-12.55, 0, 42.9]
    plant = [2.05, 1.78, 1.7]
    for f in range(END):
        open_up = ramp(f, TRAP + 1, PASS - 6)
        depart = ramp(f, PASS + 5, PASS + 21)
        heading = 177 - 77 * open_up - 94 * depart
        turn = kit.yaw(heading)
        base = sub3(pivot, kit.apply3([plant[0], 0, plant[2]], turn))
        base[2] += 0.72 * max(0, 105 - f)
        base[0] += 4 * depart
        base[2] += max(0, f - PASS - 9) * 1.06
        run(j, size, f, f - 94 if f < PASS else f - PASS + 2, base[0], base[2], reverse=True)
        j["root"]["r"][f] = turn
        if f < 96 or depart == 1:
            continue
        land = ramp(f, 96, 105)
        cushion = pulse(f, TRAP + 2, 9, 13)
        h = rig(size)[2]["t"][1]
        j["waist"]["t"][f] = lerp3(j["waist"]["t"][f], [0.45, h - 0.82 - 1.12 * cushion, 0.64 * cushion], land)
        face(j, "waist", f, [5 + 12 * cushion, 8 - 20 * open_up, 7], land)
        face(j, "chest", f, [6 + 5 * cushion, -17 - 18 * open_up, 4], land)
        face(j, "head", f, [-30 + 38 * ramp(f, 99, 112), -8 - 19 * open_up, -3], land)
        for side, sign in (("L", 1), ("R", -1)):
            face(j, "arm1" + side, f, [0, sign * 14 - 23 * open_up, sign * (-31 + 17 * cushion)], land)
            face(j, "arm2" + side, f, [0, -sign * 32, 0], land)
        kit.place_foot(j, "L", f, plant, land, kit.yaw(-13))
        tuck = ramp(f, TRAP - 2, TRAP + 9)
        foot = [-1.48 - 0.89 * tuck, 1.82 + (1.24 if size != 2 else 0.72) * cushion, 1.7 + 1.6 * cushion - 3.55 * tuck]
        kit.place_foot(j, "R", f, foot, land, euler([10 * cushion, -13 * open_up, 0]))
        if f >= 120:
            contact = kit.apply3(sub3(RELAY, base), kit.transpose(turn))
            contact[1] = 1.9
            contact[2] -= 1.97
            kick(j, size, f, PASS, ramp(f, 120, 132), plant, contact, False)
        if depart:
            jog(j, size, f, f - PASS + 2, depart)
    clear_turf(j, size, 96, 162)
    return j


def defender(size):
    j = body(size, END)
    h = j["waist"]["t"][0][1]
    for f in range(END):
        crouch = pulse(f, 69, 13, 8)
        strain = pulse(f, TUG, 6, 12) + 0.4 * pulse(f, 94, 7, 8)
        rebound = pulse(f, 86, 7, 9)
        twist = ramp(f, 88, 118)
        struggle = pulse(f, 136, 14, 11) - 0.76 * pulse(f, 151, 8, 10)
        look = ramp(f, 51, 72) - ramp(f, 94, 123)
        notice = ramp(f, 149, 163)
        drop = ramp(f, RIGHT, RIGHT + 6)
        slam = span(f, CINCH + 3, FALL) ** 2
        bounce = pulse(f, FALL + 3, 3, 6) + 0.24 * pulse(f, FALL + 11, 3, 5)
        wrench = pulse(f, LEFT - 5, 6, 6)
        resist = pulse(f, LEFT + 10, 7, 6)
        heave = pulse(f, CINCH - 4, 7, 6)
        left = pulse(f, LEFT + 3, 3, 10)
        right = pulse(f, RIGHT + 3, 3, 9)
        pull = left - right
        brace = pulse(f, CINCH, 8, 4)
        j["root"]["t"][f] = DEFENDER
        j["root"]["r"][f] = kit.yaw(180)
        length = (1, 0.84, 0.58)[size]
        rest = (0.2, 0.2, 0.51)[size]
        load = 0.92 * abs(struggle) + 1.6 * wrench + 1.44 * resist
        height = h - length * (rest + 4 * crouch - 0.09 * strain + 2.7 * rebound + load)
        height = kit.lerp(height, h - length * 4.4, drop) + length * (
            -2.0 * left - 1.26 * right + 1.8 * heave + 0.5 * brace
        )
        height = kit.lerp(height, 3.82, slam) + 1.24 * bounce + 1.7 * pulse(f, FALL - 7, 5, 4)
        travel = length * (-1.3 * crouch + 0.4 * strain + drop * 0.6 - 1.1 * brace) + slam * (h - 3.8)
        shift = 1.87 * pull - 1.15 * wrench - 1.35 * resist + 1.14 * struggle + 0.82 * heave
        j["waist"]["t"][f] = [length * shift, height, travel]
        face(
            j,
            "waist",
            f,
            [5 + 16 * crouch - 7 * strain + 16 * drop + 49 * slam - 17 * brace, 11 * twist * (1 - drop), -14 * pull],
        )
        face(
            j,
            "chest",
            f,
            [
                9
                + 12 * struggle
                + 22 * crouch
                - 27 * strain
                + 9 * rebound
                - 18 * twist
                + notice * 22
                + 7 * slam
                - 6 * bounce
                + 12 * wrench
                - 24 * resist
                - 29 * heave
                + 10 * pulse(f, CINCH + 3, 4, 6),
                (42 * twist - 41 * notice) * (1 - drop) + 22 * wrench - 27 * resist + 23 * heave - 16 * pull,
                6 * strain - 21 * pull + 12 * struggle + 17 * wrench + 19 * resist - 13 * heave,
            ],
        )
        glance = pulse(f, LEFT - 2, 11, 10) - pulse(f, RIGHT - 1, 7, 9)
        face(
            j,
            "head",
            f,
            [
                -48 * look + 10 * crouch + 16 * notice - 34 * slam - 23 * resist - 31 * heave + 11 * brace,
                22 * (twist - notice) + 22 * slam + 31 * glance - 17 * heave,
                9 * pull - 12 * resist,
            ],
        )
        for side, sign in (("L", 1), ("R", -1)):
            lock = LEFT if sign > 0 else RIGHT
            reach = ramp(f, lock - 5, lock + 1)
            recoil = pulse(f, lock + 2, 2, 8)
            kit.place_foot(j, side, f, [sign * 2.5, 1.76, 0], 1, kit.yaw(sign * 11))
            fall = ramp(f, FALL - 11, FALL - 1)
            if fall:
                upper = mul3(euler([74, sign * 4, sign * 6]), kit.transpose(j["waist"]["r"][f]))
                leg = j["leg1" + side]["r"]
                leg[f] = kit.blend_rotation(leg[f], upper, fall)
                knee = j["leg2" + side]["r"]
                face(j, "leg2" + side, f, [35 - 14 * ramp(f, FALL - 5, FALL) + 14 * bounce, 0, 0], fall)
                knee[f] = mul3(euler([47 * pulse(f, FALL - 6, 4, 5), 0, 0]), knee[f])
                pitch = -56 + 124 * ramp(f, FALL - 7, FALL - 2)
                face(j, "leg3" + side, f, [pitch, sign * 5, 0], ramp(f, FALL - 12, FALL - 8))
            haul = pulse(f, lock + 9, 6, 7)
            guard = pulse(f, LEFT + 5, 9, 9) if side == "R" else pulse(f, RIGHT + 4, 6, 7)
            fight = pulse(f, 145 + sign * 6, 11, 11) + pulse(f, 168 - sign * 2, 9, 7)
            catch = ramp(f, CINCH + (3 if side == "L" else 6), FALL - 2)
            elbow = 32 + 27 * strain - 22 * reach + 61 * haul + 53 * guard + 45 * fight + 38 * brace
            lift = -57 + 67 * strain + 15 * crouch + 28 * reach - 27 * recoil + 49 * guard + 21 * fight
            swing = 38 * crouch - 34 * strain - 20 * reach - 18 * guard + 25 * haul + sign * 23 * struggle
            face(
                j,
                "arm1" + side,
                f,
                [
                    0,
                    sign * kit.lerp(swing, -12 + 22 * slam, catch),
                    sign * kit.lerp(lift, -18 - 31 * slam, catch),
                ],
            )
            face(
                j,
                "arm2" + side,
                f,
                [0, -sign * kit.lerp(elbow, 32 + 16 * slam, catch), sign * (12 + 29 * haul + 16 * guard)],
            )
            face(j, "arm3" + side, f, [0, sign * (14 * haul + 20 * catch), -sign * (24 * guard + 17 * fight)])
    return j


class Chainmail(Move):
    frame_ticks = 16 / 11
    slot, act = SLOT, ACT
    cast = (("L1", 0, "_at_s0"), ("L2", 0, "_at_s1"), ("L3", 0, "_df_s0"))
    CUTS = (("00", 0, 34), ("01", 35, 59), ("02", 60, 98), ("03", 99, 131), ("04", 132, 163), ("05", 164, END - 1))
    FRAMES = END
    hit, release, banner = CLAP, 191, 35
    EFFECTS: ClassVar = {1: (1,), 2: (2, 3, 4, 5), 3: (5,), 4: (5,)}
    bank, sounds = sfx.BANK, sfx.SOUNDS
    cues = (
        (2, "step"),
        (10, "run"),
        (17, "plant"),
        (CHIP, "chip"),
        (38, "swing"),
        (CLAP, "clap"),
        (52, "spark"),
        (62, "run"),
        (68, "plant"),
        (72, "loose"),
        (TUG, "jerk"),
        (86, "step"),
        (94, "run"),
        (102, "step"),
        (TRAP, "trap"),
        (119, "run"),
        (125, "loose"),
        (130, "plant"),
        (PASS, "pass"),
        (145, "run"),
        (148, "step"),
        (TAKE, "trap"),
        (159, "plant"),
        (164, "drag"),
        (LEFT, "lock"),
        (181, "drag"),
        (RIGHT, "jerk"),
        (195, "haul"),
        (CINCH, "lock"),
        (208, "drag"),
        (FALL, "ground"),
        (FALL + 3, "rattle"),
    )

    def __init__(self):
        self.players = (attacker, partner, defender)

    def player(self, size, index):
        joints = self.players[index](size)
        palms = []
        for f in range(END):
            spread = ramp(f, 26, 36) - ramp(f, 55, 65) if index == 0 else 0
            palms.append([1 + 0.37 * spread, 1 - 0.46 * spread, 1])
        for side in "LR":
            joints["arm3" + side]["s"] = palms
        return joints

    def ball(self, f):
        if f < CHIP:
            return add3(START, [0, 0.27 * abs(sin(pi * f / 8)), -0.88 * max(0, 17 - f) - 0.32 * (CHIP - f)])
        if f <= TRAP:
            u = span(f, CHIP, TRAP)
            u += 0.065 * sin(2 * pi * u) + 0.085 * kit.ease_out(span(f, CHIP, CHIP + 5), 2) * (1 - u) ** 3
            return add3(lerp3(START, CUSHION, u), [3 * sin(pi * u), 112 * u * (1 - u), 0])
        if f <= PASS:
            u = span(f, TRAP, PASS)
            return add3(
                lerp3(CUSHION, RELAY, kit.ease_out(u, 1.55)), [-1.1 * sin(pi * u), 1.08 * pulse(f, 116, 5, 7), 0]
            )
        if f <= TAKE:
            return lerp3(RELAY, RETURN, self.return_progress(f))
        u = span(f, TAKE, TAKE + 10)
        return [10 + 2 * u, 2.14 + 0.4 * sin(pi * u), 43 + (f - TAKE) * 1.18 + 7 * u]

    @staticmethod
    def return_progress(f):
        u = span(f, PASS, TAKE)
        return u + 0.21 * kit.ease_out(span(f, PASS, PASS + 3), 2) * (1 - u)

    def ball_rotation(self, f):
        return euler(
            [
                min(f, 17) * 25
                + min(f, CHIP) * 9
                - 29 * min(max(f - CHIP, 0), TRAP - CHIP)
                + 182 * kit.ease_out(span(f, TRAP, PASS), 1.55)
                + 34 * max(0, f - TAKE),
                0,
                -454 * self.return_progress(f),
            ]
        )

    def ball_scale(self, f):
        force = pulse(f, CHIP, 1, 3) + 0.73 * pulse(f, TRAP, 1, 3) + 0.7 * pulse(f, PASS, 1, 3)
        snap = 0.24 * pulse(f, CHIP + 2, 2, 4)
        sweep = 0.23 * pulse(f, PASS + 2, 2, 3) - 0.2 * pulse(f, PASS, 1, 2)
        return [
            1 + 0.12 * force - 0.45 * snap + sweep,
            1 + 0.13 * force - 0.36 * (snap + sweep),
            1 - 0.24 * force + snap - 0.28 * sweep,
        ]

    def camera(self, f):
        if f < 35:
            u = span(f, 0, 34)
            target = lerp3([0, 10, -59], [0, 10, -29], min(1, f / 18))
            target = add3(target, [0, 5 * ramp(f, 24, 34), 6 * ramp(f, 24, 34)])
            eye = add3(target, lerp3([25, 4, 43], [39, -5, 7], u))
            eye = lerp3(eye, target, 0.065 * pulse(f, CHIP, 7, 5))
            a, b = kit.shake_dual(f, CHIP, 1.35, 0.62)
            return add3(eye, a), add3(target, b)
        if f < 60:
            u = span(f, 35, 59)
            return add3(lerp3([24, 18, -8], [12, 15, -8], u), kit.shake(f, CLAP, 1.7)), [0, 14, -30]
        if f < 99:
            u = span(f, 60, 98)
            eye = lerp3([-61, 21, -24], [-62, 16, -4], u)
            target = lerp3([0, 13.5, 2], [0, 15, 17], u)
            return add3(eye, kit.shake(f, TUG + 2, 1.4)), target
        if f < 132:
            u = span(f, 99, 131)
            return lerp3([28, 12, 10], [30, 6, 30], u), [-9, 9 + 0.7 * u, 43]
        if f < 164:
            u = span(f, 132, 163)
            eye = lerp3([-17, 21, 101], [7, 15, 96], u)
            target = [-4 + 8 * ramp(f, PASS - 1, TAKE + 3), 7, 37 - 7 * u]
            a, b = kit.shake_dual(f, PASS, 1.22, 0.65)
            return add3(eye, a), add3(target, b)
        u = span(f, 164, END)
        eye = lerp3([-28, 8, -39], [26, 22, -28], u)
        target = [0, 11.6 - 2.6 * ramp(f, RIGHT, RIGHT + 6) - 5 * ramp(f, 210, FALL), 3 - 7 * ramp(f, 204, FALL)]
        eye = lerp3(eye, target, -0.13 * (1 - ramp(f, 207, FALL)))
        eye = lerp3(eye, [6, 8, -29], 0.42 * pulse(f, CINCH, 10, 13))
        for beat, kick in ((LEFT, 1.8), (RIGHT, 2.2), (CINCH, 2.5), (FALL, 4.4)):
            recoil, jolt = kit.shake_dual(f, beat, kick, decay=3 if beat == FALL else 2)
            eye = add3(eye, recoil)
            target = add3(target, jolt)
        return eye, target

    def roll(self, f):
        return (
            9
            - 22 * ramp(f, 0, 34)
            + 19 * ramp(f, 35, 58)
            - 17 * ramp(f, 60, 94)
            + 20 * ramp(f, 99, 131)
            - 16 * ramp(f, 132, 164)
            + 18 * ramp(f, 166, 205)
            - 7 * pulse(f, LEFT + 3, 4, 10)
            + 8 * pulse(f, RIGHT + 3, 4, 10)
            - 15 * ramp(f, 209, 230)
        )

    def art(self):
        import chainmail_art

        chainmail_art.build(self)


def install():
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] not in (0, ACT):
        raise ValueError("Command 509 occupied")
    commands[SLOT] = dict(
        commands[486],
        id=SLOT,
        name=NAME,
        actCode=ACT,
        element=4,
        tpCost=38,
        power=56,
        stCost=10,
        description="[山/やま]　ＴＰ３８　[２人/ふたり]\nオフェンス[技/わざ]",
    )
    game.save_commands(commands)
    midgame_shops.install(GameData(), [(13, MANUAL, SLOT, 3800, 863, 863)])
    GLYPHS.update({"チェ": (268, 36, 69, 21, 37), "イン": (142, 29, 68, 17, 36), "イル": (123, 28, 69, 17, 36)})
    lettering(SLOT, NAME)


if __name__ == "__main__":
    install()
    sfx.install()
    Chainmail().build()
