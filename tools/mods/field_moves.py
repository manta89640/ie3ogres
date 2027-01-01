"""Build the six field moves, their command plates and teachable manuals."""

import struct
from functools import cache
from itertools import pairwise
from math import acos, cos, pi, sin
from typing import ClassVar

import hissatsu_kit as kit
import zeal_beyond as beyond
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, lerp3, pulse, span
from nitro import author
from nitro.author import euler

# Name, animation, base command, element, TP, power, growth type, shop.
MOVES = {
    448: ("フルメタルパンチ", 109650, 474, 4, 54, 98, 201, 10),
    449: ("ゼアルロケット", 109640, 503, 3, 55, 95, 2, 10),
    450: ("ブレイン・フォース", 109630, 492, 1, 58, 102, 201, 13),
    465: ("ストップとデレイ", 109620, 499, 1, 44, 64, 201, 10),
    476: ("ゼアルシャドウ", 109610, 492, 2, 64, 108, 1, 13),
    504: ("ザ・トライデント", 109600, 492, 1, 59, 104, 201, 13),
}
GLYPHS = {
    "フ": (143, 0, 20, 0, 17),
    "ル": (120, 108, 130, 51, 65),
    "メ": (150, 0, 30, 0, 20),
    "タ": (150, 93, 114, 47, 56),
    "パンチ": (181, 84, 143, 44, 76),
    "ゼアル": (492, 0, 71, 0, 39),
    "ロケット": (175, 0, 82, 0, 42),
    "ブレイ": (260, 0, 64, 0, 36),
    "ン": (266, 46, 66, 23, 30),
    "・": (120, 30, 45, 20, 24),
    "フォ": (367, 0, 37, 0, 24),
    "ー": (189, 48, 65, 29, 37),
    "ス": (189, 80, 101, 44, 52),
    "ト": (175, 65, 82, 34, 42),
    "ップ": (173, 121, 156, 58, 77),
    "と": (126, 98, 120, 49, 60),
    "デ": (147, 0, 30, 0, 20),
    "レイ": (455, 99, 140, 49, 67),
    "シャドウ": (455, 0, 85, 0, 43),
    "ザ・": (120, 0, 45, 0, 24),
    "トライ": (167, 95, 143, 50, 71),
}


PUNCH_PLATE = ((172, 9, 26), (443, 17, 26), (167, 30, 36), (172, 17, 25), (170, 52, 77))


def lettering(slot, name, *, chain=False, banner_gap=2):
    banners = DATA / "pic3d/script/mbv_c"
    plates = DATA / "pic2d/cmd/mbd_c"
    banner = banners / f"mbv_c{slot}.png"
    plate = plates / f"mbd_c{slot:08d}.png"
    large, small = [], []
    while name:
        key = max((s for s in GLYPHS if name.startswith(s)), key=len)
        name = name[len(key) :]
        source, x, y, a, b = GLYPHS[key]
        large.append(kit.cut_glyph(banners / f"mbv_c{source}.png", kit.BANNER_INK, x, y))
        small.append(kit.cut_glyph(plates / f"mbd_c{source:08d}.png", kit.PLATE_INK, a, b))
    kit.banner_png(banner, banners / "mbv_c189.png", large, [banner_gap] * len(large))
    banner.with_suffix(".json").write_bytes((banners / "mbv_c189.json").read_bytes())
    kit.add_pack_entries(banners / "pack.json", [{"name": f"mbv_c{slot}.pac_", "file": banner.name}])
    if slot == 448:
        small = [
            kit.cut_glyph(plates / f"mbd_c{source:08d}.png", kit.PLATE_INK, left, right)
            for source, left, right in PUNCH_PLATE
        ]
    mark = kit.cut_glyph(plates / "mbd_c00000143.png", {13}, 75, 95) if chain else None
    kit.plate_png(plate, plates / "mbd_c00000189.png", small, [1] * len(small), mark=mark)
    path = plates / "meson.build"
    text = path.read_text()
    if plate.name not in text:
        anchor = next(line for line in reversed(text.splitlines()) if line.strip().startswith("'mbd_c"))
        path.write_text(text.replace(anchor, anchor + f"\n    '{plate.name}',"))


