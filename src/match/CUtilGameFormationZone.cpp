// clang-format off
#include <nitro.h>
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CDistanceMap.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "random.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame13isUnitForwardEP4Unit(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame16isUnitMidfielderEP4Unit(void);
void _ZN9CUtilGame22getSignedForwardOffsetEil(void);
void _ZN9CUtilGame20getPossessionTeamIdxEv(void);
void _ZN9CUtilGame15getFieldCenterYEv(void);
void _Z16CalcMidpointFx32ll(void);
void _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl(void);
void _ZN9CUtilGame19placeUnitBehindBallEP4Unitl(void);
void _ZN4Unit12setDirectionEhi(void);
void _ZN12CDistanceMap12refreshCacheEv(void);
void _ZN9CUtilGame21getTeamOffenseFormPosEiP14SFormationSlot(void);
void _ZN9CUtilGame21getTeamDefenseFormPosEiP14SFormationSlot(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame24clearTeamTargetPositionsEi(void);
void _ZN9CUtilGame21rebuildThinkUnitTableEv(void);
void _Z7GetUniti(void);
void _ZN4Unit14clearWaypointsEv(void);
void _ZN9CUtilGame11setUnitStunEP4Unittibi(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN9CUtilGame20getUnitFormationSlotEP4Unit(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _ZN4Unit12isGoalkeeperEv(void);
void _ZN9CUtilGame20calcFormationZonePosEiiP14SFormationSlotiiP8FieldPos(void);
void _ZN9CUtilGame20placeCornerKickTakerEv(void);
void _ZN9CUtilGame21isZoneThrowInOrCornerEi(void);
void _ZN9CUtilGame18placeSetPieceTakerEi(void);
void _ZN9CUtilGame19shiftTeamForThrowInEi(void);
void _ZN9CUtilGame17placeThrowInTakerEv(void);
void _ZN9CUtilGame26shiftPossessionTeamForwardEi(void);
void _ZN9CUtilGame26placeNearestUnitBehindBallEil(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame26clampPosOutsidePenaltyAreaEiP18SUnitFieldPresenceP8FieldPos(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _ZN9CUtilGame25findNearestTeamOutfielderEill(void);
void _ZN9CUtilGame25pushUnitsOutOfPenaltyAreaEii(void);
void _ZN9CUtilGame18setupSetPieceUnitsEi(void);
void _ZN9CUtilGame20setupPkTeamPositionsEi(void);
void _ZN6Random5RandAEm(void);
void _fflt(void);
void _fadd(void);
void _fsub(void);
void _ffix(void);
void _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
}
#endif

void CUtilGame::placeUnitBehindBall(Unit *unit, fx32 yOffset)
{
    fx32 ballX = gBall.pos.x;
    fx32 ballY = gBall.pos.y;
    if (unit == NULL) {
        return;
    }
    unit->fieldPresence->pos.x = ballX;
    unit->fieldPresence->pos.y = ballY + getSignedForwardOffset(GetUnitPitchSide(unit), yOffset);
}

#pragma opt_propagation off
Unit *CUtilGame::placeNearestUnitBehindBall(int teamIdx, fx32 yOffset)
{
    fx32 ballX = gBall.pos.x;
    fx32 ballY = gBall.pos.y;
    Unit *unit = findNearestUnitMatching(ballX, ballY, 0, -1, teamIdx, NULL, NULL);
    if (unit == NULL) {
        return NULL;
    }
    placeUnitBehindBall(unit, yOffset);
    return unit;
}

Unit *CUtilGame::placeCornerKickTaker(void)
{
    fx32 yOffset = 0;
    Unit *unit = placeNearestUnitBehindBall(getPossessionTeamIdx(), yOffset);
    if (unit != NULL) {
        this->pkRoundTimer = unit->companionIdx;
        if (unit->fieldPresence->pos.x < gFieldEnvData.fieldOrigin[0]) {
            unit->setDirection(2, TRUE);
        } else {
            unit->setDirection(6, TRUE);
        }
        unit->fieldPresence->dispDirection = unit->fieldPresence->direction;
    }
    gLogicThink.distanceMap->refreshCache();
    return unit;
}

Unit *CUtilGame::placeSetPieceTaker(int zoneIdx)
{
    fx32 ballX = gBall.pos.x;
    fx32 ballY = gBall.pos.y;
    fx32 zero = 0;
    Unit *unit = findNearestTeamOutfielder(getPossessionTeamIdx(), ballX, ballY);
    placeUnitBehindBall(unit, zero - 0x1000);
    if (unit == NULL) {
        return (Unit *)zero;
    }
    this->setPieceUnitIdx = (s8)unit->companionIdx;
    if (isZoneFreeKickOrGoalKick(zoneIdx)) {
        pushUnitsOutOfPenaltyArea(GetOpponentTeamIdx(unit), unit->companionIdx);
    }
    return unit;
}
#pragma opt_propagation reset

void CUtilGame::shiftPossessionTeamForward(int teamIdx)
{
    if (teamIdx == getPossessionTeamIdx()) {
        shiftTeamTowardBallY(teamIdx);
    }
}

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
void CUtilGame::shiftTeamTowardBallY(int teamIdx)
{
    fx32 ballY = gBall.pos.y;
    int side = getTeamPitchSide(teamIdx);
    fx32 goalLineY = getGoalLineY(side, 0);

    for (int i = 0; i < 11; i++) {
        Unit *unit = getThinkTeamUnit(teamIdx, i);
        if (unit == NULL) {
            continue;
        }
        fx32 diff = ballY - unit->fieldPresence->pos.y;
        BOOL isNeg = (diff < 0);
        if (diff < 0) {
            diff = -diff;
        }

        if (isUnitForward(unit)) {
            if (!isYCoordAheadOnSide(unit->fieldPresence->pos.y, ballY, side)) {
                diff = (diff >> 2) * 3;
            } else {
                diff = 0;
            }
        } else if (isUnitMidfielder(unit)) {
            if (!isYCoordAheadOnSide(unit->fieldPresence->pos.y, ballY, side)) {
                diff = diff >> 2;
            } else {
                diff = diff >> 3;
            }
        } else {
            diff = 0;
        }

        if (!isNeg) {
            unit->fieldPresence->pos.y += diff;
        } else {
            unit->fieldPresence->pos.y += -diff;
        }

        if (isYCoordAheadOnSide(unit->fieldPresence->pos.y, goalLineY, side)) {
            unit->fieldPresence->pos.y = goalLineY + getSignedForwardOffset(side, 0x10000);
        }
    }
}
#pragma opt_common_subs reset
#pragma optimization_level reset
#else
asm void CUtilGame::shiftTeamTowardBallY(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r2, =gBall
    mov r10, r0
    str r1, [sp]
    ldr r5, [r2, #4]
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r7, r0
    mov r6, #0
    mov r0, r10
    mov r1, r7
    mov r2, r6
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r11, r0
    b L_3184
L_3064:
    ldr r1, [sp]
    mov r0, r10
    mov r2, r6
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L_3180
    ldr r0, [r4, #0x84]
    mov r1, r4
    ldr r0, [r0, #4]
    subs r8, r5, r0
    movmi r9, #1
    movpl r9, #0
    cmp r8, #0
    mov r0, r10
    rsblt r8, r8, #0
    bl _ZN9CUtilGame13isUnitForwardEP4Unit
    cmp r0, #0
    beq L_30D8
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldr r1, [r1, #4]
    mov r2, r5
    mov r3, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    moveq r0, r8, asr #2
    addeq r8, r0, r0, lsl #1
    movne r8, #0
    b L_3118
L_30D8:
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame16isUnitMidfielderEP4Unit
    cmp r0, #0
    beq L_3114
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldr r1, [r1, #4]
    mov r2, r5
    mov r3, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    moveq r8, r8, asr #2
    movne r8, r8, asr #3
    b L_3118
L_3114:
    mov r8, #0
L_3118:
    cmp r9, #0
    ldreq r1, [r4, #0x84]
    ldreq r0, [r1, #4]
    addeq r0, r0, r8
    streq r0, [r1, #4]
    beq L_3144
    ldr r2, [r4, #0x84]
    rsb r0, r8, #0
    ldr r1, [r2, #4]
    add r0, r1, r0
    str r0, [r2, #4]
L_3144:
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldr r1, [r1, #4]
    mov r2, r11
    mov r3, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq L_3180
    mov r0, r10
    mov r1, r7
    mov r2, #0x10000
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    ldr r1, [r4, #0x84]
    add r0, r11, r0
    str r0, [r1, #4]
L_3180:
    add r6, r6, #1
L_3184:
    cmp r6, #0xb
    blt L_3064
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
void CUtilGame::shiftTeamForThrowIn(int teamIdx)
{
    fx32 targetY = gBall.pos.y;
    int side = getTeamPitchSide(teamIdx);
    fx32 goalLineY = getGoalLineY(side, 0);

    if (teamIdx != getPossessionTeamIdx()) {
        if (isYCoordAheadOnSide(targetY, getFieldCenterY(), side)) {
            targetY = CalcMidpointFx32(gBall.pos.y, goalLineY);
        }
    }

    for (int i = 0; i < 11; i++) {
        Unit *unit = getThinkTeamUnit(teamIdx, i);
        if (unit == NULL) {
            continue;
        }
        fx32 diff = targetY - unit->fieldPresence->pos.y;
        BOOL isNeg = (diff < 0);
        if (diff < 0) {
            diff = -diff;
        }

        if (isUnitForward(unit)) {
            if (!isYCoordAheadOnSide(unit->fieldPresence->pos.y, targetY, side)) {
                diff = (diff >> 2) * 3;
            } else {
                diff = 0;
            }
        } else if (isUnitMidfielder(unit)) {
            if (!isYCoordAheadOnSide(unit->fieldPresence->pos.y, targetY, side)) {
                diff = diff >> 2;
            } else {
                diff = diff >> 3;
            }
        } else {
            diff = 0;
        }

        if (!isNeg) {
            unit->fieldPresence->pos.y += diff;
        } else {
            unit->fieldPresence->pos.y += -diff;
        }

        if (isYCoordAheadOnSide(unit->fieldPresence->pos.y, goalLineY, side)) {
            unit->fieldPresence->pos.y = goalLineY + getSignedForwardOffset(side, 0x10000);
        }
    }
}
#pragma opt_common_subs reset
#pragma optimization_level reset
#else
asm void CUtilGame::shiftTeamForThrowIn(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r4, =gBall
    mov r10, r0
    str r1, [sp]
    ldr r5, [r4, #4]
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r7, r0
    mov r0, r10
    mov r1, r7
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r11, r0
    mov r0, r10
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    ldr r1, [sp]
    cmp r1, r0
    beq L_320C
    mov r0, r10
    bl _ZN9CUtilGame15getFieldCenterYEv
    mov r2, r0
    mov r0, r10
    mov r1, r5
    mov r3, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq L_320C
    ldr r0, [r4, #4]
    mov r1, r11
    bl _Z16CalcMidpointFx32ll
    mov r5, r0
L_320C:
    mov r6, #0
    b L_3334
L_3214:
    ldr r1, [sp]
    mov r0, r10
    mov r2, r6
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L_3330
    ldr r0, [r4, #0x84]
    mov r1, r4
    ldr r0, [r0, #4]
    subs r8, r5, r0
    movmi r9, #1
    movpl r9, #0
    cmp r8, #0
    mov r0, r10
    rsblt r8, r8, #0
    bl _ZN9CUtilGame13isUnitForwardEP4Unit
    cmp r0, #0
    beq L_3288
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldr r1, [r1, #4]
    mov r2, r5
    mov r3, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    moveq r0, r8, asr #2
    addeq r8, r0, r0, lsl #1
    movne r8, #0
    b L_32C8
L_3288:
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame16isUnitMidfielderEP4Unit
    cmp r0, #0
    beq L_32C4
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldr r1, [r1, #4]
    mov r2, r5
    mov r3, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    moveq r8, r8, asr #2
    movne r8, r8, asr #3
    b L_32C8
L_32C4:
    mov r8, #0
L_32C8:
    cmp r9, #0
    ldreq r1, [r4, #0x84]
    ldreq r0, [r1, #4]
    addeq r0, r0, r8
    streq r0, [r1, #4]
    beq L_32F4
    ldr r2, [r4, #0x84]
    rsb r0, r8, #0
    ldr r1, [r2, #4]
    add r0, r1, r0
    str r0, [r2, #4]
L_32F4:
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldr r1, [r1, #4]
    mov r2, r11
    mov r3, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq L_3330
    mov r0, r10
    mov r1, r7
    mov r2, #0x10000
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    ldr r1, [r4, #0x84]
    add r0, r11, r0
    str r0, [r1, #4]
L_3330:
    add r6, r6, #1
L_3334:
    cmp r6, #0xb
    blt L_3214
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
#pragma opt_propagation off
Unit *CUtilGame::placeThrowInTaker(void)
{
    int zero = 0;
    fx32 ballX = gBall.pos.x;
    fx32 ballY = gBall.pos.y;
    int possTeam = getPossessionTeamIdx();
    int skipIdx = zero - 1;
    Unit *unit = findNearestUnitMatching(ballX, ballY, 0x10, skipIdx, possTeam, NULL, NULL);
    if (unit == NULL) {
        unit = findNearestUnitMatching(ballX, ballY, zero, skipIdx, possTeam, NULL, NULL);
    }
    placeUnitBehindBall(unit, 0);
    if (unit != NULL) {
        this->pkRoundTimer = unit->companionIdx;
        u8 dir = 2;
        if (unit->fieldPresence->pos.x >= gFieldEnvData.fieldOrigin[0]) {
            dir = 6;
        }
        unit->setDirection(dir, TRUE);
        unit->fieldPresence->dispDirection = dir;
    }
    gLogicThink.distanceMap->refreshCache();
    return unit;
}
#pragma opt_propagation reset
#else
asm Unit *CUtilGame::placeThrowInTaker(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x10
    ldr r1, =gBall
    mov r8, #0
    ldmia r1, {r9, r10}
    mov r5, r0
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r7, r0
    sub r6, r8, #1
    stmia sp, {r6, r7, r8}
    mov r0, r5
    mov r1, r9
    mov r2, r10
    mov r3, #0x10
    str r8, [sp, #0xc]
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    movs r4, r0
    bne L_33AC
    stmia sp, {r6, r7, r8}
    mov r0, r5
    mov r1, r9
    mov r2, r10
    mov r3, r8
    str r8, [sp, #0xc]
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    mov r4, r0
L_33AC:
    mov r0, r5
    mov r1, r4
    mov r2, #0
    bl _ZN9CUtilGame19placeUnitBehindBallEP4Unitl
    cmp r4, #0
    beq L_3400
    ldrsh r1, [r4, #0x94]
    ldr r0, =gFieldEnvData
    mov r2, #1
    str r1, [r5, #0x5c4]
    ldr r1, [r4, #0x84]
    ldr r0, [r0, #0xd4]
    ldr r1, [r1]
    mov r5, #2
    cmp r1, r0
    movge r5, #6
    mov r0, r4
    mov r1, r5
    bl _ZN4Unit12setDirectionEhi
    ldr r0, [r4, #0x84]
    strb r5, [r0, #0x1b]
L_3400:
    ldr r0, =gLogicThink
    ldr r0, [r0, #0x860]
    bl _ZN12CDistanceMap12refreshCacheEv
    mov r0, r4
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::calcFormationZonePos(int zoneIdx, int sideIdx, SFormationSlot *slot, int teamIdx, BOOL isGk, FieldPos *outPos)
{
    fx32 ballX = gBall.pos.x;
    fx32 *srcPos = NULL;
    BOOL isPoss = (teamIdx == getPossessionTeamIdx());

    switch (zoneIdx) {
    case 1:
        if (isPoss) {
            srcPos = &slot->posX;
        } else {
            srcPos = slot->kickoffDefensePos;
        }
        break;
    case 7:
        if (isPoss) {
            if ((sideIdx == 0 && ballX < gFieldEnvData.fieldOrigin[0]) ||
                (sideIdx != 0 && ballX >= gFieldEnvData.fieldOrigin[0])) {
                srcPos = slot->cornerOffenseLeft;
            } else {
                srcPos = slot->cornerOffenseRight;
            }
        } else {
            if ((sideIdx == 0 && ballX < gFieldEnvData.fieldOrigin[0]) ||
                (sideIdx != 0 && ballX >= gFieldEnvData.fieldOrigin[0])) {
                srcPos = slot->cornerDefenseLeft;
            } else {
                srcPos = slot->cornerDefenseRight;
            }
        }
        break;
    case 6:
        srcPos = isPoss ? getTeamOffenseFormPos(teamIdx, slot) : getTeamDefenseFormPos(teamIdx, slot);
        if (isGk && isPoss) {
            srcPos = &gBall.pos.x;
        }
        break;
    case 5:
        if (isPoss) {
            srcPos = getTeamOffenseFormPos(teamIdx, slot);
        } else {
            srcPos = getTeamDefenseFormPos(teamIdx, slot);
        }
        break;
    case 2:
    case 3:
        if (isPoss) {
            srcPos = getTeamOffenseFormPos(teamIdx, slot);
        } else {
            srcPos = getTeamDefenseFormPos(teamIdx, slot);
        }
        break;
    case 4:
    case 8:
        srcPos = isPoss ? slot->pkOffensePos : slot->pkDefensePos;
        break;
    }

    if (srcPos == NULL) {
        return FALSE;
    }
    outPos->x = srcPos[0];
    outPos->z = srcPos[1];
    return TRUE;
}
#else
asm BOOL CUtilGame::calcFormationZonePos(int zoneIdx, int sideIdx, SFormationSlot *slot, int teamIdx, BOOL isGk, FieldPos *outPos)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r4, =gBall
    ldr r7, [sp, #0x28]
    str r1, [sp]
    mov r10, r0
    mov r9, r2
    mov r8, r3
    ldr r11, [sp, #0x30]
    ldr r4, [r4]
    mov r5, #0
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    cmp r7, r0
    mov r6, #1
    ldr r0, [sp]
    movne r6, r5
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b L_35B0
    b L_35B0
    b L_3490
    b L_3588
    b L_3588
    b L_35A4
    b L_3560
    b L_3528
    b L_34A0
    b L_35A4
L_3490:
    cmp r6, #0
    addne r5, r8, #8
    addeq r5, r8, #0x10
    b L_35B0
L_34A0:
    cmp r6, #0
    beq L_34E8
    cmp r9, #0
    bne L_34C0
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd4]
    cmp r4, r0
    blt L_34D8
L_34C0:
    cmp r9, #0
    beq L_34E0
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd4]
    cmp r4, r0
    blt L_34E0
L_34D8:
    add r5, r8, #0x28
    b L_35B0
L_34E0:
    add r5, r8, #0x30
    b L_35B0
L_34E8:
    cmp r9, #0
    bne L_3500
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd4]
    cmp r4, r0
    blt L_3518
L_3500:
    cmp r9, #0
    beq L_3520
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd4]
    cmp r4, r0
    blt L_3520
L_3518:
    add r5, r8, #0x38
    b L_35B0
L_3520:
    add r5, r8, #0x40
    b L_35B0
L_3528:
    cmp r6, #0
    mov r0, r10
    mov r1, r7
    mov r2, r8
    beq L_3544
    bl _ZN9CUtilGame21getTeamOffenseFormPosEiP14SFormationSlot
    b L_3548
L_3544:
    bl _ZN9CUtilGame21getTeamDefenseFormPosEiP14SFormationSlot
L_3548:
    mov r5, r0
    ldrb r0, [sp, #0x2c]
    cmp r0, #0
    cmpne r6, #0
    ldrne r5, =gBall
    b L_35B0
L_3560:
    cmp r6, #0
    mov r0, r10
    mov r1, r7
    mov r2, r8
    beq L_357C
L_3574:
    bl _ZN9CUtilGame21getTeamOffenseFormPosEiP14SFormationSlot
    b L_3580
L_357C:
    bl _ZN9CUtilGame21getTeamDefenseFormPosEiP14SFormationSlot
L_3580:
    mov r5, r0
    b L_35B0
L_3588:
    cmp r6, #0
    mov r0, r10
    mov r1, r7
    mov r2, r8
    beq L_35A0
    b L_3574
L_35A0:
    b L_357C
L_35A4:
    add r5, r8, #0x48
    cmp r6, #0
    addeq r5, r8, #0x50
L_35B0:
    cmp r5, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [r5]
    mov r0, #1
    str r1, [r11]
    ldr r1, [r5, #4]
    str r1, [r11, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
#pragma optimization_level 2
void CUtilGame::refreshTeamFormationSlots(int teamIdx)
{
    int zoneIdx = getBallZoneIdx();
    if (!gLogicThink.formationReadyFlag) {
        return;
    }
    if (getBallZoneIdx() == 0) {
        return;
    }

    clearTeamTargetPositions(teamIdx);
    rebuildThinkUnitTable();
    u8 faceDir = (getTeamPitchSide(teamIdx) != 0) ? 4 : 0;

    for (int i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit == NULL) {
            continue;
        }
        unit->thinkState->moveSpeed = 0;
        unit->thinkState->displaySpeed = 0;
        unit->thinkState->accelSpeed = 0;
        unit->clearWaypoints();
        setUnitStun(unit, 0, FALSE, false, TRUE);
        unit->fieldPresence->state = 0;
        unit->fieldPresence->stateTimer = 0;
        unit->fieldPresence->stateTime = 0;

        if (teamIdx != unit->getTeamIdx()) {
            continue;
        }
        getPossessionTeamIdx();
        unit->getTeamIdx();
        unit->fieldPresence->motionNo = 1;
        g3DFieldSprite->setUnitMotion(unit, 0, faceDir, true);
        if (!unit->isOnField()) {
            continue;
        }

        fx32 ux = unit->fieldPresence->pos.x;
        fx32 uy = unit->fieldPresence->pos.y;
        SFormationSlot *slot = getUnitFormationSlot(unit);
        int unitSide = GetUnitPitchSide(unit);
        int unitTeam = unit->getTeamIdx();
        BOOL isGk = unit->isGoalkeeper();
        FieldPos zonePos;
        if (calcFormationZonePos(zoneIdx, unitSide, slot, unitTeam, isGk, &zonePos)) {
            ux = zonePos.x;
            uy = zonePos.z;
        } else {
            if (ux < gFieldBounds.x0) {
                ux = gFieldBounds.x0;
            } else if (ux > gFieldBounds.x1) {
                ux = gFieldBounds.x1;
            }
            if (uy < gFieldBounds.z0) {
                uy = gFieldBounds.z0;
            } else if (uy > gFieldBounds.z1) {
                uy = gFieldBounds.z1;
            }
        }
        unit->fieldPresence->pos.x = ux;
        unit->fieldPresence->pos.y = uy;
        unit->fieldPresence->dispDirection = unit->fieldPresence->direction;
        DC_FlushRange(unit, sizeof(Unit));
    }

    CDistanceMap *distMap = gLogicThink.distanceMap;
    distMap->refreshCache();

    if (teamIdx == getPossessionTeamIdx()) {
        this->pkRoundTimer = 0;
        if (zoneIdx == 7) {
            placeCornerKickTaker();
        } else if (isZoneThrowInOrCorner(zoneIdx) || zoneIdx == 4) {
            placeSetPieceTaker(zoneIdx);
        } else if (zoneIdx == 5) {
            shiftTeamForThrowIn(teamIdx);
            placeThrowInTaker();
        } else if (zoneIdx == 6) {
            shiftPossessionTeamForward(teamIdx);
            Unit *taker = placeNearestUnitBehindBall(getPossessionTeamIdx(), -0x1000);
            if (taker != NULL) {
                int takerTeam = taker->getTeamIdx();
                int takerSide = GetUnitPitchSide(taker);
                for (int i = 0; i < 22; i++) {
                    Unit *u = getThinkUnitBySlot(i);
                    if (u == NULL || takerTeam != u->getTeamIdx() || u == taker || u->isGoalkeeper()) {
                        continue;
                    }
                    FieldPos clampedPos;
                    if (clampPosOutsidePenaltyArea(takerSide, u->fieldPresence, &clampedPos)) {
                        u->fieldPresence->pos.x = clampedPos.x;
                        u->fieldPresence->pos.y = clampedPos.z;
                    }
                }
            }
        } else {
            placeNearestUnitBehindBall(getPossessionTeamIdx(), -0x1000);
        }
    } else {
        Unit *oppTaker = findNearestTeamOutfielder(GetOpponentTeamIdxByIdx(teamIdx), gBall.pos.x, gBall.pos.y);
        if (zoneIdx == 4) {
            pushUnitsOutOfPenaltyArea(teamIdx, (oppTaker != NULL) ? oppTaker->companionIdx : -1);
        } else if (isZoneThrowInOrCorner(zoneIdx)) {
            setupSetPieceUnits(zoneIdx);
        } else if (zoneIdx == 5) {
            shiftTeamForThrowIn(teamIdx);
            setupSetPieceUnits(zoneIdx);
        }
    }

    if (zoneIdx == 8) {
        setupPkTeamPositions(teamIdx);
    }

    distMap->refreshCache();
    if (zoneIdx == 8) {
        return;
    }

    if (zoneIdx != 7 && zoneIdx != 8 && zoneIdx != 1 && zoneIdx != 4) {
        Unit *taker = placeNearestUnitBehindBall(getPossessionTeamIdx(), -0x1000);
        for (int i = 0; i < 22; i++) {
            Unit *u = getThinkUnitBySlot(i);
            if (u == NULL || taker == u) {
                continue;
            }
            int randOff = -((int)Random::RandA(0x30) + 0x10);
            fx32 offsideY = getUnitOffsideLineY(u, FX32_CONST(randOff), TRUE, TRUE);
            if (!isPosAheadOfUnit(u, offsideY)) {
                u->fieldPresence->pos.y = offsideY;
            }
        }
    }

    distMap->refreshCache();
}
#pragma optimization_level reset
#else
asm void CUtilGame::refreshTeamFormationSlots(int teamIdx)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x34
    mov r10, r0
    str r1, [sp, #0xc]
    mov r8, #0
    bl _ZN9CUtilGame14getBallZoneIdxEv
    ldr r1, =gLogicThink
    mov r9, r0
    ldrb r0, [r1, #0x88c]
    cmp r0, #0
    addeq sp, sp, #0x34
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    addeq sp, sp, #0x34
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0xc]
    mov r0, r10
    ldr r11, =gFieldBounds
    bl _ZN9CUtilGame24clearTeamTargetPositionsEi
    mov r0, r10
    bl _ZN9CUtilGame21rebuildThinkUnitTableEv
    ldr r1, [sp, #0xc]
    mov r0, r10
    bl _ZN9CUtilGame16getTeamPitchSideEi
    cmp r0, #0
    movne r0, #4
    strne r0, [sp, #0x18]
    streq r8, [sp, #0x18]
    mov r7, #0
    b L_37F0
L_365C:
    mov r0, r7
    bl _Z7GetUniti
    movs r4, r0
    beq L_37EC
    ldr r1, [r4, #0x88]
    str r8, [r1, #0x10]
    ldr r1, [r4, #0x88]
    str r8, [r1, #0x14]
    ldr r1, [r4, #0x88]
    str r8, [r1, #0x18]
    bl _ZN4Unit14clearWaypointsEv
    str r8, [sp]
    mov r0, #1
    str r0, [sp, #4]
    mov r0, r10
    mov r1, r4
    mov r2, r8
    mov r3, r8
    bl _ZN9CUtilGame11setUnitStunEP4Unittibi
    ldr r1, [r4, #0x84]
    mov r0, r4
    strb r8, [r1, #0x1c]
    strh r8, [r1, #0x12]
    strh r8, [r1, #0x14]
    bl _ZN4Unit10getTeamIdxEv
    ldr r1, [sp, #0xc]
    cmp r1, r0
    bne L_37EC
    mov r0, r10
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    ldr r2, [r4, #0x84]
    mov r0, #1
    strb r0, [r2, #0x1d]
    str r0, [sp]
    ldr r0, =g3DFieldSprite
    ldr r3, [sp, #0x18]
    ldr r0, [r0]
    mov r1, r4
    mov r2, r8
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
    mov r0, r4
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq L_37EC
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldmia r1, {r5, r6}
    mov r1, r4
    bl _ZN9CUtilGame20getUnitFormationSlotEP4Unit
    str r0, [sp, #0x20]
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    str r0, [sp, #0x14]
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    str r0, [sp, #0x10]
    mov r0, r4
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    mov r1, #1
    ldr r0, [sp, #0x10]
    moveq r1, r8
    stmia sp, {r0, r1}
    add r0, sp, #0x2c
    str r0, [sp, #8]
    ldr r2, [sp, #0x14]
    ldr r3, [sp, #0x20]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame20calcFormationZonePosEiiP14SFormationSlotiiP8FieldPos
    cmp r0, #0
    ldrne r5, [sp, #0x2c]
    ldrne r6, [sp, #0x30]
    bne L_37C4
    ldr r0, [r11]
    cmp r5, r0
    movlt r5, r0
    blt L_37A8
    ldr r0, [r11, #8]
    cmp r5, r0
    movgt r5, r0
L_37A8:
    ldr r0, [r11, #4]
    cmp r6, r0
    movlt r6, r0
    blt L_37C4
    ldr r0, [r11, #0xc]
    cmp r6, r0
    movgt r6, r0
L_37C4:
    ldr r1, [r4, #0x84]
    mov r0, r4
    str r5, [r1]
    ldr r2, [r4, #0x84]
    mov r1, #0x98
    str r6, [r2, #4]
    ldr r3, [r4, #0x84]
    ldrb r2, [r3, #0x1a]
    strb r2, [r3, #0x1b]
    bl DC_FlushRange
L_37EC:
    add r7, r7, #1
L_37F0:
    cmp r7, #0x20
    blt L_365C
    ldr r0, =gLogicThink
    ldr r0, [r0, #0x860]
    str r0, [sp, #0x1c]
    bl _ZN12CDistanceMap12refreshCacheEv
    mov r0, r10
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    ldr r1, [sp, #0xc]
    cmp r1, r0
    bne L_3960
    str r8, [r10, #0x5c4]
    cmp r9, #7
    mov r0, r10
    bne L_3834
    bl _ZN9CUtilGame20placeCornerKickTakerEv
    b L_39D8
L_3834:
    mov r1, r9
    bl _ZN9CUtilGame21isZoneThrowInOrCornerEi
    cmp r0, #0
    bne L_384C
    cmp r9, #4
    bne L_385C
L_384C:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame18placeSetPieceTakerEi
    b L_39D8
L_385C:
    cmp r9, #5
    bne L_387C
    ldr r1, [sp, #0xc]
    mov r0, r10
    bl _ZN9CUtilGame19shiftTeamForThrowInEi
    mov r0, r10
    bl _ZN9CUtilGame17placeThrowInTakerEv
    b L_39D8
L_387C:
    cmp r9, #6
    mov r0, r10
    bne L_3944
    ldr r1, [sp, #0xc]
    bl _ZN9CUtilGame26shiftPossessionTeamForwardEi
    mov r0, r10
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r2, #0x1000
    mov r1, r0
    mov r0, r10
    rsb r2, r2, #0
    bl _ZN9CUtilGame26placeNearestUnitBehindBallEil
    movs r5, r0
    beq L_39D8
    bl _ZN4Unit10getTeamIdxEv
    mov r6, r0
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r7, r0
    mov r8, #0
    add r11, sp, #0x24
    b L_3938
L_38D4:
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r4, r0
    beq L_3934
    bl _ZN4Unit10getTeamIdxEv
    cmp r6, r0
    bne L_3934
    cmp r4, r5
    beq L_3934
    mov r0, r4
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    bne L_3934
    ldr r2, [r4, #0x84]
    mov r0, r10
    mov r1, r7
    mov r3, r11
    bl _ZN9CUtilGame26clampPosOutsidePenaltyAreaEiP18SUnitFieldPresenceP8FieldPos
    cmp r0, #0
    ldrne r2, [sp, #0x28]
    ldrne r1, [sp, #0x24]
    ldrne r0, [r4, #0x84]
    stmneia r0, {r1, r2}
L_3934:
    add r8, r8, #1
L_3938:
    cmp r8, #0x16
    blt L_38D4
    b L_39D8
L_3944:
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r2, #0x1000
    mov r1, r0
    mov r0, r10
    rsb r2, r2, #0
    bl _ZN9CUtilGame26placeNearestUnitBehindBallEil
    b L_39D8
L_3960:
    mov r0, r1
    bl _Z23GetOpponentTeamIdxByIdxi
    ldr r3, =gBall
    mov r1, r0
    mov r0, r10
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame25findNearestTeamOutfielderEill
    cmp r9, #4
    bne L_39A0
    cmp r0, #0
    ldrnesh r2, [r0, #0x94]
    ldr r1, [sp, #0xc]
    mov r0, r10
    mvneq r2, #0
    bl _ZN9CUtilGame25pushUnitsOutOfPenaltyAreaEii
    b L_39D8
L_39A0:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame21isZoneThrowInOrCornerEi
    cmp r0, #0
    beq L_39B8
    b L_39CC
L_39B8:
    cmp r9, #5
    bne L_39D8
    ldr r1, [sp, #0xc]
    mov r0, r10
    bl _ZN9CUtilGame19shiftTeamForThrowInEi
L_39CC:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame18setupSetPieceUnitsEi
L_39D8:
    cmp r9, #8
    bne L_39EC
    ldr r1, [sp, #0xc]
    mov r0, r10
    bl _ZN9CUtilGame20setupPkTeamPositionsEi
L_39EC:
    ldr r0, [sp, #0x1c]
    bl _ZN12CDistanceMap12refreshCacheEv
    cmp r9, #8
    addeq sp, sp, #0x34
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r9, #7
    cmpne r9, #8
    cmpne r9, #1
    cmpne r9, #4
    beq L_3AE8
    mov r0, r10
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r2, #0x1000
    mov r1, r0
    mov r0, r10
    rsb r2, r2, #0
    bl _ZN9CUtilGame26placeNearestUnitBehindBallEil
    mov r11, #0x3f000000
    mov r9, r0
    mov r7, #0
    mov r8, #0x30
    mov r6, r11
    b L_3AE0
L_3A48:
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r4, r0
    cmpne r9, r4
    beq L_3ADC
    mov r0, r8
    bl _ZN6Random5RandAEm
    add r0, r0, #0x10
    rsb r0, r0, #0
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble L_3A90
    bl _fflt
    mov r1, r0
    mov r0, r6
    bl _fadd
    b L_3A9C
L_3A90:
    bl _fflt
    mov r1, r11
    bl _fsub
L_3A9C:
    bl _ffix
    mov r2, r0
    mov r0, #1
    str r0, [sp]
    mov r0, r10
    mov r1, r4
    mov r3, #1
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r5, r0
    mov r0, r10
    mov r1, r4
    mov r2, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    ldreq r0, [r4, #0x84]
    streq r5, [r0, #4]
L_3ADC:
    add r7, r7, #1
L_3AE0:
    cmp r7, #0x16
    blt L_3A48
L_3AE8:
    ldr r0, [sp, #0x1c]
    bl _ZN12CDistanceMap12refreshCacheEv
    add sp, sp, #0x34
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
