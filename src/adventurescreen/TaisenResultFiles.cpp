// clang-format off
#include "CMainAdventureScreenTaisenResult.hpp"
#include "TaisenRouteSprites.hpp"
#include "Canvas.hpp"
#include <stdio.h>
// clang-format on

extern const char gResultArchiveIndex[];
extern const char gResultGameTableName[];
extern const char gResultArchiveData[];
extern const char gResultSpriteFormat[];
extern const char *gResultSpriteNames[10];

void CMainAdventureScreenTaisenResult::loadFiles()
{
    Archive::ReadNewUncompress(gResultArchiveIndex, &files[0]);
    char path[64];
    SFileData file;
    for (int i = 0; i < 9; ++i) {
        BuildPracticePath(path, gResultGameTableName, i, TRUE);
        Archive::ReadNewUncompress(path, &file);
        MI_CpuCopy8(file.data, routes[i], sizeof(routes[i]));
        Archive::Close(&file, 1);
        Archive::Deallocate(&file);
        file.data = NULL;
        file.size = 0;
        file.available = FALSE;
        file.fileBacked = FALSE;
        file.ownsData = FALSE;
    }
}

#pragma opt_propagation off
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenResult::loadSprites()
{
    char name[256];
    char path[256];
    s32 offset;
    size_t size;
    sprintf(path, gResultArchiveData);
    for (int i = 0; i < 10; ++i) {
        sprintf(name, gResultSpriteFormat, gResultSpriteNames[i]);
        if (Archive::SFPGetOffsetAndSize(name, static_cast<char *>(files[0].data), &offset, &size))
            sprites[i] = LoadRouteSheet(g3DPlaneCtrl, path, FALSE, offset, size);
    }
}
#pragma opt_rotateloops reset
#pragma opt_propagation reset
