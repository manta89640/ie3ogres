"""Check The Garrison's packed player motions, timing and three-defender staging."""

from the_garrison import (
    ACT, ALL_CUTS, BLOCK_CUTS, DATA, SB_CUTS, SB_HIT_FRAME, SHARED_CUTS, SPEED,
    art, author, kit, nsbma, player_motion, shot_contact,
)


def test_garrison_motion():
    for size in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{size:02d}00.nsbmd")
        pack = DATA / f"model/char/pcm/pcm{ACT}{size:02d}.pac"
        clips, motion = player_motion(nodes)
        assert clips == (pack / "01.ctb").read_bytes()
        assert motion == (pack / "02.nsbca").read_bytes()
        # All four roles share a file, loaded once for each distinct body size.
        assert len(motion) <= 84 * 1024
        anim = author.motion.decode(motion)["anims"][0]
        joints = {node["name"]: track for node, track in zip(nodes, anim["joints"], strict=True)}
        records = author.ctb.parse(clips)["records"][1:-1]
        ranges = {name: (start // 4096, end // 4096, speed / 4096)
                  for name, start, end, speed in (record["args"] for record in records)}
        assert len(ranges) == len(records) == 34
        for role in ("df_s0", "df_s1", "df_s2", "at_s0"):
            cuts = SHARED_CUTS + BLOCK_CUTS if role == "at_s0" else ALL_CUTS
            for cut, first, last in cuts:
                start, end, speed = ranges[f"{cut[:2]}_{role}{cut[2:]}"]
                assert 0 <= start < end < anim["frames"]
                assert abs((end - start) / speed - (last - first) / SPEED) < 1

        for partner in ("df_s1", "df_s2"):
            _, folded, _ = ranges[f"03_{partner}"]
            start, end, _ = ranges[f"04_{partner}"]
            for side in ("L", "R"):
                shoulder = "arm1" + side
                elbow = "arm2" + side
                wrist = kit.world_point(joints, ["arm3" + side, elbow, shoulder], folded)
                bend = kit.world_point(joints, [elbow, shoulder], folded)
                assert abs(wrist[0]) < abs(bend[0]) and abs(wrist[1] - bend[1]) < 0.1
                for bone in (shoulder, elbow):
                    rotations = joints[bone]["r"]
                    assert all(r == rotations[folded] for r in rotations[start:end + 1])

        for cut in ("04", "06", "06_1"):
            for actor, x in enumerate((0, -art.TOWER_X, art.TOWER_X)):
                start, end, _ = ranges[f"{cut[:2]}_df_s{actor}{cut[2:]}"]
                roots = joints["root"]["t"][start:end + 1]
                assert all(abs(pos[0] - x) < 1 for pos in roots)
                assert roots[-1][1] > 100
                if actor:
                    continue
                for frame in range(start, end + 1):
                    for name in ("waist", "chest", "head"):
                        assert abs(joints[name]["r"][frame][0] - 1) < 0.001
                    for side in ("L", "R"):
                        chain = ["arm3" + side, "arm2" + side, "arm1" + side, "chest", "waist"]
                        hand = kit.world_point(joints, chain, frame)
                        assert abs(hand[0]) > abs(joints["arm1" + side]["t"][frame][0])


def test_shoot_block_impact():
    pack = DATA / f"effect3d/eff/eff{ACT}03.pac"
    materials = nsbma.decode((pack / "04.nsbma").read_bytes())["anims"][0]["materials"]
    tracks = author.motion.decode((pack / "03.nsbca").read_bytes())["anims"][0]["joints"][1:]
    joints = {m["name"]: joint for m, joint in zip(materials, tracks, strict=True)}
    alpha = {m["name"]: m["alpha"]["data"] for m in materials}
    first = SB_HIT_FRAME // 2
    wide = SB_CUTS[1][1] // 2
    for name in ("sb_fracture", "sb_dust_0", "sb_dust_1", "sb_dust_2"):
        assert not any(alpha[name][:first]) and alpha[name][first]
        x, y, z = shot_contact(SB_HIT_FRAME)
        px, py, pz = joints[name]["t"][first]
        assert abs(px - x) < 0.001 and abs(py - y) < 0.001 and pz > z
    assert all(alpha["sb_fracture"][first:])
    for i in range(3):
        assert not any(alpha[f"sb_dust_{i}"][wide:])
    for i in range(4):
        name = f"sb_chip_{i}"
        assert not any(alpha[name][:first]) and alpha[name][first] == 31
        assert not any(alpha[name][wide:])
        start, end = joints[name]["t"][first:first+2]
        assert abs(end[0]) > abs(start[0]) and end[2] > start[2]


if __name__ == "__main__":
    test_garrison_motion()
    test_shoot_block_impact()
