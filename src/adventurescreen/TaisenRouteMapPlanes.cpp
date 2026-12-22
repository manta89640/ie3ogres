// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::positionMapPlanes()
{
    if (mapPlanes[activeMap])
        g3DPlaneCtrl->setPos(mapPlanes[activeMap], pageOffsets[page].x - scrollX, pageOffsets[page].y - scrollY);
    if (mapPlanes[activeMap ^ 1])
        g3DPlaneCtrl->setPos(mapPlanes[activeMap ^ 1], pageOffsets[targetPage].x - scrollX, pageOffsets[targetPage].y - scrollY);
}
