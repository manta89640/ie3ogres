"""Check both Gorgeous Ray acts and the packed animation timing."""

import itertools
import re
import struct
from math import atan2, degrees, dist

import gorgeous_ray as ray
import gorgeous_ray_sfx as sfx
import hissatsu_kit as kit
from actscript.store import Store
from field_moves import foot, rig, stock
from gamedata import GameData
from great_valley import ieutil
from hissatsu_kit import DATA, ROOT, read_png
from nitro import nsbmd
from test_custom_move_staging import ball_folder, camera_folder, clips, joints
from test_field_moves import check_bank


def test_command():
    move = ray.GorgeousRay()
    samples = sfx.samples()
    assert [(f, name) for f, name in move.cues if f < ray.TAPS[0]] == [(0, "implosion")]
    assert [f for f, name in move.cues if name in sfx.BURSTS] == [16, 26, 32, 40, 48]
    assert dict(move.cues)[ray.HIT] == "strike" and dict(move.cues)[ray.RELEASE] == "release"
    cmd = GameData().load_commands()[ray.SLOT]
    assert (cmd["name"], cmd["category"], cmd["partnerCount"], cmd["element"]) == ("ゴージャスレイ", 7, 0, 2)
    assert (cmd["tpCost"], cmd["power"], cmd["flags"]) == (52, 86, 8)
    assert (cmd["actCode"], cmd["actCodeAlt"]) == (ray.ACT, ray.ACT + 9)
    for chain in (False, True):
        text = Store().source(ray.ACT + 9 * chain)
        assert text == move.script(chain=chain)
        assert ('load_sprite 1, "mbv_c003"' in text) == chain
        assert text.count("free_sprite 1") == chain
        assert text.count("op_3077 ") == 1
        assert text.index("op_3071 0.0, 2000.0") < text.index('op_3048 "00_cm"')
        assert text.index('op_3048 "05_cm"') < text.index("op_3071 0.0, 0.0")
        assert text.count("set_ball_pos 0, 0.0, -500.0, 0.0") == 1
        check_bank(text, move.bank, move.sounds, samples)
        slides = [[], []]
        slide_pattern = r"at_frame (\d+) \{\s+move_sprite (\d), (-?\d+), \d+, (\d+) &"
        for cut, (_, start, end) in zip(text.split("timeline 0 {")[1:], move.CUTS, strict=True):
            for tick, sprite, x, length in re.findall(slide_pattern, cut):
                assert int(tick) + int(length) <= (end - start) * move.frame_ticks
                slides[int(sprite)].append((start * move.frame_ticks + int(tick), int(x)))
            for tick in re.findall(r"at_frame (\d+) \{\s+op_3077 3 &", cut):
                assert int(tick) == (ray.HIT - start) * move.frame_ticks
            for tick in re.findall(r"at_frame (\d+) \{\s+set_ball_pos 0, 0\.0, -500\.0, 0\.0 &", cut):
                assert int(tick) == (ray.ABSORB - start) * move.frame_ticks
        exit_tick = (ray.RELEASE + 5) * move.frame_ticks
        assert slides[0] == [(1, 128), (exit_tick, -104)]
        assert slides[1] == ([(4 * move.frame_ticks, 48), (exit_tick, -160)] if chain else [])
    plate = read_png(DATA / f"pic2d/cmd/mbd_c/mbd_c{ray.SLOT:08}.png")[2]
    assert any(13 in row for row in plate)
    assert not any(any(row[88:]) for row in plate)


def test_manual():
    logic = ROOT / "build/files/data_iz/logic"
    shops = list(struct.iter_unpack("<32H", (logic / "shop.dat").read_bytes()))
    assert [i for i, row in enumerate(shops) if ray.MANUAL in row] == [13]
    assert shops[13].index(ray.MANUAL) < shops[13].index(0)
    order = list(struct.iter_unpack("<H", (logic / "itemsortlist.dat").read_bytes()))
    assert order.count((ray.MANUAL,)) == 1
    start = ray.MANUAL * 44
    record = ieutil.decrypt_dat((logic / "item.dat").read_bytes()[start : start + 44], 44)
    assert record[:29].rstrip(b"\0").decode("cp932") == ray.NAME
    assert struct.unpack_from("<BHHH", record, 29) == (15, ray.SLOT, 10000, 0xA3D)
    price = (logic / "command_price.dat").read_bytes()
    assert struct.unpack_from("<IHH", price, ray.MANUAL * 8) == (15, ray.SLOT, 10000)


def camera_projection(camera, f, point):
    eye = camera[1]["t"][f]
    sine, cosine, _ = camera[2]["t"][f]
    view = kit.billboard(camera[3]["t"][f], eye, -degrees(atan2(sine, cosine)))
    x, y, z = kit.apply3(kit.sub3(point, eye), kit.transpose(view))
    assert z < 0
    return x / -z, y / -z, -z


