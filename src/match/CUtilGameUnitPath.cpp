// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern "C" {
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _Z18CalcStepAngleDeltaP8FieldPosS0_t(void);
void _Z18ClampAngleDiffStepPttt(void);
void _Z16IsUnitBallHolderP4Unit(void);
void _ZN11CLogicThink17updateUnitStaminaEP4Unit(void);
void _ZN9CUtilGame23onSetPieceBallActivatedEv(void);
void _ZN9CUtilGame21calcUnitTurnStepAngleEP4Unitt(void);
void _ZN9CUtilGame19shouldUnitChaseBallEi(void);
void _ZN9CUtilGame21isBallApproachingUnitEP4Unit(void);
void _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit(void);
void _ZN9CUtilGame22updateUnitActionMotionEP4Unit(void);
void _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos(void);
void _ZN9CUtilGame22thinkActionIdleDribbleEP4Unit(void);
void _ZN9CUtilGame22thinkActionAdvanceBallEP4Unit(void);
void _ZN9CUtilGame22thinkActionPassOrShootEP4Unit(void);
void _ZN9CUtilGame21thinkActionChaseLooseEP4Unit(void);
void _ZN9CUtilGame21thinkActionSupportRunEP4Unit(void);
void _ZN9CUtilGame21thinkActionMarkTargetEP4Unit(void);
void _ZN9CUtilGame22thinkActionPressHolderEP4Unit(void);
void _ZN9CUtilGame21thinkActionCoverSpaceEP4Unit(void);
void _ZN9CUtilGame22thinkActionHoldLinePosEP4Unit(void);
void _ZN9CUtilGame22thinkActionWingSupportEP4Unit(void);
void _ZN9CUtilGame22thinkActionDropBackDefEP4Unit(void);
void _ZN9CUtilGame22thinkActionKeeperGuardEP4Unit(void);
void _ZN9CUtilGame21thinkActionKeeperRushEP4Unit(void);
void _ZN9CUtilGame22thinkActionKeeperCatchEP4Unit(void);
void _ZN9CUtilGame22thinkActionSetPiecePosEP4Unit(void);
void _ZN9CUtilGame22thinkActionSetPieceRunEP4Unit(void);
void _ZN9CUtilGame22thinkActionTacticsMoveEP4Unit(void);
void _ZN9CUtilGame24thinkActionFormationMoveEP4Unit(void);
void _Z10IsSameTeamii(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z16AngleToDirectiont(void);
void _Z16AreUnitsSameTeamP4UnitS0_(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z16UnitHasWaypointsPK4Unit(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18InvalidateFieldPosPv(void);
void _Z18IsAngleWithinRangettt(void);
void _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN15SUnitThinkState4initEi(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit12isFieldFlag1Ev(void);
void _ZN4Unit12isFieldFlag2Ev(void);
void _ZN4Unit12isFieldFlag4Ev(void);
void _ZN4Unit12isFieldFlag8Ev(void);
void _ZN4Unit12setDirectionEhi(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN4Unit13isFieldFlag10Ev(void);
void _ZN4Unit13isFieldFlag20Ev(void);
void _ZN4Unit14clearWaypointsEv(void);
void _ZN4Unit14getThinkActionEv(void);
void _ZN4Unit14isActionLockedEv(void);
void _ZN4Unit14setThinkActionEi(void);
void _ZN4Unit16removeFieldFlagsEt(void);
void _ZN4Unit9isStunnedEv(void);
void _ZN9CUtilGame10isSameUnitEP4UnitS1_(void);
void _ZN9CUtilGame10setPkPhaseEi(void);
void _ZN9CUtilGame12getDirToBallEll(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame15isAttackingUnitEP4Unit(void);
void _ZN9CUtilGame15launchShootBallElliiiii(void);
void _ZN9CUtilGame16getFieldAreaRectEi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16hasBallTargetPosEP9BallState(void);
void _ZN9CUtilGame16isCutsceneActiveEv(void);
void _ZN9CUtilGame16isUnitStaminaLowEP4Unit(void);
void _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl(void);
void _ZN9CUtilGame16stopUnitMovementEP4Unit(void);
void _ZN9CUtilGame17applyUnitTurnCostEP4Unitil(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData(void);
void _ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_(void);
void _ZN9CUtilGame18calcExactCoordDistEllll(void);
void _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos(void);
void _ZN9CUtilGame18faceUnitTowardBallEP4Unit(void);
void _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos(void);
void _ZN9CUtilGame18setTeamLastKickPosEP4Unitll(void);
void _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i(void);
void _ZN9CUtilGame19findFreeOpponentPosEP4UnitP8FieldPosPi(void);
void _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim(void);
void _ZN9CUtilGame19stepUnitTowardCoordEP4UnitP8FieldPosPillll(void);
void _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti(void);
void _ZN9CUtilGame20getPossessionTeamIdxEv(void);
void _ZN9CUtilGame20resetUnitThinkActionEP4Uniti(void);
void _ZN9CUtilGame21clampStepTowardTargetElllllP8FieldPos(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame21updatePkIdleUnitThinkEP4Unit(void);
void _ZN9CUtilGame21updateUnitStrideSpeedEP4Unit(void);
void _ZN9CUtilGame22calcBallInterceptPointEP4UnitP9BallStateP8FieldPosi(void);
void _ZN9CUtilGame22getUnitThinkActionDataEP4Unit(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame22isEncountCheckDisabledEv(void);
void _ZN9CUtilGame22updateThrowInUnitThinkEP4Unit(void);
void _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit(void);
void _ZN9CUtilGame23updateUnitThinkMovementEP4Unit(void);
void _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit(void);
void _ZN9CUtilGame24calcAcceleratedUnitSpeedEP4Unit(void);
void _ZN9CUtilGame24findThroughPassTargetPosEP4UnitP8FieldPosmPi(void);
void _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi(void);
void _ZN9CUtilGame24updateFreeKickTakerThinkEP4Unit(void);
void _ZN9CUtilGame24updateGoalKickTakerThinkEP4Unit(void);
void _ZN9CUtilGame24updateUnitSetPieceMotionEP4Unit(void);
void _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil(void);
void _ZN9CUtilGame25findNearestTeamOutfielderEill(void);
void _ZN9CUtilGame25isBallGroundTypeCatchableEh(void);
void _ZN9CUtilGame25updateUnitWaypointArrivalEP4Unit(void);
void _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit(void);
void _ZN9CUtilGame26updateCornerKickTakerThinkEP4Unit(void);
void _ZN9CUtilGame26updateKickoffIdleUnitThinkEP4Unit(void);
void _ZN9CUtilGame29updateDirectFreeKickUnitThinkEP4Unit(void);
}

#ifdef NONMATCHING
BOOL CUtilGame::calcBallInterceptPoint(Unit *unit, BallState *ball, FieldPos *outPos, BOOL arg4)
{
    (void)unit; (void)ball; (void)outPos; (void)arg4;
    return FALSE;
}
#else
asm BOOL CUtilGame::calcBallInterceptPoint(Unit *unit, BallState *ball, FieldPos *outPos, BOOL arg4)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    ldr r7, [sp, #0x38]
    movs r9, r1
    mov r10, r0
    mov r11, #0
    mov r8, r2
    mov r6, r3
    addeq sp, sp, #0x14
    moveq r0, r11
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r8, #0x48]
    bl _Z7GetUniti
    mov r4, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r2, #1
    mov r0, r10
    mov r1, r8
    str r2, [sp, #0xc]
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    mov r5, r0
    ldrb r1, [r8, #0x58]
    mov r0, r10
    str r11, [sp, #0x10]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    cmpne r5, #0
    addne sp, sp, #0x14
    movne r0, r11
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r10, #0x328]
    cmp r0, #0
    bne cbip_L0
    mov r0, r10
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    beq cbip_L1
cbip_L0:
    add sp, sp, #0x14
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
cbip_L1:
    ldrsh r0, [r9, #0x94]
    ldr r1, [r8, #0x4c]
    cmp r1, r0
    bne cbip_L3
    ldrb r0, [r8, #0x5e]
    cmp r0, #1
    beq cbip_L2
    ldrb r1, [r8, #0x58]
    mov r0, r10
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    bne cbip_L3
    cmp r5, #0
    beq cbip_L3
cbip_L2:
    add sp, sp, #0x14
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
cbip_L3:
    mov r0, r9
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    addne sp, sp, #0x14
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r4, #0
    beq cbip_L4
    mov r0, r4
    mov r1, r9
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    addne sp, sp, #0x14
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    addne sp, sp, #0x14
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
cbip_L4:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    addne sp, sp, #0x14
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r11, sp, #0x10
    mov r3, r6
    mov r0, r10
    mov r1, r8
    mov r2, r9
    str r11, [sp]
    mov r6, #1
    str r6, [sp, #4]
    bl _ZN9CUtilGame22updateUnitActionMotionEP4Unit
    cmp r0, #0
    addeq sp, sp, #0x14
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r4, #0
    ldrne r0, [sp, #0x10]
    cmpne r0, #0x28000
    addlt sp, sp, #0x14
    movlt r0, r6
    ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    str r0, [sp, #8]
    mov r6, #0
    mvn r11, #0x80000000
cbip_L5:
    ldr r1, [sp, #8]
    mov r0, r10
    mov r2, r6
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq cbip_L10
    mov r0, r10
    mov r1, r9
    mov r2, r4
    bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
    cmp r0, #0
    bne cbip_L10
    mov r0, r4
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne cbip_L10
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
    cmp r0, #0
    beq cbip_L10
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq cbip_L7
    cmp r5, #0
    ldr r1, [r4, #0x84]
    mov r0, r10
    beq cbip_L6
    add r2, r8, #0x18
    b cbip_L8
cbip_L6:
    mov r2, r8
    b cbip_L8
cbip_L7:
    ldr r0, [r4, #0x88]
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    movne r0, r11
    bne cbip_L9
    ldr r1, [r4, #0x84]
    ldr r2, [r4, #0x88]
    mov r0, r10
cbip_L8:
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
cbip_L9:
    ldr r1, [sp, #0x10]
    cmp r0, r1
    movlt r0, #0
    strlt r0, [sp, #0xc]
    blt cbip_L10
    cmp r0, #0x28000
    ble cbip_L10
    cmp r7, #0
    beq cbip_L10
    mov r0, r10
    mov r1, r4
    mov r2, #1
    bl _ZN9CUtilGame20resetUnitThinkActionEP4Uniti
cbip_L10:
    add r6, r6, #1
    cmp r6, #0xb
    blt cbip_L5
    ldr r0, [sp, #0xc]
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::assignBallInterceptThink(Unit *unit, BallState *ball)
{
    (void)unit; (void)ball;
    return FALSE;
}
#else
asm BOOL CUtilGame::assignBallInterceptThink(Unit *unit, BallState *ball)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x14
    mov r4, #1
    add r3, sp, #0xc
    mov r7, r0
    mov r6, r1
    mov r8, r2
    str r4, [sp]
    bl _ZN9CUtilGame22calcBallInterceptPointEP4UnitP9BallStateP8FieldPosi
    movs r4, r0
    mov r0, r7
    mov r1, r6
    beq abit_L4
    bl _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
    cmp r0, #0
    beq abit_L3
    mov r5, #0x11
    ldr r0, [r8, #0x4c]
    sub r1, r5, #0x12
    cmp r0, r1
    ble abit_L0
    ldrsh r1, [r6, #0x94]
    bl _Z10IsSameTeamii
    cmp r0, #0
    movne r5, #0x10
    bne abit_L2
abit_L0:
    ldr r0, [r6, #0x88]
    ldrb r0, [r0, #0x89]
    cmp r0, #8
    bge abit_L1
    mov r0, r6
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x33
    bne abit_L2
abit_L1:
    mov r5, #0x33
abit_L2:
    mov r12, #0
    add r0, sp, #0xc
    stmia sp, {r0, r12}
    mov r0, r7
    mov r1, r6
    mov r2, r5
    sub r3, r12, #1
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    b abit_L5
abit_L3:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    b abit_L5
abit_L4:
    mov r2, #0
    bl _ZN9CUtilGame20resetUnitThinkActionEP4Uniti
abit_L5:
    mov r0, r4
    add sp, sp, #0x14
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateUnitSetPieceMotion(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateUnitSetPieceMotion(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x10
    mov r8, r1
    mov r9, r0
    mov r0, r8
    bl _ZN4Unit12isFieldFlag8Ev
    cmp r0, #0
    addeq sp, sp, #0x10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r5, r0
    ldr r0, =gLogicThink
    mov r1, r8
    ldr r6, [r8, #0x88]
    bl _ZN11CLogicThink17updateUnitStaminaEP4Unit
    mov r4, #1
    mov r0, r8
    mov r1, r4
    mov r7, #0
    bl _ZN4Unit13addFieldFlagsEt
    mov r0, r8
    bl _ZN4Unit12isFieldFlag2Ev
    cmp r0, #0
    beq uusm_L2
    mov r0, r8
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    addne sp, sp, #0x10
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r8
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    mov r0, r9
    mov r1, r8
    bne uusm_L0
    bl _ZN9CUtilGame18faceUnitTowardBallEP4Unit
    b uusm_L1
uusm_L0:
    bl _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit
uusm_L1:
    ldr r0, [r8, #0x84]
    mov r4, #0
    ldrb r3, [r0, #0x1a]
    ldrb r2, [r0, #0x1d]
    ldr r0, =g3DFieldSprite
    mov r1, r8
    str r4, [sp]
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
uusm_L2:
    ldrh r0, [r5, #0x12]
    tst r0, #8
    bne uusm_L3
    ldr r1, [r8, #0x88]
    mov r0, r8
    strb r4, [r1, #0x2f]
    mov r1, #2
    bl _ZN4Unit13addFieldFlagsEt
    ldr r1, [r8, #0x84]
    ldr r0, =g3DFieldSprite
    ldrb r3, [r1, #0x1a]
    ldrb r2, [r1, #0x1d]
    mov r1, r8
    str r7, [sp]
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
uusm_L3:
    ldrb r0, [r5, #0xd]
    cmp r0, #4
    beq uusm_L4
    cmp r0, #5
    addne sp, sp, #0x10
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
uusm_L4:
    mov r0, r8
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    ldrne r0, [r6, #8]
    cmpne r0, #0x80000000
    ldrne r0, [r6, #0xc]
    cmpne r0, #0x80000000
    beq uusm_L6
    ldrh r0, [r5, #0x12]
    tst r0, #2
    beq uusm_L5
    mov r0, r9
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    movne r7, #0x20
uusm_L5:
    mov r0, r9
    bl _ZN9CUtilGame14getBallZoneIdxEv
    str r0, [sp]
    mov r0, #1
    str r0, [sp, #4]
    str r0, [sp, #8]
    str r7, [sp, #0xc]
    mov r4, #0
    ldr r1, [r6, #8]
    ldr r2, [r6, #0xc]
    mov r0, r9
    mov r3, r4
    bl _ZN9CUtilGame15launchShootBallElliiiii
    add r0, r6, #8
    bl _Z18InvalidateFieldPosPv
    ldrh r0, [r5, #0x12]
    tst r0, #2
    beq uusm_L6
    mov r0, r9
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    beq uusm_L6
    mov r0, r9
    mov r1, r4
    bl _ZN9CUtilGame10setPkPhaseEi
    mov r0, r9
    bl _ZN9CUtilGame23onSetPieceBallActivatedEv
uusm_L6:
    mov r0, r8
    bl _ZN4Unit12isFieldFlag1Ev
    cmp r0, #0
    addeq sp, sp, #0x10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r0, [r8, #0x84]
    ldrb r0, [r0, #0x1d]
    cmp r0, #0
    addne sp, sp, #0x10
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r8
    mov r1, #2
    bl _ZN4Unit13addFieldFlagsEt
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

u16 CUtilGame::getAngleToBall(fx32 x, fx32 y)
{
    return FX_Atan2Idx(gBall.pos.y - y, gBall.pos.x - x);
}

u8 CUtilGame::getDirToBall(fx32 x, fx32 y)
{
    return AngleToDirection(getAngleToBall(x, y));
}

void CUtilGame::faceUnitTowardBall(Unit *unit)
{
    u16 angle = getAngleToBall(unit->fieldPresence->pos.x, unit->fieldPresence->pos.y);
    if (isUnitActionSpecial(unit)) {
        return;
    }
    unit->fieldPresence->angle = angle;
    unit->fieldPresence->direction = AngleToDirection(angle);
}

void CUtilGame::faceUnitTowardOpponentGoal(Unit *unit)
{
    fx32 x = unit->fieldPresence->pos.x;
    fx32 goalY = getGoalNetDepthY(GetOpponentPitchSide(unit), 0);
    u16 angle = FX_Atan2Idx(goalY - unit->fieldPresence->pos.y, x - unit->fieldPresence->pos.x);
    unit->fieldPresence->angle = angle;
    unit->fieldPresence->direction = AngleToDirection(angle);
}

#ifdef NONMATCHING
BOOL CUtilGame::stepUnitTowardCoord(Unit *unit, FieldPos *outPos, int *outDir, fx32 fromX, fx32 fromY, fx32 toX, fx32 toY)
{
    (void)unit; (void)outPos; (void)outDir; (void)fromX; (void)fromY; (void)toX; (void)toY;
    return FALSE;
}
#else
asm BOOL CUtilGame::stepUnitTowardCoord(Unit *unit, FieldPos *outPos, int *outDir, fx32 fromX, fx32 fromY, fx32 toX, fx32 toY)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    ldr r7, [sp, #0x40]
    ldr r6, [sp, #0x38]
    mov r11, r0
    ldr r5, [sp, #0x3c]
    ldr r4, [sp, #0x34]
    mov r10, r1
    sub r0, r7, r6
    sub r1, r5, r4
    mov r9, r2
    mov r8, r3
    bl FX_Atan2Idx
    str r0, [sp, #4]
    mov r0, r11
    mov r1, r10
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    cmp r9, #0
    ldrne r1, [r10, #0x84]
    mov r4, r0
    ldrne r0, [r1]
    strne r0, [r9]
    ldrne r0, [r1, #4]
    mov r1, r10
    strne r0, [r9, #4]
    mov r0, r11
    bl _ZN9CUtilGame21updateUnitStrideSpeedEP4Unit
    ldr r1, [sp, #4]
    ldr r3, =FX_SinCosTable_
    mov r1, r1, asr #4
    mov r5, r1, lsl #1
    add r1, r5, #1
    mov r2, r1, lsl #1
    mov r1, r5, lsl #1
    mov r5, r0
    ldrsh r2, [r3, r2]
    ldrsh r0, [r3, r1]
    smull r1, r2, r5, r2
    adds r3, r1, #0x800
    smull r1, r0, r5, r0
    adc r2, r2, #0
    adds r1, r1, #0x800
    mov r6, r3, lsr #0xc
    adc r0, r0, #0
    mov r7, r1, lsr #0xc
    cmp r8, #0
    orr r6, r6, r2, lsl #20
    orr r7, r7, r0, lsl #20
    beq sutc_L0
    ldrh r0, [r4, #0x12]
    tst r0, #0x80
    bne sutc_L0
    ldr r0, [sp, #4]
    bl _Z16AngleToDirectiont
    str r0, [r8]
sutc_L0:
    ldr r12, [sp, #0x40]
    ldr r1, [sp, #0x34]
    ldr r2, [sp, #0x38]
    ldr r3, [sp, #0x3c]
    mov r0, r11
    str r12, [sp]
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    cmp r5, r0
    blt sutc_L4
    ldr r1, [sp, #0x3c]
    ldr r0, [sp, #0x40]
    str r1, [r9]
    str r0, [r9, #4]
    cmp r8, #0
    beq sutc_L3
    ldrh r0, [r4, #0x12]
    tst r0, #0x80
    bne sutc_L3
    mov r0, r10
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    ldr r1, [r10, #0x84]
    bne sutc_L1
    mov r0, #0xc000
    b sutc_L2
sutc_L1:
    mov r0, #0x4000
sutc_L2:
    strh r0, [r1, #0x18]
    bl _Z16AngleToDirectiont
    str r0, [r8]
sutc_L3:
    ldrh r0, [r4, #0x12]
    add sp, sp, #8
    tst r0, #0x10
    moveq r0, #1
    movne r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
sutc_L4:
    ldr r1, [sp, #0x34]
    ldr r0, [sp, #0x38]
    add r1, r1, r6
    add r0, r0, r7
    str r1, [r9]
    str r0, [r9, #4]
    mov r0, #0
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::stepUnitAlongPath(Unit *unit, FieldPos *outPos, int *outDir, int *outFlag)
{
    (void)unit; (void)outPos; (void)outDir; (void)outFlag;
}
#else
asm void CUtilGame::stepUnitAlongPath(Unit *unit, FieldPos *outPos, int *outDir, int *outFlag)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    mov r10, r1
    ldr r4, [r10, #0x84]
    str r2, [sp, #8]
    ldr r2, [sp, #0x50]
    str r0, [sp, #4]
    str r3, [sp, #0xc]
    str r2, [sp, #0x50]
    ldmia r4, {r6, r7}
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    ldr r1, [r10, #0x88]
    str r0, [sp, #0x20]
    ldr r0, [sp, #0x50]
    ldrb r9, [r1, #0x84]
    cmp r0, #0
    strne r9, [r0]
    ldr r0, [sp, #8]
    cmp r0, #0
    ldrne r2, [r10, #0x84]
    ldrne r1, [r2]
    strne r1, [r0]
    ldrne r1, [r2, #4]
    strne r1, [r0, #4]
    ldr r0, [r10, #0x88]
    ldr r0, [r0, #0x10]
    str r0, [sp, #0x1c]
    cmp r0, #0
    movlt r0, #0
    strlt r0, [sp, #0x1c]
    mov r0, #0
    ldr r8, [sp, #0x1c]
    str r0, [sp, #0x14]
suap_L0:
    ldr r1, [r10, #0x88]
    ldrsh r0, [r1, #0x86]
    cmp r9, r0
    addne r0, r1, r9, lsl #3
    ldmeqia r1, {r4, r5}
    ldrne r4, [r0, #0x34]
    ldrne r5, [r0, #0x38]
    cmp r4, r6
    cmpeq r5, r7
    ldreq r0, [r10, #0x84]
    ldreqh r0, [r0, #0x18]
    streq r0, [sp, #0x18]
    beq suap_L1
    sub r0, r5, r7
    sub r1, r4, r6
    bl FX_Atan2Idx
    str r0, [sp, #0x18]
suap_L1:
    ldr r0, [sp, #4]
    str r5, [sp]
    mov r1, r6
    mov r2, r7
    mov r3, r4
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    mov r11, r0
    ldr r0, [sp, #4]
    ldr r2, [sp, #0x18]
    mov r1, r10
    mov r3, r8
    bl _ZN9CUtilGame17applyUnitTurnCostEP4Unitil
    cmp r0, #0
    ble suap_L2
    ldr r1, [sp, #0x20]
    sub r8, r8, r0
    ldrh r1, [r1, #0x12]
    tst r1, #0x200
    ldreq r1, [sp, #0x1c]
    subeq r0, r1, r0
    streq r0, [sp, #0x1c]
    moveq r0, #1
    streq r0, [sp, #0x14]
suap_L2:
    cmp r11, r8
    bgt suap_L5
    ldr r1, [r10, #0x88]
    ldrsh r0, [r1, #0x86]
    cmp r9, r0
    bne suap_L4
    ldr r0, [sp, #8]
    stmia r0, {r4, r5}
    ldr r0, [sp, #0x50]
    cmp r0, #0
    strne r9, [r0]
    ldr r0, [sp, #0xc]
    cmp r0, #0
    beq suap_L3
    ldr r0, [sp, #0x20]
    ldrh r0, [r0, #0x12]
    tst r0, #0x80
    bne suap_L3
    ldr r0, [sp, #0x18]
    bl _Z16AngleToDirectiont
    ldr r1, [sp, #0xc]
    str r0, [r1]
suap_L3:
    ldr r1, [r10, #0x88]
    mov r0, #0
    str r0, [r1, #0x14]
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
suap_L4:
    cmp r8, r11
    ble suap_L5
    ldrb r0, [r1, #0x85]
    add r9, r9, #1
    cmp r9, r0
    sublt r8, r8, r11
    movlt r6, r4
    movlt r7, r5
    blt suap_L0
suap_L5:
    ldr r0, [sp, #0x14]
    cmp r0, #0
    bne suap_L6
    ldr r0, [sp, #4]
    mov r1, r10
    bl _ZN9CUtilGame24calcAcceleratedUnitSpeedEP4Unit
    str r0, [sp, #0x1c]
suap_L6:
    ldr r0, [sp, #4]
    ldr r2, [sp, #0x1c]
    mov r1, r10
    bl _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
    ldr r0, [sp, #0x50]
    ldr r2, =FX_SinCosTable_
    cmp r0, #0
    strne r9, [r0]
    ldr r0, [sp, #0x18]
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    mov r3, r1, lsl #1
    mov r1, r0, lsl #1
    ldrsh r3, [r2, r3]
    ldrsh r2, [r2, r1]
    ldr r1, [sp, #0x1c]
    ldr r0, [sp, #0x20]
    smull r11, r3, r1, r3
    mov r12, r1
    smull r2, r1, r12, r2
    adds r12, r11, #0x800
    adc r11, r3, #0
    mov r3, r12, lsr #0xc
    adds r2, r2, #0x800
    orr r3, r3, r11, lsl #20
    ldrh r0, [r0, #0x12]
    adc r1, r1, #0
    mov r11, r2, lsr #0xc
    str r3, [sp, #0x10]
    tst r0, #0x80
    orr r11, r11, r1, lsl #20
    bne suap_L7
    ldr r0, [sp, #0xc]
    ldr r1, [r10, #0x84]
    cmp r0, #0
    ldr r0, [sp, #0x18]
    strh r0, [r1, #0x18]
    beq suap_L7
    ldr r0, [sp, #0x20]
    ldrh r0, [r0, #0x12]
    tst r0, #0x80
    bne suap_L7
    ldr r0, [sp, #0x18]
    bl _Z16AngleToDirectiont
    ldr r1, [sp, #0xc]
    str r0, [r1]
suap_L7:
    mov r0, r10
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    ldr r0, [sp, #4]
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq suap_L14
    ldr r0, [sp, #0x10]
    add r1, r7, r11
    add r0, r6, r0
    str r0, [sp, #0x24]
    mov r0, r10
    str r1, [sp, #0x28]
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    ldr r0, [sp, #4]
    add r2, sp, #0x24
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    beq suap_L14
    mov r0, r10
    bl _Z20GetOpponentPitchSideP4Unit
    ldr r6, =gGoalAreaHome
    cmp r0, #0
    ldrne r6, =gGoalAreaAway
    ldr r5, [sp, #0x24]
    ldr r4, [r6]
    ldmib r6, {r1, r3}
    ldr r2, [sp, #0x28]
    ldr r0, [r6, #0xc]
    sub r7, r5, r4
    sub r3, r3, r5
    sub r1, r2, r1
    cmp r7, r3
    sub r0, r0, r2
    cmplt r7, r1
    cmplt r7, r0
    bge suap_L9
    sub r1, r4, #1
suap_L8:
    ldr r0, [sp, #8]
    str r1, [r0]
    ldr r1, [sp, #0x28]
    b suap_L13
suap_L9:
    cmp r3, r7
    cmplt r3, r1
    cmplt r3, r0
    bge suap_L10
    ldr r0, [r6, #8]
    add r1, r0, #1
    b suap_L8
suap_L10:
    cmp r1, r7
    cmplt r1, r3
    cmplt r1, r0
    bge suap_L11
    ldr r1, [sp, #0x24]
    ldr r0, [sp, #8]
    str r1, [r0]
    ldr r0, [r6, #4]
    sub r1, r0, #1
    b suap_L12
suap_L11:
    ldr r1, [sp, #0x24]
    ldr r0, [sp, #8]
    str r1, [r0]
    ldr r0, [r6, #0xc]
    add r1, r0, #1
suap_L12:
    ldr r0, [sp, #8]
suap_L13:
    str r1, [r0, #4]
    add sp, sp, #0x2c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
suap_L14:
    ldr r0, [sp, #4]
    mov r1, r6
    mov r2, r7
    mov r3, r4
    str r5, [sp]
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    cmp r8, r0
    blt suap_L16
    ldr r0, [sp, #8]
    mov r1, #0
    stmia r0, {r4, r5}
    ldr r0, [r10, #0x88]
    ldrb r0, [r0, #0x85]
    cmp r9, r0
    blt suap_L15
    ldr r0, [sp, #0x20]
    ldrh r0, [r0, #0x12]
    tst r0, #0x10
    moveq r1, #1
suap_L15:
    mov r0, #1
    cmp r1, #0
    add sp, sp, #0x2c
    moveq r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
suap_L16:
    ldr r0, [sp, #0x10]
    add r1, r7, r11
    add r2, r6, r0
    ldr r0, [sp, #8]
    str r2, [r0]
    str r1, [r0, #4]
    mov r0, #0
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateUnitWaypointArrival(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateUnitWaypointArrival(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r7, #0
    mov r5, r2
    mov r2, r7
    mov r8, r0
    mov r6, r1
    mov r4, r3
    bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
    mov r11, r0
    mov r0, #0x7b
    umull r3, r2, r11, r0
    mov r1, r11, asr #0x1f
    mla r2, r1, r0, r2
    adds r3, r3, #0x800
    adc r1, r2, #0
    mov r9, r3, lsr #0xc
    orr r9, r9, r1, lsl #20
    mov r0, r8
    mov r1, r6
    mov r10, #0x800
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    str r0, [sp, #4]
    ldr r2, [r6, #0x84]
    mov r0, r6
    ldr r1, [r6, #0x88]
    ldrh r8, [r2, #0x18]
    ldr r1, [r1, #0x10]
    mov r2, r11
    sub r1, r1, r9
    bl SetUnitMoveSpeedWithLimit
    ldr r2, [r6, #0x88]
    ldr r0, [r2, #0x10]
    cmp r0, #0
    bgt uuwa_L0
    str r7, [r2, #0x10]
    ldr r0, [r6, #0x88]
    ldr r1, [sp, #0x30]
    str r7, [r0, #0x18]
    ldr r3, [r6, #0x84]
    add sp, sp, #8
    ldr r2, [r3]
    mov r0, #1
    str r2, [r5]
    ldr r2, [r3, #4]
    str r2, [r5, #4]
    ldr r2, [r6, #0x88]
    ldrb r2, [r2, #0x85]
    str r2, [r1]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
uuwa_L0:
    mov r0, r8, asr #4
    mov r1, r0, lsl #1
    rsb r0, r9, #0
    str r0, [r2, #0x18]
    add r2, r1, #1
    ldr r0, [r6, #0x88]
    ldr r3, =FX_SinCosTable_
    mov r2, r2, lsl #1
    mov r1, r1, lsl #1
    ldrsh r2, [r3, r2]
    ldr r9, [r0, #0x10]
    ldrsh r0, [r3, r1]
    smull r1, r12, r9, r2
    adds r1, r1, r10
    smull r3, r2, r9, r0
    adc r0, r12, r7
    adds r3, r3, r10
    mov r10, r1, lsr #0xc
    adc r1, r2, r7
    mov r7, r3, lsr #0xc
    cmp r4, #0
    orr r10, r10, r0, lsl #20
    orr r7, r7, r1, lsl #20
    beq uuwa_L1
    ldr r0, [sp, #4]
    ldrh r0, [r0, #0x12]
    tst r0, #0x80
    bne uuwa_L1
    mov r0, r8
    bl _Z16AngleToDirectiont
    str r0, [r4]
uuwa_L1:
    ldr r1, [r6, #0x84]
    mov r0, r6
    ldr r2, [r1]
    mov r1, #4
    add r2, r10, r2
    str r2, [r5]
    ldr r2, [r6, #0x84]
    ldr r2, [r2, #4]
    add r2, r7, r2
    str r2, [r5, #4]
    bl _ZN4Unit13addFieldFlagsEt
    ldr r0, =0x000004CD
    mov r1, r11, asr #0x1f
    umull r3, r2, r11, r0
    adds r3, r3, #0x800
    mla r2, r1, r0, r2
    adc r0, r2, #0
    mov r1, r3, lsr #0xc
    orr r1, r1, r0, lsl #20
    cmp r9, r1
    mov r2, #0
    bge uuwa_L2
    ldr r0, =g3DFieldSprite
    str r2, [sp]
    ldr r0, [r0]
    ldr r3, [r4]
    mov r1, r6
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
uuwa_L2:
    mov r0, #0
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

static fx32 CalcMovementAcceleration(CUtilGame *game, Unit *unit, fx32 *speedLimit)
{
    fx32 limit = game->calcUnitMaxMoveSpeed(unit, FALSE);
    *speedLimit = limit;
    fx32 delta = game->calcAcceleratedUnitSpeed(unit, limit) - unit->thinkState->moveSpeed;
    fx32 step = game->calcUnitAccelStep(limit);
    if (delta < step) {
        delta = step;
    }
    return delta > limit ? limit : delta;
}

#ifdef NONMATCHING
void CUtilGame::updateUnitThinkMovement(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateUnitThinkMovement(Unit *unit)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x44
    mov r9, r1
    ldr r5, [r9, #0x88]
    mov r4, #0
    str r4, [r5, #0x18]
    str r3, [sp, #0x14]
    mov r10, r0
    mov r8, r2
    ldr r7, [sp, #0x68]
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    str r0, [sp, #0x38]
    ldr r0, [sp, #0x14]
    ldr r1, [r9, #0x84]
    cmp r0, #0
    ldr r0, [r1]
    str r0, [sp, #0x34]
    ldr r0, [r1, #4]
    ldrneb r1, [r1, #0x1a]
    str r0, [sp, #0x30]
    ldrne r0, [sp, #0x14]
    strne r1, [r0]
    ldr r0, [r9, #0x88]
    cmp r7, #0
    ldrb r0, [r0, #0x84]
    strne r0, [r7]
    cmp r8, #0
    ldrne r1, [r9, #0x84]
    str r0, [sp, #0x28]
    ldrne r0, [r1]
    strne r0, [r8]
    ldrne r0, [r1, #4]
    strne r0, [r8, #4]
    ldr r0, [r9, #0x84]
    ldrb r0, [r0, #0x1d]
    cmp r0, #8
    addeq sp, sp, #0x44
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x2d
    addeq sp, sp, #0x44
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x2b
    mov r0, r9
    bne uutm_L0
    mov r1, #0x10
    bl _ZN4Unit16removeFieldFlagsEt
    ldr r3, [sp, #0x14]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    str r7, [sp]
    bl _ZN9CUtilGame25updateUnitWaypointArrivalEP4Unit
    add sp, sp, #0x44
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L0:
    bl _ZN4Unit9isStunnedEv
    cmp r0, #0
    beq uutm_L2
    ldr r1, [sp, #0x38]
    mov r0, r10
    bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
    cmp r0, #0
    bne uutm_L1
    mov r0, r9
    bl _ZN4Unit13isFieldFlag20Ev
    cmp r0, #0
    beq uutm_L2
uutm_L1:
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame19shouldUnitChaseBallEi
    cmp r0, #0
    bne uutm_L2
    mov r0, r9
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne uutm_L2
    ldr r3, [sp, #0x14]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    str r7, [sp]
    bl _ZN9CUtilGame25updateUnitWaypointArrivalEP4Unit
    add sp, sp, #0x44
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L2:
    ldr r0, [sp, #0x38]
    ldrh r0, [r0, #0x12]
    tst r0, #1
    beq uutm_L3
    mov r0, r9
    bl _ZN4Unit12isFieldFlag4Ev
    cmp r0, #0
    beq uutm_L3
    ldr r1, [r9, #0x84]
    ldrb r0, [r1, #0x1d]
    cmp r0, #0
    bne uutm_L3
    ldr r0, [r1]
    cmp r7, #0
    str r0, [r8]
    ldr r0, [r1, #4]
    add sp, sp, #0x44
    str r0, [r8, #4]
    ldrne r0, [r9, #0x88]
    ldrneb r0, [r0, #0x84]
    strne r0, [r7]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L3:
    ldr r0, [sp, #0x38]
    ldrh r0, [r0, #0x12]
    tst r0, #4
    beq uutm_L5
    ldr r2, [sp, #0x38]
    mov r0, r10
    mov r1, r9
    mov r3, r8
    bl _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos
    cmp r0, #0
    ldrne r1, [r9, #0x88]
    ldrne r0, [r8]
    strne r0, [r1]
    ldrne r0, [r8, #4]
    strne r0, [r1, #4]
    bne uutm_L4
    mov r0, r8
    bl _Z18InvalidateFieldPosPv
uutm_L4:
    ldr r11, [r8]
    ldr r4, [r8, #4]
    b uutm_L8
uutm_L5:
    mov r0, r9
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq uutm_L7
    ldr r2, [sp, #0x38]
    mov r0, r10
    mov r1, r9
    mov r3, r8
    bl _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos
    cmp r0, #0
    bne uutm_L6
    mov r0, r8
    bl _Z18InvalidateFieldPosPv
uutm_L6:
    b uutm_L4
uutm_L7:
    ldr r0, [r9, #0x88]
    ldr r11, [r0]
    ldr r4, [r0, #4]
uutm_L8:
    ldr r0, [sp, #0x38]
    ldrh r0, [r0, #0x12]
    tst r0, #0x100
    beq uutm_L9
    mov r0, r9
    bl _ZN4Unit12isFieldFlag4Ev
    cmp r0, #0
    bne uutm_L9
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame21calcUnitTurnStepAngleEP4Unitt
    cmp r0, #0
    beq uutm_L9
    ldr r1, [r9, #0x84]
    mov r0, r10
    ldr r2, [r1, #4]
    ldr r1, [r1]
    bl _ZN9CUtilGame12getDirToBallEll
    mov r4, #0
    mov r3, r0
    ldr r0, [sp, #0x38]
    str r4, [sp]
    ldr r1, =g3DFieldSprite
    ldrb r2, [r0, #0xa]
    ldr r0, [r1]
    mov r1, r9
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x44
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L9:
    mov r0, r9
    mov r1, #4
    bl _ZN4Unit13addFieldFlagsEt
    cmp r11, #0x80000000
    beq uutm_L10
    cmp r4, #0x80000000
    bne uutm_L12
uutm_L10:
    ldr r2, [r9, #0x84]
    mov r0, r9
    ldr r1, [r2]
    mov r4, #0
    str r1, [r8]
    ldr r1, [r2, #4]
    str r1, [r8, #4]
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq uutm_L11
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
uutm_L11:
    cmp r7, #0
    ldrne r0, [r9, #0x88]
    add sp, sp, #0x44
    ldrneb r0, [r0, #0x84]
    strne r0, [r7]
    ldr r0, [r9, #0x88]
    str r4, [r0, #0x10]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L12:
    mov r2, #0x28000
    mov r0, r11
    mov r1, r4
    mov r3, r2
    bl _Z18ClampAngleDiffStepPttt
    cmp r0, #0
    bne uutm_L13
    mov r0, r9
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne uutm_L13
    ldr r2, [r9, #0x84]
    cmp r7, #0
    ldr r1, [r2]
    mov r0, #0
    str r1, [r8]
    ldr r1, [r2, #4]
    add sp, sp, #0x44
    str r1, [r8, #4]
    ldrne r1, [r9, #0x88]
    ldrneb r1, [r1, #0x84]
    strne r1, [r7]
    ldr r1, [r9, #0x88]
    str r0, [r1, #0x10]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L13:
    ldr r0, [sp, #0x38]
    ldrh r0, [r0, #0x12]
    tst r0, #0x20
    beq uutm_L16
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isUnitStaminaLowEP4Unit
    cmp r0, #0
    bne uutm_L16
    ldr r0, [r9, #0x88]
    ldrsh r0, [r0, #0x28]
    cmp r0, #0
    ble uutm_L16
    ldr r0, [sp, #0x34]
    cmp r11, r0
    bne uutm_L14
    ldr r0, [sp, #0x30]
    cmp r4, r0
    beq uutm_L16
uutm_L14:
    mov r0, r9
    bl _ZN4Unit13isFieldFlag10Ev
    cmp r0, #0
    bne uutm_L16
    mov r0, r10
    mov r1, r9
    mov r2, #1
    bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
    mov r6, r0
    ldr r2, [r9, #0x88]
    mov r0, r10
    ldrsh r5, [r2, #0x28]
    mov r1, r9
    bl _ZN9CUtilGame21isBallApproachingUnitEP4Unit
    mul r1, r6, r5
    cmp r1, r0
    blt uutm_L15
    mov r0, r9
    mov r1, #0x10
    bl _ZN4Unit13addFieldFlagsEt
uutm_L15:
    ldr r1, [r9, #0x88]
    ldrsh r0, [r1, #0x28]
    sub r0, r0, #1
    strh r0, [r1, #0x28]
    b uutm_L17
uutm_L16:
    mov r0, r9
    bl _ZN4Unit13isFieldFlag10Ev
    cmp r0, #0
    beq uutm_L17
    ldr r0, [sp, #0x34]
    cmp r11, r0
    ldreq r0, [sp, #0x30]
    cmpeq r4, r0
    bne uutm_L17
    mov r0, r9
    mov r1, #0x10
    bl _ZN4Unit16removeFieldFlagsEt
    ldr r1, [r9, #0x88]
    mov r0, #0
    str r0, [r1, #0x10]
uutm_L17:
    mov r0, r9
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq uutm_L18
    ldr r3, [sp, #0x14]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    str r7, [sp]
    bl _ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_
    add sp, sp, #0x44
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L18:
    ldr r0, [sp, #0x30]
    cmp r4, r0
    ldreq r0, [sp, #0x34]
    cmpeq r11, r0
    ldreq r1, [r9, #0x88]
    moveq r0, #0
    streq r0, [r1, #0x10]
    addeq sp, sp, #0x44
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r2, [r9, #0x84]
    ldrb r0, [r2, #0x1d]
    cmp r0, #9
    bne uutm_L19
    ldr r0, [sp, #0x34]
    str r7, [sp]
    str r0, [sp, #4]
    ldr r0, [sp, #0x30]
    ldr r3, [sp, #0x14]
    str r0, [sp, #8]
    str r11, [sp, #0xc]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    str r4, [sp, #0x10]
    bl _ZN9CUtilGame19stepUnitTowardCoordEP4UnitP8FieldPosPillll
    add sp, sp, #0x44
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L19:
    ldrh r2, [r2, #0x18]
    ldr r0, [sp, #0x30]
    ldr r1, [sp, #0x34]
    sub r0, r4, r0
    sub r1, r11, r1
    str r2, [sp, #0x20]
    bl FX_Atan2Idx
    str r0, [sp, #0x1c]
    add r2, sp, #0x18
    mov r0, r10
    mov r1, r9
    bl CalcMovementAcceleration
    mov r6, r0
    ldr r1, [sp, #0x1c]
    ldr r0, [sp, #0x20]
    ldr r2, =0x0000038E
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    bne uutm_L21
    ldr r0, [r9, #0x84]
    ldrb r0, [r0, #0x1d]
    cmp r0, #7
    bne uutm_L22
uutm_L21:
    ldr r0, [sp, #0x1c]
    str r0, [sp, #0x24]
    ldr r0, [r9, #0x88]
    ldr r0, [r0, #0x10]
    add r5, r6, r0
    ldr r0, [sp, #0x18]
    cmp r5, r0
    movgt r5, r0
    b uutm_L23
uutm_L22:
    ldr r0, [r9, #0x88]
    ldr r12, =FX_SinCosTable_
    ldr r5, [r0, #0x10]
    ldr r0, [sp, #0x18]
    add r1, r5, r6
    cmp r1, r0
    subgt r5, r0, r6
    ldr r0, [sp, #0x20]
    cmp r5, #0
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    mov r2, r1, lsl #1
    mov r1, r0, lsl #1
    movle r5, r6, asr #4
    ldrsh r2, [r12, r2]
    ldrsh r1, [r12, r1]
    suble r6, r6, r6, asr #4
    smull r3, r2, r5, r2
    ldr r0, [sp, #0x1c]
    cmp r6, #0
    movle r6, #0
    adds r3, r3, #0x800
    mov r0, r0, asr #4
    smull r1, lr, r5, r1
    adc r2, r2, #0
    mov r3, r3, lsr #0xc
    adds r1, r1, #0x800
    orr r3, r3, r2, lsl #20
    mov r0, r0, lsl #1
    adc r2, lr, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r2, lsl #20
    add r2, r0, #1
    mov r2, r2, lsl #1
    mov r0, r0, lsl #1
    ldrsh r2, [r12, r2]
    ldrsh r0, [r12, r0]
    smull r12, r5, r6, r2
    smull r2, r0, r6, r0
    adds r6, r12, #0x800
    adc r5, r5, #0
    adds r2, r2, #0x800
    mov r6, r6, lsr #0xc
    orr r6, r6, r5, lsl #20
    adc r0, r0, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r0, lsl #20
    add r5, r3, r6
    add r6, r1, r2
    mov r0, r6
    mov r1, r5
    bl FX_Atan2Idx
    cmp r5, #0
    rsblt r5, r5, #0
    cmp r6, #0
    rsblt r6, r6, #0
    smull r3, r2, r6, r6
    adds r3, r3, #0x800
    str r0, [sp, #0x24]
    smull r1, r0, r5, r5
    adc r2, r2, #0
    adds r1, r1, #0x800
    mov r3, r3, lsr #0xc
    orr r3, r3, r2, lsl #20
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    mov r0, r3, asr #4
    add r0, r0, r1, asr #4
    bl FX_Sqrt
    mov r5, r0, lsl #2
uutm_L23:
    ldr r0, [sp, #0x18]
    ldr r1, [sp, #0x34]
    cmp r5, r0
    movgt r5, r0
    ldr r2, [sp, #0x30]
    str r4, [sp]
    mov r0, r10
    mov r3, r11
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    str r0, [sp, #0x2c]
    ldr r0, [sp, #0x24]
    ldr r1, [sp, #0x1c]
    bl _Z18CalcStepAngleDeltaP8FieldPosS0_t
    ldr r1, [r9, #0x84]
    ldrb r1, [r1, #0x1d]
    cmp r1, #7
    ldrne r1, [sp, #0x2c]
    cmpne r1, r5, lsl #2
    bge uutm_L26
    rsb r2, r0, #0
    cmp r0, #0
    ldr r1, =0x00000AAA
    movge r2, r0
    cmp r2, r1
    ble uutm_L26
    cmp r0, #0
    mov r0, r5, asr #2
    add r5, r0, r0, lsl #1
    ble uutm_L24
    ldr r0, [sp, #0x24]
    add r0, r0, #0x31c
    add r0, r0, #0x400
    b uutm_L25
uutm_L24:
    ldr r0, [sp, #0x24]
    add r0, r0, #0xe4
    add r0, r0, #0xf800
uutm_L25:
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    str r0, [sp, #0x24]
uutm_L26:
    mov r0, r9
    mov r1, r5
    ldr r2, [sp, #0x18]
    bl SetUnitMoveSpeedWithLimit
    ldr r1, [r9, #0x84]
    ldr r0, [sp, #0x24]
    cmp r7, #0
    strh r0, [r1, #0x18]
    ldrne r0, [sp, #0x28]
    ldr r3, =FX_SinCosTable_
    strne r0, [r7]
    ldr r0, [sp, #0x24]
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    mov r2, r1, lsl #1
    mov r1, r0, lsl #1
    ldrsh r2, [r3, r2]
    ldrsh r1, [r3, r1]
    mov r0, r9
    smull r3, r2, r5, r2
    adds r3, r3, #0x800
    adc r2, r2, #0
    mov r7, r3, lsr #0xc
    orr r7, r7, r2, lsl #20
    smull r2, r1, r5, r1
    adds r2, r2, #0x800
    adc r1, r1, #0
    mov r6, r2, lsr #0xc
    orr r6, r6, r1, lsl #20
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq uutm_L30
    ldr r0, [sp, #0x34]
    add r0, r0, r7
    str r0, [sp, #0x3c]
    ldr r0, [sp, #0x30]
    add r0, r0, r6
    str r0, [sp, #0x40]
    mov r0, r9
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r10
    add r2, sp, #0x3c
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    beq uutm_L30
    mov r0, r9
    bl _Z20GetOpponentPitchSideP4Unit
    ldr r6, =gGoalAreaHome
    cmp r0, #0
    ldrne r6, =gGoalAreaAway
    ldr r5, [sp, #0x3c]
    ldr r4, [r6]
    ldmib r6, {r1, r3}
    ldr r2, [sp, #0x40]
    ldr r0, [r6, #0xc]
    sub r7, r5, r4
    sub r3, r3, r5
    sub r1, r2, r1
    cmp r7, r3
    sub r0, r0, r2
    cmplt r7, r1
    cmplt r7, r0
    sublt r0, r4, #1
    strlt r0, [r8]
    ldrlt r0, [sp, #0x40]
    strlt r0, [r8, #4]
    blt uutm_L29
    cmp r3, r7
    cmplt r3, r1
    cmplt r3, r0
    bge uutm_L27
    ldr r0, [r6, #8]
    add r0, r0, #1
    str r0, [r8]
    ldr r0, [sp, #0x40]
    b uutm_L28
uutm_L27:
    cmp r1, r7
    cmplt r1, r3
    cmplt r1, r0
    ldrge r0, [sp, #0x3c]
    strge r0, [r8]
    ldrge r0, [r6, #0xc]
    addge r0, r0, #1
    strge r0, [r8, #4]
    bge uutm_L29
    ldr r0, [sp, #0x3c]
    str r0, [r8]
    ldr r0, [r6, #4]
    sub r0, r0, #1
uutm_L28:
    str r0, [r8, #4]
uutm_L29:
    add sp, sp, #0x44
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L30:
    ldr r0, [sp, #0x2c]
    cmp r5, r0
    blt uutm_L33
    ldr r0, [sp, #0x14]
    str r11, [r8]
    str r4, [r8, #4]
    cmp r0, #0
    beq uutm_L31
    ldr r0, [sp, #0x38]
    ldrh r0, [r0, #0x12]
    tst r0, #0x80
    bne uutm_L31
    ldr r0, [sp, #0x1c]
    bl _Z16AngleToDirectiont
    ldr r1, [sp, #0x14]
    str r0, [r1]
uutm_L31:
    ldr r0, [r9, #0x88]
    mov r2, #0
    ldrb r1, [r0, #0x85]
    ldr r0, [sp, #0x28]
    cmp r0, r1
    blt uutm_L32
    ldr r0, [sp, #0x38]
    ldrh r0, [r0, #0x12]
    tst r0, #0x10
    moveq r2, #1
uutm_L32:
    mov r0, #1
    cmp r2, #0
    add sp, sp, #0x44
    moveq r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
uutm_L33:
    ldr r0, [sp, #0x14]
    cmp r0, #0
    beq uutm_L34
    ldr r0, [sp, #0x38]
    ldrh r0, [r0, #0x12]
    tst r0, #0x80
    bne uutm_L34
    ldr r0, [sp, #0x24]
    bl _Z16AngleToDirectiont
    ldr r1, [sp, #0x14]
    str r0, [r1]
uutm_L34:
    ldr r0, [sp, #0x34]
    add r1, r0, r7
    ldr r0, [sp, #0x30]
    str r1, [r8]
    add r0, r0, r6
    str r0, [r8, #4]
    mov r0, #0
    add sp, sp, #0x44
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateUnitBallPossessionThink(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateUnitBallPossessionThink(Unit *unit)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x14
    mov r7, r1
    mov r8, r0
    mov r0, r7
    ldr r9, =g3DFieldSprite
    mov r4, #0
    bl _ZN4Unit12isFieldFlag8Ev
    cmp r0, #0
    addne sp, sp, #0x14
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, pc}
    add r6, sp, #0xc
    mov r0, r6
    bl _Z18InvalidateFieldPosPv
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r5, r0
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
    add r1, sp, #4
    str r1, [sp]
    mov r2, r6
    mov r0, r8
    mov r1, r7
    add r3, sp, #8
    bl _ZN9CUtilGame23updateUnitThinkMovementEP4Unit
    cmp r0, #0
    mov r6, #1
    ldr r2, [r7, #0x84]
    ldr r1, [sp, #0x10]
    ldr r0, [sp, #0xc]
    moveq r6, r4
    stmia r2, {r0, r1}
    ldrh r0, [r5, #0x12]
    tst r0, #0x80
    ldrne r0, [r7, #0x84]
    ldrneb r0, [r0, #0x1a]
    strne r0, [sp, #8]
    bne uubp_L0
    ldr r1, [sp, #8]
    mov r0, r7
    and r1, r1, #7
    mov r2, #0
    bl _ZN4Unit12setDirectionEhi
uubp_L0:
    ldr r1, [sp, #4]
    ldr r0, [r7, #0x88]
    cmp r6, #0
    strb r1, [r0, #0x84]
    beq uubp_L1
    mov r0, r7
    mov r1, #8
    bl _ZN4Unit13addFieldFlagsEt
    ldrsh r0, [r5]
    cmp r0, #0xa
    bne uubp_L1
    mov r0, r7
    bl _ZN4Unit14clearWaypointsEv
uubp_L1:
    cmp r6, #0
    beq uubp_L3
    ldrh r0, [r5, #0x12]
    tst r0, #0x10
    bne uubp_L3
    tst r0, #8
    beq uubp_L2
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame24updateUnitSetPieceMotionEP4Unit
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
uubp_L2:
    str r4, [sp]
    ldrb r2, [r5, #0xa]
    ldr r0, [r9]
    ldr r3, [sp, #8]
    mov r1, r7
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
uubp_L3:
    ldr r0, [r7, #0x84]
    ldrb r0, [r0, #0x1d]
    cmp r0, #2
    cmpne r0, #3
    cmpne r0, #8
    bne uubp_L4
    ldr r0, [r7, #0x84]
    mov r1, r7
    ldrb r2, [r0, #0x1d]
    str r4, [sp]
    ldr r0, [r9]
    ldr r3, [sp, #8]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
uubp_L4:
    mov r0, r7
    bl _ZN4Unit12isFieldFlag4Ev
    cmp r0, #0
    bne uubp_L5
    str r4, [sp]
    ldrb r2, [r5, #0xa]
    ldr r0, [r9]
    ldr r3, [sp, #8]
    mov r1, r7
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
uubp_L5:
    ldrb r0, [r5, #0xb]
    cmp r0, #9
    bne uubp_L6
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    streq r4, [sp, #8]
    movne r0, #4
    strne r0, [sp, #8]
uubp_L6:
    cmp r6, #0
    str r4, [sp]
    bne uubp_L7
    ldrb r2, [r5, #0xb]
    ldr r0, [r9]
    ldr r3, [sp, #8]
    mov r1, r7
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
uubp_L7:
    ldrb r2, [r5, #0xa]
    ldr r0, [r9]
    ldr r3, [sp, #8]
    mov r1, r7
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::assignUnitLooseBallChase(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::assignUnitLooseBallChase(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #0xc
    mov r5, r1
    mov r6, r0
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r4, r0
    mov r0, r5
    bl _ZN4Unit13isFieldFlag20Ev
    mov r0, r5
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    ldreqsh r0, [r4]
    cmpeq r0, #0xa
    bne aulb_L0
    mov r12, #0
    str r12, [sp]
    mov r2, #2
    str r12, [sp, #4]
    mov r0, r6
    mov r1, r5
    sub r3, r2, #3
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, pc}
aulb_L0:
    mov r0, r5
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    ldrnesh r0, [r4]
    cmpne r0, #0xa
    beq aulb_L1
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionIdleDribbleEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, pc}
aulb_L1:
    ldrb r1, [r4, #8]
    ldr r0, [r5, #0x88]
    mov r2, #1
    strh r1, [r0, #0x20]
    ldr r1, [r5, #0x88]
    ldrb r0, [r1, #0x89]
    cmp r0, #0x32
    movhs r2, #0
    add r0, r0, r2
    strb r0, [r1, #0x89]
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setUnitThinkTarget(Unit *unit, int action, int paramA, FieldPos *destination, FieldPos *kickTarget, int paramD)
{
    (void)unit; (void)action; (void)paramA; (void)destination; (void)kickTarget; (void)paramD;
}
#else
asm void CUtilGame::setUnitThinkTarget(Unit *unit, int action, int paramA, FieldPos *destination, FieldPos *kickTarget, int paramD)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x4c
    ldr r5, =gLogicThink
    str r0, [sp, #0xc]
    mov r10, r1
    mov r0, r5
    mov r9, r2
    str r3, [sp, #0x10]
    ldr r8, [sp, #0x70]
    ldr r7, [sp, #0x74]
    bl _ZN11CLogicThink17updateUnitStaminaEP4Unit
    ldr r3, [r10, #0x84]
    str r0, [sp, #0x40]
    ldrh r1, [r3, #0x16]
    ldr r2, [r5, #0x7d0]
    mov r0, #0x18
    mla r5, r9, r0, r2
    and r0, r1, #0xff00
    mov r2, r0, lsl #0x10
    ldrh r1, [r3, #0x18]
    ldr r4, [r10, #0x88]
    mov r0, r10
    str r1, [sp, #0x30]
    mov r1, r2, lsr #0x10
    str r1, [sp, #0x3c]
    ldr r1, [r4, #0x10]
    str r1, [sp, #0x38]
    ldrh r1, [r4, #0x1e]
    str r1, [sp, #0x34]
    ldrsh r1, [r4, #0x24]
    str r1, [sp, #0x2c]
    ldrsh r1, [r4, #0x22]
    str r1, [sp, #0x28]
    ldrh r1, [r4, #0x2a]
    str r1, [sp, #0x24]
    ldrsh r1, [r4, #0x26]
    str r1, [sp, #0x20]
    ldrb r1, [r4, #0x2d]
    str r1, [sp, #0x1c]
    ldrh r1, [r4, #0x32]
    str r1, [sp, #0x18]
    ldrb r1, [r4, #0x88]
    str r1, [sp, #0x14]
    bl _ZN4Unit14getThinkActionEv
    mov r6, #1
    cmp r9, r0
    moveq r6, #0
    cmp r6, #0
    ldrb r11, [r4, #0x8a]
    ldrne r0, [r10, #0x88]
    movne r1, #0
    strneb r1, [r0, #0x89]
    bne sutt_L0
    ldr r1, [r10, #0x88]
    mov r2, #1
    ldrb r0, [r1, #0x89]
    cmp r0, #0x32
    movhs r2, #0
    add r0, r0, r2
    strb r0, [r1, #0x89]
sutt_L0:
    mov r0, r10
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    cmpne r9, #0
    ldrnesh r0, [r5]
    cmpne r0, #0xa
    beq sutt_L1
    ldrh r0, [r5, #0x12]
    tst r0, #0x400
    addeq sp, sp, #0x4c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    bl _ZN4Unit14clearWaypointsEv
    b sutt_L2
sutt_L1:
    mov r0, r10
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    ldreqsh r0, [r5]
    cmpeq r0, #0xa
    bne sutt_L2
    mov r4, #0
    str r4, [sp]
    mov r2, #2
    str r4, [sp, #4]
    ldr r0, [sp, #0xc]
    mov r1, r10
    sub r3, r2, #3
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x4c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
sutt_L2:
    add r0, sp, #0x44
    bl _Z18InvalidateFieldPosPv
    cmp r8, #0
    ldrne r0, [r8]
    strne r0, [sp, #0x44]
    ldrne r0, [r8, #4]
    strne r0, [sp, #0x48]
    bne sutt_L4
    cmp r6, #0
    beq sutt_L3
    mov r0, r4
    bl _Z18InvalidateFieldPosPv
sutt_L3:
    ldr r0, [sp, #0xc]
    mov r1, r10
    mov r2, r5
    add r3, sp, #0x44
    bl _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos
sutt_L4:
    mov r8, #0
    ldr r0, [r10, #0x88]
    mov r1, r8
    bl _ZN15SUnitThinkState4initEi
    mov r1, r9
    mov r0, r10
    bl _ZN4Unit14setThinkActionEi
    ldr r0, [sp, #0x40]
    strh r8, [r0, #0x1c]
    ldrb r2, [r5, #8]
    ldr r1, [r10, #0x88]
    mvn r0, r11
    strh r2, [r1, #0x20]
    and r1, r0, #0xff
    ldr r3, [r10, #0x88]
    ldr r2, [sp, #0x2c]
    ldr r0, [sp, #0x78]
    strh r2, [r3, #0x24]
    ldr r2, [sp, #0x28]
    ldr r3, [r10, #0x88]
    cmp r0, r2
    ldr r2, [sp, #0x34]
    strh r2, [r3, #0x1e]
    ldr r3, [r10, #0x84]
    ldr r2, [sp, #0x30]
    strh r2, [r3, #0x18]
    ldr r3, [r10, #0x88]
    ldr r2, [sp, #0x20]
    strh r2, [r3, #0x26]
    ldr r3, [r10, #0x88]
    ldr r2, [sp, #0x24]
    strh r2, [r3, #0x2a]
    ldr r3, [r10, #0x88]
    ldr r2, [sp, #0x38]
    str r2, [r3, #0x10]
    ldr r3, [r10, #0x88]
    ldr r2, [sp, #0x18]
    strh r2, [r3, #0x32]
    ldr r3, [r10, #0x88]
    ldr r2, [sp, #0x14]
    strb r2, [r3, #0x88]
    ldrb r2, [r4, #0x8a]
    and r1, r2, r1
    orr r1, r1, r11
    strb r1, [r4, #0x8a]
    ldr r2, [r10, #0x84]
    ldr r1, [sp, #0x3c]
    strh r1, [r2, #0x16]
    ldrle r0, [sp, #0x28]
    cmp r6, #0
    strh r0, [r4, #0x22]
    ldreq r0, [sp, #0x1c]
    streqb r0, [r4, #0x2d]
    ldr r0, [sp, #0x44]
    cmp r7, #0
    str r0, [r4]
    ldr r0, [sp, #0x48]
    str r0, [r4, #4]
    ldrne r0, [r7]
    strne r0, [r4, #8]
    ldrne r0, [r7, #4]
    strne r0, [r4, #0xc]
    bne sutt_L5
    add r0, r4, #8
    bl _Z18InvalidateFieldPosPv
sutt_L5:
    ldr r0, [sp, #0x10]
    mvn r1, #0
    strb r0, [r4, #0x2e]
    ldr r0, [sp, #0x40]
    cmp r6, #0
    strb r1, [r0, #0x1e]
    ldrne r0, [r10, #0x88]
    strneh r1, [r0, #0x86]
    add sp, sp, #0x4c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateDefaultUnitThink(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateDefaultUnitThink(Unit *unit)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0xc
    mov r6, r0
    mov r5, r1
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r7, r0
    ldr r0, =gLogicThink
    mov r1, r5
    bl _ZN11CLogicThink17updateUnitStaminaEP4Unit
    mov r4, r0
    mov r0, r5
    bl _ZN4Unit14getThinkActionEv
    mov r0, r5
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne ugkt_L0
    ldrh r0, [r4, #0x1c]
    cmp r0, #0
    beq ugkt_L0
    mov r0, r6
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    bne ugkt_L0
    add r0, r4, #8
    str r0, [sp]
    add r0, r4, #0x10
    str r0, [sp, #4]
    mov r0, #0
    str r0, [sp, #8]
    ldrh r2, [r4, #0x1c]
    ldrsb r3, [r4, #0x1e]
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L0:
    ldrb r0, [r6, #0x328]
    cmp r0, #0
    beq ugkt_L1
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22updateThrowInUnitThinkEP4Unit
ugkt_L1:
    mov r0, r6
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    mov r0, r6
    beq ugkt_L2
    mov r1, r5
    bl _ZN9CUtilGame26updateKickoffIdleUnitThinkEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L2:
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    mov r0, r6
    beq ugkt_L3
    mov r1, r5
    bl _ZN9CUtilGame24updateGoalKickTakerThinkEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L3:
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    beq ugkt_L4
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21updatePkIdleUnitThinkEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L4:
    mov r0, r5
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq ugkt_L5
    ldrsh r0, [r7]
    cmp r0, #0xa
    addne sp, sp, #0xc
    ldmnefd sp!, {r4, r5, r6, r7, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L5:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    mov r0, r6
    mov r1, r5
    beq ugkt_L6
    bl _ZN9CUtilGame22thinkActionTacticsMoveEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L6:
    bl _ZN9CUtilGame15isAttackingUnitEP4Unit
    cmp r0, #0
    beq ugkt_L16
    ldr r0, =gLogicThink
    mov r1, r5
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b ugkt_L15
ugkt_L7:
    b ugkt_L15
    b ugkt_L10
    b ugkt_L8
    b ugkt_L9
    b ugkt_L10
    b ugkt_L11
    b ugkt_L12
    b ugkt_L13
    b ugkt_L14
ugkt_L8:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionPassOrShootEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L9:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21thinkActionChaseLooseEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L10:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21thinkActionSupportRunEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L11:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21thinkActionMarkTargetEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L12:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionPressHolderEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L13:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21thinkActionCoverSpaceEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L14:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionHoldLinePosEP4Unit
ugkt_L15:
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L16:
    mov r0, r5
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq ugkt_L17
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionAdvanceBallEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L17:
    ldr r0, =gLogicThink
    mov r1, r5
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b ugkt_L26
ugkt_L18:
    b ugkt_L26
    b ugkt_L21
    b ugkt_L19
    b ugkt_L20
    b ugkt_L21
    b ugkt_L22
    b ugkt_L23
    b ugkt_L24
    b ugkt_L25
ugkt_L19:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionWingSupportEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L20:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionDropBackDefEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L21:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionKeeperGuardEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L22:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21thinkActionKeeperRushEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L23:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionKeeperCatchEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L24:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionSetPiecePosEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
ugkt_L25:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22thinkActionSetPieceRunEP4Unit
ugkt_L26:
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

void CUtilGame::updatePkIdleUnitThink(Unit *unit)
{
    Unit *holder = GetUnit(gBall.ownerUnitIdx);
    if (holder == NULL) {
        holder = GetUnit(gBall.lastOwnerUnitIdx);
    }
    Unit *gk;
    if (holder != NULL) {
        gk = getPkGoalkeeper(GetOpponentTeamIdxByIdx(holder->getTeamIdx()));
    }
    if (holder != NULL && holder->getRawUnitId() == unit->getRawUnitId()) {
        setUnitThinkTarget(unit, 0x2D, -1, 0, 0, 0);
        return;
    }
    if (gk != NULL && gk->getRawUnitId() == unit->getRawUnitId()) {
        setUnitThinkTarget(unit, 0x2D, -1, 0, 0, 0);
        return;
    }
    setUnitThinkTarget(unit, 0x2D, -1, 0, 0, 0);
}

void CUtilGame::updateThrowInUnitThink(Unit *unit)
{
    updateKickoffIdleUnitThink(unit);
}

void CUtilGame::updateKickoffIdleUnitThink(Unit *unit)
{
    if (UnitHasWaypoints(unit)) {
        stopUnitMovement(unit);
    }
    if (unit->fieldPresence->motionNo == 1) {
        setUnitThinkTarget(unit, 0x2B, -1, 0, 0, 0);
    } else {
        setUnitThinkTarget(unit, 0x2D, -1, 0, 0, 0);
    }
}

#ifdef NONMATCHING
void CUtilGame::updateDirectFreeKickUnitThink(Unit *unit)
{
    if (gBall.ownerUnitIdx >= 0) {
        Unit *taker = GetUnit(this->setPieceUnitIdx);
        if (taker == NULL) {
            taker = findNearestTeamOutfielder(getPossessionTeamIdx(), gBall.pos.x, gBall.pos.y);
            this->setPieceUnitIdx = (s8)taker->companionIdx;
        }
        if (unit->companionIdx == this->setPieceUnitIdx) {
            FieldPos target;
            target.x = gPkSpotPos[getTeamPitchSide(GetOpponentTeamIdx(taker))].x;
            target.z = getGoalLineY(GetOpponentPitchSide(taker), 0);
            setUnitThinkTarget(unit, 0x24, -1, 0, &target, 0);
        } else {
            setUnitThinkTarget(unit, 0x2D, -1, 0, 0, 0);
        }
    } else if (gBall.lastOwnerUnitIdx < 0) {
        for (int i = 0; i < 22; i++) {
            Unit *u = getThinkUnitBySlot(i);
            if (u != NULL) {
                setUnitThinkTarget(u, 0, -1, 0, 0, 0);
            }
        }
    }
}
#else
asm void CUtilGame::updateDirectFreeKickUnitThink(Unit *unit)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x14
    ldr r7, =gBall
    mov r6, r0
    ldr r0, [r7, #0x48]
    mov r5, r1
    cmp r0, #0
    blt udfk_L2
    add r0, r6, #0x300
    ldrsb r0, [r0, #0x34]
    bl _Z7GetUniti
    movs r4, r0
    bne udfk_L0
    mov r0, r6
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r1, r0
    mov r0, r6
    ldmia r7, {r2, r3}
    bl _ZN9CUtilGame25findNearestTeamOutfielderEill
    mov r4, r0
    ldrsh r0, [r4, #0x94]
    strb r0, [r6, #0x334]
udfk_L0:
    add r0, r6, #0x300
    ldrsh r1, [r5, #0x94]
    ldrsb r0, [r0, #0x34]
    cmp r1, r0
    bne udfk_L1
    mov r0, r4
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame16getTeamPitchSideEi
    ldr r1, =gPkSpotPos
    ldr r1, [r1, r0, lsl #3]
    mov r0, r4
    str r1, [sp, #0xc]
    bl _Z20GetOpponentPitchSideP4Unit
    mov r4, #0
    mov r1, r0
    mov r0, r6
    mov r2, r4
    bl _ZN9CUtilGame12getGoalLineYEil
    str r0, [sp, #0x10]
    str r4, [sp]
    add r3, sp, #0xc
    mov r2, #0x24
    stmib sp, {r3, r4}
    mov r1, r5
    mov r0, r6
    sub r3, r2, #0x25
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, pc}
udfk_L1:
    mov r4, #0
    str r4, [sp]
    mov r2, #0x2d
    str r4, [sp, #4]
    mov r0, r6
    mov r1, r5
    sub r3, r2, #0x2e
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, pc}
udfk_L2:
    ldr r0, [r7, #0x4c]
    cmp r0, #0
    addge sp, sp, #0x14
    ldmgefd sp!, {r4, r5, r6, r7, pc}
    mov r7, #0
    mov r5, r7
    mvn r4, #0
    b udfk_L5
udfk_L3:
    mov r0, r6
    mov r1, r7
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r1, r0
    beq udfk_L4
    str r5, [sp]
    str r5, [sp, #4]
    mov r0, r6
    mov r2, r5
    mov r3, r4
    str r5, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
udfk_L4:
    add r7, r7, #1
udfk_L5:
    cmp r7, #0x16
    blt udfk_L3
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateFreeKickTakerThink(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateFreeKickTakerThink(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x18
    mov r5, r0
    add r0, r5, #0x300
    ldrsb r0, [r0, #0x34]
    mov r4, r1
    bl _Z7GetUniti
    cmp r0, #0
    bne ufkt_L0
    mov r0, r5
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    ldr r3, =gBall
    mov r1, r0
    mov r0, r5
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame25findNearestTeamOutfielderEill
    ldrsh r0, [r0, #0x94]
    strb r0, [r5, #0x334]
ufkt_L0:
    mov r0, r4
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    addeq sp, sp, #0x18
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    add r0, r5, #0x300
    ldrsh r1, [r4, #0x94]
    ldrsb r0, [r0, #0x34]
    cmp r1, r0
    bne ufkt_L4
    add r6, sp, #0x10
    mov r7, #0
    mov r0, r5
    mov r1, r4
    mov r2, r7
    mov r3, r6
    bl _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos
    cmp r0, #0
    beq ufkt_L1
    mov r2, #0x23
    str r7, [sp]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x24
    stmib sp, {r6, r7}
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
ufkt_L1:
    ldr r12, =0x0027148F
    add r3, sp, #0xc
    mov r0, r5
    mov r1, r4
    mov r2, r6
    str r12, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    beq ufkt_L2
    str r7, [sp]
    stmib sp, {r6, r7}
    ldr r3, [sp, #0xc]
    mov r0, r5
    mov r1, r4
    mov r2, #0x22
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
ufkt_L2:
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #0x820000
    bl _ZN9CUtilGame24thinkActionFormationMoveEP4Unit
    cmp r0, #0
    beq ufkt_L3
    mov r2, #0x22
    str r7, [sp]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x23
    stmib sp, {r6, r7}
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
ufkt_L3:
    mov r12, #0x8c000
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #0xf
    str r12, [sp]
    bl _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil
    cmp r0, #0
    addeq sp, sp, #0x18
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    str r7, [sp]
    stmib sp, {r6, r7}
    ldr r3, [sp, #0xc]
    mov r0, r5
    mov r1, r4
    mov r2, #0x22
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
ufkt_L4:
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #1
    str r2, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateCornerKickTakerThink(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateCornerKickTakerThink(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x18
    mov r5, r1
    mov r6, r0
    mvn r7, #0
    mov r0, r5
    str r7, [sp, #0xc]
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq uckt_L2
    mov r0, r5
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq uckt_L2
    mov r0, r5
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x27
    addeq sp, sp, #0x18
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    add r4, sp, #0x10
    ldr r12, =0x0004041F
    add r3, sp, #0xc
    mov r0, r6
    mov r1, r5
    mov r2, r4
    str r12, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    bne uckt_L0
    ldr r3, =0x00820080
    mov r0, r6
    mov r1, r5
    mov r2, r4
    str r7, [sp, #0xc]
    bl _ZN9CUtilGame24thinkActionFormationMoveEP4Unit
    cmp r0, #0
    bne uckt_L0
    ldr r1, =gFieldEnvData
    mov r3, #0x78000
    ldr r2, [r1, #0xd4]
    mov r0, r6
    str r2, [sp, #0x10]
    ldr r12, [r1, #0xd8]
    str r12, [sp, #0x14]
    ldr r1, [r5, #0x84]
    ldr r2, [r1, #4]
    ldr r1, [r1]
    str r12, [sp]
    stmib sp, {r3, r4}
    ldr r3, [sp, #0x10]
    bl _ZN9CUtilGame21clampStepTowardTargetElllllP8FieldPos
uckt_L0:
    mov r0, r6
    mov r1, #4
    bl _ZN9CUtilGame16getFieldAreaRectEi
    movs r1, r0
    beq uckt_L1
    add r0, sp, #0x10
    mov r2, #0
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
uckt_L1:
    mov r1, #0
    str r1, [sp]
    add r0, sp, #0x10
    str r0, [sp, #4]
    mov r0, #0x8000
    str r0, [sp, #8]
    ldr r3, [sp, #0xc]
    mov r0, r6
    mov r1, r5
    mov r2, #0x27
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
uckt_L2:
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    mov r0, r6
    mov r1, r5
    sub r3, r2, #1
    str r2, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateGoalKickTakerThink(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::updateGoalKickTakerThink(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x20
    mov r7, r0
    mov r6, r1
    add r5, sp, #0x18
    mov r4, #0
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b ugtt_L14
ugtt_L0:
    b ugtt_L14
    b ugtt_L1
    b ugtt_L4
    b ugtt_L4
    b ugtt_L5
    b ugtt_L6
    b ugtt_L7
    b ugtt_L10
    b ugtt_L5
ugtt_L1:
    mov r0, r6
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq ugtt_L3
    mov r0, r6
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq ugtt_L3
    mov r0, r6
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x25
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    add r9, sp, #0x14
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r9
    bl _ZN9CUtilGame19findFreeOpponentPosEP4UnitP8FieldPosPi
    cmp r0, #0
    bne ugtt_L2
    ldr r8, =0x00010B0F
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r9
    str r8, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
ugtt_L2:
    stmia sp, {r4, r5}
    str r4, [sp, #8]
    ldr r3, [sp, #0x14]
    mov r0, r7
    mov r1, r6
    mov r2, #0x25
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L3:
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    mov r0, r7
    mov r1, r6
    sub r3, r2, #1
    str r2, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L4:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame24updateFreeKickTakerThinkEP4Unit
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L5:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame29updateDirectFreeKickUnitThinkEP4Unit
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L6:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame26updateCornerKickTakerThinkEP4Unit
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L7:
    mov r0, r6
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq ugtt_L9
    mov r0, r6
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq ugtt_L9
    mov r0, r6
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x21
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    add r9, sp, #0x14
    ldr r8, =0x0004080F
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r9
    str r8, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    bne ugtt_L8
    add r8, r8, #0x300
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r9
    str r8, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    bne ugtt_L8
    mvn r3, #0
    mov r0, r7
    mov r1, r6
    mov r2, r5
    str r3, [sp, #0x14]
    mov r5, #0x8c000
    mov r3, #0xf
    str r5, [sp]
    bl _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil
ugtt_L8:
    add r0, sp, #0x18
    str r4, [sp]
    stmib sp, {r0, r4}
    ldr r3, [sp, #0x14]
    mov r0, r7
    mov r1, r6
    mov r2, #0x21
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L9:
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    mov r0, r7
    mov r1, r6
    sub r3, r2, #1
    str r2, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L10:
    mov r0, r6
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq ugtt_L13
    mov r0, r6
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq ugtt_L13
    mov r0, r6
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x26
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r6
    bl _Z14GetUnitTeamIdxP4Unit
    add r0, r7, r0, lsl #2
    ldr r0, [r0, #0x28c]
    tst r0, #1
    beq ugtt_L11
    add r8, sp, #0x14
    add r3, sp, #0xc
    mov r0, r7
    mov r1, r6
    mov r2, r5
    str r8, [sp]
    bl _ZN9CUtilGame24findThroughPassTargetPosEP4UnitP8FieldPosmPi
    cmp r0, #0
    beq ugtt_L11
    ldr r2, [sp, #0xc]
    ldr r3, [sp, #0x10]
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame18setTeamLastKickPosEP4Unitll
    stmia sp, {r4, r5}
    str r4, [sp, #8]
    ldr r3, [sp, #0x14]
    mov r0, r7
    mov r1, r6
    mov r2, #0x26
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    b ugtt_L12
ugtt_L11:
    add r8, sp, #0x14
    ldr r9, =0x0024000F
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r8
    str r9, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    bne ugtt_L12
    add r12, r9, #0xb00
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r8
    str r12, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
ugtt_L12:
    add r0, sp, #0x18
    str r4, [sp]
    stmib sp, {r0, r4}
    ldr r3, [sp, #0x14]
    mov r0, r7
    mov r1, r6
    mov r2, #0x26
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ugtt_L13:
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    mov r0, r7
    mov r1, r6
    sub r3, r2, #1
    str r2, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiP8FieldPosS3_i
ugtt_L14:
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif
