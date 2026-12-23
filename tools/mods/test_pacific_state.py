"""Check the packed Pacific State clips, the scoop, pop and diving heel strike and the music edits."""

import struct
import zlib
from unittest.mock import patch
from math import dist

import pacific_state as move
from effects import nsbma, nsbta
from hissatsu_kit import PLATE_INK, api, billboard, dot, node_list, read_png, sub3, world_point
from kaen_ippitsu_art import _extract_raw_wave
from miniature_heaven_art import stock_texture
from nitro import nsbmd, nsbtx
from nitro.author import ctb


def test_install():
    cmd = move.GameData().load_commands()[move.SLOT]
    assert (cmd["name"], cmd["actCode"], cmd["actCodeAlt"]) == (move.NAME, move.ACT, 0)
    assert (cmd["category"], cmd["element"], cmd["flags"], cmd["partnerCount"]) == (7, 1, 1, 0)
    assert (cmd["tpCost"], cmd["power"]) == (48, 88)
    assert move.Store().load(move.ACT)["text"] == move.script()
    assert move.script().count("move_sprite 0,") == 2
    assert move.script().index('"04_at_s0"') < move.script().index("move_sprite 0, -104") < move.script().index('"05_at_s0"')

    def check(path, suffix, active=range(len(move.CUTS))):
        records = ctb.to_json(ctb.parse(api.read(path)))["records"][1:-1]
        clips = [(name, (end-start)/4096, speed/4096) for name, start, end, speed in (r["args"] for r in records)]
        assert [(name, length) for name, length, _ in clips] == [
            (n+suffix, b-a) for n, a, b in move.CUTS if int(n) in active]
        assert all(speed == .5 for _, _, speed in clips)

    check(f"model/pac/cmr/cmr{move.ACT}00.pac/02.ctb", "_cm")
    check(f"model/pac/bal_pac/bal{move.ACT}01.pac/01.ctb", "_bl")
    for size in range(3):
        check(f"model/char/pcm/pcm{move.ACT}0{size}.pac/01.ctb", "_at_s0")
    for slot, active in move.EFFECTS.items():
        folder = f"effect3d/eff/eff{move.ACT}0{slot}.pac"
        check(folder+"/02.ctb", "_ef", active)
        materials = nsbma.decode(api.read(folder+"/04.nsbma"))["anims"][0]["materials"]
        for material in materials:
            assert max(material["alpha"]["data"]) <= 30, (slot, material["name"])


def test_nameplates():
    banners = move.DATA/"pic3d/script/mbv_c"
    banner = banners/f"mbv_c{move.SLOT}.png"
    assert banner.with_suffix(".json").read_bytes() == (banners/"mbv_c157.json").read_bytes()
    _, _, title, palette = read_png(banner)
    assert palette == read_png(banners/"mbv_c157.png")[3]
    columns = [x for x, col in enumerate(zip(*title)) if any(col)]
    assert columns == list(range(columns[0], 160-columns[0]))

    plates = move.DATA/"pic2d/cmd/mbd_c"
    width, height, plate, palette = read_png(plates/f"mbd_c{move.SLOT:08d}.png")
    _, _, patriot, reference_palette = read_png(plates/"mbd_c00000157.png")
    assert (width, height, palette) == (112, 16, reference_palette)
    assert all(not any(row[88:]) and not PLATE_INK.intersection(row[:8]) for row in plate)

    def long_shot(rows):
        return {(x, y) for y, row in enumerate(rows) for x, color in enumerate(row) if color == 4}

    assert long_shot(plate) == long_shot(patriot) != set()


def test_effect_textures():
    sources = {
        1: [(10045002, "nami_awa"), (10420001, "eff104200_07"),
            (10403001, "eff104030_05"), (10045002, "nami_giza"), (10045002, "nami_awa_b")],
        2: [(10418001, "pala_impact_05"), (10222001, "ryusei_circle"),
            (10006001, "grenade_s_04"), (10011001, "snake_s_05")],
        3: [(10403001, "eff104030_03"), (10146001, "w_veil_02"), (10248001, "eff102480_02"),
            (10319001, "tsunami_w_05"), (10319001, "tsunami_w_06"), (10080001, "megane_impact"),
            (10045002, "nami_awa")],
    }
    for slot, textures in sources.items():
        path = f"effect3d/eff/eff{move.ACT}0{slot}.pac/01.nsbmd"
        for code, name in textures:
            assert stock_texture(name, path, name, name) == move.art.stock(code, name)

    def sea_pixels(code, palette):
        raw = api.read(f"effect3d/eff/eff{code}.pac/01.nsbmd")
        bank = nsbtx.read_tex0(raw, nsbtx.find_tex0(raw))
        return nsbtx.decode(bank, "nami_sea", palette)

    for slot, surfaces in [(1, ("sea", "slope", "current")), (3, ("bank",))]:
        code = move.ACT*100+slot
        assert sea_pixels(code, "nami_sea") == sea_pixels(10045001, "nami_sea_pl")
        model = nsbmd.parse(api.read(f"effect3d/eff/eff{code}.pac/01.nsbmd"))["models"][0]
        textures = {m["name"]: m["texture"] for m in model["materials"]}
        assert all(textures[name] == "nami_sea" for name in surfaces)