def test_motion():
    move = ray.GorgeousRay()

    def check(path, suffix, cuts=range(6)):
        expected = [(n + suffix, end - start, 0.25) for n, start, end in move.CUTS if int(n) in cuts]
        assert [(n, b - a, speed) for n, (a, b, speed) in clips(path).items()] == expected

    check(camera_folder(ray.ACT) / "02.ctb", "_cm")
    check(ball_folder(ray.ACT) / "01.ctb", "_bl")
    for slot, cuts in move.EFFECTS.items():
        check(DATA / f"effect3d/eff/eff{ray.ACT}{slot:02}.pac/02.ctb", "_ef", cuts)
    ball = joints(ball_folder(ray.ACT) / "02.nsbca")
    pos, spin, scale = ball[2]["t"], ball[2]["r"], ball[3]["s"]
    assert ray.ABSORB < ray.TAPS[0] < ray.TAPS[-1] < ray.HIT
    assert [ray.flurry_key(f) for f in ray.TAPS] == list(range(22, 57, 2))
    assert all(pos[f] == pos[0] for f in range(ray.TAPS[0]))
    assert all(pos[a][1] < pos[b][1] for a, b in itertools.pairwise(ray.TAPS))
    launch = kit.unit(kit.sub3(pos[ray.RELEASE], pos[ray.HIT]))
    camera = joints(camera_folder(ray.ACT) / "01.nsbca")
    earth = joints(DATA / f"effect3d/eff/eff{ray.ACT}01.pac/03.nsbca")[-2]
    for _, start, _ in move.CUTS[2:4]:
        before = kit.unit(kit.sub3(camera[1]["t"][start - 1], pos[start - 1]))
        after = kit.unit(kit.sub3(camera[1]["t"][start], pos[start]))
        assert kit.dot(before, after) < 0.7
    for f in range(ray.TAPS[0], ray.RELEASE + 1):
        globe = kit.scale3(earth["t"][f], 32)
        assert kit.dot(kit.unit(kit.sub3(globe, pos[f])), launch) > 0.999
        x, y, depth = camera_projection(camera, f, globe)
        ball_x, _, _ = camera_projection(camera, f, pos[f])
        radius = earth["s"][f][0] / depth
        assert 0.09 < radius < 0.11
        assert x - ball_x > 2 * radius
        assert abs(x) + radius < 0.45 and abs(y) + radius < 0.34
    for size in range(3):
        folder = DATA / f"model/char/pcm/pcm{ray.ACT}0{size}.pac"
        check(folder / "01.ctb", "_at_s0")
        player = {n["name"]: j for n, j in zip(rig(size), joints(folder / "02.nsbca"), strict=True)}
        for f in range(ray.TAPS[0], ray.RELEASE + 1):
            assert kit.dot(player["root"]["r"][f][6:], launch) > 0.999
        for f in range(ray.TAPS[0]):
            assert min(dist(foot(player, side, f), pos[f]) for side in "LR") > 3
        source = stock(ray.HYAKURETSU, size)
        for f in range(ray.TAPS[0], ray.TAPS[-1] + 1):
            for joint in ("waist", "leg1L", "leg1R", "leg2L", "leg2R"):
                assert dist(player[joint]["r"][f], source[joint]["r"][ray.flurry_key(f)]) < 0.001

        def check_contact(side, f):
            toe = foot(player, side, f)
            assert dist(toe, pos[f]) < 2.1
            assert kit.dot(kit.unit(kit.sub3(pos[f], toe)), launch) > 0.999

        for i, f in enumerate(ray.TAPS):
            check_contact("LR"[i % 2], f)
            assert dist(foot(player, "RL"[i % 2], f), pos[f]) > 3.3
        for f in range(ray.HIT, ray.RELEASE + 1):
            check_contact("L", f)
            assert spin[f] == spin[ray.HIT]
    assert pos[ray.HIT] == pos[ray.HIT + 1]
    assert pos[ray.RELEASE][2] - pos[ray.HIT][2] > 4
    assert scale[ray.HIT + 1][2] < 0.45
    assert scale[ray.RELEASE][2] < 0.6 and scale[ray.RELEASE + 1][2] > 1.5
    assert all(0 < a[1] and a[2] < b[2] <= 522 for a, b in zip(pos[ray.RELEASE :], pos[ray.RELEASE + 1 :]))


