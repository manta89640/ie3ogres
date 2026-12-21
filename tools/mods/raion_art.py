"""Textures for らいおん (Raion): electric-infused golden lion coat, blazing amber-electric mane, bold feline face, and sharp crooked lightning."""

import math

from hissatsu_kit import clamp01

LION_PALETTE = [
    (24, 16, 29), (49, 28, 38), (90, 44, 39), (140, 65, 32),
    (181, 82, 24), (214, 98, 16), (239, 132, 16), (247, 157, 24),
    (255, 181, 25), (255, 206, 41), (255, 222, 66), (255, 239, 123),
    (255, 247, 181), (222, 157, 82), (247, 206, 140), (255, 239, 197),
    (33, 65, 90), (8, 132, 181), (8, 197, 239), (74, 230, 255),
    (148, 239, 255), (214, 255, 255), (57, 16, 24), (99, 25, 41),
    (148, 33, 49), (189, 49, 66), (230, 82, 90), (255, 140, 132),
    (255, 181, 148), (115, 74, 74), (206, 222, 230), (255, 255, 247),
]
LION_GOLD = [
    (90, 41, 33), (123, 49, 25), (156, 58, 16), (181, 66, 16),
    (206, 82, 8), (222, 99, 8), (239, 115, 8), (247, 132, 16),
    (247, 148, 16), (255, 165, 16), (255, 181, 25), (255, 197, 33),
    (255, 206, 49), (255, 222, 66), (255, 230, 99), (255, 239, 140),
    (255, 247, 181), (255, 255, 214), (255, 255, 247), (181, 115, 57),
    (214, 148, 74), (239, 181, 99), (255, 206, 132), (255, 222, 165),
    (255, 239, 197), (255, 247, 222), (123, 156, 156), (148, 197, 197),
    (16, 148, 206), (33, 206, 247), (132, 239, 255), (222, 255, 255),
]
LION_MANE = [(0, 0, 0), (247, 132, 16), (255, 197, 25), (255, 230, 90),
             (255, 247, 165), (8, 173, 230), (66, 222, 255), (247, 255, 247)]


def _coat(stroke):
    def fur(x, y):
        ridge = y + 0.24 * x + 2 * math.sin(x * 0.12)
        return round(6 + 8 * clamp01(1 - ridge / 61))

    stroke(fur, (0, 0), (64, 0), (64, 64), (0, 64))
    stroke(15, (0, 0), (57, 0), (29, 8), (37, 4), (12, 12), (19, 8), (0, 15))
    stroke(16, (0, 0), (39, 0), (18, 5), (25, 2), (0, 8))
    stroke(12, (0, 20), (35, 11), (20, 19), (53, 9), (38, 17), (0, 26))
    stroke(7, (0, 32), (29, 23), (19, 30), (50, 19), (29, 31), (32, 27), (5, 36))
    stroke(5, (0, 41), (22, 33), (17, 38), (48, 25), (41, 32), (64, 21),
           (64, 45), (0, 55))
    stroke(3, (0, 45), (33, 37), (26, 42), (64, 29), (64, 50), (0, 54))
    stroke(20, (0, 48), (25, 41), (17, 47), (56, 35), (48, 40), (64, 35), (64, 64), (0, 64))
    stroke(22, (0, 50), (19, 45), (15, 49), (53, 39), (46, 44), (64, 39), (64, 64), (0, 64))
    stroke(24, (0, 54), (31, 46), (24, 51), (64, 42), (64, 64), (0, 64))
    stroke(25, (0, 56), (18, 52), (13, 56), (58, 48), (51, 52), (64, 49), (64, 64), (0, 64))
    stroke(27, (2, 57), (13, 57), (9, 64), (6, 64))
    stroke(31, (6, 57), (12, 57), (8, 64))
    stroke(15, (1, 32), (31, 15), (27, 22), (64, 4), (64, 10), (19, 29), (23, 23))
    stroke(29, (1, 32), (31, 15), (27, 22), (64, 5), (64, 9), (19, 29), (23, 23))
    stroke(31, (2, 32), (29, 17), (25, 24), (64, 6), (64, 8), (21, 27), (25, 21))
    stroke(16, (48, 15), (33, 27), (36, 22), (20, 35), (39, 19), (37, 23))


