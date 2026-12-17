# IE3 data editor

A local web editor for players, hissatsu (special moves), teams and hissatsu animation clip tables.
It reads and writes the repo's editable files in place. The pages are plain HTML/JS and the backend
is Python's standard library.

```sh
python3 tools/editor/serve.py            # opens http://127.0.0.1:8642/
python3 tools/editor/serve.py --port 9000 --no-browser
python3 tools/editor/selftest.py         # round-trip and edit checks
```

## What it edits

**Players.** Search and filter by element, position and gender. Every field is editable:

- the names and the description, with Shift-JIS checks;
- school, appearance, position, trait and element;
- GP, TP and the 7 stats at Lv1 and Lv99 with their curves;
- AI rates;
- the 4 learned hissatsu, with level and start grade.

Files: `unitbase.json`, `unitstat.json` (re-encrypted on save), `uschool.json`, `unitno.json` and
`unitbase.str.json`.

- **Add** fills the first free row with a new unitNo (max + 1), so existing rows don't move.
- **Delete** turns the row into a free slot at the end. It clears roster and captain references, and lists every reference before it does.
- **Changing a unitNo** updates the team rosters too.

**Hissatsu.** All 512 slots: category, element, TP/GP cost, power, growth, flags, partner
conditions, use condition, act script code, name and description (`command.json`,
`command.str.json`). The page also shows which players learn the move and which other moves or
conditions name it.

- The game caps IDs at 512, so **Add** takes a free slot.
- **Delete** resets the slot and clears learn slots that point to it.

**Teams.** Header fields (formation, kit, captain, equipment, AI corrections), the 32-entry roster and
the 8 hissatsu tactics (`team.json`, built into `team.pkb`/`team.pkh`).

- In the roster you can add or remove players, and set the slot, shirt number, level offset and hissatsu AI mode.
- **Add** and **Duplicate** create a new team code. **Delete** lists the `games.json` and `TournamentTeam*.dat` references first.

**Animation.** Pick a hissatsu to see the archives of its act script (`actCode`):

- the camera rig, effects, ball and player motions, shown as a timeline of their CTB clips;
- drag a clip to move it, drag an edge to resize it, or edit the name, start, end and speed exactly;
- add or delete clips; **Save clip tables** writes the `.ctb` files;
- a camera preview decodes the rig's NSBCA (eye and look-at paths) and plays the clips;
- the act script that sequences the clips is listed read-only.

The formats are described in `docs/fork/hissatsu-animation.md` and `docs/fork/game-data.md`.

## Saving and building

- **Save** validates the whole model: ranges, enums, unique unitNo and team codes, Shift-JIS byte limits, roster rules, the 512-command cap and the row limits.
- Save rewrites only the files whose content changed, in exactly the format the converters write. Saving without edits leaves every file byte-identical, and `make` still reports `Ok: 3 / Fail: 0`.
- String tables are re-laid out on save, and every slot reference (`descriptionIdx`, `nameStrIdx`, `descStrIdx`) is renumbered.
- **Build ROM** (or `make mod`) builds `build/ie3ogre.jp.nds` without the ROM and filesystem checksum tests. It only checks that the code (SBIN) still matches. A modded ROM is expected to differ.
- Don't commit edited data JSON unless you mean to ship the mod.

## Limits

- Act scripts (`act.pkb`) are read-only, so renamed clips must keep the names the script plays.
- The camera preview draws the camera path and a ground grid, not the effect or player models.
- References inside scripts and other binary tables (`ScoutData.dat`, `usearch.dat`, save data) are not scanned or updated. New players are not added to the `usearch.dat` search index.
- Moving player rows (deleting, or renumbering a unitNo across others) shifts per-row flags in existing save files.
