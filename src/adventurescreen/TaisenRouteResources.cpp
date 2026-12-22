// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

extern u8 gTaisenRouteIndex;
extern st_save_match_result gTaisenRouteProgress[];

st_save_match_result *CMainAdventureScreenTaisenRoute::currentRoute()
{
    return &gTaisenRouteProgress[gTaisenRouteIndex];
}

void CMainAdventureScreenTaisenRoute::countPageNodes()
{
    for (unsigned i = 0; i < 9; ++i)
        pageNodeCounts[i] = 0;
    for (unsigned i = 0; i < 33; ++i)
        if (isNodeValid(&nodes[i]))
            ++pageNodeCounts[nodes[i].page];
}

void CMainAdventureScreenTaisenRoute::releaseFiles(int index)
{
    if (index < 0 || index >= 4) {
        for (index = 0; index < 4; ++index) {
            SFileData *file = &files[index];
            Archive::Close(file, 1);
            Archive::Deallocate(file);
            file->data = NULL;
            file->size = 0;
            file->available = FALSE;
            file->fileBacked = FALSE;
            file->ownsData = FALSE;
        }
    } else {
        SFileData *file = &files[index];
        Archive::Close(file, 1);
        Archive::Deallocate(file);
        file->data = NULL;
        file->size = 0;
        file->available = FALSE;
        file->fileBacked = FALSE;
        file->ownsData = FALSE;
    }
}

void CMainAdventureScreenTaisenRoute::releaseNoticeTexture()
{
    if (noticeTexture > 0) {
        g3DPlaneCtrl->file.release(noticeTexture);
        noticeTexture = 0;
    }
}

#pragma optimization_level 2
void CMainAdventureScreenTaisenRoute::releaseResources()
{
    int i;
    releaseFiles(-1);
    for (i = 0; i < 3; ++i)
        destroyGroup(&groups[i]);
    for (i = 0; i < 38; ++i) {
        if (sprites[i]) {
            g3DPlaneCtrl->file.release(sprites[i]);
            sprites[i] = 0;
        }
    }
    releaseNoticeTexture();
    for (int buffer = 0; buffer < 2; ++buffer) {
        if (mapPlanes[buffer])
            g3DPlaneCtrl->destroy(mapPlanes[buffer]);
    }
    for (i = 0; i < 33u; ++i) {
        if (nodeSprites[i]) {
            g3DPlaneCtrl->file.release(nodeSprites[i]);
            nodeSprites[i] = 0;
        }
    }
}
#pragma optimization_level reset
