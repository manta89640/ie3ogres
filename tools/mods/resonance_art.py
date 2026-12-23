"""Painted Odyssey sky and profile with IE3's light, impact and trail textures."""

from math import cos, hypot, pi, sin, tau
from pathlib import Path
import struct

from PIL import Image

import hissatsu_kit as kit
from hissatsu_kit import add3, billboard, lerp3, pulse, scale3, span, sub3
from kaen_ippitsu_art import billboard_quad
from miniature_heaven_art import stock_texture
from nitro import author, effectmodel
from zeal_beyond_art import Effect

ART = Path(__file__).with_name("resonance")
STOCK = {
    "echo": (10259001, "G_shock_03", "G_shock_03_pl"),
    "pulse": (10418001, "pala_impact_05", "pala_impact_05"),
    "light": (10041001, "koro_03", "koro_03"),
    "spark": (10223001, "ice_kira", "ice_kira_pl"),
    "beam": (10069001, "100690_03", "100690_03"),
    "fire": (10402001, "hellfire_05", "hellfire_05"),
    "burst": (10320001, "bakuretu_07", "bakuretu_07"),
}


def texture(name):
    if name in STOCK:
        code, image, palette = STOCK[name]
        return stock_texture(name, f"effect3d/eff/eff{code}.pac/01.nsbmd", image, palette)
    with Image.open(ART/f"{name}.png") as source:
        indexed = source.convert("RGB").quantize(colors=256 if name == "horizon" else 32)
        colors = indexed.getpalette()
        palette = list(zip(colors[::3], colors[1::3], colors[2::3]))
        if name == "horizon":
            words = [sum(round(v*31/255) << (5*i) for i, v in enumerate(rgb)) for rgb in palette]
            return dict(name=name, width=source.width, height=source.height, format=4,
                        texels=indexed.tobytes(), palette=struct.pack("<256H", *words))
        alpha = [(a*7+127)//255 for a in source.getchannel("A").tobytes()]
        return effectmodel.texture(name, *source.size, indexed.tobytes(), alpha, palette, effectmodel.FORMAT_A3I5)


def ring(texture_name, ground=False):
    color = (.53, 1, .94) if texture_name == "pulse" else (1, .88, .6)
    quads = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            quad = []
            for x, y in ((0, 0), (1, 0), (1, 1), (0, 1)):
                pos = (sx*x, 0, sy*y) if ground else (sx*x, sy*y, 0)
                quad.append((pos, (1-x, 1-y), color))
            quads.append(quad)
    return quads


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
        sky.show(f, pos, rot, [depth*.59, depth*.407, 1], 31)
        for i, face in enumerate(faces):
            offset = .272 + .032*i + .012*sin(.05*f) + .019*i*beat
            centre = add3(add3(pos, scale3(right, depth*offset)), scale3(back, 1+i*.4))
            size = depth*(.34+.016*beat)
            face.show(f, centre, rot, [size*.5, size, 1], (30, 9*beat, 5*beat)[i])
        row = .31*((f-move.PLANT)%32/16-1)
        center = add3(add3(pos, scale3(up, row*depth)), scale3(back, 3))
        scan.show(f, center, billboard(target, eye, 90), [.007*depth, .65*depth, 1], 5+7*beat)
    fx.save(texture, move.clip_table)


def charge(move):
    fx = Effect(move, 2, "oscillator")
    floor = [fx.part(f"wave{i}", tex, ring(tex, ground=True)) for i,tex in enumerate(("echo", "pulse"))]
    glow = fx.part("charge", "light")
    echoes = [fx.part(f"delay{i}", "spark" if i%2 else "light") for i in range(6)]
    orbits = [fx.part(f"orbit{i}", tex, ring(tex)) for i,tex in enumerate(("echo", "pulse"))]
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
            tr.show(f, prev, billboard(prev, eye), 3.6-.34*i, (22-3*i)*(1-move.ramp(f, 170, 180)))
        if move.PLANT <= f <= move.HIT:
            for i, tr in enumerate(orbits):
                size = 5+2*i+2*beat+9*pulse(f, 150, 15, 23)
                angle = author.euler([48*sin(.12*f+i*pi), f*5+90*i, 24])
                tr.show(f, b, angle, size, 29*move.ramp(f, move.PLANT, move.PLANT+7))
    fx.save(texture, move.clip_table)


def flight(move):
    fx = Effect(move, 3, "signal")
    trails = [fx.part(f"trace{i}", "fire" if i%2 else "beam", billboard_quad(1, -1)) for i in range(7)]
    rings = [fx.part(f"boom{i}", tex, ring(tex)) for i, tex in enumerate(("echo", "pulse", "echo"))]
    flash = fx.part("flash", "light")
    edge = fx.part("rim", "echo", ring("echo"))
    flare = fx.part("glint", "spark")
    burst = fx.part("impact", "burst")
    for f in fx.keys:
        eye, _ = move.camera(f)
        b = move.ball(f)
        blast = pulse(f, move.HIT+1, 1, 5)
        power = move.ramp(f, 164, move.HIT)
        front = add3(b, scale3(kit.unit(sub3(eye,b)), 2.2))
        face = billboard(front, eye)
        flash.show(f, front, face, 4+3*power+14*blast, 17*power+10*blast)
        edge.show(f, front, face, 3.4+.45*move.beat(f)+5*blast, 29*power)
        flare.show(f, front, face, [9+18*blast, .52+1.6*blast, 1], 28*power)
        if f < move.HIT:
            continue
        if f <= move.HIT+6:
            age = span(f, move.HIT, move.HIT+6)
            burst.show(f, move.CONTACT, billboard(move.CONTACT, eye), 6+17*kit.ease_out(age), 30*(1-age))
        for i, shock in enumerate(rings):
            t = f-move.HIT-i*5
            if t >= 0:
                u = (t%15)/15
                pos = sub3(b, scale3(move.DRIVE, 42*u*move.ramp(f, move.RELEASE, move.RELEASE+10)))
                shock.show(f, pos, kit.aim(move.DRIVE), 4+23*u, 30*(1-u))
        if f > move.HIT:
            length = min(142, b[2]-move.CONTACT[2])
            for i, tr in enumerate(trails):
                a = tau*i/7 + .068*f
                offset = [cos(a), sin(a), 0]
                start = add3(b, scale3(offset, 1.7))
                finish = add3(sub3(b, scale3(move.DRIVE, length)), scale3(offset, 2+length*.09))
                tr.show(f, lerp3(start, finish, .5), kit.ribbon(finish, start, eye),
                        [2.7 if i%2 else 1.1+move.beat(f), hypot(*sub3(start, finish))*.5, 1], 28)
    fx.save(texture, move.clip_table)


def build(move):
    stage(move)
    charge(move)
    flight(move)
