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
SLIDE = 905405
SALEM = 32768 + CAPTAIN


def actions():
    folder = story.SCRIPTS/'act'
    manifest = folder/'pack.json'
    for event, source, args in [
            (BLOOM, 109910, {1: SALEM, 4: 475}),
            (WALL, 109939, {1: YOROI, 2: 'op_406a(1, 2)', 3: 'op_406a(1, 4)', 5: 473}),
            (TWIN, 109790, {1: LEO, 2: MIRROR, 3: SALEM, 4: 486}),
            (INFERNO, 109780, {1: LEO, 2: MIRROR, 3: YOROI, 5: 487}),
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
    bodies[4099] += [call(0x40CD, BIANCA, 1), call(0x40CD, YOROI, 1), call(0x40CD, LEO, 1),
                     *text.parse_text('set &F3, 1\nop_4067 5')]
    dialogue = Dialogue(b'')
    say = dialogue.scene
    goal = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {SALEM}
op_40fd 1, op_4103({SALEM}), op_4104({SALEM})
fade_in 1
""") + say((CAPTAIN, '前半５分。約束どおりだ。'),
           (LEO, 'よろいっ！　そっちは　おとりだ！'),
           (CAPTAIN, '散れっ！　デスブルーム！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {BLOOM}, 4097
set &G22, op_401b(1)
call_external 3, 905103, 4097
call_external 3, 905101, 4097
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
""") + say((KARYU, 'くっ……。ボールが　花びらの|向こうから　飛び出してきた！'),
           (LEO, 'ごめん　よろい。オレが|声をかけたせいで……。'),
           (YOROI, 'いや。おまえの声で　最後に|一瞬だけ　ボールが見えたんだ。'),
           (YOROI, '次も頼むぞ　レオ！')) + text.parse_text("""
fade_in 0
op_40c3 1, 1
op_40e5 0
op_40fd 0
set &F3, 2
""")
    bodies[4101][:0] = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {BIANCA}
op_40fd 1, op_4103({BIANCA}), op_4104({BIANCA})
fade_in 1
""") + say((BIANCA, 'レオ！　前半最後のチャンスよ！|走って！'),
           (LEO, 'ここだ　ビアンカ！'),
           (SANADA, '行かせるかっ！|キラースライド！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {SLIDE}, 4097
op_3006 0
op_40e7 1
op_40fd 0
fade_in 1
""") + say((BIANCA, 'きゃあっ！'),
           (LEO, 'ビアンカッ！！'),
           (SANADA, 'しまった！　すべって　足に……。|おい　立てるか？'),
           (BIANCA, '平気よ。これくらい……うっ！'),
           (YOROI, '動くな！　足首が腫れてる。|担架を　頼む！')) + [call(0x40E7, 0)]
    prompt = dialogue.window('ビアンカに代えて　カゲレオを|フィールドプレイヤーにしてください。|レオとよろいも　残してください。')
    bodies[4101] += say(
        (BIANCA, 'ごめんね　レオ。せっかく|走ってくれたのに……。'),
        (LEO, 'あんなパス　また何本だって|受けに行くよ。だから今は休め。'),
        (YOROI, '後半は交代だ。中盤の真ん中に|もうひとり　必要だな……。'),
        (BIANCA, '……いるわよ。さっきから|ベンチの下で　手を振ってる子。'),
        (YOROI, 'おいレオ！　足元を見ろ！'),
        (MIRROR, 'ぷはっ！　やっと出られた！'),
        (LEO, 'うわあっ！？　水たまりから|オレが出てきたあっ！'),
        (MIRROR, '助けに来たぞ　グレイトヴァリー！'),
        (CAPTAIN, 'やっと帰ってきたか。さあ|そいつを吸収して　完全になれ。'),
        (MIRROR, 'おれは　おまえも　シュラウドも|大っきらいだ！'),
        (LEO, '知り合いなのか？'),
        (MIRROR, '鏡の世界じゃ　同じグラウンドで|毎日　あいつらと蹴ってたんだ。'),
        (MIRROR, 'サーレムは　下手な子が来ると|いつも自分のチームに入れてた。'),
        (MIRROR, 'それが今じゃ　弱いほうは|吸収されて　消えろだって！？'),
        (CAPTAIN, 'だから　あの日　逃げたのか。'),
        (MIRROR, 'おまえのシュートを止めたくて|こっちまで　追いかけてきたんだ！'),
        (BIANCA, 'ねえ。私の代わりに　レオに|パスを届けてくれない？'),
        (MIRROR, '……うん。きみのパスの続きを|おれに　やらせてくれ！'),
        (YOROI, 'よし！　このユニフォームを着ろ。'),
        (MIRROR, '……おれが入ったら　レオは？'),
        (LEO, 'オレも出る！　ふたりでやるんだ。'),
        (MIRROR, 'おまえ　左に抜けるのは得意か？'),
        (LEO, '大の苦手だ！'),
        (MIRROR, 'よかった！　おれは右がダメだ！'),
        (YOROI, '選手交代だ！　後半はふたりで|中盤を　かき回してくれ！')) + text.parse_text(f"""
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
        if and(and(eq(op_4072({MIRROR}), F4), eq(op_4041({BIANCA}), 2)), and(eq(op_4041({LEO}), 1), eq(op_4041({YOROI}), 1))) {{
            break 4
        }}
    }}
}}
op_412c 0
op_40cd {MIRROR}, 1
op_40cd {LEO}, 1
op_40cd {YOROI}, 1
set &F3, 3
op_4067 0
""")
    second = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {SALEM}
