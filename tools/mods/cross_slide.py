"""Build クロススライド, a two-player 林 interception, on the custom-moves branch."""

import struct
import sys
from functools import lru_cache
from math import pi, sin

import hissatsu_kit as kit
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import (DATA, add3, apply3, blend_rotation, ease_out, lerp, lerp3,
                          pulse, shake, smooth, span, sub3, yaw)
from nitro import api, author
from nitro.author import euler, mul3

SLOT, ACT, BANK = 495, 109700, "3D_9700"
NAME = "クロススライド"
CUTS = [("00", 0, 26), ("01", 27, 64), ("02", 65, 92), ("03", 93, 101),
        ("04", 102, 121), ("05", 122, 158)]
FRAMES = CUTS[-1][2]+1
EFFECTS = {1: (2, 3, 4), 2: (3, 4), 3: (2, 3, 4, 5), 4: (1,)}
HERO, PARTNER = 1, -1
DROP = {HERO: CUTS[2][1]+20, PARTNER: CUTS[2][1]+22}
SLIDE_SPEED = 5.0
FADE_TICKS = 18
PANELS = range(CUTS[1][1], CUTS[2][1])
CROSSING = range(CUTS[4][1], CUTS[5][1])
DEFLECT = CROSSING.start+5
STEAL = LAUNCH = DEFLECT+2


def heading(side):
    return yaw(side*43)


def lane(side, distance, height=0, across=0):
    origin = [0, 0, 0 if side == HERO else 4]
    return add3(origin, apply3([across, height, distance], heading(side)))


def travel(f, side):
    age = f - (STEAL if side == HERO else DEFLECT)
    if age < 0:
        return SLIDE_SPEED*age
    if age <= 1:
        return 1.5*age
    coast = age-1
    return 1.5 + (4.15 if side == HERO else 5.0)*coast*(1-coast/148)


@lru_cache(None)
def killer_slide(size):
    return api.motion_json(f"model/char/pcm/pcm1020100{size}.pac/02.nsbca")["anims"][0]["joints"]


@lru_cache(None)
def defender(f, side):
    drop = DROP[side]
    if f >= drop:
        return lane(side, travel(f, side)-10.7, 0, side*1.7), heading(side)

    # Integrate back from touchdown so the run joins the slide on the same line.
    pos, _ = defender(f+1, side)
    turn = yaw(side*43*smooth(span(f, PANELS.start, drop-20)))
    stride = 1.8+.6*smooth(span(f, PANELS.start-8, PANELS.start+12))
    if f >= drop-26:
        waist = killer_slide(0)[2]["t"]
        stride = sample(waist, phase(f+1, side), None)[2]-sample(waist, phase(f, side), None)[2]
    return sub3(pos, apply3([0, 0, stride], turn)), turn


def dribbler(f):
    if f < LAUNCH:
        return [0, 0, 6+1.55*(LAUNCH-f)]
    u = span(f, LAUNCH, FRAMES-1)
    return [-22*u, 18*4*u*(1-u)+12*u, 6+38*u]


def ball(f):
    if f < DEFLECT:
        step = (f+2) % 10 / 10
        return add3(dribbler(f), [1.7*sin(pi*(f+2)/10), 2.15+.83*sin(pi*step), -5-2*sin(pi*step)])
    if f < STEAL:
        return lerp3([0, 2.12, 4], [0, 2.12, 0], span(f, DEFLECT, STEAL))
    u = span(f, STEAL, CROSSING.stop)
    return lane(HERO, travel(f, HERO)+2.7*ease_out(span(f, STEAL, STEAL+2)),
                2.12+.85*sin(pi*u)**2, -.5*sin(2*pi*u))


def sample(values, at, default, rotation=False):
    if not values:
        return default
    if not isinstance(values[0], list):
        return values
    i = int(at)
    return (blend_rotation if rotation else lerp3)(values[i], values[min(i+1, len(values)-1)], at-i)


