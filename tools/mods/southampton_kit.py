"""Install Southampton's shirt badges and 2D portrait colours."""
import struct
import zlib

from great_valley import DATA, colors
from nitro import nsbtx

# Southampton FC's clubCrest, Club Logos/SFC_NO_WHITE_LINE_fngu7t.png, in DS palette order.
PALETTE = colors('000000 000000 ffffff d71921 ffc20e 22b24c 00aeef ' + '000000 '*9)

PORTRAITS = {
    5201: '251425 95162b ce2437 969fb0 c3cfdf f6f8fc 6f132c e32a3b 828fa8 c8d3e7 ffffff',
    5202: '102533 143542 1d4c55 215d61 2b7070 398583 2c785e 74d8a8 368b71 62c395 9decc2',
    5203: '101628 9d713b d4ad5e 1d2941 2a3c59 405a7b 7f5527 f1d389 19253b 2b3d55 405775',
    5204: '0d101a 151925 202535 2b3140 383f50 51586a 935c29 e5bd6b 9c5721 d2953a f2d277',
}


def install_portraits():
    folder = DATA / 'face2d'
    header = (folder / 'ppu.pkh').read_bytes()
    keys = struct.unpack_from(f"<{struct.unpack_from('<H', header, 22)[0]}I", header, 48)
    payload = bytearray((folder / 'ppu.pkb').read_bytes())
    for code, palette in PORTRAITS.items():
        start = keys.index(code)*32
        payload[start+2:start+24] = colors(palette)
        for body in (folder / 'fab').glob(f'fab{code}*.png'):
            data = bytearray(body.read_bytes())
            chunk = data.index(b'PLTE')
            end = chunk+4+struct.unpack_from('>I', data, chunk-4)[0]
            data[chunk+7:chunk+40] = bytes.fromhex(palette)
            struct.pack_into('>I', data, end, zlib.crc32(data[chunk:end]))
            body.write_bytes(data)
    (folder / 'ppu.pkb').write_bytes(payload)

# The chest mesh samples only the first 9.5 columns of sch00.
CREST = (
    '...1441...',
    '..142241..',
    '..121121..',
    '.31222213.',
    '1323333231',
    '.23111132.',
    '.12255221.',
    '.12555521.',
    '.16666661.',
    '.13322331.',
    '.14133141.',
    '..114411..',
    '....11....',
)


def install_badge(path):
    data = bytearray(path.read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    badge = model['textures']['sch00']
    assert badge['format'] == 3 and badge['transparent0']
    assert (badge['width'], badge['height']) == (16, 16)
    start = model['texData'] + badge['offset']
    pixels = bytearray(128)
    for y, row in enumerate(CREST, 2):
        for x, digit in enumerate(row):
            if digit != '.':
                pixels[y*8 + x//2] |= int(digit, 16) << (4*(x % 2))
    data[start:start+128] = pixels
    palette = model['palData'] + model['palettes']['sch00_pl']
    data[palette:palette+32] = PALETTE
    path.write_bytes(data)


if __name__ == '__main__':
    install_portraits()
    for code in range(5201, 5205):
        install_badge(DATA / f'model/char/ptb/ptb{code:06}.nsbtx')
