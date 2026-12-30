"""A gilt crown with a reinforced brow, turf dust, and a white slipstream."""

from math import cos, exp, hypot, pi, sin

import hissatsu_kit as kit
from castle_wall_art import paint_a5i3
from effects import nsbma, nsbta
from hissatsu_kit import (add3, billboard, ease_out, pulse, scale3, smooth,
                          span, sub3, unit)
from kaen_ippitsu import Track
from kaen_ippitsu_art import billboard_quad
from miniature_heaven_art import stock_texture
from nitro import author, effectmodel

GOLD = [(238, 88, 8), (255, 128, 0), (255, 172, 4), (255, 211, 21),
        (255, 235, 64), (255, 249, 142), (255, 255, 199), (255, 255, 255)]


def chased_gold():
    palette = [(103, 36, 7), (148, 52, 5), (184, 68, 7), (218, 88, 8), (239, 121, 10),
               (254, 152, 5), (255, 174, 8), (255, 190, 16), (255, 204, 32), (255, 216, 42),
               (255, 226, 65), (255, 235, 98), (255, 243, 129), (255, 249, 166), (255, 255, 207),
               (255, 255, 250)]
    data = []
    for y in range(32):
        v = y/31
        for x in range(64):
            u = x/63
            highlight = exp(-((u-.34+.18*v)*10)**2) + .53*exp(-((u-.84+.1*v)*24)**2)
            brush = .28*sin(50*u+14*v) + .21*cos(20*v-57*u)
            tone = 6.4+4.2*cos(5*v-.5)+7.6*highlight+brush+2.1*sin(9*u+v)
            data.append(max(0, min(15, round(tone))))
    gold = effectmodel.texture("metal", 64, 32, [], [], palette, fmt=effectmodel.FORMAT_A3I5)
    gold.update(format=3, palette=gold["palette"][:32], texels=bytes(a | b<<4 for a, b in zip(data[::2], data[1::2])))
    return gold


