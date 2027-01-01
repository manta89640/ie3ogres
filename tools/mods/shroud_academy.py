"""Install Shroud Academy and the level 99 Extreme route."""
import copy
import struct

import shroud_gear
from great_valley import (DATA, ROOT, WEAR as VALLEY_WEAR, MANUALS, RAION_MANUAL, RETIRED_MANUALS,
                          GameData, items, table)
from great_valley_recruits import SHROUD, SHROUD_LEVEL, install_recruits
from kanpeki_no_daishou import SKILL as KANPEKI, SKILL_BOOK

LOGIC = DATA / 'logic'
EXTREME_TITLE = 'エクストリーム対戦ルート'
TEAM = 669
WEAR = 569
NAME = 'シュラウドアカデミー'
CAPTAIN, KEEPER = SHROUD
ROSTER = (KEEPER, 345, 367, 431, 525, 387, 401, 534, CAPTAIN, 540, 512, 327, 451, 305, 593, 487)
ENGLAND, ENGLAND_AWAY, SHROUD_AWAY = 670, 671, 672
ENGLAND_WEAR = 573
ENGLAND_BONUS = 510
DAYBREAK = 154
GHOST_DANCE = 3
VALLEY_KIT, SOUTHAMPTON_KIT, ENGLAND_KIT = 968, 969, 970
SHROUD_KIT, GHOST_KIT, GHOST_WEAR = 937, 938, 614
ENGLAND_NAMES = {
    3690: 'マイケル　シャコー', 2925: 'ジュリー　ウィットビー', 3668: 'スティーブ　ネベッツ',
    3899: 'ロビン　ロックスリー', 2559: 'グレース　チェスター', 3862: 'ベルニナ　ナイトオイル',
    2912: 'メアリー　アントワーヌ', 3649: 'アルフィー　コブ', 2671: 'フィン　セバーン',
    2913: 'エドワード　バロン', 3689: 'キャロル　フェアフット', 562: 'ダレル　ジーリング',
    2776: 'ローズ　スネルグローブ', 2628: 'ジェリー　ベイトマン', 1050: 'オースティン　テイサス',
    2900: 'ウィル　キルモン',
}
ENGLAND_SCOUTS = tuple(ENGLAND_NAMES)
GHOST_TEAM, GHOST_MATCH, GHOST_BONUS = 680, 715, 499
TEMPEST_BREAK, ROYAL_CREST, CROSS_SLIDE = 864, 865, 866
GHOST_MANUALS = {TEMPEST_BREAK: 496, ROYAL_CREST: 467, CROSS_SLIDE: 495}
VILLAINS_TEAM, VILLAINS_MATCH, VILLAINS_BONUS = 681, 716, 498
KAGAMI_TEAM, KAGAMI_MATCH, KAGAMI_BONUS = 682, 717, 497
ANOTHER_TEAM, ANOTHER_MATCH, ANOTHER_BONUS = 683, 701, 495
SENBATSU_TEAM, SENBATSU_MATCH, SENBATSU_BONUS = 684, 719, 494
CITY_TEAM, CITY_MATCH, CITY_BONUS, RIVERSIDE = 685, 721, 493, 6
CITY_REMATCH, ZODIAC_REMATCH = 686, 687
FFI_PRACTICE = 88
TEAM_K, TEAM_K_MATCH = 51, 80
ZODIAC_TEAM, ZODIAC_STORY_MATCH, ZODIAC_ROUTE_MATCH = 18, 8, 718
ZODIAC_PRACTICE_MATCH = 77
ZEUS_MATCH = 53
GENESIS_MATCH = 66
REMATCH_SOURCES = {CITY_REMATCH: CITY_TEAM, ZODIAC_REMATCH: ZODIAC_TEAM}
ROUTE_GEAR = {
    ANOTHER_TEAM: (978, 999),
    CITY_REMATCH: (594, 644),
    ZODIAC_REMATCH: (616, 625),
    SHROUD_AWAY: (shroud_gear.BOOTS, shroud_gear.GLOVES),
    KAGAMI_TEAM: (618, 627),
    VILLAINS_TEAM: (617, 626),
    GHOST_TEAM: (588, 1002),
    SENBATSU_TEAM: (169, 219),
}
MATCHES = {
    22: (ANOTHER_MATCH, TEAM_K_MATCH, ANOTHER_TEAM, 99),
    23: (CITY_MATCH, ZODIAC_PRACTICE_MATCH, CITY_REMATCH, 99),
    27: (ZODIAC_ROUTE_MATCH, ZODIAC_STORY_MATCH, ZODIAC_REMATCH, 99),
    28: (705, 69, SHROUD_AWAY, 99),
    31: (KAGAMI_MATCH, ZEUS_MATCH, KAGAMI_TEAM, 99),
    30: (VILLAINS_MATCH, GENESIS_MATCH, VILLAINS_TEAM, 99),
    29: (GHOST_MATCH, 69, GHOST_TEAM, 99),
    26: (SENBATSU_MATCH, FFI_PRACTICE, SENBATSU_TEAM, 99),
}
# The board tests visibility with a 32-bit shift. Slot 32 stays off the board.
PATH = (
    (0, 0, 30, 115), (22, 0, 30, 38), (23, 0, 107, 38), (27, 0, 107, 115), (28, 0, 184, 115), (24, 0, 184, 38),
    (31, 1, 30, 38), (30, 1, 30, 115), (29, 1, 107, 115), (26, 1, 107, 38), (25, 1, 184, 38), (21, 1, 184, 115),
)
ZODIAC_STORY_BONUS, ZODIAC_ROUTE_BONUS = 6, 511
REMATCH_BONUS = 503
DARK_ANGEL_MATCH = 20
EPSILON_MATCH = 64
OGRE_MATCH = 90
STORY_BONUS = 496
CLEAR_MANUALS = {860: 474, 861: 475}
NODE = struct.Struct('<6H26s22s7h')


