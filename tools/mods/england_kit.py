"""England's indexed lion shield, team labels and match uniforms."""
import math
import tempfile
from pathlib import Path

from PIL import Image

from great_valley import DATA, colors, register_png
from nitro import nsbtx
from shroud_kit import NAME_TILES, crest, install_uniforms, nameplate, register_texture, source_label

HOME = ('ff00ff 081029 103163 215294 5284bd 8cb5de cedee7 fff7ef '
        '840818 c60818 f72121 392100 9c6300 de9c08 ffde29 fff794')
AWAY = ('ff00ff 100818 310821 730818 b51029 af1021 d61021 f72931 '
        '193163 d6e7ef ffffff 101839 395284 738cb5 adc6de ffffff')
SHROUD_RED = ('ff00ff 19091b 410d28 741338 b51838 ec3036 ff6451 ffa462 '
              'fff3cc 122962 0752a5 0399dd 42edff deffff ef9633 ffffaa')
CROWN = """
..............................bb
.............................bff
............................bffe
...................bb.......bfee
.........bb.......bfeb.......bde
........bfeb......beeeb......bde
........beedb......bedb.....bfee
.........bdeb......bdedb....beee
..........beeb.....bdeedb..bfeff
..........bfeeb...bfeeeedbbfeeaa
...........beeedbbfee9eedbfeea98
...........bfeeedefea89eeeeee998
............beeedeffeeeeedeeeeaa
............bfeddeeeeeeddddeeeee
.............bcccccccccccccccccc
.............bddeefffffeeedeffff
.............bcdeeeeffeeeeedeeee
.............bcccccccccccccccccc
..............bbbbbbbbbbbbbbbbbb
"""
SCROLL = """
....bbbbbb
..bbffffefbb
.bffeeeeeeedb
.bfeeddcccdeb
bfedccbbbbcddb
bedcbbeeebbcdb
bedcbeffedbbcb
bedcbedbedbbcb
bdeccbdddbbcdb
.bdedcbbbbcdb
.bdeeddccddb
..bcdeeeedb
...bccdeeedb
.....bcdeeedb
......bcdeedb
......bcdeedb
.....bcdeedb
....bcdeedb
...bcdeedb
..bcdeedb
.bdeeedb
bfeeeddbb
bbbbbccddb
.....bbcedb
.......bcdb
........bdb
.........bb
"""
MINI_CROWN = """
...............b
.........b....bf
....bb..beb...be
....beb..bd..bfe
.....beb.bedbf9a
.....bdebefeee89
......bdeedeedee
......bccccccccc
......bdeeffffee
.......bbbbbbbbb
"""
MINI_SCROLL = """
..bbbb
.bffedb
bfebbedb
bededbdb
bdebbdeb
.bdeedb
..bcdeb
...bdeb
..bdeb
.bdeb
bedbb
bbbbdb
....bb
"""


def indexed(size, palette):
    image = Image.new('P', (size, size))
    image.putpalette(bytes.fromhex(palette))
    return image


def ornament(image, design, top):
    for y, row in enumerate(design.split(), top):
        for x, c in enumerate(row):
            if c != '.':
                for column in (x, image.width-1-x):
                    image.putpixel((column, y), int(c, 16))


def shield(size, away):
    image = indexed(size, AWAY if away else HOME)
    if size == 10:
        rows = ('..e.ee.e..', '..deeeed..', '.12222221.', '.279aa972.', '.2aaaaaa2.',
                '.27699672.', '..269962..', '..129921..', '...1881...', '....11....')
        image.frombytes(bytes(int(c, 16) for row in rows for c in row.replace('.', '0')))
        return image
    full = size == 64
    ornament(image, SCROLL if full else MINI_SCROLL, 14 if full else 7)
    top = 18 if full else 9
    border = (1, 2, 3, 4, 6) if full else (1, 2, 4)
    half = size // 2
    width = 23 if full else 12
    radius = 32 if full else 17
    for y in range(top, size):
        row = y - top
        for r in range(width):
            depth = max(0, y - (32 if full else 15))
            distance = math.hypot(r + 0.5 + radius - width, depth)
            inset = min(row, int(radius - distance))
            if distance > radius:
                continue
            for x in (half-1-r, half+r):
                if inset < len(border):
                    color = border[inset]
                    if inset in (2, 3) and full and (x+y in (36,37,38,39) or x+y in (79,80)):
                        color += 1
                    if inset > 1 and row > half:
                        color -= 1
                else:
                    cross = r < (5 if full else 3) or (31 <= y < 41 if full else 15 <= y < 20)
                    band = y - (44 if full else 22)
                    dots = (x+y) % 2 == 0 and (band >= 0 or x%2 == 0)
                    shadow = band >= (4 if full else 2) or (band >= (-3 if full else -2) and dots)
                    color = (10 if cross else 7) - int(shadow) - int(x >= half and cross)
                    if away and cross:
                        color = 9 if shadow else 10
                image.putpixel((x, y), color)
    ornament(image, CROWN if full else MINI_CROWN, 0)
    return image


