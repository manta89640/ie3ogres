"""Lock an articulated gauntlet around the keeper’s fist for Full Metal Punch."""

import re
import struct
from math import acos, cos, degrees, dist, sin, tau

import hissatsu_kit as kit
from hissatsu_visibility import apply_visibility
import ultima_hand as keeper
from field_moves import Move, blend_transition, body, pose, save_script, stock
from field_sfx import METAL, METAL_BANK
from field_shots import ICE, Effect, texture, zeal
from hissatsu_kit import DATA, add3, apply3, billboard, pulse, scale3, span, sub3
from keeper_lightning import lightning_texture, wrist_bolts
from miniature_heaven_art import stock_texture
from nitro import author, model, nsbmd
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


def shorten_wrist(display):
    # The stock palm's matrix slot also carries a long forearm below the wrist.
    commands = bytearray(display)
    cursor = slot = 0
    while cursor < len(commands):
        group = commands[cursor : cursor + 4]
        cursor += 4
        for opcode in group:
            if opcode == 0x14:
                slot = commands[cursor] & 31
            elif slot == 0 and opcode in (0x23, 0x27):
                height = cursor + (2 if opcode == 0x23 else 0)
                y = struct.unpack_from("<h", commands, height)[0]
                if y < 0:
                    struct.pack_into("<h", commands, height, round(y * 0.16))
            cursor += 4 * nsbmd.GX_ARGS[opcode]
    return bytes(commands)


def hand_model():
    doc = model.decode((SOURCE / "01.nsbmd").read_bytes())
    doc["models"][0]["name"] = "steelHand"
    palm = doc["models"][0]["shapes"][0]
    palm["dl"] = shorten_wrist(palm["dl"])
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


# Shoulder pitch, forearm elevation, bearing, and palm turn.
PUNCH = kit.pose_track(
    [
        (0, [-30, 15, -42, 62]),
        (27, [-21, 19, -42, 62]),
        (40, [8, 28, -44, 48]),
        (48, [-4, 24, -46, 44]),
        (62, [-38, 37, -57, 65]),
        (76, [-49, 43, -68, 77]),
        (86, [-54, 41, -77, 84]),
        (94, [-46, 35, -74, 80]),
        (99, [-32, 29, -61, 68]),
        (101, [-21, 23, -48, 52]),
        (104, [2, 4, -26, 0]),
        (107, [1, 5, -31, 3]),
        (110, [8, 8, -30, 0]),
        (120, [-8, 9, -23, 6]),
        (126, [-4, 18, -23, 10]),
        (136, [-14, 23, -29, 23]),
        (155, [-36, 19, -40, 55]),
    ],
    keeper.FRAMES,
)


def punch_angles(f, t):
    upper, elevation, bearing, roll = PUNCH[t]
    strain = pulse(f, 211, 6, 5) + 1.3 * pulse(f, 219, 3, 6)
    return upper - 24 * strain, elevation + 7 * strain, bearing - 4 * strain, roll + 13 * strain


def guard_arm(j, f, t):
    weight = ramp(t, 18, 30) * (1 - ramp(t, 156, 173)) * (1 - ramp(f, 218, 230))
    if not weight:
        return
    wind = ramp(t, 46, 84) * (1 - ramp(t, 93, 104))
    drive = ramp(t, 86, 105) * (1 - ramp(t, 111, 134))
    turn = ramp(t, 92, 105) * (1 - ramp(t, 115, 146))
    waist = mul3(j["waist"]["r"][f], j["root"]["r"][f])
    load = pulse(t, 88, 8, 10) + pulse(f, 120, 5, 9)
    chest = euler([5 + 10 * wind + 42 * drive + 15 * load, -42 - 9 * wind + 42 * turn, -3 - 17 * wind - 14 * drive])
    head = euler([5 - 9 * drive, -33 - 7 * wind + 8 * turn, -4 - 12 * drive])
    airborne = ramp(t, 90, 97) * (1 - ramp(t, 110, 118))
    transfer = ramp(t, 97, 105)
    if airborne:
        lean = mul3(euler([61 + 17 * transfer, 0, 0]), kit.yaw(-57 + 22 * transfer))
        chest = kit.blend_rotation(chest, mul3(kit.yaw(-17 + 30 * transfer), lean), airborne)
        head = kit.blend_rotation(head, euler([19, -37 + 12 * transfer, -18]), airborne)
    upper, elevation, bearing, _ = punch_angles(f, t)
    arm = mul3(euler([0, 0, -upper]), kit.yaw(90 + bearing - 32 * wind))
    forearm = mul3(euler([0, 0, -elevation]), kit.yaw(90 + bearing))
    swing = ramp(t, 90, 103) * (1 - ramp(t, 110, 124))
    lead = mul3(
        euler([0, 0, -42 + 13 * wind - 24 * drive + 57 * swing]), kit.yaw(-99 - 8 * wind + 39 * drive + 102 * swing)
    )
    for name, target in (
        ("chest", mul3(chest, kit.transpose(waist))),
        ("head", mul3(head, kit.transpose(chest))),
        ("arm1R", mul3(arm, kit.transpose(chest))),
        ("arm2R", mul3(forearm, kit.transpose(arm))),
        ("arm3R", kit.IDENTITY),
        ("arm1L", mul3(lead, kit.transpose(chest))),
        ("arm2L", euler([0, 0, 90 - 30 * wind + 20 * drive - 74 * airborne])),
    ):
        keys = j[name]["r"]
        keys[f] = kit.blend_rotation(keys[f], target, weight)


