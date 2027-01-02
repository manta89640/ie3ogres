"""Genjuu's sea serpent, breaking surf and pressure waves."""

from functools import cache
from math import atan2, cos, exp, hypot, pi, sin, sqrt, tau
import random
import struct

import castle_wall as wall
import castle_wall_art as paint
import hissatsu_kit as kit
from effects import nsbma, nsbta
from hissatsu_kit import IDENTITY, add3, apply3, clamp01, ease_out, lerp, lerp3, pulse, scale3, smooth, span, sub3
from kaen_ippitsu import Track
from nitro import author, effectmodel, model, nsbca


WHITE = (1, 1, 1)
INK = (.045, .05, .19)
SKY = (.20, .93, 1)
AQUA = (.08, .69, .88)
PEARL = (.83, 1, .97)
DEEP = (.065, .22, .5)
SEA = [(12, 23, 70), (19, 46, 130), (27, 114, 224), (24, 192, 250), (90, 239, 255),
       (159, 255, 251), (222, 255, 250), (255, 255, 255)]
SKIN = [(17, 29, 42), (23, 39, 52), (28, 49, 62), (34, 58, 70), (37, 67, 78), (46, 81, 90),
        (56, 95, 101), (69, 111, 114), (92, 132, 128), (109, 155, 147), (124, 180, 168),
        (159, 201, 187), (104, 132, 130), (143, 161, 149), (188, 197, 176), (218, 220, 194)]
STOCK_TEXTURES = {
    "scales": (10407011, "drgS_E", "drgS_E_pl"),
    "swell": (10045002, "nami_sea", "nami_sea_pl"),
    "foam": (10248001, "eff102480_02", "eff102480_02"),
    "spray": (10045002, "nami_giza", "nami_giza"),
    "spume": (10045002, "nami_awa", "nami_awa"),
    "froth": (10045002, "nami_awa_b", "nami_awa_b"),
}


def depths():
    palette = [(4, 10, 38), (5, 18, 51), (8, 24, 66), (10, 33, 80), (9, 46, 94),
               (9, 57, 106), (9, 74, 127), (8, 93, 148), (5, 115, 165), (9, 140, 178),
               (12, 169, 190), (44, 201, 204), (96, 231, 226), (140, 242, 234),
               (188, 255, 246), (240, 255, 251)]

    def light(x, y):
        a = atan2(x - .37, y + .19)
        shafts = .5 + .5 * sin(a * 26 + 2.8 * sin(a * 12))
        glint = (.5 + .5 * cos(a * 82 + 2 * sin(64*a))) ** 7
        haze = paint.fbm(x, y, 31, 9, 18)
        surface = paint.fbm(x + .15 * y, y, 7, 16, 58)
        falloff = exp(-2.7 * y - .67 * abs(a))
        return min(15, round(.4 + 2 * haze + falloff * (5 + 7 * shafts + 2.6 * glint + 7 * surface)))

    pixels = [light(x/256, y/256) for y in range(256) for x in range(256)]
    return paint.pltt16_texture("abyss", 256, 256, pixels, palette)


def skin(u, v):
    side = abs(u * 2 - 1)
    brush = .8 * sin(17 * v + 4 * cos(u * 8)) + .52 * sin(67 * u - 28 * v + sin(v * 17))
    if side < .221 + .019 * cos(v * tau * 2):
        plate = (v*5 + 4.7*side**1.65 + .035*brush) % 1
        shade = 14.25 - side*7 + .42*brush + .65*plate
        if plate < .14:
            shade -= 1.37
        return min(15, max(12, round(shade)))
    rib = (v*3 - 1.15*max(0, side-.23)**.68 + .024*brush) % 1
    if side < .52 and rib < .16:
        return round(lerp(8, 4, rib/.16))
    seam = side - .56 + .045*sin(3*tau*v)
    shade = 4 + 1.7*sin(side*pi*3) + brush + 3*(paint.fbm(u,v,37,62,22)-.5)
    if abs(seam) < .023:
        shade += 3
    return min(8, max(0, round(shade)))


def gill_membrane(u, v):
    flute = 5*v + .1*sin(pi*u)*sin(5*pi*v)
    grain = paint.fbm(u, v, 7, 24, 17) - .5
    rim = u + .036*sin(flute*tau) + .04*grain
    if rim > .96 or v < .027 or v > .975:
        return 1
    if .81 < rim < .88:
        return 11 if rim < .84 else 9
    shaft = abs(flute - round(flute))
    if shaft < .085:
        return 14 if shaft < .042 else 8
    shade = 2.2 + 4*u + 1.7*cos(tau*flute) + 3*grain + .45*sin(81*u - flute)
    return min(9, max(0, round(shade)))


