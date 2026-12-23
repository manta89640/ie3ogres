"""Build the Daybreak match after Orpheus in Chapter 8."""
import struct
import tempfile
from pathlib import Path

from great_valley import GameData, TEAM as VALLEY_TEAM, UNITS, WEAR, YOROI, table
from great_valley_story import TEAM_SELECTION, set_starting_lineup, call, encode, expr, functions, ssd, story, text
import mirror_leo
from shroud_academy import CAPTAIN, DAYBREAK, KEEPER, SHROUD_LEVEL, TEAM, WEAR as SHROUD_KIT

ORPHEUS = 32081150
MIRROR = mirror_leo.MIRROR
MATCH_SCRIPT = 34010712
EXHIBITION = 712
AFTER_MATCH = 50
BIANCA, LEO = UNITS[6], mirror_leo.LEO
SANADA = 431
KARYU, TRICK = UNITS[0], UNITS[9]
CAST = {YOROI: WEAR, LEO: WEAR, CAPTAIN: SHROUD_KIT, KEEPER: SHROUD_KIT}


VALLEY = {unit: WEAR for unit in (YOROI, KARYU, TRICK, BIANCA, LEO, MIRROR)}
KITS = {**CAST, **VALLEY, SANADA: SHROUD_KIT}


def fixture():
    game = GameData()
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    data = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, data)
    start = 48*EXHIBITION
    assert struct.unpack_from('<H', data, start)[0] in (0, TEAM)
    data[start:start+46] = data[702*48:702*48+46]
    struct.pack_into('<HBBHH', data, start, TEAM, 1, SHROUD_LEVEL, DAYBREAK, WEAR)
    struct.pack_into('<H', data, start+12, 0)
    struct.pack_into('<I', data, start+20, MATCH_SCRIPT)
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, data, i) for i in range(0, len(data), size)])


def fixed(number):
    return {'fixed': round(number*4096)/4096}


def camera(x, z, angle, duration=0):
    return [call(0x3062, 3, fixed(x), fixed(.14), fixed(z), int(bool(duration)), fixed(duration)),
            call(0x3063, 2, fixed(-32), fixed(angle), fixed(0), 0, fixed(0))]


def lodge_scene(positions, music, focus):
    nodes = [call(0x3058, unit, 1, KITS[unit]) for unit in positions]
    for unit, (x, z, angle) in positions.items():
        nodes += [call(0x305A, unit, 1, fixed(x), fixed(.14), fixed(z)), call(0x305C, unit, 1, fixed(angle))]
    return [*nodes, call(0x2019, LEO, 1), *camera(*focus),
            call(0x3011, 0, {'str':music}, 500), call(0x3012, 0, 0), call(0x3004, 0, 20)]


def assemble(arrival, music):
    return lodge_scene({LEO:(0, 6.25, 90), YOROI:(1.35, 5.7, 90),
                        CAPTAIN:(.1, 11 if arrival else 8.3, 270), KEEPER:(1.55, 12 if arrival else 8.95, 270)},
                       music, (.6, 6 if arrival else 7.4, 315))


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
CONCEDE, CELEBRATE = 905410, 905411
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
        # Story events resume dialogue without the regular kickoff music restart.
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


def goal_reaction(source, players):
    tree = text.parse_text(source)
    body = tree[1]['block']
    variant = next(i for i, node in enumerate(body) if node.get('op') == 0x600B) - 1
    assert body[variant]['op'] == 0x7001
    body[1:variant] = [call(0x7001, {'ptr':f'L{slot}'}, player) for slot, player in enumerate(players, 1)]
    switch = max(i for i, node in enumerate(body) if node.get('op') == 0x600B)
    cases = body[switch+1]['block']
    cases[:] = [cue for cue in cases if cue.get('op') != 0x3013]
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
    scripts[CONCEDE] = goal_reaction((folder/'act00110010.act').read_text(),
                                     (expr(0x401B, 1), SALEM, expr(0x406A, 2, 10), expr(0x406A, 2, 11)))
    scripts[CELEBRATE] = goal_reaction((folder/'act00110000.act').read_text(), (TRICK, LEO, MIRROR))
    for event, script in scripts.items():
        name = f'act{event:08}.act'
        (folder/name).write_text(script)
        entry = f'        {{"code": {event}, "file": "{name}"}}'
        data = manifest.read_text()
        if entry not in data:
            manifest.write_text(data.replace('\n    ]', ',\n'+entry+'\n    ]'))


