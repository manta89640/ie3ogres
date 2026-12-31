"""Check both packed Shroud squads and their linked ARM opponent moves."""
import struct

from great_valley import GameData
from shroud_academy import CAPTAIN, KANPEKI, KEEPER, ROSTER, SHROUD_AWAY, SHROUD_LEVEL, TEAM
from test_inazuma_senbatsu import check_opponent_moves
from test_training import LOGIC

SIXTH = {
    345: 471, 367: 344, 431: 188, 525: 339, 387: 375, 401: 121, 534: 463,
    540: 307, 512: 350, 327: 428, 451: 377, 305: 210, 593: 356, 487: 303,
}


def test_shroud_moves():
    game = GameData()
    players = {p['unitNo']: p for p in game.load_players()}
    commands = game.load_commands()
    assert set(SIXTH) == set(ROSTER) - {CAPTAIN, KEEPER}
    assert len(set(SIXTH.values())) == 14
    games = (LOGIC/'games.dat').read_bytes()
    header = (LOGIC/'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    teams = struct.unpack_from(f'<{count}I', header, 48)
    data = (LOGIC/'team.pkb').read_bytes()
    cases = []
    for match, team, level in ((712, TEAM, SHROUD_LEVEL), (705, SHROUD_AWAY, 99)):
        assert struct.unpack_from('<HBB', games, match*48) == (team, 1, level)
        start = teams.index(team)*352
        members = struct.iter_unpack('<HBxB3x', data[start+64:start+320])
        assert [m for m in members if m[0]] == [(p, slot, 0) for slot, p in enumerate(ROSTER, 1)]
        for player in ROSTER:
            row = players[player]
            order = sorted(range(4), key=lambda i: row[f'learn{i}Level'])
            native = tuple(row[f'learn{i}Command'] if row[f'learn{i}Level'] <= level else 0 for i in order)
            if player in (CAPTAIN, KEEPER):
                assert native[1] == KANPEKI and native.count(KANPEKI) == 1
                cases.append((team, level, player, native, (0, 0)))
                continue
            assert KANPEKI not in native
            sixth = SIXTH[player] if team == SHROUD_AWAY else 0
            cases.append((team, level, player, native, (KANPEKI, sixth)))
            if sixth:
                move = commands[sixth]
                assert sixth not in native and move['category'] in (5, 6, 7, 8)
                assert move['conditionIdx'] == 0
                assert all(move[key] in (0, 23) for key in ('partner1Param', 'partner2Param'))
                costs = [commands[m]['tpCost'] for m in native if commands[m]['tpCost']]
                assert move['tpCost'] + min(costs) <= row['tpLv99'], player
                cases.append((TEAM, 99, player, native, (KANPEKI, 0)))
                cases.append((SHROUD_AWAY, 98, player, native, (KANPEKI, 0)))
    check_opponent_moves(cases)


if __name__ == '__main__':
    test_shroud_moves()
    print('Shroud story and level 99 opponent moves passed')
