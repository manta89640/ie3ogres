// clang-format off
#include "playscreen/CSubPlayScreenWc.hpp"
#include "CBgMenuManager.hpp"
#include "CFontManager.hpp"
#include "CWirelessUtil.hpp"
#include "graphics.hpp"
// clang-format on

struct SWcPacHeader {
    u32 count;
    u32 plttOffs;
    u32 plttSize;
    u32 screenOffset;
    u32 screenSize;
    u32 charOffset;
    u32 charSize;
};

struct SWcPackEntry {
    char *name;
    int fileIndex;
};

static ATTRIBUTE_ALIGN(4) char sWcBackgroundPac[] = "wmup_bg00.pac";
static ATTRIBUTE_ALIGN(4) char sWcSignalLevelPac[] = "wc_level.pac";
static ATTRIBUTE_ALIGN(4) char sWcWindowPac[] = "wmu_w00.pac";
static ATTRIBUTE_ALIGN(4) char sWcTitlePac[] = "wmu_t00.pac";
static ATTRIBUTE_ALIGN(4) char sWcOverlayWindowPac[] = "wmup_w03.pac";

static const SWcPackEntry sPackEntries[] = {
    { sWcBackgroundPac, 1 },
    { sWcSignalLevelPac, 2 },
    { sWcWindowPac, 3 },
    { sWcTitlePac, 4 },
    { sWcOverlayWindowPac, 6 },
    { NULL, 0 },
};

static inline BOOL isCanvasValid(const SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

int CSubPlayScreenWc::transfer(void *data)
{
    SWcTransferData *req = static_cast<SWcTransferData *>(data);
    int sceneId = req->sceneId;

    if (sceneId != 0x5A && sceneId != 0x62 && sceneId != 0x76 && sceneId != 0x77 && sceneId != 0x3F && sceneId != 0x40
        && sceneId != 0x37 && sceneId != 0x48 && sceneId != 0x49) {
        return -1;
    }

    if (req->bannerIdx >= 0x11) {
        return -1;
    }

    MI_CpuCopy8(req, &this->transferData, sizeof(this->transferData));
    req->textDirty = false;
    return 1;
}

void CSubPlayScreenWc::loadFiles(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    Archive::RequestNewRead("/data_iz/pic2d/STSWic.SPF_", &this->files[0]);
    this->screenState = 1;
}

void CSubPlayScreenWc::unpackFiles(void)
{
    char *archiveData = static_cast<char *>(this->files[0].data);
    if (archiveData == NULL) {
        return;
    }

    const SWcPackEntry *entry = sPackEntries;
    while (entry->name != NULL) {
        Archive::ReadFromSFP(entry->name, &this->files[entry->fileIndex], archiveData);
        entry++;
    }
}

void CSubPlayScreenWc::freeFiles(void)
{
    for (int i = 0; i < 7; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CSubPlayScreenWc::setupScreens(void)
{
    SWcPacHeader *bgPac = static_cast<SWcPacHeader *>(this->files[1].data);
    if (bgPac != NULL) {
        Graphics::SetupScreen(reinterpret_cast<u8 *>(bgPac) + bgPac->screenOffset, bgPac->screenSize, 0, 1);
        Graphics::LoadTempPaletteFromPac(bgPac, ENGINE_SUB, 1);
    }

    int tileOffset = 0;
    SWcPacHeader *messageWindowPac = static_cast<SWcPacHeader *>(this->files[3].data);
    if (messageWindowPac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(messageWindowPac) + messageWindowPac->screenOffset, messageWindowPac->screenSize, 1, 3);
        Graphics::LoadTempPaletteFromPac(messageWindowPac, ENGINE_SUB, 3);
    }

    SWcPacHeader *titlePac = static_cast<SWcPacHeader *>(this->files[4].data);
    if (titlePac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(titlePac) + titlePac->screenOffset, titlePac->screenSize, tileOffset + 1, 4);
        Graphics::LoadTempPaletteFromPac(titlePac, ENGINE_SUB, 4);
    }

    SWcPacHeader *optionalWindowPac = static_cast<SWcPacHeader *>(this->files[5].data);
    if (optionalWindowPac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(optionalWindowPac) + optionalWindowPac->screenOffset, optionalWindowPac->screenSize, tileOffset + 1, 5);
        Graphics::LoadTempPaletteFromPac(optionalWindowPac, ENGINE_SUB, 5);
    }

    SWcPacHeader *overlayWindowPac = static_cast<SWcPacHeader *>(this->files[6].data);
    if (overlayWindowPac != NULL) {
        Graphics::SetupScreen(
            reinterpret_cast<u8 *>(overlayWindowPac) + overlayWindowPac->screenOffset, overlayWindowPac->screenSize, tileOffset + 1, 6);
        Graphics::LoadTempPaletteFromPac(overlayWindowPac, ENGINE_SUB, 6);
    }

    tileOffset = 0;
    SWcPacHeader *signalPac = static_cast<SWcPacHeader *>(this->files[2].data);
    if (signalPac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(signalPac) + signalPac->screenOffset, signalPac->screenSize, 1, 2);
        Graphics::LoadTempPaletteFromPac(signalPac, ENGINE_SUB, 2);
    }

    BOOL ready = this->messageCanvas.screen != NULL && this->messageCanvas.tile != NULL;
    if (ready) {
        Graphics::SetupScreen(
            this->messageCanvas.screen,
            static_cast<u32>(this->messageCanvas.width * this->messageCanvas.height) * 2, tileOffset + 1, 0);
    }
}

