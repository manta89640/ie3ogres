# Daybreak Stadium · 夜明けスタジアム

Daybreak is Shroud Academy’s home stadium. The Shroud route matches (702 and 705) and the Chapter 8 challenge (712) use it automatically.

To play another single-player match here, hold **L + R** through the transition and release the buttons when the pitch appears. The shortcut applies to that load only. Scheduled grounds, saves and multiplayer stay unchanged.

To preview a move here, open Hissatsu Debug with **L + R + Select** at the title screen. Step left once from stadium 3 to reach field **154**. The overhead model is `mf99g14` and the 3D model is `mv99g14`.

## Art and model

The reference is the [cover of 2814’s Birth of a New Day](https://en.wikipedia.org/wiki/Birth_of_a_New_Day). The goal view frames a street between the projecting title boards, with a six-light beacon on the stepped tower. The roof parapet, buildings and sign boxes have separate depths. The far city is an original generated panorama indexed to 16 colours. The title panels use A3I5 texels for translucent scanlines and offset cyan and magenta lettering. A5I3 gradients soften the light around the signs and place faint reflections on the concrete outside the touchlines and goal lines. The engine can hide the skyline and goals independently during special moves.

`src/Daybreak.cpp` draws three layers of rain on both Daybreak models. Closer drops travel faster and have longer, brighter trails. The overhead view uses shorter streaks to keep the ball and players visible. Drops use the render frame counter to vary their entry points without using the match RNG. In close-ups, the reflections ripple with separate wave phases for each patch and the vertical and horizontal signs dip briefly on different cycles.

The pitch markings, posts, nets and floodlights come from the game. The front row and overhead benches use the Wembley pixel layouts with night palettes. Both the turf palette and the vertex lighting change for the overhead camera.

Edit the indexed PNGs here and the mesh in `tools/mods/daybreak.py`. Keep index zero transparent on the crowd and beacon. The two title signs map palette indices to opacity in `hologram`. The 3D skyline and pitch use the night palettes in `stage_textures`. Rebuild from the project root with

```sh
.venv/bin/python tools/mods/daybreak.py
make
.venv/bin/python tools/mods/test_daybreak.py
```

With the same ndscore setup as Hissatsu Debug, run `.venv/bin/python tools/mods/test_daybreak_motion.py` to check reflections and holograms during Grand Fire. Run `.venv/bin/python tools/mods/test_daybreak_match.py` to check rainfall on the overhead pitch in the opening match.
