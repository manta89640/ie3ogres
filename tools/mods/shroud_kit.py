"""Build Shroud Academy's indexed crest, nameplates, uniforms and sprite palettes."""
import struct
import tempfile
import zlib
from pathlib import Path

from PIL import Image
from great_valley import DATA, SPRITE_SET, TEAM as GREAT_VALLEY, colors, register_png, sync_sprite_palettes
from nitro import nsbtx

CREST = ('ff00ff 100821 291852 392079 5a31bd 8352ee b483ff d5b4ff '
         'fff6ff 621052 ac3110 f67b00 ffcd20 fff694 20b4de bdffff')
SHIRTS = (
    'bcfff4 79f2df 45ceca 145068 1f7e89 35b3b2 120f26 1e163a 281d4b 30215a '
    '3a276d 45317d 523c92 6146ac 704fc2 835fd8',
    '16112c 241b41 322457 402e70 593b8c 724ba9 197372 99ffee '
    '175061 196473 207883 258d91 31aaa1 46c6b4 5addc9 74f4da',
    '9967e0 7753c3 6044a3 190e32 302250 463478 635b91 72699f 817fb2 968ebd '
    'a8a4ca b8b7d9 c9cbe6 d8def0 e5ecfa f7faff',
    '16182d 212543 2b3453 364868 4b5c80 5a7996 4d3378 b398ff '
    '77364b 91404e aa4b51 bf5850 d36d50 e78659 f7a75f ffd481',
)
SHORTS = '100c20 151128 191531 1d1839 221c3e 272049 2c2452 30285b 362c64 3c306c 413577 483980 503e8c 594396 6049a2 664eae'


def canvas(size):
    image = Image.new('P', size)
    image.putpalette(bytes.fromhex(CREST))
    return image


# Each row describes one side of the badge, from the wing tip to the centre.
MAP_BADGE = """
...............1
1.............17
11...........178
171.........1787
18711......17876
1767711...178765
167777611.178654
.156667761786543
.134555617865432
..12334178654322
.1.1123176543234
.171..1275434567
.167711254567876
..15662145875221
..13452157521111
...1121362111111
..11.12621ab9111
..175116219dcb91
...16712219bdcba
....13512119abb9
.....11234119911
....114776521112
...1765435672124
....143211357246
.....11243114211
.......11554114e
.........12641ef
..........1151fe
............12e3
.............123
..............12
...............1
"""

FULL_BADGE = """
...............................1
..............................17
.............................178
1...........................1788
11.........................17887
161.......................178877
1761.....................1788776
18761...................17887766
1887611................178877665
178876511.............1788766655
.17887776511.........17887666554
.16788777776511.....178876655544
.15778877777776511.1788766555443
.1477788887777777617887665554433
..146677888877777617876655544332
..135566778888887178766555443322
...12445666777881787665554433222
....1234455666771787665544332222
.....112334455617876655443322223
..1....1122334417876554433222334
..11.....11122317876544332233445
..1711......11178665443323344556
..178611......178654432334455667
...17887611...176554333445566778
...16788776511176544344556677888
...14667777762165434455667788776
....1455677882165445566778876543
....1234456662154556677887654321
.....112334451355667788765432111
.......1122341356678876543211111
........111221456787654321111111
.....1.....113567765432111111111
.....1611...13577654321111111111
......18761114576543219aa9111111
......16777614565432119bdcba9111
.......1578761565432119bddddcba9
.......1356761554321119acddddccb
........1345615443211119abccccba
.........123414432111119aabbbba9
..........1121332111111199aaa991
............11221111111111999111
...........115432111111111111112
.........11567876532111111111123
........167888877765432111111234
.......1577654556777654321112345
......14543211123456776543212356
.......1122111111234567764323567
.........11.12321112345676545676
.............1344321123457656765
..............135543211234565543
...............12465432112345431
................1246654321124311
.................11357654311211e
...................12476543121ef
....................124765431eff
.....................12376541ffe
......................1136541fee
........................12431ee3
.........................11213e4
...........................11234
.............................123
..............................12
...............................1
...............................1
"""

SHIRT_BADGE = """
....1
1..17
17176
.1654
.1511
..1dc
.1611
..164
...1e
....1
"""


def crest(size):
    rows = {10: SHIRT_BADGE, 32: MAP_BADGE, 64: FULL_BADGE}[size].split()
    pixels = bytearray()
    for row in rows:
        assert len(row) == size//2, row
        side = bytes(int(pixel, 16) for pixel in row.replace('.', '0'))
        pixels.extend(side + side[::-1])
    assert len(pixels) == size*size
    image = canvas((size, size))
    image.frombytes(bytes(pixels))
    return image


