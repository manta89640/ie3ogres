"""Penguin Glide, a 24 TP solo Wind dribble."""

import struct
import sys
from math import atan2, degrees, pi, sin

import hissatsu_kit as kit
from abbey_road_art import ie3_wave, install_abbey_sew_bank
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import (DATA, IDENTITY, add3, blend_rotation, ease_out, lerp,
                          lerp3, pulse, shake, smooth, span, yaw)
from kaen_ippitsu_art import _extract_raw_wave
from miniature_heaven import _sample_dribble_run
from nitro import api, author
from nitro.author import euler, mul3

SLOT, ACT, BANK = 499, 109680, "3D_9680"
CUTS = [("00", 0, 24), ("01", 25, 50), ("02", 51, 68), ("03", 69, 85),
        ("04", 86, 118), ("05", 119, 134), ("06", 135, 158)]
FRAMES = CUTS[-1][2]+1
WHISTLE_FRAMES = 18
WHISTLE_CUT = ("07", FRAMES, FRAMES+WHISTLE_FRAMES-1)
EFFECTS = {1: range(7), 2: range(2, 7), 3: range(7)}
STOMP, FLICK, LAUNCH, FLOP, CATCH = 17, 30, 35, 54, 61
SKID, SLIP, PASS = 94, 108, 125
GLIDE_SPEED = 5.15
START_Z = -350
SPEED = {"00": .5625, "01": .5625, "02": .5625, "03": .5625, "04": .5625, "05": .625, "06": .625, "07": .5}
ICE_HEIGHT = 1.5*.96435546875


def ice_lift(f):
    return ICE_HEIGHT*smooth(span(f, LAUNCH, FLOP))


def track(*keys):
    return author.track(keys, FRAMES)


def runner(f):
    if f < STOMP:
        z = -1.55*(STOMP-f)
    elif f < LAUNCH:
        z = 2*span(f, STOMP, LAUNCH)
    else:
        age = f-LAUNCH
        travel = age*age/6 if age < 3 else age-1.5
        descent = max(0, f-FLOP+10)
        boost = descent**2/20 if descent < 10 else descent-5
        z = 2+3.65*travel+(GLIDE_SPEED-3.65)*boost
        _, first, last = CUTS[3]
        z += GLIDE_SPEED*(SPEED["05"]/SPEED["03"]-1)*(last-first)*span(f, first, last)
    return [19*smooth(span(f, 82, 116)), ice_lift(f), START_Z+z]


def opponent(f):
    plant = min(0, f-SKID)
    slip = smooth(span(f, SKID, SLIP+3))
    coast = ease_out(span(f, SLIP, SLIP+14), 2)
    return [-7-7*slip-3*coast, ice_lift(f), runner(PASS)[2]-1.4*plant-6*slip-3*coast]


def ball(f, large=False):
    back = 12.35 if large else 6.85
    toe = 8.69 if large else 8.56
    if f < FLICK:
        step = pi*f/9
        lead = lerp(11.85, toe, smooth(span(f, 4, STOMP)))
        return add3(runner(f), [-1.9, 2.1+abs(sin(step))*(1-smooth(span(f, 12, 18))), lead])
    if f < CATCH:
        u = span(f, FLICK, CATCH)
        return add3(lerp3(runner(FLICK), runner(CATCH), u),
                    [-1.9*(1-u), lerp(2.1, back, u)+100*u*(1-u), lerp(toe, -1.35, u)+2*sin(pi*u)])
    return add3(runner(f), [.32*sin(f*.32), back+.5*pulse(f, CATCH+2, 2, 3), -1.35+.22*sin(f*.28)])


def stroke(f, beats):
    return sum(pulse(f, beat, 6, 5)-.72*pulse(f, beat+6, 5, 8) for beat in beats)


