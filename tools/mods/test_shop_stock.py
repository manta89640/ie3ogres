"""Exercise the built shop menu, transactions and per-save manual limits."""
import struct
import zlib

from elftools.elf.elffile import ELFFile
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_SP

import iesave
from great_valley import ieutil
from test_training import BUILD, ITEM_INDEX, LOGIC, SCREEN, UTILITY, Training

LIMITED = {867: 448, 868: 449, 870: 465, 871: 476, 872: 504, 875: 507, 869: 450}
REPEATABLE = (862, 863, 874, 876)
FLAGS = 878
PURCHASE = '_ZN9ShopStock8purchaseEti'
REMAINING = '_ZN9ShopStock9remainingEt'
LABEL = '_ZN9ShopStock7rowNameEti'
SET_COUNT = '_Z17SetInventoryCountP12st_save_itemih'
SELL = 'SellShopItem'
ROW = SCREEN + 0x1000
DRAW = '_ZN12CFontManager15drawTextTex4bppEPcPviiiiiPNS_11GlyphBoundsEiiNS_9AlignmentE'
GRAPHICS = {DRAW, 'DC_FlushRange', '_ZN10C3DSprFile14allocTexBufferEiPPvPm',
            '_ZN12C3DPlaneCtrl12getTexHeightEi', '_ZN12CFontManager10setSpacingEii',
            '_ZN12CFontManager12resetSpacingEv', '_ZN10C3DSprFile9uploadTexEiPvmhii'}


