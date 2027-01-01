"""Replay Future Street in headless melonDS and record update and display cadence."""

import argparse
import csv
import math
import struct
import zlib
from collections import Counter
from itertools import pairwise

from ingame_capture import SCREEN
from test_story_chapters import ROM, StoryReplay

LEFT = 1 << 5
DOWN = 1 << 7
REFRESHES = 480
NPC_SLOTS = range(5, 12)
STATS = ('frames', 'underflows', 'lists', 'stacks', 'hits', 'tests', 'queued', 'deferred')
SHORT_READS = {'short_fac': (0,), 'short_fab': (1,), 'short_both': (0, 1)}
HEADER_NAMES = ('fac', 'fab', 'ppu')
HEADER_FILES = [ROM.parent / 'files/data_iz/face2d' / (name + '.pkh') for name in HEADER_NAMES]


def shorten_first_load(core, slots):
    paths = [f'/data_iz/face2d/{name}.pkh\0'.encode() for name in HEADER_NAMES]
    signature = b''.join(paths) + b'/data_iz/face2d/\0'
    ram = bytes(core.mv)
    if ram.count(signature) != 1:
        raise RuntimeError('Cannot identify the scene portrait paths')
    offset = ram.index(signature)
    for slot in slots:
        pos = offset + slot * len(paths[0])
        core.mv[pos:pos + len(paths[slot])] = paths[2]


def layout(core):
    chars = core.u32(core.address('g2DGChar'))
    records = core.u32(chars + 0x94)
    pool = core.address('Vram::sTexPool')
    actors = core.u32(core.address('g2DAdventureLogic')) + 0x40
    sprites = core.u32(core.address('g3DSpriteCtrl'))
    assert core.u32(chars + 0x98) == 24 and core.u32(chars + 0xa4)
    assert struct.unpack('<3I', core.bytes(pool + 16, 12)) == (24576, 48, 512)
    buffer = core.u32(pool + 12)
    parts = []
    for slot in range(24):
        record = records + 24 * slot
        unit = core.u16(record + 6)
        assert bool(unit) == (slot == 0 or slot in NPC_SLOTS)
        if not unit:
            continue
        actor = actors + 212 * slot
        key = ((unit & 4095) << 8) | core.u8(record + 8)
        assert core.u32(actor + 92) == key and core.u16(actor + 164) & 2
        group = core.u32(sprites + 32) + 36 * (core.u16(record + 4) - 1)
        assert core.u8(group + 6) == 2
        for layer in range(2):
            part = core.u32(group) + 72 * layer
            assert core.u32(part + 20) == buffer + 1024 * slot + 512 * layer
            if slot in NPC_SLOTS:
                parts.append(part)
    return actors, parts


