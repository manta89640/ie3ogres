"""Textures and full-3D procedural meshes for ザ・ギャリソン (The Garrison):
weathered Old English stone masonry, crenellated towers with 3 lookout slits each,
central curtain wall with 4 windows, raised stone arch with radial voussoirs,
barred iron portcullis gate, broken earth/turf slabs, boulders, dust, and impact VFX."""

import math
import struct

from hissatsu_kit import clamp01, cross, dot, sub3, unit

FORMAT_PLTT16 = 3
LIGHT_DIR = unit((-0.36, 0.74, 0.56))


# ---------------------------------------------------------------- noise & textures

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


def fbm(u, v, seed=11, freq_x=4, freq_y=4, octaves=3):
    val = norm = 0.0
    a = 1.0
    fx, fy = freq_x, freq_y
    for o in range(octaves):
        val += a * _vnoise((u * 0.5 + 0.5) * fx, (v * 0.5 + 0.5) * fy, fx, fy, seed + o * 17)
        norm += a
        a *= 0.5
        fx *= 2
        fy *= 2
    return val / norm


def _pack_bgr555(palette, size):
    colours = [
        (r * 31 + 127) // 255
        | ((g * 31 + 127) // 255) << 5
        | ((b * 31 + 127) // 255) << 10
        for r, g, b in palette
    ]
    colours = (colours + [0] * size)[:size]
    return struct.pack(f"<{size}H", *colours)


def pltt16_texture(name, width, height, indices, palette):
    """True opaque Nintendo DS 4bpp PLTT16 texture (format 3): renders in hardware opaque Z-buffered pass."""
    texels = bytes((indices[i] & 15) | ((indices[i + 1] & 15) << 4) for i in range(0, len(indices), 2))
    return {
        "name": name,
        "width": width,
        "height": height,
        "format": FORMAT_PLTT16,
        "texels": texels,
        "palette": _pack_bgr555(palette, 16),
    }


def paint_a5i3(size, shader, samples=3, max_alpha=29):
    """shader(u, v) -> (heat 0..1, alpha 0..1) with u, v in -1..1 (v up)."""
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
            alpha = alpha_sum / (samples * samples)
            heat = heat_sum / alpha_sum if alpha_sum > 1e-6 else 0.0
            indices.append(max(0, min(7, round(clamp01(heat) * 7))))
            alphas.append(max(0, min(max_alpha, round(clamp01(alpha) * max_alpha))))
    return indices, alphas


# ---------------------------------------------------------------- palettes

# 16-color weathered Old English limestone & granite palette
STONE_PAL = [
    (28, 30, 34),    # 0: deep mortar shadow
    (46, 48, 52),    # 1: dark mortar / crevice
    (66, 68, 70),    # 2: shadowed slate
    (84, 84, 82),    # 3: weathered dark limestone
    (102, 100, 96),  # 4: mid-dark stone
    (118, 115, 108), # 5: classic English grey-warm stone
    (134, 130, 121), # 6: mid limestone
    (150, 145, 134), # 7: warm limestone
    (166, 160, 148), # 8: sunlit stone
    (182, 176, 164), # 9: light bevel highlight
    (198, 193, 182), # 10: crisp top-edge highlight
    (216, 212, 202), # 11: bright limestone glint
    (74, 84, 62),    # 12: dark weathered moss accent
    (96, 108, 76),   # 13: subtle lichen/moss
    (110, 98, 84),   # 14: warm ochre weathered stone
    (140, 126, 108), # 15: warm sandstone block variation
]

# 16-color recessed medieval lookout slit palette
WINDOW_PAL = [
    (10, 11, 16),    # 0: pitch-black interior
    (18, 20, 28),    # 1: deep slate interior
    (30, 33, 42),    # 2: inner jamb shadow
    (46, 49, 58),    # 3: recessed stone bevel
    (66, 68, 72),    # 4: dark stone surround
    (88, 88, 86),    # 5: shadowed sill
    (110, 108, 102), # 6: mid stone frame
    (132, 128, 120), # 7: stone frame face
    (154, 149, 138), # 8: sunlit sill/lintel
    (178, 172, 160), # 9: bright chamfer edge
    (200, 194, 182), # 10: top highlight
    (40, 42, 46),    # 11: mortar
    (122, 116, 104), # 12: warm block
    (76, 82, 66),    # 13: faint moss
    (96, 92, 86),    # 14: inner stone
    (22, 24, 34),    # 15: deep recess
]

# 16-color barred iron portcullis gate & dark archway palette
GATE_PAL = [
    (8, 8, 12),      # 0: deep black gatehouse interior
    (16, 17, 24),    # 1: dark shadowed passage
    (26, 28, 36),    # 2: wrought iron dark core
    (40, 44, 52),    # 3: wrought iron shadow
    (58, 63, 72),    # 4: forged iron body
    (80, 86, 96),    # 5: iron bevel mid
    (108, 115, 126), # 6: forged iron sheen
    (142, 148, 158), # 7: bright steel rivet/edge glint
    (62, 58, 52),    # 8: dark archway stone
    (88, 84, 78),    # 9: stone frame shadow
    (116, 111, 102), # 10: archway stone mid
    (144, 138, 126), # 11: archway stone light
    (170, 164, 152), # 12: archway stone highlight
    (74, 62, 48),    # 13: dark iron rust patina
    (96, 78, 58),    # 14: warm rust accent
    (184, 188, 196), # 15: specular iron tip
]

# 16-color Mega-Quake-inspired broken raw earth, warm umber soil & fractured bedrock (NO grass!)
EARTH_SLAB_PAL = [
    (22, 16, 12),    # 0: deep fissure shadow
    (42, 30, 20),    # 1: dark fractured umber
    (64, 46, 30),    # 2: rich upturned subsoil
    (88, 64, 40),    # 3: warm Mega-Quake earth brown
    (112, 82, 50),   # 4: mid ochre-brown dirt
    (138, 104, 66),  # 5: sunlit clay/earth edge
    (164, 130, 88),  # 6: dry sandy-ochre highlight
    (190, 160, 118), # 7: pale dusty crest highlight
    (52, 50, 48),    # 8: deep fractured bedrock
    (74, 71, 66),    # 9: dark slate-stone
    (98, 94, 86),    # 10: mid fractured limestone
    (124, 118, 108), # 11: weathered bedrock face
    (148, 140, 128), # 12: sunlit fractured rock
    (174, 164, 148), # 13: sharp rock ridge highlight
    (78, 58, 38),    # 14: soil-rock transition
    (128, 96, 62),   # 15: warm dusty rock vein
]

# 8-color A5I3 translucent VFX ramps
CRACK_RAMP = [
    (6, 5, 6),
    (18, 14, 12),
    (36, 28, 22),
    (62, 48, 36),
    (92, 74, 54),
    (126, 106, 80),
    (162, 142, 112),
    (198, 182, 154),
]

DUST_RAMP = [
    (82, 68, 48),
    (112, 92, 66),
    (142, 118, 86),
    (172, 146, 108),
    (198, 174, 134),
    (220, 198, 162),
    (238, 222, 192),
    (250, 242, 224),
]

QUAKE_RAMP = [
    (76, 54, 30),
    (114, 82, 42),
    (154, 114, 58),
    (192, 150, 82),
    (222, 186, 116),
    (242, 218, 160),
    (252, 240, 208),
    (255, 254, 246),
]

SWIRL_RAMP = [
    (58, 62, 76),
    (88, 96, 118),
    (126, 136, 162),
    (168, 176, 198),
    (206, 204, 212),
    (238, 226, 196),
    (254, 244, 222),
    (255, 255, 255),
]

SPARK_RAMP = [
    (128, 64, 18),
    (182, 102, 26),
    (226, 148, 42),
    (248, 188, 72),
    (255, 218, 118),
    (255, 238, 174),
    (255, 250, 222),
    (255, 255, 255),
]


# ---------------------------------------------------------------- procedural texture generators

def _gen_stone_wall():
    """64x64 seamless Old English ashlar limestone masonry."""
    w = h = 64
    rows = 8
    rh = h // rows
    out = []
    for y in range(h):
        row = y // rh
        ly = y % rh
        bw = 16 if (row % 2 == 0) else 16
        shift = (row * 8 + (4 if row % 3 == 0 else 0)) % bw
        for x in range(w):
            sx = (x + shift) % w
            col = sx // bw
            lx = sx % bw
            seed_val = _hash2(col, row, 42)
            # Subtle per-block tone (grey / warm limestone / occasional weathered sandstone)
            if seed_val < 0.12:
                base = 14
            elif seed_val < 0.24:
                base = 15
            else:
                base = 4 + int(seed_val * 5.2)
            grain = _hash2(x, y, 107)
            u, v = (x / w) * 2 - 1, (y / h) * 2 - 1
            n = fbm(u, v, seed=19, freq_x=4, freq_y=4, octaves=2)
            # Mortar seams (with slight organic wobble)
            wob = 1 if grain > 0.82 else 0
            if ly == 0 or lx == 0:
                idx = 0 if (ly == 0 and lx == 0) else 1
            elif ly == 1 and wob and grain > 0.90:
                idx = 2
            elif ly == 1:
                # Top chiseled edge highlight
                idx = min(10, (base if base <= 11 else 8) + 2)
            elif ly == rh - 1 or lx == bw - 1:
                # Bottom/right subtle bevel shadow
                idx = max(2, (base if base <= 11 else 5) - 2)
            else:
                if base in (14, 15):
                    idx = base if grain > 0.25 else 5
                else:
                    delta = 1 if (n > 0.62 and grain > 0.55) else (-1 if n < 0.36 else 0)
                    idx = max(2, min(10, base + delta))
                # Occasional weathered moss tucked right along top mortar seam
                if ly == 2 and n < 0.33 and seed_val > 0.65:
                    idx = 12 if grain < 0.5 else 13
            out.append(idx)
    return pltt16_texture("stone_wall", w, h, out, STONE_PAL)


def _gen_stone_trim():
    """64x64 dressed stone for arch voussoirs, tower battlements, parapets, and lintels."""
    w = h = 64
    out = []
    for y in range(h):
        ly = y % 16
        row = y // 16
        for x in range(w):
            lx = (x + (row % 2) * 8) % 16
            col = ((x + (row % 2) * 8) % w) // 16
            sv = _hash2(col, row, 91)
            grain = _hash2(x, y, 211)
            if ly == 0 or lx == 0:
                idx = 1
            elif ly in (1, 2):
                idx = 10 if ly == 1 else 9
            elif ly == 15 or lx == 15:
                idx = 2
            elif ly == 14:
                idx = 4
            else:
                base = 6 + int(sv * 3.0)
                if grain > 0.80:
                    base = min(10, base + 1)
                elif grain < 0.18:
                    base = max(4, base - 1)
                idx = base
            out.append(idx)
    return pltt16_texture("stone_trim", w, h, out, STONE_PAL)


def _gen_window_slit():
    """32x32 deep dark medieval stone lookout embrasure / arrow slit."""
    w = h = 32
    out = []
    for y in range(h):
        for x in range(w):
            # Arched dark window opening in center (x: 7..24, y: 5..26)
            dx = (x - 15.5) / 8.5
            dy = (y - 11.0) / 7.0
            in_arch = (y >= 11 and 7 <= x <= 24 and y <= 26) or (y < 11 and dx * dx + dy * dy <= 1.0)
            in_bevel = (y >= 11 and 5 <= x <= 26 and y <= 28) or (y < 11 and (dx * 0.82) ** 2 + ((y - 11.0) / 8.5) ** 2 <= 1.0)
            grain = _hash2(x, y, 311)
            if in_arch:
                # Deep dark recess with subtle inner stone jamb near edges
                if x in (7, 8) or y <= 6:
                    idx = 2
                elif x in (23, 24) or y >= 25:
                    idx = 1
                else:
                    idx = 0
            elif in_bevel:
                if y >= 27:
                    idx = 9 if grain > 0.3 else 8  # sunlit bottom sill
                elif x <= 6:
                    idx = 8  # sunlit left bevel
                elif x >= 25:
                    idx = 4  # shadowed right bevel
                else:
                    idx = 5 if y < 6 else 6
            else:
                # Stone border blocks
                if x in (0, 31) or y in (0, 31):
                    idx = 4
                elif y == 1 or x == 1:
                    idx = 9
                else:
                    idx = 7 if grain > 0.45 else 6
            out.append(idx)
    return pltt16_texture("window_slit", w, h, out, WINDOW_PAL)


def _gen_iron_gate():
    """64x64 heavy medieval barred wrought-iron portcullis gate in dark stone archway."""
    w = h = 64
    out = []
    bar_xs = (6, 15, 24, 33, 42, 51, 58)
    cross_ys = (12, 28, 44, 54)
    for y in range(h):
        for x in range(w):
            # Outer stone arch border at very top corners
            dx = (x - 31.5) / 31.0
            dy = (y - 18.0) / 17.5
            in_portal = (y >= 18) or (dx * dx + dy * dy <= 1.0)
            if not in_portal:
                ring = math.hypot(dx, dy)
                if ring < 1.12:
                    idx = 8
                else:
                    idx = 10 + (1 if ((x + y) % 9 < 4) else 0)
                out.append(idx)
                continue

            # Spiked bottom portcullis teeth (y = 55..62): triangular spikes aligned with vertical bars!
            on_bar = False
            bar_rel = 0
            for bx in bar_xs:
                d = x - bx
                if y <= 55:
                    if -2 <= d <= 2:
                        on_bar = True
                        bar_rel = d
                        break
                else:
                    # Taper to sharp iron point at y = 62
                    half_w = max(0.0, 2.2 * (1.0 - (y - 55) / 7.5))
                    if abs(d) <= half_w:
                        on_bar = True
                        bar_rel = d
                        break

            on_cross = any(abs(y - cy) <= 2 for cy in cross_ys) and y <= 56
            if on_bar and on_cross:
                # Riveted iron junction
                idx = 7 if (bar_rel == 0 and any(y == cy for cy in cross_ys)) else 5
            elif on_bar:
                if y > 56:
                    idx = 15 if bar_rel == 0 else 5
                else:
                    idx = {-2: 3, -1: 6, 0: 5, 1: 4, 2: 2}[bar_rel]
            elif on_cross:
                cy_rel = min((y - cy for cy in cross_ys if abs(y - cy) <= 2), key=abs)
                idx = {-2: 6, -1: 5, 0: 4, 1: 3, 2: 2}[cy_rel]
            else:
                # Deep shadowed castle tunnel behind bars
                idx = 1 if (y < 24 and abs(x - 32) < 18) else 0
            out.append(idx)
    return pltt16_texture("iron_gate", w, h, out, GATE_PAL)


def _gen_turf_slab():
    """32x32 Mega-Quake-inspired jagged fractured bedrock & upturned raw earth (no grass!)."""
    w = h = 32
    out = []
    for y in range(h):
        for x in range(w):
            u, v = (x / w) * 2 - 1, (y / h) * 2 - 1
            n1 = fbm(u, v, seed=73, freq_x=4, freq_y=4, octaves=3)
            n2 = fbm(u + 0.3, v - 0.2, seed=197, freq_x=6, freq_y=6, octaves=2)
            g = _hash2(x, y, 409)
            # Stratified raw earth crust on top/edges over fractured grey-brown bedrock — zero green!
            crack = abs(n2 - 0.50) < 0.045
            if crack and y > 2:
                idx = 0 if g < 0.55 else 1
            elif y < 5 + round(4.0 * (n1 - 0.5)):
                # Sunlit dusty ochre-stone fractured top ridge
                idx = 7 if (y <= 1 and g > 0.4) else (6 if n1 > 0.52 else 5)
            elif n1 > 0.52:
                # Warm Mega-Quake umber/ochre soil strata
                idx = max(2, min(6, 2 + int(n1 * 5.2)))
                if g > 0.78:
                    idx = min(7, idx + 1)
            else:
                # Angular fractured grey-brown bedrock
                idx = max(8, min(13, 8 + int((n1 * 0.7 + g * 0.35) * 6.5)))
            out.append(idx)
    return pltt16_texture("turf_slab", w, h, out, EARTH_SLAB_PAL)


def _gen_stone_chunk():
    """32x32 angular fractured limestone boulder texture."""
    w = h = 32
    out = []
    for y in range(h):
        for x in range(w):
            u, v = (x / w) * 2 - 1, (y / h) * 2 - 1
            n = fbm(u, v, seed=131, freq_x=4, freq_y=4, octaves=3)
            g = _hash2(x, y, 503)
            # Faceted rock tones
            val = clamp01(n * 0.85 + g * 0.20)
            idx = max(1, min(10, int(val * 10)))
            if abs(n - 0.48) < 0.035:
                idx = 1  # fracture crease
            out.append(idx)
    return pltt16_texture("stone_chunk", w, h, out, STONE_PAL)


# ---------------------------------------------------------------- A5I3 translucent VFX shaders

def _earth_crack_shader(u, v):
    r = math.hypot(u, v)
    if r >= 0.98:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    # 7 jagged main radial fissures + secondary forks
    min_d = 9.0
    for k in range(7):
        base_a = k * (2.0 * math.pi / 7.0) + 0.35
        da = math.atan2(math.sin(ang - base_a), math.cos(ang - base_a))
        zig = 0.075 * math.sin(r * 19.0 + k * 2.1) + 0.035 * math.cos(r * 37.0 - k * 1.4)
        w = 0.075 * (1.0 - 0.72 * r) + 0.014
        d = abs(da * max(r, 0.08) - zig * r) / w
        min_d = min(min_d, d)
        # Branch off at r > 0.35
        if r > 0.32:
            da2 = math.atan2(math.sin(ang - (base_a + 0.24 * (1 if k % 2 else -1))),
                             math.cos(ang - (base_a + 0.24 * (1 if k % 2 else -1))))
            d2 = abs(da2 * r - 0.04 * math.sin(r * 25.0 + k)) / (w * 0.72)
            min_d = min(min_d, d2)
    # Center crater void
    center = clamp01((0.22 - r) / 0.12)
    outer = clamp01((0.96 - r) / 0.16)
    crack_core = clamp01(1.0 - min_d / 0.85)
    crack_rim = clamp01(1.0 - min_d / 1.55)
    alpha = clamp01(max(center * 0.92, crack_rim * 0.95) * outer)
    heat = clamp01(0.55 * (1.0 - crack_core) * (1.0 - center * 0.9) + 0.18 * crack_rim)
    return heat, alpha


def _dust_puff_shader(u, v):
    r = math.hypot(u, v)
    if r >= 0.98:
        return 0.0, 0.0
    n = fbm(u, v, seed=29, freq_x=4, freq_y=4, octaves=3)
    billow = 1.0 - clamp01((r - 0.18 + 0.24 * (n - 0.5)) / 0.74)
    alpha = clamp01((billow ** 1.35) * 0.92)
    # Top-lit billowing cloud
    heat = clamp01(0.32 + 0.42 * (v * 0.5 + 0.5) + 0.28 * n)
    return heat, alpha


def _quake_ring_shader(u, v):
    r = math.hypot(u, v)
    if r >= 0.99:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    jag = 0.04 * math.sin(ang * 14.0) + 0.025 * math.cos(ang * 23.0 + 1.2)
    rj = r + jag
    main = math.exp(-((rj - 0.78) / 0.085) ** 2)
    inner = 0.62 * math.exp(-((rj - 0.58) / 0.12) ** 2) * (0.65 + 0.35 * math.sin(ang * 18.0))
    fade = clamp01((0.99 - r) / 0.09)
    alpha = clamp01(max(main, inner) * fade)
    heat = clamp01(0.28 + 0.68 * main + 0.22 * inner)
    return heat, alpha


def _grind_swirl_shader(u, v):
    """Concentric high-speed spinning impact vortex around the Shoot Block ball."""
    r = math.hypot(u, v)
    if r >= 0.99 or r < 0.12:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    rings = 0.5 + 0.5 * math.sin(r * 28.0 + ang * 3.0)
    spiral = (0.5 + 0.5 * math.sin(ang * 4.0 + r * 14.0)) ** 1.4
    band1 = math.exp(-((r - 0.38) / 0.11) ** 2)
    band2 = math.exp(-((r - 0.68) / 0.12) ** 2)
    band3 = 0.75 * math.exp(-((r - 0.87) / 0.07) ** 2)
    env = clamp01((r - 0.12) / 0.12) * clamp01((0.99 - r) / 0.11)
    alpha = clamp01((0.55 * max(band1, band2, band3) + 0.45 * spiral * rings) * env)
    heat = clamp01(0.35 + 0.45 * band1 + 0.32 * spiral + 0.20 * band2)
    return heat, alpha


def _stone_spark_shader(u, v):
    t = (v + 1.0) * 0.5
    width = 0.34 * (1.0 - 0.78 * t) + 0.05
    d = abs(u) / width
    if d >= 1.4:
        return 0.0, 0.0
    end_fade = clamp01(t / 0.10) * clamp01((1.0 - t) / 0.16)
    core = clamp01(1.0 - d)
    glow = clamp01(1.0 - d / 1.4)
    return clamp01(0.32 + 0.68 * (core ** 1.2)), clamp01(glow * end_fade)


def _air_cone_shader(u, v):
    t = (1.0 - v) * 0.5
    nose_cap = math.exp(-((t - 0.14) / 0.13) ** 2)
    ang = (u + 1.0) * math.pi
    streaks = (
        0.55 * (0.5 + 0.5 * math.sin(ang * 5.0 + t * 14.0)) ** 1.6
        + 0.45 * (0.5 + 0.5 * math.cos(ang * 9.0 - t * 10.0)) ** 1.8
    )
    fade_nose = clamp01(t / 0.06)
    fade_tail = clamp01((1.0 - t) / 0.42) ** 1.3
    return clamp01(0.45 + 0.55 * nose_cap + 0.35 * streaks), clamp01((0.72 * nose_cap + 0.78 * streaks) * fade_nose * fade_tail)


def _air_ring_shader(u, v):
    r = math.hypot(u, v)
    if r >= 0.99 or r < 0.40:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    wisp = 0.75 + 0.25 * math.sin(ang * 6.0 + r * 10.0)
    band = math.exp(-((r - 0.78) / 0.11) ** 2)
    inner = 0.45 * math.exp(-((r - 0.62) / 0.09) ** 2)
    env = clamp01((0.99 - r) / 0.08) * clamp01((r - 0.40) / 0.14)
    return clamp01(0.55 + 0.45 * band), clamp01(max(band, inner) * wisp * env)


def build_textures(names):
    from nitro import effectmodel

    pltt_gens = {
        "stone_wall": _gen_stone_wall,
        "stone_trim": _gen_stone_trim,
        "window_slit": _gen_window_slit,
        "iron_gate": _gen_iron_gate,
        "turf_slab": _gen_turf_slab,
        "stone_chunk": _gen_stone_chunk,
    }
    a5i3_specs = {
        "earth_crack": ((64, 64), _earth_crack_shader, CRACK_RAMP),
        "dust_puff": ((32, 32), _dust_puff_shader, DUST_RAMP),
        "quake_ring": ((64, 64), _quake_ring_shader, QUAKE_RAMP),
        "grind_swirl": ((64, 64), _grind_swirl_shader, SWIRL_RAMP),
        "stone_spark": ((32, 32), _stone_spark_shader, SPARK_RAMP),
        # Leave texture memory for the impact effects with all three defenders on screen.
        "air_cone": ((32, 32), _air_cone_shader, SWIRL_RAMP),
        "air_ring": ((32, 32), _air_ring_shader, SWIRL_RAMP),
    }
    out = []
    for name in names:
        if name in pltt_gens:
            out.append(pltt_gens[name]())
        else:
            size, shader, pal = a5i3_specs[name]
            idx, alp = paint_a5i3(size, shader)
            out.append(effectmodel.texture(name, *size, idx, alp, pal, effectmodel.FORMAT_A5I3))
    return out


# ---------------------------------------------------------------- 3D geometry helpers

def _shade(normal, y_pos, y_max=124.0, ao=1.0, tint=(1.0, 1.0, 1.0)):
    """Directional daylight + cool sky ambient + ground ambient occlusion."""
    n = unit(normal)
    ndotl = max(0.0, dot(n, LIGHT_DIR))
    sky = 0.5 + 0.5 * n[1]
    height_ao = 0.78 + 0.22 * clamp01(y_pos / max(1.0, y_max))
    # Subtle warm sun + cool grey-blue shadow bounce
    lit = (0.48 + 0.52 * ndotl) * (0.86 + 0.14 * sky) * height_ao * ao
    r = clamp01(lit * (1.03 if ndotl > 0.3 else 0.96) * tint[0])
    g = clamp01(lit * 1.00 * tint[1])
    b = clamp01(lit * (0.96 if ndotl > 0.3 else 1.04) * tint[2])
    return (r, g, b)


def _quad(p0, p1, p2, p3, uv0, uv1, uv2, uv3, outward, ao=1.0, tint=(1.0, 1.0, 1.0)):
    """Outward-facing CCW quad verified against `outward` normal."""
    pts = [p0, p1, p2, p3]
    uvs = [uv0, uv1, uv2, uv3]
    n = cross(sub3(pts[1], pts[0]), sub3(pts[2], pts[0]))
    if dot(n, outward) < 0:
        pts, uvs = pts[::-1], uvs[::-1]
    return [(p, uv, _shade(outward, p[1], ao=ao, tint=tint)) for p, uv in zip(pts, uvs)]


def _tri(p0, p1, p2, uv0, uv1, uv2, outward, ao=1.0, tint=(1.0, 1.0, 1.0)):
    pts = [p0, p1, p2]
    uvs = [uv0, uv1, uv2]
    n = cross(sub3(pts[1], pts[0]), sub3(pts[2], pts[0]))
    if dot(n, outward) < 0:
        pts, uvs = pts[::-1], uvs[::-1]
    return [(p, uv, _shade(outward, p[1], ao=ao, tint=tint)) for p, uv in zip(pts, uvs)]


def _box(x0, x1, y0, y1, z0, z1, tile=24.0, skip=(), ao=1.0, tint=(1.0, 1.0, 1.0)):
    """Closed 3D box with world-scaled tiling UVs and outward CCW winding."""
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    u_x, u_y, u_z = dx / tile, dy / tile, dz / tile
    faces = []
    if "+z" not in skip:  # Front (+Z)
        faces.append(_quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
                           (0, u_y), (u_x, u_y), (u_x, 0), (0, 0), (0, 0, 1), ao, tint))
    if "-z" not in skip:  # Back (-Z)
        faces.append(_quad((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0),
                           (0, u_y), (u_x, u_y), (u_x, 0), (0, 0), (0, 0, -1), ao * 0.92, tint))
    if "-x" not in skip:  # Left (-X)
        faces.append(_quad((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0),
                           (0, u_y), (u_z, u_y), (u_z, 0), (0, 0), (-1, 0, 0), ao, tint))
    if "+x" not in skip:  # Right (+X)
        faces.append(_quad((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1),
                           (0, u_y), (u_z, u_y), (u_z, 0), (0, 0), (1, 0, 0), ao * 0.95, tint))
    if "+y" not in skip:  # Top (+Y)
        faces.append(_quad((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0),
                           (0, u_z), (u_x, u_z), (u_x, 0), (0, 0), (0, 1, 0), ao * 1.04, tint))
    if "-y" not in skip:  # Bottom (-Y)
        faces.append(_quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1),
                           (0, u_z), (u_x, u_z), (u_x, 0), (0, 0), (0, -1, 0), ao * 0.72, tint))
    return faces


