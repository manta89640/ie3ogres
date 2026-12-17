// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _Z14GetUserTeamIdxv(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z16UnitHasWaypointsPK4Unit(void);
void _Z17FlipFieldPositionPv(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18FindActiveUnitByNoti(void);
void _Z19GetTeamByWirelessIdi(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink14getCommandInfoEt(void);
void _ZN11CLogicThink14sortUnitIdListEPtiii(void);
void _ZN13EncountRecord14getAttackerIdxEv(void);
void _ZN13EncountRecord14getDefenderIdxEv(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit12getCurrentStEv(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit12setCurrentStEs(void);
void _ZN4Unit12setDirectionEhi(void);
void _ZN4Unit14getPositionIdxEi(void);
void _ZN4Unit8isActiveEv(void);
void _ZN4Unit9getUnitIdEv(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame15isAttackingUnitEP4Unit(void);
void _ZN9CUtilGame15setUnitFieldPosEP4Unitll(void);
void _ZN9CUtilGame16assignBallToUnitEiiiii(void);
void _ZN9CUtilGame16stopUnitMovementEP4Unit(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17getMatchCalcParamEi(void);
void _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_(void);
void _ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_(void);
void _ZN9CUtilGame17swapUnitPositionsEP18SUnitFieldPresenceS1_(void);
void _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl(void);
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPK15SCommandCostArg(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame20calcFormationZonePosEiiP14SFormationSlotiiP8FieldPos(void);
void _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit(void);
void _ZN9CUtilGame20getUnitFormationSlotEP4Unit(void);
void _ZN9CUtilGame21getTeamDefenseFormPosEiP14SFormationSlot(void);
void _ZN9CUtilGame21getTeamOffenseFormPosEiP14SFormationSlot(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN9CUtilGame23getUnitFormationSlotIdxEP4Unit(void);
void _fadd(void);
void _ffix(void);
void _fflt(void);
void _fsub(void);
void _s32_div_f(void);
}
#endif

void CUtilGame::clearAllTargetPositions(void)
{
    clearTeamTargetPositions(0);
    clearTeamTargetPositions(1);
}

void CUtilGame::clearTeamTargetPositions(int teamIdx)
{
    int i = teamIdx * 11;
    int end = i + 11;
    for (; i < end; i++) {
        InvalidateFieldPos(unitTargetPos[i]);
    }
}

BOOL CUtilGame::setUnitTargetPos(Unit *unit, fx32 x, fx32 y)
{
    if (unit == NULL) {
        return FALSE;
    }
    int slot = getUnitFormationSlotIdx(unit);
    unitTargetPos[slot][0] = x;
    unitTargetPos[slot][1] = y;
    return TRUE;
}

fx32 *CUtilGame::getTeamOffenseFormPos(int teamIdx, SFormationSlot *slot)
{
    switch (getTeamTacticsMode(teamIdx)) {
    case 1:
        return slot->offensePosAlt1;
    case 2:
        return slot->offensePosAlt2;
    case 0:
    default:
        return slot->offensePos;
    }
}

fx32 *CUtilGame::getTeamDefenseFormPos(int teamIdx, SFormationSlot *slot)
{
    switch (getTeamTacticsMode(teamIdx)) {
    case 1:
        return slot->defensePosAlt1;
    case 2:
        return slot->defensePosAlt2;
    case 0:
    default:
        return slot->defensePos;
    }
}

#ifdef NONMATCHING
BOOL CUtilGame::getUnitHomePosition(Unit *unit, FieldPos *outPos, BOOL ignoreOverride)
{
    if (!unit->isOnField()) {
        return FALSE;
    }
    int slotIdx = getUnitFormationSlotIdx(unit);
    if (!ignoreOverride && !IsFieldPosInvalid(unitTargetPos[slotIdx])) {
        outPos->x = unitTargetPos[slotIdx][0];
        outPos->z = unitTargetPos[slotIdx][1];
    } else {
        SFormationSlot *slot = getUnitFormationSlot(unit);
        s8 zoneIdx = getBallZoneIdx();
        int sideIdx = GetUnitPitchSide(unit);
        int teamIdx = unit->getTeamIdx();
        BOOL isGk = isEffectiveGoalkeeper(unit);
        if (!calcFormationZonePos(zoneIdx, sideIdx, slot, teamIdx, isGk, outPos)) {
            fx32 *pos;
            if (isAttackingUnit(unit)) {
                pos = getTeamOffenseFormPos(unit->getTeamIdx(), slot);
            } else {
                pos = getTeamDefenseFormPos(unit->getTeamIdx(), slot);
            }
            outPos->x = pos[0];
            outPos->z = pos[1];
        }
    }

    if (gGameData.isMultiPlayer == 0) {
        if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0) {
            FlipFieldPosition(outPos);
        }
    } else {
        if (GetUserTeamIdx() != GetTeamByWirelessId(0)) {
            FlipFieldPosition(outPos);
        }
    }
    return TRUE;
}
#else
asm BOOL CUtilGame::getUnitHomePosition(Unit *unit, FieldPos *outPos, BOOL ignoreOverride)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0xc
    mov r5, r1
    mov r6, r0
    mov r0, r5
    mov r4, r2
    mov r8, r3
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    addeq sp, sp, #0xc
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame23getUnitFormationSlotIdxEP4Unit
    mov r7, r0
    cmp r8, #0
    bne L_8BB0
    add r0, r6, #0xb4
    add r0, r0, r7, lsl #3
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L_8BB0
    add r1, r6, r7, lsl #3
    ldr r0, [r1, #0xb4]
    str r0, [r4]
    ldr r0, [r1, #0xb8]
    str r0, [r4, #4]
    b L_8C64
    L_8BB0:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame20getUnitFormationSlotEP4Unit
    mov r10, r0
    mov r0, r6
    bl _ZN9CUtilGame14getBallZoneIdxEv
    mov r9, r0
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r8, r0
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    mov r7, r0
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    str r7, [sp]
    stmib sp, {r0, r4}
    mov r1, r9
    mov r2, r8
    mov r0, r6
    mov r3, r10
    bl _ZN9CUtilGame20calcFormationZonePosEiiP14SFormationSlotiiP8FieldPos
    cmp r0, #0
    bne L_8C64
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame15isAttackingUnitEP4Unit
    cmp r0, #0
    mov r0, r5
    beq L_8C44
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r6
    mov r2, r10
    bl _ZN9CUtilGame21getTeamOffenseFormPosEiP14SFormationSlot
    b L_8C58
    L_8C44:
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r6
    mov r2, r10
    bl _ZN9CUtilGame21getTeamDefenseFormPosEiP14SFormationSlot
    L_8C58:
    ldr r1, [r0, #4]
    ldr r0, [r0]
    stmia r4, {r0, r1}
    L_8C64:
    ldr r0, =gGameData
    ldrb r1, [r0, #0x1b]
    cmp r1, #0
    bne L_8C94
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq L_8CB4
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    bne L_8CB4
    b L_8CAC
    L_8C94:
    bl _Z14GetUserTeamIdxv
    mov r5, r0
    mov r0, #0
    bl _Z19GetTeamByWirelessIdi
    cmp r5, r0
    beq L_8CB4
    L_8CAC:
    mov r0, r4
    bl _Z17FlipFieldPositionPv
    L_8CB4:
    mov r0, #1
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

SThinkActionData *CUtilGame::getUnitThinkActionData(Unit *unit)
{
    return &gLogicThink.actionTable[unit->getThinkAction()];
}

#ifdef NONMATCHING
int CUtilGame::collectActiveMatchUnits(Unit *refUnit, u16 *outUnitIds, int maxCount, u32 filterFlags, BOOL stripFlags)
{
    int i;
    int count = 0;
    if (outUnitIds == NULL) {
        return 0;
    }
    MI_CpuFill8(outUnitIds, 0, maxCount * sizeof(u16));
    for (i = 0; i < 22; i++) {
        if (count >= maxCount) {
            break;
        }
        Unit *unit = getThinkUnitBySlot(i);
        if (unit != NULL && !isUnitFilteredOut(unit, filterFlags, refUnit)) {
            if (stripFlags) {
                outUnitIds[count] = unit->getUnitId();
            } else {
                outUnitIds[count] = unit->getRawUnitId();
            }
            count++;
        }
    }
    return count;
}
#else
asm int CUtilGame::collectActiveMatchUnits(Unit *refUnit, u16 *outUnitIds, int maxCount, u32 filterFlags, BOOL stripFlags)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r11, [sp, #0x28]
    ldr r7, [sp, #0x2c]
    movs r9, r2
    mov r10, r0
    mov r8, r3
    str r1, [sp]
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r6, #0
    mov r0, r9
    mov r1, r6
    mov r2, r8, lsl #1
    bl MI_CpuFill8
    mov r5, r6
    L_8D28:
    cmp r6, r8
    bge L_8D90
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r4, r0
    beq L_8D84
    ldr r3, [sp]
    mov r0, r10
    mov r1, r4
    mov r2, r11
    bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
    cmp r0, #0
    bne L_8D84
    cmp r7, #0
    mov r0, r4
    beq L_8D74
    bl _ZN4Unit9getUnitIdEv
    b L_8D78
    L_8D74:
    bl _ZN4Unit12getRawUnitIdEv
    L_8D78:
    mov r1, r6, lsl #1
    strh r0, [r9, r1]
    add r6, r6, #1
    L_8D84:
    add r5, r5, #1
    cmp r5, #0x16
    blt L_8D28
    L_8D90:
    mov r0, r6
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::collectTeamRosterUnits(int teamIdx, u16 *outUnitIds, int maxCount, BOOL stripFlags, int sortMode)
{
    int i;
    int count = 0;
    if (outUnitIds == NULL) {
        return 0;
    }
    MI_CpuFill8(outUnitIds, 0, maxCount * sizeof(u16));
    for (i = 0; i < UNIT_PARTY_NUMBER; i++) {
        if (count >= maxCount) {
            break;
        }
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isActive() && unit->getTeamIdx() == teamIdx) {
            int posIdx = unit->getPositionIdx(0);
            if (posIdx > 0 && posIdx <= 16) {
                if (stripFlags) {
                    outUnitIds[count] = unit->getUnitId();
                } else {
                    outUnitIds[count] = unit->getRawUnitId();
                }
                count++;
            }
        }
    }
    if (sortMode != 0) {
        gLogicThink.sortUnitIdList(outUnitIds, count, sortMode, TRUE);
    }
    return count;
}
#else
asm int CUtilGame::collectTeamRosterUnits(int teamIdx, u16 *outUnitIds, int maxCount, BOOL stripFlags, int sortMode)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r7, [sp, #0x28]
    movs r9, r2
    mov r10, r1
    mov r8, r3
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r6, #0
    mov r0, r9
    mov r1, r6
    mov r2, r8, lsl #1
    bl MI_CpuFill8
    mov r5, r6
    mov r11, r6
    L_8DD0:
    cmp r6, r8
    bge L_8E50
    mov r0, r5
    bl _Z7GetUniti
    movs r4, r0
    beq L_8E44
    bl _ZN4Unit8isActiveEv
    cmp r0, #0
    beq L_8E44
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    cmp r10, r0
    bne L_8E44
    mov r0, r4
    mov r1, r11
    bl _ZN4Unit14getPositionIdxEi
    cmp r0, #0
    ble L_8E44
    cmp r0, #0x10
    bgt L_8E44
    cmp r7, #0
    mov r0, r4
    beq L_8E34
    bl _ZN4Unit9getUnitIdEv
    b L_8E38
    L_8E34:
    bl _ZN4Unit12getRawUnitIdEv
    L_8E38:
    mov r1, r6, lsl #1
    strh r0, [r9, r1]
    add r6, r6, #1
    L_8E44:
    add r5, r5, #1
    cmp r5, #0x64
    blt L_8DD0
    L_8E50:
    ldr r3, [sp, #0x2c]
    cmp r3, #0
    beq L_8E74
    ldr r0, =gLogicThink
    mov r4, #1
    mov r1, r9
    mov r2, r6
    str r4, [sp]
    bl _ZN11CLogicThink14sortUnitIdListEPtiii
    L_8E74:
    mov r0, r6
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CUtilGame::isEffectiveGoalkeeper(Unit *unit)
{
    if (isMiniBattleActive() && unit->isGoalkeeper()) {
        return FALSE;
    }
    return unit->isGoalkeeper() != FALSE;
}

BOOL CUtilGame::isUnitInPenaltyArea(Unit *unit)
{
    int sideIdx = GetUnitPitchSideByIdx(unit->companionIdx);
    return isInPenaltyArea(sideIdx, unit->fieldPresence);
}

BOOL CUtilGame::isUnitMovingToTarget(Unit *unit)
{
    if (unit->isActionLocked()) {
        return FALSE;
    }
    if (UnitHasWaypoints(unit)) {
        return TRUE;
    }
    SUnitThinkState *ts = unit->thinkState;
    if (ts->targetPos.x == (fx32)0x80000000) {
        return FALSE;
    }
    SUnitFieldPresence *fp = unit->fieldPresence;
    BOOL moving = TRUE;
    if (ts->targetPos.x == fp->pos.x && ts->targetPos.y == fp->pos.y) {
        moving = FALSE;
    }
    return moving;
}

u8 CUtilGame::getRelativeDirectionToPos(SUnitFieldPresence *fp, fx32 x, fx32 y)
{
    return AngleToDirection((u16)(getRelativeAngleToPos(fp, x, y) + 0xC000));
}

u16 CUtilGame::getRelativeAngleFromDir(SUnitFieldPresence *fp, u16 angle)
{
    int a = angle;
    a -= DirectionToAngle(fp->direction);
    while (a < 0) {
        a += 0x10000;
    }
    return (u16)a;
}

u16 CUtilGame::getRelativeAngleToPos(SUnitFieldPresence *fp, fx32 x, fx32 y)
{
    int angle = FX_Atan2Idx(y - fp->pos.y, x - fp->pos.x);
    return getRelativeAngleFromDir(fp, (u16)angle);
}

u8 CUtilGame::getRelativeDirectionToAction(SUnitFieldPresence *fp, const u8 *actionInfo)
{
    u16 angle = (u16)((actionInfo[0x27] << 8) | 0x7F);
    int shifted = (u16)(angle + 0x8000);
    return AngleToDirection((u16)(getRelativeAngleFromDir(fp, (u16)shifted) + 0xC000));
}

u16 CUtilGame::getRelativeAngleToTarget(Unit *unit, fx32 x, fx32 y)
{
    SUnitFieldPresence *fp = unit->fieldPresence;
    int diff = FX_Atan2Idx(y - fp->pos.y, x - fp->pos.y) - unit->fieldPresence->angle;
    while (diff < 0) {
        diff += 0x10000;
    }
    return (u16)diff;
}

BOOL CUtilGame::isAngleClockwise(int baseAngle, int targetAngle)
{
    if (baseAngle < 0) {
        baseAngle += 0x10000;
    }
    if (targetAngle < 0) {
        targetAngle += 0x10000;
    }
    int diff = (u16)targetAngle - (u16)baseAngle;
    while (diff < -0x8000) {
        diff += 0x10000;
    }
    while (diff > 0x8000) {
        diff -= 0x10000;
    }
    return diff > 0;
}

BOOL CUtilGame::isTargetToRightOfUnit(Unit *unit, fx32 x, fx32 y)
{
    return isAngleClockwise(0, getRelativeAngleToTarget(unit, x, y));
}

void CUtilGame::setTeamCpuControl(int teamIdx, BOOL isCpu)
{
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isActive() && GetUnitTeamIdx(unit) == teamIdx) {
            if (isCpu) {
                unit->addStatusFlags(0x40);
            } else {
                unit->removeStatusFlags(0x40);
            }
        }
    }
}

void CUtilGame::setTeamUserControl(int teamIdx, BOOL isUser)
{
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isActive() && GetUnitTeamIdx(unit) == teamIdx) {
            if (isUser) {
                unit->addStatusFlags(0x20);
            } else {
                unit->removeStatusFlags(0x20);
            }
        }
    }
}

void CUtilGame::initMultiPlayerTeams(void)
{
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isActive()) {
            if (IsUnitUserControlled(unit)) {
                unit->addStatusFlags(0x20);
            } else {
                unit->removeStatusFlags(0x20);
            }
        }
    }
}

void CUtilGame::rebuildThinkUnitTable(void)
{
    thinkManager->rebuildUnitTable();
}

Unit *CUtilGame::getThinkUnitBySlot(int slot)
{
    if (thinkManager == NULL) {
        return NULL;
    }
    return thinkManager->getUnitBySlot(slot);
}

int CUtilGame::countTeamFieldUnits(int teamIdx)
{
    int count = 0;
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->getTeamIdx() == teamIdx && unit->isOnField()) {
            count++;
        }
    }
    return count;
}

int CUtilGame::findThinkUnitSlot(Unit *unit)
{
    for (int i = 0; i < 22; i++) {
        if (getThinkUnitBySlot(i) == unit) {
            return i;
        }
    }
    return -1;
}

#ifdef NONMATCHING
#pragma optimization_level 2
void CUtilGame::sortUnitsByBallDistance(u8 *outSlots)
{
    fx32 dists[22];
    for (int i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit == NULL) {
            dists[i] = FX32_CONST(10000.0);
        } else {
            dists[i] = calcFieldDistance(unit->fieldPresence, &gBall.pos);
        }
        outSlots[i] = (u8)i;
    }
    for (int i = 0; i < 21; i++) {
        for (int j = i + 1; j < 22; j++) {
            if (dists[outSlots[i]] > dists[outSlots[j]]) {
                u8 tmp = outSlots[i];
                outSlots[i] = outSlots[j];
                outSlots[j] = tmp;
            }
        }
    }
}
#pragma optimization_level 4
#else
asm void CUtilGame::sortUnitsByBallDistance(u8 *outSlots)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x58
    mov r9, r0
    mov r4, r1
    mov r8, #0
    ldr r5, =0x02710000
    add r6, sp, #0
    ldr r7, =gBall
    b L_932C
    L_92F8:
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    cmp r0, #0
    streq r5, [r6, r8, lsl #2]
    beq L_9324
    ldr r1, [r0, #0x84]
    mov r0, r9
    mov r2, r7
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    str r0, [r6, r8, lsl #2]
    L_9324:
    strb r8, [r4, r8]
    add r8, r8, #1
    L_932C:
    cmp r8, #0x16
    blt L_92F8
    mov r5, #0
    add r3, sp, #0
    b L_9374
    L_9340:
    add r6, r5, #1
    b L_9368
    L_9348:
    ldrb r12, [r4, r5]
    ldrb r1, [r4, r6]
    ldr r2, [r3, r12, lsl #2]
    ldr r0, [r3, r1, lsl #2]
    cmp r2, r0
    strgtb r1, [r4, r5]
    strgtb r12, [r4, r6]
    add r6, r6, #1
    L_9368:
    cmp r6, #0x16
    blt L_9348
    add r5, r5, #1
    L_9374:
    cmp r5, #0x15
    blt L_9340
    add sp, sp, #0x58
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

Unit *CUtilGame::getThinkTeamUnit(int teamIdx, int memberIdx)
{
    return thinkManager->getTeamUnit(teamIdx, memberIdx);
}

Unit *CUtilGame::getTeamUnit(int teamIdx, int memberIdx)
{
    return getThinkTeamUnit(teamIdx, memberIdx);
}

BOOL CUtilGame::isUnitFilteredOut(Unit *unit, u32 filterFlags, Unit *refUnit)
{
    if (filterFlags == 0) {
        return FALSE;
    }
    if (!unit->isOnField()) {
        return TRUE;
    }
    if ((filterFlags & 9) && unit->isActionLocked()) {
        if (filterFlags & 8) {
            if (unit->thinkState->stateLock > 30) {
                return TRUE;
            }
        } else {
            return TRUE;
        }
    }
    if ((filterFlags & 2) && UnitHasWaypoints(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x10) && isEffectiveGoalkeeper(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x20) && isUnitForward(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x40) && isUnitMidfielder(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x80) && isUnitDefender(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x80000) && unit->companionIdx == gBall.ownerUnitIdx) {
        return TRUE;
    }
    if ((filterFlags & 0x100) && !isUnitInSkillZone(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x200) && isUnitInSkillZone(unit)) {
        return TRUE;
    }
    if (refUnit == NULL) {
        return FALSE;
    }
    if ((filterFlags & 0x10000) && unit->getTeamIdx() == refUnit->getTeamIdx()) {
        return TRUE;
    }
    if ((filterFlags & 0x20000) && unit->getTeamIdx() != refUnit->getTeamIdx()) {
        return TRUE;
    }
    if ((filterFlags & 0x40000) && unit->getRawUnitId() == refUnit->getRawUnitId()) {
        return TRUE;
    }
    if ((filterFlags & 0x100000) && isPosAheadOfUnit(refUnit, unit->fieldPresence->pos.y)) {
        return TRUE;
    }
    if ((filterFlags & 0x200000) && !isPosAheadOfUnit(refUnit, unit->fieldPresence->pos.y)) {
        return TRUE;
    }
    return FALSE;
}

BOOL CUtilGame::isEventUnitFilteredOut(Unit *unit, u32 filterFlags, Unit *refUnit, const SBallEvent *ballEvent)
{
    SUnitFieldPresence *fp = unit->fieldPresence;
    if (filterFlags == 0) {
        return FALSE;
    }
    if (unit == NULL) {
        return FALSE;
    }
    if (filterFlags & 1) {
        BOOL hasFlag = (fp->flags & 0x100) != 0;
        if (hasFlag) {
            return TRUE;
        }
    }
    if ((filterFlags & 0x10) && isEffectiveGoalkeeper(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x20) && isUnitForward(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x40) && isUnitMidfielder(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x80) && isUnitDefender(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x80000) && ballEvent != NULL && unit->companionIdx == ballEvent->holderUnitIdx) {
        return TRUE;
    }
    if ((filterFlags & 0x100) && !isUnitInSkillZone(unit)) {
        return TRUE;
    }
    if ((filterFlags & 0x200) && isUnitInSkillZone(unit)) {
        return TRUE;
    }
    if (refUnit == NULL || unit == NULL) {
        return FALSE;
    }
    if ((filterFlags & 0x10000) && unit->getTeamIdx() == refUnit->getTeamIdx()) {
        return TRUE;
    }
    if ((filterFlags & 0x20000) && unit->getTeamIdx() != refUnit->getTeamIdx()) {
        return TRUE;
    }
    if ((filterFlags & 0x40000) && unit->getRawUnitId() == refUnit->getRawUnitId()) {
        return TRUE;
    }
    if ((filterFlags & 0x100000) && isPosAheadOfUnit(refUnit, fp->pos.y)) {
        return TRUE;
    }
    if ((filterFlags & 0x200000) && !isPosAheadOfUnit(refUnit, fp->pos.y)) {
        return TRUE;
    }
    return FALSE;
}

Unit *CUtilGame::findTeamGoalkeeper(int teamIdx)
{
    for (int i = 0; i < 11; i++) {
        Unit *unit = getThinkTeamUnit(teamIdx, i);
        if (unit != NULL && unit->isGoalkeeper()) {
            return unit;
        }
    }
    return NULL;
}

void CUtilGame::updateUnitLowStaminaFlag(Unit *unit)
{
    if (isUnitStaminaLow(unit)) {
        unit->addFieldFlags(0x200);
    } else {
        unit->removeFieldFlags(0x200);
    }
}

BOOL CUtilGame::isUnitStaminaLow(Unit *unit)
{
    if (isTeamFeverActive(GetUnitTeamIdx(unit))) {
        return FALSE;
    }
    return unit->getCurrentSt() < getMatchCalcParam(0x0F);
}

BOOL CUtilGame::isUnitStaminaCritical(Unit *unit)
{
    if (isTeamFeverActive(GetUnitTeamIdx(unit))) {
        return FALSE;
    }
    return unit->getCurrentSt() < getMatchCalcParam(0x10);
}

fx32 CUtilGame::getUnitMoveSpeed(Unit *unit)
{
    if (unit->isActionLocked()) {
        return 0;
    }
    u8 freezeFlags = gLogicThink.teamFreezeFlags;
    if (!UnitHasWaypoints(unit)) {
        if (unit->isAwaySide()) {
            if (freezeFlags & 1) {
                return 0;
            }
        }
        if (!unit->isAwaySide()) {
            if (freezeFlags & 2) {
                return 0;
            }
        }
    }
    return unit->thinkState->moveSpeed;
}

BOOL CUtilGame::isUnitActionSpecial(Unit *unit)
{
    if (unit == NULL) {
        return FALSE;
    }
    SThinkActionData *data = getUnitThinkActionData(unit);
    if (data != NULL && (data->flags & 0x80)) {
        return TRUE;
    }
    return FALSE;
}

void CUtilGame::stunUnitOnPitch(Unit *unit)
{
    unit->setFieldState(2, 30);
    setUnitActionState(unit, 30, 0, 0, 1);
    releaseBallFromUnit(unit, FALSE);
}

BOOL CUtilGame::isSameUnit(Unit *a, Unit *b)
{
    BOOL eq = (a->companionIdx == b->companionIdx);
    return eq != FALSE;
}

int CUtilGame::countActiveTeamUnits(int teamIdx)
{
    int i;
    int count = 0;
    for (i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isOnField() && unit->getTeamIdx() == teamIdx) {
            count++;
        }
    }
    return count;
}

void CUtilGame::addUnitSkillFlags(Unit *unit, u32 flags)
{
    unit->skillsFlags |= flags;
}

void CUtilGame::addUnitsSkillFlags(Unit **units, int count, u32 flags)
{
    for (int i = 0; i < count; i++) {
        units[i]->skillsFlags |= flags;
    }
}

void CUtilGame::clearUnitSkillFlags(Unit *unit)
{
    unit->skillsFlags = 0;
}

#ifdef NONMATCHING
BOOL CUtilGame::giveBallToUnitByNo(u16 unitNo)
{
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit == NULL) {
        return FALSE;
    }
    if (unit->fieldPresence != NULL) {
        unit->fieldPresence->flags &= 0xEFFF;
    }
    if (unit->fieldPresence == NULL) {
        gBall.pos.x = 0;
        gBall.pos.y = 0;
    } else {
        gBall.pos.x = unit->fieldPresence->pos.x;
        gBall.pos.y = unit->fieldPresence->pos.y;
    }
    if (gBall.ownerUnitIdx != unit->companionIdx) {
        ballControlFlag = 0;
        for (int i = 0; i < 32; i++) {
            Unit *other = GetUnit(i);
            if (other != NULL) {
                other->thinkState->targetPos.x = other->fieldPresence->pos.x;
                other->thinkState->targetPos.y = other->fieldPresence->pos.y;
            }
        }
    }
    gBall.pos.z = 0;
    assignBallToUnit(unit->companionIdx, 0, 1, 0, 0);
    return TRUE;
}
#else
asm BOOL CUtilGame::giveBallToUnitByNo(u16 unitNo)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #8
    mov r5, #0
    mov r6, r0
    mov r0, r1
    mov r1, r5
    bl _Z18FindActiveUnitByNoti
    movs r4, r0
    addeq sp, sp, #8
    moveq r0, r5
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r2, [r4, #0x84]
    cmp r2, #0
    ldrneh r1, [r2, #0x16]
    ldrne r0, =0x0000EFFF
    andne r0, r1, r0
    strneh r0, [r2, #0x16]
    ldr r0, [r4, #0x84]
    cmp r0, #0
    ldreq r0, =gBall
    moveq r1, #0
    streq r1, [r0]
    beq L_9B60
    ldr r1, [r0]
    ldr r0, =gBall
    str r1, [r0]
    ldr r1, [r4, #0x84]
    ldr r1, [r1, #4]
    L_9B60:
    str r1, [r0, #4]
    ldr r0, =gBall
    ldrsh r1, [r4, #0x94]
    ldr r0, [r0, #0x48]
    cmp r0, r1
    beq L_9BC0
    mov r5, #0
    strb r5, [r6, #0x36d]
    b L_9BB8
    L_9B84:
    mov r0, r5
    bl _Z7GetUniti
    cmp r0, #0
    beq L_9BB4
    ldr r2, [r0, #0x84]
    ldr r1, [r0, #0x88]
    ldr r2, [r2]
    str r2, [r1]
    ldr r1, [r0, #0x84]
    ldr r0, [r0, #0x88]
    ldr r1, [r1, #4]
    str r1, [r0, #4]
    L_9BB4:
    add r5, r5, #1
    L_9BB8:
    cmp r5, #0x20
    blt L_9B84
    L_9BC0:
    ldr r0, =gBall
    mov r2, #0
    str r2, [r0, #8]
    str r2, [sp]
    str r2, [sp, #4]
    ldrsh r1, [r4, #0x94]
    mov r4, #1
    mov r0, r6
    mov r3, r4
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    mov r0, r4
    add sp, sp, #8
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setUnitFieldPos(Unit *unit, fx32 x, fx32 y)
{
    BallState *ball = &gBall;
    if (unit == NULL) {
        return;
    }
    fx32 oldX = unit->fieldPresence->pos.x;
    fx32 oldY = unit->fieldPresence->pos.y;
    unit->fieldPresence->pos.x = x;
    unit->fieldPresence->pos.y = y;
    if (ball->ownerUnitIdx == unit->companionIdx) {
        fx32 newBx = ball->pos.x + (x - oldX);
        fx32 newBy = ball->pos.y + (y - oldY);
        ball->pos.x = newBx;
        ball->pos.y = newBy;
    }
}
#else
asm void CUtilGame::setUnitFieldPos(Unit *unit, fx32 x, fx32 y)
{
    stmfd sp!, {r4, lr}
    cmp r1, #0
    ldr r0, =gBall
    ldmeqfd sp!, {r4, pc}
    ldr r12, [r1, #0x84]
    ldmia r12, {r4, lr}
    str r2, [r12]
    ldr r12, [r1, #0x84]
    str r3, [r12, #4]
    ldrsh r1, [r1, #0x94]
    ldr r12, [r0, #0x48]
    cmp r12, r1
    ldmnefd sp!, {r4, pc}
    ldr r12, [r0]
    sub r1, r2, r4
    add r12, r12, r1
    ldr r2, [r0, #4]
    sub r1, r3, lr
    add r1, r2, r1
    str r12, [r0]
    str r1, [r0, #4]
    ldmfd sp!, {r4, pc}
}
#endif

void CUtilGame::setUnitFieldPosByNo(u16 unitNo, fx32 x, fx32 y)
{
    setUnitFieldPos(FindActiveUnitByNo(unitNo, FALSE), x, y);
}

#ifdef NONMATCHING
void CUtilGame::setUnitFieldPosPercent(u16 unitNo, int xPct, int yPct)
{
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit == NULL) {
        return;
    }
    fx32 x;
    if (xPct >= 0) {
        x = gFieldBounds.x0 + (xPct * (gFieldBounds.x1 - gFieldBounds.x0)) / 100;
    } else {
        x = gFieldBounds.x0 - ((-xPct) * (gFieldBounds.x1 - gFieldBounds.x0)) / 100;
    }
    fx32 y;
    if (yPct >= 0) {
        y = gFieldBounds.z0 + (yPct * (gFieldBounds.z1 - gFieldBounds.z0)) / 100;
    } else {
        y = gFieldBounds.z0 - ((-yPct) * (gFieldBounds.z1 - gFieldBounds.z0)) / 100;
    }
    setUnitFieldPos(unit, x, y);
}
#else
asm void CUtilGame::setUnitFieldPosPercent(u16 unitNo, int xPct, int yPct)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r4, =gFieldBounds
    mov r7, r0
    mov r0, r1
    mov r1, #0
    mov r6, r2
    mov r5, r3
    bl _Z18FindActiveUnitByNoti
    movs r1, r0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r6, #0
    ldmia r4, {r0, r3}
    ldr r2, [r4, #8]
    ldr r12, =0x51EB851F
    blt L_9CE4
    sub r2, r2, r0
    mul lr, r6, r2
    smull r2, r6, r12, lr
    mov r2, lr, lsr #0x1f
    add r6, r2, r6, asr #5
    add r2, r0, r6
    b L_9D00
    L_9CE4:
    rsb r6, r6, #0
    sub r2, r2, r0
    mul lr, r6, r2
    mov r2, lr, lsr #0x1f
    smull r6, lr, r12, lr
    add lr, r2, lr, asr #5
    sub r2, r0, lr
    L_9D00:
    cmp r5, #0
    ldr r6, [r4, #0xc]
    ldr r0, [r4, #4]
    blt L_9D30
    sub r0, r6, r0
    mul r6, r5, r0
    ldr r4, =0x51EB851F
    smull r0, r5, r4, r6
    mov r0, r6, lsr #0x1f
    add r5, r0, r5, asr #5
    add r3, r3, r5
    b L_9D50
    L_9D30:
    rsb r4, r5, #0
    sub r0, r6, r0
    mul r6, r4, r0
    ldr r5, =0x51EB851F
    mov r0, r6, lsr #0x1f
    smull r4, r6, r5, r6
    add r6, r0, r6, asr #5
    sub r3, r3, r6
    L_9D50:
    mov r0, r7
    bl _ZN9CUtilGame15setUnitFieldPosEP4Unitll
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::getUnitFieldPosXPct(u16 unitNo)
{
    const stRectFx32 *bounds = &gFieldBounds;
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit == NULL) {
        return 0;
    }
    int width = (bounds->x1 - bounds->x0) / FX32_ONE;
    int offset = (unit->fieldPresence->pos.x - bounds->x0) / FX32_ONE;
    if (width <= 0) {
        return 0;
    }
    return (offset * 100) / width;
}
#else
asm int CUtilGame::getUnitFieldPosXPct(u16 unitNo)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r4, #0
    mov r0, r1
    ldr r5, =gFieldBounds
    mov r1, r4
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, pc}
    ldr r0, [r0, #0x84]
    ldr r3, [r5, #8]
    ldr r2, [r5]
    ldr r1, [r0]
    sub r12, r3, r2
    mov r0, r12, asr #0xb
    sub r3, r1, r2
    add r0, r12, r0, lsr #20
    mov r1, r0, asr #0xc
    mov r2, r3, asr #0xb
    add r0, r3, r2, lsr #20
    cmp r1, #0
    mov r2, r0, asr #0xc
    movle r0, r4
    ldmlefd sp!, {r3, r4, r5, pc}
    mov r0, #0x64
    mul r0, r2, r0
    bl _s32_div_f
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::getUnitFieldPosYPct(u16 unitNo)
{
    const stRectFx32 *bounds = &gFieldBounds;
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit == NULL) {
        return 0;
    }
    int height = (bounds->z1 - bounds->z0) / FX32_ONE;
    int offset = (unit->fieldPresence->pos.y - bounds->z0) / FX32_ONE;
    if (height <= 0) {
        return 0;
    }
    return (offset * 100) / height;
}
#else
asm int CUtilGame::getUnitFieldPosYPct(u16 unitNo)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r4, #0
    mov r0, r1
    ldr r5, =gFieldBounds
    mov r1, r4
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, pc}
    ldr r0, [r0, #0x84]
    ldr r3, [r5, #0xc]
    ldr r2, [r5, #4]
    ldr r1, [r0, #4]
    sub r12, r3, r2
    mov r0, r12, asr #0xb
    sub r3, r1, r2
    add r0, r12, r0, lsr #20
    mov r1, r0, asr #0xc
    mov r2, r3, asr #0xb
    add r0, r3, r2, lsr #20
    cmp r1, #0
    mov r2, r0, asr #0xc
    movle r0, r4
    ldmlefd sp!, {r3, r4, r5, pc}
    mov r0, #0x64
    mul r0, r2, r0
    bl _s32_div_f
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::separateEncounterUnits(u16 unitNoA, u16 unitNoB)
{
    Unit *unitA = FindActiveUnitByNo(unitNoA, FALSE);
    Unit *unitB = FindActiveUnitByNo(unitNoB, FALSE);
    int attackerIdx = -1;
    int defenderIdx = -1;
    if (isEventPlaying()) {
        return;
    }
    if (unitA == NULL || unitB == NULL) {
        return;
    }
    int idxA = unitA->companionIdx;
    int idxB = unitB->companionIdx;
    EncountRecord *rec = getCurrentEncountRecord();
    if (rec != NULL) {
        attackerIdx = rec->getAttackerIdx();
        defenderIdx = rec->getDefenderIdx();
    }
    if ((attackerIdx != idxA || defenderIdx != idxB) && (attackerIdx != idxB || defenderIdx != idxA)) {
        swapUnitPositions(unitA->fieldPresence, unitB->fieldPresence);
        return;
    }
    if (idxA == defenderIdx) {
        stopUnitMovement(unitA);
    }
    if (idxB == defenderIdx) {
        stopUnitMovement(unitB);
    }
    if (!UnitHasWaypoints(unitA) && !UnitHasWaypoints(unitB)) {
        swapUnitPositions(unitA->fieldPresence, unitB->fieldPresence);
        return;
    }
    if (UnitHasWaypoints(unitB)) {
        Unit *tmp = unitB;
        unitB = unitA;
        unitA = tmp;
    }
    setUnitFieldPos(unitB, unitA->fieldPresence->pos.x, unitA->fieldPresence->pos.y);

    fx32 prevX = unitA->fieldPresence->pos.x;
    fx32 prevY = unitA->fieldPresence->pos.y;
    fx32 savedSpeed = unitA->thinkState->moveSpeed;
    fx32 dummyDist;
    while (UnitHasWaypoints(unitA) && checkUnitCollision(unitA, unitB, &dummyDist)) {
        FieldPos nextPos;
        int nextDir;
        int nextWpIdx;
        unitA->thinkState->moveSpeed = FX32_ONE;
        stepUnitAlongPath(unitA, &nextPos, &nextDir, &nextWpIdx);
        if (prevX == nextPos.x && prevY == nextPos.z) {
            stopUnitMovement(unitA);
            break;
        }
        prevX = nextPos.x;
        unitA->fieldPresence->pos.x = prevX;
        prevY = nextPos.z;
        unitA->fieldPresence->pos.y = prevY;
        unitA->setDirection((u8)(nextDir & 7), FALSE);
        unitA->thinkState->waypointIdx = (u8)nextWpIdx;
    }

    unitA->thinkState->moveSpeed = savedSpeed;
    if (!UnitHasWaypoints(unitA)) {
        stopUnitMovement(unitA);
    }
    if (checkUnitCollision(unitA, unitB, &dummyDist)) {
        u16 angle;
        SUnitFieldPresence *fpB = unitB->fieldPresence;
        SUnitFieldPresence *fpA = unitA->fieldPresence;
        if (fpA->pos.x == fpB->pos.x && fpA->pos.y == fpB->pos.y) {
            angle = fpA->angle;
        } else {
            angle = FX_Atan2Idx(fpA->pos.y - fpB->pos.y, fpA->pos.x - fpB->pos.x);
        }
        fx32 dx = FX_Mul(FX_CosIdx(angle), FX32_CONST(12.0));
        fx32 dy = FX_Mul(FX_SinIdx(angle), FX32_CONST(12.0));
        unitA->fieldPresence->pos.x = unitB->fieldPresence->pos.x + dx;
        unitA->fieldPresence->pos.y = unitB->fieldPresence->pos.y + dy;
    }
}
#else
asm void CUtilGame::separateEncounterUnits(u16 unitNoA, u16 unitNoB)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r4, #0
    mov r10, r0
    mov r0, r1
    mov r5, r2
    mov r1, r4
    bl _Z18FindActiveUnitByNoti
    mov r6, r0
    mov r0, r5
    mov r1, r4
    bl _Z18FindActiveUnitByNoti
    mov r7, r0
    sub r8, r4, #1
    mov r0, r10
    mov r9, r8
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0x1c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #0
    cmpne r7, #0
    addeq sp, sp, #0x1c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    ldrsh r4, [r6, #0x94]
    ldrsh r5, [r7, #0x94]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    movs r11, r0
    beq L_9ED8
    bl _ZN13EncountRecord14getAttackerIdxEv
    mov r8, r0
    mov r0, r11
    bl _ZN13EncountRecord14getDefenderIdxEv
    mov r9, r0
    L_9ED8:
    cmp r8, r4
    bne L_9EE8
    cmp r9, r5
    beq L_9F0C
    L_9EE8:
    cmp r8, r5
    cmpeq r9, r4
    beq L_9F0C
    ldr r1, [r6, #0x84]
    ldr r2, [r7, #0x84]
    mov r0, r10
    bl _ZN9CUtilGame17swapUnitPositionsEP18SUnitFieldPresenceS1_
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    L_9F0C:
    cmp r4, r9
    bne L_9F20
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
    L_9F20:
    cmp r5, r9
    bne L_9F34
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
    L_9F34:
    mov r0, r6
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne L_9F6C
    mov r0, r7
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne L_9F6C
    ldr r1, [r6, #0x84]
    ldr r2, [r7, #0x84]
    mov r0, r10
    bl _ZN9CUtilGame17swapUnitPositionsEP18SUnitFieldPresenceS1_
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    L_9F6C:
    mov r0, r7
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    movne r0, r7
    movne r7, r6
    movne r6, r0
    ldr r1, [r6, #0x84]
    mov r0, r10
    ldmia r1, {r2, r3}
    mov r1, r7
    bl _ZN9CUtilGame15setUnitFieldPosEP4Unitll
    ldr r1, [r6, #0x84]
    ldr r0, [r6, #0x88]
    ldr r8, [r1]
    ldr r0, [r0, #0x10]
    ldr r9, [r1, #4]
    str r0, [sp, #4]
    mov r5, #0x1000
    add r4, sp, #8
    add r11, sp, #0x10
    b L_A03C
    L_9FC0:
    ldr r1, [r6, #0x88]
    mov r0, r10
    str r5, [r1, #0x10]
    mov r1, r6
    str r4, [sp]
    mov r2, r11
    add r3, sp, #0xc
    bl _ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_
    ldr r0, [sp, #0x10]
    cmp r8, r0
    ldreq r0, [sp, #0x14]
    cmpeq r9, r0
    bne L_A004
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
    b L_A068
    L_A004:
    ldr r8, [sp, #0x10]
    ldr r1, [r6, #0x84]
    mov r0, r6
    str r8, [r1]
    ldr r9, [sp, #0x14]
    ldr r1, [r6, #0x84]
    mov r2, #0
    str r9, [r1, #4]
    ldr r1, [sp, #0xc]
    and r1, r1, #7
    bl _ZN4Unit12setDirectionEhi
    ldr r1, [sp, #8]
    ldr r0, [r6, #0x88]
    strb r1, [r0, #0x84]
    L_A03C:
    mov r0, r6
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq L_A068
    mov r0, r10
    mov r1, r6
    mov r2, r7
    add r3, sp, #0x18
    bl _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
    cmp r0, #0
    bne L_9FC0
    L_A068:
    ldr r2, [r6, #0x88]
    ldr r1, [sp, #4]
    mov r0, r6
    str r1, [r2, #0x10]
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne L_A090
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
    L_A090:
    add r3, sp, #0x18
    mov r0, r10
    mov r1, r6
    mov r2, r7
    bl _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
    cmp r0, #0
    addeq sp, sp, #0x1c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r5, [r7, #0x84]
    ldr r2, [r6, #0x84]
    ldr r3, [r5]
    ldr r4, [r2]
    cmp r4, r3
    ldreq r1, [r2, #4]
    ldreq r0, [r5, #4]
    cmpeq r1, r0
    ldreqh r0, [r2, #0x18]
    beq L_A0EC
    ldr r2, [r2, #4]
    ldr r0, [r5, #4]
    sub r1, r4, r3
    sub r0, r2, r0
    bl FX_Atan2Idx
    L_A0EC:
    mov r0, r0, asr #4
    mov r1, r0, lsl #1
    add r0, r1, #1
    ldr r3, =FX_SinCosTable_
    mov r0, r0, lsl #1
    ldrsh r2, [r3, r0]
    mov r0, #0xc000
    mov r1, r1, lsl #1
    umull r8, r5, r2, r0
    ldrsh r1, [r3, r1]
    mov r2, r2, asr #0x1f
    ldr r4, [r7, #0x84]
    adds r8, r8, #0x800
    mla r5, r2, r0, r5
    umull r3, r2, r1, r0
    mov r1, r1, asr #0x1f
    adc r5, r5, #0
    mov r8, r8, lsr #0xc
    adds r3, r3, #0x800
    mla r2, r1, r0, r2
    ldr r1, [r4]
    orr r8, r8, r5, lsl #20
    ldr r0, [r6, #0x84]
    add r1, r8, r1
    str r1, [r0]
    ldr r0, [r7, #0x84]
    adc r2, r2, #0
    mov r3, r3, lsr #0xc
    ldr r1, [r0, #4]
    orr r3, r3, r2, lsl #20
    ldr r0, [r6, #0x84]
    add r1, r3, r1
    str r1, [r0, #4]
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CUtilGame::setUnitActionParamByNo(u16 unitNo, int param)
{
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit == NULL) {
        return FALSE;
    }
    if (param > 127) {
        param = 127;
    }
    if (param < -127) {
        param = -127;
    }
    unit->fieldPresence->actionParam = (s8)param;
    return TRUE;
}

void CUtilGame::assignUnitUniformNo(u16 unitNo, u8 uniformNo)
{
    int teamIdx;
    Unit *target = FindActiveUnitByNo(unitNo, FALSE);
    if (target == NULL || !target->isStatusFlag2() || uniformNo == 0) {
        return;
    }
    teamIdx = target->getTeamIdx();
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        Unit *other = GetUnit(i);
        if (other != NULL && other->isActive() && other->getUniformNo(TRUE) == uniformNo &&
            other->getTeamIdx() == teamIdx) {
            if (target->getUniformNo(TRUE) == 0) {
                other->setUniformNo(gLogicThink.findUnusedUniformNo(teamIdx, TRUE), TRUE);
            } else {
                other->setUniformNo(target->getUniformNo(TRUE), TRUE);
                target->setUniformNo(0, TRUE);
            }
        }
    }
    target->setUniformNo(uniformNo, TRUE);
}

BOOL CUtilGame::isUnitDefender(Unit *unit)
{
    if (gLogicThink.getUnitFormationPosType(unit) == 4 || gLogicThink.getUnitFormationPosType(unit) == 8) {
        return TRUE;
    }
    return FALSE;
}

BOOL CUtilGame::isUnitForward(Unit *unit)
{
    if (gLogicThink.getUnitFormationPosType(unit) == 2 || gLogicThink.getUnitFormationPosType(unit) == 5) {
        return TRUE;
    }
    return FALSE;
}

BOOL CUtilGame::isUnitMidfielder(Unit *unit)
{
    if (gLogicThink.getUnitFormationPosType(unit) == 3 || gLogicThink.getUnitFormationPosType(unit) == 6 ||
        gLogicThink.getUnitFormationPosType(unit) == 7) {
        return TRUE;
    }
    return FALSE;
}

int CUtilGame::getUnitPositionGroup(Unit *unit)
{
    if (unit == NULL) {
        return 0;
    }
    u8 pos = gLogicThink.getUnitFormationPosType(unit);
    switch (pos) {
    case 1:
        return 1;
    case 4:
    case 8:
        return 4;
    case 3:
    case 6:
    case 7:
        return 3;
    case 2:
    case 5:
        return 2;
    case 0:
    default:
        return pos;
    }
}

void CUtilGame::recordUserAppearances(void)
{
    SMatchRuleConfig *cfg = gLogicThink.getMatchRuleConfig();
    if (matchRecordsDisabled != 0) {
        return;
    }
    if (cfg->matchKind > 1) {
        return;
    }
    for (int i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isStatusFlag10() && IsUserTeam(unit->getTeamIdx())) {
            unit->incrementGamesPlayed();
        }
    }
}

#ifdef NONMATCHING
void CUtilGame::consumeUnitStamina(int costType, Unit *unit, const SCommandCostArg *arg)
{
    if (unit == NULL || costType < 0x17 || costType > 0x1F) {
        return;
    }
    s16 baseCost = getMatchCalcParam(costType);
    if (baseCost == 0) {
        return;
    }
    s16 cost;
    if (costType != 0x17) {
        int guts = getUnitEffectiveStat(7, unit);
        fx32 gutsFx = FX32_CONST(guts);
        fx32 factor = FX_Mul(gutsFx, -14) + 14 + FX32_ONE;
        fx32 costFx = FX_Mul(FX32_CONST(baseCost), factor);
        cost = (s16)((costFx + FX32_HALF) / FX32_ONE);
    }
    if (cost <= 0) {
        cost = 1;
    }
    switch (costType) {
    case 0x17:
        cost = baseCost;
        break;
    case 0x1E:
        if (arg != NULL) {
            SCommandInfo *cmdInfo = gLogicThink.getCommandInfo((u16)arg->cmdId);
            if (cmdInfo != NULL && cmdInfo->tpCost != 0) {
                fx32 extra = FX_Mul(FX32_CONST(cmdInfo->tpCost), 0x19A);
                cost = (s16)(cost + (extra + FX32_HALF) / FX32_ONE);
            }
        }
        break;
    case 0x1F:
        if (arg != NULL) {
            fx32 extra = FX_Mul(FX32_CONST(arg->staminaModifier), 0x19A);
            cost = (s16)(cost + (extra + FX32_HALF) / FX32_ONE);
        }
        break;
    }
    unit->setCurrentSt((s16)(unit->getCurrentSt() - cost));
}
#else
asm void CUtilGame::consumeUnitStamina(int costType, Unit *unit, const SCommandCostArg *arg)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    movs r7, r2
    mov r9, r0
    mov r8, r1
    mov r6, r3
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    cmp r8, #0x17
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    cmp r8, #0x1f
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    bl _ZN9CUtilGame17getMatchCalcParamEi
    movs r4, r0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    cmp r8, #0x17
    beq L_A594
    mov r0, r9
    mov r2, r7
    mov r1, #7
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble L_A4FC
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L_A508
    L_A4FC:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
    L_A508:
    bl _ffix
    mvn r2, #0
    sub r1, r2, #0xd
    umull r5, r3, r0, r1
    mla r3, r0, r2, r3
    mov r0, r0, asr #0x1f
    mla r3, r0, r1, r3
    adds r2, r5, #0x800
    adc r0, r3, #0
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r0, r1, #0xe
    add r5, r0, #0x1000
    cmp r4, #0
    mov r0, r4, lsl #0xc
    ble L_A55C
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L_A568
    L_A55C:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
    L_A568:
    bl _ffix
    smull r2, r1, r0, r5
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r1, r1, #0x800
    mov r0, r1, asr #0xb
    add r0, r1, r0, lsr #20
    mov r0, r0, lsl #4
    mov r5, r0, asr #0x10
    L_A594:
    sub r0, r8, #0x17
    cmp r5, #0
    movle r5, #1
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b L_A6A0
    L_A5AC:
    b L_A5D0
    b L_A6A0
    b L_A6A0
    b L_A6A0
    b L_A6A0
    b L_A6A0
    b L_A6A0
    b L_A5D8
    b L_A62C
    L_A5D0:
    mov r5, r4
    b L_A6A0
    L_A5D8:
    cmp r6, #0
    beq L_A6A0
    ldr r1, [r6]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEt
    cmp r0, #0
    ldrneb r0, [r0, #1]
    cmpne r0, #0
    beq L_A6A0
    cmp r0, #0
    mov r0, r0, lsl #0xc
    beq L_A61C
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L_A628
    L_A61C:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
    L_A628:
    b L_A664
    L_A62C:
    cmp r6, #0
    beq L_A6A0
    ldrsb r0, [r6, #6]
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble L_A658
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L_A664
    L_A658:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
    L_A664:
    bl _ffix
    ldr r1, =0x0000019A
    mov r2, r0, asr #0x1f
    umull r4, r3, r0, r1
    mla r3, r2, r1, r3
    adds r4, r4, #0x800
    adc r0, r3, #0
    mov r1, r4, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r1, r1, #0x800
    mov r0, r1, asr #0xb
    add r0, r1, r0, lsr #20
    add r0, r5, r0, asr #12
    mov r0, r0, lsl #0x10
    mov r5, r0, asr #0x10
    L_A6A0:
    mov r0, r7
    bl _ZN4Unit12getCurrentStEv
    sub r0, r0, r5
    mov r1, r0, lsl #0x10
    mov r0, r7
    mov r1, r1, asr #0x10
    bl _ZN4Unit12setCurrentStEs
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::consumeCommandStamina(Unit *unit, SCommandCostArg arg)
{
    SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(arg.cmdId);
    if (unit == NULL || cmdInfo == NULL) {
        return;
    }
    BOOL isHissatsu = (cmdInfo->category == 5 || cmdInfo->category == 6 || cmdInfo->category == 7 || cmdInfo->category == 8);
    if (!isHissatsu) {
        return;
    }
    consumeUnitStamina(0x1F, unit, &arg);
    if ((unit->skillsFlags & 0x04000000) && unit->getCurrentSt() >= getMatchCalcParam(0x18)) {
        consumeUnitStamina(0x18, unit, NULL);
    }
}
#else
asm void CUtilGame::consumeCommandStamina(Unit *unit, SCommandCostArg arg)
{
    stmfd sp!, {r0, r1, r2, r3}
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r4, r1
    mov r5, r0
    ldrsh r1, [sp, #0x20]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEt
    cmp r4, #0
    cmpne r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, lr}
    addeq sp, sp, #0x10
    bxeq lr
    ldrb r0, [r0]
    add r0, r0, #0xfb
    and r0, r0, #0xff
    cmp r0, #3
    movls r0, #1
    movhi r0, #0
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, lr}
    addeq sp, sp, #0x10
    bxeq lr
    add r3, sp, #0x20
    mov r0, r5
    mov r2, r4
    mov r1, #0x1f
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPK15SCommandCostArg
    ldr r0, [r4, #0x90]
    tst r0, #0x4000000
    ldmeqfd sp!, {r3, r4, r5, r6, r7, lr}
    addeq sp, sp, #0x10
    bxeq lr
    mov r0, r4
    bl _ZN4Unit12getCurrentStEv
    mov r6, #0x18
    mov r7, r0
    mov r0, r5
    mov r1, r6
    bl _ZN9CUtilGame17getMatchCalcParamEi
    cmp r7, r0
    ldmltfd sp!, {r3, r4, r5, r6, r7, lr}
    addlt sp, sp, #0x10
    bxlt lr
    mov r0, r5
    mov r1, r6
    mov r2, r4
    mov r3, #0
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPK15SCommandCostArg
    ldmfd sp!, {r3, r4, r5, r6, r7, lr}
    add sp, sp, #0x10
    bx lr
}
#endif
