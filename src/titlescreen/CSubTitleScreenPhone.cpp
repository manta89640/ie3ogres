// clang-format off
#include "CSubTitleScreenPhone.hpp"

#include <nitro.h>
#include <string.h>

#include "archive.hpp"
#include "graphics.hpp"
#include "pac.hpp"
#include "init/arm9_init.hpp"  // IWYU pragma: keep
// clang-format on

void CSubTitleScreenPhone::requestPicture(void)
{
    char path[0x80];

    MI_CpuFill8(&this->picture, 0, sizeof(this->picture));
    sprintf(path, "/data_iz/pic2d/menu/klup_bg00.pac_");
    Archive::RequestNewRead(path, &this->picture);
    this->state = 1;
}

void CSubTitleScreenPhone::extractPicture(void) {}

void CSubTitleScreenPhone::freePicture(void)
{
    Archive::Deallocate(&this->picture);
}

void CSubTitleScreenPhone::setupPicture(void)
{
    void *img = this->picture.data;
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

void CSubTitleScreenPhone::uploadPicture(void)
{
    MI_CpuClearFast(G2S_GetBG0CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG0CharPtr(), 0x20);
    void *img = this->picture.data;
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

void CSubTitleScreenPhone::init(void)
{
    MI_CpuClearFast(&this->picture, sizeof(this->picture));
    this->state = 0;
    this->fromArchive = FALSE;
    this->requestPicture();
}

void CSubTitleScreenPhone::update(BOOL param1)
{
    if (this->state == 1 && Archive::TryFinalize(&this->picture, 1)) {
        this->extractPicture();
        this->setupPicture();
        this->state = 2;
    }
}

void CSubTitleScreenPhone::updateLate(void)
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

void CSubTitleScreenPhone::close(void)
{
    Archive::Close(&this->picture, 1);
    this->freePicture();
}
