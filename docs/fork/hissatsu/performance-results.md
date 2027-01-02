# Hissatsu rendering changes and visual checks

## Player attachments in stock and custom actions

The shared player renderer skips empty parts. When a parent records its joint matrices, `CModel::drawPart` resets the matrix and reloads the view and joint before drawing the child. `CompositeModel::draw` now skips the root transform that this reset discarded. A missing parent, missing capture flag or missing matrix buffer still takes the full path. The [linked ARM tests](../../../tools/mods/test_hissatsu_render.py) check each case.

Two viewer builds used identical assets and differed only in this renderer change. The comparison used the nine commands below plus Hurricane Arrow (132), Majin the Hand (182), Galatine (435), Body Shield (380) and Inazuma No. 1 Drop (283). With normal timing on field 3, 2,780 interior submissions per build averaged **11.274 ms before and 11.231 ms after**. The pooled median went from 10.499 to 10.471 ms and p95 from 17.223 to 17.124 ms. Three of the 14 individual medians rose by 0.01 to 0.03 ms. These are emulated submission times, with no demonstrated change in frame rate.

The visual comparison covered 29 fixed-step runs and 11,420 refresh samples. All 15 field 3 runs matched immediately. All 14 Daybreak runs began one update later in the changed build, shifting the rain on the 3D screen. Delaying the reference launch by two refreshes aligned the weather clock. Both screens and camera samples then matched, with no adjustment to effect playback. The [scanline tests](scanlines.md) cover the separate changes to the artwork.

## Earlier rendering changes

The biggest measured change was Raiou Inferno. Median work from device reset to the end of geometry submission fell from **19.49 to 13.26 ms** on field 3 in melonDS. Tempest Break fell from **9.39 to 6.84 ms**. These are single-run emulator timings. Actual FPS on a physical DS remains unmeasured.

## What changed