def test_sleeve_art():
    for name, slot, width, height in [("yellow", 1, 128, 128), ("breaker", 1, 128, 128),
                                      ("cover", 1, 256, 128), ("wax", 2, 64, 64)]:
        path = f"effect3d/eff/eff{move.ACT}0{slot}.pac/01.nsbmd"
        packed = stock_texture(name, path, name, name)
        packed.pop("transparent0")
        assert packed == move.art.painted_texture(name)
        assert (packed["width"], packed["height"]) == (width, height)
        assert packed["format"] == move.art.effectmodel.FORMAT_A3I5
        alpha = [v >> 5 for v in packed["texels"]]
        if name == "wax":
            assert all(alpha[i] == 0 for i in (0, width-1, -width, -1))
            assert alpha[(height//2)*width + width//2] == 7
            assert any(0 < a < 7 for a in alpha)
        else:
            assert min(alpha) == 7


def water_rig(folder):
    model = nsbmd.parse(api.read(folder+"/01.nsbmd"))["models"][0]
    tracks = api.motion_json(folder+"/03.nsbca")["anims"][0]["joints"]
    bones = {node["name"]: track for node, track in zip(model["nodes"], tracks, strict=True)}
    _, slots, draws = nsbmd.run_sbc(model)

    def joints_for(surface):
        draw = next(d for d in draws if model["shapes"][d["shape"]]["name"] == surface)
        shape = model["shapes"][draw["shape"]]
        triangles = nsbmd.run_display_list(shape["dl"], model["posScale"], draw["slot"])
        used = {v[-1] for tri in triangles for v in tri}
        return [model["nodes"][slots[i]["node"]]["name"] for i in sorted(used)]

    return bones, joints_for


def test_breaker():
    folder = f"effect3d/eff/eff{move.ACT}01.pac"
    bones, joints_for = water_rig(folder)
    sections = [f"rib{i}" for i in range(move.art.SECTIONS+1)]
    for surface in ("lip", "edge", "churn", "sea", "current", "streaks"):
        expected = [f"swell{i}" for i in range(len(move.art.SWELL_X))] if surface == "sea" else sections
        assert joints_for(surface) == expected

    def heights(f):
        return [bones[name]["t"][f-move.CUTS[1][1]][1] for name in sections]

    assert max(heights(52)) < 8
    assert heights(65)[-1] > 45
    assert heights(78)[-1] < heights(78)[move.art.SECTIONS//2]-25
    descent = [heights(f)[-1]-heights(f+1)[-1] for f in range(73, 83)]
    assert all(b > a > 0 for a, b in zip(descent, descent[1:]))
    assert max(heights(84)) > 50
    assert all(heights(f)[-1] < 0 for f in range(84, move.CUTS[4][1]))
    tip = bones[sections[-1]]
    leading = 78-move.CUTS[1][1]
    vertices = [v[0] for quad in move.art.breaker() for v in quad if v[-1] == sections[-1]]
    across = sub3(max(vertices, key=lambda v: v[2]), min(vertices, key=lambda v: v[2]))
    width = [x*s for x, s in zip(across, tip["s"][leading])]
    assert move.kit.apply3(width, tip["r"][leading])[1] < -6
    for i in range(3):
        spray = bones[f"spray{i}"]["t"]
        assert max(p[1] for p in spray[84-move.CUTS[1][1]:move.CUTS[4][1]-move.CUTS[1][1]]) > 14
    assert max(heights(move.CUTS[3][2])) < max(heights(move.HIT))*.6

    materials = nsbma.decode(api.read(folder+"/04.nsbma"))["anims"][0]
    scrolling = nsbta.decode(api.read(folder+"/05.nsbta"))["anims"][0]["materials"]
    flow = {m["name"]: m for m in scrolling}
    climb = flow["current"]["transT"]["data"]
    foam = flow["streaks"]["transS"]["data"]
    slope = flow["slope"]["transT"]["data"]
    assert flow["sea"]["transS"]["data"] == flow["slope"]["transS"]["data"]
    for i in range(move.LIFT-move.CUTS[1][1], move.RELEASE-move.CUTS[1][1]):
        assert foam[i+1]-foam[i] > climb[i+1]-climb[i] > 0
        assert slope[i+1] < slope[i]
    sea = next(t for t in materials["materials"] if t["name"] == "sea")
    frames = move.FRAMES-move.CUTS[1][1]
    assert sea["alpha"]["data"] == [30]*frames
    for name in ("edge", "lip"):
        alpha = next(t for t in materials["materials"] if t["name"] == name)["alpha"]["data"]
        assert all(alpha[f-move.CUTS[1][1]] == 30 for f in range(move.LIFT, move.CUTS[4][1]+6))
        assert not any(alpha[move.SKIP-move.CUTS[1][1]:])
    chase = move.CUTS[4][1]-move.CUTS[1][1]
    assert all(dist(bones[name]["t"][chase-1], bones[name]["t"][chase]) < 6 for name in sections)
    for i, x in enumerate(move.art.SWELL_X):
        row = bones[f"swell{i}"]
        assert all(min(scale) > 0 for scale in row["s"])
        levels = [point[1] for point in row["t"]]
        if abs(x) <= 10:
            skip = move.SKIP-move.CUTS[1][1]
            assert all(abs(h+.3) < .001 for h in levels[:skip-5])
            if x == 0:
                assert levels[skip] < -1
            else:
                assert levels[skip+3] > 1
        else:
            assert max(levels)-min(levels) > 1
    center_name = f"swell{move.art.SWELL_X.index(0)}"
    center = bones[center_name]
    column = {v[0][2]*64+160: v[0] for quad in move.art.ocean_mesh() for v in quad if v[-1] == center_name}
    for z in (0, 36, 275, 393):
        lift = [move.kit.apply3([x*y for x, y in zip(column[z], scale)], rot)[1]
                for scale, rot in zip(center["s"], center["r"])]
        if z in (0, 275):
            assert max(map(abs, lift)) < .01
        else:
            assert max(lift)-min(lift) > 3
    for f in range(move.CUTS[2][1], move.LIFT+1):
        eye, target = move.camera(f)
        axes = billboard(target, eye, move.roll(f))
        ray = sub3(move.deck(f)[0], eye)
        assert dot(ray, axes[3:6]) > .24*dot(ray, axes[6:])


def test_whirl():
    folder = f"effect3d/eff/eff{move.ACT}03.pac"
    start = move.CUTS[min(move.EFFECTS[3])][1]
    materials = nsbma.decode(api.read(folder+"/04.nsbma"))["anims"][0]["materials"]
    alpha = next(t for t in materials if t["name"] == "crest")["alpha"]["data"]
    cut = move.CUTS[-1][1]-start
    assert not any(alpha[:move.SKIP-start+1])
    assert 0 < alpha[cut-1] < alpha[cut] < alpha[cut+1] < 31
    assert alpha[-1] == 30 and all(0 <= b-a <= 5 for a, b in zip(alpha, alpha[1:]))

    bones, joints_for = water_rig(folder)
    sections = [f"curl{i}" for i in range(move.art.WAKE_LENGTH+1)]
    assert joints_for("crest") == sections
    ridges = [f"ridge{i}" for i in range(move.art.WAKE_LENGTH+1)]
    assert joints_for("bank") == joints_for("foam") == ridges
    for lag, name in enumerate(ridges):
        row = bones[name]
        for f in range(move.SKIP+lag, move.FRAMES):
            x, _, z = row["t"][f-start]
            bx, _, bz = move.ball(f-lag)
            assert dist((x, z), (bx, bz)) < .005
        if lag == 3:
            assert row["s"][move.SKIP+lag-start][1] > 4
    for lag, name in enumerate(sections):
        for f in range(move.SKIP, move.FRAMES):
            x, y, z = bones[name]["t"][f-start]
            bx, _, bz = move.ball(max(move.SKIP, f-lag))
            assert abs(x-bx) < .005 and abs(z-(bz-2)) < .005
            if f <= move.SKIP+lag:
                assert abs(y) < .005

    for f in range(move.SKIP, move.SKIP+12):
        for current, following in zip(move.camera(f), move.camera(f+1)):
            assert dist(sub3(following, move.ball(f+1)), sub3(current, move.ball(f))) < 2.5


def test_impact_timing():
    assert move.CUTS[3][1] == move.LIFT+1 and move.CUTS[3][2] > move.RELEASE
    for f in range(move.LIFT-2, move.HIT-1):
        eye, target = move.camera(f)
        next_eye, next_target = move.camera(f+1)
        assert dist(eye, next_eye) < 8.5 and dist(target, next_target) < 3
    path = f"effect3d/eff/eff{move.ACT}02.pac/04.nsbma"
    materials = nsbma.decode(api.read(path))["anims"][0]["materials"]
    opacity = {m["name"]: m["alpha"]["data"] for m in materials}
    assert max(opacity["gather"][:move.HIT]) > 20 and not any(opacity["gather"][move.HIT:])
    assert not any(opacity["release"][:move.HIT+2]) and opacity["release"][move.RELEASE] == 30
    for slot, name, delay in [(2, "press0", 0), (2, "press1", 1), (2, "press2", 2), (3, "shock", 0)]:
        path = f"effect3d/eff/eff{move.ACT}0{slot}.pac/04.nsbma"
        materials = nsbma.decode(api.read(path))["anims"][0]["materials"]
        alpha = next(t for t in materials if t["name"] == name)["alpha"]["data"]
        first = move.CUTS[min(move.EFFECTS[slot])][1]
        strike = move.HIT+delay-first
        assert not any(alpha[move.HIT-6-first:strike])
        assert alpha[strike] > 0
        if name == "shock":
            assert not any(alpha[strike+5:])


def test_volley():
    def joints(model, path):
        tracks = api.motion_json(path)["anims"][0]["joints"]
        return {node["name"]: track for node, track in zip(node_list(model), tracks, strict=True)}

    def projected(f, point):
        eye, target = move.camera(f)
        axes = billboard(target, eye, move.roll(f))
        ray = sub3(point, eye)
        depth = -dot(ray, axes[6:])
        assert depth > 0
        return dot(ray, axes[:3])/depth, dot(ray, axes[3:6])/depth

    def check_framing(f, point):
        x, y = projected(f, point)
        assert abs(x) < .36 and abs(y) < .28, f

    track = joints("model/obj/ball_nsbmd/ball00000001.nsbmd",
                   f"model/pac/bal_pac/bal{move.ACT}01.pac/02.nsbca")["waist"]
    ball = track["t"]
    assert all(pos[1] == 2 for pos in ball[:move.TRAP+1])
    for f in range(move.TRAP):
        bottom = move.kit.apply3([0, -2, 0], move.kit.transpose(track["r"][f]))
        offset = move.kit.apply3(bottom, track["r"][f+1])
        dx, _, dz = sub3(ball[f+1], ball[f])
        assert dist((dx, dz), (-offset[0], -offset[2])) < .04
    assert move.POP-move.FLICK <= 16 and move.HIT-move.LIFT <= 20
    flight = ball[move.FLICK:move.POP+1]
    velocity = [sub3(b, a) for a, b in zip(flight, flight[1:])]
    assert all(dx < 0 for dx, _, _ in velocity)
    assert all(b[1]-a[1] < -.38 and b[2] < a[2] for a, b in zip(velocity, velocity[1:]))
    assert velocity[-1][1] < -2.6 and ball[move.POP+1][1]-ball[move.POP][1] > 3.5
    assert 3 <= move.RELEASE-move.HIT <= 5
    assert move.CUTS[3][2]-move.RELEASE >= 8
    assert ball[move.RELEASE][2]-ball[move.HIT][2] > 2
    assert ball[move.RELEASE+1][2]-ball[move.RELEASE][2] > 9
    assert track["s"][move.HIT-1] == track["s"][move.RELEASE+1] == [1, 1, 1]
    assert track["s"][move.HIT][2] < .75 < track["s"][move.RELEASE][2]
    for f in range(move.HIT, move.RELEASE+1):
        width, height, depth = track["s"][f]
        assert depth < 1 and abs(width*height*depth-1) < .001
        assert track["r"][f][8] > .999
    for size in range(3):
        player = joints(f"model/char/pbb/pbb00{size:02}00.nsbmd", f"model/char/pcm/pcm{move.ACT}0{size}.pac/02.nsbca")
        left = ["leg3L", "leg2L", "leg1L", "waist", "root"]
        with patch.object(api, "motion_json", side_effect=AssertionError("unexpected motion import")):
            authored = move.player(size)
        assert move.author.build_nsbca("pcm", move.FRAMES, list(authored.values())) == api.read(
            f"model/char/pcm/pcm{move.ACT}0{size}.pac/02.nsbca")
        for f in range(move.FLICK+1):
            stance = left if f <= 14 else move.BOOT
            plant = world_point(player, stance, f, [0, -1.55, 1])
            assert abs(plant[1]) < .02
            if f:
                previous = world_point(player, stance, f-1, [0, -1.55, 1])
                assert dist(plant, previous) < .02
        for f in range(move.TRAP, move.FLICK+1):
            foot = world_point(player, left, f, move.INSTEP)
            assert 2.02 < dist(foot, ball[f]) < 2.06
        for f in (move.FLICK+1, move.FLICK+2):
            assert dist(world_point(player, left, f, move.INSTEP), ball[f]) > 2.1
        before, foot, after = [world_point(player, move.BOOT, f, move.INSTEP)
                               for f in range(move.POP-1, move.POP+2)]
        assert before[1] < foot[1] < after[1] and after[1]-foot[1] > 2
        assert 2.02 < dist(foot, ball[move.POP]) < 2.06
        assert dist(after, ball[move.POP+1]) > 3
        for f in range(move.FLICK, move.HIT):
            head = world_point(player, ["head", "chest", "waist", "root"], f, [0, 2, 1])
            assert dist(head, ball[f]) > 8
        for f in (move.FLICK, move.POP):
            stance = move.BOOT if f == move.FLICK else left
            assert abs(world_point(player, stance, f, [0, -1.55, 1])[1]) < .02
        launch = [world_point(player, ["waist", "root"], f) for f in range(move.LIFT-3, move.LIFT+2)]
        speeds = [sub3(b, a) for a, b in zip(launch, launch[1:])]
        assert all(v[0] > 0 for v in speeds)
        assert speeds[0][1] < speeds[1][1] < speeds[2][1] and abs(speeds[2][1]-speeds[3][1]) < .4
        for f in range(62, move.LIFT+1):
            base, rotation = move.deck(f)
            for stance, x, z in ((left, 3, 1.4), (move.BOOT, -3, 1.2)):
                sole = world_point(player, stance, f, [0, -1.55, 1])
                expected = move.kit.add3(base, move.kit.apply3([x, 0, z], rotation))
                assert dist(sole, expected) < .025
        height = [world_point(player, ["waist", "root"], f)[1] for f in range(move.LIFT, move.HIT+1)]
        assert height[1]-height[0] > 2.5
        assert all(a-2*b+c < -.16 for a, b, c in zip(height, height[1:], height[2:]))
        for f in range(move.LIFT+1, move.HIT):
            for chain in (left, move.BOOT, ["waist", "root"]):
                check_framing(f, world_point(player, chain, f))
        hips = world_point(player, ["waist", "root"], move.HIT)
        head = world_point(player, ["head", "chest", "waist", "root"], move.HIT)
        leg_length = sum(-player[bone]["t"][move.HIT][1] for bone in ("leg2R", "leg3R"))
        assert head[1] < hips[1] < ball[move.HIT][1]-.85*leg_length
        for f in range(move.HIT-3, move.RELEASE+2):
            toes = sub3(world_point(player, left, f, move.INSTEP), world_point(player, move.BOOT, f, move.INSTEP))
            heels = sub3(world_point(player, left, f, move.HEEL), world_point(player, move.BOOT, f, move.HEEL))
            assert toes[0] > heels[0] > 2
        for chain in (left, move.BOOT):
            travel = [world_point(player, chain, f, move.HEEL)[2] for f in range(move.HIT-3, move.HIT+1)]
            assert all(c-b > b-a > 0 for a, b, c in zip(travel, travel[1:], travel[2:]))
            swing = [world_point(player, chain, f, move.HEEL)[2] for f in range(move.RELEASE, move.RELEASE+5)]
            assert all(b > a for a, b in zip(swing, swing[1:])) and swing[-1]-swing[0] > 5
        for f in range(move.HIT, move.CUTS[4][1]):
            for chain in (left, move.BOOT, ["waist", "root"], ["head", "chest", "waist", "root"]):
                check_framing(f, world_point(player, chain, f))
            head = world_point(player, ["head", "chest", "waist", "root"], f, [0, 2, 1])
            assert projected(f, head)[1] > -.20, (size, f)
        separation = []
        for f in range(move.RELEASE+4, move.CUTS[4][1]):
            ankles = [projected(f, world_point(player, chain, f)) for chain in (left, move.BOOT)]
            separation.append(dist(*ankles))
        assert separation[0] > .03 and separation[-1] > .08
        assert all(b > a for a, b in zip(separation, separation[1:]))
        for f in range(move.HIT, move.RELEASE+1):
            for side, chain in ((1, left), (-1, move.BOOT)):
                heel = world_point(player, chain, f, move.HEEL)
                assert 1.99 < dist(heel, ball[f]) < 2.09
                assert 1 < (heel[0]-ball[f][0])*side < 1.12
                assert heel[2] < ball[f][2]
    assert ball[move.SKIP][1] == 2 and ball[move.SKIP-1][1] > 2 and ball[move.SKIP+1][1] > 2
    for f, pos in enumerate(ball):
        if move.RELEASE+1 < f < move.CUTS[4][1]:
            assert projected(f, pos)[0] > .45
        else:
            check_framing(f, pos)
        if f > move.RELEASE:
            assert pos[2] > ball[f-1][2]


def test_bank():
    folder = move.DATA/"sound"
    entries = {key: (pos, size, flags) for key, pos, size, flags in
               struct.iter_unpack("<4I", (folder/"sound.pkh").read_bytes())}
    assert move.CUES[0] == (0, "music")
    peaks, ends = {}, {}
    with (folder/"sound.pkb").open("rb") as archive:
        offset, size, _ = entries[zlib.crc32(f"{move.BANK.lower()}.sew".encode())]
        archive.seek(offset)
        bank = archive.read(size)
        sed, _, _, wave_size = struct.unpack_from("<4I", bank)
        assert wave_size <= 138000
        first = struct.unpack_from("<H", bank, sed+66)[0]
        note = sed+first+64+16
        assert bank[note] >> 6 == 2
        assert struct.unpack_from(">H", bank, note+1)[0] >= move.PHRASE_SECONDS*96
        for i, (start, name) in enumerate(move.CUES):
            header, raw, duration = _extract_raw_wave(archive, entries, move.BANK, i)
            assert struct.unpack_from("<I", header, 32)[0] == 22050
            pcm = move.kit.dse_decode_adpcm(raw)
            assert max(pcm) > 12000
            if name == "music":
                assert abs(duration-(move.FRAMES-1-start)/30) < .01
            if name == "surf":
                samples = {k: v[:2] for k, v in entries.items()}
                mix = move.surf_mix(archive, samples, 22050)
                gain = 30200/max(map(abs, mix))
                assert raw == move.kit.dse_encode_adpcm([round(v*gain) for v in mix])
                for layer, offset, audio in move.surf_layers(archive, samples):
                    windows = range(0, len(audio)-219, 220)
                    peak = max(windows, key=lambda j: sum(v*v for v in audio[j:j+220]))
                    peaks[layer] = offset+30*peak/22050
                    ends[layer] = offset+30*len(audio)/22050
            assert move.script().count(f"play_se 2, {i+1} &") == 1
    assert {cue[1] for cue in move.WATER.values()} == set(range(8))
    frame = move.surf_frame
    assert abs(peaks["swell"]-frame(move.SEA_IN)) < 2
    assert frame(move.BREAKER_IN) < peaks["break"] < frame(move.LIFT) < ends["wash"]
    assert abs(peaks["spray"]-(frame(move.LIFT)+2)) < 1
    assert frame(move.LIFT) < peaks["curl"] < frame(move.HIT)
    assert frame(move.HIT) <= peaks["burst"] <= frame(move.RELEASE)
    assert abs(peaks["launch"]-frame(move.RELEASE+2)) < 1
    assert abs(peaks["tube"]-frame(move.SKIP+2)) < 1
    assert ends["tube"] >= frame(move.FRAMES-3)
    assert move.script().count("play_se 2,") == len(move.CUES)


if __name__ == "__main__":
    test_install()
    test_nameplates()
    test_effect_textures()
    test_sleeve_art()
    test_breaker()
    test_whirl()
    test_impact_timing()
    test_volley()
    test_bank()
