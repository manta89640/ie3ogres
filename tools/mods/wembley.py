"""Build the Wembley bowl with the North Stand on the positive X touchline."""
from math import cos, pi, sin
from pathlib import Path

from stadium import Stadium, pitch

WEMBLEY = Stadium(153, '99g13', 'ウェンブリー', Path(__file__).with_suffix(''))


def stadium():
    surfaces = pitch()

    def panel(name, a, b, c, d, repeat=1, bottom=1, top=1, v0=0, v1=1):
        corners = ((a, 0, v1, bottom), (b, repeat, v1, bottom), (c, repeat, v0, top), (d, 0, v0, top))
        if a == b:
            corners = corners[1:]
        surfaces[name].append([(p, (u, v), (light,)*3) for p, u, v, light in corners])

    def section(a, b, bays, corner=False):
        def band(name, low, high, repeat=bays, **options):
            panel(name, a(*low), b(*low), b(*high), a(*high), repeat, **options)

        band('apron', (0, 0), (0, 23), top=.69)
        band('boards', (0, 17), (3, 17.5))
        band('wall', (0, 23), (4, 23), bottom=.6)
        band('terrace', (4, 23), (28, 69), top=.74)
        upper = 2 if corner else bays
        band('soffit', (28, 69), (30, 58), bottom=.38, top=.63)
        band('ribbon', (30, 58), (34, 58), repeat=upper, top=.91)
        band('terrace', (34, 58), (44, 75), repeat=upper, bottom=.9, top=.7, v0=.16, v1=.72)
        band('suites', (44, 75), (52, 75), repeat=upper, bottom=.8, top=.58)
        band('soffit', (52, 75), (53, 65), bottom=.4, top=.7)
        band('ribbon', (53, 65), (56, 65), repeat=upper, bottom=.76, top=.87)
        band('terrace', (56, 65), (84, 103), repeat=upper, bottom=.85, top=.54)
        band('clerestory', (84, 103), (94, 103), repeat=upper, bottom=.78)
        band('roof', (94, 103), (101, 10), repeat=max(1, bays//2), bottom=.5, top=.9)
        band('truss', (91, 10), (102, 10), bottom=.82)

    for side in range(4):
        end = side % 2 == 0
        span, depth = (68, 105) if end else (105, 68)

        def point(x, y, r):
            z = -depth-r
            return ((x, y, z), (-z, y, x), (-x, y, -z), (z, y, -x))[side]

        def face(name, left, right, low, high, **options):
            panel(name, point(left, *low), point(right, *low), point(right, *high), point(left, *high), **options)

        def stand(x):
            def position(y, r):
                rise = 0 if end else max(0, (y-56)/28) * min(1, (span-abs(x))/70) * 7
                return point(x, y+rise, r)
            return position

        def corner(theta):
            return lambda y, r: point(span+r*sin(theta), y, r*cos(theta))

        edges = [-68, 68] if end else [-105, -35, 35, 105]
        for left, right in zip(edges, edges[1:]):
            section(stand(left), stand(right), 7 if end else 3)
        face('supporters', -span, span, (4, 23), (10, 23), repeat=3 if end else 5)
        for i in range(3):
            section(corner(i*pi/6), corner((i+1)*pi/6), 1, corner=True)

        for x in (range(-68, 68, 34) if end else range(-105, 105, 30)):
            at = stand(x)
            panel('truss', at(87, 103), at(91, 10), at(101, 10), at(94, 103), 3, bottom=.69, top=.87)
            height = at(91, 10)[1]
            face('lamps', x-4, x+4, (height-2, 8), (height+2, 13), repeat=2)

        if end:
            face('screen', -27, 27, (56, 62), (75, 63))
            face('soffit', -27, 27, (75, 63), (75, 91), repeat=4, top=.45)
            for sign in (-1, 1):
                x = 27*sign
                panel('wall', point(x, 56, 62), point(x, 56, 65), point(x, 75, 91),
                      point(x, 75, 63), bottom=.41, top=.76)
                x = sign*68
                face('steel', x-.14, x+.14, (0, 0), (4, 0))
                panel('flag', point(x, 2.5, 0), point(x+2*sign, 2.5, .7),
                      point(x+2*sign, 4, .7), point(x, 4, 0))
        else:
            for x in (-89, -66, -43, 43, 66, 89):
                face('entry', x-4, x+4, (19, 49), (24, 49), top=.88)
                face('wall', x-4, x+4, (24, 49), (24, 62), top=.55, bottom=.79)
            for x in (-88, 88):
                face('tunnel', x-6, x+6, (0, 16), (10, 24))
                face('track', x-6, x+6, (10, 24), (10, 35), top=.68)

        if side == 1:
            face('tunnel', -9, 9, (0, 12), (10, 23))
            face('track', -9, 9, (10, 23), (10, 36), top=.53)
            for sign in (-1, 1):
                x = 9*sign
                panel('wall', point(x, 0, 12), point(x, 0, 25), point(x, 10, 23), point(x, 4, 12))
                face('bench', x, 36*sign, (0, 13), (7, 24), repeat=2)
                face('bench', x, 36*sign, (7, 24), (12, 38), repeat=2)
                face('steel', x, 36*sign, (7, 24), (8, 24), repeat=3)
            face('royal', -21, 21, (27, 53), (35, 53))
            face('bench', -21, 21, (35, 53), (42, 69), repeat=3)
            face('steel', -21, 21, (27, 53), (27, 68), repeat=4, top=.42)
        if side == 3:
            face('suites', -27, 27, (59, 65), (67, 65), repeat=3)
            face('steel', -27, 27, (67, 65), (67, 81), repeat=6, top=.48)
            face('bench', -20, 20, (68, 75), (77, 87), repeat=3, top=.64, bottom=.78)

    # The inclined lattice has two visible faces and a fan of roof stays.
    def arch(angle, radius, offset):
        y = radius*cos(angle)
        return (113 + y*.24 + offset, y, 311*sin(angle))

    for i in range(-10, 10):
        a, b = i*pi/20, (i+1)*pi/20
        panel('lattice', arch(a, 258, -5), arch(b, 258, -5), arch(b, 271, -5), arch(a, 271, -5))
        panel('lattice', arch(a, 258, 6), arch(b, 258, 6), arch(b, 258, -5), arch(a, 258, -5),
              top=.86, bottom=.65)
    for i in range(-6, 7):
        z = i*17
        a = i*pi/28
        height = 101 + min(1, (105-abs(z))/70)*11
        panel('steel', (78, height, z-.69), (78, height, z+.69), arch(a+.002, 260, 0), arch(a-.002, 260, 0),
              bottom=.62, top=.88)
    return surfaces


if __name__ == '__main__':
    WEMBLEY.install(stadium())
