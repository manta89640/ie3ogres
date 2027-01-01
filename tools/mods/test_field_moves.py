"""Check packed move resources, player contact, visibility and shop access."""

import re
import struct
import zlib
from itertools import pairwise
from math import dist

import hissatsu_kit as kit
import ultima_hand as keeper
from effects import nsbma
from field_moves import DATA, MOVES, GameData, foot, rig
from field_sfx import (
    BRAIN,
    BRAIN_BANK,
    CLOCK,
    CLOCK_BANK,
    METAL,
    METAL_BANK,
    TRIDENT,
    TRIDENT_BANK,
    metal_cues,
    trident_cues,
)
from field_shots import BrainForce, Trident, ZealRocket, ZealShadow
from full_metal_punch import broken_plates, dive, knuckles, mount
from great_valley import MANUAL_ICONS, ieutil
from nitro import nsbmd
from nitro.author import ctb
from stop_delay import StopDelay
from test_custom_move_staging import clips, joints
from zeal_beyond import TOE_LENGTH


def test_manuals():
    logic = kit.ROOT / "build/files/data_iz/logic"
    stock = list(struct.iter_unpack("<32H", (logic / "shop.dat").read_bytes()))
    order = [item for (item,) in struct.iter_unpack("<H", (logic / "itemsortlist.dat").read_bytes())]
    commands = GameData().load_commands()
    prices = (logic / "command_price.dat").read_bytes()
    items = (logic / "item.dat").read_bytes()
    descriptions = (logic / "item.STR").read_bytes()
    for item, (slot, (name, act, base, element, cost, power, growth, shop)) in enumerate(MOVES.items(), 867):
        command = commands[slot]
        assert (command["name"], command["actCode"], command["element"], command["tpCost"], command["power"]) == (
            name,
            act,
            element,
            cost,
            power,
        )
        assert command["growthType"] == growth
        assert command["category"] == commands[base]["category"]
        tp = str(cost).translate(str.maketrans("0123456789", "０１２３４５６７８９"))
        assert command["description"].startswith(("[風/かぜ]", "[林/はやし]", "[火/ひ]", "[山/やま]")[element - 1] + "　ＴＰ" + tp)
        assert command["flags"] == int(slot == 449)
        if slot == 450:
            assert (command["partnerCount"], command["partner1Param"], command["partner1Value"]) == (1, 23, 1)
            assert "[２人/ふたり]" in command["description"]
        if slot == 448:
            plate = DATA / "pic2d/cmd/mbd_c/mbd_c00000448.png"
            rows = kit.read_png(plate)[2]
            columns = [x for glyph in kit.ink_components(rows, kit.PLATE_INK) for x, y in glyph]
            assert min(columns) == 9 and max(columns) <= 77
            assert command["catchType"] == 1 and "パンチング" in command["description"]
        assert item in stock[shop][: stock[shop].index(0)] and order.count(item) == 1
        record = ieutil.decrypt_dat(items[item * 44 : item * 44 + 44], 44)
        assert record[:29].rstrip(b"\0").decode("cp932") == name
        assert struct.unpack_from("<BHHH", record, 29) == (15, slot, 10000, MANUAL_ICONS[command["category"]])
        start = int.from_bytes(record[42:], "little") * 32
        manual = descriptions[start : start + 32].split(b"\0", 1)[0].decode("cp932")
        players = "１２３"[command["partnerCount"]]
        if slot == 449:
            assert manual == f"ＴＰ{tp}\nシャドウかビヨンド必須"
            assert command["description"].endswith("\nシャドウかビヨンド必須")
            assert command["partnerCount"] == 0
        else:
            assert manual == f"{'　風林火山'[element]}　ＴＰ{tp}　{players}人の秘伝書"
        assert struct.unpack_from("<IHH", prices, item * 8) == (15, slot, 10000)


def segment_gap(a, b, c, d):
    u, v, w = kit.sub3(b, a), kit.sub3(d, c), kit.sub3(a, c)
    uu, uv, vv = kit.dot(u, u), kit.dot(u, v), kit.dot(v, v)
    uw, vw = kit.dot(u, w), kit.dot(v, w)
    det = uu * vv - uv * uv
    s = kit.clamp01((uv * vw - vv * uw) / det) if det > 1e-8 else 0
    t = kit.clamp01((uv * s + vw) / vv)
    s = kit.clamp01((uv * t - uw) / uu)
    return dist(kit.lerp3(a, b, s), kit.lerp3(c, d, t))