def phase(f, side):
    if not side:
        if f < LAUNCH:
            return 61+(f*.5 % 10)
        return 77+12*ease_out(span(f, LAUNCH, FRAMES-1), 1.45)
    drop = DROP[side]
    # Killer Slide runs at 0.25 keys per tick, this timeline at 0.5.
    at = 37+(f-drop)*.5
    if at < 16:
        return 16+(at-16)%6
    if f <= drop:
        return at
    return lerp(37, 52, smooth(span(f, drop, CROSSING.stop)))


def foot_frame(joints, side, frame):
    ankle = [0, 0, 0]
    rotation = kit.IDENTITY
    chain = (21, 20, 19, 2) if side == HERO else (18, 17, 16, 2)
    for index in chain:
        joint = joints[index]
        r = joint["r"][frame]
        ankle = add3(apply3(ankle, r), joint["t"][frame])
        rotation = mul3(rotation, r)
    return ankle, rotation


def tumble(f, name, struck, r):
    # The legs are swept first; the hips, trunk and arms follow a beat behind.
    if name.startswith("leg"):
        delay, length = 0, 3
    elif name in ("waist", "chest"):
        delay, length = 1, 5
    else:
        delay, length = 2, 6
    r = blend_rotation(struck, r, smooth(span(f+1, LAUNCH+delay, LAUNCH+delay+length)))
    if name[:4] not in ("arm1", "leg1", "leg2", "ches", "head"):
        return r
    age = f-LAUNCH
    swing = sin(age*.34 + (pi if name.endswith("R") else 0) - (.9 if name.startswith("arm") else 0))
    swing *= smooth(span(age, 3, 9))*(1-.45*span(age, 12, FRAMES-1-LAUNCH))
    bend = {"arm1": (0, 20, 16), "leg1": (22, 0, 0), "leg2": (0, 0, 0), "ches": (9, 5, 0), "head": (-10, 0, 0)}[name[:4]]
    r = mul3(euler([a*swing for a in bend]), r)
    if name.startswith("leg2"):
        r = mul3(euler([14*(1+swing)*smooth(span(age, 3, 9)), 0, 0]), r)
    return r


