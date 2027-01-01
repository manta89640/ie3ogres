"""Cross-check the scripted draw transitions against the actual animations."""

import re
from functools import cache

from hissatsu_kit import DATA
from hissatsu_visibility import apply_visibility, gate_timeline

import ctb
from effects import nsbma
from nitro import motion, nsbca, nsbmd

GATE = re.compile(r'^ +(?:set_player_visible L\d+, \d+|set_effect_mode [1-9]\d*), [01] &\n', re.M)


def clips(folder):
    table = next(folder.glob('*.ctb'), None)
    if table:
        for record in ctb.parse(table.read_bytes())['records']:
            if record['id'] == ctb.ID_CLIP:
                clip, start, end = record['args'][:3]
                yield clip, start // 4096, (end + 4095) // 4096


@cache
def parked_clips(base):
    common = None
    for size in range(3):
        folder = DATA / f'model/char/pcm/pcm{base}{size:02}.pac'
        path = folder / '02.nsbca'
        if not path.exists():
            return set()
        anim = nsbca.parse(path.read_bytes())['anims'][0]
        if not anim['nodes'] or 't' not in anim['nodes'][0]:
            return set()
        height = anim['nodes'][0]['t'][1]
        if 'const' in height:
            values = [height['const']] * anim['frames']
        else:
            values = motion.sample_track(height['values'], anim['frames'], height['step'],
                                         height['lastInterp'], motion.lerp)
        parked = {name for name, start, end in clips(folder)
                  if 0 <= start <= end < len(values) and values[start] < -60 * 4096
                  and all(y == values[start] for y in values[start:end + 1])}
        common = parked if common is None else common & parked
    return common


@cache
def transparent_clips(base, resource):
    folder = DATA / f'effect3d/eff/eff{base}{resource:02}.pac'
    path = folder / '04.nsbma'
    if not path.exists():
        return set()
    anim = nsbma.decode(path.read_bytes())['anims'][0]
    materials = anim['materials']
    if not materials:
        return set()
    model = nsbmd.parse((folder / '01.nsbmd').read_bytes())['models'][0]
    if {m['name'] for m in materials} != {m['name'] for m in model['materials']}:
        return set()

    def transparent(alpha, start, end):
        if 'const' in alpha:
            return alpha['const'] == 0
        data = alpha['data']
        if alpha['info'] >> 14 or start >= len(data) or end > len(data):
            return False
        if end == len(data) and data[0] != 0:
            return False
        return not any(data[start:end + 1])

    return {name for name, start, end in clips(folder)
            if 0 <= start <= end and all(transparent(m['alpha'], start, end) for m in materials)}


def hidden_clips(source):
    base = int(re.search(r'\bop_304a (\d+)', source)[1])
    slots = {role: parked_clips(base) for role in re.findall(r'play_player_clip (L\d+, \d+),', source)}
    for slot, resource, override in re.findall(r'load_effect ([1-9]\d*), (\d+)(?:, (\d+))?', source):
        slots[int(slot)] = transparent_clips(int(override or base), int(resource))
    if base == 102250:
        slots.pop('L1, 0')  # The low root is visible during 01_at_s0.
    return slots


def test_draw_gates():
    count = 0
    for path in sorted((DATA / 'script/act').glob('act0010*.act')):
        code = int(path.stem[3:])
        if code in (109690, 109780):
            continue  # Hand-authored gates covered by test_hissatsu_render.
        actual = path.read_text()
        original = GATE.sub('', actual)
        if actual == original:
            continue
        assert gate_timeline(original, hidden_clips(original)) == actual, code
        if code >= 109560:
            assert apply_visibility(original) == actual, code
        count += 1
    assert count == 270, count
    print(f'Validated draw transitions in {count} ACT scripts')


if __name__ == '__main__':
    test_draw_gates()
