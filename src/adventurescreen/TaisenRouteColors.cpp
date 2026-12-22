// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::dimMap()
{
    for (int i = 0; i < 32; ++i) {
        int plane = groups[0].planes[i];
        if (plane > 0 && markerPlane != plane && arrowPlanes[0] != plane && arrowPlanes[1] != plane &&
            arrowPlanes[2] != plane && arrowPlanes[3] != plane)
            g3DPlaneCtrl->setColorMask(plane, GX_RGB(22, 22, 22));
    }
    if (mapPlanes[0])
        g3DPlaneCtrl->setColorMask(mapPlanes[0], GX_RGB(22, 22, 22));
    if (mapPlanes[1])
        g3DPlaneCtrl->setColorMask(mapPlanes[1], GX_RGB(22, 22, 22));
}

void CMainAdventureScreenTaisenRoute::restoreMapColors()
{
    for (int i = 0; i < 32; ++i) {
        if (groups[0].planes[i] > 0)
            g3DPlaneCtrl->setColorMask(groups[0].planes[i], GX_RGB(31, 31, 31));
    }
    if (mapPlanes[0])
        g3DPlaneCtrl->setColorMask(mapPlanes[0], GX_RGB(31, 31, 31));
    if (mapPlanes[1])
        g3DPlaneCtrl->setColorMask(mapPlanes[1], GX_RGB(31, 31, 31));
}
#pragma opt_rotateloops reset
