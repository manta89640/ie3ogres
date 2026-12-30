"""Build Ghost Valley's standalone Lv. 99 match and DS palette variants."""
import copy
import struct
import tempfile
import zlib
from pathlib import Path

from PIL import Image

from great_valley import DATA, STATS, TEAM as VALLEY, UNITS, WEAR, GameData, register_png, table
from mirror_leo import register, write
from nitro import nsbtx
from english_kits import LABELS, TILES, lettering
from shroud_kit import nameplate, source_label

TEAM = 680
NAME = 'ゴーストヴァリー'
MATCH = 715
AWAY = WEAR + 2
SKIN = 7
CLONES = {unit: 3949 + i for i, unit in enumerate(UNITS)}
PINK = '42182e 70334d 9c4a6b ce7394 ef94b5 ffacce ffbdde ffceea ffdff1 fff1fa'.split()
CREST = ('ff00de 201831 39315a 625284 392041 6b3963 a55a84 de94b5 '
         '8c83ad cec5de fff7ff 84395a b45a84 e683ad ffacce ffdeef')

# Slots 1 through F, keeping untouched materials and the transparent entry.
PORTRAITS = {
    3754: '- - ffacc5 ffd6de - - 39182a 732941 a54162 cd6383 f68cac 6a3120 944a29 bd7341 -',
    3784: '- 392039 311829 63314a 8c415a ac5a7b d57b94 ee9cb4 ffbdd5 ffd5e6 6a3120 944a29 a55a31 bd7341 -',
    485:  '391829 6b2941 9c415a c5627b f69cb4 ffb5cd ffdee6 422018 622910 833918 944a29 a55a31 b56a39 - -',
    2570: '311829 5a2939 83415a b55a73 de7b94 ffa4bd ffd5de 422018 5a2918 733920 834129 944a29 ac6239 bd7341 ffeec5',
    504:  '- 94394a ffa4bd c55273 ee83a4 ffdeee 5a2918 7b3920 a55a31 b56a39 - - - - -',
    358:  '- - - 94394a 622918 - - cd627b - 833918 f68ba4 a55229 c5b594 bd7341 ffcede',
    3749: '- - - - - - - 5a2939 944152 d5738b ffacbd ffdee6 6b3121 944a29 bd7341',
    3802: '391829 622039 8c394a c56273 e68494 f69cb4 ffacbd ffc5d5 ffdeea eee6cd 9c4152 522110 733118 944a29 b56a39',
    3713: '- - - - - - 9c4162 cd6a8b f694b5 ffb5ce ffdeee 522110 733118 944a29 b56a39',
    460:  '391829 732139 b5415a de6a83 ffa4bd - - ffdee6 4a2118 6b3118 833918 9c5229 b56a39 - -',
    3844: '4a2031 944152 de738b ffb5cd - - - - - - 4a2118 6b3121 8b4121 a55a31 bd7341',
    3898: '- - - - - 733921 - - - - c55a83 ffb5cd 9c5229 - bd7341',
    3769: '- - - 4a2031 8c3952 c55a73 e6849c ffacbd ffdee6 - - - 622918 8b4121 b56a39',
    3798: '- - - - - 944a29 - - - - 422018 b55273 f69cb4 ffcede bd7341',
    3741: '- 4a2031 7b314a ac4a62 d56b83 e67b94 f69cb4 ffb5c5 ffd5e6 522118 - 7b3920 945229 bd7341 -',
    3909: '391829 7b2941 d55a73 ffa4bd 421818 522118 6b2918 7b3921 8b4121 a55a31 b56a39 d58b52 - - -',
    686:  '4a1829 - 94394a 421810 d5627b - 622918 f694a4 8b4121 ffc5d5 - 9c5229 ac6231 bd7341 -',
    954:  '421829 422018 733149 9c415a 622918 c55a7b 733118 de7394 944a29 a55a31 f694ad b56a39 ffb5cd ffc5d5 ffdeee',
}
MINI = ('abc56', 'abc456', 'abc', 'abc', 'abc', 'abc', 'abc', '67abc', '',
        'abc', '456', '', 'abc', 'ab', 'abc', 'abc', 'abc', '45abc')

# Head materials with extra accessories, and faces with nonstandard skin or brow slots.
HEAD_HAIR = {504: '5678', 358: '89abcdef', 3769: '0123456789abcde',
             3798: '56789abcdef', 3909: '012345abcdef', 686: '123456789a'}
FACE_HAIR = {3754: 'cd', 358: '01', 3749: '45', 3802: 'ba', 3713: '8', 3741: '432', 3909: '89'}
LOW_SKIN = {3754, 3784, 2570, 3802, 3713, 3798, 3909}