def attacker(joints, height, size):
    low = [2.8, 5.95, 2.7][size]
    hip = track((11, height), (15, height+.3), (STOMP, height-2), (23, height-.4),
                (30, height-1), (LAUNCH, height-3.5), (FLOP, low), (FLOP+3, low+.8), (CATCH, low))
    for f in range(LAUNCH, FLOP):
        u = span(f, LAUNCH, FLOP)
        hip[f] = lerp(height-3.5, low, u)+34*u*(1-u)
    waist = track((12, 17), (STOMP, 28), (24, 4), (31, -9), (LAUNCH, 31), (41, 68),
                  (48, 82), (FLOP, 92), (CATCH, 88))
    chest = kit.pose_track([
        (10, [7, 4, 0]), (STOMP, [14, -15, -6]), (23, [4, -4, 1]), (29, [7, 17, 8]),
        (LAUNCH, [14, -6, 1]), (43, [-12, 4, 0]), (50, [-19, 0, 0]),
        (FLOP, [-9, -3, 0]), (58, [-23, 2, 0]), (CATCH+2, [-16, 0, 0]),
        (72, [-23, 0, -3]), (83, [-16, 0, 5]), (99, [-20, 0, 2]), (115, [-16, 0, 0]),
        (PASS, [-25, 0, 7]), (134, [-15, 0, -3]), (147, [-22, 0, 0]), (158, [-17, 0, 0])
    ], FRAMES)
    gaze = kit.pose_track([
        (11, [8, 0, 0]), (STOMP, [21, 6, -4]), (22, [5, 1, 0]), (28, [34, -9, 6]),
        (33, [-12, 0, -3]), (39, [6, 2, 0]), (47, [-6, 0, 0]), (FLOP+1, [12, 0, 3]),
        (60, [-10, -6, -2]), (68, [-3, 13, 6]), (79, [-15, -19, -6]), (102, [-4, 5, 0]),
        (115, [-6, 0, 0]), (PASS-2, [-11, -38, -7]), (134, [2, 5, 3]), (146, [-9, 0, 0])
    ], FRAMES)
    left, right = (65, 86, 110, 132, 152), (76, 96, 121, 142, 158)
    arms = track((12, -49), (19, -24), (30, -44), (LAUNCH, -72), (43, 53),
                 (48, 47), (FLOP, 16), (CATCH, -24))
    for f in range(FRAMES):
        pos = runner(f)
        pos[1] = hip[f]
        glide = smooth(span(f, FLOP-5, CATCH))
        bank = stroke(f-2, left)-stroke(f-2, right)
        joints["waist"]["t"][f] = pos
        hips = euler([waist[f], 9*pulse(f, 99, 17, 17), 2.5*bank])
        arch, twist, lean = chest[f]
        torso = euler([arch, twist-2*bank, lean-3*bank])
        joints["waist"]["r"][f] = hips
        joints["chest"]["r"][f] = torso
        joints["head"]["r"][f] = mul3(euler(gaze[f]), kit.transpose(mul3(torso, hips)))
        wind = (24.0 + 18.0 * glide) + (14.0 + 8.0 * glide) * sin(f * 0.85) + 9.0 * bank
        if "hair_buck" in joints:
            joints["hair_buck"]["r"][f] = euler([0, 0, max(6.0, wind)])
        for hname, hsign in (("hailL", 1), ("hairR", -1)):
            if hname in joints:
                joints[hname]["r"][f] = euler([0, 0, hsign * (10.0 + 0.48 * wind)])
        for side, sign in (("L", 1), ("R", -1)):
            beats = left if side == "L" else right
            sweep = stroke(f, beats)
            follow = stroke(f-2, beats)
            balance = sign*(pulse(f, 16, 6, 6)-pulse(f, 30, 7, 6))
            stretch = pulse(f, 45+sign, 6, 8)
            paddle = arms[f]+12*balance+11*stretch+45*sweep
            swing = 9+31*stretch-22*glide-24*balance+8*follow
            joints["arm1"+side]["r"][f] = euler([0, -sign*swing, sign*paddle])
            bend = 19-11*pulse(f, 45, 8, 7)+13*pulse(f, FLOP, 3, 5)-10*follow
            joints["arm2"+side]["r"][f] = euler([0, -sign*bend, -sign*(6+9*sweep)])
            joints["arm3"+side]["r"][f] = euler([0, sign*(14*follow-9*balance), sign*9*stretch])
            kick = stroke(f-3, beats)
            joints["leg1"+side]["r"][f] = euler([5+3*kick, 0, sign*(6+3*follow)])
            tuck = 26*pulse(f, 41+sign, 6, 9)+15*pulse(f, FLOP+2, 4, 6)
            joints["leg2"+side]["r"][f] = euler([25+21*kick+tuck, 0, 0])
            joints["leg3"+side]["r"][f] = euler([31-12*stroke(f-5, beats), 0, 0])
            lift = pulse(f, 14, 5, 3) if sign == 1 else pulse(f, 33, 5, 6)
            scoop = pulse(f, FLICK, 4, 4) if sign == -1 and size == 2 else 0
            reach = (4+.8*scoop)*pulse(f, 32, 6, 6) if sign == -1 else 0
            planted = 1-smooth(span(f, LAUNCH+2, LAUNCH+7))
            ankle = min(1.85+lift*(2.4 if size == 2 else 3.5), hip[f]-3.6)
            if planted:
                push = smooth(span(f, LAUNCH, LAUNCH+3))
                heel = ankle+2.6*push+1.5*smooth(span(f, LAUNCH+2, LAUNCH+5))
                target = [pos[0]+sign*1.8+.5*scoop, heel, runner(min(f, LAUNCH))[2]+sign+reach+push]
                kit.place_foot(joints, side, f, target, planted, author.axis(0, 36*push-11*scoop))


