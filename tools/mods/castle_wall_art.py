"""Textures and full-3D procedural meshes for キャッスルウォール (Castle Wall):
weathered cool-grey English brick castle wall with crenellated battlements,
corbelled parapet, buttress pilasters, narrow arrow slits, straight split-earth
trench fissure, tumbling turf/earth slabs, stone debris, and Shoot Block grind VFX."""

import math
import struct

from hissatsu_kit import clamp01, cross, dot, sub3, unit

FORMAT_PLTT16 = 3
LIGHT_DIR = unit((-0.38, 0.74, 0.55))


# ---------------------------------------------------------------- noise & texture packing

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
    """Opaque DS 4bpp PLTT16 texture (format 3): hardware Z-buffered opaque pass."""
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

# 16-color cool-grey English castle stone-brick palette (distinct from Garrison's warm limestone!)
GREY_BRICK_PAL = [
    (24, 28, 34),    # 0: deep dark mortar crevice
    (42, 46, 54),    # 1: shadow mortar seam
    (62, 67, 76),    # 2: dark slate-grey brick
    (78, 84, 94),    # 3: weathered deep grey brick
    (95, 101, 112),  # 4: mid-dark English grey stone
    (112, 118, 128), # 5: classic cool grey castle brick
    (128, 134, 144), # 6: mid grey ashlar stone
    (145, 151, 160), # 7: light grey stone face
    (163, 168, 176), # 8: sunlit grey brick
    (181, 186, 194), # 9: crisp chiselled bevel highlight
    (200, 204, 212), # 10: bright top-edge stone glint
    (220, 224, 230), # 11: pale weathered highlight
    (66, 78, 66),    # 12: subtle cool dark moss
    (84, 98, 80),    # 13: weathered lichen accent
    (88, 90, 96),    # 14: neutral granite variation
    (122, 124, 130), # 15: pale granite brick variation
]

# 16-color deep arrow-slit embrasure palette
SLIT_PAL = [
    (8, 10, 14),     # 0: pitch-black interior
    (16, 19, 26),    # 1: deep recess shadow
    (28, 32, 42),    # 2: inner jamb shadow
    (44, 49, 58),    # 3: dark chamfer stone
    (64, 70, 80),    # 4: shaded surround
    (86, 92, 102),   # 5: mid-dark surround
    (110, 116, 126), # 6: mid grey frame
    (134, 140, 150), # 7: stone frame face
    (158, 164, 174), # 8: sunlit sill/lintel
    (184, 189, 198), # 9: bright chamfer edge
    (206, 210, 218), # 10: top highlight
    (38, 42, 50),    # 11: mortar
    (96, 102, 112),  # 12: mid stone
    (70, 82, 68),    # 13: faint moss
    (122, 128, 138), # 14: light jamb
    (22, 25, 34),    # 15: deep slot
]

# 16-color canon IE3 broken-earth palette (inspired by The Wall, The Mountain, Mega Quake — rich warm chestnut/umber/ochre soil & fractured earth, zero green!)
EARTH_SLAB_PAL = [
    (28, 18, 10),    # 0: deep chasm shadow
    (52, 34, 18),    # 1: dark fractured umber
    (76, 50, 26),    # 2: rich upturned earth
    (102, 68, 34),   # 3: warm IE3 chestnut soil
    (128, 88, 44),   # 4: mid ochre-brown earth
    (154, 110, 56),  # 5: warm golden-ochre ridge
    (180, 136, 74),  # 6: sunlit dry-earth highlight
    (206, 166, 102), # 7: bright sandy-ochre rim
    (62, 56, 48),    # 8: deep earth-stained rock
    (86, 78, 68),    # 9: dark weathered bedrock
    (112, 102, 88),  # 10: mid fractured stone
    (138, 128, 112), # 11: weathered stone ridge
    (164, 152, 134), # 12: sunlit stone facet
    (190, 178, 158), # 13: crisp rock highlight
    (90, 62, 34),    # 14: soil-rock blend
    (142, 104, 60),  # 15: warm dusty clay vein
]

