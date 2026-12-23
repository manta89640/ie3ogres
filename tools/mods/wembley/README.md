# Wembley Stadium

Field 153 hosts both England matches (703 and 704) on the Shroud route, plus Arsenal (710) and Manchester City (711) on the English club route. In Hissatsu Debug, step left twice from stadium 3. The match uses `mf99g13` and the cutscenes use `mv99g13`.

The [StadiumDB panoramas](https://stadiumdb.com/stadiums/eng/wembley_national_stadium) informed the three seating tiers, narrow hospitality level, continuous lower crowd and inset end screens. The [ground guide](https://footballgroundguide.com/leagues/england/wembley-stadium-london.html) places the tunnel and Royal Box on the north touchline. The [Wembley arch](https://wembleystadium.com/about/stadium-facts-and-features) rises about 133 m above the ground. The model uses two field units per metre and simplifies the lattice into two intersecting faces and a fan of roof stays. The arch is visible from upward camera angles.

Edit the stand profiles in `tools/mods/wembley.py` and the 16-colour indexed PNGs in this directory. All three tiers use the opaque `terrace` crowd. The upright front rows use `supporters`, with transparent index zero around heads, scarves and England flags. The `bench` sheet shows seated groups. The overhead model changes the dugouts while retaining the stock pitch texture, markings and palette.

The two `screen` faces use a perspective-corrected crop of [The FA’s photograph of Wembley at dusk](https://www.thefa.com/news/2020/mar/13/fa-premier-league-efl-statement-football-suspended-130320). The 128 × 64 texture maps to a 54:19 housing. The white background is dimmed to reduce glare in play.

From the project root, rebuild and verify with

```sh
.venv/bin/python tools/mods/wembley.py
make
.venv/bin/python tools/mods/test_wembley.py
.venv/bin/python tools/mods/test_english_clubs.py
```
