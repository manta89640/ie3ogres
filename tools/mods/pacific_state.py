"""Build パシフィックステイト. Pass the Pacific State 12" preview as --audio to recut the samples."""

import argparse
import struct
import subprocess
import sys
from array import array
from math import cos, pi, sin

import hissatsu_kit as kit
import pacific_state_art as art
from abbey_road_art import ie3_wave
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, add3, lerp3, pulse, smooth, span, sub3
from nitro import author
from nitro.author import euler
from twin_raion_art import install_bank

SLOT, ACT, BANK = 503, 109660, "3D_9660"
NAME = "パシフィックステイト"
CUTS = [("00", 0, 43), ("01", 44, 101), ("02", 102, 130), ("03", 131, 174)]
FRAMES = CUTS[-1][2]+1
EFFECTS = {1: (1, 2, 3), 2: range(4), 3: (2, 3)}
FLICK, LIFT, HIT, RELEASE = 29, 72, 116, 119
CONTACT = [-1.8, 39, 15]
BOOT = ["leg3R", "leg2R", "leg1R", "waist", "root"]
INSTEP = [0, -.25, 2.45]


def ramp(f, start, end):
    return smooth(span(f, start, end))


def beat(f):
    return max(pulse(f, round(i*14.5), 2, 10) for i in range(13))


def ball(f):
    if f <= FLICK:
        return [-2.6+2.6*ramp(f, 6, 14)-3*ramp(f, 14, 21)+1.2*ramp(f, 21, 29),
                2+2*ramp(f, 25, 29), 6.3-3.2*ramp(f, 12, 22)+4.1*ramp(f, 24, 29)]
    if f < HIT:
        u = span(f, FLICK, HIT)
        height = 99*u*(1-u)-14*pulse(f, 68, 37, 41)
        return add3(lerp3(ball(FLICK), CONTACT, u), [0, height, 2*sin(pi*u)])
    d = max(0, f-RELEASE)
    drop = span(d, 0, 25)
    return add3(CONTACT, [0, -34*drop**1.6 + 6*sin(pi*span(d, 25, 55)), 8*d])


