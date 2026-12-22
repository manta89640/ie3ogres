"""Build 2025–26 club uniforms and labels from the indexed club emblems."""
from collections import Counter
import re
import struct
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter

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


BADGES = (
    ('Eastleigh', '252678 ffffff'),
    ('Portsmouth', '293f9c ffffff e4e1f3'),
    ('Fulham', '000000 ffffff cc0000'),
    ('Liverpool', '00957e ffffff d10019 630b0d f39b40'),
    ('Arsenal', '9c824a db0007 ef0107 ffffff 023474'),
    ('Manchester_City', '00285e ffffff 6caddf ffc758 d4a11e ee3124'),
    ('Southampton', '000000 ffffff d71921 ffc20e 22b24c 00aeef'),
)


def indexed(club, size, count=15):
    filename, anchors = BADGES[club]
    with Image.open(Path(__file__).with_suffix('') / (filename+'.png')) as source:
        source.thumbnail((size, size), Image.Resampling.LANCZOS)
        square = Image.new('RGBA', (size, size))
        square.paste(source, ((size-source.width)//2, (size-source.height)//2))
    mask = square.getchannel('A').point(lambda a: 255 if a >= 112 else 0)
    rgb = square.convert('RGB').filter(ImageFilter.UnsharpMask(.65, 75, 3))
    # Keep identity colours even when details such as City's red rose cover very few pixels.
    palette = [tuple(bytes.fromhex(c)) for c in anchors.split()]
    pixels = list(rgb.get_flattened_data())
    visible = Counter(c for c, a in zip(pixels, mask.tobytes()) if a)
    while len(palette) < count:
        nearest = {color: min(range(len(palette)), key=lambda i: distance(color, palette[i])) for color in visible}
        errors = {c: visible[c]*distance(c, palette[nearest[c]]) for c in visible}
        if max(errors.values()) == 0:
            break
        groups = [sum(errors[c] for c in visible if nearest[c] == i) for i in range(len(palette))]
        group = groups.index(max(groups))
        members = [c for c in visible if nearest[c] == group]
        palette.append(tuple(round(sum(c[k]*errors[c] for c in members)/groups[group]) for k in range(3)))
    result = Image.new('P', square.size)
    result.putpalette((b'\xff\x00\xde' + b''.join(bytes(c) for c in palette)).ljust(48, b'\0'))
    indices = {c: 1+min(range(len(palette)), key=lambda i: distance(c, palette[i])) for c in visible}
    result.frombytes(bytes(indices[c] if a else 0 for c, a in zip(pixels, mask.tobytes())))
    return result


def distance(a, b):
    return sum((x-y)**2 for x, y in zip(a, b))


# Inclusive columns from the six existing team-name sheets, in screen order.
LABELS = ('po_t', 'po_n', 'gmdn_s', 'mgu_td', 'po_s', 'pkup_t')
GLYPHS = {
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
PICKUP = {'ホ': 61, 'ツ': 577, 'ラ': 488, 'セ': 636, 'ナ': 623, 'ィ': 50}


def glyph(kind, char):
    index = LABELS.index(kind)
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
    if kind == 'pkup_t':
        mask.paste(0, (0, 0, mask.width, 3))
    if kind == 'po_t' and char == 'ィ':
        mask.paste(0, (0, 0, 3, 13))
    if kind == 'pkup_t' and char == 'テ':
        mask.paste(0, (5, 10, 6, 14))
    if char == 'ヴァ' and kind == 'pkup_t':
        # The pickup donor joins the first mark to ウ. Use the separated pair from グ.
        marks = source.crop((5, 3, 8, 5)).point([255 if c == ink else 0 for c in range(256)], 'L')
        mask.paste(0, (5, 4, 9, 6))
        mask.paste(marks, (7, 3))
    if char == 'ヴァ' and kind == 'po_s':
        marks = glyph('mgu_td', char).crop((12, 3, 15, 6))
        mask.paste(0, (9, 11, 12, 13))
        mask.paste(marks, (10, 10))
    return mask


def lettering(image, name, kind):
    index = LABELS.index(kind)
    slots = [glyph(kind, token) for token in re.findall('ヴァ|.', name)]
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


def graphics(temp, team, name):
    club = team-FIRST_TEAM
    full = indexed(club, 64)
    small = indexed(club, 32)
    pickup = Image.new('P', (40, 40))
    pickup.putpalette(small.getpalette())
    pickup.paste(small, (4, 4))
    images = dict(po_e=full, mgu_tu=small, pkup_e=pickup)
    for kind in LABELS:
        if kind == 'po_s':
            badge = indexed(club, 32, 11)
            image = nameplate(kind, (), badge, [0, *range(2, 13), 1, 1, 1, 1])
        elif not name:
            image = source_label(kind, 668)
        else:
            image = nameplate(kind, TILES['po_t'][-3:] if kind == 'po_t' else ())
        if name:
            lettering(image, name, kind)
        elif kind == 'po_s':
            label = source_label(kind, 668).crop((100, 8, 200, 24))
            image.paste(label, (100, 8), label.point([255 if c in (1, 15) else 0 for c in range(256)], 'L'))
        images[kind] = image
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
    return ' '.join(shirt[i] for i in (6, 8, 10, 12, 15, 0, 1, 2, 4, 5, 3))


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
            install_uniforms(game, FIRST_WEAR+4*i, 55+i, lambda variant: uniform(i, variant))

        graphics(Path(temp), 679, None)
    wear = game.doc('wearset.json')['entries']
    wear[FIRST_WEAR+20]['param8'] = 60
    game.save_simple('wearset.json', wear)


if __name__ == '__main__':
    install()
