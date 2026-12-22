"""Textures for ロイヤルクレスト (Royal Crest): high-contrast radiant white-gold heraldry, wings, halo, and light streams."""

import math

from hissatsu_kit import clamp01

GOLD = [
    (190, 96, 12),
    (234, 142, 22),
    (252, 182, 44),
    (255, 208, 82),
    (255, 228, 128),
    (255, 244, 182),
    (255, 252, 228),
    (255, 255, 255),
]
LIGHT_BEAM = [
    (228, 132, 16),
    (252, 178, 34),
    (255, 208, 66),
    (255, 230, 118),
    (255, 245, 174),
    (255, 252, 220),
    (255, 255, 242),
    (255, 255, 255),
]
EARTH = [
    (92, 68, 44),
    (128, 98, 66),
    (160, 128, 92),
    (188, 158, 120),
    (212, 186, 150),
    (230, 210, 180),
    (244, 230, 208),
    (254, 248, 236),
]


def paint(size, shader, samples=3):
    """shader(u, v) -> (heat 0..1, alpha 0..1) with u, v in -1..1 (v up); supersampled per texel."""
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
            # Cap texel alpha at 29 (never 31) so DS hardware Edge Marking never puts black outlines on VFX!
            alphas.append(max(0, min(29, round(clamp01(alpha) * 29))))
    return indices, alphas


def glow(u, v):
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    core = clamp01(1.0 - r / 0.50) ** 1.5
    return 0.35 + 0.65 * core, clamp01((1.0 - r) ** 1.65 * 0.96)


def rays(u, v):
    r = math.hypot(u, v)
    angle = math.atan2(v, u)
    count = 16
    pos = (angle / (2 * math.pi) * count) % 1.0
    index = int((angle / (2 * math.pi) * count) % count)
    length = 1.0 if index % 2 == 0 else 0.74
    half_w = (0.30 if index % 2 == 0 else 0.19) * (1.0 - 0.55 * clamp01(r / length))
    wedge = clamp01((half_w - abs(pos - 0.5)) / 0.07) * clamp01(1.0 - r / length) ** 0.80
    core = clamp01(1.0 - r / 0.44) ** 1.5
    alpha = clamp01(max(wedge * 0.95, core))
    return clamp01(0.38 + 0.62 * max(core, wedge * (1.0 - 0.50 * r))), alpha


def ring(u, v):
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0.0, 0.0
    angle = math.atan2(v, u)
    streaks = 0.78 + 0.22 * math.sin(angle * 20.0 + 0.5 * math.sin(angle * 7.0))
    outer = math.exp(-((r - 0.85) / 0.065) ** 2)
    inner = 0.68 * math.exp(-((r - 0.72) / 0.11) ** 2) * streaks
    alpha = clamp01(outer + inner) * clamp01((1.0 - r) / 0.07)
    return clamp01(0.32 + 0.68 * outer + 0.22 * inner), alpha


def gilded_sweep(u, v):
    radius = math.hypot(u, v)
    angle = (math.atan2(v, u) + 2.35) % math.tau
    t = angle / math.tau
    arc = 0.37 + 0.42 * t + 0.042 * math.sin(3 * angle) + 0.018 * math.sin(6 * angle)
    offset = radius - arc
    taper = math.sin(math.pi * t) ** 0.75
    width = (0.094 + 0.035 * math.sin(angle * 2 - 0.8)) * taper
    grain = math.sin(offset * 132 + angle * 2) + 0.5 * math.sin(offset * 237 - angle * 4)
    stroke = clamp01((width - abs(offset)) * 22 + 0.49 * grain)
    highlight = clamp01(1 - abs(offset - 0.032) * 26) * taper
    wash = clamp01(1 - abs(offset) / 0.32) ** 2 * taper
    alpha = (0.88 * stroke + 0.46 * wash) * clamp01(taper * 4)
    heat = 0.18 + 0.36 * stroke + 0.50 * highlight + 0.11 * grain

    # Stray bristles and gold leaf break up the edge of the wash.
    for start, end, distance in ((0.03, 0.54, 0.16), (0.27, 0.91, -0.15), (0.60, 0.96, 0.098)):
        if start < t < end:
            w = math.sin(math.pi * (t - start) / (end - start))
            line = abs(offset - distance * w ** 0.45)
            glint = clamp01(1 - line / (0.033 * w)) * (0.86 + 0.14 * grain)
            if glint > alpha:
                alpha, heat = glint, 0.94
    for x, y, size in ((0.57, -0.34, 0.044), (0.72, -0.12, 0.027), (0.69, -0.23, 0.018),
                       (0.26, 0.81, 0.036), (-0.17, 0.78, 0.024), (-0.79, 0.37, 0.043),
                       (-0.83, 0.26, 0.018), (-0.59, -0.64, 0.033), (-0.44, -0.71, 0.019)):
        if math.hypot(u - x, v - y) < size:
            return 0.96, 1.0
    return clamp01(heat), clamp01(alpha)


