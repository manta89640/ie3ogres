"""Patch Ch 1-7 field NPC triggers, playable Yoroi party, banners, and overworld chatter."""
import tempfile
from pathlib import Path

from great_valley import JACKET, TEAM, UNITS, WEAR, YOROI
from gv_jacket import JAPAN_JACKET
from great_valley_story import call, encode, expr, functions, set_starting_lineup, ssd, story, text
from gv_ch1_4 import KUDOU
from gv_tryouts import CLUB_KITS, DAIKAKU, HEADPHONES
from gv_script import (
    BIANCA, DREAM, GEMINI, KARYU, LEO, MEIJI, NANRIKU, NARITA, ROBOTEX,
    SANZOU, SHITOU, SUMA, TAJIN, TRICK, UNIT_KITS, VISUAL_ACTOR_OPS,
    YOSHIMINE, YUGE, ZODIAC_WEAR, apply_updates,
)

OBJECTIVE_STR_REPLACES = {
    32010100: {'風丸たちと合流だ！スポーツショップへ！': 'なりたたちと合流だ！スポーツショップへ！'},
    32010150: {'風丸たちと合流だ！スポーツショップへ！': 'なりたたちと合流だ！スポーツショップへ！'},
    32010950: {'鬼道は１人で雷雷軒に…？心配だな…': 'ビアンカは１人で雷雷軒に…？気になるな…'},
    32011300: {'鬼道チームを偵察だ！！河川敷へ行こう！': 'ビアンカたちの様子を見に河川敷へ行こう！'},
    32011350: {'円堂たちの様子を見に\u3000グラウンドへ行こう！': 'よろいたちの様子を見に\u3000グラウンドへ行こう！'},
    32011800: {'ふぶき': 'レオ', 'こぐれ': 'めいじ', 'みどりかわ': 'ロボテックス'},
    32030100: {'虎丸の行き先は「虎ノ屋」？行ってみよう！': 'なんりくの行き先は「虎ノ屋」？行ってみよう！'},
    32030800: {'ヒロトと緑川は何を…？部室の方へ！': 'さんぞうたちは何を…？部室の方へ！'},
    32040300: {'飛鷹！サッカーやろうぜ！！': 'ゆげ、ひとりで特訓か…様子を見に行こう！'},
    32051300: {'円堂くん\u3000もう少し街を見てまわろうよ！': 'よろいくん\u3000もう少し街を見てまわろうよ！'},
    32061300: {'鬼道はアルゼンチン街に…？気になるな…': 'ビアンカはアルゼンチン街に…？気になるな…'},
    32100400: {'きどう？': 'ビアンカ？'},
    32101050: {'円堂？': 'よろい？'},
}

FIELD_CHAPTER_MAPS = {
    31010000: (
        {
            1: YOROI, 2: NARITA, 3: TAJIN, 11: TRICK, 30: BIANCA, 31: LEO,
            2338: LEO, 2352: MEIJI, 2381: KARYU, 2404: DREAM, 2472: SUMA,
            3001: NANRIKU, 3002: YUGE, 3003: DAIKAKU, 3004: ROBOTEX, 3005: SHITOU, 3006: SANZOU,
        },
        {
            ('mr19b01', 10500): {2338: YOSHIMINE},
        },
    ),
    31020000: (
        {3: TAJIN, 30: BIANCA, 3002: YUGE, 3005: SHITOU},
        {
            ('mr19i05', None): {3004: ROBOTEX},
            ('mr19i08', None): {12: KARYU},
        },
    ),
    31030000: (
        {3001: NANRIKU, 3004: KARYU, 3006: SANZOU},
        {},
    ),
    31040000: (
        {9: HEADPHONES, 10: TRICK, 11: LEO, 31: YOSHIMINE, 3002: YUGE, 3007: GEMINI},
        {},
    ),
    31050000: (
        {
            2: NARITA, 3: TAJIN, 10: TRICK, 30: BIANCA, 31: SANZOU,
            2352: MEIJI, 2404: DREAM, 3002: YUGE, 3005: SHITOU,
        },
        {},
    ),
    31060000: (
        {2381: KARYU, 2404: DREAM, 3001: NANRIKU},
        {},
    ),
    31070000: (
        {},
        {('mr22i03', None): {12: ROBOTEX}},
    ),
}

