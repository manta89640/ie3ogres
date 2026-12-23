"""The Pacific sleeve breaks into a rolling surf barrel and spinning vinyl grooves."""

from math import atan2, cos, exp, hypot, pi, sin, tau

import hissatsu_kit as kit
from abbey_road_art import billboard_quad
from crown_head_art import save
from hissatsu_kit import add3, billboard, clamp01, pulse, scale3, smooth, span, sub3
from kaen_ippitsu import Track
from nitro import author, effectmodel

INK = [(13, 21, 41), (24, 43, 67), (27, 68, 91), (25, 103, 133), (42, 158, 175),
       (118, 208, 212), (195, 241, 230), (255, 255, 239)]
LEMON = (255, 232, 83)
WHITE = (1, 1, 1)


def paint(name, w, h, palette, pixel):
    indices, alpha = zip(*(pixel((x+.5)/w, (y+.5)/h) for y in range(h) for x in range(w)))
    return effectmodel.texture(name, w, h, indices, alpha, palette)


def surf(u, v):
    a = tau*v
    twist = u+.04*sin(3*a+11*u)+.014*cos(6*a-22*u)+.021*sin(5*a+7*u)
    grain = sin(93*twist)+.6*cos(143*twist+4*a)+.36*sin(228*twist-a)
    lip = twist+.035*grain
    foam = sin(14*a-44*u)*cos(18*a+79*u)
    tone = 1.4+2.9*u+.85*grain+.7*cos(tau*twist*4)+2.2*exp(-abs(lip-.86)*25)
    if lip > .84+.09*foam:
        tone = 7 if foam > -.32 else 5
    return max(0, min(7, round(tone))), round(31*smooth(18*(.995-lip)))


TYPE = {"S": (15, 16, 16, 14, 1, 1, 30), "T": (31, 4, 4, 4, 4, 4, 4),
        "A": (14, 17, 17, 31, 17, 17, 17), "E": (31, 16, 16, 30, 16, 16, 31)}


