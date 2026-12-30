"""Blood-red Zeal, its rising currents and the compressed shot."""

from functools import cache
from math import atan2, cos, exp, hypot, pi, sin, tau
import random

from castle_wall_art import paint_a5i3
from effects import nsbma, nsbta
import hissatsu_kit as kit
from hissatsu_kit import (IDENTITY, add3, apply3, clamp01, ease_out, lerp3, pulse, scale3,
                          smooth, span, sub3, unit)
from kaen_ippitsu import Track, EFCT_HEADER
from kaen_ippitsu_art import billboard_quad, ground_quad
from miniature_heaven_art import stock_texture
from nitro import author, effectmodel, nsbca

RED = [(35, 0, 18), (82, 0, 24), (143, 0, 26), (205, 0, 31), (255, 6, 38),
       (255, 65, 65), (255, 166, 158), (255, 255, 247)]
WHITE = (1, 1, 1)


def mantle(x, y):
    a = pi*y
    w = x + .16*sin(2*a+2*x) + .063*sin(5*a-3*x) + .035*sin(9*a+7*x)
    fold = 2.7*sin(a+3*w) + .9*sin(3*a+4*w)
    grain = sin(24*w+fold) + .43*sin(55*w-2*fold+2*a) + .19*sin(91*w+3*a)
    edge = .5 - abs(w) + .10*grain + .14*sin(3*a-6*w)
    rim = exp(-abs(edge-.035)*28)
    hot = exp(-abs(w+.12+.15*sin(a+fold))*15)
    gap = smooth((abs(w-.17-.16*sin(a*2))-.062*sin(3*a+2*w))*17)
    vein = exp(-abs(w-.54-.13*sin(4*a+1))*38)
    light = .29+.115*grain+.20*hot+.4*rim+.13*cos(8*w+fold)+.49*vein
    alpha = .26*exp(-abs(edge)*7)+.92*smooth((edge+.034)*17)*gap+.9*vein
    return light, alpha*smooth((1-abs(x))*7)


def current(x, y):
    w = x + .12*sin(2*pi*y + .8) + .06*cos(5*pi*y + 4*x)
    vein = exp(-abs(w-.25+.07*sin(3*pi*y))*32)
    striae = sin(w*18 + sin(6*y)*2) + .56*sin(w*38 + 3*sin(pi*y)) + .26*sin(w*94+4*y)
    edge = .55 - abs(w) + .058*striae
    light = .42 - .24*w + .14*striae + .44*vein + .24*exp(-abs(edge-.055)*18)
    return light, .21*exp(-3.3*abs(w)) + .89*smooth((edge+.06)*8)


def filament(x, y):
    a = pi*y
    w = x + .22*sin(2*a+.4) + .09*sin(5*a-2*x)
    pulse = .5 + .5*sin(a+1.6*sin(2*a))
    spine = exp(-abs(w)*16)
    thread = exp(-abs(w-.29-.14*sin(3*a))*23)
    haze = exp(-w*w*6)
    light = .36 + .19*haze + .26*spine + .21*thread + .17*pulse
    alpha = (.29*haze + 1.25*spine + .85*thread)*(.42+.73*pulse)
    return light, alpha*smooth((1-abs(x))*6)


def flare(x, y):
    a, r = atan2(y, x), hypot(x, y)
    ray = (.5+.5*cos(13*a+2*sin(6*a)))**7
    shine = exp(-5*r*r) + (.9*ray + exp(-36*min(abs(x), abs(y))))*clamp01(1-r)
    return .39+.78*shine, shine*1.7


def ring(x, y):
    a, r = atan2(y, x), hypot(x, y)
    rip = .5*sin(13*a + 1.5*sin(5*a)) + .21*sin(27*a + 2*cos(7*a))
    d = .78-r+.025*rip
    edge = exp(-abs(d)*31)
    thread = exp(-abs(d-.08-.046*rip)*52)
    return .45+.63*edge+.4*thread, max(edge*1.8, thread, exp(-abs(d)*9)*(.55+.32*rip))


def comet(x, y):
    v = (1+y)*.5
    d = abs(x)
    grain = sin(x*37 + 3*sin(y*6+x*13)) + .42*sin(81*x+6*y)
    radius = .075+.52*(1-v)**.75 + .053*grain
    rim = exp(-abs(d-radius)*26)
    streak = exp(-abs(d-.31*radius)*17)
    hot = .38+.65*exp(-d*5)+.1*grain+.26*rim+.36*streak
    return hot, (smooth((radius-d+.07)*9)+.63*exp(-5*d))*smooth(v*2.1)*smooth((1-v)*13)


