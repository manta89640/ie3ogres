# Horizontal cutoffs during custom moves

The strongest explanation for the hardware report is line-buffer underflow. Each stadium adds different polygons behind the same move. Large effects can exhaust the DS renderer’s lead over the display, even where most of a texture is transparent. A dropped row can therefore depend on the camera, side and stadium. Only a console can confirm the cause of a particular visible dropout.

## Roster sweep

The [per-command results](scanlines.csv) cover all 40 custom commands. The before and after columns compare the same 108 replays on field 3 at home and 154 away. The baseline already includes the earlier fixes to The Crest and Seven Seed Burn. It omits Penguin Glide’s second script, which the wider suite includes. The side numbers are 1 for home and 2 for away.

| Coverage | Runs | Peak estimated lines | Samples over 48 | Polygon-list flags |
|---|---:|---:|---:|---:|
| Two fields before | 108 | 299.31 | 2,323 / 40,986 | 85 |
| Same cases after | 108 | 43.45 | 0 / 40,986 | 0 |
| All commands after, 12 field and side pairs | 660 | 44.18 | 0 / 250,974 | 0 |
| Dark Legacy at home before, all 145 modeled fields | 145 | 164.82 | 11,940 / 53,360 | 0 |
| Dark Legacy at home after, same fields | 145 | 38.82 | 0 / 53,360 | 0 |

The wider suite plays 50 ACT scripts and five extra keeper outcomes at each field and side. Five home cases overlap the Dark Legacy sweep. Together they cover 800 distinct replays and 302,494 camera-active samples with no observed render error flags. The viewer uses the default cast, kits and base grade. These tests do not cover every player, grade, side and stadium combination.

On field 3, Dark Legacy peaked at 164.82 lines during the beam at sample 267. Drawing only the outward faces of the beam shells, tightening the rings and muzzle flash and dropping one overlapping helix brought that peak down to 34.44. Field 59 at home had the highest remaining Dark Legacy peak. Gehenna’s overlapping column, rings and flashes accounted for the largest original backlog. Separately, Death Bloom, Twin Raion, Genjuu Storm and Chainmail triggered polygon-list overflow flags. A low scanline estimate alone would have missed Chainmail.

Field 39 was an outlier even with lighter effects. Its cherry trees had two overlapping, double-sided blossom shells. The move stadium model `mv91g01` now keeps the outer blossoms and culls their back faces. Removing the inner skirts and caps saves 320 vertices and 160 polygons. The foliage is thinner in close-ups for any move using this model. With the same updated Twin Raion effects on the away side, changing only the trees took the peak from 92.26 to 44.18 lines and cleared 14 polygon-list flags.

## Authoring

The [effect rules](../../../tools/mods/hissatsu_fill.py) run once when the generators write new effect packs. They shrink selected local geometry, choose the visible side by winding, and shorten faint overlaps while retaining peak opacity. An omitted layer has zero alpha throughout. The generators for Chainmail and Genjuu Storm also use fewer polygons on small links, the guardian and waves. No ACT timing, camera, sound or gameplay edits are required. Normal builds pack the committed assets directly. Applying the rules again to already processed geometry would shrink it twice.

## Earlier fixes

The Crest stacked a full-screen glow, two ray sheets, several expanding rings and a crossed trail at release. Seven Seed Burn drew both sides of six fire jets and two cones behind the impact rings. Even a mostly transparent square can span an entire row of pixels. In both cases, the worst overlap occurred well below the polygon-list limit.

The Crest now hands the flash off to one shield ring and lets a narrower trail open up during flight. Seven Seed Burn draws one side of each jet and cone, shortens the overlap of the shockwaves and clears the flames sooner when the ball breaks through. The actors, ball tracks, cameras, scripts and audio are unchanged.

## Measurement method and earlier results

The [probe](../../../tools/mods/hissatsu_scanlines.cpp) reads the clipped polygons presented to melonDS's software renderer. For each display row it intersects each nondegenerate polygon at the row midpoint and rounds its horizontal span to the nearest pixel, with a minimum of one. It charges eight cycles per intersecting polygon plus one per pixel, then subtracts the available 2,126 cycles. Surplus time pays down earlier work, down to zero. Dividing the peak outstanding cycles by 2,126 expresses the backlog in scanlines. See the [DS hardware presentation, slides 14–15](https://twlsdk.randommeaninglesscharacters.com/download/DeveloperConference/Nintendo_DS_Developer_Conference_2004/1_Hardware.pdf#page=14) and [the 48-line cache description](https://ndsdoc.gbadev.net/3d_rendering_engine.html).

These estimates screen for risk. Edge rounding, thin polygons and exact raster timing can differ on a console. Values above 48 describe work that would exceed the buffer. They do not count missing rows. A sample is a camera-active refresh, so a held image can contribute more than once.

| Move | Field and side | Peak lines before | Peak lines after | Samples over 48 before | After |
|---|---|---:|---:|---:|---:|
| The Crest | 3 home | 155.7 | 33.5 | 26/244 | 0 |
| The Crest, power down | 3 home | 158.6 | 33.5 | 26/244 | 0 |
| The Crest | 154 away | 142.4 | 36.5 | 36/244 | 0 |
| The Crest, full block | 154 away | 144.0 | 37.1 | 36/244 | 0 |
| Seven Seed Burn, catch | 3 home | 104.5 | 41.3 | 74/540 | 0 |
| Seven Seed Burn, goal | 3 home | 104.5 | 33.7 | 34/512 | 0 |
| Seven Seed Burn, catch | 154 away | 95.3 | 33.5 | 40/540 | 0 |
| Seven Seed Burn, goal | 154 away | 95.3 | 30.1 | 26/512 | 0 |

The eight before and after runs had no observed list or stack overflows. On field 3 the original peaks occurred near refresh 117 for The Crest and 393 for Seven Seed Burn, counting from zero at camera activation. Two stock comparisons on field 3 peaked at 16.7 lines for Grand Fire and 44.8 for God Hand.

## Reproduction

Use the [viewer build](../hissatsu-debug.md) and its matching link map. The test uses the local Apple Silicon ndscore checkout from the viewer tools, including its shim source and melonDS bcore static libraries. It compiles the probe into a temporary library. The default suite finds custom commands and their alternate ACT files automatically. The test fails on incomplete playback, any sample over the selected limit or an increase in the line, polygon-list or matrix-stack counters. The optional case arguments are command, field, outcome, variant and side in that order.

```sh
.venv/bin/python tools/mods/test_hissatsu_fill.py
.venv/bin/python tools/mods/test_hissatsu_scanlines.py
.venv/bin/python tools/mods/test_hissatsu_scanlines.py --all-fields 470
.venv/bin/python tools/mods/test_hissatsu_scanlines.py --stadium 39 1 --stadium 39 2
.venv/bin/python tools/mods/test_hissatsu_scanlines.py --case 470 59 0 0 1 --case 486 39 0 0 2 --limit 45
```

Use `--build` to select a separate viewer directory containing the ROM and link map. The all-fields sweep skips IDs 24, 31, 32, 51 and 53–55 because their field records lack a corresponding 3D stadium model.

## Console check

Use the playable ROM and repeat Dark Legacy on fields 3 and 59 at home, Twin Raion on 39 away and Death Bloom on 59 away. Keep players, kits, grade, outcome and side fixed across builds. Check the beam release, the lions’ return and the flower impact for missing rows. With a debugger, compare `gRenderStats.lineUnderflows`, `listOverflows` and `stackOverflows` immediately before and after each move. Multiple events may share a flag. A clean emulator run alone cannot establish a hardware fix.
