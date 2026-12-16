// clang-format off
#include "CSubMenuScreenBackground.hpp"

#include <nitro.h>
#include <string.h>

#include "SceneParams.hpp"
#include "archive.hpp"
#include "graphics.hpp"
#include "pac.hpp"
#include "init/arm9_init.hpp"  // IWYU pragma: keep
// clang-format on

void CSubMenuScreenBackground::requestPicture(void)
{
    char path[0x80];

    MI_CpuFill8(this->files, 0, sizeof(this->files));
    this->fromArchive = gSceneParams.subBgArchive[0] != '\0';
    if (this->fromArchive) {
        sprintf(path, "/data_iz/%s", gSceneParams.subBgArchive);
        Archive::RequestNewRead(path, &this->files[FILE_ARCHIVE]);
    } else {
        sprintf(path, "/data_iz/%s", gSceneParams.subBgFile);
        Archive::RequestNewRead(path, &this->files[FILE_PICTURE]);
    }
    this->state = 1;
}

void CSubMenuScreenBackground::extractPicture(void)
{
    if (this->fromArchive && this->files[FILE_ARCHIVE].data != NULL) {
        Archive::ReadFromSFP(gSceneParams.subBgFile, &this->files[FILE_PICTURE], (char *)this->files[FILE_ARCHIVE].data);
    }
}

void CSubMenuScreenBackground::freePicture(void)
{
    for (int i = 0; i < 2; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CSubMenuScreenBackground::setupPicture(void)
{
    void *img = this->files[FILE_PICTURE].data;
    if (img != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(img), PAC_PSC_GetScreenSize(img), 0, 1);
        Graphics::LoadTempPaletteFromPac(img, ENGINE_SUB, 1);
    }

    MI_CpuClearFast(gSubScreen2, sizeof(gSubScreen2));
    DC_FlushRange(gSubScreen2, sizeof(gSubScreen2));
    MI_CpuClearFast(gSubScreen1, sizeof(gSubScreen1));
    DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
    MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
    DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
}

void CSubMenuScreenBackground::uploadPicture(void)
{
    MI_CpuClearFast(G2S_GetBG0CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG0CharPtr(), 0x20);
    void *img = this->files[FILE_PICTURE].data;
    if (img != NULL) {
        GXS_LoadBG0Char(PAC_PSC_GetCharacterPtr(img), 0, PAC_PSC_GetCharacterSize(img));
        GXS_LoadBG0Scr(PAC_PSC_GetScreenPtr(img), 0, PAC_PSC_GetScreenSize(img));
    } else {
        GXS_LoadBG0Scr(gSubScreen2, 0, sizeof(gSubScreen2));
    }

    MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
    GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));

    MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
    GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
    GXS_LoadBG2Char(PAC_PSC_GetCharacterPtr(gDebugFont.data), 0, PAC_PSC_GetCharacterSize(gDebugFont.data));

    Graphics::LoadBGPaletteSub();
}

void CSubMenuScreenBackground::init(void)
{
    this->state = 0;
    this->requestPicture();
}

void CSubMenuScreenBackground::update(BOOL param1)
{
    if (this->state == 1 && Archive::TryFinalize(this->files, 2)) {
        this->extractPicture();
        this->setupPicture();
        this->state = 2;
    }
}

void CSubMenuScreenBackground::updateLate(void)
{
    switch (this->state) {
        case 2:
            this->uploadPicture();
            this->fadeIn();
            this->state = 3;
            break;
        case 3:
            DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
            GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
            break;
    }
}

void CSubMenuScreenBackground::close(void)
{
    Archive::Close(this->files, 2);
    this->freePicture();
}
