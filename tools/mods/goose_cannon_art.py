"""Goose Cannon meshes, textures and sound bank."""

import math
import random
import struct

import twin_raion_art as audio

from hissatsu_kit import clamp01, cross, dot, dse_encode_adpcm, lerp3, smooth, sub3, unit
from nitro import effectmodel as em

FORMAT_PLTT16 = 3
LIGHT_DIR = unit((-0.35, 0.72, 0.60))


# ---------------------------------------------------------------- noise & texture helpers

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


def fbm(u, v, seed=19, freq_x=4, freq_y=4, octaves=3):
    val = norm = 0.0
    a = 1.0
    fx, fy = freq_x, freq_y
    for o in range(octaves):
        val += a * _vnoise((u * 0.5 + 0.5) * fx, (v * 0.5 + 0.5) * fy, fx, fy, seed + o * 23)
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
    width, height = size
    indices, alphas = [], []
    for y in range(height):
        for x in range(width):
            heat_sum = alpha_sum = 0.0
            for sy in range(samples):
                for sx in range(samples):
                    u = ((x + (sx + 0.5) / samples) / width) * 2.0 - 1.0
                    v = 1.0 - ((y + (sy + 0.5) / samples) / height) * 2.0
                    heat, alpha = shader(u, v)
                    heat_sum += heat * alpha
                    alpha_sum += alpha
            alpha = alpha_sum / (samples * samples)
            heat = heat_sum / alpha_sum if alpha_sum > 1e-6 else 0.0
            indices.append(max(0, min(7, round(clamp01(heat) * 7))))
            alphas.append(max(0, min(max_alpha, round(clamp01(alpha) * max_alpha))))
    return indices, alphas


# ---------------------------------------------------------------- 3D geometry primitives

def _shade_tri(p0, p1, p2, base_rgb=(1.0, 1.0, 1.0), ambient=0.58, diffuse=0.42):
    n = unit(cross(sub3(p1, p0), sub3(p2, p0)))
    lit = clamp01(ambient + diffuse * (0.5 + 0.5 * dot(n, LIGHT_DIR)))
    return tuple(clamp01(c * lit) for c in base_rgb)


def _quad(p0, p1, p2, p3, uv0=(0, 0), uv1=(1, 0), uv2=(1, 1), uv3=(0, 1), rgb=None, ambient=0.62, diffuse=0.38):
    col = rgb if rgb is not None else _shade_tri(p0, p1, p2, ambient=ambient, diffuse=diffuse)
    return [(p0, uv0, col), (p1, uv1, col), (p2, uv2, col), (p3, uv3, col)]


def _tri(p0, p1, p2, uv0=(0, 0), uv1=(1, 0), uv2=(0.5, 1), rgb=None, ambient=0.62, diffuse=0.38):
    col = rgb if rgb is not None else _shade_tri(p0, p1, p2, ambient=ambient, diffuse=diffuse)
    return [(p0, uv0, col), (p1, uv1, col), (p2, uv2, col)]


def billboard_quad(hw, hh, rgb=(1.0, 1.0, 1.0), z=0.0):
    return [
        [((-hw, -hh, z), (0.0, 1.0), rgb),
         ((hw, -hh, z), (1.0, 1.0), rgb),
         ((hw, hh, z), (1.0, 0.0), rgb),
         ((-hw, hh, z), (0.0, 0.0), rgb)]
    ]


def ground_disc(r_in, r_out, segs=18, y=0.0, rgb=(1.0, 1.0, 1.0), uv_radial=True):
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        p0 = (r_in * c0, y, r_in * s0)
        p1 = (r_out * c0, y, r_out * s0)
        p2 = (r_out * c1, y, r_out * s1)
        p3 = (r_in * c1, y, r_in * s1)
        if uv_radial:
            u0, u1 = i / segs, (i + 1) / segs
            polys.append([(p0, (u0, 1.0), rgb), (p1, (u0, 0.0), rgb), (p2, (u1, 0.0), rgb), (p3, (u1, 1.0), rgb)])
        else:
            def _uv(px, pz):
                return (0.5 + 0.5 * px / max(r_out, 1e-4), 0.5 + 0.5 * pz / max(r_out, 1e-4))
            polys.append([(p0, _uv(p0[0], p0[2]), rgb), (p1, _uv(p1[0], p1[2]), rgb),
                          (p2, _uv(p2[0], p2[2]), rgb), (p3, _uv(p3[0], p3[2]), rgb)])
    return polys


def lathe_z(profile, segs=12, u_mode="ring", shade=True, base_rgb=(1.0, 1.0, 1.0), ambient=0.58):
    """Build a closed/open 3D mesh along the Z axis.
    profile: [(z, rx, ry, cy, v_uv)] from back (-Z) to front (+Z).
    """
    rings = []
    for z, rx, ry, cy, vv in profile:
        ring = []
        for i in range(segs):
            a = 2.0 * math.pi * i / segs
            # a=0 is +Y (top/spine), a=pi is -Y (belly), a=pi/2 is +X, a=3pi/2 is -X
            x = rx * math.sin(a)
            y = cy + ry * math.cos(a)
            ring.append((x, y, z))
        rings.append((ring, vv))

    polys = []
    for k in range(len(rings) - 1):
        r0, v0 = rings[k]
        r1, v1 = rings[k + 1]
        for i in range(segs):
            j = (i + 1) % segs
            p0, p1, p2, p3 = r0[i], r0[j], r1[j], r1[i]
            if u_mode == "ring":
                # Map top (+Y, i=0) -> u=0.0, sides -> u=0.5, belly (-Y) -> u=1.0 symmetrically!
                a0 = 2.0 * math.pi * i / segs
                a1 = 2.0 * math.pi * (i + 1) / segs
                u0 = abs(math.pi - (a0 % (2 * math.pi))) / math.pi
                u1 = abs(math.pi - (a1 % (2 * math.pi))) / math.pi
                # 0 at belly, 1 at spine -> invert so 0=spine, 1=belly
                u0, u1 = 1.0 - u0, 1.0 - u1
            else:
                u0, u1 = i / segs, (i + 1) / segs
            col = _shade_tri(p0, p3, p2, base_rgb, ambient=ambient, diffuse=1.0 - ambient) if shade else base_rgb
            polys.append([(p0, (u0, v0), col), (p1, (u1, v0), col), (p2, (u1, v1), col), (p3, (u0, v1), col)])
    return polys


