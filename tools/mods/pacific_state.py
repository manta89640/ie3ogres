"""Build パシフィックステイト. Pass the Pacific State 12" preview as --audio to recut the samples."""

import argparse
import struct
import subprocess
import sys
from array import array
from math import asin, degrees, pi, sin, tau

import hissatsu_kit as kit
import pacific_state_art as art
from abbey_road_art import ie3_wave
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, add3, lerp3, pulse, smooth, span, sub3
from kaen_ippitsu_art import _extract_raw_wave
from nitro import author
from nitro.author import euler
from twin_raion_art import install_bank

SLOT, ACT, BANK = 503, 109660, "3D_9660"
NAME = "パシフィックステイト"
CUTS = [("00", 0, 31), ("01", 32, 60), ("02", 61, 87), ("03", 88, 107),
        ("04", 108, 129), ("05", 130, 151), ("06", 152, 174)]
FRAMES = CUTS[-1][2]+1
EFFECTS = {1: range(1, 7), 2: range(7), 3: range(3, 7)}
FLICK, POP, LIFT, HIT, RELEASE, SKIP = 29, 58, 83, 116, 119, 145
CONTACT = [2, 48, 23]
BOOT = ["leg3R", "leg2R", "leg1R", "waist", "root"]
HEEL = [0, -.95, -.7]
INSTEP = [0, -.25, 2.45]
SCOOP = [2.7, 4.5, 5.7]
JUGGLE = [-2.7, 6.4, 6.3]


def ramp(f, start, end):
    return smooth(span(f, start, end))


def beat(f):
    return max(pulse(f, round(i*14.5), 2, 10) for i in range(13))


def ball(f):
    if f <= FLICK:
        return [-3+6.6*ramp(f, 5, 16)-.9*ramp(f, 17, 26), 2+2.5*ramp(f, 24, 29),
                4.4+1.5*ramp(f, 5, 16)-2.8*ramp(f, 17, 23)+2.6*ramp(f, 24, 29)]
    if f <= POP:
        u = span(f, FLICK, POP)
        return add3(lerp3(SCOOP, JUGGLE, u), [6*sin(2*pi*u), 51*u*(1-u), 11*sin(pi*u)+4*pulse(f, 54, 8, 4)])
    if f <= HIT:
        u = span(f, POP, HIT)
        return add3(lerp3(JUGGLE, CONTACT, u), [-9*sin(2*pi*u), 106*u*(1-u), 2*sin(pi*u)])
    t = max(0, f-RELEASE)
    down = span(f, RELEASE, SKIP)
    up = span(f, SKIP, FRAMES-1)
    return add3(CONTACT, [19*sin(.113*t)*sin(pi*t/55), -46*down**1.55+46*up*(1-.72*up), 7.8*t])


def deck(f):
    u = span(f, 62, LIFT)
    bank = 15*sin(2*pi*u)
    return [-5*sin(pi*u), 7*u*u, 10*u*u], euler([-19*u*u, -65*u, bank])


