"""Check the exported Penguin Glide command and choreography."""

import struct
from math import dist

import penguin_glide as move
from actscript.store import Store
from effects import nsbma
from gamedata import GameData
from hissatsu_kit import apply3, blend_rotation, lerp3, world_point
from kaen_ippitsu_art import _extract_raw_wave
from nitro import api
from nitro.author import ctb


def test_command():
    cmd = GameData().load_commands()[move.SLOT]
    assert cmd["name"] == "ペンギングライド"
    assert (cmd["category"], cmd["element"], cmd["tpCost"], cmd["power"]) == (5, 1, 24, 18)
    assert not cmd["conditionIdx"] and not cmd["partnerCount"]
    assert Store().load(cmd["actCode"])["text"] == move.script()
    assert Store().load(move.ACT+1)["text"] == move.script(move.ACT+1)


def test_timing():
    tables = [f"model/pac/cmr/cmr{move.ACT}00.pac/02.ctb"]
    tables.extend(f"model/char/pcm/pcm{move.ACT}0{i}.pac/01.ctb" for i in range(3))
    tables.extend(f"model/pac/bal_pac/bal{act}01.pac/01.ctb" for act in (move.ACT, move.ACT+1))
    tables.extend(f"effect3d/eff/eff{move.ACT}0{i}.pac/02.ctb" for i in move.EFFECTS)
    lengths = {name: end-start for name, start, end in move.CUTS+[move.WHISTLE_CUT]}
    for path in tables:
        records = ctb.to_json(ctb.parse(api.read(path)))["records"]
        for record in records[1:-1]:
            name, start, end, speed = record["args"]
            assert end-start == lengths[name[:2]]*4096
            assert speed == round(move.SPEED[name[:2]]*4096)
    assert 396 < sum(length/move.SPEED[name] for name, length in lengths.items()) < 403


def test_whistle_audio():
    sound = move.DATA/"sound"
    index = {key: (offset, size, flags) for key, offset, size, flags in
             struct.iter_unpack("<4I", (sound/"sound.pkh").read_bytes())}
    with (sound/"sound.pkb").open("rb") as archive:
        for slot, sample in enumerate((77, 78), len(move.CUES)):
            source, raw, _ = _extract_raw_wave(archive, index, "3D_116", sample)
            copied, data, _ = _extract_raw_wave(archive, index, move.BANK, slot)
            assert data == raw and copied[32:36] == source[32:36]


def test_freeze():
    stock = "effect3d/eff/eff10019001.pac/"
    ice = f"effect3d/eff/eff{move.ACT}01.pac/"
    assert api.read(stock+"01.nsbmd") == api.read(ice+"01.nsbmd")
    source = api.motion_json(stock+"03.nsbca")["anims"][0]["joints"]
    panels = api.motion_json(ice+"03.nsbca")["anims"][0]["joints"]
    for i in range(4):
        assert panels[i]["s"][move.FLOP] == source[i]["s"][30]
    z = panels[0]["t"][move.STOMP][2]
    near = panels[1]["t"][move.STOMP][2]-4*panels[1]["s"][move.STOMP][2]
    assert move.runner(move.STOMP)[2] < z+near*panels[0]["s"][move.STOMP][2] < move.runner(move.FLOP)[2]
    far = panels[2]["t"][-1][2]+8*panels[2]["s"][-1][2]
    assert move.runner(move.FRAMES-1)[2]+12 < z+far*panels[0]["s"][-1][2]


def test_opening_glints():
    folder = f"effect3d/eff/eff{move.ACT}03.pac/"
    tracks = api.motion_json(folder+"03.nsbca")["anims"][0]["joints"][1:]
    materials = nsbma.decode(api.read(folder+"04.nsbma"))["anims"][0]["materials"]
    glints = [(track, mat["alpha"]["data"]) for track, mat in zip(tracks, materials)
              if mat["name"].startswith("spray")]
    assert glints
    hold = move.CUTS[0][2]
    for track, alpha in glints:
        for f in range(hold-1, move.LAUNCH+1):
            assert alpha[f] == 0 and track["s"][f] == [0, 0, 0]
        for start, end in ((move.STOMP, hold), (move.LAUNCH, move.FLOP)):
            visible = [f for f in range(start, end) if alpha[f]]
            assert len(visible) >= 2
            assert all(track["t"][a][2] < track["t"][b][2] for a, b in zip(visible, visible[1:]))


