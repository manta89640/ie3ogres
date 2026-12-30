"""Mirror-world character materials, team badges and uniforms."""
import struct
import zlib

from PIL import Image

from ghost_valley import ramp, set_colors, word
from great_valley import DATA, register_png
from kagami import COPIES, KIT, NAME, TEAM, WEAR
from mirror_leo import register, write
from nitro import nsbtx
from shroud_kit import install_uniforms
from team_kit import team_graphics, team_uniform

DYES = {
    'ruby': '311820 522329 78352b 9b4e35 c47248 e3a36b',
    'ice': '182334 25384b 39566a 567686 7c9aa4 b1c6c1',
    'gold': '39232a 6a4022 9b6531 c78a41 e6b358 ffe198',
    'ink': '16151e 24202d 333042 484658 625d72 8f8893',
    'rose': '3b222c 5a353d 7b4951 995e60 bb8180 dfaaa0',
    'jade': '1a242b 253939 364f48 536b5a 7b9072 a4b590',
    'iris': '271e2a 3a2a3b 543c52 735367 946d81 ba95a0',
    'pearl': '362829 58423a 83614b a8886b c4a47f e1cc9d',
    'sky': '191a2b 292c48 394469 50658c 748cb0 a1b7ce',
}
# Each material maps to portrait, mini sprite, head, face, then their secondary palettes.
MATERIALS = {
    3901: [('ink', '1234', '234', '', '', '01234567', ''), ('sky', '', '', '6789abcdef', '')],
    3784: [('ink', '23456', 'abc', '89abcde', 'ab'), ('pearl', '789af', '456', '1234567f', '')],
    2795: [('gold', '12345', 'abc', '*', ''), ('ruby', '6789', '', '', '689abcdef')],
    2570: [('ice', '1234567', '456abc', '123456789abcdef', ''), ('iris', '89', '7', '', '8e')],
    2794: [('sky', '123456', 'abc', '123456789abc', '04'), ('ice', '89a', '', 'def', '')],
    3630: [('pearl', '456', '23456', '69acdefb87', ''),
           ('rose', '9ab', 'abc', '012345', '')],
    3672: [('rose', '456789ab', 'abc', '*', '')],
    3685: [('ink', '123', 'abc', '123456789abcdef', '89ab'),
           ('ruby', '456789', '23456', '', '', '', '123456789abcdef')],
    3617: [('ice', '1243', '56', '', '01', '0123456', '')],
    3682: [('ruby', '12345', 'abc', '23456789abcdef', ''), ('ruby', '89a', '456', '', '')],
    3629: [('ice', '349fb', 'abc', '123456789abf', '')],
    3648: [('sky', '12567', 'abc', '789abcdef', ''), ('pearl', '9abc', '', '123456', 'd')],
    2671: [('iris', '9bcdef', 'abc', '*', '56')],
    3867: [('ruby', '123456', '34512', '', 'ef', '*', ''), ('ink', '8abcd', 'abc', '*', 'cd')],
    3848: [('jade', '123456', 'abc', '*', '012'), ('gold', '789a', '2345', '', '', '', '456789abcdef')],
}


def shades(unit, material, palette=None):
    result = {}
    for dye, *slots in MATERIALS[unit]:
        if material >= len(slots) or not slots[material]:
            continue
        indices = slots[material].replace('*', '0123456789abcdef')
        if palette:
            indices = ''.join(sorted(indices, key=lambda i: sum(nsbtx.bgr555(palette[int(i, 16)])[:3])))
        colors = DYES[dye].split()
        if len(indices) < 5:
            colors = colors[1:5] if len(indices) > 1 else colors[3:4]
        result.update(ramp(indices, colors))
    if unit == 3848 and material == 5:
        result[15] = bytes.fromhex('fffbe0')
    return result