def spark(u, v):
    ax, ay = abs(u), abs(v)
    h_arm = clamp01(1.0 - ay / (0.14 * (1.0 - 0.76 * ax) + 0.016)) * clamp01(1.0 - ax) ** 1.05
    v_arm = clamp01(1.0 - ax / (0.14 * (1.0 - 0.76 * ay) + 0.016)) * clamp01(1.0 - ay) ** 1.05
    diamond = clamp01(1.0 - (ax + ay) / 0.38)
    alpha = clamp01(max(h_arm, v_arm, diamond))
    return clamp01(0.50 + 0.50 * max(diamond, h_arm * (1.0 - 0.35 * ax), v_arm * (1.0 - 0.35 * ay))), alpha


def glint(u, v):
    r = math.hypot(u, v)
    ax, ay = abs(u), abs(v)
    h_ray = clamp01(1.0 - ay / (0.12 * (1.0 - 0.78 * ax) + 0.014)) * clamp01(1.0 - ax)
    v_ray = clamp01(1.0 - ax / (0.12 * (1.0 - 0.78 * ay) + 0.014)) * clamp01(1.0 - ay)
    d1 = clamp01(1.0 - abs(u - v) / (0.10 * (1.0 - 0.65 * r) + 0.012)) * clamp01(1.0 - r * 1.2) ** 1.2 * 0.70
    d2 = clamp01(1.0 - abs(u + v) / (0.10 * (1.0 - 0.65 * r) + 0.012)) * clamp01(1.0 - r * 1.2) ** 1.2 * 0.70
    diamond = clamp01(1.0 - (ax + ay) / 0.36)
    halo = clamp01(1.0 - r / 0.88) ** 1.9 * 0.60
    alpha = clamp01(max(h_ray, v_ray, d1, d2, diamond, halo))
    return clamp01(0.38 + 0.62 * max(diamond, h_ray * (1.0 - 0.30 * ax), v_ray * (1.0 - 0.30 * ay))), alpha


def dust(u, v):
    lobes = [(0.0, 0.06, 0.52), (-0.34, -0.06, 0.42), (0.36, -0.04, 0.40), (-0.16, 0.30, 0.34), (0.20, 0.26, 0.32)]
    d = min(math.hypot(u - cx, v - cy) - rad for cx, cy, rad in lobes)
    if d > 0.08:
        return 0.0, 0.0
    alpha = clamp01((0.06 - d) / 0.10) * 0.94
    if d > -0.045:
        return 0.16, alpha
    lit = v * 0.65 - u * 0.28 + 0.18
    return (0.86 if lit > 0.16 else 0.56 if lit > -0.14 else 0.30), alpha


def stream(u, v):
    """Blazing, thick, late-game-power beam of golden-white light (seamlessly tileable along v via NSBTA)."""
    phase = (v + 1.0) * math.pi
    au = abs(u)
    if au >= 0.99:
        return 0.0, 0.0
    w1 = 0.24 * math.sin(phase)
    w2 = -0.22 * math.sin(phase + 1.3)
    b1 = clamp01(1.0 - (abs(u - w1) / 0.38) ** 1.65)
    b2 = clamp01(1.0 - (abs(u - w2) / 0.34) ** 1.65)
    pulse = 0.86 + 0.14 * math.sin(phase * 2.0 + 0.5 * math.cos(phase))
    core = clamp01(1.0 - (au / 0.52) ** 1.75) * pulse
    sheath = clamp01(1.0 - (au / 0.98) ** 1.45) * (0.78 + 0.22 * math.sin(phase * 2.0 - u * 2.6))
    hot = max(core, b1 * 0.98, b2 * 0.92)
    alpha = clamp01(max(hot, sheath * 0.92)) * clamp01((0.99 - au) / 0.10)
    heat = clamp01(0.30 + 0.70 * hot)
    return heat, alpha