def leg_gaps(player, f):
    left, right = [
        [kit.world_point(player, [f"leg{i}{side}" for i in range(part, 0, -1)], f) for part in (1, 2, 3)]
        for side in ("L", "R")
    ]
    gap = min(segment_gap(a, b, c, d) for a, b in pairwise(left) for c, d in pairwise(right))
    lateral = kit.unit(kit.sub3(left[0], right[0]))
    return gap, *(kit.dot(kit.sub3(left[i], right[i]), lateral) for i in (1, 2))


def check_motion(player, frames, offset=0):
    end = offset + frames
    for name, joint in player.items():
        if name.startswith(("leg", "arm")):
            angles = joint["r"][offset:end]
            if name.startswith("leg2"):
                assert min(key[5] for key in angles) >= -0.001, (name, offset, "reversed knee")
            assert max(dist(a, b) for a, b in pairwise(angles)) < 2.0, (name, offset)
    for f in range(offset, end):
        gap, knees, ankles = leg_gaps(player, f)
        assert gap > 1.5 and min(knees, ankles) > 0, (f, gap, knees, ankles)


def test_shots():
    for m in (ZealRocket(), BrainForce(), ZealShadow(), Trident(), StopDelay()):
        tracks = joints(DATA / f"model/pac/bal_pac/bal{m.act}01.pac/02.nsbca")
        ball = tracks[2]["t"]
        spin = tracks[2]["r"]
        shape = tracks[3]["s"]
        assert all(dist(spin[m.hit], spin[f]) < 0.005 for f in range(m.hit, m.release + 1))
        if not isinstance(m, StopDelay):
            assert min(z / x for x, y, z in shape[m.hit : m.release + 1]) < 0.65
            assert max(z / x for x, y, z in shape[m.release : m.release + 6] if x > 0) > 1.5
        assert len(ball) == m.FRAMES
        if isinstance(m, (ZealRocket, StopDelay)):
            assert all(
                dist(spin[f], spin[f - 1]) < 0.005 for f in range(1, m.hit) if dist(ball[f], ball[f - 1]) < 0.001
            )
        for i, cuts in m.EFFECTS.items():
            folder = DATA / f"effect3d/eff/eff{m.act}{i:02}.pac"
            assert set(clips(folder / "02.ctb")) == {f"{cut:02}_ef" for cut in cuts}
        for size in range(3):
            folder = DATA / f"model/char/pcm/pcm{m.act}0{size}.pac"
            keys = joints(folder / "02.nsbca")
            player = {n["name"]: j for n, j in zip(rig(size), keys, strict=True)}
            for actor in range(len(m.cast)):
                check_motion(player, min(m.FRAMES, m.hide), actor * m.FRAMES)
            assert len(clips(folder / "01.ctb")) == len(m.cast) * len(m.CUTS)
            side = getattr(m, "side", "R")
            chain = ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"]
            ground = isinstance(m, (ZealRocket, StopDelay))
            point = [0, 0, TOE_LENGTH[size]] if ground else [0, -1, 2]
            if isinstance(m, Trident):
                point = m.contact_points[size]
                scales = player["root"]["s"]
                assert scales[22][0] < 1.15 and scales[45][0] > 3.59
                assert max(dist(m.camera(f)[0], m.camera(22)[0]) for f in range(22, 48)) < 24
                lead = ["leg3L", "leg2L", "leg1L", "waist"]
                step = [kit.world_point(player, lead, f) for f in range(48, 64)]
                assert step[-1][2] > step[0][2] + 2.5
                assert all(b[2] >= a[2] - 0.01 for a, b in pairwise(step))
                assert 1.5 < max(p[1] for p in step) - step[0][1] < 3.2
                for f in range(48, 68):
                    assert dist(kit.world_point(player, chain[:-1], f), [-2.85, 1.78, -1.25]) < 0.01, (size, f)
                for f in range(63, m.hit + 1):
                    assert dist(kit.world_point(player, lead, f), m.plant) < 0.01, (size, f)
                for f in range(63, 75):
                    for sole in (point, [0, -1.7, 2]):
                        assert kit.world_point(player, chain, f, sole)[1] >= -0.01, (m.slot, size, f, sole)
            toe = kit.world_point(player, chain, m.hit, point)
            if isinstance(m, Trident):
                root = player["root"]["t"][m.hit]
                toe = kit.add3(root, kit.scale3(kit.sub3(toe, root), m.size))
            radius = 4.5 if isinstance(m, Trident) else 2
            assert abs(dist(toe, ball[m.hit]) - radius) < 0.5, (m.slot, size, toe, ball[m.hit])
            swing = [kit.world_point(player, chain, f, point) for f in range(m.hit - 6, m.hit + 1)]
            assert max(dist(a, b) for a, b in pairwise(swing)) > 4, (m.slot, size)
            assert dist(swing[-5], swing[-1]) > 8, (m.slot, size, swing)
            follow = [kit.world_point(player, chain, f, point) for f in (m.release, m.release + 6)]
            assert dist(*follow) > 1, (m.slot, size, follow)
            if isinstance(m, BrainForce):
                headers = [f for f in range(1, m.hit) if ball[f - 1][1] > ball[f][1] < ball[f + 1][1]]
                assert headers == [m.header]
                neck = kit.world_point(player, ["head", "chest", "waist", "root"], m.header + m.FRAMES)
                assert abs(dist(neck, ball[m.header]) - 6.15) < 0.1
                assert shape[m.header][1] < 0.75
                assert dist(ball[m.header], ball[m.hit]) > 45
                assert dist(player["root"]["t"][56], player["root"]["t"][56 + m.FRAMES]) > 35
            if isinstance(m, ZealShadow):
                hip = kit.world_point(player, ["waist", "root"], m.hit)
                neck = kit.world_point(player, ["head", "chest", "waist", "root"], m.hit)
                assert kit.unit(kit.sub3(neck, hip))[1] < -0.25
            if isinstance(m, ZealRocket):
                heel = kit.world_point(player, chain, m.heel, [0, -0.5, -0.7])
                assert abs(dist(heel, ball[m.heel]) - 2) < 0.25
                assert ball[m.heel + 4][1] > ball[m.heel][1] + 3
                assert ball[m.heel + 4][2] < ball[m.heel][2] - 1
                assert max(y for x, y, z in player["waist"]["t"][: m.hide]) < 17
                assert max(y for x, y, z in ball) > 150 and ball[-1][1] < 25 and ball[-1][1] < ball[-2][1]
            if isinstance(m, StopDelay):
                assert all(ball[f][1] < 0 for f in range(m.vanish + 1, m.return_ball - 1))
                assert ball[m.return_ball][1] >= 2
                assert len(keys[0]["t"]) == 3 * m.FRAMES
                defender = keys[0]["t"][m.FRAMES : 2 * m.FRAMES]
                assert defender[55:93] == [defender[55]] * 38
                assert keys[0]["t"][55][2] < defender[55][2] < keys[0]["t"][93][2]
                other = keys[0]["t"][2 * m.FRAMES :]
                assert keys[0]["t"][m.vanish][2] < other[m.vanish][2] < keys[0]["t"][m.return_ball][2]
                assert m.return_ball - m.vanish >= 50
                assert other[200][0] < other[190][0] - 4
                assert other[210][2] > other[200][2] + 6
                facing = player["root"]["r"][2 * m.FRAMES :]
                assert facing[188][8] < -0.9 and facing[207][8] > 0.85


