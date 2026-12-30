"""Build ゴージャスレイ and its Shoot Chain variant."""

from itertools import pairwise
from math import cos, dist, exp, pi, sin, sqrt, tau
from typing import ClassVar

import gindan_meteor_art as meteor
import hissatsu_kit as kit
from field_moves import GLYPHS, Move, body, foot, lettering, pose, save_script, stock
from gamedata import GameData
from hissatsu_kit import add3, billboard, lerp3, pulse, scale3, span, sub3, unit
from kaen_ippitsu_art import billboard_quad
from nitro import effectmodel
from nitro.author import euler, mul3
from zeal_beyond import SOUNDS, ramp
from zeal_beyond_art import Effect, filament, flare, ring

NAME = "ゴージャスレイ"
SLOT, ACT, MANUAL = 508, 109580, 874
TAPS = (28, 32, 35, 38, 40, 42, 44, 46, 48, 50)
ABSORB, HIT, RELEASE = 25, 57, 64
ORIGIN = -180
CONTACT = [1, 103, ORIGIN + 15]


def beat(f):
    return max(pulse(f, t, 0, 2) for t in TAPS)


def altitude(f):
    return 84 + (f - TAPS[0]) * 0.80 - 0.006 * (f - TAPS[0]) ** 2


def rhythm(f):
    for i, (a, b) in enumerate(pairwise(TAPS)):
        if f <= b:
            return i + span(f, a, b)
    return len(TAPS) - 1