def lathe_y(profile, segs=12, shade=True, base_rgb=(1.0, 1.0, 1.0), ambient=0.60):
    """Build a 3D mesh revolved around the Y axis. profile: [(y, r, v_uv)]."""
    rings = []
    for y, r, vv in profile:
        ring = [(r * math.cos(2.0 * math.pi * i / segs), y, r * math.sin(2.0 * math.pi * i / segs)) for i in range(segs)]
        rings.append((ring, vv))
    polys = []
    for k in range(len(rings) - 1):
        r0, v0 = rings[k]
        r1, v1 = rings[k + 1]
        for i in range(segs):
            j = (i + 1) % segs
            p0, p1, p2, p3 = r0[i], r0[j], r1[j], r1[i]
            u0, u1 = i / segs, (i + 1) / segs
            col = _shade_tri(p0, p1, p2, base_rgb, ambient=ambient, diffuse=1.0 - ambient) if shade else base_rgb
            polys.append([(p0, (u0, v0), col), (p1, (u1, v0), col), (p2, (u1, v1), col), (p3, (u0, v1), col)])
    return polys


# ============================================================================
# 1. GOOSE THE CAT (eff10987001.pac)
# ============================================================================

# 16-color Abyssinian fawn-tan / warm ginger / ivory belly / pink ears / golden-green eyes palette
COAT = [
    (61, 43, 43), (99, 69, 54), (132, 97, 72), (155, 118, 90),
    (170, 136, 104), (184, 150, 116), (196, 166, 130), (214, 182, 145),
    (224, 193, 156), (232, 202, 167), (241, 215, 182), (249, 229, 199),
    (255, 238, 207), (255, 247, 227), (255, 253, 241), (255, 255, 255),
]
FACE = [
    (33, 19, 22), (83, 46, 38), (124, 86, 64), (167, 126, 94),
    (191, 153, 115), (213, 178, 139), (232, 201, 166), (248, 223, 192),
    (255, 241, 212), (217, 119, 115), (255, 175, 158), (141, 66, 68),
    (44, 94, 60), (133, 191, 65), (221, 244, 142), (255, 255, 249),
]


def _paint16(name, size, palette, shader):
    indices = []
    for y in range(size):
        for x in range(size):
            colours = [palette[shader((x + (i + .5) / 4) / size, (y + (j + .5) / 4) / size)]
                       for j in range(4) for i in range(4)]
            rgb = tuple(sum(c) / 16 for c in zip(*colours))
            indices.append(min(range(16), key=lambda k: math.dist(rgb, palette[k])))
    return pltt16_texture(name, size, size, indices, palette)


def cat_coat_texture():
    def fur(u, v):
        if v > .84:
            if u < .25:
                return 2 if v > .94 else 5
            return 13 if v > .91 else 11
        tufts = math.sin(19*v + 3*u) + .45 * math.sin(42*v - 7*u)
        band = u + .026 * tufts
        if u < .23 and v > .50:
            return 3 if math.sin(83*v) > .35 else 6
        if band < .10:
            return 2 if band < .05 else 3
        if band < .25 + .09 * max(0, math.cos(26*v - 8*u)):
            return 4
        if u > .87 and .72 < v < .84:
            crease = abs(v - .80 + .28*(1-u))
            if crease < .014:
                return 7 if u > .96 else 9
            return 11 if v > .805 else 13
        if band > .70:
            return 12 if band > .83 else 10
        if band > .62 + .045*math.sin(40*v):
            return 6
        rim = math.exp(-((band - .43 - .05*math.sin(10*v)) / .13)**2)
        return round(5 + 3*rim + .7*math.sin(18*v - 5*u))
    return _paint16("goose_coat", 64, COAT, fur)


def cat_face_texture(relaxed=False):
    def face(u, v):
        x = abs(u - .5)
        if v < .065:
            return (4, 2, 9, 10)[min(3, int(u*4))]
        if .57 < v < .655 and x < .075 - .64*(v-.57):
            return 10 if v < .60 else 11
        if .64 < v < .721 and x < .013:
            return 1
        if x < .114 and abs(v - .70 - .038*math.sin(27*x)) < .014:
            return 1
        if x < .085 and .735 < v < .773 - 5*x*x:
            return 9
        dx = x - .217
        dy = v - .415 + .31*dx
        if relaxed and abs(dx) < .17 and abs(dy) < .106:
            if abs(dx) < .145 and abs(dy - .018 + 2.1*dx*dx) < .019:
                return 0
            return 5 if dy < .025 else 7
        eye = (abs(dx)/.135)**1.55 + (dy/.087)**2
        if eye < 1.12 or (.27 < x < .36 and abs(dy+.057) < (.36-x)*.24):
            if eye > .81 or dy < -.047:
                return 0
            if math.hypot(u - (.317 if u < .5 else .751), dy+.031) < .029:
                return 15
            if math.hypot(abs(u-.455)-.217, dy-.036) < .014:
                return 15
            if ((dx+.012)/.034)**2 + (dy/.087)**2 < 1:
                return 0
            return 12 if dy < -.008 else (13 if dy < .047 else 14)
        if eye < 1.68:
            return 7 if dy < 0 else 8
        if .19 < x < .435:
            for i in range(3):
                if abs(v - (.61 + .051*i + (x-.19)*(.21*i-.18))) < .011 - .027*(x-.19):
                    return 2
        if .11 < x < .205 and .6 < v < .71 and math.hypot((x-.115) % .046 - .023, (v-.60) % .047 - .024) < .012:
            return 3
        if v > .605 + .15*x - .039*math.cos(17*x):
            return 8 if x < .26 and v < .79 else 7
        if v < .32 - .40*x and (abs(x - .047 - .25*(.28-v)) < .018 or abs(x-.18+.26*v) < .014):
            return 3
        if x > .33 and abs(v - .53 + (x-.33)*.46) < .022:
            return 3
        if v < .23 + .055*math.cos(19*x):
            return 4 if v < .16 else 5
        return 7 if x < .056 or v > .55 else 5
    return _paint16("resting_eyes" if relaxed else "goose_face", 64, FACE, face)


CHEST_PROFILE = [
    (-4.05, .52, .70, .36, .06), (-3.54, 1.10, 1.38, .23, .12),
    (-3.05, 1.38, 1.76, .06, .18), (-2.55, 1.43, 1.87, .06, .23),
    (-1.84, 1.54, 1.90, .10, .30), (-1.06, 1.48, 1.74, .22, .37),
    (-.45, 1.27, 1.42, .38, .42), (.12, .87, .99, .48, .47),
    (.48, 0, 0, .53, .50),
]
WAIST_PROFILE = [
    (-1.24, .64, .82, .04, .33), (-.96, 1.32, 1.50, .10, .37),
    (-.62, 1.25, 1.43, .22, .43), (-.33, 1.17, 1.30, .26, .48),
    (-.06, 1.26, 1.38, .07, .54), (.24, .81, .92, -.02, .58),
]
HAUNCH_PROFILE = [
    (.32, 0, 0, .46, .48), (.87, .87, .99, .46, .52),
    (1.55, 1.31, 1.40, .36, .57), (2.25, 1.49, 1.64, .33, .63),
    (2.94, 1.59, 1.79, .25, .69), (3.58, 1.55, 1.64, .19, .74),
    (4.07, 1.26, 1.41, .13, .78), (4.27, 1.06, 1.27, .12, .80), (4.46, .85, 1.06, .12, .81),
    (4.73, .40, .56, .13, .84), (4.81, 0, 0, .13, .85),
]


