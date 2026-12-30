"""Stop the first defender in mid-stride, then delay the ball past the second."""

from itertools import pairwise
from math import atan2, ceil, cos, hypot, pi, sin, tau
from typing import ClassVar

import hissatsu_kit as kit
from castle_wall_art import paint_a5i3
from field_moves import (
    Move,
    blend_transition,
    body,
    ground_kick,
    pose,
    run,
    swing_arm,
)
from field_sfx import CLOCK, CLOCK_BANK
from field_shots import GOLD, Effect, texture, zeal
from hissatsu_kit import (
    add3,
    apply3,
    billboard,
    lerp3,
    pulse,
    scale3,
    shake_dual,
    span,
    sub3,
)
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


def clock_wave():
    def edge(i):
        angle = tau * i / 48
        return [
            ([r * cos(angle), 0, r * sin(angle)], (0.5, 0.5), c)
            for r, c in ((0.94, (0.68, 0.29, 0.05)), (0.979, (1, 0.95, 0.58)), (1, (1, 0.59, 0.1)))
        ]

    rings = [edge(i) for i in range(49)]
    return [[a[k], a[k + 1], b[k + 1], b[k]] for a, b in pairwise(rings) for k in range(2)]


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
            brake = span(f, 12, 20)
            return [0, 0, 2.22 * min(f - 16, -4) + 8.88 * brake * (2 - brake)]
        if f < 114:
            u = span(f, 55, 109)
            z = 106 * u - 2.7 * sin(tau * u) - 0.67 * sin(3 * tau * u)
            return [-13 * sin(pi * u) ** 2, 0, z]
        u = span(f, 173, 209)
        sprint = max(0, f - 173)
        z = 106 + 2.43 * sprint - 5 * (1 - (1 - span(f, 173, 179)) ** 2)
        return [-13 * sin(pi * u) ** 2, 0, z]

    def bearing(self, f):
        if 55 < f < 109 or 173 < f < 209:
            dx, _, dz = sub3(self.runner(f + 2), self.runner(f - 2))
            return atan2(dx, dz) * 360 / tau
        return 0

    def dribble(self, f, phase):
        u = (phase + 2) % 20 / 20
        lift = sin(pi * u)
        offset = [-1.39, 2 + 0.68 * lift, 9.15 + 3.8 * lift]
        heading = self.bearing(f)
        return add3(self.runner(f), apply3(offset, kit.yaw(heading)))

    def enemy(self, f, actor):
        if actor == 1:
            return [2, 0, 31 + 1.85 * max(0, 38 - f) - 1.5 * max(0, f - 97)]
        stumble = ramp(f, 191, 200)
        chase = span(f, 201, 214) ** 1.6
        pursuit = max(0, f - 214)
        return [
            -4.8 * stumble - 2 * chase + 4.8 * ramp(f, 214, 242),
            0,
            146 + 1.74 * max(0, 134 - f) + 1.6 * pulse(f, 160, 8, 14) + 2 * stumble + 13 * chase + 1.72 * pursuit,
        ]

    def player(self, size, actor):
        j = body(size, self.FRAMES)
        height = j["waist"]["t"][0][1]
        for f in range(self.FRAMES):
            if actor:
                x, _, z = self.enemy(f, actor)
                phase = min(f, 38) + max(0, f - 97) if actor == 1 else min(f, 135)
                stride = 1 + 0.96 * (f - 207) if actor == 2 and f >= 199 else phase + actor * 3
                run(j, size, f, stride, x, z, True)
                if actor == 2 and f >= 126:
                    plant = ramp(f, 126, 137) * (1 - ramp(f, 201, 210))
                    load = pulse(f, 142, 10, 11)
                    block = pulse(f, 152, 9, 9)
                    brace = pulse(f, 160, 11, 16)
                    search = pulse(f, 173, 10, 11)
                    shuffle = pulse(f, 183, 8, 10)
                    glance = ramp(f, 184, 192)
                    pivot = ramp(f, 191, 204)
                    reach = pulse(f, 196, 7, 8)
                    stagger = pulse(f, 201, 5, 8)
                    chase = ramp(f, 201, 209)
                    turn = glance - pivot
                    center = [
                        -0.75 * load + 0.98 * block - 0.72 * search + 1.15 * shuffle,
                        height - 1.8 - 0.84 * load + 0.44 * block - 1.6 * brace + 0.36 * search - shuffle,
                        1.06 * load - 0.6 * brace + 0.56 * shuffle,
                    ]
                    pose(j, size, f, 101190, 91, center, plant, 180)
                    j["root"]["t"][f] = [x, 0, z]
                    j["root"]["r"][f] = kit.yaw(180 + 149 * pivot + 36 * ramp(f, 202, 217))
                    j["waist"]["t"][f][1] += 1.35 * reach - 1.6 * stagger
                    for name, angles in (
                        (
                            "waist",
                            [
                                8 + 6 * load - 9 * brace + 22 * stagger,
                                12 * turn + 9 * block - 6 * search,
                                -9 * reach - 6 * shuffle,
                            ],
                        ),
                        (
                            "chest",
                            [
                                9 + 8 * load - 11 * block - 41 * brace - 26 * reach + 11 * chase,
                                29 * turn - 8 * load + 11 * block - 13 * search + 8 * shuffle,
                                -8 * brace - 23 * reach + 17 * stagger + 7 * load - 9 * block,
                            ],
                        ),
                        (
                            "head",
                            [
                                -13 * load - 6 * block + 17 * brace + 13 * search - 19 * stagger,
                                51 * turn + 18 * pivot - 10 * block - 16 * search + 11 * shuffle,
                                12 * turn + 8 * search,
                            ],
                        ),
                    ):
                        j[name]["r"][f] = kit.blend_rotation(j[name]["r"][f], euler(angles), plant)
                    for sign, side in ((1, "L"), (-1, "R")):
                        flail = reach if sign == 1 else stagger
                        parry = block if sign == 1 else pulse(f, 156, 10, 9)
                        spread = -55 + 63 * brace + 103 * flail + 13 * load + 17 * parry + 18 * shuffle
                        for part, angles in (
                            (
                                1,
                                [
                                    0,
                                    -sign * (61 - 36 * reach - 19 * load - 16 * shuffle),
                                    sign * spread + 17 * search,
                                ],
                            ),
                            (
                                2,
                                [
                                    0,
                                    -sign * (15 + 28 * chase + 11 * load + 17 * search),
                                    sign * (63 * brace + 29 * flail + 23 * parry - 14 * shuffle),
                                ],
                            ),
                        ):
                            track = j[f"arm{part}{side}"]["r"]
                            track[f] = kit.blend_rotation(track[f], euler(angles), plant)
                        step = pulse(f, 195 if sign == 1 else 202, 5, 5)
                        retreat = pulse(f, 154, 4, 5) if sign == 1 else pulse(f, 170, 5, 6)
                        adjust = pulse(f, 181, 5, 4) if sign == 1 else pulse(f, 187, 4, 5)
                        stance = ramp(f, 176 if sign == 1 else 183, 185 if sign == 1 else 192)
                        foot = [
                            sign * (3.5 + 1.8 * stagger) + 1.25 * stance * (1 - pivot),
                            1.8 + 4 * step + 1.65 * retreat + 1.55 * adjust,
                            sign * (1.7 - 5 * pivot) + 1.6 * pulse(f, 160, 8, 14),
                        ]
                        kit.place_foot(j, side, f, foot, plant, kit.yaw(sign * 14))

                continue
            x, _, z = self.runner(f)
            phase = f + 13 if f < 55 else f - 51 if f < 170 else (f - 173) * 1.15 + 5
            run(j, size, f, phase, x, z)
            if 11 <= f < 62:
                stop = ramp(f, 11, 19) * (1 - ramp(f, 52, 62))
                charge = pulse(f, 26, 9, 6)
                lift = pulse(f, 35, 6, 12)
                settle = ramp(f, 43, 53)
                key = 1 + 4 * span(f, 16, 27) + 7 * ramp(f, 27, 35) + 3 * span(f, 35, 50)
                center = [0.52 * lift, height - 0.8 - 0.83 * charge + 0.43 * lift, -0.6 * charge]
                pose(j, size, f, 101190, key, center, stop)
                for name, angles in (
                    ("chest", [8 * charge - 4 * lift, 10 * charge - 7 * lift, 3 * lift]),
                    ("head", [-11 * lift, -8 * charge + 16 * settle, -8 * charge]),
                    ("arm1L", [4 * lift, -9 * settle, -8 * charge - 14 * settle]),
                    ("arm3L", [8 * charge, 43 * charge - 28 * lift, -27 * pulse(f, 34, 3, 6)]),
                ):
                    joint = j[name]["r"]
                    joint[f] = mul3(joint[f], euler(scale3(angles, stop)))
                j["root"]["t"][f] = [x, 0, z]
                for side, sign in (("L", 1), ("R", -1)):
                    kit.place_foot(j, side, f, [sign * 2.5, 1.8, sign * 1.5], stop, kit.yaw(sign * 11))
            if 101 <= f < 178:
                weight = ramp(f, 101, 112) * (1 - ramp(f, 167, 178))
                ground_kick(j, size, f, 112, self.hit, self.release, weight, pass_ball=True)
                if 127 <= f < 132:
                    for name, joint in j.items():
                        if name.startswith("arm") or name in ("waist", "chest", "head"):
                            joint["r"][f] = kit.blend_rotation(joint["r"][126], joint["r"][f], span(f, 129, 132))
                whip = pulse(f, 130, 15, 2)
                follow = pulse(f, 139, 6, 14)
                j["chest"]["r"][f] = mul3(j["chest"]["r"][f], euler([10 * whip, 21 * whip - 26 * follow, -9 * whip]))
                if 117 <= f < 132:
                    kit.place_foot(j, "R", f, [-5.5, 6.5, -8], whip, euler([54, 0, 0]))
                if 136 < f < 155:
                    ankle = kit.world_point(j, ["leg3R", "leg2R", "leg1R", "waist"], f)
                    lift = pulse(f, 141, 5, 14)
                    knee_height = height * 0.64
                    target = lerp3(ankle, [-1.7, knee_height, 8.2], lift)
                    angle = -28 * kit.ease_out(span(f, 136, 148)) - 12 * lift
                    kit.place_foot(j, "R", f, target, 1, euler([angle, 5, 0]))
                if 148 < f < 177:
                    settle = ramp(f, 148, 161) * (1 - ramp(f, 166, 177))
                    push = pulse(f, 169, 9, 8)
                    j["waist"]["t"][f][1] -= 1.04 * push
                    j["chest"]["r"][f] = mul3(j["chest"]["r"][f], euler([13 * settle + 10 * push, -13 * push, 0]))
                    j["head"]["r"][f] = mul3(j["head"]["r"][f], euler([-8 * settle, -14 * push, 0]))
                    ankle = kit.world_point(j, ["leg3R", "leg2R", "leg1R", "waist"], f)
                    recovery = ramp(f, 148, 161) * (1 - ramp(f, 172, 177))
                    target = lerp3(ankle, [-2.6, 1.8, 3.4], recovery)
                    tilt = euler([-28 * (1 - settle), 5 - 14 * settle, 0])
                    kit.place_foot(j, "R", f, target, 1 - ramp(f, 172, 177), tilt)
                    kit.place_foot(j, "L", f, [2.7, 1.8, 0], settle, kit.yaw(13))
                j["root"]["t"][f] = [x, 0, z]
            bearing = self.bearing(f)
            j["root"]["r"][f] = kit.yaw(bearing)
            j["chest"]["r"][f] = mul3(j["chest"]["r"][f], euler([0, 0, -bearing * 0.28]))
            j["head"]["r"][f] = mul3(j["head"]["r"][f], kit.yaw(-bearing * 0.58))
        if not actor:
            swing_arm(j, 11, 19)
            swing_arm(j, 52, 62)
            blend_transition(j, "leg", 129, 132)
            blend_transition(j, "leg", 146, 154)
            blend_transition(j, "leg", 168, 177)
        return j

    def flight(self, f):
        return 0.92 * span(f, self.release, 145) + 0.08 * ramp(f, 145, 155)

    def ball(self, f):
        if f < 55:
            return lerp3(self.dribble(f, f + 13), [-1.8, 2, 8.5], ramp(f, 10, 20))
        if f < 114:
            return lerp3(
                lerp3([-1.8, 2, 8.5], self.dribble(f, f - 51), ramp(f, 55, 61)),
                [-1.8, 2, 114.5],
                ramp(f, 102, 112),
            )
        if f <= self.vanish:
            progress = self.flight(f)
            return lerp3([-1.8, 2, 114.5], [0, 14, 140], progress)
        if f < self.return_ball - 1:
            return [0, -320, 0]
        return self.dribble(f, (f - 173) * 1.15 + 5)

    def ball_rotation(self, f):
        if f <= self.release:
            return super().ball_rotation(f)
        if f <= self.vanish:
            return euler([390 * self.flight(f), 0, 0])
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
            pan = ramp(f, 24, 37)
            eye = [-25 + 5 * u, 14 - 4 * pan + 9 * u, 29 - 5 * pan + 5 * ramp(f, 39, 55)]
            focus = [1.4, 15.4 + 3.2 * pan, 1 + 2 * pan]
            quake, aim = shake_dual(f, 35, 1.28, decay=2.5)
            return add3(eye, quake), add3(focus, aim)
        if f < 93:
            u = span(f, 55, 93)
            crane = pulse(f, 76, 21, 22)
            return [-63 + 4 * u, 17 + 23 * crane, 56 - 27 * u], [-1 - 4 * crane, 11, 16 + 45 * u]
        if f < 114:
            u = span(f, 93, 114)
            return [36 - 13 * u, 9 - 4 * u, z + 39 - 6 * u], [x, 11 - 2 * u, z + 8]
        if f < 142:
            u = span(f, 114, 142)
            quake, aim = shake_dual(f, 132, 1.5)
            eye = [20 + 13 * u, 11 + 10 * u, 67 - 3 * u]
            focus = [0, 11, 118 + 8 * ramp(f, 132, 142)]
            return add3(eye, quake), add3(focus, aim)
        if f < 177:
            u = span(f, 142, 177)
            quake, aim = shake_dual(f, 158, 1.6)
            eye = [-21 + 12 * u, 14 + 3 * u, 110 + 7 * u]
            return add3(eye, quake), add3([0, 14, 140 + 5 * ramp(f, 158, 176)], aim)
        if f < 210:
            u = span(f, 177, 210)
            return [-67 + 4 * u, 16 + 12 * pulse(f, 191, 15, 17), 167 - 31 * u], [-4, 10, 130 + 32 * u]
        u = span(f, 210, 243)
        return [-17 - 18 * u, 4 + 10 * u, z + 30 + 15 * u], [x, 4 + 7 * u, z + 8]

    def roll(self, f):
        return (
            -12 * pulse(f, 35, 11, 18)
            + 7 * pulse(f, 56, 3, 22)
            - 11 * pulse(f, 137, 21, 4)
            + 8 * pulse(f, 158, 5, 12)
        )

    def art(self):
        original = kit.DATA / "effect3d/eff/eff10119001.pac"
        clips = [(1, 5), (6, 20), (21, 39), (40, 64)]
        table = author.build_ctb(
            [
                (n + "_ef", start, end, ceil((end - start) * 2048 / (b - a)) / 4096)
                for (n, a, b), (start, end) in zip(self.CUTS[:4], clips, strict=True)
            ]
        )
        tracks = motion.decode((original / "03.nsbca").read_bytes())["anims"][0]["joints"]
        tracks[7]["r"] = [kit.IDENTITY] * 93
        for f in range(1, 65):
            for index in range(1, len(tracks)):
                if index != 7 and tracks[index]["s"]:
                    tracks[index]["s"][f] = [0, 0, 0]
            tracks[7]["s"][f] = scale3(tracks[7]["s"][f], 1.85 * ramp(f, 21, 24))
            frame = round(55 + (f - 21) * 37 / 18)
            eye, target = self.camera(max(55, min(92, frame)))
            axis = kit.unit(sub3(target, eye))
            tracks[7]["t"][f] = add3(eye, scale3(axis, 20))
            tracks[7]["r"][f] = billboard(target, eye)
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
        caster = self.player(0, 0)
        ripple = [fx.part(f"wave{i}", "wash", clock_wave()) for i in range(2)]
        for f in fx.keys:
            eye, target = self.camera(f)
            hand = kit.world_point(caster, ["arm3L", "arm2L", "arm1L", "chest", "waist", "root"], f, [1.25, 0, 0])
            p = [2, 13, 31]
            rot = billboard(p, eye)
            a = ramp(f, 55, 58) * (1 - ramp(f, 84, 93))
            dark = ramp(f, 30, 36) * (1 - ramp(f, 91, 102))
            axis = kit.unit(kit.sub3(target, eye))
            background = add3(eye, kit.scale3(axis, 12))
            shade.show(f, background, billboard(target, eye), 30, (19 - 4 * ramp(f, 55, 61)) * dark)
            for i, wave in enumerate(ripple):
                start = 35 + 13 * i
                u = span(f, start, start + 26)
                radius = 3 + 57 * u
                wave.show(f, [0, 0.8 + 0.2 * i, 2], kit.IDENTITY, radius, 26 * min(1, 8 * u) * (1 - u * u))
            if f < 55:
                a = ramp(f, 21, 27) * (1 - ramp(f, 47, 54))
                rot = billboard(hand, eye)
                center = add3(add3(hand, scale3(rot[6:9], 2.6)), scale3(rot[:3], 2.3))
                r = (2.1 + 1.35 * ramp(f, 27, 36) + 0.7 * pulse(f, 35, 2, 5)) * a
                sweep = 20 + 340 * ramp(f, 21, 35) + 20 * pulse(f, 36, 1, 3)
            else:
                center = sub3(p, kit.scale3(rot[6:9], 6))
                r = 13 * kit.ease_out(span(f, 55, 61)) * (1 - ramp(f, 84, 93))
                sweep = 292 * span(f, 55, 61) + 95 * ramp(f, 84, 93)
            face.show(f, center, rot, r, 26 * a)
            halo.show(f, center, rot, 1.13 * r, 28 * a)
            if f >= 55:
                gold.show(f, sub3(center, rot[6:9]), rot, r * 1.7, 22 * a)
            for i, tr in enumerate(hands):
                turn = mul3(euler([0, 0, -sweep if i else 37 - sweep / 12]), rot)
                tr.show(f, add3(center, kit.scale3(rot[6:9], 0.35 + 0.2 * i)), turn, r * (1 if i else 0.72), 31 * a)
            light.show(
                f, add3(center, scale3(rot[6:9], 1.1)), rot, 8, 23 * max(pulse(f, 35, 2, 5), pulse(f, 96, 3, 5))
            )
        fx.save(watch_texture)
        fx = Effect(self, 2, "delay")
        orb = fx.part("blink", "gold_blaze")
        rim = fx.part("clock", "dial")
        ring = fx.part("ring", "gold_pulse")
        sparks = fx.part("spark", "gold_point", zeal.spray(15, 16, True))
        hands = [fx.part(f"skip{i}", "wash", needle()) for i in range(2)]
        for f in fx.keys:
            eye, _ = self.camera(f)
            t = min((self.hit, self.vanish, self.return_ball), key=lambda v: abs(f - v))
            u = span(f, t - 2, t + 15)
            p = self.ball(t)
            a = pulse(f, t, 5, 14)
            rot = billboard(p, eye)
            if f >= 210:
                p = self.ball(max(f, self.return_ball))
                rot = billboard(p, eye)
            if 142 <= f < 177 or f >= 210:
                phase = span(f, t - 11, t + 14)
                fade = ramp(f, t - (10 if f < 177 else 6), t - 2) * (1 - ramp(f, t + 4, t + 12))
                r = (5.6 if f < 177 else 3.5) * fade
                center = sub3(p, kit.scale3(rot[6:9], 1.5))
                if f >= 210:
                    center[1] = max(3.7, p[1])
                rim.show(f, center, rot, r, 29 * fade)
                for i, tr in enumerate(hands):
                    turn = mul3(euler([0, 0, (-330 * phase if i else 68 - 44 * phase)]), rot)
                    tr.show(
                        f,
                        add3(center, kit.scale3(rot[6:9], 0.35 + 0.2 * i)),
                        turn,
                        r * (1 if i else 0.72),
                        30 * fade,
                    )
            orb.show(f, p, rot, 10 * a, 29 * pulse(f, t, 2, 6))
            stage = t == self.vanish
            tilt = rot if stage else euler([-90, 0, 0])
            origin = p if stage else [p[0], 0.62, p[2]]
            ring.show(f, origin, tilt, 14 * u, 24 * a)
            sparks.show(f, p, rot, 10 * u, 25 * pulse(f, t, 2, 8))
        fx.save(watch_texture)
