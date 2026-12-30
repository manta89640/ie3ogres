"""チェインメイル, a lofted one-two with a delayed ankle-chain reveal."""

from math import pi, sin, sqrt
from typing import ClassVar

import chainmail_sfx as sfx
import hissatsu_kit as kit
import midgame_shops
from field_moves import GLYPHS, Move, body, ground_kick, lettering, run
from gamedata import GameData
from hissatsu_kit import add3, cross, lerp3, pulse, scale3, span, sub3, unit
from nitro.author import euler
from zeal_beyond import ramp

NAME = "チェインメイル"
SLOT, ACT, MANUAL = 509, 109570, 876
CHIP, CLAP, TUG, TRAP = 24, 48, 78, 111
PASS, TAKE, FALL, END = 139, 156, 218, 249
START = [-1.8, 2.16, -24]
CUSHION = [-9, 2.35, 39]
RETURN = [10, 2.14, 43]
DEFENDER = [0, 0, 5]
LEFT, RIGHT, CINCH = 175, 189, 204


def face(joints, name, f, angles, weight=1):
    rotations = joints[name]["r"]
    rotations[f] = kit.blend_rotation(rotations[f], euler(angles), weight)


def clap(j, f, side, sign, weight):
    upper, lower, hand = (j[part + side] for part in ("arm1", "arm2", "arm3"))
    shoulder = upper["t"][f]
    a, b = abs(lower["t"][f][0]), abs(hand["t"][f][0])
    wind = ramp(f, CLAP - 14, CLAP - 5)
    strike = span(f, CLAP - 6, CLAP) ** 2
    rebound = ramp(f, CLAP + 2, CLAP + 7)
    drive = ramp(f, CLAP + 5, CLAP + 14)
    reach = a + b
    ready = [
        shoulder[0] + sign * a * (0.45 + 0.82 * wind),
        shoulder[1] - a * (1.08 - 0.73 * wind) + sign * 0.38,
        reach * (0.66 - 0.23 * wind),
    ]
    impact = [sign * 0.35, shoulder[1] - a * 0.29, reach * 0.59]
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


def attacker(size):
    j = body(size, END)
    height = j["waist"]["t"][0][1]
    moving = body(size, 1)
    for f in range(END):
        if f < 67:
            run(j, size, f, f + 7, 0, 0)
            weight = ramp(f, 10, 16)
            root = j["root"]["t"]
            ground_kick(j, size, f, 13, CHIP, CHIP + 1, weight, pass_ball=True)
            root[f] = [0, 0, -32.5 - 1.8 * max(0, 15 - f)]
            if f < 30:
                continue
            settle = ramp(f, 30, 41)
            spring = ramp(f, 53, 63)
            j["waist"]["t"][f] = lerp3(j["waist"]["t"][f], [0, height - 1 - 0.95 * spring, 0.6 + spring], settle)
            face(j, "waist", f, [3 + spring * 10, -6, 0], settle)
            face(
                j,
                "chest",
                f,
                [
                    -8 + 12 * pulse(f, CLAP + 1, 6, 6) + spring * 20,
                    6 + 13 * pulse(f, 41, 8, 7) - 14 * spring,
                    -4 * pulse(f, 42, 7, 6),
                ],
                settle,
            )
            face(j, "head", f, [-12 + 5 * spring, 3, 0], settle)
            kit.place_foot(j, "L", f, [2.7, 1.78, 0], settle, kit.yaw(13))
            kit.place_foot(j, "R", f, [-2.4, 1.78, 3.1], settle, kit.yaw(-6))
            for side, sign in (("L", 1), ("R", -1)):
                clap(j, f, side, sign, ramp(f, 30, 36))
            if f >= 57:
                speed = ramp(f, 57, 66)
                run(moving, size, 0, f - 57, 0, 0)
                for key, node in j.items():
                    for channel, blend in (("t", lerp3), ("r", kit.blend_rotation)):
                        if key != "root":
                            node[channel][f] = blend(node[channel][f], moving[key][channel][0], speed)
                root[f] = [2 * speed, 0, -32.5 + 4.5 * speed]
            continue
        u = span(f, 66, 152)
        x = 2 + 10 * ramp(f, 66, 102)
        z = -28 + 64 * (0.57 * u + 0.43 * u * u)
        if f > 152:
            z += (f - 152) * 1.18
        run(j, size, f, f - 57, x, z)
        j["root"]["r"][f] = kit.yaw(24 * pulse(f, 84, 18, 18))
        receive = pulse(f, TAKE, 7, 8)
        face(j, "head", f, [-17, -42, 0], pulse(f, 140, 37, 22))
        kit.place_foot(j, "R", f, [-1.6, 2.1, RETURN[2] - z - 2.3], receive, kit.yaw(-48))
    wrist = kit.world_point(j, ["arm3L", "arm2L", "arm1L", "chest", "waist", "root"], CLAP)
    for f in range(35, 60):
        j["root"]["t"][f] = add3(j["root"]["t"][f], [0, 14.4 - wrist[1], -27.8 - wrist[2]])
    return j