@cache
def texture(name):
    if name == "bolt":
        return stock_texture(name, "effect3d/eff/eff10437001.pac/01.nsbmd", "x_blast_03", "x_blast_03")
    if name == "shock":
        return stock_texture(name, "effect3d/eff/eff10445001.pac/01.nsbmd", "d_break_03", "d_break_03")
    if name == "pearl":
        def bloom(x, y):
            r = hypot(x, y)
            return 1-smooth(r), exp(-3.6*r*r)*smooth(6*(1-r))
        pearl = [(250,155,184), (255,190,202), (255,218,227), (255,237,238),
                 (255,246,250), (255,252,255), (255,255,255), (255,255,255)]
        return effectmodel.texture(name, 64, 64, *paint_a5i3((64, 64), bloom, samples=2), pearl)
    w, h, shader = {
        "mantle": (128, 128, mantle), "current": (64, 64, current), "blaze": (128, 128, flare),
        "pulse": (64, 64, ring), "jet": (64, 128, comet), "flow": (64, 128, filament),
        "glow": (32, 32, lambda x, y: (.49 + .56*exp(-10*(x*x+y*y)), exp(-5*(x*x+y*y)))),
        "point": (16, 32, lambda x, y: (1.04-.53*abs(x), smooth(4*(1-hypot(1.5*x, y))))),
        "wash": (8, 8, lambda x, y: (1, 1)),
    }[name]
    return effectmodel.texture(name, w, h, *paint_a5i3((w, h), shader, samples=2, max_alpha=31), RED)


class Effect:
    def __init__(self, move, slot, name, samples=1):
        self.move, self.slot, self.name = move, slot, name
        self.samples = samples
        self.parts = []
        self.tracks = []
        self.bones = []
        self.cuts = [(n+"_ef", a, b) for n, a, b in move.CUTS if int(n) in move.EFFECTS[slot]]
        self.start = self.cuts[0][1]
        self.keys = range(self.start*samples, self.cuts[-1][2]*samples+1)

    def part(self, name, tex, mesh=None, scroll=0, *, opaque=False):
        index = len(self.parts)
        alpha = 31 if opaque else 30
        self.parts.append(dict(name=name, texture=tex, polygons=mesh or billboard_quad(1, 1),
                               quadStrips=True, polyId=(12, 24, 38, 51, 24)[self.slot-1]+index, alpha=alpha,
                               repeat=(False, bool(scroll))))
        track = Track(name, self.move.FRAMES*self.samples, max_alpha=alpha, scroll_v=scroll)
        self.tracks.append(track)
        return track

    def bone(self, name):
        track = Track(name, self.move.FRAMES * self.samples)
        self.bones.append(track)
        return track

    def save(self, make_texture=texture, clip_table=kit.clip_table):
        frames = len(self.keys)
        joints = [dict(t=None, r=None, s=[[32]*3]*frames)]
        colors, scrolling = [], []
        for part, tr in zip(self.parts, self.tracks):
            tr.finalize()
            part["polygons"] = [[(scale3(p, 1/32), *attributes) for p, *attributes in poly]
                                for poly in part["polygons"]]
            joints.append(dict(t=[scale3(tr.t[f], 1/32) for f in self.keys],
                               r=[tr.r[f] for f in self.keys], s=[tr.s[f] for f in self.keys]))
            light = dict(info=0x2000 | frames, const=32767)
            black = dict(info=0x2000 | frames, const=0)
            colors.append(dict(name=tr.name, diffuse=light, ambient=light, emission=black, specular=black,
                               alpha=dict(info=frames, data=[tr.a[f] for f in self.keys])))
            if tr.scroll_v:
                scale = dict(last=frames, flags=48, const=4096)
                scrolling.append(dict(name=tr.name, scaleS=scale, scaleT=scale,
                                      rotation=dict(last=frames, flags=32, const=0x10000000),
                                      transS=dict(last=frames, flags=48, const=0),
                                      transT=dict(last=frames, flags=0, data=[
                                          round(tr.scroll_v*f*4096/self.samples) for f in self.keys])))
        textures = [make_texture(t) for t in sorted({p["texture"] for p in self.parts})]
        for bone in self.bones:
            bone.finalize()
            joints.append(dict(t=[scale3(bone.t[f], 1/32) for f in self.keys],
                               r=[bone.r[f] for f in self.keys], s=[bone.s[f] for f in self.keys]))
        mesh = effectmodel.build(self.name, self.parts, textures, joint_names=[b.name for b in self.bones])
        anim = nsbca.parse(author.build_nsbca(self.name, frames, joints))
        for node in anim["anims"][0]["nodes"]:
            for channel in ("t", "s"):
                for axis in node.get(channel, []):
                    if "values" in axis:
                        data = axis["values"]
                        if channel == "s":
                            data = [value for pair in data for value in pair]
                        axis["fx16"] = all(-32768 <= v <= 32767 for v in data)
        material = dict(name=self.name, frames=frames, flag=1, materials=colors)
        mat = nsbma.encode(dict(format="nsbma", version=1, anims=[material]))
        uv = ("05.bin", b"")
        if scrolling:
            motion = dict(name=self.name, frames=frames, flag=1, mode=3, materials=scrolling)
            uv = ("05.nsbta", nsbta.encode(dict(format="nsbta", version=1, anims=[motion])))
        clips = [(n, (a-self.start)*self.samples, (b-self.start)*self.samples) for n,a,b in self.cuts]
        self.move.pack("effect3d/eff", "eff", self.slot, [
            ("00.efct", EFCT_HEADER), ("01.nsbmd", mesh), ("02.ctb", clip_table(clips, .5*self.samples)),
            ("03.nsbca", nsbca.build(anim)), ("04.nsbma", mat), uv, ("06.bin", b"")])