FIELD_CHAT_SPECS = {
    32018000: dict(
        unit_map={30: BIANCA},
        lines={0: '…少し考えごとをしているだけよ。|気にしないで。'},
    ),
    32018100: dict(
        unit_map={1: YOROI},
        lines={0: '世界の連中がどんなサッカーを|してくるのか……|確かめるのが楽しみだな、ビアンカ。'},
    ),
    32018300: dict(
        unit_map={2404: DREAM},
        lines={0: 'ふふ、いい動きだったわね！|本番が楽しみになってきたわ。'},
    ),
    32018310: dict(
        unit_map={2472: SUMA},
        lines={0: '悪くない試合だったぞ。|この手ごたえなら、まだ上を狙えるな。'},
    ),
    32018320: dict(
        unit_map={2381: KARYU},
        lines={0: 'うう…発表までドキドキしますね。|全力を出し切れたとは思うんですが…。'},
    ),
    32018330: dict(
        unit_map={3006: SANZOU},
        lines={0: '人事を尽くして天命を待つ、だな。|やるべきことはピッチで出し切った。'},
    ),
    32018340: dict(
        unit_map={3004: ROBOTEX},
        lines={0: 'いいデータがたくさん取れました。|あとは結果を待つだけですね。'},
    ),
    32018350: dict(
        unit_map={3002: YUGE},
        lines={0: '…今はひとりにしておいてくれ。|整理したいことがあるんだ。'},
    ),
    32018370: dict(
        unit_map={2352: MEIJI},
        lines={0: 'みんな緊張してるなあ。|俺も胸が鳴りっぱなしだぜ！'},
    ),
    32028300: dict(
        unit_map={30: BIANCA},
        lines={
            0: '練習禁止…久遠監督にも|何か考えがあるはずよ。|でも、黙って待つわけにもいかないわ。',
            1: '立ち止まってはいられないもの。|目指すは世界一よ。|さあ、特訓を始めましょう！',
        },
    ),
    32028310: dict(
        unit_map={3005: SHITOU},
        lines={
            0: 'チッ、騒がしい連中だ…。|監督の狙いも読めねえのかよ…。',
            1: 'フン、ようやく気づいたか。|ま、せいぜい足引っ張るなよ。',
        },
    ),
    32028320: dict(
        unit_map={3004: ROBOTEX},
        lines={
            0: 'このタイミングで練習禁止とは|監督もだいたんな判断をしますね。',
            1: 'そういえば隣の部屋、|急に静かになりましたね…。',
            2: 'この状況でも自主特訓とは|さすがです。ぼくも負けられません。',
        },
    ),
    32028330: dict(
        unit_map={3: TAJIN},
        lines={
            0: '外出禁止って、部屋でずっと|じっとしてろってことかよ！？|それだけは勘弁だぜ…。',
            1: '…って、さすがに冗談だぜ！',
            2: '目指すは世界一だ！！',
            3: 'よろい、気合い入ったな！|こうなったら特訓あるのみだぜ！',
        },
    ),
    32038000: dict(
        unit_map={3001: NANRIKU},
        lines={
            0: 'よろいさん、手伝い|ありがとうございます！',
            1: 'おかげで今日はいつもより|お店も活気が出てますよ！',
        },
    ),
    32018360: dict(
        unit_map={3003: DAIKAKU}, trial_uniforms=True,
        lines={0: 'あと１枚しか　撮れないや。|代表が決まるまで　とっとこうっと！'},
    ),
    32048150: dict(
        unit_map={9: HEADPHONES},
        lines={0: 'ちょっと　耳をすましてみてよ。|…ほら　あっちでも　こっちでも|ボールをける音がするだろ？'},
    ),
    32048340: dict(
        unit_map={9: HEADPHONES},
        lines={
            0: '今日は　ヘッドホンを|家に置いてきたんだ。',
            1: '決勝の大歓声だよ！|こればっかりは　ナマで聴かなきゃ|もったいないもんね！',
        },
    ),
    32048320: dict(
        unit_map={11: LEO},
        lines={0: '世界大会の切符はこの一戦だ。|決勝戦、絶対に取るぞ！'},
    ),
    32048350: dict(
        unit_map={31: YOSHIMINE},
        lines={
            0: '決勝の大一番だ！　こいつは|いい絵になりそうだぜ！',
            1: 'けどな　いつまでも外から|描いてばかりじゃ　つまらねえ。|今度は俺も　あの中に入るぜ！',
        },
    ),
    32058000: dict(
        unit_map={3002: YUGE},
        lines={0: '……。|この馬、いい目をしているな。'},
    ),
    32058010: dict(
        unit_map={30: BIANCA},
        lines={
            0: 'ほら見てください、よろいさん！|ナイツオブクィーンの写真ですよ。|こんなものまで売ってるんですね～。',
            1: 'イングランドはサッカー発祥の地よ。|地元の熱気が高いのも|当然ね。',
            2: 'へえ、ビアンカさん詳しいですね！|もしかしてイングランドに|来たことがあるんですか？',
            3: '……ええ、まあね。|少しだけ調べたことがあるの。',
        },
    ),
    32058017: dict(
        unit_map={30: BIANCA},
        lines={
            0: '海外のクラブ事情を昔すこし|調べたことがあってね。|ここはその本場というわけよ。',
            1: '……つまらない話をしたわね。|忘れてちょうだい。',
        },
    ),
    32058020: dict(
        unit_map={2: NARITA, 3: TAJIN},
        lines={
            0: 'しかし試合の前に敵チームを|パーティに招くとはな。|ずいぶんと余裕じゃねえか…。',
            1: 'よろい、俺決めたぜ！|今日から英国紳士を目指す！',
            2: '犯人はおまえだ！|……なーんてな。',
            3: 'どこの英国紳士だよ。|どこの。',
            4: 'まあ、向こうが余裕こいてるなら|ピッチで目を覚まさせてやるだけだ。',
            5: 'ライオコット島にいると|世界旅行してるみたいで|ワクワクするぜ！',
        },
    ),
    32058040: dict(
        unit_map={10: TRICK},
        lines={
            0: 'このあいだの開会式、|地元の仲間もテレビで|見てくれてたってよ。',
            1: 'ちゃんと映ってたぜって|メッセージが来てたんだ。|恥ずかしいけど悪くねえな。',
            2: 'せっかくだ、地元のみんなに|何か土産を買って帰るか。',
        },
    ),
    32058050: dict(
        unit_map={31: SANZOU},
        lines={0: 'この街並み、実に趣深いな。|試合前のいい気分転換になる。'},
    ),
    32058070: dict(
        unit_map={3005: SHITOU},
        lines={0: 'おい、まだ用は終わんねえのか。|お上品な建物ばっかで|肩が凝ってきたぜ…。'},
    ),
    32058120: dict(
        unit_map={2352: MEIJI},
        lines={0: 'おおっ、ごちそうが山ほどあるぜ！|どれから食べようかな！'},
    ),
    32058170: dict(
        unit_map={30: BIANCA},
        lines={0: '今、イングランドサッカーの話を|聞いていたところよ。|なかなか興味深いわね。'},
    ),
    32058180: dict(
        unit_map={2404: DREAM},
        lines={0: 'この服、ちょっときゅうくつね…。|早くユニフォームに着替えて|ピッチを走りたいわ！'},
    ),
    32068000: dict(
        unit_map={2381: KARYU},
        lines={0: 'よろいさん、ありがとうございます！|ぼくも焦らずじっくり|自分だけの技を完成させます！'},
    ),
    32068100: dict(
        unit_map={2404: DREAM},
        lines={0: '留守番は任せてちょうだい！|万が一のことがあっても|私がしっかりまとめておくわ。'},
    ),
    32068200: dict(
        unit_map={3001: NANRIKU},
        lines={0: '試合、頑張ってきてください！|みんなならきっと勝てますよ！'},
    ),
    # Map blocker events (320X9xxx & 32108200)
    32019000: dict(
        unit_map={1: YOROI},
        lines={0: '商店街はこっちじゃねえな。|道を戻ろう。'},
    ),
    32019100: dict(
        unit_map={1: YOROI},
        lines={0: '今は学校から出られねえな。|響木さんが来るまで|他の連中と話しておくか。'},
    ),
    32019110: dict(
        unit_map={1: YOROI},
        lines={0: '……閉まってるな。|仕方ねえ、別の場所を回るか。'},
    ),
    32019200: dict(
        unit_map={1: YOROI},
        lines={0: 'よろいくん、私たちは|雷門グラウンドで特訓しましょう。'},
    ),
    32029000: dict(
        unit_map={1: YOROI},
        lines={0: '今は合宿所から出られねえな。|……久遠監督は何を考えてるんだ。'},
    ),
    32059120: dict(
        unit_map={3: TAJIN},
        lines={
            0: 'あれっ、よろいさん？|橋の向こうは外ですよ～！|早く決めてくださいね～！',
            1: 'そうだぜ、よろい！|ひとりだけ逃げようなんて|なしだぞ！！',
        },
    ),
    32059200: dict(
        unit_map={3: TAJIN},
        lines={
            0: 'よろいくん、どこへ行くの？',
            1: 'よろいさん、どこへ行くんですか？',
            2: 'よろいくん、どこへ行くの？',
            3: 'よろい、どこ行くんだよ？',
        },
    ),
    32059300: dict(
        unit_map={1: YOROI},
        lines={
            0: 'まだパーティの途中だな。|正装に着替えて来いと言われたが…|アキに聞けばわかるか。',
            2: 'エドガーと勝負か…。|フィディオやテレスとも違う、|どんな蹴球をしてくるのか見ものだ。',
        },
    ),
    32069000: dict(
        unit_map={1: YOROI, 30: BIANCA},
        lines={
            0: 'チームＫは目の前だ。|フィディオたちの分まで|俺たちが止めに行くぞ。',
            1: 'ええ、影山の企みはここで断つわ。|退くわけにはいかないわね！',
        },
    ),
    32079000: dict(
        unit_map={1: YOROI},
        lines={0: '冬花は面会謝絶なんだよな…。|気にかかるが、今は|久遠監督に任せるしかねえ。'},
    ),
    32099100: dict(
        unit_map={1: YOROI},
        lines={0: 'まずいな…ガルシルドの手下に|囲まれるところだった。|さっきのやつの後を追うか。'},
    ),
    32108200: dict(
        unit_map={1: YOROI},
        lines={3: '天高き塔……か。|……なるほどな。'},
    ),
    # Reachable town NPC & sideline chats across Chapters 1-10
    32018210: dict(
        lines={0: 'レオくーん、がんばるズラ～。|みんなで応援してるズラよ～！'},
    ),
    32018220: dict(
        lines={0: 'うおおお！|ビアンカさんもレオも|がんばるのだあぁぁ！！！'},
    ),
    32018240: dict(
        lines={0: 'おいおい、なんで|ビアンカのチームに|あの荒くれ者がいるんだよ…。'},
    ),
    32018250: dict(
        lines={0: 'あっ、お久しぶりです！|どうです、かりゅうは？|代表になれそうですか？'},
    ),
    32018260: dict(
        lines={0: '地元の仲間がめいじくんの応援に|来ているそうなんです！|また色々お話したいなあ。'},
    ),
    32018270: dict(
        lines={3: '「よろい、絶対に日本代表に|なってね！|あたしも応援しているから。」'},
    ),
    32028100: dict(
        lines={0: 'やっぱりグレイトヴァリーの|サッカーは最高だね！'},
    ),
    32028500: dict(
        lines={
            0: 'おっ、よろい！|グレイトヴァリーの調子はどうだ？|この部室も立派になったよなあ。',
            1: 'そういえばさっき、|音無さんと部員が２人で|部室に入って行ったぜ。',
        },
    ),
    32038100: dict(
        lines={0: 'なんりくがこんなに大勢|お友だちを連れてくるなんて…。'},
    ),
    32038300: dict(
        lines={0: 'おう、よろい！　カツ丼うまかったぜ。|虎ノ屋のボウズとおかみさんにも|よろしく伝えといてくれ。'},
    ),
    32048000: dict(
        lines={
            0: 'ゆげさん！　決勝戦サイコーでした。|やっぱりゆげさんは|オレのヒーローっす！',
            1: 'ゆげさんなら世界一になれます！|そして、てっぺんからの景色を|聞かせてくださいよ。',
        },
    ),
    32048030: dict(
        lines={
            0: 'なんりくが楽しそうに|サッカーをするのを見ていたら|わたしも元気が出てきました。',
            1: 'おかげで今はすっかり|体調も良くなったんですよ。|みなさん、なんりくをお願いしますね。',
        },
    ),
    32048040: dict(
        lines={0: 'なんりく…そのさ、|今までひどいこと言ってごめんな。|世界大会がんばってこいよ！'},
    ),
    32048050: dict(
        lines={0: 'なんりく！　オレたちもがんばるよ。|帰ってきたらまた一緒に|サッカーしような。'},
    ),
    32048080: dict(
        lines={0: 'フレー！　フレー！|グレイトヴァリー！|お土産たくさん買ってきてね！'},
    ),
    32048130: dict(
        lines={0: 'めいじに会いたくて修行の途中で|山を降りてきてしまいました…。|みなさん、めいじをお願いいたします。'},
    ),
    32058013: dict(
        lines={0: 'ねえねえ、よろいさん！|グレイトヴァリーも|写真を作りましょうよ！'},
    ),
    32058100: dict(
        lines={1: 'きっとあなたのおかげでしょうね。|無名のグレイトヴァリーが|アジア予選で優勝できたのも。'},
    ),
    32058110: dict(
        lines={0: 'こら、めいじくん！|そんなにたくさん取っても|食べきれないでしょう？'},
    ),
    32058350: dict(
        lines={0: 'よろいくん！|いよいよ本戦開始だね。|準備はできてる？'},
    ),
    32068300: dict(
        lines={0: 'さっきねっ、グレイトヴァリーの|選手を見たよ！|すごくかっこよかったなぁ。'},
    ),
    32068400: dict(
        lines={0: 'グレイトヴァリー！|イギリスに勝ったそうだが|オレたちはそうはいかないぜ。'},
    ),
    32068420: dict(
        lines={0: 'グレイトヴァリー…。|アジアも最近力をつけてきたというが|お手並み拝見といこうか！'},
    ),
    32078100: dict(
        lines={0: 'よろいくん…もう少し休んだら|宿舎に帰るから心配しないで|先に帰っててね。'},
    ),
    32078400: dict(
        lines={0: 'よろい…わかってるだろう？|オレの全力はまだまだ|あんなものじゃない。'},
    ),
    32078460: dict(
        lines={0: '一之瀬と土門は本来ならば|日本代表の一員として|共に戦ったかもしれん。'},
    ),
    32088010: dict(
        lines={1: 'グレイトヴァリー…。|あの人ならこの試合、|絶対に出たいはずなのに…！'},
    ),
    32098100: dict(
        lines={0: 'よろい。この証拠のつづきは|ロココとやらが|持っていそうなんだろ？'},
    ),
    32098200: dict(
        lines={0: 'ちょっと、よろいくん！|その書類を早く鬼瓦さんに|渡さなければならないんでしょう！？'},
    ),
    32098520: dict(
        lines={0: 'キミたちがグレイトヴァリーか！|話は聞いているよ！|本当に色々とありがとう…！'},
    ),
    32098570: dict(
        lines={0: 'よろいくん！|さっきの証拠は鬼瓦さんに任せて|試合に集中してね…！'},
    ),
    32098590: dict(
        lines={0: 'よろい。相手に何があろうと|決して手を抜こうなどと考えるなよ。'},
    ),
    32108400: dict(
        lines={
            0: 'よろいくん！　決勝戦だね！|本当に色んなことがあったけど…|でもあっという間にも感じる。',
            1: 'グレイトヴァリーのみんなとの出会い。|世界の最強チームとの戦い…。',
        },
    ),
    32108410: dict(
        lines={1: 'でも、そんな私を大介さんは|グレイトヴァリーへ帰した。|最強の日本代表と戦うために。'},
    ),
    32108550: dict(
        lines={0: 'ひさしぶりだな、よろい。|オレもマークたちと一緒に|ガルシルドの悪事を探っていたんだ。'},
    ),
}


