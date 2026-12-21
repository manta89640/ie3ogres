"""3D meshes, textures, palettes, and custom foley/anime SFX for グースキャノン (Goose Cannon).

Models & VFX across 3 compact DS effect pacs (<45 KB total VRAM):
  1. eff10987001 — Articulated 3D Goose the cat (opaque PLTT16 Abyssinian fawn coat + expressive
     anime DS face, dangling paws, flicking tail iron-sight, plus finale comic gunsmoke wisp).
  2. eff10987002 — Oversized red-and-brass shotgun/cannon shell (opaque PLTT16), emerald Wind
     propulsion jacket & Mach rings, muzzle-flash starburst/cone, charge vortex, crosshair reticle,
     and incoming Shoot-Block wind streak cones.
  3. eff10987003 — Over-the-top comedic destruction explosion: blinding hit-stop starburst,
     expanding 3D fireball dome, colossal 3D mushroom cloud stem/cap/collar, twin Wind+Fire shockwave
     rings, spiky blast crown, billowing anime smoke puffs, flying 3D turf clods, and scorched crater.
"""

import math
import random
import struct
import zlib
from pathlib import Path

from hissatsu_kit import clamp01, cross, dot, sub3, unit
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
        if band > .70:
            return 12 if band > .83 else 10
        if band > .62 + .045*math.sin(40*v):
            return 6
        rim = math.exp(-((band - .43 - .05*math.sin(10*v)) / .13)**2)
        return round(5 + 3*rim + .7*math.sin(18*v - 5*u))
    return _paint16("goose_coat", 64, COAT, fur)


def cat_face_texture():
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
        eye = (abs(dx)/.135)**1.55 + (dy/.073)**2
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
    return _paint16("goose_face", 64, FACE, face)


def build_cat_body_mesh(rear=False):
    # Overlap the two rounded profiles throughout the pump stroke.
    profile = [
        (-2.65, .10, .10, .1, .22), (-1.75, 1.65, 1.74, .10, .32),
        (-.10, 2.16, 2.20, .12, .48), (2.6, 2.24, 2.32, .22, .67),
        (4.1, 1.72, 1.8, .15, .76), (4.7, .85, .88, .10, .81),
        (4.85, 0, 0, .10, .82),
    ] if rear else [
        (-4.5, .15, .15, .35, .02), (-4.1, 1.35, 1.45, .35, .08),
        (-3.0, 2.05, 2.15, .15, .22), (-1.2, 2.22, 2.31, .10, .38),
        (.7, 2.17, 2.20, .14, .54), (1.85, 1.86, 1.82, .14, .60),
        (2.55, .10, .10, .14, .64),
    ]
    profile = [(z, .78*rx, .86*ry, cy, v) for z, rx, ry, cy, v in profile]
    return lathe_z(profile, segs=12, ambient=.78)


def build_cat_head_mesh():
    rings = []
    for z, rx, ry, cy in [(1.97, 0, 0, .1), (1.55, 1.55, 1.50, .12), (.55, 2.09, 1.85, .10),
                          (-.62, 2.14, 1.81, .02), (-1.57, 1.53, 1.38, -.14),
                          (-2.34, .91, .85, -.38), (-2.82, .40, .34, -.53), (-2.97, 0, 0, -.54)]:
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
    tip = (side*2.08, 1.94, -.38)
    outer = (.125, .03)
    dark = (.375, .03)
    ear = [_tri(p, q, tip, outer, outer, dark, (.93,)*3) for p, q in ((a,b),(b,c),(c,a))]
    ear.append(_tri((side*.84, -.26, -.03), (-side*.50, .32, -.26), (side*1.71, 1.69, -.46),
                    (.625, .03), (.875, .03), (.625, .03), (1,)*3))
    return ear

