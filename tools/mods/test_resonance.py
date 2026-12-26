"""Validate the installed Resonance clips, kick alignment and HOME phrase timing."""

from math import atan2, degrees, dist
import struct
from unittest.mock import patch

import resonance as move
import resonance_art as art
from effects import nsbma
from hissatsu_kit import api, node_list, world_point
from kaen_ippitsu_art import _extract_raw_wave
from nitro import nsbtx
from nitro.author import build_nsbca, ctb


def test_command():
    cmd = move.GameData().load_commands()[move.SLOT]
    assert (cmd["name"], cmd["actCode"]) == ("レゾナンス", move.ACT)
    assert (cmd["category"], cmd["element"], cmd["tpCost"], cmd["power"]) == (7, 2, 46, 73)
    assert not cmd["partnerCount"] and not cmd["conditionIdx"]
    assert move.Store().load(move.ACT)["text"] == move.script()
    stage = move.script().split('play_ball_clip 0, "02_bl"')[1].split('op_3048 "02_cm"')[0]
    assert "op_3071 0.0, 2000.0, 0.0, 0.0" in stage


def test_nameplates():
    def check(pattern, ink, pieces):
        def read(command):
            return move.kit.read_png(move.DATA/pattern.format(command))

        width, height, rows, palette = read(move.SLOT)
        stock_width, stock_height, _, stock_palette = read(147)
        assert (width, height, palette) == (stock_width, stock_height, stock_palette)
        expected = {}
        for command, left, right, start in pieces:
            glyph = move.kit.cut_glyph(move.DATA/pattern.format(command), ink, left, right)
            expected.update({(start+x, y): value for (x, y), value in glyph.items()})
        assert expected == {(x, y): v for y, row in enumerate(rows) for x, v in enumerate(row) if v in ink}
        return rows

    banners = move.DATA/"pic3d/script/mbv_c"
    assert (banners/f"mbv_c{move.SLOT}.json").read_bytes() == (banners/"mbv_c147.json").read_bytes()
    check("pic3d/script/mbv_c/mbv_c{}.png", move.kit.BANNER_INK,
          [(266, 11, 25, 10), (147, 52, 72, 27), (140, 32, 49, 50), (378, 111, 152, 70)])
    menu = check("pic2d/cmd/mbd_c/mbd_c{:08d}.png", move.kit.PLATE_INK,
                 [(231, 19, 26, 9), (147, 32, 43, 18), (140, 18, 26, 30), (378, 55, 73, 39)])
    assert all(menu[y][x] in move.kit.PLATE_INK for x in (26, 28) for y in (2, 3, 4))


def test_effect_art():
    installed = set()
    for slot in move.EFFECTS:
        model = api.read(f"effect3d/eff/eff{move.ACT}0{slot}.pac/01.nsbmd")
        bank = nsbtx.read_tex0(model, nsbtx.find_tex0(model))
        for name, texture in bank["textures"].items():
            expected = art.texture(name)
            assert all(texture[key] == expected[key] for key in ("width", "height", "format"))
            start = bank["texData"] + texture["offset"]
            palette = bank["palData"] + bank["palettes"][name]
            assert model.startswith(expected["texels"], start), name
            assert model.startswith(expected["palette"], palette), name
            installed.add(name)
    assert installed == set(art.STOCK) | {"horizon", "profile"}


def test_stage():
    folder = f"effect3d/eff/eff{move.ACT}01.pac"
    model = api.read(f"{folder}/01.nsbmd")
    bank = nsbtx.read_tex0(model, nsbtx.find_tex0(model))
    assert "profile" in bank["textures"]
    width, height, pixels = nsbtx.decode(bank, "horizon", "horizon")
    for strip in art.dusk():
        def row(left, right, u):
            v = move.kit.lerp(strip[left][1][1], strip[right][1][1], u)
            return min(height-1, int(height*v))

        for x in range(width):
            for y in range(row(3, 2, x/width), row(0, 1, x/width)+1):
                offset = 4*(y*width+x)
                red, green, blue = pixels[offset:offset+3]
                assert green <= max(red, blue), (x, y)
    anim = nsbma.decode(api.read(f"{folder}/04.nsbma"))["anims"][0]
    alpha = {m["name"]: m["alpha"]["data"] for m in anim["materials"]}
    assert all(alpha["dusk"])
    assert "sky" not in alpha
    assert not any(alpha["face"][move.HIT-move.PLANT:])
    for band in range(8):
        groove = alpha[f"groove{band}"]
        assert all(groove[move.BRACE-move.PLANT:move.HIT-move.PLANT])
        assert not any(groove[move.HIT-move.PLANT:])