def player(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}

    def keys(*poses):
        return kit.pose_track([(f, list(v)) for f, *v in poses], FRAMES)

    def pose(name, *poses):
        joints[name]["r"] = [euler(v) for v in keys(*poses)]

    pose("waist", (0, 19, -16, -5), (9, 13, 21, 9), (16, 26, 32, 3), (24, 30, 4, -8),
         (33, -12, -24, 8), (44, 10, -14, 3), (53, 8, -30, 7), (61, -19, 22, -15),
         (68, 9, 23, 4), (77, 33, -22, 12), (84, 6, -18, 8), (94, 29, 16, -23),
         (102, 63, 18, -12), (110, 87, -5, 3), (HIT, 139, 0, 0),
         (122, 197, 13, 9), (129, 269, 19, 18))
    pose("chest", (0, 14, 33, 5), (14, 5, -30, 6), (24, 11, -14, -9), (32, -8, 38, 8),
         (44, 4, 17, -4), (55, 9, 27, 2), (61, -11, -28, 5), (73, 9, 27, -8), (81, 22, 48, 11),
         (93, -14, -15, -14), (103, -23, -18, -9), (112, -20, 9, -7), (118, -9, -15, 4), (129, 30, -9, 14))
    pose("head", (0, -5, -17, 0), (18, -6, 20, 6), (29, 22, -7, 3), (40, -4, 20, -10),
         (50, 8, -33, 11), (58, 28, -19, 8), (66, -13, -37, -9), (78, -58, 14, -11),
         (88, -33, 13, -4), (103, -39, -11, 6), (113, -38, -14, 5), (121, 19, -10, 4), (129, 22, -8, -8))
    pose("arm1R", (0, 0, -42, 27), (15, 0, 48, 35), (26, 0, 17, 59), (36, 0, -34, 19),
         (44, 0, -22, 28), (51, 0, 28, 4), (58, 0, -51, 13), (69, 0, 25, 29), (78, 0, -49, 38),
         (87, 0, 51, -24), (99, 0, 18, -63), (111, 0, -27, -17), (119, 0, -33, 32), (129, 0, 15, 43))
    pose("arm2R", (0, 0, 39, 0), (23, 0, 68, 0), (31, 0, 27, -38), (39, 0, 4, -122),
         (46, 0, 1, -125), (57, 0, 17, -6), (71, 0, 43, 6), (79, 0, 77, 0), (91, 0, 33, -8),
         (108, 0, 66, -8), (119, 0, 23, 0), (129, 0, 75, 0))
    pose("arm1L", (0, 0, -31, -29), (15, 0, 17, -4), (27, 0, 46, -19), (37, 0, -35, 28),
         (45, 0, -52, 4), (53, 0, -8, -34), (60, 0, -42, 23), (70, 0, 28, -4), (77, 0, -49, -38),
         (86, 0, 24, -13), (97, 0, -41, 44), (108, 0, 23, 29), (119, 0, 38, -25), (129, 0, -31, -35))
    pose("arm2L", (0, 0, -57, 0), (17, 0, -17, 0), (26, 0, -37, 8), (41, 0, -12, 7),
         (54, 0, -46, 31), (66, 0, -17, -8), (80, 0, -71, 7), (91, 0, -40, 0),
         (106, 0, -18, 8), (119, 0, -59, 12), (129, 0, -90, 10))
    pose("arm3L", (0, 0, 0, 0), (40, 25, 0, 16), (54, -13, 0, -18), (78, 32, 13, -10), (104, -30, -12, 21), (128, 0, 0, 0))
    pose("arm3R", (0, 0, 0, 0), (39, -13, 35, -22), (60, -23, -12, 18), (83, 34, 15, 27), (122, 0, 0, 0))
    for side, sign in (("L", 1), ("R", -1)):
        pose("leg1"+side, (80, -27, 0, 5*sign), (91, -28-52*sign, 0, 19*sign),
             (99, 4-36*sign, 0, 22*sign), (107, 12-16*sign, 0, 14*sign),
             (112, 15, 0, 4*sign), (HIT, 19, 0, 0), (122, 24, 0, 13*sign), (129, -54, 0, 22*sign))
        pose("leg2"+side, (80, 41, 0, 0), (92, 63+36*sign, 0, 0), (102, 45+19*sign, 0, 0),
             (110, 22, 0, 0), (HIT, 71, 0, 0), (121, 93, 0, 0), (129, 88, 0, 0))
        pose("leg3"+side, (80, 0, 0, 0), (94, 41, 0, 0), (109, 27, 0, 0),
             (HIT, 18, 0, 0), (123, 48, 0, 0), (129, 17, 0, 0))
        thigh = joints["leg1"+side]
        # Close the heels symmetrically around the ball on all three rigs.
        leg = ["leg3"+side, "leg2"+side, "leg1"+side]
        reach = thigh["t"][HIT][1]-kit.world_point(joints, leg, HIT, HEEL)[1]
        squeeze = degrees(asin((sign*1.06-thigh["t"][HIT][0])/reach))
        for f in range(111, 122):
            thigh["r"][f] = author.mul3(thigh["r"][f], author.axis(2, squeeze*pulse(f, HIT, 5, 6)))
    weight = keys((0, 1, -2, .5), (10, 1.3, -1.7, 1), (17, -1.2, -2.4, 1.3), (24, -1, -3, .8),
                  (31, -.4, -1.4, 1), (44, .4, -.9, .3), (53, 1.1, -2.9, .7), (61, 1, -1.5, 1.1),
                  (70, -.1, -2, 0), (78, 0, -3.1, .2), (83, 0, -.7, 0))
    feet = {
        "R": keys((0, -3, 5.45, 3.2), (6, -3, 5.45, 3.2), (11, .4, 5.5, 4.1),
                  (14, -.8, 6.1, 2.6), (18, -2.1, 1.55, .2), (48, -2.1, 1.55, .2),
                  (54, -3, 1.55, -1.9), (58, -2.7, 4.75, 2.97), (62, -3.6, 7.5, 5.8),
                  (68, -3, 1.55, .2), (82, -3, 1.55, .2)),
        "L": keys((0, 2.4, 1.55, .5), (11, 2.4, 1.55, .5), (15, 3.9, 6.4, 4.3),
                  (17, 3.6, 5.45, 4.7), (21, 2.8, 5.45, 2.1), (23, 2.8, 4.55, -1.74), (25, 2.7, 1.55, -1.15),
                  (29, 2.7, 2.85, 2.37), (33, 3.5, 7.9, 5.5), (39, 2.3, 1.55, .6),
                  (70, 2.3, 1.55, .6), (76, 3, 1.55, .4), (82, 3, 1.55, .4))}
    root = joints["root"]
    hip = joints["waist"]["t"][0]
    for f in range(LIFT+1):
        base, rot = deck(f)
        root["t"][f] = add3(base, kit.apply3(weight[f], rot))
        root["r"][f] = rot
        for side in "LR":
            kit.place_foot(joints, side, f, sub3(feet[side][f], weight[f]))
    origin = kit.world_point(joints, ["waist", "root"], LIFT)
    for f in range(LIFT+1, FRAMES):
        t = f-LIFT
        drift = 1-ramp(t, 0, 19)
        center = [-3*sin(t*pi/32)+origin[0]*drift,
                  18+1.58*t-.024*t*t+(origin[1]-18)*drift, 10+.38*t+(origin[2]-10)*drift]
        root["r"][f] = euler([-19*(1-ramp(f, 83, 97)), -65+65*ramp(f, 83, 108), 0])
        root["t"][f] = sub3(center, kit.apply3(hip, root["r"][f]))
        for side in "LR":
            for bone in ("leg1", "leg2", "leg3"):
                rotation = joints[bone+side]["r"]
                rotation[f] = kit.blend_rotation(rotation[LIFT], rotation[f], ramp(t, 0, 5))
    target = add3(CONTACT, [-1.06, -.3, -1.72])
    offset = sub3(target, kit.world_point(joints, BOOT, HIT, HEEL))
    for f in range(94, 130):
        root["t"][f] = add3(root["t"][f], kit.scale3(offset, ramp(f, 94, HIT)))
    for joint in joints.values():
        for channel in ("t", "r"):
            track = joint[channel]
            for f in range(129, HIT, -1):
                track[f] = track[max(HIT, f-(RELEASE-HIT))]
    return joints


