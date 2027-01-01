"""Build デッキランス, a keeper's single draw cut through an incoming shot."""

from functools import cache
from math import atan2, cos, degrees, exp, sin, tau
from pathlib import Path

from PIL import Image

import hissatsu_kit as kit
import midgame_shops
from field_moves import GLYPHS, Move, body, lettering
from gamedata import GameData
from hissatsu_kit import DATA, add3, apply3, cross, lerp3, scale3, span, sub3, unit
from miniature_heaven_art import stock_texture
from nitro import effectmodel
from nitro.author import euler, mul3
from zeal_beyond import ramp
from zeal_beyond_art import Effect, texture

SLOT, ACT = 507, 109590
COTARL_SHOP, MANUAL, BEAST_FANG = 25, 875, 838
NAME = "デッキランス"
GRAB, HIT, MISS = 74, 110, 196
ORIGIN = [0, 0, -488]
BALL = "model/obj/ball_nsbmd/ball00000001.nsbmd"
ARM = ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"]
CUT = unit([1, -0.6, 0])
NORMAL = [-CUT[1], CUT[0], 0]


def fist(joints, f):
    return kit.world_point(joints, ARM, f, [-1.15, -0.54, 0])


def time(f):
    return f if f < MISS else HIT + f - MISS


def aim_arm(joints, f, side, direction, bend):
    sign = -1 if side == "R" else 1
    axis = scale3(unit(direction), sign)
    back = unit(cross(axis, [0, 1, 0]))
    local = kit.basis(axis, cross(back, axis), back)
    torso = mul3(joints["chest"]["r"][f], joints["waist"]["r"][f])
    upper = mul3(kit.yaw(sign * bend * 0.55), local)
    joints["arm1" + side]["r"][f] = mul3(upper, kit.transpose(torso))
    joints["arm2" + side]["r"][f] = kit.yaw(-sign * bend)


def hold_sword(joints, f, blade):
    weight = ramp(f, GRAB - 9, GRAB)
    if not weight:
        return
    upper = kit.IDENTITY
    for name in ARM[2:]:
        upper = mul3(upper, joints[name]["r"][f])
    elbow = joints["arm2R"]["r"]
    wrist = joints["arm3R"]["r"]
    forearm = scale3(mul3(elbow[f], upper)[:3], -1)
    axis = unit(blade)
    swing = ramp(time(f), 103, 110) - ramp(time(f), 147, 161)
    reach = lerp3(forearm, [0.32, -0.95, 0.85], swing)
    back = unit(cross(reach, axis))
    palm = unit(cross(back, axis))
    glove = kit.basis(palm, back, axis)
    bend = 32 * kit.dot(forearm, axis)
    lower = mul3(kit.yaw(bend), glove)
    elbow[f] = kit.blend_rotation(elbow[f], mul3(lower, kit.transpose(upper)), weight)
    wrist[f] = kit.blend_rotation(wrist[f], kit.yaw(-bend), weight)


