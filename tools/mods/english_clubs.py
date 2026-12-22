"""Install the English club challenge at the Raimon gate."""
import copy
import struct
import tempfile
from pathlib import Path

from great_valley import DATA, GameData, items, table
from great_valley_recruits import PRINCIPAL, RAIMON_STUDENT
from great_valley_story import call, encode, expr
from shroud_academy import LOGIC, NODE
from skip_prologue import pack, read_archive, ssd, text

TITLE = 'イングランドクラブ対戦ルート'
QUESTION = 'イングランドのクラブに挑戦する？'
SOUTHAMPTON_HOME, SOUTHAMPTON_AWAY = 565, 567
ARSENAL_MATCH = 710
PRIME_LEGEND_MANUAL = 263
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
POSITIONS = ((30, 44), (84, 44), (138, 44), (192, 44), (192, 106), (138, 106), (84, 106))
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
        team.update(code=code, teamNo=code, name=name, fmtNormal=(1, 9, 26, 22, 9, 48)[i],
                    captainUnitNo=roster[9], wearNo=FIRST_WEAR + 4*i, homeUniformFlg=1,
                    wearNoNext=0, teamNameNoNext=0)
        for slot, member in enumerate(team['members'], 1):
            unit = roster[slot-1] if slot <= len(roster) else 0
            member.update(unitNo=unit, rosterSlot=slot if unit else 0, uniformNo=slot if unit else 0,
                          levelOffset=0, aiCmdMode=0)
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
                              dropRates=[100, 0, 0], extraDropRates=[0]*3)
        start, source = (FIRST_MATCH+i)*48, TEMPLATES[i]*48
        assert struct.unpack_from('<H', raw, start)[0] in (0, FIRST_TEAM+i)
        raw[start:start+46] = raw[source:source+46]
        struct.pack_into('<HBB', raw, start, FIRST_TEAM+i, 1, level)
        struct.pack_into('<H', raw, start+4, STADIUMS[FIRST_MATCH+i])
        player_kit = SOUTHAMPTON_AWAY if FIRST_MATCH+i == ARSENAL_MATCH else SOUTHAMPTON_HOME
        struct.pack_into('<H', raw, start+6, player_kit)
        struct.pack_into('<H', raw, start+12, bonus)
        struct.pack_into('<H', raw, start+18, MUSIC[i])
    size = table.record_size(schema)
    game.save_simple('games.json', [table.decode_record(schema, raw, i) for i in range(0, len(raw), size)])
    game.save_simple('clbonus.json', bonuses)


def board():
    titles = LOGIC / 'BattleRouteTitle.dat'
    labels = titles.read_bytes()
    if labels[363] == 255:
        titles.write_bytes(labels[:363] + struct.pack('<B32s', 11, TITLE.encode('cp932')) + labels[363:])
    else:
        assert labels[363:396] == struct.pack('<B32s', 11, TITLE.encode('cp932'))
    stock = list(NODE.iter_unpack((LOGIC / 'PracticeGame1F.dat').read_bytes()))
    assert all(row[0] == 65535 for row in stock[21:27])
    nodes = [stock[-1]] * len(stock)
    nodes[0] = (0, 0, *POSITIONS[0], 0, 0, stock[0][6], b'0', 0, 21, -1, -1, -1, 0, 0)
    results = LOGIC / 'PracticeDataF.dat'
    data = bytearray(results.read_bytes())
    for i, (name, _, _) in enumerate(CLUBS):
        slot, match = 21+i, FIRST_MATCH+i
        nodes[slot] = (1, slot, *POSITIONS[i+1], 0, FIRST_TEAM+i, name.encode('cp932'), b'0', match,
                       slot-1 if i else 0, slot+1, -1, -1, 0, 0)
        offset = (205+i)*18
        if offset == len(data):
            data.extend(data[197*18:198*18])
        else:
            assert struct.unpack_from('<H', data, offset)[0] in (65535, match)
        struct.pack_into('<HH', data, offset, match, slot)
    prize = struct.pack('<H24sH22s', 0, 'なし'.encode('cp932'), PRIME_LEGEND_MANUAL, 'プライムレジェンド'.encode('cp932'))
    nodes[27] = (2, 27, 30, 106, 0, *struct.unpack('<H26s22s', prize), 0, 26, -1, -1, -1, 0, 0)
    if len(data) == 211*18:
        data.extend(data[201*18:202*18])
    assert struct.unpack_from('<HH', data, 211*18) in ((0, 25), (0, 27))
    struct.pack_into('<HH', data, 211*18, 0, 27)
    results.write_bytes(data)
    (LOGIC / 'PracticeGame11F.dat').write_bytes(b''.join(NODE.pack(*row) for row in nodes))


def gate():
    archives = {}
    for name in ('eve', 'evet'):
        paths = [DATA / 'script' / (name + ext) for ext in ('.pkb', '.pkh')]
        archives[name] = dict(read_archive(*paths))
    events, messages = archives.values()
    dialogue = messages[RAIMON_STUDENT]
    if QUESTION.encode('cp932') in dialogue:
        return
    student = text.tree_from_insts(ssd.parse(events[RAIMON_STUDENT], False))
    talk = student[1]['block']
    body = QUESTION.encode('cp932') + b'\0'
    body += bytes(-len(body) % 4)
    size = len(body) + 4
    messages[RAIMON_STUDENT] += struct.pack('>I', size) + body
    prompt = call(0x301D, {'str': f'@{len(dialogue)},{size}'})
    prompt['wait'] = 0
    accept = [call(0x301E), call(0x7001, {'ptr': 'G63'}, FIRST_TEAM), call(0x3003, 1, PRINCIPAL, 4131)]
    decline = talk[-1]['block']
    assert decline[0] == call(0x301E)
    talk[-1] = {'block': [decline[0], talk[0], prompt, call(0x3057), call(0x6008, expr(0x4020)),
                          {'block': accept}, call(0x600C, 1), {'block': decline}]}
    events[RAIMON_STUDENT] = encode(student)
    principal = text.tree_from_insts(ssd.parse(events[PRINCIPAL], False))
    shroud = call(0x6008, expr(0x7003, {'var': 'G63'}, 669))
    event, = (n['block'] for n in principal if n.get('block', [])[:1] == [shroud])
    direct = copy.deepcopy(event[1]['block'])
    assert [n['op'] for n in direct[:3]] == [0x201B, 0x30F5, 0x30F6]
    # Use unused result slots in bank 1 without marking its stock route opened.
    direct[1]['args'] = [{'int': 1}]
    del direct[2]
    event[:0] = [call(0x6008, expr(0x7003, {'var': 'G63'}, FIRST_TEAM)), {'block': direct}, call(0x600C, 1)]
    events[PRINCIPAL] = encode(principal)
    with tempfile.TemporaryDirectory() as temp:
        for name, records in archives.items():
            paths = [Path(temp) / (name + ext) for ext in ('.pkb', '.pkh')]
            pack(sorted(records.items()), *paths, compress=name == 'eve')
            assert dict(read_archive(*paths)) == records
            for path in paths:
                (DATA / 'script' / path.name).write_bytes(path.read_bytes())


if __name__ == '__main__':
    game = GameData()
    squads(game)
    fixtures(game)
    board()
    gate()
