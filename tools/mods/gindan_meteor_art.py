"""Silver scales, the orbital backdrop and a bifurcated meteor wake."""

from functools import lru_cache
from math import sin, cos, pi, exp, hypot, atan2

import hissatsu_kit as kit
from hissatsu_kit import add3, apply3, clamp01, pulse, scale3, smooth, span, sub3, unit
from kaen_ippitsu import Track
from kaen_ippitsu_art import billboard_quad
from effects import nsbma
from nitro import author, effectmodel, nsbtx

SILVER = [(27, 23, 82), (52, 67, 135), (93, 122, 175), (147, 166, 212),
          (172, 208, 246), (209, 240, 255), (242, 252, 255), (255, 255, 255)]
PLASMA = [(39, 14, 107), (75, 52, 199), (67, 127, 250), (68, 200, 255),
          (121, 254, 255), (178, 255, 255), (236, 255, 255), (255, 255, 255)]
WHITE = (1, 1, 1)


BACKDROPS = {
    "earth": ("effect3d/eff/eff10099001.pac/01.nsbmd", "double_l_03", "double_l_03"),
    "space": ("effect3d/eff/eff10092001.pac/01.nsbmd", "neo_03", "nova_03"),
    "starlight": ("effect3d/eff/eff10092001.pac/01.nsbmd", "neo_10", "nova_10"),
    "clouds": ("model/obj/mv_nsbtx/mv19g01.nsbtx", "mv19g01t06", "mv19g01t06_pl"),
}


