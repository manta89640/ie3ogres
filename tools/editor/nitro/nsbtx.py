"""TEX0 texture decoder (all seven DS texture formats) to RGBA and PNG."""

import struct
import zlib

from . import nitro


def find_tex0(data: bytes):
    magic = data[:4]
    if magic not in (b"BTX0", b"BMD0"):
        raise ValueError("not a texture container")
    for block in nitro.read_header(data, magic)["blocks"]:
        if data[block : block + 4] == b"TEX0":
            return block
    return None


def read_tex0(data: bytes, base: int):
    tex_dict_off = struct.unpack_from("<H", data, base + 0x0E)[0]
    tex_data_off = struct.unpack_from("<I", data, base + 0x14)[0]
    c4_data_off, c4_index_off = struct.unpack_from("<II", data, base + 0x24)
    pal_size = struct.unpack_from("<I", data, base + 0x30)[0] << 3
    pal_dict_off, pal_data_off = struct.unpack_from("<II", data, base + 0x34)
    textures = {}
    for name, entry in nitro.read_dict_raw(data, base + tex_dict_off):
        param = struct.unpack_from("<I", entry)[0]
        textures[name] = {
            "offset": (param & 0xFFFF) << 3,
            "width": 8 << ((param >> 20) & 7),
            "height": 8 << ((param >> 23) & 7),
            "format": (param >> 26) & 7,
            "transparent0": bool(param & (1 << 29)),
        }
    palettes = {}
    for name, entry in nitro.read_dict_raw(data, base + pal_dict_off):
        palettes[name] = struct.unpack_from("<H", entry)[0] << 3
    return {
        "data": data,
        "texData": base + tex_data_off,
        "c4Data": base + c4_data_off,
        "c4Index": base + c4_index_off,
        "palData": base + pal_data_off,
        "palSize": pal_size,
        "textures": textures,
        "palettes": palettes,
    }


def bgr555(value, alpha=255):
    return ((value & 31) * 255 // 31, ((value >> 5) & 31) * 255 // 31, ((value >> 10) & 31) * 255 // 31, alpha)


def decode(tex0, tex_name, pal_name=None):
    """Returns (width, height, RGBA bytes) for a texture with its palette."""
    data = tex0["data"]
    tex = tex0["textures"][tex_name]
    w, h, fmt = tex["width"], tex["height"], tex["format"]
    pal_at = tex0["palData"] + tex0["palettes"].get(pal_name, 0) if pal_name else tex0["palData"]

    def color(i):
        at = pal_at + 2 * i
        if at + 2 > len(data):
            return (0, 0, 0, 255)
        return bgr555(struct.unpack_from("<H", data, at)[0])

    out = bytearray(w * h * 4)
    src = tex0["texData"] + tex["offset"]
    n = w * h
    if fmt in (2, 3, 4):
        bits = {2: 2, 3: 4, 4: 8}[fmt]
        mask = (1 << bits) - 1
        cache = {}
        for i in range(n):
            byte = data[src + (i * bits >> 3)]
            index = (byte >> ((i * bits) & 7)) & mask
            if index not in cache:
                cache[index] = (0, 0, 0, 0) if index == 0 and tex["transparent0"] else color(index)
            out[i * 4 : i * 4 + 4] = bytes(cache[index])
    elif fmt in (1, 6):
        index_bits = 5 if fmt == 1 else 3
        for i in range(n):
            byte = data[src + i]
            index = byte & ((1 << index_bits) - 1)
            alpha = byte >> index_bits
            alpha = (alpha * 4 + alpha // 2) * 255 // 31 if fmt == 1 else alpha * 255 // 31
            r, g, b, _ = color(index)
            out[i * 4 : i * 4 + 4] = bytes((r, g, b, alpha))
    elif fmt == 7:
        for i in range(n):
            value = struct.unpack_from("<H", data, src + 2 * i)[0]
            out[i * 4 : i * 4 + 4] = bytes(bgr555(value, 255 if value & 0x8000 else 0))
    elif fmt == 5:
        blocks = tex0["c4Data"] + tex["offset"]
        index_at = tex0["c4Index"] + (tex["offset"] >> 1)
        for by in range(h // 4):
            for bx in range(w // 4):
                k = by * (w // 4) + bx
                texels = struct.unpack_from("<I", data, blocks + 4 * k)[0]
                info = struct.unpack_from("<H", data, index_at + 2 * k)[0]
                base = (info & 0x3FFF) * 2
                mode = info >> 14
                c0, c1 = color(base), color(base + 1)
                if mode == 0:
                    table = [c0, c1, color(base + 2), (0, 0, 0, 0)]
                elif mode == 1:
                    table = [c0, c1, tuple((a + b) // 2 for a, b in zip(c0, c1)), (0, 0, 0, 0)]
                elif mode == 2:
                    table = [c0, c1, color(base + 2), color(base + 3)]
                else:
                    table = [c0, c1, tuple((5 * a + 3 * b) // 8 for a, b in zip(c0, c1)), tuple((3 * a + 5 * b) // 8 for a, b in zip(c0, c1))]
                for y in range(4):
                    for x in range(4):
                        texel = (texels >> (2 * (y * 4 + x))) & 3
                        p = ((by * 4 + y) * w + bx * 4 + x) * 4
                        out[p : p + 4] = bytes(table[texel])
    return w, h, bytes(out)


def png(width, height, rgba: bytes) -> bytes:
    rows = b"".join(b"\0" + rgba[y * width * 4 : (y + 1) * width * 4] for y in range(height))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(rows, 6))
        + chunk(b"IEND", b"")
    )
