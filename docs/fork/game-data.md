# Player, hissatsu and team data

Field meanings come from the asm that reads each table; `tools/editor/fields.py` holds the same
labels for the editor. All tables live in `files/data_iz/logic/` (see `assets.md` for the JSON
format).

## Players

Each player is one row in four parallel tables: `unitno.json`, `unitbase.json`, `unitstat.json` and
`uschool.json`. A fifth file, `unitbase.str.json`, holds the descriptions.

- **`unitno`** is the sorted unitNo list. `FUN_0204bc4c` binary-searches it to get the row.
  - Row 0 is the unitNo 0 sentinel.
  - The players follow, strictly ascending.
  - Trailing rows with unitNo 0 are free slots: the search treats 0 as "too high", so zeros may only appear at the end.
  - unitNo must be 1..4095 (keys are masked with 0xFFF). Bit 0x8000 is the runtime enemy flag.
- **Row count** is `unitno.dat` size / 2 (`readUnitNo` 0x020715B4). It is not hard-coded.
  - The save file keeps per-row appear/ally/new/win flags for at most 0xA40 rows (`FUN_02050740`).
  - Adding or removing a row in the middle moves the flags of every later player in existing saves.
  - Adding players with a unitNo above the current maximum fills the free tail rows and moves nothing.
- **`unitbase`** (0x68 bytes, `getUnitBase` 0x0204BD64):
  - Names are Shift-JIS: fullname[28], nickname[16], furigana[32].
  - `levelCurve` is a `lvup_exp` row (1..15).
  - `schoolNo` is a `schinfo.dat` row; 1 is the recruit pool.
  - `faceNo`: face2d code `faceNo*100+n`, plus the `p?h`/`p?f` head models.
  - `bodyNo`: the `p?b` body model.
  - `skinType`: palskin row, 0 = default.
  - `faceNo2D`/`facePal2D`: overworld head sprite and palette.
  - `defaultWearNo`: wearset row.
  - `gender`: 1 male, 2 female.
  - `bodyType`: 0 M, 1 L, 2 S.
  - `playerType`: bits 7..5 are the position (1 GK, 2 DF, 3 MF, 4 FW); bits 4..0 are the trait.
  - `element`: 1 wind 風, 2 wood 林, 3 fire 火, 4 earth 山.
  - `descriptionIdx` is the `.STR` slot.
  - `roleFlags` (0x5E) and `positionFlags` (0x63) keep the converter's names. Their meaning is unknown: 0x5E is only set on 11 special players, and 0x63 holds 170..229 on recruitable players.
- **`unitstat`** (0x48 bytes) is stored encrypted. `tools/ie3tools/ieutil.py` `decrypt_dat(record, 0x48)` is the same as `FUN_020748c8`. Decrypted layout:

| off | fields |
|---|---|
| 0x00 | GP: u16 Lv1, u16 Lv99, u8 curve, 3 pad |
| 0x08 | TP: same |
| 0x10 | 7 stats (shoot, dribble, defense, pass, speed, guts, luck = on screen Kick, Body, Guard, Control, Speed, Guts, Stamina): u8 Lv1, u8 Lv99, u8 curve, pad |
| 0x2C | 4 learned hissatsu: u16 command, u8 level (1..99; 100 = event only; 0 = empty), u8 start grade |
| 0x3C | u16 training cap on the stat total (0 = none) |
| 0x3E | AI shoot/pass/skill/move rates, each followed by a signed per-level step (move has pad) |
| 0x46 | u8 limit-break flag bit, pad |

  A stat at level L is `Lv1 + (Lv99 - Lv1) * status_up[curve][L-1] / 100`
  (`CLogicThink::statAtLevel`). Only curves 0..5 have data.

### Training on custom-moves

`CLogicThinkTraining.cpp` reserves the seven natural level-99 values at every level.
The budget is the stored cap plus 20 if the player's notebook bit is set, minus
those seven values. A zero cap skips the total limit. Positive saved adjustments
consume the budget. Negative adjustments from old saves give no credit. Each stat
allows up to +50. GP and TP each have their own +20 limit and a maximum of 999.
Equipment applies after growth and training.

