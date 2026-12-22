"""Check the installed Great Valley data and packed files after make mod."""
import struct

from great_valley import DATA, LEARN, MANUALS, ROOT, TEAM, UNITS, WEAR, GameData, ieutil, table
from great_valley_story import EVENTS, KINGDOM, PARTICIPANTS, call, expr, functions, story, ssd, text
from record_great_valley import jobs


def check_players(game):
    players = {p['unitNo']: p for p in game.load_players()}
    for unit, expected in zip(UNITS, LEARN, strict=True):
        player = players[unit]
        actual = tuple(player[f'learn{i}{field}'] for i in range(4) for field in ('Command', 'Level'))
        assert actual == expected and player['defaultWearNo'] == WEAR, unit
    team, = (t for t in game.load_teams() if t['code'] == TEAM)
    assert team['name'] == 'グレイトヴァリー' and team['wearNo'] == WEAR
    assert tuple(m['unitNo'] for m in team['members'][:18]) == UNITS
    return players


def check_items(game):
    doc = game.doc('item.json')
    for item, command in MANUALS.items():
        data = bytearray()
        table.encode_record(table.parse_schema(doc['schema']), doc['entries'][item], data)
        record = ieutil.decrypt_dat(data, 44)
        assert struct.unpack_from('<BH', record, 29) == (15, command)
    bonus = game.doc('clbonus.json')['entries'][14]
    assert bonus['dropItems'] == list(MANUALS) and bonus['dropRates'] == [100]*3


def check_scripts(players):
    def archive(name):
        return dict(story.read_archive(DATA/'script'/(name+'.pkb'), DATA/'script'/(name+'.pkh')))

    events, matches = archive('eve'), archive('mch')
    for scripts in (events, matches):
        assert not any('強制コマンド'.encode('cp932') in data for data in scripts.values())
    opening = ssd.parse(events[story.CHAPTER_1], False)
    lineup = UNITS[:11] + (1, 3, 30, 10, 2381)
    slots = [(i.args[0][1], i.args[1][1]) for i in opening if i.op == 0x4073]
    assert slots[:16] == [(unit, slot) for slot, unit in enumerate(lineup, 1)]
    recruits = [i.args[0][1] for i in opening if i.op == 0x403E]
    assert recruits[:27] == list(lineup) + [u for u in story.MATCH_LINEUP if u not in lineup]
    assert ssd.Inst(0x40F3, 1, [(1, TEAM), (1, 1)]) in opening
    for item in (959, 979, 502):
        assert ssd.Inst(0x404B, 1, [(1, item)]) in ssd.parse(events[KINGDOM], False)
    grants = 0
    for match, code in EVENTS.items():
        scene = ssd.parse(matches[34010000 + match], False)
        assert not any(i.op == 0x40CD and i.args[-1][1] == 1 for i in scene)
        assert not any(i.op in (0x403E, 0x403F) for i in scene)
        tree = text.tree_from_insts(scene)
        for i, fn, body in functions(tree):
            if fn == 4099:
                assert i + 2 == body
                tests = text.insts_from_tree([tree[i+1]])
                assert {a.args[0][1] for a in tests if a.op == 0x4041} == set(PARTICIPANTS[match])
        tree = text.tree_from_insts(ssd.parse(events[code], False))
        win, = (tree[body]['block'] for i, fn, body in functions(tree) if fn == 4115 and body == i+2
                and expr(0x7003, {'var':'G9'}, 1) in tree[i+1]['args'])
        for instruction in scene:
            if instruction.op == 0x4059:
                unit, command = (arg[1] for arg in instruction.args)
                assert call(0x4059, unit, command) in win
                assert any(players[unit][f'learn{i}Command'] == command for i in range(4))
                grants += 1
    assert grants == 13


def check_build(game):
    built = ROOT/'build/files/data_iz'
    for path in ('script/eve', 'script/mch', 'face2d/ppu', 'spr/char/ppb'):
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
        assert len(sources) == {'fab':14, 'ptb':4}.get(name, 1)
        for path in sources:
            key = int(path.stem[len(name):])
            expected = path if name == 'ptb' else built/folder/name/(path.stem+'.pac')
            assert pack[key] == expected.read_bytes(), path


if __name__ == '__main__':
    game = GameData()
    check_scripts(check_players(game))
    check_items(game)
    check_build(game)
    assert len(list(jobs())) == 36
    print('Great Valley checks passed')
