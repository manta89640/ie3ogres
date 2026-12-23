"""The Pacific sleeve breaks into a rolling surf barrel and spinning vinyl grooves."""

from math import atan2, cos, exp, hypot, pi, sin, tau

import hissatsu_kit as kit
from abbey_road_art import billboard_quad, ground_quad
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
        return ((-r*cos(angle), r*sin(angle), v-.045*u+.02*sin(3*angle)), (.99-.83*sin(pi*u), v*3), WHITE)

    for j in range(5):
        for i in range(22):
            quads.append([vertex(i, j), vertex(i, j+1), vertex(i+1, j+1), vertex(i+1, j)])
    return quads


def spiral(phase):
    quads = []

    def vertex(i, edge):
        u = i/32
        angle = phase+tau*1.78*u
        radius = 1.7+u*6+edge*(1.1+3.3*u)
        return ((radius*cos(angle), radius*sin(angle), -u*76), (edge, 2*u), WHITE)

    for i in range(32):
        quads.append([vertex(i, 0), vertex(i, 1), vertex(i+1, 1), vertex(i+1, 0)])
    return quads


def daylight(u, v):
    sun = hypot((u-.59)*1.12, v-.49)
    if sun < .142:
        return (3 if sun < .13 else 2), 31
    dot = hypot((u*32)%1-.5, (v*32)%1-.5)
    return int(dot < .31*clamp01(3*sun-.45)), 31


def glints(u, v):
    a, b = tau*u, tau*v
    h = cos(5*b+sin(3*a+b))+.48*sin(9*b-2*a)+.35*cos(3*a+15*b)
    return (7 if h > 1.68 else round(2.9+1.14*h)), 31


def breaker():
    def vertex(i, j):
        u, v = i/28, j/6
        lip = smooth((u-.64)*3)
        angle = -1.62+4.87*u+.28*lip*sin(17*v)
        r = 1.08-.64*u**3+.04*sin(14*v+3*angle)+(.94-.72*lip)*v
        x = -cos(angle)*r-.36*v+.28*lip
        y = 1+sin(angle)*r+.12*lip*cos(13*v)
        return ((x, y, v-.5), (.06+.68*u+.22*(1-v), v*2), WHITE)
    return [[vertex(i, j), vertex(i, j+1), vertex(i+1, j+1), vertex(i+1, j)]
            for j in range(6) for i in range(28)]


