"""Set up story exclusives, Shroud and postgame Japan scouting at the player connection machine."""
import struct
import tempfile
from pathlib import Path

from great_valley import DATA, UNITS
from mirror_leo import MIRROR, NICKNAME
from gv_script import rewrite_script
from story_archive import pack, read_archive, ssd, text
from great_valley_story import call, encode, expr

LOGIC = DATA / 'logic'
RECRUITS = UNITS[11:16]
SCOUT_EVENT = 33000000
SHROUD = UNITS[16:]
SHROUD_LEVEL = 34
RAIMON_STUDENT = 36156509
STUDENT_QUESTION = 'シュラウド対戦ルートに挑戦する？'
SHROUD_ENCOUNTERS = ((3611, 105), (3706, 219))
SHROUD_NAMES = (('サーレム', 'さーれむ'), ('バルテミ', 'ばるてみ'))
PRINCIPAL = 36110526
ROUTE_QUESTION = 'シュラウドルートに挑むかい？\\n「いいえ」で通常ルートだよ。'
MACHINE = 35130473
CHAPTER_FOUR = 31040000
UNSEARCHABLE = 255
POSTGAME_TIER = 211
G_MART_SCOUT = 3648
STORY_MOVES = {
    1: (429, 425, 410), 2: (236,), 10: (254, 259), 11: (239,), 30: (241,),
    2338: (184,), 2381: (428,), 2404: (235,), 2472: (237,), 3001: (240, 160, 238),
    3002: (225,), 3005: (344,), 3006: (315,),
}
# Name search folds voiced kana, mapping the ba series to the pa series.
SEARCH_KANA = str.maketrans('がぎぐげござじずぜぞだぢづでどばびぶべぼ', 'かきくけこさしすせそたちつてとぱぴぷぺぽ')
JAPAN = {
    1: 'よし！　みんなでサッカーやろうぜ！',
    2: 'サイドはオレにまかせてくれ！',
    3: 'どんなシュートも止めてみせるッス！',
    2404: 'でっかい波に乗っていこうぜ！',
    2352: 'にししっ！　おもしろくなりそうだ！',
    2472: '困ったときはオレを頼ってくれよ！',
    3002: 'オレがゴールを守りぬいてみせる。|よろしく頼むぜ。',
    30: 'おまえたちの試合は見ていた。|今度はオレも力を貸そう。',
    3004: 'キミたちとプレーしてみたかったよ。',
    3001: 'はい！|ゴールはボクに任せてください！',
    10: 'いいだろう。|パスが来たら必ず決めてみせる。',
    2381: 'よろしくお願いします！|どんどん打ってきてください！',
    3005: 'へっ　オレを使いこなせるかな？',
    2338: 'うん！　いっしょに風になろうよ！',
    3006: 'よーし！　練習なら付き合うよ！',
    5: 'オレにまかせるでやんす！',
    11: 'エースの座はゆずらねえぞ！',
    31: 'さっそく連携の練習をしよう！',
}
G_MART_RECRUITS = {**JAPAN, MIRROR: 'トン、トン！　今度はずっと|いっしょにプレーしようぜ！'}
QUESTION = '名前で選手を探しますか？\\n「いいえ」で人脈システムへ。'


def name_search(script, messages):
    tree = text.tree_from_insts(ssd.parse(script, False))
    talk = tree[-1]['block']
    if QUESTION.encode('cp932') in messages:
        assert call(0x2029) in talk[6]['block'][4]['block']
        return script, messages
    body = QUESTION.encode('cp932') + b'\0'
    body += bytes(-len(body) % 4)
    size = len(body) + 4
    prompt = call(0x301D, {'str': f'@{len(messages)},{size}'})
    prompt['wait'] = 0
    board = talk[-4]['block']
    assert board[2] == call(0x202E) and talk[-1] == call(0x2013)
    # The stock search and results functions share F4, G15 and G16 with the board.
    search = [call(0x3005, 0), call(0x301E), call(0x2029),
              call(0x6008, expr(0x7004, {'var': 'F4'}, 52)),
              {'block': [call(0x202A)]}, *board[4:10], call(0x2013), call(0x6010)]
    available = expr(0x700F, expr(0x7008, {'var': 'G6'}, CHAPTER_FOUR),
                     expr(0x7005, {'var': 'G14'}, 3))
    talk[5:5] = [call(0x6008, available), {'block': [
        call(0x301C, 5, 1, 0, 0, 0, 0), prompt, call(0x3057),
        call(0x6008, expr(0x4020)), {'block': search},
    ]}]
    return encode(tree), messages + struct.pack('>I', size) + body


