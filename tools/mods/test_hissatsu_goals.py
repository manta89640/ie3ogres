"""Check the exported keeper and goal effects against the animated net."""

import struct
from math import acos, atan2, degrees, dist, hypot, tau

import hissatsu_goals as goals
import hissatsu_keeper_impacts as keeper
import hissatsu_kit as kit
import wall_sfx
from effects import nsbma, nsbta
from penguin_glide import contact_vertices


def effect_path(code):
    return f"effect3d/eff/eff{code}01.pac"


def materials(path):
    return nsbma.decode((kit.DATA / path / "04.nsbma").read_bytes())["anims"][0]["materials"]


def test_impact_timing():
    for goal in goals.GOALS:
        path = goals.ball_path(goal)
        assert goals.NET*2 <= 24 and path[goals.NET][2]-path[0][2] > 100
        keeper_path = keeper.KeeperImpact(goal).path
        assert keeper.CONTACT*2 <= 22 and keeper_path[0][2]-keeper_path[keeper.CONTACT][2] > 145
        assert keeper_path[keeper.BREAK][2]-keeper_path[keeper.BREAK+3][2] > 30
    for cues in (goals.NET_CUES, keeper.CUES):
        signatures = {goals.SHADOW: "torrent", goals.ZEAL: "heart", goals.TEMPEST: "gale", goals.INFERNO: "elec_shock",
                      goals.BLOOM: "snap" if cues is goals.NET_CUES else "rupture"}
        schedules = set()
        for goal in goals.GOALS:
            end = goals.END if cues is goals.NET_CUES else goal.keeper_end
            ticks = [tick for tick, _ in cues[goal]]
            if goal == goals.BLOOM and cues is goals.NET_CUES:
                assert ticks[-1] == goals.BLOOM_CONTACT*2
            else:
                ticks.append(end*2-10)
            assert ticks[0] == 0 and all(0 < b-a <= 25 for a, b in zip(ticks, ticks[1:]))
            sounds = {name for _, name in cues[goal]}
            _, available = goals.impact_audio(goal, keeper=cues is keeper.CUES)
            assert signatures[goal] in sounds and sounds <= set(available)
            schedules.add(tuple(ticks))
        assert len(schedules) == len(goals.GOALS)


def test_impact_sounds():
    store = goals.Store()
    for code in (120000, 120001, 120002, 100001, 21000, 21010):
        source = store.source(code)
        cues = goals.NET_CUES if code >= 120000 else keeper.CUES
        for goal in goals.GOALS:
            bank, sounds = goals.impact_audio(goal, keeper=code < 120000)
            commands = "496, 510" if goal == goals.TEMPEST else str(goal.command)
            setup = source.split(f"case 2, {commands}\n", 1)[1].split("break 2", 1)[0]
            assert f"op_304a {goal.code if code >= 120000 else goal.code+10}\n" in setup
            assert f'load_se_bank 2, "{bank}"' in setup
            assert f"set &L4, {goal.command}" in setup
            timeline = source.split(f"case 3, {goal.command}\n", 1)[1].split("break 3", 1)[0]
            assert timeline.count("play_se ") == len(cues[goal])
            end = goals.END if code >= 120000 else goal.keeper_end
            fade = timeline.split(f"at_frame {end*2-10} {{", 1)[1].split("}", 1)[0]
            assert "fade_out 1" in fade
            for tick, name in cues[goal]:
                block = timeline.split(f"at_frame {tick} {{", 1)[1].split("}", 1)[0]
                assert f"play_se 2, {sounds.index(name)+1} &" in block, (code, goal.command, name)


def sound_index(directory):
    return {key: (offset, size, flags) for key, offset, size, flags in
            struct.iter_unpack("<4I", (directory / "sound.pkh").read_bytes())}


def test_shadow_audio():
    shot = goals.SHADOW_SHOT
    assert f'load_se_bank 2, "{shot.bank}"' in goals.Store().source(shot.act)
    for impacts, contact, release in ((keeper.CUES, keeper.CONTACT, keeper.BREAK),
                                       (goals.NET_CUES, goals.NET, goals.HIT)):
        cues = dict(impacts[goals.SHADOW])
        assert cues[2*contact] == "kick" and cues[2*release] == "break"
        assert goals.impact_audio(goals.SHADOW, keeper=impacts is keeper.CUES) == (
            shot.bank, tuple(name for name, *_ in shot.sounds))
    directory = kit.DATA / "sound"
    index = sound_index(directory)
    samples = wall_sfx.render_bank(directory, shot.sounds, **goals.zeal_beyond.sound_mix())
    with (directory / "sound.pkb").open("rb") as archive:
        for slot, (name, expected, rate, _) in enumerate(samples):
            entry, sample, _ = goals.bloom._extract_sample(archive, index, shot.bank, slot)
            assert sample == expected and struct.unpack_from("<I", entry, 0x20)[0] == rate, name