def crown_mesh():
    bands = [[] for _ in range(4)]
    peaks = [[] for _ in range(4)]
    white, shade = (1, 1, 1), (.83, .61, .39)

    def point(i, r, h):
        a = pi*i/12
        return ((r+.25)*sin(a), h, (r+.48)*cos(a)-.48)

    def vertex(pos, u, v, color=white):
        return pos, (u, v), color

    # Closed section through the two rolled rims, the brow guard and its lining.
    profile = [(3.74, -.96, .84), (4.36, -.96, .73), (4.58, -.73, .06), (4.55, -.48, .21),
               (4.29, -.37, .84), (4.31, .71, .11), (4.6, .86, .79), (4.68, 1.16, .06),
               (4.45, 1.35, .24), (3.74, 1.35, .55), (3.74, -.96, .84)]
    for i in range(24):
        mesh = bands[min(abs(i-12), abs(i-11))//3]
        for a, b in zip(profile, profile[1:]):
            rgb = shade if a[0] == b[0] else white
            mesh.append([vertex(point(j, r, h), (i%6+j-i)/6, v, rgb)
                         for j, (r, h, v) in ((i, a), (i+1, a), (i+1, b), (i, b))])

    for i in range(0, 24, 4):
        section = abs(i-12)//4
        mesh = peaks[section]
        tip = point(i, 5.78, 6.22 if i == 0 else 5.45)
        ridge = point(i, 4.85, 1.21)
        back = point(i, 5.45, tip[1]-.08)
        for sign in (-1, 1):
            foot = point(i+sign*2, 4.43, 1.24)
            inside = point(i+sign*2, 3.85, 1.24)
            rgb = white if sign == -1 else (.99, .78, .42)
            mesh.append([vertex(ridge, .32, .36, rgb), vertex(foot, .93, .8, rgb), vertex(tip, .21, .04)])
            mesh.append([vertex(foot, .5, .02), vertex(inside, .67, .44), vertex(back, .63, .23), vertex(tip, .33, .03)])
            mesh.append([vertex(inside, .6, .37, shade), vertex(point(i, 3.85, 1.24), .44, .63, shade),
                         vertex(back, .34, .21, shade)])
            mesh.append([vertex(foot, .62, .15), vertex(ridge, .2, .34), vertex(point(i, 4.44, .91), .74, .36)])

        def boss(x, y, z):
            a = pi*i/12
            return (x*cos(a)+(z+.25)*sin(a), y, (z+.48)*cos(a)-.48-x*sin(a))

        mesh = bands[section]
        corners = [(0, 1.05), (.99, .1), (0, -.83), (-.99, .1)]
        for j, (x, y) in enumerate(corners):
            u, v = corners[(j+1)%4]
            mesh.append([vertex(boss(x, y, 4.41), .16, .48), vertex(boss(u, v, 4.41), .38, .14),
                         vertex(boss(.72*u, .72*v, 4.82), .3, .05), vertex(boss(.72*x, .72*y, 4.82), .32, .05)])
            ruby = (1, .26, .19) if j in (0, 3) else (.81, .1, .14)
            mesh.append([vertex(boss(.72*x, .72*y, 4.82), .32, .12, ruby),
                         vertex(boss(.72*u, .72*v, 4.82), .52, .47, ruby),
                         vertex(boss(0, 0, 4.98), .29, .04, (1, .52, .24))])
    return bands, peaks


def stock(code, name):
    return stock_texture(name, f"effect3d/eff/eff{code}.pac/01.nsbmd", name, name)


def save(move, slot, name, textures, parts, scroll=None, *, bones=(), scroll_start=0):
    keys, clips = [], []
    for n, a, b in move.CUTS:
        if int(n) in move.EFFECTS[slot]:
            clips.append((n, len(keys), len(keys)+b-a))
            keys.extend(range(a, b+1))
    frames = len(keys)
    meshes, joints, mats, scrolling = [], [dict(t=None, r=None)], [], []
    white = dict(info=0x2000 | frames, const=32767)
    black = dict(info=0x2000 | frames, const=0)
    for i, (tr, texture, polygons) in enumerate(parts):
        tr.finalize()
        meshes.append(dict(name=tr.name, texture=texture["name"], polygons=polygons,
                           polyId=16*slot+i, alpha=tr.max_alpha, quadStrips=True, depthUpdate=tr.max_alpha == 31))
        if scroll and tr.name in scroll:
            repeat_s, step = scroll[tr.name]
            keyed = isinstance(step, list)
            meshes[-1]["repeat"] = (repeat_s, not keyed)
            offsets = [round((step[f] if keyed else step*(scroll_start+f))*4096) for f in keys]
            across = dict(last=frames, flags=48, const=0)
            if tr.scroll_u:
                across = dict(last=frames, flags=0, data=[round(tr.scroll_u*(scroll_start+f)*4096) for f in keys])
            scrolling.append(dict(name=tr.name,
                scaleS=dict(last=frames, flags=48, const=4096), scaleT=dict(last=frames, flags=48, const=4096),
                rotation=dict(last=frames, flags=32, const=0x10000000), transS=across,
                transT=dict(last=frames, flags=0, data=offsets)))
        joints.append({k: [getattr(tr, k)[f] for f in keys] for k in "trs"})
        mats.append(dict(name=tr.name, diffuse=white, ambient=white, specular=black, emission=black,
                         alpha=dict(info=frames, data=[tr.a[f] for f in keys])))
    for bone in bones:
        bone.finalize()
        joints.append({k: [getattr(bone, k)[f] for f in keys] for k in "trs"})
    material = dict(name=name, frames=frames, flag=1, materials=mats)
    uv = ("05.bin", b"")
    if scrolling:
        pattern = dict(name=name, frames=frames, flag=1, mode=3, materials=scrolling)
        uv = ("05.nsbta", nsbta.encode(dict(format="nsbta", version=1, anims=[pattern])))
    move.pack("effect3d/eff", "eff", slot, [
        ("00.efct", b"EFCT_20070702"+bytes(19)),
        ("01.nsbmd", effectmodel.build(name, meshes, textures, joint_names=[bone.name for bone in bones])),
        ("02.ctb", move.clips("_ef", clips)), ("03.nsbca", author.build_nsbca(name, frames, joints)),
        ("04.nsbma", nsbma.encode(dict(format="nsbma", version=1, anims=[material]))),
        uv, ("06.bin", b"")])


def flare(x, y):
    r = hypot(x, y)
    star = exp(-35*min(abs(x), abs(y))) * (1-r)**2
    glow = exp(-7*r*r)
    return .25+.83*glow+star, (glow+star*2)*smooth(7*(1-r))


def burst_mesh():
    quads = []
    for x in (-1, 1):
        for y in (-1, 1):
            quads.append([((x*u, y*v, 0), (1-u, 1-v), (1, 1, 1))
                          for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))])
    return quads


