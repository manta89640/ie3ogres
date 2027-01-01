# Hissatsu frame pacing on Nintendo DS

Reviewed on 2027-01-01 against `custom-moves` at `4c31121f8`. Measurements come from the repository's headless melonDS setup. Physical DS timing remains unverified.

**Test buffer swap timing first. Then stop drawing actors that have left the shot.** In Grand Fire, the image sometimes lasted one refresh and then three even though the game advanced on time. In Raiou Inferno, skipping offscreen actors saved roughly 6–9 ms in the affected shots, but it also made one sequence less evenly paced. Measure both render time and how long each image stays on screen.

## What the player sees

The [main loop](../../../asm/gamemain.s#L767-L838) resets the device, runs game work, submits the scene and calls [finishFrame](../../../src/C3DDevice.cpp#L125-L145). That function flushes geometry and requests a buffer swap. **Only afterwards** does the loop set the wait flag. [VBlankIntr](../../../src/izmain.cpp#L35-L55) releases that wait when at least two refreshes have elapsed. The usual target is one update every two refreshes, about 33.4 ms. A swap request can land on either side of the first refresh, about 16.7 ms in.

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

Across 1,979 camera-active gate releases, I found 12 one/three pairs and one additional three-tick sample. No gate deadline or graphics error was recorded. Grand Fire's camera advanced 41.50 → 41.75 → 42.50. The same clock irregularity therefore occurs outside the viewer. The combined-screen capture did not reproduce the long alternating sequence from the timed viewer. The frequency of that presentation issue in real play remains unknown.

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

## Recommended changes in order

### 1. Give the swap a consistent target refresh

Separate the final geometry flush from the swap request in [C3DDevice](../../../src/C3DDevice.cpp#L125-L145). Prototype this only for the 3D event screen. Record the VBlank sequence at the start of each update. If rendering finishes early, queue the swap for the same relative refresh used by a slower frame. For a two-refresh cadence, test issuing the request after the first boundary and before the second. If the first boundary has already passed, submit promptly. Count misses of the second boundary and recover without another unconditional wait.

Keep the existing DMA completion, geometry ordering, manual sort, brightness, uploads and wireless work. Avoid a blocking wait inside the interrupt. Check audio and the 2D nameplate against the 3D animation, since delaying early frames can add a refresh of latency. Verify actual swap timing before choosing the final scheduling point.

For the separate one/three clock steps, capture the local elapsed count immediately before [the interrupt resets it](../../../src/izmain.cpp#L46-L50). Compare it to the shared-counter difference per release. If hardware shows the same discrepancy, test passing the latched elapsed count consistently to scripts, actors, effects, ball and camera. Preserve real overruns, intentional pauses, cut changes, sleep recovery and match-clock accounting. Hardcoding two ticks or changing CTB speed would hide missed time and risk sound drift.

### 2. Stop submitting actors outside their visible shots

[Raiou Inferno's script](../../../files/data_iz/script/act/act00109780.act#L85-L96) moves L1 and L3 to Y = −700 and disables their shadows. [Later it parks L2](../../../files/data_iz/script/act/act00109780.act#L214-L223). All three were still eligible for drawing on 564 of 566 camera-active refresh samples on field 3. The [character pass](../../../asm/3dgamechar.s#L572-L640) checks state, flags and layer. Moving a player away does not clear eligibility. Each eligible composite attempts four part draws.

I tested this in emulator memory only. When an actor reached that exact scripted position, I cleared the existing active bit `0x100` for the rest of the shot sequence. This bypassed both pose updates and drawing. The table gives median reset-to-swap time in two interior windows of the same 566-refresh playback.

| Camera-relative refreshes, inclusive | Actors parked | Field 3, before → after | Daybreak, before → after |
|---|---:|---:|---:|
| 114–399 | 2 | 20.75 → 14.92 ms | 22.06 → 16.25 ms |
| 420–555 | 3 | 16.98 → 8.39 ms | 18.34 → 9.75 ms |

Camera frame values agreed on all 566 samples per field. The screen output differed. In Daybreak's first window, runs of three identical images increased from 2 to 34 as render time moved closer to one refresh. **This experiment establishes a cost, not visual equivalence.**

Implement explicit visibility intervals in the [move generator](../../../tools/mods/raiou_inferno.py#L1613-L1624) and a draw-only gate before the composite pass. Keep clip time, completion events and any transforms referenced by attachments alive. Skip pose evaluation only after proving there are no consumers. The existing [active bit also stops playback updates](../../../asm/3dgamechar.s#L550-L560), so it is unsuitable as a general visibility switch. Avoid a global coordinate threshold. Check both sides, all body types, returning players, shadows and effect anchors.

For effects, similarly separate preloading from first use. The [effect update](../../../asm/3dgameeffect.s#L759-L853) applies the transform and advances ready active slots. [World and overlay passes](../../../asm/3dgameeffect.s#L855-L994) select different position modes. Preserve their order and the HUD-dependent mode. Start with explicit hidden periods and completed effects, keeping script waits and sound cues intact.

### 3. Reduce work per visible character

* **Compute the root rotation once.** The [composite draw loop](../../../asm/overlay16/compositemodel.s#L268-L330) repeats the same root translation, rotation and scale for body, shoes, hair and face. Its [rotation helper](../../../asm/arm9_0205318c.s#L739-L798) builds three rotations and concatenates each. Hoist the CPU calculation out of the loop, saving nine concatenations per complete actor. Keep per-part matrix commands initially. Attached parts can reload the view matrix. Skip empty parts before emitting their setup.
* **Read back only needed joints.** The [model callback](../../../asm/overlay16/cmodel.s#L86-L126) can capture each node or a single waist matrix. [The SDK routine](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L4489-L4528) flushes commands and polls for the clip matrix. Half of the sampled character parts had the all-node flag. Count actual callbacks and wait ticks, then build a required-node mask when assembling each model. Include [child attachments](../../../asm/overlay16/cmodel.s#L173-L203), shadows and scripted anchors. Retain the full path for unknown consumers. The [camera rig](../../../asm/arm9_0205244c.s#L727-L759) also reads captured matrices for eye, target and roll. Its whole update and apply measured just 0.19 ms at p95, so leave it for later.
* **Avoid redundant material writes.** [drawGeometry](../../../asm/overlay16/cmodel.s#L299-L327) invokes two [full material loops](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L4978-L5018) before drawing. Cache the last diffuse and alpha applied to the underlying resource, with invalidation on reload, animation writes and palette or appearance changes. Test two instances sharing a resource with different colors and alpha. A per-instance dirty bit alone can leave the wrong state on a shared model.

If alternating costs persist, time the SDK's [fractional joint sampling path](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L5646-L5760) separately from integer samples. It branches on the fractional frame bits and animation flags. Correlate with individual actor and effect clips before attributing the alternating cost to interpolation. Preserve fractional positions and authored timing.

### 4. Reduce Daybreak's extra work

The timed part of [drawMap](../../../src/CModel.cpp#L35-L67), from stadium animation through geometry, shadows and rain, cost about 1.3 ms at p95 on field 3 and 2.7 ms on Daybreak. This includes the different stadium geometry. [Daybreak](../../../src/Daybreak.cpp#L107-L173) looks up three shapes, walks display lists and flushes whole ranges. Cache validated command offsets for each loaded model. Rewrite sign colors only when brightness changes, and flush modified ranges. Keep the reflection updates. [Rain](../../../src/Daybreak.cpp#L24-L83) considers 142 drops per cutscene pass before clipping. Precompute invariant seed terms and batch the same vertices before considering a visual reduction. Time the signs, reflections and rain independently.

### 5. Treat loading hitches separately

No sampled active effect was in load state 1 or 2 during the baseline camera windows. For stalls before the first shot or at a new asset request, investigate these paths.

* [Effect loading](../../../asm/3dgameeffect.s#L996-L1092) already requests deferred reads. [readDeferred](../../../src/CFileIO.cpp#L312-L380) still resolves, opens, seeks and probes compressed entries. Cache file IDs and validated entry metadata for repeated archive requests. Keep [existing resource reuse](../../../src/CNsbResourceMan.cpp#L208-L240) and bound prefetch by the largest free heap block.
* [processRequests](../../../src/CFileIO.cpp#L585-L674) calls decompression while holding the queue mutex. Measure lock waits, then consider detaching a request under lock, decompressing outside it and publishing completion under lock. Preserve buffer ownership and cancellation. Audit the cache flush at line 629. It starts at the two-pointer array's address and spans the request size. Verify the intended DMA region and cache operation before changing it.
* [VRAM upload processing](../../../src/C3DVramMan.cpp#L299-L311) can return while geometry is busy. [The queue's 32 KiB budget](../../../src/vram.cpp#L175-L228) only throttles eligible streams. Log texture and palette bytes, oldest pending age and busy returns. Keep scratch buffers valid until completion. Zero deferred chunks alone cannot rule out a backlog.

Deprioritize adding hardware box tests to actors. The [visibility routine](../../../asm/overlay16/cmodel.s#L433-L525) can flush and poll, but no sampled active character part or effect had its box-test bit set. Also keep the existing [map visibility cache](../../../src/CModel.cpp#L35-L61). Its counters only cover eligible map slots.

## Reproduction and hardware acceptance

The [viewer](../hissatsu-debug.md) used the same saved menu state per run, base variants, grade and outcome 0, home side, units 10/30/1/1 and kits 481/5. I used the boot and configuration sequence in [test_hissatsu_debug.py](../../../tools/mods/test_hissatsu_debug.py#L109-L145), resolving globals from each build's link map. The capture window was the active camera flag tested in [camera update](../../../asm/arm9_0205244c.s#L843-L864). Viewer status 2 starts before scene setup. Counting that whole interval as playback would mix loading with animation.

For the baseline, sample each refresh. Count a gate release at `sEvenFrames == 0` and a missed two-refresh deadline when it reaches 2. Read `gDeltaTime` once per release. For timings, store the low tick word at the boundaries above, copy the completed record after the swap request, deduplicate by [render frame number](../../../include/RenderStats.hpp), and drop the first and last record per run. Divide tick differences by 523.65625 for milliseconds. Use the nearest-rank 95th percentile. Each configuration ran once per pass. The probes shifted timing, so compare variants within a pass. No probes or experimental behavior ship with this report.

1. Repeat Grand Fire, Raiou Inferno and God Hand on the affected hardware and storage medium, on fields 3 and 154. Run each at least five times cold and warm in a normal match. Record move, cut, side and outcome.
2. Use a small in-memory ring buffer. Log local and shared VBlank deltas, scanline and sequence at reset and swap, phase ticks, submitted actors, matrix reads, pending uploads and graphics errors. Dump after playback. Capture a visible 3D frame marker with high-speed video to distinguish repeated images from identical poses.
3. Test swap scheduling alone, then actor visibility alone, then both. Compare one-, two- and three-or-more-refresh holds during moving shots, p95 and worst render times, and time to first motion. Check the original and changed images at matched clip positions. Require fewer uneven holds without increased missed deadlines, new graphics errors, missing parts, audio drift or changed outcomes.
4. Exercise a chain, keeper, block, skip, return to field and wireless match. Use [test_match_effects.py](../../../tools/mods/test_match_effects.py) for effect residency and release. Extend [test_render.py](../../../tools/mods/test_render.py) with a camera-active window and presentation checks. Its opening-field timing check alone would miss the Grand Fire pattern.
