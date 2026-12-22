"""Install the Shroud Academy team and its Taisen route at Firewill's desk."""
import copy
import struct

from great_valley import DATA, GameData, items, table
from great_valley_recruits import SHROUD, SHROUD_LEVEL, install_recruits

LOGIC = DATA / 'logic'
TEAM = 669
WEAR = 569
NAME = 'シュラウドアカデミー'
CAPTAIN, KEEPER = SHROUD
ROSTER = (KEEPER, 345, 367, 431, 525, 387, 401, 534, CAPTAIN, 540, 512, 327, 451, 305, 593, 487)
MATCHES = ((700, 69, 38, 26), (701, 80, 51, 30), (702, 69, TEAM, SHROUD_LEVEL))
BONUS = 511
OGRE_MATCH = 90
DROPS = (859, 858, 857)
CLEAR_MANUALS = {860: 474, 861: 475}
NODE = struct.Struct('<6H26s22s7h')


def squad(game):
    teams = {t['code']: t for t in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    team = copy.deepcopy(teams[38])
    team.update(code=TEAM, teamNo=TEAM, name=NAME, captainUnitNo=CAPTAIN, wearNo=WEAR,
                wearNoNext=0, teamNameNoNext=0, homeUniformFlg=1)
    for slot, member in enumerate(team['members'], 1):
        unit = ROSTER[slot-1] if slot <= len(ROSTER) else 0
        member.update(unitNo=unit, rosterSlot=slot if unit else 0,
                      uniformNo={9: 10, 10: 9}.get(slot, slot) if unit else 0,
                      levelOffset=0, aiCmdMode=0)
    teams[TEAM] = team
    game.write('team.json', dict(game.doc('team.json'), entries=list(teams.values())))
    return teams


def rewards(game):
    items(game, CLEAR_MANUALS)
    path = LOGIC / 'itemsortlist.dat'
    order = [i for i, in struct.iter_unpack('<H', path.read_bytes())]
    for item in (*DROPS, *CLEAR_MANUALS):
        if item not in order:
            order.insert(order.index(856) + 1, item)
    path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    assert bonuses[BONUS]['dropItems'] in ([0, 0, 0], list(DROPS))
    bonuses[BONUS] = dict(bonuses[12], dropItems=list(DROPS), dropRates=[25]*3, extraDropRates=[0]*3)
    game.save_simple('clbonus.json', bonuses)


def route(game, teams):
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
    assert struct.unpack_from('<HBB', raw, 23*48) == (54, 1, SHROUD_LEVEL)
    assert all(i == 702 or struct.unpack_from('<H', raw, i*48+12)[0] != BONUS for i in range(len(raw)//48))
    original = (LOGIC / 'PracticeGame0F.dat').read_bytes()
    nodes = list(NODE.iter_unpack(original))
    assert all(row[0] == 65535 for row in nodes[21:])
    board = [nodes[-1]] * len(nodes)
    board[0] = (0, 0, 30, 79, 0, 0, nodes[0][6], b'0', 0, 21, -1, -1, -1, 0, 0)
    titles = LOGIC / 'BattleRouteTitle.dat'
    labels = titles.read_bytes()
    if labels[330] == 255:
        labels = labels[:330] + struct.pack('<B32s', 10, 'シュラウド対戦ルート'.encode('cp932')) + labels[330:]
        titles.write_bytes(labels)
    results = LOGIC / 'PracticeDataF.dat'
    data = bytearray(results.read_bytes())
    for i, (match, template, team, level) in enumerate(MATCHES):
        start = match * 48
        assert struct.unpack_from('<H', raw, start)[0] in (0, team)
        raw[start:start+46] = raw[template*48:template*48+46]
        struct.pack_into('<HBB', raw, start, team, 1, level)
        if team == TEAM:
            struct.pack_into('<H', raw, start+12, BONUS)
            ogre_bgm, = struct.unpack_from('<H', raw, OGRE_MATCH*48+18)
            struct.pack_into('<H', raw, start+18, ogre_bgm)
        node = 21 + i
        name = teams[team]['name'].encode('cp932')
        board[node] = (1, node, (81, 135, 187)[i], 79, 0, team, name, b'0', match,
                       node-1 if i else 0, node+1, -1, -1, 0, 0)
        offset = (197 + i) * 18
        assert struct.unpack_from('<H', data, offset)[0] in (65535, match)
        struct.pack_into('<HH', data, offset, match, node)
    commands = game.load_commands()
    for i, (item, move) in enumerate(CLEAR_MANUALS.items()):
        name = commands[move]['name'].encode('cp932')
        slot = 24 + i
        # The second chest stores its S-rank prize at byte 36, after the normal prize's name.
        prize = struct.pack('<H24sH22s', 0 if i else item, 'なし'.encode('cp932') if i else name,
                            item if i else 0, name if i else 'なし'.encode('cp932'))
        board[slot] = (2, slot, 187 - 52*i, 128, 0, *struct.unpack('<H26s22s', prize),
                       0, slot-1, -1 if i else 25, -1, -1, 0, 0)
        offset = (200 + i) * 18
        assert struct.unpack_from('<H', data, offset)[0] in (65535, 0)
        struct.pack_into('<HH', data, offset, 0, slot)
    results.write_bytes(data)
    (LOGIC / 'PracticeGame10F.dat').write_bytes(b''.join(NODE.pack(*row) for row in board))
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)])


if __name__ == '__main__':
    from shroud_kit import install_kit
    game = GameData()
    rewards(game)
    route(game, squad(game))
    install_kit(game, TEAM, WEAR)
    install_recruits()
