// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma optimization_level 2
#pragma opt_rotateloops off
#pragma opt_common_subs off
void CMainAdventureScreenTaisenRule::refreshMenu()
{
    int i;
    int j;
    int selected = getMenuGroup(menuMode);
    if (selected < 0)
        return;
    TaisenRoutePlaneGroup *group = &groups[selected];
    for (i = 0; i < 32; ++i) {
        if (group->planes[i] > 0)
            g3DPlaneCtrl->setColorMask(group->planes[i], GX_RGB(31, 31, 31));
    }
    for (j = selected - 1; j >= 0; --j) {
        group = &groups[j];
        for (i = 0; i < 32; ++i) {
            if (group->planes[i] > 0) {
                if (menuMode != 2 && menuMode != 1 && menuMode != 4) {
                    if (group->planes[i] == confirmPlane || group->planes[i] == cancelPlane)
                        continue;
                }
                g3DPlaneCtrl->setColorMask(group->planes[i], GX_RGB(16, 16, 16));
            }
        }
    }
}


#pragma opt_common_subs reset
#pragma opt_rotateloops reset
#pragma optimization_level reset

void CMainAdventureScreenTaisenRule::buildTeamMenu(TaisenRoutePlaneGroup *group)
{
    int count = 0;
    destroyGroup(group);
    group->page = menuMode;
    group->depth = 1000;
    teamPanels[1] = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(teamPanels[1], 1, 1000);
    g3DPlaneCtrl->setTex(teamPanels[1], 1, sprites[0]);
    g3DPlaneCtrl->setGraphicIdx(teamPanels[1], 1, 0, false);
    teamButtons[0] = createPlane(group, &count, 0, 1);
    configureButton(teamButtons[0], 1, 4, 5, 16, 16, 224, 24, 1, 0, 4, 100);
    teamButtons[1] = createPlane(group, &count, 0, 1);
    configureButton(teamButtons[1], 1, 5, 6, 16, 40, 224, 24, 4, 3, 4, 100);
    teamButtons[2] = createPlane(group, &count, 0, 1);
    configureButton(teamButtons[2], 1, 6, 7, 16, 64, 224, 24, 7, 6, 4, 100);
    teamButtons[3] = createPlane(group, &count, 0, 1);
    configureButton(teamButtons[3], 1, 7, 8, 16, 88, 224, 24, 1, 0, 6, 100);
    teamButtons[4] = createPlane(group, &count, 0, 1);
    configureButton(teamButtons[4], 1, 8, 9, 16, 136, 224, 24, 4, 3, 6, 100);
    createMenuButtons(group, &count);
}
