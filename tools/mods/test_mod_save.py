"""Round-trip Great Valley and both custom routes through the game's save schema."""
import argparse
import mmap
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path

import iesave
from great_valley import DATA, FORMATION, ROOT, TEAM, UNITS, WEAR, YOROI, ieutil


def check_save():
    lineup = UNITS[:11]
    fields = iesave.chapter1_candidate(lineup=lineup)
    team = 'data.TeamData.team_info.'
    game = 'data.saveGameData.'
    expected = {
        'head.teamMems': 11,
        team+'tir.teamNo': TEAM, team+'tir.wearNo_': WEAR, team+'tir.fmtNormal': FORMATION,
        team+'fmtWc': FORMATION, team+'tir.unitno_captain': YOROI,
        game+'cmd_binder[59]': 128, game+'vs_ground': 66,
        game+'matchResultData[0].result_ary[23].battleData': 1 << 5,
        game+'matchResultData[0].result_ary[32].battleData': (2 << 5) | 1,
        game+'matchResultData[0].result_ary[28].battleData': 1 << 5,
        game+'matchResultData[0].result_ary[29].battleData': (1 << 5) | (3 << 2),
        game+'matchResultData[0].result_ary[30].battleData': (2 << 5) | (2 << 2),
        game+'matchResultData[0].result_ary[31].battleData': (3 << 5) | (1 << 2),
        game+'matchResultData[0].result_ary[27].battleData': 1 << 5,
        game+'matchResultData[0].gameOK[0]': 0x7da << 21,
        game+'matchResultData[0].gameOK[1]': (1 << 27) | (1 << 29) | (1 << 30) | (1 << 31),
        game+'matchResultData[1].result_ary[26].battleData': 3 << 2,
        game+'matchResultData[1].result_ary[27].battleData': 2 << 13,
        game+'matchResultData[1].result_ary[28].battleData': (1 << 5) | (2 << 2),
        game+'matchResultData[1].gameOK[0]': (0x3f << 21) | (1 << 28),
        game+'matchResultData[1].gameOK[1]': (1 << 27) | (1 << 28),
    }
    for slot, unit in enumerate(lineup):
        expected[f'data.TeamData.team_member[0].unitno_[{slot}]'] = unit
    for slot, command in enumerate((479, 480, 481, 499)):
        expected[f'data.UnitData.unit_save[0].spCmd_[{slot}]'] = command
    saved = iesave.parse(iesave.build(fields | expected))
    assert saved['_problems'] == {0: [], 1: []}
    for path in ('head.teamname', team+'tir.nameWC'):
        assert iesave.get_string(saved, path) == 'グレイトヴァリー', path
    for key, value in expected.items():
        assert saved[key] == value, (key, saved[key], value)


def opening_fixture(rom):
    """Restore the opening-match shortcut in a temporary copy for the recorded inputs."""
    install_events(rom, opening_events())


def opening_events():
    return {ext: subprocess.check_output(
        ['git', 'show', f'a658a47eb:{(DATA / "script" / ("eve." + ext)).relative_to(ROOT)}'], cwd=ROOT)
        for ext in ('pkb', 'pkh')}


def install_events(rom, events):
    shutil.copyfile(ROOT / 'build/ie3ogre.jp.nds', rom)
    with rom.open('r+b') as file, mmap.mmap(file.fileno(), 0) as image:
        fat, size = struct.unpack_from('<II', image, 0x48)
        spans = list(struct.iter_unpack('<II', image[fat:fat+size]))
        end = max(stop for _, stop in spans)
        for ext in ('pkb', 'pkh'):
            path = DATA / 'script' / f'eve.{ext}'
            current = path.read_bytes()
            offset = image.find(current)
            assert offset > 0
            entry = spans.index((offset, offset + len(current)))
            fixture = events[ext]
            start = (end + 511) & ~511
            end = start + len(fixture)
            assert end <= len(image)
            image[start:end] = fixture
            struct.pack_into('<II', image, fat + entry * 8, start, end)


def enable_binder_boundary_move(rom):
    """Let Yuge learn his level 15 move at recruitment in the temporary replay only."""
    logic = ROOT / 'build/files/data_iz/logic'
    units = [unit for unit, in struct.iter_unpack('<H', (logic / 'unitno.dat').read_bytes())]
    stats = (logic / 'unitstat.dat').read_bytes()
    start = units.index(2570) * 72
    record = ieutil.decrypt_dat(stats[start:start+72], 72)
    assert struct.unpack_from('<HB', record, 52) == (479, 15)
    record[54] = 1
    with rom.open('r+b') as file, mmap.mmap(file.fileno(), 0) as image:
        offset = image.find(stats)
        assert offset > 0
        image[offset+start:offset+start+72] = ieutil.encrypt_dat(record, 72)


def check_recruitment(rom):
    from ingame_capture import OpeningMatchReplay, play_opening_match

    core = OpeningMatchReplay(rom)
    play_opening_match(core, shoot=False)
    binder = core.address('gCommandBinder')
    assert core.u8(binder + 59) & 128, 'Move 479 missing from binder'
    assert core.u16(binder + 60) == 66, 'Move 480 changed vs_ground during recruitment'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true', help='Also stage Great Valley recruitment in melonDS')
    args = parser.parse_args()
    check_save()
    if args.replay:
        with tempfile.TemporaryDirectory() as temp:
            rom = Path(temp) / 'recruitment.nds'
            opening_fixture(rom)
            enable_binder_boundary_move(rom)
            check_recruitment(rom)
    print('Mod save checks passed')
