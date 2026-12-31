"""Chapter 4 Zodiacs subplot replacing Neo Japan, culminating in Leo awakening Raiga (477)."""
import json
import struct
import tempfile
from pathlib import Path

from great_valley import GameData, UNITS, WEAR, YOROI, ieutil, table
from great_valley_story import call, encode, expr, functions, ssd, story, text
from gv_script import (
    ACTOR_INSTANCES, BIANCA, CANONICAL_FULL, DREAM, GV_UNITS, HIDE_DEFAULT,
    KARYU, LEO, MEIJI, NANRIKU, NARITA, ROBOTEX, SANZOU, SHITOU, SUMA, TAJIN,
    TRICK, VISUAL_ACTOR_OPS, YOSHIMINE, YUGE, encode_message, find_actor_helpers,
)
from shroud_story import goal_reaction

ZODIAC_STORY_TEAM = 18
ZODIAC_ROUTE_TEAM = 574
ZODIAC_WEAR = 185
ZODIAC_FORMATION = 28
ZODIAC_BONUS = 6
FIRST_STAR_KIT, STARDUST_SHOES, DEATH_ZONE_TWO = 537, 570, 492
RAIGA_CMD = 477
UNIVERSE_BLAST_CMD = 288
STAR_SCROLL_ITEM = 89

SCOPIUS = 3803
CANCER = 3807
AQUA = 3894
PISCES = 3891
CAPRICORN = 3805
LIBRA = 3806
ARIES = 3890
SAGITTARI = 3892
TAURUS = 3804
GEMINI = 3895
VIRGO = 3893

# Eleven Zodiac signs excluding Leo (5th sign): uniform #5 stays deliberately vacant.
ZODIAC_ROSTER = (
    (SCOPIUS, 1, 1, 6, 0),
    (CANCER, 2, 2, 3, 0),
    (AQUA, 3, 3, 4, 0),
    (PISCES, 4, 12, 1, 0),
    (CAPRICORN, 5, 4, 2, 0),
    (LIBRA, 6, 6, 2, 16),
    (ARIES, 7, 7, 3, 16),
    (SAGITTARI, 8, 8, 2, 0),
    (TAURUS, 9, 9, 4, 0),
    (GEMINI, 10, 10, 5, 1),
    (VIRGO, 11, 11, 5, 0),
)
ZODIAC_UNITS = frozenset(unit for unit, *_ in ZODIAC_ROSTER)
FORBIDDEN_ZODIAC_UNITS = GV_UNITS | {LEO, 3948}

GEMINI_E = 32768 + GEMINI
VIRGO_E = 32768 + VIRGO
SCOPIUS_E = 32768 + SCOPIUS
TAURUS_E = 32768 + TAURUS

ZODIAC_BLAST = 905501
ZODIAC_CONCEDE = 905502
LEO_RAIGA = 905503
RAIGA_NET = 905504
ZODIAC_NET = 905505
RAIGA_CELEBRATE = 905506
SCRIPTED_ACTS = (
    ZODIAC_BLAST, ZODIAC_CONCEDE, LEO_RAIGA, RAIGA_NET, ZODIAC_NET, RAIGA_CELEBRATE,
)

ZODIAC_MATCH_MARKER = call(0x3070, {'str': 'ZODIAC_SUBPLOT'})
UNIT_KITS = {**{u: WEAR for u in GV_UNITS}, **{u: ZODIAC_WEAR for u in ZODIAC_UNITS}}


def _is_voice_clip(node):
    if node.get('op') != 0x3017:
        return False
    return any(isinstance(a.get('str'), str) and a['str'].startswith('V') and a['str'].endswith('.SAD')
               for a in node.get('args', []))


def _apply_portrait_kit(node, unit):
    args = node['args']
    args[1] = {'int': unit}
    kit = UNIT_KITS.get(unit)
    if kit is not None:
        args[2] = {'int': 0}
        if len(args) >= 5:
            args[4] = {'int': kit}
        else:
            while len(args) < 4:
                args.append({'int': 1})
            args.append({'int': kit})


