// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
#include "CSprAnimCtrl.hpp"
#include "Canvas.hpp"
#include "AudioPlayer.hpp"
#include "CScreenManager.hpp"
#include "CLogicThink.hpp"
#include "graphics.hpp"
// clang-format on

extern u8 gTaisenRouteIndex;
extern const char gRouteGameTableName[];
extern u8 gRouteTeamEditRequested;
extern u16 gRouteCaptainNo;
extern u8 gRouteUsesSavedTeam;

extern char gRouteConditionMessages[4][64];

void CMainAdventureScreenTaisenRule::buildConfirmation(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 yesX, s16 yesY, s16 noX, s16 noY)
{
    int count = 0;
    destroyGroup(group);
    group->page = menuMode;
    group->depth = 30;
    group->selection = 0;
    gSprButtonCtrl->removeGroup(1);
    gSprButtonCtrl->removeGroup(2);
    int plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 30);
    g3DPlaneCtrl->setTex(plane, 1, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, x, y);
    leftX = yesX;
    leftY = yesY;
    rightX = noX;
    rightY = noY;
    leftCursor = createPlane(group, &count, 0, 1);
    configureButton(leftCursor, 1, 3, 3, yesX, yesY, 48, 23, 0, 1, 5, 15);
    rightCursor = createPlane(group, &count, 0, 1);
    configureButton(rightCursor, 1, 3, 4, noX, noY, 48, 23, 2, 3, 5, 15);
    showCursors(TRUE, FALSE);
}

void CMainAdventureScreenTaisenRule::buildRuleNotice(TaisenRoutePlaneGroup *group, int sprite, s16 x, s16 y, s16 buttonX, s16 buttonY)
{
    int count = 0;
    destroyGroup(group);
    group->page = menuMode;
    group->depth = 30;
    group->selection = 0;
    gSprButtonCtrl->removeGroup(1);
    gSprButtonCtrl->removeGroup(2);
    int plane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(plane, 1, 30);
    g3DPlaneCtrl->setTex(plane, 1, sprites[sprite]);
    g3DPlaneCtrl->setGraphicIdx(plane, 1, 0, false);
    g3DPlaneCtrl->setPos(plane, 1, x, y);
    if (!noticeTexture) {
        noticeTexture = (s16)g3DPlaneCtrl->file.createTex16(5, 3);
        g3DPlaneCtrl->file.loadToVram(noticeTexture, 1, 0);
    }
    int textPlane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(textPlane, 1, 10);
    g3DPlaneCtrl->setTex(textPlane, 1, noticeTexture);
    g3DPlaneCtrl->setTexWH(textPlane, 1, 256, 64);
    g3DPlaneCtrl->setTexST(textPlane, 1, 0, 0);
    g3DPlaneCtrl->setPos(textPlane, 1, 0, y + 6);
    g3DPlaneCtrl->setFlag(textPlane, 1, 2, true);
    Graphics::DrawTextTexWithRuby(gRouteConditionMessages[selectionError], noticeTexture, 1, 1, 1, 0, 0, 0, CFontManager::ALIGNEMENT_CENTER);
    noticeButtonPlane = createPlane(group, &count, 0, 1);
    g3DPlaneCtrl->setDepth(noticeButtonPlane, 1, 15);
    g3DPlaneCtrl->setTex(noticeButtonPlane, 1, sprites[1]);
    g3DPlaneCtrl->setGraphicIdx(noticeButtonPlane, 1, 0, false);
    g3DPlaneCtrl->setPos(noticeButtonPlane, 1, buttonX, buttonY);
    SButton *button = gSprButtonCtrl->addPlaneButton(9, 10, noticeButtonPlane, 100);
    if (button) {
        button->setBounds(buttonX, buttonY, 48, 24);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[0], false, true, false);
        CSprButtonCtrl::setGraphic(&button->graphicParams[0], 0, 0, 0);
        CSprButtonCtrl::setGraphicValid(&button->graphicParams[1], false, true, false);
        CSprButtonCtrl::setGraphic(&button->graphicParams[1], 0, 1, 0);
    }
}

#pragma optimization_level 2
void CMainAdventureScreenTaisenRule::showCursors(BOOL left, BOOL right)
{
    s16 x, y;
    if (left) {
        x = leftX;
        y = leftY;
    } else {
        x = 256;
        y = 192;
    }
    g3DPlaneCtrl->setPos(leftCursor, 1, x, y);
    if (right) {
        x = rightX;
        y = rightY;
    } else {
        x = 256;
        y = 192;
    }
    g3DPlaneCtrl->setPos(rightCursor, 1, x, y);
}

#pragma optimization_level reset

