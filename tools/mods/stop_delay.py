"""Stop the first defender in mid-stride, then delay the ball past the second."""

from math import atan2, cos, hypot, pi, sin, tau
from typing import ClassVar

import hissatsu_kit as kit
from castle_wall_art import paint_a5i3
from field_moves import (
    Move,
    blend_transition,
    body,
    control,
    ground_kick,
    pose,
    run,
    swing_arm,
)
from field_sfx import CLOCK, CLOCK_BANK
from field_shots import GOLD, Effect, texture, zeal
from hissatsu_kit import add3, billboard, lerp3, pulse, shake, span, sub3
from nitro import author, effectmodel
from nitro.author import euler, motion, mul3
from zeal_beyond import ramp


def antique_dial(x, y):
    r = hypot(x, y)
    angle = atan2(x, y)
    if r > 1:
        return 0, 0
    gleam = 0.65 + 0.18 * sin(angle * 3 + 0.7) + 0.09 * cos(42 * r + 6 * angle)
    if r > 0.9:
        return gleam + 0.22 * sin((r - 0.9) * 78), 1
    if 0.84 < r < 0.89 and abs(sin(angle * 30)) < 0.38:
        return 0.93, 1
    if 0.56 < r < 0.58 or 0.805 < r < 0.823 or 0.43 < r < 0.443 or r < 0.074:
        return gleam + 0.17, 1
    n = round(angle * 12 / tau)
    local = angle - n * tau / 12
    roman = ("XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI")[n % 12]
    if 0.602 < r < 0.785:
        u = r * sin(local) / 0.087 + len(roman) * 0.5
        v = (r - 0.602) / 0.183
        if 0 <= u < len(roman):
            letter = roman[int(u)]
            d = abs(u % 1 - 0.5)
            ink = (
                (d < 0.135 or (d < 0.31 and (v < 0.09 or v > 0.91)))
                if letter == "I"
                else (abs(d - (0.36 * v if letter == "V" else 0.4 * abs(2 * v - 1))) < 0.135)
            )
            if ink:
                return 0.96, 1
    if abs(r - 0.35 - 0.05 * cos(12 * angle)) < 0.011:
        return gleam, 0.91
    return 0.04 + 0.09 * r + 0.04 * sin(24 * r + 2 * angle), 0.63


def watch_texture(name):
    if name == "twilight":
        return effectmodel.texture(name, 8, 8, [0] * 64, [31] * 64, [(11, 14, 41)] * 8)
    if name == "dial":
        return effectmodel.texture(name, 128, 128, *paint_a5i3((128, 128), antique_dial, samples=2), GOLD)
    return texture(name)


def needle():
    mesh = []
    for y1, y2, w1, w2 in (
        (-0.21, -0.14, 0.01, 0.064),
        (-0.14, 0.32, 0.064, 0.024),
        (0.32, 0.49, 0.024, 0.075),
        (0.49, 0.62, 0.075, 0.001),
    ):
        mesh.append(
            [
                ([x, y, 0], (0.5, 0.5), c)
                for x, y, c in (
                    (-w1, y1, (1, 0.57, 0.12)),
                    (w1, y1, (1, 0.83, 0.31)),
                    (w2, y2, (1, 0.96, 0.62)),
                    (-w2, y2, (1, 0.66, 0.18)),
                )
            ]
        )
    return mesh