def rewrite_zodiac_event(script, messages, *, unit_map=None, lines=None, speakers=None,
                         str_replace=None, hide_units=None):
    """Rewrite actors, kits, portraits, strings, and dialogue idempotently."""
    unit_map = unit_map or {}
    lines = lines or {}
    speakers = speakers or {}
    str_replace = str_replace or {}
    hide_set = frozenset(hide_units or ())
    assert not (set(unit_map) & hide_set), f'Overlap between unit_map and hide_units: {set(unit_map) & hide_set}'
    assert len(set(unit_map.values())) == len(unit_map), f'Non-injective unit_map: {unit_map}'

    tree = text.tree_from_insts(ssd.parse(script, False))
    out_msgs = bytearray()
    state = {'widx': 0, 'last_portrait': None, 'portrait_used': False}

    def copy_raw(key):
        off, sz = map(int, key[1:].split(','))
        raw = messages[off:off + sz]
        hdr = struct.unpack_from('>I', raw, 0)[0]
        assert len(raw) == sz and 4 <= hdr <= sz, (key, hdr, len(raw))
        new_off = len(out_msgs)
        out_msgs.extend(raw)
        return f'@{new_off},{sz}'

    def add_line(line):
        record = encode_message(line)
        new_off = len(out_msgs)
        out_msgs.extend(record)
        return f'@{new_off},{len(record)}'

    actor_ops = VISUAL_ACTOR_OPS | find_actor_helpers(tree)

    def walk(nodes):
        i = 0
        while i < len(nodes):
            node = nodes[i]
            if 'block' in node:
                was_nonempty = bool(node['block'])
                walk(node['block'])
                if was_nonempty and not node['block'] and i > 0:
                    prev_op = nodes[i - 1].get('op')
                    next_op = nodes[i + 1].get('op') if i + 1 < len(nodes) else None
                    if prev_op in (0x6009, 0x6013, 0x6014) or (prev_op == 0x6008 and next_op != 0x600C):
                        del nodes[i - 1:i + 1]
                        i -= 1
                        continue
                i += 1
                continue
            if _is_voice_clip(node):
                del nodes[i]
                continue
            op = node.get('op')
            args = node.get('args', [])

            if str_replace and op in (0x201A, 0x201C):
                for arg in args:
                    val = arg.get('str')
                    if isinstance(val, str) and val in str_replace:
                        arg['str'] = str_replace[val]

            if hide_set and (op == 0x3058 or op in actor_ops) and len(args) >= 2:
                if args[1].get('int') in ACTOR_INSTANCES and args[0].get('int') in hide_set:
                    del nodes[i]
                    continue
                if op in (0x306E, 0x306F) and len(args) >= 4:
                    if args[3].get('int') in ACTOR_INSTANCES and args[2].get('int') in hide_set:
                        del nodes[i]
                        continue

            if op == 0x3058 and len(args) >= 2 and args[1].get('int') in ACTOR_INSTANCES:
                uid = args[0].get('int')
                target = unit_map.get(uid, uid)
                if uid in unit_map:
                    args[0] = {'int': target}
                kit = UNIT_KITS.get(target)
                if kit is not None and len(args) >= 3:
                    args[2] = {'int': kit}
            elif op in actor_ops and len(args) >= 2:
                if args[1].get('int') in ACTOR_INSTANCES:
                    uid = args[0].get('int')
                    if uid in unit_map:
                        args[0] = {'int': unit_map[uid]}
                if op in (0x306E, 0x306F) and len(args) >= 4 and args[3].get('int') in ACTOR_INSTANCES:
                    tuid = args[2].get('int')
                    if tuid in unit_map:
                        args[2] = {'int': unit_map[tuid]}
            elif op == 0x301A and len(args) >= 4:
                uid = args[1].get('int')
                if uid in unit_map or uid in UNIT_KITS:
                    _apply_portrait_kit(node, unit_map.get(uid, uid))
                state['last_portrait'] = node
                state['portrait_used'] = False
            elif op == 0x301C:
                state['last_portrait'] = None
                state['portrait_used'] = False

            if op == 0x301D and args and isinstance(args[0].get('str'), str) and args[0]['str'].startswith('@'):
                widx = state['widx']
                state['widx'] += 1
                if widx in speakers and state['last_portrait'] is not None:
                    assert not state['portrait_used'], f'Window {widx} shares op_301A with previous window'
                    _apply_portrait_kit(state['last_portrait'], speakers[widx])
                state['portrait_used'] = True
                if widx in lines:
                    node['args'] = [{'str': add_line(lines[widx])}]
                else:
                    args[0] = {'str': copy_raw(args[0]['str'])}
            i += 1

    walk(tree)

    if hide_set:
        def check_no_hidden_portraits(nodes):
            for node in nodes:
                if 'block' in node:
                    check_no_hidden_portraits(node['block'])
                    continue
                if node.get('op') == 0x301A and len(node.get('args', [])) >= 2:
                    uid = node['args'][1].get('int')
                    assert uid not in hide_set, f'Hidden unit {uid} still used in op_301A portrait; reassign via speakers'
        check_no_hidden_portraits(tree)

    for _, fn, b in functions(tree):
        if fn == 4115:
            body = tree[b]['block']
            body[:] = [node for node in body if node != call(0x4059, LEO, RAIGA_CMD)]

    return encode(tree), bytes(out_msgs)


def patch_ch4_field(script):
    """Swap Saginuma (3007) for Gemini (3895) on mr07b03 in 31040000."""
    tree = text.tree_from_insts(ssd.parse(script, False))
    for i, fn, b in functions(tree):
        if fn == 4119 and b == i + 2:
            guard = tree[i + 1]['args']
            if expr(0x7003, 40500, {'var': 'G5'}) in guard:
                for node in tree[b]['block']:
                    args = node.get('args', [])
                    if node.get('op') == 0x3058 and args[:2] == [{'int': 3007}, {'int': 1}]:
                        args[0] = {'int': GEMINI}
                        args[2] = {'int': ZODIAC_WEAR}
                    elif node.get('op') == 0x3058 and args[:2] == [{'int': GEMINI}, {'int': 1}]:
                        args[2] = {'int': ZODIAC_WEAR}
                    elif node.get('op') in (0x305A, 0x305C) and args[:2] == [{'int': 3007}, {'int': 1}]:
                        args[0] = {'int': GEMINI}
        elif fn == 4116 and b == i + 2:
            guard = tree[i + 1]['args']
            if expr(0x7003, 40500, {'var': 'G5'}) in guard:
                for arg in guard:
                    ex = arg.get('expr')
                    if ex and ex.get('op') == 0x7003 and ex['args'] == [expr(0x4015), {'int': 3007}]:
                        ex['args'][1] = {'int': GEMINI}
    return encode(tree)


