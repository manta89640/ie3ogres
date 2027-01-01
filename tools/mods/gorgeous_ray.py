"""Build ゴージャスレイ and its Shoot Chain variant."""

from itertools import pairwise
from math import cos, dist, exp, pi, sin, sqrt, tau
from typing import ClassVar

import gindan_meteor_art as meteor
import gorgeous_ray_sfx as sfx
import hissatsu_kit as kit
from field_moves import GLYPHS, Move, body, foot, lettering, pose, save_script, stock
from gamedata import GameData
from hissatsu_kit import add3, billboard, lerp3, pulse, scale3, span, sub3, unit
from kaen_ippitsu_art import billboard_quad
from nitro import effectmodel
from nitro.author import euler, mul3
from zeal_beyond import ramp
from zeal_beyond_art import Effect, filament, flare, ring

NAME = "ゴージャスレイ"
SLOT, ACT, MANUAL = 508, 109580, 874
HYAKURETSU = 100030
TAPS = range(16, 51, 2)
ABSORB, HIT, RELEASE = 13, 59, 64
ORIGIN = -180
CONTACT = [1, 103, ORIGIN + 13]
PRESS_DISTANCE = 4.5
SWERVE, DROP, FLIGHT_LENGTH = 44, 93, 495.5
INITIAL_SLOPE = 0.62
LAUNCH = unit([SWERVE * pi, -DROP * INITIAL_SLOPE, FLIGHT_LENGTH])
KICK_FRAME = kit.aim(LAUNCH)
RELEASE_POINT = add3(CONTACT, scale3(LAUNCH, PRESS_DISTANCE))


def beat(f):
    return max(pulse(f, t, 0, 2) for t in TAPS)


def flurry_key(f):
    return 22 + f - TAPS[0]


def altitude(f):
    waist = stock(HYAKURETSU, 1)["waist"]["t"]
    return 86 + waist[flurry_key(min(f, TAPS[-1]))][1] - waist[22][1]


