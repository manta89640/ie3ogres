"""Supersampled DS textures for デスブルーム."""

import math
import struct
from pathlib import Path

from PIL import Image

from hissatsu_kit import clamp01


DUAL = [(30, 8, 63), (83, 20, 151), (151, 47, 228), (222, 144, 255), (103, 200, 51), (169, 247, 53),
        (224, 255, 127), (255, 255, 228)]
PURPLE = [(18, 6, 48), (48, 18, 93), (78, 36, 142), (119, 63, 188), (159, 111, 222), (208, 156, 254),
          (202, 232, 255), (255, 249, 255)]
FLOWER = [(23, 6, 51), (44, 8, 76), (73, 14, 104), (99, 19, 143), (127, 28, 177), (161, 43, 209),
          (191, 69, 229), (218, 99, 240), (241, 139, 255), (250, 182, 249), (255, 220, 244),
          (69, 110, 23), (141, 191, 22), (203, 241, 45), (255, 251, 108), (255, 255, 218)]
TIP = [(36, 18, 42), (68, 33, 39), (108, 57, 39), (145, 81, 46), (178, 119, 63), (207, 158, 83),
       (231, 198, 115), (248, 246, 169)]
SOIL = [(30, 15, 32), (58, 32, 35), (89, 50, 37), (129, 78, 48), (167, 115, 72), (77, 96, 35), (119, 159, 47), (180, 209, 79)]
DUST = [(43, 24, 49), (69, 44, 75), (96, 68, 99), (119, 92, 119), (144, 116, 140), (174, 150, 163),
        (208, 187, 196), (229, 216, 225)]


