"""Joint-driven steel links, ochre anchors and the gold chain around the clap."""

from math import cos, dist, sin, tau

import hissatsu_kit as kit
from chainmail import (
    CINCH,
    CLAP,
    END,
    FALL,
    LEFT,
    OPEN_HANDS,
    PLANT,
    RIGHT,
    Chainmail,
    attacker,
    defender,
)
from field_shots import shadow_texture, texture
from hissatsu_kit import add3, billboard, lerp3, pulse, world_point
from nitro.author import euler, mul3
from zeal_beyond import ramp
from zeal_beyond_art import Effect

STEEL = (
    (0.12, 0.10, 0.18),
    (0.29, 0.32, 0.46),
    (0.66, 0.77, 0.87),
    (0.99, 1, 1),
    (0.34, 0.42, 0.61),
    (0.15, 0.16, 0.28),
    (0.96, 0.83, 0.54),
    (0.52, 0.41, 0.28),
)
BRONZE = (
    (0.19, 0.08, 0.04),
    (0.57, 0.25, 0.08),
    (0.97, 0.62, 0.17),
    (1, 0.96, 0.66),
    (0.87, 0.45, 0.08),
    (0.29, 0.12, 0.04),
    (1, 0.79, 0.33),
    (0.58, 0.37, 0.21),
)
UV = ((0, 1), (1, 1), (1, 0), (0, 0))


def link(mesh, center, turn, rx, ry, band, palette, bevel=True):
    def point(i, rim, depth):
        a = i * tau / 8
        local = [(rx - rim) * cos(a), (ry - rim) * sin(a), depth]
        return add3(center, kit.apply3(local, turn))

    ridge = band * (0.48 if bevel else 1)
    depth = band * (0.5 if bevel else 0.2)
    edges = (0, band) if bevel else (0,)
    for i, tone in enumerate(palette):
        for front in edges:
            pos = [
                point(i, front, 0),
                point(i + 1, front, 0),
                point(i + 1, ridge, depth),
                point(i, ridge, depth),
            ]
            rim = palette[0] if front == 0 else palette[1]
            glint = palette[(i + 1) % 8]
            mesh.append(list(zip(pos, UV, [rim, rim, glint, tone], strict=True)))


def cable(count, offset):
    mesh = []
    for i in range(count):
        link(
            mesh,
            [0, i * 2.15, 0],
            kit.yaw(-42 if (i + offset) % 2 else 19),
            1.28,
            1.82,
            0.76,
            STEEL,
            bevel=i == 1 and count >= 3,
        )
    return mesh


def ring(radius):
    mesh = []
    link(mesh, [0, 0, 0], euler([90, 0, 0]), radius, radius, 0.84, BRONZE, bevel=radius > 3)
    return mesh


