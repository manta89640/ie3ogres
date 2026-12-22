// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

void CMainAdventureScreenTaisenRule::releaseFiles(int index)
{
    if (index < 0 || index >= 2) {
        for (index = 0; index < 2; ++index) {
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

void CMainAdventureScreenTaisenRule::releaseNoticeTexture()
{
    if (noticeTexture > 0) {
        g3DPlaneCtrl->file.release(noticeTexture);
        noticeTexture = 0;
    }
}

#pragma optimization_level 2
void CMainAdventureScreenTaisenRule::releaseResources()
{
    int i;
    releaseFiles(-1);
    for (i = 0; i < 2; ++i)
        destroyGroup(&groups[i]);
    for (i = 0; i < 12; ++i) {
        if (sprites[i]) {
            g3DPlaneCtrl->file.release(sprites[i]);
            sprites[i] = 0;
        }
    }
    releaseNoticeTexture();
}

#pragma optimization_level reset

#pragma opt_rotateloops off
BOOL CMainAdventureScreenTaisenRule::spritesReady()
{
    for (unsigned i = 0; i < 12; ++i) {
        if (sprites[i] && g3DPlaneCtrl->file.tryFinalize(sprites[i]))
            return FALSE;
    }
    return TRUE;
}

#pragma opt_propagation off
void CMainAdventureScreenTaisenRule::uploadSprites()
{
    for (unsigned i = 0; i < 12; ++i) {
        if (sprites[i] && !g3DPlaneCtrl->file.isInVram(sprites[i])) {
            int key = sprites[i];
            g3DPlaneCtrl->file.loadToVram(key, 0, 0);
        }
    }
}
#pragma opt_rotateloops reset

#pragma opt_propagation reset
