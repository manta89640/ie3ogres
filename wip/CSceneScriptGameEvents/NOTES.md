# Roster script matching

## scriptSetUnitRosterPosition

The candidate uses an int position index in both CLogicThink::benchUnitByNo
and CLogicThink::deployUnitToFieldByNo. For a scratch build, use copies of
their declarations in CLogicThink.hpp with that change. The underlying
benchUnit and deployUnitToField already take int indices. The project still
uses the original signatures and assembly fallback.

MWCC produced the expected 568 bytes with just the two initial stores of
FX32_MIN in reverse order. At function offsets 0x100 and 0x104 the target
stores to sp+12 then sp+8. The candidate stores to sp+8 then sp+12. The
later reads and writes of each coordinate agree. Varying declaration order,
initialization order and array grouping did not reproduce both stores.
Any signature change needs the wrapper definitions and assembly references
updated before link verification.

## scriptGetEventUnitTeamNo

The ground flag load still follows the unit register move. Splitting the
shoot and encounter cases, hoisting the ground flag declaration and varying
propagation did not recover the branch sequence. Keep the existing fallback.
