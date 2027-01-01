# Hissatsu draw visibility audit

The audit covered all 515 `act0010*.act` files. **269 additional scripts across 203 command IDs** now skip draws during verified hidden intervals. The 225 original and 44 custom scripts include alternate versions of moves. Of the 269, 55 gate players and 245 gate world effects, with 31 doing both. Raiou Inferno and Tempest Break keep their [earlier optimisations](performance-results.md).

## What qualifies

- A player explicitly parked below the field, or a named clip with a stationary root more than 60 units below the origin across all three size tracks, was a candidate. Root height alone does not prove invisibility.
- A world effect parked below the field after playback starts, or a clip with zero alpha for every material across the clip, was a candidate. The asset check matches material names to the model and includes the endpoints. For a clip ending one sample past the track it also checks frame zero.
- The [test](../../../tools/mods/test_hissatsu_visibility.py) reads CTB ranges, joint motion and material tracks. The [generator helper](../../../tools/mods/hissatsu_visibility.py) pins the verified custom clips and combines position and clip visibility. The generators opt in explicitly. Full Metal Punch removes the gates inherited from Ultima Hand before applying its own.
- Each change adds only `set_player_visible` or world `set_effect_mode` actions to existing frame blocks. The [player action](../../../src/script/CSceneScriptThread.cpp) controls composite drawing. World mode 0 suppresses drawing and mode 1 restores it. The original positions, clip starts, camera, sound, screen overlays, speed and free operations stay in place. The engine continues updating hidden slots.

Two proposals failed comparison. In ACT 102250 the low root of `01_at_s0` still contributed to 36 samples. Keeping that player drawn and gating only the effect matched on both fields. Death Bloom's single-frame placeholders in slots 3 and 4 contributed to 80 samples. Its script is unchanged.

## Visual verification

**All 369 paired melonDS runs matched across 142,494 paired refresh samples.** The [run list](visibility.csv) records command, variant, viewer settings, sample counts and observed geometry list overflows. Every edited ACT exercised at least one changed draw flag. The suite includes field 3 for every ACT, 61 away-side cases on field 154, 38 alternate outcome runs and an additional grade 3 run for ACT 103000's second resource selection. The CSV keeps raw viewer inputs, including variant-derived outcome values that the viewer normalises.

The reference and candidate used the same [local probe](visual-probe.patch), player assignments and assets within each pair. Separate ACT archives isolated the change. Gorgeous Ray was compared again with the revised motion assets. The probe fixed the update delta at two and controlled swap timing. For each update the comparator checked camera clip, fixed-point frame and CRC32 for **both** screens. It also checked the sequence of distinct images including extra holds. No launch delay, overlay phase correction or probe code ships in the mod.

Four cases had pre-existing geometry list overflows. Counts matched before and after for Chainmail on field 154 (4), Genjuu Storm on fields 3 (11) and 154 (23), and Twin Raion on field 3 (7). No new overflows or line underflows were observed. These results cover sampled configurations. Other kits, players, hardware and live frame pacing can differ.

## Normal playback timings

Each value is from one field 3 run per build with the normal delta and swap policy. The [capture tool](../../../tools/mods/capture_hissatsu_frames.py) measures time from device reset through geometry submission, removing duplicate render numbers and omitting the first and last sample. Values are milliseconds. These exclude the remaining GPU work and frame wait. Hardware FPS was not measured.

| Command | ACT | Median before | Median after | p95 before | p95 after |
|---:|---:|---:|---:|---:|---:|
| 140 | 100000 | 11.30 | 11.24 | 11.57 | 11.54 |
| 207 | 100370 | 17.90 | 8.38 | 19.98 | 16.92 |
| 450 | 109630 | 13.07 | 12.46 | 14.59 | 13.90 |
| 467 | 109970 | 16.14 | 9.12 | 16.74 | 16.59 |
| 484 | 109820 | 13.09 | 8.43 | 14.04 | 10.61 |
| 486 | 109790 | 20.60 | 17.83 | 23.89 | 23.90 |
| 488 | 109770 | 15.06 | 12.09 | 16.11 | 14.73 |
| 491 | 109740 | 13.49 | 7.59 | 14.49 | 12.00 |
| 492 | 109730 | 10.44 | 7.68 | 12.31 | 10.98 |

Twin Raion's p95 stayed essentially flat. Its heaviest frames and the remaining list overflows warrant separate investigation.

## Repeating the comparison

Use the same viewer build and probe for each capture, replacing only the ACT archive. Run the first capture with the reference archive, the second with the edited archive. Keep the manifest and capture tool from this revision for both. The final command can run offline on saved captures.

```sh
.venv/bin/python tools/mods/test_hissatsu_visibility.py
cases=docs/fork/hissatsu/visibility.csv
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/reference --cases "$cases"
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/candidate --cases "$cases"
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/candidate --cases "$cases" --compare-to /tmp/reference
```
