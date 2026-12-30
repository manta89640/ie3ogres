"""Verify the Great Valley Chapters 1-10 FFI tournament spine scripts."""
import struct

import gv_campaign as campaign
from great_valley import UNITS, WEAR, YOROI
from great_valley_story import call, expr, functions, ssd, text
from gv_script import GV_HT_MARKER, GV_UNITS, rewrite_script
from test_great_valley_recruits import archive


def _extract_windows(script, messages, stop_at=None):
    ins = ssd.parse(script, False)
    out = []
    for i in ins:
        if stop_at is not None and i == stop_at:
            break
        if i.op == 0x301D and i.args and isinstance(i.args[0][1], str) and i.args[0][1].startswith('@'):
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
    assert len(eve_specs) == 221 and len(mch_specs) == 17

    total_rewritten_lines = 0
    for bank, tbank, specs in ((eve, evet, eve_specs), (mch, mcht, mch_specs)):
        for code, kwargs in specs.items():
            s, m = bank[code], tbank[code]
            # Idempotency check.
            assert rewrite_script(s, m, **kwargs) == (s, m), f'{code} not idempotent'
            ins = ssd.parse(s, False)
            stop_inst = None
            if kwargs.get('stop_at_marker') is not None:
                stop_inst = ssd.Inst(0x3070, 1, [(3, 'Daybreak')])

            # Check no muted voice clips remain before stop marker.
            for inst in ins:
                if stop_inst is not None and inst == stop_inst:
                    break
                if inst.op == 0x3017:
                    assert not any(isinstance(a[1], str) and a[1].startswith('V') and a[1].endswith('.SAD')
                                   for a in inst.args), (code, inst)
                if inst.op == 0x301A and len(inst.args) >= 4 and inst.args[1][0] == 1:
                    u = inst.args[1][1]
                    if u in GV_UNITS:
                        assert inst.args[2] == (1, 0), (code, u, inst)
                        assert len(inst.args) >= 5 and inst.args[4] == (1, WEAR), (code, u, inst)
                if inst.op == 0x3058 and len(inst.args) >= 2 and inst.args[1] == (1, 1) and inst.args[0][0] == 1:
                    u = inst.args[0][1]
                    if u in GV_UNITS:
                        assert len(inst.args) >= 3 and inst.args[2] == (1, WEAR), (code, u, inst)

            # Check every rewritten dialogue window matches spec cleanly.
            wins = _extract_windows(s, m, stop_at=stop_inst)
            for idx, expected in kwargs.get('lines', {}).items():
                assert wins[idx] == expected.replace('|', r'\n'), (code, idx, wins[idx])
                assert 'イナズマジャパン' not in wins[idx], (code, idx, wins[idx])
                assert '円堂' not in wins[idx], (code, idx, wins[idx])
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
