# Event and match scripts

Story events, matches, map scripts and the help screens are SSD bytecode scripts, the same format as the hissatsu
act scripts (`docs/fork/hissatsu/opcodes.md`). All of them are stored as text in the repo and meson compiles them
back into the original archives byte for byte.

| Source | Built into | Game file name | Contents |
|---|---|---|---|
| `files/data_iz/script/eve/eveNNNNNNNN.eve` | `eve.pkb/pkh` + `evet.pkb/pkh` | `eve%08d.ssd_` | 3618 story/event scripts, their messages inline |
| `files/data_iz/script/mch/mchNNNNNNNN.mch` | `mch.pkb/pkh` + `mcht.pkb/pkh` | `mch%08d.ssd_` | 83 match scripts (in-match cutscenes, dialogue) |
| `files/data_iz/script/act/actNNNNNNNN.act` | `act.pkb/pkh` | `act%06d.ssd_` | hissatsu and match action cutscenes |
| `files/data_iz/script/help/helpNNNNNNNN.help` | `help.pkb/pkh` | `help%06d.ssd_` | 4 help scripts |
| `files/data_iz/script/mr/<map>_mdjd.mr`, `<map>_mbld.mr` | `mr.pkb/pkh` | `<map>.mdjd`, `<map>.mbld` | 714 map scripts (2 per map; hashed-name archive) |

Each directory has a `pack.json` (archive format, compression, one `{"code"|"name", "file"}` line per script).
`tools/editor/actscript/build.py compile` builds an archive; meson runs it with a depfile, so editing a script
rebuilds only its archive (eve takes about 30 s, mostly LZ compression).
`mrobj.pkb/pkh` (map object layouts, named `<map>.mbld`, not SSD) is still a binary.

Map scripts (`mr`) are not run by the script thread: the map loader reads them as lists of `op_40xx` records
(`<map>.mdjd`: models `*.imd`, nodes, lights; `<map>.mbld`: exits such as `op_4027 ..., "mr01i29", ...`, NPC and
object placement). Their opcode numbers overlap the event opcodes but mean something else, so they stay `op_XXXX`.
`SCRIPTINFOMAP.TXT` names each map (`mr07b03.mbld, 雷門中学　正門前`).

## Script codes

The engine loads a script by type and code (`CSceneScriptFileContext::openScript`): it looks the code up in the
archive's `.pkh`, and for events and matches also in the text archive (`evet.pkh`, `mcht.pkh`) under the same code.
`call_external TYPE, CODE, FUNCTION` runs a function of another script: type 1 event, 2 match, 3 act, 4 help.

