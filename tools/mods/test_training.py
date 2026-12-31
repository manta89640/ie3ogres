"""Run the linked ARM training routines after make mod (pip install unicorn pyelftools)."""
import struct

from elftools.elf.elffile import ELFFile
from unicorn import Uc, UC_ARCH_ARM, UC_HOOK_CODE, UC_MODE_ARM
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_SP

from great_valley import BARUTEMI, ROOT, SALEM, STATS, UNITS, GameData
from test_save import stat_at

BUILD = ROOT / 'build'
LOGIC = BUILD / 'files/data_iz/logic'
UNIT, SAVE, CACHE, CURVES = 0x02200000, 0x02200100, 0x02201000, 0x02203000
ITEMS, ITEM_INDEX, DETAILS = 0x02210000, 0x02220000, 0x02230000
KICK, BODY, GUARD, CONTROL, SPEED, GUTS, STAMINA = range(30, 37)
GP, TP = 20, 22
MANAGER, UTILITY, SCREEN, DUNGEON, REWARDS = 0x02204000, 0x02205000, 0x02206000, 0x02207000, 0x02208000
LIMIT = '_ZN10CUtilLogic13trainingLimitEP4Uniti'
TRAIN = '_ZN10CUtilLogic9trainUnitEP4Unitii'
COURSE = '_ZN10CUtilLogic14canTrainCourseEP4Uniti'
TRANSFER = '_ZN11CLogicThink25acceptTransferredTrainingEP4Unit'
REFRESH = '_ZN11CLogicThink16refreshUnitStatsEP4UnitiPiiP13SUnitStatData'
DRAW_CALLS = ('_ZN12C3DPlaneCtrl6setPosEiiss', '_ZN12C3DPlaneCtrl7setFlagEiitb', '_ZN11AudioPlayer10playEffectEi')
READ_FILE = '_ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih'


class Training:
    def __init__(self):
        self.cpu = Uc(UC_ARCH_ARM, UC_MODE_ARM)
        self.cpu.mem_map(0x02000000, 0x400000)
        with (BUILD / 'main.nef').open('rb') as file:
            elf = ELFFile(file)
            names = {TRAIN, LIMIT, COURSE, TRANSFER, REFRESH, 'gLogicThink', 'gTrainingNotebookFlags', 'gActiveUnitMan',
                     'gRpgWorld', 'gDungeonManager', 'gUtilLogic', 'gAllocator', *DRAW_CALLS, READ_FILE,
                     'ApplyTrainingCourse', 'ApplyIndividualTraining', 'CheckIndividualTrainingLimit'}
            self.symbols = {s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                            if s['st_value'] and s.name in names}
            self.starts = {section: min(s['sh_addr'] for s in elf.iter_sections() if s.name == section)
                           for section in ('main', 'overlay16', 'overlay131', 'overlay45', 'overlay64', 'overlay65')}
        for section in ('main', 'overlay16', 'overlay131'):
            self.map_section(section)
        self.logic = self.symbols['gLogicThink']
        self.write(self.symbols['gActiveUnitMan'], 'I', MANAGER)
        self.write(self.symbols['gUtilLogic'], 'I', UTILITY)
        self.write(MANAGER + 8, 'I', MANAGER + 64)
        self.write(MANAGER + 64, 'I', UNIT)
        self.write(MANAGER + 24, 'H', 1)
        self.write(UNIT + 0x8e, 'H', 1)
        for offset, address, name in ((0x7e8, CURVES, 'status_up'), (0x7d8, ITEMS, 'item'),
                                      (0x7dc, DETAILS, 'i_detail')):
            self.write(self.logic + offset, 'I', address)
            self.cpu.mem_write(address, (LOGIC / (name + '.dat')).read_bytes())
        self.write(self.logic + 0x7fc, 'I', ITEM_INDEX)
        self.write(ITEM_INDEX + 152 * 2, 'H', 152)
        self.write(self.logic + 0x7f4, 'I', CACHE)
        self.stats = (LOGIC / 'unitstat.dat').read_bytes()
        self.rows = {number: i for i, (number,) in enumerate(struct.iter_unpack('<H', (LOGIC / 'unitno.dat').read_bytes()))}
        game = GameData()
        self.players = {p['unitNo']: p for p in game.load_players() if p['unitNo']}
        self.curves = game.doc('status_up.json')['entries']

    def map_section(self, section):
        self.cpu.mem_write(self.starts[section], (BUILD / (section + '.sbin')).read_bytes())

    def write(self, address, fmt, *values):
        self.cpu.mem_write(address, struct.pack('<' + fmt, *values))

    def call(self, name, *args):
        stack, stop = 0x023ff000, 0x023ffff0
        self.cpu.reg_write(UC_ARM_REG_SP, stack)
        self.cpu.reg_write(UC_ARM_REG_LR, stop)
        for i, value in enumerate(args[:4]):
            self.cpu.reg_write(UC_ARM_REG_R0 + i, value & 0xffffffff)
        self.write(stack, 'I' * len(args[4:]), *args[4:])
        self.cpu.emu_start(self.symbols[name], stop, count=200000)
        assert self.cpu.reg_read(UC_ARM_REG_PC) == stop, name
        return self.cpu.reg_read(UC_ARM_REG_R0)

    def load(self, number, notebook=False, level=99):
        self.player = self.players[number]
        offset = self.rows[number] * 72
        self.write(CACHE, 'H', number)
        self.cpu.mem_write(CACHE + 8, self.stats[offset:offset+72])
        self.write(UNIT + 0x4e, 'H', number)
        self.write(UNIT + 0x68, 'I', SAVE)
        self.cpu.mem_write(SAVE, bytes(108))
        self.write(SAVE + 4, 'H', number)
        self.write(self.symbols['gTrainingNotebookFlags'], 'H', 1 << self.player['limitBreakBit'] if notebook else 0)
        self.refresh(level)

    def refresh(self, level):
        self.write(SAVE + 0x4a, 'B', level)
        assert self.call(REFRESH, self.logic, UNIT, 1, 0, 2, 0) == 1

    def natural(self, level):
        return [stat_at(self.player, key, level, self.curves) for key in STATS]

    def values(self, equipped=False):
        stats = self.cpu.mem_read(UNIT + (0x74 if equipped else 0x7b), 7)
        return [stats[i] for i in (0, 1, 3, 2, 4, 6, 5)]

    def limit(self, param):
        return self.call(LIMIT, UTILITY, UNIT, param)

    def train(self, param, points):
        return self.call(TRAIN, UTILITY, UNIT, param, points)

    def course(self, course):
        return self.call(COURSE, UTILITY, UNIT, course)


