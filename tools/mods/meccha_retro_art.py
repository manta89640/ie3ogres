"""3D meshes, textures, palettes, and synthesized 8-bit chiptune SFX for めっちゃレトロ ("So Retro").

Faithfully recreates the cursed "Anachronism Stew" of the viral "So Retro" Mario GIF in proper DS 3D:
  - Dithered stipple cyan sky backdrop cylinder/wall
  - Glossy modern NSMB-style green grass strip & ground platform
  - Glossy smooth-shaded NSMB-style 3D green warp pipe with flared rim & black bore
  - Crisp 8-bit SMB1 orange `?` block cube -> snaps into a flat solid MS-Paint dark-maroon cube on hit
  - Chunky 3D voxel-extruded SMB3 Super Mushroom (black pixel outline, red-orange spotted cap, eyed stem)
  - Crisp 8-bit pixel impact stars, stomp dust, power-up sparkles, and retro speed lines
  - Pure-Python 8-bit chiptune PCM8 synthesizer embedded directly into a custom .SEW sound bank
"""

import math
import struct
import wave
import zlib
from pathlib import Path

from nitro import effectmodel as em

# ---------------------------------------------------------------- helpers

def _quad(p0, p1, p2, p3, u0=0.0, v0=0.0, u1=1.0, v1=1.0, rgb=(1.0, 1.0, 1.0)):
    return [
        (p0, (u0, v0), rgb),
        (p1, (u1, v0), rgb),
        (p2, (u1, v1), rgb),
        (p3, (u0, v1), rgb),
    ]


def _box_mesh(hx, hy, hz, rgb=(1.0, 1.0, 1.0), shade=(1.0, 0.94, 0.84, 0.78)):
    """Axis-aligned box centered at origin with per-face shading (top, front/back, sides, bottom)."""
    st, sf, ss, sb = shade
    ct = tuple(c * st for c in rgb)
    cf = tuple(c * sf for c in rgb)
    cs = tuple(c * ss for c in rgb)
    cb = tuple(c * sb for c in rgb)
    return [
        # -X face (faces side-scroller camera at -X looking +X: left is -Z, right is +Z, top is +Y)
        _quad((-hx, hy, -hz), (-hx, hy, hz), (-hx, -hy, hz), (-hx, -hy, -hz), 0, 0, 1, 1, cf),
        # +X face
        _quad((hx, hy, hz), (hx, hy, -hz), (hx, -hy, -hz), (hx, -hy, hz), 0, 0, 1, 1, cf),
        # -Z face
        _quad((hx, hy, -hz), (-hx, hy, -hz), (-hx, -hy, -hz), (hx, -hy, -hz), 0, 0, 1, 1, cs),
        # +Z face
        _quad((-hx, hy, hz), (hx, hy, hz), (hx, -hy, hz), (-hx, -hy, hz), 0, 0, 1, 1, cs),
        # +Y top
        _quad((-hx, hy, -hz), (hx, hy, -hz), (hx, hy, hz), (-hx, hy, hz), 0, 0, 1, 1, ct),
        # -Y bottom
        _quad((-hx, -hy, hz), (hx, -hy, hz), (hx, -hy, -hz), (-hx, -hy, -hz), 0, 0, 1, 1, cb),
    ]


def _nearest_palette(rgb, palette):
    best_i, best_d = 0, 10**9
    r, g, b = rgb
    for i, (pr, pg, pb) in enumerate(palette):
        d = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
        if d < best_d:
            best_d, best_i = d, i
    return best_i


# ---------------------------------------------------------------- textures

