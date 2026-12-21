"""Textures for らいが (Raiga / 雷牙): refined golden electric lion + roaring sonic rings, gigavolt discharge core & turf debris."""

import math

import raion_art as base_art
from hissatsu_kit import clamp01

ELEC_CYAN = base_art.ELEC_CYAN
ELEC_GOLD = base_art.ELEC_GOLD
TURF_DUST = base_art.TURF_DUST

# Saturated deep electric-blue edge ramping cleanly to blazing white-hot plasma core!
ELEC_GIGAVOLT = [
    (0, 36, 215),
    (0, 92, 255),
    (12, 168, 255),
    (76, 224, 255),
    (176, 248, 255),
    (232, 254, 255),
    (250, 255, 255),
    (255, 255, 255),
]

TURF_DEBRIS = [
    (36, 98, 42),
    (76, 138, 62),
    (138, 128, 78),
    (194, 178, 120),
    (120, 224, 255),
    (210, 248, 255),
    (248, 255, 255),
    (255, 255, 255),
]


def _seg_dist_px(u, v, x0, y0, x1, y1, aspect=2.0):
    au, av = u, v * aspect
    ax0, ay0 = x0, y0 * aspect
    ax1, ay1 = x1, y1 * aspect
    dx, dy = ax1 - ax0, ay1 - ay0
    proj = clamp01(((au - ax0) * dx + (av - ay0) * dy) / (dx * dx + dy * dy + 1e-6))
    return math.hypot(au - (ax0 + proj * dx), av - (ay0 + proj * dy))


def gigavolt_core_shader(u, v):
    """Massive thick jagged gigavolt main lightning bolt: blazing white-hot core + saturated electric-blue rim (wraps in V!)."""
    if abs(u) > 0.96:
        return 0.0, 0.0
    pts = [(0.0, -1.0), (-0.28, -0.62), (0.26, -0.22), (-0.24, 0.18), (0.22, 0.62), (0.0, 1.0)]
    forks = [
        ((-0.28, -0.62), (-0.78, -0.34)),
        ((0.26, -0.22),  (0.80, 0.08)),
        ((-0.24, 0.18),  (-0.76, 0.50)),
        ((0.22, 0.62),   (0.76, 0.88)),
    ]
    d = 1e9
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = min(d, _seg_dist_px(u, v, x0, y0, x1, y1, aspect=1.75))
    df = 1e9
    for (x0, y0), (x1, y1) in forks:
        df = min(df, _seg_dist_px(u, v, x0, y0, x1, y1, aspect=1.75))
    edge = clamp01((0.96 - abs(u)) * 8.0)
    core = math.exp(-(d / 0.22) ** 2)
    blue_rim = math.exp(-(d / 0.44) ** 2)
    fork_c = math.exp(-(df / 0.095) ** 2) * 0.95
    fork_h = math.exp(-(df / 0.21) ** 2) * 0.60
    alpha = clamp01((core * 1.65 + blue_rim * 0.92 + fork_c + fork_h) * edge)
    heat = clamp01(0.06 + 0.30 * max(blue_rim, fork_h) + 0.92 * max(core, fork_c * 0.85))
    return heat, alpha


def stream_bolt_shader(seed=0.0):
    """Razor-sharp tileable vertically-scrolling high-voltage lightning stream ribbon (V wraps cleanly in [-1, 1])."""
    if seed < 1.0:
        pts_a = [(0.0, -1.0), (-0.48, -0.58), (0.44, -0.14), (-0.42, 0.34), (0.34, 0.72), (0.0, 1.0)]
        pts_b = [(0.12, -1.0), (0.56, -0.38), (-0.34, 0.10), (0.50, 0.56), (0.12, 1.0)]
    else:
        pts_a = [(0.0, -1.0), (0.48, -0.52), (-0.46, -0.06), (0.44, 0.42), (-0.32, 0.76), (0.0, 1.0)]
        pts_b = [(-0.10, -1.0), (-0.54, -0.36), (0.38, 0.16), (-0.48, 0.62), (-0.10, 1.0)]

    def fn(u, v):
        if abs(u) > 0.94:
            return 0.0, 0.0
        d1 = 1e9
        for (x0, y0), (x1, y1) in zip(pts_a, pts_a[1:]):
            d1 = min(d1, _seg_dist_px(u, v, x0, y0, x1, y1, aspect=2.0))
        d2 = 1e9
        for (x0, y0), (x1, y1) in zip(pts_b, pts_b[1:]):
            d2 = min(d2, _seg_dist_px(u, v, x0, y0, x1, y1, aspect=2.0))
        edge = clamp01((0.94 - abs(u)) * 7.0)
        core1 = math.exp(-(d1 / 0.12) ** 2)
        halo1 = math.exp(-(d1 / 0.28) ** 2)
        core2 = math.exp(-(d2 / 0.085) ** 2) * 0.92
        halo2 = math.exp(-(d2 / 0.21) ** 2) * 0.58
        alpha = clamp01((core1 * 1.55 + halo1 * 0.75 + core2 + halo2) * edge)
        heat = clamp01(0.08 + 0.34 * max(halo1, halo2) + 0.82 * max(core1, core2))
        return heat, alpha

    return fn