def route_choice(script, messages):
    if ROUTE_QUESTION.encode('cp932') in messages:
        return script, messages
    tree = text.tree_from_insts(ssd.parse(script, False))
    blocks = [node['block'] for node in tree if 'block' in node]
    talk, = (body for body in blocks if any(n.get('op') == 0x30F5 for n in body))
    result, = (body for body in blocks if body[-2:] == [call(0x4097), call(0x201E)])
    menu = talk[7]['block']
    assert menu[2] == call(0x2041)
    body = ROUTE_QUESTION.encode('cp932') + b'\0'
    body += bytes(-len(body) % 4)
    size = len(body) + 4
    prompt = call(0x301D, {'str': f'@{len(messages)},{size}'})
    prompt['wait'] = 0
    clear = call(0x7001, {'ptr': 'G63'}, 0)
    menu[1:1] = [clear, talk[3], prompt, call(0x3057), call(0x6008, expr(0x4020)),
                 {'block': [call(0x7001, {'ptr': 'G63'}, 669)]}, call(0x301E)]
    talk[-1]['block'].insert(0, clear)
    result.insert(-1, clear)
    return encode(tree), messages + struct.pack('>I', size) + body


def gate_route(script, messages, principal):
    if STUDENT_QUESTION.encode('cp932') in messages:
        return script, messages, principal
    board = text.tree_from_insts(ssd.parse(principal, False))
    event, = (n for n in board if any(i.get('op') == 0x30F5 for i in n.get('block', [])))
    talk = event['block']
    menu = talk[7]['block']
    start = menu.index(call(0x2041)) - 1
    assert menu[start] == call(0x3005, 0)
    launch = menu[-1]['block']
    assert launch[3] == call(0x3013, 0, 0, 1000)
    direct = [*talk[:3], *menu[start:-1], {'block': launch[3:]}, talk[-2],
              {'block': [call(0x7001, {'ptr': 'G63'}, 0), call(0x3004, 0), call(0x201E)]}]
    event['block'] = [call(0x6008, expr(0x7003, {'var': 'G63'}, 669)),
                      {'block': direct}, call(0x600C, 1), {'block': talk}]
    script, messages = route_prompt(script, messages, STUDENT_QUESTION, 669)
    return script, messages, encode(board)


def route_prompt(script, messages, question, team):
    tree = text.tree_from_insts(ssd.parse(script, False))
    original = tree[1]['block']
    speaker = original[1]['block'][0]
    body = question.encode('cp932') + b'\0'
    body += bytes(-len(body) % 4)
    size = len(body) + 4
    prompt = call(0x301D, {'str': f'@{len(messages)},{size}'})
    prompt['wait'] = 0
    accept = [call(0x301E), call(0x7001, {'ptr': 'G63'}, team), call(0x3003, 1, PRINCIPAL, 4131)]
    tree[1]['block'] = [speaker, prompt, call(0x3057), call(0x6008, expr(0x4020)),
                        {'block': accept}, call(0x600C, 1), {'block': [call(0x301E), *original]}]
    return encode(tree), messages + struct.pack('>I', size) + body


def g_mart_scout(script, messages, unit):
    script, messages = rewrite_script(script, messages, lines={
        4: 'グレイトヴァリーに|スカウトする？',
        5: G_MART_RECRUITS[unit],
        6: 'また声をかけてくれよ。',
        10: 'はいはい　もしもし！|グレイトヴァリーですね！',
    })
    if unit in STORY_MOVES:
        tree = text.tree_from_insts(ssd.parse(script, False))
        recruit = call(0x2003, {'var': 'G15'}, 5, {'var': 'G16'}, 0, 0)
        accepted, = (node['block'] for node in tree[-1]['block'] if recruit in node.get('block', []))
        after = accepted.index(recruit) + 1
        accepted[after:after] = [
            call(0x6008, expr(0x7004, expr(0x4041, unit), 0)),
            {'block': [call(0x4059, unit, move) for move in STORY_MOVES[unit]]},
        ]
        script = encode(tree)
    return script, messages


def board_nodes(data):
    offset = 2
    for index in range(struct.unpack_from('<H', data)[0]):
        start = offset
        row = struct.unpack_from('<9H', data, offset)
        offset += 18
        if row[6] == 2:
            offset += 4
        elif row[6] == 3:
            offset += 6 + struct.unpack_from('<H', data, offset+4)[0]
        yield index, row, data[start:offset]


def story_board(data, levels):
    # Reuse a chapter-clear marker at Meiji's leaf, keeping all saved node indices.
    nodes = list(board_nodes(data))
    marker = next(raw for _, row, raw in nodes if row[6] == 3 and row[0] >> 8 == 140)
    leaf, = (i for i, row, _ in nodes if row[3:5] == (384, 504))
    _, row, old = nodes[leaf]
    replacement = bytes([row[0] & 255]) + marker[1:6] + old[6:10] + marker[10:]
    if old == replacement:
        assert struct.unpack_from('<HH', levels, 2 + leaf*4) == (0, 8)
        return data, levels
    assert row[5:7] == (RECRUITS[0], 1)
    assert struct.unpack_from('<HH', levels, 2 + leaf*4) == (RECRUITS[0], 32)
    offset = 2 + sum(len(raw) for _, _, raw in nodes[:leaf])
    levels = bytearray(levels)
    struct.pack_into('<HH', levels, 2 + leaf*4, 0, 8)
    return data[:offset] + replacement + data[offset+len(old):], bytes(levels)


