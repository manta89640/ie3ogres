// clang-format off
#include "CSubTitleScreenProfileEdit.hpp"
#include "init/arm9_init.hpp"
#include "CBgMenuManager.hpp"
#include "CFontManager.hpp"
#include "GraphicsMode.hpp"
#include "graphics.hpp"
#include "pac.hpp"
// clang-format on

struct SProfileEditPackEntry {
    char *name;
    int index;
};

static const SProfileEditPackEntry sPackEntries[] = {
    { "sru_bg00.pac", 1 },
    { "sru_t00.pac", 2 },
    { "sru_w50.pac", 3 },
    { "sru_w51.pac", 4 },
    { NULL, 0 },
};

static inline BOOL IsCanvasValid(SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

void CSubTitleScreenProfileEdit::updateKeys(u16 pressed, u16 held) {}

void CSubTitleScreenProfileEdit::updateTP(TPData *tp) {}

int CSubTitleScreenProfileEdit::transfer(void *data)
{
    SProfileEditTransferData *req = static_cast<SProfileEditTransferData *>(data);
    if (req == NULL) {
        return 0;
    }

    if (this->screenManager->getCurSceneMain() != SCENE_TITLE_PROFILE_EDIT_MAIN) {
        return 0;
    }

    if (req->closeRequested) {
        this->screenState = 5;
        return 1;
    }

    this->editMode = req->editMode;
    if (req->name != NULL) {
        STD_CopyLString(this->name, req->name, 0x6d);
    }
    this->layoutApplied = false;
    return 1;
}

void CSubTitleScreenProfileEdit::loadFiles(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    Archive::RequestNewRead("/data_iz/pic2d/menu/MMProfu.SPF_", &this->files[0]);
}

void CSubTitleScreenProfileEdit::unpackFiles(void)
{
    char *archiveData = static_cast<char *>(this->files[0].data);
    for (const SProfileEditPackEntry *entry = sPackEntries; entry->name != NULL; entry++) {
        Archive::ReadFromSFP(entry->name, &this->files[entry->index], archiveData);
    }
}

void CSubTitleScreenProfileEdit::freeFiles(void)
{
    for (int i = 0; i < 5; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CSubTitleScreenProfileEdit::setupScreens(void)
{
    void *pac = this->files[1].data;
    if (pac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), 0, 1);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 1);
    }

    int tileOffset = 0;
    pac = this->files[2].data;
    if (pac != NULL) {
        tileOffset = Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), 1, 2);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 2);
    }

    pac = this->files[3].data;
    if (pac != NULL) {
        tileOffset = Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), tileOffset + 1, 3);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 3);
    }

    pac = this->files[4].data;
    if (pac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), tileOffset + 1, 4);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 4);
    }

    if (IsCanvasValid(&this->nameCanvas)) {
        Graphics::SetupScreen(
            this->nameCanvas.screen, static_cast<u32>(this->nameCanvas.width * this->nameCanvas.height) * 2, 1, 0);
    }

    Graphics::LoadBGPaletteSub();
}

void CSubTitleScreenProfileEdit::applyLayout(void)
{
    if (this->layoutApplied) {
        return;
    }

    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);

    void *titlePac = this->files[2].data;
    if (titlePac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 1, 0, 1, 1, 1, 2, 30, 3, 2, static_cast<u16 *>(PAC_PSC_GetScreenPtr(titlePac)) + 5 * 32 + 20);
    }

    void *nameWindowPac = this->files[3].data;
    if (nameWindowPac != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 2, 1, 0, 10, 32, 7, 3, PAC_PSC_GetScreenPtr(nameWindowPac));
    }

    void *helpWindowPac = this->files[4].data;
    if (helpWindowPac != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 2, 1, 0, 19, 32, 5, 4, PAC_PSC_GetScreenPtr(helpWindowPac));
    }

    this->drawName();
    gBgMenuManager.updateGraphics(ENGINE_SUB);
    this->layoutApplied = true;
}

