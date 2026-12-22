// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma opt_common_subs off
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::bindMapPage(int pageIndex, int buffer)
{
    if (mapLoaded[buffer])
        return;
    int part = 1;
    for (unsigned i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]) || pageIndex != nodes[i].page)
            continue;
        g3DPlaneCtrl->setTex(mapPlanes[buffer], part, nodeSprites[i]);
        g3DPlaneCtrl->setGraphicIdx(mapPlanes[buffer], part, 0, false);
        ++part;
    }
    mapLoaded[buffer] = TRUE;
}
#pragma opt_rotateloops reset
#pragma opt_common_subs reset
