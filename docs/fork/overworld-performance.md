# Overworld frame drops on Future Street

## Results after implementation

**Both late updates disappeared on both approaches in headless melonDS.** Each update in these runs took two display refreshes. The [optimized trace](overworld-optimized.csv) includes the trigger windows and the last sample of each 480-refresh control. These are emulator results on Future Street. Physical DS timing, field entry cost and other maps still need measurement.

| Replay | Before | Optimized |
| --- | ---: | ---: |
| Straight approach, 560 refreshes | 2 four-refresh updates | 280 updates, none late |
| West approach, 1,000 refreshes | 2 four-refresh updates | 500 updates, none late |
| Hold Down, 480 refreshes | 403,456 sprite bytes queued | 89,088 |
| Idle, 480 refreshes | 357,376 sprite bytes queued | 45,056 |

### Changes and checks

* [Scene portrait setup](../../src/ScenePortraitHeaders.cpp) borrows three indexes from the adventure overlay. [Meson](../../src/meson.build) generates them from the packed headers. Other modes retain the file reads and free their own buffers. In both approaches all three buffers matched the complete files for functions 4118 and 4131, with null pointers between events. This removes 108,896 bytes of repeated index requests per event pair. The tradeoff is a larger overlay at mode entry. It occupies 158,336 bytes before compression, 106,244 compressed, plus 512 bytes of BSS in memory. The link map shows 42,656 bytes remaining before overlay 16. There is no new portrait heap allocation.
* [Field sprite animation](../../src/vramtexpool.cpp) advances while hidden. [Both draw passes](../../asm/overlay16/c3dspritectrl.s#L2038-L2059) refresh pending pixels after their visibility checks. [The frame loop](../../asm/gamemain.s#L779-L788) queues those changes before marking uploads ready. Restoring eager copies on the same ROM raised walking traffic to 404,480 bytes. Deferral saved **78.0% of queued sprite bytes**. Position, delta, gate and lower-screen CRC matched on all 479 compared refreshes. Moving an offscreen NPC next to the player after 60 refreshes forced a stale texture to be replaced. Both layers and the lower-screen CRC matched the eager control for all 38 refreshes from re-entry.
* [Actor lookup](../../src/C2DAdventureLogic.cpp) returns the first validated match without retaining a pointer. A separate Unicorn check compared the linked ARM routines on 78 cases covering all slots, masked unit IDs and invalid or missing keys. Each returned the original result with one search. [Camera projection](../../src/CameraController.cpp) reuses one normalized correction. A local comparison using the original vector helpers and emulated integer division and square root matched 700 projected distances and 300 fallback cases across all five cameras. No isolated time saving is claimed for either change.

**Timing caveat.** The shared clock still sometimes supplies a 1 then 3 delta pair. Across the original and optimized walks 81 of 479 lower-screen samples differed. Replaying the original delta sequence in emulator RAM left one difference on the second refresh. On a separate cold reload of an in-game save, NPCs occupied slots 1–7. An eager versus deferred walk had 46 differing images, unchanged positions and zero late updates. Matching the single differing delta pair in RAM removed all 46 differences. These diagnostic clock edits are absent from the game.

Run `.venv/bin/python tools/mods/test_overworld_performance.py` after `make` to check both approaches, overlay bounds, header bytes, cadence, the eager control and NPC re-entry. The [test](../../tools/mods/test_overworld_performance.py) passed on ROM SHA-1 `f407d870eea018bd39dd2a04bf03c6a18a7619fd`. The CSV and extra save and timing checks used `862c3486d26f1de3cd187b8b5a1a82dac7d2002b` from the shared workspace. Both builds produced the same update counts and queued bytes on all five standard runs.

## Original investigation

**Portrait loading at event boundaries.** On two approaches to the same dialogue trigger, the game read the same three portrait archive indexes twice. Each load coincided with an update that took four display refreshes instead of two. In a controlled emulator test, reducing the first read workload cut that update from **50.86 to 18.31 ms** and restored the two-refresh cadence.

This is a reproducible explanation for one overworld hitch. I did not reproduce a missed deadline during uninterrupted walking on this map. Frame drops elsewhere, especially sustained slowdowns on a physical DS, remain unassigned.

Reviewed `custom-moves` at `bffef46aa` on 2027-01-01. All measurements are from headless melonDS. The [event trace](overworld-event.csv) and [replay tool](../../tools/mods/overworld_profile.py) accompany this report. Source links in the investigation point to that baseline.

## What dropped

The [main loop](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/gamemain.s#L767-L838) runs screen updates and rendering, [flushes geometry and requests a swap](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/C3DDevice.cpp#L125-L145), then sets the wait flag. [VBlankIntr](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/izmain.cpp#L35-L55) clears the flag and resets the local counter once at least two refreshes have elapsed. That gives roughly **33.4 ms per update** at the [replay refresh rate](../../tools/mods/ingame_capture.py#L18-L19).

In the trace, successive zeroes in the `gate` column mark releases. A sequence of 0, 1, 2, 3, 0 is **one** four-refresh update. An unchanged image can also reflect a static pose or a dialogue pause, so I counted late updates independently of screen changes.

| Future Street replay | Release build | Timed build, reset through geometry flush |
| --- | --- | --- |
| Stand still for 480 refreshes | 240 updates, none late | 9.19 ms mean, 10.11 ms p95 |
| Hold Down for 480 refreshes | 240 updates, none late | 9.59 ms mean, 10.32 ms p95, 10.45 ms maximum |
| Continue Down to the warning dialogue | Four-refresh updates at 513–517 and 523–527 | 50.86 and 52.95 ms |
| Approach from the west | Four-refresh updates at 823–827 and 833–837 | 50.96 and 53.84 ms |

The first and last refresh numbers in each range are the release boundaries. The timed runs missed the same deadlines. In the walking sample, all 238 complete intervals between lower-screen changes lasted two refreshes. Both approaches had zero new line underflows, display-list overflows or matrix-stack overflows in the [existing counters](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/include/RenderStats.hpp). These counters cannot rule out all graphics stalls.

## 1. Move portrait index reads out of event startup

The loader starts a [queued script function](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/eventscreenmanager.s#L191-L215). A nonzero script slot enables the [scene setup](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/scenedirection.s#L399-L433) that [clears three pointers and calls CFileIO::readDirect three times](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/scenedirection.s#L3352-L3423). The [paths](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/scenedirection.s#L16143-L16153) identify archive indexes. The larger portrait image archives are separate.

| Index | Built bytes | Read requests at 8 KiB maximum |
| --- | ---: | ---: |
| fac.pkh | 31,024 | 4 |
| fab.pkh | 20,992 | 3 |
| ppu.pkh | 2,432 | 1 |
| **Per setup** | **54,448** | **8** |

The calls request whole files. [readDirect](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/CFileIO.cpp#L143-L162) determines each length, [issues chunks, flushes the buffer, closes the file and calls OS_Sleep(1)](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/CFileIO.cpp#L211-L251) for these sizes. The caller stays inside setup until the function returns, even though the inner read API is named `FS_ReadFileAsync`.

**Evidence that the reads recur.** I compared the buffers at the three scene pointers with the entire corresponding files in the build directory. In the straight approach, [function 4118, slot 2](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/eventscreenmanager.s#L1306-L1366) had the first index by refresh 515 and all three at 516. At 517 all three pointers were null. The [state 3 teardown](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/eventscreenmanager.s#L240-L253) calls [scene cleanup](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/scenedirection.s#L449-L456), which [frees and clears each index](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/scenedirection.s#L3487-L3503). Function 4131, also slot 2, had the first index at 525 and all three at 526. The detour reproduced the sequence 310 refreshes later. The two setups request **108,896 bytes** of index data.

**Controlled check.** For the first setup only, I replaced one or both large index paths in emulator RAM with the small `ppu.pkh` path. This keeps three file calls and reduces the requested bytes. The replay stops before the second setup. These are deliberately incorrect indexes, useful only for measuring the effect of changing the read workload.

| First setup | Requested bytes | Timed update 257 | Refreshes between releases, both builds |
| --- | ---: | ---: | ---: |
| Original | 54,448 | 50.86 ms | 4 |
| Smaller fac | 25,856 | 31.11 ms | 2 |
| Smaller fab | 35,888 | 38.18 ms | 3 |
| Both smaller | 7,296 | 18.31 ms | 2 |

The change includes file location, allocation, transfer and cache work. The 32.55 ms difference is a diagnostic result, not a prediction for a production cache.

**Original recommendation.** Give the field scene ownership of one immutable set of the three headers. Load it during map entry or queue it ahead of the first event. Bind borrowed pointers at setup and release them only when the owner exits and consumers have finished. Preserve the existing owned-buffer path on allocation failure and for other modes. Change teardown at the same time to prevent double frees. Check the [lookup and fallback paths](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/scenedirection.s#L5235-L5287) before allowing a pending read to appear as a missing entry.

Budget **53.2 KiB plus allocator overhead** for residency. Measure the largest free block across map changes and match entry. If headroom is tight, retain the set only across the event chain. That can address the second load while leaving the first hitch. [prepareMatchGraphics](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/CFileIO.cpp#L266-L347) already knows these paths, but retains file metadata for deferred reads. It does not keep the index contents for this direct path.

## 2. Avoid rebuilding unseen NPC textures

This is the most promising measured improvement for **continuous walking** on this route. The gain was smaller than the event stalls.

The [overworld update](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay0/overlay0.s#L8963-L9006) advances sprite animation, checks pending character resources, synchronizes characters and submits textures. The [animation loop](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay16/c3dspritectrl.s#L1940-L1980) can [advance a part and rebuild its pixels](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay16/c3dspritectrl.s#L1672-L1703) before the later [screen-position rejection](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay16/c3dspritectrl.s#L1774-L1814). The renderer already skips [unchanged animation frames](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay16/c3dspritectrl.s#L1376-L1396) and [queues dirty 512-byte slots in runs](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/vramtexpool.cpp#L81-L109).

At the starting point, eight of 24 character slots were linked, each with [two texture slots](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/2dgamechar.s#L843-L892). I cleared only the CPU texture destinations of the seven NPCs in a replay. This takes the existing early return in the pixel builder. Movement and animation logic continued.

| 480-refresh walk | Release build, sprite bytes queued | Timed mean | Timed p95 |
| --- | ---: | ---: | ---: |
| Original | 403,456 | 9.59 ms | 10.32 ms |
| Suppress seven NPCs’ pixel copies | 89,088 | 9.44 ms | 9.69 ms |

This removed **77.9% of queued sprite bytes**. Player X/Z, gate, delta and lower-screen CRCs agreed on all 479 compared refreshes in each build. The byte counter records accepted queue requests. [VBlank can postpone transfers](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/C3DVramMan.cpp#L299-L311), and [the queue can merge requests](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/vram.cpp#L77-L93). The byte reduction does not imply the same reduction in elapsed time.

Keep logical animation running. Mark a hidden part as needing a refresh, then rebuild its current pixels before it can appear. Use conservative bounds and allow for fast camera movement, teleports and the upload deadline. Check both layers and all draw passes, including [the pass without the same position test](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay16/c3dspritectrl.s#L2036-L2055). The experiment never had to restore the suppressed textures. Test NPCs entering the screen before considering this safe.

## 3. Remove duplicate character work without changing projection

* **Reuse the camera calculation.** [Character synchronization](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/2dgamechar.s#L1883-L1912) computes a per-actor scale when the world mode is zero. The [camera helper](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay16/ccameractrl.s#L1353-L1424) computes a vector and calls [another helper that computes the same two cross products again](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/arm9_0205318c.s#L7-L82). On the positive, nondegenerate path both normalize the vector. Compute the normalized vector once and reuse it for the dot product and reconstruction. Preserve fixed-point rounding and the distance fallback. Forcing the fixed-scale mode saved about **0.20 ms mean** but changed **178 of 479** lower-screen samples. The exact refactor would save only part of that work.
* **Return the actor from the first search.** The [sprite loop](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/2dgamechar.s#L1698-L1713) calls a [key resolver](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/2dadventurelogic.s#L1302-L1328) which already searches for the actor. The [next call](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/2dadventurelogic.s#L1139-L1145) searches again. Each [linear scan](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/2dadventurelogic.s#L359-L401) checks up to 24 records. For the starting layout, successful matches at positions 1 and 6–12 imply 64 redundant key comparisons per synchronization. Return the validated pointer locally. Avoid retaining it across despawns or party changes. No timing gain was isolated for this edit.

## What to leave alone for now

* [Map visibility](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/src/CModel.cpp#L35-L63) went from 720 cache hits while idle to 720 tests while walking. The [hardware box test can poll for a result](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/overlay16/cmodel.s#L453-L520). Replaying the recorded cache entries before each refresh converted all 720 tests to hits, with matching screen checksums, yet mean time went from **9.59 to 9.65 ms**. These three slots stayed visible. There is no evidence for relaxing the camera comparison here. Different maps and [object draws](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/3dgamemapobject.s#L1032-L1075) need separate counts.
* The [shared elapsed-time counter](https://github.com/manta89640/ie3ogres/blob/bffef46aaf4c1a40d7494bcb261b17dfd7966103/asm/gamemain.s#L818-L825) produced four 1-then-3 pairs in the release walk while the local gate stayed regular. The screen kept changing every two refreshes. Avoid clamping the delta or changing the global wait until a hardware trace links that behavior to uneven movement.

## Reproduction and hardware acceptance

Run from the repository root with the local [melonDS wrapper](../../tools/mods/ingame_capture.py#L14-L33), matching ROM, link map and packed headers. The tool uses the [normal prologue](../../tools/mods/test_story_chapters.py#L90-L112), waits 120 refreshes, then restores that state for each run. The map is Future Street (`mr88b41`). The straight route holds Down for 560 refreshes. The detour uses Down 420, Left 160, Down 420. They overlap and reach the same event. This is one map and one seeded starting state.

```sh
make
.venv/bin/python tools/mods/overworld_profile.py /tmp/field.csv --experiments
```

Omit `--experiments` for the ordinary routes. On the optimized ROM the tool compares eager sprite copies in place of the three short-read experiments. The original diagnostic path substitutions require the pre-change build at `3b8485de7`. The optional comparisons modify only emulator RAM. The [CSV excerpt](overworld-event.csv) includes both approaches around the trigger and the three timed size tests. Read `ticks` only when `frames` advances. For example, the large intervals in the straight approach complete on frames 257 and 261. C, B and P denote full byte matches to fac, fab and ppu respectively. A dash denotes a null pointer. The visibility mask uses bits 0–2 for valid, visible cache entries in map slots 1–3. Columns for rendering counters are cumulative since route start. The first video sample after restoring state varied even on identical inputs and was excluded from visual comparisons.

The release ROM SHA-1 was `1a1d649b56aa8f12f21e150a0f24cb5d2c24abf9`. A separate local build with the hissatsu debug option enabled and its viewer inactive supplied timings (`2fdc6e0f642145bae48ba2a235ca69d163236eda`). The two builds had different animation deltas and upload counts. All experimental comparisons use a control from the same build.

To reproduce the optional `--timed` pass, use a temporary zero-initialized global `u32 gVisualProbe[4]` in C3DDevice.cpp. Leave word 0 zero. Store the low word of `OS_GetTick()` in word 1 on reset entry. Immediately after the geometry flush in finishFrame, store the unsigned elapsed ticks in word 2 and `gRenderStats.frames` in word 3. Count the first completed sample for each new frame number. Divide by 523.65625 ticks per millisecond and use nearest-rank p95. The local SDK defines the system clock as 33,514,000 Hz in `nitro/hw/common/armArch.h` and the tick divisor as 64 in `nitro/os/common/tick.h`. Release rows have zero timing values. This interval excludes swap acceptance, the wait and post-wait work. The committed files contain no runtime probes.

**On the affected device**, record model, storage medium, build, save, exact route and party. Repeat cold and warm approaches and a sustained walk through a crowded map without dialogue. Log VBlank counts, scanline at swap, frame number, loader function, per-file start/end ticks, heap headroom and upload queue depth to a RAM ring buffer. Dump it after play. Use a visible frame marker and high-speed video to check presentation independently of update cadence.

Test portrait residency first, then sprite visibility separately. Require fewer late updates, no displaced stall at map entry, correct first-frame portraits and returning NPCs, unchanged script outcomes, and stable memory after repeated talk, cancel, map change, save reload and match return. If the hardware drops occur with the loader idle, prioritize timing character synchronization, map objects, sprite drawing and VBlank uploads on that route.
