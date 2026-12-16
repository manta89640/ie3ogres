// clang-format off
#include "playscreen/CSubPlayScreenTactics.hpp"
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CAllocator.hpp"
#include "CBgMenuManager.hpp"
#include "CLogicThink.hpp"
#include "GameData.hpp"
#include "graphics.hpp"
// clang-format on

struct STacticsPacHeader {
    u32 count;
    u32 plttOffs;
    u32 plttSize;
    u32 screenOffset;
    u32 screenSize;
};

int CSubPlayScreenTactics::transfer(void *data)
{
    STacticsTransferData *req = static_cast<STacticsTransferData *>(data);
    if (req == NULL) {
        return -1;
    }

    if (this->screenState <= 3) {
        return 0;
    }

    if (this->tacticsId == req->tacticsId && req->forceReload == 0) {
        return 0;
    }

    req->forceReload = 0;
    this->tacticsId = req->tacticsId;
    this->forceReload = req->forceReload;

    Archive::Close(this->files, 3);
    this->freeFiles();
    this->loadFiles(1);
    return 1;
}

void CSubPlayScreenTactics::requestTacticsDesc(void)
{
    if (this->tacticsId == 0) {
        return;
    }

    STacticsCmdInfo *info = gLogicThink.getTacticsCmdInfo(this->tacticsId);
    if (info == NULL) {
        return;
    }

    Archive::RequestNewReadEx("/data_iz/logic/tacticscmd.STR", &this->files[2], info->descStrIdx * 0x20, 0x80, 0);
}

void CSubPlayScreenTactics::loadFiles(int mode)
{
    this->loadMode = mode;
    if (mode == 1) {
        MI_CpuFill8(this->files, 0, sizeof(this->files));
        MI_CpuClearFast(gSubScreen2, sizeof(gSubScreen2));
        DC_FlushRange(gSubScreen2, sizeof(gSubScreen2));
        MI_CpuClearFast(gSubScreen1, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));

        Archive::RequestNewRead("/data_iz/pic2d/wc_level.pac_", &this->files[1]);
        Archive::RequestNewRead("/data_iz/pic2d/menu/msup_bg01.pac_", &this->files[0]);
        this->requestTacticsDesc();
    }

    this->screenState = 1;
}

void CSubPlayScreenTactics::allocCanvas(STacticsCanvas *canvas, int width, int height)
{
    int tileCount = width * height;
    canvas->width = static_cast<u16>(width);
    canvas->height = static_cast<u16>(height);

    if (canvas->screen == NULL) {
        canvas->screen = static_cast<u16 *>(gAllocator.allocate(static_cast<u32>(tileCount * 2)));
    }
    if (canvas->tile == NULL) {
        canvas->tile = static_cast<u8 *>(gAllocator.allocate(static_cast<u32>(tileCount * 0x20)));
    }

    u16 *screen = canvas->screen;
    if (screen == NULL || canvas->tile == NULL) {
        return;
    }

    for (u16 i = 0; i < tileCount; i++) {
        *screen++ = i;
    }

    MI_CpuFill8(canvas->tile, 0, static_cast<u32>(tileCount * 0x20));
    DC_FlushRange(canvas->tile, static_cast<u32>(tileCount * 0x20));
}

void CSubPlayScreenTactics::renderTacticsDesc(int canvasIdx)
{
    STacticsCanvas *canvas = &this->canvases[canvasIdx];
    this->allocCanvas(canvas, 30, 6);

    if (canvas->tile != NULL && this->files[2].data != NULL) {
        Graphics::DrawTextTileWithRuby(
            static_cast<char *>(this->files[2].data), canvas->tile, canvas->width * 8 + 2, canvas->height * 8, 3, 3, 1,
            2, 8, 2, CFontManager::ALIGNEMENT_LEFT);
    }
}

void CSubPlayScreenTactics::addDescMenuElement(void)
{
    if (this->canvases[0].screen == NULL) {
        return;
    }

    s8 x = static_cast<s8>((32 - this->canvases[0].width) / 2);
    s8 y = static_cast<s8>(24 - this->canvases[0].height);
    gBgMenuManager.addStatic(
        ENGINE_SUB, 1, 0, 1, 1, x, y, static_cast<u8>(this->canvases[0].width),
        static_cast<u8>(this->canvases[0].height), 0, this->canvases[0].screen);
}

