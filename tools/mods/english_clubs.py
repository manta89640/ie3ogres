"""Install the English club challenge at the Raimon gate."""
import copy
import struct

from great_valley import GameData, items, table
from shroud_academy import ENGLAND, ENGLAND_BONUS, LOGIC, NODE, equip, node_position

TITLE = 'イングランドクラブ対戦ルート'
SOUTHAMPTON_HOME, SOUTHAMPTON_AWAY = 565, 567
ARSENAL_MATCH = 710
ENGLAND_MATCH, ENGLAND_LEVEL, ENGLAND_SLOT = 703, 60, 28
CITY_SLOT, PRIZE_SLOT = 26, 27
NEO_TEMPEST_MANUAL, NEO_TEMPEST = 841, 510
FIRST_TEAM, FIRST_MATCH, FIRST_WEAR = 673, 706, 577
FIRST_ITEM, FIRST_BONUS = 928, 504
OFFICIAL_MATCH, TEIKOKU, FFI_WORLD_STAGE, LITTLE_GIGANT = 1, 4, 34, 37
MUSIC = (OFFICIAL_MATCH, TEIKOKU, OFFICIAL_MATCH, OFFICIAL_MATCH, FFI_WORLD_STAGE, LITTLE_GIGANT)
CLUBS = (
    ('イーストリー', 14, (2796, 3920, 3807, 3631, 3840, 3630, 2766, 3874, 3654, 3794, 2793, 3721, 3648, 2560, 3887, 3621)),
    ('ポーツマス', 22, (3828, 3677, 2700, 2749, 791, 3806, 2921, 3805, 3628, 3683, 1096, 3635, 3757, 3623, 3889, 3748)),
    ('フラム', 34, (2926, 3687, 823, 3791, 2795, 2794, 3896, 3632, 3875, 2771, 2640, 2590, 3664, 3900, 3698, 2916)),
    ('リヴァプール', 37, (3639, 3706, 2925, 2867, 3884, 2639, 3672, 315, 3871, 3726, 3787, 2591, 3644, 3731, 3897, 3650)),
    ('アーセナル', 44, (3667, 3666, 705, 3674, 2559, 3756, 2671, 3921, 2569, 2728, 3910, 3663, 3894, 3895, 3691, 3800)),
    ('マンシティ', 49, (930, 3879, 3724, 3636, 3899, 3679, 3649, 3878, 3830, 2517, 3779, 3670, 2810, 2540, 2589, 3925)),
)
POSITIONS = {
    0: (0, 30, 38), 21: (0, 30, 115), 22: (0, 107, 115), 23: (0, 184, 115), 24: (0, 184, 38),
    25: (1, 30, 38), 26: (1, 107, 38), ENGLAND_SLOT: (1, 107, 115), PRIZE_SLOT: (1, 184, 115),
}
FORMATIONS = (8, 9, 10, 22, 14, 48)
CLUB_GEAR = ((602, 652), (175, 647), (167, 657), (608, 658), (982, 1004), (977, 1006))
TEMPLATES = (77, 76, 79, 81, 83, 86)
ST_MARYS, FRATTON_PARK, WEMBLEY = 151, 152, 153
STADIUMS = {706: ST_MARYS, 707: FRATTON_PARK, 708: ST_MARYS, 709: ST_MARYS,
            ARSENAL_MATCH: WEMBLEY, 711: WEMBLEY}


def squads(game):
    teams = {team['code']: team for team in game.load_teams()}
    for i, (name, _, roster) in enumerate(CLUBS):
        code = FIRST_TEAM + i
        assert code not in teams or teams[code]['name'] == name
        team = copy.deepcopy(teams[50])
        team.update(code=code, teamNo=code, name=name, fmtNormal=FORMATIONS[i],
                    captainUnitNo=roster[9], wearNo=FIRST_WEAR + 4*i, homeUniformFlg=1,
                    wearNoNext=0, teamNameNoNext=0)
        for slot, member in enumerate(team['members'], 1):
            unit = roster[slot-1] if slot <= len(roster) else 0
            member.update(unitNo=unit, rosterSlot=slot if unit else 0, uniformNo=slot if unit else 0,
                          levelOffset=0, aiCmdMode=0)
        equip(team, *CLUB_GEAR[i])
        teams[code] = team
    game.write('team.json', dict(game.doc('team.json'), entries=list(teams.values())))


