"""Glove-to-wrist lightning for giant keeper hands."""

from math import cos, pi, sin

from miniature_heaven_art import stock_texture
from nitro import effectmodel

WHITE = (1, 1, 1)


def lightning_texture(name, colours):
    path = "effect3d/eff/eff10300001.pac/01.nsbmd"
    source = stock_texture(name, path, "103000_1", "103000_1_pl")
    texels = source["texels"]
    palette = [colours[i] for i in (1, 7, 6, 2, 5, 4, 7, 7)]
    return effectmodel.texture(name, source["width"], source["height"],
                               [v & 7 for v in texels], [v >> 3 for v in texels], palette)


def bolt_scroll_tracks(times, contact):
    # God Hand advances 0.145 turns per 15 Hz key on summon and 0.258 during the clash.
    offsets = [round(4096 * 15 * (.145 * min(t, contact) + .258 * max(0, t-contact))) for t in times]
    n = len(offsets)
    scale = dict(last=n, flags=48, const=4096)
    return [dict(name=f"bolt{i}", scaleS=scale, scaleT=scale,
                 rotation=dict(last=n, flags=32, const=0x10000000),
                 transS=dict(last=n, flags=48, const=0),
                 transT=dict(last=n, flags=0, data=offsets)) for i in range(2)]


def wrist_bolts(layer):
    mesh = []
    for side in ((-1, 1) if layer == 0 else (0,)):
        strip = []
        for j in range(6):
            y = j / 5
            bow = sin(pi * y)
            x = side * (6*y + 5.5*bow)
            half = 1.8 + 3.2*y + 3.8*bow
            z = .4 + (3 if side else 5)*bow
            v = 1 - y + .31*side
            strip.append([((x + sign*half, y, z), (u, v), WHITE)
                          for sign, u in [(-1, 0), (1, 1)]])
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
