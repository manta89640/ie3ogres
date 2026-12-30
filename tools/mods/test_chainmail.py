"""Check the packed one-two, clap, defender reaction, sound bank and manual."""

from itertools import pairwise
from math import cos, dist, radians

import chainmail as move
import hissatsu_kit as kit
import iesave
from actscript.store import Store
from effects import nsbma
from field_moves import rig
from gamedata import GameData
from great_valley import UNITS
from hissatsu_kit import DATA, blend_rotation, lerp3, world_point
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
    assert technique.EFFECTS[2] == (2, 3, 4, 5)
    assert 'play_effect_clip 2, "02_ef", 2' in script
    check_bank(script, technique.bank, technique.sounds, move.sfx.samples())


def test_manual_slot():
    fields = iesave.chapter1_candidate(lineup=UNITS[:16])
    taught = "data.UnitData.unit_save[10].spCmd_[4]"
    ground = "data.saveGameData.vs_ground"
    saved = iesave.parse(iesave.build(fields | {taught: move.SLOT, ground: 66}))
    assert saved["_problems"] == {0: [], 1: []}
    assert (saved[taught], saved[ground]) == (move.SLOT, 66)


def check_legs(player, size):
    def boot(side, f, length=0):
        return world_point(player, ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"], f, [0, 0, length])

    for side in "LR":
        start = 2 * move.END + move.PLANT - (3 if side == "L" else 0)
        ankle = boot(side, start)
        assert max(dist(ankle, boot(side, f)) for f in range(start, 2 * move.END + move.CINCH)) < 0.05
        knees = player["leg2" + side]["r"]
        for f in (move.CLAP, 2 * move.END + move.TAKE + 13, 3 * move.END - 1):
            assert knees[f][4] > cos(radians(30))
        for start, end in [
            (10, 68),
            (move.TAKE - 7, move.TAKE + 8),
            (move.END + move.TRAP - 15, move.END + move.TAKE + 11),
            (2 * move.END + move.APPROACH, 3 * move.END),
        ]:
            assert min(boot(side, f, TOE_LENGTH[size])[1] for f in range(start, end)) > 0.7
            for bone in ("leg1", "leg2", "leg3"):
                rotations = player[bone + side]["r"][start:end]
                for a, b in pairwise(rotations):
                    assert sum(x * y for x, y in zip(a, b)) > 1 + 2 * cos(radians(55))

    for hit, support, strike in ((move.CHIP, "L", "R"), (move.END + move.PASS, "R", "L")):
        plant = boot(support, hit)
        assert max(dist(plant, boot(support, f)) for f in range(hit - 4, hit + 5)) < 0.15
        swing = player["leg2" + strike]["r"]
        assert swing[hit - 4][4] < cos(radians(100))
        assert swing[hit + 6][4] > cos(radians(20 if strike == "R" else 35))
        assert player["leg2" + support]["r"][hit + 6][4] > cos(radians(35))


def triangle_distance_sq(a, b, c):
    edges = [(a, kit.sub3(b, a)), (b, kit.sub3(c, b)), (c, kit.sub3(a, c))]
    normal = kit.cross(edges[0][1], edges[1][1])
    norm_sq = kit.dot(normal, normal)
    if norm_sq > 1e-9 and all(kit.dot(normal, kit.cross(p, edge)) >= 0 for p, edge in edges):
        return kit.dot(normal, a) ** 2 / norm_sq
    nearest = []
    for p, edge in edges:
        t = kit.clamp01(-kit.dot(p, edge) / max(1e-9, kit.dot(edge, edge)))
        point = kit.add3(p, kit.scale3(edge, t))
        nearest.append(kit.dot(point, point))
    return min(nearest)


def player_surface(size, unit):
    vertices = {}
    triangles = []
    body = f"pbb00{size:02}00"
    for name in (body, f"pbs00{size:02}01", f"pbh{unit:06}00", f"pbf{unit:06}00"):
        model = kit.api.model_json(f"model/char/{name[:3]}/{name}.nsbmd")
        for mesh in model["meshes"]:
            indices = []
            for i, binding in enumerate(mesh["bind"]):
                point = mesh["positions"][3 * i : 3 * i + 3]
                bind = model["bindings"][binding]
                if "node" in bind:
                    bone = 10 if name.startswith("pbf") else bind["node"]
                    vertex = ((bone, 1, *point),)
                else:
                    influences = []
                    for bone, weight in bind["mix"]:
                        inverse = model["invBind"][str(bone)]
                        local = kit.add3(kit.apply3(point, inverse), inverse[9:])
                        influences.append((bone, weight, *local))
                    vertex = tuple(influences)
                indices.append(vertices.setdefault(vertex, len(vertices)))
            triangles.extend(zip(indices[::3], indices[1::3], indices[2::3], strict=True))
    parents = kit.api.model_json(f"model/char/pbb/{body}.nsbmd")["parents"]
    return parents, vertices, triangles


def check_clearance(player, size, ball_tracks, actor, unit, start, end):
    parents, vertices, triangles = player_surface(size, unit)
    for sample in range(4 * start, 4 * end):
        f, fraction = divmod(sample, 4)
        u = fraction / 4
        key = f + actor * move.END
        bones = []
        for parent, joint in zip(parents, player.values(), strict=True):
            pos = lerp3(joint["t"][key], joint["t"][key + 1], u)
            rot = blend_rotation(joint["r"][key], joint["r"][key + 1], u)
            if parent >= 0:
                origin, basis = bones[parent]
                pos = kit.add3(origin, kit.apply3(pos, basis))
                rot = kit.author.mul3(rot, basis)
            bones.append((pos, rot))
        ball = ball_tracks[2]
        center = lerp3(ball["t"][f], ball["t"][f + 1], u)
        inverse = kit.transpose(blend_rotation(ball["r"][f], ball["r"][f + 1], u))
        scales = ball_tracks[3]["s"]
        scale = lerp3(scales[f], scales[f + 1], u)
        points = []
        for vertex in vertices:
            point = [0, 0, 0]
            for index, weight, *local in vertex:
                origin, basis = bones[index]
                point = kit.add3(point, kit.scale3(kit.add3(origin, kit.apply3(local, basis)), weight))
            delta = kit.apply3(kit.sub3(point, center), inverse)
            points.append([v / s for v, s in zip(delta, scale, strict=True)])
        for i, j, k in triangles:
            triangle = points[i], points[j], points[k]
            if any(min(axis) > 2 or max(axis) < -2 for axis in zip(*triangle)):
                continue
            assert triangle_distance_sq(*triangle) >= 4, (size, unit, f + u)


def test_motion():
    technique = move.Chainmail()

    def tracks(suffix, cuts=range(6), offset=0):
        return {n + suffix: (a + offset, b + offset, 11 / 16) for n, a, b in technique.CUTS if int(n) in cuts}

    assert clips(camera_folder(move.ACT) / "02.ctb") == tracks("_cm")
    for slot, cuts in technique.EFFECTS.items():
        assert clips(DATA / f"effect3d/eff/eff{move.ACT}{slot:02}.pac/02.ctb") == tracks(
            "_ef", cuts, -technique.CUTS[cuts[0]][1]
        )
    clap = DATA / f"effect3d/eff/eff{move.ACT}01.pac/04.nsbma"
    (ring,) = nsbma.decode(clap.read_bytes())["anims"][0]["materials"]
    assert ring["name"] == "chain"
    opacity = ring["alpha"]["data"]
    contact_key = move.CLAP - technique.CUTS[1][1]
    assert not any(opacity[: contact_key + 1])
    assert 0 < opacity[contact_key + 1] < max(opacity) < 25
    assert opacity[contact_key + 7] == max(opacity) and opacity[-1] == 0
    shackles = joints(DATA / f"effect3d/eff/eff{move.ACT}02.pac/03.nsbca")
    for tether, plant in ((shackles[1], move.PLANT - 3), (shackles[4], move.PLANT)):
        start = plant - move.APPROACH
        lengths = [scale[1] for scale in tether["s"][: move.TRAP - move.APPROACH]]
        assert not any(lengths[:start])
        taut = lengths[start:]
        assert min(taut) > 0.97 and max(taut) - min(taut) < 0.002
    folder = ball_folder(move.ACT)
    assert clips(folder / "01.ctb") == tracks("_bl")
    ball_tracks = joints(folder / "02.nsbca")
    ball = ball_tracks[2]["t"]
    for hit in (move.CHIP, move.PASS):
        assert dist(ball[hit], ball[hit + 1]) > 4 * dist(ball[hit - 1], ball[hit])
    flight = ball[move.CHIP : move.TRAP + 1]
    assert all(a[2] < b[2] for a, b in pairwise(flight))
    assert min(flight, key=lambda p: abs(p[2] - move.DEFENDER[2]))[1] > 29
    apex = max(range(move.CHIP, move.TRAP), key=lambda f: ball[f][1])
    assert abs(apex - move.TUG) <= 1 and ball[apex][1] < 31.5
    assert (move.TRAP - apex) * technique.frame_ticks <= 33
    descent = [a[1] - b[1] for a, b in pairwise(ball[apex : move.TRAP + 1])]
    assert descent[0] > 0 and all(a < b for a, b in pairwise(descent))
    assert all(b[2] - a[2] > 1.4 for a, b in pairwise(ball[move.APPROACH : move.TRAP + 1]))
    short_pass = ball[move.PASS : move.TAKE + 1]
    assert all(a[0] < b[0] and a[2] < b[2] and abs(a[1] - 2.15) < 0.1 for a, b in pairwise(short_pass))
    assert ball[-1][2] > 120
    for size in range(3):
        folder = DATA / f"model/char/pcm/pcm{move.ACT}0{size}.pac"
        expected = {}
        for i, (_, _, suffix) in enumerate(technique.cast):
            expected.update(tracks(suffix, offset=i * move.END))
        assert clips(folder / "01.ctb") == expected
        player = {n["name"]: j for n, j in zip(rig(size), joints(folder / "02.nsbca"), strict=True)}
        check_legs(player, size)
        lead, partner, defender = ((3844, 3802, 6), (485, 65, 3), (3898, 3769, 5))[size]
        check_clearance(player, size, ball_tracks, 0, lead, 0, move.CHIP + 6)
        check_clearance(player, size, ball_tracks, 1, partner, move.TRAP - 17, move.PASS + 6)
        check_clearance(player, size, ball_tracks, 0, lead, move.PASS, move.TAKE + 13)
        check_clearance(player, size, ball_tracks, 2, defender, move.APPROACH, move.TRAP)

        def hands(f, player=player):
            return dist(
                *(world_point(player, ["arm3" + s, "arm2" + s, "arm1" + s, "chest", "waist", "root"], f) for s in "LR")
            )

        contact = world_point(player, ["arm3L", "arm2L", "arm1L", "chest", "waist", "root"], move.CLAP)
        assert dist(contact, [0, 13.93, -25.95]) < 2
        assert hands(move.CLAP - 6) > 10 and hands(move.CLAP - 1) > 3
        assert all(0.6 < hands(f) < 0.8 for f in range(move.CLAP, move.CLAP + 8))
        assert hands(move.CLAP + 11) > 3 and hands(move.CLAP + 14) > 7
        for actor in (0, 1):
            for f in range(actor * move.END + move.PASS - 5, actor * move.END + move.TAKE + 1):
                assert player["root"]["r"][f][8] > cos(radians(15))
                assert player["root"]["t"][f][2] > player["root"]["t"][f - 1][2]
        for f, actor in [(move.CHIP, 0), (move.TRAP, 1), (move.PASS, 1), (move.TAKE, 0)]:
            side = "L" if actor else "R"
            leg = ["leg3" + side, "leg2" + side, "leg1" + side, "waist", "root"]
            contact = [0, 0, TOE_LENGTH[size]] if not actor else [int(f == move.PASS), -0.3, 2.6]
            assert dist(world_point(player, leg, f + actor * move.END, contact), ball[f]) < 2.25

        def head(f, player=player):
            return world_point(player, ["head", "chest", "waist", "root"], f + 2 * move.END)[1]

        roots = player["root"]["t"][2 * move.END :]
        assert roots[move.APPROACH][2] - roots[move.PLANT][2] > 6
        assert ball[move.PLANT][2] < roots[move.PLANT][2] < ball[move.TUG][2]
        assert head(move.PLANT) + 3 < head(move.TUG)
        assert head(move.TUG) < ball[move.TUG][1] - 7
        assert head(move.TAKE + 13) > 12 and head(move.FALL) < 4
        for side, lock in (("L", move.LEFT), ("R", move.RIGHT)):
            arm = ["arm3" + side, "arm2" + side, "arm1" + side, "chest", "waist", "root"]
            before, pulled, resisted = (world_point(player, arm, 2 * move.END + lock + dt)[1] for dt in (0, 3, 10))
            assert pulled + 4 < min(before, resisted)


if __name__ == "__main__":
    test_command()
    test_manual_slot()
    test_motion()
