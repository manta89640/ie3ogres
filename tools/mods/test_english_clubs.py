"""Check the English route, its six scout squads and packed assets after make."""
import re
import struct

from english_clubs import CLUBS, FIRST_TEAM, FIRST_WEAR, NODE, TITLE
from english_kits import LABELS, PORTRAITS, club_label, glyph, indexed, source_label
from great_valley import DATA, ROOT, GameData, colors, ieutil, table
from great_valley_recruits import SCOUT_EVENT
from shroud_academy import ENGLAND, ENGLAND_AWAY
from story_archive import read_archive
from test_great_valley_recruits import archive, packed
from test_great_valley_uniforms import indices, portrait_palettes, texture
from test_shroud_academy import BUILT, check_kit, check_pages
from zodiacs_subplot import AQUA, CANCER, CAPRICORN, GEMINI, LIBRA, ZODIAC_STORY_TEAM


def test_route():
    with (ROOT / 'build/ie3ogre.jp.nds').open('rb') as rom:
        rom.seek(0x40)
        offset, size = struct.unpack('<II', rom.read(8))
        rom.seek(offset)
        assert b'PracticeGame11F.dat' in rom.read(size)
    titles = packed('logic/BattleRouteTitle.dat').read_bytes()
    assert titles[363:396] == struct.pack('<B32s', 11, TITLE.encode('cp932'))
    assert titles[396] == 255
    stock, board = [list(NODE.iter_unpack(packed(f'logic/PracticeGame{i}F.dat').read_bytes())) for i in (1, 11)]
    assert len(stock) == len(board) == 34 and board[0][9] == 21
    assert all(n[0] == 65535 for n in board[1:21] + board[29:])
    results = list(struct.iter_unpack('<9H', packed('logic/PracticeDataF.dat').read_bytes()))
    games = (BUILT / 'logic/games.dat').read_bytes()
    bonuses = (BUILT / 'logic/clbonus.dat').read_bytes()
    items = (BUILT / 'logic/item.dat').read_bytes()
    order = list(struct.iter_unpack('<H', packed('logic/itemsortlist.dat').read_bytes()))
    schema = table.parse_schema(GameData().doc('clbonus.json')['schema'])
    assert [level for _, level, _ in CLUBS] == [14, 22, 34, 37, 44, 49]
    assert CLUBS[5][0] == 'マンシティ'
    assert board[27][:2] == (0x102, 27) and board[27][8:13] == (0, 28, -1, -1, -1)
    assert results[211][:2] == (0, 27)
    assert board[28][:2] == (0x101, 28) and board[28][5] == 670
    assert board[28][8:13] == (703, 26, 27, -1, -1)
    assert [r[1] for r in results if r[0] == 703] == [28]
    assert struct.unpack_from('<HBBHH4xH4xH', games, 703*48) == (670, 1, 60, 153, 0, 510, 34)
    path = (0, 21, 22, 23, 24, 25, 26, 28, 27)
    check_pages(board, path, 5)
    for prev, slot in zip(path, path[1:]):
        assert board[slot][9] == prev
        assert (board[prev][2] == board[slot][2]) != (board[prev][3] == board[slot][3])
    prize, label = struct.unpack('<H22s', board[27][6][-2:]+board[27][7])
    assert board[27][5] == 0 and prize == 841 and order.count((prize,)) == 1
    manual = ieutil.decrypt_dat(items[prize*44:prize*44+44], 44)
    assert label.rstrip(b'\0') == manual[:29].rstrip(b'\0') == 'ネオ・テンペスト'.encode('cp932')
    assert struct.unpack_from('<BHHH', manual, 29) == (15, 510, 10000, 0xa3d)
    shops = struct.iter_unpack('<32H', packed('logic/shop.dat').read_bytes())
    assert all(prize not in row for row in shops)
    prime = ieutil.decrypt_dat(items[263*44:264*44], 44)
    assert struct.unpack_from('<BH', prime, 29) == (15, 457)
    for i, (name, level, _) in enumerate(CLUBS):
        match, slot, bonus, item = 706+i, 21+i, 504+i, 928+i
        row = board[slot]
        assert stock[slot][0] == 65535
        assert (row[0] & 255, row[1]) == (1, slot) and row[5] == FIRST_TEAM+i and row[8] == match
        assert row[6].rstrip(b'\0').decode('cp932') == name
        assert row[9:13] == (slot-1 if i else 0, 28 if slot == 26 else slot+1, -1, -1)
        assert [r[1] for r in results if r[0] == match] == [slot]
        assert struct.unpack_from('<H', games, match*48+4)[0] == (151, 152, 151, 151, 153, 153)[i]
        assert struct.unpack_from('<HBB2xH4xH4xH', games, match*48) == (
            FIRST_TEAM+i, 1, level, 567 if i == 4 else 565, bonus, (1, 4, 1, 1, 34, 37)[i])
        assert [j for j in range(len(games)//48) if struct.unpack_from('<H', games, j*48+12)[0] == bonus] == [match]
        reward = table.decode_record(schema, bonuses, bonus*table.record_size(schema))
        assert reward['dropItems'] == [item, 0, 0] and reward['dropRates'] == [25, 0, 0]
        record = ieutil.decrypt_dat(items[item*44:item*44+44], 44)
        assert record[:29].rstrip(b'\0').decode('cp932') == name+'ウェア'
        assert struct.unpack_from('<B8xH', record, 29) == (21, FIRST_WEAR+4*i)
        assert order.count((item,)) == 1


def test_custom_formations():
    header = (BUILT / 'logic/team.pkh').read_bytes()
    codes = struct.unpack_from(f"<{struct.unpack_from('<H', header, 22)[0]}I", header, 48)
    teams = (BUILT / 'logic/team.pkb').read_bytes()
    games = (BUILT / 'logic/games.dat').read_bytes()
    formations = {}
    for board in (10, 11):
        nodes = packed(f'logic/PracticeGame{board}F.dat').read_bytes()
        for row in NODE.iter_unpack(nodes):
            if row[0] & 255 == 1:
                assert row[1] < 32
                code, = struct.unpack_from('<H', games, row[8]*48)
                formations[code], = struct.unpack_from('<H', teams, codes.index(code)*352 + 34)
    assert len(set(formations.values())) == len(formations) == 15
    assert [formations[team] for team in (683, 686, 687, 672, 682, 681, 680, 684)] == [1, 25, 28, 3, 15, 20, 50, 17]
    assert [formations[team] for team in (673, 674, 675, 676, 677, 678, 670)] == [8, 9, 10, 22, 14, 48, 33]
    assert [team for team, formation in formations.items() if formation == 50] == [680]


def test_custom_equipment():
    logic = BUILT / 'logic'
    header = (logic / 'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    codes = struct.unpack_from(f'<{count}I', header, 48)
    rows = struct.iter_unpack('352s', (logic / 'team.pkb').read_bytes())
    teams = {code: data for code, (data,) in zip(codes, rows, strict=True)}
    items = (logic / 'item.dat').read_bytes()
    effects = (logic / 'i_detail.dat').read_bytes()
    games = (logic / 'games.dat').read_bytes()
    shoes = (logic / 'shoesinfo.dat').read_bytes()
    glove_palettes = (logic / 'gloveinfo.dat').read_bytes()
    shoe_models = {}
    for pack in ('pbs', 'pss'):
        path = BUILT / 'model/char' / pack
        shoe_models[pack] = dict(read_archive(path.with_suffix('.pkb'), path.with_suffix('.pkh')))

    def strength(item, category):
        record = ieutil.decrypt_dat(items[item*44:(item+1)*44], 44)
        kind, effect, unlock, visual = struct.unpack_from('<BH5xBH', record, 29)
        assert kind == category and effect & 0x4000
        assert unlock == 0, f'Item {item} requires an unlock and can resolve to no equipment'
        assert visual, item
        if category == 22:
            model, variant = struct.unpack_from('<BB', shoes, visual*8)
            for body in range(3):
                code = model*10000 + body*100 + variant
                for pack, models in shoe_models.items():
                    assert models.get(code), (item, pack, code)
        else:
            assert any(struct.unpack_from('<10H', glove_palettes, visual*20)), item
        offset = (effect & 0x3fff)*16
        return effects[offset+6] if category == 23 else max(effects[offset+4], effects[offset+8])

    outfits = set()
    for board in (10, 11):
        previous = (0, 0)
        for node in NODE.iter_unpack((logic / f'PracticeGame{board}F.dat').read_bytes()):
            if node[0] & 255 != 1:
                continue
            team, = struct.unpack_from('<H', games, node[8]*48)
            boots, keeper, gloves = struct.unpack_from('<3H', teams[team], 48)
            assert boots == keeper
            power = strength(boots, 22), strength(gloves, 23)
            if board == 10:
                assert min(power) >= 15
            else:
                assert all(a < b for a, b in zip(previous, power))
                previous = power
            outfits.add((boots, gloves))
    assert len(outfits) == 15
    for rematch, story, graphic in ((686, 685, 685), (687, 18, 574)):
        original = bytearray(teams[story])
        struct.pack_into('<H', original, 32, rematch)
        struct.pack_into('<H', original, 42, graphic)
        original[48:54] = teams[rematch][48:54]
        assert teams[rematch] == original


def test_scouts():
    game = GameData()
    events = archive('eve')
    index = packed('logic/usearch.dat').read_bytes()
    tiers = {struct.unpack_from('<H', index, p+36)[0]: index[p+38] for p in range(0, len(index), 44)}
    players = {p['unitNo']: p for p in game.load_players()}
    teams = {t['code']: t for t in game.load_teams()}
    excluded = {m['unitNo'] for code, t in teams.items()
                if code not in (ZODIAC_STORY_TEAM, ENGLAND, ENGLAND_AWAY)
                and (code < 100 or 338 <= code < 352 or 668 <= code <= 672)
                for m in t['members']}
    header = (BUILT / 'logic/team.pkh').read_bytes()
    keys = struct.unpack_from(f"<{struct.unpack_from('<H', header, 22)[0]}I", header, 48)
    data = (BUILT / 'logic/team.pkb').read_bytes()
    seen = set()
    for i, (name, _, roster) in enumerate(CLUBS):
        code = FIRST_TEAM+i
        start = keys.index(code)*352
        assert data[start:start+32].rstrip(b'\0').decode('cp932') == name
        assert struct.unpack_from('<H4xH6xH', data, start+32) == (code, FIRST_WEAR+4*i, roster[9])
        assert tuple(struct.unpack_from('<H', data, start+64+j*8)[0] for j in range(16)) == roster
        assert all(m['levelOffset'] == 0 for m in teams[code]['members'])
        assert [players[u]['position'] for u in roster] == [1,2,2,2,2,3,3,3,4,4,4,1,2,3,4,4]
        for unit in roster:
            assert unit not in excluded and unit not in seen
            assert tiers[unit] in (201, 251) and SCOUT_EVENT+unit in events
            seen.add(unit)
    zodiacs = {m['unitNo'] for m in teams[ZODIAC_STORY_TEAM]['members']}
    assert seen & zodiacs == {AQUA, CANCER, CAPRICORN, GEMINI, LIBRA}
    assert len(seen) == len({players[u]['faceNo'] for u in seen}) == 96
    for code in (ENGLAND, ENGLAND_AWAY):
        starters = {m['unitNo'] for m in teams[code]['members'][:11]}
        assert [len(starters.intersection(roster[:11])) for _, _, roster in CLUBS] == [0, 0, 0, 1, 2, 2]
        assert seen & {m['unitNo'] for m in teams[code]['members']} == {2925, 3899, 2559, 3649, 2671}


def test_liverpool_dakuten():
    assert CLUBS[3][0] == 'リヴァプール'
    for kind, x, y, width, height, ink in (
        ('po_t', 41, 2, 2, 6, 15), ('po_n', 30, 14, 1, 3, 15),
        ('gmdn_s', 35, 3, 2, 5, 14), ('mgu_td', 46, 3, 1, 3, 15),
        ('po_s', 134, 10, 1, 3, 15), ('pkup_t', 16, 3, 1, 2, 4),
    ):
        label = source_label(kind, FIRST_TEAM+3)
        for row in range(y-1, y+height+1):
            strokes = [label.getpixel((col, row)) == ink for col in range(x-1, x+width*2+2)]
            line = [True] * width if y <= row < y+height else [False] * width
            assert strokes == [False, *line, False, *line, False], (kind, row)


def test_city_formation_title():
    title = source_label('po_t', FIRST_TEAM+5)
    assert title.tobytes() == club_label('po_t', 5, 'マンシティ').tobytes()
    assert title.crop((93, 10, 96, 13)).getextrema() == (15, 15)
    assert title.crop((93, 19, 98, 27)).getbbox() is None
    assert title.crop((101, 22, 104, 25)).getextrema() == (15, 15)


def test_art():
    palettes = portrait_palettes()
    assert (BUILT / 'face2d/ppu.pkb').read_bytes() == (DATA / 'face2d/ppu.pkb').read_bytes()
    for kind in (*LABELS, 'po_e', 'mgu_tu', 'pkup_e'):
        path = BUILT / 'pic2d/team' / kind
        assets = dict(read_archive(path.with_suffix('.pkb'), path.with_suffix('.pkh')))
        for team in range(673, 680):
            assert assets[team] == (path / f'{kind}{team:08}.pac').read_bytes()
    for i in range(7):
        for kind, size in [('po_e', 64), ('mgu_tu', 32)]:
            icon = source_label(kind, FIRST_TEAM+i)
            expected = indexed(i, size)
            assert icon.tobytes() == expected.tobytes() and icon.getpalette() == expected.getpalette()
        assert source_label('pkup_e', FIRST_TEAM+i).crop((4,4,36,36)).tobytes() == icon.tobytes()
    for kind in LABELS:
        expected = club_label(kind, 679-FIRST_TEAM, 'サウサンプトン')
        assert source_label(kind, 679).tobytes() == expected.tobytes(), kind
        for token in set(re.findall('ヴァ|.', ''.join(name for name, _, _ in CLUBS))):
            tile = glyph(kind, token)
            points = {(x,y) for x in range(tile.width) for y in range(tile.height) if tile.getpixel((x,y))}
            assert points and all(any((x+dx,y+dy) in points for dx in (-1,0,1) for dy in (-1,0,1) if dx or dy)
                                  for x,y in points), (kind, token)
    assert len(PORTRAITS) == len(CLUBS)
    for i, (templates, shades) in enumerate(PORTRAITS):
        check_kit(55+i, FIRST_WEAR+i*4, templates)
        for variant in range(1, 5):
            code = (55+i)*100+variant
            assert palettes[code][1:12] == struct.unpack('<11H', colors(shades[variant-1]))
            assert len(set(palettes[code][1:12])) == 11
            kit = texture(code)
            stock = texture(2402 if variant%2 == 0 else 2401)
            for key in ('pants00', 'socks00'):
                assert indices(kit, key) == indices(stock, key)
    for prefix in ('pbb', 'psb'):
        path = BUILT / 'model/char' / prefix
        models = dict(read_archive(path.with_suffix('.pkb'), path.with_suffix('.pkh')))
        for code in (0, 1, 4, 5, 100, 102, 200):
            assert models[600000+code] == (DATA / 'model/char' / prefix / f'{prefix}60{code:04}.nsbmd').read_bytes()


if __name__ == '__main__':
    test_route()
    test_custom_formations()
    test_custom_equipment()
    test_scouts()
    test_liverpool_dakuten()
    test_city_formation_title()
    test_art()
    print('English club route, 96 scouts, music, rewards, badges and kits OK')