def inner_hip(x, z):
    return math.exp(-((z-4.10)/.64)**2) * (.16*math.exp(-(x/.32)**2) - .13*math.exp(-((abs(x)-.58)/.28)**2))


def torso_mesh(profile, shoulder=False):
    def contour(point):
        x, y, z = point
        blade = math.exp(-((z+2.9)/.63)**2) if shoulder else math.exp(-((z-3.05)/.82)**2)
        ridge = math.exp(-((abs(x)-.92)/.45)**2)
        width = 1 + .14*blade*math.exp(-((y-.60)/.88)**2) - .19*clamp01(-y/1.7)
        if not shoulder and y < -.38:
            y += inner_hip(x, z)
        return x*width, y + .20*blade*ridge*clamp01(y), z

    return [[(contour(p), uv, color) for p, uv, color in face] for face in lathe_z(profile, ambient=.80)]


def under_tail(sweep):
    def underside(ring):
        z, _, radius, center, _ = ring
        return [0., center - radius + inner_hip(0., z), z]

    if sweep < .5:
        return lerp3(underside(HAUNCH_PROFILE[8]), underside(HAUNCH_PROFILE[7]), 2*sweep)
    return lerp3(underside(HAUNCH_PROFILE[7]), underside(HAUNCH_PROFILE[6]), 2*sweep - 1)


def build_neck_mesh():
    return lathe_z([
        (-1.14, .74, .79, .05, .02),
        (-.80, 1.08, 1.09, .05, .06),
        (-.46, 1.23, 1.38, .03, .10),
        (-.12, 1.40, 1.56, .00, .15),
        (.14, 1.23, 1.39, .00, .19),
    ], segs=10, ambient=.80)


def build_cat_head_mesh():
    rings = []
    for z, rx, ry, cy in [(1.97, 0, 0, .1), (1.55, 1.55, 1.50, .12), (.55, 2.09, 1.85, .10),
                          (-.62, 2.14, 1.94, .06), (-1.57, 1.66, 1.57, -.08),
                          (-2.15, 1.02, .93, -.36), (-2.56, .46, .38, -.51), (-2.68, 0, 0, -.53)]:
        rings.append([(rx*math.sin(i*math.pi/6)*(1+.36*min(0., math.cos(i*math.pi/6))), cy+ry*math.cos(i*math.pi/6), z) for i in range(12)])

    polys = []
    for k, (back, front) in enumerate(zip(rings, rings[1:])):
        for i in range(12):
            j = (i + 1) % 12
            points = [back[i], back[j], front[j], front[i]]
            if k == 0:
                points.pop(1)
            if k == len(rings)-2:
                points.pop()
            def uv(point):
                x, y, z = point
                if k < 2:
                    return (.125, .03)
                if z > .25:
                    return (.016 if i < 6 else .984, .39)
                return (clamp01(.5 - x / 4.28), max(.09, min(.95, .46 - y / 3.72)))
            light = .91 if k >= 3 else .77 + .09*points[0][1]
            polys.append([(p, uv(p), (light,)*3) for p in points])
    return polys


def cat_ear(side):
    a, b, c = (side*.93, -.46, .23), (-side*.86, .26, -.04), (0, -.32, 1.18)
    tip = (side*1.59, 1.79, -.36)
    outer = (.125, .03)
    dark = (.375, .03)
    ear = [_tri(p, q, tip, outer, outer, dark, (.93,)*3) for p, q in ((a,b),(b,c),(c,a))]
    ear.append(_tri((side*.84, -.26, -.03), (-side*.50, .32, -.26), (side*1.34, 1.52, -.46),
                    (.625, .03), (.875, .03), (.625, .03), (1,)*3))
    return ear


def build_cat_leg_mesh(hind, lower):
    segs = 7
    if lower:
        offset = -.90 if hind else -.25
        length = 2.20 if hind else 2.05
        spec = [
            (.32, .20, .21, .00, .52), (.03, .44, .45, .00, .57),
            (-.84, .35, .39, .39*offset, .72),
            ( .56-length, .36, .43, .73*offset, .81),
            ( .29-length, .46, .61, offset, .92),
            ( .05-length, .34, .48, offset, .98),
            (-.03-length, .08, .14, offset, .99),
        ]
    elif hind:
        spec = [
            (.85, .20, .30, -.06, .12), (.40, .66, .89, .01, .16),
            (-.35, .81, 1.05, .12, .22), (-1.15, .68, .84, .32, .36),
            (-2.04, .48, .57, .51, .49), (-2.45, .43, .45, .55, .57),
            (-2.77, .16, .17, .55, .61),
        ]
    else:
        spec = [
            (.72, .19, .28, .00, .14), (.26, .59, .72, .01, .21),
            (-.52, .63, .74, -.05, .28), (-1.55, .45, .54, -.14, .41),
            (-2.55, .42, .46, -.20, .57), (-2.89, .17, .18, -.20, .60),
        ]
    rings = []
    for y, rx, rz, cz, vv in spec:
        ring = [(rx * math.cos(2 * math.pi * i / segs), y, cz + rz * math.sin(2 * math.pi * i / segs)) for i in range(segs)]
        rings.append((ring, vv))
    polys = []
    for k in range(len(rings) - 1):
        r0, v0 = rings[k]
        r1, v1 = rings[k + 1]
        for i in range(segs):
            j = (i + 1) % segs
            p0, p1, p2, p3 = r0[i], r0[j], r1[j], r1[i]
            u0 = .42 + .36 * (v0 > .85)
            u1 = .42 + .36 * (v1 > .85)
            col = _shade_tri(p0, p1, p2, ambient=.77, diffuse=.23)
            polys.append([(p0, (u0, v0), col), (p1, (u0, v0), col), (p2, (u1, v1), col), (p3, (u1, v1), col)])
    return polys


