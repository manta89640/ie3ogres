// clang-format off
#include "ov107.hpp"

#include <nitro.h>
#include <string.h>

#include "archive.hpp"
#include "graphics.hpp"
#include "ov116.hpp"  // for UnkStruct_ov116_02124EA0: every screen overlay carries the same table
#include "pac.hpp"
#include "unk_0209A454.hpp"
// clang-format on

const UnkStruct_ov116_02124EA0 ov107_02125120 = UnkStruct_ov116_02124EA0(0x840800, 0x4e2000, 0x0000EA3C, 0x800, 0x00009CCD, 0x2000);

#ifdef __cplusplus
extern "C" {
#endif

// The format strings ("/data_iz/%s") sit after the vtable in .data, so both stay in
// asm/ov107_data.s.
extern const char ov107_021251AC[];
extern const char ov107_021251B8[];

void FUN_ov107_02124d00(UnkStruct_ov107_Screen *screen)
{
    char path[0x80];

    MI_CpuFill8(screen->files, 0, sizeof(screen->files));
    screen->unkC = unk_0209A454.unk40[0] != 0;
    if (screen->unkC) {
        sprintf(path, ov107_021251AC, unk_0209A454.unk40);
        Archive::RequestNewRead(path, &screen->files[0]);
    } else {
        sprintf(path, ov107_021251B8, unk_0209A454.unk60);
        Archive::RequestNewRead(path, &screen->files[1]);
    }
    screen->state = 1;
}

void FUN_ov107_02124d9c(UnkStruct_ov107_Screen *screen)
{
    if (screen->unkC && screen->files[0].data != NULL) {
        Archive::ReadFromSFP(unk_0209A454.unk60, &screen->files[1], (char *)screen->files[0].data);
    }
}

void FUN_ov107_02124dcc(UnkStruct_ov107_Screen *screen)
{
    for (int i = 0; i < 2; i++) {
        Archive::Deallocate(&screen->files[i]);
    }
}

void FUN_ov107_02124df4(UnkStruct_ov107_Screen *screen)
{
    void *img = screen->files[1].data;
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

void FUN_ov107_02124ea8(UnkStruct_ov107_Screen *screen)
{
    MI_CpuClearFast(G2S_GetBG0CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG0CharPtr(), 0x20);
    void *img = screen->files[1].data;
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

void FUN_ov107_02124fbc(UnkStruct_ov107_Screen *screen)
{
    screen->state = 0;
    FUN_ov107_02124d00(screen);
}

void FUN_ov107_02124fd0(UnkStruct_ov107_Screen *screen)
{
    if (screen->state == 1 && Archive::TryFinalize(screen->files, 2)) {
        FUN_ov107_02124d9c(screen);
        FUN_ov107_02124df4(screen);
        screen->state = 2;
    }
}

void FUN_ov107_02125014(UnkStruct_ov107_Screen *screen)
{
    switch (screen->state) {
        case 2:
            FUN_ov107_02124ea8(screen);
            screen->fadeIn();
            screen->state = 3;
            break;
        case 3:
            DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
            GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
            break;
    }
}

void FUN_ov107_02125080(UnkStruct_ov107_Screen *screen)
{
    Archive::Close(screen->files, 2);
    FUN_ov107_02124dcc(screen);
}

extern void _ZdlPv(void *ptr);

void *FUN_ov107_021250a0(void *ptr)
{
    _ZdlPv(ptr);
    return ptr;
}

void FUN_ov107_021250b4(void) {}

#ifdef __cplusplus
} /* extern "C" */
#endif
