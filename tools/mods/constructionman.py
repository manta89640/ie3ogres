"""Generate コンストラクションマン (CMD 488) and its two block sequences."""

import json
import math

import castle_wall as wall
import castle_wall_art as stone
import constructionman_art as art
import hissatsu_kit as kit
import wall_sfx
from actscript.store import Store
from effects import nsbma
from gamedata import GameData
from hissatsu_kit import (
    DATA,
    IDENTITY,
    add3,
    apply3,
    ease_in,
    ease_out,
    lerp,
    lerp3,
    pulse,
    scale3,
    shake,
    smooth,
    span,
    sub3,
)
from nitro import author, effectmodel, nsbca

ACT = 109770
SLOT = 488
BANK = "3D_9770"
NAME = "コンストラクションマン"
CUTS = [
    ("00", 0, 24),
    ("01", 25, 54),
    ("02", 55, 95),
    ("03", 96, 119),
    ("04", 120, 147),
    ("05", 148, 214),
    ("06", 215, 275),
    ("07", 276, 299),
]
FRAMES = CUTS[-1][2] + 1
STOMP, CHECK = 165, 235
HIDDEN = [0, -150, 0]


def approach(f):
    return 181 + f * 0.5 if f < 25 else min(207, 207 + (f - 163) * 0.5)


def dribble(joint, f):
    offset = -100 if f < 25 else -119.1 + 32
    return add3(wall._sample_channel(joint["t"], approach(f), HIDDEN), [3.3, 0, offset])


def shot_sole(f):
    strain = max(0, f - CHECK)
    push = 4 * ease_out(span(f, CHECK, CHECK + 7)) + 0.45 * math.sin(strain * 1.7)
    angle = -72 + 11 * math.sin(strain * 0.33) * math.exp(-strain / 11)
    return [11, 20 + 0.23 * math.sin(strain * 2.4), 32 - push], author.axis(0, angle)


def ball_track():
    drib = wall._load_bal(102580)["joints"][1]
    out = {"t": [], "r": [], "s": []}
    for f in range(FRAMES):
        pos, rot, size = HIDDEN, IDENTITY, [1, 1, 1]
        if f < 25 or 148 <= f <= 163:
            key = approach(f) - 180
            pos = add3(wall._sample_channel(drib["t"], key, HIDDEN), [3.3, 0, -100 if f < 25 else -87.1])
            rot = wall._sample_channel(drib["r"], key, IDENTITY, True)
        elif 164 <= f < 215:
            t = f - 163
            u = ease_out(t / 52, 1.5)
            bounce = sum(
                h * math.sin(math.pi * span(t, start, end))
                for start, end, h in [(0, 20, 13), (20, 33, 5), (33, 41, 1.8), (41, 46, 0.55)]
            )
            pos = [10.7 + 20 * ease_out(t / 52, 3), 2 + bounce, 24.1 - 8 * u]
            rot = author.euler([t * 13, 60, 420 * u])
        elif f >= 276:
            pos = [0, 19 + 2 * math.sin((f - 276) * 0.13), 245 - 8 * (f - 276)]
            rot = author.euler([-f * 42, 0, 0])
        elif f >= 215:
            center, tilt = shot_sole(f)
            travel = max(0, CHECK - f)
            squeeze = 1 - 0.32 * pulse(f, CHECK + 2, 2, 8) - 0.10 * span(f, CHECK, CHECK + 4)
            size = [1.12, 1.12, squeeze]
            rot = author.euler([0, 0, -f * 41])
            normal = scale3(tilt[3:6], -1)
            pos = add3(add3(center, scale3(normal, 2 * squeeze)), [0, -2 + travel * 0.25, travel * 6])
        for k, v in zip(out, (pos, rot, size)):
            out[k].append(v)
    return out


def camera(f):
    if f < 25:
        z = dribble(wall._load_pcm(102580, 0)["joints"][2], f)[2]
        return [28 - f * 0.53, 9 + f * 0.18, z - 49], [11, 11, z - 6]
    if f < 55:
        u = ease_out(span(f, 25, 51))
        return lerp3([-21, 10, 55], [7, 12, 32], u), [0, lerp(11, 13, u), 1]
    if f < 96:
        u = smooth(span(f, 56, 87))
        return lerp3([22, 6, 49], [-47, 21, 155], u), [0, 11 + u * 26 + 10 * pulse(f, 76, 18, 17), 0]
    if f < 120:
        u = ease_out(span(f, 96, 125), 1.8)
        return [19 - 30 * u, 60 + u * 5, 56 - 14 * u], [0, 61 + u * 1.6, 4]
    if f < 148:
        u = smooth(span(f, 120, 150))
        return [32 - 114 * u, 10 + 5 * u, 132 - 34 * u], [2, 36 + 9 * u, 7 + 9 * u]
    if f < 215:
        u = ease_out(span(f, 148, STOMP), 2)
        reveal = smooth(span(f, 181, 206))
        drive = ease_in(span(f, STOMP - 5, STOMP), 1.8)
        punch = pulse(f, STOMP + 1, 5, 12)
        eye = lerp3([84, 14, 94], [65, 16, 70], u)
        eye = add3(eye, [-12 * punch, -7 * punch, -9 * punch])
        eye = lerp3(eye, [33, 58, 63], reveal)
        look = lerp3([10, 13, 71], [10, 10, 32], u)
        look[1] += 4 * pulse(f, STOMP - 5, 10, 6) - 4 * drive
        look = add3(look, shake(f, STOMP, 4.2, 5, 17))
        return add3(eye, shake(f, STOMP, 8, 5, 18)), lerp3(look, [12, 4, 30], reveal)
    if f < 276:
        z = shot_sole(f)[0][2]
        u = span(f, 215, CHECK)
        arc = smooth(span(f, CHECK, 275))
        eye = [39 - 9 * arc, 17 + 11 * arc, z + lerp(48, 15, u) + 13 * arc]
        look = [11, 19, z + 2 + max(0, CHECK - f) * 5.6]
        return add3(eye, shake(f, CHECK, 3.8, 4, 16)), look
    z = 245 - 8 * (f - 276)
    return [22 - 0.47 * (f - 276), 19, z - 19], [0, 20, z + 1]


