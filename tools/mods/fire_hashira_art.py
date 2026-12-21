"""3D meshes, calligraphic ink-brush fire textures, palettes, and custom SFX for ファイアはしら (Fire Hashira).

Visual signature: "Sumi-e / Calligraphic Ink-Brush Fire"
  - Vivid luminous orange interior with crisp outer scarlet edges and hot golden-white brush spines.
  - Procedural dry-brush calligraphy strokes (kasure bristle grooves, tapered whip tails, open enso
    brush rings, directional turf-slash strokes, and shibuki ink-splatter embers) — zero generic blobs.

Effect pacs (2 compact DS effect models, well within VRAM):
  1. eff10986001 — Foot-sole ignition enso & brush tongues, stomp ground enso & flash,
                   turf-ignition calligraphic fire strokes, scorched mark, and curling aftermath smoke.
  2. eff10986002 — Sculpted wavy calligraphic flame pillar (inner core + outer scarlet-rimmed sheath +
                   base enso crown + 6 spiraling 3D brush-flame ribbons + rising splatter embers)
                   and Shoot-Block ball-impact flares/wings + incoming shot cone.
"""

import math
import random
import struct
import zlib
from pathlib import Path

from hissatsu_kit import clamp01
from nitro import effectmodel as em
import stroke_head

SFX_SR = 16000


# ---------------------------------------------------------------- Signature Calligraphic Fire Palettes

# Incandescent furnace core palette (pil_core): rich scarlet -> blazing vibrant orange -> hot gold -> white-hot spine!
PAL_CORE_BLAZE = [
    (186, 16, 12),    # 0: rich outer scarlet
    (234, 42, 12),    # 1: blazing scarlet-vermilion
    (255, 86, 12),    # 2: deep fiery orange
    (255, 126, 16),   # 3: signature vibrant orange body
    (255, 168, 30),   # 4: luminous amber-orange
    (255, 212, 72),   # 5: molten solar gold
    (255, 240, 148),  # 6: incandescent hot gold
    (255, 254, 232),  # 7: white-hot core streak
]

# Primary calligraphic brush fire: crisp bold scarlet ink border -> rich vivid orange body -> hot gold spine.
# Alpha capped at 29 so DS hardware Edge Marking never draws black outlines on VFX.
PAL_BRUSH_ORANGE = [
    (152, 8, 14),     # 0: crisp bold crimson-scarlet ink border
    (208, 18, 14),    # 1: vivid outer scarlet border
    (242, 42, 12),    # 2: blazing scarlet-vermilion
    (255, 88, 12),    # 3: deep signature orange
    (255, 128, 16),   # 4: rich luminous orange interior
    (255, 174, 34),   # 5: bright fiery amber-orange
    (255, 218, 86),   # 6: scorching gold brush spine
    (255, 248, 186),  # 7: incandescent highlight spine
]

# Outer scarlet-heavy calligraphic strokes (sweeping outer brush crests, turf flames, splatter).
PAL_BRUSH_SCARLET = [
    (132, 6, 14),     # 0: deep sumi-crimson outer rim
    (196, 14, 14),    # 1: bold outer scarlet
    (236, 30, 14),    # 2: intense blazing scarlet
    (255, 76, 14),    # 3: scarlet-orange
    (255, 128, 22),   # 4: vibrant orange interior
    (255, 182, 52),   # 5: bright golden-orange
    (255, 228, 124),  # 6: molten gold spine
    (255, 250, 212),  # 7: hot tip flash
]

# Hot golden-orange flash / impact starburst (still framed by outer scarlet!).
PAL_BRUSH_CORE = [
    (188, 20, 14),    # 0: outer scarlet edge
    (236, 46, 16),    # 1: scarlet-vermilion
    (255, 92, 18),    # 2: deep orange
    (255, 138, 26),   # 3: bright orange
    (255, 180, 48),   # 4: bright amber-orange
    (255, 214, 98),   # 5: solar gold
    (255, 238, 168),  # 6: pale hot gold
    (255, 252, 224),  # 7: white-hot center
]

# Sumi-ink & warm ash aftermath smoke (reads crisply on bright green stadium pitch!).
PAL_SUMI_SMOKE = [
    (36, 32, 34),     # 0: soft charcoal sumi outline
    (58, 52, 54),     # 1: dark ash grey
    (84, 76, 78),     # 2: medium warm charcoal
    (114, 106, 106),  # 3: smoky grey
    (146, 138, 136),  # 4: soft ash
    (178, 172, 168),  # 5: light wisp grey
    (208, 204, 200),  # 6: pale smoke
    (236, 232, 228),  # 7: soft bright wisp highlight
]

# Crisp white-gold incoming shot speed cone (Shoot Block).
PAL_SHOT_WIND = [
    (168, 196, 224),
    (192, 214, 236),
    (212, 228, 244),
    (226, 238, 250),
    (238, 246, 255),
    (246, 250, 255),
    (252, 254, 255),
    (255, 255, 255),
]


# ---------------------------------------------------------------- Deterministic noise & brush math

def _hash2(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def _vnoise(x, y, px, py, seed):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    ux, uy = fx * fx * (3.0 - 2.0 * fx), fy * fy * (3.0 - 2.0 * fy)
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
        val += a * _vnoise((u * 0.5 + 0.5) * fx, (v * 0.5 + 0.5) * fy, fx, fy, seed + o * 29)
        norm += a
        a *= 0.5
        fx *= 2
        fy *= 2
    return val / norm


def _smoothstep(edge0, edge1, x):
    t = clamp01((x - edge0) / (edge1 - edge0)) if abs(edge1 - edge0) > 1e-6 else (1.0 if x >= edge1 else 0.0)
    return t * t * (3.0 - 2.0 * t)


def _dist_seg(px, py, ax, ay, bx, by):
    """Return (distance, t_along_segment) from point (px, py) to segment AB."""
    dx, dy = bx - ax, by - ay
    l2 = dx * dx + dy * dy
    if l2 < 1e-9:
        return math.hypot(px - ax, py - ay), 0.0
    t = clamp01(((px - ax) * dx + (py - ay) * dy) / l2)
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy)), t


def _paint_a5i3(size, shader, samples=3, max_alpha=29):
    """Supersampled A5I3 texture baker: shader(u, v) -> (heat 0..1, alpha 0..1) on [-1, 1] x [-1, 1]."""
    w, h = size
    indices, alphas = [], []
    for y in range(h):
        for x in range(w):
            h_sum = a_sum = 0.0
            for sy in range(samples):
                for sx in range(samples):
                    u = ((x + (sx + 0.5) / samples) / w) * 2.0 - 1.0
                    v = 1.0 - ((y + (sy + 0.5) / samples) / h) * 2.0
                    heat, alpha = shader(u, v)
                    h_sum += heat * alpha
                    a_sum += alpha
            alpha = a_sum / (samples * samples)
            heat = h_sum / a_sum if a_sum > 1e-6 else 0.0
            indices.append(max(0, min(7, round(clamp01(heat) * 7))))
            alphas.append(max(0, min(max_alpha, round(clamp01(alpha) * max_alpha))))
    return indices, alphas


