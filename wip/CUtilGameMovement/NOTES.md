# CUtilGame movement

Gemini's scratch was converted into `CUtilGame` methods for angle turning, move-speed updates, stride speed, ball-facing checks, and acceleration. The source object compiled successfully, but it was not proven byte-matching.

These seven routines sit in the middle of `asm/overlay132/overlay132.s`. Splitting that assembly around the C++ object made the later assembly fail to assemble: it references 119 symbols defined before the split. Many are address-named functions. The attempted split and all related production-tree edits were reverted.

The scratch also relies on helpers that remain in assembly (`hasBallTargetPos`, `isBallChaseAction`, and `calcUnitMaxMoveSpeed`) and on a match-physics parameter table. Their proper declarations and symbol names need to be handled as part of a matching link-order solution. The temporary changes to `BallState` and `SUnitThinkState` used to avoid pointer casts were reverted as well.

Next attempt: preserve the original function order while isolating the seven routines, and resolve cross-object references with descriptive names before integrating or committing production code.
