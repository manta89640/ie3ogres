"""Keep opponent set pieces and team tactics independent of the starting eleven."""
from great_valley import WEAR
from great_valley_story import call, expr, functions, story_game_over

KICKOFF, RESULT, HALFTIME, DUEL, TIMER = 0x1003, 0x1004, 0x1005, 0x100E, 0x1026
KEEPER = expr(0x406A, 1, 1)


def stage(value):
    return call(0x7001, {'ptr': 'F3'}, value)


def tactic(side, number):
    return [call(0x309E, side, number), call(0x3003, 3, expr(0x40EF, number), 4097), call(0x309F)]


def big_waves(bodies, say):
    opening, counter = bodies[55], bodies[56]
    assert opening[-1] == call(0x2027) and counter.count(call(0x404B, 899)) == 1
    for node in counter:
        if node.get('op') == 0x301A and node['args'][1] == {'int': 2404}:
            node['args'][4:] = [{'int': WEAR}]
    attack = bodies[51]
    assert attack[-2:] == [call(0x7001, {'ptr': 'F1'}, 15), call(0x4067, 0)]
    keeper = expr(0x406A, 2, 1)
    save = [call(0x3005, 1), call(0x3006, 1), call(0x7001, {'ptr': 'G22'}, expr(0x406A, 1, 11)),
            call(0x3003, 3, 905102, 4097), call(0x7001, {'ptr': 'G22'}, keeper),
            call(0x3003, 3, 905302, 4097), call(0x40AD, keeper, 50, 10), call(0x4060, keeper),
            call(0x3006, 0), call(0x3004, 0), *say(47), call(0x40E7, 0)]
    return [opening[:-1] + attack[:-2], counter, save]


def fire_dragon(bodies, say):
    attack = bodies[54]
    run = attack.index(call(0x406B, -1, 0))
    goal = attack.index(call(0x4059, 2338, 184))
    # The injured defender is off the ball by the time the three forwards begin their run.
    finish = [n for n in attack[run:goal] if n != call(0x40AD, 2338, 65, 60)]
    press = [call(0x40E7, 1), *say(24, 25, 26), call(0x3005, 1),
             call(0x4060, expr(0x400F, 1, 1)), *tactic(2, 5), call(0x40E7, 1), call(0x40FC, 1),
             *finish, call(0x40E7, 0), call(0x40C3, 1, 1)]
    counter = [call(0x40E7, 1), call(0x3005, 1), call(0x4060, expr(0x400F, 1, 1)),
               *tactic(1, 1), call(0x40E7, 1), call(0x40FC, 1), call(0x3004, 1),
               call(0x404B, 881), call(0x3014, 1, {'str': '2D_015'}), call(0x3015, 1, 220),
               call(0x306B, 4), *say(59), call(0x3014, 1, {'str': '2D_000'}),
               call(0x40E7, 0), call(0x40FD, 0)]
    return [press, counter]


def knights(bodies, say):
    first, second = bodies[52], bodies[54]
    # Returning possession on the goal line can register an own goal.
    save = [call(0x40AD, KEEPER, 50, 90), call(0x4060, KEEPER), call(0x40E7, 0),
            call(0x3006, 0), call(0x40FD, 0), call(0x3004, 1)]
    opening = first[:first.index(call(0x3003, 3, 905203, 4097)) + 1] + save + say(9)
    spear = second[second.index(call(0x4086, 2, 6, -1)):second.index(call(0x3003, 3, 905205, 4097)) + 1]
    counter = [call(0x40E7, 1), *say(29, 30), call(0x3005, 1), *spear, *save,
               call(0x3005, 1), call(0x4060, expr(0x406A, 1, 8)), *tactic(1, 3),
               call(0x40E7, 1), call(0x40FC, 1), call(0x3004, 1), *say(51, 52),
               call(0x404B, 883), call(0x40E7, 0), call(0x40FD, 0)]
    return [opening, counter]


