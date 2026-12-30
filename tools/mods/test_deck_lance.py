"""Check the saved keeper command, assembly, grip and both outcomes."""

from math import dist

import deck_lance as lance
from actscript.store import Store
from field_moves import rig
from gamedata import GameData
from hissatsu_kit import DATA, add3, scale3
from test_custom_move_staging import clips, joints


def effect(slot):
    return DATA / f"effect3d/eff/eff{lance.ACT}{slot:02}.pac"


def test_command():
    game = GameData().load()
    command = game["commands"][lance.SLOT]
    assert (command["name"], command["actCode"], command["tpCost"]) == ("デッキランス", lance.ACT, 50)
    assert (command["category"], command["catchType"], command["partnerCount"]) == (8, 1, 0)
    keeper = next(p for p in game["players"] if p["unitNo"] == 3321)
    assert (keeper["learn1Command"], keeper["learn3Level"], keeper["learn3Command"]) == (441, 55, lance.SLOT)
    script = Store().load(lance.ACT)["text"]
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
    blade = joints(effect(4) / "03.nsbca")[1]
    for f in range(lance.STACK_END, lance.FORGE):
        assert blade["s"][f - start][0] == 0
        positions = [scale3(card["t"][f], 32) for card in cards]
        assert all(abs(dist(a, b) - 0.39) < 0.02 for a, b in zip(positions, positions[1:]))
        assert abs(dist(positions[0], positions[-1]) - 20.67) < 0.02
    assert all(card["s"][lance.READY][2] == 0 for card in cards)
    for size in range(3):
        path = DATA / f"model/char/pcm/pcm{lance.ACT}0{size}.pac/02.nsbca"
        pose = {n["name"]: joint for n, joint in zip(rig(size), joints(path), strict=True)}
        for f in range(lance.GRAB, lance.MISS):
            grip = scale3(blade["t"][f - start], 32)
            assert dist(grip, lance.fist(pose, f)) < 0.05


def test_strike():
    ball = joints(DATA / f"model/pac/bal_pac/bal{lance.ACT}01.pac/02.nsbca")
    blade = joints(effect(4) / "03.nsbca")[1]
    frame = lance.HIT - lance.DeckLance.CUTS[1][1]
    hit = add3(scale3(blade["t"][frame], 32), scale3(blade["r"][frame][3:6], 13))
    assert dist(hit, lance.DeckLance().contact) < 0.02
    assert all((s[0] == 0) == (lance.HIT <= f < lance.MISS) for f, s in enumerate(ball[3]["s"]))
    start = lance.DeckLance.CUTS[3][1]
    halves = joints(effect(5) / "03.nsbca")[1:5:2]
    for half in halves:
        assert dist(scale3(half["t"][lance.HIT - start], 32), hit) < 0.02
        assert abs(half["t"][150 - start][1] * 32 - 3.05) < 0.02
        assert half["s"][lance.MISS - start][0] == 0
    flight = ball[2]["t"][lance.MISS:]
    assert -520 < flight[-1][2] < lance.ORIGIN[2]
    assert all(abs(a[2] - b[2] - 3.8) < 0.001 for a, b in zip(flight, flight[1:]))


if __name__ == "__main__":
    test_command()
    test_assembly()
    test_strike()
    print("Deck Lance command, assembly, grip, slice and miss OK")
