#include "CWirelessOpponentMenu.hpp"
#include "CLogicThink.hpp"

extern u32 gPlayTeamAverageLevel;

#ifdef NONMATCHING
#include "RouteOpponentList.hpp"

#pragma opt_rotateloops off
void CWirelessOpponentMenu::buildRouteOpponents()
{
    if (gGameData.isWirelessMatch && !gWirelessUtil.isHost)
        return;
    buildOpponentList(*this, gWirelessOpponentMenuFolder);
}
#pragma opt_rotateloops reset
#endif

int CWirelessOpponentMenu::getOpponentTeam(int cell)
{
    int index = columns[cell / 5][(firstRow + cell % 5) % rowCount];
    return !index ? 0 : teams[index - 1];
}

int CWirelessOpponentMenu::getOpponentLevel(int cell)
{
    int index = columns[cell / 5][(firstRow + cell % 5) % rowCount];
    if (!index)
        return 0;
    SGameRecord record;
    if (!gLogicThink.readGameRecord(matches[index - 1], &record))
        return 1;
    return resolveLevel(record.enemyLevelType, record.enemyLevel);
}

int CWirelessOpponentMenu::resolveLevel(int type, int level)
{
    if (!type)
        level += gPlayTeamAverageLevel;
    if (level <= 0)
        level = 1;
    if (level > 99)
        level = 99;
    return level;
}