def test_exit():
    camera = api.motion_json(f"model/pac/cmr/cmr{move.ACT}00.pac/01.nsbca")["anims"][0]
    eye = camera["joints"][1]["t"]
    for f in range(move.FLICK, move.CATCH):
        assert dist(eye[f], eye[f+1]) < 9
    first = move.CUTS[-1][1]
    distance = [dist(eye[f], move.runner(f)) for f in range(first, move.FRAMES)]
    assert all(a < b for a, b in zip(distance, distance[1:]))
    assert distance[-1] > 2.5*distance[0]
    assert eye[move.FRAMES-1][2] < move.runner(first)[2]
    assert -400 < move.runner(0)[2] < 0 < move.runner(move.FRAMES-1)[2] < 400


def check_floor(rig, joints):
    for offset in (0, move.FRAMES):
        for name, start, end in move.CUTS:
            frame = start
            while frame < end:
                i = offset+int(frame)
                u = frame-int(frame)
                pose = [dict(t=[lerp3(j["t"][i], j["t"][i+1], u)],
                             r=[blend_rotation(j["r"][i], j["r"][i+1], u)]) for j in joints]
                assert move.lowest_point(rig, pose, 0) > move.ice_lift(frame)
                frame += move.SPEED[name]


def attacker_frames():
    frames = list(range(move.FRAMES))
    first = move.CUTS[1][1]
    frames[first:first] = range(2*move.FRAMES, 2*move.FRAMES+move.WHISTLE_FRAMES)
    return frames


def check_flick(rig, joints, ball):
    parents, vertices = rig
    boots = [v for v in vertices if any(i in (18, 21) for i, *_ in v)]
    chains = {}
    for vertex in boots:
        for i, *_ in vertex:
            chain = []
            node = i
            while node >= 0:
                chain.append(node)
                node = parents[node]
            chains[i] = chain

    frames = attacker_frames()
    centers = [ball[f] if f < move.FRAMES else ball[move.CUTS[0][2]] for f in frames]
    for tick in range(8*(len(frames)-1)+1):
        f, part = divmod(tick, 8)
        next_frame = min(f+1, len(frames)-1)
        u = part/8
        center = lerp3(centers[f], centers[next_frame], u)
        a, b = frames[f], frames[next_frame]
        pose = [dict(t=[lerp3(j["t"][a], j["t"][b], u)],
                     r=[blend_rotation(j["r"][a], j["r"][b], u)]) for j in joints]
        if a >= 2*move.FRAMES:
            assert move.lowest_point(rig, pose, 0) > 0
        for vertex in boots:
            front = sum(w*world_point(pose, chains[i], 0, xyz)[2] for i, w, *xyz in vertex)
            assert center[2]-front >= 2, (tick, front, center)
        if a == move.FLICK and not part:
            toe = [world_point(pose, chains[i], 0, xyz) for v in boots for i, w, *xyz in v if i == 21 and w == 1]
            assert min(dist(center, p) for p in toe) < 2.06


def check_dive(rig, joints):
    launch, land = move.LAUNCH, move.FLOP
    height = [y for _, y, _ in joints[2]["t"][:move.FRAMES]]
    assert height[launch] < height[move.FLICK]-1
    assert 34 <= (land-launch)/move.SPEED["01"] <= 41
    clearance = [move.lowest_point(rig, joints, f)-move.ice_lift(f) for f in range(launch, land+1)]
    assert clearance[0] < .5 and clearance[-1] < .5
    assert max(clearance) > 8 and min(clearance[5:-2]) > 3
    assert height[land+3] > height[land] > height[move.CATCH]-.1


def check_follow_through(joints):
    _, first, last = move.CUTS[3]
    strokes = [world_point(joints, (6, 5, 4, 3, 2), f)[2]-world_point(joints, (9, 8, 7, 3, 2), f)[2]
               for f in range(first, last+1)]
    assert min(strokes) < -3 and max(strokes) > 3
    for f in range(move.FRAMES+move.SLIP, move.FRAMES+move.CUTS[-1][1]):
        left = world_point(joints, (18, 17, 16, 2), f)
        right = world_point(joints, (21, 20, 19, 2), f)
        assert right[0]-left[0] > 3.5