def sweep(radius, height, width, turns, phase, count=22, converge=False):
    edges = []
    for i in range(count+1):
        u = i / count
        a = phase + tau * turns * u
        r = radius*(.63 + .43*sin(u*pi) + .12*sin(3*a))
        if converge:
            r *= 1.65*(1-u)**.85
        y = (u-.5)*height
        half = width*sin(pi*u)**.61
        edges.append([([r*cos(a), y+side*half, r*sin(a)], ((side+1)/2, 2*u), WHITE)
                      for side in (-1, 1)])
    return [a+b[::-1] for a,b in zip(edges, edges[1:])]


def plume(side):
    mesh = []
    for strand in range(3):
        edges = []
        phase = 2.14*strand + .85*side
        height = (36, 30, 26)[strand] if side else (41, 35, 38)[strand]
        for i in range(19):
            u = i/18
            spread = sin(pi*u)**.66
            bow = 1.55*sin(9*u+phase) + .87*sin(17*u-phase)
            if side:
                x = side*(2.5 + (5+2.6*strand)*spread + bow + 3*u**3)
                width = (6.4, 4.1, 2.3)[strand]
            else:
                x = (strand-1)*(1.4+3.1*spread) + bow
                width = (9, 7, 5)[strand]
            y = (u-.48)*height + 2.3*sin(phase)
            z = 2.7*cos(7*u+phase) + strand - 1
            half = width*spread*(1+.24*sin(13*u+phase))
            edges.append([([x+s*half, y+.4*s*bow, z+.26*s*half],
                           ((1+s)/2, .37*phase-u*(1.08+.17*strand)), WHITE) for s in (-1,1)])
        mesh.extend(a+b[::-1] for a,b in zip(edges, edges[1:]))
    return mesh


def spray(seed, count, radial=False):
    rng = random.Random(seed)
    mesh = []
    for i in range(count):
        a = i*tau/count + rng.uniform(-.16,.16)
        r = rng.uniform(.41, 1.04)
        x, y = r*cos(a), r*sin(a)
        angle = a-pi/2 if radial else -.35*x
        length = rng.uniform(.06,.33) if radial else rng.uniform(.025,.112)
        width = rng.uniform(.004,.014) if radial else rng.uniform(.009,.029)
        z = rng.uniform(-.18,.18)
        for quad in billboard_quad(width, length):
            mesh.append([([x+u*cos(angle)-v*sin(angle), y+v*cos(angle)+u*sin(angle), z], uv, color)
                         for (u,v,_),uv,color in quad])
    return mesh


def beam_cone():
    mesh = []
    for i in range(15):
        def edge(angle):
            x,y = cos(angle), sin(angle)
            return [([x*r,y*r,z], (u,v), WHITE) for r,z,u,v in
                    [(3, 1, 0, 1), (10, -55, 0, 0)]]
        a, b = edge(i*tau/15), edge((i+1)*tau/15)
        mesh.append([a[0], a[1], (b[1][0], (1,0), WHITE), (b[0][0], (1,1), WHITE)])
    return mesh


