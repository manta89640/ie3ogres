// clang-format off
#include "playscreen/CSubPlayScreenClearMini.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CFontManager.hpp"
#include "CLogicThink.hpp"
#include "GameData.hpp"
#include "graphics.hpp"
#include "init/arm9_init.hpp"
// clang-format on

struct SBgPacHeader {
    u32 count;
    u32 plttOffs;
    u32 plttSize;
    u32 screenOffset;
    u32 screenSize;
    u32 charOffset;
    u32 charSize;
};

struct SItemIconHeader {
    u32 count;
    u32 texOffset;
    u32 texSize;
    u32 plttOffset;
    u32 plttSize;
};

static const SPlaySfpEntry sClearMiniPackEntries[] = {
    { "mbup_bg01.pac", 1 },
    { "mbup_s00.pac", 2 },
    { "mbup_s01.pac", 3 },
    { "mbup_s02.pac", 4 },
    { "mbup_s03.pac", 5 },
    { "mbup_s07.pac", 6 },
    { "mbup_t02.pac", 7 },
    { "mbup_u02.pac", 8 },
    { "mbup_u03.pac", 9 },
    { "mbup_w00.pac", 10 },
    { "mbup_w01.pac", 11 },
    { "mbup_w02.pac", 12 },
    { NULL, 0 },
};

static const SPlaySfpEntry sClearMiniBonusPackEntries[] = {
    { "mbup_bg01.pac", 1 },
    { "mbup_s00.pac", 2 },
    { "mbup_s01.pac", 3 },
    { "mbup_s02.pac", 4 },
    { "mbup_s08.pac", 5 },
    { "mbup_s07.pac", 6 },
    { "mbup_t03.pac", 7 },
    { "mbup_u02.pac", 8 },
    { "mbup_u03.pac", 9 },
    { "mbup_w03.pac", 10 },
    { "mbup_w01.pac", 11 },
    { "mbup_w02.pac", 12 },
    { NULL, 0 },
};

static inline BOOL isCanvasValid(const SCanvas *canvas)
{
    return (canvas->screen != NULL && canvas->tile != NULL) ? TRUE : FALSE;
}

void CSubPlayScreenClearMini::unpackFiles(void)
{
    const SPlaySfpEntry *entries = sClearMiniPackEntries;
    if (this->isBonusMode != 0) {
        entries = sClearMiniBonusPackEntries;
    }
    UnpackPlaySfp(this->files[0].data, this->files, entries);
}

#pragma optimization_level 2
void CSubPlayScreenClearMini::loadFiles(int phase)
{
    this->loadPhase = phase;

    switch (phase) {
    case 1:
        MIi_CpuClearFast(0, gSubScreen1, sizeof(gSubScreen1));
        MIi_CpuClearFast(0, gSubScreen0, sizeof(gSubScreen0));
        LoadPlayPic2d("SPSClrM.SPF_", &this->files[0]);
        Archive::RequestNewRead("/data_iz/pic3d/io.pkh", &this->files[16]);
        break;
    case 2:
        this->unpackFiles();
        break;
    case 3:
        for (int i = 0; i < 3; i++) {
            u16 itemId = this->transferData->dropItemIds[i];
            if (itemId == 0) {
                break;
            }
            SItemData *item = gLogicThink.getItemData(itemId);
            if (item != NULL) {
                s32 offset;
                size_t size;
                if (Archive::PackHeaderGetOffsetAndSize(this->files[16].data, item->iconId, &offset, &size)) {
                    Archive::RequestNewReadEx("/data_iz/pic3d/io.pkb", &this->files[i + 13], offset, size, TRUE);
                }
            }
        }
        break;
    }

    this->setState(1);
}
#pragma optimization_level reset

void CSubPlayScreenClearMini::onLoadComplete(void)
{
    switch (this->loadPhase) {
    case 1:
        this->loadFiles(2);
        break;
    case 2:
        if (this->transferData != NULL) {
            this->loadFiles(3);
        }
        break;
    case 3:
        if (this->itemIconCanvas.tile != NULL) {
            u8 *dst = this->itemIconCanvas.tile;
            for (int i = 0; i < 3; i++) {
                if (this->transferData->dropItemIds[i] == 0) {
                    break;
                }
                SItemIconHeader *icon = static_cast<SItemIconHeader *>(this->files[i + 13].data);
                if (icon != NULL) {
                    Graphics::ConvertBitmapToTiles4bpp(reinterpret_cast<u8 *>(icon) + icon->texOffset, 2, 2, dst);
                }
                dst += 0x80;
            }
        }
        this->setState(2);
        break;
    }
}