def test_flight():
    effects = DATA / "effect3d/eff"
    shadow = ZealShadow()
    folder = effects / "eff10961001.pac"
    layer = joints(folder / "03.nsbca")[1]
    materials = nsbma.decode((folder / "04.nsbma").read_bytes())["anims"][0]["materials"]
    tint = next(row["alpha"]["data"] for row in materials if row["name"] == "redSky")
    for f in range(shadow.FRAMES):
        eye, aim = shadow.camera(f)
        offset = kit.sub3(kit.scale3(layer["t"][2 * f], 32), eye)
        assert kit.dot(kit.unit(offset), kit.unit(kit.sub3(aim, eye))) > 0.999
        assert 8 < dist([0, 0, 0], offset) < min(layer["s"][2 * f]) / 2
    assert min(tint[2 * shadow.hit :]) >= 14
    path = joints(DATA / "model/pac/bal_pac/bal10961001.pac/02.nsbca")[2]["t"]
    assert path[shadow.slam - 1][1] > path[shadow.slam][1] + 5
    assert max(p[1] for p in path[shadow.slam :]) < 5
    assert path[-1][2] - path[shadow.slam][2] > 320
    assert all(b[2] > a[2] for a, b in pairwise(path[shadow.slam :]))

    night = joints(effects / "eff10963001.pac/03.nsbca")[1]
    pair = BrainForce()
    for f in range(13, 106):
        eye, aim = pair.camera(f)
        offset = kit.sub3(kit.scale3(night["t"][f], 32), eye)
        assert kit.dot(kit.unit(offset), kit.unit(kit.sub3(aim, eye))) > 0.999
        assert 11.9 < dist(offset, [0, 0, 0]) < 12.1
        assert min(night["s"][f][:2]) > 20
    folder = effects / "eff10960002.pac"
    spear = joints(folder / "03.nsbca")[1]
    start = clips(folder / "02.ctb")["05_ef"][0]
    assert 32 * (spear["t"][start + 10][2] - spear["t"][start][2]) > 95
    assert dist(spear["r"][start + 11], spear["r"][start + 18]) > 2
    wake = effects / "eff10960003.pac"
    parts = kit.node_list("effect3d/eff/eff10960003.pac/01.nsbmd")
    tracks = {node["name"]: track for node, track in zip(parts, joints(wake / "03.nsbca"), strict=True)}
    first = clips(wake / "02.ctb")["06_ef"][0]
    flight = clips(folder / "02.ctb")["06_ef"][0]
    for name in ("curl0", "mist0"):
        depths = [
            32 * (a[2] - b[2])
            for a, b in zip(spear["t"][flight : flight + 24], tracks[name]["t"][first : first + 24], strict=True)
        ]
        assert max(depths) - min(depths) > 40, name


