// clang-format off
#include <nitro.h>
#include "CUtilGame.hpp"
#include "CDistanceMap.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos(void);
void _ZN12CDistanceMap14approxDistanceEll(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _Z14GetPenaltyAreai(void);
void _Z13GetGoalCenteri(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN4Unit10getTeamIdxEv(void);
void _Z18IsCoordInFieldRectllPK9FieldRect(void);
void _Z14GetUnitTeamIdxi(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame13isUnitNearPosEill(void);
void _Z16AreUnitsSameTeamP4UnitS0_(void);
void _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _Z18IsPosInFieldBoundsll(void);
void _Z18InvalidateFieldPosPv(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit(void);
void _Z7GetUniti(void);
void _Z17IsFieldPosInvalidPKv(void);
void _ZN4Unit16removeFieldFlagsEt(void);
void _ZN9CUtilGame15calcWallSlotPosEilliP8FieldPosi(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN9CUtilGame15getPkGoalkeeperEi(void);
void _Z19CalcAngleBetweenPosPKvS0_(void);
void _fflt(void);
void _fadd(void);
void _fsub(void);
void _ffix(void);
}
#endif

Unit *CUtilGame::getCurrentPkOrSetPieceKicker(int teamIdx)
{
    u16 unitIds[11];
    if (getPkKickerList(teamIdx, unitIds, 11) == 0) {
        return findNearestTeamOutfielder(teamIdx, gBall.pos.x, gBall.pos.y);
    }
    return FindActiveUnitByNo(unitIds[this->pkKickerIdx], 0);
}

#ifdef NONMATCHING
Unit *CUtilGame::findNearestTeamOutfielder(int teamIdx, fx32 x, fx32 y)
{
    Unit *bestUnit = NULL;
    fx32 bestDist = 0x7FFFFFFF;
    CDistanceMap *distMap = gLogicThink.distanceMap;
    int side = getTeamPitchSide(teamIdx);

    for (int i = 0; i < 11; i++) {
        Unit *unit = getThinkTeamUnit(teamIdx, i);
        if (unit == NULL) {
            continue;
        }
        if (isEffectiveGoalkeeper(unit)) {
            FieldPos pos;
            pos.x = x;
            pos.z = y;
            if (isPosInPenaltyArea(side, &pos)) {
                return unit;
            }
        }
        fx32 dy = y - unit->fieldPresence->pos.y;
        if (dy < 0) {
            dy = -dy;
        }
        fx32 dx = x - unit->fieldPresence->pos.x;
        if (dx < 0) {
            dx = -dx;
        }
        fx32 dist = distMap->approxDistance(dx, dy);
        if (dist < bestDist) {
            bestUnit = unit;
            bestDist = dist;
        }
    }

    return bestUnit;
}
#else
asm Unit *CUtilGame::findNearestTeamOutfielder(int teamIdx, fx32 x, fx32 y)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    ldr r6, =gLogicThink
    mov r4, #0
    mov r9, r2
    mov r2, r4
    str r4, [sp, #4]
    mov r10, r0
    mov r11, r1
    mov r8, r3
    sub r5, r2, #0x80000001
    ldr r7, [r6, #0x860]
    bl _ZN9CUtilGame16getTeamPitchSideEi
    str r0, [sp]
    mov r6, r4
L_45EC:
    mov r0, r10
    mov r1, r11
    mov r2, r6
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L_4670
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L_4640
    ldr r1, [sp]
    mov r0, r10
    add r2, sp, #8
    str r9, [sp, #8]
    str r8, [sp, #0xc]
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    addne sp, sp, #0x10
    movne r0, r4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_4640:
    ldr r1, [r4, #0x84]
    ldr r0, [r1, #4]
    subs r2, r8, r0
    ldr r0, [r1]
    rsbmi r2, r2, #0
    subs r1, r9, r0
    rsbmi r1, r1, #0
    mov r0, r7
    bl _ZN12CDistanceMap14approxDistanceEll
    cmp r0, r5
    strlt r4, [sp, #4]
    movlt r5, r0
L_4670:
    add r6, r6, #1
    cmp r6, #0xb
    blt L_45EC
    ldr r0, [sp, #4]
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::pushOpponentsOutOfPenaltyArea(int teamIdx, int skipUnitIdx)
{
    int i;
    GetOpponentTeamIdxByIdx(teamIdx);
    int side = getTeamPitchSide(teamIdx);
    const FieldRect *penArea = GetPenaltyArea(side);
    GetGoalCenter(side);

    for (i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit == NULL || unit->companionIdx == skipUnitIdx) {
            continue;
        }
        if (teamIdx == unit->getTeamIdx()) {
            continue;
        }
        SUnitFieldPresence *fp = unit->fieldPresence;
        if (!IsCoordInFieldRect(fp->pos.x, fp->pos.y, penArea)) {
            continue;
        }
        if (side == 1) {
            fp->pos.y = penArea->maxZ + 0x6000;
        } else {
            fp->pos.y = penArea->minZ - 0x6000;
        }
    }
}
#else
asm void CUtilGame::pushOpponentsOutOfPenaltyArea(int teamIdx, int skipUnitIdx)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r6, r1
    mov r7, r0
    mov r0, r6
    mov r5, r2
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r9, r0
    bl _Z14GetPenaltyAreai
    mov r10, r0
    mov r0, r9
    bl _Z13GetGoalCenteri
    mov r4, #0
L_46C8:
    mov r0, r7
    mov r1, r4
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r8, r0
    ldrnesh r1, [r8, #0x94]
    cmpne r1, r5
    beq L_4724
    bl _ZN4Unit10getTeamIdxEv
    cmp r6, r0
    beq L_4724
    ldr r8, [r8, #0x84]
    mov r2, r10
    ldmia r8, {r0, r1}
    bl _Z18IsCoordInFieldRectllPK9FieldRect
    cmp r0, #0
    beq L_4724
    cmp r9, #1
    ldreq r0, [r10, #0xc]
    addeq r0, r0, #0x6000
    streq r0, [r8, #4]
    ldrne r0, [r10, #4]
    subne r0, r0, #0x6000
    strne r0, [r8, #4]
L_4724:
    add r4, r4, #1
    cmp r4, #0x16
    blt L_46C8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::pushUnitsOutOfPenaltyArea(int teamIdx, int skipUnitIdx)
{
    const FieldPos *goalCenter;
    int i;
    int side = getTeamPitchSide(teamIdx);
    const FieldRect *penArea = GetPenaltyArea(side);
    goalCenter = GetGoalCenter(side);

    for (i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit == NULL || unit->companionIdx == skipUnitIdx) {
            continue;
        }
        if (isEffectiveGoalkeeper(unit) && teamIdx == GetUnitTeamIdx(unit->companionIdx)) {
            continue;
        }
        SUnitFieldPresence *fp = unit->fieldPresence;
        if (isYCoordAheadOnSide(fp->pos.y, goalCenter->z, side)) {
            fp->pos.y = goalCenter->z;
        }
        if (!IsCoordInFieldRect(fp->pos.x, fp->pos.y, penArea)) {
            continue;
        }
        if (side == 1) {
            fp->pos.y = penArea->maxZ + 0x6000;
        } else {
            fp->pos.y = penArea->minZ - 0x6000;
        }
    }
}
#else
asm void CUtilGame::pushUnitsOutOfPenaltyArea(int teamIdx, int skipUnitIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r7, r0
    mov r6, r1
    mov r11, r2
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r8, r0
    bl _Z14GetPenaltyAreai
    mov r9, r0
    mov r0, r8
    bl _Z13GetGoalCenteri
    mov r4, r0
    mov r5, #0
L_4764:
    mov r0, r7
    mov r1, r5
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r10, r0
    ldrnesh r0, [r10, #0x94]
    cmpne r0, r11
    beq L_47F8
    mov r0, r7
    mov r1, r10
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L_47A4
    ldrsh r0, [r10, #0x94]
    bl _Z14GetUnitTeamIdxi
    cmp r6, r0
    beq L_47F8
L_47A4:
    ldr r10, [r10, #0x84]
    ldr r2, [r4, #4]
    ldr r1, [r10, #4]
    mov r0, r7
    mov r3, r8
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    ldrne r0, [r4, #4]
    mov r2, r9
    strne r0, [r10, #4]
    ldmia r10, {r0, r1}
    bl _Z18IsCoordInFieldRectllPK9FieldRect
    cmp r0, #0
    beq L_47F8
    cmp r8, #1
    ldreq r0, [r9, #0xc]
    addeq r0, r0, #0x6000
    streq r0, [r10, #4]
    ldrne r0, [r9, #4]
    subne r0, r0, #0x6000
    strne r0, [r10, #4]
L_47F8:
    add r5, r5, #1
    cmp r5, #0x16
    blt L_4764
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::setupSetPieceUnits(int zoneIdx)
{
    fx32 minDist = 0x42E66;
    if (zoneIdx == 5) {
        minDist = 0x20000;
    }
    Unit *taker = GetUnit(this->setPieceUnitIdx);
    if (taker == NULL) {
        taker = findNearestTeamOutfielder(getPossessionTeamIdx(), gBall.pos.x, gBall.pos.y);
    }
    if (taker != NULL) {
        positionSetPieceDefenders(taker, minDist, zoneIdx);
    }
}

#ifdef NONMATCHING
#pragma optimization_level 2
void CUtilGame::positionSetPieceDefenders(Unit *taker, fx32 minDist, int zoneIdx)
{
    if (minDist <= 0) {
        return;
    }

    int oppTeam = GetOpponentTeamIdx(taker);
    fx32 takerX = taker->fieldPresence->pos.x;
    fx32 takerY = taker->fieldPresence->pos.y;
    int wallCount = 0;

    for (int i = 0; i < 11; i++) {
        Unit *unit = getThinkTeamUnit(oppTeam, i);
        if (unit == NULL) {
            continue;
        }
        if (calcFieldDistance(taker->fieldPresence, unit->fieldPresence) >= minDist) {
            continue;
        }

        u16 angle = FX_Atan2Idx(unit->fieldPresence->pos.y - takerY,
                                unit->fieldPresence->pos.x - takerX);
        fx32 cosVal = FX_CosIdx(angle);
        fx32 sinVal = FX_SinIdx(angle);
        fx32 dist = minDist;
        fx32 newX;
        fx32 newY;
        do {
            newX = takerX + FX_Mul(cosVal, dist);
            newY = takerY + FX_Mul(sinVal, dist);
            dist += 0x8000;
        } while (isUnitNearPos(unit->companionIdx, newX, newY));

        if (isEffectiveGoalkeeper(unit) && !AreUnitsSameTeam(taker, unit) &&
            isZoneFreeKickOrGoalKick(zoneIdx)) {
            unit->fieldPresence->pos.x = takerX;
            unit->fieldPresence->pos.y = getGoalLineY(GetUnitPitchSide(unit), -0x4000);
        } else if (IsPosInFieldBounds(newX, newY)) {
            unit->fieldPresence->pos.x = newX;
            unit->fieldPresence->pos.y = newY;
        } else {
            InvalidateFieldPos(unit->fieldPresence);
            wallCount++;
        }
    }

    int targetWall = 2;
    if (isZoneFreeKickOrGoalKick(zoneIdx) || zoneIdx == 5 ||
        isPosAheadOfUnit(taker, gFieldEnvData.fieldOrigin[1])) {
        targetWall = 0;
    }

    if (wallCount < targetWall) {
        int nearIds[11];
        fx32 nearDists[11];
        FieldPos takerPos;
        takerPos.x = takerX;
        takerPos.z = takerY;
        findNearestUnitsToPos(&takerPos, targetWall - wallCount, nearIds, nearDists, 0x00010010, taker);
        for (int i = 0; i < targetWall - wallCount; i++) {
            Unit *u = GetUnit(nearIds[i]);
            if (u != NULL) {
                InvalidateFieldPos(u->fieldPresence);
            }
        }
    }

    int sideSign = 0;
    int slotIdx = 0;
    for (int i = 0; i < 11; i++) {
        Unit *unit = getThinkTeamUnit(oppTeam, i);
        if (unit == NULL) {
            continue;
        }
        if (!IsFieldPosInvalid(unit->fieldPresence)) {
            unit->removeFieldFlags(0x400);
            continue;
        }
        FieldPos wallPos;
        do {
            calcWallSlotPos(oppTeam, takerX, takerY, slotIdx, &wallPos, sideSign);
            unit->fieldPresence->pos.x = wallPos.x;
            unit->fieldPresence->pos.y = wallPos.z;
            unit->addFieldFlags(0x400);
            slotIdx++;
        } while (isUnitNearPos(unit->companionIdx, wallPos.x, wallPos.z));
        slotIdx = 0;
        sideSign++;
    }
}
#pragma optimization_level reset
#else
asm void CUtilGame::positionSetPieceDefenders(Unit *taker, fx32 minDist, int zoneIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x90
    mov r10, r0
    mov r0, r2
    str r2, [sp, #0x10]
    str r1, [sp, #0xc]
    str r3, [sp, #0x14]
    cmp r0, #0
    addle sp, sp, #0x90
    ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r1
    bl _Z18GetOpponentTeamIdxP4Unit
    ldr r1, [sp, #0xc]
    mov r6, #0
    ldr r1, [r1, #0x84]
    str r0, [sp, #0x18]
    mov r11, r6
    ldmia r1, {r7, r8}
    b L_4A44
L_48C4:
    ldr r1, [sp, #0x18]
    mov r0, r10
    mov r2, r11
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L_4A40
    ldr r0, [sp, #0xc]
    ldr r2, [r4, #0x84]
    ldr r1, [r0, #0x84]
    mov r0, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldr r1, [sp, #0x10]
    cmp r0, r1
    bge L_4A40
    ldr r0, [r4, #0x84]
    ldr r1, [r0]
    ldr r0, [r0, #4]
    sub r1, r1, r7
    sub r0, r0, r8
    bl FX_Atan2Idx
    mov r0, r0, asr #4
    mov r2, r0, lsl #1
    add r0, r2, #1
    ldr r1, =FX_SinCosTable_
    mov r0, r0, lsl #1
    ldrsh r0, [r1, r0]
    ldr r5, [sp, #0x10]
    str r0, [sp, #0x20]
    mov r0, r2, lsl #1
    ldrsh r0, [r1, r0]
    str r0, [sp, #0x24]
L_4940:
    ldr r0, [sp, #0x20]
    ldr r3, [sp, #0x24]
    smull r2, r1, r0, r5
    smull r12, r9, r3, r5
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r0, r7, r1
    str r0, [sp, #0x1c]
    adds r12, r12, #0x800
    adc r3, r9, #0
    mov r9, r12, lsr #0xc
    orr r9, r9, r3, lsl #20
    add r9, r8, r9
    ldrsh r1, [r4, #0x94]
    ldr r2, [sp, #0x1c]
    mov r0, r10
    mov r3, r9
    add r5, r5, #0x8000
    bl _ZN9CUtilGame13isUnitNearPosEill
    cmp r0, #0
    bne L_4940
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L_4A08
    ldr r0, [sp, #0xc]
    mov r1, r4
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    bne L_4A08
    ldr r1, [sp, #0x14]
    mov r0, r10
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    beq L_4A08
    ldr r1, [r4, #0x84]
    mov r0, r4
    str r7, [r1]
    bl _Z16GetUnitPitchSideP4Unit
    mov r2, #0x4000
    mov r1, r0
    mov r0, r10
    rsb r2, r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [r4, #0x84]
    str r0, [r1, #4]
    b L_4A40
L_4A08:
    ldr r0, [sp, #0x1c]
    mov r1, r9
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    beq L_4A34
    ldr r1, [r4, #0x84]
    ldr r0, [sp, #0x1c]
    str r0, [r1]
    ldr r0, [r4, #0x84]
    str r9, [r0, #4]
    b L_4A40
L_4A34:
    ldr r0, [r4, #0x84]
    bl _Z18InvalidateFieldPosPv
    add r6, r6, #1
L_4A40:
    add r11, r11, #1
L_4A44:
    cmp r11, #0xb
    blt L_48C4
    ldr r1, [sp, #0x14]
    mov r0, r10
    mov r5, #2
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    bne L_4A8C
    ldr r0, [sp, #0x14]
    cmp r0, #5
    beq L_4A8C
    ldr r1, =gFieldEnvData
    mov r0, r10
    ldr r2, [r1, #0xd8]
    ldr r1, [sp, #0xc]
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L_4A90
L_4A8C:
    mov r5, #0
L_4A90:
    cmp r6, r5
    bge L_4B00
    add r1, sp, #0x38
    add r4, sp, #0x64
    str r7, [sp, #0x28]
    str r8, [sp, #0x2c]
    str r1, [sp]
    ldr r0, =0x00010010
    ldr r9, [sp, #0xc]
    str r0, [sp, #4]
    add r1, sp, #0x28
    mov r0, r10
    mov r3, r4
    sub r2, r5, r6
    str r9, [sp, #8]
    bl _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
    mov r11, #0
    sub r5, r5, r6
    b L_4AF8
L_4ADC:
    ldr r0, [r4, r11, lsl #2]
    bl _Z7GetUniti
    cmp r0, #0
    beq L_4AF4
    ldr r0, [r0, #0x84]
    bl _Z18InvalidateFieldPosPv
L_4AF4:
    add r11, r11, #1
L_4AF8:
    cmp r11, r5
    blt L_4ADC
L_4B00:
    mov r5, #0
    mov r6, r5
    mov r11, r5
    add r9, sp, #0x30
    b L_4BB8
L_4B14:
    ldr r1, [sp, #0x18]
    mov r0, r10
    mov r2, r11
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L_4BB4
    ldr r0, [r4, #0x84]
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L_4B4C
    mov r0, r4
    mov r1, #0x400
    bl _ZN4Unit16removeFieldFlagsEt
    b L_4BB4
L_4B4C:
    stmia sp, {r6, r9}
    ldr r1, [sp, #0x18]
    mov r0, r10
    str r5, [sp, #8]
    mov r2, r7
    mov r3, r8
    bl _ZN9CUtilGame15calcWallSlotPosEilliP8FieldPosi
    ldr r2, [sp, #0x30]
    ldr r1, [r4, #0x84]
    mov r0, r4
    str r2, [r1]
    ldr r3, [sp, #0x34]
    ldr r2, [r4, #0x84]
    mov r1, #0x400
    str r3, [r2, #4]
    bl _ZN4Unit13addFieldFlagsEt
    ldrsh r1, [r4, #0x94]
    ldr r2, [sp, #0x30]
    ldr r3, [sp, #0x34]
    mov r0, r10
    add r6, r6, #1
    bl _ZN9CUtilGame13isUnitNearPosEill
    cmp r0, #0
    bne L_4B4C
    mov r6, #0
    add r5, r5, #1
L_4BB4:
    add r11, r11, #1
L_4BB8:
    cmp r11, #0xb
    blt L_4B14
    add sp, sp, #0x90
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::calcWallSlotPos(int teamIdx, fx32 ballX, fx32 ballY, int slotIdx, FieldPos *outPos, int sideSign)
{
    if (outPos == NULL) {
        return FALSE;
    }

    int side = getTeamPitchSide(teamIdx);
    Unit *gk = getPkGoalkeeper(teamIdx);
    FieldPos ballPos;
    ballPos.x = ballX;
    ballPos.z = ballY;

    fx32 dist = FX_Mul(calcFieldDistance(&ballPos, gk->fieldPresence), 0x99A);
    u16 angle = CalcAngleBetweenPos(&ballPos, gk->fieldPresence);
    fx32 dx = FX_Mul(dist, FX_CosIdx(angle));
    fx32 dy = FX_Mul(dist, FX_SinIdx(angle));

    int perpLenInt = slotIdx * 2 + 10;
    fx32 perpLen = FX32_CONST(perpLenInt);
    u16 perpAngle = (u16)(0x4000 - angle);
    fx32 perpX = FX_Mul(perpLen, FX_CosIdx(perpAngle));
    fx32 perpY = FX_Mul(perpLen, FX_SinIdx(perpAngle));

    if ((sideSign % 2) != 0) {
        outPos->x = (ballX + dx) - perpX;
        outPos->z = perpY + (ballY + dy);
    } else {
        outPos->x = perpX + (ballX + dx);
        outPos->z = (ballY + dy) - perpY;
    }

    fx32 goalLineY = getGoalLineY(side, 0);
    if (isYCoordAheadOnSide(outPos->z, goalLineY, side)) {
        outPos->z = goalLineY;
    }

    return TRUE;
}
#else
asm BOOL CUtilGame::calcWallSlotPos(int teamIdx, fx32 ballX, fx32 ballY, int slotIdx, FieldPos *outPos, int sideSign)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    ldr r6, [sp, #0x34]
    mov r9, r0
    cmp r6, #0
    mov r4, r1
    mov r8, r2
    mov r7, r3
    addeq sp, sp, #8
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r11, r0
    mov r0, r9
    mov r1, r4
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    mov r4, r0
    add r5, sp, #0
    str r8, [sp]
    str r7, [sp, #4]
    ldr r2, [r4, #0x84]
    mov r0, r9
    mov r1, r5
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldr r2, =0x0000099A
    ldr r1, [r4, #0x84]
    umull r10, r4, r0, r2
    mov r3, r0, asr #0x1f
    mla r4, r3, r2, r4
    adds r2, r10, #0x800
    adc r0, r4, #0
    mov r4, r2, lsr #0xc
    orr r4, r4, r0, lsl #20
    mov r0, r5
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r10, r0
    mov r0, r10, asr #4
    mov r1, r0, lsl #1
    add r0, r1, #1
    mov r2, r0, lsl #1
    ldr r3, =FX_SinCosTable_
    mov r1, r1, lsl #1
    ldr r0, [sp, #0x30]
    ldrsh r2, [r3, r2]
    ldrsh r1, [r3, r1]
    mov r0, r0, lsl #1
    smull r5, r3, r4, r2
    smull r2, r1, r4, r1
    adds r4, r5, #0x800
    adc r3, r3, #0
    adds r2, r2, #0x800
    mov r4, r4, lsr #0xc
    add r0, r0, #0xa
    adc r1, r1, #0
    mov r5, r2, lsr #0xc
    cmp r0, #0
    orr r4, r4, r3, lsl #20
    orr r5, r5, r1, lsl #20
    mov r0, r0, lsl #0xc
    ble L_4CD8
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L_4CE4
L_4CD8:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
L_4CE4:
    bl _ffix
    rsbs r1, r10, #0x4000
    addmi r1, r1, #0x10000
    mov r1, r1, asr #4
    mov r10, r1, lsl #1
    add r1, r10, #1
    mov r3, r1, lsl #1
    ldr r2, =FX_SinCosTable_
    mov r1, r10, lsl #1
    ldrsh r10, [r2, r3]
    ldrsh r3, [r2, r1]
    ldr r2, [sp, #0x38]
    smull r1, lr, r0, r10
    adds r10, r1, #0x800
    smull r12, r3, r0, r3
    mov r1, r2, lsr #0x1f
    adc r0, lr, #0
    adds r12, r12, #0x800
    mov r10, r10, lsr #0xc
    rsb r2, r1, r2, lsl #31
    adc r3, r3, #0
    orr r10, r10, r0, lsl #20
    adds r0, r1, r2, ror #31
    mov r12, r12, lsr #0xc
    add r0, r8, r4
    subne r1, r0, r10
    orr r12, r12, r3, lsl #20
    addne r0, r7, r5
    addne r0, r12, r0
    strne r1, [r6]
    addeq r1, r10, r0
    addeq r0, r7, r5
    streq r1, [r6]
    subeq r0, r0, r12
    str r0, [r6, #4]
    mov r0, r9
    mov r1, r11
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r4, r0
    ldr r1, [r6, #4]
    mov r0, r9
    mov r2, r4
    mov r3, r11
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    strne r4, [r6, #4]
    mov r0, #1
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
