"""Build Great Valley's travel outfit and crest-free town kits from the native body sets."""
import struct
import tempfile
import zlib
from pathlib import Path

from great_valley import DATA, JACKET, SPRITE_SET, TOWN_SET, UNITS, WEAR, GameData, colors, register_png
from actscript.build import load_compression
from nitro import nsbtx
from hissatsu_kit import read_png, write_png

JAPAN_JACKET = 479
JACKET_CODE = 5111
SHIRT = ('804820 d09030 f8c868 486050 082820 103830 105040 186048 187050 209068 '
         'a09888 b0a890 c0b8a8 d0c8b0 e0d8c0 f0e8d8').split()
PANTS = '082820 082820 103830 103830 104038 104838 105040 105840 186048 187050 208058 209068 b07028 d09030 f8c868 000000'
PORTRAIT = '082820 103830 186048 209068 486050 804820 b07028 d09030 f8c868 d0c8b0 f0e8d8'
WALK = '203038 384870 f800f8 f800f8 f800f8 d09030 f8c868 104838 209068 b0a890 f0e8d8'


def tailor_shirt(data, kit):
    start = kit['texData'] + kit['textures']['uni00']['offset']
    for y in range(28):
        for x in range(64):
            index = start + y*32 + x//2
            shift = 4*(x%2)
            tone = data[index] >> shift & 15
            if 2 <= x < 17 and y < 18:
                seam = 15 - min(x, 12)*2//3
                if y in (seam - 1, seam):
                    tone = 2 if y == seam and x < 11 else 1
                elif y < seam:
                    if tone >= 10:
                        tone = (5, 6, 7, 7, 8, 9)[tone-10]
                    elif tone == 3:
                        tone = 6
            data[index] = (data[index] & ~(15 << shift)) | (tone << shift)


def jacket_texture():
    folder = DATA / 'model/char/ptb'
    data = bytearray((folder / 'ptb001505.nsbtx').read_bytes())
    kit = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    for name, palette in [('uni00_pl', ' '.join(SHIRT)), ('pants00_pl', PANTS)]:
        start = kit['palData'] + kit['palettes'][name]
        data[start:start+32] = colors(palette)

    tailor_shirt(data, kit)
    home = (folder / 'ptb005101.nsbtx').read_bytes()
    crest = nsbtx.read_tex0(home, nsbtx.find_tex0(home))
    for key in (kit, crest):
        assert key['textures']['sch00']['width'] == key['textures']['sch00']['height'] == 16
    dest = kit['palData'] + kit['palettes']['sch00_pl']
    src = crest['palData'] + crest['palettes']['sch00_pl']
    data[dest:dest+32] = home[src:src+32]
    dest = kit['texData'] + kit['textures']['sch00']['offset']
    src = crest['texData'] + crest['textures']['sch00']['offset']
    data[dest:dest+128] = bytes(128)
    for y in range(11):
        start = src + (y+5)*8
        target = dest + (y+3)*8
        row = int.from_bytes(home[start:start+8], 'little') << 12
        data[target:target+8] = row.to_bytes(8, 'little')
    return data


def portraits(temp):
    folder = DATA / 'face2d/fab'
    # Centre zip, shoulder span and depth of the piping on each portrait cut.
    cuts = {0: (33, 15, 7), 1: (30, 14, 7), 4: (37, 17, 8), 5: (32, 14, 6),
            100: (38, 24, 10), 102: (36, 25, 10), 200: (32, 11, 6)}
    for shape, (zipper, span, depth) in cuts.items():
        body = folder / f'fab1511{shape:04}.png'
        width, height, rows, palette = read_png(body)
        palette[1:12] = struct.iter_unpack('3B', bytes.fromhex(PORTRAIT))
        for y, row in enumerate(rows):
            for x, tone in enumerate(row):
                if not 2 <= tone <= 11:
                    continue
                distance = abs(x - zipper)
                seam = 62 - distance*depth//span
                if 2 <= distance <= span and y in (seam-1, seam):
                    row[x] = 8 if y == seam-1 else 9
                elif 10 <= tone <= 11 and y < seam:
                    row[x] = 3 if tone == 10 else 4
        path = temp / body.name
        write_png(path, width, height, [i for row in rows for i in row], palette)
        register_png(path, folder, f'fab{JACKET_CODE}{body.name[7:]}')

    header = DATA / 'face2d/ppu.pkh'
    payload = DATA / 'face2d/ppu.pkb'
    index = header.read_bytes()
    count, = struct.unpack_from('<H', index, 22)
    keys = struct.unpack_from(f'<{count}I', index, 48)
    palettes = dict(zip(keys, struct.iter_unpack('32s', payload.read_bytes()), strict=True))
    base, = palettes[1201]
    palettes[JACKET_CODE] = (base[:2] + colors(PORTRAIT) + base[24:],)
    head = bytearray(index[:48] + struct.pack(f'<{len(palettes)}I', *sorted(palettes)))
    head.extend(bytes(-len(head) % 32))
    struct.pack_into('<H', head, 16, len(head))
    struct.pack_into('<H', head, 22, len(palettes))
    payload.write_bytes(b''.join(palettes[key][0] for key in sorted(palettes)))
    header.write_bytes(head)


