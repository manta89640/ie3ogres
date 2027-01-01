"""Shared Great Valley story-script rewriter for eve/evet and mch/mcht banks."""
import struct
import tempfile
from pathlib import Path

from gv_tryouts import CLUB_KITS
from great_valley import UNITS, WEAR, YOROI
from gv_jacket import JACKET, JAPAN_JACKET
from great_valley_story import call, encode, expr, functions, ssd, story, text
from mockup.nftr import decode_font

KARYU, SHITOU, _YOROI, YUGE, NANRIKU, NARITA, BIANCA, LEO, TAJIN, TRICK, SANZOU = UNITS[:11]
MEIJI, ROBOTEX, DREAM, YOSHIMINE, SUMA = UNITS[11:16]
GEMINI = 3895
ZODIAC_WEAR = 185
GV_UNITS = frozenset(UNITS)
GV_STARTERS = frozenset(UNITS[:11])
GV_RECRUITS = frozenset(UNITS[11:16])
UNIT_KITS = {**{u: WEAR for u in UNITS}, GEMINI: ZODIAC_WEAR, **CLUB_KITS}
CHALLENGERS_KITS = (481, 483)
GV_HT_MARKER = call(0x3070, {'str': 'GV_HT'})

CANONICAL_STARTERS = {
    1: YOROI, 2: NARITA, 3: TAJIN, 10: TRICK, 30: BIANCA,
    2338: LEO, 2381: KARYU, 3001: NANRIKU, 3002: YUGE, 3005: SHITOU, 3006: SANZOU,
}
CANONICAL_RECRUITS = {
    5: YOSHIMINE, 2352: MEIJI, 2404: DREAM, 2472: SUMA, 3004: ROBOTEX,
}
CANONICAL_FULL = {**CANONICAL_STARTERS, **CANONICAL_RECRUITS, 3007: GEMINI}
EXTRA_IJ_CH1_3 = frozenset({5, 12, 1097, 2352, 2404, 2472, 3004})
HIDE_DEFAULT = frozenset({12, 1097})

VISUAL_ACTOR_OPS = frozenset({
    0x3059, 0x305A, 0x305B, 0x305C, 0x305D, 0x305F,
    0x3066, 0x3067, 0x3068, 0x306E, 0x306F, 0x30FF,
})
ACTOR_INSTANCES = frozenset(range(1, 16))


def find_actor_helpers(tree):
    """Find per-file 0x20xx helper subroutines whose first two params are (actor, inst)."""
    helpers = set()
    for i, fn, b in functions(tree):
        if not (0x2000 <= fn <= 0x20FF):
            continue
        params = [a.get('int') for a in tree[i]['args'][2:]]
        if len(params) < 2 or params[0] is None or params[1] is None:
            continue
        pair = [{'var': f'L{params[0]}'}, {'var': f'L{params[1]}'}]

        def uses_pair(nodes):
            for n in nodes:
                if 'block' in n:
                    if uses_pair(n['block']):
                        return True
                    continue
                op = n.get('op')
                args = n.get('args', [])
                if (op in VISUAL_ACTOR_OPS or op == 0x3058) and args[:2] == pair:
                    return True
                if op == 0x3065 and args[2:4] == pair:
                    return True
                if op == 0x3088 and args[1:3] == pair:
                    return True
            return False

        if uses_pair(tree[b]['block']):
            helpers.add(fn)
    return frozenset(helpers)


def encode_message(line):
    parts = line.split('|')
    assert 1 <= len(parts) <= 3 and all(0 < len(part) <= 18 for part in parts), line
    missing = set(''.join(parts)).difference(decode_font('FONT12')['chars'])
    if missing:
        raise ValueError(f"Missing FONT12 glyphs {''.join(sorted(missing))} in {line}")
    body = line.replace('|', r'\n').encode('cp932') + b'\0'
    body += bytes(-len(body) % 4)
    return struct.pack('>I', len(body) + 4) + body


