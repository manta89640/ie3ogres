// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "KanpekiNoDaishou.hpp"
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
void _ZN11CLogicThink14getCommandInfoEi(void);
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
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv(void);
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
            fx32 x = pos[0];
            fx32 z = pos[1];
            outPos->x = x;
            outPos->z = z;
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

SThinkActionData *CUtilGame::getUnitThinkActionData(Unit *unit)
{
    return &gLogicThink.actionTable[unit->getThinkAction()];
}

int CUtilGame::collectActiveMatchUnits(Unit *refUnit, u16 *outUnitIds, int maxCount, u32 filterFlags, BOOL stripFlags)
{
    int i;
    if (outUnitIds == NULL) {
        return 0;
    }
    int count = 0;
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

int CUtilGame::collectTeamRosterUnits(int teamIdx, u16 *outUnitIds, int maxCount, BOOL stripFlags, int sortMode)
{
    int i;
    if (outUnitIds == NULL) {
        return 0;
    }
    int count = 0;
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
    return thinkManager->getUnitTable()[slot];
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
    int i;
    int j;
    fx32 dists[22];
    for (i = 0; i < 22; i++) {
        Unit *unit = getThinkUnitBySlot(i);
        if (unit != NULL) {
            dists[i] = calcFieldDistance(unit->fieldPresence, &gBall.pos);
        } else {
            dists[i] = FX32_CONST(10000.0);
        }
        outSlots[i] = (u8)i;
    }
    for (i = 0; i < 21; i++) {
        for (j = i + 1; j < 22; j++) {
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
    return thinkManager->getUnitTable()[teamIdx * 11 + memberIdx];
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

#pragma optimization_level 2
BOOL CUtilGame::giveBallToUnitByNo(u16 unitNo)
{
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit == NULL) {
        return FALSE;
    }
    if (unit->fieldPresence != NULL) {
        unit->fieldPresence->flags &= 0xEFFF;
    }
    if (unit->fieldPresence != NULL) {
        gBall.pos.x = unit->fieldPresence->pos.x;
        gBall.pos.y = unit->fieldPresence->pos.y;
    } else {
        gBall.pos.x = 0;
        gBall.pos.y = 0;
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
#pragma optimization_level reset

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
        ball->pos.x += x - oldX;
        ball->pos.y += y - oldY;
    }
}

void CUtilGame::setUnitFieldPosByNo(u16 unitNo, fx32 x, fx32 y)
{
    setUnitFieldPos(FindActiveUnitByNo(unitNo, FALSE), x, y);
}

#pragma opt_common_subs off
void CUtilGame::setUnitFieldPosPercent(u16 unitNo, int xPct, int yPct)
{
    const stRectFx32 *bounds = &gFieldBounds;
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit == NULL) {
        return;
    }
    fx32 x = bounds->x0;
    fx32 y = bounds->z0;
    if (xPct >= 0) {
        x += (xPct * (bounds->x1 - bounds->x0)) / 100;
    } else {
        x -= ((-xPct) * (bounds->x1 - bounds->x0)) / 100;
    }
    if (yPct >= 0) {
        y += (yPct * (bounds->z1 - bounds->z0)) / 100;
    } else {
        y -= ((-yPct) * (bounds->z1 - bounds->z0)) / 100;
    }
    setUnitFieldPos(unit, x, y);
}
#pragma opt_common_subs reset

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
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
#pragma opt_common_subs reset
#pragma optimization_level reset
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
#pragma optimization_level 2
#pragma opt_common_subs off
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
#pragma opt_common_subs reset
#pragma optimization_level reset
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

void CUtilGame::separateEncounterUnits(u16 unitNoA, u16 unitNoB)
{
    Unit *unitA = FindActiveUnitByNo(unitNoA, FALSE);
    Unit *unitB = FindActiveUnitByNo(unitNoB, FALSE);
    int idxA;
    int idxB;
    int attackerIdx = -1;
    int defenderIdx = -1;
    if (isEventPlaying()) {
        return;
    }
    if (unitA == NULL || unitB == NULL) {
        return;
    }
    idxA = unitA->companionIdx;
    idxB = unitB->companionIdx;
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
    fx32 savedSpeed = unitA->thinkState->moveSpeed;
    fx32 prevY = unitA->fieldPresence->pos.y;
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
        fx32 bx;
        fx32 ax;
        SUnitFieldPresence *fpB = unitB->fieldPresence;
        SUnitFieldPresence *fpA = unitA->fieldPresence;
        bx = fpB->pos.x;
        ax = fpA->pos.x;
        if (ax == bx && fpA->pos.y == fpB->pos.y) {
            angle = fpA->angle;
        } else {
            angle = FX_Atan2Idx(fpA->pos.y - fpB->pos.y, ax - bx);
        }
        fx32 dx = FX_Mul(FX_CosIdx(angle), FX32_CONST(12.0));
        fx32 dy = FX_Mul(FX_SinIdx(angle), FX32_CONST(12.0));
        unitA->fieldPresence->pos.x = dx + unitB->fieldPresence->pos.x;
        unitA->fieldPresence->pos.y = dy + unitB->fieldPresence->pos.y;
    }
}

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

void CUtilGame::consumeUnitStamina(int costType, Unit *unit, const void *arg)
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
    case 0x18:
    case 0x19:
    case 0x1A:
    case 0x1B:
    case 0x1C:
    case 0x1D:
        break;
    case 0x1E:
        if (arg != NULL) {
            SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(*(const int *)arg);
            if (cmdInfo != NULL && cmdInfo->tpCost != 0) {
                fx32 extra = FX_Mul(FX32_CONST(cmdInfo->tpCost), 0x19A);
                cost = (s16)(cost + (extra + FX32_HALF) / FX32_ONE);
            }
        }
        break;
    case 0x1F:
        if (arg != NULL) {
            fx32 extra = FX_Mul(FX32_CONST(((const s8 *)arg)[6]), 0x19A);
            cost = (s16)(cost + (extra + FX32_HALF) / FX32_ONE);
        }
        break;
    }
    cost = (s16)KanpekiNoDaishou::staminaCost(unit, costType, cost);
    unit->setCurrentSt((s16)(unit->getCurrentSt() - cost));
}

void CUtilGame::consumeCommandStamina(Unit *unit, s16 cmdId, ...)
{
    SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(cmdId);
    if (unit == NULL || cmdInfo == NULL) {
        return;
    }
    BOOL isHissatsu = (cmdInfo->category == 5 || cmdInfo->category == 6 || cmdInfo->category == 7 || cmdInfo->category == 8);
    if (!isHissatsu) {
        return;
    }
    consumeUnitStamina(0x1F, unit, &cmdId);
    if ((unit->skillsFlags & 0x04000000) && unit->getCurrentSt() >= getMatchCalcParam(0x18)) {
        consumeUnitStamina(0x18, unit, NULL);
    }
}