# ---------------------------------------------------------------- Old English Castle geometry
# Castle coordinate conventions:
#   Front wall face at z = 0 (facing +Z toward enemy / camera), depth back to z = -30.
#   Towers centered at x = -46 and x = +46 (standing platform top y = 114, battlements y = 122).
#   Central curtain wall x = -34..+34 (height y = 100), raised stone arch crest at y = 122!

CASTLE_Z_FRONT = 0.0
CASTLE_Z_BACK = -30.0
TOWER_X = 46.0
TOWER_Y_DECK = 114.0
ARCH_Y_CREST = 122.0


def build_curtain_wall():
    """Central Old English fortress curtain wall + stepped plinth + top walkway parapet."""
    polys = []
    # Main curtain wall block (x = -34..34, y = 0..100, z = -28..0)
    polys += _box(-34.0, 34.0, 0.0, 100.0, -28.0, 0.0, tile=22.0, skip=("-y",))
    # Heavy battered base plinth along bottom (y = 0..12, projects 3.5u forward & back)
    polys += _box(-35.0, -17.0, 0.0, 12.0, -30.5, 3.5, tile=20.0, skip=("-y",))
    polys += _box(17.0, 35.0, 0.0, 12.0, -30.5, 3.5, tile=20.0, skip=("-y",))
    # Slight lower walkway string-course band across wall at y = 48..52 (breaks up flat silhouette!)
    polys += _box(-34.5, 34.5, 46.0, 50.0, -29.0, 1.4, tile=18.0, skip=("-y",))
    # Upper stone parapet lip (y = 97..104) left & right of central arch
    polys += _box(-35.0, -22.0, 97.0, 104.5, -29.5, 2.0, tile=16.0)
    polys += _box(22.0, 35.0, 97.0, 104.5, -29.5, 2.0, tile=16.0)
    return polys