def flash(x, y):
    r, a = hypot(x, y), atan2(x, y)
    rays = (.5 + .5 * cos(12 * a + 2 * sin(a * 7)))**8
    beam = exp(-42 * min(abs(x), abs(y)))
    light = exp(-8 * r*r) + (beam + rays * .83) * clamp01(1 - r)
    return clamp01(light * 1.62), clamp01(light * 1.93)


@cache
def texture(name):
    if name == "abyss":
        return depths()
    if name in STOCK_TEXTURES:
        code, image, palette = STOCK_TEXTURES[name]
        source = kit.DATA / f"effect3d/eff/eff{code}.pac/01.nsbmd"
        bank = model.decode(source.read_bytes())["tex0"]
        param = next(t["param"] for t in bank["textures"] if t["name"] == image)
        off = next(p["offset"] for p in bank["palettes"] if p["name"] == palette)
        w, h = 8 << (param >> 20 & 7), 8 << (param >> 23 & 7)
        fmt, start = param >> 26 & 7, (param & 65535) * 8
        size = w * h // (2 if fmt == 3 else 1)
        colors = {1: 32, 3: 16, 6: 8}[fmt]
        palette = bank["palData"][off:off + 2 * colors]
        if name == "scales":
            def patina(word):
                r, g, b = (word >> shift & 31 for shift in (0, 5, 10))
                tone = (.23*r + .44*g + .33*b) / 31
                return SKIN[min(14, round(tone*15))]
            palette = paint._pack_bgr555([patina(word) for word, in struct.iter_unpack("<H", palette)], 16)
        return dict(name=name, width=w, height=h, format=fmt, texels=bank["texData"][start:start + size],
                    palette=palette)
    if name == "frill":
        texels = [gill_membrane((x+.5)/64, (y+.5)/64) for y in range(64) for x in range(64)]
        return paint.pltt16_texture(name, 64, 64, texels, SKIN)
    if name == "skin":
        texels = [skin((x + .5) / 128, (y + .5) / 64) for y in range(64) for x in range(128)]
        return paint.pltt16_texture(name, 128, 64, texels, SKIN)
    if name == "pearl":
        return paint.pltt16_texture(name, 8, 8, [0] * 64, [(255, 255, 255)])
    assert name == "light"
    size = 64
    idx, alpha = paint.paint_a5i3((size, size), flash, samples=2)
    return effectmodel.texture(name, size, size, idx, alpha, SEA)


class Effect:
    def __init__(self, move, slot, name):
        self.move, self.slot, self.name = move, slot, name
        self.parts, self.tracks = [], []
        self.keys, self.clips = [], []
        for n, a, b in move.CUTS:
            if int(n) in move.EFFECTS[slot]:
                self.clips.append((n + "_ef", len(self.keys), len(self.keys) + b - a))
                self.keys.extend(range(a, b + 1))

    def part(self, name, tex, mesh, solid=False, scroll=(0, 0), polygon_id=None):
        poly = (12, 30, 43)[self.slot - 1] + len(self.parts)
        self.parts.append(dict(name=name, texture=tex, polygons=mesh, quadStrips=True,
                               polyId=poly if polygon_id is None else polygon_id, alpha=31 if solid else 30,
                               repeat=(tex in ("swell", "foam", "spray", "spume", "froth"), tex == "swell")))
        track = Track(name, self.move.FRAMES, max_alpha=31 if solid else 30, scroll_u=scroll[0], scroll_v=scroll[1])
        self.tracks.append(track)
        return track

    def texture_animation(self):
        length = len(self.keys)

        def fixed(value):
            return dict(last=length, flags=48, const=value)

        def channel(speed):
            if not speed:
                return fixed(0)
            return dict(last=length, flags=0, data=[round(4096*f*speed) for f in self.keys])

        mats = [dict(name=tr.name, scaleS=fixed(4096), scaleT=fixed(4096),
                     rotation=dict(last=length, flags=32, const=0x10000000),
                     transS=channel(tr.scroll_u), transT=channel(tr.scroll_v))
                for tr in self.tracks if tr.scroll_u or tr.scroll_v]
        if not mats:
            return "05.bin", b""
        anim = dict(name=self.name, frames=length, flag=1, mode=3, materials=mats)
        return "05.nsbta", nsbta.encode(dict(format="nsbta", version=1, anims=[anim]))

    def save(self):
        length, name = len(self.keys), self.name
        unit = 32
        joints = [dict(t=None, r=None, s=[[unit] * 3] * length)]
        mats = []

        def const(v):
            return {"info": 0x2000 | length, "const": v}

        for p, tr in zip(self.parts, self.tracks):
            tr.finalize()
            p["polygons"] = [[(scale3(v, 1/unit), uv, c) for v, uv, c in poly] for poly in p["polygons"]]
            joints.append(dict(t=[scale3(tr.t[f], 1/unit) for f in self.keys], r=[tr.r[f] for f in self.keys],
                               s=[tr.s[f] for f in self.keys]))
            mats.append(dict(name=tr.name, diffuse=const(32767), ambient=const(32767), specular=const(0),
                             emission=const(0), alpha={"info": length, "data": [tr.a[f] for f in self.keys]}))
        mesh = effectmodel.build(name, self.parts, [texture(t) for t in sorted({p["texture"] for p in self.parts})])
        anim = nsbca.parse(author.build_nsbca(name, length, joints))
        for node in anim["anims"][0]["nodes"]:
            for ch in ("t", "s"):
                for axis in node.get(ch, []):
                    if "values" in axis:
                        values = axis["values"] if ch == "t" else [v for pair in axis["values"] for v in pair]
                        axis["fx16"] = all(-32768 <= v <= 32767 for v in values)
        mat = nsbma.encode(dict(format="nsbma", version=1, anims=[dict(name=name, frames=length, flag=1, materials=mats)]))
        self.move.pack("effect3d/eff", "eff", self.slot, [
            ("00.efct", wall.EFCT_HEADER), ("01.nsbmd", mesh), ("02.ctb", kit.clip_table(self.clips, .5)),
            ("03.nsbca", nsbca.build(anim)), ("04.nsbma", mat), self.texture_animation(), ("06.bin", b"")])