# 8-color A5I3 translucent VFX ramps (matched to canon IE3 The Wall / Mountain / Mega Quake hues!)
CRACK_RAMP = [
    (24, 14, 6),
    (46, 28, 12),
    (74, 46, 20),
    (104, 68, 30),
    (136, 94, 44),
    (166, 122, 62),
    (194, 154, 88),
    (218, 184, 122),
]

DUST_RAMP = [
    (122, 102, 68),
    (146, 124, 84),
    (168, 145, 100),
    (188, 165, 118),
    (206, 184, 138),
    (222, 203, 160),
    (236, 222, 184),
    (248, 240, 214),
]

QUAKE_RAMP = [
    (74, 62, 46),
    (110, 92, 64),
    (148, 126, 88),
    (184, 160, 114),
    (214, 192, 146),
    (236, 220, 182),
    (248, 240, 218),
    (255, 254, 248),
]

SWIRL_RAMP = [
    (54, 62, 78),
    (84, 96, 120),
    (122, 136, 164),
    (166, 178, 202),
    (206, 212, 224),
    (236, 234, 224),
    (252, 248, 236),
    (255, 255, 255),
]

SPARK_RAMP = [
    (132, 68, 20),
    (184, 106, 28),
    (228, 152, 44),
    (248, 192, 76),
    (255, 220, 124),
    (255, 240, 178),
    (255, 250, 224),
    (255, 255, 255),
]

STREAK_RAMP = [
    (88, 110, 148),
    (118, 142, 182),
    (150, 174, 212),
    (182, 204, 234),
    (210, 226, 246),
    (232, 242, 252),
    (246, 250, 255),
    (255, 255, 255),
]


# ---------------------------------------------------------------- procedural texture generators

