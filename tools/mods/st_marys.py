"""Generate the St Mary’s bowl and prepare its Nitro resources."""
import math
from pathlib import Path

from stadium import Stadium, pitch

ST_MARYS = Stadium(151, '99g11', 'セントメリーズ', Path(__file__).with_suffix(''))


def stadium():
    surfaces = pitch()

    def panel(name, a, b, c, d, repeat=1, top=1, bottom=1, v0=0, v1=1):
        vertices = ((a, 0, v1, bottom), (b, repeat, v1, bottom), (c, repeat, v0, top), (d, 0, v0, top))
        if a == b:
            vertices = vertices[1:]
        surfaces[name].append([(p, (u, v), (light,)*3) for p, u, v, light in vertices])

    # Each stand runs left to right as seen from the centre spot.
    for side in range(4):
        length, depth, bays = (68, 105, 6) if side % 2 == 0 else (105, 68, 10)

        def point(x, y, distance):
            z = -depth - distance
            return ((x, y, z), (-z, y, x), (-x, y, -z), (z, y, -x))[side]

        def face(name, l, r, low, high, **options):
            panel(name, point(l, *low), point(r, *low), point(r, *high), point(l, *high), **options)

        def entrance(x):
            face('entry', x-3, x+3, (16, 37), (21, 37))
            face('carpet', x-3, x+3, (21, 37), (21, 47), bottom=.94, top=.62)
            face('fence', x-3, x+3, (15, 35), (17, 35), repeat=2)
            for edge in (x-3, x+3):
                panel('carpet', point(edge, 15, 35), point(edge, 15, 46),
                      point(edge, 21, 47), point(edge, 21, 37), bottom=.68, top=.9)

        def bay(a, b, count, corner=False):
            def strip(name, low, high, repeat=1, **options):
                panel(name, a(*low), b(*low), b(*high), a(*high), repeat, **options)

            strip('apron', (0, 0), (0, 12), count, top=.84)
            strip('carpet', (0, 12), (0, 19), count, top=.58)
            if side != 1 or corner:
                strip('boards', (0, 14), (3, 14.5), count)
            strip('carpet', (0, 19), (4, 19), count, bottom=.54)
            strip('terrace', (4, 19), (18, 42), count, bottom=1, top=.93, v0=.59)
            strip('terrace', (18, 42), (21, 47), count, bottom=.93, top=.72, v0=.5, v1=.59)
            strip('terrace', (21, 47), (40, 79), count, top=.54, bottom=.72, v1=.5)
            strip('boxes' if side == 1 and not corner else 'fascia', (40, 79), (48, 79), count, top=.59, bottom=.82)
            strip('canopy', (48, 79), (53, 15), count, bottom=.64)
            strip('truss', (52, 15), (64, 15), count)
            strip('fascia', (51, 15), (53, 15), count, bottom=.7)

        def rafter(at):
            panel('rib', at(45, 79), at(51, 15), at(53, 15), at(48, 79), 4)

        bay(lambda y, r: point(-length, y, r), lambda y, r: point(length, y, r), bays)
        face('rib', -length, length, (45, 55), (49, 55), repeat=bays*2, bottom=.85)
        face('canopy', -length, length, (45, 55), (45, 58), repeat=bays, bottom=.58, top=.4)
        face('fence', -length, length, (45, 54.75), (47, 54.75), repeat=bays*2, bottom=.74, top=.74)
        face('fence', -length, length, (3, 18), (5, 18), repeat=bays*2)
        for j in range(bays):
            x = length * (2*j/bays - 1)
            rafter(lambda y, r: point(x, y, r))
            if j % 2 and abs(x) > 7:
                entrance(x+2.6)
            light_bay = j % 2 == 0 if side % 2 else abs(x) > 21
            if j and light_bay:
                face('rib', x-1, x+1, (52, 15), (58, 14))
                face('lamps', x-4, x+4, (56, 14), (60, 15), repeat=2)

        def corner_point(angle):
            return lambda y, r: point(length + r*math.sin(angle), y, r*math.cos(angle))

        for j in range(4):
            a, b = corner_point(j*math.pi/8), corner_point((j+1)*math.pi/8)
            bay(a, b, 1, True)
            if j % 2 == 0:
                rafter(a)

        if side % 2 == 0:
            if side == 0:
                for y in (7, 10, 13, 16):
                    setback = 18 + (y-4)*23/14
                    face('fence', -length, length, (y, setback), (y+1, setback), repeat=18, top=.66, bottom=.58)
            span = 47 if side == 0 else 60
            face('northam' if side == 0 else 'chapel', -span, span, (22, 47), (39, 75.5), bottom=.82, top=.68)
            face('screen', -20, 20, (39, 13), (58, 14))
            face('housing', -20, 20, (39, 13), (39, 17), repeat=4, top=.47, bottom=.78)
            face('housing', -20, 20, (58, 14), (58, 18), repeat=4)
            face('housing', -20, 20, (39, 17), (58, 18), repeat=4, top=.62, bottom=.54)
            for x in (-20, 20):
                panel('housing', point(x, 39, 13), point(x, 39, 17), point(x, 58, 18), point(x, 58, 14))
            for x in (-68, 68):
                face('canopy', x-.12, x+.12, (0, 0), (4, 0))
                tip = x + (2 if x > 0 else -2)
                panel('flag', point(x, 2.7, 0), point(tip, 2.7, .6), point(tip, 4, .6), point(x, 4, 0))
            for x in (-17, 17):
                panel('rib', point(x, 40, 17), point(x, 49, 29), point(x, 53, 29), point(x, 45, 17))
                face('rib', x-1, x+1, (43, 18), (59, 18))
        elif side == 1:
            for l, r in ((-length, -36), (36, length)):
                face('boards', l, r, (0, 14), (3, 14.5), repeat=3)
            face('tunnel', -9, 9, (0, 13), (9, 20))
            face('carpet', -9, 9, (9, 20), (9, 27))
            face('fence', -18, 18, (25, 40), (27, 40), repeat=4)
            for x in (-9, 9):
                panel('carpet', point(x, 0, 10), point(x, 0, 20), point(x, 9, 20), point(x, 5, 10))
                panel('fence', point(x, 5, 10), point(x, 9, 20), point(x, 11, 20), point(x, 7, 10))
            for l, r in ((-36, -9), (9, 36)):
                face('bench', l, r, (0, 12), (5, 19))
                face('housing', l, r, (5, 19), (6, 19), repeat=3)
                face('bench', l, r, (6, 19), (10, 27))
                face('boxes', l, r, (10, 27), (11, 23), repeat=2)
                for x in (l, r):
                    panel('carpet', point(x, 0, 12), point(x, 0, 18), point(x, 10, 27), point(x, 11, 23))
            face('carpet', -18, 18, (19, 41), (29, 57), bottom=.72)
            face('boxes', -16, 16, (20, 40), (25, 40))
            face('bench', -16, 16, (25, 40), (29, 56), repeat=2)
        else:
            for x in (-47, 47):
                face('white_seats', x-4, x+4, (4, 18), (40, 78), top=.58, bottom=.94)
            face('boxes', -13, 13, (32, 64), (39, 64), bottom=.72)
            face('canopy', -13, 13, (39, 64), (39, 78))
            face('fence', -13, 13, (32, 63), (34, 63), repeat=4)
            for x in (-13, 13):
                panel('housing', point(x, 32, 64), point(x, 32, 78), point(x, 39, 78), point(x, 39, 64))

    return surfaces


if __name__ == '__main__':
    ST_MARYS.install(stadium())
