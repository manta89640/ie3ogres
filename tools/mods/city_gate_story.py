"""The riverside challenge between Rakuda's briefing and the second stamina run."""
import tempfile
from pathlib import Path

from city_gate import KEEPER, URATA, INOU, WEAR, STORY_MATCH, MATCH_SCRIPT
from great_valley import UNITS, WEAR as VALLEY, YOROI
from great_valley_story import call, encode, expr, functions, story, text
from shroud_story import Dialogue, camera, emote, fixed, script_tree

TRAINING = 32030800
AKI = 15
KARYU, BIANCA, LEO, TRICK = (UNITS[i] for i in (0, 6, 7, 9))
RIVER, RESULT, RETURN, REGROUP = 10, 20, 30, 40
GROUND = 'mr07b03'
BANK = 'mr02b03'


def kit(unit):
    if unit == KEEPER:
        return WEAR+1
    return WEAR if unit in (URATA, INOU) else VALLEY


class Lines(Dialogue):
    def say(self, unit, line, question=False, act=None):
        visitor = unit in (KEEPER, URATA, INOU)
        portrait = (call(0x301A, 1, AKI, 2, 2) if unit == AKI else
                    call(0x301A, 1, unit, 0, 2 if visitor else 1, kit(unit)))
        window = self.window(line)
        window['wait'] = int(not question)
        return [portrait, window, call(0x3057 if question else 0x301E)]


def travel(step, place):
    return [call(0x2019, step), call(0x4090, {'str': place}, -1, *[fixed(0)] * 4)]


def invitation(lines):
    return [
        call(0x2013),
        *lines.scene(
            (AKI, 'あっ　よろいくん！|さっき　サッカー部の子が|これを届けに来たの。'),
            (YOROI, 'なんだ？　新聞か？'),
            (AKI, 'シティゲート中学校の　学校新聞よ。|ほら　ここのところ…。'),
            (LEO, 'なになに…　「本日　河川敷にて|シティゲート中　日本代表と激突！」'),
            (LEO, 'へえ　そいつは見に行かなきゃな！|……って　日本代表って　俺たちかよ！'),
            (BIANCA, 'ちょっと！　誰が勝手に|試合の約束なんかしたのよ！？'),
            (TRICK, '……裏に　なんか書いてねえか？'),
            (AKI, 'えっ？　あっ　ホントだ！|「３点目を　取りに来い」…？'),
            (TRICK, 'へへっ　やっぱりな！|ときえだのヤツだ！'),
            (YOROI, 'トリック　おまえの知り合いか？'),
            (TRICK, 'ああ。ガキのころ　日が暮れるまで|河川敷で　シュート勝負したんだ。'),
            (TRICK, '２点までは　すぐ取れんだよ。|ところが　あと１点ってとこで|決まって　日が暮れちまってさ…。'),
            (BIANCA, 'へえ。あんたにも　ハットトリックを|決められない相手がいたのね。'),
            (TRICK, 'うっせえ！　だから　決着は|フットボールフロンティアでつけるって|約束したんだよ！'),
            (YOROI, '…で　どうなったんだ？'),
            (TRICK, '……あいつら　来なかったんだ。|１回戦の会場にさ。'),
            (TRICK, 'よろい！　頼む！|走り込みの前に　ちょっとだけ|つき合ってくれねえか！'),
            (YOROI, '何言ってる。　ちょっとで済むかよ。|向こうは　１１人で待ってんだろ？'),
            (TRICK, 'よろい…！'),
            (YOROI, 'よし！　河川敷まで　走って行くぞ！'),
        ),
        *lines.say(AKI, 'シティゲート中と　試合をするのね！|もう　準備はいい？', question=True),
        call(0x6008, expr(0x4020)),
        {'block': [call(0x301E), call(0x3013, 0, 0, 500), call(0x3005, 0, 20), *travel(RIVER, BANK)]},
        call(0x600C, 1),
        {'block': [call(0x301E), *lines.say(AKI, 'じゃあ　準備ができたら|また　声をかけてね！'), call(0x2016)]},
    ]


def face(unit, target):
    return call(0x306F, unit, 1, target, 1)