def grid(vertex, columns, rows):
    return [[vertex(i, j), vertex(i + 1, j), vertex(i + 1, j + 1), vertex(i, j + 1)]
            for i in range(columns) for j in range(rows)]


def panel(w, h, color=WHITE):
    return grid(lambda i, j: ([(2*i - 1)*w, (1 - 2*j)*h, 0], (i, j), color), 1, 1)


def face(points, *colors):
    return [(p, (.5, .5), colors[i % len(colors)]) for i, p in enumerate(points)]


def scale_vertex(point, u, v, light=1):
    return point, (u/64, v/64), (light*.93, light, min(1, light*1.04))


def neck(bottom, top):
    def vertex(i, j):
        a = (i / 12 - .5) * tau
        r = lerp(bottom, top, j/2)
        point = [r*sin(a), j*10.5-2, r*(.94 if cos(a)>0 else 1.04)*cos(a)]
        return point, (i/12, j/2), scale3(WHITE, .84+.15*cos(a+.5))
    mesh = grid(vertex, 12, 2)
    for j, cap in ((0, -2.35), (2, 19.35)):
        mesh.extend([[vertex(i, j), vertex(i+1, j), ([0, cap, 0], (.62, .64), DEEP)] for i in range(12)])
    return mesh


def crown():
    sections = [(-9, 2.7, 5.8, 1.2), (-6, 6.4, 8, -.35), (-1, 7.8, 9.2, -.84),
                (3, 7.6, 8.7, -.7), (7, 6.7, 6.8, -.2), (11, 5.65, 5.3, .21),
                (15, 5.12, 4.9, .24), (18, 4.35, 4.4, 0), (19.5, 3.2, 3.5, -.1),
                (20.4, 1.6, 2.35, .16)]
    profile = [(0, 1), (.47, .94), (.83, .77), (.98, .53), (1, .28), (.88, .05), (.65, 0), (0, 0)]
    mesh = []
    for sign in (-1, 1):
        def vertex(i, j):
            z, w, top, lip = sections[j]
            x, y = profile[i]
            point = [sign*w*x, lerp(lip, top, y), z]
            return scale_vertex(point, [61, 56, 52, 49, 54, 58, 61, 61][i],
                                6+6*j, [1, 1, .92, .77, .72, .98, .47, .32][i])
        mesh.extend(grid(vertex, 7, len(sections)-1))
        for j in (0, len(sections)-1):
            mesh.extend([[vertex(i,j), vertex(i+1,j), vertex(7,j)] for i in range(6)])
    return mesh


def markings():
    mesh = []
    for sign in (-1, 1):
        def p(x, y, z):
            return [x*sign, y, z]
        for x, z, h in [(4.98, 9, 1.4), (4.4, 12, .94), (3.86, 15, 1.1), (3.24, 17.4, .9)]:
            mesh.append(face([p(x, .51, z-.65), p(x, .51, z+.65), p(x-.3,-h,z-.42)],
                             (.36,.45,.48), (.82,.82,.68), (.94,.91,.75)))
        mesh.append(face([p(1.9,4.58,16),p(2.95,4.3,16.2),p(2.96,3.9,17.6),p(2.4,4.25,17.3)], INK))
        for i in range(5):
            z = 8.6 + 1.43*i
            x = 6.35 - .34*i
            y = 2.85 - .24*i
            r = .34 - .035*i
            mesh.append(face([p(x,y+r,z), p(x,y,z+r*1.6), p(x,y-r,z), p(x,y,z-r*1.6)],
                             (.27,.63,.61), (.78,.95,.76), (.33,.71,.71), (.88,.96,.79)))
    return mesh


