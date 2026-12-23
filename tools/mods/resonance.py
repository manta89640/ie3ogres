"""レゾナンス. Pass the HOME – Resonance intro as an optional audio file to recut the four phrases."""

from array import array
from math import cos, pi, sin
import struct
import subprocess
import sys

import hissatsu_kit as kit
import twin_raion_art as audio
import wall_sfx
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, add3, lerp3, pulse, scale3, smooth, span, sub3
from kaen_ippitsu_art import _extract_raw_wave
from nitro import author

SLOT, ACT, BANK = 500, 109670, "3D_9670"
PLANT, JUMP, TURN, HIT, RELEASE, CHASE, END = 58, 90, 122, 186, 189, 208, 250
CUTS = [("00", 0, 33), ("01", 34, PLANT-1), ("02", PLANT, JUMP-1),
        ("03", JUMP, TURN-1), ("04", TURN, 153), ("05", 154, CHASE-1),
        ("06", CHASE, 226), ("07", 227, END)]
FRAMES = END+1
EFFECTS = {1: range(2, 8), 2: range(6), 3: range(5, 8)}
TOUCHES = (2, 18, 34, 45)
BEATS = TOUCHES + tuple(range(PLANT, END, 16))


def ramp(f, a, b):
    return smooth(span(f, a, b))


def beat(f):
    return max(pulse(f, b, 2, 12) for b in BEATS)


HEAD = ("head", "chest", "waist", "root")
RIGHT_BOOT = ("leg3R", "leg2R", "leg1R", "waist", "root")
SOLE = [0, -1.78, 1.75]
INSTEP = [0, .5, 2.5]
FLICK = 86
CONTACT = [1.65, 73, 1.5]
DRIVE = [0, -.075, 1]
ROLLS = list(zip((*TOUCHES, PLANT), (-2.35, 2.35, -2.35, 2.35, -2.35)))


def lift(f):
    rise = span(f, JUMP, 137)
    return 52*rise*(2-rise) - 3*ramp(f, 151, HIT) - 13*span(f, RELEASE, CHASE)**2


def ball(f):
    if f < PLANT:
        for (a, x), (b, end) in zip(ROLLS, ROLLS[1:]):
            if f < b:
                return [kit.lerp(x, end, ramp(f, a+1, b)), 2, 4.8]
    if f < FLICK:
        draw = ramp(f, PLANT+3, 70)
        pop = span(f, 74, FLICK)
        return [-2.35, 2+3.45*pop+6*pop*(1-pop), 4.8-1.55*draw+2.15*pop]
    if f < 154:
        rise = span(f, FLICK, 142)
        orbit = 2*pi*ramp(f, 91, 154)
        radius = 5.4+6*span(f, FLICK, 92)+3*ramp(f, 92, 108)
        return [-2.35*(1-rise)-radius*sin(orbit), 5.45+72*rise*(2-rise), radius*cos(orbit)]
    if f < HIT:
        u = ramp(f, 154, HIT)
        return add3(lerp3([0, 77.45, 14.4], CONTACT, u), [0, 3*pulse(f, 173, 19, 13), 0])
    t = min(f, RELEASE)-HIT
    distance = 1.05*t + 8.5*max(0, f-RELEASE)
    return add3(CONTACT, scale3(DRIVE, distance))


def compression(f):
    return .49*pulse(f, HIT, 1, 6)


def footwork(joints, f, side):
    sign = 1 if side == "L" else -1
    hip = abs(joints["leg1"+side]["t"][f][0])
    anchor = [sign*(hip+.68), 1.78, -.45]
    ankle = anchor
    for t, x in ROLLS:
        if sign*x < 0:
            continue
        on = ramp(f, t-6, t)
        off = ramp(f, t+3, t+9) if t < PLANT else ramp(f, 70, 76)
        weight = on*(1-off)
        if not weight:
            continue
        top = ball(min(t+3, max(t, f))) if t < PLANT else ball(min(70, max(t, f)))
        target = sub3(add3(top, [0, 2, 0]), SOLE)
        ankle = lerp3(anchor, target, weight)
        ankle[1] += 2.6*sin(pi*weight)
        ankle[0] += sign*1.4*sin(pi*weight)
    if side == "R" and f >= 76:
        scoop = ramp(f, 76, FLICK)
        ankle = lerp3(anchor, sub3(add3(ball(FLICK), [0, -2, 0]), INSTEP), scoop)
        ankle[1] += 1.15*sin(pi*scoop)
    fade = FLICK if side == "R" else JUMP
    kit.place_foot(joints, side, f, ankle, 1-ramp(f, fade, fade+6))