def pan(x, z, angle=343, duration=30):
    return camera(x, z, angle, duration, y=.21)


def riverside(after=False):
    cast = {
        TRICK: (-4.4, 3.45, KEEPER), YOROI: (-3.1, 3, KEEPER), BIANCA: (-5.7, 2.8, URATA),
        LEO: (-3.9, 1.95, KEEPER), KARYU: (-2.35, 1.9, KEEPER),
        KEEPER: (-4.6, 5.75, TRICK), URATA: (-6, 5.5, YOROI), INOU: (-3.3, 6.4, TRICK),
    }
    if after:
        cast[TRICK] = (-4.4, 4.05, KEEPER)
        cast[URATA] = (-5.9, 4.9, YOROI)
    result = [call(0x2000, 65503 if after else 2, expr(0x4027)), call(0x200F), call(0x2012)]
    result += [call(0x3059, expr(0x4045, i), 0) for i in range(5)]
    result += [call(0x3068, expr(0x4045, i), 0, 0) for i in range(5)]
    for unit, (x, z, _) in cast.items():
        result += [call(0x3058, unit, 1, kit(unit)),
                   call(0x305A, unit, 1, fixed(x), fixed(.21), fixed(z))]
    result += [face(unit, target) for unit, (_, _, target) in cast.items()]
    return [*result, call(0x201B, TRICK, 1), *pan(-4.5, 4.55 if after else 6.1, duration=0),
            call(0x3011, 0, {'str': 'P32' if after else 'E210'}, 500), call(0x3012, 0, 0),
            call(0x3004, 0, 20)]


def kickoff():
    return [call(0x3013, 0, 0, 500), call(0x3005, 0, 20), call(0x4058, 4),
            call(0x2019, RESULT), call(0x7001, {'ptr': 'G9'}, 0), call(0x2023, STORY_MATCH)]


