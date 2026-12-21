"""Textures and palettes for セブンシードバーン (Seven Seed Burn): dark obsidian pods, red & purple anime fire, and charcoal smoke."""

import math

from hissatsu_kit import clamp01

# 8-colour A5I3 ramps — alpha capped at 29 so DS hardware Edge Marking never puts black outlines on VFX.
POD_DARK = [
    (14, 10, 22),
    (26, 18, 40),
    (44, 30, 64),
    (68, 46, 92),
    (128, 30, 52),
    (204, 48, 36),
    (250, 120, 44),
    (255, 224, 148),
]

# Unified Red-and-Purple supernatural fire:
# Deep purple outline/tips -> vivid violet-purple -> deep reddish-purple -> blazing crimson-red interior -> hot core!
FIRE_RED = [
    (52, 8, 92),      # 0: deep shadow-purple outer outline & flame tips
    (104, 14, 146),   # 1: vivid mystic purple outer licks
    (154, 16, 108),   # 2: deep reddish-purple transition
    (198, 18, 52),    # 3: rich dark crimson-magenta
    (238, 30, 24),    # 4: blazing fiery red interior
    (255, 74, 22),    # 5: scorching scarlet-orange
    (255, 162, 46),   # 6: hot molten amber-gold core
    (255, 242, 188),  # 7: bright yellow-white heart
]

# Slightly deeper reddish-purple outer layer of the same fire (for back billows & outer vortex depth!)
FIRE_PURPLE = [
    (38, 4, 72),      # 0: dark obsidian-purple edge
    (82, 10, 128),    # 1: rich royal purple outline
    (128, 14, 122),   # 2: deep magenta-purple
    (172, 16, 78),    # 3: deep reddish-purple
    (216, 24, 38),    # 4: crimson-red interior
    (246, 56, 26),    # 5: bright fiery red-orange
    (255, 128, 44),   # 6: warm ember-orange
    (255, 220, 148),  # 7: pale hot core
]

FIRE_CORE = [
    (184, 34, 52),
    (226, 68, 42),
    (250, 122, 48),
    (255, 174, 78),
    (255, 212, 130),
    (255, 236, 184),
    (255, 248, 224),
    (255, 255, 248),
]

# Charcoal-ash smoke (modeled on Level-5 Burn Out smoke so it reads clearly against the bright white goal net!)
SMOKE_DARK = [
    (28, 26, 34),
    (46, 44, 54),
    (68, 66, 78),
    (96, 94, 108),
    (128, 126, 140),
    (162, 162, 174),
    (196, 196, 206),
    (228, 228, 236),
]

