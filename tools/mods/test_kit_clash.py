"""Check the shirt table and exercise match setup and player kit selection in the linked ROM."""
import csv
import itertools
import struct
import zlib

from elftools.elf.elffile import ELFFile
from unicorn import Uc, UC_ARCH_ARM, UC_HOOK_CODE, UC_MODE_ARM
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_SP

from great_valley import GameData, ROOT
from kit_colours import shirts
from test_great_valley_uniforms import nsbtx, texture
from test_southampton import sprites

BUILD = ROOT / 'build'
CLOSE = '_ZN24CMainPlayScreenBeginGame5closeEv'
VTABLE = '_ZTV24CMainPlayScreenBeginGame'
WEAR_TYPE = '_Z19GetTeamUnitWearTypeP12st_team_infoP4Unit'
LINK = '_Z16IsLocalLinkMatchv'
CLEANUP = ('_ZN19CMainPlayScreenBase15clearPlayBgVramEv', '_ZN7Archive5CloseEP9SFileDatai',
           '_ZN24CMainPlayScreenBeginGame16releaseResourcesEv')


def check_swatches():
    game = GameData()
    wear = game.doc('wearset.json')['entries']
    with (ROOT / 'src/playscreen/KitColours.csv').open(encoding='utf-8') as source:
        rows = list(csv.DictReader(source))
    table = shirts(rows, wear)
    palettes = sprites('ppb')
    for row in rows:
        for side in ('home', 'away'):
            if not row[side + '_wear']:
                continue
            index = int(row[side + '_wear'])
            for keeper, suffix in enumerate(('_rgb', '_keeper_rgb')):
                swatch = row[side + suffix]
                entry = wear[index + keeper]
                if keeper and entry['kind'] != wear[index]['kind'] + 1:
                    assert not swatch
                    continue
                rgb = bytes.fromhex(swatch[1:])
                if index in (137, 139, 145, 147, 197, 199, 293, 295):
                    palette = palettes[zlib.crc32(f"ppb{entry['param6']:04}.plt".encode())]
                    assert rgb == bytes(nsbtx.bgr555(struct.unpack_from('<H', palette, 20)[0])[:3])
                else:
                    kit = texture(entry['teamNo'] * 100 + entry['param9'])
                    _, _, pixels = nsbtx.decode(kit, 'uni00', 'uni00_pl')
                    assert any(pixel == rgb + b'\xff' for pixel, in struct.iter_unpack('4s', pixels)), (index, swatch)
    for team in game.load_teams():
        assert (team['wearNoNext'] or team['wearNo']) in table, team['name']
    return table


class Match:
    def __init__(self):
        cpu = self.cpu = Uc(UC_ARCH_ARM, UC_MODE_ARM)
        cpu.mem_map(0x02000000, 0x400000)
        with (BUILD / 'main.nef').open('rb') as file:
            elf = ELFFile(file)
            names = {CLOSE, VTABLE, WEAR_TYPE, LINK, *CLEANUP, 'gLogicThink', 'gWearSetFile'}
            self.symbols = {s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                            if s['st_value'] and s.name in names}
            for section in ('main', 'overlay1', 'overlay16', 'overlay76'):
                start = min(s['sh_addr'] for s in elf.iter_sections() if s.name == section)
                cpu.mem_write(start, (BUILD / (section + '.sbin')).read_bytes())
        self.teams = [self.symbols['gLogicThink'] + 0x24 + 0x4c*i for i in range(2)]
        cpu.mem_write(0x02210000, struct.pack('<I', self.symbols[VTABLE] + 8))
        cpu.mem_write(self.symbols['gWearSetFile'], struct.pack('<I', 0x02200000))
        cpu.mem_write(0x02200000, (BUILD / 'files/data_iz/logic/wearset.dat').read_bytes())

        def skip(cpu, address, size, data):
            if address == self.symbols[LINK]:
                cpu.reg_write(UC_ARM_REG_R0, self.link)
            cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

        for name in (*CLEANUP, LINK):
            address = self.symbols[name]
            cpu.hook_add(UC_HOOK_CODE, skip, begin=address, end=address)

    def call(self, name, first, second=0):
        stop = 0x023ffff0
        self.cpu.reg_write(UC_ARM_REG_R0, first)
        self.cpu.reg_write(UC_ARM_REG_R1, second)
        self.cpu.reg_write(UC_ARM_REG_LR, stop)
        self.cpu.reg_write(UC_ARM_REG_SP, 0x023ff000)
        self.cpu.emu_start(self.symbols[name], stop, count=2000)
        assert self.cpu.reg_read(UC_ARM_REG_PC) == stop
        return self.cpu.reg_read(UC_ARM_REG_R0)

    def assign(self, first, second, overrides=(0, 0), link=0, players=False):
        self.link = link
        for team, saved, override in zip(self.teams, (first, second), overrides):
            self.cpu.mem_write(team + 0x26, struct.pack('<HHHB', saved, override, 0, 0))
        self.call(CLOSE, 0x02210000)
        result = []
        for team, saved in zip(self.teams, (first, second)):
            current, override, flag = struct.unpack('<HH2xB', self.cpu.mem_read(team + 0x26, 7))
            assert current == saved and flag in (0, 1)
            offset = 0 if flag else 2
            if players:
                unit = 0x02220000
                self.cpu.mem_write(unit + 0x68, struct.pack('<I', unit + 0x100))
                for keeper in (0, 1):
                    self.cpu.mem_write(unit + 0x8e, bytes([keeper * 128]))
                    assert self.call(WEAR_TYPE, team, unit) == offset + keeper
            result.append((override or current) + offset)
        return tuple(result)


def check_match():
    table = check_swatches()
    game = Match()
    assert game.assign(1, 5, (565, 589), players=True) == (565, 591)
    assert game.assign(567, 593, players=True) == (567, 593)
    assert game.assign(589, 593) == (589, 595)
    assert game.assign(589, 593, link=1) == (591, 593)
    assert game.assign(3, 3, players=True) == (3, 1)
    assert game.assign(561, 616, players=True) == (561, 614)
    assert game.assign(1, 117) == (3, 117)
    assert game.assign(225, 225) == (225, 225)
    assert game.assign(0, 1) == (0, 1)
    assert game.assign(1, 65535) == (1, 65535)

    def score(pair):
        left, right = (table[i] for i in pair)
        return sum(weight * (a-b)**2 for weight, a, b in zip((1, 4, 4), left, right))

    for left, right in itertools.product(table, repeat=2):
        options = list(itertools.product((left, left + table[left][3]), (right, right + table[right][3])))
        expected = next((pair for pair in options if score(pair) >= 23**2), None) or max(options, key=score)
        actual = game.assign(left, right)
        assert actual == expected, (left, right, actual, expected)
    print(f'{len(table)} shirts, {len(table)**2} ARM matchups, link priority and keeper offsets OK')


if __name__ == '__main__':
    check_match()
