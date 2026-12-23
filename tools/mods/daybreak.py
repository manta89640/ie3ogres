"""Build Daybreak, a floodlit rooftop above the city."""
from collections import defaultdict
from math import cos, exp, pi, sin
from pathlib import Path
from random import Random
import struct

from PIL import Image

from stadium import Stadium, effectmodel, nsbmd, texture


def palette(colors):
    rgb = struct.iter_unpack('BBB', bytes.fromhex(colors))
    return struct.pack('<16H', *(sum(round(v*31/255) << (5*i) for i, v in enumerate(c)) for c in rgb))


def hologram(art, name):
    with Image.open(art / (name + '.png')) as sign:
        indices = sign.tobytes()
        colors = list(struct.iter_unpack('BBB', bytes(sign.getpalette()[:48])))
        opacity = (2, 4, 3, 4, 5, 6, 7, 6, 4, 6, 7, 6, 4, 5, 6, 7)
        return effectmodel.texture(name, sign.width, sign.height, indices, [opacity[i] for i in indices],
                                   colors, effectmodel.FORMAT_A3I5)


def light_texture(name):
    rng = Random(2814)
    opacity = []
    for row in range(32):
        y = row/31
        drift = rng.uniform(-.14, .14)
        glint = rng.choice((.45, .75, 1, 1.25))
        for column in range(32):
            x = column/15.5-1
            if name == 'halo':
                radius = x*x + (2*y-1)**2
                strength = 13*exp(-3.5*radius) + 3*exp(-17*radius)
            else:
                spread = (x+drift)**2
                shine = .38*exp(-3*spread) + rng.random()*exp(-20*spread)
                strength = min(30, 39*shine*glint*(1-y)**.56)
            opacity.append(round(strength))
    return effectmodel.texture(name, 32, 32, [0]*1024, opacity, [(255, 255, 255)])


def skyline():
    walls = []

    def edge(step, y, v, tint):
        angle = step*pi/8
        return ((410*sin(angle), y, -410*cos(angle)), (step/4 + .38, v), tint)

    for i in range(16):
        bottom = [edge(j, -12, .997, (1, .84, .95)) for j in (i, i+1)]
        rim = [edge(j, 211, .004, (1, 1, 1)) for j in (i, i+1)]
        walls.append(bottom + rim[::-1])
        # Sample one dark texel so the panorama's top row doesn't stretch into rays.
        night = (.5/256, .5/128)
        cap = [(point, night, tint) for point, _, tint in rim]
        walls.append(cap + [((0, 425, 0), night, (.37, .32, .62))])
    return walls


class DaybreakStadium(Stadium):
    def light_overhead(self, field, grass):
        # The stock mesh bakes green shadows into the vertices as well as the palette.
        for shape in field['shapes']:
            commands = bytearray(shape['dl'])
            pos = 0
            while pos < len(commands):
                ops = commands[pos:pos+4]
                pos += 4
                for op in ops:
                    if op == 0x20:
                        green = (struct.unpack_from('<I', commands, pos)[0] >> 5) & 31
                        red = min(31, green+3)
                        struct.pack_into('<I', commands, pos, red | green << 5 | 31 << 10)
                    pos += nsbmd.GX_ARGS[op]*4
            shape['dl'] = bytes(commands)
        return palette('28204a 344379 585292 5f5798 645d9e 6964a7 61589b 8d7cbf '
                       '321844 692876 af408e 8aaad0 ef80d7 a7dce6 ccffff f5ffff')

    def stage_textures(self, surfaces):
        textures = super().stage_textures(surfaces)
        surfaces['sky'] = skyline()
        textures['sky'] = texture(self.art, 'sky')
        textures['sky']['palette'] = palette('361749 461e5e 55236e 632c84 773592 6253a4 8639af 7173b5 '
                                             '963fb9 83aacf a855c6 a4f4ec be4ad1 c875e2 e05cde ff9bff')
        for name in ('birth', 'dawn'):
            textures[name] = hologram(self.art, name)
        textures['pitch']['palette'] = palette('3a2b65 433370 493777 523b7f 56428a 59468c 604d96 695698 '
                                               '6e5d9a 7466a4 9584c5 a6c9e2 d6f7ff efffff ffffff ffffff')
        del textures['apron']
        for name in ('halo', 'reflection'):
            textures[name] = light_texture(name)
        return textures


