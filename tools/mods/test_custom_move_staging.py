"""Check custom move choreography and packed cutscene tracks."""

from math import dist
import re

import castle_wall
import constructionman
import dark_legacy
import fire_hashira
import gehenna
import genjuu_storm
import goose_cannon
import hissatsu_kit as kit
import pacific_state
import raiou_inferno
import resonance
import royal_crest
import the_crest
import the_garrison
import ultima_hand
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA
from nitro.author import ctb, motion


def clips(path):
    records = ctb.parse(path.read_bytes())["records"]
    return {name: (start // 4096, end // 4096, speed / 4096)
            for name, start, end, speed in (r["args"] for r in records if r["id"] == ctb.ID_CLIP)}


def joints(path):
    return motion.decode(path.read_bytes())["anims"][0]["joints"]


def ball_folder(act, slot=1):
    return DATA / f"model/pac/bal_pac/bal{act}{slot:02}.pac"


def camera_folder(act):
    return DATA / f"model/pac/cmr/cmr{act}00.pac"


def test_field_shots():
    store = Store()
    commands = GameData().load_commands()
    for command in (466, 467, 475, 477, 483, 484, 487, 489, 490, 492, 494, 496):
        act = commands[command]["actCode"]
        folder = ball_folder(act)
        ranges = clips(folder / "01.ctb")
        track = joints(folder / "02.nsbca")[2]["t"]
        for code in (act, act+9) if command in (466, 483, 494) else (act,):
            script = store.source(code)
            last = re.findall(r'play_ball_clip 0, "([^"]+)"', script)[-1]
            first, end, _ = ranges[last]
            path = track[first:end+1]
            assert all(y > 0 and z <= 522 for x, y, z in path), (command, code)
            assert path[-1][2] > path[-2][2], (command, code)


def test_barrel_chase():
    act = pacific_state.ACT
    ball = joints(ball_folder(act) / "02.nsbca")[2]["t"]
    camera = joints(camera_folder(act) / "01.nsbca")
    eye, aim = camera[1]["t"], camera[3]["t"]
    for f in range(pacific_state.SKIP, len(ball)):
        assert ball[f][2] < 605
        assert dist(eye[f], ball[f]) < 100
        assert dist(aim[f], ball[f]) < 10


def test_void_conversion():
    act = dark_legacy.ACT
    ball = joints(ball_folder(act) / "02.nsbca")[2]
    hit = dark_legacy.k(dark_legacy.T_IMPACT)
    absorbed = dark_legacy.k(dark_legacy.T_ABSORBED)
    assert min(ball["s"][hit]) > 0
    assert all(dist(p, ball["t"][hit]) < .001 for p in ball["t"][hit:])
    assert all(max(scale) == 0 for scale in ball["s"][absorbed:])
    beam = DATA / f"effect3d/eff/eff{act}03.pac"
    core = joints(beam / "03.nsbca")[1]
    first, _, _ = clips(beam / "02.ctb")["04_ef"]
    _, end, _ = clips(beam / "02.ctb")["05_ef"]
    assert min(core["s"][first]) > 0
    assert core["t"][end][2] > core["t"][first][2] > ball["t"][hit][2]
    assert dist(core["t"][end], dark_legacy.beam_head(dark_legacy.T_END)) < .1


def test_signature_beats():
    def ticks(act, name):
        start, end, rate = clips(camera_folder(act) / "02.ctb")[name]
        return (end-start)/rate

    assert abs(sum(ticks(resonance.ACT, f"0{i}_cm") for i in range(6))-476) < 1
    assert abs(ticks(royal_crest.ACT, "02_cm")-38) < 1
    assert abs(ticks(royal_crest.ACT, "03_cm")-32) < 1
    assert ticks(goose_cannon.ACT, "05_cm") >= 108
    act = genjuu_storm.ACT
    first, last, _ = clips(ball_folder(act, 0) / "01.ctb")["04_bl"]
    assert first < genjuu_storm.GLINT < last
    assert 'op_3048 "04_cm"' in Store().source(act)


def test_lion_run():
    move = raiou_inferno
    frames = range(move.k(move.T_LION_DASH), move.k(move.T_LION_LEAP) + 1)
    for side in (-1, 1):
        path = [move._lion_kin(f / move.KF, side)["pos"][2] for f in frames]
        steps = [b-a for a, b in zip(path, path[1:])]
        assert min(steps) > 0 and min(steps) > .9 * max(steps)


def test_crest_shape():
    for act in (the_crest.ACT, royal_crest.ACT):
        scales = joints(ball_folder(act) / "02.nsbca")[2]["s"]
        assert all(.90 <= min(s) and max(s) <= 1.13 for s in scales), act
        assert scales[-1] == [1, 1, 1]


def test_keeper_cameras():
    sequences = {
        gehenna.ACT: ("03_cm", "04_cm", "05_cm", "06_cm"),
        ultima_hand.ACT: ("00_cm", "01_cm", "02_cm", "03_cm", "04_cm", "05_cm"),
    }
    for act, cuts in sequences.items():
        folder = camera_folder(act)
        camera = joints(folder / "01.nsbca")
        ranges = clips(folder / "02.ctb")
        transitions = list(zip(cuts, cuts[1:]))
        if act == ultima_hand.ACT:
            transitions.append(("03_cm", "04_cm_1"))
        for previous, following in transitions:
            end, start = ranges[previous][1], ranges[following][0]
            for node in (1, 3):
                path = camera[node]["t"]
                assert dist(path[end], path[start]) < 10, (act, following, node)


def test_block_poses():
    def stationary(track, names, start, end):
        for name in names:
            for channel in ("r", "t", "s"):
                values = track[name].get(channel)
                if values:
                    assert all(dist(values[start], p) < .001 for p in values[start:end+1]), (name, channel)

    for body in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{body:02d}00.nsbmd")
        wall = castle_wall.defender_track(nodes, body)
        support = ["leg3R", "leg2R", "leg1R", "waist"]
        frames = range(castle_wall.k(castle_wall.T_CUT2), castle_wall.k(castle_wall.T_CUT3))
        feet = [kit.world_point(wall, support, f) for f in frames]
        assert all(dist(foot, feet[0]) < .001 for foot in feet), body

        flat = constructionman.attacker(nodes, body)
        stationary(flat, flat.keys(), constructionman.STOMP + 1, constructionman.C5_E)
        pillar = fire_hashira.build_defender_joints(nodes, body)
        stationary(pillar, ("waist", "chest", "leg1R", "leg2R"),
                   fire_hashira.k(fire_hashira.T_LIFT_LOCK), fire_hashira.k(fire_hashira.T_COIL))
        for side in (-1, 1):
            helper = the_garrison.partner_defender_track(nodes, side)
            stationary(helper, ("waist", "chest"), 0, the_garrison.k(the_garrison.T_PORTRAIT_R_END))


if __name__ == "__main__":
    test_field_shots()
    test_barrel_chase()
    test_void_conversion()
    test_signature_beats()
    test_lion_run()
    test_crest_shape()
    test_keeper_cameras()
    test_block_poses()
    print("Custom move staging checks passed")
