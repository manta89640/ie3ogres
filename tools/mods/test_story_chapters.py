"""Play each chapter ending in melonDS and cold-boot its in-game save on the release ROM."""
import argparse
import struct
import tempfile
from multiprocessing import get_context
from pathlib import Path

import iesave
from great_valley import FORMATION, GARRISON, RAIOU_INFERNO, ROOT, TEAM, TWIN_RAION, UNITS, WEAR, YOROI
from great_valley_story import call, encode, expr, functions, ssd, story, text
from gv_fields import DEPARTURE, FINALS_LEVEL, finals_recruits
from ingame_capture import A, START, OpeningMatchReplay
from mirror_leo import LEO
from test_mod_save import install_events, opening_events

ROM = ROOT / 'build/ie3ogre.jp.nds'
SAVE_SIZE = 65536
# Last event, incoming map change and event counter. Some events start on entry.
ENDINGS = [
    (32011830, 'mr88i23', 40), (32022000, 'mr25b02', 40),
    (32031200, 'mr07b03', 40), (32041700, None, 0),
    (32052400, 'mr09b02', 60), (32061880, 'mr88i22', 120),
    (32071600, 'mr22i03', 10), (32081300, None, 0),
    (32091800, None, 0), (32109000, None, 0),
]
CHECKPOINTS = (10040, 20150, 30200, 40200, 50200, 60200, 70200, 80200, 90200, 100200, 110200)
ANNOUNCEMENT = len(ENDINGS) + 1
SELECTOR = 999999
SCRIPT = 'data.EventData.script.'


def build_fixture(directory):
    paths = [directory / name for name in ('eve.pkb', 'eve.pkh')]
    opening_events_data = opening_events()
    for path in paths:
        path.write_bytes(opening_events_data[path.suffix[1:]])
    opening = dict(story.read_archive(*paths))[story.CHAPTER_1]
    tree = text.tree_from_insts(ssd.parse(opening, False))
    blocks = {tree[i]['args'][0]['int']: tree[j]['block'] for i, _, j in functions(tree)}
    # The historical opening shortcut also recruited the original Japan squad.
    blocks[146][:] = [node for node in blocks[146]
                      if node.get('op') not in (0x403E, 0x4073, 0x40D1)
                      or node['args'][0]['int'] in UNITS[:11]]
    assert blocks[146][-2] == call(0x4019, {'str': 'mr02b09'})
    # Load a real field before exiting. Map teardown assumes its archive handles are open.
    blocks[146][-2:] = [call(0x201b, 10040), call(0x4019, {'str': 'mr88b41'}), call(0x4108, 38)]
    dispatch = [call(0x3002, 60), call(0x201a, SELECTOR)]
    for choice, (event, destination, count) in enumerate(ENDINGS + [(32041600, 'mr07b03', 40)], 1):
        chapter = 4 if choice == ANNOUNCEMENT else choice
        progress = 41600 if choice == ANNOUNCEMENT else chapter * 10000 + 9000
        branch = [call(0x4063, chapter), call(0x7001, {'ptr': 'G6'}, 31000000 + chapter * 10000),
                  call(0x201b, progress), call(0x201a, count)]
        if chapter >= 4 and choice != ANNOUNCEMENT:
            branch.extend(finals_recruits())
        if chapter >= 8:
            # Skipping Shroud would trigger move recovery on the first reload.
            branch.extend([call(0x4059, YOROI, GARRISON), call(0x4059, LEO, TWIN_RAION),
                           call(0x4059, LEO, RAIOU_INFERNO)])
        if destination:
            branch.append(call(0x4090, {'str': destination}, -1, *[{'fixed': 0.0}] * 4))
        branch.append(call(0x2010, event))
        dispatch.extend([call(0x6008, expr(0x7003, {'var': 'G8'}, SELECTOR + choice)), {'block': branch}])
    blocks[143][:] = dispatch
    records = dict(story.read_archive(*(story.SCRIPTS / path.name for path in paths)))
    records[story.CHAPTER_1] = encode(tree)
    story.pack(records.items(), *paths)
    rom = directory / 'chapters.nds'
    install_events(rom, {p.suffix[1:]: p.read_bytes() for p in paths})
    return rom


class StoryReplay(OpeningMatchReplay):
    def __init__(self, rom):
        super().__init__(rom)
        self.boot = self.save()[1]
        marker = struct.pack('<I', SAVE_SIZE) + b'\xff' * SAVE_SIZE
        assert self.boot.count(marker) == 1, 'Unexpected melonDS cartridge state layout'
        self.save_offset = self.boot.index(marker) + 4

    def tap(self, x, y, wait=0):
        for _ in range(4):
            self.frame(0, (x, y))
        self.run(12 + wait)

    def press(self, key=A, count=1):
        for _ in range(count):
            self.run(3, key)
            self.run(7)

    def title(self):
        self.run(180)
        self.tap(124, 106, 811)
        self.press(START)
        self.run(130)
        self.tap(100, 100, 240)
        self.tap(120, 94)

    def new_game(self):
        self.title()
        self.run(100)
        self.tap(120, 100, 65)
        self.tap(120, 100, 40)
        self.tap(32, 64)
        self.tap(73, 173)

    def prologue(self):
        self.new_game()
        self.run(315)
        self.press(A, 160)
        self.press(START)
        self.press(A, 140)

    def ending(self, start, chapter):
        self.load(start)
        marker = struct.pack('<HBBII', 0x201a, 1, 1, 1, SELECTOR)
        for _ in range(80):
            self.run(2)
            ram = bytes(self.mv)
            if marker in ram:
                assert ram.count(marker) == 1
                struct.pack_into('<I', self.mv, ram.index(marker) + 8, SELECTOR + chapter)
                break
        else:
            raise AssertionError('Chapter selector did not load')

        target = (struct.pack('<II', DEPARTURE, 31040000) if chapter == ANNOUNCEMENT else
                  struct.pack('<II', CHECKPOINTS[chapter], 31000000 + (chapter + 1) * 10000))
        for step in range(1, 101):
            self.press()
            self.press(START if step % 2 == 0 else A)
            self.press(A, 48)
            if target in bytes(self.mv):
                self.press(A, 120)
                return
        raise AssertionError(f'Chapter {chapter} did not advance')

    def write_save(self, overwrite=False):
        self.tap(239, 14, 70)
        self.tap(43, 111, 190)
        self.tap(123, 93, 90 if overwrite else 545)
        if overwrite:
            self.tap(80, 154, 470)
        return self.save()[1][self.save_offset:self.save_offset + SAVE_SIZE]

    def resume(self, cart):
        assert len(cart) == SAVE_SIZE
        offset = self.save_offset
        # Transfer only cartridge bytes to a fresh machine before choosing Continue.
        self.load((0, self.boot[:offset] + cart + self.boot[offset + SAVE_SIZE:]))
        self.seeded = False
        self.title()
        self.run(160)
        self.tap(123, 76, 280)
        self.tap(126, 116, 290)
        self.tap(120, 110, 360)


