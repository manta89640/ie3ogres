"""Verify the Great Valley Chapters 1-10 FFI tournament spine scripts."""
import struct
from collections import Counter

import gv_campaign as campaign
import gv_fields
import zodiacs_subplot
from great_valley import JACKET, ROOT, TEAM, UNITS, WEAR, YOROI, GameData
from great_valley_story import call, expr, functions, ssd, text
from gv_script import (
    ACTOR_INSTANCES, GV_HT_MARKER, GV_RECRUITS, GV_UNITS, UNIT_KITS,
    DREAM, KARYU, LEO, MEIJI, NANRIKU, NARITA, ROBOTEX, SANZOU, SHITOU, SUMA, TAJIN, YOSHIMINE, YUGE,
    find_actor_helpers, rewrite_script,
)
from gv_tryouts import (
    CLUB_KITS, CLUBS, DAIKAKU, HEADPHONES, ISA, OORU, TRIAL_MOVIES, TRIAL_NAMES, TRIAL_SIDES, VISITORS,
)
from another_valley import TEAM as ANOTHER_TEAM
from shroud_kit import source_label
from test_great_valley_recruits import archive

FORBIDDEN_NAMES = (
    '円堂', 'えんどう', '豪炎寺', 'ごうえんじ', '鬼道', 'きどう', '吹雪', 'ふぶき',
    '虎丸', 'とらまる', '風丸', 'かぜまる', '壁山', 'かべやま', '綱海', 'つなみ',
    '木暮', 'こぐれ', '飛鷹', 'とびたか', '不動', 'ふどう', '立向居', 'たちむかい',
    '基山', 'ヒロト', '緑川', 'みどりかわ', '栗松', 'くりまつ', '染岡', 'そめおか',
    '佐久間', 'さくま', '一斗', '武方', 'マックス', 'シャドウ', '土方', 'ひじかた', 'イナズマジャパン', 'ネオジャパン', '砂木沼', '瞳子',
)
BANNED_YOROI_PHRASES = (
    'サッカーやろうぜ', 'じいちゃん', 'ひいじい', '母ちゃん', 'かあちゃん',
    'おかわりー', 'はぐっ', 'んぐっ', 'もぐもぐ',
)
VANILLA_IJ_IDS = frozenset({
    1, 2, 3, 5, 10, 12, 30, 1097, 2338, 2352, 2381, 2404, 2472, 3001, 3002, 3004, 3005, 3006, 3007,
})
FIELD_IJ_IDS = VANILLA_IJ_IDS | VISITORS.keys()
TRIAL_AND_SIDELINE = frozenset({
    32010400, 32010500, 32010530, 32010540, 32010550, 32010610, 32010630, 32010640,
    32010700, 32011450, 32011700, 32011800, 32020700,
})
INVITEES = {
    32010500: YUGE, 32010510: SHITOU, 32010520: NANRIKU, 32010530: SUMA,
    32010540: ROBOTEX, 32010550: SANZOU, 32010600: DAIKAKU, 32010610: MEIJI,
    32010620: KARYU, 32010630: YOSHIMINE, 32010640: DREAM, 32010650: LEO,
}
STAGED_WINDOWS = {
    32010530: (2, 6), 32010540: (1, 2, 3), 32010600: (7,),
    32010950: (4, 6, 7), 32011100: (23,), 32011600: (2,), 32011800: (52, 88, 90, 91),
    32020300: (9, 14), 32020350: (0, 3, 10, 11, 15), 32021000: (7, 18), 32031100: (7, 8, 9, 18),
    32020400: (0, 2, 3), 32020700: (21, 44), 32021100: (2, 31), 32021900: (20, 21),
    32030100: (11,), 32030800: (8,), 32030900: (41,), 32031200: (29, 30),
    32040900: (23,), 32041600: (73, 81), 32050300: (16, 17), 32050900: (6, 7, 9),
    32051700: (10,), 32051900: (17, 18, 19), 32052100: (1, 2, 3), 32052250: (6, 8, 10),
    32061500: (7, 8), 32070950: (0, 3, 27, 28), 32080280: (13, 14), 32081150: (82,),
    32090550: (5, 7, 11, 14),
}