def england_names():
    def literal(text):
        return '"' + ''.join(f'\\x{b:02x}' for b in text.encode('cp932')) + '"'

    rows = []
    for player, name in ENGLAND_NAMES.items():
        nickname = name.split('　')[0]
        reading = ''.join(chr(ord(c)-96) if 'ァ' <= c <= 'ヶ' else c for c in name)
        rows.append(f'    {{ {player}, {literal(nickname)}, {literal(name)}, {literal(reading)} }},\n')
    return ''.join(rows)


def equip(team, boots, gloves):
    team.update(defaultShoes=boots, defaultShoesGK=boots, defaultGlove=gloves)


def squad(game):
    teams = {t['code']: t for t in game.load_teams()}
    for code, template, name, captain, wear, roster in (
        (TEAM, 38, NAME, CAPTAIN, WEAR, ROSTER),
        (ENGLAND, 50, 'イングランド', 3689, ENGLAND_WEAR, ENGLAND_SCOUTS),
    ):
        assert code not in teams or teams[code]['name'] == name
        team = copy.deepcopy(teams[template])
        team.update(code=code, teamNo=code, name=name, captainUnitNo=captain, wearNo=wear,
                    wearNoNext=0, teamNameNoNext=0, homeUniformFlg=1)
        captain_slot = roster.index(captain) + 1
        for slot, member in enumerate(team['members'], 1):
            unit = roster[slot-1] if slot <= len(roster) else 0
            number = {captain_slot: 10, 10: captain_slot}.get(slot, slot)
            member.update(unitNo=unit, rosterSlot=slot if unit else 0,
                          uniformNo=number if unit else 0, levelOffset=0, aiCmdMode=0)
        teams[code] = team
    equip(teams[TEAM], shroud_gear.BOOTS, shroud_gear.GLOVES)
    for code, original in ((ENGLAND_AWAY, ENGLAND), (SHROUD_AWAY, TEAM)):
        base = teams[original]
        assert code not in teams or teams[code]['name'] == base['name']
        teams[code] = dict(base, code=code, teamNo=code, wearNo=base['wearNo'] + 2)
    equip(teams[ENGLAND], 617, 995)
    teams[SHROUD_AWAY]['fmtNormal'] = GHOST_DANCE
    game.write('team.json', dict(game.doc('team.json'), entries=list(teams.values())))
    return teams


