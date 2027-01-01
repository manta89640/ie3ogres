"""Check the scouting assumptions against the original tables and linked mod routines."""
import hashlib

from elftools.elf.elffile import ELFFile
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_R3

from scouting import FOCUS, ROOT, ROLES, STOCK, GameData, Study, base_power, combination_stats, final_power, stock_game, table
from test_training import BUILD, LOGIC, MANAGER, SAVE, UNIT, Training
from test_zeal_rocket import player

POWER = '_ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i'
SHOOT = '_ZN9CUtilGame17shootCommandPowerEP4UnitS1_PK12SCommandInfoiiiS1_'
RESOLVE = '_ZN11CLogicThink22resolveCommandPartnersEP4UnitiPt'
FIND = '_Z18FindActiveUnitByNoti'
COST = '_ZN12SCommandInfo19calcEffectiveTpCostEP4Unit'
GROWTH_BONUS = '_ZN11CLogicThink21getCommandGrowthBonusEPK12SCommandInfoh'
COMMANDS, GAME, STATE = 0x02250000, 0x02260000, 0x02270000


def tables():
    hashes = (ROOT/'ogre.jp/filesys.sha1').read_text()
    for game, original in [(stock_game(STOCK), True), (GameData(), False)]:
        for name in ('unitbase', 'unitstat', 'command', 'unitcalc', 'calcbase', 'lvup_command'):
            doc = game.doc(name+'.json')
            packed = table.encode_entries(doc['schema'], doc['entries'])
            if original:
                assert f'{hashlib.sha1(packed).hexdigest()} *files/data_iz/logic/{name}.dat' in hashes
            else:
                assert packed == (LOGIC/(name+'.dat')).read_bytes()