def eye_sockets():
    for sign in (-1, 1):
        for i, (x, z, slope, w, h, color) in enumerate(((7.25, 5, .23, 2.03, 1.33, (.8,.64,.38)),
                                                       (7.82, 1.35, .055, 1.08, .83, (.61,.82,.71)))):
            normal = kit.unit([sign, .11, slope])
            tangent = kit.unit(kit.cross(normal, [0, 1, .13]))
            basis = kit.basis(normal, kit.cross(tangent, normal), tangent)
            socket = [sign*x, 4-.13*(z-5), z]
            pivot = add3(socket, scale3(normal, .45-1.6*h))
            yield pivot, basis, w, h, color, i


def eyes():
    mesh = []
    for pivot, basis, width, height, iris, _ in eye_sockets():
        def point(a, r, depth, pinch=1):
            z = r*cos(a)
            y = r*sin(a)*pinch
            x = height*sqrt(1.6**2-y*y-z*z)+depth
            return add3(pivot, apply3([x, y*height, z*width], basis))
        for i in range(10):
            a, b = i*tau/10, (i+1)*tau/10
            for radius, depth, color, pinch in ((1, 0, (.025,.08,.11), 1), (.78, .06, iris, 1),
                                                 (.57, .115, (.015,.05,.08), .59)):
                mesh.append(face([point(a,radius,depth,pinch), point(b,radius,depth,pinch), point(0,0,depth)], color))
        mesh.append(face([point(.3,.68,.16), point(1.28,.76,.16), point(.8,.2,.16)], WHITE))
    return mesh


def eyelid(width, height, side):
    def vertex(i, j):
        t = 1.065*(i/3-1)
        radius = height*sqrt(1.6**2-t*t) + .39 - .20*t*t + .03*side
        angle = side*[-.042, .043, .24, .64, 1.22][j] + .22*t*t
        color = [(.02,.05,.08), (.025,.07,.09), (.26,.40,.43), (.24,.39,.42), (.20,.34,.39)][j]
        return [radius*cos(angle), radius*sin(angle), t*width], (.5,.5), color
    return grid(vertex, 6, 4)


def frill(sign):
    def vertex(i, j):
        u, v = i/3, j/15
        lobe = cos(10*pi*v)
        length = 8.7 + 2.2*cos(v*pi) + .66*lobe - 1.5*v
        x = 1.9*sqrt(u) + 2*u + .34*u*lobe
        y = (2.9-5.5*v) + u*(2 - 6*v) + 1.8*sin(pi*u)*(1-v)
        z = -length*u + 1.1*sin(pi*v)
        return [sign*x, y, z], (u,v), scale3(WHITE, .91+.09*lobe)
    return grid(vertex, 3, 15)


def photophores(bottom, top):
    mesh = []
    for sign in (-1, 1):
        for j in range(3):
            t = (j+1)/4
            r = lerp(bottom, top, t)
            a = 1.04 + .14*sin(t*tau)
            def point(da, dy):
                return [sign*(r+.38)*sin(a+da), 17*t+dy, .94*(r+.38)*cos(a+da)]
            mesh.append(face([point(-.15, -.42), point(-.04, 1.2), point(.14,.42), point(.04,-1.1)],
                             (.26,.65,.62), (.85,1,.86), (.33,.72,.74), (.75,1,.92)))
    return mesh


def mandible():
    mesh = []
    stations = [(-1, 6.7, -4.4), (4, 7, -4.1), (9, 5.6, -3.3), (15, 4.6, -2.9),
                (18.5, 3.7, -2.2), (20, 1.7, -1.68)]
    for s in (-1, 1):
        def vertex(i, j):
            z, w, y = stations[j]
            color = [(.4,.5,.49), (.65,.71,.65), (.82,.84,.71), (.4,.54,.51),
                     (.10,.04,.1), (.43,.16,.19)][i]
            x, h = [(0,1), (.66,.89), (1,.44), (.96,.12), (.8,0), (0,.05)][i]
            return [s*w*x, y*h, z], (.5,.5), scale3(color, 1 - .13*(j%2))
        mesh += grid(vertex, 5, len(stations)-1)
        for i in range(5):
            mesh.append([vertex(i,5), vertex(i+1,5), vertex(0,5)])
    return mesh


def paddle(sign):
    stations = [(0, 0, 0, 6.8), (8, 1.3, -1, 8.4), (17, 1.6, -6, 7.2),
                (26, .8, -13, 5.1), (34, -.8, -21, 2.2), (37, -2.1, -25, .14)]
    def vertex(i, j):
        x, y, z, w = stations[j]
        a = tau*i/8
        point = [sign*x, y+sin(a)*w*.32, z+w*cos(a)]
        return scale_vertex(point, 47+1.86*i, 8+10*j, .85+.15*sin(a))
    return grid(vertex, 8, len(stations)-1)