def build_cat_tail_mesh(tip):
    """Long slender Abyssinian tail sticking out along +Z from (0,0,0) with graceful slight upward curve
    and darker taupe tip! Length ~7.6 units."""
    segs = 8
    spec = [
        # (z, rx, ry, cy, u_uv, v_uv)
        (0.0, 0.62, 0.62, 0.00, 0.20, 0.50),
        (1.4, 0.54, 0.54, 0.18, 0.18, 0.56),
        (3.0, 0.48, 0.48, 0.52, 0.16, 0.64),
        (4.6, 0.42, 0.42, 1.05, 0.14, 0.74),
        (6.2, 0.36, 0.36, 1.75, 0.10, 0.88),
        (7.5, 0.24, 0.24, 2.35, 0.08, 0.96),
        (7.9, 0.06, 0.06, 2.52, 0.06, 0.99),
    ]
    spec = [(z, .71*rx, .71*ry, cy, u, v) for z, rx, ry, cy, u, v in spec]
    if tip:
        spec = [(z-4.6, rx, ry, cy-1.05, u, v) for z, rx, ry, cy, u, v in spec[3:]]
        spec.insert(0, (-.28, .24, .24, -.1, .14, .74))
    else:
        spec = spec[:4] + [(4.88, .21, .21, 1.15, .14, .74)]
    rings = []
    for z, rx, ry, cy, uu, vv in spec:
        ring = [(rx * math.sin(2 * math.pi * i / segs), cy + ry * math.cos(2 * math.pi * i / segs), z) for i in range(segs)]
        rings.append((ring, uu, vv))
    polys = []
    for k in range(len(rings) - 1):
        r0, u0, v0 = rings[k]
        r1, u1, v1 = rings[k + 1]
        for i in range(segs):
            j = (i + 1) % segs
            p0, p1, p2, p3 = r0[i], r0[j], r1[j], r1[i]
            col = _shade_tri(p0, p3, p2, ambient=.77, diffuse=.23)
            polys.append([(p0, (u0, v0), col), (p1, (u0, v0), col), (p2, (u1, v1), col), (p3, (u1, v1), col)])
    return polys


def smoke_wisp_texture():
    """32x32 A5I3 cheeky curling gunsmoke wisp for the aftermath gag."""
    pal = [
        (140, 146, 154), (168, 174, 182), (192, 198, 204), (212, 218, 224),
        (228, 234, 238), (240, 244, 248), (248, 250, 252), (255, 255, 255),
    ]

    def shader(u, v):
        t = (v + 1.0) * 0.5  # 0=bottom, 1=top
        cx = 0.24 * math.sin(t * math.pi * 2.4)
        w = 0.14 + 0.26 * t
        d = abs(u - cx) / max(0.05, w)
        if d >= 1.0 or abs(v) >= 0.94:
            return 0.0, 0.0
        n = fbm(u, v, seed=113, freq_x=4, freq_y=4, octaves=2)
        env = math.sin(math.pi * t) ** 0.7
        a = clamp01((1.0 - d * d) * env * (0.65 + 0.5 * n))
        return clamp01(0.35 + 0.65 * (1.0 - d)), a * 0.85

    idx, alp = paint_a5i3((32, 32), shader, samples=3, max_alpha=24)
    return em.texture("cat_smoke", 32, 32, idx, alp, pal)


def build_cat_tongue_mesh():
    pink = (.625, .03)
    light = (.875, .03)
    rings = [(.32, 0., 0.), (.36, -.30, -.53), (.27, -.21, -.85), (.13, 0., -1.)]
    faces = []
    for (w, y, z), (tip, ty, tz) in zip(rings, rings[1:]):
        faces.append(_quad((-w, y, z), (w, y, z), (tip, ty, tz), (-tip, ty, tz),
                           pink, pink, light, light, rgb=(1., 1., 1.)))
    return faces


def build_cat_pac_nsbmd():
    parts = []

    # Shared polygon IDs suppress DS edge marking at the joints.
    def part(name, mesh, texture="goose_coat", outline=1):
        parts.append({"name": name, "texture": texture, "polygons": mesh, "alpha": 31,
                      "cull": "none", "depthUpdate": True, "polyId": outline})

    part("cat_body", torso_mesh(CHEST_PROFILE, True))
    part("cat_haunch", torso_mesh(HAUNCH_PROFILE))
    part("cat_waist", lathe_z(WAIST_PROFILE, ambient=.80))
    part("cat_neck", build_neck_mesh())
    head = build_cat_head_mesh()
    part("cat_head", head, "goose_face", 2)
    lids = [[((x*1.015, y*1.015, z-.035), uv, rgb) for (x, y, z), uv, rgb in face]
            for face in head if any(.285 < uv[1] < .545 and .08 < uv[0] < .92 for _, uv, _ in face)]
    part("cat_lids", lids, "resting_eyes", 2)
    part("cat_tongue", build_cat_tongue_mesh(), "goose_face", 3)
    for side, sign in (("l", 1), ("r", -1)):
        part("cat_ear_"+side, cat_ear(sign), "goose_face", 2)
        for pair, group in (("f", 5), ("b", 7)):
            outline = group + (side == "r")
            part("cat_leg_"+pair+side, build_cat_leg_mesh(pair == "b", False), outline=outline)
            part("cat_paw_"+pair+side, build_cat_leg_mesh(pair == "b", True), outline=outline)
    part("cat_tail", build_cat_tail_mesh(False), outline=9)
    part("cat_tuft", build_cat_tail_mesh(True), outline=9)
    coverage = [round(31*clamp01((1 - ((x-7.5)**2 + (y-7.5)**2)/58)*3)) for y in range(16) for x in range(16)]
    shade = em.texture("cat_shadow", 16, 16, [0]*256, coverage, [(19, 30, 14)]*8)
    parts.append({"name": "cat_shadow", "texture": "cat_shadow", "polygons": billboard_quad(5.1, 3.6),
                  "alpha": 13, "cull": "none", "polyId": 19})
    parts.append({"name": "cat_smoke", "texture": "cat_smoke", "polygons": billboard_quad(2.8, 4.6),
                  "alpha": 24, "cull": "none", "polyId": 20})
    return em.build("goose_cat", parts, [cat_coat_texture(), cat_face_texture(), cat_face_texture(True), shade, smoke_wisp_texture()])

# ============================================================================
# 2. SHOTGUN SHELL, WIND CHARGE & MUZZLE BLAST (eff10987002.pac)
# ============================================================================

SHELL_PAL = [
    (46, 12, 12),    # 0: deep dark crimson crease
    (112, 18, 18),   # 1: dark red shotgun hull
    (168, 26, 24),   # 2: classic shotgun shell red
    (216, 42, 34),   # 3: bright crimson hull
    (246, 86, 64),   # 4: glossy red highlight
    (255, 178, 152), # 5: specular red shine
    (74, 52, 14),    # 6: dark brass shadow
    (138, 102, 26),  # 7: rich antique brass
    (194, 152, 42),  # 8: polished brass base
    (234, 198, 74),  # 9: bright gold-brass gleam
    (255, 236, 142), # 10: specular brass highlight
    (255, 252, 224), # 11: blinding metallic glint
    (28, 134, 118),  # 12: wind-rune band teal
    (82, 226, 192),  # 13: glowing emerald wind band
    (196, 255, 236), # 14: bright wind glow
    (255, 255, 255), # 15: white core
]

WIND_PAL = [
    (10, 92, 116),
    (22, 148, 168),
    (46, 202, 198),
    (48, 227, 172),
    (76, 247, 181),
    (111, 255, 217),
    (188, 255, 234),
    (255, 255, 255),
]

MUZZLE_PAL = [
    (184, 42, 8),
    (228, 86, 14),
    (248, 138, 24),
    (255, 186, 46),
    (255, 224, 96),
    (255, 244, 168),
    (255, 252, 220),
    (255, 255, 255),
]