def _check_staging(eve):
    field = text.tree_from_insts(ssd.parse(eve[31010000], False))
    placed = set()
    triggered = set()
    for i, fn, b in functions(field):
        if fn not in (4116, 4119) or b != i + 2:
            continue
        cond = field[i + 1]
        maps, flags = gv_fields._cond_maps_and_g5(cond)
        if 10500 not in flags:
            continue
        for inst in text.insts_from_tree([field[b]]):
            if fn == 4119 and inst.op == 0x3058:
                placed.update((area, inst.args[0][1]) for area in maps)
            if fn == 4116 and inst.op in (0x200E, 0x2010):
                code = inst.args[0][1]
                if code in INVITEES:
                    assert expr(0x7003, expr(0x4015), INVITEES[code]) in cond['args'], code
                    triggered.add(code)
    assert triggered == INVITEES.keys()
    for code, unit in INVITEES.items():
        area = 'mr07b03' if code <= 32010600 else 'mr19b01'
        assert (area, unit) in placed, (area, unit)
        ins = ssd.parse(eve[code], False)
        assert any(x.op == 0x301A and x.args[1] == (1, unit) for x in ins), code
        if code <= 32010540:
            assert any(x.op == 0x30FF and x.args == [(1, unit), (1, 1), (1, 0)] for x in ins), code

    assert campaign.STAGE_ROLES.keys() <= STAGED_WINDOWS.keys()
    for code, windows in STAGED_WINDOWS.items():
        live = set()
        speaker = None
        index = 0
        for inst in ssd.parse(eve[code], False):
            if inst.op in (0x3058, 0x3059) and inst.args[1] == (1, 1) and inst.args[0][0] == 1:
                (live.add if inst.op == 0x3058 else live.discard)(inst.args[0][1])
            elif inst.op == 0x301A:
                speaker = inst.args[1][1]
            elif inst.op == 0x301C:
                speaker = None
            elif inst.op == 0x301D:
                if index in windows:
                    assert speaker in live, (code, index, speaker)
                    if code == 32010600:
                        assert {12, DAIKAKU} <= live
                index += 1
        assert index > max(windows), code


def _check_cast(eve):
    for code, roles in campaign.SCENE_CAST.items():
        live = set()
        placed = set()
        for inst in ssd.parse(eve[code], False):
            args = inst.args
            if inst.op in (0x3058, 0x3059) and args[1] == (1, 1):
                (live.add if inst.op == 0x3058 else live.discard)(args[0][1])
            if inst.op in (0x3065, 0x306E, 0x306F, 0x3088):
                slot = 1 if inst.op == 0x3088 else 2
                if args[slot + 1] == (1, 1) and args[slot][1] in GV_UNITS:
                    assert args[slot][1] in live, (code, inst)
            if inst.op in (0x305A, 0x305B, 0x3066, 0x3067) and args[1] == (1, 1):
                if args[0][1] in GV_UNITS:
                    assert args[0][1] in live, (code, inst)
                    placed.add(args[0][1])
        required = {unit for cast in roles.values() for unit in cast if unit in GV_UNITS}
        assert required <= placed, (code, required - placed)

    for code in (32020300, 32020350):
        positions = {}
        actions = Counter()
        for inst in ssd.parse(eve[code], False):
            if inst.op not in (0x305A, 0x305B, 0x3066, 0x3067, 0x306F):
                continue
            unit, kind = inst.args[:2]
            if unit[1] not in GV_UNITS or kind != (1, 1):
                continue
            if inst.op == 0x305A:
                positions.setdefault(unit[1], tuple(inst.args[2:5]))
            elif inst.op == 0x306F:
                actions[unit[1], inst.op, inst.args[2][1]] += 1
            else:
                actions[unit[1], inst.op] += 1
                if inst.op == 0x305B:
                    actions[unit[1], inst.op, inst.args[-1][1]] += 1
        assert positions.keys() == set(UNITS[:11]) and len(set(positions.values())) == 11
        if code == 32020300:
            assert actions[LEO, 0x305B] == 8
            assert actions[SANZOU, 0x305B, 74] == actions[SANZOU, 0x305B, 100] == 1
            assert actions[SANZOU, 0x3067] == 8
        else:
            assert actions[TAJIN, 0x305B] == 3
            assert actions[NARITA, 0x3067] == 8
            assert actions[YOROI, 0x306F, LEO] == 1