class GorgeousRay(Move):
    slot, act = SLOT, ACT
    frame_ticks = 4
    CUTS: ClassVar = [("00", 0, 12), ("01", 13, 29), ("02", 30, 61), ("03", 62, 75), ("04", 76, 91)]
    FRAMES = 92
    EFFECTS: ClassVar = {1: range(5), 2: (0, 1, 2, 3), 3: (3, 4), 4: (1, 2, 3, 4)}
    speedlines = (0, 4)
    hit, release, banner, hide = HIT, RELEASE, 54, 76
    sounds = SOUNDS
    cues: ClassVar = [
        (1, "stir"),
        (6, "spring"),
        (11, "rise"),
        (14, "spread"),
        (17, "draw"),
        (23, "heart"),
        (ABSORB, "fold"),
        *((f, "touch" if i % 2 == 0 else "touch_back") for i, f in enumerate(TAPS)),
        (32, "surge"),
        (40, "rise"),
        (50, "cross"),
        (54, "whip"),
        (57, "kick"),
        (59, "strain"),
        (64, "break"),
        (67, "flight"),
        (76, "pass"),
        (85, "final"),
    ]

    hide_stage = True
    events = ((ABSORB, "set_ball_pos 0, 0.0, -500.0, 0.0 &"),)

    def effect_clips(self, clips, _speed):
        return kit.clip_table(clips, 1 / self.frame_ticks)

    def art(self):
        background(self)
        charge(self)
        flight(self)
        eclipse(self)

    def __init__(self):
        self.ascent = kit.pose_track(
            [
                (0, [0, 2, 9]),
                (5, [0, 3, 9]),
                (9, [0, 43, 14]),
                (15, [0, 74, 16]),
                (21, [0, 80, 18]),
                (25, [0, 79.6, 16]),
                (28, [0.8, 78.5, 11]),
            ],
            TAPS[0] + 1,
        )
        self.coil = kit.pose_track(
            [(50, [0, altitude(50), 0]), (53, [-1, 106, -5]), (55, [-0.3, 107, -3]), (57, [0, 106.3, 2.4])],
            HIT + 1,
        )

    def ball(self, f):
        if f < TAPS[0]:
            return add3(self.ascent[f], [0, 0, ORIGIN])
        if f <= TAPS[-1]:
            t = rhythm(f)
            bounce = sin(pi * (t % 1)) ** 2
            return [
                0.80 * cos(pi * t),
                altitude(f) - 5.5 + 0.15 * t + 1.15 * bounce,
                ORIGIN + 11 + 0.18 * t + (3.6 - 0.15 * t) * bounce,
            ]
        if f < HIT:
            u = span(f, TAPS[-1], HIT)
            return add3(lerp3(self.ball(TAPS[-1]), CONTACT, u), [0, 3.2 * sin(pi * u), 4.0 * sin(pi * u)])
        if f <= RELEASE:
            return CONTACT
        t = (f - RELEASE) / 27
        distance = 175 * (1 - (1 - t) ** 8) + 325 * t**3
        return add3(CONTACT, [49 * sin(t * pi), -93 * (1 - (1 - t) ** 2), distance])

    def ball_rotation(self, f):
        return euler([37 * min(0, f - HIT) + 86 * max(0, f - RELEASE - 1), 0, 0])

    def ball_scale(self, f):
        crush = 0.26 * beat(f)
        if HIT <= f <= RELEASE:
            crush = 0.23 + 0.3 * ramp(f, HIT, RELEASE)
        stretch = pulse(f, RELEASE + 1, 1, 9)
        return [1 + crush, 1 + crush, 1 - crush + 0.7 * stretch]

    def player(self, size, index):
        j = body(size, self.FRAMES)
        lift = stock(100020, size)["waist"]["t"]
        for f in range(self.FRAMES):
            if f <= 12:
                key = f + 1
                pose(j, size, f, 100020, key, lift[key])
                pose(j, size, f, 100030, 1 + max(0, f - 8), [0, self.ball(f)[1] - 2, 0], ramp(f, 8, 12))
            elif f < TAPS[0]:
                key = 5 + 17 * span(f, 12, TAPS[0])
                h = self.ball(f)[1] + 5.5 * ramp(f, 13, 25)
                pose(j, size, f, 100030, key, [0, h, -4 * pulse(f, 23, 10, 5)])
            elif f <= TAPS[-1]:
                phase = rhythm(f)
                pose(j, size, f, 100030, 22 + 2 * phase, [0, altitude(f), 0])
                torque = cos(pi * phase)
                lean = sin(pi * phase)
                for name, angles in [
                    ("waist", [3 * lean, -7 * torque, -5 * torque]),
                    ("chest", [-6 * lean, 18 * torque, 10 * torque]),
                    ("head", [3 * lean, -10 * torque, -4 * torque]),
                    ("arm1L", [0, -24 * torque, 14 * lean]),
                    ("arm1R", [0, -24 * torque, 14 * lean]),
                    ("hair_buck", [15 * beat(f - 1), 0, 9 * lean]),
                ]:
                    j[name]["r"][f] = mul3(j[name]["r"][f], euler(angles))
                for side, sign in (("L", 1), ("R", -1)):
                    pull = max(0, -sign * torque)
                    thigh = j["leg1" + side]["r"]
                    thigh[f] = mul3(thigh[f], euler([25 * pull, 0, 0]))
            elif f < HIT:
                pose(j, size, f, 100030, 40, self.coil[f])
                pose(j, size, f, 100030, 62 + 7 * span(f, 50, 54), self.coil[f], ramp(f, 50, 53))
                pose(j, size, f, 100030, 54, self.coil[f], ramp(f, 54, HIT))
            else:
                recoil = span(f, RELEASE, 77)
                pose(j, size, f, 100030, 54, self.coil[HIT])
                pose(j, size, f, 100030, 73 + 14 * recoil, self.coil[HIT], ramp(f, RELEASE, 74))
                spin = 26 * ramp(f, HIT, RELEASE) + 40 * recoil
                j["chest"]["r"][f] = mul3(j["chest"]["r"][f], euler([spin * 0.5, spin, -8 * recoil]))
                for side, sign in (("L", 1), ("R", -1)):
                    arm = j["arm1" + side]["r"]
                    arm[f] = mul3(arm[f], euler([0, spin * 0.85, spin * sign]))
                for node in ("hailL", "hairR", "hair_buck", "mant1", "mant2"):
                    drag = 33 * pulse(f, HIT + 2, 2, 4) - 46 * pulse(f, RELEASE + 2, 3, 6)
                    j[node]["r"][f] = mul3(j[node]["r"][f], euler([drag, 0, 0]))
                drive = 0.85 * ramp(f, HIT, RELEASE)
                j["waist"]["t"][f] = add3(
                    j["waist"]["t"][f], [0, 10 * recoil - 19 * recoil**2, drive - 17 * recoil]
                )
            j["root"]["t"][f] = [0, 0, ORIGIN]
        corrections = [(TAPS[0] - 5, [0, 0, 0])]
        for i, t in enumerate((*TAPS, HIT)):
            toe = foot(j, "LR"[i % 2], t)
            push = sub3(sub3(self.ball(t), [0, 0, 1.85]), toe)
            corrections.append((t, push))
        corrections.insert(-1, (53, [0, 0, 0]))
        for f, offset in enumerate(kit.pose_track(corrections, self.FRAMES)):
            j["root"]["t"][f] = add3(j["root"]["t"][f], offset)
        return j

    def camera(self, f):
        b = self.ball(f)
        if f < 13:
            u = span(f, 0, 18)
            target = [0, 11 + (b[1] - 2) * 0.89 - 12 * pulse(f, 8, 3, 4), ORIGIN + 5]
            offset = lerp3([-41, 5, 26], [-25, -9, 22], u)
            return add3(target, scale3(offset, 1 + 0.58 * pulse(f, 8, 4, 5))), target
        if f < 30:
            offset = lerp3([-54, 13, 27], [-40, -4, 10], span(f, 13, 29))
            face = billboard([0, 0, 0], offset)
            target = sub3(b, scale3(kit.apply3([0.13, -0.033, 0], face), dist(offset, [0, 0, 0])))
            return add3(target, offset), target
        if f < 62:
            u = span(f, 30, 50)
            offset = lerp3([26, -8, 25], [38, 9, -9], u)
            target = [0, altitude(f) - 0.4 + 0.9 * u, ORIGIN + 6]
            if f > 50:
                snap = ramp(f, 53, HIT)
                offset = lerp3(offset, [19, -3, 4], snap)
                target = lerp3(target, add3(CONTACT, [0, 0, -3]), snap)
            eye = add3(target, offset)
            punch, tremor = kit.shake_dual(f, HIT, 3.5, 1.3, 4)
            return add3(eye, punch), add3(target, add3(tremor, [0, 0.5 * beat(f), 0]))
        axis = unit(sub3(self.ball(max(f, RELEASE) + 1), self.ball(f - 1)))
        left = unit(kit.cross(axis, [0, 1, 0]))
        above = kit.cross(left, axis)
        if f < 76:
            u = span(f, 62, 75)
            crane = lerp3([-20, 17, -32], [-29, -4, -10], u)
            eye = add3(b, crane)
            return eye, sub3(b, scale3(axis, 8 - 5 * u))
        u = span(f, 76, 91)
        bank = 1.42 - 1.05 * ramp(f, 76, 89)
        radial = add3(scale3(left, cos(bank)), scale3(above, sin(bank)))
        distance = 63 - 42 * ramp(f, 76, 86) + 31 * ramp(f, 86, 91)
        eye = add3(b, sub3(scale3(radial, distance), scale3(axis, 8 + 12 * u)))
        target = sub3(b, scale3(axis, 6 - 4 * sin(pi * u) + 21 * ramp(f, 86, 91)))
        return eye, target

    def roll(self, f):
        for (_, a, b), (start, end) in zip(self.CUTS, [(5, -18), (6, -4), (-21, 14), (20, -11), (-30, 8)]):
            if a <= f <= b:
                return start + (end - start) * span(f, a, b)


