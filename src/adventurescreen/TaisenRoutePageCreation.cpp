// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma opt_common_subs off
#pragma opt_rotateloops off
#pragma opt_propagation off
void CMainAdventureScreenTaisenRoute::createPageBuffer(int pageIndex)
{
    int buffer = activeMap ^ 1;
    destroyPageBuffer(buffer);
    mapPlanes[buffer] = g3DPlaneCtrl->create(pageNodeCounts[pageIndex] + 1, true);
    int part = 1;
    for (int i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]) || pageIndex != nodes[i].page)
            continue;
        g3DPlaneCtrl->setDepth(mapPlanes[buffer], part, 600);
        s16 x = nodes[i].x - pageOffsets[pageIndex].x + 4;
        s16 y = nodes[i].y - pageOffsets[pageIndex].y + 4;
        g3DPlaneCtrl->setPos(mapPlanes[buffer], part, x, y);
        ++part;
    }
    positionMarkers(pageIndex, buffer);
    mapLoaded[buffer] = FALSE;
}

#pragma opt_propagation reset
#pragma opt_rotateloops reset
#pragma opt_common_subs reset
