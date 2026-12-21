"""Morpho butterflies and fate-flip effects for わがあしもとへ."""

import math

from hissatsu_kit import clamp01
from nitro import effectmodel

MORPHO_PAL = [
    (8, 8, 8), (16, 16, 24), (33, 25, 25), (41, 41, 49),
    (57, 57, 66), (74, 74, 82), (33, 41, 74), (25, 57, 107),
    (41, 82, 123), (41, 107, 148), (66, 132, 165), (99, 156, 181),
    (25, 57, 140), (16, 82, 181), (16, 107, 206), (8, 132, 222),
    (16, 156, 222), (41, 165, 230), (58, 181, 230), (82, 189, 239),
    (107, 206, 239), (132, 214, 247), (165, 230, 247), (197, 239, 247),
    (99, 99, 90), (132, 132, 115), (165, 165, 140), (197, 197, 165),
    (230, 222, 165), (247, 239, 206), (247, 247, 230), (230, 255, 255),
]

MORPHO_GLOW_RAMP = [
    (6, 18, 56),
    (14, 48, 128),
    (22, 92, 200),
    (36, 146, 244),
    (74, 196, 255),
    (138, 228, 255),
    (204, 246, 255),
    (250, 255, 255),
]

FATE_VEIL_RAMP = [
    (4, 6, 20),
    (8, 14, 38),
    (14, 26, 64),
    (22, 42, 96),
    (34, 66, 136),
    (52, 98, 178),
    (86, 142, 218),
    (136, 188, 244),
]

TURF_DUST_RAMP = [
    (58, 54, 44),
    (86, 82, 68),
    (116, 112, 94),
    (146, 144, 124),
    (176, 174, 154),
    (204, 202, 184),
    (228, 226, 214),
    (246, 245, 238),
]