INDIGO = [
    (10, 4, 38),
    (37, 18, 94),
    (62, 50, 160),
    (92, 85, 213),
    (139, 152, 255),
    (167, 225, 255),
    (220, 248, 255),
    (255, 255, 255),
]


VIOLET = [
    (14, 6, 53),
    (43, 19, 99),
    (71, 43, 162),
    (102, 78, 215),
    (151, 140, 255),
    (185, 198, 255),
    (225, 236, 255),
    (255, 255, 255),
]


def radiance(x, y):
    twist = x + 0.027 * sin(tau * y + 6 * x) + 0.013 * cos(3 * pi * y - 13 * x)
    spine = exp(-13 * abs(twist))
    silk = (0.5 + 0.5 * cos(52 * twist + sin(17 * x + pi * y))) ** 5
    edge = exp(-71 * abs(abs(twist) - 0.64))
    beam = exp(-3.5 * x * x)
    light = 0.21 + 0.5 * beam + 0.32 * spine + 0.23 * silk + 0.49 * edge
    alpha = (0.27 * beam + 0.66 * spine + 0.46 * silk + 0.6 * edge) * (1 - abs(x) ** 3)
    return light, alpha


def texture(name):
    from castle_wall_art import paint_a5i3

    if name in ("space", "earth", "starlight"):
        return meteor.backdrop(name)
    if name == "black":
        return {
            "name": name,
            "width": 8,
            "height": 8,
            "format": 3,
            "transparent0": False,
            "texels": bytes(32),
            "palette": b"\xff\x7f" * 16,
        }
    if name == "aura":
        fade = [round(31 * (1 - span(i, 8, 63)) ** 2) for i in range(64)]
        return effectmodel.texture(name, 64, 8, [0] * 512, fade * 8, [(255, 255, 255)])
    if name == "penumbra":
        fade = [round(31 * ramp(i, 0, 8) * (1 - ramp(i, 48, 63))) for i in range(64)]
        return effectmodel.texture(name, 64, 8, [0] * 512, fade * 8, [(255, 255, 255)])
    if name in ("ray", "thread"):
        w, h, paint = (128, 128, radiance) if name == "ray" else (64, 128, filament)
        return effectmodel.texture(name, w, h, *paint_a5i3((w, h), paint, samples=2), VIOLET)
    size, shader = {
        "glint": (64, flare),
        "echo": (64, ring),
        "stream": (32, filament),
    }[name]
    return effectmodel.texture(name, size, size, *paint_a5i3((size, size), shader), INDIGO)