def eve_specs():
    """Return {eve_code: kwargs} for every Chapter 4 Zodiacs subplot event."""
    return {
        # Act 1: The eleven stars of Zodiacs descend on Raimon's pitch and challenge Leo & Great Valley.
        32040100: dict(
            unit_map={
                1: YOROI, 3: TAJIN, 5: YOSHIMINE, 30: BIANCA, 3002: YUGE,
                3004: LEO, 3006: SANZOU,
                3007: GEMINI, 1301: VIRGO, 21: SCOPIUS,
                2149: TAURUS, 49: AQUA, 189: ARIES, 2131: CANCER,
            },
            hide_units=HIDE_DEFAULT,
            speakers={19: SCOPIUS},
            lines={
                0: 'フフ…驚いたね。|まさか、こんな顔ぶれが|日本の代表に挑んでくるとは。',
                1: '本当にグレイトヴァリーの周りは|いつも退屈しないよ。',
                2: 'この勝負、どう見る？|あの星座の連中も|相当に仕上がっているようだが。',
                3: 'ハッ、星だろうが谷だろうが|関係ねえ。このオレが|まとめて焼き払うだけだ！',
                4: '決戦の日は近い…。|待っているよ、グレイトヴァリー！',
                5: 'あの人たち…全員お揃いの|星のユニフォームですね。誰ですか？',
                6: 'レオくんと視線が合ったまま|動かないわ…。まさか、知り合い？',
                7: 'しかも数えてみて。|ベンチに誰もいない…１１人だけよ。',
                8: 'レオ、あいつらはおまえの――|いや、胸の星に見覚えがあるのか？',
                9: 'フッ、ずいぶん泥くさい|ユニフォームに着替えたな、レオ。',
                10: '俺たちは「ゾディアックス」。|１２の星座から成るチーム――|その主将、ジェミニだ。',
                11: 'ジェミニ…それにヴァーゴまで！|なんでおまえらがここにいるんだよ！',
                12: '……お久しぶり、レオ。|あなたが谷へ降りたあの日から|私たちの空はずっと欠けたままなの。',
                13: '背番号５――獅子座の席は|今も空けてある。おまえが戻れば|１２星は完成するはずだった。',
                14: 'でも、あなたは振り返らなかった。|泥だらけの即席チームで|世界を目指すなんて言い出して。',
                15: '私たちはね、あなたの選択が|間違いだったのか確かめに来たの。|……いいえ、連れ戻しに来たのよ。',
                16: '星は軌道を守ってこそ輝く。|好き勝手に跳ねるだけの蹴球に|日本代表を名乗る資格はない。',
                17: '聞け、グレイトヴァリー！|おまえたちのような無星の寄せ集めが|世界の舞台で通用するものか！',
                18: '俺たちは１１の星だけで|おまえたちを完全に呑み込む。|獅子座など欠けたままで十分だ！',
                19: 'あら、ずいぶんおとなしい獅子ね。|谷底に牙でも置いてきたの？|泥がついてて見苦しいわよ。',
                20: '日本代表の座は、俺たち|「ゾディアックス」がいただく！|おまえの５番も、ついでに取り戻すぞ！',
                21: '久遠監督。|代表の座を懸けた私たちの挑戦、|受けていただけますか？',
                22: '……。|いいだろう。',
                23: 'か、監督！？　本気ですの！？',
                24: '感謝します。|試合は明日、このグラウンドで。|……また明日ね、レオ。',
                25: 'くそっ…あいつら、５番を空けたまま|ずっと待ってたってのかよ…！',
                26: 'おいレオ、顔上げろ。|おまえの居場所は星図の中じゃねえ、|ここグレイトヴァリーだろ！',
                27: 'ゾディアックスが１１の星なら、|俺たちは泥ごと空へ噛みつくだけだ。|特訓してあいつらを黙らせるぞ。',
                28: 'そうよ、あんな気取った星気取りに|安っぽいとか言われて黙ってられる？|一流の蹴球を叩き込んでやるわ！',
                29: 'それにしても久遠監督、|ずいぶんあっさり試合を|受けましたよね…。',
                30: 'もしかして本当に負けたら|代表を入れ替える気なんじゃ…。|あ、ゆげくん？',
                31: '……。',
                32: 'ゆげ？　どこへ行くんだ。|特訓しないのか？',
                33: 'おい、ゆげ！',
                34: 'よろいさん！　何してるんですか！|さっさと特訓を始めましょうよ！',
                35: 'ああ、今行く。',
                36: 'ゆげは少しのあいだ|ひとりで特訓するようだ。',
            },
        ),

        # Act 2: Pre-match training — Leo wrestles with his past; Shitou & Bianca sharpen his resolve.
        32040200: dict(
            unit_map={
                1: YOROI, 3: TAJIN, 5: YOSHIMINE, 10: TRICK, 30: BIANCA,
                2381: KARYU, 2404: DREAM, 3001: NANRIKU, 3004: ROBOTEX,
                3005: SHITOU, 3006: LEO,
            },
            hide_units=HIDE_DEFAULT,
            lines={
                0: 'よろいくん、そろそろ特訓を始める？',
                1: 'ゾディアックスとの試合、|絶対に負けられないよね！|頑張って、よろいくん！',
                2: '準備ができたら声をかけてね。',
                3: 'よし、次だ。打ってこい！',
                4: 'よろいの守備、どんどん硬く|なってるぞ！　これなら牡牛座でも|弾き返せそうだ！',
                5: 'いやいや、トリックさんの|３点狙いのほうが頼もしいですよ！|俺もスポットライト負けてられません！',
                6: 'なっ、ゴールを守る気合いじゃ|ぼくだって負けてないぞ！|よろいと一緒なら鉄壁だ！',
                7: 'フッ、ゴールは点を入れた者が|主役なんですってば、かりゅうさん！',
                8: '守りが一番だっ！',
                9: 'いーや、華麗なシュートですっ！',
                10: 'いい踏み込みだ、レオ。|いつもよりキレてるじゃねえか！',
                11: '……へへ、まあな。',
                12: '無理もないさ。次の相手は|かつておまえが抜けた星座チーム|「ゾディアックス」だからな。',
                13: 'きれいな軌道の上から飛び降りた|落ちこぼれが、元仲間に|どう見られるか気になるんだろう？',
                14: 'しとう、言いすぎよ！',
                15: 'いいんだビアンカ。本当のことだし。|ジェミニもスコピウスも、|お世辞抜きでとんでもなく強い。',
                16: 'でもな、オレは戻らねえよ。|谷底から這い上がった泥まみれの足で|あいつの星図を踏み砕いてやる！',
                17: 'ああ、その意気だレオ！|後ろは俺たちに任せろ！',
                18: 'あれ、この番号…。|響木監督から電話だわ。',
                19: '監督、どうしたんですか？',
                20: '………。',
                21: '…え？　はい、わかりました。|伝えておきます。それじゃあ。',
                22: 'よろいくん。響木監督がね、|商店街の空き地へ行ってくれって。',
                23: '急用ができたから代わりに頼むって。|何の用かはわからないけど…。',
                24: '商店街の空き地に？|………！',
                25: 'なんだ、知らないのか？|ゆげのやつなら最近よく|商店街の空き地で見かけるぜ。',
                26: '……ゆげか。|よし、商店街の空き地へ行ってみるぞ。',
            },
        ),

        # Act 3: Yuge's breakthrough & morning face-off before the Zodiacs showdown.
        32040400: dict(
            unit_map={
                1: YOROI, 10: TRICK, 30: BIANCA, 3002: YUGE,
                3004: LEO, 3006: SANZOU,
                3007: GEMINI, 21: SCOPIUS, 29: AQUA, 49: ARIES,
                131: SAGITTARI, 2131: CANCER, 2149: TAURUS,
            },
            hide_units=HIDE_DEFAULT,
            speakers={38: LEO},
            str_replace={'決戦だ！！砂木沼に声をかけよう！': '決戦だ！！ジェミニに声をかけよう！'},
            lines={
                0: '行きますよ…。|ふっ！',
                1: '逃がすかよっ！！',
                2: '…なんで叫ぶんですか、よろいさん。',
                3: '声出しとかねえと体が遅れるんだよ。|ほら追いついた。もう一本だ。',
                4: '……もらったっ！！',
                5: 'まただ…あんなに外れたのに|体ごと食らいついてきた…。',
                6: 'よし、音が合ってきたぞゆげ。',
                7: '俺に向かって真っすぐ蹴ってみろ。|止めるまで一歩も動かねえ！',
                8: 'えっ…まだ調律が合っていません。|変な方向へ飛びますよ。',
                9: 'できる。|おまえ、ひとりでずっとここで|音を探してたんだろ。',
                10: 'だったら自分の足音を信じろ！|俺が全部受け止めてやる！',
                11: '…っ！',
                12: '……やってみせます。',
                13: 'はあああっ！！',
                14: '…っ！　なんだ！？|ゆげの蹴りから鋭い風が…！',
                15: 'ぐっ…重てえ！',
                16: '……ど真ん中だ。|いい音だったぞ、ゆげ。',
                17: '…あ、合った。',
                18: 'よし、その感覚が冷めないうちに|もう一本行くぞ！',
                19: 'フッ、あいつら…いい顔になったな。',
                20: '……ふう、さすがに足にきたな。|腹も減った。',
                21: '…はい。',
                22: '暗くなる前に合宿所へ戻るぞ。',
                23: '俺…もう少しだけ|ここにいてもいいですか。',
                24: '…キャプテン。この特訓のこと、|みんなにはまだ内緒にしておいて|ください。',
                25: '…おう、わかった。|明日、ピッチで聞かせてくれよ。|おまえの音色をな！',
                26: 'これが…誰かと合わせる|合奏の気持ちよさか…。',
                27: 'よろい護人…か。',
                28: 'ククク…いい気なもんだな、|ゆげセンパイよぉ…。',
                29: 'ゆげ を再びチームに|戻すことができます。|チームに戻しますか？',
                32: '次の日…。',
                33: 'ついに、ゾディアックスとの試合が|始まりますね…。',
                34: 'レオくんの昔のチーム…|しかも負けたら代表の座を奪われる。|絶対に勝たないと！',
                35: '来たか、獅子座の脱走者。|それに泥まみれのグレイトヴァリー。',
                36: '教えてやろう。星は群れずとも|軌道ひとつで空を支配する。|馴れ合いの蹴球など一瞬で砕ける。',
                37: '泥まみれ上等だ、ジェミニ！|俺たちは綺麗に並んだ飾りじゃねえ。|泥から這い上がる強さを見せてやる！',
                38: '星図どおりに走るだけじゃ|見えねえ景色があるんだよ！|今日はピッチでそれを証明してやる！',
                39: '……いい風だ。',
                40: 'フッ…いい目になったな、レオ。|だが１１の星を前にして|その威勢がいつまで持つかな。',
                41: 'さあ、勝負を始めよう！|準備ができたら俺に声をかけろ！',
            },
        ),

        # Act 4: Showdown trigger, Match 8 launch, Leo's Raiga grant, and Zodiacs' dignified farewell.
        32040500: dict(
            unit_map={
                **CANONICAL_FULL,
                1301: VIRGO, 21: SCOPIUS, 2149: TAURUS,
                29: AQUA, 131: SAGITTARI, 2131: CANCER,
            },
            hide_units=HIDE_DEFAULT,
            speakers={15: LEO, 16: SCOPIUS, 18: LEO, 21: LEO},
            str_replace={'日本代表の座をとりもどせ！再挑戦だ！！': 'ゾディアックスに雪辱しろ！再挑戦だ！！'},
            lines={
                3: 'さあ、戦いの準備はできたか？',
                4: '背番号５の空席を埋めるか、|それとも谷底の獅子が星を喰うか――|勝負だ、グレイトヴァリー！',
                5: '気が済むまで整えてから来い。',
                6: 'フッ、もう一度われら|ゾディアックスに挑むというのか？',
                7: '何度やっても同じこと！|１１の星の軌道を破れるものか！',
                8: 'どうだ！？　これが軌道を守り抜いた|ゾディアックスの力だ！',
                9: '……私たちの負けね。|見事だったわ、グレイトヴァリー。|そして――レオ。',
                10: '…レオ。それに鎧 護人。|おまえたちに、これを託す。',
                11: 'ジェミニはよろいに|ゾディアックスの星図を差し出した！',
                12: '「ゾディアックスの星図」を|手に入れた！',
                13: 'それは俺たちが特訓の中で編んだ|未完成の連携技の星図だ。|おまえの「らいが」には及ばんがな。',
                14: 'あの金色の雷…星図のどこにも|載っていない軌道だった。|これを使い、世界の空を裂いてみせろ。',
                15: 'ジェミニ…！　ありがとうな！|オレ、あの技――ずっと大事にするぜ！',
                16: '…ふん。泥まみれの獅子にしては|ずいぶん痛い牙だったじゃない。|グローブがまだ痺れてるわ。',
                17: 'だが勘違いするなよ、レオ。|背番号５はもう空けたままにしておく。|次はおまえを「敵」として超える！',
                18: 'おうっ！　望むところだジェミニ！|次もグレイトヴァリーの獅子として|何度だって受けて立つぜ！',
                19: '……ふふ、よかった。|谷底から見上げた空のほうが|ずっと星がきれいに見えるのね。',
                20: 'でも世界は広いわ、レオ。|アジア決勝の相手は特に――|私たちの比じゃないほど苛烈よ。',
                21: 'ヴァーゴ…？',
                22: 'ううん、今のあなたならきっと大丈夫。|雷牙を胸に、胸を張って行ってきて。',
                23: '…さらばだ、グレイトヴァリー！|世界の頂でまた会おう！',
                24: '……。',
                25: 'ジェミニたちから託された星図、|２人で協力して放つシュート技の|設計図が２つ記されているわ。',
                26: '２人の連携シュートですか！？|スポットライト２倍ですね！|俺にもやらせてくださいよ！',
                27: '落ち着きなさい、なんりく。|まずはレオの「らいが」を軸に|すまと組ませるのが筋よ。',
                28: 'レオの突破力と雷牙の勢いに、|すまの剛脚が噛み合えば|アジア決勝でも大きな武器になるわ。',
                29: 'よっしゃ任せとけビアンカ！|レオ、南極ばりの嵐を|二人で巻き起こしてやろうぜ！',
                30: 'おう！　オレの「らいが」で|ゴールごとブチ抜いてやるよ！',
                31: 'おっ、連携技かあ！|おいタジン、俺たちでも|ドデカい一発をぶち上げてみるか！',
                32: 'ええっ！？　俺とドリームで！？|でも…うまそうな組み合わせだな！',
                33: 'ふふ、いいセンスね。|残りの星図はあんたたちに|任せてみるのも悪くないわ。',
                34: 'そうだよろい！|チーム強化に役立つとっておきの|情報を手に入れたんだって！',
                35: 'なんと「エクストラ対戦ルート」は|火来校長のボード以外にも|まだまだ種類があるらしいよ！',
                36: '北東京の商店街グラウンドや|南東京のサッカー協会へ行くと|見つかるかもしれないね。',
                37: 'なるほど…腕試しにはちょうどいいわ。|機会があれば覗いてみましょう。',
                38: 'よし、アジア決勝に向けて特訓だ。|レオの「らいが」も連携技も|全部実戦レベルまで仕上げるぞ！',
                39: 'おおーっ！！',
                40: 'フハハッ！　見たか１１の星の力を！|泥の蹴球で空には届かんぞ！',
                41: 'くそっ…！　このまま引き下がるかよ！|体制を整えてもう一回ぶつかるぞ！',
            },
        ),

        # Act 5: Post-Zodiacs training & Coach Kudou's warning leading into Fire Dragon.
        32040600: dict(
            unit_map=CANONICAL_FULL,
            hide_units=HIDE_DEFAULT,
            speakers={18: BIANCA, 19: BIANCA},
            lines={
                0: 'よろいくん、準備はできた？',
                1: 'アジア決勝に向けた特訓を始めよう！|みんな頑張ってね。',
                2: '準備ができたら声をかけてね！',
                3: 'うおおおおおっ！！',
                4: 'くそっ、またタイミングがずれた！|「らいが」の勢いに合わせるのって|難しいな…！',
                5: 'なーに、始まったばっかりだレオ！|ガンガン行くぜ、もう一本だ！',
                6: 'うぉりゃあああっ！',
                7: 'うわっ、ドリームその回転は|目が回るってばーっ！！',
                8: 'タジン！　ボサッとしてんな！|気合いで蹴り返してみろ！',
                9: 'そんなこと言ったって…|目が回るよぉ…！',
                10: 'もう一丁だ！　うぉりゃあっ！',
                11: 'あれ？　トリックさんは今日は|どこかへ行かれたんですか？',
                12: 'トリックなら家の用事があるって|一足先に帰ったぞ。',
                13: 'なんだそうなんですか。|せっかく新しい連携を思いついて|相談したかったのに。',
                14: 'ほう、何を思いついたんだ？',
                15: 'ふふ、それはまだ秘密です！|さあよろいさん、お願いします！',
                16: '次のアジア決勝に勝てば世界だもの、|みんな気合いが入ってるわね。',
                17: 'そういえば次の対戦相手は|「韓国」に決まったんですよね？',
                18: 'ええ、韓国代表|「ファイアードラゴン」よ。',
                19: '優勝候補と名高い強豪で、|二回戦ではサウジアラビアを|４対０で破ったそうよ。',
                20: 'サウジアラビアにそんな大差で…。|韓国はどれだけ強いんでしょう。',
                21: '…大丈夫よ。|グレイトヴァリーのみんななら。',
                22: '……。',
                23: '悪くねえ仕上がりだな。|レオも「らいが」をつかんだし、|これならアジア決勝も――',
                24: '勝てるというのか？',
                25: '勝てるのか、よろい？',
                26: 'はい。勝つつもりでやってます。',
                27: 'よろい、おまえは|ゾディアックスとの試合で|何も感じなかったようだな。',
                28: 'レオ個人の閃きに頼ったままでは、|おまえたちは世界へ行けない。|決してな。',
                29: 'せいぜい最後の試合を|楽しむことだ。',
                30: '監督…！？',
                31: '全員集合！|今日の練習はここまでだ！',
                32: 'ふーっ、やっと晩メシだ。|腹ペコで倒れそうだよ…。',
                33: 'おう食え食え、タジン！|食わねえと明日からの特訓が|もたねえぞ！',
                34: '…急に食欲なくなってきたよ。',
                35: '世界へ行けない…。|俺の守りじゃまだ足りないのか？|監督が言いたかったのは…。',
                36: 'レオが「らいが」をつかんだみたいに|俺にも今の壁を超える新しい守備が|必要だってことなのか…。',
                37: '……頭で考えてても答えは出ねえな。',
                38: '鉄塔へ行くか。|体を動かしながら、今の壁の穴を|洗い出すしかねえ。',
                39: 'お父さん。|よろいくんに言ったことは|どういう意味なんですか？',
                40: '言葉のとおりだ。|今のままでは決して|世界へ行くことはできない。',
                41: '世界へ行くには…どうしたら|いいんですか？',
                42: '…よろいくんが悩んでいるのに|私には何もできない。|私だってマネージャーなのに…。',
                43: '……。|おまえが考える問題ではない。',
                44: '…よろいくん。',
                45: '稲妻町エリアの鉄塔に|行けるようになりました！',
                46: 'トリックが少しのあいだ|チームから離れることになった。',
            },
        ),
    }


