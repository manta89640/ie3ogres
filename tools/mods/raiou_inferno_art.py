"""Art, procedural meshes, and authentic IE3 SFX bank for らいおうインフェルノ (Raiou Inferno)."""

import math
import struct
import zlib
from pathlib import Path

from PIL import Image

import hissatsu_kit as kit
import kaen_ippitsu_art as ki_art
import raion_art as r_art
from hissatsu_kit import DATA, add3, clamp01, cross, dot, lerp, lerp3, scale3, sub3, unit
from nitro import effectmodel as em


# ---------------------------------------------------------------- Plasma and storm textures

PAL_PLASMA = [
    (0, 0, 0),
    (255, 55, 16),     # deep scarlet edge
    (255, 128, 24),    # blazing orange
    (255, 215, 72),    # hot gold
    (48, 185, 255),    # electric cyan
    (155, 235, 255),   # bright plasma cyan
    (235, 245, 255),   # white-blue core
    (255, 255, 255),   # pure white flash
]


def _plasma_core_shader(u, v):
    r = math.hypot(u, v)
    if r >= 1.0:
        return 0, 0
    angle = math.atan2(v, u)
    bend = angle + .74 * r
    rays = (.5 + .5 * math.cos(11 * bend + math.sin(5 * angle))) ** 6
    rim = .52 + .026 * math.sin(13 * angle) + .018 * math.sin(23 * angle + 1)
    fire = .07 * math.sin(7 * bend) + .04 * math.sin(17 * bend)
    edge = rim + .17 + fire + .23 * rays
    if r < rim - .10:
        return 1 - .20 * (r / rim) ** 2, 1
    if r < rim:
        return .61 + .22 * rays, 1
    if r < rim + .028:
        return .92, .98
    fall = clamp01((edge - r) / (edge - rim))
    return .14 + .34 * fall, fall ** .74


def wake_texture():
    colours, opacity = [], []
    for y in range(32):
        for x in range(32):
            dx, dy = (x - 15.5) / 16, (y - 15.5) / 16
            radius = math.hypot(dx, dy)
            angle = math.atan2(dy, dx)
            swirl = .5 + .5 * math.sin(5 * angle + 21 * radius)
            rim = .67 + .06 * math.cos(3 * angle + 6 * radius)
            falloff = clamp01(1 - abs(radius - rim) / .31)
            mist = .60 * clamp01(1 - (radius / .77) ** 4)
            colours.append(7 if swirl > .4 else 6)
            opacity.append(round(31 * max(mist, falloff ** .74 * (.46 + .54 * swirl))))
    colours.extend([0] * 1024)
    opacity.extend([0] * 1024)
    for row in range(64):
        u = row / 63
        for col in range(32):
            x = col - 15.5
            edge = abs(x) - 8 * (1 - u) ** .82
            colour = 0
            if edge <= 0:
                colour = 7 if edge < -3 else 3 if edge < -1 else 1
            elif (abs(x + 10 + 5 * u) < min(25 * u, 1.6 - 1.8 * u)
                  or abs(x - 10 - 6 * u) < min(29 * u, 2 - 2.9 * u)):
                colour = 5 if u < .33 else 4
            elif abs(x - 6 + 2 * u) < 1 and .38 < u < .81:
                colour = 3
            colours.append(colour)
            opacity.append(round(31 * clamp01((1 - u) * 3.5)) if colour else 0)
    return em.texture("ri_wake", 32, 128, colours, opacity, PAL_PLASMA)


