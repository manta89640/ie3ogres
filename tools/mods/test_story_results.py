"""Follow every story match launch through its packed match script and result callbacks."""
import struct
from collections import Counter

from great_valley_story import PARTICIPANTS, call, expr, functions, ssd, text
from great_valley import ROOT
from test_great_valley_recruits import archive

KNOCKOUTS = {6, 7, 9, 10, 11, 12, 15, 22, 23, 24, 25, 27}
INTERMISSIONS = {13: 32071250, 14: 32081150, 16: 32091650, 17: 32101650}
DECIDERS = {32071250: 22, 32081150: 23, 32091650: 24, 32101650: 25}
TRAINING = {1, 2, 3, 4, 5, 35, 36, 37}
RETRIES = {8, 18, 19, 20, 21, 38, 39, 40, 41, 42, 712, 720}


def walk(nodes):
    for node in nodes:
        if 'block' in node:
            yield from walk(node['block'])
        else:
            yield node


def reaches_defeat(body, bodies, defeat, visited):
    for node in walk(body):
        target = node.get('op')
        if target == defeat:
            return True
        if target in bodies and target not in visited:
            visited.add(target)
            if reaches_defeat(bodies[target], bodies, defeat, visited):
                return True
    return False


def check_match(data, match):
    tree = text.tree_from_insts(ssd.parse(data, False))
    bodies = {fn: tree[b]['block'] for _, fn, b in functions(tree)}
    end, = (tree[b]['block'] for i, fn, b in functions(tree) if fn == 4100 and b == i + 1)
    finish = bodies[end[-1]['op']]
    if finish[-1] != call(0x4016, 3):
        finish = bodies[finish[-1]['op']]
    assert finish[-1] == call(0x4016, 3), match
    assert all(call(0x7001, {'ptr': 'G9'}, n) in list(walk(end + finish)) for n in (1, 3)), match
    defeats = [fn for fn, body in bodies.items() if call(0x4016, 1) in body]
    if match not in KNOCKOUTS:
        assert not defeats, match
        return
    defeat, = defeats
    assert bodies[defeat][-2:] == [call(0x307C), call(0x4016, 1)]
    assert any({'str': 'go_01'} in n['args'] for n in walk(bodies[defeat]) if 'args' in n)
    full_time, = (body for body in bodies.values() if body and body[-1] == {'block': [call(defeat)]}
                  and body[0].get('op') == 0x3070)
    # Check the regular, extra-time and shootout callbacks, including alternate cast paths.
    for event in (4102, 4104, 4137):
        callbacks = [tree[b]['block'] for _, fn, b in functions(tree) if fn == event]
        assert callbacks and all(reaches_defeat(body, bodies, defeat, set()) for body in callbacks), (match, event)
    loss = expr(0x7002, expr(0x406C))
    if match in PARTICIPANTS:
        assert full_time[-2] == call(0x6008, loss), match
    else:
        flags = {'var': 'F1'}
        enabled = expr(0x7003, expr(0x700F, flags, 4096), 4096)
        assert full_time[-2] == call(0x6008, expr(0x700F, enabled, loss))
        kickoff, = (tree[b]['block'] for i, fn, b in functions(tree) if fn == 4099 and b == i + 1)
        assert any(call(0x7001, {'ptr': 'F1'}, expr(0x700E, flags, mask)) in kickoff
                   for mask in (4096, 4112, 4128)), match


def launches(data):
    tree = text.tree_from_insts(ssd.parse(data, False))
    hooks = list(functions(tree))
    launchers = {fn for _, fn, b in hooks if any(n.get('op') == 0x4046 and 'var' in n['args'][0]
                                                for n in tree[b]['block'])}
    setters = {fn for _, fn, b in hooks if any(n.get('op') == 0x7001 and n['args'][0] == {'ptr': 'G8'} and 'var' in n['args'][1]
                                              for n in tree[b]['block'])}
    handlers = [(tree[i+1]['args'], tree[b]['block']) for i, fn, b in hooks if fn == 4115 and b == i+2]
    for _, _, b in hooks:
        step = None
        for node in walk(tree[b]['block']):
            if node.get('op') in setters:
                step = node['args'][0].get('int')
            if node.get('op') in launchers:
                assert step is not None
                checkpoint = expr(0x7003, {'var': 'G8'}, step)
                yield node['args'][0]['int'], [(guard, body) for guard, body in handlers if checkpoint in guard]


def main():
    games = (ROOT/'build/files/data_iz/logic/games.dat').read_bytes()
    matches = archive('mch')
    seen = Counter()
    for event, data in archive('eve').items():
        if not 32010000 <= event < 32120000 or b'\x46\x40' not in data:
            continue
        for match, handlers in launches(data):
            if not seen[match]:
                script, = struct.unpack_from('<I', games, match*48 + 20)
                check_match(matches[script], match)
            seen[match] += 1
            if event in DECIDERS and match != 712:
                assert match == DECIDERS[event], (event, match)
            if match in TRAINING or match in INTERMISSIONS:
                (guard, body), = handlers
                assert len(guard) == 1 and body, event
                if match in INTERMISSIONS:
                    assert body[-1] == call(0x200D, INTERMISSIONS[match]), match
            else:
                win, = (body for guard, body in handlers if expr(0x7003, {'var': 'G9'}, 1) in guard)
                assert win, event
                if match in RETRIES:
                    failed = expr(0x7003, {'var': 'G9'}, 3) if match == 712 else expr(0x7004, {'var': 'G9'}, 1)
                    retry, = (body for guard, body in handlers if failed in guard)
                    assert retry and any(n.get('op') in (0x2013, 0x4090) for n in walk(retry)), event
    assert sum(seen.values()) == 60, seen
    assert set(seen) == KNOCKOUTS | TRAINING | INTERMISSIONS.keys() | RETRIES, seen
    print(f'Checked {sum(seen.values())} story launches, {len(seen)} match IDs, {len(KNOCKOUTS)} Game Over routes')


if __name__ == '__main__':
    main()
