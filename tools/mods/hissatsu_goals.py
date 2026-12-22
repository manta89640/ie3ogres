"""Generate shot-specific finishes for the animated goal nets."""

from dataclasses import dataclass
from math import cos, dist, pi, sin, tau
from random import Random

import death_bloom as bloom
import death_bloom_art as nightshade
import hissatsu_kit as kit
import kaen_ippitsu_art as fire
import raion_art as lightning
import raiou_inferno as raiou
import raiou_inferno_art as inferno
import tempest_break
import tempest_break_art as storm
import zeal_beyond
import zeal_beyond_art as zeal
from actscript.store import Store
from crown_head_art import save
from effects import nsbta
from hissatsu_kit import (DATA, add3, billboard, ease_out, lerp3, pulse, scale3,
                          smooth, span, sub3, unit)
from kaen_ippitsu import Track
from nitro import author
from nitro.author import ctb, euler, mul3, nsbca

NET = 11
BLOOM_CONTACT = NET+2
NET_SPEED = 1229/4096
HIT = NET + 5
RELEASES = (HIT, HIT+18, HIT+43)
END = HIT + 59
FRAMES = range(END + 1)


@dataclass(frozen=True)
class Goal:
    command: int
    code: int
    net: int
    bank: str
    sounds: tuple
    keeper_end: int = 65

    @property
    def variant(self):
        return {3: 0, 4: 1, 2: 2}[self.net]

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


ZEAL = Goal(492, 120010, 3, zeal_beyond.BANK, tuple(sound[0] for sound in zeal_beyond.SOUNDS))
TEMPEST = Goal(496, 120011, 2, tempest_break.BANK, tuple(sound[0] for sound in tempest_break.SOUNDS))
INFERNO = Goal(487, 120012, 4, inferno.SOUND_BANK, tuple(inferno.SOUND_INDEX))
BLOOM = Goal(bloom.SLOT, 120013, 3, bloom.SOUND_BANK, tuple(bloom.SOUND_INDEX), keeper_end=79)
GOALS = (ZEAL, TEMPEST, INFERNO, BLOOM)


def bloom_net_strain(rate):
    noise = Random(BLOOM.command)
    spin = tone = twang = rumble = rasp = strand = drift = 0
    fade = END-5
    samples = []
    for i in range(round(rate*(fade-BLOOM_CONTACT)/30)):
        f = BLOOM_CONTACT+30*i/rate
        load = max(pulse(f, beat+1, 7, 10) for beat in RELEASES)
        drive = 1-smooth(span(f, HIT, END))
        gain = smooth(span(f, BLOOM_CONTACT, HIT+2))*(1-smooth(span(f, RELEASES[-1]+2, fade)))
        spin += tau*(3.2+4.7*drive+3.4*load)/rate
        hiss = noise.uniform(-1, 1)
        drift += .002*(hiss-drift)
        rumble += .035*(hiss-rumble)
        resonance = tau*(330+165*drive+90*load+42*sin(spin))/rate
        rasp += resonance*(hiss-strand-.21*rasp)
        strand += resonance*rasp
        tone += tau*(83+34*drive+30*load+300*drift)/rate
        twang += tau*(480+85*load+50*drive+980*drift+32*sin(spin))/rate
        rub = (1+.36*sin(spin)+.14*sin(2*spin))*(rumble+.2*rasp)
        creak = sin(tone)+.38*sin(2*tone+.8*sin(spin))+.19*sin(3*tone)
        tension = 12300*rub+1650*creak+680*load*sin(twang)+420*hiss*(1+.58*sin(spin))
        samples.append(gain*(.5+.22*drive+.48*load)*tension)
    return samples


BLOOM_NET_BANK = "3D_9911"
BLOOM_NET_MIXES = [
    ("flight", [("3D_3290", 0, 0, .53, .91, 380, "trim"), ("3D_4450", 3, 0, .56, 1.2, 360, "up")]),
    ("spin", [("3D_3450", 3, 0, .46, 1.23, 245, "up"), ("3D_3290", 0, 8, .25, 1.46, 116, "trim"),
              ("3D_3290", 0, 98, .29, 1.68, 121, "trim")]),
    ("snap", [("3D_4050", 1, 0, .32, 1.08, 160, "trim"), ("3D_019", 51, 20, .68, 1.1, 210, "trim"),
              ("3D_1490", 10, 48, .64, .76, 460, "trim"), ("3D_2680", 5, 0, .27, .85, 410, "trim"),
              ("3D_3290", 0, 69, .14, .73, 490, "trim"), bloom_net_strain]),
]


def impact_audio(goal, keeper=False):
    if goal == BLOOM and not keeper:
        return BLOOM_NET_BANK, tuple(name for name, _ in BLOOM_NET_MIXES)
    return goal.bank, goal.sounds


NET_CUES = {
    ZEAL: [(0,"pass"), (10,"heart"), (NET*2-1,"kick"), (HIT*2,"break"),
           (42,"roar"), (57,"heart"), (67,"cross"), (81,"fold"),
           (96,"heart"), (108,"draw"), (118,"final")],
    TEMPEST: [(0,"rush"), (14,"whip"), (NET*2,"volley"), (HIT*2+3,"gale"),
              (53,"turn"), (68,"thunder"), (88,"sweep"), (103,"turn"),
              (117,"break"), (130,"draft")],
    INFERNO: [(0,"shot_roar"), (8,"elec_surge"), (NET*2,"kick_smash"),
              (HIT*2,"elec_shock"), (48,"fire_ignite"), (64,"thunder_crack"),
              (73,"elec_surge"), (92,"lion_roar"), (111,"thunder_crack"),
              (118,"elec_shock"), (129,"fire_ignite")],
    BLOOM: [(0,"flight"), (11,"spin"), (BLOOM_CONTACT*2,"snap")],
}


def impact_timelines(cues, keeper=False):
    lines = ["        switch L4 {"]
    for goal, sequence in cues.items():
        start = ['play_ball_clip 0, "00_bl"', 'play_effect_clip 1, "00_ef", 2', 'op_3048 "00_cm"']
        end = goal.keeper_end if keeper else END
        events = {0: start, end*2-10: ["fade_out 1"]}
        if keeper:
            start.insert(0, 'play_player_clip L1, 0, "00_df_s0"')
        else:
            clip = "goal00" if goal == INFERNO else "pressure"
            events[NET*2] = [f'op_3043 16, "{clip}"']
            events[HIT*2+8] = ["stop_bgm 0, 0, 1500"]
        _, sounds = impact_audio(goal, keeper)
        for tick, name in sequence:
            cue = sounds.index(name)+1
            events.setdefault(tick, []).append(f"play_se 2, {cue}")
        lines.extend([f"            case 3, {goal.command}", "            timeline 0 {"])
        for tick, actions in sorted(events.items()):
            lines.append(f"                at_frame {tick} {{")
            for action in actions:
                suffix = "" if action == "fade_out 1" else " &"
                lines.append(f"                    {action}{suffix}")
            lines.append("                }")
        lines.extend(["            }", "            break 3"])
    return "\n".join(lines+["        }"])