def rewards(game):
    wear = game.doc('wearset.json')['entries']
    # Ghost Valley wears Great Valley's away colours as its home strip.
    ghost = [dict(wear[VALLEY_WEAR + variant], kind=kind)
             for kind, variant in enumerate((2, 3, 0, 1), 1)]
    assert len(wear) == GHOST_WEAR or wear[GHOST_WEAR]['palette'] == ghost[0]['palette']
    wear[GHOST_WEAR:GHOST_WEAR+4] = ghost
    game.save_simple('wearset.json', wear)
    kits = {ENGLAND_KIT: ('イングランド', ENGLAND_WEAR), SHROUD_KIT: ('シュラウド', WEAR),
            GHOST_KIT: ('ゴーストヴァリー', GHOST_WEAR)}
    items(game, MANUALS | CLEAR_MANUALS | GHOST_MANUALS, kits)
    shroud_gear.install(game)
    path = LOGIC / 'itemsortlist.dat'
    order = [i for i, in struct.iter_unpack('<H', path.read_bytes())]
    order = [item for item in order if item not in RETIRED_MANUALS]
    for item in (RAION_MANUAL, *CLEAR_MANUALS, *reversed(GHOST_MANUALS)):
        if item not in order:
            order.insert(order.index(856) + 1, item)
    for kit in (VALLEY_KIT, SHROUD_KIT, GHOST_KIT):
        if kit not in order:
            order.insert(order.index(SOUTHAMPTON_KIT), kit)
    if ENGLAND_KIT not in order:
        order.insert(order.index(SOUTHAMPTON_KIT) + 1, ENGLAND_KIT)
    path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    shroud = [SHROUD_KIT, shroud_gear.BOOTS, RAION_MANUAL]
    previous = bonuses[REMATCH_BONUS]['dropItems']
    assert previous in (shroud, [SHROUD_KIT, VALLEY_KIT, CROSS_SLIDE]) or set(previous) <= {0, *RETIRED_MANUALS}
    bonuses[REMATCH_BONUS] = dict(bonuses[12], dropItems=shroud, dropRates=[25, 25, 50], extraDropRates=[0]*3)
    zodiac = bonuses[ZODIAC_STORY_BONUS]
    assert bonuses[ZODIAC_ROUTE_BONUS]['dropItems'] in ([0]*3, zodiac['dropItems'])
    bonuses[ZODIAC_ROUTE_BONUS] = dict(zodiac, dropRates=[25, 20, 10], extraDropRates=[0, 15, 0])
    assert bonuses[STORY_BONUS]['dropItems'] in ([0]*3, [RAION_MANUAL, 0, 0])
    bonuses[STORY_BONUS] = dict(bonuses[0], dropItems=[RAION_MANUAL, 0, 0], dropRates=[100, 0, 0])
    drops = [TEMPEST_BREAK, ROYAL_CREST, GHOST_KIT]
    assert bonuses[GHOST_BONUS]['dropItems'] in ([0]*3, list(GHOST_MANUALS), drops)
    bonuses[GHOST_BONUS] = dict(bonuses[69], prestige=1750, exp=800, dropItems=drops,
                                dropRates=[50, 50, 25], extraDropRates=[0]*3)
    drops = [SOUTHAMPTON_KIT, 995, ENGLAND_KIT]
    assert bonuses[ENGLAND_BONUS]['dropItems'] in ([0, 0, 0], drops)
    bonuses[ENGLAND_BONUS] = dict(bonuses[79], dropItems=drops, dropRates=[25, 20, 25])
    game.save_simple('clbonus.json', bonuses)


def node_position(kind, slot, page, x, y):
    return kind | (page << 8), slot, x, y