def _brush_stroke_eval(d, width, along, bristle_coord, seed=7, dry_start=0.52, crisp_rim=True):
    """Evaluate a single Japanese calligraphy brush stroke!
    d: perpendicular distance from centerline
    width: half-width of the stroke at this point
    along: normalized progress 0 (brush entry) -> 1 (tapered whip tail)
    bristle_coord: perpendicular coordinate normalized by width (-1..1) for kasure dry-brush grooves
    Returns (heat, alpha) where edges are crisp outer scarlet (low heat) and interior is bright orange/gold.
    """
    if width <= 1e-5 or d > width * 1.45:
        return 0.0, 0.0

    # Bold painterly dry-brush bristle streaks (kasure) — low-frequency so they read as clean Japanese
    # sumi-e brush sweeps on 256x192 DS (NEVER noisy spaghetti lines!).
    b_freq = 2.6 + 1.4 * along
    bristle = (
        0.62 * math.sin(bristle_coord * b_freq * math.pi + seed * 1.7 + along * 1.6)
        + 0.24 * math.sin(bristle_coord * (b_freq * 1.8) * math.pi - seed * 2.1 + along * 2.8)
        + 0.14 * (fbm(bristle_coord * 1.2, along * 0.7, seed=seed + 41, freq_x=4, freq_y=4, octaves=2) * 2.0 - 1.0)
    )

    # Brush edge splits into expressive dry-brush hairs ONLY in the trailing whip tail
    dryness = _smoothstep(dry_start, 0.98, along)
    edge_warp = width * (0.10 + 0.30 * dryness) * bristle
    nd = d / max(width + edge_warp, 1e-4)

    # Hard calligraphic silhouette (sharp ink-like edge, not cloudy Gaussian!)
    alpha = 1.0 - _smoothstep(0.78, 1.03, nd)

    # Dry-brush splits carve clean bold streaks in the whip tail
    if dryness > 0.04 and alpha > 0.0:
        groove = 0.5 + 0.5 * bristle
        cut = _smoothstep(0.22, 0.60, groove + (1.0 - dryness) * 0.60)
        alpha *= (1.0 - 0.78 * dryness) + 0.78 * dryness * cut

    if alpha <= 0.01:
        return 0.0, 0.0

    # High-contrast signature distribution:
    # Outer 30% rim = BOLD CRISP SCARLET INK BORDER (heat 0.03..0.28)
    # Wide inner body = BLAZING SIGNATURE ORANGE -> NARROW HOT GOLD SPINE (heat 0.36..0.98)!
    core_factor = clamp01(1.0 - nd)
    if crisp_rim:
        if core_factor < 0.30:
            heat = 0.03 + 0.25 * (core_factor / 0.30)
        else:
            t_in = (core_factor - 0.30) / 0.70
            heat = 0.36 + 0.62 * (t_in ** 0.96)
    else:
        heat = 0.14 + 0.84 * (core_factor ** 0.90)

    heat += 0.08 * bristle * (0.3 + 0.7 * dryness)
    heat *= (1.0 - 0.14 * _smoothstep(0.76, 1.0, along))
    return clamp01(heat), clamp01(alpha)


def _merge_strokes(acc_h, acc_a, h, a):
    """Composite brush strokes so overlapping interiors blaze hotter while preserving crisp scarlet borders."""
    if a <= 0.005:
        return acc_h, acc_a
    if acc_a <= 0.005:
        return h, a
    # Brighter interior dominates; edges blend crisply
    new_a = clamp01(acc_a + a * (1.0 - acc_a * 0.65))
    w_new = a * (0.45 + 0.75 * h)
    w_old = acc_a * (0.45 + 0.75 * acc_h)
    new_h = clamp01((acc_h * w_old + h * w_new) / max(w_old + w_new, 1e-5) + 0.14 * min(acc_a, a) * max(acc_h, h))
    return new_h, new_a


# ---------------------------------------------------------------- Calligraphic Fire Textures