def whitewater():
    quads = []
    for i in range(28):
        u = (i+.5)/28
        a = -1.62+4.87*u
        r = 1.04-.64*u**3
        x = -cos(a)*r+.28*smooth((u-.64)*3)
        y = 1+sin(a)*r
        for k in range(2):
            w = .019+.025*sin(i*15+k)**2
            h = w*(1.6 if k else 1)
            cx, cy = x+.08*cos(i*17+k*3), y+.09*sin(i*12+k*4)
            quads.append([((cx+dx*w, cy+dy*h, -.35), ((dx+1)/2, (dy+1)/2), WHITE)
                          for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    return quads


def stage(move):
    sky = paint("yellow", 128, 128, [LEMON, (255, 194, 32), (255, 247, 159), (255, 238, 115)], daylight)
    water = paint("breaker", 128, 128, INK, surf)
    sea = paint("tide", 64, 64, INK, glints)
    stamp = paint("stamp", 64, 64, INK, label)
    parts = []

    def part(name, tex, mesh=None):
        track = Track(name, move.FRAMES)
        parts.append((track, tex, mesh or billboard_quad(2, 2)))
        return track

    backdrop = part("sky", sky)
    column = part("wave", water)
    mark = part("mark", stamp)
    sheet = part("sea", sea, ground_quad(-5, 5, -5, 5, u1=11, v1=9))
    lip = part("lip", water, breaker())
    foam = paint("froth", 16, 16, INK, lambda u,v: (7, round(31*clamp01(4-8*hypot(u-.5, v-.5)))))
    spray = part("froth", foam, whitewater())
    for f in range(32, move.FRAMES):
        eye, target = move.camera(f)
        axes = billboard(target, eye)
        right, up, back = axes[:3], axes[3:6], axes[6:]

        def place(track, depth, x, y, w, h):
            ray = add3(add3(scale3(right, x), scale3(up, y)), scale3(back, -1))
            track.show(f, add3(eye, scale3(ray, depth)), axes, [w*depth, h*depth, 1])

        place(backdrop, 240, -.06, 0, .74, .62)
        shift = .025*move.beat(f)-.45*move.ramp(f, 66, 89)
        if f < 88:
            place(column, 180, -.55+shift, 0, .43, .73)
        size = .1*(1+.08*move.beat(f))*(1-move.ramp(f, 62, 76))
        if size > 0:
            place(mark, 128, -.202, .135, size, size)
        pos = move.ball(f)
        if f < 88 or f >= 130:
            sheet.show(f, [0, -.3, 0 if f < 130 else 260], sc=53)
        if 59 <= f < 124:
            sweep = move.ramp(f, 61, 94)
            height = 2+27*sweep+4*move.beat(f)*sweep
            depth = 48+18*sweep
            base = add3(target, scale3(back, -depth))
            base[1] = -10+10*move.ramp(f, 86, 105)
            base = add3(base, scale3(right, -13+17*move.ramp(f, 88, 120)))
            tilt = billboard(base, eye, -14*move.ramp(f, 89, 108))
            lip.show(f, base, tilt, [height*1.38, height, 31])
            spray.show(f, base, tilt, [height*1.38, height, 17-6*move.beat(f)])
    save(move, 1, "sleeve", [sky, water, stamp, sea, foam], parts,
         {"wave": (False, .009), "sea": (True, -.025), "lip": (False, .028)})


def vinyl(move):
    disc = paint("groove", 64, 64, INK, groove)
    gold = paint("gold", 64, 64, [INK[0], INK[1], INK[2], (253, 158, 12),
                                (255, 185, 23), LEMON, LEMON, INK[-1]], groove)
    parts = []
    wax = paint("wax", 64, 64, INK, record)
    deck = Track("deck", move.FRAMES)
    parts.append((deck, wax, billboard_quad(2, 2)))
    for f in range(32, 98):
        base, tilt = move.deck(f)
        spin = 5*f+9*max(0, f-61)
        deck.show(f, base, author.mul3(author.euler([0, 0, spin]), author.mul3(author.axis(0, 90), tilt)),
                  14*(1-move.ramp(f, 84, 98)))
    for i in range(3):
        ring = Track(f"press{i}", move.FRAMES, 30)
        parts.append((ring, disc if i != 1 else gold, billboard_quad(2, 2)))
        for f in range(move.FRAMES):
            pos = move.ball(f)
            eye, _ = move.camera(f)
            if f < 32:
                u = ((f-1-7*i)%22)/22
                ring.show(f, [pos[0], .26+.12*i, pos[2]], author.euler([90, -6*f, 0]),
                          2.6+10*u, 30*(1-u*u))
            elif f < 88:
                base, tilt = move.deck(f)
                radius = 10+3*i+1.6*move.beat(f)
                normal = author.mul3(author.euler([90, 6*f, 0]), tilt)
                ring.show(f, add3(base, [0, .2+i*.7, 0]), normal, radius, 28)
            elif f < 108:
                u = span(f, 87+3*i, 108)
                pos = [1, 10+37*u, 14]
                ring.show(f, pos, author.euler([75, f*9, i*12-12]), 3+14*sin(pi*u), 28*(1-u))
            elif f < 130:
                age = span(f, move.HIT+i, move.HIT+9+i*2)
                pos = add3(pos, [0, 0, -2-i])
                ring.show(f, pos, billboard(pos, eye, 7*f+i*13), 3+i+age*21, 30*(1-age))
            else:
                u = span(f, move.SKIP+2*i, move.SKIP+15+3*i)
                origin = move.ball(move.SKIP)
                ring.show(f, [origin[0], .4+i*.15, origin[2]], author.euler([90, f*5, 0]),
                          1+34*u, 30*sin(pi*u))
    halo = Track("label", move.FRAMES, 30)
    parts.append((halo, gold, billboard_quad(2, 2)))
    for f in range(move.FLICK, move.FRAMES):
        pos = move.ball(f)
        eye, _ = move.camera(f)
        halo.show(f, pos, billboard(pos, eye, -9*f), 3+.5*move.beat(f)+pulse(f, move.HIT, 4, 7)*4)
    for i in range(2):
        wake = Track(f"echo{i}", move.FRAMES, 24)
        parts.append((wake, disc, billboard_quad(2, 2)))
        for f in range(move.FLICK+3, 102):
            pos = move.ball(max(move.FLICK, f-2-3*i))
            eye = move.camera(f)[0]
            wake.show(f, pos, billboard(pos, eye, 9*f), 2.5-.42*i, (23-9*i)*(1-move.ramp(f, 87, 102)))
    save(move, 2, "vinyl", [disc, gold, wax], parts)


def flash(u, v):
    x, y = 2*u-1, 2*v-1
    a = atan2(y, x)
    length = .31+.65*abs(cos(6*a))**16+.14*sin(3*a)
    glow = 1-hypot(x, y)/length
    return int(glow > .22), round(31*smooth(5*glow))


def jet():
    def vertex(i, j):
        u, a = j/6, i*tau/10
        r = (1.85+3.2*sin(u*pi))*(1-.8*u**2)
        return ((r*cos(a), r*sin(a), -48*u), (1-u, i/5), WHITE)
    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for j in range(6) for i in range(10)]


def fan(side):
    def vertex(i, j):
        u, v = i/15, j/4
        spray = .14*sin(27*u)*v**4
        rise = (v+spray)*sin(pi*u)**.7
        return ((side*(1+12*u+5*rise), 10*rise, -25*u-3*v), (.07+.91*v, 2*u), WHITE)
    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for j in range(4) for i in range(15)]


