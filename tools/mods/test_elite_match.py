"""Exercise both CPU difficulties and open-play decisions in headless melonDS."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ingame_capture import OpeningMatchReplay, ROOT, play_opening_match
from test_mod_save import opening_fixture


class LeagueReplay(OpeningMatchReplay):
    def __init__(self, rom, level, symbols, turnover):
        super().__init__(rom, symbols)
        self.level = level
        self.turnover = turnover
        self.configured_level = self.address("opponentLevel")
        self.logic = self.address("gLogicThink")
        self.game = self.address("gGameData")
        self.manager = self.address("gActiveUnitMan")
        self.ball = self.address("gBall")
        self.plan = self.address("@unnamed@EliteMatchAI_cpp@::plan")
        self.configured = False
        self.seen = set()
        self.actions = set()
        self.owners = set()
        self.switched = False

    def put(self, addr, data):
        offset = addr - 0x02000000
        self.mv[offset:offset + len(data)] = data

    def unit(self, slot):
        return self.u32(self.u32(self.u32(self.manager) + 8) + 4 * slot)

    def frame(self, keys=0, touch=None):
        super().frame(keys, touch)
        if self.frame_no < 2300:
            return
        if not self.configured and self.bytes(self.logic + 0x2bc, 4) == bytes([70, 0, 1, 1]):
            # Ask the regular match loader for SP Fixers, full rules and a fixed level.
            self.put(self.game + 0x4f0, bytes([35, 0]))
            self.put(self.game + 0x504, bytes([1, 1, self.level]))
            self.put(self.logic + 0x2bc, bytes([35, 0, 1, self.level]))
            self.put(self.logic + 0x2c6, bytes([1, 0]))
            self.configured = True
        if self.frame_no < 3100 or not self.u32(self.game + 4):
            return
        owner = self.u32(self.ball + 0x48)
        if owner < 32:
            self.owners.add(owner)
        attacking = self.bytes(self.plan + 0x2a8, 1)[0]
        difficulty = self.u32(self.plan + 0x2ac)
        if difficulty:
            assert difficulty == (2 if self.level == 99 else 1)
            self.seen.add(attacking)
        for slot in range(16, 27):
            state = self.u32(self.unit(slot) + 0x88)
            if state:
                self.actions.add(self.u16(state + 0x1c))
        if self.turnover and not self.switched and difficulty and attacking and 16 <= owner < 27:
            # Wait until the kick-off receiver has control of the ball.
            if self.u16(self.u32(self.unit(owner) + 0x88) + 0x1c) not in (24, 26, 27):
                return
            # Hand possession to a home midfielder to test the transition in the same replay.
            midfielder = self.u32(self.unit(6) + 0x84)
            self.put(self.ball, self.bytes(midfielder, 8))
            self.put(self.ball + 0x48, (6).to_bytes(4, "little"))
            self.switched = True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--level", type=int, choices=range(1, 100), metavar="1-99", default=99)
    parser.add_argument("--turnover", action="store_true")
    parser.add_argument("--rom", type=Path)
    parser.add_argument("--symbols", type=Path, default=ROOT / "build/main.nef.xMAP")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        rom = args.rom or Path(tmp) / "league.nds"
        if not args.rom:
            opening_fixture(rom)
        replay = LeagueReplay(rom, args.level, args.symbols, args.turnover)
        play_opening_match(replay, shoot=False)
        replay.run(360)
        print("Level", args.level, "owners", sorted(replay.owners), "actions", sorted(replay.actions),
              "plan phases", sorted(replay.seen))
        assert replay.configured and replay.u32(replay.game + 4) > 300
        assert not replay.u16(replay.logic + 0x2f2) & 0x4000
        assert replay.u32(replay.configured_level) == args.level
        teams = json.loads((ROOT / "files/data_iz/logic/team.json").read_text())["entries"]
        roster = next(team["members"] for team in teams if team["teamNo"] == 35)
        offsets = {m["unitNo"]: m["levelOffset"] for m in roster}
        for i in range(16, 27):
            unit = replay.unit(i)
            assert replay.u16(unit + 0x8e) & 8
            unit_id = replay.u16(unit + 0x4e) & 0x7fff
            expected = max(1, min(99, args.level + offsets[unit_id]))
            assert replay.bytes(replay.u32(unit + 0x68) + 0x4a, 1)[0] == expected
        if args.turnover:
            assert replay.switched and replay.seen == {0, 1}
        else:
            assert 1 in replay.seen and replay.actions.intersection({24, 26, 27})


if __name__ == "__main__":
    main()
