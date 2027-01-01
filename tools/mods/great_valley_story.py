"""Apply Great Valley to the custom-moves opening and story scripts."""
import struct
import sys
import tempfile
from pathlib import Path

import story_archive as story
from great_v import ITEM as GREAT_V_ITEM
from great_valley import FORMATION, TEAM, WEAR, UNITS, YOROI, ROSTER_SLOTS, GameData, table
from actscript import ssd, text

EVENTS = {6:32022000, 7:32031200, 9:32041600, 10:32052400, 11:32061700, 12:32061800, 15:32100800}
PARTICIPANTS = {6:(2404,3001), 7:(3001,10), 9:(2338,2,3005,3002,3001,1,3,3006,10,30),
                10:(1,30,3005), 11:(30,), 12:(2381,10,3004,3001), 15:(1,)}
# The two selection teams share match script 3. The final uses the keeper and a forward.
FIELD_ROLES = {3: {1:1, 3002:3, 2338:10, 2381:1, 3005:8, 30:9, 10:11}, 17: {1:1, 10:11}}
SKIPPABLE_MOVIES = {7:(23,), 9:(26,27), 12:(40,)}
TEAM_SELECTION = 32011000
KINGDOM = 32091650
SET_STARTING_FORMATION = 0x412E
DEFAULT = bytes.fromhex('f3400201110000000100000001000000')


def call(op, *args):
    return {'op':op, 'wait':1, 'args':[a if isinstance(a,dict) else {'int':a} for a in args]}


def expr(op, *args):
    return {'expr':call(op,*args)}


def functions(tree):
    for i, node in enumerate(tree):
        if node.get('op') == 0x3001:
            body = i+1
            if tree[body].get('op') == 0x6012:
                body += 1
            yield i, node['args'][1]['int'], body


def free_lineup(nodes, code):
    i = 0
    while i < len(nodes):
        node = nodes[i]
        if 'block' in node:
            children = node['block']
            if children and children[0].get('op') == 0x3070 and '強制コマンド' in str(children[0]):
                assert nodes[i-1]['op'] == 0x6008
                nodes[i-1]['args'] = [{'int':0}]
                children.clear()
            else:
                free_lineup(children, code)
        else:
            op, args = node['op'], node['args']
            if op == 0x3070 and '強制コマンド' in str(node):
                assert code == 32061730 and nodes[i+1]['op'] == 0x6009
                del nodes[i:i+3]
                continue
            if op in (0x40CC,0x40CD,0x40CE) or (op == 0x40CB and code in (TEAM_SELECTION,32011800,32011850,32061730)):
                args[1] = {'int':0}
            if op == 0x40D3:
                args[0] = {'int':0}
            if op == 0x4073 and code in (TEAM_SELECTION,32011800,32011850):
                del nodes[i]
                continue
            if op == 0x40F3 and args[1] == {'int':1} and args[0].get('int') in (1,15,16,17,54):
                args[0] = {'int':TEAM}
        i += 1


def set_starting_lineup(tree):
    scene, = (tree[b]['block'] for _, fn, b in functions(tree)
              if fn == 0x1023 and call(0x4087, 1, 11) in tree[b]['block'])
    starters = list(zip(UNITS[:11], ROSTER_SLOTS[:11], strict=True))
    early = {YOROI, 358, 460, 3713}
    start = next(i for i, node in enumerate(scene) if node.get('op') == 0x403E)
    menu = scene.index(call(0x6009, 1), start)
    assert all(n.get('op') in (0x403E, 0x40D1) for n in scene[start:menu])
    recruits = [call(0x403E, unit, 1, slot) for unit, slot in starters if unit not in early]
    scene[start:menu] = recruits + [call(0x40D1, unit, 1) for unit, _ in starters]

    header = [call(0x404B, GREAT_V_ITEM), call(SET_STARTING_FORMATION, FORMATION), call(0x404B, 968)]
    end = scene.index(call(0x4087, 1, 11))
    start = scene.index(header[0]) if header[0] in scene else end
    assert all(n.get('op') in (0x404B, SET_STARTING_FORMATION, 0x403E, 0x4073, 0x40F4)
               for n in scene[start:end])
    assigns = [call(0x4073, unit, slot) for unit, slot in starters]
    scene[start:end] = header + assigns + [call(0x40F4, YOROI)]