| Code range | What it is (from the data) |
|---|---|
| `31CC0000` | chapter scripts, `CC` = chapter 01..11, `3112` prologue, `3120`; `INAZUMA.INI` `RPG_SCRIPT_NO=31010000` is what New Game runs; `EVENTINFO.TXT` lists them |
| `32CCnnnn` | story events of chapter `CC` (`3250`/`3251`: extra scenarios) |
| `3300nnnn` | 422 shared events |
| `3502nnnn` | NPC set-up per map (`35020000 + map number`; the chapter script's function 0x2002 runs its 0x2000) |
| `3504nnnn` | map set-up per map (`35040000 + map number`; the chapter script's function 0x2000, "MapSetting") |
| `35xx`, `36xx`, `37xx` | per-map talk/trigger scripts, sub-events, 3700 = 837 shared talk scripts |
| `3401nnnn` | match scripts (`mch`); `34010000` is the default |
| `39xx`, `90xx` | debug (`DEBUG_SCRIPT_LIST.txt` lists debug-menu entries) |

Unclear yet: what selects the `35xx`..`37xx` scripts for a map (map trigger tables, probably the `mr` map scripts
and `files/data_iz/script/*.dat`), and the meaning of the digits inside each range.

## Script text

The syntax is the act script syntax (`tools/editor/actscript/text.py`): one statement per line, `{ }` blocks,
nested calls for expressions, `&` for "don't wait". Function headers and `call_external` show the function number
in hex in event, match, help and map scripts:

```
function 4, 0x2003, 5, 6, 7 {      ; index 4, function number 0x2003, call arguments land in L5..L7
    load_sprite L7, "ie0103"
    op_2000 L3, L4                 ; op_1xxx/op_2xxx call the function with that number in this file
    call_external 1, F2, 0x2000    ; event script F2, function 0x2000
}
```

Opcode names come from `tools/editor/actscript/opcodes.py`; unnamed ones are written `op_XXXX`, and `op_XXXX`
always keeps working after a name is added, so renaming opcodes changes only the text, never the binary. After
adding or changing names run `build.py reformat files/data_iz/script/<dir>/pack.json` for each script directory
to rewrite the sources (it checks the bytes stay the same; comments are not kept). To rename an opcode that
already has a name, put the old name in `opcodes.ALIASES` first. See [game event opcodes](game-event-opcodes.md) for the runtime handlers.

### Messages

Dialogue does not live in the script: the script passes a string `"@OFFSET,SIZE"` that points into the script's
message bank (the `evet`/`mcht` entry with the same code). The text form writes the message inline:

```
show_message @"おまえらが\n{日本代表|にっぽんだいひょう}{候補|こうほ}だな！", "", ""
```

- The text is the game's own string: `\n` is a line break (the two bytes `\` `n`), `\f` and `%s` are kept as
  they are (`%s` is filled in by the opcode, e.g. a player name).
- `{base|ruby}` is furigana. In the bank it is a `%NF` marker (N = characters of `base`) plus one extra entry
  holding the ruby, which the compiler writes for you.
- `@["main text", "ruby", ...]` is the raw form, used for the 43 messages whose ruby entries don't match their
  `%NF` markers; it writes the entries exactly as listed.
- The compiler lays out the bank in the order the messages appear in the instruction stream and fills in the
  offsets, so messages can be added, removed, reordered or lengthened freely. One bank entry holds at most 251
  bytes of Shift-JIS (about 125 full-width characters).
- `show_message` is the dialogue box opcode (41522 uses): the message, then one value per `%s` (e.g. `item_name(L45)`),
  then one empty string `""` per ruby. Keep those `""` in step when you add or remove `{base|ruby}`. The runtime reads the entire group into a 1024-byte buffer. Keep each group within that limit.
- `.text @"..."` adds a message to the bank without referencing it (only `mch34010005`); `.text @[]` keeps an
  empty bank (`eve35010100`).

### Editing an exchange

In `eve32010300.eve`, function `0x2034` takes the unit in local 46 and inserts its nickname into the line.

```
function 53, 0x2034, 46 {
    open_portrait_message 0, 0, 0, -1, 0
    set_text_speed 4
    open_message_window 3, 2, 0, 0, 0, 0
    show_message @"%s\nが{仲間|なかま}になった！", unit_nickname(L46), ""
    close_message
}
```

Use `unit_nickname(unit)` for the short player name and `item_name(item)` for an inventory item.
The unit lookup returns a pointer into the calling thread's single unit buffer. Another nickname lookup
on the same thread overwrites it. Use separate lines for two names unless you have tested the result.
For an item reward, see `eve32010200.eve` and its `item_name(L45)` call.

To add another line, insert another `show_message` before `close_message`. Preserve the original wait
behavior. A trailing `&` lets the next command run while the message is active. For a prompt, see
`show_yes_no_choice` in `eve33003250.eve`. Both choice handlers wait for flag 0x100 to clear.
Use `if first_choice_selected() {` to branch on the first option, as in function `0x200E`'s caller.
Use `switch choice_index() {` for the signed cursor index, as in `eve35070441.eve`.
See [script flow](script-flow.md) for branching and [opcode handlers](game-event-opcodes.md) for the runtime names.
The two speaker selectors and the formatter are still in `scriptSpeakers.s` and `scriptMessageFormat.s` in overlay 16.

### Layout suffixes (byte-exact only)

The original compiler did not always size string entries the same way. These suffixes reproduce its output; leave
them alone, and don't add them to new code:

- `"J12.SAD"[8]`: the string entry has 8 bytes (instead of the usual length + 2 rounded up to 4);
  `""[8, "7d"]` also gives the bytes left after the NUL, in hex.
- `@"..."[tight]`, `[pad]`: entry size of the `@OFFSET,SIZE` reference string ((L + 7) or (L + 9), rounded down
  to 4, instead of (L + 8)); `[zero]`: the bytes after its NUL are zero instead of the leftover message bytes.

## Recipes

Build and check: `ninja -C build files/data_iz/script/eve.pkb` (or `mch.pkb`), then `make` (or `make mod` for a
modded ROM, which skips the ROM/filesystem checksums).

### Change an event's text or flow

1. Find the event: chapter flow starts in `eve/eve31CC0000.eve`; grep the text you saw in game
   (`grep -l "サッカーバトル" files/data_iz/script/eve/*.eve`) or the map name (`mr02b09`).
2. Edit the message in place, or edit statements. Keep `{base|ruby}` for kanji readings.
3. Build. The compiler reports syntax errors with file and line.

### Add a new event

1. Pick an unused code in the right range and create `eve/eveNNNNNNNN.eve`.
2. Add `{"code": NNNNNNNN, "file": "eveNNNNNNNN.eve"}` to `eve/pack.json` (codes sorted; the pack tool sorts the
   `.pkh` anyway). A bank entry is created automatically when the script has messages.
3. Start it from an existing script with `call_external 1, NNNNNNNN, 0x2000` (function number of your
   `function N, 0x2000 { ... }`), or set it up the way existing events are triggered.
4. Open: how map triggers and story flags pick events (the chapter scripts' own functions such as 0x201B set
   the story flag; the map scripts and `files/data_iz/script/*.dat` likely hold triggers), and whether a save
   stores codes that must stay valid.

The New Game mods that patched `eve.pkb` (skip prologue, start at match 1; `tools/mods/skip_prologue.py`, now on
the `custom-moves` branch) become plain edits of `eve/eve31010000.eve`: the start block after
`set &G7, 35080000` calls `op_201b 10010` (story flag) and `set_destination_map "mr88b41"` (change map); change those to
`11100` / `"mr02b09"` and delete the notice-card blocks to get the same result.

### Add a match or change the opponent

Start with [eve32010300.eve](../../files/data_iz/script/eve/eve32010300.eve). The call
`op_2023 36` invokes that file's function `0x2023`. It sets up story globals and passes local
`L32` to `apply_match_record`. Row 36 selects team 71, field 25, rule 26 and script 34010036.
[The match script](../../files/data_iz/script/mch/mch34010036.mch) handles the opening in
function `0x1003`. Local function numbers vary by event. Look up the definition in the same file.

1. Copy a similar match script to an unused code and register its code and file in `mch/pack.json`.
   Reuse the existing script if only the teams, venue or rules change.
2. In [games.json](../../files/data_iz/logic/games.json), copy the matching row into a new slot.
   Keep existing indices stable. Set `scriptCode`, `teamId`, `fieldId`, `ruleId`, and a distinct
   `matchId` where needed. Preserve the source row's other settings until tested.
3. Call the local match helper with the **zero-based row index**. The engine reads 48 bytes at
   `row * 48`. The final two bytes hold `matchId`, which can differ from the index.
   For example, row 500 contains ID 535. Check the caller for limits when adding rows.
4. Keep the surrounding story setup and return path. The core transition in the helper looks like this.

```
apply_match_record 36
override_match_settings 0, 17, 0
queue_game_mode 2
```

In `mch34010036.mch`, `load_script_slot 2, G26` queues a return event when G26 is nonzero.
`load_script_slot` takes a script code. Slot 1 loads a match. Slots 2 and 10 load an event.
These slots queue an unload first. Slot 3 loads an event directly with step 1. The command
completes immediately, so it does not establish that the new script is ready.

The optional middle command changes the opponent to team 17. Its arguments are field, opponent,
rule, in that order. Zero preserves the applied setting. A nonzero script code at offset 0x14
requests a type 2 script in slot 1. Mode 2 enters play. Mode 3 returns to adventure, and a
second nonzero argument to `queue_game_mode` queues a type 1 event in slot 2.

[CLogicThinkGameRecord.cpp](../../src/match/CLogicThinkGameRecord.cpp) reads the row into
[`SGameRecord`](../../include/CLogicThink.hpp), caches it and applies its settings.
`enemyLevel` is signed. Each nonzero `kitOverrides` entry replaces the corresponding team's kit.
The value at byte 12 is `itemLevel`, stored at offset 0x32 in `st_save_user`. The loader reports
a failed read to its caller, but `apply_match_record` completes the script instruction either way.
Check that the row exists before testing a new event.

After building the pack tool, run `python3 tools/fork/test_event_authoring.py` for a worked example
in a temporary directory. It changes an event line, redirects the event to an appended row, and
adds a match opening with ruby text. It reads back both scripts and their text banks from small
archives. Test IDs in this example exercise serialization only. The test does not run the game.

Use [the trigger table](events/loading-evtext.md) to choose a match function and
[the opcode list](game-event-opcodes.md) to find its C++ handler. Test both winning and losing
and try skipping the event. A stock checksum pass verifies the original bytes only.

### Pick a map field and check an optional event

In `mch34010053.mch`, the match takes its field from the current RPG map and keeps the existing opponent and rule.

```text
override_match_settings map_field_id(current_map_name()), 0, 0
```

For optional dialogue, check `event_exists(L11)` before loading the event code in `L11`. The engine checks the event archive index first, then looks for a loose file. See `eve31010000.eve` for a fallback event code and `mch34010053.mch` for a fallback based on `unit_gender`. Map record files (`.mr`) use a separate opcode namespace.

### Check a player's TP

Use `unit_tp(unit, side)` and `command_tp_cost(unit, command, 0, side)` for a player's current TP and effective cost. A third argument of 1 requests the base cost. Side 1 selects the player team and 2 selects the opponent. A missing unit returns zero for both queries. Use `set_unit_tp unit, tp, side` to change the first matching unit.

### Award money and friendship points

In `eve31070000.eve`, a reward uses these two commands together.

```text
add_money 2000
add_friendship_points 1000
```

Both accept signed changes and clamp the resulting balance to 0–999999. For a purchase, check `money()` before subtracting the price. For a level requirement, `team_average_level()` checks the team and `unit_level(1)` reads player 1's saved level, returning zero if the player is absent.

Use `set_companion_position 2338, 4` to move an existing companion into the fourth position as in `eve32011800.eve`. An occupied position triggers a swap. The command returns false if the unit is missing.

### Time a goal display

See `act00110000.act` for the scoreboard sequence. Load the graphics once, show the scoreboard, schedule the score update against the animation, then release the graphics. The trailing `&` lets the following commands run while the update waits.

```text
load_goal_scoreboard
show_goal_scoreboard &
update_goal_scoreboard 70 &
```

Keep `release_goal_scoreboard` after the animation and pending update. For an encounter, `act00810021.act` uses `show_encounter_power &` followed by `advance_encounter_power 36 &`. For a TP gauge, pass a unit number to `load_tp_gauge`, or use -1 for the player team and -2 for the opponent. Follow it with `show_tp_gauge`.

### Map events and encounters

Run `python3 tools/fork/script_lookup.py set_place_event set_objective_text set_practice_match`
to find the C++ handlers and stock examples. The editor keeps the numeric spelling as an input alias.

- In a map setup script, `set_place_event 3, 32010300` binds place 3 to that event code.
  Use `set_place_range -1, 3` to clear it. Read the current place with `entered_place()`.
- To show an objective, use `set_objective_text 1, "Goal", "Talk to the captain"`.
  The heading and formatted text have 16-byte and 64-byte buffers, including the terminator.
- Actor commands identify an actor by unit and instance. `set_actor_visibility 1, 0, 0, 30`
  fades out instance 0 of unit 1 over 30 frames. The two rotation spellings `set_actor_angle`
  and `rotate_adventure_actor` preserve distinct encodings of the same operation.
- Use `load_encounter_table` to load encounter data, `enable_random_encounters` to control
  encounters and `choose_encounter_match(group)` to read a selected match number.
  For route practice, `set_practice_match 1, 411, 6` stores match 411 and place 6.
  When adding a match, create its game record and script separately as described above.

## Event music

In `eve35046130.eve`, `set_bgm 0, "M217", 300, 1` selects the pending track on channel 0.
The final argument 1 allows the script to proceed immediately to `play_bgm 0, 0, 0, 1`.
The second argument to `play_bgm` is a delay in ticks. In `play_match_bgm`, nonzero IDs select
`P%02d` on channel 0 and `SR_%03d` on channel 1. See `CSceneScriptThreadSound.cpp` for the
previous-track check and playback states.

Use `stop_se` only with a corresponding earlier `play_se`. The original handler checks the sound ID
before accessing the previous event and assumes a matching event exists.

## Tools

Run `python3 tools/fork/script_lookup.py show_message 0x4020 load_script_slot apply_match_record`
to find editor arguments, handler names, C++ locations and stock examples. It reads the overlay 16
dispatch tables and the extra command switches. Some entries still resolve to assembly symbols.
It covers 3xxx and 4xxx event commands. Map records use a separate namespace.

- `build.py unpack PKB PKH OUT --pack build/tools/ie3tools/pack [--prefix eve --ext .eve] [--text-pkb evet.pkb
  --text-pkh evet.pkh] [--name-suffix .mdjd,.mbld]` converts an archive to text and refuses unless the text
  compiles back to identical bytes.
- `tools/editor/actscript/message.py`: bank layout and `{base|ruby}` markup; `ssd.py`: the binary format
  (`StrEntry` keeps a string entry byte for byte).