def make_textures():
    """Bake all 6 signature calligraphic brush-fire textures into DS A5I3 format."""

    # 0. tex_pillar_core (64x64, SEAMLESS U+V):
    #    BLAZING INCANDESCENT FURNACE HEART! Continuous searing white-gold & orange upward fire currents
    #    that shine brightly right through the open calligraphic brush mantle!
    def pillar_core_shader(u, v):
        # Seamless periodic upward-roaring flame plasma + incandescent calligraphic heat veins
        n1 = fbm(u, v, seed=19, freq_x=4, freq_y=4, octaves=3)
        n2 = fbm(u + 0.35 * math.sin(v * math.pi), v * 2.0, seed=43, freq_x=4, freq_y=4, octaves=2)
        # 3 narrow blazing white-gold upward energy tongues inside a rich fiery orange inferno body
        vein = 0.0
        for uc, v_off, ph in ((-0.66, 0.0, 0.2), (0.0, 0.34, 2.3), (0.66, 0.68, 4.4)):
            along = ((v + 1.0) * 0.5 + v_off) % 1.0
            cx = uc + 0.24 * math.sin(along * math.pi * 2.0 + ph)
            du = ((u - cx + 1.0) % 2.0) - 1.0
            w = 0.30 * (0.50 + 0.50 * math.sin(along * math.pi))
            if abs(du) < w:
                vein = max(vein, (1.0 - abs(du) / w) ** 1.15)
        heat = clamp01(0.14 + 0.38 * n1 + 0.18 * n2 + 0.48 * vein)
        # Keep the heart solid & roaring with subtle flickering flame edges
        alpha = clamp01(0.82 + 0.18 * n1 + 0.16 * vein)
        return heat, alpha

    # 1. tex_pillar_brush (64x64, SEAMLESS U+V):
    #    HEROIC OPENWORK CALLIGRAPHIC BRUSH MANTLE! Only 3 bold sweeping S-curve ink-brush flames
    #    with ~42% transparent windows so the blazing white-gold core shines dramatically through!
    PILLAR_STROKES = [
        # (u_center, v_offset, wave_amp, phase, base_w, seed)
        (-0.66, 0.00, 0.28, 0.4, 0.44, 11),
        ( 0.02, 0.34, 0.26, 2.5, 0.46, 23),
        ( 0.68, 0.68, 0.28, 4.6, 0.44, 37),
    ]
    PILLAR_DROPS = [
        (-0.34, 0.72, 0.072), ( 0.36, 0.14, 0.068), (-0.88, -0.44, 0.064), ( 0.84, -0.70, 0.066),
    ]

    def pillar_brush_shader(u, v):
        acc_h = acc_a = 0.0
        for uc, v_off, amp, ph, bw, seed in PILLAR_STROKES:
            along = ((v + 1.0) * 0.5 + v_off) % 1.0
            cx = uc + amp * math.sin(along * math.pi * 2.0 + ph)
            du = ((u - cx + 1.0) % 2.0) - 1.0
            # Dramatic thick brush entry -> sweeping fiery orange belly -> crisp dry-brush whip tail!
            w = bw * _smoothstep(0.0, 0.11, along) * (1.0 - 0.86 * (along ** 1.25))
            h, a = _brush_stroke_eval(abs(du), w, along, du / max(w, 1e-4), seed=seed, dry_start=0.52)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)

        for dx, dy, r in PILLAR_DROPS:
            du = ((u - dx + 1.0) % 2.0) - 1.0
            dv = (((v - dy + 1.0) % 2.0) - 1.0) * 1.40
            dd = math.hypot(du, dv)
            if dd < r * 1.35:
                da = 1.0 - _smoothstep(r * 0.58, r * 1.08, dd)
                dh = 0.18 + 0.76 * clamp01(1.0 - dd / r)
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, dh, da)

        return clamp01(acc_h), clamp01(acc_a)

    # 2. tex_brush_ribbon (32x64, seamlessly tileable in V):
    #    ONE SINGLE MASSIVE, HEROIC SWEEPING CALLIGRAPHIC FLAME-WAVE STROKE (zero noodle strings!)
    #    with bold orange interior, unmistakable scarlet ink border, and crisp flying splatter embers!
    def brush_ribbon_shader(u, v):
        acc_h = acc_a = 0.0
        along = ((v + 1.0) * 0.5) % 1.0
        # Dramatic sweeping S-curve calligraphy stroke filling the full ribbon width boldly
        cx = 0.24 * math.sin(along * math.pi * 2.0 - 0.35)
        du = u - cx
        head = _smoothstep(0.0, 0.10, along)
        tail = (1.0 - along) ** 0.78
        w = 0.66 * head * (0.14 + 0.86 * tail)
        h, a = _brush_stroke_eval(abs(du), w, along, du / max(w, 1e-4), seed=131, dry_start=0.54)
        acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)
        # Expressive outer calligraphic flick-crest curling off the belly (Hinokami Kagura fire-hook!)
        if 0.18 <= along <= 0.68:
            fl_a = (along - 0.18) / 0.50
            fx = cx + 0.28 + 0.32 * math.sin(fl_a * math.pi * 0.85)
            fw = 0.26 * _smoothstep(0.0, 0.18, fl_a) * ((1.0 - fl_a) ** 0.85)
            fh, fa = _brush_stroke_eval(abs(u - fx), fw, fl_a, (u - fx) / max(fw, 1e-4), seed=149, dry_start=0.40)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, fh, fa)
        # Bold flying ink-ember droplets
        for sx, sy, sr in [(-0.56, 0.44, 0.105), (0.58, -0.26, 0.092)]:
            dd = math.hypot(u - sx, (((v - sy + 1.0) % 2.0) - 1.0) * 1.30)
            if dd < sr * 1.3:
                da = 1.0 - _smoothstep(sr * 0.55, sr * 1.08, dd)
                dh = 0.16 + 0.78 * clamp01(1.0 - dd / sr)
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, dh, da)
        return clamp01(acc_h), clamp01(acc_a)

    # 3. tex_sole_brush (64x64):
    #    Blazing Japanese Enso (open calligraphic brush circle) with sweeping dry-brush tails & splatters!
    #    Used beneath the raised burning foot AND as the ground stomp shockwave & pillar base ring!
    def enso_brush_shader(u, v):
        r = math.hypot(u, v)
        if r < 0.08 or r > 0.98:
            return 0.0, 0.0
        ang = math.atan2(v, u)  # -pi..pi
        # Progress around the circle starting from angle -0.35 rad sweeping almost full 335 deg
        prog = ((ang + 0.35) % (2.0 * math.pi)) / (2.0 * math.pi)
        # Main enso arc: 0.02 -> 0.92 (deliberate calligraphic open gap with wispy dry tail!)
        acc_h = acc_a = 0.0
        if 0.01 <= prog <= 0.94:
            along = (prog - 0.01) / 0.93
            # Slightly organic hand-painted radius wobble
            r0 = 0.62 + 0.055 * math.sin(prog * math.pi * 4.0 + 0.5) - 0.04 * along
            dr = r - r0
            # Thick loaded brush start -> slight pinch -> bold sweep -> streaky dry-brush finish
            w = 0.21 * _smoothstep(0.0, 0.09, along) * (0.38 + 0.62 * (1.0 - along) ** 0.58)
            h, a = _brush_stroke_eval(abs(dr), w, along, dr / max(w, 1e-4), seed=173, dry_start=0.50)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)

        # Second inner fast-flick brush arc (adds dynamic spinning flame energy!)
        prog2 = ((ang + 2.6) % (2.0 * math.pi)) / (2.0 * math.pi)
        if 0.05 <= prog2 <= 0.62:
            along2 = (prog2 - 0.05) / 0.57
            r2 = 0.42 + 0.04 * math.cos(prog2 * math.pi * 5.0)
            dr2 = r - r2
            w2 = 0.11 * _smoothstep(0.0, 0.15, along2) * ((1.0 - along2) ** 0.75)
            h2, a2 = _brush_stroke_eval(abs(dr2), w2, along2, dr2 / max(w2, 1e-4), seed=191, dry_start=0.35)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, h2, a2)

        # Tangential ink-splatter dots flung outward by the circular brushstroke
        for sx, sy, sr in [(0.78, -0.34, 0.07), (0.85, -0.14, 0.05), (-0.74, 0.52, 0.06), (-0.52, -0.74, 0.055)]:
            dd = math.hypot(u - sx, v - sy)
            if dd < sr * 1.3:
                da = 1.0 - _smoothstep(sr * 0.55, sr * 1.15, dd)
                dh = 0.16 + 0.72 * clamp01(1.0 - dd / sr)
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, dh, da)

        return clamp01(acc_h), clamp01(acc_a)

    # 4. tex_turf_stroke (32x64, seamlessly tileable in V for high-speed rushing turf fire!):
    def turf_stroke_shader(u, v):
        acc_h = acc_a = 0.0
        specs = [
            (0.00, 0.00, 0.44, 0.10, 211),
            (-0.34, 0.35, 0.22, 0.08, 227),
            ( 0.34, 0.68, 0.22, 0.09, 241),
        ]
        for off_u, v_off, bw, amp, seed in specs:
            la = ((v + 1.0) * 0.5 + v_off) % 1.0
            cx = off_u + amp * math.sin(la * math.pi * 2.0 + seed)
            du = u - cx
            w = bw * _smoothstep(0.0, 0.10, la) * (1.0 - 0.78 * (la ** 1.2))
            h, a = _brush_stroke_eval(abs(du), w, la, du / max(w, 1e-4), seed=seed, dry_start=0.38)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)
        return clamp01(acc_h), clamp01(acc_a)

    # 5. tex_impact_splat (64x64):
    #    Explosive sweeping calligraphic brush-flicks & fiery ink-splatter (shibuki) for stomp & Shoot-Block!
    SPLAT_ARCS = [
        # (base_ang, r_start, r_end, curl_rad, width, seed)
        (0.15, 0.14, 0.94,  0.42, 0.16, 271),
        (1.05, 0.16, 0.88, -0.38, 0.14, 283),
        (1.92, 0.14, 0.96,  0.45, 0.17, 293),
        (2.86, 0.15, 0.86, -0.36, 0.14, 307),
        (3.74, 0.14, 0.95,  0.44, 0.16, 317),
        (4.62, 0.16, 0.90, -0.40, 0.15, 331),
        (5.48, 0.15, 0.92,  0.38, 0.15, 347),
    ]
    SPLAT_BLOBS = [
        ( 0.72,  0.48, 0.085), (-0.76,  0.36, 0.075), ( 0.42, -0.78, 0.080),
        (-0.56, -0.64, 0.070), ( 0.84, -0.18, 0.065), (-0.22,  0.84, 0.068),
    ]

    def impact_splat_shader(u, v):
        r = math.hypot(u, v)
        if r > 0.98:
            return 0.0, 0.0
        acc_h = acc_a = 0.0
        # Blazing calligraphy ink-press center with scarlet rim
        if r < 0.46:
            n = fbm(u * 2.2, v * 2.2, seed=263, freq_x=5, freq_y=5, octaves=2)
            rr = r / (0.38 + 0.09 * (n - 0.5))
            ca = 1.0 - _smoothstep(0.74, 1.02, rr)
            ch = 0.14 + 0.86 * clamp01(1.0 - rr) ** 0.75
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, ch, ca)
        ang = math.atan2(v, u) % (2.0 * math.pi)
        # Curved sweeping brush flicks flinging outward like wet fire-ink!
        for ra, r0, r1, curl, bw, seed in SPLAT_ARCS:
            if r0 <= r <= r1:
                along = clamp01((r - r0) / (r1 - r0))
                target_ang = (ra + curl * (along ** 1.35)) % (2.0 * math.pi)
                da = ((ang - target_ang + math.pi) % (2.0 * math.pi)) - math.pi
                perp = abs(da) * r
                w = bw * (0.45 + 0.55 * _smoothstep(0.0, 0.14, along)) * ((1.0 - along) ** 0.75)
                if perp < w * 1.45:
                    h, a = _brush_stroke_eval(perp, max(w, 0.016), along, (da * r) / max(w, 0.016),
                                              seed=seed, dry_start=0.45)
                    acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)
        for bx, by, br in SPLAT_BLOBS:
            dd = math.hypot(u - bx, v - by)
            if dd < br * 1.35:
                da = 1.0 - _smoothstep(br * 0.58, br * 1.08, dd)
                dh = 0.12 + 0.78 * clamp01(1.0 - dd / br)
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, dh, da)
        return clamp01(acc_h), clamp01(acc_a)

    # 6. tex_brush_smoke (64x64):
    #    Crisp curled anime / ukiyo-e billowing smoke puff (like Panel 3's hand-drawn rising smoke curls!).
    def brush_smoke_shader(u, v):
        r = math.hypot(u, v)
        if r > 0.94:
            return 0.0, 0.0
        n = fbm(u * 1.4, v * 1.4, seed=311, freq_x=4, freq_y=4, octaves=3)
        # Organic rounded cloud silhouette (unified body, NOT separate balls!)
        ang = math.atan2(v, u)
        lobe = 0.68 + 0.12 * math.sin(ang * 3.0 + 0.6) + 0.07 * math.cos(ang * 5.0 - 0.8) + 0.10 * (n - 0.5)
        nd = r / lobe
        if nd > 1.04:
            return 0.0, 0.0
        alpha = (1.0 - _smoothstep(0.76, 1.02, nd)) * 0.86
        # Stylized ukiyo-e inner curl line (dark sumi swirl tucked inside the billow)
        curl_d = abs(math.hypot(u + 0.10, v - 0.06) - 0.30)
        curl_cut = 1.0 - 0.42 * (1.0 - _smoothstep(0.03, 0.09, curl_d)) * _smoothstep(-0.2, 0.4, u + v)
        # Soft shaded ash: crisp darker sumi edge -> bright warm light-grey billow top
        rim = _smoothstep(0.0, 0.32, 1.0 - nd)
        lit = clamp01(0.22 + 0.68 * rim * (0.68 + 0.32 * (v * 0.5 + 0.5)) * curl_cut)
        return lit, clamp01(alpha)

    # 7. tex_shot_streak (32x64): Crisp directional wind streaks for Shoot-Block incoming ball cone
    def shot_streak_shader(u, v):
        along = clamp01((v + 1.0) * 0.5)
        n = fbm(u * 2.0, v * 0.6, seed=353, freq_x=6, freq_y=3, octaves=2)
        stripes = 0.5 + 0.5 * math.sin(u * math.pi * 5.0 + n * 3.0)
        a = (0.35 + 0.65 * stripes) * _smoothstep(0.0, 0.18, along) * (1.0 - _smoothstep(0.65, 1.0, along))
        return clamp01(0.45 + 0.55 * stripes), clamp01(a * 0.82)

    c_idx, c_alp = _paint_a5i3((64, 64), pillar_core_shader,  samples=3)
    p_idx, p_alp = _paint_a5i3((64, 64), pillar_brush_shader, samples=3)
    r_idx, r_alp = _paint_a5i3((32, 64), brush_ribbon_shader, samples=3)
    e_idx, e_alp = _paint_a5i3((32, 32), enso_brush_shader,   samples=3)
    t_idx, t_alp = _paint_a5i3((32, 64), turf_stroke_shader,  samples=3)
    s_idx, s_alp = _paint_a5i3((32, 32), impact_splat_shader, samples=3)
    m_idx, m_alp = _paint_a5i3((32, 32), brush_smoke_shader,  samples=3)
    w_idx, w_alp = _paint_a5i3((32, 32), shot_streak_shader,  samples=2)

    return {
        "pillar_core":    em.texture("fh_pil_cr",  64, 64, c_idx, c_alp, PAL_CORE_BLAZE),
        "pillar_orange":  em.texture("fh_pil_or",  64, 64, p_idx, p_alp, PAL_BRUSH_ORANGE),
        "pillar_scarlet": em.texture("fh_pil_sc",  64, 64, p_idx, p_alp, PAL_BRUSH_SCARLET),
        "ribbon_orange":  em.texture("fh_rib_or",  32, 64, r_idx, r_alp, PAL_BRUSH_ORANGE),
        "ribbon_scarlet": em.texture("fh_rib_sc",  32, 64, r_idx, r_alp, PAL_BRUSH_SCARLET),
        "enso_orange":    em.texture("fh_ens_or",  32, 32, e_idx, e_alp, PAL_BRUSH_ORANGE),
        "enso_scarlet":   em.texture("fh_ens_sc",  32, 32, e_idx, e_alp, PAL_BRUSH_SCARLET),
        "turf_stroke":    em.texture("fh_turf",    32, 64, t_idx, t_alp, PAL_BRUSH_ORANGE),
        "impact_splat":   em.texture("fh_splat",   32, 32, s_idx, s_alp, PAL_BRUSH_CORE),
        "impact_scarlet": em.texture("fh_splat_s", 32, 32, s_idx, s_alp, PAL_BRUSH_SCARLET),
        "brush_smoke":    em.texture("fh_smoke",   32, 32, m_idx, m_alp, PAL_SUMI_SMOKE),
        "shot_streak":    em.texture("fh_wind",    32, 32, w_idx, w_alp, PAL_SHOT_WIND),
        "_raw": {
            "pillar_core":    (64, 64, c_idx, c_alp, PAL_CORE_BLAZE),
            "pillar_orange":  (64, 64, p_idx, p_alp, PAL_BRUSH_ORANGE),
            "ribbon_orange":  (32, 64, r_idx, r_alp, PAL_BRUSH_ORANGE),
            "enso_orange":    (32, 32, e_idx, e_alp, PAL_BRUSH_ORANGE),
            "turf_stroke":    (32, 64, t_idx, t_alp, PAL_BRUSH_ORANGE),
            "impact_splat":   (32, 32, s_idx, s_alp, PAL_BRUSH_CORE),
            "brush_smoke":    (32, 32, m_idx, m_alp, PAL_SUMI_SMOKE),
        },
    }