def fixtures(game):
    kits = {FIRST_ITEM+i: (name, FIRST_WEAR+4*i) for i, (name, _, _) in enumerate(CLUBS)}
    items(game, kits=kits)
    path = LOGIC / 'itemsortlist.dat'
    order = [n for n, in struct.iter_unpack('<H', path.read_bytes()) if n not in kits]
    index = order.index(970) + 1
    order[index:index] = kits
    path.write_bytes(struct.pack(f'<{len(order)}H', *order))
    bonuses = game.doc('clbonus.json')['entries']
    doc = game.doc('games.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    for row in doc['entries']:
        table.encode_record(schema, row, raw)
    for i, (_, level, _) in enumerate(CLUBS):
        bonus, item = FIRST_BONUS+i, FIRST_ITEM+i
        assert bonuses[bonus]['dropItems'] in ([0]*3, [item, 0, 0])
        bonuses[bonus] = dict(bonuses[TEMPLATES[i]], dropItems=[item, 0, 0],
                              dropRates=[25, 0, 0], extraDropRates=[0]*3)
        start, source = (FIRST_MATCH+i)*48, TEMPLATES[i]*48
        assert struct.unpack_from('<H', raw, start)[0] in (0, FIRST_TEAM+i)
        raw[start:start+46] = raw[source:source+46]
        struct.pack_into('<HBB', raw, start, FIRST_TEAM+i, 1, level)
        struct.pack_into('<H', raw, start+4, STADIUMS[FIRST_MATCH+i])
        player_kit = SOUTHAMPTON_AWAY if FIRST_MATCH+i == ARSENAL_MATCH else SOUTHAMPTON_HOME
        struct.pack_into('<H', raw, start+6, player_kit)
        struct.pack_into('<H', raw, start+12, bonus)
        struct.pack_into('<H', raw, start+18, MUSIC[i])
    start = ENGLAND_MATCH * 48
    assert struct.unpack_from('<H', raw, start)[0] in (0, ENGLAND)
    raw[start:start+46] = raw[79*48:79*48+46]
    struct.pack_into('<HBBH', raw, start, ENGLAND, 1, ENGLAND_LEVEL, WEMBLEY)
    struct.pack_into('<H', raw, start+12, ENGLAND_BONUS)
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)])
    game.save_simple('clbonus.json', bonuses)


def board():
    game = GameData()
    items(game, manuals={NEO_TEMPEST_MANUAL: NEO_TEMPEST})
    sort = LOGIC / 'itemsortlist.dat'
    order = [item for item, in struct.iter_unpack('<H', sort.read_bytes())]
    if NEO_TEMPEST_MANUAL not in order:
        order.insert(order.index(864) + 1, NEO_TEMPEST_MANUAL)
        sort.write_bytes(struct.pack(f'<{len(order)}H', *order))
    prize_name = game.load_commands()[NEO_TEMPEST]['name']

    titles = LOGIC / 'BattleRouteTitle.dat'
    labels = titles.read_bytes()
    if labels[363] == 255:
        titles.write_bytes(labels[:363] + struct.pack('<B32s', 11, TITLE.encode('cp932')) + labels[363:])
    else:
        assert labels[363:396] == struct.pack('<B32s', 11, TITLE.encode('cp932'))
    stock = list(NODE.iter_unpack((LOGIC / 'PracticeGame1F.dat').read_bytes()))
    assert all(row[0] == 65535 for row in stock[21:ENGLAND_SLOT+1])
    nodes = [stock[-1]] * len(stock)
    nodes[0] = (*node_position(0, 0, *POSITIONS[0]), 0, 0, stock[0][6], b'0', 0, 21, -1, -1, -1, 0, 0)
    results = LOGIC / 'PracticeDataF.dat'
    data = bytearray(results.read_bytes())
    for i, (name, _, _) in enumerate(CLUBS):
        slot, match = 21+i, FIRST_MATCH+i
        nodes[slot] = (*node_position(1, slot, *POSITIONS[slot]), 0, FIRST_TEAM+i, name.encode('cp932'), b'0', match,
                       slot-1 if i else 0, ENGLAND_SLOT if slot == CITY_SLOT else slot+1, -1, -1, 0, 0)
        offset = (205+i)*18
        if offset == len(data):
            data.extend(data[197*18:198*18])
        else:
            assert struct.unpack_from('<H', data, offset)[0] in (65535, match)
        struct.pack_into('<HH', data, offset, match, slot)
    nodes[ENGLAND_SLOT] = (*node_position(1, ENGLAND_SLOT, *POSITIONS[ENGLAND_SLOT]), 0, ENGLAND, 'イングランド'.encode('cp932'), b'0',
                           ENGLAND_MATCH, CITY_SLOT, PRIZE_SLOT, -1, -1, 0, 0)
    # Reuse England's result row, keeping the existing City and chest save slots.
    assert struct.unpack_from('<HH', data, 202*18) in ((ENGLAND_MATCH, 26), (ENGLAND_MATCH, ENGLAND_SLOT))
    struct.pack_into('<HH', data, 202*18, ENGLAND_MATCH, ENGLAND_SLOT)
    prize = struct.pack('<H24sH22s', 0, 'なし'.encode('cp932'), NEO_TEMPEST_MANUAL, prize_name.encode('cp932'))
    nodes[PRIZE_SLOT] = (*node_position(2, PRIZE_SLOT, *POSITIONS[PRIZE_SLOT]), 0, *struct.unpack('<H26s22s', prize),
                         0, ENGLAND_SLOT, -1, -1, -1, 0, 0)
    if len(data) == 211*18:
        data.extend(data[201*18:202*18])
    assert struct.unpack_from('<HH', data, 211*18) in ((0, 25), (0, 27))
    struct.pack_into('<HH', data, 211*18, 0, 27)
    results.write_bytes(data)
    (LOGIC / 'PracticeGame11F.dat').write_bytes(b''.join(NODE.pack(*row) for row in nodes))


if __name__ == '__main__':
    game = GameData()
    squads(game)
    fixtures(game)
    board()
