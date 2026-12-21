"""Rose masonry, spirit anatomy and spirit fire for コンストラクションマン."""

import math

import castle_wall_art as stone
from hissatsu_kit import clamp01
from nitro import effectmodel

ROSE = [
    (165, 74, 148),
    (183, 87, 161),
    (203, 100, 175),
    (216, 106, 178),
    (234, 110, 177),
    (246, 116, 181),
    (252, 133, 193),
    (255, 145, 198),
    (255, 154, 198),
    (255, 163, 205),
    (255, 176, 214),
    (255, 192, 223),
    (255, 210, 233),
    (255, 224, 240),
    (255, 243, 250),
    (255, 255, 255),
]
INK = (0.68, 0.24, 0.54)
COPPER = (0.81, 0.32, 0.09)
WHITE = (1, 1, 1)
FIRE = [
    (129, 12, 105),
    (203, 19, 126),
    (249, 40, 148),
    (255, 79, 160),
    (255, 133, 191),
    (255, 187, 213),
    (255, 231, 223),
    (255, 255, 249),
]


def masonry():
    def brick(x, y):
        row, v = divmod(y, 32)
        col, u = divmod(x + (row % 2) * 32, 64)
        seed = int(row * 2 + col % 2)
        wear = stone._vnoise(x / 8, y / 4, 16, 32, 33)
        cloud = stone._vnoise(x / 16, y / 16, 8, 8, 42)
        grain = stone._vnoise(x / 4, y / 2, 32, 64, 107)
        brush = stone._vnoise(u / 14, (v + 0.18 * u + wear * 3) / 3, 8, 16, seed + 52)
        face = (8.4, 10, 11.3, 8.8, 10.6, 9.2, 8.1, 10.8)[seed]
        tone = face - 0.075 * v + 6 * (cloud - 0.5) + 4 * (wear - 0.5) + 3 * (brush - 0.5) + 1.4 * (grain - 0.5)
        edge = min(u, 64 - u, v, 32 - v)
        bevel = min(u, v) < min(64 - u, 32 - v)
        corner = min(u, 64 - u) + min(v, 32 - v)
        chip = max(0, wear - 0.62) * 12 + max(0, grain - 0.74) * 6 + max(0, 5 - corner) * 0.55
        edge -= chip
        if edge < 1.45:
            return 0.35 + 0.9 * cloud
        if edge < 3.9:
            return 13.2 + 2 * grain if bevel else 2.7 + 2 * wear
        if edge < 5.1 and bevel:
            tone += 2.1
        if seed in (0, 3, 4, 7):
            depth = v if seed % 2 else 32 - v
            line = u - (12 + seed * 5) + depth * 0.69 + abs(depth - 6) * 0.52 + math.sin(depth * 0.64)
            if depth < 14 and abs(line) < (14 - depth) * 0.15:
                tone += 3.8 if line > 0 else -4.6
        return tone

    pixels = []
    for y in range(128):
        for x in range(128):
            value = sum(brick(x + dx, y + dy) for dx in (0.25, 0.75) for dy in (0.25, 0.75)) / 4
            pixels.append(round(max(0, min(14, value))))
    pixels[0] = 15
    return stone.pltt16_texture("masonry", 128, 128, pixels, ROSE)


def aura(u, v):
    a = math.atan2(u, v)
    r = math.hypot(u, v)
    tongues = (0.5 + 0.5 * math.cos(a * 13 + 3 * math.sin(a * 5) + 6 * r)) ** 3
    edge = 0.66 + 0.14 * tongues + 0.055 * math.sin(23 * a + 3 * r) + 0.04 * math.sin(7 * a)
    d = (r - edge) * 10
    hot = math.exp(-d * d) + 0.6 * math.exp(-((d + 1.4) ** 2))
    return clamp01(hot + 0.19), clamp01(0.95 * hot + 0.65 * math.exp(-0.24 * d * d) + 0.16 * (1 - r))


def flare(u, v):
    r = math.hypot(u, v)
    a = math.atan2(u, v)
    light = math.exp(-r * r * 6) + (0.45 + 0.28 * math.cos(17 * a)) * (1 - r) ** 2
    light += 0.93 * math.exp(-min(abs(u), abs(v)) * 22) * max(0, 1 - r)
    return clamp01(light * 1.6), clamp01(light * 1.8) * clamp01((1 - r) * 6)