def radial_mesh(stops, inner_uv=0.285, outer_uv=1.56):
    mesh = []
    for inner, outer in pairwise(stops):
        edges = []
        for i in range(41):
            a = tau * i / 40
            edges.append(
                [
                    ([r * cos(a), r * sin(a), 0], (span(r, inner_uv, outer_uv), 0.5), scale3(rgb, 1 / 31))
                    for r, rgb in (inner, outer)
                ]
            )
        mesh.extend(a + b[::-1] for a, b in pairwise(edges))
    return mesh


def background(move):
    sky = Effect(move, 1, "gorgeous")
    space = sky.part("space", "space", billboard_quad(1, 1, (0.43, 0.44, 0.63)), opaque=True)
    stars = sky.part("stars", "starlight", meteor.stars())
    glints = sky.part("glints", "starlight", meteor.stars())
    earth = sky.part("planet", "earth", billboard_quad(1, 1, (0.77, 0.92, 1)), opaque=True)
    orbit = sky.part(
        "indigo",
        "penumbra",
        radial_mesh(
            [
                (0.285, (31, 31, 31)),
                (0.43, (27, 26, 31)),
                (0.57, (17, 16, 26)),
                (0.73, (10, 10, 20)),
                (0.82, (10, 10, 20)),
                (0.96, (5, 4, 8)),
                (0.99, (1, 0, 2)),
                (1.02, (1, 0, 2)),
                (1.06, (4, 4, 7)),
                (1.18, (11, 11, 21)),
                (1.30, (18, 18, 27)),
                (1.56, (7, 7, 18)),
            ]
        ),
    )
    for f in sky.keys:
        eye, target = move.camera(f)
        face = billboard(target, eye)

        def plane(depth, x, y, eye=eye, face=face):
            return add3(eye, scale3(kit.apply3([x, y, -1], face), depth))

        drift = 0.1 * sin(f * 0.07) - 0.16 * span(f, RELEASE, 91)
        rush = span(f, RELEASE, 91)
        space.show(f, plane(227, drift, 0), face, [160, 133, 1])
        stars.show(f, plane(213, drift, 0.1 * cos(f * 0.13)), face, [148, 128, 1], 24)
        glints.show(
            f,
            plane(195, -drift, 0),
            mul3(euler([0, 0, 65 + 0.3 * f]), face),
            [108 + 82 * rush, 116 + 88 * rush, 1],
            28,
        )
        if f < 13:
            offset = lerp3([0.25, 0.17, -1], [0.13, -0.033, -1], span(f, 0, 12))
            size = 9 + 14 * ramp(f, 5, 12)
        elif f < 30:
            offset = [0.13, -0.033, -1]
            size = 24
        elif f < 62:
            offset = lerp3([-0.12, 0.115, -1], [-0.25, 0.13, -1], span(f, 30, 61))
            size = 21
        elif f < 76:
            offset = lerp3([0.24, 0.12, -1], [0.31, 0.07, -1], span(f, 62, 75))
            size = 17
        else:
            offset = lerp3([0.27, 0.13, -1], [-0.25, 0.18, -1], span(f, 76, 91))
            size = 14
        globe = add3(eye, scale3(kit.apply3(offset, face), 171))
        earth.show(f, globe, mul3(euler([0, 0, 0.54 * (f - 19)]), face), [size, size, 1])
        if f < ABSORB:
            close = ramp(f, 16, ABSORB)
            depth = kit.lerp(168, kit.dot(sub3(eye, move.ball(f)), face[6:]) - 2.6, close)
            center = add3(eye, scale3(kit.apply3(offset, face), depth))
            ring_size = depth * kit.lerp(size / 76, 0.036, close)
            orbit.show(f, center, face, [ring_size, ring_size, 1], 30 * ramp(f, 4, 12))
    sky.save(texture, move.effect_clips)