def route(game, teams):
    for code, source in REMATCH_SOURCES.items():
        original = teams[source]
        assert code not in teams or teams[code]['name'] == original['name']
        teams[code] = dict(original, code=code, teamNo=code, teamNameNoNext=original['teamNameNoNext'] or source)
    for code, gear in ROUTE_GEAR.items():
        equip(teams[code], *gear)
    game.save_teams(list(teams.values()))

    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
    assert struct.unpack_from('<HBB', raw, 23*48) == (54, 1, SHROUD_LEVEL)
    assert all(i == 705 or struct.unpack_from('<H', raw, i*48+12)[0] != REMATCH_BONUS for i in range(len(raw)//48))
    assert all(i == GHOST_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != GHOST_BONUS for i in range(len(raw)//48))
    assert all(i == VILLAINS_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != VILLAINS_BONUS for i in range(len(raw)//48))
    assert all(i == KAGAMI_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != KAGAMI_BONUS for i in range(len(raw)//48))
    assert all(i == ANOTHER_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != ANOTHER_BONUS for i in range(len(raw)//48))
    original = (LOGIC / 'PracticeGame0F.dat').read_bytes()
    nodes = list(NODE.iter_unpack(original))
    assert all(row[0] == 65535 for row in nodes[21:])
    board = [nodes[-1]] * len(nodes)
    board[0] = (*node_position(0, *PATH[0]), 0, 0, nodes[0][6], b'0', 0, PATH[1][0], -1, -1, -1, 0, 0)
    titles = LOGIC / 'BattleRouteTitle.dat'
    labels = titles.read_bytes()
    assert labels[330] in (10, 255)
    end = 330 if labels[330] == 255 else 363
    titles.write_bytes(labels[:330] + struct.pack('<B32s', 10, EXTREME_TITLE.encode('cp932')) + labels[end:])
    results = LOGIC / 'PracticeDataF.dat'
    result = struct.Struct('<9H')
    data = list(result.iter_unpack(results.read_bytes()))
    for match, team, slot in ((700, 38, 21), (702, TEAM, 23), (704, ENGLAND_AWAY, 27)):
        start = match * 48
        if struct.unpack_from('<H', raw, start)[0] == team:
            raw[start:start+46] = raw[699*48:699*48+46]
        offset = 176 + slot
        if data[offset][:2] == (match, slot):
            data[offset] = (65535, *data[offset][1:])
    for match, template, team, level in MATCHES.values():
        start = match * 48
        previous, = struct.unpack_from('<H', raw, start)
        assert previous in (0, team, REMATCH_SOURCES.get(team)) or (match == ANOTHER_MATCH and previous == TEAM_K)
        raw[start:start+46] = raw[template*48:template*48+46]
        struct.pack_into('<HBB', raw, start, team, 1, level)
        if team == ZODIAC_REMATCH:
            # Replace the Chapter 4 rule and event with the same team's practice settings.
            practice = ZODIAC_PRACTICE_MATCH * 48
            raw[start+10:start+12] = raw[practice+10:practice+12]
            struct.pack_into('<H', raw, start+12, ZODIAC_ROUTE_BONUS)
            raw[start+20:start+24] = raw[practice+20:practice+24]
        if team == CITY_REMATCH:
            struct.pack_into('<H', raw, start+4, RIVERSIDE)
            struct.pack_into('<H', raw, start+12, CITY_BONUS)
        if team == SENBATSU_TEAM:
            struct.pack_into('<H', raw, start+12, SENBATSU_BONUS)
            dark_angel_bgm, = struct.unpack_from('<H', raw, DARK_ANGEL_MATCH*48+18)
            struct.pack_into('<H', raw, start+18, dark_angel_bgm)
        if team == ANOTHER_TEAM:
            struct.pack_into('<H', raw, start+12, ANOTHER_BONUS)
        if team == VILLAINS_TEAM:
            struct.pack_into('<H', raw, start+12, VILLAINS_BONUS)
        if team == KAGAMI_TEAM:
            struct.pack_into('<H', raw, start+12, KAGAMI_BONUS)
        if team == GHOST_TEAM:
            struct.pack_into('<H', raw, start+6, VALLEY_WEAR)
            struct.pack_into('<H', raw, start+12, GHOST_BONUS)
            epsilon_bgm, = struct.unpack_from('<H', raw, EPSILON_MATCH*48+18)
            struct.pack_into('<H', raw, start+18, epsilon_bgm)
        if team == SHROUD_AWAY:
            struct.pack_into('<H', raw, start+4, DAYBREAK)
            struct.pack_into('<H', raw, start+12, REMATCH_BONUS)
            ogre_bgm, = struct.unpack_from('<H', raw, OGRE_MATCH*48+18)
            struct.pack_into('<H', raw, start+18, ogre_bgm)
    commands = game.load_commands()
    for i, (slot, page, x, y) in enumerate(PATH[1:], 1):
        previous = PATH[i-1][0]
        following = PATH[i+1][0] if i+1 < len(PATH) else -1
        if slot in MATCHES:
            match, _, team, _ = MATCHES[slot]
            graphic = teams[team]['teamNameNoNext'] or team
            label = (graphic, teams[team]['name'].encode('cp932'), b'0')
            kind = 1
        else:
            match = 0
            kind = 2
            item = {21: SKILL_BOOK, 24: 860, 25: 861}[slot]
            command = KANPEKI if item == SKILL_BOOK else CLEAR_MANUALS[item]
            name = commands[command]['name'].encode('cp932')
            empty = 'なし'.encode('cp932')
            prizes = (0, empty, item, name) if item == SKILL_BOOK else (item, name, 0, empty)
            label = struct.unpack('<H26s22s', struct.pack('<H24sH22s', *prizes))
        board[slot] = (*node_position(kind, slot, page, x, y), 0, *label, match, previous, following, -1, -1, 0, 0)
        if match in (GHOST_MATCH, VILLAINS_MATCH, KAGAMI_MATCH, SENBATSU_MATCH):
            # Keep English Clubs' result rows in place when extending the route.
            offset = next((i for i, row in enumerate(data) if row[0] == match), len(data))
            if offset == len(data):
                data.append(data[176 + 28])
        else:
            offset = 176 + slot
            assert data[offset][0] in (65535, match)
        data[offset] = (match, slot, *data[offset][2:])
    results.write_bytes(b''.join(result.pack(*row) for row in data))
    (LOGIC / 'PracticeGame10F.dat').write_bytes(b''.join(NODE.pack(*row) for row in board))
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)])


if __name__ == '__main__':
    from england_kit import install_england
    from shroud_kit import install_kit
    game = GameData()
    (ROOT / 'src/playscreen/EnglandNames.inc').write_text(england_names())
    rewards(game)
    route(game, squad(game))
    install_kit(game, TEAM, WEAR)
    install_england(game, ENGLAND_WEAR, ENGLAND, ENGLAND_AWAY, SHROUD_AWAY)
    install_recruits()
