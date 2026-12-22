"""Build match and cutscene stadium resources using IE3’s pitch, crowd, goals and sky."""
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import struct

from PIL import Image

from great_valley import DATA
from nitro import effectmodel, model, nitro, nsbmd, nsbtx

OBJECTS = DATA / 'model/obj'


def texture(art, name):
    with Image.open(art / (name + '.png')) as image:
        assert image.mode == 'P' and image.getextrema()[1] < 16
        assert image.info.get('transparency') in (None, 0)
        indices = image.tobytes()
        palette = bytes(image.getpalette()[:48]).ljust(48, b'\0')
        colors = [sum(((value * 31 + 127) // 255) << (5 * i) for i, value in enumerate(rgb))
                  for rgb in struct.iter_unpack('BBB', palette)]
        return dict(name=name, width=image.width, height=image.height, format=3,
                    texels=bytes(a | b << 4 for a, b in zip(indices[::2], indices[1::2])),
                    palette=struct.pack('<16H', *colors), transparent0='transparency' in image.info)


def pitch():
    surfaces = defaultdict(list)
    for left in (-68, 68):
        for end in (-105, 105):
            surfaces['pitch'].append([((x, 0, z), (u/128, v/256), (1, 1, 1)) for x, z, u, v in (
                (left, 0, 3, .8), (left, end, 3, 192.7), (0, end, 127.6, 192.7), (0, 0, 127.6, .8))])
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


def supporters(art):
    # Transparent areas in the seating sheets use the FFI crowd with the sheet's palette.
    crowd = stock_texture('crowd', 'mv03g11', 4)['texels']
    sheet = texture(art, 'terrace')
    pixels = bytearray(sheet['texels'])
    for i, pair in enumerate(pixels):
        y, x = divmod(i, sheet['width']//2)
        fans = crowd[(y % 64)*32 + x % 32]
        pixels[i] = ((pair & 15) or (fans & 15)) | ((pair & 240) or (fans & 240))
    return dict(sheet, texels=bytes(pixels), transparent0=False)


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


@dataclass(frozen=True)
class Stadium:
    field: int
    model_id: str
    label: str
    art: Path

    @property
    def match(self):
        return 'mf' + self.model_id

    @property
    def stage(self):
        return 'mv' + self.model_id

    def overhead(self):
        # Preserve the match camera's projection and the exact playable touchlines.
        doc = model.decode((OBJECTS / 'mf_nsbmd/mf04g11.nsbmd').read_bytes())
        field = doc['models'][0]
        field['name'] = field['nodes'][0]['name'] = self.match
        block = doc['tex0']
        texels, palette = bytearray(block['texData']), bytearray(block['palData'])
        seats = block['textures'][1]
        tex = texture(self.art, 'dugouts')
        start = (seats['param'] & 0xffff) * 8
        assert len(tex['texels']) == len(texels) - start
        texels[start:] = tex['texels']
        start = next(p['offset'] for p in block['palettes'] if p['name'] == seats['name'] + '_pl')
        palette[start:start+32] = tex['palette']
        block.update(texData=bytes(texels), palData=bytes(palette))
        for group in (field['materials'], field['texturePairs'], field['palettePairs'],
                      block['textures'], block['palettes']):
            for entry in group:
                entry['name'] = entry['name'].replace('mf04g11', self.match)
        return model.build(doc)

    def stage_files(self, surfaces):
        surfaces = defaultdict(list, surfaces)
        bowl = list(surfaces)
        textures = fixtures(surfaces)
        textures['pitch'] = stock_texture('pitch', 'mv04g11', 2)
        textures['apron'] = stock_texture('apron', 'mv04g11', 1)
        textures['lamps'] = stock_texture('lamps', 'mv08g11', 5)
        textures['terrace'] = supporters(self.art)
        parts = []
        for name, polygons in surfaces.items():
            if name not in textures:
                textures[name] = texture(self.art, name)
            parts.append(dict(name=name, texture=name, polygons=polygons, repeat=(True, True),
                              polyId=63, compactVertices=True))
        doc = model.decode(effectmodel.build(self.stage, parts, list(textures.values())))
        scene = doc['models'][0]
        scene['nodes'] = [dict(name=n, record=effectmodel.IDENTITY_NODE) for n in (self.stage, 'goal', 'tenkyu')]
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

    def field_record(self, data):
        record = bytearray(data[102*384:103*384])
        struct.pack_into('<16s16s', record, 0, self.match.encode(), self.stage.encode())
        struct.pack_into('<24s', record, 144, self.label.encode('cp932'))
        return record

    def install(self, surfaces):
        stage, textures = self.stage_files(surfaces)
        (OBJECTS / f'mv_nsbmd/{self.stage}.nsbmd').write_bytes(stage)
        (OBJECTS / f'mv_nsbtx/{self.stage}.nsbtx').write_bytes(textures)
        (OBJECTS / f'mf_nsbmd/{self.match}.nsbmd').write_bytes(self.overhead())
        path = DATA / 'logic/fieldinf.dat'
        data = bytearray(path.read_bytes())
        slot = slice(self.field*384, (self.field+1)*384)
        assert not any(data[slot]) or data[slot].startswith(self.match.encode())
        data[slot] = self.field_record(data)
        path.write_bytes(data)