# Source team, left, top, right, bottom and destination column. Keep the original outlines and shadows.
NAME_TILES = {
    'po_t': ((32,47,0,67,32,7), (594,19,14,31,21,30), (594,23,21,31,24,34), (594,18,24,35,32,29),
             (488,31,0,47,8,49), (488,29,8,48,16,47), (488,31,16,48,32,49), (488,10,0,29,32,68), (587,6,0,24,32,89)),
    'po_n': ((32,37,13,56,30,6), (32,37,30,55,31,6), (594,13,18,22,23,27), (594,16,23,22,26,30),
             (594,12,26,24,31,26), (488,20,12,38,21,39), (488,22,21,38,31,41),
             (488,2,12,19,15,58), (488,2,15,21,31,58),
             (587,10,11,22,20,78), (587,10,20,23,25,78), (587,10,25,16,31,78)),
    'gmdn_s': ((32,47,0,67,24,8), (594,16,11,25,18,31), (594,14,18,27,24,29),
               (488,24,0,44,24,43), (488,3,0,23,24,64), (587,5,0,23,24,85)),
    'pkup_t': ((32,19,4,29,10,1), (32,21,10,29,12,3), (32,19,12,29,14,1),
               (32,19,14,28,15,1), (594,7,8,13,12,12), (594,6,12,14,16,11),
               (488,11,3,20,6,20), (488,10,6,20,9,19), (488,11,9,20,15,20), (488,1,3,11,16,29), (587,2,3,10,16,39)),
    'po_s': ((32,130,8,141,24,104), (594,114,14,124,22,116),
             (488,117,8,129,24,127), (488,104,8,116,24,140), (584,151,8,161,24,153)),
    'mgu_td': ((32,54,0,66,16,0), (594,18,5,28,16,13), (488,41,0,53,16,24),
               (488,28,0,40,16,36), (587,27,0,37,16,49), (21,41,0,53,16,60),
               (49,40,0,52,16,72), (27,9,0,22,16,84), (31,35,0,46,16,97),
               (21,54,0,65,16,109)),
}
GREAT_VALLEY_TILES = {
    'po_t': ((61,32,0,81,19,1), (61,34,19,81,21,3), (61,33,21,81,32,2),
             (57,24,0,40,22,50), (57,24,22,32,32,50),
             (599,33,0,51,13,66), (599,33,13,50,21,66), (599,35,21,49,32,68),
             (21,16,7,32,14,84), (21,19,14,32,22,87), (21,17,22,30,32,85),
             (61,43,0,52,3,80), (61,44,3,52,9,81), (58,69,1,88,22,100), (58,71,22,88,32,102),
             (591,35,14,51,20,119), (591,35,20,50,22,119),
             (21,134,0,256,10,134), (21,137,10,256,24,137),
             (21,135,24,256,32,135)),
    'gmdn_s': ((61,21,0,64,15,0), (61,23,15,64,24,2), (514,97,0,112,24,43),
               (634,0,0,16,20,58), (634,0,20,14,24,58), (61,31,1,38,9,72),
               (21,13,8,25,14,77), (21,14,14,25,17,78), (21,13,17,24,24,77),
               (636,50,2,64,20,89), (636,50,20,62,24,89), (21,49,10,59,17,101)),
    'po_s': ((61,119,10,151,14,105), (61,118,14,151,18,104), (61,119,18,151,22,105),
             (514,171,10,180,22,137), (527,104,10,114,22,147), (587,107,10,112,14,156),
             (591,116,14,125,22,161), (57,105,10,116,22,171), (584,138,10,149,22,183)),
    'pkup_t': ((45,15,2,23,6,1), (45,15,6,21,7,1), (45,14,7,21,11,0),
               (45,16,11,21,12,2), (45,14,12,21,15,0), (622,39,4,43,12,8), (622,39,12,47,15,8),
               (27,28,3,34,7,15), (27,26,7,34,9,13), (27,26,9,32,10,13), (27,28,10,32,15,15),
               (57,41,3,48,15,20), (602,9,3,17,14,26), (602,9,14,16,15,26), (61,7,3,12,7,32),
               (601,9,8,15,15,33), (57,0,3,7,14,38), (57,0,14,6,15,38), (27,13,9,17,12,44)),
    'po_n': ((61,19,0,54,32,0), (514,82,0,95,32,35), (634,0,12,14,26,48),
             (634,0,26,13,28,48), (634,0,28,11,31,48), (61,29,12,35,18,60),
             (21,10,16,21,21,65), (21,12,21,21,27,67), (21,10,27,21,31,65),
             (58,50,13,62,27,76), (58,50,27,60,31,76),
             (21,40,21,50,26,86)),
    'mgu_td': ((61,26,0,74,16,10), (488,28,0,40,16,59), (587,32,2,37,7,71),
               (591,27,0,37,16,77), (57,18,0,29,16,88), (584,65,0,77,16,100)),
}