def save_texture_previews(out_dir: Path):
    """Render composite preview PNGs (on dark & turf-green backgrounds) to inspect the brush-fire art."""
    from PIL import Image
    out_dir.mkdir(parents=True, exist_ok=True)
    tex = make_textures()["_raw"]
    for name, (w, h, idx, alp, pal) in tex.items():
        # Side-by-side: left on dark charcoal, right on sunlit stadium grass green!
        im = Image.new("RGB", (w * 2, h))
        px = im.load()
        bg_l = (20, 22, 28)
        bg_r = (66, 134, 58)
        for y in range(h):
            for x in range(w):
                k = y * w + x
                r, g, b = pal[idx[k]]
                a = alp[k] / 31.0
                px[x, y] = (
                    int(r * a + bg_l[0] * (1.0 - a)),
                    int(g * a + bg_l[1] * (1.0 - a)),
                    int(b * a + bg_l[2] * (1.0 - a)),
                )
                px[w + x, y] = (
                    int(r * a + bg_r[0] * (1.0 - a)),
                    int(g * a + bg_r[1] * (1.0 - a)),
                    int(b * a + bg_r[2] * (1.0 - a)),
                )
        im.resize((w * 4, h * 2), Image.NEAREST).save(out_dir / f"{name}.png")


# ---------------------------------------------------------------- 3D Sculpted Brush-Fire Geometry

