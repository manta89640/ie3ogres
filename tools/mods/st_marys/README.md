# St Mary’s

Field 151 uses `mf99g11` for the overhead match and `mv99g11` for 3D scenes. The two England games on the Shroud route are matches 703 and 704. In Hissatsu Debug, step left from stadium 3 to reach 151.

Edit the stand profiles in `tools/mods/st_marys.py` and the indexed PNGs here. Keep the original sheet dimensions and 16-colour palettes. In `northam`, `chapel` and `terrace`, index zero reveals the FFI spectators. The other colours also set the spectators’ palette. In the roof trusses, index zero reveals the sky.

The [ground guide photos](https://tothe92.co.uk/groundguide/southampton.html) informed the seat patterns, Itchen boxes and suspended screens. The model uses IE3’s pitch coordinates and goal and sky nodes. The pitch stripes darken alternating blocks of the original grass palette.

From the project root, rebuild and verify with

```sh
.venv/bin/python tools/mods/st_marys.py
make
.venv/bin/python tools/mods/test_st_marys.py
```
