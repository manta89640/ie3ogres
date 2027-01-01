"""Check the saved keeper command, assembly, grip and both outcomes."""

import struct
import zlib
from math import dist

import deck_lance as lance
import deck_lance_sfx as sound
from actscript.store import Store
from effects import nsbma
from field_moves import foot, rig
from gamedata import GameData
from twin_raion_art import _bank_entries
from hissatsu_kit import DATA, add3, apply3, dot, scale3, sub3, transpose, unit, world_point
from test_custom_move_staging import ball_folder, clips, joints


def effect(slot):
    return DATA / f"effect3d/eff/eff{lance.ACT}{slot:02}.pac"


def keeper_pose(size):
    path = DATA / f"model/char/pcm/pcm{lance.ACT}0{size}.pac/02.nsbca"
    return {n["name"]: joint for n, joint in zip(rig(size), joints(path), strict=True)}


def test_command():
    game = GameData().load()
    command = game["commands"][lance.SLOT]
    assert (command["name"], command["actCode"], command["tpCost"]) == ("デッキランス", lance.ACT, 50)
    assert (command["category"], command["catchType"], command["partnerCount"]) == (8, 0, 0)
    assert (command["element"], command["power"]) == (2, 90)
    assert command["description"].startswith("[林/はやし]　ＴＰ５０　[１人/ひとり]　キャッチ")
    keeper = next(p for p in game["players"] if p["unitNo"] == 3321)
    assert (keeper["learn1Command"], keeper["learn3Level"], keeper["learn3Command"]) == (441, 55, lance.SLOT)
    script = Store().load(lance.ACT)["text"]
    exits = [cut for cut in script.split("timeline 0") if "move_sprite 0, -104" in cut]
    assert len(exits) == 2
    for cut, clip in zip(exits, ("04_cm", "06_cm")):
        assert f'op_3048 "{clip}"' in cut
        assert "at_frame 3 {\n                move_sprite 0, -104, 162, 12" in cut
    for slot, cuts in lance.DeckLance.EFFECTS.items():
        names = set(clips(effect(slot) / "02.ctb"))
        assert names == {f"{cut:02}_ef" for cut in cuts}
        for name in names:
            assert f'play_effect_clip {slot}, "{name}"' in script


def test_assembly():
    parts = [joints(effect(i) / "03.nsbca")[1:] for i in range(1, 4)]
    cards = [card for batch in zip(*parts, strict=True) for card in batch]
    assert len(cards) == 54
    start = lance.DeckLance.CUTS[1][1]
    weapon = joints(effect(4) / "03.nsbca")
    blade, fingers = weapon[1], weapon[6]
    assert all(scale[0] == 0 for scale in fingers["s"][:lance.GRAB - start])
    for f in range(lance.STACK_END, lance.FORGE):
        assert blade["s"][f - start][0] == 0
        positions = [scale3(card["t"][f], 32) for card in cards]
        assert all(abs(dist(a, b) - 0.39) < 0.02 for a, b in zip(positions, positions[1:]))
        assert abs(dist(positions[0], positions[-1]) - 20.67) < 0.02
    assert all(card["s"][lance.READY][2] == 0 for card in cards)
    for size in range(3):
        pose = keeper_pose(size)
        for f in range(lance.GRAB, lance.DeckLance.FRAMES):
            grip = scale3(blade["t"][f - start], 32)
            assert dist(grip, lance.fist(pose, f)) < 0.05
            axis = blade["r"][f - start][3:6]
            wrist = world_point(pose, lance.ARM, f)
            elbow = world_point(pose, lance.ARM[1:], f)
            thumb = world_point(pose, lance.ARM, f, [0, 0, 1])
            assert fingers["s"][f - start] == [1, 1, 1]
            assert dist(grip, scale3(fingers["t"][f - start], 32)) < 0.01
            assert dot(axis, fingers["r"][f - start][6:]) > 0.998
            assert dot(axis, sub3(thumb, wrist)) > 0.998
            assert abs(dot(axis, unit(sub3(wrist, elbow)))) < 0.55
            assert abs(dot(axis, sub3(grip, wrist))) < 0.02


def test_stances():
    blade = joints(effect(4) / "03.nsbca")[1]
    start = lance.DeckLance.CUTS[1][1]
    pose = keeper_pose(0)
    for hold in (range(95, 105), range(174, 190)):
        tips = []
        for f in hold:
            grip = scale3(blade["t"][f - start], 32)
            tip = add3(grip, scale3(blade["r"][f - start][3:6], 22))
            tips.append(tip)
            head = world_point(pose, ["head", "chest", "waist", "root"], f, [0, 2.5, 0])
            assert dist(head, grip) > 6
            if f < lance.HIT:
                assert tip[1] > head[1] + 8 and tip[2] < grip[2] - 10
            else:
                assert tip[0] < grip[0] - 20 and 2 < tip[1] < 7
        assert max(dist(tips[0], tip) for tip in tips) < (2.5 if hold.start < lance.HIT else 1)