def beam_core(u, v):
    """Blinding white-hot central solar torrent with surging golden energy ribbons (tileable along v)."""
    phase = (v + 1.0) * math.pi
    au = abs(u)
    if au >= 0.99:
        return 0.0, 0.0
    surge = 0.88 + 0.12 * math.sin(phase * 2.0)
    core = clamp01(1.0 - (au / 0.60) ** 1.9) * surge
    ribbon = clamp01(1.0 - (abs(u - 0.28 * math.sin(phase)) / 0.30) ** 1.55)
    aura = clamp01(1.0 - (au / 0.98) ** 1.45) * 0.90
    hot = max(core, ribbon * 0.98)
    alpha = clamp01(max(hot, aura)) * clamp01((0.99 - au) / 0.10)
    heat = clamp01(0.42 + 0.58 * hot)
    return heat, alpha


def streak(u, v):
    """Blazing pure-white supersonic light lance for high-speed streaming streaks along the kick vector."""
    au = abs(u)
    if au >= 0.98:
        return 0.0, 0.0
    along = clamp01((v + 1.0) / 1.55) ** 1.15 * clamp01((1.0 - v) / 0.32) ** 0.70
    across = clamp01(1.0 - (au / (0.38 + 0.54 * along)) ** 1.6)
    core = clamp01(1.0 - (au / 0.36) ** 1.8) * along
    alpha = clamp01(max(across * along * 0.98, core))
    heat = clamp01(0.55 + 0.45 * max(core, across * along))
    return heat, alpha


def royal_shield_inside(u, v, grow=0.0):
    """Ornate gothic royal tournament escutcheon: peaked royal arch top, flared winged shoulders, swept lance tip."""
    au = abs(u)
    top = 0.84 + 0.12 * math.exp(-((au / 0.22) ** 2)) - 0.15 * (au ** 1.5) + 0.08 * math.exp(-(((au - 0.70) / 0.20) ** 2)) + grow
    if v > top or v < -0.96 - grow:
        return False
    if v >= 0.28:
        t = clamp01((v - 0.28) / 0.56)
        half = (0.88 + 0.10 * math.sin(math.pi * t) - 0.12 * (t ** 2.0)) + grow
    else:
        depth = clamp01((0.28 - v) / (1.24 + grow))
        half = (0.88 * (1.0 - depth ** 1.52) ** 0.76 + 0.04 * math.sin(math.pi * depth * 2.0) * (1.0 - depth)) + grow
    return au <= max(0.0, half)


