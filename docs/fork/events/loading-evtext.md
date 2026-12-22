# How events are chosen, loaded and started (CPlayLoader)

`gPlayLoader` (`include/CPlayLoader.hpp`, `src/CPlayLoader.cpp`) is a `CScreenManager` that owns the
scene-script manager (`scriptManager`, 16 file slots) and the 3D event director (`direction`). Play
and adventure screens call into it; it never has screens of its own.

## Event id = script function number
An "event" is a script function (opcode 0x3001 function header) whose number is looked up in every
loaded script slot. `queueScriptFunction(slot, functionNo)` calls `findFunction` repeatedly, so one
slot can contribute several matching functions (each is checked against its conditions). Every hit is
pushed on an 8-entry ring buffer `queue` (`head`/`tail`), entry = {start instruction, noSkip, slot,
functionNo}. `getEventId()` returns the function number at `head`.

`startLoad(trigger, -, -, screenManager)` maps a trigger to a function number, scans slots 15..0
(`queueFromAllSlots`; with bit `0x10000` set it stops at the first slot that matched) and, if anything
was queued, remembers the current main/sub scenes as the scenes to return to and sets `active`.

| trigger | function | trigger | function | trigger | function |
|---|---|---|---|---|---|
| 1 | 0x1022 (fallback 0x1002) | 2 | 0x1021 (fallback 0x1002) | 3 | 0x1003 (begin game) |
| 4 | 0x1005-0x1008, 0x1029 by `getMatchPeriod()` 1-5 | 5 | 0x1004 | 6 | 0x100B |
| 7 | 0x100C shooter is home side / 0x100D away (skipped while a match event plays) | 8 | 0x101A | 9 | 0x101B |
| 10 | 0x1026 | 11 | 0x1013 | 12 | 0x1015 |
| 13 | 0x1014 (calls `CRpgWorld::notifyEventEnd` when done) | 14 | 0x1016 | 15 | 0x1017 |
| 16 | 0x101D | 17-24 | 0x1024, 0x1027, 0x1025, 0x1028, 0x102A-0x102D | 25 | 0x1030 |
| 0x10001-0x10005 | 0x100E, 0x100F, 0x1010, 0x1011, 0x1012 | 0x10006/7/8 | 0x1019, 0x1018, 0x101C | 0x10009-0x1000C | 0x101E, 0x101F, 0x102E, 0x102F |

Known callers: `CMainPlayScreenInit` (1), `CMainPlayScreenBeginGame` (3, then `setNextScenes(PLAYER_INTRO)`),
`CMainPlayScreenJoinField` (0x1000C), adventure overlay 0 (2), match overlay 1 (4, 6, 7, 0x10003-0x1000A).
To add an event for an existing trigger, add a function with that number (and conditions) to a script
loaded in any slot. A new trigger needs a new `case` in `startLoad`.

## Running (update, state machine `state`)
IDLE -> START (`startFunction` + `direction.start`) -> RUN (script thread until it ends; A button or a
tap requests a skip through `trySkipPlayEvent`/`trySkipAdventureEvent`) -> FINISH (pop `head`, unload
raw/temporary slots >= 11) -> LOAD_FOLLOW_UPS: scripts the event requested are loaded
(`processRequests`), and every newly loaded slot is searched for function **0x1023** (follow-up event),
which is queued -> END: either `SetNextMode(pendingMode)` (`setPendingMode`, set by the script; mode
TITLE soft-resets via `ResetSystemWithFade`) or `applyNextScenes` switches back to the remembered (or
`setNextScenes`) scenes. SKIP/SKIP_RUN fade to black and fast-forward or skip the thread.

## Raw scripts
`beginRawScript(n, extra, &extraPtr)` + `appendInstruction(...)` + `finishRawScript(last)` build an
SSD v3 script in memory (function 0x1FFF), load it into slot 11+ and queue it (used by overlays 22/131).

## Globals
`gPlayLoader`, `gSceneArchives` (resident archives: [0] pic3d/common, [9] spr/efct/efct),
`gAdventureEventSkipRequest` (adventure map skip flag), script globals via
`getGlobalVariable`/`setGlobalVariable` (index 0x17 = tournament no.), `treasureBoxHeader` (first word of
`/data_iz/script/treasurebox.dat`), `record` (0x80 bytes saved with the game, see `saveRecord`).