def details(face, unit):
    def pattern(left, top, *rows):
        for y, row in enumerate(rows, top):
            for x, index in enumerate(row, left):
                if index != '.':
                    assert face.getpixel((x, y)), (unit, x, y)
                    face.putpixel((x, y), int(index, 16))

    def remap(rect, old, new):
        indices = list(range(256))
        for a, b in zip(old, new, strict=True):
            indices[int(a, 16)] = int(b, 16)
        face.paste(face.crop(rect).point(indices), rect)

    if unit == 3901:
        pattern(27, 5, '...bb...', '..beeb..', '.be99eb.', 'be9999eb', '.be99eb.', '..beeb..', '...bb...')
    elif unit == 3784:
        set_colors(face, ramp('789af', '65514b 967055 c59168 f3dfd4 ffe6c9'.split()))
        remap((0, 0, 64, 36), 'a', '9')
        remap((24, 43, 44, 52), '37', '2b')
        remap((35, 32, 48, 39), '7', '3')
        pattern(21, 40, '89...', '.89..', '..89.', '...89')
        pattern(38, 40, '...89', '..89.', '.89..', '89...')
    elif unit == 2795:
        set_colors(face, {8: bytes.fromhex('945146'), 9: bytes.fromhex('bf7553')})
        pattern(29, 25, '...1...', '..151..', '.15431.', '154e321', '.14321.', '..121..', '...1...')
    elif unit == 2570:
        remap((17, 31, 47, 44), '394', '258')
        pattern(22, 41, '...345', '.456..', '567...')
        pattern(36, 41, '543...', '..654.', '...765')
    elif unit == 2794:
        pattern(19, 15, '.....a9', '...aa98', '..a998.', '.a988..', 'a98....', '98.....')
    elif unit == 3630:
        set_colors(face, {10: bytes.fromhex('ac646a'), 11: bytes.fromhex('f6b4a1')})
        remap((31, 4, 58, 18), 'a', '9')
        pattern(28, 16, '...1...', '..1b1..', '.1baa1.', '1baaa91', '.1a991.', '..191..', '...1...')
    elif unit == 3672:
        set_colors(face, {12: bytes.fromhex('fff3da')})
        remap((0, 0, 64, 30), 'c', 'b')
        remap((22, 32, 28, 37), 'b', 'c')
        remap((36, 32, 42, 37), 'b', 'c')
        pattern(27, 21, '4..4..4..4', '.44....44.', '.44....44.', '4..4..4..4')
    elif unit == 3685:
        set_colors(face, {9: bytes.fromhex('ffe3bc')})
        remap((20, 37, 27, 39), '68', '99')
        remap((36, 37, 42, 39), '68', '99')
        pattern(29, 26, '..2..', '.292.', '29652', '.252.', '..2..')
    elif unit == 3617:
        pattern(27, 21, '...66.66...', '..6bc6cb6..', '.6bc676cb6.', '6bc67476cb6',
                '.6cb676bc6.', '..6cb6bc6..', '...66.66...')
    elif unit == 3682:
        set_colors(face, {4: bytes.fromhex('87412e'), 5: bytes.fromhex('aa5938'),
                          8: bytes.fromhex('60182a'), 9: bytes.fromhex('943131'), 10: bytes.fromhex('b84c37')})
        pattern(30, 29, '..1..', '.1f1.', '1fe61', '.161.', '..1..')
        remap((22, 37, 28, 39), '4', '6')
        remap((36, 37, 42, 39), '4', '6')
    elif unit == 3629:
        set_colors(face, {15: bytes.fromhex('80c9d3'), 11: bytes.fromhex('eaffff')})
        remap((0, 0, 64, 64), '9f', '8e')
        remap((0, 0, 64, 34), '12345', '349ff')
        for left, right in ((0, 16), (48, 64)):
            remap((left, 34, right, 39), '12345', '349ff')
        remap((20, 34, 44, 43), '34', '22')
        pattern(17, 9, '...b...', '..bb...', '..b....', 'bbbbb..', '..b....', '..b....')
        pattern(41, 9, '...b...', '..bb...', '..b....', 'bbbbb..', '..b....', '..b....')
    elif unit == 3648:
        set_colors(face, {7: bytes.fromhex('558ade')})
        pattern(28, 11, '..1..1..', '.121121.', '12bccb21', '.12bb21.', '..1221..', '...11...')
    elif unit == 2671:
        pattern(29, 18, '...8...', '..878..', '.87a68.', '87a7668', '.87668.', '..868..', '...8...')
    elif unit == 3867:
        set_colors(face, {1: bytes.fromhex('291010')})
        set_colors(face, ramp('abcd', '394052 545971 93a2b9 c4cddd'.split()))
        pattern(28, 12, '...1...', '..1d1..', '.1de61.', '1de6541', '.16541.', '..141..', '...1...')
    elif unit == 3848:
        pattern(19, 33, '.f..', 'fff.', '.f..')
        pattern(40, 33, '..f.', '.fff', '..f.')


