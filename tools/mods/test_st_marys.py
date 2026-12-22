"""Verify the stadium packed into the mod and the fixtures that use it."""
import struct

from PIL import Image

from st_marys import ST_MARYS, stadium
from stadium import DATA, OBJECTS
from actscript.build import read_archive
from nitro import effectmodel, model, nsbmd, nsbtx

BUILT = DATA.parents[1] / 'build/files/data_iz'


def packed(name, code):
    folder = BUILT / 'model/obj'
    entries = read_archive(folder / (name + '.pkb'), folder / (name + '.pkh'))
    assert len(dict(entries)) == len(entries)
    return dict(entries)[code]


def geometry_counts(stage):
    return struct.unpack_from('<HH', model.decode(stage)['models'][0]['info'], 16)


def check_stadium(ground, surfaces, code, sheets):
    fields = (BUILT / 'logic/fieldinf.dat').read_bytes()
    assert fields[ground.field*384:(ground.field+1)*384] == ground.field_record(fields)
    match = packed('mf_nsbmd', code)
    assert match == ground.overhead()
    original = model.decode((OBJECTS / 'mf_nsbmd/mf04g11.nsbmd').read_bytes())['tex0']
    overhead = model.decode(match)['tex0']
    grass_size = (original['textures'][1]['param'] & 0xffff) * 8
    assert overhead['texData'][:grass_size] == original['texData'][:grass_size]
    assert overhead['palData'][:32] == original['palData'][:32]
    assert nsbmd.parse(match)['models'][0]['name'] == ground.match
    stage, textures = packed('mv_nsbmd', code), packed('mv_nsbtx', code)
    assert (stage, textures) == ground.stage_files(surfaces)
    mesh = nsbmd.parse(stage)['models'][0]
    assert [n['name'] for n in mesh['nodes']] == [ground.stage, 'goal', 'tenkyu']
    block = nsbtx.read_tex0(textures, nsbtx.find_tex0(textures))
    assert len(textures) <= (OBJECTS / 'mv_nsbtx/mv04g11.nsbtx').stat().st_size
    reference = (OBJECTS / 'mv_nsbmd/mv04g11.nsbmd').read_bytes()
    assert len(stage) <= len(reference)
    assert all(n <= limit for n, limit in zip(geometry_counts(stage), geometry_counts(reference)))
    assert sheets <= block['textures'].keys()
    for draw in nsbmd.run_sbc(mesh)[2]:
        material = mesh['materials'][draw['material']]
        node = {'net': 1, 'posts': 1, 'sky': 2}.get(material['texture'], 0)
        assert draw['node'] == node
        assert material['palette'] in block['palettes']
        tex = block['textures'][material['texture']]
        assert (material['width'], material['height']) == (tex['width'], tex['height'])
        shape = mesh['shapes'][draw['shape']]
        triangles = nsbmd.run_display_list(shape['dl'], mesh['posScale'], None)
        assert triangles
        if node == 0:
            size = tex['width'], tex['height']
            full = effectmodel.display_list(surfaces[material['texture']], mesh['posScale'], size)
            assert triangles == nsbmd.run_display_list(full, mesh['posScale'], None)
    return block['textures']


def test_stadium():
    games = (BUILT / 'logic/games.dat').read_bytes()
    for match in (706, 708, 709):
        assert struct.unpack_from('<H', games, match*48+4)[0] == ST_MARYS.field
    assert struct.unpack_from('<H', games, 79*48+4)[0] == 102
    sheets = {'northam', 'chapel', 'screen', 'terrace', 'canopy', 'housing', 'entry', 'fence'}
    textures = check_stadium(ST_MARYS, stadium(), 358011, sheets)
    assert not textures['terrace']['transparent0']
    for lettering in ('northam', 'chapel'):
        assert textures[lettering]['transparent0']
        with Image.open(ST_MARYS.art / f'{lettering}.png') as seats:
            left, top, right, bottom = seats.getbbox()
            assert 0 < left < right < seats.width and 0 < top < bottom < seats.height
            assert seats.histogram()[0] > seats.width * seats.height // 2


if __name__ == '__main__':
    test_stadium()
    print("St Mary's field, fixtures, geometry and textures passed")
