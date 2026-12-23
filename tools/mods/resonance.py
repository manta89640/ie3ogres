"""レゾナンス. Pass the HOME – Resonance intro as an optional audio file to recut the four phrases."""

from array import array
from math import cos, pi, sin
import struct
import subprocess
import sys

import hissatsu_kit as kit
import twin_raion_art as audio
import wall_sfx
import zeal_beyond as volley
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, add3, lerp3, pulse, scale3, smooth, span, sub3
from kaen_ippitsu_art import _extract_raw_wave
from nitro import author

SLOT, ACT, BANK = 500, 109670, "3D_9670"
PLANT, JUMP, TURN, HIT, RELEASE, CHASE, END = 58, 90, 122, 186, 193, 208, 250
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


def pose_time(f):
    keys = list(zip(TOUCHES, volley.TOUCHES)) + [
        (PLANT, 82), (JUMP, 99), (TURN, 135), (154, 160),
        (178, volley.TUCK), (HIT, volley.HIT), (RELEASE, volley.RELEASE), (CHASE, volley.TRACK)]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if f <= b:
            return max(0, p+(f-a)*(q-p)/(b-a))
    return volley.TRACK


def lift(f):
    return 52 * (1-(1-span(f, JUMP, TURN))**2) + 2*sin(.098*(f-TURN))*ramp(f, TURN, 133)


def player(size):
    source = volley.player(size)
    tracks = {name: dict(t=[], r=[]) for name in source}
    for f in range(FRAMES):
        key = pose_time(f)
        i = int(key)
        for name, src in source.items():
            for channel, blend in (("t", lerp3), ("r", kit.blend_rotation)):
                values = src[channel]
                tracks[name][channel].append(blend(values[i], values[i+1], key-i))
        root = tracks["root"]
        if f < 154:
            root["t"][f] = [0, lift(f), volley.stride(key)]
            if TURN <= f < 154:
                neck = kit.world_point(tracks, volley.HEAD, f)
                root["t"][f][1] += (19 + lift(f) - neck[1]) * (1-ramp(f, 143, 154))
        spin = ramp(f, JUMP-2, 145)
        root["r"][f] = author.euler([0, 360*spin, -11*sin(2*pi*spin)])
        spread = ramp(f, PLANT+4, JUMP+9) * (1-ramp(f, 139, 158))
        tuck = pulse(f, 114, 21, 34)
        for bone, pitch in (("leg1L", -68), ("leg2L", 88), ("leg2R", 38)):
            rotation = tracks[bone]["r"]
            rotation[f] = author.mul3(rotation[f], author.euler([pitch*tuck, 0, 0]))
        for side, sign in (("L", 1), ("R", -1)):
            sweep = sin(2*pi*spin+sign*.9)
            gather = pulse(f, 141 if side == "R" else 134, 17, 16)
            shoulder = [7, sign*(24*sweep-46*gather), sign*(36*sweep-15-26*gather)]
            elbow = [0, -sign*(19+53*gather), sign*(18+19*gather)]
            for bone, angles in (("arm1", shoulder), ("arm2", elbow)):
                arm = tracks[bone+side]
                arm["r"][f] = kit.blend_rotation(arm["r"][f], author.euler(angles), spread)
                arm["t"][f] = lerp3(arm["t"][f], source[bone+side]["t"][0], spread)
    return tracks


def ball(f):
    key = pose_time(f)
    if f < JUMP or f >= 154:
        b = volley.ball(key)
        b[2] += max(0, f-CHASE)*volley.FLIGHT_SPEED
        return b
    orbit = ramp(f, JUMP, 149)
    angle = 2*pi*orbit
    b = lerp3(volley.ball(99), volley.ball(160), 1-(1-span(f, JUMP, TURN))**2)
    b[0] -= 12*sin(angle)
    b[1] += 4*sin(pi*orbit)
    b[2] -= 11*(1-cos(angle))
    return b


def camera(f):
    b = ball(f)
    if f < 34:
        u = ramp(f, 0, 34)
        return add3(b, [-15+12*u, 1+4*u, 11+14*u]), add3(b, [0, 1+4*u, -2])
    if f < PLANT:
        u = span(f, 34, PLANT)
        z = volley.stride(pose_time(f))
        return [23-14*u, 11+5*u, z+39-12*u], [0, 12+3*u, z+1]
    if f < JUMP:
        u = span(f, PLANT, JUMP)
        return [-21+41*u, 6-3*u, 49-6*u], [0, 11+1.2*u, 1]
    if f < TURN:
        u = span(f, JUMP, TURN)
        return [31-68*u, lift(f)*.74+4, 48+19*u], [0, lift(f)+11, 0]
    if f < 154:
        u = ramp(f, TURN, 154)
        return [-18+25*u, lift(f)+16+3*u, 26-7*u], [0, lift(f)+18.6, 0]
    if f < CHASE:
        wind = ramp(f, 154, HIT)
        go = ramp(f, RELEASE, CHASE)
        eye = [-47-4*wind-62*go, 73-15*wind, 37-36*wind+40*go]
        return add3(eye, kit.shake(f, HIT, 1.25)), [0, 64-2*wind, 3+55*go]
    if f < 227:
        u = span(f, CHASE, 227)
        return add3(b, [-36-22*u, 4-8*u, 19-14*u]), add3(b, [0, 0, -8-9*u])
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
        turn = [dz*90/pi, 0, -dx*90/pi] if f < JUMP else [17 if f < RELEASE else 55, 7, 0]
        spin = author.mul3(spin, author.euler(turn))
        joints["waist"]["r"][f] = spin
        crush = pulse(f, HIT, 1, 6)
        squash.append([1+.32*crush, 1+.32*crush, 1-.49*crush+1.7*pulse(f, RELEASE+3, 3, 13)])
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
