"""Textures for ザ・クレスト, painted procedurally and quantized to A5I3 (8-colour ramp, 32 alpha levels)."""

import math

from hissatsu_kit import clamp01

GOLD = [(84, 40, 6), (150, 82, 14), (205, 128, 26), (240, 176, 44), (255, 212, 84), (255, 236, 150), (255, 248, 214),
        (255, 255, 255)]
VAPOUR = [(168, 170, 182), (190, 192, 202), (208, 210, 218), (222, 224, 230), (234, 235, 240), (243, 244, 248),
          (250, 250, 252), (255, 255, 255)]
EARTH = [(66, 44, 24), (94, 66, 38), (122, 90, 56), (148, 114, 76), (172, 138, 98), (194, 162, 120), (214, 186, 146),
         (234, 212, 178)]
WHITE = [(150, 150, 150), (180, 180, 180), (205, 205, 205), (225, 225, 225), (240, 240, 240), (250, 250, 250),
         (255, 255, 255), (255, 255, 255)]


def paint(size, shader, samples=3):
    """shader(u, v) -> (heat 0..1, alpha 0..1) with u, v in -1..1 (v up); supersampled per texel."""
    width, height = size
    indices, alphas = [], []
    for y in range(height):
        for x in range(width):
            heat_sum = alpha_sum = 0.0
            for sy in range(samples):
                for sx in range(samples):
                    u = ((x + (sx + 0.5) / samples) / width) * 2 - 1
                    v = 1 - ((y + (sy + 0.5) / samples) / height) * 2
                    heat, alpha = shader(u, v)
                    heat_sum += heat * alpha
                    alpha_sum += alpha
            alpha = alpha_sum / samples ** 2
            heat = heat_sum / alpha_sum if alpha_sum else 0.0
            indices.append(max(0, min(7, round(clamp01(heat) * 7))))
            alphas.append(max(0, min(31, round(clamp01(alpha) * 31))))
    return indices, alphas


def glow(u, v):
    r = math.hypot(u, v)
    if r >= 1:
        return 0.0, 0.0
    return 1 - 0.45 * r, (1 - r) ** 2.2


def rays(u, v):
    r = math.hypot(u, v)
    angle = math.atan2(v, u)
    count = 12
    sector = (angle / (2 * math.pi) * count) % 1.0
    index = int((angle / (2 * math.pi) * count) % count)
    length = 1.0 if index % 2 == 0 else 0.64
    width = 0.11 if index % 2 == 0 else 0.08
    spike = math.exp(-((sector - 0.5) / width) ** 2) * clamp01(1 - r / length) ** 1.3
    core = clamp01(1 - r / 0.32) ** 2
    alpha = clamp01(max(spike, core))
    return 0.55 + 0.45 * clamp01(1 - r), alpha


def ring(u, v):
    r = math.hypot(u, v)
    band = math.exp(-((r - 0.80) / 0.075) ** 2)
    haze = 0.1 * math.exp(-((r - 0.66) / 0.16) ** 2)
    return 0.7 + 0.3 * band, clamp01(band + haze) * (1.0 if r < 1 else 0.0)


def spark(u, v):
    r = math.hypot(u, v)
    star = max(math.exp(-abs(u) / 0.07) * clamp01(1 - abs(v)) ** 1.5, math.exp(-abs(v) / 0.07) * clamp01(1 - abs(u)) ** 1.5)
    core = clamp01(1 - r / 0.45) ** 2
    return 0.75 + 0.25 * core, clamp01(max(star, core))


def noise(u, v, seed, octaves=3):
    total, amp, freq = 0.0, 1.0, 1.0
    for o in range(octaves):
        total += amp * (math.sin(freq * (u * 3.1 + seed * 1.7) + 2.3 * math.sin(freq * v * 2.7 + seed))
                        * math.cos(freq * (v * 2.9 - seed * 0.9) + 1.9 * math.sin(freq * u * 3.3 + o)))
        amp *= 0.5
        freq *= 2.1
    return total / 1.75


def dust(u, v):
    r = math.hypot(u, v * 1.1)
    lumps = 0.22 * noise(u * 1.4, v * 1.4, 3.0)
    edge = clamp01((0.92 + lumps - r) / 0.35)
    return 0.35 + 0.45 * clamp01(v * 0.5 + 0.5) + 0.2 * lumps, edge ** 1.4 * 0.9


def vapour(u, v):
    """A soft billowing column; it tiles along v (the trail direction)."""
    phase = (v + 1) * math.pi  # one period over the texture height
    puff = (0.5 * math.sin(phase * 2 + 1.3 * math.sin(phase + u * 2)) + 0.3 * math.sin(phase * 4 + u * 3.7 + 0.8)
            + 0.2 * math.sin(phase * 6 - u * 2.1))
    width = 0.78 + 0.14 * puff
    profile = math.exp(-((u / width) ** 2) * 2.4)
    alpha = clamp01(profile * (0.78 + 0.22 * puff) - 0.06)
    light = 0.55 + 0.3 * clamp01(0.6 - u) + 0.15 * puff
    return light, alpha


