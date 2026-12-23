"""Odyssey's profile, horizontal beams and amber phosphor on the DS effect rig."""

from math import cos, exp, hypot, pi, sin, tau
import random
import struct

import hissatsu_kit as kit
from castle_wall_art import paint_a5i3
from hissatsu_kit import add3, billboard, lerp3, pulse, scale3, span, sub3
from kaen_ippitsu_art import ground_quad
from nitro import author, effectmodel
from zeal_beyond_art import Effect

GOLD = [(68, 12, 28), (146, 29, 27), (213, 49, 22), (251, 93, 21),
        (255, 153, 39), (255, 199, 58), (255, 240, 112), (255, 255, 236)]
MINT = [(14, 31, 42), (7, 74, 67), (9, 129, 102), (15, 183, 130),
        (62, 227, 141), (117, 255, 153), (195, 255, 185), (249, 255, 232)]


def horizon():
    rng = random.Random(9670)
    palette = [(0, 0, 0)]
    for a, b in [((22, 12, 25), (217, 107, 40)), ((27, 18, 29), (255, 192, 44)),
                 ((19, 31, 30), (143, 231, 124)), ((209, 32, 20), (255, 255, 85))]:
        palette.extend(lerp3(a, b, i/62) for i in range(63))
    palette.extend([(255, 246, 185)]*3)
    colors = [sum(round(c*31/255) << (5*i) for i,c in enumerate(color)) for color in palette]
    texels = bytearray()
    for y in range(128):
        for x in range(256):
            grain = rng.uniform(-2, 2) - 4*(y%2)
            distance = hypot((x-148)*.53, y-63)
            light = 14+32*exp(-distance**2/3100)+grain
            value = light
            if y < 88 and (y-61) % 6 == 0:
                value = 127+light*.84
            if y > 87:
                depth = (y-87)/41
                ray = (x-130)/(depth+.05)
                edge = min(abs(ray%50-25), abs((125/(depth+.05))%60-30))
                value = 64+max(0, 16-16*depth+grain+40*exp(-edge*depth*.82))
            if y in (87, 88):
                value = 121 if y == 87 else 102
            texels.append(max(1, min(255, round(value))))
    return dict(name="horizon", width=256, height=128, format=4, texels=bytes(texels),
                palette=struct.pack("<256H", *colors))


def profile():
    contour = [(52, 0), (41, 3), (32, 9), (25, 18), (21, 28), (20, 40), (17, 45),
               (19, 49), (17, 54), (8, 66), (9, 69), (17, 71), (16, 76), (19, 79),
               (16, 82), (20, 86), (20, 93), (23, 97), (37, 97), (40, 100), (41, 114),
               (33, 121), (13, 127)]
    pixels, alpha = [], []
    for y in range(128):
        (a, start), (b, end) = next((p,q) for p,q in zip(contour, contour[1:]) if p[1] <= y <= q[1])
        edge = a + (b-a)*span(y, start, end)
        for x in range(64):
            d = x-edge
            fade = min(span(y, 0, 8), span(127-y, 0, 9), span(63-x, 0, 8))
            if d > 3:
                pixels.append(0)
                alpha.append(round(19*fade))
            else:
                pixels.append(max(1, min(7, round(7-y/19+.7*cos(d)))))
                alpha.append(round(31*fade*min(1, exp((d+1)*.44))))
    return effectmodel.texture("profile", 64, 128, pixels, alpha, [(22, 14, 23)]+GOLD[1:])


def texture(name):
    if name == "horizon":
        return horizon()
    if name == "profile":
        return profile()

    def ring(x, y):
        d = abs(hypot(x,y)-.77)
        return .6+.4*exp(-40*d), .9*exp(-1050*d*d)+.39*exp(-13*d)

    def glow(x, y):
        r = hypot(x,y)
        return 1.04-.84*r, exp(-4.6*r*r)

    def streak(x, y):
        return 1-abs(x), exp(-15*x*x)*min(1, (1-abs(y))*8)

    size, shader, palette = {
        "pulse": ((64, 64), ring, MINT), "echo": ((64, 64), ring, GOLD),
        "light": ((64, 64), glow, GOLD), "spark": ((32, 32), glow, MINT),
        "beam": ((16, 32), streak, MINT), "fire": ((16, 32), streak, GOLD),
    }[name]
    return effectmodel.texture(name, *size, *paint_a5i3(size, shader, samples=2, max_alpha=31), palette)