def player(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}

    def pose(name, *keys):
        angles = kit.pose_track([(f, list(v)) for f, *v in keys], FRAMES)
        joints[name]["r"] = [euler(v) for v in angles]

    pose("waist", (0, 9, -16, -5), (14, 19, 13, -8), (22, 13, -18, 3), (32, -15, 12, -7),
         (51, 3, -15, 5), (66, 26, -31, 9), (75, -6, -8, 2), (93, -18, 25, -9),
         (108, -25, -27, 19), (HIT, -18, 8, 11), (RELEASE, -18, 8, 11), (130, 14, 38, -18))
    pose("chest", (0, 9, 21, 5), (21, 8, -15, -8), (34, -8, -28, 8), (64, 11, 34, -12),
         (88, -15, 38, 11), (108, -12, 32, 13), (119, 18, -28, 6), (130, 25, -37, -2))
    pose("head", (0, 12, -7, 0), (24, 20, 17, 4), (41, -31, 13, -6), (67, -54, 0, 0),
         (81, -27, 45, 0), (100, 8, 51, 2), (117, 10, 17, -14), (130, -19, -44, -4))
    pose("arm1L", (0, 0, -11, -53), (14, 0, 24, -31), (27, 0, -18, -16),
         (39, 0, -34, 4), (66, 0, 44, -26), (78, 0, -27, 31),
         (91, 0, -52, -28), (107, 0, -34, 8), (118, 0, 24, -16),
         (130, 0, 53, -32))
    pose("arm2L", (0, 0, -29, 0), (31, 0, -14, 0), (66, 0, -48, 0),
         (91, 0, -93, 0), (107, 0, -20, 0), (127, 0, -47, 0))

    pose("arm1R", (0, 0, 14, 52), (14, 0, 28, 40), (26, 0, -13, 18), (41, 0, 6, -17),
         (57, 0, 14, -24), (66, 0, -42, 22), (76, 0, 27, -27), (91, 0, 44, 38),
         (107, 0, -34, -8), (118, 0, 24, 16), (130, 0, 53, 32))
    pose("arm2R", (0, 0, 31, 0), (30, 0, 16, 0), (44, 0, 1, -128), (58, 0, 4, -132),
         (68, 0, 57, 0), (91, 0, 94, 0), (107, 0, 23, 0), (127, 0, 47, 0))
    pose("leg1R", (60, 0, 0, 0), (76, -77, 0, -9), (89, -105, 0, -20), (103, 34, 0, -22),
         (109, 51, 0, -8), (114, -51, 0, -9), (116, -103, 0, -7), (119, -103, 0, -7),
         (124, -139, 0, -14), (130, -61, 0, -27))
    pose("leg2R", (60, 0, 0, 0), (81, 88, 0, 0), (109, 114, 0, 0), (114, 76, 0, 0),
         (116, 9, 0, 0), (119, 9, 0, 0), (125, 23, 0, 0), (130, 75, 0, 0))
    pose("leg3R", (60, 0, 0, 0), (82, 35, 0, 0), (111, 44, 0, 0), (116, 68, 0, 0), (126, 51, 0, 0))
    pose("leg1L", (71, 0, 0, 0), (88, -53, 0, 23), (106, -95, 0, 21), (117, 31, 0, 11), (130, 18, 0, 10))
    pose("leg2L", (71, 0, 0, 0), (91, 104, 0, 0), (110, 72, 0, 0), (119, 56, 0, 0), (130, 81, 0, 0))
    pose("leg3L", (71, 0, 0, 0), (83, 38, 0, 0))
    root = joints["root"]
    for f in range(FRAMES):
        flight = span(f, LIFT, 152)
        root["t"][f] = [0, 25*4*flight*(1-flight)-1-2.5*pulse(f, 66, 10, 6)-pulse(f, 23, 8, 7),
                        5*ramp(f, 70, 119)+7*ramp(f, 119, 140)]
        root["r"][f] = kit.yaw(360*ramp(f, 71, 114)+76*ramp(f, RELEASE, 137))
        if f < 78:
            for side in "LR":
                ankle = [2.4, 1.55, .3]
                if side == "R":
                    sole = add3(ball(f), [0, 3.5, -1.2])
                    scoop = add3(ball(f), [0, -1.6, -4.85+1.35*ramp(f, 26, 29)])
                    scoop[1] = max(1.55, scoop[1])
                    ankle = lerp3(sole, scoop, ramp(f, 21, 26))
                    ankle[1] -= 1.5*ramp(f, 29, 35)
                    ankle = lerp3(ankle, [-2.4, 1.55, -1.8], ramp(f, 30, 43))
                kit.place_foot(joints, side, f, sub3(ankle, root["t"][f]), 1-ramp(f, 70, 78))
    offset = sub3(add3(CONTACT, [0, -.65, -1.9]), kit.world_point(joints, BOOT, HIT, INSTEP))
    for f in range(96, 138):
        root["t"][f] = add3(root["t"][f], kit.scale3(offset, ramp(f, 96, HIT)*(1-ramp(f, RELEASE, 137))))
        if HIT < f <= RELEASE:
            for field in ("t", "r"):
                for joint in joints.values():
                    joint[field][f] = joint[field][HIT]
    return joints


def camera(f):
    if f < 44:
        pull = ramp(f, 21, 43)
        eye = [-18+25*pull, 7+6*pull, 19+25*pull]
        target = lerp3([-1, 4, 4], [0, 15, 4], pull)
        return eye, add3(target, kit.shake(f, FLICK, .75))
    if f < 102:
        rise = ramp(f, 65, 97)
        angle = .42-1.02*span(f, 44, 102)
        distance = 63+10*pulse(f, 64, 20, 27)
        return ([distance*sin(angle), 12+20*rise, distance*cos(angle)],
                [-8, 17+18*rise+3*pulse(f, 66, 21, 20), 4])
    if f < 131:
        strike = ramp(f, 102, HIT)
        recoil = ramp(f, RELEASE, 129)
        follow = max(0, f-RELEASE)*8
        eye = [-46+11*strike-11*recoil, 31+4*strike, 21-9*strike+24*recoil+follow]
        target = add3([0, 38, 4+4*strike+follow], kit.shake(f, HIT, 2.2))
        return eye, target
    u = span(f, 131, 174)
    return add3(ball(f), [-29*(1-u)**2, 7*(1-u), 13+18*sin(pi*u)-7*u**5]), add3(ball(f), [0, 1, -3])


