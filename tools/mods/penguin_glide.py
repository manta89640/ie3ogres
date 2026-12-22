"""Penguin Glide, a 24 TP solo Wind dribble."""

import struct
import sys
from math import cos, pi, sin

import hissatsu_kit as kit
from abbey_road_art import ie3_wave, install_abbey_sew_bank
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import (DATA, IDENTITY, add3, blend_rotation, ease_out, lerp,
                          lerp3, pulse, shake, smooth, span, yaw)
from miniature_heaven import _sample_dribble_run
from nitro import api, author
from nitro.author import euler, mul3

SLOT, ACT, BANK = 499, 109680, "3D_9680"
CUTS = [("00", 0, 24), ("01", 25, 42), ("02", 43, 67), ("03", 68, 94),
        ("04", 95, 115), ("05", 116, 134), ("06", 135, 176)]
FRAMES = CUTS[-1][2]+1
EFFECTS = {1: range(7), 2: range(2, 7), 3: range(7)}
STOMP, FLICK, FLOP, CATCH, SLIP, PASS, POP, TOUCH = 17, 31, 49, 55, 110, 122, 136, 160
SPEED = .625
ICE_HEIGHT = 1.5*.96435546875


def ice_lift(f):
    return ICE_HEIGHT*smooth(span(f, 36, FLOP))*(1-smooth(span(f, 139, 157)))


def track(*keys):
    return author.track(keys, FRAMES)


def runner(f):
    if f < STOMP:
        z = -1.55*(STOMP-f)
    elif f < 34:
        z = 2*span(f, STOMP, 34)
    elif f < FLOP:
        z = 2+23*span(f, 34, FLOP)**1.18
    elif f < POP:
        z = 25+2.45*(f-FLOP)
    else:
        age = f-POP
        z = 25+2.45*(POP-FLOP)+1.55*age+6*ease_out(age/14, 2)
    return [8*smooth(span(f, 86, 118)), ice_lift(f), z]


def opponent(f):
    skid = smooth(span(f, 97, 119))
    return [-1-24*skid, ice_lift(f), runner(PASS)[2]+6*skid+1.4*max(0, 97-f)]


def ball(f, large=False):
    back = 12.35 if large else 6.85
    if f < FLICK:
        step = pi*f/9
        return add3(runner(f), [-1.6, 2.1+abs(sin(step))*(1-smooth(span(f, 12, 18))),
                                5+1.5*sin(step)*(1-smooth(span(f, 11, 17)))-2*pulse(f, 30, 6, 2)])
    if f < CATCH:
        u = span(f, FLICK, CATCH)
        return add3(lerp3(runner(FLICK), runner(CATCH), u),
                    [-1.6*(1-u), lerp(2.1, back, u)+89*u*(1-u), lerp(3, -1.35, u)+5*sin(pi*u)])
    if f < POP:
        return add3(runner(f), [.32*sin(f*.32), back+.5*pulse(f, CATCH+2, 2, 3), -1.35+.22*sin(f*.28)])
    if f < TOUCH:
        u = span(f, POP, TOUCH)
        return add3(runner(f), [1.5*u, lerp(back, 2.1, u)+101*u*(1-u), -1.35+15*smooth(u)])
    u = (f-TOUCH)/9
    return add3(runner(f), [1.5*cos(pi*u), 2.1+1.45*abs(sin(pi*u)), 6+7.6*(1-smooth(u))+sin(pi*u)])


def attacker(joints, height, size):
    low = [2.8, 5.95, 2.7][size]
    hip = track((11, height), (15, height+.3), (STOMP, height-2), (23, height-.4),
                (30, height-1), (35, height-3), (40, height+3), (FLOP, low),
                (52, low+.65), (CATCH, low), (POP, low), (143, height+2),
                (149, height-2), (155, height))
    for f in range(35, FLOP):
        u = span(f, 35, FLOP)
        hip[f] = lerp(height-3, low, u)+30*u*(1-u)
    waist = track((12, 17), (17, 28), (24, 4), (32, -9), (36, 23), (44, 77),
                  (FLOP, 91), (54, 88), (136, 88), (140, 71), (146, 26), (154, 16))
    chest = track((34, 8), (43, -22), (FLOP, -9), (54, -19), (134, -19), (145, 6))
    arms = track((12, -49), (19, -24), (30, -44), (36, -67), (43, 43),
                 (FLOP, 12), (56, -24), (130, -24), (136, 8), (143, 36), (150, -45))
    for f in range(FRAMES):
        pos = runner(f)
        pos[1] = hip[f]
        glide = smooth(span(f, 43, 52))*(1-smooth(span(f, 130, 141)))
        joints["waist"]["t"][f] = pos
        joints["waist"]["r"][f] = euler([waist[f], 0, 2*glide*sin(f*.22)])
        joints["chest"]["r"][f] = euler([chest[f], 0, 0])
        joints["head"]["r"][f] = euler([-waist[f]-chest[f]+9-17*glide+25*pulse(f, 28, 7, 5),
                                        -34*pulse(f, 126, 12, 9), 0])
        for side, sign in (("L", 1), ("R", -1)):
            paddle = arms[f]+glide*12*sin(f*.31)
            joints["arm1"+side]["r"][f] = euler([0, -sign*(9-15*glide), sign*paddle])
            joints["arm2"+side]["r"][f] = euler([0, -sign*19, -sign*6])
            kick = 22+sign*10*sin(f*.42)
            joints["leg1"+side]["r"][f] = euler([5, 0, sign*6])
            joints["leg2"+side]["r"][f] = euler([kick+42*pulse(f, 43, 7, 7), 0, 0])
            joints["leg3"+side]["r"][f] = euler([31, 0, 0])
            lift = pulse(f, 14, 5, 3) if sign == 1 else pulse(f, 33, 5, 6)
            reach = 4*pulse(f, 32, 6, 6) if sign == -1 else 0
            planted = 1-smooth(span(f, 33, 41))+smooth(span(f, 139, 148))
            ankle = min(1.85+lift*(2.4 if size == 2 else 3.5), hip[f]-3.6)
            target = [pos[0]+sign*1.8, ankle, pos[2]+sign+reach]
            if planted:
                kit.place_foot(joints, side, f, target, planted, IDENTITY)


