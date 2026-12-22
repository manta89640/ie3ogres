"""Generate the three shot-specific finishes for the animated goal nets."""

from dataclasses import dataclass
from math import cos, pi, sin, tau

import hissatsu_kit as kit
import kaen_ippitsu_art as fire
import raion
import raiou_inferno_art as inferno
import tempest_break_art as storm
import zeal_beyond_art as zeal
from actscript.store import Store
from crown_head_art import save
from hissatsu_kit import (DATA, add3, billboard, ease_out, lerp3, pulse, scale3,
                          smooth, span, sub3, unit)
from kaen_ippitsu import Track
from nitro import author
from nitro.author import euler, mul3

NET = 27
HIT = NET + 5
END = NET + 32
FRAMES = range(END + 1)


@dataclass(frozen=True)
class Goal:
    command: int
    code: int
    net: int
    bank: str
    cues: tuple

    def pack(self, folder, prefix, slot, files):
        root = DATA / folder
        code = self.code * 100 + slot
        name = f"{prefix}{code}.pac"
        kit.write_pac(root / name, files)
        kit.add_pack_entries(root / "pack.json", [{"code": code, "file": name}])

    CUTS = [("00", 0, END)]
    EFFECTS = {1: [0]}

    @staticmethod
    def clips(suffix, cuts=CUTS):
        return kit.clip_table([(name + suffix, a, b) for name, a, b in cuts], .5)


ZEAL = Goal(492, 120010, 3, "3D_9730", (22, 15, 21, 10))
TEMPEST = Goal(496, 120011, 2, "3D_9690", (10, 11, 6, 7))
INFERNO = Goal(487, 120012, 4, "3D_9780", (9, 2, 8, 5))
GOALS = (ZEAL, TEMPEST, INFERNO)


def ball_path(goal):
    # Sample the matching goal00 at the net's native speed from the instant the net starts.
    variant = {3: 0, 4: 1, 2: 2}[goal.net]
    path = f"model/pac/bal_pac/bal12000{variant}00.pac/02.nsbca"
    recoil = kit.api.motion_json(path)["anims"][0]["joints"][1]["t"]
    positions = []
    for f in FRAMES:
        if f >= NET:
            index = min(20, 1 + (f - NET) * 2 * 1229/4096)
            i = int(index)
            positions.append(lerp3(recoil[i], recoil[min(i+1, 20)], index-i))
            continue
        u = (NET-f)/NET
        depth = (NET-f)*(5.25-1.25*u)
        if goal == ZEAL:
            offset = [-.105*depth, .067*depth, -depth]
        elif goal == TEMPEST:
            a = tau*u
            offset = [19*u*sin(a), -14*u+7*u*(cos(a)-1), -depth]
        else:
            offset = [depth*.18, depth*(.31+.15*u), -depth]
        positions.append(add3(recoil[1], offset))
    return positions


def camera(goal, positions, f):
    b = positions[f]
    u = smooth(span(f, 2, NET))
    v = ease_out(span(f, NET, HIT+3), 2)
    w = smooth(span(f, HIT+1, END))
    if goal == ZEAL:
        start, swing, pull, finish = [10, -4, 21], [35, 4, -8], [32, 6, 6], [17, -3, 2]
    elif goal == TEMPEST:
        start, swing, pull, finish = [-19, 9, 20], [-38, -12, -12], [-31, -9, 3], [-14, -6, 8]
    else:
        start, swing, pull, finish = [7, -13, 24], [33, 9, -8], [32, 11, 7], [15, 5, 9]
    offset = lerp3(lerp3(start, swing, u), lerp3(pull, finish, w), v)
    eye = add3(b, offset)
    look = add3(b, [0, 0, -2 + 8*u - 9*v + w])
    return eye, add3(look, kit.shake(f, HIT, 2.1, 3.3, 12))


