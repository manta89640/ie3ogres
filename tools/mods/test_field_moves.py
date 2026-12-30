"""Check packed move resources, player contact, visibility and shop access."""

import struct
from itertools import pairwise
from math import dist

import hissatsu_kit as kit
import ultima_hand as keeper
from field_moves import DATA, MOVES, GameData, rig
from field_shots import BrainForce, Trident, ZealRocket, ZealShadow
from full_metal_hand import dive, mount
from great_valley import MANUAL_ICONS, ieutil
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
    for item, (slot, (name, act, base, element, cost, power, shop)) in enumerate(MOVES.items(), 867):
        command = commands[slot]
        assert (command["name"], command["actCode"], command["element"], command["tpCost"], command["power"]) == (
            name,
            act,
            element,
            cost,
            power,
        )
        assert command["category"] == commands[base]["category"]
        assert command["flags"] == int(slot == 449)
        assert item in stock[shop][: stock[shop].index(0)] and order.count(item) == 1
        record = ieutil.decrypt_dat(items[item * 44 : item * 44 + 44], 44)
        assert record[:29].rstrip(b"\0").decode("cp932") == name
        assert struct.unpack_from("<BHHH", record, 29) == (15, slot, 10000, MANUAL_ICONS[command["category"]])
        assert struct.unpack_from("<IHH", prices, item * 8) == (15, slot, 10000)


def check_motion(player, frames):
    for name, joint in player.items():
        if name.startswith(("leg", "arm")):
            assert max(dist(a, b) for a, b in pairwise(joint["r"][:frames])) < 2.0, name
    for part in (2, 3):
        chains = [["leg" + str(i) + side for i in range(part, 0, -1)] + ["waist", "root"] for side in ("L", "R")]
        for f in range(frames):
            points = [kit.world_point(player, chain, f) for chain in chains]
            assert dist(*points) > 1.5, (part, f, points)


def test_shots():
    for m in (ZealRocket(), BrainForce(), ZealShadow(), Trident(), StopDelay()):
        ball = joints(DATA / f"model/pac/bal_pac/bal{m.act}01.pac/02.nsbca")[2]["t"]
        assert len(ball) == m.FRAMES
        for i, cuts in m.EFFECTS.items():
            folder = DATA / f"effect3d/eff/eff{m.act}{i:02}.pac"
            assert set(clips(folder / "02.ctb")) == {f"{cut:02}_ef" for cut in cuts}
        for size in range(3):
            folder = DATA / f"model/char/pcm/pcm{m.act}0{size}.pac"
            keys = joints(folder / "02.nsbca")
            player = {n["name"]: j for n, j in zip(rig(size), keys, strict=True)}
            check_motion(player, min(m.FRAMES, m.hide))
            assert len(clips(folder / "01.ctb")) == len(m.cast) * len(m.CUTS)
            side = getattr(m, "side", "R")
            chain = ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"]
            ground = isinstance(m, (ZealRocket, StopDelay))
            point = [0, 0, TOE_LENGTH[size]] if ground else [0, -1, 2]
            toe = kit.world_point(player, chain, m.hit, point)
            if isinstance(m, Trident):
                root = player["root"]["t"][m.hit]
                toe = kit.add3(root, kit.scale3(kit.sub3(toe, root), m.size))
            assert abs(dist(toe, ball[m.hit]) - 2) < 0.5, (m.slot, size, toe, ball[m.hit])
            swing = [kit.world_point(player, chain, f, point) for f in range(m.hit - 6, m.hit + 1)]
            assert max(dist(a, b) for a, b in pairwise(swing)) > 2.1, (m.slot, size)
            if isinstance(m, BrainForce):
                for frame in (12, 37, 62):
                    neck = kit.world_point(player, ["head", "chest", "waist", "root"], frame)
                    assert abs(dist(neck, ball[frame]) - 6.15) < 0.05
                    assert ball[frame - 1][1] > ball[frame][1] < ball[frame + 1][1]
            if isinstance(m, ZealRocket):
                assert max(y for x, y, z in player["waist"]["t"][: m.hide]) < 17
                assert max(y for x, y, z in ball) > 150 and ball[-1][1] < 25 and ball[-1][1] < ball[-2][1]
            if isinstance(m, StopDelay):
                assert all(ball[f][1] < 0 for f in range(m.vanish + 1, m.return_ball - 1))
                assert ball[m.return_ball][1] >= 2
                assert len(keys[0]["t"]) == 3 * m.FRAMES


def test_gauntlet():
    for size in range(3):
        folder = DATA / f"model/char/pcm/pcm1096500{size}.pac"
        player = {n["name"]: j for n, j in zip(rig(size), joints(folder / "02.nsbca"), strict=True)}
        check_motion(player, 201)
        position = player["root"]["t"]
        assert max(dist(a, b) for a, b in pairwise(position[:201])) < 2
        assert all(dist(p, [-42, 0, -484]) < 0.01 for p in position[137:201])
        assert max(z for x, y, z in position) < -450
    keeper._compute_ref_hand_tracks(dive(0))
    folder = DATA / "effect3d/eff/eff10965001.pac"
    hand = joints(folder / "03.nsbca")
    ball = joints(DATA / "model/pac/bal_pac/bal10965001.pac/02.nsbca")[2]["t"]
    for f in range(40, 149):
        assert dist(hand[1]["t"][f], mount(f)) < 0.001
        assert dist(hand[1]["t"][f], keeper.right_fist_at(f)) < 11
    for f in range(90, 129):
        for tip in (5, 7, 9, 11):
            assert dist(hand[tip]["r"][f], kit.IDENTITY) < 0.005
        palm = kit.add3(hand[1]["t"][f], kit.apply3(kit.scale3([0, 9, 6.6], hand[1]["s"][f][0]), hand[1]["r"][f]))
        assert abs(dist(ball[f], palm) - 2.15) < 0.02


def test_script_assets():
    scripts = DATA / "script/act"
    shadow = (scripts / "act00109610.act").read_text()
    rocket = (scripts / "act00109640.act").read_text()
    stop = (scripts / "act00109620.act").read_text()
    assert 'load_se_bank 2, "3D_077"' in stop and "play_se 2, 501" in stop
    assert 'load_se_bank 2, "3D_9730"' in shadow and 'load_se_bank 2, "3D_9730"' in rocket
    for cue in (5, 10, 16, 19, 21):
        assert f"play_se 2, {cue} &" in rocket
    for name in ("01.nsbmd", "04.nsbma", "05.nsbta"):
        base = DATA / "effect3d/eff"
        assert (base / "eff10119001.pac" / name).read_bytes() == (base / "eff10962003.pac" / name).read_bytes()


if __name__ == "__main__":
    test_script_assets()
    test_manuals()
    test_shots()
    test_gauntlet()
    print("Six field moves passed")
