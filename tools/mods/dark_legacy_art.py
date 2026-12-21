"""Procedural textures and palettes for ダークレガシー (Dark Legacy): bluish-purple black-cored void swirls,
warped-space singularity & tendrils, ground stomp shockwaves, and a Tenkuu-Otoshi-inspired layered deep
bluish-purple & white-speckled anime beam."""

import math

from hissatsu_kit import clamp01

# 8-colour A5I3 ramps shifted toward rich BLUISH-PURPLE / deep cosmic indigo-violet (index 0 = abyssal void black).
VOID_SWIRL = [
    (4, 2, 12),
    (16, 8, 52),
    (38, 18, 114),
    (68, 34, 178),
    (108, 64, 228),
    (156, 122, 248),
    (216, 202, 255),
    (255, 254, 255),
]

VOID_BEAM = [
    (4, 2, 14),
    (14, 6, 48),
    (32, 14, 96),
    (56, 26, 152),
    (92, 52, 206),
    (146, 114, 240),
    (216, 206, 255),
    (255, 255, 255),
]

VOID_TENDRIL = [
    (6, 4, 16),
    (20, 10, 62),
    (46, 22, 132),
    (80, 42, 194),
    (124, 78, 238),
    (176, 144, 252),
    (228, 218, 255),
    (255, 255, 255),
]