def roll(f):
    return (
        -8 + f * 0.32
        if f < 25
        else 8 * math.sin(f * 0.072)
        if f < 148
        else -9 * pulse(f, 162, 14, 6) + 4 * pulse(f, 168, 4, 11)
        if f < 215
        else 9 * math.sin((f - 215) * 0.077)
    )


def arm_spread(side, rise, wind, load, sink):
    return 25 + 68 * rise + 28 * wind + load * (57 + 7 * side) - sink * 18


def defender(nodes):
    rig = wall.body_rig(nodes)
    j = wall.make_empty_joints(nodes, FRAMES)
    j["root"]["t"] = [HIDDEN] * FRAMES
    j["root"]["s"] = [[1] * 3] * FRAMES
    for f in range(25, 276):
        coil = smooth(span(f, 28, 49)) * (1 - smooth(span(f, 54, 62)))
        rise = ease_out(span(f, 56, 84), 1.7)
        spread = ease_out(span(f, 54, 65))
        if f >= 74:
            torso, _, load, _, sink, wind, up = stance(f)
            j["root"]["t"][f] = add3(torso.child([0, -10, 0]).position, [0, up * 9, 0])
            j["root"]["r"][f] = torso.rotation
            j["root"]["s"][f] = [0.86] * 3
        else:
            load = sink = wind = up = 0
            j["root"]["t"][f] = [0, 37 * rise, 0]
        j["waist"]["t"][f] = [0, rig["leg"] * (0.92 - 0.33 * coil) + 1.4, 0]
        pose = {
            "waist": [6 + 12 * coil - 8 * spread, 14 * (1 - spread), 0],
            "chest": [6 + 8 * coil - 7 * spread, -22 * coil, 0],
            "head": [-9 - 12 * coil + 11 * spread, -14 + 18 * coil, 0],
        }
        for side, s in (("L", 1), ("R", -1)):
            pose.update(
                wall.arm(side, 62 + 6 * coil - 91 * spread, 9 + 48 * coil - 17 * spread, 20 + 68 * coil, 58 * coil)
            )
            if f >= 74:
                opening = arm_spread(s, up, wind, load, sink)
                pose.update(wall.arm(side, 90 - opening, 14 - 22 * s * load, 39 + 25 * up))
            else:
                pose["arm1" + side][2] += 9 * math.sin(f * 0.36) * spread
        for key, angles in pose.items():
            j[key]["r"][f] = author.euler(angles)
        for side, s in (("L", 1), ("R", -1)):
            kit.place_foot(
                j,
                side,
                f,
                [
                    s * (rig["hip"] + 1.8),
                    1.45 + rise * (1 + s) + load * (1 + s) * 2.8,
                    s * (1.1 + rise * 2 + load * 2),
                ],
                foot_frame=author.euler([rise * 42, s * 16, 0]),
            )
    return j


def attacker(nodes, body):
    j = wall.make_empty_joints(nodes, FRAMES)
    drib = wall._load_pcm(102580, body)["joints"]
    j["root"]["t"] = [HIDDEN] * FRAMES
    j["root"]["s"] = [[1] * 3] * FRAMES
    for f in [*range(25), *range(148, 215)]:
        key = approach(f)
        fall = ease_in(span(f, 162, STOMP), 1.5)
        flat = smooth(span(f, 162, STOMP))
        spring = pulse(f, 193, 5, 7)
        j["root"]["s"][f] = [1 + flat * 0.34, 1 + flat * 0.37, 1 - flat * 0.81 + spring * 0.18]
        j["root"]["t"][f] = lerp3(dribble(drib[2], f), [11, 1.65 + spring, 32], fall)
        j["root"]["r"][f] = author.euler([-90 * fall, 90 * fall, 0])
        j["waist"]["t"][f] = [0, 0, 0]
        for node, src in zip(nodes[1:], drib[1:]):
            name = node["name"]
            rot = wall._sample_channel(src.get("r"), key, node["r"], True)
            target = IDENTITY
            if name.startswith("leg1"):
                target = author.axis(2, 28 if name.endswith("L") else -28)
            elif name.startswith("arm1"):
                target = author.axis(2, 22 if name.endswith("L") else -22)
            j[name]["r"][f] = kit.blend_rotation(rot, target, fall) if fall else rot
    return j