def camera(f):
    pos = ball(f)
    if f < 32:
        u = ramp(f, 2, 30)
        eye = [-13+24*u, 5+7*u, 22-4*u]
        focus = lerp3([0, 4, 4], pos, .58)
        return eye, add3(focus, kit.shake(f, 17, .55))
    if f < 61:
        u = span(f, 32, 60)
        eye = [-17-25*u, 8+7*sin(pi*u), 43-17*u-19*ramp(f, 49, 58)]
        return eye, lerp3([-7, 14, 0], pos, .43)
    if f < 88:
        base, _ = deck(f)
        eye = add3(base, [-43-4*span(f, 61, 87), 10+12*ramp(f, 64, 87), 32+44*ramp(f, 61, 79)])
        return eye, lerp3(add3(base, [-13, 9, 0]), pos, .46)
    if f < 108:
        u = span(f, 88, 107)
        eye = [-44-9*u, 18+20*u, 49-13*u]
        return eye, lerp3([0, 24+17*u, 14], pos, .46)
    if f < 130:
        u = ramp(f, 108, HIT)
        follow = max(0, f-RELEASE)*7.8
        eye = [-49+14*u, 37+7*u, 14+32*u+follow]
        target = lerp3([0, 39, 21], pos, .32+.68*ramp(f, RELEASE, 124))
        return eye, add3(target, kit.shake(f, HIT, 1.8))
    if f < 152:
        u = span(f, 130, 151)
        return add3(pos, [-37+17*u, 11-10*u, 12+19*u]), add3(pos, [0, -1, -4])
    u = span(f, 152, FRAMES-1)
    return add3(pos, [-13*(1-u)**2, 3*sin(tau*u), 26-14*u**3]), add3(pos, [0, 0, -1])


