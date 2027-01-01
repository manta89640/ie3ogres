"""Check the installed Great Valley data and packed files after make mod."""
import mmap
import struct
import zlib
from itertools import combinations

from great_valley import (BARUTEMI, DATA, JACKET, LEARN, MANUALS, PROFILES, ROOT, ROSTER_SLOTS, SALEM,
                          SPRITE_SET, STATS, TEAM, TOWN_SET, UNITS, WEAR, YOROI, GameData, colors, ieutil,
                          sprite_palette, table)
from gv_tryouts import OORU
from gv_jacket import JACKET_CODE, WALK, jacket_sprite
from great_valley_story import (EVENTS, KINGDOM, TEAM_SELECTION, call, encode, expr, free_lineup,
                                functions, set_starting_lineup, story, ssd, text, use_field_players)
from great_v import DOT_PRISON, FORMATION, ITEM, NAME, RECORD, SLOT, WILD_PARK, formation_record
from record_great_valley import jobs
from test_save import stat_at
from actscript.build import load_compression


def check_players(game):
    assert (SALEM, BARUTEMI) == (686, 954)
    players = {p['unitNo']: p for p in game.load_players()}
    commands = game.load_commands()
    curves = game.doc('status_up.json')['entries']
    positions = [1] + [2]*3 + [3]*4 + [4]*3 + [2, 4, 4, 2, 4, 4, 1]
    growth = {410: [], 435: [], 455: []}
    for n, (unit, expected, profile) in enumerate(zip(UNITS, LEARN, PROFILES, strict=True), 1):
        player = players[unit]
        actual = tuple(player[f'learn{i}{field}'] for i in range(4) for field in ('Command', 'Level'))
        assert actual == expected and player['defaultWearNo'] == JACKET, unit
        assert player['position'] == positions[n-1]
        assert player['element'] == '風林火山'.index('火林山風風林山風林火山林風山林火林林'[n-1])+1
        total = 410 if n in (2, 4, 6) else 455 if n >= 12 and n != 14 else 435
        if n == 12:
            assert (player['defenseLv1'], player['defenseLv99']) == (27, 80)
            assert (player['luckLv1'], player['luckLv99']) == (24, 55)
        if n == 14:
            assert (player["shootLv1"], player["shootLv99"]) == (33, 79)
        if n == 17:
            assert player['shootLv99'] == 80
        if n == 18:
            assert player['defenseLv99'] == 82
        assert sum(player[s+'Lv99'] for s in STATS) == total
        assert player['statTotalCap'] == (455 if unit in (SALEM, BARUTEMI) else total + 20)
        gp, tp, *stats = profile[3:]
        assert (player['tpLv1'], player['tpLv99']) == tp and player['tpCurve'] == 1, unit
        for key, maximum in zip(('gp', 'tp', *STATS), (gp, tp[1], *stats), strict=True):
            assert 0 < player[key+'Lv1'] < player[key+'Lv99'] == maximum
            curve = curves[player[key+'Curve']]['curve']
            assert curve[0] == 0 and curve[98] == 100
        growth[total].append([sum(stat_at(player, key, level, curves) for key in STATS) for level in range(1, 100)])
        for command, level in zip(actual[::2], actual[1::2]):
            assert commands[command]['tpCost'] <= stat_at(player, 'tp', level, curves)
    for medium, high, top in zip(*(zip(*tier) for tier in growth.values())):
        assert max(medium) < min(high) and max(high) < min(top)
    team, = (t for t in game.load_teams() if t['code'] == TEAM)
    assert team['name'] == 'グレイトヴァリー' and team['wearNo'] == WEAR
    assert team["captainUnitNo"] == YOROI
    assert tuple(m['unitNo'] for m in team['members'][:18]) == UNITS
    assert team['fmtNormal'] == 50
    assert tuple(m['rosterSlot'] for m in team['members'][:16]) == ROSTER_SLOTS
    assert [m['uniformNo'] for m in team['members'][:18]] == list(range(1, 19))