def _cond_maps_and_g5(cond):
    maps, g5s = set(), set()

    def walk(obj):
        if isinstance(obj, dict):
            if 'str' in obj and obj['str'].startswith('mr'):
                maps.add(obj['str'])
            if 'int' in obj and obj['int'] >= 10000:
                g5s.add(obj['int'])
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for x in obj:
                walk(x)

    walk(cond)
    return maps, g5s


def _field_overrides(cond, rules):
    maps, g5s = _cond_maps_and_g5(cond)
    overrides = {}
    for (req_map, req_g5), units in rules.items():
        if req_map in maps and (req_g5 is None or req_g5 in g5s):
            overrides.update(units)
    return overrides


def _remap_field_nodes(nodes, umap, jacket_units):
    for node in nodes:
        if 'block' in node:
            _remap_field_nodes(node['block'], umap, jacket_units)
            continue
        op = node.get('op')
        args = node.get('args', [])
        if (op == 0x3058 or op in VISUAL_ACTOR_OPS) and len(args) >= 2:
            uid = args[0].get('int')
            inst = args[1].get('int')
            if inst is not None and inst >= 1:
                if uid in umap:
                    new_u = umap[uid]
                    args[0] = {'int': new_u}
                    if op == 0x3058 and (len(args) >= 3 or new_u in CLUB_KITS):
                        args[2:3] = [{'int': UNIT_KITS.get(new_u, WEAR)}]
                elif op == 0x3058 and uid in UNIT_KITS and len(args) >= 3:
                    args[2] = {'int': UNIT_KITS[uid]}
                if op == 0x3058 and len(args) >= 3 and args[0].get('int') in jacket_units:
                    args[2] = {'int': JACKET}
            if op in (0x306E, 0x306F) and len(args) >= 4 and args[3].get('int', 0) >= 1:
                target = args[2].get('int')
                if target in umap:
                    args[2] = {'int': umap[target]}


