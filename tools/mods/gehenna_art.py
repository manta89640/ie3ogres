"""Articulated fire hand, venting smoke, firestorm and scorched pitch."""

import random
import struct
from functools import cache
from math import atan2, cos, sin, pi, tau, hypot

import gehenna as move
import hissatsu_kit as kit
import seven_seed_burn_art as fire
import ultima_hand_art as light
from effects import nsbma, nsbta
from hissatsu_kit import (DATA, IDENTITY, add3, apply3, clamp01, ease_out, lerp, pulse,
                          scale3, smooth, span, sub3)
from keeper_lightning import bolt_scroll_tracks, lightning_texture, wrist_bolts, wrist_mesh
from kaen_ippitsu import Track, EFCT_HEADER
from kaen_ippitsu_art import billboard_quad, ground_quad
from miniature_heaven_art import stock_texture
from nitro import author, effectmodel, model, motion, nsbca
from nitro.author import euler
from gehenna import (BREAK, FAIL, FLOOR, FRACTURE, FRAMES, GRIP, HIT, IGNITE, LAND, REBOUND,
                     SPLIT, camera, hand, ramp)

WHITE = (1, 1, 1)
STEAM = [(65, 26, 66), (103, 65, 94), (143, 111, 134), (184, 158, 170),
         (222, 205, 199), (244, 224, 210), (255, 241, 226), (255, 251, 245)]
COAL = [(16, 9, 25), (32, 22, 44), (53, 36, 63), (83, 61, 88), (107, 85, 108), (149, 122, 137), (207, 178, 178), (255, 225, 202)]
HOT = [(56, 5, 88), (120, 8, 166), (184, 12, 111), (238, 20, 41), (255, 68, 24), (255, 135, 28), (255, 207, 71), (255, 255, 210)]
FLASH = [(123, 17, 188), (217, 9, 104), (255, 36, 17), (255, 92, 24), (255, 164, 47), (255, 231, 106), (255, 249, 182), (255, 255, 248)]


def palette(colors):
    return struct.pack(f"<{len(colors)}H", *(sum(round(v*31/255) << (5*i) for i, v in enumerate(rgb)) for rgb in colors))


def stock(name, code, image):
    return stock_texture(name, f"effect3d/eff/eff{code}.pac/01.nsbmd", image, image)


@cache
def texture(name):
    if name == "bolt":
        return lightning_texture(name, FLASH)
    if name == "palm":
        data = hand_model()["tex0"]
        return dict(name=name, width=128, height=128, format=1, texels=data["texData"], palette=data["palData"])
    if name == "earth":
        tex = stock(name, 10351001, "ikaritett_12")
        colors = []
        for word, in struct.iter_unpack("<H", tex["palette"]):
            heat = (word & 31)/31
            y = ((word & 31) + (word>>5 & 31)*2 + (word>>10 & 31))/124
            colors.append((int(123*y+52*heat), int(76*y+6), int(56*y+18)))
        def sample(x, y):
            t = tex["texels"][min(31, y)*32+min(31, x)]
            return [*colors[t&31], t>>5]
        data = bytearray()
        for y in range(128):
            for x in range(128):
                u, v = x/4, y/4
                i, j = int(u), int(v)
                a = kit.lerp3(sample(i, j), sample(i+1, j), smooth(u-i))
                b = kit.lerp3(sample(i, j+1), sample(i+1, j+1), smooth(u-i))
                r, g, b, alpha = kit.lerp3(a, b, smooth(v-j))
                stroke = 3*sin(.62*x+.53*y+sin(.73*y)) + 3*cos(y-.4*x)
                index = min(range(32), key=lambda k: sum((v+stroke-c)**2 for v, c in zip((r, g, b), colors[k])))
                data.append(index | (round(alpha)<<5))
        return dict(tex, width=128, height=128, texels=bytes(data), palette=palette(colors))
    if name in ("red", "violet"):
        tex = stock(name, 10427001, "grandf_10" if name == "red" else "grandf_07")
        colors = HOT if name == "red" else fire.FIRE_PURPLE
        texels = tex["texels"]
        def flame(x, y):
            v = (y+1)/2
            u = ((x+1)/2+.021*sin(8*v+6*x))%1
            sx, sy = u*tex["width"], (1-v)*tex["height"]
            def channel(i, j):
                value = texels[min(int(sy)+j, 31)*tex["width"] + (int(sx)+i)%tex["width"]]
                return (value&7)/7, (value>>3)/31
            a = kit.lerp3(channel(0, 0), channel(1, 0), sx%1)
            b = kit.lerp3(channel(0, 1), channel(1, 1), sx%1)
            temp, alpha = kit.lerp3(a, b, sy%1)
            base = smooth((v+.048*sin(11*x)+.04*cos(19*x))/.25)
            return temp, alpha*base
        return effectmodel.texture(name, 128, 64, *fire.paint((128, 64), flame, samples=1), colors)
    if name == "smudge":
        return stock(name, 10351001, "ikaritett_15")
    if name == "sparks":
        tex = stock_texture(name, "effect3d/eff/eff10441001.pac/01.nsbmd", "b_brade_11", "f_b_03")
        return dict(tex, palette=palette(FLASH))
    size, shader, shades = {
        "stream": ((128, 64), fire_stream, HOT),
        "vapor": ((64, 64), vapor, STEAM),
        "cloud": ((32, 32), fire.smoke_wisp, COAL),
        "glow": ((32, 32), fire.core_flash, FLASH),
        "halo": ((64, 64), light.shock_ring, FLASH),
        "smash": ((128, 64), contact_flash, FLASH),
        "star": ((16, 16), light.spark_star, FLASH),
        "conduit": ((64, 64), wrist_flame, HOT),
        "lash": ((32, 64), fire.seed_flame(43), HOT),
        "arc": ((64, 64), light.swirl_arc, HOT),
        "ember": ((16, 16), fire.spark, FLASH),
        "scars": ((128, 128), scars, FLASH),
    }[name]
    return effectmodel.texture(name, *size, *fire.paint(size, shader, samples=2), shades)


