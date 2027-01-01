"""The six visiting players in the FFI selection trials."""
import struct

from great_valley import GameData, ROSTER_SLOTS, TEAM, UNITS, WEAR, YOROI, table
from great_valley_story import call, expr, functions, text

ISA, OORU, HEADPHONES, DAIKAKU, TRIAL, SHURIKEN = 3819, 3863, 3852, 3829, 3924, 3876
VISITORS = {11: ISA, 31: OORU, 9: HEADPHONES, 3003: DAIKAKU, 169: TRIAL, 1098: SHURIKEN}
CLUBS = {ISA: 683, OORU: 294, HEADPHONES: 217, DAIKAKU: 316, TRIAL: 235, SHURIKEN: 268}
CLUB_KITS = {ISA: 610, OORU: 179, HEADPHONES: 243, DAIKAKU: 63, TRIAL: 273, SHURIKEN: 89}
TRIAL_NAMES = {16: 'チャレンジャーズＡ', 17: 'チャレンジャーズＢ'}
TRIAL_SIDES = {
    16: (OORU, 3909, 2570, 485, 3713, TRIAL, HEADPHONES, 3798, ISA, 3802, 3769),
    17: (3754, 358, DAIKAKU, 3898, 3741, SHURIKEN, 504, 3784, 3749, 3844, 460),
}
TRIAL_MOVIES = {
    'a3m04a', 'a3m05a', 'a3m05b', 'a3m05c', 'a3m05d', 'a3m05e', 'a3m05f',
    'a3m06a', 'a3m07a', 'a3m08a', 'a3m09a', 'a3m10a', 'a3m11a', 'a3m12a',
}


def trial_scene(nodes):
    for node in nodes[:]:
        if 'block' in node:
            trial_scene(node['block'])
        elif node['op'] == 0x3010 and node['args'][0].get('str') in TRIAL_MOVIES:
            nodes.remove(node)


def introduce(nodes, before, speakers):
    index = 0
    for node in nodes[:]:
        if 'block' in node:
            count = introduce(node['block'], before - index, speakers)
            index += count
        elif node['op'] == 0x301D and node['args'][0].get('str', '').startswith('@'):
            if index == before:
                pos = nodes.index(node) - 1
                assert nodes[pos]['op'] == 0x301A
                speech = []
                for unit in speakers:
                    outfit = [WEAR] if unit in UNITS else []
                    speech.extend([call(0x301A, 1, unit, 0, 1, *outfit), call(0x301D, {'str': '@0,0'}), call(0x301E)])
                nodes[pos:pos] = speech
            index += 1
    return index


def replace_introduction(spec, movie, before, dialogue):
    def prepare(tree):
        if any(n.op == 0x3010 and n.args[0][1] == movie for n in text.insts_from_tree(tree)):
            introduce(tree, before, dialogue)
        trial_scene(tree)

    spec['prepare_scene'] = prepare
    for key in ('lines', 'speakers'):
        spec[key] = {i if i < before else i + len(dialogue): v for i, v in spec.get(key, {}).items()}
    spec['lines'].update(enumerate(dialogue.values(), before))


def match_lineup(team):
    side = TRIAL_SIDES[team]
    starters = UNITS[:11]
    setup = [call(0x40F3, team, 1)]
    cleanup = [call(0x40F3, TEAM, 1)]
    for slot, unit in enumerate(side, 1):
        if unit in starters:
            continue
        # Keep the captain choice in the low two bits. Return only players borrowed for this match.
        bit = 1 << (slot + 1)
        setup.extend([
            call(0x6008, expr(0x7003, expr(0x4041, unit), 0)),
            {'block': [call(0x403E, unit, 1), call(0x7001, {'ptr': 'G31'}, expr(0x700E, {'var': 'G31'}, bit))]},
        ])
        cleanup.extend([
            call(0x6008, expr(0x700F, {'var': 'G31'}, bit)),
            {'block': [call(0x403F, unit)]},
        ])
    setup.extend(call(0x4073, unit, slot) for slot, unit in reversed(list(enumerate(side, 1))))
    setup.extend(call(0x40CB, unit, 1) for unit in starters if unit not in side)
    cleanup.extend(call(0x40CB, unit, 0) for unit in starters if unit not in side)
    cleanup.extend(call(0x4073, unit, slot) for unit, slot in zip(starters, ROSTER_SLOTS[:11], strict=True))
    cleanup.append(call(0x7001, {'ptr': 'G31'}, expr(0x700F, {'var': 'G31'}, 3)))
    return setup, cleanup