def defender(joints, height):
    lean = track((90, 18), (SKID, 25), (99, 6), (105, -42), (SLIP, -34),
                 (111, 4), (116, -17), (124, -7), (131, -14))
    torso = kit.pose_track([
        (89, [5, -10, 2]), (SKID, [9, 12, -6]), (99, [-4, -6, 4]),
        (104, [-9, -17, 7]), (SLIP, [2, -11, -4]), (111, [14, 5, -9]),
        (117, [1, 2, -4]), (123, [6, -15, 3]), (132, [-4, -29, 6])
    ], FRAMES)
    glance = kit.pose_track([
        (89, [5, 4, 0]), (SKID, [12, -8, -4]), (98, [34, -12, 4]),
        (104, [-22, 9, 10]), (SLIP, [-12, 7, 4]), (111, [39, -3, -8]),
        (117, [12, -5, -4]), (122, [7, -29, 4]), (132, [0, -77, -6])
    ], FRAMES)
    hip = track((90, height), (SKID, height-1.6), (99, height-.5), (SLIP, 2.9),
                (110, 3.55), (114, 2.9))
    for f in range(99, SLIP):
        hip[f] = lerp(height-.5, 2.9, span(f, 99, SLIP)**2)
    for f in range(FRAMES):
        pos = opponent(f)
        pos[1] = hip[f]
        joints["waist"]["t"][f] = pos
        hips = euler([lean[f], 0, 10*pulse(f, 102, 7, 9)])
        chest = euler(torso[f])
        joints["waist"]["r"][f] = hips
        joints["chest"]["r"][f] = chest
        joints["head"]["r"][f] = mul3(euler(glance[f]), kit.transpose(mul3(chest, hips)))
    for side, sign in (("L", 1), ("R", -1)):
        leading = side == "R"
        knee = track((90, 43), (SKID, 51), (99, 10 if leading else 68), (105, 14 if leading else 53),
                     (SLIP, 17 if leading else 62), (114, 21 if leading else 47), (123, 24 if leading else 40))
        thigh = track((90, -27), (SKID, -31), (99, -51 if leading else -21),
                      (105, -126 if leading else -87), (SLIP, -118 if leading else -129),
                      (114, -107 if leading else -121), (120, -108 if leading else -118))
        reach = track((90, -48), (SKID, -29), (100, 45 if leading else 14),
                      (104, 66 if leading else 42), (SLIP, 7 if leading else -39),
                      (112, -22 if leading else -64), (119, -52 if leading else -68),
                      (126, -31 if leading else -63), (134, -54 if leading else -65))
        for f in range(FRAMES):
            swing = pulse(f, 100 if leading else 103, 8, 6)
            brace = smooth(span(f, 104, 115 if leading else 110))
            flinch = pulse(f, PASS, 9, 8) if leading else 0
            joints["arm1"+side]["r"][f] = euler([0, sign*(25*brace-30*swing-45*flinch), sign*reach[f]])
            joints["arm2"+side]["r"][f] = euler([0, -sign*(17+22*swing+32*flinch), -sign*12*flinch])
            joints["arm3"+side]["r"][f] = euler([0, sign*23*brace, sign*18*swing])
            spread = lerp(-12, 8 if leading else 15, smooth(span(f, SKID, SLIP)))
            joints["leg1"+side]["r"][f] = euler([thigh[f]-lean[f], sign*spread, 0])
            joints["leg2"+side]["r"][f] = euler([knee[f], 0, 0])
            recoil = pulse(f, 112 if leading else 115, 4, 9)
            joints["leg3"+side]["r"][f] = euler([11*recoil-12*pulse(f, 103, 8, 11), sign*9*brace, 0])
            planted = 1-smooth(span(f, SKID if leading else 98, 100 if leading else 104))
            if planted:
                pos = joints["waist"]["t"][f]
                slide = smooth(span(f, SKID, 101))
                target = [pos[0]+sign*2, 1.85, pos[2]-sign*1.5+slide*(5 if leading else .5)]
                kit.place_foot(joints, side, f, target, planted, IDENTITY)
    for f, rot in enumerate(joints["waist"]["r"]):
        joints["waist"]["r"][f] = mul3(rot, yaw(180))