def clips(slot):
    keys, ranges = move.clip_frames(move.EFFECTS[slot])
    return keys, kit.clip_table([(n+"_ef", a, b) for n, a, b in ranges], .5)


def write(slot, mesh, joints, alpha, uv=None):
    name = f"eff{move.ACT*100+slot}"
    keys, table = clips(slot)
    n = len(keys)
    def fixed(value):
        return dict(info=0x2000|n, const=value)

    materials = [dict(name=m, diffuse=fixed(32767), ambient=fixed(32767), specular=fixed(0),
                      emission=fixed(0), alpha=dict(info=n, data=values)) for m, values in alpha.items()]
    mat = nsbma.encode(dict(format="nsbma", version=1, anims=[dict(name=name, frames=n, flag=1, materials=materials)]))
    scroll = ("05.bin", b"")
    if uv or slot == 2:
        tracks = bolt_scroll_tracks([f/30 for f in keys], GRIP/30) if slot == 2 else []
        scale = dict(last=n, flags=48, const=4096)
        for m, speed in (uv or {}).items():
            tracks.append(dict(name=m, scaleS=scale, scaleT=scale, rotation=dict(last=n, flags=32, const=0x10000000),
                               transS=dict(last=n, flags=0, data=[round(f*speed*4096) for f in keys]),
                               transT=dict(last=n, flags=48, const=0)))
        doc = dict(name=name, frames=n, flag=1, mode=3, materials=tracks)
        scroll = ("05.nsbta", nsbta.encode(dict(format="nsbta", version=1, anims=[doc])))
    anim = nsbca.parse(author.build_nsbca(name, n, joints))
    for node in anim["anims"][0]["nodes"]:
        for ch in ("t", "s"):
            for axis in node.get(ch, []):
                if "values" in axis:
                    values = axis["values"] if ch == "t" else [v for pair in axis["values"] for v in pair]
                    axis["fx16"] = all(-32768 <= v < 32768 for v in values)
    move.pack("effect3d/eff", "eff", slot, [("00.efct", EFCT_HEADER), ("01.nsbmd", mesh), ("02.ctb", table),
        ("03.nsbca", nsbca.build(anim)), ("04.nsbma", mat), scroll, ("06.bin", b"")])


class Effect:
    def __init__(self, slot):
        self.slot = slot
        self.keys = clips(slot)[0]
        self.tracks, self.parts = [], []

    def part(self, name, tex, mesh=None, scroll=0, poly_id=None, *, solid=False):
        index = {2:10, 3:28, 4:44}[self.slot]+len(self.parts)
        if tex == "burst":
            tex, mesh = "glow", rays()
        mesh = mesh or billboard_quad(1, 1)
        shape = [[(scale3(v, 1/32), uv, c) for v, uv, c in poly] for poly in mesh]
        alpha = 31 if solid else 30
        self.parts.append(dict(name=name, texture=tex, polygons=shape, polyId=poly_id or index,
                               repeat=(bool(scroll), tex == "bolt"), quadStrips=True, alpha=alpha, depthUpdate=solid))
        tr = Track(name, FRAMES, alpha, scroll_u=scroll)
        self.tracks.append(tr)
        return tr

    def save(self):
        keys = self.keys
        textures = [texture(t) for t in sorted({p["texture"] for p in self.parts})]
        mesh = effectmodel.build(f"eff{move.ACT*100+self.slot}", self.parts, textures)
        joints = [dict(t=[move.GOAL]*len(keys), r=None, s=[[32]*3]*len(keys))]
        for tr in self.tracks:
            tr.finalize()
            joints.append(dict(t=[scale3(tr.t[f], 1/32) for f in keys], r=[tr.r[f] for f in keys],
                               s=[tr.s[f] for f in keys]))
        write(self.slot, mesh, joints, {tr.name:[tr.a[f] for f in keys] for tr in self.tracks},
              {tr.name:tr.scroll_u for tr in self.tracks if tr.scroll_u})