def royal_shield(u, v):
    """High-contrast gleaming Royal Escutcheon: bright white-gold rim, royal crown, bold flared cross & filigree."""
    if not royal_shield_inside(u, v):
        return 0.0, 0.0
    rim = not royal_shield_inside(u * 1.13, v * 1.13)
    groove = not rim and not royal_shield_inside(u * 1.18, v * 1.18)
    inner_trim = not rim and not groove and not royal_shield_inside(u * 1.23, v * 1.23)
    if rim:
        n = math.atan2(v, u)
        light = 0.5 + 0.5 * math.cos(n - math.radians(120))
        return clamp01(0.76 + 0.24 * light), 1.0
    if groove:
        return 0.16, 0.86
    if inner_trim:
        return 0.90, 0.92

    # Gleaming 3-point Royal Crown tucked under the peaked arch
    au = abs(u)
    if 0.44 <= v <= 0.78 and au <= 0.36:
        band = 0.45 <= v <= 0.54 and au <= 0.30
        c_spire = 0.53 <= v <= 0.75 and au <= 0.075 * (1.0 - (v - 0.53) / 0.26) + 0.018
        s_spire = 0.53 <= v <= 0.69 and abs(au - 0.21) <= 0.068 * (1.0 - (v - 0.53) / 0.20) + 0.016
        jewel = math.hypot(u, v - 0.76) <= 0.042 or math.hypot(au - 0.22, v - 0.70) <= 0.036
        if band or c_spire or s_spire or jewel:
            return clamp01(0.88 + 0.12 * clamp01((v - 0.45) / 0.30)), 0.98

    # Bold flared Royal / Maltese Cross in blazing white-gold (maximum contrast against golden-amber field!)
    cy = v + 0.06
    d_heart = abs(u) ** 0.78 + abs(cy) ** 0.78
    if d_heart <= 0.26:
        return clamp01(0.86 + 0.14 * (1.0 - d_heart / 0.26)), 1.0

    vw = 0.088 + 0.078 * clamp01(abs(cy) / 0.74) ** 1.65
    hw = 0.088 + 0.078 * clamp01(abs(u) / 0.74) ** 1.65
    in_v = abs(u) <= vw and -0.78 <= cy <= 0.44
    in_h = abs(cy) <= hw and abs(u) <= 0.74
    if in_v or in_h:
        edge = min(abs(u) / vw if in_v else 1.0, abs(cy) / hw if in_h else 1.0)
        if edge > 0.84:
            return 0.24, 0.90  # crisp golden bevel outline around the blazing cross
        return clamp01(1.0 - 0.22 * edge ** 1.6), 0.98

    # Crisp fleur-de-lis in upper shoulders
    fu, fv = au - 0.45, v - 0.28
    if abs(fu) <= 0.18 and abs(fv) <= 0.18:
        pc = (fu / 0.050) ** 2 + ((fv - 0.025) / 0.125) ** 2 <= 1.0
        ps = ((abs(fu) - 0.080) / 0.054) ** 2 + ((fv + 0.01) / 0.076) ** 2 <= 1.0
        tie = abs(fv + 0.045) <= 0.024 and abs(fu) <= 0.105
        if pc or ps or tie:
            return 0.92, 0.94

    # Radiant 4-point royal stars in lower quarters
    su, sv = au - 0.34, v + 0.44
    if abs(su) <= 0.18 and abs(sv) <= 0.18:
        sd = abs(su) ** 0.72 + abs(sv) ** 0.72
        if sd <= 0.24:
            return clamp01(0.96 - 0.24 * (sd / 0.24)), 0.94

    # Rich translucent royal-gold enamel field with diagonal celestial sheen (contrasts cleanly with blazing white cross)
    r = math.hypot(u, cy)
    sheen = 0.24 * math.exp(-((u - v + 0.18) / 0.16) ** 2)
    heat = clamp01(0.42 - 0.14 * r + sheen)
    alpha = clamp01(0.54 + 0.18 * clamp01(1.0 - r) + sheen * 0.36)
    return heat, alpha


def royal_wings(u, v):
    """Bold, luminous triple-plume sweeping Royal Energy Wings flanking the crest."""
    au = abs(u)
    alpha = 0.0
    heat = 0.45
    if au >= 0.22 and -0.68 <= v <= 0.84:
        # Three sweeping regal wing-blades per side with crisp bright leading edges
        plumes = (
            (0.28, 0.46, 0.145, 0.98, 0.26),
            (0.02, 0.34, 0.155, 0.94, 0.28),
            (-0.24, 0.20, 0.145, 0.84, 0.30),
            (-0.46, 0.06, 0.115, 0.68, 0.32),
        )
        for yc, lift, thick, reach, start in plumes:
            if au < start or au > reach:
                continue
            s = clamp01((au - start) / (reach - start))
            arc = yc + lift * (s ** 1.15) - 0.06 * (s ** 3.0)
            # Asymmetric feather profile: razor sharp upper edge, glowing tapered lower belly
            dv = v - arc
            w = thick * (1.0 - 0.68 * (s ** 1.4)) * clamp01(s / 0.18)
            if w > 0.004:
                d = (dv / (w * 0.65)) if dv >= 0 else (-dv / (w * 1.15))
                if d < 1.0:
                    blade = clamp01((1.0 - d ** 1.8) * clamp01((reach - au) / 0.14))
                    edge_glint = clamp01(1.0 - abs(dv - w * 0.25) / (w * 0.45)) * 0.35
                    alpha = max(alpha, blade * 0.95)
                    heat = max(heat, clamp01(0.30 + 0.56 * blade + edge_glint * 0.75))

    # Crisp royal top finial spear above the shield crown
    if au <= 0.22 and v >= 0.56:
        s = clamp01((v - 0.56) / 0.42)
        hw = 0.16 * (1.0 - s) ** 1.2 + 0.01
        if au <= hw:
            f = clamp01(1.0 - au / hw)
            alpha = max(alpha, f * 0.92)
            heat = max(heat, 0.52 + 0.44 * f)

    return clamp01(heat), clamp01(alpha)