def script_tree(data):
    return text.tree_from_insts(ssd.parse(data, False))


def match_script(script):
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
op_409f 300
call_external 3, {CONCEDE}, 4097
op_409f 1000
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
op_409f 300
call_external 3, {CELEBRATE}, 4097
op_409f 1000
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
               'mch':{MATCH_SCRIPT:match}, 'mcht':{MATCH_SCRIPT:commentary}}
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


def kickoff():
    return [call(0x4058, 4), call(0x2017, AFTER_MATCH), call(0x7001, {'ptr':'G30'}, 0),
            call(0x7001, {'ptr':'G9'}, 0), call(0x2023, EXHIBITION)]


def invitation(dialogue):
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
    intro = [*assemble(True, 'E307'),
        *say((LEO, 'よろい。窓のとこまで　来てくれ。'),
             (YOROI, '小さい声でな。明日は朝いちで|空港だぞ。みんな　もう寝て…'),
             (LEO, 'オレの右手　つかんでてくれ。|いいか？　絶対に　はなすなよ。'),
             (YOROI, 'おう。…で　どうするんだ？'),
             (LEO, 'あいつの右手を　よく見てろ。')),
        call(0x3067, LEO, 1, fixed(.2), 12, fixed(.1)),
        *say((YOROI, '…おい。今　窓に映ったおまえが|こっちに手を振ったぞ。'),
             (LEO, 'うん。さっき　手を合わせたらさ。|あいつの手だけ　冷たかった。'),
             (YOROI, '窓ガラスだろ？'),
             (LEO, '窓は　開けてたんだ。'),
             (YOROI, '…レオ。あいつ　指で何か書いてる。'),
             (LEO, 'た…　す…　け…')),
        call(0x3013, 0, 0, 250), call(0x3002, 10),
        call(0x3011, 0, {'str':'E210'}, 0), call(0x3012, 0, 0),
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
             (CAPTAIN, '今夜の雨で　あいつが通れるのは|あと一か所。夜明けスタジアムだ。'),
             (KEEPER, '屋上のピッチに水がたまる。|そこへ　仲間を迎えに行くんだ。'),
             (LEO, '迎えにって…　あいつ　おまえらから|逃げてきたんだろ！？'),
             (CAPTAIN, 'だったら　おまえが迎えに来い。|試合に勝てば　手は出さん。'),
             (YOROI, 'あいつがどっちのチームに入るかも|あいつに決めさせる。いいな？'),
             (CAPTAIN, 'いいだろう。ひとつ　教えておく。'),
             (CAPTAIN, '前半５分。俺が　おまえたちの|ゴールに　花を咲かせる。'),
             (YOROI, '…ずいぶんと　ご親切だな。'),
             (CAPTAIN, '１１人で守ってみろ。|ひとりも　欠けていないうちに。')),
        *camera(.4, 7.1, 45, 22),
        *say((LEO, 'バルテミ！　あいつと　よく|サッカーしてたのか？'),
             (KEEPER, 'ああ。居残りのシュート練習でな。|いつも　おれの左をねらってた。'),
             (KEEPER, '一回だけ　右にけったことがある。|おれの左手が　はれてた日だ。'),
             (CAPTAIN, 'だから　あいつは甘いんだ。'),
             (LEO, '……いいやつじゃんか。'),
             (CAPTAIN, '何だと？'),
             (LEO, 'いいやつだって　言ったんだ！'),
             (KEEPER, '……レオ。窓の下のほう　見てみな。|あいつ　続きを書いてたぜ。')),
        *exit_scene()]
    return intro + huddle(dialogue) + prepare_roster() + kickoff()


