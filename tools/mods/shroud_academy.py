"""Install the Shroud Academy team and its Taisen route at Firewill's desk."""
import copy
import struct

from great_valley import DATA, GameData, table
from great_valley_recruits import SHROUD, install_recruits

LOGIC = DATA / 'logic'
TEAM = 669
WEAR = 569
NAME = 'シュラウドアカデミー'
CAPTAIN, KEEPER = SHROUD
ROSTER = (KEEPER, 345, 367, 431, 525, 387, 401, 534, CAPTAIN, 540, 512, 327, 451, 305, 593, 487)
MATCHES = ((700, 69, 38, 26), (701, 80, 51, 30), (702, 69, TEAM, 35))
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


def route(game, teams):
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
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
        node = 21 + i
        name = teams[team]['name'].encode('cp932')
        board[node] = (1, node, (81, 135, 187)[i], 79, 0, team, name, b'0', match,
                       node-1 if i else 0, node+1 if i < 2 else -1, -1, -1, 0, 0)
        offset = (197 + i) * 18
        assert struct.unpack_from('<H', data, offset)[0] in (65535, match)
        struct.pack_into('<HH', data, offset, match, node)
    results.write_bytes(data)
    (LOGIC / 'PracticeGame10F.dat').write_bytes(b''.join(NODE.pack(*row) for row in board))
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)])


if __name__ == '__main__':
    from shroud_kit import install_kit
    game = GameData()
    route(game, squad(game))
    install_kit(game, TEAM, WEAR)
    install_recruits()