class DeckLance(Move):
    slot, act = SLOT, ACT
    cast = (("L1", 0, "_df_s0"),)
    CUTS = [("00", 0, 35), ("01", 36, 69), ("02", 70, 89), ("03", 90, 109),
            ("04", HIT, 151), ("05", 152, MISS - 1), ("06", MISS, MISS + 14)]
    FRAMES = MISS + 15
    EFFECTS = {1: range(2), 2: range(2), 3: range(2), 4: range(1, 7), 5: range(3, 7)}

    def __init__(self):
        self.right = kit.pose_track([
            (0, [-0.12, -1, 0.35, 36]), (14, [0.43, 0.43, 1, 102]),
            (25, [-0.35, 0.02, 1, 41]), (40, [-1, -0.24, 0.6, 17]),
            (66, [-0.26, -0.69, 0.8, 67]), (74, [-1, 0.04, 0.6, 10]),
            (84, [-1, 0.09, 0.57, 18]), (95, [-1, 0.85, 0.43, 58]),
            (104, [-1, 0.88, 0.28, 60]), (106, [-0.91, 0.88, 0.64, 53]),
            (110, [0.12, 0.1, 1, 8]),
            (115, [1, -0.55, 0.48, 21]), (128, [1, -0.71, 0.51, 33]),
            (146, [0.81, -0.63, 0.84, 40]), (154, [0.51, -0.25, 1, 70]),
            (161, [-0.63, 0.31, 1, 57]), (169, [-1, -0.53, 0.31, 15]),
            (173, [-1, -0.46, 0.24, 12]), (195, [-1, -0.49, 0.22, 14]),
        ], MISS)
        self.torso = kit.pose_track([
            (0, [11.2, 9, -14, 3]), (15, [10.4, 12, 10, 2]), (37, [11.5, -6, -20, 0]),
            (65, [11, 4, -6, -4]), (74, [10, 8, -26, 7]), (85, [10.6, 3, -17, 5]),
            (95, [8.3, 8, -39, -15]), (104, [8.0, 10, -43, -18]),
            (110, [10, 7, 21, -4]), (116, [8.9, 22, 63, -11]),
            (132, [9, 18, 58, -10]), (145, [9.3, 13, 48, -7]),
            (155, [10.6, 4, 18, -5]), (161, [10.1, -5, -16, -7]),
            (168, [8.4, 9, -58, 8]), (174, [9.3, 3, -51, 6]), (195, [9.5, 1, -50, 6]),
        ], MISS)
        self.blade = kit.pose_track([
            (0, [-0.53, 1, 0.12]), (74, [-0.53, 1, 0.12]), (86, [-0.75, 1, 0.3]),
            (95, [-1, 0.81, -0.85]), (104, [-1, 0.74, -0.97]), (106, [-1, 0.65, -0.29]),
            (110, [0, 0, 1]), (111, [0.38, -0.20, 0.92]), (116, [1, -0.32, 0.12]), (130, [1, -0.28, -0.13]),
            (146, [1, -0.27, 0.04]), (155, [1, 0.14, 0.36]), (162, [-0.19, 1, 0.34]),
            (167, [-1, 0.27, 0.13]), (170, [-1, -0.31, -0.12]),
            (174, [-1, -0.23, -0.16]), (195, [-1, -0.26, -0.17]),
        ], MISS)
        self.right.extend(kit.pose_track([
            (0, self.right[HIT]), (2, [0.89, -0.36, 0.68, 8]), (5, [1, -0.36, -0.54, 12]),
            (8, [0.62, -0.12, -1, 32]), (14, [0.78, -0.43, -0.75, 48]),
        ], self.FRAMES - MISS))
        self.torso.extend(kit.pose_track([
            (0, self.torso[HIT]), (2, [9.1, 22, 64, -12]), (5, [7.4, 39, 103, -21]),
            (8, [7.8, 33, 116, -16]), (14, [8.8, 13, 100, -9]),
        ], self.FRAMES - MISS))
        self.blade.extend(kit.pose_track([
            (0, self.blade[HIT]), (2, [0.91, -0.26, 0.74]), (4, [1, -0.18, -0.24]),
            (7, [0.19, 0.23, -1]), (9, [-0.12, 0.42, -1]), (14, [0.09, 0.16, -1]),
        ], self.FRAMES - MISS))
        self.keeper = self.player(0, 0)
        self.contact = self.edge(HIT, 13)

    def player(self, size, index):
        if not size and hasattr(self, "keeper"):
            return self.keeper
        j = body(size, self.FRAMES)
        scale = j["waist"]["t"][0][1] / 12.48
        for f in range(self.FRAMES):
            t = time(f)
            h, lean, yaw, tilt = self.torso[f]
            follow = ramp(f, MISS + 2, MISS + 11)
            lunge = kit.pulse(f, MISS + 5, 5, 12)
            j["root"]["t"][f] = list(ORIGIN)
            brace = ramp(t, 85, 95) - ramp(t, 104, 110)
            finish = ramp(t, 154, 169)
            j["waist"]["t"][f] = scale3([yaw * 0.017 - brace + 2.4 * finish + 0.8 * lunge,
                                         h, finish - brace + lunge], scale)
            j["waist"]["r"][f] = kit.yaw(yaw * 0.42)
            j["chest"]["r"][f] = euler([lean, yaw * 0.58, tilt])
            watch = kit.pulse(t, 64, 24, 21)
            chin = 10 * (ramp(t, 116, 133) - ramp(t, 168, 179)) - 5 * finish
            chin += 11 * lunge - 25 * follow
            j["head"]["r"][f] = euler([-lean * 0.7 + chin,
                                        -yaw * 0.89 - 24 * watch + 128 * follow + 28 * lunge, -tilt * 0.68])
            x, y, z, bend = self.right[f]
            aim_arm(j, f, "R", [x, y, z], bend)
            hold_sword(j, f, self.blade[f])
            reach = [1, -0.52 + 0.47 * kit.pulse(t, 38, 24, 30), 0.14 - ramp(t, 107, 117)]
            reach = lerp3(reach, [0.85, 0.33, 1], brace)
            reach = lerp3(reach, [-0.54, -0.02, 1], finish)
            reach = lerp3(reach, [-0.74, 0.45, -1], ramp(f, MISS, MISS + 5))
            aim_arm(j, f, "L", reach, 28 - 10 * brace + 66 * finish)
            for side, sign in (("R", -1), ("L", 1)):
                step = ramp(t, 85, 95) if side == "L" else ramp(t, 156, 168)
                ankle = [(3.95 + 1.85 * step) * sign, 1.8 + 4 * step * (1 - step), (2.45 + step) * sign]
                kit.place_foot(j, side, f, scale3(ankle, scale), foot_frame=kit.yaw((26 + 13 * step) * sign))
            if size:
                grip = fist(self.keeper, f)
                shift = sub3(grip, fist(j, f))
                j["root"]["t"][f] = add3(j["root"]["t"][f], shift)
        return j

    def weapon(self, f):
        t = time(f)
        grip = fist(self.keeper, max(GRAB, f))
        axis = unit(self.blade[f])
        turn = ramp(t, 102, 106) - ramp(t, 114, 122)
        face = lerp3([0, 0, 1], scale3(NORMAL, -1), turn)
        across = unit(cross(axis, face))
        return grip, kit.basis(across, axis, cross(across, axis))

    def edge(self, f, length):
        grip, rot = self.weapon(f)
        return add3(grip, scale3(rot[3:6], length))

    def miss_ball(self, dt):
        return add3(self.contact, [14 + 0.18 * dt, 13.4 - 0.13 * dt - 0.032 * dt**2, 3 - 3.8 * dt])

    def animate(self, folder, prefix, slot, clips, joints):
        if prefix == "bal":
            _, start, end = self.CUTS[3]
            clips.append(("03_bl_1", self.FRAMES, self.FRAMES + end - start))
            for joint in joints:
                for track in joint.values():
                    track.extend(track[start:end + 1])
            joints[2]["t"][self.FRAMES:] = [self.miss_ball(f - HIT) for f in range(start, end + 1)]
        super().animate(folder, prefix, slot, clips, joints)

    def ball(self, f):
        if f < HIT:
            return add3(self.contact, [0, 0.18 * (HIT - f), (HIT - f) * 5.6])
        if f < MISS:
            return [0, -150, -488]
        return self.miss_ball(f - MISS)

    def ball_scale(self, f):
        return [0 if HIT <= f < MISS else 1.55 - 0.55 * ramp(f, MISS, MISS + 16)] * 3

    def ball_rotation(self, f):
        return euler([(time(f) - HIT) * 28, 0, 0])

    def camera(self, f):
        if f < 36:
            u = ramp(f, 0, 38)
            eye = [12 - 28 * u, 22 - 15 * u, 23 + 47 * u]
            target = [0, 19 - 6 * u, 0]
        elif f < 70:
            u = span(f, 36, 70)
            eye = [-24 + 33 * u, 40 - 17 * u, 61 + 8 * u]
            target = [-7 - 3 * u, 17 + 5 * u, 3]
        elif f < 90:
            u = ramp(f, 75, 89)
            eye = [-21 + 17 * u, 13 - 7 * u, 26 + 42 * u]
            target = [-8 - 2 * u, 16 + 3 * u, 4]
        elif f < HIT:
            u = ramp(f, 90, 109)
            eye = [-13 + 48 * u, 7 + 15 * u, 64 - 2 * u]
            target = lerp3([-3, 16, 0], [2, 20, 22], u)
            target[1] += 3.6 * kit.pulse(f, 104, 10, 5)
        elif f < 152:
            u = ramp(f, 111, 127)
            target = add3(sub3(self.contact, ORIGIN), [0, -8 * u, 2 * u])
            settle = ramp(f, 126, 151)
            eye = add3(target, [15 - 23 * u - 10 * settle, 6 - 9 * settle, 25 + 22 * u - 6 * settle])
        elif f < MISS:
            u = ramp(f, 152, 194)
            eye = [14 - 27 * u, 8 - 6 * u, 72 - 17 * u]
            target = [6 - 15 * u - 3 * kit.pulse(f, 168, 9, 10), 13 - 2 * u, 0]
        else:
            return add3(ORIGIN, [84, 18, 6]), add3(ORIGIN, [1, 14, 3])
        shake, offset = kit.shake_dual(f, GRAB if f < HIT else HIT, 1.35)
        return add3(ORIGIN, add3(eye, shake)), add3(ORIGIN, add3(target, offset))

    def roll(self, f):
        return 8 * kit.pulse(f, 39, 39, 31) - 7 * kit.pulse(f, 99, 9, 11)


