"""Shared Great Valley story-script rewriter for eve/evet and mch/mcht banks."""
import struct
import tempfile
from pathlib import Path

from great_valley import UNITS, WEAR, YOROI
from great_valley_story import call, encode, expr, functions, ssd, story, text

KARYU, SHITOU, _YOROI, YUGE, NANRIKU, NARITA, BIANCA, LEO, TAJIN, TRICK, SANZOU = UNITS[:11]
MEIJI, ROBOTEX, DREAM, YOSHIMINE, SUMA = UNITS[11:16]
GV_UNITS = frozenset(UNITS)
GV_HT_MARKER = call(0x3070, {'str': 'GV_HT'})

VISUAL_ACTOR_OPS = frozenset({
    0x2004, 0x3059, 0x305A, 0x305B, 0x305C, 0x305D, 0x305F,
    0x3066, 0x3067, 0x3068, 0x30FF,
})


def encode_message(line):
    parts = line.split('|')
    assert 1 <= len(parts) <= 3 and all(0 < len(part) <= 18 for part in parts), line
    body = line.replace('|', r'\n').encode('cp932') + b'\0'
    body += bytes(-len(body) % 4)
    return struct.pack('>I', len(body) + 4) + body


def _set_portrait(node, unit):
    args = node['args']
    args[1] = {'int': unit}
    if unit in GV_UNITS:
        args[2] = {'int': 0}
        if len(args) >= 5:
            args[4] = {'int': WEAR}
        else:
            while len(args) < 4:
                args.append({'int': 1})
            args.append({'int': WEAR})


def _is_voice_clip(node):
    if node.get('op') != 0x3017:
        return False
    return any(isinstance(a.get('str'), str) and a['str'].startswith('V') and a['str'].endswith('.SAD')
               for a in node.get('args', []))