def billboard_quad(hw, hh, rgb=(1.0, 1.0, 1.0)):
    return [[
        ((-hw, -hh, 0.0), (0.0, 1.0), rgb),
        (( hw, -hh, 0.0), (1.0, 1.0), rgb),
        (( hw,  hh, 0.0), (1.0, 0.0), rgb),
        ((-hw,  hh, 0.0), (0.0, 0.0), rgb),
    ]]


def ground_quad(hw, hd, y=0.25, rgb=(1.0, 1.0, 1.0)):
    return [[
        ((-hw, y, -hd), (0.0, 1.0), rgb),
        (( hw, y, -hd), (1.0, 1.0), rgb),
        (( hw, y,  hd), (1.0, 0.0), rgb),
        ((-hw, y,  hd), (0.0, 0.0), rgb),
    ]]


def turf_slash_strip(width=8.5, length=28.0, segs=8, arch_y=0.9, y_base=0.35):
    """Curved low-hugging ground strip along +Z (0..length) for the fiery calligraphy surge across the grass."""
    polys = []
    for i in range(segs):
        t0, t1 = i / segs, (i + 1) / segs
        z0, z1 = t0 * length, t1 * length
        # Slight upward lick & organic width swell near front
        y0 = y_base + arch_y * math.sin(math.pi * t0)
        y1 = y_base + arch_y * math.sin(math.pi * t1)
        w0 = width * (0.72 + 0.42 * math.sin(math.pi * t0))
        w1 = width * (0.72 + 0.42 * math.sin(math.pi * t1))
        # Subtle lateral brush wiggle
        x0 = 0.85 * math.sin(t0 * math.pi * 2.0)
        x1 = 0.85 * math.sin(t1 * math.pi * 2.0)
        rgb = (1.0, 1.0, 1.0)
        polys.append([
            ((x0 - w0 * 0.5, y0, z0), (0.0, 1.0 - t0), rgb),
            ((x0 + w0 * 0.5, y0, z0), (1.0, 1.0 - t0), rgb),
            ((x1 + w1 * 0.5, y1, z1), (1.0, 1.0 - t1), rgb),
            ((x1 - w1 * 0.5, y1, z1), (0.0, 1.0 - t1), rgb),
        ])
    return polys


def wavy_pillar_mesh(height=86.0, base_r=11.0, wave_amp=2.6, twist_turns=0.55,
                     segs_r=12, segs_h=10, u_repeats=2.0, phase=0.0):
    """Sculpted wavy vertical organic flame column (like Panel 2's undulating pillar silhouette!)."""
    rings = []
    for j in range(segs_h + 1):
        t = j / segs_h
        y = t * height
        # Wide grounded flare at bottom -> undulating organic bulges up the shaft -> tapered fiery crown!
        flare = 1.24 * math.exp(-t * 6.5)
        bulge = 1.0 + (wave_amp / max(base_r, 1.0)) * math.sin(t * math.pi * 3.4 + phase)
        taper = 1.0 - 0.58 * (t ** 2.3)
        rad = base_r * (flare + bulge * taper)
        # Organic horizontal S-sway of the pillar centerline (matches hand-drawn wavy pillar!)
        cx = 1.45 * math.sin(t * math.pi * 2.6 + phase) * (0.25 + 0.75 * t)
        cz = 1.10 * math.cos(t * math.pi * 2.1 + phase * 0.7) * (0.25 + 0.75 * t)
        twist = t * twist_turns * 2.0 * math.pi
        ring = []
        for i in range(segs_r + 1):
            ang = 2.0 * math.pi * (i / segs_r) + twist
            # Subtle radial lobes so silhouette is jagged & organic, never a sterile geometric cylinder!
            lobe = 1.0 + 0.13 * math.sin(ang * 3.0 - t * 5.0 + phase)
            x = cx + rad * lobe * math.cos(ang)
            z = cz + rad * lobe * math.sin(ang)
            ring.append((x, y, z, (i / segs_r) * u_repeats, 1.0 - t))
        rings.append(ring)

    polys = []
    for j in range(segs_h):
        r0, r1 = rings[j], rings[j + 1]
        # Hot bright base, slightly richer scarlet-tinted crown via vertex color
        t_mid = (j + 0.5) / segs_h
        c_g = 1.0 - 0.12 * t_mid
        rgb = (1.0, c_g, 0.94 - 0.14 * t_mid)
        for i in range(segs_r):
            p0, p1, p2, p3 = r0[i], r0[i + 1], r1[i + 1], r1[i]
            polys.append([
                (p0[:3], (p0[3], p0[4]), rgb),
                (p1[:3], (p1[3], p1[4]), rgb),
                (p2[:3], (p2[3], p2[4]), rgb),
                (p3[:3], (p3[3], p3[4]), rgb),
            ])
    return polys


