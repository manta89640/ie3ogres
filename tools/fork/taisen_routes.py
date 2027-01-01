"""Refresh the offline route guide with .venv/bin/python tools/fork/taisen_routes.py."""

import base64
import json
import re
import struct
import sys
import unicodedata
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/editor'))
sys.path.insert(0, str(ROOT / 'tools/mods'))
from gamedata import LOGIC, GameData, ieutil, table
from shroud_academy import ENGLAND, ENGLAND_NAMES

GUIDE = ROOT / 'docs/ie3-taisen.html'
NODE = struct.Struct('<BB5H26s22sH4h4x')
ROUTES = {
    0: ('Principal Firewill', 50), 1: ('Exhibition', 2), 2: ('Mystery', 29),
    3: ('Daisuke', 45), 4: ('Detective Onigawara', 14), 5: ('Yuuka', 577),
    6: ('Dream', 41), 7: ('Souichirou', 574), 8: ('Hitomiko', 42), 9: ('Rushe', 664),
    10: ('Extreme', 672), 11: ('English Clubs', 678),
}
HOSTS = {10: 'Steel Tower · Man in black beside the ladder · Postgame only', 11: 'Raimon gate · Teacher on the right'}
TEAMS = {
    26: 'Girls All-Stars', 18: 'Neo Japan', 614: 'Neo Japan Kai', 19: 'Big Waves',
    27: 'Desert Lion', 21: 'Fire Dragon', 568: 'Team Asia', 50: 'Knights of Queen',
    52: 'The Empire', 53: 'Unicorn', 54: 'Orpheus', 55: 'The Kingdom', 57: 'Little Gigant',
    56: 'Team Garshield', 8: 'Senbayama', 6: 'Shuuyou Meito', 7: 'Sengoku Igajima',
    12: 'Kasamino', 40: 'Oumihara', 4: 'Nose', 5: 'Mikage Sennou', 36: 'Hakuren',
    3: 'Occult', 37: 'Manyuuji', 2: 'Teikoku', 39: 'Yokato', 9: 'Kidokawa',
    51: 'Team K', 38: 'Shin Teikoku', 10: 'Zeus', 488: 'Dark Zeus', 31: 'Gemini Storm',
    32: 'Epsilon', 34: 'Epsilon Kai', 33: 'The Genesis', 29: 'Ogre',
    569: 'Asia Select', 60: 'Brockenborg', 571: 'Europe Select', 609: 'Group A Select',
    61: 'The Great Horn', 573: 'S. America Select', 612: 'Americas Select',
    632: 'Dummy Emperors', 507: 'Kings of Both Sides', 587: 'Doppels', 600: 'The Woods',
    602: 'The Mountains', 606: 'The Keepers', 585: 'Cosplay Squad', 45: 'Young Inazuma',
    527: 'Dark Raimon', 11: 'Inazuma KFC', 510: 'FF Regional A', 511: 'FF National A',
    13: 'Ichibangai Sallies', 504: 'National Select A', 644: 'LEVEL-GO', 505: 'Inazuma ’08',
    661: 'Endou Reds', 14: 'Raimon Alumni', 533: 'Benchers 1', 534: 'Benchers 2',
    535: 'Benchers 3', 536: 'Benchers 4', 521: 'Glasses A', 546: 'Bubbly B',
    659: 'Monsters', 646: 'Space Boys', 645: 'Demon Faces', 621: 'O.T.A.K.U.',
    627: 'Blizzard Bomber', 667: 'Fantasies', 601: 'The Fires', 640: 'Cool Guys',
    575: 'Speed Stars', 643: 'Clear Go', 631: 'Relations', 605: 'The Defenders',
    582: 'Clown Team', 577: 'True Pirates', 537: 'Benchers 5', 538: 'Benchers 6',
    545: 'Glasses B', 658: 'Masquerade', 590: 'Fudou Heads', 594: 'Cute Stars',
    597: 'Zetsu Yoroshiku', 607: 'El Machos', 656: 'Penguin', 586: 'Real Aliea',
    620: 'Hurricanes', 624: 'Dark Angel 2', 592: 'Champion', 628: 'Chaos Angels',
    41: 'Dark Emperors', 583: 'Piston Berries', 576: 'Twelve Kings', 584: 'The Card',
    608: 'Inazuma ’10', 567: 'World Select', 572: 'South America', 58: 'Rose Griffon',
    59: 'Red Matador', 570: 'Team Europe', 610: 'Group B Select', 611: 'Team Africa',
    566: 'World XI', 603: 'The Forwards', 651: 'Tiny Girl', 626: 'Fire Spark',
    581: 'Takabīs', 649: 'M.O.E.', 654: 'Raimon R', 636: 'Celebrities', 599: 'The Windies',
    604: 'The Mids', 574: 'Zodiacs', 629: 'Gaia', 43: 'Security Machines', 502: 'Aliea A',
    515: 'Aliea B', 630: 'God Angel', 44: 'Forest Team', 516: 'Bubbly A', 637: 'The Big',
    578: 'Super Animals', 523: 'FF Regional B', 524: 'FF National B', 35: 'SP Fixers',
    517: 'National Select B', 625: 'Another Colors', 42: 'Osaka Gals', 518: 'Inazuma ’09',
    662: 'Kidou Whites', 591: 'First Raimon', 655: 'Specials', 642: 'Skill Stars',
    639: 'Ikemen Sparks', 634: 'Water Boys', 647: 'Keeper Stars', 622: 'Inazuma Legend',
    638: 'Charm Bombers', 648: 'Champ 2010', 665: 'Neo Raimon', 664: 'True World XI',
    685: 'City Gate', 684: 'Inazuma Senbatsu', 683: 'Another Valley', 669: 'Shroud Academy', 670: 'England', 671: 'England',
    672: 'Shroud Academy', 680: 'Ghost Valley', 681: 'Villains', 682: 'KA・GA・MI',
    673: 'Eastleigh', 674: 'Portsmouth', 675: 'Fulham', 676: 'Liverpool',
    677: 'Arsenal', 678: 'Manchester City',
}
REWARDS = {
    78: 'Gym Key', 1093: 'Tamano Gorou', 885: 'P Zone Press', 9: 'Matsuno Kuusuke',
    893: 'A River Wave', 894: 'S Play Drive', 408: 'Killer Fields', 915: 'Critical!',
    80: 'Lab Key', 910: 'Economy!', 927: 'Full Power!', 926: 'Revival!',
    234: 'Jet Stream', 271: 'God Catch', 264: 'Death Rain', 922: 'Offense Force', 919: 'Speed Force',
    921: 'Defense Force', 920: 'Shoot Force', 2473: 'Raimon Natsumi', 3008: 'Kudou Fuyuka',
    2474: 'Otonashi Haruna', 2475: 'Kino Aki', 174: 'Tiger Drive', 53: 'Last Notebook 2',
    925: 'Everyone Up!', 896: 'Black Thunder', 514: 'F-Brunzel', 895: 'Saint Flash',
    270: 'Maou the Hand', 3015: 'Rococo Urupa', 886: 'Invincible Lance', 214: 'Heaven Drive',
    911: 'Super Technique!', 266: 'Ijigen the Hand', 912: 'Element Boost', 288: 'The End',
    916: 'No Element', 183: 'Thunder Beast', 914: 'Slack Off', 268: 'Tamashii the Hand',
    860: 'Ultima Hand', 861: 'Death Bloom', 873: 'The Price of Perfection', 263: 'Prime Legend',
    841: 'Neo Tempest',
}
FIELDS = {
    3: 'Teikoku', 4: 'Zeus', 8: 'Nose', 9: 'Mikage Sennou', 10: 'Shuuyou Meito',
    11: 'Sengoku Igajima', 12: 'Senbayama', 13: 'Kidokawa Seishuu', 33: 'Naniwa Land',
    46: 'Hakuren', 47: 'Deer Park', 48: 'Manyuuji', 49: 'Oumihara', 50: 'Yokato',
    58: 'Shin Teikoku', 61: 'Apostles of the Star', 62: 'Nara TV Rooftop', 66: 'New Raimon',
    80: 'Ogre Stadium', 101: 'FFI Stadium', 102: 'Sea Snake Stadium', 103: 'Team K Field',
    104: 'Wildcat Stadium', 105: 'Peacock Stadium', 106: 'Condor Stadium',
    107: 'Sea Turtle Stadium', 108: 'Garshield Manor', 115: 'Kasamino', 142: 'T Stadium',
    151: 'St Mary’s', 152: 'Fratton Park', 153: 'Wembley', 154: 'Daybreak Stadium',
}