@cache
def paint(name):
    if name == "aura":
        return aura_texture()
    if name == "wake":
        return wake_texture()
    if name == "leather":
        return stock_texture(name, BALL, "ball01_00", "ball01_00_pl")
    if name not in ("saber", "card"):
        return texture(name)
    image = Image.open(Path(__file__).with_name(f"deck_lance_{name}.png")).convert("RGB")
    indexed = image.quantize(16)
    colors = indexed.getpalette()
    palette = [colors[i:i + 3] for i in range(0, 48, 3)]
    if name == "card":
        palette = [[min(255, int(v * 1.9)) for v in color] for color in palette]
        palette[0] = [255, 200, 211]
    indices = indexed.tobytes()
    pixels = bytes(lo | hi << 4 for lo, hi in zip(indices[::2], indices[1::2]))
    bank = effectmodel.texture(name, 1, 1, [0], [0], palette, effectmodel.FORMAT_A3I5)
    height = 128 if name == "card" else 256
    return dict(bank, width=64, height=height, format=3, palette=bank["palette"][:32],
                texels=pixels.ljust(32 * height, b"\0"))


WHITE = (1, 1, 1)
ROSE = (1, 0.14, 0.35)
RIM = (1, 0.69, 0.78)
CARDS = 54
STACK_START, STACK_END = 24, 54
FORGE, READY = 61, 69