def players(size, shared_boots=None):
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02d}00.nsbmd")
    source = killer_slide(size)
    joints = [dict(t=[], r=[]) for _ in nodes]
    ranges = []
    for side, suffix in [(0, "_at_s0"), (HERO, "_df_s0"), (PARTNER, "_df_s1")]:
        for n, start, end in CUTS:
            first = len(joints[0]["t"])
            for f in range(start, end+1):
                at = phase(f, side)
                pos, turn = defender(f, side) if side else (dribbler(f), kit.IDENTITY)
                for i, (node, joint) in enumerate(zip(nodes, joints)):
                    mirror = side == PARTNER
                    other = i
                    if mirror and (4 <= i <= 9 or 16 <= i <= 21):
                        other += 3 if node["name"].endswith("L") else -3
                    src = source[other]
                    t = sample(src["t"], at, nodes[other]["t"])
                    r = sample(src["r"], at, nodes[other]["r"], True)
                    if not side and f >= LAUNCH:
                        struck = sample(src["r"], phase(LAUNCH-1, side), nodes[other]["r"], True)
                        r = tumble(f, node["name"], struck, r)
                    if mirror:
                        t = [-t[0], *t[1:]]
                        r = [-x if j in (1, 2, 3, 6) else x for j, x in enumerate(r)]
                    if node["name"] == "waist":
                        height = t[1]
                        if not side and f >= LAUNCH:
                            height = lerp(11, 4, smooth(span(f, LAUNCH, FRAMES-1)))
                            r = mul3(r, euler([-360*ease_out(span(f, LAUNCH, FRAMES-1), 1.25), 0, 0]))
                        t = add3(pos, apply3([0 if at>=77 else t[0], height, 0], turn))
                        r = mul3(r, turn)
                    if node["name"] == "chest" and side:
                        sit = smooth(span(f, CROSSING.stop, CROSSING.stop+19))
                        if side == HERO:
                            lean = euler([32*sit, -15*sit, 9*sit])
                        else:
                            lean = euler([28*sit, 16*sit, -9*sit])
                        waist = joints[2]["r"][-1]
                        world = mul3(mul3(r, waist), mul3(kit.transpose(turn), lean))
                        r = mul3(mul3(world, turn), kit.transpose(waist))
                    if node["name"] == "head" and side and f >= CROSSING.stop-1:
                        chest = mul3(joints[3]["r"][-1], joints[2]["r"][-1])
                        look = mul3(euler([-5, side*38, -side*10]), turn)
                        r = blend_rotation(r, mul3(look, kit.transpose(chest)), smooth(span(f, CROSSING.stop-1, CROSSING.stop+18)))
                    if side and f >= CROSSING.stop:
                        rec = smooth(span(f, CROSSING.stop + 2, FRAMES - 1))
                        nm = node["name"]
                        if nm == "leg1L":
                            r = mul3(euler([-32*rec, 0, 8*rec]), r)
                        elif nm == "leg2L":
                            r = mul3(euler([48*rec, 0, 0]), r)
                        elif nm == "leg1R":
                            r = mul3(euler([-26*rec, 0, -8*rec]), r)
                        elif nm == "leg2R":
                            r = mul3(euler([42*rec, 0, 0]), r)
                        elif nm == "arm1L":
                            r = mul3(euler([-24*rec, -22*rec, 16*rec]), r)
                        elif nm == "arm2L":
                            r = mul3(euler([0, -28*rec, 0]), r)
                        elif nm == "arm1R":
                            r = mul3(euler([-24*rec, 22*rec, -16*rec]), r)
                        elif nm == "arm2R":
                            r = mul3(euler([0, 28*rec, 0]), r)
                    joint["t"].append(t)
                    joint["r"].append(r)
                if side and f >= DROP[side]-3:
                    ankle, _ = foot_frame(joints, side, first+f-start)
                    target = shared_boots[side][f][0] if shared_boots else lane(side, travel(f, side), ankle[1])
                    shift = kit.scale3(sub3(target, ankle), smooth(span(f, DROP[side]-3, DROP[side])))
                    joints[2]["t"][-1] = add3(joints[2]["t"][-1], shift)
                if side and f in PANELS:
                    joints[0]["t"][-1], joints[0]["r"][-1] = panel_transform(f, side)
            ranges.append((n+suffix, first, len(joints[0]["t"])-1))
    animate("model/char/pcm", "pcm", size, ranges, joints)
    if shared_boots is None:
        return {side: [foot_frame(joints, side, offset+f) for f in range(FRAMES)]
                for side, offset in [(HERO, FRAMES), (PARTNER, 2*FRAMES)]}


def panel_camera(f):
    u = span(f, PANELS.start, PANELS.stop-1)
    return 47-9*u, 13-5*u, 14-2*u, 25-10*u


def panel_depth(f):
    return (defender(f, HERO)[0][2]+defender(f, PARTNER)[0][2])*.5


@lru_cache(None)
def panel_transform(f, side):
    # Two tracking views share the same pitch. Keep the world motion on the waist.
    pos, turn = defender(f, side)
    distance, _, _, angle = panel_camera(f)
    rotation = mul3(kit.transpose(turn), yaw(side*angle))
    focus = [-side*.257*distance, 0, panel_depth(f)]
    return sub3(focus, apply3(pos, rotation)), rotation


