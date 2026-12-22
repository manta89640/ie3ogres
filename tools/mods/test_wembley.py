"""Verify the Wembley resources and the England and club fixtures in the mod build."""
import struct

from test_st_marys import BUILT, check_stadium
from wembley import WEMBLEY, stadium


def test_wembley():
    games = (BUILT / 'logic/games.dat').read_bytes()
    fixtures = list(struct.iter_unpack('<H2xH42x', games))
    assert [i for i, row in enumerate(fixtures) if row[1] == WEMBLEY.field] == [703, 704, 710, 711]
    for board, slot, match, team in ((10, 26, 703, 670), (10, 27, 704, 671),
                                     (11, 25, 710, 677), (11, 26, 711, 678)):
        route = (BUILT / f'logic/PracticeGame{board}F.dat').read_bytes()
        assert fixtures[match] == (team, WEMBLEY.field)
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
    print('Wembley field, England and English club fixtures, geometry and textures passed')