def contact_vertices(size):
    vertices = set()
    for model in (f"pbb/pbb00{size:02}00", f"pbs/pbs00{size:02}01"):
        body = api.model_json(f"model/char/{model}.nsbmd")
        for mesh in body["meshes"]:
            for idx, binding in enumerate(mesh["bind"]):
                bind = body["bindings"][binding]
                point = mesh["positions"][3*idx:3*idx+3]
                if "node" in bind:
                    vertices.add(((bind["node"], 1, *point),))
                else:
                    mix = []
                    for node, weight in bind["mix"]:
                        inv = body["invBind"][str(node)]
                        local = add3(kit.apply3(point, inv), inv[9:])
                        mix.append((node, weight, *local))
                    vertices.add(tuple(mix))
    return body["parents"], vertices


def lowest_point(rig, joints, f):
    parents, vertices = rig
    positions, rotations = [], []
    for parent, joint in zip(parents, joints):
        pos, rot = joint["t"][f], joint["r"][f]
        if parent >= 0:
            pos = add3(positions[parent], kit.apply3(pos, rotations[parent]))
            rot = mul3(rot, rotations[parent])
        positions.append(pos)
        rotations.append(rot)
    return min(sum(weight*(positions[i][1]+x*rotations[i][1]+y*rotations[i][4]+z*rotations[i][7])
                   for i, weight, x, y, z in vertex) for vertex in vertices)


def ground_motion(joints, rig):
    bones = list(joints.values())
    lifts = [max(0, .24-lowest_point(rig, bones, f)) for f in range(FRAMES)]
    for f, pos in enumerate(joints["waist"]["t"]):
        lift = max(lifts[k]*pulse(f, k, 3, 3) for k in range(max(f-2, 0), min(f+3, FRAMES)))
        joints["waist"]["t"][f] = add3(pos, [0, lift+ice_lift(f), 0])


def append_whistle(tracks, nodes, size, rig):
    source = api.motion_json(f"model/char/pcm/pcm1003900{size}.pac/02.nsbca")["anims"][0]["joints"]
    entry, exit_frame = CUTS[0][2], CUTS[1][1]
    origin = runner(entry)
    start = len(tracks["root"]["t"])
    for node, joint in zip(nodes, source):
        name = node["name"]
        track = tracks[name]
        for f in range(1, WHISTLE_FRAMES+1):
            pos = joint["t"][f] if joint.get("t") else node["t"]
            rot = joint["r"][f] if joint.get("r") else node["r"]
            if name == "waist":
                pos = add3(origin, pos)
            release = smooth(span(f, 13, WHISTLE_FRAMES+1))
            track["t"].append(lerp3(pos, track["t"][exit_frame], release))
            track["r"].append(blend_rotation(rot, track["r"][exit_frame], release) if release else rot)
        if name.startswith("arm"):
            for f in range(STOMP+2, entry+1):
                weight = smooth(span(f, STOMP+1, entry+1))
                track["r"][f] = blend_rotation(track["r"][f], track["r"][start], weight)
    bones = list(tracks.values())
    for f in range(start, start+WHISTLE_FRAMES):
        lift = max(0, .24-lowest_point(rig, bones, f))
        tracks["waist"]["t"][f][1] += lift
    return "07_at_s0", start, start+WHISTLE_FRAMES-1