def write_pack(folder, prefix, index, slots):
    path = DATA / folder
    code = ACT * 100 + index
    name = f"{prefix}{code}.pac"
    kit.write_pac(path / name, slots)
    kit.add_pack_entries(path / "pack.json", [{"code": code, "file": name}])


def motion():
    rig = "model/pac/cmr/cmr10200000.pac/00.nsbmd"
    cam = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll)

    def clips(label):
        return kit.clip_table([(nn + label, s, e) for nn, s, e in CUTS], 0.5)

    write_pack(
        "model/pac/cmr",
        "cmr",
        0,
        [("00.nsbmd", (DATA / rig).read_bytes()), ("01.nsbca", cam), ("02.ctb", clips("_cm"))],
    )

    def animation(folder, prefix, index, ctb, joints):
        data = author.build_nsbca(prefix, len(joints[0]["t"]), joints)
        write_pack(
            folder,
            prefix,
            index,
            [
                ("00.bin", b""),
                ("01.ctb", ctb),
                ("02.nsbca", data),
                ("03.bin", b""),
                ("04.bin", b""),
                ("05.bin", b""),
            ],
        )

    ball = ball_track()
    j = wall.make_empty_joints(kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd"), FRAMES)
    j["waist"] = ball
    animation("model/pac/bal_pac", "bal", 0, clips("_bl"), list(j.values()))
    for body in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body:02d}00.nsbmd")
        tracks = [{"t": [], "r": []} for n in nodes]
        tracks[0]["s"] = []
        ranges = []
        for role, poses, active in (
            ("df", defender(nodes), ("01", "02", "03", "04", "05", "06")),
            ("at", attacker(nodes, body), ("00", "05")),
        ):
            for nn, s, e in CUTS:
                start = len(tracks[0]["t"])
                keys = range(s, e + 1) if nn in active else [95]
                for dest, node in zip(tracks, nodes):
                    src = poses[node["name"]]
                    for channel in dest:
                        dest[channel].extend(src[channel][k] if channel in src else [1, 1, 1] for k in keys)
                ranges.append((f"{nn}_{role}_s0", start, start + len(keys) - 1))
        animation("model/char/pcm", "pcm", body, kit.clip_table(ranges, 0.5), tracks)
    return ball


EFFECT_CUTS = ((2, 3, 4, 5, 6), (1, 2, 3, 4), (5,), (6, 7))


class Effect:
    def __init__(self, slot, label):
        self.slot, self.label = slot, label
        self.parts = []
        self.keys = []
        self.clips = []
        for nn, s, e in CUTS:
            if int(nn) in EFFECT_CUTS[slot - 1]:
                self.clips.append((nn + "_ef", len(self.keys), len(self.keys) + e - s))
                self.keys.extend(range(s, e + 1))

    def part(self, name, texture, mesh, solid=False):
        p = wall.Part(
            name,
            texture,
            mesh,
            (17 if self.slot == 1 else 34) + len(self.parts),
            31 if solid else 30,
            repeat=(solid, solid),
        )
        self.parts.append(p)
        return p

    def save(self):
        length = len(self.keys)
        meshes, mats = [], []
        # Local units keep the effect tracks within the DS fx16 range.
        unit = 32
        joints = [{"t": [[0, 0, 0]] * length, "r": [IDENTITY] * length, "s": [[unit] * 3] * length}]

        def const(v):
            return {"info": 0x2000 | length, "const": v}

        for p in self.parts:
            polygons = [[(scale3(pos, 1 / unit), uv, rgb) for pos, uv, rgb in poly] for poly in p.polygons]
            meshes.append(
                dict(
                    name=p.name,
                    texture=p.texture,
                    polygons=polygons,
                    polyId=p.poly_id,
                    alpha=p.max_alpha,
                    **p.material,
                )
            )
            joints.append(
                {
                    "t": [scale3(p.t[f], 1 / unit) for f in self.keys],
                    "r": [p.r[f] for f in self.keys],
                    "s": [p.s[f] for f in self.keys],
                }
            )
            mats.append(
                {
                    "name": p.name,
                    "diffuse": const(32767),
                    "ambient": const(32767),
                    "specular": const(0),
                    "emission": const(0),
                    "alpha": {"info": length, "data": [p.alpha[f] for f in self.keys]},
                }
            )
        mesh = effectmodel.build(self.label, meshes, art.textures(p.texture for p in self.parts))
        anim = nsbca.parse(author.build_nsbca(self.label, length, joints))
        for node in anim["anims"][0]["nodes"]:
            for axis in node.get("t", []):
                if "values" in axis and all(-32768 <= v <= 32767 for v in axis["values"]):
                    axis["fx16"] = True
            for axis in node.get("s", []):
                if "values" in axis and all(-32768 <= v <= 32767 for pair in axis["values"] for v in pair):
                    axis["fx16"] = True
        mat = nsbma.encode(
            {
                "format": "nsbma",
                "version": 1,
                "anims": [{"name": self.label, "frames": length, "flag": 1, "materials": mats}],
            }
        )
        write_pack(
            "effect3d/eff",
            "eff",
            self.slot,
            [
                ("00.efct", wall.EFCT_HEADER),
                ("01.nsbmd", mesh),
                ("02.ctb", kit.clip_table(self.clips, 0.5)),
                ("03.nsbca", nsbca.build(anim)),
                ("04.nsbma", mat),
                ("05.bin", b""),
                ("06.bin", b""),
            ],
        )


