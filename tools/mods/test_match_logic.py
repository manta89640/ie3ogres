#!/usr/bin/env python3
"""Compare opening-match simulation and screen output against a trace from another build."""

import argparse
import json
import zlib
from pathlib import Path

from ingame_capture import OpeningMatchReplay, ROOT, play_opening_match


class MatchReplay(OpeningMatchReplay):
    def __init__(self, rom, symbols):
        super().__init__(rom, symbols)
        self.manager = self.address("gActiveUnitMan")
        self.ball = self.address("gBall")
        self.samples = []

    def players(self):
        manager = self.u32(self.manager)
        companions = self.u32(manager + 8)
        for slot in range(min(self.u16(manager + 24), 32)):
            unit = self.u32(companions + slot * 4)
            if not unit:
                continue
            field = self.u32(unit + 0x84)
            think = self.u32(unit + 0x88)
            if field and think:
                # The animation clock and sprite frame follow rendering time independently of physics.
                presence = self.bytes(field, 12) + self.bytes(field + 0x12, 14)
                yield [slot, self.u16(unit + 0x4E), zlib.crc32(presence), zlib.crc32(self.bytes(think, 0x90))]

    def frame(self, keys=0, touch=None):
        super().frame(keys, touch)
        refresh = self.frame_no - self.match_delay
        if 3069 <= refresh <= 3380:
            ticks = self.u32(self.elapsed)
            assert ticks < 2, f"Late match update at refresh {self.frame_no}"
            if ticks == 1:
                self.samples.append(dict(refresh=refresh, players=list(self.players()),
                                         ball=zlib.crc32(self.bytes(self.ball, 0x60)),
                                         rng=[self.bytes(addr, 8).hex() for addr in self.random_states],
                                         video=zlib.crc32(self.video())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rom", type=Path, default=ROOT / "build/ie3ogre.jp.nds")
    parser.add_argument("--symbols", type=Path, default=ROOT / "build/main.nef.xMAP")
    parser.add_argument("--trace", type=Path)
    parser.add_argument("--compare", type=Path)
    args = parser.parse_args()
    core = MatchReplay(args.rom, args.symbols)
    play_opening_match(core, shoot=False)
    core.run(3380 + core.match_delay - core.frame_no)
    rows = core.samples
    assert len(rows) == 156 and all(len(row["players"]) == 8 for row in rows), "Expected opening match"
    assert len({row["ball"] for row in rows}) > 10, "Ball did not move"
    if args.compare:
        expected = json.loads(args.compare.read_text())
        screen_changes = 0
        for before, after in zip(expected, rows, strict=True):
            screen_changes += before["video"] != after["video"]
            for key in ("refresh", "players", "ball", "rng"):
                assert before[key] == after[key], f"{key} differs at refresh {after['refresh']}"
        print(f"{len(rows)} identical match states, {screen_changes} screen pairs differ")
    if args.trace:
        args.trace.write_text(json.dumps(rows) + "\n")


if __name__ == "__main__":
    main()