def team_k(bodies, say):
    attack = bodies[51]
    start = attack.index(call(0x4060, expr(0x7009, 3110, 32768))) + 1
    shot = attack.index(call(0x3005, 1), start)
    end = attack.index(call(0x3006, 0), shot) + 1
    return [attack[:start] + say(7, 8) + attack[shot:end] + say(9)
            + [call(0x40FD, 0), call(0x40C3, 1, 1)]]


def restore_match(tree, match):
    story_game_over(tree)
    hooks = list(functions(tree))
    bodies = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in hooks}
    if not any(n.get('op') == 0x4059 for body in bodies.values() for n in body):
        return

    def windows(nodes):
        for i, node in enumerate(nodes):
            if 'block' in node:
                yield from windows(node['block'])
            elif node['op'] == 0x301D:
                yield nodes[i-1], node

    dialogue = list(windows(tree))

    def say(*indices):
        nodes = []
        for index in indices:
            portrait, line = dialogue[index]
            assert portrait['op'] in (0x301A, 0x301C)
            nodes.extend([portrait, line])
        return nodes + [call(0x301E)]

    kickoff, = (tree[b]['block'] for _, fn, b in hooks if fn == KICKOFF)
    result, = (tree[b]['block'] for _, fn, b in hooks if fn == RESULT)
    defeat, = ((fn, tree[b]['block']) for _, fn, b in hooks
               if tree[b]['block'][-2:] == [call(0x307C), call(0x4016, 1)])
    # Everything after the standard shootout callback belongs to the story sequence.
    header, last = next((i, b) for i, fn, b in hooks if fn == 0x1029)
    serial = tree[header]['args'][0]['int']
    del tree[last + 1:]

    def hook(event, body, *conditions):
        nonlocal serial
        serial += 1
        tree.append(call(0x3001, serial, event))
        if conditions:
            tree.append(call(0x6012, *conditions))
        tree.append({'block': body})

    flags = {6: 'F5', 7: 'F5', 9: 'F6'}.get(match, 'F1')
    intro = kickoff[:3]
    ops = [n.get('op') for n in kickoff]
    if 0x3011 in ops:
        intro += kickoff[ops.index(0x3011):ops.index(0x3013) + 1]
    if match == 9:
        intro += [n for n in kickoff if n.get('op') == 0x409A]
    if match == 10:
        intro.append(call(0x4086, 2, 6, 1))
    intro += [call(0x7001, {'ptr': flags}, expr(0x700E, {'var': flags}, 32)), stage(0)]
    if match != 15:
        intro.append(call(0x4067, 0))
    hook(KICKOFF, intro)

    if match == 6:
        scenes = big_waves(bodies, say)
    elif match == 7:
        scenes = [bodies[54][:-2], bodies[55]]
    elif match == 9:
        scenes = fire_dragon(bodies, say)
    elif match == 10:
        scenes = knights(bodies, say)
    elif match == 11:
        scenes = team_k(bodies, say)
    elif match == 12:
        scenes = [bodies[51]]
    else:
        assert match == 15
        scenes = []

    second_half = {6: 2, 10: 1}.get(match)
    for index, scene in enumerate(scenes):
        schedule = []
        if index + 1 < len(scenes) and index + 1 != second_half:
            schedule = [call(0x4067, 20 if match == 7 else 0)]
        hook(TIMER, scene + [stage(index + 1)] + schedule, expr(0x7003, {'var': 'F3'}, index))
    if second_half is not None:
        hook(HALFTIME, [stage(second_half), call(0x4067, 0)])
    if match == 12:
        hook(DUEL, bodies[52] + [stage(2)], expr(0x7003, {'var': 'F3'}, 1), expr(0x7003, expr(0x4013), 2))
    if match == 15:
        target = expr(0x400F, 0, 2)
        hook(DUEL, bodies[51], expr(0x7003, {'var': 'F3'}, 0), expr(0x7003, expr(0x4013), 2),
             expr(0x700E, expr(0x7003, expr(0x4011, 2, 0), target), expr(0x7003, expr(0x4011, 1, 0), target)))
    hook(RESULT, [n for n in result if n.get('op') in (0x2012, 0x2013, 0x2014, 0x40B8)])
    hook(*defeat)
