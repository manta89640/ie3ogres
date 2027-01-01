"""Typeset the selection team names with the game's own indexed kana."""
from PIL import Image, ImageFilter

from english_kits import LABELS, TILES
from great_valley import DATA, TEAM
from shroud_kit import nameplate, source_label

# チャ / レ / ン / ジャ / ーズ / Ａ / Ｂ
DONORS = (592, 59, 32, 614, 581, 621, 14)
SPANS = {
    'po_t': ((5,37), (5,18), (91,105), (47,77), (71,109), (51,64), (84,101)),
    'po_n': ((8,32), (3,11), (75,89), (29,48), (61,89), (45,53), (75,85)),
    'gmdn_s': ((2,33), (3,13), (91,106), (37,61), (67,98), (47,61), (87,103)),
    'mgu_td': ((22,43), (14,21), (81,90), (40,61), (67,88), (54,64), (78,86)),
    'po_s': ((105,123), (104,111), (156,164), (129,149), (156,177), (141,151), (149,156)),
    'pkup_t': ((1,14), (8,13), (38,45), (15,24), (29,42), (20,26), (39,46)),
    'banner': ((9,27), (7,13), (61,69), (27,42), (48,68), (34,44), (58,65)),
}
INK = dict(zip(LABELS, (15, 15, 14, 15, 15, 4)), banner=10)
LIMITS = dict(zip(LABELS, ((3,129), (2,92), (2,108), (2,116), (98,98), (1,46))), banner=(2,76))


def banner_path(team, side):
    return DATA / 'pic3d/mbd_s' / f'mbd_s{team:03}{side}.png'


def typeset(kind, team, image, side=None):
    tiles = []
    for i in (0, 1, 2, 3, 4, 5 if team == 16 else 6):
        donor = 631 if kind == 'pkup_t' and i == 1 else DONORS[i]
        source = Image.open(banner_path(donor, 'r')) if side else source_label(kind, donor)
        left, right = SPANS[kind][i]
        mask = source.crop((left, 0, right+1, image.height)).point(
            [255 if c == INK[kind] else 0 for c in range(256)], 'L')
        top = {'po_n': 11, 'pkup_t': 3, 'banner': 45}.get(kind, 0)
        if top:
            mask.paste(0, (0, 0, mask.width, top))
        if kind == 'po_n' and i == 3:
            # The following パ reaches under the last column of ャ.
            mask.putpixel((mask.width - 1, 28), 0)
        tiles.append(mask)
    x, width = LIMITS[kind]
    gap = max(1, min(3, (width-sum(t.width for t in tiles))//5))
    strip = Image.new('L', (sum(t.width for t in tiles)+5*gap, image.height))
    pos = 0
    for tile in tiles:
        strip.paste(tile, (pos, 0))
        pos += tile.width + gap
    if strip.width > width:
        strip = strip.resize((width, image.height), Image.Resampling.BOX).point(lambda v: 255 if v >= 116 else 0)
    layer = Image.new('L', image.size)
    layer.paste(strip, (x+(width-strip.width)//2, 0))
    outline = layer.filter(ImageFilter.MaxFilter(5 if kind in LABELS[:3] else 3))
    if kind == 'po_t':
        image.paste(1, (1, 1, image.width+1, image.height+1), outline)
    image.paste(2 if kind == 'po_t' else 1, (0, 0, *image.size), outline)
    image.paste(7 if side == 'l' else INK[kind], (0, 0, *image.size), layer)


def badge(image, team, large=False, strip=False):
    if team == 16:
        rows = ('...##...', '..####..', '.######.', '########', '###..###', '###..###', '###..###',
                '########', '########', '########', '###..###', '###..###', '###..###') if large else (
                    '.###.', '.###.', '##.##', '##.##', '#####', '##.##', '##.##')
    else:
        rows = ('########.', '#########', '###..####', '###..####', '###..####', '#########',
                '########.', '#########', '###..####', '###..####', '###..####', '#########', '########.') if large else (
                    '####.', '##.##', '##.##', '####.', '##.##', '##.##', '####.')
    # The lineup preview overwrites slots 12–14 with its gray and team bar colors.
    index = 9 if strip else 7
    remap = {9: 15, 12: 11} if strip else {7: 6}
    image = image.point([remap.get(c, c) for c in range(256)])
    palette = image.getpalette()
    if strip:
        palette[33:36] = bytes.fromhex('dead52')
    palette[3*index:3*index+3] = bytes.fromhex('bd2900' if team == 16 else '004a8b')
    image.putpalette(palette)
    mask = Image.new('L', image.size)
    x, y = (47, 48) if large else (88, 23) if strip else (24, 23)
    for j, row in enumerate(rows):
        for i, col in enumerate(row):
            if col == '#':
                mask.putpixel((x+i, y+j), 255)
    image.paste(15 if strip else 10, (0, 0, *image.size), mask.filter(ImageFilter.MaxFilter(3)))
    image.paste(index, (0, 0, *image.size), mask)
    return image


def install():
    for team in (16, 17):
        small = badge(source_label('mgu_tu', TEAM), team)
        pickup = Image.new('P', (40, 40))
        pickup.putpalette(small.getpalette())
        pickup.paste(small, (4, 4))
        graphics = {'po_e': badge(source_label('po_e', TEAM), team, large=True), 'mgu_tu': small, 'pkup_e': pickup}
        for kind in LABELS:
            if kind == 'po_s':
                image = source_label(kind, TEAM)
                for y in range(8, 24):
                    image.paste(image.getpixel((199, y)), (97, y, 200, y+1))
                image = badge(image, team, strip=True)
            else:
                image = nameplate(kind, TILES['po_t'][-3:] if kind == 'po_t' else ())
            typeset(kind, team, image)
            graphics[kind] = image
        for kind, image in graphics.items():
            image.save(DATA / 'pic2d/team' / kind / f'{kind}{team:08}.png', bits=4)
        for side in ('l', 'r'):
            image = Image.open(banner_path(team, side)).copy()
            for y in range(46, 58):
                for x in range(1, 79):
                    if image.getpixel((x, y)) in (1, 7, 10):
                        tone = (0, 15, 6, 5) if side == 'l' else (0, 15, 8, 9)
                        image.putpixel((x, y), tone[0 if y < 52 else 1 if y == 52 else 2 if y < 56 else 3])
            typeset('banner', team, image, side)
            image.save(banner_path(team, side), bits=4)


if __name__ == '__main__':
    install()
