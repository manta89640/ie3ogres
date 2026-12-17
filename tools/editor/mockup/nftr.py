"""Decode the game's NITRO fonts (NFTR) into glyph metrics and bitmaps for the mockup renderer."""

import base64
import struct
from functools import lru_cache
from pathlib import Path

FONT_DIR = Path(__file__).resolve().parents[3] / "files" / "data_iz" / "font"
FONT_NAMES = ("FONT12", "FONT12T", "FONT8", "RUBI8")
GLYPH_NOT_FOUND = 0xFFFF


def read_blocks(data):
    magic, _bom, _version, _size, header_size, count = struct.unpack_from("<4sHHIHH", data, 0)
    if magic != b"RTFN":
        raise ValueError("not an NFTR file")
    blocks, offset = [], header_size
    for _ in range(count):
        kind, size = struct.unpack_from("<4sI", data, offset)
        blocks.append((kind[::-1].decode("ascii"), offset))
        offset += size
    return blocks


def char_map(data, offset):
    mapping = {}
    while offset:
        begin, end, method, _pad, next_offset = struct.unpack_from("<HHHHI", data, offset)
        body = offset + 12
        if method == 0:
            first = struct.unpack_from("<H", data, body)[0]
            for code in range(begin, end + 1):
                mapping[code] = first + code - begin
        elif method == 1:
            for i, code in enumerate(range(begin, end + 1)):
                index = struct.unpack_from("<H", data, body + 2 * i)[0]
                if index != GLYPH_NOT_FOUND:
                    mapping[code] = index
        else:
            count = struct.unpack_from("<H", data, body)[0]
            for i in range(count):
                code, index = struct.unpack_from("<HH", data, body + 2 + 4 * i)
                mapping[code] = index
        offset = next_offset
    return mapping


def char_widths(data, offset, glyph_count, default):
    widths = [default] * glyph_count
    while offset:
        first, last, next_offset = struct.unpack_from("<HHI", data, offset)
        for i, index in enumerate(range(first, last + 1)):
            if index < glyph_count:
                widths[index] = list(struct.unpack_from("<bBb", data, offset + 8 + 3 * i))
        offset = next_offset
    return widths


def sjis_text(code):
    raw = bytes([code]) if code < 0x100 else bytes([code >> 8, code & 0xFF])
    try:
        return raw.decode("cp932")
    except UnicodeDecodeError:
        return None


@lru_cache(maxsize=None)
def decode_font(name):
    """Return the font as JSON-ready data: metrics, per-glyph widths, the bitmaps and a char -> glyph map."""
    if name not in FONT_NAMES:
        raise ValueError(f"unknown font {name}")
    data = (FONT_DIR / f"{name}.NFTR").read_bytes()
    blocks = dict(read_blocks(data))
    finf = blocks["FINF"] + 8
    _type, line_feed, alter_index, d_left, d_glyph, d_char, encoding, glyph_ptr, width_ptr, map_ptr = \
        struct.unpack_from("<BBHbBbBIII", data, finf)
    cell_width, cell_height, cell_size, baseline, max_width, bpp, flags = \
        struct.unpack_from("<BBHbBBB", data, glyph_ptr)
    glyph_data = glyph_ptr + 8
    glyph_count = (blocks["CGLP"] + struct.unpack_from("<I", data, blocks["CGLP"] + 4)[0] - glyph_data) // cell_size
    widths = char_widths(data, width_ptr, glyph_count, [d_left, d_glyph, d_char])
    chars = {}
    for code, index in char_map(data, map_ptr).items():
        text = sjis_text(code)
        if text is not None and index < glyph_count:
            chars.setdefault(text, [index, code])
    return {
        "name": name,
        "encoding": encoding,
        "cellWidth": cell_width,
        "cellHeight": cell_height,
        "cellSize": cell_size,
        "baseline": baseline,
        "maxCharWidth": max_width,
        "bpp": bpp,
        "flags": flags,
        "lineFeed": line_feed,
        "alterIndex": alter_index,
        "widths": widths,
        "bitmaps": base64.b64encode(data[glyph_data : glyph_data + glyph_count * cell_size]).decode("ascii"),
        "chars": chars,
    }


if __name__ == "__main__":
    for font_name in FONT_NAMES:
        font = decode_font(font_name)
        print(font_name, {k: v for k, v in font.items() if k not in ("widths", "bitmaps", "chars")},
              len(font["widths"]), "glyphs", len(font["chars"]), "chars")