def camera(f):
    if f < CUTS[1][1]:
        u = ease_out(f/CUTS[0][2], 1.6)
        p = dribbler(f)
        return add3(p, [26-10*u, 6+7*u, 24+8*u]), add3(p, [2-4*u, 10, -14])
    if f in PANELS:
        distance, height, target, _ = panel_camera(f)
        z = panel_depth(f)
        return [0, height, z+distance], [0, target, z]
    if f < CROSSING.start:
        side = HERO if f < CUTS[3][1] else PARTNER
        _, first, last = CUTS[2 if side == HERO else 3]
        drop = DROP[side]
        approach = span(f, drop-20, drop)
        skid = span(f, max(first, drop), last)
        p, turn = defender(f, side)
        eye = [-side*(27-3*approach-6*skid), 8-3*approach-1.5*skid, 58-17*approach-12*skid]
        height = 12+3*pulse(f, drop-10, 9, 8)-6*smooth(span(f, drop-7, drop))
        target = [0, height, 2+3*approach]
        ed, ld = kit.shake_dual(f, drop, 2.4, 1.5, decay=1.8, length=5)
        return add3(add3(p, apply3(eye, turn)), ed), add3(add3(p, apply3(target, turn)), ld)
    if f in CROSSING:
        u = span(f, CROSSING.start, CROSSING.stop-1)
        ed1, ld1 = kit.shake_dual(f, DEFLECT, 3.2, 2.2, decay=2.0, length=5)
        ed2, ld2 = kit.shake_dual(f, STEAL, 7.2, 5.2, decay=2.8, length=10)
        eye = add3([-9+14*u, 112-37*sin(pi*u)+36*u, -44-18*u], add3(ed1, ed2))
        look = add3([0, 4, -13+41*u], add3(ld1, ld2))
        return eye, look
    u = span(f, CROSSING.stop, FRAMES-1)
    p, turn = defender(f, HERO)
    eye = apply3([14+15*ease_out(u, 1.6), 5+2*u, 69-38*ease_out(u, 2.1)], turn)
    return add3(p, eye), add3(p, apply3([0, 14-7*smooth(span(u,.10,.59)), 4], turn))


def roll(f):
    for (_, first, last), (a, b) in zip(CUTS, [(-10, 2), (-3, 3), (-18, -6), (16, 6), (-12, 16), (-13, 5)]):
        if f <= last:
            return lerp(a, b, span(f, first, last))


def pack(folder, prefix, slot, files):
    code = ACT*100+slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(DATA / folder / name, files)
    kit.add_pack_entries(DATA / folder / "pack.json", [{"code": code, "file": name}])


def clips(suffix, cuts=CUTS):
    return kit.clip_table([(n+suffix, a, b) for n, a, b in cuts], .5)


def animate(folder, prefix, slot, ranges, joints):
    data = author.build_nsbca(prefix, len(joints[0]["t"]), joints)
    pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips("", ranges)), ("02.nsbca", data),
                                ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])


def motion():
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    data = kit.camera_nsbca(kit.node_list(rig), CUTS, camera, roll, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", data),
                                    ("02.ctb", clips("_cm"))])
    boots = players(0)
    for size in (1, 2):
        players(size, boots)
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    joints["waist"]["s"] = [[1.0, 1.0, 1.0]] * FRAMES
    spin = kit.IDENTITY
    for f in range(FRAMES):
        dx, _, dz = sub3(ball(f), ball(max(0,f-1)))
        spin = mul3(spin, euler([dz*90/pi, 0, -dx*90/pi]))
        joints["waist"]["t"][f] = ball(f)
        joints["waist"]["r"][f] = spin
        joints["waist"]["s"][f] = kit.ball_impact_scale(f / 30.0, STEAL / 30.0, squash=1.62, stretch=1.42, hold=0.14, launch_dur=0.22, axis="z")
    animate("model/pac/bal_pac", "bal", 1, [(n+"_bl", a, b) for n,a,b in CUTS], list(joints.values()))
    return boots


