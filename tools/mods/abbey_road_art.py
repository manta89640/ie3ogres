"""Crossing geometry, aura textures and sound bank for アビイ・ロード."""

import math
import random
import struct
import wave
import zlib
from pathlib import Path

import hissatsu_kit as kit
from nitro import effectmodel as em


def _quad(p0, p1, p2, p3, u0=0.0, v0=0.0, u1=1.0, v1=1.0, rgb=(1.0, 1.0, 1.0)):
    return [
        (p0, (u0, v0), rgb),
        (p1, (u1, v0), rgb),
        (p2, (u1, v1), rgb),
        (p3, (u0, v1), rgb),
    ]


def _tri(p0, p1, p2, uv0, uv1, uv2, rgb=(1.0, 1.0, 1.0)):
    return [(p0, uv0, rgb), (p1, uv1, rgb), (p2, uv2, rgb)]


def billboard_quad(width, height, rgb=(1.0, 1.0, 1.0), y_offset=0.0):
    hw, hh = width * 0.5, height * 0.5
    return [
        _quad(
            (-hw, hh + y_offset, 0.0),
            (hw, hh + y_offset, 0.0),
            (hw, -hh + y_offset, 0.0),
            (-hw, -hh + y_offset, 0.0),
            0.0, 0.0, 1.0, 1.0, rgb,
        )
    ]


def ground_quad(x0, x1, z0, z1, y=0.0, u0=0.0, v0=0.0, u1=1.0, v1=1.0, rgb=(1.0, 1.0, 1.0)):
    return [
        _quad(
            (x0, y, z0),
            (x1, y, z0),
            (x1, y, z1),
            (x0, y, z1),
            u0, v0, u1, v1, rgb,
        )
    ]


def cylinder_mesh(r_bot, r_top, height, segs=12, y0=0.0, u_rep=1.0, v_rep=1.0,
                  rgb_bot=(1.0, 1.0, 1.0), rgb_top=(1.0, 1.0, 1.0)):
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        u0 = u_rep * i / segs
        u1 = u_rep * (i + 1) / segs
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        polys.append([
            ((r_top * c0, y0 + height, r_top * s0), (u0, 0.0), rgb_top),
            ((r_top * c1, y0 + height, r_top * s1), (u1, 0.0), rgb_top),
            ((r_bot * c1, y0, r_bot * s1), (u1, v_rep), rgb_bot),
            ((r_bot * c0, y0, r_bot * s0), (u0, v_rep), rgb_bot),
        ])
    return polys


def sphere_mesh(radius, rings=6, segs=10, y_center=0.0, rgb=(1.0, 1.0, 1.0)):
    polys = []
    for r in range(rings):
        t0 = math.pi * r / rings
        t1 = math.pi * (r + 1) / rings
        y0, rr0 = y_center + radius * math.cos(t0), radius * math.sin(t0)
        y1, rr1 = y_center + radius * math.cos(t1), radius * math.sin(t1)
        s0 = 0.85 + 0.15 * math.cos(t0)
        s1 = 0.85 + 0.15 * math.cos(t1)
        c_top = tuple(min(1.0, c * s0) for c in rgb)
        c_bot = tuple(min(1.0, c * s1) for c in rgb)
        for i in range(segs):
            a0 = 2.0 * math.pi * i / segs
            a1 = 2.0 * math.pi * (i + 1) / segs
            u0, u1 = i / segs, (i + 1) / segs
            v0, v1 = r / rings, (r + 1) / rings
            p00 = (rr0 * math.cos(a0), y0, rr0 * math.sin(a0))
            p01 = (rr0 * math.cos(a1), y0, rr0 * math.sin(a1))
            p11 = (rr1 * math.cos(a1), y1, rr1 * math.sin(a1))
            p10 = (rr1 * math.cos(a0), y1, rr1 * math.sin(a0))
            if r == 0:
                polys.append([(p00, (u0, v0), c_top), (p11, (u1, v1), c_bot), (p10, (u0, v1), c_bot)])
            elif r == rings - 1:
                polys.append([(p00, (u0, v0), c_top), (p01, (u1, v0), c_top), (p10, (u0, v1), c_bot)])
            else:
                polys.append([
                    (p00, (u0, v0), c_top),
                    (p01, (u1, v0), c_top),
                    (p11, (u1, v1), c_bot),
                    (p10, (u0, v1), c_bot),
                ])
    return polys



