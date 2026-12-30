"""Lock an articulated gauntlet around the keeper’s fist for Full Metal Punch."""

import re
from math import cos, dist, sin, tau

import hissatsu_kit as kit
import ultima_hand as keeper
from field_moves import Move, body, pose, save_script, stock
from field_sfx import METAL, METAL_BANK
from field_shots import ICE, Effect, texture, zeal
from hissatsu_kit import DATA, add3, apply3, billboard, pulse, scale3, span, sub3
from keeper_lightning import lightning_texture, wrist_bolts
from miniature_heaven_art import stock_texture
from nitro import author, model
from nitro.author import euler, motion, mul3
from zeal_beyond import ramp

STEEL = [
    (38, 40, 53),
    (56, 58, 74),
    (80, 86, 103),
    (104, 115, 129),
    (132, 145, 156),
    (159, 178, 185),
    (192, 205, 209),
    (230, 232, 223),
]
SOURCE = DATA / "effect3d/eff/eff10992001.pac"


def sleeve(radius, width):
    mesh = []
    for i in range(10):

        def ring(j):
            a = j * tau / 10
            shine = 0.72 + 0.24 * cos(2 * a + 0.4)
            return [
                (
                    [r * radius * cos(a), y * width, r * radius * sin(a)],
                    (0.5, 0.5),
                    (shade * shine, shade * shine * 0.76, shade * shine * 0.46),
                )
                for r, y, shade in (
                    (0.74, -1, 0.43),
                    (1, -0.68, 0.96),
                    (1, -0.45, 0.62),
                    (1, 0.42, 0.51),
                    (1, 0.63, 0.83),
                    (0.74, 1, 0.42),
                )
            ]

        a, b = ring(i), ring(i + 1)
        for j in range(len(a) - 1):
            mesh.append([a[j], a[j + 1], b[j + 1], b[j]])
    return mesh


def hand_model():
    doc = model.decode((SOURCE / "01.nsbmd").read_bytes())
    doc["models"][0]["name"] = "steelHand"
    bank = doc["tex0"]
    bank["palData"] = keeper.art._pack_rgb555(STEEL)
    pixels = bytearray(bank["texData"])
    for i, b in enumerate(pixels):
        x, y = i % 32, i // 32
        shade = b & 7
        if x in (11, 21) or y in (3, 16, 27):
            shade = max(0, shade - 1)
        elif x in (12, 22) or y in (4, 17, 28):
            shade = min(7, shade + 1)
        pixels[i] = (b & 248) | shade
    bank["texData"] = bytes(pixels)
    return model.build(doc)


def bracer():
    mesh = []
    profile = [
        (-0.16, 1.9, 0.46),
        (0.04, 2.5, 0.69),
        (0.09, 2.6, 0.98),
        (0.15, 2.5, 0.58),
        (0.23, 2.4, 0.43),
        (0.29, 3.3, 0.66),
        (0.43, 3.7, 0.88),
        (0.46, 3.7, 0.47),
        (0.52, 4.5, 0.97),
        (0.79, 5.6, 0.71),
        (0.83, 5.5, 0.43),
        (0.9, 6.4, 0.91),
        (1.12, 6.5, 0.67),
        (1.21, 5.8, 0.44),
    ]
    for i in range(12):

        def edge(index):
            a = tau * index / 12
            row = []
            for j, (y, r, v) in enumerate(profile):
                c = (0.98, 0.79, 0.47) if j in (1, 2, 7, 8, 11) else (0.95, 0.35, 0.27)
                p = [cos(a) * r, y, sin(a) * r]
                row.append((p, (0.5, 0.5), scale3(c, v * (0.82 + 0.18 * sin(2 * a)))))
            return row

        a, b = edge(i), edge(i + 1)
        for j in range(len(a) - 1):
            mesh.append([a[j], a[j + 1], b[j + 1], b[j]])
    return mesh


def drive_at(t):
    return ramp(t, 100, 109) * (1 - ramp(t, 115, 135))


def wind_at(t):
    return ramp(t, 74, 98) * (1 - ramp(t, 97, 107))


