"""Build 2025–26 club uniforms and labels from the indexed club emblems."""
from collections import Counter
import re
import struct
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter

from english_clubs import CLUBS, FIRST_TEAM, FIRST_WEAR
from england_kit import TILES, set_pixels
from great_valley import DATA, GameData, colors, register_png
from nitro import nsbmd, nsbtx
from shroud_kit import install_uniforms, nameplate, register_texture, source_label

WHITE, BLACK, NAVY = 'fafafa', '17191e', '102043'
# Shirt, shorts, socks, trim, accent, goalkeeper
KITS = (
    (('164bbd', WHITE, '164bbd', WHITE, '2865d7', 'ff951d'),
     ('76ebc8', BLACK, '76ebc8', BLACK, '53cbb5', 'bd4ecf')),
    (('1143ac', WHITE, 'e4273b', WHITE, '2568d4', '70d13c'),
     (WHITE, '1645aa', WHITE, '1645aa', 'c2c8ce', 'ef762d')),
    ((WHITE, WHITE, WHITE, BLACK, 'ba2033', '43c58c'),
     ('72dc75', NAVY, NAVY, NAVY, '49b567', 'fc8b37')),
    (('d20a30', 'd20a30', 'd20a30', WHITE, 'a4132a', '54de86'),
     ('fff4dc', BLACK, 'fff4dc', BLACK, 'c41830', '4374c5')),
    (('e51b33', WHITE, 'ea1831', WHITE, 'bc102d', 'ffcc36'),
     ('112047', '112047', '112047', 'ef2844', '2956b7', '6ce2ac')),
    (('70b8e9', WHITE, '70b8e9', WHITE, 'f4faff', 'ff8536'),
     (BLACK, BLACK, BLACK, WHITE, 'bfc4cf', 'a8e853')),
)


# Outfield and keeper cuts, then home, home keeper, away and away keeper colours.
PORTRAITS = (
    ((3801, 1502), (
        '101942 152959 193682 194ab4 2662ce 748cb4 bccce9 f2f6ff 9cacd4 deeaff ffffff',
        '261b26 503039 813429 b54a1c ec711c ff9d3a 9c391a e0611a e76c17 ff9425 ffd05a',
        '0c2a33 16454c 237b77 45c3ab 78ecd2 142334 203945 346162 121f31 20344b 355261',
        '201934 32204a 582167 792787 a43ab5 c960d6 652479 9732ab b03fc4 cf5de1 e788ef',
    )),
    ((1902, 2702), (
        '0a143e 10245e 143886 194eb8 3369cb 556c9c 829ac2 9bb1d7 c4d6ed e6eeff ffffff',
        '0c231c 357e34 73ce43 132b22 163126 1a4a27 33872a 79d644 a0f167 d3ffa8 173630',
        '16233e 7789a6 c0cfe2 edf3fc ffffff 0c1d42 11255c 173478 194ab1 275ec8 3775de',
        '24182a 994023 e87432 3a222b 46232c 74362b ab4b25 ef8f37 ffb659 ffde94 392632',
    )),
    ((501, 3202), (
        '1b2130 3b4555 697185 a6b2c4 d4dcea f9fafc 111622 202533 323749 43495c 5a6274',
        '112231 174636 2e8962 4db989 287758 4ec693 102f2a 376653 71cda3 9de7c4 e4fff2',
        '0d2234 143c42 27664a 389448 5ac95c 79e77b 0d192c 162944 1a3450 234359 315969',
        '2b1b27 642b21 c05322 ff912f 9c4320 e16a27 573128 895241 e99a5b ffc773 fff1d2',
    )),
    ((1501, 4002), (
        '3c091e 7d1029 a00d2d d31032 f3434b a00825 610c25 965563 d4979b f4d6d4 fffaf3',
        '0d2530 1e684e 2dac69 60de8e 0c1d28 142f36 1c403b 24594c 337664 215043 36745c',
        '291a22 aa9b87 e3d8c1 fff4de cb1635 97102a 660a20 251c25 352731 473338 63494c',
        '101c3d 1d3571 295599 427fd3 080e22 1a2947 203764 285594 477bbc 2d4972 446592',
    )),
    ((4101, 4102), (
        '510c23 8c112d e31b36 360d22 961426 99162b c9162b ed2137 9da6ba d4dce8 fffdf9',
        '23182a a55914 af6918 e9a31e ffc030 916323 ce8422 a76614 e69a19 ffc72f ffe27b',
        '540f28 972139 df3049 081022 152545 172b52 1b396d 234c98 101a3c 142653 213e7c',
        '0d222b 133b40 16474b 226560 368778 419780 52aa88 207963 41b48e 6ce2ac aaf6cd',
    )),
    ((4801, 1902), (
        '152d53 7594b1 deeaf3 ffffff 78a1c5 284571 36658c 467dae 549ace 67afe3 82c5f1',
        '2d1a24 8f391a e65c1c ff8c38 ffab5e 361f27 422530 603b32 79482b 97532d bb6329',
        '080e19 424858 596374 757b89 aab1b9 10131c 131723 1c202b 222834 292f3d 343b4b',
        '17212c 41652b 76ad38 a9e853 cafa6c 141826 18273a 213a43 325750 457361 589366',
    )),
)


