// clang-format off
#include <nitro.h>
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CDistanceMap.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "GameData.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame20getPossessionTeamIdxEv(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _Z13GetGoalCenteri(void);
void _Z14GetUserTeamIdxv(void);
void _Z7GetUniti(void);
void _ZN4Unit13isStatusFlag2Ev(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN4Unit14isActionLockedEv(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _ZN4Unit10isHomeSideEv(void);
void _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence(void);
void _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei(void);
void _ZN9CUtilGame18calcExactCoordDistEllll(void);
void _Z17FieldRectContainsPK9FieldRectPK8FieldPos(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame21isZoneThrowInOrCornerEi(void);
}
#endif

void CUtilGame::refreshAllFormationSlots(void)
{
    int zoneIdx = getBallZoneIdx();
    int possTeam = getPossessionTeamIdx();
    refreshTeamFormationSlots(0);
    refreshTeamFormationSlots(1);
    if (isZoneThrowInOrCorner(zoneIdx) || isZoneFreeKickOrGoalKick(zoneIdx)) {
        setupSetPieceUnits(zoneIdx);
    }
    if (zoneIdx == 6) {
        pushOpponentsOutOfPenaltyArea(possTeam, -1);
    }
}

void CUtilGame::resetPkRoundState(BOOL isRestart)
{
    rebuildThinkUnitTable();
    setupKickoffOrPkPositions(isRestart);
    if (isRestart) {
        updateFieldUnits(TRUE, FALSE);
        return;
    }

    gLogicThink.distanceMap->refreshCache();
    this->pkStateResetFlag = 0;
    gLogicThink.pkResetPendingFlag = 1;
    this->pkActiveFlag = 1;
    resetPassTargetState();
    this->pkRoundTimer = 0;
    refreshAllFormationSlots();
    if (!isPenaltyShootoutPhase()) {
        updatePkTurnState();
    }
    rebuildThinkUnitTable();
    resetMatchActionTimer();
    updateFieldUnits(TRUE, FALSE);
    resetSetPieceTimerState();
    resetAllUnitTargets();
    clearTeamStrategyFlag(0, 0);
    clearTeamStrategyFlag(1, 0);
}

BOOL CUtilGame::isValidCurrentSetPieceUnitPos(Unit *unit, fx32 x, fx32 y, fx32 *outX, fx32 *outY)
{
    return isValidSetPieceUnitPos(unit, x, y, getBallZoneIdx(), outX, outY);
}

BOOL CUtilGame::isValidSetPieceUnitPos(Unit *unit, fx32 x, fx32 y, int zoneIdx, fx32 *outX, fx32 *outY)
{
    FieldPos pos;
    int possTeam = getPossessionTeamIdx();
    int oppTeam = GetOpponentTeamIdxByIdx(possTeam);

    if (zoneIdx == 1) {
        if (GetUnitPitchSide(unit) == 0) {
            if (y < gFieldEnvData.fieldOrigin[1]) {
                return FALSE;
            }
        } else {
            if (y > gFieldEnvData.fieldOrigin[1]) {
                return FALSE;
            }
        }
    }

    if (zoneIdx == 8) {
        return FALSE;
    }

    if (zoneIdx == 4) {
        int oppSide = getTeamPitchSide(oppTeam);
        const FieldPos *goalCenter = GetGoalCenter(oppSide);
        if (isYCoordAheadOnSide(y, goalCenter->z, oppSide)) {
            return FALSE;
        }
        pos.x = x;
        pos.z = y;
        if (isInPenaltyArea(oppSide, (SUnitFieldPresence *)&pos) && oppTeam == GetUnitTeamIdx(unit)) {
            return FALSE;
        }
        if (isEffectiveGoalkeeper(unit) && oppTeam == GetUnitTeamIdx(unit)) {
            return FALSE;
        }
    }

    if (zoneIdx == 6) {
        int possSide = getTeamPitchSide(possTeam);
        if (oppTeam == GetUnitTeamIdx(unit) && !IsPosInFieldBounds(x, y)) {
            if (outX == NULL && outY == NULL) {
                return FALSE;
            }
            ClampPosToFieldBounds(outX, outY);
        }
        if (outX != NULL && outY != NULL) {
            fx32 px = *outX;
            fx32 py = *outY;
            pos.x = px;
            pos.z = py;
        } else {
            pos.x = x;
            pos.z = y;
        }
        if (isInPenaltyArea(possSide, (SUnitFieldPresence *)&pos) && oppTeam == GetUnitTeamIdx(unit)) {
            if (outX != NULL && outY != NULL) {
                *outX = x;
                *outY = y;
            }
            return FALSE;
        }
    }

    if (isTeamKeeperEnabled(1)) {
        const fx32 *goalBounds = GetTeamGoalBounds(1);
        if (x >= goalBounds[0] && x <= goalBounds[2] && y < goalBounds[3]) {
            if (outY != NULL) {
                *outY = goalBounds[3];
                return TRUE;
            }
            return FALSE;
        }
    }

    if (isTeamKeeperEnabled(0)) {
        const fx32 *goalBounds = GetTeamGoalBounds(0);
        if (x >= goalBounds[0] && x <= goalBounds[2] && y > goalBounds[1]) {
            if (outY != NULL) {
                *outY = goalBounds[1];
                return TRUE;
            }
            return FALSE;
        }
    }

    if (possTeam == unit->getTeamIdx()) {
        switch (zoneIdx) {
        case 0:
        case 7:
            break;
        case 5:
            if (!IsYInFieldBounds(y)) {
                return FALSE;
            }
            break;
        default:
            if (!IsPosInFieldBounds(x, y)) {
                if (outX == NULL && outY == NULL) {
                    return FALSE;
                }
                ClampPosToFieldBounds(outX, outY);
                return TRUE;
            }
            break;
        }
    } else {
        if (!IsPosInFieldBounds(x, y)) {
            if (outX == NULL && outY == NULL) {
                return FALSE;
            }
            ClampPosToFieldBounds(outX, outY);
            return TRUE;
        }
    }

    if (!IsPointInFieldRect(getFieldAreaRect(9), x, y)) {
        if (outX == NULL && outY == NULL) {
            return FALSE;
        }
        ClampPosToFieldBounds(outX, outY);
        return TRUE;
    }

    return TRUE;
}

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
int CUtilGame::checkSetPieceUnitPlacement(void)
{
    s8 zoneIdx = getBallZoneIdx();
    int oppTeam = GetOpponentTeamIdxByIdx(getPossessionTeamIdx());
    int oppSide = getTeamPitchSide(oppTeam);
    const FieldPos *goalCenter = GetGoalCenter(oppSide);
    fx32 maxDist = (0x8000 >> (zoneIdx == 7 ? 1 : 0)) + 0x1000;
    int penUnitIdx = -1;

    if (GetUserTeamIdx() == getPossessionTeamIdx()) {
        int bestIdx = -1;
        fx32 bestDist = maxDist;
        int initPenIdx = penUnitIdx;
        for (int i = 0; i < 32; i++) {
            Unit *unit = GetUnit(i);
            if (unit == NULL || !unit->isStatusFlag2() || !unit->isOnField() || unit->isActionLocked()) {
                continue;
            }
            if (oppTeam == GetUnitTeamIdx(unit)) {
                continue;
            }
            if (isZoneFreeKickOrGoalKick(zoneIdx)) {
                if (!isPosAheadOfUnit(unit, goalCenter->z) && goalCenter->z != unit->fieldPresence->pos.y) {
                    if (!gGameData.isWirelessMatch || unit->isHomeSide()) {
                        return -4;
                    }
                }
                if (isInPenaltyArea(oppSide, unit->fieldPresence) ||
                    isInPenaltyAreaWithMargin(oppSide, unit->fieldPresence, 0x87)) {
                    if (penUnitIdx != initPenIdx) {
                        return -3;
                    }
                    penUnitIdx = unit->companionIdx;
                }
            }
            if (GetUnitTeamIdx(unit) == getPossessionTeamIdx()) {
                fx32 dx = unit->fieldPresence->pos.x - gBall.pos.x;
                if (dx < 0) {
                    dx = -dx;
                }
                fx32 dy = unit->fieldPresence->pos.y - gBall.pos.y;
                if (dy < 0) {
                    dy = -dy;
                }
                if (dx <= bestDist && dy <= bestDist) {
                    fx32 dist = calcExactCoordDist(gBall.pos.x, gBall.pos.y,
                                                   unit->fieldPresence->pos.x, unit->fieldPresence->pos.y);
                    if (bestDist > dist) {
                        if (zoneIdx == 5) {
                            if (FieldRectContains((const FieldRect *)&gFieldBounds, (FieldPos *)unit->fieldPresence)) {
                                continue;
                            }
                        } else if (zoneIdx == 2 || zoneIdx == 3 || zoneIdx == 7) {
                            if (!FieldRectContains((const FieldRect *)&gFieldBounds, (FieldPos *)unit->fieldPresence)) {
                                continue;
                            }
                        }
                        bestDist = dist;
                        bestIdx = i;
                    }
                }
            }
        }
        if (bestIdx < 0 || bestDist > maxDist) {
            return -1;
        }
    }

    if (oppTeam == GetUserTeamIdx()) {
        int nearIdx = -1;
        fx32 minDist;
        if (zoneIdx == 5) {
            minDist = 0x20000;
        } else if (zoneIdx == 1) {
            minDist = 0x42E66;
        } else {
            minDist = 0x36E66;
        }
        fx32 goalLineY = getGoalLineY(oppSide, 0);
        for (int i = 0; i < 32; i++) {
            Unit *unit = GetUnit(i);
            if (unit == NULL || !unit->isStatusFlag2() || !unit->isOnField() || unit->isActionLocked()) {
                continue;
            }
            if (GetUnitTeamIdx(unit) == getPossessionTeamIdx()) {
                continue;
            }
            if (gGameData.isWirelessMatch && !unit->isHomeSide()) {
                continue;
            }
            if (isZoneFreeKickOrGoalKick(zoneIdx)) {
                if (isEffectiveGoalkeeper(unit)) {
                    continue;
                }
                if (isPosAheadOfUnit(unit, goalCenter->z) && goalCenter->z != unit->fieldPresence->pos.y) {
                    return -4;
                }
                if (isInPenaltyArea(oppSide, unit->fieldPresence)) {
                    return -3;
                }
            }
            if (isZoneThrowInOrCorner(zoneIdx)) {
                fx32 dy = unit->fieldPresence->pos.y - goalLineY;
                if (dy < 0) {
                    dy = -dy;
                }
                if (dy < 0x4000) {
                    continue;
                }
            }
            fx32 dx = unit->fieldPresence->pos.x - gBall.pos.x;
            if (dx < 0) {
                dx = -dx;
            }
            fx32 dy = unit->fieldPresence->pos.y - gBall.pos.y;
            if (dy < 0) {
                dy = -dy;
            }
            if (dx <= minDist && dy <= minDist) {
                fx32 dist = calcExactCoordDist(gBall.pos.x, gBall.pos.y,
                                               unit->fieldPresence->pos.x, unit->fieldPresence->pos.y);
                if (minDist > dist) {
                    minDist = dist;
                    nearIdx = i;
                }
            }
        }
        if (nearIdx >= 0) {
            return -2;
        }
    }

    return 0;
}
#pragma opt_common_subs reset
#pragma optimization_level reset
#else
asm int CUtilGame::checkSetPieceUnitPlacement(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r9, r0
    bl _ZN9CUtilGame14getBallZoneIdxEv
    mov r8, r0
    mov r0, r9
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    bl _Z23GetOpponentTeamIdxByIdxi
    str r0, [sp, #8]
    ldr r1, [sp, #8]
    mov r0, r9
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r11, r0
    bl _Z13GetGoalCenteri
    mov r7, r0
    mov r1, #1
    cmp r8, #7
    movne r1, #0
    mov r0, #0x8000
    mov r0, r0, asr r1
    add r0, r0, #0x1000
    str r0, [sp, #4]
    mvn r0, #0
    str r0, [sp, #0xc]
    bl _Z14GetUserTeamIdxv
    mov r4, r0
    mov r0, r9
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    cmp r4, r0
    bne L_4330
    ldr r0, [sp, #0xc]
    ldr r5, [sp, #4]
    str r0, [sp, #0x14]
    mov r4, #0
    str r0, [sp, #0x18]
    b L_4304
L_4118:
    mov r0, r4
    bl _Z7GetUniti
    movs r6, r0
    beq L_4300
    bl _ZN4Unit13isStatusFlag2Ev
    cmp r0, #0
    beq L_4300
    mov r0, r6
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq L_4300
    mov r0, r6
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne L_4300
    mov r0, r6
    bl _Z14GetUnitTeamIdxP4Unit
    ldr r1, [sp, #8]
    cmp r1, r0
    beq L_4300
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    beq L_4228
    mov r0, r9
    mov r1, r6
    ldr r2, [r7, #4]
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L_41D4
    ldr r1, [r6, #0x84]
    ldr r0, [r7, #4]
    ldr r1, [r1, #4]
    cmp r0, r1
    beq L_41D4
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq L_41C8
    mov r0, r6
    bl _ZN4Unit10isHomeSideEv
    cmp r0, #0
    beq L_41D4
L_41C8:
    add sp, sp, #0x1c
    mvn r0, #3
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_41D4:
    mov r0, r9
    mov r1, r11
    ldr r2, [r6, #0x84]
    bl _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
    cmp r0, #0
    bne L_4208
    ldr r2, [r6, #0x84]
    mov r0, r9
    mov r1, r11
    mov r3, #0x87
    bl _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei
    cmp r0, #0
    beq L_4228
L_4208:
    ldr r1, [sp, #0xc]
    ldr r0, [sp, #0x18]
    cmp r1, r0
    addne sp, sp, #0x1c
    mvnne r0, #2
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrsh r0, [r6, #0x94]
    str r0, [sp, #0xc]
L_4228:
    mov r0, r6
    bl _Z14GetUnitTeamIdxP4Unit
    mov r10, r0
    mov r0, r9
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    cmp r10, r0
    bne L_4300
    ldr r1, [r6, #0x84]
    ldr r0, =gBall
    ldr r1, [r1]
    ldr r0, [r0]
    ldr r2, [r6, #0x84]
    subs r0, r1, r0
    ldr r1, =gBall
    ldr r2, [r2, #4]
    ldr r1, [r1, #4]
    rsbmi r0, r0, #0
    subs r1, r2, r1
    rsbmi r1, r1, #0
    cmp r0, r5
    cmple r1, r5
    bgt L_4300
    ldr r2, [r6, #0x84]
    mov r0, r9
    ldr r1, [r2, #4]
    ldr r3, [r2]
    ldr r2, =gBall
    str r1, [sp]
    ldr r1, =gBall
    ldr r2, [r2, #4]
    ldr r1, [r1]
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    mov r10, r0
    cmp r5, r10
    ble L_4300
    cmp r8, #5
    bne L_42D4
    ldr r1, [r6, #0x84]
    ldr r0, =gFieldBounds
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    bne L_4300
    b L_42F8
L_42D4:
    cmp r8, #2
    cmpne r8, #3
    cmpne r8, #7
    bne L_42F8
    ldr r1, [r6, #0x84]
    ldr r0, =gFieldBounds
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    beq L_4300
L_42F8:
    mov r5, r10
    str r4, [sp, #0x14]
L_4300:
    add r4, r4, #1
L_4304:
    cmp r4, #0x20
    blt L_4118
    ldr r0, [sp, #0x14]
    cmp r0, #0
    blt L_4324
    ldr r0, [sp, #4]
    cmp r5, r0
    ble L_4330
L_4324:
    add sp, sp, #0x1c
    mvn r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_4330:
    bl _Z14GetUserTeamIdxv
    ldr r1, [sp, #8]
    cmp r1, r0
    bne L_452C
    mvn r0, #0
    cmp r8, #5
    str r0, [sp, #0x14]
    moveq r5, #0x20000
    beq L_4360
    ldr r5, =0x00042E66
    cmp r8, #1
    ldrne r5, =0x00036E66
L_4360:
    mov r4, #0
    mov r0, r9
    mov r1, r11
    mov r2, r4
    bl _ZN9CUtilGame12getGoalLineYEil
    str r0, [sp, #0x10]
    b L_4510
L_437C:
    mov r0, r4
    bl _Z7GetUniti
    movs r6, r0
    beq L_450C
    bl _ZN4Unit13isStatusFlag2Ev
    cmp r0, #0
    beq L_450C
    mov r0, r6
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq L_450C
    mov r0, r6
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne L_450C
    mov r0, r6
    bl _Z14GetUnitTeamIdxP4Unit
    mov r10, r0
    mov r0, r9
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    cmp r10, r0
    beq L_450C
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq L_43F4
    mov r0, r6
    bl _ZN4Unit10isHomeSideEv
    cmp r0, #0
    beq L_450C
L_43F4:
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    beq L_446C
    mov r0, r9
    mov r1, r6
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L_450C
    ldr r2, [r7, #4]
    mov r0, r9
    mov r1, r6
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    ldrne r1, [r6, #0x84]
    ldrne r0, [r7, #4]
    ldrne r1, [r1, #4]
    cmpne r0, r1
    addne sp, sp, #0x1c
    mvnne r0, #3
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r2, [r6, #0x84]
    mov r0, r9
    mov r1, r11
    bl _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
    cmp r0, #0
    addne sp, sp, #0x1c
    mvnne r0, #2
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_446C:
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame21isZoneThrowInOrCornerEi
    cmp r0, #0
    beq L_449C
    ldr r0, [r6, #0x84]
    ldr r1, [r0, #4]
    ldr r0, [sp, #0x10]
    subs r0, r1, r0
    rsbmi r0, r0, #0
    cmp r0, #0x4000
    blt L_450C
L_449C:
    ldr r1, [r6, #0x84]
    ldr r0, =gBall
    ldr r1, [r1]
    ldr r0, [r0]
    ldr r2, [r6, #0x84]
    subs r0, r1, r0
    ldr r1, =gBall
    ldr r2, [r2, #4]
    ldr r1, [r1, #4]
    rsbmi r0, r0, #0
    subs r1, r2, r1
    rsbmi r1, r1, #0
    cmp r0, r5
    cmple r1, r5
    bgt L_450C
    ldr r2, [r6, #0x84]
    mov r0, r9
    ldr r1, [r2, #4]
    ldr r3, [r2]
    ldr r2, =gBall
    str r1, [sp]
    ldr r1, =gBall
    ldr r2, [r2, #4]
    ldr r1, [r1]
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    cmp r5, r0
    movgt r5, r0
    strgt r4, [sp, #0x14]
L_450C:
    add r4, r4, #1
L_4510:
    cmp r4, #0x20
    blt L_437C
    ldr r0, [sp, #0x14]
    cmp r0, #0
    addge sp, sp, #0x1c
    mvnge r0, #1
    ldmgefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_452C:
    mov r0, #0
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
