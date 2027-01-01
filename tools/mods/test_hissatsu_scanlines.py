"""Estimate DS scanline load from the software renderer's clipped polygons on Apple Silicon."""
import argparse
import re
import struct
import subprocess
import tempfile
from pathlib import Path

from test_hissatsu_debug import Core, ROOT, open_debug_menu, read_status
import ndscore

CYCLES_PER_LINE = 2126
BUFFER_LINES = 48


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


def measure(core, config, camera, command, field, outcome, variant, side):
    struct.pack_into('<6i8H', core.mv, config + 8, command, 0, variant, outcome, 0, side,
                     10, 30, 1, 1, 481, 5, field, 1)
    peaks = []
    for _ in range(1800):
        core.frame()
        act, status = read_status(core, config)
        if status < 0:
            raise RuntimeError(f'Cannot play ACT {act}')
        if status == 0 and peaks:
            break
        model = core.u32(camera)
        if status == 2 and model and core.u32(model + 0x34c):
            peaks.append(core.L.peakScanlineDebt() / CYCLES_PER_LINE)
    else:
        raise RuntimeError(f'No complete camera playback for command {command}')

    over = sum(value > BUFFER_LINES for value in peaks)
    print(f'ACT {act} field {field} side {side} outcome {outcome}  '
          f'peak {max(peaks):.1f} lines at sample {peaks.index(max(peaks))}  '
          f'{over}/{len(peaks)} over budget', flush=True)
    return over


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', type=int, nargs=5, action='append',
                        metavar=('COMMAND', 'FIELD', 'OUTCOME', 'VARIANT', 'SIDE'))
    cases = parser.parse_args().case or [
        (cmd, field, outcome, variant, side)
        for field, side in [(3, 1), (154, 2)]
        for cmd, outcome, variant in [(466, 0, 0), (466, side, 1), (469, 2, 0), (469, 0, 0)]
    ]
    build = ROOT / 'build'
    symbols = (build / 'main.nef.xMAP').read_text(errors='ignore')
    camera = int(re.search(r'^\s*([\da-fA-F]{8})\s+\w+\s+\.bss\s+g3DMagicCamera\b', symbols, re.M)[1], 16)
    with tempfile.TemporaryDirectory() as folder:
        build_probe(Path(folder) / 'scan.dylib')
        core = Core(str(build / 'ie3ogre.jp.nds'), loglevel=4)
        config = open_debug_menu(core)
        menu = core.save()
        over = 0
        for case in cases:
            core.load(menu)
            over += measure(core, config, camera, *case)
        if over:
            raise SystemExit(f'{over} samples exceeded the estimated scanline budget')


if __name__ == '__main__':
    main()
