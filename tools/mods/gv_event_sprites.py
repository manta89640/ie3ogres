"""Paint Great Valley replacement 2D cutscene sprites and team-selection buttons in pic3d/script."""
from pathlib import Path
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parents[2] / 'files/data_iz/pic3d/script'


def _save_indexed(path, grid, palette):
    h = len(grid)
    w = len(grid[0])
    assert len(palette) == 16
    im = Image.new('P', (w, h))
    flat_pal = [c for rgb in palette for c in rgb]
    im.putpalette(flat_pal)
    px = im.load()
    for y, row in enumerate(grid):
        assert len(row) == w, (y, len(row))
        for x, ch in enumerate(row):
            px[x, y] = 0 if ch == '.' else int(ch, 16)
    im.save(path)


def build_ie0110_yoroi_sleeping():
    """32x32 Yoroi (485) sleeping in bed in Great Valley kit (561) for 32010100."""
    # Exact DS palette: 0=magenta key, 1=outline, 2-4=GV green jersey, 5-6=GV gold trim,
    # 7-8=GV white shorts, 9=navy socks, A-C=Yoroi reddish-brown hair (pph0485), D-F=skin.
    palette = [
        (255, 0, 246),  # 0 transparent magenta
        (65, 49, 32),   # 1 IE3 warm dark outline
        (16, 82, 65),   # 2 GV dark green
        (32, 131, 90),  # 3 GV mid green
        (32, 148, 106), # 4 GV light green
        (180, 115, 41), # 5 GV dark gold
        (255, 222, 148),# 6 GV bright gold
        (164, 156, 139),# 7 GV shorts shadow
        (246, 238, 222),# 8 GV shorts white
        (57, 74, 115),  # 9 GV navy sock accent
        (131, 41, 24),  # A Yoroi hair dark
        (164, 57, 24),  # B Yoroi hair mid
        (197, 90, 41),  # C Yoroi hair light
        (156, 82, 49),  # D skin shadow
        (213, 123, 65), # E skin mid
        (255, 180, 115),# F skin light
    ]
    # Diagonal sleeping pose aligned pixel-for-pixel with stock ie0110.png on mr07i02's bed.
    # Yoroi's signature twin flared reddish-brown hair tufts, broad jaw, closed eyes, GV kit.
    grid = [
        '................................',  # 0
        '................................',  # 1
        '................................',  # 2
        '................................',  # 3
        '.......11.......................',  # 4
        '......1CB11.....................',  # 5
        '......1CCBB111..................',  # 6
        '.....1CBBCCBB11.................',  # 7
        '..1111BBCCBBAB1.................',  # 8
        '.1CCBBBBBBAABBA1................',  # 9
        '.1CBBAAAEFFFBBA161..............',  # 10
        '..1BA1EFFFFFEA163211............',  # 11
        '..1B1EF1FF1FFA15443211..........',  # 12
        '..111EFFFFEFEA1344653211........',  # 13
        '...11DEFFFEFD124436344321.......',  # 14
        '....11DEEED1123443344432171111..',  # 15
        '..11111DDD1123443344432178887EF1',  # 16
        '..1FED11112334433444321788888FEE',  # 17
        '..1E2332234433443333221177719EE1',  # 18
        '...1234443323333333227771111111.',  # 19
        '....123432111117733278887771....',  # 20
        '.....11111.....11177888888EF1...',  # 21
        '..................11117779FEE1..',  # 22
        '......................11119EE1..',  # 23
        '..........................111...',  # 24
        '................................',  # 25
        '................................',  # 26
        '................................',  # 27
        '................................',  # 28
        '................................',  # 29
        '................................',  # 30
        '................................',  # 31
    ]
    _save_indexed(SCRIPT_DIR / 'ie0110.png', grid, palette)