def defender(joints, height):
    fall = track((96, 16), (101, -18), (105, -42), (SLIP, -12), (114, -31), (123, -12))
    hip = track((97, height), (102, height+1), (106, height-.5), (SLIP, 2.9),
                (112, 4.1), (115, 2.9))
    arms = track((94, -40), (100, 21), (106, 70), (SLIP, -18), (113, 8), (120, -62))
    for f in range(FRAMES):
        pos = opponent(f)
        pos[1] = hip[f]
        joints["waist"]["t"][f] = pos
        joints["waist"]["r"][f] = mul3(euler([fall[f], 0, 13*pulse(f, 102, 6, 9)]), yaw(180))
        joints["head"]["r"][f] = euler([11-fall[f]+25*pulse(f, SLIP, 2, 4),
                                        -63*smooth(span(f, 112, 131)), 0])
        for side, sign in (("L", 1), ("R", -1)):
            flail = pulse(f, 104, 9, 11)*sign
            joints["arm1"+side]["r"][f] = euler([0, -sign*(9+flail*45*cos(f)),
                                                  sign*(arms[f]+flail*30*sin(f))])
            joints["arm2"+side]["r"][f] = euler([0, -sign*22, 0])
            slip = smooth(span(f, 96+sign*2, 107))
            pitch = -103-34*pulse(f, 108+sign*2, 5, 8)
            joints["leg1"+side]["r"][f] = euler([lerp(-32, pitch, slip)-fall[f], -sign*14, 0])
            joints["leg2"+side]["r"][f] = euler([lerp(51, 24, slip), 0, 0])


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
                weight = 1-smooth(span(f, 8, 15))+smooth(span(f, 146, 154))
                origin, turn = runner(f), IDENTITY
            else:
                weight = 1-smooth(span(f, 92, 99))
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
            for f in range(1, FRAMES-1):
                if (pose == attacker and (9 <= f <= 42 or 140 <= f <= 154)) or (pose == defender and 93 <= f <= 115):
                    middle = blend_rotation(rotation[f-1], rotation[f+1], .5)
                    rotation[f] = blend_rotation(rotation[f], middle, .5)
        ground_motion(joints, rig)
        offset = len(tracks["root"]["t"])
        ranges.extend((n+suffix, offset+a, offset+b) for n, a, b in CUTS)
        for name, joint in joints.items():
            for channel in ("t", "r"):
                tracks[name][channel].extend(joint[channel])
    animate("model/char/pcm", "pcm", size, ranges, list(tracks.values()))


def camera(f):
    p = runner(f)
    if f < 25:
        u = smooth(span(f, 3, 19))
        eye = add3(p, [11+7*u, 16-12*u, 33-14*u])
        target = add3(p, [0, 15-11*u, 1])
        return eye, add3(target, shake(f, STOMP, 1.8))
    if f < 43:
        u = span(f, 25, 42)
        return add3(p, [-45-19*u, 5+12*u, 19-13*u]), add3(p, [0, 10+6*u, 6])
    if f < 68:
        u = smooth(span(f, 48, 67))
        eye = add3(p, [-56+34*u, 18-8*u, 7+20*u])
        focus = add3(p, [0, 5+10*(1-smooth(span(f, 48, 56))), 3])
        return eye, add3(focus, shake(f, FLOP, 1.3))
    if f < 95:
        u = span(f, 68, 94)
        return add3(p, [6-12*u, 24+35*u, 56-25*u]), add3(p, [0, 2, -4])
    if f < 116:
        p = opponent(f)
        u = smooth(span(f, 100, 111))
        return add3(p, [17, 7+7*u, -41+6*u]), add3(add3(p, [0, 13-5*u, 0]), shake(f, SLIP, 2))
    if f < 135:
        u = span(f, 116, 134)
        return add3(p, [46, 16+2*u, 29-24*u]), add3(p, [-8, 5, 5-12*u])
    u = span(f, 135, 176)
    swing = smooth(span(f, 147, 176))
    eye = add3(p, [64-52*swing, 14-7*u, 19+28*swing])
    return eye, add3(p, [0, 8+4*smooth(u*4)+5*pulse(f, 147, 9, 10), 5])