op_40fd 0
fade_in 1
""") + say((CAPTAIN, 'ふたりのままで　何ができる！'),
           (CAPTAIN, 'もう一度だ！　デスブルーム！'),
           (LEO, '今だッ！　右を頼む！'),
           (MIRROR, '左は　おれがふさぐ！'),
           (YOROI, '真ん中は　オレたちだっ！')) + text.parse_text(f"""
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
""") + say((CAPTAIN, 'なにっ！？　止めただと！'),
           (YOROI, 'ふたりの声の間に　道が見えた！|行けっ！　レオ！！'),
           (LEO, 'おう！'), (MIRROR, 'おう！')) + text.parse_text(f"""
fade_out 1
op_4060 {LEO}
op_40e7 0
op_3006 1
call_external 3, {TWIN}, 4097
op_3006 0
op_40e7 1
op_40fd 0
fade_in 1
""") + say((CAPTAIN, '右と左……どっちが本物だ！？'),
           (MIRROR, 'おれも！'), (LEO, 'オレもだ！！'),
           (MIRROR, 'ビアンカ！　これがきみの|パスの続きだっ！'),
           (YOROI, 'まだだ！　オレも行くぞ！'),
           (LEO, '３人で決める！|らいおうインフェルノ！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {INFERNO}, 4097
set &G22, op_401b(2)
call_external 3, 905103, 4097
call_external 3, 905101, 4097
op_40e4 1
op_404e 1, add(op_4006(1), 1)
op_40c8 {LEO}
op_3051
op_3053
op_3054
op_40fa 50, 0, 0, 2
op_3006 0
op_40e7 0
fade_in 1
""") + say((LEO, 'やったああっ！！'),
           (MIRROR, '……手。'), (LEO, 'あっ　そうだ。ハイタッチ！'),
           (YOROI, 'よし！　ここからは　全員で|勝ちに行くぞ！')) + text.parse_text("""
fade_in 0
op_40c3 2, 1
op_40e5 0
op_40fd 0
set &F3, 4
""")
    for index, phase, nodes in ((45, 1, goal), (46, 3, second)):
        tree += [call(0x3001, index, 4134), call(0x6012, expr(0x7003, {'var':'F3'}, phase)), {'block': nodes}]
    bodies[4100][:0] = text.parse_text(f"""
op_40cd {MIRROR}, 0
op_40cd {BIANCA}, 0
op_40cd {LEO}, 0
op_40cd {YOROI}, 0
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
        *say((LEO, '……いち　にの　さんっ！'),
             (YOROI, 'こら　レオ！　こんな所で|ひとりで　なにやってるんだ？'),
             (LEO, 'キャプテン！　ちょうどいいや。|オレと　ハイタッチしてくれ！'),
             (YOROI, 'はあ？　オルフェウスに勝って|もう百回くらい　しただろ？'),
             (LEO, 'いいから！　せーのっ！')),
        call(0x3067, LEO, 1, fixed(.2), 12, fixed(.1)),
        *say((YOROI, '……あれ？　今　窓に映った|おまえだけ　手を出さなかったぞ。'),
             (LEO, 'だろ！？　試合のあとから|ずっと　あいつ　すねてるんだ。'),
             (YOROI, 'すねてるって……おい！|ガラスに字を書いてるぞ！'),
             (LEO, '「た　す　け……」')),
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
             (KEEPER, 'ふたりで守れたら　どんな球でも|取れる。そう思ったんだ。'),
             (YOROI, '待てよ。キーパーは|ひとりしか　出られないぞ。'),
             (CAPTAIN, 'だから　吸収した。'),
             (LEO, 'きゅ……吸収！？'),
             (CAPTAIN, '俺たちは鏡の世界から来て|こちらの自分を　取り込んだ。'),
             (CAPTAIN, 'ふたりの力を　一つの体に。|そうして俺たちは　完全になった。'),
             (YOROI, '取り込まれたほうは……|今も　しゃべれるのか？'),
             (KEEPER, '…………。'),
             (CAPTAIN, '同じ答えを出すのに|声が二つも　いるか？')),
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
             (CAPTAIN, '完全な俺たちに　狂いはない。|グレイトヴァリー。勝負だ！'),
             (LEO, 'よろい！　オレ　あいつの書いた|続きが　知りたいんだ。'))]
    accept = [*say((YOROI, 'よし！　この勝負　受けて立つ！'),
                   (YOROI, 'ただし　あいつがどっちで戦うかは|あいつ自身に　決めさせろ。'),
                   (CAPTAIN, 'いいだろう。夜明けまで　待つ。'),
                   (KEEPER, '……窓の下を見てみな。|あいつ　続きを書いてたぜ。')),
              *camera(0, 6.1, 315, 24),
              *say((LEO, '「たすけて」……じゃない。|「たすけに　いく」！？'),
                   (YOROI, '助けに来るのは　向こうかよ！'),
                   (LEO, 'あははっ！　会いたくなってきた！'),
                   (YOROI, 'みんなを　練習場に集めよう。|５分で散る花に　してやろうぜ！')),
              *exit_scene(), *change_map(TRAINING, 'mr22b02')]
    decline = [*say((YOROI, 'すまん。今は　みんなを休ませる。|朝には空港へ　出発なんだ。'),
                    (LEO, 'じゃあ　あいつに伝えてくれ。|オレは　いつでも練習に付き合う！'),
                    (KEEPER, 'ふっ。今のは　聞こえたらしいぜ。'),
                    (LEO, 'あっ！　窓の向こうで|あいつが　手を上げてる！'),
                    (CAPTAIN, '次は　雷門中の対戦ルートで|待っているぞ。')),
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
        *say((TRICK, 'ほらっ　レオ！　オレの足元だ！'),
             (LEO, 'それっ！　……あれっ？'),
             (BIANCA, 'トリックなら　とっくに|ゴール前まで走ってるわよ。'),
             (TRICK, 'おーい！　パス　遅いぞーっ！'),
             (LEO, '今度こそ！　らいおんで抜いて|すぐ　パス……ああっ！')),
        call(0x3066, LEO, 1, fixed(21.6), fixed(.24), fixed(13.25), fixed(.08)),
        *say((YOROI, 'ストップ！　今度は　速すぎだ。'),
             (LEO, 'あいつなら　左足で　ここに|ピタッと出せるんだろうなあ。'),
             (BIANCA, 'じゃあ　どうしてあの子は|あなたを助けに来るのかしら。'),
             (LEO, 'えっ？'),
             (BIANCA, 'あなたに出来て　あの子に|出来ないことも　あるはずよ。')),
        *pitch_camera(22, 12.5, 135, 26),
        *say((EDGAR, 'その答えを探すなら　我々にも|手伝わせてもらえないか。'),
             (MARK, '抜けがけは　なしだぜ　エドガー。'),
             (LEO, 'エドガー！　マークまで！|なんで　ここに！？'),
             (MARK, 'そっちのキャプテンが　手紙を|くれたのさ。読んでみようか？'),
             (YOROI, 'い　いや！　それはいい！'),
             (EDGAR, '「うちのレオが　世界一の|ドリブルを完成させます。」'),
             (MARK, '「相手になってくれる人　急募。|お礼は　食堂のプリンです。」'),
             (TRICK, 'おいっ！　まさか　オレの分も？'),
             (YOROI, '……あとで　買ってやるよ。')),
        call(0x3067, TRICK, 1, fixed(.18), 12, fixed(.1)),
        *pitch_camera(20.9, 12.5, -45, 20),
        *say((LEO, 'キャプテン……完成するかなんて|オレにも　わかんないぞ。'),
             (YOROI, 'おまえなら　やれる。|だから　手紙を書いたんだ。'),
             (EDGAR, '我々　ナイツオブクィーンは|遠くからでも　ゴールを狙う。'),
             (EDGAR, '一人で　すべてのシュートコースを|ふさぐことは　出来るかな？'),
             (MARK, 'ユニコーンは　パスで勝負だ。|さっきのプレイ　もう一度やれよ。'),
             (MARK, 'パスを出したら　自分も走る！|その先で　何が見えるかな？'),
             (YOROI, '夜明けまでは　あと１試合だ。|どっちにする　レオ？'))]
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
            *result(dialogue, [(EDGAR, '見事だ　グレイトヴァリー。|私の負けだ。'),
                               (LEO, 'やったな　よろい！')],
                              [(LEO, 'くそっ！　もう一回だ！'),
                               (EDGAR, 'その前に　最後の守備を|思い出してくれ。')]),
            *say((EDGAR, 'レオ。最後に君は　よろいの|背中に向かって　何と叫んだ？'),
                 (LEO, '「右！」って……。'),
                 (YOROI, 'オレには「左！」と聞こえたぞ。'),
                 (KARYU, '左って叫んだのは　ぼくだよ。|ゴールの左が　あいてたんだ！'),
                 (TRICK, 'キャプテンは　そのまま|真ん中に突っ立ってたよな。'),
                 (YOROI, '突っ立ってたんじゃねえ！|ふたりとも　頼りにしたんだよ。'),
                 (EDGAR, '私には　彼の左右に　もう二人|守備がいるように見えたよ。'),
                 (LEO, 'そっか。あいつが右って言ったら|オレは　左に行けばいいんだ。'),
                 (EDGAR, 'さて。約束のプリンを|いただいてから　失礼しよう。'))]
    else:
        lesson = [
            *result(dialogue, [(MARK, '完敗だ！　最後のパスには|オレも　だまされたよ。'),
                               (TRICK, 'へへっ！　オレもだ！')],
                              [(MARK, 'いい勝負だったぜ！　もう少しで|最後のパスが　通ってたな。'),
                               (TRICK, 'あと　くつ一個分だったのに！')]),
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
                 (YOROI, '白と黒の　ふたつの勾玉か。|合わせると　まん丸だ。'),
                 (LEO, 'ボールだ！　蹴ってみようぜ！')),
            call(0x3067, LEO, 1, fixed(.22), 13, fixed(.1)),
            *say((TRICK, 'おまえなあ！　泥がはねて|プリンに……あれっ？'),
                 (LEO, '向こうの足も　動いた！|オレと　反対の方へ！'),
                 (BIANCA, '白の中に　小さな黒い点。|黒の中には　小さな白い点ね。'),
                 (YOROI, '陰と陽だ。うちのじいちゃんの|道場にも　あったな。'),
                 (LEO, 'だったら　この丸いのを|ふたりで転がしてみたいな。'),
                 (KARYU, 'でもさ。サーレムは　あの子が|きみを吸収すると思ってるよ。'),
                 (LEO, 'オレだって　あいつの左足が|欲しいって　一瞬思った。'),
                 (LEO, '……向こうも　そうだったら？')),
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
                        (YOROI, 'サーレム。おまえは自分と|違うところまで　消しちまった。'),
                        (YOROI, 'オレたちは　陰も陽も|一緒にいるほうが　強いと思う。'),
                        (CAPTAIN, 'なら　ピッチで証明してみろ。')),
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
op_4073 {BIANCA}, 7
op_4073 {YOROI}, 3
op_4073 {LEO}, 8
op_40f4 {YOROI}
""")


