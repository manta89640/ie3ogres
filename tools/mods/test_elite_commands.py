"""Run the linked ARM selectors in a copy of a live Arsenal match."""
import re
import struct
from tempfile import TemporaryDirectory

from unicorn import Uc, UC_ARCH_ARM, UC_MODE_ARM
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_SP

from test_elite_match import LeagueReplay, Path, ROOT, opening_fixture, play_opening_match


def check_startup_space(symbols):
    arena = int(re.search(r'#>([0-9A-F]+)\s+SDK_MAIN_ARENA_LO', symbols.read_text())[1], 16)
    # InitArena metadata and the two fixed allocations in izmain.cpp.
    spare = 0x023e0000 - arena - 0x40 - 0x2d000 - 0x244800
    assert spare >= 0, f'DS startup allocation exceeds main RAM by {-spare} bytes'
    print('DS startup headroom', spare, 'bytes')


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

    def invoke(self, name, *args):
        stop, stack = 0x0240fff0, 0x0240e000
        self.cpu.reg_write(UC_ARM_REG_LR, stop)
        self.cpu.reg_write(UC_ARM_REG_SP, stack)
        for i, value in enumerate(args[:4]):
            self.cpu.reg_write(UC_ARM_REG_R0 + i, value)
        if len(args) > 4:
            self.cpu.mem_write(stack, struct.pack(f'<{len(args)-4}I', *args[4:]))
        self.cpu.emu_start(self.symbols[name], stop, count=1500000)
        assert self.cpu.reg_read(UC_ARM_REG_PC) == stop, name
        return self.cpu.reg_read(UC_ARM_REG_R0)

    def call(self, name, *args):
        return self.invoke('CUtilGame::' + name, self.game, *args)

    def rng(self):
        return b''.join(self.cpu.mem_read(self.symbols['gRNGState' + key], 24) for key in 'AB')

    def select(self, actor, opponent, mode, defending, launched=False):
        args = self.unit(actor), self.unit(opponent), mode, defending
        count = self.call('collectAvailableCommands', *args, self.commands, 6)
        moves = [self.word(self.commands + 4 * i) for i in range(count)]
        before = self.rng()
        selected = self.call('chooseEliteCommand', *args, self.commands, count, launched)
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


def test_keeper(match):
    ball = match.symbols['gBall']
    shooter, keeper = match.unit(8), match.unit(16)
    side = match.invoke('GetOpponentPitchSide', shooter)
    posts = match.invoke('GetTeamGoalBounds', side)
    center = (match.word(posts) + match.word(posts + 8)) // 2
    goal = match.call('getGoalLineY', side, 0)
    reach = match.call('getUnitPassRange', shooter) >> 12
    assert reach == 128

    def place(depth, offset=0):
        x, y = center + (offset << 12), goal + (depth << 12)
        match.cpu.mem_write(ball, struct.pack('<II', x, y))
        return match.call('calcApproxCoordDist', x, y, center, goal) >> 12

    for command in (20, 153, 217):
        move = match.invoke('CLogicThink::getCommandInfo', match.symbols['gLogicThink'], command)
        for depth in (2, 24, 36, 62, 90, 128, 129, 138, 160, 214, 256, 263, 335):
            for offset in (0, 88):
                gap = place(depth, offset)
                match.call('applyShootCommandBonus', shooter, move)
                estimate = match.invoke('EliteTactics::shotRangeBonus', gap, reach, command == 153)
                assert estimate == match.call('getShootChainBonus'), (command, gap, estimate)

    match.call('setShootChainBonus', 0)
    match.cpu.mem_write(ball + 0x48, struct.pack('<II', 8, 8))
    shot = match.call('allocShootRecord')
    match.cpu.mem_write(shot + 12, bytes([8, 16]))

    def save(launched=False):
        result = match.commands + 64
        before = match.rng(), match.call('getShootChainBonus'), match.invoke('Unit::getCurrentTp', keeper)
        assert match.call('chooseEliteShotCommand', 1, result, launched)
        assert before == (match.rng(), match.call('getShootChainBonus'), match.invoke('Unit::getCurrentTp', keeper))
        return match.word(result)

    for depth, expected in ((40, 438), (130, 411), (265, 164)):
        place(depth)
        for command in (0, 20, 217):
            match.cpu.mem_write(shot + 8, struct.pack('<H', command))
            assert save() == expected
    assert match.select(16, 7, 1, True)[1] == 30
    runner = match.word(match.unit(9) + 0x84)
    match.cpu.mem_write(runner, struct.pack('<II', center, goal + (48 << 12)))
    assert save() == 411
    match.cpu.mem_write(runner, struct.pack('<II', center, goal + (170 << 12)))
    state = match.word(keeper + 0x88)
    match.cpu.mem_write(state + 0x32, struct.pack('<H', 438))
    assert save() == 438
    match.cpu.mem_write(state + 0x32, bytes(2))
    match.cpu.mem_write(state + 0x88, bytes([0x3f]))
    assert save() == 30
    match.cpu.mem_write(state + 0x88, bytes(1))

    match.cpu.mem_write(ball + 0x48, struct.pack('<i', -1))
    match.cpu.mem_write(shot + 8, struct.pack('<H', 20))
    assert save(True) == 30
    match.cpu.mem_write(shot + 8, struct.pack('<H', 217))
    assert save(True) == 438
    match.call('setShootChainBonus', -40)
    assert save(True) == 164
    step = match.call('resetMatchSlot')
    match.cpu.mem_write(step + 32, struct.pack('<bxhbxhbB', 8, 217, 10, 494, 16, 5 << 4))
    match.call('resetMatchSlot')
    assert save(True) == 411
    print('Checked distance, rebound danger, TP, keeper locks, pre-kick choices and launched chain shots')


