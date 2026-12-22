// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#ifdef NONMATCHING
int CMainAdventureScreenTaisenRoute::getMenuGroup(int mode)
{
    switch (mode) {
    case 0: return 0;
    case 1:
    case 2:
    case 3:
    case 4: return 1;
    }
    return -1;
}
#endif

#pragma opt_lifetimes off
#pragma opt_rotateloops off
#pragma opt_common_subs off
void CMainAdventureScreenTaisenRoute::updateMenuColors()
{
    int i, j;
    int active = getMenuGroup(cursorMode);
    if (active < 0)
        return;
    TaisenRoutePlaneGroup *group = &groups[active];
    for (i = 0; i < 32; ++i) {
        if (group->planes[i] > 0)
            g3DPlaneCtrl->setColorMask(group->planes[i], GX_RGB(31, 31, 31));
    }
    u16 color = GX_RGB(16, 16, 16);
    if (active <= 0)
        color = GX_RGB(31, 31, 31);
    if (mapPlanes[0])
        g3DPlaneCtrl->setColorMask(mapPlanes[0], color);
    if (mapPlanes[1])
        g3DPlaneCtrl->setColorMask(mapPlanes[1], color);
    for (j = active - 1; j >= 0; --j) {
        group = &groups[j];
        for (i = 0; i < 32; ++i) {
            if (group->planes[i] <= 0 || group->planes[i] == markerPlane)
                continue;
            if (groups[0].planes[i] == pageDecorations[0] && cursorMode != 1 && cursorMode != 2 && cursorMode != 3)
                continue;
            g3DPlaneCtrl->setColorMask(group->planes[i], GX_RGB(16, 16, 16));
        }
    }
}
#pragma opt_rotateloops reset
#pragma opt_common_subs reset
#pragma opt_lifetimes reset
