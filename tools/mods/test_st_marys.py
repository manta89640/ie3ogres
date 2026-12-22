"""Verify the stadium packed into the mod and the fixtures that use it."""
import struct

from st_marys import DATA, OBJECTS, FIELD, MATCH, STAGE, field_record, overhead, stage_files
from actscript.build import read_archive
from nitro import nsbmd, nsbtx

BUILT = DATA.parents[1] / 'build/files/data_iz'


def packed(name):
    folder = BUILT / 'model/obj'
    entries = read_archive(folder / (name + '.pkb'), folder / (name + '.pkh'))
    assert entries[-1][0] == 358011
    assert len(dict(entries)) == len(entries)
    return entries[-1][1]


def test_stadium():
    fields = (BUILT / 'logic/fieldinf.dat').read_bytes()
    assert fields[FIELD*384:(FIELD+1)*384] == field_record(fields)
    games = (BUILT / 'logic/games.dat').read_bytes()
    for match in (703, 704):
        assert struct.unpack_from('<H', games, match*48+4)[0] == FIELD
    assert struct.unpack_from('<H', games, 79*48+4)[0] == 102
    match = packed('mf_nsbmd')
    assert match == overhead()
    assert nsbmd.parse(match)['models'][0]['name'] == MATCH
    stage, textures = packed('mv_nsbmd'), packed('mv_nsbtx')
    assert (stage, textures) == stage_files()
    mesh = nsbmd.parse(stage)['models'][0]
    assert [n['name'] for n in mesh['nodes']] == [STAGE, 'goal', 'tenkyu']
    block = nsbtx.read_tex0(textures, nsbtx.find_tex0(textures))
    assert len(textures) <= (OBJECTS / 'mv_nsbtx/mv04g11.nsbtx').stat().st_size
    assert len(stage) <= (OBJECTS / 'mv_nsbmd/mv04g11.nsbmd').stat().st_size
    assert {'northam', 'chapel', 'screen', 'terrace', 'canopy'} <= block['textures'].keys()
    for draw in nsbmd.run_sbc(mesh)[2]:
        material = mesh['materials'][draw['material']]
        node = {'net': 1, 'posts': 1, 'sky': 2}.get(material['texture'], 0)
        assert draw['node'] == node
        assert material['palette'] in block['palettes']
        tex = block['textures'][material['texture']]
        assert (material['width'], material['height']) == (tex['width'], tex['height'])
        shape = mesh['shapes'][draw['shape']]
        assert nsbmd.run_display_list(shape['dl'], mesh['posScale'], None)


if __name__ == '__main__':
    test_stadium()
    print("St Mary's field, fixtures, geometry and textures passed")