def check_budgets(game):
    for number, player in game.players.items():
        for notebook in (False, True):
            game.load(number, notebook, 1)
            natural = game.natural(99)
            cap = player['statTotalCap']
            budget = max(0, cap + 20 * notebook - sum(natural)) if cap else 350
            for param in range(KICK, STAMINA + 1):
                assert game.train(param, 60) == min(50, budget), number
                budget -= min(50, budget)
                if not budget:
                    break
            assert game.limit(KICK) == game.limit(STAMINA) == 0
            game.refresh(99)
            actual = game.values()
            assert all(base <= final <= base + 50 for base, final in zip(natural, actual)), number
            if cap:
                assert sum(actual) == max(sum(natural), cap + 20 * notebook), number

    for number in (*UNITS, 3):
        freedom = 35 if number == 3 else 0 if number in (SALEM, BARUTEMI) else 20
        for notebook in (False, True):
            game.load(number, notebook)
            budget = freedom + (20 if notebook else 0)
            assert game.train(KICK, 100) == min(50, budget)
            assert game.train(KICK, 1) == 0
            assert game.train(BODY, 100) == max(0, budget - 50)
            assert sum(game.values()) == sum(game.natural(99)) + budget
            assert not any(game.course(i) for i in range(5))
            assert game.course(5)


def check_no_transfers(game):
    for group in ((KICK, CONTROL), (BODY, GUARD, GUTS), (SPEED, STAMINA)):
        for param in group:
            game.load(3)
            assert game.train(param, 34) == 34
            assert game.train(param, 5) == 1
            expected = game.natural(99)
            expected[param-KICK] += 35
            assert game.values() == expected
            saved = game.cpu.mem_read(SAVE, 108)
            for other in range(KICK, STAMINA + 1):
                assert game.train(other, 3) == game.train(other, -3) == 0
                assert game.values() == expected and game.cpu.mem_read(SAVE, 108) == saved

    game.load(3, True, 1)
    assert game.train(KICK, 50) == 50 and game.train(KICK, 1) == 0
    assert game.course(0) and game.train(BODY, 10) == 5
    for level in range(1, 100):
        game.refresh(level)
        expected = game.natural(level)
        expected[0] += 50
        expected[1] += 5
        assert game.values() == expected and game.train(GUARD, 1) == 0


