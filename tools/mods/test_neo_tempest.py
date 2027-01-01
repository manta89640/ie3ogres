"""Check the encoded Neo Tempest clips, contacts and flight path."""

from math import dist

import neo_tempest as neo
from actscript.store import Store
from field_moves import rig
from gamedata import GameData
from hissatsu_kit import DATA, world_point
from test_custom_move_staging import ball_folder, camera_folder, clips, joints
from test_field_moves import check_bank


def test_move():
    moves = GameData().load_commands()
    assert moves[510] == dict(moves[496], id=510, name="ネオ・テンペスト", actCode=109560)
    move = neo.NeoTempest()
    script = Store().source(neo.ACT)
    assert script == move.script()
    assert script.count("op_3077 3") == 1
    assert "op_408b(L1, 510, 0)" in script and "op_408b(L1, 510, 1)" in script
    check_bank(script, move.bank, move.sounds)
    banner = DATA / "pic3d/script/mbv_c/mbv_c510.png"
    rows = neo.kit.read_png(banner)[2]
    glyphs = sorted((min(x for x, y in g), max(x for x, y in g))
                    for g in neo.kit.ink_components(rows, neo.kit.BANNER_INK))
    assert glyphs[3][0] - glyphs[2][1] - 1 == 6
    stage_hidden = False
    for cut in script.split("timeline 0 {")[1:]:
        setup = cut.split("}", 1)[0]
        if "op_3071 " in setup:
            stage_hidden = "op_3071 0.0, 2000.0" in setup
        assert stage_hidden == ("play_effect_clip 3," in setup)
    assert not stage_hidden
    ball = ball_folder(neo.ACT)
    path = joints(ball / "02.nsbca")[2]["t"]
    assert len(path) == move.FRAMES
    assert all(dist(pos, move.ball(f)) < .01 for f, pos in enumerate(path))
    assert all(0 < y and z <= 522 for x, y, z in path)
    assert all(path[f][2] > path[f-1][2] for f in range(neo.RELEASE, move.FRAMES))

    def check_clip(table, name, start, end):
        first, last, speed = table[name]
        assert last - first == end - start and abs(speed*move.frame_ticks - 1) < .001
        return first - start

    shots = clips(camera_folder(neo.ACT) / "02.ctb")
    ball_clips = clips(ball / "01.ctb")
    for cut, start, end in move.CUTS:
        assert check_clip(shots, cut+"_cm", start, end) == 0
        assert check_clip(ball_clips, cut+"_bl", start, end) == 0
        for slot, active in move.EFFECTS.items():
            if int(cut) in active:
                table = clips(DATA / f"effect3d/eff/eff{neo.ACT}{slot:02}.pac/02.ctb")
                check_clip(table, cut+"_ef", start, end)

    flight = joints(DATA / f"effect3d/eff/eff{neo.ACT}01.pac/03.nsbca")
    original = joints(DATA / f"effect3d/eff/eff{neo.tempest.ACT}03.pac/03.nsbca")
    for current, source in zip(flight[1:], original[1:], strict=True):
        assert dist(current["s"][-1], source["s"][-1]) < .01

    for size in range(3):
        folder = DATA / f"model/char/pcm/pcm{neo.ACT}{size:02}.pac"
        player = dict(zip((n["name"] for n in rig(size)), joints(folder / "02.nsbca"), strict=True))
        table = clips(folder / "01.ctb")
        for actor, _, suffix in move.cast:
            for c in move.player_cuts[actor]:
                cut, start, end = move.CUTS[c]
                offset = check_clip(table, cut+suffix, start, end)
                if start <= neo.PINCH <= end:
                    toe = max(neo.tempest.boot_mesh(size), key=lambda p: p[2])
                    boot = world_point(player, ["leg3R", "leg2R", "leg1R", "waist", "root"], neo.PINCH+offset, toe)
                    assert dist(boot, [-2 if actor == "L2" else 2, 2, 0]) < .03
                if start <= neo.HIT <= end:
                    for f in range(neo.HIT, neo.RELEASE+1):
                        brow = world_point(player, neo.HEAD, f+offset, neo.BROW)
                        assert abs(dist(brow, path[f]) - (1.62-.86*neo.compression(f))) < .03


if __name__ == "__main__":
    test_move()
    print("Neo Tempest clips, sound bank, three body sizes and both contacts passed")