def install_recruits():
    search = LOGIC / 'usearch.dat'
    scout = LOGIC / 'ScoutData.dat'
    index = bytearray(search.read_bytes())
    offsets = {struct.unpack_from('<H', index, p+36)[0]: p for p in range(0, len(index), 44)}
    # Keep the old encounters loadable for saves with an outstanding request.
    for unit in RECRUITS:
        target = offsets[unit]
        index[target+38] = UNSEARCHABLE
        index[target+43] &= 1
    assert all(index[p+38] != 203 for p in offsets.values())
    for unit, (source, _), (name, reading) in zip(SHROUD, SHROUD_ENCOUNTERS, SHROUD_NAMES, strict=True):
        target = offsets[unit]
        struct.pack_into('<16s18s', index, target, name.encode('cp932'), reading.encode('cp932'))
        index[target+38] = 201
        index[target+40] = index[offsets[source]+40]
        index[target+43] = 2
    for unit in JAPAN:
        target = offsets[unit]
        assert index[target+38] in (255, POSTGAME_TIER)
        reading = index[target+16:target+34].split(b'\0')[0].decode('cp932')
        plain = reading.translate(SEARCH_KANA)
        struct.pack_into('<18s', index, target+16, plain.encode('cp932'))
        index[target+38] = POSTGAME_TIER
        index[target+40] = index[offsets[G_MART_SCOUT]+40]
    target = offsets.get(MIRROR)
    if target is None:
        target = next(p for p in range(0, len(index), 44) if index[p+36:p+38] == bytes(2))
    reading = 'かげれお'.translate(SEARCH_KANA)
    struct.pack_into('<16s18sBBH6B', index, target, NICKNAME.encode('cp932'), reading.encode('cp932'),
                     0, 1, MIRROR, UNSEARCHABLE, 3, index[offsets[G_MART_SCOUT]+40], 0, 1, 2)
    tiers = bytearray(scout.read_bytes())
    struct.pack_into('<HH', tiers, 2 + 202*4, SHROUD_LEVEL, 100)
    board, levels = LOGIC / 'JinmyakuData.dat', LOGIC / 'JinmyakuLV.dat'
    nodes, costs = story_board(board.read_bytes(), levels.read_bytes())
    updates = {search: index, scout: tiers, board: nodes, levels: costs}
    archives = {}
    for name in ('eve', 'evet'):
        paths = [DATA / 'script' / (name + ext) for ext in ('.pkb', '.pkh')]
        archives[name] = dict(read_archive(*paths))
    events, messages = archives['eve'], archives['evet']
    source = SCOUT_EVENT + G_MART_SCOUT
    for unit in G_MART_RECRUITS:
        code = SCOUT_EVENT + unit
        events[code], messages[code] = g_mart_scout(events[source], messages[source], unit)
    events[MACHINE], messages[MACHINE] = name_search(events[MACHINE], messages[MACHINE])
    events[PRINCIPAL], messages[PRINCIPAL] = route_choice(events[PRINCIPAL], messages[PRINCIPAL])
    events[RAIMON_STUDENT], messages[RAIMON_STUDENT], events[PRINCIPAL] = gate_route(
        events[RAIMON_STUDENT], messages[RAIMON_STUDENT], events[PRINCIPAL])
    with tempfile.TemporaryDirectory() as temp:
        for name, records in archives.items():
            paths = [DATA / 'script' / (name + ext) for ext in ('.pkb', '.pkh')]
            for unit, (source, team) in zip(SHROUD, SHROUD_ENCOUNTERS, strict=True):
                event = records[SCOUT_EVENT + source]
                if name == 'eve':
                    instructions = ssd.parse(event, False)
                    battles = [i for i in instructions if i.op in (0x2009, 0x200A)
                               and len(i.args) == 3 and i.args[0] == (1, 332)]
                    assert battles
                    for battle in battles:
                        battle.args[1] = (1, team)
                    event = ssd.serialize(instructions)
                records[SCOUT_EVENT + unit] = event
            targets = [Path(temp) / p.name for p in paths]
            pack(sorted(records.items()), *targets, compress=name == 'eve')
            assert dict(read_archive(*targets)) == records
            updates.update((p, t.read_bytes()) for p, t in zip(paths, targets))
    for path, payload in updates.items():
        if path.read_bytes() != payload:
            path.write_bytes(payload)


if __name__ == '__main__':
    install_recruits()
