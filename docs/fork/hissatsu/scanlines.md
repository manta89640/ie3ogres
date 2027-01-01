# Horizontal cutoffs during custom moves

The strongest explanation for the hardware report is line-buffer underflow. The Crest stacked a full-screen glow, two ray sheets, several expanding rings and a crossed trail at release. Seven Seed Burn drew both sides of six fire jets and two cones behind the impact rings. Even a mostly transparent square can span an entire row of pixels. In both cases, the worst overlap occurred well below the polygon-list limit.

The Crest now hands the flash off to one shield ring and lets a narrower trail open up during flight. Seven Seed Burn draws one side of each jet and cone, shortens the overlap of the shockwaves and clears the flames sooner when the ball breaks through. The actors, ball tracks, cameras, scripts and audio are unchanged.

## Measurements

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

Use the [viewer build](../hissatsu-debug.md) and its matching link map. The test uses the local Apple Silicon ndscore checkout from the viewer tools, including its shim source and melonDS bcore static libraries. It compiles the probe into a temporary library. The default suite covers the eight cases above. For another move, supply command, field, outcome, variant and side in that order.

```sh
.venv/bin/python tools/mods/test_hissatsu_scanlines.py
.venv/bin/python tools/mods/test_hissatsu_scanlines.py --case 259 3 0 0 1 --case 162 3 2 0 1
```

On hardware, play commands 466 and 469 to completion and check the row below DONE. Compare the same stadium, kits, players, side and outcome across builds. A nonzero LINE UNDER count confirms the graphics unit signalled underflow during that run. LIST OVER tracks polygon or vertex memory exhaustion separately. Both counters count observed flags, which can combine multiple events. A clean emulator run alone cannot establish a hardware fix.
