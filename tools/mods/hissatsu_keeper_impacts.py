"""Build keeper struggles that precede the matching net impacts."""

from dataclasses import replace
from math import cos, sin, pi

import hissatsu_kit as kit
import tempest_break_art as storm
import zeal_beyond_art as zeal
from actscript.store import Store
from crown_head_art import save
from hissatsu_goals import (GOALS, ZEAL, TEMPEST, INFERNO, BLOOM, BloomFlight, InfernoFlight,
                            ZealHead, impact_timelines, inferno_textures, tapered_tail, trail_texture)
from hissatsu_kit import (DATA, add3, billboard, ease_out, lerp, lerp3, pulse, scale3,
                          shake, smooth, span)
from kaen_ippitsu import Track
from kaen_ippitsu_art import billboard_quad
from nitro import author
from nitro.author import euler, mul3

CONTACT, BREAK, END = 10, 53, 65
FIELD_OFFSET = {ZEAL: 72, TEMPEST: 72, INFERNO: 0, BLOOM: 250}
CUES = {
    ZEAL: [(0,"rush"), (8,"whip"), (CONTACT*2-1,"kick"), (26,"strain"),
           (34,"heart"), (43,"snarl"), (60,"heart"), (73,"surge"),
           (87,"heart"), (97,"draw"), (BREAK*2,"break"), (113,"flight")],
    TEMPEST: [(0,"sweep"), (14,"swing"), (CONTACT*2,"hit"), (23,"gale"),
              (42,"turn"), (61,"volley"), (75,"draft"), (88,"sweep"),
              (100,"whip"), (BREAK*2,"break"), (112,"rush")],
    INFERNO: [(0,"fire_ignite"), (11,"cmd_snap"), (CONTACT*2,"kick_smash"),
              (25,"lion_roar"), (40,"elec_surge"), (58,"thunder_crack"),
              (65,"fire_ignite"), (84,"elec_surge"), (98,"thunder_crack"),
              (BREAK*2,"elec_shock"), (111,"shot_roar")],
    BLOOM: [(0,"spin"), (8,"release"), (CONTACT*2,"kick1"), (27,"freeze"),
            (39,"groan"), (55,"surge"), (64,"rupture"), (78,"curse"),
            (93,"lift"), (BREAK*2,"kick2"), (110,"release"), (127,"surge"), (139,"spin")],
}


def source_frame(goal, f):
    # Follow the chain keeper's gloves through contact, then vary the timing of the slide.
    beats = {ZEAL: (15, 21, 33), TEMPEST: (19, 28, 38), INFERNO: (21, 24, 40), BLOOM: (16, 26, 31)}[goal]
    times = [(0, 2), (CONTACT, 13), (19, beats[0]), (31, beats[1]), (42, beats[2]), (BREAK, 46), (END, 55)]
    for (a,x), (b,y) in zip(times, times[1:]):
        if a <= f <= b:
            return lerp(x, y, span(f, a, b))


def resample(path, clock):
    def channel(values, blend=lerp3):
        if not values:
            return None
        return [blend(values[int(t)], values[min(int(t)+1,55)], t-int(t)) for t in clock]
    joints = kit.api.motion_json(path)["anims"][0]["joints"]
    return [dict(t=channel(j["t"]), r=channel(j["r"],kit.blend_rotation), s=channel(j["s"])) for j in joints]


def displacement(goal, f):
    push = smooth(span(f, CONTACT+2, BREAK))
    launch = ease_out(span(f, BREAK, END), 2)
    if goal == ZEAL:
        return [0, 0, FIELD_OFFSET[goal]-3*pulse(f, 33, 6, 9)]
    if goal == TEMPEST:
        return [5*sin(2*pi*push)*push, 6*push, FIELD_OFFSET[goal]]
    if goal == BLOOM:
        return [3*sin(2*pi*push), 4*push, FIELD_OFFSET[goal]-4*pulse(f, 31, 4, 8)]
    return [-4*push, 1.6*pulse(f, 19, 7, 9)+3*launch, -3*pulse(f, 36, 4, 7)]