def pressure_ring():
    mesh = []
    for i in range(32):
        a = i*pi/16
        b = a+pi/16
        mesh.append([((r*cos(t), r*sin(t), 0), (u, v), (1, 1, 1))
                     for t, u in ((a, .27), (b, .34))
                     for r, v in (((.924, .91), (1, .07)) if t == a else ((1, .07), (.924, .91)))])
    return mesh


def molten_arc(side):
    def edge(i, sign):
        t = i/16
        angle = side*t*1.9
        width = .83*(1-t*t)
        pos = (5.4*sin(angle), sign*width, 5.4*cos(angle))
        return pos, (.47+.35*t, .12 if sign == 1 else .92), (1, 1, 1-.66*t)

    return [[edge(i, 1), edge(i, -1), edge(i+1, -1), edge(i+1, 1)] for i in range(16)]


def assemble(m, gold, shine):
    bands, peaks = crown_mesh()
    parts = []
    for section in range(4):
        band = Track(f"band{section}", m.FRAMES, 31)
        peak = Track(f"peak{section}", m.FRAMES, 31)
        parts.extend([(band, gold, bands[section]), (peak, gold, peaks[section])])
        start = m.REVEAL+section*2
        for f in range(start, m.CHASE):
            height = m.ramp(f, start, start+5)
            rise = m.ramp(f, start+3, start+10)
            rise += .1*pulse(f, start+9, 3, 2)
            lock = pulse(f, m.CROWN, 2, 4)
            fade = 1-m.ramp(f, m.RELEASE+3, m.RELEASE+8)
            pitch = author.euler([m.pitch(f), 0, 0])
            y = m.BROW[1]+1.45*(1-m.ramp(f, m.REVEAL, m.CROWN))-.35*lock
            band.show(f, m.on_head(f, [0, y, 0]), pitch, [1, height, 1], 31*height*fade)
            # Extend each point from the upper rim so its base never leaves the band.
            base = y+1.24*(height-rise)
            peak.show(f, m.on_head(f, [0, base, 0]), pitch, [1, rise, 1], 31*fade*min(1, rise*3))
    for side in (-1, 1):
        arc = Track(f"arc{side+1}", m.FRAMES, 30)
        star = Track(f"star{side+1}", m.FRAMES, 30)
        parts.extend([(arc, gold, molten_arc(side)), (star, shine, billboard_quad(1, 1))])
        for f in range(m.REVEAL, m.REVEAL+14):
            t = span(f, m.REVEAL, m.REVEAL+10)
            angle = side*180*(1-t)
            y = m.BROW[1]+1.45*(1-m.ramp(f, m.REVEAL, m.CROWN))
            center = m.on_head(f, [0, y, -.48])
            rot = author.mul3(author.euler([0, angle, 0]), author.euler([m.pitch(f), 0, 0]))
            glow = pulse(f, m.REVEAL+3, 3, 11)+pulse(f, m.REVEAL+10, 5, 3)
            arc.show(f, center, rot, [1, glow, 1], 30*glow)
            tip = add3(center, kit.apply3([0, 0, 5.4], rot))
            star.show(f, tip, billboard(tip, m.camera(f)[0], side*12*f), 4.8, 30*glow)
    return parts


def coronation(m):
    gold = chased_gold()
    shine = effectmodel.texture("shine", 64, 64, *paint_a5i3((64, 64), flare, 2, 31), GOLD)
    flash = stock(10056001, "100560_5")
    crown = assemble(m, gold, shine)
    light, glint, hit, spark, ring = [Track(n, m.FRAMES, 30) for n in ("light", "glint", "hit", "spark", "ring")]
    for f in range(m.REVEAL, m.CHASE):
        eye, _ = m.camera(f)
        front = unit(sub3(eye, m.neck(f)))
        lock = pulse(f, m.CROWN, 2, 5)
        fade = 1-m.ramp(f, m.RELEASE+3, m.RELEASE+8)
        pos = m.on_head(f, [0, m.BROW[1], 0])
        light.show(f, add3(pos, scale3(front, 2)), billboard(pos, eye, 20+f*3), 12,
                   fade*(7*m.ramp(f, m.REVEAL, m.CROWN)+20*lock))
        gleam = m.on_head(f, [0, m.BROW[1], 5.16])
        glint.show(f, gleam, billboard(gleam, eye, 6*f), 4.7, 30*pulse(f, m.CROWN+3, 3, 5))
        if f >= m.HIT-1:
            brow = m.on_head(min(f, m.RELEASE), m.BROW)
            burst = add3(brow, scale3(front, 3))
            hit.show(f, burst, billboard(burst, eye, 12), 5+8*span(f, m.HIT, m.HIT+5),
                     26*pulse(f, m.HIT+1, 2, 3))
            spark.show(f, burst, billboard(burst, eye, 11*f), 15,
                       23*pulse(f, m.HIT+1, 1, 3)+24*pulse(f, m.RELEASE, 2, 4))
            if f >= m.RELEASE:
                u = span(f, m.RELEASE, m.RELEASE+12)
                ring.show(f, add3(brow, [0, 0, 3+15*u]), author.euler([4, -21, 0]),
                          2+24*ease_out(u, 1.8), 21*(1-u))
    quad = billboard_quad(1, 1)
    air = dict(gold, name="pressure", palette=b"\xff\x7f"*16)
    save(m, 1, "crown", [gold, shine, flash, air],
         crown + [(light, shine, quad), (glint, shine, quad), (hit, flash, burst_mesh()),
                  (spark, shine, quad), (ring, air, pressure_ring())])