def build_scripted_acts(act_folder):
    """Build the 6 scripted .act sources for Match 8 without touching disk."""
    scripts = {}

    # 905501: Gemini + Virgo Universe Blast (cmd 288, act 100780).
    blast = (act_folder / 'act00100780.act').read_text()
    for local, value in ((1, GEMINI_E), (4, UNIVERSE_BLAST_CMD), (2, VIRGO_E)):
        prefix = f'    set &L{local}, '
        line, = [row for row in blast.splitlines() if row.startswith(prefix)]
        blast = blast.replace(line, prefix + str(value))
    scripts[ZODIAC_BLAST] = blast

    # 905502: Great Valley concedes 1H Universe Blast.
    scripts[ZODIAC_CONCEDE] = goal_reaction(
        (act_folder / 'act00110010.act').read_text(),
        (expr(0x401B, 1), GEMINI_E, VIRGO_E, TAURUS_E),
    )

    # 905503: Leo awakens Raiga (cmd 477, act 109890).
    raiga = (act_folder / 'act00109890.act').read_text()
    for local, value in ((1, LEO), (4, RAIGA_CMD)):
        prefix = f'    set &L{local}, '
        line, = [row for row in raiga.splitlines() if row.startswith(prefix)]
        raiga = raiga.replace(line, prefix + str(value))
    scripts[LEO_RAIGA] = raiga

    # 905504 / 905505: Explicit net goals (side 2 for Raiga, side 1 for Universe Blast).
    net_src = (act_folder / 'act00905101.act').read_text()
    old_branch = (
        '    if eq(op_4025(), 1) {\n'
        '        op_3056 2, 3\n'
        '    }\n'
        '    else 1 {\n'
        '        op_3056 1, 3\n'
        '    }\n'
    )
    assert old_branch in net_src
    scripts[RAIGA_NET] = net_src.replace(old_branch, '    op_3056 2, 3\n')
    scripts[ZODIAC_NET] = net_src.replace(old_branch, '    op_3056 1, 3\n')

    # 905506: Leo celebrates Raiga with his two nearest active teammates (safe under any lineup).
    scripts[RAIGA_CELEBRATE] = goal_reaction(
        (act_folder / 'act00110000.act').read_text(),
        (LEO, expr(0x400E, {'var': 'L1'}, 0, 1), expr(0x400E, {'var': 'L1'}, 1, 1)),
    )
    return scripts