def _remap_4015(obj, umap):
    if isinstance(obj, dict):
        if obj.get('op') == 0x7003:
            a = obj.get('args', [])
            if len(a) == 2:
                if a[0].get('expr', {}).get('op') == 0x4015 and a[1].get('int') in umap:
                    a[1] = {'int': umap[a[1]['int']]}
                elif a[1].get('expr', {}).get('op') == 0x4015 and a[0].get('int') in umap:
                    a[0] = {'int': umap[a[0]['int']]}
        for v in obj.values():
            _remap_4015(v, umap)
    elif isinstance(obj, list):
        for x in obj:
            _remap_4015(x, umap)


DEPARTURE = 41700
FINALS_LEVEL = 12
FINALS_CHAPTERS = range(31040000, 31110001, 10000)


def finals_recruits():
    joins = []
    for slot, unit in enumerate(UNITS[11:16], 12):
        missing = expr(0x7003, expr(0x4041, unit), 0)
        space = expr(0x7005, expr(0x4040, 0), 100)
        # A zero position recruits to stock without displacing a custom substitute.
        position = expr(0x700B, slot, expr(0x7002, expr(0x40A3, slot)))
        joins.extend([call(0x6008, expr(0x700F, missing, space)), {'block': [
            call(0x403E, unit, FINALS_LEVEL, position), call(0x40D1, unit, 1),
        ]}])

    # Finish only a pending request for a player who has now joined.
    requested = expr(0x700E, *(expr(0x7003, {'var': 'G15'}, u) for u in UNITS[11:16]))
    active = expr(0x7003, expr(0x40CA, 10), expr(0x7009, 33000000, {'var': 'G15'}))
    owned = expr(0x7004, expr(0x4041, {'var': 'G15'}), 0)
    joins.extend([call(0x6008, expr(0x700F, requested, active, owned)), {'block': [
        call(0x7001, {'ptr': 'G14'}, 1), call(0x7001, {'ptr': 'G15'}, 0),
        call(0x7001, {'ptr': 'G16'}, 0), call(0x7001, {'ptr': 'G58'}, 0),
        call(0x4048, expr(0x40CA, 10)),
    ]}])
    return joins


