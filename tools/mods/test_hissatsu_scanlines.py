"""Estimate DS scanline load from the software renderer's clipped polygons on Apple Silicon."""
import argparse
import json
import re
import struct
import subprocess
import tempfile
from pathlib import Path

from test_hissatsu_debug import Core, ROOT, open_debug_menu, read_status
import ndscore

CYCLES_PER_LINE = 2126
BUFFER_LINES = 48
STADIUM_CASES = (
    (3, 1), (154, 2), (59, 1), (59, 2), (96, 1), (96, 2),
    (39, 1), (39, 2), (153, 2), (21, 2), (104, 1), (11, 2),
)
VANILLA_STADIUMS = ((3, 1), (59, 2), (96, 2))
CUSTOM_MOVES = range(109000, 110000)
STANDALONE_COMMANDS = {71000: 20, 71001: 20, 103490: 162}


def build_probe(output):
    shim = Path(ndscore.LIB).parent
    melon = shim.parent / 'melonDS'
    subprocess.run([
        'c++', '-std=c++17', '-O3', '-DARCHITECTURE_ARM64=1', '-DNDEBUG', '-dynamiclib',
        '-I', shim, '-Isrc', '-Ibcore/src', '-Isrc/teakra/include',
        Path(__file__).with_name('hissatsu_scanlines.cpp').resolve(),
        'bcore/src/libcore.a', 'bcore/src/teakra/src/libteakra.a', '-o', output,
    ], cwd=melon, check=True)
    ndscore.LIB = str(output)


def stadium_ids():
    data = ROOT / 'files/data_iz'
    fields = (data / 'logic/fieldinf.dat').read_bytes()
    for field in range(3, 155):
        offset = 384 * field + 16
        model = fields[offset:offset + 16].split(b'\0')[0].decode('ascii')
        if (data / f'model/obj/mv_nsbmd/{model}.nsbmd').is_file():
            yield field


def move_cases(field, side, vanilla=False):
    data = ROOT / 'files/data_iz'
    commands = json.loads((data / 'logic/command.json').read_text())['entries']
    scripts = {int(path.stem[3:]): path for path in (data / 'script/act').glob('act*.act')}
    covered = set()
    for cmd, row in enumerate(commands):
        base = row['actCode']
        stock = base not in CUSTOM_MOVES
        if not base or stock != vanilla:
            continue
        covered.add(base)
        yield cmd, field, 0, 0, side
        if row['category'] in (4, 8):
            yield cmd, field, 2, 0, side
        if row['category'] == 20:
            continue
        for offset in range(1, 10):
            if base + offset in scripts:
                covered.add(base + offset)
                variant = 1 if base + offset == row['actCodeAlt'] else offset + 1
                outcome = 0 if row['category'] in (3, 4) else side
                yield cmd, field, outcome, variant, side
    if not vanilla:
        return
    for act, path in sorted(scripts.items()):
        if act in covered or act in CUSTOM_MOVES or act >= 905400:
            continue
        # These two scripts request cameras absent from the stock archive.
        if act in (40020, 121000) or 'op_3048' not in path.read_text():
            continue
        yield STANDALONE_COMMANDS.get(act, 140), field, 0, 0, side, act


def impact_cases(field, side):
    from hissatsu_goals import GOALS
    for goal in GOALS:
        for act in (100001, 120000):
            yield goal.command, field, 0, 0, side, act


def prepare_action(core, address, act):
    ram = 0x02000000
    if act in (71000, 71001):
        # PK playback requires a shot direction and a keeper direction.
        game = core.u32(address('gUtilGame'))
        index = core.mv[game - ram + 0x19f]
        record = core.u32(game + 0x200) + index * 24
        struct.pack_into('<BB', core.mv, record - ram + 18, 2, 2)
    elif act in (110010, 110011):
        # Use the generic celebration bank for both teams in the viewer.
        struct.pack_into('<HH', core.mv, address('gGameData') - ram + 0x92, 400, 400)


