"""Build スイッチバック, Great Valley's reversing mountain railway shot."""

from math import pi, sin
from typing import ClassVar

import hissatsu_kit as kit
import midgame_shops
import switchback_sfx as sfx
from field_moves import GLYPHS, Move, body, lettering, run
from gamedata import GameData
from hissatsu_kit import add3, lerp3, pose_track, span
from nitro.author import euler
from zeal_beyond import ramp

NAME = "スイッチバック"
SLOT, ACT, MANUAL = 509, 109570, 876
PLANT, CLEAR, HIT, RELEASE = 58, 80, 86, 93
BEND, CHASE, END = 108, 136, 178


def approach(f):
    return 2 * max(0, 53 - f) + 10 * (1 - span(f, 53, 63)) ** 2


def line(z):
    return -2 - 58 * ramp(z, 10, 127) + 60 * ramp(z, 127, 430)


def flight_z(f):
    t = max(0, f - RELEASE)
    return 3.4 + 46 * (1 - (1 - min(t / 19, 1)) ** 2) + 421 * (t / (END - RELEASE)) ** 2.5


class Switchback(Move):
    slot, act = SLOT, ACT
    CUTS = (("00", 0, 39), ("01", 40, 68), ("02", 69, BEND - 1), ("03", BEND, CHASE - 1), ("04", CHASE, END - 1))
    FRAMES = END
    EFFECTS: ClassVar = {1: (0, 1, 2, 3, 4), 2: (1, 2, 3), 3: (2, 3, 4), 4: (0, 1, 2, 3, 4)}
    hit, release, hide, banner = HIT, RELEASE, BEND, 71
    speedlines = (4,)
    bank, sounds = sfx.BANK, sfx.SOUNDS
    cues = (
        (0, "clatter"),
        (11, "clatter"),
        (21, "clatter"),
        (30, "clatter"),
        (38, "clatter"),
        (45, "clatter"),
        (51, "ratchet"),
        (PLANT, "steel"),
        (PLANT - 3, "brake"),
        (CLEAR - 2, "bell"),
        (CLEAR, "lock"),
        (HIT, "clash"),
        (RELEASE, "launch"),
        (108, "ratchet"),
        (117, "clatter"),
        (123, "clatter"),
        (128, "ratchet"),
        (CHASE, "blast"),
        (140, "whistle"),
        (158, "blast"),
    )

    def __init__(self):
        self.approach = [approach(f) for f in range(BEND)]

    def art(self):
        import switchback_art

        switchback_art.build(self)

    def ball(self, f):
        if f < PLANT:
            remaining = PLANT - f
            return [
                -2,
                2.12 + 0.46 * abs(sin(pi * remaining / 20)),
                2.5 + 2 * (remaining - 6.6) if remaining >= 13.2 else 2.5 + remaining**2 / 13.2,
            ]
        if f <= RELEASE:
            return [-2, 2.12, 2.5 - 0.4 * ramp(f, PLANT, 65) + 1.3 * ramp(f, HIT, RELEASE)]
        z = flight_z(f)
        return [line(z), 2.12 + 0.62 * sin((z - 3.4) * 0.085) ** 2 + 10 * span(z, 125, 460) ** 3, z]

    def ball_rotation(self, f):
        return euler([max(0, PLANT - f) * 51 + max(0, f - RELEASE) * 93, 18 * max(f - RELEASE, 0), 0])

    def ball_scale(self, f):
        crush = 0.44 * kit.pulse(f, HIT + 1, 2, 6)
        return [1 + crush * 0.6, 1 + crush * 0.48, 1 - crush + 0.63 * kit.pulse(f, RELEASE + 2, 3, 9)]

    def player(self, size, index):
        j = body(size, END)
        height = j["waist"]["t"][0][1]
        reach = height - 3.65
        crouch = pose_track(
            [
                (48, [0, 0.92, 0]),
                (58, [-0.55, 0.78, -0.18]),
                (64, [-0.9, 0.62, 0.12]),
                (78, [-0.5, 0.84, -0.08]),
                (83, [-0.48, 0.72, -0.09]),
                (86, [-0.6, 0.66, 0.02]),
                (93, [-0.85, 0.7, 0.09]),
                (100, [-1, 0.88, 0.16]),
                (110, [-0.55, 0.8, 0.07]),
            ],
            END,
        )
        step = pose_track(
            [
                (48, [1.4, 3.8, 4]),
                (54, [2, 6.7, 1]),
                (60, [2, 6.3, 2]),
                (68, [2.3, 4.8, 4.7]),
                (79, [2.5, 6.1, 5.4]),
                (82, [2, 4.6, 5.7]),
                (85, [2, 2.15, 2.5]),
                (HIT, [2, 2.1, 0.78]),
                (87, [2, 2.1, 0.06]),
                (93, [2, 2.12, -0.48]),
                (99, [2.5, height - 0.6, -0.80 * reach]),
                (104, [2.3, height + 0.6, -0.72 * reach]),
                (110, [2, height - 4, -0.58 * reach]),
            ],
            END,
        )
        spine = pose_track(
            [
                (48, [24, 17, 4]),
                (57, [-17, -28, 13]),
                (64, [28, -18, 10]),
                (78, [-20, 34, 15]),
                (82, [-23, 40, 16]),
                (86, [32, -12, 7]),
                (93, [45, -23, 8]),
                (101, [66, -34, 7]),
                (110, [39, -45, 12]),
            ],
            END,
        )
        for f in range(BEND):
            run(j, size, f, f + 4, 0, self.approach[f], reverse=True)
            if f < 48:
                continue
            weight = ramp(f, 48, 57)
            dx, h, dz = crouch[f]
            j["waist"]["t"][f] = lerp3(j["waist"]["t"][f], [dx, 3.65 + reach * h, dz * reach], weight)
            lean, twist, tilt = spine[f]

            def turn(name, angles, f=f, weight=weight):
                track = j[name]["r"]
                track[f] = kit.blend_rotation(track[f], euler(angles), weight)

            turn("waist", [lean * 0.24, twist * 0.32, tilt * 0.25])
            turn("chest", [lean * 0.76, twist * 0.68, tilt * 0.75])
            turn("head", [12 - lean * 0.7, -34 * ramp(f, 70, 81), -tilt * 0.7])
            for side, sign in (("L", 1), ("R", -1)):
                turn("arm1" + side, [0, -sign * 7 - twist * 1.17, -sign * (22 - lean * 0.31)])
                turn("arm2" + side, [0, -sign * (38 + sign * twist * 0.56), 4 * sign])
            kit.place_foot(j, "R", f, [-2, 1.8, 1.2 + approach(f) - approach(PLANT)], ramp(f, 54, PLANT), kit.yaw(-14))
            toe = 55 * ramp(f, 92, 100) - 17 * kit.pulse(f, 78, 20, 7)
            kit.place_foot(j, "L", f, step[f], ramp(f, 48, 54), euler([toe, 0, 0]))
        return j

    def camera(self, f):
        b = self.ball(f)
        if f < 40:
            u = span(f, 0, 40)
            offset = lerp3([12, 2, -35], [-20, 13, -42], u)
            return add3(b, offset), add3(b, [1, 8 + 2 * u, 4])
        if f < 69:
            u = span(f, 40, 69)
            eye = add3(b, lerp3([-25, 6, -11], [-14, 1, 6], u))
            return add3(eye, kit.shake(f, PLANT, 1.1)), add3(b, [0, 2.7, 2 - 3 * u])
        if f < BEND:
            pull = ramp(f, 69, 83)
            follow = ramp(f, 93, 108)
            eye = lerp3([-38, 15, -19], [-45, 6, -4], pull)
            eye = lerp3(eye, [-27, 5, 31], follow)
            target = lerp3([1, 12, 6], [0, 10, 4], pull)
            target = lerp3(target, add3(b, [0, 2, 0]), ramp(f, 92, 103))
            punch, tremor = kit.shake_dual(f, HIT, 2.5, 0.85, 2.9, 9)
            return add3(eye, punch), add3(target, tremor)
        if f < CHASE:
            u = span(f, BEND, CHASE)
            return add3(b, lerp3([6, 86, -30], [-34, 26, -27], u)), add3(b, [0, 0, 7])
        u = span(f, CHASE, END)
        return add3(b, lerp3([34, 10, 23], [-3, 1, 9], u)), add3(b, [0, 0.65, 0])

    def roll(self, f):
        return (
            10
            - 19 * span(f, 0, 39)
            + 22 * ramp(f, 40, 68)
            - 26 * ramp(f, 69, HIT)
            + 31 * ramp(f, RELEASE, 120)
            - 39 * ramp(f, 122, 148)
            + 26 * ramp(f, 150, END)
        )


def install():
    game = GameData()
    commands = game.load_commands()
    current = commands[SLOT]
    if current["actCode"] != ACT and any(current[k] for k in ("name", "category", "actCode")):
        raise ValueError(f"Occupied command {SLOT}")
    commands[SLOT] = dict(
        commands[492],
        id=SLOT,
        name=NAME,
        element=4,
        actCode=ACT,
        tpCost=46,
        power=76,
        description="[山/やま]　ＴＰ４６　[１人/ひとり]\nシュート[技/わざ]",
    )
    game.save_commands(commands)
    midgame_shops.install(GameData(), [(13, MANUAL, SLOT, 3800, 863, 863)])
    GLYPHS.update({"イ": (125, 28, 47, 18, 26), "ッチ": (429, 96, 131, 47, 65), "バック": (201, 0, 66, 0, 35)})
    lettering(SLOT, NAME)


if __name__ == "__main__":
    install()
    sfx.install()
    Switchback().build()