def checkpoint(cart, chapter, departure=False):
    fields = iesave.parse(cart)
    assert fields['_copy'] is not None, (chapter, fields['_problems'])
    assert fields['head.chapterNo'] == fields['data.saveGameData.userData.chapterNo'] == chapter
    assert fields[SCRIPT + 'variable[5]'] == (DEPARTURE if departure else CHECKPOINTS[chapter - 1]), chapter
    assert fields[SCRIPT + 'variable[6]'] == fields[SCRIPT + 'file[2].code'] == 31000000 + chapter * 10000
    if chapter == 1:
        assert fields['head.PartyUnitNo[0]'] == 2470
    else:
        count = 16 if departure or chapter >= 5 else 11
        assert fields['head.teamMems'] == fields['head.stockMems'] == count
        assert {fields[f'data.UnitData.unit_save[{i}].unitNo'] for i in range(count)} == set(UNITS[:count])
        assert all(fields[f'data.TeamData.team_member[0].unitno_[{i}]'] == 0 for i in range(count, 16))
        team = 'data.TeamData.team_info.'
        assert fields[team + 'tir.teamNo'] == TEAM and fields[team + 'tir.wearNo_'] == WEAR
        assert fields[team + 'tir.fmtNormal'] == fields[team + 'fmtWc'] == FORMATION
        for i, unit in enumerate(UNITS[:count]):
            assert fields[f'data.TeamData.team_member[0].unitno_[{i}]'] == unit, (chapter, i)
    if departure:
        for i in range(11, 16):
            assert fields[f'data.UnitData.unit_save[{i}].lv'] == FINALS_LEVEL
    if chapter == 11:
        assert fields[SCRIPT + 'variable[11]'] == 1
    return fields


def stage(rom, directory, chapters):
    replay = StoryReplay(rom)
    replay.new_game()
    start = replay.save()
    if 5 in chapters:
        replay.ending(start, ANNOUNCEMENT)
        cart = replay.write_save()
        checkpoint(cart, 4, departure=True)
        (directory / 'departure.sav').write_bytes(cart)
        print('Kudou announced the five players and saved all 16 before the airport', flush=True)
    for chapter in chapters:
        replay.ending(start, chapter - 1)
        cart = replay.write_save()
        checkpoint(cart, chapter)
        (directory / f'{chapter}.sav').write_bytes(cart)
        print(f'Chapter {chapter - 1} advanced and saved at {CHECKPOINTS[chapter - 1]}', flush=True)


def verify(replay, cart, chapter, departure=False):
    before = checkpoint(cart, chapter, departure)
    replay.resume(cart)
    after = checkpoint(replay.write_save(overwrite=True), chapter, departure)
    assert after['_problems'] == {0: [], 1: []}, after['_problems']
    assert after['info.cnt'] == before['info.cnt'] + 1 and after['_copy'] != before['_copy']
    assert after['head.playTime'] > before['head.playTime']
    prefixes = ('data.TeamData.', 'data.UnitData.', 'data.saveGameData.', 'data.EventData.',
                'data.AdventureData.MiniMapInfo.base.mapfile[')
    changes = [key for key in before if key.startswith(prefixes) and before[key] != after[key]
               and key != 'data.saveGameData.userData.playTime']
    assert not changes, (chapter, changes[:10])
    print(f'Chapter {chapter} loaded and saved again on the release ROM', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chapters', nargs='*', type=int, help='Destination chapters (1 to 11, default all)')
    args = parser.parse_args()
    chapters = args.chapters or list(range(1, 12))
    if not all(1 <= chapter <= 11 for chapter in chapters):
        parser.error('Choose destination chapters from 1 to 11')
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        later = [chapter for chapter in chapters if chapter > 1]
        if later:
            fixture = build_fixture(directory)
            worker = get_context('spawn').Process(target=stage, args=(fixture, directory, later))
            worker.start()
            worker.join()
            if worker.exitcode:
                raise RuntimeError('Chapter staging failed')
        replay = StoryReplay(ROM)
        if 1 in chapters:
            replay.prologue()
            verify(replay, replay.write_save(), 1)
        if 5 in later:
            verify(replay, (directory / 'departure.sav').read_bytes(), 4, departure=True)
        for chapter in later:
            verify(replay, (directory / f'{chapter}.sav').read_bytes(), chapter)


if __name__ == '__main__':
    main()