def restore_roster():
    return text.parse_text(f"""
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
                [(LEO, '勝った……勝ったぞ　よろい！'),
                 (YOROI, 'おう！　グレイトヴァリーの|勝利だ！！'),
                 (CAPTAIN, '二人に割れたままの力に……|完全な俺たちが　負けた……。'),
                 (MIRROR, 'ひとりで勝ったら　今みたいに|抱きつく相手が　いないだろ？')],
                [(LEO, 'ちくしょう！　勝ちたかった……！'),
                 (MIRROR, 'おれもだ。こんなに悔しいのは|初めてだよ。'),
                 (CAPTAIN, 'それでも　完全になりたいとは|思わないのか？'),
                 (LEO, '当たり前だ！　こいつと一緒に|もう一度　勝負したいんだから！')]),
        *say((LEO, 'ビアンカの足は！？'),
             (YOROI, '医者に診てもらった。しばらくは|安静だってさ。さなだも一緒だ。'),
             (MIRROR, 'あいつ　ずっと頭を下げてたな。'),
             (YOROI, 'ビアンカから伝言だ。|「次のパスは　私が出す」だと！')),
        *camera(-.15, 7.35, 45, 28),
        *say((YOROI, 'サーレム。おまえ　最後に|誰の名前を　呼んだんだ？'),
             (CAPTAIN, '……自分の名前だ。'),
             (KEEPER, 'おれにも聞こえた。|「サーレム　後ろだ！」って。'),
             (CAPTAIN, 'あの二人に抜かれた時　俺より先に|あいつが　危険に気づいた。'),
             (CAPTAIN, '俺はとっさに　あいつに|「わかった！」と答えていた……。'),
             (LEO, 'なあ。もう一度　話しかけてみろよ。'),
             (CAPTAIN, '何を　話せばいい？'),
             (MIRROR, 'そんなの　決まってるだろ。|いつも練習が終わると　言ってた。'),
             (CAPTAIN, '……明日も　サッカーやろうぜ。')),
        call(0x3002, 36), call(0x305D, KEEPER, 1, fixed(205), 12, 1),
        *say((KEEPER, 'おい。今の返事　聞いたか？'),
             (CAPTAIN, '……ああ。「朝は苦手だ」ってさ。'),
             (YOROI, 'ぷっ……ははははっ！'),
             (LEO, 'よかったな　サーレム！'),
             (CAPTAIN, '次に会う時までに　そいつと|話をつけておく。'),
             (CAPTAIN, '雷門中の対戦ルートで　待つ。|今度こそ　決着をつけよう。')),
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