def label(u, v):
    x, y = int(u*64), int(v*64)
    if x in (1, 62) or y in (1, 62):
        return 2, 31
    for i, cx in enumerate((13, 32, 51)):
        dx = x-cx
        if i == 1:
            d = hypot(dx, max(0, abs(y-37)-9))
        else:
            d = hypot(dx, abs(y-37)-8)
        if 4 <= d < 9:
            return 7, 31
    if 6 <= y < 20 and 8 <= x < 57:
        char, col = divmod(x-8, 10)
        row = TYPE["STATE"[char]][(y-6)//2]
        if col < 8 and row & (16 >> (col*5//8)):
            return 7, 31
    if 56 <= y <= 57 and 7 <= x <= 56:
        return 7, 31
    return 0, 31


def groove(u, v):
    x, y = u*2-1, v*2-1
    d, angle = hypot(x, y), atan2(y, x)
    ridge = abs(d-.79-.05*cos(8*angle))
    if ridge < .035 or abs(d-.96) < .018:
        return 7, 31
    if .54 < d < .92 and int(angle*24)%3 == 0:
        return 6, 25
    return 3, round(24*exp(-ridge*13))


def record(u, v):
    x, y = 2*u-1, 2*v-1
    r = hypot(x, y)
    if r < .31:
        return 7 if r > .27 else 5, 31
    sheen = 3*abs(sin(atan2(y, x)+.7))**12
    return (6 if r > .94 else int(sheen+1.1+.75*cos(r*121))), round(31*smooth((1-r)*32))


def curl():
    quads = []

    def vertex(i, j):
        u, v = i/22, j/5
        angle = -.45+u*4.92
        r = 1.14-.39*u+.09*sin(4*angle+v*3)
        return ((-r*cos(angle), r*sin(angle), v), (u, v*3), WHITE)

    for j in range(5):
        for i in range(22):
            quads.append([vertex(i, j), vertex(i, j+1), vertex(i+1, j+1), vertex(i+1, j)])
    return quads


def spiral(phase):
    quads = []

    def vertex(i, edge):
        u = i/32
        angle = phase+tau*1.43*u
        radius = 2+u*7+edge*(.45+1.9*u)
        return ((radius*cos(angle), radius*sin(angle), -u*76), (edge, 2*u), WHITE)

    for i in range(32):
        quads.append([vertex(i, 0), vertex(i, 1), vertex(i+1, 1), vertex(i+1, 0)])
    return quads


def stage(move):
    sky = paint("yellow", 8, 8, [LEMON], lambda u,v: (0, 31))
    water = paint("breaker", 128, 128, INK, surf)
    stamp = paint("stamp", 64, 64, INK, label)
    parts = []

    def panel(name, tex):
        track = Track(name, move.FRAMES)
        parts.append((track, tex, billboard_quad(2, 2)))
        return track

    backdrop, breaker, mark = panel("sky", sky), panel("wave", water), panel("mark", stamp)
    for f in range(44, move.FRAMES):
        eye, target = move.camera(f)
        axes = billboard(target, eye)
        right, up, back = axes[:3], axes[3:6], axes[6:]

        def place(track, depth, x, y, w, h):
            ray = add3(add3(scale3(right, x), scale3(up, y)), scale3(back, -1))
            track.show(f, add3(eye, scale3(ray, depth)), axes, [w*depth, h*depth, 1])

        place(backdrop, 240, 0, 0, 1.2, 1.2)
        shift = .025*move.beat(f)+.21*move.ramp(f, 91, 116)-.45*move.ramp(f, 117, 138)
        place(breaker, 180, -.58+shift, 0, .43, .9)
        size = .107*(1+.12*move.beat(f))*(1-move.ramp(f, 84, 97))
        if size > 0:
            place(mark, 140, -.21, .139, size, size)
    save(move, 1, "sleeve", [sky, water, stamp], parts, {"wave": (False, .009)})


def vinyl(move):
    disc = paint("groove", 64, 64, INK, groove)
    gold = paint("gold", 64, 64, [INK[0], INK[1], INK[2], (253, 158, 12),
                                (255, 185, 23), LEMON, LEMON, INK[-1]], groove)
    parts = []
    for i in range(3):
        ring = Track(f"press{i}", move.FRAMES, 30)
        parts.append((ring, disc if i != 1 else gold, billboard_quad(2, 2)))
        for f in range(move.FRAMES):
            u = ((f-1-7*i)%22)/22
            pos = move.ball(f)
            eye, _ = move.camera(f)
            if f < 44:
                ring.show(f, [pos[0], .26+.12*i, pos[2]], author.euler([90, -6*f, 0]),
                          2.6+14*u, 30*(1-u*u))
            elif f < 102:
                radius = 9+4*i+1.6*move.beat(f)
                pos = [0, 1.5+3*i+25*move.ramp(f, 70+i*3, 99), 1]
                ring.show(f, pos, author.euler([80+10*cos(f*.13+i), 5*f, 14*sin(.14*f+i)]), radius, 28)
            elif f < 131:
                age = span(f, move.HIT+i, move.HIT+9+i*2)
                pos = add3(pos, [0, 0, -2-i])
                ring.show(f, pos, billboard(pos, eye, 7*f+i*13), 3+i+age*21, 30*(1-age))
            else:
                pos = add3(pos, [0, 0, -2-36*u])
                ring.show(f, pos, author.euler([0, 0, 6*f]), 4+11*u, 30*(1-u*u))
    halo = Track("label", move.FRAMES, 30)
    parts.append((halo, gold, billboard_quad(2, 2)))
    for f in range(26, move.FRAMES):
        pos = move.ball(f)
        eye, _ = move.camera(f)
        halo.show(f, pos, billboard(pos, eye, -9*f), 3+.5*move.beat(f)+pulse(f, move.HIT, 4, 7)*4)
    wax = paint("wax", 64, 64, INK, record)
    deck = Track("deck", move.FRAMES)
    parts.append((deck, wax, billboard_quad(2, 2)))
    for f in range(44, 85):
        deck.show(f, [0, 0, 0], author.euler([90, 6*f, 0]), 18*(1-move.ramp(f, 72, 85)))
    save(move, 2, "vinyl", [disc, gold, wax], parts)


def flash(u, v):
    x, y = 2*u-1, 2*v-1
    a = atan2(y, x)
    length = .31+.65*abs(cos(6*a))**16+.14*sin(3*a)
    glow = 1-hypot(x, y)/length
    return int(glow > .22), round(31*smooth(5*glow))


def barrel(move):
    water = paint("surf", 64, 64, INK, surf)
    crest = Track("crest", move.FRAMES)
    parts = [(crest, water, curl())]
    scroll = {"crest": (False, .055)}
    for f in range(131, move.FRAMES):
        pos = move.ball(f)
        height = 16+6*(1-move.ramp(f, 131, 149))+3*move.beat(f)
        crest.show(f, add3(pos, [0, 0, -100]), author.euler([0, 0, 85+f*2.3]), [height, height, 98])
    for i in range(2):
        trail = Track(f"wake{i}", move.FRAMES)
        parts.append((trail, water, spiral(pi*i)))
        scroll[trail.name] = (False, .0625)
        for f in range(move.RELEASE+1, move.FRAMES):
            trail.show(f, move.ball(f), author.euler([0, 0, f*16]), [1, 1, min(1, (f-move.RELEASE)/10)])
    shock = Track("shock", move.FRAMES, 30)
    star = paint("flash", 64, 64, [LEMON, INK[7]], flash)
    parts.append((shock, star, billboard_quad(2, 2)))
    for f in range(move.HIT-2, move.HIT+9):
        power = pulse(f, move.HIT, 3, 9)
        pos = add3(move.CONTACT, [0, 0, -2])
        eye = move.camera(f)[0]
        shock.show(f, pos, billboard(pos, eye, 70), [power*9, power*14, 1], 27*power)
    spray = paint("foam", 16, 16, INK, lambda u,v: (7, round(31*clamp01(5-10*hypot(u-.5, v-.5)))))
    for i in range(10):
        drop = Track(f"drop{i}", move.FRAMES, 30)
        parts.append((drop, spray, billboard_quad(2, 2)))
        for f in range(move.HIT, move.FRAMES):
            u = (f-move.HIT+3*i*move.ramp(f, 119, 130))%16/16
            a = 2.4*i+u*.84
            r = 2+u*(8+i%4*3)
            pos = add3(move.ball(f), [r*cos(a), r*sin(a), -u*12])
            eye = move.camera(f)[0]
            drop.show(f, pos, billboard(pos, eye, a*180/pi), [1.8+u, .45, 1], 30*(1-u*u))
    save(move, 3, "tube", [water, spray, star], parts, scroll)


def build(move):
    stage(move)
    vinyl(move)
    barrel(move)