def lettering():
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    banner = banners / f"mbv_c{SLOT}.png"
    plate = plates / f"mbd_c{SLOT:08d}.png"
    parts = [(190, (10, 70), (9, 36)), (122, (71, 150), (38, 74))]
    letters = [kit.cut_glyph(banners/f"mbv_c{i}.png", kit.BANNER_INK, *x) for i,x,_ in parts]
    menu = [kit.cut_glyph(plates/f"mbd_c{i:08d}.png", kit.PLATE_INK, *y) for i,_,y in parts]
    kit.banner_png(banner, banners/"mbv_c122.png", letters, [2])
    banner.with_suffix(".json").write_bytes((banners/"mbv_c122.json").read_bytes())
    kit.add_pack_entries(banners/"pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    kit.plate_png(plate, plates/"mbd_c00000122.png", menu, [2])
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        previous = f"    'mbd_c{SLOT-1:08d}.png',\n"
        assert previous in text
        path.write_text(text.replace(previous, previous + f"    '{plate.name}',\n"))


def footsteps(prefix):
    events = bytearray(prefix)
    events.extend((0xa0, 7))
    plants = [(0, 0), (8, 0), (18, 0), (27, 0)]
    plants.extend((f, 0) for f in range(CROSSING.start, DEFLECT) if f%10 == 8)
    for side, drop in DROP.items():
        plants.extend((f, side) for f in range(drop-26, PANELS.start-1, -6) if f in PANELS)
    previous = 0
    velocity = {0: 121, HERO: 110, PARTNER: 89}
    step_count = {0: 0, HERO: 0, PARTNER: 0}
    for f, side in sorted(plants):
        # The intro starts five video ticks after the cue. Each cut consumes two ticks.
        cut = next(i for i, (_, first, last) in enumerate(CUTS) if first <= f <= last)
        tick = round((2*f+5-2*cut)*96/60)
        note = (0x69, 0x6b)[step_count[side]%2]
        events.extend((0x92, tick-previous, 0xe8, 64-32*side))
        events.extend((velocity[side], note, 17))
        step_count[side] += 1
        previous = tick
    return events+bytes([0x92, 18, 0x98])


def paired_sound(source):
    start, length, waves, size = struct.unpack_from("<4I", source)
    sed = source[start:start+length]
    cue = struct.unpack_from("<H", sed, 64+2*335)[0]
    hdr_tpl = bytearray(sed[cue:cue+64])
    hdr_tpl[6], hdr_tpl[7] = 1, 1  # single-track 1-shot cue
    prefix = bytes.fromhex("01 00 00 00 e3 7c a8 1e 00 ac 00 e0 7f a0")
    eoc = sed[-16:]

    # 1-shot cues on 3D_007's real Killer Slide SWD instrument:
    # 1: cleat A, 2: cleat B, 3: leap whoosh, 4: turf slide skid, 5: scissor impact boom, 6: aerial launch whoosh
    specs = [
        (7, 0x69, 112, 18, 56),
        (7, 0x6b, 106, 18, 72),
        (6, 0x69, 124, 56, 64),
        (6, 0x6b, 122, 73, 64),
        (7, 0x60, 127, 81, 64),
        (6, 0x69, 98,  44, 64),
    ]
    count = len(specs) + 1
    cues = bytearray(sed[:64]) + bytearray((2 * count + 15) & ~15)
    struct.pack_into("<H", cues, 48, count)
    for idx, (octv, note, vel, dur, pan) in enumerate(specs, 1):
        struct.pack_into("<H", cues, 64 + 2 * idx, len(cues))
        header = bytearray(hdr_tpl)
        payload = prefix + bytes([octv, 0xe8, pan, vel, note, dur, 0x92, dur]) + b"\x98" * 4
        payload += b"\x98" * (-len(payload) % 4)
        struct.pack_into("<I", header, 60, len(payload))
        cues += header + payload + eoc
    struct.pack_into("<I", cues, 8, len(cues))
    instrument = bytearray(source[waves:waves+size])
    kgrp = instrument.find(b"kgrp")
    if kgrp > 0 and struct.unpack_from("<I", instrument, kgrp + 12)[0] >= 16:
        instrument[kgrp + 16 + 8 + 2] = 16
    for data, ext in [(cues, "SED"), (instrument, "SWD")]:
        data[32:48] = f"{BANK}.{ext}\0".encode().ljust(16, b"\xff")
    return struct.pack("<4I", 16, len(cues), 16+len(cues), size)+bytes(cues)+bytes(instrument)


def sound():
    kit.install_derived_bank(BANK, "3D_007", paired_sound)


def script():
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    "+c for c in commands)

    add("set &L1, op_4011(1, 0)", "set &L2, op_4011(2, 0)", f"set &L3, op_408b(L2, {SLOT}, 0)",
        "set &L5, op_4012(2)", "fade_out 1", f"op_304a {ACT}", "op_3047", f'load_se_bank 2, "{BANK}"',
        "if eq(op_4003(L1), 1) {", "    op_3074 5", "}")
    for i in (1, 2, 3):
        add(f"create_player L{i}, 0, {1 if i==1 else 2}", f"load_player_motion L{i}, 0",
            f"set_player_pos L{i}, 0, 0.0, 0.0, 0.0")
    add("load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0",
        "load_effect 0, 0, 4", "set_effect_mode 0, 4", "set_effect_pos 0, 128.0, 96.0, -150.0",
        "set_effect_scale 0, 8.0", 'play_effect_clip 0, "00", 1')
    for i in EFFECTS:
        add(f"load_effect {i}, {i}", f"set_effect_pos {i}, 0.0, -400.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L2", "op_3079", "nameplate_create 0, L2, L5", "nameplate_show 1",
        "setup_end &", f'set &L4, sub(op_4005("05_cm"), {FADE_TICKS+2})', "fade_in 1 &")
    for n, first, _ in CUTS:
        add("timeline 0 {", "    at_frame 0 {")
        for i, role in enumerate(("at_s0", "df_s0", "df_s1"), 1):
            add(f'        play_player_clip L{i}, 0, "{n}_{role}" &')
        add(f'        play_ball_clip 0, "{n}_bl" &')
        for slot, active in EFFECTS.items():
            if int(n) in active:
                add(f"        set_effect_pos {slot}, 0.0, 0.0, 0.0 &", f'        play_effect_clip {slot}, "{n}_ef", 2 &')
        add(f'        op_3048 "{n}_cm" &')
        if n == "01":
            add("        op_3071 0.0, 2000.0, 0.0, 0.0 &")
        if n == "02":
            add("        op_3071 0.0, 0.0, 0.0, 0.0 &", "        set_effect_pos 4, 0.0, -400.0, 0.0 &")
        add("    }")
        events = []
        if n == "00":
            events += [(2, "play_se 2, 1 &"), (16, "move_sprite 0, 128, 162, 18"),
                       (18, "play_se 2, 2 &"), (34, "play_se 2, 1 &")]
        elif n == "01":
            events += [(4, "play_se 2, 2 &"), (18, "play_se 2, 1 &"),
                       (34, "play_se 2, 2 &"), (48, "play_se 2, 1 &")]
        elif n == "02":
            events += [(8, "play_se 2, 3 &"), (max(10, 2*(DROP[HERO]-first)-2), "play_se 2, 4 &")]
        elif n == "03":
            events += [(2, "play_se 2, 3 &"), (6, "play_se 2, 4 &")]
        elif n == "04":
            events += [(2*(DEFLECT-first), "play_se 2, 4 &"),
                       (2*(STEAL-first), "play_se 2, 5 &"),
                       (2*(STEAL-first), "op_3077 1 &"),
                       (2*(STEAL-first)+2, "play_se 2, 6 &"),
                       (2*(STEAL-first)+2, "move_sprite 0, -104, 162, 12")]
        elif n == "05":
            events += [(4, "play_se 2, 6 &"), (24, "play_se 2, 4 &")]
        for tick, stmt in sorted(events, key=lambda x: x[0]):
            add(f"    at_frame {tick} {{", f"        {stmt}", "    }")
        if n == "05":
            add("    at_frame L4 {", f"        fade_out 1, {FADE_TICKS}", "    }")
        add("}")
    add("if eq(op_4013(), 1) {", "    play_se 0, 31 &", "}", "else 1 {", "    play_se 0, 32 &", "}",
        *(f"free_player L{i}, 0" for i in (1, 2, 3)), "free_ball 0", *(f"free_effect {i}" for i in (0, *EFFECTS)),
        "free_sprite 0", "nameplate_destroy", "switch op_401a() {", "    case 2, 1, 2, 8", "    op_304d L1, L2",
        "    break 2", "}", "op_304c")
    return "\n".join(lines)+"\n}\n"


def main():
    import cross_slide_art

    game = GameData()
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    boots = motion()
    cross_slide_art.build(sys.modules[__name__], boots)
    sound()
    lettering()
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    # Encounter resolution reads byte 1 as the base foul rate.
    commands[SLOT] = dict(commands[138], id=SLOT, name=NAME, actCode=ACT, tpCost=36, power=42,
                          stCost=commands[122]["stCost"],
                          description="[林/はやし]　ＴＰ３６　[２人/ふたり]\nディフェンス[技/わざ]")
    game.save_commands(commands)


if __name__ == "__main__":
    main()