def _locks(stroke):
    def gold(x, y):
        ridge = 32 + 0.16 * y - 4 * math.sin(y * 0.13)
        light = math.exp(-((x - ridge) / 13) ** 2)
        return min(17, round(2 + 13 * y / 64 + 5 * light))

    stroke(gold, (0, 0), (64, 0), (64, 64), (0, 64))
    stroke(1, (0, 0), (21, 0), (24, 14), (17, 9), (27, 36), (7, 16), (0, 23))
    stroke(5, (0, 0), (18, 16), (11, 5), (24, 17), (28, 40), (0, 28))
    stroke(2, (44, 0), (64, 0), (64, 28), (55, 15), (49, 27))
    stroke(8, (24, 0), (37, 7), (35, 0), (47, 0), (43, 27), (39, 19), (40, 38))
    stroke(12, (29, 0), (38, 12), (37, 7), (44, 4), (39, 24))
    stroke(8, (0, 3), (17, 29), (13, 15), (33, 39), (40, 60), (12, 54))
    stroke(12, (11, 22), (23, 34), (20, 24), (29, 34), (40, 48), (36, 57), (29, 49))
    stroke(11, (64, 4), (53, 24), (52, 15), (46, 39), (34, 53), (55, 45))
    stroke(14, (60, 16), (48, 37), (48, 27), (37, 46), (39, 62), (52, 41))
    stroke(15, (31, 9), (40, 31), (40, 22), (44, 32), (37, 51), (31, 30), (34, 33))
    stroke(16, (24, 32), (36, 45), (35, 39), (39, 53), (47, 40), (40, 64), (30, 64))
    stroke(18, (33, 41), (38, 50), (42, 44), (38, 64))
    stroke(17, (31, 4), (36, 13), (38, 9), (37, 18))
    stroke(16, (13, 26), (24, 37), (25, 34), (33, 45))
    stroke(6, (16, 8), (29, 21), (24, 18), (31, 33))
    stroke(17, (30, 17), (41, 32), (37, 29), (39, 39))
    stroke(29, (40, 30), (49, 16), (48, 21), (59, 9), (46, 26), (47, 21))
    stroke(31, (43, 26), (49, 17), (47, 23), (56, 13), (46, 25), (48, 20))


def _fin(stroke):
    stroke(1, (1, 0), (17, 0), (24, 12), (32, 5), (24, 24), (22, 18),
           (17, 32), (7, 14), (3, 20), (6, 9))
    stroke(2, (4, 0), (15, 0), (21, 13), (26, 8), (19, 25), (17, 32),
           (10, 13), (6, 15), (9, 9))
    stroke(3, (7, 0), (19, 15), (20, 9), (21, 16), (17, 31), (12, 11), (10, 14))
    stroke(4, (12, 7), (17, 16), (18, 13), (17, 28))
    stroke(5, (7, 1), (21, 13), (15, 11), (20, 18), (17, 30), (17, 20), (10, 7), (16, 10))
    stroke(6, (9, 3), (20, 12), (13, 9), (19, 19), (17, 28), (17, 19), (11, 8), (17, 11))
    stroke(7, (9, 3), (19, 12), (12, 9), (18, 19), (17, 26), (17, 19), (11, 8), (17, 11))
    stroke(6, (18, 20), (24, 13), (23, 17), (31, 8), (22, 19), (23, 16))


