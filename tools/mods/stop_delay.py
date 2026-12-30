"""Stop the first defender in mid-stride, then delay the ball past the second."""

from math import atan2, cos, hypot, pi, sin, tau
from typing import ClassVar

import hissatsu_kit as kit
from castle_wall_art import paint_a5i3
from field_moves import Move, blend_transition, body, control, ground_kick, pose, run, swing_arm
from field_shots import GOLD, Effect, texture, zeal
from hissatsu_kit import add3, billboard, ease_out, lerp3, pulse, shake, span, sub3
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
    hit, release, banner = 107, 109, 12
    vanish, return_ball = 118, 157
    EFFECTS: ClassVar = {1: (1, 2, 3), 2: (4, 5, 6, 7), 3: (0, 1, 2, 3, 4, 5, 6, 7)}
    effect_offsets: ClassVar = {(3, 2): 22, (3, 3): -148, (3, 4): -122, (3, 5): -88, (3, 6): -80, (3, 7): -43}
    speedlines = (0, 1, 2, 3, 5, 7)
    bank = "3D_077"
    sounds = ()
    cues = ()
    events = ((0, "play_se 2, 501 &"),)

    def __init__(self):
        super().__init__(465, [0, 20, 44, 70, 89, 114, 128, 154, 185])

    def runner(self, f):
        if f < 44:
            return [0, 0, 1.7 * min(f - 18, 0)]
        if f < 89:
            u = span(f, 44, 86)
            return [-7 * sin(pi * u) ** 2, 0, 70 * u]
        u = span(f, 123, 149)
        return [-8 * sin(pi * u) ** 2, 0, 70 + max(f - 123, 0) * 1.72]

    def enemy(self, f, actor):
        if actor == 1:
            return [2, 0, 25 + 1.27 * max(0, 28 - f) - 1.36 * max(0, f - 80)]
        return [0, 0, 110 + 1.1 * max(0, 108 - f) - 2 * pulse(f, 116, 8, 9)]

    def player(self, size, actor):
        j = body(size, self.FRAMES)
        height = j["waist"]["t"][0][1]
        for f in range(self.FRAMES):
            if actor:
                x, _, z = self.enemy(f, actor)
                phase = min(f, 28) + max(0, f - 80) if actor == 1 else min(f, 110)
                run(j, size, f, phase + actor * 3, x, z, True)
                if actor == 2 and f >= 105:
                    brace = pulse(f, 119, 8, 16)
                    pose(j, size, f, 101190, 91, [0, height - 1.3, 0], ramp(f, 105, 114), 180)
                    j["root"]["t"][f] = [x, 0, z]
                    j["chest"]["r"][f] = euler([11 - 46 * brace, 63 * ramp(f, 135, 152), 0])
                    j["head"]["r"][f] = euler([16 * brace, 47 * ramp(f, 131, 146), 0])
                    for sign, side in ((1, "L"), (-1, "R")):
                        j["arm1" + side]["r"][f] = euler([0, -sign * 61, sign * (-55 + 63 * brace)])
                        j["arm2" + side]["r"][f] = euler([0, -sign * 15, sign * 63 * brace])
                        kit.place_foot(j, side, f, [sign * 3.5, 1.8, sign * 2], 1, kit.yaw(sign * 14))
                continue
            x, _, z = self.runner(f)
            phase = f + 13 if f < 44 else f - 40
            run(j, size, f, phase, x, z)
            if 11 <= f < 51:
                stop = ramp(f, 11, 19) * (1 - ramp(f, 42, 51))
                pose(j, size, f, 101190, 1 + 14 * span(f, 15, 40), [0, height - 0.8, 0], stop)
                j["root"]["t"][f] = [x, 0, z]
                for side, sign in (("L", 1), ("R", -1)):
                    kit.place_foot(j, side, f, [sign * 2.5, 1.8, sign * 1.5], stop, kit.yaw(sign * 11))
            if 78 <= f <= 130:
                weight = ramp(f, 78, 87) * (1 - ramp(f, 121, 130))
                ground_kick(j, size, f, 87, self.hit, self.release, weight, pass_ball=True)
                j["root"]["t"][f] = [x, 0, z]
        if not actor:
            swing_arm(j, 11, 19)
            swing_arm(j, 42, 51)
            blend_transition(j, "leg", 100, 107)
        return j

    def ball(self, f):
        x, _, z = self.runner(f)
        if f < 44:
            return lerp3(control(f + 13, x, z), [-1.8, 2, 8.5], ramp(f, 10, 20))
        if f < 89:
            return lerp3(control(f - 40, x, z), [-1.8, 2, 78.5], ramp(f, 79, 87))
        if f <= self.vanish:
            return lerp3([-1.8, 2, 78.5], [0, 15, 103], span(f, 109, 118))
        if f < self.return_ball - 1:
            return [0, -320, 0]
        return control(f - 40, x, z)

    def ball_scale(self, f):
        if f < self.vanish:
            return super().ball_scale(f)
        return [ramp(f, self.return_ball - 1, self.return_ball + 1)] * 3

    def camera(self, f):
        x, _, z = self.runner(f)
        if f < 20:
            return [-32 + f * 0.8, 6, 43 + z], [0, 11, z + 8]
        if f < 44:
            u = span(f, 20, 44)
            return add3([-29 + 14 * u, 15 + 6 * u, 25 + u], shake(f, 28, 1.1)), [0, 17, 1]
        if f < 70:
            u = span(f, 44, 70)
            return [-48 + 3 * u, 17 - 7 * u, 29 - 12 * u], [0, 10, 15 + 16 * u]
        if f < 89:
            return [29, 7, z + 37], [x, 11, z + 8]
        if f < 114:
            return add3([23, 15, 35 + 14 * span(f, 89, 114)], shake(f, 107, 1)), [0, 10, 85 + 13 * span(f, 106, 114)]
        if f < 128:
            u = span(f, 114, 128)
            return [-25 + 12 * u, 13, 80 + 5 * u], [0, 15, 103]
        if f < 154:
            u = span(f, 128, 154)
            return [-60 + 9 * u, 17, 132 - 27 * u], [0, 11, 92 + 21 * u]
        u = span(f, 154, 185)
        return [-14 - 25 * u, 4 + 8 * u, z + 28 + 14 * u], [x, 5 + 7 * u, z + 7]

    def roll(self, f):
        return (
            -8 * pulse(f, 28, 8, 16) + 7 * pulse(f, 48, 4, 22) - 11 * pulse(f, 110, 21, 4) + 9 * pulse(f, 118, 4, 10)
        )

    def art(self):
        original = kit.DATA / "effect3d/eff/eff10119001.pac"
        clips = [(1, 10), (11, 22), (23, 35), (36, 45), (46, 58), (59, 66), (67, 79), (80, 92)]
        table = author.build_ctb(
            [
                (n + "_ef", start, end, (end - start) / (2 * (b - a)))
                for (n, a, b), (start, end) in zip(self.CUTS, clips, strict=True)
            ]
        )
        tracks = motion.decode((original / "03.nsbca").read_bytes())["anims"][0]["joints"]
        for f in range(23, 36):
            tracks[9]["s"][f] = [0, 0, 0]
            tracks[7]["t"][f] = [60, 13, 0]
        files = {p.name: p.read_bytes() for p in original.iterdir() if p.is_file()}
        files["02.ctb"] = table
        files["03.nsbca"] = author.build_nsbca("freeze", 93, tracks)
        self.pack(
            "effect3d/eff",
            "eff",
            3,
            sorted(files.items()),
        )
        fx = Effect(self, 1, "time")
        shade = fx.part("dark", "heavens_t_04")

        face = fx.part("numerals", "dial")
        halo = fx.part("freeze", "gold_pulse")
        hands = [fx.part(f"hand{i}", "wash", needle()) for i in range(2)]
        light = fx.part("flash", "gold_blaze")
        gold = fx.part("shade", "gold_glow")
        for f in fx.keys:
            eye, target = self.camera(f)
            p = [-4, 16, 0] if f < 44 else [2, 13, 25]
            rot = billboard(p, eye)
            r = (9 if f < 44 else 16) * ease_out(span(f, 20, 29))
            a = ramp(f, 20, 26) * (1 - ramp(f, 69, 79))
            dark = ramp(f, 24, 30) * (1 - ramp(f, 68, 78))
            background = add3(eye, kit.scale3(kit.unit(kit.sub3(target, eye)), 92))
            shade.show(f, background, billboard(target, eye), 92, 9 * dark)

            center = sub3(p, kit.scale3(rot[6:9], 8))
            face.show(f, center, rot, r, 23 * a)
            halo.show(f, center, rot, 1.28 * r, 28 * a)
            gold.show(f, sub3(center, rot[6:9]), rot, r * 1.7, 20 * a)
            sweep = 283 * span(f, 20, 28) + 175 * ramp(f, 69, 79)
            for i, tr in enumerate(hands):
                turn = mul3(euler([0, 0, -sweep if i else 37 - sweep / 12]), rot)
                tr.show(f, add3(center, kit.scale3(rot[6:9], 0.35 + 0.2 * i)), turn, r * (1 if i else 0.72), 31 * a)
            light.show(f, p, rot, 32, 28 * max(pulse(f, 28, 2, 7), pulse(f, 76, 4, 5)))
        fx.save(watch_texture)
        fx = Effect(self, 2, "delay")
        orb = fx.part("blink", "gold_blaze")
        rim = fx.part("clock", "dial")
        ring = fx.part("ring", "gold_pulse")
        sparks = fx.part("spark", "gold_point", zeal.spray(15, 19, True))
        for f in fx.keys:
            eye, _ = self.camera(f)
            t = min((self.hit, self.vanish, self.return_ball), key=lambda v: abs(f - v))
            u = span(f, t - 2, t + 10)
            p = self.ball(t)
            a = pulse(f, t, 3, 10)
            rot = billboard(p, eye, f * 5)
            orb.show(f, p, rot, 13 * a, 30 * a)
            rim.show(f, p, rot, 11 * u, 30 * a)
            ring.show(f, p, rot, 15 * u, 30 * a)
            sparks.show(f, p, rot, 17 * u, 30 * a)
        fx.save(watch_texture)
