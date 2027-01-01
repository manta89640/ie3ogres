"""ネオ・テンペスト. Twin crosswinds lift the ball into a rolling dive."""

from math import atan2, cos, degrees, dist, pi, sin, tau

import hissatsu_kit as kit
import tempest_break as tempest
import tempest_break_art as storm
from crown_head import BROW, HEAD
from field_moves import GLYPHS, Move, body, ground_kick, lettering, run
from gamedata import GameData
from hissatsu_kit import add3, apply3, billboard, ease_out, lerp3, pulse, scale3, span, sub3, unit
from miniature_heaven_art import stock_texture
from nitro.author import euler, mul3
from zeal_beyond import ramp
from zeal_beyond_art import Effect

NAME, SLOT, ACT = "ネオ・テンペスト", 510, 109560
PINCH, JUMP, HIT, RELEASE = 46, 69, 124, 133
CONTACT = [0, 87, 0]
PITCH = 22
DRIVE = apply3([0, 0, 1], euler([PITCH, 0, 0]))
START = add3(CONTACT, scale3(DRIVE, 5))


def orbit(f, sign):
    u = span(f, 0, 37)
    radius = 26 - 17.5 * u
    angle = 4.2 * (u - 1) - .21
    return [sign * radius * cos(angle), 0, sign * radius * sin(angle)]


def partner(size, sign):
    joints = body(size, 56)
    toe = max(tempest.boot_mesh(size), key=lambda p: p[2])
    turn = kit.yaw(-90 * sign)
    plant = apply3([1.8, 0, -8.5], turn)
    for f in range(56):
        run(joints, size, f, 1.8*f, 0, 0)
        direction = sub3(orbit(f+1, sign), orbit(f, sign))
        blend = ramp(f, 29, 37)
        if blend:
            ground_kick(joints, size, f, 34, PINCH, PINCH+2, blend)
        swing = span(f, PINCH-6, PINCH)**2
        if swing:
            follow = ease_out(span(f, PINCH+1, 58), 2)
            ankle = sub3([-1.8, 2, 6.5], toe)
            ankle = add3(ankle, [0, 10*follow, .4*pulse(f, PINCH+2, 2, 4) - 2*follow])
            kit.place_foot(joints, "R", f, ankle, swing, euler([-38*follow, 0, 0]))
        facing = kit.yaw(degrees(atan2(direction[0], direction[2])))
        joints["root"]["r"][f] = kit.blend_rotation(facing, turn, blend)
        joints["root"]["t"][f] = lerp3(orbit(f, sign), plant, blend)
    return joints


def compression(f):
    return ramp(f, HIT, HIT+2) * (1-ramp(f, RELEASE-2, RELEASE))


def header(f):
    return add3(CONTACT, scale3(DRIVE, 5*ramp(f, HIT, RELEASE)))


def diver(size):
    joints = body(size, 142)
    for f in range(56, 142):
        run(joints, size, f, 2*(f-56), 0, 0)
        leap = span(f, JUMP, HIT)
        launch = ramp(f, JUMP-5, JUMP+4)
        arch = ramp(f, 78, 105)
        tuck = pulse(f, 90, 15, 15)
        snap = ramp(f, 118, HIT+2)
        recoil = ramp(f, RELEASE, 142)
        roll = 360*ramp(f, 81, 116)
        pitch = 2 + 66*arch + 17*snap + 31*recoil
        tilt = euler([0, 0, roll])
        hips = mul3(euler([pitch, 0, 0]), tilt)

        def bend(name, rotation):
            keys = joints[name]["r"]
            keys[f] = kit.blend_rotation(keys[f], rotation, launch)

        bend("waist", hips)
        bend("chest", euler([-18*arch + 26*snap, 6*tuck, -8*tuck]))
        upper = mul3(joints["chest"]["r"][f], joints["waist"]["r"][f])
        face = mul3(euler([-18 + (PITCH+18)*ramp(f, 114, HIT) + 34*recoil, 0, 0]), tilt)
        bend("head", mul3(face, kit.transpose(upper)))
        for side, sign in (("L", 1), ("R", -1)):
            reach = pulse(f, 109, 14, 16)
            bend("arm1"+side, euler([8*tuck, sign*(34 - 82*reach + 32*snap), sign*(-12 - 46*tuck)]))
            bend("arm2"+side, euler([0, -sign*(14 + 53*tuck), sign*(10+15*reach)]))
            bend("leg1"+side, euler([(-27+sign*47)*(1-arch) - 34*tuck + sign*10, 0, sign*(8+8*arch)]))
            bend("leg2"+side, euler([22 + 74*tuck + (1-arch)*(32-20*sign) + 20*recoil, 0, 0]))
            bend("leg3"+side, euler([40+16*arch, 0, 0]))

        waist = joints["waist"]["t"]
        waist[f] = lerp3(waist[f], [0, 11, 0], launch)
        waist[f][1] -= 2.8*pulse(f, JUMP-2, 4, 3)
        center = [0, 85*leap + 174*leap*(1-leap), -66 + 51*leap + 1.45*min(0, f-JUMP)]
        target = sub3(header(f), scale3(DRIVE, 1.62-.86*compression(f)))
        approach = min(0, f-HIT)
        target = add3(target, [0, -.86*approach - 1.2*max(0, f-RELEASE), 1.85*approach + max(0, f-RELEASE)])
        align = sub3(target, kit.world_point(joints, HEAD, f, BROW))
        joints["root"]["t"][f] = lerp3(center, align, ramp(f, 105, HIT))
    return joints