def compression(move, f):
    return move.ramp(f, move.CROSS-10, move.CROSS+4)*(1-move.ramp(f, 97, move.ASCEND+5))


def pressure(move, make_texture=texture, sky=(.31, 0, .048), screen_tint=None):
    fx = Effect(move, 1, "lifeblood", samples=2)
    shadow = fx.part("redSky", "wash", billboard_quad(1, 1, sky))
    earth = fx.part("spring", "glow", ground_quad(1, 1, 0))
    rings = [fx.part(f"beat{i}", "pulse", ground_quad(1, 1, 0)) for i in range(2)]
    veil = fx.part("life", "mantle", plume(0), -.019)
    heart = fx.part("heart", "glow")
    sprays = [fx.part(f"spray{i}", "point", spray(i+18, 10)) for i in range(4)]
    flank = [fx.part(f"ribbon{i}", "mantle", plume(side), -.033-.009*i)
             for i,side in enumerate((-1,1))]
    for tick in fx.keys:
        f = tick/fx.samples
        eye, target = move.camera(f)
        if screen_tint:
            plane = add3(eye, scale3(unit(sub3(target, eye)), 13))
            shadow.show(tick, plane, kit.billboard(target, eye), 36, screen_tint(f))
            if f >= move.TRACK:
                continue
        z = move.stride(f)
        y = move.lift(f)
        recoil = move.ramp(f, move.RELEASE, move.TRACK-1)
        windup = pulse(f, 172, 12, 9)
        thrust = move.ramp(f, move.HIT, move.RELEASE)
        center = [0, 12+y-7*recoil, z-4*windup+1.65*thrust+12*recoil]
        breathe = sum(pulse(f, t, 4, 10) for t in (15, 33, 56, 76, 94, 123, 144, 161, 174))
        charge = move.ramp(f, 13, 82)
        pinch = compression(move, f)
        surge = move.ramp(f, 96, move.AWAKEN)
        fade = 1-.19*recoil
        power = (.02 + .46*charge + .26*pinch + .38*surge + .14*breathe)*fade
        growth = .57 + .51*charge - .46*pinch + 2.31*ease_out(span(f, 99, 123), 1.35)
        growth *= 1-.37*move.ramp(f, 125, 169)-.11*thrust+.34*recoil
        closeup = 135 <= f < 160
        if closeup:
            growth = 1.32 + .08*sin(f*.26)
            center = [0, y+18, z]
        front = kit.billboard(center, eye)
        toward = front[6:9]
        behind = sub3(center, scale3(toward, 6 + growth*3.7))
        if not screen_tint:
            shadow.show(tick, add3(eye, scale3(unit(sub3(target,eye)), 232)), kit.billboard(target,eye),
                        230, 28*power)
        veil.show(tick, behind, kit.billboard(behind,eye, 3*sin(f*.11)-7*thrust),
                  [growth*(1.18+.11*sin(f*.23)+.12*breathe), growth*(1+.09*cos(f*.21)+.1*breathe), growth],
                  (20 if closeup else 29)*min(1, power*1.15))
        heart.show(tick, sub3(center,scale3(toward, 7)), front, 15*growth, (12+12*pinch)*power)
        if f < 121:
            land = [0,.19,z]
            ground = move.ramp(f, 1, 32)*(1-move.ramp(f, 109, 121))
            earth.show(tick, land, IDENTITY, (14+5*breathe)*(1-.41*pinch), (10+21*power)*ground)
            for i,ring_track in enumerate(rings):
                u = (f/29+.5*i)%1
                r = 2+u*(16+8*power+44*surge)*(1-.54*pinch)
                ring_track.show(tick, land, kit.yaw(f*3+i*53), r, (4+24*power)*ground*sin(pi*u))
        for i,tr in enumerate(sprays):
            u = (f/(36+5*i)+.27*i)%1
            roll = 7*sin(.07*f+i) + (2*i-3)*5*u
            distance = growth*(1.1+.15*sin(.14*f+2*i))*(1-.56*pinch)
            offset = [2*sin(tau*u+i), (u-.48)*24*growth, -2.5]
            pos = add3(center,apply3(offset,front))
            tr.show(tick, pos, kit.billboard(center,eye,roll), [13*distance,13*distance,10],
                    (5+24*power)*sin(pi*u)**2)
        for i,tr in enumerate(flank):
            sway = sin(f*(.16+.02*i)+i*2.7)
            width = growth*(.88+.105*sway-.26*pinch+.18*surge)
            high = growth*(.84+.12*charge+.12*cos(f*.15+i)) + .13
            offset = [growth*(sway+.4*cos(.31*f+i)), 1.7*growth*sin(.19*f+i*2), -4-growth*(3+sway)]
            pos = add3(center, apply3(offset, front))
            spin = 5*sway + (i*2-1)*3*breathe - 8*thrust
            tr.show(tick, pos, kit.billboard(center,eye,spin),
                    [width, high, .62*growth], (18 if closeup else 29)*min(1, power*1.34))
    fx.save(make_texture)