def roll(f):
    return (5*pulse(f, 17, 13, 10)-7*pulse(f, 58, 11, 8)+12*pulse(f, 80, 17, 12)
            -19*pulse(f, 102, 14, 9)+8*pulse(f, HIT, 8, 7)-13*pulse(f, 143, 13, 11)+11*pulse(f, 163, 9, 10))


def pack(folder, prefix, slot, files):
    code = ACT*100+slot
    path = DATA/folder/f"{prefix}{code}.pac"
    kit.write_pac(path, files)
    kit.add_pack_entries(path.parent/"pack.json", [dict(code=code, file=path.name)])


def clips(suffix, cuts=CUTS):
    return kit.clip_table([(n+suffix, a, b) for n, a, b in cuts], .5)


def motion():
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", data),
                                    ("02.ctb", clips("_cm"))])

    def animate(folder, prefix, slot, suffix, joints):
        data = author.build_nsbca(prefix, FRAMES, list(joints.values()))
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    for size in range(3):
        animate("model/char/pcm", "pcm", size, "_at_s0", player(size))
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    joints["waist"]["s"] = []
    for f in range(FRAMES):
        squash = pulse(f, HIT, 1, 5)
        bounce = .13*max(pulse(f, tick, 1, 3) for tick in (17, FLICK, POP, SKIP))
        joints["waist"]["t"][f] = ball(f)
        joints["waist"]["r"][f] = euler([29*ball(f)[2]-24*max(0, min(POP, f)-FLICK), 9*f,
                                         -28*ball(f)[0]+22*max(0, f-POP)])
        joints["waist"]["s"].append([1+.2*squash+bounce, 1+.2*squash-bounce, 1-.28*squash])
    animate("model/pac/bal_pac", "bal", 1, "_bl", joints)


def lettering():
    banners = DATA/"pic3d/script/mbv_c"
    plates = DATA/"pic2d/cmd/mbd_c"
    banner = banners/f"mbv_c{SLOT}.png"
    plate = plates/f"mbd_c{SLOT:08d}.png"
    pieces = [(157, 3, 23, 8, 18), (163, 71, 91, 37, 46), (344, 61, 96, 33, 47),
              (214, 70, 119, 31, 50), (379, 19, 55, 17, 32), (156, 69, 101, 39, 51)]
    letters = [kit.cut_glyph(banners/f"mbv_c{i}.png", kit.BANNER_INK, a, b) for i, a, b, _, _ in pieces]
    menu = [kit.cut_glyph(plates/f"mbd_c{i:08d}.png", kit.PLATE_INK, a, b) for i, _, _, a, b in pieces]
    kit.banner_png(banner, banners/"mbv_c207.png", letters, [1, 1, 1, 3, 1], cell=192)
    banner.with_suffix(".json").write_text((banners/"mbv_c207.json").read_text().replace('"w": 160', '"w": 192'))
    kit.add_pack_entries(banners/"pack.json", [dict(name=f"mbv_c{SLOT}.pac_", file=banner.name)])
    kit.plate_png(plate, plates/"mbd_c00000207.png", menu, [1, 1, 1, 2, 1])
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        previous = next(line for line in reversed(text.splitlines()) if "mbd_c0" in line)
        path.write_text(text.replace(previous, previous+f"\n    '{plate.name}',"))


CUES = [(0, "call"), (FLICK, "flick"), (POP, "break"), (LIFT, "swell"), (HIT+1, "strike"),
        (HIT, "flight"), (SKIP, "spray"), (16, "scratch"), (POP, "tap")]
SLICES = {"call": 3.799, "break": 9.59, "flight": 22.14}