def hand_shading(doc):
    base = doc["tex0"]["texData"]
    tex = doc["tex0"]["textures"][0]
    tex.update(param=(4<<20)|(4<<23)|(1<<26), extra=(1<<31)|(128<<11)|128)
    colors = [(47, 5, 85), (85, 9, 133), (151, 6, 162), (199, 13, 103), (241, 25, 49),
              (255, 65, 25), (255, 135, 28), (255, 204, 68), (255, 251, 187)]
    ramp_colors = []
    for i in range(32):
        u = i/31*7.99
        ramp_colors.append(kit.lerp3(colors[int(u)], colors[int(u)+1], u%1))
    data = bytearray()
    for y in range(128):
        for x in range(128):
            u, v = (x-1.5)/4, (y-1.5)/4
            tx, ty = max(0, min(30, int(u))), max(0, min(30, int(v)))
            def tone(i, j):
                return base[(ty+j)*32+tx+i] & 7
            a = lerp(tone(0, 0), tone(1, 0), smooth(u-tx))
            b = lerp(tone(0, 1), tone(1, 1), smooth(u-tx))
            lightness = lerp(a, b, smooth(v-ty))
            brush = .22*sin(.55*u+sin(.65*v))+.16*sin(.83*v+.3*u)
            index = round(31*clamp01((lightness+brush)/6.65))
            data.append(index | (round(7*smooth((u-2)/9))<<5))
    doc["tex0"].update(texData=bytes(data), palData=palette(ramp_colors))
    mesh = doc["models"][0]
    for shape in mesh["shapes"]:
        dl = bytearray(shape["dl"])
        pos = 0
        while pos < len(dl):
            ops = dl[pos:pos+4]
            pos += 4
            for op in ops:
                if op == 0x22:
                    u, v = struct.unpack_from("<hh", dl, pos)
                    struct.pack_into("<hh", dl, pos, 4*u, 4*v)
                pos += 4*model.GX_ARGS[op]
        shape["dl"] = bytes(dl)


def grip_pose():
    justice = DATA/"effect3d/eff/eff10344011.pac/03.nsbca"
    return motion.decode(justice.read_bytes())["anims"][0]["joints"][1:13]


HAND = "effect3d/eff/eff10369011.pac/01.nsbmd"


@cache
def hand_model():
    doc = model.decode((DATA/HAND).read_bytes())
    hand_shading(doc)
    return doc


def fist():
    doc = hand_model()
    mesh = doc["models"][0]
    mesh["name"] = f"eff{move.ACT*100+1}"
    closed = grip_pose()
    rec = bytearray(mesh["materials"][0]["record"])
    struct.pack_into("<HH", rec, 32, 128, 128)
    flags, = struct.unpack_from("<I", rec, 12)
    struct.pack_into("<I", rec, 12, (flags & ~(63<<24)) | (9<<24) | (1<<11))
    mesh["materials"][0]["record"] = bytes(rec)
    keys = clips(1)[0]
    joints = [dict(t=[node["t"]]*len(keys), r=[node["r"]]*len(keys), s=[node["s"]]*len(keys))
              for node in kit.node_list(HAND)]
    for i, f in enumerate(keys):
        p, r, s = hand(f)
        joints[1]["t"][i] = sub3(add3(p, move.GOAL), apply3(scale3([0, 11, 3.6], s), r))
        joints[1]["r"][i] = r
        joints[1]["s"][i] = [s]*3
        t = move.time(f)
        flare = pulse(t, 46, 6, 12)
        # Seigi no Tekken closes on keys 20–24 at 0.3 speed. Gehenna plays at 0.5.
        source = max(20, min(24, 24+(t-GRIP)*.6))
        key = int(source)
        close = ramp(t, GRIP-10, GRIP-6)

        def bend(index, angles, opening):
            rotations = closed[index]["r"]
            start = kit.blend_rotation(euler(angles), rotations[24], opening)
            grip = kit.blend_rotation(rotations[key], rotations[key+1], source-key)
            joints[index]["r"][i] = kit.blend_rotation(start, grip, close)

        thumb = .57*(1-ramp(t, 37, 44))
        bend(2, [35, 14, -52], thumb)
        bend(3, [-13, 0, 1], thumb)
        for j, spread in enumerate([-27, -3, 21, 41]):
            bend(4+2*j, [-5-6*flare, 0, spread], .68*(1-ramp(t, 37+j, 41+j)))
            bend(5+2*j, [-10, 0, 0], .64*(1-ramp(t, 38+j, 42+j)))
    write(1, model.build(doc), joints, {"godhand":[31 if f < FRACTURE else 0 for f in keys]})