- [Composite draw](../../../src/CModel.cpp#L87) constructs one fixed-point root rotation for all four parts, saving nine matrix concatenations per submitted player. Part order, transforms, view resets and stack operations stay in place.
- [Player joint selection](../../../src/CModel.cpp#L98) keeps waist and attachment matrices. The callback still captures higher node indices outside the mask, standalone models and the original waist-only path. The selection lasts for one composite draw.
- [Material updates](../../../src/CModel.cpp#L138) visit each material once and write diffuse and polygon alpha with the original masks. They still run on every draw because actors may share a resource.
- [Scene actions](../../../src/script/CSceneScriptThread.cpp#L498) read the original 273 member pointers directly. This removes 2,960 bytes of stack writes per ordinary category 3 dispatch. The dedicated setup and item handlers still take priority. Empty entries and out-of-range IDs use the extended handler. The new player visibility opcode uses the first ID after the table.
- [Raiou Inferno](../../../tools/mods/raiou_inferno.py#L1617) and [Tempest Break](../../../tools/mods/tempest_break.py#L672) explicitly switch composite drawing at authored cut boundaries. Player slot activity and animation clocks remain intact. Tempest Break also switches inactive world effects to mode 0 and restores mode 1 on re-entry. The screen overlay has separate controls. Other scripts retain their existing visibility decisions.

The release uses the original swap scheduler, animation samples, camera tracks and playback rates. The [original audit](performance.md) documents the pre-change code. Its line references describe that revision.

## Visual comparison

The reference was the pre-optimization viewer at `bffef46aa`. The same local [probe](visual-probe.patch) on both builds fixed the update delta at two and delayed early swaps until the first refresh. The [capture tool](../../../tools/mods/capture_hissatsu_frames.py) used the same players, kits and boot sequence as the [initial measurements](performance-measurements.md). It recorded the camera clip and fixed-point frame, CRC32 of each screen, completed render number, elapsed ticks, delta and refresh counter on every camera-active refresh.

The test covered nine moves on fields 3 and 154 plus The Crest's away-side alternate outcome on field 3. **15 of 19 cases matched directly** at equivalent steps. The Grand Fire reference on field 154 held a frame for one additional refresh. The comparator checks the first two refreshes of every update and separately checks the complete sequence of distinct images, including any extra refresh.

Four cases started playback one or two updates earlier. Daybreak's [rain](../../../src/Daybreak.cpp#L24) derives its position from the global render count. [Brain Force](../../../files/data_iz/script/act/act00109630.act) and [Zeal Beyond](../../../files/data_iz/script/act/act00109730.act) start looping effect 400 during setup, before the camera. Matching the camera alone leaves those independent clocks at different phases.

| Case | Test launch delayed by | Extra hidden effect advance |
|---|---:|---:|
| The Crest, field 154 | 2 refreshes | None |
| Brain Force, field 154 | 2 refreshes | 2 ticks |
| Zeal Beyond, field 3 | 2 refreshes | 2 ticks |
| Zeal Beyond, field 154 | 4 refreshes | 4 ticks |

The separate diagnostic replay used the measured start difference to align the clocks. For the looping effect it advanced only the hidden slot's clip clock in emulator memory at camera activation. The comparison then matched both screens and camera positions across **7,312 paired refresh samples** (3,656 updates) in all 19 cases. No line underflows, geometry list overflows or matrix stack overflows were recorded. CRCs test the sampled output and cannot establish equivalence for every move or configuration. Ordinary playback can show a different instantaneous rain or overlay phase. No phase corrections or debug instrumentation ship in the ROM.

## Timings with normal playback

Each row covers one camera-active run per build on field 3 without a forced delta or swap delay. The timer ran from entry to device reset through the geometry flush before the swap request. It excludes the remaining GPU work and frame wait. The comparison deduplicates by completed render number, excludes the first and last samples, divides ticks by 523.65625 and uses nearest rank for p95. All values are milliseconds.

| Move | Command | Median before | Median after | p95 before | p95 after |
|---|---:|---:|---:|---:|---:|
| Raiou Inferno | 487 | 19.49 | 13.26 | 21.90 | 19.79 |
| Grand Fire | 259 | 16.51 | 15.47 | 18.47 | 17.39 |
| The Crest | 466 | 15.13 | 14.31 | 15.69 | 14.77 |
| Brain Force | 450 | 13.94 | 13.10 | 15.37 | 14.44 |
| Full Metal Punch | 448 | 11.96 | 11.40 | 13.57 | 12.85 |
| Zeal Beyond | 492 | 11.31 | 10.42 | 13.13 | 12.31 |
| The Trident | 504 | 10.13 | 9.55 | 10.97 | 10.37 |
| Tempest Break | 496 | 9.39 | 6.84 | 10.51 | 9.56 |
| God Hand | 162 | 8.65 | 8.18 | 9.42 | 8.98 |

In Grand Fire's opening window (refreshes 26–85), consecutive lower-screen changes were one refresh apart 15 times and three apart 14 times before. Afterwards 23 of 29 intervals lasted two refreshes, with three short and three long. Uneven holds remain. Neither run missed an update deadline in this window. Lower submission time leaves more margin and cannot by itself establish a higher display rate.

## Reproduction

Run `.venv/bin/python tools/mods/test_hissatsu_render.py` after a normal mod build for the linked ARM checks. The tests intercept handler and GPU calls and inspect the values passed by the actual ARM code. Run `.venv/bin/python tools/fork/hissatsu_evidence.py` to inspect the linked table.

For the viewer comparison, use separate clean checkouts and copy the probe patch and capture tool into the reference checkout. Apply the patch locally with `git apply docs/fork/hissatsu/visual-probe.patch`, run `make` and capture the reference. Repeat on the changed revision with the second directory. Use empty capture directories.

```sh
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/reference
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/changed
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/changed --compare-to /tmp/reference
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/aligned --align /tmp/reference /tmp/changed
.venv/bin/python tools/mods/capture_hissatsu_frames.py /tmp/aligned --compare-to /tmp/reference
```

The first comparison reports any initial mismatches, including the four above. The optional alignment run records a separate set of visual checks. Reverse the patch with `git apply -R docs/fork/hissatsu/visual-probe.patch` and rebuild before testing on hardware.