class NeoTempest(Move):
    slot, act = SLOT, ACT
    HIT, RELEASE = HIT, RELEASE
    FRAMES = RELEASE + tempest.FRAMES - tempest.RELEASE
    frame_ticks = 3
    cast = (("L1", 0, "_at_s0"), ("L2", 0, "_at_s1"), ("L3", 0, "_at_s2"))
    player_cuts = {"L1": range(2, 6), "L2": (0, 1), "L3": (0, 1)}
    CUTS = [("00", 0, 31), ("01", 32, 55), ("02", 56, 76), ("03", 77, 102),
            ("04", 103, 118), ("05", 119, 141), ("06", 142, 165), ("07", 166, FRAMES-1)]
    sky_cuts = (3, 4, 5, 6)
    EFFECTS = {1: (5, 6, 7), 2: (0, 1), 3: sky_cuts, 4: range(1, 6)}
    speedlines = (6, 7)
    hit, release, banner = HIT, RELEASE, 79
    bank, sounds = tempest.BANK, tempest.SOUNDS
    cues = ((0, "draft"), (5, "sweep"), (16, "turn"), (28, "whip"), (36, "plant"),
            (41, "swing"), (PINCH, "thunder"), (48, "lift"), (51, "gale"), (63, "plant"),
            (JUMP, "jump"), (78, "rush"), (89, "turn"), (99, "sweep"), (110, "draft"),
            (119, "whip"), (HIT, "hit"), (HIT+1, "strain"), (RELEASE, "break"),
            (138, "rush"), (153, "sweep"), (169, "whip"))

    def __init__(self):
        self.lead = diver(0)

    def player(self, size, role):
        return diver(size) if role == 0 else partner(size, 2*role-3)

    def ball(self, f):
        if f < PINCH:
            return [0, 2 + .18*pulse(f, 33, 16, 12), 0]
        if f < HIT:
            u = span(f, PINCH+1, HIT)
            a = tau*1.5*u
            radius = 9*sin(pi*u)**2
            return [radius*sin(a), 2 + 85*ease_out(u, 2) + 23*sin(pi*u), radius*cos(a)]
        if f <= RELEASE:
            return header(f)
        t = span(f, RELEASE, self.FRAMES-1)
        return add3(START, [38*sin(pi*t)**2, -77*(1-(1-t)**2.4), 459*t])

    def ball_rotation(self, f):
        if f >= RELEASE:
            return tempest.ball_rotation(tempest.RELEASE + f-RELEASE)
        if f >= HIT:
            return mul3(euler([0, 0, 90*ramp(f, HIT, RELEASE)]), kit.aim(DRIVE))
        return euler([6*f, 21*f, -22*max(0, f-PINCH)])

    def ball_scale(self, f):
        if f > RELEASE:
            return tempest.ball_scale(tempest.RELEASE + f-RELEASE)
        squeeze = .22*pulse(f, PINCH+1, 2, 4)
        flatten = .45*compression(f)
        return [1-squeeze+flatten, 1+squeeze+flatten, 1-flatten]

    def camera(self, f):
        b = self.ball(f)
        if f < 32:
            u = f/32
            a = .95*u - .7
            d = 91-31*u
            return [d*sin(a)*.5, d*(.97-.43*u), d*cos(a)*(.36+.47*u)], [0, 7, 0]
        if f < 56:
            u = span(f, 32, 55)
            eye = [-13+25*u, 6-3*u, 45-16*pulse(f, PINCH, 11, 9)]
            return add3(eye, kit.shake(f, PINCH, 1.9)), [0, 9-3*u+22*ramp(f, PINCH+1, 55), 0]
        hips = kit.world_point(self.lead, ["waist", "root"], min(f, 141))
        if f < 77:
            u = span(f, 56, 76)
            return add3(hips, [-22+27*u, -4-12*u, 33+7*u]), add3(hips, [0, 2+4*u, 0])
        if f < 103:
            u = span(f, 77, 102)
            a = -1.35+1.9*u
            look = lerp3(hips, b, .5)
            return add3(look, [94*sin(a), -41+70*u, 94*cos(a)]), look
        if f < 119:
            u = span(f, 103, 118)
            head = kit.world_point(self.lead, HEAD, f, BROW)
            return add3(head, [26-8*u, 5-13*u, 33-15*u]), add3(head, [0, -1, -4])
        if f < 142:
            u = span(f, 119, 141)
            eye = [-49+10*pulse(f, HIT+2, 8, 10), 91-15*u, 14+22*u]
            look = lerp3([0, 88, -4], b, .91*ramp(f, RELEASE-2, 141))
            return add3(eye, kit.shake(f, HIT, 2.6)), look
        if f < 166:
            u = span(f, 142, 165)
            return add3(b, [53-16*u, 17-27*u, 52-87*u]), add3(b, [0, 0, -12])
        u = span(f, 166, self.FRAMES-1)
        return add3(b, [32-40*u, 9-14*u, 99-47*u]), b

    def roll(self, f):
        return (-14*pulse(f, 31, 31, 16) + 13*pulse(f, JUMP, 13, 11)
                - 24*pulse(f, 96, 19, 16) + 16*pulse(f, HIT, 9, 17) - 13*pulse(f, 156, 15, 14))

    def art(self):
        crosswinds(self)
        sky(self)
        updraft(self)
        flight(self)


