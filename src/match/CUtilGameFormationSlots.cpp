// clang-format off
#include <nitro.h>
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CDistanceMap.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "random.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN4Unit9isOnFieldEv(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN12CDistanceMap17approxDistanceAbsEll(void);
void _Z14GetUserTeamIdxv(void);
void _ZN9CUtilGame22isValidSetPieceUnitPosEP4UnitlliPlS2_(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame19getTeamOffsideLineYEilii(void);
void _ZN9CUtilGame20getPossessionTeamIdxEv(void);
void _ZN9CUtilGame21isZoneThrowInOrCornerEi(void);
void _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi(void);
void _ZN9CUtilGame25findNearestTeamOutfielderEill(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN4Unit14isFieldFlag400Ev(void);
void _ZN9CUtilGame10isSameUnitEP4UnitS1_(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN6Random5RandAEm(void);
void _fflt(void);
void _fadd(void);
void _fsub(void);
void _ffix(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN9CUtilGame19calcApproxCoordDistEllll(void);
void _Z18IsPosInFieldBoundsll(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _Z19IsTeamCpuControlledi(void);
void _ZN12CDistanceMap12refreshCacheEv(void);
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::calcUnitRepulsionOffset(Unit *unit, int zoneIdx, FieldPos *outOffset)
{
    fx32 totalX = 0;
    fx32 totalY = 0;
    BOOL moved = FALSE;
    CDistanceMap *distMap = gLogicThink.distanceMap;
    fx32 unitX = unit->fieldPresence->pos.x;
    fx32 unitY = unit->fieldPresence->pos.y;

    if (!unit->isOnField()) {
        return FALSE;
    }

    for (int i = 0; i < 22; i++) {
        Unit *other = getThinkUnitBySlot(i);
        if (other == NULL || unit->companionIdx == other->companionIdx) {
            continue;
        }

        fx32 dx = unitX - other->fieldPresence->pos.x;
        fx32 dy = unitY - other->fieldPresence->pos.y;
        fx32 absDy = (dy < 0) ? -dy : dy;
        if (absDy > 0xC000) {
            continue;
        }
        fx32 absDx = (dx < 0) ? -dx : dx;
        if (absDx > 0xC000) {
            continue;
        }

        fx32 dist = distMap->approxDistanceAbs(dx, dy);
        if (dist > 0xC000) {
            continue;
        }

        int angle = FX_Atan2Idx(dy, dx);
        if (dx == 0 && dy == 0 && angle == 0) {
            if (GetUserTeamIdx() == 1) {
                angle = 0x8000;
            }
        }

        fx32 push = 0xC800 - dist;
        fx32 pushX = FX_Mul(push, FX_CosIdx(angle));
        fx32 pushY = FX_Mul(push, FX_SinIdx(angle));
        moved = TRUE;

        if (!isValidSetPieceUnitPos(unit, unitX + pushX, unitY + pushY, zoneIdx, NULL, NULL)) {
            fx32 pushSum = pushX + pushY;
            if (isValidSetPieceUnitPos(unit, unitX + pushSum, unitY, zoneIdx, NULL, NULL)) {
                totalX += pushSum;
            } else if (!isValidSetPieceUnitPos(unit, unitX, unitY + pushSum, zoneIdx, NULL, NULL)) {
                totalY += pushSum;
            }
        } else {
            fx32 otherX = other->fieldPresence->pos.x;
            fx32 otherY = other->fieldPresence->pos.y;
            if (!isValidSetPieceUnitPos(other, otherX - pushX, otherY - pushY, zoneIdx, NULL, NULL)) {
                totalX += pushX * 2;
                totalY += pushY * 2;
            } else {
                totalX += pushX;
                totalY += pushY;
            }
        }
    }

    if (totalX > 0xC000) {
        totalX = 0xC000;
    }
    if (totalY > 0xC000) {
        totalY = 0xC000;
    }
    outOffset->x = totalX;
    outOffset->z = totalY;
    return moved;
}
#else
asm BOOL CUtilGame::calcUnitRepulsionOffset(Unit *unit, int zoneIdx, FieldPos *outOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x28
    mov r4, #0
    str r1, [sp, #0xc]
    ldr r6, [r1, #0x84]
    str r4, [sp, #0x18]
    ldr r1, =gLogicThink
    mov r8, r0
    ldr r1, [r1, #0x860]
    ldr r11, [r6]
    ldr r0, [sp, #0xc]
    ldr r6, [r6, #4]
    mov r7, r2
    str r3, [sp, #0x10]
    mov r5, r4
    str r1, [sp, #0x14]
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    addeq sp, sp, #0x28
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r4, [sp, #0x20]
L_4E0C:
    ldr r1, [sp, #0x20]
    mov r0, r8
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    str r0, [sp, #0x24]
    cmp r0, #0
    ldrne r0, [sp, #0xc]
    ldrnesh r1, [r0, #0x94]
    ldrne r0, [sp, #0x24]
    ldrnesh r0, [r0, #0x94]
    cmpne r1, r0
    beq L_4FEC
    ldr r0, [sp, #0x24]
    ldr r0, [r0, #0x84]
    ldr r1, [r0]
    ldr r0, [r0, #4]
    sub r9, r11, r1
    subs r10, r6, r0
    rsbmi r0, r10, #0
    movpl r0, r10
    cmp r0, #0xc000
    bgt L_4FEC
    rsb r0, r9, #0
    cmp r9, #0
    movge r0, r9
    cmp r0, #0xc000
    bgt L_4FEC
    ldr r0, [sp, #0x14]
    mov r1, r9
    mov r2, r10
    bl _ZN12CDistanceMap17approxDistanceAbsEll
    str r0, [sp, #0x1c]
    cmp r0, #0xc000
    bgt L_4FEC
    mov r0, r10
    mov r1, r9
    bl FX_Atan2Idx
    cmp r9, #0
    mov r9, r0
    cmpeq r10, #0
    cmpeq r9, #0
    bne L_4EBC
    bl _Z14GetUserTeamIdxv
    cmp r0, #1
    moveq r9, #0x8000
L_4EBC:
    str r7, [sp]
    mov r1, #0
    str r1, [sp, #4]
    mov r0, r9, asr #4
    mov r3, r0, lsl #1
    str r1, [sp, #8]
    ldr r1, =FX_SinCosTable_
    ldr r0, [sp, #0x1c]
    add r1, r1, r3, lsl #1
    mov r2, r3, lsl #1
    ldrsh r3, [r1, #2]
    ldr r1, =FX_SinCosTable_
    rsb r0, r0, #0xc800
    ldrsh r2, [r1, r2]
    mov r1, #1
    smull r9, r3, r0, r3
    str r1, [sp, #0x18]
    adds r9, r9, #0x800
    smull r2, r1, r0, r2
    adc r0, r3, #0
    mov r10, r9, lsr #0xc
    adds r2, r2, #0x800
    orr r10, r10, r0, lsl #20
    adc r0, r1, #0
    mov r9, r2, lsr #0xc
    orr r9, r9, r0, lsl #20
    ldr r1, [sp, #0xc]
    mov r0, r8
    add r2, r11, r10
    add r3, r6, r9
    bl _ZN9CUtilGame22isValidSetPieceUnitPosEP4UnitlliPlS2_
    cmp r0, #0
    bne L_4FA4
    str r7, [sp]
    mov r0, #0
    add r9, r10, r9
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldr r1, [sp, #0xc]
    mov r0, r8
    add r2, r11, r9
    mov r3, r6
    bl _ZN9CUtilGame22isValidSetPieceUnitPosEP4UnitlliPlS2_
    cmp r0, #0
    addne r4, r4, r9
    bne L_4FEC
    str r7, [sp]
    mov r0, #0
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldr r1, [sp, #0xc]
    mov r0, r8
    mov r2, r11
    add r3, r6, r9
    bl _ZN9CUtilGame22isValidSetPieceUnitPosEP4UnitlliPlS2_
    cmp r0, #0
    addeq r5, r5, r9
    b L_4FEC
L_4FA4:
    ldr r0, [sp, #0x24]
    ldr r2, [r0, #0x84]
    mov r1, r0
    str r7, [sp]
    mov r0, #0
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldr r3, [r2, #4]
    ldr r12, [r2]
    mov r0, r8
    sub r2, r12, r10
    sub r3, r3, r9
    bl _ZN9CUtilGame22isValidSetPieceUnitPosEP4UnitlliPlS2_
    cmp r0, #0
    addeq r4, r4, r10, lsl #1
    addeq r5, r5, r9, lsl #1
    addne r4, r4, r10
    addne r5, r5, r9
L_4FEC:
    ldr r0, [sp, #0x20]
    add r0, r0, #1
    str r0, [sp, #0x20]
    cmp r0, #0x16
    blt L_4E0C
    ldr r0, [sp, #0x18]
    cmp r4, #0xc000
    movgt r4, #0xc000
    cmp r5, #0xc000
    ldr r1, [sp, #0x10]
    movgt r5, #0xc000
    stmia r1, {r4, r5}
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::finalizeSetPiecePositions(void)
{
    int i;
    s8 zoneIdx = getBallZoneIdx();
    adjustTeamSetPiecePositions(zoneIdx, 0);
    adjustTeamSetPiecePositions(zoneIdx, 1);

    for (i = 0; i < 4; i++) {
        if (!resolveAllUnitOverlaps(zoneIdx)) {
            break;
        }
    }

    assignKickoffTargetPositions(zoneIdx);
    invalidateOffsideLines();
    refreshTeamFormationMetrics();
}

int CUtilGame::getFormationSlotIdx(int teamIdx, int posIdx)
{
    BOOL isSide1 = FALSE;
    int slotIdx = posIdx - 1;
    if (getTeamPitchSide(teamIdx) == 1) {
        isSide1 = TRUE;
    }
    if (isSide1) {
        slotIdx += 11;
    }
    return slotIdx;
}

int CUtilGame::getUnitFormationSlotIdx(Unit *unit)
{
    if (unit == NULL) {
        return 0;
    }
    return getFormationSlotIdx(unit->getTeamIdx(), unit->getPositionIdx(0));
}

SFormationSlot *CUtilGame::getFormationSlot(int teamIdx, int posIdx)
{
    return &gFormationSlots[getFormationSlotIdx(teamIdx, posIdx)];
}

SFormationSlot *CUtilGame::getUnitFormationSlot(Unit *unit)
{
    return &gFormationSlots[getUnitFormationSlotIdx(unit)];
}

#pragma optimization_level 2
void CUtilGame::assignKickoffTargetPositions(int zoneIdx)
{
    if (zoneIdx != 7) {
        return;
    }
    if (gGameData.isWirelessMatch && !gWirelessUtil.isHost) {
        return;
    }

    int i;
    fx32 ballX = gBall.pos.x;
    fx32 ballY = gBall.pos.y;
    for (i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit == NULL) {
            continue;
        }
        fx32 ux = unit->fieldPresence->pos.x;
        fx32 uy = unit->fieldPresence->pos.y;
        fx32 dx = ux - ballX;
        if (dx < 0) {
            dx = -dx;
        }
        if (dx < 0x2000) {
            fx32 dy = uy - ballY;
            if (dy < 0) {
                dy = -dy;
            }
            if (dy < 0x4000) {
                continue;
            }
        }
        setUnitTargetPos(unit, ux, uy);
    }
}
#pragma optimization_level reset

#ifdef NONMATCHING
#pragma optimization_level 2
void CUtilGame::adjustTeamSetPiecePositions(int zoneIdx, int teamIdx)
{
    int oppSide = getTeamPitchSide(GetOpponentTeamIdxByIdx(teamIdx));
    fx32 offsideY = getTeamOffsideLineY(oppSide, -0x5000, TRUE, FALSE);
    int possTeam = getPossessionTeamIdx();
    BOOL skipFlag400 = TRUE;
    if (!isZoneThrowInOrCorner(zoneIdx)) {
        skipFlag400 = FALSE;
    }
    if (zoneIdx == 1) {
        return;
    }
    if (isZoneFreeKickOrGoalKick(zoneIdx)) {
        return;
    }

    fx32 ballX = gBall.pos.x;
    fx32 ballY = gBall.pos.y;
    Unit *taker = findNearestTeamOutfielder(possTeam, ballX, ballY);
    u8 faceDir;
    if (getTeamPitchSide(teamIdx) != 0) {
        faceDir = 4;
    } else {
        faceDir = 0;
    }

    for (int i = 0; i < 11; i++) {
        Unit *unit = getThinkTeamUnit(teamIdx, i);
        if (unit == NULL) {
            continue;
        }
        if (skipFlag400 && unit->isFieldFlag400()) {
            continue;
        }
        fx32 ux = unit->fieldPresence->pos.x;
        fx32 uy = unit->fieldPresence->pos.y;
        if (taker != NULL && isSameUnit(unit, taker)) {
            continue;
        }

        g3DFieldSprite->setUnitMotion(unit, unit->fieldPresence->motionNo, faceDir, true);
        if (isEffectiveGoalkeeper(unit)) {
            continue;
        }
        if (!unit->isAwaySide()) {
            continue;
        }

        int randX = (int)Random::RandA(65) - 32;
        ux += FX32_CONST(randX);
        int randY = (int)Random::RandA(65) - 32;
        uy += FX32_CONST(randY);

        if (possTeam != unit->getTeamIdx()) {
            if (calcApproxCoordDist(ux, uy, ballX, ballY) < 0x42E66) {
                continue;
            }
        }
        if (!IsPosInFieldBounds(ux, uy)) {
            continue;
        }
        if (!isValidSetPieceUnitPos(unit, ux, uy, zoneIdx, NULL, NULL)) {
            continue;
        }
        unit->fieldPresence->pos.x = ux;
        unit->fieldPresence->pos.y = uy;
        if (!isPosAheadOfUnit(unit, offsideY)) {
            unit->fieldPresence->pos.y = offsideY;
        }
    }

    if (IsTeamCpuControlled(teamIdx)) {
        gLogicThink.distanceMap->refreshCache();
    }
}
#pragma optimization_level reset
#else
asm void CUtilGame::adjustTeamSetPiecePositions(int zoneIdx, int teamIdx)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    mov r7, r0
    mov r0, r2
    str r2, [sp, #0xc]
    mov r11, r1
    mov r4, #0
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r1, r0
    mov r0, r7
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r1, r0
    str r4, [sp]
    mov r3, #1
    mov r0, r7
    sub r2, r4, #0x5000
    str r3, [sp, #0x10]
    bl _ZN9CUtilGame19getTeamOffsideLineYEilii
    mov r5, r0
    mov r0, r7
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    str r0, [sp, #0x18]
    mov r0, r7
    mov r1, r11
    bl _ZN9CUtilGame21isZoneThrowInOrCornerEi
    cmp r0, #0
    streq r4, [sp, #0x10]
    cmp r11, #1
    addeq sp, sp, #0x24
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r7
    mov r1, r11
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    addne sp, sp, #0x24
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r2, =gBall
    mov r0, r7
    ldr r1, [r2]
    str r1, [sp, #0x20]
    ldr r1, [r2, #4]
    ldr r2, [sp, #0x20]
    str r1, [sp, #0x1c]
    ldr r1, [sp, #0x18]
    ldr r3, [sp, #0x1c]
    bl _ZN9CUtilGame25findNearestTeamOutfielderEill
    mov r9, r0
    ldr r1, [sp, #0xc]
    mov r0, r7
    bl _ZN9CUtilGame16getTeamPitchSideEi
    cmp r0, #0
    movne r0, #4
    strne r0, [sp, #0x14]
    moveq r0, #0
    streq r0, [sp, #0x14]
    mov r6, #0
    b L_5494
L_52C4:
    ldr r1, [sp, #0xc]
    mov r0, r7
    mov r2, r6
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r8, r0
    beq L_5490
    ldr r1, [sp, #0x10]
    cmp r1, #0
    beq L_52F4
    bl _ZN4Unit14isFieldFlag400Ev
    cmp r0, #0
    bne L_5490
L_52F4:
    cmp r9, #0
    ldr r0, [r8, #0x84]
    ldr r10, [r0]
    ldr r4, [r0, #4]
    beq L_5320
    mov r0, r7
    mov r1, r8
    mov r2, r9
    bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
    cmp r0, #0
    bne L_5490
L_5320:
    ldr r0, [r8, #0x84]
    ldr r3, [sp, #0x14]
    ldrb r2, [r0, #0x1d]
    mov r0, #1
    mov r1, r8
    str r0, [sp]
    ldr r0, =g3DFieldSprite
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
    mov r0, r7
    mov r1, r8
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L_5490
    mov r0, r8
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L_5490
    mov r0, #0x41
    bl _ZN6Random5RandAEm
    sub r0, r0, #0x20
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble L_5394
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L_53A0
L_5394:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
L_53A0:
    bl _ffix
    add r10, r10, r0
    mov r0, #0x41
    bl _ZN6Random5RandAEm
    sub r0, r0, #0x20
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble L_53D4
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L_53E0
L_53D4:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
L_53E0:
    bl _ffix
    add r4, r4, r0
    mov r0, r8
    bl _ZN4Unit10getTeamIdxEv
    ldr r1, [sp, #0x18]
    cmp r1, r0
    beq L_5424
    ldr r0, [sp, #0x1c]
    ldr r3, [sp, #0x20]
    str r0, [sp]
    mov r0, r7
    mov r1, r10
    mov r2, r4
    bl _ZN9CUtilGame19calcApproxCoordDistEllll
    ldr r1, =0x00042E66
    cmp r0, r1
    blt L_5490
L_5424:
    mov r0, r10
    mov r1, r4
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    beq L_5490
    str r11, [sp]
    mov r0, #0
    str r0, [sp, #4]
    str r0, [sp, #8]
    mov r0, r7
    mov r1, r8
    mov r2, r10
    mov r3, r4
    bl _ZN9CUtilGame22isValidSetPieceUnitPosEP4UnitlliPlS2_
    cmp r0, #0
    beq L_5490
    ldr r1, [r8, #0x84]
    mov r0, r7
    str r10, [r1]
    ldr r2, [r8, #0x84]
    mov r1, r8
    str r4, [r2, #4]
    mov r2, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    ldreq r0, [r8, #0x84]
    streq r5, [r0, #4]
L_5490:
    add r6, r6, #1
L_5494:
    cmp r6, #0xb
    blt L_52C4
    ldr r0, [sp, #0xc]
    bl _Z19IsTeamCpuControlledi
    cmp r0, #0
    addeq sp, sp, #0x24
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gLogicThink
    ldr r0, [r0, #0x860]
    bl _ZN12CDistanceMap12refreshCacheEv
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CUtilGame::resolveAllUnitOverlaps(int zoneIdx)
{
    FieldPos offsets[22];
    BOOL anyMoved = FALSE;

    for (int i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit != NULL) {
            anyMoved = (anyMoved | calcUnitRepulsionOffset(unit, zoneIdx, &offsets[i])) != 0;
        }
    }

    if (!anyMoved) {
        return FALSE;
    }

    for (int i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit != NULL) {
            unit->fieldPresence->pos.x += offsets[i].x;
            unit->fieldPresence->pos.y += offsets[i].z;
        }
    }

    gLogicThink.distanceMap->refreshCache();
    return anyMoved;
}
