"""Build St Mary's from indexed PNGs and a parametric bowl. Run before make mod after art edits."""
import math
import struct
from collections import defaultdict
from pathlib import Path

from PIL import Image

from great_valley import DATA
from nitro import effectmodel, model, nitro, nsbmd, nsbtx

ART = Path(__file__).with_suffix('')
OBJECTS = DATA / 'model/obj'
FIELD = 151
MATCH, STAGE = 'mf99g11', 'mv99g11'


def texture(name):
    with Image.open(ART / (name + '.png')) as image:
        assert image.mode == 'P' and image.getextrema()[1] < 16
        assert image.info.get('transparency') in (None, 0)
        indices = image.tobytes()
        palette = bytes(image.getpalette()[:48]).ljust(48, b'\0')
        colors = [sum(((value * 31 + 127) // 255) << (5 * i) for i, value in enumerate(rgb))
                  for rgb in struct.iter_unpack('BBB', palette)]
        return dict(name=name, width=image.width, height=image.height, format=3,
                    texels=bytes(a | b << 4 for a, b in zip(indices[::2], indices[1::2])),
                    palette=struct.pack('<16H', *colors), transparent0='transparency' in image.info)


def stripe_grass(texels, height, colors, shade):
    # Keep the painted grass and white lines. Only shade the green palette ramp.
    ramp = [max(i-shade, 0) if i < colors else i for i in range(16)]
    for y in range(height):
        for x in range(64):
            if (x//16 + y*6//height) % 2:
                offset = y*64 + x
                lo, hi = texels[offset] & 15, texels[offset] >> 4
                texels[offset] = ramp[lo] | ramp[hi] << 4


def overhead():
    # Preserve the match camera's projection and the exact playable touchlines.
    doc = model.decode((OBJECTS / 'mf_nsbmd/mf04g11.nsbmd').read_bytes())
    field = doc['models'][0]
    field['name'] = field['nodes'][0]['name'] = MATCH
    block = doc['tex0']
    texels, palette = bytearray(block['texData']), bytearray(block['palData'])
    pitch, seats = block['textures']
    assert not pitch['param'] & 0xffff
    stripe_grass(texels, 196, 7, 1)
    tex = texture('dugouts')
    start = (seats['param'] & 0xffff) * 8
    texels[start:start+len(tex['texels'])] = tex['texels']
    start = next(p['offset'] for p in block['palettes'] if p['name'] == seats['name'] + '_pl')
    palette[start:start+32] = tex['palette']
    block.update(texData=bytes(texels), palData=bytes(palette))
    for group in (field['materials'], field['texturePairs'], field['palettePairs'],
                  block['textures'], block['palettes']):
        for entry in group:
            entry['name'] = entry['name'].replace('mf04g11', MATCH)
    return model.build(doc)


def stadium():
    surfaces = defaultdict(list)

    def panel(name, a, b, c, d, repeat=1, top=1, bottom=1, v0=0, v1=1):
        vertices = ((a, 0, v1, bottom), (b, repeat, v1, bottom), (c, repeat, v0, top), (d, 0, v0, top))
        if a == b:
            vertices = vertices[1:]
        surfaces[name].append([(p, (u, v), (light,)*3) for p, u, v, light in vertices])

    for left in (-68, 68):
        for end in (-105, 105):
            surfaces['pitch'].append([((x, 0, z), (u/128, v/256), (1, 1, 1)) for x, z, u, v in (
                (left, 0, 3, .8), (left, end, 3, 192.7), (0, end, 127.6, 192.7), (0, 0, 127.6, .8))])

    # Each stand runs left to right as seen from the centre spot.
    for side in range(4):
        length, depth, bays = (68, 105, 6) if side % 2 == 0 else (105, 68, 10)

        def point(x, y, distance):
            z = -depth - distance
            return ((x, y, z), (-z, y, x), (-x, y, -z), (z, y, -x))[side]

        def face(name, l, r, low, high, **options):
            panel(name, point(l, *low), point(r, *low), point(r, *high), point(l, *high), **options)

        def bay(a, b, count, corner=False):
            def strip(name, low, high, repeat=1, **options):
                panel(name, a(*low), b(*low), b(*high), a(*high), repeat, **options)

            strip('apron', (0, 0), (0, 12), count, top=.84)
            strip('carpet', (0, 12), (0, 19), count, top=.58)
            if side != 1 or corner:
                strip('boards', (0, 14), (3, 14.5), count)
            strip('carpet', (0, 19), (4, 19), count, bottom=.54)
            strip('terrace', (4, 19), (18, 42), count, bottom=1, top=.93, v0=.59)
            strip('terrace', (18, 42), (21, 47), count, bottom=.93, top=.72, v0=.5, v1=.59)
            strip('terrace', (21, 47), (40, 79), count, top=.54, bottom=.72, v1=.5)
            strip('boxes' if side == 1 and not corner else 'fascia', (40, 79), (48, 79), count, top=.59, bottom=.82)
            strip('canopy', (48, 79), (53, 15), count, bottom=.64)
            strip('truss', (52, 15), (64, 15), count)
            strip('fascia', (51, 15), (53, 15), count, bottom=.7)

        def rafter(at):
            panel('rib', at(45, 79), at(51, 15), at(53, 15), at(48, 79), 4)

        bay(lambda y, r: point(-length, y, r), lambda y, r: point(length, y, r), bays)
        for j in range(bays):
            x = length * (2*j/bays - 1)
            rafter(lambda y, r: point(x, y, r))
            if j and (side % 2 or abs(x) > 21):
                face('lamps', x-3, x+3, (47, 16), (53, 16))

        def corner_point(angle):
            return lambda y, r: point(length + r*math.sin(angle), y, r*math.cos(angle))

        for j in range(4):
            a, b = corner_point(j*math.pi/8), corner_point((j+1)*math.pi/8)
            bay(a, b, 1, True)
            if j % 2 == 0:
                rafter(a)

        if side % 2 == 0:
            span = 47 if side == 0 else 60
            face('northam' if side == 0 else 'chapel', -span, span, (22, 47), (39, 76), bottom=.83, top=.72)
            face('screen', -20, 20, (39, 14), (58, 14))
            for x in (-17, 17):
                face('rib', x-1, x+1, (43, 16), (59, 16))
        elif side == 1:
            for l, r in ((-length, -36), (36, length)):
                face('boards', l, r, (0, 14), (3, 14.5), repeat=3)
            face('tunnel', -9, 9, (0, 12), (9, 23))
            for l, r in ((-36, -9), (9, 36)):
                face('bench', l, r, (0, 12), (10, 27))
                face('boxes', l, r, (10, 27), (11, 23), repeat=2)
                for x in (l, r):
                    panel('carpet', point(x, 0, 12), point(x, 0, 18), point(x, 10, 27), point(x, 11, 23))
            face('carpet', -18, 18, (19, 41), (29, 57), bottom=.72)
            face('boxes', -16, 16, (20, 40), (25, 40))
            face('bench', -16, 16, (25, 40), (29, 56), repeat=2)
        else:
            for x in (-47, 47):
                face('white_seats', x-4, x+4, (4, 18), (40, 78), top=.58, bottom=.94)
            face('boxes', -13, 13, (32, 64), (39, 64), bottom=.72)
            face('canopy', -13, 13, (39, 64), (39, 78))

    return surfaces


def stock_texture(name, stage, index):
    data = (OBJECTS / f'mv_nsbtx/{stage}.nsbtx').read_bytes()
    block = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    key = f'{stage}t{index:02}'
    entry = block['textures'][key]
    assert entry['format'] == 3
    size = entry['width'] * entry['height'] // 2
    start = block['texData'] + entry['offset']
    palette = block['palData'] + block['palettes'][key + '_pl']
    return dict(entry, name=name, texels=data[start:start+size], palette=data[palette:palette+32])


def supporters():
    # Transparent areas in the seating sheets use the FFI crowd with the sheet's palette.
    crowd = stock_texture('crowd', 'mv03g11', 4)['texels']
    for name in ('terrace', 'northam', 'chapel'):
        sheet = texture(name)
        pixels = bytearray(sheet['texels'])
        for i, pair in enumerate(pixels):
            y, x = divmod(i, sheet['width']//2)
            fans = crowd[(y % 64)*32 + x % 32]
            pixels[i] = ((pair & 15) or (fans & 15)) | ((pair & 240) or (fans & 240))
        yield dict(sheet, texels=bytes(pixels), transparent0=False)


def fixtures(surfaces):
    # Keep the engine's separately hideable nets and daylight sky dome.
    stage = 'mv03g11'
    mesh = nsbmd.parse((OBJECTS / f'mv_nsbmd/{stage}.nsbmd').read_bytes())['models'][0]
    textures = {}
    for name, index in (('net', 45), ('posts', 44), ('sky', 47)):
        tex = textures[name] = stock_texture(name, stage, index)
        draw = next(d for d in nsbmd.run_sbc(mesh)[2]
                    if mesh['materials'][d['material']]['texture'] == f'{stage}t{index}')
        dl = mesh['shapes'][draw['shape']]['dl']
        offset = mesh['nodes'][draw['node']]['t']
        for tri in nsbmd.run_display_list(dl, mesh['posScale'], None):
            surfaces[name].append([(tuple(a+b for a, b in zip(pos, offset)),
                                    (u/tex['width'], v/tex['height']), color)
                                   for pos, (u, v), color, _, _ in tri])
    return textures


def stage_files():
    surfaces = stadium()
    bowl = list(surfaces)
    textures = fixtures(surfaces)
    textures['pitch'] = stock_texture('pitch', 'mv04g11', 2)
    grass = bytearray(textures['pitch']['texels'])
    stripe_grass(grass, 193, 10, 2)
    textures['pitch']['texels'] = bytes(grass)
    textures['apron'] = stock_texture('apron', 'mv04g11', 1)
    textures['lamps'] = stock_texture('lamps', 'mv08g11', 5)
    textures.update((sheet['name'], sheet) for sheet in supporters())
    parts = []
    for name, polygons in surfaces.items():
        if name not in textures:
            textures[name] = texture(name)
        parts.append(dict(name=name, texture=name, polygons=polygons, repeat=(True, True), polyId=63))
    doc = model.decode(effectmodel.build(STAGE, parts, list(textures.values())))
    scene = doc['models'][0]
    scene['nodes'] = [dict(name=n, record=effectmodel.IDENTITY_NODE) for n in (STAGE, 'goal', 'tenkyu')]
    info = bytearray(scene['info'])
    info[3] = 3
    scene['info'] = bytes(info)
    sbc = bytearray()
    indices = {part['name']: i for i, part in enumerate(parts)}
    for node, group in enumerate((bowl, ('net', 'posts'), ('sky',))):
        sbc.extend([0x26, 0, 0, 0, 0] if node == 0 else [0x46, node, 0, 0, 0])
        sbc.extend([2, node, 1, 0x0B])
        for name in group:
            i = indices[name]
            sbc.extend([4, i, 5, i])
        sbc.append(0x2B)
    scene['sbc'] = bytes(sbc) + b'\x01'
    tex = doc.pop('tex0')
    return model.build(dict(doc, tex0=None)), nitro.write_file(b'BTX0', 1, [model.build_tex0(tex)])


def field_record(data):
    record = bytearray(data[102*384:103*384])
    struct.pack_into('<16s16s', record, 0, MATCH.encode(), STAGE.encode())
    struct.pack_into('<24s', record, 144, 'セントメリーズ'.encode('cp932'))
    return record


def install():
    stage, textures = stage_files()
    (OBJECTS / f'mv_nsbmd/{STAGE}.nsbmd').write_bytes(stage)
    (OBJECTS / f'mv_nsbtx/{STAGE}.nsbtx').write_bytes(textures)
    (OBJECTS / f'mf_nsbmd/{MATCH}.nsbmd').write_bytes(overhead())
    path = DATA / 'logic/fieldinf.dat'
    data = bytearray(path.read_bytes())
    slot = slice(FIELD*384, (FIELD+1)*384)
    assert not any(data[slot]) or data[slot].startswith(MATCH.encode())
    data[slot] = field_record(data)
    path.write_bytes(data)


if __name__ == '__main__':
    install()
