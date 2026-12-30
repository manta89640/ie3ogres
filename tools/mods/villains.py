"""Build the Villains squad, Shroud fixture, kit and rewards."""
import copy
import struct
import tempfile
from pathlib import Path

from PIL import Image

from english_kits import LABELS, TILES, lettering, ramp, set_pixels, stock_pixels
from great_v import FORMATION
from great_valley import DATA, GameData, colors, items, register_png
from kanpeki_no_daishou import SKILL
from nitro import nsbtx
from shroud_academy import GENESIS_MATCH, VILLAINS_BONUS, VILLAINS_TEAM as TEAM, route
from shroud_kit import install_uniforms, nameplate, register_texture, source_label

NAME = 'ヴィランズ'
WEAR, KIT = 601, 61
UNIFORM, DEATH_BREAK, SKILL_BOOK = 934, 753, 873
CAPTAIN = 190
ROSTER = (181, 3898, 3741, 2142, 2150, 2151, 2147, CAPTAIN, 3769, 3909, 3798,
          2141, 2425, 188, 191, 189)
# Original unit, Villains unit, move replaced, new move.
LOANS = (
    (181, 3967, 229, 448),
    (2142, 3968, 333, 465),
    (2150, 3969, 267, 504),
    (2151, 3970, 294, 449),
    (2147, 3971, 158, 450),
    (CAPTAIN, 3972, 203, 476),
    (2425, 3973, 332, 105),
)