void CSubTitleScreenProfileEdit::drawName(void)
{
    if (!IsCanvasValid(&this->nameCanvas)) {
        return;
    }

    gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 3, 1, 2, 11, 30, 7, 0, this->nameCanvas.screen);
    ClearCanvasTiles(&this->nameCanvas);

    char text[0x100];
    STD_CopyLString(text, this->name, 0x6d);
    if (this->blinkTimer < 15) {
        STD_ConcatenateString(text, "\x81\x51");
    }

    char line[0x50];
    for (int i = 0; i < 3; i++) {
        STD_CopyLString(line, &text[i * 36], 37);
        Graphics::ApplyFontBlankCode(line);
        gFont12Manager->setSpacing(1, 2);
        gFont12Manager->drawTextTile4bpp(
            3, i * 14 + 3, line, 3, CFontManager::ALIGNEMENT_LEFT, this->nameCanvas.tile, this->nameCanvas.width * 8,
            this->nameCanvas.height * 8, NULL, 0);
        if (STD_GetStringLength(line) < 36) {
            break;
        }
    }

    this->nameCanvas.dirty = true;
    DC_FlushRange(this->nameCanvas.tile, this->nameCanvas.width * this->nameCanvas.height * 0x20);
}

void CSubTitleScreenProfileEdit::uploadGraphics(void)
{
    void *bgPac = this->files[1].data;
    if (bgPac != NULL) {
        GXS_LoadBG0Char(PAC_PSC_GetCharacterPtr(bgPac), 0, PAC_PSC_GetCharacterSize(bgPac));
        GXS_LoadBG0Scr(PAC_PSC_GetScreenPtr(bgPac), 0, PAC_PSC_GetScreenSize(bgPac));
    }

    MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
    u32 charOffset = Graphics::LoadBGXCharSub(1, this->files[2].data, 0x20);
    charOffset = Graphics::LoadBGXCharSub(1, this->files[3].data, charOffset);
    Graphics::LoadBGXCharSub(1, this->files[4].data, charOffset);

    MI_CpuClearFast(G2S_GetBG2CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);
    if (IsCanvasValid(&this->nameCanvas)) {
        this->nameCanvas.offset = 0x20;
    }

    Graphics::LoadBGPaletteSub();
}

void CSubTitleScreenProfileEdit::uploadNameCanvas(void)
{
    if (IsCanvasValid(&this->nameCanvas) && this->nameCanvas.dirty) {
        this->nameCanvas.dirty = false;
        GXS_LoadBG2Char(
            this->nameCanvas.tile, this->nameCanvas.offset,
            this->nameCanvas.width * this->nameCanvas.height * 0x20);
    }
}

void CSubTitleScreenProfileEdit::init(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    this->editMode = 0;
    this->name[0] = '\0';
    this->layoutApplied = false;
    this->screenManager->endGraphics(1);
    SetupSubGraphicsMode(6);
    gBgMenuManager.init(ENGINE_SUB);
    ClearCanvases(&this->nameCanvas, 1);
    CreateCanvas(&this->nameCanvas, 30, 7);
    this->blinkTimer = 0;
    this->nameLength = 0;
    this->loadFiles();
    this->screenState = 1;
}

void CSubTitleScreenProfileEdit::update(int param)
{
    if (!this->isFading()) {
        this->blinkTimer = (this->blinkTimer + 1) % 30;
        if (this->editMode != 0) {
            this->blinkTimer = 29;
        }
        if (this->blinkTimer == 15 || this->blinkTimer == 0) {
            this->layoutApplied = false;
        }

        int length = STD_GetStringLength(this->name);
        if (this->nameLength != length) {
            this->blinkTimer = 0;
            this->nameLength = length;
            this->layoutApplied = false;
        }
    }

    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 5)) {
            this->unpackFiles();
            this->setupScreens();
            this->screenState = 2;
        }
        break;

    case 3:
        this->applyLayout();
        this->screenState = 4;
        break;

    case 4:
        this->applyLayout();
        break;
    }
}

void CSubTitleScreenProfileEdit::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        this->uploadGraphics();
        this->screenState = 3;
        break;

    case 4:
        this->uploadNameCanvas();
        gBgMenuManager.draw(ENGINE_SUB);
        if (this->editMode == 2) {
            this->screenState = 5;
        }
        break;
    }
}

void CSubTitleScreenProfileEdit::close(void)
{
    Archive::Close(this->files, 5);
    this->freeFiles();
    gBgMenuManager.finalize(ENGINE_SUB);
    FreeCanvases(&this->nameCanvas, 1);
    ResetSubGraphicsMode();
    this->screenManager->startGraphics(1);
}
