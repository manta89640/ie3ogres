// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "TaisenRouteSprites.hpp"
#include "audioplayer.hpp"
#include "graphics.hpp"
#include <stdio.h>
// clang-format on

extern const char gTaisenRouteSpriteArchive[];
extern const char gTaisenRouteTeamEmblemHeader[];
extern const char gTaisenRouteCursorPath[];
extern const char gTaisenRouteSoundBank[];
extern const char gTaisenRouteTeamEmblemArchive[];
extern const char gTaisenRoutePageSpritePath[];
extern const char *gTaisenRoutePageBackgroundVariants[];

void CMainAdventureScreenTaisenRoute::loadArchives()
{
    Archive::ReadNewUncompress(gTaisenRouteSpriteArchive, &files[0]);
    Archive::ReadNewUncompress(routePath, &files[1]);
    Archive::ReadNewUncompress(gTaisenRouteTeamEmblemHeader, &files[2]);
    Archive::ReadNewUncompress(gTaisenRouteCursorPath, &files[3]);
    gAudioPlayer.unloadSeBank(1);
    gAudioPlayer.loadSeBankSync(1, gTaisenRouteSoundBank);
}

#pragma opt_propagation off
#pragma opt_common_subs off
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRoute::loadNodeEmblems()
{
    MI_CpuClearFast(gMainScreen0, sizeof(gMainScreen0));
    MI_CpuClearFast(gMainScreen1, sizeof(gMainScreen1));
    MI_CpuClearFast(gMainScreen2, sizeof(gMainScreen2));
    DC_FlushRange(gMainScreen0, sizeof(gMainScreen0));
    DC_FlushRange(gMainScreen1, sizeof(gMainScreen1));
    DC_FlushRange(gMainScreen2, sizeof(gMainScreen2));
    for (int i = 0; i < 33; ++i) {
        if (!isNodeValid(&nodes[i]))
            continue;
        if (nodes[i].kind != TaisenRouteNode::Match && nodes[i].kind != TaisenRouteNode::SpecialMatch)
            continue;
        s32 offset;
        size_t size;
        if (Archive::PackHeaderGetOffsetAndSize(files[2].data, nodes[i].opponentOrUnit, &offset, &size))
            nodeSprites[i] = LoadRouteSheet(g3DPlaneCtrl, gTaisenRouteTeamEmblemArchive, FALSE, offset, size);
    }
    releaseFiles(2);
}

#pragma opt_common_subs reset
#pragma opt_propagation reset
#pragma optimization_level 2
BOOL CMainAdventureScreenTaisenRoute::neighborPagesReady(int pageIndex)
{
    for (int i = 0; i <= 8; ++i) {
        if (i == pageIndex || i == pageIndex - 3 || (i % 3 && i == pageIndex + 1) ||
            (pageIndex % 3 && i == pageIndex - 1) || i == pageIndex + 3) {
            if (!sprites[i])
                return FALSE;
            if (g3DPlaneCtrl->file.tryFinalize(sprites[i]))
                return FALSE;
        }
    }
    return TRUE;
}
#pragma opt_rotateloops reset
#pragma optimization_level reset

#pragma opt_propagation off
void CMainAdventureScreenTaisenRoute::loadPageSprite(int index)
{
    if (sprites[index])
        return;
    char name[256], path[256];
    s32 offset;
    size_t size;
    sprintf(path, gTaisenRoutePageSpritePath);
    sprintf(name, archiveName, gTaisenRoutePageBackgroundVariants[index]);
    Archive::SFPGetOffsetAndSize(name, static_cast<char *>(files[0].data), &offset, &size);
    sprites[index] = LoadRouteSheet(g3DPlaneCtrl, path, loadAsync, offset, size);
    pageResident[index] = FALSE;
}
#pragma opt_propagation reset
