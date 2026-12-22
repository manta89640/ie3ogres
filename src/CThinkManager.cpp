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

#pragma push
#pragma opt_common_subs off
#pragma opt_propagation off
#pragma opt_rebuildconditionals off
BOOL CThinkManager::shouldEndPeriod(int playState, int ballZone)
{
    int period = gGameData.getMatchPeriod();
    int index = period - 1;
    BOOL timeUp = gGameData.matchTime >= gGameData.halfTimeLimits[index];
    if (playState != 0 || ballZone != 0 || gBall.isInSpecialState() || gBall.isInFlight()) {
        timeUp = FALSE;
    }

    BOOL matchEnding = gUtilGame->isMatchEnding();
    if (gUtilGame->hasTeamWon(0, matchEnding) || gUtilGame->hasTeamWon(1, matchEnding)) {
        return TRUE;
    }
    if (gUtilGame->isPenaltyShootoutPhase()) {
        return FALSE;
    }
    return timeUp;
}
#pragma pop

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