def card_mesh():
    corners = [(-3, -2), (3, -2), (3, 2), (-3, 2)]
    faces = []
    for side in (-1, 1):
        faces.append([([x, y, side * 0.18], (0.5 + y * 0.245, 0.375 - x * 0.122), WHITE)
                      for x, y in corners])
    for i, (x, y) in enumerate(corners):
        end = corners[(i + 1) % 4]
        faces.append([([a, b, z], (0.5, 0.9), shade)
                      for (a, b), z, shade in [((x, y), -0.18, ROSE), (end, -0.18, ROSE),
                                               (end, 0.18, RIM), ((x, y), 0.18, RIM)]])
    return faces


def arrival(i):
    return STACK_START + (STACK_END - STACK_START) * i / (CARDS - 1)


def swarm(move):
    grip, axis = move.weapon(GRAB)
    for slot in range(1, 4):
        deck = Effect(move, slot, f"swarm{slot}")
        for i in range(slot - 1, CARDS, 3):
            part = deck.part(f"seal{i}", "card", card_mesh(), opaque=True)
            height = (i + 0.5) * 0.39 - 2.5
            landing = add3(grip, scale3(axis[3:6], height))
            for f in range(2 + i % 13, READY + 1):
                angle = i * 2.4 + f * (0.09 + 0.012 * (i % 4))
                radius = 15 + 2.8 * (i % 7)
                p = add3(ORIGIN, [radius * cos(angle), 16 + 11 * sin(i * 3.8 + f * 0.12),
                                  radius * 0.82 * sin(angle)])
                u = ramp(f, arrival(i) - 13, arrival(i))
                pos = lerp3(p, landing, u)
                spin = euler([68 * sin(angle + i), 43 * cos(angle), 64 * sin(angle)])
                target = mul3(euler([-90, 0, 0]), axis)
                turn = kit.blend_rotation(spin, target, u)
                glow = ramp(f, 2 + i % 13, 7 + i % 13)
                squeeze = ramp(f, FORGE, READY)
                taper = ramp(height, 14, 19)
                pos = add3(pos, scale3(axis[3:6], squeeze * (height * 0.14 + 1)))
                if f < READY - 2:
                    part.show(f, pos, turn, [glow * (1 - squeeze * (0.41 + 0.59 * taper)),
                                             glow * (1 - 0.95 * squeeze), glow * (1 - squeeze)],
                              31 * (1 - ramp(f, FORGE + 3, READY - 2)))
        deck.save(paint)


