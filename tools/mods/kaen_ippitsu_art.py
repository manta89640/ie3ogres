"""Brush-fire textures, effect meshes and sound bank for かえんいっぴつ."""

import math
import random
import struct
import zlib
from pathlib import Path

from hissatsu_kit import clamp01, cross, dot, scale3, sub3, unit
from nitro import effectmodel as em

# ---------------------------------------------------------------- Signature Calligraphic Palettes

PAL_BRUSH_ORANGE = [
    (152, 8, 14),     # 0: crisp bold crimson-scarlet ink border
    (208, 18, 14),    # 1: vivid outer scarlet border
    (242, 42, 12),    # 2: blazing scarlet-vermilion
    (255, 88, 12),    # 3: deep signature orange
    (255, 128, 16),   # 4: rich luminous orange interior
    (255, 174, 34),   # 5: bright fiery amber-orange
    (255, 218, 86),   # 6: scorching gold spine
    (255, 248, 186),  # 7: incandescent highlight spine
]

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

PAL_IMPACT_CORE = [
    (176, 14, 14),    # 0: bold scarlet edge
    (228, 34, 14),    # 1: scarlet-vermilion
    (255, 82, 16),    # 2: deep orange
    (255, 134, 24),   # 3: bright orange
    (255, 180, 48),   # 4: amber-orange
    (255, 218, 98),   # 5: solar gold
    (255, 242, 174),  # 6: pale hot gold
    (255, 254, 232),  # 7: white-hot flash
]

PAL_AIR_SPIN = [
    (174, 208, 236),
    (194, 222, 244),
    (212, 232, 248),
    (226, 240, 252),
    (238, 246, 255),
    (246, 251, 255),
    (252, 254, 255),
    (255, 255, 255),
]


# ---------------------------------------------------------------- Deterministic Brush Math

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


def _paint_a5i3(size, shader, samples=3, max_alpha=29):
    """Supersampled A5I3 texture baker (alpha capped <= 29 so DS Edge Marking never outlines VFX)."""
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
    if width <= 1e-5 or d > width * 1.45:
        return 0.0, 0.0
    b_freq = 2.6 + 1.4 * along
    bristle = (
        0.62 * math.sin(bristle_coord * b_freq * math.pi + seed * 1.7 + along * 1.6)
        + 0.24 * math.sin(bristle_coord * (b_freq * 1.8) * math.pi - seed * 2.1 + along * 2.8)
        + 0.14 * (fbm(bristle_coord * 1.2, along * 0.7, seed=seed + 41, freq_x=4, freq_y=4, octaves=2) * 2.0 - 1.0)
    )
    dryness = _smoothstep(dry_start, 0.98, along)
    edge_warp = width * (0.10 + 0.30 * dryness) * bristle
    nd = d / max(width + edge_warp, 1e-4)
    alpha = 1.0 - _smoothstep(0.78, 1.03, nd)
    if dryness > 0.04 and alpha > 0.0:
        groove = 0.5 + 0.5 * bristle
        cut = _smoothstep(0.22, 0.60, groove + (1.0 - dryness) * 0.60)
        alpha *= (1.0 - 0.78 * dryness) + 0.78 * dryness * cut
    if alpha <= 0.01:
        return 0.0, 0.0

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
    if a <= 0.005:
        return acc_h, acc_a
    if acc_a <= 0.005:
        return h, a
    new_a = clamp01(acc_a + a * (1.0 - acc_a * 0.65))
    w_new = a * (0.45 + 0.75 * h)
    w_old = acc_a * (0.45 + 0.75 * acc_h)
    new_h = clamp01((acc_h * w_old + h * w_new) / max(w_old + w_new, 1e-5) + 0.14 * min(acc_a, a) * max(acc_h, h))
    return new_h, new_a


# ---------------------------------------------------------------- Textures