def storm_texture():
    with Image.open(Path(__file__).with_name("raiou_storm.png")) as sky:
        if sky.mode != "P" or sky.size != (256, 128):
            raise ValueError("Raiou Inferno needs a 256×128 indexed sky")
        palette = sky.getpalette()
        colours = [sum(((channel * 31 + 127) // 255) << (5 * j) for j, channel in enumerate(palette[i:i + 3]))
                   for i in range(0, len(palette), 3)]
        return {"name": "ri_storm", "width": sky.width // 2, "height": sky.height, "format": 4,
                "texels": sky.tobytes()[::2], "palette": struct.pack("<256H", *colours)}


def lightning_textures():
    for suffix, palette in (("a", r_art.ELEC_CYAN), ("b", r_art.ELEC_GOLD)):
        name = "elec_bolt_" + suffix
        shader = r_art.SPECS[name][2]
        yield em.texture(name, 64, 128, *r_art.paint((64, 128), shader), palette)
        colours = [0, 0, 0, 1, 1, 2, 4, 7]
        alpha = [0, 6, 17, 27, 31, 31, 31, 31]
        yield em.texture("ri_arc_" + suffix, 16, 8, (colours + colours[::-1]) * 8,
                         (alpha + alpha[::-1]) * 8, palette)
        yield edge_lightning(suffix, palette)


def edge_lightning(suffix, palette):
    colours, opacity = [], []
    corners = (6, 8, 4, 7, 6, 9, 5, 6, 4, 7, 5, 9, 6, 8, 5, 7, 6)
    for y in range(128):
        i = y // 8
        x0 = lerp(corners[i], corners[i + 1], y % 8 / 8)
        pulse = .5 + .5 * math.cos(y * math.tau / 64)
        for x in range(16):
            d = abs(x - x0) / (1.65 + 1.6 * pulse)
            for start, length in ((8, 20), (42, 12), (74, 18), (104, 15)):
                u = (y - start) / length
                if 0 <= u < 1:
                    fork = 7 + 8 * u + 1.5 * math.sin(3 * math.pi * u)
                    d = min(d, abs(x - fork) / (1.85 * (1 - u)))
            colours.append(round(7 * clamp01(1 - 1.6 * d)))
            opacity.append(round(31 * clamp01(3 * (1 - d))))
    return em.texture("ri_edge_" + suffix, 16, 128, colours, opacity, palette)


def make_vfx_textures():
    """Combined calligraphic fire + electric lightning + plasma textures for unified eff3."""
    ki = ki_art.make_textures()
    plasma = r_art.paint((64, 64), _plasma_core_shader)
    return [
        ki["spin_flame"],
        ki["rib_scarlet"],
        ki["ippitsu_stroke"],
        ki["enso_scarlet"],
        ki["impact_rays"],
        ki["ember"],
        brush_texture(),
        ember_texture(),
        bow_texture(),
        shot_head_texture(),
        em.texture("ri_plasma", 64, 64, *plasma, PAL_PLASMA),
        wake_texture(),
        storm_texture(),
        *lightning_textures(),
    ]


# ---------------------------------------------------------------- 3D Geometry Builders

def thick_wave_ribbon(length=100.0, width=10.0, amp_x=6.0, amp_y=5.0, waves=2.0, phase=0.0, segs=12, rgb=(1.0, 1.0, 1.0)):
    """Crossed 3D sinuous calligraphic fire-inkstroke ribbon strictly spanning z in [0..length].
    Keeping cross-section strictly in XY guarantees z NEVER overshoots [0..length] when scaled!"""
    pts = []
    for i in range(segs + 1):
        t = i / segs
        env = math.sin(math.pi * t) ** 0.70
        ang = t * waves * math.tau + phase
        x = amp_x * env * math.sin(ang)
        y = amp_y * env * math.cos(ang * 0.85 + phase * 0.5)
        z = t * length
        pts.append([x, y, z])

    polys = []
    for i in range(segs):
        t0, t1 = i / segs, (i + 1) / segs
        p0, p1 = pts[i], pts[i + 1]
        w0 = width * 0.5 * (0.30 + 0.70 * (t0 ** 0.50)) * (1.0 - 0.18 * max(0.0, t0 - 0.85) / 0.15)
        w1 = width * 0.5 * (0.30 + 0.70 * (t1 ** 0.50)) * (1.0 - 0.18 * max(0.0, t1 - 0.85) / 0.15)
        v0, v1 = 1.0 - t0 * 2.5, 1.0 - t1 * 2.5
        for side_v in ([1.0, 0.0, 0.0], [0.0, 1.0, 0.0]):
            o0, o1 = scale3(side_v, w0), scale3(side_v, w1)
            polys.append([
                (tuple(sub3(p0, o0)), (0.0, v0), rgb),
                (tuple(add3(p0, o0)), (1.0, v0), rgb),
                (tuple(add3(p1, o1)), (1.0, v1), rgb),
                (tuple(sub3(p1, o1)), (0.0, v1), rgb),
            ])
    return polys


SHOT_PALETTE = [
    (124, 8, 12), (194, 14, 7), (245, 41, 4), (255, 84, 0),
    (255, 138, 9), (255, 184, 27), (255, 223, 58), (255, 250, 152),
    (255, 255, 235), (14, 81, 221), (0, 195, 255), (148, 248, 255),
    (226, 119, 0), (255, 222, 12), (255, 255, 152),
]


def shot_head_texture():
    colours, opacity = [], []
    for y in range(128):
        a = math.tau * y / 128
        rim = .79 + .057 * math.sin(6 * a) + .037 * math.cos(11 * a) + .014 * math.sin(23 * a)
        for x in range(32):
            r = .36 + .044 * (x % 16)
            flame = .76 + .07 * math.sin(4 * a + 6 * r) + .04 * math.sin(9 * a)
            colour = round(8 * clamp01((flame - r) * 3))
            alpha = clamp01((flame + .15 - r) * 7)
            distance = abs(r - rim) / (.102 + .023 * math.sin(3 * a))
            if distance < 1:
                colour = 8 if distance < .35 else (9 if x >= 16 else 12) + round(2 * (1 - distance))
                alpha = 1
            colours.append(colour)
            opacity.append(round(7 * alpha))
    return em.texture("ri_head", 32, 128, colours, opacity, SHOT_PALETTE, em.FORMAT_A3I5)


def shot_head():
    white = (1, 1, 1)
    core = [((x, y, 0), (.5 / 32, 0), white) for x, y in ((-6, -6), (6, -6), (6, 6), (-6, 6))]
    quads = [core]
    for half in range(2):
        rows = []
        for i in range(17):
            angle = math.pi * (.5 + half + i / 16)
            rows.append([((r * math.cos(angle), r * math.sin(angle), 0),
                          ((16 * half + u) / 32, i / 16), white)
                         for r, u in ((5.76, .5), (16.32, 15.5))])
        quads.extend(curved_surface(rows))
    return quads


def brush_texture():
    colours = []
    palette = [(95, 0, 11), (154, 2, 9), (206, 3, 7), (242, 12, 5),
               (255, 43, 5), (255, 94, 8), (255, 184, 27), (255, 245, 142)]
    for y in range(64):
        phase = math.tau * y / 64
        for x in range(64):
            u = (x - 31.5) / 32
            v = u + .09 * math.sin(phase + 4 * u) + .035 * math.sin(3 * phase - 5 * u)
            bristle = .09 * math.sin(48 * v + phase) + .06 * math.sin(85 * v - 2 * phase)
            heat = .77 - .69 * abs(v) + bristle + .22 * math.sin(12 * v + phase)
            colours.append(round(7 * clamp01(heat)))
    return em.texture("ri_brush", 64, 64, colours, [31] * len(colours), palette)


def ember_texture():
    colours, opacity = [], []
    flames = ((0, 5, 25, 5), (29, 14, 15, 3), (54, 7, 21, 4), (92, 9, 31, 5))
    sparks = ((14, 22, 6, 2), (23, 18, 8, 2), (47, 24, 5, 2), (74, 17, 9, 2),
              (81, 23, 7, 2), (88, 13, 5, 2), (105, 20, 9, 2), (117, 25, 5, 2))
    for y in range(128):
        for x in range(32):
            colour = alpha = 0
            for start, offset, length, width in flames + sparks:
                u = (y - start) / length
                if not 0 < u < 1:
                    continue
                center = offset + 5 * u
                if length > 10:
                    center += 2 * math.sin(8 * u + start)
                edge = abs(x - center) / (width * math.sin(math.pi * u) ** .55 * (1.25 - u))
                if edge < 1:
                    colour = round(lerp(7, 4 if length < 10 else 1, edge))
                    alpha = round(31 * clamp01(4 * (1 - edge)))
            colours.append(colour)
            opacity.append(alpha)
    return em.texture("ri_embers", 32, 128, colours, opacity, SHOT_PALETTE)


def bow_texture():
    colours, opacity = [], []
    for y in range(64):
        u = y / 63
        rim = math.exp(-((u - .64) / .045) ** 2)
        colours.extend([round(3 + 3 * rim + 2 * (1 - u))] * 8)
        opacity.extend([round(31 * (.38 * math.sin(math.pi * u) + .62 * rim))] * 8)
    return em.texture("ri_bow", 8, 64, colours, opacity, SHOT_PALETTE)


def curved_surface(rows):
    return [[a[j], a[j + 1], b[j + 1], b[j]] for j in range(len(rows[0]) - 1)
            for a, b in zip(rows, rows[1:])]


def bow_wave():
    rows = []
    for radius, z, v in ((.18, 0, 0), (.65, -.17, .42), (.91, -.47, .68), (1, -.86, 1)):
        rows.append([((radius * math.cos(j * math.tau / 20), radius * math.sin(j * math.tau / 20), z),
                      (j / 20, v), (1, 1, 1)) for j in range(21)])
    return curved_surface(rows)


def brush_radius(u):
    return (17 + 64 * u - 36 * u ** 2) * (1 - u) ** .74


def brush_rows():
    rows = []
    for i in range(17):
        u = i / 16
        radius = brush_radius(u)
        twist = 4.4 * u + .18 * math.sin(14 * u)
        row = []
        for j in range(13):
            phase = (j % 12) * math.tau / 12
            angle = twist + phase
            r = radius * (1 + .12 * math.sin(12 * u + 3 * phase) + .08 * math.sin(7 * u - 5 * phase))
            z = -100 * u + 12 * u ** 3 * (1 - u) ** .5 * math.sin(phase * 4)
            pos = (r * math.cos(angle), min(r, 39 * u + 51 * u ** 2) * math.sin(angle), z)
            row.append((pos, (j / 4, 1.35 * u + j / 12), (1, 1, 1)))
        rows.append(row)
    return rows


def shot_trail():
    return curved_surface(brush_rows())


def flame_edges():
    quads = []
    for side in (-1, 1):
        rows = []
        for i in range(17):
            u = i / 16
            width = 32 * math.sin(u * math.pi) ** .65
            radius = brush_radius(u)
            v = u + .37 * side
            rows.append([((side * (radius + width * j), .28 * width, -100 * u), (j, v), (1, 1, 1))
                         for j in (0, 1)])
        quads.extend(curved_surface(rows))
    return quads


def shot_bolt(side, rim_radius=None):
    rows = []
    for i, ring in enumerate(brush_rows()):
        u = i / 16
        x, y, z = max((pos for pos, uv, rgb in ring), key=lambda pos: side * pos[0])
        width = 22 * min(1, 6 * (1 - u))
        v = 1.2 * u + .23 * side
        if i == 0 and rim_radius is not None:
            rows.append([((side * rim_radius, 0, 0), (j, v), (1, 1, 1)) for j in (0, 1)])
            rows.append([((side * (14 + 11 * j), 1, -2.75), (j, v + .033), (1, 1, 1)) for j in (0, 1)])
            continue
        rows.append([((x + side * (j - .34) * width, max(0, y) + 2, z), (j, v), (1, 1, 1))
                     for j in (0, 1)])
    return curved_surface(rows)


def cinders():
    quads = []
    for i in range(26):
        angle = i * 2.4
        u = (i * .618) % 1
        r = (10 + 32 * (1 - u)) * (.72 + .42 * abs(math.sin(i * 7)))
        x, y, z = r * math.sin(angle), r * math.cos(angle), 95 * u
        width = 1.3 + abs(math.cos(i * 31)) * 2.4
        length = 4 + 8 * abs(math.sin(i))
        quads.append([((x + (2 * a - 1) * width - b * x * .15, y, z + b * length),
                       (a, b), (1, 1, 1)) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))])
    return quads


