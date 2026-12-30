"""Verify purchasable move manuals and inventory order in the mod build."""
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
    for shop, item, command, price, icon, text in (
        (10, 862, 503, 2600, 0xa3d, "風　ＴＰ４０\n１人ロングシュート"),
        (13, 863, 500, 3600, 0xa3d, "林　ＴＰ４６\n１人シュート"),
        (13, 876, 509, 3800, 0xa3f, "山　ＴＰ３８\n２人オフェンス"),
        (25, 875, 507, 10000, 0xa3e, "林　ＴＰ５０\n１人キャッチ"),
    ):
        assert [i for i, row in enumerate(shops) if item in row] == [shop]
        row = shops[shop]
        assert row.count(item) == 1 and row.index(item) < row.index(0)
        assert order.count(item) == 1
        if command == 507:
            assert row.index(item) == row.index(838) + 1
            assert order.index(item) == order.index(838) + 1
        record = ieutil.decrypt_dat(items[item*44:(item+1)*44], 44)
        assert struct.unpack_from('<BHHH', record, 29) == (15, command, price, icon)
        assert struct.unpack_from('<IHH', prices, item * 8) == (15, command, price)
        move = commands[command]
        assert record[:29].rstrip(b'\0').decode('cp932') == move['name']
        offset = int.from_bytes(record[42:], 'little') * 32
        description = descriptions[offset:offset+32].rstrip(b'\0').decode('cp932')
        assert description == text


if __name__ == '__main__':
    test_shop_manuals()
