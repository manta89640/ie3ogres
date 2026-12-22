// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenRoute::rebuildMenu(int mode)
{
    gSprButtonCtrl->removeGroup(2);
    gSprButtonCtrl->removeGroup(3);
    gSprButtonCtrl->removeGroup(4);
    gSprButtonCtrl->removeGroup(5);
    gSprButtonCtrl->removeGroup(6);
    gSprButtonCtrl->removeGroup(7);
    releaseNoticeTexture();
    switch (mode) {
    case 0:
        destroyGroup(&groups[1]);
        destroyGroup(&groups[2]);
        buildMap(&groups[0]);
        break;
    case 1:
        destroyGroup(&groups[2]);
        buildConfirmation(&groups[1], 34, 48, 72, 176, 72, 176, 96);
        break;
    case 2:
        destroyGroup(&groups[2]);
        buildConfirmation(&groups[1], 33, 24, 72, 176, 72, 176, 96);
        break;
    case 3:
        destroyGroup(&groups[2]);
        buildRecruitDialog(&groups[1], 36, 16, 56, 104, 103);
        break;
    case 4:
        destroyGroup(&groups[2]);
        buildNotice(&groups[1], 37, 16, 48);
        break;
    }
}
