"""Check the packed mirror squad, shared markings, uniforms and route progression."""
import struct
import zlib

from PIL import Image

from great_valley import DATA, GameData, ieutil, table
from kagami import COPIES, KIT, MIRROR, NAME, REFLECTIONS, ROSTER, TEAM, WEAR
from kagami_art import MARKINGS
from nitro import nsbtx
from shroud_academy import NODE
from shroud_kit import source_label
from test_ghost_valley import BUILT, LOGIC, archive
from test_shroud_academy import check_kit
from test_southampton import sprites


def test_squad():
    game = GameData()
    players = {p['unitNo']: p for p in game.load_players()}
    teams = game.load_teams()
    header = (LOGIC/'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    start = struct.unpack_from(f'<{count}I', header, 48).index(TEAM)*352
    record = (LOGIC/'team.pkb').read_bytes()[start:start+352]
    assert record[:32].rstrip(b'\0').decode('cp932') == NAME
    assert struct.unpack_from('<H4xH6xH', record, 32) == (682, 605, 3948)
    lineup = [m for m in struct.iter_unpack('<HBBB3x', record[64:320]) if m[0]]
    assert lineup == [(unit, slot, slot, 0) for slot, unit in enumerate(ROSTER, 1)]
    assert len(set(ROSTER)) == 16 and ROSTER[7] == MIRROR
    assert [players[ROSTER[i]]['nickname'] for i in (1, 3, 7)] == ['かげシトウ', 'かげユゲ', 'かげレオ']
    assert ROSTER[1:4] == (COPIES[3784], COPIES[2795], COPIES[2570])
    scouts = {unit for unit, group in struct.iter_unpack('<36xHB5x', (LOGIC/'usearch.dat').read_bytes())
              if group in (201, 251)}
    assert set(COPIES) - scouts == {3784, 2570}
    numbers = [i for i, in struct.iter_unpack('<H', (LOGIC/'unitno.dat').read_bytes())]
    stats = (LOGIC/'unitstat.dat').read_bytes()
    _, schema, size = game.unitstat_codec()
    for unit, name, element, moves, strength, profile in REFLECTIONS:
        clone = COPIES[unit]
        source, target = players[unit], players[clone]
        assert {t['code'] for t in teams if any(m['unitNo'] == clone for m in t['members'])} == {TEAM}
        assert target['nickname'] == name != source['nickname']
        assert target['description'] == profile and target['element'] == element
        assert target['faceNo'] == target['facePal2D'] == clone
        assert target['defaultWearNo'] == WEAR and target[strength+'Lv99'] == source[strength+'Lv99'] + 12
        row = numbers.index(clone)
        data = ieutil.decrypt_dat(stats[row*size:(row+1)*size], size)
        decoded = table.decode_record(schema, data, 0)
        assert tuple(decoded[f'learn{i}Command'] for i in range(4)) == moves
        if clone in ROSTER[1:4]:
            assert decoded['learn0Command'] == 473 and decoded['learn0Level'] == 1
            assert target['tpLv99'] >= 124
    move = game.load_commands()[473]
    assert move['partnerCount'] == 2 and move['tpCost'] == 62


def test_fixture():
    board = list(NODE.iter_unpack((LOGIC/'PracticeGame10F.dat').read_bytes()))
    assert board[24][10] == board[30][9] == 31
    assert board[31][8:11] == (717, 24, 30)
    assert board[30][10] == 29
    results = list(struct.iter_unpack('<9H', (LOGIC/'PracticeDataF.dat').read_bytes()))
    assert results[214][:2] == (717, 31)
    games = (LOGIC/'games.dat').read_bytes()
    assert struct.unpack_from('<HBBH6xH4xH', games, 717*48) == (TEAM, 1, 99, 4, 497, 5)
    bonus = (LOGIC/'clbonus.dat').read_bytes()
    assert struct.unpack_from('<3H6B', bonus, 497*24+10) == (935, 441, 427, 25, 25, 25, 0, 0, 0)
    order = list(struct.iter_unpack('<H', (LOGIC/'itemsortlist.dat').read_bytes()))
    assert all(order.count((number,)) == 1 for number in (935, 441, 427))
    items = (LOGIC/'item.dat').read_bytes()
    for number, command in ((441, 464), (427, 463)):
        manual = ieutil.decrypt_dat(items[number*44:(number+1)*44], 44)
        assert struct.unpack_from('<BH', manual, 29) == (15, command)
    item = ieutil.decrypt_dat(items[935*44:936*44], 44)
    assert struct.unpack_from('<B8xH', item, 29) == (21, WEAR)


def test_art():
    for kind in ('po_e', 'mgu_tu', 'pkup_e', 'po_s', 'po_t', 'po_n', 'pkup_t', 'mgu_td', 'gmdn_s'):
        folder = 'pic2d/team/'+kind
        assert archive(folder)[TEAM] == (BUILT/f'{folder}/{kind}{TEAM:08}.pac').read_bytes()
    small = source_label('mgu_tu', TEAM)
    assert small.tobytes() == source_label('pkup_e', TEAM).crop((4, 4, 36, 36)).tobytes()
    assert small.getpalette() == source_label('po_e', TEAM).getpalette()
    check_kit(KIT, WEAR)
    portraits = archive('face2d/fac')
    heads = sprites('pph')
    eyes = {3901: '56789', 3784: '1', 2794: '7', 3630: '123', 3672: '123', 3685: 'ab',
            3617: '789abc', 3629: '125', 3648: '48', 2671: '67', 3867: '1'}
    for unit, clone in COPIES.items():
        assert portraits[clone*100] == (BUILT/f'face2d/fac/fac{clone:06}00.pac').read_bytes()
        source, target = [Image.open(DATA/f'face2d/fac/fac{i:06}00.png') for i in (unit, clone)]
        assert source.tobytes() != target.tobytes() and source.getpalette() != target.getpalette()
        for slot in eyes.get(unit, ''):
            start = int(slot, 16)*3
            assert source.getpalette()[start:start+3] == target.getpalette()[start:start+3], (unit, slot)
        assert heads[zlib.crc32(f'pph{clone}.plt'.encode())] != heads[zlib.crc32(f'pph{unit}.plt'.encode())]

    iris_slots = {3901: '89a', 3784: 'ef', 2794: '12', 3672: '123', 3685: 'ef',
                  3617: '23', 3682: '012', 2671: '34'}
    for kind in ('pbf', 'psf', 'pbh', 'psh'):
        packed = archive('model/char/'+kind)
        for unit, clone in COPIES.items():
            source, target = packed[unit*100], packed[clone*100]
            assert target == (DATA/f'model/char/{kind}/{kind}{clone:06}00.nsbmd').read_bytes()
            texture = nsbtx.read_tex0(target, nsbtx.find_tex0(target))
            start, end = texture['texData'], texture['palData']
            assert source[:start] == target[:start]
            if kind.endswith('f'):
                for slot in iris_slots.get(unit, ''):
                    offset = end + 2*int(slot, 16)
                    assert source[offset:offset+2] == target[offset:offset+2], (kind, unit, slot)
            assert (source[start:end] != target[start:end]) == (MARKINGS[unit][0] in texture['textures'])


if __name__ == '__main__':
    test_squad()
    test_fixture()
    test_art()
    print('KA・GA・MI roster, Garrison, route, reward, kits, portraits and both model sizes passed')