def dive(size):
    j = body(size, keeper.FRAMES)
    path = kit.pose_track(
        [
            (0, [30, 0, -504, -17]),
            (12, [24, 0, -501, -29]),
            (24, [23, 0, -499, -43]),
            (28, [21, 0, -497, -48]),
            (32, [10, 3, -488, -59]),
            (38, [-8, 6, -476, -64]),
            (45, [-24, 2, -467, -51]),
            (50, [-28, 0, -465.5, -46]),
            (61, [-30, 0, -465, -47]),
            (76, [-32, 0, -463, -53]),
            (94, [-33, 0, -464, -67]),
            (99, [-33.8, 0, -463, -56]),
            (104, [-36.5, 0, -460, -34]),
            (106, [-38, 0, -459, -26]),
            (111, [-41, 1.5, -454, -15]),
            (116, [-42, 0.9, -454, -17]),
            (122, [-43, 0, -457, -20]),
            (133, [-44, 0, -461, -25]),
            (145, [-44, 0, -462, -25]),
            (161, [-43, 0, -463, -22]),
            (170, [-43, 0, -463, -13]),
            (201, [-43, 0, -463, -8]),
            (202, [-38, 0, -459, -26]),
            (217, [-42, 0, -485, -22]),
            (235, [-48, 0, -516, -33]),
            (249, [-53, 0, -526, -45]),
            (265, [-54, 0, -526, -48]),
        ],
        keeper.FRAMES,
    )
    for f, (x, y, z, yaw) in enumerate(path):
        t = f if f < 202 else f - 96
        thrust, coil = drive_at(t), wind_at(t)
        compression = pulse(t, 96, 12, 9) + pulse(t, 50, 7, 9) + pulse(t, 122, 6, 11)
        drive = ramp(t, 21, 31)
        landing = ramp(t, 77, 105)

        def sample(key, weight, f=f, yaw=yaw):
            hips = stock(103530, size)["waist"]["t"]
            lo = int(key)
            h = kit.lerp(hips[lo][1], hips[lo + 1][1], key - lo)
            pose(j, size, f, 103530, key, [0, h, 0], weight, yaw)

        sample(2 + 6 * span(t, 0, 16), 1)
        sample(20 + 2 * span(t, 14, 25), ramp(t, 12, 21))
        sample(24 + 8 * span(t, 28, 39), drive)
        sample(48 + 2 * span(t, 42, 52) + 2 * span(t, 68, 94), ramp(t, 39, 51))
        sample(53 + 13 * span(t, 94, 138), landing)
        j["chest"]["r"][f] = mul3(j["chest"]["r"][f], kit.yaw(-24 * coil + 38 * thrust))
        if f >= 211:
            sample(97 + 14 * span(f, 212, 247), ramp(f, 211, 222))
        if f < 202:
            sample(2 + 9 * span(t, 156, 200), ramp(t, 142, 166))
        grounding = 1 - ramp(t, 24, 30) + ramp(t, 41, 50)
        if grounding and f <= 202:
            level = min(
                kit.world_point(j, ["leg3" + side, "leg2" + side, "leg1" + side, "waist"], f)[1]
                for side in ("L", "R")
            )
            j["waist"]["t"][f][1] += (1.8 - level) * grounding
        if f < 202:
            j["waist"]["t"][f][1] -= compression * 0.8
        if 133 <= f < 202:
            for sign, side in [(1, "L"), (-1, "R")]:
                step = ramp(f, 141 if sign == 1 else 155, 155 if sign == 1 else 171)
                planted = kit.lerp3(
                    [sign * 4.3, 1.7, sign * 3.7 - 2.6],
                    [sign * 4.3, 1.7, sign * 2.6],
                    step,
                )
                planted[1] += 1.8 * sin(step * tau / 2)
                kit.place_foot(
                    j,
                    side,
                    f,
                    apply3(planted, kit.yaw(-yaw)),
                    ramp(f, 137, 145),
                    kit.yaw(12 * sign - yaw),
                )
        j["root"]["t"][f] = [x, y, z]
        reach = ramp(t, 26, 48) * (1 - ramp(t, 141, 166)) * (1 - ramp(f, 211, 222))
        if reach:
            shoulder = mul3(j["chest"]["r"][f], mul3(j["waist"]["r"][f], kit.yaw(yaw)))
            recoil = pulse(t, 122, 7, 14)
            direction = [
                -0.86 + 0.45 * thrust - 0.65 * coil,
                0.15 + 0.53 * pulse(t, 41, 14, 14) + 0.35 * thrust - 0.45 * recoil,
                0.86 - 2.49 * coil,
            ]
            rotation = keeper._aim_right_arm(shoulder, direction)
            for name, target in (
                ("arm1R", rotation),
                (
                    "arm2R",
                    euler(
                        [
                            0,
                            8 + 68 * coil + 20 * recoil - 6 * thrust,
                            -5 - 29 * coil - 23 * recoil,
                        ]
                    ),
                ),
                ("arm3R", kit.IDENTITY),
            ):
                j[name]["r"][f] = kit.blend_rotation(j[name]["r"][f], target, reach)
        if 125 <= f < keeper.F_FAIL_0:
            watch = ramp(f, 125, 163)
            j["head"]["r"][f] = mul3(j["head"]["r"][f], euler([-15 * watch, 12 * watch, 0]))
        if size:
            fist = kit.world_point(
                j,
                ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"],
                f,
                [-1.2, 0, 0],
            )
            offset = sub3(keeper.right_fist_at(f), fist)
            contact = ramp(t, 23, 36) * (1 - ramp(t, 157, 170)) * (1 - ramp(f, 220, 241))
            offset[1] *= 0.36
            j["root"]["t"][f] = add3(j["root"]["t"][f], scale3(offset, contact))
    return j