def _hash(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def _noise(x, y, px, py, seed):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = _hash(ix % px, iy % py, seed), _hash((ix + 1) % px, iy % py, seed)
    c, d = _hash(ix % px, (iy + 1) % py, seed), _hash((ix + 1) % px, (iy + 1) % py, seed)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy


def fbm(u, v, seed=13, freq=4, octaves=3):
    """Tileable fractal noise; u, v in 0..1."""
    value = norm = 0.0
    amp, f = 1.0, freq
    for octave in range(octaves):
        value += amp * _noise(u * f, v * f, f, f, seed + octave * 19)
        norm += amp
        amp *= 0.5
        f *= 2
    return value / norm


def indexed(name, width, height, indices, palette):
    colours = [sum(((channel * 31 + 127) // 255) << (5 * i) for i, channel in enumerate(rgb)) for rgb in palette]
    return {"name": name, "width": width, "height": height, "format": 3,
            "texels": bytes(a | (b << 4) for a, b in zip(indices[::2], indices[1::2])),
            "palette": struct.pack("<16H", *colours)}


def panorama():
    with Image.open(Path(__file__).with_name("death_bloom_night.png")) as sky:
        if sky.mode != "P" or sky.size != (256, 128):
            raise ValueError("Death Bloom needs a 256×128 indexed sky")
        palette = sky.getpalette()
        colours = [sum(((channel * 31 + 127) // 255) << (5 * j) for j, channel in enumerate(palette[i:i + 3]))
                   for i in range(0, len(palette), 3)]
        return {"name": "db_sky", "width": sky.width, "height": sky.height, "format": 4,
                "texels": sky.tobytes(), "palette": struct.pack("<256H", *colours)}


def witch_fire(x, y):
    u = math.tau * x
    wave = u + 0.24 * math.sin(8 * y + 2 * u) + 0.09 * math.sin(16 * y - u)
    tongue = (0.5 + 0.5 * math.cos(5 * wave - 3 * y + math.sin(3 * u))) ** 1.8
    ridge = 0.60 - 0.12 * math.sin(3 * u + y * 4) - 0.34 * tongue - 0.09 * math.cos(9 * wave + y * 7)
    body = clamp01((y - ridge + 0.08) * 5.5)
    depth = clamp01((y - ridge) * 1.75)
    ember = max(0, math.cos(7 * u + 5 * y)) ** 28 * math.exp(-((y - 0.24 - 0.14 * math.sin(4 * u)) / 0.05) ** 2)
    fade = clamp01((1 - y) * 5.0) * clamp01(y * 9)
    heat = 0.19 + 0.76 * depth ** 0.8 + 0.16 * math.sin(3 * wave) + ember
    return clamp01(heat), fade * clamp01(0.78 * body + 0.25 * depth + ember + 0.20 * math.exp(-abs(y - ridge) * 7))


def paint(width, height, shader, levels, max_alpha, samples=4):
    """shader(x, y) -> (heat 0..1, alpha 0..1) with x, y in 0..1 across the texture (y down)."""
    indices, alphas = [], []
    for py in range(height):
        for px in range(width):
            heat_sum = alpha_sum = 0.0
            for sy in range(samples):
                for sx in range(samples):
                    heat, alpha = shader((px + (sx + 0.5) / samples) / width, (py + (sy + 0.5) / samples) / height)
                    heat_sum += heat * alpha
                    alpha_sum += alpha
            alpha = alpha_sum / samples ** 2
            heat = heat_sum / alpha_sum if alpha_sum > 1e-6 else 0.0
            indices.append(round(clamp01(heat) * (levels - 1)))
            alphas.append(max(0, min(max_alpha, round(clamp01(alpha) * max_alpha))))
    return indices, alphas


BARK = [(170, 246, 76), (39, 19, 39), (65, 34, 43), (89, 48, 41), (130, 71, 45), (171, 106, 61),
        (202, 147, 87), (239, 201, 131), (38, 44, 33), (52, 76, 40), (85, 122, 45), (138, 172, 56),
        (192, 225, 91), (248, 242, 165), (205, 147, 112), (112, 69, 75)]
BARK_GRAIN = [1, 3, 5, 6, 4, 2, 3, 4, 5, 7, 5, 2, 1, 8, 10, 0,
              9, 8, 3, 5, 6, 5, 4, 3, 1, 3, 5, 6, 4, 2, 3, 2]
BARK_EDGE = [-2, 0, 2, 1, 0, -1, -2, 1, 2, 3, 2, 0, -1, 0, 2, 3,
             2, 1, -1, 0, 1, 2, -1, -2, 0, 1, 2, 3, 2, 0, -1, -2]
VEIN_COLUMN = BARK_GRAIN.index(0)


def bark_mask():
    # The first row clamps along the mature wood. Only the growing lip scrolls.
    indices, alphas = [], []
    for y in range(32):
        for x, grain in enumerate(BARK_GRAIN):
            edge = 16 + BARK_EDGE[x] - y
            if grain in (8, 9, 10) and 0 < edge < 5:
                grain += 2
            elif 1 <= grain <= 6 and edge in (1, 2):
                grain += 1
            indices.append(grain)
            alphas.append(7 if edge > 0 else 0)
    return indices, alphas


def tip_bark(x, y):
    u = math.tau * x + 0.24 * math.sin(5 * y + math.tau * x)
    fold = 0.5 + 0.5 * math.cos(6 * u + 2.2 * y)
    crease = (0.5 + 0.5 * math.sin(9 * u - 2 * y)) ** 5
    return clamp01(0.26 + 0.42 * fold - 0.18 * crease + 0.65 * (1 - y) ** 2), 1.0


def petal_atlas(x, y):
    if x >= 0.5:
        u = (x - 0.5) * 2
        flute = math.cos(10 * math.pi * u)
        return (11 + 4 * clamp01(1.1 - y - 0.17 * flute)) / 15, 1
    u = (x - 0.25) * 4
    across = abs(u)
    curl = math.sin(math.pi * y)
    vein = abs(math.sin(13 * (across + 0.46 * y + 0.14 * curl)))
    rib = math.exp(-((u / 0.084) ** 2))
    glint = math.exp(-((y - 0.31 - 0.13 * u * u) / 0.10) ** 2)
    rim = clamp01((across - 0.65) * 5) + clamp01(1 - 8 * y)
    value = 0.62 - 0.66 * y ** 2 + 0.16 * glint + 0.32 * rim + 0.12 * u - 0.16 * (1 - vein) ** 2
    value += rib * (0.23 - 0.36 * y) + 0.035 * math.sin(37 * u + 4 * y)
    return clamp01(value) * 10 / 15, 1


def radial(x, y):
    return math.hypot(x * 2 - 1, y * 2 - 1), math.atan2(y * 2 - 1, x * 2 - 1)


def witch_aura(x, y):
    """Camera-facing jagged radial witch-fire halo: blazing green inner core, licking violet-purple outer tongues."""
    r, a = radial(x, y)
    if r >= 0.98:
        return 0.0, 0.0
    n1 = fbm(x, y, seed=131, freq=4, octaves=3)
    swirl = a + 1.3 * r
    tongues = 0.5 + 0.5 * math.sin(7.0 * swirl + 2.4 * (n1 - 0.5))
    spikes = 0.5 + 0.5 * math.cos(11.0 * a - 2.2 * r + 1.8 * n1)
    reach = 0.41 + 0.39 * (tongues ** 1.35) + 0.16 * (spikes ** 1.4)
    body = clamp01((reach - r) / 0.22)
    edge = clamp01((0.96 - r) / 0.14)
    alpha = body * edge
    if alpha < 0.06:
        return 0.0, 0.0
    depth = clamp01((reach - r) / max(0.22, reach))
    inner_core = clamp01(1.0 - r / 0.48)
    heat = 0.22 + 0.50 * depth + 0.28 * inner_core
    return clamp01(heat), alpha


def glow(x, y):
    r, _ = radial(x, y)
    heat = 1.0 - 0.89 * clamp01(r / 0.95) ** 0.88
    return heat, clamp01(1.0 - r * r) ** 2.4


def ring(x, y):
    r, a = radial(x, y)
    d = (r - 0.77) / 0.084
    glint = max(0, math.cos(5 * a)) ** 16
    rim = math.exp(-d * d)
    echo = math.exp(-((d - 1.43) / 0.51) ** 2) * (0.3 + 0.56 * glint)
    return clamp01(0.68 - 0.39 * d + 0.16 * glint), clamp01(rim + echo + 0.21 * math.exp(-abs(d)))


def sigil(x, y):
    """Witch seal of the nightshade: two violet rings, a five-petalled star glowing green inside, rune dots."""
    r, a = radial(x, y)
    rings = math.exp(-((r - 0.92) / 0.035) ** 2) + math.exp(-((r - 0.78) / 0.025) ** 2)
    runes = 0.0
    if 0.8 < r < 0.9:
        runes = clamp01(1.22 - abs(r - 0.85) * 20 - abs(math.sin(15 * a)) * 1.32)
    petal = abs(math.cos(a * 2.5))
    star_edge = 0.7 * petal ** 0.6
    star = math.exp(-((r - star_edge) / 0.03) ** 2) if r < 0.75 else 0.0
    core = clamp01(1 - r / 0.16)
    inner_fill = 0.35 * clamp01(1 - r / max(0.05, star_edge)) if r < star_edge else 0.0
    alpha = clamp01(max(rings, runes, star, core, inner_fill))
    if alpha <= 0:
        return 0.0, 0.0
    heat = 0.41 if max(rings, runes) >= max(star, core, inner_fill) else 0.62 + 0.38 * max(core, star)
    return heat, alpha


def spark(x, y):
    dx, dy = abs(x * 2 - 1), abs(y * 2 - 1)
    r = math.hypot(dx, dy)
    rays = math.exp(-75 * dx * dy) * clamp01(1 - r)
    core = math.exp(-16 * r * r)
    return 0.33 + 0.67 * clamp01(core + 0.56 * rays), clamp01(1.5 * rays + core)


def loose_petal(x, y):
    fold = math.sin(math.pi * y)
    u = (2 * x - 1) - 0.23 * fold
    width = (0.78 - 0.35 * y) * fold ** 0.65
    if abs(u) > width:
        return 0, 0
    across = u / max(0.001, width)
    if y > 0.85:
        return 0.78 + 0.17 * math.cos(across * 2), 1
    heat = 0.28 + 0.16 * across + 0.20 * fold - 0.18 * y
    return min(0.66, heat + 0.24 * math.exp(-abs(across) * 8) + 0.2 * abs(across) ** 4), 1


def shell(x, y):
    u, v = 3 * x + 0.38 * math.sin(math.tau * y), 3 * y + 0.22 * math.sin(math.tau * x)
    a, b = u % 1, v % 1
    edge = min(a, b, 1 - a, 1 - b, abs(a - b) * 0.7)
    rim = math.exp(-((edge / 0.052) ** 2))
    shine = math.exp(-(((a + b - 0.64) / 0.14) ** 2))
    value = 0.17 + 0.30 * (a > b) + 0.22 * b + 0.62 * rim + 0.26 * shine
    return clamp01(value), 0.4 + 0.47 * rim + 0.13 * shine


CRACK_LINES = [((0.5, 0.5), a, length) for a, length in ((0.3, 0.48), (1.5, 0.42), (2.6, 0.5), (3.9, 0.44), (5.0, 0.47))]


def crack(x, y):
    """Branching fracture lines from the centre: bright green-white core, violet glow."""
    best = 9.0
    for (cx, cy), angle, length in CRACK_LINES:
        px, py = cx, cy
        for step in range(6):
            bend = angle + 0.5 * math.sin(step * 2.1 + angle * 3)
            nx, ny = px + math.cos(bend) * length / 6, py + math.sin(bend) * length / 6
            best = min(best, _segment_distance(x, y, px, py, nx, ny))
            if step == 3:
                fx, fy = nx + math.cos(bend + 0.9) * 0.12, ny + math.sin(bend + 0.9) * 0.12
                best = min(best, _segment_distance(x, y, nx, ny, fx, fy))
            px, py = nx, ny
    core = math.exp(-(best / 0.014) ** 2)
    halo = math.exp(-(best / 0.06) ** 2)
    return 0.29 + 0.71 * core, clamp01(core + 0.68 * halo)


def _segment_distance(x, y, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    u = clamp01(((x - ax) * dx + (y - ay) * dy) / max(1e-9, dx * dx + dy * dy))
    return math.hypot(x - ax - u * dx, y - ay - u * dy)


def shard(x, y):
    u, v = x, y
    inside = v > 0.08 and abs(u - 0.5) < 0.42 * (v - 0.08) / 0.92 + 0.02
    if not inside:
        return 0.0, 0.0
    edge = abs(abs(u - 0.5) - 0.42 * (v - 0.08) / 0.92) < 0.08 or v > 0.9
    face = 0.24 + 0.22 * v + 0.27 * (u > 0.51 - 0.12 * v)
    bevel = 0.22 * math.exp(-abs(u - 0.51 + 0.12 * v) * 32)
    return (1.0 if edge else face + bevel), (1.0 if edge else 0.76)


def debris(x, y):
    r, a = radial(x, y)
    edge = 0.72 + 0.2 * math.sin(a * 3 + 1) + 0.08 * math.sin(a * 7)
    if r > edge:
        return 0.0, 0.0
    grain = fbm(x, y, seed=3, freq=4, octaves=2)
    if y < 0.22 + 0.11 * math.sin(x * 12):
        return 0.76 + 0.24 * grain, 1
    return 0.07 + 0.33 * grain + 0.21 * (y < 0.45 + 0.2 * x), 1


# ---------------------------------------------------------------- catalogue

def flame(x, y):
    a, b = math.tau * x, math.tau * y
    warp = a + 0.39 * math.sin(b - a) + 0.17 * math.sin(2 * a + 2 * b)
    plume = math.cos(3 * warp + b + 0.8 * math.sin(b))
    split = math.sin(5 * warp - 2 * b)
    heat = 0.37 + 0.26 * plume + 0.14 * split + 0.26 * math.sin(b + math.sin(2 * warp))
    return clamp01(0.25 + 0.78 * heat), clamp01(heat * 1.6 - 0.12)


def crown(x, y):
    u = x * math.tau
    tip = (1 - abs(math.sin(u * 3 + 0.14 * math.sin(y * 5)))) ** 2
    d = y - 0.55 + tip * (0.35 + 0.13 * math.sin(u)) + 0.08 * math.sin(3 * u)
    rim = math.exp(-((d / 0.05) ** 2))
    return clamp01(0.32 + 0.57 * rim + 0.48 * tip), clamp01(0.9 * rim + 0.53 * math.exp(-abs(d) * 6)) * clamp01((1-y)*6)


def bolt(x, y):
    axis = 0.5 + 0.16 * math.sin(y * 12) + 0.055 * math.sin(y * 32) + 0.04 * math.cos(y * 63)
    d = abs(x - axis)
    for side, start in ((1, 0.33), (-1, 0.62)):
        t = y - start
        if 0.0 < t < 0.22:
            branch = 0.5 + 0.16 * math.sin(start * 12) + side * (1.55 * t + 0.04 * math.sin(t * 53))
            d = min(d, abs(x - branch) + 0.046 * t / 0.22)
    return 0.24 + 0.76 * math.exp(-((d / 0.055) ** 2)), math.exp(-d * 10) * clamp01(min(x, y, 1-x, 1-y) * 10)


def dust(x, y):
    r, a = radial(x, y)
    wisps = fbm(x, y, seed=51, freq=6) - 0.5
    edge = r - 0.67 + 0.12 * math.sin(6 * a + r * 2) - 0.55 * wisps
    heat = 0.29 + 0.36 * (1 - y) + 0.5 * wisps + 0.25 * math.exp(-abs(edge) * 18)
    return heat, clamp01(0.41 - edge * 2) * clamp01(3.5 * (1 - r)) * clamp01(0.7 + wisps)


PAINTED = {
    "db_flame": (32, 32, flame, DUAL),
    "db_bolt": (32, 32, bolt, DUAL),
    "db_crown": (32, 32, crown, DUAL),
    "db_dust": (32, 32, dust, DUST),
    "db_tip": (32, 32, tip_bark, TIP),
    "db_wisp": (64, 64, witch_fire, DUAL),
    "db_petal": (64, 32, petal_atlas, FLOWER),
    "db_glow": (32, 32, glow, DUAL),
    "db_aura": (64, 64, witch_aura, DUAL),
    "db_ring": (64, 64, ring, DUAL),
    "db_sigil": (64, 64, sigil, DUAL),
    "db_spark": (32, 32, spark, DUAL),
    "db_leaf": (16, 16, loose_petal, FLOWER),
    "db_shell": (32, 32, shell, PURPLE),
    "db_crack": (32, 32, crack, DUAL),
    "db_shard": (16, 16, shard, PURPLE),
    "db_debris": (16, 16, debris, SOIL),
}

def ramp(stops):
    colours = []
    for i in range(32):
        f = i * (len(stops) - 1) / 31
        j = min(int(f), len(stops) - 2)
        colours.append(tuple(round(a + (b - a) * (f - j)) for a, b in zip(stops[j], stops[j + 1])))
    return colours


def build(names):
    from nitro import effectmodel

    out = []
    for name in names:
        if name == "db_sky":
            out.append(panorama())
        elif name == "db_bark":
            out.append(effectmodel.texture(name, 32, 32, *bark_mask(), BARK, effectmodel.FORMAT_A3I5))
        else:
            width, height, shader, stops = PAINTED[name]
            if name in ("db_petal", "db_tip"):
                indices, _ = paint(width, height, shader, 16, 1)
                out.append(indexed(name, width, height, indices, stops if len(stops) == 16 else ramp(stops)[::2]))
            elif name in ("db_glow", "db_spark", "db_dust", "db_ring"):
                indices, alphas = paint(width, height, shader, 8, 30)
                out.append(effectmodel.texture(name, width, height, indices, alphas, stops))
            else:
                indices, alphas = paint(width, height, shader, 32, 7)
                out.append(effectmodel.texture(name, width, height, indices, alphas, ramp(stops), effectmodel.FORMAT_A3I5))
    return out
