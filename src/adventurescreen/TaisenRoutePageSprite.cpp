// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::releasePageSprite(int index)
{
    if (sprites[index]) {
        g3DPlaneCtrl->file.release(sprites[index]);
        sprites[index] = 0;
        pageResident[index] = FALSE;
    }
}
