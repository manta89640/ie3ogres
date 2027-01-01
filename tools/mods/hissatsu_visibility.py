"""Draw gates for the verified custom hissatsu timelines."""

import re
from functools import wraps

# Keys are world effect slots or player role and submodel pairs.
HIDDEN_CLIPS = {
    109600: {
        1: ('05_ef',),
        2: ('04_ef',),
    },
    109620: {
        2: ('06_ef',),
        3: ('00_ef',),
    },
    109650: {
        1: ('00_ef', '05_ef'),
        2: ('00_ef', '05_ef'),
    },
    109740: {
        3: ('02_ef',),
        'L1, 0': ('01_at_s0', '02_at_s0', '03_at_s0', '04_at_s0', '05_at_s0', '07_at_s0'),
        'L2, 0': ('00_df_s0', '04_df_s0', '06_df_s0'),
    },
    109770: {
        'L1, 0': ('01_at_s0', '02_at_s0', '03_at_s0', '04_at_s0'),
    },
    109790: {
        1: ('02_ef',),
        2: ('02_ef',),
        4: ('00_ef', '01_ef', '02_ef'),
        'L1, 0': ('02_at_s0', '04_at_s0'),
        'L2, 0': ('02_at_s1', '04_at_s1'),
        'L3, 0': ('00_df_s0', '01_df_s0'),
    },
    109810: {
        1: ('00_ef', '01_ef', '02_ef'),
        2: ('04_ef', '05_ef'),
        3: ('05_ef',),
    },
    109820: {
        1: ('00_ef',),
        2: ('00_ef', '01_ef'),
        'L1, 0': ('03_at_s0', '04_at_s0', '05_at_s0', '06_at_s0'),
        'L2, 0': ('00_at_s1', '01_at_s1', '02_at_s1', '05_at_s1', '06_at_s1'),
    },
    109830: {
        2: ('00_ef',),
    },
    109840: {
        1: ('00_ef', '00_ef_1', '01_ef', '01_ef_1', '02_ef'),
        2: ('00_ef', '00_ef_1', '01_ef', '01_ef_1'),
        3: ('00_ef', '01_ef', '01_ef_1'),
        'L1, 0': ('02_at_s0',),
    },
    109850: {
        1: ('03_ef', '04_ef', '05_ef'),
        2: ('00_ef', '01_ef', '02_ef', '05_ef'),
        'L1, 0': ('03_at_s0', '04_at_s0'),
    },
    109860: {
        2: ('00_ef',),
    },
    109870: {
        1: ('04_ef',),
        2: ('00_ef', '05_ef'),
        3: ('00_ef', '01_ef'),
    },
    109880: {
        1: ('00_ef', '01_ef', '02_ef'),
        2: ('00_ef', '01_ef', '02_ef'),
        3: ('00_ef',),
    },
    109890: {
        1: ('04_ef',),
        2: ('04_ef',),
        3: ('00_ef', '01_ef', '02_ef'),
    },
    109920: {
        1: ('00_ef', '05_ef'),
        2: ('05_ef',),
        3: ('00_ef', '01_ef', '02_ef', '03_ef', '04_ef', '05_ef'),
        5: ('00_ef', '01_ef', '02_ef', '03_ef', '04_ef_1'),
    },
    109930: {
        1: ('00_ef', '01_ef', '02_ef', '03_ef'),
        2: ('00_ef', '01_ef', '02_ef'),
        3: ('00_ef', '01_ef', '02_ef'),
        'L1, 0': ('00_at_s0', '01_at_s0', '02_at_s0', '03_at_s0', '04_at_s0'),
    },
    109940: {
        1: ('04_ef', '05_ef'),
        2: ('00_ef', '01_ef', '02_ef', '04_ef', '05_ef'),
        3: ('00_ef', '01_ef', '02_ef', '03_ef'),
    },
    109950: {
        1: ('00_ef', '04_ef', '04_ef_1', '05_ef', '05_ef_1'),
        2: ('00_ef', '01_ef', '02_ef', '05_ef'),
    },
    109960: {
        1: ('00_ef',),
        3: ('00_ef', '01_ef', '02_ef', '03_ef'),
    },
    109970: {
        3: ('00_ef', '01_ef', '02_ef', '03_ef'),
    },
    109980: {
        1: ('00_ef', '03_ef'),
        2: ('00_ef',),
        3: ('00_ef',),
    },
}
PARKED = {f"0.0, -{distance}.0, 0.0" for distance in (300, 400, 500, 600, 700)}
EVENT = re.compile(r'( +)(set_player_pos|set_effect_pos|play_player_clip|play_effect_clip) '
                   r'(L\d+, \d+|[1-9]\d*), (.*) &')


def gate_timeline(source, clips):
    output = []
    playing, parked, inactive, hidden = set(), set(), set(), set()
    for line in source.splitlines(keepends=True):
        output.append(line)
        if line.lstrip().startswith('case '):
            playing.clear()
            parked.clear()
            inactive.clear()
            hidden.clear()
        if line.lstrip().startswith('else '):
            playing.clear()
        match = EVENT.fullmatch(line.rstrip())
        if not match:
            continue
        indent, action, target, value = match.groups()
        player = target.startswith('L')
        slot = target if player else int(target)
        if action.startswith('set_'):
            if value in PARKED:
                parked.add(slot)
            else:
                parked.discard(slot)
        else:
            playing.add(slot)
            clip = value.split('"')[1]
            if clip in clips.get(slot, ()):
                inactive.add(slot)
            else:
                inactive.discard(slot)
        if not player and slot not in playing:
            continue
        hide = slot in parked or slot in inactive
        if hide == (slot in hidden):
            continue
        if hide:
            hidden.add(slot)
        else:
            hidden.remove(slot)
        command = 'set_player_visible' if player else 'set_effect_mode'
        output.append(f'{indent}{command} {target}, {int(not hide)} &\n')
    return ''.join(output)


def apply_visibility(source):
    base = int(re.search(r'\bop_304a (\d+)', source)[1])
    return gate_timeline(source, HIDDEN_CLIPS.get(base, {}))


def gate_draws(generator):
    @wraps(generator)
    def generate(*args, **kwargs):
        return apply_visibility(generator(*args, **kwargs))
    return generate
