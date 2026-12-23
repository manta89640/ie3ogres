"""Build the optional Daybreak exhibition after Orpheus in Chapter 8."""
import struct
import tempfile
from pathlib import Path

from great_valley import GameData, TEAM as VALLEY_TEAM, UNITS, WEAR, YOROI, table
from great_valley_story import TEAM_SELECTION, set_starting_lineup, call, encode, expr, functions, ssd, story, text
import mirror_leo
from shroud_academy import CAPTAIN, DAYBREAK, KEEPER, SHROUD_LEVEL, TEAM, WEAR as SHROUD_KIT

ORPHEUS = 32081150
MIRROR = mirror_leo.MIRROR
PRACTICE_SCRIPT = 34010713
MATCH_SCRIPT = 34010712
TRAINING, REVIEW_ENGLAND, REVIEW_USA, ARRIVAL = 42, 43, 44, 45
EXHIBITION, ENGLAND, USA = 712, 713, 714
AFTER_MATCH = 50
TRAINING_QUESTION = 'ロングシュート対策を選ぶ？|いいえ　でパス対策だ！'
EDGAR, MARK = 3090, 3149
BIANCA, LEO = UNITS[6], mirror_leo.LEO
SANADA = 431
QUESTION = 'シュラウドの挑戦を受ける？'
KARYU, TRICK = UNITS[0], UNITS[9]
CAST = {YOROI: WEAR, LEO: WEAR, CAPTAIN: SHROUD_KIT, KEEPER: SHROUD_KIT}


VALLEY = {unit: WEAR for unit in (YOROI, KARYU, TRICK, BIANCA, LEO, MIRROR)}
KITS = {**CAST, **VALLEY, EDGAR: 497, MARK: 505, SANADA: SHROUD_KIT}


def fixture():
    game = GameData()
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    data = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, data)
    for match, team, level, field in ((EXHIBITION, TEAM, SHROUD_LEVEL, DAYBREAK),
                                     (ENGLAND, 50, 32, 102), (USA, 53, 32, 105)):
        start = 48*match
        assert struct.unpack_from('<H', data, start)[0] in (0, team)
        data[start:start+46] = data[702*48:702*48+46]
        struct.pack_into('<HBBHH', data, start, team, 1, level, field, WEAR)
        struct.pack_into('<H', data, start+12, 0)
        struct.pack_into('<I', data, start+20, MATCH_SCRIPT if match == EXHIBITION else PRACTICE_SCRIPT)
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, data, i) for i in range(0, len(data), size)])


def fixed(number):
    return {'fixed': round(number*4096)/4096}


def camera(x, z, angle, duration=0):
    return [call(0x3062, 3, fixed(x), fixed(.14), fixed(z), int(bool(duration)), fixed(duration)),
            call(0x3063, 2, fixed(-32), fixed(angle), fixed(0), 0, fixed(0))]


def assemble(arrival):
    cast = [(LEO, 0, 6.25, 90), (YOROI, 1.35, 5.7, 90),
            (CAPTAIN, .1, 11 if arrival else 8.3, 270), (KEEPER, 1.55, 12 if arrival else 8.95, 270)]
    stage = [call(0x3058, unit, 1, CAST[unit]) for unit in CAST]
    for unit, x, z, angle in cast:
        stage += [call(0x305A, unit, 1, fixed(x), fixed(.14), fixed(z)), call(0x305C, unit, 1, fixed(angle))]
    stage += [call(0x2019, LEO, 1), *camera(.6, 6 if arrival else 7.4, 315),
              call(0x3011, 0, {'str': 'E201' if arrival else 'E303'}, 500), call(0x3012, 0, 0),
              call(0x3004, 0, 20)]
    return stage


def exit_scene(cast=CAST):
    return [call(0x3013, 0, 0, 500), call(0x3005, 0, 20)] + [call(0x3059, unit, 1) for unit in cast]


class Dialogue:
    def __init__(self, messages):
        self.data = bytearray(messages)

    def window(self, line):
        assert all(0 < len(part) <= 18 for part in line.split('|')), line
        body = line.replace('|', r'\n').encode('cp932') + b'\0'
        body += bytes(-len(body) % 4)
        size = len(body)+4
        window = call(0x301D, {'str': f'@{len(self.data)},{size}'})
        self.data.extend(struct.pack('>I', size)+body)
        return window

    def say(self, unit, line, question=False):
        window = self.window(line)
        side = 1 if unit in VALLEY else 2
        window['wait'] = int(not question)
        return [call(0x301A, 1, unit, 0, side, KITS[unit]), window, call(0x3057 if question else 0x301E)]

    def scene(self, *lines):
        return [node for unit, line in lines for node in self.say(unit, line)]


def squad():
    game = GameData()
    teams = game.load_teams()
    next(team for team in teams if team['code'] == VALLEY_TEAM)['captainUnitNo'] = YOROI
    game.save_teams(teams)
    players = game.load_players()
    leo = next(p for p in players if p['unitNo'] == LEO)
    mirror = dict(leo, unitNo=MIRROR, faceNo=MIRROR, facePal2D=MIRROR, nickname='カゲレオ', fullname='鏡の世界のレオ',
                  furiganaName='かがみのせかいのれお', description='[鏡/かがみ]の[世界/せかい]から[来/き]た　もうひとりのレオ。\n[左足/ひだりあし]のドリブルで　[仲間/なかま]を[助/たす]ける。')
    slot = next((p for p in players if p['unitNo'] == MIRROR), players[-1])
    assert slot['unitNo'] == 0 or slot['nickname'] == mirror['nickname']
    slot.update(mirror)
    game.save_players(players)
    mirror_leo.install()


BLOOM, WALL, TWIN, INFERNO = 905401, 905402, 905403, 905404
SLIDE, BLOOM_KEEPER, BLOOM_NET = 905405, 905406, 905407
INFERNO_KEEPER, INFERNO_NET = 905408, 905409
TACKLE_DELAY = 19
SALEM = 32768 + CAPTAIN