def check_items(game):
    doc = game.doc('item.json')
    for item, command in MANUALS.items():
        data = bytearray()
        table.encode_record(table.parse_schema(doc['schema']), doc['entries'][item], data)
        record = ieutil.decrypt_dat(data, 44)
        assert struct.unpack_from('<BH', record, 29) == (15, command)
    bonus = game.doc('clbonus.json')['entries'][14]
    assert bonus['dropItems'] == [959, 979, 502]
    assert bonus['dropRates'] == [100]*3 and bonus['extraDropRates'] == [0, 15, 0]
    games = (ROOT/'build/files/data_iz/logic/games.dat').read_bytes()
    assert struct.unpack_from('<H10xH', games, 24*48) == (55, 14)


def check_formation():
    logic = ROOT/'build/files/data_iz/logic'
    item = (logic/'item.dat').read_bytes()[ITEM*44:(ITEM+1)*44]
    item = ieutil.decrypt_dat(item, 44)
    assert item[:29].rstrip(b'\0').decode('cp932') == NAME
    assert struct.unpack_from('<B8xH', item, 29) == (14, FORMATION)
    header = (logic/'fmt.pkh').read_bytes()
    data = (logic/'fmt.pkb').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    keys = struct.unpack_from(f'<{count}I', header, 48)
    assert list(keys) == sorted(set(keys)) and len(data) == count*RECORD
    assert struct.unpack_from('<H', header, 16) == (len(header),)
    source, start = (keys.index(key)*RECORD for key in (DOT_PRISON, FORMATION))
    formation = data[start:start+RECORD]
    assert formation == formation_record(data[source:source+RECORD])

    def check_shape(points):
        x, y = zip(*points)
        assert x[4] <= x[8] < x[1] < x[6] < x[0] == x[2] == x[9] < x[7] < x[3] < x[10] <= x[5]
        assert x[6] + x[7] == 2*x[0]
        assert y[0] > y[2] > y[1] == y[3] > y[4] == y[5] > y[7]
        assert y[1] > y[6] > y[7] > y[8] == y[9] == y[10]

    for phase in (0, 1, 2, 3, 10, 11, 12, 13):
        check_shape([struct.unpack_from('<ii', formation, 72+i*SLOT+phase*8) for i in range(11)])

    def check_spacing(points, width, height):
        for (x, y), (other_x, other_y) in combinations(points, 2):
            assert abs(x - other_x) >= width or abs(y - other_y) >= height, (x, y, other_x, other_y)

    menu = (logic/'fmtsm.dat').read_bytes()[FORMATION*96:(FORMATION+1)*96]
    icons = list(struct.iter_unpack('BB', menu[:22]))
    check_shape(icons)
    check_spacing(icons, 20, 28)
    assert icons[4][0] < icons[8][0] and icons[5][0] > icons[10][0]
    assert icons[6][1] < icons[4][1] and menu[5] - menu[3] <= 3
    assert set(menu[32:]) == set(range(1, 17))
    previews = (logic/'pintro.dat').read_bytes()
    intro = previews[FORMATION*96:(FORMATION+1)*96]
    wild_park = previews[WILD_PARK*96:(WILD_PARK+1)*96]
    entries = list(struct.iter_unpack('<BBBbbBB', intro[:77]))
    assert [row[0] for row in entries] == list(range(1, 12))
    assert [row[-1] for row in entries] == [1, 2, 3, 4, 5, 6, 1, 2, 3, 4, 5]
    assert all(intro[i+1:i+3] == wild_park[i+1:i+3] for i in range(0, 42, 7))
    previous_start = previous_end = 0
    for role, x, y, dx, dy, end, _ in entries:
        if role in (2, 5, 7, 9):
            assert dx > 0
        if role in (4, 6, 8, 11):
            assert dx < 0
        rows = 21 if role <= 6 else 24
        start = next(frame for frame in range(end + 1)
                     if -8 < x - dx * (end - frame) < 32 and -8 < y - dy * (end - frame) < rows)
        assert start > previous_start and end > previous_end, role
        previous_start, previous_end = start, end
    assert intro[84:] == wild_park[84:] == bytes(12)
    assert sorted(intro[:84:7]) == list(range(12))
    slots = {}
    for start, rows in ((0, 21), (42, 24)):
        labels = []
        for i in range(start, start + 42, 7):
            role, x, y = intro[i:i+3]
            if role:
                assert (role <= 6) == (start == 0)
                dx, dy = (0, 0) if start else struct.unpack_from('bb', intro, 84 + (i//7)*2)
                assert x + 8 <= 32 and y + 8 <= rows
                assert 0 <= x + dx <= 24 and 0 <= y + 7 + dy <= rows - 2
                labels.append((x + dx, y + 7 + dy))
                slots[role] = (x, y + (24 if start == 0 else 0))
        check_spacing(labels, 8, 2)
        if start:
            check_spacing([slots[i] for i in range(7, 12)], 8, 9)
    assert [slots[i] for i in range(7, 12)] == [(8,14), (16,9), (2,0), (12,0), (22,0)]


def check_field_players(matches):
    selection = {OORU:1, 2570:3, 3784:8, 3749:9, 460:11}
    for match, roles in ((3, selection), (17, {1:1, 10:11})):
        data = matches[34010000 + match]
        tree = text.tree_from_insts(ssd.parse(data, False))
        seen = set()
        for _, fn, b in functions(tree):
            if not 0x1003 <= fn <= 0x10FF:
                continue
            body = tree[b]['block']
            locals_by_unit = {}
            for j in range(0, len(body), 3):
                node = body[j]
                if node.get('op') != 0x7001 or node['args'][0] != {'ptr':f'L{j//3}'}:
                    break
                local, unit = node['args'][0]['ptr'], node['args'][1]['int']
                assert body[j+1] == call(0x6008, expr(0x7004, expr(0x4041, unit), 1))
                assert body[j+2] == {'block':[call(0x7001, {'ptr':local}, expr(0x406A, 1, roles[unit]))]}
                locals_by_unit[unit] = {'var':local}
                seen.add(unit)
            if match == 17 and fn == 0x1026:
                forward = locals_by_unit[10]
                assert call(0x310D, forward, 270, 2) in body
                assert call(0x4060, forward) in body
                assert call(0x7001, {'ptr':'G22'}, forward) in body
                assert call(0x40B8, 54) in body
        assert seen == roles.keys()
        use_field_players(tree, match)
        assert encode(tree) == data


def check_scripts():
    def archive(name):
        return dict(story.read_archive(DATA/'script'/(name+'.pkb'), DATA/'script'/(name+'.pkh')))

    events, matches = archive('eve'), archive('mch')
    check_field_players(matches)
    for scripts in (events, matches):
        assert not any('強制コマンド'.encode('cp932') in data for data in scripts.values())
    chapter = text.tree_from_insts(ssd.parse(events[story.CHAPTER_1], False))
    opening, = (node['block'] for node in chapter if call(0x7001, {'ptr': 'G7'}, 35080000) in node.get('block', []))
    assert [n for n in opening if n.get('op') in (0x201B, 0x202F, 0x4019, 0x403E, 0x40F3)] == [
        call(0x201B, 10010), call(0x202F, 1, {'str': 'atdn_02'}, 0), call(0x202F, 1, {'str': 'mpd_m00'}, 0),
        call(0x4019, {'str': 'mr88b41'}), call(0x403E, 2470, 5, 10, 0, 1, 1), call(0x40F3, 501, 1)]
    assert call(0x40D3, 1) in opening and call(0x40CD, 2470, 1) in opening
    selection = ssd.parse(events[TEAM_SELECTION], False)
    setup = text.tree_from_insts(selection)
    free_lineup(setup, TEAM_SELECTION)
    set_starting_lineup(setup)
    assert encode(setup) == events[TEAM_SELECTION]
    lineup = UNITS[:11]
    slots = [(i.args[0][1], i.args[1][1]) for i in selection if i.op == 0x4073]
    assert slots == list(zip(lineup, ROSTER_SLOTS[:11], strict=True))
    assert ssd.Inst(0x40F4, 1, [(1, YOROI)]) in selection
    assert ssd.Inst(0x40F3, 1, [(1, TEAM), (1, 1)]) in selection
    recruits = [i.args[0][1] for code in (32010100, 32010200, TEAM_SELECTION)
                for i in ssd.parse(events[code], False) if i.op == 0x403E]
    assert sorted(recruits) == sorted(lineup)
    for code in (32011000, 32011800, 32011850, 32041600, 32070100):
        for inst in ssd.parse(events[code], False):
            assert inst.op not in (0x403F, 0x4129, 0x412A), (code, inst)
            if inst.op in (0x40D1, 0x4073) and inst.args[0][0] == 1:
                allowed = UNITS[:16] if code == 32041600 and inst.op == 0x40D1 else lineup
                assert inst.args[0][1] in allowed, (code, inst)
            if inst.op == (0x203A if code == 32041600 else 0x203B) and code in (32041600, 32070100):
                assert inst.args[0][0] != 1 or inst.args[0][1] not in (11, 31, 2338), (code, inst)
    assert [i.args for i in selection if i.op == 0x412E] == [[(1, FORMATION)]]
    for item in (ITEM, 968):
        assert selection.count(ssd.Inst(0x404B, 1, [(1, item)])) == 1
    assert not any(i.op == 0x404B for i in ssd.parse(events[KINGDOM], False))
    tactics = {6: [(2, 2), (1, 19)], 9: [(2, 5), (1, 1)], 10: [(2, 4), (2, 6), (1, 3)]}
    shots = {6: [905202, 905302], 9: [900401], 10: [905203, 905205], 11: [905209]}
    for match, code in EVENTS.items():
        scene = ssd.parse(matches[34010000 + match], False)
        assert not any(i.op in (0x403E, 0x403F, 0x4059, 0x406F, 0x40CD, 0x40D7) for i in scene)
        tree = text.tree_from_insts(scene)
        kickoff, = (tree[b]['block'] for i, fn, b in functions(tree) if fn == 0x1003 and b == i + 1)
        timers = [(tree[i+1], tree[b]['block']) for i, fn, b in functions(tree) if fn == 0x1026]
        assert kickoff.count(call(0x4067, 0)) == int(match != 15)
        assert len(timers) == {6: 3, 7: 2, 9: 2, 10: 2, 11: 1, 12: 1, 15: 0}[match]
        for j, (guard, body) in enumerate(timers):
            assert guard == call(0x6012, expr(0x7003, {'var': 'F3'}, j))
            assert call(0x7001, {'ptr': 'F3'}, j + 1) in body
        scheduled = [n for _, body in timers for n in body if n.get('op') == 0x4067]
        assert scheduled == {6: [call(0x4067, 0)], 7: [call(0x4067, 20)], 9: [call(0x4067, 0)]}.get(match, [])
        if match in (6, 10):
            restart, = (tree[b]['block'] for i, fn, b in functions(tree) if fn == 0x1005 and b == i + 1)
            assert restart == [call(0x7001, {'ptr': 'F3'}, len(timers) - 1), call(0x4067, 0)]
        field_ops = {0x3101, 0x310D, 0x310E, 0x4060, 0x40AD, 0x40F7, 0x4103, 0x4104, 0x4116}
        for inst in scene:
            if inst.op in field_ops and inst.args[0][0] == ssd.T_INT:
                assert inst.args[0][1] <= 0, (match, inst)
        actions = [n for _, body in timers for n in body]
        expected = tactics.get(match, [])
        starts = [j for j, n in enumerate(actions) if n.get('op') == 0x309E]
        for start, (side, number) in zip(starts, expected, strict=True):
            assert actions[start]['args'] == call(0x309E, side, number)['args']
            assert actions[start]['wait'] == int(match != 6)
            assert actions[start+1:start+3] == [call(0x3003, 3, expr(0x40EF, number), 4097), call(0x309F)]
        assert [n for n in actions if n.get('op') == 0x404B] == [
            call(0x404B, 880 + number) for side, number in expected if side == 1]
        for shot in shots.get(match, []):
            assert actions.count(call(0x3003, 3, shot, 4097)) == 1
        assert [i.args[0][1] for i in scene if i.op == 0x404E] == ([2] if match in (6, 9, 11) else [])
        tree = text.tree_from_insts(ssd.parse(events[code], False))
        win, = (tree[body]['block'] for i, fn, body in functions(tree) if fn == 4115 and body == i+2
                and expr(0x7003, {'var':'G9'}, 1) in tree[i+1]['args'])
        for movie in {7:(23,), 9:(26,27), 12:(40,)}.get(match, ()):
            assert win.count(call(0x40B8, movie)) == 1
        assert not any(n.get('op') == 0x4059 for n in win)


def check_sprite_crests(body, code, keeper):
    header, tiles = struct.unpack_from('<I4xI', body, 4)
    cells, = struct.unpack_from('<I', body, header+4)
    badge = (6, 4) if keeper else (12, 11)
    frames = list(range(40))
    if code % 100 == 50:
        frames.extend(range(40, 50))
    else:
        frames.extend((53, 54))
    for frame in frames:
        cell, = struct.unpack_from('<I', body, header+cells+4+frame*4)
        width_shift, height_shift, offset = struct.unpack_from('<HHI', body, header+cell+20)
        width, height = 8 << width_shift, 8 << height_shift
        start = tiles + offset
        data = body[start:start + width*height//2]
        pixels = [color for pair in data for color in (pair & 15, pair >> 4)]
        crests = sum(pair == badge for pair in zip(pixels, pixels[width:]))
        visible = frame < 12 or 20 <= frame < 32 or 40 <= frame < 46 or frame == 53
        assert crests == int(visible and code % 100 != 50), (code, frame, crests)


def check_sprites(game):
    def archive(name):
        path = DATA / 'spr/char' / name
        payload = path.with_suffix('.pkb').read_bytes()
        rows = list(struct.iter_unpack('<4I', path.with_suffix('.pkh').read_bytes()))
        keys = [row[0] for row in rows]
        assert keys == sorted(set(keys))
        return {key: payload[offset:offset+size] for key, offset, size, _ in rows}

    bodies = archive('pcb')
    lz_uncompress = load_compression().lz_uncompress
    palettes = archive('ppb')

    def body(code):
        key = zlib.crc32(f'pcb{code:08}.pac_'.encode())
        return lz_uncompress(bodies[key])

    def palette(code):
        key = zlib.crc32(f'ppb{code:04}.plt'.encode())
        return struct.unpack('<16H', palettes[key])

    def silhouette(tiles):
        return [(bool(pair & 15), bool(pair >> 4)) for pair in tiles]

    for size in (0, 1):
        code = size*10000 + 8250
        stock = body(code)
        jacket = body(TOWN_SET*1000000 + code)
        assert jacket != stock and jacket == jacket_sprite(stock)
        tiles, length = struct.unpack_from('<II', stock, 12)
        assert silhouette(jacket[tiles:tiles+length]) == silhouette(stock[tiles:tiles+length])
    assert palette(JACKET_CODE)[2:13] == struct.unpack('<11H', colors(WALK))

    kits = game.doc('wearset.json')['entries'][WEAR:WEAR+4]
    assert [row['param4'] for row in kits] == [1, 24, 1, 24]
    for variant, row in enumerate(kits, 1):
        assert row['param5'] == TOWN_SET
        assert row['param6'] == 5100 + variant
        kit_colors = palette(row['param6'])
        assert kit_colors[2:13] == sprite_palette(row['param6'])
        assert kit_colors[:2] == palette(variant)[:2] and kit_colors[13:] == palette(variant)[13:]

    for row in kits[:2]:
        for size in (0, 1):
            for mode in (0, 50):
                code = size * 10000 + row['param4'] * 100 + mode
                stock = body(code)
                shared = body(SPRITE_SET * 1000000 + code)
                edited = body(TOWN_SET * 1000000 + code)
                changed = sum(bool(x & 15) + bool(x >> 4) for x in (a ^ b for a, b in zip(shared, edited, strict=True)))
                assert changed == (48 if mode == 50 else 0), (code, changed)
                offset, length = struct.unpack_from('<II', stock, 12)
                end = offset + length
                assert edited[:offset] == stock[:offset] and edited[end:] == stock[end:], code
                assert edited != stock, code
                assert silhouette(edited[offset:end]) == silhouette(stock[offset:end]), code
                check_sprite_crests(edited, code, row['type'] == 2)


def check_technique_banners(game):
    path = ROOT / 'build/files/data_iz/pic3d/mbd_s'
    payload = path.with_suffix('.pkb').read_bytes()
    rows = list(struct.iter_unpack('<4I', path.with_suffix('.pkh').read_bytes()))
    keys = [row[0] for row in rows]
    assert keys == sorted(set(keys))
    decompress = load_compression().lz_uncompress

    def banner(team, side):
        name = f'mbd_s{team:03}{side}.pac_'
        key = zlib.crc32(name.encode())
        assert key in keys, name
        _, offset, size, _ = rows[keys.index(key)]
        return decompress(payload[offset:offset+size])

    for rematch, graphic in ((686, 685), (687, 574)):
        assert banner(rematch, 'r') == banner(graphic, 'r')
    home = banner(1, 'l')
    away = banner(20, 'r')
    opponents = {team['teamNo'] for team in game.load_teams() if team['teamNo'] > TEAM}
    for team in {TEAM, 679} | opponents:
        side = 'r' if team in opponents else 'l'
        reference = away if side == 'r' else home
        data = banner(team, side)
        texture, size, palette = struct.unpack_from('<3I', data, 4)
        assert size == 128 * 64 // 2
        name_start = texture + 45 * 64
        assert data[:name_start] == reference[:name_start], team
        assert data[palette:] == reference[palette:], team
        ink = 10 if side == 'r' else 7
        assert any(ink in (pair & 15, pair >> 4) for pair in data[name_start:palette]), team


def check_build(game):
    built = ROOT/'build/files/data_iz'
    header = (built/'logic/team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    codes = struct.unpack_from(f'<{count}I', header, 48)
    teams = (built/'logic/team.pkb').read_bytes()
    for code in (1, TEAM):
        start = codes.index(code) * 352
        assert teams[start:start+32].rstrip(b'\0').decode('cp932') == 'グレイトヴァリー', code
    with (ROOT/'build/ie3ogre.jp.nds').open('rb') as rom, mmap.mmap(rom.fileno(), 0, access=mmap.ACCESS_READ) as image:
        assert image.find('イナズマジャパン'.encode('cp932')) == -1
    start = codes.index(TEAM) * 352
    assert struct.unpack_from('<HH', teams, start+32) == (TEAM, 50)
    for i, unit in enumerate(UNITS):
        member = struct.unpack_from('<HBB', teams, start+64+i*8)
        assert member == (unit, ROSTER_SLOTS[i] if i < 16 else 0, i+1)
    for path in ('script/eve', 'script/mch', 'face2d/ppu', 'spr/char/ppb', 'spr/char/pcb'):
        for ext in ('.pkb', '.pkh'):
            assert (built/(path+ext)).read_bytes() == (DATA/(path+ext)).read_bytes(), path
    for name in ('games', 'unitstat', 'unitbase', 'wearset', 'clbonus', 'item'):
        doc = game.doc(name+'.json')
        schema = table.parse_schema(doc['schema'])
        raw = bytearray()
        for row in doc['entries']:
            table.encode_record(schema, row, raw)
        assert raw == (built/'logic'/(name+'.dat')).read_bytes(), name
    for folder, name, pattern in [('model/char', 'ptb', 'ptb0051*.nsbtx'), ('face2d', 'fab', 'fab51*.png'),
                                  *[('pic2d/team', key, f'{key}{TEAM:08}.png') for key in ('po_e','mgu_tu','pkup_e')]]:
        pack = dict(story.read_archive(built/folder/(name+'.pkb'), built/folder/(name+'.pkh')))
        sources = list((DATA/folder/name).glob(pattern))
        assert len(sources) == {'fab':21, 'ptb':5}.get(name, 1)
        for path in sources:
            key = int(path.stem[len(name):])
            expected = path if name == 'ptb' else built/folder/name/(path.stem+'.pac')
            assert pack[key] == expected.read_bytes(), path


if __name__ == '__main__':
    game = GameData()
    check_players(game)
    check_scripts()
    check_items(game)
    check_formation()
    check_sprites(game)
    check_technique_banners(game)
    check_build(game)
    assert len(list(jobs())) == 37
    print('Great Valley checks passed')