def _gen_grey_brick():
    """64x64 seamless classic English grey-brick castle masonry (running bond)."""
    w = h = 64
    rows = 8
    rh = h // rows
    out = []
    for y in range(h):
        row = y // rh
        ly = y % rh
        bw = 16
        shift = (row % 2) * 8 + ((row // 2) % 2) * 2
        for x in range(w):
            sx = (x + shift) % w
            col = sx // bw
            lx = sx % bw
            sv = _hash2(col, row, 53)
            grain = _hash2(x, y, 137)
            u, v = (x / w) * 2 - 1, (y / h) * 2 - 1
            n = fbm(u, v, seed=31, freq_x=4, freq_y=4, octaves=2)
            # Per-brick cool-grey tone variation
            if sv < 0.14:
                base = 14
            elif sv < 0.28:
                base = 15
            else:
                base = 4 + int(sv * 4.8)
            # Crisp dark mortar lines + chiseled top/left bevel highlights
            if ly == 0 or lx == 0:
                idx = 0 if (ly == 0 and lx == 0) else 1
            elif ly == 1 and grain > 0.90:
                idx = 2
            elif ly == 1:
                idx = min(10, (base if base <= 11 else 8) + 2)
            elif lx == 1:
                idx = min(9, (base if base <= 11 else 7) + 1)
            elif ly == rh - 1 or lx == bw - 1:
                idx = max(2, (base if base <= 11 else 5) - 2)
            else:
                if base in (14, 15):
                    idx = base if grain > 0.22 else 6
                else:
                    delta = 1 if (n > 0.60 and grain > 0.50) else (-1 if n < 0.36 else 0)
                    idx = max(2, min(10, base + delta))
                if ly == 2 and n < 0.30 and sv > 0.72:
                    idx = 12 if grain < 0.5 else 13
            out.append(idx)
    return pltt16_texture("grey_brick", w, h, out, GREY_BRICK_PAL)


def _gen_grey_trim():
    """64x64 dressed heavy English coping & parapet stone blocks."""
    w = h = 64
    out = []
    for y in range(h):
        ly = y % 16
        row = y // 16
        for x in range(w):
            lx = (x + (row % 2) * 8) % 16
            col = ((x + (row % 2) * 8) % w) // 16
            sv = _hash2(col, row, 97)
            grain = _hash2(x, y, 223)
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
    return pltt16_texture("grey_trim", w, h, out, GREY_BRICK_PAL)


def _gen_arrow_slit():
    """32x32 narrow medieval English castle crosslet / arched arrow slit embrasure."""
    w = h = 32
    out = []
    for y in range(h):
        for x in range(w):
            # Vertical slit (x: 13..18, y: 5..27) + small crosslet notch (x: 10..21, y: 14..17)
            in_slit = (13 <= x <= 18 and 5 <= y <= 27) or (10 <= x <= 21 and 14 <= y <= 17)
            in_bevel = (11 <= x <= 20 and 3 <= y <= 29) or (8 <= x <= 23 and 12 <= y <= 19)
            grain = _hash2(x, y, 317)
            if in_slit:
                if x in (13, 18) or y in (5, 27):
                    idx = 2
                else:
                    idx = 0
            elif in_bevel:
                if y >= 28 or (y in (18, 19) and (x < 13 or x > 18)):
                    idx = 9
                elif x <= 12:
                    idx = 8
                elif x >= 19:
                    idx = 4
                else:
                    idx = 5
            else:
                if x in (0, 31) or y in (0, 31) or y == 16:
                    idx = 3
                elif y in (1, 17) or x == 1:
                    idx = 9
                else:
                    idx = 7 if grain > 0.45 else 6
            out.append(idx)
    return pltt16_texture("arrow_slit", w, h, out, SLIT_PAL)


def _gen_turf_slab():
    """32x32 canon IE3 Mega-Quake/The-Wall style fractured chestnut-ochre upturned earth & rocky soil (no green!)."""
    w = h = 32
    out = []
    for y in range(h):
        for x in range(w):
            u, v = (x / w) * 2 - 1, (y / h) * 2 - 1
            n1 = fbm(u, v, seed=79, freq_x=4, freq_y=4, octaves=3)
            n2 = fbm(u + 0.25, v - 0.15, seed=199, freq_x=6, freq_y=6, octaves=2)
            g = _hash2(x, y, 419)
            crack = abs(n2 - 0.50) < 0.048
            if crack and y > 2:
                idx = 0 if g < 0.55 else 1
            elif y < 5 + round(4.0 * (n1 - 0.5)):
                # Sunlit sandy-ochre fractured crest ridge (just like Mega Quake & The Wall)
                idx = 7 if (y <= 1 and g > 0.35) else (6 if n1 > 0.48 else 5)
            elif n1 > 0.44:
                # Warm chestnut/umber/ochre upturned earth clods
                idx = max(2, min(6, 2 + int(n1 * 5.2)))
                if g > 0.80:
                    idx = min(7, idx + 1)
            else:
                # Fractured earth-stained bedrock strata
                idx = max(8, min(13, 8 + int((n1 * 0.75 + g * 0.30) * 6.2)))
            out.append(idx)
    return pltt16_texture("turf_slab", w, h, out, EARTH_SLAB_PAL)


def _gen_brick_chunk():
    """32x32 canon IE3 warm rocky-earth & weathered stone clod texture (matches The Wall / Mountain flying rock debris)."""
    w = h = 32
    out = []
    for y in range(h):
        for x in range(w):
            u, v = (x / w) * 2 - 1, (y / h) * 2 - 1
            n = fbm(u, v, seed=149, freq_x=4, freq_y=4, octaves=3)
            g = _hash2(x, y, 509)
            val = clamp01(n * 0.82 + g * 0.22)
            if val > 0.45:
                idx = max(3, min(7, 3 + int((val - 0.45) * 8.0)))
            else:
                idx = max(9, min(13, 9 + int(val * 8.5)))
            if abs(n - 0.48) < 0.032:
                idx = 1
            out.append(idx)
    return pltt16_texture("brick_chunk", w, h, out, EARTH_SLAB_PAL)


# ---------------------------------------------------------------- A5I3 translucent VFX shaders

def _stomp_crack_shader(u, v):
    """Radial jagged fracture crater right under the stomping boot."""
    r = math.hypot(u, v)
    if r >= 0.98:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    min_d = 9.0
    for k in range(7):
        base_a = k * (2.0 * math.pi / 7.0) + 0.25
        da = math.atan2(math.sin(ang - base_a), math.cos(ang - base_a))
        zig = 0.075 * math.sin(r * 18.0 + k * 2.1) + 0.03 * math.cos(r * 35.0 - k)
        w = 0.075 * (1.0 - 0.70 * r) + 0.015
        d = abs(da * max(r, 0.08) - zig * r) / w
        min_d = min(min_d, d)
    center = clamp01((0.20 - r) / 0.10)
    outer = clamp01((0.96 - r) / 0.16)
    core = clamp01(1.0 - min_d / 0.85)
    rim = clamp01(1.0 - min_d / 1.55)
    alpha = clamp01(max(center * 0.92, rim * 0.95) * outer)
    heat = clamp01(0.54 * (1.0 - core) * (1.0 - center * 0.9) + 0.18 * rim)
    return heat, alpha


def _trench_crack_shader(u, v):
    """Long straight tearing earth-trench fissure (along U = X axis) with branching side cracks."""
    if abs(u) >= 0.98 or abs(v) >= 0.96:
        return 0.0, 0.0
    # Main jagged horizontal chasm along v ~ 0
    zig = 0.07 * math.sin(u * 13.0) + 0.035 * math.cos(u * 27.0 + 0.7)
    end_taper = clamp01((0.98 - abs(u)) / 0.14)
    half_w = (0.24 + 0.05 * math.sin(u * 9.0)) * end_taper
    dv = abs(v - zig)
    chasm = clamp01(1.0 - dv / max(0.03, half_w))
    rim = clamp01(1.0 - dv / max(0.06, half_w * 1.95))

    # Jagged lateral side fractures branching off the main trench
    branch = 0.0
    for k in range(-4, 5):
        ux = k * 0.21
        du = u - ux
        side = 1.0 if (k % 2 == 0) else -1.0
        if v * side > 0.05:
            slope = 0.45 * (1.0 if (k % 3 == 0) else -1.0)
            bw = 0.038 * clamp01(1.0 - abs(v) * 1.15)
            d_br = abs(du - slope * (abs(v) - 0.08) + 0.025 * math.sin(v * 24.0 + k))
            branch = max(branch, clamp01(1.0 - d_br / max(0.012, bw)) * clamp01((0.88 - abs(v)) / 0.25))

    edge_fade = end_taper * clamp01((0.95 - abs(v)) / 0.12)
    alpha = clamp01(max(rim * 0.96, branch * 0.88) * edge_fade)
    # Deep pitch-black inside trench chasm, warm fractured-earth rim along lips
    heat = clamp01(0.62 * (1.0 - chasm * 0.94) * rim + 0.35 * branch * (1.0 - chasm))
    return heat, alpha


def _dust_puff_shader(u, v):
    r = math.hypot(u, v)
    if r >= 0.98:
        return 0.0, 0.0
    n = fbm(u, v, seed=37, freq_x=4, freq_y=4, octaves=3)
    billow = 1.0 - clamp01((r - 0.18 + 0.24 * (n - 0.5)) / 0.74)
    alpha = clamp01((billow ** 1.35) * 0.92)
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


def _shot_streak_shader(u, v):
    """Incoming shot slipstream cone / streak ribbon for Shoot Block opening."""
    t = (v + 1.0) * 0.5  # 0 = ball head, 1 = trailing tail
    width = 0.22 + 0.55 * t
    d = abs(u) / width
    if d >= 1.2:
        return 0.0, 0.0
    core = clamp01(1.0 - d)
    stripe = 0.65 + 0.35 * math.sin(u * 18.0 + t * 8.0)
    env = clamp01(t / 0.08) * clamp01((1.0 - t) / 0.30)
    return clamp01(0.45 + 0.55 * core), clamp01((core ** 1.25) * stripe * env * 0.92)


def _air_cone_shader(u, v):
    """3D aerodynamic slipstream cone texture (u = around circumference, v = nose +1 -> tail -1)."""
    t = (1.0 - v) * 0.5  # 0 at ball nose, 1 at trailing tail tip
    # Bright compressed white shock-cap right around the ball nose + bold swirling wind streamlines trailing back!
    nose_cap = math.exp(-((t - 0.14) / 0.13) ** 2)
    ang = (u + 1.0) * math.pi
    streaks = (
        0.55 * (0.5 + 0.5 * math.sin(ang * 5.0 + t * 14.0)) ** 1.6
        + 0.45 * (0.5 + 0.5 * math.cos(ang * 9.0 - t * 10.0)) ** 1.8
    )
    fade_nose = clamp01(t / 0.06)
    fade_tail = clamp01((1.0 - t) / 0.42) ** 1.3
    alpha = clamp01((0.72 * nose_cap + 0.78 * streaks) * fade_nose * fade_tail)
    heat = clamp01(0.45 + 0.55 * nose_cap + 0.35 * streaks)
    return heat, alpha


def _air_ring_shader(u, v):
    """Crisp circular aerodynamic Mach / wind-pressure ring shed behind a speeding shot."""
    r = math.hypot(u, v)
    if r >= 0.99 or r < 0.40:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    wisp = 0.75 + 0.25 * math.sin(ang * 6.0 + r * 10.0)
    band = math.exp(-((r - 0.78) / 0.11) ** 2)
    inner = 0.45 * math.exp(-((r - 0.62) / 0.09) ** 2)
    env = clamp01((0.99 - r) / 0.08) * clamp01((r - 0.40) / 0.14)
    alpha = clamp01(max(band, inner) * wisp * env)
    heat = clamp01(0.55 + 0.45 * band)
    return heat, alpha


def build_textures(names):
    from nitro import effectmodel

    pltt_gens = {
        "grey_brick": _gen_grey_brick,
        "grey_trim": _gen_grey_trim,
        "arrow_slit": _gen_arrow_slit,
        "turf_slab": _gen_turf_slab,
        "brick_chunk": _gen_brick_chunk,
    }
    a5i3_specs = {
        "stomp_crack": ((64, 64), _stomp_crack_shader, CRACK_RAMP),
        "trench_crack": ((64, 64), _trench_crack_shader, CRACK_RAMP),
        "dust_puff": ((32, 32), _dust_puff_shader, DUST_RAMP),
        "quake_ring": ((64, 64), _quake_ring_shader, QUAKE_RAMP),
        "grind_swirl": ((64, 64), _grind_swirl_shader, SWIRL_RAMP),
        "stone_spark": ((32, 32), _stone_spark_shader, SPARK_RAMP),
        "shot_streak": ((32, 64), _shot_streak_shader, STREAK_RAMP),
        "air_cone": ((64, 64), _air_cone_shader, STREAK_RAMP),
        "air_ring": ((64, 64), _air_ring_shader, STREAK_RAMP),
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

def _shade(normal, y_pos, y_max=54.0, ao=1.0, tint=(1.0, 1.0, 1.0)):
    """Directional stadium daylight + cool slate ambient + ground AO."""
    n = unit(normal)
    ndotl = max(0.0, dot(n, LIGHT_DIR))
    sky = 0.5 + 0.5 * n[1]
    height_ao = 0.76 + 0.24 * clamp01(y_pos / max(1.0, y_max))
    lit = (0.48 + 0.52 * ndotl) * (0.86 + 0.14 * sky) * height_ao * ao
    r = clamp01(lit * (1.01 if ndotl > 0.3 else 0.95) * tint[0])
    g = clamp01(lit * 1.00 * tint[1])
    b = clamp01(lit * (0.99 if ndotl > 0.3 else 1.05) * tint[2])
    return (r, g, b)


def _quad(p0, p1, p2, p3, uv0, uv1, uv2, uv3, outward, ao=1.0, tint=(1.0, 1.0, 1.0)):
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


def _box(x0, x1, y0, y1, z0, z1, tile=16.0, skip=(), ao=1.0, tint=(1.0, 1.0, 1.0)):
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    u_x, u_y, u_z = dx / tile, dy / tile, dz / tile
    faces = []
    if "+z" not in skip:
        faces.append(_quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
                           (0, u_y), (u_x, u_y), (u_x, 0), (0, 0), (0, 0, 1), ao, tint))
    if "-z" not in skip:
        faces.append(_quad((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0),
                           (0, u_y), (u_x, u_y), (u_x, 0), (0, 0), (0, 0, -1), ao * 0.92, tint))
    if "-x" not in skip:
        faces.append(_quad((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0),
                           (0, u_y), (u_z, u_y), (u_z, 0), (0, 0), (-1, 0, 0), ao, tint))
    if "+x" not in skip:
        faces.append(_quad((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1),
                           (0, u_y), (u_z, u_y), (u_z, 0), (0, 0), (1, 0, 0), ao * 0.95, tint))
    if "+y" not in skip:
        faces.append(_quad((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0),
                           (0, u_z), (u_x, u_z), (u_x, 0), (0, 0), (0, 1, 0), ao * 1.04, tint))
    if "-y" not in skip:
        faces.append(_quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1),
                           (0, u_z), (u_x, u_z), (u_x, 0), (0, 0), (0, -1, 0), ao * 0.72, tint))
    return faces


