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
from hissatsu_kit import (
    add3,
    apply3,
    billboard,
    ease_out,
    lerp3,
    pulse,
    scale3,
    shake,
    smooth,
    span,
    sub3,
    unit,
)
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


def shadow_spine():
    edges = []
    for i in range(17):
        u = i / 16
        width = (1 - u) ** 0.68 * (1 + 0.13 * sin(18 * u))
        edges.append([([side * width, 1 - 2 * u, 0], ((1 + side) / 2, u), WHITE) for side in (-1, 1)])
    return [a + b[::-1] for a, b in pairwise(edges)]


def shadow_vortex(phase, radius, width, turns):
    edges = []
    for i in range(35):
        u = i / 34
        angle = phase + tau * turns * u + 0.16 * sin(u * 22 + phase)
        flare = sin(pi * u) ** 0.58
        reach = (2.8 + radius * flare + 1.8 * u) * (1 + 0.17 * sin(3 * angle))
        half = width * flare * (1 + 0.24 * cos(7 * angle))
        edges.append(
            [
                (
                    [(reach + half * side) * cos(angle), (reach + half * side) * sin(angle), -58 * u + half * side],
                    ((1 + side) / 2, 2.8 * u),
                    WHITE,
                )
                for side in (-1, 1)
            ]
        )
    return [a + b[::-1] for a, b in pairwise(edges)]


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

    def flight(self):
        fx = Effect(self, 3, "launch")
        col = self.color
        flare = fx.part("burst", col + "blaze")
        sparks = fx.part("stars", col + "point", zeal.spray(17, 27, True))
        head = fx.part("corona", col + "glow")
        shadow = self.slot == 476
        flash = fx.part("glint", "eclipse" if shadow else col + "blaze")
        rings = [fx.part(f"wake{i}", col + "pulse") for i in range(2)]
        if shadow:
            core = fx.part("umbra", "umbra", shadow_spine())
            strands = [
                fx.part(f"vortex{i}", t, shadow_vortex(i * 2.4, r, w, n), speed)
                for i, (t, r, w, n, speed) in enumerate(
                    (
                        ("current", 2.8, 3.5, 1.35, -0.14),
                        ("dark_current", 4.2, 3.1, 1.48, -0.19),
                        ("flow", 5.7, 1.8, -1.31, -0.18),
                        ("flow", 4.9, 1.4, 1.32, -0.21),
                    )
                )
            ]
            shards = [fx.part(f"ash{i}", "point", zeal.spray(35 + i, 10)) for i in range(3)]
        else:
            jet = [fx.part(f"jet{i}", col + "jet") for i in range(5)]
            helix = fx.part("spiral", col + "current", zeal.sweep(5, 33, 2, 1.35, 0), -0.19)
        for f in fx.keys:
            b = self.ball(f)
            eye, _ = self.camera(f)
            hit = pulse(f, self.hit, 2, 7)
            pop = pulse(f, self.release, 2, 10)
            burn = ramp(f, self.hit - 1, self.hit + 2)
            launch = ease_out(span(f, self.release, self.release + 6))
            hot = max(hit, pop)
            center = self.ball(min(self.release, f))
            flare.show(f, center, billboard(center, eye, 9 * f), 6 + (15 if shadow else 22) * hot, 30 * hot)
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
                    6.1 + 0.21 * sin(f * 0.51),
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
            # Keep the wake clear of the foot during the follow-through.
            age = f - self.release
            tail = min(age * 0.57, 30)
            if shadow:
                reach = min(tail, 11)
                rear = self.ball(f - reach)
                length = hypot(*sub3(b, rear))
                ribbon = kit.ribbon(rear, b, eye)
                core.show(f, lerp3(b, rear, 0.5), ribbon, [8.2, length * 0.52, 1], 30)
                for i, strand in enumerate(strands):
                    spin = (16 + 2 * i) * age * (-1 if i == 2 else 1)
                    rotation = mul3(euler([0, 0, spin]), forward)
                    strand.show(f, b, rotation, [launch, launch, length * (1 - 0.08 * i) / 58], 30)
                for i, shard in enumerate(shards):
                    u = (age / 11 + i / 3) % 1
                    pos = lerp3(b, rear, u)
                    shard.show(f, pos, ribbon, [5 + 12 * u, 8 + 18 * u, 5], 28 * launch * sin(pi * u))
                continue
            twist = mul3(euler([90, f * 17, 0]), forward)
            grow = smooth(min(1, tail / 5))
            helix.show(f, sub3(b, scale3(axis, 16 * grow)), twist, [1, grow, 1], 29 * grow)
            for i, part in enumerate(jet):
                if 6 * i >= tail:
                    break
                rear = self.ball(f - min(tail, 6 * (i + 1)))
                tip = self.ball(f - max(0, 6 * i - 1))
                length = hypot(*sub3(tip, rear))
                size = [11 - i * 1.45, length * (0.53 if not i else 0.71), 1]
                part.show(f, lerp3(rear, tip, 0.5), kit.ribbon(rear, tip, eye), size, 30 - 3 * i)
        fx.save(shadow_texture if shadow else texture)


