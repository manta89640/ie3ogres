// clang-format off
#include "CLogicThink.hpp"
// clang-format on

void CLogicThink::setRouteMatch(u16 matchNo)
{
    routeMatchNo = matchNo;
}

u16 CLogicThink::getRouteMatch()
{
    return routeMatchNo;
}

BOOL CLogicThink::meetsRouteCondition(u8 condition, Unit **members, int count)
{
    if (!condition)
        return TRUE;
    if (condition >= 7 && condition <= 8) {
        for (int i = 0; i < count; ++i) {
            int level = getUnitParam(members[i], UNIT_PARAM_LEVEL, 0);
            int limits[] = { 35, 50 };
            if (limits[condition - 7] < level)
                return FALSE;
        }
    } else if (condition >= 5 && condition <= 6) {
        for (int i = 0; i < count; ++i) {
            if (condition - 4 == members[i]->base.gender)
                return FALSE;
        }
    } else if (condition >= 1 && condition <= 4) {
        for (int i = 0; i < count; ++i) {
            if (condition != members[i]->base.element)
                return FALSE;
        }
    } else if (condition >= 9 && condition <= 10) {
        for (int i = 0; i < count; ++i) {
            for (int slot = 0; slot < 6; ++slot) {
                int id = members[i]->getSaveData()->spCmd_[slot];
                if (!id)
                    continue;
                SCommandInfo *command = gLogicThink.getCommandInfo(id);
                if (!command)
                    continue;
                if (condition == 9) {
                    if (command->category == 7)
                        return FALSE;
                } else if (condition == 10 && command->category == 8) {
                    return FALSE;
                }
            }
        }
    }
    return TRUE;
}
