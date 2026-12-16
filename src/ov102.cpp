// clang-format off
#include "ov102.hpp"

#include <nitro.h>
#include <string.h>

#include "archive.hpp"
#include "graphics.hpp"
#include "ov116.hpp"  // for UnkStruct_ov116_02124EA0: every screen overlay carries the same table
#include "pac.hpp"
// clang-format on

const UnkStruct_ov116_02124EA0 ov102_021250A0 = UnkStruct_ov116_02124EA0(0x840800, 0x4e2000, 0x0000EA3C, 0x800, 0x00009CCD, 0x2000);

#ifdef __cplusplus
extern "C" {
#endif

// The path string sits after the vtable in .data, so both stay in asm/ov102_data.s.
extern const char ov102_0212512C[];

void FUN_ov102_02124d00(UnkStruct_ov102_Screen *screen)
{
    char path[0x80];

    MI_CpuFill8(&screen->file, 0, sizeof(screen->file));
    sprintf(path, ov102_0212512C);
    Archive::RequestNewRead(path, &screen->file);
    screen->state = 1;
}

void FUN_ov102_02124d4c(UnkStruct_ov102_Screen *screen) {}

void FUN_ov102_02124d50(UnkStruct_ov102_Screen *screen)
{
    Archive::Deallocate(&screen->file);
}

void FUN_ov102_02124d60(UnkStruct_ov102_Screen *screen)
{
    void *img = screen->file.data;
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

void FUN_ov102_02124e14(UnkStruct_ov102_Screen *screen)
{
    MI_CpuClearFast(G2S_GetBG0CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG0CharPtr(), 0x20);
    void *img = screen->file.data;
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

void FUN_ov102_02124f28(UnkStruct_ov102_Screen *screen)
{
    MI_CpuClearFast(&screen->file, sizeof(screen->file));
    screen->state = 0;
    screen->unkC = 0;
    FUN_ov102_02124d00(screen);
}

void FUN_ov102_02124f58(UnkStruct_ov102_Screen *screen)
{
    if (screen->state == 1 && Archive::TryFinalize(&screen->file, 1)) {
        FUN_ov102_02124d4c(screen);
        FUN_ov102_02124d60(screen);
        screen->state = 2;
    }
}

void FUN_ov102_02124f9c(UnkStruct_ov102_Screen *screen)
{
    switch (screen->state) {
        case 2:
            FUN_ov102_02124e14(screen);
            screen->fadeIn();
            screen->state = 3;
            break;
        case 3:
            DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
            GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
            break;
    }
}

void FUN_ov102_02125008(UnkStruct_ov102_Screen *screen)
{
    Archive::Close(&screen->file, 1);
    FUN_ov102_02124d50(screen);
}

extern void _ZdlPv(void *ptr);

void *FUN_ov102_02125028(void *ptr)
{
    _ZdlPv(ptr);
    return ptr;
}

void FUN_ov102_0212503c(void) {}

#ifdef __cplusplus
} /* extern "C" */
#endif