BADGES = (
    ('Eastleigh', '252678 ffffff'),
    ('Portsmouth', '293f9c ffffff e4e1f3'),
    ('Fulham', '000000 ffffff cc0000'),
    ('Liverpool', '00957e ffffff d10019 630b0d f39b40 006357'),
    ('Arsenal', '9c824a db0007 ef0107 ffffff 023474 e4d2ac'),
    ('Manchester_City', '00285e ffffff 6caddf ffc758 d4a11e ee3124'),
    ('Southampton', '000000 ffffff d71921 ffc20e 22b24c 00aeef'),
)


def ds_color(rgb):
    return tuple(round(round(value*31/255)*255/31) for value in rgb)


def distance(a, b):
    red, green, blue = (x-y for x, y in zip(a, b))
    return 3*red*red + 4*green*green + 2*blue*blue


def fit_palette(histogram, anchors, count):
    palette = list(dict.fromkeys(ds_color(bytes.fromhex(value)) for value in anchors.split()))
    fixed = len(palette)
    error = {c: min(distance(c, p) for p in palette) for c in histogram}
    while len(palette) < count:
        color = max(histogram, key=lambda c: histogram[c]*error[c])
        if not error[color]:
            break
        palette.append(color)
        for c in histogram:
            error[c] = min(error[c], distance(c, color))

    for _ in range(12):
        groups = [[] for p in palette]
        for c in histogram:
            groups[min(range(len(palette)), key=lambda i: distance(c, palette[i]))].append(c)
        refined = palette[:fixed]
        for group in groups[fixed:]:
            if group:
                weight = sum(histogram[c] for c in group)
                refined.append(ds_color(sum(c[k]*histogram[c] for c in group)/weight for k in range(3)))
        if refined == palette:
            break
        palette = refined
    return palette