def awakening(move):
    fx = Effect(move, 2, "awaken", samples=2)
    arcs = [fx.part(f"current{i}", "current", sweep(9+2*i, 31, 1.9, .61, i*tau/3), -.048) for i in range(3)]
    bolts = [fx.part(f"arc{i}", "bolt") for i in range(3)]
    draw = [fx.part(f"draw{i}", "flow", sweep(12, 14, 1.4, .43, i*tau/3, converge=True), -.065)
            for i in range(3)]
    ember = fx.part("ember", "glow")
    flash = fx.part("flash", "blaze")
    rays = fx.part("rays", "point", spray(4, 37, True))
    halo = fx.part("release", "pulse")
    core = fx.part("core", "glow")
    body = move.player(0)

    def wrist(side, frame):
        chain = ["arm3"+side, "arm2"+side, "arm1"+side, "chest", "waist", "root"]
        return kit.world_point(body, chain, frame)

    hands = [lerp3(wrist("L", f), wrist("R", f), .5) for f in range(move.FRAMES)]
    for tick in fx.keys:
        f = tick/fx.samples
        eye, _ = move.camera(f)
        center = [0, move.lift(f)+12, move.stride(f)]
        face = kit.billboard(center, eye)
        pinch = compression(move, f)
        burst = pulse(f, 157, 3, 8)
        magnitude = 1 + .15*burst + 2.2*move.ramp(f, 99, 122) - 1.95*move.ramp(f, 128, 150)
        active = move.ramp(f, 60, 85)*(1-move.ramp(f, 169, 181))
        point = lerp3(hands[int(f)], hands[int(f)+1], f%1)
        point = add3(point, scale3(face[6:9], 4.4))
        if 101 <= f < 135:
            point = add3(center, scale3(face[6:9], 8))
        for i,tr in enumerate(arcs):
            if f < 101:
                sc = magnitude*(1-.78*pinch)
                tr.show(tick, lerp3(center,point,pinch), kit.yaw(-f*(5+i)-65*pinch),
                        [1.13*sc,sc,sc], 7*active)
            else:
                size = 1.1 if 135 <= f < 160 else magnitude
                size += .47*move.ramp(f, 160, 178)
                trail = move.ramp(f, move.RELEASE, move.TRACK-1)
                pos = add3(center, [0, -7*trail, 13*trail])
                rotation = kit.yaw(-f*(3+i)+60*i)
                twist = author.mul3(rotation, author.euler([-48*move.ramp(f, 173, move.RELEASE), 0, 0]))
                tr.show(tick, pos, twist, [size, size*(1+.14*sin(f*.17+i)), size],
                        (5 if 135 <= f < 160 else 11+5*burst)*(.8+.2*cos(f*.28+i)))
        for i,tr in enumerate(draw):
            if f < 101:
                u = span(f, 73+2*i, 94+1.5*i)
                radius = 1.25-1.19*u*u
                tr.show(tick, lerp3(center,point,u), kit.yaw(-152*u-107*u*u),
                        [radius, radius*(1.1+.24*i), radius], 29*move.ramp(u,0,.5)*(1-move.ramp(u,.81,1)))
            elif f >= 160:
                trail = move.ramp(f, move.RELEASE, move.TRACK-1)
                origin = add3(center, [0, -7*trail, -7+13*trail])
                end = move.ball(f)
                twist = author.mul3(kit.yaw(4*f+16*sin(.19*f+i)), kit.ribbon(origin,end,eye))
                radius = 1.4+.23*sin(.24*f+i)+.41*trail
                length = hypot(*sub3(end,origin))
                tr.show(tick, lerp3(origin,end,.5), twist, [radius, length/14, radius],
                        23*move.ramp(f, 166+3*i, move.HIT+i)*(1-.48*trail))
        for i,tr in enumerate(bolts):
            u = (f/(18+2*i)+i/3)%1
            a = tau*(i/3 + f*.009 + .035*sin(f*.19+i))
            offset = [sin(a)*(12+u*2), cos(a)*(9+u*4), 1]
            pos = add3(center, apply3(scale3(offset,magnitude),face))
            tr.show(tick, pos, kit.billboard(pos,eye,-a*180/pi+90+18*u),
                    [magnitude*4,magnitude*10,1], (16+11*burst)*sin(u*pi)**2*active*move.ramp(f, 97, 106))
        if f < 101:
            focus = pulse(f, 95, 10, 5)
            size = 5-2.8*pinch
            ember.show(tick, point, face, 8-4*pinch, 26*focus)
            flash.show(tick, point, kit.billboard(point,eye,2*f), size, 19*focus)
        pull = move.ramp(f, 82, 96)
        size = 22-20*pull if f < 99 else 15+19*burst
        rays.show(tick, point, face, size*min(magnitude, 3), 21*burst+13*pulse(f, 90, 7, 6))
        if 156 <= f <= 166:
            u = (f-156)/10
            halo.show(tick, point, face, (6+26*u)*magnitude, 25*(1-u))
        b = move.ball(f)
        amount = move.ramp(f, 91, 120)*(1-move.ramp(f, 179, 184))
        core.show(tick, add3(b,scale3(kit.billboard(b,eye)[6:9],2.2)), kit.billboard(b,eye), 6 + sin(f*.3), 18*amount)
    fx.save()