def match():
    game = Training()
    cpu = game.cpu
    skip = {'_ZN11CLogicThink20isWirelessBattleHostEv', '_ZN11CLogicThink22isWirelessBattleClientEv',
            '_ZN11CLogicThink19getTeamRosterUnitNoEii', RESOLVE, FIND, '_Z19IsWirelessMatchModev',
            '_ZN9CUtilGame17isTeamFeverActiveEi', '_ZN9CUtilGame23calcEncountSupportBonusEP4UnitPKs',
            '_ZN11CLogicThink17updateUnitStaminaEP4Unit', '_Z14GetUnitTeamIdxP4Unit'}
    with (BUILD/'main.nef').open('rb') as file:
        elf = ELFFile(file)
        for section in ('overlay126', 'overlay132'):
            game.starts[section] = min(s['sh_addr'] for s in elf.iter_sections() if s.name == section)
            game.map_section(section)
        game.symbols.update({s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                             if s.name in skip | {POWER, SHOOT, COST, GROWTH_BONUS, 'gGameData'} and s['st_value']})
    for offset, address, file in [(0x7d4, COMMANDS, 'command'), (0x7e0, COMMANDS+0x5000, 'unitcalc'),
                                  (0x7e4, COMMANDS+0x6000, 'calcbase'), (0x83c, COMMANDS+0x7000, 'lvup_command')]:
        game.write(game.logic+offset, 'I', address)
        cpu.mem_write(address, (LOGIC/(file+'.dat')).read_bytes())
    game.write(game.logic+0x838, 'I', (LOGIC/'lvup_command.dat').stat().st_size // 41)
    for uses, bonus in ((0, 0), (15, 2), (35, 6), (55, 10), (79, 10), (80, 19), (255, 19)):
        assert game.call(GROWTH_BONUS, game.logic, COMMANDS + 36*487, uses) == bonus
    assert game.call(GROWTH_BONUS, game.logic, COMMANDS + 36*496, 80) == 14
    game.write(game.symbols['gGameData']+0x98, 'H', 0)
    game.write(UNIT+0x68, 'I', SAVE)
    game.write(UNIT+0x88, 'I', STATE)

    helpers = {number: player(game, index, 0, 8+index, number, [84] if number == 460 else [])
               for index, number in enumerate((1, 2, 460))}
    resolved = (1, 2)

    def neutral(cpu, address, size, context):
        value = 0
        if address == game.symbols['_ZN11CLogicThink17updateUnitStaminaEP4Unit']:
            value = STATE
        elif address == game.symbols[RESOLVE]:
            if resolved:
                game.write(cpu.reg_read(UC_ARM_REG_R3), 'HH', *resolved)
                value = 1
        elif address == game.symbols[FIND]:
            value = helpers.get(cpu.reg_read(UC_ARM_REG_R0), 0)
        cpu.reg_write(UC_ARM_REG_R0, value)
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    hooks = {}
    for name in skip:
        address = game.symbols[name]
        hooks[name] = cpu.hook_add(UC_HOOK_CODE, neutral, begin=address, end=address)
    study = Study(GameData())
    checks = 0
    for i in (*FOCUS, 2421, 3322, 3369, 2476, 1, 3, 3122):
        game.write(UNIT+0x4e, 'H', i)
        game.write(UNIT+0x62, 'B', study.players[i]['element'])
        for role, (kind, _) in ROLES.items():
            for build in ('Natural', 'Notebook', 'Books', 'Twice', 'Prize'):
                if role in ('Long', 'Chain', 'Counter') and build != 'Notebook':
                    continue
                result = study.best(i, role, build)
                if not result:
                    continue
                key, j, extra, _, stats = result
                skills = study.moves[i]+extra
                resolved = (460 if j == 487 else 1, 2)
                for unit in (UNIT, *helpers.values()):
                    set_stats(game, unit, stats)
                game.write(UNIT+0x90, 'I', sum(1 << (k-51) for k in set(skills) if 51 <= k <= 81))
                game.write(SAVE+52, '2h6H6B', 150, 150, *skills, *([0]*(6-len(skills))), *([200]*6))
                move = COMMANDS + 36*j
                cost = game.call(COST, move, UNIT)
                assert cost == -key[1], (i, j, cost, key)
                power = game.call(POWER, GAME, UNIT, move, kind, 0, 1, 0, 0)
                assert power == key[0], (i, j, build, power, key)
                checks += 1
    print(checks, 'neutral ARM power checks passed')
    leader = [121, 106, 74, 53, 62, 87, 49]
    first = [34, 71, 129, 106, 64, 32, 99]
    second = [78, 38, 61, 88, 46, 41, 68]
    for unit, stats in zip((UNIT, helpers[1], helpers[2]), (leader, first, second)):
        set_stats(game, unit, stats)
    game.write(UNIT+0x4e, 'H', 10)
    game.write(UNIT+0x62, 'B', 4)
    game.write(UNIT+0x90, 'I', 0)
    for kind, moves in [(9, (298, 247)), (10, (412, 416)), (25, (344, 115)),
                        (27, (390, 473)), (28, (390, 473)), (32, (140,))]:
        for j in moves:
            game.write(SAVE+56, '6H6B', j, *([0]*5), *([200]*6))
            for resolved in ((), (1, 2), (2, 1), (1, 0), (1, 1), (1, 99)):
                members = resolved[:study.commands[j]['partnerCount']]
                if len(set(members)) != len(members) or any(k not in helpers for k in members):
                    members = ()
                stats = combination_stats(leader, *[(first, second)[k-1] for k in members])
                base = base_power(study.weights[kind], stats, study.peak[j])
                affinity = 10 if study.commands[j]['element'] == 4 else 0
                expected = final_power(base, 10, 0, affinity, 100, False, False, len(members))
                power = game.call(POWER, GAME, UNIT, COMMANDS+36*j, kind, 0, 1, 0, 0)
                assert power == expected, (kind, j, resolved, expected, power)

    for name in (FIND, RESOLVE):
        cpu.hook_del(hooks[name])
    game.write(MANAGER + 24, 'H', 4)
    for side in (0, 1):
        actor = player(game, 0, side, 9, 3802, [487])
        partner = player(game, 1, side, 8, 460, [483, 84])
        other = player(game, 2, side, 7, 3948, [468, 84, 83])
        finish = player(game, 3, side, 6, 686, [278, 83])
        game.write(actor+0x62, 'B', 1)
        game.write(actor+0x100+28, 'HH', 3948, 460)
        game.write(actor+0x100+68, 'B', 80)
        for unit, stats in ((actor, leader), (partner, first), (other, second), (finish, [40]*7)):
            game.write(unit+0x100+52, 'h', 150)
            set_stats(game, unit, stats)
        game.write(finish+0x62, 'B', 3)
        for shooter in (actor, finish):
            chained = shooter == finish
            strength = study.commands[487]['power'] if chained else study.peak[487]
            stats = combination_stats(leader, first, second)
            base = base_power(study.weights[9], stats, strength)
            expected = final_power(base, 10, 0, 10 if chained else 0, 100, chained, True, 2)
            power = game.call(SHOOT, GAME, shooter, actor, COMMANDS+36*487, 9, 0, 1, 0)
            assert power == expected, (side, chained, power, expected)
        actor = player(game, 0, side, 9, 10, [247, 452, 311])
        partner = player(game, 1, side, 8, 3769, [])
        other = player(game, 2, side, 7, 3844, [])
        game.write(actor+0x62, 'B', 3)
        game.write(partner+0x62, 'B', 1)
        game.write(actor+0x100+28, '6H', 3769, 3844, 0, 0, 3769, 0)
        game.write(actor+0x100+68, '3B', 200, 200, 200)
        set_stats(game, actor, [120]+[60]*6)
        for kick, big_bang, crossfire in ((60, 273, 264), (100, 288, 276), (120, 296, 280)):
            for helper in (partner, other):
                set_stats(game, helper, [kick]+[60]*6)
            for j, expected in ((247, big_bang), (452, 272), (311, crossfire)):
                power = game.call(POWER, GAME, actor, COMMANDS+36*j, 9, 0, 1, 0, 0)
                assert power == expected, (side, j, kick, power, expected)
    print('Combination stats, incomplete groups, saved partners and chain finishers passed')


def set_stats(game, unit, stats):
    game.write(unit+0x74, '7B', *(stats[k] for k in (0, 1, 3, 2, 4, 6, 5)))


if __name__ == '__main__':
    tables()
    match()