def jagged_stream_3d(length=100.0, width=7.5, amp=12.0, segs=10, seed=0.0, rgb=(0.88, 0.98, 1.0)):
    """Jagged 3D lightning plasma stream strictly spanning z in [0..length] with sharp kinks and forks."""
    pts = [[0.0, 0.0, 0.0]]
    for i in range(1, segs):
        t = i / segs
        env = math.sin(math.pi * t) ** 0.70
        sx = 1.0 if ((i + int(seed * 7)) % 2 == 0) else -1.0
        sy = 1.0 if ((i + int(seed * 13)) % 2 == 1) else -1.0
        x = sx * amp * env * (0.55 + 0.45 * abs(math.sin(i * 4.1 + seed * 3.3)))
        y = sy * amp * env * (0.50 + 0.50 * abs(math.cos(i * 5.7 + seed * 2.9)))
        pts.append([x, y, t * length])
    pts.append([0.0, 0.0, length])

    polys = []
    for i in range(segs):
        t1 = (i + 1) / segs
        p0, p1 = pts[i], pts[i + 1]
        hw = width * 0.5 * (0.65 + 0.45 * t1)
        for side_v in ([1.0, 0.0, 0.0], [0.0, 1.0, 0.0]):
            o = scale3(side_v, hw)
            polys.append([
                (tuple(sub3(p0, o)), (0.0, 1.0), rgb),
                (tuple(add3(p0, o)), (1.0, 1.0), rgb),
                (tuple(add3(p1, o)), (1.0, 0.0), rgb),
                (tuple(sub3(p1, o)), (0.0, 0.0), rgb),
            ])
    return polys