def rewrite_script(script, messages, *, unit_map=None, lines=None, speakers=None,
                   mute_voices=True, stop_at_marker=None, halftime_gv=None):
    """Rewrite actors, portraits, voice clips and dialogue windows idempotently."""
    unit_map = unit_map or {}
    lines = lines or {}
    speakers = speakers or {}
    assert len(set(unit_map.values())) == len(unit_map), f'Non-injective unit_map: {unit_map}'

    tree = text.tree_from_insts(ssd.parse(script, False))

    # Strip any prior Great Valley halftime block so match patching is idempotent.
    if halftime_gv is not None:
        for i, _, b in reversed(list(functions(tree))):
            if GV_HT_MARKER in tree[b]['block']:
                del tree[i:b + 1]

    out_msgs = bytearray()
    state = {'stopped': False, 'widx': 0, 'last_portrait': None, 'portrait_used': False}

    def copy_raw(key):
        off, sz = map(int, key[1:].split(','))
        raw = messages[off:off + sz]
        assert len(raw) == sz and 4 <= struct.unpack_from('>I', raw, 0)[0] <= sz, (key, len(raw))
        new_off = len(out_msgs)
        out_msgs.extend(raw)
        return f'@{new_off},{sz}'

    def add_line(line):
        record = encode_message(line)
        new_off = len(out_msgs)
        out_msgs.extend(record)
        return f'@{new_off},{len(record)}'

    def walk_nodes(nodes):
        i = 0
        while i < len(nodes):
            node = nodes[i]
            if 'block' in node:
                walk_nodes(node['block'])
                i += 1
                continue
            if stop_at_marker is not None and node == stop_at_marker:
                state['stopped'] = True
            op = node.get('op')
            args = node.get('args', [])

            if not state['stopped']:
                if mute_voices and _is_voice_clip(node):
                    del nodes[i]
                    continue

                if op == 0x3058 and len(args) >= 2 and args[1] == {'int': 1}:
                    uid = args[0].get('int')
                    if uid in unit_map:
                        new_u = unit_map[uid]
                        args[0] = {'int': new_u}
                        if new_u in GV_UNITS:
                            if len(args) >= 3:
                                args[2] = {'int': WEAR}
                            else:
                                args.append({'int': WEAR})
                elif (op in VISUAL_ACTOR_OPS or op == 0x2019) and len(args) >= 2 and args[1] == {'int': 1}:
                    uid = args[0].get('int')
                    if uid in unit_map:
                        args[0] = {'int': unit_map[uid]}
                elif op == 0x301A and len(args) >= 4:
                    uid = args[1].get('int')
                    if uid in unit_map:
                        _set_portrait(node, unit_map[uid])
                    elif isinstance(args[1].get('expr'), dict):
                        ex = args[1]['expr']
                        if ex.get('op') == 0x7009 and len(ex.get('args', [])) == 2 and ex['args'][1] == {'int': 32768}:
                            inner = ex['args'][0].get('int')
                            if inner in unit_map:
                                new_u = unit_map[inner]
                                ex['args'][0] = {'int': new_u}
                                if new_u in GV_UNITS:
                                    args[2] = {'int': 0}
                                    if len(args) >= 5:
                                        args[4] = {'int': WEAR}
                                    else:
                                        args.append({'int': WEAR})
                    state['last_portrait'] = node
                    state['portrait_used'] = False
                elif op == 0x301C:
                    state['last_portrait'] = None
                    state['portrait_used'] = False

            if op == 0x301D and args and isinstance(args[0].get('str'), str) and args[0]['str'].startswith('@'):
                widx = state['widx']
                state['widx'] += 1
                if not state['stopped'] and widx in speakers and state['last_portrait'] is not None:
                    assert not state['portrait_used'], f'Window {widx} shares op_301A with previous window'
                    _set_portrait(state['last_portrait'], speakers[widx])
                state['portrait_used'] = True
                if not state['stopped'] and widx in lines:
                    node['args'] = [{'str': add_line(lines[widx])}]
                else:
                    args[0] = {'str': copy_raw(args[0]['str'])}
            i += 1

    walk_nodes(tree)

    if halftime_gv:
        next_id = max(tree[i]['args'][0]['int'] for i, _, _ in functions(tree)) + 1
        ht_block = [GV_HT_MARKER]
        for unit, line in halftime_gv:
            side = 1 if unit in GV_UNITS else 2
            portrait = call(0x301A, 1, unit, 0, side, WEAR) if unit in GV_UNITS else call(0x301A, 1, unit, 0, side)
            ht_block.extend([portrait, call(0x301D, {'str': add_line(line)}), call(0x301E)])
        guard = call(0x6012, expr(0x7003, expr(0x4041, YOROI), 1))
        tree.extend([call(0x3001, next_id, 4101), guard, {'block': ht_block}])

    return encode(tree), bytes(out_msgs)


def apply_updates(eve_specs=None, mch_specs=None):
    """Apply {code: kwargs} specs to eve/evet and mch/mcht archives atomically."""
    eve_specs = eve_specs or {}
    mch_specs = mch_specs or {}
    paths = {name: [story.SCRIPTS / (name + ext) for ext in ('.pkb', '.pkh')]
             for name in ('eve', 'evet', 'mch', 'mcht')}
    records = {name: dict(story.read_archive(*pair)) for name, pair in paths.items()}
    changed = set()

    for bank, tbank, specs in (('eve', 'evet', eve_specs), ('mch', 'mcht', mch_specs)):
        for code, kwargs in specs.items():
            new_s, new_m = rewrite_script(records[bank][code], records[tbank][code], **kwargs)
            # Verify immediate idempotency on the rewritten pair.
            again_s, again_m = rewrite_script(new_s, new_m, **kwargs)
            assert (again_s, again_m) == (new_s, new_m), f'{bank} {code} rewrite is not idempotent'
            if records[bank][code] != new_s:
                records[bank][code] = new_s
                changed.add(bank)
            if records[tbank][code] != new_m:
                records[tbank][code] = new_m
                changed.add(tbank)

    if not changed:
        return
    with tempfile.TemporaryDirectory() as directory:
        for name in sorted(changed):
            pair = paths[name]
            temp = [Path(directory) / path.name for path in pair]
            story.pack(sorted(records[name].items()), *temp, compress=name in ('eve', 'mch'))
            assert dict(story.read_archive(*temp)) == records[name]
            for path, packed in zip(pair, temp, strict=True):
                path.write_bytes(packed.read_bytes())