def challenge(lines):
    return [
        *riverside(),
        *lines.scene(
            (KEEPER, '……５、４、３、２、１…。'),
            (TRICK, 'ときえだーっ！！'),
            (KEEPER, '…ジャスト　５分。|雷門から　ここまで走って来るのに|ずいぶん　かかるようになったな。')),
        *pan(-4.3, 3.8), emote(LEO),
        *lines.scene(
            (LEO, 'な　なんだ　あいつ！？|時計なんか　見てなかったぞ！'),
            (TRICK, 'あいつの体内時計は　すげえんだ。|ロスタイムだって　１秒も|狂わずに　当てちまうんだぜ！'),
            (KEEPER, 'おまえが　いつまでも|あと１本　あと１本って言うから|覚えちまったんだよ。'),
            (TRICK, 'へへっ　そりゃ…　悪かったな。')),
        face(KEEPER, YOROI), *pan(-4.5, 4.65),
        *lines.scene(
            (KEEPER, 'シティゲート中サッカー部|キャプテンの　ときえだだ。|急に呼び出して　悪かったな。'),
            (YOROI, 'グレイトヴァリーの　よろいだ。|…ずいぶん　変わった挑戦状だな。'),
            (URATA, 'そいつは　おれが書いたんだ！|新聞部のスポーツ担当　うらた！|ポジションは　フォワードだ！'),
            (BIANCA, 'ねえ。　見出しは立派だけど|その下　真っ白じゃない。|これで　新聞なの？')),
        face(URATA, BIANCA), *pan(-5.4, 4.15),
        *lines.scene(
            (URATA, 'そこは　フットボールフロンティアの|１回戦の記事が　入るはずだったんだ。'),
            (URATA, '写真も　でっかくのせるつもりでさ。|無理言って　１面まるごと|あけてもらったんだぜ！'),
            (URATA, '…なのに　書くことったら|たったの３文字だ。'),
            (URATA, '「不戦敗」…ってな。')),
        call(0x3013, 0, 0, 800), call(0x3002, 22), face(TRICK, URATA),
        *lines.scene(
            (TRICK, 'なあ　ときえだ。　あの日いったい|何があったんだよ！？'),
            (KEEPER, '…前の晩　ひどい雨が降ったろ。|学校から　駅へ行く途中の橋が|流されちまってな。'),
            (INOU, 'ぼく　会場までの道は　何度も|歩いて調べておいたんだ。|でも　まさか橋が…。'),
            (KEEPER, '上流の橋まで　みんなで走ったよ。|会場に着いた時には　もう|次の試合が始まってた。')),
        *pan(-4.25, 5.2), face(TRICK, KEEPER), face(KEEPER, TRICK),
        *lines.scene(
            (KEEPER, 'おかしいよな。　走りながら|あと何分で　キックオフだって|ずっと　わかってるんだ。'),
            (KEEPER, 'あと１０秒…　５秒…　１秒…。|……それでも　足が止まらなくてさ。'),
            (TRICK, 'ときえだ…。')),
        call(0x3011, 0, {'str': 'E307'}, 500), call(0x3012, 0, 0),
        *lines.scene(
            (URATA, '日本代表の選考試合に　呼ばれた|選手の名前も　おれが新聞にのせた。'),
            (URATA, '何度　見直したって|シティゲートのヤツは|ひとりも　いやしねえ！'),
            (INOU, 'あの大会で　ぼくたちのプレーを|見た人なんて　ひとりもいないんだ。|選ばれっこないよ…。'),
            (KEEPER, '…なあ　トリック。|おまえの名前を見つけた時|俺　うれしかったよ。'),
            (KEEPER, 'けどな…　なんで　おまえがそこにいて|俺は　こんな所で　新聞なんか|読んでんだって…！')),
        emote(TRICK, 4), *pan(-4.25, 3.9),
        *lines.scene(
            (KEEPER, '俺たちだって　１試合でもやれたら…|おまえと同じ　代表のユニフォームを|着てたかもしれないんだぞ！！'),
            (TRICK, '……。'),
            (KEEPER, 'だから　今日　ここでおまえたちに|勝って　それを証明してやる！'),
            (YOROI, '…トリック。　おまえ　まさか|手加減しようなんて　思ってねえよな？'),
            (TRICK, '……冗談じゃねえ。|こいつにだけは　死んでも負けるかよ！')),
        call(0x3066, TRICK, 1, fixed(-4.4), fixed(.21), fixed(4.15), fixed(.06)),
        *lines.scene(
            (TRICK, 'ときえだ！　今日は　２点取っても|日が暮れるまで　待ってやんねえぞ！'),
            (KEEPER, 'ふん。　今日は　１点だって|取らせるもんか！'),
            (YOROI, 'よし！　受けて立つぜ！|シティゲート！！')),
        *kickoff(),
    ]


def match_script(base):
    tree = script_tree(base)
    blocks = {fn: tree[b]['block'] for _, fn, b in functions(tree)}
    lines = Lines(b'')
    assert blocks[0x2015][-1]['block'] == [call(0x2014)]
    del blocks[0x2015][-2:]
    blocks[4101] += [
        call(0x6008, expr(0x7003, expr(0x4006, 1), 0)),
        {'block': lines.scene(
            (KEEPER, 'どうした　トリック！|まだ　１点も取ってないぞ！'),
            (TRICK, 'へっ！　３点取るのに|前半も後半も　いるかよ！'))},
        call(0x600C, 1),
        {'block': lines.scene(
            (KEEPER, '…ちっ！　後半は　もう１点も|やらないからな！'),
            (TRICK, 'おいおい　もう１点だあ？|俺が　何点取るつもりか|忘れたわけじゃねえだろ！'))},
        *lines.scene(
            (LEO, 'なあ　トリック。　あいつ|おまえが走り出す前に　もう|そっちに動いてるぞ。'),
            (TRICK, '…ああ。　俺がパスをもらったら|何歩目で蹴るかまで　知ってやがる。'),
            (BIANCA, 'じゃ　あんたが走り出したら|そこへ　パスを出せばいいのね。'),
            (TRICK, 'おい！　話　聞いてたのかよ！？'),
            (BIANCA, '最後まで聞きなさいよ！|あんたが　そこを通り過ぎたあとに|出すのよ。　わかった？　レオ！'),
            (LEO, 'へへっ　なるほどな！|その後ろに　俺が走り込むってわけか！'),
            (TRICK, 'ちぇっ　俺がおとりかよ！|…いいぜ！　何べんでも走ってやる！'),
            (YOROI, 'よし！　今度は　１１人で|あいつの読みを　はずしてやろうぜ！')),
    ]
    return encode(tree), bytes(lines.data)