def selection_match(tree):
    trial_scene(tree)
    kickoff, = (tree[b]['block'] for _, fn, b in functions(tree) if fn == 0x1017)
    finish, = (tree[b]['block'] for _, fn, b in functions(tree) if fn == 0x1013)
    for offset, team in ((-3, 16), (-1, 17)):
        branch = kickoff[offset]['block']
        assert branch[-1] == call(0x2021, team - 13)
        setup, cleanup = match_lineup(team)
        branch[:-1] = setup
        condition = call(0x6008, expr(0x7003, expr(0x700F, {'var': 'G57'}, 8), 0 if team == 16 else 8))
        if condition in finish:
            finish[finish.index(condition) + 1]['block'] = cleanup
        else:
            finish[2:2] = [condition, {'block': cleanup}]


def match_actions(tree, players):
    # Only the on-pitch sequences give the captain's old role to the keeper.
    players = {**players, 1: OORU, YOROI: OORU}

    def remap(node):
        if 'block' in node:
            for child in node['block']:
                remap(child)
            return
        op, args = node['op'], node['args']
        for arg in args:
            if 'expr' in arg:
                remap(arg['expr'])
        if op == 0x301A:
            speaker = args[1]
            if speaker.get('expr', {}).get('op') == 0x7009:
                speaker = speaker['expr']['args'][0]
            unit = speaker.get('int')
            if players.get(unit, unit) == OORU:
                speaker['int'] = OORU
                args[4:5] = [{'int': WEAR + 1}]
            return
        if op == 0x7001 and args[0].get('ptr', '').startswith('L'):
            unit = args[1]
        elif op == 0x4041 or (op == 0x7009 and args[1] == {'int': 32768}):
            unit = args[0]
        elif op == 0x7003 and args[0].get('expr', {}).get('op') == 0x4011:
            unit = args[1]
        elif op == 0x7003 and args[1] == expr(0x4009):
            unit = args[0]
        else:
            return
        if unit.get('int') in players:
            unit['int'] = players[unit['int']]

    trial_scene(tree)
    for i, fn, b in functions(tree):
        body = tree[b]['block']
        if fn == 0x1026 and call(0x40B8, 18) in body:
            # Keep the kickoff/second-half announcement and advance the match without the forced duel.
            start = body.index(call(0x3005, 1))
            end = body.index(call(0x2009, 1, 0), start) + 1
            assert body[-1] == call(0x7001, {'ptr': 'F4'}, 10)
            body[:] = [*body[start:end], call(0x3006, 0), call(0x3004, 0), body[-1]]
        if fn in (0x1003, 0x1026, 0x100E, 0x1010):
            for node in tree[i+1:b+1]:
                remap(node)


def prepare_trials(eve, mch):
    for code in (32010400, 32010500, 32010510, 32010520, 32010530, 32010540, 32010550,
                 32010700, 32010800, 32011700, 32011800):
        eve[code]['prepare_scene'] = trial_scene
    eve[32011700]['prepare_scene'] = selection_match
    match = mch[34010003]
    match['prepare_scene'] = lambda tree: match_actions(tree, match['unit_map'])
    replace_introduction(eve[32010520], 'a3m05c', 1, {504: 'えっ　俺ですか！？|な　なんりくです！|よろしくお願いします！'})
    replace_introduction(eve[32010700], 'a3m06a', 10, {261: 'よく集まってくれたな！|ここにいる２２人は　世界と戦う|日本代表の候補選手だ！'})
    replace_introduction(eve[32011800], 'a3m12a', 5, {
        261: 'だが　その前に　おまえたちに|日本代表の監督を紹介しよう。|久遠　道也監督だ！',
        1811: '久遠だ。|よろしく頼む。',
    })


def cast_visitors(eve):
    for code in (
        32010400, 32010520, 32010530, 32010550, 32010600, 32010700, 32010800, 32010900,
        32011200, 32011250, 32011300, 32011350, 32011450, 32011550, 32011700, 32011800,
        32020700, 32041300, 32041500,
    ):
        spec = eve[code]
        if 32010900 <= code <= 32011800:
            spec['trial_uniforms'] = True
        # Later scenes reuse some of the same actor slots for the Great Valley squad.
        cast = {k: v for k, v in VISITORS.items() if k not in spec.get('hide_units', ())}
        spec['unit_map'] = {**cast, **spec['unit_map']}


def install_teams():
    game = GameData()
    teams = game.load_teams()
    for team in teams:
        code = team['code']
        if code in TRIAL_SIDES:
            team.update(name=TRIAL_NAMES[code], wearNo=WEAR, captainUnitNo=485 if code == 16 else 3749)
            for member, unit in zip(team['members'][:11], TRIAL_SIDES[code], strict=True):
                member['unitNo'] = unit
    game.save_teams(teams)

    # Practice and selection matches override the opponent's team kit.
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
    for match in range(1, 5):
        offset = match * 48
        team, = struct.unpack_from('<H', raw, offset)
        assert team in TRIAL_SIDES
        struct.pack_into('<HH', raw, offset + 6, WEAR, WEAR + 2)
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)])
