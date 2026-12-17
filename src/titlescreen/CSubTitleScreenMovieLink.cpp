// clang-format off
#include "CSubTitleScreenMovieLink.hpp"
#include <string.h>
#include "CBgMenuManager.hpp"
#include "GraphicsMode.hpp"
#include "graphics.hpp"
#include "pac.hpp"
// clang-format on

struct SMovieLinkPackEntry {
    char *name;
    int index;
};

struct SMovieLinkScreenLayer {
    int fileIndex;
    int palette;
};

struct SSjisChar {
    char bytes[3];
};

static const SMovieLinkPackEntry sPackEntries[] = {
    { "el_bg00.pac", 1 },
    { "elup_w01.pac", 2 },
    { NULL, 0 },
};

static inline BOOL IsCanvasValid(const SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

void CSubTitleScreenMovieLink::loadFiles(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    Archive::RequestNewRead("/data_iz/pic2d/menu/SMMovieLink.SPF_", &this->files[0]);
    this->screenState = 1;
}

#ifdef NONMATCHING
void CSubTitleScreenMovieLink::unpackFiles(void)
{
    char *archiveData = static_cast<char *>(this->files[0].data);
    if (archiveData == NULL) {
        return;
    }

    for (const SMovieLinkPackEntry *entry = sPackEntries; entry->name != NULL; entry++) {
        Archive::ReadFromSFP(entry->name, &this->files[entry->index], archiveData);
    }

    while (!Archive::TryFinalize(this->files, 3)) {
        OS_Sleep(1);
    }
}
#else
extern "C" {
void _ZN7Archive11ReadFromSFPEPcP9SFileDataS0_(void);
void _ZN7Archive11TryFinalizeEP9SFileDatai(void);
}

asm void CSubTitleScreenMovieLink::unpackFiles(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r4, r0
    ldr r7, [r4, #0x2c]
    cmp r7, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, [pc, #0x6c]
    ldr r8, [pc, #0x6c]
    ldr r0, [r0]
    cmp r0, #0
    beq _02124D80
    add r6, r4, #0x2c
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
    add r0, r4, #0x2c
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
    add r0, r4, #0x2c
    bl _ZN7Archive11TryFinalizeEP9SFileDatai
    cmp r0, #0
    beq _02124D9C
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
    dcd sPackEntries
    dcd sPackEntries

}
#endif

void CSubTitleScreenMovieLink::freeFiles(void)
{
    for (int i = 0; i < 3; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#ifdef NONMATCHING
#pragma optimization_level 2
void CSubTitleScreenMovieLink::setupScreens(void)
{
    void *pac = this->files[1].data;
    if (pac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), 0, 1);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 1);
    }

    const SMovieLinkScreenLayer layers[] = {
        { 2, 2 },
        { -1, -1 },
    };

    int tileOffset = 0;
    for (const SMovieLinkScreenLayer *layer = layers; layer->fileIndex != -1; layer++) {
        pac = this->files[layer->fileIndex].data;
        if (pac != NULL) {
            tileOffset = Graphics::SetupScreen(
                PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), tileOffset + 1, layer->palette);
            Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, layer->palette);
        }
    }

    MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
    DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));

    u32 charOffset = 0x20;
    SCanvas *canvas = &this->textCanvas;
    for (int i = 0; i < 1; i++, canvas++) {
        if (IsCanvasValid(canvas)) {
            tileOffset = Graphics::SetupScreen(
                canvas->screen, static_cast<u32>(canvas->width * canvas->height) * 2, tileOffset + 1, 0);
            canvas->offset = charOffset;
            charOffset += canvas->width * canvas->height * 0x20;
        }
    }

    if (IsCanvasValid(&this->textCanvas)) {
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, 0, 15, 32, 9, 0, this->textCanvas.screen);
    }

    Graphics::LoadBGPaletteSub();
}
#pragma optimization_level reset
#else
extern "C" {
void _ZN8Graphics11SetupScreenEPvmii(void);
void _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti(void);
void _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv(void);
void _ZN8Graphics16LoadBGPaletteSubEv(void);
}

static const SMovieLinkScreenLayer sScreenLayers[] = {
    { 2, 2 },
    { -1, -1 },
};