AURA_DARK = [
    (38, 8, 56),
    (76, 14, 96),
    (124, 22, 114),
    (178, 34, 78),
    (224, 62, 44),
    (252, 116, 44),
    (255, 188, 96),
    (255, 238, 192),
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
            alpha = alpha_sum / samples ** 2
            heat = heat_sum / alpha_sum if alpha_sum else 0.0
            indices.append(max(0, min(7, round(clamp01(heat) * 7))))
            alphas.append(max(0, min(max_alpha, round(clamp01(alpha) * max_alpha))))
    return indices, alphas


def pod_dark(u, v):
    """Faceted obsidian diamond pod with glowing ember fissure lines."""
    edge = max(abs(u), abs(v))
    ridge = clamp01(1.0 - abs(abs(u) - 0.02) / 0.14) * 0.22 + clamp01(1.0 - abs(v) / 0.16) * 0.16
    bevel = clamp01(1.0 - edge * 0.72) * 0.30
    crack1 = clamp01(1.0 - abs(u * 0.85 - v * 0.45 + 0.18 * math.sin(v * 6.5)) / 0.09)
    crack2 = clamp01(1.0 - abs(u * 0.55 + v * 0.75 - 0.14 * math.cos(u * 7.0)) / 0.085)
    core_vein = max(crack1, crack2 * 0.85) * clamp01(1.0 - edge * 0.82)
    heat = clamp01(0.08 + bevel + ridge + 0.72 * (core_vein ** 1.25))
    return heat, 1.0


def seed_flame(seed=17):
    """Genuine dancing teardrop flame sprite for an ignited seed (hot bright base -> sharp licking flame tips!)."""
    def shader(u, v):
        # y01: 0 at bottom of flame -> 1 at top flame tip
        y = (v + 1.0) * 0.5
        # S-curve flickering sway as the flame rises
        sway = 0.14 * math.sin(y * 7.5 + seed) * y + 0.07 * math.cos(y * 13.0 - seed) * (y ** 1.4)
        # Main teardrop envelope: rounded glowing bulb near y=0.28, tapering sharply upward with licking side tongues!
        dx = u - sway
        n = fbm(u * 1.1, v * 1.1, seed=seed, freq_x=4, freq_y=4, octaves=3)
        # Three distinct licking tongues: tall center tongue + two shorter side licks!
        w_center = 0.58 * math.sin(clamp01(y) * math.pi) ** 0.72 * (1.0 - 0.35 * y)
        t_center = clamp01(1.0 - abs(dx) / max(0.04, w_center + 0.18 * (n - 0.4)))
        # Side licks sprouting gently out of the mid-flame (never dangling down to the bottom edge!)
        mid_mask = clamp01((y - 0.24) / 0.18)
        w_left = 0.28 * clamp01(1.0 - abs(y - 0.50) / 0.30)
        t_left = clamp01(1.0 - abs(dx + 0.26 - 0.08 * y) / max(0.03, w_left)) * clamp01((0.80 - y) / 0.22) * mid_mask
        w_right = 0.26 * clamp01(1.0 - abs(y - 0.46) / 0.28)
        t_right = clamp01(1.0 - abs(dx - 0.26 + 0.08 * y) / max(0.03, w_right)) * clamp01((0.76 - y) / 0.22) * mid_mask

        shape = max(t_center, t_left * 0.90, t_right * 0.88)
        flame = clamp01((shape - 0.18 + 0.22 * (n - 0.5)) / 0.32)
        flame *= clamp01((y - 0.08) / 0.16) * clamp01((1.0 - y) / 0.06)
        if flame <= 0.01:
            return 0.0, 0.0
        # Hot white-gold core sitting low inside the flame (y ~ 0.28), cooling to deep saturated red/purple at tips!
        core_d = math.hypot(dx * 1.4, (y - 0.30) * 1.55)
        core = clamp01(1.0 - core_d / 0.52) ** 1.3
        heat = clamp01(0.12 + 0.58 * (1.0 - y) * shape + 0.55 * core + 0.18 * n)
        return heat, clamp01(flame * 0.98)
    return shader


def flame_wall(seed=7):
    """Level-5 style roaring horizontal anime fire curtain (modeled on Burn Out eff103450_01test & _04!).
    Tileable horizontally in U so cylinders/cones wrap seamlessly; jagged licking flame peaks at top (+v)!"""
    def shader(u, v):
        # y: 0 at bottom base -> 1 at top licking peaks
        y = (v + 1.0) * 0.5
        x01 = (u + 1.0) * 0.5  # 0..1 wrapping cleanly!
        # Lush curling anime flame tongues along U (tileable integer frequencies + wavy sway!)
        a = x01 * 2.0 * math.pi + 0.32 * math.sin(y * 5.0 + seed)
        peaks = (
            0.58
            + 0.20 * math.sin(a * 2.0 + seed)
            + 0.15 * math.cos(a * 3.0 - seed * 1.3)
            + 0.08 * math.sin(a * 5.0 + seed * 0.7)
        )
        n1 = fbm(u, v, seed=seed, freq_x=3, freq_y=3, octaves=3)
        n2 = fbm(u + 0.22 * math.sin(y * 5.0), v, seed=seed + 37, freq_x=4, freq_y=4, octaves=2)
        height = clamp01(peaks + 0.26 * (n1 - 0.5) + 0.14 * (n2 - 0.5))
        body = clamp01((height - y) / 0.18)
        pockets = clamp01((n2 - 0.20) / 0.38)
        body *= lerp_val(1.0, 0.42 + 0.58 * pockets, clamp01((y - 0.36) / 0.44))
        body *= clamp01(y / 0.10)
        if body <= 0.01:
            return 0.0, 0.0
        # Temperature gradient: scorching bright core near bottom (y=0.15..0.35), rich saturated flames mid, dark crimson/violet tips!
        temp = clamp01((1.0 - y / max(0.25, height)) * 0.92 + 0.25 * (n1 - 0.45))
        heat = clamp01(0.08 + 0.88 * (temp ** 1.15))
        return heat, clamp01(body * 0.96)
    return shader


def lerp_val(a, b, t):
    return a + (b - a) * t


def flame_billow(seed=29):
    """Boiling organic anime fireball cloud puff (rich crimson/purple edges, hot blazing interior, crisp curling lobes)."""
    def shader(u, v):
        r = math.hypot(u, v)
        if r >= 1.0:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        n1 = fbm(u, v, seed=seed, freq_x=4, freq_y=4, octaves=3)
        # Curled cauliflower/fireball lobes around perimeter
        lobes = 0.12 * math.sin(ang * 5.0 + seed) + 0.08 * math.cos(ang * 7.0 - seed)
        rad = r - lobes - 0.24 * (n1 - 0.5)
        body = clamp01((0.82 - rad) / 0.22)
        if body <= 0.01:
            return 0.0, 0.0
        # Bright molten inner swirl fading cleanly to deep saturated crimson/purple rim
        core = clamp01(1.0 - r / 0.64) ** 1.25
        heat = clamp01(0.10 + 0.55 * core + 0.38 * n1 * body)
        return heat, clamp01(body * 0.95)
    return shader


def ribbon_fire(seed=13):
    """Curled licking fire trail behind each converging ignited seed (v=1 head -> v=-1 wispy tail)."""
    def shader(u, v):
        t = (1.0 - v) * 0.5
        w = 0.88 * (1.0 - 0.66 * t)
        wav = 0.18 * math.sin(t * 14.0 + seed) * (0.25 + 0.75 * t)
        d = abs(u - wav)
        if d >= w:
            return 0.0, 0.0
        n = fbm(u, v, seed=seed, freq_x=4, freq_y=6, octaves=3)
        across = clamp01((w - d + 0.22 * (n - 0.5)) / max(0.15, w * 0.55))
        along = clamp01(1.0 - t ** 1.25) * clamp01(t / 0.08)
        body = across * along
        if body <= 0.01:
            return 0.0, 0.0
        heat = clamp01(0.18 + 0.78 * (1.0 - 0.55 * t) * across * (0.75 + 0.35 * n))
        return heat, clamp01(body * 0.96)
    return shader


def ring(u, v):
    r = math.hypot(u, v)
    band = clamp01(1.0 - abs(r - 0.74) / 0.22) ** 1.5
    ang = math.atan2(v, u)
    ripple = 0.80 + 0.20 * math.sin(ang * 7.0)
    return clamp01(0.28 + 0.72 * band), clamp01(band * ripple * 0.95)


def core_flash(u, v):
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    core = clamp01(1.0 - r / 0.52) ** 1.35
    halo = clamp01(1.0 - r) ** 1.85
    return clamp01(0.38 + 0.62 * core), clamp01(max(core, halo * 0.90))


def smoke_wisp(u, v):
    """Sculptural, dense charcoal-ash anime smoke cloud that pops clearly against the bright white goal net."""
    # Multi-lobed billowing cloud shape (3 overlapping puffs + fbm turbulence)
    d0 = math.hypot(u, v)
    d1 = math.hypot(u - 0.34, v - 0.16) * 1.35
    d2 = math.hypot(u + 0.32, v + 0.14) * 1.35
    d3 = math.hypot(u + 0.08, v - 0.30) * 1.45
    r = min(d0, d1, d2, d3)
    if r >= 1.0:
        return 0.0, 0.0
    n = fbm(u * 1.05, v * 1.05, seed=91, freq_x=4, freq_y=4, octaves=3)
    blob = clamp01(1.0 - (r - 0.24 * (n - 0.5)) / 0.96)
    alpha = clamp01((blob ** 0.72) * (0.78 + 0.42 * n))
    # Rich dark charcoal underside/core with misty ash-grey lit top rim
    lit = clamp01(0.5 + 0.45 * v + 0.25 * (n - 0.5))
    heat = clamp01(0.08 + 0.48 * lit * (1.0 - 0.35 * blob) + 0.16 * (1.0 - blob))
    return heat, alpha


def spark(u, v):
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    star = clamp01(1.0 - r / 0.68) ** 1.45
    return clamp01(0.32 + 0.68 * star), clamp01(star * 0.96)


def prayer_ring(u, v):
    """Solemn 7-node mystic ground circle beneath the keeper during prayer."""
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    outer = clamp01(1.0 - abs(r - 0.84) / 0.08) ** 1.35
    inner = clamp01(1.0 - abs(r - 0.56) / 0.06) ** 1.35
    sector = ((ang + math.pi / 2) / (2 * math.pi) * 7.0) % 1.0
    tick = clamp01(1.0 - abs(sector - 0.5) / 0.11) * clamp01(1.0 - abs(r - 0.70) / 0.16)
    glow = clamp01(1.0 - r / 0.58) ** 2.2 * 0.40
    val = max(outer, inner * 0.85, tick * 0.95, glow)
    return clamp01(0.20 + 0.80 * max(outer, tick, inner * 0.75)), clamp01(val * 0.94)


SPECS = {
    "ssb_pod":       ((32, 32), pod_dark,          POD_DARK,    29),
    "ssb_sflm_r":    ((32, 32), seed_flame(17),    FIRE_RED,    29),
    "ssb_sflm_p":    ((32, 32), seed_flame(43),    FIRE_PURPLE, 29),
    "ssb_rib_r":     ((32, 64), ribbon_fire(13),   FIRE_RED,    29),
    "ssb_rib_p":     ((32, 64), ribbon_fire(31),   FIRE_PURPLE, 29),
    "ssb_ring_r":    ((32, 32), ring,              FIRE_RED,    29),
    "ssb_ring_p":    ((32, 32), ring,              FIRE_PURPLE, 29),
    "ssb_wall_r":    ((32, 64), flame_wall(7),     FIRE_RED,    29),
    "ssb_wall_p":    ((32, 64), flame_wall(23),    FIRE_PURPLE, 29),
    "ssb_blw_r":     ((32, 32), flame_billow(29),  FIRE_RED,    29),
    "ssb_blw_p":     ((32, 32), flame_billow(53),  FIRE_PURPLE, 29),
    "ssb_core":      ((32, 32), core_flash,        FIRE_CORE,   29),
    "ssb_smoke":     ((32, 32), smoke_wisp,        SMOKE_DARK,  29),
    "ssb_spk_r":     ((16, 16), spark,             FIRE_RED,    29),
    "ssb_spk_p":     ((16, 16), spark,             FIRE_PURPLE, 29),
    "ssb_pray":      ((32, 32), prayer_ring,       AURA_DARK,   29),
}


def build(names):
    from nitro import effectmodel

    out = []
    for name in names:
        size, shader, palette, max_a = SPECS[name]
        indices, alphas = paint(size, shader, max_alpha=max_a)
        out.append(effectmodel.texture(name, *size, indices, alphas, palette))
    return out
