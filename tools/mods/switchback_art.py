"""The passing loop, distant signal and twin hot rails of Switchback."""

from math import cos, dist, sin, tau

import hissatsu_kit as kit
from field_shots import shadow_texture, texture
from hissatsu_kit import add3, billboard, lerp3, pulse, scale3, span, sub3
from nitro.author import euler, mul3
from switchback import CHASE, CLEAR, END, HIT, PLANT, RELEASE, line
from zeal_beyond import ramp
from zeal_beyond_art import Effect

INK = (0.11, 0.09, 0.18)
BRASS = (0.95, 0.52, 0.12)
IVORY = (1, 0.98, 0.79)
RED = (1, 0.09, 0.04)
UV = ((0, 1), (1, 1), (1, 0), (0, 0))


def quad(points, colors):
    return list(zip(points, UV, colors, strict=True))


def track(start, end, branch, ballast=False):
    mesh = []
    for z in range(start, end, 6):

        def point(x, y, dz, z=z):
            return [x + (line(z + dz) if branch else -2), y, z + dz]

        height = 0.24 if branch else 0.09
        if ballast:
            for side in (-1, 1):
                width = 10.4 + 0.95 * sin(z * 2.18 + side)
                slope = 0.26 + 0.15 * cos(z * 0.63)
                mesh.append(
                    quad(
                        [
                            point(x * side, height - 0.04, dz)
                            for x, dz in ((3.4, 0), (width, 0), (width + slope, 6), (3.4, 6))
                        ],
                        [(0.56, 0.48, 0.51), (0.94, 0.84, 0.79), (0.82, 0.68, 0.66), (0.55, 0.48, 0.5)],
                    )
                )
            continue
        mesh.append(
            quad(
                [point(x, height, t) for x, t in ((-9, 0), (9, 0), (9, 2), (-9, 2))],
                [INK, INK, (0.58, 0.32, 0.21), (0.72, 0.45, 0.22)],
            )
        )
        for side in (-6, 6):
            strips = (
                ((-0.91, 0, INK, BRASS), (0, 0.68, IVORY, BRASS))
                if branch
                else ((-0.91, 0, INK, (0.35, 0.31, 0.42)), (0, 0.68, (0.95, 0.92, 0.99), (0.31, 0.4, 0.54)))
            )
            for left, right, a, b in strips:
                mesh.append(
                    quad(
                        [point(side + x, height + 0.08, t) for x, t in ((left, 0), (right, 0), (right, 6), (left, 6))],
                        [a, b, b, a],
                    )
                )
    return mesh


def rails(move):
    effect = Effect(move, 1, "siding")
    for ballast in (False, True):
        material = "shale" if ballast else "wash"
        old = effect.part("down" + material, material, track(-18, 162, False, ballast), opaque=True)
        for f in range(CHASE):
            old.show(f, [0, 0, 0], alpha=31 * ramp(f, 0, 9) * (1 - ramp(f, 119, 132)))
        for i in range(5):
            mesh = track(6 + 48 * i, 54 + 48 * i, True, ballast)
            shiny = effect.part(f"up{i}" + material, material, mesh, opaque=True)
            first = CLEAR + i * 10
            for f in range(first, 156):
                rise = ramp(f, first, first + 5)
                shiny.show(f, [0, 0, 0], alpha=31 * rise * (1 - ramp(f, 143, 155)))
    effect.save(lambda name: shadow_texture(name) if name == "shale" else texture(name))


def panel(mesh, x, y, z, width, height, a, b):
    mesh.append(quad([(x, y, z), (x + width, y, z), (x + width, y + height, z), (x, y + height, z)], [a, a, b, b]))


def disc(mesh, x, y, z, radius, base, shine):
    def point(i):
        return (x + radius * cos(tau * i / 16), y + radius * sin(tau * i / 16), z)

    for i in range(0, 16, 2):
        mesh.append(quad([(x, y, z), point(i), point(i + 1), point(i + 2)], [shine, base, base, base]))


def signal(move):
    effect = Effect(move, 2, "semaphore")
    post, paddle = [], []
    panel(post, -1.1, -19, 0, 2.2, 22, INK, (0.45, 0.48, 0.62))
    panel(post, -0.9, -19, 0.1, 0.47, 21, BRASS, IVORY)
    for y in (-17, -13, -9, -5):
        panel(post, -1.12, y, 0.2, 2.24, 1.9, (0.55, 0.26, 0.03), (1, 0.85, 0.19))
    panel(post, -2, -19, 0.35, 4, 3, INK, (0.44, 0.42, 0.52))
    panel(paddle, 0, -2.5, 0.5, 15, 5, INK, INK)
    panel(paddle, 0, -2.1, 0.55, 14.6, 4.2, (0.62, 0.02, 0.12), RED)
    panel(paddle, 0, 1.4, 0.6, 14.6, 0.48, (1, 0.29, 0.12), IVORY)
    panel(paddle, 9.7, -2.1, 0.65, 2.7, 4.2, (0.75, 0.7, 0.62), IVORY)
    disc(post, 0, 0, 0.8, 3.7, INK, (0.6, 0.57, 0.69))
    disc(post, 0, 0, 0.9, 2.9, BRASS, IVORY)
    disc(post, 0, 0, 1, 2.58, INK, INK)
    mast = effect.part("mast", "wash", post, opaque=True)
    blade = effect.part("blade", "wash", paddle, opaque=True)
    center = [7, 18, 16]
    turn = kit.yaw(-113)
    for f in effect.keys:
        mast.show(f, center, turn)
        angle = -53 * ramp(f, CLEAR - 3, CLEAR + 1) + 7 * ramp(f, CLEAR + 1, CLEAR + 4)
        blade.show(f, center, mul3(euler([0, 0, angle]), turn))
    for i, color in enumerate((RED, (0.08, 1, 0.65))):
        lens = []
        disc(lens, 0, 0, 1.1, 2.32, color, IVORY)
        disc(lens, -0.6, 0.8, 1.2, 0.71, IVORY, (1, 1, 1))
        lamp = effect.part(f"lamp{i}", "wash", lens, opaque=True)
        for f in effect.keys:
            if (f >= CLEAR) == bool(i):
                lamp.show(f, center, turn)
    flash = effect.part("click", "gold_blaze")
    for f in range(CLEAR - 1, CLEAR + 8):
        pos = add3(center, kit.apply3([0, 0, 1.6], turn))
        flash.show(f, pos, billboard(pos, move.camera(f)[0], f * 9), 12, 30 * pulse(f, CLEAR, 1, 8))
    effect.save(texture)


