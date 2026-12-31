"""Build the Daybreak challenge after Orpheus in Chapter 8."""
import struct
import tempfile
from pathlib import Path

from great_valley import GARRISON, JACKET, RAIOU_INFERNO, TWIN_RAION, GameData, TEAM as VALLEY_TEAM, UNITS, WEAR, YOROI, table
from great_valley_story import TEAM_SELECTION, set_starting_lineup, call, encode, expr, functions, ssd, story, text
import kagami
import mirror_leo
from shroud_academy import CAPTAIN, DAYBREAK, KEEPER, SHROUD_LEVEL, STORY_BONUS, TEAM, WEAR as SHROUD_KIT

CHAPTER_8 = 31080000
ORPHEUS = 32081150
LODGE_ARROW = 35080033
SHROUD_WAIT = 81180
SHROUD_READY = 81190
AIRPORT_FLAG = 81200
MIRROR = mirror_leo.MIRROR
KAGE_SHITOU, KAGE_YUGE = kagami.COPIES[UNITS[1]], kagami.COPIES[UNITS[3]]
MATCH_SCRIPT = 34010712
EXHIBITION = 712
AFTER_MATCH = 50
OUTDOOR_AFTERMATH = 55
RETURN_LODGE = 60
BIANCA, LEO = UNITS[6], mirror_leo.LEO
SANADA = 431
KARYU, TRICK = UNITS[0], UNITS[9]
DOMON = 3145
CAST = {YOROI: WEAR, LEO: WEAR, CAPTAIN: SHROUD_KIT, KEEPER: SHROUD_KIT}
VALLEY = {unit: WEAR for unit in (YOROI, KARYU, TRICK, BIANCA, LEO, MIRROR)}
KITS = {**CAST, **VALLEY, SANADA: SHROUD_KIT, KAGE_SHITOU: kagami.WEAR, KAGE_YUGE: kagami.WEAR}
LEO_WAIT_POS = (1.0, 0.14, 9.2)


def fixture():
    game = GameData()
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    data = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, data)
    start = 48 * EXHIBITION
    assert struct.unpack_from('<H', data, start)[0] in (0, TEAM)
    data[start:start + 46] = data[705 * 48:705 * 48 + 46]
    struct.pack_into('<HBBHH', data, start, TEAM, 1, SHROUD_LEVEL, DAYBREAK, WEAR)
    assert all(i == start or struct.unpack_from('<H', data, i+12)[0] != STORY_BONUS for i in range(0, len(data), 48))
    struct.pack_into('<H', data, start + 12, STORY_BONUS)
    struct.pack_into('<I', data, start + 20, MATCH_SCRIPT)
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, data, i) for i in range(0, len(data), size)])


def fixed(number):
    return {'fixed': round(number * 4096) / 4096}


def camera(x, z, angle, duration=0, y=0.14):
    return [call(0x3062, 3, fixed(x), fixed(y), fixed(z), int(bool(duration)), fixed(duration)),
            call(0x3063, 2, fixed(-32), fixed(angle), fixed(0), 0, fixed(0))]


def scene_setup(positions, music, focus, y=0.14):
    nodes = [call(0x3058, unit, 1, KITS[unit]) for unit in positions]
    for unit, (x, z, angle) in positions.items():
        nodes += [call(0x305A, unit, 1, fixed(x), fixed(y), fixed(z)),
                  call(0x305C, unit, 1, fixed(angle))]
    return [*nodes, call(0x2019, LEO, 1), *camera(*focus, y=y),
            call(0x3011, 0, {'str': music}, 500), call(0x3012, 0, 0), call(0x3004, 0, 20)]


def exit_scene(cast):
    return [call(0x3013, 0, 0, 500), call(0x3005, 0, 20)] + [call(0x3059, unit, 1) for unit in cast]


def emote(unit, kind=0, duration=30):
    node = call(0x2004, unit, 1, kind, 1, duration)
    node['wait'] = 0
    return node


def turn(unit, angle, frames=12):
    node = call(0x305D, unit, 1, fixed(angle), frames, 1)
    node['wait'] = 0
    return node


def hide_party():
    return [*[call(0x3059, expr(0x4045, i), 0) for i in range(5)],
            *[call(0x3068, expr(0x4045, i), 0, 0) for i in range(5)],
            call(0x3059, DOMON, 0)]


def restore_lodge_party(leo_angle=90.0):
    x, y, z = LEO_WAIT_POS
    return [
        call(0x3058, expr(0x4045, 0), 0), call(0x305A, expr(0x4045, 0), 0, fixed(1.0), fixed(0.14), fixed(7.0)),
        call(0x305C, expr(0x4045, 0), 0, fixed(90.0)),
        call(0x3058, expr(0x4045, 1), 0), call(0x305A, expr(0x4045, 1), 0, fixed(0.0), fixed(0.14), fixed(6.0)),
        call(0x305C, expr(0x4045, 1), 0, fixed(90.0)),
        call(0x3058, expr(0x4045, 2), 0), call(0x305A, expr(0x4045, 2), 0, fixed(1.0), fixed(0.14), fixed(6.0)),
        call(0x305C, expr(0x4045, 2), 0, fixed(90.0)),
        call(0x3058, expr(0x4045, 3), 0), call(0x305A, expr(0x4045, 3), 0, fixed(2.0), fixed(0.14), fixed(6.0)),
        call(0x305C, expr(0x4045, 3), 0, fixed(90.0)),
        call(0x3058, LEO, 1, WEAR), call(0x305A, LEO, 1, fixed(x), fixed(y), fixed(z)),
        call(0x305C, LEO, 1, fixed(leo_angle)),
        call(0x2019, expr(0x4045, 0), 0),
        call(0x3004, 0, 15),
        call(0x3075, 0, 0, 500),
    ]