def victory(lines):
    return [
        *riverside(after=True),
        call(0x3013, 0, 0, 900), call(0x3002, 35),
        *lines.scene(
            (KEEPER, 'はあっ　はあっ…。|……負けたか…。'),
            (URATA, 'ときえだ！　おい　ときえだってば！|試合が終わったんだ。|キャプテンが　あいさつしなくちゃ。'),
            (KEEPER, '…ああ。　そうだったな。')),
        face(KEEPER, YOROI), face(YOROI, KEEPER), call(0x3002, 18),
        *lines.say(KEEPER, '整列っ！！'),
        call(0x3002, 18), *lines.say(YOROI, 'ありがとうございましたっ！！'),
        call(0x3005, 1, 18), call(0x3002, 25), *pan(-4.45, 4.95, 343, 0),
        face(KEEPER, TRICK), call(0x3004, 1, 20),
        *lines.scene(
            (KEEPER, '…トリック。　ちょっといいか。'),
            (TRICK, 'ん？')),
        call(0x3066, KEEPER, 1, fixed(-4.55), fixed(.21), fixed(5.3), fixed(.045)),
        face(TRICK, KEEPER), call(0x3002, 22),
        *lines.scene(
            (KEEPER, '今日　おまえたちに勝ったらさ。|日本代表の監督のところへ|みんなで　行くつもりだったんだ。'),
            (KEEPER, '俺たちにも　選考試合を|やらせてくださいってな。'),
            (TRICK, '…ああ。'),
            (KEEPER, 'これで　あきらめがついた。|……って　言えりゃいいんだけどな。')),
        call(0x3002, 35),
        *lines.say(KEEPER, 'やっぱり　くやしいよ。|俺だって　日本代表に|なりたかった…！'),
        call(0x3002, 32), call(0x3011, 0, {'str': 'E307'}, 700), call(0x3012, 0, 0),
        *lines.scene(
            (TRICK, '……俺さ。　選考試合の日に|おまえのこと　捜したんだぜ。'),
            (TRICK, 'キーパーが集まってるとこに行っても|いねえから　校門のとこまで行ってさ。'),
            (TRICK, 'ひょっとしたら　また　試合に|間に合わねえんじゃないかって…。')),
        *pan(-4.2, 4.3), face(YOROI, TRICK),
        *lines.scene(
            (YOROI, 'そうか。　あの時　何度呼んでも|おまえが戻って来なかったのは|それでか。'),
            (TRICK, 'おまえと　同じチームになったら|いっぺん　やってみたかったんだ。'),
            (TRICK, 'おまえが　ガッチリ止めて|思いっきり　前に蹴るだろ。|そこに　俺が走り込んで…。'),
            (KEEPER, '…そのまま　ダイレクトで|ゴールの右すみへ　ズドンだろ？'),
            (TRICK, 'なっ…！　なんでわかんだよ！？'),
            (KEEPER, '何本　おまえのシュートを|受けたと思ってるんだよ。|…俺だって　何度も考えたさ。')),
        call(0x3002, 25), *pan(-4.6, 5),
        *lines.scene(
            (TRICK, '…だったら　やろうぜ。'),
            (KEEPER, 'えっ？'),
            (TRICK, 'カタール戦が終わったら　ここでだ！|俺が走るから　おまえが蹴ってくれよ！'),
            (KEEPER, '…俺なんかで　いいのか？|日本代表の練習相手が…。'),
            (YOROI, 'ときえだ。　そのパス　俺が|途中でカットしても　いいんだろうな？'),
            (KARYU, 'あのっ！　それなら　あっちの|ゴールは　俺に守らせてください！'),
            (LEO, 'おいおい　俺たちも入れろよ！|また　２人で日が暮れるまで|やるつもりかよ！？'),
            (KEEPER, 'おまえたち…。')),
        face(INOU, KEEPER), *pan(-4, 5.55),
        *lines.scene(
            (INOU, 'ときえだ。　その日は　ぼくが|みんなを連れて来るよ。'),
            (INOU, '今度は　絶対に遅れないように|早めに　学校を出よう。'),
            (KEEPER, '…何言ってんだ。|俺がいなきゃ　誰が時間を計るんだよ。')),
        face(KEEPER, INOU), call(0x3002, 18),
        *lines.say(KEEPER, 'その日は　朝５時半　校門に集合だ！|全員で　走って来るぞ！！'),
        call(0x3013, 0, 0, 700), face(URATA, KEEPER), face(KEEPER, URATA),
        *pan(-5.1, 4.9), call(0x3002, 25),
        *lines.scene(
            (URATA, 'よーし　決まった！|これで　記事の最後が書けるぞ！'),
            (KEEPER, '…負けた試合なんか　そんなに|書くこと　あるのかよ。'),
            (URATA, 'あるさ！　いのうが　どこまで|ボールを追っかけて行ったか！'),
            (URATA, 'おまえが　どんな顔して|ゴールを守ってたか！|みんな　書くんだよ！'),
            (URATA, '…まいったなあ。|１面じゃ　とても入りきらねえや。')),
        call(0x3002, 30), face(YOROI, URATA), *pan(-4.2, 4.35),
        call(0x3011, 0, {'str': 'P32'}, 500), call(0x3012, 0, 0),
        *lines.scene(
            (YOROI, 'うらた！　その新聞ができたら|俺たちにも　１部くれないか。'),
            (TRICK, '俺には　３部くれ！'),
            (BIANCA, '…あんた　新聞まで３つなの？'),
            (TRICK, '１部は俺んち！　もう１部は部室！|それから　あとの１部は…。')),
        face(TRICK, KEEPER), face(KEEPER, TRICK), call(0x3002, 16),
        *lines.scene(
            (TRICK, '久遠監督に　読ませてやるんだよ。|俺の　自慢のライバルの話だぜ！'),
            (KEEPER, '……トリック。'),
            (KEEPER, 'おい　うらた！　それじゃ　こいつが|昔　俺に何回泣かされたかも|ちゃんと書いといてくれよ！'),
            (TRICK, 'ばっ…　泣いてねえよ！')),
        emote(TRICK, 4), face(LEO, YOROI), call(0x3002, 20),
        *lines.scene(
            (YOROI, 'ははっ！　さあ　引きあげるぞ！|グラウンドに戻って　走り込みだ！'),
            (LEO, 'ええーっ！？　今のも　けっこうな|走り込みだったと思うんだけどなあ…。'),
            (KEEPER, 'それじゃ　帰りも計ってやるよ。|雷門まで　今度は４分半だ！'),
            (TRICK, 'よーし！　見てろよ　ときえだ！|３分で帰ってやるぜっ！！')),
        call(0x3066, TRICK, 1, fixed(-4.4), fixed(.21), fixed(.1), fixed(.15)),
        face(LEO, TRICK), *lines.say(LEO, 'あっ！　こら　フライングだぞ！！'),
        call(0x3005, 1, 20), call(0x3002, 25),
        *[call(0x3059, unit, 1) for unit in (YOROI, TRICK, LEO, BIANCA, KARYU)],
        *pan(-4.65, 5.35, 343, 0), face(KEEPER, URATA),
        call(0x3004, 1, 20), call(0x3002, 25),
        *lines.scene(
            (URATA, '…なあ　ときえだ。|おまえ　今　何秒だ？'),
            (KEEPER, '……あっ！'),
            (URATA, 'ははっ！　おまえが　時間を|計り忘れるなんて　初めてだな！'),
            (KEEPER, '…いや。　今日　２回目だ。|さっきの試合の　ロスタイムも|何秒あったか　覚えてないんだ。')),
        call(0x3002, 30), face(KEEPER, INOU),
        *lines.say(KEEPER, '…もう少しでいいから　笛が|鳴らなきゃいいって　思ってたよ。'),
        call(0x3002, 38), call(0x3013, 0, 0, 900), call(0x3005, 0, 30), *travel(RETURN, GROUND),
    ]