def kick_arc_mesh(radius=14.0, width=7.5, segs=12, rgb=(1.0, 1.0, 1.0), sweep=210):
    """Trail the boot along the kick in the local YZ plane."""
    polys = []
    prev = None
    for i in range(segs + 1):
        t = i / segs
        ang = math.radians(-90 + sweep * t)
        c, s = math.cos(ang), math.sin(ang)
        env = math.sin(math.pi * t) ** 0.7
        hw = width * 0.5 * (0.25 + 0.75 * env)
        r_in = radius - hw
        r_out = radius + hw
        p_in = (0.0, r_in * s, r_in * c)
        p_out = (0.0, r_out * s, r_out * c)
        v_uv = 1.0 - t * 1.8
        if prev is not None:
            polys.append([
                (prev[0], (0.0, prev[2]), rgb),
                (prev[1], (1.0, prev[2]), rgb),
                (p_out,   (1.0, v_uv),    rgb),
                (p_in,    (0.0, v_uv),    rgb),
            ])
        prev = (p_in, p_out, v_uv)
    return polys


def pressure_wave():
    quads = []
    for arc, radius, width, rgb in ((0, 30, 2.2, (.76, .95, 1)), (1, 24, 1.3, (1, .82, .48))):
        for i in range(36):
            if (i + arc * 4) % 12 == 0:
                continue
            edge = []
            for j in (i, i + 1):
                a = j * math.tau / 36
                thickness = width * math.sin(math.pi * ((j + arc * 4) % 12) / 12)
                for r in (radius, radius + thickness):
                    edge.append(((r * math.cos(a), r * math.sin(a), -arc * 5), (.5, .5), rgb))
            quads.append([edge[0], edge[1], edge[3], edge[2]])
    return quads