def crest_halo(u, v):
    """Rotating sacred geometric sunburst & engraved ring behind the Royal Crest."""
    r = math.hypot(u, v)
    if r >= 0.99 or r < 0.28:
        return 0.0, 0.0
    ang = math.atan2(v, u)
    # Double engraved golden rings
    r_outer = math.exp(-((r - 0.78) / 0.045) ** 2)
    r_inner = math.exp(-((r - 0.64) / 0.036) ** 2)
    # 8 sharp compass/sunburst points jutting out past the outer ring
    pos8 = ((ang / (2 * math.pi)) * 8.0) % 1.0
    spike = clamp01((0.20 * (1.0 - clamp01((r - 0.58) / 0.40)) - abs(pos8 - 0.5)) / 0.045)
    spike *= clamp01((r - 0.56) / 0.08) * clamp01((0.99 - r) / 0.06)
    # 16 fine inner ticks between the two rings
    pos16 = ((ang / (2 * math.pi)) * 16.0) % 1.0
    tick = clamp01((0.10 - abs(pos16 - 0.5)) / 0.04) * (1.0 if 0.64 <= r <= 0.78 else 0.0) * 0.78
    alpha = clamp01(max(r_outer * 0.95, r_inner * 0.88, spike * 0.96, tick))
    heat = clamp01(0.32 + 0.64 * max(r_outer * 0.9, spike, r_inner * 0.72))
    return heat, alpha


TEXTURES = {
    "royal_glow": ((32, 32), glow, GOLD, 2),
    "royal_rays": ((64, 64), rays, GOLD, 2),
    "royal_ring": ((64, 64), ring, GOLD, 2),
    "royal_sweep": ((64, 64), gilded_sweep, GOLD, 3),
    "royal_spark": ((16, 16), spark, GOLD, 3),
    "royal_dust": ((32, 32), dust, EARTH, 2),
    "royal_shield": ((64, 64), royal_shield, GOLD, 4),
    "royal_wings": ((64, 64), royal_wings, GOLD, 3),
    "royal_halo": ((64, 64), crest_halo, GOLD, 3),
    "royal_stream": ((32, 64), stream, LIGHT_BEAM, 3),
    "royal_beam": ((32, 64), beam_core, LIGHT_BEAM, 2),
    "royal_streak": ((16, 64), streak, LIGHT_BEAM, 3),
    "royal_glint": ((32, 32), glint, GOLD, 3),
}


def build(names):
    from nitro import effectmodel

    out = []
    for name in names:
        size, shader, ramp, samples = TEXTURES[name]
        indices, alphas = paint(size, shader, samples)
        out.append(effectmodel.texture(name, size[0], size[1], indices, alphas, ramp))
    return out


def preview(path, names, scale=4):
    from PIL import Image

    tiles = []
    for name in names:
        size, shader, ramp, samples = TEXTURES[name]
        indices, alphas = paint(size, shader, samples)
        img = Image.new("RGB", size)
        for i, (k, a) in enumerate(zip(indices, alphas)):
            r, g, b = ramp[k]
            t = a / 31
            img.putpixel((i % size[0], i // size[0]), (round(22 + (r - 22) * t), round(26 + (g - 26) * t), round(38 + (b - 38) * t)))
        tiles.append(img.resize((size[0] * scale, size[1] * scale), Image.NEAREST))
    width = sum(t.width for t in tiles) + 8 * len(tiles)
    sheet = Image.new("RGB", (width, max(t.height for t in tiles)), (22, 26, 38))
    x = 0
    for t in tiles:
        sheet.paste(t, (x, 0))
        x += t.width + 8
    sheet.save(path)
