# St Mary’s

Field 151 uses `mf99g11` for the overhead match and `mv99g11` for 3D scenes. Eastleigh (706), Fulham (708) and Liverpool (709) play here on the English club route. In Hissatsu Debug, step left three times from stadium 3 to reach 151.

Edit the stand profiles in `tools/mods/st_marys.py` and the indexed PNGs here. Keep the original sheet dimensions and 16-colour palettes. In `terrace`, index zero takes the FFI spectators and recolours them with the sheet palette. Keep the gaps around the white seats in `northam` and `chapel` transparent so the crowd and stairways continue behind both inscriptions. The roof trusses and railings use the same transparency index. The portals, screen housings, dugouts and roof walkways have separate faces.

The [ground guide photos](https://tothe92.co.uk/groundguide/southampton.html) informed the seat patterns, Itchen boxes and suspended screens. The [Chapel Stand view](https://commons.wikimedia.org/wiki/File:St_Mary%27s_Stadium_interior_2022.jpg) shows the roof lighting. The [club gallery](https://www.southamptonfc.com/en/news/gallery/gallery-new-look-st-marys) documents the Northam safe standing area. Both cameras use the original IE3 grass and markings. Only the dugout sheet changes in the overhead view.

From the project root, rebuild and verify with

```sh
.venv/bin/python tools/mods/st_marys.py
make
.venv/bin/python tools/mods/test_st_marys.py
```
