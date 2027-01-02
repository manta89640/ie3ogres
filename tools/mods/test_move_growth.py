"""Check custom move progression in the built command and grade tables."""
import struct
from itertools import pairwise

from great_valley import ROOT, GameData


def test_move_growth():
    game = GameData()
    commands = game.load_commands()
    logic = ROOT / "build/files/data_iz/logic"
    packed = (logic / "command.dat").read_bytes()
    assert packed[6::0x24] == bytes(move["power"] for move in commands)
    assert packed[8::0x24] == bytes(move["element"] for move in commands)
    assert packed[4::0x24] == bytes(move["tpCost"] & 255 for move in commands)
    assert packed[0x14::0x24] == bytes(move["growthType"] for move in commands)

    curves = {}
    for kind, grades in struct.iter_unpack("<B40s", (logic / "lvup_command.dat").read_bytes()):
        assert kind not in curves
        steps = [(0, 0)]
        for uses, bonus in struct.iter_unpack("BB", grades):
            if uses == 255:
                break
            steps.append((uses, bonus))
        assert len(steps) == (5 if kind < 100 else 3), kind
        assert all(a < b and x < y < 255 for (a, x), (b, y) in pairwise(steps)), kind
        curves[kind] = steps

    custom = {move["id"]: move for move in commands if move["actCode"] >= 109000}
    for slot, move in custom.items():
        kind = move["growthType"]
        assert kind in curves, (slot, move["name"], kind)
        assert 0 < move["power"] <= 127, slot
    for slot in (82, 83):
        assert commands[slot]["category"] == 9 and commands[slot]["growthType"] == 0

    for player in game.load_players():
        for i in range(4):
            slot = player[f"learn{i}Command"]
            if slot in custom:
                grade = player[f"learn{i}Grade"]
                assert grade <= len(curves[custom[slot]["growthType"]]), (player["unitNo"], slot, grade)

    inferno = commands[487]
    assert [m["id"] for m in commands if m["growthType"] == inferno["growthType"]] == [487]
    assert curves[inferno["growthType"]] == [(0, 0), (15, 2), (35, 6), (55, 10), (80, 19)]
    assert curves[2][-1] == (80, 14)
    assert inferno["tpCost"] == 67

    for slot, base, uses, maximum in ((449, 95, 80, 109), (476, 108, 90, 124), (487, 120, 80, 139), (492, 110, 100, 128)):
        move = custom[slot]
        steps = curves[move["growthType"]]
        assert len(steps) == 5 and move["power"] == base, slot
        assert steps[-1] == (uses, maximum - base), slot

    for slot, element, cost, maximum in (
        (465, 1, 44, 74), (466, 4, 36, 75), (470, 2, 50, 74),
        (476, 2, 64, 124), (478, 2, 33, 46), (492, 3, 62, 128),
    ):
        move = custom[slot]
        assert (move["element"], move["tpCost"]) == (element, cost)
        assert move["power"] + curves[move["growthType"]][-1][1] == maximum
        label = ("[風/かぜ]", "[林/はやし]", "[火/ひ]", "[山/やま]")[element - 1]
        tp = str(cost).translate(str.maketrans("0123456789", "０１２３４５６７８９"))
        assert move["description"].startswith(label + "　ＴＰ" + tp)

    expected = {
        101: (470,),
        102: (475, 480),
        103: (491,),
        201: (448, 465, 489, 500),
        202: (485, 494, 499),
        203: (482,),
    }
    for kind, slots in expected.items():
        for slot in slots:
            assert custom[slot]["growthType"] == kind, custom[slot]["name"]

    assert custom[503]["growthType"] == commands[263]["growthType"]  # Tsunami Boost
    assert custom[467]["growthType"] == commands[208]["growthType"]  # The Galaxy


if __name__ == "__main__":
    test_move_growth()
