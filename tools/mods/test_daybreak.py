"""Check the rooftop resources and their DS geometry and palette limits."""
import struct

from daybreak import DAYBREAK, skyline, stadium
from stadium import OBJECTS, model, nsbmd, nsbtx
from test_st_marys import BUILT, check_stadium, packed


def test_daybreak():
    mesh = stadium()
    sheets = {'birth', 'dawn', 'dream', 'radio', 'windows', 'sky', 'strip', 'girder', 'rail',
              'love', 'club', 'city', 'beacon', 'tower'}
    textures = check_stadium(DAYBREAK, mesh, 358014, sheets, night=True)
    assert (textures['sky']['width'], textures['sky']['height']) == (256, 128)
    cap = [face for face in skyline() if len(face) == 3]
    assert len({uv for face in cap for _, uv, _ in face}) == 1
    assert {name for name, t in textures.items() if t['format'] == 1} == {'birth', 'dawn'}
    assert 'rain' not in textures and textures['beacon']['transparent0']
    assert {name for name, t in textures.items() if t['format'] == 6} == {'halo', 'reflection'}
    assert len(mesh['beacon']) == 4
    for panel in mesh['beacon']:
        assert {v for _, (_, v), _ in panel} == {0, 6}
    assert len(mesh['reflection']) == 20
    for panel in mesh['reflection']:
        assert all(0 < p[1] < .25 for p, _, _ in panel)
        assert any(all(limit < sign*p[axis] <= limit+17 for p, _, _ in panel)
                   for axis, limit in ((0, 68), (2, 105)) for sign in (-1, 1))
    tex = textures['reflection']
    data = packed('mv_nsbtx', 358014)
    block = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    start = block['texData'] + tex['offset']
    opacity = [v >> 3 for v in data[start:start+tex['width']*tex['height']]]
    assert 0 < max(opacity) <= 8
    assert not any(opacity[:tex['width']] + opacity[-tex['width']:])
    assert len(mesh['birth']) == 4 and len(mesh['dawn']) == 8
    for name in sheets - {'sky'}:
        for panel in mesh[name]:
            assert all(abs(x) > 68 or abs(z) > 105 for (x, y, z), uv, color in panel)
    stock = (OBJECTS / 'mf_nsbmd/mf04g11.nsbmd').read_bytes()
    overhead = packed('mf_nsbmd', 358014)

    def layout(data):
        field = nsbmd.parse(data)['models'][0]
        return [(pos, uv) for shape in field['shapes']
                for tri in nsbmd.run_display_list(shape['dl'], field['posScale'], None)
                for pos, uv, *_ in tri]

    assert layout(stock) == layout(overhead)
    original = model.decode(stock)['tex0']
    match = model.decode(overhead)['tex0']
    assert match['palData'][:32] != original['palData'][:32]
    for offset in (0, 32):
        r, g, b, _ = nsbtx.bgr555(struct.unpack_from('<H', match['palData'], offset+8)[0])
        assert b > max(r, g)
    games = (BUILT / 'logic/games.dat').read_bytes()
    fixtures = list(struct.iter_unpack('<H2xH42x', games))
    assert [i for i, (_, field) in enumerate(fixtures) if field == DAYBREAK.field] == [702, 705, 712]
    assert fixtures[712] == (669, DAYBREAK.field)
    route = (BUILT / 'logic/PracticeGame10F.dat').read_bytes()
    for slot, match, team in ((23, 702, 669), (28, 705, 672)):
        assert struct.unpack_from('<H48xH', route, slot*74+10) == (team, match)
        assert fixtures[match] == (team, DAYBREAK.field)


if __name__ == '__main__':
    test_daybreak()
    print('Daybreak field, Shroud fixtures, touchlines, geometry, textures and palettes passed')
