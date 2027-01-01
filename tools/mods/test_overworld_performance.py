"""Exercise field sprites and both approaches to the Future Street warning in melonDS."""

import re
import struct
import zlib
from itertools import pairwise

from overworld_profile import HEADER_FILES, NPC_SLOTS, ROM, SCREEN, StoryReplay, layout, replay


def check_indexes(core):
    spans = [(int(base, 16), int(size, 16), name) for base, size, name in re.findall(
        r'^  (\w{8}) \w{8} (\w{8}) (overlay0|overlay16)\s*$', core.link_map, re.M)]
    end = max(base + size for base, size, name in spans if name == 'overlay0')
    assert end <= min(base for base, _, name in spans if name == 'overlay16')
    for label, file in zip(('Face', 'Body', 'Palette'), HEADER_FILES):
        match = re.search(r'^  (\w{8}) (\w{8}) \.data\s+gField' + label + r'Index\s', core.link_map, re.M)
        address, size = (int(value, 16) for value in match.groups())
        assert core.bytes(address, size) == file.read_bytes(), file


def check_cadence(rows):
    releases = [row['refresh'] for row in rows if not row['gate']]
    assert all(b - a == 2 for a, b in pairwise(releases))
    end = rows[-1]
    assert end['frames'] == len(rows) // 2
    assert not (end['underflows'] or end['lists'] or end['stacks'])
    print(end['run'], end['frames'], 'updates,', end['queued'], 'sprite bytes queued')


def check_event(rows):
    active = [(r['function'], r['headers']) for r in rows if r['headers'] != '---']
    assert all(state == 'CBP' for _, state in active)
    assert {fn for fn, _ in active} == {4118, 4131}
    first = next(i for i, r in enumerate(rows) if r['function'] == 4118 and r['headers'] == 'CBP')
    second = next(i for i, r in enumerate(rows) if r['function'] == 4131 and r['headers'] == 'CBP')
    assert any(r['headers'] == '---' for r in rows[first + 1:second])


def bring_npc_onscreen(core, start, eager):
    core.load(start)
    actors, parts = layout(core)
    field = core.address('Vram::sFieldSprites')
    assert core.u8(field)
    if eager:
        core.mv[field - 0x02000000] = 0
    slot = NPC_SLOTS.start
    pending = core.address('Vram::sPendingPixels') + 2 * slot
    texture = core.u32(parts[0] + 20)
    core.run(60)
    hidden = core.bytes(texture, 1024)
    if not eager:
        assert core.bytes(pending, 2) == b'\1\1'
    x, y, z = struct.unpack('<iii', core.bytes(actors + 132, 12))
    position = actors + 212 * slot + 132
    struct.pack_into('<iii', core.mv, position - 0x02000000, x + 4096, y, z)
    visible = []
    for _ in range(38):
        core.frame()
        visible.append((core.bytes(texture, 1024), zlib.crc32(core.video()[SCREEN:])))
        if not eager:
            assert core.bytes(pending, 2) == bytes(2)
    return hidden, visible


def verify(core, start):
    core.load(start)
    check_indexes(core)
    walk, _ = replay(core, start, 'walk')
    eager, _ = replay(core, start, 'eager')
    check_cadence(walk)
    check_cadence(eager)
    assert walk[-1]['queued'] < eager[-1]['queued']
    for left, right in zip(walk[1:], eager[1:]):
        for key in ('x', 'z', 'delta', 'gate', 'lower'):
            assert left[key] == right[key], (left['refresh'], key)
    for name in ('idle', 'event', 'detour'):
        rows, _ = replay(core, start, name)
        check_cadence(rows)
        if name != 'idle':
            check_event(rows)
    stale, visible = bring_npc_onscreen(core, start, False)
    current, control = bring_npc_onscreen(core, start, True)
    assert stale != current
    assert visible == control
    print('Overworld checks passed')


if __name__ == '__main__':
    game = StoryReplay(ROM)
    game.prologue()
    game.run(120)
    verify(game, game.save())