def shell_texture():
    def enamel(u, v):
        shine = .5 + .5*math.cos(2*math.pi*(u-.29))
        glint = abs(u-.28) < .025 or abs(u-.64) < .014
        if v < .34:
            if .073 < v < .112 or v > .313:
                return 6
            if glint or .11 < v < .144:
                return 11
            return 7 + round(3*shine**2)
        if v < .42:
            return 14 if glint else 12 + round(shine)
        if v < .45 or .755 < v < .78:
            return 1
        if glint and .47 < v < .84:
            return 5
        return 1 + round(shine * (2 if u*12 % 1 < .17 else 3))
    return _paint16("shell_tex", 32, SHELL_PAL, enamel)

def build_shell_mesh(length=5.6, radius=1.55):
    """Chunky oversized 3D shotgun/artillery shell pointing along +Z (origin at center)."""
    hl = length * 0.5
    profile = [
        (-hl,         0.08,         0.08,         0.0, 0.00),
        (-hl,         radius * 1.12, radius * 1.12, 0.0, 0.04),  # brass rim flange!
        (-hl + 0.35,  radius * 1.12, radius * 1.12, 0.0, 0.10),
        (-hl + 0.45,  radius * 1.00, radius * 1.00, 0.0, 0.14),  # brass body
        (-hl + 1.55,  radius * 1.00, radius * 1.00, 0.0, 0.36),  # emerald band
        (-hl + 1.85,  radius * 1.02, radius * 1.02, 0.0, 0.42),  # red hull start
        ( hl - 1.20,  radius * 1.00, radius * 1.00, 0.0, 0.76),  # red hull front
        ( hl - 0.45,  radius * 0.76, radius * 0.76, 0.0, 0.88),  # rounded nose cone
        ( hl,         0.06,         0.06,         0.0, 0.99),  # nose tip
    ]
    return lathe_z(profile, segs=12, u_mode="wrap", shade=True, ambient=0.68)


def wind_ring_texture():
    def shader(u, v):
        r = math.hypot(u, v)
        if r >= 0.96 or r < 0.34:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        ring = math.exp(-((r - 0.68) / 0.15) ** 2)
        streaks = 0.62 + 0.38 * math.sin(ang * 7.0 + r * 5.0)
        a = clamp01(ring * streaks) * clamp01((0.96 - r) / 0.10)
        if a < 0.05:
            return 0.0, 0.0
        return clamp01(0.30 + 0.70 * ring), a

    idx, alp = paint_a5i3((32, 32), shader, samples=3, max_alpha=28)
    return em.texture("wind_ring", 32, 32, idx, alp, WIND_PAL)


def wind_cone_texture():
    def shader(u, v):
        # v in [-1..1]: -1=tail tip, +1=nose; u wraps around cone
        t = (v + 1.0) * 0.5
        if t <= 0.04 or t >= 0.96:
            return 0.0, 0.0
        n = fbm(u, v, seed=53, freq_x=6, freq_y=4, octaves=2)
        streak = (0.5 + 0.5 * math.sin((u * 6.0 + t * 3.5) * math.pi)) ** 1.4
        env = math.sin(math.pi * t) ** 0.75
        a = clamp01(env * (0.45 + 0.55 * streak) * (0.75 + 0.35 * n))
        return clamp01(0.32 + 0.68 * streak * env), a

    idx, alp = paint_a5i3((32, 32), shader, samples=3, max_alpha=26)
    return em.texture("wind_cone", 32, 32, idx, alp, WIND_PAL)


def muzzle_star_texture():
    def shader(u, v):
        r = math.hypot(u, v)
        if r >= 0.96:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        spikes = (0.5 + 0.5 * math.cos(ang * 10.0)) ** 2.2
        spikes2 = (0.5 + 0.5 * math.cos(ang * 5.0 + 0.4)) ** 3.0
        reach = 0.38 + 0.44 * spikes + 0.16 * spikes2
        core = math.exp(-((r / 0.32) ** 2))
        ray = clamp01(1.0 - r / max(0.08, reach))
        a = clamp01(max(core, ray ** 0.85)) * clamp01((0.96 - r) / 0.08)
        if a < 0.05:
            return 0.0, 0.0
        return clamp01(0.28 + 0.72 * max(core, ray ** 1.4)), a

    idx, alp = paint_a5i3((64, 64), shader, samples=3, max_alpha=30)
    return em.texture("muzzle_star", 64, 64, idx, alp, MUZZLE_PAL)


def crosshair_texture():
    def shader(u, v):
        r = math.hypot(u, v)
        if r >= 0.94:
            return 0.0, 0.0
        ring1 = math.exp(-((r - 0.66) / 0.065) ** 2)
        ring2 = math.exp(-((r - 0.24) / 0.045) ** 2)
        tick_h = math.exp(-((v / 0.045) ** 2)) * (1.0 if 0.34 < abs(u) < 0.88 else 0.0)
        tick_v = math.exp(-((u / 0.045) ** 2)) * (1.0 if 0.34 < abs(v) < 0.88 else 0.0)
        val = max(ring1, ring2, tick_h, tick_v)
        if val < 0.08:
            return 0.0, 0.0
        return clamp01(0.50 + 0.50 * val), clamp01(val)

    idx, alp = paint_a5i3((32, 32), shader, samples=3, max_alpha=29)
    return em.texture("crosshair", 32, 32, idx, alp, WIND_PAL)


def build_cone_mesh(z0, z1, r0, r1, segs=12):
    profile = [
        (z0, r0, r0, 0.0, 0.05),
        ((z0 + z1) * 0.5, (r0 + r1) * 0.55, (r0 + r1) * 0.55, 0.0, 0.50),
        (z1, r1, r1, 0.0, 0.95),
    ]
    return lathe_z(profile, segs=segs, u_mode="wrap", shade=False, base_rgb=(1.0, 1.0, 1.0))


TURF_VELOCITIES = ((16, 87, 45), (-28, 74, 36), (23, 101, -48), (-18, 82, -43))