def _extract_windows(script, messages, stop_at=None):
    ins = ssd.parse(script, False)
    out = []
    for i in ins:
        if stop_at is not None and i == stop_at:
            break
        if i.op == 0x301D and i.args and isinstance(i.args[0][1], str) and i.args[0][1].startswith('@') and messages:
            off, sz = map(int, i.args[0][1][1:].split(','))
            hdr = struct.unpack_from('>I', messages, off)[0]
            assert 4 <= hdr <= sz
            body = messages[off + 4:off + hdr]
            assert body.endswith(b'\0')
            out.append(body.rstrip(b'\0').decode('cp932'))
    return out


def _check_jackets(eve):
    for code in (32010900, 32010950):
        spawns = [i for i in ssd.parse(eve[code], False) if i.op == 0x3058]
        party = [i for i in spawns if i.args[0][0] == ssd.T_EXPR and i.args[1] == (1, 0)]
        assert [i.args[2] for i in party[-5:-1]] == [(1, JACKET)] * 4
        assert len(party[-1].args) == 2
        if code == 32010900:
            outfits = [i.args[2][1] for i in spawns if i.args[0] == (1, YOROI)]
            assert WEAR in outfits and outfits[-1] == JACKET
    for code in range(31020000, 31120001, 10000):
        ins = ssd.parse(eve[code], False)
        assert any(i.op == 0x3058 and i.args[1:3] == [(1, 0), (1, JACKET)] for i in ins), code
    for code, expected in ((32010100, WEAR), (32011000, JACKET), (32020100, JACKET), (32020300, WEAR)):
        outfits = {i.args[4][1] for i in ssd.parse(eve[code], False)
                   if i.op == 0x301A and i.args[1][1] in GV_UNITS}
        assert outfits == {expected}, (code, outfits)


def _check_selection_match(eve, evet, mch):
    tree = text.tree_from_insts(ssd.parse(eve[32011700], False))
    kickoff, = (tree[b]['block'] for _, fn, b in functions(tree) if fn == 0x1017)
    finish, = (tree[b]['block'] for _, fn, b in functions(tree) if fn == 0x1013)
    announcement = _extract_windows(eve[32011700], evet[32011700])[7]
    for team, side in TRIAL_SIDES.items():
        assert TRIAL_NAMES[team] in announcement
        setup, = (n['block'] for n in kickoff if 'block' in n and call(0x2021, team - 13) in n['block'])
        assert setup[0] == call(0x40F3, team, 1)
        slots = {n['args'][1]['int']: n['args'][0]['int'] for n in setup if n.get('op') == 0x4073}
        assert slots == dict(enumerate(side, 1))
        guard = call(0x6008, expr(0x7003, expr(0x700F, {'var': 'G57'}, 8), 0 if team == 16 else 8))
        cleanup = finish[finish.index(guard) + 1]['block']
        assert cleanup[0] == call(0x40F3, TEAM, 1)
        guests = set(side) - set(UNITS[:11])
        assert {n.args[0][1] for n in text.insts_from_tree(cleanup) if n.op == 0x403F} == guests
        for slot, unit in slots.items():
            if unit in guests:
                bit = 1 << (slot + 1)
                check = call(0x6008, expr(0x7003, expr(0x4041, unit), 0))
                assert setup[setup.index(check) + 1]['block'] == [
                    call(0x403E, unit, 1), call(0x7001, {'ptr': 'G31'}, expr(0x700E, {'var': 'G31'}, bit))]
                check = call(0x6008, expr(0x700F, {'var': 'G31'}, bit))
                assert cleanup[cleanup.index(check) + 1]['block'] == [call(0x403F, unit)]

    match = text.tree_from_insts(ssd.parse(mch[34010003], False))
    keeper_portraits = []
    for _, fn, b in functions(match):
        if fn not in (0x1026, 0x1010):
            continue
        for n in text.insts_from_tree([match[b]]):
            assert (1, YOROI) not in n.args, n
            if n.op == 0x301A and n.args[4:] == [(1, WEAR + 1)]:
                keeper_portraits.append(n.args[1][0])
    assert keeper_portraits == [1, ssd.T_EXPR] * 3
    halves = [match[b]['block'] for _, fn, b in functions(match) if fn == 0x1026]
    assert [body[-1] for body in halves] == [call(0x7001, {'ptr': 'F4'}, phase) for phase in (10, 30)]
    assert [n.args[0][1] for n in text.insts_from_tree(match) if n.op == 0x40B8] == [17, 19]
    assert not any(n.op == 0x3003 and n.args[1][1] in (905201, 905301) for n in text.insts_from_tree(match))


