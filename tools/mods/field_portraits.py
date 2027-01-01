"""Embed the packed portrait indexes in the adventure overlay."""

import struct
import sys
from pathlib import Path


def generate(face, body, palette, output):
    headers = (('gFieldFaceIndex', face), ('gFieldBodyIndex', body), ('gFieldPaletteIndex', palette))
    lines = []
    for symbol, path in headers:
        data = path.read_bytes()
        if not data or len(data) % 4:
            raise ValueError(f'Expected a word-aligned pack header in {path}')
        lines.append(f'u32 {symbol}[] = {{')
        for offset in range(0, len(data), 32):
            words = struct.iter_unpack('<I', data[offset:offset + 32])
            lines.append('    ' + ', '.join(f'0x{value:08x}' for value, in words) + ',')
        lines.append('};')
    output.write_text('\n'.join(lines) + '\n')


if __name__ == '__main__':
    generate(*map(Path, sys.argv[1:]))
