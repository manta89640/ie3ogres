"""Install the Great Valley Chapters 1-10 story spine and build-up across eve/evet and mch/mcht."""
from functools import partial

from gv_buildup_ch1_3 import ch1_3_buildup_eve_specs
from gv_buildup_ch4_5 import ch4_5_buildup_eve_specs
from gv_buildup_ch6_7 import ch6_7_buildup_eve_specs
from gv_buildup_ch8_10 import ch8_10_buildup_eve_specs
from gv_ch1_4 import ch1_4_eve_specs, ch1_4_mch_specs
from gv_ch5_7 import ch5_7_eve_specs, ch5_7_mch_specs
from gv_ch8_9 import ch8_9_eve_specs, ch8_9_mch_specs
from gv_ch10 import ch10_eve_specs, ch10_mch_specs
from great_valley_story import EVENTS, call, functions, victory_rewards
from gv_match_events import restore_match
import gv_fields
import gv_tryouts
from gv_cast import SCENE_CAST, join_scrimmage_runs
from gv_script import (
    BIANCA, DREAM, KARYU, LEO, NARITA, ROBOTEX, SANZOU, SHITOU, SUMA, TAJIN, YOSHIMINE, apply_updates,
)

# One role per entrance. None keeps an extra hidden when the speaker is already on stage.
STAGE_ROLES = {
    32010950: {12: (14,)},
    32011100: {2352: (TAJIN,)},
    32011600: {2404: (NARITA,)},
    32011800: {12: (DREAM, 15, None)},
    32020400: {12: (KARYU,)},
    32020700: {5: (None, None, TAJIN, TAJIN)},
    32021100: {5: (None, KARYU)},
    32021900: {12: (KARYU,)},
    32030800: {3004: (KARYU, KARYU)},
    32030900: {2472: (TAJIN,)},
    32031200: {12: (NARITA,)},
    32040900: {12: (None, SHITOU)},
    32041600: {11: (YOSHIMINE,), 31: (SUMA,)},
    32050300: {12: (SANZOU,)},
    32050900: {12: (SANZOU,)},
    32051700: {2381: (BIANCA, BIANCA)},
    32051900: {12: (SANZOU,)},
    32052100: {12: (SANZOU,)},
    32052250: {12: (SANZOU, SANZOU)},
    32061500: {12: (SANZOU, None)},
    32070950: {12: (ROBOTEX, ROBOTEX)},
    32080280: {12: (ROBOTEX,)},
    32081150: {11: (TAJIN,)},
    32090550: {12: (ROBOTEX, ROBOTEX)},
}


def retry_deciding_half(tree):
    # A retry must resume the deciding half at its own result checkpoint.
    launch, = (fn for _, fn, b in functions(tree) if any(n.get('op') == 0x4046 for n in tree[b]['block']))
    first, = (tree[b]['block'] for _, _, b in functions(tree)
              if tree[b]['block'] and tree[b]['block'][-1].get('op') == launch)
    start = first[first.index(call(0x4058, 4)) + 1:]
    assert start[-1]['args'][0]['int'] in (22, 24)
    retry, = (node['block'] for _, fn, b in functions(tree) if fn == 4131 for node in tree[b]['block']
              if node.get('block') and node['block'][-1].get('op') == launch)
    last_actor = next(i for i, node in enumerate(retry) if node.get('op') == 0x3059)
    retry[last_actor + 1:] = start


def all_specs():
    eve = {}
    mch = {}
    for fn in (
        ch1_4_eve_specs,
        ch5_7_eve_specs,
        ch8_9_eve_specs,
        ch10_eve_specs,
        ch1_3_buildup_eve_specs,
        ch4_5_buildup_eve_specs,
        ch6_7_buildup_eve_specs,
        ch8_10_buildup_eve_specs,
    ):
        part = fn()
        overlap = set(eve) & set(part)
        assert not overlap, f'Duplicate event specs in {fn.__name__}: {sorted(overlap)}'
        eve.update(part)
    for code, roles in STAGE_ROLES.items():
        eve[code] = dict(eve[code], stage_roles=roles)
    for code, roles in SCENE_CAST.items():
        eve[code] = dict(eve[code], stage_roles={**STAGE_ROLES.get(code, {}), **roles})
    eve[32020300]["prepare_scene"] = join_scrimmage_runs
    for code, replaces in gv_fields.OBJECTIVE_STR_REPLACES.items():
        spec = dict(eve[code])
        merged = dict(spec.get('str_replace') or {})
        merged.update(replaces)
        spec['str_replace'] = merged
        eve[code] = spec
    for fn in (ch1_4_mch_specs, ch5_7_mch_specs, ch8_9_mch_specs, ch10_mch_specs):
        part = fn()
        overlap = set(mch) & set(part)
        assert not overlap, f'Duplicate match specs in {fn.__name__}: {sorted(overlap)}'
        mch.update(part)
    for match, event in EVENTS.items():
        eve[event]['prepare_scene'] = victory_rewards
        mch[34010000 + match]['prepare_scene'] = partial(restore_match, match=match)
    for event in (32071250, 32091650):
        eve[event]['prepare_scene'] = retry_deciding_half
    gv_tryouts.cast_visitors(eve)
    gv_tryouts.prepare_trials(eve, mch)
    mch[34010018] = dict(
        unit_map={11: LEO},
        lines={0: 'おいおい　また必殺技かよ！|あいつら　いったい|どんな体力してんだ！？'},
    )
    for code, spec in eve.items():
        if code >= 32010900:
            spec['travel'] = True
    return eve, mch


def install():
    eve, mch = all_specs()
    eve[31200000] = dict(
        unit_map={11: LEO},
        lines={4: 'セントラルパークにもあるのか！|よーし　そっちも制覇してやるぜ！'},
    )
    for code in (32111000, 32111100, 32111200, 32111300):
        eve[code] = dict(unit_map={11: LEO, 31: SANZOU, 9: gv_tryouts.HEADPHONES}, mute_voices=False)
    apply_updates(eve, mch)
    gv_tryouts.install_teams()
    gv_fields.install()


if __name__ == '__main__':
    install()
