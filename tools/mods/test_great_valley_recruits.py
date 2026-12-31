"""Check the Great Valley name search, scout events and packed game data."""
import struct

from great_valley import DATA, ROOT, GameData
from great_valley_recruits import (ENCOUNTERS, G_MART_SCOUT, JAPAN, MACHINE, POSTGAME_TIER,
                                  RECRUITS, SCOUT_EVENT, japan_scout, name_search)
from iesave import CH1_LINEUP
from story_archive import CHAPTER_1, read_archive, ssd


def packed(name):
    path = DATA / name
    assert path.read_bytes() == (ROOT / 'build/files/data_iz' / name).read_bytes(), name
    return path


def archive(name):
    return dict(read_archive(*(packed('script/' + name + ext) for ext in ('.pkb', '.pkh'))))


def test_recruits():
    search = packed('logic/usearch.dat').read_bytes()
    tiers = packed('logic/ScoutData.dat').read_bytes()
    assert struct.unpack_from('<HH', tiers, 2 + 203 * 4) == (8, 40)
    records = {struct.unpack_from('<H', search, p+36)[0]: search[p:p+44] for p in range(0, len(search), 44)}
    assert {u for u, row in records.items() if row[38] == 204} == set(RECRUITS)
    events, messages = archive('eve'), archive('evet')
    assert set(JAPAN) == set(CH1_LINEUP) | {11, 31}
    assert POSTGAME_TIER == 200 + 11
    assert struct.unpack_from('<HH', tiers, 2 + (POSTGAME_TIER-1)*4) == (48, 200)
    source = SCOUT_EVENT + G_MART_SCOUT
    players = {p['unitNo']: p for p in GameData().load_players() if p['unitNo'] in JAPAN}
    for unit in JAPAN:
        row = records[unit]
        assert row[38] == POSTGAME_TIER and row[40] == records[G_MART_SCOUT][40]
        assert row[42] == 1 and not row[43] & 12
        code = SCOUT_EVENT + unit
        assert (events[code], messages[code]) == japan_scout(events[source], messages[source], unit)
        scene = ssd.parse(events[code], False)
        assert any((3, 'mr02i01') in i.args for i in scene)
        assert any(i.op == 0x3058 and i.args == [(5, 65551), (1, 5)] for i in scene)
        assert any(i.op == 0x2003 and i.args == [(5, 65551), (1, 5), (5, 65552), (1, 0), (1, 0)]
                   for i in scene)
        player = players[unit]
        story_moves = [player[f'learn{i}Command'] for i in range(4) if player[f'learn{i}Level'] == 100]
        assert [i.args for i in scene if i.op == 0x4059] == [[(1, unit), (1, move)] for move in story_moves]
    for unit, query in {1: 'えんとう', 3: 'かぺやま', 2338: 'ふぷき', 3002: 'とぴたか'}.items():
        assert records[unit][16:34].split(b'\0')[0] == query.encode('cp932')
    machine = events[MACHINE], messages[MACHINE]
    assert name_search(*machine) == machine
    commands = ssd.parse(machine[0], False)
    assert ssd.Inst(0x7008, 1, [(5, 65542), (1, 31040000)]) in commands
    assert all(any(i.op == op for i in commands) for op in (0x2029, 0x202A, 0x202E))
    teams = {t['code']: {m['unitNo'] for m in t['members']} for t in GameData().load_teams()}
    for code in (CHAPTER_1, 35030050):
        assert not any(i.op == 0x403E and i.args[0][1] in RECRUITS for i in ssd.parse(events[code], False))
    assert 'グレイトヴァリー'.encode('cp932') not in messages[35030050]
    for unit, (source, team) in zip(RECRUITS, ENCOUNTERS, strict=True):
        row = records[unit]
        assert row[40] == records[source][40] and row[42] == 1
        assert not row[43] & 16
        assert row[:16].split(b'\0')[0] and row[16:34].split(b'\0')[0]
        scene = ssd.parse(events[SCOUT_EVENT + unit], False)
        assert messages[SCOUT_EVENT + unit] == messages[SCOUT_EVENT + source]
        assert any(i.op == 0x3058 and i.args[0] == (5, 65551) for i in scene)
        assert any(i.args[:2] == [(1, 332), (1, team)] for i in scene) and unit in teams[team]
        assert any(i.args[:3] == [(5, 65551), (1, 5), (5, 65552)] for i in scene)


if __name__ == '__main__':
    test_recruits()
    print('Great Valley recruitment checks passed')