class Dialogue:
    def __init__(self, messages):
        self.data = bytearray(messages)

    def window(self, line):
        parts = line.split('|')
        assert 1 <= len(parts) <= 3 and all(0 < len(part) <= 18 for part in parts), line
        body = line.replace('|', r'\n').encode('cp932') + b'\0'
        body += bytes(-len(body) % 4)
        size = len(body) + 4
        window = call(0x301D, {'str': f'@{len(self.data)},{size}'})
        self.data.extend(struct.pack('>I', size) + body)
        return window

    def card(self, line):
        window = self.window(line)
        return [
            call(0x3005, 1),
            call(0x202A, 1, {'str': 'edn_bg00'}, 0),
            call(0x306B, 4),
            call(0x301C, 5, 2, 0, 0, 0, 0),
            window,
            call(0x301E),
            call(0x3005, 1, 15),
            call(0x202B, 1, 0),
        ]

    def say(self, unit, line, question=False, act=None):
        window = self.window(line)
        side = 1 if unit in VALLEY else 2
        window['wait'] = int(not question)
        nodes = [call(0x301A, 1, unit, 0, side, KITS[unit]), window,
                 call(0x3057 if question else 0x301E)]
        if act == 'talk':
            return [{'op': 0x6003, 'wait': 1, 'args': [{'int': 0}]},
                    {'block': [
                        {'op': 0x6004, 'wait': 1, 'args': [{'int': 0}]},
                        {'block': [call(0x305F, unit, 1, 50002, 1), call(0x3002, 42),
                                   call(0x305F, unit, 1, 50000, 1)]},
                        {'op': 0x6004, 'wait': 1, 'args': [{'int': 0}]},
                        {'block': nodes},
                    ]}]
        if act == 'alert':
            return [emote(unit, 0), *nodes]
        if act == 'shock':
            return [emote(unit, 4), *nodes]
        return nodes

    def scene(self, *lines):
        out = []
        for entry in lines:
            if len(entry) == 3:
                unit, line, act = entry
                out.extend(self.say(unit, line, act=act))
            else:
                unit, line = entry
                out.extend(self.say(unit, line))
        return out


def squad():
    game = GameData()
    teams = game.load_teams()
    next(team for team in teams if team['code'] == VALLEY_TEAM)['captainUnitNo'] = YOROI
    game.save_teams(teams)
    players = game.load_players()
    leo = next(p for p in players if p['unitNo'] == LEO)
    mirror = dict(leo, unitNo=MIRROR, faceNo=MIRROR, facePal2D=MIRROR, defaultWearNo=WEAR,
                  nickname=mirror_leo.NICKNAME, fullname='鏡の世界のレオ',
                  furiganaName='かがみのせかいのれお', description='[鏡/かがみ]の[世界/せかい]から[来/き]た　もうひとりのレオ。\n[左足/ひだりあし]のドリブルで　[仲間/なかま]を[助/たす]ける。')
    offsets = {'shoot': -2, 'dribble': 2, 'defense': -2, 'pass': 1, 'speed': 2, 'guts': -2, 'luck': 1}
    assert sum(offsets.values()) == 0
    for stat, delta in offsets.items():
        for level in ('Lv1', 'Lv99'):
            mirror[stat + level] += delta
    for i, (command, level) in enumerate(((468, 1), (125, 12), (477, 19), (TWIN_RAION, 45))):
        mirror[f'learn{i}Command'] = command
        mirror[f'learn{i}Level'] = level
        mirror[f'learn{i}Grade'] = 0
    slot = next((p for p in players if p['unitNo'] == MIRROR), players[-1])
    assert slot['unitNo'] == 0 or slot['nickname'].replace('カゲ', 'かげ') == mirror_leo.NICKNAME
    slot.update(mirror)
    game.save_players(players)
    mirror_leo.install()


BLOOM, WALL, TWIN, INFERNO = 905401, 905402, 905403, 905404
SLIDE, BLOOM_KEEPER, BLOOM_NET = 905405, 905406, 905407
INFERNO_KEEPER, INFERNO_NET = 905408, 905409
CONCEDE, CELEBRATE = 905410, 905411
TACKLE_DELAY = 19
GARRISON_DELAY = 3
COUNTER_DELAY = 10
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
        impact[:impact.index(call(0x3047))] = [call(0x7001, {'ptr': 'L1'}, expr(0x401B, keeper_side))]
    switch = impact.index(call(0x600B, {'var': 'L4'}))
    timeline = shot_case(impact[switch + 1]['block'], 3)
    if keeper_side is None:
        frames = timeline[1]['block']
        for i in range(len(frames) - 2, -1, -2):
            cues = frames[i + 1]['block']
            cues[:] = [cue for cue in cues if cue.get('op') != 0x3013]
            if not cues:
                del frames[i:i + 2]
    impact[switch:switch + 2] = timeline
    assert setup[-1] == call(0x7001, {'ptr': 'L4'}, command)
    assert impact[-1] == call(0x6010, 0)
    tree[1]['block'] = setup[:-1] + impact[:-1]
    return text.format_tree(tree)


def goal_reaction(source, players):
    tree = text.parse_text(source)
    body = tree[1]['block']
    variant = next(i for i, node in enumerate(body) if node.get('op') == 0x600B) - 1
    assert body[variant]['op'] == 0x7001
    body[1:variant] = [call(0x7001, {'ptr': f'L{slot}'}, player) for slot, player in enumerate(players, 1)]
    switch = max(i for i, node in enumerate(body) if node.get('op') == 0x600B)
    cases = body[switch + 1]['block']
    cases[:] = [cue for cue in cases if cue.get('op') != 0x3013]
    return text.format_tree(tree)


def build_scripted_acts(folder):
    scripts = {}
    for event, source, args in [
            (BLOOM, 109910, {1: SALEM, 4: 475}),
            (WALL, 109939, {1: YOROI, 2: 'op_406a(1, 2)', 3: 'op_406a(1, 4)', 5: 473}),
            (TWIN, 109790, {1: LEO, 2: MIRROR, 3: SALEM, 4: 486}),
            (INFERNO, 109780, {1: LEO, 2: TRICK, 3: MIRROR, 5: 487}),
            (SLIDE, 102010, {1: BIANCA, 2: 32768 + SANADA, 4: 122})]:
        script = (folder / f'act{source:08}.act').read_text()
        for local, value in args.items():
            prefix = f'    set &L{local}, '
            assignment, = [line for line in script.splitlines() if line.startswith(prefix)]
            script = script.replace(assignment, prefix + str(value))
        if event == WALL:
            start = script.index('    if eq(op_4119()')
            script = script[:start] + '    load_sprite 1, "mbv_c004"\n' + script[script.index('    set_sprite_pos 1,'):]
            script = script[:script.index('    if eq(op_4119()')] + '    op_4060 L1\n    op_304c\n}\n'
        if event in (TWIN, SLIDE):
            sound = 31 if event == TWIN else 32
            script = script[:script.index('    if eq(op_4013()')] + f'    play_se 0, {sound} &\n' + script[script.index('    free_player L1'):]
            script = script[:script.index('    switch op_401a()')] + '    op_304c\n}\n'
        scripts[event] = script
    keeper = (folder / 'act00100001.act').read_text()
    net = (folder / 'act00120000.act').read_text()
    for command, side, struggle, goal in ((475, 1, BLOOM_KEEPER, BLOOM_NET), (487, 2, INFERNO_KEEPER, INFERNO_NET)):
        scripts[struggle] = scripted_finish(keeper, command, side)
        scripts[goal] = scripted_finish(net, command)
    scripts[CONCEDE] = goal_reaction((folder / 'act00110010.act').read_text(),
                                     (expr(0x401B, 1), SALEM, expr(0x406A, 2, 10), expr(0x406A, 2, 11)))
    scripts[CELEBRATE] = goal_reaction((folder / 'act00110000.act').read_text(), (TRICK, LEO, MIRROR))
    return scripts


