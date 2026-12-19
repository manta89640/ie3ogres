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

#pragma opt_propagation off
BOOL CSubPlayScreenTactics::stepSetupGraphics(void)
{
    BOOL done = FALSE;
    int tileOffset = 0;
    int flag = 1;

    switch (this->setupStep) {
    case 0:
        SetupPlaySubBg(this->files[0].data, -1, 2);
        if (gGameData.isWirelessMatch && this->files[1].data != NULL) {
            Graphics::SetupScreen(this->files[1].data, tileOffset + 1, flag);
        }
        break;

    case 1:
        Graphics::LoadBGXCharSub(0, this->files[0].data, 0);
        if (this->files[0].data != NULL) {
            STacticsPacHeader *bgPac = static_cast<STacticsPacHeader *>(this->files[0].data);
            MI_CpuCopyFast(reinterpret_cast<u8 *>(bgPac) + bgPac->screenOffset, gSubScreen2, sizeof(gSubScreen2));
        }

        if (gGameData.isWirelessMatch) {
            u32 charOffset = 0x20;
            Graphics::LoadBGXCharSub(2, this->files[1].data, charOffset);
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
        done = flag;
        break;
    }
    }

    this->setupStep++;
    return done;
}
#pragma opt_propagation reset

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

#pragma optimization_level 2
#pragma opt_common_subs off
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
#pragma opt_common_subs reset
#pragma optimization_level reset
