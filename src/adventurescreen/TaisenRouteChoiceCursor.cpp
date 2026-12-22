// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma optimization_level 2
void CMainAdventureScreenTaisenRoute::positionChoiceCursor(BOOL first, BOOL second)
{
    s16 x, y;
    if (first) {
        x = choices[0].x;
        y = choices[0].y;
    } else {
        x = 256;
        y = 192;
    }
    g3DPlaneCtrl->setPos(choicePlanes[0], 1, x, y);
    if (second) {
        x = choices[1].x;
        y = choices[1].y;
    } else {
        x = 256;
        y = 192;
    }
    g3DPlaneCtrl->setPos(choicePlanes[1], 1, x, y);
}

#pragma optimization_level reset
