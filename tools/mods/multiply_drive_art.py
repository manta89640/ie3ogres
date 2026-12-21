"""Luminous brushwork, multiplication signs and the flight diagram for Multiply Drive."""

from math import cos, sin, pi, exp, hypot, atan2

import hissatsu_kit as kit
from hissatsu_kit import add3, apply3, ease_out, pulse, scale3, smooth, span, sub3, unit
from kaen_ippitsu import Track
from kaen_ippitsu_art import billboard_quad
from effects import nsbma
from nitro import author, effectmodel

PEARL = [(24, 47, 114), (35, 89, 164), (32, 154, 205), (85, 221, 241),
         (156, 251, 255), (213, 255, 255), (250, 255, 244), (255, 255, 255)]
WHITE = (1, 1, 1)
ACTIVE = {1: range(8), 2: (3, 4), 3: (5, 6, 7)}


def paint(name, width, height, brush):
    indices, alphas = [], []
    for y in range(height):
        for x in range(width):
            value = sum(brush((x + dx) * 2 / width - 1, (y + dy) * 2 / height - 1)
                        for dx in (0.25, 0.75) for dy in (0.25, 0.75)) / 4
            indices.append(round(7 * kit.clamp01(value)))
            alphas.append(round(31 * kit.clamp01(value * 1.95)))
    return effectmodel.texture(name, width, height, indices, alphas, PEARL)


def brush(x, y):
    r, a = hypot(x, y), atan2(y, x)
    sweep = a * 3 + 5 * r + 0.12 * sin(7 * a + r * 9)
    ridge = r - 0.68 - 0.04 * sin(sweep) - 0.05 * cos(2 * a)
    bristle = 0.006 * sin(42 * a + 190 * r) + 0.012 * sin(17 * a + 50 * r)
    wet = (1 + sin(sweep)) / 2
    core = exp(-((ridge + bristle) / (0.017 + 0.085 * wet)) ** 2)
    edge = max(0, cos(sweep)) * exp(-((ridge + 0.11 - bristle) / 0.024) ** 2)
    return core + edge + 0.35 * exp(-(ridge / 0.14) ** 2)


def burst(x, y):
    r, a = hypot(x, y), atan2(y, x)
    rays = (0.5 + 0.5 * sin(a * 14 + 1.9 * sin(9 * a))) ** 7
    length = 0.18 + 0.72 * rays * (0.75 + 0.24 * cos(5 * a))
    flare = min(abs(x), abs(y)) * (1 + 5 * r)
    return (exp(-3.1 * (r / length) ** 2) * 1.9 + 0.54 * exp(-7 * r * r)
            + exp(-((flare / 0.085) ** 2)) * (1.3 - 1.3 * r))


def ink(x, y):
    d = max(abs(x) * 0.92, abs(y))
    return 1.12 * exp(-((d / 0.72) ** 6)) + 0.23 * exp(-((d / 0.9) ** 4))


def ribbon(x, y):
    v = y + 0.06 * sin(6 * x) + 0.022 * cos(14 * x + 34 * y)
    return (1.18 * exp(-((v / 0.32) ** 2)) + 0.29 * exp(-((v / 0.62) ** 2))
            + 0.32 * exp(-(((v + 0.49) / 0.055) ** 2))) * (1 - abs(x) ** 2)


def halo(x, y):
    r = hypot(x, y)
    return 1.05 * exp(-6.5 * r * r) + 0.26 * exp(-((r - 0.47) / 0.1) ** 2)


BRUSHES = {"ink": (16, 16, ink), "swirl": (64, 64, brush), "burst": (64, 64, burst),
           "halo": (32, 32, halo), "ribbon": (64, 16, ribbon)}


def line(a, b, w, end=None):
    x, y = unit([a[1] - b[1], b[0] - a[0], 0])[:2]
    return [((p[0] + x * k, p[1] + y * k, 0), uv, WHITE)
            for p, k, uv in ((a, w, (0, 0)), (a, -w, (0, 1)), (b, -(end or w), (1, 1)), (b, end or w, (1, 0)))]


