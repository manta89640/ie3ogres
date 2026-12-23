"""The Pacific sleeve breaks into a rolling surf barrel and spinning vinyl grooves."""

from math import cos, pi, sin, tau
from pathlib import Path

from PIL import Image

import hissatsu_kit as kit
from abbey_road_art import billboard_quad, ground_quad
from crown_head_art import burst_mesh, save, stock
from hissatsu_kit import add3, billboard, pulse, scale3, smooth, span, sub3
from kaen_ippitsu import Track
from nitro import author, effectmodel

WHITE = (1, 1, 1)
ARTWORK = Path(__file__).with_name("artwork")
TILES = {"yellow": (0, 0, 128), "breaker": (1, 0, 128), "wax": (1, 1, 64)}


def painted_texture(name):
    if name == "cover":
        with Image.open(ARTWORK / "pacific_sleeve.png") as sleeve:
            tile = sleeve.convert("RGB")
        width, height = 256, 128
    else:
        column, row, size = TILES[name]
        with Image.open(ARTWORK / "pacific_state.png") as atlas:
            side = atlas.width // 2
            x, y = column*side, row*side
            tile = atlas.crop((x+2, y+2, x+side-2, y+side-2)).convert("RGB")
        width = height = size
    if name == "wax":
        mask = Image.new("L", tile.size)
        mask.putdata([0 if r > 145 and g < 90 and b > 145 else 255 for r, g, b in tile.getdata()])
        tile.putalpha(mask)
    tile = tile.convert("RGBA").resize((width, height), Image.Resampling.LANCZOS)
    alpha = [(a*7+127)//255 for a in tile.getchannel("A").tobytes()]
    indexed = tile.convert("RGB").quantize(colors=32, method=Image.Quantize.MEDIANCUT)
    colors = indexed.getpalette()
    palette = [colors[i:i+3] for i in range(0, len(colors), 3)]
    return effectmodel.texture(name, width, height, indexed.tobytes(), alpha, palette, effectmodel.FORMAT_A3I5)


def curl():
    quads = []

    def vertex(i, j):
        u, v = i/22, j/5
        angle = -.45+u*4.92
        r = 1.14-.39*u+.09*sin(4*angle+v*3)
        return ((-r*cos(angle), r*sin(angle), v-.045*u+.02*sin(3*angle)), (v*4, .8*sin(pi*u)), WHITE)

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
        return ((radius*cos(angle), radius*sin(angle), -u*76), (2*u, edge), WHITE)

    for i in range(32):
        quads.append([vertex(i, 0), vertex(i, 1), vertex(i+1, 1), vertex(i+1, 0)])
    return quads


def wave_column():
    def vertex(i, edge):
        v = i/24
        crest = .08*sin(17*v)+.04*cos(38*v)+.03*sin(68*v)
        return ((-1+(2+crest)*edge, 1-2*v, 0), (edge, .16+.68*v), WHITE)
    return [[vertex(i, 0), vertex(i, 1), vertex(i+1, 1), vertex(i+1, 0)] for i in range(24)]


def breaker():
    def vertex(i, j):
        u, v = i/28, j/6
        lip = smooth((u-.64)*3)
        angle = -1.62+4.87*u+.28*lip*sin(17*v)
        r = 1.08-.64*u**3+.04*sin(14*v+3*angle)+(.94-.72*lip)*v
        x = -cos(angle)*r-.36*v+.28*lip
        y = 1+sin(angle)*r+.12*lip*cos(13*v)
        return ((x, y, v-.5), (.96-.92*v+.035*lip, .84-.68*u), WHITE)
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
            w = .045+.034*sin(i*15+k)**2
            h = w*(1.6 if k else 1)
            cx, cy = x+.08*cos(i*17+k*3), y+.09*sin(i*12+k*4)
            quads.append([((cx+dx*w, cy+dy*h, -.35), ((dx+1)/2, (dy+1)/2), WHITE)
                          for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    return quads


def stage(move):
    sky = painted_texture("yellow")
    water = painted_texture("breaker")
    cover = painted_texture("cover")
    sea = stock(10403001, "eff104030_01")
    parts = []

    def part(name, tex, mesh=None):
        track = Track(name, move.FRAMES)
        parts.append((track, tex, mesh or billboard_quad(2, 2)))
        return track

    backdrop = part("sky", sky)
    column = part("wave", water, wave_column())
    sleeve = part("sleeve", cover, [[((x, y, 0), (.5+.625*x, .5-1.25*y), WHITE)
                                    for x, y in ((-1, 1), (1, 1), (1, -1), (-1, -1))]])
    sheet = part("sea", sea, ground_quad(-5, 5, -5, 5, u1=11, v1=9))
    lip = part("lip", water, breaker())
    foam = stock(10045002, "nami_awa")
    spray = part("froth", foam, whitewater())
    for f in range(32, move.FRAMES):
        eye, target = move.camera(f)
        axes = billboard(target, eye)
        right, up, back = axes[:3], axes[3:6], axes[6:]

        def place(track, depth, x, y, w, h):
            ray = add3(add3(scale3(right, x), scale3(up, y)), scale3(back, -1))
            track.show(f, add3(eye, scale3(ray, depth)), axes, [w*depth, h*depth, 1])

        place(backdrop, 240, -.026, -.05, .56, .56)
        if f < 56:
            place(sleeve, 206, -.028, .067+.035*move.ramp(f, 37, 42), .565, .565)
            sleeve.a[f] = round(31*(1-move.ramp(f, 51, 56)))
        if 51 <= f < 69:
            shift = .025*move.beat(f)-.45*move.ramp(f, 51, 70)
            place(column, 180, -.49+shift, 0, .35, .51)
            column.a[f] = round(31*move.ramp(f, 51, 56))
        if f < 69 or f >= 98:
            sheet.show(f, [0, -.3, 0 if f < 98 else 260], sc=53)
        if 45 <= f < 95:
            sweep = move.ramp(f, 47, 74)
            height = 2+27*sweep+4*move.beat(f)*sweep
            depth = 48+18*sweep
            base = add3(target, scale3(back, -depth))
            base[1] = -10+10*move.ramp(f, 68, 80)
            base = add3(base, scale3(right, -13+17*move.ramp(f, 69, 91)))
            tilt = billboard(base, eye, -14*move.ramp(f, 70, 81))
            lip.show(f, base, tilt, [height*1.38, height, 31])
            spray.show(f, base, tilt, [height*1.38, height, 17-6*move.beat(f)])
    rise = [.30*move.ramp(f, 32, 69)-.15 for f in range(move.FRAMES)]
    roll = [.30*move.ramp(f, 45, 95)-.15 for f in range(move.FRAMES)]
    save(move, 1, "sleeve", [sky, water, cover, sea, foam], parts,
         {"wave": (False, rise), "sea": (True, -.025), "lip": (False, roll)})


def vinyl(move):
    disc = stock(10418001, "pala_impact_05")
    gold = stock(10222001, "ryusei_circle")
    parts = []
    wax = painted_texture("wax")
    deck = Track("deck", move.FRAMES)
    parts.append((deck, wax, billboard_quad(2, 2)))
    for f in range(32, 77):
        base, tilt = move.deck(f)
        spin = 5*f+9*max(0, f-47)
        deck.show(f, base, author.mul3(author.euler([0, 0, spin]), author.mul3(author.axis(0, 90), tilt)),
                  14*(1-move.ramp(f, 69, 77)))
    for i in range(3):
        ring = Track(f"press{i}", move.FRAMES, 30)
        parts.append((ring, disc if i != 1 else gold, burst_mesh()))
        for f in range(move.FRAMES):
            pos = move.ball(f)
            eye, _ = move.camera(f)
            if f < 32:
                u = ((f-1-7*i)%22)/22
                ring.show(f, [pos[0], .26+.12*i, pos[2]], author.euler([90, -6*f, 0]),
                          2.6+10*u, 30*(1-u*u))
            elif f < 69:
                base, tilt = move.deck(f)
                radius = 10+3*i+1.6*move.beat(f)
                normal = author.mul3(author.euler([90, 6*f, 0]), tilt)
                ring.show(f, add3(base, [0, .2+i*.7, 0]), normal, radius, 28)
            elif f < 81:
                u = span(f, 68+2*i, 81)
                pos = [1, 10+37*u, 14]
                ring.show(f, pos, author.euler([75, f*9, i*12-12]), 3+14*sin(pi*u), 28*(1-u))
            elif f < 98:
                age = span(f, move.HIT+i, move.HIT+9+i*2)
                pos = add3(pos, [0, 0, -2-i])
                ring.show(f, pos, billboard(pos, eye, 7*f+i*13), 3+i+age*21, 30*(1-age))
            else:
                u = span(f, move.SKIP+2*i, move.SKIP+15+3*i)
                origin = move.ball(move.SKIP)
                ring.show(f, [origin[0], .4+i*.15, origin[2]], author.euler([90, f*5, 0]),
                          1+34*u, 30*sin(pi*u))
    halo = Track("label", move.FRAMES, 30)
    parts.append((halo, gold, burst_mesh()))
    for f in range(move.FLICK, move.FRAMES):
        pos = move.ball(f)
        eye, _ = move.camera(f)
        halo.show(f, pos, billboard(pos, eye, -9*f), 3+.5*move.beat(f)+pulse(f, move.HIT, 4, 7)*4)
    for i in range(2):
        wake = Track(f"echo{i}", move.FRAMES, 24)
        parts.append((wake, disc, burst_mesh()))
        for f in range(move.FLICK+3, 78):
            pos = move.ball(max(move.FLICK, f-2-3*i))
            eye = move.camera(f)[0]
            wake.show(f, pos, billboard(pos, eye, 9*f), 2.5-.42*i, (23-9*i)*(1-move.ramp(f, 68, 78)))
    save(move, 2, "vinyl", [disc, gold, wax], parts)


def jet():
    def vertex(i, j):
        u, a = j/6, i*tau/10
        r = (1.85+3.2*sin(u*pi))*(1-.8*u**2)
        return ((r*cos(a), r*sin(a), -48*u), (i/5, .99*(1-u)), WHITE)
    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for j in range(6) for i in range(10)]


def fan(side):
    def vertex(i, j):
        u, v = i/15, j/4
        spray = .14*sin(27*u)*v**4
        rise = (v+spray)*sin(pi*u)**.7
        return ((side*(1+12*u+5*rise), 10*rise, -25*u-3*v), (2*u, .99-.86*v), WHITE)
    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for j in range(4) for i in range(15)]


def barrel(move):
    water = stock(10403001, "eff104030_03")
    veil = stock(10146001, "w_veil_02")
    ribbon = stock(10248001, "eff102480_02")
    splash = stock(10319001, "tsunami_w_05")
    crest = Track("crest", move.FRAMES, scroll_u=.055)
    parts = [(crest, water, curl())]
    scroll = {"crest": (True, [0]*move.FRAMES)}
    for f in range(123, move.FRAMES):
        pos = move.ball(f)
        height = 13+9*move.ramp(f, 122, 137)+2*move.beat(f)
        crest.show(f, add3(pos, [0, 0, -100]), author.euler([0, 0, 180+(f-122)*4]), [height, height, 98])
    for i in range(2):
        trail = Track(f"wake{i}", move.FRAMES)
        parts.append((trail, ribbon, spiral(pi*i)))
        trail.scroll_u = .0625
        scroll[trail.name] = (True, [0]*move.FRAMES)
        for f in range(move.RELEASE+1, move.FRAMES):
            pos = move.ball(f)
            direction = sub3(pos, move.ball(max(move.RELEASE, f-6)))
            axis = author.mul3(author.axis(2, f*15), kit.aim(direction))
            trail.show(f, pos, axis, [1, 1, min(1, (f-move.RELEASE)/10)])
    plume = Track("plume", move.FRAMES, 29, scroll_u=.09)
    parts.append((plume, veil, jet()))
    scroll[plume.name] = (True, [0]*move.FRAMES)
    for f in range(move.RELEASE+1, move.FRAMES):
        pos = move.ball(f)
        tail = move.ball(max(move.RELEASE, f-6))
        plume.show(f, pos, kit.aim(sub3(pos, tail)), [1, 1, min(1, (f-move.RELEASE)/6)])
    for side, name in ((-1, "left"), (1, "right")):
        wing = Track(name, move.FRAMES, 30)
        parts.append((wing, splash, fan(side)))
        wing.scroll_u = -.11
        scroll[name] = (True, [0]*move.FRAMES)
        for f in range(move.SKIP-2, move.SKIP+14):
            height = pulse(f, move.SKIP+3, 5, 11)
            x, _, z = move.ball(f)
            wing.show(f, [x, 0, z+4], sc=[1, height, 1], alpha=30*height**.4)
    shock = Track("shock", move.FRAMES, 30)
    star = stock(10080001, "megane_impact")
    parts.append((shock, star, burst_mesh()))
    for f in range(move.HIT-2, move.HIT+9):
        power = pulse(f, move.HIT, 3, 9)
        pos = add3(move.CONTACT, [0, 0, -2])
        eye = move.camera(f)[0]
        shock.show(f, pos, billboard(pos, eye, 70), [power*9, power*14, 1], 27*power)
    spray = stock(10319001, "tsunami_w_06")
    for i in range(8):
        drop = Track(f"drop{i}", move.FRAMES, 30)
        parts.append((drop, spray, billboard_quad(2, 2)))
        for f in range(69, move.FRAMES):
            if f < move.HIT:
                u = span(f, 69+i, 80+i)
                pos = [16*cos(i*2.4+u), 15+33*u, 15+11*sin(i*2.4+u)]
                drop.show(f, pos, billboard(pos, move.camera(f)[0], i*13), [.34, 2.8, 1], 30*sin(pi*u))
                continue
            if move.SKIP <= f < move.SKIP+16:
                u = (f-move.SKIP)/16
                pos = add3(move.ball(move.SKIP), [(i-4)*u*7, (12+i%3*3)*4*u*(1-u), u*54])
                drop.show(f, pos, billboard(pos, move.camera(f)[0], (i-4)*15), [.7, 2.6, 1], 30*(1-u*u))
                continue
            u = (f-move.HIT+3*i*move.ramp(f, 88, 98))%16/16
            a = 2.4*i+u*.84
            r = 2+u*(8+i%4*3)
            pos = add3(move.ball(f), [r*cos(a), r*sin(a), -u*12])
            eye = move.camera(f)[0]
            drop.show(f, pos, billboard(pos, eye, a*180/pi), [1.8+u, .45, 1], 30*(1-u*u))
    save(move, 3, "tube", [water, veil, ribbon, splash, spray, star], parts, scroll)


def build(move):
    stage(move)
    vinyl(move)
    barrel(move)
