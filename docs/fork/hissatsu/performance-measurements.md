# Hissatsu performance measurements in melonDS

See [implementation results and visual comparisons](performance-results.md) for the updated renderer. The analysis below refers to the earlier code.

Reviewed on 2027-01-01 against `custom-moves` at `4c31121f8`. Measurements come from the repository's headless melonDS setup. Physical DS timing remains unverified.

See the [source analysis](performance.md) for the refactoring priorities. This appendix records the earlier experiments. Timing probes changed the workload. The observed display pattern alone cannot identify the hardware bottleneck.

## What the viewer recorded

The [main loop](../../../asm/gamemain.s#L767-L838) resets the device, runs game work, submits the scene and calls [finishFrame](../../../src/C3DDevice.cpp#L125-L145). That function flushes geometry and requests a buffer swap. **Only afterwards** does the loop set the wait flag. [VBlankIntr](../../../src/izmain.cpp#L35-L55) releases that wait when at least two refreshes have elapsed. The usual target is one update every two refreshes, about 33.4 ms. The experiment did not log the scanline of swap acceptance.

Three separate measurements matter.

| Symptom | Evidence | First investigation |
|---|---|---|
| Uneven image duration | Grand Fire on field 3 alternated short and long holds with steady two-tick updates. | Swap timing relative to VBlank |
| Uneven motion within regularly scheduled updates | 72 pairs of one-tick then three-tick steps in 3,540 camera-active update samples across 18 uninstrumented viewer runs | Source of the animation delta |
| Actual late game update | No camera-active sample reached `sEvenFrames >= 2` in those runs. Longer waits occurred during entry and exit. | Measure on hardware with the normal match workload |

### Grand Fire reproduces the distinction

In the timed viewer, compare refreshes 26 through 85 of the first camera clip, counting from zero at camera activation. The camera stayed in clip 0 and `gDeltaTime` stayed at 2 throughout. I compared the lower screen's pixel checksum on each refresh and counted intervals between changes wholly inside the window.

| Field | Median time of alternate updates, reset through swap request | Intervals between image changes |
|---|---|---|
| 3 | 15.45 and 17.69 ms | 15 one-refresh intervals and 14 three-refresh intervals |
| 154, Daybreak | 16.89 and 19.00 ms | All 29 intervals lasted two refreshes |

The slower field was smoother in this window. The alternating times on field 3 straddle one refresh. This is consistent with swaps reaching different refreshes, though the timer does not measure the instant the display accepts a frame. A screen checksum also includes sprites and intentional holds. Confirm with a moving shot and a frame marker on hardware.

The [per-refresh trace](grand-fire-pacing.csv) contains both windows. Group by field and deduplicate the last completed frame number for timing medians. For image holds, keep every row and subtract successive refresh numbers where the checksum changes. The last completed frame can still be waiting for display.

There is a second source of uneven motion. The loop subtracts successive readings of the [shared VBlank counter](../../../asm/gamemain.s#L818-L825). The two-refresh gate uses a separate interrupt counter. [Script time](../../../src/script/CSceneScriptThread.cpp#L203-L217) and [clip playback](../../../asm/overlay16/cmodelcfg.s#L364-L417) consume elapsed ticks. In the timed Grand Fire run the camera advanced from 6.50 to 6.75 to 7.50 at speed 0.25, instead of passing through 7.00. That was outside the steady-delta window above. The cause of the counter discrepancy needs a hardware trace.

### Check in the match engine

After removing the viewer and timers, I used the [opening-match fixture](../../../tools/mods/test_mod_save.py#L49-L77) with the release build. I selected block 480 and [staged the nine listed commands](../../../tools/mods/test_match_effects.py#L113-L154) from the same encounter with match resources resident. Each replay covered a single move.

Across 1,979 camera-active gate releases, I found 12 one/three pairs and one additional three-tick sample. No late gate sample or graphics error was recorded. Grand Fire's camera advanced 41.50 → 41.75 → 42.50. The same clock irregularity therefore occurs outside the viewer. The combined-screen capture did not reproduce the long alternating sequence from the timed viewer. The frequency of that presentation issue in real play remains unknown.

## Where the time goes

I timed a separate viewer build using `OS_GetTick()`. Each entry is the 95th percentile in milliseconds. The total starts at entry to device reset and ends just after the swap request. It excludes the subsequent wait, post-wait work and any remaining graphics processing. The world column starts after camera application and ends on entry to the midground plane pass. It includes the tail of event processing, camera setup, map, first object and character passes and world effects. It is broader than geometry alone.

| Move | Command | Act | Total, field 3 | World, field 3 | Total, Daybreak |
|---|---:|---:|---:|---:|---:|
| Raiou Inferno | 487 | 109780 | 22.05 | 20.41 | 23.41 |
| Grand Fire | 259 | 104270 | 18.61 | 16.84 | 19.95 |
| The Crest | 466 | 109980 | 15.78 | 13.97 | 17.16 |
| Brain Force | 450 | 109630 | 15.47 | 13.74 | 16.85 |
| Full Metal Punch | 448 | 109650 | 13.62 | 11.90 | 14.93 |
| Zeal Beyond | 492 | 109730 | 13.23 | 11.55 | 14.57 |
| The Trident | 504 | 109600 | 11.04 | 9.63 | 12.37 |
| Tempest Break | 496 | 109690 | 10.57 | 8.94 | 11.92 |
| God Hand | 162 | 103000 | 9.49 | 7.95 | 10.90 |

Across 3,516 timed updates, the pooled 95th percentile was 0.31 ms from [stepLoad through camera application](../../../src/playscreen/CMainPlayScreenEvent3D.cpp#L338-L349), 19.35 ms for the [world interval](../../../asm/gamemain.s#L549-L578), 0.80 ms from midground to frame finish entry, and 0.01 ms inside frame finish through the swap request. The percentiles are independent. None of the 18 baseline runs incremented the line-underflow, list-overflow or matrix-stack-overflow counters. Those counters cannot detect uneven presentation by themselves.

## Diagnostic experiment with parked players

[Raiou Inferno's script](../../../files/data_iz/script/act/act00109780.act#L85-L96) moves L1 and L3 to Y = −700 and disables their shadows. [Later it parks L2](../../../files/data_iz/script/act/act00109780.act#L214-L223). All three passed the slot activity and ready-state checks on 564 of 566 camera-active refresh samples on field 3. The trace did not count completed geometry draws. The [character pass](../../../asm/3dgamechar.s#L572-L640) checks state, flags and layer. Moving a player away does not clear eligibility. Each eligible composite attempts four part draws.

I tested this in emulator memory only. When an actor reached that exact scripted position, I cleared the existing active bit `0x100` for the rest of the shot sequence. This bypassed both pose updates and drawing. The table gives median reset-to-swap time in two interior windows of the same 566-refresh playback.

| Camera-relative refreshes, inclusive | Actors parked | Field 3, before → after | Daybreak, before → after |
|---|---:|---:|---:|
| 114–399 | 2 | 20.75 → 14.92 ms | 22.06 → 16.25 ms |
| 420–555 | 3 | 16.98 → 8.39 ms | 18.34 → 9.75 ms |

Camera frame values agreed on all 566 samples per field. The screen output differed. In Daybreak's first window, runs of three identical images increased from 2 to 34 as render time moved closer to one refresh. **The experiment saved time but did not establish visual equivalence.**

The experiment changed the character slot flag. The [composite draw flag](../../../asm/overlay16/compositemodel.s#L933-L941) is a separate control and has not been benchmarked.

## Reproduction and hardware acceptance

The [viewer](../hissatsu-debug.md) used the same saved menu state per run, base variants, grade and outcome 0, home side, units 10/30/1/1 and kits 481/5. I used the boot and configuration sequence in [test_hissatsu_debug.py](../../../tools/mods/test_hissatsu_debug.py#L109-L145), resolving globals from each build's link map. The capture window was the active camera flag tested in [camera update](../../../asm/arm9_0205244c.s#L843-L864). Viewer status 2 starts before scene setup. Counting that whole interval as playback would mix loading with animation.

For the baseline, sample each refresh. Count a gate release at `sEvenFrames == 0` and a missed two-refresh deadline when it reaches 2. Read `gDeltaTime` once per release. For timings, store the low tick word at the boundaries above, copy the completed record after the swap request, deduplicate by [render frame number](../../../include/RenderStats.hpp), and drop the first and last record per run. Divide tick differences by 523.65625 for milliseconds. Use the nearest-rank 95th percentile. Each configuration ran once per pass. The probes shifted timing, so compare variants within a pass. No probes or experimental behavior ship with this report.

1. Repeat Grand Fire, Raiou Inferno and God Hand on the affected hardware and storage medium, on fields 3 and 154. Run each at least five times cold and warm in a normal match. Record move, cut, side and outcome.
2. Use a small in-memory ring buffer. Log local and shared VBlank deltas, scanline and sequence at reset and swap, phase ticks, submitted actors, matrix reads, pending uploads and graphics errors. Dump after playback. Capture a visible 3D frame marker with high-speed video to distinguish repeated images from identical poses.
3. Test swap scheduling alone, then actor visibility alone, then both. Compare one-, two- and three-or-more-refresh holds during moving shots, p95 and worst render times, and time to first motion. Check the original and changed images at matched clip positions. Require fewer uneven holds without increased missed deadlines, new graphics errors, missing parts, audio drift or changed outcomes.
4. Exercise a chain, keeper, block, skip, return to field and wireless match. Use [test_match_effects.py](../../../tools/mods/test_match_effects.py) for effect residency and release. Extend [test_render.py](../../../tools/mods/test_render.py) with a camera-active window and presentation checks. Its opening-field timing check alone would miss the Grand Fire pattern.
