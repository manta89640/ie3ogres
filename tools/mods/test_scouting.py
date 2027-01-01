"""Check the scouting assumptions against the original tables and linked mod routines."""
import hashlib

from elftools.elf.elffile import ELFFile
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_R3

from scouting import FOCUS, ROOT, ROLES, STOCK, GameData, Study, stock_game, table
from test_training import BUILD, LOGIC, SAVE, UNIT, Training

POWER = '_ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i'
RESOLVE = '_ZN11CLogicThink22resolveCommandPartnersEP4UnitiPt'
FIND = '_Z18FindActiveUnitByNoti'
COST = '_ZN12SCommandInfo19calcEffectiveTpCostEP4Unit'
GROWTH_BONUS = '_Z20GetWeatherPowerBonusii'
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
            '_ZN9CUtilGame17isTeamFeverActiveEi', '_ZN9CUtilGame23calcEncountSupportBonusEP4Uniti',
            '_ZN11CLogicThink17updateUnitStaminaEP4Unit', '_Z14GetUnitTeamIdxP4Unit'}
    with (BUILD/'main.nef').open('rb') as file:
        elf = ELFFile(file)
        for section in ('overlay126', 'overlay132'):
            game.starts[section] = min(s['sh_addr'] for s in elf.iter_sections() if s.name == section)
            game.map_section(section)
        game.symbols.update({s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                             if s.name in skip | {POWER, COST, GROWTH_BONUS, 'gGameData'} and s['st_value']})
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

    trick = STATE + 0x200
    game.write(trick+0x68, 'I', trick+0x100)
    game.write(trick+0x100+56, 'H', 84)

    def neutral(cpu, address, size, context):
        value = 0
        if address == game.symbols['_ZN11CLogicThink17updateUnitStaminaEP4Unit']:
            value = STATE
        elif address == game.symbols[RESOLVE]:
            game.write(cpu.reg_read(UC_ARM_REG_R3), 'HH', 460 if j == 487 else 1, 2)
            value = 1
        elif address == game.symbols[FIND] and cpu.reg_read(UC_ARM_REG_R0) == 460:
            value = trick
        cpu.reg_write(UC_ARM_REG_R0, value)
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    for name in skip:
        address = game.symbols[name]
        cpu.hook_add(UC_HOOK_CODE, neutral, begin=address, end=address)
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
                game.write(UNIT+0x74, '7B', *(stats[k] for k in (0, 1, 3, 2, 4, 6, 5)))
                game.write(UNIT+0x90, 'I', sum(1 << (k-51) for k in set(skills) if 51 <= k <= 81))
                game.write(SAVE+52, '2h6H6B', 150, 150, *skills, *([0]*(6-len(skills))), *([200]*6))
                move = COMMANDS + 36*j
                cost = game.call(COST, move, UNIT)
                assert cost == -key[1], (i, j, cost, key)
                power = game.call(POWER, GAME, UNIT, move, kind, 0, 1, 0, 0)
                assert power == key[0], (i, j, build, power, key)
                checks += 1
    print(checks, 'neutral ARM power checks passed')


if __name__ == '__main__':
    tables()
    match()