def mount(j, f, side, part):
    if part == "boot":
        return world_point(j, ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"], f, [0, 1.48, 0])
    if part == "belt":
        return world_point(j, ["waist", "root"], f, [0, 0.65, 0])
    return world_point(j, ["chest", "waist", "root"], f, [3.2 if side == "L" else -3.2, 1.85, 0])


def shackle(effect, rig, side, anchor):
    tether = effect.part("tether" + side, "wash", cable(4, 0), opaque=True)
    socket = effect.part("pin" + side, "wash", ring(2.35), opaque=True)
    cuff = effect.part("cuff" + side, "wash", ring(2.15), opaque=True)
    for f in effect.keys:
        if f < PLANT - (3 if side == "L" else 0):
            continue
        ankle = mount(rig, f, side, "boot")
        eye = effect.move.camera(f)[0]
        center = lerp3(anchor, ankle, 1 / 8)
        tether.show(f, center, kit.ribbon(anchor, ankle, eye), [1, dist(anchor, ankle) / (4 * 2.15), 1])
        socket.show(f, anchor)
        cuff.show(f, ankle)


def chain_point(anchor, stop, side, t, f, snap, slack):
    unload = ramp(f, FALL, FALL + 5)
    p = lerp3(anchor, stop, t)
    bow = 4 * t * (1 - t)
    wave = pulse(snap, 3 - 2 * t, 2, 6)
    settle = pulse(f, FALL + 2 + 6 * t, 4, 5)
    p[1] = max(0.54, p[1] + bow * (1.9 * wave - slack - unload * 2.4 + 3.6 * settle))
    p[0] += bow * (0.6 * slack + 1.2 * wave + 1.3 * unload) * (1 if side == "L" else -1)
    return p


def chain(effect, rig, side, part, anchor, begin, end, count):
    label = part + side
    sections = []
    for i in range(3):
        start, stop = i * count // 3, (i + 1) * count // 3
        segment = effect.part(label + str(i), "wash", cable(stop - start, start), opaque=True)
        sections.append((segment, start, stop))
    socket = effect.part(label + "pin", "wash", ring(2.9), opaque=True)
    flash = effect.part(label + "glint", "gold_blaze")
    for f in range(begin, END):
        pos = mount(rig, f, side, part)
        u = kit.span(f, begin - 1, end)
        eye = effect.move.camera(f)[0]
        stop = lerp3(anchor, pos, u)
        stop[1] += 5.6 * sin(u * tau * 0.5)
        slack = 4.7 * (1 - ramp(f, end - 5, end))
        snap = f - end
        for segment, start, finish in sections:
            a = chain_point(anchor, stop, side, start / count, f, snap, slack)
            b = chain_point(anchor, stop, side, finish / count, f, snap, slack)
            direction = kit.sub3(b, a)
            if dist(a, b) < 0.05:
                continue
            center = add3(a, kit.scale3(direction, 0.5 / (finish - start)))
            turn = kit.ribbon(a, b, eye)
            segment.show(f, center, turn, [1, dist(a, b) / (2.15 * (finish - start)), 1])
        socket.show(f, anchor, sc=0.8 + 0.2 * u)
        if f <= end + 6:
            flash.show(
                f, stop, billboard(stop, eye, f * 17), 2 + 2.8 * pulse(f, end, 4, 5), 23 * (1 - ramp(f, end, end + 6))
            )


def restraints(move):
    rig = defender(0)
    legs = Effect(move, 2, "shackles")
    arms = Effect(move, 3, "fetters")
    waist = Effect(move, 4, "cinch")
    for side, s in (("L", -1), ("R", 1)):
        shackle(legs, rig, side, [7.25 * s, 0.4, 5 - 6.5 * s])
        start = (LEFT if side == "L" else RIGHT) - 10
        chain(arms, rig, side, "arm", [s * 18, 0.3, -5], start, start + 10, 9)
    chain(waist, rig, "R", "belt", [10, 0.35, -14], CINCH - 12, CINCH - 2, 10)
    chain(waist, rig, "L", "belt", [-10, 0.35, -14], CINCH - 10, CINCH, 10)
    belt = waist.part("belt", "wash", ring(3.85), opaque=True)
    for f in range(CINCH - 4, END):
        torso = mul3(rig["chest"]["r"][f], rig["waist"]["r"][f])
        belt.show(
            f, mount(rig, f, "L", "belt"), mul3(torso, rig["root"]["r"][f]), 1.35 - 0.35 * ramp(f, CINCH - 4, CINCH + 2)
        )
    for i in range(5):
        dust = waist.part(f"dust{i}", "dust")
        for f in range(FALL - 2 + i, END):
            u = kit.span(f, FALL - 2 + i, FALL + 17 + i)
            p = [(i - 2) * (1 + 5 * kit.ease_out(u)), 1 + 3 * u, -5 + sin(i * 7) * 5 * u]
            dust.show(f, p, billboard(p, move.camera(f)[0], i * 79 + 45 * u), 3 + 10 * u, 31 * (1 - u))
    for i, part in enumerate(waist.parts):
        part["polyId"] = 48 + i
    legs.save(texture, timing)
    arms.save(texture, timing)
    waist.save(lambda name: shadow_texture(name) if name == "dust" else texture(name), timing)


def timing(clips, speed):
    return kit.clip_table(clips, speed * 2 / Chainmail.frame_ticks)


def clap_chain():
    mesh = []
    count = 14
    gold = ((1, 0.59, 0.08), (1, 1, 0.76), (1, 0.85, 0.26), (1, 0.96, 0.58)) * 2
    for i in range(count):
        angle = tau * i / count
        turn = mul3(kit.yaw(-49 if i % 2 else 17), euler([0, 0, i * 360 / count]))
        link(mesh, [4.8 * cos(angle), 4.8 * sin(angle), 0], turn, 0.92, 1.39, 0.43, gold)
    return mesh


def touches(move):
    effect = Effect(move, 1, "clap")
    echo = effect.part("chain", "wash", clap_chain())
    hero = attacker(0)
    hands = world_point(hero, ["arm3L", "arm2L", "arm1L", "chest", "waist", "root"], CLAP)
    for f in range(CLAP, OPEN_HANDS + 5):
        eye = move.camera(f)[0]
        pos = lerp3([0, hands[1] + 0.65, hands[2]], eye, 0.09)
        u = kit.span(f, CLAP + 1, OPEN_HANDS + 4)
        strength = ramp(f, CLAP, CLAP + 2) * (1 - ramp(f, OPEN_HANDS, OPEN_HANDS + 4))
        echo.show(f, pos, billboard(pos, eye, 12 * u), 0.48 + 0.33 * kit.ease_out(u), 23 * strength)
    effect.save(texture, timing)


def build(move):
    touches(move)
    restraints(move)
