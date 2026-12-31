"""Check the built Chapter 3 challenge and its independent Taisen rematch."""
import struct

from city_gate import (GameData, KEEPER, KIT, MATCH_SCRIPT, NAME, RIVERSIDE, ROSTER, ROUTE_BONUS, ROUTE_MATCH,
                       STORY_BONUS, STORY_MATCH, TEAM, UNIFORM, URATA, WEAR, crest)
from city_gate_story import (BANK, GROUND, REGROUP, RESULT, RETURN, RIVER, TRAINING, call, expr, functions,
                             kickoff, match_script, patch_event, script_tree, travel)
from shroud_academy import CITY_REMATCH, NODE
from shroud_kit import source_label
from test_ghost_valley import BUILT, LOGIC, archive as assets
from test_great_valley_recruits import archive
from test_shroud_academy import check_kit


def test_squad():
    game = GameData()
    players = {p['unitNo']: p for p in game.load_players()}
    teams = {t['code']: t for t in game.load_teams()}
    assert len(set(ROSTER)) == len(ROSTER) == 11
    for code, team in teams.items():
        if code in (16, 17, 18, 574) or (code >= 668 and code not in (TEAM, CITY_REMATCH)):
            assert not set(ROSTER).intersection(m['unitNo'] for m in team['members'])
    scouts = {m['unitNo'] for t in teams.values() if 100 <= t['code'] < 300 for m in t['members']}
    assert set(ROSTER) <= scouts
    assert [players[u]['position'] for u in ROSTER] == [1, 2, 2, 2, 2, 2, 3, 3, 4, 3, 4]
    assert ROSTER[0] == KEEPER and ROSTER[-1] == URATA
    assert all(players[u]['learn0Level'] <= 9 for u in ROSTER)
    index = (LOGIC/'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', index, 22)
    offset = struct.unpack_from(f'<{count}I', index, 48).index(TEAM)*352
    team = (LOGIC/'team.pkb').read_bytes()[offset:offset+352]
    assert team[:32].rstrip(b'\0').decode('cp932') == NAME
    assert struct.unpack_from('<HH2xH6xH', team, 32) == (TEAM, 25, WEAR, KEEPER)
    assert [m for m in struct.iter_unpack('<HBBB3x', team[64:320]) if m[0]] == [
        (player, slot, slot, 0) for slot, player in enumerate(ROSTER, 1)]


def test_fixtures():
    board = list(NODE.iter_unpack((LOGIC/'PracticeGame10F.dat').read_bytes()))
    assert board[22][10] == board[27][9] == 23
    assert board[23][8:11] == (ROUTE_MATCH, 22, 27)
    games = (LOGIC/'games.dat').read_bytes()
    bonuses = (LOGIC/'clbonus.dat').read_bytes()
    fields = (LOGIC/'fieldinf.dat').read_bytes()
    assert fields[RIVERSIDE*384+144:].split(b'\0', 1)[0].decode('cp932') == '河川敷グラウンド'
    for match, level, rule, bonus, event in ((STORY_MATCH, 9, 4, STORY_BONUS, MATCH_SCRIPT),
                                             (ROUTE_MATCH, 99, 1, ROUTE_BONUS, 34010000)):
        team = TEAM if match == STORY_MATCH else CITY_REMATCH
        assert struct.unpack_from('<HBBH4xHH6xI6xH', games, match*48) == (team, 1, level, RIVERSIDE, rule, bonus, event, 8)
        assert [i for i in range(len(games)//48) if struct.unpack_from('<H', games, i*48+12)[0] == bonus] == [match]
        assert struct.unpack_from('<H4xB', bonuses, bonus*24+10) == (UNIFORM, 25)


def test_scripts():
    events, dialogue = archive('eve'), archive('evet')
    match, commentary = archive('mch'), archive('mcht')
    event = events[TRAINING], dialogue[TRAINING]
    assert patch_event(*event) == event
    assert match_script(match[34010000]) == (match[MATCH_SCRIPT], commentary[MATCH_SCRIPT])
    tree = script_tree(event[0])
    handlers = {(fn, tree[i]['args'][0]['int']): (tree[b-1], tree[b]['block']) for i, fn, b in functions(tree)}

    def check(dispatch, number, step, *tests):
        guard, body = handlers[dispatch, number]
        assert guard == call(0x6012, expr(0x7003, {'var': 'G8'}, step), *tests)
        return body

    training = check(4119, 52, RETURN)
    assert call(0x201A, 30900) in training and training[-1] == call(0x2016)
    invite = check(4131, 53, 0)
    assert invite[-3]['block'][-2:] == travel(RIVER, BANK)
    assert invite[-1]['block'][-1] == call(0x2016)
    assert check(4119, 54, RIVER)[-len(kickoff()):] == kickoff()
    win = check(4115, 55, RESULT, expr(0x7003, {'var': 'G9'}, 1))
    assert win[-2:] == travel(RETURN, GROUND)
    loss = check(4115, 56, RESULT, expr(0x7004, {'var': 'G9'}, 1))
    assert loss[-3]['block'][1:] == kickoff() and loss[-1]['block'][-2:] == travel(REGROUP, GROUND)
    assert check(4119, 57, REGROUP)[-1] == call(0x2016)


def test_art():
    for kind in ('po_e', 'mgu_tu', 'pkup_e', 'po_s', 'po_t', 'po_n', 'pkup_t', 'mgu_td', 'gmdn_s'):
        folder = 'pic2d/team/'+kind
        assert assets(folder)[TEAM] == (BUILT/f'{folder}/{kind}{TEAM:08}.pac').read_bytes()
    for kind, size in (('po_e', 64), ('mgu_tu', 32)):
        assert source_label(kind, TEAM).tobytes() == crest(size).tobytes()
    badge = source_label('po_s', TEAM).crop((64, 0, 96, 32))
    ink = {color for color, pixel in zip(badge.tobytes(), crest(32).tobytes(), strict=True) if pixel}
    assert not {12, 13, 14}.intersection(ink)
    assert all(row['param5'] == 0 for row in GameData().doc('wearset.json')['entries'][WEAR:WEAR+4])
    check_kit(KIT, WEAR, (3901, 3902))


if __name__ == '__main__':
    test_squad()
    test_fixtures()
    test_scripts()
    test_art()
    print('City Gate XI, full matches, Chapter 3 branches and artwork passed')
