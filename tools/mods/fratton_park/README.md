# Fratton Park

The Portsmouth fixture on the English clubs route uses match 707 and field 152. In Hissatsu Debug, step left three times from stadium 3 to preview the 3D stage. The overhead match uses `mf99g12` and 3D scenes use `mv99g12`.

The [ground guide photographs](https://tothe92.co.uk/groundguide/portsmouth.html) and [panoramas](https://www.doof92.co.uk/grounds/portsmouth) informed the four different stand profiles in `tools/mods/fratton_park.py`. The Fratton End faces the Milton End screen. The North Stand has two tiers and the South Stand has the clock gable, press box and dugouts.

The [South Stand plans, pages 35–36](https://portsmouth.moderngov.co.uk/documents/g4243/Public%20reports%20pack%2017th-Jul-2019%2013.00%20Planning%20Committee.pdf?T=10#page=35) give a 20.8 m gantry rising 6.7 m above the eaves, with four light columns on each side. The model approximates these measurements at two field units per metre.

Edit the 16-colour indexed PNGs at their current size. The opaque `terrace` sheet covers the sloped stands. The upright `supporters` panels use transparent index zero around the front rows and flags. The `bench` sheet shows substitutes and staff. Each half of `honours` occupies one panel beside the Fratton End sign, with Jimmy Dickinson on the left and the crest on the right. The overhead pitch uses `dugouts`. The shared builder in `tools/mods/stadium.py` keeps the original pitch markings, lamps, sky and goal nodes.

The Milton End `screen` uses a perspective-corrected crop of [Derby County’s photograph of the board at Fratton Park](https://www.dcfc.co.uk/news/2026/02/fixture-news-portsmouth-away-clash-selected-for-live-broadcast). It keeps the badge and blue LED background inside the central 17:8 area of the display.

From the project root, rebuild and verify with

```sh
.venv/bin/python tools/mods/fratton_park.py
make
.venv/bin/python tools/mods/test_fratton_park.py
```