def build_center_arch():
    """Sculpted 3D curved stone arch rising above the central curtain wall (crest at y = 122)
    with radial voussoir ribs matching the design document."""
    polys = []
    segs = 8
    x_span = 24.5
    y_base = 100.0
    y_rise = 22.0  # crest = 122.0
    z0, z1 = -24.0, 2.6
    thick = 8.5

    def arch_pt(i, outer=True):
        u = i / segs  # 0..1 left to right
        ang = math.pi * (1.0 - u)  # pi..0
        x = x_span * math.cos(ang)
        s = math.sin(ang)
        if outer:
            y = y_base + y_rise * (s ** 0.85)
        else:
            x *= 0.82
            y = y_base + max(0.0, (y_rise - thick) * (s ** 0.85))
        return x, y

    for i in range(segs):
        x0o, y0o = arch_pt(i, True)
        x1o, y1o = arch_pt(i + 1, True)
        x0i, y0i = arch_pt(i, False)
        x1i, y1i = arch_pt(i + 1, False)
        # Outward radial normal for top curved rim
        nx, ny = -(y1o - y0o), (x1o - x0o)
        if ny < 0:
            nx, ny = -nx, -ny
        # Front voussoir stone face (+Z)
        polys.append(_quad((x0i, y0i, z1), (x1i, y1i, z1), (x1o, y1o, z1), (x0o, y0o, z1),
                           (0, 1), (1, 1), (1, 0), (0, 0), (0, 0, 1), ao=1.04))
        # Back voussoir face (-Z)
        polys.append(_quad((x1i, y1i, z0), (x0i, y0i, z0), (x0o, y0o, z0), (x1o, y1o, z0),
                           (0, 1), (1, 1), (1, 0), (0, 0), (0, 0, -1), ao=0.92))
        # Curved top deck of the arch (+Y/outward)
        polys.append(_quad((x0o, y0o, z1), (x1o, y1o, z1), (x1o, y1o, z0), (x0o, y0o, z0),
                           (0, 1.5), (1, 1.5), (1, 0), (0, 0), (nx, ny, 0), ao=1.08))
        # Spandrel fill between inner arch curve and y_base (front + back) so the arch is solid stone!
        polys.append(_quad((x0i, y_base, z1 - 1.4), (x1i, y_base, z1 - 1.4), (x1i, y1i, z1 - 1.4), (x0i, y0i, z1 - 1.4),
                           (0, 0.8), (0.8, 0.8), (0.8, 0), (0, 0), (0, 0, 1), ao=0.86))
        polys.append(_quad((x1i, y_base, z0 + 1.4), (x0i, y_base, z0 + 1.4), (x0i, y0i, z0 + 1.4), (x1i, y1i, z0 + 1.4),
                           (0, 0.8), (0.8, 0.8), (0.8, 0), (0, 0), (0, 0, -1), ao=0.82))
    # Subtle level crown stone plinth at very top of arch (x = -8..8, y = 120..122.2) so Main User's boots sit cleanly!
    polys += _box(-8.0, 8.0, 119.5, ARCH_Y_CREST, -18.0, -2.0, tile=16.0, skip=("-y",))
    return polys