class Bone:
    def __init__(self, position, rotation=IDENTITY):
        self.position = position
        self.rotation = rotation

    def child(self, offset, angles=(0, 0, 0)):
        return Bone(
            add3(self.position, apply3(offset, self.rotation)), author.mul3(author.euler(angles), self.rotation)
        )


def leg_bone(start, end):
    axis = kit.unit(sub3(start, end))
    right = kit.unit(kit.cross(axis, [0, 0, 1] if abs(axis[2]) < 0.96 else [0, 1, 0]))
    return Bone(start, kit.basis(right, axis, kit.cross(right, axis)))


def knees(hip, ankle, side):
    axis = kit.unit(sub3(ankle, hip))
    pole = [side * 0.29, axis[2], -axis[1]]
    bend = kit.unit(sub3(pole, scale3(axis, kit.dot(pole, axis))))
    reach = math.dist(hip, ankle) / 2
    return add3(lerp3(hip, ankle, 0.5), scale3(bend, math.sqrt(max(1, 16**2 - reach**2))))


def stomp_stride(f):
    return smooth(span(f, 125, 144)) * (1 - smooth(span(f, 182, 193)))


def stance(f):
    shot = f >= 215
    strike = ease_in(span(f, STOMP - 5, STOMP), 2.3) if not shot else 0
    load = smooth(span(f, 121, 144)) * (1 - strike)
    sink = pulse(f, CHECK + 3, 4, 15) if shot else 1.35 * pulse(f, STOMP + 2, 5, 18)
    wind = pulse(f, 126, 7, 11)
    rise = pulse(f, 83, 15, 13)
    pos = [-6 * load + 3 * sink, 44 + 4 * load - 7 * sink + 1.3 * math.sin(f * 0.16) - 5 * wind, 1 + 7 * sink]
    pos = add3(pos, scale3([3 * load, 0, 12], stomp_stride(f)))
    torso = Bone(
        pos, author.euler([3 * math.sin(f * 0.17) - 12 * load + 18 * sink, -23 * load + 17 * strike, 11 * load])
    )
    nod = 18 * pulse(f, 97, 6, 9) - 11 * pulse(f, 106, 5, 9)
    neck = torso.child([0, 20, 2], [8 + nod + 7 * load, 9 * math.sin(f * 0.12) + 16 * load, -6 * load])
    return torso, neck, load, strike, sink, wind, rise


def giant():
    model = Effect(1, "mason")

    def piece(name, mesh):
        part = model.part(name, "masonry", mesh, True)
        part.material.update(cull="front", depthUpdate=True)
        return part

    body = piece("chest", art.torso())
    head = piece("head", art.head())
    face = piece("gaze", art.features())
    face.material["cull"] = "none"
    limbs = {}
    for s, tag in ((-1, "R"), (1, "L")):
        limbs[s] = (
            piece("upperArm" + tag, art.arm()),
            piece("forearm" + tag, art.forearm()),
            piece("fist" + tag, art.fist(s)),
            piece("thigh" + tag, art.thigh()),
            piece("calf" + tag, art.calf()),
            piece("foot" + tag, art.foot()),
        )

    def pose(f):
        torso, neck, load, strike, sink, wind, rise = stance(f)
        grow = ease_out(span(f, 67, 90), 2.2)

        def place(part, bone, delay=0, length=1, alpha=21):
            join = ease_out(span(f, 67 + delay, 83 + delay))
            if join:
                p = add3(scale3(bone.position, 0.3 + 0.7 * grow), [0, rise * 9 + 14 * (1 - grow), 0])
                p[0] += math.copysign(27 * (1 - join), bone.position[0])
                size = scale3([1, length, 1], (0.28 + 0.72 * grow) * join)
                part.show(f, p, bone.rotation, size, alpha * join)

        place(body, torso, alpha=16)
        place(head, neck, 2, alpha=24)
        place(face, neck, 2, alpha=28)
        for s in (-1, 1):
            arm, forearm, fist, thigh, calf, foot = limbs[s]
            spread = arm_spread(s, rise, wind, load, sink)
            shoulder = torso.child([s * 17, 10, 0], [-6 + s * load * 36 + 9 * math.sin(f * 0.16), 0, s * spread])
            elbow = shoulder.child([0, -15, 0], [-38 - 31 * rise - 17 * sink - 18 * wind, -s * 15, -s * 14])
            wrist = elbow.child([0, -15, 0], [0, s * 16, -s * 8])
            place(arm, shoulder, 3)
            place(forearm, elbow, 4)
            place(fist, wrist, 6)
            sole = Bone([s * 11, 0, 3], kit.yaw(s * 10))
            if s > 0:
                release = smooth(span(f, 182, 193))
                settle = smooth(span(f, 194, 206))
                point = [
                    11,
                    (
                        (29 + 4 * smooth(span(f, 148, 159))) * load
                        - 1.55 * pulse(f, STOMP + 1, 2, 10)
                        + 0.35 * strike
                        + release * 18
                    )
                    * (1 - settle),
                    3 + (load + strike) * 29 - release * 22 - 8 * settle,
                ]
                toe_lift = 22 * load * (1 - smooth(span(f, 138, 155)))
                sole = Bone(point, author.axis(0, -toe_lift - 12 * release * (1 - settle)))
                if f >= 215:
                    sole = Bone(*shot_sole(f))
            hip = torso.child([s * 7, -10, 0]).position
            ankle = sole.child([0, 9, -5]).position
            knee = knees(hip, ankle, s)
            if s > 0:
                knee = lerp3(knee, add3(ankle, [0, 15, 0]), stomp_stride(f))
            place(thigh, leg_bone(hip, knee), 3, math.dist(hip, knee) / 16)
            place(calf, leg_bone(knee, ankle), 4, math.dist(knee, ankle) / 16)
            place(foot, sole, 5, alpha=23)

    for f in model.keys:
        if f >= 67:
            pose(f)
    model.save()
    return {p.name: p.t for p in model.parts}


