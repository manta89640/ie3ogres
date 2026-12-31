"""Verify Villains in the packed team, unit, reward and kit archives."""
import struct
import zlib

from great_valley import DATA, ROOT, GameData, ieutil, sprite_palette, table
from shroud_academy import NODE, VILLAINS_MATCH
from shroud_kit import source_label
from test_ghost_valley import archive
from test_great_valley_uniforms import check_portraits, indices, portrait_palettes, texture
from test_southampton import sprites
from villains import TEAM, WEAR

LOGIC = ROOT/'build/files/data_iz/logic'


def test_team():
    game = GameData()
    players = {p['unitNo']: p for p in game.load_players() if p['unitNo']}
    teams = {t['code']: t for t in game.load_teams()}
    header = (LOGIC/'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    start = struct.unpack_from(f'<{count}I', header, 48).index(TEAM)*352
    record = (LOGIC/'team.pkb').read_bytes()[start:start+352]
    assert record[:32].rstrip(b'\0').decode('cp932') == 'ヴィランズ'
    assert struct.unpack_from('<H4xH6xH', record, 32) == (681, 601, 3972)
    roster = [m for m in struct.iter_unpack('<HBBB3x', record[64:320]) if m[0]]
    assert len(roster) == 16 and len({m[0] for m in roster}) == 16
    assert all(m[1:] == (i, i, 0) for i, m in enumerate(roster, 1))
    starters = [m[0] for m in roster[:11]]
    bench = [m[0] for m in roster[11:]]
    numbers = [i for i, in struct.iter_unpack('<H', (LOGIC/'unitno.dat').read_bytes())]
    stats = (LOGIC/'unitstat.dat').read_bytes()
    _, schema, size = game.unitstat_codec()

    def learned(unit):
        row = numbers.index(unit)
        data = ieutil.decrypt_dat(stats[row*size:(row+1)*size], size)
        decoded = table.decode_record(schema, data, 0)
        slots = [(decoded[f'learn{i}Command'], decoded[f'learn{i}Level'], decoded[f'learn{i}Grade'])
                 for i in range(4)]
        assert all(decoded[key] == value for key, value in players[unit].items() if key.startswith('learn'))
        moves = [move for move, level, _ in slots if move and level <= 99]
        if unit in starters + bench:
            assert all(slot == (0, 0, 0) for slot in slots[len(moves):])
        return moves

    commands = game.load_commands()
    for unit in starters + bench:
        moves = learned(unit)
        categories = [commands[move]['category'] for move in moves]
        for move in moves:
            if commands[move]['actCode'] >= 109000:
                assert categories.count(commands[move]['category']) == 1
    for unit, move in ((3898, 478), (3769, 489), (3741, 491)):
        assert unit in starters and move in learned(unit)
    for original, clone, expected in (
        (181, 3967, [61, 448]),
        (2142, 3968, [375, 189, 465, 185]),
        (2150, 3969, [504, 352, 353]),
        (2151, 3970, [449, 367, 347]),
        (2147, 3971, [339, 450, 355, 375]),
        (190, 3972, [70, 476, 481]),
        (2425, 3973, [62, 196, 119, 105]),
        (2141, 3989, [507, 65, 62]),
        (3909, 3990, [70, 61, 492]),
        (3798, 3991, [63, 490]),
    ):
        assert learned(clone) == expected
        source, target = players[original], players[clone]
        assert {t for t, team in teams.items() if clone in [m['unitNo'] for m in team['members']]} == {TEAM}
        assert target['defaultWearNo'] == WEAR
        assert all(target[k] == v for k, v in source.items()
                   if k not in ('unitNo', 'defaultWearNo') and not k.startswith('learn'))
        if original == 2141:
            assert clone == bench[0] and target['position'] == 1
            assert learned(original) == [421, 420, 65, 62]
        elif original == 2425:
            assert clone in bench and 478 not in learned(clone) and learned(5) == [321, 153, 54, 364]
        else:
            assert clone in starters
    assert learned(3909) == [146, 70, 61, 492]
    assert learned(3798) == [63, 151, 490, 306]
    assert 5 not in starters + bench


def test_fixture():
    board = list(NODE.iter_unpack((LOGIC/'PracticeGame10F.dat').read_bytes()))
    assert board[30][8:11] == (VILLAINS_MATCH, 31, 29)
    assert board[31][10] == board[29][9] == 30
    results = list(struct.iter_unpack('<9H', (LOGIC/'PracticeDataF.dat').read_bytes()))
    assert [r[:2] for r in results[212:214]] == [(715, 29), (716, 30)]
    games = (LOGIC/'games.dat').read_bytes()
    assert struct.unpack_from('<HBBH6xH4xH', games, 716*48) == (681, 1, 99, 61, 498, 19)
    assert games[716*48+18:716*48+20] == games[66*48+18:66*48+20]
    items = (LOGIC/'item.dat').read_bytes()
    order = list(struct.iter_unpack('<H', (LOGIC/'itemsortlist.dat').read_bytes()))
    manuals = {753: (460, 0xa3d), 733: (294, 0xa3d), 873: (83, 0xa41)}
    for item, name in ((934, 'ヴィランズウェア'), (753, 'デスブレイク'), (733, 'スーパーノヴァ'), (873, 'かんぺきのだいしょう')):
        assert order.count((item,)) == 1
        raw = ieutil.decrypt_dat(items[item*44:(item+1)*44], 44)
        assert raw[:29].rstrip(b'\0').decode('cp932') == name
        if item == 934:
            assert struct.unpack_from('<B8xH', raw, 29) == (21, WEAR)
        else:
            assert struct.unpack_from('<BH2xH', raw, 29) == (15, *manuals[item])
    assert struct.unpack_from('<IHH', (LOGIC/'command_price.dat').read_bytes(), 873*8) == (15, 83, 0)


def test_art():
    for kind in ('po_e', 'mgu_tu', 'pkup_e', 'po_s', 'po_t', 'po_n', 'pkup_t', 'mgu_td', 'gmdn_s'):
        folder = 'pic2d/team/'+kind
        assert archive(folder)[TEAM] == (LOGIC.parent/folder/f'{kind}{TEAM:08}.pac').read_bytes()
    small = source_label('mgu_tu', TEAM)
    assert small.tobytes() == source_label('pkup_e', TEAM).crop((4, 4, 36, 36)).tobytes()
    assert small.getpalette() == source_label('po_e', TEAM).getpalette()
    portraits = portrait_palettes()
    for code in (6101, 6102):
        check_portraits(code-1000, code, portraits[code])
    packed = archive('model/char/ptb')
    bodies = sprites('ppb')
    wear = GameData().doc('wearset.json')['entries']
    assert len({portraits[i][1:12] for i in range(6101, 6105)}) == 4
    for variant in range(1, 5):
        code = 6100+variant
        row = wear[WEAR+variant-1]
        assert (row['teamNo'], row['palette'], row['param9']) == (61, code, variant)
        assert packed[code] == (DATA/f'model/char/ptb/ptb{code:06}.nsbtx').read_bytes()
        assert indices(texture(code), 'sch00') == indices(texture(6101), 'sch00')
        palette = bodies[zlib.crc32(f'ppb{code:04}.plt'.encode())]
        assert struct.unpack_from('<11H', palette, 4) == sprite_palette(code)


if __name__ == '__main__':
    test_team()
    test_fixture()
    test_art()
    print('Villains lineup, exclusive moves, fixture, rewards and kits passed')