def build_shell_pac_nsbmd():
    sh_tex = shell_texture()
    wr_tex = wind_ring_texture()
    wc_tex = wind_cone_texture()
    ms_tex = muzzle_star_texture()
    ch_tex = crosshair_texture()

    parts = [
        {"name": "shell_body",      "texture": "shell_tex",   "polygons": build_shell_mesh(3.1, 0.78),    "alpha": 31, "cull": "none", "depthUpdate": True, "polyId": 8},
        {"name": "shell_jacket",    "texture": "wind_cone",   "polygons": build_cone_mesh(-6.2, 2.4, 2.2, 0.22), "alpha": 25, "cull": "none", "polyId": 10},
        {"name": "shell_wake1",     "texture": "wind_ring",   "polygons": billboard_quad(3.2, 3.2),       "alpha": 25, "cull": "none", "polyId": 11},
        {"name": "shell_wake2",     "texture": "wind_ring",   "polygons": billboard_quad(3.2, 3.2),       "alpha": 25, "cull": "none", "polyId": 12},
        {"name": "shell_wake3",     "texture": "wind_ring",   "polygons": billboard_quad(3.2, 3.2),       "alpha": 25, "cull": "none", "polyId": 13},
        {"name": "muzzle_star",     "texture": "muzzle_star", "polygons": billboard_quad(7.8, 7.8),       "alpha": 30, "cull": "none", "polyId": 14},
        {"name": "muzzle_cone",     "texture": "wind_cone",   "polygons": build_cone_mesh(0.0, 15.0, 1.2, 6.4), "alpha": 27, "cull": "none", "polyId": 15},
        {"name": "charge_ring1",    "texture": "wind_ring",   "polygons": billboard_quad(5.2, 5.2),       "alpha": 25, "cull": "none", "polyId": 16},
        {"name": "charge_ring2",    "texture": "wind_ring",   "polygons": billboard_quad(5.2, 5.2),       "alpha": 25, "cull": "none", "polyId": 17},
        {"name": "crosshair",       "texture": "crosshair",   "polygons": billboard_quad(6.2, 6.2),       "alpha": 28, "cull": "none", "polyId": 18},
        {"name": "sb_streak1",      "texture": "wind_cone",   "polygons": build_cone_mesh(-12.0, 3.2, 4.6, 0.4), "alpha": 26, "cull": "none", "polyId": 19},
        {"name": "sb_streak2",      "texture": "wind_ring",   "polygons": billboard_quad(5.6, 5.6),       "alpha": 25, "cull": "none", "polyId": 21},
        {"name": "wind_blast_ring", "texture": "wind_ring",   "polygons": ground_disc(5.0, 26.0, 18, 0.0, uv_radial=False), "alpha": 27, "cull": "none", "polyId": 22},
    ]
    for i in range(len(TURF_VELOCITIES)):
        parts.append({"name": f"turf_{i}", "texture": "turf_clod", "polygons": build_clod_mesh(1.25, .8, 1.1),
                      "alpha": 31, "cull": "none", "depthUpdate": True, "polyId": 23 + i})
    return em.build("goose_shell", parts, [sh_tex, wr_tex, wc_tex, ms_tex, ch_tex, turf_clod_texture()])


# ============================================================================
# 3. APOCALYPTIC COMEDIC EXPLOSION & DEBRIS (eff10987003.pac)
# ============================================================================

FIRE_PAL = [
    (112, 12, 4),
    (178, 30, 6),
    (226, 68, 10),
    (252, 118, 16),
    (255, 174, 34),
    (255, 222, 86),
    (255, 246, 174),
    (255, 255, 248),
]

# Dramatic fiery-lit anime mushroom cloud palette: deep charred charcoal shadows ->
# blazing fiery orange-amber underglow -> warm billowing smoke highlights!
MUSH_PAL = [
    (44, 20, 16),
    (96, 36, 18),
    (168, 64, 20),
    (224, 108, 28),
    (248, 158, 58),
    (252, 202, 116),
    (248, 228, 188),
    (255, 248, 232),
]

SMOKE_PAL = [
    (38, 30, 32),
    (74, 54, 48),
    (122, 82, 62),
    (174, 118, 82),
    (214, 162, 114),
    (236, 202, 160),
    (248, 230, 206),
    (255, 250, 240),
]

TURF_PAL = [
    (20, 14, 10),    # 0: scorched charcoal
    (46, 32, 20),    # 1: dark soil
    (78, 54, 32),    # 2: upturned earth
    (112, 80, 48),   # 3: warm dirt clod
    (144, 108, 68),  # 4: dry soil highlight
    (26, 78, 24),    # 5: dark stadium grass
    (48, 122, 34),   # 6: pitch grass green
    (82, 166, 48),   # 7: bright grass blade
    (122, 196, 74),  # 8: sunlit turf edge
    (90, 90, 86),    # 9: stone pebble dark
    (138, 136, 128), # 10: stone mid
    (184, 180, 170), # 11: stone highlight
    (220, 110, 24),  # 12: glowing ember edge
    (255, 188, 60),  # 13: hot ember spark
    (62, 188, 166),  # 14: wind glow
    (240, 255, 248), # 15: bright spark
]


def _billows(u, v):
    light = 0.
    for row, count in enumerate((6, 7, 5, 6)):
        phase = (u + 1) * count * .5 + row * .39
        x = (phase + .5) % 1 - .5
        y = v + .77 - row * .5 + .10*math.cos(phase*math.tau*2/count)
        light = max(light, 1 - 2.7*x*x - 5.8*y*y)
    return light


def fireball_texture():
    def shader(u, v):
        glow = _billows(u, v)
        heat = fbm(u, v, seed=101, freq_x=6, freq_y=5, octaves=3)
        return clamp01(.04 + .60*glow + .85*(heat-.28) + .14*(1-v)), .97

    idx, alp = paint_a5i3((64, 64), shader, samples=3, max_alpha=30)
    return em.texture("exp_fire", 64, 64, idx, alp, FIRE_PAL)


def mushroom_cloud_texture():
    def shader(u, v):
        grain = fbm(u, v, seed=211, freq_x=5, freq_y=4, octaves=3) - .5
        puff = _billows(u, v + .25*grain)
        heat = .02 + .62*puff + .58*grain + .20*(1+v)
        return clamp01(heat), .98

    idx, alp = paint_a5i3((64, 64), shader, samples=3, max_alpha=30)
    return em.texture("exp_mush", 64, 64, idx, alp, MUSH_PAL)

def smoke_puff_texture():
    """32x32 A5I3 chunky round cartoon/anime billowing smoke puff (zero box edge!)."""
    def shader(u, v):
        r = math.hypot(u, v)
        if r >= 0.94:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        lobe = 0.72 + 0.14 * math.sin(ang * 5.0 + 0.6) + 0.08 * math.cos(ang * 3.0)
        d = r / lobe
        if d >= 1.0:
            return 0.0, 0.0
        n = fbm(u, v, seed=83, freq_x=4, freq_y=4, octaves=2)
        a = clamp01(((1.0 - d * d) ** 0.75) * (0.82 + 0.24 * n)) * clamp01((0.94 - r) / 0.12)
        # Top-left bright anime rim lighting, darker charred underside!
        lit = clamp01(0.45 + 0.35 * (v * 0.7 - u * 0.4) + 0.22 * (1.0 - d) + 0.18 * (n - 0.5))
        return lit, a

    idx, alp = paint_a5i3((32, 32), shader, samples=3, max_alpha=28)
    return em.texture("exp_puff", 32, 32, idx, alp, SMOKE_PAL)