def coal():
    doc = model.decode((DATA/move.BALL).read_bytes())
    doc["models"][0]["name"] = f"eff{move.ACT*100+5}"
    doc["tex0"]["palData"] = palette([(5+i*i//4, 3+i*i//5, 10+i*i//5) for i in range(16)])
    keys = clips(5)[0]
    joints = [dict(t=[n["t"]]*len(keys), r=[n["r"]]*len(keys)) for n in kit.node_list(move.BALL)]
    joints[2]["t"] = [add3(move.ball(LAND), move.GOAL)]*len(keys)
    joints[2]["r"] = [euler([32+8*sin(f*.62)*(1-ramp(f, SPLIT, SPLIT+16)), 39, 21]) for f in keys]
    write(5, model.build(doc), joints, {"ball01_00":[31]*len(keys)})


def face(track, f, p, w, h, alpha=30, spin=0):
    track.show(f, p, kit.billboard(p, camera(f)[0], spin), [w, h, 1], alpha)


def burst(track, f, p, beat, start, end, length):
    u = span(f, beat, beat+length)
    if 0 < u < 1:
        size = lerp(start, end, ease_out(u, 1.7))
        face(track, f, p, size, size, 30*(1-u*u), f*3)


def vapor(u, v):
    heat, alpha = fire.smoke_wisp(u, v)
    return .27+heat+.08*sin(7*u+3*v), smooth(alpha*1.45)


def rays():
    def point(i, outer):
        angle = i*pi/17
        radius = .11 if not outer else (.83+.17*cos(5*angle) if i%2 else .19)
        uv = (.5, .5) if not outer else (.5, .01)
        return ((radius*cos(angle), radius*sin(angle), 0), uv, WHITE)
    hub = ((0, 0, 0), (.5, .5), WHITE)
    core = [[hub, point(i, False), point(i+1, False)] for i in range(34)]
    return core + [[point(i, False), point(i, True), point(i+1, True), point(i+1, False)] for i in range(34)]


def vents(effect):
    for side, origin in enumerate(((-9, .55, 8), (7, .6, 10))):
        sign = 2*side-1
        for j in range(4):
            cloud = effect.part(f"vapor{side}{j}", "vapor")
            for born in range(GRIP+1+side*2+4*j, 109, 16):
                p, rot, scale = hand(born)
                source = add3(p, apply3(scale3(origin, scale), rot))
                phase = born*2.7
                for f in range(born, born+16):
                    t = (f-born)/16
                    outward = ease_out(t, 3.3)*(12+4*sin(phase))
                    drift = 5*t*sin(6*t+phase)
                    q = add3(source, [sign*(outward+drift), 6*t+20*t*t+4*t*cos(phase), 4*t])
                    radius = 2.7+8*t+2.5*t*sin(phase+4*t)
                    opacity = (1-t*t)*ramp(f, born-1, born+1)
                    face(cloud, f, q, radius*1.2, radius, 28*opacity, 22*sin(phase)+sign*77*t)


def wrist_flame(x, y):
    h = .5 + .5*y
    curve = x + .055*sin(11*h + 3*x)*sin(pi*h)
    edge = abs(curve)
    filament = .5 + .5*cos(23*curve + 3*sin(5*h + 6*curve))
    heat = .22 + .66*(1-edge)**2 + .19*filament + .16*abs(y)
    alpha = smooth((1-edge)/.65) * (.73 + .27*filament)
    return heat, alpha * smooth(h/.1) * smooth((1-h)/.22)


def summon(palms):
    effect = Effect(2)
    glow = effect.part("glow", "glow")
    ring = effect.part("summon", "halo")
    coil = effect.part("twist", "arc")
    glint = effect.part("glint", "burst")
    for f in effect.keys:
        center, _, size = hand(f)
        if 35 <= f < 42:
            thrust = ramp(f, 35, 41)
            face(glow, f, palms[f], 6*thrust, 7*thrust, 25)
        if 39 <= f < IGNITE:
            pulse_size = 61+5*sin(f*.46)+37*pulse(f, 44, 2, 7)
            face(glow, f, add3(center, [0, 2, -10]), pulse_size, pulse_size, 28)
            burst(ring, f, center, 40, 4, 82, 14)
            burst(ring, f, center, GRIP-1, 7, 67, 10)
            accent = pulse(f, GRIP, 1, 4)+pulse(f, 43, 2, 4)
            face(glint, f, add3(center, [0, 3, 26]), 57*accent, 49*accent, 30*accent, -8*f)
            if f < 75:
                w = 24*size
                face(coil, f, center, w, w, 23*pulse(f, 44, 6, 14), 9*f)
    for j in range(2):
        flares = effect.part(f"spiral{j}", "sparks", crown(24, 50, 3), .04 if j else -.05)
        for f in range(41, 112):
            p = hand(f)[0]
            u = ((f+j*11)%24)/24
            flares.show(f, add3(p, [0, -28+32*u, 0]), kit.yaw(8*f), [1+.3*u, 1, 1+.3*u], 27*sin(pi*u))
    for j in range(3):
        track = effect.part(f"stream{j}", "lash")
        for f in range(move.SWING+2+j, HIT):
            a = hand(max(move.SWING, f-5-j))[0]
            b = hand(min(f, HIT))[0]
            offset = [6, 7*(j-1), 7*(j-1)]
            mid = add3(scale3(add3(a, b), .5), offset)
            track.show(f, mid, kit.ribbon(a, b, camera(f)[0]), [4.7, .7*hypot(*sub3(b, a)), 1],
                       26*ramp(f, move.SWING+2, HIT-1))
    vents(effect)
    wrist = effect.part("wrist", "conduit", wrist_mesh())
    cuff = effect.part("cuff", "glow")
    bolts = [effect.part(f"bolt{i}", "bolt", wrist_bolts(i)) for i in range(2)]
    for f in range(38, HIT+1):
        p, rot, size = hand(f)
        root = add3(p, apply3(scale3([0, -6, -3.6], size), rot))
        length = hypot(*sub3(root, palms[f]))
        power = ramp(f, 38, move.OPEN) * (1-ramp(f, move.SWING+3, HIT))
        if length > .1 and power > 0:
            width = size * (.87 + .13*power)
            rotation = kit.ribbon(palms[f], root, camera(f)[0])
            wrist.show(f, palms[f], rotation, [width, length, width], 14*power)
            for bolt in bolts:
                bolt.show(f, palms[f], rotation, [width, length, width], 30*power)
            face(cuff, f, palms[f], 14*size, 16*size, 29*power)
    disintegrate(effect)
    effect.save()


def crown(radius, height, turns, lean=0):
    def point(j, top):
        angle = tau*j/20
        r = radius*(1+.38*top)
        return ((r*cos(angle), top*height, r*sin(angle)-lean*top), (j/20*turns, 1-top), WHITE)
    return [[point(j, 0), point(j, 1), point(j+1, 1), point(j+1, 0)] for j in range(20)]


def closed_fist():
    raw = kit.api.model_json(HAND)
    mesh = raw["meshes"][0]
    pose = grip_pose()

    def joint_point(point, node):
        while node > 1:
            point = add3(apply3(point, pose[node]["r"][24]), raw["nodes"][node]["t"])
            node = raw["parents"][node]
        return point

    def vertex(i):
        p = mesh["positions"][3*i:3*i+3]
        binding = raw["bindings"][mesh["bind"][i]]
        if "node" in binding:
            q = joint_point(p, binding["node"])
        else:
            q = [0, 0, 0]
            for node, weight in binding["mix"]:
                inv = raw["invBind"][str(node)]
                local = add3(apply3(p, inv[:9]), inv[9:])
                q = add3(q, scale3(joint_point(local, node), weight))
        return sub3(q, [0, 11, 3.6]), mesh["uvs"][2*i:2*i+2], WHITE

    return [[vertex(i+j) for j in range(3)] for i in range(0, len(mesh["bind"]), 3)]


def disintegrate(effect):
    groups = [[] for _ in range(9)]
    for tri in closed_fist():
        x, y, z = [sum(axis)/3 for axis in zip(*(v[0] for v in tri))]
        groups[int(9*(atan2(y, x)/tau % 1))].append(tri)
    for i, faces in enumerate(groups):
        pivot = [sum(axis)/len(axis) for axis in zip(*(v[0] for tri in faces for v in tri))]
        local = [[(sub3(p, pivot), uv, c) for p, uv, c in tri] for tri in faces]
        shard = effect.part(f"shard{i}", "palm", local, poly_id=i+1)
        start = FRACTURE + round((13-pivot[0])*.73)
        finish = min(start+14, move.SURGE-1)
        for f in range(FRACTURE, finish):
            center, rot, size = hand(f)
            u = span(f, start, finish)
            offset = apply3(scale3(pivot, size), rot)
            spiral = kit.yaw(300*u*u)
            v = add3(offset, [12*u*cos(i*2.4), (17+i)*u*u, 12*u*sin(i*2.4)])
            p = add3(center, apply3(v, spiral))
            shard.show(f, p, move.mul3(rot, spiral), size*(1-u**1.25), 31*(1-u**3))


def fire_stream(u, v):
    a = pi*u+2.2*v+.19*sin(9*v+pi*u)
    stroke = .5+.5*sin(3*a+1.8*sin(a+8*v)+.41*sin(12*a+13*v))
    heat = .57-.23*v+.42*stroke+.13*sin(2*a-3*v)
    return heat, smooth((.67+.42*stroke-v)/.44)


def funnel():
    def point(i, j):
        u, v = i/16, j/7
        a = tau*(u-.97*v)
        r = (3.1+16*v**1.13)*(1+.15*sin(3*a+v*6))
        return ((r*cos(a), 43*v, r*sin(a)), (u*2, 1-v), WHITE)
    return [[point(i, j), point(i, j+1), point(i+1, j+1), point(i+1, j)]
            for j in range(7) for i in range(16)]


def helix(phase, width, radius, pitch):
    def point(j, side):
        v = j/36
        a = phase-tau*v*pitch
        r = 3.9+radius*v**1.12
        y = 42*v+side*width*(.3+v)*sin(pi*v)**.55
        return ((r*cos(a), y, r*sin(a)), (v*3, .5-side*.5), WHITE)
    return [[point(j, -1), point(j, 1), point(j+1, 1), point(j+1, -1)] for j in range(36)]


def slash(radius, width, length):
    def point(i, edge):
        u = i/24
        r = radius+edge*width*(1-u)**.8
        a = -length*u
        return ((2, r*cos(a), 1.15*r*sin(a)), (u, .5-.5*edge), WHITE)
    return [[point(i, -1), point(i, 1), point(i+1, 1), point(i+1, -1)] for i in range(24)]


def hammer_trail(effect):
    for j, (radius, width, length) in enumerate([(53, 14, 1.24), (39, 4, .85), (69, 4, 1.03)]):
        trail = effect.part(f"sweep{j}", "stream" if j else "red", slash(radius, width, length), poly_id=44+j)
        for f in range(move.SWING+3, HIT):
            center = hand(f)[0]
            angle = atan2(center[2]+27, center[1]-32.65)
            offset = [center[0], center[1]-53*cos(angle), center[2]-53*sin(angle)]
            power = ramp(f, move.SWING+4, HIT-1)
            trail.show(f, offset, euler([angle*180/pi, 0, 0]), 1, 29*power)


def fire_jets():
    strips = []
    for j in range(9):
        def point(k, side):
            u = k/6
            a = tau*j/9-1.8*u+side*(.26-.25*u)
            r = 3+(14+5*sin(j*4))*u
            y = (14+6*cos(j*5))*u**1.6
            return ((r*cos(a), y, r*sin(a)), (.5+.5*side, 1-u), WHITE)
        strips.extend([[point(k, -1), point(k, 1), point(k+1, 1), point(k+1, -1)] for k in range(6)])
    return strips


def inferno():
    effect = Effect(3)
    mouth = effect.part("crest", "violet", crown(13, 23, 4), -.071)
    flame = effect.part("column", "stream", funnel(), -.036)
    bands = [effect.part(f"band{i}", tex, helix(i*2.2, w, r, pitch), -.067)
             for i, (tex, w, r, pitch) in enumerate([("red", 8, 19, 1.63), ("red", 6, 20, 1.62),
                                                      ("violet", 5, 24, 1.59), ("stream", 1.4, 23, 1.72)])]
    swirl = effect.part("maelstrom", "arc", ground_quad(1, 1, .91))
    ring = effect.part("ignite", "halo")
    glow = effect.part("heart", "glow")
    sparks = effect.part("spindrift", "sparks", crown(12, 42, 5), -.09)
    jets = effect.part("jets", "red", fire_jets(), -.049, poly_id=47)
    for f in effect.keys:
        t = move.time(f)
        fade = 1-ramp(f, BREAK, BREAK+7) if f >= FAIL else 1-ramp(t, SPLIT+3, SPLIT+22)
        burn = ramp(t, IGNITE+4, HIT+17)*fade
        if not burn:
            continue
        center = hand(f)[0]
        burst(ring, f, center, IGNITE+5, 6, 24, 5)
        q = add3(center, [0, -14, 0]) if t < HIT else add3(move.ball(f), [0, 2.2, 0])
        foot = kit.lerp3(q, FLOOR, ramp(t, LAND-1, LAND+2))
        flare = max(pulse(t, beat, 3, 8) for beat in (HIT+24, move.SURGE, LAND-11, LAND+3, LAND+17, SPLIT))
        spin = 32*t+16*sin(.5*t)
        swell = ramp(t, HIT+7, HIT+21)
        width = (1.08+swell*(.98+.18*sin(t*.95)+.55*flare))*(.62+.38*fade)
        h = (1.28+.11*cos(.76*t)+.43*flare)*fade*(.67+.33*burn)
        fuel = ramp(t, HIT+13, HIT+21)*fade
        if fuel:
            spray = 1+.5*flare+.15*sin(.78*t)
            jets.show(f, foot, kit.yaw(-20*t), [spray*1.5, spray, spray*1.5], 29*fuel)
        turn = kit.yaw(spin)
        scale = [width, h, width]
        mouth.show(f, add3(foot, [0, 25*h, 0]), turn, scale, 30*burn)
        core = ramp(t, HIT+9, HIT+17)*fade
        if core:
            flame.show(f, foot, turn, scale, 18*core)
        for i, band in enumerate(bands):
            band.show(f, foot, kit.yaw(spin+(i-1)*t*4), [width, h*(1+.14*sin(t*.61+i)), width], 30*burn)
        sparks.show(f, foot, turn, scale, 29*burn)
        face(glow, f, add3(foot, [0, 19*h, -6]), 32*width, 44*h, 16*burn)
        if t >= LAND-1:
            size = 19+24*ease_out(span(t, LAND-1, LAND+8))+7*flare
            swirl.show(f, FLOOR, turn, [size, 1, size], 29*fade)
    impact(effect)
    hammer_trail(effect)
    effect.save()


def scars(u, v):
    r = hypot(u, v)
    heat = 0
    for i in range(9):
        angle = i*2.4
        x = u*cos(angle)+v*sin(angle)
        if x < .07 or r > 1:
            continue
        y = v*cos(angle)-u*sin(angle)
        d = abs(y - .043*sin(x*20+i) - .022*sin(x*38+i*3) - .009*sin(x*83+i))
        tip = .69+.19*sin(7*i)
        thickness = .03*(1-r)+.006
        fade = 1-smooth((x-tip)/.18)
        heat = max(heat, clamp01(1-d/thickness)*fade)
        if x > .28 and i%2:
            fork = abs(y-(x-.28)*.65-.017*sin(44*x+i))
            heat = max(heat, .73*clamp01(1-fork/(thickness*.82))*fade)
    return .12+.78*heat, heat*clamp01((1-r)*4)


def bowl(glowing):
    count = 28
    rings = [(0, .42, .26), (.104, .5, .32), (.128, 1, 1.2), (.16, .82, .65),
             (.28, .7, .76), (.48, .85, 1), (.66, 1.32, 1.45), (.73, 1.71, 1.95),
             (.8, 1.3, 1.03), (.96, .24, .68), (1.05, 0, .45)]
    def point(i, k):
        theta = tau*i/count
        x, z = cos(theta), sin(theta)
        r, y, lit = rings[k]
        ripple = sin(theta*7)+.6*sin(theta*13)+.35*sin(17*theta)
        rad = r*(1+.054*ripple)
        y += .32*ripple*smooth(y/1.4)
        if glowing:
            uv = (.5+.5*x*r, .5+.5*z*r)
            y += .085
            color = WHITE
        else:
            uv = (1-min(.99, abs(x*r)), 1-min(.99, abs(z*r)))
            color = (min(1, lit), min(1, lit*.93), min(1, lit*.86))
        return ((x*rad, y, z*rad), uv, color)
    center = [[point(0, 0), point(i+1, 1), point(i, 1)] for i in range(count)]
    return center + [[point(i, k), point(i, k+1), point(i+1, k+1), point(i+1, k)]
                     for k in range(1, len(rings)-1) for i in range(count)]


def rubble(seed):
    rng = random.Random(seed)
    faces = []
    for i in range(5):
        p = [rng.uniform(-6, 6), rng.uniform(-3, 3), rng.uniform(-2, 2)]
        r = rng.uniform(.35, 1.15)
        points = [(add3(p, scale3(q, r)), uv, WHITE) for q, uv in
                  [([0, 1, 0], (.9, .89)), ([-1, 0, -1], (.55, .76)),
                   ([1, -.5, -.6], (.81, .61)), ([.45, 0, 1], (.65, .89))]]
        faces.extend([[v for k, v in enumerate(points) if k != j] for j in range(4)])
    return faces


def crater():
    effect = Effect(4)
    ash = effect.part("ash", "earth", ground_quad(1, 1, .07, (.35, .25, .3)))
    pit = effect.part("pit", "earth", bowl(False), solid=True)
    cracks = effect.part("lava", "scars", bowl(True))
    cinders = effect.part("cinders", "sparks", crown(12, 17, 4), .034)
    contact = effect.part("shadow", "cloud", ground_quad(1, 1, .57, (.12, .08, .09)))
    for f in effect.keys:
        t = move.time(f)
        u = ease_out(span(t, LAND-1, LAND+5))
        if u:
            ash.show(f, FLOOR, IDENTITY, [6*u, 1, 6*u])
            pit.show(f, FLOOR, kit.yaw(22), [21*u, u, 21*u])
            cracks.show(f, FLOOR, kit.yaw(22), [21*u, u, 21*u], (28+2*cos(t*.63))*(1-.63*ramp(t, move.REVEAL+9, FAIL-1)))
            v = (t-LAND)%22/22
            cinders.show(f, FLOOR, kit.yaw(f*5), [u, 1+v, u], 24*(1-v))
            if f < FAIL:
                contact.show(f, FLOOR, IDENTITY, [3.7, 1, 3.7])
    for j in range(5):
        debris = effect.part(f"debris{j}", "earth", rubble(j))
        for f in effect.keys:
            t = move.time(f)
            u = span(t, LAND, LAND+19+j*3)
            if 0 < u < 1:
                r = 8+u*(28+7*j)
                angle = j*2.4
                p = add3(FLOOR, [r*cos(angle), 1+(14+4*j)*4*u*(1-u), r*sin(angle)])
                debris.show(f, p, euler([t*13, t*7+j*43, t*5]), 2.2-1.9*u**4, 31*(1-u**5))
    heat = effect.part("afterglow", "glow")
    for f in range(SPLIT+8, FAIL):
        w = 9+sin(f*.55)-3*ramp(f, move.REVEAL+2, FAIL-5)
        face(heat, f, add3(FLOOR, [0, 1, -2.2]), w, w*.78, 26-10*ramp(f, move.REVEAL+6, FAIL-5))
    for j in range(4):
        smog = effect.part(f"smoke{j}", "cloud")
        for f in range(LAND+1, SPLIT-3):
            t = span(f, LAND, SPLIT-3)
            a = j*tau/4+.65
            r = 7+24*ease_out(t, 1.6)
            q = add3(FLOOR, [r*cos(a), 8*t, r*sin(a)])
            face(smog, f, q, 6+13*t, 5+11*t, 28*(1-t**3), j*65+f*6)
        for f in range(SPLIT-3, FAIL):
            t = (f-SPLIT+6+11*j)%40/40
            a = j*2.4+.12*f
            radius = 4+11*t
            q = add3(FLOOR, [radius*cos(a), 1+8*t, radius*sin(a)])
            face(smog, f, q, 3+5*t, 2+4*t, 21*sin(pi*t)*ramp(f, SPLIT-6, SPLIT+13), j*90+f*2)
    for j in range(3):
        mote = effect.part(f"mote{j}", "ember")
        for f in range(SPLIT+10, FAIL):
            u = (f-SPLIT-10+j*8)%25/25
            a = j*tau/3+f*.052
            pos = add3(FLOOR, [cos(a)*(6+u*4), 1+9*u, sin(a)*6])
            face(mote, f, pos, .34, .71, 29*sin(pi*u), 25*cos(f*.15))
    for j in range(2):
        steam = effect.part(f"steam{j}", "smudge")
        for f in range(SPLIT+6, FAIL):
            u = (f-SPLIT-6+13*j)%29/29
            p = add3(FLOOR, [.7*(2*j-1)+u*1.2*sin(f*.28), 2.5+5*u, -1.35])
            face(steam, f, p, (.6+1.4*u), 2+4*u, 21*sin(pi*u)*ramp(f, SPLIT+6, SPLIT+25), 8*cos(f*.27))
    effect.save()


def sparks():
    rng = random.Random(493)
    shards = []
    for i in range(28):
        a = tau*rng.random()
        length = rng.uniform(3, 11)
        r = rng.uniform(6, 22)
        y = rng.uniform(1, 20)
        dx, dz = cos(a), sin(a)
        shards.append([(((r+d)*dx-z*dz, y+d*.64, (r+d)*dz+z*dx), uv, WHITE)
                       for d, z, uv in [(0, 0, (.5, 1)), (length*.4, .79, (0, .54)), (length, 0, (.5, 0)), (length*.4, -.79, (1, .54))]])
    return shards


def contact_flash(u, v):
    angle = atan2(v, u)
    radius = hypot(u, v)
    ray = max(0, cos(13*angle+.55*sin(5*angle)))**5
    edge = .23+.06*cos(6*angle)+ray*(.44+.21*cos(3*angle))
    edge = max(edge, .98-abs(v-.05*u)*5)
    core = smooth((edge-radius)*12)
    glow = max(0, 1-radius)**2
    return .38+.62*smooth((edge-radius)*5+.15), max(core, glow)


def contact_streaks():
    rng = random.Random(move.ACT)
    streaks = []
    for side in (-1, 1):
        for i in range(10):
            a = -.54+i*.2+rng.uniform(-.08, .08)
            radius = rng.uniform(.28, .64)
            length = rng.uniform(.11, .4)
            width = rng.uniform(.009, .031)
            def point(d, w, heat):
                x = (radius+d)*cos(a)-w*sin(a)
                y = (radius+d)*sin(a)+w*cos(a)
                return ((side*x, y, 0), (.5, .5), (1, heat, heat**3))
            streaks.append([point(0, 0, .32), point(length*.72, width, .89),
                            point(length, 0, 1), point(length*.72, -width, .78)])
    return streaks


def impact(effect):
    trail = effect.part("comet", "glow")
    strike = effect.part("strike", "burst")
    impact = effect.part("shock", "halo")
    ground = effect.part("pressure", "halo", ground_quad(1, 1, .7))
    blast = effect.part("blast", "burst")
    splinters = effect.part("splinters", "ember", sparks())
    flash = effect.part("smash", "smash", poly_id=48)
    streaks = effect.part("streaks", "glow", contact_streaks(), poly_id=49)
    for f in effect.keys:
        t = move.time(f)
        p = move.ball(f)
        if 133 <= f < HIT or f >= BREAK:
            direction = 1 if f < HIT else -1
            h = 17 if f < HIT else 12
            q = add3(p, [0, 0, direction*h])
            trail.show(f, q, kit.ribbon(p, q, camera(f)[0]), [4.2, h, 1], 25)
        pressure = ramp(f, HIT-1, HIT+2)*(1-ramp(f, LAND-2, LAND))
        if pressure:
            w = 7+sin(t*1.7)
            face(strike, f, add3(p, [-2, 2, 0]), 1.5*w, 2.2, 30*pressure*(1-.7*ramp(t, HIT+3, HIT+10)))
        if HIT <= f < HIT+8:
            contact = add3(p, [0, 2, 0])
            toward = kit.unit(sub3(camera(f)[0], contact))
            front = add3(contact, scale3(toward, 12))
            age = f-HIT
            if age < 4:
                face(flash, f, front, (25, 34, 39, 42)[age], (16, 19, 14, 7)[age],
                     (30, 29, 18, 6)[age], -5)
            spread = ease_out(age/8, 2)
            face(streaks, f, front, 18+38*spread, 12+26*spread, 30*(1-(age/8)**2), -5)
            radius = 9+43*spread
            face(impact, f, add3(contact, scale3(toward, 6)), radius, .66*radius, 30*(1-age/8), -5)
        for beat in (HIT+13, HIT+24, move.SURGE, LAND-11):
            burst(impact, f, add3(p, [0, 2, 0]), beat-1, 2, 23, 8)
        hit = pulse(f, BREAK, 2, 5)+pulse(f, REBOUND, 2, 5)
        if hit:
            face(strike, f, add3(p, [2, 0, 3]), 31*hit, 29*hit, 30*hit, 4*f)
        burst(impact, f, [0, 7, 32], BREAK-1, 2, 33, 11)
        burst(impact, f, [0, 11, 7], REBOUND-1, 1, 21, 9)
        if LAND <= t < LAND+16:
            u = span(t, LAND, LAND+16)
            r = 6+80*ease_out(u, 2.1)
            ground.show(f, FLOOR, IDENTITY, [r, 1, r], 30*(1-u*u))
        for beat in (HIT+24, move.SURGE, LAND-11, LAND+17):
            u = span(t, beat-1, beat+10)
            if 0 < u < 1:
                origin = FLOOR if beat > LAND else p
                splinters.show(f, origin, kit.yaw(beat+u*51), 2.5*ease_out(u, 1.5), 30*(1-u*u))
                if beat > LAND:
                    radius = 9+67*ease_out(u, 1.8)
                    ground.show(f, FLOOR, IDENTITY, [radius, 1, radius], 27*(1-u*u))
        for beat in (LAND, BREAK):
            u = span(f, beat-1, beat+15)
            if 0 < u < 1:
                face(blast, f, add3(FLOOR, [-13, 6, 5]), 88, 78, 30*(1-u)**3)
                splinters.show(f, FLOOR, kit.yaw(u*25), 3*ease_out(u, 2.1), 30*(1-u*u))


def build(palms):
    fist()
    summon(palms)
    inferno()
    crater()
    coal()