def squad(game):
    players = game.load_players()
    by_id = {p['unitNo']: p for p in players if p['unitNo']}
    free = iter(p for p in players[1:] if not p['unitNo'])
    assert not set(CLONES.values()).intersection(p['unitNo'] for p in game.doc('unitno_npc.json')['entries'])
    for original, clone in CLONES.items():
        source = by_id[original]
        target = by_id.get(clone)
        if target is None:
            target = next(free)
        else:
            assert target['fullname'] == source['fullname'] and target['faceNo'] == clone
        target.update(source, unitNo=clone, faceNo=clone, facePal2D=clone,
                      skinType=SKIN, defaultWearNo=AWAY)
        for stat in ('gp', 'tp', *STATS):
            target[stat+'Lv99'] += 10
        target['statTotalCap'] += 10 * len(STATS)
    game.save_players(players)
    teams = {team['code']: team for team in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    ghost = copy.deepcopy(teams[VALLEY])
    ghost.update(code=TEAM, teamNo=TEAM, name=NAME, wearNo=AWAY, captainUnitNo=CLONES[ghost['captainUnitNo']])
    for member in ghost['members']:
        if member['unitNo']:
            member['unitNo'] = CLONES[member['unitNo']]
    teams[TEAM] = ghost
    game.save_teams(list(teams.values()))


def fixture(game):
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
    start = MATCH * 48
    assert struct.unpack_from('<H', raw, start)[0] in (0, TEAM)
    # Keep the destination string index and use the standard exhibition rules.
    raw[start:start+46] = raw[69*48:69*48+46]
    struct.pack_into('<HBB', raw, start, TEAM, 1, 99)
    struct.pack_into('<H', raw, start+6, WEAR)
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)])


def ramp(slots, colors):
    return {int(slot, 16): bytes.fromhex(colors[round(i*(len(colors)-1)/max(1, len(slots)-1))])
            for i, slot in enumerate(slots)}


def set_colors(image, replacements):
    palette = bytearray(image.getpalette())
    for index, rgb in replacements.items():
        palette[index*3:index*3+3] = rgb
    image.putpalette(palette)


def word(rgb):
    return sum((c >> 3) << (5*i) for i, c in enumerate(rgb))