def defeat(lines):
    return [
        *riverside(after=True),
        *lines.scene(
            (TRICK, 'くそっ…！　ときえだ！|もう１本…　いや　もう１試合だ！'),
            (KEEPER, '…へへっ　ちっとも変わってないな。|いいぜ　何度でも相手になってやる！')),
        *lines.say(TRICK, 'よろい！　もう一度　やろうぜ！|いいだろ？', question=True),
        call(0x6008, expr(0x4020)), {'block': [call(0x301E), *kickoff()]},
        call(0x600C, 1),
        {'block': [
            call(0x301E),
            *lines.say(YOROI, '一度　雷門に戻って作戦を練り直すぞ。|準備ができたら　秋に声をかけよう。'),
            call(0x3013, 0, 0, 500), call(0x3005, 0, 20), *travel(REGROUP, GROUND),
        ]},
    ]


def school():
    result = [call(0x2000, 65502, expr(0x4027)), call(0x200F)]
    for i, x in enumerate((0, -1, 0, 1)):
        player = expr(0x4045, i)
        result += [call(0x3058, player, 0), call(0x305A, player, 0, fixed(x), fixed(.07), fixed(5 if not i else 6)),
                   call(0x305C, player, 0, fixed(270))]
    return [*result, call(0x3058, AKI, 1), call(0x305A, AKI, 1, fixed(0), fixed(.07), fixed(3.5)),
            call(0x305C, AKI, 1, fixed(90)), call(0x2002), call(0x201B, expr(0x4045, 0), 0),
            call(0x3004, 0, 15)]