def measure(core, config, camera, stats, limit, command, field, outcome, variant, side, raw_act=0, *, address):
    struct.pack_into('<6i8H', core.mv, config + 8, command, raw_act, variant, outcome, 0, side,
                     10, 30, 1, 1, 481, 5, field, 1)
    peaks = []
    prepared = False
    errors = core.bytes(stats + 4, 12)
    for _ in range(1800):
        core.frame()
        act, status = read_status(core, config)
        if status < 0:
            raise RuntimeError(f'Cannot play ACT {act}')
        if status == 0 and peaks:
            break
        if status == 2 and not prepared:
            if raw_act and act != raw_act:
                raise RuntimeError(f'Expected ACT {raw_act}, got {act}')
            prepare_action(core, address, act)
            prepared = True
        model = core.u32(camera)
        if status == 2 and model and core.u32(model + 0x34c):
            peaks.append(core.L.peakScanlineDebt() / CYCLES_PER_LINE)
    else:
        raise RuntimeError(f'No complete camera playback for command {command}, ACT {act}')

    over = sum(value > limit for value in peaks)
    counts = struct.unpack('<3I', core.bytes(stats + 4, 12))
    lines, lists, stacks = (end - start for start, end in zip(struct.unpack('<3I', errors), counts))
    print(f'Command {command} ACT {act} field {field} side {side} outcome {outcome}  '
          f'peak {max(peaks):.1f} lines at sample {peaks.index(max(peaks))}  '
          f'{over}/{len(peaks)} over {limit}  flags {lines}/{lists}/{stacks}', flush=True)
    return over, len(peaks), lines, lists, stacks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--case', type=int, nargs=5, action='append',
                       metavar=('COMMAND', 'FIELD', 'OUTCOME', 'VARIANT', 'SIDE'))
    group.add_argument('--all-fields', type=int, metavar='COMMAND',
                       help='Play the base move at every field with a 3D stadium')
    group.add_argument('--stadium', type=int, nargs=2, action='append', metavar=('FIELD', 'SIDE'),
                       help='Play the selected suite at this stadium and side (1 home, 2 away)')
    suite = parser.add_mutually_exclusive_group()
    suite.add_argument('--vanilla', action='store_true', help='Play stock moves and standalone 3D actions')
    suite.add_argument('--impacts', action='store_true', help='Play custom keeper and goal follow-ups')
    parser.add_argument('--limit', type=int, default=BUFFER_LINES, choices=range(1, BUFFER_LINES + 1), metavar='LINES')
    parser.add_argument('--build', default=ROOT / 'build', type=Path)
    args = parser.parse_args()
    if (args.impacts or args.vanilla) and (args.case or args.all_fields is not None):
        parser.error('Use --stadium to choose fields for a suite')
    if args.case:
        cases = args.case
    elif args.all_fields is not None:
        cases = [(args.all_fields, field, 0, 0, 1) for field in stadium_ids()]
    else:
        stadiums = args.stadium or (VANILLA_STADIUMS if args.vanilla else STADIUM_CASES)
        cases = []
        for field, side in stadiums:
            cases.extend(impact_cases(field, side) if args.impacts else move_cases(field, side, args.vanilla))
    if not cases:
        parser.error('No matching replays')
    build = args.build
    symbols = (build / 'main.nef.xMAP').read_text(errors='ignore')

    def address(name):
        return int(re.search(r'^\s*([\da-fA-F]{8})\s+\w+\s+\.\w+\s+' + name + r'\b', symbols, re.M)[1], 16)

    camera = address('g3DMagicCamera')
    stats = address('gRenderStats')
    with tempfile.TemporaryDirectory() as folder:
        build_probe(Path(folder) / 'scan.dylib')
        core = Core(str(build / 'ie3ogre.jp.nds'), loglevel=4)
        config = open_debug_menu(core)
        if config + 0x02000000 != address('gHissatsuDebugConfig'):
            raise RuntimeError('The link map and viewer ROM do not match')
        menu = core.save()
        totals = [0] * 5
        for case in cases:
            core.load(menu)
            values = measure(core, config, camera, stats, args.limit, *case, address=address)
            totals = [a + b for a, b in zip(totals, values)]
        over, samples, lines, lists, stacks = totals
        print(f'{len(cases)} runs, {over}/{samples} samples over {args.limit} lines, '
              f'{lines} underflows, {lists} list overflows, {stacks} stack overflows')
        if over or lines or lists or stacks:
            raise SystemExit(1)


if __name__ == '__main__':
    main()