def mantle():
    rings = [(-15, 19, 26, -9), (0, 23, 31, -10), (6, 21, 29, -9),
             (10, 17, 23, -5), (13, 13.5, 16, 0), (16, 10.9, 11.6, 3), (19, 9, 9, 4)]

    def vertex(i, j):
        y, width, depth, offset = rings[j]
        a = (i/12 - .5)*tau
        point = [width*sin(a), y, offset+depth*cos(a)]
        return point, (i/12, j/6), scale3(WHITE, (.77 + .23*j/6)*(.84+.15*cos(a+.5)))
    return grid(vertex, 12, len(rings)-1)


def head_pose(f):
    rise = ease_out(span(f, 85, 110), 1.86)
    turn = smooth(span(f, 82, 124))
    lean = smooth(span(f, 140, 165))
    pos = [-20 + 35*rise - 28*turn + 13*lean, -22 + 83*rise + 8*pulse(f, 103, 13, 24) - 10*lean,
           -45 + 20*rise - 6*turn + 17*lean]
    angle = [-37 + 39*rise + 11*turn - 21*lean, 35 - 67*turn + 48*lean, -12*rise + 22*turn - 13*lean]
    gape = .025 + .68*pulse(f, 102, 10, 22) + .16*pulse(f, 163, 8, 12)
    if 169 <= f < 212:
        pull = smooth(span(f, 169, 180))
        swing = smooth(span(f, 182, 189))
        dip = pulse(f, 190, 5, 10)
        settle = smooth(span(f, 191, 211))
        pos = [-12*pull + 17*swing + 6*settle, 51 + 12*pull - 25*swing - 5*dip + 4*settle,
               -14 - 56*pull + 82*swing - 15*settle]
        angle = [-8 - 52*pull + 58*smooth(span(f, 183, 189)) + 11*dip - 6*settle,
                 6 - 17*pull + 7*swing + 4*settle, -3 - 4*pull + 13*swing - 6*settle]
        gape = .16 + .26*pull + .74*smooth(span(f, 181, 186)) - .91*smooth(span(f, 195, 211))
    if f >= 265:
        bow = smooth(span(f, 265, 295))
        nuzzle = pulse(f, 312, 17, 25)
        rotation = author.euler([9+12*bow+4*nuzzle, 18*(1-bow)+3*nuzzle, -10+10*bow-9*nuzzle])
        muzzle = [-6+6*bow+.61*nuzzle, 39-22.2*bow-.8*nuzzle, -13+8*bow+.5*nuzzle]
        return sub3(muzzle, apply3([0,1,20], rotation)), rotation, .11*(1-bow)
    return pos, author.euler(angle), gape


def guardian(move):
    eff = Effect(move, 1, "genjuu")
    radii = [(10.7,8.1), (8.3,6.4), (6.6,5.6), (5.8,5.2)]
    spans = [eff.part(f"neck{i}", "skin", neck(a,b), True) for i,(a,b) in enumerate(radii)]

    head = eff.part("crown", "scales", crown(), True)
    details = eff.part("markings", "pearl", markings(), True)
    body = eff.part("mantle", "skin", mantle(), True)
    gaze = eff.part("eyes", "pearl", eyes(), True)
    jaw = eff.part("jaw", "pearl", mandible(), True)
    fins = [eff.part(f"paddle{i}", "scales", paddle(s), True) for i, s in enumerate((-1, 1))]
    frills = [eff.part(f"gill{i}", "frill", frill(s), True) for i, s in enumerate((-1, 1))]
    lights = [eff.part(f"lumen{i}", "pearl", photophores(a,b)) for i,(a,b) in enumerate(radii)]
    lids = []
    for i, (pivot, basis, width, height, _, delay) in enumerate(eye_sockets()):
        for side, name in ((1, "upper"), (-1, "lower")):
            tr = eff.part(f"{name}{i}", "pearl", eyelid(width, height, side), True, polygon_id=29)
            lids.append((tr, pivot, basis, side, delay))
    for f in eff.keys:
        if f < 88:
            continue
        pos, rot, gape = head_pose(f)
        drive = pulse(f, 188, 9, 25)
        lift = pulse(f, 114, 25, 38) + pulse(f, 182, 13, 11)
        arch = pulse(f, 181, 12, 7)
        breach = 26*(1-smooth(span(f, 88, 96)))
        base = [-4 + 5*sin(.056*f), -5+10*lift-breach, -48-13*arch+19*drive]
        shoulders = author.euler([2+4*lift+14*drive, 6*sin(f*.07), 5*sin(.08*f)])
        body.show(f, base, shoulders)
        for fin, s in zip(fins, (-1, 1)):
            beat = 39*pulse(f, 114, 19, 15) + 38*pulse(f, 181, 12, 8)
            fin.show(f, add3(base, apply3([s*16, 4, -1], shoulders)), author.euler([-7, -s*23, s*(beat-14)]))
        root = add3(base, apply3([0, 15, 3], shoulders))
        top = add3(pos, apply3([0,1,-3], rot))
        bend = 7*sin(f*.076) - 7*drive
        points = [root]
        for t in (.24, .51, .78):
            curve = sin(pi*t)
            points.append(add3(lerp3(root, top, t), [bend*curve, (5+5*drive)*curve, (15*arch-6)*curve]))
        points.append(top)
        for i, (tr, a, b) in enumerate(zip(spans, points, points[1:])):
            delta = sub3(b, a)
            y = kit.unit(delta)
            x = kit.unit(sub3([1, 0, 0], scale3(y, y[0])))
            basis = kit.basis(x, y, kit.cross(x, y))
            stretch = [1, sqrt(kit.dot(delta, delta))/17, 1]
            tr.show(f, a, basis, stretch)
            beat = f - 3*i
            glow = pulse(beat, 97, 10, 18) + pulse(beat, 178, 16, 15) + .45*pulse(beat, 291, 13, 19)
            lights[i].show(f, a, basis, stretch, 10+20*glow)
        spread = pulse(f, 102, 12, 26) + pulse(f, 186, 16, 24) - .58*smooth(span(f, 272, 299))
        for tr, sign in zip(frills, (-1, 1)):
            anchor = add3(pos, apply3([sign*6.9, 4.2, -2.7], rot))
            sweep = author.euler([3*sin(f*.21)+11*spread, -sign*(3+19*spread), sign*3*sin(.19*f)])
            tr.show(f, anchor, author.mul3(sweep, rot))


        for tr in (head, details, gaze):
            tr.show(f, pos, rot)
        for lid, pivot, basis, side, delay in lids:
            beat = f-delay
            close = pulse(beat, 135, 3, 4) + smooth(span(beat, 294, 302)) - smooth(span(beat, 320, 329))
            angle = lerp(side*45, -10, close)
            rotation = author.mul3(author.axis(2, angle), author.mul3(basis, rot))
            lid.show(f, add3(pos, apply3(pivot, rot)), rotation)
        jaw.show(f, pos, author.mul3(author.axis(0, 36*gape), rot))
    eff.save()


