// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::destroyGroup(TaisenRoutePlaneGroup *group)
{
    for (int i = 0; i < 32; ++i) {
        if (group->planes[i] > 0)
            g3DPlaneCtrl->destroy(group->planes[i]);
    }
    MI_CpuFill8(group, 0, sizeof(*group));
}
#pragma opt_rotateloops reset