def _check_tryouts(eve, evet):
    teams = {t['code']: t for t in GameData().load_teams()}
    visitors = set(VISITORS.values())
    assert len(visitors) == len(set(CLUB_KITS.values())) == 6
    for unit, club in CLUBS.items():
        assert unit in {m['unitNo'] for m in teams[club]['members']}
        assert teams[club]['wearNo'] == CLUB_KITS[unit]
    assert CLUBS[ISA] == ANOTHER_TEAM
    assert TRIAL_SIDES[16][0] == OORU and TRIAL_SIDES[16][3] == YOROI
    assert TRIAL_SIDES[17][0] == KARYU and TRIAL_SIDES[17][4] == YOSHIMINE
    players = []
    for team, name in TRIAL_NAMES.items():
        assert teams[team]['wearNo'] == WEAR and teams[team]['name'] == name
        label = source_label('po_n', team)
        # Only the horizontal stroke of ー belongs between ジャ and ズ.
        assert 15 in label.crop((61, 21, 71, 23)).tobytes()
        assert 15 not in label.crop((61, 23, 71, 29)).tobytes()
        pickup = source_label('pkup_t', team)
        assert 4 not in pickup.crop((11, 4, 15, 5)).tobytes()
        assert 4 in pickup.crop((11, 5, 15, 6)).tobytes()
        preview = source_label('po_s', team)
        scoreboard = source_label('mgu_tu', team)
        for y in range(23, 30):
            for x in range(24, 29):
                ink = scoreboard.getpixel((x, y))
                if ink == 7:
                    slot = preview.getpixel((64 + x, y))
                    assert slot not in (12, 13, 14)
                    assert preview.getpalette()[3*slot:3*slot+3] == scoreboard.getpalette()[3*ink:3*ink+3]
        assert tuple(m['unitNo'] for m in teams[team]['members'][:11]) == TRIAL_SIDES[team]
        players.extend(m['unitNo'] for m in teams[team]['members'] if m['unitNo'])
    assert len(set(players)) == len(players) == 22
    assert set(players) == visitors | set(UNITS[:16])
    games = (ROOT / 'build/files/data_iz/logic/games.dat').read_bytes()
    for match in range(1, 5):
        team, home, away = struct.unpack_from('<H4xHH', games, match * 48)
        assert team in TRIAL_SIDES and (home, away) == (WEAR, WEAR + 2)

    for code in (32010700, 32011700, 32011800):
        scene = ssd.parse(eve[code], False)
        spawns = [n for n in scene if n.op == 0x3058 and n.args[0][0] == 1 and n.args[0][1] in visitors]
        assert {n.args[0][1] for n in spawns} == visitors
        for unit in visitors:
            outfits = [n.args[2][1] for n in spawns if n.args[0][1] == unit]
            if code == 32010700:
                assert set(outfits) == {CLUB_KITS[unit]}
            elif code == 32011700:
                assert outfits == [WEAR, JACKET] + ([JACKET] if unit == DAIKAKU else [])
            else:
                assert set(outfits) == {JACKET}
    assert visitors <= {n.args[1][1] for n in scene if n.op == 0x301A}
    reveal = ssd.parse(eve[32010900], False)
    assert [n.args[2][1] for n in reveal if n.op == 0x3058 and n.args[0] == (1, HEADPHONES)] == [
        CLUB_KITS[HEADPHONES], WEAR, WEAR, JACKET,
    ]
    for code in range(32018300, 32018371, 10):
        assert [n.args[4] for n in ssd.parse(eve[code], False) if n.op == 0x301A] == [(1, JACKET)]
    for code in (31200000, 32111000, 32111100, 32111200, 32111300):
        for n in ssd.parse(eve[code], False):
            if n.op in (0x301A, 0x301B, 0x3058):
                assert n.args[0 if n.op == 0x3058 else 1][1] not in VISITORS

    practice = ssd.parse(eve[32050500], False)
    assert len(_extract_windows(eve[32050500], evet[32050500])) == 6
    assert [n.args[1][1] for n in practice if n.op == 0x301A][-3:] == [YOROI, 14, 14]
    assert not any(n.op in (0x30F9, 0x30FA, 0x4059) for n in practice)
    assert any(n.op == 0x201B and n.args == [(1, 50600)] for n in practice)
    assert any(n.op == 0x201D and '春奈' in n.args[-1][1] for n in practice if n.args and n.args[-1][0] == 3)
    for code in (32041600, 32061500, 32061730, 32061850, 32070100):
        for n in ssd.parse(eve[code], False):
            if n.op in (0x403E, 0x403F, 0x40CB, 0x40CF, 0x40D1, 0x203A):
                assert n.args[0] not in ((1, 11), (1, 31)), (code, n)


