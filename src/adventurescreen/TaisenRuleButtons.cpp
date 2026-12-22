// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenRule::configureButton(int plane, int part, u16 groupId, u16 id, int x, int y, int width, int height, int normal, int pressed, int sprite, u16 depth)
{
    g3DPlaneCtrl->setDepth(plane, part, depth);
    g3DPlaneCtrl->setTex(plane, part, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, part, normal, false);
    SButton *button = gSprButtonCtrl->addPlaneButton(groupId, id, plane, 100);
    if (button) {
        button->setBounds(x, y, width, height);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[0], false, true, false);
        CSprButtonCtrl::setGraphic(&button->graphicParams[0], 0, normal, 0);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[1], false, true, false);
        CSprButtonCtrl::setGraphic(&button->graphicParams[1], 0, pressed, 0);
    }
    g3DPlaneCtrl->setPos(plane, part, x, y);
}


void CMainAdventureScreenTaisenRule::createMenuButtons(TaisenRoutePlaneGroup *group, int *count)
{
    gSprButtonCtrl->removeGroup(1);
    gSprButtonCtrl->removeGroup(2);
    confirmPlane = createPlane(group, count, 0, 1);
    configureButton(confirmPlane, 1, 1, 1, 160, 168, 48, 24, 0, 1, 3, 50);
    cancelPlane = createPlane(group, count, 0, 1);
    configureButton(cancelPlane, 1, 2, 2, 208, 168, 48, 24, 2, 3, 3, 50);
}

#ifdef NONMATCHING
void CMainAdventureScreenTaisenRule::buildSavedTeamMenu(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, int overlay, s16 overlayX, s16 overlayY)
{
    int count = 0;
    destroyGroup(group);
    group->page = menuMode;
    group->depth = 30;
    group->selection = 0;
    savedTeam = 0;
    gSprButtonCtrl->removeGroup(1);
    gSprButtonCtrl->removeGroup(2);
    int plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 30);
    g3DPlaneCtrl->setTex(plane, 1, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, x, y);
    plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 30);
    g3DPlaneCtrl->setTex(plane, 1, sprites[overlay]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, overlayX, overlayY);
    savedTeamButtons[0] = createPlane(group, &count, 0, 1);
    configureButton(savedTeamButtons[0], 1, 10, 11, 24, 72, 208, 24, 0, 1, 2, 15);
    savedTeamButtons[1] = createPlane(group, &count, 0, 1);
    configureButton(savedTeamButtons[1], 1, 11, 12, 24, 96, 208, 24, 2, 3, 2, 15);
    savedTeamButtons[2] = createPlane(group, &count, 0, 1);
    configureButton(savedTeamButtons[2], 1, 12, 13, 24, 120, 208, 24, 4, 5, 2, 15);
    savedTeamButtons[3] = createPlane(group, &count, 0, 1);
    configureButton(savedTeamButtons[3], 1, 13, 14, 104, 144, 48, 24, 2, 3, 5, 15);
}
#endif
