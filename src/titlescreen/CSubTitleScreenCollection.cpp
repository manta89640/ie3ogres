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

#ifdef NONMATCHING
void CSubTitleScreenCollection::unpackFiles(void)
{
    static const SCollectionPackEntry sPackEntries[] = {
        { "bgmup_bg01.pac", 1 },
        { "clup_bg00.pac", 2 },
        { NULL, 0 },
    };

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
#else
extern "C" {
void _ZN7Archive11ReadFromSFPEPcP9SFileDataS0_(void);
void _ZN7Archive11TryFinalizeEP9SFileDatai(void);
void _ZN8Graphics11SetupScreenEPvmii(void);
void _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti(void);
void _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv(void);
void _ZN8Graphics16LoadBGPaletteSubEv(void);
}

static const SCollectionPackEntry sCollectionPackEntries[] = {
    { "bgmup_bg01.pac", 1 },
    { "clup_bg00.pac", 2 },
    { NULL, 0 },
};

static const SCollectionLayer sCollectionLayers[] = {
    { 2, 2 },
    { -1, -1 },
};

asm void CSubTitleScreenCollection::unpackFiles(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r4, r0
    ldr r7, [r4, #0x3c]
    cmp r7, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, =sCollectionLayers+0x10
    ldr r8, =sCollectionPackEntries
    ldr r0, [r0]
    cmp r0, #0
    beq _02124D80
    add r6, r4, #0x3c
    mov r5, #0xc
_02124D64:
    ldr r3, [r8, #4]
    mov r2, r7
    mla r1, r3, r5, r6
    bl _ZN7Archive11ReadFromSFPEPcP9SFileDataS0_
    ldr r0, [r8, #8]!
    cmp r0, #0
    bne _02124D64
_02124D80:
    add r0, r4, #0x3c
    mov r1, #3
    bl _ZN7Archive11TryFinalizeEP9SFileDatai
    cmp r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r6, #1
    mov r5, #3
_02124D9C:
    mov r0, r6
    bl OS_Sleep
    mov r1, r5
    add r0, r4, #0x3c
    bl _ZN7Archive11TryFinalizeEP9SFileDatai
    cmp r0, #0
    beq _02124D9C
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

void CSubTitleScreenCollection::freeFiles(void)
{
    for (int i = 0; i < 3; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
void CSubTitleScreenCollection::setupScreens(void)
{
    int tileIdx;
    void *pac = this->files[1].data;
    if (pac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), 0, 1);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 1);
    }

    SCollectionLayer layers[] = {
        { 2, 2 },
        { -1, -1 },
    };

    tileIdx = 0;
    for (SCollectionLayer *layer = layers; layer->fileIndex != -1; layer++) {
        int fileIndex = layer->fileIndex;
        int palette = layer->palette;
        pac = this->files[fileIndex].data;
        if (pac != NULL) {
            tileIdx = Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), tileIdx + 1, palette);
            Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, palette);
        }
    }

    MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
    DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));

    u32 charOffset = 0x20;
    SCanvas *canvas = this->canvases;
    for (int i = 0; i < 1; i++, canvas++) {
        if (IsCanvasReady(canvas)) {
            tileIdx = Graphics::SetupScreen(canvas->screen, canvas->width * canvas->height * 2, tileIdx + 1, 0);
            canvas->offset = charOffset;
            charOffset += canvas->width * canvas->height * 0x20;
        }
    }

    if (IsCanvasReady(&this->canvases[0])) {
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, 0, 15, 32, 8, 0, this->canvases[0].screen);
    }

    Graphics::LoadBGPaletteSub();
}
#pragma opt_common_subs reset
#pragma optimization_level reset
#else

asm void CSubTitleScreenCollection::setupScreens(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x30
    mov r10, r0
    ldr r7, [r10, #0x48]
    mov r5, #0
    mov r11, #1
    cmp r7, #0
    mov r2, r5
    beq _02124E34
    ldr r0, [r7, #0xc]
    ldr r1, [r7, #0x10]
    mov r3, r11
    add r0, r7, r0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r0, r7
    mov r1, r11
    mov r2, r11
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_02124E34:
    ldr r0, =sCollectionLayers
    add r8, sp, #0x20
    ldmia r0, {r0, r1, r2, r3}
    stmia r8, {r0, r1, r2, r3}
    mov r6, #0
    mvn r4, #0
    b _02124E98
_02124E50:
    mov r0, #0xc
    ldmia r8, {r1, r9}
    mla r0, r1, r0, r10
    ldr r7, [r0, #0x3c]
    cmp r7, #0
    beq _02124E94
    ldr r0, [r7, #0xc]
    ldr r1, [r7, #0x10]
    mov r3, r9
    add r0, r7, r0
    add r2, r6, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r6, r0
    mov r0, r7
    mov r1, r11
    mov r2, r9
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_02124E94:
    add r8, r8, #8
_02124E98:
    ldr r0, [r8]
    cmp r0, r4
    bne _02124E50
    ldr r7, =gSubScreen0
    mov r8, #0
    mov r4, #0x800
    mov r0, r8
    mov r1, r7
    mov r2, r4
    bl MIi_CpuClearFast
    mov r0, r7
    mov r1, r4
    bl DC_FlushRange
    add r7, r10, #0x10
    mov r4, #0x20
    b _02124F38
_02124ED8:
    ldr r0, [r7]
    mov r1, r5
    cmp r0, #0
    ldrne r0, [r7, #4]
    cmpne r0, #0
    movne r1, r11
    cmp r1, #0
    beq _02124F30
    ldrh r2, [r7, #0xc]
    ldrh r1, [r7, #0xe]
    ldr r0, [r7]
    mov r3, r5
    mul r1, r2, r1
    mov r1, r1, lsl #1
    add r2, r6, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    str r4, [r7, #8]
    ldrh r2, [r7, #0xc]
    ldrh r1, [r7, #0xe]
    mov r6, r0
    mul r0, r2, r1
    add r4, r4, r0, lsl #5
_02124F30:
    add r8, r8, #1
    add r7, r7, #0x14
_02124F38:
    cmp r8, #1
    blt _02124ED8
    ldr r0, [r10, #0x10]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x14]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02124FA0
    ldr r4, [r10, #0x10]
    mov r1, #1
    mov r2, #0
    str r1, [sp]
    stmib sp, {r1, r2}
    mov r0, #0xf
    str r0, [sp, #0xc]
    mov r0, #0x20
    str r0, [sp, #0x10]
    mov r0, #8
    str r0, [sp, #0x14]
    str r2, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r3, r2
    str r4, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
_02124FA0:
    bl _ZN8Graphics16LoadBGPaletteSubEv
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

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