def test_miss_stance():
    yamafuda = next(p for p in GameData().load_players() if p["unitNo"] == 3321)
    keeper = keeper_pose(yamafuda["bodyType"])
    for side in "LR":
        plant = foot(keeper, side, lance.HIT - 1)
        for f in range(lance.MISS, lance.DeckLance.FRAMES):
            assert dist(foot(keeper, side, f), plant) < 0.02
    head = keeper["head"]["r"]
    assert dist(head[lance.MISS], head[lance.MISS + 10]) > 0.9
    head_chain = ["head", "chest", "waist", "root"]
    assert world_point(keeper, head_chain, lance.MISS + 5)[1] < world_point(keeper, head_chain, lance.MISS)[1] - 4
    blade = joints(effect(4) / "03.nsbca")[1]
    start = lance.DeckLance.CUTS[1][1]
    tips = []
    for f in range(lance.MISS, lance.DeckLance.FRAMES):
        key = f - start
        tip = add3(scale3(blade["t"][key], 32), scale3(blade["r"][key][3:6], 22))
        tips.append(sub3(tip, lance.ORIGIN))
    assert min(tip[1] for tip in tips) > 2
    assert tips[4][0] > 30 and tips[7][2] < -22
    camera = joints(DATA / f"model/pac/cmr/cmr{lance.ACT}00.pac/01.nsbca")
    for node in camera:
        assert all(p == node["t"][lance.MISS] for p in node["t"][lance.MISS:])


def test_shine():
    start = lance.DeckLance.CUTS[1][1]
    materials = nsbma.decode((effect(4) / "04.nsbma").read_bytes())["anims"][0]["materials"]
    alpha = {m["name"]: m["alpha"]["data"] for m in materials}
    tracks = joints(effect(4) / "03.nsbca")
    blade, aura, gleam = tracks[1], tracks[-3], tracks[-2]
    for f in range(start, lance.DeckLance.FRAMES):
        key = f - start
        if alpha["aura"][key]:
            midpoint = add3(scale3(blade["t"][key], 32), scale3(blade["r"][key][3:6], 11.5))
            assert dist(midpoint, scale3(aura["t"][key], 32)) < 0.03
        if f <= lance.GRAB or lance.HIT <= f < 152 or f >= lance.MISS:
            assert not any(alpha[name][key] for name in ("aura", "glint", "star", "shine", "spark", "nimbus"))
    assert alpha["spark"][lance.GRAB + 3 - start] == 30
    for f in (85, 182):
        key = f - start
        assert alpha["star"][key] == 30
        tip = add3(scale3(blade["t"][key], 32), scale3(blade["r"][key][3:6], 20.6))
        assert dist(tip, scale3(gleam["t"][key], 32)) < 1.35


def test_strike():
    ball = joints(ball_folder(lance.ACT) / "02.nsbca")
    blade = joints(effect(4) / "03.nsbca")[1]
    frame = lance.HIT - lance.DeckLance.CUTS[1][1]
    hit = add3(scale3(blade["t"][frame], 32), scale3(blade["r"][frame][3:6], 13))
    assert dist(hit, lance.DeckLance().contact) < 0.02
    assert all((s[0] == 0) == (lance.HIT <= f < lance.MISS) for f, s in enumerate(ball[3]["s"]))
    start = lance.DeckLance.CUTS[3][1]
    halves = joints(effect(5) / "03.nsbca")[1:5:2]
    for side, half in zip((-1, 1), halves):
        center = scale3(half["t"][lance.HIT - start], 32)
        assert side * dot(sub3(center, hit), lance.NORMAL) > 0.55
        assert dist(center, add3(hit, scale3(lance.NORMAL, side * 0.7))) < 0.02
        shell, _ = lance.hemisphere(side)
        surface = {tuple(p) for poly in shell for p, _, _ in poly}
        heights = []
        for key in range(lance.HIT - start, lance.MISS - start):
            bottom = min(apply3(p, half["r"][key])[1] for p in surface)
            heights.append(32 * half["t"][key][1] + 1.55 * bottom)
        landing = 10 if side < 0 else 13
        assert min(heights[:landing]) > 0.5 and abs(heights[landing]) < 0.02
        assert min(heights) > -0.02 and max(heights[landing:]) < 0.75
        assert max(map(abs, heights[landing + 5:])) < 0.02
        assert apply3(lance.NORMAL, half["r"][150 - start])[1] > 0.999
        assert half["s"][lance.MISS - start][0] == 0