def crater_texture():
    """64x64 A5I3 scorched comic blast crater & radiating scorch marks on the turf."""
    def shader(u, v):
        r = math.hypot(u, v)
        if r >= 0.95:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        n = fbm(u, v, seed=173, freq_x=6, freq_y=6, octaves=2)
        rays = (0.5 + 0.5 * math.sin(ang * 13.0 + (n - 0.5) * 3.0)) ** 2.2
        core = clamp01(1.0 - r / 0.58)
        rim = math.exp(-((r - 0.64) / 0.14) ** 2) * (0.6 + 0.4 * rays)
        a = clamp01(max(core * 0.92, rim * 0.85, rays * clamp01(1.0 - r / 0.92) * 0.55)) * clamp01((0.95 - r) / 0.10)
        if a < 0.05:
            return 0.0, 0.0
        # Dark charred center (heat ~0.05..0.25), warm scorched dirt rim (~0.45)
        heat = clamp01(0.06 + 0.38 * rim + 0.12 * n)
        return heat, a

    idx, alp = paint_a5i3((64, 64), shader, samples=2, max_alpha=27)
    return em.texture("exp_crater", 64, 64, idx, alp, SMOKE_PAL)


def turf_clod_texture():
    """32x32 PLTT16 upturned stadium dirt clod with green pitch grass on top."""
    w, h = 32, 32
    indices = []
    for y in range(h):
        v = y / (h - 1)
        for x in range(w):
            u = x / (w - 1)
            n = fbm(u * 2 - 1, v * 2 - 1, seed=97, freq_x=5, freq_y=5, octaves=2)
            if v < 0.34 + 0.08 * (n - 0.5):
                indices.append(5 + min(3, int(n * 4)))
            else:
                indices.append(1 + min(3, int(n * 4)))
    return pltt16_texture("turf_clod", w, h, indices, TURF_PAL)


def build_sphere_mesh(radius=10.0, rings=7, segs=12, y_scale=1.0):
    profile = []
    for k in range(rings + 1):
        phi = -math.pi * 0.5 + math.pi * k / rings
        r = max(0.08, radius * math.cos(phi))
        y = radius * y_scale * math.sin(phi)
        profile.append((y, r, k / rings))
    return lathe_y(profile, segs=segs, shade=False, base_rgb=(1.0, 1.0, 1.0))


def build_mushroom_stem_mesh():
    """Churning thick explosion stem rising from y=0 to y=36."""
    profile = [
        ( 0.0, 15.5, 0.00),  # wide base skirt scouring the turf!
        ( 4.0, 10.2, 0.14),
        (12.0,  7.4, 0.38),
        (22.0,  6.8, 0.66),
        (31.0,  9.2, 0.88),
        (36.0, 13.5, 1.00),  # flares into mushroom cap!
    ]
    return lathe_y(profile, segs=12, shade=True, base_rgb=(1.0, 0.96, 0.90), ambient=0.72)


def build_mushroom_cap_mesh():
    """COLOSSAL boiling 3D cartoon/anime mushroom cloud dome (radius ~26, height ~22)!"""
    profile = [
        ( 0.0, 11.0, 0.00),  # inner throat under cap
        ( 2.0, 21.5, 0.14),  # overhanging fiery rim
        ( 6.5, 26.8, 0.34),  # widest bulging cloud equator!
        (12.5, 25.2, 0.58),  # upper billow
        (18.0, 19.2, 0.80),  # rounded crown shoulder
        (21.5, 10.5, 0.93),
        (22.8,  0.2, 1.00),  # dome apex
    ]
    return lathe_y(profile, segs=14, shade=True, base_rgb=(1.0, 0.97, 0.92), ambient=0.72)


def build_mushroom_collar_mesh():
    """Condensation / anime shock-collar torus hugging the stem!"""
    profile = [
        (-2.5, 11.5, 0.00),
        (-1.4, 17.5, 0.28),
        ( 0.0, 19.2, 0.50),
        ( 1.4, 17.2, 0.75),
        ( 2.5, 11.0, 1.00),
    ]
    return lathe_y(profile, segs=12, shade=False, base_rgb=(1.0, 1.0, 1.0))


def build_spike_crown_mesh():
    """12 spiky 3D radial anime explosion rays bursting in all directions!"""
    polys = []
    rng = random.Random(42)
    dirs = []
    for i in range(12):
        az = 2.0 * math.pi * i / 12.0 + rng.uniform(-0.1, 0.1)
        el = math.radians(14.0 + 38.0 * (i % 3) / 2.0)
        dirs.append((math.cos(el) * math.cos(az), math.sin(el), math.cos(el) * math.sin(az)))
    for d in dirs:
        d = unit(d)
        up = (0.0, 1.0, 0.0) if abs(d[1]) < 0.9 else (1.0, 0.0, 0.0)
        s1 = unit(cross(d, up))
        s2 = unit(cross(d, s1))
        length = 26.0
        base_r = 3.2
        tip = (d[0] * length, d[1] * length, d[2] * length)
        ring = [
            (s1[0] * base_r, s1[1] * base_r, s1[2] * base_r),
            (s2[0] * base_r, s2[1] * base_r, s2[2] * base_r),
            (-s1[0] * base_r, -s1[1] * base_r, -s1[2] * base_r),
            (-s2[0] * base_r, -s2[1] * base_r, -s2[2] * base_r),
        ]
        for k in range(4):
            a, b = ring[k], ring[(k + 1) % 4]
            polys.append([(a, (0.2, 0.9), (1.0, 0.95, 0.85)),
                          (b, (0.8, 0.9), (1.0, 0.95, 0.85)),
                          (tip, (0.5, 0.05), (1.0, 1.0, 0.92))])
    return polys


def build_clod_mesh(sx=2.2, sy=1.6, sz=2.0):
    """Chunky angular 3D turf/dirt clod."""
    pts = [
        (-sx,  sy, -sz), ( sx,  sy, -sz), ( sx,  sy,  sz), (-sx,  sy,  sz),
        (-sx * 0.85, -sy, -sz * 0.85), ( sx * 0.9, -sy, -sz * 0.8),
        ( sx * 0.8, -sy,  sz * 0.9), (-sx * 0.9, -sy,  sz * 0.85),
    ]
    faces = [
        (0, 1, 2, 3, (0.1, 0.05), (0.9, 0.25)),  # grassy top
        (4, 7, 6, 5, (0.1, 0.65), (0.9, 0.95)),  # dirt bottom
        (0, 3, 7, 4, (0.1, 0.20), (0.9, 0.90)),
        (1, 5, 6, 2, (0.1, 0.20), (0.9, 0.90)),
        (0, 4, 5, 1, (0.1, 0.20), (0.9, 0.90)),
        (3, 2, 6, 7, (0.1, 0.20), (0.9, 0.90)),
    ]
    polys = []
    for a, b, c, d, (u0, v0), (u1, v1) in faces:
        polys.append(_quad(pts[a], pts[b], pts[c], pts[d], (u0, v0), (u1, v0), (u1, v1), (u0, v1), ambient=0.62, diffuse=0.38))
    return polys