def pack(folder, prefix, slot, files, act=ACT):
    code = act*100+slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(DATA / folder / name, files)
    kit.add_pack_entries(DATA / folder / "pack.json", [{"code": code, "file": name}])


def clips(suffix, cuts=CUTS):
    return kit.clip_table([(n+suffix, a, b) for n, a, b in cuts], SPEED)


def animate(folder, prefix, slot, ranges, joints, act=ACT):
    data = author.build_nsbca(prefix, len(joints[0]["t"]), joints)
    pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips("", ranges)), ("02.nsbca", data),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")], act)


def motion():
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, lambda f: -6*pulse(f, 102, 7, 12), orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", data),
                                    ("02.ctb", clips("_cm"))])
    for size in range(3):
        players(size)
    for act in (ACT, ACT+1):
        ball_motion(act)


def ball_motion(act):
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    spin = 0
    for f in range(FRAMES):
        spin += 0 if CATCH <= f < POP else -19 if FLICK <= f < CATCH else 33
        joints["waist"]["t"][f] = ball(f, act != ACT)
        joints["waist"]["r"][f] = euler([spin, 0, 0])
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
    "step": ("2600", 7, 1, .22, 97),
    "stamp": ("2680", 5, .89, .39, 119),
    "freeze": ("043", 327, 1.13, 1.52, 103),
    "tap": ("2330", 5, 1.02, .21, 118),
    "dive": ("032", 57, 1.23, .43, 93),
    "flop": ("2680", 9, .91, .31, 110),
    "glide": ("032", 56, 1.04, 1.45, 83),
    "chirp": ("116", 78, 1.4, .38, 81),
    "skid": ("043", 328, 1.07, .55, 114),
    "thud": ("032", 58, .86, .41, 125),
    "spring": ("007", 51, 1.07, .55, 105),
}


def sound():
    folder = DATA / "sound"
    entries = {key: (offset, size) for key, offset, size, _ in struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
    cues = []
    with (folder/"sound.pkb").open("rb") as archive:
        for name, (bank, sample, speed, duration, velocity) in CUES.items():
            pcm = ie3_wave(archive, entries, bank, sample, speed, duration)
            gain = 30000/max(map(abs, pcm))
            cues.append((name, kit.dse_encode_adpcm([round(x*gain) for x in pcm]), velocity))
    install_abbey_sew_bank(folder, BANK, cues)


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
    for i in EFFECTS:
        add(f"load_effect {i}, {i}", f"set_effect_pos {i}, 0.0, 0.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L4", "nameplate_show 1",
        "setup_end &", 'set &L3, sub(op_4005("06_cm"), 12)', "fade_in 1 &")
    events = {10: ["move_sprite 0, 128, 162, 20 &"], SLIP: ["op_3077 1 &"], 113: ["move_sprite 0, -104, 162, 20 &"]}
    for f, cue in [(2, "step"), (10, "step"), (STOMP, "stamp"), (STOMP, "freeze"), (FLICK, "tap"),
                   (36, "dive"), (FLOP, "flop"), (FLOP, "glide"), (CATCH, "tap"), (59, "chirp"),
                   (65, "chirp"), (85, "glide"), (98, "skid"), (SLIP, "thud"), (118, "glide"),
                   (POP, "spring"), (148, "step"), (TOUCH, "tap"), (165, "step")]:
        events.setdefault(f, []).append(f"play_se 2, {list(CUES).index(cue)+1} &")
    for n, first, last in CUTS:
        add("timeline 0 {", "    at_frame 0 {",
            f'        play_player_clip L1, 0, "{n}_at_s0" &', f'        play_player_clip L2, 0, "{n}_df_s0" &',
            f'        play_ball_clip 0, "{n}_bl" &')
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f'        play_effect_clip {slot}, "{n}_ef", 2 &')
        add(f'        op_3048 "{n}_cm" &', "    }")
        for frame, commands in sorted(events.items()):
            if first <= frame <= last:
                add(f"    at_frame {round((frame-first)/SPEED)} {{", *("        "+c for c in commands), "    }")
        if n == "06":
            add("    at_frame L3 {", "        fade_out 1, 10", "    }")
        add("}")
    add("if eq(op_4013(), 1) {", "    play_se 0, 31 &", "}", "else 1 {", "    play_se 0, 32 &", "}",
        "free_player L1, 0", "free_player L2, 0", "free_ball 0", *(f"free_effect {i}" for i in EFFECTS),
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
