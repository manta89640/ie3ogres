# Daybreak Stadium · 夜明けスタジアム

Hold **L + R** through the transition into a single-player match. Release the buttons when the pitch appears. The shortcut applies to that load only. Scheduled grounds, saves and multiplayer stay unchanged.

To preview a move here, open Hissatsu Debug with **L + R + Select** at the title screen. Step left once from stadium 3 to reach field **154**. The overhead model is `mf99g14` and the 3D model is `mv99g14`.

## Art and model

The reference is the [cover of 2814’s Birth of a New Day](https://en.wikipedia.org/wiki/Birth_of_a_New_Day). The goal view frames a street between the projecting title boards, with a six-light beacon on the stepped tower. The cables, roof parapet, buildings and sign boxes have separate depths. The far city is an original generated panorama indexed to 16 colours. The rain flecks are a static cutout layer. The title panels use A3I5 texels for translucent scanlines and offset cyan and magenta lettering. A5I3 gradients soften the light around the signs and place broken reflections across the pitch. The reflections are fixed to the ground. The engine can hide the skyline and goals independently during special moves.

The pitch markings, posts, nets and floodlights come from the game. The front row and overhead benches use the Wembley pixel layouts with night palettes. Both the turf palette and the vertex lighting change for the overhead camera.

Edit the indexed PNGs here and the mesh in `tools/mods/daybreak.py`. Keep index zero transparent on the crowd, beacon and rain. The two title signs map palette indices to opacity in `hologram`. The 3D skyline and pitch use the night palettes in `stage_textures`. Rebuild from the project root with

```sh
.venv/bin/python tools/mods/daybreak.py
make
.venv/bin/python tools/mods/test_daybreak.py
```