void CSubPlayScreenClearMini::freeFiles(void)
{
    for (int i = 0; i < 17; i++) {
        Archive::Deallocate(&this->files[i]);
    }
    FreeCanvases(&this->itemIconCanvas, 2);
}

void CSubPlayScreenClearMini::setState(int nextState)
{
    if (this->screenState == nextState) {
        return;
    }
    this->screenState = nextState;
    if (nextState == 5) {
        this->fadeIn();
    }
}

int CSubPlayScreenClearMini::transfer(void *data)
{
    if (data == NULL) {
        return -1;
    }

    this->transferData = static_cast<SClearMiniTransferData *>(data);
    if (this->transferData->sceneId != 0x45) {
        this->transferData = NULL;
        return -1;
    }

    return 0;
}

#ifdef NONMATCHING
BOOL CSubPlayScreenClearMini::prepareScreens(void)
{
    BOOL isLose = IsPlayMatchLost() ? TRUE : FALSE;

    SetupPlaySubBg(this->files[1].data, -1, 1);

    MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

    int tileOffset = SetupPlaySubBg(IsPlayMatchLost() ? this->files[8].data : this->files[9].data, 0, 4);
    tileOffset = SetupPlaySubBg(this->files[10].data, tileOffset, 2);
    SetupPlaySubBg(isLose ? this->files[12].data : this->files[11].data, tileOffset, 3);

    SBgPacHeader *debugFont = static_cast<SBgPacHeader *>(gDebugFont.data);
    tileOffset = SetupPlaySubBg(this->files[2].data, (debugFont->charSize >> 5) - 1, 6);
    if (isLose) {
        tileOffset = SetupPlaySubBg(this->files[6].data, tileOffset, 7);
    } else {
        tileOffset = SetupPlaySubBg(this->files[3].data, tileOffset, 6);
        tileOffset = SetupPlaySubBg(this->files[4].data, tileOffset, 6);
    }

    int bonusPal = (this->isBonusMode != 0) ? 7 : 6;
    tileOffset = SetupPlaySubBg(this->files[5].data, tileOffset, bonusPal);
    tileOffset = SetupPlaySubBg(this->files[7].data, tileOffset, bonusPal);

    if (isCanvasValid(&this->itemIconCanvas)) {
        u16 *scr = this->itemIconCanvas.screen;
        for (int i = 0; i < 3; i++) {
            FillCanvasScreen(scr, 2, 2);
            tileOffset = Graphics::SetupScreen(scr, 8, tileOffset + 1, i + 8);
            scr += 4;
        }
        for (int i = 0; i < 3; i++) {
            if (this->transferData->dropItemIds[i] == 0) {
                break;
            }
            SItemIconHeader *icon = static_cast<SItemIconHeader *>(this->files[i + 13].data);
            if (icon != NULL) {
                Graphics::LoadTempPalette(
                    reinterpret_cast<GXBGPltt16 *>(reinterpret_cast<u8 *>(icon) + icon->plttOffset), ENGINE_SUB,
                    i + 8);
            }
        }
    }

    if (isCanvasValid(&this->itemNameCanvas)) {
        FillCanvasScreen(this->itemNameCanvas.screen, this->itemNameCanvas.width, this->itemNameCanvas.height);
        Graphics::SetupScreen(
            this->itemNameCanvas.screen, this->itemNameCanvas.width * this->itemNameCanvas.height * 2,
            tileOffset + 1, 0);
        ClearCanvasTiles(&this->itemNameCanvas);

        for (int i = 0; i < 3; i++) {
            u16 itemId = this->transferData->dropItemIds[i];
            if (itemId == 0) {
                break;
            }
            SItemData *item = gLogicThink.getItemData(itemId);
            if (item != NULL) {
                gFont12Manager->drawTextTile4bpp(
                    0, i * 16 + 2, item->name, 3, CFontManager::ALIGNEMENT_LEFT, this->itemNameCanvas.tile,
                    this->itemNameCanvas.width * 8, this->itemNameCanvas.height * 8, NULL, 0);
            }
        }

        DC_FlushRange(this->itemNameCanvas.tile, this->itemNameCanvas.width * this->itemNameCanvas.height * 32);
    }

    SBgPacHeader *bannerPac =
        static_cast<SBgPacHeader *>(IsPlayMatchLost() ? this->files[8].data : this->files[9].data);
    if (bannerPac != NULL) {
        u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(bannerPac) + bannerPac->screenOffset);
        Graphics::ScreenCopy(7, 0, 18, 4, scr, gSubScreen1);
    }

    SBgPacHeader *topWinPac = static_cast<SBgPacHeader *>(this->files[10].data);
    if (topWinPac != NULL) {
        u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(topWinPac) + topWinPac->screenOffset);
        Graphics::ScreenCopy(2, 5, 28, 7, scr, gSubScreen1);
    }

    if (isLose) {
        SBgPacHeader *winPac = static_cast<SBgPacHeader *>(this->files[12].data);
        if (winPac != NULL) {
            u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(winPac) + winPac->screenOffset);
            Graphics::ScreenCopy(5, 14, 22, 7, scr, gSubScreen1);
        }
    } else {
        SBgPacHeader *winPac = static_cast<SBgPacHeader *>(this->files[11].data);
        if (winPac != NULL) {
            u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(winPac) + winPac->screenOffset);
            Graphics::ScreenCopy(2, 12, 28, 12, scr, gSubScreen1);
        }
    }

    SBgPacHeader *titlePac = static_cast<SBgPacHeader *>(this->files[7].data);
    if (titlePac != NULL) {
        u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(titlePac) + titlePac->screenOffset);
        if (this->isBonusMode != 0) {
            Graphics::ScreenCopy(7, 9, 16, 2, scr, gSubScreen0);
        } else {
            Graphics::ScreenCopy(11, 9, 9, 2, scr, gSubScreen0);
        }
    }

    return TRUE;
}