def sample_crest(source, bounds, filename):
    # Preserve narrow strokes against broad fills, particularly the cannon's white spokes.
    coverage = source.getchannel('A').resize(bounds, Image.Resampling.BICUBIC)
    if filename in ('Liverpool', 'Manchester_City', 'Arsenal'):
        if filename == 'Arsenal':
            strength = source.getchannel('G').point(lambda v: 75 + max(0, v-145)*180//110)
        else:
            strength = source.convert('L').point(lambda v: 255 - v*115//255)
        source.putalpha(ImageChops.multiply(source.getchannel('A'), strength))
    crest = source.resize(bounds, Image.Resampling.LANCZOS).convert('RGB')
    if max(bounds) >= 32:
        backdrop = Image.new('RGB', bounds, (39, 58, 91))
        crest = Image.composite(crest, backdrop, coverage)
    return [ds_color(c) if a >= 90 else None for c, a in zip(crest.get_flattened_data(), coverage.tobytes())]


def indexed(club, size, count=15):
    filename, anchors = BADGES[club]
    with Image.open(Path(__file__).with_suffix('') / (filename+'.png')) as source:
        scale = size/max(source.size)
        bounds = tuple(2*round(dim*scale/2) for dim in source.size)
        visible = sample_crest(source, bounds, filename)
    histogram = Counter(c for c in visible if c is not None)
    palette = fit_palette(histogram, anchors, count)
    lookup = {c: 1+min(range(len(palette)), key=lambda i: distance(c, palette[i])) for c in histogram}
    image = Image.new('P', (size, size))
    image.putpalette((b'\xff\x00\xde' + b''.join(bytes(c) for c in palette)).ljust(48, b'\0'))
    pixels = bytes(lookup.get(c, 0) for c in visible)
    image.paste(Image.frombytes('P', bounds, pixels), ((size-bounds[0])//2, (size-bounds[1])//2))
    return image


# Inclusive columns from the six existing team-name sheets, in screen order.
LABELS = ('po_t', 'po_n', 'gmdn_s', 'mgu_td', 'po_s', 'pkup_t')
SOUTHAMPTON = 'サウサンプトン'
GLYPHS = {
    'ケ': (639, (16,31), (12,22), (13,23), (17,26), (118,125), (9,15)),
    'Ｋ': (51, (88,104), (69,80), (77,92), (75,84), (145,154), (36,42)),
    'Ａ': (621, (51,64), (45,53), (47,61), (54,64), (141,151), (20,26)),
    '・': (621, (68,71), (58,60), (65,66), (68,69), (153,154), (28,29)),
    'Ｇ': (644, (90,102), (72,78), (84,94), (83,90), (166,173), (34,39)),
    'Ｍ': (649, (12,30), (15,27), (16,34), (37,47), (124,134), (6,14)),
    'Ｉ': (656, (93,95), (71,74), (87,89), (81,82), (165,166), (36,37)),
    'ズ': (604, (89,106), (75,90), (85,100), (79,88), (148,156), (37,44)),
    'ゴ': (630, (4,20), (3,15), (4,16), (14,24), (116,124), (36,44)),
    'アナザー': (613, (5,74), (3,49), (2,58), (16,63), (105,147), (1,24)),
    'ヴァリー': (668, (68,131), (50,93), (60,109), (60,110), (148,192), (27,46)),
    'サ': (650, (33,49), (24,35), (31,47), (38,48), (129,139), (19,26)),
    'ウ': (527, (5,19), (7,17), (5,18), (20,29), (105,112), (1,6)),
    'イ': (32, (5,19), (4,18), (5,19), (29,38), (105,114), (2,9)),
    'ー': (51, (39,54), (36,43), (39,50), (48,57), (118,127), (16,21)),
    'ス': (539, (28,44), (26,38), (30,45), (41,50), (118,126), (11,17)),
    'ト': (57, (26,36), (16,23), (17,26), (31,37), (118,124), (7,11)),
    'リ': (57, (7,19), (3,12), (3,14), (19,27), (106,114), (1,5)),
    'ホ': (662, (49,67), (38,49), (44,59), (49,60), (138,149), (25,32)),
    'ツ': (662, (108,119), (84,93), (93,104), (91,100), (174,183), (41,46)),
    'マ': (539, (6,22), (8,21), (9,24), (27,36), (105,114), (1,7)),
    'フ': (591, (5,18), (3,13), (2,14), (15,24), (105,113), (1,6)),
    'ラ': (623, (6,19), (7,16), (7,17), (17,26), (112,121), (11,18)),
    'ム': (51, (62,78), (48,61), (56,71), (61,70), (131,140), (25,32)),
    'ヴァ': (668, (68,97), (50,73), (60,87), (60,84), (148,168), (27,37)),
    'プ': (47, (3,17), (4,17), (5,19), (24,33), (105,114), (1,7)),
    'ル': (54, (24,42), (20,33), (23,39), (36,45), (118,127), (10,16)),
    'ア': (568, (5,19), (5,16), (3,21), (25,34), (114,123), (1,7)),
    'セ': (653, (6,21), (3,13), (2,17), (20,29), (113,122), (1,7)),
    'ナ': (505, (24,38), (17,27), (19,33), (34,43), (117,125), (18,26)),
    'ン': (32, (91,105), (75,89), (91,106), (81,90), (156,164), (38,45)),
    'シ': (32, (49,63), (39,53), (49,64), (55,64), (131,139), (20,27)),
    'テ': (636, (69,83), (54,65), (64,76), (63,71), (150,158), (28,33)),
    'ィ': (636, (81,92), (68,73), (77,84), (75,81), (160,166), (23,27)),
}
PICKUP = {'ゴ': 643, 'サ': 660, 'ホ': 61, 'ツ': 577, 'ラ': 488, 'セ': 636, 'ナ': 623, 'ィ': 50}


def glyph(kind, char):
    index = LABELS.index(kind)
    if char == 'ゲ':
        base = glyph(kind, 'ケ')
        marks = glyph(kind, 'ゴ')
        width, top, bottom = ((7, 3, 8), (5, 14, 17), (6, 3, 6), (5, 3, 5), (4, 11, 13), (3, 4, 6))[index]
        mask = Image.new('L', (base.width+1, base.height))
        mask.paste(base)
        mask.paste(marks.crop((marks.width-width, top, marks.width, bottom)), (mask.width-width, top))
        return mask
    if char == 'ヴ':
        base = glyph(kind, 'ヴァ')
        width, cutoff = ((19, 9), (14, 0), (18, 0), (15, 0), (13, 0), (10, 8))[index]
        mask = base.crop((0, 0, width, base.height))
        if cutoff:
            mask.paste(0, (width-3, cutoff, width, mask.height))
        return mask
    if char == 'ポ':
        # No stock label has ポ. Combine ホ with the handakuten from プ.
        base = glyph(kind, 'ホ')
        ring = glyph(kind, 'プ').crop(((10, 11, 10, 7, 7, 4)[index], 0, (15, 14, 15, 10, 10, 7)[index],
                                      (8, 17, 8, 6, 14, 7)[index]))
        result = Image.new('L', (base.width+ring.width//2, base.height))
        result.paste(base)
        result.paste(ring, (result.width-ring.width, 0), ring)
        return result
    donor, *spans = GLYPHS[char]
    left, right = spans[index]
    if kind == 'pkup_t':
        donor = PICKUP.get(char, donor)
    source = source_label(kind, donor)
    ink = (15, 15, 14, 15, 15, 4)[index]
    mask = source.crop((left, 0, right+1, source.height)).point([255 if c == ink else 0 for c in range(256)], 'L')
    if kind == 'po_n' and char in 'ＫＡ・ＧＭＩ':
        mask.paste(0, (0, 0, mask.width, 11))
    if kind == 'pkup_t':
        mask.paste(0, (0, 0, mask.width, 3))
    if kind == 'po_t':
        # テ and ィ overlap by three columns on the donor sheet.
        if char == 'テ':
            mask.paste(0, (12, 13, 15, mask.height))
        elif char == 'ィ':
            mask.paste(0, (0, 0, 3, 13))
    if kind == 'pkup_t' and char == 'テ':
        mask.paste(0, (5, 10, 6, 14))
    if char == 'ゴ':
        # The second dakuten shares columns with the following small ッ.
        right, top = ((15, 11), (12, 20), (11, 8), (9, 6), (7, 13), (6, 7))[index]
        mask.paste(0, (right, top, mask.width, mask.height))
    if char.startswith('ヴァ') and kind == 'pkup_t':
        # The pickup donor joins the first mark to ウ. Use the separated pair from グ.
        marks = source.crop((5, 3, 8, 5)).point([255 if c == ink else 0 for c in range(256)], 'L')
        mask.paste(0, (5, 4, 9, 6))
        mask.paste(marks, (7, 3))
    if char.startswith('ヴァ') and kind == 'po_s':
        marks = glyph('mgu_td', char).crop((12, 3, 15, 6))
        mask.paste(0, (9, 11, 12, 13))
        mask.paste(marks, (10, 10))
    return mask


def lettering(image, name, kind):
    index = LABELS.index(kind)
    tokens = re.findall('ヴァ|.', name) if isinstance(name, str) else name
    slots = [glyph(kind, token) for token in tokens]
    left, width = ((3,126), (2,92), (2,108), (2,116), (101,94), (1,46))[index]
    gap = min((5,4,4,3,3,2)[index], max(1, (width-sum(tile.width for tile in slots))//(len(slots)-1)))
    run = Image.new('L', (sum(tile.width for tile in slots)+gap*(len(slots)-1), image.height))
    x = 0
    for tile in slots:
        run.paste(tile, (x, 0))
        x += tile.width+gap
    if run.width > width:
        run = run.resize((width, run.height), Image.Resampling.BOX).point(lambda v: 255 if v >= 115 else 0)
    layer = Image.new('L', image.size)
    layer.paste(run, (left+(width-run.width)//2, 0))
    outline = layer.filter(ImageFilter.MaxFilter((5,5,5,3,3,3)[index]))
    if kind == 'po_t':
        image.paste(1, (1, 1, image.width+1, image.height+1), outline)
    image.paste(2 if kind == 'po_t' else 1, (0, 0, *image.size), outline)
    image.paste((15,15,14,15,15,4)[index], (0, 0, *image.size), layer)


def club_label(kind, club, name):
    if kind == 'po_s':
        badge = indexed(club, 32, 11)
        image = nameplate(kind, (), badge, [0, *range(2, 13), 1, 1, 1, 1])
    else:
        image = nameplate(kind, TILES['po_t'][-3:] if kind == 'po_t' else ())
    lettering(image, name, kind)
    return image


def graphics(temp, team, name):
    club = team-FIRST_TEAM
    full = indexed(club, 64)
    small = indexed(club, 32)
    pickup = Image.new('P', (40, 40))
    pickup.putpalette(small.getpalette())
    pickup.paste(small, (4, 4))
    images = dict(po_e=full, mgu_tu=small, pkup_e=pickup)
    for kind in LABELS:
        images[kind] = club_label(kind, club, name)
    for kind, image in images.items():
        path = temp / 'team.png'
        image.save(path, bits=4)
        register_png(path, DATA / 'pic2d/team' / kind, f'{kind}{team:08}.png')


def ramp(color, levels):
    rgb = bytes.fromhex(color)
    return [bytes(max(0, min(255, round(v*light + (light-1)*20))) for v in rgb).hex() for light in levels]


def shirt_pattern(club, away, x, y, tone):
    # Indices 0–3 shade the trim, 4–5 the second detail and 6–15 the main cloth.
    if x >= 43:
        if tone < 6:
            return tone-2
        if club == 4 and not away:
            return (tone-6)*4//10
        if 2 <= club <= 4 and x in (49, 51, 53):
            return (tone-6)*4//10
        return tone
    trim = (tone-6)*4//10
    accent = 4 + int(tone >= 12)
    if club == 5 and not away:
        if abs(y-18-(x-20)*0.78) <= 3.3:
            return trim
        return tone
    if x < 5 and y <= 7-x:
        return trim
    if 12 <= x <= 26 and y < 3 and 2 <= club <= 4:
        return trim if y != 1 else tone
    if club == 0:
        if not away and x%4 == 1:
            return min(15, tone+1)
        if away and (y == 18-x//3 or x == 0 and 11 < y < 25 or y == 23 and x < 4):
            return max(6, tone-2)
    if club == 1:
        if away and x < 15 and 14 <= y+x//2 <= 19:
            return accent if y+x//2 < 17 else trim
        if not away and (y+x//3)%6 < 2 and (x+y)%2:
            return min(15, tone+2)
    if club in (2, 3) and 12 <= x <= 26:
        if abs(x-19) < (3 if club == 3 and away else 1):
            return accent if club == 3 and away else trim
    if club == 4 and away and (x+y//2+(3 if y%9 < 4 else 0))%8 < 3:
        return accent
    if club == 5 and away and x < 7 and y < 9-x//2:
        return trim if y == 8-x//2 else 6
    return tone


def stock_pixels(stock, key):
    tex = stock['textures'][key]
    start = stock['texData'] + tex['offset']
    size = tex['width'] * tex['height'] // 2
    return [pixel for b in stock['data'][start:start+size] for pixel in (b & 15, b >> 4)]


def uniform(club, variant):
    away, keeper = variant > 2, variant%2 == 0
    main, shorts, socks, trim, accent, goalie = KITS[club][away]
    if keeper:
        main = shorts = socks = goalie
        trim, accent = BLACK, WHITE
    number = BLACK if sum(bytes.fromhex(main)) > 490 else WHITE
    cloth = (.58, .64, .70, .76, .81, .86, .91, .96, 1, 1.06)
    detail = ramp(trim, (.62, .77, .9, 1))
    shirt = detail + ramp(accent, (.72, 1)) + ramp(main, cloth)
    folder = DATA / 'model/char/ptb'
    data = bytearray((folder / f'ptb00510{1+keeper}.nsbtx').read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    raw = (folder / f'ptb00240{1+keeper}.nsbtx').read_bytes()
    stock = nsbtx.read_tex0(raw, nsbtx.find_tex0(raw))
    for key in ('pants00', 'socks00'):
        set_pixels(data, model, key, stock_pixels(stock, key))
    pixels = stock_pixels(stock, 'uni00')
    if not keeper:
        original = pixels.copy()
        for i, tone in enumerate(original):
            x, y = i%64, i//64
            if club == 5 and not away and x < 43:
                # Invert the unfolded shirt coordinates to keep the original shadows.
                distance = abs(x-20)
                column = distance/1.12 if distance <= 14 else 12+(distance-14)*2
                tone = original[y*64+round(column)]
            pixels[i] = shirt_pattern(club, away, x, y, tone)
    set_pixels(data, model, 'uni00', pixels)
    crest = indexed(club, 10)
    badge = Image.new('P', (16, 16))
    badge.paste(crest, (0, 5))
    set_pixels(data, model, 'sch00', badge.tobytes())
    palettes = {'uni00': shirt, 'pants00': detail + ramp(shorts, (.4, .5, *cloth)),
                'no00': ['000000'] + [number]*15,
                'socks00': detail[1:] + ramp(socks, (.67, .75, .84, .94, 1)),
                'sch00': bytes(crest.getpalette()).hex(' ', 3).split()}
    if keeper:
        palettes['uni01'] = ramp(main, cloth[::2]) + [main, BLACK, WHITE]
    for key, palette in palettes.items():
        start = model['palData'] + model['palettes'][key + '_pl']
        assert len(palette) == (8 if key in ('uni01', 'socks00') else 16)
        data[start:start+2*len(palette)] = colors(' '.join(palette))
    register_texture((55+club)*100 + variant, data)
    return PORTRAITS[club][1][variant-1]


def sash_models():
    # The normal shirt mirrors both sides. Unfold the front across the middle of the texture.
    for prefix in ('pbb', 'psb'):
        folder = DATA / 'model/char' / prefix
        manifest = folder / 'pack.json'
        contents = manifest.read_text()
        for path in sorted(folder.glob(prefix+'00*.nsbmd')):
            data = bytearray(path.read_bytes())
            model = nsbmd.parse(bytes(data))['models'][0]
            for draw in nsbmd.run_sbc(model)[2]:
                if model['materials'][draw['material']]['texture'] != 'uni00':
                    continue
                stream = model['shapes'][draw['shape']]['dl']
                start = data.index(stream)
                tagged = bytearray(stream)
                pos = 0
                while pos < len(stream):
                    ops = stream[pos:pos+4]
                    pos += 4
                    for op in ops:
                        if op == 0x22:
                            struct.pack_into('<h', tagged, pos, pos)
                        pos += nsbmd.GX_ARGS[op]*4
                for triangle in nsbmd.run_display_list(tagged, model['posScale'], draw['slot']):
                    for vertex, uv, *_ in triangle:
                        offset = round(uv[0]*16)
                        u, = struct.unpack_from('<h', stream, offset)
                        if u < 42*16:
                            distance = min(20*16, round(abs(u)*1.12), round((41*16-u)*0.85))
                            value = 20*16 + (distance if vertex[0] >= 0 else -distance)
                            struct.pack_into('<h', data, start+offset, value)
            name = prefix + '60' + path.name[5:]
            (folder / name).write_bytes(data)
            if name not in contents:
                before = '        {"code": 900000,'
                assert before in contents
                entry = '        {"code": %d, "file": "%s"},\n' % (int(name[3:9]), name)
                contents = contents.replace(before, entry + before)
        manifest.write_text(contents)


def install():
    sash_models()
    game = GameData()
    with tempfile.TemporaryDirectory() as temp:
        for i, (name, _, _) in enumerate(CLUBS):
            graphics(Path(temp), FIRST_TEAM+i, name)
            install_uniforms(game, FIRST_WEAR+4*i, 55+i, lambda variant: uniform(i, variant),
                             portrait_sources=PORTRAITS[i][0])

        graphics(Path(temp), 679, SOUTHAMPTON)
    wear = game.doc('wearset.json')['entries']
    wear[FIRST_WEAR+20]['param8'] = 60
    game.save_simple('wearset.json', wear)


if __name__ == '__main__':
    install()
