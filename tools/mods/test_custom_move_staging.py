"""Check custom move choreography and packed cutscene tracks."""

import json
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
import seven_seed_burn
import tempest_break
import the_crest
import the_garrison
import ultima_hand
from actscript.store import Store
from effects import nsbma, nsbta
from gamedata import GameData
from hissatsu_kit import DATA
from nitro import model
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


def test_link_shooter():
    game = GameData()
    command = game.load_commands()[84]
    assert (command['name'], command['category'], command['power']) == ('リンクシューター', 9, 120)
    assert command['description'] == 'チェイン加算と\n連携弾が２０％増'
    players = {p['unitNo']: p for p in game.load_players()}
    for unit in (460, 3958):
        assert (players[unit]['learn2Command'], players[unit]['learn2Level']) == (84, 36)


def test_tempest_partners():
    command = GameData().load_commands()[tempest_break.SLOT]
    assert command["partnerCount"] == 2
    assert [(command[f"partner{i}Param"], command[f"partner{i}Value"]) for i in (1, 2)] == [(15, 2), (15, 4)]


def test_raiou_partners():
    command = GameData().load_commands()[raiou_inferno.SLOT]
    assert command["partnerCount"] == 2
    assert [(command[f"partner{i}Param"], command[f"partner{i}Value"]) for i in (1, 2)] == [(14, 483), (14, 468)]
    script = Store().source(command["actCode"])
    assert "set &L1, op_4009()" in script
    assert "set &L2, op_408b(L1, 487, 0)" in script
    assert "set &L3, op_408b(L1, 487, 1)" in script
    assert re.findall(r'play_player_clip (L\d), 0, "([^"]+)"', script) == [
        ("L1", "00_at_s0"), ("L3", "00_at_b1"),
        ("L2", "02_at_b0"), ("L2", "03_at_b0"), ("L2", "04_at_b0")]


