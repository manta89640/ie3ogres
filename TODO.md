### Contribution

there are many ways to contribute to this project:
- create, complete and document the structures or the classes
- split the assembly files
- decompile them into c++ using [objdiff](https://github.com/encounter/objdiff) and/or [decomp.me](https://decomp.me)
- unpack the binary assets into readable common formats (example: `.pac -> .png`, `.dat -> .csv or .json`)
- write tools

### TODO

- implement a signed size_t an other changes that makes the code portable
- 

#### Non matchings
- anything inside the [wip](./wip/) folder
- [CNsbResourceMan::getFromContainer](https://decomp.me/scratch/YsJPG)
- `CThinkManager::isThinkDisabled` (`src/CThinkManager.cpp`): `#pragma opt_common_subs off` matches size (`0x150`) and `ldrb r3` reloads, but register allocation puts `timeUp` in `r6` (`mov r6, #1; cmp r5, r0; movlo r6, #0`) instead of `r4` (`cmp r4, r0; movhs r4, #1; movlo r4, #0`) and doesn't hoist `mov r6, #0` to prologue. Tried inline helpers, `bool`, `opt_lifetimes`/`opt_propagation`/`optimization_level 2`.
- `CMainPlayScreenInit::initMatchTeams` & `CMainPlayScreenInit::init` (`src/playscreen/CMainPlayScreenInit.cpp`): `initMatchTeams` differs by 1 instruction (`mov r1, r4` before storing 0 to `home_team`/`teamControl[0]`); `init` matches size (`0x224`) but differs in store scheduling across 35 global resets and `sub r6, r0, #1` vs `mvn r6, #0`.
- `CMainPlayScreenBeginGame::setupTeamControl` & `CMainPlayScreenBeginGame::init` (`src/playscreen/CMainPlayScreenBeginGame.cpp`): `setupTeamControl` matches size (`0xe0`) with `#pragma opt_common_subs off` but rotates `r4/r6/r7`; `init` differs by 1 instruction (`b _loop_cond` on the 16-iteration loop).
- `CMainPlayScreenEvent3D::applyReceivedSyncData`, `writeWirelessData`, `isWirelessSyncActive`, `close` (`src/playscreen/CMainPlayScreenEvent3D.cpp`): minor mwcc scheduling/register-allocation diffs (e.g. `applyReceivedSyncData` rotates `r4/r5` and merges loop tail; `writeWirelessData` hoists `gWirelessSendPacket`; `isWirelessSyncActive` branch invert; `close` literal pool order).
- `CSubPlayScreenTactics::stepSetupGraphics` & `close` (`src/playscreen/CSubPlayScreenTactics.cpp`): `stepSetupGraphics` differs by 1 instruction (`mov r7, #1` hoisted to prologue); `close` peels the 1-iteration `for (i < 1)` loop even with `opt_propagation`/`opt_unroll_loops off`.
- `CSubPlayScreenWc::unpackFiles`, `setupScreens`, `drawMessage`, `updateSignalIcon`, `updateMenu` (`src/playscreen/CSubPlayScreenWc.cpp`): `unpackFiles` pools the `extern gWcPackEntries` literal into 1 instead of 2; `setupScreens`/`drawMessage` reload `canvas->screen` after `isCanvasValid`; `updateSignalIcon`/`updateMenu` schedule `ldr [pac, #0xc]` after stack arg stores.
- `CMainPlayScreenJoinField::setupUnits` & `walkJoinUnit` (`src/playscreen/CMainPlayScreenJoinField.cpp`): `walkJoinUnit` loads `fieldPresence->direction` after the stacked `false` argument (original loads it first); `setupUnits` differs in register allocation and load scheduling. Tried a `direction` local, a sprite pointer local, `false`/`FALSE`/`0`, `opt_propagation off`. The tables, static fx32 init and its data stay in `asm/overlay30/ov30_data.s` (mwcc orders same-size data objects differently).
- `CMainMenuScreenTournament::requestGraphics` & `uploadGraphics` (`src/mainmenuscreen/CMainMenuScreenTournament.cpp`): the original loads `g3DPlaneCtrl` before storing the stacked `loadFromPath` arguments (ours after), and in `uploadGraphics` loads the key before `g3DPlaneCtrl` (ours the reverse). Tried `getFile()`, a key local, `FALSE`/`0` arguments, `opt_propagation off`, `scheduling off`, `opt_common_subs off`, `optimization_level 1/2`. The two path strings sit in `asm/overlay66/ov66_data.s` for the asm fallback.
- `CSubAdventureScreenConfig::loadSlot`, `showSlot`, `setupPlane` (`src/adventurescreen/CSubAdventureScreenConfig.cpp`): same `g3DPlaneCtrl` load-order difference as `CMainMenuScreenTournament` (the original loads `g3DPlaneCtrl` or the `mov r3` argument at another point relative to the other arguments). Tried an inline `C3DPlaneCtrl` wrapper and `getFile()`. The path string sits in `asm/overlay93/ov93_data.s` for the asm fallback.
- `CSubMenuScreenWazaBinder::setupScreens`, `drawDescText`, `unpackFiles` (`src/menuscreen/CSubMenuScreenWazaBinder.cpp`): `setupScreens` loops enter with `b` to the bottom test (needs `#pragma optimization_level 2`), then `r4/r5/r11` constants and the `ldm {r1, r9}` entry load differ (tried locals, struct copy, level 1); `drawDescText` swaps `r0/r1` in the 192-tile fill loop (tried `u16`, index, hoisted declarations); `unpackFiles` matches in C but its asm fallback is needed because `setupScreens`' fallback turns the local layer table into a file static, which pools `sPackEntries` behind it.
- `CSubPlayScreenPeriodNormal::setupGraphics` (`src/playscreen/CSubPlayScreenPeriodNormal.cpp`): original hoists `mov rN, #0` before `IsPlayCustomTeam(0)` and materializes `isCanvasValid` with `movne rN, #1` (no `moveq`) using 9 callee-saved regs (`r4..r11`), whereas our C++ uses 8 (`r4..r10`) and either folds the check or emits `movne/moveq`. Tried `BOOL`/`bool` inline helpers, nested `if`s, and combined `isCustomTeamCanvasValid`.
- `CSubPlayScreenPlayerIntro::stepSetupGraphics`, `addPlayerElements` (`src/playscreen/CSubPlayScreenPlayerIntro.cpp`): `stepSetupGraphics` differs by 16 bytes in loop induction/register allocation even with `-O2`; `addPlayerElements` differs in `SBgMenuElementInit` field store order and `u16` palette cast scheduling.
- `CSubPlayScreenClearMini::prepareScreens`, `uploadGraphics`, `drawDropItems`, `drawResults` (`src/playscreen/CSubPlayScreenClearMini.cpp`): `isCanvasValid` materialization and loop/constant scheduling differences (all 4 have exact natural C++ under `NONMATCHING`).
- `CSubPlayScreenActionMini::setupGraphics`, `drawTimer`, `drawScore`, `drawStaticHud`, `updateHudAnim` (`src/playscreen/CSubPlayScreenActionMini.cpp`): `addDynamic` `u8` `id` masking (`and #0xff` omitted in original), `isCanvasValid` materialization (`movne` without `moveq`), and CSE/register-allocation differences (`sTimerFmt` in `asm/overlay115/ov115_data.s`).