def test_spear_clearance():
    move = Trident()
    for slot in (2, 3):
        folder = DATA / f"effect3d/eff/eff1096000{slot}.pac"
        mesh = nsbmd.parse((folder / "01.nsbmd").read_bytes())["models"][0]
        tracks = joints(folder / "03.nsbca")
        materials = nsbma.decode((folder / "04.nsbma").read_bytes())["anims"][0]["materials"]
        start = clips(folder / "02.ctb")["05_ef"][0]
        for draw in nsbmd.run_sbc(mesh)[2]:
            name = mesh["nodes"][draw["node"]]["name"]
            if name == "fork":
                continue
            track = tracks[draw["node"]]
            alpha = materials[draw["material"]]["alpha"]["data"]
            shape = mesh["shapes"][draw["shape"]]
            tris = nsbmd.run_display_list(shape["dl"], mesh["posScale"], draw["slot"])
            vertices = {v[0] for triangle in tris for v in triangle}
            for f in range(move.release + 1, move.FRAMES):
                key = start + f - move.release
                if not alpha[key]:
                    continue
                axis = kit.unit(kit.sub3(move.spear(f + 1), move.spear(f - 1)))
                local = kit.apply3(axis, kit.transpose(track["r"][key]))
                scaled = [a * b for a, b in zip(local, track["s"][key], strict=True)]
                center = kit.sub3(kit.scale3(track["t"][key], 32), move.spear(f))
                front = kit.dot(center, axis) + 32 * max(kit.dot(p, scaled) for p in vertices)
                limit = 14 * tracks[1]["s"][key][1] if slot == 2 else 0
                assert front <= limit, (name, f, front, limit)


