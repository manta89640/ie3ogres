// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CScreenManager.hpp"
// clang-format on

extern const char gTaisenRouteHiddenTeamName[];
extern const char gTaisenRouteHiddenOpponentName[];

#pragma opt_common_subs off
void CMainAdventureScreenTaisenRoute::positionCursor()
{
    g3DPlaneCtrl->setPos(markerPlane, 2, -256, 0);
    g3DPlaneCtrl->setPos(cursorPlane, 1, -256, 0);
    if (!scrolling)
        g3DPlaneCtrl->setPos(cursorPlane, 1, nodes[selectedNode].x - scrollX, nodes[selectedNode].y - scrollY);
}

#pragma opt_common_subs reset

void CMainAdventureScreenTaisenRoute::updateDetailsPanel()
{
    BOOL revealed = hasMarkedAccess(selectedNode);
    display.panel = nodes[selectedNode].kind;
    display.matchNo = nodes[selectedNode].resultIndex;
    display.showSecondTeam = usesSecondRecruit(selectedNode);
    if (revealed) {
        MI_CpuCopy8(nodes[selectedNode].name, display.teamName, 22);
        MI_CpuCopy8(nodes[selectedNode].secondName, display.secondTeamName, 22);
        display.showOpenCondition = FALSE;
        display.conditionId = nodes[selectedNode].clearConditionId;
    } else {
        MI_CpuCopy8(gTaisenRouteHiddenTeamName, display.teamName, 11);
        MI_CpuCopy8(gTaisenRouteHiddenOpponentName, display.secondTeamName, 11);
        if (hasMetOpenCondition(selectedNode)) {
            display.showOpenCondition = TRUE;
            display.conditionId = nodes[selectedNode].openConditionId;
        } else {
            display.showOpenCondition = FALSE;
            display.conditionId = -1;
        }
    }
    manager->transferSub(&display);
    display.forceRefresh = FALSE;
}
