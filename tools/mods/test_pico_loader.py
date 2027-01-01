"""Run the DSPico v1.7.1 patchers on the packed game in an ARM946 emulator."""
import argparse
import struct
from pathlib import Path

from elftools.elf.elffile import ELFFile
from unicorn import Uc, UC_ARCH_ARM, UC_MODE_ARM, UC_HOOK_CODE
from unicorn.arm_const import (UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_SP,
                               UC_ARM_REG_LR, UC_ARM_REG_PC, UC_CPU_ARM_946)

from test_dsi_enhanced import DS, ENHANCED

RETURN = 0x01007000
STACK = 0x07803e00
MISSING_READER = 'CARDi_ReadCardWithHashInternalAsync not found'


class Loader:
    def __init__(self, path):
        self.cpu = cpu = Uc(UC_ARCH_ARM, UC_MODE_ARM)
        cpu.ctl_set_cpu_model(UC_CPU_ARM_946)
        self.log = []
        for base, size in [(0x01000000, 0x8000), (0x02000000, 0x1000000), (0x03000000, 0x1000000),
                           (0x04000000, 0x10000), (0x06800000, 0x20000), (0x07800000, 0x4000)]:
            cpu.mem_map(base, size)
        with path.open('rb') as file:
            elf = ELFFile(file)
            self.symbols = {s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()}
            for segment in elf.iter_segments():
                if segment['p_type'] == 'PT_LOAD' and segment['p_filesz']:
                    cpu.mem_write(segment['p_vaddr'], segment.data())
        for name in ('ILogger3Log', 'ErrorDisplay5Print', 'dc_flushAll', 'dc_drainWriteBuffer', 'ic_invalidateAll'):
            addr = self.symbol(name) & ~1
            cpu.hook_add(UC_HOOK_CODE, self.io, name, addr, addr)
        self.call('heap_initv')
        self.call('_GLOBAL__sub_I_gLogger')
        cpu.mem_write(self.symbols['gIsDsiMode'], b'\1\0')
        self.platform = self.call('CreateLoaderPlatform', 0x07800100)

    def symbol(self, name):
        matches = [addr for key, addr in self.symbols.items() if name in key and 'from_' not in key]
        assert len(matches) == 1, (name, matches)
        return matches[0]

    def io(self, cpu, address, size, name):
        def message(reg):
            return bytes(cpu.mem_read(cpu.reg_read(reg), 180)).split(b'\0')[0].decode().strip()

        if name == 'ErrorDisplay5Print':
            raise RuntimeError(message(UC_ARM_REG_R1))
        if name == 'ILogger3Log':
            self.log.append(message(UC_ARM_REG_R2))
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    def call(self, name, *args):
        for index, value in enumerate(args[:4]):
            self.cpu.reg_write(UC_ARM_REG_R0 + index, value)
        if len(args) > 4:
            self.cpu.mem_write(STACK, struct.pack(f'<{len(args) - 4}I', *args[4:]))
        self.cpu.reg_write(UC_ARM_REG_SP, STACK)
        self.cpu.reg_write(UC_ARM_REG_LR, RETURN)
        self.cpu.emu_start(self.symbol(name), RETURN, count=25000000)
        assert self.cpu.reg_read(UC_ARM_REG_PC) == RETURN, name
        return self.cpu.reg_read(UC_ARM_REG_R0)

    def run(self, image, dsi, change=None):
        with image.open('rb') as file:
            header = bytearray(file.read(4096))
            if change is not None:
                header[change] ^= 1
            for addr, length in [(0x02fffe00, 0x160), (0x02ffe000, 4096), (0x02ffc000, 4096)]:
                self.cpu.mem_write(addr, bytes(header[:length]))

            def load(offset):
                start, _, dest, length = struct.unpack_from('<4I', header, offset)
                file.seek(start)
                data = file.read(length)
                assert length == len(data)
                self.cpu.mem_write(dest, data)
                return dest, data

            load(0x20)
            if dsi:
                cache = load(0x1c0)
            self.call('Arm9Patcher12ApplyPatches', 0x07800200, self.platform, 0, 0, dsi, self.symbol('sLoaderInfo'))
            load(0x30)
            if dsi:
                directory = load(0x1d0)
            self.call('Arm7Patcher12ApplyPatches', 0x07800200, self.platform, 0, 0x07800300, dsi)
            if dsi:
                for addr, data in (cache, directory):
                    assert self.cpu.mem_read(addr, len(data)) == data
            assert 'Arm7 wram clear end pool value found at 0x%p' in self.log


def expect_missing_reader(elf, change=None):
    loader = Loader(elf)
    try:
        loader.run(ENHANCED, True, change)
    except RuntimeError as error:
        assert str(error) == 'Failed to apply arm9 patches.' and MISSING_READER in loader.log
    else:
        raise AssertionError('Expected the standard DSi reader check')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('elf', type=Path)
    parser.add_argument('--stock', type=Path)
    args = parser.parse_args()
    if args.stock:
        Loader(args.stock).run(DS, False)
        expect_missing_reader(args.stock)
        print('Reproduced stock DS success and enhanced ARM9 failure')
    Loader(args.elf).run(DS, False)
    Loader(args.elf).run(ENHANCED, False)
    Loader(args.elf).run(ENHANCED, True)
    for field in (0x0c, 0x210, 0x218, 0x21c):
        expect_missing_reader(args.elf, field)
    print('Both patchers passed in DS and DSi modes, cache intact, other headers kept standard checks')
