// clang-format off
#include "CAllocator.hpp"
#include "CFileIO.hpp"
#include "gamemodes.hpp"
// clang-format on

extern u32 gFieldFaceIndex[];
extern u32 gFieldBodyIndex[];
extern u32 gFieldPaletteIndex[];

struct ScenePortraitHeaders {
    void *index[3];

    void load();
    void release();
};

static void *const fieldIndexes[] = {gFieldFaceIndex, gFieldBodyIndex, gFieldPaletteIndex};
static const char *const paths[] = {
    "/data_iz/face2d/fac.pkh", "/data_iz/face2d/fab.pkh", "/data_iz/face2d/ppu.pkh"
};

void ScenePortraitHeaders::load()
{
    bool field = GetCurrentMode() == GAME_MODE_ADVENTURE;
    for (int i = 0; i < 3; ++i) {
        if (field) {
            index[i] = fieldIndexes[i];
        } else if (gAllocator.fileIO) {
            gAllocator.fileIO->readDirect(paths[i], &index[i], &gAllocator, 0, 0, FALSE, 1);
        }
    }
}

void ScenePortraitHeaders::release()
{
    for (int i = 0; i < 3; ++i) {
        if (index[i] && index[i] != fieldIndexes[i]) gAllocator.deallocate(index[i]);
        index[i] = NULL;
    }
}