def charge(move):
    fx = Effect(move, 2, "resonance")
    flash = fx.part("spark", "glint")
    rings = [fx.part(f"echo{i}", "echo") for i in range(3)]
    wisps = [fx.part(f"orbit{i}", "stream", scroll=0.12) for i in range(6)]
    for f in fx.keys:
        eye, _ = move.camera(f)
        ball = move.ball(f)
        face = billboard(ball, eye, 7 * f)
        front = add3(ball, scale3(face[6:], 2.2 if f < ABSORB else -2))
        burst = max(pulse(f, 6, 4, 5), beat(f), pulse(f, HIT, 1, 5), pulse(f, RELEASE, 3, 5))
        flash.show(f, front, face, 3 + 6 * burst, 5 + 20 * burst)
        for i, t in enumerate((6, *TAPS, HIT, RELEASE)):
            life = 3 if t in TAPS else 6
            if 0 <= f - t < life:
                u = (f - t) / life
                reach = 5 if t in TAPS else 20
                r = 3 + reach * kit.ease_out(u)
                rings[i % 3].show(f, move.ball(t), face, [r, r, 1], 24 * (1 - u))
        if f < 13:
            for i, wisp in enumerate(wisps):
                angle = tau * i / 6 + 0.18 * f
                rad = (5 + 2 * sin(f * 0.45 + i)) * ramp(f, 0, 6)
                start = add3(ball, [rad * cos(angle), rad * sin(angle), -6])
                end = add3(ball, [2 * cos(angle + 1.6), 2 * sin(angle + 1.6), 1])
                wisp.show(
                    f,
                    lerp3(start, end, 0.5),
                    kit.ribbon(start, end, eye),
                    [1.2, 0.5 * dist(start, end), 1],
                    20 * ramp(f, 0, 5),
                )
    fx.save(texture, move.effect_clips)