def make_textures():
    """Bake all signature Kaen Ippitsu textures into DS A5I3 format."""

    # 1. tex_brush_ribbon (32x64, seamless V): Fire-Hashira sweeping ink-flame stroke (leg coil, vortex, kick arc)
    def brush_ribbon_shader(u, v):
        acc_h = acc_a = 0.0
        along = ((v + 1.0) * 0.5) % 1.0
        cx = 0.18 * math.sin(along * math.pi * 2.0 - 0.35)
        du = u - cx
        head = _smoothstep(0.0, 0.10, along)
        tail = (1.0 - along) ** 0.76
        w = 0.68 * head * (0.18 + 0.82 * tail)
        h, a = _brush_stroke_eval(abs(du), w, along, du / max(w, 1e-4), seed=131, dry_start=0.54)
        acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)
        if 0.18 <= along <= 0.68:
            fl_a = (along - 0.18) / 0.50
            fx = cx + 0.24 + 0.28 * math.sin(fl_a * math.pi * 0.85)
            fw = 0.24 * _smoothstep(0.0, 0.18, fl_a) * ((1.0 - fl_a) ** 0.85)
            fh, fa = _brush_stroke_eval(abs(u - fx), fw, fl_a, (u - fx) / max(fw, 1e-4), seed=149, dry_start=0.40)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, fh, fa)
        for sx, sy, sr in [(-0.56, 0.44, 0.095), (0.58, -0.26, 0.088)]:
            dd = math.hypot(u - sx, (((v - sy + 1.0) % 2.0) - 1.0) * 1.30)
            if dd < sr * 1.3:
                da = 1.0 - _smoothstep(sr * 0.55, sr * 1.08, dd)
                dh = 0.16 + 0.78 * clamp01(1.0 - dd / sr)
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, dh, da)
        return clamp01(acc_h), clamp01(acc_a)

    # Keep the long stroke continuous across the scrolling shot segments.
    def ippitsu_stroke_shader(u, v):
        along = ((v + 1.0) * 0.5) % 1.0
        wave = 0.045 * math.sin(along * math.pi * 2.0) + 0.02 * math.cos(along * math.pi * 4.0 + 0.8)
        du = u - wave
        bristle = (
            0.55 * math.sin(u * 4.0 * math.pi + along * 2.0 * math.pi)
            + 0.30 * math.sin(u * 7.0 * math.pi - along * 4.0 * math.pi)
            + 0.15 * (fbm(u * 1.4, v, seed=71, freq_x=4, freq_y=4, octaves=2) * 2.0 - 1.0)
        )
        half_w = 0.78 + 0.045 * math.sin(along * math.pi * 2.0 + 1.2) + 0.035 * bristle
        nd = abs(du) / max(half_w, 0.1)
        alpha = 1.0 - _smoothstep(0.84, 1.02, nd)
        if alpha <= 0.01:
            return 0.0, 0.0
        core = clamp01(1.0 - nd)
        if core < 0.26:
            heat = 0.02 + 0.24 * (core / 0.26)
        else:
            t_in = (core - 0.26) / 0.74
            heat = 0.43 + 0.37 * t_in
        vein = math.exp(-((du - 0.08 * math.sin(along * math.pi * 2.0)) / 0.19) ** 2)
        heat += 0.18 * vein * (0.74 + 0.26 * math.sin(along * math.pi * 4.0))
        heat += 0.05 * bristle * (1.0 - core * 0.5)
        gap = abs(du - 0.63 - 0.028 * math.sin(math.tau * along))
        alpha *= 1.0 - 0.94 * (1.0 - _smoothstep(0.02, 0.06, gap)) * math.sin(math.pi * along) ** 2
        return clamp01(heat), clamp01(alpha)

    # 3. tex_ippitsu_tail (32x64): Clean calligraphic kasure dry-brush entry tail!
    def ippitsu_tail_shader(u, v):
        along = clamp01((v + 1.0) * 0.5)
        cx = 0.04 * math.sin(along * math.pi * 1.5)
        du = u - cx
        w = 0.78 * (_smoothstep(0.0, 0.82, along) ** 0.70)
        if w <= 0.02:
            return 0.0, 0.0
        h, a = _brush_stroke_eval(abs(du), w, 1.0 - along, du / max(w, 1e-4), seed=97, dry_start=0.28)
        return clamp01(h * 0.90), clamp01(a)

    # 4. tex_enso_brush (32x32): Open Japanese calligraphic Enso brush circle!
    def enso_brush_shader(u, v):
        r = math.hypot(u, v)
        if r < 0.08 or r > 0.98:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        prog = ((ang + 0.35) % (2.0 * math.pi)) / (2.0 * math.pi)
        acc_h = acc_a = 0.0
        if 0.01 <= prog <= 0.94:
            along = (prog - 0.01) / 0.93
            r0 = 0.62 + 0.055 * math.sin(prog * math.pi * 4.0 + 0.5) - 0.04 * along
            dr = r - r0
            w = 0.21 * _smoothstep(0.0, 0.09, along) * (0.38 + 0.62 * (1.0 - along) ** 0.58)
            h, a = _brush_stroke_eval(abs(dr), w, along, dr / max(w, 1e-4), seed=173, dry_start=0.50)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)
        prog2 = ((ang + 2.6) % (2.0 * math.pi)) / (2.0 * math.pi)
        if 0.05 <= prog2 <= 0.62:
            along2 = (prog2 - 0.05) / 0.57
            r2 = 0.42 + 0.04 * math.cos(prog2 * math.pi * 5.0)
            dr2 = r - r2
            w2 = 0.11 * _smoothstep(0.0, 0.15, along2) * ((1.0 - along2) ** 0.75)
            h2, a2 = _brush_stroke_eval(abs(dr2), w2, along2, dr2 / max(w2, 1e-4), seed=191, dry_start=0.35)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, h2, a2)
        for sx, sy, sr in [(0.78, -0.34, 0.07), (0.85, -0.14, 0.05), (-0.74, 0.52, 0.06), (-0.52, -0.74, 0.055)]:
            dd = math.hypot(u - sx, v - sy)
            if dd < sr * 1.3:
                da = 1.0 - _smoothstep(sr * 0.55, sr * 1.15, dd)
                dh = 0.16 + 0.72 * clamp01(1.0 - dd / sr)
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, dh, da)
        return clamp01(acc_h), clamp01(acc_a)

    # 5. tex_air_swirl (32x64, seamless V): Crisp spinning wind/air streaks around body & orbiting ball!
    def air_swirl_shader(u, v):
        along = ((v + 1.0) * 0.5) % 1.0
        acc_h = acc_a = 0.0
        for uc, v_off, bw, amp, ph in ((-0.26, 0.0, 0.24, 0.12, 0.4), (0.30, 0.48, 0.18, 0.10, 2.7)):
            la = (along + v_off) % 1.0
            cx = uc + amp * math.sin(la * math.pi * 2.0 + ph)
            du = abs(u - cx)
            env = _smoothstep(0.0, 0.18, la) * (1.0 - _smoothstep(0.62, 1.0, la))
            w = bw * (0.25 + 0.75 * env)
            if du < w:
                core = 1.0 - du / w
                a = (core ** 0.75) * env * 0.90
                h = 0.35 + 0.65 * core
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)
        return clamp01(acc_h), clamp01(acc_a)

    # 6. tex_impact_rays (64x64): Panel 3 sharp jagged calligraphic impact starburst rays!
    RAY_SPECS = [
        (0.08, 0.14, 0.98,  0.10, 0.14, 271),
        (0.62, 0.18, 0.80, -0.08, 0.10, 283),
        (1.18, 0.14, 0.96,  0.12, 0.15, 293),
        (1.76, 0.18, 0.84, -0.10, 0.10, 307),
        (2.38, 0.14, 0.98,  0.10, 0.14, 317),
        (2.96, 0.18, 0.78, -0.08, 0.10, 331),
        (3.56, 0.14, 0.96,  0.12, 0.14, 347),
        (4.18, 0.18, 0.84, -0.10, 0.10, 359),
        (4.82, 0.14, 0.95,  0.10, 0.14, 373),
        (5.48, 0.18, 0.82, -0.08, 0.10, 389),
    ]
    RAY_DROPS = [
        (0.74, 0.46, 0.070), (-0.78, 0.34, 0.064), (0.44, -0.78, 0.068),
        (-0.56, -0.66, 0.062), (0.84, -0.18, 0.058), (-0.22, 0.84, 0.060),
    ]

    def impact_rays_shader(u, v):
        r = math.hypot(u, v)
        if r > 0.98:
            return 0.0, 0.0
        acc_h = acc_a = 0.0
        if r < 0.34:
            n = fbm(u * 2.2, v * 2.2, seed=263, freq_x=5, freq_y=5, octaves=2)
            rr = r / (0.26 + 0.06 * (n - 0.5))
            ca = 1.0 - _smoothstep(0.66, 1.02, rr)
            ch = 0.24 + 0.76 * (clamp01(1.0 - rr) ** 0.70)
            acc_h, acc_a = _merge_strokes(acc_h, acc_a, ch, ca)
        ang = math.atan2(v, u) % (2.0 * math.pi)
        for ra, r0, r1, curl, bw, seed in RAY_SPECS:
            if r0 <= r <= r1:
                along = clamp01((r - r0) / (r1 - r0))
                target_ang = (ra + curl * (along ** 1.3)) % (2.0 * math.pi)
                da = ((ang - target_ang + math.pi) % (2.0 * math.pi)) - math.pi
                perp = abs(da) * r
                w = bw * (0.45 + 0.55 * _smoothstep(0.0, 0.10, along)) * ((1.0 - along) ** 0.84)
                if perp < w * 1.45:
                    h, a = _brush_stroke_eval(perp, max(w, 0.013), along, (da * r) / max(w, 1e-4),
                                              seed=seed, dry_start=0.45)
                    acc_h, acc_a = _merge_strokes(acc_h, acc_a, h, a)
        for bx, by, br in RAY_DROPS:
            dd = math.hypot(u - bx, v - by)
            if dd < br * 1.35:
                da = 1.0 - _smoothstep(br * 0.55, br * 1.08, dd)
                dh = 0.16 + 0.78 * clamp01(1.0 - dd / br)
                acc_h, acc_a = _merge_strokes(acc_h, acc_a, dh, da)
        return clamp01(acc_h), clamp01(acc_a)

    # 7. tex_ball_halo (32x32): Tight blazing crimson-orange halo hugging the speeding ball tip
    def ball_halo_shader(u, v):
        r = math.hypot(u, v)
        if r > 0.96:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        lobe = 0.78 + 0.08 * math.sin(ang * 4.0 + 0.5) + 0.05 * math.cos(ang * 7.0)
        nd = r / lobe
        if nd > 1.02:
            return 0.0, 0.0
        a = (1.0 - _smoothstep(0.50, 1.02, nd)) * 0.88
        h = clamp01(0.14 + 0.86 * ((1.0 - clamp01(nd)) ** 0.82))
        return h, a

    def spin_flame(u, v):
        t = (v + 1.0) * 0.5
        center = -0.27 + 0.09 * math.sin(9.0 * t) + 0.48 * t ** 3
        width = 0.66 * _smoothstep(0.0, 0.14, t) ** 0.5 * (1.0 - t) ** 0.75

        def stroke(offset, radius, progress, seed):
            return _brush_stroke_eval(abs(offset), radius, progress, offset / max(radius, 1e-5),
                                      seed=seed, dry_start=0.41)

        heat, alpha = stroke(u - center, width, t, 131)
        for start, end, height, thickness, seed in (
            (0.10, 0.48, 0.88, 0.32, 149),
            (0.32, 0.81, 0.64, 0.24, 163),
            (0.50, 0.95, -0.41, 0.14, 179),
        ):
            p = (t - start) / (end - start)
            if 0.0 < p < 1.0:
                tip = center + height * math.sin(p * 2.1)
                h, a = stroke(u - tip, thickness * (1.0 - p), p, seed)
                heat, alpha = _merge_strokes(heat, alpha, h, a)
        return heat, alpha

    def ember(u, v):
        t = (v + 1.0) * 0.5
        width = 0.92 * min(t / 0.24, (1.0 - t) / 0.76)
        offset = (u - 0.28 * t * t) / max(width, 1e-5)
        return _brush_stroke_eval(abs(offset), 1.0, t, offset, seed=137, dry_start=0.38)

    flame_idx, flame_alp = _paint_a5i3((32, 64), spin_flame)
    ember_idx, ember_alp = _paint_a5i3((16, 32), ember)
    r_idx, r_alp = _paint_a5i3((32, 64), brush_ribbon_shader, samples=3)
    s_idx, s_alp = _paint_a5i3((32, 64), ippitsu_stroke_shader, samples=3)
    t_idx, t_alp = _paint_a5i3((32, 64), ippitsu_tail_shader, samples=3)
    e_idx, e_alp = _paint_a5i3((32, 32), enso_brush_shader, samples=3)
    w_idx, w_alp = _paint_a5i3((32, 64), air_swirl_shader, samples=3)
    i_idx, i_alp = _paint_a5i3((64, 64), impact_rays_shader, samples=3)
    b_idx, b_alp = _paint_a5i3((32, 32), ball_halo_shader, samples=3)

    return {
        "spin_flame":   em.texture("ki_flame",   32, 64, flame_idx, flame_alp, PAL_BRUSH_ORANGE),
        "ember":        em.texture("ki_ember",   16, 32, ember_idx, ember_alp, PAL_BRUSH_ORANGE),
        "rib_orange":   em.texture("ki_rib_or",  32, 64, r_idx, r_alp, PAL_BRUSH_ORANGE),
        "rib_scarlet":  em.texture("ki_rib_sc",  32, 64, r_idx, r_alp, PAL_BRUSH_SCARLET),
        "ippitsu_stroke":  em.texture("ki_ip_red",  32, 64, s_idx, s_alp, PAL_BRUSH_ORANGE),
        "ippitsu_tail": em.texture("ki_ip_tail", 32, 64, t_idx, t_alp, PAL_BRUSH_ORANGE),
        "enso_orange":  em.texture("ki_ens_or",  32, 32, e_idx, e_alp, PAL_BRUSH_ORANGE),
        "enso_scarlet": em.texture("ki_ens_sc",  32, 32, e_idx, e_alp, PAL_BRUSH_SCARLET),
        "air_swirl":    em.texture("ki_air",     32, 64, w_idx, w_alp, PAL_AIR_SPIN),
        "impact_rays":  em.texture("ki_imp_r",   64, 64, i_idx, i_alp, PAL_IMPACT_CORE),
        "impact_sc":    em.texture("ki_imp_s",   64, 64, i_idx, i_alp, PAL_BRUSH_SCARLET),
        "ball_halo":    em.texture("ki_halo",    32, 32, b_idx, b_alp, PAL_BRUSH_ORANGE),
    }