def _restore_finals_recruits(tree, code):
    # Older saves resume with the saved field. Reconcile on the next map entry.
    guard = call(0x6012, expr(0x7003 if code == 31040000 else 0x7008, {'var': 'G5'}, DEPARTURE))
    for i, fn, b in functions(tree):
        if fn == 0x1017 and tree[i+1] == guard:
            tree[b]['block'] = finals_recruits()
            return
    index = max(tree[i]['args'][0]['int'] for i, _, _ in functions(tree)) + 1
    tree.extend([call(0x3001, index, 0x1017), guard, {'block': finals_recruits()}])


def patch_field_script(script, code):
    """Idempotently remap field NPC spawns and op_4015 talk triggers for a chapter script."""
    umap, rules = FIELD_CHAPTER_MAPS.get(code, ({}, {}))
    tree = text.tree_from_insts(ssd.parse(script, False))
    for i, fn, b in functions(tree):
        cond = tree[i + 1] if b == i + 2 else None
        active_map = {**umap, **_field_overrides(cond, rules)} if cond and rules else umap
        if fn == 4119 or (code == 31050000 and fn == 0x203C):
            jacket_units = UNITS if code >= 31020000 else ()
            if code == 31010000 and 11800 in _cond_maps_and_g5(cond)[1]:
                jacket_units = CLUB_KITS.keys()
            _remap_field_nodes(tree[b]['block'], active_map, jacket_units)
        elif fn == 4116:
            if cond is not None:
                _remap_4015(cond, active_map)
            _remap_4015(tree[b], active_map)
    if code >= 31020000:
        def dress_party(node):
            if node['op'] == 0x3058 and node['args'][1:3] == [{'int': 0}, {'int': JAPAN_JACKET}]:
                node['args'][2] = {'int': JACKET}
        _walk_all(tree, dress_party)
    if code in FINALS_CHAPTERS:
        _restore_finals_recruits(tree, code)
    return encode(tree)


