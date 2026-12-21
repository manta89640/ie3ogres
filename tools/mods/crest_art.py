"""Textures for ザ・クレスト, painted procedurally and quantized to A5I3 (8-colour ramp, 32 alpha levels)."""

import math

from hissatsu_kit import clamp01

GOLD = [(152, 54, 6), (208, 92, 10), (242, 138, 16), (255, 180, 32), (255, 214, 78), (255, 238, 152), (255, 250, 216),
        (255, 255, 255)]
LIGHT_GOLD = [(216, 124, 18), (244, 164, 38), (255, 196, 74), (255, 220, 124), (255, 238, 176), (255, 248, 216),
              (255, 253, 240), (255, 255, 255)]
VAPOUR = [(184, 190, 206), (204, 208, 220), (220, 224, 234), (234, 236, 244), (244, 245, 250), (250, 251, 254),
          (254, 254, 255), (255, 255, 255)]
EARTH = [(92, 68, 44), (128, 98, 66), (160, 128, 92), (188, 158, 120), (212, 186, 150), (230, 210, 180), (244, 230, 208),
         (254, 248, 236)]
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
    core = clamp01(1.0 - r / 0.55) ** 1.6
    bloom = (1.0 - r) ** 1.7
    return 0.28 + 0.72 * core, clamp01(bloom * 0.96)


def rays(u, v):
    """Bold anime impact starburst with wide tapered golden-white wedges."""
    r = math.hypot(u, v)
    angle = math.atan2(v, u)
    count = 16
    pos = (angle / (2 * math.pi) * count) % 1.0
    index = int((angle / (2 * math.pi) * count) % count)
    length = 1.0 if index % 2 == 0 else 0.72
    half_w = (0.28 if index % 2 == 0 else 0.18) * (1.0 - 0.55 * clamp01(r / length))
    dist = abs(pos - 0.5)
    wedge = clamp01((half_w - dist) / 0.07) * clamp01(1.0 - r / length) ** 0.85
    core = clamp01(1.0 - r / 0.42) ** 1.6
    alpha = clamp01(max(wedge * 0.92, core))
    heat = clamp01(0.32 + 0.68 * max(core, wedge * (1.0 - 0.55 * r)))
    return heat, alpha