def build_ie0115_tajin_mud():
    """32x32 Tajin (3713) stuck headfirst in the mud in Great Valley kit (561) for 32041200."""
    # Exact DS palette: 0=green key, 1=outline, 2-3=mud ring, 4-6=GV green jersey,
    # 7-8=GV white shorts, 9=GV gold trim, A-C=Tajin dark charcoal hood (pph3713), D-F=skin.
    palette = [
        (8, 230, 98),   # 0 transparent green
        (65, 49, 32),   # 1 IE3 dark outline
        (115, 82, 57),  # 2 mud dark
        (172, 131, 106),# 3 mud light
        (16, 82, 65),   # 4 GV dark green
        (32, 131, 90),  # 5 GV mid green
        (32, 148, 106), # 6 GV bright green
        (164, 156, 139),# 7 GV white shorts shadow
        (246, 238, 222),# 8 GV white shorts
        (255, 222, 148),# 9 GV gold trim
        (57, 57, 65),   # A Tajin hood dark
        (82, 74, 82),   # B Tajin hood mid
        (98, 90, 106),  # C Tajin hood light
        (156, 82, 49),  # D skin shadow
        (213, 123, 65), # E skin mid
        (255, 180, 115),# F skin light
    ]
    # Keep stock mud-ring & upside-down legs/torso silhouette, swap hair -> Tajin hood & kit -> GV 561.
    grid = [
        '................................',  # 0
        '........111...........111.......',  # 1
        '.......11111.........11111......',  # 2
        '.......141111.......111141......',  # 3
        '........16114111111141161.......',  # 4
        '........17661155455116671.......',  # 5
        '.......2151145665665411512......',  # 6
        '.......2214564444444654122......',  # 7
        '........21154666666645112.......',  # 8
        '.........214678888876412........',  # 9
        '..........1678888888761.........',  # 10
        '..........2188887888812.........',  # 11
        '...........18886668881..........',  # 12
        '...........18766566781..........',  # 13
        '...........15665556651..........',  # 14
        '..........1166555556671.........',  # 15
        '........1177911111119971........',  # 16
        '.......177511ABBBBBA11971.......',  # 17
        '......17541ABCCCCCCCBA171.......',  # 18
        '.....15641BCCCCCCCCCCCB171......',  # 19
        '.....1EF1BCCCCCCCCCCCCCB11......',  # 20
        '.....1DE1CCCCCCCCCCCCCCC141.....',  # 21
        '.....2111CCCCCCCCCCCCCCC1E1.....',  # 22
        '......221CCCCCCCCCCCCCCC1D1.....',  # 23
        '........1BCCCCCCCCCCCCCB112.....',  # 24
        '........21CCCCCCCCCCCCC122......',  # 25
        '........21BCCCCCCCCCCCB12.......',  # 26
        '.........21BCCCCCCCCCB12........',  # 27
        '.........221ABCCCCCBA122........',  # 28
        '..........221AABBBAA122.........',  # 29
        '...........22211111222..........',  # 30
        '.............2222222............',  # 31
    ]
    _save_indexed(SCRIPT_DIR / 'ie0115.png', grid, palette)


def build_ie0118_narita_okinawa():
    """32x32 Narita (358) sitting/emerging in Okinawa in Great Valley kit (561) for 32010090."""
    # Exact DS palette: 0=green key, 1=outline, 2-4=Narita dusty-rose aviator cap (pph0358),
    # 5-6=goggles lens/frame, 7=eye white, 8-A=blonde bangs (pph0358), B-C=GV green kit, D-F=skin.
    palette = [
        (8, 230, 98),   # 0 transparent green
        (65, 49, 32),   # 1 IE3 dark outline
        (131, 82, 74),  # 2 aviator cap dark
        (156, 98, 90),  # 3 aviator cap mid
        (205, 131, 115),# 4 aviator cap light
        (123, 123, 106),# 5 goggles frame dark
        (180, 172, 156),# 6 goggles frame light
        (246, 246, 246),# 7 eye white / highlight
        (131, 131, 82), # 8 blonde hair dark
        (172, 164, 123),# 9 blonde hair mid
        (213, 205, 156),# A blonde hair light
        (16, 82, 65),   # B GV dark green
        (32, 131, 90),  # C GV mid green
        (156, 82, 49),  # D skin shadow
        (213, 123, 65), # E skin mid
        (255, 180, 115),# F skin light
    ]
    # Matches stock ie0118.png 32x32 sitting/emerging pose with Narita's aviator cap, goggles & blonde bangs.
    grid = [
        '................................',  # 0
        '................................',  # 1
        '................................',  # 2
        '................................',  # 3
        '................................',  # 4
        '................................',  # 5
        '................................',  # 6
        '................................',  # 7
        '................................',  # 8
        '................................',  # 9
        '................................',  # 10
        '................................',  # 11
        '................................',  # 12
        '............111111..............',  # 13
        '...........13444431.............',  # 14
        '..........1366556631............',  # 15
        '.........136226622631...........',  # 16
        '.........135665566531...........',  # 17
        '.........132AAA9AA231...........',  # 18
        '........1329A9A9A9211...........',  # 19
        '.......1328EFF1FF1FE1...........',  # 20
        '.......1328EF7EF7FFE1...........',  # 21
        '.......11291EFFFFFFE1...........',  # 22
        '........1321DEFFFFE1............',  # 23
        '........111A1DDEED1111..........',  # 24
        '........165511111165BB1.........',  # 25
        '........15CCC1BBBC15BB1.........',  # 26
        '......D115CCB1BBCBB1111D........',  # 27
        '......D1111111CCBCB1111D........',  # 28
        '.......D1111CCCCC11111D.........',  # 29
        '..........D11111111D............',  # 30
        '................................',  # 31
    ]
    _save_indexed(SCRIPT_DIR / 'ie0118.png', grid, palette)