def _walk_all(nodes, fn):
    for node in nodes:
        if 'block' in node:
            _walk_all(node['block'], fn)
        else:
            fn(node)


def _remap_party_actor(node, umap, *, kits=(403, 389)):
    op = node.get('op')
    args = node.get('args', [])
    if (op == 0x3058 or op in VISUAL_ACTOR_OPS) and len(args) >= 2 and args[1] == {'int': 0}:
        uid = args[0].get('int')
        if uid in umap:
            args[0] = {'int': umap[uid]}
        if op == 0x3058 and len(args) >= 3 and args[2].get('int') in kits:
            args[2] = {'int': WEAR}
        if op in (0x306E, 0x306F) and len(args) >= 4 and args[3] == {'int': 0}:
            tuid = args[2].get('int')
            if tuid in umap:
                args[2] = {'int': umap[tuid]}


def _patch_trial_party(nodes):
    for node in nodes[:]:
        if 'block' in node:
            _patch_trial_party(node['block'])
            continue
        op, args = node['op'], node['args']
        if op in (0x40CB, 0x40CD, 0x40CE, 0x40D1, 0x408A):
            nodes.remove(node)
        elif op == 0x40D0 and args[0] == {'int': 1}:
            args[0] = {'int': YOROI}
        elif op == 0x6008 and args == [expr(0x700E, expr(0x7003, expr(0x4041, 1), 1),
                                           expr(0x7003, expr(0x4041, 1), 2))]:
            for condition in args[0]['expr']['args']:
                condition['expr']['args'][0] = expr(0x4041, YOROI)


def _stage_roll_call(body):
    # Hibiki escorts the two late arrivals. Kudou speaks from the other side.
    def coach_motion(node):
        if node['op'] == 0x305F and node['args'][0] == {'int': 261}:
            node['args'][0] = {'int': KUDOU}

    _walk_all(body, coach_motion)


def _patch_roster_changes(tree, code):
    if code in (32011000, 32011800, 32011850):
        helpers = (0x2038, 0x2039) if code == 32011800 else (0x2035, 0x2036)
        for _, fn, b in functions(tree):
            body = tree[b]['block']
            if fn in helpers:
                _patch_trial_party(body)
            elif code == 32011850 and fn == 0x1017:
                if call(0x403F, 31) in body:
                    start = body.index(call(0x6008, expr(0x7002, expr(0x700F, {'var': 'G57'}, 8))))
                    end = body.index(call(0x2036), start)
                    assert end == start + 4
                    del body[start:end]
                    body[:] = [n for n in body if n.get('op') != 0x403F]
    elif code in (32061500, 32061730, 32061850):
        for _, fn, b in functions(tree):
            if fn == 0x1017:
                body = tree[b]['block']
                body[:] = [n for n in body if n not in (call(0x40CF, 31, 1), call(0x40CB, 31, 0))]
    elif code in (32041600, 32070100):
        # Great Valley keeps its starters through both stock exchanges.
        exchanges = {
            32041600: [
                call(0x7001, {'ptr': 'G18'}, expr(0x404A, 2338)),
                call(0x4129, 0, 2338), call(0x4129, 1, 3006),
                call(0x40D1, 2338, 0), call(0x40D1, 3006, 0), call(0x403F, 2338), call(0x403F, 3006),
                call(0x203A, 11, 0, 12, 0, 1), call(0x203A, 31, 0, 12, 0, 1),
                call(0x40D1, 11, 1), call(0x40D1, 31, 1),
            ],
            32070100: [
                call(0x4129, 2, 5), call(0x40D1, 5, 0), call(0x403F, 5), call(0x412A, 0),
                call(0x203B, 2338, 0, {'var': 'F6'}, 0, 1), call(0x40D1, 2338, 1),
            ],
        }
        for _, fn, b in functions(tree):
            if fn == 0x1017:
                body = tree[b]['block']
                body[:] = [n for n in body if n not in exchanges[code]]
                if code == 32041600 and call(0x2018, DEPARTURE) in body:
                    _stage_roll_call(body)
                    start = body.index(call(0x4097)) + 1
                    end = body.index(call(0x3005, 1), start)
                    assert start == end or body[start:end] == finals_recruits()
                    body[start:end] = finals_recruits()


