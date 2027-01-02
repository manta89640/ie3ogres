"""Exercise CPU team play across opponent levels in headless melonDS."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ingame_capture import OpeningMatchReplay, ROOT, play_opening_match
from test_mod_save import opening_fixture


def distance(dx, dy):
    short, long = sorted((abs(dx), abs(dy)))
    return long + short // 2


class LeagueReplay(OpeningMatchReplay):
    def __init__(self, rom, level, symbols, turnover, team=35, breakaway=False):
        super().__init__(rom, symbols)
        self.level = level
        self.team = team
        self.turnover = turnover or breakaway
        self.breakaway = breakaway
        self.covered = False
        self.guarded = False
        self.keeper_pass = None
        self.keeper_receiver = None
        self.configured_level = self.address("opponentLevel")
        self.logic = self.address("gLogicThink")
        self.game = self.address("gGameData")
        self.manager = self.address("gActiveUnitMan")
        self.ball = self.address("gBall")
        self.field = self.address("gFieldEnvData")
        self.pass_lengths = []
        self.pass_gains = []
        self.shots = []
        self.forward_options = []
        self.next_owners = []
        self.pending = None
        self.last_action = None
        self.last_tick = None
        self.pressed = False
        self.plan = self.address("@unnamed@EliteMatchAI_cpp@::plan")
        self.configured = False
        self.seen = set()
        self.actions = set()
        self.owners = set()
        self.switched = False
        self.turnover_tick = None

    def put(self, addr, data):
        offset = addr - 0x02000000
        self.mv[offset:offset + len(data)] = data

    def unit(self, slot):
        return self.u32(self.u32(self.u32(self.manager) + 8) + 4 * slot)

    def position(self, addr):
        return self.s32(addr) >> 12, self.s32(addr + 4) >> 12

    def place_attacker(self, slot, x, y):
        sign = self.s32(self.plan + 0x2c)
        assert sign in (-1, 1)
        position = self.u32(self.unit(slot) + 0x84)
        for offset, delta in ((0, x), (4, y * sign)):
            origin = self.s32(self.field + 0xd4 + offset)
            self.put(position + offset, (origin + (delta << 12)).to_bytes(4, "little", signed=True))

    def observe_keeper(self, owner, attacking):
        if self.keeper_pass and self.keeper_receiver is None and owner < 32 and owner != 16:
            self.keeper_receiver = owner
        state = self.u32(self.unit(16) + 0x88)
        if not state:
            return
        action = self.u16(state + 0x1c)
        sign = self.s32(self.plan + 0x2c)
        if attacking and owner == 16 and action == 26 and not self.keeper_pass:
            x, y = self.position(self.u32(self.unit(16) + 0x84))
            tx, ty = self.position(state + 8)
            self.keeper_pass = distance(tx - x, ty - y), (ty - y) * sign
        if self.breakaway and self.switched and owner == 6 and not attacking and action in (9, 47):
            tx, ty = self.position(state)
            cx, cy = self.position(self.field + 0xd4)
            depth = (ty - cy) * sign - self.s32(self.plan + 0x4c + 0x21c)
            if 0 < tx - cx <= 33 and 6 <= depth <= 24:
                self.guarded = True

    def observe_attack(self, owner, attacking):
        tick = self.u32(self.game + 4)
        if tick == self.last_tick:
            return
        self.last_tick = tick
        if self.pending and owner < 32 and owner != self.pending:
            self.next_owners.append(owner)
            self.pending = None
        previous = self.last_action
        self.last_action = None
        if not attacking or not 17 <= owner < 27:
            return
        u = self.unit(owner)
        state = self.u32(u + 0x88)
        action = self.u16(state + 0x1c)
        self.last_action = owner, action
        x, y = self.position(self.u32(u + 0x84))
        sign = self.s32(self.plan + 0x2c)
        if action == 24:
            spots = (self.position(self.u32(self.unit(i) + 0x84)) for i in range(17, 27) if i != owner)
            reach = self.u32(self.plan + 0x4c + 0x228)
            self.forward_options.append(sum((py - y) * sign > 18 and distance(px - x, py - y) <= reach
                                            for px, py in spots))
        if self.last_action == previous:
            return
        if action == 26:
            tx, ty = self.position(state + 8)
            self.pass_lengths.append(distance(tx - x, ty - y))
            self.pass_gains.append((ty - y) * sign)
            self.pending = owner
        elif action == 27:
            cx, cy = self.position(self.field + 0xd4)
            self.shots.append((x - cx, (y - cy) * sign))

    def summary(self):
        return dict(lengths=self.pass_lengths, gains=self.pass_gains, next_owners=self.next_owners,
                    keeper_pass=self.keeper_pass, keeper_receiver=self.keeper_receiver,
                    shots=self.shots, forward_options=sum(self.forward_options), carry_ticks=len(self.forward_options))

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
        attacking = self.bytes(self.plan + 0x48, 1)[0]
        valid = self.u8(self.plan + 0x49)
        if valid:
            self.observe_keeper(owner, attacking)
            self.seen.add(attacking)
            if attacking:
                assert self.u32(self.plan + 0x4c + 0x228) == (self.u16(self.field + 0xc8) or 192)
            else:
                marks = [self.s32(self.plan + 4 * slot) for slot in range(11)]
                available = [slot for slot in range(1, 11) if self.u8(self.plan + 0x4c + 24 * slot + 20)]
                holder = self.u32(self.plan + 0x30)
                assert marks[0] == -1
                assigned = [job for job in marks if job != -1]
                assert len(set(assigned)) == len(assigned)
                assert all(job in (-3, -2) or 0 <= job < 11 for job in assigned)
                assert all(job == -1 or i in available for i, job in enumerate(marks))
                if available:
                    assert marks.count(holder) == 1 and marks.index(holder) in available
                    self.pressed = True
                    if self.switched and holder == 6 and -2 in marks and 9 in marks:
                        self.covered = True
                else:
                    assert marks == [-1] * 11
        for slot in range(16, 27):
            state = self.u32(self.unit(slot) + 0x88)
            if state:
                self.actions.add(self.u16(state + 0x1c))
        self.observe_attack(owner, valid and attacking)
        if self.turnover and not self.switched and valid and attacking and 16 <= owner < 27:
            if self.u16(self.u32(self.unit(owner) + 0x88) + 0x1c) not in (24, 26, 27):
                return
            # Let the kick-off update finish before changing the owner.
            tick = self.u32(self.game + 4)
            if self.turnover_tick is None:
                self.turnover_tick = tick
            if self.turnover_tick == tick:
                return
            if self.breakaway:
                self.place_attacker(6, 84, -116)
                self.place_attacker(9, -16, -122)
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
    phase.add_argument("--breakaway", action="store_true", help="Force a wide break with a central runner")
    phase.add_argument("--keeper", action="store_true", help="Expect an open-play keeper pass to a teammate")
    phase.add_argument("--defend", action="store_true", help="Expect defensive play after the opening kick")
    parser.add_argument("--frames", type=int, default=360, help="Refreshes to observe after the opening inputs")
    parser.add_argument("--rom", type=Path)
    parser.add_argument("--symbols", type=Path, default=ROOT / "build/main.nef.xMAP")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        rom = args.rom or Path(tmp) / "league.nds"
        if not args.rom:
            opening_fixture(rom)
        replay = LeagueReplay(rom, args.level, args.symbols, args.turnover, args.team, args.breakaway)
        play_opening_match(replay, shoot=False)
        replay.run(args.frames)
        if not replay.seen:
            replay.run(540)
        print("Team", args.team, "level", args.level, "owners", sorted(replay.owners), "actions", sorted(replay.actions),
              "plan phases", sorted(replay.seen))
        print(json.dumps(replay.summary()))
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
        if replay.turnover:
            assert replay.switched and 6 in replay.owners and replay.seen == {0, 1} and replay.pressed
            if args.breakaway:
                assert replay.covered, "Expected separate pressure, goal cover and a mark on the central runner"
                assert replay.guarded, "Expected the keeper to shade the near post and cover the cutback"
        elif args.keeper:
            assert replay.keeper_pass and replay.keeper_receiver is not None
            length, gain = replay.keeper_pass
            assert 48 <= length <= (replay.u16(replay.field + 0xc8) or 192) and gain >= 18
            assert 17 <= replay.keeper_receiver < 27
        elif args.defend:
            assert 0 in replay.seen and replay.pressed
        else:
            assert 1 in replay.seen and replay.actions.intersection({24, 26, 27})


if __name__ == "__main__":
    main()