def replay(core, start, name, timed=False, recorded=None):
    core.load(start)
    actors, parts = layout(core)
    loader = core.address('gPlayLoader')
    headers = [path.read_bytes() for path in HEADER_FILES]
    stats = core.address('gRenderStats')
    delta = core.address('gDeltaTime')
    wait = core.address('gWaitVBlank')
    cache = core.address('sMapVisibility')
    mode = core.address('gRpgWorld') + 0x59c
    probe = core.address('gVisualProbe') if timed else None
    if probe:
        assert core.u32(probe) == 0
    assert core.u32(mode) == 0

    def write(address, data):
        offset = address - 0x02000000
        core.mv[offset:offset + len(data)] = data

    if name == 'skip_npc_copies':
        for part in parts:
            write(part + 20, bytes(4))
    if name == 'fixed_scale':
        write(mode, struct.pack('<I', 1))
    if name == 'eager':
        field = core.address('Vram::sFieldSprites')
        assert core.u8(field)
        write(field, b'\0')

    def header_state():
        result = ''
        for slot in range(3):
            pointer = core.u32(loader + 0x1f78 + slot * 4)
            if not pointer:
                result += '-'
                continue
            result += next((code for code, data in zip('CBP', headers)
                            if core.bytes(pointer, len(data)) == data), '?')
        return result

    def counters():
        return struct.unpack('<8I', core.bytes(stats, 32))

    initial = counters()
    rows, bounds = [], []
    inputs = [0 if name == 'idle' else DOWN] * REFRESHES
    if name == 'event':
        inputs += [DOWN] * 80
    elif name == 'detour':
        inputs = [DOWN] * 420 + [LEFT] * 160 + [DOWN] * 420
    elif name in SHORT_READS:
        inputs = [DOWN] * 517
    for i, key in enumerate(inputs):
        if i == 500 and name in SHORT_READS:
            shorten_first_load(core, SHORT_READS[name])
        if recorded is not None:
            write(cache, recorded[i])
        core.frame(key)
        bounds.append(core.bytes(cache, 600))
        row = dict(run=name, refresh=i + 1, gate=core.u32(core.elapsed), waiting=core.u32(wait),
                   delta=core.u32(delta), lower=zlib.crc32(core.video()[SCREEN:]),
                   x=core.s32(actors + 132), z=core.s32(actors + 140))
        entry = loader + 0x61a8 + 8 * core.u8(loader + 0x61e8)
        row.update(function=core.u16(entry + 6), slot=core.u8(entry + 5),
                   state=core.u32(loader + 0x6224), headers=header_state())
        row.update(zip(STATS, (a - b for a, b in zip(counters(), initial))))
        row['visible'] = sum(1 << j for j in range(3) if bounds[-1][200*j+196:200*j+198] == b'\1\1')
        row['ticks'] = core.u32(probe + 8) if probe and core.u32(probe + 12) == core.u32(stats) else 0
        rows.append(row)
    if name in SHORT_READS:
        core.load(start)
        assert any(r['function'] == 4118 for r in rows) and rows[-1]['state'] == 4
    return rows, bounds


def summarize(rows, baseline):
    changes = [b['refresh'] for a, b in pairwise(rows[1:]) if a['lower'] != b['lower']]
    holds = Counter(b - a for a, b in pairwise(changes))
    gates = Counter(r['gate'] for r in rows)
    delta = Counter(r['delta'] for r in rows if not r['gate'])
    end = rows[-1]
    print(end['run'], {key: end[key] for key in STATS}, 'gates', dict(gates),
          'delta', dict(delta), 'image intervals', dict(holds))
    ticks = sorted(b['ticks'] for a, b in pairwise(rows) if b['frames'] > a['frames'] and b['ticks'])
    if ticks:
        print('Mean, p95, max (ms)', [round(t / 523.65625, 3) for t in
                                     (sum(ticks) / len(ticks), ticks[math.ceil(.95 * len(ticks)) - 1], ticks[-1])])
    if baseline:
        print('Differences from walk', {k: sum(a[k] != b[k] for a, b in zip(rows[1:], baseline[1:]))
                                        for k in ('lower', 'x', 'z', 'gate', 'delta')})


def profile(core, start, timed=False, experiments=False):
    rows, recorded = replay(core, start, 'walk', timed)
    summarize(rows, None)
    output = list(rows)
    comparisons = ['skip_npc_copies', 'fixed_scale', 'preseed_cache']
    runs = ['idle', 'event', 'detour']
    if experiments:
        optimized = 'gFieldFaceIndex' in core.link_map
        if optimized:
            comparisons.append('eager')
        runs.extend(comparisons)
        if not optimized:
            runs.extend(SHORT_READS)
    for name in runs:
        sample, _ = replay(core, start, name, timed, recorded if name == 'preseed_cache' else None)
        summarize(sample, rows if name in comparisons else None)
        output.extend(sample)
    return output


def save_csv(path, rows):
    with open(path, 'w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output')
    parser.add_argument('--timed', action='store_true', help='Use the optional reset-to-flush timer build')
    parser.add_argument('--experiments', action='store_true', help='Test isolated RAM changes in emulator replays')
    args = parser.parse_args()
    core = StoryReplay(ROM)
    core.prologue()
    core.run(120)
    save_csv(args.output, profile(core, core.save(), args.timed, args.experiments))


if __name__ == '__main__':
    main()