def install():
    game = GameData()
    commands = game.load_commands()
    current = commands[SLOT]
    if current["actCode"] != ACT and any(current[k] for k in ("name", "category", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    commands[SLOT] = dict(commands[tempest.SLOT], id=SLOT, name=NAME, actCode=ACT)
    game.save_commands(commands)
    GLYPHS.update({"ネオ・": (301, 0, 50, 0, 29), "テンペスト": (496, 0, 109, 0, 47)})
    lettering(SLOT, NAME, banner_gap=6)


JADE = [(4, 22, 55), (7, 60, 88), (5, 103, 126), (9, 162, 159),
        (56, 217, 183), (148, 248, 212), (227, 255, 226), (255, 255, 255)]
WINDS = ("jade", "sun", "mist")


def texture(name):
    if name in ("tempest", "mist", "sun"):
        return stock_texture(name, "effect3d/eff/eff10969001.pac/01.nsbmd", name, name)
    if name == "jade":
        return storm.texture(name, storm.brush, JADE)
    shader = {"wave": storm.wind_ring, "eye": storm.corona}[name]
    return storm.texture(name, shader, JADE, 64, 64)


def save(fx, make_texture=texture):
    fx.save(make_texture, lambda clips, speed: kit.clip_table(clips, 1/fx.move.frame_ticks))


def crosswinds(move):
    fx = Effect(move, 2, "crosswind")
    pool = fx.part("pool", "wave")
    for i, color in enumerate(WINDS[:2]):
        track = fx.part("wake"+str(i), color, storm.swirl(.48, .23))
        spray = fx.part("shards"+str(i), color, storm.splinters(31+i, 33, .63, 1.1, .17))
        for f in fx.keys:
            pos = orbit(f, 2*i-1)
            radius = dist(pos, [0, 0, 0]) + 5 - 8*ramp(f, 37, PINCH)
            angle = degrees(atan2(pos[2], pos[0])) - 167 + 17*max(0, f-37)
            level = 1-ramp(f, PINCH, 55)
            rot = mul3(euler([0, 0, angle]), euler([77+9*i, 0, 0]))
            track.show(f, [0, 5+i, 0], rot, [radius, radius, 1], 30*level)
            spray.show(f, [0, 5+i, 0], rot, radius, 29*level)
    for f in fx.keys:
        size = 4 + 14*ramp(f, 0, 31) - 13*ramp(f, 31, PINCH) + 32*ramp(f, PINCH, 55)
        pool.show(f, [0, .4, 0], euler([90, -7*f, 0]), size, 28)
    save(fx)


def sky(move):
    fx = Effect(move, 3, "eyewall")
    clouds = fx.part("sky", "tempest", opaque=True)
    rings = [fx.part("bank"+str(i), color, storm.swirl(.71, .19)) for i, color in enumerate(WINDS)]
    rain = fx.part("rain", "mist", storm.splinters(510, 52, .21, .77, .14))
    for f in fx.keys:
        eye, look = move.camera(f)
        depth = dist(eye, look) + 115
        axis = unit(sub3(look, eye))
        shift = [.24*sin(.09*(f-HIT)), .17*sin(.13*(f-HIT)), 0]
        center = add3(eye, scale3(add3(axis, apply3(shift, billboard(look, eye))), depth))
        spin = 2*f + 7*max(0, f-HIT)
        clouds.show(f, center, billboard(look, eye, spin), depth*(1.12-.42*pulse(f, HIT, 15, 13)))
        for i, bank in enumerate(rings):
            radius = (.11+.078*i)*(1-.7*pulse(f, HIT, 14, 10))
            bank.show(f, sub3(center, scale3(axis, 6+3*i)), billboard(look, eye, 2*spin+120*i),
                      depth*radius, 24)
        rain.show(f, add3(look, scale3(axis, 54)), billboard(look, eye, 4*spin),
                  (dist(eye, look)+54)*.7, 27)
    save(fx)


def updraft(move):
    fx = Effect(move, 4, "waterspout")
    flash = fx.part("spark", "sun", storm.starburst(510))
    halo = fx.part("aura", "eye")
    rise = [fx.part("column"+str(i), color, storm.swirl(1.16, .34, 1)) for i, color in enumerate(WINDS)]
    loops = [fx.part("coil"+str(i), color, storm.swirl(.65, .26)) for i, color in enumerate(WINDS)]
    for f in fx.keys:
        b = move.ball(f)
        eye, _ = move.camera(f)
        beat = pulse(f, PINCH, 3, 9) + pulse(f, HIT, 2, 8)
        face = billboard(b, eye, f*8)
        clear = 1-ramp(f, 111, HIT)
        behind = lerp3(eye, b, 1.65)
        flash.show(f, behind, face, 1.65*(4+24*beat), 30*beat)
        halo.show(f, b, face, 4+3*ramp(f, PINCH, 75)*clear+2*beat, 25*clear)
        for i, (column, coil) in enumerate(zip(rise, loops, strict=True)):
            a = f*13 + i*120
            spread = 11+8*ramp(f, PINCH, 93)
            height = 5 + b[1]
            turn = mul3(euler([0, 0, a]), euler([90, 0, 0]))
            column.show(f, [0, 1, 0], turn, [spread, spread, height],
                        29*ramp(f, PINCH-6, PINCH+2)*(1-ramp(f, 99, 108)))
            radius = 3 + 8*pulse(f, 80, 38, 40) + 6*pulse(f, 113, 10, 10)
            coil.show(f, b, billboard(b, eye, a), radius+.8*i, 30*clear)
    save(fx)


def flight(move):
    fx = Effect(move, 1, "downburst")
    shot = storm.Flight(lambda name, paint, mesh=None: fx.part(name, paint["name"], mesh))
    paints = {paint["name"]: paint for paint in shot.textures}
    for f in range(HIT, move.FRAMES):
        b = move.ball(f)
        eye, _ = move.camera(f)
        velocity = sub3(b, move.ball(f-1)) if f > RELEASE else DRIVE
        source = tempest.RELEASE + f-RELEASE
        storm.trail_head(shot.light, move, f, 30)
        shot.show(tempest, f, source, b, eye, velocity, tempest.release_spin(source))
    for f in range(RELEASE-1, RELEASE+15):
        u = span(f, RELEASE-1, RELEASE+14)
        shot.pulse.show(f, header(RELEASE-1), kit.aim(DRIVE), 4+34*u, 30*(1-u*u))
    save(fx, paints.__getitem__)


if __name__ == "__main__":
    install()
    NeoTempest().build()
