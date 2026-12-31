"""Install the Shroud Academy team and its Taisen route at Firewill's desk."""
import copy
import struct

from great_valley import (DATA, ROOT, WEAR as VALLEY_WEAR, MANUALS, RAION_MANUAL, RETIRED_MANUALS,
                          GameData, items, table)
from great_valley_recruits import SHROUD, SHROUD_LEVEL, install_recruits

LOGIC = DATA / 'logic'
TEAM = 669
WEAR = 569
NAME = 'シュラウドアカデミー'
CAPTAIN, KEEPER = SHROUD
ROSTER = (KEEPER, 345, 367, 431, 525, 387, 401, 534, CAPTAIN, 540, 512, 327, 451, 305, 593, 487)
ENGLAND, ENGLAND_AWAY, SHROUD_AWAY = 670, 671, 672
ENGLAND_WEAR = 573
ENGLAND_BONUS = 510
WEMBLEY = 153
DAYBREAK = 154
SOUTHAMPTON_KIT, ENGLAND_KIT = 969, 970
ENGLAND_NAMES = {
    3690: 'マイケル　シャコー', 2776: 'ローズ　スネルグローブ', 3668: 'スティーブ　ネベッツ',
    1059: 'デクスター　アンビー', 2748: 'ネブ　パファー', 3862: 'ベルニナ　ナイトオイル',
    2912: 'メアリー　アントワーヌ', 546: 'エース　アービン', 860: 'ナット　ピッカー',
    2913: 'エドワード　バロン', 3689: 'キャロル　フェアフット', 562: 'ダレル　ジーリング',
    307: 'ショーン　イマーゴ', 2628: 'ジェリー　ベイトマン', 1050: 'オースティン　テイサス',
    2900: 'ウィル　キルモン',
}
ENGLAND_SCOUTS = tuple(ENGLAND_NAMES)
GHOST_TEAM, GHOST_MATCH, GHOST_BONUS = 680, 715, 499
GHOST_MANUALS = {864: 496, 865: 467, 866: 495}
VILLAINS_TEAM, VILLAINS_MATCH, VILLAINS_BONUS = 681, 716, 498
KAGAMI_TEAM, KAGAMI_MATCH, KAGAMI_BONUS = 682, 717, 497
ANOTHER_TEAM, ANOTHER_MATCH, ANOTHER_BONUS = 683, 701, 495
TEAM_K, TEAM_K_MATCH = 51, 80
ZEUS_MATCH = 53
GENESIS_MATCH = 66
MATCHES = {
    21: (700, 69, 38, 26),
    22: (ANOTHER_MATCH, TEAM_K_MATCH, ANOTHER_TEAM, 30),
    26: (703, 79, ENGLAND, 32),
    23: (702, 69, TEAM, SHROUD_LEVEL),
    27: (704, 79, ENGLAND_AWAY, 99),
    28: (705, 69, SHROUD_AWAY, 99),
    31: (KAGAMI_MATCH, ZEUS_MATCH, KAGAMI_TEAM, 99),
    30: (VILLAINS_MATCH, GENESIS_MATCH, VILLAINS_TEAM, 99),
    29: (GHOST_MATCH, 69, GHOST_TEAM, 99),
}
# Retain the original save slots for Shroud's recruitment flag and both rewards.
PATH = ((0, 30, 28), (21, 81, 28), (22, 135, 28), (26, 187, 28), (23, 187, 79),
        (24, 98, 79), (27, 8, 79), (28, 8, 128), (31, 56, 128), (30, 104, 128), (29, 152, 128), (25, 200, 128))
BONUS = 511
REMATCH_BONUS = 503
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
    for code, original in ((ENGLAND_AWAY, ENGLAND), (SHROUD_AWAY, TEAM)):
        base = teams[original]
        assert code not in teams or teams[code]['name'] == base['name']
        teams[code] = dict(base, code=code, teamNo=code, wearNo=base['wearNo'] + 2)
    game.write('team.json', dict(game.doc('team.json'), entries=list(teams.values())))
    return teams


