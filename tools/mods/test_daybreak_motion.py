"""Check Daybreak's display lists during Grand Fire in headless melonDS."""
from collections import Counter
import re
import struct

from daybreak import DAYBREAK
from stadium import model, nsbmd
from test_hissatsu_debug import Core, L, R, ROOT, SEL, START, find_debug_config, read_status
from test_st_marys import packed


def play(core):
    def touch(x, y):
        for _ in range(4):
            core.frame(0, (x, y))
        core.run(12)

    core.run(180)
    touch(124, 106)
    core.run(811)
    core.run(3, START)
    core.run(130)
    touch(100, 100)
    core.run(90)
    config = find_debug_config(core)
    core.run(5, L | R | SEL)
    core.run(70)
    struct.pack_into('<i', core.mv, config+8, 259)
    struct.pack_into('<HH', core.mv, config+44, DAYBREAK.field, 1)
    for _ in range(240):
        core.run(1)
        if read_status(core, config)[1] == 2:
            core.run(70)
            return config
    raise AssertionError('Grand Fire did not start')


def test_motion():
    core = Core(str(ROOT / 'build/ie3ogre.jp.nds'), loglevel=4)
    config = play(core)
    stage = packed('mv_nsbmd', 358014)
    shapes = {row['name']: row['dl'] for row in model.decode(stage)['models'][0]['shapes']}
    pitch = bytes(core.mv).find(shapes['pitch'])
    assert pitch >= 0
    base = pitch - stage.index(shapes['pitch'])
    spans = {}
    for name, data in shapes.items():
        start = base + stage.index(data)
        spans[name] = slice(start, start+len(data))

    symbols = (ROOT / 'build/main.nef.xMAP').read_text(errors='ignore')
    stats = re.search(r'^\s*([0-9A-Fa-f]{8})\s+\w+\s+\.bss\s+gRenderStats\b', symbols, re.M)
    assert stats
    clock = int(stats[1], 16)
    ticks = []
    layers = ('rain', 'reflection', 'birth', 'dawn')
    samples = {name: [] for name in layers}
    for _ in range(380):
        if read_status(core, config)[1] != 2:
            break
        ticks.append(core.u32(clock))
        for name in layers:
            samples[name].append(bytes(core.mv[spans[name]]))
        core.run(1)
    for name in shapes.keys() - samples.keys():
        assert core.mv[spans[name]] == shapes[name], name

    def vertices(data):
        return [v for tri in nsbmd.run_display_list(data, 1, None) for v in tri]

    for name, frames in samples.items():
        original = vertices(shapes[name])
        unique = Counter(frames)
        if name in ('rain', 'reflection'):
            assert len(unique) > 50, name
        else:
            assert len(unique) > 1 and unique[shapes[name]] > len(frames)*.9, name
        for data in unique:
            current = vertices(data)
            assert [v[0] for v in current] == [v[0] for v in original]
            if name in ('birth', 'dawn'):
                assert [v[1] for v in current] == [v[1] for v in original]
                assert all(.65 <= c <= 1 for v in current for c in v[2])
            else:
                assert [v[2] for v in current] == [v[2] for v in original]
        print(name, len(unique), 'states')

    rain = [vertices(data)[0][1][1] for data in samples['rain']]
    # A refresh can land just before or after finishFrame increments the render clock.
    for previous, phase, tick in zip(rain, rain[1:], ticks[1:]):
        if phase != previous:
            assert (160-phase) % 32 in {t*23/16 % 32 for t in (tick-1, tick)}, (tick, phase)
    reflected = [v[1] for v in vertices(samples['reflection'][0])]
    assert len(set(reflected[::6])) >= 5

    def dimmed(name):
        return {i for i, frame in enumerate(samples[name]) if frame != shapes[name]}

    assert dimmed('birth') != dimmed('dawn')


if __name__ == '__main__':
    test_motion()
