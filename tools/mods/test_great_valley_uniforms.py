"""Check Great Valley's vanilla kit layouts and shared portrait and shirt colors."""
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'files/data_iz'
sys.path.insert(0, str(ROOT / 'tools/editor'))

from nitro import nsbtx
from great_valley import JACKET, TOWN_SET, UNITS, WEAR, GameData
from hissatsu_kit import read_png
from gv_jacket import JACKET_CODE, JAPAN_JACKET, jacket_texture
from story_archive import read_archive


def portrait_palettes():
    header = (DATA / 'face2d/ppu.pkh').read_bytes()
    payload = (DATA / 'face2d/ppu.pkb').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    keys = struct.unpack_from(f'<{count}I', header, 48)
    return dict(zip(keys, struct.iter_unpack('<16H', payload), strict=True))


def check_portraits(source, target, palette):
    folder = DATA / 'face2d/fab'
    bodies = sorted(folder.glob(f'fab{source:04}*.png'))
    assert len(bodies) == 7
    for body in bodies:
        original = body.read_bytes()
        edited = (folder / body.name.replace(f'fab{source:04}', f'fab{target}')).read_bytes()
        start = original.index(b'PLTE') + 4
        assert edited[:start + 3] == original[:start + 3], body
        assert edited[start + 36:start + 48] == original[start + 36:start + 48], body
        assert edited[start + 52:] == original[start + 52:], body
        colors = struct.iter_unpack('BBB', edited[start + 3:start + 36])
        assert tuple((r >> 3) | (g >> 3) << 5 | (b >> 3) << 10 for r, g, b in colors) == palette[1:12], body


def texture(code):
    data = (DATA / f'model/char/ptb/ptb{code:06}.nsbtx').read_bytes()
    return nsbtx.read_tex0(data, nsbtx.find_tex0(data))


def indices(kit, name):
    image = kit['textures'][name]
    assert image['format'] == 3
    start = kit['texData'] + image['offset']
    return kit['data'][start:start + image['width'] * image['height'] // 2]


def test_great_valley_uniforms():
    palettes = portrait_palettes()
    wear = json.loads((DATA / 'logic/wearset.json').read_text())['entries']
    for source, home, shirt_slots in (
        (3801, 5101, (6, 8, 10, 12, 15, 3, 4, 5, 2, 1, 0)),
        (1502, 5102, (0, 1, 2, 3, 4, 5, 6, 7, 10, 13, 15)),
    ):
        check_portraits(source, home, palettes[home])
        stock = texture(source)
        base = next(row for row in wear if row['teamNo'] * 100 + row['param9'] == source)
        for code in (home, home + 2):
            row, = (row for row in wear[WEAR:WEAR+4] if row['palette'] == code)
            assert [r['kind'] for r in wear if r['palette'] == code] == [row['kind'], (row['kind']+1)%4+1]
            assert row['teamNo'] * 100 + row['param9'] == code
            assert row['teamNo'] * 100 + row['type'] == home
            assert (row['param4'], row['param8']) == (base['param4'], base['param8'])
            kit = texture(code)
            assert kit['textures'] == stock['textures']
            for name in kit['textures'].keys() - {'sch00'}:
                assert indices(kit, name) == indices(stock, name), (code, name)
            offset = kit['palData'] + kit['palettes']['uni00_pl']
            shirt = struct.unpack_from('<16H', kit['data'], offset)
            assert tuple(shirt[i] for i in shirt_slots) == palettes[code][1:12], code


def test_jacket():
    game = GameData()
    wear = game.doc('wearset.json')['entries']
    row = wear[JACKET]
    assert row == dict(wear[JAPAN_JACKET], teamNo=51, param5=TOWN_SET, palette=JACKET_CODE, param6=JACKET_CODE)
    assert (row['param4'], row['param8']) == (82, 97)
    portraits = portrait_palettes()
    folder = DATA / 'face2d/fab'
    for body in folder.glob('fab1511*.png'):
        _, _, stock, original = read_png(body)
        _, _, jacket, palette = read_png(folder / f'fab{JACKET_CODE}{body.name[7:]}')
        assert original[:1] + original[12:] == palette[:1] + palette[12:]
        assert tuple((r >> 3) | (g >> 3) << 5 | (b >> 3) << 10 for r, g, b in palette) == portraits[JACKET_CODE]
        assert jacket != stock
        for before, after in zip(stock, jacket, strict=True):
            for src, dst in zip(before, after, strict=True):
                assert src == dst or (2 <= src <= 11 and 2 <= dst <= 11)
        gold = [(x, y) for y, line in enumerate(jacket) for x, c in enumerate(line) if c in (8, 9)]
        assert len(gold) > 10 and max(y for x, y in gold) >= 60
    kit = texture(5105)
    assert kit['data'] == jacket_texture()
    stock = texture(1505)
    assert kit['textures'] == stock['textures']
    for name in kit['textures']:
        assert (indices(kit, name) != indices(stock, name)) == (name in ('sch00', 'uni00'))
    players = [r for r in game.doc('unitbase.json')['entries'] if r['unitNo'] in UNITS]
    assert len(players) == len(UNITS) and all(p['defaultWearNo'] == JACKET for p in players)
    models = ROOT / 'build/files/data_iz/model/char'
    shapes = {0, 1, 4, 5, 100, 102, 200}
    assert all(p['bodyType']*100 + p['bodyNo'] in shapes for p in players)
    for detail in ('pbb', 'psb'):
        archive = dict(read_archive(models / (detail+'.pkb'), models / (detail+'.pkh')))
        for shape in shapes:
            code = row['param8']*10000 + shape
            assert archive[code] == (DATA / 'model/char' / detail / f'{detail}{code:06}.nsbmd').read_bytes()


if __name__ == '__main__':
    test_jacket()
    test_great_valley_uniforms()
    print('Great Valley uniform checks passed')