Both individual training and course results ask for the remaining allowance before
each gain. Level changes leave saved adjustments alone, including legacy overtraining.
Nine records have natural totals above their stored caps (2596, 2613, 2625, 2847,
2887, 3188, 3191, 3213 and 3813). Their natural stats take priority and they can
train only when the notebook creates room. Wireless trades check the recipient's
budget on arrival. The existing round-robin deduction only removes excess incoming
bonuses and stops at natural values.

After `make`, run `.venv/bin/python tools/mods/test_training.py` with Unicorn and
pyelftools installed. It runs the linked ARM routines against the packed tables.

  In `SUnitLearnCmd`, byte +2 is the learn level and byte +3 is the initial grade.
- **NPCs** live in `unitno_npc.json` + `unitbase_npc.dat` (0x50 bytes, no stats). Their unitNos never
  overlap the player table.
- **Other references to a unitNo:** team rosters and captains, `unitchange`, `usearch.dat` (search
  index), `ScoutData.dat`, scripts and save data.

## Hissatsu (`command.json`, 512 x 0x24)

`getCommandInfo` returns NULL for IDs >= 0x200, so the table has exactly 512 slots. An unused slot
has category 0 and an empty name.

| off | field |
|---|---|
| 0x00 | category: 1-4 basic dribble/block/shoot/catch, 5 hissatsu dribble, 6 block, 7 shoot, 8 keeper, 9 skill, 20 system |
| 0x01 | extra GP cost (x0.1) |
| 0x04 | s16 TP cost |
| 0x06 | power (signed in the match calc, so keep <= 127 for 5-8; effect % for skills) |
| 0x07 | `cmd_cond` index of the use condition |
| 0x08 | element |
| 0x0A | partner count (0..2), then two partner conditions {u8 unit param, s16 value} at 0x0B and 0x0F |
| 0x12 | catch type (keeper moves) |
| 0x13 | flags: 1 long, 2 shoot block (block move), 4 shoot block (shoot move), 8 shoot chain |
| 0x14 | growth type (`lvup_command`) |
| 0x18 | name and description `.STR` slots |
| 0x1C | act script code, alternative act code for shoot block / chain |

Partner unit params:

| param | partner condition |
|---|---|
| 1 | unitNo |
| 10 | body type |
| 11 | position |
| 14 | knows hissatsu `value` |
| 15 | element |
| 16 | gender |
| 23 | max TP >= `value` |
| 0x51 | unitNo is in the `cmd_cond[value]` list |

`lvup_command` holds growth tables: growthType, then 20 pairs {uses needed, power bonus}, ended by 0xFF.
`cmd_cond` (64 x 12) holds the use conditions: op, target/count, unit param, ?, u16 values[4].
`command_price.json` is not about commands: it is the item price table (1024 items: type, buy, sell).

### Combination power on custom-moves

The match engine resolves the initiating player's saved or nearby partners once per
power calculation. Each stat used by the action is blended separately and rounded down
before applying the normal row in `unitcalc.json`. This includes equipment and active
stat modifiers. A missing or duplicate partner leaves the original single-player
calculation in place without a combination bonus.

| Players | Initiator | First partner | Second partner | Power bonus |
|---|---:|---:|---:|---:|
| 1 | 100% | | | 0% |
| 2 | 60% | 40% | | 3% |
| 3 | 50% | 25% | 25% | 5% |

Dribbles, tackles, shots, saves, shot blocks and counters retain their own stat weights.
The initiating player supplies mastery, affinity, matchup and personal skills. On a shot
chain, the chosen move's original group supplies the blended stats while the final
shooter retains the usual mastery, element and personal skill checks. A solo chain
still uses the finisher's stats.

The percentage bonus applies once after Kanpeki and before Link Shooter. Link Shooter
still adds 20% once to a qualifying shot, even if several participants have it.
Distance and chain steps follow. TP costs and partner eligibility are unchanged.
Nearby encounter support is calculated separately.

`tools/mods/scouting.py` uses the listed participants in chain scenarios and Trick's
own stats when he is a named helper. Unspecified partners are modeled with the
initiator's stats. Stock comparisons keep the original rules.

### Tempest Break and Neo Tempest