def punch_pose(j, size, f, t, yaw):
    key = (
        9
        + 6 * span(t, 52, 72)
        + 7 * ramp(t, 72, 86)
        + 5 * span(t, 86, 99)
        + 4 * span(t, 99, 104)
        + 5 * span(t, 104, 108)
        + 8 * span(t, 108, 111)
        + 2 * span(t, 111, 128)
    )
    finish = ramp(t, 127, 153)
    for act, frame, weight in (
        (103020, key, ramp(t, 49, 74) * (1 - ramp(f, 208, 222))),
        (103440, 126 + 6 * ramp(t, 135, 157) + 12 * span(t, 157, 200), finish if f < 202 else 0),
    ):
        if weight:
            index = int(frame)
            hips = stock(act, size)["waist"]["t"]
            center = kit.lerp3(hips[index], hips[index + 1], frame - index)
            if size and act == 103020:
                reference = stock(act, 0)["waist"]["t"]
                travel = kit.lerp3(reference[index], reference[index + 1], frame - index)
                center[0], center[2] = travel[0], travel[2]
            pose(j, size, f, act, frame, center, weight, yaw)


def plant_leg(j, side, f, ankle, boot, weight):
    thigh, shin, foot = (j[bone + side] for bone in ("leg1", "leg2", "leg3"))
    hip = kit.world_point(j, ["leg1" + side, "waist"], f)
    upper, lower = -shin["t"][f][1], -foot["t"][f][1]
    reach = min(dist(hip, ankle), (upper + lower) * 0.999)
    bend = acos((reach**2 - upper**2 - lower**2) / (2 * upper * lower))
    angle = acos((upper**2 + reach**2 - lower**2) / (2 * upper * reach))
    up = kit.unit(sub3(hip, ankle))
    lateral = kit.unit(kit.cross(up, boot[6:]))
    plane = kit.basis(lateral, up, kit.cross(lateral, up))
    leg = mul3(euler([-degrees(angle), 0, 0]), plane)
    knee = euler([degrees(bend), 0, 0])
    for joint, target in (
        (thigh, mul3(leg, kit.transpose(j["waist"]["r"][f]))),
        (shin, knee),
        (foot, mul3(boot, kit.transpose(mul3(knee, leg)))),
    ):
        joint["r"][f] = kit.blend_rotation(joint["r"][f], target, weight)