def build_cat_leg_mesh(bent, lower, radius=.48):
    """Slender feline leg dangling from (0,0,0) down to (0,-length,0) with rounded cream paw."""
    # Profile along Y: top hip -> knee/elbow -> slender ankle -> cute forward-poking paw!
    segs = 8
    if not bent:
        # Front dangling leg
        spec = [
            ( 0.25, radius * 1.15, radius * 1.15, 0.0,  0.10),
            (-1.20, radius * 0.95, radius * 0.95, -0.1, 0.35),
            (-2.60, radius * 0.78, radius * 0.78, -0.2, 0.62),
            (-3.85, radius * 0.68, radius * 0.72, -0.2, 0.85),
            (-4.45, radius * 0.82, radius * 1.05, -0.45, 0.96), # cute rounded paw!
            (-4.65, 0.12,          0.12,          -0.45, 0.99),
        ]
    else:
        # Hind dangling leg (slight cat-hock bend)
        spec = [
            ( 0.30, radius * 1.38, radius * 1.55, 0.0,  0.08),
            (-1.15, radius * 1.05, radius * 1.18, 0.35, 0.34),
            (-2.45, radius * 0.76, radius * 0.82, 0.55, 0.60),
            (-3.75, radius * 0.68, radius * 0.75, 0.10, 0.84),
            (-4.45, radius * 0.82, radius * 1.08, -0.35, 0.96), # paw
            (-4.65, 0.12,          0.12,          -0.35, 0.99),
        ]
    knee = spec[2]
    if lower:
        spec = [(y - knee[0], rx, rz, cz - knee[3], v) for y, rx, rz, cz, v in spec[2:]]
        spec.insert(0, (.32, .31, .32, 0, knee[-1]))
    else:
        spec = spec[:3] + [(knee[0]-.32, .26, .26, knee[3], knee[-1])]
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
            # Map u toward warm cream-fawn lower leg & ivory paw (u in 0.42..0.85)
            u0 = .40 + .36 * (v0 > .78)
            u1 = .40 + .36 * (v1 > .78)
            col = _shade_tri(p0, p1, p2, ambient=0.66, diffuse=0.34)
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
            col = _shade_tri(p0, p3, p2, ambient=0.66, diffuse=0.34)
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
    """Small pink cat tongue sticking out along -Z from the mouth for the grooming gag."""
    pink_base = (0.625, 0.03)
    pink_tip = (0.875, 0.03)
    c = (1.0, 1.0, 1.0)
    return [
        _quad((-0.34, 0.05, 0.0), (0.34, 0.05, 0.0), (0.28, -0.22, -0.95), (-0.28, -0.22, -0.95),
              pink_base, pink_base, pink_tip, pink_tip, rgb=c),
        _quad((-0.28, -0.22, -0.95), (0.28, -0.22, -0.95), (0.14, -0.04, -1.65), (-0.14, -0.04, -1.65),
              pink_tip, pink_tip, pink_tip, pink_tip, rgb=c),
    ]


def build_cat_pac_nsbmd():
    parts = []

    def part(name, mesh, texture="goose_coat"):
        parts.append({"name": name, "texture": texture, "polygons": mesh, "alpha": 31,
                      "cull": "none", "depthUpdate": True, "polyId": len(parts)+1})

    part("cat_body", build_cat_body_mesh())
    part("cat_haunch", build_cat_body_mesh(True))
    part("cat_head", build_cat_head_mesh(), "goose_face")
    part("cat_tongue", build_cat_tongue_mesh(), "goose_face")
    for side, sign in (("l", 1), ("r", -1)):
        part("cat_ear_"+side, cat_ear(sign), "goose_face")
        for pair in ("f", "b"):
            part("cat_leg_"+pair+side, build_cat_leg_mesh(pair == "b", False))
            part("cat_paw_"+pair+side, build_cat_leg_mesh(pair == "b", True))
    part("cat_tail", build_cat_tail_mesh(False))
    part("cat_tuft", build_cat_tail_mesh(True))
    parts.append({"name": "cat_smoke", "texture": "cat_smoke", "polygons": billboard_quad(2.8, 4.6),
                  "alpha": 24, "cull": "none", "polyId": 20})
    return em.build("goose_cat", parts, [cat_coat_texture(), cat_face_texture(), smoke_wisp_texture()])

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
    (96, 236, 214),
    (156, 250, 230),
    (208, 255, 242),
    (238, 255, 250),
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
    return em.build("goose_shell", parts, [sh_tex, wr_tex, wc_tex, ms_tex, ch_tex])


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