Tempest Break (496) and Neo Tempest (510) require one Fire, one Wood and one Earth player on the field.
Condition 43 admits those three shooter elements when learning or using the manual.
Both Wind shots cost 67 TP and have 120 base power. For Fire, the two default partner roles are Wood
and Earth. When Wood or Earth shoots, Fire fills that player's usual role.
The resolver rechecks saved pairs in either order and can fill gaps from nearby teammates.

Earn S rank against Manchester City on the English club route to unlock the Neo Tempest
manual (841). It replaces Prime Legend in chest 27. Existing saves keep the chest's
opened state and any Prime Legend manual already collected.

In [Neo Tempest](../../tools/mods/neo_tempest.py) the partners circle the ball and kick
it upward together. The shooter rolls into a diving header. The released ball uses
Tempest Break's flight effects, keeper struggle and goal animations.

### Zeal Rocket

Zeal Rocket (449) requires someone in the shooter's current 16 to know Zeal Shadow (476)
or Zeal Beyond (492). All six learned slots count, including those of substitutes and the
shooter. The check applies to both sides in the command menu and automatic long-shot
selection. Rocket remains a solo shot costing 55 base TP. The qualifying player spends
no additional TP and takes no partner slot. Shadow and Beyond have no squad requirement.

## Limited shop manuals

[ShopStock](../../src/mainmenuscreen/ShopStock.cpp) records one successful purchase per save for
Full Metal Punch, Zeal Rocket, Stop and Delay, Zeal Shadow, The Trident, Deck Lance and Brain Force.
Their item IDs are 867, 868, 870, 871, 872, 875 and 869 respectively. Each uses one bit in that order,
starting with bit 0 of `saveGameData.itemData.itemSlot[878]`. Keep item 878 blank and out of
the shop and inventory sort tables. The existing save format stores seven bits at this position.

The buy list marks a sold-out title with ×. Selling or using the manual leaves its flag set.
Older saves keep existing copies and purchase flags. Brain Force uses the last available bit, so
saves from the six-manual version can buy it once without resetting the other six.
Run `.venv/bin/python tools/mods/test_shop_stock.py` after building to check the linked shop code.

## Teams (`team.json`, built into team.pkb/pkh)

The pack is fixed-size records (0x160 bytes), looked up by code = `teamNo` (`loadTeamData` 0x0207039C).

- **Header:** `st_team_info_read` in `include/cnvdat.h`.
- **Members:** 32 x 8 bytes. Each entry is:
  - u16 unitNo (0 = empty);
  - u8 roster slot (1-11 starters, 12-16 bench; anything above 16 is forced to 0);
  - u8 shirt number (0 = auto);
  - u8 level offset added to the match level;
  - u8 hissatsu AI mode (see `fields.py`);
  - u16 pad.
  The CPU side loads at most 16 members.
- **Extra block:** 8 x {s16 tacticsId, u16}, the hissatsu tactics (`tacticscmd`) the CPU may use.
- **Teams are referenced by:** `games.json` `teamId` and `TournamentTeamNN.dat`.
- **`teamtpmax`** is indexed by the team's average level, not by team.

### Match shirts

[KitColours.csv](../../src/playscreen/KitColours.csv) pairs outfield wear numbers and lists representative RGB colours for each shirt. An empty away column means the set has no alternate. Each side's keeper follows its outfield row when present. The keeper colours are for reference.

For a new kit, sample the main fabric on the torso of `uni00` with `uni00_pl` in `model/char/ptb/ptb00{teamNo:02}{param9:02}.nsbtx`. Pick a representative lit shade and use the identifying stripe on patterned shirts. Southampton uses red. The four sprite-only sets use slot 10 of the `ppb` palette selected by `param6`. Meson checks the pairs against `wearset.json` and converts the RGB columns to integer Oklab coordinates scaled by 100.

Match setup starts with each side's `wearNoNext` override or its equipped `wearNo`. A pair clashes when the squared distance ΔL² + 4(Δa² + Δb²) is below 23². Doubling the weight of each colour axis lets shirts of different hues stand apart even at similar brightness. The game tries changing the right shirt, then the left, then both. It stops at the first clear pair. If none clears, it uses the greatest distance, breaking ties in the same order with unchanged shirts first. The local-link guest keeps the game's reversed team order.

Run `make` and then `.venv/bin/python tools/mods/test_kit_clash.py` to check the swatches, team coverage and all ordered matchups in the linked ARM code.