def _face(stroke):
    stroke(8, (0, 0), (64, 0), (64, 56), (0, 56))
    stroke(10, (0, 0), (40, 0), (40, 14), (27, 8), (16, 10), (0, 6))
    stroke(11, (0, 0), (20, 3), (16, 0), (28, 0), (40, 11), (19, 6))
    stroke(6, (0, 10), (21, 14), (38, 21), (28, 32), (0, 32))
    stroke(4, (0, 15), (13, 17), (31, 22), (34, 30), (26, 25), (11, 23))
    stroke(14, (0, 24), (12, 25), (6, 19), (31, 24), (23, 32), (0, 32))
    stroke(15, (6, 24), (17, 26), (12, 22), (29, 25), (18, 29))
    stroke(3, (36, 17), (35, 25), (39, 32), (29, 32), (31, 21))
    stroke(3, (0, 4), (13, 8), (8, 2), (23, 9), (20, 4), (40, 15), (36, 20), (16, 12))
    stroke(2, (0, 6), (16, 10), (11, 5), (34, 15), (36, 18), (8, 12))
    stroke(0, (0, 8), (13, 11), (9, 7), (26, 13), (38, 18), (34, 21), (36, 29),
           (30, 24), (19, 23), (13, 20), (8, 16), (2, 17), (8, 14))
    stroke(16, (7, 11), (23, 14), (35, 20), (31, 22), (19, 22), (14, 19))
    stroke(18, (9, 12), (23, 15), (34, 20), (29, 22), (19, 21), (14, 18))
    stroke(20, (10, 13), (18, 15), (21, 21), (16, 18))
    stroke(17, (18, 14), (28, 17), (27, 20), (24, 22), (20, 21))
    stroke(19, (18, 16), (27, 18), (25, 21), (22, 22), (19, 20))
    stroke(0, (20, 14), (25, 16), (24, 21), (23, 22), (21, 20))
    stroke(31, (24, 16), (28, 17), (27, 19), (24, 19))
    stroke(21, (10, 13), (18, 15), (19, 19))
    stroke(31, (19, 24), (27, 24), (23, 26))
    stroke(12, (4, 3), (17, 7), (14, 4), (33, 12), (18, 8), (20, 10))
    stroke(10, (40, 15), (40, 28), (36, 21))

    stroke(9, (40, 0), (64, 0), (64, 17), (43, 23), (54, 15), (40, 17))
    stroke(11, (40, 4), (56, 6), (51, 1), (64, 3), (64, 7), (50, 13))
    stroke(5, (40, 15), (53, 19), (50, 14), (64, 20), (64, 32), (40, 32))
    stroke(14, (40, 21), (54, 25), (51, 21), (64, 23), (64, 32), (40, 32))
    stroke(15, (40, 27), (57, 29), (54, 25), (64, 27), (64, 32), (40, 32))

    stroke(13, (0, 32), (32, 32), (32, 56), (0, 56))
    stroke(14, (0, 34), (32, 32), (32, 52), (18, 54), (0, 48))
    stroke(15, (0, 36), (13, 37), (9, 33), (32, 32), (32, 48), (22, 52), (0, 44))
    stroke(31, (5, 38), (24, 35), (32, 38), (28, 44), (13, 46), (18, 43))
    for x, y in ((6, 39), (12, 40), (18, 41), (9, 44), (15, 45), (21, 46)):
        stroke(3, (x-2, y-1), (x+1, y), (x, y+1.5))
    stroke(1, (0, 45), (13, 51), (24, 51), (29, 48), (32, 37), (32, 56), (0, 56))

    stroke(4, (32, 32), (48, 32), (48, 48), (32, 48))
    stroke(10, (33, 40), (34, 36), (37, 33), (43, 33), (46, 35), (47, 41), (44, 46), (36, 47))
    stroke(1, (35, 41), (37, 36), (41, 35), (45, 37), (45, 42), (41, 46), (37, 45))
    stroke(25, (36, 43), (37, 38), (42, 36), (45, 40), (40, 39))
    stroke(14, (34, 45), (38, 41), (38, 44), (43, 42), (41, 48))
    stroke(1, (48, 32), (64, 32), (64, 48), (48, 48))
    stroke(29, (48, 32), (64, 32), (64, 35), (51, 37))
    stroke(2, (48, 35), (58, 36), (63, 34), (64, 36), (58, 38))
    stroke(0, (48, 38), (52, 36), (59, 38), (53, 39), (58, 43), (64, 46), (64, 48), (48, 48))
    stroke(30, (52, 35), (60, 33), (61, 34))
    stroke(23, (32, 48), (64, 48), (64, 56), (32, 56))
    stroke(25, (33, 56), (38, 50), (46, 49), (48, 52), (50, 49), (59, 51), (63, 56))
    stroke(26, (37, 56), (39, 51), (47, 52), (48, 55), (51, 50), (57, 52), (61, 56))
    stroke(27, (38, 55), (44, 52), (47, 54), (44, 53))


