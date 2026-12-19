// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
#include "random.hpp"
// clang-format on

extern fx32 gMatchPhysicsConsts[];

extern "C" {
void _ZN9CUtilGame19calcShootCurveAngleEv(void);
void _Z18ClampCoordToBoundsll(void);
void _Z20IsPointInsideGoalBoxll(void);
void _ZN9CUtilGame18launchGoalKickBallEv(void);
void _ZN9CUtilGame17launchThrowInBallEv(void);
void _Z18IsPosInFieldBoundsll(void);
void _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll(void);
void _Z17FieldRectContainsPK9FieldRectPK8FieldPos(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _ZN9CUtilGame17isCoordInGoalAreaElli(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame16getUnitPassRangeEP4Unit(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame20offsetPosBehindAngleEP8FieldPostlS1_(void);
void _ZN9CUtilGame21getGoalkeeperFieldPosEi(void);
void _Z18InvalidateFieldPosPv(void);
void _Z18IsAngleWithinRangettt(void);
void _Z18SolveQuadraticFx32llli(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN9CUtilGame16calcMaxBallRangeEl(void);
void _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti(void);
void _ZN9CUtilGame16offsetPosByAngleEP8FieldPostlS1_(void);
void _ZN9CUtilGame18isAwayClearAllowedEv(void);
void _ZN9CUtilGame19calcApproxCoordDistEllll(void);
void _ZN9CUtilGame23evalClearDirectionScoreEP4Unitt(void);
}

BOOL CUtilGame::findFreeTeammatePos(Unit *unit, FieldPos *outPos, int *outUnitIdx, u32 flags)
{
    u16 unitIds[11];
    GetUnitTeamIdx(unit);
    int count = collectActiveMatchUnits(unit, unitIds, 11, 0x00060001, 0);
    return findBestPassTarget(unit, outPos, outUnitIdx, unitIds, count, flags);
}

BOOL CUtilGame::findFreeOpponentPos(Unit *unit, FieldPos *outPos, int *outUnitIdx)
{
    u16 unitIds[11];
    GetUnitTeamIdx(unit);
    int count = collectActiveMatchUnits(unit, unitIds, 11, 0x00060010, 0);
    if (count == 0) {
        return FALSE;
    }
    gLogicThink.sortUnitIdList(unitIds, count, 0xA1, 1);
    if (!gLogicThink.isMiniBattle()) {
        if (count > 3) {
            count = 3;
        }
    } else {
        if (count > 2) {
            count = 2;
        }
    }
    return findBestPassTarget(unit, outPos, outUnitIdx, unitIds, count, 0x0081080F);
}

#ifdef NONMATCHING
int CUtilGame::evalClearDirectionScore(Unit *unit, u16 angle)
{
    FieldPos nearPos;
    FieldPos farPos;
    int score = 100000;
    offsetPosBehindAngle((FieldPos *)&gBall.pos, angle, 0x32000, &nearPos);
    offsetPosBehindAngle((FieldPos *)&gBall.pos, angle, 0x96000, &farPos);
    fx32 dy = unit->fieldPresence->pos.y - farPos.z;
    if (dy < 0) {
        dy = -dy;
    }
    if (isPosAheadOfUnit(unit, farPos.z)) {
        score += dy >> 12;
    } else {
        score -= dy >> 12;
    }
    if (!IsPosInFieldBounds(farPos.x, farPos.z)) {
        score += 10;
    }
    return score;
}
#else
asm int CUtilGame::evalClearDirectionScore(Unit *unit, u16 angle)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x14
    ldr r7, =gBall
    add r4, sp, #0xc
    mov r5, r1
    str r4, [sp]
    mov r1, r7
    mov r3, #0x32000
    mov r6, r0
    mov r8, r2
    ldr r4, =0x000186A0
    bl _ZN9CUtilGame20offsetPosBehindAngleEP8FieldPostlS1_
    add r12, sp, #4
    mov r0, r6
    mov r1, r7
    mov r2, r8
    mov r3, #0x96000
    str r12, [sp]
    bl _ZN9CUtilGame20offsetPosBehindAngleEP8FieldPostlS1_
    ldr r1, =0x00010011
    mov r0, r6
    str r1, [sp]
    ldr r2, [sp, #0xc]
    ldr r3, [sp, #0x10]
    mov r1, r5
    bl _ZN9CUtilGame19calcShootCurveAngleEv
    cmp r0, #0
    ldr r2, [sp, #8]
    mov r0, r6
    mov r1, r5
    movne r4, #1
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    ldr r1, [r5, #0x84]
    beq eval_behind
    ldr r0, [sp, #8]
    ldr r1, [r1, #4]
    subs r0, r1, r0
    rsbmi r0, r0, #0
    add r4, r4, r0, asr #12
    b eval_bounds
eval_behind:
    ldr r0, [sp, #8]
    ldr r1, [r1, #4]
    subs r0, r1, r0
    rsbmi r0, r0, #0
    sub r4, r4, r0, asr #12
eval_bounds:
    ldr r0, [sp, #4]
    ldr r1, [sp, #8]
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    addeq r4, r4, #0xa
    mov r0, r4
    add sp, sp, #0x14
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::findBestClearDirectionPos(Unit *unit, FieldPos *outPos, int unusedMode, fx32 dist)
{
    (void)unusedMode;
    if (unit->isAwaySide() && !isAwayClearAllowed()) {
        if (outPos != NULL) {
            InvalidateFieldPos(outPos);
        }
        return FALSE;
    }
    if (dist <= 0) {
        dist = 0x8C000;
    }
    u16 baseAngle = (GetUnitPitchSide(unit) == 0) ? 0x4000 : 0xC000;
    u16 bestAngle = (GetUnitPitchSide(unit) == 0) ? 0xC000 : 0x4000;
    int bestScore = 0;
    for (int i = 0; i < 16; i++) {
        u16 angle = (u16)(i << 12);
        int score = evalClearDirectionScore(unit, angle);
        if (IsAngleWithinRange(angle, baseAngle, 0x2AAA) && score > bestScore) {
            bestAngle = angle;
            bestScore = score;
        }
    }
    FieldPos pos;
    offsetPosBehindAngle((FieldPos *)&gBall.pos, bestAngle, dist, &pos);
    outPos->x = pos.x;
    outPos->z = pos.z;
    return TRUE;
}
#else
asm BOOL CUtilGame::findBestClearDirectionPos(Unit *unit, FieldPos *outPos, int unusedMode, fx32 dist)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    mov r9, r1
    mov r10, r0
    mov r0, r9
    str r2, [sp, #4]
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq fbcd_L1
    mov r0, r10
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    bne fbcd_L1
    ldr r0, [sp, #4]
    cmp r0, #0
    beq fbcd_L0
    bl _Z18InvalidateFieldPosPv
fbcd_L0:
    add sp, sp, #0x10
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
fbcd_L1:
    ldr r0, [sp, #0x38]
    cmp r0, #0
    movle r0, #0x8c000
    strle r0, [sp, #0x38]
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    mov r8, #0x4000
    mov r0, r9
    movne r8, #0xc000
    bl _Z16GetUnitPitchSideP4Unit
    mov r7, #0
    mov r11, #0xc000
    cmp r0, #0
    movne r11, #0x4000
    mov r5, r7
    b fbcd_L3
fbcd_L2:
    mov r0, r5, lsl #0x1c
    mov r6, r0, lsr #0x10
    mov r0, r10
    mov r1, r9
    mov r2, r6
    bl _ZN9CUtilGame23evalClearDirectionScoreEP4Unitt
    mov r4, r0
    ldr r2, =0x00002AAA
    mov r0, r6
    mov r1, r8
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    cmpne r4, r7
    movgt r11, r6
    movgt r7, r4
    add r5, r5, #1
fbcd_L3:
    cmp r5, #0x10
    blt fbcd_L2
    add r4, sp, #8
    ldr r3, [sp, #0x38]
    ldr r1, =gBall
    mov r0, r10
    mov r2, r11
    str r4, [sp]
    bl _ZN9CUtilGame20offsetPosBehindAngleEP8FieldPostlS1_
    ldr r2, [sp, #8]
    ldr r1, [sp, #4]
    mov r0, #1
    str r2, [r1]
    ldr r2, [sp, #0xc]
    str r2, [r1, #4]
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isBallChaseAction(const SThinkActionData *actionData)
{
    BOOL ret = FALSE;
    switch (*(const u16 *)actionData) {
    case 3:
    case 8:
    case 11:
    case 14:
        ret = TRUE;
        break;
    }
    return ret != FALSE;
}
#else
asm BOOL CUtilGame::isBallChaseAction(const SThinkActionData *actionData)
{
    ldrh r0, [r1]
    mov r3, #0
    add r0, r0, #0xfd
    add r0, r0, #0xff00
    mov r0, r0, lsl #0x10
    mov r2, r0, lsr #0x10
    cmp r2, #0xb
    bhi ibca_L0
    mov r1, #1
    add r0, r1, #0x920
    tst r0, r1, lsl r2
    movne r3, r1
ibca_L0:
    mov r0, #1
    cmp r3, #0
    moveq r0, #0
    bx lr
}
#endif

#ifdef NONMATCHING
void CUtilGame::lerpFieldPosPercent(FieldPos *out, FieldPos *from, FieldPos *to, int percent)
{
    fx32 fromX = from->x;
    fx32 fromZ = from->z;
    fx32 dx = (percent * (to->x - fromX)) / 100;
    fx32 dz = (percent * (to->z - fromZ)) / 100;
    out->x = fromX + dx;
    out->z = fromZ + dz;
}
#else
asm void CUtilGame::lerpFieldPosPercent(FieldPos *out, FieldPos *from, FieldPos *to, int percent)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldr r12, [r3]
    ldr r5, [sp, #0x10]
    ldmia r2, {r0, r4}
    ldr r2, [r3, #4]
    sub r3, r12, r0
    mul r3, r5, r3
    sub r2, r2, r4
    mul lr, r5, r2
    ldr r12, =0x51EB851F
    mov r2, r3, lsr #0x1f
    smull r3, r5, r12, r3
    add r5, r2, r5, asr #5
    add r3, r0, r5
    smull r0, r2, r12, lr
    mov r0, lr, lsr #0x1f
    add r2, r0, r2, asr #5
    add r0, r4, r2
    str r3, [r1]
    str r0, [r1, #4]
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::offsetPosByAngle(FieldPos *origin, u16 angle, fx32 dist, FieldPos *out)
{
    fx32 cosVal = FX_CosIdx(angle);
    fx32 sinVal = FX_SinIdx(angle);
    fx32 x = origin->x + FX_Mul(dist, cosVal);
    fx32 z = origin->z + FX_Mul(dist, sinVal);
    out->x = x;
    out->z = z;
}
#else
asm void CUtilGame::offsetPosByAngle(FieldPos *origin, u16 angle, fx32 dist, FieldPos *out)
{
    stmfd sp!, {r4, lr}
    mov r0, r2, asr #4
    mov r4, r0, lsl #1
    add r0, r4, #1
    ldr r2, =FX_SinCosTable_
    mov r12, r0, lsl #1
    mov r0, r4, lsl #1
    ldrsh r12, [r2, r12]
    ldrsh r2, [r2, r0]
    ldr r0, [r1]
    smull r12, lr, r3, r12
    adds r4, r12, #0x800
    smull r12, r2, r3, r2
    adc lr, lr, #0
    adds r3, r12, #0x800
    mov r4, r4, lsr #0xc
    orr r4, r4, lr, lsl #20
    adc r2, r2, #0
    mov r3, r3, lsr #0xc
    ldr r12, [sp, #8]
    add r4, r0, r4
    ldr r0, [r1, #4]
    orr r3, r3, r2, lsl #20
    str r4, [r12]
    add r0, r0, r3
    str r0, [r12, #4]
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::canUnitShootToTarget(Unit *unit, fx32 x, fx32 y, fx32 targetX, fx32 targetY, BOOL ignoreRange)
{
    if (!isTeamKeeperEnabled(GetOpponentPitchSide(unit))) {
        return FALSE;
    }
    if ((unit->fieldPresence->flags & 0x1000) != 0) {
        return FALSE;
    }
    if (isYCoordAheadOnSide(targetY, y, GetUnitPitchSide(unit))) {
        return FALSE;
    }
    if (ignoreRange) {
        return FALSE;
    }
    if (!isCoordInGoalArea(targetX, targetY, GetOpponentPitchSide(unit))) {
        return FALSE;
    }
    if (!ignoreRange && !isUnitInLongShootRange(unit, x, y)) {
        return FALSE;
    }
    return TRUE;
}
#else
asm BOOL CUtilGame::canUnitShootToTarget(Unit *unit, fx32 x, fx32 y, fx32 targetX, fx32 targetY, BOOL ignoreRange)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x28
    mov r7, r1
    mov r8, r0
    mov r0, r7
    mov r6, r2
    mov r5, r3
    mov r4, #0
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r8
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    addeq sp, sp, #0x28
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r0, [r7, #0x84]
    ldrh r0, [r0, #0x16]
    tst r0, #0x1000
    movne r0, #1
    moveq r0, r4
    cmp r0, #0
    addne sp, sp, #0x28
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    mov r3, r0
    ldr r1, [sp, #0x4c]
    mov r0, r8
    mov r2, r5
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    addne sp, sp, #0x28
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r0, [sp, #0x50]
    cmp r0, #0
    addne sp, sp, #0x28
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r1, =gFieldEnvData
    mov r0, r7
    ldr r2, [r1, #0xec]
    sub r2, r2, #0x4000
    str r2, [sp, #0x18]
    ldr r1, [r1, #0xf4]
    add r1, r1, #0x4000
    str r1, [sp, #0x20]
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r8
    mov r2, r4
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x48]
    str r0, [sp, #0x1c]
    str r1, [sp, #0x10]
    ldr r1, [sp, #0x4c]
    str r0, [sp, #0x24]
    str r1, [sp, #0x14]
    mov r0, r8
    mov r1, r7
    str r6, [sp, #8]
    str r5, [sp, #0xc]
    bl _ZN9CUtilGame16getUnitPassRangeEP4Unit
    add r9, sp, #8
    mov r1, r0, lsl #1
    mov r0, r9
    bl _Z18ClampCoordToBoundsll
    mov r0, r7
    bl _Z20GetOpponentPitchSideP4Unit
    mov r3, r0
    ldr r1, [sp, #0x48]
    ldr r2, [sp, #0x4c]
    mov r0, r8
    bl _ZN9CUtilGame17isCoordInGoalAreaElli
    cmp r0, #0
    addeq sp, sp, #0x28
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    add r1, sp, #0x18
    add r2, sp, #0
    mov r0, r9
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    addeq sp, sp, #0x28
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r0, [sp, #0x50]
    cmp r0, #0
    bne shoot_ok
    mov r0, r8
    mov r1, r7
    mov r2, r6
    mov r3, r5
    bl _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
    cmp r0, #0
    addeq sp, sp, #0x28
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
shoot_ok:
    mov r0, #1
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isUnitInLongShootRange(Unit *unit, fx32 x, fx32 y)
{
    fx32 goalLine[4];
    goalLine[0] = gFieldEnvData.awayGoalBounds[0] - 0x4000;
    goalLine[2] = gFieldEnvData.awayGoalBounds[2] + 0x4000;
    fx32 goalY = getGoalLineY(GetOpponentPitchSide(unit), 0);
    goalLine[1] = goalY;
    goalLine[3] = goalY;
    fx32 dist;
    if (x < gFieldEnvData.awayGoalBounds[0]) {
        dist = calcApproxCoordDist(x, y, gFieldEnvData.awayGoalBounds[0], goalY);
    } else if (x > gFieldEnvData.awayGoalBounds[2]) {
        dist = calcApproxCoordDist(x, y, gFieldEnvData.awayGoalBounds[2], goalY);
    } else {
        dist = goalY - y;
        if (dist < 0) {
            dist = -dist;
        }
    }
    return dist <= getUnitPassRange(unit);
}
#else
asm BOOL CUtilGame::isUnitInLongShootRange(Unit *unit, fx32 x, fx32 y)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x14
    ldr r8, =gFieldEnvData
    mov r6, r1
    ldr r4, [r8, #0xec]
    ldr r1, [r8, #0xf4]
    mov r7, r0
    sub r12, r4, #0x4000
    add r1, r1, #0x4000
    mov r0, r6
    mov r5, r2
    mov r4, r3
    str r12, [sp, #4]
    str r1, [sp, #0xc]
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r7
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r8, #0xec]
    str r0, [sp, #8]
    str r0, [sp, #0x10]
    cmp r5, r1
    bge iuls_L1
    str r0, [sp]
    ldr r3, [r8, #0xec]
iuls_L0:
    mov r0, r7
    mov r1, r5
    mov r2, r4
    bl _ZN9CUtilGame19calcApproxCoordDistEllll
    mov r4, r0
    b iuls_L3
iuls_L1:
    ldr r1, [r8, #0xf4]
    cmp r5, r1
    ble iuls_L2
    str r0, [sp]
    ldr r3, [r8, #0xf4]
    b iuls_L0
iuls_L2:
    subs r4, r0, r4
    rsbmi r4, r4, #0
iuls_L3:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame16getUnitPassRangeEP4Unit
    cmp r4, r0
    movgt r0, #0
    movle r0, #1
    add sp, sp, #0x14
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

BOOL CUtilGame::isInPenaltyArea(int sideIdx, SUnitFieldPresence *fp)
{
    return thinkManager->isInPenaltyArea(sideIdx, (const FieldPos *)fp);
}

BOOL CUtilGame::isInPenaltyAreaWithMargin(int sideIdx, SUnitFieldPresence *fp, int margin)
{
    return thinkManager->isWithinGoalRange(sideIdx, (const FieldPos *)fp, margin);
}

BOOL CUtilGame::clampPosOutsidePenaltyArea(int sideIdx, SUnitFieldPresence *fp, FieldPos *outPos)
{
    return thinkManager->clampOutsidePenaltyArea(sideIdx, (const FieldPos *)fp, outPos);
}

BOOL CUtilGame::isPosInPenaltyArea(int sideIdx, FieldPos *pos)
{
    return thinkManager->isInGoalArea(sideIdx, pos);
}

#ifdef NONMATCHING
BOOL CUtilGame::canUnitInterceptGoalShot(Unit *unit, fx32 targetX, fx32 targetY)
{
    (void)unit; (void)targetX; (void)targetY;
    return FALSE;
}
#else
asm BOOL CUtilGame::canUnitInterceptGoalShot(Unit *unit, fx32 targetX, fx32 targetY)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x84
    movs r8, r1
    mov r9, r0
    mov r10, #0
    mov r7, r2
    mov r6, r3
    addeq sp, sp, #0x84
    moveq r0, r10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r5, [r8, #0x84]
    cmp r5, #0
    addeq sp, sp, #0x84
    moveq r0, r10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    addeq sp, sp, #0x84
    moveq r0, r10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r0, [r9, #0x198]
    ldr r1, [r0]
    ldr r1, [r1, #0x18]
    blx r1
    cmp r0, #0
    addeq sp, sp, #0x84
    moveq r0, r10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame21getGoalkeeperFieldPosEi
    cmp r0, #0
    beq intercept_sim
    ldr r2, [r0, #4]
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    addne sp, sp, #0x84
    movne r0, r10
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
intercept_sim:
    add r4, sp, #0x24
    ldr r0, =gBall
    mov r1, r4
    mov r2, #0x60
    bl MI_CpuCopy8
    mov r0, r9
    bl _ZN9CUtilGame14getBallZoneIdxEv
    stmia sp, {r0, r4, r10}
    mov r1, r7
    mov r2, r6
    mov r0, r9
    mov r3, #0x11
    bl _ZN9CUtilGame18launchGoalKickBallEv
    cmp r0, #0
    addeq sp, sp, #0x84
    moveq r0, r10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    bl _Z20GetOpponentPitchSideP4Unit
    add r6, sp, #0xc
    mov r2, r0
    mov r0, r9
    mov r1, r4
    mov r3, #0x1e
    str r6, [sp]
    bl _ZN9CUtilGame17launchThrowInBallEv
    mov r0, r8
    bl _Z20GetOpponentPitchSideP4Unit
    cmp r0, #0
    bne intercept_away
    ldr r0, =gFieldEnvData
    ldr r1, [r0, #0x13c]
    str r1, [sp, #0x14]
    ldr r1, [r0, #0x140]
    str r1, [sp, #0x18]
    ldr r1, [r0, #0x144]
    str r1, [sp, #0x1c]
    ldr r1, [r0, #0x148]
    str r1, [sp, #0x20]
    ldr r1, [r0, #0xfc]
    str r1, [sp, #0x14]
    ldr r0, [r0, #0x104]
    b intercept_check
intercept_away:
    ldr r0, =gFieldEnvData
    ldr r1, [r0, #0x12c]
    str r1, [sp, #0x14]
    ldr r1, [r0, #0x130]
    str r1, [sp, #0x18]
    ldr r1, [r0, #0x134]
    str r1, [sp, #0x1c]
    ldr r1, [r0, #0x138]
    str r1, [sp, #0x20]
    ldr r1, [r0, #0xec]
    str r1, [sp, #0x14]
    ldr r0, [r0, #0xf4]
intercept_check:
    str r0, [sp, #0x1c]
    add r0, sp, #0x14
    mov r1, r5
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    add sp, sp, #0x84
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::offsetPosBehindAngle(FieldPos *origin, u16 angle, fx32 dist, FieldPos *out)
{
    fx32 cosVal = FX_CosIdx(angle);
    fx32 sinVal = FX_SinIdx(angle);
    fx32 x = origin->x - FX_Mul(dist, cosVal);
    fx32 z = origin->z - FX_Mul(dist, sinVal);
    out->x = x;
    out->z = z;
    return IsPosInFieldBounds(out->x, out->z);
}
#else
asm BOOL CUtilGame::offsetPosBehindAngle(FieldPos *origin, u16 angle, fx32 dist, FieldPos *out)
{
    stmfd sp!, {r4, lr}
    mov r0, r2, asr #4
    mov r4, r0, lsl #1
    add r0, r4, #1
    ldr r2, =FX_SinCosTable_
    mov r12, r0, lsl #1
    mov r0, r4, lsl #1
    ldrsh r12, [r2, r12]
    ldrsh r2, [r2, r0]
    ldr r0, [r1]
    smull r12, lr, r3, r12
    adds r4, r12, #0x800
    smull r12, r2, r3, r2
    adc lr, lr, #0
    adds r3, r12, #0x800
    mov r4, r4, lsr #0xc
    orr r4, r4, lr, lsl #20
    adc r2, r2, #0
    mov r3, r3, lsr #0xc
    ldr r12, [sp, #8]
    sub r4, r0, r4
    ldr r0, [r1, #4]
    orr r3, r3, r2, lsl #20
    str r4, [r12]
    sub r1, r0, r3
    str r1, [r12, #4]
    ldr r0, [r12]
    bl _Z18IsPosInFieldBoundsll
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
fx32 CUtilGame::calcBallLaunchSpeed(fx32 unitArg, fx32 dist, u16 elevAngle, fx32 startZ, int endZ, u8 requireRise, int maxSpeed)
{
    if (dist == 0) {
        return 0;
    }
    if (dist < 0 || elevAngle >= 0x4000) {
        return (fx32)0x80000000;
    }
    fx32 dz = startZ - endZ;
    if (requireRise != 0 && startZ >= endZ) {
        return (fx32)0x80000000;
    }
    fx32 sinVal = FX_SinIdx(elevAngle);
    fx32 cosVal;
    if (sinVal == 0 || (cosVal = FX_CosIdx(elevAngle)) == 0) {
        return (fx32)0x80000000;
    }
    if (maxSpeed == 0) {
        maxSpeed = calcMaxBallSpeed((Unit *)unitArg, 2);
    }
    if (dist > calcMaxBallRange(maxSpeed)) {
        return maxSpeed;
    }
    fx32 term1 = FX_Mul(sinVal, dist) << 1;
    fx32 term2 = FX_Mul(dz, cosVal);
    fx32 denom = FX_Sqrt(FX_Mul(term1 + term2, cosVal));
    return FX_Div(FX_Mul(gMatchPhysicsConsts[6], dist), denom);
}
#else
asm fx32 CUtilGame::calcBallLaunchSpeed(fx32 unitArg, fx32 dist, u16 elevAngle, fx32 startZ, int endZ, u8 requireRise, int maxSpeed)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    movs r7, r2
    mov r8, r0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    cmp r7, #0
    blt cbls_L0
    cmp r3, #0x4000
    blo cbls_L1
cbls_L0:
    mov r0, #0x80000000
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
cbls_L1:
    ldrb r0, [sp, #0x28]
    ldr r5, [sp, #0x20]
    ldr r2, [sp, #0x24]
    cmp r0, #0
    sub r4, r5, r2
    beq cbls_L2
    cmp r5, r2
    movge r0, #0x80000000
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
cbls_L2:
    mov r0, r3, asr #4
    mov r3, r0, lsl #1
    ldr r2, =FX_SinCosTable_
    mov r0, r3, lsl #1
    ldrsh r6, [r2, r0]
    cmp r6, #0
    addne r0, r3, #1
    movne r0, r0, lsl #1
    ldrnesh r5, [r2, r0]
    cmpne r5, #0
    moveq r0, #0x80000000
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r9, [sp, #0x2c]
    cmp r9, #0
    bne cbls_L3
    mov r0, r8
    mov r2, #2
    bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
    mov r9, r0
cbls_L3:
    mov r0, r8
    mov r1, r9
    bl _ZN9CUtilGame16calcMaxBallRangeEl
    cmp r7, r0
    movgt r0, r9
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    smull r0, r2, r6, r7
    adds r3, r0, #0x800
    smull r1, r0, r4, r5
    adc r2, r2, #0
    adds r1, r1, #0x800
    mov r3, r3, lsr #0xc
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r3, r3, r2, lsl #20
    orr r1, r1, r0, lsl #20
    add r2, r1, r3, lsl #1
    smull r1, r0, r2, r5
    adds r2, r1, #0x800
    adc r1, r0, #0
    mov r0, r2, lsr #0xc
    orr r0, r0, r1, lsl #20
    bl FX_Sqrt
    ldr r2, =gMatchPhysicsConsts
    mov r1, r0
    ldr r0, [r2, #0x18]
    smull r3, r2, r0, r7
    adds r0, r3, #0x800
    adc r2, r2, #0
    mov r0, r0, lsr #0xc
    orr r0, r0, r2, lsl #20
    bl FX_Div
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
fx32 CUtilGame::calcBallLandingPos(BallState *ball, FieldPos *outPos)
{
    fx32 t = FX_Div(ball->vel.z, 0x9CCD);
    fx32 d = FX_Mul(ball->vel.y, t);
    offsetPosByAngle(&ball->launchPos, ball->moveAngle, d, outPos);
    return t;
}
#else
asm fx32 CUtilGame::calcBallLandingPos(BallState *ball, FieldPos *outPos)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r5, r1
    mov r6, r0
    ldr r0, [r5, #0x3c]
    ldr r1, =0x00009CCD
    mov r7, r2
    bl FX_Div
    mov r4, r0
    ldr r0, [r5, #0x38]
    ldrh r2, [r5, #0x52]
    smull r3, r1, r0, r4
    str r7, [sp]
    adds r0, r3, #0x800
    adc r12, r1, #0
    mov r3, r0, lsr #0xc
    mov r0, r6
    add r1, r5, #0x20
    orr r3, r3, r12, lsl #20
    bl _ZN9CUtilGame16offsetPosByAngleEP8FieldPostlS1_
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
fx32 CUtilGame::calcBallFlightRange(fx32 speed, u16 elevAngle, fx32 zDelta, u8 pickMax)
{
    fx32 v2 = FX_Mul(speed, speed);
    fx32 sinVal = FX_SinIdx(elevAngle);
    fx32 cosVal = FX_CosIdx(elevAngle);
    fx32 c = 0;
    if (speed == 0) {
        return c;
    }
    fx32 b = -(FX_Mul(v2, FX_Mul(sinVal, cosVal)) << 1);
    if (zDelta != 0) {
        c = -FX_Mul(FX_Mul(v2, zDelta), FX_Mul(cosVal, cosVal));
    }
    fx32 r1 = SolveQuadraticFx32(0x9CCD, b, c, TRUE);
    fx32 r2 = SolveQuadraticFx32(0x9CCD, b, c, FALSE);
    if (pickMax != 0) {
        return (r1 > r2) ? r1 : r2;
    }
    return (r1 < r2) ? r1 : r2;
}
#else
asm fx32 CUtilGame::calcBallFlightRange(fx32 speed, u16 elevAngle, fx32 zDelta, u8 pickMax)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    smull r4, r0, r1, r1
    mov r2, r2, asr #4
    mov r6, r2, lsl #1
    adds r4, r4, #0x800
    add r5, r6, #1
    adc r0, r0, #0
    mov r2, r4, lsr #0xc
    mov r4, r5, lsl #1
    ldr r7, =FX_SinCosTable_
    mov r6, r6, lsl #1
    ldrsh r6, [r7, r6]
    mov r5, #0
    cmp r1, #0
    orr r2, r2, r0, lsl #20
    ldrsh r12, [r7, r4]
    mov lr, #0x800
    moveq r0, r5
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    smull r1, r0, r6, r12
    adds r1, r1, lr
    adc r0, r0, r5
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    smull r1, r0, r2, r1
    adds r1, r1, lr
    adc r0, r0, r5
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    mov r4, r1, lsl #1
    cmp r3, #0
    mov r1, r2, asr #0x1f
    mov r0, r12, asr #0x1f
    rsb r4, r4, #0
    beq cbfr_L0
    mov r6, r3, asr #0x1f
    umull r8, r7, r2, r3
    mla r7, r2, r6, r7
    umull r6, r2, r12, r12
    mla r2, r12, r0, r2
    adds r8, r8, lr
    mla r7, r1, r3, r7
    adc r3, r7, r5
    adds r1, r6, lr
    mla r2, r0, r12, r2
    mov r6, r8, lsr #0xc
    adc r0, r2, r5
    mov r1, r1, lsr #0xc
    orr r6, r6, r3, lsl #20
    orr r1, r1, r0, lsl #20
    smull r1, r0, r6, r1
    adds r1, r1, lr
    adc r0, r0, r5
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    rsb r5, r1, #0
cbfr_L0:
    ldr r6, =0x00009CCD
    mov r1, r4
    mov r0, r6
    mov r2, r5
    mov r3, #1
    bl _Z18SolveQuadraticFx32llli
    mov r7, r0
    mov r0, r6
    mov r1, r4
    mov r2, r5
    mov r3, #0
    bl _Z18SolveQuadraticFx32llli
    ldrb r1, [sp, #0x18]
    cmp r1, #0
    beq cbfr_L1
    cmp r7, r0
    movle r7, r0
    mov r0, r7
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
cbfr_L1:
    cmp r7, r0
    movge r7, r0
    mov r0, r7
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

fx32 CUtilGame::calcMaxBallRange(fx32 speed)
{
    return (FX_Mul(speed, FX_Mul(speed, gMatchPhysicsConsts[5])) / 49) * 10;
}

fx32 CUtilGame::calcPassErrorRadius(Unit *unit, fx32 dist, int groundType)
{
    if (dist < 0) {
        return 0;
    }
    int maxRand = (dist >> 12) / 10;
    if (maxRand == 0) {
        return 0;
    }
    int err = (int)Random::RandB((u32)maxRand) + ((s16)unit->thinkState->moveTimer >> 1);
    int powerType = isBallBounceableGround(groundType) ? 0x0E : 0x0F;
    int power = calcUnitCommandBasePower(unit, NULL, powerType, 0, 0, NULL, 0);
    int reduction = (power >= 0) ? ((power * 0x52) >> 12) : 0;
    err -= reduction;
    if (err < 0) {
        err = 0;
    }
    fx32 errFx = err << 12;
    fx32 halfDist = dist >> 1;
    return (errFx > halfDist) ? halfDist : errFx;
}