def stage(move):
    fx = Effect(move, 1, "odyssey")
    sky = fx.part("sky", "horizon", opaque=True)
    faces = [fx.part(f"face{i}", "profile") for i in range(3)]
    scan = fx.part("scan", "beam")
    for f in fx.keys:
        eye, target = move.camera(f)
        rot = billboard(target, eye)
        right, up, back = rot[:3], rot[3:6], rot[6:]
        depth = max(62, 28+hypot(*sub3(eye, target)))
        pos = sub3(eye, scale3(back, depth))
        beat = move.beat(f)
        sky.show(f, pos, rot, [depth*.71, depth*.46, 1], 31)
        for i, face in enumerate(faces):
            offset = .18 + .022*i + .028*sin(.05*f) + .026*i*beat
            centre = add3(add3(pos, scale3(right, depth*offset)), scale3(back, 1+i*.4))
            size = depth*(.32+.02*beat)
            face.show(f, centre, rot, [size*.5, size, 1], (30, 14, 9)[i])
        row = .31*((f-move.PLANT)%32/16-1)
        center = add3(add3(pos, scale3(up, row*depth)), scale3(back, 3))
        scan.show(f, center, billboard(target, eye, 90), [.011*depth, .65*depth, 1], 12+9*beat)
    fx.save(texture, move.clip_table)


def charge(move):
    fx = Effect(move, 2, "oscillator")
    floor = [fx.part(f"wave{i}", tex, ground_quad(1, 1, 0)) for i,tex in enumerate(("echo", "pulse"))]
    glow = fx.part("charge", "light")
    echoes = [fx.part(f"delay{i}", "spark" if i%2 else "light") for i in range(6)]
    orbits = [fx.part(f"orbit{i}", tex) for i,tex in enumerate(("echo", "pulse"))]
    for f in fx.keys:
        eye, _ = move.camera(f)
        b = move.ball(f)
        beat = move.beat(f)
        if move.TOUCHES[0] <= f <= move.JUMP+12:
            previous = [t for t in move.BEATS if t <= f]
            for i, t in enumerate(reversed(previous[-2:])):
                u = span(f, t, t+28)
                x, _, z = move.ball(t)
                floor[i].show(f, [x, .28+i*.06, z], kit.IDENTITY, 2+32*u, 30*(1-u))
        gain = move.ramp(f, 0, move.PLANT)*(1-move.ramp(f, move.HIT, move.RELEASE))
        glow.show(f, b, billboard(b, eye), 4+4*gain+2*beat, 9+14*gain+6*beat)
        for i, tr in enumerate(echoes):
            prev = move.ball(max(0, f-2*(i+1)))
            tr.show(f, prev, billboard(prev, eye), 3.6-.34*i, (22-3*i)*(1-move.ramp(f, 154, 164)))
        if move.PLANT <= f <= move.HIT:
            for i, tr in enumerate(orbits):
                size = 5+2*i+2*beat+9*pulse(f, 115, 25, 44)
                angle = author.euler([48*sin(.12*f+i*pi), f*5+90*i, 24])
                tr.show(f, b, angle, size, 29*move.ramp(f, move.PLANT, move.PLANT+7))
    fx.save(texture, move.clip_table)


def flight(move):
    fx = Effect(move, 3, "signal")
    trails = [fx.part(f"trace{i}", "fire" if i%2 else "beam") for i in range(7)]
    rings = [fx.part(f"boom{i}", "pulse" if i%2 else "echo") for i in range(3)]
    flash = fx.part("flash", "light")
    edge = fx.part("rim", "echo")
    flare = fx.part("glint", "spark")
    for f in fx.keys:
        eye, _ = move.camera(f)
        b = move.ball(f)
        blast = pulse(f, move.HIT, 3, 11)
        power = move.ramp(f, 164, move.HIT)
        front = add3(b, scale3(kit.unit(sub3(eye,b)), 2.2))
        face = billboard(front, eye)
        flash.show(f, front, face, 4+3*power+18*blast, 25*power+5*blast)
        edge.show(f, front, face, 3.4+.45*move.beat(f)+5*blast, 29*power)
        flare.show(f, front, face, [9+18*blast, .52+1.6*blast, 1], 28*power)
        if f < move.HIT:
            continue
        for i, ring in enumerate(rings):
            t = f-move.HIT-i*5
            if t >= 0:
                u = (t%15)/15
                pos = sub3(b, scale3(move.DRIVE, 42*u*move.ramp(f, move.RELEASE, move.RELEASE+10)))
                ring.show(f, pos, kit.aim(move.DRIVE), 4+23*u, 30*(1-u))
        if f > move.RELEASE:
            length = min(142, b[2]-move.ball(move.RELEASE)[2])
            for i, tr in enumerate(trails):
                a = tau*i/7 + .068*f
                offset = [cos(a), sin(a), 0]
                start = add3(b, scale3(offset, 1.7))
                finish = add3(sub3(b, scale3(move.DRIVE, length)), scale3(offset, 2+length*.09))
                tr.show(f, lerp3(start, finish, .5), kit.ribbon(finish, start, eye),
                        [1.6+move.beat(f), hypot(*sub3(start, finish))*.5, 1], 29)
    fx.save(texture, move.clip_table)


def build(move):
    stage(move)
    charge(move)
    flight(move)
