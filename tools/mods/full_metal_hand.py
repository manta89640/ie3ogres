"""Mount steel cuffs and a locking mechanism on the articulated God Hand."""

import re
from math import cos, sin, tau

import hissatsu_kit as kit
import ultima_hand as keeper
from field_moves import Move, body, pose, save_script, stock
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


def dive(size):
    j = body(size, keeper.FRAMES)
    path = kit.pose_track(
        [
            (0, [30, 0, -504, -17]),
            (12, [24, 0, -501, -29]),
            (24, [23, 0, -499, -43]),
            (33, [16, 1, -493, -54]),
            (54, [-6, 6, -479, -59]),
            (77, [-24, 4, -468, -49]),
            (90, [-33, 1, -463, -36]),
            (99, [-37, 0, -469, -21]),
            (113, [-41, 0, -479, -18]),
            (137, [-42, 0, -484, -25]),
            (170, [-42, 0, -484, -13]),
            (201, [-42, 0, -484, -8]),
            (202, [-39.5, 0, -474, -18]),
            (217, [-42, 0, -485, -22]),
            (235, [-48, 0, -516, -33]),
            (249, [-53, 0, -526, -45]),
            (265, [-54, 0, -526, -48]),
        ],
        keeper.FRAMES,
    )
    for f, (x, y, z, yaw) in enumerate(path):
        t = f if f < 202 else f - 96
        compression = pulse(t, 99, 9, 18)
        drive = ramp(t, 21, 35)
        landing = ramp(t, 77, 99)

        def sample(key, weight, f=f, yaw=yaw):
            hips = stock(103530, size)["waist"]["t"]
            lo = int(key)
            h = kit.lerp(hips[lo][1], hips[lo + 1][1], key - lo)
            pose(j, size, f, 103530, key, [0, h, 0], weight, yaw)

        sample(2 + 6 * span(t, 0, 16), 1)
        sample(20 + 2 * span(t, 14, 25), ramp(t, 12, 21))
        sample(24 + 8 * span(t, 29, 66), drive)
        sample(48 + 4 * span(t, 69, 94), ramp(t, 59, 79))
        sample(53 + 13 * span(t, 94, 138), landing)
        j["waist"]["t"][f][1] -= compression * 1.2
        if f >= 211:
            sample(97 + 14 * span(f, 212, 247), ramp(f, 211, 222))
        if f < 202:
            hold = ramp(t, 143, 169)
            key = 1 + 8 * span(t, 164, 193)
            hips = stock(103000, size)["waist"]["t"]
            hip = kit.lerp(hips[int(key)][1], hips[int(key) + 1][1], key - int(key))
            pose(j, size, f, 103000, key, [0, hip + 0.65 * ramp(t, 182, 200), 0], hold, yaw)
        if 137 <= f < 202:
            for sign, side in [(1, "L"), (-1, "R")]:
                step = ramp(f, 141 if sign == 1 else 155, 155 if sign == 1 else 171)
                planted = kit.lerp3([sign * 4.3, 1.7, sign * 3.7 - 2.6], [sign * 4.3, 1.7, sign * 2.6], step)
                planted[1] += 1.8 * sin(step * tau / 2)
                kit.place_foot(
                    j, side, f, apply3(planted, kit.yaw(-yaw)), ramp(f, 137, 145), kit.yaw(12 * sign - yaw)
                )
        j["root"]["t"][f] = [x, y, z]
        reach = ramp(t, 32, 66) * (1 - ramp(t, 141, 166)) * (1 - ramp(f, 211, 222))
        if reach:
            shoulder = mul3(j["chest"]["r"][f], mul3(j["waist"]["r"][f], kit.yaw(yaw)))
            recoil = compression + 0.44 * pulse(t, 128, 19, 14)
            direction = [-0.86 + 0.43 * landing, 0.13 + 0.53 * pulse(t, 65, 30, 26) - 0.55 * recoil, 0.86]
            rotation = keeper._aim_right_arm(shoulder, direction)
            for name, target in (
                ("arm1R", rotation),
                ("arm2R", euler([0, 9 + 25 * recoil, -5 - 32 * recoil])),
                ("arm3R", kit.IDENTITY),
            ):
                j[name]["r"][f] = kit.blend_rotation(j[name]["r"][f], target, reach)
    return j