def portrait_colors(image, unit):
    shades = {i: bytes.fromhex(rgb) for i, rgb in enumerate(PORTRAITS[unit].split(), 1) if rgb != '-'}
    set_colors(image, shades)

    # Separate features that share palette indices with the hair.
    def remap(box, old, new):
        pixels = image.crop(box)
        lookup = list(range(256))
        for a, b in zip(old, new, strict=True):
            lookup[int(a, 16)] = int(b, 16)
        image.paste(pixels.point(lookup), box)

    def paint(left, y, row):
        for x, slot in enumerate(row, left):
            assert image.getpixel((x, y))
            image.putpixel((x, y), int(slot, 16))

    if unit == 3754:
        remap((18, 34, 45, 43), '8a', '79')
    elif unit == 3784:
        remap((44, 34, 50, 43), '369', '2bc')
        remap((22, 36, 28, 39), 'a578', 'f111')
        remap((35, 36, 43, 39), 'a578', 'f111')
        remap((26, 43, 41, 54), '735', 'c2b')
    elif unit == 485:
        remap((23, 30, 43, 35), '6', '9')
    elif unit == 2570:
        remap((0, 24, 64, 47), 'f', 'e')
        remap((22, 36, 43, 41), '49b', '18a')
    elif unit == 504:
        remap((0, 0, 64, 26), '236', '111')
        remap((0, 0, 64, 8), '4', '1')
        remap((46, 16, 64, 23), '4', '1')
        remap((0, 26, 64, 64), '4', '1')
        remap((0, 26, 15, 64), '36', '11')
        remap((47, 26, 64, 64), '36', '11')
        remap((20, 32, 27, 43), '36', '11')
        remap((36, 32, 44, 43), '36', '11')
        remap((0, 50, 64, 64), '236', '111')
        remap((15, 27, 20, 30), '6', '1')
        remap((17, 28, 46, 29), '5', '1')
        remap((15, 46, 16, 47), '6', '1')
        remap((17, 31, 18, 33), '6', '3')
        remap((42, 26, 44, 28), '3', '1')
        for x in (21, 39):
            paint(x, 17, 'b1b')
            paint(x, 19, 'b1b')
        for y, left, row in (
            (21, 12, '11'), (22, 12, '4'), (23, 8, '14445'), (24, 8, '455551'),
            (25, 8, '144441'), (23, 50, '44111'), (24, 50, '45551'), (25, 50, '14441'),
            (26, 21, '12212444444444421221'),
            (27, 21, '23372333333333327332'),
            (28, 21, '26382366633336328362'),
            (29, 25, '233336336332'), (30, 26, '2333333332'),
            (31, 27, '23333332'), (32, 28, '233332'), (33, 29, '2332'),
            (34, 30, '22'), (39, 44, '232'), (40, 44, '232'), (41, 44, '362'),
            (42, 44, '362'), (43, 43, '2632'), (44, 43, '363'),
            (45, 42, '2363'), (46, 42, '3323'), (47, 42, '2233'),
        ):
            paint(left, y, row)
    elif unit == 358:
        remap((0, 0, 64, 24), '48b', '166')
        remap((0, 24, 18, 64), '48b', '166')
        remap((47, 24, 64, 64), '48b', '166')
        remap((18, 24, 47, 36), 'd', 'b')
        remap((15, 34, 20, 50), 'd', 'b')
        remap((44, 34, 47, 50), 'd', 'b')
        remap((21, 36, 43, 42), '8f', '6d')
    elif unit == 3749:
        remap((20, 35, 45, 38), '9ab', '888')
    elif unit == 3802:
        remap((0, 0, 64, 26), 'cdef', '4567')
        remap((0, 26, 21, 64), 'cdef', '3456')
        remap((44, 26, 64, 64), 'cdef', '3456')
        remap((0, 0, 64, 35), '4', '5')
        remap((0, 35, 21, 64), '4', '5')
        remap((44, 35, 64, 64), '4', '5')
        remap((21, 35, 44, 41), '3', '2')
        set_colors(image, {4: bytes.fromhex('c59c31')})
        remap((23, 41, 42, 49), '23b', 'ccd')
    elif unit == 3713:
        remap((20, 31, 42, 35), '7ab', '466')
    elif unit == 460:
        remap((0, 0, 64, 24), 'ac', '48')
        remap((21, 35, 42, 40), '23', '11')
    elif unit == 3898:
        remap((0, 0, 64, 38), 'b', '7')
        remap((16, 39, 50, 52), '7', '6')
        remap((16, 42, 50, 46), 'b', '6')
        remap((20, 43, 46, 44), '6', 'd')
        remap((22, 45, 26, 48), '6', 'd')
        remap((41, 45, 45, 48), '6', 'd')
        remap((0, 46, 15, 53), '6', '4')
        remap((15, 48, 20, 53), '6', '4')
        remap((51, 44, 64, 53), '6', '4')
        remap((47, 48, 51, 53), '6', '4')
        remap((0, 53, 64, 64), 'd6', 'eb')
        paint(24, 40, 'e')
        paint(41, 40, 'e')
        paint(50, 43, 'd')
        paint(46, 46, '66dd6')
        paint(28, 52, '33333333333')
        for x, y in ((12, 49), (55, 48), (9, 55), (57, 56), (6, 60), (60, 62)):
            paint(x, y, 'e')
    elif unit == 3769:
        remap((36, 35, 49, 47), '4567', '23aa')
        remap((22, 39, 33, 46), '4', '2')
    elif unit == 3798:
        remap((0, 0, 64, 18), 'cde', '113')
        remap((23, 38, 43, 51), 'cde', '66f')
        remap((42, 38, 48, 44), 'cde', '66f')
        remap((43, 36, 49, 38), 'cde', '66f')
        remap((47, 43, 50, 46), '6', 'c')
    elif unit == 3741:
        remap((0, 0, 64, 38), '5', '6')
        remap((0, 38, 23, 43), '5', '6')
        remap((43, 38, 64, 43), '5', '6')
        remap((23, 38, 43, 43), '3', '2')
        remap((0, 43, 64, 64), '5', '6')
        set_colors(image, {5: bytes.fromhex('6a9cac')})
    elif unit == 3909:
        remap((0, 0, 64, 18), '567', '234')
        remap((21, 34, 42, 38), '23', '11')
    elif unit == 686:
        remap((35, 28, 46, 36), 'c', '5')
    elif unit == 954:
        remap((0, 0, 64, 29), '6b', '8d')
        remap((0, 36, 64, 64), '6b', '8d')
        remap((24, 29, 43, 36), 'd843', 'bb22')
        set_colors(image, {6: bytes.fromhex('737362'), 11: bytes.fromhex('ded5b5')})


