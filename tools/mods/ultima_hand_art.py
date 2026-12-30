"""Textures, palettes, and 3D geometry for アルティマハンド (Ultima Hand):
silky-smooth actively glowing emerald-white 3D hand texture with V-tileable energy waves
for NSBTA scrolling, solid cosmic emerald aurora sky dome, high-speed V-tileable light
streams & god-rays, wrist energy vortex, shockwaves, fracture cracks, and 3D shining shards."""

import math
import struct

from hissatsu_kit import DATA, clamp01
from keeper_lightning import lightning_core
from nitro import effectmodel, model as nmodel

# 8-colour A5I3 ramps — smooth luminous radiant emerald -> blazing mint-white (no muddy dark bands!)

# High-contrast radiant emerald -> luminous mint-white ramp matching Level-5's 3D hand shading!
HAND_EMERALD = [
    (0, 88, 38),      # 0: deep rich emerald crease shadows (makes all 5 fingers pop in 3D!)
    (8, 134, 58),     # 1: rich emerald mid-shadow
    (22, 178, 80),    # 2: vivid saturated emerald body
    (48, 214, 108),   # 3: glowing bright emerald
    (90, 240, 146),   # 4: luminous jade-mint highlight
    (146, 255, 188),  # 5: radiant bright mint rim
    (206, 255, 224),  # 6: blazing glowing mint-white crest
    (255, 255, 255),  # 7: pure radiant white energy edge
]

BG_DIMENSION = [
    (3, 7, 21), (6, 20, 38), (6, 40, 58), (5, 66, 75),
    (7, 99, 93), (17, 141, 111), (52, 186, 141), (104, 219, 181), (215, 255, 237),
]

EMERALD_GLOW = [
    (14, 148, 72),
    (34, 200, 104),
    (72, 236, 144),
    (124, 252, 186),
    (178, 255, 216),
    (218, 255, 238),
    (242, 255, 249),
    (255, 255, 255),
]

LIGHT_STREAM = [
    (24, 182, 98),
    (58, 226, 134),
    (108, 248, 176),
    (164, 255, 210),
    (210, 255, 234),
    (238, 255, 247),
    (250, 255, 253),
    (255, 255, 255),
]

SHARD_CRYSTAL = [
    (18, 158, 78),
    (42, 214, 114),
    (86, 244, 158),
    (146, 255, 198),
    (198, 255, 226),
    (232, 255, 244),
    (248, 255, 252),
    (255, 255, 255),
]

FLASH_WHITE = [
    (56, 228, 136),
    (118, 248, 180),
    (174, 255, 216),
    (214, 255, 236),
    (238, 255, 247),
    (248, 255, 252),
    (254, 255, 255),
    (255, 255, 255),
]


