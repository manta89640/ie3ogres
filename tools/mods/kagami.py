"""Build Kagereo's mirror-world squad and late Extreme route fixture."""
import copy
import struct
import tempfile
from pathlib import Path

from great_v import DOT_PRISON
from great_valley import GameData, items
from mirror_leo import MIRROR
from shroud_academy import KAGAMI_BONUS, KAGAMI_TEAM as TEAM, ZEUS_MATCH, route

NAME = 'ＫＡ・ＧＡ・ＭＩ'
WEAR, KIT, UNIFORM = 605, 62, 935
BUNSHIN_PENGUIN, BUNSHIN_DEATH_ZONE = 441, 427
GARRISON = 473
# Original, mirror name, element, four moves, signature strength and mirror-world profile.
REFLECTIONS = (
    (3901, 'ビショップ', 4, (507, 404, 76, 445), 'defense', '鏡の聖堂を守る司教。光の槍でシュートをつらぬく。'),
    (3784, 'かげシトウ', 3, (GARRISON, 495, 211, 480), 'speed', '炎の騎士となった紫頭。左から鏡の城を守る。'),
    (2795, 'リュウオウ', 4, (GARRISON, 136, 482, 54), 'defense', '黄金の竜王。ふたりの騎士と鉄壁の守りを築く。'),
    (2570, 'かげユゲ', 2, (GARRISON, 479, 68, 355), 'pass', '氷の騎士となった弓家。右から攻撃のリズムを作る。'),
    (2794, 'フロスト', 1, (471, 103, 367, 255), 'dribble', '青い炎をまとう不死鳥。氷の翼で左をかけぬける。'),
    (3630, 'オニキス', 2, (472, 345, 380, 72), 'dribble', '黒い宝石の道化師。華麗な足技で相手をあざむく。'),
    (3672, 'クイーン', 1, (481, 139, 326, 450), 'pass', '鏡の国の女王。先の先まで読んでパスを出す。'),
    (3685, 'ランス', 4, (494, 131, 352, 467), 'shoot', '深紅のかぶとの近衛兵。空中戦では負け知らず。'),
    (3617, 'ジョーカー', 2, (508, 359, 476, 65), 'shoot', '仮面に笑みをかくす奇術師。光を曲げてゴールをねらう。'),
    (3682, 'ソレイユ', 3, (483, 308, 385, 449), 'shoot', '太陽のしるしを持つ戦士。燃える一撃を放つ。'),
    (3629, 'グラス', 1, (421, 401, 366, 69), 'defense', 'ガラスの心の番人。ピンチになるほど強くなる。'),
    (3648, 'アオズキン', 1, (367, 491, 105, 276), 'defense', '青いずきんで森にひそみ相手のボールをうばう。'),
    (2671, 'ゼロ', 2, (75, 486, 326, 274), 'dribble', 'ひたいの宝石が光ると\n仲間と息がぴたりと合う。'),
    (3867, 'ルビー', 3, (483, 154, 366, 470), 'shoot', '真紅の髪飾りが自慢。夕焼けのようなシュートを放つ。'),
    (3848, 'プリズム', 1, (489, 326, 150, 306), 'speed', '七色のゴーグルで光を分けてゴールをねらう。'),
)
COPIES = {row[0]: 3974+i for i, row in enumerate(REFLECTIONS)}
ROSTER = tuple(COPIES.values())[:7] + (MIRROR,) + tuple(COPIES.values())[7:]


def squad(game):
    players = game.load_players()
    by_id = {p['unitNo']: p for p in players if p['unitNo']}
    npc = {p['unitNo'] for p in game.doc('unitno_npc.json')['entries']}
    free = iter(p for p in players[1:] if not p['unitNo'])
    for original, name, element, moves, strength, profile in REFLECTIONS:
        clone = COPIES[original]
        assert clone not in npc
        source = by_id[original]
        target = by_id[clone] if clone in by_id else next(free)
        assert not target['unitNo'] or target['nickname'].replace('カゲ', 'かげ') == name
        reading = ''.join(chr(ord(c)-96) if 'ァ' <= c <= 'ヶ' else c for c in name)
        target.update(source, unitNo=clone, faceNo=clone, facePal2D=clone, defaultWearNo=WEAR,
                      nickname=name, fullname='鏡の世界の'+source['nickname'],
                      furiganaName='かがみのせかいの'+reading, description=profile, element=element)
        for slot, move in enumerate(moves):
            target[f'learn{slot}Command'] = move
            target[f'learn{slot}Level'] = (1, 15, 32, 48)[slot]
            target[f'learn{slot}Grade'] = 0
        target[strength+'Lv99'] += 12
        target['statTotalCap'] += 12
        target['tpLv99'] = max(source['tpLv99'], 124)
    game.save_players(players)
    teams = {t['code']: t for t in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    team = copy.deepcopy(teams[10])
    team.update(code=TEAM, teamNo=TEAM, name=NAME, fmtNormal=DOT_PRISON, wearNo=WEAR, captainUnitNo=MIRROR)
    for slot, member in enumerate(team['members'], 1):
        unit = ROSTER[slot-1] if slot <= len(ROSTER) else 0
        member.update(unitNo=unit, rosterSlot=slot if unit else 0, uniformNo=slot if unit else 0,
                      levelOffset=0, aiCmdMode=0)
    teams[TEAM] = team
    game.save_teams(list(teams.values()))
    return teams


def rewards(game):
    items(game, kits={UNIFORM: (NAME, WEAR)})
    path = game.logic / 'itemsortlist.dat'
    order = [n for n, in struct.iter_unpack('<H', path.read_bytes())]
    if UNIFORM not in order:
        order.insert(order.index(934)+1, UNIFORM)
        path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    drops = [UNIFORM, BUNSHIN_PENGUIN, BUNSHIN_DEATH_ZONE]
    assert bonuses[KAGAMI_BONUS]['dropItems'] in ([0]*3, [UNIFORM, 0, 0], drops)
    bonuses[KAGAMI_BONUS] = dict(bonuses[ZEUS_MATCH], dropItems=drops, dropRates=[25]*3, extraDropRates=[0]*3)
    game.save_simple('clbonus.json', bonuses)


if __name__ == '__main__':
    from kagami_art import install
    game = GameData()
    route(game, squad(game))
    rewards(game)
    with tempfile.TemporaryDirectory() as folder:
        install(game, Path(folder))