def partner(size):
    j = body(size, END)
    for f in range(END):
        open_up = ramp(f, TRAP + 3, PASS - 6)
        heading = 175 - 97 * open_up
        base = lerp3([-10.8, 0, 47.5], [-15, 0, 40.5], open_up)
        run(j, size, f, f + 4, -10.8, 47.5 + max(0, 99 - f) * 0.68, reverse=True)
        if f < 92:
            continue
        if f > PASS + 10:
            u = span(f, PASS + 10, PASS + 22)
            run(j, size, f, f + 1, -15 + 7 * u, 40.5 + (f - PASS - 10) * 1.07)
            if u == 1:
                continue
        weight = ramp(f, 92, 102) * (1 - ramp(f, PASS + 10, PASS + 22))
        position = j["root"]["t"][f]
        ground_kick(j, size, f, 128, PASS, PASS + 1, weight, pass_ball=True)
        j["root"]["t"][f] = lerp3(position, base, weight)
        j["root"]["r"][f] = kit.yaw(kit.lerp(180 if f < TRAP else 0, heading, weight))
        if f < PASS - 9:
            cushion = pulse(f, TRAP, 9, 16)
            kit.place_foot(j, "R", f, [-1.4, 2.4 + 0.78 * pulse(f, TRAP + 3, 3, 6), 3.35], cushion, kit.yaw(9))
            face(j, "head", f, [-20 + 46 * ramp(f, 97, 112), -17, 0], weight)
    return j


def defender(size):
    j = body(size, END)
    h = j["waist"]["t"][0][1]
    for f in range(END):
        crouch = pulse(f, 69, 13, 8)
        strain = pulse(f, TUG, 6, 12) + 0.4 * pulse(f, 94, 7, 8)
        rebound = pulse(f, 86, 7, 9)
        twist = ramp(f, 88, 118)
        struggle = pulse(f, 136, 14, 11) + 0.56 * pulse(f, 153, 7, 6)
        look = ramp(f, 51, 72) - ramp(f, 94, 123)
        notice = ramp(f, 149, 163)
        drop = ramp(f, RIGHT, RIGHT + 6)
        slam = span(f, CINCH + 3, FALL) ** 2
        bounce = pulse(f, FALL + 3, 3, 6) + 0.24 * pulse(f, FALL + 11, 3, 5)
        left = pulse(f, LEFT + 3, 3, 10)
        right = pulse(f, RIGHT + 3, 3, 9)
        pull = left - right
        brace = pulse(f, CINCH, 8, 4)
        j["root"]["t"][f] = DEFENDER
        j["root"]["r"][f] = kit.yaw(180)
        height = h - 1.45 - 3.4 * crouch + 1.36 * strain - 2.65 * rebound - 0.87 * struggle
        height = kit.lerp(height, h * 0.56, drop) - 2.3 * left - 1.45 * right + 1.75 * brace
        height = kit.lerp(height, 3.6, slam) + 1.24 * bounce
        travel = -1.3 * crouch + 0.4 * strain + drop * 1.6 - 1.1 * brace + slam * (h - 6) * 0.7
        j["waist"]["t"][f] = [2.45 * pull, height, travel]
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
                - 6 * bounce,
                (42 * twist - 41 * notice) * (1 - drop),
                6 * strain + -21 * pull + 6 * struggle,
            ],
        )
        face(j, "head", f, [-48 * look + 10 * crouch + 16 * notice - 34 * slam, 22 * twist + 22 * slam, -13 * pull])
        for side, sign in (("L", 1), ("R", -1)):
            lock = LEFT if sign > 0 else RIGHT
            reach = ramp(f, lock - 5, lock + 1)
            recoil = pulse(f, lock + 3, 3, 8)
            kit.place_foot(j, side, f, [sign * 2.5, 1.76, 0], 1, euler([50 * slam, sign * 11, 0]))
            face(
                j,
                "arm1" + side,
                f,
                [
                    0,
                    sign * (38 * crouch - 34 * strain - 20 * reach + 36 * slam - 30 * recoil),
                    sign * (-57 + 67 * strain + 15 * crouch + 28 * reach - 23 * slam + 39 * recoil),
                ],
            )
            face(j, "arm2" + side, f, [0, -sign * (32 + 27 * strain - 22 * reach), sign * 12])
    return j