def test_eclipse():
    move = ray.GorgeousRay()
    eye = joints(camera_folder(ray.ACT) / "01.nsbca")[1]["t"]
    ball = joints(ball_folder(ray.ACT) / "02.nsbca")[2]["t"]
    sky = joints(DATA / f"effect3d/eff/eff{ray.ACT}01.pac/03.nsbca")
    earth, ring = sky[-2:]
    radius = []
    for f in range(ray.ABSORB):
        line = kit.unit(kit.sub3(ball[f], eye[f]))
        for part in (earth, ring):
            delta = kit.sub3(kit.scale3(part["t"][f], 32), eye[f])
            assert dist(kit.unit(delta), line) < 0.001
            if part is ring and f >= 2:
                radius.append(part["s"][f][0] / kit.dot(delta, line))
    assert all(a > b for a, b in itertools.pairwise(radius))
    assert all(s[0] == 0 for s in ring["s"][ray.ABSORB :])
    assert all(s[0] == 24 for s in earth["s"][: ray.TAPS[0]])
    assert all(s[0] >= 14 for s in earth["s"][ray.RELEASE :])
    core, glow = joints(DATA / f"effect3d/eff/eff{ray.ACT}04.pac/03.nsbca")[1:]
    for part in (core, glow):
        assert all(s[0] == 0 for s in part["s"][: ray.ABSORB])
    for f in range(ray.ABSORB, move.FRAMES):
        for part in (core, glow):
            assert dist(kit.scale3(part["t"][f], 32), ball[f]) < 0.01
            assert min(part["s"][f]) > 0
    for f in range(ray.RELEASE, move.FRAMES - 1):
        velocity = kit.sub3(ball[f + 1], ball[f])
        assert kit.dot(velocity, kit.sub3(eye[f], ball[f])) < 0
    assert max(dist(ball[f + 1], ball[f]) for f in range(ray.RELEASE, move.FRAMES - 1)) >= 40


def test_earth_approach():
    eye = joints(camera_folder(ray.ACT) / "01.nsbca")[1]["t"]
    ball = joints(ball_folder(ray.ACT) / "02.nsbca")[2]["t"]
    earth = joints(DATA / f"effect3d/eff/eff{ray.ACT}01.pac/03.nsbca")[-2]
    separation, radius = [], []
    for f in range(ray.RELEASE, len(ball)):
        center = kit.scale3(earth["t"][f], 32)
        axis = kit.unit(kit.sub3(ball[min(f + 1, len(ball) - 1)], ball[max(f - 1, ray.RELEASE)]))
        assert center[1] < ball[f][1]
        assert kit.dot(axis, kit.unit(kit.sub3(center, ball[f]))) > 0.999
        separation.append(dist(kit.unit(kit.sub3(center, eye[f])), kit.unit(kit.sub3(ball[f], eye[f]))))
        radius.append(earth["s"][f][0] / dist(center, eye[f]))
    assert separation[0] > 2 * radius[0]
    assert separation[-1] < 0.3 * radius[-1]
    assert radius[-1] > 2 * radius[0]


def test_trail():
    move = ray.GorgeousRay()
    start = move.CUTS[4][1]
    ball = joints(ball_folder(ray.ACT) / "02.nsbca")[2]["t"]
    eye = joints(camera_folder(ray.ACT) / "01.nsbca")[1]["t"]
    sphere = joints(DATA / f"effect3d/eff/eff{ray.ACT}04.pac/03.nsbca")[1]
    folder = DATA / f"effect3d/eff/eff{ray.ACT}03.pac"
    wake = joints(folder / "03.nsbca")[-ray.TRAIL_STEPS :]
    mesh = nsbmd.parse((folder / "01.nsbmd").read_bytes())["models"][0]
    tips = []
    for shape in mesh["shapes"]:
        triangles = nsbmd.run_display_list(shape["dl"], mesh["posScale"], None)
        tips.extend(abs(v[0][0]) * 32 for tri in triangles for v in tri if v[-1] == 1)
    for f in range(ray.RELEASE + 1, move.FRAMES):
        path = [kit.scale3(node["t"][f - start], 32) for node in wake]
        backward = kit.unit(kit.sub3(ball[f - 1], ball[f]))
        chord = kit.unit(kit.sub3(path[-1], path[0]))
        steps = [kit.unit(kit.sub3(b, a)) for a, b in itertools.pairwise(path)]
        view = kit.unit(kit.sub3(eye[f], ball[f]))
        offset = kit.sub3(path[0], ball[f])
        assert kit.dot(view, offset) < -1
        lateral = dist(kit.cross(view, offset), [0, 0, 0])
        assert lateral + max(tips) * wake[0]["s"][f - start][0] < min(sphere["s"][f])
        assert kit.dot(steps[0], backward) > 0.98
        assert all(kit.dot(a, b) > 0.95 for a, b in itertools.pairwise(steps))
        offsets = [kit.cross(chord, kit.sub3(point, path[0])) for point in path]
        assert 1 < max(dist(delta, [0, 0, 0]) for delta in offsets) < 13
        axes = [node["r"][f - start][:3] for node in wake]
        assert all(kit.dot(a, b) > 0.9 for a, b in itertools.pairwise(axes))


if __name__ == "__main__":
    test_command()
    test_motion()
    test_eclipse()
    test_earth_approach()
    test_trail()
    test_manual()
    print("Gorgeous Ray passed")
