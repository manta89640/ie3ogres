// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "GameData.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _Z10IsSameTeamii(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z14IsPosInGoalNetlll(void);
void _Z18IsPosInFieldBoundsll(void);
void _Z21NotifyPlayScreenEventi(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink12isMiniBattleEv(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN11CLogicThink20getCurrentBattleInfoEv(void);
void _ZN11ShootRecord14setKeeperPowerEi(void);
void _ZN11ShootRecord15setShooterPowerEi(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit14getThinkActionEv(void);
void _ZN9BallState14setBallStoppedEi(void);
void _ZN9BallState24getCurrentOrLastOwnerIdxEv(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame15onBallTrapLooseEP4Uniti(void);
void _ZN9CUtilGame16allocShootRecordEv(void);
void _ZN9CUtilGame16onBallOutOfBoundsEv(void);
void _ZN9CUtilGame16getGoalNetDepthYEil(void);
void _ZN9CUtilGame17isMiniMatchActiveEv(void);
void _ZN9CUtilGame17onFielderTrapBallEP4Unit(void);
void _ZN9CUtilGame17onKeeperCatchBallEP4Unit(void);
void _ZN9CUtilGame17onLooseBallCaughtEP4Unit(void);
void _ZN9CUtilGame17resetMatchRecordsEv(void);
void _ZN9CUtilGame21clearAntiShootDisplayEi(void);
void _ZN9CUtilGame17setMatchEventModeEi(void);
void _ZN9CUtilGame17setMatchPlayStateEi(void);
void _ZN9CUtilGame17syncBallRenderPosEP9BallState(void);
void _ZN9CUtilGame20getCurrentReplayBallEi(void);
void _ZN9CUtilGame18onPassInterceptedEP4Unit(void);
void _ZN9CUtilGame18doesSegmentHitUnitEPK12FieldSegmentP4Uniti(void);
void _ZN9CUtilGame19calcBallNextStepPosEP9BallStatePlS2_(void);
void _ZN9CUtilGame18checkBallGoalCrossElllP8FieldPosi(void);
void _ZN9CUtilGame18isAwayClearAllowedEv(void);
void _ZN9CUtilGame19getMatchRuleTargetXEi(void);
void _ZN9CUtilGame19getMatchRuleTargetYEi(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19onShootChainTriggerEP4Unit(void);
void _ZN9CUtilGame19setupShootRecordNowEP4UnitS1_P11ShootRecord(void);
void _ZN9CUtilGame20getPossessionTeamIdxEv(void);
void _ZN9CUtilGame19handleBallGoalCrossEP9BallStatePlS2_ii(void);
void _ZN9CUtilGame20shouldPlayTrapMotionEi(void);
void _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState(void);
void _ZN9CUtilGame21checkBallPhysicsBoundEP9BallStatellPv(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame17getMatchPlayStateEv(void);
void _ZN9CUtilGame21resetBallPhysicsStateEP9BallState(void);
void _ZN9CUtilGame21stepBallFlightPhysicsEP9BallStatell(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame22setTeamShootChainStateEii(void);
void _ZN9CUtilGame22updateBallPhysicsFrameEP9BallStatellhh(void);
void _ZN9CUtilGame23finalizeAntiShootRecordEi(void);
void _ZN9CUtilGame23finalizeBallPhysicsStepEP9BallState(void);
void _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl(void);
void _ZN9CUtilGame23handleBallPostCollisionEP9BallStatePlS2_h(void);
void _ZN9CUtilGame23handleBallWallCollisionEP9BallStatePlS2_ihh(void);
void _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitiiihS1_i(void);
void _ZN9CUtilGame24findNearestUnitToBallPosEP9BallStatePl(void);
void _ZN9CUtilGame25getCurrentAntiShootRecordEv(void);
void _ZN9CUtilGame25triggerShootChainCutsceneEiiiii(void);
extern u8 gBallPickupScratch[];
}
#endif

void CUtilGame::updateBallMain(void)
{
    if (getMatchPlayState() == 1) {
        return;
    }
    gBall.setBallFlag80(FALSE);
    Unit *owner = GetUnit(gBall.ownerUnitIdx);
    if (ballControlFlag != 0) {
        resumeShootAfterDeflect(owner);
    }
    gBall.prevPos.x = gBall.pos.x;
    gBall.prevPos.y = gBall.pos.y;
    gBall.prevPos.z = gBall.pos.z;
    if (owner != NULL) {
        updateDribblingBallPos(owner);
    } else if (!gBall.isStopped()) {
        updateFreeBallFlight();
    } else if (isBallZonePkShoot(getBallZoneIdx()) && gGameData.matchPhase == 13) {
        setBallZoneIdx(8);
        recordPkKickResult(2);
        return;
    }
    if (gBall.noArcFlag == 1 || gBall.ownerUnitIdx > -1) {
        setBallTrailVisible(FALSE);
    }
    updateBallGroundShadow();
    if (gBall.isInSpecialState() && !isSpecialShootAnimActive()) {
        updateSpecialBallEffect();
    }
}

#ifdef NONMATCHING
void CUtilGame::updateFreeBallFlight(void)
{
    resetBallPhysicsState(&gBall);
    gBall.setBallStopped(FALSE);
    fx32 nextX, nextY;
    calcBallNextStepPos(&gBall, &nextX, &nextY);
    stepBallFlightPhysics(&gBall, nextX, nextY);
    updateBallPhysicsFrame(&gBall, nextX, nextY, 1, 0);
    syncBallRenderPos(&gBall);
    checkBallPhysicsBound(&gBall, nextX, nextY, (void *)gBall.flightHeight);
    finalizeBallPhysicsStep(&gBall);
}
#else
asm void CUtilGame::updateFreeBallFlight(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x28
    ldr r4, =gBall
    mov r10, r0
    mov r0, r4
    bl _ZN9BallState24getCurrentOrLastOwnerIdxEv
    mov r6, r0
    mov r0, r10
    mov r1, r4
    mov r8, #0
    bl _ZN9CUtilGame21resetBallPhysicsStateEP9BallState
    mov r0, r4
    mov r1, r8
    bl _ZN9BallState14setBallStoppedEi
    ldr r0, [r4]
    mov r1, r4
    str r0, [sp, #0x1c]
    mov r0, r10
    add r2, sp, #0x24
    add r3, sp, #0x20
    ldmib r4, {r5, r11}
    bl _ZN9CUtilGame19calcBallNextStepPosEP9BallStatePlS2_
    ldr r2, [sp, #0x24]
    ldr r3, [sp, #0x20]
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21stepBallFlightPhysicsEP9BallStatell
    ldr r1, [r10, #0x288]
    ldr r0, [r4, #0x30]
    cmp r0, r1
    ldrb r1, [r4, #0x58]
    mov r0, r10
    movgt r8, #1
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq free_L0
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrnesb r6, [r0, #0xc]
free_L0:
    mov r0, r10
    mov r1, #1
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x20]
    cmp r1, r0
    cmpgt r5, r0
    mov r1, #0
    mov r0, r10
    mov r2, r1
    movle r7, #1
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x20]
    mov r9, #0
    cmp r1, r0
    cmplt r5, r0
    ldr r0, [sp, #0x1c]
    movge r7, #0
    stmia sp, {r0, r5, r11}
    str r6, [sp, #0xc]
    str r7, [sp, #0x10]
    ldrb r1, [r4, #0x5e]
    mov r0, r10
    str r1, [sp, #0x14]
    str r9, [sp, #0x18]
    ldr r1, [sp, #0x24]
    ldr r2, [sp, #0x20]
    ldr r3, [r4, #0x30]
    bl _ZN9CUtilGame18checkBallGoalCrossElllP8FieldPosi
    cmp r0, #0
    movne r9, #1
    cmp r9, #0
    beq free_L1
    str r7, [sp]
    mov r7, #0
    add r2, sp, #0x24
    add r3, sp, #0x20
    mov r0, r10
    mov r1, r4
    str r7, [sp, #4]
    bl _ZN9CUtilGame19handleBallGoalCrossEP9BallStatePlS2_ii
    cmp r0, #0
    movne r9, r7
free_L1:
    cmp r9, #0
    mov r7, #1
    bne free_L3
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    beq free_L3
    ldr r0, [sp, #0x1c]
    mov r1, r5
    mov r2, r11
    bl _Z14IsPosInGoalNetlll
    cmp r0, #0
    movne r9, r7
    bne free_L3
    ldr r0, [sp, #0x24]
    ldr r1, [sp, #0x20]
    ldr r2, [r4, #0x30]
    bl _Z14IsPosInGoalNetlll
    cmp r0, #0
    beq free_L3
    mov r0, r10
    mov r1, r7
    mov r2, #0
    bl _ZN9CUtilGame16getGoalNetDepthYEil
    ldr r1, [sp, #0x20]
    cmp r1, r0
    bgt free_L2
    cmp r5, r0
    movgt r9, r7
free_L2:
    mov r1, #0
    mov r0, r10
    mov r2, r1
    bl _ZN9CUtilGame16getGoalNetDepthYEil
    ldr r1, [sp, #0x20]
    cmp r1, r0
    blt free_L3
    cmp r5, r0
    movlt r9, #1
free_L3:
    add r5, sp, #0x24
    add r11, sp, #0x20
    mov r0, r10
    mov r1, r4
    mov r2, r5
    mov r3, r11
    str r9, [sp]
    bl _ZN9CUtilGame23handleBallPostCollisionEP9BallStatePlS2_h
    cmp r8, #0
    bne free_L5
    mov r8, #1
    mov r0, r10
    mov r1, r8
    mov r7, #0
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    beq free_L4
    mov r2, #0x6000
    mov r0, r10
    mov r1, r8
    rsb r2, r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x20]
    cmp r1, r0
    bgt free_L4
    stmia sp, {r8, r9}
    mov r2, r5
    mov r5, r7
    mov r0, r10
    mov r1, r4
    mov r3, r11
    str r5, [sp, #8]
    bl _ZN9CUtilGame23handleBallWallCollisionEP9BallStatePlS2_ihh
free_L4:
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    beq free_L5
    mov r0, r10
    mov r1, r7
    sub r2, r7, #0x6000
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x20]
    cmp r1, r0
    blt free_L5
    stmia sp, {r7, r9}
    add r2, sp, #0x24
    add r3, sp, #0x20
    mov r0, r10
    mov r1, r4
    str r7, [sp, #8]
    bl _ZN9CUtilGame23handleBallWallCollisionEP9BallStatePlS2_ihh
free_L5:
    mov r7, #1
    str r7, [sp]
    mov r5, #0
    str r5, [sp, #4]
    ldr r2, [sp, #0x24]
    ldr r3, [sp, #0x20]
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame22updateBallPhysicsFrameEP9BallStatellhh
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame17syncBallRenderPosEP9BallState
    ldr r1, [r4, #0x30]
    mov r0, r10
    str r1, [sp]
    mov r1, r4
    ldr r2, [sp, #0x24]
    ldr r3, [sp, #0x20]
    bl _ZN9CUtilGame21checkBallPhysicsBoundEP9BallStatellPv
    ldrb r0, [r4, #0x5a]
    cmp r0, #1
    bne free_L7
    ldr r0, =gShootBlockZones
    ldr r0, [r0]
    ldrb r0, [r0, #0x10d]
    cmp r0, #1
    movne r7, r5
    cmp r7, #0
    beq free_L6
    mov r0, r10
    mov r1, #1
    bl _ZN9CUtilGame21clearAntiShootDisplayEi
free_L6:
    mov r0, r6
    bl _Z7GetUniti
    cmp r0, #0
    beq free_L7
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    mov r2, #0
    bl _ZN9CUtilGame22setTeamShootChainStateEii
free_L7:
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23finalizeBallPhysicsStepEP9BallState
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateSimpleBallFlight(void)
{
    resetBallPhysicsState(&gBall);
    gBall.setBallStopped(FALSE);
    fx32 nextX, nextY;
    calcBallNextStepPos(&gBall, &nextX, &nextY);
    stepBallFlightPhysics(&gBall, nextX, nextY);
    updateBallPhysicsFrame(&gBall, nextX, nextY, 1, 0);
    syncBallRenderPos(&gBall);
    checkBallPhysicsBound(&gBall, nextX, nextY, (void *)gBall.flightHeight);
    finalizeBallPhysicsStep(&gBall);
}
#else
asm void CUtilGame::updateSimpleBallFlight(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    ldr r4, =gBall
    mov r10, r0
    mov r0, r4
    bl _ZN9BallState24getCurrentOrLastOwnerIdxEv
    mov r8, r0
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21resetBallPhysicsStateEP9BallState
    mov r11, #0
    mov r0, r4
    mov r1, r11
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r10
    mov r1, r4
    add r2, sp, #0x20
    add r3, sp, #0x1c
    ldmia r4, {r5, r6, r7}
    bl _ZN9CUtilGame19calcBallNextStepPosEP9BallStatePlS2_
    ldr r2, [sp, #0x20]
    ldr r3, [sp, #0x1c]
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21stepBallFlightPhysicsEP9BallStatell
    mov r2, r11
    mov r0, r10
    mov r1, #1
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x1c]
    cmp r1, r0
    cmpgt r6, r0
    mov r1, #0
    mov r0, r10
    mov r2, r1
    movle r9, #1
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x1c]
    stmia sp, {r5, r6, r7}
    cmp r1, r0
    cmplt r6, r0
    mov r6, #0
    movge r9, #0
    str r8, [sp, #0xc]
    str r9, [sp, #0x10]
    ldrb r1, [r4, #0x5e]
    mov r0, r10
    mov r5, r6
    str r1, [sp, #0x14]
    str r6, [sp, #0x18]
    ldr r1, [sp, #0x20]
    ldr r2, [sp, #0x1c]
    ldr r3, [r4, #0x30]
    bl _ZN9CUtilGame18checkBallGoalCrossElllP8FieldPosi
    cmp r0, #0
    movne r6, #1
    cmp r6, #0
    beq simple_L0
    str r9, [sp]
    add r2, sp, #0x20
    add r3, sp, #0x1c
    mov r0, r10
    mov r1, r4
    str r5, [sp, #4]
    bl _ZN9CUtilGame19handleBallGoalCrossEP9BallStatePlS2_ii
simple_L0:
    mov r0, #1
    stmia sp, {r0, r5}
    ldr r2, [sp, #0x20]
    ldr r3, [sp, #0x1c]
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame22updateBallPhysicsFrameEP9BallStatellhh
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame17syncBallRenderPosEP9BallState
    ldr r1, [r4, #0x30]
    mov r0, r10
    str r1, [sp]
    ldr r2, [sp, #0x20]
    ldr r3, [sp, #0x1c]
    mov r1, r4
    bl _ZN9CUtilGame21checkBallPhysicsBoundEP9BallStatellPv
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23finalizeBallPhysicsStepEP9BallState
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::checkBallOrEncountInteraction(void)
{
    if (gBall.ownerUnitIdx < 0) {
        checkLooseBallPickup();
    } else {
        checkEncountTrigger();
    }
}

#ifdef NONMATCHING
void CUtilGame::checkLooseBallPickup(void)
{
    if (getMatchPlayState()) {
        return;
    }
    fx32 bestDist = FX32_CONST(500.0);
    findNearestUnitToBallPos(&gBall, &bestDist);
}
#else
asm void CUtilGame::checkLooseBallPickup(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x38
    mov r4, r0
    mvn r11, #0
    ldr r6, =gBall
    ldr r5, =gGameData
    mov r10, #0
    bl _ZN9CUtilGame14getBallZoneIdxEv
    mov r7, r0
    mov r0, #0x1f4000
    str r0, [sp, #0x24]
    cmp r7, #5
    mov r8, #9
    beq pickup_L0
    ldmia r6, {r0, r1}
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L0:
    ldrb r0, [r4, #0x328]
    cmp r0, #0
    beq pickup_L1
    cmp r7, #0
    addne sp, sp, #0x38
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L1:
    mov r0, r4
    bl _ZN9CUtilGame17getMatchPlayStateEv
    cmp r0, #6
    bne pickup_L2
    mov r0, r4
    bl _ZN9CUtilGame17isMiniMatchActiveEv
    cmp r0, #1
    cmpne r0, #6
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L2:
    cmp r7, #1
    bne pickup_L3
    mov r0, r4
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r1, r0
    mov r0, r4
    bl _ZN9CUtilGame19getMatchRuleTargetXEi
    ldr r1, [r6]
    cmp r1, r0
    addne sp, sp, #0x38
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r4
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r1, r0
    mov r0, r4
    bl _ZN9CUtilGame19getMatchRuleTargetYEi
    ldr r1, [r6, #4]
    cmp r1, r0
    addne sp, sp, #0x38
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L3:
    mov r0, r4
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    mov r9, r0
    ldrsb r0, [r9, #0x20]
    bl _Z7GetUniti
    ldrsb r1, [r9, #0x20]
    mov r7, r0
    cmp r1, r11
    beq pickup_L32
    ldrb r0, [r9, #0x29]
    mov r0, r0, lsl #0x1c
    mov r0, r0, lsr #0x1c
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne pickup_L32
    ldrb r0, [r9, #0x29]
    mov r0, r0, lsl #0x1c
    mov r0, r0, lsr #0x1c
    tst r0, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne pickup_L32
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne pickup_L27
    ldrb r0, [r5, #0x8f]
    cmp r0, #2
    movls r6, #1
    bls pickup_L8
    cmp r0, #3
    blo pickup_L4
    cmp r0, #5
    movls r6, #2
    bls pickup_L8
pickup_L4:
    ldrb r0, [r5, #0x8f]
    cmp r0, #6
    blo pickup_L5
    cmp r0, #8
    movls r6, #3
    bls pickup_L8
pickup_L5:
    ldrb r0, [r5, #0x8f]
    cmp r0, #9
    blo pickup_L6
    cmp r0, #0xb
    movls r6, #4
    bls pickup_L8
pickup_L6:
    ldrb r0, [r5, #0x8f]
    cmp r0, #0xc
    blo pickup_L7
    cmp r0, #0xe
    movls r6, #5
    bls pickup_L8
pickup_L7:
    mvn r6, #0
pickup_L8:
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    cmp r6, #4
    addls pc, pc, r6, lsl #2
    b pickup_L15
pickup_L9:
    b pickup_L15
    b pickup_L10
    b pickup_L11
    b pickup_L12
    b pickup_L14
pickup_L10:
    ldrh r1, [r0, #8]
    b pickup_L13
pickup_L11:
    b pickup_L10
pickup_L12:
    ldrh r1, [r0, #0xa]
pickup_L13:
    mov r0, #0x1e
    mul r2, r1, r0
    b pickup_L16
pickup_L14:
    b pickup_L12
pickup_L15:
    mov r2, #0
pickup_L16:
    ldr r0, [r5, #4]
    cmp r2, r0
    movlt r0, #1
    movge r0, #0
    cmp r0, #1
    bne pickup_L27
    ldrb r0, [r5, #0x8f]
    cmp r0, #2
    movls r0, #1
    bls pickup_L21
    cmp r0, #3
    blo pickup_L17
    cmp r0, #5
    movls r0, #2
    bls pickup_L21
pickup_L17:
    ldrb r0, [r5, #0x8f]
    cmp r0, #6
    blo pickup_L18
    cmp r0, #8
    movls r0, #3
    bls pickup_L21
pickup_L18:
    ldrb r0, [r5, #0x8f]
    cmp r0, #9
    blo pickup_L19
    cmp r0, #0xb
    movls r0, #4
    bls pickup_L21
pickup_L19:
    ldrb r0, [r5, #0x8f]
    cmp r0, #0xc
    blo pickup_L20
    cmp r0, #0xe
    movls r0, #5
    bls pickup_L21
pickup_L20:
    mvn r0, #0
pickup_L21:
    cmp r0, #4
    addls pc, pc, r0, lsl #2
    b pickup_L27
pickup_L22:
    b pickup_L27
    b pickup_L23
    b pickup_L24
    b pickup_L25
    b pickup_L26
pickup_L23:
    ldr r0, =gBallPickupScratch
    ldr r1, [r5, #8]
    ldr r0, [r0, #4]
    add r0, r1, r0
    str r0, [r5, #8]
    b pickup_L27
pickup_L24:
    ldr r0, =gBallPickupScratch
    ldr r1, [r5, #0xc]
    ldr r0, [r0, #4]
    add r0, r1, r0
    str r0, [r5, #0xc]
    b pickup_L27
pickup_L25:
    ldr r0, =gBallPickupScratch
    ldr r1, [r5, #0x10]
    ldr r0, [r0, #4]
    add r0, r1, r0
    str r0, [r5, #0x10]
    b pickup_L27
pickup_L26:
    ldr r0, =gBallPickupScratch
    ldr r1, [r5, #0x14]
    ldr r0, [r0, #4]
    add r0, r1, r0
    str r0, [r5, #0x14]
pickup_L27:
    mov r0, r4
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEi
    mov r0, r4
    mov r1, #0x12
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r0, r4
    mov r1, #0
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    ldrb r0, [r9, #0x2f]
    cmp r0, #0
    ldreqb r0, [r9, #0x2e]
    cmpeq r0, #0
    beq pickup_L28
    mov r0, r4
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r5, r0
    mov r0, r4
    bl _ZN9CUtilGame16allocShootRecordEv
    mov r1, r0
    mov r0, r5
    mov r2, #0x18
    bl MI_CpuCopy8
pickup_L28:
    ldr r1, [r9, #0x1c]
    ldr r0, =gLogicThink
    ldrsh r1, [r1, #8]
    mov r8, #0
    bl _ZN11CLogicThink14getCommandInfoEi
    ldr r1, [r9, #0x1c]
    mov r5, r0
    cmp r1, #0
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r5]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, r8
    mov r2, r1
    cmp r3, #0
    bne pickup_L29
    ldrb r0, [r5]
    cmp r0, #7
    movne r2, #0
pickup_L29:
    cmp r2, #0
    bne pickup_L30
    ldrb r0, [r5]
    cmp r0, #8
    movne r1, #0
pickup_L30:
    cmp r1, #0
    movne r6, #9
    bne pickup_L31
    ldr r0, [r9, #0x1c]
    ldrb r0, [r0, #0xf]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    movne r6, #6
    bne pickup_L31
    ldr r0, [r9, #0x1c]
    mov r6, #5
    ldrb r0, [r0, #0xf]
    tst r0, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    moveq r6, #4
pickup_L31:
    ldr r0, [r9, #0x1c]
    ldrb r0, [r0, #0x12]
    cmp r0, #0
    subne r8, r0, #1
    ldr r0, [r9, #0x1c]
    ldrsb r0, [r0, #0xc]
    bl _Z7GetUniti
    movs r11, r0
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r8, [sp]
    mov r0, #1
    stmib sp, {r0, r7}
    mov r0, r4
    mov r1, r11
    mov r2, r5
    mov r3, r6
    str r10, [sp, #0xc]
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    mov r1, r0
    ldr r0, [r9, #0x1c]
    bl _ZN11ShootRecord15setShooterPowerEi
    str r10, [sp]
    mov r2, #1
    stmib sp, {r2, r11}
    mov r0, r4
    mov r1, r7
    mov r2, r10
    str r10, [sp, #0xc]
    mov r3, #0x1c
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitiiihS1_i
    mov r1, r0
    ldr r0, [r9, #0x1c]
    bl _ZN11ShootRecord14setKeeperPowerEi
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L32:
    mov r0, r4
    ldr r9, =gLogicThink
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    mov r5, r0
    ldrsb r0, [r5, #0x20]
    bl _Z7GetUniti
    ldrsb r1, [r5, #0x20]
    mov r7, r0
    cmn r1, #1
    beq pickup_L35
    ldrb r0, [r5, #0x29]
    mov r0, r0, lsl #0x1c
    mov r0, r0, lsr #0x1c
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne pickup_L35
    ldrb r0, [r5, #0x29]
    mov r0, r0, lsl #0x1c
    mov r0, r0, lsr #0x1c
    tst r0, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne pickup_L35
    ldrb r0, [r5, #0x29]
    mov r0, r0, lsl #0x1c
    mov r0, r0, lsr #0x1c
    tst r0, #2
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne pickup_L35
    ldrb r0, [r9, #0x887]
    cmp r0, #1
    bne pickup_L33
    ldr r0, [r7, #0x84]
    ldrh r0, [r0, #0x16]
    tst r0, #0x1000
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne pickup_L33
    mov r3, #1
    str r3, [sp]
    str r3, [sp, #4]
    ldrsh r1, [r7, #0x94]
    mov r0, r4
    sub r2, r3, #2
    bl _ZN9CUtilGame25triggerShootChainCutsceneEiiiii
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L33:
    ldrsh r2, [r5, #0x2c]
    ldr r1, [r6, #0x1c]
    ldr r0, [r7, #0x84]
    sub r3, r1, r2, lsl #12
    add r9, r3, r3, lsr #31
    ldr r11, [r0]
    add r1, r1, r9, asr #1
    mov r9, r9, asr #1
    ldrsh r5, [r5, #0x2a]
    ldr r3, [r6, #0x18]
    ldr r0, [r0, #4]
    rsb r2, r9, r2, lsl #12
    stmia sp, {r1, r11}
    sub r9, r3, r5, lsl #12
    add r9, r9, r9, lsr #31
    mov r1, r9, asr #1
    str r0, [sp, #8]
    add r11, sp, #0x1c
    rsb r1, r1, r5, lsl #12
    add r5, sp, #0x18
    str r11, [sp, #0xc]
    ldr r0, =gShootBlockZones
    str r5, [sp, #0x10]
    ldr r0, [r0]
    add r3, r3, r9, asr #1
    bl _Z21NotifyPlayScreenEventi
    ldr r3, [sp, #0x1c]
    ldr r1, [r6]
    ldr r2, [sp, #0x18]
    ldr r0, [r6, #4]
    sub r5, r3, r1
    sub r1, r2, r0
    smull r0, r2, r1, r1
    adds r3, r0, #0x800
    smull r1, r0, r5, r5
    adc r2, r2, r10
    adds r1, r1, #0x800
    mov r3, r3, lsr #0xc
    adc r0, r0, r10
    mov r1, r1, lsr #0xc
    orr r3, r3, r2, lsl #20
    orr r1, r1, r0, lsl #20
    add r0, r1, r3
    bl FX_Sqrt
    ldr r1, [r7, #0x84]
    ldr r2, [r6]
    ldr r5, [r1]
    ldr r3, [r1, #4]
    ldr r1, [r6, #4]
    sub r7, r5, r2
    sub r2, r3, r1
    smull r1, r3, r2, r2
    adds r5, r1, #0x800
    smull r2, r1, r7, r7
    adc r3, r3, r10
    adds r2, r2, #0x800
    mov r7, r5, lsr #0xc
    adc r1, r1, r10
    mov r2, r2, lsr #0xc
    orr r7, r7, r3, lsl #20
    orr r2, r2, r1, lsl #20
    mov r5, r0
    add r0, r2, r7
    bl FX_Sqrt
    cmp r5, #0x19000
    bge pickup_L34
    mov r0, r4
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEi
    mov r0, r4
    mov r1, #0x13
    bl _ZN9CUtilGame17setMatchEventModeEi
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L34:
    cmp r0, #0x19000
    bge pickup_L35
    mov r0, r4
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEi
    mov r0, r4
    mov r1, #0x13
    bl _ZN9CUtilGame17setMatchEventModeEi
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L35:
    add r2, sp, #0x24
    mov r0, r4
    mov r1, r6
    bl _ZN9CUtilGame24findNearestUnitToBallPosEP9BallStatePl
    mov r9, r0
    bl _Z7GetUniti
    movs r7, r0
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r6, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq pickup_L36
    ldr r0, [r6, #0x30]
    cmp r0, #0x1e000
    blt pickup_L37
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L36:
    mov r0, r4
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne pickup_L37
    ldr r0, [r6, #0x30]
    cmp r0, #0x10000
    addge sp, sp, #0x38
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L37:
    ldr r3, [r6, #0x10]
    ldr r2, [r6, #0xc]
    ldmia r6, {r5, r11}
    mvn r1, #0x80000000
    mov r0, r7
    str r2, [sp, #0x28]
    str r3, [sp, #0x2c]
    str r5, [sp, #0x30]
    str r11, [sp, #0x34]
    str r1, [sp, #0x20]
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r1, r9, lsl #0x10
    mov r1, r1, asr #0x10
    str r1, [sp]
    stmib sp, {r0, r10}
    mov r11, #1
    add r1, sp, #0x20
    str r1, [sp, #0xc]
    mov r0, r4
    mov r3, r11
    ldmia r6, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    mov r5, r0
    ldrb r0, [r6, #0x5c]
    ldr r6, =gBall
    cmp r0, #0
    moveq r11, r10
    cmp r11, #0
    mov r10, #0
    bne pickup_L38
    ldr r0, [r6, #0x38]
    cmp r0, #0x5000
    ble pickup_L39
    cmp r5, #0
    ldrnesh r0, [r5, #0x94]
    ldrne r1, [r6, #0x4c]
    cmpne r1, r0
    ldrne r0, [sp, #0x20]
    cmpne r0, #0x10000
    bge pickup_L39
    add r1, sp, #0x28
    mov r0, r4
    mov r2, r7
    mov r3, r10
    bl _ZN9CUtilGame18doesSegmentHitUnitEPK12FieldSegmentP4Uniti
    cmp r0, #0
    beq pickup_L39
    add r3, sp, #0x14
    mov r0, r4
    mov r1, r7
    mov r2, r5
    bl _ZN9CUtilGame17onLooseBallCaughtEP4Unit
    mov r8, r0
    cmp r8, #0xa
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0x14]
    sub r0, r10, #1
    cmp r1, r0
    movne r9, r1
    b pickup_L39
pickup_L38:
    ldrb r0, [r6, #0x5b]
    tst r0, #1
    movne r0, #1
    moveq r0, r10
    cmp r0, #0
    bne pickup_L39
    ldr r1, [r6, #0x4c]
    mov r0, r9
    bl _Z10IsSameTeamii
    cmp r0, #0
    beq pickup_L39
    ldrb r0, [r6, #0x5a]
    cmp r0, #0
    bne pickup_L39
    cmp r5, #0
    ldrnesh r9, [r5, #0x94]
    mvneq r9, #0
pickup_L39:
    cmp r8, #9
    ldr r6, =gLogicThink
    ldr r5, =gBall
    bne pickup_L41
    mov r0, r9
    bl _Z7GetUniti
    mov r1, r0
    ldr r2, [sp, #0x24]
    mov r0, r4
    bl _ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState
    ldrb r1, [r6, #0x883]
    mov r8, r0
    cmp r1, #0
    beq pickup_L40
    cmp r8, #2
    moveq r8, #0
pickup_L40:
    cmp r8, #0xb
    bne pickup_L41
    mov r0, r4
    mov r1, #0x11
    bl _ZN9CUtilGame17setMatchPlayStateEi
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L41:
    mov r0, r9
    bl _Z7GetUniti
    movs r7, r0
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r4
    mov r1, r8
    bl _ZN9CUtilGame20shouldPlayTrapMotionEi
    cmp r0, #0
    beq pickup_L43
    mov r0, r7
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x1d
    beq pickup_L42
    mov r0, r7
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x20
    ldrne r0, [r7, #0x84]
    ldrne r0, [r0]
    strne r0, [r5]
pickup_L42:
    ldr r0, [r7, #0x84]
    ldr r0, [r0, #4]
    str r0, [r5, #4]
pickup_L43:
    mov r0, r7
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq pickup_L44
    mov r0, r4
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    bne pickup_L44
    cmp r8, #2
    cmpne r8, #4
    cmpne r8, #5
    moveq r8, #0
pickup_L44:
    cmp r8, #9
    cmpne r8, #5
    beq pickup_L45
    mov r0, r4
    bl _ZN9CUtilGame17resetMatchRecordsEv
    mov r0, r4
    mov r1, #0
    bl _ZN9CUtilGame20getCurrentReplayBallEi
    ldrb r1, [r0, #0x25]
    cmp r1, #0x13
    cmpne r1, #0x16
    moveq r1, #4
    streqb r1, [r0, #0x25]
pickup_L45:
    cmp r8, #0xb
    addls pc, pc, r8, lsl #2
    b pickup_L58
pickup_L46:
    b pickup_L51
    b pickup_L47
    b pickup_L48
    b pickup_L49
    b pickup_L52
    b pickup_L53
    b pickup_L54
    b pickup_L55
    b pickup_L56
    b pickup_L58
    b pickup_L58
    b pickup_L57
pickup_L47:
    mov r0, r4
    mov r1, r7
    bl _ZN9CUtilGame19onShootChainTriggerEP4Unit
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L48:
    mov r0, r4
    mov r1, r7
    bl _ZN9CUtilGame19setupShootRecordNowEP4UnitS1_P11ShootRecord
    b pickup_L59
pickup_L49:
    mov r0, r4
    mov r1, r7
    mov r2, #0x14
pickup_L50:
    bl _ZN9CUtilGame15onBallTrapLooseEP4Uniti
    b pickup_L59
pickup_L51:
    mov r0, r4
    mov r1, r9
    bl _ZN9CUtilGame17onFielderTrapBallEP4Unit
    b pickup_L59
pickup_L52:
    mov r0, r4
    mov r1, r7
    bl _ZN9CUtilGame16onBallOutOfBoundsEv
    b pickup_L59
pickup_L53:
    mov r0, r4
    mov r1, r7
    mov r2, #0
    b pickup_L50
pickup_L54:
    mov r0, r4
    mov r1, r7
    mov r2, #0xf
    b pickup_L50
pickup_L55:
    mov r0, r4
    mov r1, r7
    bl _ZN9CUtilGame17onKeeperCatchBallEP4Unit
    b pickup_L59
pickup_L56:
    mov r0, r4
    mov r1, r7
    bl _ZN9CUtilGame18onPassInterceptedEP4Unit
    b pickup_L59
pickup_L57:
    mov r0, r4
    mov r1, #0x11
    bl _ZN9CUtilGame17setMatchPlayStateEi
    b pickup_L59
pickup_L58:
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
pickup_L59:
    cmp r8, #5
    cmpne r8, #0xb
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r4
    mov r1, #1
    bl _ZN9CUtilGame21clearAntiShootDisplayEi
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