def build_tower(side):
    """Full-3D flanking Old English stone tower (side = -1 left, +1 right) with corbelled crown & battlements."""
    cx = side * TOWER_X
    x0, x1 = cx - 13.5, cx + 13.5
    z0, z1 = -28.0, 4.5  # projects 4.5u proud in front of curtain wall!
    polys = []
    # Main tower shaft (y = 0..114)
    polys += _box(x0, x1, 0.0, TOWER_Y_DECK, z0, z1, tile=22.0, skip=("-y",))
    # Heavy lower tower plinth (y = 0..16, wider by 2.5u)
    polys += _box(x0 - 2.5, x1 + 2.5, 0.0, 16.0, z0 - 2.5, z1 + 2.5, tile=20.0, skip=("-y",))
    # Mid-height stone belt course (y = 56..60)
    polys += _box(x0 - 1.0, x1 + 1.0, 56.0, 60.0, z0 - 1.0, z1 + 1.0, tile=16.0)
    # Corbelled overhanging battlement deck collar (y = 109..114.2) + raised watch deck (y = 114..118)
    polys += _box(x0 - 1.8, x1 + 1.8, 109.0, TOWER_Y_DECK + 0.2, z0 - 1.8, z1 + 1.8, tile=16.0)
    polys += _box(x0 + 2.0, x1 - 2.0, TOWER_Y_DECK, TOWER_Y_DECK + 4.0, z0 + 2.0, z1 - 2.0, tile=16.0, skip=("-y",))

    # Crenellated battlements wrapping all 4 edges! (4 front merlons matching the sketch!)
    mx0, mx1 = x0 - 1.8, x1 + 1.8
    mz0, mz1 = z0 - 1.8, z1 + 1.8
    my0, my1 = TOWER_Y_DECK, TOWER_Y_DECK + 8.0
    merlon_d = 3.2
    # Front 4 merlons (+Z edge)
    for k in range(4):
        u0 = mx0 + k * ((mx1 - mx0) / 4.0) + 0.7
        u1 = mx0 + (k + 1) * ((mx1 - mx0) / 4.0) - 0.7
        polys += _box(u0, u1, my0, my1, mz1 - merlon_d, mz1, tile=14.0, skip=("-y",))
    # Back 3 merlons (-Z edge)
    for k in range(3):
        u0 = mx0 + k * ((mx1 - mx0) / 3.0) + 1.2
        u1 = mx0 + (k + 1) * ((mx1 - mx0) / 3.0) - 1.2
        polys += _box(u0, u1, my0, my1, mz0, mz0 + merlon_d, tile=14.0, skip=("-y",))
    # Left & Right side merlons (2 intermediate merlons per side between front & back corners)
    for sz0, sz1 in ((mz0 + 7.5, mz0 + 14.5), (mz0 + 18.5, mz0 + 25.5)):
        polys += _box(mx0, mx0 + merlon_d, my0, my1, sz0, sz1, tile=14.0, skip=("-y",))
        polys += _box(mx1 - merlon_d, mx1, my0, my1, sz0, sz1, tile=14.0, skip=("-y",))
    return polys