def install():
    import field_sfx
    from great_valley import items
    from midgame_shops import SHOP

    field_sfx.install()
    game = GameData()
    commands = game.load_commands()
    prices = game.doc("command_price.json")
    shops = game.logic / "shop.dat"
    sort = game.logic / "itemsortlist.dat"
    stock = bytearray(shops.read_bytes())
    order = [x for (x,) in struct.iter_unpack("<H", sort.read_bytes())]
    manuals = {}
    for item, (slot, (name, act, base, element, cost, power, growth, shop)) in enumerate(MOVES.items(), 867):
        old = commands[slot]
        if old["actCode"] != act and any(old[k] for k in ("name", "category", "actCode")):
            raise ValueError(f"Occupied command {slot}")
        desc = commands[base]["description"]
        attr = ("", "[風/かぜ]", "[林/はやし]", "[火/ひ]", "[山/やま]")[element]
        tp = str(cost).translate(str.maketrans("0123456789", "０１２３４５６７８９"))
        desc = attr + "　ＴＰ" + tp + desc.split("ＴＰ")[1][2:]
        if slot == 448:
            desc = desc.replace("キャッチ", "パンチング")
        if slot == 449:
            desc = desc.split("\n")[0] + "\nシャドウかビヨンド必須"
        commands[slot] = dict(
            commands[base],
            id=slot,
            name=name,
            actCode=act,
            actCodeAlt=0,
            element=element,
            catchType=1 if slot == 448 else commands[base]["catchType"],
            tpCost=cost,
            power=power,
            growthType=growth,
            description=desc,
        )
        if slot == 450:
            commands[slot].update(
                partnerCount=1,
                partner1Param=23,
                partner1Value=1,
                description=desc.replace("[１人/ひとり]", "[２人/ふたり]"),
            )
        lettering(slot, name, banner_gap=1 if slot == 448 else 2)
        manuals[item] = slot
        prices["entries"][item] = {"itemType": 15, "buyPrice": slot, "sellPrice": 10000}
        row = list(SHOP.unpack_from(stock, shop * SHOP.size))
        if item not in row:
            assert row[-2:] == [0, 0]
            row[row.index(0)] = item
            SHOP.pack_into(stock, shop * SHOP.size, *row)
        if item not in order:
            order.insert(order.index(862 if shop == 10 else 863) + 1, item)
    game.save_commands(commands)
    items(GameData(), manuals)
    game.write("command_price.json", prices)
    shops.write_bytes(stock)
    sort.write_bytes(struct.pack(f"<{len(order)}H", *order))


@cache
def rig(size):
    return kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")


@cache
def stock(act, size):
    path = f"model/char/pcm/pcm{act}0{size}.pac/02.nsbca"
    keys = kit.api.motion_json(path)["anims"][0]["joints"]
    return {n["name"]: {c: joint[c] or [n[c]] for c in "tr"} for n, joint in zip(rig(size), keys)}


def pose(joints, size, frame, act, key, center, weight=1, yaw=0):
    source = stock(act, size)
    for name, joint in joints.items():
        for channel, blend in (("t", lerp3), ("r", kit.blend_rotation)):
            values = source[name][channel]
            lo = min(int(key), len(values) - 1)
            target = blend(values[lo], values[min(lo + 1, len(values) - 1)], key - int(key))
            if name == "root":
                target = [0] * 3 if channel == "t" else kit.yaw(yaw)
            if name == "waist" and channel == "t":
                target = center
            joint[channel][frame] = blend(joint[channel][frame], target, weight)


