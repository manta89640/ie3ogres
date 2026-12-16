# CMainPlayScreenJoinField (SCENE_PLAY_JOIN_FIELD = 79) -> `asm/overlay30/overlay30.s`

## Overlay
- overlay1 main play factory `FUN_ov1_020bd990`: jump-table case 29 (scene 50 + 29 = 79) allocates 0x78 bytes
  with vtable `ov30_0211A740`, so the scene is overlay 30. Sub scene 79 is the 0x3d4-byte ov109 screen
  (`ov109_0212A6B8`, also used for scene 71); it receives `SUnitInfoPanelData` via `transferSub`.
- Derives from `CommonMainScreen` directly (27-entry vtable, no CMainPlayScreenBase extras); screenManager at +4.

## How to resume
1. `REN=wip/CMainPlayScreenJoinField/symbol-renames.txt` then
   `grep -rlE "$(awk '{print $1}' $REN | paste -sd'|' -)" asm src include | REN=$REN xargs perl -pi wip/CMainPlayScreenJoinField/rename.pl`
   (renames ov1/ov16/ov126/ov132/arm9 symbols; `unk_020A9C40` becomes `gRpgWorld`, `unk_0209A11C` `gActiveUnitMan`).
2. `git apply wip/CMainPlayScreenJoinField/shared-headers.patch` (headers, EnterName, audioplayer, meson; it deletes
   include/unk_020A9C40.hpp), copy the .hpp/.cpp files here into include/, include/playscreen/, src/playscreen/.
3. Swap overlay30.s in asm/meson.build and main.lsf (line ~528) for `src_playscreen_CMainPlayScreenJoinField.cpp.o`.

## Status (objcmp vs asm_overlay30_overlay30.s.o)
- 12/17 functions match. `.rodata` matches: it is 3 objects (16-byte walk table, 32-byte party table used by
  setupUnits, plus an unreferenced 32-byte copy kept by the uncalled `getPartyPosition`); one 48-byte table can't
  sort before a 32-byte one.
- `.init` fx32 order: first two stores match, the remaining four are permuted (depends on the data-list sort).
- init / update: constants 0 and 1 land in r6/r5 instead of r5/r6. The original materializes 1 early, so init gets
  `rsb r1, r6, #0x480` for 0x47F where we emit a literal load. Not changed by: statement order, bool/u32 param
  types, inline wrappers, `opt_propagation`/`scheduling`/`peephole` pragmas, -O2/-O3/-O4,s, -ipa function/off.
  init can't go under NONMATCHING: the asm fallback can't emit the "J21.SAD" literal that follows the vtable.
- setupCamera: original loads x0,z0,x1 with one `ldm` and z1 separately, both subtractions before the first FX_Div.
- setupUnits and walkJoinUnit: register allocation and load scheduling differences only.

## Weak names (thin evidence)
- `Unit::isGoalkeeper` (statusFlags 0x80, set by logic when position slot 1), `CUtilGame::updateFieldUnits`,
  `cleanupMatch`, `recordUserAppearances`, `CRpgWorld` (holds rpgencount tables, pending join unit, script result).
- SceneParams 0x28-0x33 `menu*` fields: written before `gPlayLoader.startLoad(0x1000C)`, read by menu overlays 42-63.