asm void CSubTitleScreenMovieLink::setupScreens(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x30
    mov r10, r0
    ldr r7, [r10, #0x38]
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
    ldr r0, =sScreenLayers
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
    ldr r7, [r0, #0x2c]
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
    mov r0, #9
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

void CSubTitleScreenMovieLink::uploadGraphics(void)
{
    void *pac = this->files[1].data;
    if (pac != NULL) {
        GXS_LoadBG0Char(PAC_PSC_GetCharacterPtr(pac), 0, PAC_PSC_GetCharacterSize(pac));
        GXS_LoadBG0Scr(PAC_PSC_GetScreenPtr(pac), 0, PAC_PSC_GetScreenSize(pac));
    }

    MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
    Graphics::LoadBGXCharSub(1, this->files[2].data, 0x20);

    MI_CpuClearFast(G2S_GetBG2CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);
}

void CSubTitleScreenMovieLink::refreshView(void)
{
    if (this->viewDirty || memcmp(&this->view, &this->shownView, sizeof(this->view)) != 0) {
        this->viewDirty = true;
        MI_CpuCopy8(&this->view, &this->shownView, sizeof(this->view));
    }

    if (this->viewDirty) {
        this->applyLayout();
        this->viewDirty = false;
    }
}

void CSubTitleScreenMovieLink::applyLayout(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);

    void *pac;
    if (this->view.visible && (pac = this->files[2].data) != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, 0, 15, 32, 9, 2, PAC_PSC_GetScreenPtr(pac));
    }

    gBgMenuManager.updateGraphics(ENGINE_SUB);
}

extern SSjisChar gMovieLinkColumnLabel;
extern SSjisChar gMovieLinkRowLabel;

#ifdef NONMATCHING
#pragma opt_propagation off
void CSubTitleScreenMovieLink::drawQuestionText(void)
{
    BOOL show = TRUE;
    if (this->view.row < 0 || this->view.column < 0) {
        show = FALSE;
    }
    if (!this->view.visible) {
        show = FALSE;
    }
    if (!IsCanvasValid(&this->textCanvas)) {
        show = FALSE;
    }

    if (!show) {
        memset(G2S_GetBG2ScrPtr(), 0, 0x800);
        return;
    }

    u16 *screen = static_cast<u16 *>(G2S_GetBG2ScrPtr()) + 15 * 32;
    for (int i = 1; i < 9 * 32; i++) {
        *screen++ = i;
    }

    MI_CpuFill8(this->textCanvas.tile, 0, this->textCanvas.width * this->textCanvas.height * 0x20);

    char text[0x80] = { 0 };
    SSjisChar *rowLabel = &gMovieLinkRowLabel;
    SSjisChar *columnLabel = &gMovieLinkColumnLabel;
    SSjisChar row = { "\x82\x50" };
    SSjisChar column = { "\x82\x60" };
    row.bytes[1] += this->view.row;
    *rowLabel = row;
    column.bytes[1] += this->view.column;
    *columnLabel = column;

    MI_CpuClearFast(text, sizeof(text));
    sprintf(text, "\x83J\x81[\x83h\x82\xC9\x82\xA0\x82\xE9[\x95\x5C/\x82\xD0\x82\xE5\x82\xA4]\x82\xCC");
    Graphics::DrawTextTileWithRuby(
        text, this->textCanvas.tile, this->textCanvas.width * 8, this->textCanvas.height * 8, 3, 8, 1, 1, 10, 12,
        CFontManager::ALIGNEMENT_LEFT);

    MI_CpuClearFast(text, sizeof(text));
    sprintf(
        text,
        "[\x8F" "c/\x82\xBD\x82\xC4]%s[\x8Ds\x96\xDA/\x82\xAC\x82\xE5\x82\xA4\x82\xDF]\x81@[\x89\xA1/\x82\xE6\x82\xB1]%s"
        "[\x97\xF1\x96\xDA/\x82\xEA\x82\xC2\x82\xDF]\x82\xC9[\x8F\x91/\x82\xA9]\x82\xA2\x82\xC4\x82\xA0\x82\xE9\x82\xCC\x82\xCD\x81H",
        rowLabel->bytes, columnLabel->bytes);
    Graphics::DrawTextTileWithRuby(
        text, this->textCanvas.tile, this->textCanvas.width * 8, this->textCanvas.height * 8, 3, 8, 1, 1, 10, 32,
        CFontManager::ALIGNEMENT_LEFT);

    DC_FlushRange(this->textCanvas.tile, this->textCanvas.width * this->textCanvas.height * 0x20);
    GXS_LoadBG2Char(
        this->textCanvas.tile, this->textCanvas.offset, this->textCanvas.width * this->textCanvas.height * 0x20);
}
#pragma opt_propagation reset
#else
extern "C" void _ZN8Graphics20DrawTextTileWithRubyEPcPviiiiiiiiN12CFontManager9AlignmentE(void);
extern char gMovieLinkQuestionHeader[];
extern char gMovieLinkQuestionFormat[];

static const char sColumnBase[4] = "\x82\x60";
static const char sRowBase[4] = "\x82\x50";

asm void CSubTitleScreenMovieLink::drawQuestionText(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xa4
    mov r10, r0
    ldrsb r0, [r10, #0x26]
    mov r1, #1
    mov r9, #0
    cmp r0, #0
    ldrgesb r0, [r10, #0x27]
    cmpge r0, #0
    ldrb r0, [r10, #0x24]
    movlt r1, #0
    cmp r0, #0
    ldr r0, [r10, #0x10]
    moveq r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x14]
    cmpne r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    moveq r1, #0
    cmp r1, #0
    bne _021251D0
    bl G2S_GetBG2ScrPtr
    mov r1, #0
    mov r2, #0x800
    bl memset
    add sp, sp, #0xa4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_021251D0:
    bl G2S_GetBG2ScrPtr
    add r0, r0, #0x3c0
    mov r1, #1
_021251DC:
    strh r1, [r0], #2
    add r1, r1, #1
    cmp r1, #0x120
    blt _021251DC
    ldrh r2, [r10, #0x1c]
    ldrh r1, [r10, #0x1e]
    ldr r0, [r10, #0x14]
    mul r3, r2, r1
    mov r1, r9
    mov r2, r3, lsl #5
    bl MI_CpuFill8
    add r1, sp, #0x22
    mov r0, #0x20
_02125210:
    strb r9, [r1]
    strb r9, [r1, #1]
    strb r9, [r1, #2]
    strb r9, [r1, #3]
    add r1, r1, #4
    subs r0, r0, #1
    bne _02125210
    ldr r0, =sRowBase
    ldr r3, =sColumnBase
    ldrb r1, [r0, #1]
    ldrb r2, [r0]
    ldrb r0, [r0, #2]
    strb r1, [sp, #0x20]
    ldrsb r5, [sp, #0x20]
    ldrsb r1, [r10, #0x26]
    ldrb r4, [r3, #1]
    ldr r8, =gMovieLinkRowLabel
    add r1, r5, r1
    and r6, r1, #0xff
    ldrb r5, [r3]
    strb r4, [sp, #0x1d]
    strb r6, [r8, #1]
    strb r2, [r8]
    strb r0, [r8, #2]
    ldrb r4, [r3, #2]
    strb r2, [sp, #0x1f]
    strb r0, [sp, #0x21]
    strb r1, [sp, #0x20]
    ldrsb r6, [sp, #0x1d]
    ldrsb r3, [r10, #0x27]
    ldr r7, =gMovieLinkColumnLabel
    mov r0, r9
    add r3, r6, r3
    and r6, r3, #0xff
    add r1, sp, #0x22
    mov r2, #0x80
    strb r5, [sp, #0x1c]
    strb r4, [sp, #0x1e]
    strb r3, [sp, #0x1d]
    strb r5, [r7]
    strb r6, [r7, #1]
    strb r4, [r7, #2]
    bl MIi_CpuClearFast
    ldr r1, =gMovieLinkQuestionHeader
    add r0, sp, #0x22
    bl sprintf
    mov r6, #3
    str r6, [sp]
    mov r5, #8
    str r5, [sp, #4]
    mov r4, #1
    str r4, [sp, #8]
    str r4, [sp, #0xc]
    mov r11, #0xa
    str r11, [sp, #0x10]
    mov r0, #0xc
    str r0, [sp, #0x14]
    str r9, [sp, #0x18]
    ldrh r2, [r10, #0x1c]
    ldrh r3, [r10, #0x1e]
    ldr r1, [r10, #0x14]
    add r0, sp, #0x22
    mov r2, r2, lsl #3
    mov r3, r3, lsl #3
    bl _ZN8Graphics20DrawTextTileWithRubyEPcPviiiiiiiiN12CFontManager9AlignmentE
    mov r2, #0x80
    mov r0, r9
    add r1, sp, #0x22
    bl MIi_CpuClearFast
    ldr r1, =gMovieLinkQuestionFormat
    mov r2, r8
    mov r3, r7
    add r0, sp, #0x22
    bl sprintf
    str r6, [sp]
    str r5, [sp, #4]
    str r4, [sp, #8]
    str r4, [sp, #0xc]
    str r11, [sp, #0x10]
    mov r1, #0x20
    str r1, [sp, #0x14]
    str r9, [sp, #0x18]
    ldrh r2, [r10, #0x1c]
    ldrh r3, [r10, #0x1e]
    ldr r1, [r10, #0x14]
    add r0, sp, #0x22
    mov r2, r2, lsl #3
    mov r3, r3, lsl #3
    bl _ZN8Graphics20DrawTextTileWithRubyEPcPviiiiiiiiN12CFontManager9AlignmentE
    ldrh r2, [r10, #0x1c]
    ldrh r1, [r10, #0x1e]
    ldr r0, [r10, #0x14]
    mul r1, r2, r1
    mov r1, r1, lsl #5
    bl DC_FlushRange
    ldrh r3, [r10, #0x1c]
    ldrh r2, [r10, #0x1e]
    ldr r0, [r10, #0x14]
    ldr r1, [r10, #0x18]
    mul r2, r3, r2
    mov r2, r2, lsl #5
    bl GXS_LoadBG2Char
    add sp, sp, #0xa4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}

}
#endif

void CSubTitleScreenMovieLink::init(void)
{
    this->screenManager->endGraphics(1);
    SetupSubGraphicsMode(6);
    gBgMenuManager.init(ENGINE_SUB);
    ClearCanvases(&this->textCanvas, 1);
    CreateCanvas(&this->textCanvas, 32, 9);
    ClearCanvasTiles(&this->textCanvas);
    MI_CpuClearFast(this->files, sizeof(this->files));

    this->screenState = 0;
    this->view.visible = false;
    this->view.layoutApplied = false;
    this->view.row = -1;
    this->view.column = -1;
    this->shownView.visible = false;
    this->shownView.layoutApplied = false;
    this->shownView.row = -1;
    this->shownView.column = -1;

    this->loadFiles();
}

void CSubTitleScreenMovieLink::update(int param)
{
    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 3)) {
            this->unpackFiles();
            this->setupScreens();
            this->screenState = 2;
        }
        break;

    case 3:
        this->refreshView();
        break;
    }
}

void CSubTitleScreenMovieLink::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        this->uploadGraphics();
        if (this->screenManager->getLoadedSceneSub() != SCENE_NONE) {
            this->fadeIn();
        }
        this->screenState = 3;
        break;

    case 3:
        gBgMenuManager.draw(ENGINE_SUB);
        this->drawQuestionText();
        break;
    }
}

void CSubTitleScreenMovieLink::close(void)
{
    SCanvas *canvas = &this->textCanvas;
    if (IsCanvasValid(canvas)) {
        MI_CpuFill8(canvas->tile, 0, canvas->width * canvas->height * 0x20);
        GXS_LoadBG1Char(canvas->tile, canvas->offset, canvas->width * canvas->height * 0x20);
    }

    Archive::Close(this->files, 3);
    this->freeFiles();
    this->screenManager->startGraphics(1);
    FreeCanvases(&this->textCanvas, 1);
}

int CSubTitleScreenMovieLink::transfer(void *data)
{
    if (data == NULL) {
        return -1;
    }

    MI_CpuCopy8(data, &this->view, sizeof(this->view));
    return 1;
}
