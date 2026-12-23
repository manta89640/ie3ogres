"""Painted Odyssey sky and profile with IE3's light, impact and trail textures."""

from math import cos, hypot, pi, sin
from pathlib import Path
import struct

from PIL import Image

import hissatsu_kit as kit
from hissatsu_kit import add3, billboard, pulse, scale3, span, sub3
from kaen_ippitsu_art import ground_quad
from miniature_heaven_art import stock_texture
from nitro import effectmodel
from zeal_beyond_art import Effect

ART = Path(__file__).with_name("resonance")
STOCK = {
    "echo": (10259001, "G_shock_03", "G_shock_03_pl"),
    "pulse": (10418001, "pala_impact_05", "pala_impact_05"),
    "light": (10041001, "koro_03", "koro_03"),
    "spark": (10223001, "ice_kira", "ice_kira_pl"),
    "bar": (10440002, "s_ray_02", "s_ray_02"),
    "ivory": (10316001, "w103160_01", "w103160_01"),
    "flare": (10084001, "eff100840_09", "eff100840_09"),
    "crescent": (10357001, "f_apper_15", "f_apper_15_pl"),
    "embers": (10432002, "eff104320_06", "eff104320_06"),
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


def ring(texture_name, upright=False):
    color = (.53, 1, .94) if texture_name == "pulse" else (1, .88, .6)
    quads = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            quad = []
            for x, y in ((0, 0), (1, 0), (1, 1), (0, 1)):
                pos = (sx*x, sy*y, 0) if upright else (sx*x, 0, sy*y)
                quad.append((pos, (1-x, 1-y), color))
            quads.append(quad)
    return quads


def groove(index):
    tint = (1, .59, .13) if index%2 else (1, .89, .48)

    def edge(step, side):
        u = step/12
        angle = 1.88*u
        radius = .64+.31*u+side*(.025+.047*u)
        pos = (radius*cos(angle), .26*u*u, -radius*sin(angle))
        return pos, (.5, .98-.94*u), tint

    return [[edge(k, -1), edge(k, 1), edge(k+1, 1), edge(k+1, -1)] for k in range(12)]


def dusk():
    # Sample the painted sky above the fan and the grille below it.
    def row(y, left, right):
        return [((-1, y, 0), (0, left), (1, 1, 1)), ((1, y, 0), (1, right), (1, 1, 1))]

    return [row(-.34, .299, .14)+row(1, 0, 0)[::-1],
            row(-1, 1, 1)+row(-.34, .61, .81)[::-1]]


def stage(move):
    fx = Effect(move, 1, "odyssey")
    sunset = fx.part("dusk", "horizon", dusk(), opaque=True)
    face = fx.part("face", "profile")
    glow = fx.part("sunset", "light")
    arcs = [fx.part(f"groove{i}", "bar", groove(i)) for i in range(8)]
    for f in fx.keys:
        eye, target = move.camera(f)
        rot = billboard(target, eye)
        right, up, back = rot[:3], rot[3:6], rot[6:]
        depth = max(62, 28+hypot(*sub3(eye, target)))
        pos = sub3(eye, scale3(back, depth))
        beat = move.beat(f)
        spin = move.ramp(f, move.FLICK, move.HIT)
        sweep = sin(spin*pi)
        angle = 6*sin(.094*(f-move.PLANT))-18*sweep
        drift = .08*sin(.081*f)-.11*move.ramp(f, move.HIT, move.END)
        centre = add3(pos, scale3(right, depth*drift))
        zoom = depth*(.5+.14*sweep+.025*beat)
        sunset.show(f, centre, billboard(target, eye, angle), [1.65*zoom, 1.12*zoom, 1], 31)
        spread = move.ramp(f, move.DRAW, move.BRACE)
        if f >= move.HIT:
            continue
        offset = .25+.057*sin(.072*f)+.12*sweep
        centre = add3(add3(pos, scale3(right, depth*offset)), scale3(back, 2))
        size = depth*(.35+.025*beat+.055*sin(.046*f))
        fade = 1-move.ramp(f, 176, move.HIT)
        halo = add3(add3(centre, scale3(right, -.11*depth)), scale3(up, .1*depth))
        glow.show(f, sub3(halo, back), rot, size*(.85+.28*beat), (17+9*beat)*fade)
        face.show(f, centre, rot, [size*.5, size, 1], (30-12*spread)*fade)
        pivot = kit.lerp3([0, .2, 1], [9, .2, 1.7], spread)
        for i, arc in enumerate(arcs):
            gain = move.ramp(f, move.DRAW+i, move.DRAW+i+10)
            pull = move.ramp(f, 168+i, move.HIT)
            radius = (6+1.6*i+spread*7+2*move.beat(f-2*i))*(1-.9*pull)
            rise = spread*(1+1.2*(i%4))
            centre = kit.lerp3(add3(pivot, [0, rise, 0]), move.ball(f), pull)
            turn = 45*i+(f-move.PLANT)*(3+.33*i)+450*spin+140*pull
            arc.show(f, centre, kit.yaw(turn), [radius, radius*(.3+spread), radius], gain*(16+10*spread))
    fx.save(texture, move.clip_table)


def charge(move):
    fx = Effect(move, 2, "oscillator")
    floor = [fx.part(f"wave{i}", tex, ring(tex)) for i, tex in enumerate(("echo", "pulse"))]
    shadow = fx.part("stance", "light", ground_quad(1, 1, 0, (.15, .1, .2)))
    contact = fx.part("contact", "light", ground_quad(1, 1, 0, (.08, .05, .12)))
    glow = fx.part("charge", "light")
    glint = fx.part("key", "spark")
    core = fx.part("core", "light")
    shell = [fx.part(f"crescent{i}", "crescent") for i in range(2)]
    sparks = [fx.part(f"mote{i}", "spark") for i in range(4)]
    touches = [t for t, _, _ in move.ROLLS] + [move.CROSS, move.FLICK]
    rig = move.player(0)
    for f in fx.keys:
        eye, _ = move.camera(f)
        b = move.ball(f)
        beat = move.beat(f)
        if move.BEATS[0] <= f < move.BRACE:
            previous = [t for t in move.BEATS if t <= min(f, move.DRAW)]
            for i, t in enumerate(reversed(previous[-2:])):
                u = span(f, t, t+18)
                x, _, z = move.ball(t)
                floor[i].show(f, [x, .28+i*.06, z], kit.IDENTITY, 2+22*u, 29*(1-u))
        rot = billboard(b, eye)
        right, up, back = rot[:3], rot[3:6], rot[6:]
        if f >= move.HIT:
            continue
        fade = 1-move.ramp(f, move.HIT-4, move.HIT)
        charge = sum(move.ramp(f, t, t+4) for t in touches)/len(touches)
        strength = charge*fade
        glow.show(f, sub3(b, back), rot, 3.6+3.8*charge+1.6*beat, (7+18*charge+5*beat)*fade)
        core.show(f, add3(b, scale3(back, 2)), rot, 2.3+1.5*charge, (15+7*beat)*strength)
        spin = 1.6*f+.037*f*f
        for i, arc in enumerate(shell):
            angle = spin+180*i
            radius = (2.55+1.45*charge+.6*beat)*(1-.42*(1-fade))
            arc.show(f, sub3(b, scale3(back, .45)), billboard(b, eye, angle), radius, 30*strength)
        for i, fleck in enumerate(sparks):
            u = ((f-move.BEATS[0]+4*i)%16)/16
            angle = .014*spin+i*pi/2+u*1.5
            distance = 2+(1-u)*(3+4*charge)
            offset = add3(scale3(right, cos(angle)), scale3(up, sin(angle)))
            pos = add3(b, scale3(offset, distance))
            fleck.show(f, pos, rot, .68+1.25*charge, 30*sin(pi*u)*strength)
        star = add3(add3(b, scale3(right, -1.25)), scale3(up, 1.25))
        glint.show(f, add3(star, scale3(back, 1.5)), rot, .65+charge+2.3*beat, (18+12*beat)*fade)
        if f < move.PLANT:
            continue
        hip = kit.world_point(rig, ("waist", "root"), f)
        shadow.show(f, [hip[0], -.1, hip[2]], kit.IDENTITY, [9, 1, 6], 29*fade)
        if f >= move.BRACE:
            palm = kit.world_point(rig, move.LEFT_HAND, f)
            contact.show(f, [palm[0], 0, palm[2]], kit.IDENTITY, [4, 1, 4], 29*fade)
            for i, wave in enumerate(floor):
                u = ((f-move.BRACE+8*i)%16)/16
                wave.show(f, [palm[0], .28+i*.06, palm[2]], kit.IDENTITY, 2+22*u, 29*(1-u)*fade)
        if f <= move.FLICK:
            contact.show(f, [b[0], 0, b[2]], kit.IDENTITY, [3.4, 1, 3], 29*(1-move.ramp(f, move.SCOOP, move.FLICK)))
    fx.save(texture, move.clip_table)


def staff_line(index):
    lane = index-3.5
    edge = abs(lane)/3.5
    tint = (1, .73, .16) if edge == 1 else (.69+.15*edge, 1, .22)

    def vertex(step, side):
        x = step/32
        crest = sin(4*pi*x-.65)
        spacing = .17+.38*x+.09*crest
        width = (.057+.045*x)*(1+.24*cos(8*pi*x+lane))
        y = lane*spacing+.26*sin(3*pi*x)+side*width
        brightness = .84+.16*sin(6*pi*x+edge)
        return (x, y, 0), (.5, .96-.89*x), scale3(tint, brightness)

    return [[vertex(k, -1), vertex(k, 1), vertex(k+1, 1), vertex(k+1, -1)] for k in range(32)]


def prow():
    outline = [(-1.43, 0, -1.43, 0), (-.94, .48, -.89, .17), (-.56, .72, -.53, .39),
               (-.15, .86, -.15, .48), (.30, .9, .3, .53), (.69, .89, .69, .65),
               (1.04, .94, 1.04, .83), (1.52, 1.19, 1.52, 1.19)]
    strips = []
    for side in (-1, 1):
        edges = []
        for i, (x, y, inner_x, inner_y) in enumerate(outline):
            v = .07+.82*i/(len(outline)-1)
            edges.append([((x, side*y, 0), (.24, v), (1, .71, .25)),
                          ((inner_x, side*inner_y, 0), (.54, v), (1, 1, .86))])
        strips.extend(a+b[::-1] for a, b in zip(edges, edges[1:]))
    return strips


def flight(move):
    fx = Effect(move, 3, "signal")
    trails = [fx.part(f"band{i}", "bar", staff_line(i)) for i in range(8)]
    fins = [fx.part(f"fin{i}", "flare") for i in range(2)]
    bow = fx.part("bow", "crescent")
    nose = fx.part("nose", "ivory", prow())
    point = fx.part("point", "spark")
    spark = fx.part("shine", "spark")
    flash = fx.part("light", "light")
    burst = fx.part("impact", "burst")
    waves = [fx.part(f"pulse{i}", "echo", ring("echo", upright=True)) for i in range(2)]
    motes = [fx.part(f"dust{i}", "embers") for i in range(3)]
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
        size = 4.6+.75*beat+.95*move.ramp(f, move.HIT, move.CHASE)
        origin = sub3(b, scale3(back, 2.4))
        length = min(73, b[2]-move.CONTACT[2])
        for i, trail in enumerate(trails):
            ripple = sin(.29*f+.11*i)
            scale = [length*(.89+.11*ripple), size*(1.13+.09*ripple), 1]
            trail.show(f, origin, rot, scale, 25+5*move.beat(f-i))
        for i, fin in enumerate(fins):
            side = 2*i-1
            pos = add3(add3(origin, scale3(right, .57*size)), scale3(up, side*.5*size))
            angle = -90+side*(22+6*sin(.48*f))
            fin.show(f, pos, billboard(target, eye, angle), [.63*size, 1.4*size, 1], 26)
        bow.show(f, origin, billboard(target, eye, -90), [1.18*size, 1.13*size, 1], 30)
        lead = sub3(b, scale3(back, 1.2))
        width = size*(1+.12*beat)
        nose.show(f, lead, rot, [width, size, 1], 30)
        tip = sub3(lead, scale3(right, 1.38*width))
        point.show(f, tip, rot, [size*(.9+.35*beat), .48*size, 1], 28)
        age = f-move.HIT
        for i, wave in enumerate(waves):
            u = (age+8*i)%16/16
            if age < i*8:
                continue
            pos = add3(b, scale3(right, size*(.6+6*u)))
            radius = size*(1.1+1.22*u)
            wave.show(f, pos, rot, [radius*.27, radius, 1], 28*(1-u))
        for i, dust in enumerate(motes):
            u = (age+5*i)%13/13
            pos = add3(origin, scale3(right, length*u*.7))
            pos = add3(pos, scale3(up, size*(1.12+u)*cos(.51*f+2*i)))
            dust.show(f, pos, rot, [size*1.8, size*.74, 1], 27*(1-u))
        flash.show(f, add3(b, scale3(back, 2.1)), rot, 3.6+2*beat+9*blast, 13+15*blast)
        spark.show(f, add3(b, scale3(back, 2.3)), rot, [4+4*beat, 2, 1], 24)
    fx.save(texture, move.clip_table)


def build(move):
    stage(move)
    charge(move)
    flight(move)