# ---------------------------------------------------------------- 3D Sculpted Geometry Builders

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


def straight_brush_strip(width=9.6, length=1.0, segs=4):
    """Single clean camera-facing brushstroke strip along local +Y (0..length), scaled dynamically
    using kit.ribbon(impact_pos, ball_pos, eye) so the red inkstroke erupts INSTANTLY off the boot!"""
    polys = []
    hw = width * 0.5
    for i in range(segs):
        t0, t1 = i / segs, (i + 1) / segs
        # Slight brush-entry taper at origin (t=0) -> thick full-width body straight into the ball (t=1)
        w0 = hw * (0.42 + 0.58 * (t0 ** 0.5))
        w1 = hw * (0.42 + 0.58 * (t1 ** 0.5))
        rgb = (1.0, 1.0, 1.0)
        polys.append([
            ((-w0, t0 * length, 0.0), (0.0, 1.0 - t0 * 2.0), rgb),
            (( w0, t0 * length, 0.0), (1.0, 1.0 - t0 * 2.0), rgb),
            (( w1, t1 * length, 0.0), (1.0, 1.0 - t1 * 2.0), rgb),
            ((-w1, t1 * length, 0.0), (0.0, 1.0 - t1 * 2.0), rgb),
        ])
    return polys


def spin_ribbon(r_start, r_end, y_start, rise, width, turns, angle, segments=18):
    edges = []
    for i in range(segments + 1):
        t = i / segments
        theta = angle + math.tau * turns * t
        radius = r_start + (r_end - r_start) * t
        sweep = t + 0.32 * math.sin(math.tau * t) / math.tau
        y = y_start + rise * sweep
        edge = []
        for u in (0, 1):
            offset = (u - 0.5) * width
            r = radius + (0.27 + 0.46 * math.sin(math.pi * t)) * offset
            pos = (r * math.cos(theta), y + offset, r * math.sin(theta))
            edge.append((pos, (u, 1.0 - t), (1.0, 1.0, 1.0)))
        edges.append(edge)
    return [a + b[::-1] for a, b in zip(edges, edges[1:])]


