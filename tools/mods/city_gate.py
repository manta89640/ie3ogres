"""Build City Gate's XI, riverside fixture and Yokato-based strips."""
import copy
import struct
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from english_kits import ramp, set_pixels, stock_pixels
from great_valley import DATA, GameData, colors, items, register_png, table
from nitro import nsbtx
from shroud_academy import CITY_REMATCH, CITY_TEAM as TEAM, CITY_MATCH as ROUTE_MATCH, CITY_BONUS as ROUTE_BONUS, RIVERSIDE
from shroud_kit import install_uniforms, register_texture
from team_kit import team_graphics

NAME = 'シティゲート'
WEAR, KIT, UNIFORM = 622, 65, 940
KEEPER, URATA, INOU = 658, 874, 313
ROSTER = (KEEPER, 326, 441, 848, 809, 811, INOU, 683, 935, 858, URATA)
STORY_MATCH, MATCH_SCRIPT, STORY_BONUS = 720, 34010720, 492

PALETTE = 'ff00ff 211820 102941 195284 318bce 84d6ef fff7de 7b2921 c64129 ef6339 e69439 ffce5a ffe794 945221 ff9452 cdd6e6'
STRIPS = (
    ('f55626', '162b51', 'ffd36b', 'fffbe7'),
    ('39cfbd', '102744', 'fff4ae', '182039'),
    ('fff6dc', '1f5288', 'fb6425', '182d55'),
    ('453969', '201c3e', 'bef365', 'fffbd6'),
)