def ring(u, v):
    """Energetic anime shockwave ring: razor white leading rim + golden-amber radial flare."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    angle = math.atan2(v, u)
    streaks = 0.78 + 0.22 * math.sin(angle * 20.0 + 0.5 * math.sin(angle * 7.0))
    outer = math.exp(-((r - 0.84) / 0.065) ** 2)
    inner = 0.62 * math.exp(-((r - 0.72) / 0.11) ** 2) * streaks
    alpha = clamp01(outer + inner) * clamp01((1.0 - r) / 0.08)
    heat = clamp01(0.28 + 0.72 * outer + 0.20 * inner)
    return heat, alpha


def spark(u, v):
    """Crisp anime 4-point diamond glint."""
    r = math.hypot(u, v)
    ax, ay = abs(u), abs(v)
    h_arm = clamp01(1.0 - ay / (0.13 * (1.0 - 0.78 * ax) + 0.015)) * clamp01(1.0 - ax) ** 1.1
    v_arm = clamp01(1.0 - ax / (0.13 * (1.0 - 0.78 * ay) + 0.015)) * clamp01(1.0 - ay) ** 1.1
    diamond = clamp01(1.0 - (ax + ay) / 0.36)
    alpha = clamp01(max(h_arm, v_arm, diamond))
    heat = clamp01(0.45 + 0.55 * max(diamond, h_arm * (1.0 - 0.4 * ax), v_arm * (1.0 - 0.4 * ay)))
    return heat, alpha


def noise(u, v, seed, octaves=3):
    total, amp, freq = 0.0, 1.0, 1.0
    for o in range(octaves):
        total += amp * (math.sin(freq * (u * 3.1 + seed * 1.7) + 2.3 * math.sin(freq * v * 2.7 + seed))
                        * math.cos(freq * (v * 2.9 - seed * 0.9) + 1.9 * math.sin(freq * u * 3.3 + o)))
        amp *= 0.5
        freq *= 2.1
    return total / 1.75


def dust(u, v):
    """Cel-shaded anime dust puff: crisp multi-lobed silhouette with two-tone lighting."""
    lobes = [(0.0, 0.06, 0.52), (-0.34, -0.06, 0.42), (0.36, -0.04, 0.40), (-0.16, 0.30, 0.34), (0.20, 0.26, 0.32)]
    d = min(math.hypot(u - cx, v - cy) - rad for cx, cy, rad in lobes)
    if d > 0.08:
        return 0.0, 0.0
    alpha = clamp01((0.06 - d) / 0.10) * 0.94
    # Two-tone cel shading: lit top-left, warm shadow bottom-right, crisp dark outline
    if d > -0.045:
        return 0.16, alpha
    lit = v * 0.65 - u * 0.28 + 0.18
    return (0.86 if lit > 0.16 else 0.56 if lit > -0.14 else 0.30), alpha


def beam_core(u, v):
    """Luminous white-gold inner light core with glowing golden shoulder, seamless along v."""
    phase = (v + 1.0) * math.pi
    surge = 0.90 + 0.10 * math.sin(phase * 2.0)
    core = clamp01(1.0 - (abs(u) / 0.56) ** 2.4) * surge
    streak = clamp01(1.0 - (abs(u - 0.16 * math.sin(phase)) / 0.22) ** 2.0)
    shoulder = clamp01(1.0 - (abs(u) / 0.92) ** 2.0) * (0.68 + 0.14 * math.sin(phase * 2.0 - u * 2.0))
    hot = max(core, streak * 0.92)
    alpha = clamp01(max(hot * 0.88, shoulder * 0.70))
    heat = clamp01(0.30 + 0.70 * hot)
    return heat, alpha


def beam_mantle(u, v):
    """Glowing semi-translucent golden energy sheath with crisp light streaks, seamless along v."""
    phase = (v + 1.0) * math.pi
    au = abs(u)
    center = clamp01(1.0 - (au / 0.42) ** 2.2) * (0.86 + 0.14 * math.sin(phase * 2.0))
    ridge = math.exp(-((au - 0.56 - 0.06 * math.sin(phase)) / 0.14) ** 2) * (0.80 + 0.20 * math.cos(phase * 2.0))
    wall = clamp01(1.0 - (au / 0.94) ** 2.0) * (0.62 + 0.16 * math.sin(phase * 2.0 + u * 3.0))
    hot = max(center, ridge * 0.85)
    alpha = clamp01(max(hot * 0.76, wall * 0.64))
    heat = clamp01(0.16 + 0.84 * hot)
    return heat, alpha


def vapour(u, v):
    """Crisp luminous spiraling ribbon of light: bright white-gold spine + translucent gold edges."""
    phase = (v + 1.0) * math.pi
    au = abs(u)
    wave = 0.14 * math.sin(phase)
    spine = clamp01(1.0 - (abs(u - wave) / 0.42) ** 2.2) * (0.90 + 0.10 * math.sin(phase * 2.0))
    edge = clamp01(1.0 - (au / 0.88) ** 1.9) * (0.60 + 0.18 * math.sin(phase * 2.0 - u * 2.6))
    alpha = clamp01(max(spine * 0.82, edge * 0.62))
    heat = clamp01(0.18 + 0.82 * spine)
    return heat, alpha


def plume(u, v):
    """Punchy anime 4-point starburst glint with crisp diamond core and golden bloom."""
    r = math.hypot(u, v)
    ax, ay = abs(u), abs(v)
    h_ray = clamp01(1.0 - ay / (0.11 * (1.0 - 0.80 * ax) + 0.012)) * clamp01(1.0 - ax) ** 1.0
    v_ray = clamp01(1.0 - ax / (0.11 * (1.0 - 0.80 * ay) + 0.012)) * clamp01(1.0 - ay) ** 1.0
    d1 = clamp01(1.0 - abs(u - v) / (0.10 * (1.0 - 0.65 * r) + 0.012)) * clamp01(1.0 - r * 1.25) ** 1.2 * 0.65
    d2 = clamp01(1.0 - abs(u + v) / (0.10 * (1.0 - 0.65 * r) + 0.012)) * clamp01(1.0 - r * 1.25) ** 1.2 * 0.65
    diamond = clamp01(1.0 - (ax + ay) / 0.34)
    halo = clamp01(1.0 - r / 0.88) ** 2.0 * 0.58
    alpha = clamp01(max(h_ray, v_ray, d1, d2, diamond, halo))
    heat = clamp01(0.32 + 0.68 * max(diamond, h_ray * (1.0 - 0.35 * ax), v_ray * (1.0 - 0.35 * ay)))
    return heat, alpha


def shield_inside(u, v, grow=0.0):
    """Wide, rounded aerodynamic crest silhouette in -1..1 (v up)."""
    half = 0.96 + grow
    top = 0.84 * math.sqrt(max(0.0, 1.0 - (u / (half * 1.06)) ** 2)) + 0.04 + grow
    if v > top or abs(u) > half:
        return False
    if v >= 0.08:
        return (u / half) ** 2 + ((v - 0.08) / (0.80 + grow)) ** 2 <= 1.0
    depth = (0.08 - v) / (0.98 + grow)
    return depth < 1.0 and abs(u) <= half * (1.0 - depth ** 1.85) ** 0.65


def crest(u, v):
    """Luminous gold-and-white energy English medieval crest (translucent aura, glowing heraldry, zero dark ink)."""
    if not shield_inside(u, v):
        return 0.0, 0.0
    rim = not shield_inside(u * 1.12, (v - 0.05) * 1.12 + 0.05)
    inner_line = not rim and not shield_inside(u * 1.16, (v - 0.05) * 1.16 + 0.05)
    if rim:
        n = math.atan2(v - 0.05, u)
        light = math.cos(n - math.radians(125))
        stud = abs(math.sin(n * 8.0)) ** 12 * 0.22
        return clamp01(0.58 + 0.34 * light + stud), 0.96
    if inner_line:
        return 0.36, 0.72

    # Delicate royal coronet tucked cleanly into the top arch
    if 0.42 <= v <= 0.72 and abs(u) <= 0.32:
        band = 0.44 <= v <= 0.52 and abs(u) <= 0.27
        c_prong = 0.51 <= v <= 0.69 and abs(u) <= 0.065 * (1.0 - (v - 0.51) / 0.24) + 0.016
        s_prong = 0.51 <= v <= 0.64 and abs(abs(u) - 0.19) <= 0.060 * (1.0 - (v - 0.51) / 0.18) + 0.014
        orb = math.hypot(u, v - 0.70) <= 0.034 or math.hypot(abs(u) - 0.20, v - 0.65) <= 0.030
        if band or c_prong or s_prong or orb:
            return clamp01(0.84 + 0.16 * clamp01((v - 0.44) / 0.25)), 0.92

    # Bold flared St. George Cross etched in luminous white-gold light (centered at y = -0.04)
    cy = v + 0.04
    vw = 0.086 + 0.040 * clamp01(abs(cy) / 0.64) ** 1.6
    hw = 0.086 + 0.040 * clamp01(abs(u) / 0.74) ** 1.6
    in_v = abs(u) <= vw and -0.74 <= cy <= 0.36
    in_h = abs(cy) <= hw and abs(u) <= 0.74
    d_boss = abs(u) + abs(cy)
    if d_boss <= 0.175:
        return clamp01(0.76 + 0.24 * (1.0 - d_boss / 0.175)), 0.96
    if in_v or in_h:
        edge = min(abs(u) / vw if in_v else 1.0, abs(cy) / hw if in_h else 1.0)
        return clamp01(0.96 - 0.32 * edge ** 1.8), 0.88 - 0.16 * edge ** 2

    # Glowing heraldic charges cleanly centered in the 4 quarters
    au = abs(u)
    fu, fv = au - 0.46, v - 0.25
    if abs(fu) <= 0.17 and abs(fv) <= 0.16:
        pc = (fu / 0.046) ** 2 + ((fv - 0.025) / 0.115) ** 2 <= 1.0
        ps = ((abs(fu) - 0.076) / 0.050) ** 2 + ((fv + 0.01) / 0.072) ** 2 <= 1.0
        tie = abs(fv + 0.04) <= 0.020 and abs(fu) <= 0.10
        if pc or ps or tie:
            return clamp01(0.78 + 0.20 * clamp01(0.5 + fv * 3.0)), 0.80

    lu, lv = au - 0.35, v + 0.38
    if abs(lu) <= 0.16 and abs(lv) <= 0.16:
        star_d = abs(lu) ** 0.72 + abs(lv) ** 0.72
        if star_d <= 0.23:
            return clamp01(0.96 - 0.35 * (star_d / 0.23)), 0.82

    # Translucent luminous golden energy field with subtle quartered sheen
    r = math.hypot(u, v - 0.05)
    quarter = 0.08 if (u * (v + 0.04)) > 0 else -0.04
    sheen = 0.14 * math.exp(-((u - v + 0.26) / 0.16) ** 2)
    return clamp01(0.62 - 0.22 * r + quarter + sheen), clamp01(0.18 + 0.14 * clamp01(1.0 - r) + sheen * 0.6)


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
    "crest_beam": ((32, 64), beam_core, LIGHT_GOLD, 3),
    "crest_mantle": ((32, 64), beam_mantle, LIGHT_GOLD, 3),
    "crest_vapour": ((32, 64), vapour, LIGHT_GOLD, 3),
    "crest_plume": ((32, 32), plume, GOLD, 3),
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
