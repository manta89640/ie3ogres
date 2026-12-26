#!/usr/bin/env python3
"""Check the repaired knockbacks, turns and strides on all three body sizes."""

from math import atan2, degrees, dist

import abbey_road
import goose_cannon
import seven_seed_burn as seven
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


if __name__ == "__main__":
    test_goose_knees()
    test_abbey_road_hips()
    test_seven_seed_launch()
    test_tackle()
    print("limb tests passed")