def mount(f):
    fist = keeper.right_fist_at(f)
    t = f if f < 202 else f - 96
    extend = ramp(t, 31, 44) * (1 - ramp(t, 145, 162))
    thrust, coil = drive_at(t), wind_at(t)
    reach = [-6 + 2 * thrust, 2.5 + 3 * thrust, 8.4 - 12 * coil + 6 * thrust]
    return add3(fist, scale3(reach, extend))


def machine():
    joints = motion.decode((SOURCE / "03.nsbca").read_bytes())["anims"][0]["joints"]
    for f in range(keeper.FRAMES):
        joints[1]["t"][f] = mount(f)
        scale_key = round(kit.lerp(33, 58, span(f, 30, 44))) if 30 <= f < 58 else f
        joints[1]["s"][f] = scale3(joints[1]["s"][scale_key], 0.71)
        t = f if f < 202 else f - 96
        roll = ramp(t, 61, 82)
        thrust = drive_at(t)
        open_palm = euler([-9, -31, 48 - 34 * ramp(t, 47, 72)])
        fist = mul3(
            kit.yaw(36 - 44 * thrust),
            euler(
                [
                    65 - 7 * thrust + 12 * wind_at(t),
                    -24 + 10 * thrust - 28 * wind_at(t),
                    0,
                ]
            ),
        )
        joints[1]["r"][f] = kit.blend_rotation(open_palm, fist, roll)
        for i, spread in enumerate((-54, -26, -3, 20, 40)):
            base = 2 * i + 2
            open_at = 43 + 4 * i
            load = 1 - ramp(f, open_at, open_at + 3)
            tip = 1 - ramp(f, open_at + 3, open_at + 5)
            close = ramp(t, 70 - i, 74 - i) * (1 - ramp(f, 211, 221))
            turn = max(load, close)
            curl = max(tip, close)
            if not i:
                root = [33 + 21 * turn, -13, spread + 23 * turn]
                end = [-15, -6, -10 + 85 * curl]
            else:
                root = [84 * turn, 0, spread * (1 - 0.95 * turn)]
                end = [93 * curl, 0, 0]
            joints[base]["r"][f] = euler(root)
            joints[base + 1]["r"][f] = euler(end)
    return joints


def knuckles(hand, f):
    offset = apply3(scale3([0, 22.0, 3.8], hand["s"][f][0]), hand["r"][f])
    return add3(hand["t"][f], offset)


