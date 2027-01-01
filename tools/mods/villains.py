"""Build the Villains squad, Shroud fixture, kit and rewards."""
import copy
import struct
import tempfile
from pathlib import Path

from great_valley import GameData, items
from kanpeki_no_daishou import SKILL, SKILL_BOOK
from shroud_academy import GENESIS_MATCH, VILLAINS_BONUS, VILLAINS_TEAM as TEAM, route
from shroud_kit import install_uniforms
from team_kit import team_graphics, team_uniform

NAME = 'ヴィランズ'
PHOENIX = 20
WEAR, KIT = 601, 61
UNIFORM, DEATH_BREAK, SUPERNOVA = 934, 753, 733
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
    (2141, 3989, 421, 507),
    (3909, 3990, None, 492),
    (3798, 3991, None, 490),
)


def restrict_moves(player, commands):
    moves = [(player[f'learn{i}Command'], player[f'learn{i}Level'], player[f'learn{i}Grade'])
             for i in range(4) if player[f'learn{i}Command']]
    custom = {commands[move]['category']: move for move, _, _ in moves
              if commands[move]['actCode'] >= 109000 and commands[move]['category'] in (5, 6, 7, 8)}
    kept = [(move, level, grade) for move, level, grade in moves
            if custom.get(commands[move]['category'], move) == move]
    for i, (move, level, grade) in enumerate(kept + [(0, 0, 0)] * (4 - len(kept))):
        player[f'learn{i}Command'] = move
        player[f'learn{i}Level'] = level
        player[f'learn{i}Grade'] = grade


def squad(game):
    players = game.load_players()
    commands = game.load_commands()
    by_id = {p['unitNo']: p for p in players if p['unitNo']}
    free = iter(p for p in players[1:] if not p['unitNo'])
    npc = {p['unitNo'] for p in game.doc('unitno_npc.json')['entries']}
    copies = {}
    for original, clone, previous, move in LOANS:
        source = by_id[original]
        assert clone not in npc
        target = by_id[clone] if clone in by_id else next(free)
        assert not target['unitNo'] or target['fullname'] == source['fullname']
        target.update(source, unitNo=clone, defaultWearNo=WEAR)
        if previous is None:
            assert move in [source[f'learn{i}Command'] for i in range(4)]
        else:
            slot, = (i for i in range(4) if source[f'learn{i}Command'] == previous)
            target[f'learn{slot}Command'] = move
            target[f'learn{slot}Level'] = 1
            target[f'learn{slot}Grade'] = 0
        restrict_moves(target, commands)
        copies[original] = clone
    game.save_players(players)
    teams = {team['code']: team for team in game.load_teams()}
    assert TEAM not in teams or teams[TEAM]['name'] == NAME
    team = copy.deepcopy(teams[33])
    team.update(code=TEAM, teamNo=TEAM, name=NAME, fmtNormal=PHOENIX,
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
    drops = [UNIFORM, DEATH_BREAK, SUPERNOVA]
    assert bonuses[VILLAINS_BONUS]['dropItems'] in ([0]*3, [UNIFORM, DEATH_BREAK, SKILL_BOOK],
                                                   [UNIFORM, DEATH_BREAK, 0], drops)
    bonuses[VILLAINS_BONUS] = dict(bonuses[GENESIS_MATCH], prestige=1500, exp=700, dropItems=drops,
                                   dropRates=[25]*3, extraDropRates=[0]*3)
    game.save_simple('clbonus.json', bonuses)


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


def shirt_pattern(x, y, tone):
    depth = y + x
    if x <= 13 and 12 <= depth <= 16:
        return (tone-6)*4//10
    if x <= 14 and 17 <= depth <= 18:
        return 4 + int(tone >= 12)
    return tone


def uniform(variant):
    return team_uniform(variant, TEAM, KIT, KITS, SHIRT_BADGE, shirt_pattern)


def graphics(temp):
    team_graphics(temp, TEAM, NAME, [0, 2, 3, 4, 4, 5, 6, 7, 8, 8, 2, 9, 10, 11, 12, 12])


if __name__ == '__main__':
    game = GameData()
    route(game, squad(game))
    rewards(game)
    with tempfile.TemporaryDirectory() as folder:
        graphics(Path(folder))
    install_uniforms(game, WEAR, KIT, uniform)
