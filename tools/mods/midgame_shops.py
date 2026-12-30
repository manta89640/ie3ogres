"""Stock move manuals in the shop and inventory tables."""
import struct

from great_valley import MANUAL_ICONS, GameData, ieutil, table

SHOP = struct.Struct('<32H')
# Shop, item, command, price, shop predecessor, inventory sort predecessor.
MANUALS = (
    (10, 862, 503, 2600, 700, 248),
    (13, 863, 500, 3600, 180, 736),
)


def install(game, manuals=MANUALS):
    commands = game.load_commands()
    items = game.doc('item.json')
    schema = table.parse_schema(items['schema'])
    descriptions = game.doc('item.str.json')
    prices = game.doc('command_price.json')
    stock_path = game.logic / 'shop.dat'
    order_path = game.logic / 'itemsortlist.dat'
    stock = bytearray(stock_path.read_bytes())
    order = [i for i, in struct.iter_unpack('<H', order_path.read_bytes())]

    for shop, item, command, price, shop_predecessor, predecessor in manuals:
        move = commands[command]
        assert move['category'] in (5, 7, 8) and move['element'] in (1, 2, 3, 4)
        raw = bytearray()
        table.encode_record(schema, items['entries'][item], raw)
        record = bytearray(ieutil.decrypt_dat(raw, 44))
        assert struct.unpack_from('<BH', record, 29) in ((0, 0), (15, command))
        struct.pack_into('<29sBHHH6x', record, 0, move['name'].encode('cp932'), 15, command, price,
                         MANUAL_ICONS[move['category']])
        items['entries'][item] = table.decode_record(schema, ieutil.encrypt_dat(bytes(record), 44), 0)
        prices['entries'][item] = dict(itemType=15, buyPrice=command, sellPrice=price)
        desc = descriptions['entries'][item]
        assert desc['slot'] == int.from_bytes(record[42:], 'little')
        cost = str(move['tpCost']).translate(str.maketrans('0123456789', '０１２３４５６７８９'))
        if move['category'] == 5:
            action = 'オフェンス'
        elif move['category'] == 8:
            action = {0: 'キャッチ', 1: 'パンチング', 2: 'パンチング２'}[move['catchType']]
        else:
            action = 'ロングシュート' if move['flags'] & 1 else 'シュート'
        element = "　風林火山"[move['element']]
        players = '１２３'[move['partnerCount']]
        desc['text'] = f"{element}　ＴＰ{cost}\n{players}人{action}"
        assert len(desc['text'].encode('cp932')) < descriptions['align']

        row = list(SHOP.unpack_from(stock, shop * SHOP.size))
        if item not in row:
            assert row[-2:] == [0, 0]
            row.pop()
            row.insert(row.index(shop_predecessor) + 1, item)
            SHOP.pack_into(stock, shop * SHOP.size, *row)
        if item not in order:
            order.insert(order.index(predecessor) + 1, item)

    game.write('item.json', items)
    game.write('item.str.json', descriptions)
    game.write('command_price.json', prices)
    stock_path.write_bytes(stock)
    order_path.write_bytes(struct.pack(f'<{len(order)}H', *order))


if __name__ == '__main__':
    install(GameData())