def test_evolved_banners():
    folder = DATA / "pic3d/script"

    def banner_width(name):
        png = (folder / "mbv_c" if name.startswith("mbv_c") else folder) / (name + ".png")
        texture_width, _, rows, _ = kit.read_png(png)
        meta = png.with_suffix(".json")
        cell = json.loads(meta.read_text())["Cells"][0] if meta.exists() else {"x": 0, "w": texture_width}
        start, width = cell["x"], cell["w"]
        columns = [x for x in range(width) if any(row[start + x] for row in rows)]
        assert max(columns[0], width - 1 - columns[-1]) <= 10, name
        return width

    for act in (DATA / "script/act").glob("*.act"):
        source = act.read_text()
        if "nameplate_create 0," not in source:
            continue
        assert "op_3087 0, 50, 0" in source, act
        names = re.findall(r'load_sprite 0, "(mbv\w+)"', source)
        if not names:
            assert 'op_40d8("mbv_c%d"' in source, act
            widths = [192]  # Either player's move can be selected at runtime.
        else:
            widths = [banner_width(name) for name in names]

        positions = re.findall(r"(?:set_sprite_pos|move_sprite) 0, (-?\d+),", source)
        assert "128" in positions, act
        for width in widths:
            # The engine shifts the anchor by half an icon in whole percent.
            shift = 2400 // width
            extent = max((width * (50 + shift) + 99) // 100, width * (50 - shift) // 100 + 48)
            assert extent <= 128, act
            for x in map(int, positions):
                assert x == 128 or x + extent <= 0 or x - extent >= 256, (act, x, extent)


def test_tp_drain():
    store = Store()
    gauge = {5: "1", 6: "1", 7: "3", 8: "2"}
    codes = set(store.codes())
    for move in GameData().load_commands():
        act = move["actCode"]
        if not 109000 <= act < 110000:
            continue
        variants = codes.intersection(range(act, act + 10))
        variants.add(act)
        if move["actCodeAlt"]:
            variants.add(move["actCodeAlt"])
        for code in sorted(variants):
            script = store.source(code)
            assert script.count("op_3078 ") == script.count("op_3079") == 1, code
            paths = [script]
            if move["category"] == 8 and "switch L2 {" in script:
                shared, saved, missed = re.split(r"case 2, [01]\n", script)
                paths = [shared + saved, shared + missed]
            for path in paths:
                drains = re.findall(r"op_3077 (\d+)", path)
                assert drains == [gauge[move["category"]]], (code, drains)
                assert path.index("op_3079") < path.index("op_3077"), code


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
    assert all(max(s) == min(s) for s in ball["s"][hit:absorbed])
    beam = DATA / f"effect3d/eff/eff{act}03.pac"
    core = joints(beam / "03.nsbca")[1]
    first, _, _ = clips(beam / "02.ctb")["04_ef"]
    _, end, _ = clips(beam / "02.ctb")["05_ef"]
    assert min(core["s"][first]) > 0
    assert core["t"][end][2] > core["t"][first][2] > ball["t"][hit][2]
    assert dist(core["t"][end], dark_legacy.beam_head(dark_legacy.T_END)) < .1
    radii = [s[0] for s in core["s"][first:end+1]]
    assert radii == sorted(radii)
    assert [name for _, _, name in dark_legacy.CUES] == [
        "stomp_hit", "swirls_5x", "orb_merge", "kick_pressure", "beam_release"]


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


def test_crest_trail():
    move = the_crest
    ball = joints(ball_folder(move.ACT) / "02.nsbca")[2]["t"]
    trail = joints(DATA / f"effect3d/eff/eff{move.ACT}03.pac/03.nsbca")
    parts = move.trail_effect([move.primary_eye(f) for f in range(move.FRAMES)])
    for part, track in zip(parts[:5], trail[1:6], strict=True):
        tips = [p for poly in part.polygons for p, uv, colour in poly if p[2] > .92 * move.TRAIL_NOSE_LENGTH]
        assert tips, part.name
        for f in range(move.k(move.T_RELEASE)+1, move.FRAMES):
            for p in tips:
                scaled = [v*s for v, s in zip(p, track["s"][f])]
                tip = kit.add3(track["t"][f], kit.apply3(scaled, track["r"][f]))
                assert dist(tip, ball[f]) < 1, (part.name, f)


def test_gehenna_ground():
    folder = DATA / f"effect3d/eff/eff{gehenna.ACT}04.pac"
    for layer in joints(folder / "03.nsbca")[2:4]:
        height = [s[1] for s in layer["s"]]
        assert height == sorted(height)
        assert height[-1] == 1


def test_keeper_lightning():
    def tracks(act):
        folder = DATA / f"effect3d/eff/eff{act}02.pac"
        rig = model.decode((folder / "01.nsbmd").read_bytes())["models"][0]
        motion_tracks = joints(folder / "03.nsbca")
        by_name = {node["name"]: track for node, track in zip(rig["nodes"], motion_tracks, strict=True)}
        return by_name["bolt0"], by_name["bolt1"]

    def check(bolts, i, glove, wrist, scale):
        for bolt in bolts:
            base = kit.scale3(bolt["t"][i], scale)
            axis = kit.apply3([0, bolt["s"][i][1], 0], bolt["r"][i])
            assert dist(base, glove) < .02, i
            assert dist(kit.add3(base, axis), wrist) < .1, i

    pose = gehenna.keeper(0)
    chain = ["arm3R", "arm2R", "arm1R", "chest", "waist", "root"]
    bolts = tracks(gehenna.ACT)
    for i, f in enumerate(gehenna.clip_frames(gehenna.EFFECTS[2])[0]):
        if gehenna.OPEN <= f < gehenna.HIT:
            glove = kit.world_point(pose, chain, f, [-1, 0, 0])
            center, rot, size = gehenna.hand(f)
            wrist = kit.add3(center, kit.apply3(kit.scale3([0, -6, -3.6], size), rot))
            check(bolts, i, glove, wrist, 32)

    move = ultima_hand
    bolts = tracks(move.ACT)
    nodes = kit.node_list("model/char/pbb/pbb000000.nsbmd")
    move._compute_ref_hand_tracks(move.build_keeper_joints(nodes))
    for i in range(move.ke(move.T_HAND_OPEN), move.EF_FRAMES):
        f = move.ef_to_main_frame(i)
        if move.is_fail_frame(f):
            if move.fail_dt(f) >= move.FAIL_SHATTER_DT:
                assert all(max(bolt["s"][i]) == 0 for bolt in bolts)
                continue
        elif f > move.k(move.T_DISSIPATE_START):
            continue
        check(bolts, i, move.right_fist_at(f), move.hand_state_at(f)[5], 1)


def test_lightning_motion():
    def scroll_rates(effect, clip, material):
        folder = DATA / f"effect3d/eff/eff{effect}.pac"
        start, end, rate = clips(folder / "02.ctb")[clip]
        anim = nsbta.decode((folder / "05.nsbta").read_bytes())["anims"][0]
        track = next(m for m in anim["materials"] if m["name"] == material)
        v = track["transT"]["data"]
        return [(v[i+1]-v[i])*rate for i in range(start, end)]

    summon = scroll_rates(10300001, "01_ef", "Material")[0]
    clash = scroll_rates(10300001, "03_ef", "Material36")[0]
    for effect, holds in ((10972002, ("03_ef",)), (10992002, ("04_ef", "04_ef_1"))):
        for bolt in ("bolt0", "bolt1"):
            assert all(abs(v-summon) < 1 for v in scroll_rates(effect, "01_ef", bolt))
            for clip in holds:
                assert all(abs(v-clash) < 1 for v in scroll_rates(effect, clip, bolt))


def test_ultima_catch_rings():
    move = ultima_hand

    def alpha_tracks(slot):
        path = DATA / f"effect3d/eff/eff{move.ACT}{slot:02}.pac/04.nsbma"
        materials = nsbma.decode(path.read_bytes())["anims"][0]["materials"]
        return {m["name"]: m["alpha"]["data"] for m in materials}

    hand = alpha_tracks(1)["godhand"]
    start = move.ke(move.T_DISSIPATE_START)
    arrival = next(i for i in range(start, move.EF_FAIL_0) if hand[move.ef_to_main_frame(i)] == 0)
    rings = alpha_tracks(4)
    for name in ("rec_rg1", "rec_rg2"):
        assert next(i for i, alpha in enumerate(rings[name]) if alpha) == arrival, name
        assert not any(rings[name][move.EF_FAIL_0:])
    assert alpha_tracks(5)["rr00"][arrival] > 0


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


def test_wall_approach():
    def approach(folder, name):
        start = clips(folder / "01.ctb")[name][0]
        length = castle_wall.k(castle_wall.T_OPP_KNOCK - castle_wall.T_CUT3)
        positions = joints(folder / "02.nsbca")[2]["t"][start:start + length + 1]
        assert all(0 < a[2] - b[2] < 6 for a, b in zip(positions, positions[1:])), folder
        return positions

    ball = approach(ball_folder(castle_wall.ACT, 0), "03_bl")
    for body in range(3):
        runner = approach(DATA / f"model/char/pcm/pcm{castle_wall.ACT}{body:02}.pac", "03_at_s0")
        assert all(3 < player[2] - point[2] < 15 for player, point in zip(runner, ball)), body
        assert abs(runner[-1][2] - 25) < 2, body


def test_seed_activation():
    move = seven_seed_burn
    camera = clips(camera_folder(move.ACT) / "02.ctb")
    assert sum(camera[f"0{i}_cm"][1] - camera[f"0{i}_cm"][0] for i in range(3)) == 156
    for frame, count in ((78, 4), (105, 7)):
        assert sum(move.seed_world_at(i, frame)[2] > .99 for i in range(7)) == count
        assert move.camera_roll_at_frame(frame) == 0
    for frame in range(move.k(move.T_CUT1), move.k(move.T_CUT2)):
        pose = move._keeper_pose_main(frame / move.KF)
        assert pose["waist_r"][1] == 0 and pose["arm2L"][1] == -126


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
    test_link_shooter()
    test_tempest_partners()
    test_raiou_partners()
    test_evolved_banners()
    test_tp_drain()
    test_field_shots()
    test_barrel_chase()
    test_void_conversion()
    test_signature_beats()
    test_lion_run()
    test_crest_shape()
    test_crest_trail()
    test_gehenna_ground()
    test_keeper_lightning()
    test_lightning_motion()
    test_ultima_catch_rings()
    test_keeper_cameras()
    test_wall_approach()
    test_seed_activation()
    test_block_poses()
    print("Custom move staging checks passed")