def mote(u, v):
    r = math.hypot(u, v)
    core = math.exp(-r * r * 31)
    glow = math.exp(-r * r * 4)
    ray = math.exp(-28 * min(abs(u), abs(v))) * clamp01(1 - r)
    return clamp01(0.28 * glow + 1.25 * core + ray), clamp01(1.24 * glow + ray) * clamp01(5 * (1 - r))


def motes():
    mesh = stone.build_billboard_quad()
    for x, y, size in [(0.85, 0.64, 0.48), (-0.44, 1.21, 0.31)]:
        mesh.append([((p[0] + x, p[1] + y, 0), uv, rgb) for p, uv, rgb in stone.build_billboard_quad(size)[0]])
    return mesh


def textures(names):
    out = []
    for name in sorted(set(names)):
        if name == "gold":
            out.append(stone.pltt16_texture(name, 8, 8, [0] * 64, [(255, 255, 255)]))
        elif name == "masonry":
            out.append(masonry())
        elif name in ("aura", "flare", "mote"):
            size = 128 if name == "aura" else 64
            idx, alpha = stone.paint_a5i3(
                (size, size), {"aura": aura, "flare": flare, "mote": mote}[name], samples=2
            )
            out.append(effectmodel.texture(name, size, size, idx, alpha, FIRE))
        else:
            out.extend(stone.build_textures([name]))
    return out


def face(points, color, shade=1, top=1, uv=None):
    poly = []
    for i, p in enumerate(points):
        light = shade if i < 2 else top
        poly.append((p, uv[i] if uv else (0.004, 0.004), tuple(c * light for c in color)))
    return poly


def block(x, y, z, w, h, d, bevel):
    def rim(level, scale):
        a, b, c = w * 0.5 * scale, d * 0.5 * scale, bevel * scale
        return [
            (x + i, y + level, z + j)
            for i, j in (
                (-a + c, b),
                (a - c, b),
                (a, b - c),
                (a, -b + c),
                (a - c, -b),
                (-a + c, -b),
                (-a, -b + c),
                (-a, b - c),
            )
        ]

    lower, upper = rim(-h / 2, 1), rim(h / 2, 1)
    mesh = []
    for i, light in enumerate((1, 0.84, 0.68, 0.58, 0.55, 0.64, 0.79, 0.94)):
        j = (i + 1) % 8
        width = math.dist(lower[i], lower[j])
        u, v = max(0.08, width / 14), max(1, round(h / 4)) * 0.25
        uv = [(0, v), (u, v), (u, 0), (0, 0)]
        mesh.append(face([lower[i], lower[j], upper[j], upper[i]], WHITE, light * 0.89, light, uv))
    for ring, bright in ((lower, 0.55), (upper, 1)):
        for i in (1, 3, 5):
            points = [ring[0], *ring[i : i + 3]]
            uv = [((px - x + w / 2) / 14, (pz - z + d / 2) / 16) for px, _, pz in points]
            mesh.append(face(points, WHITE, bright, bright, uv))
    return mesh


def sculpt(rings, sides=8, tiles=2, strength=1, chest=False):
    """Cross sections are height, radii, depth offset, light and lateral offset."""
    mesh = []
    last = None
    for y, w, d, z, light, *shift in rings:
        row = []
        for i in range(sides + 1):
            a = i * math.tau / sides
            x, front = math.sin(a), math.cos(a)
            bulge = 0
            if chest and front > 0:
                bulge = math.sin(abs(a) * 2) ** 2 * (3.4 if y in (6, 10) else 1.5)
            pos = (x * w + (shift[0] if shift else 0), y, z + d * front + bulge)
            rim = max(0, 1 - abs(front) * 2.1)
            tone = light * strength * (0.88 + 0.09 * front - 0.11 * x + 0.16 * rim)
            color = (min(1, 0.63 + 0.54 * tone), min(1, 0.21 + 0.81 * tone), min(1, 0.53 + 0.57 * tone))
            row.append((pos, (tiles * i / sides + 0.125, -y / 20), color))
        if last:
            for i in range(sides):
                mesh.append([last[i], last[i + 1], row[i + 1], row[i]])
        last = row
    return mesh