def spin(goal, f):
    t = ease_out(span(f, BREAK-1, END), 2)
    if goal == TEMPEST:
        return euler([0, -50*t, 205*t])
    if goal == INFERNO:
        return euler([-65*t, 0, -49*t])
    if goal == BLOOM:
        return euler([-42*t, 25*t, 82*t])
    return euler([32*t, 0, 0])


def camera(goal, f, ball):
    wind = smooth(span(f, CONTACT-3, CONTACT))
    struggle = smooth(span(f, CONTACT, BREAK))
    exit_shot = ease_out(span(f, BREAK, END), 2)
    start, close, pull = {
        ZEAL: ([-32, -6, 22], [-28, 1, 5], [-56, -7, 23]),
        TEMPEST: ([36, 6, 17], [31, -6, 15], [58, -5, 18]),
        BLOOM: ([-81, 7, 8], [-89, -3, -15], [-105, 12, -68]),
        INFERNO: ([-43, -6, -9], [-39, 10, -16], [-60, 7, 15]),
    }[goal]
    offset = FIELD_OFFSET[goal]
    hold = [ball[0], ball[1], min(-421+offset,ball[2])-4]
    if goal == BLOOM:
        hold[2] += 29-13*struggle+31*exit_shot
        hold[1] += 2
    anchor = lerp3([0, 11, -429+offset], hold, wind)
    if f > BREAK and goal != BLOOM:
        anchor = lerp3(add3([0,12,-489], displacement(goal,BREAK)), [0,19,-539+offset], exit_shot)
    angle = lerp3(lerp3(start,close,struggle),pull,exit_shot)
    angle = scale3(angle, 1+.17*pulse(f, CONTACT+1, 2, 5))
    if goal == TEMPEST:
        angle[2] -= 20*sin(pi*struggle)
    shock = add3(shake(f, CONTACT, 3.1, 2.6), shake(f, BREAK, 3.5, 4))
    return add3(anchor,angle), add3(anchor,shock)


