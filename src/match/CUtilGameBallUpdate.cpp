// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame22evaluateBallTrapResultEP4Uniti(void);
void _ZN9CUtilGame20shouldPlayTrapMotionEi(void);
void _Z16AngleToDirectiont(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN9CUtilGame17onBallTrapSuccessEP4Unit(void);
void _ZN9CUtilGame15onBallTrapLooseEP4Uniti(void);
void _ZN9CUtilGame22isEncountCheckDisabledEv(void);
void _Z7GetUniti(void);
void _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _Z14GetUnitTeamIdxi(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN4Unit13isStatusFlag2Ev(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN4Unit6canActEv(void);
void _ZN9CUtilGame18calcExactCoordDistEllll(void);
void _ZN9CUtilGame27getActiveEncountDefenderIdxEv(void);
void _ZN9CUtilGame18startEncountBattleEii(void);
void _ZN12CBallPhysics13getStepLengthEv(void);
void _fflt(void);
void _fdiv(void);
void _fgr(void);
void _fmul(void);
void _fadd(void);
void _fsub(void);
void _ffix(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii(void);
void _ZN9BallState14setShootFlag04Ei(void);
void _ZN9CUtilGame17setBallBounceFlagEi(void);
}
#endif

#ifdef NONMATCHING
void CUtilGame::onUnitReceiveBall(Unit *unit)
{
    if (isEventPlaying()) {
        return;
    }
    int trapResult = 9;
    if (unit == NULL || gBall.flightHeight >= FX32_CONST(16.0)) {
        return;
    }
    if (trapResult == 9) {
        trapResult = evaluateBallTrapResult(unit, 0);
        if (gLogicThink.logicStateMidA[1] != 0 && trapResult == 2) {
            trapResult = 0;
        }
    }
    if (shouldPlayTrapMotion(trapResult)) {
        u16 angle = FX_Atan2Idx(gBall.prevPos.y - gBall.pos.y, gBall.prevPos.x - gBall.pos.x);
        unit->fieldPresence->angle = angle;
        u8 dir = AngleToDirection(angle);
        g3DFieldSprite->setUnitMotion(unit, 8, dir, false);
        gBall.pos.x = unit->fieldPresence->pos.x;
        gBall.pos.y = unit->fieldPresence->pos.y;
        gBall.pos.z = 0;
        gBall.flightHeight = 0;
    }
    if (trapResult == 0) {
        onBallTrapSuccess(unit);
    } else if (trapResult == 5) {
        onBallTrapLoose(unit, 0);
    }
}
#else
asm void CUtilGame::onUnitReceiveBall(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #4
    mov r7, r0
    mov r6, r1
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, pc}
    cmp r6, #0
    ldrne r0, =gBall
    movne r5, #9
    ldrne r0, [r0, #0x30]
    cmpne r0, #0x10000
    addge sp, sp, #4
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, pc}
    cmp r5, #9
    bne check_motion
    mov r4, #0
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN9CUtilGame22evaluateBallTrapResultEP4Uniti
    ldr r1, =gLogicThink
    mov r5, r0
    ldrb r0, [r1, #0x883]
    cmp r0, #0
    beq check_motion
    cmp r5, #2
    moveq r5, r4
check_motion:
    mov r0, r7
    mov r1, r5
    bl _ZN9CUtilGame20shouldPlayTrapMotionEi
    cmp r0, #0
    beq check_result
    ldr r8, =gBall
    ldr r3, [r8, #0x10]
    ldr r0, [r8, #4]
    ldr r2, [r8, #0xc]
    ldr r1, [r8]
    sub r0, r3, r0
    sub r1, r2, r1
    bl FX_Atan2Idx
    ldr r1, [r6, #0x84]
    strh r0, [r1, #0x18]
    bl _Z16AngleToDirectiont
    mov r4, #0
    ldr r1, =g3DFieldSprite
    str r4, [sp]
    mov r3, r0
    ldr r0, [r1]
    mov r1, r6
    mov r2, #8
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    ldr r1, [r6, #0x84]
    ldr r0, [r1]
    str r0, [r8]
    ldr r0, [r1, #4]
    stmib r8, {r0, r4}
    str r4, [r8, #0x30]
check_result:
    cmp r5, #0
    beq do_success
    cmp r5, #5
    beq do_loose
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
do_success:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame17onBallTrapSuccessEP4Unit
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
do_loose:
    mov r0, r7
    mov r1, r6
    mov r2, #0
    bl _ZN9CUtilGame15onBallTrapLooseEP4Uniti
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::checkEncountTrigger(void)
{
    if (isEncountCheckDisabled()) {
        return;
    }
    int bestUnitIdx = -1;
    fx32 bestDist = FX32_CONST(500.0);
    if (isUnitExemptFromEncount(GetUnit(gBall.ownerUnitIdx))) {
        return;
    }
    if (pkStateResetFlag != 0 && getBallZoneIdx() != 0) {
        return;
    }
    int oppTeam = GetOpponentTeamIdxByIdx(GetUnitTeamIdx(gBall.ownerUnitIdx));
    for (int i = 10; i >= 0; i--) {
        Unit *unit = getThinkTeamUnit(oppTeam, i);
        if (unit == NULL || !unit->isStatusFlag2() || !unit->isOnField() || !unit->canAct()) {
            continue;
        }
        fx32 dx = unit->fieldPresence->pos.x - gBall.pos.x;
        if (dx < 0) {
            dx = -dx;
        }
        fx32 dy = unit->fieldPresence->pos.y - gBall.pos.y;
        if (dy < 0) {
            dy = -dy;
        }
        if (dx > bestDist || dy > bestDist) {
            continue;
        }
        fx32 dist = calcExactCoordDist(gBall.pos.x, gBall.pos.y, unit->fieldPresence->pos.x, unit->fieldPresence->pos.y);
        if (bestDist > dist) {
            bestUnitIdx = unit->companionIdx;
            bestDist = dist;
        }
    }
    if (bestUnitIdx < 0 || bestDist > FX32_CONST(14.0)) {
        return;
    }
    if (getActiveEncountDefenderIdx() >= 0) {
        bestUnitIdx = getActiveEncountDefenderIdx();
    }
    startEncountBattle(gBall.ownerUnitIdx, bestUnitIdx);
}
#else
asm void CUtilGame::checkEncountTrigger(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #4
    mov r9, r0
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    addne sp, sp, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r0, =gBall
    mvn r4, #0
    ldr r0, [r0, #0x48]
    mov r5, #0x1f4000
    bl _Z7GetUniti
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    addne sp, sp, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    ldrb r0, [r9, #0x328]
    cmp r0, #0
    beq scan_opp
    mov r0, r9
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    addne sp, sp, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
scan_opp:
    ldr r10, =gBall
    ldr r0, [r10, #0x48]
    bl _Z14GetUnitTeamIdxi
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r7, r0
    mov r8, #0xa
    b opp_cond
opp_body:
    mov r0, r9
    mov r1, r7
    mov r2, r8
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r6, r0
    beq opp_next
    bl _ZN4Unit13isStatusFlag2Ev
    cmp r0, #0
    beq opp_next
    mov r0, r6
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq opp_next
    mov r0, r6
    bl _ZN4Unit6canActEv
    cmp r0, #0
    beq opp_next
    ldr r1, [r6, #0x84]
    ldr r0, [r10]
    ldr r1, [r1]
    subs r2, r1, r0
    ldr r1, [r6, #0x84]
    ldr r0, [r10, #4]
    ldr r1, [r1, #4]
    rsbmi r2, r2, #0
    subs r0, r1, r0
    rsbmi r0, r0, #0
    cmp r2, r5
    cmple r0, r5
    bgt opp_next
    ldr r2, [r6, #0x84]
    mov r0, r9
    ldr r1, [r2, #4]
    ldr r3, [r2]
    str r1, [sp]
    ldmia r10, {r1, r2}
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    cmp r5, r0
    ldrgtsh r4, [r6, #0x94]
    movgt r5, r0
opp_next:
    sub r8, r8, #1
opp_cond:
    cmp r8, #0
    bge opp_body
    cmp r4, #0
    addlt sp, sp, #4
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r5, #0xe000
    addgt sp, sp, #4
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r9
    bl _ZN9CUtilGame27getActiveEncountDefenderIdxEv
    cmp r0, #0
    blt do_start
    mov r0, r9
    bl _ZN9CUtilGame27getActiveEncountDefenderIdxEv
    mov r4, r0
do_start:
    ldr r1, =gBall
    mov r0, r9
    ldr r1, [r1, #0x48]
    mov r2, r4
    bl _ZN9CUtilGame18startEncountBattleEii
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

void CUtilGame::resetBallPhysicsState(BallState *ball)
{
    ballPhysics->resetState(ball);
}

#ifdef NONMATCHING
void CUtilGame::calcBallNextStepPos(BallState *ball, fx32 *outX, fx32 *outY)
{
    fx32 stepLen = ballPhysics->getStepLength();
    *outX = FX32_CONST(FX_FX32_TO_F32(FX_CosIdx(ball->moveAngle)));
    *outY = FX32_CONST(FX_FX32_TO_F32(FX_SinIdx(ball->moveAngle)));
    *outX = ball->pos.x + FX_Mul(stepLen, *outX);
    *outY = ball->pos.y + FX_Mul(stepLen, *outY);
}
#else
asm void CUtilGame::calcBallNextStepPos(BallState *ball, fx32 *outX, fx32 *outY)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    ldr r0, [r0, #0x194]
    mov r7, r1
    mov r6, r2
    mov r5, r3
    bl _ZN12CBallPhysics13getStepLengthEv
    ldrh r2, [r7, #0x52]
    mov r4, r0
    ldr r1, =FX_SinCosTable_
    mov r0, r2, asr #4
    mov r0, r0, lsl #1
    add r0, r0, #1
    mov r0, r0, lsl #1
    ldrsh r9, [r1, r0]
    mov r0, r9
    bl _fflt
    ldr r8, =0x45800000
    mov r1, r8
    bl _fdiv
    mov r1, #0
    bl _fgr
    mov r0, r9
    bls cos_le
    bl _fflt
    mov r1, r8
    bl _fdiv
    mov r1, r0
    mov r0, r8
    bl _fmul
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b cos_fix
cos_le:
    bl _fflt
    mov r1, r8
    bl _fdiv
    mov r1, r0
    mov r0, r8
    bl _fmul
    mov r1, #0x3f000000
    bl _fsub
cos_fix:
    bl _ffix
    ldrh r2, [r7, #0x52]
    str r0, [r6]
    ldr r1, =FX_SinCosTable_
    mov r0, r2, asr #4
    mov r0, r0, lsl #2
    ldrsh r9, [r1, r0]
    mov r0, r9
    bl _fflt
    ldr r8, =0x45800000
    mov r1, r8
    bl _fdiv
    mov r1, #0
    bl _fgr
    mov r0, r9
    bls sin_le
    bl _fflt
    mov r1, r8
    bl _fdiv
    mov r1, r0
    mov r0, r8
    bl _fmul
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b sin_fix
sin_le:
    bl _fflt
    mov r1, r8
    bl _fdiv
    mov r1, r0
    mov r0, r8
    bl _fmul
    mov r1, #0x3f000000
    bl _fsub
sin_fix:
    bl _ffix
    str r0, [r5]
    ldr r0, [r6]
    ldr r2, [r7]
    smull r1, r0, r4, r0
    adds r1, r1, #0x800
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r0, r2, r1
    str r0, [r6]
    ldr r0, [r5]
    ldr r2, [r7, #4]
    smull r1, r0, r4, r0
    adds r1, r1, #0x800
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r0, r2, r1
    str r0, [r5]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::stepBallFlightPhysics(BallState *ball)
{
    ballPhysics->stepFlight(ball);
    if (ball->isShootFlag40()) {
        ball->moveAngle = (u16)(ball->moveAngle + ball->spinTimer);
    }
}
#else
asm void CUtilGame::stepBallFlightPhysics(BallState *ball)
{
    stmfd sp!, {r4, lr}
    ldr r0, [r0, #0x194]
    mov r4, r1
    ldr r12, [r0]
    ldr r12, [r12, #0x1c]
    blx r12
    ldrb r0, [r4, #0x5f]
    tst r0, #0x40
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    ldrneh r1, [r4, #0x52]
    ldrnesh r0, [r4, #0x54]
    addne r0, r1, r0
    strneh r0, [r4, #0x52]
    ldmfd sp!, {r4, pc}
}
#endif

void CUtilGame::syncBallRenderPos(BallState *ball)
{
    ballPhysics->syncRenderPos(ball);
}

void CUtilGame::updateBallPhysicsFrame(BallState *ball, fx32 arg2, fx32 arg3, u8 arg4, u8 arg5)
{
    BOOL wasStopped = ball->isStopped() ? TRUE : FALSE;
    ballPhysics->updateFrame(ball, arg2, arg3, isMatchStoppedOrEvent(), arg4 != 0);
    if (arg5 == 0 && !wasStopped && ball->isStopped()) {
        onBallStopped();
    }
}

BOOL CUtilGame::checkBallPhysicsBound(BallState *ball, fx32 arg2, fx32 arg3, void *arg4)
{
    return ballPhysics->checkBound(ball, arg2, arg3, arg4);
}

#ifdef NONMATCHING
void CUtilGame::handleBallWallCollision(BallState *ball, fx32 *ioX, fx32 *ioY, int arg4, u8 arg5, u8 arg6)
{
    fx32 x = *ioX;
    fx32 y = *ioY;
    u8 groundFlag = ball->groundFlag;
    u16 bounceAngle;
    u8 flags = (u8)((arg5 != 0 || (pkStateResetFlag & 2) != 0) ? 1 : 0);
    int hitFlags = ballPhysics->checkWallCollision(ball, &x, &y, &bounceAngle, arg4, flags);
    if (hitFlags == 0) {
        return;
    }
    ball->pos.x = x;
    ball->pos.y = y;
    if (getBallZoneIdx() == 0) {
        ShootRecord *rec = gUtilGame->getCurrentShootRecord();
        Unit *shooter = GetUnit(rec->shooterIdx);
        Unit *keeper = GetUnit(rec->keeperIdx);
        if (rec != NULL && shooter != NULL && keeper != NULL && ball->isInFlight()) {
            if (shooter->getTeamIdx() != keeper->getTeamIdx()) {
                shootMissSubState = 3;
                shootMissReason = 7;
            }
        }
        ball->inFlight = 0;
        groundFlag = 2;
    }
    if (hitFlags & 1) {
        launchBall(ball, NULL, FX_Mul(ball->vel.y, FX32_CONST(0.8)), bounceAngle, 0x38E, groundFlag, 0, arg6 != 0, 4);
    }
    if (hitFlags & 2) {
        ball->setShootFlag04(TRUE);
        ball->flightHeight = -FX32_ONE;
    }
    *ioX = x;
    *ioY = y;
    setBallBounceFlag(1);
}
#else
asm void CUtilGame::handleBallWallCollision(BallState *ball, fx32 *ioX, fx32 *ioY, int arg4, u8 arg5, u8 arg6)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    mov r11, r2
    ldr r2, [r11]
    mov r8, r3
    str r2, [sp, #0x20]
    ldr r2, [r8]
    mov r10, r0
    str r2, [sp, #0x1c]
    ldrb r0, [r10, #0x328]
    mov r9, r1
    ldrb r4, [r9, #0x58]
    tst r0, #2
    movne r1, #1
    ldrb r0, [sp, #0x4c]
    moveq r1, #0
    add r3, sp, #0x1c
    orrs r0, r0, r1
    movne r2, #1
    add r1, sp, #0x18
    str r1, [sp]
    ldr r0, [sp, #0x48]
    moveq r2, #0
    str r0, [sp, #4]
    and r0, r2, #0xff
    str r0, [sp, #8]
    ldr r0, [r10, #0x194]
    add r2, sp, #0x20
    ldr r5, [r0]
    mov r1, r9
    ldr r5, [r5, #0xc]
    blx r5
    movs r5, r0
    addeq sp, sp, #0x24
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0x20]
    mov r0, r10
    str r1, [r9]
    ldr r1, [sp, #0x1c]
    str r1, [r9, #4]
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    bne check_hit1
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r4, r0
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    mov r6, r0
    ldrsb r0, [r4, #0xd]
    bl _Z7GetUniti
    cmp r4, #0
    mov r7, r0
    cmpne r6, #0
    cmpne r7, #0
    beq clear_flight
    ldrb r0, [r9, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq clear_flight
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    mov r4, r0
    mov r0, r7
    bl _ZN4Unit10getTeamIdxEv
    cmp r4, r0
    movne r1, #3
    movne r0, #7
    strne r1, [r10, #0x1c0]
    strne r0, [r10, #0x1bc]
clear_flight:
    mov r0, #0
    strb r0, [r9, #0x5c]
    mov r4, #2
check_hit1:
    tst r5, #1
    beq check_hit2
    ldrb r0, [sp, #0x50]
    ldrh r1, [sp, #0x18]
    mov r3, #1
    cmp r0, #0
    str r1, [sp]
    ldr r0, =0x0000038e
    mov r2, #0
    stmib sp, {r0, r4}
    moveq r3, #0
    str r2, [sp, #0xc]
    str r3, [sp, #0x10]
    mov r0, #4
    str r0, [sp, #0x14]
    ldr r3, [r9, #0x38]
    ldr r1, =0x00000ccd
    mov r0, r2
    umull r6, r4, r3, r1
    mla r4, r3, r0, r4
    mov r0, r3, asr #0x1f
    mla r4, r0, r1, r4
    adds r3, r6, #0x800
    mov r0, r2
    adc r4, r4, r0
    mov r3, r3, lsr #0xc
    mov r0, r10
    mov r1, r9
    orr r3, r3, r4, lsl #20
    bl _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii
check_hit2:
    tst r5, #2
    beq wall_done
    mov r0, r9
    mov r1, #1
    bl _ZN9BallState14setShootFlag04Ei
    mov r0, #0x1000
    rsb r0, r0, #0
    str r0, [r9, #0x30]
wall_done:
    ldr r1, [sp, #0x20]
    mov r0, r10
    str r1, [r11]
    ldr r2, [sp, #0x1c]
    mov r1, #1
    str r2, [r8]
    bl _ZN9CUtilGame17setBallBounceFlagEi
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::handleBallPostCollision(BallState *ball, fx32 *ioX, fx32 *ioY, u8 skipCheck)
{
    fx32 x = *ioX;
    fx32 y = *ioY;
    u8 groundFlag = ball->groundFlag;
    u16 bounceAngle;
    if (skipCheck != 0 || (pkStateResetFlag & 2) != 0) {
        setBallBounceFlag(1);
        return;
    }
    if (!ballPhysics->checkPostCollision(ball, &x, &y, &bounceAngle)) {
        return;
    }
    ball->pos.x = x;
    ball->pos.y = y;
    if (getBallZoneIdx() == 0) {
        if (getBallZoneIdx() == 0) {
            ShootRecord *rec = gUtilGame->getCurrentShootRecord();
            Unit *shooter = GetUnit(rec->shooterIdx);
            Unit *keeper = GetUnit(rec->keeperIdx);
            if (rec != NULL && shooter != NULL && keeper != NULL && ball->isInFlight()) {
                if (shooter->getTeamIdx() != keeper->getTeamIdx()) {
                    shootMissSubState = 3;
                    shootMissReason = 7;
                }
            }
        }
        ball->inFlight = 0;
        groundFlag = 2;
    }
    launchBall(ball, NULL, FX_Mul(ball->vel.y, FX32_CONST(0.8)), bounceAngle, 0x38E, groundFlag, 0, 0, 2);
    *ioX = x;
    *ioY = y;
    setBallBounceFlag(1);
}
#else
asm void CUtilGame::handleBallPostCollision(BallState *ball, fx32 *ioX, fx32 *ioY, u8 skipCheck)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    mov r8, r2
    ldr r2, [r8]
    mov r7, r3
    str r2, [sp, #0x20]
    ldr r2, [r7]
    mov r10, r0
    str r2, [sp, #0x1c]
    ldrb r0, [r10, #0x328]
    mov r9, r1
    ldrb r4, [r9, #0x58]
    tst r0, #2
    movne r1, #1
    ldrb r0, [sp, #0x48]
    moveq r1, #0
    orrs r0, r0, r1
    movne r0, #1
    moveq r0, #0
    tst r0, #0xff
    beq do_post_check
    mov r0, r10
    mov r1, #1
    bl _ZN9CUtilGame17setBallBounceFlagEi
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
do_post_check:
    add r0, sp, #0x18
    str r0, [sp]
    ldr r0, [r10, #0x194]
    add r2, sp, #0x20
    ldr r5, [r0]
    add r3, sp, #0x1c
    ldr r5, [r5, #8]
    mov r1, r9
    blx r5
    cmp r0, #0
    addeq sp, sp, #0x24
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0x20]
    mov r0, r10
    str r1, [r9]
    ldr r1, [sp, #0x1c]
    mov r11, #0
    str r1, [r9, #4]
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    bne post_launch
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    bne post_clear_flight
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r4, r0
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    mov r5, r0
    ldrsb r0, [r4, #0xd]
    bl _Z7GetUniti
    cmp r4, #0
    mov r6, r0
    cmpne r5, #0
    cmpne r6, #0
    beq post_clear_flight
    ldrb r0, [r9, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, r11
    cmp r0, #0
    beq post_clear_flight
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    mov r4, r0
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    cmp r4, r0
    movne r1, #3
    movne r0, #7
    strne r1, [r10, #0x1c0]
    strne r0, [r10, #0x1bc]
post_clear_flight:
    strb r11, [r9, #0x5c]
    mov r4, #2
post_launch:
    ldrh r1, [sp, #0x18]
    ldr r0, =0x0000038e
    mov r2, #0
    str r1, [sp]
    stmib sp, {r0, r4}
    str r2, [sp, #0xc]
    str r2, [sp, #0x10]
    mov r0, #2
    str r0, [sp, #0x14]
    ldr r1, [r9, #0x38]
    ldr r0, =0x00000ccd
    umull r4, r3, r1, r0
    mla r3, r1, r11, r3
    mov r1, r1, asr #0x1f
    mla r3, r1, r0, r3
    adds r5, r4, #0x800
    adc r4, r3, r11
    mov r3, r5, lsr #0xc
    mov r0, r10
    mov r1, r9
    orr r3, r3, r4, lsl #20
    bl _ZN9CUtilGame10launchBallEP9BallStateP4Unitlttiiii
    ldr r1, [sp, #0x20]
    mov r0, r10
    str r1, [r8]
    ldr r2, [sp, #0x1c]
    mov r1, #1
    str r2, [r7]
    bl _ZN9CUtilGame17setBallBounceFlagEi
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::handleBallGoalLineBounce(BallState *ball, fx32 *ioX, fx32 *ioY, int sideIdx)
{
    fx32 x = *ioX;
    fx32 y = *ioY;
    fx32 oldY = ball->pos.y;
    ball->pos.x = x;
    ball->pos.y = y;
    Unit *owner;
    u16 curAngle = ball->moveAngle;
    u8 groundFlag = ball->groundFlag;
    owner = GetUnit(ball->ownerUnitIdx);
    fx32 goalY = getGoalLineY(sideIdx, 0);
    u16 bounceAngle;
    if (sideIdx == 1) {
        if (y > oldY) {
            return;
        }
        fx32 diff = goalY - y;
        if (diff < 0) {
            diff = -diff;
        }
        y = goalY + diff;
        if (y <= goalY) {
            y = goalY + 1;
        }
        bounceAngle = ReflectAngleHorizontal(curAngle, 0);
        if (!IsAngleWithinRange(0x4000, bounceAngle, 0x4000)) {
            bounceAngle = 0x4000;
        }
    } else {
        if (y < oldY) {
            return;
        }
        fx32 diff = y - goalY;
        if (diff < 0) {
            diff = -diff;
        }
        y = goalY - diff;
        if (y >= goalY) {
            y = goalY - 1;
        }
        bounceAngle = ReflectAngleHorizontal(curAngle, 0);
        if (!IsAngleWithinRange(0xC000, bounceAngle, 0x4000)) {
            bounceAngle = 0xC000;
        }
    }
    if (isBallBounceableGround(groundFlag)) {
        if (getBallZoneIdx() == 0) {
            ShootRecord *rec = gUtilGame->getCurrentShootRecord();
            Unit *shooter = GetUnit(rec->shooterIdx);
            Unit *keeper = GetUnit(rec->keeperIdx);
            if (rec != NULL && shooter != NULL && keeper != NULL && ball->isInFlight()) {
                if (shooter->getTeamIdx() != keeper->getTeamIdx()) {
                    shootMissSubState = 3;
                    shootMissReason = 7;
                }
            }
        }
        ball->inFlight = 0;
        groundFlag = 2;
    }
    if (owner != NULL) {
        groundFlag = 9;
        stunUnitOnPitch(owner);
    }
    ball->pos.x = x;
    ball->pos.y = y;
    launchBall(ball, NULL, FX_Mul(ball->vel.y, FX32_CONST(0.8)), bounceAngle, 0x38E, groundFlag, 0, 0, 4);
    *ioX = x;
    *ioY = y;
    setBallBounceFlag(1);
}