def check_independent_stats(game):
    game.load(SALEM, False, 1)
    game.write(game.symbols['gTrainingNotebookFlags'], 'H', 1 << game.players[BARUTEMI]['limitBreakBit'])
    assert game.train(KICK, 1) == 0
    game.write(game.symbols['gTrainingNotebookFlags'], 'H', 0xffff)
    game.write(SAVE + 0x10, 'H', 152)  # Teikoku spikes, +6 Kick
    game.refresh(1)
    assert game.values(True)[0] == game.values()[0] + 6
    assert game.train(CONTROL, 25) == 20
    for param in (GP, TP):
        assert game.train(param, 25) == 20 and game.train(param, 1) == 0
    assert not game.course(5)
    game.refresh(99)
    assert struct.unpack('<HH', game.cpu.mem_read(UNIT + 0x6c, 4)) == (game.player['gpLv99']+20, game.player['tpLv99']+20)
    assert sum(game.values()) == 475 and sum(game.values(True)) == 481
    assert game.limit(KICK) == 0

    game.load(3)
    game.write(SAVE + 0x4f, '7b', 35, 0, 0, -15, 0, 0, 0)
    game.refresh(99)
    assert game.train(SPEED, 1) == 0

    game.load(BARUTEMI)
    legacy = (45, 0, 0, -25, 0, 0, 0)
    game.write(SAVE + 0x4f, '7b', *legacy)
    game.refresh(99)
    assert game.train(BODY, 1) == 0
    assert game.values() == [a+b for a, b in zip(game.natural(99), legacy)]
    assert struct.unpack('7b', game.cpu.mem_read(SAVE + 0x4f, 7)) == legacy


def check_transfers(game):
    for number, notebook, kept in ((SALEM, False, 0), (SALEM, True, 20), (3, False, 35), (3, True, 55)):
        game.load(number, notebook, 1)
        game.write(SAVE + 0x4f, '7b', 0, 0, 0, 0, 0, 25, 30)
        game.call(TRANSFER, game.logic, UNIT)
        game.refresh(99)
        natural = game.natural(99)
        assert game.values()[:5] == natural[:5]
        assert game.values()[5] >= natural[5] and game.values()[6] >= natural[6]
        assert sum(game.values()) == sum(natural) + kept
        assert game.train(KICK, 1) == 0


def check_interfaces(game):
    def skip_render(cpu, address, size, user):
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    game.load(3, level=1)
    assert game.train(GUARD, 34) == 34
    game.map_section('overlay45')
    game.write(game.symbols['gDungeonManager'], 'I', DUNGEON)
    game.write(DUNGEON, 'I', REWARDS)
    game.write(REWARDS + 7, 'bb', 3, 3)
    game.write(SCREEN + 0x20, 'I', 0)
    game.write(SCREEN + 0x2c, 'H', 3)
    game.write(SCREEN + 0x4c, 'I', 1)
    game.call('ApplyTrainingCourse', SCREEN)
    assert game.cpu.mem_read(SCREEN + 0xd0, 4) == struct.pack('<I', 1)
    assert game.cpu.mem_read(SCREEN + 0x110, 4) == bytes(4)
    assert game.limit(BODY) == 0

    game.map_section('overlay65')
    for name in DRAW_CALLS:
        address = game.symbols[name]
        game.cpu.hook_add(UC_HOOK_CODE, skip_render, begin=address, end=address)
    game.write(game.symbols['gRpgWorld'] + 0x5ba4, 'I', 1)
    game.write(SCREEN + 0xb0, 'H', SALEM)
    for notebook, dialog in ((False, 2), (True, 1)):
        game.load(SALEM, notebook, 1)
        for frame in (0, 11):
            game.write(SCREEN + 0x3d4, 'I', frame)
            game.call('CheckIndividualTrainingLimit', SCREEN)
        assert game.cpu.mem_read(SCREEN + 0x10, 4) == struct.pack('<I', dialog)
        assert game.values() == game.natural(1)

    game.map_section('overlay64')
    game.write(game.logic + 0x87c, 'H', SALEM)
    game.write(game.symbols['gAllocator'], 'I', UTILITY)
    game.cpu.mem_write(REWARDS, (LOGIC / 'TokkunData.dat').read_bytes())

    def read_rewards(cpu, address, size, user):
        game.write(SCREEN + 0x60, 'I', REWARDS)
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    address = game.symbols[READ_FILE]
    game.cpu.hook_add(UC_HOOK_CODE, read_rewards, begin=address, end=address)
    assert game.train(BODY, 19) == 19
    game.call('ApplyIndividualTraining', SCREEN)
    assert game.values()[0] == game.natural(1)[0] + 1
    assert game.cpu.mem_read(SAVE + 0x5d, 1) == bytes([1])
    saved = game.cpu.mem_read(SAVE, 108)
    game.call('ApplyIndividualTraining', SCREEN)
    assert game.cpu.mem_read(SAVE, 108) == saved


if __name__ == '__main__':
    game = Training()
    check_budgets(game)
    check_no_transfers(game)
    check_independent_stats(game)
    check_transfers(game)
    check_interfaces(game)
    print(f'ARM training passed for {len(game.players)} players, both notebook states, gear, transfers and training screens')
