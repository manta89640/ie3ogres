"""Build a silver-haired variant of Leo from his DS palette slots."""
import struct
import zlib
from io import BytesIO

from PIL import Image

from great_valley import DATA, UNITS
from nitro import nsbtx

LEO, MIRROR = UNITS[7], 3948
NICKNAME = 'かげレオ'
HAIR = (0x212142, 0x31315A, 0x41416A, 0x525289, 0x63639C, 0x7373AD, 0x8383BD, 0x9494CD,
        0x9CA4DE, 0xACB4E6, 0xB4C5EE, 0xC5D5F6, 0xCDDEFF, 0xDEE6FF, 0xE6F6FF, 0xF6FFFF)
BROWS = {8:4, 9:2, 10:11, 11:8}
MINI = {6:2, 7:3, 10:5, 11:9, 12:13}
PORTRAIT = dict(enumerate((0, 2, 4, 5, 7, 9, 11, 13), 2))


def palette_word(shade):
    colour = HAIR[shade]
    return sum(((colour >> shift) & 31) << (5*i) for i, shift in enumerate((19, 11, 3)))


def tint(data, offset, shades):
    for index, shade in shades.items():
        struct.pack_into('<H', data, offset+2*index, palette_word(shade))


def write(path, data):
    if not path.exists() or path.read_bytes() != data:
        path.write_bytes(data)


def register(folder, code, filename):
    path = folder/'pack.json'
    lines = path.read_text().splitlines(keepends=True)
    if any(filename in line for line in lines):
        return
    entry = f'        {{"code": {code}, "file": "{filename}"}}'
    index = next((i for i, line in enumerate(lines) if '"code":' in line
                  and int(line.split(':')[1].split(',')[0]) > code), len(lines)-2)
    if index == len(lines)-2:
        lines[index-1] = lines[index-1].rstrip()+',\n'
    else:
        entry += ','
    lines.insert(index, entry+'\n')
    path.write_text(''.join(lines))


def separate_hair(image):
    # Leo shares his gold hair shadows with his skin and facial lines.
    original = image.copy()
    hair = {1: 2, 11: 3, 12: 3, 13: 4, 14: 5, 15: 6}
    image.putdata([hair.get(slot, slot) for slot in original.tobytes()])
    skin = {2: 1, 3: 11}

    def restore_skin(top, spans):
        for y, (left, right) in enumerate(spans, top):
            for x in range(left, right + 1):
                slot = original.getpixel((x, y))
                image.putpixel((x, y), skin.get(slot, slot))

    restore_skin(28, [(23, 23), (22, 26), (22, 28), (22, 29)])
    restore_skin(27, [
        (38, 38), (37, 39), (36, 40), (34, 40), (33, 41),
        (22, 41), (22, 41), *[(22, 42)] * 8, (23, 43), (23, 43), (21, 44),
        (21, 43), (21, 43), (22, 42), (23, 41), (24, 41), (25, 39),
        (26, 37), (28, 36), (30, 34),
    ])
    restore_skin(39, [(16, 17), (16, 18), (16, 19), (17, 20), (18, 20)])
    restore_skin(39, [(46, 47), (45, 47), (45, 47), (45, 47), (45, 46)])


def indexed_asset(source, target, shades, edit=None):
    image = Image.open(source)
    palette = bytearray(image.getpalette())
    assert len(palette) == 48
    for index, shade in shades.items():
        palette[3*index:3*index+3] = HAIR[shade].to_bytes(3, 'big')
    image.putpalette(palette)
    if edit:
        edit(image)
    data = BytesIO()
    image.save(data, format='PNG', bits=4)
    write(target, data.getvalue())


def install():
    for prefix in ('pbh', 'psh', 'pbf', 'psf'):
        folder = DATA/'model/char'/prefix
        target = folder/f'{prefix}{MIRROR:06}00.nsbmd'
        data = bytearray((folder/f'{prefix}{LEO:06}00.nsbmd').read_bytes())
        texture = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
        tint(data, texture['palData'], BROWS if prefix.endswith('f') else dict(enumerate(range(16))))
        write(target, data)
        register(folder, MIRROR*100, target.name)

    icons = DATA/'pic3d/ih'
    icon = icons/f'ih{MIRROR}.png'
    indexed_asset(icons/f'ih{LEO}.png', icon, MINI)
    register(icons, MIRROR, icon.name)
    faces = DATA/'face2d/fac'
    face = faces/f'fac{MIRROR:06}00.png'
    indexed_asset(faces/f'fac{LEO:06}00.png', face, PORTRAIT, separate_hair)
    meson = faces/'meson.build'
    if face.name not in meson.read_text():
        rows = meson.read_text().splitlines(keepends=True)
        rows.insert(rows.index(')\n'), f"    '{face.name}',\n")
        meson.write_text(''.join(rows))

    folder = DATA/'spr/char'
    header, payload = folder/'pph.pkh', folder/'pph.pkb'
    records = {row[0]:row for row in struct.iter_unpack('<4I', header.read_bytes())}
    data = bytearray(payload.read_bytes())
    original = records[zlib.crc32(f'pph{LEO}.plt'.encode())][1]
    key = zlib.crc32(f'pph{MIRROR}.plt'.encode())
    if key not in records:
        records[key] = (key, len(data), 32, 0)
        data.extend(data[original:original+32])
    tint(data, records[key][1], MINI)
    write(payload, data)
    write(header, b''.join(struct.pack('<4I', *records[k]) for k in sorted(records)))


if __name__ == '__main__':
    install()
