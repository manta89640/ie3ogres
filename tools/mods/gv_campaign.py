"""Install the Great Valley Chapters 1-10 story spine and build-up across eve/evet and mch/mcht."""
from gv_buildup_ch1_3 import ch1_3_buildup_eve_specs
from gv_buildup_ch4_5 import ch4_5_buildup_eve_specs
from gv_buildup_ch6_7 import ch6_7_buildup_eve_specs
from gv_buildup_ch8_10 import ch8_10_buildup_eve_specs
from gv_ch1_4 import ch1_4_eve_specs, ch1_4_mch_specs
from gv_ch5_7 import ch5_7_eve_specs, ch5_7_mch_specs
from gv_ch8_9 import ch8_9_eve_specs, ch8_9_mch_specs
from gv_ch10 import ch10_eve_specs, ch10_mch_specs
import gv_fields
from gv_script import apply_updates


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
    return eve, mch


def install():
    eve, mch = all_specs()
    apply_updates(eve, mch)
    gv_fields.install()


if __name__ == '__main__':
    install()
