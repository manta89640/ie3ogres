// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "GameData.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z16AngleToDirectiont(void);
void _Z17FieldRectContainsPK9FieldRectPK8FieldPos(void);
void _Z17GetTeamGoalBoundsi(void);
void _Z24IsAngleWithinSegmentSpanlltPK12FieldSegment(void);
void _Z18ClampCoordToBoundsll(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18InvalidateFieldPosPv(void);
void _Z18IsAngleWithinRangettt(void);
void _Z19CalcAngleBetweenPosPKvS0_(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z20GetOppositePitchSidei(void);
void _Z22IntersectFieldSegmentsPK12FieldSegmentS1_P8FieldPos(void);
void _Z20NotifyMatchBallEventi(void);
void _Z21GetUnitPitchSideByIdxi(void);
void _Z24AngleToDiagonalDirectiont(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink17getTeamMatchStatsEi(void);
void _ZN11CLogicThink18getShootCommandIdxEP4Unit(void);
void _ZN12CBallPhysics13getStepLengthEP9BallState(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN6Random5RandAEm(void);
void _ZN6Random5RandBEm(void);
void _ZN9BallState12setNoArcFlagEh(void);
void _ZN9BallState13setBallLockedEi(void);
void _ZN9BallState14setBallStoppedEi(void);
void _ZN9BallState14setShootFlag01Ei(void);
void _ZN9BallState14setShootFlag02Ei(void);
void _ZN9BallState24getCurrentOrLastOwnerIdxEv(void);
void _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame14launchPassBallEv(void);
void _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii(void);
void _ZN9CUtilGame15launchClearBallEv(void);
void _ZN9CUtilGame15stunUnitOnPitchEP4Unit(void);
void _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti(void);
void _ZN9CUtilGame16getHomePassRangeEv(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame16getGoalNetDepthYEil(void);
void _ZN9CUtilGame25clearFinalWaypointIndicesEv(void);
void _ZN9CUtilGame17setBallBounceFlagEi(void);
void _ZN9CUtilGame17setShootTargetPosEll(void);
void _ZN9CUtilGame18calcExactCoordDistEllll(void);
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame19getUnitKickAccuracyEP4Unit(void);
void _ZN9CUtilGame18setUnitActionStateEP4Unitiiii(void);
void _ZN9CUtilGame18updateBallSpinRateEv(void);
void _ZN9CUtilGame19calcBallLaunchSpeedElltlihi(void);
void _ZN9CUtilGame19calcBallNextStepPosEP9BallStatePlS2_(void);
void _ZN9CUtilGame20canUnitShootToTargetEP4Unitlllli(void);
void _ZN9CUtilGame19calcShootCurveAngleEv(void);
void _ZN9CUtilGame18checkBallGoalCrossElllP8FieldPosi(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame19notifyBallKickEventEi(void);
void _ZN9CUtilGame19setBallTrailVisibleEi(void);
void _ZN9CUtilGame24canUnitInterceptGoalShotEP4Unitll(void);
void _ZN9CUtilGame19calcPassErrorRadiusEP4Unitli(void);
void _ZN9CUtilGame21clampStepTowardTargetElllllP8FieldPos(void);
void _ZN9CUtilGame19handleBallGoalCrossEP9BallStatePlS2_ii(void);
void _ZN9CUtilGame20isBallPassGroundTypeEi(void);
void _ZN9CUtilGame20updateBallTargetMarkEv(void);
void _ZN9CUtilGame19calcBallFlightRangeEltlh(void);
void _ZN9CUtilGame21checkBallPhysicsBoundEP9BallStatellPv(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21isBallAboveHeadHeightEl(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame17getMatchPlayStateEv(void);
void _ZN9CUtilGame21markOpponentBallTouchEP4UnitS1_P9BallState(void);
void _ZN9CUtilGame21resetBallPhysicsStateEP9BallState(void);
void _ZN9CUtilGame21stepBallFlightPhysicsEP9BallStatell(void);
void _ZN9CUtilGame22calcPassInterceptPointEv(void);
void _ZN9CUtilGame22getTeamShootChainStateEi(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll(void);
void _ZN9CUtilGame22setTeamShootChainStateEii(void);
void _ZN9CUtilGame22startShootCameraEffectEi(void);
void _ZN9CUtilGame22updateBallPhysicsFrameEP9BallStatellhh(void);
void _ZN9CUtilGame23handleBallWallCollisionEP9BallStatePlS2_ihh(void);
void _ZN9CUtilGame23hasNoOpponentGoalkeeperEP4Unit(void);
void _ZN9CUtilGame24isBallClearOrThrowGroundEi(void);
void _ZN9CUtilGame24isBallSpecialShootGroundEi(void);
void _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi(void);
void _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi(void);
void _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit(void);
void _ZN9CUtilGame25isBallDribbleOrPassGroundEi(void);
void _ZN9CUtilGame25triggerShootChainCutsceneEiiiii(void);
void _ZN9CUtilGame26calcPassLaunchSpeedAndElevElliPlPti(void);
extern u8 gGoalAreaBounds[];
extern u8 gPassArcTableA[];
extern u8 gPassArcTableB[];
}
#endif

#ifdef NONMATCHING
void CUtilGame::calcPassInterceptPoint(void)
{
    // Ball pass intercept calculation
}
#else
asm void CUtilGame::calcPassInterceptPoint(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    mov r8, r2
    str r8, [sp]
    mov r2, r3
    str r2, [sp, #4]
    mov r5, #0
    ldr r11, =gBall
    ldr r7, [sp, #0x38]
    str r5, [sp, #8]
    str r3, [sp, #0xc]
    mov r10, r0
    ldmia r11, {r2, r3}
    mov r9, r1
    bl _ZN9CUtilGame20canUnitShootToTargetEP4Unitlllli
    cmp r0, #0
    mov r0, r10
    mov r1, r7
    movne r5, #1
    bl _ZN9CUtilGame20isBallPassGroundTypeEi
    cmp r0, #0
    mov r6, #1
    mov r0, r10
    moveq r6, #0
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrb r1, [r11, #0x5c]
    mov r4, r0
    mov r0, #1
    cmp r1, #0
    moveq r0, #0
    cmp r0, #0
    movne r5, #1
    cmp r6, #0
    bne p0_L0
    ldr r1, [r11, #0x30]
    mov r0, r10
    bl _ZN9CUtilGame21isBallAboveHeadHeightEl
    cmp r0, #0
    movne r6, #1
p0_L0:
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame22getTeamShootChainStateEi
    cmp r0, #1
    beq p0_L1
    cmp r0, #2
    beq p0_L2
    b p0_L3
p0_L1:
    ldr r1, =gBall
    mov r0, r10
    ldmia r1, {r2, r3}
    mov r1, r9
    bl _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
    cmp r0, #0
    bne p0_L3
    ldr r0, =gLogicThink
    mov r1, r9
    bl _ZN11CLogicThink18getShootCommandIdxEP4Unit
    cmp r0, #1
    movne r7, #0x13
    bne p0_L3
    mov r0, r9
    mov r7, #5
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    mov r2, #2
    bl _ZN9CUtilGame22setTeamShootChainStateEii
    b p0_L3
p0_L2:
    mov r0, r9
    mov r7, #5
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    mov r2, #2
    bl _ZN9CUtilGame22setTeamShootChainStateEii
p0_L3:
    ldr r1, [sp, #0x3c]
    mov r0, r10
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    movne r7, #4
    bne p0_L9
    ldr r0, [sp, #0x3c]
    cmp r0, #5
    moveq r7, #0xe
    beq p0_L9
    cmp r5, #0
    beq p0_L8
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame25isBallDribbleOrPassGroundEi
    cmp r0, #0
    ldrne r0, [sp, #0x3c]
    cmpne r0, #3
    beq p0_L8
    ldrb r0, [r11, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne p0_L4
    ldr r3, [sp, #0xc]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame24canUnitInterceptGoalShotEP4Unitll
    cmp r0, #0
    beq p0_L4
    mov r0, r9
    mov r7, #0x11
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    movne r7, #0x12
    b p0_L9
p0_L4:
    ldrb r0, [r11, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne p0_L5
    ldr r3, [sp, #0xc]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame23hasNoOpponentGoalkeeperEP4Unit
    cmp r0, #0
    movne r7, #0x12
    bne p0_L9
p0_L5:
    cmp r4, #0
    beq p0_L6
    ldrsh r0, [r4, #8]
    cmp r0, #0x15
    beq p0_L7
p0_L6:
    mov r7, #0xc
    cmp r6, #0
    moveq r7, #4
    b p0_L9
p0_L7:
    mov r7, #0xd
    cmp r6, #0
    moveq r7, #6
    b p0_L9
p0_L8:
    ldrb r0, [r11, #0x5f]
    tst r0, #0x40
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    movne r7, #0x16
    bne p0_L9
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame25isBallDribbleOrPassGroundEi
    cmp r0, #0
    beq p0_L9
    mov r7, #0xa
    cmp r6, #0
    moveq r7, #2
p0_L9:
    cmp r7, #2
    beq p0_L10
    cmp r7, #0xa
    bne p0_L11
p0_L10:
    ldr r3, [sp, #0xc]
    mov r4, #0x10000
    mov r0, r10
    mov r1, r9
    mov r2, r8
    str r4, [sp]
    bl _ZN9CUtilGame19calcShootCurveAngleEv
    cmp r0, #0
    beq p0_L11
    cmp r7, #2
    moveq r7, #3
    movne r7, #0xb
p0_L11:
    mov r0, r7
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::launchPassBall(void)
{
    // Pass ball launch
}
#else
asm void CUtilGame::launchPassBall(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x40
    ldr r4, [sp, #0x6c]
    str r2, [sp, #0x10]
    str r4, [sp, #0x6c]
    str r3, [sp, #0x14]
    ldr r3, [sp, #0x10]
    ldr r5, [sp, #0x74]
    mvn r4, #0x80000000
    str r4, [r5]
    ldr r2, [sp, #0x6c]
    mov r6, r1
    mov r7, r0
    ldr r4, [sp, #0x78]
    ldr r10, [r3, #8]
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    mov r11, r0
    mov r0, r6
    bl _Z20GetOpponentPitchSideP4Unit
    mov r9, #0
    mov r1, r0
    mov r0, r7
    mov r2, r9
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r8, r0
    mov r0, r7
    bl _ZN9CUtilGame16getHomePassRangeEv
    ldr r1, =gGoalAreaBounds
    ldr r3, =FX_SinCosTable_
    ldr r2, [r1, #8]
    ldr r1, [r1]
    str r2, [sp, #0x38]
    str r1, [sp, #0x30]
    ldrh r1, [sp, #0x68]
    mov r0, r0, lsl #1
    str r8, [sp, #0x34]
    mov r1, r1, asr #4
    mov r1, r1, lsl #1
    mov r2, r1, lsl #1
    add r1, r1, #1
    mov r1, r1, lsl #1
    ldrsh r2, [r3, r2]
    ldrsh r1, [r3, r1]
    str r8, [sp, #0x3c]
    smull r8, r3, r0, r2
    smull r2, r1, r0, r1
    adds r0, r8, #0x800
    adc r3, r3, #0
    adds r2, r2, #0x800
    mov r0, r0, lsr #0xc
    adc r1, r1, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    ldr r1, [sp, #0x10]
    orr r0, r0, r3, lsl #20
    ldr r3, [r1, #4]
    ldr r1, [r1]
    add r0, r3, r0
    str r0, [sp, #0x2c]
    add r0, r1, r2
    str r1, [sp, #0x20]
    str r0, [sp, #0x28]
    ldr r1, [sp, #0x6c]
    mov r0, r7
    str r3, [sp, #0x24]
    bl _ZN9CUtilGame24isBallClearOrThrowGroundEi
    cmp r0, #0
    beq p1_L0
    ldr r2, =0x00001C71
    ldr r0, [sp, #0x14]
    mov r1, r11
    strh r2, [r4]
    bl FX_Div
    ldr r2, =0x00004E66
    mov r3, r0, asr #0x1f
    umull r12, r8, r0, r2
    mla r8, r0, r9, r8
    ldr r0, =0x00004E66
    adds r2, r12, #0x800
    mla r8, r3, r0, r8
    ldr r1, [sp, #0x14]
    mov r2, r2, lsr #0xc
    adc r0, r8, r9
    rsb lr, r10, #0x1e000
    orr r2, r2, r0, lsl #20
    mov r1, r1, asr #1
    add r0, lr, r2
    bl FX_Atan2Idx
    ldrh r1, [r4]
    ldr r2, [sp, #0x14]
    cmp r0, r1
    strloh r0, [r4]
    str r10, [sp]
    mov r0, #0
    str r0, [sp, #4]
    str r0, [sp, #8]
    str r11, [sp, #0xc]
    ldrh r3, [r4]
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame19calcBallLaunchSpeedElltlihi
    str r0, [r5]
    b p1_L16
p1_L0:
    ldr r1, [sp, #0x6c]
    mov r0, r7
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    bne p1_L4
    ldr r0, =0x000018E3
    strh r0, [r4]
    b p1_L3
p1_L1:
    add r0, r9, r9, lsl #2
    add r0, r0, #0xa
    ldr r1, =0xB60B60B7
    rsb r3, r0, r0, lsl #16
    smull r2, r0, r1, r3
    str r10, [sp]
    mov r1, #0
    str r1, [sp, #4]
    str r1, [sp, #8]
    add r0, r3, r0
    mov r1, r3, lsr #0x1f
    add r0, r1, r0, asr #8
    mov r0, r0, lsl #0x10
    mov r8, r0, lsr #0x10
    mov r0, #0
    str r0, [sp, #0xc]
    ldr r2, [sp, #0x14]
    mov r0, r7
    mov r1, r6
    mov r3, r8
    bl _ZN9CUtilGame19calcBallLaunchSpeedElltlihi
    cmp r0, #0
    ble p1_L2
    cmp r0, r11
    strlt r0, [r5]
    strlth r8, [r4]
    blt p1_L16
    ldr r1, [r5]
    cmp r0, r1
    strle r0, [r5]
    strleh r8, [r4]
p1_L2:
    add r9, r9, #1
p1_L3:
    cmp r9, #7
    blt p1_L1
    b p1_L16
p1_L4:
    ldr r0, [sp, #0x6c]
    cmp r0, #0x13
    bne p1_L8
    b p1_L7
p1_L5:
    ldr r0, =gPassArcTableA
    mov r1, r9, lsl #1
    ldrh r2, [r0, r1]
    ldr r3, =0xB60B60B7
    mov r0, r7
    add r2, r2, #0xa
    rsb r12, r2, r2, lsl #16
    smull r8, r2, r3, r12
    add r2, r12, r2
    mov r3, r12, lsr #0x1f
    add r2, r3, r2, asr #8
    mov r2, r2, lsl #0x10
    mov r8, r2, lsr #0x10
    ldr r2, [sp, #0x6c]
    mov r1, r6
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    str r10, [sp]
    mov r1, #0
    str r1, [sp, #4]
    str r1, [sp, #8]
    str r0, [sp, #0xc]
    ldr r2, [sp, #0x14]
    mov r0, r7
    mov r1, r6
    mov r3, r8
    bl _ZN9CUtilGame19calcBallLaunchSpeedElltlihi
    cmp r0, #0
    ble p1_L6
    cmp r0, r11
    strlt r0, [r5]
    strlth r8, [r4]
    blt p1_L16
    ldr r1, [r5]
    cmp r0, r1
    strle r0, [r5]
    strleh r8, [r4]
p1_L6:
    add r9, r9, #1
p1_L7:
    cmp r9, #4
    blt p1_L5
    b p1_L16
p1_L8:
    cmp r0, #5
    bne p1_L12
    b p1_L11
p1_L9:
    ldr r0, =gPassArcTableB
    mov r1, r9, lsl #1
    ldrh r2, [r0, r1]
    ldr r3, =0xB60B60B7
    mov r0, r7
    add r2, r2, #0xa
    rsb r12, r2, r2, lsl #16
    smull r8, r2, r3, r12
    add r2, r12, r2
    mov r3, r12, lsr #0x1f
    add r2, r3, r2, asr #8
    mov r2, r2, lsl #0x10
    mov r8, r2, lsr #0x10
    ldr r2, [sp, #0x6c]
    mov r1, r6
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    ldr r2, [sp, #0x14]
    str r10, [sp]
    mov r1, #0
    str r1, [sp, #4]
    str r1, [sp, #8]
    str r0, [sp, #0xc]
    mov r0, r7
    mov r1, r6
    add r2, r2, #0xa000
    mov r3, r8
    bl _ZN9CUtilGame19calcBallLaunchSpeedElltlihi
    cmp r0, #0
    ble p1_L10
    cmp r0, r11
    strlt r0, [r5]
    strlth r8, [r4]
    blt p1_L16
    ldr r1, [r5]
    cmp r0, r1
    strle r0, [r5]
    strleh r8, [r4]
p1_L10:
    add r9, r9, #1
p1_L11:
    cmp r9, #7
    blt p1_L9
    b p1_L16
p1_L12:
    mov r0, r7
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r8, r0
    ldr r2, [sp, #0x6c]
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    mov r1, #0x800
    str r0, [r5]
    sub r1, r1, #0xe4
    strh r1, [r4]
    ldr r1, [sp, #0x70]
    mov r0, r7
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    cmpne r8, #0
    beq p1_L13
    mov r0, #3
    bl _ZN6Random5RandBEm
    add r1, r0, #1
    cmp r1, #1
    ldreq r0, =0x000004FA
    add sp, sp, #0x40
    streqh r0, [r4]
    cmp r1, #2
    ldreq r0, =0x0000071C
    streqh r0, [r4]
    cmp r1, #3
    ldreq r0, =0x00000AAA
    streqh r0, [r4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
p1_L13:
    add r8, sp, #0x18
    add r0, sp, #0x30
    add r1, sp, #0x20
    mov r2, r8
    bl _ZN9CUtilGame18updateBallSpinRateEv
    cmp r0, #0
    addeq sp, sp, #0x40
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0x10]
    mov r2, r8
    mov r0, r7
    mov r8, #0
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldr r1, [r5]
    mov r5, r0
    bl FX_Div
    cmp r0, #0
    moveq r0, #1
    smull r2, r1, r0, r0
    adds r0, r2, #0x800
    adc r1, r1, r8
    mov r0, r0, lsr #0xc
    ldr r2, =0x00004E66
    orr r0, r0, r1, lsl #20
    umull r1, r9, r0, r2
    mla r9, r0, r8, r9
    mov r0, r0, asr #0x1f
    ldr r3, [r7, #0x288]
    adds r1, r1, #0x800
    mla r9, r0, r2, r9
    sub r3, r3, #0x1000
    mov r1, r1, lsr #0xc
    adc r0, r9, r8
    orr r1, r1, r0, lsl #20
    sub r3, r3, r10
    mov r0, r6
    add r6, r3, r1
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r7
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    ldrne r0, [sp, #0x6c]
    cmpne r0, #0x13
    beq p1_L14
    mov r1, r5
    add r0, r6, #0x3000
    bl FX_Atan2Idx
    add sp, sp, #0x40
    strh r0, [r4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
p1_L14:
    mov r0, r6
    mov r1, r5
    bl FX_Atan2Idx
    ldrh r1, [r4]
    cmp r0, r1
    blo p1_L15
    cmp r0, #0xc000
    addls sp, sp, #0x40
    ldmlsfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
p1_L15:
    add sp, sp, #0x40
    strh r0, [r4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
p1_L16:
    ldr r1, [r5]
    mov r0, #0
    cmn r1, #0x80000001
    streq r0, [r5]
    ldr r0, [r5]
    cmp r0, #0
    bge p1_L17
    ldr r2, [sp, #0x6c]
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    str r0, [r5]
    mov r0, #0x2000
    strh r0, [r4]
p1_L17:
    ldr r2, [sp, #0x6c]
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    ldr r1, [r5]
    cmp r1, r0
    addle sp, sp, #0x40
    ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r2, [sp, #0x6c]
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    str r0, [r5]
    add sp, sp, #0x40
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::calcPassLaunchSpeedAndElev(fx32 dx, fx32 dy, int passArcType, fx32 *outSpeed, u16 *outElev, int arg6)
{
    *outSpeed = 0x7FFFFFFF;
    *outElev = 0;
    fx32 z = gBall.pos.z;
    int deg;
    switch (passArcType) {
    case 0:
        deg = 10;
        break;
    case 1:
        deg = 40;
        break;
    default:
        return;
    }
    *outElev = (u16)((deg * 0xFFFF) / 360);
    *outSpeed = calcBallLaunchSpeed(dx, dy, *outElev, z, 0, 0, arg6);
}

int AngleToDiagonalDirection(u16 angle)
{
    int dir = AngleToDirection(angle);
    if (dir != 0 && dir != 4) {
        return dir;
    }
    if (angle >= 0x4000 && angle < 0xC000) {
        return (dir == 0) ? 7 : 5;
    }
    return (dir == 0) ? 1 : 3;
}

#ifdef NONMATCHING
BOOL CUtilGame::checkBallGoalCross(fx32 x, fx32 y, fx32 z, FieldPos *prevPos, int arg5)
{
    (void)x; (void)y; (void)z; (void)prevPos; (void)arg5;
    return FALSE;
}
#else
asm BOOL CUtilGame::checkBallGoalCross(fx32 x, fx32 y, fx32 z, FieldPos *prevPos, int arg5)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r4, [sp, #0x60]
    mov r11, r0
    str r4, [sp, #0x60]
    mov r0, r4
    ldr r6, [sp, #0x68]
    mov r10, r1
    mov r9, r2
    str r3, [sp]
    ldr r8, [sp, #0x50]
    ldr r7, [sp, #0x54]
    bl _Z17GetTeamGoalBoundsi
    mov r4, r0
    ldr r1, [sp, #0x60]
    mov r0, r11
    mov r2, #0
    bl _ZN9CUtilGame16getGoalNetDepthYEil
    mov r5, r0
    cmp r6, #0
    beq p4_L0
    mov r0, r6
    bl _Z18InvalidateFieldPosPv
p4_L0:
    mov r0, r11
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    addne sp, sp, #0x2c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0x60]
    mov r0, r11
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    addeq sp, sp, #0x2c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp, #0x64]
    cmp r0, #2
    beq p4_L1
    cmp r0, #3
    beq p4_L2
    cmp r0, #5
    bne p4_L3
    add sp, sp, #0x2c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p4_L1:
    ldr r0, [sp, #0x5c]
    cmn r0, #1
    ble p4_L3
    bl _Z21GetUnitPitchSideByIdxi
    ldr r1, [sp, #0x60]
    cmp r1, r0
    bne p4_L3
    add sp, sp, #0x2c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p4_L2:
    add sp, sp, #0x2c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p4_L3:
    ldr r1, [r11, #0x288]
    ldr r0, [sp, #0x58]
    cmp r0, r1
    ldrge r0, [sp]
    cmpge r0, r1
    addge sp, sp, #0x2c
    movge r0, #0
    ldmgefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp, #0x60]
    bl _Z20GetOppositePitchSidei
    mov r3, r0
    mov r0, r11
    mov r1, r9
    mov r2, r5
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    addne sp, sp, #0x2c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r2, [r4]
    cmp r10, r2
    blt p4_L5
    ldr r0, [r4, #8]
    cmp r10, r0
    bgt p4_L5
    ldr r1, [r4, #4]
    cmp r9, r1
    blt p4_L5
    ldr r3, [r4, #0xc]
    cmp r9, r3
    bgt p4_L5
    cmp r10, r8
    cmpeq r9, r7
    bne p4_L4
    cmp r6, #0
    strne r10, [r6]
    add sp, sp, #0x2c
    strne r9, [r6, #4]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p4_L4:
    cmp r8, r2
    blt p4_L5
    cmp r8, r0
    bgt p4_L5
    cmp r7, r1
    blt p4_L5
    cmp r7, r3
    ldrle r1, [sp, #0x58]
    ldrle r0, [r11, #0x288]
    cmple r1, r0
    bge p4_L5
    cmp r6, #0
    strne r8, [r6]
    add sp, sp, #0x2c
    strne r7, [r6, #4]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p4_L5:
    cmp r9, r5
    cmplt r7, r5
    blt p4_L6
    cmp r9, r5
    cmpgt r7, r5
    ble p4_L7
p4_L6:
    add sp, sp, #0x2c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p4_L7:
    cmp r10, r2
    cmplt r8, r2
    blt p4_L8
    ldr r0, [r4, #8]
    cmp r10, r0
    cmpgt r8, r0
    ble p4_L9
p4_L8:
    add sp, sp, #0x2c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p4_L9:
    str r10, [sp, #0xc]
    str r9, [sp, #0x10]
    str r8, [sp, #0x14]
    str r7, [sp, #0x18]
    ldr r1, [r4, #8]
    ldr r0, [r4]
    str r0, [sp, #0x1c]
    str r5, [sp, #0x20]
    str r1, [sp, #0x24]
    str r5, [sp, #0x28]
    ldr r1, [r4]
    ldr r0, [r4, #8]
    add r4, sp, #0xc
    subs r1, r1, r0
    rsbmi r1, r1, #0
    mov r0, r4
    bl _Z18ClampCoordToBoundsll
    add r0, sp, #0x1c
    add r2, sp, #4
    mov r1, r4
    bl _Z22IntersectFieldSegmentsPK12FieldSegmentS1_P8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x2c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #0
    ldrne r0, [sp, #4]
    strne r0, [r6]
    ldrne r0, [sp, #8]
    strne r0, [r6, #4]
    mov r0, #1
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CUtilGame::handleBallGoalCross(BallState *ball, fx32 *ioX, fx32 *ioY, int sideIdx, int arg5)
{
    (void)arg5;
    if (!isPkKeeperGuaranteedSave(getTeamOnPitchSide(sideIdx))) {
        return FALSE;
    }
    handleBallGoalLineBounce(ball, ioX, ioY, sideIdx);
    checkBallPhysicsBound(ball, *ioX, *ioY, (void *)ball->pos.z);
    return TRUE;
}

#ifdef NONMATCHING
void CUtilGame::launchClearBall(void)
{
    // Clear ball launch
}
#else
asm void CUtilGame::launchClearBall(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r8, r2
    mov r11, #0
    mov r9, r1
    mov r1, r8
    mov r2, r11
    mov r10, r0
    mov r7, r3
    ldr r6, [sp, #0x40]
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r0, r8
    bl _Z17GetTeamGoalBoundsi
    mov r4, r0
    mov r0, r9
    bl _ZN9BallState24getCurrentOrLastOwnerIdxEv
    mov r5, r0
    cmp r6, #0
    mov r0, r10
    mov r1, r8
    strneb r11, [r6]
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    addeq sp, sp, #0x1c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r1, [r9, #0x58]
    mov r0, r10
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq p6_L0
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrnesb r5, [r0, #0xc]
p6_L0:
    ldr r1, [r9, #0xc]
    mov r0, r10
    str r1, [sp]
    ldr r1, [r9, #0x10]
    str r1, [sp, #4]
    ldr r1, [r9, #0x14]
    str r1, [sp, #8]
    str r5, [sp, #0xc]
    str r8, [sp, #0x10]
    ldrb r1, [r9, #0x5e]
    str r1, [sp, #0x14]
    str r7, [sp, #0x18]
    ldmia r9, {r1, r2, r3}
    bl _ZN9CUtilGame18checkBallGoalCrossElllP8FieldPosi
    cmp r0, #0
    beq p6_L2
    mov r0, r10
    mov r1, r9
    mov r2, r9
    str r8, [sp]
    mov r4, #0
    add r3, r9, #4
    str r4, [sp, #4]
    bl _ZN9CUtilGame19handleBallGoalCrossEP9BallStatePlS2_ii
    cmp r0, #0
    beq p6_L1
    cmp r6, #0
    movne r0, #1
    strneb r0, [r6]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p6_L1:
    add sp, sp, #0x1c
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p6_L2:
    ldr r0, [r9, #0x48]
    cmp r0, #0
    movge r0, #1
    movlt r0, #0
    cmp r0, #0
    beq p6_L3
    ldr r2, [r9]
    ldr r0, [r4]
    cmp r2, r0
    blt p6_L3
    ldr r0, [r4, #8]
    cmp r2, r0
    bgt p6_L3
    ldr r1, [r9, #4]
    ldr r0, [r4, #4]
    cmp r1, r0
    blt p6_L3
    ldr r0, [r4, #0xc]
    cmp r1, r0
    bgt p6_L3
    add sp, sp, #0x1c
    cmp r7, #0
    strne r2, [r7]
    strne r1, [r7, #4]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p6_L3:
    mov r0, #0
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::launchThrowInBall(void)
{
    // Throw-in ball launch
}
#else
asm void CUtilGame::launchThrowInBall(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x78
    add r6, sp, #0x18
    mov r4, r1
    mov r10, r0
    mov r9, r2
    ldmia r4, {r0, r1, r2}
    stmia r6, {r0, r1, r2}
    add r0, r4, #0xc
    add r7, sp, #0x24
    ldmia r0, {r0, r1, r2}
    stmia r7, {r0, r1, r2}
    ldrh r2, [r4, #0x50]
    ldrh r1, [r4, #0x52]
    ldrsh r0, [r4, #0x54]
    strh r2, [sp, #0x68]
    ldrh r2, [r4, #0x56]
    strh r1, [sp, #0x6a]
    ldrb r1, [r4, #0x58]
    strh r2, [sp, #0x6e]
    ldrb r2, [r4, #0x5a]
    strb r1, [sp, #0x70]
    ldrb r1, [r4, #0x5b]
    strb r2, [sp, #0x72]
    ldrb r2, [r4, #0x5d]
    strb r1, [sp, #0x73]
    ldrb r1, [r4, #0x5e]
    strb r2, [sp, #0x75]
    ldr r2, [r4, #0x18]
    strb r1, [sp, #0x76]
    ldr r1, [r4, #0x1c]
    str r2, [sp, #0x30]
    ldr r2, [r4, #0x20]
    str r1, [sp, #0x34]
    ldr r1, [r4, #0x24]
    str r2, [sp, #0x38]
    ldr r2, [r4, #0x28]
    str r1, [sp, #0x3c]
    ldr r1, [r4, #0x2c]
    strh r0, [sp, #0x6c]
    ldrb r0, [r4, #0x59]
    str r2, [sp, #0x40]
    ldr r2, [r4, #0x30]
    str r1, [sp, #0x44]
    ldr r1, [r4, #0x34]
    strb r0, [sp, #0x71]
    ldrb r0, [r4, #0x5c]
    str r2, [sp, #0x48]
    ldr r2, [r4, #0x38]
    str r1, [sp, #0x4c]
    ldr r1, [r4, #0x3c]
    str r2, [sp, #0x50]
    ldr r2, [r4, #0x40]
    str r1, [sp, #0x54]
    ldr r1, [r4, #0x44]
    strb r0, [sp, #0x74]
    ldrb r0, [r4, #0x5f]
    str r2, [sp, #0x58]
    ldr r2, [r4, #0x48]
    str r1, [sp, #0x5c]
    ldr r1, [r4, #0x4c]
    mov r5, #0
    strb r5, [sp, #0xc]
    str r2, [sp, #0x60]
    str r1, [sp, #0x64]
    strb r0, [sp, #0x77]
    subs r7, r3, #1
    ldr r8, [sp, #0xa0]
    bmi p7_L1
    add r11, sp, #0x14
    mov r4, #1
p7_L0:
    add r12, sp, #0xc
    mov r0, r10
    mov r1, r6
    mov r2, r9
    mov r3, r8
    str r12, [sp]
    bl _ZN9CUtilGame15launchClearBallEv
    cmp r0, #0
    addne sp, sp, #0x78
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame21resetBallPhysicsStateEP9BallState
    mov r0, r10
    mov r1, r6
    mov r2, r11
    add r3, sp, #0x10
    bl _ZN9CUtilGame19calcBallNextStepPosEP9BallStatePlS2_
    ldr r2, [sp, #0x14]
    ldr r3, [sp, #0x10]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame21stepBallFlightPhysicsEP9BallStatell
    str r5, [sp]
    str r4, [sp, #4]
    ldr r2, [sp, #0x14]
    ldr r3, [sp, #0x10]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame22updateBallPhysicsFrameEP9BallStatellhh
    str r9, [sp]
    str r5, [sp, #4]
    str r4, [sp, #8]
    mov r0, r10
    mov r1, r6
    mov r2, r11
    add r3, sp, #0x10
    bl _ZN9CUtilGame23handleBallWallCollisionEP9BallStatePlS2_ihh
    ldr r1, [sp, #0x48]
    mov r0, r10
    str r1, [sp]
    ldr r2, [sp, #0x14]
    ldr r3, [sp, #0x10]
    mov r1, r6
    bl _ZN9CUtilGame21checkBallPhysicsBoundEP9BallStatellPv
    subs r7, r7, #1
    bpl p7_L0
p7_L1:
    mov r0, r8
    bl _Z18InvalidateFieldPosPv
    mov r0, #0
    add sp, sp, #0x78
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::launchShootBall(fx32 targetX, fx32 targetY, int shootType, int zoneIdx, int arg5, int arg6, int arg7)
{
    (void)targetX; (void)targetY; (void)shootType; (void)zoneIdx; (void)arg5; (void)arg6; (void)arg7;
}
#else
asm void CUtilGame::launchShootBall(fx32 targetX, fx32 targetY, int shootType, int zoneIdx, int arg5, int arg6, int arg7)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xa4
    mov r10, r0
    mov r9, r1
    mov r8, r2
    mov r7, r3
    ldr r6, [sp, #0xc8]
    ldr r11, =gBall
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne p8_L0
    mov r0, r10
    mov r1, #0
    bl _ZN9CUtilGame17setBallBounceFlagEi
p8_L0:
    mov r0, r10
    bl _ZN9CUtilGame17getMatchPlayStateEv
    cmp r0, #0
    beq p8_L1
    cmp r0, #1
    addne sp, sp, #0xa4
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p8_L1:
    ldr r0, [r11, #0x48]
    bl _Z7GetUniti
    movs r4, r0
    addeq sp, sp, #0xa4
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r1, #1
    cmp r6, #7
    movne r1, #0
    mov r0, r10
    bl _ZN9CUtilGame19setBallTrailVisibleEi
    str r7, [sp]
    mov r0, r10
    mov r1, r4
    mov r2, r9
    mov r3, r8
    str r6, [sp, #4]
    bl _ZN9CUtilGame22calcPassInterceptPointEv
    ldr r12, =gBall
    add r5, sp, #0x44
    mov r7, r0
    mov lr, #6
p8_L2:
    ldmia r12!, {r0, r1, r2, r3}
    stmia r5!, {r0, r1, r2, r3}
    subs lr, lr, #1
    bne p8_L2
    mov r0, r10
    mov r5, #0
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    bne p8_L3
    cmp r6, #5
    beq p8_L3
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame22getTeamShootChainStateEi
    cmp r0, #0
    beq p8_L4
p8_L3:
    strb r5, [sp, #0xcc]
p8_L4:
    ldrb r0, [sp, #0xcc]
    cmp r0, #0
    beq p8_L5
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame24isBallSpecialShootGroundEi
    cmp r0, #0
    bne p8_L5
    mov r0, #0x10
    bl _ZN6Random5RandBEm
    ldr r1, [r11, #4]
    mov r5, r0, lsl #0xc
    subs r2, r1, r8
    ldr r0, [r11]
    rsbmi r2, r2, #0
    subs r1, r0, r9
    rsbmi r1, r1, #0
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    mov r2, r0
    mov r0, r10
    mov r1, r4
    mov r3, r7
    bl _ZN9CUtilGame19calcPassErrorRadiusEP4Unitli
    mov r1, r5, lsl #0x10
    mov r1, r1, lsr #0x10
    mov r1, r1, asr #4
    mov r1, r1, lsl #1
    add r2, r1, #1
    ldr r1, =FX_SinCosTable_
    mov r2, r2, lsl #1
    ldrsh r1, [r1, r2]
    smull r2, r1, r0, r1
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r9, r9, r1
p8_L5:
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq p8_L6
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame17setShootTargetPosEll
p8_L6:
    ldr r1, [r11, #4]
    mov r0, r10
    str r1, [sp]
    ldr r3, [r11]
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    str r0, [sp, #0x1c]
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame22getTeamShootChainStateEi
    cmp r0, #2
    beq p8_L9
    mov r0, r4
    mov r5, #0
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame22getTeamShootChainStateEi
    cmp r0, #1
    bne p8_L7
    ldr r0, [sp, #0x1c]
    cmp r0, #0xc3000
    movgt r5, #0xc3000
    bgt p8_L8
p8_L7:
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0xfa000
    movgt r5, #0xfa000
    bgt p8_L8
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne p8_L8
    ldr r0, [sp, #0x1c]
    cmp r0, #0xc8000
    movgt r5, #0xc8000
p8_L8:
    cmp r5, #0
    ble p8_L9
    str r8, [sp]
    add r0, sp, #0x28
    str r5, [sp, #4]
    str r0, [sp, #8]
    mov r0, r10
    mov r3, r9
    ldmia r11, {r1, r2}
    bl _ZN9CUtilGame21clampStepTowardTargetElllllP8FieldPos
    cmp r0, #0
    ldrne r9, [sp, #0x28]
    ldrne r8, [sp, #0x2c]
    strne r5, [sp, #0x1c]
p8_L9:
    ldr r0, [r11, #4]
    ldr r1, [r11]
    sub r0, r8, r0
    sub r1, r9, r1
    bl FX_Atan2Idx
    str r0, [sp, #0x20]
    mov r0, r4
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq p8_L11
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq p8_L10
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame24isBallClearOrThrowGroundEi
    cmp r0, #0
    beq p8_L11
p8_L10:
    mov r0, r4
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r10
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r2, [sp, #0x20]
    str r0, [sp, #0x18]
    mov r2, r2, lsl #0x10
    str r0, [sp, #0x38]
    str r0, [sp, #0x40]
    ldr r0, =gGoalAreaBounds
    mov r2, r2, lsr #0x10
    ldr r1, [r0, #8]
    ldr r0, [r0]
    add r1, r1, #0x4000
    sub r0, r0, #0x4000
    add r3, sp, #0x34
    str r1, [sp, #0x3c]
    str r0, [sp, #0x34]
    ldmia r11, {r0, r1}
    bl _Z24IsAngleWithinSegmentSpanlltPK12FieldSegment
    cmp r0, #0
    beq p8_L11
    ldr r0, [r11, #4]
    ldr r1, [r11, #4]
    sub r0, r0, r8
    movs r2, r0, lsl #1
    ldr r0, [sp, #0x18]
    rsbmi r2, r2, #0
    subs r0, r0, r1
    rsbmi r0, r0, #0
    cmp r0, r2
    bge p8_L11
    ldr r0, =gFieldEnvData
    ldmia r11, {r1, r2}
    ldr r0, [r0, #0xd4]
    ldr r8, [sp, #0x18]
    cmp r9, r0
    ldrlt r0, =gGoalAreaBounds
    ldrlt r0, [r0]
    sublt r9, r0, #0x4000
    ldrge r0, =gGoalAreaBounds
    ldrge r0, [r0, #8]
    addge r9, r0, #0x4000
    ldr r0, [sp, #0x18]
    sub r1, r9, r1
    sub r0, r0, r2
    bl FX_Atan2Idx
    str r0, [sp, #0x20]
p8_L11:
    ldr r0, [sp, #0x20]
    ldr r2, =gBall
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    stmia sp, {r0, r7}
    add r0, sp, #0x30
    str r6, [sp, #8]
    str r0, [sp, #0xc]
    add r5, sp, #0x24
    ldr r3, [sp, #0x1c]
    mov r0, r10
    mov r1, r4
    str r5, [sp, #0x10]
    bl _ZN9CUtilGame14launchPassBallEv
    cmp r7, #0xf
    beq p8_L14
    ldr r0, [sp, #0x1c]
    cmp r0, #0x50000
    blt p8_L12
    mov r0, #3
    b p8_L13
p8_L12:
    mov r0, #4
p8_L13:
    bl _Z20NotifyMatchBallEventi
p8_L14:
    mvn r5, #0
    cmp r7, #0xe
    cmpne r6, #5
    moveq r5, #5
    beq p8_L15
    cmp r7, #0xf
    movne r5, #4
p8_L15:
    ldr r0, [r4, #0x84]
    ldr r1, [r0]
    ldr r0, [r0, #4]
    sub r1, r9, r1
    sub r0, r8, r0
    bl FX_Atan2Idx
    cmp r7, #0xe
    beq p8_L16
    cmp r7, #0xf
    beq p8_L17
    b p8_L18
p8_L16:
    mov r0, r0, lsl #0x10
    ldr r1, [r4, #0x84]
    mov r0, r0, lsr #0x10
    strh r0, [r1, #0x18]
    bl _Z24AngleToDiagonalDirectiont
    b p8_L19
p8_L17:
    ldr r0, [r4, #0x84]
    ldrb r3, [r0, #0x1a]
    b p8_L20
p8_L18:
    mov r0, r0, lsl #0x10
    ldr r1, [r4, #0x84]
    mov r0, r0, lsr #0x10
    strh r0, [r1, #0x18]
    bl _Z16AngleToDirectiont
p8_L19:
    mov r3, r0
p8_L20:
    cmp r5, #0
    ldr r8, =gBall
    mov r9, #0
    blt p8_L21
    ldr r0, =g3DFieldSprite
    str r9, [sp]
    ldr r0, [r0]
    mov r1, r4
    mov r2, r5
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
p8_L21:
    str r9, [sp]
    mov r5, #1
    mov r0, r10
    mov r1, r4
    mov r3, r9
    mov r2, #0xf
    str r5, [sp, #4]
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
    ldr r0, [r8, #0x48]
    bl _Z7GetUniti
    ldr r1, [sp, #0x20]
    mov r2, r0
    mov r1, r1, lsl #0x10
    mov r1, r1, lsr #0x10
    str r1, [sp]
    ldrh r3, [sp, #0x24]
    ldr r1, [sp, #0xd4]
    mov r0, r10
    stmib sp, {r3, r7}
    str r6, [sp, #0xc]
    str r9, [sp, #0x10]
    str r1, [sp, #0x14]
    ldr r3, [sp, #0x30]
    mov r1, r8
    bl _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii
    ldrb r0, [r8, #0x5c]
    cmp r0, #0
    bne p8_L22
    mov r0, r10
    mov r2, r4
    mov r3, r9
    mov r1, #0x1a
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    ldr r1, [r0]
    add r1, r1, #1
    str r1, [r0]
p8_L22:
    cmp r7, #0x11
    ldr r5, =gBall
    mov r6, #0
    cmpne r7, #0x12
    bne p8_L23
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    mov r3, r0
    mov r0, r10
    mov r1, r4
    mov r2, r7
    bl _ZN9CUtilGame19notifyBallKickEventEi
    mov r0, r10
    mov r2, r4
    mov r1, #4
    bl _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit
    add sp, sp, #0xa4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p8_L23:
    cmp r7, #0x13
    cmpne r7, #0x16
    bne p8_L24
    ldr r2, =gBall
    mov r0, r10
    mov r1, r4
    mov r3, r6
    bl _ZN9CUtilGame19getUnitKickAccuracyEP4Unit
    mov r0, r10
    mov r2, r4
    mov r3, r6
    mov r1, #0x1b
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv
    add sp, sp, #0xa4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
p8_L24:
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    addeq sp, sp, #0xa4
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r3, [sp, #0xd0]
    mov r0, r10
    mov r1, r4
    mov r2, r5
    bl _ZN9CUtilGame19getUnitKickAccuracyEP4Unit
    ldrb r0, [r5, #0x5c]
    cmp r0, #2
    addne sp, sp, #0xa4
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r2, r4
    mov r1, #4
    bl _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit
    add sp, sp, #0xa4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::launchCornerKickBall(void)
{
    // Corner kick ball launch
}
#else
asm void CUtilGame::launchCornerKickBall(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x20
    ldr r9, [sp, #0x40]
    mov r6, r0
    mov r7, r1
    mov r5, r2
    mov r4, r3
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0x20
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r6
    mov r1, r7
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r8, r0
    addeq sp, sp, #0x20
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r0, =gBall
    ldrsh r1, [r8, #0x94]
    ldr r0, [r0, #0x48]
    cmp r1, r0
    addne sp, sp, #0x20
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r9, #0
    blt p9_L0
    cmp r9, #1
    ble p9_L1
p9_L0:
    add sp, sp, #0x20
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
p9_L1:
    cmp r9, #0
    moveq r10, #2
    beq p9_L2
    cmp r9, #1
    moveq r10, #3
p9_L2:
    ldr r7, =gBall
    mov r0, r6
    ldr r2, [r7, #4]
    mov r1, r5
    str r2, [sp]
    ldr r3, [r7]
    mov r2, r4
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    ldmia r7, {r1, r2}
    mov r7, r0
    sub r0, r4, r2
    sub r1, r5, r1
    bl FX_Atan2Idx
    add r1, sp, #0x1c
    mov r3, r9
    mov r9, r0
    str r1, [sp]
    add r0, sp, #0x18
    str r0, [sp, #4]
    mov r0, #0x1f4000
    str r0, [sp, #8]
    mov r0, r6
    mov r1, r8
    mov r2, r7
    bl _ZN9CUtilGame26calcPassLaunchSpeedAndElevElliPlPti
    cmp r7, #0x50000
    blt p9_L3
    mov r0, #3
    b p9_L4
p9_L3:
    mov r0, #4
p9_L4:
    bl _Z20NotifyMatchBallEventi
    ldr r0, [r8, #0x84]
    ldr r1, [r0]
    ldr r0, [r0, #4]
    sub r1, r5, r1
    sub r0, r4, r0
    bl FX_Atan2Idx
    mov r0, r0, lsl #0x10
    ldr r1, [r8, #0x84]
    mov r0, r0, lsr #0x10
    strh r0, [r1, #0x18]
    bl _Z16AngleToDirectiont
    mov r4, #0
    ldr r1, =g3DFieldSprite
    str r4, [sp]
    mov r3, r0
    ldr r0, [r1]
    mov r1, r8
    mov r2, #4
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
    str r9, [sp]
    ldrh r1, [sp, #0x18]
    mov r0, r6
    mov r6, #1
    stmib sp, {r1, r10}
    str r4, [sp, #0xc]
    str r6, [sp, #0x10]
    ldr r5, =gBall
    str r4, [sp, #0x14]
    ldr r3, [sp, #0x1c]
    mov r2, r8
    mov r1, r5
    bl _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii
    mov r0, r5
    mov r1, r6
    bl _ZN9BallState12setNoArcFlagEh
    mov r0, r5
    mov r1, r6
    bl _ZN9BallState14setShootFlag02Ei
    mov r0, r6
    add sp, sp, #0x20
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::launchGoalKickBall(void)
{
    // Goal kick ball launch
}
#else
asm void CUtilGame::launchGoalKickBall(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x28
    ldr r6, [sp, #0x54]
    mov r10, r0
    mov r9, r1
    mov r8, r2
    mov r7, r3
    ldr r5, [sp, #0x58]
    bl _ZN9CUtilGame17getMatchPlayStateEv
    ldr r1, [r6, #0x48]
    cmp r1, #0
    addlt sp, sp, #0x28
    movlt r0, #0
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r0, #0
    cmpne r0, #1
    addne sp, sp, #0x28
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r5, #0
    bne p10_L0
    mov r0, r1
    bl _Z7GetUniti
    movs r5, r0
    addeq sp, sp, #0x28
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
p10_L0:
    ldr r4, [sp, #0x50]
    str r7, [sp]
    mov r0, r10
    mov r1, r5
    mov r2, r9
    mov r3, r8
    str r4, [sp, #4]
    bl _ZN9CUtilGame22calcPassInterceptPointEv
    ldr r1, [r6, #4]
    mov r7, r0
    str r1, [sp]
    ldr r3, [r6]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    mov r4, r0
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq p10_L1
    cmp r4, #0xfa000
    bgt p10_L2
p10_L1:
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne p10_L3
    cmp r4, #0xc8000
    ble p10_L3
p10_L2:
    str r8, [sp]
    mov r11, #0xc8000
    add r0, sp, #0x1c
    str r11, [sp, #4]
    str r0, [sp, #8]
    mov r0, r10
    mov r3, r9
    ldmia r6, {r1, r2}
    bl _ZN9CUtilGame21clampStepTowardTargetElllllP8FieldPos
    cmp r0, #0
    ldrne r9, [sp, #0x1c]
    ldrne r8, [sp, #0x20]
    movne r4, r11
p10_L3:
    ldr r0, [r6, #4]
    ldr r1, [r6]
    sub r0, r8, r0
    sub r1, r9, r1
    bl FX_Atan2Idx
    mov r8, r0
    mov r0, r8, lsl #0x10
    mov r0, r0, lsr #0x10
    stmia sp, {r0, r7}
    ldr r1, [sp, #0x50]
    add r0, sp, #0x24
    str r1, [sp, #8]
    str r0, [sp, #0xc]
    add r9, sp, #0x18
    mov r0, r10
    mov r1, r5
    mov r2, r6
    mov r3, r4
    str r9, [sp, #0x10]
    bl _ZN9CUtilGame14launchPassBallEv
    ldr r0, [r6, #0x48]
    bl _Z7GetUniti
    mov r1, r8, lsl #0x10
    mov r1, r1, lsr #0x10
    str r1, [sp]
    ldrh r3, [sp, #0x18]
    mov r2, r0
    ldr r1, [sp, #0x50]
    stmib sp, {r3, r7}
    str r1, [sp, #0xc]
    mov r5, #1
    str r5, [sp, #0x10]
    mov r4, #0
    str r4, [sp, #0x14]
    ldr r3, [sp, #0x24]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii
    strb r4, [r6, #0x5c]
    mov r0, r5
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::launchBall(BallState *ball, Unit *unit, fx32 speed, u16 angle, u16 elevAngle, int kickType, int arg7, int arg8, int arg9)
{
    (void)ball; (void)unit; (void)speed; (void)angle; (void)elevAngle; (void)kickType; (void)arg7; (void)arg8; (void)arg9;
}
#else
asm void CUtilGame::launchBall(BallState *ball, Unit *unit, fx32 speed, u16 angle, u16 elevAngle, int kickType, int arg7, int arg8, int arg9)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    ldr r7, [sp, #0x48]
    ldr r6, [sp, #0x4c]
    str r0, [sp, #4]
    mov r10, r1
    mov r9, r2
    mov r8, r3
    mov r4, #0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0x24
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, #1
    str r0, [sp]
    mov r2, r6, lsl #0x10
    ldr r3, [r10, #8]
    ldr r0, [sp, #4]
    mov r1, r8
    mov r2, r2, lsr #0x10
    bl _ZN9CUtilGame19calcBallFlightRangeEltlh
    mov r1, r7, asr #4
    mov r1, r1, lsl #1
    add r2, r1, #1
    ldr r3, =FX_SinCosTable_
    mov r2, r2, lsl #1
    mov r1, r1, lsl #1
    mov r11, r0
    ldrsh r2, [r3, r2]
    ldrsh r0, [r3, r1]
    smull r1, r5, r11, r2
    adds r1, r1, #0x800
    smull r3, r2, r11, r0
    adc r0, r5, r4
    adds r3, r3, #0x800
    adc r2, r2, r4
    mov r1, r1, lsr #0xc
    mov r3, r3, lsr #0xc
    orr r1, r1, r0, lsl #20
    ldr r4, [r10]
    ldr r0, [r10, #4]
    orr r3, r3, r2, lsl #20
    add r5, r4, r1
    cmp r9, #0
    add r4, r0, r3
    ldrnesh r0, [r9, #0x94]
    strne r0, [r10, #0x4c]
    bne p11_L0
    ldr r0, [r10, #0x4c]
    bl _Z7GetUniti
    movs r9, r0
    bne p11_L0
    ldr r0, [r10, #0x48]
    str r0, [r10, #0x4c]
    bl _Z7GetUniti
    mov r9, r0
    mov r8, #0x10000
p11_L0:
    ldr r12, [r10]
    ldr r3, [r10, #4]
    ldr r2, [sp, #0x50]
    mvn r0, #0
    str r0, [r10, #0x48]
    mov r1, #0
    str r4, [r10, #0x1c]
    mov r4, r1
    mov r0, r10
    str r5, [r10, #0x18]
    str r4, [r10, #0x44]
    str r12, [r10, #0x20]
    str r3, [r10, #0x24]
    strb r2, [r10, #0x58]
    bl _ZN9BallState13setBallLockedEi
    mov r0, r10
    mov r1, r4
    bl _ZN9BallState14setBallStoppedEi
    ldr r0, [r10, #0x30]
    ldr r2, =FX_SinCosTable_
    cmp r0, #0
    strge r0, [r10, #0x40]
    movlt r0, r4
    strlt r0, [r10, #0x40]
    strlt r0, [r10, #0x30]
    mov r0, r6, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    mov r1, r1, lsl #1
    mov r0, r0, lsl #1
    ldrsh r1, [r2, r1]
    ldrsh r0, [r2, r0]
    ldr r2, [sp, #0x50]
    smull r1, r5, r8, r1
    smull r4, r3, r8, r0
    adds r1, r1, #0x800
    adc r0, r5, #0
    mov r5, r1, lsr #0xc
    adds r4, r4, #0x800
    adc r1, r3, #0
    mov r3, r4, lsr #0xc
    orr r5, r5, r0, lsl #20
    orr r3, r3, r1, lsl #20
    cmp r2, #0x16
    str r8, [r10, #0x34]
    str r5, [r10, #0x38]
    str r3, [r10, #0x3c]
    strh r6, [r10, #0x50]
    mov r2, #0
    beq p11_L1
    ldrb r1, [r10, #0x5f]
    mov r0, r2
    tst r1, #0x40
    movne r2, #1
    cmp r2, #0
    beq p11_L4
p11_L1:
    mov r4, #2
    mov r0, r4
    bl _ZN6Random5RandAEm
    cmp r0, #0
    subne r0, r4, #3
    moveq r0, #1
    mov r0, r0, lsl #0x18
    movs r5, r0, asr #0x18
    ldrmi r1, =0x0000EAAB
    ldr r0, =0x00000AAA
    ldrpl r1, =0x00001555
    mov r4, r1, lsl #0x10
    bl _ZN6Random5RandAEm
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    mul r1, r0, r5
    str r0, [sp, #8]
    adds r2, r1, r4, lsr #16
    ldr r0, [sp, #8]
    rsbmi r2, r2, #0
    mul r1, r0, r5
    add r0, r1, r4, lsr #16
    mov r0, r0, lsl #0x10
    str r0, [sp, #0x18]
    ldr r0, [sp, #4]
    mov r2, r2, lsl #0x10
    ldr r0, [r0, #0x194]
    mov r2, r2, lsr #0x10
    str r2, [sp, #0xc]
    ldr r2, [sp, #0x18]
    mov r1, r10
    mov r4, r2, lsr #0x10
    bl _ZN12CBallPhysics13getStepLengthEP9BallState
    add r1, r11, r11, lsr #31
    str r0, [sp, #0x10]
    mov r0, r1, asr #1
    ldr r1, [sp, #0x10]
    bl FX_Div
    ldr r1, [sp, #0x18]
    ldr r12, =FX_SinCosTable_
    add r1, r7, r1, lsr #16
    mov r1, r1, lsl #0x10
    mov r1, r1, lsr #0x10
    mov r1, r1, asr #4
    mov r1, r1, lsl #1
    mov r11, r0
    mov r0, r1, lsl #1
    ldrsh r3, [r12, r0]
    ldr r0, [r10, #0x20]
    add r1, r1, #1
    str r0, [sp, #0x14]
    mov r1, r1, lsl #1
    ldr r0, [sp, #0x10]
    ldrsh r1, [r12, r1]
    smull r12, r3, r0, r3
    smull r1, lr, r0, r1
    adds r0, r12, #0x800
    adc r3, r3, #0
    mov r12, r0, lsr #0xc
    orr r12, r12, r3, lsl #20
    smull r3, r0, r12, r11
    adds r3, r3, #0x800
    adc r0, r0, #0
    mov r3, r3, lsr #0xc
    ldr r2, [r10, #0x24]
    orr r3, r3, r0, lsl #20
    add r0, r2, r3
    adds r1, r1, #0x800
    str r0, [sp, #0x20]
    adc r0, lr, #0
    mov r2, r1, lsr #0xc
    orr r2, r2, r0, lsl #20
    smull r1, r0, r2, r11
    adds r1, r1, #0x800
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    ldr r0, [sp, #0x14]
    add r0, r0, r1
    str r0, [sp, #0x1c]
    mov r0, r9
    bl _Z20GetOpponentPitchSideP4Unit
    ldr r2, =gGoalAreaBounds
    add r1, r10, #0x18
    add r0, r2, r0, lsl #4
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    ldrsh r1, [r10, #0x54]
    cmp r1, #0
    bne p11_L3
    cmp r0, #0
    beq p11_L2
    sub r0, r7, r4
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    str r0, [sp, #8]
    add r0, r10, #0x20
    add r1, r10, #0x18
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r1, r0
    ldr r0, [sp, #8]
    mov r2, #0x4000
    bl _Z18IsAngleWithinRangettt
p11_L2:
    ldr r0, =gFieldBounds
    add r1, sp, #0x1c
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    rsbeq r0, r5, #0
    addeq r0, r4, r0, lsl #14
    moveq r0, r0, lsl #0x10
    moveq r4, r0, lsr #0x10
    add r0, r7, r4
    strh r0, [r10, #0x52]
    ldrh r0, [r10, #0x52]
    mov r1, r11
    sub r0, r7, r0
    mov r0, r0, lsl #0x10
    mov r0, r0, asr #0x10
    bl FX_Div
    strh r0, [r10, #0x54]
p11_L3:
    ldr r0, [sp, #0xc]
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    ldr r0, =FX_SinCosTable_
    mov r1, r1, lsl #1
    ldrsh r1, [r0, r1]
    smull r2, r1, r6, r1
    adds r2, r2, #0x800
    adc r1, r1, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    mov r1, r2, lsl #0x10
    add r1, r6, r1, lsr #16
    mov r1, r1, lsl #0x10
    mov r3, r1, lsr #0x10
    mov r1, r3, asr #4
    mov r1, r1, lsl #1
    add r2, r1, #1
    mov r2, r2, lsl #1
    ldrsh r2, [r0, r2]
    mov r1, r1, lsl #1
    ldrsh r0, [r0, r1]
    smull r1, r2, r8, r2
    strh r3, [r10, #0x50]
    adds r3, r1, #0x800
    smull r1, r0, r8, r0
    adc r2, r2, #0
    adds r1, r1, #0x800
    mov r3, r3, lsr #0xc
    orr r3, r3, r2, lsl #20
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    str r3, [r10, #0x38]
    str r1, [r10, #0x3c]
    b p11_L5
p11_L4:
    strh r7, [r10, #0x52]
    strh r0, [r10, #0x54]
p11_L5:
    ldrb r1, [r10, #0x5f]
    ldrh r2, [r10, #0x52]
    ldr r0, [r10, #0x38]
    and r1, r1, #0x48
    strb r1, [r10, #0x5f]
    mov r2, r2, asr #8
    cmp r0, #0
    mov r1, #1
    movle r1, #0
    mov r0, r10
    strb r2, [r10, #0x5d]
    bl _ZN9BallState14setShootFlag01Ei
    ldr r4, [sp, #0x54]
    ldr r2, [sp, #0x5c]
    ldrb r1, [sp, #0x58]
    ldr r0, =gBall
    strb r4, [r10, #0x5e]
    cmp r1, #0
    ldrb r3, [r0, #0x5f]
    and r2, r2, #0xff
    addne sp, sp, #0x24
    orr r1, r3, r2
    strb r1, [r0, #0x5f]
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r3, [sp, #0x50]
    ldr r0, [sp, #4]
    mov r1, r9
    mov r2, r10
    str r4, [sp]
    bl _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setupShootRecordNow(Unit *shooter, Unit *keeper, ShootRecord *rec)
{
    (void)shooter; (void)keeper; (void)rec;
}
#else
asm void CUtilGame::setupShootRecordNow(Unit *shooter, Unit *keeper, ShootRecord *rec)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    mov r10, r0
    mov r9, r1
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldr r4, =gBall
    mov r5, r0
    ldr r0, [r4, #0x4c]
    bl _Z7GetUniti
    mov r8, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame15stunUnitOnPitchEP4Unit
    mov r1, r4
    mov r0, r10
    ldrsh r2, [r9, #0x94]
    bl _ZN9CUtilGame20updateBallTargetMarkEv
    mov r0, r10
    bl _ZN9CUtilGame25clearFinalWaypointIndicesEv
    ldr r0, =gLogicThink
    ldrb r0, [r0, #0x887]
    cmp r0, #0
    beq p12_L0
    ldr r0, [r9, #0x84]
    ldrh r0, [r0, #0x16]
    tst r0, #0x1000
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq p12_L0
    mov r3, #1
    str r3, [sp]
    str r3, [sp, #4]
    ldrsh r1, [r9, #0x94]
    mov r0, r10
    sub r2, r3, #2
    bl _ZN9CUtilGame25triggerShootChainCutsceneEiiiii
p12_L0:
    ldr r0, =gBall
    ldr r4, [r0, #0x38]
    cmp r4, #0
    movle r4, #0x5000
    ble p12_L1
    ldr r0, =0x00000CCD
    mov r1, r4, asr #0x1f
    umull r3, r2, r4, r0
    adds r3, r3, #0x800
    mla r2, r1, r0, r2
    adc r0, r2, #0
    mov r4, r3, lsr #0xc
    orr r4, r4, r0, lsl #20
p12_L1:
    mov r0, #8
    bl _ZN6Random5RandBEm
    mov r1, #0xa
    mul r1, r0, r1
    add r1, r1, #5
    ldr r0, =0x6C16C16D
    mov r2, r1, lsl #0x10
    umull r0, r3, r2, r0
    rsb r0, r3, r1, lsl #16
    add r3, r3, r0, lsr #1
    mov r1, r3, lsl #8
    mov r0, #0x64
    mov r7, r1, lsr #0x10
    bl _ZN6Random5RandBEm
    cmp r0, #0x46
    ldrhs r0, =gBall
    ldrhsh r0, [r0, #0x52]
    addhs r0, r0, #0x8000
    movhs r0, r0, lsl #0x10
    movhs r0, r0, lsr #0x10
    bhs p12_L2
    mov r0, #0x10000
    bl _ZN6Random5RandBEm
p12_L2:
    mov r11, #9
    mov r3, r0, lsl #0x10
    mov r0, r10
    mov r1, r9
    mov r2, r11
    sub r4, r4, #0x1000
    mov r6, r3, lsr #0x10
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    cmp r4, r0
    ble p12_L3
    mov r0, r10
    mov r1, r9
    mov r2, r11
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    mov r4, r0
p12_L3:
    mov r0, #6
    bl _Z20NotifyMatchBallEventi
    str r6, [sp]
    ldr r6, =gBall
    str r7, [sp, #4]
    mov r0, #9
    str r0, [sp, #8]
    mov r7, #0
    str r7, [sp, #0xc]
    str r7, [sp, #0x10]
    mov r0, r10
    mov r1, r6
    mov r2, r9
    mov r3, r4
    str r7, [sp, #0x14]
    bl _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii
    mov r1, r8
    mov r0, r10
    mov r2, r9
    mov r3, r6
    bl _ZN9CUtilGame21markOpponentBallTouchEP4UnitS1_P9BallState
    strb r7, [r6, #0x5c]
    cmp r5, #0
    beq p12_L4
    ldrsb r1, [r5, #0xd]
    ldrsh r0, [r9, #0x94]
    cmp r1, r0
    streqb r7, [r5, #0xe]
p12_L4:
    ldrsh r1, [r9, #0x94]
    mov r0, r10
    mov r2, #1
    bl _ZN9CUtilGame22startShootCameraEffectEi
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