def flight(move):
    fx = Effect(move, 3, "radiance")
    edges = []
    for v, width in [(0, 0.22), (0.05, 0.48), (0.25, 0.82), (1, 1.6)]:
        edges.append(
            [([side * width, 2 * v - 1, 0], ((side + 1) / 2, 2 * (1 - v)), (1, 1, 1)) for side in (-1, 1)]
        )
    core = fx.part("lance", "ray", [a + b[::-1] for a, b in pairwise(edges)], scroll=-0.15)
    spark = fx.part("leadingEdge", "glint")
    bands = [fx.part(f"wave{i}", "echo") for i in range(3)]

    def beam():
        mesh = billboard_quad(1, 1)
        for i in range(2):
            (x, y, z), uv, color = mesh[0][i]
            mesh[0][i] = ([0.18 * x, y, z], uv, color)
        return mesh

    rays = [fx.part(f"beam{i}", "thread", beam(), scroll=-0.26) for i in range(6)]
    for f in fx.keys:
        eye, _ = move.camera(f)
        b = move.ball(f)
        if f <= RELEASE:
            continue
        axis = unit(sub3(move.ball(f + 1), move.ball(f - 1)))
        normal = kit.aim(axis)
        length = min(145, (f - RELEASE) * 20 + 1)
        view = unit(sub3(eye, b))
        source = sub3(b, scale3(axis, 2.6 + 2.4 * max(0, -kit.dot(view, axis))))
        source = sub3(source, scale3(view, 2.0))
        tail = sub3(source, scale3(axis, length))
        core.show(f, lerp3(source, tail, 0.5), kit.ribbon(source, tail, eye), [10, length * 0.50, 1])
        spark.show(f, sub3(b, scale3(view, 2.5)), billboard(b, eye, 18 * f), 9 + 1.4 * sin(f), 19)
        for i, ray in enumerate(rays):
            a = tau * i / 6 + 0.35 * f
            radial = kit.apply3([cos(a), sin(a), 0], normal)
            base = add3(tail, scale3(radial, 12))
            tip = add3(sub3(source, scale3(axis, 3.2)), scale3(radial, 1.8))
            ray.show(f, lerp3(tip, base, 0.5), kit.ribbon(tip, base, eye), [3, dist(tip, base) * 0.5, 1])
        for i, wave in enumerate(bands):
            u = (f - RELEASE + 3 * i) % 9 / 9
            r = 2 + 13 * u
            wave.show(f, sub3(source, scale3(axis, length * u + 10)), normal, [r, r, 1], 28 * (1 - u))
    fx.save(texture, move.effect_clips)


def black_globe():
    mesh = []
    for i in range(10):
        edges = []
        for j in range(33):
            a = tau * j / 32
            pair = []
            for row in (i, i + 1):
                latitude = pi * row / 20
                radius = sin(latitude)
                color = (0, 0, 0) if row < 8 else (0.17, 0.10, 0.54) if row == 8 else (0.48, 0.43, 1)
                pair.append(([radius * cos(a), radius * sin(a), cos(latitude)], (0.5, 0.5), color))
            edges.append(pair)
        mesh.extend(a + b[::-1] for a, b in pairwise(edges))
    return mesh


def eclipse(move):
    fx = Effect(move, 4, "umbra")
    sphere = fx.part("blackCore", "black", black_globe(), opaque=True)
    halo = fx.part(
        "aureole",
        "aura",
        radial_mesh(
            [
                (0.84, (16, 14, 31)),
                (1, (19, 17, 31)),
                (1.12, (10, 8, 26)),
                (1.44, (8, 6, 21)),
                (1.85, (11, 10, 22)),
            ],
            0.84,
            1.85,
        ),
    )
    for f in range(ABSORB, move.FRAMES):
        ball = move.ball(f)
        eye, _ = move.camera(f)
        normal = unit(sub3(eye, ball))
        direction = [0, 0, 1] if f <= RELEASE else unit(sub3(move.ball(f + 1), move.ball(f - 1)))
        up = unit(kit.cross(normal, direction))
        face = kit.basis(kit.cross(up, normal), up, normal)
        across, _, along = move.ball_scale(f)
        cosine = kit.dot(direction, normal)
        width = sqrt(across**2 * cosine**2 + along**2 * (1 - cosine**2))
        scale = scale3([width, across, min(across, width)], 2.3)
        sphere.show(f, ball, face, scale)
        halo.show(f, ball, face, scale, 30)
    fx.save(texture, move.effect_clips)


def install():
    import midgame_shops

    game = GameData()
    commands = game.load_commands()
    current = commands[SLOT]
    if current["actCode"] != ACT and any(current[k] for k in ("name", "category", "actCode")):
        raise ValueError(f"Occupied command {SLOT}")
    base = commands[309]
    commands[SLOT] = dict(
        base,
        id=SLOT,
        name=NAME,
        element=2,
        actCode=ACT,
        actCodeAlt=ACT + 9,
        description=base["description"].replace("[風/かぜ]", "[林/はやし]"),
    )
    game.save_commands(commands)
    midgame_shops.install(GameData(), [(13, MANUAL, SLOT, 10000, 872, 872)])
    GLYPHS.update({"ゴー": (394, 0, 39, 0, 25), "ジャ": (211, 0, 46, 0, 25)})
    lettering(SLOT, NAME, chain=True)


if __name__ == "__main__":
    install()
    move = GorgeousRay()
    move.build()
    save_script(ACT + 9, move.script(chain=True))
