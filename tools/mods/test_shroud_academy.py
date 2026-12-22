"""Check the packed Shroud route, opponent, kit and gated name scouting."""
import struct
import zlib

from great_valley import DATA, ROOT, GameData, sprite_palette
from great_valley_recruits import (PRINCIPAL, ROUTE_QUESTION, SCOUT_EVENT, SHROUD,
                                   SHROUD_ENCOUNTERS, SHROUD_NAMES, route_choice)
from shroud_academy import CAPTAIN, KEEPER, MATCHES, NAME, NODE, ROSTER, TEAM, WEAR
from shroud_kit import GREAT_VALLEY_TILES, NAME_TILES, source_label
from skip_prologue import read_archive, ssd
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
    assert titles[330] == 10 and titles[363] == 255
    assert titles[331:363].rstrip(b'\0').decode('cp932') == 'シュラウド対戦ルート'
    route = list(NODE.iter_unpack(packed('logic/PracticeGame10F.dat').read_bytes()))
    stock = list(NODE.iter_unpack(packed('logic/PracticeGame0F.dat').read_bytes()))
    assert len(route) == len(stock) == 34
    assert route[0][9:13] == (21, -1, -1, -1)
    results = list(struct.iter_unpack('<9H', packed('logic/PracticeDataF.dat').read_bytes()))
    games = (BUILT / 'logic/games.dat').read_bytes()
    teams = {row['code']: row for row in GameData().load_teams()}
    for node, (match, _, team, level) in enumerate(MATCHES, 21):
        assert stock[node][0] == 65535
        row = route[node]
        assert row[:2] == (1, node) and row[5] == team
        assert row[6].rstrip(b'\0').decode('cp932') == teams[team]['name']
        assert row[8:13] == (match, node-1 if node > 21 else 0, node+1 if node < 23 else -1, -1, -1)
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


def test_art():
    for kind in ('po_e', 'pkup_e', 'mgu_tu', 'po_t', 'po_n', 'po_s', 'gmdn_s', 'mgu_td', 'pkup_t'):
        root = BUILT / 'pic2d/team'
        items = dict(read_archive(root / (kind + '.pkb'), root / (kind + '.pkh')))
        assert items[TEAM] == (root / kind / f'{kind}{TEAM:08}.pac').read_bytes()
        if kind in GREAT_VALLEY_TILES:
            assert items[668] == (root / kind / f'{kind}00000668.pac').read_bytes()
    palettes = portrait_palettes()
    minis = sprites('ppb')
    wear = GameData().doc('wearset.json')['entries']
    for folder, kind, pattern in (('model/char', 'ptb', 'ptb0053*.nsbtx'), ('face2d', 'fab', 'fab53*.png')):
        path = BUILT / folder / kind
        files = dict(read_archive(path.with_suffix('.pkb'), path.with_suffix('.pkh')))
        sources = list((DATA / folder / kind).glob(pattern))
        assert len(sources) == (4 if kind == 'ptb' else 14)
        for source in sources:
            expected = source if kind == 'ptb' else path / (source.stem + '.pac')
            assert files[int(source.stem[3:])] == expected.read_bytes()
    for i in range(4):
        code = 5301 + i
        row = wear[WEAR+i]
        assert row['teamNo'] * 100 + row['param9'] == row['palette'] == row['param6'] == code
        assert row['type'] == 1+i%2
        assert indices(texture(code), 'sch00') != indices(texture(code-200), 'sch00')
        mini = minis[zlib.crc32(f'ppb{code}.plt'.encode())]
        assert struct.unpack_from('<11H', mini, 4) == sprite_palette(code)
        if i < 2:
            check_portraits(code-200, code, palettes[code])


def test_scouts():
    events, messages = archive('eve'), archive('evet')
    assert ROUTE_QUESTION.encode('cp932') in messages[PRINCIPAL]
    scene = events[PRINCIPAL], messages[PRINCIPAL]
    assert route_choice(*scene) == scene
    instructions = ssd.parse(scene[0], False)
    assert any(i.op == 0x7001 and i.args[0][1] == 65599 and i.args[1][1] == TEAM for i in instructions)
    tiers = packed('logic/ScoutData.dat').read_bytes()
    assert struct.unpack_from('<HH', tiers, 2 + 202*4) == (32, 100)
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
    test_lettering()
    test_art()
    test_scouts()
    print('Shroud Academy checks passed')
