# St Mary’s

Field 151 uses `mf99g11` for the overhead match and `mv99g11` for 3D scenes. Eastleigh (706), Fulham (708) and Liverpool (709) play here on the English club route. In Hissatsu Debug, step left three times from stadium 3 to reach 151.

Edit the stand profiles in `tools/mods/st_marys.py` and the 16-colour indexed PNGs here. The opaque `terrace` sheet covers the seating bowl, including the Northam and Chapel ends. The matchday crowd hides the seat lettering. The upright `supporters` panels stand behind the front rail and leave a gap for the Itchen dugouts. Index zero is transparent around the flags, scarves and heads. The `bench` sheet shows substitutes and staff.

The [ground guide photos](https://tothe92.co.uk/groundguide/southampton.html) informed the seat patterns, Itchen boxes and suspended screens. The [Chapel Stand view](https://commons.wikimedia.org/wiki/File:St_Mary%27s_Stadium_interior_2022.jpg) shows the roof lighting. The [club gallery](https://www.southamptonfc.com/en/news/gallery/gallery-new-look-st-marys) documents the Northam safe standing area. Both cameras use the original IE3 grass and markings. Only the dugout sheet changes in the overhead view.

The two `screen` faces use a perspective-corrected crop of [Mike Hewitt’s photograph for Getty Images, published by Saints Marching](https://saintsmarching.com/2017/06/16/fan-reaction-southamptons-new-kits-revealed/). Both crests and the welcome message are part of the photograph. The 128 × 64 texture maps to a 3:1 housing.

From the project root, rebuild and verify with

```sh
.venv/bin/python tools/mods/st_marys.py
make
.venv/bin/python tools/mods/test_st_marys.py
```
