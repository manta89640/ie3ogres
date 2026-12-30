"""Glove-to-wrist lightning for giant keeper hands."""

from math import cos, pi, sin

from hissatsu_kit import smooth

WHITE = (1, 1, 1)


def lightning_core(x, y):
    edge = abs(x)
    return .26 + .74*smooth((.65-edge)/.4), smooth((1-edge)/.68)


def wrist_bolts(phase):
    paths = [
        [0, -4, -3, -8, -6, -10, -9, -6],
        [0, 1, -1, 2, .5, 3, 0, 1],
        [0, 5, 4, 8, 6, 10, 7, 6],
    ]
    mesh = []
    for i, path in enumerate(paths):
        strip = []
        for j, x in enumerate(path):
            y = j / (len(path)-1)
            bend = phase * sin(pi*y)
            x += 2.8 * bend * sin(i*3 + j*2)
            y += .065 * bend * cos(i*4 + j*5)
            half = 1.12 if i == 1 else .94
            z = .6 + 4*sin(pi*y)
            strip.append([((x+side*half, y, z), (u, y), WHITE) for side, u in [(-1, 0), (1, 1)]])
        for (a, b), (c, d) in zip(strip, strip[1:]):
            mesh.append([a, b, d, c])
    return mesh


def wrist_mesh():
    rings = [(-.12, 3.4), (.08, 4.7), (.37, 6), (.7, 8.5), (.97, 11.5), (1.25, 13)]
    mesh = []
    for angle in (0, pi/3, -pi/3):
        def end(y, radius, side):
            pos = (side*radius*cos(angle), y, side*radius*sin(angle))
            return pos, ((side+1)/2, (1.25-y)/1.37), WHITE
        for (a, ra), (b, rb) in zip(rings, rings[1:]):
            mesh.append([end(a, ra, -1), end(a, ra, 1), end(b, rb, 1), end(b, rb, -1)])
    return mesh