# Same-screen original lettering in order イ ン グ ラ ン ド, then the formation suffix.
TILES = {
    'po_t': ((32,3,0,23,32,3), (32,89,0,109,32,24), (609,0,0,24,10,43),
             (609,0,10,21,23,43), (609,0,23,19,32,43), (488,31,0,47,8,68), (488,29,8,48,16,66),
             (488,31,16,48,32,68), (32,89,0,109,32,87), (587,6,0,24,32,108),
             (21,134,0,256,10,134), (21,137,10,256,24,137), (21,135,24,256,32,135)),
    'po_n': ((27,58,12,71,18,5), (27,56,18,69,22,3), (27,61,22,67,31,8),
             (27,82,12,95,31,18), (609,1,11,18,19,32), (609,1,19,14,31,32),
             (27,46,12,57,18,49), (27,45,18,58,21,48), (27,47,21,58,31,50), (27,82,12,95,31,62),
             (587,10,11,22,20,76), (587,10,20,23,25,76), (587,10,25,16,31,76)),
    'gmdn_s': ((32,3,0,22,24,0), (32,89,0,109,24,18), (609,1,1,20,9,37),
               (609,1,9,17,24,37), (27,52,1,68,13,56), (27,60,13,68,17,64), (27,54,17,68,24,58),
               (32,89,0,109,24,73), (587,5,0,23,24,93)),
    'mgu_td': ((32,28,0,40,16,22), (32,80,0,92,16,35), (609,15,0,28,16,48),
               (488,41,0,53,16,62), (32,80,0,92,16,75), (587,27,0,37,16,88)),
    'po_s': ((32,104,8,116,24,104), (32,155,8,166,24,117), (609,104,8,115,24,129),
             (488,117,8,129,24,141), (32,155,8,166,24,154), (584,151,8,161,24,166)),
    'pkup_t': ((27,28,3,34,7,2), (27,26,7,34,9,0), (27,26,9,32,10,0), (27,28,10,32,15,2),
               (27,40,3,48,15,7), (609,1,3,11,15,14), (27,20,3,27,9,24), (27,22,9,27,11,26), (27,21,11,27,12,25), (27,20,12,27,15,24),
               (27,40,3,48,15,31), (587,2,3,10,16,39)),
}


def england_label(kind, pieces, badge, remap):
    image = nameplate(kind, pieces, badge, remap)
    if kind == 'po_t':
        # The formation screen offsets the black shadow one pixel behind the charcoal edge.
        pixels = image.load()
        for y in range(image.height):
            for x in range(image.width):
                if pixels[x, y] in (0, 1):
                    pixels[x, y] = int(x > 0 and y > 0 and pixels[x-1, y-1] == 2)
    elif kind == 'po_n':
        image.paste(1, (3, 22, 8, 23))
        for x in (18, 62):
            image.paste(1, (x-1, 14, x, 19))
            image.paste(1, (x-1, 26, x, 31))
            image.putpixel((x, 20), 0)
    elif kind == 'gmdn_s':
        image.paste(1, (56, 1, 57, 6))
        image.paste(1, (45, 9, 46, 13))
        image.paste(1, (63, 15, 64, 17))
    return image


def graphics(directory, england, england_away, shroud_away):
    for team in (england, england_away, shroud_away):
        if team == shroud_away:
            full, small = crest(64), crest(32)
            for image in (full, small):
                image.putpalette(bytes.fromhex(SHROUD_RED))
            tiles, remap = NAME_TILES, None
        else:
            full, small = (shield(size, team == england_away) for size in (64, 32))
            tiles = TILES
            remap = [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 1, 10, 11, 12, 6]
        pickup = Image.new('P', (40, 40))
        pickup.putpalette(small.getpalette())
        pickup.paste(small, (4, 4))
        images = dict(po_e=full, mgu_tu=small, pkup_e=pickup)
        for kind, pieces in tiles.items():
            render = nameplate if team == shroud_away else england_label
            images[kind] = render(kind, pieces, small, remap)
        for kind, image in images.items():
            path = directory / 'team.png'
            image.save(path, bits=4)
            register_png(path, DATA / 'pic2d/team' / kind, f'{kind}{team:08}.png')


