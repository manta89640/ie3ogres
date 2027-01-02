"""Exercise CPU team play across opponent levels in headless melonDS."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ingame_capture import OpeningMatchReplay, ROOT, play_opening_match
from test_mod_save import opening_fixture


class LeagueReplay(OpeningMatchReplay):
    def __init__(self, rom, level, symbols, turnover, team=35):
        super().__init__(rom, symbols)
        self.level = level
        self.team = team
        self.turnover = turnover
        self.configured_level = self.address("opponentLevel")
        self.logic = self.address("gLogicThink")
        self.game = self.address("gGameData")
        self.manager = self.address("gActiveUnitMan")
        self.ball = self.address("gBall")
        self.field = self.address("gFieldEnvData")
        self.pass_lengths = []
        self.passer = None
        self.pressed = False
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
            number = self.team.to_bytes(2, "little")
            self.put(self.game + 0x4f0, number)
            self.put(self.game + 0x504, bytes([1, 1, self.level]))
            self.put(self.logic + 0x2bc, number + bytes([1, self.level]))
            self.put(self.logic + 0x2c6, bytes([1, 0]))
            self.configured = True
        if self.frame_no < 3100 or not self.u32(self.game + 4):
            return
        owner = self.u32(self.ball + 0x48)
        if owner < 32:
            self.owners.add(owner)
        attacking = self.bytes(self.plan + 0x2a8, 1)[0]
        valid = self.u8(self.plan + 0x2a9)
        if valid:
            self.seen.add(attacking)
            if attacking:
                assert self.u32(self.plan + 0x228) == (self.u16(self.field + 0xc8) or 192)
            else:
                marks = [self.s32(self.plan + 0x260 + 4 * slot) for slot in range(11)]
                available = [slot for slot in range(1, 11) if self.u8(self.plan + 24 * slot + 20)]
                holder = self.u32(self.plan + 0x290)
                assert marks[0] == -1
                if available:
                    assert marks.count(holder) == 1 and marks.index(holder) in available
                    self.pressed = True
                else:
                    assert marks == [-1] * 11
        for slot in range(16, 27):
            state = self.u32(self.unit(slot) + 0x88)
            if state:
                self.actions.add(self.u16(state + 0x1c))
        passer = None
        if valid and attacking and 16 <= owner < 27:
            state = self.u32(self.unit(owner) + 0x88)
            if self.u16(state + 0x1c) == 26:
                passer = owner
                if self.passer != owner:
                    pos = self.u32(self.unit(owner) + 0x84)
                    dx, dy = sorted(abs((self.s32(pos + axis) >> 12) - (self.s32(state + 8 + axis) >> 12))
                                    for axis in (0, 4))
                    self.pass_lengths.append(dy + dx // 2)
        self.passer = passer
        if self.turnover and not self.switched and valid and attacking and 16 <= owner < 27:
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
    parser.add_argument("--team", type=int, default=35, help="Opponent team number (default SP Fixers)")
    phase = parser.add_mutually_exclusive_group()
    phase.add_argument("--turnover", action="store_true", help="Force a turnover after the CPU takes possession")
    phase.add_argument("--defend", action="store_true", help="Expect defensive play after the opening kick")
    parser.add_argument("--rom", type=Path)
    parser.add_argument("--symbols", type=Path, default=ROOT / "build/main.nef.xMAP")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        rom = args.rom or Path(tmp) / "league.nds"
        if not args.rom:
            opening_fixture(rom)
        replay = LeagueReplay(rom, args.level, args.symbols, args.turnover, args.team)
        play_opening_match(replay, shoot=False)
        replay.run(360)
        if not replay.seen:
            replay.run(540)
        print("Team", args.team, "level", args.level, "owners", sorted(replay.owners), "actions", sorted(replay.actions),
              "plan phases", sorted(replay.seen), "pass lengths", replay.pass_lengths)
        assert replay.configured and replay.u32(replay.game + 4) > 300
        assert not replay.u16(replay.logic + 0x2f2) & 0x4000
        assert replay.u32(replay.configured_level) == args.level
        teams = json.loads((ROOT / "files/data_iz/logic/team.json").read_text())["entries"]
        roster = next(team["members"] for team in teams if team["teamNo"] == args.team)
        offsets = {m["unitNo"]: m["levelOffset"] for m in roster}
        for i in range(16, 27):
            unit = replay.unit(i)
            assert replay.u16(unit + 0x8e) & 8
            unit_id = replay.u16(unit + 0x4e) & 0x7fff
            expected = max(1, min(99, args.level + offsets[unit_id]))
            assert replay.bytes(replay.u32(unit + 0x68) + 0x4a, 1)[0] == expected
        if args.turnover:
            assert replay.switched and replay.seen == {0, 1} and replay.pressed
        elif args.defend:
            assert 0 in replay.seen and replay.pressed
        else:
            assert 1 in replay.seen and replay.actions.intersection({24, 26, 27})


if __name__ == "__main__":
    main()
