// clang-format off
#include "CSubTitleScreenCollection.hpp"

#include <nitro.h>
#include <string.h>

#include "CBgMenuManager.hpp"
#include "GraphicsMode.hpp"
#include "archive.hpp"
#include "graphics.hpp"
#include "pac.hpp"
#include "init/arm9_init.hpp"  // IWYU pragma: keep
// clang-format on

struct SCollectionPackEntry {
    char *name;
    int fileIndex;
};

struct SCollectionLayer {
    int fileIndex;
    int palette;
};

static inline BOOL IsCanvasReady(SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

void CSubTitleScreenCollection::requestFiles(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    Archive::RequestNewRead("/data_iz/pic2d/menu/SMCollection.SPF_", &this->files[0]);
    this->state = 1;
}

static const SCollectionPackEntry sPackEntries[] = {
    { "bgmup_bg01.pac", 1 },
    { "clup_bg00.pac", 2 },
    { NULL, 0 },
};

void CSubTitleScreenCollection::unpackFiles(void)
{
    char *archive = static_cast<char *>(this->files[0].data);
    if (archive == NULL) {
        return;
    }

    for (const SCollectionPackEntry *entry = sPackEntries; entry->name != NULL; entry++) {
        Archive::ReadFromSFP(entry->name, &this->files[entry->fileIndex], archive);
    }

    while (!Archive::TryFinalize(this->files, 3)) {
        OS_Sleep(1);
    }
}

void CSubTitleScreenCollection::freeFiles(void)
{
    for (int i = 0; i < 3; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#pragma push
#pragma optimization_level 2
#pragma opt_common_subs off
#pragma opt_propagation off
#pragma opt_rebuildlogicals off
void CSubTitleScreenCollection::setupScreens(void)
{
    int tileOffset = 0;
    void *pac = this->files[1].data;
    if (pac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), tileOffset, 1);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 1);
    }

    SCollectionLayer layers[] = {
        { 2, 2 },
        { -1, -1 },
    };

    tileOffset = 0;
    for (SCollectionLayer *layer = layers; layer->fileIndex != -1; layer++) {
        int fileIndex = layer->fileIndex;
        int palette = layer->palette;
        pac = this->files[fileIndex].data;
        if (pac != NULL) {
            tileOffset = Graphics::SetupScreen(
                PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), tileOffset + 1, palette);
            Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, palette);
        }
    }

    MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
    DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));

    u32 charOffset = 0x20;
    SCanvas *canvas = this->canvases;
    for (int i = 0; i < 1; i++, canvas++) {
        BOOL ready = canvas->screen != NULL && canvas->tile != NULL;
        if (ready) {
            tileOffset = Graphics::SetupScreen(canvas->screen, canvas->width * canvas->height * 2, tileOffset + 1, 0);
            canvas->offset = charOffset;
            charOffset += canvas->width * canvas->height * 0x20;
        }
    }

    BOOL textReady = this->canvases[0].screen != NULL && this->canvases[0].tile != NULL;
    if (textReady) {
        u16 *screen = this->canvases[0].screen;
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, 0, 15, 32, 8, 0, screen);
    }

    Graphics::LoadBGPaletteSub();
}
#pragma pop

void CSubTitleScreenCollection::uploadGraphics(void)
{
    void *bg = this->files[1].data;
    if (bg != NULL) {
        GXS_LoadBG0Char(PAC_PSC_GetCharacterPtr(bg), 0, PAC_PSC_GetCharacterSize(bg));
        GXS_LoadBG0Scr(PAC_PSC_GetScreenPtr(bg), 0, PAC_PSC_GetScreenSize(bg));
    }

    MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
    Graphics::LoadBGXCharSub(1, this->files[2].data, 0x20);
    MI_CpuClearFast(G2S_GetBG2CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);
}

void CSubTitleScreenCollection::updateEntryInfo(void)
{
    if (this->dirty || memcmp(&this->entry, &this->shownEntry, sizeof(this->entry)) != 0) {
        this->dirty = TRUE;
        MI_CpuCopy8(&this->entry, &this->shownEntry, sizeof(this->entry));
    }

    if (this->dirty) {
        this->refreshMenu();
        this->dirty = FALSE;
    }
}