def player(size):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    waist = joints["waist"]
    height = waist["t"][0][1]

    def pose(name, *keys):
        joints[name]["r"] = [author.euler(v) for v in kit.pose_track(keys, FRAMES)]

    pose("waist", (0, [5, 0, 0]), (68, [4, 0, 0]), (80, [17, 14, -8]), (93, [-11, -16, 6]),
         (111, [8, 23, 14]), (126, [-8, -12, -8]), (142, [5, -24, -5]),
         (154, [14, 29, -12]), (166, [-19, 135, 8]), (177, [-56, 177, 4]),
         (HIT, [-77, 180, 0]), (RELEASE, [-83, 180, 0]), (197, [-126, 176, -7]), (207, [-190, 159, -18]))
    pose("chest", (0, [10, 0, 0]), (56, [6, 0, 0]), (69, [-8, 21, -8]), (81, [22, -28, 4]),
         (96, [-15, 14, -9]), (115, [18, -39, -12]), (129, [1, 4, 1]),
         (141, [5, 18, 7]), (155, [-14, 46, 11]), (165, [-31, 32, 3]),
         (176, [-29, 9, -9]), (HIT, [-25, -12, -8]), (190, [-18, -17, -6]), (199, [26, -21, 3]), (207, [24, -9, 0]))
    pose("head", (0, [18, 6, 0]), (56, [15, 0, 0]), (70, [14, -20, 5]), (82, [18, 11, -5]),
         (96, [-9, 4, -4]), (109, [-25, 45, 0]), (119, [-15, -18, -6]),
         (130, [3, -4, 8]), (139, [5, 3, 14]), (146, [-14, 16, -2]),
         (162, [-31, 32, -5]), (175, [-8, 9, 0]), (186, [27, 8, 0]), (204, [31, -3, -7]))

    pose("arm1R", (0, [4, 14, 54]), (59, [8, 36, 48]), (74, [0, 61, 26]),
         (84, [-5, -55, 32]), (102, [4, 73, -41]), (113, [0, 58, 16]),
         (122, [6, 35, 38]), (131, [0, 17, -8]), (140, [0, 14, -9]),
         (152, [0, -43, -47]), (167, [0, -39, 25]), (181, [4, 47, 14]),
         (191, [12, 66, -23]), (207, [0, -19, 27]))
    pose("arm2R", (0, [0, 45, -8]), (61, [0, 63, -14]), (76, [0, 76, -18]),
         (86, [0, 14, 0]), (103, [0, 28, -10]), (120, [0, 79, -23]),
         (131, [0, -12, -121]), (140, [0, -14, -119]), (152, [0, 17, -26]),
         (165, [0, 28, -10]), (180, [0, 67, -15]), (190, [0, 36, -13]), (207, [0, 47, -6]))
    pose("arm1L", (0, [0, -15, -57]), (57, [4, 33, -46]), (69, [0, 52, -12]),
         (83, [0, -48, -23]), (97, [0, 44, -39]), (112, [0, -58, 32]),
         (125, [0, -39, 7]), (138, [6, 14, -39]), (149, [0, -47, -17]),
         (162, [0, -78, 34]), (176, [0, 13, 26]), (189, [5, 58, -41]), (207, [0, 28, 43]))
    pose("arm2L", (0, [0, -47, 8]), (68, [0, -18, 5]), (82, [0, -83, 26]),
         (94, [0, -21, 7]), (116, [0, -39, 14]), (130, [0, -12, 8]), (143, [0, -59, 12]),
         (156, [0, -19, 6]), (173, [0, -27, 11]), (187, [0, -10, 8]), (207, [0, -76, 10]))

    pose("leg1R", (FLICK, [-58, 8, -4]), (98, [-104, 4, -8]), (112, [-62, 4, -19]),
         (135, [17, -7, -8]), (157, [-24, 1, -9]), (173, [21, 8, -14]),
         (179, [-16, 3, -8]), (183, [-68, 0, -3]), (HIT, [-106, 0, 0]),
         (RELEASE, [-114, 0, 0]), (196, [-123, 5, -8]), (207, [-64, 16, -13]))
    pose("leg2R", (FLICK, [23, 0, 0]), (101, [42, 0, 0]), (121, [107, 0, 0]),
         (151, [68, 0, 0]), (171, [52, 0, 0]), (179, [93, 0, 0]), (183, [42, 0, 0]),
         (HIT, [7, 0, 0]), (RELEASE, [5, 0, 0]), (195, [17, 0, 0]), (207, [89, 0, 0]))
    pose("leg3R", (FLICK, [12, 0, 0]), (108, [39, 0, 0]), (146, [53, 0, 0]),
         (178, [19, 0, 0]), (HIT, [62, 0, 0]), (RELEASE, [68, 0, 0]), (207, [31, 0, 0]))
    pose("leg1L", (JUMP, [7, -7, 8]), (104, [24, -16, 15]), (125, [-87, 5, 20]),
         (143, [-52, 8, 13]), (156, [-24, -7, 5]), (168, [-105, 4, 15]),
         (175, [-124, 9, 21]), (182, [-49, 4, 16]), (190, [16, 3, 11]), (207, [1, -9, 17]))
    pose("leg2L", (JUMP, [7, 0, 0]), (107, [85, 0, 0]), (127, [106, 0, 0]),
         (148, [76, 0, 0]), (163, [41, 0, 0]), (173, [8, 0, 0]), (184, [48, 0, 0]),
         (194, [85, 0, 0]), (207, [18, 0, 0]))
    pose("leg3L", (JUMP, [22, 0, 0]), (110, [54, 0, 0]), (135, [11, 0, 0]),
         (167, [48, 0, 0]), (184, [17, 0, 0]), (198, [39, 0, 0]))

    for f in range(FRAMES):
        swing = sum((1 if x < 0 else -1)*pulse(f,t,7,8) for t,x in ROLLS)
        sway = swing*(1-ramp(f, 52, 63))
        shift = .82*sway + 1.05*pulse(f, 76, 17, 16)
        drop = .92 + .58*(1-abs(swing)) + 1.45*pulse(f, 80, 9, 10)
        pivot = [shift, height-drop, .7]
        waist["t"][f] = lerp3(pivot, [0, 12, 0], ramp(f, JUMP, 109))
        for name, angles in (("waist", [0, -12*sway, -5*sway]), ("chest", [0, 26*sway, 8*sway]),
                             ("arm1R", [0, -34*sway, 13*sway]), ("arm1L", [0, -34*sway, 13*sway]),
                             ("head", [0, -21*sway, 0])):
            rot = joints[name]["r"]
            rot[f] = author.mul3(rot[f], author.euler(angles))
        if f < JUMP+6:
            for side in ("R", "L"):
                footwork(joints, f, side)
        framing = ramp(f, 114, TURN)*(1-ramp(f, 149, 160))
        joints["root"]["t"][f] = [0, lift(f)+(6.91-joints["head"]["t"][f][1])*framing, 0]
    offsets = {}
    for f in range(HIT, RELEASE+1):
        surface = sub3(ball(f), [0, 0, 2*(1-compression(f))])
        offsets[f] = sub3(surface, kit.world_point(joints, RIGHT_BOOT, f, INSTEP))
    for f in range(154, FRAMES):
        adjust = offsets[max(HIT, min(RELEASE, f))]
        root = joints["root"]["t"]
        root[f] = add3(root[f], scale3(adjust, ramp(f, 154, HIT)))
        root[f][2] += 7*ramp(f, RELEASE, CHASE)
    return joints