def push_off(j, size):
    root = j["root"]
    waist = j["waist"]
    height = kit.pose_track(
        [
            (70, [8]),
            (78, [9.2]),
            (82, [8.4]),
            (87, [6.0]),
            (89, [6.6]),
            (91, [9.3]),
            (94, [12.0]),
            (98, [13.15]),
            (101, [13.0]),
            (104, [12.2]),
            (106, [11.4]),
        ],
        107,
    )
    for f in range(71, 106):
        weight = ramp(f, 70, 78) * (1 - ramp(f, 103, 106))
        target = height[f][0] - (0, 2.65 - 1.7 * ramp(f, 97, 104), 1.05 * (1 - ramp(f, 93, 100)))[size]
        root["t"][f][1] = kit.lerp(root["t"][f][1], target - waist["t"][f][1], weight)
    for side, plant, lift in (("R", 85, 88), ("L", 90, 91)):
        hip = kit.world_point(j, ["leg1" + side, "waist", "root"], plant)
        far = side == "R"
        stride = (1, 0.76, 0.45)[size]
        anchor = add3(hip, scale3([-0.7, 0, -3.3] if far else [2.8, 0, 0.0], stride))
        anchor[1] = 1.3
        if size == 2:
            anchor[0] += 0.8
            anchor[2] += 1.25 if far else -0.3
        for f in range(71, lift + 6):
            weight = ramp(f, 70, 78) * (1 - ramp(f, lift + 1, lift + 6))
            local = kit.transpose(root["r"][f])
            rise = ramp(f, lift - 2, lift + 2)
            clearance = 1.2 * rise + 3.4 * ramp(f, lift, lift + 3)
            if not far:
                clearance += pulse(f, lift, 2, 2)
            ankle = add3(anchor, [0.6 * rise, clearance, -0.1 * rise])
            target = apply3(sub3(ankle, root["t"][f]), local)
            foot = mul3(euler([32 * rise, -62 if far else -35, 0]), local)
            plant_leg(j, side, f, target, foot, weight)
    blend_transition(j, "leg", 91, 98)


def settle(j, f):
    bounce = pulse(f, 241, 5, 8)
    roll = ramp(f, 234, 245) - 0.37 * ramp(f, 245, 260)
    for name, angles in (
        ("waist", [0, 7 * roll, 9 * roll]),
        ("chest", [5 * bounce, 13 * roll, 0]),
        ("head", [-15 * pulse(f, 250, 10, 14), 16 * ramp(f, 244, 265), 0]),
        ("leg1L", [33 * ramp(f, 237, 248) - 9 * pulse(f, 251, 3, 7), 0, 0]),
        ("leg1R", [74 * ramp(f, 240, 254) - 12 * pulse(f, 257, 3, 8), 0, 0]),
    ):
        keys = j[name]["r"]
        keys[f] = mul3(keys[f], euler(angles))

    chest = mul3(j["chest"]["r"][f], j["waist"]["r"][f])
    for side, angle in (("L", 22 * ramp(f, 234, 237)), ("R", 65 * ramp(f, 239, 252) - 12 * pulse(f, 255, 3, 9))):
        arm = j["arm1" + side]["r"]
        lowered = mul3(mul3(arm[f], chest), euler([0, 0, angle]))
        arm[f] = mul3(lowered, kit.transpose(chest))


def brace_on_fist(j):
    facing = kit.yaw(-22)
    hip = kit.world_point(j, ["waist", "root"], 178)
    shoulder = j["arm1R"]["t"][178]
    anchor = add3(hip, apply3([shoulder[0] - 0.7, 0, shoulder[1] + 0.3], facing))
    anchor[1] = 2.05
    upper, lower = (-j[name]["t"][178][0] for name in ("arm2R", "arm3R"))
    for f in range(166, keeper.F_FAIL_0):
        drop = ramp(f, 165, 177)
        sink = pulse(f, 180, 4, 8) + 0.65 * ramp(f, 187, 199)
        waist = mul3(j["waist"]["r"][f], j["root"]["r"][f])
        chest = mul3(euler([66 + 9 * sink, 0, 14 + 4 * sink]), facing)
        head = mul3(euler([48 + 18 * sink, 0, -6]), facing)
        pivot = kit.world_point(j, ["waist", "root"], f)
        origin = add3(pivot, apply3(shoulder, chest))
        down = kit.unit(sub3(anchor, origin))
        reach = min(dist(anchor, origin), upper + lower)
        bend = acos((reach**2 + upper**2 - lower**2) / (2 * reach * upper))
        hinge = kit.unit(kit.cross(facing[6:], down))
        back = kit.cross(hinge, down)
        elbow = add3(origin, scale3(add3(scale3(down, cos(bend)), scale3(back, sin(bend))), upper))

        def arm_frame(start, end, hinge=hinge):
            axis = kit.unit(sub3(start, end))
            return kit.basis(axis, scale3(hinge, -1), kit.cross(hinge, axis))

        arm = arm_frame(origin, elbow)
        forearm = arm_frame(elbow, anchor)
        glove = mul3(euler([55, 0, 90]), facing)
        rest = mul3(euler([0, 0, -25 + 11 * sink]), kit.yaw(16))
        hanging = mul3(euler([0, 0, -62 - 6 * sink]), kit.yaw(-76))
        for name, target in (
            ("chest", mul3(chest, kit.transpose(waist))),
            ("head", mul3(head, kit.transpose(chest))),
            ("arm1R", mul3(arm, kit.transpose(chest))),
            ("arm2R", mul3(forearm, kit.transpose(arm))),
            ("arm3R", mul3(glove, kit.transpose(forearm))),
            ("arm1L", mul3(rest, kit.transpose(chest))),
            ("arm2L", mul3(hanging, kit.transpose(rest))),
            ("arm3L", euler([33, 0, -17])),
        ):
            keys = j[name]["r"]
            keys[f] = kit.blend_rotation(keys[f], target, drop)


