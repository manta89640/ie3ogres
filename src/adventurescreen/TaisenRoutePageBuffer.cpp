// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::destroyPageBuffer(int buffer)
{
    if (mapPlanes[buffer]) {
        g3DPlaneCtrl->destroy(mapPlanes[buffer]);
        mapPlanes[buffer] = 0;
    }
}
