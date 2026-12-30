"""Retarget stock strikes and build their matching energy, impact and flight tracks."""

from functools import cache
from itertools import pairwise
from math import cos, dist, exp, hypot, pi, sin, tau
from typing import ClassVar

import gindan_meteor_art as meteor
import hissatsu_kit as kit
import zeal_beyond as beyond
import zeal_beyond_art as zeal
from castle_wall_art import build_boulder_mesh, paint_a5i3
from field_moves import Move, blend_transition, body, control, foot, pose, run, stock
from field_sfx import BRAIN, BRAIN_BANK, TRIDENT, TRIDENT_BANK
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
    if name == "starlight":
        return meteor.backdrop(name)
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
    if shape == "axon":

        def axon(x, y):
            r = hypot(x, y)
            return 0.12 + 0.88 * exp(-3.1 * r * r), smooth((0.92 - r) * 6)

        return effectmodel.texture(name, 32, 32, *paint_a5i3((32, 32), axon, samples=2), palette)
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
    if name == "shale":
        return stock_texture(name, "effect3d/eff/eff10079010.pac/01.nsbmd", "gaia_rock", "gaia_rock_pl")
    if name == "dust":
        return stock_texture(name, "effect3d/eff/eff10201001.pac/01.nsbmd", "smoke01", "smoke01_pl")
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


def eclipse_radius(f):
    return 6.1 + 0.21 * sin(f * 0.51)


class ShadowTrail:
    def __init__(self, part, rupture=None):
        self.core = part("umbra", "umbra", shadow_spine())
        self.strands = [
            part(f"vortex{i}", t, shadow_vortex(i * 2.4, r, w, n), speed)
            for i, (t, r, w, n, speed) in enumerate(
                (
                    ("current", 2.8, 3.5, 1.35, -0.14),
                    ("dark_current", 4.2, 3.1, 1.48, -0.19),
                    ("flow", 5.7, 1.8, -1.31, -0.18),
                    ("flow", 4.9, 1.4, 1.32, -0.21),
                )
            )
        ]
        if rupture:
            rupture()
        self.shards = [part(f"ash{i}", "point", zeal.spray(35 + i, 10)) for i in range(3)]

    def show(self, f, age, b, rear, eye, forward, launch=1, width=1):
        length = hypot(*sub3(b, rear))
        ribbon = kit.ribbon(rear, b, eye)
        self.core.show(f, lerp3(b, rear, 0.5), ribbon, [8.2 * width, length * 0.52, 1], 30)
        for i, strand in enumerate(self.strands):
            spin = (16 + 2 * i) * age * (-1 if i == 2 else 1)
            rotation = mul3(euler([0, 0, spin]), forward)
            strand.show(f, b, rotation, [launch * width, launch * width, length * (1 - 0.08 * i) / 58], 30)
        for i, shard in enumerate(self.shards):
            u = (age / 11 + i / 3) % 1
            pos = lerp3(b, rear, u)
            shard.show(f, pos, ribbon, [(5 + 12 * u) * width, (8 + 18 * u) * width, 5 * width], 28 * launch * sin(pi * u))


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
            trail = ShadowTrail(fx.part, lambda: self.rupture(fx))
        else:
            jet = [fx.part(f"jet{i}", col + "jet") for i in range(5)]
            fragments = [fx.part(f"embers{i}", "gold_point", zeal.spray(i + 10, 14)) for i in range(3)]
            ignition = fx.part("ignition", "sun_blaze")
            helix = fx.part("spiral", col + "current", zeal.sweep(5, 33, 2, 1.35, 0), -0.19)
        for f in fx.keys:
            b = self.ball(f)
            eye, _ = self.camera(f)
            hit = pulse(f, self.hit, 2, 7)
            pop = pulse(f, self.release, 2, 10)
            burn = ramp(f, self.hit - 1, self.hit + 2)
            launch = ease_out(span(f, self.release, self.release + 6))
            hot = max(hit, pop)
            if shadow and f >= self.slam:
                hot = pulse(f, self.slam, 1, 5)
            center = self.ball(self.slam if shadow and f >= self.slam else min(self.release, f))
            flare.show(f, center, billboard(center, eye, 9 * f), 6 + (15 if shadow else 12) * hot, 30 * hot)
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
                    eclipse_radius(f),
                    31 * burn,
                )
            else:
                flash.show(f, face, billboard(b, eye, 11 * f), 7 + 2 * sin(0.71 * f), 29 * burn)
            if f <= self.release:
                continue
            axis = self.direction(f)
            forward = kit.aim(axis)
            for i, ring in enumerate(rings):
                if shadow and i == 0 and self.slam <= f < self.slam + 10:
                    age = span(f, self.slam, self.slam + 10)
                    ring.show(f, center, euler([90, 0, 0]), 7 + 46 * ease_out(age), 30 * (1 - age))
                    continue
                u = ((f - self.release) / 14 + i * 0.5) % 1
                ring.show(f, sub3(b, scale3(axis, 3 + 31 * u)), forward, 4 + 19 * ease_out(u), 28 * launch * (1 - u))
            # Keep the wake clear of the foot during the follow-through.
            age = f - self.release
            tail = min(age * 0.51, 25)
            if shadow:
                reach = min(tail, 8, f - self.slam + 1) if f > self.slam else min(tail, 8)
                rear = self.ball(f - reach)
                trail.show(f, age, b, rear, eye, forward, launch)
                continue
            ignite = pulse(f, self.rush, 4, 4)
            ignition.show(f, face, billboard(b, eye, -9 * f), 15 + 12 * ignite, 28 * ignite)
            for i, flecks in enumerate(fragments):
                u = (age / 17 + i / 3) % 1
                start = self.ball(f - tail * u)
                spread = 6 + 12 * u + ignite * 8
                flecks.show(
                    f,
                    start,
                    kit.ribbon(start, add3(start, axis), eye),
                    [spread, 11 + 18 * u, spread],
                    30 * sin(pi * u) * launch,
                )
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


def furrow(section):
    mesh = []
    for sign in (-1, 1):
        previous = None
        for j in range(9):
            step = section * 8 + j
            edge = 5.6 + 2.1 * sin(step * 4.5 + sign) + 1.1 * sin(step * 0.89)
            ridge = 1.9 + 1.4 * cos(step * 2.7 - sign)
            z = j * 7.5
            row = [
                ((0, 0.32, z), (0, j % 2), (0.09, 0.03, 0.08)),
                ((sign * edge, 0.38, z), (0.5, j % 2), (0.43, 0.15, 0.16)),
                ((sign * (edge + 2), ridge, z), (0.2, j % 2), (1, 0.61, 0.45)),
                ((sign * (edge + 4 + ridge), -0.1, z), (1, j % 2), (0.56, 0.44, 0.44)),
            ]
            if previous:
                for k in range(3):
                    mesh.append([previous[k], previous[k + 1], row[k + 1], row[k]])
            previous = row
    return mesh