BGM = {
    1: 'Official Match', 2: 'Raimon Alumni match', 4: 'Teikoku', 5: 'Zeus',
    11: 'Running Inazuma', 12: 'Dark Emperors', 16: 'Shin Teikoku', 17: 'Gemini Storm',
    18: 'Epsilon', 19: 'The Genesis', 32: 'Ultimate Technique', 33: 'FFI Asia',
    34: 'FFI World Stage', 36: 'Team K / Garshield', 37: 'Dark Angel / Little Gigant', 40: 'Ogre',
}
FORMATIONS = {
    1: 'Basic', 2: 'Death Zone', 3: 'Ghost Dance', 4: 'Wild Park', 5: 'Grid 442',
    6: 'Super 5', 7: 'Crane Wing', 8: 'Infinite Wall', 9: 'Mukata March', 10: 'Heaven’s Gate',
    11: 'Phalanx', 14: 'Butterfly', 15: 'Dot Prison', 17: 'Bow & Arrow', 20: 'Phoenix',
    21: 'Gemini', 22: 'Epsilon', 23: 'Genesis', 24: 'Dark Emperor', 25: 'Aegis',
    26: 'Double Dog', 27: 'Three Top', 28: 'Death Zone 2', 29: 'Big Wave', 30: 'NEO',
    31: 'Desert Lion', 32: 'Fire Dragon', 33: 'Knights', 34: 'Empire', 35: 'Unicorn',
    36: 'Orpheus', 37: 'Matador', 38: 'Kingdom', 39: 'Bullet', 40: 'Eiffel',
    41: 'Blitz', 42: 'Little Gigant', 44: 'Pandemonium', 45: 'Kage', 46: 'Assassin',
    47: 'Brunzel', 48: 'Ogre', 50: 'Great V',
}
KITS = {
    1: 'Raimon', 5: 'Teikoku', 9: 'Occult', 13: 'Nose', 17: 'Mikage', 21: 'Akiba',
    25: 'Sengoku', 29: 'Senbayama', 33: 'Kidokawa', 37: 'Zeus', 41: 'Inazuma KFC',
    45: 'Kasamino', 49: 'Sallies', 53: 'Veteran', 61: 'Friendship', 65: 'Security Machines',
    69: 'Retro', 73: 'Skull', 77: 'Frog', 81: 'Chaos', 85: 'Rain', 89: 'Horizon',
    93: 'Atlantic', 97: 'Techno', 101: 'Stripes 2', 105: 'Tricolor', 109: 'Shapable',
    113: 'Multi-use', 121: 'Fang', 125: 'Calm', 129: 'Rising', 133: 'Sunset', 141: 'Zebra',
    149: 'Gentleman', 153: 'Three Stars', 157: 'Prince', 161: 'V Sign', 165: 'Kung Fu',
    169: 'Symmetry', 173: 'Inspiration', 177: 'Noble', 181: 'Flame', 185: 'First Star',
    189: 'Sailor', 193: 'Pure Heart', 201: 'Gemini', 209: 'Epsilon', 217: 'Genesis',
    225: 'Epsilon Kai', 233: 'SP', 237: 'Hakuren', 241: 'Manyuuji', 245: 'Shin Teikoku',
    249: 'Yokato', 253: 'Oumihara', 257: 'Dark Emperors', 261: 'Osaka Gals', 265: 'Evil',
    269: 'Martial', 273: 'Riders', 277: 'Space', 281: 'Moonlight', 285: 'Stripes',
    297: 'Lightning', 311: 'Passion', 315: 'Stream', 329: 'Tough', 333: 'Fierce',
    341: 'Smart', 348: 'Spot', 352: 'Fighting Spirit', 356: 'Warrior', 373: 'Forest Team',
    427: 'Future', 435: 'Prominence', 445: 'Diamond Dust', 463: 'Legend', 467: 'Tight Pop',
    471: 'Heaven', 481: 'Inazuma Japan', 485: 'Big Waves', 489: 'Desert Lion',
    493: 'Fire Dragon', 497: 'Knights of Queen', 501: 'The Empire', 505: 'Unicorn',
    509: 'Orpheus', 513: 'The Kingdom', 517: 'Little Gigant', 521: 'Neo Japan',
    525: 'Team K', 529: 'Garshield', 533: 'Rose Griffon', 537: 'Red Matador',
    541: 'Brockenborg', 545: 'Great Horn', 549: 'The Card', 553: 'Ogre', 557: 'Tenma',
    561: 'Great Valley', 565: 'Southampton', 569: 'Shroud Wear', 573: 'England',
    577: 'Eastleigh', 581: 'Portsmouth', 585: 'Fulham', 589: 'Liverpool', 593: 'Arsenal',
    597: 'Manchester City', 601: 'Villains', 605: 'KA・GA・MI', 610: 'Another Valley', 614: 'Ghost Valley',
    618: 'Inazuma Senbatsu', 622: 'City Gate',
}
ITEMS = {
    21: 'Premium Oden', 36: 'Warriors’ Pride', 37: 'Asian Qualifier Memories',
    43: 'Epsilon Kai Ticket', 96: 'Old Pin Badge', 168: 'Predator X', 170: 'F50 Adizero',
    179: 'The Typhoon', 223: 'The Hurricane',
    228: 'Gunshot', 229: 'Bakunetsu Screw', 232: 'Pegasus Shot', 240: 'Eiffel Drive',
    242: 'Slingshot', 249: 'X Blast', 267: 'Hammer of Wrath', 268: 'Tamashii the Hand',
    269: 'God Hand X', 281: 'Stinger', 322: 'Colo Colo Shoot', 414: 'Fuujin no Mai',
    416: 'Matador Feint', 419: 'Liar Shot', 423: 'U-Boat', 425: 'Angel Ball',
    427: 'Bunshin Death Zone', 429: 'Snow Angel', 433: 'Sneaking Raid', 438: 'Shinkuuma',
    441: 'Bunshin Penguin', 443: 'The Mountain',
    446: 'Go to Hell', 492: 'F-Death Zone 2', 494: 'F-NEO', 632: 'Big Bang Hand', 646: 'Corona Hand', 647: 'Aurora Hand',
    680: 'Bronze Power Pendant', 681: 'Silver Power Pendant', 682: 'Gold Power Pendant',
    683: 'Bronze Defense Pendant', 684: 'Silver Defense Pendant', 685: 'Gold Defense Pendant',
    701: 'Bakunetsu Storm', 717: 'Rose Splash', 733: 'Supernova', 737: 'Crossfire',
    745: 'Meteor Blade', 750: 'Crossfire', 753: 'Death Break', 754: 'Shadow Ray',
    832: 'Mugen the Hand', 864: 'Tempest Break', 865: 'Royal Crest', 866: 'Cross Slide', 877: 'Raion',
    901: 'Keeper Plus', 902: 'Speed Plus', 903: 'Shoot Plus',
    904: 'Defense Plus', 905: 'Offense Plus', 906: 'Recovery', 907: 'Cheating!',
    908: 'Charm Up!', 909: 'Handsome Up!', 913: 'Learning', 917: 'Lucky!', 918: 'Jinx',
    923: 'Never Give Up', 924: 'Get Fired Up!',
}
GEAR = {
    'シュラウド': 'Shroud', 'てんくうの': 'Heaven', 'まかいの': 'Underworld',
    'ホワイト': 'White', 'ウイング': 'Wing', 'ハヤブサ': 'Falcon', 'はがねの': 'Steel',
    'はかいの': 'Destruction', '時空の': 'Space-Time',
    '帝国': 'Teikoku', 'のろいの': 'Cursed', 'ワイルド': 'Wild', '御影専農': 'Mikage Sennou',
    '秋葉名戸': 'Shuuyou Meito', 'ニンジャ': 'Ninja', '千羽山': 'Senbayama', '木戸川': 'Kidokawa',
    'ディバイン': 'Divine', '稲妻ＫＦＣ': 'Inazuma KFC', '傘美野': 'Kasamino', 'サリーズ': 'Sallies',
    'イナズマ': 'Inazuma', 'サンダー': 'Thunder', 'ブレイン': 'Brain', 'ソウル': 'Soul',
    'グロウ': 'Glow', 'スピリット': 'Spirit', 'ウエイク': 'Wake', 'ほしくずの': 'Stardust',
    'わくせいの': 'Planet', 'うちゅうの': 'Space', 'セキュリティ': 'Security', 'せつげんの': 'Snowfield',
    'たんれん': 'Training', 'しっこくの': 'Jet Black', 'ゆうぐれ': 'Twilight', 'マリン': 'Marine',
    'やみの': 'Darkness', 'ナニワの': 'Naniwa', 'メイズ': 'Maze', 'でんせつの': 'Legendary',
    'しんくうの': 'Vacuum', 'しゃくねつ': 'Scorching', 'ひょうけつ': 'Frozen', 'しんせだい': 'New Generation',
    'こんとんの': 'Chaos', 'てんまの': 'Tenma', 'オーガ': 'Ogre', 'カードチーム': 'Card Team',
    'ミクロ': 'Micro', 'マクロ': 'Macro', 'てっぺきの': 'Iron Wall', 'きたぐにの': 'Northern',
    'クンフー': 'Kung Fu', 'つわものの': 'Warrior', 'サンセット': 'Sunset', 'うらぎりの': 'Betrayal',
    'おとめの': 'Maiden', 'しんりんの': 'Forest', 'じせだい': 'Next Generation', '大津波の': 'Tsunami',
    'Ｄライオン': 'Desert Lion', '火竜の': 'Fire Dragon', 'ナイツ': 'Knights', 'エンパイア': 'Empire',
    'ユニコーン': 'Unicorn', 'オルフェウス': 'Orpheus', 'キングダム': 'Kingdom', 'コトアール': 'Cotarl',
    'ネオジャパン': 'Neo Japan', 'ふくしゅうの': 'Revenge', 'やぼうの': 'Ambition', 'シャンパン': 'Champagne',
    'アルマダ': 'Armada', 'ふくつの': 'Unyielding', 'バファナ': 'Bafana',
}