def crossing_pad_mesh():
    polys = []
    polys += ground_quad(-36.0, 36.0, -58.0, 84.0, y=0.22, u0=0.0, v0=0.0, u1=2.0, v1=4.0, rgb=(0.94, 0.96, 0.98))
    polys += ground_quad(-38.0, 38.0, -64.0, -58.0, y=0.35, u0=0.0, v0=0.0, u1=2.0, v1=0.25, rgb=(0.76, 0.80, 0.78))
    polys += ground_quad(-38.0, 38.0, 84.0, 90.0, y=0.35, u0=0.0, v0=0.0, u1=2.0, v1=0.25, rgb=(0.76, 0.80, 0.78))
    return polys


def zebra_stripes_mesh():
    polys = []
    n_stripes = 10
    spacing = 12.6
    bar_w_z = 6.2
    x0, x1 = -29.0, 29.0
    z_center = 12.0
    for i in range(n_stripes):
        cz = z_center + (i - (n_stripes - 1) * 0.5) * spacing
        u, v = i % 2, (i // 2) % 2
        polys += ground_quad(x0, x1, cz - bar_w_z * 0.5, cz + bar_w_z * 0.5, y=0.42,
                             u0=u, v0=v, u1=1 - u, v1=1 - v, rgb=(1.0, 1.0, 0.98))
    for x_edge in (-33.0, 33.0):
        for k in range(13):
            cz = -48.0 + k * 10.0
            polys += ground_quad(x_edge - 1.1, x_edge + 1.1, cz - 1.5, cz + 1.5, y=0.42,
                                 u0=0.1, v0=0.1, u1=0.9, v1=0.9, rgb=(0.95, 0.98, 0.95))
    return polys


def belisha_pole_mesh():
    """Classic UK black-and-white striped Belisha Beacon pole flanking the zebra crossing."""
    polys = []
    polys += cylinder_mesh(2.0, 1.4, 2.6, segs=8, y0=0.0, u_rep=1.0, v_rep=0.15,
                           rgb_bot=(0.24, 0.26, 0.28), rgb_top=(0.34, 0.36, 0.38))
    polys += cylinder_mesh(1.0, 0.92, 20.5, segs=8, y0=2.6, u_rep=1.0, v_rep=1.0,
                           rgb_bot=(1.0, 1.0, 1.0), rgb_top=(1.0, 1.0, 1.0))
    polys += cylinder_mesh(1.25, 1.35, 1.2, segs=8, y0=23.1, u_rep=1.0, v_rep=0.1,
                           rgb_bot=(0.22, 0.24, 0.26), rgb_top=(0.25, 0.27, 0.29))
    return polys


def belisha_globe_mesh():
    """Warm glowing amber British Belisha Beacon globe sitting atop the striped pole."""
    return sphere_mesh(2.85, rings=6, segs=10, y_center=27.0, rgb=(1.0, 0.86, 0.30))



def tapered_aura_bell_mesh(r_bot=9.5, r_mid=8.2, r_top=4.2, height=34.0, segs=12, u_rep=2.0):
    """Organic 3-ring tapered flame-bell aura shell (wide swirl at feet, tapering flame crown above head — NEVER boxy!)."""
    polys = []
    rings = [
        (0.0, r_bot * 0.92, 1.0, (0.35, 1.0, 0.68)),
        (height * 0.28, r_bot * 1.10, 0.68, (0.65, 1.0, 0.82)),
        (height * 0.68, r_mid, 0.30, (0.92, 1.0, 0.72)),
        (height, r_top, 0.0, (1.0, 1.0, 0.88)),
    ]
    for ri in range(len(rings) - 1):
        y0, rad0, v0, c0 = rings[ri]
        y1, rad1, v1, c1 = rings[ri + 1]
        for i in range(segs):
            a0 = 2.0 * math.pi * i / segs
            a1 = 2.0 * math.pi * (i + 1) / segs
            u0 = u_rep * i / segs
            u1 = u_rep * (i + 1) / segs
            ca0, sa0 = math.cos(a0), math.sin(a0)
            ca1, sa1 = math.cos(a1), math.sin(a1)
            polys.append([
                ((rad1 * ca0, y1, rad1 * sa0), (u0, v1), c1),
                ((rad1 * ca1, y1, rad1 * sa1), (u1, v1), c1),
                ((rad0 * ca1, y0, rad0 * sa1), (u1, v0), c0),
                ((rad0 * ca0, y0, rad0 * sa0), (u0, v0), c0),
            ])
    return polys


def shared_aura_dome_mesh():
    """Unified intense サイコショット-style curved oval aura envelope linking all 3 single-file walkers!
    Tapers gracefully as it rises so the silhouette looks like blazing roaring energy rather than a rectangle."""
    polys = []
    segs = 16
    levels = [
        (0.3,  14.5, 29.0, 1.00, (0.28, 1.0, 0.62)),
        (10.0, 16.5, 31.5, 0.66, (0.58, 1.0, 0.76)),
        (23.0, 13.0, 28.0, 0.32, (0.86, 1.0, 0.68)),
        (36.0,  7.5, 22.0, 0.00, (1.00, 1.0, 0.88)),
    ]
    for li in range(len(levels) - 1):
        y0, rx0, rz0, v0, c0 = levels[li]
        y1, rx1, rz1, v1, c1 = levels[li + 1]
        for i in range(segs):
            a0 = 2.0 * math.pi * i / segs
            a1 = 2.0 * math.pi * (i + 1) / segs
            u0 = 3.0 * i / segs
            u1 = 3.0 * (i + 1) / segs
            ca0, sa0 = math.cos(a0), math.sin(a0)
            ca1, sa1 = math.cos(a1), math.sin(a1)
            polys.append([
                ((rx1 * ca0, y1, rz1 * sa0), (u0, v1), c1),
                ((rx1 * ca1, y1, rz1 * sa1), (u1, v1), c1),
                ((rx0 * ca1, y0, rz0 * sa1), (u1, v0), c0),
                ((rx0 * ca0, y0, rz0 * sa0), (u0, v0), c0),
            ])
    return polys


def aura_ring_mesh(r_inner=9.0, r_outer=26.0, segs=18, rgb=(0.55, 1.0, 0.78)):
    """Bold horizontal/tilted concentric psychic aura shock-ring."""
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        u0, u1 = 2.0 * i / segs, 2.0 * (i + 1) / segs
        polys.append([
            ((r_outer * c0, 0.0, r_outer * s0), (u0, 0.0), rgb),
            ((r_outer * c1, 0.0, r_outer * s1), (u1, 0.0), rgb),
            ((r_inner * c1, 0.0, r_inner * s1), (u1, 1.0), (1.0, 1.0, 0.88)),
            ((r_inner * c0, 0.0, r_inner * s0), (u0, 1.0), (1.0, 1.0, 0.88)),
        ])
    return polys


def ground_aura_pool_mesh(rx=22.0, rz=38.0, segs=18):
    """Bright glowing oval 林 energy field on the crossing floor right under the 3 walking players."""
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        u0, u1 = 2.0 * i / segs, 2.0 * (i + 1) / segs
        polys.append([
            ((rx * c0, 0.0, rz * s0), (u0, 0.0), (0.35, 1.0, 0.65)),
            ((rx * c1, 0.0, rz * s1), (u1, 0.0), (0.35, 1.0, 0.65)),
            ((rx * 0.25 * c1, 0.0, rz * 0.25 * s1), (u1, 1.0), (0.95, 1.0, 0.86)),
            ((rx * 0.25 * c0, 0.0, rz * 0.25 * s0), (u0, 1.0), (0.95, 1.0, 0.86)),
        ])
    return polys


def pressure_wave_dome_mesh(radius=22.0, depth=18.0, segs=16):
    """Blazing multi-layered psychic pressure dome that blasts forward off the trio into L4 in Cut 01!"""
    polys = []
    rings = [
        (radius * 1.12, 0.0, 0.0, (0.28, 1.0, 0.64)),
        (radius * 0.72, depth * 0.58, 0.5, (0.76, 1.0, 0.82)),
        (radius * 0.22, depth, 1.0, (1.0, 1.0, 0.92)),
    ]
    for ri in range(len(rings) - 1):
        r0, z0, v0, c0 = rings[ri]
        r1, z1, v1, c1 = rings[ri + 1]
        for i in range(segs):
            a0 = 2.0 * math.pi * i / segs
            a1 = 2.0 * math.pi * (i + 1) / segs
            c_0, s_0 = math.cos(a0), math.sin(a0)
            c_1, s_1 = math.cos(a1), math.sin(a1)
            u0, u1 = 2.0 * i / segs, 2.0 * (i + 1) / segs
            polys.append([
                ((r0 * c_0, r0 * s_0, z0), (u0, v0), c0),
                ((r0 * c_1, r0 * s_1, z0), (u1, v0), c0),
                ((r1 * c_1, r1 * s_1, z1), (u1, v1), c1),
                ((r1 * c_0, r1 * s_0, z1), (u0, v1), c1),
            ])
    return polys


def summon_pillar_mesh(radius=8.5, height=92.0):
    return cylinder_mesh(radius * 1.15, radius * 0.72, height, segs=12, y0=0.0, u_rep=2.0, v_rep=1.0,
                         rgb_bot=(0.45, 1.0, 0.74), rgb_top=(1.0, 1.0, 0.86))


def _paint_wash(size, seed, layers):
    rng = random.Random(seed)
    values = [0.0] * (size * size)
    for columns, rows, weight in layers:
        pigment = [[rng.uniform(-weight, weight) for _ in range(columns)] for _ in range(rows)]
        for y in range(size):
            row, dy = divmod(y * rows, size)
            top, bottom = pigment[row], pigment[(row + 1) % rows]
            for x in range(size):
                col, dx = divmod(x * columns, size)
                right = (col + 1) % columns
                upper = kit.lerp(top[col], top[right], dx / size)
                lower = kit.lerp(bottom[col], bottom[right], dx / size)
                values[y * size + x] += kit.lerp(upper, lower, dy / size)
    return values


def tarmac_texture():
    palette = [
        (41, 45, 55), (49, 53, 62), (66, 65, 67), (74, 73, 75), (83, 81, 80),
        (91, 89, 86), (99, 98, 92), (108, 106, 98), (116, 115, 107),
    ]
    wash = _paint_wash(64, 17, [(3, 4, 1.7), (7, 10, 1.15), (14, 22, 0.95), (32, 32, 0.8), (64, 64, 0.8)])
    indices = [max(0, min(len(palette) - 1, round(3.85 + value))) for value in wash]
    return em.texture("abbey_road", 64, 64, indices, [7] * len(indices), palette, fmt=em.FORMAT_A3I5)


def zebra_texture():
    palette = [
        (115, 115, 116), (140, 140, 140), (165, 164, 156), (181, 181, 173), (198, 197, 189),
        (206, 206, 198), (214, 214, 206), (222, 222, 214), (230, 230, 222), (239, 239, 230),
        (247, 247, 239), (255, 255, 247),
    ]
    wash = _paint_wash(32, 27, [(3, 4, 1.65), (5, 11, 1.35), (8, 23, 1.1), (32, 32, 0.5)])
    indices = []
    for y in range(32):
        for x in range(32):
            paint = wash[y * 32 + x]
            edge = min(y, 31 - y, 2 * x, 2 * (31 - x))
            wear = max(0, 3.1 - edge - paint * 0.7)
            value = 8.8 + paint - 1.55 * wear
            indices.append(max(0, min(len(palette) - 1, round(value))))
    return em.texture("abbey_zebra", 32, 32, indices, [7] * len(indices), palette, fmt=em.FORMAT_A3I5)


def belisha_texture():
    """32x64 iconic UK black-and-white horizontal striped Belisha Beacon pole."""
    w, h = 32, 64
    palette = [
        (18, 20, 24),
        (46, 50, 56),
        (232, 236, 232),
        (255, 255, 250),
        (172, 178, 176),
    ]
    indices, alphas = [], []
    for y in range(h):
        band = (y // 8) & 1
        for x in range(w):
            u = x / (w - 1)
            shine = math.sin(u * math.pi)
            if band == 0:
                idx = 1 if shine > 0.72 else 0
            else:
                idx = 3 if shine > 0.78 else (2 if shine > 0.35 else 4)
            indices.append(idx)
            alphas.append(7)
    return em.texture("abbey_beacon", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def amber_globe_texture():
    """32x32 warm glowing British Belisha Beacon amber-gold glass globe."""
    w, h = 32, 32
    palette = [
        (220, 128, 16),
        (246, 164, 28),
        (255, 204, 68),
        (255, 236, 148),
        (255, 252, 224),
    ]
    indices, alphas = [], []
    for y in range(h):
        ny = (y / (h - 1)) * 2.0 - 1.0
        for x in range(w):
            nx = (x / (w - 1)) * 2.0 - 1.0
            d = math.hypot(nx * 0.6, ny + 0.25)
            val = max(0.0, 1.0 - d * 0.95)
            indices.append(max(0, min(4, int(round(val * 4)))))
            alphas.append(7)
    return em.texture("abbey_globe", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def _aura_texture(name, palette, sample):
    indices, alphas = [], []
    offsets = (0.125, 0.375, 0.625, 0.875)
    for y in range(64):
        for x in range(64):
            strength = sum(sample(x + dx, y + dy) for dx in offsets for dy in offsets) / len(offsets)**2
            indices.append(round(7 * strength))
            alphas.append(round(31 * strength))
    return em.texture(name, 64, 64, indices, alphas, palette, fmt=em.FORMAT_A5I3)


def aura_psycho_texture():
    palette = [
        (0, 61, 60), (0, 112, 77), (0, 173, 93), (25, 219, 104),
        (66, 246, 119), (182, 255, 91), (255, 249, 117), (255, 255, 201),
    ]
    # Tip row, length, horizontal Bezier controls, width and intensity in a looping tile.
    strokes = [
        (3, 50, (22, -12, 32, 6), 10.2, 1.0),
        (15, 25, (22, 22, 7, 10), 3.6, 0.84),
        (38, 17, (2, 2, 9, 13), 2.2, 0.72),
        (49, 42, (40, 3, 48, 25), 9.2, 0.95),
        (54, 18, (39, 26, 42, 30), 3.0, 0.93),
        (20, 27, (26, 40, 19, 34), 5.6, 0.71),
        (27, 52, (59, 19, 78, 40), 11.5, 1.0),
        (35, 30, (58, 69, 43, 52), 4.8, 0.90),
        (2, 18, (45, 55, 40, 44), 3.8, 0.78),
        (25, 12, (8, -1, 9, 13), 2.8, 0.72),
        (42, 9, (37, 34, 37, 31), 2.5, 0.87),
        (29, 12, (55, 46, 55, 44), 1.9, 0.83),
    ]

    def sample(x, y):
        u, v = math.tau * x / 64, math.tau * y / 64
        x += 1.3 * math.sin(3 * u - 4 * v) + 0.58 * math.sin(5 * u + 7 * v)
        y += 1.6 * math.sin(3 * u + 2 * v)
        strength = 0.0
        for tip, length, controls, width, intensity in strokes:
            t = ((y - tip) % 64) / length
            if not 0 < t < 1:
                continue
            a, b, c, d = controls
            s = 1 - t
            center = a * s**3 + 3 * b * t * s**2 + 3 * c * t**2 * s + d * t**3
            taper = 4 * s * t
            distance = ((x - center + 32) % 64 - 32) / (width * taper)
            edge = distance if b < a else -distance
            falloff = abs(edge) * (0.78 if edge < 0 else 1.65)
            brush = max(0, 1 - falloff**0.82)
            strength = max(strength, intensity * taper**0.52 * brush)
        return min(1, strength * 1.18)

    return _aura_texture("aura_psy", palette, sample)


def aura_ring_texture():
    palette = [
        (0, 64, 58), (0, 129, 87), (12, 183, 101), (50, 224, 112),
        (112, 245, 115), (192, 255, 126), (244, 255, 170), (255, 255, 230),
    ]

    def sample(x, y):
        phase = math.tau * x / 64
        crest = 15 + 1.1 * math.sin(phase)
        distance = y - crest
        wave = math.exp(-abs(distance) / (2.7 if distance < 0 else 10.5))
        echo = math.exp(-((y - 38 - 2 * math.cos(phase)) / 3.8)**2)
        return max(wave, echo * (0.47 + 0.44 * math.sin(phase)))

    return _aura_texture("aura_ring", palette, sample)


def aura_mote_texture():
    """32x32 vivid glowing emerald-gold psychic orb & 4-point star sparkle (A5I3)."""
    w, h = 32, 32
    palette = [
        (12, 124, 68),
        (36, 224, 124),
        (146, 255, 118),
        (246, 255, 186),
        (255, 255, 252),
        (24, 184, 108),
        (206, 255, 218),
        (255, 236, 132),
    ]
    indices, alphas = [], []
    for y in range(h):
        ny = (y - 15.5) / 15.0
        for x in range(w):
            nx = (x - 15.5) / 15.0
            r = math.hypot(nx, ny)
            glow = math.exp(-(r * r) * 3.8)
            star = 0.42 * math.exp(-abs(nx) * 10.0 - r * 1.8) + 0.42 * math.exp(-abs(ny) * 10.0 - r * 1.8)
            val = min(1.0, max(0.0, (glow + star) * max(0.0, 1.0 - r)))
            a = int(round((val ** 0.75) * 31.0))
            if val > 0.78:
                idx = 4
            elif val > 0.56:
                idx = 3
            elif val > 0.34:
                idx = 2
            elif val > 0.16:
                idx = 1
            else:
                idx = 0
            indices.append(idx)
            alphas.append(a)
    return em.texture("aura_mote", w, h, indices, alphas, palette, fmt=em.FORMAT_A5I3)


def comic_qmark_texture():
    """32x32 bold IE3-style comic `？` mark (bright gold-white fill with crisp dark outline, A5I3)."""
    grid = [
        "                ",
        "     KKKKKK     ",
        "   KKYYYYYYKK   ",
        "  KYYWWWWWWYYK  ",
        "  KYWWKKKKWWYK  ",
        "  KYYK    KYYK  ",
        "   KK    KKYYK  ",
        "        KYYWWK  ",
        "       KYYWWK   ",
        "       KYWWK    ",
        "       KYYK     ",
        "        KK      ",
        "       KYYK     ",
        "       KWWK     ",
        "        KK      ",
        "                ",
    ]
    palette = [
        (0, 0, 0),
        (16, 20, 22),
        (255, 214, 52),
        (255, 252, 232),
        (255, 255, 255),
        (255, 255, 255),
        (255, 255, 255),
        (255, 255, 255),
    ]
    cmap = {" ": (0, 0), "K": (1, 31), "Y": (2, 31), "W": (3, 31)}
    w, h = 32, 32
    indices, alphas = [], []
    for y in range(h):
        row = grid[y // 2]
        for x in range(w):
            idx, a = cmap[row[x // 2]]
            indices.append(idx)
            alphas.append(a)
    return em.texture("comic_qmark", w, h, indices, alphas, palette, fmt=em.FORMAT_A5I3)


SFX_SR = 22050
CUE_NAMES = ("gather", "aura", "stomp_l", "stomp_r", "knock", "land", "pose", "step_l", "step_r", "puzzle")


def ie3_wave(archive, entries, bank, sample, speed=1.0, duration=2):
    offset, size = entries[zlib.crc32(f"3d_{bank}.sew".encode())]
    archive.seek(offset)
    sew = archive.read(size)
    start, size = struct.unpack_from("<II", sew, 8)
    swd = sew[start:start + size]
    waves = swd.index(b"wavi") + 16
    count = struct.unpack_from("<H", swd, 0x46)[0]
    for ptr in struct.unpack_from(f"<{count}H", swd, waves):
        if ptr and struct.unpack_from("<H", swd, waves + ptr + 2)[0] == sample:
            rate, pos, intro, loop = struct.unpack_from("<4I", swd, waves + ptr + 32)
            begin = swd.index(b"pcmd") + 16 + pos
            raw = kit.dse_decode_adpcm(swd[begin:begin + 4 * (intro + loop)])
            stride = rate * speed / SFX_SR
            frames = min(int((len(raw) - 1) / stride), round(duration * SFX_SR))
            sound = []
            for i in range(frames):
                at = i * stride
                value = kit.lerp(raw[int(at)], raw[int(at) + 1], at % 1)
                sound.append(value * min(1, (frames - 1 - i) / (0.06 * SFX_SR)))
            return sound
    raise ValueError(f"Missing IE3 wave {bank}/{sample}")


def _summon_sfx(sound):
    def layer(mix, samples, level, delay=0):
        start = round(SFX_SR * delay)
        gain = level / max(map(abs, samples))
        for i, value in enumerate(samples[:len(mix) - start]):
            mix[start + i] += gain * value

    gather = [0.0] * round(SFX_SR * 0.45)
    layer(gather, sound("3450", 3, 1.12, 0.45), 0.65)
    layer(gather, sound("077", 257, 1.24, 0.39), 0.55, 0.06)
    for i in range(len(gather)):
        gather[i] *= (i / len(gather))**1.6

    aura = [0.0] * round(SFX_SR * 0.97)
    layer(aura, sound("046", 315, 1.18, 0.64), 0.78)
    layer(aura, sound("028", 4, 0.91, 0.55), 0.74)
    layer(aura, sound("4420", 2, 1.17, 0.88), 0.41, 0.03)
    for note, frequency in enumerate((587.33, 880.0, 1174.66)):
        start = round((0.075 + note * 0.095) * SFX_SR)
        for i in range(start, len(aura)):
            t = (i - start) / SFX_SR
            phase = math.tau * frequency * t
            bell = math.sin(phase) + 0.32 * math.sin(2.01 * phase) + 0.13 * math.sin(3.95 * phase)
            aura[i] += 0.31 * min(1, 280 * t) * math.exp(-5 * t) * bell
    for i in range(len(aura)):
        aura[i] *= min(1, (len(aura) - i) / (0.30 * SFX_SR))
    return gather, aura


def abbey_road_sfx(sound_dir):
    entries = {key: (offset, size) for key, offset, size, _ in struct.iter_unpack("<4I", (sound_dir / "sound.pkh").read_bytes())}
    with wave.open(str(Path(__file__).with_name("abbey_road_sfx") / "pose.wav"), "rb") as chord:
        if (chord.getframerate(), chord.getnchannels(), chord.getsampwidth()) != (SFX_SR, 1, 2):
            raise ValueError("Expected a 22050 Hz mono PCM16 pose chord")
        pose = [x for x, in struct.iter_unpack("<h", chord.readframes(chord.getnframes()))]

    with (sound_dir / "sound.pkb").open("rb") as archive:
        def sound(bank, sample, speed=1.0, duration=2):
            return ie3_wave(archive, entries, bank, sample, speed, duration)

        def stomp(sample, speed):
            impact = sound("2680", 5, speed, 0.34)
            boot = sound("4270", 11, speed)
            cleat = sound("2600", sample, 0.95)
            for i in range(len(impact)):
                impact[i] *= 0.45 * (1 - i / len(impact))
            for i, value in enumerate(boot):
                impact[i] += 1.25 * value
            for i, value in enumerate(cleat):
                impact[i] += 0.75 * value
            return impact

        gather, aura = _summon_sfx(sound)
        cues = {
            "gather": (gather, 101),
            "aura": (aura, 111),
            "stomp_l": (stomp(7, 0.81), 116),
            "stomp_r": (stomp(8, 0.76), 116),
            "knock": (sound("2680", 8), 122),
            "land": (sound("2680", 9, 1.04, 0.29), 76),
            "pose": (pose, 127),
            "step_l": (sound("2600", 7), 98),
            "step_r": (sound("2600", 8), 95),
            "puzzle": (sound("1640", 4, 1.20, 0.44), 80),
        }
    result = []
    for name in CUE_NAMES:
        pcm, velocity = cues[name]
        gain = 30200 / max(map(abs, pcm))
        result.append((name, kit.dse_encode_adpcm([round(x * gain) for x in pcm]), velocity))
    return result


def install_abbey_sew_bank(sound_dir: Path, bank: str, cues, template_bank="3D_4420"):
    """Build the move’s DSE bank at the recorded pitch."""
    pkb, pkh = sound_dir / "sound.pkb", sound_dir / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    t_off, t_sz, _ = entries[zlib.crc32(f"{template_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())

    with pkb.open("r+b") as archive:
        archive.seek(t_off)
        tpl = archive.read(t_sz)
        sed_start, _, swd_start, swd_size = struct.unpack_from("<4I", tpl)
        tpl_sed = tpl[sed_start:swd_start]
        tpl_swd = tpl[swd_start:swd_start + swd_size]

        wavi_tpl = tpl_swd.find(b"wavi")
        wbody_tpl = tpl_swd[wavi_tpl + 16:wavi_tpl + 16 + struct.unpack_from("<I", tpl_swd, wavi_tpl + 12)[0]]
        nbwavi_tpl = struct.unpack_from("<H", tpl_swd, 0x46)[0]
        wentry_base = None
        for ptr in struct.unpack_from(f"<{nbwavi_tpl}H", wbody_tpl, 0):
            if ptr:
                wentry_base = bytearray(wbody_tpl[ptr:ptr + 64])
                break
        if wentry_base is None:
            raise ValueError(f"no wavi entry found in {template_bank}")
        wentry_base[4] = 0
        wentry_base[5] = 0
        wentry_base[6] = 60

        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        split0 = bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48])
        split_tpl = bytearray(pbody_tpl[p0_tpl + 0x30 + 48:p0_tpl + 0x30 + 96])

        w_entries, new_splits, pcmd_buf, notes = [], [split0], bytearray(), []
        for idx, (_cue_name, adpcm_bytes, vel) in enumerate(cues):
            midi_key = 60 + idx * 2
            we = bytearray(wentry_base)
            struct.pack_into("<H", we, 2, idx)
            struct.pack_into("<I", we, 0x20, SFX_SR)
            struct.pack_into("<I", we, 0x24, len(pcmd_buf))
            struct.pack_into("<I", we, 0x28, 1)
            struct.pack_into("<I", we, 0x2C, max(1, len(adpcm_bytes) // 4 - 1))
            w_entries.append(we)
            pcmd_buf += adpcm_bytes + bytes(-len(adpcm_bytes) % 4)

            for pan in (0, 127):
                s = bytearray(split_tpl)
                s[1] = len(new_splits) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, idx)
                struct.pack_into("<Bbbb", s, 20, 42, 0, midi_key, 53 - midi_key)
                s[24] = 127
                s[25] = pan
                s[26] = 0
                new_splits.append(s)
            notes.append((midi_key, vel))

        pcmd_len = len(pcmd_buf)
        pcmd_padded = bytes(pcmd_buf) + bytes(-len(pcmd_buf) % 16)

        nbwavi = len(w_entries)
        wbody = bytearray((2 * nbwavi + 15) & ~15)
        for i, we in enumerate(w_entries):
            struct.pack_into("<H", wbody, 2 * i, len(wbody))
            wbody += we
        wavi_chunk = struct.pack("<4s3I", b"wavi", 0x04150000, 0x10, len(wbody)) + bytes(wbody)

        struct.pack_into("<H", prog0_hdr, 2, len(new_splits))
        pbody = bytearray(16)
        struct.pack_into("<H", pbody, 0, 16)
        pbody += prog0_hdr + b"".join(new_splits)
        prgi_chunk = struct.pack("<4s3I", b"prgi", 0x04150000, 0x10, len(pbody)) + bytes(pbody)

        kgrp_pos = tpl_swd.find(b"kgrp")
        kgrp_len = struct.unpack_from("<I", tpl_swd, kgrp_pos + 12)[0]
        kgrp_chunk = kit.dse_raise_kgrp_polyphony(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)], poly=16)
        pcmd_chunk = struct.pack("<4s3I", b"pcmd", 0x04150000, 0x10, pcmd_len) + pcmd_padded
        eod_chunk = tpl_swd[-16:]

        swd_hdr = bytearray(tpl_swd[:0x50])
        swd_total = 0x50 + len(wavi_chunk) + len(prgi_chunk) + len(kgrp_chunk) + len(pcmd_chunk) + len(eod_chunk)
        struct.pack_into("<I", swd_hdr, 8, swd_total)
        swd_hdr[0x20:0x30] = (f"{bank}.SWD\0".encode() + b"\xaa" * 16)[:16]
        struct.pack_into("<I", swd_hdr, 0x40, pcmd_len)
        struct.pack_into("<H", swd_hdr, 0x46, nbwavi)
        struct.pack_into("<H", swd_hdr, 0x48, 1)
        struct.pack_into("<H", swd_hdr, 0x4C, len(wbody))
        waves = bytes(swd_hdr) + wavi_chunk + prgi_chunk + kgrp_chunk + pcmd_chunk + eod_chunk

        src_cnt = struct.unpack_from("<H", tpl_sed, 48)[0]
        track = struct.unpack_from("<H", tpl_sed, 64 + 2 * (src_cnt - 1))[0]
        count = len(notes) + 1
        cues_buf = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues_buf, 48, count)
        prefix = bytes.fromhex("01000000e37fa81e00ac00e07fa0")
        for index, (note, velocity) in enumerate(notes, 1):
            struct.pack_into("<H", cues_buf, 64 + 2 * index, len(cues_buf))
            header = bytearray(tpl_sed[track:track + 64])
            payload = prefix + bytes([note // 12, velocity, 0x60 + note % 12, 250, 0x92, 250]) + b"\x98" * 4
            payload += b"\x98" * (-len(payload) % 4)
            struct.pack_into("<I", header, 60, len(payload))
            cues_buf += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues_buf, 8, len(cues_buf))
        cues_bytes = bytes(cues_buf).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues_bytes), 16 + len(cues_bytes), len(waves)) + cues_bytes + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves) / 1024:.1f}K, {nbwavi} ADPCM cues @ {SFX_SR}Hz)")
        if len(waves) > 138000:
            raise ValueError(f"SWDL too large ({len(waves)}B > 138KB DS limit)")

        end = archive.seek(0, 2)
        e_off = end
        if key in entries:
            off, size, _ = entries[key]
            archive.seek(off)
            if archive.read(size) == data:
                return
            if size == len(data):
                archive.seek(off)
                archive.write(data)
                return
            if off + ((size + 15) & ~15) == end:
                e_off = off
        archive.seek(e_off)
        archive.write(data)
        archive.write(bytes(-len(data) % 16))
        archive.truncate()
    entries[key] = (e_off, len(data), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))