def players(size):
    rig = contact_vertices(size)
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02d}00.nsbmd")
    run = api.motion_json(f"model/char/pcm/pcm1012800{size}.pac/02.nsbca")["anims"][0]["joints"]
    tracks = {n["name"]: dict(t=[], r=[]) for n in nodes}
    ranges = []
    for pose, suffix in ((attacker, "_at_s0"), (defender, "_df_s0")):
        joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
        height = nodes[2]["t"][1]
        if pose == attacker:
            attacker(joints, height, size)
        else:
            defender(joints, height)
        for f in range(FRAMES):
            if pose == attacker:
                weight = 1-smooth(span(f, 8, 15))
                origin, turn = runner(f), IDENTITY
            else:
                weight = 1-smooth(span(f, 86, SKID))
                origin, turn = opponent(f), yaw(180)
            if weight:
                t, rotations = _sample_dribble_run(run, nodes, f/30, 0)
                waist = joints["waist"]
                waist["t"][f] = lerp3(waist["t"][f], add3(origin, [t[0], t[1]-ice_lift(f), 0]), weight)
                rotations["waist"] = mul3(rotations["waist"], turn)
                for name, r in rotations.items():
                    joints[name]["r"][f] = blend_rotation(joints[name]["r"][f], r, weight)
        for name, joint in joints.items():
            if not name.startswith(("leg", "arm")):
                continue
            rotation = joint["r"]
            spans = [(9, FLOP), (LAUNCH-2, LAUNCH+7)] if pose == attacker else [(86, 115)]
            for start, end in spans:
                for f in range(start, end+1):
                    middle = blend_rotation(rotation[f-1], rotation[f+1], .5)
                    rotation[f] = blend_rotation(rotation[f], middle, .5)
        ground_motion(joints, rig)
        offset = len(tracks["root"]["t"])
        ranges.extend((n+suffix, offset+a, offset+b) for n, a, b in CUTS)
        for name, joint in joints.items():
            for channel in ("t", "r"):
                tracks[name][channel].extend(joint[channel])
    ranges.append(append_whistle(tracks, nodes, size, rig))
    animate("model/char/pcm", "pcm", size, ranges, list(tracks.values()))


def _impact_jolt(f, beat, eye_amp, look_amp, decay=2.0, length=8):
    e_d, l_d = kit.shake_dual(f, beat, eye_amp, look_amp, decay=decay, length=length)
    dt = f - beat
    if 0 <= dt <= 5:
        sgn = 1.0 if int(round(f)) % 2 == 0 else -1.0
        k_j = eye_amp * 0.72 * (2.718281828 ** (-dt / 2.2))
        e_d = add3(e_d, [sgn * k_j, -sgn * k_j * 0.65, 0.0])
        l_d = add3(l_d, [-sgn * k_j * 0.55, sgn * k_j * 0.45, 0.0])
    return e_d, l_d