# ---------------------------------------------------------------- English Grey-Brick Castle Wall
# Coordinate conventions:
#   Opponent dribbles along -Z (from z ~ +120 toward z = 0).
#   Castle wall spans x = -42 .. +42 across the opponent's path, front face at z = +4, back at z = -12.
#   User stands grounded right next to the +X end (x = +50, z = -4), facing -X (perpendicular!).

WALL_HALF_W = 42.0
WALL_Z_FRONT = 4.0
WALL_Z_BACK = -12.0
WALL_Z_CENTER = -4.0
WALL_Y_PARAPET = 43.0
WALL_Y_TOP = 52.0


def build_wall_body():
    """Main grey-brick English castle curtain wall + sturdy end buttress piers."""
    polys = []
    # Core brick rampart (x = -42..42, y = 0..43, z = -12..4)
    polys += _box(-WALL_HALF_W, WALL_HALF_W, 0.0, WALL_Y_PARAPET, WALL_Z_BACK, WALL_Z_FRONT,
                  tile=15.0, skip=("-y",))
    # Heavy battered base plinth along bottom (y = 0..7.5, proud by 2.2u)
    polys += _box(-WALL_HALF_W - 2.0, WALL_HALF_W + 2.0, 0.0, 7.5, WALL_Z_BACK - 2.0, WALL_Z_FRONT + 2.0,
                  tile=15.0, skip=("-y",))
    # End corner stone piers (x = -42.8..-35.5 and +35.5..+42.8, proud by 1.8u)
    polys += _box(-42.8, -35.5, 0.0, WALL_Y_PARAPET, WALL_Z_BACK - 1.6, WALL_Z_FRONT + 1.6,
                  tile=14.0, skip=("-y",))
    polys += _box(35.5, 42.8, 0.0, WALL_Y_PARAPET, WALL_Z_BACK - 1.6, WALL_Z_FRONT + 1.6,
                  tile=14.0, skip=("-y",))
    # Flanking inner pilasters (x = ±18..±21.5) leaving a clean 36u central masonry target for Shoot Block!
    polys += _box(-21.5, -18.0, 7.0, 39.5, WALL_Z_BACK - 1.0, WALL_Z_FRONT + 1.0,
                  tile=14.0, skip=("-y",))
    polys += _box(18.0, 21.5, 7.0, 39.5, WALL_Z_BACK - 1.0, WALL_Z_FRONT + 1.0,
                  tile=14.0, skip=("-y",))
    return polys