def sound(source):
    rate = 22050
    folder = DATA/"sound"
    index = {key: (pos, size, flags) for key, pos, size, flags in
             struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
    entries = {key: entry[:2] for key, entry in index.items()}
    if source:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", source, "-ac", "1", "-ar", str(rate),
                                       "-f", "s16le", "-"])
        recording = array("h", raw)
    effects = {"flick": ("2330", 5, 1.18, .22, 84), "swell": ("0450", 0, .89, .71, 70),
               "strike": ("4050", 1, 1.04, .38, 89), "spray": ("0450", 1, 1.16, .69, 74),
               "tap": ("2680", 5, 1.35, .17, 84)}
    cues = []
    with (folder/"sound.pkb").open("rb") as archive:
        for i, (_, name) in enumerate(CUES):
            if name in SLICES:
                if not source:
                    _, data, _ = _extract_raw_wave(archive, index, BANK, i)
                    cues.append((name, data, rate, 113))
                    continue
                start = round(SLICES[name]*rate)
                length = round(1.94*rate)
                if start+length > len(recording):
                    raise ValueError("Expected the 30 second preview of track 1577869095")
                tail = round(rate*(.25 if name == "flight" else .04))
                pcm = [v*min(1, i/100, (length-1-i)/tail) for i, v in enumerate(recording[start:start+length])]
                velocity = 113
            elif name == "scratch":
                phrase = kit.dse_decode_adpcm(cues[0][1])
                length = round(.21*rate)
                pcm = [phrase[round(length*(1-j/length)**2)]*sin(pi*j/length) for j in range(length)]
                velocity = 95
            else:
                bank, sample, speed, duration, velocity = effects[name]
                pcm = ie3_wave(archive, entries, bank, sample, speed, duration)
            gain = 30200/max(map(abs, pcm))
            cues.append((name, kit.dse_encode_adpcm([round(v*gain) for v in pcm]), rate, velocity))
    install_bank(folder, BANK, cues, tune_to_rate=True)


def script():
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    "+c for c in commands)

    add("set &L1, op_4009()", "set &L4, op_400b()", "fade_out 1", f"op_304a {ACT}", "op_3047",
        f'load_se_bank 2, "{BANK}"', "if eq(op_4003(L1), 2) {", "    op_3074 5", "}",
        "create_player L1, 0, 1", "load_player_motion L1, 0", "set_player_pos L1, 0, 0.0, 0.0, 0.0",
        "wait_chars_loaded &", "load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0")
    for slot in EFFECTS:
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -600.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L4", "nameplate_show 1",
        "setup_end &", 'set &L3, sub(op_4005("06_cm"), 7)', "fade_in 1 &")
    events = {27: "move_sprite 0, 128, 162, 19 &", 49: "move_sprite 0, -110, 162, 13 &"}
    # Compensate for the cut boundaries measured in the 60 Hz recording.
    offsets = {"break": -3, "tap": 1, "swell": -1, "spray": 2}
    for index, (f, name) in enumerate(CUES, 1):
        events[f+offsets.get(name, 0)] = f"play_se 2, {index} &"
    for n, start, end in CUTS:
        add("timeline 0 {", "    at_frame 0 {", f'        play_player_clip L1, 0, "{n}_at_s0" &',
            f'        play_ball_clip 0, "{n}_bl" &')
        if n == "01":
            add("        op_3071 0.0, 2000.0, 0.0, 0.0 &", "        op_3081 0, 0 &", "        op_3083 L1, 0, 0 &")
        if n == "05":
            add("        op_3077 3 &", "        set_player_pos L1, 0, 0.0, -500.0, 0.0 &")
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
        add(f'        op_3048 "{n}_cm" &', "    }")
        for f, event in sorted(events.items()):
            if start <= f <= end:
                add(f"    at_frame {2*(f-start)} {{", "        "+event, "    }")
        if n == "06":
            add("    at_frame L3 {", "        fade_out 1", "    }")
        add("}")
    add("free_player L1, 0", "free_ball 0", *(f"free_effect {s}" for s in EFFECTS),
        "free_sprite 0", "nameplate_destroy", "op_304c")
    return "\n".join(lines)+"\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audio")
    args = parser.parse_args()
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    sound(args.audio)
    motion()
    art.build(sys.modules[__name__])
    lettering()
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    commands[SLOT] = dict(commands[475], id=SLOT, name=NAME, actCode=ACT, element=1, tpCost=48, power=88,
                          description="[風/かぜ]　ＴＰ４８　[１人/ひとり]　ロング\nシュート[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