class GorgeousRay(Move):
    slot, act = SLOT, ACT
    frame_ticks = 4
    CUTS: ClassVar = [
        ("00", 0, 15),
        ("01", 16, 27),
        ("02", 28, 39),
        ("03", 40, 61),
        ("04", 62, 75),
        ("05", 76, 91),
    ]
    FRAMES = 92
    EFFECTS: ClassVar = {1: range(6), 2: range(5), 3: (4, 5), 4: range(6)}
    speedlines = (5,)
    hit, release, banner, hide = HIT, RELEASE, 54, 76
    bank = sfx.BANK
    sounds = tuple((name,) for name in sfx.SOUNDS)
    cues: ClassVar = [
        (0, "implosion"),
        *zip((16, 26, 32, 40, 48), sfx.BURSTS, strict=True),
        (HIT, "strike"),
        (RELEASE, "release"),
        (RELEASE + 3, "flight"),
        (81, "pass"),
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
        self.coil = kit.pose_track(
            [(50, [0, altitude(50), 2]), (54, [-1.5, 102, -5]), (57, [-0.8, 105, -6]), (HIT, [0, 106, 2])],
            HIT + 1,
        )

    def ball(self, f):
        if f < TAPS[0]:
            return [0, 81.4, ORIGIN + 11]
        if f <= TAPS[-1]:
            rise = span(f, TAPS[0], TAPS[-1])
            return [0, altitude(f) - 4.6 + 2 * rise, ORIGIN + 11 + 1.3 * rise]
        if f < HIT:
            u = span(f, TAPS[-1], HIT)
            return add3(lerp3(self.ball(TAPS[-1]), CONTACT, u), [0, 1.8 * sin(pi * u), 2.0 * sin(pi * u)])
        if f <= RELEASE:
            return lerp3(CONTACT, RELEASE_POINT, ramp(f, HIT + 1, RELEASE))
        t = (f - RELEASE) / 27
        distance = 197 * (1 - (1 - t) ** 9) + (FLIGHT_LENGTH - 197) * t**3
        u = distance / FLIGHT_LENGTH
        drop = DROP * u * kit.lerp(INITIAL_SLOPE, 1, u)
        return add3(RELEASE_POINT, [SWERVE * sin(pi * u), -drop, distance])

    def heading(self, f):
        if f <= RELEASE:
            return LAUNCH
        return unit(sub3(self.ball(f + 1), self.ball(f - 1)))

    def ball_rotation(self, f):
        return euler([37 * min(0, f - HIT) + 86 * max(0, f - RELEASE - 1), 0, 0])

    def ball_scale(self, f):
        crush = 0.26 * beat(f)
        if HIT <= f <= RELEASE:
            crush = 0.24 + 0.36 * pulse(f, HIT + 1, 1, 4) + 0.2 * ramp(f, HIT + 2, RELEASE)
        stretch = pulse(f, RELEASE + 1, 1, 9)
        return [1 + crush, 1 + crush, 1 - crush + 0.7 * stretch]

    def player(self, size, index):
        j = body(size, self.FRAMES)
        for f in range(self.FRAMES):
            if f < TAPS[0]:
                pose(j, size, f, HYAKURETSU, 21, [0, 86, -60])
            elif f <= TAPS[-1]:
                pose(j, size, f, HYAKURETSU, flurry_key(f), [0, altitude(f), 2])
            elif f < HIT:
                pose(j, size, f, HYAKURETSU, flurry_key(TAPS[-1]), self.coil[f])
                pose(j, size, f, HYAKURETSU, 62 + 7 * span(f, 50, 56), self.coil[f], ramp(f, 50, 53))
                pose(j, size, f, HYAKURETSU, 54, self.coil[f], ramp(f, 57, HIT))
            else:
                recoil = ramp(f, RELEASE, 73)
                pose(j, size, f, HYAKURETSU, 54, self.coil[HIT])
                pose(j, size, f, HYAKURETSU, 73 + 14 * recoil, self.coil[HIT], ramp(f, RELEASE, 74))
                spin = 36 * ramp(f, HIT, RELEASE) + 48 * recoil
                j["chest"]["r"][f] = mul3(j["chest"]["r"][f], euler([spin * 0.5, spin, -8 * recoil]))
                for side, sign in (("L", 1), ("R", -1)):
                    arm = j["arm1" + side]["r"]
                    arm[f] = mul3(arm[f], euler([0, spin * 0.85, spin * sign]))
                for node in ("hailL", "hairR", "hair_buck", "mant1", "mant2"):
                    drag = 33 * pulse(f, HIT + 2, 2, 4) - 46 * pulse(f, RELEASE + 2, 3, 6)
                    j[node]["r"][f] = mul3(j[node]["r"][f], euler([drag, 0, 0]))
                drive = PRESS_DISTANCE * ramp(f, HIT + 1, RELEASE) + 0.85 * ramp(f, HIT, RELEASE)
                j["waist"]["t"][f] = add3(
                    j["waist"]["t"][f], [0, 14 * recoil - 22 * recoil**2, drive - 21 * recoil]
                )
            j["root"]["t"][f] = [0, 0, ORIGIN]
        corrections = [(TAPS[0] - 1, [0, 0, 0])]
        for i, t in enumerate((*TAPS, HIT)):
            toe = foot(j, "LR"[i % 2], t)
            push = sub3(add3(self.ball(t), [0, 0, -1.85]), toe)
            corrections.append((t, push))
        corrections.insert(-1, (57, [0, 0, 0]))
        for f, offset in enumerate(kit.pose_track(corrections, self.FRAMES)):
            pivot = self.ball(min(f, HIT))
            relative = sub3(add3(j["root"]["t"][f], offset), pivot)
            j["root"]["t"][f] = add3(pivot, kit.apply3(relative, KICK_FRAME))
            j["root"]["r"][f] = KICK_FRAME
        return j

    def camera(self, f):
        b = self.ball(f)
        if f < TAPS[0]:
            offset = lerp3([-56, 4, 12], [-32, -3, 6], ramp(f, 1, 15))
            return add3(b, offset), b
        if f < 62:
            if f < 28:
                u = span(f, 16, 27)
                offset = lerp3([-24, -14, 2], [-23, -9, -4], u)
                focus = [-1, 0, 2]
            elif f < 40:
                u = span(f, 28, 39)
                offset = lerp3([-17, 39, -21], [-32, 37, -12], u)
                focus = [-2, 0, 3]
            else:
                u = span(f, 40, 50)
                offset = lerp3([-44, -18, -48], [-50, -10, -47], u)
                focus = [-2, 7, -1]
                windup = ramp(f, 50, 56)
                offset = lerp3(offset, [-48, -8, -44], windup)
                focus = lerp3(focus, [0, 4.5, -2], windup)
                snap = ramp(f, 57, HIT)
                offset = lerp3(offset, [-26, -6, -17], snap)
                focus = lerp3(focus, [-1, 1.2, 0], snap)
            eye = add3(b, kit.apply3(offset, KICK_FRAME))
            target = add3(b, kit.apply3(focus, KICK_FRAME))
            punch, tremor = kit.shake_dual(f, HIT, 1.8, 0.9, 1.6)
            return add3(eye, punch), add3(target, tremor)
        axis = self.heading(f)
        left = unit(kit.cross(axis, [0, 1, 0]))
        above = kit.cross(left, axis)
        if f < 76:
            u = span(f, 62, 75)
            offset = add3(scale3(left, 21 - 12 * u), scale3(above, -3 - 2 * u))
            punch, tremor = kit.shake_dual(f, RELEASE + 1, 3, 1, 2)
            eye = add3(b, sub3(offset, scale3(axis, 38 - 14 * u)))
            return add3(eye, punch), add3(add3(b, scale3(axis, 15 - 9 * u)), tremor)
        u = span(f, 76, 91)
        bank = -0.78 + 1.12 * u
        radial = add3(scale3(left, cos(bank)), scale3(above, sin(bank)))
        distance = 46 - 20 * ramp(f, 76, 81) + 55 * ramp(f, 81, 91)
        offset = scale3(radial, distance * (0.50 - 0.39 * u**2))
        eye = add3(b, sub3(offset, scale3(axis, distance)))
        return eye, add3(b, scale3(axis, distance * 0.48))

    def roll(self, f):
        for (_, a, b), (start, end) in zip(
            self.CUTS, [(0, 0), (-13, -3), (-9, 9), (10, 3), (3, -11), (-30, 8)]
        ):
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
        if f < TAPS[0]:
            globe = plane(171, 0, 0)
            size = 24
        else:
            axis = move.heading(f)
            depth = kit.dot(sub3(eye, move.ball(f)), face[6:])
            if f < 62:
                globe = add3(move.ball(f), scale3(axis, (0.35 if f < 28 else 0.46) * depth))
                size = 17 * kit.dot(sub3(eye, globe), face[6:]) / 171
            else:
                ahead = (171 - depth) / -kit.dot(axis, face[6:])
                globe = add3(move.ball(f), scale3(axis, ahead))
                size = 17 + 6 * span(f, 62, 75) + 32 * span(f, 76, 91)**2
        earth.show(f, globe, mul3(euler([0, 0, 0.54 * (f - 19)]), face), [size, size, 1])
        if f < ABSORB:
            close = ramp(f, 2, ABSORB)
            depth = kit.lerp(168, kit.dot(sub3(eye, move.ball(f)), face[6:]) - 2.6, close)
            center = plane(depth, 0, 0)
            ring_size = depth * kit.lerp(size / 76, 0.036, close)
            opacity = 30 - 10 * pulse(f, 8, 3, 4)
            orbit.show(f, center, face, [ring_size, ring_size, 1], opacity)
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
        impact = max(pulse(f, HIT, 1, 3), pulse(f, RELEASE, 1, 4))
        burst = max(pulse(f, ABSORB, 1, 3), beat(f), impact)
        flash.show(f, front, face, 3 + 6 * burst + 9 * impact, 5 + 20 * burst + 5 * impact)
        for i, t in enumerate((*TAPS, HIT, RELEASE)):
            life = 3 if t in TAPS else 6
            if 0 <= f - t < life:
                u = (f - t) / life
                reach = 5 if t in TAPS else 20
                r = 3 + reach * kit.ease_out(u)
                rings[i % 3].show(f, move.ball(t), face, [r, r, 1], 24 * (1 - u))
        if impact or f == RELEASE + 4:
            for i, wisp in enumerate(wisps):
                angle = tau * i / len(wisps) + 0.25 * (1 - impact)
                direction = kit.apply3([cos(angle), sin(angle), 0], face)
                center = add3(front, scale3(direction, 9 - 2 * impact))
                wisp.show(f, center, kit.ribbon(front, center, eye), [1.5, 6, 1], 30 * impact)
        elif f in TAPS:
            for i, wisp in enumerate(wisps):
                angle = tau * i / 6 + f
                start = add3(ball, kit.apply3([cos(angle), sin(angle), -1.7], KICK_FRAME))
                end = add3(ball, kit.apply3([4 * cos(angle), 4 * sin(angle), -4.5], KICK_FRAME))
                wisp.show(f, lerp3(start, end, 0.5), kit.ribbon(start, end, eye), [0.55, 1.9, 1], 22)
    fx.save(texture, move.effect_clips)


TRAIL_STEPS = 19


def trail_fraction(i):
    u = i / (TRAIL_STEPS - 1)
    return u * (0.22 + 0.78 * u)


def trail_mesh(bones, strand=None):
    rows = []
    for i, bone in enumerate(bones):
        u = trail_fraction(i)
        radius = 1.3 + 16 * sqrt(u)
        center, width = 0, radius
        if strand is not None:
            phase = tau * strand / 6
            center = radius * (0.73 * cos(phase + 4.2 * u) + 0.1 * sin(phase + 11 * u))
            width = 0.6 + 0.4 * u
        rows.append(
            [
                ([center + side * width, 0, 0], ((side + 1) / 2, 2 * (1 - u)), (1, 1, 1), bone.name)
                for side in (-1, 1)
            ]
        )
    return [a + b[::-1] for a, b in pairwise(rows)]


def trail_path(move, f, eye):
    head = move.ball(f)
    axis = move.heading(f)
    view = unit(sub3(eye, head))
    across = unit(kit.cross(view, axis))
    # Keep the tapered end behind the opaque ball even when the trail runs toward the eye.
    depth = 1.5 + 5 * max(0, -kit.dot(view, axis)) ** 2
    origin = sub3(head, scale3(view, depth))
    history = [move.ball(f - i / 2) for i in range(2 * (f - RELEASE) + 1)]
    lengths = [dist(a, b) for a, b in pairwise(history)]
    length = min(145, sum(lengths))
    segment, travelled = 0, 0
    path = []
    for i in range(TRAIL_STEPS):
        distance = length * trail_fraction(i)
        while segment < len(lengths) - 1 and travelled + lengths[segment] < distance:
            travelled += lengths[segment]
            segment += 1
        t = (distance - travelled) / lengths[segment]
        previous = sub3(lerp3(history[segment], history[segment + 1], t), head)
        tangent = scale3(axis, -distance)
        drift = 2.7 * (1 - exp(-distance / 16)) ** 2 * sin(0.085 * distance - 0.32 * f)
        point = add3(origin, lerp3(tangent, previous, 0.62))
        path.append(add3(point, scale3(across, drift)))
    return path


def flight(move):
    fx = Effect(move, 3, "radiance")
    bones = [fx.bone(f"wake{i}") for i in range(TRAIL_STEPS)]
    core = fx.part("lance", "ray", trail_mesh(bones), scroll=-0.15)
    spark = fx.part("leadingEdge", "glint")
    bands = [fx.part(f"wave{i}", "echo") for i in range(3)]
    rays = [fx.part(f"beam{i}", "thread", trail_mesh(bones, i), scroll=-0.26) for i in range(6)]
    for f in fx.keys:
        if f <= RELEASE:
            continue
        eye, _ = move.camera(f)
        b = move.ball(f)
        view = unit(sub3(eye, b))
        path = trail_path(move, f, eye)
        width = 1 + 0.4 * pulse(f, RELEASE + 1, 0, 6)
        across = unit(kit.cross(view, move.heading(f)))
        for i, bone in enumerate(bones):
            start, end = path[max(0, i - 1)], path[min(i + 1, len(path) - 1)]
            along = unit(sub3(end, start))
            normal = unit(kit.cross(across, along))
            frame = kit.basis(kit.cross(along, normal), along, normal)
            bone.show(f, path[i], frame, [width, 1, 1])
        for layer in (core, *rays):
            layer.show(f, [0, 0, 0])
        spark.show(f, sub3(b, scale3(view, 2.5)), billboard(b, eye, 18 * f), 9 + 1.4 * sin(f), 19)
        for i, wave in enumerate(bands):
            u = (f - RELEASE + 3 * i) % 9 / 9
            index = 5 + u * (TRAIL_STEPS - 6)
            start, end = path[int(index) : int(index) + 2]
            r = 2 + 13 * u
            wave.show(f, lerp3(start, end, index % 1), kit.aim(sub3(start, end)), [r, r, 1], 28 * (1 - u))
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
        direction = move.heading(f)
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
        growthType=202,
        actCodeAlt=ACT + 9,
        description=base["description"].replace("[風/かぜ]", "[林/はやし]"),
    )
    game.save_commands(commands)
    midgame_shops.install(GameData(), [(13, MANUAL, SLOT, 10000, 872, 872)])
    GLYPHS.update({"ゴー": (394, 0, 39, 0, 25), "ジャ": (211, 0, 46, 0, 25)})
    lettering(SLOT, NAME, chain=True)


if __name__ == "__main__":
    install()
    sfx.install()
    move = GorgeousRay()
    move.build()
    save_script(ACT + 9, move.script(chain=True))