def saber_mesh():
    mesh = []

    def vertex(x, y, z, light=1):
        height = (1930 - y) * 0.0115
        if y > 1650:
            height += 0.72 * min(1, (y - 1650) / 140) - 1.44 * ramp(y, 1850, 2025)
        return ([x * 0.014, height, z * 0.8],
                ((362 + x) / 724, y / 2172), (light,) * 3)

    def bridge(a, b):
        mesh.extend([p, q, s, r] for p, q, r, s in zip(a, a[1:], b, b[1:]))

    for side in (-1, 1):
        for front in (-1, 1):
            def rail(y, width, thickness):
                return [vertex(side * x * width, y, front * z * thickness)
                        for x, z in [(0, 0.43), (46, 0.43), (53, 0.68), (90, 0.49), (124, 0)]]

            base, shoulder = rail(1650, 1, 1), rail(273, 1, 1)
            bridge(base, shoulder)
            tip = vertex(0, 22, 0)
            mesh.extend([a, b, tip] for a, b in zip(shoulder, shoulder[1:]))
            wing = []
            for x, top, bottom, depth in [
                (0, 1596, 1829, 1.24), (62, 1640, 1820, 0.86), (77, 1640, 1778, 0.72),
                (119, 1640, 1762, 0.68), (164, 1629, 1778, 0.61), (204, 1606, 1836, 0.55),
                (224, 1530, 1775, 0.44), (256, 1560, 1735, 0.32), (288, 1630, 1737, 0.2),
                (326, 1758, 1759, 0),
            ]:
                row = [vertex(x * side, y, z * front) for y, z in
                       [(top, 0), (top + (bottom - top) * 0.35, depth), (bottom, 0)]]
                if wing:
                    bridge(wing, row)
                wing = row
            mesh.append([vertex(side * x, y, front * z) for x, y, z in
                         [(204, 1606, 0), (176, 1444, 0), (256, 1560, 0), (224, 1530, 0.44)]])
    previous = []
    for y, radius in [(1790, 51), (1850, 30), (2025, 30), (2076, 68), (2155, 4)]:
        ring = [vertex(radius * cos(i * tau / 8), y, radius * sin(i * tau / 8) * 0.019,
                       0.77 + 0.23 * cos(i * tau / 8)) for i in range(9)]
        if previous:
            bridge(previous, ring)
        previous = ring
    return mesh


def curled_glove():
    # The keeper mesh ends at a flat edge. Continue it around the leather grip.
    mesh = []
    profile = [(-0.58, 0.54, 0.72), (-0.87, 0.12, 0.98), (-0.64, -0.55, 0.92),
               (0.04, -0.76, 0.83), (0.57, -0.48, 0.66), (0.55, 0.35, 0.52)]
    for low, high in [(-0.93, -0.34), (-0.34, 0.28), (0.28, 0.91)]:
        previous = []
        for height, radius, shade in [(low, 0.79, 0.63), (low + 0.19, 1, 1), (high, 0.88, 0.92)]:
            row = [([x * radius, y * radius, height], (0.01, 0.01), scale3([1, 0.96, 0.90], light * shade))
                   for x, y, light in profile]
            if previous:
                mesh.extend([a, b, d, c] for a, b, c, d in zip(previous, previous[1:], row, row[1:]))
            previous = row
    return mesh