EARTH_VOID = [
    (26, 22, 48),
    (44, 38, 78),
    (68, 58, 112),
    (96, 84, 148),
    (128, 116, 182),
    (164, 154, 212),
    (202, 196, 236),
    (238, 236, 252),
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


def fbm(u, v, seed=11, freq_x=4, freq_y=4, octaves=3):
    val = amp = norm = 0.0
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
    """shader(u, v) -> (heat 0..1, alpha 0..1) with u, v in -1..1 (v up); alpha capped at 29 avoids DS Edge Marking."""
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


def void_swirl(u, v):
    """Black-cored spiralling bluish-purple void portal."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    angle = math.atan2(v, u)
    arms = 3
    twist = angle * arms + 11.5 * (r ** 0.72)
    spiral = 0.5 + 0.5 * math.sin(twist)
    spiral_sharp = spiral ** 1.35
    concentric = 0.5 + 0.5 * math.sin(r * 22.0 + angle * 2.0)
    swirl_band = clamp01(0.68 * spiral_sharp + 0.36 * concentric)

    core_mask = clamp01((0.36 - r) / 0.09)
    rim_glow = math.exp(-((r - 0.38) / 0.085) ** 2)
    outer_fade = clamp01((1.0 - r) / 0.24) ** 1.15

    disc_alpha = clamp01(core_mask * 0.99 + (0.48 + 0.52 * swirl_band) * outer_fade)
    if r < 0.32:
        heat = 0.02 * (r / 0.32)
    else:
        highlight = (spiral ** 4.0) * math.exp(-((r - 0.56) / 0.22) ** 2)
        heat = clamp01(0.18 + 0.44 * swirl_band + 0.34 * rim_glow + 0.26 * highlight)
        heat *= (1.0 - 0.92 * core_mask)
    return heat, disc_alpha


def warped_core(u, v):
    """Sinister combined warped-space singularity: jagged black event horizon with distorted bluish-violet corona."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    angle = math.atan2(v, u)
    warp = 0.07 * math.sin(angle * 5.0 + r * 9.0) + 0.04 * math.cos(angle * 8.0 - r * 14.0)
    rw = max(0.0, r + warp)
    core_mask = clamp01((0.42 - rw) / 0.08)
    rim = math.exp(-((rw - 0.46) / 0.095) ** 2)
    outer_ring = math.exp(-((rw - 0.72) / 0.11) ** 2) * (0.55 + 0.45 * math.sin(angle * 4.0 + r * 12.0))
    cracks = (0.5 + 0.5 * math.sin(angle * 9.0 + 10.0 * r + 2.0 * math.sin(angle * 3.0))) ** 3.0
    cracks *= clamp01((r - 0.34) / 0.14) * clamp01((1.0 - r) / 0.18)

    fade = clamp01((1.0 - r) / 0.20) ** 1.1
    alpha = clamp01(max(core_mask * 0.99, (0.36 + 0.64 * max(rim, outer_ring, cracks)) * fade))
    if core_mask > 0.85:
        heat = 0.0
    else:
        heat = clamp01(0.14 + 0.58 * rim + 0.38 * outer_ring + 0.44 * cracks) * (1.0 - 0.95 * core_mask)
    return heat, alpha


def shock_ring(u, v):
    """Expanding bluish-purple void shockwave ring with jagged radial energy cracks."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    angle = math.atan2(v, u)
    jagged = 0.035 * math.sin(angle * 12.0) + 0.02 * math.cos(angle * 20.0 + 1.1)
    rj = r + jagged
    outer = math.exp(-((rj - 0.82) / 0.075) ** 2)
    inner = 0.72 * math.exp(-((rj - 0.64) / 0.11) ** 2) * (0.65 + 0.35 * math.sin(angle * 16.0))
    dark_band = 0.65 * math.exp(-((rj - 0.74) / 0.06) ** 2)
    alpha = clamp01(max(outer, inner, dark_band * 0.8)) * clamp01((1.0 - r) / 0.08)
    heat = clamp01(0.24 + 0.66 * outer + 0.25 * inner - 0.30 * dark_band * (1.0 - outer))
    return heat, alpha


def void_tendril(u, v):
    """Jagged warped-space lightning/crack tendril tapering from v=-1 (base) to v=+1 (tip)."""
    t = (v + 1.0) * 0.5
    spine = 0.30 * math.sin(t * 7.8) + 0.14 * math.sin(t * 17.5 + 0.9)
    width = (0.36 * (1.0 - 0.78 * t) + 0.06) * (0.85 + 0.25 * math.sin(t * 14.0))
    dist = abs(u - spine)
    if dist >= width * 1.45:
        return 0.0, 0.0
    end_fade = clamp01(t / 0.10) * clamp01((1.0 - t) / 0.18)
    body = clamp01(1.0 - dist / width)
    sheath = clamp01(1.0 - dist / (width * 1.45))
    alpha = clamp01(sheath ** 0.9) * end_fade
    heat = clamp01(0.08 + 0.35 * sheath + 0.57 * (body ** 1.6))
    return heat, alpha


# ---------------- Tenkuu-Otoshi-inspired multi-layer axial beam textures (tileable along v!) ----------------

def beam_core3d(u, v):
    """100% SOLID opaque DARK bluish-purple abyssal plasma with black interior void streaks, black specks & crisp white flecks!"""
    phase_u = (u + 1.0) * math.pi
    phase_v = (v + 1.0) * math.pi
    n1 = fbm(u, v, seed=19, freq_x=4, freq_y=4, octaves=3)
    n_warp = fbm(u, v, seed=47, freq_x=4, freq_y=4, octaves=2) - 0.5
    wu = u + 0.16 * n_warp
    wv = v + 0.14 * (fbm(u, v, seed=61, freq_x=4, freq_y=4, octaves=2) - 0.5)

    # Pitch-black abyssal interior streaks & dark void pockets tearing through the bluish-purple core!
    dark_line = math.exp(-(((math.sin(phase_u * 2.0 + 0.55 * math.sin(phase_v))) / 0.28) ** 2))
    n_black = fbm(wu, wv, seed=71, freq_x=8, freq_y=6, octaves=3)
    black_speck = clamp01((n_black - 0.60) / 0.10)

    # Sparing, razor-sharp pure-white pinpoint sparkles & thin electric cracks (never washing out the dark core!)
    n_st = fbm(u, v, seed=113, freq_x=12, freq_y=10, octaves=2)
    white_fleck = clamp01((n_st - 0.72) / 0.07)

    # Dark moody bluish-purple base (heat 0.14..0.44), plunged to pitch-black (0.0) in void lines & black specks!
    heat = 0.16 + 0.28 * n1
    heat *= (1.0 - 0.92 * max(dark_line * 0.90, black_speck))
    if white_fleck > 0.22:
        heat = max(heat, 0.88 + 0.12 * white_fleck)
    return clamp01(heat), 1.0


def beam_base(u, v):
    """Layer 1 (like Tenkuu Otoshi eff104470_01): SOLID 100% opaque deep cosmic bluish-purple space-void body!"""
    au = abs(u)
    if au >= 0.98:
        return 0.0, 0.0
    # Soft crisp anti-aliased silhouette only on the outermost 8% edge; 100% SOLID opaque across the inner 90%!
    silhouette = clamp01((0.98 - au) / 0.10)
    n1 = fbm(u, v, seed=19, freq_x=4, freq_y=4, octaves=3)
    n2 = fbm(u + 0.12 * (n1 - 0.5), v, seed=41, freq_x=6, freq_y=4, octaves=3)
    # Deep midnight indigo center with billowing royal bluish-purple cosmic clouds & brighter violet edge rim!
    rim = math.exp(-((au - 0.84) / 0.11) ** 2)
    cloud = clamp01((n2 - 0.36) / 0.48)
    heat = clamp01(0.08 + 0.28 * cloud + 0.14 * n1 + 0.34 * rim)
    return heat, silhouette


def beam_speckles(u, v):
    """Parallax 3D sheath: swirling PITCH-BLACK void flecks & dark streaks paired with crisp white cosmic sparks!"""
    n_warp = fbm(u, v, seed=53, freq_x=4, freq_y=4, octaves=2) - 0.5
    wu = u + 0.15 * n_warp
    wv = v + 0.12 * (fbm(u, v, seed=67, freq_x=4, freq_y=4, octaves=2) - 0.5)

    # Dark pitch-black void tears & abyssal flecks orbiting around the beam surface!
    n_dark = fbm(wu, wv, seed=89, freq_x=6, freq_y=6, octaves=3)
    dark_wisp = clamp01((n_dark - 0.61) / 0.10)
    # Sharp pinpoint pure-white cosmic sparkles & thin filaments contrasting against the black & deep indigo!
    n_star = fbm(u, v, seed=113, freq_x=12, freq_y=10, octaves=2)
    white_star = clamp01((n_star - 0.71) / 0.07)
    n_fil = fbm(wu, v, seed=139, freq_x=14, freq_y=3, octaves=2)
    white_fil = clamp01((n_fil - 0.75) / 0.08)

    white = max(white_star, white_fil * 0.90)
    if white > 0.16:
        return clamp01(0.84 + 0.16 * white), clamp01(white * 1.15)
    if dark_wisp > 0.10:
        # Pure abyssal black/midnight-indigo flecks (heat 0.0..0.14)
        return 0.04 * (1.0 - dark_wisp), clamp01(dark_wisp * 1.05)
    return 0.0, 0.0


def beam_rim(u, v):
    """Layer 3 (like Tenkuu Otoshi eff104470_18): Electric bluish-violet flame-sheath & surging outer edge aura!"""
    au = abs(u)
    if au >= 0.99:
        return 0.0, 0.0
    phase = (v + 1.0) * math.pi
    n = fbm(u, v, seed=71, freq_x=4, freq_y=4, octaves=3)
    # Luminous crackling edge flames hugging BOTH borders of the beam (around |u| ~ 0.72..0.95)
    edge_band = math.exp(-((au - 0.78 + 0.06 * math.sin(phase * 2.0 + u * 4.0)) / 0.18) ** 2)
    surge = 0.65 + 0.35 * math.sin(phase * 2.0 + n * 4.0)
    inner_stream = clamp01(1.0 - abs(u - 0.26 * math.sin(phase)) / 0.22) * 0.45
    fade = clamp01((0.99 - au) / 0.16)
    alpha = clamp01((edge_band * surge * 0.92 + inner_stream) * fade)
    heat = clamp01(0.36 + 0.46 * edge_band * surge + 0.22 * (n - 0.4))
    return heat, alpha


def beam_aura(u, v):
    """Layer 4 (behind beam_base): Wide soft dark bluish-purple outer void glow halo."""
    au = abs(u)
    if au >= 0.99:
        return 0.0, 0.0
    phase = (v + 1.0) * math.pi
    pulse = 0.85 + 0.15 * math.sin(phase * 2.0)
    alpha = clamp01((1.0 - au) ** 1.35 * 0.85 * pulse)
    heat = clamp01(0.18 + 0.34 * (1.0 - au))
    return heat, alpha


def void_star(u, v):
    """4-point pure-white cosmic star sparkle (like Tenkuu Otoshi c_star_8 / eff104470_07)."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    ax, ay = abs(u), abs(v)
    h_arm = clamp01(1.0 - ay / (0.16 * (1.0 - 0.80 * ax) + 0.02)) * clamp01(1.0 - ax)
    v_arm = clamp01(1.0 - ax / (0.16 * (1.0 - 0.80 * ay) + 0.02)) * clamp01(1.0 - ay)
    core = clamp01(1.0 - r / 0.42) ** 1.4
    halo = clamp01(1.0 - r / 0.88) ** 2.0 * 0.52
    alpha = clamp01(max(h_arm, v_arm, core, halo))
    heat = clamp01(0.65 + 0.35 * max(core, h_arm, v_arm))
    return heat, alpha


def void_shard(u, v):
    """Sharp elongated bluish-purple & pure-white streaking energy shard."""
    au, av = abs(u), abs(v)
    if au >= 0.95 or av >= 0.98:
        return 0.0, 0.0
    width = 0.46 * (1.0 - av ** 1.15)
    if width <= 0.01:
        return 0.0, 0.0
    across = clamp01(1.0 - au / width)
    core = clamp01(1.0 - au / (width * 0.48)) * clamp01(1.0 - av / 0.82)
    alpha = clamp01(across ** 0.85)
    heat = clamp01(0.24 + 0.76 * core)
    return heat, alpha


def void_glow(u, v):
    """Soft deep bluish-purple dark void aura billboard."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    core = clamp01(1.0 - r / 0.45) ** 1.4
    alpha = clamp01((1.0 - r) ** 1.5 * 0.92)
    return clamp01(0.14 + 0.56 * core), alpha


def void_dust(u, v):
    """Stylized turf dust cloud tinted by dark bluish-purple void energy."""
    lobes = [(0.0, 0.06, 0.52), (-0.34, -0.06, 0.42), (0.36, -0.04, 0.40), (-0.16, 0.30, 0.34), (0.20, 0.26, 0.32)]
    d = min(math.hypot(u - cx, v - cy) - rad for cx, cy, rad in lobes)
    if d > 0.08:
        return 0.0, 0.0
    alpha = clamp01((0.06 - d) / 0.10) * 0.92
    if d > -0.045:
        return 0.12, alpha
    lit = v * 0.65 - u * 0.28 + 0.18
    return (0.78 if lit > 0.16 else 0.48 if lit > -0.14 else 0.24), alpha


SPECS = {
    "dl_swirl":         ((64, 64), void_swirl,    VOID_SWIRL),
    "dl_warped_core":   ((64, 64), warped_core,   VOID_SWIRL),
    "dl_shock_ring":    ((64, 64), shock_ring,    VOID_SWIRL),
    "dl_tendril":       ((32, 64), void_tendril,  VOID_TENDRIL),
    "dl_beam_core3d":   ((64, 64), beam_core3d,   VOID_BEAM),
    "dl_beam_base":     ((64, 64), beam_base,     VOID_BEAM),
    "dl_beam_speckles": ((64, 64), beam_speckles, VOID_BEAM),
    "dl_beam_rim":      ((64, 64), beam_rim,      VOID_BEAM),
    "dl_beam_aura":     ((32, 64), beam_aura,     VOID_BEAM),
    "dl_star":          ((32, 32), void_star,     VOID_BEAM),
    "dl_shard":         ((32, 32), void_shard,    VOID_TENDRIL),
    "dl_glow":          ((32, 32), void_glow,     VOID_SWIRL),
    "dl_dust":          ((32, 32), void_dust,     EARTH_VOID),
}


def build(names=None):
    from nitro import effectmodel

    out = []
    for name in (SPECS if names is None else names):
        size, shader, palette = SPECS[name]
        # Beam 3D core is 100% solid opaque (alpha 31); translucent overlays stay at 29.
        max_a = 31 if name in ("dl_beam_base", "dl_beam_core3d") else 29
        indices, alphas = paint(size, shader, max_alpha=max_a)
        out.append(effectmodel.texture(name, *size, indices, alphas, palette))
    return out