def portraits(temp):
    folder = DATA/'spr/char'
    header, body = folder/'pph.pkh', folder/'pph.pkb'
    records = {row[0]: row for row in struct.iter_unpack('<4I', header.read_bytes())}
    data = bytearray(body.read_bytes())
    for unit, clone in COPIES.items():
        faces = DATA/'face2d/fac'
        face = Image.open(faces/f'fac{unit:06}00.png')
        set_colors(face, shades(unit, 0))
        details(face, unit)
        face.save(temp/'face.png', bits=4)
        register_png(temp/'face.png', faces, f'fac{clone:06}00.png')
        icons = DATA/'pic3d/ih'
        icon = Image.open(icons/f'ih{unit:04}.png')
        changes = shades(unit, 1)
        set_colors(icon, changes)
        path = icons/f'ih{clone}.png'
        icon.save(path, bits=4)
        register(icons, clone, path.name)
        key = zlib.crc32(f'pph{clone}.plt'.encode())
        if key not in records:
            records[key] = (key, len(data), 32, 0)
            data.extend(bytes(32))
        start = records[key][1]
        source = records[zlib.crc32(f'pph{unit:04}.plt'.encode())][1]
        data[start:start+32] = data[source:source+32]
        for index, color in changes.items():
            struct.pack_into('<H', data, start+2*index, word(color))
    write(body, data)
    write(header, b''.join(struct.pack('<4I', *records[k]) for k in sorted(records)))


# Mirrored surfaces only need the half of the design on their texture.
MARKINGS = {
    3901: ('head01', 0, 2, ('b...', 'eb..', 'feb.', 'ffeb', 'edb.', 'db..', 'b...')),
    3784: ('face00', 11, 32, ('.....2', '....21', '...21.', '..21..', '.21...', '21....')),
    2795: ('face00', 0, 15, ('6....', '46...', '4d6..', '4fd6.', 'dfe86', 'dba6.', 'ba6..', '86...', '6....')),
    2570: ('face00', 11, 35, ('88....', '.988..', '...988', '.....9')),
    2794: ('head00', 25, 9, ('.....b1', '....b1.', '...b1..', '..b1..b', '.b1..b.', 'b1..b..')),
    3630: ('head00', 2, 12, ('..55.', '.5105', '.5105', '5105.', '505..', '55...')),
    3672: ('head00', 16, 55, ('1....1', '.1..1.', '..11..', '..11..', '.1..1.', '1....1')),
    3685: ('face01', 1, 51, ('3...', 'e3..', 'ea3.', 'a513', '513.', '13..', '3...')),
    3617: ('head01', 0, 21, ('0.....', '600...', '10550.', '023650', '10550.', '600...', '0.....')),
    3682: ('face00', 0, 14, ('77..', '447.', '4277', '227.', '77..')),
    3629: ('head00', 23, 16, ('...e....', '...e....', '...e....', 'eeeeeee.', '...e....', '...e....', '...e....')),
    3648: ('head00', 16, 15, ('..f...', '.fff..', '.f47f.', '.f14ff', '.f14f.', '..ff..', '..f...')),
    2671: ('head01', 2, 11, ('f......', 'ff.....', 'fff....', '0fff...', '00fff..', '000fff.',
                          '0011fff', '0011fff', '1111fff', '111fff.', '11fff..', '1fff...', 'fff....', 'ff.....', 'f......')),
    3867: ('head01', 8, 1, ('ff622220000000fff', '..ff6222000000ff.', '....ff6222000ff..',
                             '......ff6220ff...', '........fffff....', '..........ff.....')),
    3848: ('face01', 20, 12, ('....f....', '....f....', '....f....', '...fff...', 'fffffffff',
                             '...fff...', '....f....', '....f....', '....f....')),
}