class ZealShadow(Shot):
    CROSS, ASCEND, AWAKEN = beyond.CROSS, beyond.ASCEND, beyond.AWAKEN
    HIT = hit = 181
    RELEASE = release = 187
    TRACK = hide = 200

    @classmethod
    def motion_time(cls, f):
        return f - (cls.release - cls.hit) * span(f, cls.hit, cls.release)

    @classmethod
    def lift(cls, f):
        f = cls.motion_time(f)
        rise = 75 * ease_out(span(f, 101, 131), 2.12)
        return rise - 0.0108 * max(0, min(200, f) - 131) ** 2 - 8 * ramp(f, 181, 194)

    @classmethod
    def stride(cls, f):
        f = cls.motion_time(f)
        t = max(0, min(200, f) - 101)
        return beyond.stride(f) + t * (0.155 + 0.004 * t)

    ramp = staticmethod(ramp)
    banner = 48
    EFFECTS: ClassVar = {1: range(6), 2: range(2, 6), 3: range(5, 8)}
    speedlines = (3, 7)

    color = ""
    source, side, key, rush = 100420, "L", 59, 224

    def __init__(self):
        super().__init__(476, [0, 44, 66, 101, 135, 160, self.hide, self.rush, self.rush + 18])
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
            (self.rush + 5, "final"),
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
            coil = ramp(f, 130, 156)
            thrust = pulse(f, 112, 11, 22)
            clench = pulse(f, 135, 20, 20)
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
                    16 * load - 10 * jump - 12 * thrust + 9 * coil,
                    -18 * raise_fist + 38 * slam + 14 * thrust - 41 * coil,
                    4 * raise_fist - 8 * slam,
                ],
                ramp(f, 35, 65),
            )
            turn(
                "chest",
                [
                    -8 * raise_fist + 28 * load + 13 * clench + 12 * coil,
                    -12 * raise_fist + 28 * slam - 48 * coil,
                    9 * raise_fist - 14 * slam,
                ],
                ramp(f, 29, 56),
            )
            turn(
                "head",
                [
                    -6 + 13 * ramp(f, 54, 71) + 21 * jump - 10 * clench - 22 * coil,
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
                swing = 14 - 77 * knee - 18 * clench + 15 * thrust * sign + coil * (12 + 14 * knee)
                turn("leg1" + side, [swing, -12 * sign, sign * 17])
                turn("leg2" + side, [28 + 47 * knee + 18 * clench + 14 * coil, 0, 0])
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
                [
                    0,
                    56 * raise_fist - 17 * slam - 63 * jump,
                    70 - 94 * raise_fist + 78 * slam + 24 * thrust - 41 * clench - 19 * coil,
                ],
                ramp(f, 19, 51),
            )
            turn(
                "arm2R",
                [0, 18 + 26 * raise_fist - 37 * slam, -64 * raise_fist + 58 * slam - 46 * jump - 25 * clench],
                ramp(f, 19, 51),
            )
            turn(
                "arm1L",
                [
                    0,
                    28 * raise_fist - 47 * slam + 39 * coil,
                    -74 + 16 * raise_fist + 44 * load + 38 * jump - 24 * thrust + 20 * clench - 26 * coil,
                ],
                ramp(f, 19, 50),
            )
            turn("arm2L", [0, -23 + 11 * slam - 25 * coil, 8 + 7 * raise_fist], ramp(f, 19, 50))
        for f in range(150, self.FRAMES):
            key = 40 + 10 * span(f, 150, 173) + 1.1 * span(f, 173, 178) + 6.9 * span(f, 178, 180) + span(f, 180, 181)
            key += 0.037 * span(f, self.hit, self.release) + 5.7 * span(f, self.release, 199)
            center = [0, self.lift(f) + 14, self.stride(f)]
            self.strike(j, size, f, key, center, ramp(f, 150, 160))
        blend_transition(j, "arm", 175, 185)
        return self.align(j)

    def ball(self, f):
        if f < self.hit:
            if f < 82:
                return beyond.dribble(f)
            u = span(f, 96, 125)
            return [
                -1.8 - 8 * pulse(f, 130, 28, 37),
                2 + 82 * ease_out(u, 1.95) - 22 * span(f, 125, 181) ** 2,
                self.stride(f) + 6.5 + 5.5 * ramp(f, 95, 151),
            ]
        t = max(0, f - self.release)
        return [-1.8, 62 - 56 * ease_out(t / 54, 1.7), self.stride(self.hit) + 12 + 7.9 * t]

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
            target = [0, 13 + 4 * pulse(f, 81, 15, 14), 0]
            return [-29 + 42 * u, 3 + 7 * u, 49 + 7 * u], add3(shake(f, 95, 2.35, 2.3), target)
        z = self.stride(f)
        if f < 135:
            u = span(f, 101, 135)
            return [43 - 50 * u, 65 - 24 * u, z + 56 - 16 * u], add3(
                [0, 11 + self.lift(f) + 3 * pulse(f, 105, 4, 11), z + 1], shake(f, 102, 2.4, 2.2)
            )
        if f < 160:
            u = span(f, 135, 160)
            return [17 + 9 * u, self.lift(f) + 8 - 9 * u, z + 19 + 16 * u * u], [0, self.lift(f) + 19 - 5 * u, z + 1]
        if f < self.hide:
            u = span(f, 160, 181)
            v = ease_out(span(f, 187, 200))
            eye = [-47 - 11 * u - 88 * v, 72 - 10 * u + 28 * v, z + 24 - 33 * u + 27 * v]
            target = lerp3([0, 77 - 17 * u, z + 3], self.ball(f), 0.57 * v)
            return eye, add3(target, add3(shake(f, self.hit, 2.0, 2.3), shake(f, self.release, 2.1, 1.9)))
        b = self.ball(f)
        if f < self.rush:
            u = span(f, self.hide, self.rush)
            return add3(b, [-49 - 16 * u, 24 - 28 * u, -36 + 46 * u]), add3(b, [0, 0, -14])
        u = span(f, self.rush, self.FRAMES)
        return [19 - 21 * u, 3.5, 478 + 21 * u], add3(b, [0, 0, -4])

    def roll(self, f):
        return beyond.roll(f) - 15 * pulse(f, 112, 11, 22) + 18 * pulse(f, 176, 16, 15) + 10 * pulse(f, 207, 7, 16)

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
        strand = exp(-abs(x + 0.38 - 0.125 * sin(y * tau)) * 20)
        light = 0.23 + 0.4 * edge + 0.47 * strand + 0.12 * sin(14 * x + 0.3 * sin(tau * y))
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
        a = phase + 1.87 * u + 0.17 * sin(3 * pi * u)
        width = (0.45 + 2.1 * sin(pi * u) ** 0.9) * (1 - u**2)
        radius = 1.4 + 3.5 * sin(pi * u) ** 1.5 + 1.2 * u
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
    bands = [fx.part(f"fibre{i}", "fibre", sinew(i * tau / 6, 39 + i % 3 * 10), -0.08 - i * 0.005) for i in range(6)]
    rim = fx.part("rim", "rim")
    halo = fx.part("halo", "halo")
    shock = fx.part("surge", "rim")
    rings = [fx.part(f"flex{i}", "rim") for i in range(2)]
    for f in fx.keys:
        if f < move.hit:
            continue
        b = move.ball(f)
        aim = kit.aim(move.direction(max(f, move.release)))
        eye, _ = move.camera(f)
        face = billboard(b, eye)
        u = span(f, move.hit, move.hit + 12)
        power = ramp(f, move.hit, move.hit + 6)
        halo.show(f, sub3(b, scale3(face[6:], 2.3)), face, 10 + 2 * sin(f * 0.73), 30 * power)
        rim.show(f, add3(b, scale3(face[6:], 2.08)), face, 3.2, 20 * power)
        shock.show(f, move.ball(move.hit), face, 3 + 20 * u, 31 * power * (1 - u))
        reach = ease_out(span(f, move.release - 1, move.release + 6))
        for i, tr in enumerate(bands):
            beat = (f - move.release) * 0.56 + i * 2.1
            squeeze = (1.05 + 0.32 * cos(beat)) * reach
            rot = mul3(euler([0, 0, 7 * f + 17 * sin(beat * 0.62)]), aim)
            tr.show(f, b, rot, [squeeze, squeeze, reach * (0.94 - 0.19 * cos(beat))], 30 * reach)
        for i, tr in enumerate(rings):
            phase = ((f - move.release) / 12 + i * 0.5) % 1
            pos = sub3(b, scale3(aim[6:], 4 + 32 * phase))
            tr.show(f, pos, aim, 4 + 5 * sin(pi * phase), 22 * sin(pi * phase) * reach)
    fx.save(fibre_texture)


def pressure_camera(f, eye, focus, *beats):
    for frame, strength in beats:
        camera, target = kit.shake_dual(f, frame, strength, decay=3.5, length=10)
        eye, focus = add3(eye, camera), add3(focus, target)
    return eye, focus


class PressureShot(Shot):
    def ball_rotation(self, f):
        wind = min(f - self.hit + 1, 0)
        launch = max(f - self.release, 0)
        return euler([22.5 * wind + 51 * max(0, launch - 6), 3 * wind + 3 * launch, 47 * min(launch, 6)])

    def ball_scale(self, f):
        push = ramp(f, self.hit - 1, self.hit + 1) * (1 - ramp(f, self.release - 1, self.release + 1))
        push *= 0.72 + 0.28 * ramp(f, self.hit + 1, self.release - 1)
        snap = pulse(f, self.release + 2, 2, 5)
        return [1 + 0.54 * push - 0.16 * snap, 1 + 0.54 * push - 0.16 * snap, 1 - 0.57 * push + 1.04 * snap]


class BrainForce(PressureShot):
    source, side = 104020, "L"
    header, hit, release, hide, rush = 16, 96, 108, 119, 142
    banner = 23
    EFFECTS: ClassVar = {1: range(5), 2: (3, 4, 5), 3: range(4, 8)}
    speedlines = (3, 5, 6, 7)
    cues: ClassVar = [
        (1, "stir"),
        (9, "plant"),
        (15, "touch"),
        (16, "kick"),
        (16, "heart"),
        (21, "rise"),
        (29, "surge"),
        (38, "spread"),
        (48, "cross"),
        (55, "torrent"),
        (61, "draw"),
        (66, "plant"),
        (71, "spring"),
        (75, "rise"),
        (89, "whip"),
        (96, "kick"),
        (97, "break"),
        (101, "cross"),
        (108, "final"),
        (111, "flight"),
        (126, "pass"),
        (145, "surge"),
    ]

    def __init__(self):
        super().__init__(450, [0, 29, 61, 75, 96, 108, 119, 142, 162])

    def ball(self, f):
        if f < self.header:
            v = (self.header - f) / self.header
            return [-2 * v, 24.3 + 23 * v - 7 * v * v, 2.3 + 4 * v]
        u = span(f, self.header, self.hit)
        drive = max(0, f - self.release)
        return [
            1.8 * u - 13 * sin(pi * drive / 54),
            24.3 + 7.7 * u + 102 * u * (1 - u) - 0.006 * drive**2,
            2.3 + 10.7 * u + 9.4 * drive,
        ]

    def ball_rotation(self, f):
        if f <= self.header + 2:
            return euler([22.5 * min(0, f - self.header + 2), 0, 0])
        if f < self.hit:
            turns = span(f, self.header + 2, self.hit - 1)
            return euler([1800 * turns, 360 * turns, 0])
        return super().ball_rotation(f)

    def ball_scale(self, f):
        if f > self.header + 3:
            return super().ball_scale(f)
        beat = pulse(f, self.header, 2, 3)
        return [1 + 0.34 * beat, 1 - 0.43 * beat, 1 + 0.34 * beat]

    def player(self, size, actor=0):
        j = body(size, self.FRAMES)
        height = j["waist"]["t"][0][1]
        for f in range(self.FRAMES):
            t = self.header
            beat = pulse(f, t, 4, 6)
            load = pulse(f, t - 5, 9, 5)
            thrust = pulse(f, t + 2, 4, 8)
            recover = pulse(f, t + 8, 5, 6)
            sideway = sin((f - t) * pi / 25)
            pose(
                j,
                size,
                f,
                101190,
                24 + 3 * sin(f * 0.21),
                [1.25 * sideway, height - 1.25 - (1.4 if size == 2 else 3.5) * load + 1.3 * beat - 1.8 * recover, 0],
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
            if f >= 44:
                key = 11 + 3 * ramp(f, 44, 67) + 2 * span(f, 67, 73) + 3 * span(f, 73, 85) + 2 * span(f, 85, 91)
                key += 3 * span(f, 91, 96) + 0.16 * span(f, 96, 108) + 4 * span(f, 108, 117)
                y = (
                    height
                    - 1
                    - (2.7 if size == 2 else 4) * pulse(f, 67, 9, 6)
                    + (34 - height) * ease_out(span(f, 70, 96), 1.7)
                    - 0.061 * min(max(f - 108, 0), 14) ** 2
                )
                self.strike(
                    j, size, f, key, [0, y, -5 + 5 * ramp(f, 67, 96) + 4 * ramp(f, 108, 118)], ramp(f, 44, 59)
                )
                if f >= 96:
                    twist = ramp(f, 96, 108)
                    for bone, angle in (("chest", 17), ("arm1R", -28), ("arm1L", 25), ("head", -13)):
                        j[bone]["r"][f] = mul3(j[bone]["r"][f], kit.yaw(twist * angle))
        blend_transition(j, "arm", 89, 104)
        if size == 2:
            blend_transition(j, "leg", 2, 68)
        return self.align(j)

    def camera(self, f):
        b = self.ball(f)
        if f < 29:
            u = span(f, 0, 29)
            eye = [-34 + 26 * u, 26 - 17 * u, 41 - 12 * pulse(f, 16, 14, 9)]
            return pressure_camera(f, eye, [0, 21 + 0.52 * (b[1] - 24), 1], (16, 1.9))
        if f < 61:
            u = span(f, 29, 61)
            radius = 26 + 23 * ease_out(u)
            return add3(b, [radius * sin(1.05 - 1.68 * u), -7 + 22 * u, radius * cos(1.05 - 1.68 * u)]), add3(
                b, [0, 1.5 * u, 0]
            )
        if f < 75:
            u = span(f, 61, 75)
            return pressure_camera(
                f,
                [30 - 17 * u, 5, 32 + 11 * u],
                [0, 14 - 4 * pulse(f, 67, 6, 5) + 8 * ramp(f, 69, 75), -3],
                (70, 1.25),
            )
        if f < 96:
            u = span(f, 75, 96)
            return [-62 + 19 * u, 11 + 24 * u, 45 - 29 * u], [0, 27 + 8 * ease_out(u), 5]
        if f < 108:
            u = span(f, 96, 108)
            return pressure_camera(f, [-27 + 10 * u, 36 - 8 * u, 7 + 11 * u], [1, 32, 11 + u], (96, 2.1))
        if f < 119:
            u = span(f, 108, 119)
            return pressure_camera(
                f, [-46 - 68 * u, 22 - 14 * u, 36 - 51 * u], [0, 31 - 3 * u, 5 + 49 * u], (108, 3.8)
            )
        if f < 142:
            u = span(f, 119, 142)
            return add3(b, [-48 - 31 * u, -10 + 32 * u, 23 - 41 * u]), add3(b, [0, 0, -12 - 10 * u])
        u = span(f, 142, self.FRAMES)
        return add3(b, [28 - 24 * u, 14 - 16 * u, 48 - 39 * u * u]), add3(b, [0, 0, -13 * (1 - u)])

    def roll(self, f):
        return -9 * sin(f * 0.07) - 15 * pulse(f, 88, 14, 8) + 18 * pulse(f, 97, 2, 16)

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
            t = self.header
            beat = pulse(f, t, 1, 6)
            h = span(f, t, t + 9)
            charge = ramp(f, 16, 35)
            center = add3(self.ball(t), [0, -1.45, 0])
            impact.show(f, add3(center, scale3(face[6:], 2.3)), face, 7 + 6 * h, 31 * beat)
            wave.show(f, center, face, [4 + 13 * h, 1 + 5 * h, 1], 31 * (1 - h) if f >= t else 0)
            u = span(f, self.hit, self.hit + 6)
            front = add3(b, scale3(face[6:9], 2.2))
            size = 2.25 + 3.7 * charge + 0.52 * sin(f * 0.51)
            orb.show(
                f,
                front,
                face,
                [size * (1 + u + 0.4 * beat), size * (1 + u - 0.45 * beat), 1],
                30 * ramp(f, 17, 31) * (1 - u) ** 4,
            )
            halo.show(f, sub3(b, scale3(face[6:9], 3)), face, size * 2.1, 25 * charge * (1 - u))
            spark.show(f, b, billboard(b, eye, f * 2), size * 2.8, 26 * charge * (1 - u))
            for i, tr in enumerate(echoes):
                v = (f - 16 + 8 * i) % 16 / 16
                tr.show(f, front, face, 3 + 10 * v, 29 * charge * (1 - v) * (1 - u))
            for i, wing in enumerate(wings):
                s = 1 if i < 3 else -1
                layer = i % 3
                spread = ramp(f, 35 + layer * 3, 46 + layer * 3) * (1 - u)
                angle = (
                    0.59 - 0.31 * layer + 0.39 * sin(f * 0.35 - layer * 0.28) - 0.58 * beat + 0.38 * span(f, 75, 92)
                )
                reach = (12 - layer * 2) * spread * (1 - 0.52 * ramp(f, 77, 94))
                pos = [s * (size * 0.61 + 0.55 * reach * cos(angle)), 0.55 * reach * sin(angle) - 0.35 * layer, 0]
                rot = mul3(euler([0, 180 if s < 0 else 0, s * (angle * 180 / pi - 45)]), face)
                wing.show(f, add3(b, apply3(pos, face)), rot, [reach * 0.61, reach * 0.61, 1], 31 * spread)
        fx.save(texture)
        fx = Effect(self, 2, "rupture")
        chips = [fx.part(f"glass{i}", "sea_bubble") for i in range(11)]
        flash = fx.part("break", "sea_blaze")
        sparks = fx.part("impact", "sea_point", zeal.spray(7, 25, True))
        for f in fx.keys:
            if f < self.hit:
                continue
            u = span(f, self.hit, self.release + 2)
            b = self.ball(self.hit)
            eye, _ = self.camera(f)
            face = billboard(b, eye, 14 * f)
            flash.show(f, b, face, 7 + 13 * u, 30 * pulse(f, self.hit, 1, 6))
            sparks.show(f, b, face, 7 + 23 * ease_out(u), 30 * (1 - u))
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


class Trident(PressureShot):
    side = "R"
    contact_points = ((0, -1.3, 3.26), (0, -1.42, 3.32), (0, -1.28, 2.42))
    size = 3.6
    hit, release, hide, rush = 95, 107, 117, 145
    banner = 15
    EFFECTS: ClassVar = {1: range(6), 2: (4, 5, 6, 7), 3: (3, 4, 5, 6, 7)}
    speedlines = (1, 4, 6, 7)
    bank = "3D_9740"
    cues: ClassVar = [
        (2, "ripple"),
        (7, "undertow"),
        (18, "open"),
        (22, "breach"),
        (31, "call"),
        (43, "wash"),
        (54, "inhale"),
        (63, "land"),
        (63, "breach"),
        (72, "roar"),
        (85, "surge"),
        (95, "smash"),
        (100, "glint"),
        (107, "clap"),
        (108, "breach"),
        (115, "glint"),
        (126, "surge"),
        (142, "wash"),
        (151, "smash"),
    ]

    def __init__(self):
        from genjuu_storm import SOUNDS

        self.sounds = SOUNDS
        super().__init__(504, [0, 22, 48, 71, 96, 107, 117, 145, 164])

    def growth(self, f):
        return 1 + (self.size - 1) * ease_out(span(f, 21, 47), 1.55)

    def player(self, size, actor=0):
        j = body(size, self.FRAMES)
        j["root"]["s"] = [[self.growth(f)] * 3 for f in range(self.FRAMES)]
        height = j["waist"]["t"][0][1]
        strike = (-86, -95, -113)[size]
        leg = kit.pose_track(
            [
                (0, [0, 0, 0]),
                (64, [-26, 108, 5]),
                (71, [14, 118, 12]),
                (82, [43, 94, 32]),
                (88, [56, 101, 33]),
                (91, [-26, 123, 28]),
                (93, [-83 - size * 8, 91, 15]),
                (95, [strike, 6, 39]),
                (107, [strike, 6, 39]),
                (112, [strike - 29, 10, 49]),
                (118, [strike - 14, 39, 32]),
                (130, [-11, 44, 5]),
            ],
            self.FRAMES,
        )
        waist = kit.pose_track(
            [
                (0, [6, 13, 0]),
                (18, [17, -13, 1]),
                (31, [-9, 5, 0]),
                (47, [0, -8, -4]),
                (63, [15, -14, -5]),
                (84, [8, -27, 8]),
                (93, [-6, 12, 7]),
                (95, [-9, 18, 4]),
                (107, [-9, 18, 4]),
                (116, [15, 29, 0]),
            ],
            self.FRAMES,
        )

        def kick(f):
            thigh, bend, ankle = leg[f]
            j["waist"]["r"][f] = euler(waist[f])
            j["leg1R"]["r"][f] = mul3(euler([thigh, 0, -4]), kit.transpose(j["waist"]["r"][f]))
            j["leg2R"]["r"][f] = euler([bend, 0, 0])
            j["leg3R"]["r"][f] = euler([ankle, 0, 0])

        kick(self.hit)
        target = scale3(sub3(self.ball(self.hit), [0, 0, 4.5]), 1 / self.size)
        toe = kit.world_point(j, ["leg3R", "leg2R", "leg1R", "waist", "root"], self.hit, self.contact_points[size])
        origin = add3(sub3(target, toe), j["waist"]["t"][self.hit])
        for f in range(self.FRAMES):
            load = pulse(f, 19, 17, 10)
            stretch = pulse(f, 34, 14, 19)
            stamp = pulse(f, 65, 9, 15)
            step = ramp(f, 47, 63)
            lean = pulse(f, 55, 10, 8)
            wind = pulse(f, 84, 19, 10)
            turn = ramp(f, 86, 95)
            follow = ramp(f, 107, 117)
            push = ramp(f, 95, 107)
            length = (height - 3.66) / 8.82
            x = -1.6 * lean + step * origin[0]
            y = height - 1.4 - length * (2.7 * load + 3.1 * stamp - 1.15 * stretch + 1.7 * wind)
            z = step * origin[2] - length * (1.6 * load + 2.4 * wind + 1.4 * lean)
            center = lerp3([x, y, z], origin, turn)
            center = add3(
                center,
                [
                    0,
                    -1.6 * follow + 1.35 * pulse(f, 70, 4, 5) + (1.1 + 0.47 * size) * pulse(f, 92, 4, 3),
                    1.7 * follow,
                ],
            )
            pose(j, size, f, 100450, 2 + 4 * ramp(f, 0, 18) + 10 * ramp(f, 18, 37) + 3 * ramp(f, 37, 61), center)
            pose(
                j,
                size,
                f,
                104170,
                31 + 8 * ramp(f, 63, 88) + ramp(f, 88, 95) + 4 * push + 3 * follow,
                center,
                ramp(f, 51, 69),
            )
            j["waist"]["r"][f] = euler(waist[f])
            j["chest"]["r"][f] = euler(
                [
                    13 * load - 13 * stretch + 13 * stamp + 22 * wind - 12 * turn + 11 * push + 25 * follow,
                    -26 * load + 21 * stretch - 27 * wind + 9 * turn + 16 * push,
                    4 * lean + 11 * wind + 9 * turn,
                ]
            )
            j["head"]["r"][f] = euler(
                [
                    8 - 25 * stretch + 17 * lean - 18 * wind + 11 * turn - 16 * follow,
                    12 * load + 34 * wind - 24 * turn - 12 * push,
                    3 * load - 10 * wind,
                ]
            )
            for sign, side in ((1, "L"), (-1, "R")):
                upper = euler(
                    [
                        0,
                        sign * (-22 - 45 * load + 26 * stretch + 8 * lean),
                        sign * (-48 - 12 * load + 92 * stretch + 59 * lean),
                    ]
                )
                lower = euler([0, -sign * (45 + 34 * load - 27 * stretch), sign * (28 * load + 9 * stretch)])
                for name, rotation in (("arm1" + side, upper), ("arm2" + side, lower)):
                    j[name]["r"][f] = kit.blend_rotation(rotation, j[name]["r"][f], ramp(f, 52, 69))
                footstep = step if sign == 1 else 0
                ankle = [
                    sign * (2.85 + footstep * 0.35),
                    1.78 + 3.7 * length * sin(pi * footstep),
                    sign * 1.25 + footstep * origin[2],
                ]
                kit.place_foot(j, side, f, ankle, 1, kit.yaw(sign * 16))
            if f >= 64:
                before = [j[name]["r"][f] for name in ("leg1R", "leg2R", "leg3R")]
                kick(f)
                for i, frame in enumerate(before, 1):
                    keys = j[f"leg{i}R"]["r"]
                    keys[f] = kit.blend_rotation(frame, keys[f], ramp(f, 67, 74))
        blend_transition(j, "arm", 85, 107)
        return j

    def ball(self, f):
        return [0, -250, 0] if f >= self.hide else self.spear(f)

    def spear(self, f):
        wave = ramp(f, 19, 53)
        bounce = span(f, 63, self.hit)
        t = max(0, f - self.release)
        return [
            -4,
            2.2 + 1.8 * wave + 20 * bounce + 54 * bounce * (1 - bounce) + 0.08 * t,
            9 + 20 * wave + 15 * bounce + 8.25 * t - 0.9 * pulse(f, 105, 10, 3),
        ]

    def ball_scale(self, f):
        return scale3(super().ball_scale(f), (1 + 1.25 * ramp(f, 21, 47)) * (1 - ramp(f, 111, 116)))

    def camera(self, f):
        b = self.spear(f)
        if f < 22:
            u = span(f, 0, 22)
            return [33 - 31 * u, 21 - 17 * u, 56 - 14 * u], [0, 11 - u, 1]
        if f < 48:
            u = span(f, 22, 48)
            size = self.growth(f)
            return pressure_camera(
                f, [-42 - 41 * u, 4 + 7 * u, 72 + 63 * u], [0, size * (13 + 1.6 * sin(pi * u)), 0], (22, 2.7)
            )
        if f < 71:
            u = span(f, 48, 71)
            return pressure_camera(
                f,
                [76 - 22 * u, 15 + 18 * u, 83 - 15 * u],
                [2, 25 - 9 * ramp(f, 54, 63) + 6 * ramp(f, 63, 71), 15],
                (63, 4.3),
            )
        if f < 96:
            u = span(f, 71, 96)
            return pressure_camera(
                f, [-147 + 18 * u, 39 - 19 * u, 64 - 66 * u], [0, 33, -4 + 24 * ramp(f, 86, 95)], (95, 6.7)
            )
        if f < 107:
            u = span(f, 96, 107)
            return pressure_camera(f, [-56 + 16 * u, 29 - 12 * u, 39 + 10 * u], [-6, 24, 37 + 3 * u], (95, 3.6))
        if f < 117:
            u = span(f, 107, 117)
            return pressure_camera(f, [-129 - 65 * u, 22 + 31 * u, 69 - 45 * u], [0, 31, 32 + 44 * u], (107, 5.8))
        if f < 145:
            u = span(f, 117, 145)
            return add3(b, [-92 - 17 * u, 32 - 44 * u, -42 + 61 * u]), add3(b, [0, 0, -15])
        u = span(f, 145, 164)
        return add3(b, [-69 + 48 * u, -5 + 16 * u, 102 - 76 * u * u]), add3(b, [0, 0, -10 + 13 * u])

    def roll(self, f):
        return 6 * sin(f * 0.092) - 14 * pulse(f, 85, 16, 12) - 10 * pulse(f, 107, 7, 10)

    def art(self):
        fx = Effect(self, 1, "tempest")
        water = [fx.part(f"sea{i}", "nami_sea", breaker(), -0.055 - 0.02 * i) for i in range(3)]
        foam = [fx.part(f"spray{i}", "nami_awa", zeal.sweep(21, 27, 11, 1.05, i * pi), -0.11) for i in range(2)]
        crests = [fx.part(f"crest{i}", "nami_giza") for i in range(5)]
        droplets = fx.part("splash", "nami_awa_b", zeal.spray(11, 36, True))
        crown = fx.part("stamp", "nami_giza")
        spout = fx.part("spout", "nami_giza")
        froth = fx.part("whitecaps", "nami_awa_b", zeal.spray(17, 22, True))
        ring = fx.part("wake", "sea_pulse")
        for f in fx.keys:
            eye, _ = self.camera(f)
            size = self.growth(f)
            thrown = span(f, 63, 85)
            ball = self.spear(f)
            liquid = pulse(f, 69, 7, 16)
            rise = add3(ball, [0, -2 - 9 * thrown, 0])
            spout.show(f, rise, billboard(rise, eye), [9 + 19 * thrown, 7 + 13 * thrown, 1], 30 * liquid)
            froth.show(f, rise, billboard(rise, eye, f * 2.5), 7 + 29 * thrown, 29 * liquid)
            stomp = span(f, 63, 80)
            pos = [4, 6, 16]
            face = billboard(pos, eye)
            droplets.show(f, pos, face, 7 + 62 * ease_out(stomp), 30 * pulse(f, 65, 2, 15))
            crown.show(f, [6, 3 + 14 * stomp, 18], face, [8 + 24 * stomp, 5 + 19 * stomp, 1], 30 * pulse(f, 66, 3, 9))
            ring.show(f, pos, euler([90, 0, 0]), 4 + 70 * ease_out(stomp), 29 * pulse(f, 65, 2, 13))
            swell = pulse(f, 28, 12, 16) + pulse(f, 67, 5, 19)
            for i, tr in enumerate(water):
                s = size * (0.77 + 0.34 * i + 0.08 * sin(0.2 * f + i))
                tr.show(
                    f,
                    [0, 0, -6 * size],
                    kit.yaw(12 * sin(0.19 * f + i)),
                    [s, s * (1.35 + 0.73 * swell - 0.28 * i) * (1 - 0.6 * ramp(f, 65, 82)), s],
                    29,
                )
            for i, tr in enumerate(foam):
                tr.show(f, [0, 2 * size, -9 * size], kit.yaw(7 * f + 36 * i), [size, 0.44 * size, size], 22)
            for i, tr in enumerate(crests):
                u = (f / 24 + i * 0.2) % 1
                a = pi + pi * (i + 0.5) / 5 + 0.2 * sin(f * 0.14 + i)
                p = scale3([19 * cos(a), 4 + (17 + 10 * swell) * sin(pi * u), 19 * sin(a)], size)
                tr.show(f, p, billboard(p, eye, 17 * cos(a)), size * (6 + 7 * u), 24 * sin(pi * u))
        fx.save(texture)
        fx = Effect(self, 2, "poseidon")
        spear = fx.part("fork", "wash", trident_mesh(), opaque=True)
        jewels = [fx.part(f"star{i}", "gold_blaze") for i in range(3)]
        for f in fx.keys:
            if f < self.release:
                continue
            b = self.spear(f)
            eye, _ = self.camera(f)
            axis = unit([0, 0.08, 8.25])
            rot = kit.basis(unit(kit.cross(axis, [-1, 0, 0])), axis, [-1, 0, 0])
            twist = mul3(euler([0, 15 * sin(0.21 * f), 0]), rot)
            size = ease_out(span(f, self.release, self.release + 15))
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
        shock = fx.part("impact", "gold_pulse")
        shine = fx.part("gold", "gold_glow")
        foam = fx.part("spray", "nami_awa_b", zeal.spray(6, 34, True))
        glint = fx.part("glint", "gold_blaze")
        rings = [fx.part(f"vortex{i}", "sea_pulse") for i in range(2)]
        for f in fx.keys:
            b = self.spear(f)
            eye, _ = self.camera(f)
            power = pulse(f, self.hit, 1, 9)
            crush = ramp(f, 96, 105)
            press = span(f, 95, 107)
            face = billboard(b, eye)
            shine.show(f, add3(b, scale3(face[6:], 3)), face, 11 + 1.7 * sin(f * 0.78), 23 * crush)
            shock.show(f, b, face, 5 + 27 * ease_out(press), 30 * power)
            glint.show(f, b, billboard(b, eye, 15 * f), 8 + 9 * crush, 30 * pulse(f, 107, 9, 16))
            crash.show(f, b, billboard(b, eye, f * 6), 12 + 42 * power, 30 * power)
            dust.show(
                f, b, billboard(b, eye, f * 2), 24 + 55 * ease_out(span(f, self.hit, self.release + 3)), 31 * power
            )
            if f <= self.release:
                continue
            axis = unit([0, 0.08, 8.25])
            amount = ease_out(span(f, self.release, self.release + 11))
            p = sub3(b, scale3(axis, 41 * amount))
            foam.show(f, p, billboard(p, eye, 3 * f), 45 + 4 * cos(f * 0.49), 28 * amount)
            for i, tr in enumerate(rings):
                phase = ((f - self.release) / 13 + 0.5 * i) % 1
                center = sub3(b, scale3(axis, 8 + 52 * phase))
                tr.show(f, center, kit.aim(axis), 9 + 15 * phase, 30 * amount * sin(pi * phase))
            core.show(f, p, kit.ribbon(p, b, eye), [21, 48 * amount, 1], 30)
            for i, tr in enumerate(streams):
                rotation = mul3(euler([90, 13 * f + i * 20, 0]), kit.aim(axis))
                tr.show(f, p, rotation, [1, amount, 1], 29)
        fx.save(texture)


class ZealRocket(Shot):
    hit, release, hide, rush = 92, 97, 109, 154
    color = "sun_"
    banner = 17
    speedlines = (2, 4)
    EFFECTS: ClassVar = {1: range(3), 2: range(3), 3: range(2, 5)}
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
        (97, "break"),
        (99, "flight"),
        (108, "rush"),
        (127, "pass"),
        (137, "flight"),
        (154, "rush"),
        (166, "final"),
    ]

    def __init__(self):
        super().__init__(449, [0, 56, 79, 109, 154, 179])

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
                (96, [66.15]),
                (98, [68]),
                (100, [71]),
                (103, [72]),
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
        blend_transition(j, "leg", 97, 105)
        for f in range(29, self.FRAMES):
            j["root"]["t"][f] = add3(j["root"]["t"][f], scale3(shift, ramp(f, 29, 39)))
        return j

    def ball(self, f):
        if f < 38:
            return lerp3(control(f + 10, 0, self.stride(f)), [-1.8, 2, 8.5], ramp(f, 31, 38))
        u = max(0, f - self.release) / (self.FRAMES - self.release - 1)
        return [-1.8, 2 + 4 * 163 * u * (1 - u) + 14 * u, 8.5 + 490 * u]

    def camera(self, f):
        b = self.ball(f)
        if f < 56:
            u = span(f, 0, 56)
            z = self.stride(f)
            return [-54 + 41 * u, 8 + 6 * u, z + 40 + 15 * u], [0, 11 + 2 * u, z + 5 - 3 * u]
        if f < 79:
            u = span(f, 56, 79)
            return [-32 - 13 * u, 5 + 9 * u, -31 + 38 * u], [0, 11, -4 + 3 * u]
        if f < self.hide:
            u = span(f, 79, 92)
            pull = ease_out(span(f, self.release, self.hide))
            jolt = add3(shake(f, self.hit, 1.5, 2), shake(f, self.release, 1.9, 2))
            return add3(
                [-52 + 7 * u - 122 * pull, 5 + 4 * u + 34 * pull, 21 - 27 * u + 29 * pull], shake(f, 92, 1.7)
            ), add3([0, 11 + 32 * pull, 5 + 41 * pull], jolt)
        if f < self.rush:
            u = span(f, self.hide, self.rush)
            return [-155 - 204 * sin(pi * u), 64 + 61 * u, b[2] + 74 - 148 * u], [0, b[1] - 18, b[2] - 38]
        u = span(f, self.rush, self.FRAMES - 1)
        chase = [98 - 54 * u, 89 - 39 * u, -86 + 53 * u]
        return add3(b, chase), add3(b, [0, -11 + 15 * u, 17 - 23 * u])

    def roll(self, f):
        return (
            15 * pulse(f, 166, 12, 13)
            - 7 * pulse(f, 23, 23, 10)
            + 9 * pulse(f, 61, 5, 18)
            - 13 * pulse(f, 93, 14, 16)
            + 11 * pulse(f, 129, 20, 25)
        )

    def art(self):
        j = self.player(0)
        fx = Effect(self, 1, "afterburn")
        fire = fx.part("flame", "sun_mantle", zeal.plume(0), -0.064)
        streamers = [
            fx.part(f"wing{i}", t, zeal.plume(side), -0.12 - i * 0.024)
            for i, (side, t) in enumerate(((-1, "sun_current"), (1, "gold_flow")))
        ]
        embers = fx.part("sparks", "gold_point", zeal.spray(25, 29))
        for f in fx.keys:
            eye, _ = self.camera(f)
            hip = kit.world_point(j, ["waist", "root"], f)
            boot = foot(j, "R", f)
            gather = ramp(f, 47, 78)
            power = ramp(f, 2, 33) * (1 - ramp(f, 92, 100))
            p = lerp3(hip, boot, gather)
            face = billboard(p, eye)
            size = 1 - 0.62 * gather
            fire.show(f, sub3(p, scale3(face[6:], 6 * size)), face, size, 30 * power)
            for i, tr in enumerate(streamers):
                angle = 7 * sin(0.25 * f + i) + 22 * (1 - gather)
                tr.show(f, sub3(p, scale3(face[6:], 5 * size)), billboard(p, eye, angle), size, 29 * power)
            embers.show(f, p, billboard(p, eye, f * 3), 26 * size, 30 * power)
        fx.save(texture)
        fx = Effect(self, 2, "ignition")
        streams = [
            fx.part(f"stream{i}", t, zeal.sweep(5 + i, 14, 2.3, 0.83, i * pi), -0.13)
            for i, t in enumerate(("sun_current", "gold_flow"))
        ]
        core = fx.part("heat", "sun_glow")
        sun = fx.part("flare", "gold_blaze")
        for f in fx.keys:
            eye, _ = self.camera(f)
            boot = foot(j, "R", f)
            power = ramp(f, 45, 79) * (1 - ramp(f, 93, 98))
            for i, tr in enumerate(streams):
                radius = 1.2 - 0.54 * ramp(f, 69, 89)
                tr.show(f, boot, euler([0, -18 * f, -24]), radius, 29 * power)
            core.show(f, boot, billboard(boot, eye), 9 + sin(f * 0.57), 30 * power)
            sun.show(f, boot, billboard(boot, eye, 12 * f), 6 + sin(f * 0.62), 29 * power)
        fx.save(texture)
        self.flight()