def mount(f):
    fist = keeper.right_fist_at(f)
    t = f if f < 202 else f - 96
    extend = ramp(t, 35, 55) * (1 - ramp(t, 145, 162))
    return add3(fist, scale3([-6 + 4 * ramp(t, 65, 94), 1 + 2 * pulse(t, 57, 18, 31), 8.4], extend))


def machine():
    joints = motion.decode((SOURCE / "03.nsbca").read_bytes())["anims"][0]["joints"]
    for f in range(keeper.FRAMES):
        joints[1]["t"][f] = mount(f)
        joints[1]["s"][f] = scale3(joints[1]["s"][f], 0.71)
        t = f if f < 202 else f - 96
        joints[1]["r"][f] = euler(
            [
                -9 + 14 * pulse(t, 99, 9, 19),
                -31 + 46 * ramp(t, 60, 93),
                48 - 34 * ramp(t, 47, 87) + 15 * pulse(t, 105, 15, 23),
            ]
        )
        for i, spread in enumerate((-54, -26, -3, 20, 40)):
            base = 2 * i + 2
            open_at = 43 + 4 * i
            load = 1 - ramp(f, open_at, open_at + 3)
            tip = 1 - ramp(f, open_at + 3, open_at + 5)
            close = ramp(f, 129 + i, 132 + i) if f < keeper.F_FAIL_0 else 0
            turn = max(load, close)
            curl = max(tip, close)
            if not i:
                root = [33 + 21 * turn, -13, spread + 23 * turn]
                end = [-15, -6, -10 + 85 * curl]
            else:
                root = [76 * turn, 0, spread * (1 - 0.73 * turn)]
                end = [93 * curl, 0, 0]
            joints[base]["r"][f] = euler(root)
            joints[base + 1]["r"][f] = euler(end)
    return joints


