// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "TaisenRouteSprites.hpp"
#include "C2DAdventureLogic.hpp"
#include <stdio.h>
// clang-format on

extern const char gTaisenRouteSpritePath[];
extern const char gTaisenRouteSpriteNameFormat[];
extern const char *gTaisenRouteSpriteNames[];
extern u8 gRouteRulesActive;

#pragma opt_rotateloops off
#pragma opt_propagation off
void CMainAdventureScreenTaisenRoute::loadRouteLayout()
{
    char name[256], path[256];
    s32 offset;
    size_t size;
    sprintf(path, gTaisenRouteSpritePath);
    for (int i = 9; i < 38; ++i) {
        sprintf(name, gTaisenRouteSpriteNameFormat, gTaisenRouteSpriteNames[i]);
        if (Archive::SFPGetOffsetAndSize(name, static_cast<char *>(files[0].data), &offset, &size))
            sprites[i] = LoadRouteSheet(g3DPlaneCtrl, path, FALSE, offset, size);
    }
    resolveNodeAccess();
    u8 cursor = g2DAdventureLogic->getRouteCursor();
    if (cursor)
        restoreNodeSelection(cursor);
    else
        restoreNodeSelection(gRouteRulesActive);
    releaseFiles(1);
    MI_CpuCopy8(files[3].data, cursors, sizeof(cursors));
    releaseFiles(3);
}
#pragma opt_propagation reset
#pragma opt_rotateloops reset