def _mch_dialogue():
    out = bytearray()

    def add_raw(raw):
        off = len(out)
        out.extend(raw)
        return f'@{off},{len(raw)}'

    def add_line(line):
        return add_raw(encode_message(line))

    def say(*entries):
        nodes = []
        for unit, line in entries:
            side = 1 if unit in GV_UNITS else 2
            kit = UNIT_KITS[unit]
            nodes.extend([
                call(0x301A, 1, unit, 0, side, kit),
                call(0x301D, {'str': add_line(line)}),
                call(0x301E),
            ])
        return nodes

    return out, add_raw, add_line, say


def rewrite_match_8(script, messages):
    """Rewrite mch 34010008 for Great Valley vs Zodiacs with Leo's 2H Raiga awakening."""
    tree = text.tree_from_insts(ssd.parse(script, False))
    out, add_raw, add_line, say = _mch_dialogue()

    # Strip any prior Zodiacs-injected functions (58+) so patching is 100% idempotent.
    for i, _, b in reversed(list(functions(tree))):
        if ZODIAC_MATCH_MARKER in tree[b]['block']:
            del tree[i:b + 1]

    # Preserve recruitment strings in fn 7 (windows 0..2), updating only the team name in window 0.
    fn_by_id = {tree[i]['args'][0]['int']: (i, fn, b) for i, fn, b in functions(tree)}

    def rewrite_fn7(nodes):
        for node in nodes:
            if 'block' in node:
                rewrite_fn7(node['block'])
            elif node.get('op') == 0x301D and node['args'] and str(node['args'][0].get('str', '')).startswith('@'):
                key = node['args'][0]['str']
                off, sz = map(int, key[1:].split(','))
                raw = messages[off:off + sz]
                if len(out) == 0:
                    node['args'][0] = {'str': add_line('グレイトヴァリーと共に|世界一になることを|夢見ているようです！')}
                else:
                    node['args'][0] = {'str': add_raw(raw)}

    rewrite_fn7(tree[fn_by_id[7][2]]['block'])

    # fn 51 (8231): Defeat dialogue.
    tree[fn_by_id[51][2]]['block'] = [
        call(0x2013),
        call(0x6008, expr(0x7002, expr(0x406C))),
        {'block': say(
            (GEMINI, 'フハハッ！　見たか１１の星の力を！|泥の蹴球で空には届かんぞ！'),
            (YOROI, 'くそっ…このまま終われるか。|体制を整えて、もう一度ぶつかるぞ！'),
        )},
        call(0x600C, 1),
        {'block': [call(0x201D)]},
    ]

    # fn 52 (4099): Kickoff confrontation — 11 stars vs the missing 5th sign.
    tree[fn_by_id[52][2]]['block'] = [
        call(0x2008, 1, {'str': 'mpd_m01'}, 0),
        call(0x3002, -1, 16384),
        call(0x2009, 1, 0),
        call(0x307B),
        call(0x3004, 1),
        *say(
            (YOROI, '１１人全員が星座の名を持つ…|本当に背番号５だけ空席にしてやがる！'),
            (GEMINI, '獅子座の席は空いたままだ。|谷底の泥で牙が錆びていないか――|この１１星で確かめてやろう！'),
            (LEO, '錆びちゃいねえよ、ジェミニ！|オレの居場所はグレイトヴァリーだ！'),
        ),
        call(0x3005, 1),
        call(0x3002, 10),
        *text.parse_text('set &F3, or(F3, 336)\nset &F1, 10\nop_4067 4'),
    ]

    # fn 53 (4134, F1 == 10): 1H min 4 — Gemini & Virgo unleash Universe Blast; Scopius taunts Leo.
    tree[fn_by_id[53][2]]['block'] = (
        text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {GEMINI_E}
op_40fd 1, op_4103({GEMINI_E}), op_4104({GEMINI_E})
fade_in 1
""")
        + say(
            (LEO, 'くっ、パスコースが全部ふさがれて…！|１１人が時計みたいに噛み合ってる！'),
            (GEMINI, '軌道どおりだ、レオ。|見せてやろう、スピカ――|ユニバースブラスト！！'),
            (VIRGO, 'ごめんね、レオ。星は落ちないのよ！'),
        )
        + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {ZODIAC_BLAST}, 4097
set &G22, op_401b(1)
call_external 3, 905103, 4097
call_external 3, {ZODIAC_NET}, 4097
op_40e4 2
op_404e 2, add(op_4006(2), 1)
op_40c8 {GEMINI_E}
stop_bgm 0, 0, 500
call_external 3, {ZODIAC_CONCEDE}, 4097
stop_stream 0, 0, 500
resume_bgm 0, 0, 500 &
op_40fa 50, 100, 0, 2
op_3006 0
op_40e7 0
fade_in 1
""")
        + say(
            (KARYU, 'くそっ…！　星屑みたいな軌道で|視界が真っ白になっちまった…！'),
            (SCOPIUS, 'あら、ずいぶん大人しい獅子ね。|地面を這うだけの技じゃ、|星には届かないわよ？'),
            (LEO, 'っ…！「らいおん」だけじゃ、|あの１１人の網は破れねえのか…！'),
            (YOROI, '焦るなレオ！　前半は食らいつけ！|後半で必ずひっくり返すぞ！'),
        )
        + text.parse_text("""
fade_in 0
op_40c3 1, 1
op_40e5 0
op_40fd 0
set &F1, 15
""")
    )

    # fn 58 (4101): Halftime — Great Valley rallies Leo and arms the 2H Raiga beat.
    halftime_body = (
        [ZODIAC_MATCH_MARKER]
        + say(
            (LEO, '……ジェミニの言うとおり、|オレの牙は谷底で鈍っちまったのかよ？'),
            (BIANCA, 'バカね。綺麗に並んだ星図なんて|安っぽい飾りよ。あんたは地面を蹴って|這い上がった獅子でしょ？'),
            (TRICK, 'そうだぜレオ！　空が遠いなら|跳び上がって噛みつけよ！|道は俺がこじ開けてやる！'),
            (YOROI, '後ろは俺とかりゅうが止めきる。|前だけ見て走れ、レオ！|その牙で空ごとブチ抜けっ！！'),
            (LEO, '……ああ！　星図になんて収まるか！|谷底の牙、空まで届かせてやるぜ！！'),
        )
        + text.parse_text('set &F1, 20\nop_4067 5')
    )

    # fn 59 (4134, F1 == 20, Leo on pitch): 2H min 5 — Leo awakens Raiga (477) and scores!
    raiga_body = (
        [ZODIAC_MATCH_MARKER]
        + text.parse_text(f"""
op_40e7 1
fade_out 1
op_4060 {LEO}
op_40fd 1, op_4103({LEO}), op_4104({LEO})
fade_in 1
""")
        + say(
            (GEMINI, '予測どおりだ、レオ。|地を駆ける「らいおん」の軌道は|すべて封じたぞ。'),
            (SCOPIUS, 'はいチェックメイト。|星に届かない獅子なんて、|ただの飼い猫ね。'),
            (LEO, '……誰が飼い猫だっ！！|地上がダメなら――空へ跳ぶまでだ！'),
            (LEO, '見上げろゾディアックス！|谷底から這い上がった獅子の牙――！'),
            (LEO, 'うおおおおっ！！　「らいが」！！'),
        )
        + text.parse_text(f"""
fade_out 1
op_40e7 0
op_3006 1
call_external 3, {LEO_RAIGA}, 4097
set &G22, op_401b(2)
call_external 3, 905103, 4097
call_external 3, {RAIGA_NET}, 4097
op_40e4 1
op_404e 1, add(op_4006(1), 1)
op_40c8 {LEO}
stop_bgm 0, 0, 500
call_external 3, {RAIGA_CELEBRATE}, 4097
stop_stream 0, 0, 500
resume_bgm 0, 0, 500 &
op_40fa 50, 0, 0, 2
op_3006 0
op_40e7 0
fade_in 1
""")
        + say(
            (SCOPIUS, 'っ…！　グローブごと痺れて…|これが、谷底の獅子の牙…！？'),
            (VIRGO, 'きれい…星図のどこにも|描かれていなかった、金色の雷…！'),
            (GEMINI, '……面白い。計算外の閃光だ、レオ！|ならば俺たちも全力で応えるぞ！'),
            (YOROI, '見事だ、レオ！|その雷牙で流れは完全にこっちだぞ！'),
            (LEO, 'これが新しい牙――「らいが」だ！|行くぞみんな、このまま勝つぜっ！！'),
        )
        + text.parse_text("""
fade_in 0
op_40c3 2, 1
op_40e5 0
op_40fd 0
set &F1, 30
""")
    )

    next_id = max(tree[i]['args'][0]['int'] for i, _, _ in functions(tree)) + 1
    tree.extend([
        call(0x3001, next_id, 4101),
        call(0x6012, expr(0x7003, {'var': 'F1'}, 15)),
        {'block': halftime_body},
        call(0x3001, next_id + 1, 4134),
        call(0x6012, expr(0x7003, {'var': 'F1'}, 20), expr(0x7003, expr(0x4041, LEO), 1)),
        {'block': raiga_body},
    ])
    return encode(tree), bytes(out)