def test_bloom_goal_audio():
    bank, sounds = goals.impact_audio(goals.BLOOM)
    assert bank != goals.BLOOM.bank
    assert goals.impact_audio(goals.BLOOM, keeper=True) == (goals.BLOOM.bank, goals.BLOOM.sounds)
    cues = dict(goals.NET_CUES[goals.BLOOM])
    assert set(cues.values()) == set(sounds)
    assert cues[2*goals.BLOOM_CONTACT] == "snap"
    assert list(cues.values()) == ["flight", "spin", "snap"]
    directory = kit.DATA / "sound"
    index = sound_index(directory)
    with (directory / "sound.pkb").open("rb") as archive:
        for slot, (name, layers) in enumerate(goals.BLOOM_NET_MIXES):
            _, expected, _ = goals.bloom._mix_layers(archive, index, layers)
            entry, sample, _ = goals.bloom._extract_sample(archive, index, bank, slot)
            assert sample == expected, name
            if name == "snap":
                rate = struct.unpack_from("<I", entry, 0x20)[0]
                check_net_energy(kit.dse_decode_adpcm(sample), rate)


def check_net_energy(samples, rate):
    def rms(frame, width=2):
        start = round((frame-goals.BLOOM_CONTACT)*rate/30)
        window = samples[start:start+round(width*rate/30)]
        return (sum(x*x for x in window)/len(window))**.5

    impact = rms(goals.BLOOM_CONTACT)
    for beat in goals.RELEASES[1:]:
        assert rms(beat-1, 4) > 1.12*rms(beat-8, 4)
    for f in range(goals.RELEASES[1]-8, goals.RELEASES[-1]+3):
        level = rms(f)
        assert impact*.2 < level < impact*.65, f
        assert level < 1.75*rms(f-2), f
    assert rms(goals.END-7) < impact*.025


def test_bloom_goal_impact():
    ball = kit.api.motion_json(f"model/pac/bal_pac/bal{goals.BLOOM.code}01.pac/02.nsbca")
    waist, scale = ball["anims"][0]["joints"][-2:]
    net = goals.Net(goals.BLOOM.variant)
    contact = goals.BLOOM_CONTACT
    gaps = [net.depth(f, x, y)-z for f, (x, y, z) in enumerate(waist["t"])]
    assert gaps[contact-1] > 5 and gaps[contact] < 4
    assert scale["s"][goals.NET][2] > 1.4
    assert max(scale["s"][f][2] for f in (contact, goals.HIT)) < .7

    def spin(f):
        before, after = waist["r"][f-1:f+1]
        trace = sum(a*b for a, b in zip(before, after, strict=True))
        return degrees(acos(max(-1, min(1, (trace-1)/2))))

    assert spin(goals.NET) > 85 > spin(contact) > spin(goals.HIT) > spin(goals.END)
    assert spin(goals.END) < 12
    for beat in goals.RELEASES:
        assert spin(beat+2) > spin(beat+7)+10


def test_zeal_head():
    for code in (goals.ZEAL.code, goals.ZEAL.code+10):
        path = effect_path(code)
        ball = kit.api.motion_json(f"model/pac/bal_pac/bal{code}01.pac/02.nsbca")
        nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
        waist = next(i for i, node in enumerate(nodes) if node["name"] == "waist")
        positions = ball["anims"][0]["joints"][waist]["t"]
        scales = ball["anims"][0]["joints"][-1]["s"]
        joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
        meshes = kit.api.model_json(path+"/01.nsbmd")["meshes"]
        layers = {m["name"]: (m,j,mesh) for m,j,mesh in zip(materials(path), joints[1:], meshes, strict=True)}
        for name in ("heat", "sun", "star"):
            mat, track, mesh = layers[name]
            assert track["t"] == positions and min(mat["alpha"]["data"]) >= 18
            front = max(mesh["positions"][2::3])
            for f, b in enumerate(positions):
                if code == goals.ZEAL.code:
                    eye, _ = goals.camera(goals.ZEAL, positions, f)
                else:
                    eye, _ = keeper.camera(goals.ZEAL, f, b)
                normal = track["r"][f][6:9]
                lift = front*track["s"][f][2]*kit.dot(normal, kit.unit(kit.sub3(eye, b)))
                radius = 2 if code == goals.ZEAL.code else 2*max(scales[f][:2])
                assert lift > radius, (code, name, f)


