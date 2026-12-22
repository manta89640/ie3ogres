// clang-format off
#include "init/arm9_init.hpp"
#include "CThinkManager.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
// clang-format on

CThinkManager::CThinkManager() : logicThink(NULL)
{
}

CThinkManager::~CThinkManager()
{
}

#ifdef NONMATCHING
BOOL CThinkManager::isThinkDisabled(int arg1, int arg2)
{
    int period = gGameData.getMatchPeriod();
    BOOL timeUp = (gGameData.matchTime >= gGameData.halfTimeLimits[period - 1]);
    if (arg1 != 0 || arg2 != 0 || gBall.isInSpecialState() || gBall.isInFlight()) {
        timeUp = FALSE;
    }

    int timer = gUtilGame->getMatchActionTimer();
    if (gUtilGame->hasActiveShootOrEvent(0, timer) || gUtilGame->hasActiveShootOrEvent(1, timer)) {
        return TRUE;
    }
    if (gUtilGame->isPenaltyShootoutPhase()) {
        return FALSE;
    }
    return timeUp;
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN9CUtilGame19getMatchActionTimerEv(void);
extern "C" void _ZN9CUtilGame21hasActiveShootOrEventEii(void);
extern "C" void _ZN9CUtilGame22isPenaltyShootoutPhaseEv(void);

asm BOOL CThinkManager::isThinkDisabled(int arg1, int arg2)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r0, =gGameData
    mov r6, #0
    ldrb r3, [r0, #0x8f]
    cmp r3, #2
    movls r4, #1
    bls _done_period
    cmp r3, #3
    blo _phase_6
    cmp r3, #5
    movls r4, #2
    bls _done_period
_phase_6:
    ldrb r3, [r0, #0x8f]
    cmp r3, #6
    blo _phase_9
    cmp r3, #8
    movls r4, #3
    bls _done_period
_phase_9:
    ldrb r3, [r0, #0x8f]
    cmp r3, #9
    blo _phase_12
    cmp r3, #0xb
    movls r4, #4
    bls _done_period
_phase_12:
    ldrb r3, [r0, #0x8f]
    cmp r3, #0xc
    blo _phase_none
    cmp r3, #0xe
    movls r4, #5
    bls _done_period
_phase_none:
    mvn r4, #0
_done_period:
    ldr r3, =gGameData + 8
    sub r5, r4, #1
    ldr r4, [r0, #4]
    ldr r0, [r3, r5, lsl #2]
    cmp r4, r0
    movhs r4, #1
    movlo r4, #0
    cmp r1, #0
    cmpeq r2, #0
    bne _clear_timeup
    ldr r0, =gBall
    ldrb r0, [r0, #0x5b]
    tst r0, #2
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne _clear_timeup
    ldr r0, =gBall
    ldrb r0, [r0, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq _check_util
_clear_timeup:
    mov r4, #0
_check_util:
    ldr r5, =gUtilGame
    ldr r0, [r5]
    bl _ZN9CUtilGame19getMatchActionTimerEv
    mov r7, r0
    ldr r0, [r5]
    mov r1, r6
    mov r2, r7
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    bne _ret_true
    ldr r0, [r5]
    mov r2, r7
    mov r1, #1
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    beq _check_cutscene
_ret_true:
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_check_cutscene:
    ldr r0, [r5]
    bl _ZN9CUtilGame22isPenaltyShootoutPhaseEv
    cmp r0, #0
    movne r0, r6
    moveq r0, r4
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
// clang-format on
#endif // NONMATCHING

void CThinkManager::rebuildUnitTable(void)
{
    int i;
    int homeCount = 0;
    int awayCount = 0;

    if (this->units == NULL) {
        return;
    }
    MI_CpuFill8(this->units, 0, sizeof(this->units));

    for (i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit == NULL) {
            continue;
        }
        if (!unit->isActive()) {
            continue;
        }
        if (!unit->isOnField()) {
            continue;
        }
        int slot;
        if (GetUnitTeamIdx(unit) == 0) {
            slot = homeCount;
            homeCount++;
        } else {
            slot = awayCount + 11;
            awayCount++;
        }
        this->units[slot] = unit;
        if (unit->thinkState != NULL) {
            unit->thinkState->thinkSlot = slot;
        }
    }
}

Unit *CThinkManager::getUnitBySlot(int slot)
{
    return this->units[slot];
}

Unit *CThinkManager::getTeamUnit(int teamIdx, int memberIdx)
{
    return this->units[teamIdx * 11 + memberIdx];
}

void CThinkManager::clearUnits(void)
{
    MI_CpuFill8(this->units, 0, sizeof(this->units));
}

BOOL CThinkManager::isSpecialRuleEnabled(void)
{
    return this->logicThink->getCurrentBattleInfo()->isSpecialRuleEnabled();
}

BOOL CThinkManager::isDefaultRuleEnabled(void)
{
    return this->logicThink->getCurrentBattleInfo()->isDefaultRuleEnabled();
}

BOOL CThinkManager::isSecondaryRuleEnabled(void)
{
    return this->isSpecialRuleEnabled();
}

BOOL CThinkManager::isAttackingUnit(Unit *unit)
{
    if (gBall.ownerUnitIdx >= 0) {
        return IsSameTeam(gBall.ownerUnitIdx, unit->companionIdx) != FALSE;
    }
    if (gBall.lastOwnerUnitIdx >= 0) {
        return IsSameTeam(gBall.lastOwnerUnitIdx, unit->companionIdx) != FALSE;
    }
    return FALSE;
}

BOOL CThinkManager::isInPenaltyArea(int teamIdx, const FieldPos *pos)
{
    return FieldRectContains(GetPenaltyArea(teamIdx), pos);
}

BOOL CThinkManager::clampOutsidePenaltyArea(int teamIdx, const FieldPos *pos, FieldPos *outPos)
{
    const FieldRect *rect = GetPenaltyArea(teamIdx);
    if (FieldRectContains(rect, pos)) {
        fx32 edgeZ;
        fx32 clampedZ;
        if (teamIdx == 0) {
            edgeZ = rect->minZ;
            clampedZ = edgeZ - FX32_CONST(6.0);
        } else {
            edgeZ = rect->maxZ;
            clampedZ = edgeZ + FX32_CONST(6.0);
        }

        fx32 distMinX = MATH_ABS(rect->minX - pos->x);
        fx32 distMaxX = MATH_ABS(rect->maxX - pos->x);
        fx32 distZ = MATH_ABS(edgeZ - pos->z);

        if (distMinX < distMaxX && distMinX < distZ) {
            outPos->x = rect->minX - FX32_CONST(6.0);
            outPos->z = pos->z;
        } else if (distMaxX < distMinX && distMaxX < distZ) {
            outPos->x = rect->minX + FX32_CONST(6.0);
            outPos->z = pos->z;
        } else {
            outPos->x = pos->x;
            outPos->z = clampedZ;
        }
        return TRUE;
    }
    return FALSE;
}

BOOL CThinkManager::isWithinGoalRange(int teamIdx, const FieldPos *pos, int percent)
{
    const FieldPos *goal = GetGoalCenter(teamIdx);
    fx32 dx = (pos->x - goal->x) >> 4;
    fx32 dz = (pos->z - goal->z) >> 4;
    fx32 dx2 = FX_Mul(dx, dx);
    fx32 dz2 = FX_Mul(dz, dz);
    fx32 dist = FX_Sqrt(dx2 + dz2);
    BOOL result = FALSE;
    if ((percent * 0x36E66) / 100 > (dist << 4)) {
        result = TRUE;
    }
    return result;
}

BOOL CThinkManager::isInGoalArea(int teamIdx, const FieldPos *pos)
{
    const FieldRect *rect = teamIdx == 0 ? &gGoalAreaHome : &gGoalAreaAway;
    return FieldRectContains(rect, pos);
}

BOOL CThinkManager::isAttackingTeam(int teamIdx)
{
    (void)teamIdx;
    return TRUE;
}

void CThinkManager::setLogicThink(CLogicThink *logicThink)
{
    this->logicThink = logicThink;
}

BOOL CThinkManager::isFullMatch(void)
{
    return TRUE;
}
