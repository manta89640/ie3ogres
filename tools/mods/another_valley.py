"""Build Another Valley's selection XI, Shroud fixture and mountain kits."""
import copy
import struct
import tempfile
from pathlib import Path

from great_valley import GameData, MEIJI, items
from gv_tryouts import DAIKAKU, HEADPHONES, ISA, KAIZU, SHURIKEN, TRIAL
from shroud_academy import ANOTHER_BONUS, ANOTHER_TEAM as TEAM, TEAM_K, TEAM_K_MATCH, route
from shroud_gear import GLOVES
from shroud_kit import install_uniforms
from team_kit import team_graphics, team_uniform

NAME_PARTS = ('アナザー', 'ヴァリー')
NAME = ''.join(NAME_PARTS)
WEAR, KIT, UNIFORM = 610, 63, 936
INAZUMA_JAPAN = 1
YOSHIMINE, ROBOTEX, DREAM, SUMA = 3741, 3769, 3798, 3909
ROSTER = (YOSHIMINE, KAIZU, MEIJI, ISA, HEADPHONES, TRIAL, DREAM, SHURIKEN, DAIKAKU, SUMA, ROBOTEX)

SHIRT_BADGE = (
    '001eeee100', '11a9119a11', '19a2ee2a91', '1821ff1281', '16ef11fe61',
    '16f1991f61', '1effffffe1', '1e156651e1', 'd11555511d', '0000110000',
)
KITS = (
    ('2266df', 'ffc54a', '92e3ff', '122856', 'fff7de'),
    ('ffab2e', '163262', 'bceaff', '182c55', '10214a'),
    ('e1f6ff', '184dbc', 'efaa33', '225ac6', '12295a'),
    ('332063', '40c8ed', 'ffe088', '211940', 'ffda66'),
)


def shirt_pattern(x, y, tone):
    if x <= 13:
        height = y - 3*x//4
        if 12 <= height <= 15:
            return (tone-6)*4//10
        if height in (10, 17):
            return 4 + int(tone >= 12)
    return tone


def uniform(variant):
    return team_uniform(variant, TEAM, KIT, KITS, SHIRT_BADGE, shirt_pattern)


def squad(game):
    teams = {t['code']: t for t in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    team = copy.deepcopy(teams[TEAM_K])
    team.update(code=TEAM, teamNo=TEAM, name=NAME, fmtNormal=teams[INAZUMA_JAPAN]['fmtNormal'],
                captainUnitNo=MEIJI, wearNo=WEAR)
    for slot, member in enumerate(team['members'], 1):
        unit = ROSTER[slot-1] if slot <= len(ROSTER) else 0
        member.update(unitNo=unit, rosterSlot=slot if unit else 0, uniformNo=slot if unit else 0,
                      levelOffset=0, aiCmdMode=0)
    teams[TEAM] = team
    game.save_teams(list(teams.values()))
    return teams


def rewards(game):
    items(game, kits={UNIFORM: (NAME, WEAR)})
    path = game.logic / 'itemsortlist.dat'
    order = [n for n, in struct.iter_unpack('<H', path.read_bytes())]
    if UNIFORM not in order:
        order.insert(order.index(935)+1, UNIFORM)
        path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    bonus = copy.deepcopy(bonuses[TEAM_K_MATCH])
    bonus['dropItems'][:2] = [UNIFORM, GLOVES]
    bonus['dropRates'][0] = 25
    bonus['extraDropRates'][0] = 0
    assert bonuses[ANOTHER_BONUS]['dropItems'] in ([0]*3, [UNIFORM, 1002, 925], bonus['dropItems'])
    bonuses[ANOTHER_BONUS] = bonus
    game.save_simple('clbonus.json', bonuses)


if __name__ == '__main__':
    game = GameData()
    route(game, squad(game))
    rewards(game)
    with tempfile.TemporaryDirectory() as temp:
        team_graphics(Path(temp), TEAM, NAME_PARTS, [0, 1, 2, 3, 2, 4, 5, 6, 7, 8, 9, 10, 10, 11, 11, 12])
    install_uniforms(game, WEAR, KIT, uniform)