def test_gauntlet():
    keeper._compute_ref_hand_tracks(dive(0))
    hand = joints(DATA / "effect3d/eff/eff10965001.pac/03.nsbca")
    cuff = hand[1]
    vertices = {}
    for size in range(3):
        folder = DATA / f"model/char/pcm/pcm1096500{size}.pac"
        player = {n["name"]: j for n, j in zip(rig(size), joints(folder / "02.nsbca"), strict=True)}
        check_motion(player, 201)
        check_motion(player, keeper.FRAMES - 202, 202)
        position = player["root"]["t"]
        speed = [dist(a, b) for a, b in pairwise(position[:201])]
        for f in range(20, 50):
            neck = kit.world_point(player, ["head", "chest", "waist"], f)
            hip = player["waist"]["t"][f]
            assert kit.unit(kit.sub3(neck, hip))[1] > 0.85, (size, f, neck, hip)
        hips = [kit.world_point(player, ["waist", "root"], f)[1] for f in range(105)]
        assert hips[78] - hips[87] > 3 and 5 < hips[94] - hips[87] < 6.5
        for side, last in (("R", 86), ("L", 89)):
            planted = [foot(player, side, f) for f in range(84, last + 1)]
            assert max(dist(p, planted[0]) for p in planted) < 0.1, (size, side)
            assert all(0 < p[1] < 0.5 for p in planted)
        assert foot(player, "R", 89)[1] > 1
        assert min(foot(player, side, 95)[1] for side in "RL") > 2
        assert max(speed[25:86]) < 1
        assert 4 < max(speed[87:104]) < 5.5
        assert max(hips[96:]) - hips[91] < 5
        for f in range(104, 110):
            hip = kit.world_point(player, ["waist", "root"], f)
            neck = kit.world_point(player, ["head", "chest", "waist", "root"], f)
            shoulder = kit.world_point(player, ["arm1R", "chest", "waist", "root"], f)
            assert 0 < kit.unit(kit.sub3(neck, hip))[1] < 0.25
            assert abs(foot(player, "R", f)[1] - hip[1]) < 1.5
            assert abs(shoulder[1] - hip[1]) < 1 and shoulder[0] < hip[0] and shoulder[2] > hip[2]
        assert dist(position[104], position[109]) > 10
        for joint in (player["root"], player["waist"], player["chest"], cuff):
            for channel in ("t", "r"):
                assert dist(joint[channel][106], joint[channel][202]) < 0.01
        assert dist(cuff["s"][106], cuff["s"][202]) < 0.01
        fist = ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"]
        planted = [kit.world_point(player, fist, f, [-2, 0, 0]) for f in range(177, 201)]
        assert max(dist(p, planted[0]) for p in planted) < 0.02
        assert all(0 <= p[1] < 0.1 for p in planted)
        neck = ["head", "chest", "waist", "root"]
        assert kit.world_point(player, neck, 164)[1] - kit.world_point(player, neck, 180)[1] > 3
        for f in range(218, 238):
            movement = sum(
                dist(player[name]["r"][f], player[name]["r"][f + 4])
                for name in ("head", "chest", "arm1R", "leg1L", "leg1R")
            )
            assert movement > 0.1, (size, f, "frozen recoil")
        assert max(speed[120:]) < 2
        assert max(speed[137:]) < 1
        assert max(z for x, y, z in position) < -450
        for f in range(40, 150):
            fist = kit.world_point(player, ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"], f, [-1.2, 0, 0])
            assert dist(fist, keeper.right_fist_at(f)) < 2, (size, f, fist)
            elbow = kit.world_point(player, ["arm2R", "arm1R", "chest", "waist", "root"], f)
            forearm = kit.unit(kit.sub3(fist, elbow))
            sleeve = kit.unit(kit.sub3(cuff["t"][f], elbow))
            assert kit.dot(forearm, sleeve) > 0.98, (size, f)
            assert dist(cuff["t"][f], fist) < 5.8, (size, f)
            assert kit.dot(forearm, cuff["r"][f][3:6]) > 0.999, (size, f)
            if 74 <= f <= 90:
                shoulder = kit.world_point(player, ["arm1R", "chest", "waist", "root"], f)
                assert elbow[1] < min(shoulder[1], fist[1]) and fist[2] > elbow[2]
        for f in (*range(31, 166), *range(202, 220)):
            head = kit.world_point(player, ["head", "chest", "waist", "root"], f, [0, 3, 0])
            chest = kit.world_point(player, ["chest", "waist", "root"], f)
            if f not in vertices:
                plates = broken_plates(hand, f)
                vertices[f] = {tuple(p) for tris in plates.values() for tri in tris for p, _, _ in tri}
            for point in (head, chest):
                local = kit.apply3(kit.sub3(point, cuff["t"][f]), kit.transpose(cuff["r"][f]))
                scale = cuff["s"][f][0]
                normal = kit.unit(kit.sub3(kit.scale3([0, 9, 3], scale), local))
                gap = scale * min(kit.dot(p, normal) for p in vertices[f]) - kit.dot(local, normal)
                assert gap > 4.5, (size, f, gap)
    ball = joints(DATA / "model/pac/bal_pac/bal10965001.pac/02.nsbca")[2]["t"]
    for f in range(40, 149):
        assert dist(hand[1]["t"][f], mount(f)) < 0.001
    assert 0.4 < cuff["s"][86][0] < 0.5 and cuff["s"][104][0] > 0.8
    assert cuff["r"][86][1] > 0.5 and cuff["r"][104][7] < -0.95
    assert knuckles(hand[1], 104)[2] > knuckles(hand[1], 99)[2] + 35
    for f in range(40, 150):
        for tip in (5, 7, 9, 11):
            assert dist(hand[tip]["r"][f], kit.IDENTITY) > 1.9
    for f in range(104, 110):
        assert dist(ball[f], knuckles(hand[1], f)) < 0.02
    assert ball[103][2] > ball[104][2] < ball[110][2]
    assert ball[113][2] > ball[109][2] + 50
    assert ball[125][2] > ball[109][2] + 90
    assert ball[245][2] < -520

    debris = DATA / "effect3d/eff/eff10965003.pac"
    assert set(clips(debris / "02.ctb")) == {"04_ef_1"}
    parts = kit.node_list("effect3d/eff/eff10965003.pac/01.nsbmd")[1:]
    assert {"wrist", "brace", "elbow", "socket", "hinge0", "hinge4"} <= {p["name"] for p in parts}
    assert sum(p["name"].startswith("plate") for p in parts) >= 10
    start = keeper.k(keeper.FAIL_SHATTER_DT)
    pieces = joints(debris / "03.nsbca")[1:]
    for part in pieces:
        assert max(part["s"][start - 1]) < 0.01 and min(part["s"][start]) > 0.9
        assert dist(part["r"][start], part["r"][start + 5]) > 0.1
    assert max(dist(a["t"][start + 10], b["t"][start + 10]) for a, b in pairwise(pieces)) > 1


def check_bank(script, bank, sounds, samples=None):
    assert f'load_se_bank 2, "{bank}"' in script
    entries = struct.iter_unpack("<4I", (DATA / "sound/sound.pkh").read_bytes())
    key = zlib.crc32(f"{bank.lower()}.sew".encode())
    (offset,) = [pos for code, pos, _, _ in entries if code == key]
    with (DATA / "sound/sound.pkb").open("rb") as stream:
        stream.seek(offset)
        directory = struct.unpack("<I", stream.read(4))[0]
        stream.seek(offset + directory + 48)
        count = struct.unpack("<H", stream.read(2))[0]
        if samples:
            stream.seek(offset + 8)
            start, length = struct.unpack("<II", stream.read(8))
            stream.seek(offset + start)
            waves = stream.read(length)
            pcm = waves.index(b"pcmd") + 16
            expected = b"".join(data + bytes(-len(data) % 4) for _, data, _, _ in samples)
            assert waves[pcm : pcm + len(expected)] == expected, bank
    assert count == len(sounds) + 1
    cues = {int(cue) for cue in re.findall(r"play_se 2, (\d+)", script)}
    assert cues and min(cues) > 0 and max(cues) < count


def test_cut_timing():
    keeper_clips = [
        *(DATA / f"model/char/pcm/pcm1096500{i}.pac/01.ctb" for i in range(3)),
        *(DATA / f"effect3d/eff/eff1096500{i}.pac/02.ctb" for i in range(1, 4)),
        DATA / "model/pac/cmr/cmr10965000.pac/02.ctb",
        DATA / "model/pac/bal_pac/bal10965001.pac/01.ctb",
    ]
    for path in keeper_clips:
        records = ctb.parse(path.read_bytes())["records"]
        failure = [r["args"] for r in records if r["id"] == ctb.ID_CLIP and r["args"][0].endswith("_1")]
        ((_, first, last, speed),) = failure
        assert last - first == 79 * speed, path
    for move in (ZealShadow(), StopDelay(), Trident(), BrainForce(), ZealRocket()):
        script = (DATA / f"script/act/act00{move.act}.act").read_text()
        timelines = script.split("timeline 0 {")[1:]
        slides = 0
        drains = []
        expected_kind = 1 if isinstance(move, StopDelay) else 3
        for timeline, (name, start, end) in zip(timelines, move.CUTS, strict=True):
            for tick, kind in re.findall(r"at_frame (\d+) \{\s+op_3077 (\d+) &", timeline):
                drains.append((2 * start + int(tick), int(kind)))
            for frame, duration in re.findall(r"at_frame (\d+) \{\s+move_sprite 0, .*?, 162, (\d+) &", timeline):
                assert int(frame) + int(duration) <= 2 * (end - start), (move.slot, name)
                slides += 1
        assert slides == 2
        assert drains == [(2 * move.hit, expected_kind)], (move.slot, drains)
    freeze = clips(DATA / "effect3d/eff/eff10962003.pac/02.ctb")
    for name, start, end in StopDelay().CUTS[:4]:
        first, last, speed = freeze[name + "_ef"]
        assert 0 <= speed * (end - start) * 2 - (last - first) < 0.025


def test_script_assets():
    scripts = DATA / "script/act"
    shadow = (scripts / "act00109610.act").read_text()
    rocket = (scripts / "act00109640.act").read_text()
    stop = (scripts / "act00109620.act").read_text()
    check_bank(stop, CLOCK_BANK, CLOCK)
    trident = (scripts / "act00109600.act").read_text()
    check_bank(trident, TRIDENT_BANK, TRIDENT, trident_cues(DATA / "sound"))
    assert "3D_9740" not in trident
    pair = (scripts / "act00109630.act").read_text()
    check_bank(pair, BRAIN_BANK, BRAIN)
    cues = re.findall(r"play_se 2, (\d+)", pair)
    assert len(cues) == len(set(cues)) == len(BRAIN)
    assert "set &L2, op_408b(L1, 450, 0)" in pair
    assert pair.count("create_player ") == 2 and pair.count("free_player ") == 2
    assert 'play_player_clip L2, 0, "00_at_s1"' in pair
    punch = (scripts / "act00109650.act").read_text()
    check_bank(punch, METAL_BANK, METAL, metal_cues(DATA / "sound"))
    contact = clips(DATA / "model/pac/bal_pac/bal10965001.pac/01.ctb")["03_bl"]
    for branch in punch.split('op_3048 "03_cm" &')[1:]:
        ticks = re.findall(r"at_frame (\d+) \{\s+op_3077 2 &", branch.split("timeline 0 {")[0])
        assert len(ticks) == 1 and contact[0] + int(ticks[0]) * contact[2] == 104
    assert punch.count("op_3077 ") == 2
    fail_index = next(i for i, cue in enumerate(METAL, 1) if cue[0] == "fail_break")
    success, failure = punch.split('op_3048 "04_cm_1"')
    fail_sound = f"play_se 2, {fail_index} &"
    assert fail_sound not in success and failure.count(fail_sound) == 1
    assert "op_304a 109920" not in punch
    assert punch.count("play_effect_clip 3,") == 1 and 'play_effect_clip 3, "04_ef_1"' in punch
    assert 'load_se_bank 2, "3D_9730"' in shadow and 'load_se_bank 2, "3D_9730"' in rocket
    for cue in (5, 10, 16, 19, 21):
        assert f"play_se 2, {cue} &" in rocket
    for name in ("01.nsbmd", "04.nsbma", "05.nsbta"):
        base = DATA / "effect3d/eff"
        assert (base / "eff10119001.pac" / name).read_bytes() == (base / "eff10962003.pac" / name).read_bytes()


if __name__ == "__main__":
    test_cut_timing()
    test_script_assets()
    test_manuals()
    test_shots()
    test_flight()
    test_spear_clearance()
    test_gauntlet()
    print("Six field moves passed")