def wave(profile, repeats, depth=1):
    columns = 22

    def vertex(i, j):
        a = (i/columns - .5) * 4.9
        peak = (1 + .1*sin(3*a) + .065*cos(6*a) + .035*sin(11*a)) * (1 - smooth(span(abs(a), 1.46, 2.45)))
        r, h = profile[j]
        r += 2.4*sin(3*a+.045*h)
        point = [r*sin(a), (h+2)*peak-2, -r*cos(a)]
        return point, (i*repeats/columns, j*depth/(len(profile)-1)), WHITE
    return grid(vertex, columns, len(profile)-1)


def fountain():
    def vertex(i, j):
        a = i * tau/32
        r = 26 + 18 * (1 - j)
        h = (1 - j) * (25 + 8 * cos(a * 7) + 6 * cos(11 * a))
        return ([r * sin(a), h, r * cos(a)], (i/4, j), WHITE)
    return grid(vertex, 32, 1)


def whirlpool():
    def vertex(i, j):
        a = i * tau / 36
        r = 12 + j * 3 + 1.15 * sin(a * 4 + j)
        h = (2 - j) * (1.45 + .8 * cos(a * 11))
        return ([r * sin(a), h, r * cos(a)], (i/6, j * .5), WHITE)
    return grid(vertex, 36, 2)