def patch_event(script, messages):
    tree = script_tree(script)
    start = next(i for i, _, _ in functions(tree) if tree[i]['args'][0]['int'] == 52)
    original = tree[start+1]
    if tree[start] == call(0x3001, 52, 4119):
        original = tree[start+2]
        assert original['block'][:len(school())] == school()
        original = {'block': original['block'][len(school()):]}
        intro = next(b for i, fn, b in functions(tree) if fn == 4131)
        first = tree[intro]['block'][2]['args'][0]['str']
        messages = messages[:int(first[1:].split(',')[0])]
    assert original['block'][0] == call(0x2013) and call(0x201A, 30900) in original['block']
    lines = Lines(messages)
    tree = tree[:start]

    def handler(number, dispatch, step, body, *checks):
        tree.append(call(0x3001, number, dispatch))
        tree.append(call(0x6012, expr(0x7003, {'var': 'G8'}, step), *checks))
        tree.append({'block': body})

    handler(52, 4119, RETURN, school() + original['block'])
    handler(53, 4131, 0, invitation(lines))
    handler(54, 4119, RIVER, challenge(lines))
    handler(55, 4115, RESULT, victory(lines), expr(0x7003, {'var': 'G9'}, 1))
    handler(56, 4115, RESULT, defeat(lines), expr(0x7004, {'var': 'G9'}, 1))
    handler(57, 4119, REGROUP, [*school(), call(0x201C, 35080010, 0, {'str': '秋に話して　シティゲートに再挑戦だ！'}),
                               call(0x2016)])
    return encode(tree), bytes(lines.data)


def install():
    paths = {name: [story.SCRIPTS / (name + ext) for ext in ('.pkb', '.pkh')]
             for name in ('eve', 'evet', 'mch', 'mcht')}
    records = {name: dict(story.read_archive(*pair)) for name, pair in paths.items()}
    script, lines = patch_event(records['eve'][TRAINING], records['evet'][TRAINING])
    match, half = match_script(records['mch'][34010000])
    updates = {'eve': (TRAINING, script), 'evet': (TRAINING, lines),
               'mch': (MATCH_SCRIPT, match), 'mcht': (MATCH_SCRIPT, half)}
    with tempfile.TemporaryDirectory() as temp:
        for name, paths_for_bank in paths.items():
            key, replacement = updates[name]
            if records[name].get(key) == replacement:
                continue
            records[name][key] = replacement
            packed = [Path(temp)/path.name for path in paths_for_bank]
            story.pack(sorted(records[name].items()), *packed, compress=name in ('eve', 'mch'))
            assert dict(story.read_archive(*packed)) == records[name]
            for target, source in zip(paths_for_bank, packed, strict=True):
                target.write_bytes(source.read_bytes())


if __name__ == '__main__':
    install()