class Chainmail(Move):
    frame_ticks = 1
    slot, act = SLOT, ACT
    cast = (("L1", 0, "_at_s0"), ("L2", 0, "_at_s1"), ("L3", 0, "_df_s0"))
    CUTS = (("00", 0, 34), ("01", 35, 59), ("02", 60, 98), ("03", 99, 131), ("04", 132, 163), ("05", 164, END - 1))
    FRAMES = END
    hit, release, banner = CLAP, 191, 35
    EFFECTS: ClassVar = {1: (1,), 2: (4, 5), 3: (5,), 4: (5,)}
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
        (151, "step"),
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
            return add3(START, [0, 0.32 * abs(sin(pi * f / 10)), -1.78 * max(0, 16 - f)])
        if f <= TRAP:
            u = span(f, CHIP, TRAP)
            return add3(lerp3(START, CUSHION, u), [3 * sin(pi * u), 112 * u * (1 - u), 0])
        if f <= PASS:
            return add3(lerp3(CUSHION, [-6.8, 2.15, 44], ramp(f, 114, 136)), [0, 1.25 * pulse(f, 115, 4, 7), 0])
        if f <= TAKE:
            return lerp3(self.ball(PASS), RETURN, span(f, PASS, TAKE))
        u = span(f, TAKE, TAKE + 10)
        return [10 + 2 * u, 2.14 + 0.4 * sin(pi * u), 43 + (f - TAKE) * 1.18 + 7 * u]

    def ball_rotation(self, f):
        return euler(
            [
                min(f, 17) * 51 - 28 * min(max(f - CHIP, 0), 87) + 34 * max(0, f - TAKE),
                0,
                -29 * min(max(f - PASS, 0), 17),
            ]
        )

    def ball_scale(self, f):
        force = pulse(f, CHIP, 1, 3) + 0.73 * pulse(f, TRAP, 1, 3) + 0.7 * pulse(f, PASS, 1, 3)
        return [1 + 0.12 * force, 1 + 0.15 * force, 1 - 0.24 * force]

    def camera(self, f):
        if f < 35:
            u = span(f, 0, 34)
            target = lerp3([0, 11, -60], [0, 10, -29], min(1, f / 16))
            target = add3(target, [0, 4 * ramp(f, 24, 34), 5 * ramp(f, 24, 34)])
            eye = add3(target, lerp3([25, 4, 43], [39, -5, 7], u))
            return add3(eye, kit.shake(f, CHIP, 1.4)), target
        if f < 60:
            u = span(f, 35, 59)
            return add3(lerp3([24, 18, -8], [14, 15, -7], u), kit.shake(f, CLAP, 1.7)), [0, 15, -30]
        if f < 99:
            u = span(f, 60, 98)
            eye = lerp3([-54, 12, -22], [-55, 10, -5], u)
            target = lerp3([0, 17.8, 2], [0, 15.5, 17], u)
            return add3(eye, kit.shake(f, TUG + 2, 1.4)), target
        if f < 132:
            u = span(f, 99, 131)
            return lerp3([28, 12, 10], [30, 6, 30], u), [-9, 9 + 0.5 * u, 43]
        if f < 164:
            u = span(f, 132, 163)
            return lerp3([-17, 21, 101], [7, 15, 96], u), [0, 7, 37 - 7 * u]
        u = span(f, 164, END)
        eye = lerp3([-28, 8, -39], [26, 22, -28], u)
        target = [0, 11 - 3 * ramp(f, RIGHT, RIGHT + 6) - 4 * ramp(f, 210, FALL), 3 - 4 * ramp(f, 204, FALL)]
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