def crest(size):
    badge = Image.new('P', (size, size))
    badge.putpalette(bytes.fromhex(PALETTE))
    draw = ImageDraw.Draw(badge)

    def scale(n):
        return n * size // 64

    def shape(ink, *points):
        draw.polygon([(scale(x), scale(y)) for x, y in points], fill=ink)

    def box(ink, x, y, r, b):
        draw.rectangle(tuple(map(scale, (x, y, r, b))), fill=ink)

    def stipple(ink, base, x, y, r, b):
        for j in range(scale(y), scale(b)+1):
            for i in range(scale(x)+(j%2), scale(r)+1, 2):
                if badge.getpixel((i, j)) == base:
                    badge.putpixel((i, j), ink)

    for inset, ink in ((0, 1), (2, 13), (4, 11), (6, 9)):
        draw.ellipse(tuple(map(scale, (5+inset, 6+inset, 58-inset, 60-inset))), fill=ink)
    for y, ink in ((14, 14), (20, 10), (26, 9)):
        draw.chord(tuple(map(scale, (11, y, 52, 54))), 180, 360, fill=ink)
    stipple(9, 10, 18, 22, 44, 27)
    shape(6, (21, 15), (25, 12), (31, 11), (38, 12), (27, 13))
    for y, ink in ((20, 1), (22, 12), (24, 10), (27, 8)):
        box(ink, 15, y, 48, 45)
    stipple(9, 8, 20, 27, 43, 31)
    for inset, ink in ((0, 7), (2, 11), (4, 13), (6, 1)):
        shape(ink, (17+inset, 46), (17+inset, 34), (24+inset//2, 26+inset),
              (39-inset//2, 26+inset), (46-inset, 34), (46-inset, 46))
    shape(6, (19, 36), (25, 28), (35, 28), (26, 30))
    shape(3, (25, 45), (32, 35), (38, 44))
    for x in (7, 41):
        box(1, x, 14, x+15, 45)
        box(7, x+2, 18, x+13, 42)
        box(8, x+2, 20, x+10, 39)
        box(9, x+2, 22, x+9, 35)
        stipple(8, 9, x+2, 31, x+9, 35)
        box(14, x+2, 20, x+3, 38)
        box(11, x+5, 24, x+10, 32)
        box(1, x+5, 24, x+9, 31)
        box(7, x+5, 24, x+6, 28)
        box(1, x-2, 9, x+17, 17)
        for dx in (-2, 10):
            box(1, x+dx, 3, x+dx+7, 11)
            box(13, x+dx+2, 5, x+dx+5, 14)
            box(11, x+dx+2, 5, x+dx+4, 11)
            box(6, x+dx+2, 5, x+dx+5, 6)
        box(13, x, 11, x+15, 16)
        box(11, x, 11, x+13, 14)
        box(12, x, 11, x+11, 12)
        box(7, x+2, 18, x+13, 20)
        stipple(9, 7, x+2, 19, x+10, 20)
    shape(1, (0, 34), (20, 40), (37, 39), (54, 35), (63, 28), (60, 41),
          (50, 49), (44, 50), (52, 53), (32, 57), (16, 54), (3, 46))
    shape(3, (2, 37), (19, 42), (37, 41), (55, 37), (60, 33),
          (56, 41), (44, 49), (28, 51), (12, 47))
    shape(4, (2, 37), (19, 42), (37, 41), (55, 37), (60, 33),
          (50, 42), (32, 48), (14, 46))
    stipple(3, 4, 12, 45, 49, 48)
    shape(5, (2, 37), (19, 42), (37, 41), (55, 37), (60, 33),
          (49, 41), (25, 45), (12, 43))
    shape(6, (2, 37), (20, 42), (38, 41), (24, 44), (15, 43))
    shape(2, (10, 46), (26, 50), (43, 47), (36, 51), (45, 53), (28, 55))
    shape(4, (12, 46), (24, 50), (41, 48), (31, 52), (21, 51))
    shape(5, (12, 46), (24, 50), (32, 50), (24, 51))
    shape(1, (42, 49), (51, 47), (53, 53), (41, 54))
    shape(3, (16, 51), (29, 54), (46, 51), (36, 56), (26, 56))
    shape(4, (21, 52), (29, 54), (44, 51), (35, 54), (28, 55))
    stipple(10, 14, 25, 16, 38, 19)
    return badge


def graphics(temp):
    for kind, size in (('po_e', 64), ('mgu_tu', 32)):
        crest(size).save(temp/'crest.png', bits=4)
        register_png(temp/'crest.png', DATA/'pic2d/team'/kind, f'{kind}{TEAM:08}.png')
    team_graphics(temp, TEAM, NAME, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 7, 10, 12])
    folder = DATA/'pic3d/mbd_s'
    banner = Image.open(folder/'mbd_s020r.png').copy()
    for y in range(45, 59):
        tone = 0 if y < 52 else 15 if y == 52 else 8 if y < 56 else 9
        banner.paste(tone, (0, y, 80, y+1))
    title = Image.open(DATA/f'pic2d/team/mgu_td/mgu_td{TEAM:08}.png')
    mask = title.point([255 if i == 15 else 0 for i in range(256)], 'L')
    mask = mask.crop(mask.getbbox())
    layer = Image.new('L', banner.size)
    layer.paste(mask, ((80-mask.width)//2, 46))
    banner.paste(1, (0, 0, *banner.size), layer.filter(ImageFilter.MaxFilter(3)))
    banner.paste(10, (0, 0, *banner.size), layer)
    name = f'mbd_s{TEAM}r'
    banner.save(folder/(name+'.png'), bits=4)
    (folder/(name+'.json')).write_bytes((folder/'mbd_s684r.json').read_bytes())
    manifest = folder/'pack.json'
    entry = f'        {{"name": "{name}.pac_", "file": "{name}.png"}}'
    doc = manifest.read_text()
    if entry not in doc:
        manifest.write_text(doc.replace('\n    ]', ',\n' + entry + '\n    ]'))


def uniform(variant):
    main, dark, trim, number = STRIPS[variant-1]
    data = bytearray((DATA/f'model/char/ptb/ptb00390{variant}.nsbtx').read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    pale = ramp(trim, (.58, .8, 1))
    shadow = ramp(dark, (.55, .78, 1, 1.23))
    cloth = ramp(main, (.51, .58, .68, .76, .85, .94, 1, 1.09, 1.22))
    if variant % 2:
        shirt = pale + shadow + cloth
        portrait = (4, 3, 5, 0, 1, 2, 3, 8, 11, 13, 15)
    else:
        shirt = ['000000', cloth[-1], *shadow, *cloth[:8], *pale[1:]]
        portrait = (2, 2, 3, 4, 14, 15, 2, 7, 10, 12, 1)
    palettes = {
        'uni00': shirt, 'no00': ['000000'] + [number]*15,
        'pants00': pale + pale[1:] + ramp(dark, [.5 + i*.06 for i in range(11)]),
        'socks00': cloth[:6] + shadow[1:3],
        'sch00': ['000000', '18182a', 'ffdf73', 'ef5221', '42cfff', 'fff7d5', '19294a', '883021'],
    }
    for key, palette in palettes.items():
        offset = model['palData'] + model['palettes'][key+'_pl']
        data[offset:offset+len(palette)*2] = colors(' '.join(palette))
    pixels = stock_pixels(model, 'uni00')
    for i, shade in enumerate(pixels):
        x, y = i % 64, i // 64
        if 8 <= x <= 31 and 7 <= y <= 15 and 6 <= shade <= 15:
            height = y + abs(x-19)//2
            if height in (12, 13, 14):
                pixels[i] = (3 if variant % 2 else 2) + min(3, (shade-6)//3)
            if height == 15:
                pixels[i] = (1 if variant % 2 else 14) + int(shade >= 11)
    set_pixels(data, model, 'uni00', pixels)
    badge = ('021202120', '023222320', '012222210', '013333310', '013222310',
             '013111310', '054444450', '001444100', '000121000')
    patch = [0]*256
    for y, row in enumerate(badge, 3):
        patch[y*16:y*16+9] = map(int, row)
    set_pixels(data, model, 'sch00', patch)
    register_texture(KIT*100 + variant, data)
    return ' '.join(shirt[i] for i in portrait)


def squad(game):
    teams = {team['code']: team for team in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    for code, other in teams.items():
        if code in (16, 17, 18, 574) or (code >= 668 and code not in (TEAM, CITY_REMATCH)):
            assert not set(ROSTER).intersection(m['unitNo'] for m in other['members'])
    team = copy.deepcopy(teams[26])
    team.update(name=NAME, code=TEAM, teamNo=TEAM, wearNo=WEAR, fmtNormal=teams[39]['fmtNormal'], captainUnitNo=KEEPER)
    for index, member in enumerate(team['members'], 1):
        unit = ROSTER[index-1] if index <= len(ROSTER) else 0
        member.update(unitNo=unit, rosterSlot=index if unit else 0, uniformNo=index if unit else 0,
                      levelOffset=0, aiCmdMode=0)
    teams[TEAM] = team
    game.save_teams(list(teams.values()))
    return teams


def fixture(game):
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
    start = STORY_MATCH * 48
    assert struct.unpack_from('<H', raw, start)[0] in (0, TEAM)
    assert all(i == start or struct.unpack_from('<H', raw, i+12)[0] != STORY_BONUS for i in range(0, len(raw), 48))
    raw[start:start+46] = raw[5*48:5*48+46]
    struct.pack_into('<HBBH', raw, start, TEAM, 1, 9, RIVERSIDE)
    struct.pack_into('<H', raw, start+12, STORY_BONUS)
    struct.pack_into('<I', raw, start+20, MATCH_SCRIPT)
    size = table.record_size(schema)
    doc['entries'] = [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)]


def rewards(game):
    items(game, kits={UNIFORM: (NAME, WEAR)})
    path = game.logic / 'itemsortlist.dat'
    order = [n for n, in struct.iter_unpack('<H', path.read_bytes())]
    if UNIFORM not in order:
        order.insert(order.index(939)+1, UNIFORM)
        path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    for index in (STORY_BONUS, ROUTE_BONUS):
        assert bonuses[index]['dropItems'][0] in (0, UNIFORM)
    bonuses[STORY_BONUS] = dict(bonuses[4], prestige=220, exp=120, dropItems=[UNIFORM, 11, 0],
                                dropRates=[25, 40, 0], extraDropRates=[0, 15, 0])
    bonuses[ROUTE_BONUS] = dict(bonuses[77], dropItems=[UNIFORM, 981, 1001],
                                dropRates=[25, 30, 20], extraDropRates=[0, 15, 15])
    game.save_simple('clbonus.json', bonuses)


if __name__ == '__main__':
    from shroud_academy import route
    game = GameData()
    fixture(game)
    route(game, squad(game))
    rewards(game)
    with tempfile.TemporaryDirectory() as temp:
        graphics(Path(temp))
    install_uniforms(game, WEAR, KIT, uniform, (3901, 3902), source_wear=249, sprite_set=0)
