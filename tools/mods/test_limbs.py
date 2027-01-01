#!/usr/bin/env python3
"""Check the repaired knockbacks, turns, strides and weight on all three body sizes."""

from math import atan2, degrees, dist

import abbey_road
import goose_cannon
import koutei_penguin_r as koutei
import seven_seed_burn as seven
import twin_raion as twin
import zeal_beyond as zeal
from hissatsu_kit import DATA, node_list, world_point
from nitro import author, motion

LEGS = {s: [f"leg{i}{s}" for i in (3, 2, 1)] + ["waist", "root"] for s in "LR"}


def load(act, size):
    nodes = node_list(f"model/char/pbb/pbb00{size:02d}00.nsbmd")
    pack = DATA / f"model/char/pcm/pcm{act}{size:02d}.pac"
    tracks = motion.decode((pack / "02.nsbca").read_bytes())["anims"][0]["joints"]
    records = author.ctb.parse((pack / "01.ctb").read_bytes())["records"][1:-1]
    clips = {r["args"][0]: range(r["args"][1] // 4096, r["args"][2] // 4096 + 1) for r in records}
    joints = {}
    for node, track in zip(nodes, tracks, strict=True):
        still = [node["t"]] * len(tracks[2]["t"]), [node["r"]] * len(tracks[2]["t"])
        joints[node["name"]] = {"t": track["t"] or still[0], "r": track["r"] or still[1]}
    return joints, clips


def test_goose_knees():
    for size in range(3):
        joints, clips = load(goose_cannon.ACT, size)
        for clip in ("02_df_s0", "02_df_s0_1"):
            for f in clips[clip]:
                for side in "LR":
                    knee = joints["leg2" + side]["r"][f]
                    assert degrees(atan2(knee[5], knee[4])) > -1, (size, clip, f, side)


def test_abbey_road_hips():
    for size in range(3):
        joints, clips = load(abbey_road.ACT, size)
        heights = [joints["waist"]["t"][f][1] for f in clips["02_at_s0"]]
        assert min(heights) > 0.75 * max(heights), (size, min(heights), max(heights))


def test_seven_seed_launch():
    for size in range(3):
        joints, clips = load(seven.ACT, size)
        first = clips["04_df_s0_1"].start + seven.k(seven.FAIL_BREAK_DT)
        points = [(LEGS[s], p) for s in "LR" for p in ((0, -1.78, 1.75), (0, -1.78, -0.8))]
        soles = [[world_point(joints, chain, f, p) for chain, p in points] for f in range(first - 1, first + 9)]
        turf = min(p[1] for p in soles[0])
        assert all(p[1] > turf - 0.02 for frame in soles for p in frame), size
        assert max(dist(a, b) for a, b in zip(soles[0], soles[1])) < 1, size


def test_tackle():
    for size in range(3):
        joints, clips = load(109700, size)
        hand = ["arm3L", "arm2L", "arm1L", "chest", "waist", "root"]
        track = [world_point(joints, hand, f) for f in clips["04_at_s0"]]
        steps = [dist(a, b) for a, b in zip(track, track[1:])]
        for before, step, after in zip(steps, steps[1:], steps[2:]):
            assert step < 2 * max(before, after) + 2, (size, before, step, after)


def ankle(joints, side, f):
    return world_point(joints, LEGS[side], f)


def test_twin_raion_drop():
    for size in range(3):
        joints, clips = load(twin.ACT, size)
        for role in ("at_s0", "at_s1"):
            clip = clips["05_" + role]
            seconds = (twin.T_END - twin.CUT_MAP["05"][0]) / (len(clip) - 1)
            height = [joints["root"]["t"][f][1] for f in clip]
            fall = [(a - 2 * b + c) / seconds ** 2 for a, b, c in zip(height, height[1:], height[2:])
                    if a > b > c > 1 and b < 60]
            assert len(fall) > 3 and sum(fall) / len(fall) < -240, (size, role, fall)
            folds = [degrees(atan2(joints["leg2L"]["r"][f][5], joints["leg2L"]["r"][f][4])) for f in clip]
            assert max(folds) - min(folds) > 70, (size, role)


def test_zeal_backswing():
    for size in range(3):
        joints, clips = load(zeal.ACT, size)
        behind = [ankle(joints, "R", f)[2] - joints["root"]["t"][f][2] for f in clips["05_at_s0"]]
        assert min(behind[:8]) < -3 and max(behind[:22]) > 5, (size, behind[:22])


def test_koutei_rise():
    for size in range(3):
        joints, clips = load(koutei.ACT, size)
        hips = [world_point(joints, ["waist", "root"], f)[1] for f in clips["03_at_s1"]]
        assert max(hips) - hips[0] > 15, (size, hips[0], max(hips))


def test_seven_seed_hold():
    path = DATA / f"model/pac/bal_pac/bal{seven.ACT}01.pac/02.nsbca"
    ball = motion.decode(path.read_bytes())["anims"][0]["joints"][2]["t"]
    for size in range(3):
        joints, clips = load(seven.ACT, size)
        hold = clips["05_df_s0"]
        assert ball[hold.start][2] - ball[hold.stop - 1][2] > 2
        for s, sign in (("L", 1), ("R", -1)):
            chain = [f"arm{i}{s}" for i in (3, 2, 1)] + ["chest", "waist", "root"]
            plant = ankle(joints, s, hold.start)
            for f in hold:
                palm = world_point(joints, chain, f, [1.1 * sign, 0, 0])
                assert 2 < dist(palm, ball[f]) < 2.3
                assert sign * (palm[0] - ball[f][0]) > 1.95
                assert dist(plant, ankle(joints, s, f)) < 0.02
                assert dist(ball[f], ball[f - 1]) < 0.3


def test_seven_seed_breathing():
    for size in range(3):
        joints, clips = load(seven.ACT, size)
        for clip in ("01_df_s0", "05_df_s0"):
            head = [world_point(joints, ["head", "chest", "waist", "root"], f, (0, 2, 2)) for f in clips[clip]]
            for i in range(len(head) - 25):
                assert max(dist(head[i], p) for p in head[i:i + 25]) > 0.12, (size, clip, i)


if __name__ == "__main__":
    test_goose_knees()
    test_abbey_road_hips()
    test_seven_seed_launch()
    test_seven_seed_hold()
    test_tackle()
    test_twin_raion_drop()
    test_zeal_backswing()
    test_koutei_rise()
    test_seven_seed_breathing()
    print("limb tests passed")