DAYBREAK = DaybreakStadium(154, '99g14', '夜明けスタジアム', Path(__file__).with_suffix(''))


def stadium():
    surfaces = defaultdict(list)
    for side in (-1, 1):
        for end in (-1, 1):
            def turf(x, z):
                u, v = 127.6-124.6*x/68, .8+191.9*z/105
                tint = (1, .86, 1) if x == 51 else (.7, .92, 1)
                if z == 93:
                    tint = (1, .67, .93)
                return ((side*x, 0, end*z), (u/128, v/256), tint)
            for left, right in ((0, 51), (51, 68)):
                for near, far in ((0, 93), (93, 105)):
                    surfaces['pitch'].append([turf(left, near), turf(left, far), turf(right, far), turf(right, near)])

    def panel(name, a, b, c, d, repeat=1, bottom=1, top=1, rows=1):
        corners = [(a, 0, rows, bottom), (b, repeat, rows, bottom), (c, repeat, 0, top), (d, 0, 0, top)]
        surfaces[name].append([(p, (u, v), (light,)*3) for p, u, v, light in corners])

    for side in range(4):
        end = side % 2 == 0
        span, depth = (68, 105) if end else (105, 68)

        def point(x, y, offset):
            z = -depth-offset
            return ((x, y, z), (-z, y, x), (-x, y, -z), (z, y, -x))[side]

        def face(name, left, right, low, high, **options):
            panel(name, point(left, *low), point(right, *low), point(right, *high), point(left, *high),
                  **options)

        def band(name, low, high, **options):
            face(name, -span-low[1], span+low[1], low, high, **options)

        bays = 6 if end else 8
        band('concrete', (0, 0), (0, 17), repeat=bays, top=.66)
        band('rail', (0, 17), (4, 17), repeat=bays*2)
        band('concrete', (4, 17), (10, 31), repeat=bays, top=.55)
        band('strip', (10, 31), (11.5, 31), repeat=bays)
        face('supporters', -span-16, span+16, (4, 17), (9, 17), repeat=bays-1, bottom=.54, top=.83)

        def block(name, x, base, height, offset, width, depth, light=1):
            left, right = x-width/2, x+width/2
            face(name, left, right, (base, offset), (height, offset),
                 repeat=max(1, width/28), rows=max(.25, (height-base)/57), bottom=light, top=light*.84)
            edges = (left, right) if abs(x) < 60 else (min((left, right), key=abs),)
            for edge in edges:
                panel(name, point(edge, base, offset), point(edge, base, offset+depth),
                      point(edge, height, offset+depth), point(edge, height, offset),
                      rows=max(.25, (height-base)/57), bottom=light*.72, top=light*.62)
            face('concrete', left, right, (height, offset), (height, offset+depth), top=.52, bottom=.65)

        # Beyond the low roof parapet, each street ends at a stepped broadcast tower.
        block('tower', 37, 0, 94, 145, 43, 36)
        block('tower', 37, 94, 103, 149, 31, 27)
        block('tower', 37, 103, 111, 154, 18, 17)
        face('girder', 36, 38, (111, 157), (143, 157))
        face('beacon', 33.5, 40.5, (110, 156), (144, 156), rows=6)
        for x, width, height, offset in [(-104, 43, 106, 77), (-53, 27, 53, 94),
                                         (-16, 24, 44, 125), (99, 41, 69, 103)]:
            block('windows' if x < 0 else 'tower', x, 0, height, offset, width, 29, .78)
            face('tower', x-8, x+5, (height, offset+3), (height+6, offset+3), rows=.1)
            face('girder', x-1, x+1, (height, offset), (height+13, offset))
        for x, height in ((-69, 77), (-31, 85), (3, 67), (85, 97)):
            face('windows', x-10, x+10, (0, 193), (height, 193), rows=1.5)
            face('strip', x-3, x+3, (height, 193), (height+1, 193))
        for sign in (-1, 1):
            x = (span+12)*sign
            face('girder', x-1, x+1, (8, 38), (34, 38), rows=4)
            face('lamps', x-8, x+8, (30, 37), (36, 38), repeat=3)
            face('strip', x-8, x+8, (29, 37), (30, 37))

        def marquee(name, x, base, height, offset, width, slant=0):
            left, right = x-width/2, x+width/2

            def corner(u, y, back=0):
                return point(left+width*u, y, offset+u*slant+back)

            if name == 'birth':
                panel(name, corner(0, base), corner(1, base), corner(1, height), corner(0, height))
                face('strip', left, right, (base-2, offset+slant/2), (base, offset+slant/2))
                return
            if name in ('love', 'dawn'):
                for u in (0, 1):
                    panel('girder', corner(u, base), corner(u, base, 3), corner(u, height, 3),
                          corner(u, height), rows=3)
                panel('girder', corner(0, height), corner(1, height), corner(1, height, 3), corner(0, height, 3))
            panel(name, corner(0, base), corner(1, base), corner(1, height), corner(0, height),
                  bottom=.84)
            face('girder', x-1, x+1, (0, offset+slant/2+2), (base, offset+slant/2+2), rows=3)

        marquee('love', -69, 34, 108, 63, 21, 3)
        marquee('city', -43, 47, 60, 67, 28)
        marquee('dawn', -49, 70, 84, 56, 62)
        marquee('birth', 56, 13, 112, 65, 19, -8)
        marquee('dream', 76, 5, 47, 49, 12, -3)
        marquee('club', -64, 11, 19, 41, 40)
        face('dawn', -23, 3, (12, 43), (18, 43))
        face('dream', -11, -6, (24, 118), (45, 118), bottom=.65, top=.88)
        marquee('radio', 54, 9, 18, 38, 27)
        for x in (-span-34, span+34):
            face('girder', x-1, x+1, (0, 51), (116, 51), rows=8)
        for start, finish, sag in ((103, 88, 11), (98, 92, 10), (72, 119, 4),
                                    (54, 33, 5), (52, 32, 5), (31, 16, 3)):
            def wire(t, lift):
                y = start + (finish-start)*t - 4*sag*t*(1-t)
                return point((span+34)*(2*t-1), y+lift, 48)
            spans = 3 if sag > 4 else 2
            for i in range(spans):
                a, b = i/spans, (i+1)/spans
                panel('girder', wire(a, 0), wire(b, 0), wire(b, .54), wire(a, .54), bottom=.45, top=.56)
        pink = (1, .27, .77)
        orchid = (.77, .51, 1)
        cyan = (.29, .94, 1)

        def light(name, left, right, low, high, color):
            vertices = [(left, low, 0, 1), (right, low, 1, 1), (right, high, 1, 0), (left, high, 0, 0)]
            surfaces[name].append([(point(x, *loc), (u, v), color) for x, loc, u, v in vertices])

        light('halo', -span, span, (-52, 86), (101, 86), (.91, .27, 1))
        light('halo', 10, 64, (85, 153), (169, 153), pink)
        light('halo', -107, 9, (43, 54), (111, 54), pink)
        light('halo', -81, -5, (27, 65), (80, 65), cyan)
        light('halo', 20, 92, (-14, 54), (139, 54), orchid)
        light('halo', 19, 89, (-9, 37), (35, 37), (1, .19, .36))
        for x, width, length, color in ((-48, 31, 91, pink), (-32, 23, 78, cyan), (15, 18, 87, pink),
                                         (38, 26, 103, orchid), (51, 20, 71, pink)):
            light('reflection', x-width, x+width, (.18, 17-length), (.18, 17), color)
    # Draw the soft lights after the solid buildings.
    for name in ('halo', 'reflection'):
        surfaces[name] = surfaces.pop(name)
    return surfaces


if __name__ == '__main__':
    DAYBREAK.install(stadium())
