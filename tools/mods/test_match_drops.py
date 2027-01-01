"""Verify the packed Taisen kit rewards and execute their linked ARM inventory check."""
import struct

from elftools.elf.elffile import ELFFile
from unicorn import Uc, UC_ARCH_ARM, UC_MODE_ARM
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_SP

from great_valley import ROOT, ieutil
from shroud_academy import NODE, VALLEY_KIT

BUILD = ROOT / 'build'
LOGIC = BUILD / 'files/data_iz/logic'
CHECK = '_ZN11CLogicThink19canReceiveMatchDropEti'


def kit_drops(items):
    wear = list(struct.iter_unpack('<BBHBBH4B', (LOGIC / 'wearset.dat').read_bytes()))
    for kind, source in enumerate((563, 564, 561, 562), 1):
        assert wear[613+kind] == (*wear[source][:-2], kind, wear[source][-1])
    order = [item for item, in struct.iter_unpack('<H', (LOGIC / 'itemsortlist.dat').read_bytes())]
    games = (LOGIC / 'games.dat').read_bytes()
    bonuses = (LOGIC / 'clbonus.dat').read_bytes()
    kits = {i: struct.unpack_from('<H', record, 38)[0] for i, record in enumerate(items) if record[29] == 21}
    custom = {i: code for i, code in kits.items() if code >= 561}
    assert set(custom.values()) == {code for code in range(561, len(wear)) if wear[code][-2] == 1 and code != 609}
    assert custom[937] == 569 and custom[938] == 614
    assert all(order.count(i) == 1 for i in custom)
    found = set()
    for board in (10, 11):
        for node in NODE.iter_unpack((LOGIC / f'PracticeGame{board}F.dat').read_bytes()):
            if node[0] & 255 != 1:
                continue
            team, bonus = struct.unpack_from('<H10xH', games, node[8]*48)
            rewards = struct.unpack_from('<3H3B', bonuses, bonus*24+10)
            dropped = [item for item, rate in zip(rewards[:3], rewards[3:]) if item in kits and rate == 25]
            assert dropped and len(set(dropped)) == len(dropped), team
            found.update(dropped)
    assert set(custom) - found == {VALLEY_KIT}
    for offset in range(0, len(bonuses), 24):
        row = [i for i in struct.unpack_from('<3H', bonuses, offset+10) if i in kits]
        assert len(row) == len(set(row))
    return kits


def check_ownership(records, kits):
    cpu = Uc(UC_ARCH_ARM, UC_MODE_ARM)
    cpu.mem_map(0x02000000, 0x400000)
    with (BUILD / 'main.nef').open('rb') as file:
        elf = ELFFile(file)
        symbols = {s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                   if s['st_value'] and s.name in (CHECK, 'gLogicThink', 'gGameData')}
        for section in ('main', 'overlay16', 'overlay80'):
            start = min(s['sh_addr'] for s in elf.iter_sections() if s.name == section)
            cpu.mem_write(start, (BUILD / (section + '.sbin')).read_bytes())
    logic, inventory = symbols['gLogicThink'], symbols['gGameData'] + 0xc0
    data, index = 0x02210000, 0x02220000
    cpu.mem_write(data, records)
    cpu.mem_write(index, struct.pack('<1024H', *range(1024)))
    cpu.mem_write(logic + 0x7d8, struct.pack('<I', data))
    cpu.mem_write(logic + 0x7fc, struct.pack('<I', index))

    def accepts(item, owned, quantity=1):
        cpu.mem_write(inventory + item, bytes([owned]))
        stop = 0x023ffff0
        cpu.reg_write(UC_ARM_REG_LR, stop)
        cpu.reg_write(UC_ARM_REG_SP, 0x023ff000)
        for i, value in enumerate((logic, item, quantity)):
            cpu.reg_write(UC_ARM_REG_R0+i, value)
        cpu.emu_start(symbols[CHECK], stop, count=20000)
        assert cpu.reg_read(UC_ARM_REG_PC) == stop
        return cpu.reg_read(UC_ARM_REG_R0)

    for kit in kits:
        assert accepts(kit, 0) and not accepts(kit, 1) and not accepts(kit, 2), kit
        assert not accepts(kit, 0, 2)
    for item in (570, 619, 864, 865, 866, 877, 988, 989, 995):
        assert accepts(item, 1) and accepts(item, 98) and not accepts(item, 99), item


if __name__ == '__main__':
    raw = (LOGIC / 'item.dat').read_bytes()
    kits = kit_drops([ieutil.decrypt_dat(record, 44) for record, in struct.iter_unpack('44s', raw)])
    check_ownership(raw, kits)
    print(f'All non-starter custom kits drop, {len(kits)} kits checked for duplicate rewards, normal items stack')
