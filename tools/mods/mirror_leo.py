"""Build a silver-haired variant of Leo from his DS palette slots."""
import struct
import zlib

from great_valley import DATA, UNITS
from nitro import nsbtx

LEO, MIRROR = UNITS[7], 3948
HAIR = (0x212142, 0x31315A, 0x41416A, 0x525289, 0x63639C, 0x7373AD, 0x8383BD, 0x9494CD,
        0x9CA4DE, 0xACB4E6, 0xB4C5EE, 0xC5D5F6, 0xCDDEFF, 0xDEE6FF, 0xE6F6FF, 0xF6FFFF)
BROWS = {8:4, 9:2, 10:11, 11:8}
MINI = {6:2, 7:3, 10:5, 11:9, 12:13}
PORTRAIT = {**dict(enumerate((0, 1, 3, 5, 7, 9, 11, 13), 2)), 11:2}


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


def indexed_asset(source, target, shades):
    data = bytearray(source.read_bytes())
    start = data.index(b'PLTE')
    size, = struct.unpack_from('>I', data, start-4)
    assert size == 48
    for index, shade in shades.items():
        offset = start + 4 + 3*index
        data[offset:offset+3] = HAIR[shade].to_bytes(3, 'big')
    end = start+4+size
    struct.pack_into('>I', data, end, zlib.crc32(data[start:end]))
    write(target, data)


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
    indexed_asset(faces/f'fac{LEO:06}00.png', face, PORTRAIT)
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