SMALL_MARKINGS = {
    3648: ('head00', 14, 15, ('f...', 'ff..', '14f.', '14ff', '14f.', 'ff..', 'f...')),
    3867: ('head01', 9, 1, ('ff6222200000fff', '..ff6220000fff.', '...ff62200ff...', '.....ff22ff....', '.......ff......')),
}


def mark_texture(unit, texture, small):
    name, left, top, rows = MARKINGS[unit]
    if small and unit in SMALL_MARKINGS:
        name, left, top, rows = SMALL_MARKINGS[unit]
    if name not in texture['textures']:
        return
    image = texture['textures'][name]
    assert image['format'] == 3
    start = texture['texData'] + image['offset']
    data = texture['data']
    for y, row in enumerate(rows, top):
        for x, color in enumerate(row, left):
            if color == '.':
                continue
            assert x < image['width'] and y < image['height']
            offset = start + (y*image['width'] + x)//2
            shift = (x % 2)*4
            data[offset] = (data[offset] & ~(15 << shift)) | (int(color, 16) << shift)


def models():
    for unit, clone in COPIES.items():
        for prefix in ('pbh', 'psh', 'pbf', 'psf'):
            folder = DATA/'model/char'/prefix
            data = bytearray((folder/f'{prefix}{unit:06}00.nsbmd').read_bytes())
            texture = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
            mark_texture(unit, texture, prefix.startswith('ps'))
            for offset in texture['palettes'].values():
                start = texture['palData'] + offset
                material = 2 + int(prefix.endswith('f')) + 2*(offset//32)
                palette = struct.unpack_from('<16H', data, start)
                for index, color in shades(unit, material, palette).items():
                    struct.pack_into('<H', data, start+2*index, word(color))
            target = folder/f'{prefix}{clone:06}00.nsbmd'
            write(target, data)
            register(folder, clone*100, target.name)


KITS = (
    ('d9efff', '213775', 'ec9b19', '1e3463', '14205a'),
    ('dc4a24', '41204a', 'ffcf44', '451d40', 'fff7ce'),
    ('272257', '93d7ed', 'ff9c30', '85bfdf', 'ffd958'),
    ('17a787', '172d61', 'fff4ba', '102248', '172038'),
)
SHIRT_BADGE = (
    '0040ff0400', '0800880080', '0888cc8880', '08deefeeb0', '008dfec800',
    '008edcb800', '038dcb8300', '0348b84330', '0034884300', '0003883000',
)


def shirt_pattern(x, y, tone):
    trim = (tone-6)*4//10
    piping = 4 + int(tone >= 12)
    if x < 6 and y < 7-x:
        return trim
    if x < 18:
        diagonal = y + 2*x
        if 24 <= diagonal <= 28:
            return trim
        if diagonal in (21, 30):
            return piping
    if 14 <= x <= 21:
        return piping if x == 14 else trim
    return tone


def uniform(variant):
    return team_uniform(variant, TEAM, KIT, KITS, SHIRT_BADGE, shirt_pattern)


def install(game, temp):
    portraits(temp)
    models()
    team_graphics(temp, TEAM, NAME, [0, 2, 3, 4, 5, 3, 6, 7, 8, 8, 2, 9, 10, 11, 11, 12])
    install_uniforms(game, WEAR, KIT, uniform)