def build_wall_battlements():
    """Corbelled parapet collar, mid string-course belt, and 5 crenellated English merlons with coping caps."""
    polys = []
    # Mid-height dressed stone belt course (y = 21.5..24.0)
    polys += _box(-WALL_HALF_W - 1.2, WALL_HALF_W + 1.2, 21.5, 24.0, WALL_Z_BACK - 1.2, WALL_Z_FRONT + 1.2,
                  tile=14.0)
    # Overhanging corbelled parapet cornice (y = 39.5..43.2, proud by 2.2u)
    polys += _box(-WALL_HALF_W - 2.2, WALL_HALF_W + 2.2, 39.5, WALL_Y_PARAPET + 0.2,
                  WALL_Z_BACK - 2.2, WALL_Z_FRONT + 2.2, tile=14.0)
    # Corbelled stone machicolation brackets underneath front parapet lip (every 10.5u)
    for cx in (-36.0, -25.5, -15.0, -4.5, 4.5, 15.0, 25.5, 36.0):
        polys += _box(cx - 1.6, cx + 1.6, 36.2, 39.6, WALL_Z_FRONT - 0.5, WALL_Z_FRONT + 2.0,
                      tile=12.0, skip=("+y",))

    # 5 bold front crenellated merlons (matching the sketch!) + matching rear parapet merlons
    merlon_spans = [
        (-43.6, -32.0),
        (-24.8, -13.2),
        (-6.0,    6.0),
        (13.2,   24.8),
        (32.0,   43.6),
    ]
    for mx0, mx1 in merlon_spans:
        # Front merlon block + slightly wider chamfered stone coping cap
        polys += _box(mx0, mx1, WALL_Y_PARAPET, WALL_Y_TOP - 1.4, WALL_Z_FRONT - 3.6, WALL_Z_FRONT + 2.2,
                      tile=13.0, skip=("-y",))
        polys += _box(mx0 - 0.7, mx1 + 0.7, WALL_Y_TOP - 1.4, WALL_Y_TOP, WALL_Z_FRONT - 4.2, WALL_Z_FRONT + 2.8,
                      tile=12.0)
        # Rear parapet merlon for full 3D depth from angled cameras
        polys += _box(mx0, mx1, WALL_Y_PARAPET, WALL_Y_TOP - 2.2, WALL_Z_BACK - 2.2, WALL_Z_BACK + 2.8,
                      tile=13.0, skip=("-y",))
    # Low walkway embrasure sills along left/right ends
    polys += _box(-43.6, -38.8, WALL_Y_PARAPET, WALL_Y_PARAPET + 5.5, WALL_Z_BACK + 2.8, WALL_Z_FRONT - 3.6,
                  tile=13.0, skip=("-y",))
    polys += _box(38.8, 43.6, WALL_Y_PARAPET, WALL_Y_PARAPET + 5.5, WALL_Z_BACK + 2.8, WALL_Z_FRONT - 3.6,
                  tile=13.0, skip=("-y",))
    return polys