def huddle(dialogue):
    cast = {LEO:(0, 6.25, 90), YOROI:(1.35, 5.7, 90), BIANCA:(.1, 10, 270), TRICK:(1.55, 10.9, 270)}
    say = dialogue.scene
    return [*lodge_scene(cast, 'E306', (0, 6.1, 315)),
        *say((LEO, '「たすけて」……じゃない。|「たすけに　いく」！？'),
             (YOROI, '助けに来るのは　向こうかよ！'),
             (LEO, '…よろい。あいつが来たとき|オレ　どうすりゃいい？'),
             (LEO, 'さっき　ほんのちょっとだけさ。|あいつの左足　ほしいと思った。'),
             (LEO, '手ぇつないだら　オレたちも|ひとりに　なっちまうのかな。')),
        *camera(.45, 6.2, 135, 20),
        *say((YOROI, 'レオ。オレの手　はなしてみろ。'),
             (LEO, 'あっ！　ご　ごめん！|ずっと　にぎってたのか！？'),
             (YOROI, '違うよ。今のは　オレが|おまえの手を　にぎってたんだ。'),
             (YOROI, 'あいつの手を取るときは|こっちの手　オレがにぎっててやる。'),
             (LEO, '…そっか。じゃあ　大丈夫だな！'),
             (TRICK, 'おーい！　いつまで手ぇつないでんだ！')),
        *text.parse_text(f'''
timeline 0 {{
    at_frame 0 {{
        op_3066 {BIANCA}, 1, 0.10009765625, 0.139892578125, 8.300048828125, 0.0625
    }}
    at_frame 8 {{
        op_3066 {TRICK}, 1, 1.550048828125, 0.139892578125, 8.949951171875, 0.0625
    }}
}}
'''),
        *camera(.75, 7.4, 315, 18),
        *say((BIANCA, '窓をたたいたの　あんたたち？|部屋じゅうの窓が鳴ったのよ。'),
             (TRICK, 'トン　トンってな。こいつ　寝ぼけて|「うしろ！」って叫ぶんだぜ。'),
             (BIANCA, 'あんたこそ　ベッドから飛び出して|カベに頭　ぶつけたじゃない！'),
             (LEO, 'うしろって？'),
             (BIANCA, '私とトリックの合図。足で１回|トンってやったら　足もとにパス。'),
             (BIANCA, '２回なら　相手のうしろ。|ボールが出る前に　走るのよ。'),
             (LEO, 'へえっ！　オレもやってみていいか？')),
        call(0x3067, LEO, 1, fixed(.15), 10, fixed(.1)), call(0x3002, 3),
        call(0x3067, LEO, 1, fixed(.15), 10, fixed(.1)),
        *say((TRICK, 'おっ　今度はちゃんと返ってきたな！'),
             (BIANCA, '…待って。私は　返してないわよ。'),
             (YOROI, '窓だ！'),
             (LEO, 'あっ！　あいつ　トリックのうしろに|回りこんだ！　やるなあ！'),
             (TRICK, 'うわっ！　じゃあ　そこに映ってる|オレは　どこ行っちまったんだ！？'),
             (BIANCA, 'ちゃんといるわよ。あんたのほうが|しゃがんじゃったんでしょ。')),
        *camera(.25, 6.85, 45, 22),
        *say((LEO, 'あいつは左へ　オレは右へ…。|よろい！　ふたりで抜けるぞ！'),
             (YOROI, 'くるっと回って　白と黒が入れ替わる。|道場のマークと同じだ。陰と陽だな。'),
             (BIANCA, 'ねえ。あのビルの屋上…|今　明かりがついたわ。'),
             (LEO, 'キャプテン。ベンチに一つだけ|席をあけておいてくれないか？'),
             (YOROI, 'おう！　ユニフォームも持ってけ。'),
             (LEO, 'あいつのサイズ　わかるのか？'),
             (YOROI, '……おまえと同じだろ！'),
             (LEO, 'あっ　そっか！'),
             (YOROI, 'グレイトヴァリー！|夜明けスタジアムへ　出発だ！！')),
        *exit_scene(cast)]


def stage(room):
    return [call(0x2034, room, expr(0x4027)), call(0x200F),
            *[call(0x3059, expr(0x4045, i), 0) for i in range(5)],
            *[call(0x3068, expr(0x4045, i), 0, 0) for i in range(5)]]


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


def restore_reserve():
    return text.parse_text("""
if ne(G27, 0) {
    op_4073 G27, 16
}
""")


