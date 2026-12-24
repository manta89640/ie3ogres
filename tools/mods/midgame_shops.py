"""Stock the GB and Argentina Hihoudou shops with wind shot manuals."""
import struct

from great_valley import GameData, ieutil, table

SHOP = struct.Struct('<32H')
# Shop, item, command, price, last shot in stock, inventory sort predecessor.
MANUALS = (
    (10, 862, 503, 4200, 700, 248),
    (13, 863, 500, 10000, 180, 736),
)


def install(game):
    commands = game.load_commands()
    items = game.doc('item.json')
    schema = table.parse_schema(items['schema'])
    descriptions = game.doc('item.str.json')
    stock_path = game.logic / 'shop.dat'
    order_path = game.logic / 'itemsortlist.dat'
    stock = bytearray(stock_path.read_bytes())
    order = [i for i, in struct.iter_unpack('<H', order_path.read_bytes())]

    for shop, item, command, price, last_shot, predecessor in MANUALS:
        move = commands[command]
        assert move['category'] == 7 and move['element'] == 1 and not move['partnerCount']
        raw = bytearray()
        table.encode_record(schema, items['entries'][item], raw)
        record = bytearray(ieutil.decrypt_dat(raw, 44))
        assert struct.unpack_from('<BH', record, 29) in ((0, 0), (15, command))
        struct.pack_into('<29sBHHH6x', record, 0, move['name'].encode('cp932'), 15, command, price, 0xa3d)
        items['entries'][item] = table.decode_record(schema, ieutil.encrypt_dat(bytes(record), 44), 0)
        desc = descriptions['entries'][item]
        assert desc['slot'] == int.from_bytes(record[42:], 'little')
        cost = str(move['tpCost']).translate(str.maketrans('0123456789', '０１２３４５６７８９'))
        shot = 'ロングシュート' if move['flags'] & 1 else 'シュート'
        desc['text'] = f"風　ＴＰ{cost}\n１人{shot}"
        assert len(desc['text'].encode('cp932')) < descriptions['align']

        row = list(SHOP.unpack_from(stock, shop * SHOP.size))
        if item not in row:
            assert row[-2:] == [0, 0]
            row.pop()
            row.insert(row.index(last_shot) + 1, item)
            SHOP.pack_into(stock, shop * SHOP.size, *row)
        if item not in order:
            order.insert(order.index(predecessor) + 1, item)

    game.write('item.json', items)
    game.write('item.str.json', descriptions)
    stock_path.write_bytes(stock)
    order_path.write_bytes(struct.pack(f'<{len(order)}H', *order))


if __name__ == '__main__':
    install(GameData())
