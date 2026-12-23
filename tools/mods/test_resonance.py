"""Validate the installed Resonance clips, kick alignment and HOME phrase timing."""

from math import dist
import struct

import resonance as move
from hissatsu_kit import api, node_list, world_point
from kaen_ippitsu_art import _extract_raw_wave
from nitro.author import ctb


def test_command():
    cmd = move.GameData().load_commands()[move.SLOT]
    assert (cmd["name"], cmd["actCode"]) == ("レゾナンス", move.ACT)
    assert (cmd["category"], cmd["element"], cmd["tpCost"], cmd["power"]) == (7, 1, 56, 98)
    assert not cmd["partnerCount"] and not cmd["conditionIdx"]
    assert move.Store().load(move.ACT)["text"] == move.script()


def test_clips():
    def check(path, suffix, active):
        records = ctb.to_json(ctb.parse(api.read(path)))["records"][1:-1]
        expected = [(n+suffix, b-a) for n,a,b in move.CUTS if int(n) in active]
        assert [(r["args"][0], r["args"][2]-r["args"][1], r["args"][3]) for r in records] == [
            (name, length*4096, round(4096*move.speed(length))) for name, length in expected]

    cuts = range(len(move.CUTS))
    check(f"model/pac/cmr/cmr{move.ACT}00.pac/02.ctb", "_cm", cuts)
    check(f"model/pac/bal_pac/bal{move.ACT}01.pac/01.ctb", "_bl", cuts)
    for size in range(3):
        check(f"model/char/pcm/pcm{move.ACT}0{size}.pac/01.ctb", "_at_s0", cuts)
    for slot, active in move.EFFECTS.items():
        check(f"effect3d/eff/eff{move.ACT}0{slot}.pac/02.ctb", "_ef", active)


def test_contact():
    def tracks(model, motion):
        keys = api.motion_json(motion)["anims"][0]["joints"]
        return {node["name"]: track for node, track in zip(node_list(model), keys)}

    ball = tracks("model/obj/ball_nsbmd/ball00000001.nsbmd",
                  f"model/pac/bal_pac/bal{move.ACT}01.pac/02.nsbca")["waist"]["t"]
    leg = ["leg3R", "leg2R", "leg1R", "waist", "root"]
    for size in range(3):
        player = tracks(f"model/char/pbb/pbb00{size:02}00.nsbmd", f"model/char/pcm/pcm{move.ACT}0{size}.pac/02.nsbca")
        for f in range(move.HIT, move.RELEASE+1):
            sole = world_point(player, leg, f, move.volley.SOLE)
            assert dist(sole, move.sub3(ball[f], [0, 0, 2])) < .015
        for f in range(move.JUMP, move.HIT):
            assert dist(world_point(player, move.volley.HEAD, f), ball[f]) > 8
    assert all(b[2] > a[2] for a,b in zip(ball[move.RELEASE:], ball[move.RELEASE+1:]))


def test_phrases():
    folder = move.DATA/"sound"
    entries = {key: (start, size, flags) for key, start, size, flags in
               struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
    starts = [f for f, _, _ in move.PHRASES]
    with (folder/"sound.pkb").open("rb") as archive:
        for i, (a, b) in enumerate(zip(starts, starts[1:]+[move.END])):
            header, raw, seconds = _extract_raw_wave(archive, entries, move.BANK, i)
            assert struct.unpack_from("<I", header, 32)[0] == 22050
            assert abs(seconds-(b-a)/30) < .001
            assert max(move.kit.dse_decode_adpcm(raw)) > 12000


if __name__ == "__main__":
    test_command()
    test_clips()
    test_contact()
    test_phrases()
    print("Resonance command, eight clip tables, three player rigs and four phrases passed")