def restore_roster():
    return restore_reserve() + text.parse_text(f"""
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
    cast = {LEO:(.4, 6.25, 90), YOROI:(1.85, 5.72, 90), CAPTAIN:(.55, 9.25, 270),
            KEEPER:(1.84, 8.94, 270), MIRROR:(.4, 7.45, 90)}
    return [*restore_roster(), *stage(65503), *lodge_scene(cast, 'E303', (.7, 7.6, 315)),
        *say((LEO, 'よろい！　さっきの　見てたか！？'),
             (YOROI, '見てたも何も　おまえ　耳もとで|勝った勝ったって　何べんも…！'),
             (CAPTAIN, '俺たちが…　負けたのか。|あのふたりに…。'),
             (MIRROR, '３人だよ。トリックを忘れんなよ。')),
        *say((LEO, 'ビアンカの足は！？'),
             (YOROI, '医者に診てもらった。しばらくは|安静だってさ。さなだも一緒だ。'),
             (MIRROR, 'あいつ　ずっと頭を下げてたな。'),
             (YOROI, 'ビアンカから伝言だ。|「次のパスは　私が出す」だと！')),
        *camera(.8, 7.6, 45, 28),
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
        *camera(.6, 6.85, 315, 25),
        *say((MIRROR, '……雨が　やんできた。|水たまりが消える前に　帰るよ。'),
             (LEO, '待てよ。まだ左足のコツを|教えてもらってないぞ！'),
             (MIRROR, 'おれも　おまえに聞きたい。|どうして　あそこで待てたんだ？'),
             (LEO, 'おまえが蹴る時　ちょっとだけ|左のまゆ毛が上がるんだよ。'),
             (MIRROR, 'えっ！？　おまえもだぞ！'),
             (LEO, 'うそだろ！？　オレも左か？'),
             (MIRROR, '右だよ！　鏡で見てみろ！')),
        call(0x305D, MIRROR, 1, fixed(270), 12, 1),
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
        call(0x3002, 24),
        *say((YOROI, '……やっと　ハイタッチ出来たな。'),
             (LEO, 'あれ？　よろい。オレの手は？'),
             (YOROI, 'おまえが自分から手を出したからな。|…もう　いいかと思ってよ。'),
             (LEO, '見てくれ！　あいつ　手のひらに|指で書いてったんだ！'),
             (YOROI, '「あ　し　た」…か。'),
             (LEO, 'よーし！　明日は空港で勝負だ！'),
             (YOROI, 'おーい！　最後のノートも|忘れるなよーっ！')),
        *exit_scene(cast)]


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
        final = blocks[max(blocks)]
        if RESUME not in final:
            final = final[1]['block']
        lobby[start:] = final[final.index(RESUME):]
        tree = tree[:next(i for i, _, _ in functions(tree) if tree[i]['args'][0]['int'] == 64)]
    restore = lobby.index(RESUME)
    assert lobby[restore-1] == call(0x3059, 2338, 1) and lobby[-1] == call(0x2013)
    continuation = lobby[restore:]
    dialogue = Dialogue(messages)
    lobby[restore:] = [MARKER, *invitation(dialogue)]
    victory = [call(0x7001, {'ptr':'G30'}, 0), *aftermath(dialogue), *continuation]
    retry = [*restore_reserve(), *stage(65503), *assemble(False, 'E210'),
             *dialogue.scene((CAPTAIN, '約束を忘れたのか？|俺たちに勝つまで　あいつは渡さん。'),
                             (LEO, 'まだだ！　もう１試合だ　サーレム！'),
                             (BIANCA, 'レオ！　水たまりを見て！|向こうの時計　逆に動いてる！'),
                             (LEO, 'キックオフの前まで戻ってるぞ！|ビアンカも走ってる！'),
                             (YOROI, 'よし！　今度こそ勝つぞ！！')),
             *exit_scene(), *kickoff()]
    tree.extend([call(0x3001, 64, 4115), call(0x6012, expr(0x7003, {'var':'G8'}, AFTER_MATCH)),
                 {'block':[call(0x6008, expr(0x7003, {'var':'G30'}, 1)), {'block':victory},
                           call(0x600C, 1), {'block':retry}]}])
    return encode(tree), bytes(dialogue.data)


if __name__ == '__main__':
    install()