def build_lookout_windows():
    """All recessed stone lookout points: 3 stacked on each tower front (+ 2 outer-side slits)
    plus 4 windows on the central curtain wall, matching the design document."""
    polys = []

    def add_front_window(cx, cy, w, h, z_face):
        x0, x1 = cx - w * 0.5, cx + w * 0.5
        y0, y1 = cy - h * 0.5, cy + h * 0.5
        z = z_face + 0.55
        polys.append(_quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z),
                           (0, 1), (1, 1), (1, 0), (0, 0), (0, 0, 1), ao=0.95))

    def add_side_window(x_face, cy, cz, w, h, side):
        z0, z1 = cz - w * 0.5, cz + w * 0.5
        y0, y1 = cy - h * 0.5, cy + h * 0.5
        x = x_face + side * 0.55
        if side > 0:
            polys.append(_quad((x, y0, z1), (x, y0, z0), (x, y1, z0), (x, y1, z1),
                               (0, 1), (1, 1), (1, 0), (0, 0), (1, 0, 0), ao=0.92))
        else:
            polys.append(_quad((x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0),
                               (0, 1), (1, 1), (1, 0), (0, 0), (-1, 0, 0), ao=0.95))

    # 3 stacked lookout points on left & right tower fronts (z = +4.5)
    for side in (-1, 1):
        tx = side * TOWER_X
        for wy in (95.0, 74.0, 42.0):
            add_front_window(tx, wy, 9.5, 13.5, 4.5)
        # 2 outer-side lookout slits per tower for rich 3D side silhouette
        for wy in (92.0, 46.0):
            add_side_window(tx + side * 13.5, wy, -11.5, 8.5, 13.0, side)

    # 4 lookout windows on the central curtain wall (2 upper-inner, 2 lower-outer, matching the sketch!)
    add_front_window(-15.5, 76.0, 11.5, 11.5, 0.0)
    add_front_window(15.5, 76.0, 11.5, 11.5, 0.0)
    add_front_window(-26.0, 56.0, 9.5, 10.5, 0.0)
    add_front_window(26.0, 56.0, 9.5, 10.5, 0.0)
    return polys