def spinning_embers(seed):
    rng = random.Random(seed)
    sparks = []
    for i, size in enumerate((1.0, 0.42, 0.68, 0.32, 0.84, 0.48)):
        angle = (i + rng.uniform(-0.24, 0.24)) * math.tau / 6.0
        radius = rng.uniform(9.5, 14.5)
        height = rng.uniform(0.0, 5.5)
        length = size * rng.uniform(2.8, 5.0)
        sparks.extend(spin_ribbon(radius, radius - 0.5, height, -0.32 * length,
                                  size * 1.55, length / (math.tau * radius), angle, segments=2))
    return sparks


def horizontal_vortex_ribbon(radius=10.5, y_start=1.0, y_rise=7.2, width=4.8, turns=1.35, start_ang=0.0, segs=16):
    polys = []
    prev = None
    for j in range(segs + 1):
        t = j / segs
        ang = start_ang + t * turns * 2.0 * math.pi
        r = radius * (0.85 + 0.28 * math.sin(math.pi * t))
        y = y_start + y_rise * t
        cx, cz = r * math.cos(ang), r * math.sin(ang)
        nx, nz = math.cos(ang), math.sin(ang)
        hw = width * 0.5 * (0.55 + 0.55 * math.sin(math.pi * t))
        p_lo = (cx - nx * hw * 0.35, y - hw * 0.78, cz - nz * hw * 0.35)
        p_hi = (cx + nx * hw * 0.45, y + hw * 0.78, cz + nz * hw * 0.45)
        v_uv = 1.0 - t * 1.5
        if prev is not None:
            rgb = (1.0, 1.0, 1.0)
            polys.append([
                (prev[0], (0.0, prev[2]), rgb),
                (prev[1], (1.0, prev[2]), rgb),
                (p_hi,    (1.0, v_uv),    rgb),
                (p_lo,    (0.0, v_uv),    rgb),
            ])
        prev = (p_lo, p_hi, v_uv)
    return polys