class StopDelay(Move):
    cast = (("L1", 0, "_at_s0"), ("L2", 0, "_df_s0"), ("L3", 1, "_df_s1"))
    hit, release, banner = 132, 136, 15
    vanish, return_ball = 158, 216
    EFFECTS: ClassVar = {1: (1, 2, 3), 2: (4, 5, 6, 7), 3: (0, 1, 2, 3)}
    speedlines = (0, 4, 7)
    bank = CLOCK_BANK
    sounds = CLOCK
    cues = (
        (2, "step"),
        (10, "step"),
        (18, "touch"),
        (21, "tick"),
        (28, "tock"),
        (35, "stop"),
        (41, "suspend"),
        (48, "chime"),
        (61, "tick"),
        (76, "tock"),
        (91, "tick"),
        (96, "resume"),
        (105, "step"),
        (115, "touch"),
        (123, "tock"),
        (132, "pass"),
        (141, "tick"),
        (151, "tock"),
        (157, "skip"),
        (159, "chime"),
        (171, "tick"),
        (178, "echo"),
        (193, "step"),
        (202, "tock"),
        (213, "return"),
        (217, "chime"),
        (222, "touch"),
        (234, "step"),
    )

    def __init__(self):
        super().__init__(465, [0, 21, 55, 93, 114, 142, 177, 210, 243])

    def runner(self, f):
        if f < 55:
            return [0, 0, 1.7 * min(f - 18, 0)]
        if f < 114:
            u = span(f, 55, 109)
            return [-7.7 * sin(pi * u) ** 2, 0, 70 * u]
        u = span(f, 170, 211)
        return [-9 * sin(pi * u) ** 2, 0, 70 + max(f - 170, 0) * 1.65]

    def enemy(self, f, actor):
        if actor == 1:
            return [2, 0, 25 + 1.25 * max(0, 38 - f) - 1.5 * max(0, f - 97)]
        return [0, 0, 110 + 1.24 * max(0, 134 - f) + 1.6 * pulse(f, 160, 8, 14)]

    def player(self, size, actor):
        j = body(size, self.FRAMES)
        height = j["waist"]["t"][0][1]
        for f in range(self.FRAMES):
            if actor:
                x, _, z = self.enemy(f, actor)
                phase = min(f, 38) + max(0, f - 97) if actor == 1 else min(f, 135)
                run(j, size, f, phase + actor * 3, x, z, True)
                if actor == 2 and f >= 126:
                    plant = ramp(f, 126, 137)
                    brace = pulse(f, 160, 11, 16)
                    turn = ramp(f, 180, 205)
                    pose(j, size, f, 101190, 91, [0, height - 1.8 - 1.6 * brace, 0], plant, 180)
                    j["root"]["t"][f] = [x, 0, z]
                    for name, angles in (
                        ("waist", [8 - 9 * brace, 16 * turn, 0]),
                        ("chest", [9 - 41 * brace, 51 * turn, -8 * brace]),
                        ("head", [17 * brace, 47 * ramp(f, 171, 196), 5 * turn]),
                    ):
                        j[name]["r"][f] = kit.blend_rotation(j[name]["r"][f], euler(angles), plant)
                    for sign, side in ((1, "L"), (-1, "R")):
                        for part, angles in (
                            (1, [0, -sign * 61, sign * (-55 + 63 * brace)]),
                            (2, [0, -sign * 15, sign * 63 * brace]),
                        ):
                            track = j[f"arm{part}{side}"]["r"]
                            track[f] = kit.blend_rotation(track[f], euler(angles), plant)
                        kit.place_foot(j, side, f, [sign * 3.5, 1.8, sign * 1.7], plant, kit.yaw(sign * 14))
                continue
            x, _, z = self.runner(f)
            phase = f + 13 if f < 55 else f - 51 if f < 170 else f - 165
            run(j, size, f, phase, x, z)
            if 11 <= f < 62:
                stop = ramp(f, 11, 19) * (1 - ramp(f, 52, 62))
                pose(j, size, f, 101190, 1 + 14 * span(f, 16, 44), [0, height - 0.8, 0], stop)
                j["root"]["t"][f] = [x, 0, z]
                for side, sign in (("L", 1), ("R", -1)):
                    kit.place_foot(j, side, f, [sign * 2.5, 1.8, sign * 1.5], stop, kit.yaw(sign * 11))
            if 101 <= f < 178:
                weight = ramp(f, 101, 112) * (1 - ramp(f, 167, 178))
                ground_kick(j, size, f, 112, self.hit, self.release, weight, pass_ball=True)
                j["root"]["t"][f] = [x, 0, z]
        if not actor:
            swing_arm(j, 11, 19)
            swing_arm(j, 52, 62)
            blend_transition(j, "leg", 125, 132)
        return j

    def ball(self, f):
        x, _, z = self.runner(f)
        if f < 55:
            return lerp3(control(f + 13, x, z), [-1.8, 2, 8.5], ramp(f, 10, 20))
        if f < 114:
            return lerp3(control(f - 51, x, z), [-1.8, 2, 78.5], ramp(f, 102, 112))
        if f <= self.vanish:
            progress = kit.ease_out(span(f, self.release, self.vanish), 2.2)
            return lerp3([-1.8, 2, 78.5], [0, 14, 104], progress)
        if f < self.return_ball - 1:
            return [0, -320, 0]
        return control(f - 165, x, z)

    def ball_rotation(self, f):
        if f <= self.release:
            return super().ball_rotation(f)
        if f <= self.vanish:
            return euler([390 * kit.ease_out(span(f, self.release, self.vanish), 2.2), 0, 0])
        if f < self.return_ball - 1:
            return kit.IDENTITY
        return euler([90 * (self.ball(f)[2] - self.ball(self.return_ball)[2]) / pi, 0, 0])

    def ball_scale(self, f):
        if f < self.release:
            return super().ball_scale(f)
        if f <= self.vanish:
            trail = pulse(f, 139, 3, 6)
            shrink = 1 - ramp(f, 153, 158)
            return [shrink, shrink, shrink * (1 + trail)]
        return [ramp(f, self.return_ball - 1, self.return_ball + 1)] * 3

    def camera(self, f):
        x, _, z = self.runner(f)
        if f < 21:
            return [-32 + f * 0.7, 6, 45 + z], [0, 11, z + 8]
        if f < 55:
            u = span(f, 21, 55)
            return add3([-27 + 7 * u, 14 + 4 * u, 24 - 2 * u], shake(f, 38, 1.5)), [0, 16, 1]
        if f < 93:
            u = span(f, 55, 93)
            return [-54, 13 + 9 * u, 44 - 28 * u], [0, 11, 14 + 23 * u]
        if f < 114:
            return [32, 7, z + 39], [x, 11, z + 8]
        if f < 142:
            return add3([27, 15, 35 + 13 * span(f, 114, 142)], shake(f, 132, 1)), [0, 10, 85 + 13 * span(f, 132, 142)]
        if f < 177:
            u = span(f, 142, 177)
            return add3([-21 + 12 * u, 14 + 3 * u, 77 + 7 * u], shake(f, 158, 1.6)), [
                0,
                14,
                104 + 5 * ramp(f, 158, 176),
            ]
        if f < 210:
            u = span(f, 177, 210)
            return [-57 + 8 * u, 17, 133 - 39 * u], [-3, 10, 97 + 22 * u]
        u = span(f, 210, 243)
        return [-17 - 18 * u, 4 + 10 * u, z + 30 + 15 * u], [x, 4 + 7 * u, z + 8]

    def roll(self, f):
        return (
            -8 * pulse(f, 38, 11, 16) + 7 * pulse(f, 56, 3, 22) - 11 * pulse(f, 137, 21, 4) + 8 * pulse(f, 158, 5, 12)
        )

    def art(self):
        original = kit.DATA / "effect3d/eff/eff10119001.pac"
        clips = [(1, 5), (6, 20), (21, 39), (40, 64)]
        table = author.build_ctb(
            [
                (n + "_ef", start, end, (end - start) / (2 * (b - a)))
                for (n, a, b), (start, end) in zip(self.CUTS[:4], clips, strict=True)
            ]
        )
        tracks = motion.decode((original / "03.nsbca").read_bytes())["anims"][0]["joints"]
        for f in range(1, 65):
            for index in (6, 7):
                tracks[index]["t"][f][2] = 20
                tracks[index]["s"][f] = kit.scale3(tracks[index]["s"][f], 3.2 if index == 6 else 1.85)
            tracks[7]["t"][f] = [36, 14, 20] if f >= 21 else [19, 15, -21]
            tracks[9]["s"][f] = [0, 0, 0]
            for index in (10, 11):
                tracks[index]["t"][f] = [2, 11, 25]
        files = {p.name: p.read_bytes() for p in original.iterdir() if p.is_file()}
        files["02.ctb"] = table
        files["03.nsbca"] = author.build_nsbca("freeze", 93, tracks)
        self.pack("effect3d/eff", "eff", 3, sorted(files.items()))
        fx = Effect(self, 1, "time")
        shade = fx.part("night", "twilight")
        face = fx.part("numerals", "dial")
        halo = fx.part("freeze", "gold_pulse")
        hands = [fx.part(f"hand{i}", "wash", needle()) for i in range(2)]
        light = fx.part("flash", "gold_blaze")
        gold = fx.part("shade", "gold_glow")
        motes = fx.part("dust", "gold_point", zeal.spray(5, 42))
        for f in fx.keys:
            eye, target = self.camera(f)
            p = [2, 13, 25]
            rot = billboard(p, eye)
            a = ramp(f, 55, 58) * (1 - ramp(f, 89, 98))
            dark = ramp(f, 33, 44) * (1 - ramp(f, 91, 102))
            axis = kit.unit(kit.sub3(target, eye))
            background = add3(eye, kit.scale3(axis, 12))
            shade.show(f, background, billboard(target, eye), 30, 15 * dark)
            center = sub3(p, kit.scale3(rot[6:9], 6))
            r = 13 * kit.ease_out(span(f, 55, 61))
            face.show(f, center, rot, r, 26 * a)
            halo.show(f, center, rot, 1.13 * r, 28 * a)
            gold.show(f, sub3(center, rot[6:9]), rot, r * 1.7, 22 * a)
            sweep = 292 * span(f, 55, 61) + 95 * ramp(f, 88, 97)
            for i, tr in enumerate(hands):
                turn = mul3(euler([0, 0, -sweep if i else 37 - sweep / 12]), rot)
                tr.show(f, add3(center, kit.scale3(rot[6:9], 0.35 + 0.2 * i)), turn, r * (1 if i else 0.72), 31 * a)
            light.show(f, target, billboard(target, eye), 24, 29 * max(pulse(f, 38, 2, 7), pulse(f, 96, 3, 5)))
            motes.show(f, center, rot, 32, 25 * a)
        fx.save(watch_texture)
        fx = Effect(self, 2, "delay")
        orb = fx.part("blink", "gold_blaze")
        rim = fx.part("clock", "dial")
        ring = fx.part("ring", "gold_pulse")
        sparks = fx.part("spark", "gold_point", zeal.spray(15, 24, True))
        hands = [fx.part(f"skip{i}", "wash", needle()) for i in range(2)]
        for f in fx.keys:
            eye, _ = self.camera(f)
            t = min((self.hit, self.vanish, self.return_ball), key=lambda v: abs(f - v))
            u = span(f, t - 2, t + 15)
            p = self.ball(t)
            a = pulse(f, t, 5, 14)
            rot = billboard(p, eye)
            if 142 <= f < 177 or f >= 210:
                phase = span(f, t - 11, t + 14)
                r = (6.7 if f < 177 else 3.9) * ramp(f, t - 11, t - 3) * (1 - ramp(f, t + 6, t + 16))
                center = sub3(p, kit.scale3(rot[6:9], 1.5))
                if f >= 210:
                    center[1] = 4.2
                rim.show(f, center, rot, r, 29)
                for i, tr in enumerate(hands):
                    turn = mul3(euler([0, 0, (-330 * phase if i else 68 - 44 * phase)]), rot)
                    tr.show(f, add3(center, kit.scale3(rot[6:9], 0.35 + 0.2 * i)), turn, r * (1 if i else 0.72), 30)
            orb.show(f, p, rot, 13 * a, 30 * pulse(f, t, 2, 6))
            ring.show(f, p, rot, 16 * u, 30 * a)
            sparks.show(f, p, rot, 19 * u, 30 * a)
        fx.save(watch_texture)
