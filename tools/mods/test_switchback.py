"""Check the reversing heel strike, railway sound bank and the packed railway tracks."""

from itertools import pairwise
from math import dist

import iesave
import switchback as shot
from actscript.store import Store
from field_moves import rig
from gamedata import GameData
from great_valley import UNITS
from hissatsu_kit import DATA, apply3, world_point
from test_custom_move_staging import ball_folder, camera_folder, clips, joints
from test_field_moves import check_bank


def test_command():
    move = shot.Switchback()
    command = GameData().load_commands()[shot.SLOT]
    assert (command["name"], command["category"], command["element"], command["partnerCount"]) == (shot.NAME, 7, 4, 0)
    assert (command["tpCost"], command["power"], command["flags"]) == (46, 76, 0)
    assert (command["actCode"], command["actCodeAlt"]) == (shot.ACT, 0)
    script = Store().source(shot.ACT)
    assert script == move.script()
    assert script.count("op_3077 3") == 1
    check_bank(script, move.bank, move.sounds, shot.sfx.samples())


def test_manual_slot():
    fields = iesave.chapter1_candidate(lineup=UNITS[:16])
    taught = "data.UnitData.unit_save[10].spCmd_[4]"
    ground = "data.saveGameData.vs_ground"
    saved = iesave.parse(iesave.build(fields | {taught: shot.SLOT, ground: 66}))
    assert saved["_problems"] == {0: [], 1: []}
    assert (saved[taught], saved[ground]) == (shot.SLOT, 66)


def test_motion():
    move = shot.Switchback()

    def check(path, suffix, cuts=range(5)):
        expected = [(n + suffix, b - a, 0.5) for n, a, b in move.CUTS if int(n) in cuts]
        assert [(n, b - a, speed) for n, (a, b, speed) in clips(path).items()] == expected

    check(camera_folder(shot.ACT) / "02.ctb", "_cm")
    for slot, cuts in move.EFFECTS.items():
        check(DATA / f"effect3d/eff/eff{shot.ACT}{slot:02}.pac/02.ctb", "_ef", cuts)
    folder = ball_folder(shot.ACT)
    check(folder / "01.ctb", "_bl")
    ball = joints(folder / "02.nsbca")[2]["t"]
    assert all(a[2] > b[2] for a, b in pairwise(ball[: shot.PLANT]))
    assert ball[65] == ball[shot.HIT]
    flight = ball[shot.RELEASE :]
    assert all(a[2] < b[2] for a, b in pairwise(flight))
    assert min(p[0] for p in flight) < -58 and abs(flight[-1][0]) < 4
    assert all(2 < y < 3 for x, y, z in flight if z < 160)
    assert 420 < flight[-1][2] < 522
    for size in range(3):
        folder = DATA / f"model/char/pcm/pcm{shot.ACT}0{size}.pac"
        check(folder / "01.ctb", "_at_s0")
        player = {n["name"]: j for n, j in zip(rig(size), joints(folder / "02.nsbca"), strict=True)}

        def ankle(side, f, player=player):
            chain = ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"]
            return world_point(player, chain, f)

        for f in range(shot.PLANT, shot.BEND):
            assert dist(ankle("R", f), ankle("R", shot.PLANT)) < 0.03
        for f in range(shot.HIT, shot.RELEASE + 1):
            forward = [0, 0, 1]
            for part in ("chest", "waist", "root"):
                forward = apply3(forward, player[part]["r"][f])
            assert forward[2] < -0.5
            assert 1.9 < dist(ankle("L", f), ball[f]) < 3
            assert ankle("L", f)[2] < ball[f][2]
        assert ankle("L", shot.HIT)[2] - ankle("L", shot.HIT - 4)[2] > 3
        assert ankle("L", 100)[1] > 7


if __name__ == "__main__":
    test_command()
    test_manual_slot()
    test_motion()