def swing_arm(joints, start, end):
    for name, joint in joints.items():
        if not name.startswith("arm"):
            continue
        keys = joint["r"]
        begin = keys[start]
        delta = author.mul3(kit.transpose(begin), keys[end])
        axis = kit.unit([delta[5] - delta[7], delta[6] - delta[2], delta[1] - delta[3]])
        turn = acos(max(-1, min(1, (sum(delta[::4]) - 1) / 2)))
        if turn < 0.02:
            continue
        for f in range(start + 1, end):
            angle = turn * kit.smooth(span(f, start, end))

            def rotate(vector, angle=angle, axis=axis):
                tangent = kit.cross(axis, vector)
                return kit.add3(
                    vector,
                    kit.add3(kit.scale3(tangent, sin(angle)), kit.scale3(kit.cross(axis, tangent), 1 - cos(angle))),
                )

            keys[f] = [x for k in (0, 3, 6) for x in rotate(begin[k : k + 3])]


def blend_transition(joints, prefix, start, end):
    for name, joint in joints.items():
        if not name.startswith(prefix):
            continue
        keys = joint["r"]
        for _ in range(3):
            keys[start:end] = [
                kit.blend_rotation(keys[f], kit.blend_rotation(keys[f - 1], keys[f + 1], 0.5), 0.57)
                for f in range(start, end)
            ]


def body(size, frames):
    return {n["name"]: {c: [n[c]] * frames for c in "tr"} for n in rig(size)}