def roll(goal, f):
    lean = {ZEAL: -12, TEMPEST: 31, INFERNO: -24}[goal]
    return lean*cos(pi*span(f, 0, HIT))*(1-smooth(span(f, NET, END))) + 5*pulse(f, HIT, 2, 8)


def motion(goal, positions):
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    data = kit.camera_nsbca(kit.node_list(rig), goal.CUTS, lambda f: camera(goal, positions, f),
                            lambda f: roll(goal, f), orient_eye=True)
    goal.pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA / rig).read_bytes()),
                                         ("01.nsbca", data), ("02.ctb", goal.clips("_cm"))])
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    tracks = {n["name"]: dict(t=[n["t"]]*len(FRAMES), r=[n["r"]]*len(FRAMES)) for n in nodes}
    tracks["waist"]["t"] = positions
    spins, squash = [], []
    angle = 0
    for f in FRAMES:
        angle += 58 - 45*ease_out(span(f, HIT, END))
        spins.append(euler([angle, angle*.43 if goal == TEMPEST else angle*.11, 0]))
        crush = pulse(f, HIT, 2, 5)
        squash.append([1+.2*crush, 1+.2*crush, 1-.34*crush+.4*pulse(f, NET, 10, 3)])
    tracks["waist"]["r"] = spins
    tracks["add"]["s"] = squash
    data = author.build_nsbca("goal", len(FRAMES), list(tracks.values()))
    goal.pack("model/pac/bal_pac", "bal", 1, [("00.bin", b""), ("01.ctb", goal.clips("_bl")),
                                             ("02.nsbca", data), ("03.bin", b""),
                                             ("04.bin", b""), ("05.bin", b"")])


class Finish:
    def __init__(self, goal, positions):
        self.goal = goal
        self.parts = []
        self.positions = positions

    def part(self, name, texture, mesh=None):
        track = Track(name, len(FRAMES), 30)
        self.parts.append((track, texture, mesh or fire.billboard_quad(1, 1)))
        return track

    def frames(self):
        for f, pos in enumerate(self.positions):
            eye, _ = camera(self.goal, self.positions, f)
            head = min(NET, f)
            axis = unit(sub3(self.positions[head+1], self.positions[max(0, head-3)]))
            yield f, pos, eye, axis, 1-smooth(span(f, HIT-1, HIT+8)), pulse(f, HIT, 2, 9)

    def write(self):
        textures = {tex["name"]: tex for _, tex, _ in self.parts}
        save(self.goal, 1, "goal", list(textures.values()), self.parts)


def red_shift(fx):
    tail = fx.part("comet", zeal.texture("jet"))
    core = fx.part("redSun", zeal.texture("blaze"))
    streak = fx.part("star", zeal.texture("glow"))
    coils = [fx.part(f"coil{i}", zeal.texture("current"), storm.swirl(1.3, .38, 6)) for i in range(2)]
    cross = [fx.part(f"cross{i}", zeal.texture("flow")) for i in range(2)]
    waves = [fx.part(f"wave{i}", zeal.texture("pulse")) for i in range(2)]
    sparks = fx.part("embers", zeal.texture("point"), zeal.spray(492, 50, True))
    for f, b, eye, axis, run, hit in fx.frames():
        back = sub3(b, scale3(axis, 46))
        tail.show(f, lerp3(b, back, .46*run), kit.ribbon(back, b, eye), [10, 26*run, 1], 30*run)
        for i, tr in enumerate(coils):
            rot = mul3(euler([0, 0, 19*f+180*i]), kit.aim(axis))
            tr.show(f, b, rot, [6+hit*4, 6+hit*4, 8*run], 29*run)
        front = add3(b, scale3(unit(sub3(eye, b)), 2.3))
        burn = 1-smooth(span(f, HIT+3, END-4))
        core.show(f, front, billboard(b, eye, f*13), 6+cos(f*.8)+5*hit, 22*burn)
        streak.show(f, front, billboard(b, eye), [13+12*hit, .65+hit, 1], 19*burn)
        for i, tr in enumerate(cross):
            u = ease_out(span(f, HIT-1, HIT+13))
            tr.show(f, front, billboard(b, eye, (1-2*i)*(37+15*u)), [2.7, 27*u, 1], 30*pulse(f, HIT+3, 4, 12))
            t = span(f, HIT-1+i*6, HIT+14+i*6)
            waves[i].show(f, b, billboard(b, eye, 9*f), 3+21*ease_out(t, 2), 30*sin(pi*t)**.6)
        t = span(f, HIT, END)
        sparks.show(f, b, billboard(b, eye, f), 3+24*ease_out(t, 2), 30*sin(pi*t)**.5)


