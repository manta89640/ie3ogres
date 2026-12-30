"""Retarget stock strikes and build their matching energy, impact and flight tracks."""

from functools import cache
from itertools import pairwise
from math import cos, exp, hypot, pi, sin, tau
from typing import ClassVar

import hissatsu_kit as kit
import zeal_beyond as beyond
import zeal_beyond_art as zeal
from castle_wall_art import paint_a5i3
from field_moves import Move, blend_transition, body, control, foot, pose, run, stock
from hissatsu_kit import add3, apply3, billboard, ease_out, lerp3, pulse, scale3, shake, smooth, span, sub3, unit
from miniature_heaven_art import stock_texture
from nitro import effectmodel
from nitro.author import euler, mul3
from zeal_beyond import ramp
from zeal_beyond_art import Effect

FLAME = [
    (61, 0, 11),
    (110, 2, 13),
    (173, 5, 9),
    (230, 12, 0),
    (255, 40, 0),
    (255, 97, 0),
    (255, 193, 10),
    (255, 245, 90),
]
INK = [(0, 0, 0), (2, 1, 5), (4, 3, 9), (9, 6, 17), (15, 11, 27), (34, 25, 52), (71, 55, 108), (162, 144, 210)]
ICE = [
    (7, 21, 83),
    (9, 54, 146),
    (14, 93, 198),
    (14, 144, 235),
    (49, 189, 255),
    (111, 227, 255),
    (190, 250, 255),
    (250, 255, 255),
]
GOLD = [
    (46, 19, 28),
    (105, 45, 14),
    (162, 78, 5),
    (203, 121, 5),
    (252, 179, 21),
    (255, 223, 75),
    (255, 248, 152),
    (255, 255, 238),
]
WHITE = (1, 1, 1)


def bubble(x, y):
    r = hypot(x, y)
    edge = exp(-abs(r - 0.88) * 44)
    glint = exp(-((x + 0.39) ** 2 * 21 + (y + 0.53) ** 2 * 54))
    crescent = exp(-abs(r - 0.75) * 29) * smooth((-y - x) * 1.3)
    return 0.33 + 0.48 * r + 0.4 * glint + 0.24 * edge, (
        edge + glint + 0.76 * crescent + 0.17 + 0.35 * r**4
    ) * smooth(15 * (1 - r))


@cache
def texture(name):
    if name == "wing":
        return stock_texture(name, "effect3d/eff/eff10033010.pac/01.nsbmd", "wing", "wing_pl")
    if name.startswith("nami"):
        palette = name + "_pl" if name == "nami_sea" else name
        return stock_texture(name, "effect3d/eff/eff10045002.pac/01.nsbmd", name, palette)
    if name.startswith("heavens"):
        return stock_texture(name, "effect3d/eff/eff10119001.pac/01.nsbmd", name, name)
    if "_" not in name:
        return zeal.texture(name)
    hue, shape = name.split("_")
    palette = {"sun": FLAME, "dark": INK, "sea": ICE, "gold": GOLD}[hue]
    if shape == "bubble":
        return effectmodel.texture(name, 64, 64, *paint_a5i3((64, 64), bubble), palette)
    base = zeal.texture(shape)
    return dict(base, name=name, palette=effectmodel.texture(name, 1, 1, [0], [0], palette)["palette"])


CRIMSON = [(4, 0, 9), (26, 0, 14), (68, 0, 27), (114, 0, 29), (170, 0, 26), (217, 0, 21), (251, 9, 32), (255, 51, 44)]


def eclipse(x, y):
    r = hypot(x, y)
    rays = 0.018 * sin(16 * x + 6 * y) + 0.015 * sin(28 * y - 10 * x)
    d = r - 0.62 - rays
    corona = exp(-abs(d) * 11)
    return 0.045 + 0.92 * corona + 0.16 * exp(-abs(d + 0.14) * 16), smooth((0.69 - r) * 22) + 0.64 * corona


def shadow_trail(x, y):
    fold = sin(7 * y + 2 * x) * 0.078 + sin(19 * y + 6 * x) * 0.035
    d = abs(x + fold)
    edge = 0.52 - d + 0.03 * sin(14 * x + 12 * y)
    light = 0.08 + 0.76 * exp(-abs(edge - 0.07) * 21) + 0.48 * exp(-abs(d - 0.29 + fold) * 27)
    return light, (smooth(edge * 11) + 0.52 * exp(-abs(edge) * 12)) * smooth(5 * (1 - abs(y)))


@cache
def shadow_texture(name):
    if name in ("eclipse", "umbra"):
        return effectmodel.texture(
            name,
            64,
            64,
            *paint_a5i3((64, 64), eclipse if name == "eclipse" else shadow_trail, samples=2, max_alpha=31),
            CRIMSON,
        )
    base = texture(name)
    palette = INK[:6] + [(52, 0, 28), (116, 0, 29)] if name.startswith("dark_") else CRIMSON
    return dict(base, palette=effectmodel.texture(name, 1, 1, [0], [0], palette)["palette"])


