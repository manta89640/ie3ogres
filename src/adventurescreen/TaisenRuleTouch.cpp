// clang-format off
#include "CTeamTacticsTable.hpp"
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprAnimCtrl.hpp"
#include "CSprButtonCtrl.hpp"
#include "CLogicThink.hpp"
#include "CRpgWorld.hpp"
// clang-format on

struct RouteBattleStats
{
    u8 settings[0xf4];
    u16 battleCount;
};

extern RouteBattleStats gRouteBattleStats;

#pragma opt_propagation off
void CMainAdventureScreenTaisenRule::updateTP(TPData *tp)
{
    BOOL mode = FALSE;
    if (gSprAnimCtrl->isBusy() || phase != 5)
        return;
    switch (gSprButtonCtrl->handleTouch(tp, mode)) {
    case 1:
        pressButton(gSprButtonCtrl->getFocusedId());
        break;
    case 2:
        releaseButton(gSprButtonCtrl->getFocusedId());
        break;
    }
}

#pragma opt_propagation reset

void CMainAdventureScreenTaisenRule::prepareMatch()
{
    gRpgWorld.setScriptResult(255, 0);
    gLogicThink.applyGameRecord(gLogicThink.getRouteMatch());
    u16 count = gRouteBattleStats.battleCount + 1;
    if (count > 9999)
        count = 9999;
    CLogicThink::SetRouteBattleCount(&gTeamTacticsTable, count);
    exitAction = 2;
}

#ifdef NONMATCHING
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRule::refreshTeamButtons()
{
    if (lastTeam == teamChoice)
        return;
    for (int i = 0; i < 5; ++i) {
        int base;
        switch (i) {
        case 0:
        case 1:
        case 2:
            base = i * 3;
            break;
        default:
            base = (i - 3) * 3;
            break;
        }
        g3DPlaneCtrl->setGraphicIdx(teamButtons[i], 1, i == teamChoice ? base + 1 : base + 2, false);
    }
    lastTeam = teamChoice;
}
#pragma opt_rotateloops reset
#endif