class Flight:
    def __init__(self, part):
        self.cone = part("shell", "current", beam_cone(), -.17)
        self.jet = part("tail", "jet")
        self.jets = [part(f"jet{i}", "current", sweep(4+i, 53, 1.7, .85, i*pi), .16) for i in range(2)]
        self.explosion = part("crash", "blaze")
        self.rays = part("shatter", "point", spray(87, 38, True))
        self.rings = [part(f"wave{i}", "pulse") for i in range(2)]
        self.heat = part("heat", "glow")
        self.corona = part("sun", "blaze")
        self.glint = part("star", "glow")
        self.wind = part("wind", "shock", sweep(6, 17, 3.8, 1.13, 0), .17)

    def show(self, move, key, f, b, eye, flight, length, blast, width=1, run=1, lift=2.8):
        launch = ease_out(span(f, move.RELEASE, move.RELEASE+9))
        power = move.ramp(f, 164, 181)
        frame = kit.aim(flight)
        for start,tr in zip((move.HIT,move.RELEASE),self.rings):
            if f >= start:
                u = ((f-start)%14)/14
                pos = sub3(b, scale3(flight, (1+u*31)*launch*run))
                rot = author.mul3(author.euler([0, 22*(1-u), 8*f]),frame)
                tr.show(key, pos, rot, width*(3+21*ease_out(u)), 29*(1-u))
        if f >= move.RELEASE:
            back = sub3(b,scale3(flight, max(.1,length)))
            rot = kit.ribbon(back,b,eye)
            self.jet.show(key, sub3(b,scale3(flight,.45*length)),rot,[16*width,.55*length,1],30)
            self.cone.show(key, b, frame, [width,width,launch*run], 23*launch)
            for i,tr in enumerate(self.jets):
                pos = sub3(b,scale3(flight,26*launch*run))
                spin = author.mul3(author.euler([-90,f*19+i*10,0]),frame)
                tr.show(key,pos,spin,[width,launch*run,width],29*launch)
        face = kit.billboard(b, eye)
        ahead = add3(b,scale3(face[6:9],lift))
        self.heat.show(key, ahead, face, width*(6+5*power+5*blast), (19+9*blast)*power)
        self.corona.show(key, ahead, kit.billboard(ahead,eye,13*f), width*(7+1.5*cos(f*.72)+4*blast), 26*power)
        self.glint.show(key, ahead, face, [width*(14+5*blast),.61,1], power*(18+9*blast))
        spin = author.mul3(author.euler([-90,18*f,0]),frame)
        self.wind.show(key,b,spin,width*(.64+.3*power),20*power)