def roll(f):
    return 6*pulse(f, 28, 12, 13)-9*pulse(f, 92, 21, 10)+7*pulse(f, 116, 12, 9)+16*pulse(f, 150, 19, 24)


def pack(folder, prefix, slot, files):
    code = ACT*100+slot
    path = DATA/folder/f"{prefix}{code}.pac"
    kit.write_pac(path, files)
    kit.add_pack_entries(path.parent/"pack.json", [dict(code=code, file=path.name)])


def clips(suffix, cuts=CUTS):
    # The timeline advances at the last key, two ticks before the next beat.
    return author.build_ctb([(n+suffix, a, b, .5*(b-a)/(b-a+1)) for n, a, b in cuts])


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
        joints["waist"]["t"][f] = ball(f)
        joints["waist"]["r"][f] = euler([12*ball(f)[2]-28*max(0, min(HIT, f)-FLICK), 0, 0])
        joints["waist"]["s"].append([1+.2*squash, 1+.2*squash, 1-.28*squash])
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


CUES = [(0, "call"), (28, "flick"), (58, "break"), (71, "swell"), (HIT+1, "strike"),
        (HIT, "flight"), (144, "spray")]


def sound(source):
    rate = 22050
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", source, "-ac", "1", "-ar", str(rate),
                                   "-f", "s16le", "-"])
    recording = array("h", raw)
    folder = DATA/"sound"
    entries = {key: (pos, size) for key, pos, size, _ in struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
    slices = {"call": 3.799, "break": 9.59, "flight": 22.14}
    effects = {"flick": ("2330", 5, 1.1, .23, 89), "swell": ("1360", 13, 1.12, .85, 72),
               "strike": ("4050", 1, .93, .51, 108), "spray": ("064", 291, 1.3, .84, 76)}
    cues = []
    with (folder/"sound.pkb").open("rb") as archive:
        for _, name in CUES:
            if name in slices:
                start = round(slices[name]*rate)
                length = round(1.94*rate)
                if start+length > len(recording):
                    raise ValueError("Expected the 30 second preview of track 1577869095")
                tail = round(rate*(.25 if name == "flight" else .04))
                pcm = [v*min(1, i/100, (length-1-i)/tail) for i,v in enumerate(recording[start:start+length])]
                velocity = 113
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
        "setup_end &", 'set &L3, sub(op_4005("03_cm"), 7)', "fade_in 1 &")
    events = {6: "move_sprite 0, 128, 162, 19 &", 85: "move_sprite 0, -110, 162, 15 &"}
    # After the first cue DSE leads the rendered frame by two ticks.
    for index, (f, _) in enumerate(CUES, 1):
        events[f+1 if f else 0] = f"play_se 2, {index} &"
    for n, start, end in CUTS:
        add("timeline 0 {", "    at_frame 0 {", f'        play_player_clip L1, 0, "{n}_at_s0" &',
            f'        play_ball_clip 0, "{n}_bl" &')
        if n == "01":
            add("        op_3071 0.0, 2000.0, 0.0, 0.0 &", "        op_3081 0, 0 &", "        op_3083 L1, 0, 0 &")
        if n == "03":
            add("        op_3077 3 &", "        set_player_pos L1, 0, 0.0, -500.0, 0.0 &")
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
        add(f'        op_3048 "{n}_cm" &', "    }")
        for f, event in sorted(events.items()):
            if start <= f <= end:
                add(f"    at_frame {2*(f-start)} {{", "        "+event, "    }")
        if n == "03":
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
    if args.audio:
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
