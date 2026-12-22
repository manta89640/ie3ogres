"""Check the exported keeper and goal effects against the animated net."""

import hissatsu_goals as goals
import hissatsu_keeper_impacts as keeper
import hissatsu_kit as kit
from effects import nsbma


def effect_path(code):
    return f"effect3d/eff/eff{code}01.pac"


def materials(path):
    return nsbma.decode((kit.DATA / path / "04.nsbma").read_bytes())["anims"][0]["materials"]


def test_trails():
    for goal in goals.GOALS:
        for code in (goal.code, goal.code+10):
            path = effect_path(code)
            textures = kit.api.texture_sources([path+"/01.nsbmd"])
            tips = [name for name in textures if name.endswith("_tip")]
            assert tips or goal == goals.INFERNO, code
            for name in tips:
                width, height, rgba = kit.api.nsbtx.decode(textures[name][1], name)
                alpha = rgba[3::4]
                assert max(alpha) and not any(alpha[(height-2)*width:]), (code, name)
            opacity = {m["name"]: m["alpha"]["data"] for m in materials(path)}
            if code == goal.code:
                trail = {goals.ZEAL: "comet", goals.TEMPEST: "band0", goals.INFERNO: "shot_trail"}[goal]
                assert len(opacity[trail]) == goals.END+1 and min(opacity[trail]) >= 19, code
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
                beam = "shot_trail" if goal == goals.INFERNO else "beam"
                assert all(opacity[beam][keeper.CONTACT:keeper.END+1]), code
            if goal == goals.INFERNO:
                assert {"ri_brush", "ri_embers", "ri_head", "ri_bow", "ri_edge_a", "ri_edge_b"} <= textures.keys()


def visible_poses(joint, alpha):
    for f in range(goals.NET-7, goals.END+1):
        if alpha[f]:
            yield f, f, joint["t"][f], joint["r"][f], joint["s"][f]
        if f < goals.END and (alpha[f] or alpha[f+1]):
            # Half-speed clips interpolate towards the first fully transparent key.
            yield (f, f+1, kit.lerp3(*joint["t"][f:f+2], .5),
                   kit.blend_rotation(*joint["r"][f:f+2], .5), kit.lerp3(*joint["s"][f:f+2], .5))


def test_net_clearance():
    for goal in goals.GOALS:
        path = effect_path(goal.code)
        net = goals.Net(goal.variant)
        ball = kit.api.motion_json(f"model/pac/bal_pac/bal{goal.code}01.pac/02.nsbca")
        path_keys = ball["anims"][0]["joints"][1]["t"]
        assert len(path_keys) - 1 - goals.HIT >= 59
        for f, point in enumerate(path_keys[goals.HIT:], goals.HIT):
            assert net.stretch[f] > 15 and abs(path_keys[goals.HIT][2] - point[2]) < 3, (goal.command, f)
        meshes = kit.api.model_json(path+"/01.nsbmd")["meshes"]
        joints = kit.api.motion_json(path+"/03.nsbca")["anims"][0]["joints"]
        for material, joint, mesh in zip(materials(path), joints[1:], meshes, strict=True):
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
    test_trails()
    test_net_clearance()