def flight_parts(path):
    model = kit.api.model_json(path+"/01.nsbmd")
    meshes = {m["name"]: mesh for m, mesh in zip(materials(path), model["meshes"], strict=True)}
    uv = kit.DATA / path / "05.nsbta"
    scroll = nsbta.decode(uv.read_bytes())["anims"][0]["materials"] if uv.exists() else []
    offsets = {m["name"]: m["transT"]["data"] for m in scroll}
    textures = kit.api.texture_sources([path+"/01.nsbmd"])
    art = {}
    for material in model["materials"]:
        tex = material["texture"]
        if tex:
            name = tex["name"]
            art[material["name"]] = kit.api.nsbtx.decode(textures[name][1], name, tex["palette"])
    return meshes, offsets, art


def test_flight_layers():
    for goal, move, slot in [(goals.ZEAL, goals.zeal_beyond, 3), (goals.TEMPEST, goals.tempest_break, 3),
                             (goals.BLOOM, goals.bloom, 2)]:
        kick, scroll, art = flight_parts(f"effect3d/eff/eff{move.ACT}0{slot}.pac")
        names = list(kick) if goal != goals.BLOOM else ["core", "flare", "inner", "outer", *[f"mote{i}" for i in range(4)]]
        for code in (goal.code+10, goal.code):
            path = effect_path(code)
            meshes, offsets, textures = flight_parts(path)
            alpha = {m["name"]: m["alpha"]["data"] for m in materials(path)}
            for name in names:
                assert textures[name] == art[name] and max(alpha[name]), (code, name)
                if (goal, name) in ((goals.ZEAL, "tail"), (goals.TEMPEST, "jet0")):
                    continue
                if goal == goals.BLOOM or name in ("heat", "sun", "star"):
                    continue
                assert meshes[name]["uvs"] == kick[name]["uvs"], (code, name)
                scale = 32 if goal == goals.ZEAL else 1
                for v, k in zip(meshes[name]["positions"], kick[name]["positions"], strict=True):
                    assert abs(v-scale*k) < .01, (code, name)
                if name in scroll:
                    check_scroll(scroll[name], offsets[name], goal, code, name)


def check_scroll(kick, keys, goal, code, name):
    rate = kick[-1]/(goal.shot_frames-1)
    assert abs(keys[-1]-keys[-21]-(kick[-1]-kick[-21])) <= 1, (code, name)
    start = 1 if code != goal.code else goal.keeper_end+2
    for f, key in enumerate(keys):
        assert abs(key-kick[-1]-(start+f)*rate) < 1.5, (code, name, f)