def dive(size):
    j = body(size, keeper.FRAMES)
    path = kit.pose_track(
        [
            (0, [30, 0, -504, -17]),
            (12, [24, 0, -501, -29]),
            (24, [23, 0, -499, -43]),
            (40, [21, 0, -498, -47]),
            (56, [20, 0, -497, -39]),
            (76, [21, 0, -499, -27]),
            (85, [22, 0, -500, -24]),
            (87, [21.5, 0, -499.5, -26]),
            (89, [20, 0, -498, -31]),
            (91, [16, 0, -495, -38]),
            (95, [3, 4, -485, -44]),
            (100, [-14, 5, -474, -42]),
            (104, [-29, 3, -464, -35]),
            (106, [-34, 2.4, -461, -31]),
            (109, [-39, 1.7, -457, -27]),
            (114, [-42, 0.9, -455, -19]),
            (119, [-42.8, 0, -454, -15]),
            (133, [-43, 0, -454, -19]),
            (151, [-43, 0, -455, -27]),
            (201, [-43, 0, -455, -27]),
            (202, [-34, 2.4, -461, -31]),
            (206, [-38, 1.4, -462, -25]),
            (211, [-40, 0, -469, -21]),
            (216, [-42, 0, -476, -26]),
            (220, [-43, 0, -481, -17]),
            (226, [-46, 0, -502, -24]),
            (237, [-51, 0, -520, -37]),
            (246, [-53, 0, -525, -47]),
            (265, [-54, 0, -526, -51]),
        ],
        keeper.FRAMES,
    )
    for f, (x, y, z, yaw) in enumerate(path):
        t = f if f < 202 else f - 96
        compression = 0.82 * pulse(t, 85, 11, 4) + pulse(t, 119, 4, 9)

        def sample(key, weight, f=f, yaw=yaw):
            hips = stock(103530, size)["waist"]["t"]
            lo = int(key)
            h = kit.lerp(hips[lo][1], hips[min(lo + 1, len(hips) - 1)][1], key - lo)
            pose(j, size, f, 103530, key, [0, h, 0], weight, yaw)

        sample(2 + 6 * span(t, 0, 12) + 6 * ramp(t, 12, 26), 1)
        brace = ramp(t, 23, 45)
        if brace and t < 74:
            key = 1 + 2 * ramp(t, 23, 40) + 4 * span(t, 40, 62)
            hips = stock(103020, size)["waist"]["t"]
            center = kit.lerp3(hips[int(key)], hips[int(key) + 1], key - int(key))
            pose(j, size, f, 103020, key, center, brace, yaw)
        guard = ramp(t, 12, 28) * (1 - ramp(t, 48, 67))
        if guard:
            j["chest"]["r"][f] = kit.blend_rotation(
                j["chest"]["r"][f], euler([-2, -15 + 23 * ramp(t, 25, 45), 0]), guard
            )
        punch_pose(j, size, f, t, yaw)
        flight = ramp(t, 91, 97) * (1 - ramp(t, 109, 118))
        if flight:
            lower = {name: joint for name, joint in j.items() if name.startswith("leg")}
            pose(lower, size, f, 103530, 24 + 8 * span(t, 87, 111), [0, 0, 0], flight)
            roll = ramp(t, 96, 106)
            hips = mul3(kit.yaw(-20 + 24 * roll), euler([67 + 15 * roll, 0, 0]))
            waist = j["waist"]["r"]
            waist[f] = kit.blend_rotation(waist[f], hips, flight)
        if f >= 211:
            key = 97 + 2 * span(f, 212, 220) + 4 * span(f, 220, 226) + 8.6 * span(f, 226, 237)
            sample(key - 0.85 * pulse(f, 241, 4, 5), ramp(f, 211, 222))
        grounding = 1 - ramp(t, 87, 94) + ramp(t, 111, 119)
        if grounding and f <= 202:
            level = min(
                kit.world_point(j, ["leg3" + side, "leg2" + side, "leg1" + side, "waist"], f)[1]
                for side in ("L", "R")
            )
            j["waist"]["t"][f][1] += (1.8 - level) * grounding
        if f < 202:
            j["waist"]["t"][f][1] -= compression * 0.8
        elif 207 <= f <= 220:
            sole = min(
                kit.world_point(j, ["leg3" + side, "leg2" + side, "leg1" + side, "waist"], f, [0, -1, 2])[1]
                for side in "LR"
            )
            j["waist"]["t"][f][1] += max(0, 0.2 - sole - y)
        j["root"]["t"][f] = [x, y, z]
        guard_arm(j, f, t)
        if f >= 234:
            settle(j, f)
        if 152 <= f < keeper.F_FAIL_0:
            watch = ramp(f, 152, 179)
            j["head"]["r"][f] = mul3(j["head"]["r"][f], euler([-9 * watch, 8 * watch, 0]))
        if size:
            fist = kit.world_point(
                j,
                ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"],
                f,
                [-1.2, 0, 0],
            )
            offset = sub3(keeper.right_fist_at(f), fist)
            contact = ramp(t, 23, 36) * (1 - ramp(t, 157, 170)) * (1 - ramp(f, 220, 241))
            offset[1] *= 0.58
            j["root"]["t"][f] = add3(j["root"]["t"][f], scale3(offset, contact))
    push_off(j, size)
    brace_on_fist(j)
    return j