def patch_teams(teams):
    """Replace Team 18 with Zodiacs (11 signs, zero Leo/GV) and remove Leo from Team 574."""
    by_code = {t['code']: t for t in teams}
    team18 = by_code[ZODIAC_STORY_TEAM]
    original = by_code[ZODIAC_ROUTE_TEAM]
    team18.update(
        name=original['name'],
        teamNameNoNext=ZODIAC_ROUTE_TEAM,
        fmtNormal=original['fmtNormal'],
        wearNo=original['wearNo'],
        wearNoNext=original['wearNoNext'],
        defaultShoes=original['defaultShoes'],
        defaultShoesGK=original['defaultShoesGK'],
        defaultGlove=original['defaultGlove'],
        tactics=[dict(tactic) for tactic in original['tactics']],
        captainUnitNo=GEMINI,
        shootRateCorrect=38,
        passRateCorrect=25,
        skillRateCorrect=36,
        moveRateCorrect=28,
    )
    for idx, member in enumerate(team18['members']):
        if idx < len(ZODIAC_ROSTER):
            unit, slot, num, lv_off, ai_mode = ZODIAC_ROSTER[idx]
            member.update(unitNo=unit, rosterSlot=slot, uniformNo=num,
                          levelOffset=lv_off, aiCmdMode=ai_mode)
        else:
            member.update(unitNo=0, rosterSlot=0, uniformNo=0, levelOffset=0, aiCmdMode=0)

    # Keep Team 574 (competition-route Zodiacs) free of Leo / Great Valley units as well.
    team574 = by_code.get(ZODIAC_ROUTE_TEAM)
    if team574 is not None:
        kept = [m for m in team574['members'] if m['unitNo'] and m['unitNo'] not in FORBIDDEN_ZODIAC_UNITS]
        for idx, member in enumerate(team574['members']):
            if idx < len(kept):
                src = kept[idx]
                member.update(
                    unitNo=src['unitNo'],
                    rosterSlot=idx + 1,
                    uniformNo=src['uniformNo'],
                    levelOffset=src['levelOffset'],
                    aiCmdMode=src['aiCmdMode'],
                )
            else:
                member.update(unitNo=0, rosterSlot=0, uniformNo=0, levelOffset=0, aiCmdMode=0)
    return teams