def test_campaign():
    eve, evet = archive('eve'), archive('evet')
    mch, mcht = archive('mch'), archive('mcht')
    _check_jackets(eve)
    _check_staging(eve)
    _check_tryouts(eve, evet)
    _check_selection_match(eve, evet, mch)
    for code in (32010400, 32010500, 32010510, 32010520, 32010530, 32010540, 32010550,
                 32010700, 32010800, 32011700, 32011800, 34010003):
        scene = ssd.parse((mch if code == 34010003 else eve)[code], False)
        assert all(n.args[0][1] not in TRIAL_MOVIES for n in scene if n.op == 0x3010)
    _check_cast(eve)
    eve_specs, mch_specs = campaign.all_specs()
    assert len(eve_specs) == 222 and len(mch_specs) == 18
    assert not (set(eve_specs) & set(zodiacs_subplot.eve_specs()))

    total_rewritten_lines = 0
    for bank, tbank, specs in ((eve, evet, eve_specs), (mch, mcht, mch_specs)):
        for code, kwargs in specs.items():
            s, m = bank[code], tbank.get(code, b'')
            # Idempotency check.
            assert rewrite_script(s, m, **kwargs) == (s, m), f'{code} not idempotent'
            ins = ssd.parse(s, False)
            stop_inst = None
            if kwargs.get('stop_at_marker') is not None:
                stop_inst = ssd.Inst(0x3070, 1, [(3, 'Daybreak')])

            banned_actors = FIELD_IJ_IDS - {12} if code == 32010600 else FIELD_IJ_IDS
            ch1_3_active = (code < 32040000 and code not in TRIAL_AND_SIDELINE) or code in (34010003, 34010006, 34010007)

            tree = text.tree_from_insts(ins)
            actor_helpers = find_actor_helpers(tree)

            # Assert zero emptied while loops (allowing stock `while 1 {}` traps).
            def check_no_empty_while(nodes):
                for j, n in enumerate(nodes):
                    if 'block' in n:
                        if not n['block'] and j > 0 and nodes[j - 1].get('op') == 0x6009 and nodes[j - 1]['args'] != [{'int': 1}]:
                            raise AssertionError((code, 'empty while loop', nodes[j - 1]))
                        check_no_empty_while(n['block'])
            check_no_empty_while(tree)

            def outfits(unit):
                if code == 34010003 and unit == OORU:
                    return ((1, WEAR + 1),)
                if unit in CLUB_KITS and 32010900 <= code <= 32011800:
                    if code == 32010900:
                        return ((1, CLUB_KITS[unit]), (1, WEAR), (1, JACKET))
                    if code == 32011700:
                        return ((1, WEAR), (1, JACKET))
                    return ((1, JACKET),)
                if unit in GV_UNITS and 32010900 <= code < 33000000:
                    return ((1, WEAR), (1, JACKET))
                return ((1, UNIT_KITS[unit]),)

            # Check no muted voice clips, no leftover vanilla IJ actors, and valid kits before stop marker.
            for inst in ins:
                if stop_inst is not None and inst == stop_inst:
                    break
                if inst.op == 0x3017:
                    assert not any(isinstance(a[1], str) and a[1].startswith('V') and a[1].endswith('.SAD')
                                   for a in inst.args), (code, inst)
                if inst.op in (0x301A, 0x301B) and len(inst.args) >= 4 and inst.args[1][0] == 1:
                    u = inst.args[1][1]
                    assert u not in banned_actors, (code, 'leftover IJ portrait', u, inst)
                    if ch1_3_active:
                        assert u not in GV_RECRUITS, (code, 'Ch4 recruit in Ch1-3 active portrait', u, inst)
                    kit = UNIT_KITS.get(u)
                    if kit is not None:
                        assert inst.args[2] == (1, 0), (code, u, inst)
                        if inst.op == 0x301A:
                            assert len(inst.args) >= 5 and inst.args[4] in outfits(u), (code, u, inst)
                        elif len(inst.args) >= 6:
                            assert inst.args[5] in outfits(u), (code, u, inst)
                if (inst.op in (0x3058, 0x3059) or inst.op in actor_helpers) and len(inst.args) >= 2 and inst.args[0][0] == 1 and inst.args[1][0] == 1 and inst.args[1][1] in ACTOR_INSTANCES:
                    u = inst.args[0][1]
                    assert u not in banned_actors, (code, 'leftover IJ actor', u, inst)
                    if ch1_3_active:
                        assert u not in GV_RECRUITS, (code, 'Ch4 recruit in Ch1-3 active scene', u, inst)
                    if inst.op == 0x3058 and len(inst.args) >= 3:
                        kit = UNIT_KITS.get(u)
                        if kit is not None:
                            assert inst.args[2] in outfits(u), (code, u, inst)

            # Check every window (rewritten AND untouched) has zero vanilla character/team leaks.
            wins = _extract_windows(s, m, stop_at=stop_inst)
            for idx, text_line in enumerate(wins):
                for bad in FORBIDDEN_NAMES:
                    assert bad not in text_line, (code, idx, bad, text_line)
            for idx, expected in kwargs.get('lines', {}).items():
                assert wins[idx] == expected.replace('|', r'\n'), (code, idx, wins[idx])
                total_rewritten_lines += 1

            # Check Great Valley halftime blocks on gated matches.
            if kwargs.get('halftime_gv'):
                tree = text.tree_from_insts(ins)
                ht = [tree[b]['block'] for i, fn, b in functions(tree)
                      if fn == 4101 and GV_HT_MARKER in tree[b]['block']]
                assert len(ht) == 1, code
                idx_node = next(i for i, fn, b in functions(tree) if fn == 4101 and GV_HT_MARKER in tree[b]['block'])
                assert tree[idx_node + 1] == call(0x6012, expr(0x7003, expr(0x4041, YOROI), 1))
                total_rewritten_lines += len(kwargs['halftime_gv'])

    # Spot-check that Great Valley team name is present across all 10 chapters.
    for code in (32011800, 32022000, 32031200, 32041600,
                 32052400, 32061800, 32071200, 32080380, 32081150, 32091600, 32100800, 32101600):
        wins = _extract_windows(eve[code], evet[code])
        assert any('グレイトヴァリー' in w for w in wins), code

    # Verify Yoroi voice & guest-framing guardrails across key scenes and Yoroi-spoken lines.
    for code in (32010100, 32011150, 32011830, 32040800):
        for idx, line in enumerate(_extract_windows(eve[code], evet[code])):
            for bad in BANNED_YOROI_PHRASES:
                assert bad not in line, (code, idx, bad, line)
    for code, kwargs in eve_specs.items():
        ins = ssd.parse(eve[code], False)
        stop_inst = ssd.Inst(0x3070, 1, [(3, 'Daybreak')]) if kwargs.get('stop_at_marker') is not None else None
        speaker = None
        m = evet.get(code, b'')
        for inst in ins:
            if stop_inst is not None and inst == stop_inst:
                break
            if inst.op == 0x301A and len(inst.args) >= 2 and inst.args[1][0] == 1:
                speaker = inst.args[1][1]
            elif inst.op == 0x301C:
                speaker = None
            elif inst.op == 0x301D and speaker == YOROI and inst.args and isinstance(inst.args[0][1], str) and inst.args[0][1].startswith('@') and m:
                off, sz = map(int, inst.args[0][1][1:].split(','))
                hdr = struct.unpack_from('>I', m, off)[0]
                line = m[off + 4:off + hdr].rstrip(b'\0').decode('cp932')
                for bad in BANNED_YOROI_PHRASES:
                    assert bad not in line, (code, 'Yoroi line', bad, line)

    # Verify zero vanilla-name inline strings (objective banners / speaker labels) across campaign eve scripts.
    for code in eve_specs:
        for inst in ssd.parse(eve[code], False):
            if inst.op == 0x3070:
                continue
            for kind, val in inst.args:
                if kind == 3 and isinstance(val, str):
                    for bad in FORBIDDEN_NAMES:
                        assert bad not in val, (code, hex(inst.op), bad, val)

    # Verify optional overworld field-chat events.
    for code, kwargs in gv_fields.FIELD_CHAT_SPECS.items():
        s, m = eve[code], evet.get(code, b'')
        assert rewrite_script(s, m, **kwargs) == (s, m), f'field chat {code} not idempotent'
        for idx, line in enumerate(_extract_windows(s, m)):
            for bad in FORBIDDEN_NAMES:
                assert bad not in line, (code, idx, bad, line)
        for inst in ssd.parse(s, False):
            if inst.op in (0x301A, 0x301B) and len(inst.args) >= 2 and inst.args[1][0] == 1:
                assert inst.args[1][1] not in FIELD_IJ_IDS, (code, 'leftover field chat portrait', inst)

    # Verify field scripts (31010000-31070000): idempotent, zero IJ spawns/triggers, and every cutscene-end NPC has a trigger.
    field_triggers = {}
    for code in gv_fields.FIELD_CHAPTER_MAPS:
        s = eve[code]
        assert gv_fields.patch_field_script(s, code) == s, f'field {code} not idempotent'
        tree = text.tree_from_insts(ssd.parse(s, False))
        triggers = set()
        for i, fn, b in functions(tree):
            if fn == 4119 or (code == 31050000 and fn == 0x203C):
                for inst in text.insts_from_tree([tree[b]]):
                    if inst.op == 0x3058 and len(inst.args) >= 2 and inst.args[0][0] == 1 and inst.args[1][1] >= 1:
                        u = inst.args[0][1]
                        assert u not in FIELD_IJ_IDS, (code, 'leftover IJ field spawn', u)
                        if u in UNIT_KITS and len(inst.args) >= 3:
                            kit = JACKET if u in GV_UNITS and code >= 31020000 else UNIT_KITS[u]
                            if code == 31010000 and u == DAIKAKU:
                                _, flags = gv_fields._cond_maps_and_g5(tree[i + 1])
                                kit = JACKET if 11800 in flags else CLUB_KITS[u]
                            assert inst.args[2] == (1, kit), (code, u, inst)
            elif fn == 4116:
                cond = tree[i + 1] if b == i + 2 else None
                def collect_4015(obj):
                    if isinstance(obj, dict):
                        if obj.get('op') == 0x7003 and len(obj.get('args', [])) == 2:
                            a = obj['args']
                            if a[0].get('expr', {}).get('op') == 0x4015 and 'int' in a[1]:
                                triggers.add(a[1]['int'])
                            elif a[1].get('expr', {}).get('op') == 0x4015 and 'int' in a[0]:
                                triggers.add(a[0]['int'])
                        for v in obj.values():
                            collect_4015(v)
                    elif isinstance(obj, list):
                        for x in obj:
                            collect_4015(x)
                collect_4015(cond)
                collect_4015(tree[b])
        field_triggers[code] = triggers

    for ch in range(1, 8):
        fcode = 31000000 + ch * 10000
        triggers = field_triggers[fcode]
        for code in sorted(eve):
            if not (32000000 + ch * 10000 <= code < 32000000 + (ch + 1) * 10000):
                continue
            ins = ssd.parse(eve[code], False)
            last_restore = max(
                (k for k, x in enumerate(ins)
                 if x.op == 0x3058 and len(x.args) >= 2 and x.args[1] == (1, 0) and x.args[0][0] == 4),
                default=-1,
            )
            if last_restore == -1:
                continue
            for x in ins[last_restore:]:
                if x.op == 0x3058 and len(x.args) >= 2 and x.args[0][0] == 1 and x.args[1][1] >= 1:
                    u = x.args[0][1]
                    if u in UNIT_KITS:
                        assert u in triggers, (code, f'tail NPC {u} missing fn=4116 trigger in {fcode}')

    # Verify playable Yoroi & Great Valley party from Chapter 1 start and zero leftover IJ kind=0/40f4 ops across Ch 1-10.
    for code in gv_fields.PARTY_EVENTS:
        assert gv_fields.patch_playable_party(eve[code], code) == eve[code], f'party {code} not idempotent'
    ins_10100 = ssd.parse(eve[32010100], False)
    assert any(x.op == 0x403E and x.args[0] == (1, YOROI) for x in ins_10100)
    assert not any(x.op == 0x403E and x.args[0] == (1, 1) for x in ins_10100)
    assert any(x.op == 0x40F3 and x.args == [(1, TEAM), (1, 1)] for x in ins_10100)
    assert any(x.op == 0x40F4 and x.args == [(1, YOROI)] for x in ins_10100)
    ins_10200 = ssd.parse(eve[32010200], False)
    recruits_10200 = [x.args[0][1] for x in ins_10200 if x.op == 0x403E]
    assert recruits_10200 == [358, 460, 3713], recruits_10200

    for code in sorted(eve):
        if not (32010000 <= code < 32110000):
            continue
        tree = text.tree_from_insts(ssd.parse(eve[code], False))
        for _, fn, b in functions(tree):
            if 0x2000 <= fn <= 0x2033:
                continue
            for inst in text.insts_from_tree([tree[b]]):
                if inst.op == 0x40F4 and inst.args and inst.args[0][0] == 1:
                    assert inst.args[0][1] not in FIELD_IJ_IDS, (code, hex(fn), 'leftover IJ 40f4', inst)
                if 0x3058 <= inst.op <= 0x306F and inst.op != 0x3065 and len(inst.args) >= 2 and inst.args[1] == (1, 0) and inst.args[0][0] == 1:
                    assert inst.args[0][1] not in FIELD_IJ_IDS, (code, hex(fn), 'leftover IJ kind=0 op', inst)

    print(f'Great Valley campaign verified: {len(eve_specs)} events, {len(mch_specs)} matches, {total_rewritten_lines} rewritten lines')


if __name__ == '__main__':
    test_campaign()