def test_impact_spines():
    for goal, name in ((goals.ZEAL, "tail"), (goals.TEMPEST, "jet0"), (goals.SHADOW, "umbra")):
        for code in (goal.code, goal.code+10):
            path = effect_path(code)
            meshes, _, textures = flight_parts(path)
            index = list(meshes).index(name)
            track = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"][index+1]
            ball = kit.api.motion_json(f"model/pac/bal_pac/bal{code}01.pac/02.nsbca")
            positions = ball["anims"][0]["joints"][2]["t"]
            alpha = materials(path)[index]["alpha"]["data"]
            assert min(alpha) >= 25 and track["t"] == positions, (code, name)
            mesh = meshes[name]
            vertices = list(zip(*[iter(mesh["positions"])]*3, strict=True))
            tip = [x for x,y,z in vertices if z == 0]
            assert min(tip) < 0 < max(tip) and max(z for x,y,z in vertices) == 0
            w,h,pixels = textures[name]
            min_alpha = 230 if goal == goals.TEMPEST else 255
            for (_,_,z), v in zip(vertices, mesh["uvs"][1::2], strict=True):
                if z == 0:
                    assert pixels[4*(int(v*h)*w+w//2)+3] >= min_alpha, (code, name)
            for a,b,pos,rot,scale in visible_poses(track, alpha):
                assert pos == kit.lerp3(positions[a], positions[b], .5)
                assert min(max(tip), -min(tip))*scale[0] > .5, (code, name, a, b)
                assert scale[2] > 0


def test_shadow_flight():
    shot = goals.SHADOW_SHOT
    kick, scroll, art = flight_parts(f"effect3d/eff/eff{shot.act}03.pac")
    for code in (goals.SHADOW.code, goals.SHADOW.code+10):
        path = effect_path(code)
        meshes, offsets, textures = flight_parts(path)
        alpha = {m["name"]: m["alpha"]["data"] for m in materials(path)}
        joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
        tracks = dict(zip(meshes, joints[1:], strict=True))
        ball = kit.api.motion_json(f"model/pac/bal_pac/bal{code}01.pac/02.nsbca")
        positions = ball["anims"][0]["joints"][2]["t"]
        assert abs(positions[0][1]-shot.ball(shot.FRAMES-1)[1]) < .1
        for name in ("corona", "glint", "umbra", "wake0", "wake1", "rift0", "soil0", "soil1",
                     "clod0", "clod1", "clod2", "clod3", "ash0", "ash1", "ash2", *scroll):
            assert textures[name] == art[name] and max(alpha[name]), (code, name)
            if name in ("umbra", "corona", "glint") or name.startswith("vortex"):
                assert tracks[name]["t"] == positions, (code, name)
                assert min(alpha[name]) >= 25 and min(min(v) for v in tracks[name]["s"]) > 0
            if name in ("umbra", "corona", "glint"):
                continue
            assert meshes[name]["uvs"] == kick[name]["uvs"], (code, name)
            for v,k in zip(meshes[name]["positions"],kick[name]["positions"],strict=True):
                assert abs(v-32*k) < .01, (code, name)
            if name in scroll:
                check_scroll(scroll[name], offsets[name], goals.SHADOW, code, name)


def test_inferno_flight():
    def vertices(mesh):
        return zip(*[iter(mesh["positions"])]*3, strict=True)

    kick, scroll, art = flight_parts(f"effect3d/eff/eff{goals.raiou.ACT}03.pac")
    for code in (goals.INFERNO.code, goals.INFERNO.code+10):
        meshes, offsets, images = flight_parts(effect_path(code))
        joints = kit.api.motion_json(effect_path(code)+"/03.nsbca")["anims"][0]["joints"]
        tracks = dict(zip(meshes, joints[1:], strict=True))
        head = tracks["shot_head"]
        for name in ("shot_trail", "shot_head", "embers", "bolt0", "bolt1", "bow0", "bow1"):
            assert meshes[name]["uvs"] == kick[name]["uvs"], name
            assert images[name] == art[name], name
            if not name.startswith("bow"):
                assert tracks[name]["t"] == head["t"], name
                assert all(min(scale) > .1 for scale in tracks[name]["s"]), name
            for (x,y,z), point in zip(vertices(meshes[name]), vertices(kick[name]), strict=True):
                a,b,c = kit.scale3(point, goals.raiou.EFFECT_SCALE)
                if name == "shot_head":
                    assert z > 0 and abs(x-a) < .01 and abs(y-b) < .01
                elif not name.startswith("bow") and c > -24:
                    assert abs(z-c) < .01 and abs(x) <= abs(a)+.01 and abs(y) <= abs(b)+.01
                else:
                    assert max(abs(x-a), abs(y-b), abs(z-c)) < .01, name
            if name in scroll:
                check_scroll(scroll[name], offsets[name], goals.INFERNO, code, name)


def bark_center(faces, distance):
    ring = set()
    t = distance/goals.bloom.MASK_SPAN
    for face in faces:
        for (p, uv, _), (q, st, _) in zip(face, face[1:]+face[:1]):
            if uv[1] <= t < st[1]:
                ring.add(tuple(kit.lerp3(p, q, (t-uv[1])/(st[1]-uv[1]))))
    assert ring
    return [sum(axis)/len(ring) for axis in zip(*ring)]


def check_bloom_fire(layers, opacity, offsets, positions, contact):
    scroll = {m["name"]: m for m in offsets}
    for name, across, along in (("inner", .9, -2.6), ("outer", -.7, -1.9)):
        for channel, rate in (("transS", across), ("transT", along)):
            keys = scroll[name][channel]["data"]
            start = goals.bloom.k(goals.bloom.A_END)
            if contact == goals.NET:
                start += goals.BLOOM.keeper_end+1
            assert all(abs(key-4096*(start+f)*rate/goals.bloom.KF) <= .5 for f, key in enumerate(keys))
        lengths = [scale[2] for scale in layers[name]["s"]]
        assert 0 < min(lengths) < max(lengths) < 45
        assert lengths[contact-2] > 1.4*lengths[contact+6]
        if contact == keeper.CONTACT:
            assert lengths[keeper.BREAK+3] > 1.4*lengths[keeper.BREAK-6]
    for i in range(4):
        name = f"mote{i}"
        alpha = opacity[name]
        starts = [f for f in range(1, len(alpha)) if alpha[f] and not alpha[f-1]]
        assert len(starts) >= 4
        assert all(b-a == 15 for a,b in zip(starts,starts[1:]))
        for f in starts:
            radius = 15 if contact == goals.NET and f >= contact else 6
            assert dist(layers[name]["t"][f], positions[f]) < radius
            if f > 1:
                assert alpha[f-2] == 0
        for f, value in enumerate(alpha):
            if value:
                assert 3 < dist(layers[name]["t"][f], positions[f]) < 30
    for f in range(contact, len(positions)):
        assert sum(opacity[f"mote{i}"][f] > 0 for i in range(4)) >= 2


def test_bloom_flight():
    for code, contact, end in [(goals.BLOOM.code, goals.NET, goals.END),
                               (goals.BLOOM.code+10, keeper.CONTACT, goals.BLOOM.keeper_end)]:
        path = effect_path(code)
        joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
        meshes = kit.api.model_json(path+"/01.nsbmd")["meshes"]
        layers = {m["name"]: j for m, j in zip(materials(path), joints[1:], strict=True)}
        geometry = dict(zip(layers, meshes, strict=True))
        ball = kit.api.motion_json(f"model/pac/bal_pac/bal{code}01.pac/02.nsbca")
        positions = ball["anims"][0]["joints"][2]["t"]
        assert len(positions) == end+1
        if code == goals.BLOOM.code+10:
            assert end-keeper.BREAK >= 24
            assert positions[keeper.BREAK][2]-positions[end][2] > 200
        opacity = {m["name"]: m["alpha"]["data"] for m in materials(path)}
        for name in ("core", "flare", "inner", "outer"):
            assert layers[name]["t"] == positions and min(opacity[name]) >= 12, (code, name)
        order = list(layers)
        assert order.index("root2") < order.index("flare")
        if code == goals.BLOOM.code:
            assert layers["plume"]["t"] == positions and min(opacity["plume"][contact:]) >= 25
        else:
            assert min(scale[0] for scale in layers["flare"]["s"][keeper.BREAK:]) >= 32
        offsets = nsbta.decode((kit.DATA/path/"05.nsbta").read_bytes())["anims"][0]["materials"]
        masks = {m["name"]: m["transT"]["data"] for m in offsets}
        check_bloom_fire(layers, opacity, offsets, positions, contact)
        sign = 1 if code == goals.BLOOM.code else -1
        surfaces = []
        for i, lag in enumerate((goals.bloom.TIP_GAP+1.8*goals.bloom.SPINE_R, 26, 32)):
            name = f"root{i}"
            root, tip = layers[name], layers[f"tip{i}"]
            assert all(root[k] == [root[k][0]]*len(positions) for k in "trs")
            points = list(zip(*[iter(geometry[name]["positions"])]*3))
            uvs = zip(*[iter(geometry[name]["uvs"])]*2)
            vertices = zip(points, uvs, geometry[name]["bind"], strict=True)
            faces = list(zip(*[vertices]*3, strict=True))
            surfaces.append((name, faces))
            middle = [y for x,y,z in points if abs(sign*(z-positions[0][2])-84) < 8]
            assert max(middle)-min(middle) > goals.bloom.SPINE_R*(1.25 if i else 1.6)
            distance = 0
            curl = []
            for f, point in enumerate(positions):
                distance = max(distance, sign*(point[2]-positions[0][2]))
                front = goals.bloom.MASK_SPAN*(.5-masks[name][f]/4096)
                target = max(0, distance-lag)
                assert 0 <= front <= target+.002
                if not i:
                    assert abs(front-target) < .002
                elif f:
                    assert masks[name][f] <= masks[name][f-1]
                    assert masks[name][f] >= masks[f"root{i-1}"][f]
                if front <= 4:
                    assert not tip["s"][f][2]
                    continue
                axis = kit.apply3([0, 0, tip["s"][f][2]], tip["r"][f])
                x, y, z = kit.sub3(kit.add3(tip["t"][f], axis), point)
                if front < 34:
                    assert tip["s"][f][2] < dist(tip["t"][f], point)
                    continue
                gap = (goals.bloom.TIP_GAP, 8, 12)[i]
                if sign < 0 and keeper.CONTACT-3 < f < keeper.BREAK+4:
                    assert gap-.02 <= hypot(x, y, z) <= gap+4.02
                else:
                    assert abs(hypot(x, y, z)-gap) < .02
                if i and (sign > 0 or f >= keeper.BREAK):
                    curl.append((sign*x, y))
            for a, b, pos, rot, scale in visible_poses(tip, opacity[f"tip{i}"]):
                edge = goals.bloom.MASK_SPAN*(.5-(masks[name][a]+masks[name][b])/8192)
                seat = sign*(pos[2]-positions[0][2])
                assert 1.9 < edge-seat < 4.1, (code, name, a, b)
                center = bark_center(faces, seat)
                local = kit.apply3(kit.sub3(center, pos), kit.transpose(rot))
                x, y, z = [v/s for v, s in zip(local, scale)]
                assert hypot(x, y) < .7 and -.16 < z < .2, (code, name, a, b)
            if i:
                assert min(hypot(x, y) for x, y in curl) > (3 if sign > 0 else 6)
                sweep = sum(atan2(y*u-x*v, x*u+y*v) for (x, y), (u, v) in zip(curl, curl[1:]))
                assert sweep/tau > (.5 if sign > 0 else 1.5), (code, name)
        stop = goals.HIT if sign > 0 else keeper.CONTACT
        assert masks["root0"][stop] == masks["root0"][stop+3]
        assert masks["root2"][stop] > masks["root2"][stop+3]
        openings = []
        for name, bud in layers.items():
            if not name.startswith("flower"):
                continue
            opening = next(f for f, scale in enumerate(bud["s"]) if scale[0])
            openings.append(opening)
            x, y, z = bud["t"][opening]
            bark, trunk, distance = goals.bark_surface(surfaces, sign, y, z)
            assert abs(x-bark) < .02
            arrival = next(f for f, t in enumerate(masks[trunk]) if t/4096+distance/goals.bloom.MASK_SPAN <= .5)
            assert opening == arrival+1 and bud["s"][opening][0] < bud["s"][opening][2]
            assert all(p == [x, y, z] for p in bud["t"][opening:])
            assert bud["s"][-1][0] > (14 if name == "flower0" else 4)
        assert len(openings) >= 3
        if code == goals.BLOOM.code+10:
            assert contact <= min(openings) <= contact+2
            assert keeper.BREAK+20 <= max(openings) <= end-5
            assert layers["flower9"]["s"][end][0] > 14


def test_trails():
    for goal in goals.GOALS:
        for code in (goal.code, goal.code+10):
            path = effect_path(code)
            textures = kit.api.texture_sources([path+"/01.nsbmd"])
            if goal == goals.BLOOM:
                for name in ("db_tip", "db_bark"):
                    width, height, rgba = kit.api.nsbtx.decode(textures[name][1], name)
                    alpha = rgba[3::4]
                    if name == "db_tip":
                        assert min(alpha) == 255
                    else:
                        assert min(alpha[:width]) == 255 and not any(alpha[-width:])
            tips = [name for name in textures if name.endswith("_tip") and name != "db_tip"]
            if code == goal.code:
                assert len(tips) == 2, code
            for name in tips:
                width, height, rgba = kit.api.nsbtx.decode(textures[name][1], name)
                alpha = rgba[3::4]
                assert max(alpha) and not any(alpha[(height-2)*width:]), (code, name)
            opacity = {m["name"]: m["alpha"]["data"] for m in materials(path)}
            trail = {goals.ZEAL: "tail", goals.TEMPEST: "funnel0", goals.SHADOW: "umbra", goals.INFERNO: "shot_trail",
                     goals.BLOOM: "inner"}[goal]
            if code == goal.code:
                assert len(opacity[trail]) == goals.END+1 and min(opacity[trail]) >= (18 if goal == goals.BLOOM else 19), code
                for name in ("fold0", "rebound0"):
                    alpha = opacity[name]
                    assert alpha[goals.HIT], (code, name)
                    assert max(a-b for a, b in zip(alpha, alpha[1:])) <= 8, (code, name)
                meshes = kit.api.model_json(path+"/01.nsbmd")["meshes"]
                joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
                index = list(opacity).index(trail)
                points = list(zip(*[iter(meshes[index]["positions"])]*3))
                extent = [max(axis)-min(axis) for axis in zip(*points)]
                for scale in joints[index+1]["s"][goals.HIT:]:
                    assert max(d*s for d, s in zip(extent, scale)) > 20, code
            else:
                assert all(opacity[trail][keeper.CONTACT:goal.keeper_end+1]), code


def visible_poses(joint, alpha):
    for f in range(len(alpha)):
        if alpha[f]:
            yield f, f, joint["t"][f], joint["r"][f], joint["s"][f]
        if f+1 < len(alpha) and (alpha[f] or alpha[f+1]):
            # Half-speed clips interpolate towards the first fully transparent key.
            yield (f, f+1, kit.lerp3(*joint["t"][f:f+2], .5),
                   kit.blend_rotation(*joint["r"][f:f+2], .5), kit.lerp3(*joint["s"][f:f+2], .5))


def keeper_bounds(code, size):
    parents, vertices = contact_vertices(size)
    nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
    joints = kit.api.motion_json(f"model/char/pcm/pcm{code}0{size}.pac/02.nsbca")["anims"][0]["joints"]
    frames = len(joints[2]["t"])
    for joint, node in zip(joints, nodes, strict=True):
        for key in "tr":
            if not joint[key]:
                joint[key] = [node[key]]*frames
    bounds = {}
    for tick in range(2*frames-1):
        a, b = tick//2, (tick+1)//2
        positions, rotations = [], []
        for joint, parent in zip(joints, parents, strict=True):
            pos = kit.lerp3(joint["t"][a], joint["t"][b], .5)
            rot = kit.blend_rotation(joint["r"][a], joint["r"][b], .5)
            if parent >= 0:
                pos = kit.add3(positions[parent], kit.apply3(pos, rotations[parent]))
                rot = keeper.mul3(rot, rotations[parent])
            positions.append(pos)
            rotations.append(rot)
        head = kit.add3(positions[10], kit.apply3([0, 3, 0], rotations[10]))
        # Pad the body and boots for gloves, and reserve space for the separate head model.
        extent = [head[0]+5, head[2]+5]
        for vertex in vertices:
            for k, axis in enumerate((0, 2)):
                edge = sum(w*(positions[i][axis]+kit.apply3([x, y, z], rotations[i])[axis])
                           for i, w, x, y, z in vertex)
                extent[k] = max(extent[k], edge+1.5)
        bounds[a, b] = extent
    return bounds


def test_bloom_keeper_clearance():
    code = goals.BLOOM.code+10
    bounds = [keeper_bounds(code, size) for size in range(3)]
    path = effect_path(code)
    joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
    meshes = kit.api.model_json(path+"/01.nsbmd")["meshes"]
    offsets = nsbta.decode((kit.DATA/path/"05.nsbta").read_bytes())["anims"][0]["materials"]
    masks = {m["name"]: m["transT"]["data"] for m in offsets}
    for mat, joint, mesh in zip(materials(path), joints[1:], meshes, strict=True):
        name = mat["name"]
        if not name.startswith(("root", "tip", "flower")):
            continue
        points = list(zip(*[iter(mesh["positions"])]*3))
        if name in masks:
            faces = list(zip(*[zip(points, mesh["uvs"][1::2], strict=True)]*3, strict=True))
        for a, b, pos, rot, sc in visible_poses(joint, mat["alpha"]["data"]):
            if name in masks:
                # Include the entire triangle wherever the moving texture mask reveals any bark.
                limit = .67-(masks[name][a]+masks[name][b])/8192
                points = {p for face in faces if min(t for _, t in face) < limit for p, _ in face}
                if not points:
                    continue
            world = [kit.add3(pos, kit.apply3([v*s for v, s in zip(p, sc)], rot)) for p in points]
            left, back = min(p[0] for p in world), min(p[2] for p in world)
            for size, body in enumerate(bounds):
                x, z = body[a, b]
                assert left > x or back > z, (name, size, a, b)


def test_keeper_clearance():
    for goal in (goals.ZEAL, goals.SHADOW, goals.TEMPEST, goals.BLOOM):
        code = goal.code+10
        ball = kit.api.motion_json(f"model/pac/bal_pac/bal{code}01.pac/02.nsbca")
        path = ball["anims"][0]["joints"][2]["t"]
        assert min(p[2] for p in path) >= -500
        assert all(a[2]-b[2] > 2 for a,b in zip(path[keeper.BREAK:], path[keeper.BREAK+1:]))
        for size in range(3):
            pose = kit.api.motion_json(f"model/char/pcm/pcm{code}0{size}.pac/02.nsbca")
            root, _, waist = pose["anims"][0]["joints"][:3]
            assert min(a[2]+b[2] for a,b in zip(root["t"], waist["t"], strict=True)) > -490
        fx = effect_path(code)
        meshes = kit.api.model_json(fx+"/01.nsbmd")["meshes"]
        joints = kit.api.motion_json(fx+"/03.nsbca")["anims"][0]["joints"]
        for material, joint, mesh in zip(materials(fx), joints[1:], meshes, strict=True):
            points = set(zip(*[iter(mesh["positions"])]*3))
            for f, _, pos, rotation, scale in visible_poses(joint, material["alpha"]["data"]):
                for point in points:
                    local = [v*s for v, s in zip(point, scale)]
                    assert pos[2]+kit.apply3(local, rotation)[2] > -510, (code, material["name"], f)


def test_sustained_motion():
    for goal, layers in [(goals.ZEAL, ("shell", "jet0", "jet1", "wind")), (goals.TEMPEST, ()),
                         (goals.BLOOM, ("inner", "outer"))]:
        fx = kit.DATA / effect_path(goal.code)
        scroll = nsbta.decode((fx / "05.nsbta").read_bytes())["anims"][0]
        keys = {m["name"]: m["transT"]["data"] for m in scroll["materials"]}
        for name in ("contact", *layers):
            values = keys[name]
            assert len(values) == goals.END+1
            assert all((a-b) % 4096 for a,b in zip(values, values[1:])), (goal.command, name)
        if goal == goals.TEMPEST:
            for code in (goal.code, goal.code+10):
                path = effect_path(code)
                joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
                tracks = {m["name"]: j for m,j in zip(materials(path), joints[1:], strict=True)}
                for name in ("funnel0", "funnel1", "funnel2"):
                    turns = tracks[name]["r"]
                    assert all(a != b for a,b in zip(turns, turns[1:])), (code, name)
        stretch = goals.Net(goal.variant).stretch
        for f in range(goals.HIT, len(stretch)-11):
            window = stretch[f:f+12]
            assert max(window)-min(window) > .5, (goal.command, f)


def test_net_clearance():
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    waist = next(i for i, node in enumerate(nodes) if node["name"] == "waist")
    for goal in goals.GOALS:
        path = effect_path(goal.code)
        net = goals.Net(goal.variant)
        ball = kit.api.motion_json(f"model/pac/bal_pac/bal{goal.code}01.pac/02.nsbca")
        path_keys = ball["anims"][0]["joints"][waist]["t"]
        assert len(path_keys) - 1 - goals.HIT >= 59
        for f, point in enumerate(path_keys[goals.HIT:], goals.HIT):
            assert net.stretch[f] > 15 and abs(path_keys[goals.HIT][2] - point[2]) < 3, (goal.command, f)
        meshes = kit.api.model_json(path+"/01.nsbmd")["meshes"]
        joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
        layers = materials(path)
        tracks = {layer["name"]: joint for layer, joint in zip(layers, joints[1:], strict=True)}
        attached = ["contact"]
        if goal == goals.INFERNO:
            attached += ["shot_head", "arc0", "arc1"]
            assert min(s[0]*16 for s in tracks["shot_head"]["s"][goals.HIT:]) > 3
        elif goal == goals.TEMPEST:
            attached.append("halo")
            assert min(s[0] for s in tracks["halo"]["s"][goals.HIT:]) > 2
        for name in attached:
            start = 0 if name in ("shot_head", "halo") else goals.NET
            assert tracks[name]["t"][start:] == path_keys[start:], (goal.command, name)
            assert min(min(s) for s in tracks[name]["s"][start:]) > 0, (goal.command, name)
        alpha = {layer["name"]: layer["alpha"]["data"] for layer in layers}
        if goal == goals.BLOOM:
            assert next(f for f, a in enumerate(alpha["release"]) if a) == goals.BLOOM_CONTACT
            for f, a in enumerate(alpha["release"]):
                if a:
                    assert tracks["release"]["t"][f] == path_keys[f]
        for beat in goals.RELEASES:
            assert alpha["release"][beat+1] and alpha["shock0"][beat+4] and alpha["shock1"][beat+6]
        for material, joint, mesh in zip(layers, joints[1:], meshes, strict=True):
            points = list(zip(*[iter(mesh["positions"])]*3))
            samples = set(points)
            for a, b, c in zip(*[iter(points)]*3):
                for p, q in ((a, b), (b, c), (c, a)):
                    samples.add(tuple(kit.lerp3(p, q, .5)))
            for a, b, pos, rotation, scale in visible_poses(joint, material["alpha"]["data"]):
                for point in samples:
                    local = [v*s for v, s in zip(point, scale)]
                    x, y, z = kit.add3(pos, kit.apply3(local, rotation))
                    if z > 0:
                        depth = .5*(net.depth(a, x, y)+net.depth(b, x, y))
                        assert 0 < y < 35.5, (goal.command, material["name"], a, b, y)
                        assert z < depth, (goal.command, material["name"], a, b, x, y, z)


if __name__ == "__main__":
    test_impact_timing()
    test_impact_sounds()
    test_shadow_audio()
    test_bloom_goal_audio()
    test_bloom_goal_impact()
    test_zeal_head()
    test_flight_layers()
    test_inferno_flight()
    test_impact_spines()
    test_shadow_flight()
    test_bloom_flight()
    test_trails()
    test_keeper_clearance()
    test_bloom_keeper_clearance()
    test_sustained_motion()
    test_net_clearance()