def squad(game):
    players = game.load_players()
    by_id = {p['unitNo']: p for p in players if p['unitNo']}
    free = iter(p for p in players[1:] if not p['unitNo'])
    npc = {p['unitNo'] for p in game.doc('unitno_npc.json')['entries']}
    copies = {}
    for original, clone, previous, move in LOANS:
        source = by_id[original]
        assert clone not in npc
        target = by_id[clone] if clone in by_id else next(free)
        assert not target['unitNo'] or target['fullname'] == source['fullname']
        slot, = (i for i in range(4) if source[f'learn{i}Command'] == previous)
        target.update(source, unitNo=clone, defaultWearNo=WEAR)
        target[f'learn{slot}Command'] = move
        target[f'learn{slot}Level'] = 1
        target[f'learn{slot}Grade'] = 0
        copies[original] = clone
    game.save_players(players)
    teams = {team['code']: team for team in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    team = copy.deepcopy(teams[33])
    team.update(code=TEAM, teamNo=TEAM, name=NAME, fmtNormal=FORMATION,
                captainUnitNo=copies[CAPTAIN], wearNo=WEAR)
    for slot, member in enumerate(team['members'], 1):
        unit = ROSTER[slot-1] if slot <= len(ROSTER) else 0
        member.update(unitNo=copies.get(unit, unit), rosterSlot=slot if unit else 0,
                      uniformNo=slot if unit else 0, levelOffset=0, aiCmdMode=0)
    teams[TEAM] = team
    game.save_teams(list(teams.values()))
    return teams


def rewards(game):
    items(game, {SKILL_BOOK: SKILL}, {UNIFORM: (NAME, WEAR)})
    prices = game.doc('command_price.json')['entries']
    prices[SKILL_BOOK] = dict(itemType=15, buyPrice=SKILL, sellPrice=0)
    game.save_simple('command_price.json', prices)
    path = game.logic / 'itemsortlist.dat'
    order = [i for i, in struct.iter_unpack('<H', path.read_bytes())]
    for item, previous in ((UNIFORM, 933), (SKILL_BOOK, 927)):
        if item not in order:
            order.insert(order.index(previous)+1, item)
    path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    drops = [UNIFORM, DEATH_BREAK, SKILL_BOOK]
    assert bonuses[VILLAINS_BONUS]['dropItems'] in ([0]*3, drops)
    bonuses[VILLAINS_BONUS] = dict(bonuses[GENESIS_MATCH], dropItems=drops, dropRates=[25]*3, extraDropRates=[0]*3)
    game.save_simple('clbonus.json', bonuses)


def graphics(temp):
    badge = source_label('mgu_tu', TEAM)
    pickup = Image.new('P', (40, 40))
    pickup.putpalette(badge.getpalette())
    pickup.paste(badge, (4, 4))
    images = {'pkup_e': pickup}
    for kind in LABELS:
        if kind == 'po_s':
            image = nameplate(kind, (), badge, [0, 2, 3, 4, 4, 5, 6, 7, 8, 8, 2, 9, 10, 11, 12, 12])
        else:
            image = nameplate(kind, TILES['po_t'][-3:] if kind == 'po_t' else ())
        lettering(image, NAME, kind)
        images[kind] = image
    for kind, image in images.items():
        image.save(temp/'team.png', bits=4)
        register_png(temp/'team.png', DATA/'pic2d/team'/kind, f'{kind}{TEAM:08}.png')


SHIRT_BADGE = (
    '6860000665', '0875006860', '0587008750', '2278568623', '2e687875d2',
    '0eb6885be0', '0eca77aee0', '0eee65bee0', '00eedded00', '000dddd000',
)
# Shirt, chevron, piping, shorts and numbers.
KITS = (
    ('203984', 'ffdc39', 'ef2939', '192052', 'ffef73'),
    ('cf2141', 'ffda39', '352052', '251839', 'fff7ce'),
    ('70efea', '203984', 'dc2141', 'f0faff', '171039'),
    ('ffcf31', '30205a', 'ce1841', '30205a', '201039'),
)


def uniform(variant):
    keeper = variant % 2 == 0
    main, trim, accent, shorts, number = KITS[variant-1]
    data = bytearray((DATA/f'model/char/ptb/ptb00510{1+keeper}.nsbtx').read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    cloth = (.47, .57, .63, .69, .75, .81, .87, .93, 1, 1.09)
    if keeper:
        shirt = ramp(trim, (.4, .55, .68, .79, .91, 1)) + ramp(accent, (.66, 1)) + ramp(main, cloth[2:])
        portrait = (0, 6, 9, 11, 13, 15, 1, 3, 5, 4, 2)
    else:
        shirt = ramp(trim, (.51, .7, .87, 1)) + ramp(accent, (.68, 1)) + ramp(main, cloth)
        portrait = (6, 7, 8, 12, 15, 1, 2, 3, 4, 5, 0)
        raw = (DATA/'model/char/ptb/ptb002401.nsbtx').read_bytes()
        stock = nsbtx.read_tex0(raw, nsbtx.find_tex0(raw))
        pixels = stock_pixels(stock, 'uni00')
        for i, tone in enumerate(pixels):
            x, y = i % 64, i // 64
            if x >= 43:
                if tone < 6:
                    pixels[i] = tone-2
                continue
            # The first columns wrap from the centre of the chest to the side seam.
            depth = y + x
            if x <= 13 and 12 <= depth <= 16:
                pixels[i] = (tone-6)*4//10
            elif x <= 14 and 17 <= depth <= 18:
                pixels[i] = 4 + int(tone >= 12)
        set_pixels(data, model, 'uni00', pixels)
    badge = bytearray(256)
    for y, row in enumerate(SHIRT_BADGE, 5):
        badge[y*16:y*16+10] = bytes(int(pixel, 16) for pixel in row)
    set_pixels(data, model, 'sch00', badge)
    palettes = {
        'uni00': shirt, 'pants00': ramp(shorts, tuple(.32 + .05*i for i in range(16))),
        'socks00': ramp(trim, (.62, .77, 1)) + ramp(main, (.51, .65, .79, .9, 1)),
        'no00': ['000000'] + [number]*15,
        'sch00': bytes(source_label('po_e', TEAM).getpalette()).hex(' ', 3).split(),
        'uni01': ramp(main, cloth[::2]) + [main, '191431', 'fff7de'],
    }
    for key, palette in palettes.items():
        start = model['palData'] + model['palettes'][key+'_pl']
        data[start:start+len(palette)*2] = colors(' '.join(palette))
    register_texture(100*KIT+variant, data)
    return ' '.join(shirt[i] for i in portrait)


if __name__ == '__main__':
    game = GameData()
    route(game, squad(game))
    rewards(game)
    with tempfile.TemporaryDirectory() as folder:
        graphics(Path(folder))
    install_uniforms(game, WEAR, KIT, uniform)