def _sheet(size, painter, palette):
    """Paint at four times native resolution and filter in premultiplied colour."""
    scale = 4
    width, height = (k * scale for k in size)
    canvas = bytearray(width * height)

    def stroke(colour, *points):
        edges = list(zip(points, points[1:] + points[:1]))
        rows = [round(y * scale) for _, y in points]
        for row in range(min(rows), max(rows)):
            y = (row + .5) / scale
            cuts = sorted(x0 + (y - y0) * (x1 - x0) / (y1 - y0)
                          for (x0, y0), (x1, y1) in edges if (y0 > y) != (y1 > y))
            for left, right in zip(cuts[::2], cuts[1::2]):
                for col in range(round(left * scale), round(right * scale)):
                    canvas[row * width + col] = colour((col + .5) / scale, y) if callable(colour) else colour

    painter(stroke)
    fin = painter is _fin
    colours = range(1 if fin else 0, len(palette))
    opacity = (0, 13, 22, 26, 28, 29, 30, 31) if fin else [7] * len(palette)
    indices, alphas = [], []
    for y in range(size[1]):
        # The mesh samples the last eight face rows as solid colour swatches.
        if painter is _face and y >= 56:
            indices.extend(x // 2 for x in range(size[0]))
            alphas.extend([7] * size[0])
            continue
        fade = min(1, (y + 3) / 8, (size[1] - y) / 6) if fin else 1
        for x in range(size[0]):
            left, right = max(0, x * scale - 1), min(width, (x + 1) * scale + 1)
            top, bottom = max(0, y * scale - 1), min(height, (y + 1) * scale + 1)
            if painter is _face:
                # Keep the filter inside each panel of the face atlas.
                if y < 32:
                    xs, ys = (40,), (32,)
                elif x < 32:
                    xs, ys = (32,), (32, 56)
                else:
                    xs, ys = (32, 48) if y < 48 else (32,), (32, 48, 56)
                if x in xs:
                    left = x * scale
                if x + 1 in xs:
                    right = (x + 1) * scale
                if y in ys:
                    top = y * scale
                if y + 1 in ys:
                    bottom = (y + 1) * scale
            r = g = b = alpha = 0
            for row in range(top, bottom):
                for i in canvas[row * width + left:row * width + right]:
                    a = opacity[i]
                    red, green, blue = palette[i]
                    r += a * red
                    g += a * green
                    b += a * blue
                    alpha += a
            if alpha:
                rgb = (r / alpha, g / alpha, b / alpha)
                indices.append(min(colours, key=lambda i: math.dist(rgb, palette[i])))
            else:
                indices.append(0)
            alphas.append(round(fade * alpha / ((right - left) * (bottom - top))))
    return indices, alphas


ELEC_CYAN = [
    (0, 96, 235),
    (12, 152, 255),
    (52, 206, 255),
    (124, 236, 255),
    (194, 249, 255),
    (234, 253, 255),
    (250, 255, 255),
    (255, 255, 255),
]

ELEC_GOLD = [
    (218, 150, 0),
    (252, 198, 12),
    (255, 226, 52),
    (255, 240, 114),
    (255, 248, 174),
    (255, 252, 218),
    (255, 254, 240),
    (255, 255, 255),
]

TURF_DUST = [
    (150, 130, 88),
    (186, 168, 122),
    (214, 200, 156),
    (234, 224, 186),
    (246, 240, 214),
    (252, 248, 232),
    (255, 253, 244),
    (255, 255, 255),
]


def paint(size, shader, samples=2):
    """shader(u, v) -> (heat 0..1, alpha 0..1) with u, v in -1..1 (v up); supersampled per texel."""
    width, height = size
    indices, alphas = [], []
    for y in range(height):
        for x in range(width):
            heat_sum = alpha_sum = 0.0
            for sy in range(samples):
                v = 1.0 - 2.0 * (y + (sy + 0.5) / samples) / height
                for sx in range(samples):
                    u = 2.0 * (x + (sx + 0.5) / samples) / width - 1.0
                    h, a = shader(u, v)
                    heat_sum += clamp01(h)
                    alpha_sum += clamp01(a)
            n = samples * samples
            indices.append(min(7, round((heat_sum / n) * 7.0)))
            alphas.append(min(31, round((alpha_sum / n) * 31.0)))
    return indices, alphas


def _hash(x, y):
    v = math.sin(x * 127.1 + y * 311.7) * 43758.5453
    return v - math.floor(v)


def _noise(x, y):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    ux = fx * fx * (3.0 - 2.0 * fx)
    uy = fy * fy * (3.0 - 2.0 * fy)
    a = _hash(ix, iy)
    b = _hash(ix + 1, iy)
    c = _hash(ix, iy + 1)
    d = _hash(ix + 1, iy + 1)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy


def _seg_dist(u, v, x0, y0, x1, y1):
    dx, dy = x1 - x0, y1 - y0
    proj = clamp01(((u - x0) * dx + (v - y0) * dy) / (dx * dx + dy * dy + 1e-6))
    return math.hypot(u - (x0 + proj * dx), v - (y0 + proj * dy))


def _seg_dist_px(u, v, x0, y0, x1, y1, aspect=2.0):
    """Aspect-corrected distance on 32x64 bolt sheets so every kink has crisp uniform pixel thickness."""
    au, av = u, v * aspect
    ax0, ay0 = x0, y0 * aspect
    ax1, ay1 = x1, y1 * aspect
    dx, dy = ax1 - ax0, ay1 - ay0
    proj = clamp01(((au - ax0) * dx + (av - ay0) * dy) / (dx * dx + dy * dy + 1e-6))
    return math.hypot(au - (ax0 + proj * dx), av - (ay0 + proj * dy))


def _crisp_bolt_dist(u, v, seed=0.0):
    """Razor-sharp 4-segment angular anime lightning crack with 2 thin darting side forks (NO accordion worms!)."""
    if seed < 1.5:
        pts = [(0.02, -0.92), (-0.42, -0.44), (0.48, -0.02), (-0.40, 0.48), (0.04, 0.92)]
        forks = [((-0.42, -0.44), (-0.82, -0.10)), ((0.48, -0.02), (0.84, 0.34))]
    else:
        pts = [(-0.04, -0.92), (0.48, -0.38), (-0.44, 0.06), (0.36, 0.52), (-0.06, 0.92)]
        forks = [((0.48, -0.38), (0.84, -0.02)), ((-0.44, 0.06), (-0.84, 0.40))]
    best = 1e9
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        best = min(best, _seg_dist_px(u, v, x0, y0, x1, y1))
    for (x0, y0), (x1, y1) in forks:
        best = min(best, _seg_dist_px(u, v, x0, y0, x1, y1) * 1.28)
    return best


def bolt_shader(seed=0.0):
    """Razor-sharp anime electric crackle: blazing white-hot core + vivid high-contrast electric rim."""
    def fn(u, v):
        if abs(u) > 0.94 or abs(v) > 0.95:
            return 0.0, 0.0
        d = _crisp_bolt_dist(u, v, seed)
        taper = clamp01((0.95 - abs(v)) * 8.0) * clamp01((0.94 - abs(u)) * 6.5)
        core = math.exp(-(d / 0.086) ** 2)
        halo = math.exp(-(d / 0.205) ** 2)
        alpha = clamp01((core * 1.40 + halo * 0.78) * taper)
        heat = clamp01(0.14 + 0.40 * halo + 0.72 * core)
        return heat, alpha
    return fn


def cluster_shader(u, v):
    """Crisp forked static discharge: sharp jagged main crack + 4 thin angular offshoot branches."""
    if abs(u) > 0.94 or abs(v) > 0.95:
        return 0.0, 0.0
    pts = [(-0.08, -0.92), (0.44, -0.42), (-0.36, 0.04), (0.42, 0.46), (-0.06, 0.92)]
    forks = [
        ((0.44, -0.42), (0.84, -0.14)),
        ((-0.36, 0.04), (-0.84, -0.22)),
        ((-0.36, 0.04), (-0.76, 0.42)),
        ((0.42, 0.46), (0.82, 0.72)),
    ]
    d = 1e9
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = min(d, _seg_dist_px(u, v, x0, y0, x1, y1))
    for (x0, y0), (x1, y1) in forks:
        d = min(d, _seg_dist_px(u, v, x0, y0, x1, y1) * 1.22)
    taper = clamp01((0.95 - abs(v)) * 8.0) * clamp01((0.94 - abs(u)) * 6.5)
    core = math.exp(-(d / 0.082) ** 2)
    halo = math.exp(-(d / 0.195) ** 2)
    alpha = clamp01((core * 1.40 + halo * 0.76) * taper)
    heat = clamp01(0.14 + 0.40 * halo + 0.72 * core)
    return heat, alpha


def elec_ring_shader(u, v):
    """Blazing jagged electric thunder-corona shockwave ring."""
    r = math.hypot(u, v)
    if r >= 0.93:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    jagged = 0.095 * math.sin(ang * 9.0) + 0.065 * math.cos(ang * 15.0 + 1.1)
    ring_d = abs(r - (0.60 + jagged))
    core = math.exp(-(ring_d / 0.072) ** 2)
    halo = math.exp(-(ring_d / 0.19) ** 2)
    spokes = (0.5 + 0.5 * math.sin(ang * 14.0)) ** 4 * math.exp(-((r - 0.54) / 0.28) ** 2)
    alpha = clamp01((core * 1.22 + halo * 0.68 + spokes * 0.58) * clamp01((0.93 - r) * 5.5))
    heat = clamp01(0.32 + 0.38 * halo + 0.54 * core + 0.24 * spokes)
    return heat, alpha


def elec_orb_shader(u, v):
    """Intense electric plasma core burst with sharp radial lightning filaments."""
    r = math.hypot(u, v)
    if r >= 0.93:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    fil = (0.5 + 0.5 * math.sin(ang * 10.0 + 3.8 * r)) ** 6 * math.exp(-(r / 0.72) ** 1.6)
    core = math.exp(-(r / 0.28) ** 2)
    glow = math.exp(-(r / 0.58) ** 2) * 0.65
    alpha = clamp01((core * 1.25 + glow + fil * 0.90) * clamp01((0.93 - r) * 5.0))
    heat = clamp01(0.34 + 0.56 * core + 0.42 * fil)
    return heat, alpha


def star_flash_shader(u, v):
    """Blazing 8-point anime electric impact / roar flash."""
    r = math.hypot(u, v)
    if r >= 0.93:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    rays = max(abs(math.cos(ang * 2.0)) ** 8, 0.78 * abs(math.cos(ang * 2.0 + math.pi / 4.0)) ** 10)
    core = math.exp(-(r / 0.26) ** 2)
    flare = rays * math.exp(-(r / 0.72) ** 1.35)
    halo = math.exp(-(r / 0.50) ** 2) * 0.58
    alpha = clamp01((core * 1.20 + flare + halo) * clamp01((0.93 - r) * 5.0))
    heat = clamp01(0.34 + 0.58 * core + 0.42 * flare)
    return heat, alpha


def dust_ring_shader(u, v):
    """Puffy athletic turf-dust / wind shockwave ring for kick-up, launch, paw strikes, and landing."""
    r = math.hypot(u, v)
    if r >= 0.93:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    puffs = 0.09 * math.sin(ang * 7.0) + 0.05 * math.cos(ang * 11.0 + 0.6)
    band = math.exp(-((r - (0.58 + puffs)) / 0.22) ** 2)
    cloud = 0.65 + 0.35 * _noise(u * 4.5 + 2.0, v * 4.5 + 2.0)
    alpha = clamp01(band * cloud * 0.90 * clamp01((0.93 - r) * 4.5))
    heat = clamp01(0.42 + 0.48 * band * cloud)
    return heat, alpha


SPECS = {
    "lion_fur":       ((64, 64), "coat", _coat,  LION_GOLD),
    "lion_mane_core": ((64, 64), "coat", _locks, LION_GOLD),
    "lion_face":      ((64, 64), "coat", _face,  LION_PALETTE),
    "lion_mane":      ((32, 32), "fin",  _fin,   LION_MANE),
    "elec_bolt_a":    ((32, 64), "paint",   bolt_shader(0.0),       ELEC_CYAN),
    "elec_bolt_b":    ((32, 64), "paint",   bolt_shader(2.7),       ELEC_GOLD),
    "elec_cluster":   ((32, 64), "paint",   cluster_shader,         ELEC_CYAN),
    "elec_ring":      ((32, 32), "paint",   elec_ring_shader,       ELEC_CYAN),
    "elec_orb":       ((32, 32), "paint",   elec_orb_shader,        ELEC_CYAN),
    "elec_flash":     ((32, 32), "paint",   star_flash_shader,      ELEC_GOLD),
    "dust_ring":      ((32, 32), "paint",   dust_ring_shader,       TURF_DUST),
}


def build(names):
    from nitro import effectmodel

    out = []
    for name in names:
        size, kind, shader, palette = SPECS[name]
        fmt = effectmodel.FORMAT_A3I5 if kind == "coat" else effectmodel.FORMAT_A5I3
        if kind in ("coat", "fin"):
            indices, alphas = _sheet(size, shader, palette)
        else:
            indices, alphas = paint(size, shader)
        out.append(effectmodel.texture(name, *size, indices, alphas, palette, fmt))
    return out
