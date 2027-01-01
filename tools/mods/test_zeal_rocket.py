"""Check the linked match command filters and the sixteen-player Zeal Rocket rule."""
import struct

from elftools.elf.elffile import ELFFile
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0

from kagami import COPIES, ROSTER
from test_training import BUILD, LOGIC, MANAGER, Training

AFFORD = '_ZN11CLogicThink20canUnitAffordCommandEP4UnitiPi'
SELECT = '_ZN11CLogicThink17selectBestUnitCmdEP4Unitiiii'
CAN_USE = '_ZN9CUtilGame17canUnitUseCommandEP4UnitS1_iiiiPii'
COLLECT = '_ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii'
LONG = '_ZN11CLogicThink18getShootCommandIdxEP4Unit'
ANTI = '_ZN9CUtilGame25getCurrentAntiShootRecordEv'
COMMANDS, GAME, RESULT, DUEL = 0x02250000, 0x02260000, 0x02270000, 0x02270100
ROCKET, SHADOW, BEYOND, PACIFIC = 449, 476, 492, 503


def prepare():
    game = Training()
    with (BUILD / 'main.nef').open('rb') as file:
        elf = ELFFile(file)
        for section in ('overlay126', 'overlay132'):
            game.starts[section] = min(s['sh_addr'] for s in elf.iter_sections() if s.name == section)
            game.map_section(section)
        names = {AFFORD, SELECT, CAN_USE, COLLECT, LONG, ANTI, 'gUtilGame'}
        game.symbols.update({s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                             if s.name in names and s['st_value']})
    game.write(game.logic + 0x7d4, 'I', COMMANDS)
    game.cpu.mem_write(COMMANDS, (LOGIC / 'command.dat').read_bytes())
    game.write(game.symbols['gUtilGame'], 'I', GAME)
    game.write(MANAGER + 24, 'H', 4)
    return game


def player(game, index, team, position, number, moves):
    unit = 0x02280000 + 0x400 * index
    save = unit + 0x100
    raw = number | (team << 15)
    game.write(MANAGER + 64 + 4 * index, 'I', unit)
    game.write(unit + 0x4e, 'H', raw)
    game.write(unit + 0x68, 'I', save)
    game.write(unit + 0x88, 'I', unit + 0x200)
    game.write(unit + 0x8e, 'H', 9 if 1 <= position <= 11 else 1)
    game.write(save + 54, 'h6H', 150, *moves, *([0] * (6 - len(moves))))
    game.write(save + 86, 'BB', team, position)
    if position:
        game.write(game.logic + 0x40c + 32 * team + 2 * (position - 1), 'H', raw)
    return unit