def shield_inside(u, v, grow=0.0):
    """Heater shield outline in -1..1 (v up): flat arched top, straight sides, curved sides to a point."""
    half = 0.9 + grow
    top = 0.80 + 0.07 * (1 - (u / half) ** 2) + grow
    if v > top or abs(u) > half:
        return False
    knee = -0.05
    if v >= knee:
        return True
    depth = (knee - v) / (1 + grow + knee)
    return depth < 1 and abs(u) <= half * (1 - depth ** 1.7) ** 0.9


def emblem(u, v):
    """Three-peak mountain over a ground bar: True inside the emblem, plus a thinner inset for its outline."""
    def peak(cx, apex, base_y, half_width, inset=0.0):
        if v < base_y + inset or v > apex - inset * 1.8:
            return False
        w = half_width * (apex - v) / (apex - base_y) - inset
        return abs(u - cx) <= w

    def shape(inset):
        bar = -0.46 + inset <= v <= -0.36 - inset and abs(u) <= 0.56 - inset
        return (peak(0.0, 0.56, -0.34, 0.36, inset) or peak(-0.36, 0.22, -0.34, 0.30, inset)
                or peak(0.36, 0.22, -0.34, 0.30, inset) or bar)

    return shape(0.0), shape(0.045)


def crest(u, v):
    if not shield_inside(u, v):
        return 0.0, 0.0
    rim = not shield_inside(u * 1.16, (v - 0.08) * 1.16 + 0.08)
    groove = not rim and not shield_inside(u * 1.22, (v - 0.08) * 1.22 + 0.08)
    if rim:
        n = math.atan2(v - 0.08, u)
        light = math.cos(n - math.radians(125))
        return 0.52 + 0.4 * light, 1.0
    if groove:
        return 0.22, 0.95
    outer, inner = emblem(u, v)
    if inner:
        return 0.80 + 0.18 * clamp01(v + 0.2), 0.72
    if outer:
        return 0.30, 0.85
    r = math.hypot(u, v - 0.15)
    return 0.66 - 0.28 * r, 0.16 + 0.12 * clamp01(1 - r)


def net(u, v):
    cell = 8
    x = ((u + 1) * cell / 2) % 1.0
    y = ((v + 1) * cell / 2) % 1.0
    line = max(math.exp(-((x - 0.5) / 0.09) ** 2), math.exp(-((y - 0.5) / 0.09) ** 2))
    return 0.9, line * 0.85


def solid(u, v):
    return 0.85 + 0.15 * v, 1.0


TEXTURES = {
    # name: (size, shader, ramp, samples)
    "crest_glow": ((32, 32), glow, GOLD, 2),
    "crest_rays": ((64, 64), rays, GOLD, 2),
    "crest_ring": ((64, 64), ring, GOLD, 2),
    "crest_spark": ((16, 16), spark, GOLD, 3),
    "crest_dust": ((32, 32), dust, EARTH, 2),
    "crest_shield": ((64, 64), crest, GOLD, 4),
    "crest_vapour": ((32, 64), vapour, VAPOUR, 2),
    "crest_net": ((32, 32), net, WHITE, 2),
    "crest_post": ((8, 8), solid, WHITE, 1),
}


def build(names):
    from nitro import effectmodel

    out = []
    for name in names:
        size, shader, ramp, samples = TEXTURES[name]
        indices, alphas = paint(size, shader, samples)
        out.append(effectmodel.texture(name, size[0], size[1], indices, alphas, ramp))
    return out


def preview(path, names, scale=4):
    """Contact sheet of the quantized textures on a dark background."""
    from PIL import Image

    tiles = []
    for name in names:
        size, shader, ramp, samples = TEXTURES[name]
        indices, alphas = paint(size, shader, samples)
        img = Image.new("RGB", size)
        for i, (k, a) in enumerate(zip(indices, alphas)):
            r, g, b = ramp[k]
            t = a / 31
            img.putpixel((i % size[0], i // size[0]), (round(28 + (r - 28) * t), round(30 + (g - 30) * t), round(36 + (b - 36) * t)))
        tiles.append(img.resize((size[0] * scale, size[1] * scale), Image.NEAREST))
    width = sum(t.width for t in tiles) + 8 * len(tiles)
    sheet = Image.new("RGB", (width, max(t.height for t in tiles)), (28, 30, 36))
    x = 0
    for t in tiles:
        sheet.paste(t, (x, 0))
        x += t.width + 8
    sheet.save(path)