def roar_ring_shader(u, v):
    """Crisp thin thunder-roar sonic shockwave ring with spiky electric teeth (zero foggy washout)."""
    r = math.hypot(u, v)
    if r >= 0.94 or r < 0.32:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    ripple = 0.065 * math.sin(ang * 12.0) + 0.04 * math.cos(ang * 18.0 + 0.7)
    d_outer = abs(r - (0.72 + ripple))
    outer_core = math.exp(-(d_outer / 0.048) ** 2)
    outer_halo = math.exp(-(d_outer / 0.115) ** 2)
    alpha = clamp01((outer_core * 1.35 + outer_halo * 0.55) * clamp01((0.94 - r) * 7.0))
    heat = clamp01(0.18 + 0.36 * outer_halo + 0.72 * outer_core)
    return heat, alpha


def charge_orb_shader(u, v):
    """Tight, crisp concentrated thunder-fang energy core with razor radial electric filaments."""
    r = math.hypot(u, v)
    if r >= 0.92:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    arcs = (0.5 + 0.5 * math.sin(ang * 10.0 + 4.8 * r)) ** 7 * math.exp(-(r / 0.66) ** 1.8)
    core = math.exp(-(r / 0.24) ** 2)
    corona = math.exp(-(r / 0.44) ** 2) * 0.52
    alpha = clamp01((core * 1.40 + corona + arcs * 0.95) * clamp01((0.92 - r) * 6.0))
    heat = clamp01(0.20 + 0.68 * core + 0.48 * arcs)
    return heat, alpha


def turf_debris_shader(u, v):
    """Scattered electric-lit turf chunks & sparks kicking up from secondary ground lightning strikes."""
    pts = [
        (-0.52, -0.30, 0.16, 0.12), (-0.18, 0.24, 0.18, 0.20), (0.34, 0.40, 0.15, 0.85),
        (0.56, -0.18, 0.14, 0.15), (0.04, -0.42, 0.16, 0.90), (-0.42, 0.46, 0.13, 0.82),
        (0.26, -0.05, 0.13, 0.25), (-0.10, 0.68, 0.12, 0.95), (0.62, 0.28, 0.11, 0.88),
    ]
    best_a, best_h = 0.0, 0.0
    for px, py, rad, h in pts:
        d = math.hypot(u - px, v - py)
        if d < rad:
            a = clamp01((1.0 - d / rad) * 1.6)
            if a > best_a:
                best_a, best_h = a, h
    return best_h, best_a


EXTRA_SPECS = {
    "gigavolt_core": ((32, 64), "paint", gigavolt_core_shader,    ELEC_GIGAVOLT),
    "elec_stream":   ((32, 64), "paint", stream_bolt_shader(0.0), ELEC_GIGAVOLT),
    "elec_stream_g": ((32, 64), "paint", stream_bolt_shader(2.0), ELEC_GOLD),
    "roar_ring":     ((32, 32), "paint", roar_ring_shader,        ELEC_CYAN),
    "charge_orb":    ((32, 32), "paint", charge_orb_shader,       ELEC_CYAN),
    "turf_debris":   ((32, 32), "paint", turf_debris_shader,      TURF_DEBRIS),
}


def build(names):
    from nitro import effectmodel

    out = []
    for name in names:
        if name in EXTRA_SPECS:
            size, _, shader, palette = EXTRA_SPECS[name]
            indices, alphas = base_art.paint(size, shader)
            out.append(effectmodel.texture(name, *size, indices, alphas, palette, effectmodel.FORMAT_A5I3))
        else:
            out.extend(base_art.build([name]))
    return out
