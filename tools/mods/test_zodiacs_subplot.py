"""Verify the Chapter 4 Zodiacs subplot: team roster, events, Match 8 Raiga awakening, and act scripts."""
import json
import struct

import zodiacs_subplot as mod
from great_valley import GameData, WEAR, YOROI, ieutil, table
from great_valley_story import call, expr, functions, ssd, story, text
from test_great_valley_recruits import archive


def _extract_windows(script, messages):
    out = []
    for inst in ssd.parse(script, False):
        if inst.op == 0x301D and inst.args and isinstance(inst.args[0][1], str) and inst.args[0][1].startswith('@'):
            off, sz = map(int, inst.args[0][1][1:].split(','))
            hdr = struct.unpack_from('>I', messages, off)[0]
            assert 4 <= hdr <= sz, (off, hdr, sz)
            body = messages[off + 4:off + hdr]
            assert body.endswith(b'\0')
            out.append(body.rstrip(b'\0').decode('cp932'))
    return out


def test_zodiacs_team():
    game = GameData()
    teams = {t['code']: t for t in game.load_teams()}

    story_team = teams[mod.ZODIAC_STORY_TEAM]
    original = teams[mod.ZODIAC_ROUTE_TEAM]
    assert story_team['name'] == 'ゾディアックス'
    assert story_team['teamNameNoNext'] == 574
    for field in ('name', 'fmtNormal', 'wearNo', 'wearNoNext', 'defaultShoes', 'defaultShoesGK', 'defaultGlove', 'tactics'):
        assert story_team[field] == original[field], field
    bonus = game.doc('clbonus.json')['entries'][mod.ZODIAC_BONUS]
    assert bonus['dropItems'] == [537, 570, 492] and bonus['dropRates'] == [100]*3
    assert story_team['captainUnitNo'] == mod.GEMINI
    assert story_team['wearNo'] == mod.ZODIAC_WEAR
    assert story_team['fmtNormal'] == mod.ZODIAC_FORMATION

    active = [m for m in story_team['members'] if m['unitNo']]
    assert len(active) == 11
    units = [m['unitNo'] for m in active]
    assert set(units) == mod.ZODIAC_UNITS
    assert not (set(units) & mod.FORBIDDEN_ZODIAC_UNITS), 'Great Valley or Leo found in Zodiacs!'
    assert mod.LEO not in units and 3948 not in units
    # Jersey #5 (Leo's sign) is deliberately left vacant.
    assert [m['uniformNo'] for m in active] == [1, 2, 3, 12, 4, 6, 7, 8, 9, 10, 11]
    assert 5 not in [m['uniformNo'] for m in active]

    # Verify no Zodiacs team anywhere in team.json contains Leo or Great Valley units.
    for team in teams.values():
        if team['name'] == 'ゾディアックス':
            roster = {m['unitNo'] for m in team['members'] if m['unitNo']}
            assert not (roster & mod.FORBIDDEN_ZODIAC_UNITS), (team['code'], roster & mod.FORBIDDEN_ZODIAC_UNITS)

    doc = game.doc('item.json')
    raw = bytearray()
    table.encode_record(table.parse_schema(doc['schema']), doc['entries'][mod.STAR_SCROLL_ITEM], raw)
    record = ieutil.decrypt_dat(raw, 44)
    assert record[:29].rstrip(b'\0').decode('cp932') == 'ゾディアックスの星図'


def test_zodiacs_events():
    eve, evet = archive('eve'), archive('evet')

    field = eve[31040000]
    assert mod.patch_ch4_field(field) == field
    ftree = text.tree_from_insts(ssd.parse(field, False))
    ftext = text.format_tree(ftree)
    assert f'op_3058 {mod.GEMINI}, 1, {mod.ZODIAC_WEAR}' in ftext
    assert f'eq(op_4015(), {mod.GEMINI})' in ftext
    assert ' 3007,' not in ftext and ', 3007)' not in ftext

    specs = mod.eve_specs()
    assert set(specs) == {32040100, 32040200, 32040400, 32040500, 32040600}

    total_lines = 0
    for code, kwargs in specs.items():
        s, m = eve[code], evet[code]
        assert mod.rewrite_zodiac_event(s, m, **kwargs) == (s, m), f'eve {code} not idempotent'
        ins = ssd.parse(s, False)

        for inst in ins:
            if inst.op == 0x3017:
                assert not any(isinstance(a[1], str) and a[1].startswith('V') and a[1].endswith('.SAD')
                               for a in inst.args), (code, inst)
            if inst.op == 0x301A and len(inst.args) >= 4 and inst.args[1][0] == 1:
                u = inst.args[1][1]
                kit = mod.UNIT_KITS.get(u)
                if kit is not None:
                    assert inst.args[2] == (1, 0), (code, u, inst)
                    assert len(inst.args) >= 5 and inst.args[4] == (1, kit), (code, u, inst)
            if inst.op == 0x3058 and len(inst.args) >= 3 and inst.args[1][1] >= 1 and inst.args[0][0] == 1:
                u = inst.args[0][1]
                kit = mod.UNIT_KITS.get(u)
                if kit is not None:
                    assert inst.args[2] == (1, kit), (code, u, inst)

        wins = _extract_windows(s, m)
        for idx, line in enumerate(wins):
            for forbidden in ('ネオジャパン', '砂木沼', 'デザーム', '瞳子', 'イナズマジャパン', '円堂',
                              'とびたか', 'ごうえんじ', '豪炎寺', '鬼道', '吹雪', '虎丸'):
                assert forbidden not in line, (code, idx, forbidden, line)
        for idx, expected in kwargs.get('lines', {}).items():
            assert wins[idx] == expected.replace('|', r'\n'), (code, idx, wins[idx])
            total_lines += 1

    # Raiga is learned at level 19.
    tree500 = text.tree_from_insts(ssd.parse(eve[32040500], False))
    win, = [tree500[b]['block'] for i, fn, b in functions(tree500)
            if fn == 4115 and b == i + 2 and expr(0x7003, {'var': 'G9'}, 1) in tree500[i + 1]['args']]
    assert call(0x4059, mod.LEO, mod.RAIGA_CMD) not in win
    wins500 = _extract_windows(eve[32040500], evet[32040500])
    assert any('グレイトヴァリー' in w for w in wins500)
    assert any('らいが' in w for w in wins500)
    assert any('ゾディアックス' in w for w in wins500)

    # Verify 32040400 objective points to Gemini.
    assert '決戦だ！！ジェミニに声をかけよう！'.encode('cp932') in eve[32040400]
    assert '砂木沼'.encode('cp932') not in eve[32040400]
    print(f'Zodiacs events verified: {len(specs)} events + 31040000, {total_lines} rewritten lines')


