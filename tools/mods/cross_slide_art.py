"""Retarget the boot afterimages and weave two low, crossing wakes from IE3 materials."""

from math import pi, sin

import hissatsu_kit as kit

from crown_head_art import burst_mesh, save, stock
from effects import nsbta
from hissatsu_kit import billboard, ease_out, pulse, smooth, span
from kaen_ippitsu import Track
from kaen_ippitsu_art import billboard_quad
from miniature_heaven_art import stock_texture
from nitro import api, author, effectmodel


def afterimages(m, side, slot, boot):
    base = "effect3d/eff/eff10201010.pac/"
    # Killer Slide's effect model has a diagonal sole and a baked ankle offset.
    toe = kit.unit([.69, .72, .08])
    width = kit.unit(kit.cross([.07, .03, -1], toe))
    bind = kit.basis(width, kit.cross(toe, width), toe)
    pivot = [-1.7, 1.4, 1.45]
    first = m.DROP[side]
    tracks = [dict(t=None, r=None)]
    for i in range(2):
        out = dict(t=[], r=[], s=[])
        sign = 2*i-1
        for f, (ankle, foot) in enumerate(boot):
            sweep = (.5-.5*sin((f-first)*pi/3+pi*i))
            fade = smooth(span(f, first, first+2))*(1-smooth(span(f, m.DEFLECT-7, m.DEFLECT-1)))
            scale = fade*(.54+.38*sweep)
            rot = author.mul3(kit.transpose(bind), foot)
            origin = kit.sub3(ankle, kit.apply3(kit.scale3(pivot, scale), rot))
            spread = kit.apply3([sign*(1+3.4*sweep), 0, -.65-1.7*sweep], m.heading(side))
            pos = kit.add3(origin, spread)
            out["t"].append(pos)
            out["r"].append(rot)
            out["s"].append([scale]*3)
        tracks.append(out)
    cuts = [m.CUTS[i] for i in m.EFFECTS[slot]]
    m.pack("effect3d/eff", "eff", slot, [
        ("00.efct", api.read(base+"00.efct")), ("01.nsbmd", api.read(base+"01.nsbmd")),
        ("02.ctb", m.clips("_ef", cuts)),
        ("03.nsbca", author.build_nsbca("afterimages", m.FRAMES, tracks)),
        ("04.bin", b""), ("05.bin", b""), ("06.bin", b"")])


def dust(m):
    smoke = stock_texture("turf", "effect3d/eff/eff10201001.pac/01.nsbmd", "smoke01", "smoke01_pl")
    sand = stock(10217001, "harvest_13")
    parts = []
    for side, start in m.DROP.items():
        for i in range(7):
            puff = Track(f"dust{len(parts)}", m.FRAMES, 30)
            parts.append((puff, smoke if i%3 else sand, billboard_quad(1, 1)))
            for f in range(start+2*i, m.FRAMES):
                age = (f-start-2*i)%14
                u = age/14
                d = m.travel(f-age, side)-8
                drift = (-1)**i*(1.2+5*u)
                pos = m.lane(side, d, 1.8+6*u, drift)
                rot = billboard(pos, m.camera(f)[0], i*71+age*side*3)
                fade = (1-u*u)*(20-8*smooth(span(f, m.STEAL+1, m.STEAL+23)))
                puff.show(f, pos, rot, (3.2+6*ease_out(u))*(1+.17*sin(i*7)), fade)
    return [smoke, sand], parts


def slash():
    return [[((sign*x, .04, z), (v, 1-x), (1, 1, 1))
             for x, z, v in [(0, 0, 0), (1, 0, 0), (1, -1, 1), (0, -1, 1)]]
            for sign in (1,-1)]


def panels(m):
    base = "effect3d/eff/eff10426010.pac/"
    streaks = stock_texture("stream", base+"01.nsbmd", "a_ryuhai_01", "a_ryuhai_01_pl")
    ink = effectmodel.texture("ink", 8, 8, [0]*64, [31]*64, [(0, 0, 0)])
    corners = [(0, -1), (1, -1), (1, 1), (0, 1)]
    back = []
    for side in (-1, 1):
        panel = []
        for x, y in corners:
            u, v = (x, -y) if side < 0 else (.65*x-.76*y, -.76*x-.65*y)
            panel.append(((side*x, y, 0), (1.35*u, 1.35*v), (1, 1, 1)))
        back.append(panel)
    seam = [(((2*x-1)*.0065, y, 0), (.5, .5), (1, 1, 1)) for x, y in corners]
    parts = [dict(name="a_ryuhai_01", texture="stream", polygons=back, repeat=(True, True), polyId=10),
             dict(name="divider", texture="ink", polygons=[seam], polyId=11)]
    joints = [dict(t=None, r=None)]
    for depth in (95, 12):
        track = dict(t=[], r=[], s=[])
        for f in m.PANELS:
            eye, target = m.camera(f)
            pos = kit.add3(eye, kit.scale3(kit.unit(kit.sub3(target, eye)), depth))
            track["t"].append(pos)
            track["r"].append(billboard(pos, eye, 17))
            track["s"].append([depth*.76]*3)
        joints.append(track)
    frames = len(m.PANELS)
    scroll = nsbta.decode(api.read(base+"05.nsbta"))
    anim = scroll["anims"][0]
    anim["frames"] = frames
    mat = anim["materials"][0]
    for key in ("scaleS", "scaleT", "rotation", "transS", "transT"):
        mat[key]["last"] = frames
    # Jet Stream travels three texture lengths in fourteen quarter-speed keys.
    mat["transT"].update(flags=0, data=[round(4096*3*f/28) for f in range(frames)])
    clips = [(n, a-m.PANELS.start, b-m.PANELS.start) for n, a, b in m.CUTS if a in m.PANELS]
    m.pack("effect3d/eff", "eff", 4, [
        ("00.efct", api.read(base+"00.efct")), ("01.nsbmd", effectmodel.build("panels", parts, [streaks, ink])),
        ("02.ctb", m.clips("_ef", clips)), ("03.nsbca", author.build_nsbca("panels", frames, joints)),
        ("04.bin", b""), ("05.nsbta", nsbta.encode(scroll)), ("06.bin", b"")])


def crossing(m):
    gold = stock(10217001, "harvest_08")
    hit = stock(10056001, "100560_5")
    textures, parts = dust(m)
    for side, contact in [(m.PARTNER, m.DEFLECT), (m.HERO, m.STEAL)]:
        trail = Track(f"cut{len(parts)}", m.FRAMES, 30)
        flash = Track(f"hit{len(parts)}", m.FRAMES, 30)
        parts.extend([(trail, gold, slash()), (flash, hit, burst_mesh())])
        for f in m.CROSSING:
            d = m.travel(f, side)
            width = 4.4+.42*sin(2*f)+1.3*pulse(f, contact, 3, 8)
            fade = 1-smooth(span(f, m.STEAL+9, m.STEAL+16))
            trail.show(f, m.lane(side, d, .3), m.heading(side), [width, 1, d+66], 29*fade)
            u = span(f, contact-1, contact+5)
            if 0 < u < 1:
                pos = m.lane(side, 0, 4+7*u)
                flash.show(f, pos, billboard(pos, m.camera(f)[0], side*(19+u*32)),
                           (5 if side == m.PARTNER else 8)+10*ease_out(u), 30*pulse(f, contact+1, 2, 4))
    save(m, 3, "cross", textures+[gold, hit], parts)


def build(move, boots):
    afterimages(move, move.HERO, 1, boots[move.HERO])
    afterimages(move, move.PARTNER, 2, boots[move.PARTNER])
    panels(move)
    crossing(move)
