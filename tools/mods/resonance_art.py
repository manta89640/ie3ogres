"""Painted Odyssey sky and profile with IE3's light, impact and trail textures."""

from math import cos, hypot, sin
from pathlib import Path
import struct

from PIL import Image

import hissatsu_kit as kit
from hissatsu_kit import add3, billboard, pulse, scale3, span, sub3
from kaen_ippitsu_art import billboard_quad, ground_quad
from miniature_heaven_art import stock_texture
from nitro import effectmodel
from zeal_beyond_art import Effect

ART = Path(__file__).with_name("resonance")
STOCK = {
    "echo": (10259001, "G_shock_03", "G_shock_03_pl"),
    "pulse": (10418001, "pala_impact_05", "pala_impact_05"),
    "light": (10041001, "koro_03", "koro_03"),
    "spark": (10223001, "ice_kira", "ice_kira_pl"),
    "beam": (10069001, "100690_03", "100690_03"),
    "bar": (10440002, "s_ray_02", "s_ray_02"),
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


def floor_ring(texture_name):
    color = (.53, 1, .94) if texture_name == "pulse" else (1, .88, .6)
    quads = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            quad = []
            for x, y in ((0, 0), (1, 0), (1, 1), (0, 1)):
                pos = (sx*x, 0, sy*y)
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
            if f > move.HIT:
                continue
            offset = .272 + .032*i + .012*sin(.05*f) + .019*i*beat
            centre = add3(add3(pos, scale3(right, depth*offset)), scale3(back, 1+i*.4))
            size = depth*(.34+.016*beat)
            face.show(f, centre, rot, [size*.5, size, 1], (30, 9*beat, 5*beat)[i]*(1-move.ramp(f, move.HIT-5, move.HIT)))
        row = .31*((f-move.PLANT)%32/16-1)
        center = add3(add3(pos, scale3(up, row*depth)), scale3(back, 3))
        scan.show(f, center, billboard(target, eye, 90), [.007*depth, .65*depth, 1], 5+7*beat)
    fx.save(texture, move.clip_table)


def charge(move):
    fx = Effect(move, 2, "oscillator")
    floor = [fx.part(f"wave{i}", tex, floor_ring(tex)) for i, tex in enumerate(("echo", "pulse"))]
    shadow = fx.part("stance", "light", ground_quad(1, 1, 0, (.15, .1, .2)))
    contact = fx.part("contact", "light", ground_quad(1, 1, 0, (.08, .05, .12)))
    glow = fx.part("charge", "light")
    glint = fx.part("key", "spark")
    bars = [fx.part(f"meter{i}", "bar", billboard_quad(1, 1, (.83, 1, .32))) for i in range(10)]
    for f in fx.keys:
        eye, _ = move.camera(f)
        b = move.ball(f)
        beat = move.beat(f)
        if move.TOUCHES[0] <= f < move.PLANT:
            previous = [t for t in move.BEATS if t <= f]
            for i, t in enumerate(reversed(previous[-2:])):
                u = span(f, t, t+18)
                x, _, z = move.ball(t)
                floor[i].show(f, [x, .28+i*.06, z], kit.IDENTITY, 2+22*u, 29*(1-u))
        rot = billboard(b, eye)
        fade = 1-move.ramp(f, move.HIT-6, move.HIT)
        glow.show(f, b, rot, 3.4+2*beat, (8+12*beat)*fade)
        if f < move.PLANT or f >= move.HIT:
            continue
        if f < move.JUMP+8:
            ground = 1-move.ramp(f, move.JUMP, move.JUMP+8)
            shadow.show(f, [0, -.1, .8], kit.IDENTITY, [9, 1, 6], 29*ground)
        if f <= move.FLICK:
            contact.show(f, [b[0], 0, b[2]], kit.IDENTITY, [3.4, 1, 3], 29*(1-move.ramp(f, move.SCOOP, move.FLICK)))
        right, up, back = rot[:3], rot[3:6], rot[6:]
        gain = move.ramp(f, move.PLANT, move.PLANT+4)*fade
        star = add3(add3(b, scale3(right, -1.25)), scale3(up, 1.25))
        glint.show(f, add3(star, scale3(back, 1.5)), rot, .9+2*beat, 29*gain)
        for i, bar in enumerate(bars):
            side = 1 if i >= 5 else -1
            column = i%5
            height = .32 + (1-.13*column)*(2*move.beat(f-column)+.8*sin(f*.38+column)**2)
            pos = add3(b, scale3(right, side*(2.7+.93*column)))
            bar.show(f, pos, rot, [.32, height, 1], 29*gain)
    fx.save(texture, move.clip_table)


def staff_line(index):
    tint = (1, .74, .23) if index in (0, 7) else (.74, 1, .25)
    lane = index-3.5
    return [[((x, lane*(.12+.26*x)+side*(.033+.04*x), 0), (.5, .98-.94*x), tint)
             for x, side in ((0, -1), (1, -1), (1, 1), (0, 1))]]


def flight(move):
    fx = Effect(move, 3, "signal")
    trails = [fx.part(f"band{i}", "bar", staff_line(i)) for i in range(8)]
    head = fx.part("odyssey", "profile")
    spark = fx.part("shine", "spark")
    flash = fx.part("light", "light")
    burst = fx.part("impact", "burst")
    for f in fx.keys:
        if f < move.HIT:
            continue
        eye, target = move.camera(f)
        rot = billboard(target, eye)
        right, up, back = rot[:3], rot[3:6], rot[6:]
        b = move.ball(f)
        blast = pulse(f, move.HIT+1, 1, 5)
        beat = move.beat(f)
        if f <= move.HIT+6:
            age = span(f, move.HIT, move.HIT+6)
            burst.show(f, move.CONTACT, billboard(move.CONTACT, eye), 6+17*kit.ease_out(age), 30*(1-age))
        if f == move.HIT:
            continue
        size = (10+1.6*beat+3*move.ramp(f, move.HIT, move.CHASE))*kit.ease_out(span(f, move.HIT, move.HIT+5))
        centre = sub3(sub3(b, scale3(back, 3)), scale3(up, .12*size))
        head.show(f, centre, rot, [.66*size, size, 1], 30)
        origin = sub3(add3(centre, scale3(right, .24*size)), scale3(back, 1))
        length = min(115, b[2]-move.CONTACT[2])
        for i, trail in enumerate(trails):
            trail.show(f, origin, rot, [length*(.87+.13*cos(i*1.8)), size, 1], 25+5*move.beat(f-i))
        flash.show(f, add3(b, scale3(back, 2.1)), rot, 3.6+2*beat+9*blast, 13+15*blast)
        spark.show(f, add3(b, scale3(back, 2.3)), rot, [4+4*beat, 2, 1], 24)
    fx.save(texture, move.clip_table)


def build(move):
    stage(move)
    charge(move)
    flight(move)
