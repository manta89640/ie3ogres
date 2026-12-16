// clang-format off
#include "init/arm9_init.hpp"
#include "CThinkManagerMini.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
// clang-format on

CThinkManagerMini::CThinkManagerMini()
{
}

CThinkManagerMini::~CThinkManagerMini()
{
}

void CThinkManagerMini::clearUnits(void)
{
    CThinkManager::clearUnits();
}

BOOL CThinkManagerMini::isAttackingUnit(Unit *unit)
{
    int rule = GetMiniBattleRule();
    if (rule == 10) {
        return IsUserTeam(GetUnitTeamIdx(unit)) != FALSE;
    }
    if (rule == 11) {
        return IsUserTeam(GetUnitTeamIdx(unit)) == FALSE;
    }
    return CThinkManager::isAttackingUnit(unit);
}

BOOL CThinkManagerMini::isAttackingTeam(int teamIdx)
{
    int rule = GetMiniBattleRule();
    if (rule == 10) {
        return IsUserTeam(teamIdx) != FALSE;
    }
    if (rule == 11) {
        return IsUserTeam(teamIdx) == FALSE;
    }
    return TRUE;
}

BOOL CThinkManagerMini::isFullMatch(void)
{
    return FALSE;
}
