"""Run the linked ARM selectors in a copy of a live Arsenal match."""
import re
import struct
from tempfile import TemporaryDirectory

from unicorn import Uc, UC_ARCH_ARM, UC_MODE_ARM
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_SP

from test_elite_match import LeagueReplay, Path, ROOT, opening_fixture, play_opening_match


class ArsenalReplay(LeagueReplay):
    memory = None

    def frame(self, keys=0, touch=None):
        super().frame(keys, touch)
        if self.memory is None and self.seen and self.u32(self.game + 4) > 300:
            self.memory = bytes(self.mv[:0x400000])


class Match:
    commands = 0x02400000

    def __init__(self, memory, link_map):
        self.symbols = {name: int(addr, 16) for addr, name in re.findall(
            r'^\s*([0-9A-F]{8}) \w+ \.(?:text|bss|itcm)\s+([^\t(\r\n]+)', link_map, re.M)}
        self.cpu = Uc(UC_ARCH_ARM, UC_MODE_ARM)
        self.cpu.mem_map(0x02000000, 0x410000)
        self.cpu.mem_write(0x02000000, memory)
        # The final two autoload records describe the ITCM and arena images.
        main = (ROOT / 'build/main.sbin').read_bytes()
        address, size, _, _, arena, _ = struct.unpack_from('<6I', main, len(main) - 36)
        assert address == 0x01ff8000 and 0 < size <= 0x8000
        self.cpu.mem_map(address, 0x8000)
        self.cpu.mem_write(address, main[-36-arena-size:-36-arena])
        self.game = self.word(self.symbols['gUtilGame'])
        self.units = self.word(self.word(self.symbols['gActiveUnitMan']) + 8)

    def word(self, address):
        return struct.unpack('<I', self.cpu.mem_read(address, 4))[0]

    def unit(self, index):
        return self.word(self.units + 4 * index)

    def call(self, name, *args):
        args = self.game, *args
        stop, stack = 0x0240fff0, 0x0240e000
        self.cpu.reg_write(UC_ARM_REG_LR, stop)
        self.cpu.reg_write(UC_ARM_REG_SP, stack)
        for i, value in enumerate(args[:4]):
            self.cpu.reg_write(UC_ARM_REG_R0 + i, value)
        if len(args) > 4:
            self.cpu.mem_write(stack, struct.pack(f'<{len(args)-4}I', *args[4:]))
        self.cpu.emu_start(self.symbols['CUtilGame::' + name], stop, count=1500000)
        assert self.cpu.reg_read(UC_ARM_REG_PC) == stop, name
        return self.cpu.reg_read(UC_ARM_REG_R0)

    def rng(self):
        return b''.join(self.cpu.mem_read(self.symbols['gRNGState' + key], 24) for key in 'AB')

    def select(self, actor, opponent, mode, defending):
        args = self.unit(actor), self.unit(opponent), mode, defending
        count = self.call('collectAvailableCommands', *args, self.commands, 6)
        moves = [self.word(self.commands + 4 * i) for i in range(count)]
        before = self.rng()
        selected = self.call('chooseEliteCommand', *args, self.commands, count)
        assert self.rng() == before
        return moves, selected


def test_commands(match):
    assert match.call('isEliteOpponent', 1) and not match.call('isEliteOpponent', 0)
    assert match.select(7, 18, 0, False)[1] == 0
    for slot, rival, mode, defense in ((16, 8, 1, True), (22, 0, 1, False), (23, 2, 0, False), (20, 7, 0, True)):
        available, chosen = match.select(slot, rival, mode, defense)
        assert chosen in available, (slot, available, chosen)
    state = match.word(match.unit(18) + 0x88)
    moves, choice = match.select(18, 7, 0, True)
    assert len(moves) == 4 and choice == 383
    assert match.select(18, 5, 0, True)[1] == 122
    assert match.select(16, 8, 1, True)[1] in (411, 438)
    forced = next(cmd for cmd in moves if cmd != choice)
    match.cpu.mem_write(state + 0x32, struct.pack('<H', forced))
    assert match.select(18, 7, 0, True) == ([forced], forced)
    match.cpu.mem_write(state + 0x32, bytes(2))
    match.cpu.mem_write(state + 0x88, bytes([0x3f]))
    assert match.select(18, 7, 0, True) == ([], 0)
    print('Checked shots, saves, dribbles, tackles, forced and locked commands, user control and RNG')


def test_range(match):
    actor = match.unit(22)
    reach = match.call('getUnitPassRange', match.unit(7))
    assert reach == match.call('getUnitPassRange', actor)
    origin = match.symbols['gFieldEnvData'] + 0xd4
    x, y = match.word(origin), match.word(origin + 4)
    goal = match.word(match.symbols['@unnamed@EliteMatchAI_cpp@::plan'] + 0x4c + 0x218)
    near = y + (goal << 12) - reach * 9 // 10
    assert match.call('isUnitInLongShootRange', actor, x, near)
    assert not match.call('isUnitInLongShootRange', actor, x, near - reach // 4)
    match.call('beginCpuMatch', 0)
    assert match.call('getUnitPassRange', actor) < reach
    assert not match.call('isUnitInLongShootRange', actor, x, near)
    print('Checked attacking reach and the original range outside CPU match play')


if __name__ == '__main__':
    with TemporaryDirectory() as folder:
        rom = Path(folder) / 'league.nds'
        opening_fixture(rom)
        replay = ArsenalReplay(rom, 99, ROOT / 'build/main.nef.xMAP', False, 677)
        play_opening_match(replay, shoot=False)
        replay.run(540)
        assert replay.memory
        match = Match(replay.memory, replay.link_map)
        test_commands(match)
        test_range(match)