def patch_playable_party(script, code):
    """Make Yoroi and Great Valley the playable overworld party from 32010100 onward."""
    tree = text.tree_from_insts(ssd.parse(script, False))

    if code == 32010100:
        for _, fn, b in functions(tree):
            if fn != 0x1017:
                continue

            def fix_10100(node):
                op, args = node.get('op'), node.get('args', [])
                if op == 0x40F3 and args == [{'int': 15}, {'int': 1}]:
                    args[0] = {'int': TEAM}
                elif op in (0x403E, 0x4077, 0x40D1, 0x40CF, 0x40CD, 0x40D0, 0x4021, 0x4022, 0x4073, 0x40F4):
                    if args and args[0] == {'int': 1}:
                        args[0] = {'int': YOROI}
                _remap_party_actor(node, {1: YOROI})

            _walk_all(tree[b]['block'], fix_10100)

    elif code == 32010150:
        for _, fn, b in functions(tree):
            if fn == 0x1023:
                _walk_all(tree[b]['block'], lambda n: _remap_party_actor(n, {}))

    elif code == 32010200:
        pmap = {1: YOROI, 2: NARITA, 11: TRICK, 3: TAJIN}
        for _, fn, b in functions(tree):
            if fn != 0x1023:
                continue

            def fix_10200(node):
                op, args = node.get('op'), node.get('args', [])
                if op in (0x403E, 0x4077, 0x4022, 0x40D1) and args and args[0].get('int') in pmap:
                    args[0] = {'int': pmap[args[0]['int']]}
                _remap_party_actor(node, pmap)

            _walk_all(tree[b]['block'], fix_10200)

    elif code == 32010300:
        for _, fn, b in functions(tree):
            if fn != 0x1013:
                continue

            def fix_10300(node):
                op, args = node.get('op'), node.get('args', [])
                if op == 0x4022 and args and args[0] == {'int': 3001}:
                    args[0] = {'int': NANRIKU}
                elif op == 0x2033 and args == [{'int': 3001}]:
                    args[0] = {'int': NANRIKU}
                _remap_party_actor(node, {3001: NANRIKU})

            _walk_all(tree[b]['block'], fix_10300)

    elif code == 32010400:
        pmap = {1: YOROI, 3001: NANRIKU}
        for _, fn, b in functions(tree):
            if fn != 0x1023:
                continue

            def fix_10400(node):
                op, args = node.get('op'), node.get('args', [])
                if op == 0x4023 and args and args[0] == {'int': 3001}:
                    args[0] = {'int': NANRIKU}
                _remap_party_actor(node, pmap)

            _walk_all(tree[b]['block'], fix_10400)

    elif code == 32011000:
        set_starting_lineup(tree)
        for _, fn, b in functions(tree):
            if fn in (0x2035, 0x2036):

                def fix_11000(node):
                    op, args = node.get('op'), node.get('args', [])
                    if op == 0x40F4 and args and args[0].get('int') in (1, 30):
                        args[0] = {'int': YOROI}
                    elif op == 0x40CF and args and args[0].get('int') in (1, 30):
                        args[0] = {'int': YOROI}
                    elif op == 0x2034 and len(args) == 4:
                        vals = [a.get('int') for a in args]
                        if vals == [1, 3, 11, 2338] or vals == [1, 3, 30, 10]:
                            node['args'] = [{'int': u} for u in (YOROI, TAJIN, TRICK, NARITA)]
                        elif vals == [30, 2, 10, 2381]:
                            node['args'] = [{'int': u} for u in (YOROI, NARITA, TRICK, TAJIN)]

                _walk_all(tree[b]['block'], fix_11000)

    elif code == 32011700:
        pmap = {2338: LEO, 11: TRICK, 3: TAJIN, 10: TRICK, 2: NARITA, 3001: NANRIKU}
        for _, fn, b in functions(tree):
            if fn != 0x1013:
                continue

            def fix_11700(node):
                op, args = node.get('op'), node.get('args', [])
                if op in (0x4022, 0x40CF) and args and args[0].get('int') in pmap:
                    args[0] = {'int': pmap[args[0]['int']]}
                _remap_party_actor(node, pmap)

            _walk_all(tree[b]['block'], fix_11700)

    elif code == 32011800:
        for _, fn, b in functions(tree):
            if fn in (0x2038, 0x2039):

                def fix_11800(node):
                    op, args = node.get('op'), node.get('args', [])
                    if op == 0x40F4 and args:
                        if args[0] == {'int': 1}:
                            args[0] = {'int': YOROI}
                        elif args[0] == {'int': 30}:
                            args[0] = {'int': BIANCA}
                    elif op == 0x40CF and args:
                        if args[0] == {'int': 1}:
                            args[0] = {'int': YOROI}
                        elif args[0] == {'int': 30}:
                            args[0] = {'int': BIANCA}
                    elif op == 0x2037 and len(args) == 4:
                        vals = [a.get('int') for a in args]
                        if vals == [1, 3, 11, 2338]:
                            node['args'] = [{'int': u} for u in (YOROI, TAJIN, TRICK, LEO)]
                        elif vals == [30, 2, 10, 2381]:
                            node['args'] = [{'int': u} for u in (BIANCA, NARITA, SHITOU, KARYU)]
                        elif vals == [1, 3, 30, 10]:
                            node['args'] = [{'int': u} for u in (YOROI, TAJIN, BIANCA, TRICK)]

                _walk_all(tree[b]['block'], fix_11800)

    elif code == 32011850:
        for _, fn, b in functions(tree):
            if fn in (0x2035, 0x2036):

                def fix_11850(node):
                    op, args = node.get('op'), node.get('args', [])
                    if op == 0x40F4 and args:
                        if args[0] == {'int': 1}:
                            args[0] = {'int': YOROI}
                        elif args[0] == {'int': 30}:
                            args[0] = {'int': BIANCA}
                    elif op == 0x40CF and args:
                        if args[0] == {'int': 1}:
                            args[0] = {'int': YOROI}
                        elif args[0] == {'int': 30}:
                            args[0] = {'int': BIANCA}
                    elif op == 0x2034 and len(args) == 4:
                        vals = [a.get('int') for a in args]
                        if vals == [1, 3, 11, 2338]:
                            node['args'] = [{'int': u} for u in (YOROI, TAJIN, TRICK, LEO)]
                        elif vals == [30, 2, 10, 2381]:
                            node['args'] = [{'int': u} for u in (BIANCA, NARITA, SHITOU, KARYU)]
                        elif vals == [1, 3, 30, 10]:
                            node['args'] = [{'int': u} for u in (YOROI, TAJIN, BIANCA, TRICK)]

                _walk_all(tree[b]['block'], fix_11850)

    elif code == 32061850:
        for _, fn, b in functions(tree):
            if fn != 0x1017:
                continue

            def fix_61850(node):
                op, args = node.get('op'), node.get('args', [])
                if op in (0x40CF, 0x40F4) and args and args[0] == {'int': 1}:
                    args[0] = {'int': YOROI}

            _walk_all(tree[b]['block'], fix_61850)

    elif code == 32069000:
        for _, fn, b in functions(tree):
            if fn != 0x1023:
                continue
            _walk_all(tree[b]['block'], lambda n: _remap_party_actor(n, {1: YOROI, 30: BIANCA}, kits=()))

    elif code in LEADER_KIND0_EVENTS:
        leader_expr = expr(0x4045, 0)
        for _, fn, b in functions(tree):
            if 0x2000 <= fn <= 0x2033:
                continue

            def fix_leader_kind0(node):
                op, args = node.get('op'), node.get('args', [])
                if op in VISUAL_ACTOR_OPS and len(args) >= 2 and args[0] == {'int': 1} and args[1] == {'int': 0}:
                    args[0] = leader_expr

            _walk_all(tree[b]['block'], fix_leader_kind0)

    elif code in (32061550, 32061730):
        split_map = {1: YOROI, 30: BIANCA, 31: SANZOU, 3005: SHITOU}
        fallback_map = {2: NARITA, 3004: ROBOTEX}
        for _, fn, b in functions(tree):
            if fn != 0x1017:
                continue

            def fix_615(node):
                op, args = node.get('op'), node.get('args', [])
                if op in (0x4023, 0x40CF) and args and args[0].get('int') in split_map:
                    args[0] = {'int': split_map[args[0]['int']]}
                if code == 32061730 and op == 0x40F4 and args and args[0].get('int') in fallback_map:
                    args[0] = {'int': fallback_map[args[0]['int']]}
                _remap_party_actor(node, split_map, kits=())
                if code == 32061730:
                    def fix_expr(obj):
                        if isinstance(obj, dict):
                            if obj.get('op') == 0x4041 and obj.get('args') and obj['args'][0].get('int') in fallback_map:
                                obj['args'][0] = {'int': fallback_map[obj['args'][0]['int']]}
                            for v in obj.values():
                                fix_expr(v)
                        elif isinstance(obj, list):
                            for x in obj:
                                fix_expr(x)
                    fix_expr(args)

            _walk_all(tree[b]['block'], fix_615)

    _patch_roster_changes(tree, code)
    return encode(tree)