# Outline runs transcribed from the corrected 3x sheet, with partial pixels rounded to the nearest DS pixel.
OUTLINES = {
    (GREAT_VALLEY, 'gmdn_s'): ((101,20,102,21,1), (111,10,112,17,1)),
    (GREAT_VALLEY, 'po_t'): ((118,2,119,9,1), (80,3,81,5,2), (83,13,84,22,1), (134,20,135,22,1),
                             (82,21,83,26,1), (100,21,101,22,1), (98,22,100,23,1), (98,23,99,24,1),
                             (248,23,250,24,2), (97,24,98,25,1), (96,25,97,26,1), (95,26,96,27,1)),
    (669, 'po_t'): ((87,6,88,23,1), (66,9,67,23,1), (42,17,43,24,1), (31,21,34,22,1), (35,22,36,23,1)),
}


def source_label(kind, team):
    path = DATA / 'pic2d/team' / kind / f'{kind}{team:08}.png'
    with Image.open(path) as original:
        return original.copy()


def nameplate(kind, tiles, badge=None, remap=None):
    template = source_label(kind, 32)
    image = Image.new('P', template.size)
    image.putpalette(template.getpalette())
    if kind == 'po_s':
        palette = template.getpalette()
        if tiles == GREAT_VALLEY_TILES[kind]:
            badge = source_label('mgu_tu', GREAT_VALLEY)
            remap = [0, 1, 2, 3, 2, 4, 5, 6, 7, 8, 9, 10, 10, 11, 12, 9]
        elif remap is None:
            if badge is None:
                badge = crest(32)
            remap = [0, 1, 2, 3, 4, 5, 6, 7, 8, 2, 9, 10, 11, 8, 12, 8]
        for dest in range(2, 13):
            src = remap.index(dest)
            palette[3*dest:3*dest+3] = badge.getpalette()[3*src:3*src+3]
        image.putpalette(palette)
        # Team Masato leaves both diagonal transitions unobstructed.
        strip = source_label(kind, 514)
        for y in range(8, 24):
            left, right = strip.getpixel((56, y)), strip.getpixel((199, y))
            split = next(x for x in range(56, 200) if strip.getpixel((x, y)) == right)
            image.paste(left, (56, y, split, y+1))
            image.paste(right, (split, y, 200, y+1))
        badge = badge.point(remap + [0]*240)
        image.paste(badge, (64, 0), badge.point([0]+[255]*255, 'L'))
    elif kind == 'po_t' and tiles == NAME_TILES[kind]:
        image.paste(template.crop((113, 0, 256, 32)), (113, 0))
    elif kind == 'pkup_t':
        for x in range(48):
            image.paste(template.crop((0, 0, 1, 16)), (x, 0))
    for source, left, top, right, bottom, x in tiles:
        tile = source_label(kind, source).crop((left, top, right, bottom))
        if kind == 'po_s':
            # The strip behind each team name has its own diagonal pattern.
            if source == 591:
                tile = tile.point([1 if color == 3 else color for color in range(256)])
            mask = tile.point([255 if color in (1, 15) else 0 for color in range(256)], 'L')
            image.paste(tile, (x, top), mask)
        else:
            background = 2 if kind == 'pkup_t' else 0
            mask = tile.point([0 if c == background else 255 for c in range(256)], 'L')
            image.paste(tile, (x, top), mask)
    team = GREAT_VALLEY if tiles == GREAT_VALLEY_TILES[kind] else 669 if tiles == NAME_TILES[kind] else None
    for left, top, right, bottom, color in OUTLINES.get((team, kind), ()):
        image.paste(color, (left, top, right, bottom))
    return image


def sync_valley_badges():
    folder = DATA / 'pic2d/team'
    crest = source_label('mgu_tu', GREAT_VALLEY)
    pickup = Image.new('P', (40, 40))
    pickup.putpalette(crest.getpalette())
    pickup.paste(crest, (4, 4))
    pickup.save(folder / 'pkup_e' / f'pkup_e{GREAT_VALLEY:08}.png', bits=4)
    banner = nameplate('po_s', GREAT_VALLEY_TILES['po_s'])
    banner.save(folder / 'po_s' / f'po_s{GREAT_VALLEY:08}.png', bits=4)


def graphics(directory, team):
    sync_valley_badges()
    for kind in GREAT_VALLEY_TILES:
        if kind == 'po_s':
            continue
        nameplate(kind, GREAT_VALLEY_TILES[kind]).save(directory / 'team.png', bits=4)
        register_png(directory / 'team.png', DATA / 'pic2d/team' / kind, f'{kind}{GREAT_VALLEY:08}.png')
    for kind in ('po_e', 'mgu_tu', 'pkup_e', *NAME_TILES):
        if kind == 'po_e':
            image = crest(64)
        elif kind == 'mgu_tu':
            image = crest(32)
        elif kind == 'pkup_e':
            image = canvas((40, 40))
            image.paste(crest(32), (4, 4))
        else:
            image = nameplate(kind, NAME_TILES[kind])
        image.save(directory / 'team.png', bits=4)
        register_png(directory / 'team.png', DATA / 'pic2d/team' / kind, f'{kind}{team:08}.png')