def actions():
    folder = story.SCRIPTS / 'act'
    manifest = folder / 'pack.json'
    for event, script in build_scripted_acts(folder).items():
        name = f'act{event:08}.act'
        (folder / name).write_text(script)
        entry = f'        {{"code": {event}, "file": "{name}"}}'
        data = manifest.read_text()
        if entry not in data:
            manifest.write_text(data.replace('\n    ]', ',\n' + entry + '\n    ]'))


def script_tree(data):
    return text.tree_from_insts(ssd.parse(data, False))


def match_script(script):
    tree = script_tree(script)
    bodies = {fn: tree[b]['block'] for _, fn, b in functions(tree)}
    full_time = bodies[0x2015]
    assert full_time[-1]['block'] == [call(0x2014)]
    del full_time[-2:]
    assert bodies[4100] == [call(0x200C)]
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
if gt(op_4006(1), op_4006(2)) {{
    set &G9, 1
}}
else 1 {{
    set &G9, 3
}}
""")
    bodies[4099] += [call(0x40CD, BIANCA, 1), call(0x40CD, YOROI, 1), call(0x40CD, LEO, 1), call(0x40CD, TRICK, 1),
                     *text.parse_text('set &F3, 1\nop_4067 5')]
    dialogue = Dialogue(b'')
    say = dialogue.scene

    # 1H min 5: Salem's Death Bloom scores; Yoroi catches the clue under the vines.
    goal = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {SALEM}
op_40fd 1, op_4103({SALEM}), op_4104({SALEM})
fade_in 1
""") + say((KARYU, 'よろい！　もうすぐ５分だぞ！|何が来ても蹴り返してやる！'),
           (YOROI, 'まだセンター付近だ。|そこから打つ気か！？'),
           (CAPTAIN, '宣言どおりだ。見届けろ。|デスブルーム！！'),
           (LEO, 'よろいっ　足もとだっ！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {BLOOM}, 4097
call_external 3, {BLOOM_KEEPER}, 4097
call_external 3, {BLOOM_NET}, 4097
op_40e4 2
op_404e 2, add(op_4006(2), 1)
op_40c8 {SALEM}, 1, 5
stop_bgm 0, 0, 500
call_external 3, {CONCEDE}, 4097
stop_stream 0, 0, 500
resume_bgm 0, 0, 500 &
op_40fa 50, 100, 0, 2
op_3006 0
op_40e7 0
fade_in 1
""") + say((KARYU, 'くそっ…！　両手で押さえたのに|ツルごと押し込まれちまった…！'),
           (LEO, 'あのツル、ボールの軌道まで|隠してやがるのか…！'),
           (YOROI, 'レオ、今の声は助かった。|おまえが叫んだ一瞬だけ|ツルの下にボールが見えたんだ。'),
           (YOROI, '次はここで食い止める。|かりゅうまで届かせねえぞ！')) + text.parse_text(f"""
fade_in 0
op_40c3 1, 1
op_40e5 0
op_40fd 0
set &F3, 2
op_4067 {TACKLE_DELAY}
""")

    # 1H min 24: Sanada reads Bianca's rhythm; wet turf carries Killer Slide into her ankle.
    injury = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {BIANCA}
op_40fd 1, op_4103({BIANCA}), op_4104({BIANCA})
fade_in 1
""") + say((BIANCA, 'レオ、今よ！|安っぽいパスなんて許さないわよ！'),
           (LEO, '１回…２回！　裏だなっ！'),
           (SANADA, 'その足音、さっきから数えてたんだ。|読みどおりだ…キラースライド！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {SLIDE}, 4097
op_3006 0
op_40e7 1
op_406b {BIANCA}, 3600, 1
op_4060 {TRICK}
fade_in 1
""") + say((BIANCA, 'っ…！　ひどい泥はねね…|ユニフォームまで台無しじゃ…っ！'),
           (SANADA, '…まずい、芝が滑りすぎた。|計算外だ…悪かったな。'),
           (LEO, 'ビアンカっ！！　立てるか！？'),
           (BIANCA, 'これくらい平気よ…いたっ！|ボールはライン割ってないわよね！？'),
           (TRICK, '安心しな、俺が拾った！|ビアンカ、無理すんなよ！'),
           (YOROI, 'トリック、少し引け！|前半はこの１０人で耐え抜くぞ！')) + text.parse_text("""
op_40fd 0
op_40e7 0
set &F3, 5
""")

    # Halftime: Mirror Leo arrives; Salem challenges from across the rain; instant auto-sub.
    bodies[4101] += [call(0x406B, BIANCA, 0)] + say(
        (BIANCA, '…足、冷やしてる場合じゃないのに。|せっかくレオにも通じたところよ！'),
        (YOROI, 'ダメだ。おまえはベンチで休め。|無理して壊すな。'),
        (LEO, 'ん？　今　トン、トンって…|おい、まだ足動かしてんのかよ！？'),
        (BIANCA, '私じゃないわ。あんたの足の下よ！'),
        (MIRROR, '…どけよ、息できねぇだろ！|助けに来て頭ふまれるとか、|どんな扱いだよまったく！'),
        (LEO, 'うわっ、水たまりがしゃべった！？|おまえ、ほんとに来てくれたのか！'),
        (CAPTAIN, '……いたか、逃亡者め。|こっちへ来い。おまえのユニフォームも|用意してある。'),
        (MIRROR, 'けっ、誰が着るかよ！|昔のサーレムならまだしも、|今のシュラウドは大っきらいだ！'),
        (MIRROR, 'じゃんけんで勝つたび、いちばんヘタな|やつ選んでさ…何本もパス出して|やってたくせによ！'),
        (CAPTAIN, '……あいつは、よく走った。|それだけだ。'),
        (MIRROR, 'なのに今は「吸収しろ」だぁ！？|ふざけんなっての！'),
        (BIANCA, 'ねえ、そこの銀髪。|さっきの足音、もう一回やってみせて。'),
        (MIRROR, 'あ？　これかよ。トン、トン！'),
        (BIANCA, 'ふうん…悪くないセンスね。|よろい、私の代わりはこいつよ。'),
        (CAPTAIN, '……ふん。そっちにつく気か。|いいだろう。ふたりまとめて|刈り取ってやる。'),
        (LEO, '上等だっ！　おい、そこから左へ|一気に抜けられるか！？'),
        (MIRROR, '目ぇつぶってても抜けるっつーの！|じゃ、右はあんたに任せたぞ！'),
        (YOROI, 'ほら、替えのウェアだ。|後半はレオがふたりだ！|頼んだぞ、かげレオ！'),
        (KAGE_SHITOU, 'やれやれ…。|そっちのよろいも　ひとりで|あのシュートを止める気か。'),
        (YOROI, 'しとう！？　ゆげまで…！|おい　水たまりの中に|まだふたりいるぞ！'),
        (KAGE_YUGE, '俺たちが　鏡の世界で|かげヨロイと練習してる技がある。|ザ・ギャリソンだ。'),
        (KAGE_SHITOU, '左に俺　右にこいつ。|真ん中のあいつと　３人で踏み込んで|ゴールの前に城を築くのさ。'),
        (KAGE_YUGE, 'だが　何度やっても足音がずれる。|３人の足音が　ひとつに重なれば|俺たちの城が完成するんだ。'),
        (YOROI, 'ひとつに…？　そうか！|レオ！　もう一度　さっきみたいに|叫んでくれ！　おまえの声が合図だ！')) + text.parse_text(f"""
fade_out 0
op_40cd {BIANCA}, 0
set &F4, op_4072({BIANCA})
if or(lt(F4, 2), gt(F4, 11)) {{
    set &F4, 7
}}
if ne(op_406a(1, 16), 0) {{
    op_403f op_406a(1, 16), 1, 1
}}
op_403e {MIRROR}, 34, 16, 0, 1, 1
op_4073 {MIRROR}, F4, 1
op_4120
op_411d
op_40cd {MIRROR}, 1
op_40cd {LEO}, 1
op_40cd {YOROI}, 1
op_40cd {TRICK}, 1
set &F3, 3
op_4067 {GARRISON_DELAY}
""")

    # 2H min 3: Yoroi awakens The Garrison to shut down Death Bloom, then play resumes live.
    garrison = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {SALEM}
op_40fd 0
fade_in 1
""") + say((CAPTAIN, 'またそこに立つか、よろい。|同じ花をもう一輪咲かせてやる。|デスブルーム！！'),
           (MIRROR, 'よろい！　ツルは２本だ！|１本目につられんなよ！'),
           (YOROI, 'ふたりとも　俺の両わきへ！|レオの声に合わせて　踏み込むぞ！'),
           (LEO, 'よろいっ　足もとだっ！！'),
           (YOROI, 'ザ・ギャリソン！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {BLOOM}, 4097
op_4059 {YOROI}, {GARRISON}
call_external 3, {WALL}, 4097
op_3006 0
op_40e7 1
op_4060 {YOROI}
op_40fd 0
fade_in 1
""") + say((KAGE_YUGE, '…聞いたか　シトウ。|今の足音…。'),
           (KAGE_SHITOU, 'ああ。たったひとつだ。|…先を越されたと知ったら|あいつ　くやしがるぞ。'),
           (YOROI, 'こっから反撃だ！|レオ！　かげレオ！|ふたりとも　前へ上がれっ！！')) + text.parse_text(f"""
op_40fd 0
op_40e7 0
set &F3, 4
op_4067 {COUNTER_DELAY}
""")

    # 2H min 13: Twin Raion splits Salem, his absorbed self's voice breaks through, Raiou Inferno scores.
    counter = text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {LEO}
op_40fd 0
fade_in 1
""") + say((YOROI, 'それっ、レオ！！'),
           (LEO, 'おうっ！'),
           (MIRROR, 'おうっ！'),
           (YOROI, 'あ…しまった、ふたりとも反応した！'),
           (LEO, 'そのまま来い、かげレオ！'),
           (MIRROR, 'へっ、合わせろ！|ツインらいおん！！')) + text.parse_text(f"""
fade_out 1
op_4060 {LEO}
op_40e7 0
op_3006 1
op_4059 {LEO}, {TWIN_RAION}
call_external 3, {TWIN}, 4097
op_3006 0
op_40e7 1
op_40fd 0
fade_in 1
""") + say((CAPTAIN, 'くっ…！　右か、左かっ！？'),
           (KEEPER, 'おい、サーレム！　今おまえの横から|「サーレム、うしろだ！」って――'),
           (CAPTAIN, 'わかってる！！|……っ！？　今の声、誰だ…！？'),
           (MIRROR, 'レオ！　トン、トン！'),
           (TRICK, 'おっそいぞーっ！　俺の１点目、|いつまで待たせんだよっ！！'),
           (LEO, 'へへっ、お待たせ！　決めろトリック！|らいおうインフェルノ！！')) + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
op_4059 {LEO}, {RAIOU_INFERNO}
call_external 3, {INFERNO}, 4097
call_external 3, {INFERNO_KEEPER}, 4097
call_external 3, {INFERNO_NET}, 4097
op_40e4 1
op_404e 1, add(op_4006(1), 1)
op_40c8 {TRICK}
stop_bgm 0, 0, 500
call_external 3, {CELEBRATE}, 4097
stop_stream 0, 0, 500
resume_bgm 0, 0, 500 &
op_40fa 50, 0, 0, 2
op_3006 0
op_40e7 0
fade_in 1
""") + say((TRICK, 'よっしゃああ！　まず１点目！|…で、今のパスどっちが出したんだ！？'),
           (LEO, 'ビアンカだよ！　ベンチ見てみろ！'),
           (BIANCA, 'こらーっ！　次はちゃんと名前を|呼んでからパスしなさいよ！|ダサい連携は許さないわよ！'),
           (YOROI, 'ははっ、元気そうだな！|流れはこっちだ、このまま押し切るぞ！')) + text.parse_text("""
fade_in 0
op_40c3 2, 1
op_40e5 0
op_40fd 0
set &F3, 5
""")

    for index, phase, nodes in ((45, 1, goal), (46, 2, injury), (47, 3, garrison), (48, 4, counter)):
        tree += [call(0x3001, index, 4134), call(0x6012, expr(0x7003, {'var': 'F3'}, phase)), {'block': nodes}]
    return encode(tree), bytes(dialogue.data)


def kickoff():
    return [call(0x4058, 4), call(0x2017, AFTER_MATCH), call(0x7001, {'ptr': 'G9'}, 0), call(0x2023, EXHIBITION)]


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
if ne(G27, 0) {{
    op_4073 G27, 16
}}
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


def stage(room):
    return [call(0x2034, room, expr(0x4027)), call(0x200F), *hide_party()]


def challenge_intro(dialogue):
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
    visitors_leave = text.parse_text(f"""
timeline 0 {{
    at_frame 0 {{
        op_3066 {CAPTAIN}, 1, 0.10009765625, 0.139892578125, 11.5, 0.050048828125
    }}
    at_frame 6 {{
        op_3066 {KEEPER}, 1, 1.550048828125, 0.139892578125, 12.0, 0.050048828125
    }}
}}
""")
    friends_enter = text.parse_text(f"""
timeline 0 {{
    at_frame 0 {{
        op_3066 {BIANCA}, 1, 0.10009765625, 0.139892578125, 8.300048828125, 0.0625
    }}
    at_frame 8 {{
        op_3066 {TRICK}, 1, 1.550048828125, 0.139892578125, 8.949951171875, 0.0625
    }}
}}
""")
    initial_cast = {LEO: (0.0, 6.25, 90), YOROI: (1.35, 5.7, 90),
                    CAPTAIN: (0.1, 11.0, 270), KEEPER: (1.55, 12.0, 270)}
    late_cast = {LEO: (0.0, 6.25, 90), YOROI: (1.35, 5.7, 90),
                 BIANCA: (0.1, 8.3, 270), TRICK: (1.55, 8.95, 270)}
    return [
        call(0x3013, 0, 0, 400),
        call(0x3005, 0, 15),
        call(0x3059, LEO, 1),
        *hide_party(),
        *dialogue.card('その夜――。'),
        *scene_setup(initial_cast, 'E307', (0.6, 6.0, 315)),
        *say((LEO, 'よろい、窓のとこまで来てくれ。|ちょっといいから！'),
             (YOROI, '声おとせ。明日は朝いちで|空港だぞ。みんなもう寝てる。', 'talk'),
             (LEO, 'いいからオレの右手、つかんでろ。|絶対にはなすなよ。'),
             (YOROI, '…わけ分からんが、分かった。|で、何を見ろってんだ？'),
             (LEO, 'あいつの右手、よく見てろ。')),
        call(0x305F, LEO, 1, 50002, 1), call(0x3002, 18), call(0x305F, LEO, 1, 50000, 1),
        *say((YOROI, '…おい。今、窓に映ったおまえが|こっちに手を振ったぞ。', 'alert'),
             (LEO, 'だろ？　さっき手を合わせたらさ、|あいつの手だけ氷みたいに冷たかった。'),
             (YOROI, '夜の窓ガラスだろ。'),
             (LEO, '窓は、開けてたんだ。'),
             (YOROI, '……っ！　レオ、あいつ指で|何か書いてるぞ。', 'shock'),
             (LEO, '「た…す…け…」？')),
        call(0x3013, 0, 0, 250), call(0x3002, 10),
        call(0x3011, 0, {'str': 'E210'}, 0), call(0x3012, 0, 0),
        *arrival,
        *say((CAPTAIN, 'そこまでだ。窓から離れろ。'),
             (LEO, 'あっ、消えちまった！|なんだよおまえら、急に！', 'shock'),
             (CAPTAIN, 'シュラウドの主将、サーレムだ。|逃げた最後のひとりを追って来た。', 'talk'),
             (KEEPER, 'わりぃな、夜分に。おれはバルテミ。|おまえにそっくりな「鏡のレオ」を|捜してるんだ。')),
        *camera(0.95, 8.0, 45, 25),
        *say((LEO, '鏡のオレ…！？　あいつ、|「助けて」って書いてたぞ！', 'alert'),
             (CAPTAIN, '鏡の向こうの自分を、こっちの身へ|取り込む。そうしてシュラウドの|１１人は完全になった。'),
             (KEEPER, 'おれは向こうじゃ左、こっちは右きき。|ふたりで組んだら無敵だったが、|試合に出られるＧＫはひとりだろ？', 'talk'),
             (YOROI, '……それで、もうひとりを|呑み込んだってのか。'),
             (KEEPER, 'こないだ右へ飛んだときさ、耳の奥で|「ナイスキー！」って聞こえたんだ。|妙なもんだよな。'),
             (CAPTAIN, 'バルテミ、黙れ。観客の声だ。')),
        *camera(0.7, 7.25, 315, 26),
        *say((CAPTAIN, 'おまえの必殺技「らいおん」。|あいつなら逆の足で出せる。|左右に抜ける力、欲しくないか？', 'talk'),
             (LEO, '……そりゃ欲しいよ！　だからこそ|呑み込むなんてダッセえマネしねえ！|あいつと並んで練習すんだ！'),
             (CAPTAIN, '戯れ言を。今夜の雨で、あいつが|こっちへ抜けられるのは一か所だけだ。|夜明けスタジアム――屋上のピッチだ。'),
             (CAPTAIN, '取り返したければ来い。|勝てば手は出さん。|だが、ひとつ教えておく。', 'talk'),
             (CAPTAIN, '前半５分、俺がおまえらのゴールに|花を咲かせる。１１人そろってるうちに|止めてみろ。')),
        *camera(0.95, 8.0, 45, 22),
        *say((LEO, '待てバルテミ！　おまえ、あいつと|よく練習してたんだろ！？'),
             (KEEPER, '…居残りのシュート練習な。いつも|おれの左を狙ってきたが、左手が腫れた|日だけ右へ蹴りやがった。', 'talk'),
             (CAPTAIN, 'だからあいつは甘いんだ。行くぞ。'),
             (KEEPER, '…レオ、窓の下のほう見とけよ。|あいつ、続きを書いてたぜ。')),
        call(0x3013, 0, 0, 350),
        *visitors_leave,
        call(0x3059, CAPTAIN, 1), call(0x3059, KEEPER, 1),
        call(0x3011, 0, {'str': 'E306'}, 400), call(0x3012, 0, 0),
        *camera(0.55, 6.4, 315, 20),
        *say((LEO, '「たすけて」じゃねえ…！|「たすけに　いく」！？', 'alert'),
             (YOROI, '助けに来るのは向こうかよ。|…おい、どうしたレオ。'),
             (LEO, 'さっき一瞬だけさ、あいつの左足|ほしいと思っちまった。手ぇつないだら|オレたちも混ざっちまうのかな…。'),
             (YOROI, 'レオ、オレの手を見ろ。|おまえが離してもオレが握っててやる。|あいつの手を取るときは任せろ。', 'talk'),
             (LEO, '……へへ、そりゃ頼もしいや！')),
        call(0x3058, BIANCA, 1, WEAR), call(0x305A, BIANCA, 1, fixed(0.1), fixed(0.14), fixed(10.5)),
        call(0x305C, BIANCA, 1, fixed(270)),
        call(0x3058, TRICK, 1, WEAR), call(0x305A, TRICK, 1, fixed(1.55), fixed(0.14), fixed(11.3)),
        call(0x305C, TRICK, 1, fixed(270)),
        *friends_enter,
        *camera(0.75, 7.4, 315, 18),
        *say((TRICK, 'おーい、夜中に何騒いでんだ！|こちとら明日に向けて３点取る|イメージトレ中だったんだぞ！', 'talk'),
             (BIANCA, '窓をトン、トンって鳴らしたの|あんたたち？　寝ぼけたトリックが|飛び起きて壁に頭ぶつけたじゃない。'),
             (TRICK, 'だってよ、おまえの合図そっくり|だったんだぜ！　足で１回なら足もと、|２回なら相手の裏へ走れってやつ！', 'alert'),
             (LEO, 'へえっ、すげえ合図じゃん！|ちょっとやらせてみろよ！')),
        call(0x3067, LEO, 1, fixed(0.12), 8, fixed(0.08)), call(0x3002, 3),
        call(0x3067, LEO, 1, fixed(0.12), 8, fixed(0.08)),
        *say((TRICK, 'おっ、ちゃんと窓から返ってきたな！'),
             (BIANCA, '…待って、私は鳴らしてないわよ。|窓ガラス、見て！', 'shock'),
             (LEO, 'あいつ、トリックの裏に回り込んで|笑ってやがる！　話が早えな！'),
             (BIANCA, 'ねえ、あそこのビルの屋上…|今、照明がついたわ。|ずいぶん派手なお誘いね。', 'talk'),
             (LEO, 'よろい！　ベンチにひとつ席と、|替えのユニフォーム持ってこうぜ！'),
             (YOROI, 'おう。……サイズはどうするかって？|おまえと同じに決まってんだろ。'),
             (LEO, 'あっ、そっか！')),
        call(0x2018, SHROUD_READY),
        call(0x201A, LODGE_ARROW, 0, {'str': '準備ができたら　レオに話しかけよう！'}),
        *dialogue.say(YOROI, '準備はいいか？|夜明けスタジアムへ　出発するぞ！', question=True),
        call(0x6008, expr(0x4020)),
        {'block': [
            call(0x301E),
            *exit_scene(late_cast),
            *prepare_roster(),
            *kickoff(),
        ]},
        call(0x600C, 1),
        {'block': [
            call(0x301E),
            *say((LEO, 'よし、しっかり整えてから行こうぜ！|準備ができたら、窓辺で声かけてくれ！')),
            *exit_scene(late_cast),
            *restore_lodge_party(270.0),
            call(0x2013),
        ]},
    ]


def rematch_prompt(dialogue):
    say = dialogue.scene
    return [
        *dialogue.say(LEO, '夜明けスタジアムへ　行くか？|準備ができたら出発しようぜ！', question=True),
        call(0x6008, expr(0x4020)),
        {'block': [
            call(0x301E),
            call(0x3013, 0, 0, 400),
            call(0x3005, 0, 15),
            call(0x3059, LEO, 1),
            *hide_party(),
            *prepare_roster(),
            *kickoff(),
        ]},
        call(0x600C, 1),
        {'block': [
            call(0x301E),
            *say((LEO, 'おう、万全にしてから行こうぜ！')),
            call(0x2013),
        ]},
    ]


def defeat_regroup(dialogue):
    say = dialogue.scene
    cast = {LEO: (0.0, 6.25, 90), YOROI: (1.35, 5.7, 90)}
    return [
        *restore_roster(),
        *stage(65503),
        *scene_setup(cast, 'E307', (0.6, 6.0, 315)),
        *say((YOROI, 'くそっ…あのツルの勢い、|半端じゃねえな。', 'talk'),
             (LEO, 'まだ終わってねえ！　体制を立て直して|もう一回ぶつかりに行こうぜ！'),
             (YOROI, 'おう。装備も作戦も見直してからだ。|体制整えたら、また窓辺で合図しろ。')),
        *exit_scene(cast),
        *restore_lodge_party(270.0),
        call(0x2013),
    ]


def aftermath(dialogue):
    say = dialogue.scene
    cast = {
        LEO: (0.0, 1.8, 90),
        MIRROR: (0.0, 3.0, 90),
        YOROI: (1.3, 1.4, 90),
        TRICK: (-1.3, 1.6, 90),
        KARYU: (-1.8, 2.4, 60),
        CAPTAIN: (0.2, 4.3, 270),
        KEEPER: (1.5, 4.1, 270),
    }
    return [
        *stage(65502),
        *scene_setup(cast, 'E303', (0.1, 2.8, 315), y=0.16),
        *say((LEO, '勝ったああっ！　よろい、さっきの|見てたか！？', 'alert'),
             (YOROI, '耳もとで何べんも叫ぶな。|ちゃんと見てたよ。'),
             (CAPTAIN, '……俺たちが、負けたのか。|あのふたりに。'),
             (MIRROR, '３人だよ、トリックを忘れんな。'),
             (TRICK, 'あたりめえだ！　次はあと２点|ぶち込んで、ハットトリック決めるぜ！', 'talk'),
             (KARYU, 'ぼくも負けてられないぞ！|次はあの花びらごと蹴り返してやる！')),
        *say((LEO, 'そうだ、ビアンカの足は平気なのか！？'),
             (YOROI, '医者に診せてきた。しばらく安静だが|骨は平気だそうだ。さなだも黙って|付き添ってたぜ。', 'talk'),
             (YOROI, 'ビアンカから伝言だ。|「次のパスは私が出す。|泥だらけの芝なんてお断りよ」だとよ。')),
        *camera(0.7, 3.8, 45, 28, y=0.16),
        *say((YOROI, 'サーレム。さっきおまえ、誰に向かって|「わかってる」って叫んだんだ？'),
             (CAPTAIN, '……っ。あれは――', 'alert'),
             (KEEPER, 'おれもはっきり聞いたぜ。|「サーレム、うしろだ！」ってな。|あれも観客の声かよ？', 'talk'),
             (CAPTAIN, '……いや。あいつだ。|試合が終わったあと、いつもひとりで|グラウンドの石を拾ってたやつだ。'),
             (MIRROR, 'おまえが声かけるまで、ずーっと|拾ってたもんな。'),
             (CAPTAIN, '……まだ、中にいやがったか。|「おまえも石ぐらい拾え」だとよ。|うるさいやつだ。'),
             (KEEPER, 'はは、磁石みたいに引き合ったか。|おれもまた右へ飛んでみるかね。', 'talk'),
             (CAPTAIN, '次はトリックにもマークをつける。|……まずは、あいつの声を聞くところ|からだな。')),
        *camera(0.0, 2.35, 315, 25, y=0.16),
        *say((MIRROR, '……雨が上がってきた。|水たまりが乾く前に、おれは帰るよ。'),
             (LEO, '待てよ！　まだ左足のコツ、|教えてもらってねえぞ！', 'alert'),
             (MIRROR, 'おれのほうこそ聞きてえよ。|なんであの瞬間ドンピシャで待てた？', 'talk'),
             (LEO, 'おまえが蹴る前、左のまゆ毛が|ぴくって上がるんだよ！'),
             (MIRROR, 'はぁ！？　それ、あんたもだぞ！', 'shock'),
             (LEO, 'うそだろ！？　オレも左か！？'),
             (MIRROR, '右だよ！　鏡で見てみろっての！')),
        turn(MIRROR, 270), call(0x3002, 14),
        *say((LEO, 'へへっ、また明日な！　せーのっ！')),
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
        *say((YOROI, '……やっとハイタッチできたな。'),
             (LEO, 'あれ、よろい。オレのもう片方の手は？'),
             (YOROI, 'おまえが自分から手を出したからな。|もう必要ねえだろ。', 'talk'),
             (LEO, '見ろよこれ！　あいつ、手のひらに|指で書いてきやがった！'),
             (YOROI, '「あ　し　た」……か。'),
             (LEO, 'よーし、明日も全力だ！'),
             (YOROI, '浮かれんな、すぐ空港へ出発だぞ！|最後のノート、忘れんじゃねえぞ！')),
        *exit_scene(cast),
        call(0x2017, RETURN_LODGE),
        call(0x4090, {'str': 'mr22i03'}, -1, fixed(0.0), fixed(0.0), fixed(0.0), fixed(0.0)),
    ]


MARKER = call(0x3070, {'str': 'Daybreak'})
RESUME = call(0x3058, expr(0x4045, 0), 0)
AIRPORT_OBJ = call(0x201A, 35080087, 1, {'str': '最後のノートだ！ライオコット空港へ！！'})


def patch_event(script, messages):
    tree = script_tree(script)
    blocks = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in functions(tree)}
    lobby = blocks[63]
    if MARKER in lobby:
        start = lobby.index(MARKER)
        first = next((n for i, _, b in functions(tree) if tree[i]['args'][0]['int'] >= 63
                      for n in _walk(tree[b]['block'][start if tree[i]['args'][0]['int'] == 63 else 0:])
                      if n.get('op') == 0x301D), None)
        if first is not None:
            messages = messages[:int(first['args'][0]['str'].split(',')[0][1:])]
        if call(0x2018, SHROUD_WAIT) in lobby[start:]:
            rebuilt = []
            for node in lobby[start + 1:]:
                if node == call(0x2018, SHROUD_WAIT):
                    rebuilt.append(call(0x2018, AIRPORT_FLAG))
                elif node.get('op') == 0x201A and node['args'][0] == {'int': LODGE_ARROW}:
                    rebuilt.append(AIRPORT_OBJ)
                elif node.get('op') in (0x3058, 0x305A, 0x305C) and node['args'][:2] == [{'int': LEO}, {'int': 1}]:
                    continue
                else:
                    rebuilt.append(node)
            lobby[start:] = rebuilt
        else:
            final = blocks[max(blocks)]
            if RESUME not in final:
                final = final[1]['block']
            lobby[start:] = final[final.index(RESUME):]
        tree = tree[:next(i for i, _, _ in functions(tree) if tree[i]['args'][0]['int'] == 64)]
    restore = lobby.index(RESUME)
    assert lobby[restore - 1] in (call(0x3059, 2338, 1), call(0x3059, LEO, 1)) and lobby[-1] == call(0x2013)
    continuation = list(lobby[restore:])
    assert call(0x2018, AIRPORT_FLAG) in continuation and AIRPORT_OBJ in continuation

    # Let vanilla Block 63 end cleanly with full overworld control to save/prep before Daybreak.
    x, y, z = LEO_WAIT_POS
    wait_continuation = []
    for node in continuation:
        if node == call(0x2018, AIRPORT_FLAG):
            wait_continuation.append(call(0x2018, SHROUD_WAIT))
        elif node == AIRPORT_OBJ:
            wait_continuation.append(call(0x201A, LODGE_ARROW, 1, {'str': '宿舎の窓辺で　レオに話しかけよう！'}))
        elif node == call(0x3004, 0):
            wait_continuation.extend([
                call(0x3058, LEO, 1, WEAR),
                call(0x305A, LEO, 1, fixed(x), fixed(y), fixed(z)),
                call(0x305C, LEO, 1, fixed(90.0)),
                node,
            ])
        else:
            wait_continuation.append(node)
    lobby[restore:] = [MARKER, *wait_continuation]

    dialogue = Dialogue(messages)
    intro_guard = call(0x6012,
                       expr(0x7002, expr(0x700F, {'var': 'G57'}, 1)),
                       expr(0x7003, {'var': 'G8'}, 0),
                       expr(0x7003, {'var': 'G5'}, SHROUD_WAIT))
    ready_guard = call(0x6012,
                       expr(0x7002, expr(0x700F, {'var': 'G57'}, 1)),
                       expr(0x7003, {'var': 'G8'}, 0),
                       expr(0x7003, {'var': 'G5'}, SHROUD_READY))
    defeat_guard = call(0x6012, expr(0x7003, {'var': 'G8'}, AFTER_MATCH), expr(0x7003, {'var': 'G9'}, 3))
    win_guard = call(0x6012, expr(0x7003, {'var': 'G8'}, AFTER_MATCH), expr(0x7003, {'var': 'G9'}, 1))
    outdoor_guard = call(0x6012, expr(0x7003, {'var': 'G8'}, OUTDOOR_AFTERMATH))
    lodge_guard = call(0x6012, expr(0x7003, {'var': 'G8'}, RETURN_LODGE))

    # Strip one-time Orpheus unlocks from the post-Daybreak airport handoff (already granted at Block 63).
    airport_handoff = [*stage(65503), *[
        node for node in continuation
        if node.get('op') not in (0x40C9, 0x407F, 0x4097, 0x40CD, 0x2028, 0x2025)
        and node != call(0x7001, {'ptr': 'G23'}, 34)
    ]]

    tree.extend([
        call(0x3001, 64, 4131), intro_guard, {'block': challenge_intro(dialogue)},
        call(0x3001, 65, 4131), ready_guard, {'block': rematch_prompt(dialogue)},
        call(0x3001, 66, 4115), defeat_guard, {'block': defeat_regroup(dialogue)},
        call(0x3001, 67, 4115), win_guard, {'block': [
            call(0x4059, YOROI, GARRISON),
            call(0x4059, LEO, TWIN_RAION),
            call(0x4059, LEO, RAIOU_INFERNO),
            *restore_roster(),
            call(0x2017, OUTDOOR_AFTERMATH),
            call(0x4090, {'str': 'mr22b02'}, -1, fixed(0.0), fixed(0.0), fixed(0.0), fixed(0.0)),
        ]},
        call(0x3001, 68, 4119), outdoor_guard, {'block': aftermath(dialogue)},
        call(0x3001, 69, 4119), lodge_guard, {'block': airport_handoff},
    ])
    return encode(tree), bytes(dialogue.data)


def _walk(nodes):
    for node in nodes:
        if 'block' in node:
            yield from _walk(node['block'])
        else:
            yield node


def patch_field(script):
    tree = script_tree(script)
    insert_at = len(tree)
    for i, _, b in reversed(list(functions(tree))):
        index = tree[i]['args'][0]['int']
        if index in (140, 141):
            del tree[i:b + 1]
        if index >= 140:
            insert_at = i
    assert max(tree[i]['args'][0]['int'] for i, _, _ in functions(tree) if i < insert_at) == 139
    x, y, z = LEO_WAIT_POS
    on_lodge = expr(0x7011, expr(0x4027), {'str': 'mr22i03'})
    is_wait = expr(0x7003, {'var': 'G5'}, SHROUD_WAIT)
    is_ready = expr(0x7003, {'var': 'G5'}, SHROUD_READY)
    shroud_active = expr(0x7010, is_wait, is_ready)
    spawn_block = [
        call(0x3058, LEO, 1, JACKET),
        call(0x305A, LEO, 1, fixed(x), fixed(y), fixed(z)),
        call(0x6008, is_wait),
        {'block': [call(0x305C, LEO, 1, fixed(90.0))]},
        call(0x600C, 1),
        {'block': [call(0x305C, LEO, 1, fixed(270.0))]},
    ]
    talk_block = [call(0x2018, ORPHEUS)]
    tree[insert_at:insert_at] = [
        call(0x3001, 140, 4119), call(0x6012, on_lodge, shroud_active), {'block': spawn_block},
        call(0x3001, 141, 4116), call(0x6012, on_lodge, shroud_active, expr(0x7003, expr(0x4015), LEO)),
        {'block': talk_block},
    ]
    return encode(tree)


def install():
    paths = {name: [story.SCRIPTS / (name + ext) for ext in ('.pkb', '.pkh')] for name in ('eve', 'evet', 'mch', 'mcht')}
    records = {name: dict(story.read_archive(*pair)) for name, pair in paths.items()}
    selection = script_tree(records['eve'][TEAM_SELECTION])
    set_starting_lineup(selection)
    field = patch_field(records['eve'][CHAPTER_8])
    event, messages = patch_event(records['eve'][ORPHEUS], records['evet'][ORPHEUS])
    base = records['mch'][34010000]
    match, commentary = match_script(base)
    updates = {'eve': {TEAM_SELECTION: encode(selection), CHAPTER_8: field, ORPHEUS: event},
               'evet': {ORPHEUS: messages},
               'mch': {MATCH_SCRIPT: match}, 'mcht': {MATCH_SCRIPT: commentary}}
    with tempfile.TemporaryDirectory() as directory:
        for name, pair in paths.items():
            if all(records[name].get(k) == v for k, v in updates[name].items()):
                continue
            records[name].update(updates[name])
            temp = [Path(directory) / path.name for path in pair]
            story.pack(sorted(records[name].items()), *temp, compress=name in ('eve', 'mch'))
            assert dict(story.read_archive(*temp)) == records[name]
            for path, packed in zip(pair, temp, strict=True):
                path.write_bytes(packed.read_bytes())
    fixture()
    squad()
    actions()


if __name__ == '__main__':
    install()