def vortex(fx):
    ice = storm.texture("ice", storm.brush, storm.ICE)
    gold = storm.texture("gold", storm.brush, storm.GOLD)
    cloud = storm.texture("cloud", storm.wall_cloud, storm.STORM, 64, 64)
    halo = fx.part("halo", storm.texture("rim", storm.corona, storm.ICE, 64, 64))
    clouds = [fx.part(f"sky{i}", cloud) for i in range(2)]
    bands = [fx.part(f"band{i}", tex, storm.swirl(1.52, .42, 4)) for i, tex in enumerate((ice, gold, ice))]
    jets = fx.part("gust", ice, storm.jetstream(1))
    bolts = fx.part("fork", ice, storm.lightning(2))
    flecks = [fx.part(f"spray{i}", tex, storm.splinters(i, 35, .35, .98, .17))
              for i, tex in enumerate((gold, ice))]
    for f, b, eye, axis, run, hit in fx.frames():
        t = span(f, HIT, END)
        twist = f*21-235*t*t
        face = billboard(b, eye, twist)
        halo.show(f, b, face, 4+6*hit, 30*(1-t))
        for i, tr in enumerate(clouds):
            pos = sub3(b, scale3(axis, (4+i*11)*run))
            tr.show(f, pos, billboard(pos, eye, twist*.34+90*i), 10+7*i+9*hit, 27*(1-t)**2)
        rot = mul3(euler([0, 0, twist]), kit.aim(axis))
        jets.show(f, b, rot, [.8, .8, run], 29*run)
        for i, tr in enumerate(bands):
            facing = kit.blend_rotation(kit.aim(axis), billboard(b, eye), smooth(span(f, HIT-2, HIT+8)))
            radius = 12+9*ease_out(t)
            tr.show(f, b, mul3(euler([0, 0, twist+120*i]), facing),
                    [radius, radius, 11*run+.35], 30*(1-smooth(t)))
        bolts.show(f, b, rot, [.7, .7, .85*run], (18+12*cos(f*2))*run)
        for i, tr in enumerate(flecks):
            tr.show(f, b, billboard(b, eye, twist*.72+i*72), 4+18*ease_out(t, 2), 30*sin(pi*t)**.55)