class FullMetalHand(Move):
    def __init__(self):
        super().__init__(448, [0, 28, 60, 78, 106, 168, 202, 265])
        self.CUTS = [(f"{i:02}", a, b) for i, (_, a, b) in enumerate(keeper.ALL_CUTS)]
        self.EFFECTS = {2: range(7)}

    def motion(self, joints):
        def assets(folder):
            return {p.name: p.read_bytes() for p in (DATA / folder).iterdir() if p.is_file()}

        ball = assets("model/pac/bal_pac/bal10992001.pac")
        tracks = motion.decode(ball["02.nsbca"])["anims"][0]["joints"]
        hand = joints[1]
        for f in range(78, keeper.FRAMES):
            palm = apply3(scale3([0, 9, 6.6], hand["s"][f][0]), hand["r"][f])
            contact = add3(add3(hand["t"][f], palm), [0, 0, 2.15])
            if f < 90:
                distance = (90 - f) * 15
                tracks[2]["t"][f] = add3(tracks[2]["t"][f], [(-46 - tracks[2]["t"][f][0]) * ramp(f, 78, 90), 0, 0])
                tracks[2]["t"][f] = kit.lerp3(
                    tracks[2]["t"][f], add3(contact, [distance * 0.28, 0, distance]), ramp(f, 78, 90)
                )
            elif f < 202:
                right = keeper.right_fist_at(f)
                left = kit.world_point(
                    self.keeper, ["arm3L", "arm2L", "arm1L", "chest", "waist", "root"], f, [1.2, 0, 0]
                )
                cradle = add3(kit.lerp3(right, left, 0.5), [0, 0.6, 1.5])
                tracks[2]["t"][f] = kit.lerp3(contact, cradle, ramp(f, 149, 165))
            else:
                tracks[2]["t"][f] = kit.lerp3(contact, add3(tracks[2]["t"][f], [-42, -6, 0]), ramp(f, 217, 229))
        ball["02.nsbca"] = author.build_nsbca("catch", keeper.FRAMES, tracks)
        self.pack("model/pac/bal_pac", "bal", 1, ball.items())

        camera = assets("model/pac/cmr/cmr10992000.pac")
        lens = motion.decode(camera["01.nsbca"])["anims"][0]["joints"]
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
                    u = ramp(f, 28, 60)
                    eye = add3(pivot, [19 + 59 * u, 2 - 3 * u, 42 + 68 * u])
                    aim = kit.lerp3(pivot, add3(palm, [0, 13, 1]), 0.4 + 0.25 * u)
                elif i == 2:
                    u = span(f, 60, 78)
                    eye = add3(pivot, [78 - 5 * u, -1 + 15 * u, 110 - 12 * u])
                    aim = kit.lerp3(pivot, add3(palm, [0, 13 - 2 * u, 1 + u]), 0.65 + 0.04 * u)
                elif i == 3 or (i == 4 and f < 145) or i == 6:
                    t = f if f < 202 else f - 96
                    u = span(t, 78, 145)
                    eye = add3(pivot, [73 + 15 * u, 14 - 15 * u, 98 - 27 * u])
                    aim = kit.lerp3(pivot, add3(palm, [0, 11, 2]), 0.69)
                    if i == 6:
                        aim = kit.lerp3(aim, tracks[2]["t"][f], ramp(f, 218, 252) * 0.78)
                else:
                    u = ramp(f, 145, 168)
                    eye = add3(pivot, kit.lerp3([88, -1, 71], [26 - 24 * ramp(f, 168, 200), 2, 38], u))
                    aim = kit.lerp3(kit.lerp3(pivot, add3(palm, [0, 11, 2]), 0.69), add3(pivot, [-2, 2, 3]), u)
                for beat, power in ((37, 1.1), (90, 2.6), (136, 1.5)):
                    eye = add3(eye, kit.shake(f, beat, power))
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
        dust = [fx.part(f"slide{i}", "turf") for i in range(6)]
        for f in fx.keys:
            for i, puff in enumerate(dust):
                start = 94 + i * 6
                if not start <= f < start + 21:
                    continue
                u = span(f, start, start + 21)
                sign = 1 if i % 2 else -1
                floor = self.keeper["root"]["t"][start]
                center = add3(floor, [sign * (3 + 8 * u), 1 + 3 * u, -5 - 5 * u])
                puff.show(
                    f,
                    center,
                    billboard(center, add3(center, [85, 9, 80]), sign * 53 * u),
                    4 + 5 * u,
                    23 * pulse(f, start + 4, 4, 17),
                )
            base = joints[1]
            pos, rot, size = (base[c][f] for c in "trs")
            sc = size[0]
            if sc < 0.03 or f >= keeper.F_FAIL_0 + keeper.k(keeper.FAIL_SHATTER_DT):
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
                armour.show(f, origin, kit.ribbon(origin, pos, add3(origin, [50, 50, 0])), [sc, length, sc], alpha)
            if length > 1:
                for i, tr in enumerate(bolts):
                    tr.show(
                        f, origin, kit.ribbon(origin, pos, add3(origin, [50, 50, 0])), [0.42, length, 1], alpha * 0.35
                    )
            clash = pulse(f, 90, 2, 12) + pulse(f, 136, 2, 9)
            flare = max(clash, max(pulse(f, 48 + 4 * i, 1, 3) for i in range(5)) * 0.38)
            sparks.show(f, center, rot, 19 + 18 * flare, 31 * flare)
            flash.show(f, center, rot, 9 + 19 * clash, 28 * flare)

        def material(name):
            if name == "turf":
                return stock_texture(name, "effect3d/eff/eff10201001.pac/01.nsbmd", "smoke01", "smoke01_pl")
            return lightning_texture(name, ICE) if name == "electric" else texture(name)

        def clips(ranges, speed):
            return kit.clip_table([("04_ef_1" if n == "06_ef" else n, a, b) for n, a, b in ranges], speed)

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
                    ("02.nsbca", author.build_nsbca("dive", keeper.FRAMES, list(player.values()))),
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
        self.fittings(joints)
        self.motion(joints)
        script = (DATA / "script/act/act00109920.act").read_text().replace("mbv_c474", "mbv_c448")
        script = script.replace("op_304a 109920", f"op_304a {self.act}")
        script = script.replace("set_effect_pos 3, 0.0, 0.0, 0.0", "set_effect_pos 3, -44.0, -6.0, -8.0")
        script = script.replace("    load_effect 3, 3", "    op_304a 109920\n    load_effect 3, 3")
        script = script.replace("    setup_begin &", f"    op_304a {self.act}\n    setup_begin &")
        script = re.sub(
            r"^ +(?:load_effect|play_effect_clip|free_effect|set_effect_pos) [45]\b.*\n",
            "",
            script,
            flags=re.MULTILINE,
        )
        for cut, beats in (("01", (36, 44, 52)), ("02", (1, 9))):
            marker = f'                op_3048 "{cut}_cm" &\n            }}'
            clicks = "".join(
                f"\n            at_frame {t} {{\n                play_se 2, 2 &\n            }}" for t in beats
            )
            script = script.replace(marker, marker + clicks)
        save_script(self.act, script)