def sea(move):
    eff = Effect(move, 2, "tidal")
    sky = eff.part("depths", "abyss", panel(145, 110), True)
    ocean = eff.part("ocean", "swell", grid(lambda i, j: ([(i-3)*48, 0, (j-3)*48], (i, j), WHITE), 6, 6))
    breaker = eff.part("breaker", "swell", wave([(30,39), (36,45), (43,41), (45,30), (40,14), (25,-2)], 7, 2.2),
                       scroll=(.027,.106))
    crest = eff.part("crest", "spume", wave([(33,54), (26,35)], 9), scroll=(.115,0))
    lip = eff.part("lip", "froth", wave([(37,49), (21,31)], 12), scroll=(-.072,0))
    spray = eff.part("spindrift", "spray", fountain())
    currents = [eff.part(f"current{i}", "foam", whirlpool()) for i in range(2)]
    for f in eff.keys:
        eye, look = move.camera(f)
        if 86 <= f < 212:
            back = add3(eye, scale3(kit.unit(sub3(look, eye)), 248))
            sky.show(f, back, kit.billboard(back, eye), 1, 31 * smooth(span(f, 86, 94)))
        for i, tr in enumerate(currents):
            start, end = ((48, 82), (59, 96))[i]
            if start <= f < end:
                u = span(f, start, end)
                radius = (.88 + .56*i) * ease_out(u) * (1 - .39*smooth(span(u, .73, 1)))
                pos = [0, .58, -43*i]
                tr.show(f, pos, kit.yaw((1-2*i)*f*11), [radius, .75+sin(u*pi)*.75, radius],
                        30 * (1 - smooth(span(u, .74, 1))))
        if f >= 69:
            u = smooth(span(f, 69, 98))
            retreat = smooth(span(f, 276, 333))
            level = .41 + 1.3*pulse(f, 133, 38, 63) + 2.9*pulse(f, 155, 18, 15)
            ocean.show(f, [0, level, -31 + 8*sin(f*.074)], kit.yaw(f*.85), .31+1.13*u, 30*u - 21*retreat)
        for a, b, c, height in ((79, 97, 119, 1.09), (174, 189, 204, .59), (265, 272, 290, .26)):
            if a < f < c:
                travel = span(f, a, c)
                h = height * pulse(f, b, b-a, c-b)
                pos = [0, -1, -43 + 44*travel]
                yaw = kit.yaw(-34+72*travel)
                width = .33 + 1.6 * ease_out(travel, 1.55)
                alpha = 30*min(1, h*8)
                breaker.show(f, pos, yaw, [width, h, width*.85], alpha)
                crest.show(f, pos, yaw, [width, h, width*.85], alpha)
                spill = smooth(span(travel, .3, .8))
                lip.show(f, pos, yaw, [width, h*(1.07-.51*spill), width*(.85-.23*spill)], alpha)
        for a, length, height in ((74, 16, .42), (86, 27, 1.72), (113, 32, .36), (181, 27, .86),
                                  (265, 23, .33), (313, 20, .15)):
            if a <= f < a+length:
                t = (f-a)/length
                radius = .45 + 1.3*t
                behind = a == 181
                depth = min(radius, .68) if behind else radius
                yaw = -12+22*t if behind else f*5
                spray.show(f, [0, 0, -39+18*t], kit.yaw(yaw),
                           [radius, height*4*t*(1-t), depth], 30*(1-t*t))
    eff.save()


def surge(profile, repeats, depth=1):
    columns = 14

    def vertex(i, j):
        a = (i/columns - .5)*3.55
        r, z, light = profile[j]
        r *= 1 + .047*cos(7*a) + .033*sin(11*a)
        z += r*(1.3*sin(9*a) - 2.8*a*a)
        point = [32*sin(a)*r, 34*cos(a)*r, z]
        return point, (i*repeats/columns, j*depth/(len(profile)-1)), (light, light, 1)
    return grid(vertex, columns, len(profile)-1)


def impact_spray():
    def vertex(i, j):
        u = i/18
        side = 2*u-1
        height = (10 + 3*sin(9*pi*u) + 2*cos(17*pi*u))*(1-j)
        point = [side*(29-11*j), height, -3-9*side*side-1.2*height]
        return point, (u*4, j), WHITE
    return grid(vertex, 18, 1)


def droplets():
    rng = random.Random(9740)
    mesh = []
    for _ in range(40):
        a = tau * rng.random()
        r = .52 + .57 * rng.random()
        p = [r * cos(a), r * sin(a), rng.uniform(-.7, .7)]
        x = [.017 * sin(a), -.017 * cos(a), 0]
        y = scale3(p, rng.uniform(.03, .13))
        mesh.append(face([sub3(p, x), add3(p, y), add3(p, x), sub3(p, y)], AQUA, WHITE, SKY, PEARL))
    return mesh