def _hash2(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def _vnoise(x, y, px, py, seed):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    ux, uy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    x0, x1 = ix % px, (ix + 1) % px
    y0, y1 = iy % py, (iy + 1) % py
    a = _hash2(x0, y0, seed)
    b = _hash2(x1, y0, seed)
    c = _hash2(x0, y1, seed)
    d = _hash2(x1, y1, seed)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy


def fbm(u, v, seed=17, freq_x=4, freq_y=4, octaves=3):
    val = norm = 0.0
    a = 1.0
    fx, fy = freq_x, freq_y
    for o in range(octaves):
        val += a * _vnoise((u * 0.5 + 0.5) * fx, (v * 0.5 + 0.5) * fy, fx, fy, seed + o * 23)
        norm += a
        a *= 0.5
        fx *= 2
        fy *= 2
    return val / norm


def paint_a5i3(size, shader, samples=3, max_alpha=29):
    """shader(u, v) -> (heat 0..1, alpha 0..1) with u, v in -1..1 (v up)."""
    width, height = size
    indices, alphas = [], []
    for y in range(height):
        for x in range(width):
            heat_sum = alpha_sum = 0.0
            for sy in range(samples):
                for sx in range(samples):
                    u = ((x + (sx + 0.5) / samples) / width) * 2.0 - 1.0
                    v = 1.0 - ((y + (sy + 0.5) / samples) / height) * 2.0
                    heat, alpha = shader(u, v)
                    heat_sum += heat * alpha
                    alpha_sum += alpha
            alpha = alpha_sum / (samples * samples)
            heat = heat_sum / alpha_sum if alpha_sum > 1e-6 else 0.0
            indices.append(max(0, min(7, round(clamp01(heat) * 7))))
            alphas.append(max(0, min(max_alpha, round(clamp01(alpha) * max_alpha))))
    return indices, alphas


def morpho_wing_texture(name="morpho_wing", size=64):
    """Paint at four times native resolution, then resolve to A3I5."""
    samples = 4
    width = size * samples
    scale = width / 64
    paint = [None] * (width * width)

    def sheen(x, y, offset):
        span = math.hypot(x, (y - 32) * 1.12)
        distance = span - 22 + offset + 1.6 * math.sin(0.22 * y)
        light = 5 * math.exp(-(distance / 6.8) ** 2) + 5 * math.exp(-(distance / 20) ** 2)
        return MORPHO_PAL[12 + round(light)]

    def margin(x, y):
        return MORPHO_PAL[1 if x > 4 and math.hypot(x, y - 32) < 32 else 2]

    def fill(colour, *points):
        for _ in range(2):
            curve = []
            for (x, y), (u, v) in zip(points, points[1:] + points[:1]):
                curve.extend(((0.8 * x + 0.2 * u, 0.8 * y + 0.2 * v), (0.2 * x + 0.8 * u, 0.2 * y + 0.8 * v)))
            points = curve
        edges = list(zip(points, points[1:] + points[:1]))
        rows = [round(y * scale) for _, y in points]
        for row in range(min(rows), max(rows)):
            y = (row + 0.5) / scale
            cuts = sorted(x0 + (y - y0) * (x1 - x0) / (y1 - y0)
                          for (x0, y0), (x1, y1) in edges if (y0 > y) != (y1 > y))
            for left, right in zip(cuts[::2], cuts[1::2]):
                for col in range(round(left * scale), round(right * scale)):
                    x = (col + 0.5) / scale
                    paint[row * width + col] = colour(x, y) if callable(colour) else MORPHO_PAL[colour]

    def cell(offset, *points):
        fill(lambda x, y: sheen(x, y, offset), *points)

    # Hindwing
    fill(margin, (2, 31), (29, 30), (38, 34), (42, 38), (43, 42), (42, 46),
         (40, 48), (39, 52), (36, 55), (33, 56), (30, 59), (26, 60),
         (23, 60), (19, 62), (15, 62), (12, 60), (8, 59), (5, 56), (2, 48))
    cell(-2, (4, 34), (28, 34), (37, 37), (39, 40), (36, 42), (27, 40))
    cell(0, (3, 34), (26, 41), (36, 44), (34, 47), (31, 49), (24, 46))
    cell(2, (3, 34), (23, 47), (29, 50), (27, 53), (23, 55), (18, 51))
    cell(1, (3, 35), (16, 51), (21, 56), (17, 57), (14, 56), (10, 49))
    cell(-2, (3, 36), (9, 51), (12, 55), (9, 55), (6, 52))

    # Forewing
    fill(margin, (1, 28), (14, 16), (23, 10), (35, 4), (45, 1), (51, 1),
         (54, 3), (55, 7), (54, 12), (53, 14), (53, 18), (51, 21),
         (50, 25), (46, 28), (44, 31), (40, 33), (33, 35), (23, 35), (3, 33))
    cell(0, (2, 29), (16, 16), (26, 10.5), (36, 7), (42, 6), (34, 10), (22, 17))
    cell(2, (2, 30), (22, 17.5), (30, 13.5), (31, 18), (28, 21), (16, 25))
    cell(1, (31, 13), (40, 8), (45, 8), (44, 13), (33, 17))
    cell(0, (32, 19), (45, 14), (46, 20), (40, 21), (30, 22))
    cell(-2, (3, 31), (28, 22), (38, 23), (45, 21.5), (43, 26.5), (36, 27), (22, 27))
    cell(1, (2, 32), (21, 28.5), (40, 28), (36, 32), (28, 33), (17, 33))

    fill(31, (14, 21), (19, 17), (24, 15), (20, 18))
    fill(31, (17, 24), (22, 20), (26, 19), (23, 22))
    fill(31, (18, 26), (26, 24), (23, 26))
    fill(31, (16, 30), (22, 29), (20, 31))
    fill(31, (13, 42), (19, 45), (18, 47))
    fill(31, (9, 45), (14, 50), (12, 50))
    spots = [
        (48, 6, 3, 2), (49, 12, 2, 2), (49, 18, 1.5, 1.5), (46, 24, 1.5, 1.5),
        (41, 29, 1.5, 1), (40.5, 42, 1.7, 1.6), (36.5, 49, 1.7, 1.7), (30, 55, 1.5, 1.5),
        (22, 58, 1.5, 1.2), (15, 59, 1.2, 1.1),
    ]
    for x, y, w, h in spots:
        fill(29 if y < 30 else 28,
             (x - w, y), (x, y - h), (x + w, y - h), (x + w, y), (x, y + h), (x - w, y + h))

    # Thorax, abdomen and antenna
    fill(0, (0, 23), (2, 23), (3, 26), (2, 28), (4, 31), (3, 38), (2, 45), (1, 51), (0, 52))
    fill(1, (0, 39), (2, 39), (1, 46), (0, 49))
    fill(5, (1, 24), (2, 24), (2, 26), (1, 26))
    fill(2, (0, 28), (2, 30), (2, 35), (0, 39))
    fill(5, (0, 29), (1, 31), (1, 34), (0, 36))
    fill(0, (1, 24), (3, 16), (10, 7), (14, 5), (14, 8), (11, 9), (5, 17), (3, 25))

    # Overlap the filter by one sample and average colour only over covered samples.
    indices, alphas = [], []
    for y in range(0, width, samples):
        for x in range(0, width, samples):
            colours = []
            left, right = max(0, x - 1), min(width, x + samples + 1)
            top, bottom = max(0, y - 1), min(width, y + samples + 1)
            for row in range(top, bottom):
                start = row * width
                colours.extend(c for c in paint[start + left:start + right] if c is not None)
            alphas.append(round(7 * len(colours) / ((right - left) * (bottom - top))))
            if not colours:
                indices.append(0)
                continue
            r, g, b = (sum(channel) / len(colours) for channel in zip(*colours))
            indices.append(min(range(len(MORPHO_PAL)), key=lambda i: math.dist(MORPHO_PAL[i], (r, g, b))))
    return effectmodel.texture(name, size, size, indices, alphas, MORPHO_PAL, fmt=effectmodel.FORMAT_A3I5)


def butterfly_wing_mesh(side, span=2.55, chord=3.45):
    """Hinge at x=0, with the head toward +Z and the right wing toward +X."""
    cols, rows = 4, 4
    polys = []

    def pt(iu, iv):
        u = iu / cols        # 0 at thorax hinge -> 1 at outer tip
        v = iv / rows        # 0 at front (forewing) -> 1 at back (hindwing)
        x = side * u * span
        z = (0.5 - v) * chord
        # Graceful swept-wing 3D camber + subtle upward forewing tip flare
        y = 0.16 * math.sin(math.pi * u) + 0.10 * u * (1.0 - v)
        return (x, y, z), (u, v), (1.0, 1.0, 1.0)

    for j in range(rows):
        for i in range(cols):
            p00 = pt(i, j)
            p10 = pt(i + 1, j)
            p11 = pt(i + 1, j + 1)
            p01 = pt(i, j + 1)
            if side > 0:
                polys.append([p00, p10, p11, p01])
            else:
                polys.append([p10, p00, p01, p11])

    bw = 0.11 * side
    bh = 0.13
    z_head, z_mid, z_tail = 0.13 * chord, 0.04 * chord, -0.30 * chord
    uv_body = (0.02, 0.48)
    dark = (0.72, 0.76, 0.88)
    top_col = (0.95, 0.98, 1.0)
    polys.append([
        ((0.0, bh, z_head), uv_body, top_col),
        ((bw, 0.0, z_mid), uv_body, dark),
        ((0.0, -bh, z_mid), uv_body, dark),
        ((0.0, 0.0, z_head), uv_body, dark),
    ])
    polys.append([
        ((0.0, bh, z_mid), uv_body, top_col),
        ((bw, 0.0, z_mid), uv_body, dark),
        ((0.0, 0.0, z_tail), uv_body, dark),
        ((0.0, -bh * 0.7, z_mid), uv_body, dark),
    ])
    return polys


# ---------------------------------------------------------------- atmospheric & ground VFX textures

def _fate_veil_shader(u, v):
    """Translucent twilight-indigo fate-flip vignette: deeper around outer edge, clear soft halo at center."""
    r = math.hypot(u, v)
    edge = clamp01((r - 0.15) / 0.85)
    swirl = fbm(u * 0.9, v * 0.9, seed=31, freq_x=4, freq_y=4, octaves=3)
    heat = clamp01(0.18 + 0.42 * (1.0 - edge) + 0.25 * swirl)
    alpha = clamp01(0.55 + 0.42 * edge)
    return heat, alpha


def _fate_ring_shader(u, v):
    """Crisp iridescent blue-white destiny-ripple ring with double thin inner shimmer."""
    r = math.hypot(u, v)
    outer = math.exp(-((r - 0.78) / 0.075) ** 2)
    inner = 0.65 * math.exp(-((r - 0.60) / 0.045) ** 2)
    ang = math.atan2(v, u)
    ripple = 0.85 + 0.15 * math.sin(ang * 8.0)
    a = clamp01((outer + inner) * ripple) * clamp01((0.98 - r) / 0.08)
    heat = clamp01(0.35 + 0.65 * outer + 0.25 * inner)
    return heat, a


def _morpho_glow_shader(u, v):
    """Soft radial iridescent cyan-blue ethereal glow."""
    r = math.hypot(u, v)
    if r >= 0.96:
        return 0.0, 0.0
    fall = (1.0 - r / 0.96) ** 2.1
    heat = clamp01(0.20 + 0.80 * (1.0 - r / 0.96) ** 1.3)
    return heat, fall


def _morpho_mote_shader(u, v):
    """Sparkling 4-point butterfly-scale starlight mote."""
    r = math.hypot(u, v)
    if r >= 0.95:
        return 0.0, 0.0
    core = math.exp(-(r / 0.26) ** 2)
    cross = (
        math.exp(-(abs(u) / 0.11) ** 2) * math.exp(-(abs(v) / 0.72) ** 2)
        + math.exp(-(abs(v) / 0.11) ** 2) * math.exp(-(abs(u) / 0.72) ** 2)
    )
    a = clamp01(core + 0.82 * cross) * clamp01((0.95 - r) / 0.12)
    heat = clamp01(0.45 + 0.55 * core + 0.30 * cross)
    return heat, a


def _turf_dust_shader(u, v):
    """Soft grounded stadium turf dust puff."""
    r = math.hypot(u, v)
    if r >= 0.94:
        return 0.0, 0.0
    n = fbm(u * 1.1, v * 1.1, seed=53, freq_x=4, freq_y=4, octaves=3)
    body = clamp01((0.88 - r + 0.22 * (n - 0.45)) / 0.52)
    a = (body ** 1.4) * clamp01((0.94 - r) / 0.16)
    heat = clamp01(0.35 + 0.45 * n + 0.25 * (1.0 - r))
    return heat, a


def build_textures(names):
    """Build requested textures for any effect pac."""
    out = []
    for name in names:
        if name == "morpho_wing":
            out.append(morpho_wing_texture("morpho_wing", size=64))
        elif name == "fate_veil":
            idx, alp = paint_a5i3((32, 32), _fate_veil_shader, samples=2, max_alpha=26)
            out.append(effectmodel.texture(name, 32, 32, idx, alp, FATE_VEIL_RAMP))
        elif name == "fate_ring":
            idx, alp = paint_a5i3((64, 64), _fate_ring_shader, samples=3, max_alpha=30)
            out.append(effectmodel.texture(name, 64, 64, idx, alp, MORPHO_GLOW_RAMP))
        elif name == "morpho_glow":
            idx, alp = paint_a5i3((32, 32), _morpho_glow_shader, samples=2, max_alpha=28)
            out.append(effectmodel.texture(name, 32, 32, idx, alp, MORPHO_GLOW_RAMP))
        elif name == "morpho_mote":
            idx, alp = paint_a5i3((32, 32), _morpho_mote_shader, samples=3, max_alpha=31)
            out.append(effectmodel.texture(name, 32, 32, idx, alp, MORPHO_GLOW_RAMP))
        elif name == "turf_dust":
            idx, alp = paint_a5i3((32, 32), _turf_dust_shader, samples=2, max_alpha=25)
            out.append(effectmodel.texture(name, 32, 32, idx, alp, TURF_DUST_RAMP))
        else:
            raise ValueError(f"unknown texture {name}")
    return out