def item_label(code, record):
    jp = label(record[:29])
    if record[29] == 21:
        wear = int.from_bytes(record[38:40], 'little')
        if wear in KITS:
            return KITS[wear] if wear == 569 else KITS[wear] + ' Kit'
    for suffix, name in [('スパイク', 'Boots'), ('シューズ', 'Shoes'), ('グローブ', 'Gloves'), ('グラブ', 'Gloves')]:
        if jp.endswith(suffix) and jp.removesuffix(suffix) in GEAR:
            return f'{GEAR[jp.removesuffix(suffix)]} {name}'
    return ITEMS.get(code, REWARDS.get(code, jp))


def equipment(squad, items, details):
    slots = [('Boots', 'defaultShoes'), ('GK gloves', 'defaultGlove')]
    if squad['defaultShoesGK'] != squad['defaultShoes']:
        slots.insert(1, ('GK boots', 'defaultShoesGK'))
    gear = []
    for slot, field in slots:
        code = squad[field]
        if not code:
            continue
        record = items[code]
        effect = int.from_bytes(record[30:32], 'little') & 0x3fff
        stats = details[effect*16+4:effect*16+11]
        names = ('Kick', 'Body', 'Guard', 'Control', 'Speed', 'Guts', 'Stamina')
        bonus = ', '.join(f'+{value} {name}' for name, value in zip(names, stats) if value)
        gear.append(dict(role=slot, id=code, name=item_label(code, record), jp=label(record[:29]), bonus=bonus))
    return gear


