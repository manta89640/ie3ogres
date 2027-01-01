// clang-format off
#include "Canvas.hpp"
#include "GameData.hpp"
#include "CustomTaisen.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "EnglishClubRoute.hpp"
#include "overlay.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include <stdio.h>
#include <string.h>
// clang-format on

FS_EXTERN_OVERLAY(overlay131);
FS_EXTERN_OVERLAY(overlay132);

static const char kVersionSuffix[2][2] = { "F", "B" };

extern u8 gPracticeRouteIndex;

int GetPracticeTitleIndex()
{
    if (gPracticeRouteIndex == 0 && *gPlayLoader.getGlobalVariablePtr(63) == 669 &&
        *gPlayLoader.getGlobalVariablePtr(11) != 0) {
        return 10;
    }
    if (gPracticeRouteIndex == 1 && *gPlayLoader.getGlobalVariablePtr(63) == EnglishClubRoute::Eastleigh) {
        return 11;
    }
    return gPracticeRouteIndex;
}

void BuildPracticePath(char *outPath, const char *name, int index, BOOL withVersion)
{
    if (outPath == NULL) {
        return;
    }

    if (index == gPracticeRouteIndex && strcmp(name, "Game") == 0) {
        int title = GetPracticeTitleIndex();
        if (title == 10 || title == 11) {
            st_save_match_result &route = gGameData.saveGameData.matchResultData[index];
            if (title == 10) {
                CustomTaisen::openExtreme(route);
            } else {
                CustomTaisen::openEnglishClubs(route);
            }
            index = title;
        }
    }

    int version = gConfig.getParam("IZ_TYPE");
    char pathBuf[0x40];
    sprintf(pathBuf, "/data_iz/logic/Practice%s", name);
    if (index >= 0) {
        sprintf(pathBuf, "%s%d", pathBuf, index);
    }
    if (withVersion != FALSE) {
        strcat(pathBuf, kVersionSuffix[version]);
    }
    strcat(pathBuf, ".dat");
    strcpy(outPath, pathBuf);
}

static int savedPlayerTeamGraphic = -1;

void EnglishClubRoute::applyPlayerBadge(u16 opponent)
{
    if (opponent >= Eastleigh && opponent <= ManCity && savedPlayerTeamGraphic < 0) {
        st_team_info *player = gLogicThink.getTeamInfo(0);
        savedPlayerTeamGraphic = player->tir.teamNameNoNext_;
        player->tir.teamNameNoNext_ = SouthamptonBadge;
    }
}

void LoadUtilLogic(void)
{
    if (savedPlayerTeamGraphic >= 0) {
        gLogicThink.getTeamInfo(0)->tir.teamNameNoNext_ = savedPlayerTeamGraphic;
        savedPlayerTeamGraphic = -1;
    }
    if (gUtilGame != NULL) {
        delete gUtilGame;
        gUtilGame = NULL;
        FS_UnloadOverlay(MI_PROCESSOR_ARM9, FS_OVERLAY_ID(overlay132));
    }
    if (gUtilLogic == NULL) {
        Overlay::Load(FS_OVERLAY_ID(overlay131));
        gUtilLogic = new CUtilLogic();
    }
}

void LoadUtilGame(void)
{
    if (gUtilLogic != NULL) {
        delete gUtilLogic;
        gUtilLogic = NULL;
        FS_UnloadOverlay(MI_PROCESSOR_ARM9, FS_OVERLAY_ID(overlay131));
    }
    if (gUtilGame == NULL) {
        Overlay::Load(FS_OVERLAY_ID(overlay132));
        gUtilGame = new CUtilGame();
    }
}