def shot(move):
    fx = Effect(move, 3, "beyond")
    shot = Flight(fx.part)
    for f in fx.keys:
        eye, _ = move.camera(f)
        b = move.ball(f)
        center = move.ball(max(move.HIT, min(f, move.RELEASE)))
        blast = max(pulse(f, move.HIT, 1, 5), pulse(f, move.RELEASE, 2, 11))
        shot.explosion.show(f, center, kit.billboard(center,eye,-f*9), 6 + 21*blast, 28*blast)
        shot.rays.show(f, center, kit.billboard(center,eye,f*3),
                       10+39*ease_out(span(f, move.HIT-1, move.RELEASE+8)), 30*blast)
        shot.show(move, f, f, b, eye, [0,0,1], (f-move.RELEASE)*move.FLIGHT_SPEED, blast)
    fx.save()


def channel(phase):
    edges = []
    for i in range(21):
        u = i / 20
        reach = (1-u)**.75
        x = reach * (7 + 2*sin(9*u + phase))
        y = cos(phase)*reach*(15 + 6*sin(pi*u) + 3*sin(8*u + phase))
        half = (1.8+3.5*sin(pi*u)) * smooth(u*8)
        edges.append([([x, y+half*side, u], ((1+side)/2, 2.4*u), WHITE)
                      for side in (-1, 1)])
    return [a+b[::-1] for a,b in zip(edges, edges[1:])]


def radiance(move):
    fx = Effect(move, 4, "radiance")
    head = fx.part("crown", "pearl")
    torso = fx.part("breath", "pearl")
    limbs = {}
    for side in ("L","R"):
        for joint in ("arm","leg"):
            for bone in (1,2):
                name = joint + str(bone) + side
                limbs[name] = fx.part(name, "pearl")
    streams = [fx.part(f"flow{i}", "current", channel(pi*i), -.16) for i in range(2)]
    charge = fx.part("sole", "pearl")
    joints = move.player(0)
    for f in fx.keys:
        if f < move.AWAKEN - 13:
            continue
        eye, target = move.camera(f)
        direction = unit(sub3(target, eye))
        intensity = move.ramp(f, move.AWAKEN-13, move.AWAKEN+3)
        swell = .97 + .07*sin(.6*f)+.27*pulse(f,move.RELEASE,6,12)

        def glow(tr, a, b, radius, alpha):
            a, b = add3(a, scale3(direction, 4)), add3(b, scale3(direction, 4))
            length = hypot(*sub3(b,a))
            tr.show(f, lerp3(a,b,.5), kit.ribbon(a,b,eye), [radius*swell,length*.57+radius*.76,1], alpha*intensity)

        def joint(chain, point=(0,0,0)):
            return kit.world_point(joints, chain, f, point)

        hip = joint(["waist","root"])
        neck = joint(move.HEAD)
        skull = joint(move.HEAD,[0,2.2,0])
        head.show(f, add3(skull,scale3(direction,5)),kit.billboard(skull,eye), 10.7*swell, 29*intensity)
        glow(torso, hip, neck, 7.4, 28)
        for side in ("L","R"):
            for part in ("leg","arm"):
                chain = ["waist","root"] if part == "leg" else ["chest","waist","root"]
                chain.insert(0, part+"1"+side)
                for i in (1,2):
                    start = joint(chain)
                    name = chain[0]
                    chain.insert(0,part+str(i+1)+side)
                    tip = joint(chain)
                    if i == 2:
                        tip = joint(chain, [0,0,2.35] if part == "leg" else [1.2 if side == "L" else -1.2,0,0])
                    glow(limbs[name],start,tip,4.25 if part == "leg" else 3.35,25)
        boot = joint(["leg3R","leg2R","leg1R","waist","root"], move.SOLE)
        heat = pulse(f, move.HIT, 10, 4)
        charge.show(f,add3(boot, scale3(direction, 3)),kit.billboard(boot,eye), 3.5+2*heat, 22*heat)
        if f >= 170:
            center = add3(hip, [0,0,-6])
            b = move.ball(f)
            flow = move.ramp(f,169,move.HIT)
            axis = sub3(b,center)
            forward = kit.aim(axis)
            for i,tr in enumerate(streams):
                twist = author.mul3(author.euler([0,0,10*sin(.44*f+i)]),forward)
                tr.show(f,center,twist,[1,1,hypot(*axis)],27*flow)
    fx.save()


def build(move):
    pressure(move)
    awakening(move)
    shot(move)
    radiance(move)