void CSubPlayScreenWc::uploadGraphics(void)
{
    SWcPacHeader *bgPac = static_cast<SWcPacHeader *>(this->files[1].data);
    if (bgPac != NULL) {
        GXS_LoadBG0Char(reinterpret_cast<u8 *>(bgPac) + bgPac->charOffset, 0, bgPac->charSize);
        GXS_LoadBG0Scr(reinterpret_cast<u8 *>(bgPac) + bgPac->screenOffset, 0, bgPac->screenSize);
    }

    MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

    u32 charOffset = 0x20;
    charOffset = Graphics::LoadBGXCharSub(1, this->files[3].data, charOffset);
    charOffset = Graphics::LoadBGXCharSub(1, this->files[4].data, charOffset);
    charOffset = Graphics::LoadBGXCharSub(1, this->files[5].data, charOffset);
    Graphics::LoadBGXCharSub(1, this->files[6].data, charOffset);

    MI_CpuClearFast(G2S_GetBG2CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);

    charOffset = Graphics::LoadBGXCharSub(2, this->files[2].data, 0x20);
    if (isCanvasValid(&this->messageCanvas)) {
        this->messageCanvas.offset = charOffset;
    }

    Graphics::LoadBGPaletteSub();
}

void CSubPlayScreenWc::uploadCanvasTiles(void)
{
    if (isCanvasValid(&this->messageCanvas) && this->messageCanvas.dirty) {
        this->messageCanvas.dirty = false;
        GXS_LoadBG2Char(
            this->messageCanvas.tile, this->messageCanvas.offset,
            static_cast<u32>(this->messageCanvas.width * this->messageCanvas.height) * 0x20);
    }
}

void CSubPlayScreenWc::drawMessage(int topY, int windowHeight)
{
    BOOL ready = this->messageCanvas.screen != NULL && this->messageCanvas.tile != NULL;
    if (!ready) {
        return;
    }

    s8 y = static_cast<s8>(topY + (windowHeight - 8) / 2);
    gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 5, 1, 4, y, 24, 8, 0, this->messageCanvas.screen);
    ClearCanvasTiles(&this->messageCanvas);

    if (!this->transferData.textDirty) {
        return;
    }

    this->transferData.textDirty = false;
    gFont12Manager->setSpacing(1, 4);
    int textY = (64 - (this->transferData.lineCount * 20 - 6)) / 2;
    Graphics::DrawTextTileWithRuby(
        this->transferData.messageText, this->messageCanvas.tile, this->messageCanvas.width * 8,
        this->messageCanvas.height * 8, 3, 3, 1, 0, 0, textY, CFontManager::ALIGNEMENT_CENTER);
    gFont12Manager->resetSpacing();

    this->messageCanvas.dirty = true;
    DC_FlushRange(
        this->messageCanvas.tile,
        static_cast<u32>(this->messageCanvas.width * this->messageCanvas.height) * 0x20);
}

#pragma push
#pragma opt_propagation off
void CSubPlayScreenWc::updateSignalIcon(void)
{
    gBgMenuManager.deleteID(ENGINE_SUB, 1, 0);

    SWcPacHeader *signalPac = static_cast<SWcPacHeader *>(this->files[2].data);
    if (signalPac == NULL) {
        return;
    }

    int level = gWirelessUtil.getSignalLevel();
    this->transferData.signalLevel = level;
    if (level < 0) {
        return;
    }

    int frame = level > 3 ? 3 : level;
    u8 *screen = reinterpret_cast<u8 *>(signalPac) + signalPac->screenOffset;
    u8 *frameData = screen + frame * 8;
    gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 2, 30, 0, 2, 2, 2, frameData);
}

void CSubPlayScreenWc::updateMenu(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);

    if (this->transferData.messageText != NULL || this->transferData.textDirty) {
        SWcPacHeader *messageWindowPac = static_cast<SWcPacHeader *>(this->files[3].data);
        if (messageWindowPac != NULL) {
            gBgMenuManager.addStatic(
                ENGINE_SUB, 1, 0, 3, 1, 2, 10, 28, 9, 3, reinterpret_cast<u8 *>(messageWindowPac) + messageWindowPac->screenOffset);
        }
        this->drawMessage(10, 9);
    }

    SWcPacHeader *titlePac = static_cast<SWcPacHeader *>(this->files[4].data);
    if (titlePac != NULL) {
        u8 *screen = reinterpret_cast<u8 *>(titlePac) + titlePac->screenOffset;
        int frame = this->transferData.bannerIdx - 1;
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 2, 1, 1, 5, 30, 3, 4, screen + frame * 0xB4);
    }

    this->updateSignalIcon();
    gBgMenuManager.updateGraphics(ENGINE_SUB);
}
#pragma pop

void CSubPlayScreenWc::init(void)
{
    this->screenState = 0;
    this->transferData.sceneId = 0;
    this->transferData.bannerIdx = 1;
    this->transferData.signalLevel = -1;
    this->transferData.messageText = NULL;
    this->transferData.textDirty = false;
    this->transferData.lineCount = 0;

    gBgMenuManager.init(ENGINE_SUB);
    ClearCanvases(&this->messageCanvas, 1);
    CreateCanvas(&this->messageCanvas, 24, 8);
    this->loadFiles();
}

void CSubPlayScreenWc::update(int param)
{
    (void)param;

    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 7)) {
            this->unpackFiles();
            this->setupScreens();
            this->screenState = 2;
        }
        break;

    case 3:
        this->updateMenu();
        break;
    }
}

void CSubPlayScreenWc::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        this->uploadGraphics();
        this->fadeIn();
        this->screenState = 3;
        break;

    case 3:
        this->uploadCanvasTiles();
        gBgMenuManager.draw(ENGINE_SUB);
        break;
    }
}

void CSubPlayScreenWc::close(void)
{
    Archive::Close(this->files, 7);
    this->freeFiles();
    gBgMenuManager.finalize(ENGINE_SUB);
    FreeCanvases(&this->messageCanvas, 1);
}