# ---------------------------------------------------------------- Authentic Composite IE3 Sound Bank

SOUND_BANK = "3D_9780"
SOUND_SPECS = [
    ("cmd_snap",      "3D_2330",   6, 127, 0.03),  # 1: Crisp Level-5 athletic snap ("GO!" point / chip)
    ("thunder_crack", "3D_4050",   1, 118, 0.08),  # 2: Thunder Beast sharp sky lightning crack
    ("lion_roar",     "3D_4000",   6, 127, 0.12),  # 3: Tiger Drive deep thunderous big-cat lion roar (1.90s)
    ("elec_surge",    "3D_4050",   6, 127, 0.18),  # 4: Thunder Beast crackling electric beast surge
    ("fire_ignite",   "3D_2330",   1, 127, 0.08),  # 5: Blazing fire ignition whoosh on kicking leg
    ("leap_whoosh",   "3D_4020",   1, 127, 0.10),  # 6: Hellfire explosive upward sky-leap & whip whoosh
    ("kick_smash",    "3D_014",   56, 127, 0.04),  # 7: Fire Tornado thunderous flaming kick impact
    ("elec_shock",    "3D_4050",   7, 127, 0.02),  # 8: Thunder Beast massive plasma detonation boom
    ("shot_roar",     "3D_4020",   6, 127, 0.10),  # 9: Hellfire searing ultimate shot roar (1.26s)
    ("paw_thud",      "3D_4270",  11, 124, 0.05),
]
SOUND_INDEX = {name: i + 1 for i, (name, *_) in enumerate(SOUND_SPECS)}