def build_arrow_slits():
    """Two recessed medieval English arrow slits on the outer flanking bays (center stays clean for Shoot Block)."""
    polys = []
    for cx in (-29.0, 29.0):
        x0, x1 = cx - 4.2, cx + 4.2
        y0, y1 = 26.5, 36.5
        z = WALL_Z_FRONT + 0.45
        polys.append(_quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z),
                           (0, 1), (1, 1), (1, 0), (0, 0), (0, 0, 1), ao=0.96))
    return polys


# ---------------------------------------------------------------- Split-Earth Slabs, Boulders & VFX meshes

def build_turf_slab_mesh():
    """Canon IE3 Mega-Quake/The-Wall style jagged fractured broken-earth & rock upheaval ridge (twin angular peaks)."""
    polys = []
    b0 = (-8.5, -2.0, 4.4)
    b1 = (0.0,  -2.0, 5.4)
    b2 = (8.5,  -2.0, 4.0)
    b3 = (7.2,  -2.0, -3.8)
    b4 = (-7.2, -2.0, -4.0)
    pL = (-3.6, 12.2, 0.7)
    pR = (4.0,   9.6, 1.0)
    mid = (0.2,  7.2, 1.8)

    # Front faceted broken-earth faces
    polys.append(_tri(b0, b1, pL, (0, 1), (0.5, 1), (0.25, 0), (-0.2, 0.35, 0.92), ao=1.02))
    polys.append(_tri(b1, mid, pL, (0.5, 1), (0.5, 0.35), (0.25, 0), (0.0, 0.35, 0.94), ao=1.06))
    polys.append(_tri(b1, b2, pR, (0.5, 1), (1.0, 1), (0.75, 0.1), (0.2, 0.35, 0.92), ao=0.98))
    polys.append(_tri(b1, pR, mid, (0.5, 1), (0.75, 0.1), (0.5, 0.35), (0.0, 0.35, 0.94), ao=1.00))
    # Back faceted broken-earth faces
    polys.append(_tri(b4, pL, b3, (0, 1), (0.3, 0), (1, 1), (-0.1, 0.35, -0.92), ao=0.88))
    polys.append(_tri(pL, pR, b3, (0.3, 0), (0.75, 0.1), (1, 1), (0.1, 0.40, -0.90), ao=0.90))
    # Left & right jagged flanks
    polys.append(_tri(b4, b0, pL, (0, 1), (0.7, 1), (0.35, 0), (-0.94, 0.32, 0.0), ao=0.96))
    polys.append(_tri(b2, b3, pR, (0, 1), (0.7, 1), (0.35, 0), (0.94, 0.32, 0.0), ao=0.92))
    # Top fractured ridge bevels
    polys.append(_tri(pL, mid, pR, (0.2, 0), (0.5, 0.3), (0.8, 0.05), (0.0, 0.95, 0.25), ao=1.10))
    return polys