def camera(f):
    p = runner(f)
    if f < 25:
        u = smooth(span(f, 3, 19))
        eye = add3(p, [13+9*u, 16-12*u, 38-15*u])
        target = add3(p, [0, 14-10*u, 4])
        e_d, l_d = _impact_jolt(f, STOMP, 2.4, 1.8)
        return add3(eye, e_d), add3(target, l_d)
    if f < 51:
        launch = smooth(span(f, FLICK, 41))
        fall = smooth(span(f, 44, 50))
        eye = add3(p, [-44-18*launch, 6+8*launch-3*fall+8*pulse(f, 45, 9, 11), 19-9*launch])
        focus = add3(p, [0, 10+7*launch-5*fall, 4+7*launch-3*fall])
        return eye, focus
    if f < 69:
        u = smooth(span(f, 51, 68))
        eye = add3(p, [38-20*u, 10-3*u, 28+14*u])
        focus = add3(p, [0, 5-2*u, 4-4*u])
        e_d, l_d = _impact_jolt(f, FLOP, 3.2, 2.2)
        return add3(eye, e_d), add3(focus, l_d)
    if f < 86:
        u = smooth(span(f, 69, 85))
        return add3(p, [-18-16*u, 17+34*u, 52-24*u]), add3(p, [0, 2, -4])
    if f < 119:
        p = opponent(f)
        fall = smooth(span(f, 99, SLIP+2))
        eye = add3(p, [-27+7*fall, 6+5*fall, -41+4*fall])
        target = add3(p, [0, 12-4*fall, -2])
        e_d, l_d = _impact_jolt(f, SLIP, 3.4, 2.4)
        return add3(eye, e_d), add3(target, l_d)
    if f < 135:
        u = span(f, 119, 134)
        pivot = lerp3(runner(PASS), p, .52)
        eye = add3(pivot, [54, 16+6*u, 24-39*u])
        target = add3(pivot, [-11, 5, -6+10*u])
        e_d, l_d = _impact_jolt(f, PASS, 2.8, 1.9)
        return add3(eye, e_d), add3(target, l_d)
    u = span(f, 135, FRAMES-1)
    eye = add3(runner(135), [9*(1-u), 23-12*u, -78+18*ease_out(u, 2)])
    return eye, add3(p, [0, 3, -9])


def pack(folder, prefix, slot, files, act=ACT):
    code = act*100+slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(DATA / folder / name, files)
    kit.add_pack_entries(DATA / folder / "pack.json", [{"code": code, "file": name}])


def clips(suffix, cuts=CUTS):
    return author.build_ctb([(n+suffix, a, b, SPEED[n[:2]]) for n, a, b in cuts])


def animate(folder, prefix, slot, ranges, joints, act=ACT):
    data = author.build_nsbca(prefix, len(joints[0]["t"]), joints)
    pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips("", ranges)), ("02.nsbca", data),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")], act)


def motion():
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    stock = api.motion_json("model/pac/cmr/cmr10039000.pac/01.nsbca")["anims"][0]["joints"]
    cuts = CUTS+[WHISTLE_CUT]

    def shot(f):
        if f < FRAMES:
            return camera(f)
        origin = runner(CUTS[0][2])
        return tuple(add3(origin, stock[i]["t"][f-FRAMES+1]) for i in (1, 3))

    def roll(f):
        if f < FRAMES:
            if f < 25:
                return lerp(-5.0, -9.5, span(f, 0, 24))
            if f < 51:
                return lerp(7.5, -12.5, smooth(span(f, 25, 50)))
            if f < 69:
                return 4.5 + 11.5 * pulse(f, FLOP + 2, 5, 10)
            if f < 86:
                return lerp(-12.5, -6.5, span(f, 69, 85))
            if f < 119:
                return 4.5 * smooth(span(f, 86, 106)) + 12.0 * pulse(f, SLIP, 7, 10)
            if f < 135:
                return lerp(-14.5, -7.5, span(f, 119, 134))
            return lerp(9.0, 3.5, span(f, 135, FRAMES - 1))
        x, y, _ = stock[2]["t"][f-FRAMES+1]
        return degrees(atan2(x, y))

    data = kit.camera_nsbca(kit.node_list(rig), cuts, shot, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", data),
                                    ("02.ctb", clips("_cm", cuts))])
    for size in range(3):
        players(size)
    for act in (ACT, ACT+1):
        ball_motion(act)