def aura_texture():
    palette = [(112, 0, 27), (167, 1, 43), (209, 3, 46), (241, 6, 60),
               (255, 24, 78), (255, 53, 104), (255, 119, 155), (255, 217, 225)]
    colors, alpha = [], []
    for row in range(64):
        h = row / 63
        taper = 1 - 0.85 * kit.smooth(5 * (h - 0.76))
        fade = kit.smooth(9 * h) * kit.smooth(13 * (1 - h))
        for column in range(32):
            x = abs((column - 15.5) / 15.5)
            d = abs(x - 0.31 * taper)
            heat = exp(-5 * d) + 0.24 * exp(-30 * d) + 0.04 * sin(h * 41 + x * 8)
            colors.append(round(7 * kit.clamp01(heat)))
            alpha.append(round(31 * fade * kit.clamp01(heat * kit.smooth(1.7 * (1 - x)))))
    return effectmodel.texture("aura", 32, 64, colors, alpha, palette)


def illuminate(move, fx):
    aura = fx.part("aura", "aura")
    gleam = fx.part("glint", "pearl")
    star = fx.part("star", "blaze")
    for start, end in ((GRAB, HIT - 2), (156, MISS - 1)):
        for f in range(start, end + 1):
            eye = move.camera(f)[0]
            base = move.edge(f, 1)
            tip = move.edge(f, 22)
            facing = kit.ribbon(base, tip, eye)
            light = ramp(f, start, start + 7) * (1 - ramp(f, end - 8, end))
            pulse = kit.pulse(f, GRAB + 7, 7, 11) + kit.pulse(f, 98, 9, 9) + kit.pulse(f, 181, 11, 12)
            aura.show(f, move.edge(f, 11.5), facing, [5.7, 12, 1], light * (15 + 14 * pulse))
    for start, peak in ((GRAB, 85), (170, 182)):
        for f in range(start, peak + 8):
            eye = move.camera(f)[0]
            t = ramp(f, start, peak)
            p = move.edge(f, 3.6 + 17 * t)
            facing = kit.billboard(p, eye, 24 - 43 * t)
            p = add3(p, scale3(facing[6:9], 1.3))
            hot = kit.pulse(f, peak, 5, 8)
            gleam.show(f, p, facing, [4.5 + 3.5 * hot, 1.2, 1], 30 * kit.pulse(f, peak - 3, 8, 8))
            star.show(f, p, facing, 7.5 * hot, 30 * hot)


def forge(move):
    fx = Effect(move, 4, "bloodSteel")
    blade = fx.part("lance", "saber", saber_mesh(), opaque=True)
    inlay = []
    for side in (-1, 1):
        for i in range(7):
            y = 3.5 + 2.2 * i
            inlay.append([([x, y + dy, side * 0.4], (u, v), WHITE)
                          for x, dy, u, v in [(-0.65, 0, 0, 0.74), (0.65, 0, 1, 0.74),
                                              (0.65, 2.18, 1, 0), (-0.65, 2.18, 0, 0)]])
    spine = fx.part("seals", "card", inlay, opaque=True)
    spark = fx.part("spark", "blaze")
    line = fx.part("shine", "point")
    nimbus = fx.part("nimbus", "glow")
    fingers = fx.part("fingers", "saber", curled_glove(), opaque=True)
    for f in range(FORGE, move.FRAMES):
        grip, rot = move.weapon(f)
        u = ramp(f, FORGE, READY)
        size = [u, 0.84 + 0.16 * u, u]
        blade.show(f, grip, rot, size)
        spine.show(f, grip, rot, size)
        if f >= GRAB:
            hand = kit.IDENTITY
            for name in ARM:
                hand = mul3(hand, move.keeper[name]["r"][f])
            fingers.show(f, grip, hand, [1, 1, 1])
        if GRAB < f < GRAB + 12:
            p = move.edge(f, 3)
            strength = kit.pulse(f, GRAB + 3, 3, 9)
            spark.show(f, p, kit.billboard(p, move.camera(f)[0], f * 7), 8 * strength, 30 * strength)
            p = move.edge(f, 10)
            nimbus.show(f, p, kit.billboard(p, move.camera(f)[0]), 18, 21 * strength)
            line.show(f, p, rot, [3, 16, 1], 28 * strength)
    illuminate(move, fx)
    fx.save(paint)