def glow(effect, bones, sources):
    for i, name in enumerate(sources):
        light = effect.part(f"wisp{i}", "mote", art.motes())
        side = 1 if i % 2 else -1
        for f in effect.keys:
            if not 78 <= f < 276:
                continue
            close = 96 <= f < 120
            shot = f >= 215
            if shot and f < CHECK - 4:
                continue
            life = 14 if effect.slot >= 3 else 21
            age = (f + 7 * i + i // 3) % life
            origin = max(78, f - age)
            if shot:
                origin = max(215, origin)
            u = age / life
            a = origin * 2.39 + i * 1.43
            speed = 1 + 1.8 * pulse(f, STOMP + 5, 6, 16) + pulse(f, CHECK + 4, 4, 11)
            source = bones["head" if close else name][origin]
            if close:
                offset = [side * (7 + 6 * u), -7 + 19 * u + 3 * math.cos(a), 4 + 3 * math.sin(a)]
            elif effect.slot >= 3:
                radius = 7 + u * (7 + 6 * speed)
                offset = [radius * math.cos(a), 5 + u * 13 * speed, radius * math.sin(a)]
            else:
                offset = [side * (4 + u * 13) + 3 * math.sin(a), -2 + u * 20, 5 + 6 * math.cos(a)]
            pos = add3(source, offset)
            scale = 1.9 if close or shot else 4.4 if effect.slot == 2 else 3.1
            strength = math.sin(math.pi * u) ** 0.62
            light.billboard(
                f, pos, camera(f)[0], scale * (0.6 + 0.5 * strength), 30 * strength, side * age * 3 + i * 49
            )


def summon(bones):
    effect = Effect(2, "mortar")
    quad = stone.build_billboard_quad()
    aura = effect.part("spirit", "aura", quad)
    halo = effect.part("bloom", "flare", quad)
    ring = effect.part("pressure", "quake_ring", stone.build_ground_quad())
    spark = effect.part("visor", "flare", quad)
    bricks = [effect.part(f"block{i}", "masonry", art.block(0, 0, 0, 7, 3.5, 4, 0.45), True) for i in range(8)]
    for f in effect.keys:
        eye = camera(f)[0]
        if f < 96:
            charge = smooth(span(f, 32, 54))
            expand = ease_out(span(f, 56, 87))
            fade = 1 - 0.59 * smooth(span(f, 81, 95))
            radius = (16 + 43 * expand) * (1 + 0.06 * math.sin(f * 1.8))
            center = [0, 11 + expand * 29, -6]
            aura.show(
                f,
                center,
                kit.billboard(center, eye, 7 * math.sin(f * 0.5)),
                [radius, radius * 1.27, 1],
                27 * charge * fade,
            )
            pos = [0, 11 + expand * 29, 10 + expand * 18]
            strength = 0.24 * charge * fade + 0.89 * pulse(f, 71, 5, 7)
            halo.billboard(f, pos, eye, radius * 1.5, strength * 31, f * 6)
            t = span(f, 53, 83)
            ring.show(f, [0, 0.55, 0], kit.yaw(f * 5), 4 + 67 * ease_out(t), 27 * (1 - t) * charge)
            for i, brick in enumerate(bricks):
                u = span(f, 43 + i * 2, 77 + i)
                a = i * 2.4 + u * 5
                r = (18 + 20 * math.sin(math.pi * u)) * (1 - ease_in(u, 4))
                p = [r * math.cos(a), u * (31 + 6 * i), r * math.sin(a)]
                brick.show(
                    f,
                    p,
                    author.euler([30 * i + 210 * u, 120 * i + 390 * u, 60 * u]),
                    1.6 * math.sin(math.pi * u),
                    31,
                )
        elif f < 148:
            center = [0, 43, -14]
            aura.show(
                f,
                center,
                kit.billboard(center, eye, 6 * math.sin(f * 0.48)),
                [63, 78, 1],
                13 + 4 * math.sin(f * 0.94),
            )
        if 99 <= f <= 114:
            pos = [lerp(-6, 6, span(f, 99, 114)), 65, 12]
            spark.billboard(f, pos, eye, 4.4 * pulse(f, 107, 6, 5), 21, 6 * f)
    glow(
        effect,
        bones,
        ["forearmR", "forearmL", "fistR", "fistL", "head", "head", "calfR", "calfL", "upperArmR", "upperArmL"],
    )
    effect.save()


def impacts(ball, bones, shot):
    effect = Effect(4, "deflect") if shot else Effect(3, "stomp")
    quad = stone.build_billboard_quad()
    ring = effect.part("shock", "quake_ring", quad)
    flash = effect.part("impact", "flare", quad)
    if shot:
        swirl = effect.part("spin", "grind_swirl", quad)
        cone = effect.part("wind", "air_cone", stone.build_air_cone_mesh())
    else:
        crack = effect.part("split", "stomp_crack", stone.build_ground_quad())
        chunks = [effect.part(f"earth{i}", "turf_slab", stone.build_boulder_mesh(), True) for i in range(6)]
        stars = [effect.part(f"star{i}", "gold", art.star(), True) for i in range(3)]
    dust = [effect.part(f"smoke{i}", "dust_puff", quad) for i in range(6)]
    sparks = [effect.part(f"burst{i}", "stone_spark", stone.build_spark_quad()) for i in range(6)]
    for f in effect.keys:
        eye = camera(f)[0]
        center = add3(ball["t"][f], [0, 2, 0])
        if 215 <= f < CHECK or f >= 276:
            cone.show(f, center, author.axis(2, f * 24), 1, 30)
            ring.show(f, add3(center, [0, 0, 5 + f % 9]), IDENTITY, 5 + f % 9, 24 - 2 * (f % 9))
            continue
        age = f - (CHECK if shot else STOMP)
        if age < 0:
            if not shot and age >= -6:
                base = bones["footL"][f]
                for i, spark in enumerate(sparks):
                    a = math.tau * i / len(sparks)
                    point = add3(base, [9 * math.cos(a), 1, 13 * math.sin(a)])
                    spark.show(
                        f,
                        point,
                        kit.ribbon(point, add3(point, [0, 1, 0]), eye),
                        [2.6, 7 + 4 * (age + 6), 1],
                        (age + 6) * 5,
                    )
            continue
        origin = shot_sole(f)[0] if shot else [11, 0.6, 32]
        if not shot and age >= 22:
            appear = ease_out(span(age, 22, 27))
            for i, star in enumerate(stars):
                a = i * math.tau / 3 + age * 0.25
                pos = [-1 + math.sin(a) * 8, 7 + math.cos(a) * 1.6, 32 + math.cos(a) * 6]
                star.billboard(f, pos, eye, (2.5 + 0.6 * math.sin(2 * a)) * appear, 31, age * 13)
        if shot:
            phase = age % 12 / 12
            ring.show(f, add3(origin, [0, 0, 2]), IDENTITY, 5 + 13 * ease_out(phase), 28 * (1 - phase))
            swirl.billboard(f, add3(center, [2, 0, 1]), eye, 6.2 + math.sin(f), 27, age * 34)
        else:
            crack.show(f, origin, IDENTITY, 14 + 26 * ease_out(span(age, 0, 6)), 30)
            for i, chunk in enumerate(chunks):
                t = span(age, 0, 17 + i * 2)
                a = i * math.tau / 6 + 0.14
                r = 10 + ease_out(t, 1.5) * (17 + 2 * i)
                h = 4 * t * (1 - t) * (10 + (i * 7) % 13)
                p = add3(origin, [r * math.cos(a), h, r * math.sin(a)])
                rot = author.euler([i * 66 + t * 340, t * (260 - 100 * i), i * 20 + 220 * t])
                chunk.show(f, p, rot, (0.43 + i * 0.052) * (1 - ease_in(t, 4)), 31)
            ring.show(
                f,
                add3(origin, [0, 1, 0]),
                author.axis(0, 90),
                10 + 60 * ease_out(span(age, 0, 13), 1.8),
                31 * (1 - age / 16),
            )
        flash.billboard(
            f,
            add3(origin, [3, 1, 3] if shot else [8, 4, 8]),
            eye,
            13 if shot else 34,
            30 * pulse(age, 1, 2, 9) + (12 if shot else 0),
            f * 8,
        )
        for i, (cloud, spark) in enumerate(zip(dust, sparks)):
            a = i * math.pi / 3 + 0.2
            t = (age + i * 3) % 18 / 18 if shot else span(age, 0, 22 + i * 2)
            r = ease_out(t) * (14 if shot else 25) + (2 if shot else 8)
            p = add3(
                origin, [r * math.cos(a), r * math.sin(a) if shot else 2 + 7 * t, 4 if shot else r * math.sin(a)]
            )
            cloud.billboard(
                f, p, eye, (3 + 8 * t) if shot else (8 + 14 * t), (25 if shot else 30) * (1 - t), i * 69 + 110 * t
            )
            t = ((age + 2 * i) % 10) / 10 if shot else span(age, 0, 11 + i)
            a += age * 0.09 if shot else 0.1
            ray = [math.cos(a), math.sin(a), 0.4] if shot else [math.cos(a), 0.4 + i % 3 * 0.3, math.sin(a)]
            p = add3(origin, scale3(ray, (3 + 10 * t if shot else 10 + 27 * t)))
            spark.show(f, p, kit.ribbon(p, add3(p, ray), eye), [2, 10 - 6 * t, 1], 30 * (1 - t))
    glow(effect, bones, ["footL"] * 5 + ["calfL"] * 2)
    effect.save()


PSYCHO_AURA = (
    "aura",
    1.98,
    118,
    0.42,
    [
        ("046", 315, 1.04, 1, 0),
        ("046", 316, 1.12, 0.94, 0.04),
        ("006", 58, 1.03, 0.44, 0.70),
        ("2670", 6, 1.07, 0.40, 0.80),
    ],
)
SOUNDS = [
    PSYCHO_AURA if s[0] == "wall_rise" else s
    for s in wall.SOUND_SPECS
    if s[0] not in ("knock", "thud", "trench_rip")
]
SOUNDS += [
    ("mortar", 0.43, 98, 0.17, [("2680", 7, 1.31, 1, 0), ("2680", 15, 1.42, 0.79, 0.06)]),
    ("gleam", 0.72, 99, 0.31, [("2560", 5, 1.71, 1, 0), ("006", 54, 1.72, 0.4, 0.05)]),
    (
        "crush",
        1.22,
        126,
        0.48,
        [
            ("2680", 9, 0.71, 1.12, 0),
            ("2680", 11, 0.68, 1.2, 0),
            ("006", 52, 0.67, 0.97, 0.024),
            ("2680", 14, 0.96, 0.88, 0.055),
            ("2670", 7, 1.2, 0.64, 0.10),
            ("2680", 15, 1.11, 0.71, 0.32),
        ],
    ),
    ("pop", 0.47, 96, 0.18, [("006", 55, 1.51, 1, 0), ("2680", 8, 1.85, 0.45, 0.03)]),
]
CUES = {
    0: [(3, "drib_tap"), (11, "drib_tap"), (19, "drib_tap")],
    1: [(0, "zoom_hit"), (9, "aura"), (20, "mortar")],
    2: [(3, "mortar"), (10, "mortar"), (16, "lock"), (23, "stomp")],
    3: [(0, "zoom_hit"), (8, "gleam")],
    4: [(0, "windup"), (10, "mortar"), (18, "approach")],
    5: [
        (0, "drib_tap"),
        (6, "windup"),
        (16, "stomp"),
        (17, "crush"),
        (22, "mortar"),
        (36, "windup"),
        (42, "pop"),
        (46, "drib_tap"),
        (54, "drib_tap"),
    ],
    6: [(0, "sb_whoosh"), (8, "approach"), (19, "shot"), (22, "mortar"), (33, "lock")],
    7: [(0, "sb_whoosh"), (14, "approach")],
}


def script(shot):
    defender_id = "L1" if shot else "L2"
    last = 6 if shot else 5
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    " + c for c in commands)

    if not shot:
        add("set &L1, op_4011(1, 0)")
    add(
        f"set &{defender_id}, op_4011(2, 0)",
        "set &L4, op_4012(2)",
        "fade_out 1",
        f"op_304a {ACT}",
        "op_3047",
        f'load_se_bank 2, "{BANK}"',
        f"if eq(op_4003(L1), {2 if shot else 1}) {{",
        "    op_3074 5",
        "}",
    )
    players = [(defender_id, 1, "df")]
    if not shot:
        players.insert(0, ("L1", 2, "at"))
    for player, kind, _ in players:
        add(
            f"create_player {player}, 0, {kind}",
            f"load_player_motion {player}, 0",
            f"set_player_pos {player}, 0, 0.0, 0.0, 0.0",
        )
    add(
        "wait_chars_loaded &",
        "load_ball 0, 0",
        "load_ball_motion 0",
        "set_ball_pos 0, 0.0, 0.0, 0.0",
        "load_effect 0, 0, 4",
        "set_effect_mode 0, 4",
        "set_effect_pos 0, 128.0, 96.0, -150.0",
        "set_effect_scale 0, 8.0",
        'play_effect_clip 0, "00", 1',
    )
    assets = (1, 2, 4 if shot else 3)
    for slot, asset in enumerate(assets, 1):
        add(f"load_effect {slot}, {asset}", f"set_effect_pos {slot}, 0.0, 0.0, 0.0")
    add(
        "setup_begin &",
        f'load_sprite 0, "mbv_c{SLOT}"',
        "set_sprite_pos 0, 370, 162",
        "show_sprite 0, 1",
        "op_3087 0, 50, 0",
    )
    if shot:
        add(
            "if eq(op_4119(), 1) {",
            '    op_3070 "ブロック シュートをパワーダウン"',
            '    load_sprite 1, "mbv_c002"',
            "}",
            "else 1",
            "if eq(op_4119(), 2) {",
            '    op_3070 "ブロック 成功"',
            '    load_sprite 1, "mbv_c004"',
            "}",
            "set_sprite_pos 1, 300, 157",
            "show_sprite 1, 1",
        )
    add(
        f"op_3078 {defender_id}",
        "op_3079",
        f"nameplate_create 0, {defender_id}, L4",
        "nameplate_show 1",
        "setup_end &",
        f'set &L3, sub(op_4005("0{last}_cm"), 12)',
        "fade_in 1 &",
    )
    sounds = {s[0]: i + 1 for i, s in enumerate(SOUNDS)}
    for cut in (7 if shot else 0, 1, 2, 3, 4, last):
        add("timeline 0 {", "    at_frame 0 {")
        if cut in (1, 2, 3, 4, 5):
            add(f"        set_effect_mode 0, {4 if cut in (2, 4) else 0} &")
        for player, _, role in players:
            add(
                f'        play_player_clip {player}, 0, "0{cut}_{role}_s0" &',
                f"        op_3083 {player}, 0, {int(cut in ((0, 5) if role == 'at' else (1,)))} &",
            )
        add(f'        play_ball_clip 0, "0{cut}_bl" &', f"        op_3081 0, {int(cut in (0, 5))} &")
        for slot, asset in enumerate(assets, 1):
            active = EFFECT_CUTS[asset - 1]
            if cut in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &")
                add(f'        play_effect_clip {slot}, "0{cut}_ef", 2 &')
            else:
                add(f"        set_effect_pos {slot}, 0.0, -300.0, 0.0 &")
        add(f'        op_3048 "0{cut}_cm" &', "    }")
        events = [(2 * t, f"play_se 2, {sounds[name]} &") for t, name in CUES[cut]]
        if cut == 1:
            events += [(5, "move_sprite 0, 128, 162, 14")]
        if cut == 2:
            events += [(4, "op_3077 1 &")]
        if cut == 5 or (cut == 4 and shot):
            exit_tick = 2 * (STOMP + 8 - CUTS[5][1]) if cut == 5 else 37
            events += [(exit_tick, "move_sprite 0, -115, 162, 16")]
        if cut == 6:
            events += [(46, "move_sprite 1, 48, 157, 10"), (89, "move_sprite 1, -160, 157, 16")]
        lines.append(wall._format_at_frames(events).rstrip())
        if cut == last:
            add("    at_frame L3 {", "        fade_out 1", "    }")
        add("}")
    if not shot:
        add("if eq(op_4013(), 1) {", "    play_se 0, 31 &", "}", "else 1 {", "    play_se 0, 32 &", "}")
    for player, _, _ in players:
        add(f"free_player {player}, 0")
    add("free_ball 0", *(f"free_effect {i}" for i in range(4)), "free_sprite 0")
    if shot:
        add("free_sprite 1")
    add("nameplate_destroy")
    if shot:
        add("if eq(op_4119(), 2) {", "    op_4060 L1", "}")
    else:
        add("switch op_401a() {", "    case 2, 1, 2, 8", "    op_304d L1, L2", "    break 2", "}")
    add("op_304c")
    return "\n".join(lines) + "\n}\n"


def lettering():
    glyphs = [
        ("コ", 257, (37, 53), (26, 33)),
        ("ン", 322, (128, 143), (65, 71)),
        ("ス", 275, (73, 90), (40, 47)),
        ("ト", 275, (92, 105), (48, 53)),
        ("ラ", 275, (107, 122), (54, 61)),
        ("ク", 275, (141, 157), (70, 77)),
        ("ション", 368, (102, 157), (57, 77)),
        ("マ", 182, (5, 20), (9, 17)),
        ("ン", 322, (128, 143), (65, 71)),
    ]
    assert "".join(g[0] for g in glyphs) == NAME
    banners, plates = wall.BANNERS, wall.PLATES
    banner = banners / f"mbv_c{SLOT}.png"
    glyph = [kit.cut_glyph(banners / f"mbv_c{i:03d}.png", kit.BANNER_INK, *b) for _, i, b, _ in glyphs]
    gaps = [1] * (len(glyph) - 1)
    assert kit.lay_out(glyph, gaps, 0)[1] <= 188
    kit.banner_png(banner, banners / "mbv_c161.png", glyph, gaps, cell=192)
    meta = json.loads((banners / "mbv_c161.json").read_text())
    meta["Cells"][0]["w"] = 192
    banner.with_suffix(".json").write_text(json.dumps(meta, indent=2) + "\n")
    kit.add_pack_entries(banners / "pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    glyph = [kit.cut_glyph(plates / f"mbd_c{i:08d}.png", kit.PLATE_INK, *p) for _, i, _, p in glyphs]
    # Leave the B at columns 79–84 like シューティングスター.
    remove = [(2, 3), (3,), (1,), (3,), (2, 3), (3,), (3, 16), (3, 5), (3,)]
    glyph = [
        {(x - sum(i < x for i in trim), y): v for (x, y), v in g.items() if x not in trim}
        for g, trim in zip(glyph, remove)
    ]
    assert kit.lay_out(glyph, [1] * (len(glyph) - 1), 9)[1] == 77
    template = plates / "mbd_c00000120.png"
    mark = kit.cut_glyph(template, {kit.PLATE_MARK}, 0, 112)
    plate = f"mbd_c{SLOT:08d}.png"
    kit.plate_png(plates / plate, template, glyph, [1] * len(glyph), mark=mark)
    path = plates / "meson.build"
    text = path.read_text()
    if plate not in text:
        before = f"    'mbd_c{SLOT - 1:08d}.png',\n"
        assert before in text
        path.write_text(text.replace(before, before + f"    '{plate}',\n"))


def main():
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("name", "category", "actCode")):
        raise ValueError(f"CMD {SLOT} is occupied")
    # アステロイドベルト sets TP, growth and power. The encounter foul roll reads stCost.
    commands[SLOT] = dict(
        commands[379], id=SLOT, name=NAME, actCode=ACT, actCodeAlt=ACT + 9, stCost=commands[122]["stCost"]
    )
    game.save_commands(commands)
    lettering()
    store = Store()
    for code in (ACT, ACT + 9):
        (store.save if code in store.codes() else store.create)(code, script(code != ACT))
    wall_sfx.install_bank(BANK, SOUNDS)
    ball = motion()
    bones = giant()
    summon(bones)
    impacts(ball, bones, False)
    impacts(ball, bones, True)


if __name__ == "__main__":
    main()