def net_frame(f):
    return 1 + max(0, f-NET)*2*NET_SPEED


def net_motion(variant):
    return f"model/pac/gol_pac/gol12000{variant}0{variant}.pac"


def tension(variant, key):
    f = NET+(key-1)/(2*NET_SPEED)
    t = f-HIT
    if t <= 2:
        return [0, 0, 0]
    beat = surge(f-1)
    depth = .62+.52*cos(.76*t)+1.45*beat
    if variant == TEMPEST.variant:
        return [.67*sin(.49*t), .5*cos(.49*t), depth]
    return [.18*sin(.65*t), .4*sin(.8*t), depth+.28*sin(1.24*t)]


def extend_net(variant):
    folder = DATA / net_motion(variant)
    doc = ctb.to_json(ctb.parse((folder / "01.ctb").read_bytes()))
    records = doc["records"]
    data = nsbca.parse((folder / "02.nsbca").read_bytes())
    anim = data["anims"][0]
    clip = next((r for r in records if r["args"][:1] == ["pressure"]), None)
    if not clip:
        index = records[0]["args"][0]+1
        clip = dict(num=index, id=1001, wait=0, args=["pressure", anim["frames"]*4096])
        for record in records[index:]+doc["orphanStrings"]:
            record["num"] += 1
        records.insert(index, clip)
        records[0]["args"][0] += 1
    start = clip["args"][1]//4096
    count = int(net_frame(END))+1
    anim["frames"] = start+count
    clip["args"][2:] = [(anim["frames"]-1)*4096, round(NET_SPEED*4096)]
    nodes = kit.node_list(f"model/obj/gol_nsbmd/gol0000301{variant}.nsbmd")
    for node, joint in zip(nodes, anim["nodes"], strict=True):
        channels = list(enumerate(joint.get("t", [])))
        for axis, channel in [*channels, (None, joint.get("r", {}))]:
            if "values" not in channel:
                continue
            assert channel["step"] == 1
            values = channel["values"]
            del values[start:]
            for key in range(1, count+1):
                value = values[min(key, 20)]
                if node["name"] == "net" and axis is not None:
                    value += round(tension(variant, key)[axis]*4096)
                values.append(value)
            channel["lastInterp"] = anim["frames"]
    kit.write_pac(folder, [("00.bin", b""), ("01.ctb", ctb.serialize(ctb.from_json(doc))),
                           ("02.nsbca", nsbca.build(data)), ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])


def ball_path(goal):
    # Sample the matching goal00 at the net's native speed from the instant the net starts.
    path = f"model/pac/bal_pac/bal12000{goal.variant}00.pac/02.nsbca"
    recoil = kit.api.motion_json(path)["anims"][0]["joints"][1]["t"]
    positions = []
    for f in FRAMES:
        if f >= NET:
            index = min(20, net_frame(f))
            i = int(index)
            contact = lerp3(recoil[i], recoil[min(i+1, 20)], index-i)
            if goal == INFERNO:
                contact[2] -= smooth(span(f, NET, HIT))*(.88+.18*surge(f-2))
            else:
                key = net_frame(f)
                i = int(key)
                offset = lerp3(tension(goal.variant, i), tension(goal.variant, i+1), key-i)
                contact = add3(contact, offset)
                if goal == BLOOM:
                    contact[2] -= 1.15*smooth(span(f, NET, HIT-1))
                elif goal == ZEAL:
                    contact[2] -= .9*smooth(span(f, NET, HIT-1))
            positions.append(contact)
            continue
        u = (NET-f)/NET
        depth = (NET-f)*(13-3*u)
        if goal == ZEAL:
            offset = [-.105*depth, .067*depth, -depth]
        elif goal == TEMPEST:
            a = tau*u
            offset = [19*u*sin(a), -14*u+7*u*(cos(a)-1), -depth]
        elif goal == BLOOM:
            offset = [14*u*sin(tau*u), 18*u*u-5*sin(pi*u)**2, -depth]
        else:
            offset = [depth*.18, depth*(.31+.15*u), -depth]
        positions.append(add3(recoil[1], offset))
    return positions


def surge(f):
    return max(power*pulse(f, beat, 2, 7) for beat, power in zip(RELEASES, (1, .64, .85)))


def release_age(f):
    return f-max((beat for beat in RELEASES if beat <= f), default=HIT)


def camera(goal, positions, f):
    b = positions[f]
    u = smooth(span(f, 0, NET))
    v = ease_out(span(f, NET, HIT+3), 2)
    w = smooth(span(f, HIT+1, END))
    if goal == ZEAL:
        start, swing, pull, finish = [10, -4, 21], [35, 4, -8], [32, 6, 6], [22, -3, 2]
    elif goal == TEMPEST:
        start, swing, pull, finish = [-19, 9, 20], [-38, -12, -12], [-31, -9, 3], [-22, -6, 8]
    elif goal == BLOOM:
        return bloom_camera(f, b)
    else:
        start, swing, pull, finish = [63, -12, 27], [48, 9, 15], [32, 11, 7], [22, 5, 9]
    offset = lerp3(lerp3(start, swing, u), lerp3(pull, finish, w), v)
    anchor = lerp3(b, positions[NET+1], .25*pulse(f, HIT, 4, 11))
    kick = surge(f-2)
    recoil = .22*pulse(f, NET+1, 2, 5) + .19*kick - .055*surge(f+3)
    eye = add3(anchor, scale3(offset, 1+recoil))
    look = add3(anchor, [0, 0, -2 + 8*u - 9*v + w])
    shock = add3(kit.shake(f, NET, 3, 2.1), kit.shake(f, HIT, 2.1, 3.3, 12))
    for beat in RELEASES[1:]:
        shock = add3(shock, kit.shake(f, beat, .96, 2))
    return eye, add3(look, shock)


def bloom_camera(f, ball):
    approach = smooth(span(f, 0, BLOOM_CONTACT))
    pull = smooth(span(f, HIT, HIT+11))
    close = pulse(f, RELEASES[2]-2, 14, 13)
    offset = lerp3([24, 11, 18], [26, -2, -4], approach)
    offset = lerp3(offset, [63, -4, 3], pull)
    offset = lerp3(offset, [37, 4, 9], close)
    recoil = .25*pulse(f, BLOOM_CONTACT+1, 1, 3)+.22*surge(f-1)-.09*surge(f+3)
    eye = add3(ball, scale3(offset, 1+recoil))
    look = add3(ball, [0, 0, -2+3*approach-(20-12*close)*pull])
    shock = add3(kit.shake(f, BLOOM_CONTACT, 2, 1.9), kit.shake(f, HIT, 2.8, 2.4, 10))
    for beat in RELEASES[1:]:
        shock = add3(shock, kit.shake(f, beat, 1.4, 2))
    return eye, add3(look, shock)