def kit_previews(game, worn):
    folder = LOGIC.parent / 'face2d'
    header = (folder / 'ppu.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    keys = struct.unpack_from(f'<{count}I', header, 48)
    palettes = dict(zip(keys, struct.iter_unpack('<16H', (folder / 'ppu.pkb').read_bytes()), strict=True))
    sets = game.doc('wearset.json')['entries']
    kits = {}
    for code in sorted(worn):
        row = sets[code]
        home = code - row['kind'] + 1
        palette = palettes[row['palette']]
        body = folder / f"fab/fab{row['teamNo']:02}{row['type']:02}0000.png"
        kits[code] = dict(name=KITS.get(home, f'Kit {home}'), side={1: 'Home', 3: 'Away'}[row['kind']],
                          image=sprite(body, palette))
    return kits


def label(data):
    return data.split(b'\0', 1)[0].decode('cp932').strip()


def records(doc):
    schema = table.parse_schema(doc['schema'])
    for row in doc['entries']:
        data = bytearray()
        table.encode_record(schema, row, data)
        yield bytes(data)


def sprite(path, colors=None):
    # DS sprites use palette index zero for transparency.
    png = path.read_bytes()
    palette = png.index(b'PLTE')
    end = palette + 8 + struct.unpack_from('>I', png, palette - 4)[0]
    if colors:
        # The shirt uses entries 1–11 of the fixture's portrait palette.
        rgb = bytes(round(((color >> shift) & 31) * 255 / 31) for color in colors[1:12] for shift in (0, 5, 10))
        block = png[palette:palette + 7] + rgb + png[palette + 40:end - 4]
        png = png[:palette] + block + struct.pack('>I', zlib.crc32(block)) + png[end:]
    chunk = b'tRNS\0'
    transparency = struct.pack('>I5sI', 1, chunk, zlib.crc32(chunk))
    return base64.b64encode(png[:end] + transparency + png[end:]).decode()


def build():
    game = GameData()
    teams = {team['code']: team for team in game.load_teams()}
    games = b''.join(records(game.doc('games.json')))
    bonuses = game.doc('clbonus.json')['entries']
    items = [ieutil.decrypt_dat(row, 44) for row in records(game.doc('item.json'))]
    details = (LOGIC / 'i_detail.dat').read_bytes()
    players = {p['unitNo']: p for p in game.doc('unitbase.json')['entries']}
    tactics = game.tactics_names()
    worn = set()
    music = {label(key): re.sub(r'\[([^/]+)/[^]]+\]', r'\1', label(name))
             for key, name in struct.iter_unpack('<16s128s', (LOGIC / 'bgm_collection.bin').read_bytes())}
    header = (LOGIC / 'fmt.pkh').read_bytes()
    count, size = struct.unpack_from('<H4xI', header, 22)
    codes = struct.unpack_from(f'<{count}I', header, 48)
    formations = (LOGIC / 'fmt.pkb').read_bytes()
    shapes = {code: unicodedata.normalize('NFKC', label(formations[i*size+5:i*size+64]))
              for i, code in enumerate(codes)}
    fields = (LOGIC / 'fieldinf.dat').read_bytes()
    sprites = {rank: sprite(LOGIC.parent / f'pic3d/practice/JSD_B{image}.png')
               for rank, image in [('Clear', 14), ('S rank', 17)]}
    routes = []
    titles = (LOGIC / 'BattleRouteTitle.dat').read_bytes()
    for board, title in struct.iter_unpack('<B32s', titles):
        if board == 255:
            break
        name, badge = ROUTES.get(board, (label(title), None))
        data = (LOGIC / f'PracticeGame{board}F.dat').read_bytes()
        nodes = {}
        links = {}
        for slot, row in enumerate(NODE.iter_unpack(data)):
            kind, page, _, x, y, _, code, first, second, match, *neighbors = row
            if kind == 255:
                continue
            node = nodes[slot] = dict(slot=slot, x=x + page * 256, y=y)
            links[slot] = [n for n in neighbors if n != -1]
            if kind == 0:
                node.update(name='Start')
            elif kind == 2:
                reward = code or int.from_bytes(first[24:], 'little')
                jp = label(first[:24] if code else second)
                node.update(rank='Clear' if code else 'S rank', reward=reward,
                            name=REWARDS.get(reward, jp), jp=jp)
            elif kind in (1, 3):
                # The editor schema spans 60 bytes, but fixtures are indexed in 48-byte units.
                team, level, field, kit, bonus, bgm = struct.unpack_from('<HxBHH4xH4xH', games, match * 48)
                prize = bonuses[bonus]
                drops = [dict(id=item, name=item_label(item, items[item]), jp=label(items[item][:29]),
                              base=base, extra=extra, kit=items[item][29] == 21)
                         for item, base, extra in zip(prize['dropItems'], prize['dropRates'],
                                                      prize['extraDropRates'], strict=True) if item]
                squad = teams[team]
                worn.add(squad['wearNo'])
                if kit:
                    worn.add(kit)
                formation = squad['fmtNormal']
                roster = []
                for member in sorted(squad['members'], key=lambda m: m['rosterSlot']):
                    if not member['unitNo'] or not member['rosterSlot']:
                        continue
                    player = players[member['unitNo']]
                    match_name = ENGLAND_NAMES[player['unitNo']] if team == ENGLAND else player['fullname']
                    roster.append(dict(id=player['unitNo'], name=match_name, nick=player['nickname'],
                                       shirt=member['uniformNo'], captain=player['unitNo'] == squad['captainUnitNo']))
                picture = LOGIC.parent / f'pic2d/field/wldn_f/wldn_f{field:08}.png'
                if picture.exists():
                    sprites[f'field{field}'] = base64.b64encode(picture.read_bytes()).decode()
                track = f'P{bgm:02}'
                jp = label(first)
                venue = label(fields[field * 384 + 144:field * 384 + 168])
                opponent = 'Constellations' if match == 718 and jp == 'ゾディアックス' else TEAMS.get(code, jp)
                node.update(name=opponent, jp=jp, crest=code, match=match, team=team,
                            squad=teams[team]['name'], level=level, field=FIELDS.get(field, venue),
                            fieldId=field, venue=venue, exp=prize['exp'], prestige=prize['prestige'],
                            friendship=prize['friendship'], bonus=bonus, drops=drops, kit=kit,
                            opponentKit=squad['wearNo'], formation=formation, shape=shapes[formation],
                            system=FORMATIONS.get(formation),
                            bgm=bgm, track=track, theme=BGM.get(bgm, track), song=music.get(track, ''),
                            roster=roster, tactics=[tactics[t['tacticsId']] for t in squad['tactics'] if t['tacticsId']])
                if board in (10, 11):
                    node['gear'] = equipment(squad, items, details)
                if code not in sprites:
                    sprites[code] = sprite(LOGIC.parent / f'pic2d/team/po_e/po_e{code:08}.png')
            else:
                raise ValueError(f'Board {board}, slot {slot}: unexpected kind {kind}')

        # Links refer to physical slots, even when a board skips or reuses result numbers.
        ordered = [nodes[0]]
        seen = {0}
        for branch, start in enumerate(links[0], 1):
            previous, slot = 0, start
            while slot is not None:
                if slot in seen or previous not in links[slot]:
                    raise ValueError(f'Board {board}: invalid link from {previous} to {slot}')
                seen.add(slot)
                nodes[slot].update(branch=branch, previous=previous)
                ordered.append(nodes[slot])
                following = [n for n in links[slot] if n != previous]
                if len(following) > 1:
                    raise ValueError(f'Board {board}: unexpected fork at {slot}')
                previous, slot = slot, next(iter(following), None)
        if seen != nodes.keys():
            raise ValueError(f'Board {board}: unreachable slots {nodes.keys() - seen}')
        if badge is not None and badge not in sprites:
            sprites[badge] = sprite(LOGIC.parent / f'pic2d/team/po_e/po_e{badge:08}.png')
        routes.append(dict(id=board, name=name, jp=label(title), badge=badge or ordered[1]['crest'],
                           custom=board >= 10, host=HOSTS.get(board), nodes=ordered))
    return dict(routes=routes, sprites=sprites, kits=kit_previews(game, worn))


if __name__ == '__main__':
    data = build()
    html = GUIDE.read_text(encoding='utf-8')
    marker = '<script id="game" type="application/json">'
    start = html.index(marker) + len(marker)
    end = html.index('</script>', start)
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    # Keep individual fixtures and images on separate lines for readable diffs.
    payload = '\n' + re.sub(r',(?=\{"slot":|"(?:field)?\d+":)', ',\n', payload) + '\n'
    GUIDE.write_text(html[:start] + payload + html[end:], encoding='utf-8')
    stops = [node for route in data['routes'] for node in route['nodes']]
    print(f"{len(data['routes'])} routes, {sum('match' in n for n in stops)} matches, "
          f"{sum('rank' in n for n in stops)} chests")