def build_explosion_pac_nsbmd():
    fire_tex = fireball_texture()
    mush_tex = mushroom_cloud_texture()
    puff_tex = smoke_puff_texture()
    star_tex = muzzle_star_texture()
    wring_tex = wind_ring_texture()
    crater_tex = crater_texture()
    clod_tex = turf_clod_texture()

    parts = [
        {"name": "hit_flash",    "texture": "muzzle_star", "polygons": billboard_quad(28.0, 28.0),    "alpha": 31, "cull": "none", "polyId": 22},
        {"name": "fire_core",    "texture": "exp_fire",    "polygons": build_sphere_mesh(16.0, 7, 12, 0.95), "alpha": 30, "cull": "none", "polyId": 23},
        {"name": "mush_stem",    "texture": "exp_mush",    "polygons": build_mushroom_stem_mesh(),    "alpha": 29, "cull": "none", "polyId": 24},
        {"name": "mush_cap",     "texture": "exp_mush",    "polygons": build_mushroom_cap_mesh(),     "alpha": 29, "cull": "none", "polyId": 25},
        {"name": "mush_collar",  "texture": "exp_puff",    "polygons": build_mushroom_collar_mesh(),  "alpha": 26, "cull": "none", "polyId": 26},
        {"name": "blast_ring1",  "texture": "exp_fire",    "polygons": ground_disc(8.0, 24.0, 18, 0.0), "alpha": 28, "cull": "none", "polyId": 27},
        {"name": "blast_ring2",  "texture": "wind_ring",   "polygons": ground_disc(6.0, 26.0, 18, 0.0, uv_radial=False), "alpha": 28, "cull": "none", "polyId": 28},
        {"name": "spike_burst",  "texture": "exp_fire",    "polygons": build_spike_crown_mesh(),      "alpha": 29, "cull": "none", "polyId": 29},
        {"name": "crater_ring",  "texture": "exp_crater",  "polygons": ground_disc(0.2, 26.0, 16, 0.0, uv_radial=False), "alpha": 26, "cull": "none", "polyId": 30},
    ]
    for i in range(1, 7):
        parts.append({"name": f"smoke_puff{i}", "texture": "exp_puff", "polygons": billboard_quad(12.5, 12.5), "alpha": 27, "cull": "none", "polyId": 30 + i})
    for i in range(1, 7):
        s = 1.0 + 0.25 * (i % 3)
        parts.append({"name": f"debris_{i}", "texture": "turf_clod", "polygons": build_clod_mesh(1.8 * s, 1.3 * s, 1.6 * s), "alpha": 31, "cull": "none", "depthUpdate": True, "polyId": 36 + i})

    return em.build("goose_boom", parts, [fire_tex, mush_tex, puff_tex, star_tex, wring_tex, crater_tex, clod_tex])


# ============================================================================

# 4. AUTHENTIC IE3 COMPOSITE SFX BANK (3D_9870.SEW)
# ============================================================================


def grooming_sound(rate, short):
    rng = random.Random(23 if short else 17)
    length = round(rate * (.21 if short else .29))
    samples = []
    brush = 0.
    for i in range(length):
        u = i / length
        brush += (.16 + .37*u)*(rng.uniform(-1., 1.) - brush)
        stroke = math.sin(math.pi * u)**1.5
        click = math.exp(-((u - .79)/.065)**2)
        chirp = math.sin(2*math.pi*i/rate*(720 + 365*u))
        samples.append(12200*brush*stroke + 2600*click*chirp)
    return dse_encode_adpcm(samples)


def shell_flight(rate, seconds):
    rng = random.Random(479)
    samples = []
    turbulence = wind = rumble = phase = spin = 0.
    for i in range(round(rate * seconds)):
        t = i / rate
        u = t / seconds
        approach = smooth((u - .29) / .67)
        spin += math.tau * (12 - 5*u) / rate
        phase += math.tau * (810 - 330*u + 510*approach + 18*math.sin(spin)) / rate
        turbulence += (.23 + .19*approach) * (rng.uniform(-1., 1.) - turbulence)
        wind += .52 * (turbulence - wind)
        rumble += .057 * (wind - rumble)
        whistle = math.sin(phase) + .24*math.sin(2*phase + spin)
        pressure = (.49 + .51*approach) * (1 + .09*math.sin(spin))
        envelope = smooth(t/.065) * smooth((seconds-t)/.024)
        samples.append(envelope * pressure * (wind - .55*rumble + .21*whistle))
    return dse_encode_adpcm(audio.normalise(samples, 19200))


def install_sound_bank(sound_dir, bank, names, flight_seconds):
    rate = 22050
    entries = audio._bank_entries(sound_dir)
    with (sound_dir / "sound.pkb").open("rb") as archive:
        def layer(source, index, speed, gain=1., delay=0., *, start=0., attack=.002, release=.09):
            raw = audio.ie3_wave(archive, entries, source, index, rate, speed)
            return raw[round(start*rate):], gain, round(delay*rate), attack, release

        def clip(seconds, velocity, *layers, room=0.):
            length = round(seconds*rate)
            mix = [0.] * length
            for samples, gain, offset, attack, release in layers:
                count = min(len(samples), length - offset)
                rise = max(1, round(attack*rate))
                fall = max(1, round(release*rate))
                for i in range(count):
                    envelope = smooth(i/rise) * smooth((count-1-i)/fall)
                    mix[offset+i] += samples[i] * gain * envelope
            if room:
                mix = audio.reverb(mix, rate, .55, room, damp=.52, tail=.16)
                mix = audio.fade_tail(mix, rate, .16)
            return dse_encode_adpcm(audio.normalise(mix, 21600)), rate, velocity

        cues = {
            "cock_back": clip(.21, 112, layer("0840", 2, .96)),
            "cock_fwd": clip(.34, 115, layer("0840", 3, 1.12, start=.084, release=.16),
                             layer("0840", 9, 1.06, .53, release=.065), room=.07),
            "aim_lock": clip(.39, 66, layer("0930", 6, 1.32, attack=.26, release=.12)),
            "cannon_fire": clip(.54, 119, layer("4050", 1, 1.19, .74, release=.08),
                                layer("0780", 1, .82, 1., .009, release=.42),
                                layer("0840", 1, 1.15, .66, .021, release=.43), room=.12),
            "shell_fly": (shell_flight(rate, flight_seconds), rate, 96),
            "explosion": clip(1.33, 115, layer("040", 324, 1., .84, .020, release=.65),
                              layer("021", 52, 1.16, .62, .054, attack=.018, release=.84), room=.18),
            "butt_thud": clip(.23, 83, layer("4270", 11, .87, release=.15)),
            "opp_splat": clip(.32, 95, layer("2680", 9, 1.04, release=.20), room=.08),
            "salute_ting": clip(.47, 83, layer("034", 338, 1.08, attack=.004, release=.32), room=.10),
            "groom_long": (grooming_sound(rate, False), rate, 101),
            "groom_short": (grooming_sound(rate, True), rate, 96),
        }
    audio.install_bank(sound_dir, bank, [(name, *cues[name]) for name in names])