def build_boulder_mesh():
    """Chunky 3D faceted cool-grey masonry/rock debris chunk (radius ~4.5u)."""
    top = (0.3, 4.4, -0.2)
    bot = (-0.2, -3.8, 0.2)
    ring = [
        (-4.2, 0.4, 1.8),
        (0.2, -0.3, 4.4),
        (4.1, 0.6, 1.5),
        (3.1, -0.5, -3.6),
        (-3.0, 0.2, -3.8),
    ]
    polys = []
    n = len(ring)
    for i in range(n):
        a, b = ring[i], ring[(i + 1) % n]
        out_u = unit((a[0] + b[0], 3.4, a[2] + b[2]))
        out_d = unit((a[0] + b[0], -2.0, a[2] + b[2]))
        polys.append(_tri(a, b, top, (0, 1), (1, 1), (0.5, 0), out_u, ao=1.18))
        polys.append(_tri(b, a, bot, (1, 0), (0, 0), (0.5, 1), out_d, ao=1.02))
    return polys


def build_ground_quad(size=1.0):
    s = size
    return [
        [((-s, 0.0, s), (0, 1), (1, 1, 1)),
         ((s, 0.0, s), (1, 1), (1, 1, 1)),
         ((s, 0.0, -s), (1, 0), (1, 1, 1)),
         ((-s, 0.0, -s), (0, 0), (1, 1, 1))],
    ]


