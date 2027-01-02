// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _Z18IsPosInFieldBoundsll(void);
void _ZN9CUtilGame16getFieldAreaRectEi(void);
void _Z7GetUniti(void);
void _ZN4Unit13isStatusFlag2Ev(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN4Unit14isActionLockedEv(void);
void _ZN11CLogicThink12isMiniBattleEv(void);
void _ZN9CUtilGame23isPosInPlayableBallAreaEPK9FieldRectP8FieldPos(void);
void _ZN9CUtilGame25isBallGroundTypeCatchableEh(void);
void _ZN9CUtilGame16hasBallTargetPosEP9BallState(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9BallState14setBallStoppedEi(void);
void _ZN9BallState13setBallLockedEi(void);
void _ZN9CUtilGame20isUnitMovingToTargetEP4Unit(void);
void _Z20NotifyMatchBallEventi(void);
void _fflt(void);
void _fadd(void);
void _fsub(void);
void _ffix(void);
void _Z16DirectionToAngleh(void);
void _Z18IsPointInFieldRectPK9FieldRectll(void);
void _Z14IsPosInGoalNetlll(void);
void _ZN9CUtilGame17syncBallRenderPosEP9BallState(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
}
#endif

fx32 CUtilGame::getUnitPassRange(Unit *unit)
{
    if (unit->isAwaySide() && !isEliteOpponent(unit->getTeamIdx())) {
        return getAwayPassRange();
    }
    return getHomePassRange();
}

fx32 CUtilGame::getHomePassRange(void)
{
    u16 range = gFieldEnvData.passRange;
    if (range == 0) {
        return FX32_CONST(192.0);
    }
    return FX32_CONST(range);
}

fx32 CUtilGame::getAwayPassRange(void)
{
    return FX_Mul(getHomePassRange(), FX32_CONST(0.8));
}

BOOL CUtilGame::isPosInPlayableBallArea(const FieldRect *rect, FieldPos *pos)
{
    if (FieldRectContains(rect, pos)) {
        return TRUE;
    }
    if (isPosInPenaltyArea(0, pos) && isTeamKeeperEnabled(0)) {
        const fx32 *goal = GetTeamGoalBounds(0);
        if (pos->x >= goal[0] && pos->x <= goal[2]) {
            return TRUE;
        }
    } else if (isPosInPenaltyArea(1, pos) && isTeamKeeperEnabled(1)) {
        const fx32 *goal = GetTeamGoalBounds(1);
        if (pos->x >= goal[0] && pos->x <= goal[2]) {
            return TRUE;
        }
    }
    return FALSE;
}

BOOL CUtilGame::hasBallTargetPos(BallState *ball)
{
    if (ball->ownerUnitIdx < 0 && ball->noArcFlag == 0 && !IsFieldPosInvalid(&ball->targetX)) {
        return TRUE;
    }
    return FALSE;
}

int CUtilGame::findNearestUnitToBall(void)
{
    fx32 maxDist = FX32_CONST(500.0);
    return findNearestUnitToBallPos(&gBall, &maxDist);
}

#ifdef NONMATCHING
int CUtilGame::findNearestUnitToBallPos(BallState *ball, fx32 *ioBestDist)
{
    if (ball == NULL || ioBestDist == NULL || thinkManager == NULL) {
        return -1;
    }
    int bestUnitIdx = -1;
    BOOL isSpecialKick = ((ball->shootFlag & 2) != 0) || ((ball->shootFlag & 4) != 0);
    fx32 ballX = ball->pos.x;
    fx32 ballY = ball->pos.y;
    int cooldownFrames = ballTouchCooldown * 10;

    if (getBallZoneIdx() != 5 && !IsPosInFieldBounds(ballX, ballY)) {
        return -1;
    }

    const FieldRect *areaRect;
    if (gLogicThink.pkResetPendingFlag != 0 || getBallZoneIdx() != 0) {
        areaRect = getFieldAreaRect(6);
    } else {
        areaRect = getFieldAreaRect(5);
    }

    fx32 bestDist = *ioBestDist;
    for (int i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit == NULL || !unit->isStatusFlag2() || !unit->isOnField() || unit->isActionLocked()) {
            continue;
        }
        if (!gLogicThink.isMiniBattle() && !isPosInPlayableBallArea(areaRect, (FieldPos *)&unit->fieldPresence->pos)) {
            continue;
        }
        if (ball->lastOwnerUnitIdx == i) {
            BOOL canRecatch = ((ball->stateFlags & 1) != 0) || isBallGroundTypeCatchable(ball->groundFlag);
            if ((!canRecatch || (hasBallTargetPos(ball) && (ball->shootFlag & 1) != 0)) && !isSpecialKick) {
                if (ball->kickElapsedFrames < cooldownFrames) {
                    continue;
                }
            }
        }
        fx32 dx = unit->fieldPresence->pos.x - ballX;
        if (dx < 0) {
            dx = -dx;
        }
        fx32 dy = unit->fieldPresence->pos.y - ballY;
        if (dy < 0) {
            dy = -dy;
        }
        if (dx > bestDist || dy > bestDist) {
            continue;
        }
        fx32 dist = calcApproxDist(dx, dy);
        if (bestDist > dist) {
            bestDist = dist;
            bestUnitIdx = unit->companionIdx;
        }
    }

    if (ioBestDist != NULL) {
        *ioBestDist = bestDist;
    }
    return bestUnitIdx;
}
#else
asm int CUtilGame::findNearestUnitToBallPos(BallState *ball, fx32 *ioBestDist)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    movs r9, r1
    mov r10, r0
    str r2, [sp]
    beq ret_invalid
    movs r0, r2
    ldrne r0, [r10, #0x198]
    cmpne r0, #0
    bne start_scan
ret_invalid:
    add sp, sp, #0x10
    mvn r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
start_scan:
    ldrb r1, [r9, #0x5f]
    mvn r0, #0
    mov r8, #1
    tst r1, #2
    str r0, [sp, #8]
    movne r0, r8
    moveq r0, #0
    ldr r11, [r9]
    ldr r7, [r9, #4]
    cmp r0, #0
    bne calc_cooldown
    tst r1, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    moveq r8, #0
calc_cooldown:
    ldr r1, [r10, #0x5b8]
    mov r4, #0xa
    mul r0, r1, r4
    str r0, [sp, #4]
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #5
    beq get_area
    mov r0, r11
    mov r1, r7
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    addeq sp, sp, #0x10
    subeq r0, r4, #0xb
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
get_area:
    ldr r0, =gLogicThink
    ldrb r0, [r0, #0x87f]
    cmp r0, #0
    bne area_6
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    beq area_5
area_6:
    mov r0, r10
    mov r1, #6
    b call_area
area_5:
    mov r0, r10
    mov r1, #5
call_area:
    bl _ZN9CUtilGame16getFieldAreaRectEi
    str r0, [sp, #0xc]
    ldr r0, [sp]
    mov r5, #0
    ldr r6, [r0]
unit_loop:
    mov r0, r5
    bl _Z7GetUniti
    movs r4, r0
    beq next_unit
    bl _ZN4Unit13isStatusFlag2Ev
    cmp r0, #0
    beq next_unit
    mov r0, r4
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq next_unit
    mov r0, r4
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne next_unit
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne check_last_owner
    ldr r1, [sp, #0xc]
    ldr r2, [r4, #0x84]
    mov r0, r10
    bl _ZN9CUtilGame23isPosInPlayableBallAreaEPK9FieldRectP8FieldPos
    cmp r0, #0
    beq next_unit
check_last_owner:
    ldr r0, [r9, #0x4c]
    cmp r0, r5
    bne check_dist
    ldrb r0, [r9, #0x5b]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne check_target_pos
    mov r0, r10
    ldrb r1, [r9, #0x58]
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    beq check_cooldown
check_target_pos:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    beq check_dist
    ldrb r0, [r9, #0x5f]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq check_dist
check_cooldown:
    cmp r8, #0
    bne check_dist
    ldr r1, [r9, #0x44]
    ldr r0, [sp, #4]
    cmp r1, r0
    blt next_unit
check_dist:
    ldr r2, [r4, #0x84]
    ldr r0, [r2]
    subs r1, r0, r11
    ldr r0, [r2, #4]
    rsbmi r1, r1, #0
    subs r2, r0, r7
    rsbmi r2, r2, #0
    cmp r1, r6
    cmple r2, r6
    bgt next_unit
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r6, r0
    movgt r6, r0
    ldrgtsh r0, [r4, #0x94]
    strgt r0, [sp, #8]
next_unit:
    add r5, r5, #1
    cmp r5, #0x20
    blt unit_loop
    ldr r0, [sp]
    cmp r0, #0
    strne r6, [r0]
    ldr r0, [sp, #8]
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::markOpponentBallTouch(Unit *unitA, Unit *unitB, BallState *ball)
{
    if (unitA == NULL || unitB == NULL || ball == NULL) {
        return;
    }
    if (AreUnitsSameTeam(unitA, unitB)) {
        return;
    }
    ball->setShootFlag08(TRUE);
}

#ifdef NONMATCHING
void CUtilGame::updateDribblingBallPos(Unit *unit)
{
    BallState *ball = &gBall;
    if (getBallZoneIdx() != 5) {
        ball->targetX = (fx32)0x80000000;
        ball->targetZ = (fx32)0x80000000;
        ball->prevPos.x = ball->pos.x;
        ball->prevPos.y = ball->pos.y;
        ball->prevPos.z = ball->pos.z;
        ball->setBallStopped(TRUE);
        ball->setBallLocked(FALSE);
        ball->vel.x = 0;
        ball->vel.y = 0;
        ball->vel.z = 0;
        ball->flightHeight = 0;
        ball->flightTimer = 0;
        ball->inFlight = 0;
        ball->spinTimer = 0;
    }
    if (getBallZoneIdx() != 0) {
        return;
    }
    if (isUnitMovingToTarget(unit)) {
        ball->setBallStopped(FALSE);
        ball->flightPad = (u8)(ball->moveAngle >> 8);
        ball->moveAngle = unit->fieldPresence->angle;
        ball->vel.y = FX32_CONST(20.0);
        dribbleStep = (u8)((dribbleStep + 1) & 0xF);
        if (dribbleStep == 6 && dribbleBlockedFlag == 0) {
            NotifyMatchBallEvent(5);
        }
        fx32 offsetDist;
        if (dribbleStep < 7) {
            offsetDist = FX32_CONST(12 - (8 >> (dribbleStep >> 1)));
        } else {
            offsetDist = FX32_CONST(12 - (8 >> ((15 - dribbleStep) >> 1)));
        }
        u16 dirAngle = DirectionToAngle(unit->fieldPresence->direction);
        fx32 dx = FX_Mul(offsetDist, FX_CosIdx(dirAngle));
        fx32 dy = FX_Mul(offsetDist, FX_SinIdx(dirAngle));
        ball->pos.z = 0;
        ball->flightHeight = 0;
        fx32 newX = unit->fieldPresence->pos.x + dx;
        fx32 newY = unit->fieldPresence->pos.y + dy;
        if (IsPointInFieldRect(getFieldAreaRect(8), newX, newY) || IsPosInGoalNet(newX, newY, ball->pos.z)) {
            ball->pos.x = newX;
            ball->pos.y = newY;
            dribbleBlockedFlag = 0;
        } else {
            dribbleStep = (u8)((dribbleStep - 1) & 0xF);
            ball->vel.y = 0;
            dribbleBlockedFlag = 1;
        }
        syncBallRenderPos(&gBall);
    } else if (isEffectiveGoalkeeper(unit)) {
        ball->pos.x = unit->fieldPresence->pos.x;
        ball->pos.y = unit->fieldPresence->pos.y;
        ball->pos.z = 0;
        ball->flightHeight = 0;
        ball->groundFlag = 0;
        ball->targetX = (fx32)0x80000000;
        ball->targetZ = (fx32)0x80000000;
        ball->prevPos.x = ball->pos.x;
        ball->prevPos.y = ball->pos.y;
        ball->prevPos.z = 0;
        ball->setBallStopped(TRUE);
        ball->setBallLocked(FALSE);
        ball->vel.x = 0;
        ball->vel.y = 0;
        ball->vel.z = 0;
        ball->flightHeight = 0;
        ball->flightTimer = 0;
        ball->inFlight = 0;
        ball->spinTimer = 0;
    }
}
#else
asm void CUtilGame::updateDribblingBallPos(Unit *unit)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r8, r0
    mov r7, r1
    mov r4, #0
    ldr r5, =gBall
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #5
    beq check_zone_0
    mov r0, #0x80000000
    str r0, [r5, #0x18]
    str r0, [r5, #0x1c]
    ldr r1, [r5]
    mov r0, r5
    str r1, [r5, #0xc]
    ldr r2, [r5, #4]
    mov r1, #1
    str r2, [r5, #0x10]
    ldr r2, [r5, #8]
    str r2, [r5, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r5
    mov r1, r4
    bl _ZN9BallState13setBallLockedEi
    str r4, [r5, #0x34]
    str r4, [r5, #0x38]
    str r4, [r5, #0x3c]
    str r4, [r5, #0x30]
    str r4, [r5, #0x40]
    strb r4, [r5, #0x5c]
    strh r4, [r5, #0x54]
check_zone_0:
    mov r0, r8
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame20isUnitMovingToTargetEP4Unit
    cmp r0, #0
    beq idle_gk
    mov r0, r5
    mov r1, #0
    bl _ZN9BallState14setBallStoppedEi
    ldrh r2, [r5, #0x52]
    ldr r1, [r7, #0x84]
    mov r0, #0x14000
    mov r2, r2, asr #8
    strb r2, [r5, #0x5d]
    ldrh r1, [r1, #0x18]
    strh r1, [r5, #0x52]
    str r0, [r5, #0x38]
    ldrb r0, [r8, #0x345]
    add r0, r0, #1
    and r0, r0, #0xff
    and r0, r0, #0xf
    strb r0, [r8, #0x345]
    cmp r0, #6
    ldreqb r0, [r8, #0x346]
    cmpeq r0, #0
    bne calc_offset
    mov r0, #5
    bl _Z20NotifyMatchBallEventi
calc_offset:
    ldrb r0, [r8, #0x345]
    mov r1, #8
    cmp r0, #7
    bhs step_second_half
    mov r0, r0, asr #1
    mov r0, r1, asr r0
    rsb r0, r0, #0xc
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble step_first_neg
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b step_first_end
step_first_neg:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
step_first_end:
    b step_fix
step_second_half:
    rsb r0, r0, #0xf
    mov r0, r0, asr #1
    mov r0, r1, asr r0
    rsb r0, r0, #0xc
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble step_second_neg
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b step_fix
step_second_neg:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
step_fix:
    bl _ffix
    mov r6, r0
    ldr r0, [r7, #0x84]
    ldrb r0, [r0, #0x1a]
    bl _Z16DirectionToAngleh
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    ldr r2, =FX_SinCosTable_
    mov r1, r1, lsl #1
    mov r0, r0, lsl #1
    ldrsh r1, [r2, r1]
    ldrsh r0, [r2, r0]
    ldr r7, [r7, #0x84]
    smull r1, r2, r6, r1
    adds r3, r1, #0x800
    smull r1, r0, r6, r0
    adc r6, r2, r4
    adds r1, r1, #0x800
    mov r12, r3, lsr #0xc
    mov r2, r1, lsr #0xc
    adc r0, r0, r4
    orr r2, r2, r0, lsl #20
    ldr r3, [r7]
    ldr r1, [r7, #4]
    orr r12, r12, r6, lsl #20
    str r4, [r5, #8]
    add r7, r1, r2
    mov r0, r8
    add r6, r3, r12
    mov r1, #8
    str r4, [r5, #0x30]
    bl _ZN9CUtilGame16getFieldAreaRectEi
    mov r1, r6
    mov r2, r7
    bl _Z18IsPointInFieldRectPK9FieldRectll
    cmp r0, #0
    bne apply_ball_pos
    ldr r2, [r5, #8]
    mov r0, r6
    mov r1, r7
    bl _Z14IsPosInGoalNetlll
    cmp r0, #0
    bne apply_ball_pos
    ldrb r1, [r8, #0x345]
    mov r0, #1
    add r1, r1, #0xf
    and r1, r1, #0xf
    strb r1, [r8, #0x345]
    str r4, [r5, #0x38]
    b store_blocked
apply_ball_pos:
    stmia r5, {r6, r7}
    mov r0, #0
store_blocked:
    strb r0, [r8, #0x346]
    ldr r1, =gBall
    mov r0, r8
    bl _ZN9CUtilGame17syncBallRenderPosEP9BallState
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
idle_gk:
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, [r7, #0x84]
    ldr r2, [r0]
    str r2, [r5]
    ldr r1, [r0, #4]
    mov r0, #0x80000000
    stmib r5, {r1, r4}
    str r4, [r5, #0x30]
    strb r4, [r5, #0x58]
    str r0, [r5, #0x18]
    str r0, [r5, #0x1c]
    str r2, [r5, #0xc]
    str r1, [r5, #0x10]
    mov r0, r5
    mov r1, #1
    str r4, [r5, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r5
    mov r1, r4
    bl _ZN9BallState13setBallLockedEi
    str r4, [r5, #0x34]
    str r4, [r5, #0x38]
    str r4, [r5, #0x3c]
    str r4, [r5, #0x30]
    str r4, [r5, #0x40]
    strb r4, [r5, #0x5c]
    strh r4, [r5, #0x54]
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

void CUtilGame::updateDribblingBallPosIfMoving(Unit *unit)
{
    u8 motion = unit->fieldPresence->motionNo;
    if (motion == 8 || motion == 4) {
        return;
    }
    updateDribblingBallPos(unit);
}

void CUtilGame::resumeShootAfterDeflect(Unit *unit)
{
    gBall.ownerUnitIdx = gBall.lastOwnerUnitIdx;
    gBall.lastOwnerUnitIdx = -1;
    int shootType = 0;
    if (unit != NULL) {
        if (getTeamShootChainState(unit->getTeamIdx()) == 2) {
            shootType = 5;
        } else if (getTeamShootChainState(unit->getTeamIdx()) == 1) {
            shootType = 0x13;
        }
    }
    launchShootBall(shootTargetPos[0], shootTargetPos[1], shootType, gBall.passFlag, 1, 1, 0);
    resetMatchRecords();
    ballControlFlag = 0;
}
