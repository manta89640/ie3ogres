"""Freeze Shot ice, Emperor Penguin No. 2 models and Ice Ground trails."""

from math import cos, pi, sin

import hissatsu_kit as kit
from abbey_road_art import ground_quad
from crown_head_art import save
from effects import nsbma
from hissatsu_kit import add3, billboard, ease_out, smooth, span
from kaen_ippitsu import Track
from kaen_ippitsu_art import billboard_quad
from miniature_heaven_art import stock_texture
from nitro import api, author
from nitro.author import euler

FREEZE = "effect3d/eff/eff10019001.pac/01.nsbmd"
PENGUINS = "effect3d/eff/eff10039010.pac"


def rink(m):
    folder = kit.DATA/FREEZE
    source = api.motion_json("effect3d/eff/eff10019001.pac/03.nsbca")["anims"][0]["joints"]
    material = nsbma.decode(folder.with_name("04.nsbma").read_bytes())
    anim = material["anims"][0]
    anim["frames"] = m.FRAMES
    # Freeze Shot's three floor panels expand from keys 17 to 30.
    keys = [min(30, 17+max(0, f-m.STOMP)//2) for f in range(m.FRAMES)]
    for mat in anim["materials"]:
        alpha = mat["alpha"]
        if mat["name"] in ("c_16_1", "c_17_1", "c_18_2"):
            values = [alpha["data"][key] if f >= m.STOMP else 0
                      for f, key in enumerate(keys)]
        else:
            values = [0]*m.FRAMES
        mat["alpha"] = dict(info=m.FRAMES, data=values)
    joints = [dict(t=[[0, 0, m.START_Z+18]]*m.FRAMES, r=None, s=[source[0]["s"][0]]*m.FRAMES)]
    for panel in source[1:4]:
        joints.append(dict(t=[panel["t"][k] for k in keys], r=None,
                           s=[panel["s"][k] for k in keys]))
    joints.extend(dict(t=None, r=None, s=[[0, 0, 0]]*m.FRAMES) for _ in source[4:])
    m.pack("effect3d/eff", "eff", 1, [
        ("00.efct", folder.with_name("00.efct").read_bytes()), ("01.nsbmd", folder.read_bytes()),
        ("02.ctb", m.clips("_ef")), ("03.nsbca", author.build_nsbca("out", m.FRAMES, joints)),
        ("04.nsbma", nsbma.encode(material)), ("05.bin", b""), ("06.bin", b"")])


def flock(m):
    first = m.CUTS[2][1]
    frames = m.FRAMES-first
    joints = [dict(t=None, r=None)]
    mesh = api.model_json(PENGUINS+"/01.nsbmd")["meshes"][0]["positions"]
    vertices = set(zip(mesh[::3], mesh[1::3], mesh[2::3]))
    birds = []
    for row in (1, 2):
        for side in (-1, 1):
            bird = Track(f"penguin{len(birds)+1}", m.FRAMES)
            birds.append(bird)
            start = first+3*(row-1)+side+1
            for f in range(start, m.FRAMES):
                dive = span(f, start, start+14)
                height = sin(pi*dive)*11
                turn = kit.pulse(f, 97+2*row, 17, 17)
                flare = kit.pulse(f, 123+3*row, 10, 14)
                wave = sin(.28*f+row)
                spread = 10*row+3+12*(1-dive)+2.8*flare-1.6*turn
                pos = add3(m.runner(f), [side*(spread+.8*wave), height,
                                           1-9*row-7*(1-dive)+1.1*wave])
                lift = kit.pulse(f, start+18, 5, 8)+kit.pulse(f, 127+3*row+side, 7, 11)
                angle = [80-36*sin(2*pi*dive)-10*lift, side*(16*(dive-1)+4*wave)+9*turn,
                         side*(7*wave+8*flare)-10*turn]
                rot = euler(angle)
                size = .88*smooth(dive*3)
                pos[1] += .16-size*min(kit.apply3(v, rot)[1] for v in vertices)
                bird.show(f, pos, rot, size)
            bird.finalize()
            joints.append(dict(t=bird.t[first:], r=bird.r[first:], s=bird.s[first:]))
    # The stock model carries a fifth penguin.
    joints.append(dict(t=None, r=None, s=[[0, 0, 0]]*frames))
    cuts = [(n, a-first, b-first) for n, a, b in m.CUTS[2:]]
    base = kit.DATA/PENGUINS
    m.pack("effect3d/eff", "eff", 2, [
        ("00.efct", (base/"00.efct").read_bytes()), ("01.nsbmd", (base/"01.nsbmd").read_bytes()),
        ("02.ctb", m.clips("_ef", cuts)), ("03.nsbca", author.build_nsbca("out_e10", frames, joints)),
        ("04.bin", b""), ("05.bin", b""), ("06.bin", b"")])
    return birds


def spray(m, birds):
    wake = stock_texture("wake", "effect3d/eff/eff10223001.pac/01.nsbmd", "ice_kiseki", "ice_kiseki")
    star = stock_texture("star", FREEZE, "w_100190_08", "100190_08")
    parts = []
    for i, source in enumerate([None]+birds):
        trail = Track(f"skate{i}", m.FRAMES, 26)
        parts.append((trail, wake, ground_quad(-1, 1, 1, -1)))
        for f in range(m.FLOP, m.FRAMES):
            pos = m.runner(f) if source is None else source.t[f]
            if source and (not source.vis[f] or pos[1]-m.ice_lift(f) > 4):
                continue
            length = 21+3*cos(.45*f+i)
            trail.show(f, [pos[0], m.ice_lift(f)+.34, pos[2]-length-2], kit.IDENTITY,
                       [3 if i else 6, 1, length], 26)
    for i in range(10):
        sparkle = Track(f"spray{i}", m.FRAMES, 30)
        parts.append((sparkle, star, billboard_quad(1, 1)))
        side = (-1)**i
        # The whistle holds the last frame of the stomp effect.
        for start, end in ((m.STOMP, m.CUTS[0][2]-1), (m.LAUNCH, m.LAUNCH+10)):
            origin = m.runner(start)
            first = start+i%3
            for f in range(first+1, end):
                u = span(f, first, end)
                arc = 4*u*(1-u)
                travel = ease_out(u, 2)
                pos = add3(origin, [side*(2+(6+i)*travel), 1.5+(2.5+i%3)*arc,
                                    2+(5+2*(i%4))*travel])
                sparkle.show(f, pos, billboard(pos, m.camera(f)[0], i*46+side*65*u),
                             (1.6+.35*(i%4))*arc, 30*arc*(1-u*u))
        for f in range(m.FLOP, m.FRAMES):
            age = (f+i*7)%13
            u = age/13
            if m.SLIP-1 <= f <= m.SLIP+6:
                pos = add3(m.opponent(f), [side*(3+8*u), 1+7*sin(pi*u), -3+i%4])
            else:
                anchor = m.runner(f-age)
                pos = add3(anchor, [side*(3+5*u+i%3), .6+3.6*sin(pi*u), 4-i%5])
            sparkle.show(f, pos, billboard(pos, m.camera(f)[0], i*46+age*3),
                         (2.8+i%4)*sin(pi*u), 30*sin(pi*u))
    return [wake, star], parts


def build(move):
    rink(move)
    birds = flock(move)
    save(move, 3, "spray", *spray(move, birds))
