"""Check the finals announcement, returning saves and optional name scouting."""
import struct

from great_valley import DATA, ROOT, YOROI, GameData
from great_valley_recruits import (G_MART_RECRUITS, G_MART_SCOUT, JAPAN, MACHINE, MIRROR, POSTGAME_TIER,
                                  RECRUITS, SCOUT_EVENT, UNSEARCHABLE, board_nodes, g_mart_scout,
                                  name_search, story_board)
from great_valley_story import call, functions, text
from gv_ch1_4 import KUDOU
from gv_fields import FINALS_CHAPTERS, finals_recruits, patch_field_script
from iesave import CH1_LINEUP
from story_archive import CHAPTER_1, read_archive, ssd


def packed(name):
    path = DATA / name
    assert path.read_bytes() == (ROOT / 'build/files/data_iz' / name).read_bytes(), name
    return path


def archive(name):
    return dict(read_archive(*(packed('script/' + name + ext) for ext in ('.pkb', '.pkh'))))


def check_departure(events, messages):
    code = 32041600
    scene = ssd.parse(events[code], False)
    tree = text.tree_from_insts(scene)
    departure, = (tree[b]['block'] for _, fn, b in functions(tree)
                  if fn == 0x1017 and call(0x2018, 41700) in tree[b]['block'])
    start = departure.index(call(0x4097)) + 1
    assert departure[start:departure.index(call(0x3005, 1), start)] == finals_recruits()
    assert [i.args[0][1] for i in scene if i.op == 0x403E and i.args[0][1] in RECRUITS] == list(RECRUITS)
    cast = set()
    windows = []
    speaker = None
    for i in scene:
        if i.op in (0x3058, 0x3059) and i.args[1] == (1, 1) and i.args[0][0] == 1:
            (cast.add if i.op == 0x3058 else cast.discard)(i.args[0][1])
        elif i.op == 0x301A:
            speaker = i.args[1][1]
        elif i.op == 0x301C:
            speaker = None
        elif i.op == 0x301D:
            offset, size = map(int, i.args[0][1][1:].split(','))
            line = messages[code][offset+4:offset+size].rstrip(b'\0').decode('cp932')
            if 69 <= len(windows) <= 83:
                assert speaker in cast, (len(windows), speaker)
            windows.append((speaker, line))
    assert windows[70][0] == windows[71][0] == KUDOU
    assert 'ＤＦ、メイジ、よしみね' in windows[70][1]
    assert 'ＦＷ、ロボテックス、ドリーム' in windows[71][1] and 'すま！' in windows[71][1]
    assert set(RECRUITS) <= {speaker for speaker, _ in windows[72:84]}
    assert '仲間になった！' in windows[90][1]
    for chapter in FINALS_CHAPTERS:
        assert patch_field_script(events[chapter], chapter) == events[chapter]
        tree = text.tree_from_insts(ssd.parse(events[chapter], False))
        assert sum(tree[b]['block'] == finals_recruits() for _, fn, b in functions(tree) if fn == 0x1017) == 1


def test_recruits():
    search = packed('logic/usearch.dat').read_bytes()
    tiers = packed('logic/ScoutData.dat').read_bytes()
    records = {struct.unpack_from('<H', search, p+36)[0]: search[p:p+44] for p in range(0, len(search), 44)}
    assert all(row[38] != 204 for row in records.values())
    board = packed('logic/JinmyakuData.dat').read_bytes()
    levels = packed('logic/JinmyakuLV.dat').read_bytes()
    assert story_board(board, levels) == (board, levels)
    nodes = list(board_nodes(board))
    assert len(nodes) == 179 and nodes[148][1][6] == 3
    assert nodes[0][1][5:7] == (YOROI, 0)
    assert nodes[1][1][5:7] == (3691, 1)
    assert struct.unpack_from('<4H', levels, 2) == (YOROI, 4, 3691, 8)
    endou_board = board[:12] + struct.pack('<H', 1) + board[14:]
    endou_levels = levels[:2] + struct.pack('<H', 1) + levels[4:]
    assert story_board(endou_board, endou_levels) == (board, levels)
    assert not set(RECRUITS).intersection(row[5] for _, row, _ in nodes)
    assert not set(RECRUITS).intersection(u for u, _ in struct.iter_unpack('<HH', levels[2:]))
    events, messages = archive('eve'), archive('evet')
    check_departure(events, messages)
    assert set(JAPAN) == set(CH1_LINEUP) | {11, 31}
    assert POSTGAME_TIER == 200 + 11
    assert struct.unpack_from('<HH', tiers, 2 + (POSTGAME_TIER-1)*4) == (48, 200)
    source = SCOUT_EVENT + G_MART_SCOUT
    players = {p['unitNo']: p for p in GameData().load_players() if p['unitNo'] in G_MART_RECRUITS}
    assert set(G_MART_RECRUITS) == set(JAPAN) | {MIRROR}
    assert records[MIRROR][:34] == struct.pack('<16s18s', 'かげレオ'.encode('cp932'), 'かけれお'.encode('cp932'))
    assert records[MIRROR][35] == players[MIRROR]['element']
    assert records[MIRROR][39] == players[MIRROR]['position']
    for unit in G_MART_RECRUITS:
        row = records[unit]
        assert row[38] == (UNSEARCHABLE if unit == MIRROR else POSTGAME_TIER)
        assert row[40] == records[G_MART_SCOUT][40]
        assert row[42] == 1 and not row[43] & 12
        code = SCOUT_EVENT + unit
        assert (events[code], messages[code]) == g_mart_scout(events[source], messages[source], unit)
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
    for code in (CHAPTER_1, 35030050):
        assert not any(i.op == 0x403E and i.args[0][1] in RECRUITS for i in ssd.parse(events[code], False))
    assert 'グレイトヴァリー'.encode('cp932') not in messages[35030050]
    for unit in RECRUITS:
        row = records[unit]
        assert row[38] == UNSEARCHABLE == 255 and not row[43] & ~1
        assert SCOUT_EVENT + unit in events and SCOUT_EVENT + unit in messages


if __name__ == '__main__':
    test_recruits()
    print('Great Valley recruitment checks passed')