def build_billboard_quad(size=1.0):
    s = size
    return [
        [((-s, -s, 0.0), (0, 1), (1, 1, 1)),
         ((s, -s, 0.0), (1, 1), (1, 1, 1)),
         ((s, s, 0.0), (1, 0), (1, 1, 1)),
         ((-s, s, 0.0), (0, 0), (1, 1, 1))],
    ]


def build_spark_quad():
    return [
        [((-0.5, 0.0, 0.0), (0, 1), (1, 1, 1)),
         ((0.5, 0.0, 0.0), (1, 1), (1, 1, 1)),
         ((0.5, 1.0, 0.0), (1, 0), (1, 1, 1)),
         ((-0.5, 1.0, 0.0), (0, 0), (1, 1, 1))],
    ]


def build_air_cone_mesh(length=44.0, r_nose=1.6, r_mid=5.2, r_tail=0.9, segs=10):
    """3D tapered aerodynamic bullet-cone / slipstream shell trailing behind a ball flying along -Z (+Z is tail)."""
    # 5 longitudinal rings from just ahead of the ball nose (-2.6) back to trailing tip (+length)
    rings = [
        (-2.6, r_nose,        0.00),
        (1.2,  r_mid * 0.78,  0.16),
        (9.5,  r_mid,         0.38),
        (24.0, r_mid * 0.68,  0.70),
        (length, r_tail,      1.00),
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
            polys.append([
                (p00, (u0, v0), (1, 1, 1)),
                (p10, (u1, v0), (1, 1, 1)),
                (p11, (u1, v1), (1, 1, 1)),
                (p01, (u0, v1), (1, 1, 1)),
            ])
    return polys