def _pack_rgb555(palette):
    cols = [
        ((r * 31 + 127) // 255)
        | (((g * 31 + 127) // 255) << 5)
        | (((b * 31 + 127) // 255) << 10)
        for r, g, b in palette
    ]
    return struct.pack(f"<{len(cols)}H", *cols)


def _boost_hand_texels(orig_tex):
    """Preserve Level-5's hand-painted 3D shading map (color indices 0..7 on eff10369011's 32x32 A5I3 texture)
    so every finger crease, knuckle, and palm shadow renders with full sculptural 3D depth, while boosting
    palm & finger alpha (x >= 11) to solid 31 so the giant emerald hand is NEVER ghostly translucent."""
    out = bytearray(len(orig_tex))
    for y in range(32):
        for x in range(32):
            b = orig_tex[y * 32 + x]
            idx = b & 7
            if x >= 11:
                alpha = 31
            else:
                # Smooth feathered wrist fade (x=0..10: 0 -> 28)
                a_f = clamp01((x - 2.0) / 8.5) ** 1.25
                alpha = round(a_f * 28)
            out[y * 32 + x] = (idx & 7) | ((alpha & 31) << 3)
    return bytes(out)


def build_emerald_hand_nsbmd(model_name="eff10992001"):
    """Upgrade Level-5's 134-triangle 5-finger articulated 3D hand (eff10369011) with high-contrast radiant
    emerald shading, solid palm/finger opacity, and depthUpdate=True so back-auras and light streams glow
    outward from behind the solid 3D hand without ever fogging over its fingers."""
    src = DATA / "effect3d" / "eff" / "eff10369011.pac" / "01.nsbmd"
    doc = nmodel.decode(src.read_bytes())
    doc["models"][0]["name"] = model_name
    doc["tex0"]["palData"] = _pack_rgb555(HAND_EMERALD)
    doc["tex0"]["texData"] = _boost_hand_texels(doc["tex0"]["texData"])

    # Enable depthUpdate (bit 11) and unique polyId=48 on godhand's polyAttr (+12) for crisp solid 3D hand!
    rec = bytearray(doc["models"][0]["materials"][0]["record"])
    poly_attr = struct.unpack_from("<I", rec, 12)[0]
    poly_attr = (poly_attr & ~(0x3F << 24)) | (48 << 24) | (1 << 11)
    struct.pack_into("<I", rec, 12, poly_attr)
    doc["models"][0]["materials"][0]["record"] = bytes(rec)

    out = nmodel.build(doc)
    nmodel.decode(out)
    return out


# ---------------------------------------------------------------- procedural A5I3 texture painting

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


def paint(size, shader, samples=3, max_alpha=29):
    """shader(u, v) -> (heat 0..1, alpha 0..1) with u, v in -1..1 (v up); alpha capped at 29 avoids Edge Marking."""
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
            heat = heat_sum / alpha_sum if alpha_sum else 0.0
            indices.append(max(0, min(7, round(clamp01(heat) * 7))))
            alphas.append(max(0, min(max_alpha, round(clamp01(alpha) * max_alpha))))
    return indices, alphas


def aurora_texture():
    width, height = 256, 128
    palette = []
    for i in range(32):
        step = i * (len(BG_DIMENSION)-1) / 31
        base = min(int(step), len(BG_DIMENSION)-2)
        palette.append(tuple(round(a + (b-a)*(step-base))
                             for a, b in zip(BG_DIMENSION[base], BG_DIMENSION[base+1])))
    indices = []
    for row in range(height):
        y = 1 - (row+.5) / height
        for col in range(width):
            x = (col+.5) / width
            angle = math.tau * (x+.04*y)
            cloud = fbm(2*x-1, 2*y-1, seed=41, freq_x=9, freq_y=6, octaves=4)
            light = .09 + .18*cloud + .28*math.exp(-8*y)
            for layer in range(2):
                a = angle + 2.4*layer
                edge = .12 + .17*layer + .058*math.sin(3*a) + .031*math.cos(7*a + .5)
                d = y - edge - .045*(cloud-.5)
                curtain = math.exp(-abs(d)*(8 if d > 0 else 42))
                folds = .33 + .36*_vnoise(74*x + 4*y, y*2, 74, 2, 59+layer)
                folds += .12*math.sin(18*a+math.sin(7*a)) + .055*math.cos(111*a)
                light += curtain * folds * (.71 - .26*layer)
            star = _hash2(col, row, 331)
            if star > .992:
                light += .18 + 42*(star-.992)
            indices.append(round(31*clamp01(light)))
    return effectmodel.texture("uh_bg", width, height, indices, [7]*len(indices), palette,
                               fmt=effectmodel.FORMAT_A3I5)


def aura_halo(u, v):
    """Crisp radiant emerald-mint starburst corona framing behind the giant solid hand (never a white fog sheet!)."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    rays = 0.5 + 0.5 * math.cos(ang * 12.0)
    rays2 = 0.5 + 0.5 * math.cos(ang * 8.0 + 0.7)
    ring = clamp01(1.0 - abs(r - 0.44) / 0.36) ** 1.4
    glow = clamp01(1.0 - r) ** 1.75
    corona = (0.48 + 0.34 * rays + 0.18 * rays2) * glow
    alpha = clamp01(ring * 0.72 + corona * 0.78)
    heat = clamp01(0.14 + 0.48 * ring + 0.36 * (1.0 - r) * (0.55 + 0.45 * rays))
    return heat, alpha


def light_stream_tileable(seed=19):
    """100% V-TILEABLE sleek, razor-sharp stream of emerald & white-mint light for high-speed NSBTA scrolling."""
    def shader(u, v):
        ang = (v + 1.0) * math.pi  # 0..2pi tileable in V!
        sway = 0.18 * math.sin(ang * 2.0 + seed) + 0.08 * math.cos(ang * 3.0 - seed)
        packet = 0.56 + 0.44 * (0.5 + 0.5 * math.sin(ang * 2.0 + seed * 0.7))
        packet2 = 0.64 + 0.36 * (0.5 + 0.5 * math.cos(ang * 4.0 - seed))
        w = 0.52 * (0.72 + 0.28 * packet)
        d = abs(u - sway)
        if d >= w:
            return 0.0, 0.0
        n = fbm(u, v, seed=seed, freq_x=4, freq_y=4, octaves=3)
        across = clamp01((w - d) / max(0.04, w))
        filament = clamp01(1.0 - d / max(0.03, w * 0.38)) ** 1.35
        alpha = clamp01((0.30 * (across ** 1.4) + 0.88 * filament) * packet * (0.85 + 0.20 * n))
        heat = clamp01((0.20 + 0.30 * across + 0.68 * filament) * packet2)
        return heat, alpha
    return shader


def light_ray(u, v):
    """Blazing radiant god-ray / sunbeam flaring outward from the glowing hand."""
    t = (v + 1.0) * 0.5
    w = 0.92 * (1.0 - 0.76 * (t ** 0.85))
    d = abs(u)
    if d >= w:
        return 0.0, 0.0
    across = clamp01(1.0 - d / max(0.03, w))
    core = across ** 1.45
    along = clamp01(t / 0.05) * clamp01(1.0 - t ** 1.15)
    alpha = clamp01((across ** 1.05) * along * 0.98)
    heat = clamp01(0.42 + 0.58 * core * (1.0 - 0.25 * t))
    return heat, alpha


def shock_ring(u, v):
    """Crisp luminous emerald-white expanding shockwave ring."""
    r = math.hypot(u, v)
    if r >= 1.0 or r <= 0.30:
        return 0.0, 0.0
    band = clamp01(1.0 - abs(r - 0.76) / 0.22)
    inner_edge = clamp01(1.0 - abs(r - 0.78) / 0.09)
    ang = math.atan2(v, u)
    ripple = 0.88 + 0.12 * math.sin(ang * 12.0)
    alpha = clamp01((band ** 1.25) * ripple * 0.96)
    heat = clamp01(0.28 + 0.44 * band + 0.48 * inner_edge)
    return heat, alpha


def swirl_arc(u, v):
    """Sweeping luminous energy crescent arc (for fist charge, wrist vortex, & hand dissipation swirls)."""
    r = math.hypot(u, v)
    if r >= 0.98 or r <= 0.26:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    prog = (ang + math.pi) / (2.0 * math.pi)
    arc_env = clamp01(prog / 0.20) * clamp01((0.94 - prog) / 0.14)
    if arc_env <= 0.01:
        return 0.0, 0.0
    target_r = 0.54 + 0.26 * prog
    half_w = 0.08 + 0.14 * (prog ** 0.7)
    rad_env = clamp01(1.0 - abs(r - target_r) / half_w)
    core = rad_env ** 1.6
    alpha = clamp01((rad_env ** 1.15) * arc_env * 0.96)
    heat = clamp01(0.30 + 0.52 * core + 0.30 * prog)
    return heat, alpha


def spark_star(u, v):
    """Crisp shining 4-point diamond energy glint clearly readable at DS 256x192."""
    ax, ay = abs(u), abs(v)
    r = math.hypot(u, v)
    cross = clamp01(1.0 - min(ax * 3.1 + ay * 0.72, ay * 3.1 + ax * 0.72))
    core = clamp01(1.0 - r / 0.58) ** 1.15
    alpha = clamp01(max(cross * 0.98, core))
    heat = clamp01(0.42 + 0.58 * max(core, cross * 0.85))
    return heat, alpha


def soft_mote(u, v):
    """Mystical glowing emerald-white stardust orb with vivid luminous halo readable at DS resolution."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    core = clamp01(1.0 - r / 0.56) ** 1.25
    halo = clamp01(1.0 - r) ** 1.55
    alpha = clamp01(core * 0.98 + halo * 0.85)
    heat = clamp01(0.22 + 0.50 * halo + 0.55 * core)
    return heat, alpha


def refined_wisp(u, v):
    """Sleek tapered vertical light filament for refined evaporating energy wisps during hand recall."""
    t = (v + 1.0) * 0.5  # 0 bottom -> 1 top
    along = (math.sin(t * math.pi) ** 0.75) * (1.0 - 0.25 * t)
    w = 0.42 * max(0.06, along)
    d = abs(u)
    if d >= w:
        return 0.0, 0.0
    across = clamp01(1.0 - d / w)
    core = across ** 1.5
    alpha = clamp01((across ** 1.1) * along * 0.96)
    heat = clamp01(0.25 + 0.35 * across + 0.55 * core)
    return heat, alpha


def shard_crystal(seed=7):
    """Shining emerald crystal facet texture with blazing specular mint-white gleam."""
    def shader(u, v):
        diag = abs(u * 0.72 - v * 0.68 + 0.08 * math.sin(seed * 2.1))
        ridge = clamp01(1.0 - diag / 0.30) ** 1.3
        edge = max(abs(u), abs(v))
        rim = clamp01((edge - 0.62) / 0.38) * 0.60
        glint = clamp01(1.0 - math.hypot(u - 0.12, v - 0.18) / 0.48) ** 1.5
        n = fbm(u * 1.4, v * 1.4, seed=seed, freq_x=4, freq_y=4, octaves=2)
        heat = clamp01(0.24 + 0.48 * ridge + 0.48 * glint + rim + 0.12 * n)
        return heat, 0.97
    return shader


def crack_flash(seed=31):
    """Jagged blazing fracture bolt splitting across the giant hand right before shatter."""
    def shader(u, v):
        j1 = 0.18 * math.sin(v * 9.0 + seed) + 0.08 * math.cos(v * 21.0 - seed)
        d1 = abs(u - j1)
        b1 = clamp01(1.0 - d1 / 0.15) ** 1.35
        j2 = j1 + (v + 0.1) * 0.65 + 0.07 * math.sin(v * 18.0)
        d2 = abs(u - j2)
        b2 = clamp01(1.0 - d2 / 0.12) ** 1.45 * clamp01((v + 0.15) / 0.25)
        ends = clamp01((1.0 - abs(v)) / 0.16)
        glow = max(b1, b2 * 0.88) * ends
        if glow <= 0.01:
            return 0.0, 0.0
        core = clamp01(max(1.0 - d1 / 0.06, (1.0 - d2 / 0.05) * clamp01((v + 0.15) / 0.25))) * ends
        heat = clamp01(0.38 + 0.62 * core)
        return heat, clamp01(glow * 0.98)
    return shader


# ---------------------------------------------------------------- 3D mesh builders

WHITE = (1.0, 1.0, 1.0)


def quad_xy(width, height, y_center=0.0):
    hw, hh = width * 0.5, height * 0.5
    return [[
        ((-hw, y_center - hh, 0.0), (0.0, 1.0), WHITE),
        ((hw,  y_center - hh, 0.0), (1.0, 1.0), WHITE),
        ((hw,  y_center + hh, 0.0), (1.0, 0.0), WHITE),
        ((-hw, y_center + hh, 0.0), (0.0, 0.0), WHITE),
    ]]


def quad_xz(width, depth):
    hw, hd = width * 0.5, depth * 0.5
    return [[
        ((-hw, 0.0, -hd), (0.0, 0.0), WHITE),
        ((hw,  0.0, -hd), (1.0, 0.0), WHITE),
        ((hw,  0.0,  hd), (1.0, 1.0), WHITE),
        ((-hw, 0.0,  hd), (0.0, 1.0), WHITE),
    ]]


def sky_cylinder_backdrop(radius=190.0, y_bottom=-12.0, y_top=175.0, segs=16):
    """Colossal 360-degree solid emerald-aurora sky dome cylinder."""
    polys = []
    rings = [
        (y_bottom, radius,        1.00),
        (y_top * 0.55, radius * 0.96, 0.42),
        (y_top,        radius * 0.45, 0.02),
    ]
    for r_i in range(len(rings) - 1):
        y0, rad0, v0 = rings[r_i]
        y1, rad1, v1 = rings[r_i + 1]
        for s in range(segs):
            a0 = (s / segs) * 2.0 * math.pi
            a1 = ((s + 1) / segs) * 2.0 * math.pi
            u0 = (s / segs) * 2.0
            u1 = ((s + 1) / segs) * 2.0
            p00 = (math.sin(a0) * rad0, y0, math.cos(a0) * rad0)
            p10 = (math.sin(a1) * rad0, y0, math.cos(a1) * rad0)
            p11 = (math.sin(a1) * rad1, y1, math.cos(a1) * rad1)
            p01 = (math.sin(a0) * rad1, y1, math.cos(a0) * rad1)
            polys.append([
                (p00, (u0, v0), WHITE),
                (p10, (u1, v0), WHITE),
                (p11, (u1, v1), WHITE),
                (p01, (u0, v1), WHITE),
            ])
    return polys


def ray_quad(length, width):
    """Crossed 3D radiant god-ray starting at y=0 and shooting to y=length."""
    hw = width * 0.5
    q1 = [
        ((-hw, 0.0,    0.0), (0.0, 1.0), WHITE),
        ((hw,  0.0,    0.0), (1.0, 1.0), WHITE),
        ((hw,  length, 0.0), (1.0, 0.0), WHITE),
        ((-hw, length, 0.0), (0.0, 0.0), WHITE),
    ]
    q2 = [
        ((0.0, 0.0,    -hw), (0.0, 1.0), WHITE),
        ((0.0, 0.0,     hw), (1.0, 1.0), WHITE),
        ((0.0, length,  hw), (1.0, 0.0), WHITE),
        ((0.0, length, -hw), (0.0, 0.0), WHITE),
    ]
    return [q1, q2]


def curved_stream_ribbon(length, width, wave_x=4.5, wave_z=3.0, cycles=1.6, phase=0.0, segs=7):
    """Organic 3D undulating ribbon strip along +Y with tapered needle tip & UV repeat for live NSBTA scrolling!"""
    polys = []
    for plane in (0, 1):
        for i in range(segs):
            t0 = i / segs
            t1 = (i + 1) / segs
            y0, y1 = t0 * length, t1 * length
            # Taper smoothly to a razor point at tip and smooth base so V-scrolling light packets flow seamlessly!
            env0 = math.sin(t0 * math.pi) ** 0.55 * (1.0 - 0.35 * t0)
            env1 = math.sin(t1 * math.pi) ** 0.55 * (1.0 - 0.35 * t1)
            cx0 = wave_x * math.sin(t0 * cycles * 2.0 * math.pi + phase) * (0.18 + 0.82 * t0)
            cx1 = wave_x * math.sin(t1 * cycles * 2.0 * math.pi + phase) * (0.18 + 0.82 * t1)
            cz0 = wave_z * math.cos(t0 * cycles * 1.5 * math.pi + phase) * (0.18 + 0.82 * t0)
            cz1 = wave_z * math.cos(t1 * cycles * 1.5 * math.pi + phase) * (0.18 + 0.82 * t1)
            hw0 = width * 0.5 * max(0.05, env0)
            hw1 = width * 0.5 * max(0.05, env1)
            # 1.5 UV tiles along length so rapid scrolling packets streak continuously out of the hand!
            v0, v1 = (1.0 - t0) * 1.5, (1.0 - t1) * 1.5
            # Dim vertex brightness softly near the tip so scrolling light fades naturally into space
            b0 = 1.0 - 0.45 * (t0 ** 1.8)
            b1 = 1.0 - 0.45 * (t1 ** 1.8)
            c0 = (b0, min(1.0, b0 + 0.15), b0)
            c1 = (b1, min(1.0, b1 + 0.15), b1)
            if plane == 0:
                p00 = (cx0 - hw0, y0, cz0)
                p10 = (cx0 + hw0, y0, cz0)
                p11 = (cx1 + hw1, y1, cz1)
                p01 = (cx1 - hw1, y1, cz1)
            else:
                p00 = (cx0, y0, cz0 - hw0 * 0.82)
                p10 = (cx0, y0, cz0 + hw0 * 0.82)
                p11 = (cx1, y1, cz1 + hw1 * 0.82)
                p01 = (cx1, y1, cz1 - hw1 * 0.82)
            polys.append([(p00, (0.0, v0), c0), (p10, (1.0, v0), c0),
                          (p11, (1.0, v1), c1), (p01, (0.0, v1), c1)])
    return polys


def crystal_shard_mesh(length, width, thickness, asym=0.18):
    """True 3D faceted crystalline energy shard (8 triangles: elongated asymmetric bipyramid)."""
    tip_hi = (asym * width, length * 0.62, 0.0)
    tip_lo = (-asym * width * 0.6, -length * 0.38, 0.0)
    ring = [
        (-width * 0.52,  length * 0.06,  0.0),
        (0.0,            length * 0.14,  thickness * 0.55),
        (width * 0.48,  -length * 0.02,  0.0),
        (0.0,           -length * 0.06, -thickness * 0.55),
    ]
    uvs = [(0.05, 0.50), (0.50, 0.25), (0.95, 0.55), (0.50, 0.80)]
    c_hi = (1.0, 1.0, 1.0)
    c_mid = (0.86, 1.0, 0.92)
    c_lo = (0.64, 0.98, 0.80)
    tris = []
    for k in range(4):
        k2 = (k + 1) % 4
        tris.append([
            (tip_hi, (0.5, 0.0), c_hi),
            (ring[k], uvs[k], c_mid if k % 2 == 0 else c_hi),
            (ring[k2], uvs[k2], c_mid),
        ])
        tris.append([
            (tip_lo, (0.5, 1.0), c_lo),
            (ring[k2], uvs[k2], c_mid),
            (ring[k], uvs[k], c_lo if k % 2 == 0 else c_mid),
        ])
    return tris


def build_eff2_textures():
    """All textures for eff2 (solid emerald dimension dome, halos, tileable scrolling light streams, rays, shockwaves, swirls, sparkles)."""
    return [
        aurora_texture(),
        effectmodel.texture("uh_bolt", 32, 8, *paint((32, 8), lightning_core), EMERALD_GLOW),
        effectmodel.texture("uh_halo",   32, 32, *paint((32, 32), aura_halo),                           EMERALD_GLOW),
        effectmodel.texture("uh_core",   32, 32, *paint((32, 32), aura_halo),                           FLASH_WHITE),
        effectmodel.texture("uh_str_a",  32, 64, *paint((32, 64), light_stream_tileable(19)),           LIGHT_STREAM),
        effectmodel.texture("uh_str_b",  32, 64, *paint((32, 64), light_stream_tileable(53)),           LIGHT_STREAM),
        effectmodel.texture("uh_ray",    16, 64, *paint((16, 64), light_ray),                           FLASH_WHITE),
        effectmodel.texture("uh_ring",   32, 32, *paint((32, 32), shock_ring),                          EMERALD_GLOW),
        effectmodel.texture("uh_swirl",  32, 32, *paint((32, 32), swirl_arc),                           LIGHT_STREAM),
        effectmodel.texture("uh_spark",  16, 16, *paint((16, 16), spark_star),                          FLASH_WHITE),
    ]


def build_eff3_textures():
    """All textures for eff3 (failure shatter cracks, shatter flash burst, and faceted shining energy shards)."""
    return [
        effectmodel.texture("uh_shd_a",  32, 32, *paint((32, 32), shard_crystal(7)),  SHARD_CRYSTAL),
        effectmodel.texture("uh_shd_b",  32, 32, *paint((32, 32), shard_crystal(29)), FLASH_WHITE),
        effectmodel.texture("uh_crack",  32, 32, *paint((32, 32), crack_flash(31)),   FLASH_WHITE),
        effectmodel.texture("uh_sring",  32, 32, *paint((32, 32), shock_ring),        FLASH_WHITE),
        effectmodel.texture("uh_score",  32, 32, *paint((32, 32), aura_halo),         FLASH_WHITE),
    ]


def build_eff4_textures():
    """All textures for eff4 (impact/dead-stop/hand-recall energy rings, swirls, ball-clash sparks & mystical motes)."""
    return [
        effectmodel.texture("uh_ering",  32, 32, *paint((32, 32), shock_ring),  EMERALD_GLOW),
        effectmodel.texture("uh_sring",  32, 32, *paint((32, 32), shock_ring),  FLASH_WHITE),
        effectmodel.texture("uh_core",   32, 32, *paint((32, 32), aura_halo),   FLASH_WHITE),
        effectmodel.texture("uh_swirl",  32, 32, *paint((32, 32), swirl_arc),   LIGHT_STREAM),
        effectmodel.texture("uh_mote",   16, 16, *paint((16, 16), soft_mote),   EMERALD_GLOW),
        effectmodel.texture("uh_glint",  16, 16, *paint((16, 16), spark_star),  FLASH_WHITE),
    ]


def build_eff5_textures():
    """All textures for eff5 (dense refined energy dissipation during hand recall & Cut 04 afterglow)."""
    return [
        effectmodel.texture("uh_rmote",  16, 16, *paint((16, 16), soft_mote),    EMERALD_GLOW),
        effectmodel.texture("uh_rglint", 16, 16, *paint((16, 16), spark_star),   FLASH_WHITE),
        effectmodel.texture("uh_rwisp",  16, 32, *paint((16, 32), refined_wisp), LIGHT_STREAM),
        effectmodel.texture("uh_rring",  32, 32, *paint((32, 32), shock_ring),   EMERALD_GLOW),
        effectmodel.texture("uh_rsring", 32, 32, *paint((32, 32), shock_ring),   FLASH_WHITE),
    ]