def build_gate_frame():
    """Sturdy Old English stone gatehouse pillars & arched stone lintel flanking the portcullis gate."""
    polys = []
    # Left & Right chamfered stone gatehouse pillars (x = ±15..±20.5, y = 0..42, z = -3..4.2)
    polys += _box(-20.5, -14.5, 0.0, 41.0, -3.0, 4.2, tile=16.0, skip=("-y",))
    polys += _box(14.5, 20.5, 0.0, 41.0, -3.0, 4.2, tile=16.0, skip=("-y",))
    # Pillar capstones
    polys += _box(-21.5, -13.8, 39.0, 43.0, -3.5, 5.0, tile=14.0)
    polys += _box(13.8, 21.5, 39.0, 43.0, -3.5, 5.0, tile=14.0)
    # Heavy stone lintel beam across top of gate (y = 38.5..44.5)
    polys += _box(-18.0, 18.0, 38.5, 44.5, -3.5, 4.5, tile=16.0)
    return polys


def build_iron_portcullis():
    """Barred wrought-iron portcullis gate recessed between the gatehouse pillars (z = +0.6)."""
    return [
        _quad((-15.0, 0.0, 0.65), (15.0, 0.0, 0.65), (15.0, 39.5, 0.65), (-15.0, 39.5, 0.65),
              (0, 1), (1, 1), (1, 0), (0, 0), (0, 0, 1), ao=0.96),
    ]