def test_charge():
    path = f"effect3d/eff/eff{move.ACT}02.pac/04.nsbma"
    materials = nsbma.decode(api.read(path))["anims"][0]["materials"]
    alpha = {m["name"]: m["alpha"]["data"] for m in materials}
    taps = [t for t, _, _ in move.ROLLS] + [move.CROSS, move.FLICK]
    for name in ("crescent0", "crescent1"):
        shell = alpha[name]
        assert shell[0] == 0
        assert all(shell[t+4] > shell[t] for t in taps)
        assert all(a <= b for a, b in zip(shell[:move.FLICK+4], shell[1:]))
        assert shell[move.BRACE] == 30
    for name in ("core", "crescent0", "crescent1", "charge", "key"):
        assert not any(alpha[name][move.HIT:])


def test_trail():
    folder = f"effect3d/eff/eff{move.ACT}03.pac"
    model = api.read(f"{folder}/01.nsbmd")
    assert "profile" not in nsbtx.read_tex0(model, nsbtx.find_tex0(model))["textures"]
    anim = nsbma.decode(api.read(f"{folder}/04.nsbma"))["anims"][0]
    alpha = {m["name"]: m["alpha"]["data"] for m in anim["materials"]}
    for i, frame in enumerate(range(move.TURN, move.END+1)):
        for part in ("bow", "nose", "point", "fin0", "fin1"):
            assert (alpha[part][i] > 0) == (frame > move.HIT)
        for band in range(8):
            assert (alpha[f"band{band}"][i] > 0) == (alpha["nose"][i] > 0)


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


def test_original_motion():
    with patch.object(api, "motion_json", side_effect=AssertionError("Unexpected source animation")):
        for size in range(3):
            joints = move.player(size)
            data = build_nsbca("pcm", move.FRAMES, list(joints.values()))
            assert data == api.read(f"model/char/pcm/pcm{move.ACT}0{size}.pac/02.nsbca")