def helical_brush_ribbon(height=84.0, radius=13.5, width=10.5, turns=1.15,
                         start_angle=0.0, segs=12, flare_out=0.22):
    """A sweeping 3D calligraphy brush-stroke ribbon spiraling upward around the outside of the pillar!
    Breaks the silhouette dramatically from every camera angle so the pillar reads as living 3D ink-brush fire."""
    polys = []
    prev = None
    for j in range(segs + 1):
        t = j / segs
        y = t * height
        ang = start_angle + t * turns * 2.0 * math.pi
        # Radius swells outward mid-climb and whips outward at the calligraphic tip!
        r = radius * (0.78 + 0.30 * math.sin(math.pi * t) + flare_out * (t ** 2.1))
        cx, cz = r * math.cos(ang), r * math.sin(ang)
        # Tangent-outward ribbon orientation so it's visible from all 360 deg (tilted 45 deg outward-up)
        nx, nz = math.cos(ang), math.sin(ang)
        tx, tz = -math.sin(ang), math.cos(ang)
        hw = width * 0.5 * (0.55 + 0.65 * math.sin(math.pi * min(1.0, t * 1.05)))
        # Inner edge sits closer to pillar core; outer edge flares outward & upward like a licking flame!
        p_in  = (cx - hw * (0.55 * nx + 0.55 * tx), y - hw * 0.35, cz - hw * (0.55 * nz + 0.55 * tz))
        p_out = (cx + hw * (0.65 * nx + 0.45 * tx), y + hw * 0.45, cz + hw * (0.65 * nz + 0.45 * tz))
        v_uv = 1.0 - t
        if prev is not None:
            rgb = (1.0, 1.0, 1.0)
            polys.append([
                (prev[0], (0.0, prev[2]), rgb),
                (prev[1], (1.0, prev[2]), rgb),
                (p_out,   (1.0, v_uv),    rgb),
                (p_in,    (0.0, v_uv),    rgb),
            ])
        prev = (p_in, p_out, v_uv)
    return polys


def curved_flame_tongue(height=9.5, width=4.8, curve_out=2.6, segs=7):
    """Curved upward-licking brush flame tongue (used around the burning sole & Shoot-Block impact wings!)."""
    polys = []
    prev = None
    for j in range(segs + 1):
        t = j / segs
        y = t * height
        z = curve_out * math.sin(t * math.pi * 0.85) + 0.8 * (t ** 2)
        hw = width * 0.5 * (0.65 + 0.45 * math.sin(math.pi * t)) * (1.0 - 0.55 * (t ** 1.8))
        p_l = (-hw, y, z)
        p_r = ( hw, y, z)
        v_uv = 1.0 - t
        if prev is not None:
            rgb = (1.0, 1.0, 1.0)
            polys.append([
                (prev[0], (0.0, prev[2]), rgb),
                (prev[1], (1.0, prev[2]), rgb),
                (p_r,     (1.0, v_uv),    rgb),
                (p_l,     (0.0, v_uv),    rgb),
            ])
        prev = (p_l, p_r, v_uv)
    return polys


def flame_collar_crown(radius=7.8, height=22.0, petals=7, width=7.2, flare=6.5, segs=5):
    """3D calyx/crown of outward-flaring rising calligraphic flame tongues at the base of the pillar!
    Eliminates any flat horizontal cylinder cut-off on the grass and creates a roaring volcanic base bloom."""
    polys = []
    for k in range(petals):
        ang = 2.0 * math.pi * k / petals
        ca, sa = math.cos(ang), math.sin(ang)
        tx, tz = -sa, ca
        prev = None
        for j in range(segs + 1):
            t = j / segs
            y = t * height
            # Curves dramatically outward & upward like erupting brush flames licking off the ground!
            r = radius + flare * (math.sin(t * math.pi * 0.72) + 0.35 * (t ** 1.6))
            hw = width * 0.5 * (0.70 + 0.45 * math.sin(t * math.pi)) * (1.0 - 0.60 * (t ** 1.7))
            cx, cz = r * ca, r * sa
            p_l = (cx - tx * hw, y, cz - tz * hw)
            p_r = (cx + tx * hw, y, cz + tz * hw)
            v_uv = 1.0 - t
            if prev is not None:
                rgb = (1.0, 1.0, 1.0)
                polys.append([
                    (prev[0], (0.0, prev[2]), rgb),
                    (prev[1], (1.0, prev[2]), rgb),
                    (p_r,     (1.0, v_uv),    rgb),
                    (p_l,     (0.0, v_uv),    rgb),
                ])
            prev = (p_l, p_r, v_uv)
    return polys


def ember_splatter_ring(count=7, radius=16.0, size=3.4, y_spread=24.0, seed=55):
    """Ring of tilted calligraphic fire-splatter quads spiraling upward around the pillar."""
    rng = random.Random(seed)
    polys = []
    for i in range(count):
        ang = 2.0 * math.pi * i / count + rng.uniform(-0.22, 0.22)
        r = radius * rng.uniform(0.82, 1.18)
        y = rng.uniform(2.0, y_spread)
        s = size * rng.uniform(0.75, 1.35)
        cx, cz = r * math.cos(ang), r * math.sin(ang)
        tx, tz = -math.sin(ang), math.cos(ang)
        rgb = (1.0, 1.0, 1.0)
        polys.append([
            ((cx - tx * s, y - s * 1.15, cz - tz * s), (0.0, 1.0), rgb),
            ((cx + tx * s, y - s * 1.15, cz + tz * s), (1.0, 1.0), rgb),
            ((cx + tx * s, y + s * 1.15, cz + tz * s), (1.0, 0.0), rgb),
            ((cx - tx * s, y + s * 1.15, cz - tz * s), (0.0, 0.0), rgb),
        ])
    return polys


def shot_speed_cone(length=22.0, r_front=2.4, r_back=6.8, segs=10):
    """Aerodynamic conical speed sheath trailing behind an incoming Shoot-Block shot (+Z tail)."""
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        u0, u1 = i / segs, (i + 1) / segs
        rgb = (1.0, 1.0, 1.0)
        polys.append([
            ((r_front * c0, r_front * s0, -1.5),   (u0, 0.0), rgb),
            ((r_front * c1, r_front * s1, -1.5),   (u1, 0.0), rgb),
            ((r_back  * c1, r_back  * s1, length), (u1, 1.0), rgb),
            ((r_back  * c0, r_back  * s0, length), (u0, 1.0), rgb),
        ])
    return polys


# ---------------------------------------------------------------- Build both NSBMD Effect Models

def _part(name, polygons, texture, poly_id=1, repeat=(False, False)):
    return {
        "name": name,
        "polygons": polygons,
        "texture": texture,
        "alpha": 31,
        "cull": "none",
        "polyId": poly_id,
        "repeat": repeat,
    }


def surge_tip(u, v):
    x = 2.0 * u - 1.0
    tail = clamp01(-x / 3.0)
    center = -0.58 * tail + 0.09 * math.sin(tail * math.tau)
    width = 0.93 - 0.81 * _smoothstep(0.0, 1.0, tail)
    distance = math.hypot(max(0.0, x), v - center) / width
    alpha = (1.0 - _smoothstep(0.90, 1.0, distance)) * (1.0 - _smoothstep(0.78, 1.0, tail))
    heat = 1.0 - _smoothstep(0.08, 0.94, distance)
    return heat, alpha