def match_rewards(game):
    bonuses = game.doc('clbonus.json')['entries']
    bonus = bonuses[ZODIAC_BONUS]
    drops = [FIRST_STAR_KIT, STARDUST_SHOES, DEATH_ZONE_TWO]
    assert bonus['dropItems'] in ([961, 981, 494], drops)
    bonus['dropItems'] = drops
    game.save_simple('clbonus.json', bonuses)


def patch_star_scroll_item(game):
    """Rename key item 89 from Saginuma's manual to the Zodiacs' star chart."""
    doc = game.doc('item.json')
    schema = table.parse_schema(doc['schema'])
    descriptions = game.doc('item.str.json')
    raw = bytearray()
    table.encode_record(schema, doc['entries'][STAR_SCROLL_ITEM], raw)
    record = bytearray(ieutil.decrypt_dat(raw, 44))
    name = 'ゾディアックスの星図'
    record[:29] = name.encode('cp932').ljust(29, b'\0')
    doc['entries'][STAR_SCROLL_ITEM] = table.decode_record(schema, ieutil.encrypt_dat(bytes(record), 44), 0)
    desc = 'ゾディアックス[戦/せん]のあとに\u3000ジェミニから\nもらった　[合体/がったい][技/わざ]の[星図/せいず]。'
    descriptions['entries'][STAR_SCROLL_ITEM]['text'] = desc
    game.write('item.json', doc)
    game.write('item.str.json', descriptions)