def roll(goal, f):
    if goal == BLOOM:
        return 15*cos(pi*span(f, 0, HIT))*(1-.75*smooth(span(f, HIT, END))) - 7*pulse(f, BLOOM_CONTACT, 3, 4)+6*surge(f-1)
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
        if goal == BLOOM:
            drive = 1-smooth(span(f, NET-1, HIT))
            torque = surge(f-2)
            angle += 9+72*drive+19*(1-smooth(span(f, HIT, END)))+34*torque
            tilt = 18*drive+13*surge(f)-9*sin(.31*f)
            spins.append(euler([angle, tilt, 27*drive-15+12*torque]))
            crush = .39*pulse(f, BLOOM_CONTACT, 1, 2)+.43*surge(f)
            stretch = .55*pulse(f, NET, 6, 2)+.17*pulse(f, HIT-1, 1, 1)
            squash.append([1+.39*crush-.13*stretch, 1+.45*crush-.12*stretch, 1-crush+stretch])
            continue
        angle += 58 + 27*(1-smooth(span(f, NET, HIT))) - 34*ease_out(span(f, HIT, END), 1.7)
        spins.append(euler([angle, angle*.43 if goal == TEMPEST else angle*.11, 0]))
        crush = .68*pulse(f, HIT, 2, 5) + .32*surge(f)
        squash.append([1+.2*crush, 1+.2*crush, 1-.42*crush+.67*pulse(f, NET-1, 7, 3)])
    tracks["waist"]["r"] = spins
    tracks["add"]["s"] = squash
    data = author.build_nsbca("goal", len(FRAMES), list(tracks.values()))
    goal.pack("model/pac/bal_pac", "bal", 1, [("00.bin", b""), ("01.ctb", goal.clips("_bl")),
                                             ("02.nsbca", data), ("03.bin", b""),
                                             ("04.bin", b""), ("05.bin", b"")])