def flight(move):
    effect = Effect(move, 3, "express")
    flare = effect.part("coupler", "gold_blaze")
    shock = effect.part("shock", "gold_pulse")
    glow = effect.part("lamp", "gold_glow")
    rim = effect.part("rim", "gold_pulse")
    for f in range(HIT, END):
        b, eye = move.ball(f), move.camera(f)[0]
        if f < RELEASE + 5:
            u = span(f, HIT, RELEASE + 5)
            pos = lerp3(b, eye, 0.085)
            flare.show(f, pos, billboard(pos, eye, 88 * u), 11 + 10 * u, 30 * (1 - u))
            shock.show(f, b, kit.IDENTITY, 3 + 17 * u, 30 * (1 - u))
        size = 1 + 0.09 * sin(1.6 * f)
        glow.show(f, b, billboard(b, eye), 7 * size, 28)
        rim.show(f, b, billboard(b, eye, 19 * f), 3.58 * size, 28)
    for i in range(3):
        jet = effect.part(f"cinder{i}", "gold_jet")
        for f in range(RELEASE + 1, END):
            head = move.ball(max(RELEASE, f - i * 2))
            tail = move.ball(max(RELEASE, f - (i + 1) * 2))
            if dist(head, tail) < 0.1:
                continue
            middle = lerp3(head, tail, 0.5)
            jet.show(
                f, middle, kit.ribbon(tail, head, move.camera(f)[0]), [5.4 - i, dist(head, tail) * 0.86, 1], 30 - i * 6
            )
    for side in (-1, 1):
        rail = effect.part("left" if side == 1 else "right", "gold_flow")
        for f in range(RELEASE + 1, END):
            offset = [side * 1.6, -0.65, 0]
            head = add3(move.ball(f), offset)
            tail = add3(move.ball(max(RELEASE, f - 4)), scale3(offset, 3.1))
            rail.show(
                f, lerp3(head, tail, 0.5), kit.ribbon(tail, head, move.camera(f)[0]), [1.65, dist(head, tail) * 0.55, 1]
            )
    effect.save(texture)


def sparks(move):
    effect = Effect(move, 4, "brake")
    for i in range(5):
        dust = effect.part(f"grit{i}", "dust")
        for f in range(PLANT + i, PLANT + 24 + i):
            u = span(f, PLANT + i, PLANT + 23 + i)
            pos = [2 + u * (i - 1) * 3, 1 + 4 * u, 1 + (5 + i * 3) * kit.ease_out(u)]
            dust.show(f, pos, billboard(pos, move.camera(f)[0], 93 * i + 50 * u), 2 + 6 * u, 24 * (1 - u))
    for side in (-1, 1):
        for i in range(3):
            steam = effect.part(f"steam{side + 1}{i}", "dust")
            for f in range(HIT + i * 3, HIT + 21 + i * 3):
                u = span(f, HIT + i * 3, HIT + i * 3 + 20)
                pos = [side * (3 + 5 * u) + 1, 1.4 + 7 * u, 1 - (1 + i * 0.27) * 13 * kit.ease_out(u)]
                steam.show(f, pos, billboard(pos, move.camera(f)[0], side * (42 * i + 72 * u)), 2 + 5 * u, 27 * (1 - u))
    for i in range(7):
        streak = effect.part(f"spark{i}", "gold_point")
        for f in range(END):
            braking = PLANT <= f < CLEAR
            if not braking and f < HIT:
                continue
            t = f - (PLANT if braking else HIT)
            age = (t + i * 3) % 11
            origin = [2, 0.3, 1] if braking else move.ball(max(HIT, f - age))
            if f > RELEASE + 6:
                origin = add3(origin, [(-1) ** i * 2, -0.8, 0])
            delta = [(-1) ** i * (i + 1) * 0.27, 0.55 + i * 0.37, 1.6 if braking else -1.8]
            pos = add3(origin, scale3(delta, age))
            pos[1] -= age * age * 0.12
            if pos[1] <= 0:
                continue
            eye = move.camera(f)[0]
            heading = sub3(add3(pos, delta), [0, 0.24 * age, 0])
            streak.show(f, pos, kit.ribbon(pos, heading, eye), [0.54, 2.2 + 0.27 * age, 1], 30 - age * 2)
    effect.save(lambda name: shadow_texture(name) if name == "dust" else texture(name))


def build(move):
    rails(move)
    signal(move)
    flight(move)
    sparks(move)