def foot(joints, side, frame):
    return kit.world_point(joints, ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"], frame, [0, -1, 2])


def save_script(act, text):
    store = Store()
    (store.save if act in store.codes() else store.create)(act, text)


class Move:
    frame_ticks = 2
    hide_stage = False
    sky_cuts = ()
    bank = beyond.BANK
    cast = (("L1", 0, "_at_s0"),)
    speedlines = ()
    events = ()
    effect_offsets: ClassVar = {}
    player_cuts: ClassVar = {}
    hide = 999

    def __init__(self, slot, starts):
        self.slot, self.act = slot, MOVES[slot][1]
        self.CUTS = [(f"{i:02}", a, b - 1) for i, (a, b) in enumerate(pairwise(starts))]
        self.FRAMES = starts[-1]

    def pack(self, folder, prefix, slot, files):
        code = self.act * 100 + slot
        name = f"{prefix}{code}.pac"
        kit.write_pac(DATA / folder / name, files)
        kit.add_pack_entries(DATA / folder / "pack.json", [{"code": code, "file": name}])

    def clips(self, suffix):
        return [(n + suffix, a, b) for n, a, b in self.CUTS]

    def animate(self, folder, prefix, slot, clips, joints):
        data = author.build_nsbca(prefix, len(joints[0]["t"]), joints)
        self.pack(
            folder,
            prefix,
            slot,
            [
                ("00.bin", b""),
                ("01.ctb", kit.clip_table(clips, 1 / self.frame_ticks)),
                ("02.nsbca", data),
                ("03.bin", b""),
                ("04.bin", b""),
                ("05.bin", b""),
            ],
        )

    def motion(self):
        path = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
        data = kit.camera_nsbca(kit.node_list(path), self.CUTS, self.camera, self.roll, orient_eye=True)
        self.pack(
            "model/pac/cmr",
            "cmr",
            0,
            [
                ("00.nsbmd", (DATA / path).read_bytes()),
                ("01.nsbca", data),
                ("02.ctb", kit.clip_table(self.clips("_cm"), 1 / self.frame_ticks)),
            ],
        )
        for size in range(3):
            clips, tracks = [], []
            offset = 0
            for i, (actor, _, suffix) in enumerate(self.cast):
                rig_data = self.player(size, i)
                if not tracks:
                    tracks = [{c: [] for c in joint} for joint in rig_data.values()]
                for n, a, b in self.CUTS:
                    if actor in self.player_cuts and int(n) not in self.player_cuts[actor]:
                        continue
                    clips.append((n + suffix, offset, offset + b - a))
                    for track, extra in zip(tracks, rig_data.values(), strict=True):
                        for c in track:
                            track[c].extend(extra[c][a:b + 1])
                    offset += b - a + 1
            self.animate("model/char/pcm", "pcm", size, clips, tracks)
        nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
        ball = {n["name"]: {"t": [n["t"]] * self.FRAMES, "r": [n["r"]] * self.FRAMES} for n in nodes}
        ball["add"]["s"] = []
        for f in range(self.FRAMES):
            ball["waist"]["t"][f] = self.ball(f)
            ball["waist"]["r"][f] = self.ball_rotation(f)
            ball["add"]["s"].append(self.ball_scale(f))
        self.animate("model/pac/bal_pac", "bal", 1, self.clips("_bl"), list(ball.values()))

    def ball_rotation(self, f):
        if self.slot in (449, 465) and f < self.hit:
            dx, _, dz = kit.sub3(self.ball(f), self.ball(self.hit))
            return euler([dz * 90 / pi, 0, -dx * 90 / pi])
        wind = min(f - self.hit, 0)
        flight = max(f - self.release - 3, 0)
        return euler([22 * wind + 51 * flight, 3 * (wind + flight), 0])

    def ball_scale(self, f):
        crush = pulse(f, self.hit, 1, 5)
        return [1 + 0.32 * crush, 1 + 0.32 * crush, 1 - 0.56 * crush + 1.6 * pulse(f, self.release + 3, 3, 14)]

    @kit.gate_draws
    def script(self, *, chain=False):
        banner_y = 135 if chain else 162
        lines = ["function 1, 4097 {"]

        def add(*commands):
            lines.extend("    " + c for c in commands)

        dribble = any(suffix.startswith("_df") for _, _, suffix in self.cast)
        paired_dribble = dribble and any(suffix == "_at_s1" for _, _, suffix in self.cast)
        if paired_dribble:
            add(
                "set &L1, op_4011(1, 0)",
                "set &L3, op_4011(2, 0)",
                "set &L4, op_4012(1)",
                f"set &L2, op_408b(L1, {self.slot}, 0)",
            )
        elif dribble:
            add(
                "set &L1, op_4011(1, 0)",
                "set &L2, op_4011(2, 0)",
                "set &L4, op_4012(1)",
                "if eq(op_4003(L1), 1) {",
                "    set &L3, op_400e(L2, 0, 2)",
                "}",
                "else 1 {",
                "    set &L3, op_400e(L2, 0, 1)",
                "}",
            )
        else:
            add("set &L1, op_4009()", "set &L4, op_400b()")
            for index, (actor, _, _) in enumerate(self.cast[1:]):
                add(f"set &{actor}, op_408b(L1, {self.slot}, {index})")
        add(
            "fade_out 1",
            f"op_304a {self.act}",
            "op_3047",
            f'load_se_bank 2, "{self.bank}"',
            "if eq(op_4003(L1), 2) {",
            "    op_3074 5",
            "}",
        )
        for actor, index, _ in self.cast:
            add(
                f"create_player {actor}, {index}, 1",
                f"load_player_motion {actor}, {index}",
                f"set_player_pos {actor}, {index}, 0.0, 0.0, 0.0",
            )
        add(
            "wait_chars_loaded &",
            "load_ball 0, 1",
            "load_ball_motion 0",
            "set_ball_pos 0, 0.0, 0.0, 0.0",
            "load_effect 0, 0, 4",
            "set_effect_mode 0, 0",
            "set_effect_pos 0, 128.0, 96.0, -150.0",
            "set_effect_scale 0, 8.0",
            'play_effect_clip 0, "00", 1',
        )
        for i in self.EFFECTS:
            add(f"load_effect {i}, {i}", f"set_effect_pos {i}, 0.0, -500.0, 0.0")
        add(
            "setup_begin &",
            f'load_sprite 0, "mbv_c{self.slot}"',
            f"set_sprite_pos 0, 360, {banner_y}",
            "show_sprite 0, 1",
        )
        if chain:
            add('load_sprite 1, "mbv_c003"', "set_sprite_pos 1, 256, 157", "show_sprite 1, 1")
        add(
            "op_3087 0, 50, 0",
            "op_3078 L1",
            "op_3079",
            "nameplate_create 0, L1, L4",
            "nameplate_show 1",
            "setup_end &",
            f'set &L5, sub(op_4005("{self.CUTS[-1][0]}_cm"), 10)',
            "fade_in 1 &",
        )
        sound = {s[0]: i for i, s in enumerate(self.sounds, 1)}
        events = [(f, f"play_se 2, {sound[c]} &") for f, c in self.cues] + list(self.events)

        def slide_start(key, duration):
            first, last = next((a, b) for _, a, b in self.CUTS if a <= key <= b)
            if key + duration / self.frame_ticks <= last:
                return key
            if first <= self.release <= key and self.release + duration / self.frame_ticks > last:
                return last + 1
            return max(first, last - duration // self.frame_ticks - 1)

        exit_key = slide_start(self.release + 5, 14)
        events.extend(
            [
                (slide_start(self.banner, 16), f"move_sprite 0, 128, {banner_y}, 16 &"),
                (exit_key, f"move_sprite 0, -104, {banner_y}, 14 &"),
                (self.hit, f"op_3077 {1 if dribble else 3} &"),
            ]
        )
        if chain:
            events.append((self.banner + 4, "move_sprite 1, 48, 157, 10 &"))
            events.append((exit_key, "move_sprite 1, -160, 157, 14 &"))
        for n, first, last in self.CUTS:
            add("timeline 0 {", "    at_frame 0 {")
            if (int(n) in self.sky_cuts) != (int(n)-1 in self.sky_cuts):
                sky = int(n) in self.sky_cuts
                add(f"        op_3071 0.0, {2000 if sky else 0}.0, 0.0, 0.0 &",
                    f"        op_3081 0, {int(not sky)} &")
                for actor, index, _ in self.cast:
                    add(f"        op_3083 {actor}, {index}, {int(not sky)} &")
            if self.hide_stage and first == 0:
                add("        op_3071 0.0, 2000.0, 0.0, 0.0 &")
                for actor, index, _ in self.cast:
                    add(f"        op_3083 {actor}, {index}, 0 &")
            for actor, index, suffix in self.cast:
                active = self.player_cuts.get(actor)
                if first >= self.hide or (active is not None and int(n) not in active):
                    add(f"        set_player_pos {actor}, {index}, 0.0, -500.0, 0.0 &")
                else:
                    if active is not None and first and int(n) - 1 not in active:
                        add(f"        set_player_pos {actor}, {index}, 0.0, 0.0, 0.0 &")
                    add(f'        play_player_clip {actor}, {index}, "{n}{suffix}" &')
            add(
                f'        play_ball_clip 0, "{n}_bl" &',
                f"        set_effect_mode 0, {4 if int(n) in self.speedlines else 0} &",
            )
            for i, cuts in self.EFFECTS.items():
                active = int(n) in cuts
                z = self.effect_offsets.get((i, int(n)), 0)
                add(f"        set_effect_pos {i}, 0.0, {0 if active else -500}.0, {z}.0 &")
                if active:
                    add(f'        play_effect_clip {i}, "{n}_ef", 2 &')
            add(f'        op_3048 "{n}_cm" &', "    }")
            for f, cmd in sorted(events):
                if first <= f <= last:
                    tick = round(self.frame_ticks * (f - first))
                    add(
                        f"    at_frame {tick if cmd.startswith('op_3077') else max(1, tick)} {{",
                        "        " + cmd,
                        "    }",
                    )
            if last == self.FRAMES - 1:
                add("    at_frame L5 {", "        fade_out 1", "    }")
            add("}")
        if dribble:
            add("if eq(op_4013(), 1) {", "    play_se 0, 31 &", "}", "else 1 {", "    play_se 0, 32 &", "}")
        add(
            *(f"free_player {actor}, {index}" for actor, index, _ in self.cast),
            "free_ball 0",
            "free_effect 0",
            *(f"free_effect {i}" for i in self.EFFECTS),
            "free_sprite 0",
            *(["free_sprite 1"] if chain else []),
            "nameplate_destroy",
        )
        if dribble:
            opponent = "L3" if paired_dribble else "L2"
            add("switch op_401a() {", "    case 2, 1, 2, 8", f"    op_304d L1, {opponent}", "    break 2", "}")
        if self.hide_stage:
            add("op_3071 0.0, 0.0, 0.0, 0.0 &")
        add("op_304c")
        return "\n".join(lines) + "\n}\n"

    def build(self):
        self.motion()
        self.art()
        save_script(self.act, self.script())


def run(joints, size, f, phase, x, z, reverse=False):
    key = 71 + phase % 20 * 0.5
    lo = int(key)
    p = stock(102600, size)["waist"]["t"]
    center = lerp3(p[lo], p[lo + 1], key - lo)
    pose(joints, size, f, 102600, key, center, yaw=180 if reverse else 0)
    joints["root"]["t"][f] = [x, 0, z]


def control(phase, x, z):
    u = (phase + 2) % 20 / 20
    return [x - 1.24, 2 + 0.52 * sin(pi * u), z + 9.2 + 3.6 * sin(pi * u)]


def ground_kick(joints, size, f, wind, hit, release, weight=1, pass_ball=False):
    load = kit.smooth(span(f, wind, hit - 6))
    swing = span(f, hit - 6, hit) ** 2.3
    follow = kit.ease_out(span(f, release, release + 12))
    key = 33 + 3 * load + 4 * swing + 5 * follow
    height = rig(size)[2]["t"][1] - 1.4
    center = [0.8 * load, height - 0.8 * load + 0.5 * follow, -1.1 * load + 0.6 * follow]
    pose(joints, size, f, 100930, key, center, weight)

    def turn(name, angles):
        track = joints[name]["r"]
        track[f] = kit.blend_rotation(track[f], euler(angles), weight)

    twist = -29 * load + 38 * swing + 22 * follow
    turn("waist", [8 + 6 * load - 20 * swing, twist, 8 * load + 7 * follow])
    turn("chest", [4 - 9 * swing, -twist * 0.6, 5 + 6 * load])
    turn("head", [10 - 23 * follow, -twist * 0.4, -9 * load])
    turn("arm1L", [0, -42 * load + 87 * swing, -39 + 31 * load - 21 * follow])
    turn("arm1R", [0, -55 * load + 101 * swing, 46 - 23 * load])
    turn("arm2L", [0, -25, -13 * load])
    turn("arm2R", [0, 47, 11 * load])
    left = [2.7, 1.78, 0]
    back = [-5, 3 + 2 * load, -2 - 4 * load] if pass_ball else [-3.1, 3 + 8 * load, -3 - 5 * load]
    toe = beyond.TOE_LENGTH[size]
    right = lerp3(back, [-1.8, 2.25, 6.5 - toe], swing)
    right = lerp3(right, [0.4, 7, 7] if pass_ball else [2.6, 13, 8], follow)
    angle = euler([23 * load * (1 - swing) - 28 * follow, 5 * follow, 0])
    kit.place_foot(joints, "L", f, left, weight, kit.yaw(13))
    kit.place_foot(joints, "R", f, right, weight, angle)


if __name__ == "__main__":
    from field_shots import BrainForce, Trident, ZealRocket, ZealShadow
    from full_metal_punch import FullMetalPunch
    from stop_delay import StopDelay

    install()
    for move in (FullMetalPunch, ZealRocket, BrainForce, StopDelay, ZealShadow, Trident):
        move().build()