class ZealShadow(Shot):
    CROSS, ASCEND, AWAKEN = beyond.CROSS, beyond.ASCEND, beyond.AWAKEN
    HIT = hit = 161
    RELEASE = release = 167
    TRACK = hide = 176

    @classmethod
    def motion_time(cls, f):
        return f - (cls.release - cls.hit) * span(f, cls.hit, cls.release)

    @classmethod
    def lift(cls, f):
        f = cls.motion_time(f)
        rise = 75 * ease_out(span(f, 101, 121), 2.15)
        return rise - 0.016875 * max(0, min(170, f) - 121) ** 2 - 8 * ramp(f, 161, 170)

    @classmethod
    def stride(cls, f):
        f = cls.motion_time(f)
        t = max(0, min(170, f) - 101)
        return beyond.stride(f) + t * (0.205 + 0.00715 * t)

    ramp = staticmethod(ramp)
    banner = 48
    EFFECTS: ClassVar = {1: range(8), 2: range(2, 6), 3: range(5, 8)}
    speedlines = (3, 7)

    color = ""
    source, side, key, rush = 100420, "L", 59, 197
    slam = 181

    def __init__(self):
        super().__init__(476, [0, 44, 66, 101, 124, 140, self.hide, self.rush, self.rush + 18])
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
            (115, "fold"),
            (119, "strain"),
            (124, "heart"),
            (131, "surge"),
            (139, "rush"),
            (147, "draw"),
            (158, "whip"),
            (161, "kick"),
            (163, "strain"),
            (167, "break"),
            (171, "flight"),
            (176, "pass"),
            (self.slam, "kick"),
            (self.slam + 1, "torrent"),
            (self.slam + 4, "plant"),
            (self.rush - 5, "rush"),
            (self.rush + 5, "final"),
        ]

    def player(self, size, actor=0):
        j = body(size, self.FRAMES)
        walk = beyond.walk_cycle(size)
        height = j["waist"]["t"][0][1]
        hip = j["leg1L"]["t"][0][0]
        for f in range(140):
            set_feet = ramp(f, 56, 78)
            raise_fist = ramp(f, 48, 79)
            stride = pi * (f - beyond.FIRST_TOUCH) / beyond.STEP
            walk_weight = 1 - ramp(f, 50, 70)
            shift = -sin(stride) * walk_weight
            plant = cos(stride) ** 2 * walk_weight
            brace = pulse(f, 77, 7, 8)
            draw = pulse(f, 89, 11, 6)
            slam = ramp(f, 89, 96)
            load = pulse(f, 98, 9, 4)
            jump = ramp(f, 100, 105)
            coil = ramp(f, 121, 138)
            thrust = pulse(f, 109, 8, 15)
            clench = pulse(f, 123, 12, 15)
            j["root"]["t"][f] = [0, self.lift(f), self.stride(f)]
            j["waist"]["t"][f] = [
                0.45 * shift - 0.6 * brace + 0.5 * draw - 0.7 * load,
                height - 0.8 - 0.4 * plant - 0.65 * set_feet - 0.85 * brace + 0.34 * draw - 3.25 * load + 1.5 * jump,
                -0.73 * draw - 1.1 * load,
            ]

            def turn(name, angles, weight=1, f=f):
                value = euler(angles)
                if weight < 1:
                    value = kit.blend_rotation(beyond.walking_pose(walk, name, f), value, weight)
                j[name]["r"][f] = value

            turn(
                "waist",
                [
                    5 * brace - 7 * draw + 16 * load - 10 * jump - 12 * thrust + 9 * coil,
                    -18 * raise_fist + 38 * slam - 9 * draw + 21 * thrust - 45 * coil,
                    4 * raise_fist - 8 * slam,
                ],
                ramp(f, 35, 65),
            )
            turn(
                "chest",
                [
                    -8 * raise_fist + 6 * brace - 6 * draw + 28 * load + 13 * clench + 12 * coil,
                    -12 * raise_fist - 9 * draw + 28 * slam - 48 * coil - 17 * clench,
                    9 * raise_fist - 14 * slam,
                ],
                ramp(f, 29, 56),
            )
            turn(
                "head",
                [
                    -6
                    + 13 * ramp(f, 54, 71)
                    - 7 * pulse(f, 56, 12, 10)
                    + 10 * draw
                    + 21 * jump
                    - 14 * clench
                    - 22 * coil,
                    29 * raise_fist + 12 * draw - 59 * slam + 41 * coil,
                    -5 * raise_fist + 10 * slam,
                ],
            )
            weight_shift = euler([2 * plant, 6 * shift, -3 * shift])
            j["chest"]["r"][f] = mul3(weight_shift, j["chest"]["r"][f])
            for side, sign in (("R", -1), ("L", 1)):
                step = ramp(f, 58 if sign == 1 else 68, 69 if sign == 1 else 76)
                high = sin(step * pi)
                stance = [sign * (hip + 1.95), 1.79 + 3.1 * high, sign * 1.65]
                pos, angle = beyond.walk_foot(f, hip, sign, beyond.TOE_LENGTH[size])
                knee = 1 if sign > 0 else 0
                swing = 14 - 77 * knee - 18 * clench + 15 * thrust * sign + coil * (12 + 14 * knee)
                swing -= 14 * knee * pulse(f, 114, 9, 8)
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
                    24 * raise_fist + 12 * brace - 9 * draw + 15 * slam - 63 * jump,
                    70 - 94 * raise_fist - 26 * draw + 78 * slam + 24 * thrust - 53 * clench - 19 * coil,
                ],
                ramp(f, 19, 51),
            )
            turn(
                "arm2R",
                [0, 18 + 26 * raise_fist - 37 * slam, -41 * raise_fist + 35 * slam - 49 * jump - 12 * clench],
                ramp(f, 19, 51),
            )
            turn(
                "arm1L",
                [
                    0,
                    28 * raise_fist - 23 * draw - 47 * slam + 39 * coil,
                    -74 + 16 * raise_fist + 16 * draw + 44 * load + 38 * jump - 24 * thrust + 33 * clench - 31 * coil,
                ],
                ramp(f, 19, 50),
            )
            turn("arm2L", [0, -23 + 11 * slam - 25 * coil, 8 + 7 * raise_fist], ramp(f, 19, 50))
            for side, sign in (("R", -1), ("L", 1)):
                arm = j["arm1" + side]["r"]
                arm[f] = mul3(euler([-12 * shift * sign, 0, 0]), arm[f])
        for f in range(130, self.FRAMES):
            key = 40 + 10 * span(f, 130, 153) + 1.1 * span(f, 153, 158) + 6.9 * span(f, 158, 160) + span(f, 160, 161)
            key += 0.037 * span(f, self.hit, self.release) + 5.7 * span(f, self.release, self.hide - 1)
            center = [0, self.lift(f) + 14, self.stride(f)]
            self.strike(j, size, f, key, center, ramp(f, 130, 140))
            snap = ramp(f, 156, self.hit) * (1 - ramp(f, self.release, self.release + 3))
            for name, pitch in (("leg1L", 30), ("leg2R", 31), ("leg1R", -13)):
                j[name]["r"][f] = mul3(euler([pitch * snap, 0, 0]), j[name]["r"][f])
            knee = mul3(euler([-65 * snap, 0, 0]), j["leg2L"]["r"][f])
            j["leg2L"]["r"][f] = knee if knee[5] >= 0 else kit.IDENTITY
        blend_transition(j, "arm", 155, 165)
        return self.align(j)

    def ball(self, f):
        if f < self.hit:
            if f < 82:
                return beyond.dribble(f)
            u = span(f, 96, 117)
            return [
                -1.8 - 8 * pulse(f, 121, 22, 26),
                2 + 82 * ease_out(u, 1.95) - 22 * span(f, 117, self.hit) ** 2,
                self.stride(f) + 6.5 + 5.5 * ramp(f, 95, 132),
            ]
        dive = span(f, self.release, self.slam)
        run = span(f, self.slam, self.FRAMES - 1)
        distance = 95 * dive + 331 * (0.81 * run + 0.19 * run**3)
        height = 62 - 58 * dive**1.6 + 0.85 * pulse(f, self.slam + 3, 3, 5)
        return [-1.8, height, self.stride(self.hit) + 12 + distance]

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
        if f < 124:
            u = span(f, 101, 124)
            return [43 - 50 * u, 65 - 24 * u, z + 56 - 16 * u], add3(
                [0, 11 + self.lift(f) + 3 * pulse(f, 105, 4, 11), z + 1], shake(f, 102, 2.4, 2.2)
            )
        if f < 140:
            u = span(f, 124, 140)
            eye = [10 + 17 * u, self.lift(f) + 8 - 9 * u, z + 24 + 13 * u * u]
            return eye, [0, self.lift(f) + 19 - 5 * u, z + 1]
        if f < self.hide:
            u = span(f, 140, self.hit)
            v = ease_out(span(f, self.release, self.hide))
            push = 13 * ramp(f, self.hit - 2, self.release) * (1 - v)
            eye = [-36 - 15 * u + push - 82 * v, 96 - 9 * u + 8 * v, z + 27 - 39 * u + 29 * v]
            target = lerp3([0, 77 - 17 * u, z + 3], self.ball(f), 0.57 * v)
            return eye, add3(target, add3(shake(f, self.hit, 2.0, 2.3), shake(f, self.release, 2.1, 1.9)))
        b = self.ball(f)
        if f < self.rush:
            u = span(f, self.hide, self.rush)
            impact = pulse(f, self.slam, 5, 10)
            eye = add3(b, [33 + 28 * u, 89 - 34 * u - 24 * impact, -65 + 35 * u])
            aim = add3(b, [0, -6 + 11 * impact, 9 - 26 * ease_out(u)])
            return pressure_camera(f, eye, aim, (self.slam, 4.7))
        u = span(f, self.rush, self.FRAMES)
        eye = add3(b, [71 - 36 * u, 9 + 15 * u, -24 - 62 * u])
        return eye, add3(b, [0, 1 + 3 * u, -10 + 21 * u])

    def roll(self, f):
        return beyond.roll(f) - 15 * pulse(f, 109, 8, 15) + 23 * pulse(f, 159, 19, 12) - 24 * pulse(f, 185, 10, 11)

    def rupture(self, fx):
        scar = [fx.part(f"rift{i}", "shale", furrow(i), opaque=True) for i in range(6)]
        chunks = [fx.part(f"clod{i}", "shale", build_boulder_mesh(), opaque=True) for i in range(4)]
        dust = [fx.part(f"soil{i}", "dust", zeal.billboard_quad(1, 1, (0.73, 0.54, 0.47))) for i in range(2)]
        x, _, start = self.ball(self.slam)
        for f in range(self.slam, self.FRAMES):
            eye, _ = self.camera(f)
            _, _, z = self.ball(f)
            for i, track in enumerate(scar):
                origin = start - 11 + 60 * i
                if z > origin:
                    track.show(f, [x, 0, origin], kit.IDENTITY, [1, 1, min(1, (z - origin + 2) / 60)], 31)
            for i, track in enumerate(chunks):
                side = 1 if i % 2 else -1
                age = (f - self.slam + 2 * (i // 2)) % 8
                launch = max(self.slam, f - age)
                age = f - launch
                size = 0.35 + 0.21 * (1 + sin(launch * 4 + i))
                pos = [x + side * (4 + 2.6 * age), 1 + age * (7 - 0.83 * age) * size, self.ball(launch)[2] + age * 2]
                track.show(f, pos, euler([23 * f, 44 * i, 32 * age * side]), size * (1 - ramp(age, 5, 8)), 31)
            for i, track in enumerate(dust):
                side = 1 if i else -1
                age = f - self.slam
                phase = (age + 3 * i) % 6
                pos = [x + side * (9 + 2 * phase), 2 + 0.75 * phase, self.ball(max(self.slam, f - phase))[2]]
                size = 3.7 + 1.1 * phase + 2 * pulse(age, 3, 3, 6)
                track.show(f, pos, billboard(pos, eye, side * 16 * age), size, 16 - 2 * phase)

    def art(self):
        def screen_tint(f):
            return 4 + 7 * ramp(f, 12, 75) + 4 * ramp(f, 84, 101) + 2 * ramp(f, self.release, self.hide)

        zeal.pressure(self, shadow_texture, sky=(0.14, 0.01, 0.04), screen_tint=screen_tint)
        fx = Effect(self, 2, "converge")
        arcs = [
            fx.part(f"flow{i}", "dark_current", zeal.sweep(10 + i, 24, 2.2, 1, i * tau / 3), -0.09) for i in range(3)
        ]
        core = fx.part("sole", self.color + "glow")
        star = fx.part("ember", "dark_blaze")
        streams = [fx.part(f"line{i}", "dark_flow", zeal.channel(i * pi), -0.18) for i in range(2)]
        player = self.player(0)
        spikes = [fx.part(f"spike{i}", "umbra") for i in range(5)]
        iris = fx.part("iris", "eclipse")
        halo = fx.part("lock", "pulse")
        shock = fx.part("shock", "pulse", zeal.ground_quad(1, 1, 0))
        for f in fx.keys:
            eye, _ = self.camera(f)
            center = [0, 13 + self.lift(f), self.stride(f)]
            hand = max(pulse(f, 87, 21, 12), pulse(f, 124, 11, 16))
            force = pulse(f, 107, 12, 23)
            for i, tr in enumerate(spikes):
                edge = i - 2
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
            kick = ramp(f, 129, 150)
            tail = 1 - ramp(f, 162, 173)
            boot = foot(player, self.side, f)
            fist = kit.world_point(player, ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"], f, [-1, 0, 0])
            draw = ramp(f, 129, 143)
            point = lerp3(fist, boot, draw)
            charge = max(hand, kick, pulse(f, 134, 7, 13)) * tail
            front = billboard(point, eye)
            seal = add3(point, scale3(front[6:], 1.7))
            iris.show(f, seal, front, 2.9 + 0.7 * hand, 30 * charge)
            halo.show(f, seal, billboard(point, eye, 7 * f), 12 - 7.7 * hand, 30 * hand)

            core.show(f, point, billboard(point, eye), 9 + 3 * sin(f * 0.49), 30 * charge)
            star.show(f, point, billboard(point, eye, 11 * f), 4 + 1.4 * sin(f * 0.39), 29 * charge)
            for i, arc in enumerate(arcs):
                radius = (1 - 0.86 * pulse(f, 96, 9, 8)) * (1 - 0.7 * kick)
                lock = 1 - ramp(f, 110, 121) + ramp(f, 134, 153)
                arc.show(
                    f,
                    lerp3(add3(center, [0, -4, 0]), boot, kick),
                    euler([0, 14 * f + i * 7, 0]),
                    [radius, radius, radius],
                    19 * tail * lock * ramp(f, 66, 77),
                )
            for i, stream in enumerate(streams):
                start = add3(center, [0, 6, -7])
                axis = sub3(boot, start)
                stream.show(
                    f,
                    start,
                    mul3(euler([0, 0, 6 * f]), kit.aim(axis)),
                    [1, 1, hypot(*axis)],
                    30 * tail * ramp(f, 129, 143),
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


def synapses():
    mesh = []
    for side in (-1, 1):
        for branch in range(3):
            points = nerve_path(side, branch)
            for start, end in (
                (0, 1),
                (1, 2),
                (2, 3),
                (2, 4),
                (4, 5),
                (3, 5) if branch != 2 else (3, 6),
                (1, 6),
                (6, 7),
            ):
                a, b = points[start], points[end]
                normal = kit.unit([b[1] - a[1], a[0] - b[0], 0])
                mesh.append(
                    [
                        (add3(point, scale3(normal, w)), (u, v), WHITE)
                        for point, v, w, u in (
                            (a, 0.45, -0.036, 0),
                            (a, 0.45, 0.036, 1),
                            (b, 0.55, 0.033, 1),
                            (b, 0.55, -0.033, 0),
                        )
                    ]
                )
            for index in (1, 2, 5, 6):
                mesh.append(
                    [
                        (add3(points[index], [x * 0.068, y * 0.068, 0]), ((1 + x) / 2, (1 + y) / 2), WHITE)
                        for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))
                    ]
                )
    return mesh


def nerve_path(side, branch):
    points = (
        (
            (0.04, 0.38),
            (0.09, 0.60),
            (0.11, 0.84),
            (0.27, 0.92),
            (0.3, 0.73),
            (0.49, 0.8),
            (0.32, 0.53),
            (0.42, 0.33),
        ),
        (
            (0.42, 0.33),
            (0.59, 0.37),
            (0.72, 0.66),
            (0.49, 0.8),
            (0.87, 0.53),
            (0.91, 0.32),
            (0.74, 0.12),
            (0.94, 0.08),
        ),
        (
            (0.44, -0.12),
            (0.59, -0.21),
            (0.84, -0.34),
            (0.69, -0.50),
            (0.96, -0.14),
            (0.94, 0.08),
            (0.45, -0.48),
            (0.23, -0.62),
        ),
    )[branch]
    return [[side * x, y, 0] for x, y in points]


def flexor(phase):
    rings = []
    for n in range(15):
        u = n / 14
        a = phase + 0.5 * (u - 0.5)
        radius = 0.24 + 0.8 * sin(pi * u) ** 0.77
        width = 0.067 + 0.26 * sin(pi * u) ** 1.5
        rings.append(
            [
                (
                    [radius * cos(a) - sign * width * sin(a), radius * sin(a) + sign * width * cos(a), 2 * u - 1],
                    ((sign + 1) / 2, u),
                    WHITE,
                )
                for sign in (-1, 1)
            ]
        )
    return [a + b[::-1] for a, b in pairwise(rings)]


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
    core = [fx.part(f"bundle{i}", "fibre", sinew(i * pi / 2, 41 + 4 * i), -0.14) for i in range(4)]
    flexors = [fx.part(f"pull{i}", "fibre", flexor(i * tau / 6), -0.055) for i in range(6)]
    motes = fx.part("flecks", "rim", zeal.spray(38, 26, True))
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
            squeeze = (0.95 + 0.34 * cos(beat)) * reach
            rot = mul3(euler([0, 0, 7 * f + 17 * sin(beat * 0.62)]), aim)
            tr.show(f, b, rot, [squeeze, squeeze, reach * (0.94 - 0.19 * cos(beat))], 30 * reach)
        drive = f - move.release
        for i, tr in enumerate(flexors):
            tighten = ramp(f, move.hit + i % 3, move.hit + 5 + i % 3)
            snap = ramp(f, move.release - 1, move.release + 4)
            radius = 5.6 - 1.83 * tighten + 0.39 * sin(0.8 * drive + i * 2) - 1.31 * snap
            length = 2.7 - 0.94 * tighten + 6.2 * snap
            pos = sub3(b, scale3(aim[6:], length * 0.67 * snap))
            rot = mul3(euler([0, 0, 24 * tighten + 6 * drive]), aim)
            outward = apply3([cos(i * tau / 6), sin(i * tau / 6), 0], rot)
            alpha = 30 - 19 * smooth(kit.dot(outward, face[6:]))
            tr.show(
                f,
                pos,
                rot,
                [radius, radius, length],
                alpha * ramp(f, move.hit, move.hit + 3) * (1 - ramp(drive, 1, 9)),
            )
        for i, tr in enumerate(core):
            flex = 0.5 + 0.5 * cos(drive * 0.7 + i * pi * 0.5)
            rotation = mul3(euler([0, 0, -9 * drive]), aim)
            bulk = reach * (0.29 + 0.31 * flex)
            tr.show(f, b, rotation, [bulk, bulk, reach * (1.17 - 0.45 * flex)], 29 * reach)
        phase = drive % 9 / 9
        center = sub3(b, scale3(aim[6:], 12 + 28 * phase))
        motes.show(
            f,
            center,
            billboard(center, eye, drive * 2),
            [13 + 22 * phase, 6 + 10 * phase, 6],
            30 * reach * sin(pi * phase),
        )
        for i, tr in enumerate(rings):
            phase = ((f - move.release) / 10 + i * 0.5) % 1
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


def stride_wave():
    mesh = []
    for i in range(25):
        angle = (i / 24 - 0.5) * pi * 1.4
        width = 0.15 * sin(i * pi / 24) ** 0.6
        mesh.append(
            [([r * sin(angle), 0, r * cos(angle)], (u, i / 24), WHITE) for r, u in ((1 - width, 0), (1 + width, 1))]
        )
    return [a + b[::-1] for a, b in pairwise(mesh)]


def stride_texture(name):
    if name == "twilight":
        return effectmodel.texture(name, 8, 8, [0] * 64, [31] * 64, [(6, 14, 51)] * 8)
    if name in ("fibre", "halo"):
        return fibre_texture(name)
    return texture(name)


def tendon_strip(side):
    rows = []
    for i in range(13):
        u = i / 12
        swell = sin(pi * u) ** 0.83
        center = side * (0.24 + 0.76 * swell)
        width = 0.07 + 0.59 * swell
        rows.append([([center + width * sign, 2 * u - 1, 0], ((1 + sign) / 2, u), WHITE) for sign in (-1, 1)])
    return [a + b[::-1] for a, b in pairwise(rows)]


def running_start(move, fx):
    sky = fx.part("night", "twilight")
    field = fx.part("stars", "starlight", meteor.stars())
    marks = [fx.part(f"stride{i}", "fibre", stride_wave()) for i in range(4)]
    dust = [fx.part(f"knot{i}", "fibre", zeal.spray(11 + i, 16, True)) for i in range(2)]
    muscles = [fx.part(f"leg{i}", "fibre", tendon_strip((-1) ** i), scroll=-0.095 - 0.01 * i) for i in range(6)]
    flare = fx.part("instep", "halo")
    player = move.player(0)

    def joint(f, n, side):
        return kit.world_point(player, [f"leg{i}{side}" for i in range(n, 0, -1)] + ["waist", "root"], f)

    for f in fx.keys:
        eye, focus = move.camera(f)
        face = billboard(focus, eye)
        opacity = ramp(f, 12, 28) * (1 - ramp(f, 89, 106))
        sky.show(f, sub3(eye, scale3(face[6:], 12)), face, [26, 22, 1], 15 * opacity)
        field.show(f, sub3(eye, scale3(face[6:], 151)), billboard(focus, eye, 0.19 * f), [96, 78, 1], 26 * opacity)
        if not 48 <= f < 108:
            continue
        for i, tr in enumerate(marks):
            beat = (50, 56, 62, 66)[i]
            if f >= beat:
                start = joint(beat, 3, "LR"[i % 2])
                pos = [start[0], 0.6, start[2] + 1]
                u = span(f, beat, beat + 12)
                scale = 2 + 10 * ease_out(u)
                tr.show(f, pos, kit.yaw((1 if i % 2 else -1) * 17), [scale, 1, 1.28 * scale], 30 * (1 - u * u))
                if i < 2 or f >= 62:
                    dust[i % 2].show(
                        f,
                        add3(pos, [0, 2 * u, -4 * u]),
                        billboard(pos, eye),
                        [scale, scale * 0.66, scale],
                        29 * (1 - u),
                    )
        for i, tr in enumerate(muscles):
            side = "R" if i >= 4 else "L"
            part = 1 + (i // 2) % 2
            a = joint(f, part, side)
            b = joint(f, part + 1, side)
            frame = kit.ribbon(a, b, eye)
            flex = pulse(f, 67, 7, 7) + pulse(f, 88, 11, 8)
            width = 1.3 + 0.8 * flex + 0.2 * cos(0.9 * f + i)
            pos = add3(lerp3(a, b, 0.5), scale3(frame[6:], 1.25))
            weight = ramp(f, 51 + 3 * part, 65) * (1 - ramp(f, 90 + part * 2, 99 + part * 2))
            if side == "R":
                weight *= 1 - ramp(f, 71, 82)
            tr.show(f, pos, frame, [width, 0.60 * hypot(*sub3(b, a)), 1], 22 * weight)
        toe = foot(player, "L", f)
        flare.show(f, toe, billboard(toe, eye), 3 + 3 * pulse(f, 95, 10, 6), 26 * pulse(f, 95, 12, 8))


class BrainForce(PressureShot):
    source, side = 104020, "L"
    cast = (("L1", 0, "_at_s0"), ("L2", 0, "_at_s1"))
    setup = (-44, 0, -24)
    header, hit, release, hide, rush = 16, 96, 108, 119, 142
    banner = 23
    EFFECTS: ClassVar = {1: range(7), 2: range(6), 3: range(5, 9)}
    speedlines = (6, 7, 8)
    bank = BRAIN_BANK
    sounds = BRAIN
    cues: ClassVar = [
        (8, "set"),
        (12, "focus"),
        (16, "head"),
        (19, "orb"),
        (24, "pulse"),
        (29, "spark"),
        (34, "wings"),
        (38, "halo"),
        (44, "feather"),
        (50, "step"),
        (53, "scuff"),
        (56, "tread"),
        (62, "bound"),
        (66, "plant"),
        (70, "lift"),
        (79, "tension"),
        (87, "whip"),
        (92, "snap"),
        (96, "crush"),
        (97, "fracture"),
        (96, "stretch"),
        (108, "release"),
        (111, "rush"),
        (117, "strain"),
        (150, "pass"),
    ]

    def __init__(self):
        super().__init__(450, [0, 29, 49, 64, 75, 96, 108, 119, 142, 162])

    def drive(self, f):
        return 1.75 * ease_out(span(f, 96, 99)) + 4.5 * span(f, 99, 108) ** 2.5

    def ball(self, f):
        if f < self.header:
            v = (self.header - f) / self.header
            return add3(self.setup, [-7 * v, 24.3 + 23 * v - 7 * v * v, 2.3 + 4 * v])
        u = span(f, self.header, self.hit)
        drive = max(0, f - self.release)
        return add3(
            scale3(self.setup, 1 - u),
            [
                1.8 * u - 13 * sin(pi * drive / 54),
                24.3 + 7.7 * u + 102 * u * (1 - u) - 0.006 * drive**2,
                2.3 + 10.7 * u + self.drive(f) + 8 * drive + 68 * ease_out(span(drive, 0, 12)),
            ],
        )

    def ball_rotation(self, f):
        if f <= self.header + 2:
            return euler([22.5 * min(0, f - self.header + 2), 0, 0])
        if f < self.hit:
            arc = span(f, self.header + 2, self.hit - 1)
            turns = arc + 0.095 * sin(tau * arc)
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
            if actor == 0 and f < 61:
                run(j, size, f, 1.6 * f, 0, -6 - 1.47 * (61 - f))
                j["head"]["r"][f] = mul3(j["head"]["r"][f], euler([-25, -18, 0]))
                continue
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
            j["waist"]["r"][f] = euler([17 * load - 3 * thrust, 14 * sideway, 5 * sideway])
            watch = ramp(f, 19, 27)
            j["head"]["r"][f] = euler([-26 - 21 * load + 17 * thrust - 29 * watch, -7 * sideway, 5 * sideway])
            j["chest"]["r"][f] = euler([-9 - 42 * load + 33 * thrust + 9 * recover, -10 * sideway, -8 * sideway])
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
            if actor:
                follow = pulse(f, 25, 9, 16)
                point = ramp(f, 30, 50) * (1 - ramp(f, 55, 74))
                j["root"]["t"][f] = add3(self.setup, [1.3 * follow, 0, 0.8 * follow])
                j["root"]["r"][f] = kit.yaw(37 + 18 * follow + 10 * point)
                j["head"]["r"][f] = euler(
                    [-26 - 21 * load + 17 * thrust - 31 * watch + 26 * ramp(f, 47, 96), -6 * sideway, 5 * sideway]
                )
                j["arm1L"]["r"][f] = mul3(j["arm1L"]["r"][f], euler([0, -62 * point, 73 * point]))
                j["arm2L"]["r"][f] = mul3(j["arm2L"]["r"][f], euler([0, 31 * point, 0]))
                continue
            if f >= 44:
                key = 11 + 3 * ramp(f, 44, 67) + 2 * span(f, 67, 73) + 3 * span(f, 73, 85) + 2 * span(f, 85, 92)
                key += 3 * span(f, 92, 96) ** 1.25 + 0.08 * span(f, 96, 108) + 4 * ease_out(span(f, 108, 115))
                y = (
                    height
                    - 1
                    - (2.7 if size == 2 else 4) * pulse(f, 67, 9, 6)
                    + (34 - height) * ease_out(span(f, 70, 96), 2.12)
                    - 0.061 * min(max(f - 108, 0), 14) ** 2
                )
                self.strike(
                    j,
                    size,
                    f,
                    key,
                    [0, y, -5 + 5 * ramp(f, 67, 96) + self.drive(f) + 6 * ease_out(span(f, 108, 118))],
                    ramp(f, 44, 59),
                )
                gather = pulse(f, 67, 9, 6)
                pump = pulse(f, 74, 6, 10)
                coil = pulse(f, 88, 10, 8)
                recoil = ramp(f, self.release, self.hide)
                if f >= 53:
                    lift = ramp(f, 53, 65) * (1 - ramp(f, 75, 90))
                    head = j["head"]["r"]
                    head[f] = mul3(euler([-34 * lift, 0, 0]), head[f])
                    for sign, side in ((1, "L"), (-1, "R")):
                        upper = j["arm1" + side]["r"]
                        elbow = j["arm2" + side]["r"]
                        swing = sign * (24 * gather - 19 * pump) + 17 * coil - 27 * recoil
                        rise = sign * (31 * pump - 13 * gather - 25 * recoil) - 13 * coil
                        upper[f] = mul3(upper[f], euler([0, swing, rise]))
                        elbow[f] = mul3(elbow[f], euler([0, -sign * (29 * pump + 24 * coil), sign * 28 * recoil]))
                if 49 <= f < 74:
                    for sign, side in ((1, "L"), (-1, "R")):
                        plant = ramp(f, 49, 58) * (1 - ramp(f, 69 if sign == 1 else 71, 74))
                        kit.place_foot(j, side, f, [sign * 2.45, 1.68, -5 + sign * 1.76], plant, kit.yaw(sign * 19))
                if f >= 78:
                    lean = ramp(f, 78, 95)
                    arc = euler([-16 * lean, 0, -94 * lean - 17 * ramp(f, 108, 114)])
                    j["waist"]["r"][f] = mul3(j["waist"]["r"][f], arc)
                    if f == self.hit:
                        self.correction = sub3(sub3(self.ball(f), [0, 0, 1.9]), foot(j, self.side, f))
                if f >= 96:
                    twist = ramp(f, 96, 108)
                    if f > self.release:
                        fold = ramp(f, self.release + 2, self.hide)
                        j["leg2L"]["r"][f] = mul3(j["leg2L"]["r"][f], euler([45 * fold, 0, 0]))
                        j["chest"]["r"][f] = mul3(j["chest"]["r"][f], euler([27 * fold, 0, 9 * fold]))
                    for bone, angle in (("chest", 17), ("arm1R", -28), ("arm1L", 25), ("head", -13)):
                        j[bone]["r"][f] = mul3(j[bone]["r"][f], kit.yaw(twist * angle))
        if actor:
            return j
        for f in range(55, 65):
            j["waist"]["t"][f] = add3(j["waist"]["t"][f], j["root"]["t"][f])
            j["root"]["t"][f] = [0, 0, 0]
        for name in ("waist", "chest", "head"):
            blend_transition(j, name, 56, 64)
        slide = j["waist"]["t"]
        for f in range(59, 64):
            slide[f] = lerp3(slide[58], slide[64], span(f, 58, 64))
        blend_transition(j, "arm", 55, 65)
        blend_transition(j, "leg", 55, 65)
        blend_transition(j, "arm", 89, 104)
        blend_transition(j, "leg", 59 if size == 2 else 67, 75)
        for f in range(61, 71):
            heel = min(
                kit.world_point(j, ["leg3" + side, "leg2" + side, "leg1" + side, "waist"], f, point)[1]
                for side in "LR"
                for point in ((0, -1.6, 0), (0, -1.1, 2.9))
            )
            j["waist"]["t"][f] = add3(j["waist"]["t"][f], [0, 0.08 - heel, 0])
        return self.align(j)

    def camera(self, f):
        b = self.ball(f)
        if f < 10:
            u = span(f, 0, 10)
            return [47 - 13 * u, 8 - 3 * u, 31 + 4 * u], [-23 - 5 * u, 17 + 3 * u, -41 + 8 * u]
        if f < 29:
            u = span(f, 0, 29)
            eye = add3(self.setup, [-17 + 39 * u, 23 - 17 * u, 42 - 13 * pulse(f, 16, 13, 10)])
            return pressure_camera(
                f, eye, add3(self.setup, [0.42 * (b[0] + 44), 19 + 0.62 * (b[1] - 24), 1]), (16, 1.9)
            )
        if f < 49:
            u = span(f, 29, 49)
            radius = 31 + 23 * ease_out(u)
            eye = add3(b, [radius * sin(0.8 - 1.27 * u), -8 + 17 * u, radius * cos(0.8 - 1.27 * u)])
            return eye, add3(b, apply3([radius * (0.045 - 0.09 * u), 1.5 * u, 0], billboard(b, eye)))
        if f < 64:
            u = span(f, 49, 64)
            return [-43 + 20 * u, 10 + 6 * u, 118 - 10 * u], [-24 + 8 * u, 24.5, -15 + 8 * u]
        if f < 75:
            u = span(f, 64, 75)
            return pressure_camera(
                f,
                [-36 + 7 * u, 3, 36 + 3 * u],
                [0, 14 - 4 * pulse(f, 67, 6, 5) + 12 * ramp(f, 69, 75), -3],
                (70, 1.25),
            )
        if f < 96:
            u = span(f, 75, 96)
            return [-65 + 18 * u, 13 + 12 * u, 44 - 10 * u], [-7 + 6 * u, 31 + 5 * ease_out(u), 4 + 2 * u]
        if f < 108:
            u = span(f, 96, 108)
            return pressure_camera(
                f,
                [-18 + 8 * u, 60 - 12 * u, 5 + 13 * u + self.drive(f)],
                [1, 32, 9 + 2 * u + self.drive(f) * 0.82],
                (96, 2.5),
                (105, 0.8),
            )
        if f < 119:
            u = span(f, 108, 119)
            return pressure_camera(
                f, [-54 - 83 * u, 75 - 12 * u, 36 + 86 * u], [0, 31 - 3 * u, b[2] - 9 - 19 * u], (108, 5.6)
            )
        if f < 142:
            u = span(f, 119, 142)
            return add3(b, [-46 - 29 * u, -6 + 23 * u, 30 - 54 * u]), add3(b, [0, 0, -11 - 12 * u])
        u = span(f, 142, self.FRAMES)
        return add3(b, [28 - 24 * u, 14 - 16 * u, 48 - 39 * u * u]), add3(b, [0, 0, -13 * (1 - u)])

    def roll(self, f):
        return -9 * sin(f * 0.07) - 15 * pulse(f, 88, 14, 8) + 18 * pulse(f, 97, 2, 16)

    def art(self):
        fx = Effect(self, 2, "cognition")
        impact = fx.part("contact", "sea_blaze")
        wave = fx.part("pressure", "sea_pulse")
        orb = fx.part("bubble", "sea_bubble")
        halo = fx.part("light", "sea_glow")
        wings = [fx.part(f"feather{i}", "wing") for i in range(6)]
        echoes = [fx.part(f"pulse{i}", "sea_pulse") for i in range(2)]
        sparks = [fx.part(f"spark{i}", "sea_point", zeal.spray(i + 19, 17, True)) for i in range(2)]
        network = fx.part("network", "sea_axon", synapses())
        impulses = [fx.part(f"neuron{i}", "sea_axon") for i in range(6)]
        gleam = fx.part("gleam", "sea_blaze")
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
            if t <= f < t + 9:
                wave.show(f, center, face, [4 + 13 * h, 1 + 5 * h, 1], 31 * (1 - h))
            u = span(f, self.hit, self.hit + 6)
            front = add3(b, scale3(face[6:9], 2.2))
            size = 2.25 + 3.7 * charge + 0.32 * sin(f * 0.51) + 0.65 * pulse(f, 38, 3, 6)
            orb.show(
                f,
                front,
                face,
                [size * (1 + u + 0.4 * beat), size * (1 + u - 0.45 * beat), 1],
                30 * ramp(f, 17, 31) * (1 - u) ** 4,
            )
            halo.show(f, sub3(b, scale3(face[6:9], 3)), face, size * 2.1, 18 * charge * (1 - u))
            for i, tr in enumerate(sparks):
                v = ((f - t) / 18 + i * 0.5) % 1
                radius = size * (1.25 + 2.55 * (1 - v * v))
                tr.show(
                    f, b, billboard(b, eye, (-1) ** i * f * 4), radius, 31 * charge * sin(pi * v) ** 0.55 * (1 - u)
                )
            signal = ramp(f, 21, 30) * (1 - ramp(f, self.hit - 1, self.hit + 2))
            plane = add3(front, scale3(face[6:], 0.19))
            rotation = billboard(b, eye, 6 * sin(0.19 * f))
            spread = size * (1.17 - 0.18 * ramp(f, 88, 96))
            network.show(f, plane, rotation, spread, 25 * signal)
            for i, tr in enumerate(impulses):
                path = nerve_path((-1) ** i, i // 2)
                cycle = (f - 20 - i // 2 * 3) / 16
                route = (0, 1, 2, 3) if int(cycle) % 2 == 0 else (0, 1, 2, 4, 5)
                t = (cycle % 1) * (len(route) - 1)
                key = int(t)
                local = lerp3(path[route[key]], path[route[key + 1]], t - key)
                point = add3(plane, apply3(scale3(local, spread), rotation))
                tr.show(
                    f,
                    add3(point, scale3(face[6:], 0.1)),
                    face,
                    size * (0.086 + 0.072 * sin(pi * t) ** 2),
                    31 * signal * sin(pi * (cycle % 1)) ** 0.4,
                )
            flash = 0.58 * pulse(f, 36, 7, 8) + 0.55 * pulse(f, 52, 4, 9)
            gleam.show(
                f, sub3(b, scale3(face[6:], 2.3)), billboard(b, eye, 7 * f), size * (1.2 + 0.88 * flash), 30 * flash
            )
            if f >= 70:
                rebound = span(f, 70, 83)
                wave.show(f, [0, 0.45, -5], euler([90, 0, 0]), 3 + 22 * ease_out(rebound), 28 * (1 - rebound))
            for i, tr in enumerate(echoes):
                v = (f - 16 + 8 * i) % 16 / 16
                radius = 3 + 10 * v if i else 14 - 9 * ease_out(v)
                rot = mul3(euler([(-1) ** i * (22 + 22 * cos(f * 0.13)), 0, 4 * f]), face)
                tr.show(f, b, rot, radius, 18 * charge * sin(pi * v) ** 0.6 * (1 - u))
            for i, wing in enumerate(wings):
                s = 1 if i < 3 else -1
                layer = i % 3
                spread = ramp(f, 34 + layer * 4, 43 + layer * 4) * (1 - u)
                angle = (
                    0.66 - 0.36 * layer + 0.47 * sin(f * 0.34 - layer * 0.35) - 0.58 * beat + 0.38 * span(f, 75, 92)
                )
                reach = (12 - layer * 2) * spread * (1 - 0.52 * ramp(f, 77, 94))
                pos = [s * (size * 0.61 + 0.55 * reach * cos(angle)), 0.55 * reach * sin(angle) - 0.35 * layer, 0]
                rot = mul3(euler([0, 180 if s < 0 else 0, s * (angle * 180 / pi - 45)]), face)
                wing.show(f, add3(b, apply3(pos, face)), rot, [reach * 0.61, reach * 0.61, 1], 31 * spread)
                if f >= 38 + layer * 4:
                    v = ((f - 38 - layer * 4) % 17) / 17
                    along = reach * ease_out(v)
                    trace = [s * (size * 0.61 + along * cos(angle)), along * sin(angle) - 0.35 * layer, 2.35]
                    impulses[2 * layer + (s < 0)].show(
                        f,
                        add3(b, apply3(trace, face)),
                        face,
                        0.31 + 0.40 * sin(pi * v),
                        24 * spread * sin(pi * v) ** 0.55,
                    )
        fx.save(texture)
        fx = Effect(self, 1, "rupture")
        running_start(self, fx)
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
        fx.save(stride_texture)
        contraction(self)


def breaker(layer):
    rows = []
    for i in range(33):
        angle = tau * i / 32
        crest = 8 + 4 * sin(3 * angle + layer) + 3 * cos(7 * angle + layer)
        offset = 1.5 * sin(5 * angle + layer) + 1.2 * cos(3 * angle - layer)
        profile = [(14, 0.24, 0.92), (21, 0.25 + 0.38 * crest, 0.5), (24, crest, 0.1), (28, -1.7, 1)]
        if layer == 0:
            profile.insert(0, (0.7, 0.1, 2.0))
        row = []
        for radius, height, v in profile:
            r = radius + offset * radius / 28
            a = angle + 0.13 * sin(angle * 2 + radius * 0.18)
            row.append(
                ([r * cos(a), height, r * sin(a)], (0.5 - 0.5 * cos(i * pi / 2), v + 0.14 * sin(3 * angle)), WHITE)
            )
        rows.append(row)
    return [
        [a, b, d, c] for first, second in pairwise(rows) for (a, b), (c, d) in zip(pairwise(first), pairwise(second))
    ]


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


@cache
def gigant_wall_growth():
    keys = kit.api.motion_json("model/char/pcm/pcm10316000.pac/02.nsbca")["anims"][0]["joints"][0]["s"]
    return [(key[0] - keys[10][0]) / (keys[30][0] - keys[10][0]) for key in keys[10:31]]


class Trident(PressureShot):
    side = "R"
    plant = (3.2, 1.78, 4.1)
    contact_points = ((0, -1.3, 3.26), (0, -1.42, 3.32), (0, -1.28, 2.42))
    size = 3.6
    hit, release, hide, rush = 95, 107, 117, 145
    banner = 15
    EFFECTS: ClassVar = {1: range(6), 2: (4, 5, 6, 7), 3: (3, 4, 5, 6, 7)}
    speedlines = (1, 4)
    bank = TRIDENT_BANK
    sounds = TRIDENT
    cues: ClassVar = [
        (1, "tide"),
        (20, "heave"),
        (33, "tower"),
        (51, "draw"),
        (63, "stomp"),
        (66, "spout"),
        (87, "swing"),
        (95, "strike"),
        (100, "prongs"),
        (107, "pierce"),
        (112, "wake"),
        (124, "pass"),
        (147, "pass"),
    ]

    def __init__(self):
        super().__init__(504, [0, 22, 48, 71, 96, 107, 117, 145, 164])

    def growth(self, f):
        keys = gigant_wall_growth()
        t = span(f, 19, 45) * (len(keys) - 1)
        index = min(int(t), len(keys) - 2)
        return 1 + (self.size - 1) * kit.lerp(keys[index], keys[index + 1], t - index)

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
                (91, [7, 119, 28]),
                (93, [-83 - size * 8, 91, 15]),
                (95, [strike, 6, 39]),
                (107, [strike, 6, 39]),
                (110, [strike - 44, 7, 43]),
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
            step = ramp(f, 52, 63)
            lean = pulse(f, 51, 9, 10)
            wind = pulse(f, 84, 19, 10)
            draw = pulse(f, 12, 14, 12)
            surge = pulse(f, 30, 10, 11)
            brace = pulse(f, 87, 16, 8)
            turn = ramp(f, 86, 95)
            follow = ramp(f, 107, 117)
            push = ramp(f, 95, 107)
            length = (height - 3.66) / 8.82
            transfer = ramp(f, 54, 66)
            x = -1.35 * lean + 1.15 * transfer - 0.72 * draw + 0.45 * surge
            y = height - 1.4 - length * (2.7 * load + 3.1 * stamp - 1.15 * stretch + 1.7 * wind + 0.65 * lean)
            z = 2.25 * transfer - length * (1.6 * load + 1.8 * wind)
            center = lerp3([x, y, z], origin, turn)
            center = add3(center, scale3(self.scoop(f), 1 / self.size))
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
                    4 * lean + 11 * wind + 9 * turn - 5 * draw + 7 * surge - 6 * brace,
                ]
            )
            j["head"]["r"][f] = euler(
                [
                    8
                    - 25 * stretch
                    + 17 * lean
                    - 18 * wind
                    + 11 * turn
                    - 16 * follow
                    + 10 * draw
                    - 8 * surge
                    + 9 * ramp(f, 38, 49),
                    12 * load + 34 * wind - 24 * turn - 12 * push + 19 * brace + 7 * stamp,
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
                shoulder = j["arm1" + side]["r"]
                elbow = j["arm2" + side]["r"]
                reach = sign * (18 * draw + 21 * surge) + 15 * lean - 19 * brace
                sweep = sign * (15 * surge - 14 * stamp - 24 * follow) + 18 * brace
                shoulder[f] = mul3(shoulder[f], euler([23 * brace, reach, sweep]))
                curl = 26 * pulse(f, 21, 12, 8) + 33 * pulse(f, 83, 10, 10) + 37 * follow
                elbow[f] = mul3(elbow[f], euler([0, -sign * curl, sign * 13 * lean]))
                if side == "L":
                    lift = pulse(f, 56, 8, 7)
                    ankle = lerp3([2.85, 1.78, 1.25], self.plant, step)
                    ankle[1] += 3.05 * length * lift
                    pitch = 13 * pulse(f, 54, 6, 5) - 8 * pulse(f, 60, 4, 3)
                    foot = euler([pitch, 16 - 9 * step, 0])
                else:
                    ankle = [-2.85, 1.78 + 1.7 * pulse(f, 70, 3, 3), -1.25]
                    foot = euler([0, -16, 0])
                kit.place_foot(j, side, f, ankle, 1, foot)
            if f >= 64:
                before = [j[name]["r"][f] for name in ("leg1R", "leg2R", "leg3R")]
                kick(f)
                for i, frame in enumerate(before, 1):
                    keys = j[f"leg{i}R"]["r"]
                    keys[f] = kit.blend_rotation(frame, keys[f], ramp(f, 67, 74))
            if f > self.release:
                flip = span(f, self.release, 119)
                recoil = euler([-235 * flip, 0, 0])
                j["waist"]["r"][f] = mul3(j["waist"]["r"][f], recoil)
                j["waist"]["t"][f] = add3(center, [0, 8 * ease_out(flip), -7 * flip])
        blend_transition(j, "arm", 85, 107)
        return j

    def ball(self, f):
        return [0, -250, 0] if f >= self.hide else self.spear(f)

    def scoop(self, f):
        lift = 0.33 * ease_out(span(f, 95, 99)) + 0.67 * span(f, 99, 107) ** 2.4
        return [0, 9 * lift, 3 * lift]

    def spear(self, f):
        wave = ramp(f, 19, 53)
        bounce = span(f, 63, self.hit)
        t = max(0, f - self.release)
        crest = 12 * pulse(t, 8, 8, 16) - 23 * ramp(t, 12, 33)
        surge = 6.25 * t + 43 * ease_out(span(t, 0, 9), 2.6) + 88 * span(t, 17, 56) ** 2
        return add3(
            [
                -4,
                2.2 + 1.8 * ramp(f, 63, 78) + 20 * bounce + 54 * bounce * (1 - bounce) + crest,
                9 + 20 * wave + 15 * bounce + surge - 0.9 * pulse(f, 105, 10, 3),
            ],
            self.scoop(f),
        )

    def ball_scale(self, f):
        return scale3(super().ball_scale(f), (1 + 1.25 * ramp(f, 63, 78)) * (1 - ramp(f, 111, 116)))

    def camera(self, f):
        b = self.spear(f)
        if f < 22:
            u = span(f, 0, 22)
            return [33 - 31 * u, 21 - 17 * u, 56 - 14 * u], [0, 11 - u, 1]
        if f < 48:
            u = span(f, 22, 48)
            size = self.growth(f)
            return pressure_camera(f, [-47 + 21 * u, 4, 144 - 3 * u], [0, size * 13.3, 0], (32, 0.8), (45, 1.6))
        if f < 71:
            u = span(f, 48, 71)
            return pressure_camera(
                f,
                [45 + 15 * u, 9 + 15 * u, 98 - 20 * u],
                [2, 18 - 7 * ramp(f, 56, 63) + 7 * ramp(f, 63, 71), 13],
                (63, 4.3),
            )
        if f < 96:
            u = span(f, 71, 96)
            return pressure_camera(
                f, [-154 + 32 * u, 22 + 6 * u, 43 - 47 * u], [0, 31, -4 + 23 * ramp(f, 86, 95)], (95, 6.7)
            )
        if f < 107:
            u = span(f, 96, 107)
            return pressure_camera(
                f,
                [-56 + 17 * u, 28 - 9 * u, 39 + 12 * u],
                add3([-6, 24, 37 + 3 * u], scale3(self.scoop(f), 0.85)),
                (95, 4.1),
                (104, 1.4),
            )
        if f < 117:
            u = span(f, 107, 117)
            return pressure_camera(
                f, [-122 - 79 * ease_out(u), 10 + 13 * u, 60 - 15 * u], [0, 34 + 11 * u, 34 + 42 * u], (107, 6.1)
            )
        if f < 145:
            u = span(f, 117, 145)
            return pressure_camera(
                f,
                [-119 + 35 * sin(pi * u), 68 - 63 * u, 191 + 78 * u],
                add3(b, [0, 0, 15 - 33 * ease_out(u)]),
                (119, 2.4),
                (139, 2.1),
            )
        u = span(f, 145, 164)
        return [-41 - 18 * u, 3.4 + 7 * u, 444 + 11 * u], add3(b, [0, 0, 12 - 29 * u**2])

    def roll(self, f):
        return 6 * sin(f * 0.092) - 13 * pulse(f, 85, 16, 12) - 9 * pulse(f, 107, 7, 10) + 14 * pulse(f, 127, 10, 12)

    def art(self):
        fx = Effect(self, 1, "tempest")
        water = [fx.part(f"sea{i}", "nami_sea", breaker(i), -0.044 - 0.015 * i) for i in range(3)]
        foam = [fx.part(f"spray{i}", "nami_awa", zeal.sweep(21, 27, 11, 1.05, i * pi), -0.11) for i in range(2)]
        crests = [fx.part(f"crest{i}", "nami_giza") for i in range(5)]
        droplets = fx.part("splash", "nami_awa_b", zeal.spray(11, 36, True))
        crown = fx.part("stamp", "nami_giza")
        spout = fx.part("spout", "nami_giza")
        froth = fx.part("whitecaps", "nami_awa_b", zeal.spray(17, 22, True))
        ring = fx.part("wake", "sea_pulse")
        for f in fx.keys:
            eye, _ = self.camera(f)
            thrown = span(f, 63, 85)
            ball = self.spear(f)
            liquid = pulse(f, 69, 7, 16)
            rise = add3(ball, [0, -2 - 9 * thrown, 0])
            spout.show(f, rise, billboard(rise, eye), [9 + 19 * thrown, 7 + 13 * thrown, 1], 30 * liquid)
            froth.show(f, rise, billboard(rise, eye, f * 2.5), 7 + 29 * thrown, 29 * liquid)
            stomp = span(f, 63, 80)
            pos = [self.size * self.plant[0], 2, self.size * self.plant[2]]
            face = billboard(pos, eye)
            droplets.show(f, pos, face, 7 + 62 * ease_out(stomp), 30 * pulse(f, 65, 2, 15))
            crown.show(
                f,
                add3(pos, [0, 7 * stomp - 1, 0]),
                face,
                [7 + 38 * stomp, 3 + 11 * stomp, 1],
                26 * pulse(f, 66, 3, 8),
            )
            ring.show(f, pos, euler([90, 0, 0]), 4 + 70 * ease_out(stomp), 29 * pulse(f, 65, 2, 13))
            pool = ease_out(span(f, 1, 26))
            clear = ramp(f, 78, 98)
            for i, tr in enumerate(water):
                wake = span(f, 63 + i * 2, 87 + i * 4)
                spread = ease_out(wake)
                reach = (0.9 + 0.44 * i) * pool + 2.6 * spread
                height = 0.22 + 0.1 * sin(f * 0.22 + i) + (1.26 - i * 0.19) * sin(pi * wake)
                tr.show(
                    f,
                    [9 * spread, 0.3, 4 + 24 * spread],
                    kit.yaw(1.6 * f + 58 * i),
                    [reach, height * pool, reach],
                    (28 - 3 * i) * pool * (1 - clear),
                )
            for i, tr in enumerate(foam):
                reach = (1.07 + 0.53 * i) * pool + 2.3 * ease_out(stomp)
                tr.show(
                    f,
                    [10 * stomp, 1.25 + 7 * sin(pi * stomp), 4 + 21 * stomp],
                    kit.yaw(7 * f + 167 * i),
                    [reach, 0.19 + 0.34 * sin(pi * stomp), reach],
                    25 * pool * (1 - clear),
                )
            for i, tr in enumerate(crests):
                u = span(f, 63 + i, 80 + 2 * i)
                a = pi * (i + 0.4) / 5
                radius = 6 + (40 + 8 * (i % 2)) * ease_out(u)
                p = add3(pos, [radius * cos(a), (11 + 6 * (i % 3)) * 4 * u * (1 - u), radius * sin(a)])
                tr.show(f, p, billboard(p, eye, 32 * cos(a)), [7 + 18 * u, 6 + 12 * u, 1], 28 * sin(pi * u))
        fx.save(texture)
        fx = Effect(self, 2, "poseidon")
        spear = fx.part("fork", "wash", trident_mesh(), opaque=True)
        jewels = [fx.part(f"star{i}", "gold_blaze") for i in range(3)]
        flashes = [fx.part(f"flare{i}", "gold_jet") for i in range(3)]
        forging = fx.part("forge", "gold_point", zeal.spray(42, 29, True))
        departure = fx.part("bore", "gold_pulse")
        for f in fx.keys:
            if f < self.release:
                continue
            b = self.spear(f)
            eye, _ = self.camera(f)
            axis = unit(sub3(self.spear(f + 1), self.spear(f - 1)))
            rot = kit.basis(unit(kit.cross(axis, [-1, 0, 0])), axis, [-1, 0, 0])
            turn = span(f, self.release, 115)
            drill = 360 * ease_out(span(f, 115, 137), 1.3)
            bank = 38 * pulse(f, 142, 9, 8) - 27 * ramp(f, 149, 163)
            twist = mul3(euler([0, 98 * (1 - turn) ** 2 - drill + bank, 0]), rot)
            size = ease_out(turn) + 0.18 * pulse(f, 115, 4, 5)
            length = size * (1 + 0.42 * pulse(f, 115, 6, 7))
            spear.show(f, b, twist, [size, length, size], 31)
            flash = pulse(f, 114, 6, 10)
            forge = sub3(b, scale3(axis, 12 + 26 * turn))
            forging.show(f, forge, billboard(forge, eye, f * 3), 7 + 19 * turn, 30 * flash)
            departure.show(f, sub3(b, scale3(axis, 8)), kit.aim(axis), 5 + 30 * span(f, 109, 122), 30 * flash)
            for i, tr in enumerate(jewels):
                p = add3(b, apply3([(i - 1) * 9 * size, (4 if i == 1 else 1) * length, 0], twist))
                tr.show(f, p, billboard(p, eye, 9 * f), size * (2.8 + 0.8 * sin(0.47 * f + i) + flash), 30)
                half = (9 + 3 * sin(f * 0.8 + i)) * size
                glow = sub3(p, scale3(axis, half))
                flashes[i].show(f, glow, kit.ribbon(glow, p, eye), [1.7 * size, half, 1], size * (19 + 10 * flash))
        fx.save(texture)
        fx = Effect(self, 3, "riptide")
        streams = [
            fx.part(f"tide{i}", "nami_sea", zeal.sweep(9 + 2 * i, 76, 8, 0.82 + i * 0.34, i * pi), -0.19 - i * 0.08)
            for i in range(2)
        ]
        dust = fx.part("foam", "nami_awa_b", zeal.spray(3, 32, True))
        crash = fx.part("blast", "sea_blaze")
        currents = [fx.part(f"current{i}", "sea_jet") for i in range(3)]
        whitecaps = [
            fx.part(f"curl{i}", "nami_awa", zeal.sweep(8, 33, 6, 0.55, 0, count=12), -0.24) for i in range(3)
        ]
        spindrift = [fx.part(f"mist{i}", "nami_awa_b", zeal.spray(12 + i, 9, True)) for i in range(4)]
        shock = fx.part("impact", "gold_pulse")
        shine = fx.part("gold", "gold_glow")
        foam = fx.part("spray", "nami_awa_b", zeal.spray(6, 34, True))
        glint = fx.part("glint", "gold_blaze")
        rings = [fx.part(f"vortex{i}", "sea_pulse") for i in range(2)]
        wake = fx.part("keel", "nami_awa_b", zeal.spray(28, 29, True))
        spray = fx.part("spraytip", "nami_giza")
        for f in fx.keys:
            b = self.spear(f)
            eye, _ = self.camera(f)
            power = pulse(f, self.hit, 1, 9)
            crush = ramp(f, 96, 105) * (1 - ramp(f, self.release, 114))
            press = span(f, 95, 107)
            origin = self.spear(min(f, self.release))
            face = billboard(origin, eye)
            shine.show(f, add3(origin, scale3(face[6:], 3)), face, 11 + 1.7 * sin(f * 0.78), 23 * crush)
            shock.show(f, b, face, 5 + 27 * ease_out(press), 30 * power)
            glint.show(f, origin, billboard(origin, eye, 15 * f), 8 + 9 * crush, 30 * pulse(f, 107, 9, 10))
            crash.show(f, b, billboard(b, eye, f * 6), 12 + 42 * power, 30 * power)
            dust.show(
                f, b, billboard(b, eye, f * 2), 24 + 55 * ease_out(span(f, self.hit, self.release + 3)), 31 * power
            )
            if f <= self.release:
                continue
            axis = unit(sub3(self.spear(f + 1), self.spear(f - 1)))
            amount = ease_out(span(f, self.release, self.release + 11))
            age = f - self.release
            frame = kit.aim(axis)
            p = self.spear(max(self.release, f - 6))
            foam.show(f, p, billboard(p, eye, 9 * f), amount * (22 + 5 * cos(f * 0.49)), 24 * amount)
            skim = ramp(f, 131, 138)
            skim_point = [-4, 1, b[2] - 43 - 4 * sin(f * 1.1)]
            wake.show(f, skim_point, billboard(skim_point, eye), [28, 10 + 5 * sin(f * 0.45), 1], 27 * skim)
            spray.show(f, skim_point, billboard(skim_point, eye), [22, 5 + 2 * sin(f * 0.71), 1], 21 * skim)
            for i, tr in enumerate(rings):
                phase = ((f - self.release) / 7 + 0.5 * i) % 1
                center = sub3(b, scale3(axis, 4 + 71 * phase))
                tr.show(f, center, kit.aim(axis), 9 + 15 * phase, 30 * amount * sin(pi * phase))
            for i, current in enumerate(currents):
                angle = age * 0.39 + i * tau / 3
                radius = 4 + 2 * sin(age * 0.53 + i)
                tip = add3(b, apply3([radius * cos(angle), radius * sin(angle), -13], frame))
                tail = self.spear(max(self.release, f - 8 - 2 * i))
                tail = add3(tail, apply3([9 * cos(angle - 2), 8 * sin(angle - 2), 0], frame))
                center = lerp3(tail, tip, 0.5)
                length = kit.dot(sub3(tip, tail), axis)
                if length < 1:
                    continue
                current.show(
                    f, center, kit.ribbon(tail, tip, eye), [5 + 2 * cos(angle), dist(tip, tail) / 2, 1], 24 * amount
                )
                drift = (age / 10 + i / 3) % 1
                crest = sub3(self.spear(max(self.release, f - 1 - drift * 9)), scale3(axis, 12))
                roll = mul3(euler([90, 0, 120 * i + 270 * drift]), frame)
                width = 0.58 + 1.5 * drift
                whitecaps[i].show(f, crest, roll, [width, 0.55 + drift, width], 30 * amount * sin(pi * drift))
            for i, flecks in enumerate(spindrift):
                drift = (age / 8 + i / 4) % 1
                angle = (age - 8 * drift) * 0.49 + i * 2.4
                radius = 7 + 21 * drift
                point = self.spear(max(self.release, f - 1 - 8 * drift))
                point = add3(point, apply3([radius * cos(angle), radius * sin(angle) - 9 * drift**2, -15], frame))
                flecks.show(
                    f, point, billboard(point, eye, 180 * drift), 7 + 22 * drift, 31 * amount * sin(pi * drift)
                )
            for i, tr in enumerate(streams):
                phase = age * 0.51 + i * pi
                width = 0.95 + 0.24 * sin(phase)
                rotation = mul3(euler([90, 0, (24 - i * 11) * age]), frame)
                stretch = amount * (1.1 + 0.2 * cos(phase))
                center = sub3(b, scale3(axis, 12 + 38 * stretch))
                tr.show(f, center, rotation, [width, stretch, width], 27)
        fx.save(texture)


class ZealRocket(Shot):
    heel, hit, release, hide, rush = 38, 74, 78, 88, 122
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
        (38, "touch_back"),
        (39, "plant"),
        (41, "snarl"),
        (44, "heart"),
        (46, "surge"),
        (48, "fold"),
        (50, "cross"),
        (52, "spring"),
        (54, "torrent"),
        (56, "roar"),
        (59, "spread"),
        (61, "rush"),
        (63, "rise"),
        (66, "draw"),
        (71, "whip"),
        (74, "kick"),
        (76, "strain"),
        (78, "break"),
        (80, "flight"),
        (87, "rush"),
        (101, "pass"),
        (109, "flight"),
        (122, "rush"),
        (130, "final"),
    ]

    def __init__(self):
        super().__init__(449, [0, 47, 63, 88, 122, 140])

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
                (42, [45]),
                (51, [51]),
                (64, [60]),
                (68, [63]),
                (70, [64]),
                (72, [64.76]),
                (74, [66]),
                (77, [66.15]),
                (79, [68]),
                (81, [71]),
                (84, [72]),
                (88, [73]),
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
            if 30 < f < 49:
                flick = 17 + (f - 33) * 0.5
                heels = stock(100060, size)["waist"]["t"]
                balance = lerp3(heels[int(flick)], heels[int(flick) + 1], flick % 1)
                power = ramp(f, 30, 37) * (1 - ramp(f, 42, 49))
                pose(j, size, f, 100060, flick, balance, power)
            if f == 50:
                support = kit.world_point(j, ["leg3L", "leg2L", "leg1L", "waist"], f)
            if 51 <= f < self.hit:
                load = pulse(f, 66, 13, 6)
                drive = pulse(f, 72, 5, 2)
                draw = pulse(f, 67, 11, 4)
                for name, angle in (("leg1R", 6), ("leg2R", 23), ("leg3R", -9)):
                    j[name]["r"][f] = mul3(euler([angle * draw, 0, 0]), j[name]["r"][f])
                twist = 14 * load - 12 * drive
                hip = j["waist"]
                hip["t"][f] = add3(hip["t"][f], [0.58 * load, -1.65 * load, -0.94 * load])
                hip["r"][f] = mul3(kit.yaw(twist), hip["r"][f])
                recoil = euler([8 * load - 14 * drive, -1.3 * twist, -5 * load])
                j["chest"]["r"][f] = mul3(recoil, j["chest"]["r"][f])
                sole = mul3(j["leg3L"]["r"][f], kit.leg_frames(j, "L", f)[1])
                lock = ramp(f, 51, 58) * (1 - ramp(f, 70, self.hit))
                kit.place_foot(j, "L", f, support, lock, mul3(sole, kit.yaw(-twist)))
            if f == self.hit:
                toe = foot(j, "R", f)
                shift = sub3(anchor, toe)
                shift[1] = 0
                shift[2] -= (4 - (toe[1] - 2) ** 2) ** 0.5
        blend_transition(j, "leg", self.release, 86)
        # Skip the stock toe retraction between the scoop and the high follow-through.
        start, finish = self.release - 1, self.release + 4
        for name in ("leg1R", "leg2R", "leg3R"):
            rotation = j[name]["r"]
            for f in range(self.release, finish):
                rotation[f] = kit.blend_rotation(rotation[start], rotation[finish], span(f, start, finish))
        for f in range(29, self.FRAMES):
            j["root"]["t"][f] = add3(j["root"]["t"][f], scale3(shift, ramp(f, 29, 39)))
        heel = kit.world_point(j, ["leg3R", "leg2R", "leg1R", "waist", "root"], self.heel, [0, -0.5, -0.7])
        gap = sub3(heel, self.ball(self.heel))
        gap[1] = 0
        distance = (4 - (heel[1] - 2) ** 2) ** 0.5
        correction = sub3(scale3(unit(gap), distance), gap)
        for f in range(32, 45):
            offset = scale3(correction, pulse(f, self.heel, 6, 6))
            j["root"]["t"][f] = add3(j["root"]["t"][f], offset)
        return j

    def ball_scale(self, f):
        if f < 52:
            press = pulse(f, self.heel, 1, 2) + 0.5 * pulse(f, 48, 1, 2)
            return [1 + 0.18 * press, 1 - 0.35 * press, 1 + 0.16 * press]
        return super().ball_scale(f)

    def ball(self, f):
        catch = [-4.7, 2, 4.5]
        if f < self.heel:
            dribble = control(f + 10, 0, self.stride(f))
            return lerp3(dribble, catch, ramp(f, 29, self.heel))
        if f < 52:
            hop = span(f, self.heel, 48)
            drop = span(f, 48, 52)
            point = lerp3(catch, [-1.8, 2, 8.5], span(f, self.heel, 52))
            flick = pulse(f, 42, 4, 10)
            rise = 20 * hop * (1 - hop) + 3 * drop * (1 - drop)
            return add3(point, [-4.8 * flick, rise, -3.25 * flick])
        u = max(0, f - self.release) / (self.FRAMES - self.release - 1)
        u += 0.035 * sin(tau * u)
        return [-1.8, 2 + 4 * 163 * u * (1 - u) + 9 * u, 8.5 + 490 * u]

    def camera(self, f):
        b = self.ball(f)
        if f < 47:
            u = span(f, 0, 47)
            z = self.stride(f)
            focus = pulse(f, 38, 14, 12)
            eye = [-38 - 13 * u, 8 + 8 * u, z + 56 - 32 * u]
            target = [-2 * focus, 11 + 2 * u - 4 * focus, z + 5 - 3 * u]
            return eye, add3(target, shake(f, self.heel, 0.92))
        if f < 63:
            u = span(f, 47, 63)
            return [-32 - 13 * u, 5 + 9 * u, -31 + 38 * u], [0, 11, -4 + 3 * u]
        if f < self.hide:
            u = span(f, 63, self.hit)
            pull = ease_out(span(f, self.release, self.hide))
            press = ramp(f, 67, self.release) * (1 - pull)
            jolt = add3(shake(f, self.hit, 1.5, 2), shake(f, self.release, 1.9, 2))
            eye = [-52 + 7 * u + 5 * press - 135 * pull, 5 + 4 * u + 38 * pull, 21 - 27 * u + 29 * pull]
            target = [0, 11 - 5 * press + 48 * pull, 5 + 56 * pull]
            return add3(eye, shake(f, self.hit, 1.7)), add3(target, jolt)
        if f < self.rush:
            u = span(f, self.hide, self.rush)
            return [-155 - 204 * sin(pi * u), 64 + 61 * u, b[2] + 74 - 148 * u], [0, b[1] - 18, b[2] - 38]
        u = span(f, self.rush, self.FRAMES - 1)
        chase = [98 - 54 * u, 89 - 39 * u, -86 + 53 * u]
        return add3(b, chase), add3(b, [0, -11 + 15 * u, 17 - 23 * u])

    def roll(self, f):
        return (
            15 * pulse(f, 130, 8, 10)
            - 7 * pulse(f, 23, 23, 10)
            + 9 * pulse(f, 51, 4, 12)
            - 13 * pulse(f, 75, 12, 13)
            + 11 * pulse(f, 103, 15, 19)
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
            gather = ramp(f, 42, 62)
            power = ramp(f, 2, 33) * (1 - ramp(f, 74, 81))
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
        smear = [fx.part(f"cut{i}", "sun_jet") for i in range(3)]
        embers = fx.part("cinders", "gold_point", zeal.spray(59, 20, True))
        core = fx.part("heat", "sun_glow")
        sun = fx.part("flare", "gold_blaze")
        for f in fx.keys:
            eye, _ = self.camera(f)
            boot = foot(j, "R", f)
            power = ramp(f, 42, 63) * (1 - ramp(f, 75, 79))
            for i, tr in enumerate(streams):
                radius = 1.2 - 0.54 * ramp(f, 56, 71)
                tr.show(f, boot, euler([0, -18 * f, -24]), radius, 29 * power)
            for i, stroke in enumerate(smear):
                start = foot(j, "R", max(0, f - i - 1))
                end = foot(j, "R", max(0, f - i))
                axis = sub3(end, start)
                if 69 <= f <= 77 and hypot(*axis) > 0.45:
                    stroke.show(
                        f,
                        lerp3(start, end, 0.5),
                        kit.ribbon(start, end, eye),
                        [4 - 0.7 * i, 0.72 * hypot(*axis), 1],
                        (28 - 5 * i) * power,
                    )
            burst = ease_out(span(f, 36, 48))
            ground = self.ball(self.heel)
            embers.show(f, ground, billboard(ground, eye), [17 * burst, 5 * burst, 1], 28 * pulse(f, 39, 3, 10))
            core.show(f, boot, billboard(boot, eye), 9 + sin(f * 0.57), 30 * power)
            sun.show(f, boot, billboard(boot, eye, 12 * f), 6 + sin(f * 0.62), 29 * power)
        fx.save(texture)
        self.flight()