def uniform(variant):
    folder = DATA / 'model/char/ptb'
    keeper = variant % 2 == 0
    data = bytearray((folder / f'ptb{5102 if keeper else 5101:06}.nsbtx').read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    shirt = SHIRTS[variant-1].split()
    socks = shirt[:8] if keeper else shirt[:2] + shirt[8:10] + shirt[12:13] + shirt[15:] + shirt[4:6]
    palettes = {'uni00': shirt, 'pants00': SHORTS.split(), 'sch00': CREST.split(),
                'no00': ['000000'] + (['180f30'] if variant in (2, 3, 4) else ['cdfff2'])*15,
                'socks00': socks + shirt[8:], 'uni01': shirt[:6] + ['a996d4', 'eee6ff'] + shirt[8:]}
    for key, palette in palettes.items():
        start = model['palData'] + model['palettes'][key + '_pl']
        assert len(palette) == 16
        data[start:start+32] = colors(' '.join(palette))
    badge = canvas((16, 16))
    badge.paste(crest(10), (0, 5))
    pixels = badge.tobytes()
    start = model['texData'] + model['textures']['sch00']['offset']
    data[start:start+128] = bytes(a | b << 4 for a, b in zip(pixels[::2], pixels[1::2]))
    register_texture(5300 + variant, data)
    slots = (0,1,2,3,4,5,6,7,10,13,15) if keeper else (6,8,10,12,15,3,4,5,2,1,0)
    return ' '.join(shirt[i] for i in slots)


def register_texture(code, data):
    folder = DATA / 'model/char/ptb'
    path = folder / f'ptb{code:06}.nsbtx'
    path.write_bytes(data)
    manifest = folder / 'pack.json'
    contents = manifest.read_text()
    if path.name not in contents:
        before = '        {"code": 9901,'
        assert before in contents
        entry = '        {"code": %d, "file": "%s"},\n' % (code, path.name)
        manifest.write_text(contents.replace(before, entry + before))


def install_kit(game, team, wear_no):
    with tempfile.TemporaryDirectory() as temp:
        graphics(Path(temp), team)
    install_uniforms(game, wear_no, 53, uniform)


def install_uniforms(game, wear_no, number, make_uniform, portrait_sources=(5101, 5102), source_wear=561, sprite_set=SPRITE_SET):
    header = DATA / 'face2d/ppu.pkh'
    payload = DATA / 'face2d/ppu.pkb'
    index = header.read_bytes()
    count, = struct.unpack_from('<H', index, 22)
    keys = struct.unpack_from(f'<{count}I', index, 48)
    palettes = dict(zip(keys, struct.iter_unpack('32s', payload.read_bytes()), strict=True))
    wear = game.doc('wearset.json')['entries']
    assert len(wear) == wear_no or wear[wear_no]['teamNo'] == number
    folder = DATA / 'face2d/fab'
    with tempfile.TemporaryDirectory() as temp:
        for variant in range(1, 5):
            code = number * 100 + variant
            palette = make_uniform(variant)
            source, = palettes[5100 + variant]
            palettes[code] = (source[:2] + colors(palette) + source[24:],)
            if variant <= 2:
                template = portrait_sources[variant-1]
                for body in folder.glob(f'fab{template:04}*.png'):
                    data = bytearray(body.read_bytes())
                    start = data.index(b'PLTE')
                    data[start+7:start+40] = bytes.fromhex(palette)
                    struct.pack_into('>I', data, start+52, zlib.crc32(data[start:start+52]))
                    path = Path(temp) / body.name
                    path.write_bytes(data)
                    register_png(path, folder, f'fab{code}{body.name[7:]}')
            row = dict(wear[source_wear+variant-1], teamNo=number, palette=code, param5=sprite_set, param6=code)
            offset = wear_no + variant - 1
            wear[offset:offset+1] = [row]
    game.save_simple('wearset.json', wear)
    sync_sprite_palettes(range(number * 100 + 1, number * 100 + 5))
    head = bytearray(index[:48] + struct.pack(f'<{len(palettes)}I', *sorted(palettes)))
    head.extend(bytes(-len(head) % 32))
    struct.pack_into('<H', head, 16, len(head))
    struct.pack_into('<H', head, 22, len(palettes))
    payload.write_bytes(b''.join(palettes[key][0] for key in sorted(palettes)))
    header.write_bytes(head)