def broken_plates(joints, f):
    from nitro import nsbmd

    mesh = nsbmd.parse(hand_model())["models"][0]
    parents, slots, draws = nsbmd.run_sbc(mesh)
    tris = nsbmd.run_display_list(mesh["shapes"][0]["dl"], mesh["posScale"], draws[0]["slot"])
    plates = {}
    for triangle in tris:
        weights, corners = {}, []
        for point, uv, rgb, _, slot in triangle:
            skin = slots[slot]
            position = [0, 0, 0]
            for bone, weight in skin.get("mix", [(skin.get("node"), 1)]):
                weights[bone] = weights.get(bone, 0) + weight
                vertex = point
                if "mix" in skin:
                    bind = mesh["invBind"][bone]
                    vertex = add3(apply3(point, bind[:9]), bind[9:])
                while bone != 1:
                    vertex = add3(apply3(vertex, joints[bone]["r"][f]), joints[bone]["t"][f])
                    bone = parents[bone]
                position = add3(position, scale3(vertex, weight))
            corners.append((position, [x / 32 for x in uv], rgb))
        bone = max(weights, key=weights.get)
        if bone == 1:
            x, y, _ = [sum(axis) / 3 for axis in zip(*(v[0] for v in corners))]
            bone = 12 + int(x > 0) + 2 * int(y > 5)
        plates.setdefault(bone, []).append(corners)
    return plates


def scatter(track, mesh, start, center, initial, index):
    angle = 2.4 * index
    lateral = (2.2 + 1.35 * cos(angle)) * (1 if index % 2 else -1)
    depth = -1.15 + 0.68 * sin(angle)
    velocity = [0.63 * lateral + 0.78 * depth, 0.26 + 0.53 * (index % 5), 0.63 * depth - 0.78 * lateral]
    radius = max(dist(p, [0, 0, 0]) for face in mesh for p, _, _ in face)
    shrink = min(0.67, 0.24 + radius * 0.036)
    spin = [9 + index % 8, 13 * sin(angle), 18 * cos(angle)]
    for f in range(start, keeper.F_FAIL_1 + 1):
        rotation = mul3(initial, euler(spin))
        scale = 1 - shrink * ramp(f, start + 2, start + 16)
        floor = -scale * min(apply3(v[0], rotation)[1] for face in mesh for v in face)
        velocity[1] -= 0.23
        center = add3(center, velocity)
        if center[1] < floor:
            center[1] = floor
            velocity = scale3(velocity, 0.59)
            velocity[1] = max(0, -velocity[1] * 0.61)
            spin = scale3(spin, 0.51)
        track.show(f, center, rotation, scale, 31)
        initial = rotation


def fragments(move, joints):
    fx = Effect(move, 3, "wreckage")
    start = keeper.F_FAIL_0 + keeper.k(keeper.FAIL_SHATTER_DT)
    f = start - 1
    pos, rot, size = (joints[1][c][f] for c in "trs")
    sc = size[0]

    def world(p):
        return add3(pos, apply3(scale3(p, sc), rot))

    def piece(name, material, mesh, origin, rotation, scale):
        mesh = [[([a * b for a, b in zip(v, scale)], uv, color) for v, uv, color in face] for face in mesh]
        middle = [0.5 * (min(axis) + max(axis)) for axis in zip(*(v[0] for face in mesh for v in face))]
        mesh = [[(sub3(v, middle), uv, color) for v, uv, color in face] for face in mesh]
        track = fx.part(name, material, mesh, opaque=True)
        scatter(track, mesh, start, add3(origin, apply3(middle, rotation)), rotation, len(fx.parts))

    for i, mesh in broken_plates(joints, f).items():
        piece(f"plate{i}", "steel", mesh, pos, rot, size)
    for i, r in enumerate((3.65, 3.16, 3.04, 2.9, 2.52)):
        hinge = joints[2 * i + 2]
        link = add3(hinge["t"][f], apply3(joints[2 * i + 3]["t"][f], hinge["r"][f]))
        piece(f"hinge{i}", "wash", sleeve(r, 1.28), world(link), mul3(hinge["r"][f], rot), size)
    piece("wrist", "wash", sleeve(8.1, 2.6), pos, rot, size)
    piece("socket", "wash", sleeve(5.6, 1.15), world([0, 9, 5.3]), mul3(euler([90, 0, 0]), rot), size)
    origin = keeper.right_fist_at(f)
    piece(
        "brace",
        "wash",
        bracer(),
        origin,
        kit.ribbon(origin, pos, add3(origin, [50, 50, 0])),
        [sc, dist(pos, origin), sc],
    )

    def material(name):
        if name == "steel":
            return stock_texture(name, "effect3d/eff/eff10965001.pac/01.nsbmd", "godhand", "gh3_05")
        return texture(name)

    fx.save(material, clips)