def gauntlet_rotation(f, t):
    _, elevation, bearing, roll = punch_angles(f, t)
    return mul3(kit.yaw(roll), euler([90 - elevation, bearing, 0]))


def mount(f):
    t = f if f < 202 else f - 96
    extend = ramp(t, 29, 40) * (1 - ramp(t, 155, 177))
    reach = 4 + 1.2 * ramp(t, 99, 104) - 0.38 * pulse(t, 107, 3, 3) - 1.2 * ramp(t, 121, 146)
    return add3(keeper.right_fist_at(f), scale3(gauntlet_rotation(f, t)[3:6], reach * extend))


def machine():
    joints = motion.decode((SOURCE / "03.nsbca").read_bytes())["anims"][0]["joints"]
    scales = joints[1]["s"].copy()
    for f in range(keeper.FRAMES):
        joints[1]["t"][f] = mount(f)
        scale_key = round(kit.lerp(33, 58, span(f, 30, 44))) if 30 <= f < 58 else f
        t = f if f < 202 else f - 96
        drive = ramp(t, 98, 104) * (1 - ramp(t, 115, 139))
        if 202 <= f < 220:
            scale_key = t
        joints[1]["s"][f] = scale3(scales[scale_key], 0.36 + 0.35 * drive)
        joints[1]["r"][f] = gauntlet_rotation(f, t)
        for i, spread in enumerate((-31, -1.3, -0.15, 1, 2)):
            base = 2 * i + 2
            tighten = ramp(t, 43 + 2 * i, 49 + 2 * i)
            root = [54, -13, spread] if not i else [74 + 10 * tighten, 0, spread]
            end = [-15, -6, 75] if not i else [88 + 5 * tighten, 0, 0]
            joints[base]["r"][f] = euler(root)
            joints[base + 1]["r"][f] = euler(end)
    return joints


def knuckles(hand, f):
    offset = apply3(scale3([0, 22.0, 3.8], hand["s"][f][0]), hand["r"][f])
    return add3(hand["t"][f], add3(offset, [0, 0, 2.6]))