def camera(f):
    b = ball(f)
    if f < 34:
        u = span(f, 0, 34)
        return [-9+18*u, 3+4*u, 20+8*u], [.45*b[0], 3.6+2*u, 3.5]
    if f < PLANT:
        u = span(f, 34, PLANT)
        return [22-8*u, 6+6*u, 43+3*u], [0, 10.7+1.2*u, 2]
    if f < JUMP:
        u = ramp(f, PLANT, JUMP)
        return [-22+16*u, 13-9*u, 45+3*u], [0, 11.9-1.4*u, 1]
    if f < TURN:
        u = span(f, JUMP, TURN)
        return [19-55*u, lift(f)*.79+2, 46+26*u], [0, lift(f)+13, 0]
    if f < 154:
        u = ramp(f, TURN, 154)
        return [-16+25*u, lift(f)+15+5*u, 28-2*u], [0, lift(f)+19.4, 0]
    if f < CHASE:
        wind = ramp(f, 154, HIT)
        go = span(f, RELEASE, CHASE)
        pan = 8.5*max(0, f-RELEASE) - 14*kit.ease_out(go)
        eye = [47+4*wind+26*sin(pi*go), 70-7*wind, 36-37*wind+pan+31*go]
        target = [0, 69.5-3*wind-6*go, 2+pan]
        return add3(eye, kit.shake(f, HIT, 1.25)), target
    if f < 227:
        u = span(f, CHASE, 227)
        return add3(b, [39+13*u, 11-14*u, 22-19*u]), add3(b, [0, 0, -8-9*u])
    u = span(f, 227, END)
    return add3(b, [16*(1-u)**2, 4*(1-u), 76-71*u**2]), add3(b, [0, 0, -4*(1-u)])


