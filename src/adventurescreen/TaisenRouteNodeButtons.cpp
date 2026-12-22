// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

#pragma opt_common_subs off
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::createNodeButtons(int pageIndex)
{
    gSprButtonCtrl->removeGroup(5);
    for (int i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]) || pageIndex != nodes[i].page)
            continue;
        SButton *button = gSprButtonCtrl->addPlaneButton(5, i + 11, 0, 100);
        if (button)
            button->setBounds(nodes[i].x + 4 - pageOffsets[pageIndex].x, nodes[i].y + 4 - pageOffsets[pageIndex].y, 32, 32);
    }
}
#pragma opt_rotateloops reset
#pragma opt_common_subs reset