def _extract_ie3_sample(archive, entries, bank_name, sample_id):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    blob = archive.read(sz)
    _, _, swd_start, swd_size = struct.unpack_from("<4I", blob)
    swd = blob[swd_start:swd_start + swd_size]
    nbwavi, _ = struct.unpack_from("<HH", swd, 0x46)
    wavi = swd.find(b"wavi")
    prgi = swd.find(b"prgi")
    pcmd = swd.find(b"pcmd")
    wlen = struct.unpack_from("<I", swd, wavi + 12)[0]
    wbody = swd[wavi + 16:wavi + 16 + wlen]
    wptrs = struct.unpack_from(f"<{nbwavi}H", wbody, 0)
    wentry = None
    for ptr in wptrs:
        if ptr and struct.unpack_from("<H", wbody, ptr + 2)[0] == sample_id:
            wentry = bytearray(wbody[ptr:ptr + 64])
            break
    if wentry is None:
        raise ValueError(f"sample {sample_id} not found in {bank_name}")
    _, pos, lbeg, llen = struct.unpack_from("<4I", wentry, 0x20)
    pcm = swd[pcmd + 16 + pos:pcmd + 16 + pos + (lbeg + llen) * 4]

    splits = []
    plen = struct.unpack_from("<I", swd, prgi + 12)[0]
    pbody = swd[prgi + 16:prgi + 16 + plen]
    p0 = struct.unpack_from("<H", pbody, 0)[0]
    _, nspl = struct.unpack_from("<HH", pbody, p0)
    for si in range(nspl):
        s = bytearray(pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48])
        if s[4] > 0 and struct.unpack_from("<H", s, 18)[0] == sample_id:
            splits.append(s)
    if not splits:
        s = bytearray(pbody[p0 + 0x30 + 48:p0 + 0x30 + 96])
        s[24] = 0x68
        splits = [s]
    return wentry, pcm, splits


def install_ie3_sound_bank(sound_dir: Path, bank: str, specs, template_bank="3D_4420"):
    """Build a composite DSE .SEW bank from genuine IE3 samples in sound.pkb/pkh."""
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

        w_entries, new_splits, pcmd_buf, notes = [], [split0], bytearray(), []
        for idx, spec in enumerate(specs):
            _, src_bank, smpl_id, vel = spec[:4]
            pitch_semi = spec[4] if len(spec) > 4 else 0
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _extract_ie3_sample(archive, entries, src_bank, smpl_id)
            struct.pack_into("<H", wentry, 2, idx)
            struct.pack_into("<I", wentry, 0x24, len(pcmd_buf))
            w_entries.append(wentry)
            pcmd_buf += pcm
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)
            for s in splits:
                s = bytearray(s)
                s[1] = len(new_splits) - 1
                s[4] = s[5] = s[6] = s[7] = midi_key
                struct.pack_into("<H", s, 18, idx)
                s[22] = max(0, min(127, midi_key - pitch_semi))
                s[26] = 0
                new_splits.append(s)
            notes.append((midi_key, vel))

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
        kgrp_chunk = bytearray(tpl_swd[kgrp_pos:kgrp_pos + 16 + ((kgrp_len + 15) & ~15)])
        if kgrp_len >= 16:
            kgrp_chunk[16 + 8 + 2] = 16
        kgrp_chunk = bytes(kgrp_chunk)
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
        count = len(notes) + 1
        cues_buf = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues_buf, 48, count)
        prefix = tpl_sed[track + 64:track + 79]
        for index, (note, velocity) in enumerate(notes, 1):
            struct.pack_into("<H", cues_buf, 64 + 2 * index, len(cues_buf))
            header = bytearray(tpl_sed[track:track + 64])
            payload = prefix + bytes([note // 12, velocity, 0x60 + note % 12, 250, 0x92, 250]) + b"\x98" * 4
            payload += b"\x98" * (-len(payload) % 4)
            struct.pack_into("<I", header, 60, len(payload))
            cues_buf += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues_buf, 8, len(cues_buf))
        cues_bytes = bytes(cues_buf).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues_bytes), 16 + len(cues_bytes), len(waves)) + cues_bytes + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves) / 1024:.1f}K, {nbwavi} IE3 cues)")
        if len(waves) > 138000:
            raise ValueError(f"SWDL too large ({len(waves)}B > 138KB DS limit)")

        if key in entries:
            e_off, e_sz, _ = entries[key]
            archive.seek(e_off)
            if archive.read(e_sz) == data:
                return
            if e_sz == len(data):
                archive.seek(e_off)
                archive.write(data)
                return
        e_off = archive.seek(0, 2)
        archive.write(data)
        archive.write(bytes(-len(data) % 16))
    entries[key] = (e_off, len(data), 0)
    pkh.write_bytes(b"".join(struct.pack("<4I", k, *entries[k]) for k in sorted(entries)))
