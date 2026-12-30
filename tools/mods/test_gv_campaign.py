"""Verify the Great Valley Chapters 1-10 FFI tournament spine scripts."""
import struct

import gv_campaign as campaign
import zodiacs_subplot
from great_valley import UNITS, WEAR, YOROI
from great_valley_story import call, expr, functions, ssd, text
from gv_script import (
    ACTOR_INSTANCES, GV_HT_MARKER, GV_RECRUITS, GV_UNITS, UNIT_KITS,
    find_actor_helpers, rewrite_script,
)
from test_great_valley_recruits import archive

FORBIDDEN_NAMES = (
    '円堂', 'えんどう', '豪炎寺', 'ごうえんじ', '鬼道', 'きどう', '吹雪', 'ふぶき',
    '虎丸', 'とらまる', '風丸', 'かぜまる', '壁山', 'かべやま', '綱海', 'つなみ',
    '木暮', 'こぐれ', '飛鷹', 'とびたか', '不動', 'ふどう', '立向居', 'たちむかい',
    '基山', 'ヒロト', '緑川', 'みどりかわ', '栗松', 'くりまつ', '染岡', 'そめおか',
    '佐久間', 'さくま', '土方', 'ひじかた', 'イナズマジャパン', 'ネオジャパン', '砂木沼', '瞳子',
)
VANILLA_IJ_IDS = frozenset({
    1, 2, 3, 5, 10, 12, 30, 1097, 2338, 2352, 2381, 2404, 2472, 3001, 3002, 3004, 3005, 3006, 3007,
})
TRIAL_AND_SIDELINE = frozenset({32010400, 32010700, 32011700, 32011800, 32020700})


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


def test_campaign():
    eve, evet = archive('eve'), archive('evet')
    mch, mcht = archive('mch'), archive('mcht')
    eve_specs, mch_specs = campaign.all_specs()
    assert len(eve_specs) == 222 and len(mch_specs) == 17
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

            # Check no muted voice clips, no leftover vanilla IJ actors, and valid kits before stop marker.
            for inst in ins:
                if stop_inst is not None and inst == stop_inst:
                    break
                if inst.op == 0x3017:
                    assert not any(isinstance(a[1], str) and a[1].startswith('V') and a[1].endswith('.SAD')
                                   for a in inst.args), (code, inst)
                if inst.op in (0x301A, 0x301B) and len(inst.args) >= 4 and inst.args[1][0] == 1:
                    u = inst.args[1][1]
                    assert u not in VANILLA_IJ_IDS, (code, 'leftover IJ portrait', u, inst)
                    if ch1_3_active:
                        assert u not in GV_RECRUITS, (code, 'Ch4 recruit in Ch1-3 active portrait', u, inst)
                    kit = UNIT_KITS.get(u)
                    if kit is not None:
                        assert inst.args[2] == (1, 0), (code, u, inst)
                        if inst.op == 0x301A:
                            assert len(inst.args) >= 5 and inst.args[4] == (1, kit), (code, u, inst)
                        elif len(inst.args) >= 6:
                            assert inst.args[5] == (1, kit), (code, u, inst)
                if (inst.op in (0x3058, 0x3059) or inst.op in actor_helpers) and len(inst.args) >= 2 and inst.args[0][0] == 1 and inst.args[1][0] == 1 and inst.args[1][1] in ACTOR_INSTANCES:
                    u = inst.args[0][1]
                    assert u not in VANILLA_IJ_IDS, (code, 'leftover IJ actor', u, inst)
                    if ch1_3_active:
                        assert u not in GV_RECRUITS, (code, 'Ch4 recruit in Ch1-3 active scene', u, inst)
                    if inst.op == 0x3058 and len(inst.args) >= 3:
                        kit = UNIT_KITS.get(u)
                        if kit is not None:
                            assert inst.args[2] == (1, kit), (code, u, inst)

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
    for code in (32011700, 32011800, 32022000, 32031200, 32041600,
                 32052400, 32061800, 32071200, 32080380, 32081150, 32091600, 32100800, 32101600):
        wins = _extract_windows(eve[code], evet[code])
        assert any('グレイトヴァリー' in w for w in wins), code

    print(f'Great Valley campaign verified: {len(eve_specs)} events, {len(mch_specs)} matches, {total_rewritten_lines} rewritten lines')


if __name__ == '__main__':
    test_campaign()
