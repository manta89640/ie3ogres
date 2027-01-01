"""Install Inazuma Senbatsu's FFI match and four Japan strips."""
import copy
import struct
import tempfile
from pathlib import Path

from great_valley import DATA, GameData, colors, items
from english_kits import GLYPHS, ramp, set_pixels
from nitro import nsbtx
from shroud_kit import install_uniforms, register_texture
from team_kit import team_graphics

NAME = 'イナズマ選抜'
TEAM, WEAR, KIT, UNIFORM = 684, 618, 64, 939
BOW_AND_ARROW, HIDE = 17, 2476
ROSTER = (2421, 2264, 2835, 3223, HIDE, 3069, 3427, 3755, 3312, 3090, 3071,
          2361, 2463, 3429, 3369, 3231)
PATTERNS = (
    ('c51e38', '251e2d', 'e89f55', 'f6ece7', 'fff6ef'),
    ('e7a249', '382733', '792537', 'f7d1a2', '291a21'),
    ('faf1ea', '88172b', 'c06a39', 'a21531', '78122b'),
    ('38466a', '202944', 'c83746', 'e3e0db', 'fff4e6'),
)
PATCH = (
    '0000001f10', '00001fe100', '0111fe1110', '163ee13511', '116efe1a11',
    '011dd1a910', '116d1a9611', '01d1993110', '001ded1100', '0001110000',
)
CREST = '000000 211018 521029 831029 9c1029 bd1831 de3941 f67b62 733110 cd7320 e69439 ffde94 735263 9ca4b4 cdd5de fff6ee'


def uniform(variant):
    main, shorts, trim, accent, number = PATTERNS[variant-1]
    data = bytearray((DATA / f'model/char/ptb/ptb00150{variant}.nsbtx').read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))

    def dye(name, values, start=0):
        offset = model['palData'] + model['palettes'][name+'_pl'] + start*2
        data[offset:offset+2*len(values)] = colors(' '.join(values))

    def cloth(color, count, low=.49):
        return ramp(color, [low + (1-low)*i/(count-1) for i in range(count)])

    if variant % 2:
        shirt = cloth(main, 9) + cloth(trim, 4) + cloth(accent, 2, .78) + [trim]
        dye('pants00', cloth(shorts, 11, .6) + cloth(main, 5))
        dye('socks00', cloth(trim, 2, .7) + cloth(main, 6))
        portrait = (0, 2, 5, 8, 12, 10, 9, 2, 13, 14, 14)
    elif variant == 4:
        shirt = ['080810'] + cloth(main, 8, .55) + [trim, '85869b', 'e25256'] + cloth(accent, 4, .7)
        dye('pants00', cloth(shorts, 16, .55))
        dye('socks00', [shorts, trim, 'e25256'] + cloth(accent, 5, .68))
        dye('uni01', cloth(trim, 5) + cloth(accent, 3))
        portrait = (10, 12, 13, 14, 15, 15, 9, 11, 2, 5, 8)
    else:
        shirt = ['080810'] + cloth(shorts, 5) + cloth(trim, 2, .68) + cloth(main, 8)
        dye('pants00', cloth(shorts, 16))
        dye('socks00', cloth(trim, 2, .75) + cloth(shorts, 6))
        dye('uni01', cloth(trim, 5) + cloth(accent, 3))
        portrait = (0, 1, 2, 3, 4, 5, 6, 7, 9, 12, 15)
    dye('uni00', shirt)
    dye('no00', cloth(number, 15, .6), 1)
    dye('sch00', CREST.split())
    set_pixels(data, model, 'sch00', [int(ch, 16) for row in PATCH for ch in row.ljust(16, '0')] + [0]*96)
    register_texture(KIT*100+variant, data)
    return ' '.join(shirt[i] for i in portrait)


def graphics(temp):
    GLYPHS['イナズマ'] = (15, (3,62), (2,46), (2,56), (9,57), (97,141), (2,38))
    GLYPHS['選抜'] = (567, (61,105), (52,91), (59,99), (63,88), (149,174), (25,47))
    GLYPHS['Ｓ'] = (35, None, None, None, None, None, (4,11))
    team_graphics(temp, TEAM, ('イナズマ', '選抜'), [0,1,2,3,3,4,5,5,6,7,8,8,9,10,11,12],
                  pickup_name=('イナズマ', 'Ｓ'))


def squad(game):
    teams = {team['code']: team for team in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    team = copy.deepcopy(teams[1])
    team.update(code=TEAM, teamNo=TEAM, name=NAME, teamNameNoNext=0, fmtNormal=BOW_AND_ARROW,
                captainUnitNo=HIDE, wearNo=WEAR)
    for slot, member in enumerate(team['members'], 1):
        unit = ROSTER[slot-1] if slot <= len(ROSTER) else 0
        member.update(unitNo=unit, rosterSlot=slot if unit else 0, uniformNo=slot if unit else 0,
                      levelOffset=0, aiCmdMode=0)
    teams[TEAM] = team
    game.save_teams(list(teams.values()))
    return teams


def rewards(game):
    from shroud_academy import SENBATSU_BONUS
    items(game, kits={UNIFORM: (NAME, WEAR)})
    path = game.logic / 'itemsortlist.dat'
    order = [n for n, in struct.iter_unpack('<H', path.read_bytes())]
    if UNIFORM not in order:
        order.insert(order.index(938)+1, UNIFORM)
        path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    drops = [UNIFORM, 234, 271]
    assert bonuses[SENBATSU_BONUS]['dropItems'] in ([0]*3, drops)
    bonuses[SENBATSU_BONUS] = dict(bonuses[88], prestige=2000, exp=900, dropItems=drops,
                                   dropRates=[25]*3, extraDropRates=[0]*3)
    game.save_simple('clbonus.json', bonuses)


if __name__ == '__main__':
    from shroud_academy import route
    game = GameData()
    route(game, squad(game))
    rewards(game)
    with tempfile.TemporaryDirectory() as temp:
        graphics(Path(temp))
    install_uniforms(game, WEAR, KIT, uniform, (1501, 1502), source_wear=481)
