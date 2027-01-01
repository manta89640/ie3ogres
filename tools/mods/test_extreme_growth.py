"""Exercise the linked Extreme opponent setup with the packed growth curves."""
import struct

from elftools.elf.elffile import ELFFile

from shroud_academy import NODE
from test_training import BUILD, LOGIC, SAVE, UNIT, Training

TRAIN = '_Z17trainExtremeSquadti'
GRADE = '_ZN11CLogicThink21getCommandGrowthGradeEP12SCommandInfoh'
COMMANDS, GROWTH = 0x02250000, 0x02257000


def test_extreme_growth():
    game = Training()
    with (BUILD / 'main.nef').open('rb') as file:
        elf = ELFFile(file)
        game.starts['overlay76'] = min(s['sh_addr'] for s in elf.iter_sections() if s.name == 'overlay76')
        game.symbols.update({s.name: s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()
                             if s.name in (TRAIN, GRADE, 'gGameData') and s['st_value']})
    game.map_section('overlay76')
    curves = (LOGIC / 'lvup_command.dat').read_bytes()
    game.cpu.mem_write(COMMANDS, (LOGIC / 'command.dat').read_bytes())
    game.cpu.mem_write(GROWTH, curves)
    game.write(game.logic + 0x7d4, 'I', COMMANDS)
    game.write(game.logic + 0x838, 'II', len(curves) // 41, GROWTH)
    game.write(UNIT + 0x68, 'I', SAVE)

    def train(team, moves, counts=bytes(6), level=99, status=0x41, wireless=0, multiplayer=0):
        game.write(UNIT + 0x8e, 'H', status)
        game.write(game.symbols['gGameData'] + 0x1a, 'BB', wireless, multiplayer)
        game.write(SAVE + 56, '6H6B', *moves, *counts)
        before = game.cpu.mem_read(SAVE, 108)
        game.call(TRAIN, team, level)
        after = game.cpu.mem_read(SAVE, 108)
        assert after[:68] == before[:68] and after[74:] == before[74:]
        return bytes(after[68:74])

    board = list(NODE.iter_unpack((LOGIC / 'PracticeGame10F.dat').read_bytes()))
    games = (LOGIC / 'games.dat').read_bytes()
    slots = (22, 23, 27, 28, 31, 30, 29, 26)
    assert {node[1] for node in board if node[0] & 255 == 1} == set(slots)
    moves = (482, 475, 83, 121, 468, 233)
    for slot, expected, g_grade in zip(slots, (
        (1, 2, 0, 1, 1, 2), (1, 2, 0, 2, 1, 2), (2, 2, 0, 2, 2, 2), (2, 3, 0, 2, 2, 2),
        (2, 3, 0, 2, 2, 3), (2, 3, 0, 2, 2, 3), (2, 3, 0, 3, 2, 3), (3, 3, 0, 3, 3, 3),
    ), (2, 2, 3, 4, 4, 5, 5, 5), strict=True):
        team, level = struct.unpack_from('<HxB', games, board[slot][8]*48)
        assert level == 99
        counts = train(team, moves)
        grades = tuple(game.call(GRADE, game.logic, COMMANDS + move*36, uses)
                       for move, uses in zip(moves, counts, strict=True))
        assert grades == expected, (team, grades)
        assert train(team, moves, counts) == counts
        uses = train(team, (0, 0, 0, 0, 83, 487))
        assert uses == bytes([0]*5 + [(0, 0, 15, 35, 55, 80)[g_grade]])

    assert train(672, (482, 0, 83, 0, 0, 188)) == bytes([15, 0, 0, 0, 0, 27])
    assert train(672, (468, 435, 0, 83, 0, 0)) == bytes([27, 33, 0, 0, 0, 0])
    assert train(683, moves, bytes([0, 25, 0, 0, 0, 39])) == bytes([0, 25, 0, 0, 0, 39])
    for team in (18, 668, 669, 670, 671, 678, 685):
        assert train(team, moves) == bytes(6)
    for options in (dict(level=98), dict(status=0x21), dict(status=0x40), dict(wireless=1), dict(multiplayer=1)):
        assert train(684, moves, **options) == bytes(6)


if __name__ == '__main__':
    test_extreme_growth()
    print('Extreme move grades, extra slots, existing progress and match isolation passed')