def use_field_players(tree, match):
    roles = FIELD_ROLES[match]
    player_ops = {0x3101, 0x310D, 0x310E, 0x400E, 0x405B, 0x4060, 0x40AD, 0x40E6, 0x40F7, 0x4103, 0x4104}

    def substitute(node, locals_by_unit):
        if 'block' in node:
            for child in node['block']:
                substitute(child, locals_by_unit)
            return
        for arg in node['args']:
            if 'expr' in arg:
                substitute(arg['expr'], locals_by_unit)
        if node['op'] in player_ops:
            index = 0
        elif node['op'] == 0x7001 and node['args'][0] == {'ptr':'G22'}:
            index = 1
        else:
            return
        unit = node['args'][index].get('int')
        if unit in roles:
            local = locals_by_unit.setdefault(unit, f'L{len(locals_by_unit)}')
            node['args'][index] = {'var':local}

    for _, fn, b in functions(tree):
        if not 0x1003 <= fn <= 0x10FF:
            continue
        locals_by_unit = {}
        body = tree[b]
        original = text.insts_from_tree([body])
        substitute(body, locals_by_unit)
        if not locals_by_unit:
            continue
        assert not any(t in (ssd.T_VAR, ssd.T_PTR) and v < len(locals_by_unit)
                       for inst in original for t, v in inst.args)
        setup = []
        for unit, local in locals_by_unit.items():
            setup.extend([call(0x7001, {'ptr':local}, unit),
                          call(0x6008, expr(0x7004, expr(0x4041, unit), 1)),
                          {'block':[call(0x7001, {'ptr':local}, expr(0x406A, 1, roles[unit]))]}])
        body['block'][:0] = setup


def story_game_over(tree):
    bodies = {fn: tree[b]['block'] for _, fn, b in functions(tree)}
    defeat, = (fn for fn, body in bodies.items() if body[-2:] == [call(0x307C), call(0x4016, 1)])
    full_time, = (body for body in bodies.values() if body and body[-1] == {'block': [call(defeat)]}
                  and body[0].get('op') == 0x3070)
    # The optional kickoff scene sets bit 4096 only when the original cast starts.
    lost = expr(0x7002, expr(0x406C))
    condition = full_time[-2]
    if condition == call(0x6008, lost):
        return
    masks = [expr(0x700F, {'var': name}, 4096) for name in ('F1', 'F5', 'F6')]
    assert any(condition == call(0x6008, expr(0x700F, expr(0x7003, mask, 4096), lost)) for mask in masks)
    full_time[-2] = call(0x6008, lost)


def gate_scenes(tree, match):
    story_game_over(tree)
    participants = PARTICIPANTS[match]
    active = [expr(0x7003,expr(0x4041,unit),1) for unit in participants]
    while len(active)>1:
        active = [expr(0x700F,*active[i:i+2]) if i+1<len(active) else active[i] for i in range(0,len(active),2)]
    hooks = list(functions(tree))
    first = next(i for i,fn,b in hooks if fn==4099)
    for i,fn,b in reversed(hooks):
        if i < first or fn > 0x10ff:
            continue
        body = tree[b]['block']
        if match == 11 and fn == 4099 and any(n.get('op')==0x600a for n in body):
            start = next(j for j,n in enumerate(body) if n.get('op')==0x600a)
            end = next(j for j,n in enumerate(body) if n.get('op')==0x3004)
            del body[start:end]
        if match == 11 and fn == 4100:
            body[:] = [n for n in body if n.get('op') not in (0x403F,0x412D,0x4120)]
        if fn == 4100:
            continue
        if b==i+1:
            tree.insert(b,call(0x6012,active[0]))
        elif active[0] not in tree[i+1]['args']:
            tree[i+1]['args'].append(active[0])


def add_rewards(tree, rewards):
    wins = []
    for i,fn,b in functions(tree):
        if fn==4115 and b==i+2 and expr(0x7003,{'var':'G9'},1) in tree[i+1]['args']:
            wins.append(tree[b]['block'])
    win, = wins
    win[:0] = [reward for reward in rewards if reward not in win]