def head():
    mesh = sculpt(
        [
            (-8, 4, 4, 1.8, 0.78),
            (-6, 6.3, 5.7, 1, 0.86),
            (-2, 7.7, 6, 0.6, 0.99),
            (2, 7.9, 6, 0.6, 0.82),
            (6, 8.2, 6.9, 0, 1.08),
            (9, 7.6, 6, -0.5, 1.13),
        ],
        12,
        2.5,
    )
    mesh += block(0, 8, -0.5, 14.7, 3, 11.4, 2.4)
    for side in (-1, 1):
        mesh += block(side * 7.4, 0.6, -0.7, 3.3, 6.8, 6, 1)
    return mesh


def features():
    mesh = []

    def carve(points, tint, light=1, top=1):
        uv = [(0.14 + x / 16, 0.21 - y / 14) for x, y, z in points]
        mesh.append(face(points, tint, light, top, uv))

    def detail(points, color):
        mesh.append(face(points, color))

    carve([(-1.8, -2.5, 10.2), (1.8, -2.5, 10.2), (0.9, 2.7, 8.7), (-0.9, 2.7, 8.7)], WHITE, 0.9, 1)
    detail([(-1.8, -2.5, 10.2), (1.8, -2.5, 10.2), (1.5, -3.1, 7.5), (-1.5, -3.1, 7.5)], (0.78, 0.33, 0.57))
    for side in (-1, 1):

        def plane(*points, side=side):
            return [(x * side, y, z) for x, y, z in points]

        carve(plane((1.8, -2.5, 10.2), (2.4, -2.5, 7.6), (1.3, 2, 7.4), (0.9, 2.7, 8.7)), (0.89, 0.69, 0.89))
        detail(plane((1.9, 0.12, 7.7), (4.9, 0.57, 7), (5.3, 1.36, 7), (1.84, 0.98, 7.7)), (1, 0.98, 0.9))
        detail(plane((1.2, -0.69, 7.56), (5.94, 0.04, 6.67), (6.1, 2.4, 6.54), (1.19, 1.58, 7.56)), INK)
        carve(plane((0.45, 1.08, 9), (6.54, 2.03, 7.44), (7.13, 4.11, 6.09), (0.28, 3.78, 7.8)), WHITE, 0.93, 1)
        detail(plane((0.45, 1.08, 9), (6.54, 2.03, 7.44), (6.1, 1.54, 6.61), (1.19, 0.66, 7.53)), (0.83, 0.4, 0.67))
        carve(plane((0, 3.78, 7.8), (7.13, 4.11, 6.09), (6.4, 8.1, 5.2), (0, 8.45, 6.76)), WHITE, 0.93, 1)
        carve(plane((2.55, -3.9, 7.41), (6.77, -2.44, 5.9), (6.8, 0.14, 6.9), (1.32, -0.64, 7.85)), WHITE, 0.77, 1)
        carve(plane((4.5, -6.82, 5.94), (7, -4.13, 4.5), (6.8, 0.14, 6.9), (5.02, -2.78, 7.37)), (0.88, 0.8, 0.97))
        detail(plane((0, -5, 8.6), (2.85, -4.77, 8.02), (3.78, -4.25, 7.94), (0, -4.54, 8.6)), (1, 0.84, 0.91))
        detail(plane((0, -5.57, 8.41), (3.6, -5.06, 7.72), (4.88, -3.52, 7.59), (0, -4.46, 8.39)), INK)
        carve(plane((0, -4.62, 8.32), (4.88, -3.52, 7.58), (2.42, -2.5, 7.66), (0, -2.44, 7.74)), WHITE, 0.87, 0.76)
        carve(plane((0, -8.6, 7.41), (3.8, -8.06, 6.68), (4.88, -3.52, 7.55), (0, -5.55, 8.41)), WHITE, 0.79, 1)
    return mesh


