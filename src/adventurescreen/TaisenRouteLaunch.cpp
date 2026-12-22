// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "CScreenManager.hpp"
#include "CLogicThink.hpp"
// clang-format on

extern u8 gTaisenRouteIndex;

void CMainAdventureScreenTaisenRoute::launchMatch()
{
    phase = 6;
    manager->fadeMainBlack();
    exitAction = 2;
    gLogicThink.setRouteMatch(nodes[selectedNode].matchNo);
    gRouteMatchState.practice.clearCondition = nodes[selectedNode].clearConditionId;
    gRouteMatchState.practice.matchNo = nodes[selectedNode].matchNo;
    gRouteSaveState.match.practice.placeNo = gTaisenRouteIndex;
}
