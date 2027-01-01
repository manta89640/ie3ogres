"""Package a DS-compatible ROM with a read-only DSi match graphics cache."""

import argparse
import mmap
import shutil
import struct
import tempfile
import zlib
from pathlib import Path

DATA_ADDRESS = 0x02400000
DIRECTORY_ADDRESS = 0x02600000
REGION = 0x80000
BLOCK = 0x200
ENTRY = struct.Struct('<III')
DIRECTORY = struct.Struct('<4sIIII')


def align(size, boundary):
    return (size + boundary - 1) & -boundary


def header_crc(data):
    crc = 0xffff
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0xa001 if crc & 1 else 0)
    return crc


def files(rom):
    fnt, _, fat, _ = struct.unpack_from('<4I', rom, 0x40)

    def walk(directory, prefix):
        cursor, index = struct.unpack_from('<IH', rom, fnt + directory * 8)
        cursor += fnt
        while tag := rom[cursor]:
            cursor += 1
            end = cursor + (tag & 127)
            name = prefix + rom[cursor:end]
            cursor = end
            if tag & 128:
                child, = struct.unpack_from('<H', rom, cursor)
                cursor += 2
                yield from walk(child & 0xfff, name + b'/')
            else:
                yield name, struct.unpack_from('<II', rom, fat + index * 8)
                index += 1

    yield from walk(0, b'')


def match_graphic(path):
    return (path.startswith((b'data_iz/pic2d/MPS', b'data_iz/pic2d/SPS', b'data_iz/pic2d/cmd/'))
            or path in (b'data_iz/pic2d/team/gmdn_s.pkb', b'data_iz/pic2d/team/gmdn_s.pkh')
            or (path.startswith(b'data_iz/face2d/') and path.endswith(b'.pkh')))


def cache(rom):
    spans = sorted(span for name, span in files(rom) if match_graphic(name))
    if not 0 < len(spans) <= 128:
        raise ValueError(f'Unexpected match graphics count {len(spans)}')
    data = bytearray()
    entries = bytearray()
    for start, end in spans:
        entries += ENTRY.pack(start, end - start, len(data))
        data += rom[start:end]
        data += bytes(-len(data) % 32)
    data += bytes(-len(data) % BLOCK)
    if len(data) > DIRECTORY_ADDRESS - DATA_ADDRESS:
        raise ValueError('DSi graphics exceed the cache reservation')
    directory = DIRECTORY.pack(b'IGC1', len(spans), len(data), zlib.crc32(data), zlib.crc32(entries)) + entries
    return data, directory + bytes(-len(directory) % BLOCK)


def enhance(rom):
    used, header_size = struct.unpack_from('<II', rom, 0x80)
    if rom[0x12] or header_size < 0x1000 or rom[0xc:0x10] != b'BOEJ':
        raise ValueError('Expected the DS-only IE3 Ogre build')
    data, directory = cache(rom)
    boundary = align(used, REGION)
    arm9i = boundary + 0x4000
    arm7i = arm9i + len(data)
    end = arm7i + len(directory)
    if end > len(rom) or rom[used:end].strip(b'\xff'):
        raise ValueError('DSi region would overwrite existing data or exceed cartridge size')

    rom[0x12] = 2  # NTR + TWL
    rom[0x1c] = 1  # Unencrypted TWL region
    struct.pack_into('<HH', rom, 0x90, boundary // REGION, boundary // REGION)
    struct.pack_into('<H', rom, 0x15e, header_crc(rom[:0x15e]))
    rom[0x1af] = 3  # Keep shared WRAM on ARM7 and the touchscreen in DS mode.
    struct.pack_into('<III', rom, 0x1b0, 0xffffffff, 0, 0x406)
    struct.pack_into('<4I', rom, 0x1c0, arm9i, 0, DATA_ADDRESS, len(data))
    struct.pack_into('<4I', rom, 0x1d0, arm7i, 0, DIRECTORY_ADDRESS, len(directory))
    struct.pack_into('<I', rom, 0x208, 0x840)  # Version 1 banner
    struct.pack_into('<I', rom, 0x210, end)
    rom[0x230:0x234] = rom[0xc:0x10][::-1]
    struct.pack_into('<I', rom, 0x234, 0x00030000)
    rom[arm9i:arm7i] = data
    rom[arm7i:end] = directory


def build(source, target):
    if source.resolve() == target.resolve():
        raise ValueError('Keep the DS-only source image separate')
    with tempfile.TemporaryDirectory(dir=target.parent) as directory:
        output = Path(directory) / target.name
        shutil.copyfile(source, output)
        with output.open('r+b') as file, mmap.mmap(file.fileno(), 0) as rom:
            enhance(rom)
        output.replace(target)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('target', type=Path)
    args = parser.parse_args()
    build(args.source, args.target)
