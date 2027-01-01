"""Check the packed Senbatsu match and run its linked ARM opponent setup."""
import struct

from elftools.elf.elffile import ELFFile
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2

from great_valley import GameData, ieutil
from inazuma_senbatsu import KIT, NAME, ROSTER, TEAM, UNIFORM, WEAR
from shroud_academy import NODE
from test_ghost_valley import archive, BUILT
from test_great_valley_uniforms import indices, texture
from test_shroud_academy import check_kit
from test_training import BUILD, LOGIC, MANAGER, SAVE, UNIT, Training

MOVES = ((77, 83), (77, 83), (83, 392), (61, 77), (83, 188), (77, 83), (77, 83), (61, 83),
         (61, 83), (77, 83), (77, 83), (61, 83), (61, 83), (77, 83), (83, 121), (83, 475))


def test_match():
    board = list(NODE.iter_unpack((LOGIC/'PracticeGame10F.dat').read_bytes()))
    assert board[29][10] == board[25][9] == 26
    assert board[26][8:11] == (719, 29, 25)
    games = (LOGIC/'games.dat').read_bytes()
    assert struct.unpack_from('<HBBHH4xH', games, 719*48) == (TEAM, 1, 99, 101, 0, 494)
    assert [i for i in range(len(games)//48) if struct.unpack_from('<H', games, i*48)[0] == TEAM] == [719]
    for match in (20, 26, 91, 430, 719):
        assert struct.unpack_from('<H', games, match*48+18) == (37,)
    rewards = (LOGIC/'clbonus.dat').read_bytes()
    assert struct.unpack_from('<3H6B', rewards, 494*24+10) == (UNIFORM, 234, 271, 25, 25, 25, 0, 0, 0)
    items = (LOGIC/'item.dat').read_bytes()
    for code, move in ((234, 258), (271, 429), (UNIFORM, WEAR)):
        item = ieutil.decrypt_dat(items[code*44:code*44+44], 44)
        if code == UNIFORM:
            assert item[:29].rstrip(b'\0').decode('cp932') == NAME+'ウェア'
            assert struct.unpack_from('<B8xH', item, 29) == (21, WEAR)
        else:
            assert struct.unpack_from('<BH', item, 29) == (15, move)
    header = (LOGIC/'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    start = struct.unpack_from(f'<{count}I', header, 48).index(TEAM)*352
    record = (LOGIC/'team.pkb').read_bytes()[start:start+352]
    assert record[:32].rstrip(b'\0').decode('cp932') == 'イナズマ選抜'
    assert struct.unpack_from('<HH2xH6xH', record, 32) == (684, 17, 618, 2476)
    assert [m for m in struct.iter_unpack('<HBBB3x', record[64:320]) if m[0]] == [
        (player, slot, slot, 0) for slot, player in enumerate(ROSTER, 1)]
    teams = {t['code']: t for t in GameData().load_teams()}
    for slot, team, original in ((1, 41, 1), (6, 21, 10), (11, 21, 11), (12, 38, 1)):
        assert ROSTER[slot-1] == teams[team]['members'][original-1]['unitNo']
    for kind in ('po_e', 'mgu_tu', 'pkup_e', 'po_s', 'po_t', 'po_n', 'pkup_t', 'mgu_td', 'gmdn_s'):
        folder = 'pic2d/team/'+kind
        assert archive(folder)[TEAM] == (BUILT/f'{folder}/{kind}{TEAM:08}.pac').read_bytes()
    check_kit(KIT, WEAR, (1501, 1502))
    wear = GameData().doc('wearset.json')['entries']
    for i in range(4):
        japan, senbatsu = texture(1501+i), texture(6401+i)
        for field in ('param4', 'param8', 'param9'):
            assert wear[WEAR+i][field] == wear[481+i][field]
        for part in japan['textures'].keys() - {'sch00'}:
            assert indices(japan, part) == indices(senbatsu, part)
    away_keeper = texture(6404)
    offset = away_keeper['palData'] + away_keeper['palettes']['uni00_pl']
    shirt = struct.unpack_from('<16H', away_keeper['data'], offset)
    assert all(shirt[i] < shirt[i+1] for i in range(1, 8))
    assert shirt[8] == (7 | 8 << 5 | 13 << 10)
    assert shirt[9] == (25 | 6 << 5 | 8 << 10)


def check_opponent_moves(cases):
    game = Training()
    cpu = game.cpu
    add = '_ZN8CUnitMan7addUnitEsiti'
    base = '_ZN11CLogicThink11getUnitBaseEtP12st_unit_base'
    level = '_ZN11CLogicThink12setUnitLevelEP4Unitii'
    crc = '_ZN11CLogicThink21isUnitSaveCrcDisabledEv'
    skip = {base, level, crc, '_ZN4Unit8fullHealEv', '_ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData'}
    with (BUILD/'main.nef').open('rb') as file:
        symbols = {s.name: s['st_value'] for s in ELFFile(file).get_section_by_name('.symtab').iter_symbols()
                   if s.name in skip | {add, 'gGameData'}}
    game.symbols.update(symbols)

    def load_player(cpu, address, size, context):
        if address == symbols[base]:
            game.write(cpu.reg_read(UC_ARM_REG_R2)+0x4e, 'H', cpu.reg_read(UC_ARM_REG_R1))
        if address == symbols[level]:
            temp, = struct.unpack('<I', cpu.mem_read(UNIT+0x68, 4))
            assert struct.unpack('<2h', cpu.mem_read(temp+24, 4)) == (bonus,)*2
            assert cpu.mem_read(temp+0x4f, 7) == bytes([bonus])*7
            game.write(temp+56, '4H', *native)
        cpu.reg_write(UC_ARM_REG_R0, int(address in (symbols[base], symbols[crc])))
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    for name in skip:
        address = symbols[name]
        cpu.hook_add(UC_HOOK_CODE, load_player, begin=address, end=address)

    def stats():
        return (*struct.unpack('<HH', cpu.mem_read(UNIT+0x6c, 4)), *game.values())

    for opponent, match_level, player, native, moves in cases:
        game.load(player, level=match_level)
        baseline = stats()
        for team, side, wireless, multiplayer in ((opponent, 1, 0, 0), (1, 1, 0, 0), (opponent, 0, 0, 0),
                                                  (opponent, 1, 1, 0), (opponent, 1, 0, 1)):
            bonus = 10 if (team, match_level, side, wireless, multiplayer) == (TEAM, 99, 1, 0, 0) else 0
            cpu.mem_write(UNIT, bytes(152))
            cpu.mem_write(MANAGER, bytes(80))
            game.write(MANAGER+4, '5IH', UNIT, MANAGER+64, SAVE, SAVE+108, 0, 1)
            game.write(game.logic+0x24+side*76+32, 'H', team)
            game.write(symbols['gGameData']+0x1a, 'BB', wireless, multiplayer)
            assert game.call(add, MANAGER, 0, side, player, match_level) == UNIT
            expected = moves if team == opponent and side and not wireless and not multiplayer else (0, 0)
            actual = struct.unpack('<6H', cpu.mem_read(SAVE+56, 12))
            assert actual == (*native, *expected), (player, team, match_level, side, wireless, multiplayer, actual)
            for _ in range(2):
                game.refresh(match_level)
                assert stats() == tuple(value + bonus for value in baseline), (player, team, stats(), baseline)


def test_bonus_moves():
    check_opponent_moves((TEAM, level, player, (10, 20, 30, 40), moves)
                         for player, moves in zip(ROSTER, MOVES, strict=True) for level in (99, 98))


if __name__ == '__main__':
    test_bonus_moves()
    test_match()
    print('Inazuma Senbatsu match, kits, bonus moves and match-only stats passed')