def check_squad(game):
    def check(expected):
        assert game.call(AFFORD, game.logic, actor, ROCKET, RESULT) == expected
        assert game.cpu.mem_read(RESULT, 4) == struct.pack('<I', 0 if expected else 8)
        assert game.call(LONG, game.logic, actor) == expected
        for fever in (0, 1):
            assert game.call(SELECT, game.logic, actor, 7, 0, 0x20, fever) == (ROCKET if expected else 0)
            for long_only in (0, 1):
                assert game.call(CAN_USE, GAME, actor, 0, ROCKET, 1, 0, fever, RESULT, long_only) == expected
        assert game.call(COLLECT, GAME, actor, 0, 1, 0, RESULT, 6) == expected
        if expected:
            assert game.cpu.mem_read(RESULT, 4) == struct.pack('<I', ROCKET)

    for team in (0, 1):
        game.cpu.mem_write(game.logic + 0x40c, bytes(64))
        actor = player(game, 0, team, 9, 460, [ROCKET])
        player(game, 1, 1-team, 5, 3909, [SHADOW, BEYOND])
        player(game, 2, team, 0, 3898, [SHADOW, BEYOND])
        player(game, 3, team, 16, 3909, [70, 61])
        check(False)
        for move in (SHADOW, BEYOND):
            for position in range(1, 17):
                if position == 9:
                    continue
                helper = player(game, 3, team, position, 3749, [0] * (position % 6) + [move])
                game.write(helper + 0x100 + 54, 'h', 0)
                check(True)
                game.write(game.logic + 0x40c + 32 * team + 2 * (position - 1), 'H', 0)
                check(False)
            player(game, 0, team, 9, 460, [ROCKET, move])
            assert game.call(CAN_USE, GAME, actor, 0, ROCKET, 1, 0, 0, 0, 0)
            player(game, 0, team, 9, 460, [move])
            assert game.call(CAN_USE, GAME, actor, 0, move, 1, 0, 0, 0, 0)
            player(game, 0, team, 9, 460, [ROCKET])

        player(game, 0, team, 9, 460, [ROCKET, PACIFIC, 504])
        assert game.call(SELECT, game.logic, actor, 7, 0, 0x20, 0) == PACIFIC
        assert game.call(COLLECT, GAME, actor, 0, 1, 0, RESULT, 6) == 2
        assert game.cpu.mem_read(RESULT, 8) == struct.pack('<II', PACIFIC, 504)
        player(game, 3, team, 12, 3898, [SHADOW])
        game.write(actor + 0x100 + 54, 'h', 54)
        assert not game.call(AFFORD, game.logic, actor, ROCKET, RESULT)
        assert game.cpu.mem_read(RESULT, 4) == struct.pack('<I', 4)
        game.write(actor + 0x100 + 54, 'h', 55)
        assert game.call(AFFORD, game.logic, actor, ROCKET, 0)


def check_kagami(game):
    level = (LOGIC / 'games.dat').read_bytes()[717 * 48 + 3]
    game.write(MANAGER + 24, 'H', len(ROSTER))
    units = {}
    for index, number in enumerate(ROSTER):
        row = game.players[number]
        moves = [row[f'learn{i}Command'] for i in range(4) if row[f'learn{i}Level'] <= level]
        units[number] = player(game, index, 1, index + 1, number, moves)
    joker, soleil = units[COPIES[3617]], units[COPIES[3682]]
    assert game.call(CAN_USE, GAME, joker, 0, SHADOW, 1, 0, 0, 0, 0)
    assert game.call(CAN_USE, GAME, soleil, 0, ROCKET, 1, 0, 0, 0, 1)
    assert game.call(LONG, game.logic, soleil)
    game.write(joker + 0x100 + 56, '6H', *([0] * 6))
    assert not game.call(LONG, game.logic, soleil)


def check_filters(game):
    def current_duel(cpu, address, size, context):
        cpu.reg_write(UC_ARM_REG_R0, DUEL)
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    address = game.symbols[ANTI]
    game.cpu.hook_add(UC_HOOK_CODE, current_duel, begin=address, end=address)
    unit = player(game, 0, 0, 9, 460, [465, 478, 479, 494, 508, 474])
    for category, expected in [(5, [465]), (6, [478, 479]), (7, [494, 508]), (8, [474])]:
        assert [game.call(SELECT, game.logic, unit, category, i, 0, 0)
                for i in range(len(expected)+1)] == expected + [0]
    for block, chain, expected in [(1, 0, [479, 494]), (0, 1, [508]), (1, 1, [])]:
        game.write(DUEL + 0x2e, 'BB', block, chain)
        assert [game.call(SELECT, game.logic, unit, 0, i, 0x40, 0)
                for i in range(len(expected)+1)] == expected + [0]
    assert not game.call(AFFORD, game.logic, unit, 512, RESULT)
    assert game.cpu.mem_read(RESULT, 4) == struct.pack('<I', 3)


if __name__ == '__main__':
    game = prepare()
    check_squad(game)
    check_filters(game)
    check_kagami(game)
    print('Zeal Rocket squad checks, long shots, both teams, other command filters and Kagami passed')