def remove_badges(body, stock, keeper):
    header, tiles = struct.unpack_from('<I4xI', body, 4)
    cells, = struct.unpack_from('<I', body, header+4)
    badge = (6, 4) if keeper else (12, 11)
    edited = bytearray(body)
    for frame in (*range(12), *range(20, 32), *range(40, 46)):
        cell, = struct.unpack_from('<I', body, header+cells+4+frame*4)
        sx, sy, offset = struct.unpack_from('<HHI', body, header+cell+20)
        width, height = 8 << sx, 8 << sy
        start = tiles + offset
        data = body[start:start + width*height//2]
        pixels = [color for pair in data for color in (pair & 15, pair >> 4)]
        pos, = (i for i, pair in enumerate(zip(pixels, pixels[width:])) if pair == badge)
        for pixel in (pos, pos + width):
            index = start + pixel // 2
            mask = 15 << (4 * (pixel % 2))
            edited[index] = (edited[index] & ~mask) | (stock[index] & mask)
    return bytes(edited)


def jacket_sprite(body):
    header, tiles = struct.unpack_from('<I4xI', body, 4)
    cells, = struct.unpack_from('<I', body, header+4)
    result = bytearray(body)
    for frame in range(50):
        cell, = struct.unpack_from('<I', body, header+cells+4+frame*4)
        sx, sy, offset = struct.unpack_from('<HHI', body, header+cell+20)
        width, height = 8 << sx, 8 << sy
        start = tiles + offset
        data = body[start:start + width*height//2]
        pixels = [c for pair in data for c in (pair & 15, pair >> 4)]
        front = frame % 20 < 4 if frame < 40 else frame in (40, 41)
        angled = 4 <= frame % 20 < 8 if frame < 40 else 42 <= frame < 46
        top = next(i for i, c in enumerate(pixels) if c) // width
        for i, tone in enumerate(pixels):
            y = i//width - top
            if tone in (7, 8) and y >= 5:
                pixels[i] = 12
        for y in range(top+3, top+7):
            line = bytes(pixels[y*width:(y+1)*width])
            if front:
                for pattern in (bytes([10,9,9,9,10]), bytes([10,9,10])):
                    x = line.find(pattern)
                    if x >= 0:
                        pixels[y*width+x] = pixels[y*width+x+len(pattern)-1] = 8
            elif angled and y in (top+4, top+5):
                x = line.find(bytes([9,10,12]))
                if x >= 0:
                    pixels[y*width+x+1] = 8
        result[start:start+len(data)] = bytes(a | b << 4 for a, b in zip(pixels[::2], pixels[1::2]))
    return bytes(result)


def sprites(name):
    path = DATA / 'spr/char' / name
    header, payload = path.with_suffix('.pkh'), path.with_suffix('.pkb')
    rows = {key: (start, size, tag) for key, start, size, tag in struct.iter_unpack('<4I', header.read_bytes())}
    data = bytearray(payload.read_bytes())

    def key(code):
        filename = f'pcb{code:08}.pac_' if name == 'pcb' else f'ppb{code:04}.plt'
        return zlib.crc32(filename.encode())

    def read(code):
        offset, size, _ = rows[key(code)]
        return bytes(data[offset:offset+size])

    def add(code, blob):
        start, size, _ = rows.get(key(code), (len(data), 0, 0))
        old_length = size + (-size % 16)
        padded = blob + bytes(-len(blob) % 16)
        data[start:start+old_length] = padded
        for k, (offset, length, tag) in rows.items():
            if offset > start:
                rows[k] = (offset + len(padded) - old_length, length, tag)
        tag = int.from_bytes(blob[:4], 'little') if name == 'pcb' else 0
        rows[key(code)] = (start, len(blob), tag)

    if name == 'ppb':
        base = read(1201)
        add(JACKET_CODE, base[:4] + colors(WALK) + base[26:])
    else:
        lz = load_compression()

        def add_body(code, edited):
            packed = struct.pack('<I', len(edited) << 8 | 0x10) + lz.lz_compress(edited)[4:]
            assert lz.lz_uncompress(packed) == edited
            add(code, packed)

        for size in (0, 1):
            for variant in (1, 24):
                code = size*10000 + variant*100
                shared = SPRITE_SET*1000000 + code
                target = TOWN_SET*1000000 + code
                rows[key(target)] = rows[key(shared)]
                body = lz.lz_uncompress(read(shared+50))
                stock = lz.lz_uncompress(read(code+50))
                edited = remove_badges(body, stock, variant == 24)
                add_body(target+50, edited)
            jacket = size*10000 + 8200
            rows[key(TOWN_SET*1000000 + jacket)] = rows[key(jacket)]
            add_body(TOWN_SET*1000000 + jacket+50, jacket_sprite(lz.lz_uncompress(read(jacket+50))))
    header.write_bytes(b''.join(struct.pack('<4I', k, *rows[k]) for k in sorted(rows)))
    payload.write_bytes(data)


def install():
    game = GameData()
    wear = game.doc('wearset.json')['entries']
    assert len(wear) == JACKET or wear[JACKET]['palette'] == JACKET_CODE
    wear[JACKET:JACKET+1] = [dict(wear[JAPAN_JACKET], teamNo=51, param5=TOWN_SET,
                                  palette=JACKET_CODE, param6=JACKET_CODE)]
    for kit in wear[WEAR:WEAR+4]:
        kit['param5'] = TOWN_SET
    game.save_simple('wearset.json', wear)
    players = game.doc('unitbase.json')['entries']
    for player in players:
        if player['unitNo'] in UNITS:
            player['defaultWearNo'] = JACKET
    game.save_simple('unitbase.json', players)
    folder = DATA / 'model/char/ptb'
    (folder / 'ptb005105.nsbtx').write_bytes(jacket_texture())
    manifest = folder / 'pack.json'
    contents = manifest.read_text()
    if 'ptb005105.nsbtx' not in contents:
        before = '        {"code": 5201,'
        assert before in contents
        entry = '        {"code": 5105, "file": "ptb005105.nsbtx"},\n'
        manifest.write_text(contents.replace(before, entry + before))
    with tempfile.TemporaryDirectory() as temp:
        portraits(Path(temp))
    sprites('ppb')
    sprites('pcb')


if __name__ == '__main__':
    install()