def scripted_finish(source, command, keeper_side=None):
    def shot_case(nodes, depth):
        start = nodes.index(call(0x600D, depth, command)) + 1
        return nodes[start:nodes.index(call(0x600E, depth), start)]

    tree = text.parse_text(source)
    body = tree[1]['block']
    setup = shot_case(body[2]['block'], 2)
    impact = body[4]['block']
    if keeper_side is not None:
        impact[:impact.index(call(0x3047))] = [call(0x7001, {'ptr':'L1'}, expr(0x401B, keeper_side))]
    switch = impact.index(call(0x600B, {'var':'L4'}))
    timeline = shot_case(impact[switch+1]['block'], 3)
    if keeper_side is None:
        # The scripted goal goes straight to dialogue without the normal BGM restart.
        frames = timeline[1]['block']
        for i in range(len(frames)-2, -1, -2):
            cues = frames[i+1]['block']
            cues[:] = [cue for cue in cues if cue.get('op') != 0x3013]
            if not cues:
                del frames[i:i+2]
    impact[switch:switch+2] = timeline
    assert setup[-1] == call(0x7001, {'ptr':'L4'}, command)
    assert impact[-1] == call(0x6010, 0)
    tree[1]['block'] = setup[:-1] + impact[:-1]
    return text.format_tree(tree)


def actions():
    folder = story.SCRIPTS/'act'
    manifest = folder/'pack.json'
    scripts = {}
    for event, source, args in [
            (BLOOM, 109910, {1: SALEM, 4: 475}),
            (WALL, 109939, {1: YOROI, 2: 'op_406a(1, 2)', 3: 'op_406a(1, 4)', 5: 473}),
            (TWIN, 109790, {1: LEO, 2: MIRROR, 3: SALEM, 4: 486}),
            (INFERNO, 109780, {1: LEO, 2: TRICK, 3: MIRROR, 5: 487}),
            (SLIDE, 102010, {1: BIANCA, 2: 32768+SANADA, 4: 122})]:
        script = (folder/f'act{source:08}.act').read_text()
        for local, value in args.items():
            prefix = f'    set &L{local}, '
            assignment, = [line for line in script.splitlines() if line.startswith(prefix)]
            script = script.replace(assignment, prefix+str(value))
        if event == WALL:
            start = script.index('    if eq(op_4119()')
            script = script[:start] + '    load_sprite 1, "mbv_c004"\n' + script[script.index('    set_sprite_pos 1,'):]
            script = script[:script.index('    if eq(op_4119()')] + '    op_4060 L1\n    op_304c\n}\n'
        if event in (TWIN, SLIDE):
            sound = 31 if event == TWIN else 32
            script = script[:script.index('    if eq(op_4013()')] + f'    play_se 0, {sound} &\n' + script[script.index('    free_player L1'):]
            script = script[:script.index('    switch op_401a()')] + '    op_304c\n}\n'
        scripts[event] = script
    keeper = (folder/'act00100001.act').read_text()
    net = (folder/'act00120000.act').read_text()
    for command, side, struggle, goal in ((475, 1, BLOOM_KEEPER, BLOOM_NET), (487, 2, INFERNO_KEEPER, INFERNO_NET)):
        scripts[struggle] = scripted_finish(keeper, command, side)
        scripts[goal] = scripted_finish(net, command)
    for event, script in scripts.items():
        name = f'act{event:08}.act'
        (folder/name).write_text(script)
        entry = f'        {{"code": {event}, "file": "{name}"}}'
        data = manifest.read_text()
        if entry not in data:
            manifest.write_text(data.replace('\n    ]', ',\n'+entry+'\n    ]'))


def script_tree(data):
    return text.tree_from_insts(ssd.parse(data, False))


def friendly(script):
    tree = script_tree(script)
    finish, = [tree[b]['block'] for _, fn, b in functions(tree) if fn == 4100]
    assert finish == [call(0x200C)]
    score = text.parse_text("""
if lt(op_4006(2), op_4006(1)) {
    set &G30, 1
}
else 1 {
    set &G30, 3
}
""")
    for _, fn, b in functions(tree):
        if fn in (4100, 4102):
            tree[b]['block'][:0] = score
    return tree


def match_script(script):
    tree = friendly(script)
    bodies = {fn: tree[b]['block'] for _, fn, b in functions(tree)}
    bodies[4099] += [call(0x40CD, BIANCA, 1), call(0x40CD, YOROI, 1), call(0x40CD, LEO, 1), call(0x40CD, TRICK, 1),
                     *text.parse_text('set &F3, 1\nop_4067 5')]
    dialogue = Dialogue(b'')
    say = dialogue.scene
    goal = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {SALEM}
op_40fd 1, op_4103({SALEM}), op_4104({SALEM})
fade_in 1
""") + say((KARYU, 'キャプテン！　そろそろ５分だよ！'),
           (YOROI, 'まだセンターラインだぞ。|そこから打つ気か！？'),
           (CAPTAIN, '時計を見ていていいのか？'),
           (LEO, 'よろいっ　足もとだっ！'),
           (CAPTAIN, 'デスブルーム！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {BLOOM}, 4097
call_external 3, {BLOOM_KEEPER}, 4097
call_external 3, {BLOOM_NET}, 4097
op_40e4 2
op_404e 2, add(op_4006(2), 1)
op_40c8 {SALEM}, 1, 5
op_3051
op_3053
op_3054
op_40fa 50, 100, 0, 2
op_3006 0
op_40e7 0
fade_in 1
""") + say((KARYU, '…つかんだよ。|両手で　ちゃんとつかんだのに…。'),
           (LEO, 'あのツル　グローブにまで…！'),
           (YOROI, 'レオ。さっきの　もう一ぺん。'),
           (LEO, 'へっ？　足もとだって…。'),
           (YOROI, 'それだ！　おまえの声で|ツルの下に　ボールが見えたんだ。'),
           (YOROI, '次は　ここで食い止める！|かりゅうまで行かせやしないぞ！')) + text.parse_text(f"""
fade_in 0
op_40c3 1, 1
op_40e5 0
op_40fd 0
set &F3, 2
op_4067 {TACKLE_DELAY}
""")
    injury = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {BIANCA}
