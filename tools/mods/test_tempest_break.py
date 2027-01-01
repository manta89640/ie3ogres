"""Verify both Tempest shots and their partner rules in the linked ARM build."""
import struct
from itertools import product

from elftools.elf.elffile import ELFFile
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_R3

from test_zeal_rocket import BUILD, LOGIC, GAME, COMMANDS, CAN_USE, RESULT, player, prepare

CONDITION = '_ZN11CLogicThink22canUnitUseChainCommandEP4UnitP12SCommandInfoi'
PARTNERS = '_ZN11CLogicThink19resolveSlotPartnersEP4UnitiPti'
CHECK = '_ZN11CLogicThink19checkCommandPartnerEP4UnitiS1_ii'
NEARBY = '_ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit'
POSITION = '_ZN9CUtilGame20getUnitFieldPosByIdxEii'
TEMPEST, INFERNO = 496, 487
WIND, WOOD, FIRE, EARTH = 1, 2, 3, 4
CONDITIONS = COMMANDS + 0x5000


def setup():
    game = prepare()
    game.write(game.logic + 0x808, 'I', CONDITIONS)
    game.cpu.mem_write(CONDITIONS, (LOGIC / 'cmd_cond.dat').read_bytes())
    with (BUILD / 'main.nef').open('rb') as file:
        table = ELFFile(file).get_section_by_name('.symtab')
        for symbol in (CONDITION, PARTNERS, CHECK, NEARBY, POSITION):
            game.symbols[symbol] = next(s['st_value'] for s in table.get_symbol_by_name(symbol) if s['st_value'])

    nearby = []

    def field_search(cpu, address, size, context):
        result = GAME
        if address == game.symbols[NEARBY]:
            result = len(nearby)
            if result:
                game.write(cpu.reg_read(UC_ARM_REG_R3), 'i' * result, *nearby)
        cpu.reg_write(UC_ARM_REG_R0, result)
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    for name in (POSITION, NEARBY):
        address = game.symbols[name]
        game.cpu.hook_add(UC_HOOK_CODE, field_search, begin=address, end=address)
    return game, nearby


def check_trios(game, nearby, team, command):
    slot = 5
    actor = player(game, 0, team, 9, 460, [0] * slot + [command])
    first = player(game, 1, team, 8, 686, [])
    second = player(game, 2, team, 7, 3749, [])
    other = player(game, 3, 1 - team, 6, 3909, [])
    saved = actor + 0x100 + 28 + slot * 4
    move = COMMANDS + 36 * command
    valid = 0
    for shooter, left, right in product((WIND, WOOD, FIRE, EARTH), repeat=3):
        for unit, element in ((actor, shooter), (first, left), (second, right)):
            game.write(unit + 0x62, 'B', element)
        assert game.call(CONDITION, game.logic, actor, move, 1) == (shooter != WIND)
        expected = {shooter, left, right} == {FIRE, WOOD, EARTH}
        valid += expected
        game.write(saved, 'HH', 686, 3749)
        assert game.call(PARTNERS, game.logic, actor, slot, RESULT, 0) == expected
        assert game.call(CAN_USE, GAME, actor, 0, command, 1, 0, 0, RESULT, 0) == expected
        game.write(saved, 'HH', 0, 0)
        nearby[:] = [2, 1]
        assert game.call(PARTNERS, game.logic, actor, slot, RESULT, 1) == expected
        nearby.clear()
        if expected:
            pair = struct.unpack('<HH', game.cpu.mem_read(RESULT, 4))
            assert set(pair) == {686 | team << 15, 3749 | team << 15}
            for role, number in enumerate(pair, 1):
                partner = first if number & 0xfff == 686 else second
                assert game.call(CHECK, game.logic, actor, command, partner, 1, role) == 0
        else:
            assert game.cpu.mem_read(RESULT, 4) == bytes(4)
    assert valid == 6

    game.write(actor + 0x62, 'B', FIRE)
    game.write(first + 0x62, 'B', WOOD)
    game.write(second + 0x62, 'B', EARTH)
    game.write(other + 0x62, 'B', EARTH)
    game.write(saved, 'HH', 686, 686)
    nearby[:] = [0, 3]
    assert not game.call(PARTNERS, game.logic, actor, slot, RESULT, 1)
    nearby.append(2)
    assert game.call(PARTNERS, game.logic, actor, slot, RESULT, 1)
    game.write(second + 0x8e, 'H', 1)
    assert not game.call(PARTNERS, game.logic, actor, slot, RESULT, 1)
    nearby.clear()

    actor = player(game, 0, team, 9, 3802, [INFERNO])
    player(game, 1, team, 8, 460, [483])
    player(game, 2, team, 7, 3948, [468])
    game.write(actor + 0x100 + 28, 'HH', 3948, 460)
    assert game.call(PARTNERS, game.logic, actor, 0, RESULT, 1)
    assert struct.unpack('<HH', game.cpu.mem_read(RESULT, 4)) == (460 | team << 15, 3948 | team << 15)
    player(game, 2, team, 7, 3948, [483])
    assert not game.call(PARTNERS, game.logic, actor, 0, RESULT, 1)


if __name__ == '__main__':
    game, nearby = setup()
    for team in (0, 1):
        for command in (TEMPEST, 510):
            check_trios(game, nearby, team, command)
    print('Tempest Break and Neo Tempest teaching, 64 trios per side, saved and nearby partners, and Inferno passed')
