"""Miniature Heaven effect models, painted textures and sound bank."""

import math
import struct
import sys
import zlib
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))

from nitro import effectmodel as em  # noqa: E402


def _clamp(v, lo=0.0, hi=1.0):
    return lo if v < lo else (hi if v > hi else v)


def _smooth(x):
    x = _clamp(x)
    return x * x * (3.0 - 2.0 * x)


ART = Path(__file__).with_name("miniature_heaven")
PLATFORM_RADIUS = 480.0
GATE_RADIUS = PLATFORM_RADIUS - 4.0
SKY_RADIUS = 560.0
GLINT_COUNT = 14


def painted(name, source, width, height):
    with Image.open(ART / source) as image:
        rgba = image.convert("RGBA").resize((width, height), Image.Resampling.LANCZOS)
    indexed = rgba.convert("RGB").quantize(colors=32, dither=Image.Dither.NONE)
    colors = indexed.getpalette()
    palette = list(zip(colors[::3], colors[1::3], colors[2::3]))
    alpha = [(a * 7 + 127) // 255 for a in rgba.getchannel("A").tobytes()]
    return em.texture(name, width, height, indexed.tobytes(), alpha, palette, em.FORMAT_A3I5)


PAL_HOLY_LIGHT = [
    (0x14, 0x78, 0xE6),
    (0x24, 0xA2, 0xFF),
    (0x4C, 0xC4, 0xFF),
    (0x82, 0xDC, 0xFF),
    (0xB8, 0xEE, 0xFF),
    (0xDC, 0xF7, 0xFF),
    (0xF4, 0xFC, 0xFF),
    (0xFF, 0xFF, 0xFF),  # 7: pure blinding white interior
]

PAL_GOLDEN_GATE = [
    (0x88, 0x58, 0x0C),
    (0xB8, 0x7E, 0x16),
    (0xDC, 0xA4, 0x22),
    (0xF6, 0xC6, 0x3C),
    (0xFF, 0xE2, 0x72),
    (0xFF, 0xF6, 0xBA),
    (0xCC, 0xEE, 0xFF),
    (0xFF, 0xFF, 0xFF),  # 7: pure pearlescent highlight
]

PAL_PILLAR = [
    (0x98, 0xB2, 0xCE),
    (0xC2, 0xD4, 0xE6),
    (0xE2, 0xEA, 0xF2),
    (0xF6, 0xF8, 0xFB),
    (0xFF, 0xFF, 0xFF),
    (0xBA, 0x82, 0x18),
    (0xEC, 0xBA, 0x32),
    (0xFF, 0xEA, 0x8A),  # 7: bright gold gleam
]

PAL_GODRAY = [
    (0x88, 0xCE, 0xFF),
    (0xC2, 0xE6, 0xFF),
    (0xE6, 0xF4, 0xFF),
    (0xFF, 0xF4, 0xC8),
    (0xFF, 0xEB, 0x9C),
    (0xFF, 0xF5, 0xC4),
    (0xFF, 0xFC, 0xE4),
    (0xFF, 0xFF, 0xFF),  # 7: pure dazzling white core
]


def _light_sprite(name, star=False, size=64):
    indices, alpha = [], []
    for y in range(size):
        for x in range(size):
            u, v = [abs((2 * c + 1) / size - 1) for c in (x, y)]
            r = math.hypot(u, v)
            glow = 1 - _smooth(r)
            if star:
                # Snow Angel's four-point glints have fine tips and a diffuse core.
                spike = math.exp(-min(u, v) * (8 + 50 * r)) * (1 - r)
                light = max(glow ** 6, 2.5 * spike)
                opacity = max(glow ** 3 * 0.65, 4 * spike)
            else:
                light = glow ** 1.5
                opacity = glow ** 1.2
            indices.append(round(7 * _clamp(light * 1.6)))
            alpha.append(round(31 * _clamp(opacity)))
    return em.texture(name, size, size, indices, alpha, PAL_HOLY_LIGHT)


def _signed_sacred_rose(nx, ny):
    r = math.hypot(nx, ny)
    ang = math.atan2(ny, nx)

    ax, ay = abs(nx), abs(ny)
    def arm_dist(along, perp):
        if along > 0.92:
            return math.hypot(along - 0.92, perp) + 0.04
        if along < 0.68:
            hw = 0.052 + 0.075 * ((along / 0.68) ** 1.4)
        else:
            hw = 0.127 * max(0.0, 1.0 - (along - 0.68) / 0.24)
        return perp - hw

    d_cross = min(arm_dist(ax, ay), arm_dist(ay, ax))

    d_ring_in = abs(r - 0.27) - 0.038
    d_ring_out = abs(r - 0.60) - 0.042

    sec = ((ang + math.pi) % (math.tau / 12.0)) - (math.tau / 24.0)
    d_spoke = abs(sec) * max(r, 0.08) - 0.018 if (0.24 <= r <= 0.63) else 1.0
    arch_r = 0.56 - 0.11 * ((abs(sec) / (math.tau / 24.0)) ** 1.2)
    d_arch = abs(r - arch_r) - 0.024 if (0.36 <= r <= 0.62) else 1.0

    rot_x = (nx + ny) * 0.70710678
    rot_y = (ny - nx) * 0.70710678
    arx, ary = abs(rot_x), abs(rot_y)
    def diag_petal(along, perp):
        if along > 0.78:
            return math.hypot(along - 0.78, perp) + 0.04
        u = along / 0.78
        hw = 0.095 * math.sin(u * math.pi) ** 0.85
        return perp - hw
    d_diag = min(diag_petal(arx, ary), diag_petal(ary, arx))

    d_orb = r - 0.19

    return min(d_cross, d_ring_in, d_ring_out, d_spoke, d_arch, d_diag, d_orb)


def _tex_sacred_rose(w=128, h=128):
    idx, alp = [], []
    for y in range(h):
        ny = (y + 0.5) / h * 2.0 - 1.0
        for x in range(w):
            nx = (x + 0.5) / w * 2.0 - 1.0
            d = _signed_sacred_rose(nx, ny)
            r = math.hypot(nx, ny)
            edge = _smooth((0.075 - d) / 0.085)
            glass = 0.34 * (1 - _smooth(r / 0.7))
            idx.append(round(2 + 5 * _smooth((0.045 - d) / 0.062)))
            alp.append(round(31 * max(glass, edge)))
    return em.texture("mh_rose", w, h, idx, alp, PAL_HOLY_LIGHT)


def _tex_holy_ring(w=64, h=32):
    idx, alp = [], []
    for y in range(h):
        v = (y + 0.5) / h
        for x in range(w):
            u = (x + 0.5) / w
            wave = 0.06 * math.sin(u * math.tau * 12.0)
            dv = abs(v - 0.50 + wave * 0.30)
            if dv > 0.44:
                idx.append(0)
                alp.append(0)
                continue
            if dv < 0.16:
                c, a = 7, 1.0
            elif dv < 0.30:
                t = (dv - 0.16) / 0.14
                c, a = int(round(6 - t * 4.5)), 0.96
            else:
                t = (dv - 0.30) / 0.14
                c, a = (1 if t < 0.5 else 0), 0.85 * (1.0 - _smooth(t))
            idx.append(max(0, min(7, c)))
            alp.append(max(0, min(31, int(round(a * 31)))))
    return em.texture("mh_ring", w, h, idx, alp, PAL_HOLY_LIGHT)


def _tex_holy_streak(w=32, h=64):
    idx, alp = [], []
    for y in range(h):
        v = (y + 0.5) / h
        v_env = _smooth(v / 0.22) * _smooth((1.0 - v) / 0.32)
        for x in range(w):
            nx = abs((x + 0.5) / w * 2.0 - 1.0)
            width = 0.18 + 0.68 * v_env
            if nx > width or v_env <= 0.01:
                idx.append(0)
                alp.append(0)
                continue
            u = nx / max(1e-4, width)
            if u < 0.45:
                c, a = 7, v_env
            elif u < 0.78:
                t = (u - 0.45) / 0.33
                c, a = int(round(6 - t * 4.5)), v_env * (1.0 - 0.2 * t)
            else:
                t = (u - 0.78) / 0.22
                c, a = 1, v_env * 0.8 * (1.0 - _smooth(t))
            idx.append(max(0, min(7, c)))
            alp.append(max(0, min(31, int(round(a * 31)))))
    return em.texture("mh_strk", w, h, idx, alp, PAL_HOLY_LIGHT)


def _tex_gold_inlay_band():
    ramp = [2, 3, 4, 5, 5, 4, 3, 2]
    return em.texture("mh_gold", 8, 8, [c for c in ramp for _ in range(8)], [31] * 64, PAL_GOLDEN_GATE)


def _impact_light(name, core_radius):
    palette = [(148, 213, 255), (184, 231, 255), (215, 244, 255), (255, 240, 154),
               (255, 248, 188), (255, 252, 219), (255, 255, 242), (255, 255, 255)]
    indices, alpha = [], []
    for y in range(64):
        for x in range(64):
            r = math.hypot(x - 31.5, y - 31.5) / 32
            indices.append(round(7 * (1 - _smooth((r - core_radius + 0.06) / (0.82 - core_radius)))))
            alpha.append(round(31 * (1 - _smooth((r - core_radius) / (1 - core_radius)))))
    return em.texture(name, 64, 64, indices, alpha, palette)


def _contact_shadow():
    alpha = [round(31 * (1 - _smooth(math.hypot(x - 15.5, y - 15.5) / 16)))
             for y in range(32) for x in range(32)]
    return em.texture("mh_shadow", 32, 32, [0] * len(alpha), alpha, [(62, 86, 148)])


def _tex_marble_pillar(w=32, h=64):
    idx, alp = [], []
    for y in range(h):
        v = (y + 0.5) / h
        for x in range(w):
            u = (x + 0.5) / w
            if v < 0.14 or v > 0.88:
                band = math.sin(v * 65.0) * 0.5 + 0.5
                sheen = 0.5 + 0.5 * math.cos(u * math.tau - 0.6)
                c = 7 if (band > 0.65 and sheen > 0.55) else (6 if band > 0.25 else 5)
            else:
                flute = 0.5 + 0.5 * math.cos(u * math.tau * 8.0)
                sun = 0.5 + 0.5 * math.cos(u * math.tau - 0.5)
                val = 0.20 + 0.45 * flute + 0.35 * sun
                c = int(round(_clamp(val, 0.0, 1.0) * 4.0))
            idx.append(c)
            alp.append(31)
    return em.texture("mh_pill", w, h, idx, alp, PAL_PILLAR)


def _tex_godray(w=32, h=64):
    idx, alp = [], []
    for y in range(h):
        v = (y + 0.5) / h
        v_fade = _smooth(v / 0.18) * _smooth((1.0 - v) / 0.40)
        for x in range(w):
            u = (x + 0.5) / w
            nx = abs(u * 2.0 - 1.0)
            beam = max(0.0, 1.0 - nx * 1.05) ** 1.7
            sub = 0.22 * (0.5 + 0.5 * math.cos(u * math.tau * 3.0))
            a = v_fade * _clamp(beam * (0.78 + sub), 0.0, 1.0) * 0.54
            if a < 0.02:
                idx.append(0)
                alp.append(0)
                continue
            c = 7 if (beam > 0.72 and v < 0.55) else (5 if beam > 0.42 else 3)
            idx.append(c)
            alp.append(max(0, min(31, int(round(a * 31)))))
    return em.texture("mh_gray", w, h, idx, alp, PAL_GODRAY)


def billboard_quad(half_w, half_h):
    rgb = (1, 1, 1)
    return [[
        ((-half_w, -half_h, 0.0), (0.0, 1.0), rgb),
        (( half_w, -half_h, 0.0), (1.0, 1.0), rgb),
        (( half_w,  half_h, 0.0), (1.0, 0.0), rgb),
        ((-half_w,  half_h, 0.0), (0.0, 0.0), rgb),
    ]]


def ground_quad(half_w, half_d, y=0.25):
    rgb = (1, 1, 1)
    return [[
        ((-half_w, y, -half_d), (0.0, 0.0), rgb),
        (( half_w, y, -half_d), (1.0, 0.0), rgb),
        (( half_w, y,  half_d), (1.0, 1.0), rgb),
        ((-half_w, y,  half_d), (0.0, 1.0), rgb),
    ]]


def flat_ring_mesh(r_in, r_out, segs=24, y=0.0, u_reps=1.0):
    rgb = (1, 1, 1)
    polys = []
    for i in range(segs):
        a0 = i * math.tau / segs
        a1 = (i + 1) * math.tau / segs
        u0, u1 = u_reps * i / segs, u_reps * (i + 1) / segs
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        polys.append([
            ((r_in  * c0, y, r_in  * s0), (u0, 0.0), rgb),
            ((r_in  * c1, y, r_in  * s1), (u1, 0.0), rgb),
            ((r_out * c1, y, r_out * s1), (u1, 1.0), rgb),
            ((r_out * c0, y, r_out * s0), (u0, 1.0), rgb),
        ])
    return polys


def light_fan(count, phase):
    polys = []
    for i in range(count):
        angle = i * math.tau / count + phase + 0.08 * math.sin(i * 8)
        c, s = math.cos(angle), math.sin(angle)
        length = 27 + 9 * math.cos(i * 13 + phase)
        width = 1.8 + 0.9 * math.sin(i * 7 + phase)
        quad = []
        for x, y, u, v in ((-1, 0, 0, 1), (1, 0, 1, 1), (1, 1, 1, 0), (-1, 1, 0, 0)):
            w = x * width * (1 + 0.7 * y)
            d = 1.5 + length * y
            quad.append(((c * d - s * w, s * d + c * w, 0), (u, v), (1, 1, 1)))
        polys.append(quad)
    return polys


def curved_panel(radius, start, end, bottom, top, segments):
    def vertex(i, y, v):
        u = i / segments
        a = math.radians(start + (end - start) * u)
        return ((radius * math.sin(a), y, radius * math.cos(a)), (u, v), (1, 1, 1))

    return [[vertex(i, bottom, 1), vertex(i + 1, bottom, 1),
             vertex(i + 1, top, 0), vertex(i, top, 0)] for i in range(segments)]


def sky_canopy_mesh(radius=SKY_RADIUS, segments=24):
    """Seamless painted sky horizon + extended cerulean zenith dome cap so the top & corners are NEVER black!"""
    # Main painted sky band (-62..+62 deg, y=-110..318) preserving sky.png's clouds & sunbeams intact,
    # flanked by clamped side wings (-95..-62, +62..+95) and topped by a seamless arched zenith cap (v=0.01..0.03).
    polys = []
    # 1. Main sky cylinder (-62..+62 deg) + side wings (-95..-62, +62..+95)
    bands = [(-95.0, -62.0, 0.01, 0.02, 4), (-62.0, 62.0, 0.0, 1.0, segments), (62.0, 95.0, 0.98, 0.99, 4)]
    for a_lo, a_hi, u_lo, u_hi, segs in bands:
        for i in range(segs):
            t0, t1 = i / segs, (i + 1) / segs
            a0 = math.radians(a_lo + (a_hi - a_lo) * t0)
            a1 = math.radians(a_lo + (a_hi - a_lo) * t1)
            u0 = u_lo + (u_hi - u_lo) * t0
            u1 = u_lo + (u_hi - u_lo) * t1
            x0, z0 = radius * math.sin(a0), radius * math.cos(a0)
            x1, z1 = radius * math.sin(a1), radius * math.cos(a1)
            # Painted sky wall (y=-110..318, v=1..0.02)
            polys.append([
                ((x0, -110.0, z0), (u0, 1.00), (1, 1, 1)),
                ((x1, -110.0, z1), (u1, 1.00), (1, 1, 1)),
                ((x1,  318.0, z1), (u1, 0.02), (1, 1, 1)),
                ((x0,  318.0, z0), (u0, 0.02), (1, 1, 1)),
            ])
            # Upper curved zenith extension arching smoothly overhead (y=318 -> 520 at r*0.55 -> apex (0, 620, 0))
            r_mid = radius * 0.55
            xm0, zm0 = r_mid * math.sin(a0), r_mid * math.cos(a0)
            xm1, zm1 = r_mid * math.sin(a1), r_mid * math.cos(a1)
            polys.append([
                ((x0,  318.0, z0),  (u0, 0.02), (1, 1, 1)),
                ((x1,  318.0, z1),  (u1, 0.02), (1, 1, 1)),
                ((xm1, 520.0, zm1), (u1, 0.01), (1, 1, 1)),
                ((xm0, 520.0, zm0), (u0, 0.01), (1, 1, 1)),
            ])
            polys.append([
                ((xm0, 520.0, zm0), (u0, 0.01), (1, 1, 1)),
                ((xm1, 520.0, zm1), (u1, 0.01), (1, 1, 1)),
                ((0.0, 620.0, 0.0), (0.5, 0.01), (1, 1, 1)),
            ])
    return polys


def marble_platform():
    # Centre the UVs to keep both ends inside the DS signed 12.4 texture range.
    def vertex(radius, angle):
        x, z = radius * math.cos(angle), radius * math.sin(angle)
        edge = radius / PLATFORM_RADIUS
        return ((x, -0.25, z), (x / 32, z / 32), (0.97 - 0.31 * edge, 0.98 - 0.15 * edge, 1))

    polys = []
    for i in range(48):
        a, b = i * math.tau / 48, (i + 1) * math.tau / 48
        polys.append([vertex(0, a), vertex(64, a), vertex(64, b)])
        polys.append([vertex(64, a), vertex(PLATFORM_RADIUS, a),
                      vertex(PLATFORM_RADIUS, b), vertex(64, b)])
    return polys


def sanctuary_inlays():
    polys = []
    for radius, width in [(19, 1.9), (49, 3), (132, 10)]:
        polys.extend(flat_ring_mesh(radius, radius + width, segs=48, y=0.02))
    return polys


def classical_pillar_mesh(radius, height, segs):
    rgb = (1, 1, 1)
    rings = [
        (0.0,           radius * 1.40, 1.00),
        (6.5,           radius * 1.36, 0.90),
        (9.0,           radius * 1.02, 0.86),
        (height - 10.5, radius * 0.94, 0.16),
        (height - 6.5,  radius * 1.40, 0.10),
        (height,        radius * 1.46, 0.00),
    ]
    polys = []
    for j in range(len(rings) - 1):
        y0, r0, v0 = rings[j]
        y1, r1, v1 = rings[j + 1]
        for i in range(segs):
            a0 = i * math.tau / segs
            a1 = (i + 1) * math.tau / segs
            u0, u1 = i / segs, (i + 1) / segs
            polys.append([
                ((r0 * math.cos(a0), y0, r0 * math.sin(a0)), (u0, v0), rgb),
                ((r0 * math.cos(a1), y0, r0 * math.sin(a1)), (u1, v0), rgb),
                ((r1 * math.cos(a1), y1, r1 * math.sin(a1)), (u1, v1), rgb),
                ((r1 * math.cos(a0), y1, r1 * math.sin(a0)), (u0, v1), rgb),
            ])
    yt, rt, _ = rings[-1]
    for i in range(segs):
        a0 = i * math.tau / segs
        a1 = (i + 1) * math.tau / segs
        polys.append([
            ((0.0, yt, 0.0), (0.5, 0.04), rgb),
            ((rt * math.cos(a0), yt, rt * math.sin(a0)), (0.5, 0.04), rgb),
            ((rt * math.cos(a1), yt, rt * math.sin(a1)), (0.5, 0.04), rgb),
            ((0.0, yt, 0.0), (0.5, 0.04), rgb),
        ])
    return polys


def pillars_ring_mesh(angles_deg, ring_radius, col_radius, height, segs=8):
    base = classical_pillar_mesh(radius=col_radius, height=height, segs=segs)
    polys = []
    for ang_deg in angles_deg:
        a = math.radians(ang_deg)
        ca, sa = math.cos(a), math.sin(a)
        px, pz = ring_radius * sa, ring_radius * ca
        for quad in base:
            out_q = []
            for (vx, vy, vz), uv, rgb in quad:
                rx = vx * ca + vz * sa + px
                rz = -vx * sa + vz * ca + pz
                out_q.append(((rx, vy - 0.5, rz), uv, rgb))
            polys.append(out_q)
    return polys


def godray_quad(width_top=24.0, width_bot=54.0, length=240.0):
    rgb = (1, 1, 1)
    return [[
        ((-width_top * 0.5,  length * 0.5, 0.0), (0.0, 0.0), rgb),
        (( width_top * 0.5,  length * 0.5, 0.0), (1.0, 0.0), rgb),
        (( width_bot * 0.5, -length * 0.5, 0.0), (1.0, 1.0), rgb),
        ((-width_bot * 0.5, -length * 0.5, 0.0), (0.0, 1.0), rgb),
    ]]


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


def build_effect_nsbmds():
    """Return (nsbmd_eff1_bytes, nsbmd_eff2_bytes, eff1_parts, eff2_parts)."""
    t_vague = _light_sprite("mh_vague")
    t_rose  = _tex_sacred_rose(128, 128)
    t_glory = painted("mh_glory", "halo.png", 128, 128)
    t_ring  = _tex_holy_ring()
    t_spark = _light_sprite("mh_spark", star=True, size=32)
    t_strk  = _tex_holy_streak()

    eff1_parts = [
        _part("aura_vague",  billboard_quad(6.4, 6.4),                   "mh_vague", 1),
        _part("wing_halo",   billboard_quad(11.6, 11.6),                 "mh_glory", 3),
        _part("charge_core", billboard_quad(6.0, 6.0),                   "mh_flash", 2),
        _part("rays_outer",  light_fan(7, 0.0),                         "mh_strk",  4),
        _part("ground_halo", ground_quad(11.5, 11.5, y=0.25),            "mh_rose",  5),
        _part("streak0",     billboard_quad(1.9, 8.2),                   "mh_strk",  6),
        _part("streak1",     billboard_quad(1.9, 8.2),                   "mh_strk",  7),
        _part("streak2",     billboard_quad(1.9, 8.2),                   "mh_strk",  8),
        _part("streak3",     billboard_quad(1.9, 8.2),                   "mh_strk",  9),
        _part("kick_ring0",  flat_ring_mesh(4.8, 13.0, segs=20, y=0.0),  "mh_ring",  10, repeat=(True, False)),
        _part("kick_ring1",  flat_ring_mesh(4.0, 11.0, segs=20, y=0.0),  "mh_ring",  11, repeat=(True, False)),
        _part("rays_inner",  light_fan(5, 0.35),                         "mh_gray", 12),
        _part("blast_star0", billboard_quad(17.5, 17.5),                 "mh_glory", 13),
        _part("blast_star1", billboard_quad(15.5, 15.5),                 "mh_vague",  14),
    ]
    for i in range(6):
        eff1_parts.append(_part(f"spark{i}", billboard_quad(2.2, 2.2), "mh_spark", 15 + i))

    eff1_parts.append(_part("contact", billboard_quad(18, 18), "mh_flash", 21))
    eff1_parts.append(_part("ball_light", billboard_quad(8, 8), "mh_core", 22))
    eff1_tex = [t_vague, t_rose, t_glory, t_ring, t_spark, t_strk, _tex_godray(),
                _impact_light("mh_flash", 0.20), _impact_light("mh_core", 0.49)]
    nsbmd1 = em.build("mh_eff01", eff1_parts, eff1_tex)

    angles = [-53, -41, -30, -20, -9, 9, 20, 30, 41, 53]
    gates = curved_panel(GATE_RADIUS, -9, 9, -1, 126, 8)
    rails = []
    for start, end in ((-54, -9), (9, 54)):
        for bottom, top in ((0, 6), (26, 30)):
            rails.extend(curved_panel(GATE_RADIUS, start, end, bottom, top, 16))

    eff2_parts = [
        _part("sky", sky_canopy_mesh(SKY_RADIUS, 24), "mh_sky", 1),
        _part("platform", marble_platform(), "mh_mtil", 2, repeat=(True, True)),
        _part("plat_gold", sanctuary_inlays(), "mh_gold", 3, repeat=(True, False)),
        _part("gates_ring", gates, "mh_gate", 4),
        _part("pillars_ring", pillars_ring_mesh(angles, GATE_RADIUS, 7, 100, 6), "mh_pill", 5),
        _part("rails", rails, "mh_gold", 26),
        _part("shadow", ground_quad(10, 6, y=0.05), "mh_shadow", 27),
    ]
    for i in range(4):
        eff2_parts.append(_part(f"godray{i}", godray_quad(16, 45, 214), "mh_gray", 6 + i))
    for i in range(GLINT_COUNT):
        texture = "mh_spark" if i % 3 else "mh_mote"
        eff2_parts.append(_part(f"mote{i}", billboard_quad(3.5, 3.5), texture, 10 + i))

    eff2_tex = [
        painted("mh_sky", "sky.png", 256, 128),
        painted("mh_mtil", "marble.png", 64, 64),
        painted("mh_gate", "gate.png", 128, 128),
        _tex_gold_inlay_band(), _tex_marble_pillar(), _tex_godray(), _contact_shadow(),
        _light_sprite("mh_spark", star=True, size=32), _light_sprite("mh_mote", size=32),
    ]
    nsbmd2 = em.build("mh_eff02", eff2_parts, eff2_tex)

    return nsbmd1, nsbmd2, [p["name"] for p in eff1_parts], [p["name"] for p in eff2_parts]


REAL_IE3_CUES = [
    # (cue_name, source_bank, wave_idx, velocity) — total bank ~122 KB (safely under 140 KB Bank-2 SEW limit)
    ("drib_tap1",      "3D_1280",  3, 120),  # 1: Crisp natural dribble tap 1 (0.21s)
    ("drib_tap2",      "3D_1280",  4, 118),  # 2: Crisp natural dribble tap 2 (0.19s)
    ("plant_step",     "3D_1580", 18, 124),  # 3: Firm athletic foot plant (0.14s)
    ("holy_swell",     "3D_1640",  4, 124),  # 4: Angelic holy light shimmer buildup (1.01s)
    ("windup_whoosh",  "3D_0940",  1, 125),  # 5: Dramatic full-pelt kick windup whoosh (0.64s)
    ("windup_glint",   "3D_1640", 11, 122),  # 6: Tense crystalline holy glint (0.53s)
    ("smash_kick",     "3D_4120",  5, 127),  # 7: Heavy full-pelt kick smash impact (0.58s)
    ("whiteout_blast", "3D_0940",  8, 127),  # 8: Colossal radiant heavenly blast / whiteout surge (1.54s)
    ("heaven_chime",   "3D_4120",  3, 124),  # 9: Serene shimmering heavenly halo chime (1.32s)
    ("heaven_bell",    "3D_1640", 12, 118),  # 10: Delicate crystalline golden-gate bell (0.81s)
    ("reality_snap",   "3D_2700",  6, 118),  # 11: Soft dream-to-reality transition beat (0.12s)
    ("drib_tap3",      "3D_1580", 16, 120),  # 12: Natural casual dribble tap 3 (0.21s)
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

        kgrp_pos = tpl_swd.find(b"kgrp")
        kgrp_len = struct.unpack_from("<I", tpl_swd, kgrp_pos + 12)[0]
        kgrp_chunk = bytearray(tpl_swd[kgrp_pos:kgrp_pos + 16 + kgrp_len])
        if kgrp_len >= 16:
            kgrp_chunk[16 + 8 + 2] = 16

        w_entries, new_splits, pcmd_buf, cue_meta = [], [bytes(split0)], bytearray(), []
        for idx, (_name, src_bank, src_wave, vel) in enumerate(cue_specs):
            we, raw_pcm, dur = _extract_raw_wave(archive, entries, src_bank, src_wave)
            midi_key = 60 + idx * 2
            struct.pack_into("<H", we, 2, idx)
            struct.pack_into("<I", we, 0x24, len(pcmd_buf))
            w_entries.append(bytes(we))
            pcmd_buf.extend(raw_pcm)
            while len(pcmd_buf) % 4:
                pcmd_buf.append(0)

            sp = bytearray(split_tpl)
            sp[1] = idx
            sp[4] = midi_key
            sp[5] = midi_key
            sp[6] = midi_key
            sp[7] = midi_key
            struct.pack_into("<H", sp, 18, idx)
            sp[22] = midi_key
            sp[24] = 127
            sp[25] = 64
            new_splits.append(bytes(sp))
            cue_meta.append((midi_key, vel, dur))

        def _dse_chunk(tag: bytes, payload: bytes) -> bytes:
            raw = tag + b"\x00\x00\x15\x04" + struct.pack("<II", 0x10, len(payload)) + payload
            pad = (-len(raw)) % 16
            return raw + (b"\x00" * pad)

        n_w = len(w_entries)
        ptr_sz = ((n_w * 2 + 15) // 16) * 16
        w_ptrs = bytearray(ptr_sz)
        w_body = bytearray()
        for i, we in enumerate(w_entries):
            struct.pack_into("<H", w_ptrs, 2 * i, ptr_sz + len(w_body))
            w_body.extend(we)
        wavi_payload = bytes(w_ptrs) + bytes(w_body)
        wavi = _dse_chunk(b"wavi", wavi_payload)

        struct.pack_into("<H", prog0_hdr, 2, len(new_splits))
        p_ptrs = bytearray(16)
        struct.pack_into("<H", p_ptrs, 0, 16)
        prgi_payload = bytes(p_ptrs) + bytes(prog0_hdr) + b"".join(new_splits)
        prgi = _dse_chunk(b"prgi", prgi_payload)

        pcmd_bytes = bytes(pcmd_buf)
        pcmd = _dse_chunk(b"pcmd", pcmd_bytes)
        eod = b"eod " + b"\x00\x00\x15\x04" + struct.pack("<II", 0x10, 0)

        swd_hdr = bytearray(tpl_swd[:0x50])
        struct.pack_into("<I", swd_hdr, 0x40, len(pcmd_bytes))
        struct.pack_into("<H", swd_hdr, 0x46, n_w)
        struct.pack_into("<H", swd_hdr, 0x48, 1)
        struct.pack_into("<I", swd_hdr, 0x4C, len(wavi_payload))
        new_swd = bytearray(bytes(swd_hdr) + wavi + prgi + bytes(kgrp_chunk) + pcmd + eod)
        while len(new_swd) % 16:
            new_swd.append(0)
        struct.pack_into("<I", new_swd, 8, len(new_swd))

        tpl_trk = struct.unpack_from("<H", tpl_sed, 64 + 2 * 1)[0]
        trk_hdr_tpl = tpl_sed[tpl_trk:tpl_trk + 64]
        eoc_tail = tpl_sed[-16:]
        prefix = bytes([0x01, 0x00, 0x00, 0x00, 0xE3, 0x7F, 0xA8, 0x1E, 0x00, 0xAC, 0x00, 0xE0, 0x7F, 0xA0])

        count = len(cue_meta) + 1
        cues = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues, 48, count)
        for ci, (midi_key, vel, dur) in enumerate(cue_meta, start=1):
            struct.pack_into("<H", cues, 64 + 2 * ci, len(cues))
            hdr = bytearray(trk_hdr_tpl)
            payload = kit.dse_cue_payload(prefix, midi_key, vel, dur, fade_sec=0.0)
            struct.pack_into("<I", hdr, 60, len(payload))
            cues += hdr + payload + eoc_tail
        while len(cues) % 16:
            cues.append(0)
        struct.pack_into("<I", cues, 8, len(cues))

        sew_hdr = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(new_swd))
        blob = sew_hdr + (bytes(cues) + bytes(new_swd)).replace(f"{template_bank}.".encode(), f"{bank}.".encode())
        while len(blob) % 4:
            blob += b"\x00"

        if key in entries:
            e_off, e_sz, _ = entries[key]
            if e_sz >= len(blob):
                archive.seek(e_off)
                archive.write(blob)
                entries[key] = (e_off, len(blob), 0)
            else:
                write_off = archive.seek(0, 2)
                archive.write(blob)
                archive.write(bytes(-len(blob) % 16))
                entries[key] = (write_off, len(blob), 0)
        else:
            write_off = archive.seek(0, 2)
            archive.write(blob)
            archive.write(bytes(-len(blob) % 16))
            entries[key] = (write_off, len(blob), 0)

    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))
    return len(blob)
