"""Record per-refresh viewer checksums and submission times using the local comparison probe."""
import argparse
import json
import math
import re
import statistics
import struct
import zlib
from itertools import groupby
from pathlib import Path

from test_hissatsu_debug import Core, L, R, ROOT, SEL, START, find_debug_config, read_status

MOVES = (259, 487, 496, 466, 492, 448, 450, 504, 162)
SCREEN = 256 * 192 * 4


def capture(output, alignment):
    symbols = (ROOT / 'build/main.nef.xMAP').read_text(errors='ignore')

    def address(name):
        match = re.search(r'^\s*([0-9A-Fa-f]{8})\s+\w+\s+\.\w+\s+' + name + r'\s', symbols, re.M)
        if not match:
            raise RuntimeError(f'Missing {name}. Build the viewer with the comparison probe first.')
        return int(match[1], 16)

    probe = address('gVisualProbe')
    effects = address('g3DGameEffect')
    stats = address('gRenderStats')
    camera = address('g3DMagicCamera')
    elapsed = address('sEvenFrames')
    delta = address('gDeltaTime')
    core = Core(str(ROOT / 'build/ie3ogre.jp.nds'), loglevel=4)

    def touch(x, y):
        for _ in range(4):
            core.frame(0, (x, y))
        core.run(12)

    core.run(180)
    touch(124, 106)
    core.run(811)
    core.run(3, START)
    core.run(130)
    touch(100, 100)
    core.run(90)
    config = find_debug_config(core)
    assert address('gHissatsuDebugConfig') - 0x02000000 == config
    core.run(5, L | R | SEL)
    core.run(70)
    menu = core.save()
    output.mkdir(parents=True, exist_ok=True)

    def record(command, field, locked, variant=0, side=1):
        key = f'{command}-{field}-{locked}-{variant}-{side}'
        core.load(menu)
        delay = 0
        if locked and alignment:
            starts = [json.loads((folder / f'{key}.json').read_text())[0][4] for folder in alignment]
            delay = 2 * (starts[0] - starts[1])
            assert delay >= 0
            if delay:
                print(key, 'launch delay in refreshes', delay)
                core.run(delay)
        struct.pack_into('<I', core.mv, probe - 0x02000000, locked)
        struct.pack_into('<6i8H', core.mv, config + 8, command, 0, variant, variant, 0, side,
                         10, 30, 1, 1, 481, 5, field, 1)
        rows = []
        for _ in range(1800):
            core.frame()
            act, status = read_status(core, config)
            if status != 2:
                assert status >= 0, (command, status)
                if rows:
                    break
                continue
            model = core.u32(camera)
            if not model or not core.u32(model + 0x34c):
                continue
            assert core.u32(probe) == locked
            if not rows and delay and command in (450, 492):
                slot = core.u32(core.u32(effects) + 20)
                assert core.u32(slot) == 400 and core.u8(slot + 10) == 0
                clip = core.u32(slot + 52) + 36
                frame, speed = core.u32(clip), core.u32(clip + 20)
                print(key, 'advancing hidden overlay by', delay * speed, 'fixed-point units')
                struct.pack_into('<I', core.mv, clip - 0x02000000, frame + delay * speed)
            video = core.video()
            rows.append([core.u32(model + 0x258), core.u32(model + 0x250),
                         zlib.crc32(video[SCREEN:]), zlib.crc32(video[:SCREEN]),
                         core.u32(probe + 12), core.u32(probe + 8), core.u32(delta), core.u32(elapsed)])
            if len(rows) == 1:
                errors = core.bytes(stats + 4, 12)
            assert core.bytes(stats + 4, 12) == errors, (act, len(rows))
        assert rows and status == 0, (command, status)
        (output / f'{key}.json').write_text(json.dumps(rows))
        print(key, act, len(rows), flush=True)

    for command in MOVES:
        for field in (3, 154):
            record(command, field, 1)
    record(466, 3, 1, 1, 2)
    if not alignment:
        for command in MOVES:
            record(command, 3, 0)


def compare(reference, candidate):
    def frames(rows):
        return [row[:4] for row in rows if row[7] < 2]

    def images(rows):
        return [key for key, _ in groupby(row[2:4] for row in rows)]

    def timing(rows):
        samples = list({row[4]: row[5] / 523.65625 for row in rows}.values())[1:-1]
        p95 = sorted(samples)[math.ceil(0.95 * len(samples)) - 1]
        return f'{statistics.median(samples):.2f} / {p95:.2f} ms'

    paths = list(candidate.glob('*.json'))
    expected = {f'{cmd}-{field}-1-0-1' for cmd in MOVES for field in (3, 154)} | {'466-3-1-1-2'}
    assert expected <= {p.stem for p in paths}
    mismatches = []
    for path in sorted(paths):
        before = json.loads((reference / path.name).read_text())
        after = json.loads(path.read_text())
        if int(path.stem.split('-')[2]):
            if frames(before) != frames(after) or images(before) != images(after):
                mismatches.append(path.stem)
                continue
            print(path.stem, len(frames(before)), 'matching refresh samples')
        else:
            print(path.stem, timing(before), '->', timing(after))
    if mismatches:
        raise AssertionError(f'Frame differences in {mismatches}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--compare-to', type=Path, help='compare existing captures with this reference directory')
    parser.add_argument('--align', nargs=2, type=Path, metavar=('REFERENCE', 'ORIGINAL_CAPTURE'),
                        help='separately align launch and pre-running overlay clocks for visual diagnosis')
    args = parser.parse_args()
    if args.align and (args.compare_to or args.directory in args.align):
        parser.error('Use a separate output directory for the clock alignment run')
    if args.compare_to:
        compare(args.compare_to, args.directory)
    else:
        capture(args.directory, args.align)
