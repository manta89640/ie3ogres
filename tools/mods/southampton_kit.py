"""Install the Saints badge on Southampton's home and away match kits."""
from great_valley import DATA, colors
from nitro import nsbtx

# Southampton FC's clubCrest, Club Logos/SFC_NO_WHITE_LINE_fngu7t.png, in DS palette order.
PALETTE = colors('000000 000000 ffffff d71921 ffc20e 22b24c 00aeef ' + '000000 '*9)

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
    for code in range(5201, 5205):
        install_badge(DATA / f'model/char/ptb/ptb{code:06}.nsbtx')
