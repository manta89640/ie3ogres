# CSubPlayScreenWc (`overlay119/overlay119.s`)

## Status
- 14/16 functions match 100% byte-for-byte in natural C++.
- 2 functions (`setupScreens`, `drawMessage`) are 1 instruction off (+4 bytes each) on `isCanvasValid` keeping `canvas->screen` in `r0`/`r12` without reload.
- Blocked on mwcc `.data` / `.init` ordering:
  - `.init` (`FUN_ov119_021255dc`) stores the 6 `init/arm9_init.hpp` `fx32` constants at offsets `[0x14, 0x04, 0x08, 0x0c, 0x10, 0x00]` in original vs `[0x08, 0x10, 0x14, 0x04, 0x0c, 0x00]` in ours.
  - `.data` string literals from `sPackEntries` emit `wc_level.pac` (len 13) before `wmup_w03.pac` (len 13) in original, whereas mwcc emits `wmup_w03.pac` before `wc_level.pac` in ours (depends on `@NNNNN` symbol hash / declaration order).
- Also needs `CWirelessUtil::getSignalLevel(void)` (`FUN_020466c0`).

## Retry 2026-12-16
- Moving `sPackEntries` from a function-local static to file scope leaves both the string order and the `.init`
  permutation unchanged. Untried lever: an extra object kept by an uncalled member (as in wip/CMainPlayScreenJoinField),
  which changes the size sequence and so the heap-sort permutation.
