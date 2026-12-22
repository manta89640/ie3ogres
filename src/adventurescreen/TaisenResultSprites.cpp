// clang-format off
#include "CMainAdventureScreenTaisenResult.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CSprButtonCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenResult::releaseFiles(int index)
{
    if (index < 0 || index >= 1) {
        for (index = 0; index < 1; ++index) {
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

#pragma optimization_level 2
void CMainAdventureScreenTaisenResult::releaseResources()
{
    int i;
    releaseFiles(-1);
    for (i = 0; i < 1; ++i)
        destroyGroup(&groups[i]);
    for (i = 0; i < 10; ++i) {
        if (sprites[i]) {
            g3DPlaneCtrl->file.release(sprites[i]);
            sprites[i] = 0;
        }
    }
}

#pragma optimization_level reset

#pragma opt_rotateloops off
BOOL CMainAdventureScreenTaisenResult::spritesReady()
{
    for (unsigned i = 0; i < 10; ++i) {
        if (sprites[i] && g3DPlaneCtrl->file.tryFinalize(sprites[i]))
            return FALSE;
    }
    return TRUE;
}

#pragma optimization_level 2
#pragma opt_propagation off
void CMainAdventureScreenTaisenResult::uploadSprites()
{
    for (unsigned i = 0; i < 10; ++i) {
        if (sprites[i] && !g3DPlaneCtrl->file.isInVram(sprites[i])) {
            int key = sprites[i];
            g3DPlaneCtrl->file.loadToVram(key, 0, 0);
        }
    }
}
#pragma opt_rotateloops reset

#pragma opt_propagation reset
#pragma optimization_level reset

void CMainAdventureScreenTaisenResult::resetPage(int page)
{
    gSprButtonCtrl->removeGroup(1);
    if (page == 0)
        buildResults(&groups[0]);
}

#pragma opt_rotateloops off
void CMainAdventureScreenTaisenResult::destroyGroup(TaisenRoutePlaneGroup *group)
{
    for (int i = 0; i < 32; ++i) {
        if (group->planes[i] > 0)
            g3DPlaneCtrl->destroy(group->planes[i]);
    }
    MI_CpuFill8(group, 0, sizeof(*group));
}
#pragma opt_rotateloops reset

#ifdef NONMATCHING
int CMainAdventureScreenTaisenResult::getPageGroup(int page)
{
    return page == 0 ? 0 : -1;
}
#endif