def strokes(points, width):
    return [line(a, b, width) for a, b in zip(points, points[1:])]


def arc(x, y, rx, ry, start, end, width, steps=12):
    return strokes([(x + rx * cos(start + (end - start) * i / steps),
                     y + ry * sin(start + (end - start) * i / steps)) for i in range(steps + 1)], width)


SYMBOLS = "12348×=+xyθπvr−m"


def symbols():
    def oval(rx, ry, cy):
        return [(rx * cos(i * pi / 10), cy + ry * sin(i * pi / 10)) for i in range(21)]

    paths = {
        "1": [[(-5, 5), (1, 10), (1, -10)], [(-5, -10), (6, -10)]],
        "2": [[(-7, 5), (-6, 8), (-3, 10), (2, 10), (5, 8), (6, 5), (5, 2), (-7, -10), (7, -10)]],
        "3": [[(-7, 7), (-4, 10), (2, 10), (5, 8), (6, 5), (4, 2), (-1, 0),
               (4, -1), (6, -4), (5, -8), (2, -10), (-4, -10), (-7, -7)]],
        "4": [[(4, -10), (4, 10), (-8, -4), (8, -4)]],
        "8": [oval(5.7, 4.8, 5.2), oval(6.6, 5.2, -4.8)],
        "×": [[(-7, -7), (7, 7)], [(-7, 7), (7, -7)]],
        "=": [[(-8, 4), (8, 4)], [(-8, -4), (8, -4)]],
        "+": [[(-7, 0), (7, 0)], [(0, 7), (0, -7)]],
        "−": [[(-8, 0), (8, 0)]],
        "x": [[(-8, 4), (-6, 6), (-3, 5), (3, -7), (6, -8), (8, -6)], [(-7, -8), (7, 6)]],
        "y": [[(-6, 6), (-6, -3), (-4, -5), (0, -5), (6, 3)], [(6, 6), (5, -6), (2, -11), (-4, -11), (-6, -9)]],
        "θ": [oval(6, 10, 0), [(-6, 0), (6, 0)]],
        "π": [[(-9, 2), (-6, 5), (8, 5)], [(-4, 5), (-5, -6), (-7, -9)], [(4, 5), (4, -8), (7, -8)]],
        "v": [[(-8, 6), (-5, 5), (-2, -8), (1, -8), (7, 4), (6, 6)]],
        "r": [[(-7, 5), (-5, 6), (-4, 5), (-5, -8)], [(-4, 1), (2, 6), (6, 5)]],
        "m": [[(-9, -7), (-9, 6), (-9, 1), (-4, 6), (-1, 5), (-1, -7)],
              [(-1, 1), (5, 6), (8, 4), (8, -7)]],
    }
    indices, alpha = [], []
    for y in range(128):
        for x in range(128):
            glyph = SYMBOLS[(y // 32) * 4 + x // 32]
            v = 15.5 - y % 32
            u = x % 32 - 15.5 - 0.16 * v
            d = 100
            for path in paths[glyph]:
                for (a, b), (c, e) in zip(path, path[1:]):
                    dx, dy = c - a, e - b
                    t = kit.clamp01(((u - a) * dx + (v - b) * dy) / (dx * dx + dy * dy))
                    d = min(d, hypot(u - a - t * dx, v - b - t * dy))
            indices.append(round(7 * kit.smooth((2.37 - d) / 1.38)))
            alpha.append(round(31 * kit.smooth((4.1 - d) / 2.24)))
    return effectmodel.texture("symbols", 128, 128, indices, alpha, PEARL)


def equation(text):
    result = []
    advance = 0
    for c in text:
        power = c in "²³"
        index = SYMBOLS.index({"²": "2", "³": "3"}.get(c, c))
        size = 0.68 if power else 1
        for quad in billboard_quad(size, size):
            result.append([((x + advance, y + (0.67 if power else 0), z),
                            ((index % 4 + u) / 4, (index // 4 + v) / 4), rgb)
                           for (x, y, z), (u, v), rgb in quad])
        advance += 0.96 if power else 1.48
    return [[((x - (advance - 1.48) / 2, y, z), uv, rgb) for (x, y, z), uv, rgb in q] for q in result]


def shadow():
    alpha = [round(31 * kit.smooth((1 - hypot(x - 15.5, y - 15.5) / 16) * 2.3))
             for y in range(32) for x in range(32)]
    return effectmodel.texture("shadow", 32, 32, [0] * 1024, alpha, [(7, 22, 32)])


def texture(name):
    if name == "symbols":
        return symbols()
    if name == "shadow":
        return shadow()
    return paint(name, *BRUSHES[name])


def projected(move, f, x, y, spin=0, depth=12):
    eye, center = move.camera(f)
    forward = unit(sub3(center, eye))
    basis = kit.billboard(center, eye)
    p = add3(eye, scale3(add3(forward, apply3([x, y, 0], basis)), depth))
    return p, author.mul3(author.axis(2, spin), basis)


def grid():
    lines = []
    for i in range(-7, 8):
        w = 0.038 if not i else 0.014
        lines += [line((i, -6), (i, 6), w), line((-7, i), (7, i), w)]
    lines += strokes([(i / 4, i * i / 48 - 2) for i in range(-19, 20)], 0.067)
    return lines


def dial():
    ticks = []
    for i in range(32):
        a = pi * i / 16
        r = 0.76 if i % 4 == 0 else 0.87
        ticks.append(line((r * cos(a), r * sin(a)), (cos(a), sin(a)), 0.028 if i % 4 == 0 else 0.012))
    for i in range(4):
        theta = i * pi / 2
        ticks += arc(0, 0, 0.81, 0.81, theta, theta + 1.29, 0.022, 8)
    return ticks


def helix():
    def vertex(t, side):
        angle = 3.5 * pi * t
        radius = 0.31 + 0.65 * t + side * 0.23
        return ((radius * cos(angle), radius * sin(angle), -t), (t, (side + 1) / 2), WHITE)
    return [[vertex(i / 32, -1), vertex(i / 32, 1), vertex((i + 1) / 32, 1),
             vertex((i + 1) / 32, -1)] for i in range(32)]


class Effect:
    def __init__(self, slot, move):
        self.slot = slot
        self.move = move
        self.parts = []
        self.tracks = []

    def part(self, name, texture, mesh=None):
        self.parts.append(dict(name=name, texture=texture, polygons=mesh or billboard_quad(1, 1),
                               polyId=21 + (self.slot - 1) * 10 + len(self.parts), alpha=30))
        track = Track(name, self.move.FRAMES, max_alpha=30)
        self.tracks.append(track)
        return track

    def save(self):
        name = f"multiply{self.slot}"
        keys, clips = [], []
        for n, a, b in self.move.CUTS:
            if int(n) in ACTIVE[self.slot]:
                clips.append((n + "_ef", len(keys), len(keys) + b - a))
                keys.extend(range(a, b + 1))
        length = len(keys)
        textures = [texture(n) for n in sorted({part["texture"] for part in self.parts})]
        model = effectmodel.build(name, self.parts, textures)
        joints, materials = [{"t": None, "r": None}], []

        def const(v):
            return {"info": 0x2000 | length, "const": v}

        for tr in self.tracks:
            tr.finalize()
            joints.append({k: [getattr(tr, k)[f] for f in keys] for k in "trs"})
            materials.append(dict(name=tr.name, diffuse=const(32767), ambient=const(32767), specular=const(0),
                                  emission=const(0), alpha={"info": length, "data": [tr.a[f] for f in keys]}))
        mat = nsbma.encode({"format": "nsbma", "version": 1, "anims": [
            dict(name=name, frames=length, flag=1, materials=materials)]})
        self.move.pack("effect3d/eff", "eff", self.slot, [
            ("00.efct", b"EFCT_20070702" + bytes(19)), ("01.nsbmd", model),
            ("02.ctb", self.move.clip_table(clips)), ("03.nsbca", author.build_nsbca(name, length, joints)),
            ("04.nsbma", mat), ("05.bin", b""), ("06.bin", b"")])


def facing(pos, eye, offset, spin=0):
    return add3(pos, apply3(offset, kit.billboard(pos, eye))), kit.billboard(pos, eye, spin)


def juggling(move):
    fx = Effect(1, move)
    shade = fx.part("shade", "shadow")
    rim = fx.part("spin", "swirl")
    measure = fx.part("ruler", "ink", dial())
    zap = fx.part("contact", "burst")
    ring = fx.part("recoil", "swirl")
    factors = [fx.part(f"factor{i}", "symbols", equation(text))
               for i, text in enumerate(("1×2=2", "2×2=4", "4×2=8"))]
    for f in range(move.FRAMES):
        p = move.ball(f)
        eye = move.camera(f)[0]
        r = move.size(f) * 2
        height = max(0, p[1] - r)
        shade.show(f, [p[0], 0.33, p[2]], author.axis(0, 90), r * 1.44, 22 - 9 * span(height, 2, 74))
        if f >= 13 and f < move.RELEASE:
            strength = sum(pulse(f, t + 4, 4, 16) for t in move.TOUCHES)
            rim.show(f, *facing(p, eye, [0, 0, 0.38 * r], f * 24), r * 1.63, 8 + 13 * strength)
            measure.show(f, *facing(p, eye, [0, 0, 0.18 * r], -f * 7), r * 1.42, 27)
        for i, beat in enumerate((*move.TOUCHES, move.HIT)):
            if not beat <= f < beat + 18:
                continue
            dt = f - beat
            t = dt / 18
            radius = 2 ** (i + 1)
            contact = sub3(move.ball(beat), ([0, radius * 0.7, 0.2 * radius] if i < 3 else [0, 2, 15]))
            zoom = (1.0, 1.25, 1.64, 2.1)[i]
            flare = pulse(dt, 2, 3, 7)
            zap.show(f, *facing(contact, eye, [0, 0, 2], f * 11), zoom * (4 + 8 * flare), 28 * flare)
            ring.show(f, *facing(contact, eye, [0, 0, 1.5], -f * 19), zoom * (3 + 15 * ease_out(t)), 23 * (1 - t))
            if i < 3:
                x = 0.246 if i == 0 else -0.233
                y = (-0.09, -0.104, 0.122)[i] + t * 0.049
                scale = 0.48 + 0.10 * pulse(dt, 4, 5, 4)
                factors[i].show(f, *projected(move, f, x, y, 8), scale, 27 * pulse(dt, 4, 5, 14) ** 0.35)
    fx.save()


def wrist_point(joints, side, f):
    return kit.world_point(joints, ["arm3" + side, "arm2" + side, "arm1" + side, "chest", "waist", "root"], f)


def hand_trail(track, joints, side, f, eye):
    tip = wrist_point(joints, side, f)
    tail = wrist_point(joints, side, f - 2)
    axis = sub3(tip, tail)
    length = kit.dot(axis, axis) ** 0.5
    if length < 1.5:
        return
    mid = scale3(add3(tip, tail), 0.5)
    x = unit(axis)
    y = unit(kit.cross(sub3(eye, mid), x))
    track.show(f, mid, kit.basis(x, y, kit.cross(x, y)), [0.68 * length, 0.97, 1], min(25, length * 3))


def angle_marks():
    marks = []
    for quadrant in range(2):
        start = (quadrant - 2) * pi / 2
        for i in range(4):
            a = start + i * pi / 10
            marks += arc(0, 0, 1, 1, a, a + 0.22, 0.04, 2)
        x, y = cos(start), sin(start)
        marks.append(line((0.74 * x, 0.74 * y), (1.13 * x, 1.13 * y), 0.034))
        x, y = cos(start + 1.42), sin(start + 1.42)
        for d in (-0.14, 0.14):
            marks.append(line((x - 0.14, y - d), (x + 0.14, y + d), 0.055))
    return marks


def wrist_aura(fx, move, joints):
    glow = fx.part("charge", "halo")
    coil = fx.part("coil", "ribbon", helix())
    rim = fx.part("rim", "swirl")
    marks = fx.part("angles", "ink", angle_marks())
    for f in range(move.GRAB, move.BREAK + 1):
        p = wrist_point(joints, "L", f)
        elbow = kit.world_point(joints, ["arm2L", "arm1L", "chest", "waist", "root"], f)
        eye = move.camera(f)[0]
        t = span(f, move.GRAB, move.BREAK)
        twist = move.wrist_turn(f)
        gather = smooth(span(f, move.BREAK - 4, move.BREAK))
        energy = ease_out(span(f, move.GRAB, move.GRAB + 5)) * (1 - gather)
        spin = 165 * t + 330 * t * t + 90 * twist
        radius = (2.6 + 0.93 * t + 0.24 * twist) * (1 - 0.6 * gather)
        glow.show(f, *facing(p, eye, [0, 0, 1.2]), radius * 1.35, (4 + 5 * t) * energy)
        wrap = author.mul3(author.axis(2, spin), kit.aim(sub3(p, elbow)))
        coil.show(f, p, wrap, [radius, radius, 3.2], (13 + 9 * t) * energy)
        rim.show(f, *facing(p, eye, [0, 0, 0.15 - 2.35 * twist], -spin), radius * 1.22, 23 * energy)
        marks.show(f, *facing(p, eye, [0, 0, 1.4 - 2.0 * twist], -18 + 40 * twist + 30 * t),
                   radius * 1.20, 27 * energy * smooth(span(f, move.GRAB + 2, move.GRAB + 9)))


def wrist(move, joints):
    fx = Effect(2, move)
    plot = fx.part("graph", "ink", grid())
    fine = fx.part("rotor", "ink", dial())
    arc_ticks = fx.part("ticks", "ink", dial())
    flash = fx.part("snap", "burst")
    cross_strokes = [fx.part("slash" + str(i), "ribbon") for i in range(2)]
    shock = fx.part("shock", "swirl")
    trails = {side: fx.part("trail" + side, "ribbon") for side in "RL"}
    power = fx.part("power", "symbols", equation("2³=8"))
    wrist_aura(fx, move, joints)
    for f in range(97, 139):
        anchor = min(f, move.BREAK)
        p = wrist_point(joints, "L", anchor)
        eye = move.camera(f)[0]
        if move.GRAB - 3 <= f <= move.GRAB:
            hand_trail(trails["R"], joints, "R", f, eye)
        if move.TWIST - 4 <= f <= move.TWIST:
            hand_trail(trails["L"], joints, "L", f, eye)
        if move.BREAK < f <= move.BREAK + 4:
            for side, trail in trails.items():
                hand_trail(trail, joints, side, f, eye)
        grip = ease_out(span(f, move.GRAB, move.GRAB + 6))
        twist = move.wrist_turn(f)
        snap = ease_out(span(f, move.BREAK, move.BREAK + 5))
        fade = 1 - smooth(span(f, move.BREAK, 138))
        charge = (0.58 * grip + 0.42 * twist) * fade
        burst = pulse(f, move.GRAB, 1, 3) + 0.65 * pulse(f, move.TWIST, 1, 3) + pulse(f, move.BREAK, 1, 5)
        for beat, scale in ((move.GRAB, 11), (move.TWIST, 14), (move.BREAK, 21)):
            if beat <= f < beat + 6:
                t = span(f, beat, beat + 6)
                shock.show(f, *facing(p, eye, [0, 0, -4], -14 * f), 2 + scale * ease_out(t), 27 * (1 - t))
        slope = -10 + twist * 22
        plot.show(f, *projected(move, f, 0, -0.035, slope, 55), 2 + 4.5 * grip + 3 * snap, 19 * charge)
        radius = 1.3 + 1.5 * grip + 1.1 * twist + 6 * snap
        fine.show(f, *facing(p, eye, [0, 0, -5], 90 * grip + 180 * twist), radius * 1.23, 15 * charge)
        arc_ticks.show(f, *facing(p, eye, [0, 0, -6], -45 * grip - 90 * twist), radius * 1.74, 15 * charge)
        flash.show(f, *facing(p, eye, [0, 0, 1.4], f * 9), 1 + 5 * burst, 22 * burst)
        for i, tr in enumerate(cross_strokes):
            k = pulse(f, move.BREAK + i, 1, 6)
            angle = (1 - 2 * i) * (5 + 39 * twist)
            length = radius * 0.71 + 9 * k
            tr.show(f, *facing(p, eye, [0, 0, 2.3], angle), [length, 0.18 + 0.85 * k, 1], 8 * charge + 22 * k)
        pos = projected(move, f, -0.28, 0.05 + 0.003 * (f - 110), slope, 53)
        power.show(f, *pos, 2.1, 23 * pulse(f, move.TWIST, 9, 9))
    for f in range(139, 163):
        eye = move.camera(f)[0]
        p = [0, 0.6, 4]
        t = span(f, 139, move.JUMP)
        a = pulse(f, move.JUMP, 13, 11) ** 0.45
        fine.show(f, p, author.euler([90, 15 * f, 0]), 16 - 9 * t, 30 * a)
        arc_ticks.show(f, p, author.euler([90, -18 * f, 0]), 10 + 31 * span(f, 151, 162), 26 * a)
        flash.show(f, *facing(p, eye, [0, 0, 1], f * 12), 21, 26 * pulse(f, move.JUMP + 1, 3, 8))
        plot.show(f, [0, 0.38, 9], author.axis(0, 90), 6, 19 * a)
    fx.save()


def axes():
    mesh = [line((0, -21), (0, 107), 2.1), line((-20, -18), (456, -18), 2.1)]
    mesh += [line((0, 97), (0, 110), 5, 0.15), line((448, -18), (462, -18), 5, 0.15)]
    for x in range(0, 440, 24):
        mesh.append(line((x, -22), (x, -14), 1.1))
    for y in range(0, 100, 20):
        mesh.append(line((-4, y), (4, y), 1.1))
    mesh += [line((x, 0), (x + 7, 0), 1.3) for x in range(0, 120, 9)]
    mesh += [line((0, 0), (64, 35), 1.8), line((56, 31), (67, 37), 4, 0.1)]
    mesh += arc(0, 0, 44, 44, 0, 0.51, 1.6, 8)
    mesh += [line((-18, 104), (-12, 96), 1.6),
             line((-7, 104), (-17, 89), 1.6), line((431, 0), (443, -12), 1.6),
             line((431, -12), (443, 0), 1.6)]
    return mesh


def pressure_rays():
    mesh = []
    for i in range(19):
        a = 2 * pi * i / 19 + 0.08 * sin(i * 3)
        radius = 0.74 + 0.23 * cos(i * 7.1)
        mesh.append(line((0.09 * cos(a), 0.09 * sin(a)), (radius * cos(a), radius * sin(a)),
                         0.056 + 0.023 * sin(2 * i), 0.003))
    return mesh


def flight(move):
    fx = Effect(3, move)
    graph = fx.part("axes", "ink", axes())
    labels = [(fx.part("label" + str(i), "symbols", equation(text)), offset)
              for i, (text, offset) in enumerate([("v", [0, 46, 84]), ("θ", [0, 14, 59]), ("m", [0, 0, 0])])]
    path = []
    for i in range(10):
        marks = []
        for j in range(4):
            u = (4 * i + j) * 0.021
            a, b = move.curve(u), move.curve(u + 0.016)
            marks.append(line((a[2] - 27, a[1] - 23), (b[2] - 27, b[1] - 23), 3.6))
        path.append(fx.part(f"marks{i}", "ink", marks))
    wake = fx.part("wake", "ribbon")
    corkscrew = fx.part("helix", "ribbon", helix())
    glow = fx.part("comet", "halo")
    star = fx.part("star", "burst")
    front = fx.part("front", "swirl")
    recoil = fx.part("blast", "burst")
    rays = fx.part("fracture", "ribbon", pressure_rays())
    shock = fx.part("shock", "swirl")
    for f in range(move.HIT, move.FRAMES):
        eye = move.camera(f)[0]
        p = move.ball(f)
        if f <= 181:
            dt = f - move.HIT
            contact = move.strike_point(min(f, move.RELEASE))
            flash = pulse(f, move.RELEASE, 2, 4)
            recoil.show(f, *facing(contact, eye, [0, 0, 4], f * 22), 6 + 16 * flash, 29 * flash)
            strike = pulse(dt, 1, 2, 4)
            scale = 13 + 18 * ease_out(dt / 5)
            rays.show(f, *facing(contact, eye, [0, 0, 5], 14), [scale, 1.35 * scale, 1], 30 * strike)
            if f >= move.RELEASE:
                rays.show(f, *facing(contact, eye, [0, 0, 4], 30), 26 + 6 * (f - move.RELEASE), 29 * flash)
                wave = span(f, move.RELEASE, 181)
                shock.show(f, contact, author.euler([0, 21, f * 21]), 9 + 54 * wave, 30 * (1 - wave))
        if f < move.RELEASE:
            continue
        u = move.progress(f)
        direction = unit(sub3(move.curve(u + 0.001), move.curve(u)))
        wide = 182 <= f < 222
        if wide:
            origin = [5, 23, 27]
            plane = author.axis(1, -90)
            graph.show(f, origin, plane, 1, 28 * kit.smooth(span(f, 181, 186)))
            for i, (label, pos) in enumerate(labels):
                center = add3(p, [0, 17, 15]) if i == 2 else add3(origin, pos)
                label.show(f, center, plane, 9 + 4 * span(f, 182, 221), 25 * span(f, 183, 190))
            for i, tr in enumerate(path):
                alpha = 30 * span(u, i * 0.084, i * 0.084 + 0.033)
                tr.show(f, origin, plane, 1, alpha)
        radius = 8 + 5 * span(f, 182, 221) if wide else 2.8
        dist = 81 if wide else min(47, 4 + 12 * (f - move.RELEASE))
        tail = sub3(p, scale3(direction, dist / 2))
        r = kit.ribbon(p, tail, eye)
        wake.show(f, tail, author.mul3(author.axis(2, 90), r), [dist * 0.58, radius * 0.95, 1], 26)
        rot = author.mul3(author.axis(2, 49 * f), kit.aim(direction))
        corkscrew.show(f, p, rot, [radius * 1.42, radius * 1.42, dist], 29)
        glow.show(f, *facing(p, eye, [0, 0, -0.5]), radius * 2.2, 30)
        star.show(f, *facing(p, eye, [0, 0, 0], 22 * f), radius * 2.5, 30 if wide else 15)
        front.show(f, *facing(p, eye, [0, 0, 0.9], 37 * f), radius * 1.52, 29)
    fx.save()


def build(move, joints):
    juggling(move)
    wrist(move, joints)
    flight(move)