def cone():
    rings = []
    for z, radius, v in ((.2, 1.7, .99), (-.8, 2.2, .95), (-4, 2.7, .81), (-15, 4.3, .51), (-36, 6.5, 0)):
        ring = []
        for i in range(17):
            a = pi*i/8
            ring.append(((radius*cos(a), radius*sin(a), z), (i/16, v), (1, 1, 1)))
        rings.append(ring)
    return [[a[i], a[i+1], b[i+1], b[i]] for a, b in zip(rings, rings[1:]) for i in range(16)]


def air(m):
    wind = stock(10009001, "rocket_s_07")
    wind["palette"] = b"\xff\x7f"*8
    mesh = cone()
    parts = []
    for i in range(2):
        trail = Track(f"air{i}", m.FRAMES, 30)
        parts.append((trail, wind, mesh))
        for f in range(m.RELEASE, m.FRAMES):
            incoming = f >= m.INTERCEPT
            if incoming:
                axis = sub3(m.ball(m.FRAMES-1), m.ball(m.INTERCEPT))
            else:
                axis = sub3(m.ball(f+1), m.ball(f)) if f in (m.CHASE, m.RUSH) else sub3(m.ball(f), m.ball(f-1))
            grow = 1 if incoming else ease_out(span(f, m.RELEASE, m.RELEASE+3))
            turn = author.euler([0, 0, (1-2*i)*f*18])
            rot = author.mul3(turn, kit.aim(axis))
            w = (.93+.18*i+.07*sin(f*1.7))*(.79 if incoming else 1)
            length = grow*(1.18-.34*i+.15*sin(1.35*f+i))
            trail.show(f, m.ball(f), rot, [w, w, length], grow*(26-10*i))
    save(m, 2, "air", [wind], parts)


def ground(m):
    dust = stock("01100101", "smoke01")
    kick = stock(10056001, "100560_5")
    parts = []
    for i in range(3):
        puff = Track(f"dust{i}", m.FRAMES, 30)
        parts.append((puff, dust, billboard_quad(1, 1)))
        for f in range(m.LEAP-2, m.LEAP+14):
            u = span(f, m.LEAP-2, m.LEAP+14)
            pos = [(i-1)*7*ease_out(u), 1+6*u, 1+(i-1)*15*ease_out(u)]
            puff.show(f, pos, billboard(pos, m.camera(f)[0], (i-1)*f*4), 4+7*u, 28*m.ramp(f, m.LEAP-2, m.LEAP)*(1-u)**2)
        for f in range(m.LAND-1, m.CHASE):
            u = span(f, m.LAND, m.CHASE)
            pos = [(i-1)*4*ease_out(u), 1+3*u, m.body(m.LAND)[2]+1+(i-1)*11*ease_out(u)]
            puff.show(f, pos, billboard(pos, m.camera(f)[0], i*62), 3+5*u, 22*m.ramp(f, m.LAND-1, m.LAND+1)*(1-u))
    chip = Track("flick", m.FRAMES, 30)
    for f in range(m.FLICK-1, m.FLICK+5):
        pos = [-2, 1.68, 5.1]
        chip.show(f, pos, billboard(pos, m.camera(f)[0], -28), 4.2, 22*pulse(f, m.FLICK, 1, 5))
    parts.append((chip, kick, burst_mesh()))
    save(m, 3, "turf", [dust, kick], parts)


def build(move):
    coronation(move)
    air(move)
    ground(move)
