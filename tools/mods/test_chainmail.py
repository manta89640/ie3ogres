"""Check the packed one-two, clap, defender reaction, sound bank and manual."""

from itertools import pairwise
from math import dist

import chainmail as move
import iesave
from actscript.store import Store
from field_moves import rig
from gamedata import GameData
from great_valley import UNITS
from hissatsu_kit import DATA, world_point
from test_custom_move_staging import ball_folder, camera_folder, clips, joints
from test_field_moves import check_bank
from zeal_beyond import TOE_LENGTH


def test_command():
    technique = move.Chainmail()
    command = GameData().load_commands()[move.SLOT]
    assert (command["name"], command["category"], command["element"], command["partnerCount"]) == (move.NAME, 5, 4, 1)
    assert (command["tpCost"], command["power"], command["flags"], command["stCost"]) == (38, 56, 0, 10)
    assert (command["actCode"], command["actCodeAlt"]) == (move.ACT, 0)
    script = Store().source(move.ACT)
    assert script == technique.script()
    assert script.count("op_3077 1") == 1
    assert "set &L2, op_408b(L1, 509, 0)" in script and "op_304d L1, L3" in script
    assert script.index("move_sprite 0, 128") < script.index("op_3077 1")
    assert script.index("move_sprite 0, -104") > script.index('"05_cm" &')
    assert len(technique.cues) == script.count("play_se 2,") == 32
    assert len(technique.sounds) == 16
    assert technique.EFFECTS[1] == (1,)
    check_bank(script, technique.bank, technique.sounds, move.sfx.samples())


def test_manual_slot():
    fields = iesave.chapter1_candidate(lineup=UNITS[:16])
    taught = "data.UnitData.unit_save[10].spCmd_[4]"
    ground = "data.saveGameData.vs_ground"
    saved = iesave.parse(iesave.build(fields | {taught: move.SLOT, ground: 66}))
    assert saved["_problems"] == {0: [], 1: []}
    assert (saved[taught], saved[ground]) == (move.SLOT, 66)


def test_motion():
    technique = move.Chainmail()

    def tracks(suffix, cuts=range(6), offset=0):
        return {n + suffix: (a + offset, b + offset, 1.0) for n, a, b in technique.CUTS if int(n) in cuts}

    assert clips(camera_folder(move.ACT) / "02.ctb") == tracks("_cm")
    for slot, cuts in technique.EFFECTS.items():
        assert clips(DATA / f"effect3d/eff/eff{move.ACT}{slot:02}.pac/02.ctb") == tracks(
            "_ef", cuts, -technique.CUTS[cuts[0]][1]
        )
    folder = ball_folder(move.ACT)
    assert clips(folder / "01.ctb") == tracks("_bl")
    ball = joints(folder / "02.nsbca")[2]["t"]
    flight = ball[move.CHIP : move.TRAP + 1]
    assert all(a[2] < b[2] for a, b in pairwise(flight))
    assert min(flight, key=lambda p: abs(p[2] - move.DEFENDER[2]))[1] > 29
    assert max(p[1] for p in flight) < 31
    short_pass = ball[move.PASS : move.TAKE + 1]
    assert all(a[0] < b[0] and abs(a[1] - 2.15) < 0.1 for a, b in pairwise(short_pass))
    assert ball[-1][2] > 120
    for size in range(3):
        folder = DATA / f"model/char/pcm/pcm{move.ACT}0{size}.pac"
        expected = {}
        for i, (_, _, suffix) in enumerate(technique.cast):
            expected.update(tracks(suffix, offset=i * move.END))
        assert clips(folder / "01.ctb") == expected
        player = {n["name"]: j for n, j in zip(rig(size), joints(folder / "02.nsbca"), strict=True)}

        def hands(f, player=player):
            return dist(
                *(world_point(player, ["arm3" + s, "arm2" + s, "arm1" + s, "chest", "waist", "root"], f) for s in "LR")
            )

        contact = world_point(player, ["arm3L", "arm2L", "arm1L", "chest", "waist", "root"], move.CLAP)
        assert dist(contact, [0.33, 14.4, -27.8]) < 0.05
        assert hands(move.CLAP - 6) > 10 and hands(move.CLAP - 1) > 3
        assert all(0.6 < hands(f) < 0.8 for f in range(move.CLAP, move.CLAP + 3))
        assert hands(move.CLAP + 6) > 3 and hands(move.CLAP + 12) > 7
        for f, actor in [(move.CHIP, 0), (move.TRAP, 1), (move.PASS, 1), (move.TAKE, 0)]:
            toe = world_point(
                player, ["leg3R", "leg2R", "leg1R", "waist", "root"], f + actor * move.END, [0, 0, TOE_LENGTH[size]]
            )
            assert dist(toe, ball[f]) < 3.2

        def head(f, player=player):
            return world_point(player, ["head", "chest", "waist", "root"], f + 2 * move.END)[1]

        assert head(move.TUG - 9) + 6 < head(move.TUG) < ball[move.TUG][1] - 7
        assert head(164) > 12 and head(move.FALL) < 4


if __name__ == "__main__":
    test_command()
    test_manual_slot()
    test_motion()