void CSubPlayScreenTactics::freeFiles(void)
{
    for (int i = 0; i < 3; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

int CSubPlayScreenTactics::setupCanvasScreen(int canvasIdx, int tileOffset)
{
    STacticsCanvas *canvas = &this->canvases[canvasIdx];
    if (canvas->screen != NULL) {
        tileOffset = Graphics::SetupScreen(
            canvas->screen, static_cast<u32>(canvas->width * canvas->height) * 2, tileOffset + 1, 0);
    }
    return tileOffset;
}

u32 CSubPlayScreenTactics::uploadCanvasTiles(int canvasIdx, u32 charOffset)
{
    STacticsCanvas *canvas = &this->canvases[canvasIdx];
    if (canvas->tile != NULL) {
        GXS_LoadBG1Char(canvas->tile, charOffset, static_cast<u32>(canvas->width * canvas->height) * 0x20);
        charOffset += static_cast<u32>(canvas->width * canvas->height) * 0x20;
    }
    return charOffset;
}

#ifdef NONMATCHING
BOOL CSubPlayScreenTactics::stepSetupGraphics(void)
{
    BOOL done = FALSE;
    int tileOffset = 0;

    switch (this->setupStep) {
    case 0:
        SetupPlaySubBg(this->files[0].data, -1, 2);
        if (gGameData.isWirelessMatch && this->files[1].data != NULL) {
            Graphics::SetupScreen(this->files[1].data, tileOffset + 1, 1);
        }
        break;

    case 1:
        Graphics::LoadBGXCharSub(0, this->files[0].data, 0);
        if (this->files[0].data != NULL) {
            STacticsPacHeader *bgPac = static_cast<STacticsPacHeader *>(this->files[0].data);
            MI_CpuCopyFast(reinterpret_cast<u8 *>(bgPac) + bgPac->screenOffset, gSubScreen2, sizeof(gSubScreen2));
        }

        if (gGameData.isWirelessMatch) {
            Graphics::LoadBGXCharSub(2, this->files[1].data, 0x20);
            if (this->files[1].data != NULL) {
                STacticsPacHeader *wcPac = static_cast<STacticsPacHeader *>(this->files[1].data);
                this->wirelessIconScreen = reinterpret_cast<u8 *>(wcPac) + wcPac->screenOffset;
            }
        }

        MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
        break;

    case 2: {
        u32 charOffset = 0x20;
        this->setupCanvasScreen(0, tileOffset);
        this->uploadCanvasTiles(0, charOffset);
        done = TRUE;
        break;
    }
    }

    this->setupStep++;
    return done;
}
#else
extern "C" {
void _Z14SetupPlaySubBgPvii(void);
void _ZN8Graphics11SetupScreenEPvii(void);
void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
void _ZN10CAllocator10deallocateEPv(void);
void _ZN7Archive5CloseEP9SFileDatai(void);
}

asm BOOL CSubPlayScreenTactics::stepSetupGraphics(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r5, r0
    ldr r1, [r5, #0x10]
    mov r4, #0
    cmp r1, #0
    mov r7, #1
    beq _step0
    cmp r1, #1
    beq _step1
    cmp r1, #2
    beq _step2
    b _done
_step0:
    ldr r0, [r5, #0x14]
    sub r1, r7, #2
    mov r2, #2
    bl _Z14SetupPlaySubBgPvii
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    ldrne r0, [r5, #0x20]
    cmpne r0, #0
    beq _done
    mov r2, r7
    add r1, r4, #1
    bl _ZN8Graphics11SetupScreenEPvii
    b _done
_step1:
    ldr r1, [r5, #0x14]
    mov r0, r4
    mov r2, r4
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r2, [r5, #0x14]
    cmp r2, #0
    beq _skipBgScr
    ldr r0, [r2, #0xc]
    ldr r1, =gSubScreen2
    add r0, r2, r0
    mov r2, #0x800
    bl MIi_CpuCopyFast
_skipBgScr:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq _clearBg1
    ldr r1, [r5, #0x20]
    mov r2, #0x20
    mov r0, #2
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r1, [r5, #0x20]
    cmp r1, #0
    ldrne r0, [r1, #0xc]
    addne r0, r1, r0
    strne r0, [r5, #0x44]
_clearBg1:
    bl G2S_GetBG1CharPtr
    mov r6, #0x20
    mov r1, r0
    mov r2, r6
    mov r0, #0
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r6
    bl DC_FlushRange
    b _done
_step2:
    mov r1, r4
    mov r2, r4
    mov r6, #0x20
    bl setupCanvasScreen
    mov r0, r5
    mov r1, r4
    mov r2, r6
    bl uploadCanvasTiles
    mov r4, r7
_done:
    ldr r1, [r5, #0x10]
    mov r0, r4
    add r1, r1, #1
    str r1, [r5, #0x10]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CSubPlayScreenTactics::update(int param)
{
    (void)param;

    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 3)) {
            if (this->loadMode == 1) {
                this->screenState = 2;
                this->setupStep = 0;
                this->renderTacticsDesc(0);
            }
        }
        break;

    case 3:
        gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);
        this->addDescMenuElement();
        this->screenState = 4;
        // fallthrough
    case 4:
        DrawWirelessSignalIcon(30, 0, this->wirelessIconScreen, gSubScreen0);
        break;
    }
}

void CSubPlayScreenTactics::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        if (this->stepSetupGraphics()) {
            if (gGameData.isWirelessMatch) {
                G2S_SetWnd0Position(240, 0, 255, 15);
                GXS_SetVisibleWnd(GX_WNDMASK_W0);
                G2S_SetWnd0InsidePlane(
                    GX_WND_PLANEMASK_BG0 | GX_WND_PLANEMASK_BG1 | GX_WND_PLANEMASK_BG2 | GX_WND_PLANEMASK_BG3, FALSE);
                G2S_SetWndOutsidePlane(
                    GX_WND_PLANEMASK_BG0 | GX_WND_PLANEMASK_BG1 | GX_WND_PLANEMASK_BG2 | GX_WND_PLANEMASK_BG3, TRUE);
            }
            this->fadeIn();
            this->screenState = 3;
        }
        break;

    case 4:
        DC_FlushRange(gSubScreen2, sizeof(gSubScreen2));
        GXS_LoadBG0Scr(gSubScreen2, 0, sizeof(gSubScreen2));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
        Graphics::LoadBGPaletteSub();
        break;
    }
}

void CSubPlayScreenTactics::init(void)
{
    this->screenState = 0;
    this->wirelessIconScreen = NULL;
    MI_CpuFill8(this->canvases, 0, sizeof(this->canvases));
    this->loadFiles(1);
}

#ifdef NONMATCHING
void CSubPlayScreenTactics::close(void)
{
    if (gGameData.isWirelessMatch) {
        GXS_SetVisibleWnd(GX_WNDMASK_NONE);
    }

    for (int i = 0; i < 1; i++) {
        if (this->canvases[i].screen != NULL) {
            gAllocator.deallocate(this->canvases[i].screen);
            this->canvases[i].screen = NULL;
        }
        if (this->canvases[i].tile != NULL) {
            gAllocator.deallocate(this->canvases[i].tile);
            this->canvases[i].tile = NULL;
        }
    }

    Archive::Close(this->files, 3);
    this->freeFiles();
}
#else
asm void CSubPlayScreenTactics::close(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r1, =gGameData
    mov r9, #0
    mov r10, r0
    ldrb r0, [r1, #0x1a]
    mov r4, #0xc
    ldr r8, =gAllocator
    cmp r0, #0
    ldrne r1, =0x04001000
    mov r7, r9
    ldrne r0, [r1]
    mov r6, r9
    bicne r0, r0, #0xe000
    strne r0, [r1]
    mov r5, r4
    mov r11, r4
    b _loopCond
_loopBody:
    mla r0, r9, r5, r10
    ldr r1, [r0, #0x38]
    cmp r1, #0
    beq _checkTile
    mov r0, r8
    bl _ZN10CAllocator10deallocateEPv
    mla r0, r9, r4, r10
    str r7, [r0, #0x38]
_checkTile:
    mla r0, r9, r11, r10
    ldr r1, [r0, #0x3c]
    cmp r1, #0
    beq _loopNext
    mov r0, r8
    bl _ZN10CAllocator10deallocateEPv
    mov r0, #0xc
    mla r0, r9, r0, r10
    str r6, [r0, #0x3c]
_loopNext:
    add r9, r9, #1
_loopCond:
    cmp r9, #1
    blt _loopBody
    add r0, r10, #0x14
    mov r1, #3
    bl _ZN7Archive5CloseEP9SFileDatai
    mov r0, r10
    bl freeFiles
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