LEADER_KIND0_EVENTS = (
    32030500, 32040800, 32041000, 32050800, 32058100,
    32059100, 32059110, 32059120, 32070600,
)

PARTY_EVENTS = (
    32010100, 32010150, 32010200, 32010300, 32010400,
    32011000, 32011700, 32011800, 32011850, 32041600, 32061500, 32061550, 32070100,
    32061730, 32061850, 32069000, *LEADER_KIND0_EVENTS,
)


def install():
    """Patch field scripts, playable Yoroi party events, and overworld chatter."""
    apply_updates({code: dict(spec, travel=32018300 <= code <= 32018370 or code >= 32020000)
                   for code, spec in FIELD_CHAT_SPECS.items()})

    pair = [story.SCRIPTS / ('eve' + ext) for ext in ('.pkb', '.pkh')]
    records = dict(story.read_archive(*pair))
    changed = False

    for code in sorted(FIELD_CHAPTER_MAPS.keys() | set(FINALS_CHAPTERS) | set(range(31020000, 31120001, 10000))):
        new_s = patch_field_script(records[code], code)
        assert patch_field_script(new_s, code) == new_s, f'field {code} not idempotent'
        if records[code] != new_s:
            records[code] = new_s
            changed = True

    for code in PARTY_EVENTS:
        new_s = patch_playable_party(records[code], code)
        assert patch_playable_party(new_s, code) == new_s, f'party {code} not idempotent'
        if records[code] != new_s:
            records[code] = new_s
            changed = True

    if not changed:
        return
    with tempfile.TemporaryDirectory() as directory:
        temp = [Path(directory) / path.name for path in pair]
        story.pack(sorted(records.items()), *temp, compress=True)
        assert dict(story.read_archive(*temp)) == records
        for path, packed in zip(pair, temp, strict=True):
            path.write_bytes(packed.read_bytes())