op_40fd 1, op_4103({BIANCA}), op_4104({BIANCA})
fade_in 1
""") + say((BIANCA, 'レオ！　こっち！'),
           (LEO, '１回…　２回！　そこだっ！'),
           (SANADA, 'そのパスは　もう読んだぜ！|キラースライド！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {SLIDE}, 4097
op_3006 0
op_40e7 1
op_406b {BIANCA}, 3600, 1
op_4060 {TRICK}
fade_in 1
""") + say((BIANCA, 'あっ…！'),
           (SANADA, 'くっ…　雨で　止まれな…！'),
           (LEO, 'ビアンカッ！！'),
           (SANADA, 'しまった！　オレ　足を…！'),
           (BIANCA, '…レオ　ボールは？|ライン　割っちゃった？'),
           (LEO, 'ボールなんかいい！　つかまれ！'),
           (BIANCA, 'いいわよ　ひとりで…　いたっ！'),
           (TRICK, 'ボールはオレが拾った！|ビアンカは！？'),
           (YOROI, '無理するな！　トリック　下がれ！|前半は　オレたちでしのぐぞ！')) + text.parse_text("""
op_40fd 0
op_40e7 0
set &F3, 5
""")
    prompt = dialogue.window('ビアンカに代えて　カゲレオを|同じ位置に入れてください。|レオ　よろい　トリックも必要です。')
    bodies[4101] += [call(0x406B, BIANCA, 0)] + say(
        (BIANCA, 'ねえ　レオ。さっきのパス…|どこに出すか　わかった？'),
        (LEO, 'うん。おまえが２回　地面を|けったら　相手のうしろだろ？'),
        (BIANCA, '正解！　じゃ　後半も…'),
        (YOROI, 'ビアンカ。'),
        (BIANCA, '…わかってるわよ。|せっかく通じたのになあ…。'),
        (LEO, 'ん？　今　トン　トンって…|おい　痛むんだろ！？'),
        (BIANCA, '私じゃないわ。|ほら　あんたの足の下！'),
        (MIRROR, '…どいてくれよ！|いつまで　おれの頭に乗ってんだ！'),
        (LEO, 'うわあっ！　水たまりがしゃべった！'),
        (MIRROR, 'ぷはあっ！　まったく…|助けに来て　ふまれちゃったよ。'),
        (CAPTAIN, 'レオ！　どこをほっつき歩いてた！'),
        (LEO, 'えっ　オレ？'),
        (MIRROR, 'おれだよ。…久しぶりだな|サーレム。'),
        (CAPTAIN, 'そいつを吸収しろ。|おまえの分のユニフォームもある。'),
        (MIRROR, 'いらないよ。おまえも　今の|シュラウドも　大っきらいだ！'),
        (LEO, 'おまえたち…　仲間だったのか？'),
        (MIRROR, '鏡の世界じゃ　毎日こいつと|チーム分けで　ケンカしてたよ。'),
        (MIRROR, 'じゃんけんで勝つと　決まって|いちばんヘタな子を取るんだ。'),
        (CAPTAIN, '…あいつは　よく走った。'),
        (MIRROR, 'そうだよ！　おまえ　あいつに|何本だってパス出してたじゃないか！'),
        (MIRROR, 'なのに　今じゃ　ヘタなほうは|吸収しちまえって…　ふざけるな！'),
        (BIANCA, 'ねえ。今の　もう１回やって。'),
        (MIRROR, 'え？　ふ　ふざけるな…？'),
        (BIANCA, '足のほうよ！'),
        (MIRROR, 'ああ　これ？　トン　トン！'),
        (BIANCA, '…よろい。私の代わり　決めたわ。'),
        (YOROI, 'おう！　おい　こっちのユニフォーム|なら　着てくれるか？'),
        (MIRROR, '…いいのか？　おれが入ったら|そっちのレオは　どうするんだよ。'),
        (LEO, 'おまえ　そこから左へ抜けるか？'),
        (MIRROR, '目ぇつぶってたって　抜けるよ！'),
        (LEO, 'じゃ　オレは右だ！|ほら　早く着ろよ！'),
        (MIRROR, 'わ　わかったから　引っぱるなって！'),
        (YOROI, '後半は　レオがふたりだ！|頼んだぞ　カゲレオ！')) + text.parse_text(f"""
fade_out 0
op_40cd {BIANCA}, 0
if ne(op_406a(1, 16), 0) {{
    op_403f op_406a(1, 16), 1, 1
}}
op_403e {MIRROR}, 34, 16, 0, 1, 1
op_4120
set &F4, op_4072({BIANCA})
if or(lt(F4, 2), gt(F4, 11)) {{
    set &F4, 7
}}
op_412c 1
if ne(op_4041({MIRROR}), 0) {{
    while 1 {{
        fade_out 1
        wait 90
        op_2001 1, "edn_bg00", 0
        op_306b 4
        op_301c 5, 1, 0, 0, 0, 0
        op_301d "{prompt['args'][0]['str']}"
        op_301e
        fade_out 0
        op_2002 1, 0
        op_307e 25
        fade_out 0
        if and(and(eq(op_4072({MIRROR}), F4), eq(op_4041({BIANCA}), 2)), and(eq(op_4041({LEO}), 1), and(eq(op_4041({YOROI}), 1), eq(op_4041({TRICK}), 1)))) {{
            break 4
        }}
    }}
}}
op_412c 0
op_40cd {MIRROR}, 1
op_40cd {LEO}, 1
op_40cd {YOROI}, 1
op_40cd {TRICK}, 1
set &F3, 3
op_4067 0
""")
    second = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {SALEM}
