"""Check the dual-mode image, with optional headless melonDS replays."""

import argparse
import mmap
import shutil
import struct
import tempfile
import zlib
from pathlib import Path

import dsi_enhanced as dsi

BUILD = Path(__file__).resolve().parents[2] / 'build'
DS = BUILD / 'ie3ogre.jp.nds'
ENHANCED = BUILD / 'ie3ogre.jp.enhanced.nds'


def check_image(ds, rom):
    assert ds[0x12] == 0 and rom[0x12] == 2 and rom[0x1c] == 1
    assert len(rom) == len(ds) == 0x20000 << rom[0x14]
    assert rom[0x1af] == 3 and rom[0x1bf] & 1 == 0
    assert dsi.header_crc(b'123456789') == 0x4b37
    assert dsi.header_crc(rom[:0x15e]) == int.from_bytes(rom[0x15e:0x160], 'little')
    assert rom[0x230:0x234] == ds[0xc:0x10][::-1]
    used, = struct.unpack_from('<I', ds, 0x80)
    ntr_end, twl_start = struct.unpack_from('<HH', rom, 0x90)
    assert ntr_end == twl_start and used <= twl_start * 0x80000
    for start, end in [(0, 0x12), (0x13, 0x1c), (0x1d, 0x90), (0x94, 0x15e), (0x1000, used)]:
        for pos in range(start, end, 0x100000):
            stop = min(pos + 0x100000, end)
            assert ds[pos:stop] == rom[pos:stop], f'DS data changed at {pos:#x}'

    payload, _, data_ram, size, index, _, index_ram, index_size = struct.unpack_from('<8I', rom, 0x1c0)
    assert 0x02400000 == data_ram < data_ram + size <= index_ram == 0x02600000
    assert twl_start * 0x80000 <= payload < payload + size <= index
    assert index + index_size == struct.unpack_from('<I', rom, 0x210)[0] <= len(rom)
    assert not any(n % 512 for n in (payload, size, index, index_size))
    magic, count, length, crc, table_crc = struct.unpack_from('<4sIIII', rom, index)
    assert magic == b'IGC1' and 0 < count <= 128 and length == size
    assert zlib.crc32(rom[payload:payload + size]) == crc
    assert 20 + count * 12 <= index_size
    table = rom[index + 20:index + 20 + count * 12]
    assert zlib.crc32(table) == table_crc
    expected = {span for name, span in dsi.files(ds) if dsi.match_graphic(name)}
    assert len(expected) == count
    for (start, end), (offset, length, pos) in zip(sorted(expected), struct.iter_unpack('<III', table)):
        assert (start, end) == (offset, offset + length) and pos + length <= size
        assert rom[payload + pos:payload + pos + length] == ds[start:end]
    print(f'DS binaries and filesystem identical, {count} cached files in {size} bytes')


def opening_match(rom):
    from test_mod_save import opening_fixture

    opening_fixture(rom)
    with rom.open('r+b') as file, mmap.mmap(file.fileno(), 0) as image:
        # The replay relocates event scripts into the old cartridge padding.
        end = max(stop for _, (_, stop) in dsi.files(image))
        struct.pack_into('<I', image, 0x80, end)
        dsi.enhance(image)


def replay(mode, library, match):
    from test_story_chapters import StoryReplay, checkpoint
    from test_match_effects import run_matches
    import ndscore

    if library:
        ndscore.LIB = str(library.resolve())
    with tempfile.TemporaryDirectory() as temp:
        rom = ENHANCED
        if match:
            rom = Path(temp) / 'match.nds'
            opening_match(rom)
        if mode == 'damaged':
            if not match:
                rom = Path(temp) / 'damaged.nds'
                shutil.copyfile(ENHANCED, rom)
            with rom.open('r+b') as file, mmap.mmap(file.fileno(), 0) as image:
                offset, = struct.unpack_from('<I', image, 0x1c0)
                image[offset] ^= 1

        core = StoryReplay(rom)
        assert core.L.nd_mainram_mask() == (0x3fffff if mode == 'ds' else 0xffffff)
        if mode != 'ds':
            assert core.read32(0x04004004) & 1, 'DSi ARM9 clock disabled'
        if match:
            run_matches(core, None)
        else:
            core.prologue()
            checkpoint(core.write_save(), 1)
        enabled = core.u32(core.address('DSiCache::sRom'))
        count = core.u32(core.address('DSiCache::sBytesRead'))
        assert bool(enabled) == (mode == 'dsi')
        assert bool(count) == (mode == 'dsi')
        print(f'{mode} replay passed, {count} bytes served from cache')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay', choices=['ds', 'dsi', 'damaged'])
    parser.add_argument('--library', type=Path, help='Override the ndscore library for DSi direct boot')
    parser.add_argument('--match', action='store_true', help='Replay six staged command battles instead of chapter 1')
    args = parser.parse_args()
    if args.match and not args.replay:
        parser.error('--match requires --replay')
    with DS.open('rb') as source, ENHANCED.open('rb') as target:
        with mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as ds, \
                mmap.mmap(target.fileno(), 0, access=mmap.ACCESS_READ) as rom:
            check_image(ds, rom)
    if args.replay:
        replay(args.replay, args.library, args.match)


if __name__ == '__main__':
    main()
