"""Great Valley's starting formation, F-Great V."""

import struct

from story_archive import ROOT
from gamedata import GameData, ieutil, table

FORMATION = 50
ITEM = 517
NAME = 'Ｆ－Ｇｒｅａｔ　Ｖ'
WILD_PARK = 4
DOT_PRISON = 15
SLOT = 136
RECORD = 0x620

# Width and depth are percentages of the pitch from the attacking goal.
WIDTHS = (50, 25, 50, 75, 7, 93, 40, 60, 7, 50, 93)
DEPTHS = {
    0: (96, 82, 76, 66, 66, 58, 50),
    1: (96, 85, 79, 71, 72, 66, 60),
    2: (94, 66, 58, 41, 37, 26, 14),
    3: (99, 88, 82, 73, 74, 66, 57),
    10: (93, 60, 52, 36, 32, 21, 10),
    11: (99, 80, 74, 65, 65, 57, 49),
    12: (96, 72, 64, 48, 45, 33, 19),
    13: (99, 92, 86, 76, 76, 68, 60),
}


def formation_record(template):
    result = bytearray(template)
    # Keep the matching set-piece assignments for the two wings and central pair.
    for slot, source in enumerate((1, 2, 3, 4, 5, 8, 6, 7, 9, 10, 11)):
        start = 64 + slot*SLOT
        src = 64 + (source-1)*SLOT
        result[start:start+SLOT] = template[src:src+SLOT]
    for phase, depths in DEPTHS.items():
        keeper, central, outer, wingback, holding, attacking, forward = depths
        positions = (keeper, outer, central, outer, wingback, wingback,
                     holding, attacking, forward, forward, forward)
        offset = 72 + phase*8
        for x, y in zip(WIDTHS, positions, strict=True):
            struct.pack_into('<ii', result, offset, round(x*4096/100), round(y*4096/100))
            offset += SLOT
    return result


def install_pitch(logic):
    index, body = logic/'fmt.pkh', logic/'fmt.pkb'
    header, data = bytearray(index.read_bytes()), body.read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    codes = struct.unpack_from(f'<{count}I', header, 48)
    assert len(data) == count*RECORD and struct.unpack_from('<I', header, 28) == (RECORD,)
    records = {code: data[i*RECORD:(i+1)*RECORD] for i, code in enumerate(codes)}
    records[FORMATION] = formation_record(records[DOT_PRISON])
    header = header[:48] + b''.join(struct.pack('<I', code) for code in sorted(records))
    header.extend(b'\xff' * (-len(header) % 16))
    struct.pack_into('<H', header, 16, len(header))
    struct.pack_into('<H', header, 22, len(records))
    packed = b''.join(records[code] for code in sorted(records))
    if packed != data:
        body.write_bytes(packed)
    if header != index.read_bytes():
        index.write_bytes(header)


def install_menu(game):
    # Each fmtsm JSON row contains two consecutive 96-byte formation records.
    menus = game.doc('fmtsm.json')['entries']
    coords = [80,160, 51,130, 80,132, 109,130, 29,104, 131,104,
              70,88, 90,76, 40,48, 80,48, 124,48]
    # D-pad neighbours in up, down, left, right order, including the bench.
    links = ((3,10,2,4), (5,1,4,3), (7,1,2,4), (6,1,3,12), (9,2,6,7), (11,4,7,12),
             (8,3,5,6), (10,7,9,11), (2,5,11,10), (1,8,9,11), (4,6,10,12),
             (15,1,6,13), (16,15,12,14), (16,16,13,5), (13,12,1,16), (14,13,15,1))
    bench = menus[DOT_PRISON//2]['defenseData'][:10]
    menus[FORMATION//2].update(offenseCoords=coords, offenseData=bench + [n for link in links for n in link])
    game.save_simple('fmtsm.json', menus)

    intros = game.doc('pintro.json')['entries']
    intro = intros[FORMATION]
    lower = ((12,12,4,4), (2,7,4,2), (12,4,0,4), (22,7,-4,2), (1,0,4,2), (23,0,-4,2))
    upper = ((8,14,4,-3), (16,9,-4,-3), (2,0,4,-3), (12,0,0,3), (22,0,-4,-3))
    # Both screens start together. Stagger arrivals across the full eleven.
    intro['header'] = []
    for role, (x, y, dx, dy) in enumerate(lower + upper, 1):
        duration = 3 * (role + 1)
        order = role if role <= 6 else role - 6
        entry = [role, x, y, dx & 255, dy & 255, duration, order]
        if role <= 6:
            intro['header'].extend(entry)
        else:
            intro[f'slot{role - 7}'] = entry
    intro['slot5'] = [0] * 7
    intro['tail'] = [0] * 12
    game.save_simple('pintro.json', intros)


def install_item(game):
    doc = game.doc('item.json')
    schema = table.parse_schema(doc['schema'])
    raw = bytearray()
    table.encode_record(schema, doc['entries'][ITEM], raw)
    item = bytearray(ieutil.decrypt_dat(raw, 44))
    assert not item[29] or item.startswith(NAME.encode('cp932'))
    struct.pack_into('<29sB5H', item, 0, NAME.encode('cp932'), 14, 0, 0, 3001, 0, FORMATION)
    doc['entries'][ITEM] = table.decode_record(schema, ieutil.encrypt_dat(bytes(item), 44), 0)
    descriptions = game.doc('item.str.json')
    desc = descriptions['entries'][ITEM]
    assert desc['slot'] == int.from_bytes(item[42:], 'little')
    desc['text'] = '両翼を広げた陣形。\n３－４－３'
    game.write('item.json', doc)
    game.write('item.str.json', descriptions)


def install(game):
    install_pitch(game.logic)
    install_menu(game)
    install_item(game)


if __name__ == '__main__':
    install(GameData(ROOT))