def build_effect_nsbmds():
    """Return (nsbmd_eff1_bytes, nsbmd_eff2_bytes, eff1_parts, eff2_parts)."""
    tex = make_textures()
    rim, alpha = _paint_a5i3((32, 32), stroke_head.shade)
    surge, surge_alpha = _paint_a5i3((64, 32), surge_tip)
    tip = billboard_quad(7.2, 3.6)[0]
    tip = [((x - 3.6, y, z), uv, rgb) for (x, y, z), uv, rgb in tip]

    # Effect 1: Foot ignition + explosive stomp shockwave/fangs + 3D ROARING TURF FLAME-CREST WAVE + aftermath smoke
    eff1_parts = [
        _part("sole_enso",    ground_quad(4.4, 4.4, y=0.0),                         "fh_ens_or", 1),
        _part("sole_lick0",   curved_flame_tongue(height=7.0, width=3.8, curve_out=2.2), "fh_rib_or", 2, repeat=(False, True)),
        _part("sole_lick1",   curved_flame_tongue(height=6.4, width=3.5, curve_out=2.0), "fh_rib_sc", 3, repeat=(False, True)),
        _part("sole_lick2",   curved_flame_tongue(height=6.8, width=3.7, curve_out=2.2), "fh_rib_or", 4, repeat=(False, True)),
        _part("sole_lick3",   curved_flame_tongue(height=6.0, width=3.3, curve_out=1.9), "fh_rib_sc", 5, repeat=(False, True)),
        _part("stomp_enso",   ground_quad(14.0, 14.0, y=0.35),                      "fh_ens_sc", 6),
        _part("stomp_flash",  billboard_quad(12.5, 12.5),                           "fh_splat",  7),
        _part("stomp_fang0",  curved_flame_tongue(height=18.5, width=9.0, curve_out=6.4), "fh_rib_or", 17, repeat=(False, True)),
        _part("stomp_fang1",  curved_flame_tongue(height=18.5, width=9.0, curve_out=6.4), "fh_rib_sc", 18, repeat=(False, True)),
        _part("turf_stk0",    turf_slash_strip(width=10.4, length=36.0, arch_y=1.3), "fh_turf",   8, repeat=(False, True)),
        _part("turf_stk1",    turf_slash_strip(width=13.2, length=36.0, arch_y=2.4, y_base=0.55), "fh_rib_sc", 9, repeat=(False, True)),
        _part("surge_head",   [tip], "fh_tip", 23),
        _part("surge_crest0", curved_flame_tongue(height=14.5, width=8.6, curve_out=4.6), "fh_rib_or", 19, repeat=(False, True)),
        _part("surge_crest1", curved_flame_tongue(height=16.5, width=9.2, curve_out=5.0), "fh_rib_sc", 20, repeat=(False, True)),
        _part("surge_crest2", curved_flame_tongue(height=18.0, width=9.8, curve_out=5.4), "fh_rib_or", 21, repeat=(False, True)),
        _part("surge_crest3", curved_flame_tongue(height=20.0, width=10.6, curve_out=5.8), "fh_rib_sc", 22, repeat=(False, True)),
        _part("scorch_ring",  ground_quad(10.8, 10.8, y=0.22),                      "fh_ens_sc", 10),
        _part("smoke0",       billboard_quad(6.4, 6.4),                             "fh_smoke",  11),
        _part("smoke1",       billboard_quad(5.8, 5.8),                             "fh_smoke",  12),
        _part("smoke2",       billboard_quad(7.0, 7.0),                             "fh_smoke",  13),
        _part("smoke3",       billboard_quad(5.6, 5.6),                             "fh_smoke",  14),
        _part("smoke4",       billboard_quad(6.2, 6.2),                             "fh_smoke",  15),
        _part("smoke5",       billboard_quad(5.4, 5.4),                             "fh_smoke",  16),
    ]
    eff1_tex = [
        tex["enso_orange"], tex["enso_scarlet"],
        tex["ribbon_orange"], tex["ribbon_scarlet"],
        tex["turf_stroke"], tex["impact_splat"], tex["brush_smoke"],
        em.texture("fh_tip", 64, 32, surge, surge_alpha, PAL_BRUSH_ORANGE),
    ]
    nsbmd1 = em.build("fh_eff01", eff1_parts, eff1_tex)

    # Effect 2: TRANSFORMATIVE Calligraphic Fire Pillar — incandescent furnace core + openwork calligraphic
    #           brush mantle + 4 heroic sweeping 3D brush-wave crests + 2 roaring base flame-collar crowns!
    eff2_parts = [
        _part("pil_core",    wavy_pillar_mesh(height=78.0, base_r=4.6, wave_amp=1.9, twist_turns=0.55, phase=0.0),
                             "fh_pil_cr", 21, repeat=(True, True)),
        _part("pil_outer",   wavy_pillar_mesh(height=82.0, base_r=6.8, wave_amp=2.6, twist_turns=-0.65, phase=1.7),
                             "fh_pil_or", 22, repeat=(True, True)),
        _part("pil_base",    ground_quad(16.0, 16.0, y=0.40),                      "fh_ens_or",  23),
        _part("pil_base2",   ground_quad(22.0, 22.0, y=0.28),                      "fh_ens_sc",  24),
        _part("pil_burst",   ground_quad(29.0, 29.0, y=0.48),                      "fh_splat",   39),
        _part("collar0",     flame_collar_crown(radius=6.8, height=22.0, petals=7, width=7.6, flare=6.4),
                             "fh_rib_or", 29, repeat=(False, True)),
        _part("collar1",     flame_collar_crown(radius=8.4, height=18.0, petals=6, width=8.2, flare=7.8),
                             "fh_rib_sc", 30, repeat=(False, True)),
        _part("rib0",        helical_brush_ribbon(height=80.0, radius=7.8, width=8.6, turns=1.05, start_angle=0.0, flare_out=0.36),
                             "fh_rib_or", 25, repeat=(False, True)),
        _part("rib1",        helical_brush_ribbon(height=78.0, radius=8.6, width=8.8, turns=-1.02, start_angle=1.57, flare_out=0.40),
                             "fh_rib_sc", 26, repeat=(False, True)),
        _part("rib2",        helical_brush_ribbon(height=82.0, radius=8.2, width=8.6, turns=1.10, start_angle=3.14, flare_out=0.38),
                             "fh_rib_or", 27, repeat=(False, True)),
        _part("rib3",        helical_brush_ribbon(height=76.0, radius=9.0, width=9.0, turns=-1.08, start_angle=4.71, flare_out=0.42),
                             "fh_rib_sc", 28, repeat=(False, True)),
        _part("splat_ring0", ember_splatter_ring(count=8, radius=11.8, size=3.0, y_spread=42.0, seed=11),
                             "fh_splat_s", 31),
        _part("splat_ring1", ember_splatter_ring(count=8, radius=13.8, size=2.8, y_spread=52.0, seed=29),
                             "fh_splat",   32),
        _part("sb_core",     billboard_quad(11.5, 11.5),                           "fh_splat",   33),
        _part("sb_ring",     billboard_quad(16.0, 16.0),                           "fh_ens_sc",  34),
        _part("sb_wingL",    curved_flame_tongue(height=23.0, width=10.0, curve_out=7.8, segs=8),
                             "fh_rib_or",  35, repeat=(False, True)),
        _part("sb_wingR",    curved_flame_tongue(height=23.0, width=10.0, curve_out=7.8, segs=8),
                             "fh_rib_sc",  36, repeat=(False, True)),
        _part("sb_wingU",    curved_flame_tongue(height=22.0, width=9.2, curve_out=6.6, segs=8),
                             "fh_rib_or",  37, repeat=(False, True)),
        _part("shot_head",   billboard_quad(3.7, 3.7), "fh_shot_tip", 39),
        _part("sb_shot",     shot_speed_cone(length=19.0, r_front=2.1, r_back=5.6),
                             "fh_wind",    38, repeat=(True, True)),
    ]
    eff2_tex = [
        tex["pillar_core"], tex["pillar_orange"], tex["pillar_scarlet"],
        tex["ribbon_orange"], tex["ribbon_scarlet"],
        tex["enso_orange"], tex["enso_scarlet"],
        tex["impact_splat"], tex["impact_scarlet"],
        tex["shot_streak"],
        em.texture("fh_shot_tip", 32, 32, rim, alpha, PAL_SHOT_WIND),
    ]
    nsbmd2 = em.build("fh_eff02", eff2_parts, eff2_tex)

    return nsbmd1, nsbmd2, [p["name"] for p in eff1_parts], [p["name"] for p in eff2_parts]