def portraits(temp, skin):
    faces = DATA/'face2d/fac'
    icons = DATA/'pic3d/ih'
    sprites = DATA/'spr/char'
    header, body = sprites/'pph.pkh', sprites/'pph.pkb'
    records = {r[0]: r for r in struct.iter_unpack('<4I', header.read_bytes())}
    payload = bytearray(body.read_bytes())
    for unit, clone in CLONES.items():
        mini = MINI[UNITS.index(unit)]
        portrait = Image.open(faces/f'fac{unit:06}00.png')
        portrait_colors(portrait, unit)
        portrait.save(temp/'face.png', bits=4)
        register_png(temp/'face.png', faces, f'fac{clone:06}00.png')
        icon = Image.open(icons/f'ih{unit:04}.png')
        dye = ramp(mini, PINK[2:9])
        if unit == 504:
            dye.update(ramp('56', PINK[2:5]))
        set_colors(icon, dye | {13+i: bytes(nsbtx.bgr555(c)[:3]) for i, c in enumerate(skin[:3])})
        path = icons/f'ih{clone}.png'
        icon.save(path, bits=4)
        register(icons, clone, path.name)
        key = zlib.crc32(f'pph{clone}.plt'.encode())
        if key not in records:
            records[key] = (key, len(payload), 32, 0)
            payload.extend(bytes(32))
        offset = records[key][1]
        source = records[zlib.crc32(f'pph{unit:04}.plt'.encode())][1]
        payload[offset:offset+32] = payload[source:source+32]
        for index, rgb in dye.items():
            struct.pack_into('<H', payload, offset+2*index, word(rgb))
        struct.pack_into('<3H', payload, offset+26, *skin[:3])
    write(body, payload)
    write(header, b''.join(struct.pack('<4I', *records[key]) for key in sorted(records)))


def models(skin):
    for unit, clone in CLONES.items():
        for prefix in ('pbh', 'psh', 'pbf', 'psf'):
            folder = DATA/'model/char'/prefix
            data = bytearray((folder/f'{prefix}{unit:06}00.nsbmd').read_bytes())
            tex = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
            start = tex['palData']
            if prefix.endswith('h'):
                if unit == 504:
                    for index, rgb in ramp('43210', PINK[1:6]).items():
                        struct.pack_into('<H', data, start+2*index, word(rgb))
                slots = HEAD_HAIR.get(unit, '0123456789abcdef')
                palette = struct.unpack_from('<16H', data, start)
                indices = [int(slot, 16) for slot in slots if palette[int(slot, 16)]]
                indices.sort(key=lambda i: sum(nsbtx.bgr555(palette[i])))
                for j, index in enumerate(indices):
                    shade = PINK[2+round(6*j/(len(indices)-1))]
                    struct.pack_into('<H', data, start+2*index, word(bytes.fromhex(shade)))
            else:
                order = '01234567' if unit in LOW_SKIN else '89abcdef'
                if unit == 3769:
                    order = '9acde567'
                if unit == 3749:
                    order = '89bacdef'
                for slot, color in zip(order, skin, strict=True):
                    struct.pack_into('<H', data, start+2*int(slot, 16), color)
                for index, rgb in ramp(FACE_HAIR.get(unit, ''), PINK[3:8]).items():
                    struct.pack_into('<H', data, start+2*index, word(rgb))
            target = folder/f'{prefix}{clone:06}00.nsbmd'
            write(target, data)
            register(folder, clone*100, target.name)


def graphics(temp):
    images = {}
    for kind in ('po_e', 'mgu_tu', 'pkup_e'):
        image = source_label(kind, VALLEY)
        image.putpalette(bytes.fromhex(CREST))
        images[kind] = image
    for kind in LABELS:
        if kind == 'po_s':
            remap = [0, 1, 2, 3, 2, 4, 5, 6, 7, 8, 9, 10, 10, 11, 12, 9]
            image = nameplate(kind, (), images['mgu_tu'], remap)
        else:
            image = nameplate(kind, TILES['po_t'][-3:] if kind == 'po_t' else ())
        lettering(image, NAME, kind)
        images[kind] = image
    for kind, image in images.items():
        image.save(temp/'team.png', bits=4)
        register_png(temp/'team.png', DATA/'pic2d/team'/kind, f'{kind}{TEAM:08}.png')


if __name__ == '__main__':
    game = GameData()
    squad(game)
    fixture(game)
    with tempfile.TemporaryDirectory() as folder:
        portraits(Path(folder), game.doc('palskin2d.json')['entries'][SKIN]['colors'])
        graphics(Path(folder))
    models(game.doc('palskin3d.json')['entries'][SKIN]['colors'])