def install():
    """Install the Chapter 4 Zodiacs subplot across team.json, item.json, act/, eve, and mch."""
    game = GameData()
    game.save_teams(patch_teams(game.load_teams()))
    match_rewards(game)
    patch_star_scroll_item(game)

    act_folder = story.SCRIPTS / 'act'
    manifest_path = act_folder / 'pack.json'
    manifest_text = manifest_path.read_text()
    existing_codes = {entry['code'] for entry in json.loads(manifest_text)['entries']}
    added = []
    for code, source in build_scripted_acts(act_folder).items():
        name = f'act{code:08}.act'
        target = act_folder / name
        if not target.exists() or target.read_text() != source:
            target.write_text(source)
        if code not in existing_codes:
            added.append(f'        {{"code": {code}, "file": "{name}"}}')
            existing_codes.add(code)
    if added:
        manifest_path.write_text(manifest_text.replace('\n    ]', ',\n' + ',\n'.join(added) + '\n    ]'))

    paths = {name: [story.SCRIPTS / (name + ext) for ext in ('.pkb', '.pkh')]
             for name in ('eve', 'evet', 'mch', 'mcht')}
    records = {name: dict(story.read_archive(*pair)) for name, pair in paths.items()}
    changed = set()

    new_field = patch_ch4_field(records['eve'][31040000])
    assert patch_ch4_field(new_field) == new_field, '31040000 patch is not idempotent'
    if records['eve'][31040000] != new_field:
        records['eve'][31040000] = new_field
        changed.add('eve')

    for code, kwargs in eve_specs().items():
        new_s, new_m = rewrite_zodiac_event(records['eve'][code], records['evet'][code], **kwargs)
        assert rewrite_zodiac_event(new_s, new_m, **kwargs) == (new_s, new_m), f'eve {code} not idempotent'
        if records['eve'][code] != new_s:
            records['eve'][code] = new_s
            changed.add('eve')
        if records['evet'][code] != new_m:
            records['evet'][code] = new_m
            changed.add('evet')

    new_ms, new_mm = rewrite_match_8(records['mch'][34010008], records['mcht'][34010008])
    assert rewrite_match_8(new_ms, new_mm) == (new_ms, new_mm), 'mch 34010008 not idempotent'
    if records['mch'][34010008] != new_ms:
        records['mch'][34010008] = new_ms
        changed.add('mch')
    if records['mcht'][34010008] != new_mm:
        records['mcht'][34010008] = new_mm
        changed.add('mcht')

    if not changed:
        return
    with tempfile.TemporaryDirectory() as directory:
        for name in sorted(changed):
            pair = paths[name]
            temp = [Path(directory) / path.name for path in pair]
            story.pack(sorted(records[name].items()), *temp, compress=name in ('eve', 'mch'))
            assert dict(story.read_archive(*temp)) == records[name]
            for path, packed in zip(pair, temp, strict=True):
                path.write_bytes(packed.read_bytes())


if __name__ == '__main__':
    install()