def shot_speed_cone(length=26.0, r_front=2.5, r_back=7.6, segs=10):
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


def ember_splatter_ring(count=8, radius=13.0, size=2.4, y_spread=20.0, seed=55):
    rng = random.Random(seed)
    polys = []
    for i in range(count):
        ang = 2.0 * math.pi * i / count + rng.uniform(-0.20, 0.20)
        r = radius * rng.uniform(0.84, 1.16)
        y = rng.uniform(2.0, y_spread)
        s = size * rng.uniform(0.75, 1.30)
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


def camera_facing_ribbon_slice(curve_fn, u0, u1, width_fn, eye_ref, segs=5, v_scale=1.0):
    """Build ONE PURE, SEAM-FREE, camera-facing sculpted calligraphic brushstroke slice along
    `curve_fn(u)` for u in [u0, u1] (ZERO criss-crossing X-plane seam!)."""
    p_start = curve_fn(u0)
    p_end = curve_fn(u1)
    chord = unit(sub3(p_end, p_start))
    to_eye_0 = unit(sub3(eye_ref, p_start))
    side_x = unit(cross(to_eye_0, chord))
    if abs(dot(side_x, side_x) - 1.0) > 0.1:
        side_x = unit(cross([0.0, 1.0, 0.0], chord))
    up_y = cross(chord, side_x)

    def to_local(pt):
        d = sub3(pt, p_start)
        return (dot(d, side_x), dot(d, up_y), dot(d, chord))

    polys = []
    prev = None
    for j in range(segs + 1):
        frac = j / segs
        u = u0 + (u1 - u0) * frac
        p = curve_fn(u)
        eps = 0.003
        tang = unit(sub3(curve_fn(min(1.0, u + eps)), curve_fn(max(0.0, u - eps))))
        to_eye = unit(sub3(eye_ref, p))
        across = unit(cross(to_eye, tang))
        if abs(dot(across, across) - 1.0) > 0.1:
            across = side_x
        hw = width_fn(u) * 0.5
        pl = to_local([p[k] - across[k] * hw for k in range(3)])
        pr = to_local([p[k] + across[k] * hw for k in range(3)])
        v_uv = (1.0 - frac) * v_scale
        if prev is not None:
            rgb = (1.0, 1.0, 1.0)
            polys.append([
                (prev[0], (0.0, prev[2]), rgb),
                (prev[1], (1.0, prev[2]), rgb),
                (pr,      (1.0, v_uv),    rgb),
                (pl,      (0.0, v_uv),    rgb),
            ])
        prev = (pl, pr, v_uv)
    return polys, p_start, side_x, up_y, chord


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