def forearm_fittings(player, f, cuff, scale):
    elbow = kit.world_point(player, ["arm2R", "arm1R", "chest", "waist", "root"], f)
    shoulder = kit.world_point(player, ["arm1R", "chest", "waist", "root"], f)
    axis = kit.unit(sub3(cuff, elbow))
    hinge = kit.unit(kit.cross(sub3(elbow, shoulder), axis))
    joint = kit.basis(axis, hinge, kit.cross(axis, hinge))
    radius = min(1.0, scale / 0.42)
    return (
        ("brace", elbow, kit.ribbon(elbow, cuff, shoulder), [scale, dist(cuff, elbow), scale]),
        ("elbow", elbow, joint, [radius] * 3),
    )


def broken_plates(joints, f):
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
    for name, origin, rotation, scale in forearm_fittings(move.keeper, f, pos, sc):
        mesh = bracer() if name == "brace" else sleeve(1.8, 1.45)
        piece(name, "wash", mesh, origin, rotation, scale)

    def material(name):
        if name == "steel":
            return stock_texture(name, "effect3d/eff/eff10965001.pac/01.nsbmd", "godhand", "gh3_05")
        return texture(name)

    fx.save(material, clips)


def clips(ranges, speed):
    tracks = []
    for name, start, end in ranges:
        if name == "06_ef":
            name = "04_ef_1"
        if name.endswith("_1"):
            tracks.append((name, start, end - 45 * speed, speed))
        else:
            rate = {"01": 0.75, "02": 0.625, "04": 0.625, "05": 0.75}.get(name[:2], speed)
            tracks.append((name, start, end, rate))
    return author.build_ctb(tracks)


def punch_clips(suffix):
    ranges = []
    for index, (name, start, end) in enumerate(keeper.ALL_CUTS):
        pad = sum(b - a + 1 for _, a, b in keeper.ALL_CUTS[:index]) - start if suffix == "cm" else 0
        ranges.append((keeper._clip_name(name, suffix), start + pad, end + pad))
    return clips(ranges, keeper.SPEED)