def _extract_sample(archive, entries, bank_name, sample_id):
    off, sz, _ = entries[zlib.crc32(f"{bank_name.lower()}.sew".encode())]
    archive.seek(off)
    data = archive.read(sz)
    _, _, swd_off, swd_sz = struct.unpack_from("<4I", data)
    swd = data[swd_off:swd_off + swd_sz]
    nbwavi, _ = struct.unpack_from("<HH", swd, 0x46)
    wavi, prgi, pcmd = swd.find(b"wavi"), swd.find(b"prgi"), swd.find(b"pcmd")
    wbody = swd[wavi + 16:wavi + 16 + struct.unpack_from("<I", swd, wavi + 12)[0]]
    wentry = None
    for p in struct.unpack_from(f"<{nbwavi}H", wbody, 0):
        if p and struct.unpack_from("<H", wbody, p + 2)[0] == sample_id:
            wentry = bytearray(wbody[p:p + 64])
            break
    if wentry is None:
        raise ValueError(f"sample {sample_id} not found in {bank_name}")
    _, pos, lbeg, llen = struct.unpack_from("<4I", wentry, 0x20)
    pcm = swd[pcmd + 16 + pos:pcmd + 16 + pos + (lbeg + llen) * 4]

    pbody = swd[prgi + 16:prgi + 16 + struct.unpack_from("<I", swd, prgi + 12)[0]]
    p0 = struct.unpack_from("<H", pbody, 0)[0]
    _, nspl = struct.unpack_from("<HH", pbody, p0)
    splits = [bytearray(pbody[p0 + 0x30 + si * 48:p0 + 0x30 + (si + 1) * 48])
              for si in range(nspl)
              if pbody[p0 + 0x30 + si * 48 + 4] > 0
              and struct.unpack_from("<H", pbody, p0 + 0x30 + si * 48 + 18)[0] == sample_id]
    if not splits:
        s = bytearray(pbody[p0 + 0x30 + 48:p0 + 0x30 + 96])
        s[24] = 0x7F
        splits = [s]
    return wentry, pcm, splits


def install_sound_bank(bank=SOUND_BANK, specs=SOUND_SPECS, template_bank="3D_4420"):
    directory = DATA / "sound"
    pkb, pkh = directory / "sound.pkb", directory / "sound.pkh"
    entries = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", pkh.read_bytes())}
    t_off, t_sz, _ = entries[zlib.crc32(f"{template_bank.lower()}.sew".encode())]
    key = zlib.crc32(f"{bank.lower()}.sew".encode())

    with pkb.open("r+b") as archive:
        archive.seek(t_off)
        tpl = archive.read(t_sz)
        sed_start, _, swd_start, swd_size = struct.unpack_from("<4I", tpl)
        tpl_sed = tpl[sed_start:swd_start]
        tpl_swd = tpl[swd_start:swd_start + swd_size]

        w_entries, new_splits, pcmd_buf = [], [], bytearray()
        prgi_tpl = tpl_swd.find(b"prgi")
        pbody_tpl = tpl_swd[prgi_tpl + 16:prgi_tpl + 16 + struct.unpack_from("<I", tpl_swd, prgi_tpl + 12)[0]]
        p0_tpl = struct.unpack_from("<H", pbody_tpl, 0)[0]
        prog0_hdr = bytearray(pbody_tpl[p0_tpl:p0_tpl + 0x30])
        new_splits.append(bytearray(pbody_tpl[p0_tpl + 0x30:p0_tpl + 0x30 + 48]))

        notes = []
        for idx, spec in enumerate(specs):
            cue_name, src_bank, smpl_id, vel = spec[:4]
            fade_s = spec[4] if len(spec) > 4 else 0.0
            midi_key = 60 + idx * 2
            wentry, pcm, splits = _extract_sample(archive, entries, src_bank, smpl_id)
            if cue_name == "paw_thud":
                # Keep the transient and fade the tail within the bank budget.
                pcm = pcm[:2624]
                struct.pack_into("<II", wentry, 0x28, 1, len(pcm) // 4 - 1)
            dur_s = kit.dse_sample_dur(wentry, len(pcm))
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
                s[22] = midi_key
                s[26] = 0
                if cue_name in ("lion_roar", "kick_smash", "impact_boom", "elec_shock", "shot_roar"):
                    s[24] = 127
                new_splits.append(s)
            notes.append((midi_key, vel, dur_s, fade_s))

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
        cues = bytearray(tpl_sed[:64]) + bytearray((2 * count + 15) & ~15)
        struct.pack_into("<H", cues, 48, count)
        prefix = tpl_sed[track + 64:track + 79]
        for index, (note, velocity, dur_s, fade_s) in enumerate(notes, 1):
            struct.pack_into("<H", cues, 64 + 2 * index, len(cues))
            header = bytearray(tpl_sed[track:track + 64])
            payload = kit.dse_cue_payload(prefix, note, velocity, dur_s, fade_s)
            struct.pack_into("<I", header, 60, len(payload))
            cues += header + payload + tpl_sed[-16:]
        struct.pack_into("<I", cues, 8, len(cues))
        cues = bytes(cues).replace(f"{template_bank}.".encode(), f"{bank}.".encode())

        data = struct.pack("<4I", 16, len(cues), 16 + len(cues), len(waves)) + cues + waves
        print(f"  {bank}.SEW: {len(data) / 1024:.1f} KB (SWD={len(waves)/1024:.1f}K, {nbwavi} cues)")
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
