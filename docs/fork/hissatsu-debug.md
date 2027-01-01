# Hissatsu Debug Tester

A lightweight in-game debug menu for testing any hissatsu animation (including variants, evolution
grades, shoot-block/chain/catch outcomes, arbitrary player sets, uniforms, and stadiums) directly
from the Title Screen / Main Menu without needing a save file or match setup.

## Local test builds

The playable ROM excludes the viewer by default. To record moves locally, uncomment
the following line in [`include/HissatsuDebugConfig.hpp`](../../include/HissatsuDebugConfig.hpp)
and run `make`.

```cpp
// #define ENABLE_HISSATSU_DEBUG 1
```

After recording, comment the line out again and rebuild. This removes the viewer,
the title shortcut and the match hooks from the ROM.

## Accessing the Menu

On the **Title Screen** or **Main Menu** (`GAME_MODE_TITLE`), press:

- **`L + R + SELECT`** (configurable via `HISSATSU_DEBUG_COMBO` in `include/HissatsuDebugConfig.hpp`)

## Controls

| Input | Action |
|---|---|
| `UP` / `DOWN` | Select row |
| `LEFT` / `RIGHT` | Change value by `-1` / `+1` (auto-skips invalid IDs) |
| `L` / `R` | Fast step by `-10` / `+10` |
| Hold `B` + `L` / `R` | Fast step by `-100` / `+100` |
| `X` | Toggle `BASE` / `ALT` (`actCodeAlt`) variant |
| `Y` | Toggle `AUTO` (from `CMD ID`) / `RAW ACT` override |
| `A` or `START` | Load stadium & players and play the cutscene |
| `B` or `START` (while playing) | Abort cutscene early and return to menu |
| `SELECT` (in menu) | Exit back to Title Screen |

After playback the row below DONE shows two counts for that run. **LINE UNDER** means
the 3D renderer ran out of buffered scanlines. **LIST OVER** means polygon or vertex
memory overflowed. For a hardware comparison and the emulator load test, see
[Horizontal cutoffs during custom moves](hissatsu/scanlines.md).

## Menu Parameters

- **`CMD`**: `command.json` index (`0..511`), showing category (`DRB`/`BLK`/`SHT`/`GK`), player count, and `SB`/`SC` flags.
- **`ACT`**: Resolved act script code (`actNNNNNN`), or a direct raw override in `[RAW]` mode (for testing variants `+1..+9`, tactics `40xxxx`, or brand-new acts).
- **`VARIANT`**: `0 BASE`, `1 ALT` (`actCodeAlt`), or `2..10` (`BASE+1`..`BASE+9`).
- **`OUTCOME`**: Sets `ShootRecord::chainStep` (`op_400d`), `EncountRecord::resultType` (`op_4013/4014`), and `AntiShootRecord::resultType` (`op_4119`) together:
  - `0` for goal or attacker win
  - `1` for punch or defender win
  - `2` for catch or defender win
  - For a BLK move's shoot-block alternate, Left and Right toggle between `1 POWER DOWN` and `2 FULL BLOCK`. These scripts need a result banner, so a requested `0` plays as `1` even with RAW ACT or autoplay. Switching back to BASE restores the original selection unless you changed it.
- **`GRADE`**: Evolution tier (`0..4`, sets move use count `0/20/40/70/99` for scripts checking `op_40e9`).
- **`SIDE`**: `1` (Home) or `2` (Away, flips stage direction on `op_4003 == 2`).
- **`PRESET`**: Quick player & uniform presets (`RAIMON`, `IJ TRIO`, `BODY M/L/S`, `FUBUKI/KAZ`, `OGRE`, `ZEUS/APH`).
- **`L1 CAST` / `L2 P1` / `L3 P2` / `DF/GK`**: Any valid `unitNo` (`1..4095`), showing body type `(M)`/`(L)`/`(S)`. `L1` is always the move caster (shooter, dribbler, blocker, or goalkeeper).
- **`WEAR H` / `WEAR A`**: Home and away team uniform `wearNo`.
- **`STADIUM`**: Any `fieldinf.dat` field ID (`3..154`), showing the loaded 3D stage model name (e.g. `mv03g01`). Field 151 (`mv99g11`) is St Mary’s, used for Eastleigh, Fulham and Liverpool. Field 152 (`mv99g12`) is Fratton Park, used for Portsmouth on the English clubs route. Field 153 (`mv99g13`) is Wembley for Arsenal, Manchester City and England on the English Clubs route. Field 154 (`mv99g14`) is [Daybreak](../../tools/mods/daybreak/README.md), home to Shroud Academy on the Extreme route (705) and in Chapter 8 (712).

## Agent / Automated Testing Workflow

Agents adding or iterating on new hissatsus have two fast paths:

### 1. One-Command Headless Recording (No Recompile Needed to Switch Params)

```bash
.venv/bin/python tools/mods/test_hissatsu_debug.py out.mp4 \
    --cmd 466 --variant 1 --outcome 1 \
    --caster 10 --partner1 3 --partner2 5 --defender 1 \
    --stadium 23 --snaps /tmp/snaps
```

`tools/mods/test_hissatsu_debug.py` scans ARM9 RAM for `gHissatsuDebugConfig` (magic `"HDBG"`,
`0x47424448`), writes all parameters + `autoPlay = 1`, waits for `statusCode == 2` (playing), and
records audio + video until the cutscene finishes (`statusCode == 0`), then captures a 2-second
audio tail. Stereo audio is centered to dual-mono so panned effects are audible in both channels.

The viewer adds a second opponent for Heaven’s Time (210) and Stop & Delay (465).
`--defender` selects the first opponent.

Run `.venv/bin/python tools/mods/field_moves.py` to regenerate Full Metal Punch (448),
Zeal Rocket (449), Brain Force (450), Stop & Delay (465), Zeal Shadow (476) and
The Trident (504). After `make`, run `.venv/bin/python tools/mods/test_field_moves.py`
to check the manuals, motion clips, ball contact and gauntlet alignment.

### 2. Compile-Time Defaults

Edit the `HISSATSU_DEBUG_DEFAULT_*` macros in `include/HissatsuDebugConfig.hpp` (including
`HISSATSU_DEBUG_DEFAULT_AUTO_PLAY 1` to auto-launch immediately upon opening the menu).