BOOL CSubPlayScreenClearMini::uploadGraphics(void)
{
    BOOL isLose = IsPlayMatchLost() ? TRUE : FALSE;

    SBgPacHeader *bg0Pac = static_cast<SBgPacHeader *>(this->files[1].data);
    if (bg0Pac != NULL) {
        Graphics::LoadBGXCharSub(0, bg0Pac, 0);
        GXS_LoadBG0Scr(reinterpret_cast<u8 *>(bg0Pac) + bg0Pac->screenOffset, 0, bg0Pac->screenSize);
    }

    u32 charOffset = Graphics::LoadBGXCharSub(1, IsPlayMatchLost() ? this->files[8].data : this->files[9].data, 0x20);
    charOffset = Graphics::LoadBGXCharSub(1, this->files[10].data, charOffset);
    Graphics::LoadBGXCharSub(1, isLose ? this->files[12].data : this->files[11].data, charOffset);

    SBgPacHeader *debugFont = static_cast<SBgPacHeader *>(gDebugFont.data);
    GXS_LoadBG2Char(reinterpret_cast<u8 *>(debugFont) + debugFont->charOffset, 0, debugFont->charSize);

    charOffset = Graphics::LoadBGXCharSub(2, this->files[2].data, debugFont->charSize);
    if (isLose) {
        charOffset = Graphics::LoadBGXCharSub(2, this->files[6].data, charOffset);
    } else {
        charOffset = Graphics::LoadBGXCharSub(2, this->files[3].data, charOffset);
        charOffset = Graphics::LoadBGXCharSub(2, this->files[4].data, charOffset);
    }

    charOffset = Graphics::LoadBGXCharSub(2, this->files[5].data, charOffset);
    charOffset = Graphics::LoadBGXCharSub(2, this->files[7].data, charOffset);

    if (isCanvasValid(&this->itemIconCanvas)) {
        GXS_LoadBG2Char(this->itemIconCanvas.tile, charOffset, 0x180);
        charOffset += 0x180;
    }

    if (isCanvasValid(&this->itemNameCanvas)) {
        GXS_LoadBG2Char(this->itemNameCanvas.tile, charOffset, 0xFC0);
    }

    Graphics::LoadBGPaletteSub();
    return TRUE;
}
#else
extern "C" void _Z15IsPlayMatchLostv(void);
extern "C" void _Z14SetupPlaySubBgPvii(void);
extern "C" void _Z16FillCanvasScreenPtii(void);
extern "C" void _ZN8Graphics11SetupScreenEPvmii(void);
extern "C" void _ZN8Graphics15LoadTempPaletteEP10GXBGPltt1612EngineSelecti(void);
extern "C" void _Z16ClearCanvasTilesP7SCanvas(void);
extern "C" void _ZN11CLogicThink11getItemDataEt(void);
extern "C" void _ZN8Graphics10ScreenCopyEiiiiPtS0_(void);
extern "C" void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
extern "C" void _ZN8Graphics16LoadBGPaletteSubEv(void);