class Net:
    """Sample the skinned goal at the same time as the ball and effect clips."""

    def __init__(self, variant):
        model = kit.api.model_json(f"model/obj/gol_nsbmd/gol0000301{variant}.nsbmd")
        mesh = next(m for m in model["meshes"] if len(set(m["bind"])) > 1)
        folder = net_motion(variant)
        table = ctb.to_json(ctb.parse((DATA / folder / "01.ctb").read_bytes()))
        name = "goal00" if variant == INFERNO.variant else "pressure"
        clip = next(r["args"] for r in table["records"] if r["args"][:1] == [name])
        _, start, end, speed = clip
        joints = kit.api.motion_json(folder+"/02.nsbca")["anims"][0]["joints"]
        driver = next(i for i, node in enumerate(model["nodes"]) if node["name"] == "net")
        weights = [dict(b.get("mix", [])).get(driver, 0) for b in model["bindings"]]
        points = list(zip(*[iter(mesh["positions"])]*3))
        self.grids = []
        self.stretch = []
        for f in FRAMES:
            clock = min(end, start+max(0, f-NET)*2*speed)/4096
            def sample(track):
                i = int(clock)
                return lerp3(track[i], track[min(i+1, len(track)-1)], clock-i)
            pull = sub3(sample(joints[driver]["t"]), model["nodes"][driver]["t"])
            self.stretch.append(pull[2])
            offset = sample(joints[0]["t"])
            root = sample(joints[0]["r"])
            vertices = [add3(offset, kit.apply3(add3(p, scale3(pull, weights[b])), root))
                        for p, b in zip(points, mesh["bind"])]
            grid = {}
            for a, b, c in zip(*[iter(vertices)]*3):
                u, v = sub3(b, a), sub3(c, a)
                normal = kit.cross(u, v)
                if abs(normal[2]) < .0001:
                    continue
                x, y, _ = a
                for i in range(int(min(x,b[0],c[0])//4), int(max(x,b[0],c[0])//4)+1):
                    for j in range(int(min(y,b[1],c[1])//4), int(max(y,b[1],c[1])//4)+1):
                        grid.setdefault((i,j), []).append((a,u,v,normal[2]))
            self.grids.append(grid)

    def depth(self, f, x, y):
        y = max(.1, min(35.3, y))
        for (px,py,pz), u, v, det in self.grids[f].get((x//4,y//4), []):
            a = ((x-px)*v[1] - (y-py)*v[0])/det
            b = ((y-py)*u[0] - (x-px)*u[1])/det
            if a >= -.00001 and b >= -.00001 and a+b <= 1.00001:
                return pz + a*u[2] + b*v[2]
        return 43.4 - .525*y

    def fit_attached(self, track, samples, path):
        # Preserve the ball anchor and the trail's length. Only compress its cross section.
        for f, (x, y, z) in enumerate(path):
            track.t[f] = [x, y, z]
            if f < NET-2:
                continue
            scale = track.s[f]
            limit = 1
            for vertex in samples:
                delta = [p*s for p, s in zip(vertex, scale)]
                dx, dy, dz = kit.apply3(delta, track.r[f])
                ox, oy, oz = kit.apply3([0, 0, delta[2]], track.r[f])

                def fits(k):
                    point_z = z+oz+(dz-oz)*k
                    if point_z < -8:
                        return True
                    height = y+oy+(dy-oy)*k
                    depth = self.depth(f, x+ox+(dx-ox)*k, height)
                    return .35 < height < 35 and point_z < depth-.15-(.65*pulse(f, HIT-1, 2, 2) if dz < -2 else 0)

                if not fits(limit):
                    low, high = 0, limit
                    for _ in range(10):
                        mid = (low+high)*.5
                        if fits(mid):
                            low = mid
                        else:
                            high = mid
                    limit = low
            track.s[f] = [scale[0]*limit, scale[1]*limit, scale[2]]

    def contain(self, track, polygons, path):
        if track.name.startswith(("root", "tip", "flower")):
            return
        samples = {tuple(v) for poly in polygons for v, _, _ in poly}
        for poly in polygons:
            for p, q in zip(poly, poly[1:]+poly[:1]):
                samples.add(tuple(lerp3(p[0], q[0], .5)))
        if track.name in ("redSun", "heat", "star", "shot_head", "shot_trail", "bolt0", "bolt1", "embers",
                          "contact", "arc0", "arc1", "inner", "outer", "core", "flare", "plume"):
            self.fit_attached(track, samples, path)
            return
        fit = [1.0]*len(FRAMES)
        for f in range(NET-10, END+1):
            if not track.vis[f] or not any(track.a[f-1:f+2]):
                continue
            anchor = path[f][1]
            for vertex in samples:
                delta = [p*s for p,s in zip(vertex,track.s[f])]
                _,dy,_ = kit.apply3(delta, track.r[f])
                y = track.t[f][1]+dy
                if y < .55:
                    fit[f] = min(fit[f], (anchor-.55)/(anchor-y))
                if y > 34.8 and path[f][2] > -12:
                    fit[f] = min(fit[f], (34.8-anchor)/(y-anchor))
        for f in range(NET-10, END+1):
            if not track.vis[f] or not any(track.a[f-1:f+2]):
                continue
            # Ease into the vertical clearance of the goal before the leading edge arrives.
            factor = min(limit+.12*abs(f-i) for i,limit in enumerate(fit))
            track.s[f] = scale3(track.s[f], factor)
            track.t[f] = lerp3(path[f], track.t[f], factor)
            guard = 1.55 + 1.25*pulse(f, HIT-2, 2, 3)
            origin = track.t[f]
            for vertex in samples:
                delta = [p*s for p,s in zip(vertex, track.s[f])]
                x,y,z = kit.apply3(delta, track.r[f])
                limit = self.depth(f, x+origin[0], y+origin[1])
                origin[2] = min(origin[2], limit-z-guard)


def folded_wake(goal, layer):
    mesh = []
    for i in range(9):
        phase = tau*(i+.5*layer)/9
        def edge(j, side):
            u = j/10
            a = phase + side*(.13+.11*sin(pi*u))
            if goal == TEMPEST:
                a += u*3.9
            elif goal == INFERNO and layer:
                a += .13*(-1)**j
            else:
                a += .14*sin(u*8+phase)
            r = (.09+.91*u)*(.91+.11*cos(phase*4))
            point = (r*cos(a), r*sin(a), -r*(1.35+.5*sin(a)))
            return point, ((side+1)*.5, u), (1, 1, 1)
        for j in range(10):
            mesh.append([edge(j,-1),edge(j,1),edge(j+1,1),edge(j+1,-1)])
    return mesh


def shock_front(goal):
    count = 48
    rows = []
    for i in range(count+1):
        a = tau*i/count
        if goal == ZEAL:
            r = 1+.22*(i%4 == 0)
            width = .11+.17*(i%4 == 0)
        elif goal == TEMPEST:
            r = .94+.13*sin(3*a)
            width = .2+.16*cos(3*a)
        elif goal == BLOOM:
            r = .88+.24*cos(5*a)
            width = .12+.07*cos(5*a)
        else:
            r = .97+.12*sin(17*a)+.08*cos(11*a)
            width = .115
        rows.append([(((r+side*width)*cos(a), (r+side*width)*sin(a), .23*sin(3*a)+side*width),
                      ((side+1)*.5, .5), (1,1,1)) for side in (-1,1)])
    return [a+b[::-1] for a,b in zip(rows, rows[1:])]


def bloom_impact():
    rays = []
    for i in range(25):
        angle = tau*i/25
        length = (1, .56, .76, .59, .48)[i%5]
        rows = []
        for radius, width in ((.1, .035), (.48, .08), (1, .006)):
            a = angle+.42*radius
            r = radius*length
            rows.append([((r*cos(a)-side*width*sin(a), r*sin(a)+side*width*cos(a), -1.42*r),
                          ((side+1)*.5, radius), (1, 1, 1))
                         for side in (-1, 1)])
        rays.extend(a+b[::-1] for a,b in zip(rows, rows[1:]))
    return rays


def discharge(fx, spray):
    palette = {ZEAL: zeal.RED, TEMPEST: storm.ICE, INFERNO: storm.RED, BLOOM: nightshade.DUAL}[fx.goal]
    tilt = {ZEAL: 0, TEMPEST: -13, INFERNO: 9, BLOOM: 0}[fx.goal]
    side = -1 if fx.goal == TEMPEST else 1

    def heat(x, y):
        v = (1-y)*.5
        grain = .11*sin(25*x+8*v)+.09*cos(42*x-16*v)
        return 1.26-.72*abs(x)-.31*v+grain, smooth((1-abs(x))*4)*smooth((1-v)*2.2)

    if fx.goal == INFERNO:
        core = fx.part("contact", storm.texture("heat", heat, palette, 64, 32), flare_mesh())
    else:
        core = fx.part("contact", storm.texture("stream", stream, palette, 64, 64), stream_mesh())
        fx.scroll[core.name] = (False, -.105 if fx.goal == ZEAL else -.078)
    edges = []
    if fx.goal == INFERNO:
        edges = [fx.part(f"arc{i}", tex, flare_mesh(edge)) for i, (tex, edge) in enumerate(zip(spray[1:], (-1,1)))]
    colors = spray[1:] if fx.goal == INFERNO else spray[:2]
    if fx.goal == ZEAL:
        colors.reverse()
    rays = bloom_impact() if fx.goal == BLOOM else storm.starburst(fx.goal.command)
    flash = fx.part("release", storm.texture("spark", zeal.flare, palette, 64, 64), rays)
    fronts = [fx.part(f"shock{i}", tex, shock_front(fx.goal)) for i, tex in enumerate(colors)]
    for f in range(NET, END+1):
        b = fx.positions[f]
        strength = surge(f)
        opening = smooth(span(f, NET-1, NET+2))
        width = .95+.2*strength
        if fx.goal != INFERNO:
            width += .15*sin(.87*f)+.07*cos(1.65*f)
        if fx.goal == BLOOM:
            width *= .43+.27*strength
        core.show(f, b, euler([tilt, 0, 0]), [1, width, 1], 30*opening)
        for i, arc in enumerate(edges):
            arc.show(f, b, euler([tilt+3*sin(2*f+i), 0, 0]), [1, 1+.08*sin(f+i), 1],
                     (26+4*sin(1.8*f+i))*opening)
        age = release_age(f)
        if fx.goal == BLOOM:
            age = f-BLOOM_CONTACT if f < HIT else age
            if 0 <= age < 7:
                radius = 7+10*ease_out(age/7, 2)
                flash.show(f, b, euler([0, 0, 22*age]), radius, 30*(1-age/7))
        elif 0 <= age <= 7:
            eye, _ = camera(fx.goal, fx.positions, f)
            u = ease_out(age/7, 2)
            center = sub3(b, [0, 0, 3+9*u])
            flash.show(f, center, billboard(center, eye, f*7), 6+19*u, 30*pulse(age, 1, 1, 6))
        for i, tr in enumerate(fronts):
            age = release_age(f-i*2)
            if not 0 <= age <= 15:
                continue
            u = age/15
            radius = 2+14*ease_out(u, 2)
            depth = radius*1.3+17*u*u
            spin = (age*7+i*21) if fx.goal.net == 3 else 9*sin(age+i)
            pos = add3(b, [radius*.34*side, 0, -depth])
            height = radius if fx.goal.net == 3 else min(radius, 4+6*u)
            if fx.goal.net != 3:
                pos[1] += (height-2)*(1 if fx.goal==INFERNO else -1)
            tr.show(f, pos, euler([0, 48*side, spin]), [radius, height, radius], 30*pulse(age, 4, 4, 11))


def stream(x, y):
    phase = pi*y
    u = x+.13*sin(phase+4*x)+.06*cos(3*phase-5*x)
    grain = .16*cos(31*u+2*phase)+.11*sin(57*x-3*phase)
    ridge = .32*cos(10*u+phase)+.14*cos(21*u-2*phase)
    light = .85-.78*abs(u)+grain+ridge
    return light, smooth(6*(.78-abs(u)+grain))*smooth((1-abs(x))*6)


def stream_mesh():
    rows = []
    for i in range(21):
        t = i/20
        radius = (1.65+17*t)*(1-smooth(span(t, .44, 1)))
        rows.append([((0, side*radius, -36*t), ((side+1)*.5, 2.5*t), (1,1,1)) for side in (-1,1)])
    return [a+b[::-1] for a,b in zip(rows,rows[1:])]


def flare_mesh(edge=0):
    rows = []
    for i in range(17):
        t = i/16
        length = 23*t
        radius = 1.45+length*(.57-.18*t)
        offset = 0
        if edge:
            offset = edge*(radius*.92+.65*sin(i*2.2+edge)*sin(pi*t)**.4)
            radius = .63*sin(pi*t)**.36
        rows.append([((0, offset+side*radius, -length), ((side+1)*.5, t), (1,1,1)) for side in (-1,1)])
    return [a+b[::-1] for a,b in zip(rows,rows[1:])]


def pressure(fx, wave, spray):
    discharge(fx, spray)
    ring = fx.part("resistance", wave)
    wake = [fx.part(f"fold{i}", trail_texture(tex), folded_wake(fx.goal, i)) for i, tex in enumerate(spray[:2])]
    for f, b, *_ in fx.frames():
        squeeze = pulse(f, NET+2, 5, 7)
        load = fx.net.stretch[f]/16.5
        radius = 2+2.4*squeeze+2*load
        for i, tr in enumerate(wake):
            u = span(f, NET+1+i, HIT+14+i)
            spread = 2+18*ease_out(u, 2)
            recoil = 18*span(f, HIT+5+i, HIT+15+i)**2
            pos = sub3(b, [0, 0, recoil])
            spin = (f-HIT)*(19 if fx.goal == TEMPEST else (4-7*i))
            tr.show(f, pos, euler([0,0,spin]), [spread, min(spread, 14 if fx.goal.net == 3 else 5.4),
                    spread*(.35+.89*load)], 30*pulse(f, HIT+i, 4, 13))
        if fx.goal == BLOOM and BLOOM_CONTACT <= f < HIT+4:
            u = span(f, BLOOM_CONTACT, HIT+4)
            pos = sub3(b, [0, 0, 2+13*u])
            ring.show(f, pos, euler([0, 43, 18*f]), 4+19*ease_out(u, 2), 30*(1-u)**.72)
            continue
        z = min(b[2]+2.4, fx.net.depth(f,b[0],b[1])-1)
        load_pulse = pulse(f, RELEASES[1], 7, 13) + pulse(f, RELEASES[2], 8, 14)
        ring.show(f, [b[0], b[1], z], euler([-27, 0, 0]), radius+2*load_pulse,
                  30*pulse(f, HIT-1, 6, 8)+21*load_pulse)

    count = 6 if fx.goal == BLOOM else 16
    for i in range(count):
        track = fx.part(f"rebound{i}", spray[i % len(spray)])
        angle = tau*i/count
        delay = (i*7 % 5)*.8
        speed = 1.08+.24*sin(i*17)
        for f in range(NET+1, END+1):
            b = fx.positions[f]
            eye, _ = camera(fx.goal, fx.positions, f)
            burst = sum(f >= beat-3 for beat in RELEASES[1:])
            elapsed = f-RELEASES[burst]+4
            age = max(0, elapsed-delay)
            release = max(0, age-6)
            curl = {ZEAL: .03, TEMPEST: .32, INFERNO: -.054, BLOOM: -.13}[fx.goal]
            def point(t):
                a = angle + curl*t + .4*burst
                r = 1.2+speed*(.69*t+.48*max(0,t-4))*(.85 if burst else 1)
                x = b[0] + r*cos(a)
                y = b[1] + r*sin(a)
                if fx.goal == INFERNO:
                    y += .45*t
                if fx.goal == TEMPEST:
                    y -= .36*t
                y = min(34.8, max(.75, y))
                z = min(b[2], fx.net.depth(f,x,y)-1.1)
                return [x,y,z-.095*max(0,t-6)**2]
            tip, root = point(age), point(max(0, age-4.6))
            length = dist(tip, root)
            if length < .05:
                continue
            width = (1.16 if i%2 else 1.8)*(1-.6*span(release, 1, 12))
            track.show(f, lerp3(root,tip,.5), kit.ribbon(root,tip,eye), [width,length*.5,1],
                       (25 if burst else 30)*pulse(age, 6, 5, 11-i%4))


class Finish:
    def __init__(self, goal, positions):
        self.goal = goal
        self.net = Net(goal.variant)
        self.parts = []
        self.scroll = {}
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
            tension = self.net.stretch[f]/16.5
            run = 1-tension*(.27+.045*cos((f-HIT)*tau/12)+.035*surge(f+1)-.18*surge(f-4))
            yield f, pos, eye, axis, run, pulse(f, HIT, 3, 7)

    def write(self):
        for track, _, polygons in self.parts:
            if self.goal == BLOOM and track.name == "release":
                self.net.fit_attached(track, [v for poly in polygons for v, _, _ in poly], self.positions)
            else:
                self.net.contain(track, polygons, self.positions)
        textures = {tex["name"]: tex for _, tex, _ in self.parts}
        save(self.goal, 1, "goal", list(textures.values()), self.parts, self.scroll)


def trail_texture(texture):
    # Fade the last third of each A5I3 strip down to a fully transparent edge.
    width, height = texture["width"], texture["height"]
    assert texture["format"] == 6
    pixels = bytearray(texture["texels"])
    for y in range(height):
        opacity = smooth(span(y, height-2, .62*height))
        for at in range(y*width, (y+1)*width):
            pixels[at] = (round((pixels[at] >> 3)*opacity) << 3) | (pixels[at] & 7)
    return dict(texture, name=texture["name"]+"_tip", texels=bytes(pixels))


def tapered_tail():
    def row(y, width):
        return [((side*width,y,0),((side+1)*.5,(1-y)*.5),(1,1,1)) for side in (-1,1)]
    rows = [row(-1,.025), row(-.82,.56), row(-.46,.91), row(.25,1), row(.8,.38), row(1,.07)]
    return [a+b[::-1] for a,b in zip(rows,rows[1:])]


def spiral(turns, width):
    rows = []
    for i in range(33):
        t = i/32
        a = tau*turns*t
        r = 1.2+7.4*sin(t*pi*.73)
        half = width*sin(t*pi)**.66
        rows.append([((r*cos(a), r*sin(a), -36*t+side*half),
                      ((side+1)*.5, 2*t), (1,1,1)) for side in (-1,1)])
    return [a+b[::-1] for a,b in zip(rows,rows[1:])]


def zeal_cap():
    rows = []
    for ring in range(6):
        a = ring*pi/10
        row = []
        for i in range(17):
            x, y = sin(a)*cos(i*tau/16), sin(a)*sin(i*tau/16)
            row.append(((x, y, cos(a)), (.5+.5*x, .5-.5*y), (1,1,1)))
        rows.append(row)
    return [[a[i], b[i], b[i+1], a[i+1]] for a,b in zip(rows,rows[1:]) for i in range(16)]


class ZealHead:
    def __init__(self, fx):
        cap = zeal_cap()
        self.heat = fx.part("heat", zeal.texture("glow"), cap)
        self.sun = fx.part("redSun", zeal.texture("blaze"), cap)
        self.glint = fx.part("star", zeal.texture("glow"), cap)

    def show(self, f, b, eye, press, burst, stretch=1):
        face = billboard(b, eye)
        width = 2.48+4.8*(1-press)
        size = width*(1+(.18-.14*press)*cos(f*.72)+.06*burst)
        self.heat.show(f, b, face, [width, width, 2.36*stretch], 19+6*burst)
        self.sun.show(f, b, billboard(b, eye, 13*f), [size, size, 2.49*stretch], 28)
        self.glint.show(f, b, face, [width*1.6, .61+.4*burst, 2.63*stretch], 20+7*burst)


def red_shift(fx):
    tail = fx.part("comet", trail_texture(zeal.texture("jet")), tapered_tail())
    head = ZealHead(fx)
    coils = [fx.part(f"coil{i}", zeal.texture("current"), spiral(1.23, 2.8)) for i in range(2)]
    for coil in coils:
        fx.scroll[coil.name] = (False, .16)
    pressure(fx, zeal.texture("pulse"), [zeal.texture("current"), zeal.texture("point")])
    for f, b, eye, axis, run, _ in fx.frames():
        back = sub3(b, scale3(axis, 68))
        tail.show(f, lerp3(b, back, .5*run), kit.ribbon(back, b, eye), [4+6*run, 34*run, 1], 30*run)
        for i, tr in enumerate(coils):
            rot = mul3(euler([0, 0, 24*f+180*i]), kit.aim(axis))
            radius = .92*run+.19+.1*sin(.88*f+i)
            tr.show(f, b, rot, [radius, radius, .7+.34*run], 30)
        press = smooth(span(f, NET-2, NET+2))
        head.show(f, b, eye, press, surge(f))


def vortex(fx):
    ice = storm.texture("ice", storm.brush, storm.ICE)
    gold = storm.texture("gold", storm.brush, storm.GOLD)
    cloud = storm.texture("cloud", storm.wall_cloud, storm.STORM, 64, 64)
    halo = fx.part("halo", storm.texture("rim", storm.corona, storm.ICE, 64, 64))
    clouds = [fx.part(f"sky{i}", cloud) for i in range(2)]
    bands = [fx.part(f"band{i}", tex, spiral(1.78, 2.45 if i!=1 else 1.65))
             for i, tex in enumerate((ice, gold, ice))]
    for band in bands:
        fx.scroll[band.name] = (False, .086)
    jets = fx.part("gust", ice, storm.jetstream(1))
    bolts = fx.part("fork", ice, storm.lightning(2))
    pressure(fx, storm.texture("wave", storm.wind_ring, storm.ICE, 64, 64), [ice, gold, ice])
    for f, b, eye, axis, run, _ in fx.frames():
        t = span(f, HIT, END)
        twist = f*21-235*t*t
        face = billboard(b, eye, twist)
        halo.show(f, b, face, 2+2*run, 30)
        for i, tr in enumerate(clouds):
            pos = sub3(b, scale3(axis, (4+i*11)*run))
            tr.show(f, pos, billboard(pos, eye, twist*.34+90*i), (10+7*i)*run, 27*run)
        rot = mul3(euler([0, 0, twist]), kit.aim(axis))
        jets.show(f, b, rot, [.8*run, .8*run, run], 29*run)
        for i, tr in enumerate(bands):
            radius = .4+.65*run
            tr.show(f, b, mul3(euler([0, 0, twist+120*i]), kit.aim(axis)),
                    [radius, radius, .8+.27*run], 30)
        bolts.show(f, b, rot, [.7*run, .7*run, .85*run], (18+12*cos(f*2))*run)


def inferno_textures():
    textures = [inferno.shot_head_texture(), inferno.brush_texture(), inferno.bow_texture(), inferno.ember_texture(),
                *inferno.lightning_textures(), *lightning.build(["elec_ring"]), fire.make_textures()["ember"]]
    return {tex["name"]: tex for tex in textures}


def inferno_plume(polygons):
    def taper(vertex):
        (x, y, z), uv, rgb = vertex
        opening = smooth(span(-z, -2, 24))
        return (x*opening, y*opening, z), uv, rgb
    return [[taper(v) for v in face] for face in polygons]


def inferno_rim():
    def raise_edge(vertex):
        (x, y, z), uv, rgb = vertex
        height = 1+1.1*smooth(span(x*x+y*y, 80, 265))
        return (x, y, height), uv, rgb
    return [[raise_edge(v) for v in face] for face in inferno.shot_head()]


class InfernoFlight:
    def __init__(self, fx, paint):
        kick = f"effect3d/eff/eff{raiou.ACT}03.pac"
        nodes = kit.api.model_json(kick+"/01.nsbmd")["nodes"]
        motion = kit.api.motion_json(kick+"/03.nsbca")["anims"][0]["joints"]
        ball = kit.api.motion_json(f"model/pac/bal_pac/bal{raiou.ACT}01.pac/02.nsbca")
        scale = next(j["s"][-1][0] for j in ball["anims"][0]["joints"] if j["s"])
        sizes = {n["name"]: scale3(j["s"][-1], 1/scale)
                 for n, j in zip(nodes, motion, strict=True) if j["s"]}
        self.width, _, self.length = sizes["shot_trail"]
        self.diameter = 32*sizes["shot_head"][0]
        self.trail = fx.part("shot_trail", paint["ri_brush"], inferno_plume(inferno.shot_trail()))
        self.trail.max_alpha = 31
        self.waves = [fx.part(f"bow{i}", paint["ri_bow"], inferno.bow_wave()) for i in range(2)]
        self.bolts = [fx.part(f"bolt{i}", paint[tex], inferno_plume(inferno.shot_bolt(side, rim_radius=10)))
                      for i, (tex, side) in enumerate((("ri_edge_a", -1), ("ri_edge_b", 1)))]
        self.embers = fx.part("embers", paint["ri_embers"], inferno_plume(inferno.flame_edges()))
        self.head = fx.part("shot_head", paint["ri_head"], inferno_rim())
        scroll = nsbta.decode((DATA/kick/"05.nsbta").read_bytes())["anims"][0]
        for mat in scroll["materials"]:
            name = mat["name"]
            if name in sizes and any(track.name == name for track, _, _ in fx.parts):
                keys = mat["transT"]["data"]
                fx.scroll[name] = (name == "shot_trail", (keys[-1]-keys[-21])/(20*4096))

    def show(self, f, b, eye, axis, run, spread, flare):
        length = 100*self.length*run
        width = self.width*spread
        t = (round((raiou.T_END-raiou.T_BURST)*30)+f)/30
        frame = kit.aim(axis, up=sub3(eye, b))
        for part in (self.trail, self.embers, *self.bolts):
            part.show(f, b, frame, [width, width, length/100], 31)
        size = width/1.36
        for i, wave in enumerate(self.waves):
            age = (t*1.25+.5*i) % 1
            origin = add3(b, scale3(axis, size*10-length*.52*age**2))
            wave.show(f, origin, frame, size*(21+38*ease_out(age,2)), 21*sin(pi*age)**.75)
        radius = self.diameter*flare/32
        lift = .43+.51*smooth(span(flare, .2, .6))
        self.head.show(f, b, billboard(b, eye, up=axis), [radius, radius, lift], 31)


def wildfire(fx):
    paint = inferno_textures()
    flight = InfernoFlight(fx, paint)
    pressure(fx, paint["elec_ring"], [paint["ki_ember"], paint["ri_arc_b"], paint["ri_arc_a"]])
    for f, b, eye, axis, run, _ in fx.frames():
        squeeze = smooth(span(f, NET-5, HIT))
        flight.show(f, b, eye, axis, run*(1-.39*squeeze), run*(1-.36*squeeze), .52-.32*squeeze)


def bark_surface(surfaces, sign, height, z):
    # Interpolate the reveal distance on the camera-facing bark at the bud's height and depth.
    hits = []
    for root, mesh in surfaces:
        for face in mesh:
            for i in range(1, len(face)-1):
                (p, uv, _), (q, st, _), (r, xy, _) = face[0], face[i], face[i+1]
                u, v = sub3(q, p), sub3(r, p)
                det = u[1]*v[2]-u[2]*v[1]
                if abs(det) < .0001:
                    continue
                a = ((height-p[1])*v[2]-(z-p[2])*v[1])/det
                b = ((z-p[2])*u[1]-(height-p[1])*u[2])/det
                if min(a, b, 1-a-b) >= 0:
                    x = p[0]+a*u[0]+b*v[0]
                    distance = bloom.MASK_SPAN*((1-a-b)*uv[1]+a*st[1]+b*xy[1])
                    hits.append((x, root, distance))
    return max(hits, key=lambda hit: sign*hit[0])


class BloomTrail:
    def __init__(self, fx, path, keeper):
        self.path = path
        self.keeper = keeper
        self.sign = -1 if keeper else 1
        self.distance = []
        self.stations = []
        # Recoil at the gloves or net must leave the grown trail in place.
        for point in path:
            depth = self.sign*(point[2]-path[0][2])
            if not self.stations or depth > self.stations[-1][0]:
                self.stations.append((depth, point))
            self.distance.append(self.stations[-1][0])

        bark, tip, petals = nightshade.build(["db_bark", "db_tip", "db_petal"])
        self.tips = []
        self.flowers = []
        self.surfaces = []
        for i, lag in enumerate((bloom.TIP_GAP+1.8*bloom.SPINE_R, 26, 32)):
            root = self.trunk(i, lag)
            step = (9 if i else 12) if keeper else 8
            mesh = bloom.tube_polygons(root, 0, root.length, step, 0)
            wood = fx.part(root.name, bark, mesh)
            wood.max_alpha = 31
            for f in range(len(path)):
                wood.show(f, [0, 0, 0])
            fx.scroll[root.name] = (True, [bloom.mask_offset(root.front(f), 0) for f in range(len(path))])
            cone = fx.part(f"tip{i}", tip, bloom.cone_polygons(outer=i != 0, joined=True))
            cone.max_alpha = 31
            self.tips.append((cone, root, step))
            self.surfaces.append((root, mesh))

        buds = ([(114, 14, 15), (96, 22, 8), (151, 27, 13), (182, 18, 16), (218, 12, 17),
                 (256, 14, 13), (291, 14, 19), (328, 12, 15), (355, 14, 17), (382, 21, 17)] if keeper
                else [(101, 17, 15), (98, 24, 7), (104, 10, 7)])
        for i, (s, height, size) in enumerate(buds):
            point, start = self.attachment(s, height)
            flower = fx.part(f"flower{i}", petals, bloom.flower_polygons())
            flower.max_alpha = 31
            self.flowers.append((flower, point, start, size))

    def trunk(self, i, lag):
        # The spine leads. Each coil takes a little longer to catch up when the shot slows.
        response = (1, .68, .48)[i]
        fronts = [0.0]
        for d in self.distance[1:]:
            target = max(0, d-lag)
            fronts.append(kit.lerp(fronts[-1], target, response))
        return bloom.Root(f"root{i}", lambda s: self.center(i, s), lambda s: self.radius(i, s),
                          lambda f: fronts[f], self.distance[-1]-lag, 5 if i else 6, 2*i+2)

    def sample(self, s):
        for (a, p), (b, q) in zip(self.stations, self.stations[1:]):
            if s <= b:
                return lerp3(p, q, span(s, a, b))
        return self.stations[-1][1][:]

    def coil(self, i, s):
        return bloom.coil_profile(i, s, wind=1.36 if self.keeper else 1.6)

    def center(self, i, s):
        point = self.sample(s)
        point[1] = max(point[1], 15)
        if i:
            radius, angle = self.coil(i, s)
            point[0] += (-1 if self.keeper else .65)*radius*sin(angle)
            if self.keeper:
                height = point[1]+5+.85*radius*cos(angle)
                point[1] = 8+(height-8)*smooth(span(height, 8, 19))
            else:
                point[1] = 16+6*cos(angle)
        return point

    def radius(self, i, s):
        radius = (bloom.SPINE_R, 10.6, 9.8)[i]
        return radius*(.84+.08*sin(s*.24+i)+.06*cos(s*.37))*ease_out(s/24)

    def attachment(self, s, height):
        z = self.path[0][2]+self.sign*s
        x, root, distance = bark_surface(self.surfaces, self.sign, height, z)
        start = next(f for f in range(len(self.path)) if root.front(f) >= distance)
        return [x, height, z], start

    def show(self, f, b, eye, beat, clearance):
        for i, (cone, root, step) in enumerate(self.tips):
            front = root.front(f)
            if front <= 4:
                continue
            # Anchor inside the revealed tube, interpolating the same rings as the rendered bark.
            seat = front-4
            a = seat//step*step
            end = min(a+step, root.length)
            base = lerp3(root.centre(a), root.centre(end), span(seat, a, end))
            if i:
                _, angle = self.coil(i, front)
                up = [self.sign*sin(angle), cos(angle), 0]
                wind = smooth(span(front/root.length, .45, .95))
                curl = angle+1.45+.84*wind+.18*beat+.10*sin(.38*f+i*pi)
                offset = unit([self.sign*sin(curl), .85*cos(curl), .5 if self.keeper else -1.6])
                target = add3(b, scale3(offset, 8 if i == 1 else 12))
            else:
                up = [0, 1, 0]
                target = sub3(b, scale3(unit(sub3(b, base)), bloom.TIP_GAP))
            target[2] += clearance
            radius = root.radius(front)*(1 if self.keeper else .85)
            reach = dist(base, target)*smooth(span(front, 0, 34))
            rotation = kit.aim(sub3(target, base), up)
            if not cone.vis[f-1]:
                cone.show(f-1, root.centre(0), rotation, 0, 0)
            cone.show(f, base, rotation, [radius, radius, reach])
        for i, (flower, point, start, size) in enumerate(self.flowers):
            age = (f-start)/bloom.KF
            opening = bloom.bloom_scale(age*(2 if self.keeper and i >= 3 else 1), 0, size*(1+.04*sin(age*7)+.03*beat))
            if opening:
                petals, twist = opening
                flower.show(f, point, billboard(point, eye, twist+i*37+5*sin(age*4)), petals)


def witch_fire_head():
    rings = []
    for r, lift in ((.085, .6), (.2, 5), (.35, 10), (.5, 12)):
        ring = []
        for i in range(21):
            x, y = r*cos(tau*i/20), r*sin(tau*i/20)
            ring.append(((x, y, lift), (.5+x, .5-y), (1, 1, 1)))
        rings.append(ring)
    return [[a[i], a[i+1], b[i+1], b[i]] for a,b in zip(rings, rings[1:]) for i in range(20)]


def compressed_fire():
    rows = []
    for depth, lift, rise, fall, u in ((0, 2, 1, 2, .28), (3, 5.6, 4, 6, .37), (6, 10, 6, 10, .46),
                                      (10, 15, 8, 13, .57), (15, 18, 11, 13, .72), (23, 20, 14, 13, 1)):
        row = []
        for v in (-1, -.5, 0, .5, 1):
            x = lift*(1-.54*max(0,v))
            row.append(((x, v*(rise if v>0 else fall), -depth), (u, .5-.5*v), (1, 1, 1)))
        rows.append(row)
    return [[a[i], a[i+1], b[i+1], b[i]] for a,b in zip(rows, rows[1:]) for i in range(4)]


class BloomFlight:
    def __init__(self, fx, keeper=False):
        self.keeper = keeper
        self.trail = BloomTrail(fx, fx.path if keeper else fx.positions, keeper)
        flame, glow, aura, self.ring, self.spark = nightshade.build([
            "db_flame", "db_glow", "db_aura", "db_ring", "db_spark"])
        self.inner = fx.part("inner", flame, bloom.flame_cone_polygons(tint=(.42, 1, .34)))
        self.outer = fx.part("outer", flame, bloom.flame_cone_polygons(tint=(.94, .42, 1), seed=1.9))
        self.inner.scroll_u = .9/bloom.KF
        self.outer.scroll_u = -.7/bloom.KF
        fx.scroll["inner"] = (True, -2.6/bloom.KF)
        fx.scroll["outer"] = (True, -1.9/bloom.KF)
        self.core = fx.part("core", glow, bloom.square(1, (.65, 1, .55)))
        self.flare = fx.part("flare", aura, witch_fire_head())
        if not keeper:
            self.plume = fx.part("plume", aura, compressed_fire())
        self.motes = [fx.part(f"mote{i}", self.spark, bloom.square()) for i in range(4)]

    def sparks(self, f, b, eye, facing, beat):
        side, up, axis = facing[:3], facing[3:6], facing[6:]
        for i, mote in enumerate(self.motes):
            cycle, tick = divmod(f+4*i, 16)
            born = f-tick
            if born < 0:
                continue
            age = tick/15
            angle = 2.4*(4*cycle-i)+age*1.3
            drift = add3(scale3(side, cos(angle)), scale3(up, sin(angle)))
            origin = self.trail.path[born]
            pos = lerp3(b, origin, .10)
            pos = sub3(pos, scale3(axis, 1+7*age))
            pos = add3(pos, scale3(drift, 4+13*age))
            size = (8+beat*2)*(1-.56*age)
            mote.show(f, pos, billboard(pos, eye, 10*f), size, 30*sin(pi*age)**.65)

    def show(self, f, b, eye, axis, run, beat, clearance=0):
        t = bloom.A_END+f/bloom.KF
        throb = .5+.5*sin(t*24)
        facing = kit.aim(axis)
        travel = self.trail.distance
        advance = smooth(span(travel[f]-travel[max(f-2, 0)], 2, 20))
        width = run*(.92+.17*beat+.12*throb)
        for tr, speed, radius, length, alpha in ((self.inner, 210, 11.5, 28, 18), (self.outer, -155, 17.5, 39, 12)):
            rot = mul3(euler([0,0,t*speed]), facing)
            tr.show(f, b, rot, [radius*width, radius*width, length*run*(.88+.24*advance)], alpha)
        self.core.show(f, b, billboard(b, eye), 14.5+2.5*throb+4*beat, 25)
        press = 0 if self.keeper else smooth(span(f, NET-4, NET))
        radius = (32+5*throb+5*beat)*(1-.67*press)
        self.flare.show(f, b, billboard(b, eye, t*180), [radius, radius, 1-.97*press], 24+5*beat)
        if not self.keeper:
            self.plume.show(f, b, kit.IDENTITY, [1, .8+.13*throb, 1.04+.12*beat+.04*sin(f)], 26*press)
        self.sparks(f, b, eye, facing, beat)
        self.trail.show(f, b, eye, beat, clearance)


def nightshade_shot(fx):
    flight = BloomFlight(fx)
    pressure(fx, flight.ring, [flight.spark, storm.texture("violet", storm.brush, nightshade.PURPLE)])
    for f, b, eye, axis, run, _ in fx.frames():
        flight.show(f, b, eye, axis, run, surge(f))


def special_goals():
    cases = []
    for g in GOALS:
        bank, _ = impact_audio(g)
        cases.extend([f"        case 2, {g.command}", "        fade_out 1", f"        op_304a {g.code}",
                      f'        load_se_bank 2, "{bank}"', f"        set &L3, {g.net}"])
        cases.append(f"        set &L4, {g.command}")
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
{impact_timelines(NET_CUES)}
        free_ball 0
        free_effect 1
        op_304c
        return 0
    }}
"""


def main():
    bloom.install_composite_cue_bank(BLOOM_NET_BANK, BLOOM_NET_MIXES)
    for variant in (ZEAL.variant, TEMPEST.variant):
        extend_net(variant)
    for goal, animate in zip(GOALS, (red_shift, vortex, wildfire, nightshade_shot), strict=True):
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