def test_contact():
    def tracks(model, motion):
        keys = api.motion_json(motion)["anims"][0]["joints"]
        return {node["name"]: track for node, track in zip(node_list(model), keys)}

    motion = tracks("model/obj/ball_nsbmd/ball00000001.nsbmd",
                    f"model/pac/bal_pac/bal{move.ACT}01.pac/02.nsbca")
    ball = motion["waist"]["t"]
    assert all(abs(ball[f][1]-2) < .001 for f in range(move.SCOOP+1))
    assert all(ball[f][1] < ball[f+1][1] for f in range(move.SCOOP, move.PUSH_OFF))
    assert ball[move.WINDUP][0] < 0 < ball[move.CROSS][0]
    assert ball[move.CROSS][0] > ball[move.PULLBACK][0]+2
    assert ball[move.WINDUP][2] > ball[move.PULLBACK][2]+1
    boots = {s: [f"leg{i}{s}" for i in (3, 2, 1)] + ["waist", "root"] for s in "RL"}
    hand = ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"]
    for size in range(3):
        player = tracks(f"model/char/pbb/pbb00{size:02}00.nsbmd", f"model/char/pcm/pcm{move.ACT}0{size}.pac/02.nsbca")

        def point(chain, f, local=(0, 0, 0)):
            return world_point(player, chain, f, local)

        for f in range(move.PUSH_OFF+1):
            floor = min(point(boot, f, move.SOLE)[1] for boot in boots.values())
            assert abs(floor) < .01, (size, f, floor)
        palm = point(move.LEFT_HAND, move.BRACE)
        assert abs(palm[1]-move.WRIST_HEIGHT) < .01
        for f in range(move.PUSH_OFF+1, move.EXIT):
            assert all(point(boot, f, move.SOLE)[1] > 0 for boot in boots.values())
            if f >= move.BRACE:
                assert dist(point(move.LEFT_HAND, f), palm) < .015
                assert point(move.HEAD, f)[1] > 6
        hips = [point(("waist", "root"), f) for f in range(move.BRACE, move.HIT+1)]
        rotation = hips[move.TURN-move.BRACE:]
        assert all(dist(a, b) > .3 for a, b in zip(rotation, rotation[1:]))
        for axis in (0, 2):
            sweep = [hip[axis]-palm[axis] for hip in hips]
            assert min(sweep) < -3 and max(sweep) > 3
        for chain, local in ((boots["R"], move.INSTEP), (boots["L"], move.INSTEP), (hand, (0, 0, 0))):
            angles = []
            for f in range(move.TURN, move.EXIT+1):
                x, _, z = move.sub3(point(chain, f, local), palm)
                angles.append(degrees(atan2(z, -x)))
            steps = [(b-a+180)%360-180 for a, b in zip(angles, angles[1:])]
            assert min(steps) > 0, (size, chain[0], min(steps))
            assert all(abs(a-b) < 5 for a, b in zip(steps, steps[1:])), (size, chain[0])
        approach = [dist(point(boots["R"], f, move.INSTEP), ball[f]) for f in range(move.HIT-15, move.HIT+1)]
        assert all(a > b for a, b in zip(approach, approach[1:])), size
        for (t, _, _), side in zip(move.ROLLS, "RLRLRLR", strict=True):
            for f in range(t, t+3):
                assert dist(point(boots[side], f, move.SOLE), move.add3(ball[f], [0, 2, 0])) < .015
        support = point(boots["L"], move.WINDUP, move.SOLE)
        for f in range(move.WINDUP, move.PUSH_OFF+1):
            assert dist(point(boots["L"], f, move.SOLE), support) < .015
        for f in range(move.PULLBACK, move.SCOOP+1):
            for contact in (move.SOLE, move.INSTEP):
                assert dist(point(boots["R"], f, contact), ball[f]) >= 1.985
        for f in range(move.WINDUP, move.PULLBACK+1):
            assert dist(point(boots["R"], f, move.SOLE), move.add3(ball[f], [0, 2, 0])) < .015
        for f in range(move.SCOOP, move.FLICK+1):
            assert abs(dist(point(boots["R"], f, move.INSTEP), ball[f])-2) < .015
        follow = [point(boots["R"], f, move.INSTEP)[1] for f in range(move.FLICK, move.PUSH_OFF+1)]
        assert all(a < b for a, b in zip(follow, follow[1:]))
        flick = point(boots["R"], move.FLICK, move.INSTEP)
        assert dist(flick, move.sub3(ball[move.FLICK], [0, 2, 0])) < .015
        for f in range(move.WINDUP, move.DRAW):
            head = point(move.HEAD, f)
            for arm in (hand, move.LEFT_HAND):
                wrist = point(arm, f)
                assert wrist[1] < head[1] and dist(wrist, head) > 4
        reach = point(hand, 107)
        assert reach[2] > point(move.HEAD, 107)[2]+3
        assert reach[0] > max(point(hand, 96)[0], point(hand, 119)[0])+4
        for f in range(move.HIT-1, move.RELEASE+1):
            strike = point(boots["R"], f, move.INSTEP)
            radius = 2*motion["add"]["s"][f][2]
            if f == move.HIT:
                assert dist(strike, move.sub3(ball[f], [0, 0, radius])) < .015
                assert point(("waist", "root"), f)[0]-strike[0] > 5
            else:
                assert ball[f][2]-radius-strike[2] > 1
        for f in range(move.PUSH_OFF, move.CHASE):
            assert dist(point(move.HEAD, f), ball[f]) > 8
    launch = [ball[f+1][2]-ball[f][2] for f in range(move.HIT, move.RELEASE+1)]
    assert launch[0] > 4 and all(a < b for a, b in zip(launch, launch[1:]))
    assert all(b[2] > a[2] for a,b in zip(ball[move.RELEASE:], ball[move.RELEASE+1:]))
    camera = tracks("model/pac/cmr/cmr10002000.pac/00.nsbmd", f"model/pac/cmr/cmr{move.ACT}00.pac/01.nsbca")
    eye = camera["eye"]
    for f in (move.WINDUP, move.DRAW):
        for node in ("eye", "lookat"):
            positions = camera[node]["t"]
            assert dist(positions[f-1], positions[f]) < 2
    screen_x = []
    assert move.CUTS[-1][1] < move.HIT < move.CUTS[-1][2] == move.END
    assert (move.END - move.HIT)/30 == 1.7
    for f in range(move.HIT, move.END+1):
        offset = move.sub3(ball[f], eye["t"][f])
        basis = eye["r"][f]
        depth = -move.kit.dot(offset, basis[6:])
        assert depth > 0
        screen_x.append(move.kit.dot(offset, basis[:3])/depth)
    assert all(b < a for a, b in zip(screen_x, screen_x[1:]))
    speed = [ball[f][2]-ball[f-1][2] for f in range(move.CHASE, move.END+1)]
    assert all(b > a for a, b in zip(speed, speed[1:]))
    assert speed[-1] > 1.8*speed[0]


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
    test_nameplates()
    test_effect_art()
    test_stage()
    test_charge()
    test_trail()
    test_clips()
    test_original_motion()
    test_contact()
    test_phrases()
    print("Resonance command, nameplates, effect art, eight clip tables, three player rigs and four phrases passed")
