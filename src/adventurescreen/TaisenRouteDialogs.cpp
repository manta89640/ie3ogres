// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
#include "CLogicThink.hpp"
#include "audioplayer.hpp"
#include "graphics.hpp"
#include <stdio.h>
#include <string.h>
// clang-format on

extern char gTaisenRouteRecruitMessage[][128];
extern char gTaisenRouteRecruitSound[];

void CMainAdventureScreenTaisenRoute::buildConfirmation(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 yesX, s16 yesY, s16 noX, s16 noY)
{
    int count = 0;
    destroyGroup(group);
    group->page = cursorMode;
    group->selection = 0;
    group->depth = 30;
    gSprButtonCtrl->removeGroup(1);
    int plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 30);
    g3DPlaneCtrl->setTex(plane, 1, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, x, y);
    choices[0].x = yesX;
    choices[0].y = yesY;
    choices[1].x = noX;
    choices[1].y = noY;

    plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 15);
    g3DPlaneCtrl->setTex(plane, 1, sprites[18]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, yesX, yesY);
    u8 normal = sprites[17];
    u8 pressed = sprites[19];

    choicePlanes[0] = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(choicePlanes[0], 1, 10);
    g3DPlaneCtrl->setTex(choicePlanes[0], 1, sprites[17]);
    g3DPlaneCtrl->setGraphicIdx(choicePlanes[0], 1, 0, false);
    g3DPlaneCtrl->setPos(choicePlanes[0], 1, yesX, yesY);
    SButton *yes = gSprButtonCtrl->addPlaneButton(3, 6, choicePlanes[0], 100);
    if (yes) {
        yes->setBounds(yesX, yesY, 48, 23);
        CSprButtonCtrl::setGraphicValid(&yes->graphicParams[0], TRUE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&yes->graphicParams[0], normal, 0, 0);
        CSprButtonCtrl::setGraphicValid(&yes->graphicParams[1], TRUE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&yes->graphicParams[1], pressed, 0, 0);
    }

    choicePlanes[1] = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(choicePlanes[1], 1, 10);
    g3DPlaneCtrl->setTex(choicePlanes[1], 1, sprites[17]);
    g3DPlaneCtrl->setGraphicIdx(choicePlanes[1], 1, 1, false);
    g3DPlaneCtrl->setPos(choicePlanes[1], 1, noX, noY);
    SButton *no = gSprButtonCtrl->addPlaneButton(3, 7, choicePlanes[1], 100);
    if (no) {
        no->setBounds(noX, noY, 48, 23);
        CSprButtonCtrl::setGraphicValid(&no->graphicParams[0], TRUE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&no->graphicParams[0], normal, 1, 0);
        CSprButtonCtrl::setGraphicValid(&no->graphicParams[1], TRUE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&no->graphicParams[1], pressed, 1, 0);
    }
    positionChoiceCursor(TRUE, FALSE);
}

void CMainAdventureScreenTaisenRoute::buildRecruitDialog(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 buttonX, s16 buttonY)
{
    int count = 0;
    destroyGroup(group);
    group->page = cursorMode;
    group->selection = 0;
    group->depth = 20;
    gSprButtonCtrl->removeGroup(1);
    int plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 20);
    g3DPlaneCtrl->setTex(plane, 1, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, x, y);

    char name[20];
    char message[128];
    int type, reward;
    if (canClaimFirstRecruit()) {
        type = nodes[selectedNode].condition;
        reward = nodes[selectedNode].opponentOrUnit;
        strcpy(name, nodes[selectedNode].name);
    } else if (canClaimSecondRecruit()) {
        type = nodes[selectedNode].rule;
        reward = nodes[selectedNode].secondUnit;
        strcpy(name, nodes[selectedNode].secondName);
    }
    if (!noticeTexture) {
        noticeTexture = (s16)g3DPlaneCtrl->file.createTex16(5, 3);
        g3DPlaneCtrl->file.loadToVram(noticeTexture, 1, 0);
    }
    plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 15);
    g3DPlaneCtrl->setTex(plane, 1, noticeTexture);
    g3DPlaneCtrl->setTexWH(plane, 1, 256, 64);
    g3DPlaneCtrl->setTexST(plane, 1, 0, 0);
    g3DPlaneCtrl->setPos(plane, 1, 0, y + 3);
    g3DPlaneCtrl->setFlag(plane, 1, 2, true);
    int messageIndex = 0;
    if (type)
        messageIndex = 1;
    sprintf(message, gTaisenRouteRecruitMessage[messageIndex], name);
    Graphics::DrawTextTexWithRuby(message, noticeTexture, 1, 1, 1, 0, 0, 0, CFontManager::ALIGNEMENT_CENTER);
    if (type == 0 && gLogicThink.canAddItem(reward, 1))
        gLogicThink.addItem(reward, 1);

    noticePlane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(noticePlane, 1, 10);
    g3DPlaneCtrl->setTex(noticePlane, 1, sprites[35]);
    g3DPlaneCtrl->setGraphicIdx(noticePlane, 1, 0, false);
    g3DPlaneCtrl->setPos(noticePlane, 1, buttonX, buttonY);
    SButton *button = gSprButtonCtrl->addPlaneButton(6, 8, noticePlane, 100);
    if (button) {
        button->setBounds(buttonX, buttonY, 48, 24);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[0], FALSE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&button->graphicParams[0], 0, 0, 0);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[1], FALSE, TRUE, FALSE);
        CSprButtonCtrl::setGraphic(&button->graphicParams[1], 0, 1, 0);
    }
    gAudioPlayer.stopBackgroundMusic(30);
    gAudioPlayer.playStream(0, gTaisenRouteRecruitSound);
    rewardPlaying = TRUE;
    rewardFinished = FALSE;
}

void CMainAdventureScreenTaisenRoute::buildNotice(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y)
{
    int count = 0;
    destroyGroup(group);
    group->page = cursorMode;
    group->depth = 20;
    group->selection = 0;
    gSprButtonCtrl->removeGroup(7);
    int plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 20);
    g3DPlaneCtrl->setTex(plane, 1, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, x, y);
}