def pack(folder, prefix, slot, files):
    code = ACT*100 + slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(DATA/folder/name, files)
    kit.add_pack_entries(DATA/folder/"pack.json", [{"code": code, "file": name}])


def speed(length):
    # Timelines change shots at the end key, so include its two display ticks.
    return .5*length/(length+1)


def clip_table(ranges, base_speed=.5):
    return author.build_ctb([(name, a, b, base_speed*2*speed(b-a)) for name,a,b in ranges])


def motion():
    def clips(suffix):
        return clip_table([(n+suffix, a, b) for n,a,b in CUTS])

    def roll(f):
        return 6*pulse(f, 114, 24, 30)-5*pulse(f, HIT, 32, 20)

    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    camera_data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()),
                                    ("01.nsbca", camera_data), ("02.ctb", clips("_cm"))])

    def animate(folder, prefix, slot, suffix, joints):
        data = author.build_nsbca(prefix, FRAMES, list(joints.values()))
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    for size in range(3):
        animate("model/char/pcm", "pcm", size, "_at_s0", player(size))
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    spin = kit.IDENTITY
    squash = []
    for f in range(FRAMES):
        joints["waist"]["t"][f] = ball(f)
        dx, _, dz = sub3(ball(f), ball(max(0, f-1)))
        turn = [dz*90/pi, 0, -dx*90/pi] if f < FLICK else [-18 if f < RELEASE else 53, 6, 0]
        spin = author.mul3(spin, author.euler(turn))
        joints["waist"]["r"][f] = spin
        crush = pulse(f, HIT, 1, 6)
        squash.append([1+.32*crush, 1+.32*crush, 1-compression(f)+1.7*pulse(f, RELEASE+3, 3, 13)])
    joints["add"]["s"] = squash
    animate("model/pac/bal_pac", "bal", 1, "_bl", joints)


