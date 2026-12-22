"""Validate Portsmouth’s league fixture and the separately packed Fratton Park resources."""
import struct

from PIL import Image

from fratton_park import FRATTON_PARK, stadium
from test_st_marys import BUILT, check_stadium


def test_fratton_park():
    games = (BUILT / 'logic/games.dat').read_bytes()
    fixtures = list(struct.iter_unpack('<H2xH42x', games))
    assert fixtures[707] == (674, FRATTON_PARK.field)
    assert [i for i, (_, field) in enumerate(fixtures) if field == FRATTON_PARK.field] == [707]
    route = (BUILT / 'logic/PracticeGame11F.dat').read_bytes()
    assert struct.unpack_from('<H48xH', route, 22*74+10) == (674, 707)
    mesh = stadium()
    assert min(p[2] for poly in mesh['home'] for p, _, _ in poly) < -105
    assert max(p[2] for poly in mesh['away'] for p, _, _ in poly) > 105
    dial = [p for p, _, _ in mesh['clock'][0]]
    assert all(x < -68 for x, _, _ in dial)
    assert dial[2][1] - dial[1][1] == abs(dial[1][2] - dial[0][2])
    sheets = {'clock', 'gable', 'legend', 'crescent', 'screen', 'terrace', 'beam'}
    textures = check_stadium(FRATTON_PARK, mesh, 358012, sheets)
    assert not textures['terrace']['transparent0']
    for emblem in ('legend', 'crescent'):
        assert textures[emblem]['transparent0']
        with Image.open(FRATTON_PARK.art / f'{emblem}.png') as seats:
            assert seats.histogram()[0] > seats.width * seats.height // 4
            assert seats.getpixel((seats.width // 2, seats.height // 2)) != 0
    assert textures['clock']['transparent0']
    with Image.open(FRATTON_PARK.art / 'clock.png') as clock:
        face = clock.convert('RGBA').getchannel('A')
        assert face.getbbox() == (0, 0, clock.width, clock.height)
        assert face.getpixel((0, 0)) == 0
        assert face.tobytes() == face.transpose(Image.Transpose.ROTATE_90).tobytes()


if __name__ == '__main__':
    test_fratton_park()
    print('Portsmouth fixture and Fratton Park assets passed')