def check_blade_clearance(blade, f, center):
    frame = f - lance.DeckLance.CUTS[1][1]
    delta = sub3(center, scale3(blade["t"][frame], 32))
    x, y, z = apply3(delta, transpose(blade["r"][frame]))
    # Bound the cutting edge and the wider guard separately in blade space.
    for width, bottom, top, depth in [(1.74, 3, 22, 0.55), (4.57, -3.32, 5.6, 1.04)]:
        closest = [min(abs(x), width), min(max(y, bottom), top), min(abs(z), depth)]
        assert dist([abs(x), y, abs(z)], closest) > 3.1


def test_clearance():
    folder = ball_folder(lance.ACT)
    ball = joints(folder / "02.nsbca")[2]["t"]
    blade = joints(effect(4) / "03.nsbca")[1]
    cuts = clips(folder / "01.ctb")
    script = Store().load(lance.ACT)["text"]
    assert script.count('play_ball_clip 0, "03_bl_1"') == 1
    assert 'sub(op_4005("06_cm"), 18)' in script
    start, end, speed = cuts["03_bl_1"]
    assert (end - start, speed) == (19, 0.5)
    flight = ball[start:end + 1] + ball[lance.MISS:lance.DeckLance.FRAMES]
    assert -520 < flight[-1][2] < lance.ORIGIN[2]
    assert all(abs(a[2] - b[2] - 3.8) < 0.001 for a, b in zip(flight, flight[1:]))
    poses = [keeper_pose(size) for size in range(3)]
    approach = range(cuts["03_bl"][0], lance.HIT)
    miss = [*approach, *range(lance.MISS, lance.DeckLance.FRAMES)]
    samples = [(f, ball[f]) for f in approach]
    samples.extend(zip(miss, flight, strict=True))
    for half in joints(effect(5) / "03.nsbca")[1:5:2]:
        for f in range(lance.HIT + 1, lance.MISS):
            samples.append((f, scale3(half["t"][f - approach.start], 32)))
    for f, center in samples:
        check_blade_clearance(blade, f, center)
        for pose in poses:
            head = world_point(pose, ["head", "chest", "waist", "root"], f, [0, 2.5, 0])
            assert dist(center, head) > 8
            for side in "LR":
                chain = [f"arm{i}{side}" for i in (3, 2, 1)] + ["chest", "waist", "root"]
                for i in range(5):
                    assert dist(center, world_point(pose, chain[i:], f, [0, 0, 0])) > 6


def test_trail():
    blade = joints(effect(4) / "03.nsbca")[1]
    trail = joints(effect(5) / "03.nsbca")[-lance.TRAIL_STEPS:]
    blade_start = lance.DeckLance.CUTS[1][1]
    trail_start = lance.DeckLance.CUTS[3][1]
    for f in [*range(lance.HIT - 5, lance.HIT + 10), *range(lance.MISS, lance.MISS + 10)]:
        for age, edge in enumerate(trail[::2]):
            key = f - age
            if f >= lance.MISS and key < lance.MISS:
                key = lance.HIT + key - lance.MISS
            for channel in ("t", "r"):
                assert dist(edge[channel][f - trail_start], blade[channel][key - blade_start]) < 0.001
    cut = lance.HIT - trail_start
    assert dist(trail[0]["r"][cut], trail[-1]["r"][cut]) > 1


def test_sound():
    script = Store().load(lance.ACT)["text"]
    assert script.count(f'load_se_bank 2, "{sound.BANK}"') == 2
    assert [line.strip() for line in script.splitlines() if "play_se" in line] == [
        "play_se 2, 1 &", "play_se 2, 2 &"
    ]
    folder = DATA / "sound"
    entries = _bank_entries(folder)
    offset, length = entries[zlib.crc32(f"{sound.BANK.lower()}.sew".encode())]
    with (folder / "sound.pkb").open("rb") as archive:
        archive.seek(offset)
        bank = archive.read(length)
    start, size = struct.unpack_from("<II", bank, 8)
    assert size <= 138000
    waves = bank[start:start + size]
    samples = waves.index(b"pcmd") + 16
    expected = sound.cues()
    data = b"".join(encoded for _, encoded, _, _ in expected)
    assert waves[samples:samples + len(data)] == data
    save, miss = [lance.kit.dse_decode_adpcm(data) for _, data, _, _ in expected]
    assert save[:3 * sound.RATE] == miss[:3 * sound.RATE]
    assert max(map(abs, save)) < 32000
    peak = max(range(len(save)), key=lambda i: abs(save[i]))
    assert abs(peak * sound.FPS / sound.RATE - 215) <= 2
    assert max(map(abs, save[round(2.9 * sound.RATE):round(3.23 * sound.RATE)])) < 600


if __name__ == "__main__":
    test_command()
    test_assembly()
    test_stances()
    test_miss_stance()
    test_shine()
    test_strike()
    test_clearance()
    test_trail()
    test_sound()
    print("Deck Lance command, assembly, grip, shine, stances, trail, slice, miss and sound OK")
