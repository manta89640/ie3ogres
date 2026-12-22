#!/usr/bin/env python3
"""Replay the opening match in headless melonDS and check frame pacing and sprite traffic."""

import argparse
import json
import re
import struct
import zlib
from pathlib import Path

from ingame_capture import Core, ROOT, play_opening_match


MATCH_START = 2968
PLAYER_POOL_BYTES = 22 * 1024


class RenderReplay(Core):
    def __init__(self):
        super().__init__(str(ROOT / "build" / "ie3ogre.jp.nds"), loglevel=4)
        link_map = (ROOT / "build" / "main.nef.xMAP").read_text(errors="ignore")

        def address(name):
            match = re.search(r"^\s*([\da-fA-F]{8})\s+\w+\s+\.bss\s+" + re.escape(name) + r"\s", link_map, re.M)
            if not match:
                raise RuntimeError(f"Missing {name} in the ROM map")
            return int(match[1], 16)

        self.stats = address("gRenderStats")
        self.elapsed = address("sEvenFrames")
        self.pool = address("Vram::sTexPool")
        self.force_upload = address("Vram::sUploadAll") - 0x02000000
        self.samples = []
        self.inputs = []
        self.start = None

    def frame(self, keys=0, touch=None):
        if self.frame_no + 1 == MATCH_START:
            self.start = self.save()
            self.initial_bytes = self.u32(self.stats + 24)
        super().frame(keys, touch)
        if self.frame_no < MATCH_START:
            return
        self.inputs.append((keys, touch))
        frames, lines, lists, stacks, hits, tests, uploaded, deferred = struct.unpack(
            "<8I", self.bytes(self.stats, 32)
        )
        self.samples.append(dict(refresh=self.frame_no, ticks=self.u32(self.elapsed),
                                 frames=frames, line_underflows=lines, list_overflows=lists,
                                 stack_overflows=stacks, cache_hits=hits, map_tests=tests,
                                 sprite_bytes=uploaded, deferred_chunks=deferred,
                                 pool_bytes=self.u32(self.pool + 16), video_crc=zlib.crc32(self.video())))

    def compare_full_uploads(self):
        self.load(self.start)
        before = self.u32(self.stats + 24)
        for args, row in zip(self.inputs, self.samples, strict=True):
            self.mv[self.force_upload] = 1
            super().frame(*args)
            if zlib.crc32(self.video()) != row["video_crc"]:
                raise AssertionError(f"Full and sparse uploads differ at refresh {self.frame_no}")
        return self.u32(self.stats + 24) - before


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path)
    args = parser.parse_args()
    core = RenderReplay()
    play_opening_match(core, shoot=False)
    core.run(350)
    rows = core.samples
    if args.trace:
        args.trace.write_text(json.dumps(rows, indent=2) + "\n")
    first, last = rows[0], rows[-1]
    late = [row["refresh"] for row in rows[1:] if row["ticks"] == 2]
    frames = last["frames"] - first["frames"]
    traffic = last["sprite_bytes"] - core.initial_bytes
    print(f"{frames} frames, {traffic} sprite bytes, late updates at {late}")
    print({key: last[key] - first[key] for key in (
        "line_underflows", "list_overflows", "stack_overflows", "cache_hits", "map_tests", "deferred_chunks"
    )})
    assert first["pool_bytes"] == last["pool_bytes"] == PLAYER_POOL_BYTES, "Opening match did not load"
    assert len({row["video_crc"] for row in rows}) > 100, "Match did not advance"
    assert last["cache_hits"] > 0, "No map visibility results were reused"
    for name in ("line_underflows", "list_overflows", "stack_overflows"):
        assert last[name] == first[name], f"Graphics error during match: {name}"
    full = core.compare_full_uploads()
    print(f"{len(rows)} identical screen pairs, {full} bytes with full uploads")
    assert 0 < traffic < full // 2, "Expected sparse sprite updates"
    assert not late, "Missed a two-refresh deadline"


if __name__ == "__main__":
    main()
