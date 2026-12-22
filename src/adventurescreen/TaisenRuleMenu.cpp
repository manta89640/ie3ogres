// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenRule::resetMenu(int mode)
{
    gSprButtonCtrl->removeGroup(3);
    gSprButtonCtrl->removeGroup(4);
    gSprButtonCtrl->removeGroup(5);
    gSprButtonCtrl->removeGroup(6);
    gSprButtonCtrl->removeGroup(7);
    gSprButtonCtrl->removeGroup(10);
    gSprButtonCtrl->removeGroup(11);
    gSprButtonCtrl->removeGroup(12);
    gSprButtonCtrl->removeGroup(13);
    gSprButtonCtrl->removeGroup(8);
    gSprButtonCtrl->removeGroup(9);
    lastTeam = 5;
    lastSavedTeam = 4;
    releaseNoticeTexture();
    switch (mode) {
    case 0:
        destroyGroup(&groups[1]);
        buildTeamMenu(&groups[0]);
        break;
    case 1:
        buildConfirmation(&groups[1], 8, 32, 56, 56, 96, 152, 96);
        break;
    case 2:
        buildRuleNotice(&groups[1], 9, 8, 56, 104, 104);
        break;
    case 3:
        buildConfirmation(&groups[1], 10, 32, 52, 56, 108, 152, 108);
        break;
    case 4:
        buildSavedTeamMenu(&groups[1], 11, 16, 40, 7, 0, 0);
        break;
    }
}

#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRule::destroyGroup(TaisenRoutePlaneGroup *group)
{
    for (int i = 0; i < 32; ++i) {
        if (group->planes[i] > 0)
            g3DPlaneCtrl->destroy(group->planes[i]);
    }
    MI_CpuFill8(group, 0, sizeof(*group));
}
#pragma opt_rotateloops reset

#ifdef NONMATCHING
int CMainAdventureScreenTaisenRule::getMenuGroup(int mode)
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