def torso():
    return sculpt(
        [
            (-15, 2, 3, 0, 0.62),
            (-12, 10, 7, 0, 0.79),
            (-9, 11, 7, 0, 0.95),
            (-6, 9, 6, 0, 0.66),
            (-3, 10, 7, 0, 1),
            (0, 11, 7, 0, 0.77),
            (3, 14, 8, 0, 0.65),
            (6, 17, 9, 0, 1.12),
            (10, 19, 9, 0, 1.15),
            (13, 17, 7, 0, 0.97),
            (16, 7, 5, 0, 1.04),
            (20, 5, 4, 0, 0.74),
        ],
        16,
        4,
        chest=True,
    )


def arm():
    return sculpt(
        [
            (-17, 3, 3, 0, 0.61),
            (-13, 5, 5, 0, 0.82),
            (-9, 6, 6, 0, 1),
            (-6, 5.7, 5.8, 0, 0.66),
            (-2, 8, 7, 0, 1.06),
            (2, 7, 6, 0, 1.15),
            (5, 5, 4, 0, 1.1),
            (6, 0.1, 0.1, 0, 1.08),
        ],
        8,
        1.5,
    )


def forearm():
    return sculpt(
        [(-14, 3.8, 4, 0, 0.7), (-10, 5, 5, 0, 0.86), (-5, 7, 6.7, 0, 1), (-2, 6, 6, 0, 1.1), (2, 4, 4, 0, 0.72)],
        8,
        1.5,
    )


def fist(side):
    mesh = sculpt(
        [(-6, 1, 1, 0, 0.71), (-4, 5, 4, 0, 0.91), (0, 6, 5, 0, 1.12), (4, 5, 4, 0, 1), (6, 3, 3, 0, 0.71)], 8, 1.5
    )
    for i in (-1, 0, 1):
        mesh += sculpt([(-5, 1, 1, 2, 0.8, i * 3), (-2, 2, 2.5, 3, 1, i * 3), (1, 1.5, 2, 3, 1.18, i * 3)], 5, 0.5)
    mesh += sculpt(
        [(-3, 1, 1, 3, 0.72, -side * 4), (1, 2, 2.6, 3, 1, -side * 4), (4, 1, 1, 2, 1, -side * 4)], 5, 0.5
    )
    return mesh


def thigh():
    return sculpt(
        [
            (-17, 4, 4, 0, 0.78),
            (-12, 5.5, 6, 1, 0.97),
            (-6, 7, 7, 1, 1.04),
            (-1, 6.7, 6, 0, 0.86),
            (3, 4, 4, 0, 0.76),
        ],
        8,
        1.5,
    )


def calf():
    return sculpt(
        [
            (-17, 4.6, 5, 0, 0.81),
            (-12, 5.3, 5.7, -0.6, 0.93),
            (-7, 6.8, 7, -1, 1),
            (-3, 6, 6, 0.4, 0.8),
            (0, 5, 6, 1, 1.1),
            (4, 3.3, 3.5, 0, 0.86),
        ],
        8,
        1.5,
    )


def foot():
    mesh = sculpt(
        [
            (0, 7.2, 12, 0, 0.83),
            (1, 8, 13, 0, 0.72),
            (4, 8, 13, 0, 1.01),
            (6, 7, 11, -1, 1.14),
            (9, 6, 7, -4, 0.95),
            (13, 5, 5, -5, 0.73),
        ],
        12,
        2,
    )
    for i in range(12):

        def edge(k):
            a = k * math.tau / 12
            x, z = 7.2 * math.sin(a), 12 * math.cos(a)
            return ((x, 0, z), (x / 20 + 0.5, z / 20 + 0.5), (0.96, 0.89, 1))

        mesh.append([edge(i + 1), edge(i), ((0, 0, 0), (0.5, 0.5), (0.97, 0.78, 1))])
    return mesh


def star():
    def point(i, scale):
        r = (0.49 if i % 2 else 1) * scale
        a = math.pi * i / 5
        return (r * math.sin(a), r * math.cos(a), 0.1 if scale < 1 else 0)

    mesh = []
    for i in range(10):
        mesh.append(face([point(i, 1), point(i + 1, 1), point(i + 1, 0.76), point(i, 0.76)], COPPER))
        mesh.append(face([point(i, 0.76), point(i + 1, 0.76), (0, 0, 0.32)], (1, 0.92, 0.26), 0.9, 1))
    return mesh