def encode(tree):
    ins = text.insts_from_tree(tree)
    assert all(i.op not in (0x6001,0x6002) or ins[i.args[1][1]-1].args[1][1]==j for j,i in enumerate(ins,1))
    result = ssd.serialize(ins)
    assert ssd.parse(result,False)==ins
    return result


def update_scripts(source):
    rewards = {}
    for name in ('mch','eve'):
        records = dict(story.read_archive(source/(name+'.pkb'),source/(name+'.pkh')))
        changed = 0
        for key,data in records.items():
            if name=='mch' and key-34010000 not in PARTICIPANTS and key-34010000 not in FIELD_ROLES:
                continue
            if name=='eve' and not (key in rewards or key in (TEAM_SELECTION,32011800,32011850)
                    or '強制コマンド'.encode('cp932') in data or DEFAULT in data):
                continue
            ins = ssd.parse(data,False)
            if name=='eve' and key not in rewards and key not in (TEAM_SELECTION,32011800,32011850) and '強制コマンド'.encode('cp932') not in data:
                for i in ins:
                    if i.op==0x40f3 and i.args==[(1,1),(1,1)]:
                        i.args[0]=(1,TEAM)
                records[key]=ssd.serialize(ins)
            else:
                tree = text.tree_from_insts(ins)
                assert text.insts_from_tree(tree)==ins
                free_lineup(tree,key)
                if name=='mch' and key-34010000 in FIELD_ROLES:
                    use_field_players(tree, key-34010000)
                elif name=='mch':
                    match = key-34010000
                    grants = [call(0x4059,i.args[0][1],i.args[1][1]) for i in ins if i.op==0x4059]
                    movies = [call(0x40B8, movie) for movie in SKIPPABLE_MOVIES.get(match, ())]
                    rewards[EVENTS[match]]=grants + movies
                    gate_scenes(tree,match)
                elif key==TEAM_SELECTION:
                    set_starting_lineup(tree)
                elif key in rewards:
                    add_rewards(tree,rewards[key])
                records[key]=encode(tree)
            changed += records[key]!=data
        with tempfile.TemporaryDirectory() as temp:
            targets=[Path(temp)/(name+ext) for ext in ('.pkb','.pkh')]
            story.pack(records.items(),*targets)
            assert dict(story.read_archive(*targets))==records
            for path in targets:
                dest=story.SCRIPTS/path.name
                if dest.read_bytes()!=path.read_bytes():
                    dest.write_bytes(path.read_bytes())
        print(name, changed,'scripts changed',flush=True)
    return rewards


def game_data(rewards):
    game = GameData()
    players = game.load_players()
    by_no = {p['unitNo']:p for p in players}
    for grants in rewards.values():
        for grant in grants:
            if grant['op'] != 0x4059:
                continue
            unit,cmd = [a['int'] for a in grant['args']]
            p = by_no[unit]
            if cmd not in [p[f'learn{i}Command'] for i in range(4)]:
                slot = {(1,425):2,(1,410):3,(10,259):3,(30,241):2,(2381,428):2}[unit,cmd]
                assert p[f'learn{slot}Command'] >= 466
                p[f'learn{slot}Command'] = cmd
                p[f'learn{slot}Level'] = 100
                p[f'learn{slot}Grade'] = 0
    game.save_players(players)
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema,row,raw)
    for i in range(1,len(raw)//48):
        address = i*48+6
        wear, = struct.unpack_from('<H',raw,address)
        if wear != 479 and i not in range(1,5):
            continue
        assert wear in (479,481,483,WEAR)
        struct.pack_into('<H',raw,address,WEAR)
    assert struct.unpack_from('<H',raw,24*48)[0]==55 and struct.unpack_from('<H',raw,24*48+12)[0]==14
    size = table.record_size(schema)
    game.save_simple('games.json',[table.decode_record(schema,raw,i) for i in range(0,len(raw),size)])


if __name__=='__main__':
    from great_valley_recruits import install_recruits

    if sys.argv[1] != '--recruits':
        game_data(update_scripts(Path(sys.argv[1])))
    install_recruits()
