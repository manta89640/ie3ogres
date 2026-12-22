# English club route artwork

Run `.venv/bin/python tools/mods/english_clubs.py` for fixtures and rosters, then
`.venv/bin/python tools/mods/english_kits.py` for the graphics. Run `make` on
`custom-moves` and `.venv/bin/python tools/mods/test_english_clubs.py` to check the packed assets.

The six team-name sheets reuse indexed lettering from other teams. The two
smallest Liverpool labels take their dakuten from Great Valley’s グ and its
menu ヴ so that both strokes stay separate at native resolution.

Each crest comes directly from the club artwork below. The converter samples
each size separately, reserves the club colours and fits the remaining shades
to the DS palette. Match badges have 15 visible colours and nameplates have 11.

Each entry in `PORTRAITS` in `english_kits.py` selects two original IE3 shirt
illustrations for the outfield players and keeper. The four palettes cover
home, home keeper, away and away keeper. Match each colour to its role in
the source illustration, including seams, collar shadows and shoulder highlights.
Run `.venv/bin/python tools/mods/southampton_kit.py` for Southampton's separate
kit. The club and Southampton tests check that all 11 shirt shades remain
distinct after conversion to BGR555.

| Club | Crest source | 2025–26 kit references |
| --- | --- | --- |
| Eastleigh | [Crest](https://upload.wikimedia.org/wikipedia/en/5/5c/Eastleigh_FC_crest.svg) | [Home](https://eastleighfc.com/2025/07/eastleigh-fc-launch-2025-26-home-kit/) and [away](https://eastleighfc.com/2025/07/eastleigh-fc-launch-2025-26-away-kit/) |
| Portsmouth | [Crest](https://upload.wikimedia.org/wikipedia/en/3/38/Portsmouth_FC_logo.svg) | [Away](https://justsport-group.com/2025/07/31/white-on-the-road-for-pompey-in-25-26/) |
| Fulham | [Crest](https://upload.wikimedia.org/wikipedia/en/e/eb/Fulham_FC_%28shield%29.svg) | [Away](https://www.youtube.com/watch?v=2KdtouJ9ois) |
| Liverpool | [Crest](https://upload.wikimedia.org/wikipedia/en/0/0c/Liverpool_FC.svg) | [Home and away](https://news.adidas.com/football/adidas-and-liverpool-fc-launch-new-home-and-away-jerseys-for-the-2025-26-season/s/0b9b8bc0-4612-43d1-a9bf-06c874de3b40) |
| Arsenal | [Crest](https://upload.wikimedia.org/wikipedia/en/5/53/Arsenal_FC.svg) | [Away](https://www.arsenal.com/feature/learn-about-the-inspiration-for-our-2526-away-kit-aZYI63i5lL1g) |
| Manchester City | [Crest](https://upload.wikimedia.org/wikipedia/en/e/eb/Manchester_City_FC_badge.svg) | [Home](https://www.about.puma.com/en/newsroom/product-and-brand-news/2025/13-05-2025-puma-manchester-city-bring-sash-home-2526-home-kit) |
| Southampton | [Crest](https://res.cloudinary.com/southampton/image/upload/v1/Club%20Logos/SFC_NO_WHITE_LINE_fngu7t.png) | Existing player kit 565 |