def hemisphere(side):
    mesh = kit.api.model_json(BALL)["meshes"][0]
    shell, boundary = [], set()
    for start in range(0, len(mesh["positions"]) // 3, 3):
        triangle = []
        for i in range(start, start + 3):
            p = sub3(mesh["positions"][3*i:3*i+3], [0, 2, 0])
            uv = mesh["uvs"][2*i:2*i+2]
            triangle.append((p, uv, kit.dot(p, NORMAL) * side))
        clipped = []
        for j, (p, uv, d) in enumerate(triangle):
            prev, tex, h = triangle[j-1]
            if h * d < 0:
                u = h / (h - d)
                q = lerp3(prev, p, u)
                clipped.append((q, lerp3(tex, uv, u)))
                boundary.add(tuple(round(v, 5) for v in q))
            if d >= 0:
                clipped.append((p, uv))
        if len(clipped) >= 3:
            shell.append([(p, uv, [0.78 + 0.1 * p[1]] * 3) for p, uv in clipped])
    rim = sorted(boundary, key=lambda p: atan2(p[2], kit.dot(CUT, p)))
    cap = []
    for i, p in enumerate(rim):
        q = rim[i - 1]
        cap.append([(v, (0.5, 0.5), color) for v, color in
                    [(p, WHITE), (q, WHITE), (scale3(q, 0.9), RIM), (scale3(p, 0.9), RIM)]])
        cap.append([(v, (0.5, 0.5), color) for v, color in
                    [(scale3(p, 0.9), (0.19, 0.1, 0.16)), (scale3(q, 0.9), (0.19, 0.1, 0.16)),
                     ([0, 0, 0], (0.035, 0.015, 0.06))]])
    return shell, cap


TRAIL_STEPS = 9


def wake_texture():
    palette = [(44, 2, 18), (96, 3, 33), (148, 3, 40), (209, 7, 56),
               (252, 22, 65), (255, 68, 107), (255, 159, 181), (255, 244, 240)]
    colors, alpha = [], []
    for row in range(32):
        age = row / 31
        for column in range(64):
            u = column / 63
            streak = sin(73 * u + age) + 0.7 * sin(121 * u - 2 * age)
            line = exp(-52 * abs(u - 0.91 + 0.032 * age))
            hot = exp(-9 * age) + 0.78 * line + 0.2 * streak
            taper = kit.smooth(4 * u) * kit.smooth(17 * (1 - u))
            colors.append(round(7 * kit.clamp01(0.52 - 0.35 * age + 0.64 * hot)))
            alpha.append(round(31 * taper * (1 - age) ** 1.4 * kit.clamp01(0.62 + hot)))
    return effectmodel.texture("wake", 64, 32, colors, alpha, palette)


def blade_trail(move, fx):
    bones = [fx.bone(f"edge{i}") for i in range(TRAIL_STEPS)]
    mesh = []
    previous = []
    for i, bone in enumerate(bones):
        age = i / (TRAIL_STEPS - 1)
        row = [([0, length, 0], (u, age), WHITE, bone.name)
               for u, length in [(0, 4.2 + age * 11), (0.91, 20.7), (1, 22)]]
        for a, b, c, d in zip(previous, previous[1:], row, row[1:]):
            mesh.extend(([a, b, c], [b, d, c]))
        previous = row
    trail = fx.part("slash", "wake", mesh)
    for start in (HIT, MISS):
        for f in range(HIT - 6 if start == HIT else MISS, start + 11):
            t = time(f)
            strength = ramp(t, HIT - 6, HIT - 2) * (1 - ramp(t, HIT + 4, HIT + 10))
            trail.show(f, [0, 0, 0], alpha=30 * strength)
            for i, bone in enumerate(bones):
                sample = f - i / 2
                if start == MISS and sample < MISS:
                    sample -= MISS - HIT
                key = int(sample)
                pos, rot = move.weapon(key)
                if sample != key:
                    next_pos, next_rot = move.weapon(key + 1)
                    pos = lerp3(pos, next_pos, 0.5)
                    rot = kit.blend_rotation(rot, next_rot, 0.5)
                bone.show(f, pos, rot)


def impact(move):
    fx = Effect(move, 5, "cleave")
    for side, label in ((-1, "lower"), (1, "upper")):
        shell, cap = hemisphere(side)
        surface = {tuple(p) for poly in shell for p, _, _ in poly}
        landing = 10 if side < 0 else 13
        panel = fx.part(label, "leather", shell, opaque=True)
        lining = fx.part(label + "Cut", "wash", cap, opaque=True)
        flat = degrees(atan2(NORMAL[0], NORMAL[1]))
        tilt = [-side * 12, side * 3, -side * 11]

        def ground(rot):
            return -1.55 * min(apply3(v, rot)[1] for v in surface)

        height = move.contact[1] + side * 0.7 * NORMAL[1] - ground(euler(tilt))
        for f in range(HIT, MISS):
            dt = f - HIT
            roll = ramp(dt, 0, landing + 8)
            hop = span(dt, landing, landing + 5)
            bounce = 2.8 * hop * (1 - hop)
            p = add3(move.contact, scale3(NORMAL, side * 0.7))
            p[0] += side * (0.43 * min(dt, landing) + 1.65 * ramp(dt, landing, landing + 9))
            p[2] += 4 * roll
            if dt < landing:
                u = dt / landing
                rot = euler(scale3(tilt, u))
                p[1] += 0.31 * side * dt * (1 - u) - height * u**2
            else:
                rock = 5 * kit.pulse(dt, landing + 8, 2, 3)
                rot = euler(lerp3(tilt, [0, 0, flat + rock], ramp(dt, landing, landing + 6)))
                p[1] = ground(rot) + bounce
            for track in (panel, lining):
                track.show(f, p, rot, 1.55)
    blade_trail(move, fx)
    for i in range(9):
        spark = fx.part(f"ember{i}", "point")
        a = tau * i / 9
        for dt in range(14):
            p = add3(move.contact, [dt * 1.35 * cos(a), dt * sin(a) - 0.034 * dt**2, dt * 0.24])
            pos = kit.billboard(p, move.camera(HIT + dt)[0], i * 40 - 90)
            spark.show(HIT + dt, p, pos, [0.27, 2.1, 1], 30 * (1 - dt / 14))
    fx.save(paint)


def install_manual(game):
    midgame_shops.install(game, [(COTARL_SHOP, MANUAL, SLOT, 10000, BEAST_FANG, BEAST_FANG)])


def install():
    game = GameData()
    commands = game.load_commands()
    players = game.load_players()
    current = commands[SLOT]
    if current["actCode"] != ACT and any(current[k] for k in ("name", "category", "actCode")):
        raise ValueError(f"Occupied command {SLOT}")
    commands[SLOT] = dict(commands[441], id=SLOT, name=NAME, element=2, power=90, tpCost=50, catchType=0, growthType=103,
                          description="[林/はやし]　ＴＰ５０　[１人/ひとり]　キャッチ\nキーパー[技/わざ]", actCode=ACT)
    keeper = next(p for p in players if p["unitNo"] == 3321)
    if keeper["learn3Command"] not in (353, SLOT):
        raise ValueError("Yamafuda's fourth move has changed")
    keeper["learn3Command"] = SLOT
    game.save_commands(commands)
    game.save_players(players)
    install_manual(GameData())
    original = GLYPHS.copy()
    try:
        GLYPHS.update({"ッ": (175, 46, 65, 26, 34), "キ": (122, 0, 30, 0, 18),
                       "ラン": (194, 0, 42, 0, 24)})
        lettering(SLOT, NAME)
    finally:
        GLYPHS.clear()
        GLYPHS.update(original)


if __name__ == "__main__":
    import deck_lance_sfx

    install()
    deck_lance_sfx.install()
    move = DeckLance()
    move.motion()
    swarm(move)
    forge(move)
    impact(move)
