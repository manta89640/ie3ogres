"""Apply Great Valley to the custom-moves opening and story scripts."""
import struct
import sys
import tempfile
from pathlib import Path

import skip_prologue as story
from great_valley import TEAM, WEAR, UNITS, MANUALS, GameData, table
from actscript import ssd, text

EVENTS = {6:32022000, 7:32031200, 9:32041600, 10:32052400, 11:32061700, 12:32061800, 15:32100800}
PARTICIPANTS = {6:(2404,3001), 7:(3001,10), 9:(2338,2,3005,3002,3001,1,3,3006,10),
                10:(1,30,3005), 11:(30,), 12:(2381,10,3004,3001), 15:(1,)}
RECOVERY = 35030050
CHAPTER_FOUR = 31040000
RECRUIT_LEVEL = 8
KINGDOM = 32091650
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
            if op in (0x40CC,0x40CD,0x40CE) or (op == 0x40CB and code in (32011000,32011800,32011850,32061730)):
                args[1] = {'int':0}
            if op == 0x40D3:
                args[0] = {'int':0}
            if op == 0x4073 and code in (32011000,32011800,32011850):
                del nodes[i]
                continue
            if op == 0x40F3 and args[1] == {'int':1} and args[0].get('int') in (1,15,16,17,54):
                args[0] = {'int':TEAM}
        i += 1


def new_game(tree):
    old = story.initial_team()
    old[1] = call(0x40F3,TEAM,1)
    if any(call(0x403E,UNITS[0],1,1) in part.get('block',[]) for part in tree):
        return
    start, = (part['block'] for part in tree if old[2] in part.get('block',[]))
    pos = start.index(old[2])-2
    assert start[pos:pos+len(old)] == old
    bench = (1,3,30,10,2381)
    lineup = UNITS[:11]+bench
    setup = old[:2]
    for n,u in enumerate(lineup,1):
        setup.extend((call(0x403E,u,1,n),call(0x4073,u,n)))
    for u in story.MATCH_LINEUP:
        if u not in bench:
            setup.append(call(0x403E,u,1))
        setup.append(call(0x40D1,u,1))
    party = (UNITS[0],UNITS[2],UNITS[7],UNITS[9])
    setup.extend(call(0x4022,u,0) for u in party)
    setup.append(call(0x4021,party[0],0))
    setup.extend(call(0x408A,u,n) for n,u in enumerate(party,1))
    setup += [call(0x40F4,UNITS[0]),call(0x404B,968)]
    start[pos:pos+len(old)] = setup


def gate_scenes(tree, match):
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
    if win[:len(rewards)]!=rewards:
        win[:0] = rewards


def encode(tree):
    ins = text.insts_from_tree(tree)
    assert all(i.op not in (0x6001,0x6002) or ins[i.args[1][1]-1].args[1][1]==j for j,i in enumerate(ins,1))
    result = ssd.serialize(ins)
    assert ssd.parse(result,False)==ins
    return result


def recovery_offers(script, messages, names):
    tree = text.tree_from_insts(ssd.parse(script, False))
    full = tree[1]['block'][1]['block']
    if 'block' in full[-2]:
        assert [i.args for i in ssd.parse(script, False) if i.op == 0x403E] == [
            [(1, unit), (1, RECRUIT_LEVEL)] for unit in UNITS[11:16]]
        first = full[-2]['block'][1]['block'][2]['args'][0]['str']
        messages = messages[:int(first[1:].split(',')[0])]
        del full[-3:-1]
    assert full[-1] == call(0x6010)
    level = str(RECRUIT_LEVEL).translate(str.maketrans("0123456789", "０１２３４５６７８９"))
    offers = []
    for unit in UNITS[11:16]:
        line = f'グレイトヴァリー　Ｌｖ{level}\\n{names[unit]}を　仲間にしますか？'
        body = line.encode('cp932') + b'\0'
        body += bytes(-len(body) % 4)
        size = len(body) + 4
        prompt = call(0x301D, {'str': f'@{len(messages)},{size}'})
        prompt['wait'] = 0
        messages += struct.pack('>I', size) + body
        offers.extend([
            call(0x6008, expr(0x7003, expr(0x4041, unit), 0)),
            {'block': [
                call(0x306B, 4), call(0x301C, 5, 1, 0, 0, 0, 0), prompt, call(0x3057),
                call(0x6008, expr(0x4020)), {'block': [call(0x403E, unit, RECRUIT_LEVEL)]},
            ]},
        ])
    full[-1:-1] = [call(0x6008, expr(0x7008, {'var':'G6'}, CHAPTER_FOUR)), {'block': offers}]
    return encode(tree), messages


def install_recruits():
    archives = {}
    for name in ('eve', 'evet'):
        paths = [story.SCRIPTS / (name + ext) for ext in ('.pkb', '.pkh')]
        archives[name] = dict(story.read_archive(*paths))
    events, messages = archives.values()
    names = {p['unitNo']: p['nickname'] for p in GameData().load_players()}
    events[RECOVERY], messages[RECOVERY] = recovery_offers(events[RECOVERY], messages[RECOVERY], names)
    with tempfile.TemporaryDirectory() as temp:
        for name, records in archives.items():
            paths = [Path(temp) / (name + ext) for ext in ('.pkb', '.pkh')]
            story.pack(records.items(), *paths, compress=name == 'eve')
            assert dict(story.read_archive(*paths)) == records
            for path in paths:
                dest = story.SCRIPTS / path.name
                if dest.read_bytes() != path.read_bytes():
                    dest.write_bytes(path.read_bytes())


def update_scripts(source):
    rewards = {KINGDOM:[call(0x404B,i) for i in (959,979,502)]}
    for name in ('mch','eve'):
        records = dict(story.read_archive(source/(name+'.pkb'),source/(name+'.pkh')))
        changed = 0
        for key,data in records.items():
            if name=='mch' and key-34010000 not in PARTICIPANTS:
                continue
            if name=='eve' and not (key==story.CHAPTER_1 or key in rewards or key in (32011000,32011800,32011850)
                    or '強制コマンド'.encode('cp932') in data or DEFAULT in data):
                continue
            ins = ssd.parse(data,False)
            if name=='eve' and key!=story.CHAPTER_1 and key not in rewards and key not in (32011000,32011800,32011850) and '強制コマンド'.encode('cp932') not in data:
                for i in ins:
                    if i.op==0x40f3 and i.args==[(1,1),(1,1)]:
                        i.args[0]=(1,TEAM)
                records[key]=ssd.serialize(ins)
            else:
                tree = text.tree_from_insts(ins)
                assert text.insts_from_tree(tree)==ins
                free_lineup(tree,key)
                if name=='mch':
                    match = key-34010000
                    grants = [call(0x4059,i.args[0][1],i.args[1][1]) for i in ins if i.op==0x4059]
                    rewards[EVENTS[match]]=grants
                    gate_scenes(tree,match)
                elif key==story.CHAPTER_1:
                    new_game(tree)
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
    for key, grants in rewards.items():
        if key==KINGDOM:
            continue
        for grant in grants:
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
    bonus = game.doc('clbonus.json')['entries']
    assert bonus[14]['dropItems'] in ([959,979,502],list(MANUALS))
    bonus[14].update(dropItems=list(MANUALS),dropRates=[100]*3,extraDropRates=[0]*3)
    game.save_simple('clbonus.json',bonus)


if __name__=='__main__':
    if sys.argv[1] != '--recruits':
        game_data(update_scripts(Path(sys.argv[1])))
    install_recruits()