def clips(ranges, speed):
    return kit.clip_table([("04_ef_1" if n == "06_ef" else n, a, b) for n, a, b in ranges], speed)


class FullMetalPunch(Move):
    def __init__(self):
        super().__init__(448, [0, 28, 60, 78, 106, 168, 202, 265])
        self.CUTS = [(f"{i:02}", a, b) for i, (_, a, b) in enumerate(keeper.ALL_CUTS)]
        self.EFFECTS = {2: range(7), 3: [6]}

    def motion(self, joints):
        def assets(folder):
            return {p.name: p.read_bytes() for p in (DATA / folder).iterdir() if p.is_file()}

        ball = assets("model/pac/bal_pac/bal10992001.pac")
        tracks = motion.decode(ball["02.nsbca"])["anims"][0]["joints"]
        hand = joints[1]
        hit, release = 104, 109
        self.ball = tracks[2]["t"]
        for f in range(78, keeper.FRAMES):
            contact = knuckles(hand, f)
            if f < hit:
                distance = (hit - f) * 3.3
                self.ball[f] = add3(knuckles(hand, hit), [0.12 * distance, 0.05 * distance, distance])
            elif f <= release:
                self.ball[f] = contact
            elif f >= keeper.F_FAIL_0:
                shatter = keeper.F_FAIL_0 + keeper.k(keeper.FAIL_SHATTER_DT)
                contact = knuckles(hand, min(f, shatter - 1))
                self.ball[f] = kit.lerp3(contact, add3(self.ball[f], [-42, -6, 0]), span(f, shatter - 1, 233))
            else:
                dt = min(54, f - release)
                self.ball[f] = add3(
                    knuckles(hand, release),
                    [1.5 * dt, (1.8 - 0.025 * dt) * dt, dt * (4.7 + 0.096 * dt)],
                )
                tracks[2]["r"][f] = euler([42 * dt, 11, -26 * dt])
            squash = pulse(f, hit + 1, 2, 4) - 0.56 * pulse(f, release + 2, 2, 5)
            tracks[2]["s"][f] = [
                1 + 0.24 * squash,
                1 + 0.24 * squash,
                1 - 0.37 * squash,
            ]
        ball["02.nsbca"] = author.build_nsbca("punch", keeper.FRAMES, tracks)
        self.pack("model/pac/bal_pac", "bal", 1, ball.items())

        camera = assets("model/pac/cmr/cmr10992000.pac")
        lens = motion.decode(camera["01.nsbca"])["anims"][0]["joints"]
        self.eyes = {}
        for i, (_, a, b) in enumerate(keeper.ALL_CUTS):
            for f in range(a, b + 1):
                x, y, z = self.keeper["root"]["t"][f]
                pivot = [x, y + 13, z]
                palm = hand["t"][f]
                if i == 0:
                    u = span(f, 0, 28)
                    eye = add3(pivot, [-17 - 20 * u, 4 - 11 * u, 11 + 12 * u])
                    aim = add3(pivot, [0, 5 - 6 * u, 1])
                elif i == 1:
                    u = kit.ease_out(span(f, 28, 52))
                    eye = add3(pivot, [27 + 36 * u, 4 - 9 * u, 58 + 23 * u])
                    aim = kit.lerp3(pivot, add3(palm, [0, 13, 1]), 0.22 + 0.34 * u)
                elif i == 2:
                    u = span(f, 60, 78)
                    eye = add3(palm, [19 - 32 * u, 20 + 5 * u, 64 + 12 * u])
                    aim = kit.lerp3(add3(palm, [1, 11, 1]), knuckles(hand, f), u * 0.85)
                elif i == 3:
                    u = ramp(f, 78, 103)
                    eye = add3(pivot, [112 - 22 * u, 7 + 4 * u, 63 - 43 * u])
                    target = kit.lerp3(pivot, knuckles(hand, f), 0.76)
                    aim = kit.lerp3(target, self.ball[f], 0.41 * (1 - u))
                elif i == 4:
                    u = ramp(f, 106, 127)
                    eye = add3(pivot, [69 + 19 * u, 6 + 4 * u, 94 - 33 * u])
                    follow = kit.lerp3(pivot, knuckles(hand, f), 0.63)
                    extension = 0.55 * ramp(f, 106, 116) * (1 - ramp(f, 119, 138))
                    aim = kit.lerp3(follow, self.ball[min(120, f)], extension)
                    aim = kit.lerp3(aim, pivot, ramp(f, 143, 168))
                elif i == 6:
                    eye = add3(pivot, [88, 2, 71])
                    aim = kit.lerp3(pivot, knuckles(hand, f), 0.67)
                    aim = kit.lerp3(aim, self.ball[f], ramp(f, 218, 252) * 0.78)
                else:
                    u = span(f, 168, 200)
                    eye = add3(pivot, [30 - 23 * u, -1, 38 + 10 * u])
                    aim = add3(pivot, [0, 3, 1])
                for beat, power in (
                    (29, 2.2),
                    (50, 2.8),
                    (74, 1.6),
                    (104, 3.4),
                    (109, 4.4),
                    (122, 2.1),
                    (220, 3.4),
                ):
                    shake, target = kit.shake_dual(f, beat, power, decay=4, length=10)
                    eye, aim = add3(eye, shake), add3(aim, target)
                self.eyes[f] = eye
                index = f + i - (2 if i == 6 else 0)
                lens[1]["t"][index] = eye
                lens[1]["r"][index] = billboard(aim, eye)
                lens[3]["t"][index] = aim
        camera["01.nsbca"] = author.build_nsbca("gauntlet", len(lens[1]["t"]), lens)
        self.pack("model/pac/cmr", "cmr", 0, camera.items())

    def fittings(self, joints):
        fx = Effect(self, 2, "hydraulics")
        cuffs = [
            fx.part(f"joint{i}", "wash", sleeve(r, 1.28), opaque=True)
            for i, r in enumerate((3.65, 3.16, 3.04, 2.9, 2.52))
        ]
        wrist = fx.part("cuff", "wash", sleeve(8.1, 2.6), opaque=True)
        armour = fx.part("bracer", "wash", bracer(), opaque=True)
        socket = fx.part("socket", "wash", sleeve(5.6, 1.15), opaque=True)
        core = fx.part("core", "sea_bubble")
        lamp = fx.part("lamp", "sea_glow")
        bolts = [fx.part(f"bolt{i}", "electric", wrist_bolts(i), -0.12) for i in range(2)]
        sparks = fx.part("sparks", "gold_point", zeal.spray(29, 31, True))
        flash = fx.part("impact", "gold_blaze")
        filings = [
            fx.part(
                f"chips{i}",
                "sea_point" if i else "gold_point",
                zeal.spray(43 + i, 24, True),
            )
            for i in range(3)
        ]
        shocks = [fx.part(f"pulse{i}", "sea_pulse") for i in range(2)]
        steam = fx.part("pressure", "sea_glow")
        dust = [fx.part(f"slide{i}", "turf") for i in range(6)]
        jets = [fx.part("plasma", "sea_jet"), fx.part("flame", "gold_jet")]
        rim = fx.part("rim", "gold_pulse")
        for f in fx.keys:
            if 79 <= f < 104 or 109 < f < 131:
                rebound = f > 109
                tip = self.ball[f]
                tail = self.ball[max(109 if rebound else 78, f - 6)]
                rotation = kit.ribbon(tail, tip, self.eyes[f])
                midpoint = kit.lerp3(tail, tip, 0.5)
                intensity = 1 if rebound else 0.42
                for i, jet in enumerate(jets):
                    jet.show(
                        f,
                        midpoint,
                        rotation,
                        [7.5 - i * 3, dist(tip, tail) * 0.55, 1],
                        intensity * (25 + i * 5),
                    )
                rim.show(
                    f,
                    tip,
                    billboard(tip, self.eyes[f]),
                    3 + 0.4 * sin(f),
                    24 * intensity,
                )

            for i, puff in enumerate(dust):
                start = (28 if f < 47 else 47 if f < 89 else 121) + i * (2 if f < 89 else 6)
                if not start <= f < start + 21:
                    continue
                u = span(f, start, start + 21)
                sign = 1 if i % 2 else -1
                floor = self.keeper["root"]["t"][start]
                center = add3(floor, [sign * (3 + 8 * u), 1 + 3 * u, -5 - 5 * u])
                puff.show(
                    f,
                    center,
                    billboard(
                        center,
                        self.eyes.get(f, add3(center, [85, 9, 80])),
                        sign * 53 * u,
                    ),
                    5 + 7 * u,
                    23 * pulse(f, start + 4, 4, 17),
                )
            base = joints[1]
            pos, rot, size = (base[c][f] for c in "trs")
            sc = size[0]
            shatter = keeper.F_FAIL_0 + keeper.k(keeper.FAIL_SHATTER_DT)
            if f >= shatter:
                u = span(f, shatter, shatter + 15)
                point = add3(base["t"][shatter - 1], [0, 3, 9])
                front = billboard(point, self.eyes[f])
                flash.show(f, point, front, 38 - 18 * u, 31 * (1 - ramp(f, shatter, shatter + 8)))
                sparks.show(f, point, front, 16 + 46 * kit.ease_out(u), 31 * (1 - u * u))
                shocks[0].show(f, point, front, 14 + 36 * kit.ease_out(u), 26 * (1 - u))
                for i, spray in enumerate(filings):
                    v = span(f, shatter + 2 * i, shatter + 14 + 4 * i)
                    if 0 < v < 1:
                        anchor = add3(point, [0, -14 * v * v, -10 * v])
                        spray.show(
                            f, anchor, billboard(anchor, self.eyes[f], 55 * i), 9 + 42 * v, 31 * (1 - v * v)
                        )
                continue
            if sc < 0.03:
                continue

            def world(point, pos=pos, sc=sc, rot=rot):
                return add3(pos, apply3(scale3(point, sc), rot))

            alpha = 31 * (1 - ramp(f, 145, 166)) if f < keeper.F_FAIL_0 else 31
            wrist.show(f, pos, rot, sc, alpha)
            for i, cuff in enumerate(cuffs):
                hinge = joints[2 * i + 2]
                local = add3(hinge["t"][f], apply3(joints[2 * i + 3]["t"][f], hinge["r"][f]))
                cuff.show(f, world(local), mul3(hinge["r"][f], rot), sc, alpha)
            center = world([0, 9, 5.3])
            socket.show(f, center, mul3(euler([90, 0, 0]), rot), sc, alpha)
            core.show(f, world([0, 9, 6.7]), rot, sc * 5.3, alpha)
            lamp.show(f, world([0, 9, 6.9]), rot, sc * 7.2, alpha * 0.91)
            origin = keeper.right_fist_at(f)
            length = max(0.1, kit.dot(sub3(pos, origin), sub3(pos, origin)) ** 0.5)
            if length > 0.05:
                armour.show(
                    f,
                    origin,
                    kit.ribbon(origin, pos, add3(origin, [50, 50, 0])),
                    [sc, length, sc],
                    alpha,
                )
            if length > 1:
                for i, tr in enumerate(bolts):
                    tr.show(
                        f,
                        origin,
                        kit.ribbon(origin, pos, add3(origin, [50, 50, 0])),
                        [0.42, length, 1],
                        alpha * 0.35,
                    )
            exhaust = pulse(f, 151, 6, 12)
            clash = max(
                pulse(f, 104, 2, 6),
                pulse(f, 109, 1, 10),
                pulse(f, 74, 1, 5),
                pulse(f, 218, 2, 5),
            )
            flare = max(
                clash,
                exhaust * 0.78,
                max(pulse(f, 48 + 4 * i, 1, 3) for i in range(5)) * 0.38,
            )
            impact = world([0, 9, 9]) if f < 70 else knuckles(base, f)
            if 144 <= f < 166:
                impact = kit.lerp3(impact, origin, ramp(f, 144, 153))
            eye = self.eyes.get(f, add3(impact, [50, 10, 70]))
            front = billboard(impact, eye)
            sparks.show(f, impact, front, 19 + 21 * flare, 31 * flare)
            flash.show(f, impact, front, 9 + 26 * clash, 29 * flare)
            for i, spray in enumerate(filings):
                age = (f - 31 - i * 4) % 14
                u = age / 14
                intensity = max(
                    exhaust,
                    ramp(f, 30, 35) * (1 - ramp(f, 67, 76)),
                    ramp(f, 85, 103) * (1 - ramp(f, 116, 132)),
                )
                point = impact if f >= 78 else world([0, 4 + 6 * i, 7])
                spray.show(
                    f,
                    point,
                    billboard(point, eye, i * 41 + age * 2),
                    6 + 27 * kit.ease_out(u),
                    31 * intensity * (1 - u * u),
                )
            for i, ring in enumerate(shocks):
                beat = max(
                    (b for b in (0, 32, 50, 74, 104, 109, 151, 218) if b + 4 * i <= f),
                    default=0,
                )
                u = span(f, beat + 4 * i, beat + 4 * i + 16)
                ring.show(f, impact, front, 6 + 30 * kit.ease_out(u), 26 * (1 - u))
            steam.show(
                f,
                impact,
                front,
                11 + 6 * clash,
                15 * max(clash, exhaust, pulse(f, 109, 10, 17)),
            )

        def material(name):
            if name == "turf":
                return stock_texture(
                    name,
                    "effect3d/eff/eff10201001.pac/01.nsbmd",
                    "smoke01",
                    "smoke01_pl",
                )
            return lightning_texture(name, ICE) if name == "electric" else texture(name)

        fx.save(material, clips)

    def build(self):
        self.keeper = dive(0)
        keeper._compute_ref_hand_tracks(self.keeper)
        for size in range(3):
            player = dive(size) if size else self.keeper
            self.pack(
                "model/char/pcm",
                "pcm",
                size,
                [
                    ("00.bin", b""),
                    ("01.ctb", keeper.clips("df_s0")),
                    (
                        "02.nsbca",
                        author.build_nsbca("dive", keeper.FRAMES, list(player.values())),
                    ),
                    ("03.bin", b""),
                    ("04.bin", b""),
                    ("05.bin", b""),
                ],
            )
        joints = machine()
        parts = {p.name: p.read_bytes() for p in sorted(SOURCE.iterdir()) if p.is_file()}
        parts["01.nsbmd"] = hand_model()
        parts["03.nsbca"] = author.build_nsbca("steelHand", keeper.FRAMES, joints)
        self.pack("effect3d/eff", "eff", 1, parts.items())
        self.motion(joints)
        self.fittings(joints)
        fragments(self, joints)
        script = (DATA / "script/act/act00109920.act").read_text().replace("mbv_c474", "mbv_c448")
        script = script.replace("op_304a 109920", f"op_304a {self.act}")
        script = re.sub(r'^ +play_effect_clip 3, "(?!04_ef_1).*\n', "", script, flags=re.MULTILINE)
        script = re.sub(
            r"^ +(?:load_effect|play_effect_clip|free_effect|set_effect_pos) [45]\b.*\n",
            "",
            script,
            flags=re.MULTILINE,
        )
        script = script.replace("3D_9920", METAL_BANK)
        script = re.sub(r" +at_frame \d+ \{\n +play_se 2, \d+ &\n +\}\n", "", script)
        sounds = {name: i for i, (name, *_) in enumerate(METAL, 1)}
        for cut, beats in (
            ("00_cm", [(6, "plant"), (40, "ratchet"), (49, "launch")]),
            (
                "01_cm",
                [
                    (4, "plant"),
                    (14, "steel"),
                    (33, "ratchet"),
                    (41, "ratchet"),
                    (45, "land"),
                    (49, "ratchet"),
                    (57, "ratchet"),
                ],
            ),
            ("02_cm", [(10, "ratchet"), (19, "ratchet"), (27, "lock")]),
            ("03_cm", [(17, "incoming"), (50, "clash")]),
            ("04_cm", [(4, "launch"), (31, "land"), (80, "retract"), (109, "plant")]),
            ("05_cm", [(12, "plant")]),
            ("04_cm_1", [(5, "resist"), (35, "rupture"), (66, "land"), (78, "clatter"), (94, "clatter")]),
        ):
            marker = f'                op_3048 "{cut}" &\n            }}'
            assert marker in script
            events = "".join(
                f"\n            at_frame {frame} {{\n                play_se 2, {sounds[name]} &\n            }}"
                for frame, name in beats
            )
            script = script.replace(marker, marker + events)
        save_script(self.act, script)
