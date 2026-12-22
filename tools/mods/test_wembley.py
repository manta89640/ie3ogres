"""Verify the Wembley resources and the final two English club fixtures in the mod build."""
import struct

from test_st_marys import BUILT, check_stadium
from wembley import WEMBLEY, stadium


def test_wembley():
    games = (BUILT / 'logic/games.dat').read_bytes()
    fixtures = list(struct.iter_unpack('<H2xHH10xH28x', games))
    route = (BUILT / 'logic/PracticeGame11F.dat').read_bytes()
    assert [i for i, row in enumerate(fixtures) if row[1] == WEMBLEY.field] == [710, 711]
    for match, team, slot, kit, music in ((710, 677, 25, 567, 1), (711, 678, 26, 565, 37)):
        assert fixtures[match] == (team, WEMBLEY.field, kit, music)
        assert struct.unpack_from('<H48xH', route, slot*74+10) == (team, match)

    mesh = stadium()
    assert len(mesh['screen']) == 2
    assert all(pos[2] < -105 for pos, _, _ in mesh['screen'][0])
    assert all(pos[2] > 105 for pos, _, _ in mesh['screen'][1])
    assert all(pos[0] > 68 for name in ('royal', 'lattice') for panel in mesh[name] for pos, _, _ in panel)
    sheets = {'roof', 'truss', 'lattice', 'terrace', 'suites', 'ribbon', 'royal', 'screen'}
    textures = check_stadium(WEMBLEY, mesh, 358013, sheets)
    assert 'letters' not in textures
    assert all(textures[key]['transparent0'] for key in ('truss', 'lattice'))


if __name__ == '__main__':
    test_wembley()
    print('Wembley field, Arsenal and Manchester City fixtures, geometry and textures passed')
