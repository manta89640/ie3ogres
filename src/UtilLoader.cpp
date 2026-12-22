// clang-format off
#include "Canvas.hpp"
#include "GameData.hpp"
#include "CConfig.hpp"
#include "CUtilGame.hpp"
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
    if (gPracticeRouteIndex == 0 && *gPlayLoader.getGlobalVariablePtr(63) == 669) {
        return 10;
    }
    return gPracticeRouteIndex;
}

void BuildPracticePath(char *outPath, const char *name, int index, BOOL withVersion)
{
    if (outPath == NULL) {
        return;
    }

    if (index == 0 && strcmp(name, "Game") == 0 && GetPracticeTitleIndex() == 10) {
        st_save_match_result &route = gGameData.saveGameData.matchResultData[0];
        route.gameOK[0] |= (1 << 21) | (1 << 22) | (1 << 23) | (1 << 24) | (1 << 25);
        index = 10;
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

void LoadUtilLogic(void)
{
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