class KeeperImpact:
    EFFECTS = {1: [0]}

    def __init__(self, goal):
        self.goal = goal
        self.frames = range(goal.keeper_end+1)
        self.CUTS = [("00", 0, goal.keeper_end)]
        self.pack = replace(goal, code=goal.code+10).pack
        self.parts = []
        self.scroll = {}
        self.clock = [source_frame(goal, min(f, END)) for f in self.frames]
        self.ball = resample("model/pac/bal_pac/bal10000201.pac/02.nsbca", self.clock)
        self.path = self.ball[2]["t"]
        for f in self.frames:
            self.path[f] = add3(self.path[f], displacement(goal,f))
            if f > BREAK:
                u = span(f, BREAK, goal.keeper_end)
                x = 8 if goal==TEMPEST else -8
                height = {ZEAL: 14, TEMPEST: 24, INFERNO: 6, BLOOM: 19}[goal]
                if goal == INFERNO:
                    self.path[f] = lerp3(self.path[BREAK], [x, height, -638], u)
                elif goal == BLOOM:
                    self.path[f] = lerp3(self.path[BREAK], [x, height, -484], u*(1.2-.2*u))
                    self.ball[2]["r"][f] = mul3(euler([59*(f-BREAK), 0, 0]), self.ball[2]["r"][f])
                else:
                    self.path[f] = lerp3(self.path[BREAK], [x, height, -500], u*(1.6-.6*u))

    def clips(self, suffix, cuts=None):
        cuts = self.CUTS if cuts is None else cuts
        return kit.clip_table([(n+suffix,a,b) for n,a,b in cuts], .5)

    def motion(self):
        def pack(folder, prefix, slot, suffix, joints):
            data = author.build_nsbca(prefix, len(self.frames), joints)
            self.pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", self.clips(suffix)),
                                            ("02.nsbca", data), ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])
        for size in range(3):
            joints = resample(f"model/char/pcm/pcm1000020{size}.pac/02.nsbca", self.clock)
            waist = joints[2]
            for f in self.frames:
                waist["t"][f] = add3(waist["t"][f], displacement(self.goal,f))
                if f > BREAK:
                    u = span(f, BREAK, END)
                    if self.goal == BLOOM:
                        lift = 44*sin(pi*span(f, BREAK, BREAK+23))
                        offset = [-76*ease_out(u, 2), lift, -92*ease_out(u, 2.2)]
                    else:
                        side = -1 if self.goal == TEMPEST else 1
                        arc = {ZEAL: 11, TEMPEST: 14, INFERNO: 16}[self.goal]
                        offset = [side*11*ease_out(u), arc*sin(pi*u), -49*ease_out(u,2.6)]
                    waist["t"][f] = add3(waist["t"][BREAK], offset)
                waist["r"][f] = mul3(waist["r"][f], spin(self.goal, f))
            pack("model/char/pcm", "pcm", size, "_df_s0", joints)
        pack("model/pac/bal_pac", "bal", 1, "_bl", self.ball)
        rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
        lean = {ZEAL: -9, TEMPEST: 28, INFERNO: -18, BLOOM: 14}[self.goal]
        data = kit.camera_nsbca(kit.node_list(rig), self.CUTS, lambda f: camera(self.goal,f,self.path[f]),
                                lambda f: lean*cos(pi*f/BREAK), orient_eye=True)
        self.pack("model/pac/cmr", "cmr", 0, [("00.nsbmd",(DATA/rig).read_bytes()),
                                             ("01.nsbca",data), ("02.ctb",self.clips("_cm"))])

    def part(self, name, texture, mesh=None):
        track = Track(name, len(self.frames), 30)
        self.parts.append((track, texture, mesh or billboard_quad(1,1)))
        return track

    def effects(self):
        if self.goal == ZEAL:
            head = ZealHead(self)
            trail, ring, sparks = [zeal.texture(name) for name in ("jet", "pulse", "point")]
            bands = [zeal.texture("current"), zeal.texture("flow")]
        elif self.goal == TEMPEST:
            glow = self.part("glow", storm.texture("core", storm.corona, storm.ICE, 64,64))
            trail = storm.texture("wind", storm.brush, storm.ICE)
            ring = storm.texture("wave", storm.wind_ring, storm.ICE, 64,64)
            sparks = storm.texture("sun", storm.brush, storm.GOLD)
            bands = [trail, sparks, trail]
        elif self.goal == BLOOM:
            flowers = BloomFlight(self, keeper=True)
            ring, sparks = flowers.ring, flowers.spark
        else:
            paint = inferno_textures()
            ring, sparks = paint["elec_ring"], paint["ki_ember"]
            inferno = InfernoFlight(self, paint)
        if self.goal in (ZEAL, TEMPEST):
            beam = self.part("beam", trail_texture(trail), tapered_tail())
            curls = [self.part(f"curl{i}", trail_texture(tex), storm.swirl(1.45 if self.goal==TEMPEST else .69,.42,4))
                     for i,tex in enumerate(bands)]
        press = self.part("hands", ring)
        blast = self.part("burst", sparks, storm.starburst(self.goal.command))
        waves = [self.part(f"pulse{i}", ring) for i in range(3)]
        spray = self.part("spray", sparks, zeal.spray(self.goal.command, 34, True))
        for f,b in enumerate(self.path):
            eye, _ = camera(self.goal,f,b)
            flight = kit.unit(lerp3([0,0,-1], kit.unit(kit.sub3(self.path[-1], self.path[BREAK])),
                                     smooth(span(f, BREAK-1, BREAK+3))))
            direction = kit.aim(flight)
            clash = pulse(f, CONTACT, 2, 9)
            resist = smooth(span(f, CONTACT-2, CONTACT+3))*(1-smooth(span(f, BREAK-2, BREAK+2)))
            rupture = pulse(f, BREAK, 3, 9)
            beat = max(clash, rupture)
            force = sin(.52*f)**2
            length = 62-31*resist+4*force-13*smooth(span(f, BREAK, BREAK+8))
            if self.goal == INFERNO:
                spread = 1-.5*resist+.08*beat+.035*force
                inferno.show(f, b, eye, flight, 1-.57*resist, spread, .77-.3*resist+.08*beat)
            elif self.goal == BLOOM:
                gap = 4*smooth(span(f, CONTACT-3, CONTACT))*(1-smooth(span(f, BREAK, BREAK+4)))
                flowers.show(f, b, eye, flight, 1-.31*resist, beat, gap)
            else:
                behind = kit.sub3(b, scale3(flight, length))
                beam.show(f, lerp3(b,behind,.5), kit.ribbon(behind,b,eye), [8+4*beat, length*.5, 1], 28)
                if self.goal == ZEAL:
                    stretch = max(1, *self.ball[-1]["s"][f][:2])+.55*resist
                    head.show(f, b, eye, .53*resist, beat, stretch)
                else:
                    glow.show(f,b,billboard(b,eye, f*13), 5+force+5*beat, 30)
                for i,tr in enumerate(curls):
                    radius = (11 if self.goal==TEMPEST else 6)+4*beat+force
                    tr.show(f,b,mul3(euler([0,0,19*f+360*i/len(curls)]),direction),[radius,radius,length*.22],29)
            palm = add3(self.path[min(f, BREAK)], [0,0,-2.6])
            press.show(f,palm,euler([0,0,f*11]), 6+1.4*force+4*beat, 29*resist)
            for start,tr in zip((CONTACT,31,BREAK), waves):
                u = span(f, start, start+13)
                tr.show(f,palm,euler([10,15,f*5]),4+19*ease_out(u,2),30*sin(pi*u)**.6)
            center = self.path[CONTACT if f < 31 else BREAK]
            blast.show(f,center,billboard(center,eye,2*f),6+22*beat,30*beat)
            u = span(f,BREAK-1,END)
            spray.show(f,center,billboard(center,eye), 4+30*ease_out(u), 30*sin(pi*u)**.45)
        textures = {t["name"]:t for _,t,_ in self.parts}
        save(self,1,"struggle",list(textures.values()), self.parts, self.scroll)