void CSubTitleScreenCollection::refreshMenu(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);

    void *pac;
    if (this->entry.visible && (pac = this->files[2].data) != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, 0, 16, 32, 8, 2, PAC_PSC_GetScreenPtr(pac));
    }

    gBgMenuManager.updateGraphics(ENGINE_SUB);
}

void CSubTitleScreenCollection::drawEntryInfo(void)
{
    BOOL show = TRUE;
    if (this->entry.number < 0) {
        show = FALSE;
    }
    if (!this->entry.visible) {
        show = FALSE;
    }
    if (!IsCanvasReady(&this->canvases[0])) {
        show = FALSE;
    }

    if (!show) {
        memset(G2S_GetBG2ScrPtr(), 0, 0x800);
        return;
    }

    u16 *scr = static_cast<u16 *>(G2S_GetBG2ScrPtr()) + 15 * 32;
    for (int i = 1; i < 0x100; i++, scr++) {
        *scr = i;
    }

    SCanvas *canvas = &this->canvases[0];
    MI_CpuFill8(canvas->tile, 0, canvas->width * canvas->height * 0x20);

    char text[0x80] = {};
    MI_CpuClearFast(text, sizeof(text));

    char number[8] = {};
    sprintf(number, "No %d", this->entry.number);
    Graphics::ConvertToFullWidth(number, text);
    Graphics::DrawTextTileWithRuby(
        text, canvas->tile, canvas->width * 8, canvas->height * 8, 3, 8, 1, 1, 10, 12, CFontManager::ALIGNEMENT_LEFT);

    MI_CpuClearFast(text, sizeof(text));
    sprintf(text, " \x81\x77%s\x81\x78", this->entry.name);
    Graphics::DrawTextTileWithRuby(
        text, canvas->tile, canvas->width * 8, canvas->height * 8, 3, 8, 1, 1, 10, 32, CFontManager::ALIGNEMENT_LEFT);

    DC_FlushRange(canvas->tile, canvas->width * canvas->height * 0x20);
    GXS_LoadBG2Char(canvas->tile, canvas->offset, canvas->width * canvas->height * 0x20);
}

void CSubTitleScreenCollection::init(void)
{
    this->manager->endGraphics(1);
    SetupSubGraphicsMode(6);
    gBgMenuManager.init(ENGINE_SUB);
    ClearCanvases(this->canvases, 1);
    CreateCanvas(&this->canvases[0], 32, 8);
    ClearCanvasTiles(&this->canvases[0]);
    MI_CpuClearFast(this->files, sizeof(this->files));

    this->state = 0;
    this->entry.visible = FALSE;
    this->entry.locked = FALSE;
    this->entry.number = -1;
    this->shownEntry.number = -1;
    this->entry.name = NULL;
    this->shownEntry.visible = FALSE;
    this->shownEntry.locked = FALSE;
    this->shownEntry.name = NULL;
    this->requestFiles();
}

void CSubTitleScreenCollection::update(BOOL param1)
{
    switch (this->state) {
    case 1:
        if (Archive::TryFinalize(this->files, 3)) {
            this->unpackFiles();
            this->setupScreens();
            this->state = 2;
        }
        break;
    case 3:
        this->updateEntryInfo();
        break;
    }
}

void CSubTitleScreenCollection::updateLate(void)
{
    switch (this->state) {
    case 2:
        this->uploadGraphics();
        this->fadeIn();
        this->state = 3;
        break;
    case 3:
        gBgMenuManager.draw(ENGINE_SUB);
        this->drawEntryInfo();
        break;
    }
}

void CSubTitleScreenCollection::close(void)
{
    if (IsCanvasReady(&this->canvases[0])) {
        MI_CpuFill8(this->canvases[0].tile, 0, this->canvases[0].width * this->canvases[0].height * 0x20);
        GXS_LoadBG1Char(
            this->canvases[0].tile, this->canvases[0].offset,
            this->canvases[0].width * this->canvases[0].height * 0x20);
    }

    Archive::Close(this->files, 3);
    this->freeFiles();
    this->manager->startGraphics(1);
    FreeCanvases(this->canvases, 1);
}

int CSubTitleScreenCollection::transfer(void *arg)
{
    if (arg == NULL) {
        return -1;
    }

    MI_CpuCopy8(arg, &this->entry, sizeof(this->entry));
    return 1;
}
