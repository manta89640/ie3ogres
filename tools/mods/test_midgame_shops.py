"""Verify purchasable shot manuals and inventory order in the mod build."""
import struct

from great_valley import ROOT, GameData, ieutil


def test_shop_manuals():
    logic = ROOT / 'build/files/data_iz/logic'
    shops = list(struct.iter_unpack('<32H', (logic / 'shop.dat').read_bytes()))
    order = [i for i, in struct.iter_unpack('<H', (logic / 'itemsortlist.dat').read_bytes())]
    items = (logic / 'item.dat').read_bytes()
    prices = (logic / 'command_price.dat').read_bytes()
    descriptions = (logic / 'item.STR').read_bytes()
    commands = GameData().load_commands()
    for shop, item, command, price in ((10, 862, 503, 2600), (13, 863, 500, 3600)):
        assert [i for i, row in enumerate(shops) if item in row] == [shop]
        row = shops[shop]
        assert row.count(item) == 1 and row.index(item) < row.index(0)
        assert order.count(item) == 1
        record = ieutil.decrypt_dat(items[item*44:(item+1)*44], 44)
        assert struct.unpack_from('<BHHH', record, 29) == (15, command, price, 0xa3d)
        assert struct.unpack_from('<IHH', prices, item * 8) == (15, command, price)
        move = commands[command]
        assert record[:29].rstrip(b'\0').decode('cp932') == move['name']
        offset = int.from_bytes(record[42:], 'little') * 32
        description = descriptions[offset:offset+32].rstrip(b'\0').decode('cp932')
        assert description == ("風　ＴＰ４０\n１人ロングシュート" if command == 503 else "林　ＴＰ４６\n１人シュート")


if __name__ == '__main__':
    test_shop_manuals()