def test_zodiacs_match_and_acts():
    mch, mcht = archive('mch'), archive('mcht')
    s, m = mch[34010008], mcht[34010008]
    assert mod.rewrite_match_8(s, m) == (s, m), 'mch 34010008 not idempotent'

    tree = text.tree_from_insts(ssd.parse(s, False))
    bodies = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in functions(tree)}
    guards = {tree[i]['args'][0]['int']: tree[b - 1] for i, _, b in functions(tree) if b == i + 2}

    # 1H Universe Blast goal by Gemini & Virgo.
    beat1 = bodies[53]
    assert [n['args'][1]['int'] for n in beat1 if n.get('op') == 0x3003] == [
        mod.ZODIAC_BLAST, 905103, mod.ZODIAC_NET, mod.ZODIAC_CONCEDE,
    ]
    assert call(0x40C8, mod.GEMINI_E) in beat1

    # Halftime arms 2H Raiga beat.
    ht_ids = [fid for fid, body in bodies.items() if mod.ZODIAC_MATCH_MARKER in body and call(0x4067, 5) in body]
    assert len(ht_ids) == 1
    assert guards[ht_ids[0]] == call(0x6012, expr(0x7003, {'var': 'F1'}, 15))

    # Keep the scripted goal even for an underlevelled Leo.
    raiga_ids = [fid for fid, body in bodies.items()
                 if mod.ZODIAC_MATCH_MARKER in body and call(0x3003, 3, mod.LEO_RAIGA, 4097) in body]
    assert len(raiga_ids) == 1
    raiga_fid = raiga_ids[0]
    assert guards[raiga_fid] == call(0x6012, expr(0x7003, {'var': 'F1'}, 20), expr(0x7003, expr(0x4041, mod.LEO), 1))
    beat2 = bodies[raiga_fid]
    assert [n['args'][1]['int'] for n in beat2 if n.get('op') == 0x3003] == [
        mod.LEO_RAIGA, 905103, mod.RAIGA_NET, mod.RAIGA_CELEBRATE,
    ]
    assert call(0x40C8, mod.LEO) in beat2
    assert call(0x4059, mod.LEO, mod.RAIGA_CMD) not in beat2

    # Check portrait clamping and zero Neo Japan residue in Match 8.
    for inst in ssd.parse(s, False):
        if inst.op == 0x301A and len(inst.args) >= 4 and inst.args[1][0] == 1:
            u = inst.args[1][1]
            kit = mod.UNIT_KITS.get(u)
            if kit is not None:
                assert inst.args[2] == (1, 0), (u, inst)
                assert len(inst.args) >= 5 and inst.args[4] == (1, kit), (u, inst)
    wins = _extract_windows(s, m)
    assert any('らいが' in w for w in wins)
    for w in wins:
        for forbidden in ('ネオジャパン', '砂木沼', 'イナズマジャパン', '円堂'):
            assert forbidden not in w, (forbidden, w)

    # Verify all 6 scripted .act files exist, compile, and are listed in pack.json.
    act_folder = story.SCRIPTS / 'act'
    manifest = json.loads((act_folder / 'pack.json').read_text())
    codes = {e['code']: e['file'] for e in manifest['entries']}
    expected = mod.build_scripted_acts(act_folder)
    for code, source in expected.items():
        name = f'act{code:08}.act'
        assert codes.get(code) == name
        actual = (act_folder / name).read_text()
        assert actual == source
        tree_act = text.parse_text(actual)
        assert ssd.parse(ssd.serialize(text.insts_from_tree(tree_act)), False) == text.insts_from_tree(tree_act)
        if code in (mod.ZODIAC_CONCEDE, mod.RAIGA_CELEBRATE):
            assert 'stop_bgm' not in actual
    print(f'Match 8 ({len(wins)} windows) and {len(expected)} scripted acts verified')


if __name__ == '__main__':
    test_zodiacs_team()
    test_zodiacs_events()
    test_zodiacs_match_and_acts()
    print('Zodiacs subplot checks passed')