def build_effect_nsbmds(
    boot_arc_fn, boot_arc_eye, n_boot_slices,
    goal_arc_fn, goal_width_fn, goal_arc_eye_fn, n_goal_slices,
):
    tex = make_textures()

    eff1_parts = [
        _part("leg_coil0", spin_ribbon(1.85, 3.25, 0.0, 8.8, 5.9, 1.32, 0.0, 24), "ki_flame", 1),
        _part("leg_coil1", spin_ribbon(2.05, 3.5, 0.4, 7.2, 4.6, 1.08, math.pi, 20), "ki_flame", 2),
        _part("leg_wisp", spin_ribbon(3.4, 4.9, 0.4, 6.8, 2.7, 0.93, 0.7), "ki_air", 15),
        _part("pivot_enso0", ground_quad(12.8, 12.8, y=0.35), "ki_ens_or", 3),
        _part("pivot_enso1", ground_quad(16.8, 16.8, y=0.22), "ki_ens_sc", 4),
        _part("vortex_fl0", spin_ribbon(6.4, 15.0, 2.2, 11.2, 7.6, 0.67, 0.0, 24), "ki_flame", 5),
        _part("vortex_fl1", spin_ribbon(8.2, 14.6, 4.2, 11.6, 6.5, 0.54, math.pi, 22), "ki_flame", 6),
        _part("air_swirl0", spin_ribbon(10.4, 14.2, 5.0, 9.0, 3.0, 0.80, 0.6), "ki_air", 7),
        _part("outer_flick", spin_ribbon(11.6, 15.6, 6.0, 9.4, 4.1, 0.32, 2.8), "ki_flame", 8),
        _part("ball_air",    horizontal_vortex_ribbon(radius=3.6, y_start=-2.4, y_rise=4.8, width=2.4, turns=1.5, start_ang=0.0, segs=12),
                             "ki_air",    10, repeat=(False, True)),
        _part("ball_flame",  billboard_quad(4.8, 4.8), "ki_ens_or", 11),
        _part("chain_cone",  shot_speed_cone(length=26.0, r_front=2.5, r_back=7.6), "ki_air", 12, repeat=(True, True)),
        _part("chain_flame", shot_speed_cone(length=22.0, r_front=2.1, r_back=6.0), "ki_rib_sc", 13, repeat=(True, True)),
    ]
    for i in range(3):
        eff1_parts.append(_part(f"embers{i}", spinning_embers(41 + i), "ki_ember", 16 + i))
    eff1_tex = [
        tex["spin_flame"], tex["ember"], tex["rib_scarlet"],
        tex["enso_orange"], tex["enso_scarlet"], tex["air_swirl"],
    ]
    nsbmd1 = em.build("ki_eff01", eff1_parts, eff1_tex)

    eff2_parts = [
        _part("impact_rays",  billboard_quad(14.5, 14.5), "ki_imp_r",  20),
        _part("impact_core",  billboard_quad(9.0,  9.0),  "ki_imp_s",  21),
        _part("impact_enso",  billboard_quad(15.5, 15.5), "ki_ens_sc", 22),
        _part("impact_splat", ember_splatter_ring(count=8, radius=10.5, size=2.2, y_spread=13.0, seed=83), "ki_imp_s", 23),
        _part("ball_head",    billboard_quad(6.6,  6.6),  "ki_halo",   24),
    ]

    # Mid-air kick arc slices built directly from the REAL 3D boot sweep path!
    boot_slices = []
    for i in range(n_boot_slices):
        u0 = max(0.0, i / n_boot_slices - (0.02 if i > 0 else 0.0))
        u1 = min(1.0, (i + 1) / n_boot_slices + (0.015 if i < n_boot_slices - 1 else 0.0))
        polys, origin, sx, sy, sz = camera_facing_ribbon_slice(
            boot_arc_fn, u0, u1,
            lambda u: 9.4 * (0.40 + 0.60 * math.sin(math.pi * (u ** 0.85))),
            eye_ref=boot_arc_eye, segs=4, v_scale=1.0,
        )
        eff2_parts.append(
            _part(f"karc_seg{i}", polys, "ki_rib_or" if i % 2 == 0 else "ki_rib_sc", 25 + i, repeat=(False, True))
        )
        boot_slices.append({
            "name": f"karc_seg{i}",
            "u0": i / n_boot_slices,
            "u1": (i + 1) / n_boot_slices,
            "origin": origin,
            "basis": list(sx) + list(sy) + list(sz),
        })

    # Trace the instep with a narrow air streak.
    n_wind_slices = 3
    wind_slices = []
    for i in range(n_wind_slices):
        u0 = max(0.0, i / n_wind_slices - (0.03 if i > 0 else 0.0))
        u1 = min(1.0, (i + 1) / n_wind_slices + (0.02 if i < n_wind_slices - 1 else 0.0))
        polys, origin, sx, sy, sz = camera_facing_ribbon_slice(
            boot_arc_fn, u0, u1,
            lambda u: 10.5 * (0.45 + 0.55 * math.sin(math.pi * (u ** 0.80))),
            eye_ref=boot_arc_eye, segs=5, v_scale=1.0,
        )
        eff2_parts.append(
            _part(f"kwnd_seg{i}", polys, "ki_air", 50 + i, repeat=(False, True))
        )
        wind_slices.append({
            "name": f"kwnd_seg{i}",
            "u0": i / n_wind_slices,
            "u1": (i + 1) / n_wind_slices,
            "origin": origin,
            "basis": list(sx) + list(sy) + list(sz),
        })

    # The first slice carries the dry brush tail at the boot.
    goal_slices = []
    for i in range(n_goal_slices):
        u0 = max(0.0, i / n_goal_slices - (0.010 if i > 0 else 0.0))
        u1 = min(1.0, (i + 1) / n_goal_slices + (0.010 if i < n_goal_slices - 1 else 0.0))
        u_mid = 0.5 * (u0 + u1)
        is_tail = (i == 0)
        eye_ref = goal_arc_eye_fn(u_mid) if callable(goal_arc_eye_fn) else goal_arc_eye_fn
        polys, origin, sx, sy, sz = camera_facing_ribbon_slice(
            goal_arc_fn, u0, u1, goal_width_fn,
            eye_ref=eye_ref, segs=5, v_scale=1.0,
        )
        eff2_parts.append(
            _part(
                f"arc_seg{i}",
                polys,
                "ki_ip_tail" if is_tail else "ki_ip_red",
                32 + i,
                repeat=(False, not is_tail),
            )
        )
        goal_slices.append({
            "name": f"arc_seg{i}",
            "u0": i / n_goal_slices,
            "u1": (i + 1) / n_goal_slices,
            "origin": origin,
            "basis": list(sx) + list(sy) + list(sz),
        })

    eff2_tex = [
        tex["rib_orange"], tex["rib_scarlet"],
        tex["ippitsu_stroke"], tex["ippitsu_tail"],
        tex["enso_scarlet"], tex["impact_rays"], tex["impact_sc"],
        tex["ball_halo"], tex["air_swirl"],
    ]
    nsbmd2 = em.build("ki_eff02", eff2_parts, eff2_tex)
    return nsbmd1, nsbmd2, [p["name"] for p in eff1_parts], [p["name"] for p in eff2_parts], boot_slices, wind_slices, goal_slices