asm BOOL CSubPlayScreenClearMini::prepareScreens(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r6, #0
    mov r10, r0
    mov r11, #1
    mov r4, #7
    mov r7, r6
    bl _Z15IsPlayMatchLostv
    cmp r0, #0
    ldr r0, [r10, #0x4c]
    mvn r1, #0
    mov r2, #1
    movne r7, r11
    bl _Z14SetupPlaySubBgPvii
    bl G2S_GetBG1CharPtr
    mov r5, #0x20
    mov r1, r0
    mov r0, r6
    mov r2, r5
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r5
    bl DC_FlushRange
    bl _Z15IsPlayMatchLostv
    cmp r0, #0
    mov r2, #4
    beq prep_win_banner
    ldr r0, [r10, #0xa0]
    b prep_banner_bg
prep_win_banner:
    ldr r0, [r10, #0xac]
prep_banner_bg:
    mov r1, r6
    bl _Z14SetupPlaySubBgPvii
    mov r5, r0
    ldr r0, [r10, #0xb8]
    mov r1, r5
    mov r2, #2
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    cmp r7, #0
    mov r2, #3
    beq prep_win_bot
    ldr r0, [r10, #0xd0]
    b prep_bot_bg
prep_win_bot:
    ldr r0, [r10, #0xc4]
prep_bot_bg:
    bl _Z14SetupPlaySubBgPvii
    ldr r0, =gDebugFont
    mov r5, #6
    ldr r1, [r0]
    ldr r0, [r10, #0x58]
    ldr r1, [r1, #0x18]
    mov r2, r5
    mov r1, r1, lsr #5
    sub r1, r1, #1
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    cmp r7, #0
    beq prep_win_nums
    ldr r0, [r10, #0x88]
    mov r2, #7
    b prep_nums_done
prep_win_nums:
    ldr r0, [r10, #0x64]
    mov r2, r5
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r10, #0x70]
    mov r2, r5
prep_nums_done:
    bl _Z14SetupPlaySubBgPvii
    mov r5, r0
    ldrb r0, [r10, #0x10]
    cmp r0, #0
    beq prep_pal_normal
    b prep_pal_ready
prep_pal_normal:
    mov r4, #6
prep_pal_ready:
    ldr r0, [r10, #0x7c]
    mov r1, r5
    mov r2, r4
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r10, #0x94]
    mov r2, r4
    bl _Z14SetupPlaySubBgPvii
    mov r5, r0
    ldr r0, [r10, #0x14]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x18]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq prep_name_canvas
    mov r6, #8
    ldr r8, [r10, #0x14]
    mov r9, #0
    mov r4, r6
    b icon_scr_cond
icon_scr_loop:
    mov r1, #2
    mov r0, r8
    mov r2, r1
    bl _Z16FillCanvasScreenPtii
    mov r0, r8
    mov r1, r4
    add r2, r5, #1
    mov r3, r6
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r5, r0
    add r8, r8, #8
    add r9, r9, #1
    add r6, r6, #1
icon_scr_cond:
    cmp r9, #3
    blt icon_scr_loop
    mov r6, #8
    mov r4, #0
    mov r8, #0xc
    b icon_pal_cond
icon_pal_loop:
    ldr r0, [r10, #0x3c]
    add r0, r0, r4, lsl #1
    ldrh r0, [r0, #0x42]
    cmp r0, #0
    beq prep_name_canvas
    add r1, r4, #0xd
    mla r0, r1, r8, r10
    ldr r3, [r0, #0x40]
    cmp r3, #0
    beq icon_pal_next
    ldr r0, [r3, #0xc]
    mov r1, r11
    mov r2, r6
    add r0, r3, r0
    bl _ZN8Graphics15LoadTempPaletteEP10GXBGPltt1612EngineSelecti
icon_pal_next:
    add r4, r4, #1
    add r6, r6, #1
icon_pal_cond:
    cmp r4, #3
    blt icon_pal_loop
prep_name_canvas:
    ldr r0, [r10, #0x28]
    mov r6, #0
    cmp r0, #0
    ldrne r0, [r10, #0x2c]
    mov r1, r6
    cmpne r0, #0
    movne r1, #1
    ldr r11, =gSubScreen1
    cmp r1, #0
    beq prep_copy_screens
    ldrh r1, [r10, #0x34]
    ldrh r2, [r10, #0x36]
    ldr r0, [r10, #0x28]
    bl _Z16FillCanvasScreenPtii
    ldrh r2, [r10, #0x34]
    ldrh r1, [r10, #0x36]
    mov r4, #0
    ldr r0, [r10, #0x28]
    mul r1, r2, r1
    mov r3, r4
    mov r1, r1, lsl #1
    add r2, r5, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    add r0, r10, #0x28
    bl _Z16ClearCanvasTilesP7SCanvas
    mov r8, #3
    ldr r9, =gLogicThink
    ldr r5, =gFont12Manager
    b item_name_cond
item_name_loop:
    ldr r0, [r10, #0x3c]
    add r0, r0, r4, lsl #1
    ldrh r1, [r0, #0x42]
    cmp r1, #0
    beq item_name_flush
    mov r0, r9
    bl _ZN11CLogicThink11getItemDataEt
    movs r3, r0
    beq item_name_next
    str r8, [sp]
    str r6, [sp, #4]
    ldr r1, [r10, #0x2c]
    mov r0, r4, lsl #4
    str r1, [sp, #8]
    ldrh r12, [r10, #0x34]
    mov r1, r6
    add r2, r0, #2
    mov r0, r12, lsl #3
    str r0, [sp, #0xc]
    ldrh r0, [r10, #0x36]
    mov r0, r0, lsl #3
    str r0, [sp, #0x10]
    str r6, [sp, #0x14]
    str r6, [sp, #0x18]
    ldr r0, [r5]
    ldr r12, [r0]
    ldr r12, [r12, #8]
    blx r12
item_name_next:
    add r4, r4, #1
item_name_cond:
    cmp r4, #3
    blt item_name_loop
item_name_flush:
    ldrh r2, [r10, #0x34]
    ldrh r1, [r10, #0x36]
    ldr r0, [r10, #0x2c]
    mul r1, r2, r1
    mov r1, r1, lsl #5
    bl DC_FlushRange
prep_copy_screens:
    bl _Z15IsPlayMatchLostv
    cmp r0, #0
    beq copy_win_banner
    ldr r1, [r10, #0xa0]
    cmp r1, #0
    beq copy_top_win
    b copy_banner_do
copy_win_banner:
    ldr r1, [r10, #0xac]
    cmp r1, #0
    beq copy_top_win
copy_banner_do:
    ldr r0, [r1, #0xc]
    mov r2, #0x12
    add r0, r1, r0
    str r0, [sp]
    mov r0, #7
    mov r1, #0
    mov r3, #4
    str r11, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_top_win:
    ldr r1, [r10, #0xb8]
    cmp r1, #0
    beq copy_bot_win
    ldr r0, [r1, #0xc]
    mov r2, #0x1c
    add r0, r1, r0
    str r0, [sp]
    mov r0, #2
    mov r1, #5
    mov r3, #7
    str r11, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_bot_win:
    cmp r7, #0
    beq copy_bot_win_normal
    ldr r1, [r10, #0xd0]
    cmp r1, #0
    beq copy_title_hdr
    ldr r0, [r1, #0xc]
    mov r2, #0x16
    add r0, r1, r0
    str r0, [sp]
    mov r0, #5
    mov r1, #0xe
    mov r3, #7
    b copy_bot_win_do
copy_bot_win_normal:
    ldr r2, [r10, #0xc4]
    cmp r2, #0
    beq copy_title_hdr
    ldr r0, [r2, #0xc]
    mov r1, #0xc
    add r0, r2, r0
    str r0, [sp]
    mov r3, r1
    mov r0, #2
    mov r2, #0x1c
copy_bot_win_do:
    str r11, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_title_hdr:
    ldr r2, [r10, #0x94]
    cmp r2, #0
    beq prep_ret
    ldrb r0, [r10, #0x10]
    mov r1, #9
    mov r3, #2
    cmp r0, #0
    ldr r0, [r2, #0xc]
    beq copy_title_normal
    add r0, r2, r0
    str r0, [sp]
    ldr r4, =gSubScreen0
    mov r0, #7
    mov r2, #0x10
    b copy_title_do
copy_title_normal:
    add r0, r2, r0
    str r0, [sp]
    ldr r4, =gSubScreen0
    mov r2, r1
    mov r0, #0xb
copy_title_do:
    str r4, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
prep_ret:
    mov r0, #1
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}

asm BOOL CSubPlayScreenClearMini::uploadGraphics(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r7, #0
    mov r5, r0
    mov r6, #1
    mov r4, r7
    bl _Z15IsPlayMatchLostv
    cmp r0, #0
    ldr r8, [r5, #0x4c]
    movne r4, r6
    cmp r8, #0
    beq up_bg1
    mov r0, r7
    mov r1, r8
    mov r2, r7
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r0, [r8, #0xc]
    ldr r2, [r8, #0x10]
    mov r1, r7
    add r0, r8, r0
    bl GXS_LoadBG0Scr
up_bg1:
    bl _Z15IsPlayMatchLostv
    cmp r0, #0
    mov r0, #1
    mov r2, #0x20
    beq up_win_banner
    ldr r1, [r5, #0xa0]
    b up_banner_chr
up_win_banner:
    ldr r1, [r5, #0xac]
up_banner_chr:
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r1, [r5, #0xb8]
    mov r2, r0
    mov r0, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    cmp r4, #0
    beq up_win_bot
    ldr r1, [r5, #0xd0]
    b up_bot_chr
up_win_bot:
    ldr r1, [r5, #0xc4]
up_bot_chr:
    mov r0, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r0, =gDebugFont
    mov r1, #0
    ldr r7, [r0]
    ldr r0, [r7, #0x14]
    ldr r2, [r7, #0x18]
    add r0, r7, r0
    bl GXS_LoadBG2Char
    mov r6, #2
    ldr r1, [r5, #0x58]
    ldr r2, [r7, #0x18]
    mov r0, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    cmp r4, #0
    beq up_win_nums
    ldr r1, [r5, #0x88]
    b up_nums_done
up_win_nums:
    ldr r1, [r5, #0x64]
    mov r0, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r1, [r5, #0x70]
    mov r2, r0
up_nums_done:
    mov r0, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r4, #2
    mov r2, r0
    ldr r1, [r5, #0x7c]
    mov r0, r4
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r5, #0x94]
    mov r0, r4
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r1, [r5, #0x14]
    mov r4, r0
    cmp r1, #0
    ldrne r0, [r5, #0x18]
    cmpne r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq up_name_chr
    ldr r0, [r5, #0x18]
    mov r1, r4
    mov r2, #0x180
    bl GXS_LoadBG2Char
    add r4, r4, #0x180
up_name_chr:
    ldr r0, [r5, #0x28]
    cmp r0, #0
    ldrne r0, [r5, #0x2c]
    cmpne r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq up_pal
    ldr r0, [r5, #0x2c]
    mov r1, r4
    mov r2, #0xfc0
    bl GXS_LoadBG2Char
up_pal:
    bl _ZN8Graphics16LoadBGPaletteSubEv
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

void CSubPlayScreenClearMini::drawNumber(int x, int y, int value, int maxVal, int fileIdx)
{
    SBgPacHeader *pac = static_cast<SBgPacHeader *>(this->files[fileIdx].data);
    if (pac == NULL) {
        return;
    }

    u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    if (value > maxVal) {
        value = maxVal;
    }

    do {
        Graphics::ScreenCopy(x, y, 1, 2, &scr[(value % 10) * 2], gSubScreen0);
        value /= 10;
        x--;
    } while (value > 0);
}

#ifdef NONMATCHING
void CSubPlayScreenClearMini::drawDropItems(void)
{
    u16 *iconScr = this->itemIconCanvas.screen;
    u16 *nameScr = this->itemNameCanvas.screen;
    int y = 17;

    for (int i = 0; i < this->transferData->dropItemCount; i++) {
        if (this->transferData->dropItemIds[i] == 0) {
            break;
        }
        if (isCanvasValid(&this->itemIconCanvas)) {
            if (this->files[i + 13].data != NULL) {
                Graphics::ScreenCopy(9, y, 2, 2, iconScr, gSubScreen0);
            }
            iconScr += 4;
        }
        if (isCanvasValid(&this->itemNameCanvas)) {
            Graphics::ScreenCopy(13, y, 21, 2, nameScr, gSubScreen0);
            nameScr += 42;
        }
        y += 2;
    }
}

void CSubPlayScreenClearMini::drawResults(void)
{
    BOOL isLose = FALSE;
    if (IsPlayMatchLost()) {
        isLose = TRUE;
    }

    this->drawNumber(27, 5, this->transferData->baseScore, 999999, 2);
    this->drawNumber(16, 7, this->transferData->bonusCount, 999, 2);
    this->drawNumber(19, 7, this->transferData->multiplier, 99, 2);
    this->drawNumber(27, 7, this->transferData->bonusScore, 999999, 2);
    this->drawNumber(27, 9, this->transferData->totalScore, 9999999, 5);

    if (isLose) {
        this->drawNumber(24, 15, this->transferData->expGained, 999999, 6);
        this->drawNumber(24, 18, this->transferData->prestigeGained, 999999, 6);
        return;
    }

    this->drawNumber(26, 12, this->transferData->expGained, 999999, 3);
    this->drawNumber(26, 14, this->transferData->prestigeGained, 999999, 4);
    this->drawDropItems();

    if (this->isBonusMode == 0) {
        return;
    }

    if (this->blinkTimer > 0) {
        this->blinkTimer--;
        return;
    }

    SBgPacHeader *titlePac = static_cast<SBgPacHeader *>(this->files[7].data);
    if (titlePac != NULL) {
        if (this->blinkVisible != 0) {
            Graphics::ScreenFill(7, 9, 16, 2, 0, gSubScreen0);
            this->blinkVisible = 0;
        } else {
            u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(titlePac) + titlePac->screenOffset);
            Graphics::ScreenCopy(7, 9, 16, 2, scr, gSubScreen0);
            this->blinkVisible = 1;
        }
    }
    this->blinkTimer = 5;
}
#else
extern "C" void _ZN23CSubPlayScreenClearMini10drawNumberEiiiii(void);
extern "C" void _ZN23CSubPlayScreenClearMini13drawDropItemsEv(void);
extern "C" void _ZN8Graphics10ScreenFillEiiiitPt(void);

asm void CSubPlayScreenClearMini::drawDropItems(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r10, r0
    mov r9, #0
    ldr r7, [r10, #0x14]
    ldr r8, [r10, #0x28]
    mov r6, #0x11
    mov r11, r9
    ldr r5, =gSubScreen0
    mov r4, #0xc
    b drop_cond
drop_loop:
    ldr r0, [r10, #0x3c]
    add r0, r0, r9, lsl #1
    ldrh r0, [r0, #0x42]
    cmp r0, #0
    addeq sp, sp, #8
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r10, #0x14]
    mov r1, r11
    cmp r0, #0
    ldrne r0, [r10, #0x18]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq drop_name
    add r1, r9, #0xd
    mla r0, r1, r4, r10
    ldr r0, [r0, #0x40]
    cmp r0, #0
    beq drop_icon_next
    mov r2, #2
    str r7, [sp]
    mov r0, #9
    mov r1, r6
    mov r3, r2
    str r5, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
drop_icon_next:
    add r7, r7, #8
drop_name:
    ldr r0, [r10, #0x28]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x2c]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq drop_next
    str r8, [sp]
    mov r0, #0xd
    mov r1, r6
    mov r2, #0x15
    mov r3, #2
    str r5, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
    add r8, r8, #0x54
drop_next:
    add r6, r6, #2
    add r9, r9, #1
drop_cond:
    ldr r0, [r10, #0x3c]
    ldrh r0, [r0, #0x40]
    cmp r9, r0
    blt drop_loop
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}

asm void CSubPlayScreenClearMini::drawResults(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r10, r0
    mov r9, #0
    bl _Z15IsPlayMatchLostv
    cmp r0, #0
    ldr r0, [r10, #0x3c]
    mov r6, #0x1b
    ldr r3, [r0, #0x10]
    ldr r8, =0x000F423F
    mov r5, #5
    mov r0, r10
    mov r1, r6
    mov r2, r5
    str r8, [sp]
    mov r7, #2
    movne r9, #1
    str r7, [sp, #4]
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    rsb r0, r5, #0x3ec
    stmia sp, {r0, r7}
    ldr r0, [r10, #0x3c]
    mov r4, #0x10
    mov r11, #7
    ldr r3, [r0, #0xc]
    mov r0, r10
    mov r1, r4
    mov r2, r11
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    ldr r0, [r10, #0x3c]
    mov r1, #0x63
    ldr r3, [r0, #0x14]
    mov r0, r10
    stmia sp, {r1, r7}
    mov r1, #0x13
    mov r2, r11
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    ldr r1, [r10, #0x3c]
    mov r0, r10
    ldr r3, [r1, #0x18]
    mov r1, r6
    str r8, [sp]
    str r7, [sp, #4]
    mov r2, r11
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    ldr r0, [r10, #0x3c]
    ldr r2, =0x0098967F
    ldr r3, [r0, #0x1c]
    mov r1, r6
    stmia sp, {r2, r5}
    mov r5, #9
    mov r0, r10
    mov r2, r5
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    cmp r9, #0
    ldr r0, [r10, #0x3c]
    beq res_win
    ldr r3, [r0, #0x20]
    mov r4, #0x18
    mov r5, #6
    str r8, [sp]
    mov r0, r10
    mov r1, r4
    str r5, [sp, #4]
    mov r2, #0xf
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    ldr r1, [r10, #0x3c]
    mov r0, r10
    ldr r3, [r1, #0x24]
    mov r1, r4
    str r8, [sp]
    mov r2, #0x12
    str r5, [sp, #4]
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
res_win:
    ldr r3, [r0, #0x20]
    mov r6, #0x1a
    mov r2, #3
    str r8, [sp]
    str r2, [sp, #4]
    mov r0, r10
    mov r1, r6
    mov r2, #0xc
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    ldr r1, [r10, #0x3c]
    mov r0, r10
    ldr r3, [r1, #0x24]
    mov r1, r6
    str r8, [sp]
    mov r6, #4
    mov r2, #0xe
    str r6, [sp, #4]
    bl _ZN23CSubPlayScreenClearMini10drawNumberEiiiii
    mov r0, r10
    bl _ZN23CSubPlayScreenClearMini13drawDropItemsEv
    ldrb r0, [r10, #0x10]
    cmp r0, #0
    addeq sp, sp, #8
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrsh r0, [r10, #0x12]
    cmp r0, #0
    subgt r0, r0, #1
    addgt sp, sp, #8
    strgth r0, [r10, #0x12]
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [r10, #0x94]
    cmp r1, #0
    beq res_blink_reset
    ldrb r0, [r10, #0x11]
    cmp r0, #0
    beq res_blink_show
    mov r8, #0
    ldr r6, =gSubScreen0
    str r8, [sp]
    mov r0, r11
    mov r1, r5
    mov r2, r4
    mov r3, r7
    str r6, [sp, #4]
    bl _ZN8Graphics10ScreenFillEiiiitPt
    strb r8, [r10, #0x11]
    b res_blink_reset
res_blink_show:
    ldr r0, [r1, #0xc]
    ldr r6, =gSubScreen0
    add r0, r1, r0
    str r0, [sp]
    mov r0, r11
    mov r1, r5
    mov r2, r4
    mov r3, r7
    str r6, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
    mov r0, #1
    strb r0, [r10, #0x11]
res_blink_reset:
    mov r0, #5
    strh r0, [r10, #0x12]
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenClearMini::update(int param)
{
    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 17)) {
            this->onLoadComplete();
        }
        break;
    case 2:
        if (this->prepareScreens()) {
            this->setState(3);
        }
        break;
    case 4:
        this->drawResults();
        this->screenManager->signalMain(1);
        if (this->transferData != NULL) {
            this->setState(5);
        }
        break;
    case 5:
        this->drawResults();
        break;
    }
}

void CSubPlayScreenClearMini::updateLate(void)
{
    switch (this->screenState) {
    case 3:
        this->uploadGraphics();
        this->setState(4);
        break;
    case 5:
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
        break;
    }
}

void CSubPlayScreenClearMini::init(void)
{
    this->screenState = 0;
    this->transferData = NULL;
    this->isBonusMode = 0;
    if (gGameData.isBonusDrop != 0) {
        this->isBonusMode = 1;
    }
    this->blinkVisible = 1;
    this->blinkTimer = 5;

    MI_CpuFill8(this->files, 0, sizeof(this->files));
    ClearCanvases(&this->itemIconCanvas, 2);

    gLogicThink.initMatchResources();
    if (!IsPlayMiniBattleReady()) {
        return;
    }

    CreateCanvas(&this->itemIconCanvas, 2, 6);
    CreateCanvas(&this->itemNameCanvas, 21, 6);
    this->loadFiles(1);
}

void CSubPlayScreenClearMini::close(void)
{
    Archive::Close(this->files, 17);
    this->freeFiles();
    gLogicThink.releaseMatchResources();
}
