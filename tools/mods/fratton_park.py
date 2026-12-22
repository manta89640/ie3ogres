"""Generate Fratton Park with the Fratton End at negative Z and the Milton End opposite."""
from pathlib import Path

from stadium import Stadium, pitch

FRATTON_PARK = Stadium(152, '99g12', 'フラットンパーク', Path(__file__).with_suffix(''))
FRATTON, NORTH, MILTON, SOUTH = range(4)


class Stand:
    def __init__(self, surfaces, side):
        self.surfaces = surfaces
        self.side = side
        self.end = side in (FRATTON, MILTON)
        self.depth = 105 if self.end else 68
        self.span = 78 if self.end else 112

    def point(self, x, y, setback):
        z = -self.depth - setback
        return ((x, y, z), (-z, y, x), (-x, y, -z), (z, y, -x))[self.side]

    def panel(self, sheet, a, b, c, d, repeat=1, bottom=1, top=1, v0=0, v1=1, u0=0):
        u1 = u0 + repeat
        corners = ((a, u0, v1, bottom), (b, u1, v1, bottom), (c, u1, v0, top), (d, u0, v0, top))
        self.surfaces[sheet].append([(self.point(*pos), (u, v), (shade,)*3) for pos, u, v, shade in corners])

    def band(self, sheet, low, high, repeat=1, left=None, right=None, **options):
        l = -self.span if left is None else left
        r = self.span if right is None else right
        self.panel(sheet, (l, *low), (r, *low), (r, *high), (l, *high), repeat, **options)

    def post(self, x, height, setback, base=0):
        self.band('rail', (base, setback), (height, setback), 1, x-.58, x+.58, bottom=.78, top=.6)
        self.panel('rail', (x, base, setback-.56), (x, base, setback+.56),
                   (x, height, setback+.56), (x, height, setback-.56), bottom=.64, top=.45)

    def roof(self, front, back, bays, wings=True):
        self.band('roof', back, front, bays, bottom=.48, top=.93)
        for i in range(bays+1):
            x = self.span * (2*i/bays-1)
            self.panel('beam', (x, back[0]-4, back[1]), (x, front[0]-2, front[1]),
                       (x, *front), (x, *back), 3, bottom=.82)
        if wings:
            for x in (-self.span, self.span):
                self.panel('braces', (x, 2, front[1]), (x, 2, back[1]), (x, *back), (x, *front),
                           2, bottom=.65, top=.9)
                self.post(x, front[0], front[1])
                if self.end:
                    self.panel('trim', (x*.99, 20, 11), (x*.99, 20, 42),
                               (x*.99, 26, 42), (x*.99, 26, 11), 3, top=.8)
        self.band('zinc', (back[0]-6, back[1]), back, bays, bottom=.48, top=.3)
        for t in (.32, .76):
            y, r = (a+t*(b-a) for a, b in zip(front, back))
            self.band('beam', (y-3, r), (y, r), bays, bottom=.62, top=.8)
            self.band('zinc', (y-3, r), (y-3, r+1), bays, bottom=.65, top=.47)

    def lights(self, positions, height, setback):
        for x in positions:
            self.band('rail', (height-1, setback), (height+3, setback), 1, x-.42, x+.42)
            self.band('lamps', (height+1, setback-.3), (height+5, setback), 1, x-4, x+4)
            self.band('zinc', (height+1, setback-.3), (height+1, setback+1.5), 1, x-4, x+4, top=.42, bottom=.7)
            if self.side != SOUTH:
                self.band('zinc', (height+1, setback+1.5), (height+5, setback+1.5), 1, x-4, x+4, top=.65, bottom=.5)

    def pitchside(self):
        length = 68 if self.end else 105
        self.band('apron', (0, 0), (0, 9), 6 if self.end else 9, -length, length, top=.84)
        self.band('rail', (0, 9), (0, 14), 5, top=.7)
        self.band('rail', (0, 13), (3, 13), 6, bottom=.6)
        self.band('fence', (3, 12.8), (4.4, 12.8), 16, top=.85)
        if self.side == SOUTH:
            for left, right in ((-112, -35), (35, 112)):
                self.band('supporters', (3, 13), (9, 13), 2, left, right)
                self.band('boards', (0, 10), (2.8, 10.5), 3, left, right)
        else:
            self.band('supporters', (3, 13), (9, 13), 4 if self.end else 5)
            self.band('rail', (2.8, 10.5), (2.8, 12), 6, bottom=.8, top=.5)
            self.band('boards', (0, 10), (2.8, 10.5), 5 if self.end else 7)
        height, run = ((32, 60), (29, 52), (17, 39), (29, 52))[self.side]
        for x in (-self.span, self.span):
            self.panel('brick', (x, 0, 13), (x, 0, run), (x, height, run), (x, 3, 13), 2, bottom=.58, top=.75)

    def home(self):
        self.band('terrace', (3, 13), (19, 39), 5, v0=.5, bottom=1, top=.88)
        self.band('terrace', (19, 39), (32, 60), 5, v1=.5, bottom=.88, top=.58)
        for x in (-62, -31, 0, 31, 62):
            self.entrance(x, 17, 35)
        self.roof((43, 10), (37, 60), 10)
        self.band('rail', (41, 10), (44, 10), 6)
        self.band('home', (40.5, 9.5), (46, 9.5), 1, -26, 26)
        self.band('honours', (40.5, 9.5), (46, 9.5), .5, -32, -26)
        self.band('honours', (40.5, 9.5), (46, 9.5), .5, 26, 32, u0=.5)
        for x in (-52, 52):
            self.band('banner', (40.9, 9.7), (44.1, 9.7), 1, x-10, x+10)
        self.lights((-65, -35, 35, 65), 44, 11)

    def milton(self):
        self.band('terrace', (3, 13), (17, 39), 6, v0=.46, bottom=.96, top=.67)
        self.roof((24, 10), (22, 39), 8, False)
        for x in (-74, -32, 32, 74):
            self.post(x, 24, 11)
        self.band('rail', (23, 10), (28, 10), 5)
        for x in (-48, 48):
            self.band('away', (23, 9.6), (28, 9.6), 1, x-26, x+26)
        self.band('screen', (22, 9), (38, 9), 1, -17, 17)
        self.band('rail', (22, 9), (22, 12), 2, -17, 17, top=.48)
        for x in (-17, 17):
            self.panel('zinc', (x, 22, 9), (x, 22, 12), (x, 38, 12), (x, 38, 9), top=.7, bottom=.55)
            self.post(x*.75, 37, 12, 24)
        for x in (-52, -26, 0, 26, 52):
            self.entrance(x, 14, 33)
        self.lights((-58, -24, 24, 58), 28, 12)

    def entrance(self, x, y, r):
        self.band('tunnel', (y, r), (y+4, r), 1, x-3, x+3, top=.75)
        self.band('fence', (y, r-3), (y+2, r-3), 1, x-3, x+3)
        self.band('zinc', (y+4, r), (y+4, r+6), 1, x-3, x+3, bottom=.76, top=.55)
        for edge in (x-3, x+3):
            self.panel('rail', (edge, y, r), (edge, y, r+6), (edge, y+4, r+6), (edge, y+4, r))

    def touchline(self):
        south = self.side == SOUTH
        self.band('terrace', (3, 13), (15, 33), 8, v0=.58, bottom=1, top=.85)
        self.band('rail', (15, 33), (15, 31), 8, bottom=.4, top=.77)
        self.band('crosses' if south else 'rail', (15, 31), (18, 31), 13, top=.84)
        self.band('fence', (18, 31), (19.8, 31), 18, top=.78)
        self.band('zinc', (18, 31), (18, 33), 8, bottom=.75, top=.51)
        for x in (-83, -55, 55, 83):
            self.entrance(x, 22, 39)
        self.band('terrace', (18, 33), (29, 52), 8, v1=.57, bottom=.78, top=.52)
        self.band('brick', (29, 52), (36, 52), 10, bottom=.34, top=.23)
        self.band('banner', (29.5, 51), (32.5, 51), 7, bottom=.64, top=.51)
        if south:
            self.south()
        else:
            self.roof((35, 20), (34, 52), 14)
            self.band('trim', (34, 20), (39, 20), 13)
            for x in range(-96, 97, 32):
                self.post(x, 35, 20, 7)
            self.lights((-94, -58, -22, 22, 58, 94), 39, 21)
            self.band('banner', (34, 19.5), (39, 19.5), 1, -14, 14)

    def south(self):
        self.roof((33, 22), (44, 48), 10)
        self.band('zinc', (44, 48), (34, 54), 12)
        self.band('zinc', (33.4, 22), (44.4, 48), 12, bottom=.9, top=1)
        self.band('rail', (32, 22), (34, 22), 8)
        for x in (-93, -56, -21, 21, 56, 93):
            self.post(x, 35, 25, 10)
        self.lights((-98, -78, -58, -38, 38, 58, 78, 98), 38, 30)
        self.band('glass', (32, 21), (39, 21), 1, -21, 21)
        self.band('rail', (32, 21), (32, 25), 2, -21, 21, top=.32, bottom=.65)
        self.band('fence', (32, 20), (34, 20), 4, -21, 21)
        self.band('gable', (39, 21), (46.5, 21), 1, -21, 21)
        self.band('clock', (39, 19), (45.5, 19), 1, -3.25, 3.25)
        for side in (-1, 1):
            eave = side*21
            self.panel('zinc', (eave, 39, 21), (eave, 39, 46), (0, 46.5, 46), (0, 46.5, 21), 2)
            self.panel('rail', (eave, 32, 21), (eave, 37, 40), (eave, 39, 46), (eave, 39, 21))
        for x in (-83, -44, 44, 83):
            self.band('lamps', (30, 22), (32, 22), 1, x-2, x+2)
        self.band('glass', (17, 30), (22, 30), 2, -18, 18)
        self.band('bench', (22, 30), (25, 42), 3, -18, 18)
        self.band('fence', (22, 29), (24, 29), 4, -18, 18)
        self.band('tunnel', (0, 11), (7, 15), 1, -6, 6)
        self.band('rail', (7, 15), (7, 21), 1, -6, 6)
        for l, r in ((-34, -6), (6, 34)):
            self.band('bench', (0, 10), (6, 16), 2, l, r)
            self.band('glass', (6, 16), (6, 10), 1, l, r)
            self.band('rail', (5, 10), (6, 10), 2, l, r)
            for x in (l, r):
                self.panel('glass', (x, 0, 10), (x, 0, 16), (x, 6, 16), (x, 6, 10), top=.86)
            for x in (l+7, l+14, l+21):
                self.band('zinc', (0, 10), (6, 10), 1, x-.19, x+.19)

    def corners(self):
        for sign in (-1, 1):
            def point(x, y, r):
                return sign*x, y, r

            self.band('zinc', (0, 0), (4, 0), 1, sign*68-.12, sign*68+.12)
            self.panel('flag', point(68, 2.7, 0), point(70, 2.7, .6), point(70, 4, .6), point(68, 4, 0))
            self.panel('apron', point(68, 0, 0), point(81, 0, 0), point(81, 0, 9), point(68, 0, 9), top=.68)
            self.panel('rail', point(78, 0, 13), point(81, 0, 7), point(81, 5, 7), point(78, 5, 13))
            self.panel('brick', point(68, 0, 62), point(140, 0, -10), point(140, 24, -10), point(68, 24, 62),
                       2, bottom=.64)
            self.panel('zinc', point(78, 0, 24), point(97, 0, 7), point(97, 9, 7), point(78, 9, 24), 2, bottom=.64)
            for x in (87, 99, 112):
                self.band('brick', (23, 130-x), (28, 130-x), 1, sign*x, sign*(x+2))


def stadium():
    surfaces = pitch()
    for side in (FRATTON, NORTH, MILTON, SOUTH):
        stand = Stand(surfaces, side)
        stand.pitchside()
        if stand.end:
            stand.corners()
        if side == FRATTON:
            stand.home()
        elif side == MILTON:
            stand.milton()
        else:
            stand.touchline()
    return surfaces


if __name__ == '__main__':
    FRATTON_PARK.install(stadium())
