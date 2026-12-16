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
- `CSubMenuScreenWazaBinder::setupScreens`, `drawDescText`, `unpackFiles` (`src/menuscreen/CSubMenuScreenWazaBinder.cpp`): `setupScreens` loops enter with `b` to the bottom test (needs `#pragma optimization_level 2`), then `r4/r5/r11` constants and the `ldm {r1, r9}` entry load differ (tried locals, struct copy, level 1); `drawDescText` swaps `r0/r1` in the 192-tile fill loop (tried `u16`, index, hoisted declarations); `unpackFiles` matches in C but its asm fallback is needed because `setupScreens`' fallback turns the local layer table into a file static, which pools `sPackEntries` behind it.