op_40fd 0
fade_in 1
""") + say((CAPTAIN, 'また　そこに立つのか　よろい。'),
           (YOROI, 'ああ。今度は　よそ見しねえぞ。'),
           (CAPTAIN, 'デスブルーム！！'),
           (LEO, 'よろいっ　足もと！'),
           (MIRROR, 'まだだ！　２本目のツルが来るぞ！'),
           (YOROI, '…見えたっ！　ザ・ギャリソン！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {BLOOM}, 4097
call_external 3, {WALL}, 4097
op_3006 0
op_40e7 1
op_4060 {YOROI}
op_40fd 0
fade_in 1
""") + say((KARYU, 'やった！　今度は　ぼくのとこまで|来なかったぞ！'),
           (YOROI, 'それっ　レオ！'),
           (LEO, 'おうっ！'),
           (MIRROR, 'おうっ！'),
           (YOROI, 'あっ…　しまった！　どっちも…'),
           (LEO, 'そのまま来い　カゲレオ！'),
           (MIRROR, 'おう！　ツインらいおん！！')) + text.parse_text(f"""
fade_out 1
op_4060 {LEO}
op_40e7 0
op_3006 1
call_external 3, {TWIN}, 4097
op_3006 0
op_40e7 1
op_40fd 0
fade_in 1
""") + say((CAPTAIN, 'くっ！　右か…　左かっ！？'),
           (MIRROR, 'レオ！　トン　トン！'),
           (LEO, '…あそこだっ！'),
           (TRICK, 'おっそいぞーっ！|いつまで走らせんだよっ！'),
           (LEO, 'へへっ　今度はおまえの足もとだ！|決めろっ　トリック！！'),
           (TRICK, 'まかせとけっ！！'),
           (LEO, 'らいおうインフェルノ！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {INFERNO}, 4097
call_external 3, {INFERNO_KEEPER}, 4097
call_external 3, {INFERNO_NET}, 4097
op_40e4 1
op_404e 1, add(op_4006(1), 1)
op_40c8 {TRICK}
op_3051
op_3053
op_3054
op_40fa 50, 0, 0, 2
op_3006 0
op_40e7 0
fade_in 1
""") + say((TRICK, '入ったああっ！！|…おい　どっちが出したんだ？'),
           (LEO, 'ビアンカだよ！'),
           (MIRROR, 'ベンチ　見てみろよ。'),
           (BIANCA, 'こらーっ！　次は名前呼んでから|ふたりにパスしなさいよーっ！'),
           (YOROI, 'ははっ　ちゃんと聞こえてたか！|よしっ　もう１点行くぞ！')) + text.parse_text("""
fade_in 0
op_40c3 2, 1
op_40e5 0
op_40fd 0
set &F3, 4
""")
    for index, phase, nodes in ((45, 1, goal), (46, 2, injury), (47, 3, second)):
        tree += [call(0x3001, index, 4134), call(0x6012, expr(0x7003, {'var':'F3'}, phase)), {'block': nodes}]
    bodies[4100][:0] = text.parse_text(f"""
op_40cd {MIRROR}, 0
op_40cd {BIANCA}, 0
op_40cd {LEO}, 0
op_40cd {YOROI}, 0
op_40cd {TRICK}, 0
if eq(op_4041({MIRROR}), 1) {{
    op_4073 {BIANCA}, op_4072({MIRROR}), 1
}}
if ne(op_4041({MIRROR}), 0) {{
    op_403f {MIRROR}, 1, 1
    op_4120 1
}}
""")
    return encode(tree), bytes(dialogue.data)


def install():
    paths = {name:[story.SCRIPTS/(name+ext) for ext in ('.pkb', '.pkh')] for name in ('eve','evet','mch','mcht')}
    records = {name:dict(story.read_archive(*pair)) for name, pair in paths.items()}
    selection = script_tree(records['eve'][TEAM_SELECTION])
    set_starting_lineup(selection)
    event, messages = patch_event(records['eve'][ORPHEUS], records['evet'][ORPHEUS])
    base = records['mch'][34010000]
    match, commentary = match_script(base)
    updates = {'eve':{TEAM_SELECTION:encode(selection), ORPHEUS:event}, 'evet':{ORPHEUS:messages},
               'mch':{MATCH_SCRIPT:match, PRACTICE_SCRIPT:encode(friendly(base))}, 'mcht':{MATCH_SCRIPT:commentary}}
    with tempfile.TemporaryDirectory() as directory:
        for name, pair in paths.items():
            if all(records[name].get(k) == v for k, v in updates[name].items()):
                continue
            records[name].update(updates[name])
            temp = [Path(directory)/path.name for path in pair]
            story.pack(sorted(records[name].items()), *temp, compress=name in ('eve','mch'))
            assert dict(story.read_archive(*temp)) == records[name]
            for path, packed in zip(pair, temp, strict=True):
                path.write_bytes(packed.read_bytes())
    fixture()
    squad()
    actions()


def change_map(step, room):
    return [call(0x2017, step), call(0x4090, {'str':room}, -1, *[fixed(0)]*4)]


def kickoff(step, match):
    return [call(0x4058, 4), call(0x2017, step), call(0x7001, {'ptr':'G9'}, 0), call(0x2023, match)]


def branch(condition, yes, no):
    return [call(0x6008, condition), {'block':yes}, call(0x600C, 1), {'block':no}]


def choose(dialogue, question, yes, no):
    return dialogue.say(YOROI, question, True) + branch(expr(0x4020), [call(0x301E), *yes], [call(0x301E), *no])


def invitation(dialogue, continuation):
    say = dialogue.scene
    arrival = text.parse_text(f"""
timeline 0 {{
    at_frame 0 {{
        op_3062 3, 0.75, 0.139892578125, 7.5, 1, 80.0
    }}
    at_frame 0 {{
        op_3066 {CAPTAIN}, 1, 0.10009765625, 0.139892578125, 8.300048828125, 0.0400390625
    }}
    at_frame 14 {{
        op_3066 {KEEPER}, 1, 1.550048828125, 0.139892578125, 8.949951171875, 0.050048828125
    }}
}}
""")
    intro = [*assemble(True),
        *say((LEO, '…いち　にの…　あれっ？'),
             (YOROI, 'レオ！　みんな　もう寝たぞ。|いつまで窓にへばりついてんだ？'),
             (LEO, 'よろい！　ちょっと手ぇ貸して！'),
             (YOROI, 'またハイタッチか？　さっきは|オレだけ空振りして　みんなに|笑われたんだぞ。'),
             (LEO, '今度はちゃんとやるって！|窓のほう　見てろよ。せーのっ！')),
        call(0x3067, LEO, 1, fixed(.2), 12, fixed(.1)),
        *say((YOROI, '…おい。窓の中のオレだけ|また　空振りしたぞ。'),
             (LEO, 'だろ！？　あいつ　さっきから|オレが何やっても　知らん顔でさ。'),
             (YOROI, 'しっ！　指で何か書いてるぞ。'),
             (LEO, 'た…　す…　け…')),
        *arrival,
        *say((CAPTAIN, 'そこまでだ。窓から離れろ。'),
             (LEO, 'あっ！　消えちまった！'),
             (YOROI, 'おまえたち　何者だ！'),
             (CAPTAIN, 'シュラウドアカデミーの|キャプテン　サーレムだ。'),
             (KEEPER, 'おれは　バルテミ。|今のやつを　捜しに来たんだ。')),
        *camera(.2, 7.3, 45, 25),
        *say((CAPTAIN, '鏡の世界……そう言えば|おまえたちにも　わかるか？'),
             (LEO, '鏡の中にも　サッカーをする|オレたちが　いるのか！？'),
             (KEEPER, 'おれは向こうで　左ききだった。|こっちのおれは　右きき。'),
             (KEEPER, 'あいつとふたりでゴールに立ったら|おれたち　１点も取られなかった。'),
             (YOROI, 'そりゃそうだろ。試合じゃ|どっちかがベンチだけどな。'),
             (KEEPER, '…どっちも出たかったんだよ。'),
             (CAPTAIN, 'だから　こっちの自分を吸収した。'),
             (LEO, 'きゅ　吸収って…！？'),
             (CAPTAIN, '右も左も　あいつの両手で届く。|控えのキーパーは　もういらない。'),
             (CAPTAIN, '鏡の世界から来た　シュラウドの|１１人は　こうして完全になった。'),
             (YOROI, 'バルテミ。おまえといっしょに|ゴールを守ったやつは　今…？'),
             (KEEPER, '…こないだ　右へ飛んだときさ。|「ナイスキー！」って聞こえたんだ。'),
             (CAPTAIN, 'バルテミ。あれは観客の声だ。')),
        *camera(.7, 7.25, 315, 26),
        *say((LEO, 'さっきのやつは　オレと違う。|あいつ　助けてって書いてたぞ！'),
             (CAPTAIN, '鏡のレオは　最後のひとりだ。|試合の途中で　逃げ出した。'),
             (CAPTAIN, 'おまえの必殺技　らいおん。|あいつなら　逆の足で出せる。'),
             (CAPTAIN, '欲しくないか？　どちらへでも|抜ける　完全なドリブルが。'),
             (LEO, '……そりゃ　欲しいよ。'),
             (YOROI, 'レオ……。'),
             (LEO, 'だからさ！　あいつと練習したい。|コツを教えてもらうんだ！'),
             (CAPTAIN, 'ならば　夜明けスタジアムへ来い。|屋上のピッチは　雨で鏡になる。'),
             (CAPTAIN, '前半５分。俺が　おまえたちの|ゴールに　花を咲かせてやる。'),
             (YOROI, '時間まで　予告するのか！'),
             (CAPTAIN, 'その時間だけ　１１人で守っても|かまわんぞ。どうだ？'),
             (LEO, 'よろい。オレ　あの字の続きが|どうしても気になるんだ。'))]
    accept = [*say((YOROI, 'よし！　この勝負　受けて立つ！'),
                   (YOROI, 'ただし　あいつがどっちで戦うかは|あいつ自身に　決めさせろ。'),
                   (CAPTAIN, 'いいだろう。夜明けまで　待つ。'),
                   (KEEPER, '……窓の下を見てみな。|あいつ　続きを書いてたぜ。')),
              *camera(0, 6.1, 315, 24),
              *say((LEO, '「たすけて」……じゃない。|「たすけに　いく」！？'),
                   (YOROI, '助けに来るのは　向こうかよ！'),
                   (LEO, 'あははっ！　会いたくなってきた！'),
                   (YOROI, '…寝てる場合じゃないな。|レオ　おまえはみんなを起こせ！|オレは便せんとペンだ！'),
                   (LEO, 'こんなときに　手紙かよ！？')),
              *exit_scene(), *change_map(TRAINING, 'mr22b02')]
    decline = [*say((YOROI, 'すまん。今は　みんなを休ませる。|朝には空港へ　出発なんだ。'),
                    (LEO, 'じゃあ　あいつに伝えてくれ。|オレは　いつでも練習に付き合う！'),
                    (KEEPER, 'ふっ。今のは　聞こえたらしいぜ。'),
                    (LEO, 'あっ！　窓の向こうで|あいつが　手を上げてる！'),
                    (CAPTAIN, 'なら　今日は引き上げる。|…窓を閉めとけ。雨になるぞ。')),
               *exit_scene(), *continuation]
    return intro + choose(dialogue, QUESTION, accept, decline)


def stage(room):
    return [call(0x2034, room, expr(0x4027)), call(0x200F),
            *[call(0x3059, expr(0x4045, i), 0) for i in range(5)],
            *[call(0x3068, expr(0x4045, i), 0, 0) for i in range(5)]]


def pitch_camera(x, z, angle=-45, frames=0):
    return [call(0x3062, 3, fixed(x), fixed(-.76), fixed(z), int(bool(frames)), fixed(frames)),
            call(0x3063, 2, fixed(-31), fixed(angle), fixed(0), 0, fixed(0))]


def pitch(cast, song):
    positions = [(20.73,12.77,0), (19.57,11.95,0), (19.09,13.3,0), (20.07,14.11,0),
                 (22.76,12.81,180), (22.5,11.4,180), (23.3,13.95,180)]
    nodes = stage(65502)
    for unit, (x,z,angle) in zip(cast, positions):
        nodes.extend([call(0x3058, unit, 1, KITS[unit]), call(0x305A, unit, 1, fixed(x), fixed(.24), fixed(z)),
                      call(0x305C, unit, 1, fixed(angle))])
    return nodes + [call(0x2019, LEO, 1), *pitch_camera(20.83, 11.99),
                    call(0x3011, 0, {'str': song}, 500), call(0x3012, 0, 0), call(0x3004, 0, 20)]


def training(dialogue):
    say = dialogue.scene
    cast = [LEO, YOROI, BIANCA, TRICK, EDGAR, MARK]
    intro = [*pitch(cast, 'E305'),
        *say((TRICK, 'レオ！　足もと！　足もと！'),
             (LEO, 'それっ！'),
             (BIANCA, '…はい　私のとこに来ました。'),
             (TRICK, 'そこにいたのは３秒前だぞーっ！'),
             (LEO, 'だったら　もっと早く…　それっ！')),
        call(0x3066, LEO, 1, fixed(21.6), fixed(.24), fixed(13.25), fixed(.08)),
        *say((TRICK, 'うわっ！　顔だよ　顔！|オレの足　そんなに長くねえよ！'),
             (LEO, 'ちぇっ。左でけれりゃ|いちいち持ちかえずにすむのに…。'),
             (BIANCA, 'レオ　私の足　見て。|トンなら　足もと。'),
             (BIANCA, 'トン　トンなら　相手のうしろ。|私がける前に　走り出してね。'),
             (LEO, 'そっか！　トリック　もう１本！')),
        *pitch_camera(22, 12.5, 135, 26),
        *say((EDGAR, 'では　今度は私がマークにつこう。'),
             (MARK, 'おいおい　マークならここにいるぜ。'),
             (LEO, 'エドガー！　マークまで！|なんで　ここに！？'),
             (MARK, 'そっちのキャプテンが　手紙を|くれたのさ。読んでみようか？'),
             (YOROI, 'い　いや！　それはいい！'),
             (EDGAR, '「うちのレオが　世界一の|ドリブルを完成させます。」'),
             (MARK, '「相手になってくれる人　急募。|お礼は　食堂のプリンです。」'),
             (TRICK, 'おいっ！　まさか　オレの分も？'),
             (YOROI, '……あとで　買ってやるよ。')),
        call(0x3067, TRICK, 1, fixed(.18), 12, fixed(.1)),
        *pitch_camera(20.9, 12.5, -45, 20),
        *say((LEO, '…よろい。世界一って　おまえなあ。'),
             (YOROI, '「左足は世界一ヘタです」じゃ|来てくれないだろ。'),
             (LEO, 'なんだとおっ！？'),
             (EDGAR, '残念だが　朝食までに戻らないと|監督にしぼられるのは　私でね。'),
             (EDGAR, 'ロングシュートの相手なら|ナイツオブクィーンが引き受けよう。'),
             (MARK, 'さっきの合図　ためしてみるかい？|ユニコーンのパスも見せてやるよ！'),
             (YOROI, '悪いが　あと１試合しかできない。|レオ　どっちとやる？'))]
    england = say((LEO, 'あの予告のシュートを止めたい。|エドガー　頼む！'),
                  (YOROI, 'オレが正面をふさぐ！　レオは|後ろから　指示をくれ！'),
                  (EDGAR, 'よかろう！　私の剣を|受け止めてみせたまえ！'))
    usa = say((LEO, 'トリック！　今度こそ　おまえに|最高のパスを出してやる！'),
              (TRICK, 'プリンの分まで　走ってやるぜ！'),
              (MARK, 'よし！　オレたちのパスに|どこまで　ついて来られるかな？'))
    return intro + choose(dialogue, TRAINING_QUESTION,
                          england + exit_scene(cast) + kickoff(REVIEW_ENGLAND, ENGLAND),
                          usa + exit_scene(cast) + kickoff(REVIEW_USA, USA))


def result(dialogue, win, other):
    return branch(expr(0x7003, {'var':'G30'}, 1), dialogue.scene(*win), dialogue.scene(*other)) + [call(0x7001, {'ptr':'G30'}, 0)]


def review(dialogue, opponent):
    say = dialogue.scene
    cast = [LEO, YOROI, BIANCA, TRICK, opponent, KARYU]
    if opponent == EDGAR:
        lesson = [
            *result(dialogue, [(EDGAR, '降参だ。…ところで　レオ。|君は守備のときもよくしゃべるね。'),
                               (LEO, 'えっ　そっちまで聞こえてたのか？')],
                              [(LEO, 'くそっ！　もう一回だ！'),
                               (EDGAR, 'その前に　最後の守備を|思い出してくれ。')]),
            *say((EDGAR, 'レオ。最後に君は　よろいの|背中に向かって　何と叫んだ？'),
                 (LEO, '「右！」って……。'),
                 (YOROI, 'オレには「左！」と聞こえたぞ。'),
                 (KARYU, '左って叫んだのは　ぼくだよ。|ゴールの左が　あいてたんだ！'),
                 (TRICK, 'キャプテンは　そのまま|真ん中に突っ立ってたよな。'),
                 (YOROI, '突っ立ってたんじゃねえ！|ふたりとも　頼りにしたんだよ。'),
                 (EDGAR, '君があと半歩でも動いたら|その足もとを抜くつもりだった。'),
                 (YOROI, 'おっかねえなあ…　こっちは|右と左で　迷ってたんだぞ。'),
                 (LEO, '…よろい。じゃあ　次はオレが|動くほうを教えるよ！'),
                 (EDGAR, 'さて。約束のプリンを|いただいてから　失礼しよう。'))]
    else:
        lesson = [
            *result(dialogue, [(MARK, '負けたよ。あのパスが来るまで|トリックに　ぴったりついてたのに。'),
                               (TRICK, 'へへっ　あれは追いつけないぜ。|オレだって追いつかなかったもん。')],
                              [(MARK, 'おしいな！　あとちょっとで|トリックの足に届いたのに。'),
                               (TRICK, 'あと　くつ１個分だったのに！')]),
            *say((MARK, 'あのパス　誰に出したんだい？'),
                 (LEO, 'オレにだよ。トリックの横を|通して　自分で拾うつもりだった。'),
                 (TRICK, 'なにっ！？　だったら先に言え！|オレ　全力で追いかけたんだぞ！'),
                 (BIANCA, 'それで　マークも全力で|あなたを追ったわけね。'),
                 (MARK, 'おかげで　レオの前が|ガラ空きに　なったんだ。'),
                 (LEO, 'へへっ。あそこで　もう一人の|オレが走ってたら……。'),
                 (YOROI, 'どっちに渡るか　出したやつにも|わからないパスに　なるな！'),
                 (MARK, 'そいつは　見てみたいね！|プリンを食べながらさ！'))]
    return [*pitch(cast, 'E303'), *lesson,
            *pitch_camera(20, 13, -45, 20),
            *say((TRICK, 'プリンなら　ここに……あっ！？|スプーンが一本　足りないぞ！'),
                 (LEO, '……水たまりだ。見てくれ！'),
                 (BIANCA, 'スプーンの先で　誰かが|地面に　絵を描いてるわ。'),
                 (YOROI, '白と黒の勾玉が　くるっと…|じいちゃんの道場にある　陰と陽だ！'),
                 (LEO, 'あっ　こっちへ転がしてきたぞ！|よーし　それっ！')),
            call(0x3067, LEO, 1, fixed(.22), 13, fixed(.1)),
            *say((TRICK, 'おまえなあ！　泥がはねて|プリンに……あれっ？'),
                 (LEO, '向こうの足も　動いた！|オレと　反対の方へ！'),
                 (BIANCA, 'あっちのレオが　右へ行くと|こっちのレオは左へ…。'),
                 (TRICK, 'おいおい　ボール１個で|どうやって　ふたりで抜くんだよ！'),
                 (LEO, '…もう１回！　もう１回やろうぜ！'),
                 (KARYU, 'レオ…　きみの手　水の中に|入っちゃってるよ！'),
                 (LEO, 'うわっ！　…びっくりしたあ。'),
                 (LEO, 'オレさ　あいつの左足　ちょっと|ほしいなって思ったんだ。'),
                 (LEO, '…あいつも　オレの右足が|ほしくなったら　どうしよう。')),
            *pitch_camera(21, 12.5, 135, 25),
            *say((YOROI, 'その時は　オレが止める。'),
                 (LEO, '止められるのかよ？'),
                 (YOROI, 'おまえのらいおんを　毎日何本|受けてると　思ってんだ。'),
                 (YOROI, '右も左も　まとめて止めてやる。|その間に　ふたりで話せ！'),
                 (LEO, '……ははっ！　頼むぜ　キャプテン！'),
                 (TRICK, 'おーい！　雨が降ってきたぞ！'),
                 (BIANCA, 'あのビルの上……明かりがついた！'),
                 (LEO, '行こう！　夜明けスタジアムへ！')),
            *exit_scene(cast), *change_map(ARRIVAL, 'mr22i03')]


def challenge(dialogue):
    return [*stage(65503), *assemble(False),
        *dialogue.scene((KEEPER, '上へ行くエレベーターは　こっちだ。'),
                        (LEO, 'バルテミ。鏡のあいつと|よく　試合してたのか？'),
                        (KEEPER, 'ああ。練習のあとも　居残ってさ。|いつもおれの左を　狙ってきた。'),
                        (KEEPER, '一度だけ　右に蹴った。|おれの左手が　腫れてた日だ。'),
                        (CAPTAIN, 'だから　あいつは甘いんだ。'),
                        (LEO, '……いいやつじゃんか。'),
                        (CAPTAIN, '今　何と言った？'),
                        (LEO, 'いいやつだって　言ったんだ！'),
                        (YOROI, 'なあ　サーレム。うちのレオだって|バルテミの右をねらうと思うぞ。'),
                        (CAPTAIN, 'ほう。そろってベンチに置く気か？'),
                        (YOROI, 'ふたりとも使うさ。陰と陽だ。|片っぽ欠けたら　転がらないからな。'),
                        (CAPTAIN, '…いいだろう。５分だ。忘れるな。')),
        *camera(.4, 7.1, 45, 25),
        *dialogue.scene((LEO, 'キャプテン。ベンチに一つだけ|席を　あけておいてくれないか？'),
                        (YOROI, 'もう　ユニフォームも用意した。'),
                        (LEO, 'あいつのサイズ　わかるのか？'),
                        (YOROI, '……おまえと同じだろ！'),
                        (LEO, 'あっ　そっか！'),
                        (YOROI, 'グレイトヴァリー！　行くぞ！！')),
        *exit_scene(), *prepare_roster(), *kickoff(AFTER_MATCH, EXHIBITION)]


def prepare_roster():
    return text.parse_text(f"""
set &G34, op_40a3(7)
set &G36, op_4041({BIANCA})
set &G28, op_40a3(3)
set &G29, op_40a3(8)
set &G27, op_40a3(16)
set &G38, op_40a3(10)
set &G39, op_4041({TRICK})
set &G32, op_4041({YOROI})
set &G33, op_4041({LEO})
if eq(G32, 0) {{
    op_403e {YOROI}, 34, 0, 0, 1, 1
}}
if eq(G33, 0) {{
    op_403e {LEO}, 34, 0, 0, 1, 1
}}
if eq(G36, 0) {{
    op_403e {BIANCA}, 34, 0, 0, 1, 1
}}
if eq(G39, 0) {{
    op_403e {TRICK}, 34, 0, 0, 1, 1
}}
op_4073 {TRICK}, 10
op_4073 {BIANCA}, 7
op_4073 {YOROI}, 3
op_4073 {LEO}, 8
op_40f4 {YOROI}
""")


def restore_roster():
    return text.parse_text(f"""
if ne(G38, 0) {{
    op_4073 G38, 10
}}
if ne(G34, 0) {{
    op_4073 G34, 7
}}
if ne(G28, 0) {{
    op_4073 G28, 3
}}
if ne(G29, 0) {{
    op_4073 G29, 8
}}
if ne(G27, 0) {{
    op_4073 G27, 16
}}
if eq(G32, 0) {{
    op_403f {YOROI}
}}
if eq(G33, 0) {{
    op_403f {LEO}
}}
if eq(G36, 0) {{
    op_403f {BIANCA}
}}
if eq(G39, 0) {{
    op_403f {TRICK}
}}
set &G38, 0
set &G39, 0
set &G34, 0
set &G36, 0
set &G27, 0
set &G28, 0
set &G29, 0
set &G32, 0
set &G33, 0
""")


def aftermath(dialogue):
    say = dialogue.scene
    return [*restore_roster(), *stage(65503), *assemble(False),
        call(0x3058, MIRROR, 1, WEAR), call(0x305A, MIRROR, 1, fixed(-1.3), fixed(.14), fixed(6.75)),
        call(0x305C, MIRROR, 1, fixed(45)),
        *result(dialogue,
                [(LEO, 'よろい！　さっきの　見てたか！？'),
                 (YOROI, '見てたも何も　おまえ　耳もとで|勝った勝ったって　何べんも…！'),
                 (CAPTAIN, '俺たちが…　負けたのか。|あのふたりに…。'),
                 (MIRROR, '３人だよ。トリックを忘れんなよ。')],
                [(LEO, 'ああーっ！　もう５分あったらなあ！'),
                 (MIRROR, '…あと５分ありゃ　もう１回|トリックに合わせられたのに。'),
                 (CAPTAIN, 'ひとりになれば　あんな手間も|かからずにすんだんだぞ。'),
                 (LEO, 'おまえなあ。あれ　合わせんのが|いちばんおもしろいんだぞ！')]),
        *say((LEO, 'ビアンカの足は！？'),
             (YOROI, '医者に診てもらった。しばらくは|安静だってさ。さなだも一緒だ。'),
             (MIRROR, 'あいつ　ずっと頭を下げてたな。'),
             (YOROI, 'ビアンカから伝言だ。|「次のパスは　私が出す」だと！')),
        *camera(-.15, 7.35, 45, 28),
        *say((YOROI, 'サーレム。おまえ　最後に|誰の名前を　呼んだんだ？'),
             (CAPTAIN, '…俺は　呼んでない。'),
             (KEEPER, 'おれも聞いたぜ。|「サーレム　うしろだ！」って。'),
             (CAPTAIN, 'あのふたりに気を取られて|トリックを見失ったときだ。'),
             (CAPTAIN, '…「わかってる！」って　俺は|返事までした。わかってもいないのに。'),
             (KEEPER, 'あれも　観客の声かい？'),
             (CAPTAIN, '…いや。あいつだ。'),
             (MIRROR, 'あいつさ　いつも最後にひとりで|グラウンドの石を拾ってたろ。'),
             (MIRROR, 'おまえが声かけるまで　ずーっと。'),
             (CAPTAIN, '…おい。明日も　いつもの時間に|サッカーやろうぜ。')),
        call(0x3002, 36), call(0x305D, KEEPER, 1, fixed(205), 12, 1),
        *say((KEEPER, 'おい。今の返事　聞いたか？'),
             (CAPTAIN, '…「おまえも石ぐらい拾え」だと。'),
             (MIRROR, 'あははっ！　そりゃそうだ！'),
             (KEEPER, 'ちぇっ　いいなあ。|おれもまた　右に飛んでみようかな。'),
             (CAPTAIN, 'レオ。次はトリックにも|ひとり　マークをつける。'),
             (LEO, 'えっ　１１人じゃ　足りないぞ？'),
             (CAPTAIN, '…今から　あいつと相談するさ。')),
        *camera(-.7, 6.5, 315, 25),
        *say((MIRROR, '……雨が　やんできた。|水たまりが消える前に　帰るよ。'),
             (LEO, '待てよ。まだ左足のコツを|教えてもらってないぞ！'),
             (MIRROR, 'おれも　おまえに聞きたい。|どうして　あそこで待てたんだ？'),
             (LEO, 'おまえが蹴る時　ちょっとだけ|左のまゆ毛が上がるんだよ。'),
             (MIRROR, 'えっ！？　おまえもだぞ！'),
             (LEO, 'うそだろ！？　オレも左か？'),
             (MIRROR, '右だよ！　鏡で見てみろ！')),
        call(0x305D, LEO, 1, fixed(165), 12, 1),
        *say((LEO, 'じゃあ　また明日な！　せーのっ！')),
        *text.parse_text(f"""
timeline 0 {{
    at_frame 0 {{
        op_3067 {LEO}, 1, 0.1875, 12, 0.125
    }}
    at_frame 0 {{
        op_3067 {MIRROR}, 1, 0.1875, 12, 0.125
    }}
}}
"""),
        call(0x3059, MIRROR, 1), call(0x3002, 24),
        *say((YOROI, '……やっと　ハイタッチ出来たな。'),
             (LEO, 'うん。……あれっ？　手に何か……。'),
             (YOROI, 'スプーン！？'),
             (LEO, 'しまった！　あいつの分のプリン|買ってやるの　忘れてた！'),
             (YOROI, 'またオレのおごりかよ！'),
             (LEO, '今度はオレが買うよ！　ほらっ|空港の売店に　急ごうぜ！'),
             (YOROI, 'おーい！　最後のノートも|忘れるなよーっ！')),
        *exit_scene()]


MARKER = call(0x3070, {'str': 'Daybreak'})
RESUME = call(0x3058, expr(0x4045, 0), 0)


def patch_event(script, messages):
    tree = script_tree(script)
    blocks = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in functions(tree)}
    lobby = blocks[63]
    if MARKER in lobby:
        start = lobby.index(MARKER)
        first = next(n for n in lobby[start:] if n.get('op') == 0x301D)
        messages = messages[:int(first['args'][0]['str'].split(',')[0][1:])]
        final = blocks[68]
        lobby[start:] = final[final.index(RESUME):]
        tree = tree[:next(i for i, _, _ in functions(tree) if tree[i]['args'][0]['int'] == 64)]
    restore = lobby.index(RESUME)
    assert lobby[restore-1] == call(0x3059, 2338, 1) and lobby[-1] == call(0x2013)
    continuation = lobby[restore:]
    dialogue = Dialogue(messages)
    lobby[restore:] = [MARKER, *invitation(dialogue, continuation)]
    for index, (fn, step, nodes) in enumerate([
            (4119, TRAINING, training(dialogue)),
            (4115, REVIEW_ENGLAND, review(dialogue, EDGAR)),
            (4115, REVIEW_USA, review(dialogue, MARK)),
            (4119, ARRIVAL, challenge(dialogue)),
            (4115, AFTER_MATCH, aftermath(dialogue)+continuation)], 64):
        tree.extend([call(0x3001, index, fn), call(0x6012, expr(0x7003, {'var':'G8'}, step)), {'block':nodes}])
    return encode(tree), bytes(dialogue.data)


if __name__ == '__main__':
    install()