def lettering():
    banners = DATA/"pic3d/script/mbv_c"
    plates = DATA/"pic2d/cmd/mbd_c"
    banner = banners/f"mbv_c{SLOT}.png"
    plate = plates/f"mbd_c{SLOT:08d}.png"
    parts = [(231, (28, 43), (19, 26)), (147, (50, 73), (31, 42)), (140, (31, 50), (18, 27)),
             (147, (94, 115), (51, 61)), (147, (30, 50), (20, 31))]
    letters = [kit.cut_glyph(banners/f"mbv_c{i}.png", kit.BANNER_INK, *x) for i, x, _ in parts]
    menu = [kit.cut_glyph(plates/f"mbd_c{i:08d}.png", kit.PLATE_INK, *y) for i, _, y in parts]
    kit.banner_png(banner, banners/"mbv_c189.png", letters, [3]*4)
    banner.with_suffix(".json").write_bytes((banners/"mbv_c189.json").read_bytes())
    kit.add_pack_entries(banners/"pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    kit.plate_png(plate, plates/"mbd_c00000189.png", menu, [2]*4)
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        previous = "    'mbd_c00000499.png',\n"
        assert previous in text
        path.write_text(text.replace(previous, previous + f"    '{plate.name}',\n"))


PHRASES = [(0, "intro", 0), (PLANT, "plant", 1.935), (TURN, "turn", 4.055), (HIT, "drive", 6.18)]
IMPACTS = [
    ("tap", .16, 69, .07, [("1490", 5, 1.12, 1, 0)]),
    ("rise", .63, 76, .34, [("3450", 3, 1.13, 1, 0)]),
    ("kick", .51, 113, .22, [("4050", 1, 1.18, 1, 0), ("2680", 11, 1.05, 1, .01)]),
    ("wind", .85, 83, .39, [("4020", 6, 1.15, 1, 0), ("4220", 5, 1.1, .53, .25)]),
    ("pass", .55, 89, .29, [("4020", 4, 1.35, 1, 0)]),
]


def sound(source):
    folder = DATA/"sound"
    rate = 22050
    cues = []
    if source:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", source, "-t", "8.5",
                                       "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"])
        samples = array("h", raw)
        for (frame, name, start), end in zip(PHRASES, (PLANT, TURN, HIT, END)):
            count = round(rate*(end-frame)/30)
            offset = round(start*rate)
            clip = samples[offset:offset+count]
            if len(clip) != count:
                raise ValueError("Need the first 8.4 seconds of HOME – Resonance")
            fade = .35 if end == END else .016
            pcm = [round(.84*s*ramp(i, 0, 100)*ramp(count-1-i, 0, rate*fade)) for i,s in enumerate(clip)]
            cues.append((name, kit.dse_encode_adpcm(pcm), rate, 114))
    else:
        entries = {key: (start, size, flags) for key, start, size, flags in
                   struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
        with (folder/"sound.pkb").open("rb") as archive:
            for index, (_, name, _) in enumerate(PHRASES):
                _, data, _ = _extract_raw_wave(archive, entries, BANK, index)
                cues.append((name, data, rate, 114))
    cues.extend(wall_sfx.render_bank(folder, IMPACTS, rates={s[0]: 16364 for s in IMPACTS}, reverb=False))
    audio.install_bank(folder, BANK, cues, tune_to_rate=True)


def script():
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    "+c for c in commands)

    add("set &L1, op_4009()", "set &L4, op_400b()", "fade_out 1", f"op_304a {ACT}", "op_3047",
        f'load_se_bank 2, "{BANK}"', "if eq(op_4003(L1), 2) {", "    op_3074 5", "}",
        "create_player L1, 0, 1", "load_player_motion L1, 0", "set_player_pos L1, 0, 0.0, 0.0, 0.0",
        "wait_chars_loaded &", "load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0")
    for slot in EFFECTS:
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -400.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L4", "nameplate_show 1",
        "setup_end &", 'set &L3, sub(op_4005("07_cm"), 8)', "fade_in 1 &")
    events = {36: ["move_sprite 0, 128, 162, 16 &"], HIT: ["op_3077 3 &"],
              CHASE: ["move_sprite 0, -104, 162, 16 &"]}
    cues = [(f, name) for f, name, _ in PHRASES]
    names = [name for _, name in cues] + [s[0] for s in IMPACTS]
    for f, name in cues + [(t, "tap") for t in TOUCHES] + [
            (JUMP, "rise"), (HIT, "kick"), (RELEASE, "wind"), (219, "wind"), (235, "pass")]:
        events.setdefault(f, []).append(f"play_se 2, {names.index(name)+1} &")
    for n, first, last in CUTS:
        add("timeline 0 {", "    at_frame 0 {")
        if first < CHASE:
            add(f'        play_player_clip L1, 0, "{n}_at_s0" &')
        elif first == CHASE:
            add("        set_player_pos L1, 0, 0.0, -400.0, 0.0 &")
        add(f'        play_ball_clip 0, "{n}_bl" &')
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
            else:
                add(f"        set_effect_pos {slot}, 0.0, -400.0, 0.0 &")
        add(f'        op_3048 "{n}_cm" &')
        for f, commands in sorted(events.items()):
            if first <= f <= last:
                if f > first:
                    add("    }", f"    at_frame {round((f-first)/speed(last-first))} {{")
                add(*("        "+c for c in commands))
        add("    }")
        if last == END:
            add("    at_frame L3 {", "        fade_out 1", "    }")
        add("}")
    add("free_player L1, 0", "free_ball 0", *(f"free_effect {i}" for i in EFFECTS),
        "free_sprite 0", "nameplate_destroy", "op_304c")
    return "\n".join(lines)+"\n}\n"


def main():
    import resonance_art
    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    motion()
    lettering()
    resonance_art.build(sys.modules[__name__])
    sound(sys.argv[1] if len(sys.argv)>1 else None)
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    commands[SLOT] = dict(commands[203], id=SLOT, name="レゾナンス", actCode=ACT, tpCost=56, power=98,
                          description="[風/かぜ]　ＴＰ５６　[１人/ひとり]\nシュート[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