# ---------------------------------------------------------------- Authentic IE3 Sound Bank (.SEW)
# ZERO synthetic/AI audio! Every single cue uses unmodified raw Level-5 studio IMA-ADPCM waves
# extracted directly from official IE3 Fire & Stomp moves in sound.pkb:
#   - 3D_2330 (Volcano Cut):     fire ignition whoosh, volcanic pillar roar, shoot-block clash, sharp snap
#   - 3D_2350 (Super Shikofumi): heavy earth-shaking stomp slam & blast
#   - 3D_2600 (Jibashiri Kaen):  blazing ground-fire surge slash
#   - 3D_4270 (Grand Fire):      heavy knockback power boom

REAL_IE3_CUES = [
    # (cue_name, source_bank, wave_idx, velocity)
    ("stance_snap",   "3D_2330", 6, 127),   # 1: Crisp Level-5 martial movement snap (0.14s)
    ("sole_ignite",   "3D_2330", 1, 127),   # 2: Level-5 blazing fire ignition whoosh (0.55s)
    ("heavy_stomp",   "3D_2350", 5, 127),   # 3: Super Shikofumi thunderous stomp slam! (1.08s)
    ("turf_surge",    "3D_2600", 2, 127),   # 4: Jibashiri Kaen blazing turf fire slash! (0.32s)
    ("pillar_erupt",  "3D_2330", 4, 127),   # 5: Volcano Cut colossal flame pillar eruption roar! (1.78s)
    ("knock_boom",    "3D_4270", 10, 127),  # 6: Grand Fire bombastic knockback impact boom! (0.70s)
    ("ball_pickup",   "3D_2330", 5, 124),   # 7: Crisp IE3 ball pickup / dribble kick tap! (0.21s)
    ("sb_clash",      "3D_2330", 9, 127),   # 8: Volcano Cut explosive Shoot-Block fiery collision! (1.30s)
]


def _extract_raw_wave(archive, entries, bank_name, wave_idx):
    """Extract unmodified (wavi_64B, pcmd_bytes, dur_sec) straight from an official IE3 .SEW bank."""
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(sz)
    _, _, swd_off, swd_sz = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_sz]
    wpos = swd.find(b"wavi")
    wlen = struct.unpack_from("<I", swd, wpos + 12)[0]
    wbody = swd[wpos + 16:wpos + 16 + wlen]
    ppos = swd.find(b"pcmd")
    pcmd = swd[ppos + 16:]
    eoff = struct.unpack_from("<H", wbody, 2 * wave_idx)[0]
    we = bytearray(wbody[eoff:eoff + 64])
    sr, poff, lbeg, llen = struct.unpack_from("<4I", we, 0x20)
    raw_len = (lbeg + llen) * 4
    raw = pcmd[poff:poff + raw_len]
    dur = (1 + max(0, raw_len - 4) * 2) / max(1, sr)
    return we, raw, dur


def install_real_ie3_sound_bank(sound_dir: Path, bank: str, cue_specs=REAL_IE3_CUES, template_bank="3D_4420"):
    """Assemble a standalone DSE .SEW bank containing ONLY real unmodified Level-5 IE3 ADPCM samples."""
    import hissatsu_kit as kit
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

        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        split0 = bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48])
        split_tpl = bytearray(pbody_tpl[p0_tpl + 0x30 + 48:p0_tpl + 0x30 + 96])

        w_entries, new_splits, pcmd_buf, cue_meta = [], [split0], bytearray(), []
        for idx, (_name, src_bank, src_wave, vel) in enumerate(cue_specs):
            we, raw_pcm, dur = _extract_raw_wave(archive, entries, src_bank, src_wave)
            midi_key = 60 + idx * 2
            struct.pack_into("<H", we, 2, idx)
            struct.pack_into("<I", we, 0x24, len(pcmd_buf))
            w_entries.append(we)
            pcmd_buf += raw_pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)

            s = bytearray(split_tpl)
            s[1] = len(new_splits) - 1
            s[4] = s[5] = s[6] = s[7] = midi_key
            struct.pack_into("<H", s, 18, idx)
            s[22] = midi_key
            s[23] = (60 - midi_key) & 0xFF
            s[24] = 127
            s[26] = 0
            new_splits.append(s)
            cue_meta.append((midi_key, vel, dur))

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
        pbody += prog0_hdr
        for s in new_splits:
            pbody += s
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
        count = len(cue_meta) + 1
        cues_buf = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues_buf, 48, count)
        prefix = tpl_sed[track + 64:track + 79]
        for index, (note, velocity, dur) in enumerate(cue_meta, 1):
            struct.pack_into("<H", cues_buf, 64 + 2 * index, len(cues_buf))
            header = bytearray(tpl_sed[track:track + 64])
            # Play full real IE3 sample cleanly with zero premature cutoff!
            payload = kit.dse_cue_payload(prefix, note, velocity, dur, fade_sec=0.04)
            struct.pack_into("<I", header, 60, len(payload))
            cues_buf += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues_buf, 8, len(cues_buf))
        cues_bytes = bytes(cues_buf).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues_bytes), 16 + len(cues_bytes), len(waves)) + cues_bytes + waves
        if key in entries and len(data) <= entries[key][1]:
            off = entries[key][0]
            archive.seek(off)
            archive.write(data + b"\xff" * (entries[key][1] - len(data)))
        else:
            archive.seek(0, 2)
            off = (archive.tell() + 15) & ~15
            archive.seek(off)
            archive.write(data)
            pad = -len(data) % 16
            if pad:
                archive.write(b"\xff" * pad)
        entries[key] = (off, len(data), 0)

    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))