NAVY = '070c1c 0b1022 0e1426 11172a 13192e 151d32 171f37 1b233c 1e2740 222c46 28334e 2d3856 34405f 3b4869 435171 506082'
SHIRTS = (
    'fafaff e21c32 a50b27 10182d 1f304b 354665 7287a4 8e9fb9 '
    'a4b3c5 b8c4d6 c9d4e2 d9e1ee e4ebf4 eff3fa f7faff ffffff',
    '052228 093134 0e4240 0d554a 126c59 168967 163455 f7fbff '
    '117452 14915e 1aa868 1bc579 27da88 4be598 69f7a9 abffc0',
    'ffffff f32435 d8122c 080f26 131e39 263553 751127 881126 '
    '9b0b23 b30a23 c91227 da1528 e81b2d f72532 ff3844 ff5760',
    '422018 713320 924118 ac5516 bd6e18 cb8416 16243d f9ffff '
    'bb6417 d7770a e8920d faa714 ffbd18 ffd434 ffe159 fff09d',
)


def set_pixels(data, model, name, pixels):
    texture = model['textures'][name]
    start = model['texData'] + texture['offset']
    assert texture['format'] == 3 and len(pixels) == texture['width'] * texture['height']
    data[start:start+len(pixels)//2] = bytes(a | b << 4 for a, b in zip(pixels[::2], pixels[1::2]))


def outfield(data, model, home):
    start = model['texData'] + model['textures']['uni00']['offset']
    pixels = [p for b in data[start:start+1024] for p in (b & 15, b >> 4)]
    for y in range(32):
        for x in range(64):
            i = 64*y + x
            tone = pixels[i]
            if x < 9 and y < 12 and tone < 14:
                tone = 15 - y//6
            if 7 <= x < 36 and 5 <= y < 24 and tone < 8:
                tone = 8
            if home and 4 < y < 24 and x < 42 and (x + abs(y % 6 - 3)) % 8 == 0:
                tone = max(8, tone-1)
            if 42 <= x <= 44 and y < 22:
                tone = (3, 1, 4)[x-42] if home else 4
            if 6 <= x <= 31 and y < 2:
                tone = 4 if y == 0 or not home else 1
            if 12 <= x <= 19 and y < 6:
                tone = 4 if y < 5 or not home else 1
            pixels[i] = tone
    set_pixels(data, model, 'uni00', pixels)


def uniform(variant):
    keeper, home = variant % 2 == 0, variant <= 2
    path = DATA / f'model/char/ptb/ptb{5102 if keeper else 5101:06}.nsbtx'
    data = bytearray(path.read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    shirt = SHIRTS[variant-1].split()
    if not keeper:
        outfield(data, model, home)
    badge = indexed(16, HOME if home else AWAY)
    badge.paste(shield(10, not home), (0, 5))
    set_pixels(data, model, 'sch00', badge.tobytes())
    socks = shirt[:8] if keeper else [shirt[i] for i in (1, 2, 9, 11, 13, 15, 3, 4)]
    palettes = {'uni00': shirt, 'pants00': NAVY.split(), 'sch00': (HOME if home else AWAY).split(),
                'no00': ['000000'] + (['101a35'] if home or keeper else ['ffffff'])*15,
                'socks00': socks}
    if keeper:
        palettes['uni01'] = shirt[:8]
    for key, palette in palettes.items():
        start = model['palData'] + model['palettes'][key + '_pl']
        # The upper eight arm and leg colours are skin, including the default skin tone.
        assert len(palette) == (8 if key in ('uni01', 'socks00') else 16)
        data[start:start+2*len(palette)] = colors(' '.join(palette))
    register_texture(5400 + variant, data)
    slots = (0,1,2,3,4,5,6,7,10,13,15) if keeper else (6,8,10,12,15,3,4,5,2,1,0)
    return ' '.join(shirt[i] for i in slots)


def install_england(game, wear, england, england_away, shroud_away):
    with tempfile.TemporaryDirectory() as temp:
        graphics(Path(temp), england, england_away, shroud_away)
    install_uniforms(game, wear, 54, uniform)