def rewards(game):
    items(game, MANUALS | CLEAR_MANUALS | GHOST_MANUALS, {ENGLAND_KIT: ('イングランド', ENGLAND_WEAR)})
    path = LOGIC / 'itemsortlist.dat'
    order = [i for i, in struct.iter_unpack('<H', path.read_bytes())]
    order = [item for item in order if item not in RETIRED_MANUALS]
    for item in (RAION_MANUAL, *CLEAR_MANUALS, *reversed(GHOST_MANUALS)):
        if item not in order:
            order.insert(order.index(856) + 1, item)
    if ENGLAND_KIT not in order:
        order.insert(order.index(SOUTHAMPTON_KIT) + 1, ENGLAND_KIT)
    path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    for bonus in (BONUS, REMATCH_BONUS):
        assert set(bonuses[bonus]['dropItems']) <= {0, *RETIRED_MANUALS}
        bonuses[bonus] = dict(bonuses[12], dropItems=[0]*3, dropRates=[0]*3, extraDropRates=[0]*3)
    assert bonuses[STORY_BONUS]['dropItems'] in ([0]*3, [RAION_MANUAL, 0, 0])
    bonuses[STORY_BONUS] = dict(bonuses[0], dropItems=[RAION_MANUAL, 0, 0], dropRates=[100, 0, 0])
    assert bonuses[GHOST_BONUS]['dropItems'] in ([0, 0, 0], list(GHOST_MANUALS))
    bonuses[GHOST_BONUS] = dict(bonuses[69], dropItems=list(GHOST_MANUALS), dropRates=[50]*3, extraDropRates=[0]*3)
    drops = [SOUTHAMPTON_KIT, 995, ENGLAND_KIT]
    assert bonuses[ENGLAND_BONUS]['dropItems'] in ([0, 0, 0], drops)
    bonuses[ENGLAND_BONUS] = dict(bonuses[79], dropItems=drops, dropRates=[25, 20, 25])
    game.save_simple('clbonus.json', bonuses)


def route(game, teams):
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
    assert struct.unpack_from('<HBB', raw, 23*48) == (54, 1, SHROUD_LEVEL)
    assert all(i in (702, 705) or struct.unpack_from('<H', raw, i*48+12)[0] != BONUS for i in range(len(raw)//48))
    assert all(i == 705 or struct.unpack_from('<H', raw, i*48+12)[0] != REMATCH_BONUS for i in range(len(raw)//48))
    assert all(i in (703, 704) or struct.unpack_from('<H', raw, i*48+12)[0] != ENGLAND_BONUS for i in range(len(raw)//48))
    assert all(i == GHOST_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != GHOST_BONUS for i in range(len(raw)//48))
    assert all(i == VILLAINS_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != VILLAINS_BONUS for i in range(len(raw)//48))
    assert all(i == KAGAMI_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != KAGAMI_BONUS for i in range(len(raw)//48))
    assert all(i == ANOTHER_MATCH or struct.unpack_from('<H', raw, i*48+12)[0] != ANOTHER_BONUS for i in range(len(raw)//48))
    original = (LOGIC / 'PracticeGame0F.dat').read_bytes()
    nodes = list(NODE.iter_unpack(original))
    assert all(row[0] == 65535 for row in nodes[21:])
    board = [nodes[-1]] * len(nodes)
    board[0] = (0, 0, *PATH[0][1:], 0, 0, nodes[0][6], b'0', 0, PATH[1][0], -1, -1, -1, 0, 0)
    titles = LOGIC / 'BattleRouteTitle.dat'
    labels = titles.read_bytes()
    if labels[330] == 255:
        labels = labels[:330] + struct.pack('<B32s', 10, 'シュラウド対戦ルート'.encode('cp932')) + labels[330:]
        titles.write_bytes(labels)
    results = LOGIC / 'PracticeDataF.dat'
    result = struct.Struct('<9H')
    data = list(result.iter_unpack(results.read_bytes()))
    for node, (match, template, team, level) in MATCHES.items():
        start = match * 48
        previous, = struct.unpack_from('<H', raw, start)
        assert previous in (0, team) or (match == ANOTHER_MATCH and previous == TEAM_K)
        raw[start:start+46] = raw[template*48:template*48+46]
        struct.pack_into('<HBB', raw, start, team, 1, level)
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
        if team in (ENGLAND, ENGLAND_AWAY):
            struct.pack_into('<H', raw, start+4, WEMBLEY)
            struct.pack_into('<H', raw, start+12, ENGLAND_BONUS)
        if team in (TEAM, SHROUD_AWAY):
            struct.pack_into('<H', raw, start+4, DAYBREAK)
            struct.pack_into('<H', raw, start+12, REMATCH_BONUS if team == SHROUD_AWAY else BONUS)
            ogre_bgm, = struct.unpack_from('<H', raw, OGRE_MATCH*48+18)
            struct.pack_into('<H', raw, start+18, ogre_bgm)
    commands = game.load_commands()
    for i, (slot, x, y) in enumerate(PATH[1:], 1):
        previous = PATH[i-1][0]
        following = PATH[i+1][0] if i+1 < len(PATH) else -1
        if slot in MATCHES:
            match, _, team, _ = MATCHES[slot]
            label = (team, teams[team]['name'].encode('cp932'), b'0')
            kind = 1
        else:
            match = 0
            kind = 2
            item = {24: 860, 25: 861}[slot]
            name = commands[CLEAR_MANUALS[item]]['name'].encode('cp932')
            empty = 'なし'.encode('cp932')
            prizes = (item, name, 0, empty) if slot == 24 else (0, empty, item, name)
            label = struct.unpack('<H26s22s', struct.pack('<H24sH22s', *prizes))
        board[slot] = (kind, slot, x, y, 0, *label, match, previous, following, -1, -1, 0, 0)
        if match in (GHOST_MATCH, VILLAINS_MATCH, KAGAMI_MATCH):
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