int CMainAdventureScreenTaisenRule::createPlane(TaisenRoutePlaneGroup *group, int *count, unsigned layer, int parts)
{
    if (*count >= 32)
        return 0;
    if (layer >= 1)
        return 0;
    int plane = g3DPlaneCtrl->create(parts, true);
    if (!group->ranges[layer].count)
        group->ranges[layer].first = *count;
    group->planes[*count] = plane;
    ++group->ranges[layer].count;
    ++*count;
    return plane;
}


void CMainAdventureScreenTaisenRule::cancelSelection()
{
    phase = 6;
    exitAction = 1;
    if (manager->getCurSceneSub() != SCENE_ADVENTURE_PRACTICE_RULE)
        manager->fadeMainBlack();
    else
        Graphics::FadeScreensBlack(6);
}

void CMainAdventureScreenTaisenRule::openTeamMenu()
{
    phase = 6;
    exitAction = 3;
    manager->fadeMainBlack();
    gRouteTeamEditRequested = TRUE;
}

void CMainAdventureScreenTaisenRule::startMatchTransition()
{
    menuMode = 0;
    phase = 8;
    Graphics::FadeScreensBlack(6);
    gRouteCaptainNo = gLogicThink.getTeamInfo(0)->tir.unitno_captain & 0xfff;
    if (teamChoice != 1 && teamChoice != 2 && teamChoice != 3)
        return;
    gRouteUsesSavedTeam = TRUE;
    selectSavedTeam(teamChoice - 1);
}

void CMainAdventureScreenTaisenRule::selectMenu(int mode)
{
    if (mode == 0)
        gSprButtonCtrl->setPriorityLimit(100);
    menuMode = mode;
    phase = 4;
}

void CMainAdventureScreenTaisenRule::pressButton(int id)
{
    if (id <= 0)
        return;
    gSprButtonCtrl->findButton(id);
    switch (id) {
    case 5:
        gAudioPlayer.playEffect(8);
        teamChoice = 0;
        break;
    case 6:
        gAudioPlayer.playEffect(8);
        teamChoice = 1;
        break;
    case 7:
        gAudioPlayer.playEffect(8);
        teamChoice = 2;
        break;
    case 8:
        gAudioPlayer.playEffect(8);
        teamChoice = 3;
        break;
    case 9:
        gAudioPlayer.playEffect(8);
        teamChoice = 4;
        break;
    case 3:
        gAudioPlayer.playEffect(8);
        groups[1].selection = 0;
        showCursors(TRUE, FALSE);
        break;
    case 4:
        gAudioPlayer.playEffect(8);
        groups[1].selection = 1;
        showCursors(FALSE, TRUE);
        break;
    case 11:
        gAudioPlayer.playEffect(8);
        savedTeam = 0;
        break;
    case 12:
        gAudioPlayer.playEffect(8);
        savedTeam = 1;
        break;
    case 13:
        gAudioPlayer.playEffect(8);
        savedTeam = 2;
        break;
    case 14:
        gAudioPlayer.playEffect(8);
        savedTeam = 3;
        break;
    }
}

void CMainAdventureScreenTaisenRule::releaseButton(int id)
{
    if (id <= 0)
        return;
    gSprButtonCtrl->findButton(id);
    switch (id) {
    case 3:
        switch (menuMode) {
        case 1:
            gAudioPlayer.playEffect(6);
            if (teamChoice == 4)
                selectMenu(3);
            else
                startMatchTransition();
            break;
        case 3:
            gAudioPlayer.playEffect(6);
            openTeamMenu();
            break;
        }
        break;
    case 4:
        if (menuMode == 1 || menuMode == 3) {
            gAudioPlayer.playEffect(4);
            selectMenu(0);
        }
        break;
    case 10:
        if (menuMode == 2) {
            gAudioPlayer.playEffect(6);
            selectMenu(0);
        }
        break;
    case 1:
        gSprButtonCtrl->pendingKeys = PAD_BUTTON_A;
        break;
    case 2:
    case 14:
        gSprButtonCtrl->pendingKeys = PAD_BUTTON_B;
        break;
    case 5:
    case 6:
    case 7:
    case 8:
    case 9:
    case 11:
    case 12:
    case 13:
        gSprButtonCtrl->pendingKeys = PAD_BUTTON_A;
        break;
    }
}

CMainAdventureScreenTaisenRule::CMainAdventureScreenTaisenRule(CScreenManager *manager) : manager(manager)
{
    for (unsigned i = 0; i < 12; ++i)
        sprites[i] = 0;
    BuildPracticePath(routePath, gRouteGameTableName, gTaisenRouteIndex, TRUE);
}