# ---------------------------------------------------------------- Authentic IE3 Sound Bank (.SEW)

REAL_IE3_CUES = [
    ("stance_snap",  "3D_2330", 6,  127),  # 1: Crisp Level-5 athletic snap (0.14s)
    ("spin_ignite",  "3D_2330", 1,  127),  # 2: Blazing fire ignition whoosh on kicking leg (0.55s)
    ("vortex_spin",  "3D_014",  53, 127),  # 3: Fire Tornado iconic spinning fire-vortex roar! (1.19s)
    ("leap_whoosh",  "3D_4020", 1,  127),  # 4: Hellfire explosive upward leap whoosh! (0.64s)
    ("leg_arc",      "3D_4220", 5,  127),  # 5: Bakunetsu Screw blazing aerial whip sweep! (0.65s)
    ("kick_smash",   "3D_014",  56, 127),  # 6: Fire Tornado thunderous flaming kick impact! (0.93s)
    ("impact_boom",  "3D_4270", 10, 127),  # 7: Grand Fire heavy impact shockwave boom! (0.70s)
    ("shot_roar",    "3D_4020", 6,  127),  # 8: Hellfire searing curved-arc shot roar! (1.26s)
    ("chain_in",     "3D_4020", 4,  127),  # 9: High-speed Shoot Chain incoming whistle! (0.31s)
]


def _extract_raw_wave(archive, entries, bank_name, wave_idx):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(sz)
    _, _, swd_off, swd_sz = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_sz]
    wpos = swd.find(b"wavi")
    wlen = struct.unpack_from("<I", swd, wpos + 12)[0]
    wbody = swd[wpos + 16:wpos + 16 + wlen]
    pcmd = swd[swd.find(b"pcmd") + 16:]
    eoff = struct.unpack_from("<H", wbody, 2 * wave_idx)[0]
    we = bytearray(wbody[eoff:eoff + 64])
    sr, poff, lbeg, llen = struct.unpack_from("<4I", we, 0x20)
    raw_len = (lbeg + llen) * 4
    raw = pcmd[poff:poff + raw_len]
    dur = (1 + max(0, raw_len - 4) * 2) / max(1, sr)
    return we, raw, dur


def install_real_ie3_sound_bank(sound_dir: Path, bank: str, cue_specs=REAL_IE3_CUES, template_bank="3D_4420"):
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