class Shot(Move):
    sounds = beyond.SOUNDS
    size = 1

    def direction(self, f):
        return unit(sub3(self.ball(f + 1), self.ball(max(self.release, f - 1))))

    def strike(self, joints, size, f, key, center, weight=1, rotation=0):
        pose(joints, size, f, self.source, key, center, weight, rotation)
        if f == self.hit:
            point = scale3(foot(joints, self.side, f), self.size)
            self.correction = sub3(sub3(self.ball(f), [0, 0, 1.9]), point)

    def align(self, joints):
        for f in range(self.hit - 11, self.FRAMES):
            u = ramp(f, self.hit - 11, self.hit)
            joints["root"]["t"][f] = add3(joints["root"]["t"][f], scale3(self.correction, u))
        return joints

    def finish_camera(self, f):
        b = self.ball(f)
        axis = self.direction(f)
        if f < self.rush:
            u = span(f, self.hide, self.rush)
            return add3(b, [-57 - 22 * u, 6 - 11 * u, 18 - 30 * u]), sub3(b, scale3(axis, 11 + 5 * u))
        u = span(f, self.rush, self.FRAMES - 1)
        offset = add3(scale3(axis, 82 - 75 * u * u), [-23 * (1 - u), 5 * (1 - u), 0])
        return add3(b, offset), sub3(b, scale3(axis, 8 * (1 - u)))

    def flight(self):
        fx = Effect(self, 3, "launch")
        col = self.color
        flare = fx.part("burst", col + "blaze")
        sparks = fx.part("stars", col + "point", zeal.spray(17, 27, True))
        head = fx.part("corona", col + "glow")
        shadow = self.slot == 476
        flash = fx.part("glint", "eclipse" if shadow else col + "blaze")
        rings = [fx.part(f"wake{i}", col + "pulse") for i in range(2)]
        jet = [fx.part(f"jet{i}", "umbra" if shadow else col + "jet") for i in range(5)]
        helix = fx.part(
            "spiral",
            "dark_current" if self.slot == 476 else col + "current",
            zeal.sweep(5, 33, 3.8 if self.slot == 476 else 2, 1.35, 0),
            -0.19,
        )
        for f in fx.keys:
            b = self.ball(f)
            eye, _ = self.camera(f)
            hit = pulse(f, self.hit, 2, 7)
            pop = pulse(f, self.release, 2, 10)
            burn = ramp(f, self.hit - 1, self.hit + 2)
            launch = ease_out(span(f, self.release, self.release + 6))
            hot = max(hit, pop)
            center = self.ball(min(self.release, f))
            flare.show(f, center, billboard(center, eye, 9 * f), 6 + 22 * hot, 30 * hot)
            sparks.show(
                f,
                center,
                billboard(center, eye, 2 * f),
                8 + 43 * ease_out(span(f, self.hit, self.release + 7)),
                30 * hot,
            )
            front = billboard(b, eye)
            face = add3(b, scale3(front[6:9], 2.8))
            head.show(f, face, front, 8 + 4 * hot, 25 * burn)
            if shadow:
                flash.show(
                    f,
                    add3(face, scale3(front[6:9], 0.2)),
                    billboard(b, eye, 6 * f),
                    6.5 + 0.45 * sin(f * 0.51),
                    31 * burn,
                )
            else:
                flash.show(f, face, billboard(b, eye, 11 * f), 7 + 2 * sin(0.71 * f), 29 * burn)
            if f <= self.release:
                continue
            axis = self.direction(f)
            forward = kit.aim(axis)
            for i, ring in enumerate(rings):
                u = ((f - self.release) / 14 + i * 0.5) % 1
                ring.show(f, sub3(b, scale3(axis, 3 + 31 * u)), forward, 4 + 19 * ease_out(u), 28 * launch * (1 - u))
            twist = mul3(euler([90, f * 17, 0]), forward)
            helix.show(f, sub3(b, scale3(axis, 16 * launch)), twist, [1, launch, 1], 29 * launch)
            for i, part in enumerate(jet):
                step = min(f - self.release, (6 if self.slot == 449 else 2.8) * (i + 1))
                rear = self.ball(f - step)
                tip = self.ball(max(self.release, f - step + (7 if self.slot == 449 else 3.5)))
                if i == 0:
                    tip = b
                if i * (6 if self.slot == 449 else 2.8) >= f - self.release:
                    break
                width = (7.4 - i * 1.24) if shadow else (11 - i * 1.45)
                length = hypot(*sub3(tip, rear))
                part.show(
                    f,
                    lerp3(rear, tip, 0.5),
                    kit.ribbon(rear, tip, eye),
                    [width, length * (0.52 if shadow and i == 0 else 0.78), 1],
                    30 - 3 * i,
                )
        fx.save(shadow_texture if shadow else texture)