def barrel(move):
    water = paint("surf", 64, 64, INK, surf)
    crest = Track("crest", move.FRAMES)
    parts = [(crest, water, curl())]
    scroll = {"crest": (False, .055)}
    for f in range(152, move.FRAMES):
        pos = move.ball(f)
        height = 13+9*move.ramp(f, 151, 166)+2*move.beat(f)
        crest.show(f, add3(pos, [0, 0, -100]), author.euler([0, 0, 180+(f-151)*4]), [height, height, 98])
    for i in range(2):
        trail = Track(f"wake{i}", move.FRAMES)
        parts.append((trail, water, spiral(pi*i)))
        scroll[trail.name] = (False, .0625)
        for f in range(move.RELEASE+1, move.FRAMES):
            pos = move.ball(f)
            direction = sub3(pos, move.ball(max(move.RELEASE, f-6)))
            axis = author.mul3(author.axis(2, f*15), kit.aim(direction))
            trail.show(f, pos, axis, [1, 1, min(1, (f-move.RELEASE)/10)])
    plume = Track("plume", move.FRAMES, 29)
    parts.append((plume, water, jet()))
    scroll[plume.name] = (False, .09)
    for f in range(move.RELEASE+1, move.FRAMES):
        pos = move.ball(f)
        tail = move.ball(max(move.RELEASE, f-6))
        plume.show(f, pos, kit.aim(sub3(pos, tail)), [1, 1, min(1, (f-move.RELEASE)/6)])
    for side, name in ((-1, "left"), (1, "right")):
        wing = Track(name, move.FRAMES, 30)
        parts.append((wing, water, fan(side)))
        scroll[name] = (False, -.11)
        for f in range(move.SKIP-2, move.SKIP+14):
            height = pulse(f, move.SKIP+3, 5, 11)
            x, _, z = move.ball(f)
            wing.show(f, [x, 0, z+4], sc=[1, height, 1], alpha=30*height**.4)
    shock = Track("shock", move.FRAMES, 30)
    star = paint("flash", 64, 64, [LEMON, INK[7]], flash)
    parts.append((shock, star, billboard_quad(2, 2)))
    for f in range(move.HIT-2, move.HIT+9):
        power = pulse(f, move.HIT, 3, 9)
        pos = add3(move.CONTACT, [0, 0, -2])
        eye = move.camera(f)[0]
        shock.show(f, pos, billboard(pos, eye, 70), [power*9, power*14, 1], 27*power)
    spray = paint("foam", 16, 16, INK, lambda u,v: (7, round(31*clamp01(5-10*hypot(u-.5, v-.5)))))
    for i in range(8):
        drop = Track(f"drop{i}", move.FRAMES, 30)
        parts.append((drop, spray, billboard_quad(2, 2)))
        for f in range(89, move.FRAMES):
            if f < move.HIT:
                u = span(f, 89+i, 107+i)
                pos = [16*cos(i*2.4+u), 15+33*u, 15+11*sin(i*2.4+u)]
                drop.show(f, pos, billboard(pos, move.camera(f)[0], i*13), [.34, 2.8, 1], 30*sin(pi*u))
                continue
            if move.SKIP <= f < move.SKIP+16:
                u = (f-move.SKIP)/16
                pos = add3(move.ball(move.SKIP), [(i-4)*u*7, (12+i%3*3)*4*u*(1-u), u*54])
                drop.show(f, pos, billboard(pos, move.camera(f)[0], (i-4)*15), [.7, 2.6, 1], 30*(1-u*u))
                continue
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
