"""Check the packed Shroud route, opponent, kit and gated name scouting."""
import struct
import zlib

from great_valley import DATA, ROOT, RAION_MANUAL, GameData, ieutil, sprite_palette, table
from great_valley_recruits import (PRINCIPAL, RAIMON_STUDENT, ROUTE_QUESTION, SCOUT_EVENT, SHROUD,
                                   SHROUD_ENCOUNTERS, SHROUD_NAMES, STUDENT_QUESTION, gate_route, route_choice)
from shroud_academy import STORY_BONUS, CAPTAIN, GHOST_BONUS, KEEPER, MATCHES, NAME, NODE, REMATCH_BONUS, ROSTER, TEAM, WEAR
from shroud_academy import ENGLAND, ENGLAND_AWAY, ENGLAND_SCOUTS, ENGLAND_WEAR, SHROUD_AWAY, england_names
from england_kit import TILES
from shroud_kit import GREAT_VALLEY_TILES, NAME_TILES, OUTLINES, source_label
from story_archive import read_archive, ssd
from test_great_valley_recruits import archive, packed
from test_great_valley_uniforms import check_portraits, indices, portrait_palettes, texture
from test_southampton import sprites

BUILT = ROOT / 'build/files/data_iz'


def test_route():
    with (ROOT / 'build/ie3ogre.jp.nds').open('rb') as rom:
        rom.seek(0x40)
        offset, size = struct.unpack('<II', rom.read(8))
        rom.seek(offset)
        assert b'PracticeGame10F.dat' in rom.read(size)
    titles = packed('logic/BattleRouteTitle.dat').read_bytes()
    assert titles[330] == 10 and titles[-33] == 255
    assert titles[331:363].rstrip(b'\0').decode('cp932') == 'シュラウド対戦ルート'
    route = list(NODE.iter_unpack(packed('logic/PracticeGame10F.dat').read_bytes()))
    stock = list(NODE.iter_unpack(packed('logic/PracticeGame0F.dat').read_bytes()))
    assert len(route) == len(stock) == 34
    results = list(struct.iter_unpack('<9H', packed('logic/PracticeDataF.dat').read_bytes()))
    games = (BUILT / 'logic/games.dat').read_bytes()
    teams = {row['code']: row for row in GameData().load_teams()}
    order = (0, 22, 23, 27, 28, 24, 31, 30, 29, 26, 25, 21)
    assert [route[i][8] for i in order[1:]] == [701, 721, 718, 705, 0, 717, 716, 715, 719, 0, 0]
    assert results[197][:2] == (0, 21) and results[201][:2] == (0, 25)
    assert {i for i, row in enumerate(route) if row[0] != 65535} == set(order)
    assert route[0][9:13] == (22, -1, -1, -1)
    assert all(row[0] not in (700, 702, 704) for row in results)
    assert len({route[i][2:4] for i in order}) == len(order)
    for a, b in zip(order, order[1:]):
        assert route[b][9] == a and (a == 0 or route[a][10] == b)
        assert (route[a][2] == route[b][2]) != (route[a][3] == route[b][3])
    for node, (match, _, team, level) in MATCHES.items():
        assert level == 99 and stock[node][0] == 65535
        row = route[node]
        assert row[:2] == (1, node) and row[5] == (teams[team]['teamNameNoNext'] or team)
        assert row[6].rstrip(b'\0').decode('cp932') == teams[team]['name']
        assert row[8] == match and row[11:13] == (-1, -1)
        assert [r[1] for r in results if r[0] == match] == [node]
        assert struct.unpack_from('<HBB', games, match*48) == (team, 1, level)
    header = (BUILT / 'logic/team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    slot = struct.unpack_from(f'<{count}I', header, 48).index(TEAM)
    record = (BUILT / 'logic/team.pkb').read_bytes()[slot*352:(slot+1)*352]
    assert record[:32].rstrip(b'\0').decode('cp932') == NAME
    assert struct.unpack_from('<H4xH6xH', record, 32) == (TEAM, WEAR, CAPTAIN)
    academy = teams[TEAM]
    assert academy['name'] == NAME and academy['wearNo'] == WEAR
    assert academy['captainUnitNo'] == CAPTAIN
    assert tuple(m['unitNo'] for m in academy['members'] if m['unitNo']) == ROSTER
    assert len(set(ROSTER)) == 16 and ROSTER[0] == KEEPER and ROSTER[8] == CAPTAIN
    assert academy['members'][8]['uniformNo'] == 10


def test_constellations():
    header = (BUILT / 'logic/team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    start = struct.unpack_from(f'<{count}I', header, 48).index(18) * 352
    team = (BUILT / 'logic/team.pkb').read_bytes()[start:start+352]
    assert team[:32].rstrip(b'\0').decode('cp932') == 'ゾディアックス'
    assert struct.unpack_from('<6H', team, 32) == (18, 28, 104, 185, 0, 574)
    assert struct.unpack_from('<3H', team, 48) == (570, 571, 201)
    board = packed('logic/PracticeGame10F.dat').read_bytes()
    assert NODE.unpack_from(board, 27 * NODE.size)[5] == 574
    banners = (BUILT / 'pic3d/mbd_s.pkh').read_bytes()
    assert zlib.crc32(b'mbd_s574r.pac_') in {row[0] for row in struct.iter_unpack('<4I', banners)}
    games = (BUILT / 'logic/games.dat').read_bytes()
    story, practice, rematch = (games[i*48:i*48+46] for i in (8, 77, 718))
    assert struct.unpack_from('<HBB', story) == (18, 1, 11)
    assert struct.unpack_from('<HBB', rematch) == (687, 1, 99)
    assert rematch[4:10] == story[4:10] and rematch[14:20] == story[14:20]
    assert rematch[10:12] == practice[10:12] and rematch[20:24] == practice[20:24]
    assert rematch[24:] == story[24:]
    assert struct.unpack_from('<H4xH', story, 12) == (6, 32)
    assert struct.unpack_from('<H4xH', rematch, 12) == (511, 32)
    bonuses = (BUILT / 'logic/clbonus.dat').read_bytes()
    assert bonuses[6*24:6*24+16] == bonuses[511*24:511*24+16]
    assert struct.unpack_from('<3H3B', bonuses, 6*24+10) == (537, 570, 492, 100, 100, 100)
    assert struct.unpack_from('<6B', bonuses, 511*24+16) == (25, 20, 10, 0, 15, 0)


def test_rewards():
    game = GameData()
    games = (BUILT / 'logic/games.dat').read_bytes()
    assert games[712*48+3] == games[23*48+3] == 34
    for retired in (700, 702, 704):
        assert games[retired*48:retired*48+46] == games[699*48:699*48+46]
    for match in (21, 27, 90, 431, 705):
        assert struct.unpack_from('<H', games, match*48+18) == (40,)
    for match in (64, 65, 715):
        assert struct.unpack_from('<H', games, match*48+18) == (18,)
    bonuses = game.doc('clbonus.json')
    schema = table.parse_schema(bonuses['schema'])
    packed_bonuses = (BUILT / 'logic/clbonus.dat').read_bytes()
    for bonus, prestige, friendship, exp in ((498, 1500, 80, 700), (GHOST_BONUS, 1750, 55, 800),
                                             (494, 2000, 55, 900)):
        assert struct.unpack_from('<IIH', packed_bonuses, bonus*24) == (prestige, friendship, exp)
    for match, bonus, drops, rates in (
        (705, REMATCH_BONUS, [937, 988, 877], [25, 25, 50]),
        (716, 498, [934, 753, 733], [25]*3),
        (717, 497, [935, 441, 427], [25]*3),
        (719, 494, [939, 234, 271], [25]*3),
        (715, GHOST_BONUS, [864, 865, 938], [50, 50, 25]),
    ):
        assert [i for i in range(len(games)//48) if struct.unpack_from('<H', games, i*48+12)[0] == bonus] == [match]
        row = table.decode_record(schema, packed_bonuses, bonus * table.record_size(schema))
        assert row['dropItems'] == drops and row['dropRates'] == rates
        assert row['extraDropRates'] == [0]*3
    items = (BUILT / 'logic/item.dat').read_bytes()
    shirt = ieutil.decrypt_dat(items[937*44:938*44], 44)
    assert shirt[:29].rstrip(b'\0').decode('cp932') == 'シュラウドウェア'
    assert struct.unpack_from('<B8xH', shirt, 29) == (21, WEAR)
    order = list(struct.iter_unpack('<H', packed('logic/itemsortlist.dat').read_bytes()))
    descriptions = (BUILT / 'logic/item.STR').read_bytes()
    for entry in game.doc('item.str.json')['entries']:
        start = entry['slot'] * 32
        assert descriptions[start:].split(b'\0', 1)[0] == entry['text'].encode('cp932')
    assert [i for i in range(len(games)//48) if struct.unpack_from('<H', games, i*48+12)[0] == STORY_BONUS] == [712]
    drops = [table.decode_record(schema, packed_bonuses, i) for i in range(0, len(packed_bonuses), 24)]
    chest_items = []
    for board in (BUILT / 'logic').glob('PracticeGame*F.dat'):
        for node in NODE.iter_unpack(board.read_bytes()):
            if (node[0] & 255) == 2:
                chest_items.extend((node[5], int.from_bytes(node[6][-2:], 'little')))
            if (node[0] & 255) not in (1, 3):
                continue
            match = node[8]
            bonus, = struct.unpack_from('<H', games, match*48+12)
            reward = drops[bonus]
            for item, base in zip(reward['dropItems'], reward['dropRates']):
                if item:
                    assert 0 < base < 100, (board, match, item, base)
    shops = list(struct.iter_unpack('<32H', packed('logic/shop.dat').read_bytes()))
    for book in (861, 873):
        assert chest_items.count(book) == 1
        assert all(book not in row['dropItems'] for row in drops)
        assert all(book not in shop for shop in shops)
    assert [i for i, row in enumerate(drops) if RAION_MANUAL in row['dropItems']] == [STORY_BONUS, REMATCH_BONUS]
    assert drops[STORY_BONUS]['dropItems'] == [RAION_MANUAL, 0, 0]
    assert drops[STORY_BONUS]['dropRates'] == [100, 0, 0]
    assert drops[STORY_BONUS]['extraDropRates'] == [0]*3
    for item in (857, 858, 859):
        assert (item,) not in order and not any(item in row['dropItems'] for row in drops)
        assert not any(ieutil.decrypt_dat(items[item*44:(item+1)*44], 44)[:42])
        assert not game.doc('item.str.json')['entries'][item]['text']
    manuals = [struct.unpack_from('<BH', ieutil.decrypt_dat(items[i:i+44], 44), 29)
               for i in range(0, len(items), 44)]
    assert not set(manuals).intersection({(15, 473), (15, 486), (15, 487)})
    assert manuals.count((15, 468)) == 1
    assert manuals.count((15, 83)) == 1
    commands = (BUILT / 'logic/command.dat').read_bytes()
    assert commands[83*36+6] == 115
    skill_text, = struct.unpack_from('<H', commands, 83*36+26)
    book_text = game.doc('item.str.json')['entries'][873]['slot']
    text = '対決と技＋１５％\nＧＰ消費３割増'.encode('cp932').ljust(32, b'\0')
    assert descriptions[book_text*32:(book_text+1)*32] == text
    assert (BUILT / 'logic/command.STR').read_bytes()[skill_text*32:(skill_text+1)*32] == text
    for item, move, icon in ((RAION_MANUAL, 468, 0xa3f),
                             (860, 474, 0xa3e), (861, 475, 0xa3d), (864, 496, 0xa3d),
                             (865, 467, 0xa3d), (866, 495, 0xa40)):
        record = ieutil.decrypt_dat(items[item*44:(item+1)*44], 44)
        assert struct.unpack_from('<BH2xH', record, 29) == (15, move, icon)
        assert record[:29].rstrip(b'\0').decode('cp932') == game.load_commands()[move]['name']
        assert order.count((item,)) == 1
    route = packed('logic/PracticeGame10F.dat').read_bytes()
    for slot, prizes, links in ((24, (860, 0), (28, 31)), (25, (861, 0), (26, 21)), (21, (0, 873), (25, -1))):
        entry = NODE.unpack_from(route, slot * NODE.size)
        assert entry[:2] == (2, slot) and entry[9:11] == links
        assert struct.unpack_from('<H24xH', route, slot * NODE.size + 10) == prizes


def test_gear():
    items = (BUILT / 'logic/item.dat').read_bytes()
    order = list(struct.iter_unpack('<H', packed('logic/itemsortlist.dat').read_bytes()))
    stats = packed('logic/i_detail.dat').read_bytes()
    for item, ogre, name, category, effect, stat, visual in (
        (988, 619, 'シュラウドスパイク', 22, 252, 4, 107),
        (989, 628, 'シュラウドグローブ', 23, 62, 6, 73),
    ):
        record = ieutil.decrypt_dat(items[item*44:(item+1)*44], 44)
        original = ieutil.decrypt_dat(items[ogre*44:(ogre+1)*44], 44)
        assert record[:29].rstrip(b'\0').decode('cp932') == name
        assert record[29:38] == original[29:38]
        assert struct.unpack_from('<BH6xH', record, 29) == (category, 0x4000 | effect, visual)
        assert stats[effect*16+stat] == 18 and order.count((item,)) == 1
    shoes = list(struct.iter_unpack('<BB2x2H', (BUILT / 'logic/shoesinfo.dat').read_bytes()))
    gloves = list(struct.iter_unpack('<10H', (BUILT / 'logic/gloveinfo.dat').read_bytes()))
    assert shoes[107][:2] == (0, 21) and shoes[107][2:] != shoes[28][2:]
    assert gloves[73][0] != gloves[18][0] and gloves[73][2:] != gloves[18][2:]
    for pack in ('pbs', 'pss'):
        path = BUILT / 'model/char' / pack
        models = dict(read_archive(path.with_suffix('.pkb'), path.with_suffix('.pkh')))
        for body in (0, 100, 200):
            ogre, shroud = models[body+17], models[body+21]
            assert ogre[:-32] == shroud[:-32] and ogre[-32:] != shroud[-32:]


def test_england_drops():
    games = (BUILT / 'logic/games.dat').read_bytes()
    assert [i for i in range(len(games)//48) if struct.unpack_from('<H', games, i*48+12)[0] == 510] == [703]
    schema = table.parse_schema(GameData().doc('clbonus.json')['schema'])
    bonus = table.decode_record(schema, (BUILT / 'logic/clbonus.dat').read_bytes(), 510 * table.record_size(schema))
    assert bonus['dropItems'] == [969, 995, 970]
    assert bonus['dropRates'] == [25, 20, 25] and bonus['extraDropRates'] == [0, 15, 0]
    items = (BUILT / 'logic/item.dat').read_bytes()
    order = [n for n, in struct.iter_unpack('<H', packed('logic/itemsortlist.dat').read_bytes())]
    for number, name, wear in ((969, 'サウサンプトンウェア', 565), (970, 'イングランドウェア', ENGLAND_WEAR)):
        record = ieutil.decrypt_dat(items[number*44:(number+1)*44], 44)
        assert record[:29].rstrip(b'\0').decode('cp932') == name
        assert struct.unpack_from('<B8xH', record, 29) == (21, wear)
        assert order.count(number) == 1
    assert order.index(970) == order.index(969)+1


def test_lettering():
    for team, plates in ((TEAM, NAME_TILES), (668, GREAT_VALLEY_TILES)):
        for kind, tiles in plates.items():
            sprite = source_label(kind, team)
            target = sprite.convert('RGB')
            background = {'po_s': (13, 14), 'pkup_t': (2,)}.get(kind, (0,))
            ink = {'pkup_t': 4, 'gmdn_s': 14}.get(kind, 15)
            lettering = {}
            for donor, left, top, right, bottom, x in tiles:
                tile = source_label(kind, donor).crop((left, top, right, bottom))
                expected = tile.convert('RGB')
                for pos, color in enumerate(tile.tobytes()):
                    if color in background:
                        continue
                    point = (pos % tile.width, pos // tile.width)
                    dest = (x + point[0], top + point[1])
                    if color == ink:
                        assert sprite.getpixel(dest) == ink, (team, kind, donor, dest)
                    lettering[dest] = expected.getpixel(point)
            for left, top, right, bottom, color in OUTLINES.get((team, kind), ()):
                assert color != ink
                for y in range(top, bottom):
                    for x in range(left, right):
                        assert sprite.getpixel((x, y)) == color
                        lettering.pop((x, y), None)
            for point, color in lettering.items():
                assert target.getpixel(point) == color, (team, kind, point)
            if kind == 'po_s':
                strip = source_label(kind, 101)
                for y in range(8, 24):
                    for x in range(56, 200):
                        if 64 <= x < 96 or (x, y) in lettering:
                            continue
                        original = strip.getpixel((x, y))
                        if original in background:
                            assert sprite.getpixel((x, y)) == original, (team, x, y)


def test_valley_badge():
    badge = source_label('mgu_tu', 668)
    assert badge.size == (32, 32)
    pickup = source_label('pkup_e', 668)
    assert pickup.crop((4, 4, 36, 36)).tobytes() == badge.tobytes()
    assert pickup.getpalette() == badge.getpalette()
    banner = source_label('po_s', 668)
    for y in range(32):
        for x in range(32):
            pixel = badge.getpixel((x, y))
            assert pixel == badge.getpixel((31-x, y))
            if pixel == 1:
                assert banner.getpixel((64+x, y)) == 1
            elif not pixel:
                assert max(badge.crop((x-1, y-1, x+2, y+2)).tobytes()) <= 1


def test_art():
    for kind in ('po_e', 'pkup_e', 'mgu_tu', 'po_t', 'po_n', 'po_s', 'gmdn_s', 'mgu_td', 'pkup_t'):
        root = BUILT / 'pic2d/team'
        items = dict(read_archive(root / (kind + '.pkb'), root / (kind + '.pkh')))
        for team in (TEAM, ENGLAND, ENGLAND_AWAY, SHROUD_AWAY, 574):
            assert items[team] == (root / kind / f'{kind}{team:08}.pac').read_bytes()
        assert items[668] == (root / kind / f'{kind}00000668.pac').read_bytes()
    for code, start in ((53, WEAR), (54, ENGLAND_WEAR)):
        check_kit(code, start)


def check_kit(number, start, portrait_sources=(5101, 5102)):
    palettes = portrait_palettes()
    minis = sprites('ppb')
    wear = GameData().doc('wearset.json')['entries']
    for folder, kind, pattern in (('model/char', 'ptb', f'ptb00{number}*.nsbtx'), ('face2d', 'fab', f'fab{number}*.png')):
        path = BUILT / folder / kind
        files = dict(read_archive(path.with_suffix('.pkb'), path.with_suffix('.pkh')))
        sources = list((DATA / folder / kind).glob(pattern))
        assert len(sources) == (4 if kind == 'ptb' else 14)
        for source in sources:
            expected = source if kind == 'ptb' else path / (source.stem + '.pac')
            assert files[int(source.stem[3:])] == expected.read_bytes()
    for i in range(4):
        code = number*100 + 1 + i
        row = wear[start+i]
        assert row['teamNo'] * 100 + row['param9'] == row['palette'] == row['param6'] == code
        assert row['type'] == 1+i%2
        assert indices(texture(code), 'sch00') != indices(texture(5101+i), 'sch00')
        mini = minis[zlib.crc32(f'ppb{code}.plt'.encode())]
        assert struct.unpack_from('<11H', mini, 4) == sprite_palette(code)
        if i < 2:
            check_portraits(portrait_sources[i], code, palettes[code])


def test_england():
    game = GameData()
    teams = {row['code']: row for row in game.load_teams()}
    assert (ROOT / 'src/playscreen/EnglandNames.inc').read_text() == england_names()
    assert len(set(ENGLAND_SCOUTS)) == 16
    assert not set(ENGLAND_SCOUTS).intersection(m['unitNo'] for m in teams[50]['members'])
    positions = {p['unitNo']: p['position'] for p in game.load_players()}
    assert [positions[i] for i in ENGLAND_SCOUTS[:11]] == [1] + [2]*4 + [3]*4 + [4]*2
    header = (BUILT / 'logic/team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    keys = struct.unpack_from(f'<{count}I', header, 48)
    packed_teams = (BUILT / 'logic/team.pkb').read_bytes()
    for team in (TEAM, SHROUD_AWAY):
        assert struct.unpack_from('<3H', packed_teams, keys.index(team)*352+48) == (988, 988, 989)
    for team in (ENGLAND, ENGLAND_AWAY, SHROUD_AWAY):
        start = keys.index(team)*352
        squad = teams[team]
        assert struct.unpack_from('<H4xH6xH', packed_teams, start+32) == (
            team, squad['wearNo'], squad['captainUnitNo'])
        assert tuple(struct.unpack_from('<H', packed_teams, start+64+8*i)[0] for i in range(16)) == (
            ROSTER if team == SHROUD_AWAY else ENGLAND_SCOUTS)
        assert all(m['levelOffset'] == 0 for m in squad['members'])
    assert teams[ENGLAND]['name'] == 'イングランド'
    assert {2912, 2913, 3668, 3689, 3690, 3862, 2776} <= set(ENGLAND_SCOUTS[:11])
    assert not {2908, 2909, 2538, 2744, 3823}.intersection(ENGLAND_SCOUTS)
    assert tuple(m['unitNo'] for m in teams[ENGLAND]['members'][:16]) == ENGLAND_SCOUTS
    wear = game.doc('wearset.json')['entries']
    for team, away in ((ENGLAND, ENGLAND_AWAY), (TEAM, SHROUD_AWAY)):
        assert teams[away]['members'] == teams[team]['members']
        assert teams[away]['wearNo'] == teams[team]['wearNo'] + 2
        for entry, expected in ((team, [1, 2]), (away, [3, 4])):
            start = teams[entry]['wearNo']
            assert [row['kind'] for row in wear[start:start+2]] == expected
        for kind in ('po_e', 'mgu_tu', 'pkup_e'):
            original = source_label(kind, team)
            alternate = source_label(kind, away)
            assert list(map(bool, original.tobytes())) == list(map(bool, alternate.tobytes()))
            assert original.getpalette() != alternate.getpalette()
    for code in (5401, 5403):
        assert indices(texture(code), 'uni00') != indices(texture(5101), 'uni00')
    for code in range(5401, 5405):
        kit = texture(code)
        template = texture(5101 if code % 2 else 5102)
        for name in ('socks00_pl', 'uni01_pl'):
            start = kit['palData'] + kit['palettes'][name]
            original = template['palData'] + template['palettes'][name]
            offset = 0 if name == 'uni01_pl' and code % 2 else 16
            assert kit['data'][start+offset:start+32] == template['data'][original+offset:original+32]
    for kind, tiles in TILES.items():
        ink = {'pkup_t': 4, 'gmdn_s': 14}.get(kind, 15)
        expected = set()
        for donor, left, top, right, bottom, x in tiles:
            original = source_label(kind, donor)
            expected.update((x+col-left, y) for col in range(left, right) for y in range(top, bottom)
                            if original.getpixel((col, y)) == ink)
        for team in (ENGLAND, ENGLAND_AWAY):
            image = source_label(kind, team)
            actual = {(x, y) for x in range(image.width) for y in range(2 if kind == 'pkup_t' else 0, image.height)
                      if image.getpixel((x, y)) == ink}
            assert actual == expected, (kind, actual ^ expected)


def test_scouts():
    events, messages = archive('eve'), archive('evet')
    assert ROUTE_QUESTION.encode('cp932') in messages[PRINCIPAL]
    scene = events[PRINCIPAL], messages[PRINCIPAL]
    assert route_choice(*scene) == scene
    student = events[RAIMON_STUDENT], messages[RAIMON_STUDENT]
    assert gate_route(*student, scene[0]) == (*student, scene[0])
    assert STUDENT_QUESTION.encode('cp932') in student[1]
    assert any(i.op == 0x3058 and i.args[:2] == [(1, 1565), (1, 9)] for i in ssd.parse(events[35020740], False))
    assert any(i.op == 0x3003 and i.args == [(1, 1), (1, PRINCIPAL), (1, 4131)]
               for i in ssd.parse(student[0], False))
    assert sum(i.op == 0x2024 for i in ssd.parse(scene[0], False)) >= 2
    instructions = ssd.parse(scene[0], False)
    assert any(i.op == 0x7001 and i.args[0][1] == 65599 and i.args[1][1] == TEAM for i in instructions)
    tiers = packed('logic/ScoutData.dat').read_bytes()
    assert struct.unpack_from('<HH', tiers, 2 + 202*4) == (34, 100)
    index = packed('logic/usearch.dat').read_bytes()
    rows = {struct.unpack_from('<H', index, i+36)[0]: index[i:i+44] for i in range(0, len(index), 44)}
    teams = {t['code']: {m['unitNo'] for m in t['members']} for t in GameData().load_teams()}
    for unit, (source, team), (name, reading) in zip(SHROUD, SHROUD_ENCOUNTERS, SHROUD_NAMES, strict=True):
        row = rows[unit]
        assert row[:34] == struct.pack('<16s18s', name.encode('cp932'), reading.encode('cp932'))
        assert row[38] == 201 and row[40] == rows[source][40] and row[42:] == b'\1\2'
        assert messages[SCOUT_EVENT + unit] == messages[SCOUT_EVENT + source]
        scout = ssd.parse(events[SCOUT_EVENT + unit], False)
        assert any(i.args[:2] == [(1, 332), (1, team)] for i in scout) and unit in teams[team]
        assert any(i.args[:3] == [(5, 65551), (1, 5), (5, 65552)] for i in scout)


if __name__ == '__main__':
    test_route()
    test_constellations()
    test_rewards()
    test_gear()
    test_england_drops()
    test_lettering()
    test_valley_badge()
    test_art()
    test_england()
    test_scouts()
    print('Shroud Academy checks passed')
