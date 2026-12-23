"""Check rain on the live pitch in headless melonDS."""
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from daybreak import DAYBREAK
from ingame_capture import OpeningMatchReplay, SCREEN, play_opening_match
from ndscore import L, R
from test_mod_save import opening_fixture


class DaybreakReplay(OpeningMatchReplay):
    def frame(self, keys=0, touch=None):
        if 1720 < self.frame_no < 2600:
            keys |= L | R
        super().frame(keys, touch)


def test_match_rain():
    with TemporaryDirectory() as folder:
        rom = Path(folder) / 'daybreak.nds'
        opening_fixture(rom)
        core = DaybreakReplay(rom)
        play_opening_match(core)
        assert core.bytes(core.address('gFieldEnvData'), 8) == DAYBREAK.match.encode() + b'\0'
        stats = core.address('gRenderStats')
        assert core.bytes(stats+4, 12) == bytes(12)

        # The action menu holds the camera still with an empty patch of turf between players.
        core.run(100)
        patches = set()
        for _ in range(50):
            core.run(2)
            pitch = Image.frombytes('RGBA', (256, 192), core.video()[SCREEN:], 'raw', 'BGRA')
            patches.add(pitch.crop((56, 40, 151, 118)).convert('L').tobytes())
        assert len(patches) >= 40, 'No sustained rain on the overhead pitch'
        assert core.bytes(stats+4, 12) == bytes(12)
        print('Daybreak match rain:', len(patches), 'distinct frames')


if __name__ == '__main__':
    test_match_rain()