# Crisp 10x10 / 9x10 Japanese pixel kana bitmaps for mln_w05 Team Selection buttons.
GLYPHS = {
    'よ': [
        '....1.....',
        '....1.....',
        '....11111.',
        '....1.....',
        '....1.....',
        '..11111...',
        '.1..1..1..',
        '.1..1...1.',
        '..111.....',
        '..........',
    ],
    'ろ': [
        '.1111111..',
        '......1...',
        '.....1....',
        '....1.....',
        '...11111..',
        '..1.....1.',
        '........1.',
        '.......1..',
        '..11111...',
        '..........',
    ],
    'い': [
        '..........',
        '.1......1.',
        '.1.......1',
        '.1.......1',
        '.1.......1',
        '.1...1...1',
        '..1.1.....',
        '...1......',
        '..........',
        '..........',
    ],
    'ビ': [
        '.......1.1',
        '.1.....1.1',
        '.1..111...',
        '.111......',
        '.1........',
        '.1........',
        '.1........',
        '..1111111.',
        '..........',
        '..........',
    ],
    'ア': [
        '.11111111.',
        '........1.',
        '.......1..',
        '....1.1...',
        '....1.....',
        '....1.....',
        '...1......',
        '..1.......',
        '.1........',
        '..........',
    ],
    'ン': [
        '..........',
        '.11.......',
        '...1......',
        '........1.',
        '........1.',
        '.......1..',
        '......1...',
        '....11....',
        '.111......',
        '..........',
    ],
    'カ': [
        '....1.....',
        '....1.....',
        '.11111111.',
        '....1...1.',
        '....1...1.',
        '...1....1.',
        '...1....1.',
        '..1....1..',
        '.1...11...',
        '..........',
    ],
}


def build_mln_w05_buttons():
    """Update mln_w05.png Team Selection buttons from 円堂/鬼道 to よろい/ビアンカ."""
    path = SCRIPT_DIR / 'mln_w05.png'
    im = Image.open(path)
    assert im.size == (128, 128) and im.mode == 'P'
    px = im.load()

    labels = (
        (0, 'よろい', 30, 12),   # Button 0 (selected Team A)
        (24, 'ビアンカ', 24, 11),  # Button 1 (normal Team B)
        (48, 'よろい', 30, 12),  # Button 2 (normal Team A)
        (72, 'ビアンカ', 24, 11),  # Button 3 (selected Team B)
    )
    for y0, label, x_start, step in labels:
        # Restore clean button interior gradient across x=22..72, y_local=5..17.
        for yl in range(5, 18):
            bg = 0xC if yl <= 12 else 0xB
            for x in range(22, 72):
                px[x, y0 + yl] = bg
        # Draw 1px right+down drop shadow (0xA) then crisp white kana (0xF).
        for ci, ch in enumerate(label):
            bmp = GLYPHS[ch]
            gx = x_start + ci * step
            gy = y0 + 6
            for ry, row in enumerate(bmp):
                for rx, bit in enumerate(row):
                    if bit == '1':
                        px[gx + rx + 1, gy + ry + 1] = 0xA
            for ry, row in enumerate(bmp):
                for rx, bit in enumerate(row):
                    if bit == '1':
                        px[gx + rx, gy + ry] = 0xF

    im.save(path)


def install():
    build_ie0110_yoroi_sleeping()
    build_ie0115_tajin_mud()
    build_ie0118_narita_okinawa()
    build_mln_w05_buttons()


if __name__ == '__main__':
    install()
    print('Updated ie0110.png, ie0115.png, ie0118.png, mln_w05.png')