def sky_texture():
    """64x64 dithered stipple light-cyan sky matching retro-mario.gif."""
    w, h = 64, 64
    palette = [
        (114, 206, 250),  # 0 top-deep cyan
        (124, 214, 252),  # 1
        (134, 220, 254),  # 2
        (146, 226, 255),  # 3 mid cyan
        (158, 232, 255),  # 4
        (170, 238, 255),  # 5
        (182, 244, 255),  # 6 bottom light cyan
        (106, 198, 246),  # 7 subtle GIF dither speckle
    ]
    bayer4 = (
        (0, 8, 2, 10),
        (12, 4, 14, 6),
        (3, 11, 1, 9),
        (15, 7, 13, 5),
    )
    indices, alphas = [], []
    for y in range(h):
        gy = y / (h - 1)
        for x in range(w):
            # Subtle GIF stipple dither + faint top-to-bottom cyan gradient
            n = ((x * 73 + y * 139 + (x ^ y) * 31) & 31) / 31.0
            t = gy * 5.4 + (bayer4[y & 3][x & 3] / 16.0 - 0.5) * 1.15
            if y < 12 and n > 0.78:
                idx = 7
            else:
                idx = max(0, min(6, int(round(t))))
            indices.append(idx)
            alphas.append(7)
    return em.texture("retro_sky", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def grass_texture():
    """64x64 glossy NSMB-style scalloped green grass strip over earthy brown soil."""
    w, h = 64, 64
    palette = [
        (18, 76, 8),     # 0 dark green shadow outline
        (38, 128, 14),   # 1 deep grass green
        (72, 178, 22),   # 2 mid NSMB green
        (118, 218, 36),  # 3 bright lime grass
        (176, 248, 86),  # 4 glossy grass highlight
        (222, 255, 162), # 5 specular top lip
        (96, 56, 24),    # 6 light soil
        (68, 38, 16),    # 7 mid soil
        (44, 24, 10),    # 8 dark soil
    ]
    indices, alphas = [], []
    for y in range(h):
        for x in range(w):
            # Scalloped repeating grass tuft wave along top third of the strip
            tuft = (x % 16) / 16.0
            wave = 14.0 + 7.5 * math.sin(tuft * math.pi) + 2.5 * math.sin(((x + 5) % 8) / 8.0 * math.pi)
            if y <= 2:
                idx = 5 if (x % 16) in range(3, 13) else 4
            elif y < wave - 3:
                # Glossy vertical highlight per blade
                blade = abs(tuft - 0.5) * 2.0
                if y < 7:
                    idx = 4 if blade < 0.55 else 3
                elif y < 13:
                    idx = 3 if blade < 0.65 else 2
                else:
                    idx = 2 if blade < 0.6 else 1
            elif y < wave:
                idx = 1 if y < wave - 1.2 else 0
            else:
                # Earthy block subsurface below the grass lip
                brick = ((x // 8) + (y // 8)) & 1
                speck = ((x * 29 + y * 53) & 7)
                if y < wave + 3:
                    idx = 8
                elif speck == 0:
                    idx = 6
                elif brick:
                    idx = 7
                else:
                    idx = 8 if speck < 3 else 7
            indices.append(idx)
            alphas.append(7)
    return em.texture("retro_grass", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def grass_top_texture():
    """32x32 bright NSMB green grass top surface for 3D angled finale views."""
    w, h = 32, 32
    palette = [
        (46, 148, 18),
        (78, 188, 24),
        (118, 220, 38),
        (164, 242, 74),
        (32, 114, 12),
    ]
    indices, alphas = [], []
    for y in range(h):
        for x in range(w):
            v = ((x * 17 + y * 31) ^ (x * 7)) & 7
            if (x + y * 2) % 8 == 0:
                idx = 3
            elif v < 2:
                idx = 0
            elif v < 5:
                idx = 1
            elif v < 7:
                idx = 2
            else:
                idx = 4
            indices.append(idx)
            alphas.append(7)
    return em.texture("retro_gtop", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def pipe_texture():
    """64x64 glossy smooth-shaded NSMB green warp pipe texture (cylindrical highlight band)."""
    w, h = 64, 64
    # Smooth 16-step green-to-white specular ramp matching the cursed glossy pipe in retro-mario.gif!
    palette = [
        (8, 34, 6),      # 0 deep rim shadow / dark outline
        (14, 54, 10),    # 1 dark forest green
        (22, 78, 14),    # 2
        (32, 104, 18),   # 3
        (42, 130, 22),   # 4
        (54, 158, 28),   # 5 mid emerald
        (72, 184, 38),   # 6
        (96, 208, 56),   # 7 bright green
        (130, 228, 88),  # 8
        (168, 242, 132), # 9
        (206, 252, 182), # 10
        (236, 255, 220), # 11 glossy specular peak
        (4, 10, 4),      # 12 black bore interior
    ]
    indices, alphas = [], []
    for y in range(h):
        for x in range(w):
            # Horizontal position u in 0..1 wraps around front half of pipe cleanly
            u = x / (w - 1)
            # Glossy NSMB highlight band around u = 0.28 + secondary thin bounce highlight at u = 0.80
            d1 = abs(u - 0.28)
            d2 = abs(u - 0.80)
            shine = math.exp(-(d1 / 0.14) ** 2) * 0.98 + math.exp(-(d2 / 0.08) ** 2) * 0.42
            # Darken toward outer cylinder edges (u near 0 or 1)
            edge = math.sin(u * math.pi) ** 0.55
            val = edge * (0.38 + 0.62 * shine)
            # Subtle vertical bevel band at top/bottom edges of texture
            if y < 3 or y >= h - 3:
                val *= 0.45
            elif y < 6:
                val = min(1.0, val + 0.14)
            idx = max(0, min(11, int(round(val * 11))))
            indices.append(idx)
            alphas.append(7)
    return em.texture("retro_pipe", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def qblock_texture():
    """32x32 crisp 16x16 NES SMB1 orange `?` block with black shadow and 4 corner rivets."""
    # Exact 16x16 classic SMB1 `?` block pixel grid:
    # '.' = orange fill, 'H' = bright top-left highlight, 'K' = black outline/shadow, 'B' = dark brown `?`
    grid = [
        "HHHHHHHHHHHHHHHK",
        "H..............K",
        "H.K..........K.K",
        "H....BBBBBB....K",
        "H...BBBBBBBB...K",
        "H...BBK..KBBK..K",
        "H...BBK..KBBK..K",
        "H....KK..BBBK..K",
        "H.......BBBK...K",
        "H......BBBK....K",
        "H......BBK.....K",
        "H.......KK.....K",
        "H......BB......K",
        "H.K....BBK...K.K",
        "H.......KK.....K",
        "KKKKKKKKKKKKKKKK",
    ]
    palette = [
        (255, 156, 52),  # 0 '.' iconic SMB1 orange
        (255, 204, 128), # 1 'H' bright highlight edge
        (16, 8, 4),      # 2 'K' crisp black shadow / border
        (136, 46, 8),    # 3 'B' rust-brown question mark
    ]
    cmap = {".": 0, "H": 1, "K": 2, "B": 3}
    w, h = 32, 32
    indices, alphas = [], []
    for y in range(h):
        row = grid[y // 2]
        for x in range(w):
            indices.append(cmap[row[x // 2]])
            alphas.append(7)
    return em.texture("q_block", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def used_block_texture():
    """32x32 cursed solid MS-Paint dark-maroon rectangle from retro-mario.gif F007..F028!"""
    w, h = 32, 32
    palette = [
        (106, 28, 12),   # 0 flat dark maroon fill (exact GIF color!)
        (82, 20, 8),     # 1 faint 1px edge so 3D cube corners subtly read in Cut 03
    ]
    indices, alphas = [], []
    for y in range(h):
        for x in range(w):
            idx = 1 if (x == 0 or x == w - 1 or y == 0 or y == h - 1) else 0
            indices.append(idx)
            alphas.append(7)
    return em.texture("used_blk", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


# Exact 16x16 SMB3-style Super Mushroom sprite from retro-mario.gif (F010..F020):
# ' ' transparent, 'K' black outline/eyes, 'R' red-orange cap, 'W' cream-white spots/stem, 'S' warm cream shade
MUSHROOM_GRID = [
    "     KKKKKK     ",
    "   KKRRRRRRKK   ",
    "  KRWWWRRRWWWK  ",
    " KWWWWWRRRWWWWK ",
    " KWWWWWRRRWWWWK ",
    "KRRWWWRRRRRWWWRK",
    "KRRRRRRRRRRRRRRK",
    "KRRRRWWWWWRRRRRK",
    "KRRRWWWWWWWRRRRK",
    "KRRRWWWWWWWRRRRK",
    "KKKKKKKKKKKKKKKK",
    "  KWWKWWWWKWWK  ",
    "  KWWKWWWWKWWK  ",
    "  KWWKWWWWKWWK  ",
    "   KWWWWWWWWK   ",
    "    KKKKKKKK    ",
]


def mushroom_texture():
    """32x32 crisp SMB3 Super Mushroom sprite texture (used on voxel face + backup card)."""
    palette = [
        (0, 0, 0),       # 0 transparent
        (12, 8, 8),      # 1 'K' black outline & eyes
        (232, 68, 20),   # 2 'R' bright red-orange cap
        (255, 242, 212), # 3 'W' cream spots & stem
        (238, 214, 174), # 4 'S' subtle stem shade
    ]
    cmap = {" ": 0, "K": 1, "R": 2, "W": 3, "S": 4}
    w, h = 32, 32
    indices, alphas = [], []
    for y in range(h):
        row = MUSHROOM_GRID[y // 2]
        for x in range(w):
            ch = row[x // 2]
            indices.append(cmap[ch])
            alphas.append(0 if ch == " " else 7)
    return em.texture("retro_shrm", w, h, indices, alphas, palette, fmt=em.FORMAT_A3I5)


def pixel_fx_texture():
    """32x32 crisp 8-bit retro star / pixel burst particle (A5I3 for smooth alpha fades)."""
    grid = [
        "       WW       ",
        "       WW       ",
        "      WYYW      ",
        "      WYYW      ",
        "     WYYYYW     ",
        "  WW WYYYYW WW  ",
        "  WYWYYYYYYWYW  ",
        "WWWWYYYYYYYYWWWW",
        "WWWWYYYYYYYYWWWW",
        "  WYWYYYYYYWYW  ",
        "  WW WYYYYW WW  ",
        "     WYYYYW     ",
        "      WYYW      ",
        "      WYYW      ",
        "       WW       ",
        "       WW       ",
    ]
    palette = [
        (255, 255, 255), # 0 white core
        (255, 244, 128), # 1 retro gold-yellow
        (255, 168, 40),  # 2 retro orange
        (120, 232, 255), # 3 retro cyan
        (255, 255, 255),
        (255, 255, 255),
        (255, 255, 255),
        (255, 255, 255),
    ]
    w, h = 32, 32
    indices, alphas = [], []
    for y in range(h):
        row = grid[y // 2]
        for x in range(w):
            ch = row[x // 2]
            if ch == " ":
                indices.append(0)
                alphas.append(0)
            elif ch == "W":
                indices.append(0)
                alphas.append(31)
            else:
                indices.append(1)
                alphas.append(31)
    return em.texture("retro_star", w, h, indices, alphas, palette, fmt=em.FORMAT_A5I3)


def pixel_flash_texture():
    """16x16 solid white retro flash / speed-bar texture (A5I3)."""
    w, h = 16, 16
    palette = [
        (255, 255, 255),
        (170, 240, 255),
        (255, 232, 108),
        (255, 150, 50),
        (255, 255, 255),
        (255, 255, 255),
        (255, 255, 255),
        (255, 255, 255),
    ]
    indices = [0] * (w * h)
    alphas = [31] * (w * h)
    return em.texture("retro_bar", w, h, indices, alphas, palette, fmt=em.FORMAT_A5I3)


# ---------------------------------------------------------------- 3D meshes

def sky_dome_mesh(radius=340.0, y_bot=-80.0, y_top=260.0, segs=18):
    """Huge 3D surrounding retro cyan sky cylinder + overhead cap so any camera angle stays inside retro sky."""
    polys = []
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        x0, z0 = radius * math.cos(a0), radius * math.sin(a0)
        x1, z1 = radius * math.cos(a1), radius * math.sin(a1)
        # Tile horizontally 6x so the dithered stipple stays crisp
        u0, u1 = (i / segs) * 6.0, ((i + 1) / segs) * 6.0
        polys.append(_quad((x0, y_top, z0), (x1, y_top, z1), (x1, y_bot, z1), (x0, y_bot, z0), u0, 0.0, u1, 1.0))
        # Sky ceiling wedge
        polys.append([
            ((0.0, y_top, 0.0), (0.5, 0.0), (0.95, 0.98, 1.0)),
            ((x1, y_top, z1), (u1, 0.05), (1.0, 1.0, 1.0)),
            ((x0, y_top, z0), (u0, 0.05), (1.0, 1.0, 1.0)),
        ])
    return polys


def grass_strip_side_mesh(z0=-200.0, z1=280.0, half_x=52.0, depth=14.0, segs=24):
    """Vertical front/back/end walls of the glossy NSMB grass platform (grass lip at y=0, soil below)."""
    polys = []
    for i in range(segs):
        za = z0 + (z1 - z0) * i / segs
        zb = z0 + (z1 - z0) * (i + 1) / segs
        # Repeat grass tuft texture cleanly along Z
        u0, u1 = i * 1.0, (i + 1) * 1.0
        # Front (-X) face seen by side-scroller camera!
        polys.append(_quad((-half_x, 0.0, za), (-half_x, 0.0, zb), (-half_x, -depth, zb), (-half_x, -depth, za),
                           u0, 0.0, u1, 1.0, (1.0, 1.0, 1.0)))
        # Back (+X) face
        polys.append(_quad((half_x, 0.0, zb), (half_x, 0.0, za), (half_x, -depth, za), (half_x, -depth, zb),
                           u0, 0.0, u1, 1.0, (0.9, 0.9, 0.9)))
    return polys


def grass_strip_top_mesh(z0=-200.0, z1=280.0, half_x=52.0, segs_z=24, segs_x=4):
    """Top lush green surface of the 3D retro platform at y = -0.05 (so players stand cleanly on y = 0)."""
    polys = []
    y = -0.05
    for iz in range(segs_z):
        za = z0 + (z1 - z0) * iz / segs_z
        zb = z0 + (z1 - z0) * (iz + 1) / segs_z
        for ix in range(segs_x):
            xa = -half_x + (2 * half_x) * ix / segs_x
            xb = -half_x + (2 * half_x) * (ix + 1) / segs_x
            polys.append(_quad((xa, y, za), (xb, y, za), (xb, y, zb), (xa, y, zb),
                               0.0, 0.0, 1.0, 1.0, (1.0, 1.0, 1.0)))
    return polys


def warp_pipe_mesh(body_r=11.0, body_h=24.0, rim_r=12.8, rim_h=8.5, segs=16):
    """Genuine 3D glossy NSMB green warp pipe: cylindrical shaft + wider flared top collar + dark inner bore."""
    polys = []
    # Orient U so that the front side facing -X (camera) displays the exact glossy NSMB highlight band!
    # At angle a, point is (r*cos(a), y, r*sin(a)). Front (-X) is a = pi, left (-Z) is 1.5*pi, right (+Z) is 0.5*pi.
    # Wait: camera at -X sees -Z on the LEFT and +Z on the RIGHT.
    # For front half (a from 1.5*pi down to 0.5*pi): u goes 0.0 -> 1.0 left-to-right!
    def pipe_u(a):
        # Map angle relative to -Z (left edge = -pi/2) across front (-X = pi) to +Z (+pi/2)
        # rel = 0 at -Z (left), 0.5 at -X (center), 1.0 at +Z (right), mirrors cleanly on back side
        rel = math.atan2(-math.cos(a), math.sin(a))  # +pi/2 at -X, 0 at +Z, pi at -Z
        if rel < 0:
            rel = -rel
        return 1.0 - (rel / math.pi)

    def cyl(r, y0, y1, shade=1.0, v0=0.05, v1=0.95):
        c = (shade, shade, shade)
        for i in range(segs):
            a0 = 2.0 * math.pi * i / segs
            a1 = 2.0 * math.pi * (i + 1) / segs
            u0, u1 = pipe_u(a0), pipe_u(a1)
            x0, z0 = r * math.cos(a0), r * math.sin(a0)
            x1, z1 = r * math.cos(a1), r * math.sin(a1)
            polys.append(_quad((x0, y1, z0), (x1, y1, z1), (x1, y0, z1), (x0, y0, z0), u0, v0, u1, v1, c))

    # Lower shaft (0 .. body_h)
    cyl(body_r, 0.0, body_h, shade=0.90)
    # Shadow ring directly under rim collar
    cyl(body_r * 1.005, body_h - 1.6, body_h, shade=0.45)
    # Flared rim collar (body_h .. body_h + rim_h)
    top_y = body_h + rim_h
    cyl(rim_r, body_h, top_y, shade=1.0)
    # Rim underside ledge + top beveled ring + dark recessed inner bore
    bore_r = body_r * 0.80
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        u0, u1 = pipe_u(a0), pipe_u(a1)
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        # Underside lip
        polys.append(_quad(
            (rim_r * c0, body_h, rim_r * s0), (rim_r * c1, body_h, rim_r * s1),
            (body_r * c1, body_h, body_r * s1), (body_r * c0, body_h, body_r * s0),
            u0, 0.9, u1, 0.95, (0.35, 0.45, 0.35),
        ))
        # Top lip ring
        polys.append(_quad(
            (rim_r * c0, top_y, rim_r * s0), (rim_r * c1, top_y, rim_r * s1),
            (bore_r * c1, top_y, bore_r * s1), (bore_r * c0, top_y, bore_r * s0),
            u0, 0.05, u1, 0.15, (0.95, 1.0, 0.95),
        ))
        # Dark inner pipe hole wall
        polys.append(_quad(
            (bore_r * c1, top_y, bore_r * s1), (bore_r * c0, top_y, bore_r * s0),
            (bore_r * c0, top_y - 8.0, bore_r * s0), (bore_r * c1, top_y - 8.0, bore_r * s1),
            0.0, 0.0, 0.05, 0.05, (0.04, 0.06, 0.04),
        ))
        # Black bottom disk inside pipe
        polys.append([
            ((0.0, top_y - 8.0, 0.0), (0.02, 0.02), (0.02, 0.02, 0.02)),
            ((bore_r * c0, top_y - 8.0, bore_r * s0), (0.02, 0.02), (0.02, 0.02, 0.02)),
            ((bore_r * c1, top_y - 8.0, bore_r * s1), (0.02, 0.02), (0.02, 0.02, 0.02)),
        ])
    return polys


def qblock_mesh(size=14.4):
    """Chunky 3D `?` block cube centered at origin."""
    h = size * 0.5
    return _box_mesh(h, h, h, rgb=(1.0, 1.0, 1.0), shade=(1.0, 1.0, 0.90, 0.80))


def used_block_mesh(size=14.4):
    """Cursed flat solid dark-maroon 3D block cube centered at origin."""
    h = size * 0.5
    return _box_mesh(h, h, h, rgb=(1.0, 1.0, 1.0), shade=(1.0, 1.0, 0.92, 0.85))


def mushroom_voxel_mesh(size=13.5, depth=7.5):
    """Chunky 3D extruded-pixel SMB3 Super Mushroom!
    Front & back faces show the crisp 16x16 pixel sprite; thick extruded side walls give true 3D depth in Cut 03!
    Centered at origin (bottom at -size/2, top at +size/2; front faces -X toward side-scroller camera).
    """
    polys = []
    hx = depth * 0.5
    hs = size * 0.5
    # Main textured sprite faces (-X front toward camera, +X back)
    polys.append(_quad((-hx, hs, -hs), (-hx, hs, hs), (-hx, -hs, hs), (-hx, -hs, -hs), 0, 0, 1, 1, (1.0, 1.0, 1.0)))
    polys.append(_quad((hx, hs, hs), (hx, hs, -hs), (hx, -hs, -hs), (hx, -hs, hs), 0, 0, 1, 1, (0.95, 0.95, 0.95)))

    # Extruded 3D perimeter walls around the 16x16 silhouette (only where solid meets empty -> super clean & low poly!)
    # UV points to the center of the solid pixel so side walls inherit exact black outline / red cap / cream stem colors!
    rows = MUSHROOM_GRID
    cell = size / 16.0
    for r in range(16):
        for c in range(16):
            if rows[r][c] == " ":
                continue
            z0 = -hs + c * cell
            z1 = z0 + cell
            y1 = hs - r * cell
            y0 = y1 - cell
            uc = (c + 0.5) / 16.0
            vc = (r + 0.5) / 16.0
            # Top exposed edge
            if r == 0 or rows[r - 1][c] == " ":
                polys.append(_quad((-hx, y1, z0), (hx, y1, z0), (hx, y1, z1), (-hx, y1, z1), uc, vc, uc, vc, (1.0, 1.0, 1.0)))
            # Bottom exposed edge
            if r == 15 or rows[r + 1][c] == " ":
                polys.append(_quad((-hx, y0, z1), (hx, y0, z1), (hx, y0, z0), (-hx, y0, z0), uc, vc, uc, vc, (0.78, 0.78, 0.78)))
            # Left (-Z) exposed edge
            if c == 0 or rows[r][c - 1] == " ":
                polys.append(_quad((hx, y1, z0), (-hx, y1, z0), (-hx, y0, z0), (hx, y0, z0), uc, vc, uc, vc, (0.86, 0.86, 0.86)))
            # Right (+Z) exposed edge
            if c == 15 or rows[r][c + 1] == " ":
                polys.append(_quad((-hx, y1, z1), (hx, y1, z1), (hx, y0, z1), (-hx, y0, z1), uc, vc, uc, vc, (0.86, 0.86, 0.86)))
    return polys


def sprite_card_mesh(w=1.0, h=1.0, rgb=(1.0, 1.0, 1.0)):
    """Unit quad in local XY plane (front +Z) for billboards & pixel bursts."""
    hw, hh = w * 0.5, h * 0.5
    return [_quad((-hw, hh, 0.0), (hw, hh, 0.0), (hw, -hh, 0.0), (-hw, -hh, 0.0), 0, 0, 1, 1, rgb)]


def speed_streak_mesh(length=18.0, width=1.4, rgb=(1.0, 1.0, 1.0)):
    """Crisp blocky 8-bit horizontal speed bar along +Z."""
    hl, hw = length * 0.5, width * 0.5
    return [
        _quad((0.0, hw, -hl), (0.0, hw, hl), (0.0, -hw, hl), (0.0, -hw, -hl), 0, 0, 1, 1, rgb),
        _quad((-hw, 0.0, -hl), (hw, 0.0, -hl), (hw, 0.0, hl), (-hw, 0.0, hl), 0, 0, 1, 1, rgb),
    ]


# ---------------------------------------------------------------- authentic SMB1 NES WAV loader + chiptune fallback

SR = 22050  # Matches original SMB1 WAV sample rate (22050 Hz -> crisp lossless 8-bit NES PCM8!)

SMB1_WAV_MAP = [
    ("retro_warp",    "smb_coin.wav",            124),
    ("retro_jump",    "smb_jump-small.wav",      127),
    ("retro_bonk",    "smb_bump.wav",            127),
    ("retro_sprout",  "smb_powerup_appears.wav", 125),
    ("retro_stomp",   "smb_stomp.wav",           127),
    ("retro_powerup", "smb_powerup.wav",         127),
    ("retro_fanfare", "smb_1-up.wav",            126),
]


def _load_wav_pcm8(wav_path: Path, gain=0.92):
    """Read a 16-bit mono WAV, trim trailing silence, peak-normalize, and pack as DS signed PCM8 (4-byte aligned)."""
    with wave.open(str(wav_path), "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        sw = w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if sw != 2:
        raise ValueError(f"Expected 16-bit WAV, got {sw*8}-bit: {wav_path}")
    samples = struct.unpack(f"<{len(raw) // 2}h", raw)
    if ch > 1:
        samples = samples[::ch]
    # Trim dead silence at end (keep 15ms tail) so SWDL stays compact
    thresh = 160
    end = len(samples)
    while end > 256 and abs(samples[end - 1]) < thresh:
        end -= 1
    samples = samples[:min(len(samples), end + int(sr * 0.015))]
    peak = max((abs(s) for s in samples), default=1) or 1
    scale = (gain * 127.0) / peak
    pad = (-len(samples)) % 4
    vals = [max(-127, min(127, int(round(s * scale)))) for s in samples] + [0] * pad
    # Short 3ms anti-click fade on tail
    fade = min(64, len(vals))
    for i in range(fade):
        vals[len(vals) - 1 - i] = int(round(vals[len(vals) - 1 - i] * (i / fade)))
    return bytes(v & 0xFF for v in vals), sr


def load_smb1_sfx():
    """Load the 7 authentic Super Mario Bros. 1 NES WAVs from tools/mods/meccha_retro_sfx/."""
    sfx_dir = Path(__file__).resolve().parent / "meccha_retro_sfx"
    cues = []
    for cue_name, filename, vel in SMB1_WAV_MAP:
        pcm8, sr = _load_wav_pcm8(sfx_dir / filename)
        cues.append((cue_name, pcm8, vel, sr))
    return cues


def _note_hz(midi):
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def _square_seg(freq_fn, dur, duty=0.5, amp_fn=None, phase0=0.0):
    n = max(1, int(round(dur * SR)))
    out = []
    ph = phase0
    for i in range(n):
        t = i / SR
        u = i / n
        f = freq_fn(t, u)
        ph = (ph + f / SR) % 1.0
        s = 1.0 if ph < duty else -1.0
        a = amp_fn(t, u) if amp_fn else 1.0
        out.append(s * a)
    return out, ph


def _tri_seg(freq_fn, dur, amp_fn=None, phase0=0.0):
    n = max(1, int(round(dur * SR)))
    out = []
    ph = phase0
    for i in range(n):
        t = i / SR
        u = i / n
        f = freq_fn(t, u)
        ph = (ph + f / SR) % 1.0
        # 4-bit quantized NES triangle step!
        raw = 4.0 * ph - 1.0 if ph < 0.5 else 3.0 - 4.0 * ph
        q = round(raw * 7.0) / 7.0
        a = amp_fn(t, u) if amp_fn else 1.0
        out.append(q * a)
    return out, ph


def _noise_seg(dur, rate_hz=4800.0, amp_fn=None):
    n = max(1, int(round(dur * SR)))
    out = []
    lfsr = 0x7FFF
    step = max(1, int(round(SR / rate_hz)))
    cur = 1.0
    for i in range(n):
        if i % step == 0:
            bit = (lfsr ^ (lfsr >> 1)) & 1
            lfsr = (lfsr >> 1) | (bit << 14)
            cur = 1.0 if (lfsr & 1) else -1.0
        u = i / n
        a = amp_fn(i / SR, u) if amp_fn else 1.0
        out.append(cur * a)
    return out


def _mix(*tracks):
    n = max(len(t) for t in tracks)
    out = [0.0] * n
    for tr in tracks:
        for i, v in enumerate(tr):
            out[i] += v
    return out


def _to_pcm8(samples, gain=0.86):
    # Pad to 4-byte multiple (32-bit DS SPU word alignment) with 0.0 tail to avoid click
    pad = (-len(samples)) % 4
    vals = list(samples) + [0.0] * pad
    # Short 4ms fade-out on final samples so zero pop/click on hardware
    fade = min(64, len(vals))
    for i in range(fade):
        vals[len(vals) - 1 - i] *= i / fade
    return bytes(max(-127, min(127, int(round(v * gain * 127)))) & 0xFF for v in vals)


def synth_retro_sfx():
    """Return list of (name, pcm8_bytes, velocity) for our 7 custom 8-bit chiptune SFX!"""
    cues = []

    # 1. retro_warp: snappy 8-bit dimension-drop coin/blip chime (B5 -> E6 sparkling square)
    s1, _ = _square_seg(lambda t, u: _note_hz(83), 0.075, duty=0.25, amp_fn=lambda t, u: 0.72 * (1.0 - 0.15 * u))
    s2, _ = _square_seg(lambda t, u: _note_hz(88), 0.24, duty=0.25, amp_fn=lambda t, u: 0.78 * ((1.0 - u) ** 1.3))
    cues.append(("retro_warp", _to_pcm8(s1 + s2), 124))

    # 2. retro_jump: classic NES rising square-wave jump boing (220 -> 700 Hz, 25% duty)
    jump, _ = _square_seg(
        lambda t, u: 215.0 * (3.35 ** (u ** 0.85)),
        0.30,
        duty=0.25,
        amp_fn=lambda t, u: 0.78 * (1.0 - 0.75 * (u ** 1.8)),
    )
    cues.append(("retro_jump", _to_pcm8(jump), 126))

    # 3. retro_bonk: hollow NES headbutt block bump (low descending square + triangle thud + tiny click)
    b_sq, _ = _square_seg(lambda t, u: 195.0 - 115.0 * (u ** 0.7), 0.14, duty=0.5, amp_fn=lambda t, u: 0.65 * (1.0 - u))
    b_tr, _ = _tri_seg(lambda t, u: 150.0 - 80.0 * u, 0.16, amp_fn=lambda t, u: 0.60 * (1.0 - u))
    b_nz = _noise_seg(0.045, rate_hz=3200.0, amp_fn=lambda t, u: 0.45 * (1.0 - u))
    cues.append(("retro_bonk", _to_pcm8(_mix(b_sq, b_tr, b_nz)), 127))

    # 4. retro_sprout: iconic rising 8-bit mushroom sprout arpeggio sweep!
    sprout = []
    # 5 ascending mini-sweeps like classic 8-bit item emerge
    for step_i, base_midi in enumerate([60, 64, 67, 72, 76]):
        seg, _ = _square_seg(
            lambda t, u, bm=base_midi: _note_hz(bm + u * 5.0),
            0.095,
            duty=0.25,
            amp_fn=lambda t, u: 0.72 * (1.0 - 0.25 * u),
        )
        sprout.extend(seg)
    cues.append(("retro_sprout", _to_pcm8(sprout), 124))

    # 5. retro_stomp: hilarious Goomba pancake squish (noise crunch + quick pitch dip-and-pop!)
    st_nz = _noise_seg(0.09, rate_hz=2600.0, amp_fn=lambda t, u: 0.68 * (1.0 - u))
    st_sq1, _ = _square_seg(lambda t, u: 340.0 - 210.0 * u, 0.08, duty=0.5, amp_fn=lambda t, u: 0.68 * (1.0 - 0.3 * u))
    st_sq2, _ = _square_seg(lambda t, u: 190.0 + 440.0 * (u ** 0.8), 0.12, duty=0.25, amp_fn=lambda t, u: 0.72 * (1.0 - u))
    cues.append(("retro_stomp", _to_pcm8(_mix(st_nz, st_sq1 + st_sq2)), 127))

    # 6. retro_powerup: iconic rapid 8-bit ascending power-up arpeggio (3 rising major/dominant bursts!)
    # Synchronized with the shrink -> tall -> normal -> TALL vertical stretch!
    arp_notes = [
        67, 71, 74, 79, 74, 79,  # G4 B4 D5 G5 D5 G5
        68, 72, 75, 80, 75, 80,  # Ab4 C5 Eb5 Ab5 Eb5 Ab5
        70, 74, 77, 82, 77, 82,  # Bb4 D5 F5 Bb5 F5 Bb5
        84,                      # High C6 punctuation!
    ]
    pw_sq, pw_tr = [], []
    for idx, m in enumerate(arp_notes):
        dur = 0.11 if idx == len(arp_notes) - 1 else 0.036
        s, _ = _square_seg(lambda t, u, mm=m: _note_hz(mm), dur, duty=0.25,
                           amp_fn=lambda t, u: 0.76 * (1.0 - 0.45 * u))
        tr, _ = _tri_seg(lambda t, u, mm=m: _note_hz(mm - 12), dur,
                         amp_fn=lambda t, u: 0.42 * (1.0 - 0.35 * u))
        pw_sq.extend(s)
        pw_tr.extend(tr)
    cues.append(("retro_powerup", _to_pcm8(_mix(pw_sq, pw_tr)), 127))

    # 7. retro_fanfare: cheerful 8-bit stage-clear mini victory riff for the 3D tall-player finale!
    mel = [(72, 0.08), (76, 0.08), (79, 0.08), (84, 0.14), (79, 0.09), (84, 0.30)]
    bas = [(60, 0.08), (64, 0.08), (67, 0.08), (72, 0.14), (67, 0.09), (72, 0.30)]
    f_sq, f_tr = [], []
    for (m, d), (b, _) in zip(mel, bas):
        s, _ = _square_seg(lambda t, u, mm=m: _note_hz(mm), d, duty=0.25,
                           amp_fn=lambda t, u: 0.72 * (1.0 - 0.35 * (u ** 1.5)))
        tr, _ = _tri_seg(lambda t, u, bb=b: _note_hz(bb), d,
                         amp_fn=lambda t, u: 0.50 * (1.0 - 0.30 * u))
        f_sq.extend(s)
        f_tr.extend(tr)
    cues.append(("retro_fanfare", _to_pcm8(_mix(f_sq, f_tr)), 124))

    return cues


def install_chiptune_bank(sound_dir: Path, bank: str, cues, template_bank="3D_4420"):
    """Build a standalone DSE .SEW bank with our synthesized PCM8 8-bit chiptune cues and insert into sound.pkb/pkh."""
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

        # Extract a clean split template and wave header template from template_bank
        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        split0 = bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48])
        split_tpl = bytearray(pbody_tpl[p0_tpl + 0x30 + 48:p0_tpl + 0x30 + 96])

        # Exact verified non-looping PCM8 64-byte DSE wavi record template (from E05.SWD)
        wentry_base = bytearray(bytes.fromhex(
            "01aa000000003c007f4000020000aaaa"
            "15040000010001040008010100000000"
            "00400000000000000000000000000000"
            "0101010303ffffff0000007f007f28ff"
        ))

        w_entries, new_splits, pcmd_buf, notes = [], [split0], bytearray(), []
        for idx, cue in enumerate(cues):
            _cue_name, pcm_bytes, vel = cue[0], cue[1], cue[2]
            cue_sr = cue[3] if len(cue) > 3 else SR
            midi_key = 60 + idx * 2
            we = bytearray(wentry_base)
            struct.pack_into("<H", we, 2, idx)
            struct.pack_into("<I", we, 0x20, cue_sr)
            struct.pack_into("<I", we, 0x24, len(pcmd_buf))
            struct.pack_into("<I", we, 0x28, 0)                     # lbeg = 0 (no loop)
            struct.pack_into("<I", we, 0x2C, len(pcm_bytes) // 4)   # llen in 32-bit words
            w_entries.append(we)
            pcmd_buf += pcm_bytes
            if len(pcmd_buf) % 4:
                pcmd_buf += bytes(-len(pcmd_buf) % 4)

            s = bytearray(split_tpl)
            s[1] = len(new_splits) - 1
            s[4] = s[5] = s[6] = s[7] = midi_key
            struct.pack_into("<H", s, 18, idx)
            s[22] = midi_key                     # split root key
            s[23] = (60 - midi_key) & 0xFF       # signed key transpose so played note == wavi root (60) -> exact 1:1 original pitch!
            s[24] = 127                          # full split volume so SMB1 SFX cut clearly over BGM!
            s[26] = 0          # kgrp 0 (poly=255) so overlapping cues never cut each other off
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
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves)/1024:.1f}K, {nbwavi} chiptune cues)")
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