def wildfire(fx):
    paint = {tex["name"]: tex for tex in inferno.make_vfx_textures()}
    bolt = paint["elec_bolt_a"]
    plasma = fx.part("plasma", paint["ri_plasma"])
    flare = fx.part("flare", paint["ri_flare"])
    flames = [fx.part(f"trail{i}", paint[tex]) for i, tex in enumerate(("ki_rib_or", "ki_rib_sc", "ki_ip_red"))]
    cage = fx.part("cage", bolt, raion.bolt_cage_mesh(8, 5, 5, 9, 3.6, 7.7))
    forks = [fx.part(f"arc{i}", bolt, raion.burst_star_mesh(7, 3, 23, 5, i*.54)) for i in range(2)]
    claws = [fx.part(f"claw{i}", paint["ki_ip_red"]) for i in range(3)]
    rays = fx.part("rays", paint["ki_ember"], storm.starburst(487))
    sparks = fx.part("sparks", paint["ki_ember"], zeal.spray(487, 44))
    for f, b, eye, axis, run, hit in fx.frames():
        t = span(f, HIT, END)
        face = billboard(b, eye)
        for i, tr in enumerate(flames, -1):
            back = add3(sub3(b, scale3(axis, 49)), [i*9, i*7+3*sin(f*.53+i), 0])
            tr.show(f, lerp3(b, back, .47*run), kit.ribbon(back, b, eye), [9, 27*run, 1], 30*run)
        flare.show(f, b, billboard(b, eye, 5*f), 10+9*hit, 30*(1-t))
        plasma.show(f, b, billboard(b, eye, f*19), 6+hit*6+sin(f*1.4), 30*(1-t))
        cage.show(f, b, mul3(euler([0, 0, f*28]), kit.aim(axis)), 1+hit, 30*(1-t)**2)
        for i, tr in enumerate(forks):
            rot = mul3(euler([87, 0, i*120+4*f]), face)
            tr.show(f, b, rot, .57+.48*hit, (22+8*cos(f*1.9+i*pi))*(1-smooth(t*1.4)))
        for i, tr in enumerate(claws, -1):
            u = span(f, HIT+1+i, HIT+17+i)
            slash = billboard(b, eye, -42)
            pos = add3(b, add3(scale3(slash[:3], i*3.5), scale3(slash[3:6], 6-11*ease_out(u))))
            tr.show(f, pos, slash, [1.35, 11*ease_out(u*2), 1], 30*sin(pi*u)**.6)
        rays.show(f, b, face, 5+19*ease_out(t*2), 30*hit)
        sparks.show(f, add3(b, [0, 10*t*t, 0]), face, 3+16*ease_out(t), 30*sin(pi*t)**.5)


def special_goals():
    cases = []
    for g in GOALS:
        cases.extend([f"        case 2, {g.command}", "        fade_out 1", f"        op_304a {g.code}",
                      f'        load_se_bank 2, "{g.bank}"', f"        set &L3, {g.net}"])
        cases.extend(f"        set &L{i}, {cue}" for i, cue in enumerate(g.cues, 4))
        cases.append("        break 2")
    return """    set &L3, 0
    switch op_400b() {
""" + "\n".join(cases) + f"""
    }}
    if ne(L3, 0) {{
        op_3047
        if eq(op_4025(), 1) {{
            op_3056 2, L3
        }}
        else 2 {{
            op_3056 1, L3
        }}
        load_ball 0, 1
        load_ball_motion 0
        set_ball_pos 0, 0.0, 0.0, 0.0
        op_3081 0, 0
        load_effect 1, 1
        set_effect_pos 1, 0.0, 0.0, 0.0
        fade_in 1 &
        timeline 0 {{
            at_frame 0 {{
                play_ball_clip 0, "00_bl" &
                play_effect_clip 1, "00_ef", 2 &
                op_3048 "00_cm" &
                play_se 2, L4 &
            }}
            at_frame {NET*2-14} {{
                play_se 2, L5 &
            }}
            at_frame {NET*2} {{
                op_3043 16, "goal00" &
            }}
            at_frame {HIT*2-3} {{
                play_se 2, L6 &
            }}
            at_frame {HIT*2+8} {{
                play_se 2, L7 &
                stop_bgm 0, 0, 1500 &
            }}
            at_frame {END*2-10} {{
                fade_out 1
            }}
        }}
        free_ball 0
        free_effect 1
        op_304c
        return 0
    }}
"""


def main():
    for goal, animate in zip(GOALS, (red_shift, vortex, wildfire), strict=True):
        positions = ball_path(goal)
        motion(goal, positions)
        fx = Finish(goal, positions)
        animate(fx)
        fx.write()
    store = Store()
    for code in (120000, 120001, 120002):
        header, body = store.source(code).split("\n", 1)
        if body.startswith("    set &L3, 0\n"):
            body = body.split("        return 0\n    }\n", 1)[1]
        store.save(code, header + "\n" + special_goals() + body)


if __name__ == "__main__":
    main()
