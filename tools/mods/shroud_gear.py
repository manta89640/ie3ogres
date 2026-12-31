"""Build Shroud equipment from the Ogre items and shoe models."""
import struct

from great_valley import colors, ieutil, table
from nitro import nsbtx

BOOTS, GLOVES = 988, 989
SHOES_ROW, GLOVE_ROW = 107, 73
SHOES_VARIANT = 21
SHOES = ('151128 190e32 241440 311b52 402364 502c79 603691 7142aa '
         '8653c7 9e70e4 145068 196473 258d91 35b3b2 79f2df bcfff4')
GLOVE = '79f2df 000000 45ceca bcfff4 bcfff4 281d4b 45317d 1e163a 45317d 704fc2'


def shoe_models(root):
    for pack in ('pbs', 'pss'):
        folder = root / pack
        manifest = folder / 'pack.json'
        entries = manifest.read_text()
        for body in range(3):
            key = 100 * body + SHOES_VARIANT
            src = folder / f'{pack}00{body:02}17.nsbmd'
            dest = folder / f'{pack}{key:06}.nsbmd'
            data = src.read_bytes()
            tex = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
            start = tex['palData']
            assert tex['palSize'] == 32 and start + 32 == len(data)
            model = data[:start] + colors(SHOES)
            if not dest.exists() or dest.read_bytes() != model:
                dest.write_bytes(model)
            entry = '        {"code": %d, "file": "%s"},\n' % (key, dest.name)
            if entry not in entries:
                after = '        {"code": %d, ' % (key + 3)
                assert after in entries and '{"code": %d,' % key not in entries
                entries = entries.replace(after, entry + after)
        if entries != manifest.read_text():
            manifest.write_text(entries)


def install(game):
    shoe_models(game.logic.parent / 'model/char')
    shoes = dict(game.doc('shoesinfo.json')['entries'][28], variant=SHOES_VARIANT,
                 palettes=list(struct.unpack('<2H', colors('704fc2 79f2df'))))
    gloves = dict(data=list(struct.unpack('<10H', colors(GLOVE))))
    for file, index, row in (('shoesinfo.json', SHOES_ROW, shoes), ('gloveinfo.json', GLOVE_ROW, gloves)):
        rows = game.doc(file)['entries']
        assert len(rows) == index or rows[index] == row
        rows[index:index+1] = [row]
        game.save_simple(file, rows)

    items = game.doc('item.json')
    descriptions = game.doc('item.str.json')
    schema = table.parse_schema(items['schema'])
    path = game.logic / 'itemsortlist.dat'
    order = [i for i, in struct.iter_unpack('<H', path.read_bytes())]

    def record(item):
        raw = bytearray()
        table.encode_record(schema, items['entries'][item], raw)
        return bytearray(ieutil.decrypt_dat(raw, 44))

    for item, ogre, visual, name in ((BOOTS, 619, SHOES_ROW, 'シュラウドスパイク'),
                                      (GLOVES, 628, GLOVE_ROW, 'シュラウドグローブ')):
        target = record(item)
        encoded = name.encode('cp932')
        assert not any(target[:42]) or target.startswith(encoded)
        target[:29] = encoded.ljust(29, b'\0')
        target[29:42] = record(ogre)[29:42]
        struct.pack_into('<H', target, 38, visual)
        items['entries'][item] = table.decode_record(schema, ieutil.encrypt_dat(bytes(target), 44), 0)
        desc = descriptions['entries'][item]
        assert desc['slot'] == int.from_bytes(target[42:], 'little')
        stat = descriptions['entries'][ogre]['text'].splitlines()[0]
        desc['text'] = stat + '\nシュラウドモデル。'
        assert len(desc['text'].encode('cp932')) < 32
        if item not in order:
            order.insert(order.index(ogre) + 1, item)
    game.write('item.json', items)
    game.write('item.str.json', descriptions)
    path.write_bytes(struct.pack(f'<{len(order)}H', *order))