class ZealShadow(Shot):
    CROSS, ASCEND, AWAKEN = beyond.CROSS, beyond.ASCEND, beyond.AWAKEN
    HIT = hit = 181
    RELEASE = release = 187
    TRACK = hide = 200

    @staticmethod
    def lift(f):
        return 57 * ease_out(span(f, 101, 121), 1.65) - 6 * ramp(f, 121, 132) - 3 * ramp(f, 141, 151)

    stride = staticmethod(beyond.stride)
    ramp = staticmethod(ramp)
    banner = 48
    EFFECTS: ClassVar = {1: range(6), 2: range(2, 6), 3: range(5, 8)}
    speedlines = (3, 7)

    color = ""
    source, side, key, rush = 100420, "L", 59, 218

    def __init__(self):
        super().__init__(476, [0, 44, 66, 101, 135, 160, self.hide, self.rush, self.rush + 24])
        self.cues = [(f, n) for f, n in beyond.CUES if f < 68] + [
            (69, "draw"),
            (76, "plant"),
            (78, "snarl"),
            (81, "strain"),
            (87, "heart"),
            (92, "whip"),
            (95, "cross"),
            (96, "break"),
            (101, "spring"),
            (104, "rush"),
            (108, "roar"),
            (120, "fold"),
            (123, "strain"),
            (136, "heart"),
            (149, "surge"),
            (159, "rush"),
            (167, "draw"),
            (178, "whip"),
            (181, "kick"),
            (183, "strain"),
            (187, "break"),
            (191, "flight"),
            (202, "pass"),
            (self.rush - 5, "rush"),
            (self.rush + 10, "final"),
        ]

    def player(self, size, actor=0):
        j = body(size, self.FRAMES)
        walk = beyond.walk_cycle(size)
        height = j["waist"]["t"][0][1]
        hip = j["leg1L"]["t"][0][0]
        for f in range(160):
            set_feet = ramp(f, 56, 78)
            raise_fist = ramp(f, 48, 79)
            slam = ramp(f, 89, 96)
            load = pulse(f, 98, 6, 5)
            jump = ramp(f, 99, 106)
            coil = ramp(f, 132, 158)
            j["root"]["t"][f] = [0, self.lift(f), self.stride(f)]
            j["waist"]["t"][f] = [0, height - 0.8 - 0.65 * set_feet - 2.7 * load + 1.5 * jump, 0]

            def turn(name, angles, weight=1, f=f):
                value = euler(angles)
                if weight < 1:
                    value = kit.blend_rotation(beyond.walking_pose(walk, name, f), value, weight)
                j[name]["r"][f] = value

            turn(
                "waist",
                [
                    16 * load - 10 * jump + 9 * coil,
                    -18 * raise_fist + 38 * slam - 41 * coil,
                    4 * raise_fist - 8 * slam,
                ],
                ramp(f, 35, 65),
            )
            turn(
                "chest",
                [
                    -8 * raise_fist + 28 * load + 12 * coil,
                    -12 * raise_fist + 28 * slam - 48 * coil,
                    9 * raise_fist - 14 * slam,
                ],
                ramp(f, 29, 56),
            )
            turn(
                "head",
                [
                    -6 + 13 * ramp(f, 54, 71) + 21 * jump - 22 * coil,
                    29 * raise_fist - 59 * slam + 41 * coil,
                    -5 * raise_fist + 10 * slam,
                ],
            )
            for side, sign in (("R", -1), ("L", 1)):
                step = ramp(f, 58 if sign == 1 else 68, 69 if sign == 1 else 76)
                high = sin(step * pi)
                stance = [sign * (hip + 1.95), 1.79 + 3.1 * high, sign * 1.65]
                pos, angle = beyond.walk_foot(f, hip, sign, beyond.TOE_LENGTH[size])
                knee = 1 if sign > 0 else 0
                turn("leg1" + side, [14 - 77 * knee + coil * (12 + 14 * knee), -12 * sign, sign * 17])
                turn("leg2" + side, [28 + 47 * knee + 14 * coil, 0, 0])
                turn("leg3" + side, [32 - 18 * knee, 0, 0])
                kit.place_foot(
                    j,
                    side,
                    f,
                    lerp3(pos, stance, step),
                    1 - jump,
                    kit.blend_rotation(angle, kit.yaw(sign * 21), step),
                )
            turn(
                "arm1R",
                [0, 56 * raise_fist - 17 * slam - 63 * jump, 70 - 94 * raise_fist + 78 * slam - 19 * coil],
                ramp(f, 19, 51),
            )
            turn(
                "arm2R",
                [0, 18 + 26 * raise_fist - 37 * slam, -64 * raise_fist + 58 * slam - 46 * jump],
                ramp(f, 19, 51),
            )
            turn(
                "arm1L",
                [
                    0,
                    28 * raise_fist - 47 * slam + 39 * coil,
                    -74 + 16 * raise_fist + 44 * load + 38 * jump - 26 * coil,
                ],
                ramp(f, 19, 50),
            )
            turn("arm2L", [0, -23 + 11 * slam - 25 * coil, 8 + 7 * raise_fist], ramp(f, 19, 50))
        for f in range(150, self.FRAMES):
            key = 40 + 10 * span(f, 150, 173) + 1.1 * span(f, 173, 178) + 6.9 * span(f, 178, 180) + span(f, 180, 181)
            key += 0.14 * span(f, 181, 186) + 5.6 * span(f, 186, 199)
            center = [0, 62 + 3 * pulse(f, 167, 15, 15) - 8 * ramp(f, 187, 200), 0]
            self.strike(j, size, f, key, center, ramp(f, 150, 160))
        blend_transition(j, "arm", 175, 185)
        return self.align(j)

    def ball(self, f):
        if f < self.hit:
            if f < 82:
                return beyond.dribble(f)
            u = span(f, 96, 125)
            return [
                -1.8 - 6 * pulse(f, 124, 22, 43),
                2 + 68 * ease_out(u, 2.25) - 11 * ramp(f, 125, 154) + 3 * ramp(f, 154, 181),
                6.5 + 5.5 * ramp(f, 95, 151),
            ]
        t = max(0, f - self.release)
        return [-1.8, 62 - 56 * ease_out(t / 54, 1.7), 12 + 8.6 * t]

    def camera(self, f):
        if f < 44:
            u = span(f, 0, 44)
            z = self.stride(f)
            return [32 - 23 * u, 2 + 9 * u, z + 13 + 26 * u], [0, 6 + 8 * u, z + 4]
        if f < 66:
            u = span(f, 44, 66)
            return [-16 + 12 * u, 13 - 4 * u, self.stride(f) + 18], [-1, 18, self.stride(f) + 1]
        if f < 101:
            u = span(f, 66, 101)
            return add3([-29 + 42 * u, 3 + 7 * u, 49 + 7 * u], shake(f, 95, 2.35)), [
                0,
                13 + 4 * pulse(f, 81, 15, 14),
                0,
            ]
        if f < 135:
            u = span(f, 101, 135)
            return add3([36 - 55 * u, 5 + 0.42 * self.lift(f), 68 + 27 * u], shake(f, 102, 2.4)), [
                0,
                12 + self.lift(f),
                1,
            ]
        if f < 160:
            u = span(f, 135, 160)
            return [17 + 9 * u, self.lift(f) + 8 - 9 * u, 18 + 16 * u * u], [0, self.lift(f) + 19 - 5 * u, 1]
        if f < self.hide:
            u = span(f, 160, 181)
            v = ease_out(span(f, 187, 200))
            eye = [-47 - 11 * u - 88 * v, 57 + 10 * u + 36 * v, 24 - 33 * u + 27 * v]
            return add3(eye, shake(f, 181, 1.35)), lerp3([0, 63, 3], self.ball(f), 0.52 * v)
        b = self.ball(f)
        if f < self.rush:
            u = span(f, 200, 218)
            return add3(b, [-49 - 16 * u, 24 - 28 * u, -36 + 46 * u]), add3(b, [0, 0, -14])
        u = span(f, 218, 242)
        return [19 - 21 * u, 3.5, 478 + 21 * u], add3(b, [0, 0, -4])

    def roll(self, f):
        return beyond.roll(f) + 18 * pulse(f, 176, 16, 15) + 10 * pulse(f, 207, 7, 16)

    def art(self):
        zeal.pressure(self, shadow_texture, sky=(0.19, 0.01, 0.038))
        fx = Effect(self, 2, "converge")
        arcs = [
            fx.part(f"flow{i}", "dark_current", zeal.sweep(9 + i, 32, 3.1, 1, i * tau / 3), -0.09) for i in range(3)
        ]
        core = fx.part("sole", self.color + "glow")
        star = fx.part("ember", "dark_blaze")
        streams = [fx.part(f"line{i}", "dark_flow", zeal.channel(i * pi), -0.18) for i in range(2)]
        player = self.player(0)
        spikes = [fx.part(f"spike{i}", "umbra") for i in range(7)]
        shock = fx.part("shock", "pulse", zeal.ground_quad(1, 1, 0))
        for f in fx.keys:
            eye, _ = self.camera(f)
            center = [0, 13 + self.lift(f), self.stride(f)]
            hand = pulse(f, 87, 21, 12)
            force = pulse(f, 109, 14, 45)
            for i, tr in enumerate(spikes):
                edge = i - 3
                height = (1 - 0.125 * abs(edge)) * force
                p = add3(center, [edge * (4.8 + force), 7 + 9 * force, -11])
                tr.show(
                    f,
                    p,
                    mul3(euler([0, 0, -7 * edge]), billboard(center, eye)),
                    [2.8 + force, 42 * height, 1],
                    30 * force,
                )
            shock.show(f, [0, 0.26, 0], kit.IDENTITY, 64 * ease_out(span(f, 94, 115)), 31 * pulse(f, 97, 3, 18))
            kick = ramp(f, 151, 179)
            tail = 1 - ramp(f, 182, 193)
            boot = foot(player, self.side, f)
            fist = kit.world_point(player, ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"], f, [-1, 0, 0])
            point = lerp3(fist, boot, kick)
            charge = max(hand, kick) * tail
            core.show(f, point, billboard(point, eye), 9 + 3 * sin(f * 0.49), 30 * charge)
            star.show(f, point, billboard(point, eye, 11 * f), 4 + 1.4 * sin(f * 0.39), 29 * charge)
            for i, arc in enumerate(arcs):
                radius = (1 - 0.86 * pulse(f, 96, 9, 8)) * (1 - 0.7 * kick)
                lock = 1 - ramp(f, 118, 136) + ramp(f, 151, 175)
                arc.show(
                    f,
                    lerp3(center, boot, kick),
                    euler([0, 14 * f + i * 7, 0]),
                    [radius, radius, radius],
                    25 * tail * lock,
                )
            for i, stream in enumerate(streams):
                start = add3(center, [0, 6, -7])
                axis = sub3(boot, start)
                stream.show(
                    f,
                    start,
                    mul3(euler([0, 0, 6 * f]), kit.aim(axis)),
                    [1, 1, hypot(*axis)],
                    30 * tail * ramp(f, 149, 164),
                )
        fx.save(shadow_texture)
        self.flight()


def fibre_texture(name):
    colors = [
        (84, 5, 31),
        (148, 6, 46),
        (199, 8, 49),
        (238, 25, 49),
        (255, 53, 60),
        (255, 96, 105),
        (255, 179, 168),
        (255, 239, 211),
    ]

    def stroke(x, y):
        edge = 1 - abs(x)
        strand = exp(-abs(x + 0.38 - 0.055 * sin(y * 4)) * 20)
        light = 0.23 + 0.4 * edge + 0.47 * strand + 0.12 * sin(14 * x + 0.3 * sin(6 * y))
        return light, smooth(4 * edge) * (0.8 + 0.2 * cos(8 * x))

    shader = {
        "fibre": stroke,
        "halo": lambda x, y: (0.3 + 0.32 * exp(-6 * (x * x + y * y)), exp(-3.9 * (x * x + y * y))),
        "rim": lambda x, y: (0.39 + 0.51 * exp(-abs(hypot(x, y) - 0.76) * 24), exp(-abs(hypot(x, y) - 0.74) * 12)),
    }[name]
    return effectmodel.texture(name, 64, 64, *paint_a5i3((64, 64), shader, samples=2, max_alpha=31), colors)


def sinew(phase, length):
    rows = []
    for i in range(19):
        u = i / 18
        a = phase + 1.12 * u
        width = (0.19 + 1.34 * sin(pi * u) ** 0.9) * (1 - u**2)
        radius = 1.6 + 3.6 * sin(pi * u) ** 1.5 + 1.2 * u
        rows.append(
            [
                (
                    [(radius + s * width) * cos(a), (radius + s * width) * sin(a), -0.7 - length * u],
                    ((1 + s) * 0.5, u),
                    WHITE,
                )
                for s in (-1, 1)
            ]
        )
    return [a + b[::-1] for a, b in pairwise(rows)]


def contraction(move):
    fx = Effect(move, 3, "sinews")
    bands = [fx.part(f"fibre{i}", "fibre", sinew(i * tau / 6, 39 + i % 3 * 10)) for i in range(6)]
    rim = fx.part("rim", "rim")
    halo = fx.part("halo", "halo")
    shock = fx.part("surge", "rim")
    for f in fx.keys:
        if f < move.hit:
            continue
        b = move.ball(f)
        aim = kit.aim(move.direction(max(f, move.release)))
        eye, _ = move.camera(f)
        face = billboard(b, eye)
        u = span(f, move.hit, move.hit + 9)
        power = ramp(f, move.hit, move.hit + 2)
        halo.show(f, sub3(b, scale3(face[6:], 2.3)), face, 10 + 2 * sin(f * 0.73), 30 * power)
        rim.show(f, add3(b, scale3(face[6:], 2.08)), face, 3.2, 30 * power)
        shock.show(f, move.ball(move.hit), face, 3 + 20 * u, 31 * power * (1 - u))
        reach = ease_out(span(f, move.release - 1, move.release + 10))
        for i, tr in enumerate(bands):
            squeeze = (0.88 + 0.16 * cos((f - move.release) * 0.57)) * reach
            rot = mul3(euler([0, 0, 1.5 * f]), aim)
            tr.show(f, b, rot, [squeeze, squeeze, reach * (0.95 + 0.09 * sin(f * 0.48 + i))], 29 * reach)
    fx.save(fibre_texture)


class BrainForce(Shot):
    source, side = 104020, "L"
    hit, release, hide, rush = 112, 116, 128, 149
    color = ""
    banner = 24
    EFFECTS: ClassVar = {1: range(5), 2: (3, 4), 3: range(4, 7)}
    speedlines = (4, 5, 6)
    cues: ClassVar = [
        (1, "stir"),
        (12, "plant"),
        (37, "kick"),
        (62, "kick"),
        (62, "cross"),
        (11, "touch"),
        (12, "heart"),
        (24, "rise"),
        (36, "touch_back"),
        (37, "cross"),
        (40, "surge"),
        (51, "spread"),
        (61, "touch"),
        (62, "torrent"),
        (75, "draw"),
        (82, "plant"),
        (86, "spring"),
        (92, "rise"),
        (106, "whip"),
        (112, "kick"),
        (113, "cross"),
        (116, "break"),
        (120, "flight"),
        (133, "pass"),
        (151, "final"),
    ]

    def __init__(self):
        super().__init__(450, [0, 32, 60, 80, 100, 128, 149, 173])

    def ball(self, f):
        for start, end, height in [(-13, 12, 11), (12, 37, 10), (37, 62, 13)]:
            if f <= end:
                u = span(f, start, end)
                return [0, 24.3 + 4 * height * u * (1 - u), 2.3]
        u = span(f, 62, 112)
        drive = max(0, f - self.release)
        return [
            1.8 * u - 14 * sin(pi * drive / 56),
            24.3 + 7.7 * u + 58 * u * (1 - u) - 0.007 * drive**2,
            2.3 + 10.7 * u + 8.7 * drive,
        ]

    def ball_scale(self, f):
        if f > 70:
            return super().ball_scale(f)
        beat = max(pulse(f, t, 2, 3) for t in (12, 37, 62))
        return [1 + 0.32 * beat, 1 - 0.43 * beat, 1 + 0.32 * beat]

    def player(self, size, actor=0):
        j = body(size, self.FRAMES)
        height = j["waist"]["t"][0][1]
        for f in range(self.FRAMES):
            t = min((12, 37, 62), key=lambda v: abs(f - v))
            beat = pulse(f, t, 4, 6)
            load = pulse(f, t - 4, 7, 4)
            thrust = pulse(f, t + 2, 4, 8)
            recover = pulse(f, t + 8, 5, 5)
            sideway = sin((f - 12) * pi / 25)
            pose(
                j,
                size,
                f,
                101190,
                24 + 3 * sin(f * 0.21),
                [1.25 * sideway, height - 1.25 - (2 if size == 2 else 3.5) * load + 1.3 * beat - 1.8 * recover, 0],
            )
            j["waist"]["r"][f] = euler([9 * load - 6 * thrust, 14 * sideway, 5 * sideway])
            j["head"]["r"][f] = euler([-26 - 21 * load + 17 * thrust, -7 * sideway, 5 * sideway])
            j["chest"]["r"][f] = euler([-9 - 22 * load + 22 * thrust + 9 * recover, -10 * sideway, -8 * sideway])
            neck = kit.world_point(j, beyond.HEAD, f)
            j["waist"]["t"][f] = add3(j["waist"]["t"][f], scale3(sub3([0, 18.6, 0], neck), beat))
            for sign, side in ((1, "L"), (-1, "R")):
                j["arm1" + side]["r"][f] = euler(
                    [
                        0,
                        sign * (31 * thrust - 18 * load) + 13 * sideway,
                        sign * (-56 + 42 * load + 24 * thrust) + 13 * sideway,
                    ]
                )
                j["arm2" + side]["r"][f] = euler([0, -sign * (36 + 29 * load), sign * 24])
                kit.place_foot(j, side, f, [sign * 2.9, 1.8, sign * 1.4], 1, kit.yaw(sign * 11))
            if f >= 68:
                key = 11 + 3 * span(f, 68, 82) + 3 * span(f, 82, 90) + 2 * span(f, 90, 104)
                key += 2 * span(f, 104, 109) + 3 * span(f, 109, 112) + 0.5 * span(f, 112, 116) + 4 * span(f, 116, 124)
                y = (
                    height
                    - 4 * pulse(f, 82, 10, 7)
                    + (33 - height) * ease_out(span(f, 83, 111), 1.82)
                    - 0.047 * min(20, max(f - 112, 0)) ** 2
                )
                self.strike(j, size, f, key, [0, y, 0], ramp(f, 68, 79))
        blend_transition(j, "arm", 106, 118)
        if size == 2:
            blend_transition(j, "leg", 2, 82)
        return self.align(j)

    def camera(self, f):
        if f < 60:
            t = 12 if f < 32 else 37
            u = span(f, t - 8, t + 16)
            close = pulse(f, t, 7, 12)
            eye = (
                [-32 + 19 * u, 22 - 8 * u, 38 - 9 * close]
                if t == 12
                else [33 - 17 * u, 28 - 7 * u, 26 + 16 * u - 7 * close]
            )
            return add3(eye, shake(f, t, 1.28)), [0, 21 + 0.33 * (self.ball(f)[1] - 24), 1]
        if f < 80:
            u = span(f, 60, 80)
            return add3([-22 + 25 * u, 17 + 23 * u, 33 + 9 * u], shake(f, 62, 1.7)), add3(
                self.ball(f), [0, -3 + 3 * u, 0]
            )
        if f < 100:
            u = span(f, 80, 100)
            return [-26 - 36 * u, 5 + 9 * u, 51 - u * 23], [0, 21 + 9 * u, 4]
        if f < self.hide:
            u = span(f, 100, 112)
            v = ease_out(span(f, 116, self.hide))
            return add3([-48 + 7 * u - 89 * v, 29 + 4 * u, 16 - 12 * u + 49 * v], shake(f, 112, 1.8)), [
                0,
                33,
                6 + 49 * v,
            ]
        b = self.ball(f)
        if f < self.rush:
            u = span(f, self.hide, self.rush)
            return add3(b, [32 + 29 * u, 18 - 25 * u, 24 - 39 * u]), add3(b, [0, 0, -9 - 11 * u])
        u = span(f, self.rush, self.FRAMES)
        return add3(b, [42 * (1 - u), 10 - 9 * u, 51 - 44 * u]), add3(b, [0, 0, -12 * (1 - u)])

    def roll(self, f):
        return 5 * sin(f * 0.07) - 15 * pulse(f, 94, 14, 6) + 12 * pulse(f, 112, 12, 14)

    def art(self):
        fx = Effect(self, 1, "cognition")
        impact = fx.part("contact", "sea_blaze")
        wave = fx.part("pressure", "sea_pulse")
        orb = fx.part("bubble", "sea_bubble")
        halo = fx.part("light", "sea_glow")
        wings = [fx.part(f"feather{i}", "wing") for i in range(6)]
        echoes = [fx.part(f"pulse{i}", "sea_pulse") for i in range(2)]
        spark = fx.part("spark", "sea_point", zeal.spray(19, 25))
        for f in fx.keys:
            b = self.ball(f)
            eye, _ = self.camera(f)
            face = billboard(b, eye)
            t = min((12, 37, 62), key=lambda v: abs(f - v))
            beat = pulse(f, t, 1, 6)
            h = span(f, t, t + 9)
            charge = 0.65 * ramp(f, 10, 13) + 0.35 * ramp(f, 34, 39)
            center = add3(self.ball(t), [0, -1.45, 0])
            impact.show(f, add3(center, scale3(face[6:], 2.3)), face, 7 + 6 * h, 31 * beat)
            wave.show(f, center, face, [4 + 13 * h, 1 + 5 * h, 1], 31 * (1 - h) if f >= t else 0)
            u = span(f, self.hit, self.hit + 6)
            front = add3(b, scale3(face[6:9], 2.2))
            size = 3.6 + 1.6 * charge + 0.35 * sin(f * 0.51)
            orb.show(
                f,
                front,
                face,
                [size * (1 + u + 0.4 * beat), size * (1 + u - 0.45 * beat), 1],
                30 * ramp(f, 10, 14) * (1 - u) ** 4,
            )
            halo.show(f, sub3(b, scale3(face[6:9], 3)), face, size * 2.1, 25 * charge * (1 - u))
            spark.show(f, b, billboard(b, eye, f * 2), size * 2.8, 26 * charge * (1 - u))
            for i, tr in enumerate(echoes):
                v = (f - 12 + 12 * i) % 25 / 25
                tr.show(f, front, face, 3 + 10 * v, 29 * charge * (1 - v) * (1 - u))
            for i, wing in enumerate(wings):
                s = 1 if i < 3 else -1
                layer = i % 3
                spread = ramp(f, 34 + layer * 3, 50 + layer * 3) * (1 - u)
                angle = 0.59 - 0.31 * layer + 0.32 * sin(f * 0.43) - 0.58 * beat + 0.38 * span(f, 99, 111)
                reach = (12 - layer * 2) * spread
                pos = [s * (size * 0.61 + 0.55 * reach * cos(angle)), 0.55 * reach * sin(angle) - 0.35 * layer, 0]
                rot = mul3(euler([0, 180 if s < 0 else 0, s * (angle * 180 / pi - 45)]), face)
                wing.show(f, add3(b, apply3(pos, face)), rot, [reach * 0.61, reach * 0.61, 1], 31 * spread)
        fx.save(texture)
        fx = Effect(self, 2, "rupture")
        chips = [fx.part(f"glass{i}", "sea_bubble") for i in range(11)]
        for f in fx.keys:
            if f < self.hit:
                continue
            u = span(f, self.hit, self.hide)
            for i, tr in enumerate(chips):
                a = i * tau / 11
                r = 3 + (15 + i % 4 * 5) * ease_out(u, 1.5)
                p = add3(self.ball(self.hit), [sin(a * 3) * r * 0.4, r * cos(a) - 7 * u * u, r * sin(a)])
                tr.show(f, p, euler([i * 37 + u * 320, 80 + i * 5, u * 244]), [0.6, 1.7, 1], 31 * (1 - u))
        fx.save(texture)
        contraction(self)


def breaker():
    mesh = []
    for i in range(24):

        def edge(j):
            u = j / 24
            angle = tau * u
            crest = (7 + 5 * sin(angle * 3) + 3 * cos(angle * 7)) * (0.23 + 0.93 * max(0, -sin(angle)))
            return [
                ([r * cos(angle), y, r * sin(angle)], (s, v), WHITE)
                for r, y, s, v in ((28, -2, 0, 1), (24, crest, 1, 0))
            ]

        a, b = edge(i), edge(i + 1)
        mesh.append([a[0], a[1], (b[1][0], (0, 0), WHITE), (b[0][0], (1, 1), WHITE)])
    return mesh


def trident_mesh():
    mesh = []

    def shaft(path):
        rings = []
        for x, y, r in path:
            ring = []
            for i in range(8):
                a = i * pi / 4
                gloss = (0.42, 0.68, 1, 0.87, 0.51, 0.65, 0.89, 0.62)[i]
                ring.append(([x + r * cos(a), y, r * sin(a)], (0.5, 0.5), (gloss, gloss**1.55, 0.5 * gloss**3)))
            rings.append(ring)
        for a, b in pairwise(rings):
            for i in range(8):
                mesh.append([a[i - 1], a[i], b[i], b[i - 1]])

    shaft(
        [
            (0, -43, 0.08),
            (0, -39, 1.2),
            (0, -14, 1.2),
            (0, -12, 2.6),
            (0, -9, 2.6),
            (0, -8, 1.5),
            (0, 5, 1.5),
            (0, 4, 3.6),
            (0, 14, 0.04),
        ]
    )
    for side in (-1, 1):
        shaft(
            [
                (0, -12, 1.6),
                (7 * side, -10, 1.6),
                (9 * side, -8, 1.4),
                (9 * side, 2, 1.1),
                (9 * side, 1, 2.7),
                (9 * side, 9, 0.03),
            ]
        )
    return mesh


class Trident(Shot):
    source, side = 104170, "R"
    size = 3.6
    hit, release, hide, rush = 116, 120, 134, 163
    banner = 15
    EFFECTS: ClassVar = {1: range(5), 2: (3, 4, 5, 6), 3: (4, 5, 6)}
    speedlines = (3, 5, 6)
    bank = "3D_9740"
    cues: ClassVar = [
        (2, "ripple"),
        (9, "undertow"),
        (22, "open"),
        (36, "breach"),
        (47, "call"),
        (61, "wash"),
        (75, "glint"),
        (81, "inhale"),
        (97, "roar"),
        (108, "surge"),
        (116, "smash"),
        (124, "breach"),
        (132, "glint"),
        (145, "surge"),
        (161, "wash"),
        (171, "smash"),
    ]

    def __init__(self):
        from genjuu_storm import SOUNDS

        self.sounds = SOUNDS
        super().__init__(504, [0, 31, 65, 85, 104, 134, 163, 188])

    def growth(self, f):
        return 1 + (self.size - 1) * ramp(f, 23, 71)

    def player(self, size, actor=0):
        j = body(size, self.FRAMES)
        j["root"]["s"] = [[self.growth(f)] * 3 for f in range(self.FRAMES)]
        height = j["waist"]["t"][0][1]
        for f in range(self.FRAMES):
            load = pulse(f, 28, 13, 11) + pulse(f, 92, 13, 15)
            y = height - 1.3 - 2.25 * load + 0.85 * pulse(f, 51, 15, 14)
            pose(j, size, f, 100450, 3 + 16 * span(f, 0, 81), [0, y, 0])
            if f >= 71:
                key = 31 + 5 * span(f, 71, 94) + 2 * span(f, 94, 106) + span(f, 106, 113)
                key += span(f, 113, 116) ** 1.8 + 0.6 * span(f, 116, 120) + 6 * span(f, 120, 130)
                drive = span(f, 102, 116)
                self.strike(
                    j,
                    size,
                    f,
                    key,
                    [0, y + (16 - y) * drive**1.65 - 0.021 * min(max(f - 120, 0), 15) ** 2, 0],
                    ramp(f, 71, 84),
                )
            for sign, side in ((1, "L"), (-1, "R")):
                plant = 1 - ramp(f, 94 if sign < 0 else 102, 108 if sign < 0 else 113)
                step = ramp(f, 60, 82) if sign > 0 else ramp(f, 39, 60)
                x = sign * (3.2 + 1.1 * step)
                z = sign * (1.4 + 2.1 * step)
                lift = sin(step * pi) * 3.7
                kit.place_foot(j, side, f, [x, 1.74 + lift, z], plant, kit.yaw(sign * 14))
        for f in range(116, self.FRAMES):
            finish = ramp(f, 117, 129)
            thigh = j["leg1R"]["r"]
            thigh[f] = mul3(thigh[f], euler([-33 * finish, 0, 0]))
            j["root"]["t"][f] = [0, 0, 19 * finish]
        blend_transition(j, "leg", 92, 112)
        return self.align(j)

    def ball(self, f):
        if f > 132:
            return [0, -250, 0]
        return self.spear(f)

    def spear(self, f):
        u = span(f, 78, 116)
        t = max(0, f - self.release)
        return [
            -3,
            3.2 + 9 * ramp(f, 4, 35) + 44 * u + 18 * sin(pi * u) - 31 * t / 68,
            8 + 11 * ramp(f, 22, 71) + 25 * u + 6.6 * t,
        ]

    def ball_scale(self, f):
        return scale3(super().ball_scale(f), (1 + 0.8 * ramp(f, 23, 75)) * (1 - ramp(f, 122, 131)))

    def camera(self, f):
        b = self.spear(f)
        if f < 31:
            u = span(f, 0, 31)
            return [28 - 49 * u, 4 + 6 * u, 43 + 20 * u], [0, 12, 4]
        if f < 65:
            u = span(f, 31, 65)
            return [-35 - 38 * u, 5 + 9 * u, 81 + 49 * u], [0, 19 + 23 * u, 2]
        if f < 85:
            u = span(f, 65, 85)
            return [36 - 71 * u, 51, 99 - 24 * u], [0, 68 - 3 * u, 0]
        if f < 104:
            u = span(f, 85, 104)
            return [-93 - 62 * u, 29 + 37 * u, 125 - 71 * u], [0, 43, 19]
        if f < 134:
            u = span(f, 104, 134)
            return add3([-176 - 55 * u, 31 + 29 * u, 93 - 53 * u], shake(f, 116, 4)), [0, 52, 24 + 45 * u]
        if f < 163:
            u = span(f, 134, 163)
            return add3(b, [-115 + 34 * u, 14 - 23 * u, 16 + 18 * u]), add3(b, [0, 0, -13])
        u = span(f, 163, 188)
        return add3(b, [-81 + 68 * u, 8 - 13 * u, 94 - 71 * u * u]), add3(b, [0, 0, -9])

    def roll(self, f):
        return -9 * sin(f * 0.073) + 12 * pulse(f, 115, 11, 10)

    def art(self):
        fx = Effect(self, 1, "tempest")
        water = [fx.part(f"sea{i}", "nami_sea", breaker(), -0.055 - 0.02 * i) for i in range(3)]
        foam = [fx.part(f"spray{i}", "nami_awa", zeal.sweep(21, 27, 11, 1.05, i * pi), -0.11) for i in range(2)]
        crests = [fx.part(f"crest{i}", "nami_giza") for i in range(5)]
        for f in fx.keys:
            eye, _ = self.camera(f)
            size = self.growth(f)
            for i, tr in enumerate(water):
                s = size * (0.77 + 0.34 * i + 0.08 * sin(0.2 * f + i))
                tr.show(f, [0, 0, -6 * size], kit.yaw(16 * sin(0.19 * f + i)), [s, s * (1.35 - 0.28 * i), s], 29)
            for i, tr in enumerate(foam):
                tr.show(f, [0, 2 * size, -9 * size], kit.yaw(7 * f + 36 * i), [size, 0.44 * size, size], 22)
            for i, tr in enumerate(crests):
                u = (f / 24 + i * 0.2) % 1
                a = pi + pi * (i + 0.5) / 5 + 0.2 * sin(f * 0.14 + i)
                p = scale3([19 * cos(a), 4 + 21 * sin(pi * u), 19 * sin(a)], size)
                tr.show(f, p, billboard(p, eye, 17 * cos(a)), size * (5 + 5 * u), 24 * sin(pi * u))
        fx.save(texture)
        fx = Effect(self, 2, "poseidon")
        spear = fx.part("fork", "wash", trident_mesh(), opaque=True)
        jewels = [fx.part(f"star{i}", "gold_blaze") for i in range(3)]
        for f in fx.keys:
            if f < self.release:
                continue
            b = self.spear(f)
            eye, _ = self.camera(f)
            axis = unit([0, -31 / 68, 6.6])
            rot = kit.basis(unit(kit.cross(axis, [-1, 0, 0])), axis, [-1, 0, 0])
            twist = mul3(euler([0, 15 * sin(0.21 * f), 0]), rot)
            size = ease_out(span(f, 120, 139))
            spear.show(f, b, twist, size, 31)
            for i, tr in enumerate(jewels):
                p = add3(b, apply3(scale3([(i - 1) * 9, 14 if i == 1 else 9, 0], size), twist))
                tr.show(f, p, billboard(p, eye, 9 * f), size * (5 + sin(0.31 * f)), 30)
        fx.save(texture)
        fx = Effect(self, 3, "riptide")
        streams = [fx.part(f"tide{i}", "nami_sea", zeal.sweep(10 + i, 66, 9, 0.85, i * pi), -0.16) for i in range(2)]
        dust = fx.part("foam", "nami_awa_b", zeal.spray(3, 32, True))
        crash = fx.part("blast", "sea_blaze")
        core = fx.part("trail", "sea_jet")
        for f in fx.keys:
            b = self.spear(f)
            eye, _ = self.camera(f)
            power = pulse(f, self.hit, 4, 15)
            crash.show(f, b, billboard(b, eye, f * 6), 12 + 42 * power, 30 * power)
            dust.show(f, b, billboard(b, eye, f * 2), 24 + 55 * ease_out(span(f, 115, 131)), 31 * power)
            if f <= self.release:
                continue
            axis = unit([0, -31 / 68, 6.6])
            amount = ease_out(span(f, 120, 133))
            p = sub3(b, scale3(axis, 41 * amount))
            core.show(f, p, kit.ribbon(p, b, eye), [14, 43 * amount, 1], 30)
            for i, tr in enumerate(streams):
                rotation = mul3(euler([90, 13 * f + i * 20, 0]), kit.aim(axis))
                tr.show(f, p, rotation, [1, amount, 1], 29)
        fx.save(texture)


class ZealRocket(Shot):
    hit, release, hide, rush = 92, 95, 109, 154
    color = "sun_"
    banner = 17
    speedlines = (3, 5)
    EFFECTS: ClassVar = {1: range(4), 2: range(1, 4), 3: range(3, 6)}
    cues: ClassVar = [
        (2, "stir"),
        (5, "touch"),
        (8, "step"),
        (12, "heart"),
        (22, "touch_back"),
        (25, "step"),
        (32, "heart"),
        (37, "plant"),
        (41, "snarl"),
        (48, "heart"),
        (52, "surge"),
        (58, "fold"),
        (61, "cross"),
        (64, "spring"),
        (66, "torrent"),
        (69, "roar"),
        (75, "spread"),
        (78, "rush"),
        (81, "rise"),
        (84, "draw"),
        (89, "whip"),
        (92, "kick"),
        (94, "strain"),
        (96, "break"),
        (99, "flight"),
        (108, "rush"),
        (127, "pass"),
        (137, "flight"),
        (154, "rush"),
        (166, "final"),
    ]

    def __init__(self):
        super().__init__(449, [0, 33, 56, 79, 109, 154, 179])

    @staticmethod
    def stride(f):
        return min(0, (f - 38) * 1.7)

    def player(self, size, actor=0):
        j = body(size, self.FRAMES)
        motion = stock(104230, size)
        keys = kit.pose_track(
            [
                (0, [37]),
                (30, [37]),
                (44, [45]),
                (61, [51]),
                (82, [60]),
                (86, [63]),
                (88, [64]),
                (90, [64.76]),
                (92, [66]),
                (94, [68]),
                (96, [71]),
                (99, [72]),
                (109, [73]),
                (self.FRAMES, [73]),
            ],
            self.FRAMES,
        )
        anchor = [-1.8, 2, 8.5]
        for f, (key,) in enumerate(keys):
            run(j, size, f, f + 10, 0, self.stride(f))
            if f < 29:
                continue
            base = int(key)
            weight = ramp(f, 29, 39)
            hips = motion["waist"]["t"]
            pose(j, size, f, 104230, key, lerp3(hips[base], hips[base + 1], key - base), weight)
            j["root"]["t"][f] = [0, 0, self.stride(f)]
            if f == self.hit:
                toe = foot(j, "R", f)
                shift = sub3(anchor, toe)
                shift[1] = 0
                shift[2] -= (4 - (toe[1] - 2) ** 2) ** 0.5
        blend_transition(j, "leg", 93, 101)
        for f in range(29, self.FRAMES):
            j["root"]["t"][f] = add3(j["root"]["t"][f], scale3(shift, ramp(f, 29, 39)))
        return j

    def ball(self, f):
        if f < 38:
            return lerp3(control(f + 10, 0, self.stride(f)), [-1.8, 2, 8.5], ramp(f, 31, 38))
        u = max(0, f - self.release) / 84
        return [-1.8, 2 + 4 * 163 * u * (1 - u) + 14 * u, 8.5 + 490 * u]

    def camera(self, f):
        b = self.ball(f)
        if f < 33:
            u = span(f, 0, 33)
            z = self.stride(f)
            return [-31 + 28 * u, 6 + 9 * u, z + 28 + 20 * u], [0, 9 + 4 * u, z + 6]
        if f < 56:
            u = span(f, 33, 56)
            return [-23 + 17 * u, 9 + 4 * u, 41 - 7 * u], [0, 12 + 3 * u, 3]
        if f < 79:
            u = span(f, 56, 79)
            return [-32 - 13 * u, 5 + 9 * u, -31 + 38 * u], [0, 11, -4 + 3 * u]
        if f < self.hide:
            u = span(f, 79, 92)
            pull = ease_out(span(f, 95, 109))
            return add3(
                [-52 + 7 * u - 122 * pull, 5 + 4 * u + 34 * pull, 21 - 27 * u + 29 * pull], shake(f, 92, 1.7)
            ), [0, 11 + 32 * pull, 5 + 41 * pull]
        if f < self.rush:
            u = span(f, self.hide, self.rush)
            return [-155 - 204 * sin(pi * u), 64 + 61 * u, b[2] + 74 - 148 * u], [0, b[1] - 18, b[2] - 38]
        return self.finish_camera(f)

    def roll(self, f):
        return (
            -7 * pulse(f, 23, 23, 10)
            + 9 * pulse(f, 61, 5, 18)
            - 13 * pulse(f, 93, 14, 16)
            + 11 * pulse(f, 129, 20, 25)
        )

    def art(self):
        j = self.player(0)
        fx = Effect(self, 1, "afterburn")
        fire = fx.part("flame", "sun_mantle", zeal.plume(0), -0.064)
        streaks = [
            fx.part(
                f"jet{i}",
                "gold_flow" if i % 2 else "sun_current",
                zeal.sweep(7 + i, 26, 1.5 + i * 0.21, 1.12, i * pi / 2),
                -0.14,
            )
            for i in range(4)
        ]
        embers = fx.part("sparks", "gold_point", zeal.spray(25, 29))
        for f in fx.keys:
            eye, _ = self.camera(f)
            hip = kit.world_point(j, ["waist", "root"], f)
            boot = foot(j, "R", f)
            gather = ramp(f, 47, 86)
            power = ramp(f, 2, 33) * (1 - ramp(f, 92, 100))
            p = lerp3(hip, boot, gather)
            face = billboard(p, eye)
            size = 1 - 0.62 * gather
            fire.show(f, sub3(p, scale3(face[6:], 6 * size)), face, size, 30 * power)
            for i, tr in enumerate(streaks):
                tr.show(f, p, euler([9 * sin(0.2 * f), f * 12, 6]), size, 30 * power)
            embers.show(f, p, billboard(p, eye, f * 3), 26 * size, 30 * power)
        fx.save(texture)
        fx = Effect(self, 2, "ignition")
        streams = [
            fx.part(f"stream{i}", t, zeal.channel(i * pi), -0.13) for i, t in enumerate(("sun_current", "gold_flow"))
        ]
        core = fx.part("heat", "sun_glow")
        sun = fx.part("flare", "gold_blaze")
        for f in fx.keys:
            eye, _ = self.camera(f)
            boot = foot(j, "R", f)
            power = ramp(f, 45, 79) * (1 - ramp(f, 93, 98))
            for i, tr in enumerate(streams):
                start = [0, 19, -2]
                axis = sub3(boot, start)
                tr.show(f, start, mul3(euler([0, 0, 7 * f]), kit.aim(axis)), [0.66, 0.66, hypot(*axis)], 29 * power)
            core.show(f, boot, billboard(boot, eye), 9 + sin(f * 0.57), 30 * power)
            sun.show(f, boot, billboard(boot, eye, 12 * f), 6 + sin(f * 0.62), 29 * power)
        fx.save(texture)
        self.flight()