# ---------------------------------------------------------------- Ground Breakup & VFX meshes

def build_turf_slab_mesh():
    """Jagged Mega-Quake-style fractured rock & raw earth eruption ridge (angular twin peaks, no grass)."""
    polys = []
    # Base footprint (-10..10, y=-2, z=-5..5) tapering up to jagged fractured rock peaks!
    b0 = (-10.0, -2.0, 5.2)
    b1 = (0.0,   -2.0, 6.4)
    b2 = (10.0,  -2.0, 4.8)
    b3 = (8.5,   -2.0, -4.6)
    b4 = (-8.5,  -2.0, -4.8)
    pL = (-4.2,  14.8, 0.8)   # tall sharp left peak
    pR = (4.6,   11.6, 1.2)   # secondary sharp right peak
    mid = (0.2,  8.8,  2.2)   # jagged saddle ridge

    # Front faceted rock faces
    polys.append(_tri(b0, b1, pL, (0, 1), (0.5, 1), (0.25, 0), (-0.2, 0.35, 0.92), ao=0.98))
    polys.append(_tri(b1, mid, pL, (0.5, 1), (0.5, 0.35), (0.25, 0), (0.0, 0.35, 0.94), ao=1.02))
    polys.append(_tri(b1, b2, pR, (0.5, 1), (1.0, 1), (0.75, 0.1), (0.2, 0.35, 0.92), ao=0.94))
    polys.append(_tri(b1, pR, mid, (0.5, 1), (0.75, 0.1), (0.5, 0.35), (0.0, 0.35, 0.94), ao=0.96))
    # Back faceted rock faces
    polys.append(_tri(b4, pL, b3, (0, 1), (0.3, 0), (1, 1), (-0.1, 0.35, -0.92), ao=0.84))
    polys.append(_tri(pL, pR, b3, (0.3, 0), (0.75, 0.1), (1, 1), (0.1, 0.40, -0.90), ao=0.86))
    # Left & right jagged fractured flanks
    polys.append(_tri(b4, b0, pL, (0, 1), (0.7, 1), (0.35, 0), (-0.94, 0.32, 0.0), ao=0.94))
    polys.append(_tri(b2, b3, pR, (0, 1), (0.7, 1), (0.35, 0), (0.94, 0.32, 0.0), ao=0.88))
    # Top fractured ridge bevels
    polys.append(_tri(pL, mid, pR, (0.2, 0), (0.5, 0.3), (0.8, 0.05), (0.0, 0.95, 0.25), ao=1.06))
    return polys