def _set_portrait(node, unit, outfit):
    args = node['args']
    args[1] = {'int': unit}
    kit = outfit(unit, args[4].get('int') if len(args) >= 5 else None)
    if kit is not None:
        args[2] = {'int': 0}
        if len(args) >= 5:
            args[4] = {'int': kit}
        else:
            while len(args) < 4:
                args.append({'int': 1})
            args.append({'int': kit})


def _is_voice_clip(node):
    if node.get('op') != 0x3017:
        return False
    return any(isinstance(a.get('str'), str) and a['str'].startswith('V') and a['str'].endswith('.SAD')
               for a in node.get('args', []))


def rewrite_script(script, messages, *, unit_map=None, lines=None, speakers=None,
                   hide_units=None, mute_voices=True, stop_at_marker=None, halftime_gv=None,
                   str_replace=None, stage_roles=None, prepare_scene=None, travel=False, trial_uniforms=False):
    """Rewrite actors, portraits, voice clips and dialogue windows idempotently."""
    unit_map = unit_map or {}
    lines = lines or {}
    speakers = speakers or {}
    str_replace = str_replace or {}
    hide_set = frozenset(hide_units or ())
    assert not (set(unit_map) & hide_set), f'Overlap between unit_map and hide_units: {set(unit_map) & hide_set}'
    assert len(set(unit_map.values())) == len(unit_map), f'Non-injective unit_map: {unit_map}'

    tree = text.tree_from_insts(ssd.parse(script, False))
    if prepare_scene:
        prepare_scene(tree)

    # Strip any prior Great Valley halftime block so match patching is idempotent.
    if halftime_gv is not None:
        for i, _, b in reversed(list(functions(tree))):
            if GV_HT_MARKER in tree[b]['block']:
                del tree[i:b + 1]

    actor_ops = VISUAL_ACTOR_OPS | find_actor_helpers(tree)
    stage_roles = stage_roles or {}
    assert stage_roles.keys() <= hide_set | unit_map.keys()
    entrances = {unit: 0 for unit in stage_roles}
    active_roles = {unit: roles[0] for unit, roles in stage_roles.items()}

    def outfit(unit, previous):
        if unit in CLUB_KITS and trial_uniforms:
            if previous in CHALLENGERS_KITS or previous == WEAR:
                return WEAR
            if previous in (None, 0, JAPAN_JACKET, JACKET):
                return JACKET
        if unit not in GV_UNITS:
            return UNIT_KITS.get(unit)
        if previous in (JAPAN_JACKET, JACKET) or (travel and previous in (None, 0)):
            return JACKET
        return WEAR

    def rewrite_actor(op, args, slot):
        if len(args) < slot + 2 or args[slot + 1].get('int') not in ACTOR_INSTANCES:
            return True
        unit = args[slot].get('int')
        staged = unit in stage_roles and args[slot + 1]['int'] == 1
        if staged:
            if op == 0x3058:
                active_roles[unit] = stage_roles[unit][entrances[unit]]
                entrances[unit] += 1
            role = active_roles[unit]
            if role is None:
                return False
        elif unit in unit_map:
            role = unit_map[unit]
        else:
            return unit not in hide_set
        args[slot] = {'int': role}
        if op == 0x3058 and role in UNIT_KITS and (staged or role in CLUB_KITS or len(args) >= 3):
            previous = args[2].get('int') if len(args) >= 3 else None
            args[2:3] = [{'int': outfit(role, previous)}]
        return True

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
                was_nonempty = bool(node['block'])
                walk_nodes(node['block'])
                if was_nonempty and not node['block'] and i > 0:
                    prev_op = nodes[i - 1].get('op')
                    next_op = nodes[i + 1].get('op') if i + 1 < len(nodes) else None
                    if prev_op in (0x6009, 0x6013, 0x6014) or (prev_op == 0x6008 and next_op != 0x600C):
                        del nodes[i - 1:i + 1]
                        i -= 1
                        continue
                i += 1
                continue
            if stop_at_marker is not None and node == stop_at_marker:
                state['stopped'] = True
            op = node.get('op')
            args = node.get('args', [])

            if not state['stopped']:
                if str_replace and op != 0x3070:
                    for arg in args:
                        s = arg.get('str')
                        if s in str_replace:
                            arg['str'] = str_replace[s]

                if mute_voices and _is_voice_clip(node):
                    del nodes[i]
                    continue

                if travel and op == 0x3058 and args[2:3] == [{'int': JAPAN_JACKET}] and 'int' not in args[0]:
                    args[2] = {'int': JACKET}
                if op == 0x3058 or op in actor_ops:
                    if not rewrite_actor(op, args, 0):
                        del nodes[i]
                        continue
                    if op in (0x306E, 0x306F) and not rewrite_actor(op, args, 2):
                        del nodes[i]
                        continue
                elif op == 0x3065:
                    rewrite_actor(op, args, 2)
                elif op == 0x3088:
                    rewrite_actor(op, args, 1)
                elif op == 0x301B and len(args) >= 5:
                    uid = args[1].get('int')
                    if uid in unit_map:
                        new_u = unit_map[uid]
                        args[1] = {'int': new_u}
                        kit = outfit(new_u, args[5].get('int') if len(args) >= 6 else None)
                        if kit is not None:
                            args[2] = {'int': 0}
                            if len(args) >= 6:
                                args[5] = {'int': kit}
                elif op == 0x301A and len(args) >= 4:
                    uid = args[1].get('int')
                    if uid in unit_map:
                        _set_portrait(node, unit_map[uid], outfit)
                    elif isinstance(args[1].get('expr'), dict):
                        ex = args[1]['expr']
                        if ex.get('op') == 0x7009 and len(ex.get('args', [])) == 2 and ex['args'][1] == {'int': 32768}:
                            inner = ex['args'][0].get('int')
                            if inner in unit_map:
                                new_u = unit_map[inner]
                                ex['args'][0] = {'int': new_u}
                                previous = args[4].get('int') if len(args) >= 5 else None
                                kit = outfit(new_u, previous)
                                if kit is not None:
                                    args[2] = {'int': 0}
                                    if len(args) >= 5:
                                        args[4] = {'int': kit}
                                    else:
                                        args.append({'int': kit})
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
                    _set_portrait(state['last_portrait'], speakers[widx], outfit)
                state['portrait_used'] = True
                if not state['stopped'] and widx in lines:
                    node['args'] = [{'str': add_line(lines[widx])}]
                else:
                    args[0] = {'str': copy_raw(args[0]['str'])}
            i += 1

    walk_nodes(tree)
    for unit, count in entrances.items():
        assert count in (0, len(stage_roles[unit])), (unit, count)

    if hide_set:
        def check_no_hidden_portraits(nodes, stopped=False):
            for node in nodes:
                if 'block' in node:
                    stopped = check_no_hidden_portraits(node['block'], stopped)
                    continue
                if stop_at_marker is not None and node == stop_at_marker:
                    stopped = True
                if stopped:
                    continue
                if node.get('op') == 0x301A and len(node.get('args', [])) >= 2:
                    uid = node['args'][1].get('int')
                    assert uid not in hide_set, f'Hidden unit {uid} still used in op_301A portrait; reassign via speakers'
                    ex = node['args'][1].get('expr')
                    if isinstance(ex, dict) and ex.get('op') == 0x7009 and len(ex.get('args', [])) == 2:
                        inner = ex['args'][0].get('int')
                        assert inner not in hide_set, f'Hidden unit {inner} still used in op_301A expr; reassign via speakers'
            return stopped
        check_no_hidden_portraits(tree)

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
            old_m = records[tbank].get(code, b'')
            new_s, new_m = rewrite_script(records[bank][code], old_m, **kwargs)
            # Verify immediate idempotency on the rewritten pair.
            again_s, again_m = rewrite_script(new_s, new_m, **kwargs)
            assert (again_s, again_m) == (new_s, new_m), f'{bank} {code} rewrite is not idempotent'
            if records[bank][code] != new_s:
                records[bank][code] = new_s
                changed.add(bank)
            if (code in records[tbank] or new_m) and old_m != new_m:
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
