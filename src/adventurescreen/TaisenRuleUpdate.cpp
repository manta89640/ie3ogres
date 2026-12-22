// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
#include "CSprAnimCtrl.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "SceneParams.hpp"
#include "graphics.hpp"
// clang-format on

extern u8 gRouteTeamEditRequested;
extern u8 gRouteRulesActive;

#pragma opt_rotateloops off
#pragma opt_propagation off
void CMainAdventureScreenTaisenRule::refreshSavedTeamButtons()
{
    if (menuMode != 4 || lastSavedTeam == savedTeam)
        return;
    int i;
    for (i = 0; i < 4; ++i) {
        if (i == savedTeam) {
            if (i < 3) {
                g3DPlaneCtrl->setGraphicIdx(savedTeamButtons[i], 1, i * 2, false);
                g3DPlaneCtrl->setFlag(savedTeamButtons[i], 1, 2, true);
            } else {
                int graphic = 2;
                g3DPlaneCtrl->setGraphicIdx(savedTeamButtons[i], 1, graphic, false);
                g3DPlaneCtrl->setFlag(savedTeamButtons[i], 1, 2, true);
            }
        } else {
            g3DPlaneCtrl->clearFlag(savedTeamButtons[i], 1, 2);
        }
    }
    lastSavedTeam = savedTeam;
}
#pragma opt_rotateloops reset

#pragma opt_propagation reset

void CMainAdventureScreenTaisenRule::init()
{
    savedPlanes = GX_GetVisiblePlane();
    gSprButtonCtrl->reset();
    gSprAnimCtrl->reset();
    blackOut();
    phase = 0;
    condition = -1;
    noticeTexture = 0;
    selectionError = 0;
    MI_CpuFill8(files, 0, sizeof(files));
    MI_CpuFill8(sprites, 0, sizeof(sprites));
    MI_CpuFill8(groups, 0, sizeof(groups));
    g3DPlaneCtrl->acquire();
    exitAction = 0;
    teamChoice = 0;
    savedTeam = 0;
    gRouteTeamEditRequested = FALSE;
}

void CMainAdventureScreenTaisenRule::update(BOOL active)
{
    switch (phase) {
    case 0:
        if (!Archive::TryFinalize(files, 2))
            break;
        loadFiles();
        phase = 1;
    case 1:
        if (!Archive::TryFinalize(files, 2))
            break;
        loadSprites();
        phase = 2;
    case 2:
        if (!spritesReady())
            break;
        uploadSprites();
        phase = 3;
    case 3:
        selectMenu(0);
    case 4:
        if (gSprAnimCtrl->isBusy())
            break;
        resetMenu(menuMode);
        refreshMenu();
        fadeIn();
        phase = 5;
    case 5:
        refreshTeamButtons();
        refreshSavedTeamButtons();
        break;
    case 8:
        prepareMatch();
        phase = 6;
        break;
    case 6:
        if (gSprAnimCtrl->isBusy())
            break;
        fadeBlack();
        phase = 7;
    case 7:
        if (isFading())
            break;
        gGameData.isBonusDrop = FALSE;
        switch (exitAction) {
        case 1:
            if (manager->getCurSceneSub() != SCENE_ADVENTURE_PRACTICE_RULE) {
                manager->setNextScene(ENGINE_MAIN, SCENE_ADVENTURE_PRACTICE_GAME);
            } else {
                CScreenManager *screens = manager;
                screens->popScene(ENGINE_MAIN);
                screens->popScene(ENGINE_SUB);
                clearRouteMatch();
            }
            break;
        case 2: {
            gGameData.isBonusDrop = TRUE;
            CScreenManager *screens = manager;
            screens->popScene(ENGINE_MAIN);
            screens->popScene(ENGINE_SUB);
            break;
        }
        case 3: {
            int team = GetUserTeamIdx();
            gSceneParams.menuAllowEdit = TRUE;
            gSceneParams.menuAllowSwap = TRUE;
            gSceneParams.mini = FALSE;
            gSceneParams.wireless = FALSE;
            gSceneParams.menuLoadExtras = FALSE;
            gSceneParams.menuLinkMode = FALSE;
            gSceneParams.menuTeamIdx = team;
            gSceneParams.menuLocked = FALSE;
            gSceneParams.menuStartPage = 0;
            gSceneParams.menuStartCursor = 0;
            gSceneParams.menuOptions = 0;
            manager->pushScene(ENGINE_MAIN, SCENE_MENU_SAVE);
            break;
        }
        }
        break;
    }
    gSprAnimCtrl->update(gDeltaTime);
    if (manager->getCurSceneSub() == SCENE_ADVENTURE_PRACTICE_RULE)
        sendSelection();
}

void CMainAdventureScreenTaisenRule::updateLate()
{
}

#pragma opt_propagation off
void CMainAdventureScreenTaisenRule::close()
{
    gRouteRulesActive = FALSE;
    GX_SetVisiblePlane(savedPlanes);
    gSprButtonCtrl->clear();
    gSprAnimCtrl->clear();
    releaseResources();
    g3DPlaneCtrl->release();
    if (exitAction == 1)
        return;
    if (!gRouteTeamEditRequested) {
        st_team_info *home = gLogicThink.getTeamInfo(0);
        st_team_info *away = gLogicThink.getTeamInfo(1);
        home->tir.wearNoNext_ = home->wearNoForWC;
        away->tir.wearNoNext_ = away->wearNoForWC;
        home->tir.homeUniformFlg = TRUE;
        away->tir.homeUniformFlg = TRUE;
        u16 homeKit = home->tir.wearNoNext_;
        u16 awayKit = away->tir.wearNoNext_;
        if (!homeKit)
            homeKit = home->tir.wearNo_;
        if (!awayKit)
            awayKit = away->tir.wearNo_;
        if (homeKit == awayKit)
            away->tir.homeUniformFlg = FALSE;
    } else {
        gUtilLogic->storeSavedTeam(gRouteTeamState.slot);
    }
}
#pragma opt_propagation reset