def test_glide():
    for size in range(3):
        act = move.ACT+1 if size == 1 else move.ACT
        ball = api.motion_json(f"model/pac/bal_pac/bal{act}01.pac/02.nsbca")["anims"][0]["joints"][2]["t"]
        assert max(p[1] for p in ball[move.FLICK:move.CATCH]) > 24
        motion = api.motion_json(f"model/char/pcm/pcm{move.ACT}0{size}.pac/02.nsbca")["anims"][0]
        assert motion["frames"] == 2*move.FRAMES+move.WHISTLE_FRAMES
        waist = motion["joints"][2]
        path = waist["t"][:move.FRAMES]
        assert path[move.FLOP][2]-path[move.LAUNCH][2] > 40
        assert all(b[2]-a[2] > 5 for a, b in zip(path[move.FLOP:], path[move.FLOP+1:]))
        defender = waist["t"][move.FRAMES:2*move.FRAMES]
        assert defender[move.SLIP][1] < move.ICE_HEIGHT+4.5 < defender[move.SLIP-6][1]
        catch_step = move.FRAMES+move.SLIP-3
        lead = world_point(motion["joints"], (21, 20, 19, 2), catch_step)
        trailing = world_point(motion["joints"], (18, 17, 16, 2), catch_step)
        assert lead[1] > trailing[1]+2
        assert max(p[1] for p in defender[move.SLIP:]) < move.ICE_HEIGHT+5
        rig = move.contact_vertices(size)
        check_floor(rig, motion["joints"])
        check_flick(rig, motion["joints"], ball)
        check_dive(rig, motion["joints"])
        check_follow_through(motion["joints"])
        for f in range(2*move.FRAMES):
            assert move.lowest_point(rig, motion["joints"], f) > move.ice_lift(f % move.FRAMES)
        source = api.motion_json(f"model/char/pcm/pcm1003900{size}.pac/02.nsbca")["anims"][0]["joints"]
        start = 2*move.FRAMES
        sequence = attacker_frames()+list(range(move.FRAMES, start))
        for joint, original in zip(motion["joints"], source):
            if original.get("r"):
                for i in range(13):
                    assert dist(joint["r"][start+i], original["r"][i+1]) < .003
            for a, b in zip(sequence, sequence[1:]):
                if b != move.FRAMES:
                    # The trace of the relative rotation is 1 + 2 cos(angle).
                    assert sum(x*y for x, y in zip(joint["r"][a], joint["r"][b])) > 2
        assert waist["t"][move.PASS-4][2] < defender[move.PASS][2] < waist["t"][move.PASS+5][2]
        for f in range(move.FLICK, move.FRAMES):
            head = world_point(motion["joints"], (10, 3, 2), f, [0, 2, 0])
            assert dist(ball[f], head) > 5
        for f in range(move.CATCH, move.FRAMES):
            assert waist["r"][f][5] > .95
            offset = 6.4 if size == 1 else 4.1
            assert abs(ball[f][1]-waist["t"][f][1]-offset) < .6
            assert abs(ball[f][2]-waist["t"][f][2]) < 1.6


def test_formation():
    folder = f"effect3d/eff/eff{move.ACT}02.pac"
    assert api.read(folder+"/01.nsbmd") == api.read("effect3d/eff/eff10039010.pac/01.nsbmd")
    joints = api.motion_json(folder+"/03.nsbca")["anims"][0]["joints"]
    birds = joints[1:-1]
    assert len(birds) == 4
    assert all(scale == [0, 0, 0] for scale in joints[-1]["s"])
    mesh = api.model_json(folder+"/01.nsbmd")["meshes"][0]["positions"]
    vertices = set(zip(mesh[::3], mesh[1::3], mesh[2::3]))
    first = move.CUTS[2][1]
    for bird in birds:
        for f, (pos, rot, scale) in enumerate(zip(bird["t"], bird["r"], bird["s"]), first):
            assert pos[1]+scale[0]*min(apply3(v, rot)[1] for v in vertices) >= move.ice_lift(f)
    for f in range(70, move.FRAMES):
        assert all(bird["s"][f-first][0] > .85 for bird in birds)
        points = [bird["t"][f-first] for bird in birds]
        x, _, z = move.runner(f)
        for left, right in (points[:2], points[2:]):
            assert left[0] < x < right[0]
            assert abs(left[0]+right[0]-2*x) < .01
            assert left[2] == right[2] < z
        assert points[2][0] < points[0][0] and points[2][2] < points[0][2]
        assert min(dist(p, move.opponent(f)) for p in points) > 9


if __name__ == "__main__":
    test_command()
    test_timing()
    test_whistle_audio()
    test_freeze()
    test_opening_glints()
    test_exit()
    test_glide()
    test_formation()