def ball_motion(act):
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    joints["waist"]["s"] = [[1.0, 1.0, 1.0]] * FRAMES
    spin = 0
    for f in range(FRAMES):
        spin += 24 if f >= CATCH else -22 if FLICK <= f < CATCH else 33
        joints["waist"]["t"][f] = ball(f, act != ACT)
        joints["waist"]["r"][f] = euler([spin, 0, 0])
        t = f / 30.0
        sc = kit.ball_impact_scale(t, FLICK / 30.0, squash=1.46, stretch=1.34, hold=0.12, launch_dur=0.20, axis="y")
        if sc == [1.0, 1.0, 1.0]:
            sc = kit.ball_impact_scale(t, CATCH / 30.0, squash=1.36, stretch=1.22, hold=0.10, launch_dur=0.16, axis="y")
        if sc == [1.0, 1.0, 1.0]:
            sc = kit.ball_impact_scale(t, PASS / 30.0, squash=1.32, stretch=1.24, hold=0.10, launch_dur=0.16, axis="z")
        joints["waist"]["s"][f] = sc
    animate("model/pac/bal_pac", "bal", 1, [(n+"_bl", a, b) for n, a, b in CUTS], list(joints.values()), act)


def lettering():
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    banner = banners / f"mbv_c{SLOT}.png"
    plate = plates / f"mbd_c{SLOT:08d}.png"
    parts = [(295, (78, 159), (41, 78)), (115, (71, 124), (37, 62)), (356, (81, 98), (47, 56))]
    letters = [kit.cut_glyph(banners/f"mbv_c{i}.png", kit.BANNER_INK, *x) for i, x, _ in parts]
    menu = [kit.cut_glyph(plates/f"mbd_c{i:08d}.png", kit.PLATE_INK, *y) for i, _, y in parts]
    kit.banner_png(banner, banners/"mbv_c295.png", letters, [3, 2])
    banner.with_suffix(".json").write_bytes((banners/"mbv_c295.json").read_bytes())
    kit.add_pack_entries(banners/"pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    kit.plate_png(plate, plates/"mbd_c00000295.png", menu, [2, 1])
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        previous = "    'mbd_c00000496.png',\n"
        assert previous in text
        path.write_text(text.replace(previous, previous + f"    '{plate.name}',\n"))


CUES = {
    "step": ("2600", 7, 1, .22, 80),
    "stamp": ("2680", 5, 1.04, .19, 79),
    "freeze": ("043", 327, 1.18, .54, 95),
    "tap": ("2330", 5, 1.12, .18, 112),
    "spring": ("007", 51, 1.03, .51, 98),
    "flop": ("2680", 9, .85, .25, 96),
    "glide": ("1360", 13, .82, 1.09, 69),
    "catch": ("4270", 11, .8, .19, 82),
    "chirp": ("116", 78, 1.18, .123, 90),
    "reply": ("116", 78, 1.47, .10, 76),
    "skid": ("043", 326, 1.42, .48, 102),
    "thud": ("032", 58, .92, .27, 94),
    "pass": ("111", 200, 1.28, 1.1, 99),
    "away": ("064", 291, .72, 1.2, 72),
}
WHISTLE_CUES = [("rush", 77, 119), ("whistle", 78, 90)]


def sound():
    folder = DATA / "sound"
    index = {key: (offset, size, flags) for key, offset, size, flags in struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
    entries = {key: entry[:2] for key, entry in index.items()}
    cues = []
    rates = {}
    with (folder/"sound.pkb").open("rb") as archive:
        for name, (bank, sample, speed, duration, velocity) in CUES.items():
            pcm = ie3_wave(archive, entries, bank, sample, speed, duration)
            if name in ("glide", "pass", "away"):
                release = {"glide": .62, "pass": .33, "away": .24}[name]
                pcm = [x*(1-smooth(span(i, release*len(pcm), len(pcm)))) for i, x in enumerate(pcm)]
            gain = 30000/max(map(abs, pcm))
            cues.append((name, kit.dse_encode_adpcm([round(x*gain) for x in pcm]), velocity))
        for name, sample, velocity in WHISTLE_CUES:
            header, adpcm, _ = _extract_raw_wave(archive, index, "3D_116", sample)
            rates[name] = struct.unpack_from("<I", header, 32)[0]
            cues.append((name, adpcm, velocity))
    install_abbey_sew_bank(folder, BANK, cues, sample_rates=rates)


def script(ball_act=ACT):
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    "+c for c in commands)

    add("set &L1, op_4011(1, 0)", "set &L2, op_4011(2, 0)", "set &L4, op_4012(1)",
        "fade_out 1", f"op_304a {ACT}", "op_3047", f'load_se_bank 2, "{BANK}"',
        "if eq(op_4003(L1), 2) {", "    op_3074 5", "}")
    for i in (1, 2):
        add(f"create_player L{i}, 0, 1", f"load_player_motion L{i}, 0", f"set_player_pos L{i}, 0, 0.0, 0.0, 0.0")
    add("wait_chars_loaded &")
    if ball_act != ACT:
        add(f"op_304a {ball_act}")
    add("load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0")
    if ball_act != ACT:
        add(f"op_304a {ACT}")
    add("load_effect 0, 0, 4", "set_effect_mode 0, 0",
        "set_effect_pos 0, 128.0, 96.0, -150.0", "set_effect_scale 0, 8.0")
    for i in EFFECTS:
        add(f"load_effect {i}, {i}", f"set_effect_pos {i}, 0.0, 0.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L4", "nameplate_show 1",
        "setup_end &", 'set &L3, sub(op_4005("06_cm"), 12)', "fade_in 1 &")
    events = {10: ["move_sprite 0, 128, 162, 20 &"], SLIP: ["op_3077 1 &"], 113: ["move_sprite 0, -104, 162, 20 &"]}
    for f, cue in [(2, "step"), (10, "step"), (STOMP, "stamp"), (STOMP+1, "freeze"), (FLICK, "tap"),
                   (LAUNCH+2, "spring"), (FLOP, "flop"), (FLOP+1, "glide"), (CATCH, "catch"),
                   (65, "chirp"), (76, "reply"), (89, "step"), (SKID, "skid"), (SLIP, "thud"),
                   (PASS-7, "pass"), (135, "away")]:
        events.setdefault(f, []).append(f"play_se 2, {list(CUES).index(cue)+1} &")
    for n, first, last in CUTS:
        if n == "01":
            add("timeline 0 {", "    at_frame 0 {",
                '        play_player_clip L1, 0, "07_at_s0" &', '        op_3048 "07_cm" &',
                f"        play_se 2, {len(CUES)+1} &", "    }",
                "    at_frame 16 {", f"        play_se 2, {len(CUES)+2} &", "    }", "}")
        add("timeline 0 {", "    at_frame 0 {",
            f'        play_player_clip L1, 0, "{n}_at_s0" &', f'        play_player_clip L2, 0, "{n}_df_s0" &',
            f'        play_ball_clip 0, "{n}_bl" &')
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f'        play_effect_clip {slot}, "{n}_ef", 2 &')
        if n == "02":
            add("        set_effect_mode 0, 4 &", '        play_effect_clip 0, "00", 1 &')
        elif n == "06":
            add("        set_effect_mode 0, 0 &")
        add(f'        op_3048 "{n}_cm" &', "    }")
        for frame, commands in sorted(events.items()):
            if first <= frame <= last:
                add(f"    at_frame {round((frame-first)/SPEED[n])} {{", *("        "+c for c in commands), "    }")
        if n == "06":
            add("    at_frame L3 {", "        fade_out 1, 10", "    }")
        add("}")
    add("if eq(op_4013(), 1) {", "    play_se 0, 31 &", "}", "else 1 {", "    play_se 0, 32 &", "}",
        "free_player L1, 0", "free_player L2, 0", "free_ball 0", "free_effect 0", *(f"free_effect {i}" for i in EFFECTS),
        "free_sprite 0", "nameplate_destroy", "switch op_401a() {", "    case 2, 1, 2, 8", "    op_304d L1, L2",
        "    break 2", "}", "op_304c")
    return "\n".join(lines)+"\n}\n"


def main():
    import penguin_glide_art

    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    motion()
    penguin_glide_art.build(sys.modules[__name__])
    lettering()
    sound()
    store = Store()
    for act in (ACT, ACT+1):
        (store.save if act in store.codes() else store.create)(act, script(act))
    commands[SLOT] = dict(commands[325], id=SLOT, name="ペンギングライド", actCode=ACT, tpCost=24, power=18,
                          description="[風/かぜ]　ＴＰ２４　[１人/ひとり]\nオフェンス[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