def build_boulder_mesh():
    """Chunky 3D faceted limestone boulder (octahedral prism, radius ~5.5u)."""
    top = (0.4, 5.4, -0.3)
    bot = (-0.3, -4.8, 0.2)
    ring = [
        (-5.2, 0.5, 2.2),
        (0.2, -0.4, 5.4),
        (5.1, 0.8, 1.8),
        (3.8, -0.6, -4.4),
        (-3.6, 0.2, -4.6),
    ]
    polys = []
    n = len(ring)
    for i in range(n):
        a, b = ring[i], ring[(i + 1) % n]
        out_u = unit((a[0] + b[0], 3.2, a[2] + b[2]))
        out_d = unit((a[0] + b[0], -3.2, a[2] + b[2]))
        polys.append(_tri(a, b, top, (0, 1), (1, 1), (0.5, 0), out_u, ao=1.02))
        polys.append(_tri(b, a, bot, (1, 0), (0, 0), (0.5, 1), out_d, ao=0.82))
    return polys


def build_ground_quad(size=1.0):
    """Flat horizontal quad on XZ plane (facing +Y) for ground cracks & ground shockwave rings."""
    s = size
    return [
        [((-s, 0.0, s), (0, 1), (1, 1, 1)),
         ((s, 0.0, s), (1, 1), (1, 1, 1)),
         ((s, 0.0, -s), (1, 0), (1, 1, 1)),
         ((-s, 0.0, -s), (0, 0), (1, 1, 1))],
    ]


def build_billboard_quad(size=1.0):
    """Unit quad in XY plane (facing +Z) for dust clouds, swirling ball rings, and sparks."""
    s = size
    return [
        [((-s, -s, 0.0), (0, 1), (1, 1, 1)),
         ((s, -s, 0.0), (1, 1), (1, 1, 1)),
         ((s, s, 0.0), (1, 0), (1, 1, 1)),
         ((-s, s, 0.0), (0, 0), (1, 1, 1))],
    ]


def build_spark_quad():
    """Elongated spark streak along +Y from origin (0..1) for radial stone-impact sparks."""
    return [
        [((-0.5, 0.0, 0.0), (0, 1), (1, 1, 1)),
         ((0.5, 0.0, 0.0), (1, 1), (1, 1, 1)),
         ((0.5, 1.0, 0.0), (1, 0), (1, 1, 1)),
         ((-0.5, 1.0, 0.0), (0, 0), (1, 1, 1))],
    ]


def build_air_cone_mesh(length=48.0, r_nose=1.6, r_mid=5.8, r_tail=0.8, segs=10):
    rings = [
        (-2.6, r_nose,       0.00),
        (1.2,  r_mid * 0.78, 0.16),
        (9.5,  r_mid,        0.38),
        (24.0, r_mid * 0.68, 0.70),
        (length, r_tail,     1.00),
    ]
    polys = []
    for ri in range(len(rings) - 1):
        z0, r0, v0 = rings[ri]
        z1, r1, v1 = rings[ri + 1]
        for s in range(segs):
            a0 = s * (2.0 * math.pi / segs)
            a1 = (s + 1) * (2.0 * math.pi / segs)
            u0, u1 = s / segs, (s + 1) / segs
            p00 = (math.cos(a0) * r0, math.sin(a0) * r0, z0)
            p10 = (math.cos(a1) * r0, math.sin(a1) * r0, z0)
            p11 = (math.cos(a1) * r1, math.sin(a1) * r1, z1)
            p01 = (math.cos(a0) * r1, math.sin(a0) * r1, z1)
            polys.append([(p00, (u0, v0), (1, 1, 1)), (p10, (u1, v0), (1, 1, 1)),
                          (p11, (u1, v1), (1, 1, 1)), (p01, (u0, v1), (1, 1, 1))])
    return polys