def test_adaptation(match):
    prefix = '@unnamed@EliteMatchAI_cpp@::'
    plan = match.symbols[prefix + 'plan']
    patterns = plan + 0x4c + 0x378
    clock = match.symbols['gGameData'] + 4
    origin = match.symbols['gFieldEnvData'] + 0xd4

    def receive(slot, x, y, elapsed=120):
        actor = match.unit(slot)
        spot = struct.pack('<II', match.word(origin) + (x << 12), match.word(origin + 4) + (y << 12))
        match.cpu.mem_write(match.word(actor + 0x84), spot)
        match.cpu.mem_write(clock, struct.pack('<I', match.word(clock) + elapsed))
        match.cpu.mem_write(match.symbols['gBall'] + 0x48, struct.pack('<I', slot))
        assert match.invoke(prefix + 'TeamPlan::prepare', plan, match.game, actor, 1)
        return struct.unpack('<ii', match.cpu.mem_read(patterns, 8))

    def duel(result):
        record = match.call('allocEncountRecord')
        match.cpu.mem_write(record, struct.pack('<hhbxxb', 3, 10, 6, 17))
        match.cpu.mem_write(record + 18, bytes([128, 0, 0, result]))

    assert receive(6, 90, 10) == (2, 0)
    assert receive(6, 90, 10) == (2, 0)
    assert receive(7, 116, -20) == (4, 1)
    assert receive(9, 80, -5) == (6, 2)
    assert receive(6, 0, 16) == (5, 3)
    form = patterns + 12 + 4 * 6
    for result, expected in ((1, 2), (3, 4), (2, 1)):
        duel(result)
        for _ in range(2):
            receive(6, 0, 16)
            assert match.word(form) == expected
    assert receive(6, 0, 16, 1300)[1] == 0
    identity = match.unit(6) + 0x4e
    original = bytes(match.cpu.mem_read(identity, 2))
    match.cpu.mem_write(identity, bytes(match.cpu.mem_read(match.unit(3) + 0x4e, 2)))
    receive(6, 0, 16)
    assert match.word(form) == 0
    match.cpu.mem_write(identity, original)
    match.cpu.mem_write(match.symbols['gGameData'] + 0x8f, bytes([3]))
    assert receive(6, 0, 16) == (0, 0)
    assert receive(7, -99, 12) == (-2, 1)
    match.call('beginCpuMatch', 99)
    assert receive(6, 0, 16) == (0, 0) and match.word(form) == 0
    print('Checked flank attacks, passing, duels, substitutions, halftime and match reset')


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
    symbols = ROOT / 'build/main.nef.xMAP'
    check_startup_space(symbols)
    with TemporaryDirectory() as folder:
        rom = Path(folder) / 'league.nds'
        opening_fixture(rom)
        replay = ArsenalReplay(rom, 99, symbols, False, 677)
        play_opening_match(replay, shoot=False)
        replay.run(540)
        assert replay.memory
        test_keeper(Match(replay.memory, replay.link_map))
        match = Match(replay.memory, replay.link_map)
        test_commands(match)
        test_adaptation(match)
        test_range(match)