class FullMetalPunch(Move):
    hit, release = 104, 109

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
        hit, release = self.hit, self.release
        shatter = keeper.F_FAIL_0 + keeper.k(keeper.FAIL_SHATTER_DT)
        self.ball = tracks[2]["t"]
        for f in range(78, keeper.FRAMES):
            contact = knuckles(hand, f)
            if f < hit:
                distance = (hit - f) * 5.2
                self.ball[f] = add3(knuckles(hand, hit), [0.12 * distance, 0.05 * distance, distance])
            elif f <= release:
                self.ball[f] = contact
            elif f >= keeper.F_FAIL_0:
                contact = knuckles(hand, min(f, shatter - 1))
                self.ball[f] = kit.lerp3(contact, add3(self.ball[f], [-42, -6, 0]), span(f, shatter - 1, 233))
            else:
                dt = min(37, f - release)
                self.ball[f] = add3(
                    knuckles(hand, release),
                    [2.1 * dt, (3.4 - 0.04 * dt) * dt, dt * (14.2 - 0.075 * dt)],
                )
                tracks[2]["r"][f] = euler([42 * dt, 11, -26 * dt])
            squash = pulse(f, hit + 2, 3, 3) - 1.16 * pulse(f, release + 1, 1, 5)
            inflate = 1 + 0.81 * pulse(f, hit + 2, 8, 9)
            if f >= keeper.F_FAIL_0:
                rebound = ramp(f, keeper.F_FAIL_0, shatter)
                squash = 1 - rebound
                inflate = 1.81 - 0.81 * rebound
            tracks[2]["s"][f] = scale3(
                [
                    1 + 0.24 * squash,
                    1 + 0.24 * squash,
                    1 - 0.63 * squash,
                ],
                inflate,
            )
        ball["02.nsbca"] = author.build_nsbca("punch", keeper.FRAMES, tracks)
        ball["01.ctb"] = punch_clips("bl")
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
                    orbit = 0.72 + 0.55 * ramp(f, 33, 61)
                    radius = 48 + 10 * u
                    eye = add3(pivot, [radius * sin(orbit), 4 - 9 * u, radius * cos(orbit)])
                    aim = kit.lerp3(pivot, add3(palm, [0, 6, 1]), 0.22 + 0.34 * u)
                elif i == 2:
                    u = span(f, 60, 78)
                    eye = add3(pivot, [20 + 7 * u, 18 - 10 * u, 47 - 6 * u])
                    aim = kit.lerp3(pivot, knuckles(hand, f), 0.38)
                elif i == 3:
                    track = ramp(f, 90, 101)
                    strike = ramp(f, 100, 104)
                    drive = ramp(f, 88, 96)
                    focus = add3(pivot, [-10 + 16 * drive, 0, 7 - 11 * drive])
                    focus[1] = kit.lerp(9, pivot[1], track)
                    eye = add3(focus, [65 - 5 * track - 6 * strike, 9 - 16 * track, 37 - 4 * track + 9 * strike])
                    target = kit.lerp3(focus, knuckles(hand, f), 0.13 + 0.19 * track + 0.23 * strike)
                    aim = add3(target, [0, 0, 5 * track * (1 - strike)])
                elif i == 4:
                    v = ramp(f, 109, 120)
                    u = ramp(f, 120, 162)
                    eye = add3(pivot, [55 + 39 * v - 63 * u, -5 + 15 * v - 9 * u, 48 + 19 * v - 17 * u])
                    target = kit.lerp3(pivot, knuckles(hand, f), 0.62 - 0.26 * v)
                    aim = add3(target, [0, 3 * v - 5 * u, 18 * pulse(f, 114, 5, 12)])
                    aim = kit.lerp3(aim, add3(pivot, [2, -3, 0]), ramp(f, 140, 168))
                elif i == 6:
                    fall = ramp(f, 218, 237)
                    skid = ramp(f, 236, 263)
                    eye = add3(pivot, [76 - 20 * skid, 3 - 8 * fall, 56 - 22 * fall + 8 * skid])
                    aim = kit.lerp3(pivot, knuckles(hand, f), 0.56 * (1 - ramp(f, 217, 228)))
                    aim = add3(aim, [0, -8 * fall, -7 * pulse(f, 231, 11, 15)])
                else:
                    u = span(f, 168, 200)
                    eye = add3(pivot, [-36 + 10 * u, -7 - 3 * u, 34 - 6 * u])
                    aim = add3(pivot, [1, -5 - 1.7 * ramp(f, 168, 179), 2])
                for beat, power in (
                    (32, 1.1),
                    (91, 1.7),
                    (119, 2.1),
                    (74, 1.6),
                    (104, 3.4),
                    (109, 4.4),
                    (177, 0.9),
                    (220, 3.4),
                    (237, 2.3),
                ):
                    shake, target = kit.shake_dual(f, beat, power, decay=4, length=10)
                    eye, aim = add3(eye, shake), add3(aim, target)
                self.eyes[f] = eye
                index = f + i - (2 if i == 6 else 0)
                lens[1]["t"][index] = eye
                lens[1]["r"][index] = billboard(aim, eye)
                lens[3]["t"][index] = aim
        camera["01.nsbca"] = author.build_nsbca("gauntlet", len(lens[1]["t"]), lens)
        camera["02.ctb"] = punch_clips("cm")
        self.pack("model/pac/cmr", "cmr", 0, camera.items())

    def fittings(self, joints):
        fx = Effect(self, 2, "hydraulics")
        cuffs = [
            fx.part(f"joint{i}", "wash", sleeve(r, 1.28), opaque=True)
            for i, r in enumerate((3.65, 3.16, 3.04, 2.9, 2.52))
        ]
        wrist = fx.part("cuff", "wash", sleeve(8.1, 2.6), opaque=True)
        armour = {
            "brace": fx.part("bracer", "wash", bracer(), opaque=True),
            "elbow": fx.part("elbow", "wash", sleeve(1.8, 1.45), opaque=True),
        }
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
        thrust = [fx.part(f"vent{i}", "sea_jet" if i % 2 else "gold_jet") for i in range(4)]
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
                if f >= 202:
                    start = (210 if f < 235 else 235) + i * 2
                else:
                    start = (90 if f < 118 else 118) + i * (1 if f < 118 else 5)
                if not start <= f < start + 21:
                    continue
                u = span(f, start, start + 21)
                sign = 1 if i % 2 else -1
                floor = self.keeper["root"]["t"][91 if f < 118 else start]
                trail = 5 if f >= 202 else -5
                center = add3(floor, [sign * (3 + 8 * u), 1 + 3 * u, trail * (1 + u)])
                puff.show(
                    f,
                    center,
                    billboard(
                        center,
                        self.eyes.get(f, add3(center, [85, 9, 80])),
                        sign * 53 * u,
                    ),
                    (3 if f >= 202 else 5) + 7 * u,
                    (15 if f >= 202 else 23) * pulse(f, start + 4, 4, 17),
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
                        spray.show(f, anchor, billboard(anchor, self.eyes[f], 55 * i), 9 + 42 * v, 31 * (1 - v * v))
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
            for name, anchor, rotation, scale in forearm_fittings(self.keeper, f, pos, sc):
                armour[name].show(f, anchor, rotation, scale, alpha)
            origin = keeper.right_fist_at(f)
            length = dist(pos, origin)
            if length > 1:
                for i, tr in enumerate(bolts):
                    tr.show(
                        f,
                        origin,
                        kit.ribbon(origin, pos, add3(origin, [50, 50, 0])),
                        [0.42, length, 1],
                        alpha * 0.35,
                    )
            if 87 < f < 124:
                for i, jet in enumerate(thrust):
                    phase = i * tau / 4 + (f - 99) * 0.145
                    tip = world([9 * cos(phase), 6, 8 * sin(phase)])
                    burst = max(0.63 * pulse(f, 96, 8, 8), pulse(f, 104, 6, 5), pulse(f, 111, 3, 13))
                    tail = add3(tip, [8 + 10 * cos(phase), -6 + 8 * sin(phase), -54 * burst])
                    jet.show(
                        f,
                        kit.lerp3(tail, tip, 0.5),
                        kit.ribbon(tail, tip, self.eyes[f]),
                        [2 + 5 * burst, 0.63 * dist(tail, tip), 1],
                        30 * burst,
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
            impact = knuckles(base, f)
            if 144 <= f < 166:
                impact = kit.lerp3(impact, origin, ramp(f, 144, 153))
            eye = self.eyes.get(f, add3(impact, [50, 10, 70]))
            front = billboard(impact, eye)
            sparks.show(f, impact, front, 19 + 21 * flare, 31 * flare)
            flash.show(f, impact, front, 9 + 34 * clash, 31 * flare)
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
                ring.show(f, impact, front, 6 + (59 if 104 <= beat <= 109 else 30) * kit.ease_out(u), 30 * (1 - u))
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
                    ("01.ctb", punch_clips("df_s0")),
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
        parts["02.ctb"] = punch_clips("ef")
        parts["03.nsbca"] = author.build_nsbca("steelHand", keeper.FRAMES, joints)
        self.pack("effect3d/eff", "eff", 1, parts.items())
        self.motion(joints)
        self.fittings(joints)
        fragments(self, joints)
        script = (DATA / "script/act/act00109920.act").read_text().replace("mbv_c474", "mbv_c448")
        script = re.sub(r"^ +set_effect_mode [1-9], [01] &\n", "", script, flags=re.MULTILINE)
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
        script, drains = re.subn(r" +at_frame [0-9]+ [{]\s+op_3077 2 &\s+[}]\n", "", script)
        assert drains == 2
        contact = round((self.hit - keeper.ALL_CUTS[3][1]) / keeper.SPEED)
        sounds = {name: i for i, (name, *_) in enumerate(METAL, 1)}
        for cut, beats in (
            ("00_cm", [(6, "plant"), (38, "ratchet")]),
            ("01_cm", [(3, "steel"), (35, "motor")]),
            ("02_cm", [(8, "lock")]),
            ("03_cm", [(21, "launch"), (50, "clash")]),
            ("04_cm", [(5, "blast"), (23, "land"), (67, "retract")]),
            ("04_cm_1", [(4, "resist"), (33, "rupture"), (55, "fail_break"), (62, "clatter"), (70, "land")]),
        ):
            marker = f'                op_3048 "{cut}" &\n            }}'
            assert marker in script
            events = "".join(
                f"\n            at_frame {frame} {{\n                play_se 2, {sounds[name]} &\n            }}"
                for frame, name in beats
            )
            if cut == "03_cm":
                events += f"\n            at_frame {contact} {{\n                op_3077 2 &\n            }}"
            script = script.replace(marker, marker + events)
        save_script(self.act, apply_visibility(script))