def pressure(move):
    eff = Effect(move, 3, "resonance")
    gleam = eff.part("flash", "light", panel(12, 12))
    glints = [eff.part(name, "light", panel(length, 1.38)) for name, length in (("flare", 15), ("spark", 8))]
    barrel = [(.02,-1,.97), (.46,-8,.78), (.77,-6,.71), (.69,2,.94), (.88,4,1),
              (1,-4,1), (.70,-13,.92), (.21,-20,.85), (.095,-27,.97), (.055,-36,1)]
    front = eff.part("breaker", "swell", surge(barrel, 5, 2.6), scroll=(.038,.145))
    foam = eff.part("froth", "spume", surge([(1.14,1,1), (.85,6,1), (.57,4,1)], 8), scroll=(.13,0))
    spray = eff.part("mist", "froth", surge([(1.07,-5,1), (.25,-19,1), (.09,-27,1)], 5),
                     scroll=(-.075,0))
    wash = eff.part("wake", "spray", impact_spray(), scroll=(.08,0))
    drops = eff.part("droplets", "pearl", droplets())
    strokes = [(s, eff.part("trail"+s, "spray", panel(1, 1))) for s in ("L", "R")]
    poses = move.defender(kit.node_list("model/char/pbb/pbb000000.nsbmd"), 0)
    for f in eff.keys:
        eye, look = move.camera(f)
        for side, trail in strokes:
            for start, end in ((80, 91), (171, 182), (183, 199)):
                if start < f < end:
                    chain = ["arm3"+side, "arm2"+side, "arm1"+side, "chest", "waist", "root"]
                    a = kit.world_point(poses, chain, f)
                    b = kit.world_point(poses, chain, max(f-3, start))
                    length = sqrt(kit.dot(sub3(a,b), sub3(a,b)))
                    if length > .8:
                        trail.show(f, lerp3(a,b,.5), kit.ribbon(b,a,eye), [1.5, length*.58, 1],
                                   min(21, 3*length) * sin(pi*span(f,start,end)))

        def flash_at(pos, radius, alpha):
            gleam.show(f, pos, kit.billboard(pos, eye, f*7), radius, alpha)

        def burst(pos, size, alpha):
            drops.show(f, pos, kit.billboard(pos, eye, f*1.2), size, alpha)

        if 41 <= f < 61:
            pos = [0, 11.4, 7.8]
            v = pulse(f, move.CLAP, 3, 13)
            flash_at(pos, .67 * v, 30 * v)
            if f >= move.CLAP:
                u = span(f, move.CLAP, 59)
                burst(pos, 16 * ease_out(u), 31 * (1-u))
        elif 66 <= f < 140:
            t = span(f, 82, 124)
            u = 4*t*(1-t)
            pos = [0, 3 + u * 39, -32+32*t]
            burst(pos, 12 + t*58, 28*u)
            v = pulse(f, move.BURST, 6, 12)
            flash_at([0, 14, -28], 6 * v, 30 * v)
        elif 140 <= f < 169:
            pos, rot, _ = head_pose(f)
            iris = add3(pos, apply3([8.14, 4.1, 5.2], rot))
            age = f - move.GLINT
            bright = smooth(span(age, -5, 0)) * (1 - smooth(span(age, 6, 13)))
            flash_at(iris, .47*bright, 30*bright)
            for i, ray in enumerate(glints):
                flare = smooth(span(age, i-3, i)) * (1 - smooth(span(age, 6, 11+i)))
                if flare:
                    spin = 12 + 90*i - .9*age
                    ray.show(f, iris, kit.billboard(iris, eye, spin), [sqrt(flare), flare, 1], 30*flare)
        elif 169 <= f < 212:
            pos, rot, gape = head_pose(f)
            throat = add3(pos, apply3([0, -2.5*gape, 7], rot))
            flash_at(throat, .06 + .91*pulse(f, 187, 8, 12), 28)
            if f >= move.ROAR:
                t = span(f, move.ROAR, 211)
                release = smooth(span(f, move.ROAR, 189))
                start, rotation, _ = head_pose(min(f, 189))
                origin = add3(start, apply3([0, -3-6*release, 8+16*release], rotation))
                pos = lerp3(origin, [0, 1, 113], ease_out(t, 1.24))
                radius = .054 + 1.42*ease_out(t, 1.51)*smooth(span(f, 186, 190))
                exit_point = add3(pos, [0, 7, -23*radius])
                tail = lerp3(throat, exit_point, smooth(span(f, 192, 198)))
                delta = sub3(pos, tail)
                z = kit.unit(delta)
                x = kit.unit(kit.cross([0, 1, 0], z))
                aim = kit.basis(x, kit.cross(z, x), z)
                length = sqrt(kit.dot(delta, delta))/36
                for tr in (front, foam, spray):
                    tr.show(f, pos, aim, [radius, radius, length], 30*(1-t**6))
                burst(pos, radius*30, 28)
        elif 212 <= f < 265:
            travel = f-move.HIT
            if travel < 10:
                z = 46 + travel * 4.6
                size = 1.04 + .009*travel
                for tr in (front, foam, spray):
                    tr.show(f, [0, .2, z], author.euler([-7, 0, travel * 1.6]), size,
                            30*(1 - smooth(span(travel, 0, 9))))
                if travel >= 0:
                    spray_height = pulse(f, move.HIT+3, 4, 7)
                    wash.show(f, [0, 0, z], IDENTITY, [.48+.083*travel, spray_height, 1], 28*spray_height)
            v = pulse(f, move.HIT, 2, 10)
            flash_at([8, 12, 46], v * 3.2, 30*v)
            if move.HIT <= f < 246:
                u = span(f, move.HIT, 247)
                burst([0, 12, 46+u*42], 9+u*34, (1-u)*30)
            if f >= 246:
                t = span(f, 246, 262)
                burst([0, 2, 95], [24*t, 10*sin(t*pi), 13*t], 30*(1-t))
        elif f >= 265:
            u = span(f, 267, 327)
            burst([0, 6+18*u, -9], [15+3*u, 14, 9], 12*sin(u*pi))
    eff.save()


def build(move):
    guardian(move)
    sea(move)
    pressure(move)