def special_impacts(basic_save=False):
    selector = "op_400b()"
    setup = ""
    if basic_save:
        selector = "L18"
        setup = """    set &L18, 0
    if eq(op_400d(), 0) {
        set &L18, op_400b()
    }
"""
    cases = []
    for goal in GOALS:
        cases.extend([f"        case 2, {goal.command}", "        fade_out 1", f"        op_304a {goal.code+10}",
                      f'        load_se_bank 2, "{goal.bank}"'])
        cases.append(f"        set &L4, {goal.command}")
        cases.append("        break 2")
    return setup + f"""    set &L4, 0
    switch {selector} {{
""" + "\n".join(cases) + f"""
    }}
    if ne(L4, 0) {{
        if eq(op_4003(op_4009()), 1) {{
            set &L1, op_401b(2)
        }}
        else 2 {{
            set &L1, op_401b(1)
        }}
        op_3047
        if eq(op_4003(L1), 2) {{
            op_3074 5
        }}
        create_player L1, 0, 1
        load_player_motion L1, 0
        set_player_pos L1, 0, 0.0, 0.0, 0.0
        wait_chars_loaded &
        load_ball 0, 1
        load_ball_motion 0
        set_ball_pos 0, 0.0, 0.0, 0.0
        load_effect 1, 1
        set_effect_pos 1, 0.0, 0.0, 0.0
        fade_in 1 &
{impact_timelines(CUES, keeper=True)}
        free_player L1, 0
        free_ball 0
        free_effect 1
        op_304c
        return 0
    }}
"""


def main():
    for goal in GOALS:
        scene = KeeperImpact(goal)
        scene.motion()
        scene.effects()
    store = Store()
    header, body = store.source(100001).split("\n", 1)
    if body.startswith("    set &L4, 0\n"):
        body = body.split("        return 0\n    }\n", 1)[1]
    store.save(100001, header+"\n"+special_impacts()+body)
    for code in (21000, 21010):
        source = store.source(code)
        start = source.find("    set &L18, 0\n")
        end = source.index("    fade_out 1\n    if ne(L16, 1)")
        store.save(code, source[:end if start < 0 else start]+special_impacts(True)+source[end:])


if __name__ == "__main__":
    main()