def backdrop(name):
    path, image, palette = BACKDROPS[name]
    data = (kit.DATA / path).read_bytes()
    bank = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    tex = bank["textures"][image]
    width, height, fmt = tex["width"], tex["height"], tex["format"]
    start = bank["texData"] + tex["offset"]
    offset = bank["palData"] + bank["palettes"][palette]
    count, colors = {1: (width * height, 32), 3: (width * height // 2, 16), 6: (width * height, 8)}[fmt]
    return dict(name=name, width=width, height=height, format=fmt,
                texels=data[start:start + count], palette=data[offset:offset + 2 * colors])


def scales(u, v):
    y = 2 * v - 1
    row = int(v * 4)
    x = (u * 3 + .5 * row) % 1
    ridge = abs(x - .5) * 2
    edge = abs((4 * v % 1) - .5)
    lip = x + edge ** 1.5
    shade = .61 + .24 * cos(y * pi * 1.27) - .3 * ridge + .13 * sin(6 * pi * u + 4 * y)
    shade -= .41 * exp(-((lip - .93) / .075) ** 2)
    shade += .32 * exp(-((lip - .80) / .087) ** 2)
    rim = exp(-((abs(y) - .81) / .075) ** 2)
    return shade + .63 * rim, (1 - smooth(span(abs(y), .85, 1))) * .99


def plasma(u, v):
    x = 2 * v - 1
    wave = 8 * pi * u + 6 * x + .7 * sin(21 * u - 12 * x)
    edge = abs(x) + .085 * sin(wave) + .025 * sin(4 * wave)
    fire = .16 + .81 * exp(-edge ** 2 * 5) + .15 * sin(21 * x + 13 * u)
    return fire, 1 - smooth(span(edge, .32, .97))


def flare(u, v):
    x, y = 2 * u - 1, 2 * v - 1
    r, a = hypot(x, y), atan2(y, x)
    shine = (.5 + .5 * cos(4 * a)) ** 18
    beam = (.5 + .5 * sin(13 * a + 1.2 * cos(a * 7) - 2 * r)) ** 7
    t = exp(-7 * r * r) + (shine + .7 * beam) * (1 - r)
    return t * 1.45, t * 1.82


def vortex(u, v):
    x, y = 2 * u - 1, 2 * v - 1
    r, a = hypot(x, y), atan2(y, x)
    swirl = 3 * a - 6 * r + .24 * sin(7 * a + r * 11)
    w = .5 + .5 * sin(swirl)
    edge = r - .65 - .10 * cos(swirl) + .012 * sin(19 * a - 64 * r)
    energy = exp(-(edge / (.033 + .105 * w)) ** 2) + .78 * exp(-((edge + .14) / .025) ** 2)
    return energy + .16 * w, energy + .42 * exp(-(edge / .16) ** 2)


@lru_cache(None)
def texture(name):
    if name in BACKDROPS:
        return backdrop(name)
    brush, width, height = {"scales": (scales, 64, 32), "plasma": (plasma, 64, 32),
                            "glint": (flare, 64, 64), "vortex": (vortex, 64, 64)}[name]
    indices, alpha = [], []
    for y in range(height):
        for x in range(width):
            samples = [brush((x + dx) / width, (y + dy) / height)
                       for dx in (.25, .75) for dy in (.25, .75)]
            indices.append(round(7 * clamp01(sum(c for c, a in samples) / 4)))
            alpha.append(round(31 * clamp01(sum(a for c, a in samples) / 4)))
    return effectmodel.texture(name, width, height, indices, alpha, SILVER if name == "scales" else PLASMA)


class Effect:
    def __init__(self, move, slot):
        self.move = move
        self.slot = slot
        self.parts = []
        self.tracks = []

    def part(self, name, texture, mesh=None):
        self.parts.append(dict(name=name, texture=texture, polygons=mesh or billboard_quad(1, 1),
                               polyId=21 + (self.slot - 1) * 10 + len(self.parts), alpha=30))
        if texture in ("scales", "plasma"):
            self.parts[-1]["repeat"] = (True, False)
        if texture in ("space", "clouds"):
            self.parts[-1].update(alpha=31, depthUpdate=True)
        if texture == "earth":
            self.parts[-1]["cull"] = "back"
        track = Track(name, self.move.FRAMES, max_alpha=31)
        self.tracks.append(track)
        return track

    def save(self):
        move = self.move
        name = f"silver{self.slot}"
        keys, clips = [], []
        for n, a, b in move.CUTS:
            if int(n) in move.EFFECTS[self.slot]:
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
        move.pack("effect3d/eff", "eff", self.slot, [
            ("00.efct", b"EFCT_20070702" + bytes(19)), ("01.nsbmd", model),
            ("02.ctb", move.clip_table(clips)), ("03.nsbca", author.build_nsbca(name, length, joints)),
            ("04.nsbma", mat), ("05.bin", b""), ("06.bin", b"")])


def facing(pos, eye, offset, spin=0):
    return add3(pos, apply3(offset, kit.billboard(pos, eye))), kit.billboard(pos, eye, spin)


def globe():
    sun = unit([-.85, .58, .31])

    def vertex(i, j):
        lon = (i - 12) * pi / 12
        lat = (j - 6) * pi / 12
        x, y, z = sin(lon) * cos(lat), sin(lat), cos(lon) * cos(lat)
        normal = (x, y, z)
        light = smooth(span(kit.dot(normal, sun), -.22, .4))
        rim = (1 - max(0, z)) ** 6
        color = (min(1, .055 + .94 * light + .19 * rim),
                 min(1, .12 + .88 * light + .41 * rim), min(1, .36 + .64 * light + .61 * rim))
        uv = ((32.5 + 28.5 * x) / 64, (31.5 - 28.5 * y) / 64)
        return normal, uv, color

    return [[vertex(i, j), vertex(i + 1, j), vertex(i + 1, j + 1), vertex(i, j + 1)]
            for i in range(24) for j in range(12)]


def stars():
    field = []
    for i in range(42):
        x = (i * .618034 % 1 - .5) * 1.94
        y = (sin((i + 1) * 22.15) * 193 % 1 - .5) * 1.97
        r = .009 + .012 * ((i * 7) % 17) / 16
        color = (.68, .81, 1) if i % 3 else WHITE
        quad = billboard_quad(r, r, color)[0]
        field.append([(add3(p, [x, y, 0]), uv, c) for p, uv, c in quad])
    return field


def atmosphere():
    def vertex(i, j):
        angle = i * pi / 20
        r = (.963, 1.01, 1.074, 1.155)[j]
        brightness = .68 + .32 * cos(angle - 2.35)
        return ((r * cos(angle), r * sin(angle), 0), ((.36, .50, .63, .94)[j], .5),
                scale3((.42, .89, 1), brightness))

    return [[vertex(i, j), vertex(i, j + 1), vertex(i + 1, j + 1), vertex(i + 1, j)]
            for i in range(40) for j in range(3)]


def orbit(move):
    fx = Effect(move, 1)
    sky = fx.part("sky", "space", billboard_quad(1, 1, (.45, .44, .53)))
    points = fx.part("stars", "starlight", stars())
    earth = fx.part("earth", "earth", globe())
    limb = fx.part("limb", "starlight", atmosphere())
    clouds = fx.part("air", "clouds")
    for f in range(56, move.FRAMES):
        eye, aim = move.camera(f)
        frame = kit.billboard(aim, eye)
        forward = unit(sub3(aim, eye))

        def position(depth, x, y):
            return add3(eye, scale3(add3(forward, apply3([x, y, 0], frame)), depth))

        def plane(track, depth, x, y, w, h, alpha, spin=0):
            track.show(f, position(depth, x, y), author.mul3(author.axis(2, spin), frame),
                       [depth * w, depth * h, 1], alpha)

        def planet(center, scale, turn):
            view = kit.billboard(center, eye)
            distance = hypot(*sub3(eye, center))
            orientation = author.mul3(author.euler([-7, turn, -12]), view)
            earth.show(f, center, orientation, scale, 31)
            projected = scale / (1 - (scale / distance) ** 2) ** .5
            limb.show(f, center, view, projected, 30)

        t = span(f, 56, 228)
        if f < move.SKY:
            fade = smooth(span(f, 56, move.BREACH))
            plane(sky, 340 if f >= 202 else 191, .04 - .08 * t, 0, .56, .48, 31 * fade)
            plane(points, 308 if f >= 202 else 175, .09 - .18 * t, .06 * sin(t * 6), .61, .52, 23 * fade)
        if move.REVEAL <= f < 127:
            u = span(f, 85, 126)
            planet(move.earth_position(f), move.VIEW_DEPTH * (.132 + .031 * u), -10 + 22 * u)
        if 202 <= f < move.SKY:
            planet(move.ENTRY_CENTER, move.EARTH_RADIUS, 12 + .23 * (f - 202))
        if f >= move.SKY:
            u = span(f, move.SKY, move.FRAMES - 1)
            depth = 158 - 70 * smooth(span(f, 237, 259))
            plane(clouds, depth, .09 - .18 * u, -.19 + .28 * u, .68, .72, 31)
    fx.save()


def strip(vertex, repeats, steps=40):
    def point(i, side):
        u = i / steps
        return vertex(u, side), (u * repeats, (side + 1) / 2), WHITE
    return [[point(i, -1), point(i, 1), point(i + 1, 1), point(i + 1, -1)] for i in range(steps)]


def helix(width, turns, phase=0):
    def point(u, side):
        a = u * turns * 2 * pi + phase
        radius = .86 + .14 * sin(2 * pi * u)
        taper = sin(pi * u) ** .55
        return [radius * sin(a), u + side * width * taper, radius * cos(a)]
    return strip(point, 8)


def ascent(move):
    fx = Effect(move, 2)
    edge = fx.part("rim", "plasma", helix(.113, 1.72))
    coil = fx.part("viper", "scales", helix(.068, 1.72))
    thread = fx.part("thread", "plasma", helix(.021, 1.72, .73))
    corona = fx.part("corona", "vortex")
    burst = fx.part("ignition", "glint")
    ring = fx.part("blast", "vortex")
    sparks = [fx.part(f"fleck{i}", "glint") for i in range(4)]
    spark = fx.part("gather", "glint")
    glow_end = move.CREST + 11
    coil_end = move.CREST + 26
    for f in range(move.HOP - 3, coil_end + 1):
        eye = move.camera(f)[0]
        p = move.ball(f)
        wind = smooth(span(f, move.HOP - 3, move.CLAMP - 2))
        up = smooth(span(f, 41, 52))
        float_out = smooth(span(f, move.BREACH, 90))
        shine = pulse(f, move.CREST, 5, 7)
        dissolve = span(f, move.CREST, coil_end)
        stretch = kit.ease_out(dissolve, 1.5)
        clamp = pulse(f, 36, 12, 14)
        radius = 12 - 6 * smooth(span(f, 17, 31)) + up * 5 + 4 * float_out
        height = 6 + wind * 8 + up * 14 - 16 * float_out
        origin = add3(p, [0, 4 * clamp - 1 - 15 * up + 14 * float_out, 0])
        angle = 16 * min(f, move.LEAP) + move.TWIST[f][1]
        rot = author.axis(1, angle + 105 * kit.ease_out(dissolve, 2))
        width = radius * (1 + stretch)
        scale = [width, height * (1 - .52 * stretch), width]
        opacity = (1 - .48 * pulse(f, 41, 6, 7)) * wind * (1 - .45 * clamp)
        opacity *= (1 - dissolve) * (1 - .42 * stretch)
        for part, alpha in ((edge, 19 + 12 * shine), (coil, 28), (thread, 25 + 6 * shine)):
            part.show(f, origin, rot, scale, opacity * alpha)
        if f > glow_end:
            continue
        fade = 1 - smooth(span(f, move.CREST, glow_end))
        if f < 59:
            t = span(f, 43, 58)
            ring.show(f, [0, .4, 1], author.euler([-90, 21 * f, 0]), 7 + 9 * wind + 43 * t,
                      30 * wind * (1 - t))
        blast = max(pulse(f, beat, 2, 6) for beat in (move.CLAMP, move.LEAP, move.BREACH))
        burst.show(f, *facing(p, eye, [0, 0, 2], f * 17), 4 + 8 * blast, (13 if f <= 35 else 20) * blast)
        glow = smooth(span(f, 25, 32))
        corona.show(f, *facing(p, eye, [0, 0, .65], f * 29), 3.6 + blast + 3 * shine,
                    (20 * glow * (1 - .45 * float_out) + 19 * shine) * fade)
        for i, track in enumerate(sparks):
            cycle = (f / 18 + i * .25) % 1
            a = angle * pi / 180 + i * 2.4
            pos = add3(origin, [radius * sin(a), height * (1 - cycle), radius * cos(a)])
            track.show(f, pos, kit.billboard(pos, eye, f * 5), 2.8 * sin(pi * cycle), 29 * wind * sin(pi * cycle) * fade)
    caster = move.player(kit.node_list("model/char/pbb/pbb000000.nsbmd"))
    for f in range(151, move.RELEASE + 1):
        eye = move.camera(f)[0]
        depth = 31
        ball = move.ball(f)
        boot = kit.world_point(caster, ["leg3R", "leg2R", "leg1R", "waist", "root"], f, [0, .45, 1.5])
        charge = smooth(span(f, 151, 174))
        transfer = smooth(span(f, move.HIT - 1, move.HIT + 1))
        source = kit.lerp3(boot, ball, transfer)
        axis = sub3(source, eye)
        pos = add3(source, scale3(unit(axis), depth))
        growth = 1 + depth / hypot(*axis)
        turn = kit.billboard(source, eye, -8 * f - 9 * max(0, f - 173))
        glow = .78 * charge * (1 - transfer) + .95 * pulse(f, move.HIT + 1, 2, 6)
        spark.show(f, pos, turn, growth * (3 + 5 * glow), 30 * glow)
        if 155 <= f < move.HIT:
            for i, tr in enumerate(sparks):
                a = i * pi / 2 + f * .31
                r = (1 - (f + i * 4) % 16 / 16) * 6 + 1.8
                tr.show(f, *facing(boot, eye, [r * cos(a), r * sin(a), -3], 12 * f),
                        charge * 1.55, 29 * charge * (1 - transfer))
    contact = move.ball(move.HIT)
    for f in range(move.HIT, move.RELEASE + 1):
        eye = move.camera(f)[0]
        t = (f - move.HIT) / (move.RELEASE + 1 - move.HIT)
        spread = 1 - (1 - t) ** 2
        fade = 1 - smooth(t)
        ring.show(f, *facing(contact, eye, [0, 0, -2], -27 + 72 * t), 4 + 12 * spread, 29 * fade)
        for i, track in enumerate(sparks):
            spin = (-115, -58, -10, 45)[i] + 16 * t
            frame = kit.billboard(contact, eye, spin)
            reach = 3 + (11 + 4 * (i % 2)) * spread
            pos = add3(contact, apply3([reach, 0, -.7], frame))
            track.show(f, pos, frame, [2.5 + 3.7 * fade, 1.5 + fade, 1], 31 * fade)
    fx.save()


def fork(sign, width):
    def point(u, side):
        curve = 1.63 * u * sin(5.9 * u + .31)
        split = sign * (1.96 * u ** 2 + .26 * sin(9.3 * u))
        taper = (1 - u) ** .64
        return [curve + split + side * width * taper, .36 * sin(7 * u) + sign * .1, -u]
    return strip(point, 6, 24)


def wake_path(move, f, length):
    head = move.ball(f)
    points = [head]
    distance = 0
    for key in range(f - 1, move.RELEASE - 1, -1):
        tail = move.ball(key)
        step = hypot(*sub3(tail, head))
        while len(points) <= 3 and (key == move.RELEASE or distance + step >= length * len(points) / 3):
            t = clamp01((length * len(points) / 3 - distance) / step)
            points.append(kit.lerp3(head, tail, t))
        if len(points) == 4:
            break
        distance += step
        head = tail
    return points


def meteor(move):
    fx = Effect(move, 3)
    tails = []
    for i in range(3):
        segment = slice(8 * i, 8 * (i + 1))
        tails.append([(fx.part(f"wake{side}{i}", "plasma", fork(sign, 1.12)[segment]),
                       fx.part(f"spine{side}{i}", "scales", fork(sign, .51)[segment]))
                      for sign, side in ((-1, "L"), (1, "R"))])
    rim = fx.part("sheath", "plasma", helix(.079, 2.1))
    coil = fx.part("viper", "scales", helix(.048, 2.1))
    thread = fx.part("filament", "plasma", helix(.016, 2.1, .73))
    flare = fx.part("strike", "glint")
    ring = fx.part("shock", "vortex")
    core = fx.part("core", "vortex")
    halo = fx.part("star", "glint")
    distance = 0
    for f in range(move.RELEASE + 1, move.FRAMES):
        eye = move.camera(f)[0]
        p = move.ball(f)
        if f <= 201:
            blast = pulse(f, 193, 2, 6)
            contact = move.strike(move.RELEASE)
            flare.show(f, *facing(p, eye, [0, 0, 1], 13 * f), 14 * blast, 30 * blast)
            t = span(f, move.RELEASE, 201)
            ring.show(f, add3(contact, scale3(move.DIVE, 6)), author.mul3(author.axis(2, f * 22), kit.aim(move.DIVE)),
                      3 + 38 * t, 30 * (1 - t) * span(f, 191, 193))
        size = 3.7 + 2.1 * span(f, 197, 213)
        if f < move.SKY:
            size *= move.approach_scale(f)
        distance += hypot(*sub3(p, move.ball(f - 1)))
        length = min(68 + 19 * smooth(span(f, 238, 265)), distance)
        path = wake_path(move, f, length)
        alpha = span(f, move.RELEASE, move.RELEASE + 2)
        for i, parts in enumerate(tails):
            a, b = path[i:i + 2]
            frame = kit.ribbon(a, b, eye)
            base = kit.basis(frame[:3], frame[6:], unit(sub3(a, b)))
            rot = author.mul3(author.axis(2, 19 * sin(.21 * f)), base)
            origin = add3(a, scale3(sub3(a, b), i))
            scale = [size * .76, size * .76, 3 * hypot(*sub3(a, b))]
            for jet, spine in parts:
                jet.show(f, origin, rot, scale, 23 * alpha)
                spine.show(f, origin, rot, scale, 26 * alpha)
        phase = 19 * (f - move.RELEASE)
        frame = kit.ribbon(p, path[2], eye)
        coil_frame = author.mul3(author.axis(1, phase), frame)
        radius = size * 1.72 * span(f, move.RELEASE, move.RELEASE + 5)
        for part, opacity in ((rim, 22), (coil, 30), (thread, 25)):
            part.show(f, p, coil_frame, [radius, length * .74, radius], opacity * alpha)
        core.show(f, *facing(p, eye, [0, 0, .93], 28 * f), size * 1.52, 31 * alpha)
        halo.show(f, *facing(p, eye, [0, 0, 1.64], -16 * f), size * 2.4, (20 + 4 * sin(f)) * alpha)
    fx.save()


def build(move):
    orbit(move)
    ascent(move)
    meteor(move)
