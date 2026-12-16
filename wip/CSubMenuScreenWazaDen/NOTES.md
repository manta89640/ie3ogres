# CSubMenuScreenWazaDen (`overlay111/overlay111.s`, SCENE_MENU_WAZA_DEN sub screen, ov0 factory)

## Status
- `.text`: 28/33 functions match in C. `drawNumber`, `setupPacBg1`, `setupPacBg2`, `init` use asm fallbacks
  (register rotation, store scheduling). The ctor is out of line (the factory calls it); the unreferenced C2 copy
  should be dead-stripped (not yet checked with a link).
- Blocker: `.data` order of the two 13-byte literals in the local pack table. The ROM has `wdup_w00.pac` before
  `wddn_n00.pac`; ours puts `wddn_n00.pac` first (heap-sort permutation of same-size objects, as in
  wip/CSubPlayScreenWc). Tried a file-scope static table at the top and at the end of the file: no change.
- Shared renames this needs (reverted here, redo when landing):
  - `FUN_ov16_020efa9c` -> `Unit *GetActiveUnitById(u16 unitId, int reserved)` (`_Z17GetActiveUnitByIdti`, CUnitMan.hpp).
  - `FUN_0204a2c4` -> `SCommandInfo *CLogicThink::getCommandInfo(int commandId)` (`_ZN11CLogicThink14getCommandInfoEi`;
    `SCommandInfo` is 0x24 bytes with `u16 descStrIdx` at 0x1a).
- Matching tricks found: `this->info = *req` gives the original's field copy loop. `drawMoney(Unit *owner)` has an
  unused parameter (the caller leaves the unit in r1). `st == 0 || st == 1 || st == 3 || st == 4 || st == 5` gives
  `cmp; cmpne; beq; sub; cmp #2; bhi`.
