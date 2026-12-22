// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma opt_common_subs off
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::positionMarkers(int pageIndex, int buffer)
{
    if (!mapPlanes[buffer])
        return;
    int part = 1;
    for (int i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]) || pageIndex != nodes[i].page)
            continue;
        if (i && !hasMarkerLink(i))
            g3DPlaneCtrl->setPos(mapPlanes[buffer], part, 256, 192);
        ++part;
    }
}

#pragma opt_rotateloops reset
#pragma opt_common_subs reset