def check_stock():
    game = Training()
    with (BUILD / 'main.nef').open('rb') as file:
        elf = ELFFile(file)
        game.starts['overlay62'] = min(s['sh_addr'] for s in elf.iter_sections() if s.name == 'overlay62')
        names = {PURCHASE, REMAINING, LABEL, SET_COUNT, SELL, 'AdjustShopQuantity', 'gGameData',
                 'DrawShopRowNames', *GRAPHICS}
        game.symbols.update({s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                             if s['st_value'] and s.name in names})
    game.map_section('overlay62')
    game.write(ITEM_INDEX, '1024H', *range(1024))
    game.write(UTILITY + 0x34, 'H', 50)
    data = game.symbols['gGameData']
    inventory, wallet = data + 0xc0, data + 0x4d4
    schema = iesave.schema()
    offsets = {k: v for k, v, _, _ in schema.layout('st_save_game_data')[1]}
    checks = inventory + offsets['dataCheck.crc[0]']
    read = game.cpu.mem_read

    def call(symbol, *args):
        cpu = game.cpu
        stop = 0x023ffff0
        cpu.reg_write(UC_ARM_REG_SP, 0x023ff000)
        cpu.reg_write(UC_ARM_REG_LR, stop)
        for i, arg in enumerate(args):
            cpu.reg_write(UC_ARM_REG_R0 + i, arg)
        cpu.emu_start(game.symbols[symbol], stop, count=500000)
        assert cpu.reg_read(UC_ARM_REG_PC) == stop, symbol
        return cpu.reg_read(UC_ARM_REG_R0)

    def text(pointer):
        return read(pointer, 64).split(b'\0')[0].decode('cp932')

    def budget(money):
        game.write(wallet, 'I', money)
        game.write(checks + 4, 'I', zlib.crc32(read(wallet, 4)))
        game.write(checks + 12, 'I', zlib.crc32(read(inventory, 1024)))

    def verify(money):
        assert read(wallet, 4) == struct.pack('<I', money)
        for index, field in [(1, read(wallet, 4)), (3, read(inventory, 1024))]:
            assert read(checks + 4 * index, 4) == struct.pack('<I', zlib.crc32(field))
        assert read(checks + 17, 1) == b'\0'

    items = [ieutil.decrypt_dat(raw, 44) for raw, in struct.iter_unpack('44s', (LOGIC/'item.dat').read_bytes())]
    stock = set(i for i, in struct.iter_unpack('<H', (LOGIC/'shop.dat').read_bytes()))
    order = set(i for i, in struct.iter_unpack('<H', (LOGIC/'itemsortlist.dat').read_bytes()))
    assert FLAGS not in stock | order and not any(items[FLAGS][:42])
    assert set(LIMITED) <= stock & order
    game.write(SCREEN + 0xf4, 'II', 0, 1)
    game.write(SCREEN + 0xf4 + 0x1c, 'I', 1)
    game.write(SCREEN + 0x4fc, 'I', ROW)
    for n, (item, move) in enumerate(LIMITED.items()):
        name = items[item][:29].split(b'\0')[0].decode('cp932')
        assert struct.unpack_from('<BHH', items[item], 29) == (15, move, 10000)
        game.write(ROW, '4H4B', item, 0, 0, 10000, 1, 0, 1, 0)
        budget(9999)
        assert not call('AdjustShopQuantity', SCREEN, 1)
        assert not call(PURCHASE, item, 1)
        verify(9999)
        budget(30000)
        assert call(REMAINING, item) == 1 and text(call(LABEL, item, 0)) == name
        for button in (16, 32, 1):
            assert call('AdjustShopQuantity', SCREEN, button) and read(ROW + 8, 1) == b'\x01'
        for count in (0, 2, 99):
            assert not call(PURCHASE, item, count)
        verify(30000)
        assert call(PURCHASE, item, 1)
        assert read(inventory + FLAGS, 1)[0] == (1 << (n + 1)) - 1
        assert read(inventory + item, 1) == b'\x01'
        assert not call(PURCHASE, item, 1)
        assert text(call(LABEL, item, 0)) == '×' + name
        assert text(call(LABEL, item, 1)) == name
        assert not call('AdjustShopQuantity', SCREEN, 1)
        message, = struct.unpack('<I', read(SCREEN + 0x504, 4))
        assert text(message) == '[売/う]り[切/き]れです。'
        verify(20000)
        if n % 2:
            assert call(SELL, UTILITY, item, 1) == 0
            verify(25000)
        else:
            call(SET_COUNT, inventory, item, 0)
            verify(20000)
        assert not read(inventory + item, 1)[0] and not call(REMAINING, item)
        assert not call(PURCHASE, item, 1)

    key = f'data.saveGameData.itemData.itemSlot[{FLAGS}]'
    saved = iesave.parse(iesave.build({key: read(inventory + FLAGS, 1)[0]}))
    assert saved['_problems'] == {0: [], 1: []} and saved[key] == 127
    game.write(inventory + FLAGS, 'B', 0)
    assert all(call(REMAINING, item) == 1 for item in LIMITED)
    budget(10000)
    assert call(PURCHASE, 869, 1)
    assert read(inventory + FLAGS, 1)[0] == 64
    assert all(call(REMAINING, item) == 1 for item in LIMITED if item != 869)
    assert call(SELL, UTILITY, 869, 1) == 0
    budget(10000)
    assert not call(PURCHASE, 869, 1)
    verify(10000)
    game.write(inventory + FLAGS, 'B', 63)
    assert [item for item in LIMITED if call(REMAINING, item)] == [869]
    game.write(inventory + FLAGS, 'B', saved[key])
    budget(999999)
    assert all(not call(PURCHASE, item, 1) for item in LIMITED)
    visible = [*list(LIMITED)[1:], 874]
    for i, item in enumerate(visible):
        game.write(ROW + 12 * i, 'H', item)
    game.write(SCREEN + 0xf4, 'III', 0, len(visible), len(visible))
    drawn = []

    def capture(cpu, address, size, context):
        if address == game.symbols[DRAW]:
            drawn.append(text(cpu.reg_read(UC_ARM_REG_R1)))
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    for name in GRAPHICS:
        address = game.symbols[name]
        game.cpu.hook_add(UC_HOOK_CODE, capture, begin=address, end=address)
    for selling in (0, 1):
        game.write(SCREEN + 0x1c, 'B', selling)
        drawn.clear()
        call('DrawShopRowNames', SCREEN, SCREEN + 0xf4)
        assert drawn == [('×' if i in LIMITED and not selling else '') +
                         items[i][:29].split(b'\0')[0].decode('cp932') for i in visible]
    for item in stock - {0, FLAGS} - set(LIMITED):
        assert call(REMAINING, item) == 99, item
    for item in REPEATABLE:
        assert call(PURCHASE, item, 2) and call(PURCHASE, item, 1)
        assert call(REMAINING, item) == 96
        call(SET_COUNT, inventory, item, 99)
        assert not call(PURCHASE, item, 1)
    assert read(inventory + FLAGS, 1)[0] == 127
    verify(999999 - 3 * sum(struct.unpack_from('<H', items[i], 32)[0] for i in REPEATABLE))
    print('Seven limited manuals, shop controls, sale, inventory removal, save reload and regular stock passed')


if __name__ == '__main__':
    check_stock()
