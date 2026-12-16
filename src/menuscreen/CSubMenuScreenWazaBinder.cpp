// clang-format off
#include "menuscreen/CSubMenuScreenWazaBinder.hpp"
#include <string.h>
#include "init/arm9_init.hpp"
#include "CAllocator.hpp"
#include "CBgMenuManager.hpp"
#include "CFileIO.hpp"
#include "GraphicsMode.hpp"
#include "graphics.hpp"
#include "pac.hpp"
// clang-format on

struct SWazaBinderPackEntry {
    char *name;
    int index;
};

struct SWazaBinderScreenLayer {
    int fileIndex;
    int palette;
};

static const SWazaBinderPackEntry sPackEntries[] = {
    { "chup_bg.pac", 1 },
    { "waza_u_bg00.pac", 2 },
    { "chup_t00.pac", 3 },
    { "waza_u_s00.pac", 4 },
    { NULL, 0 },
};

static inline BOOL IsCanvasValid(const SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

void CSubMenuScreenWazaBinder::loadFiles(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    Archive::RequestNewRead("/data_iz/pic2d/menu/SMWazaBinder.SPF_", &this->files[0]);
    this->screenState = 1;
}

#ifdef NONMATCHING
void CSubMenuScreenWazaBinder::unpackFiles(void)
{
    char *archiveData = static_cast<char *>(this->files[0].data);
    if (archiveData == NULL) {
        return;
    }

    for (const SWazaBinderPackEntry *entry = sPackEntries; entry->name != NULL; entry++) {
        Archive::ReadFromSFP(entry->name, &this->files[entry->index], archiveData);
    }

    while (!Archive::TryFinalize(this->files, 5)) {
        OS_Sleep(1);
    }
}
#else
extern "C" {
void _ZN7Archive11ReadFromSFPEPcP9SFileDataS0_(void);
void _ZN7Archive11TryFinalizeEP9SFileDatai(void);
}

asm void CSubMenuScreenWazaBinder::unpackFiles(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r4, r0
    ldr r7, [r4, #0x134]
    cmp r7, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, [pc, #0x6c]
    ldr r8, [pc, #0x6c]
    ldr r0, [r0]
    cmp r0, #0
    beq _02124D80
    add r6, r4, #0x134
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
    add r0, r4, #0x134
    mov r1, #5
    bl _ZN7Archive11TryFinalizeEP9SFileDatai
    cmp r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r6, #1
    mov r5, #5
_02124D9C:
    mov r0, r6
    bl OS_Sleep
    mov r1, r5
    add r0, r4, #0x134
    bl _ZN7Archive11TryFinalizeEP9SFileDatai
    cmp r0, #0
    beq _02124D9C
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
    dcd sPackEntries
    dcd sPackEntries

}
#endif

void CSubMenuScreenWazaBinder::loadDescText(void)
{
    MI_CpuClearFast(this->descText, sizeof(this->descText));
    if (this->view.wazaId <= 0) {
        return;
    }
    if (this->view.textOffset < 0) {
        return;
    }

    const char *path = "/data_iz/logic/sp_binder.STR";
    void *strData = NULL;
    int size = 0;
    if (gAllocator.fileIO) {
        size = gAllocator.fileIO->readDirect(path, &strData, &gAllocator, 0, 0, FALSE, 1);
    }
    if (size <= 0) {
        return;
    }

    sprintf(this->descText, static_cast<char *>(strData) + this->view.textOffset);
    gAllocator.deallocate(strData);
}

void CSubMenuScreenWazaBinder::freeFiles(void)
{
    for (int i = 0; i < 5; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#ifdef NONMATCHING
#pragma optimization_level 2
void CSubMenuScreenWazaBinder::setupScreens(void)
{
    void *pac = this->files[2].data;
    if (pac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), 0, 2);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 2);
    }

    pac = this->files[1].data;
    if (pac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(pac), PAC_PSC_GetScreenSize(pac), 0, 1);
        Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, 1);
    }

    const SWazaBinderScreenLayer layers[] = {
        { 3, 3 },
        { 4, 4 },
        { -1, -1 },
    };

    int tileOffset = 0;
    for (const SWazaBinderScreenLayer *layer = layers; layer->fileIndex != -1; layer++) {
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
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 2, 2, 0, 18, 32, 6, 0, this->textCanvas.screen);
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

static const SWazaBinderScreenLayer sScreenLayers[] = {
    { 3, 3 },
    { 4, 4 },
    { -1, -1 },
};

asm void CSubMenuScreenWazaBinder::setupScreens(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x38
    mov r10, r0
    ldr r7, [r10, #0x14c]
    mov r11, #0
    mov r4, #1
    cmp r7, #0
    mov r2, r11
    beq _02124EF4
    ldr r0, [r7, #0xc]
    mov r5, #2
    ldr r1, [r7, #0x10]
    mov r3, r5
    add r0, r7, r0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r0, r7
    mov r2, r5
    mov r1, r4
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_02124EF4:
    ldr r7, [r10, #0x140]
    cmp r7, #0
    beq _02124F28
    ldr r0, [r7, #0xc]
    ldr r1, [r7, #0x10]
    mov r3, r4
    add r0, r7, r0
    mov r2, #0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r0, r7
    mov r1, r4
    mov r2, r4
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_02124F28:
    ldr r5, =sScreenLayers
    add r4, sp, #0x20
    ldmia r5!, {r0, r1, r2, r3}
    mov r8, r4
    stmia r4!, {r0, r1, r2, r3}
    ldmia r5, {r0, r1}
    stmia r4, {r0, r1}
    mov r6, #0
    mov r5, #1
    mvn r4, #0
    b _02124F9C
_02124F54:
    mov r0, #0xc
    ldmia r8, {r1, r9}
    mla r0, r1, r0, r10
    ldr r7, [r0, #0x134]
    cmp r7, #0
    beq _02124F98
    ldr r0, [r7, #0xc]
    ldr r1, [r7, #0x10]
    mov r3, r9
    add r0, r7, r0
    add r2, r6, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r6, r0
    mov r0, r7
    mov r1, r5
    mov r2, r9
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_02124F98:
    add r8, r8, #8
_02124F9C:
    ldr r0, [r8]
    cmp r0, r4
    bne _02124F54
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
    add r7, r10, #0x110
    mov r4, #0x20
    b _0212503C
_02124FDC:
    ldr r0, [r7]
    mov r1, r11
    cmp r0, #0
    ldrne r0, [r7, #4]
    cmpne r0, #0
    movne r1, r5
    cmp r1, #0
    beq _02125034
    ldrh r2, [r7, #0xc]
    ldrh r1, [r7, #0xe]
    ldr r0, [r7]
    mov r3, r11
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
_02125034:
    add r8, r8, #1
    add r7, r7, #0x14
_0212503C:
    cmp r8, #1
    blt _02124FDC
    ldr r0, [r10, #0x110]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x114]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _021250A8
    ldr r4, [r10, #0x110]
    mov r0, #2
    mov r2, #0
    str r0, [sp]
    stmib sp, {r0, r2}
    mov r0, #0x12
    str r0, [sp, #0xc]
    mov r0, #0x20
    str r0, [sp, #0x10]
    mov r0, #6
    str r0, [sp, #0x14]
    str r2, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r3, r2
    mov r1, #1
    str r4, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
_021250A8:
    bl _ZN8Graphics16LoadBGPaletteSubEv
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubMenuScreenWazaBinder::applyLayout(void)
{
    if (this->view.layout == 0) {
        void *bgPac = this->files[1].data;
        if (bgPac != NULL) {
            if (this->screenState == 3) {
                Graphics::SetupScreen(PAC_PSC_GetScreenPtr(bgPac), PAC_PSC_GetScreenSize(bgPac), 0, 1);
            }
            GXS_LoadBG0Char(PAC_PSC_GetCharacterPtr(bgPac), 0, PAC_PSC_GetCharacterSize(bgPac));
            GXS_LoadBG0Scr(PAC_PSC_GetScreenPtr(bgPac), 0, PAC_PSC_GetScreenSize(bgPac));
        }

        MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
        u32 charOffset = Graphics::LoadBGXCharSub(1, this->files[3].data, 0x20);
        Graphics::LoadBGXCharSub(1, this->files[4].data, charOffset);

        if (this->screenState == 2) {
            MI_CpuClearFast(G2S_GetBG2CharPtr(), 0x20);
            DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);
        }

        void *titlePac = this->files[3].data;
        if (titlePac != NULL) {
            gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, 2, 2, 28, 10, 3, PAC_PSC_GetScreenPtr(titlePac));
        }

        void *slotPac = this->files[4].data;
        if (slotPac != NULL) {
            gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, 0, 12, 32, 3, 4, PAC_PSC_GetScreenPtr(slotPac));
        }

        this->view.layoutApplied = true;
    } else if (this->view.layout == 1) {
        void *bgPac = this->files[2].data;
        if (bgPac != NULL) {
            Graphics::SetupScreen(PAC_PSC_GetScreenPtr(bgPac), PAC_PSC_GetScreenSize(bgPac), 0, 2);
            GXS_LoadBG0Char(PAC_PSC_GetCharacterPtr(bgPac), 0, PAC_PSC_GetCharacterSize(bgPac));
            GXS_LoadBG0Scr(PAC_PSC_GetScreenPtr(bgPac), 0, PAC_PSC_GetScreenSize(bgPac));
        }

        MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
        memset(G2S_GetBG1ScrPtr(), 0, 0x800);
        gBgMenuManager.deleteID(ENGINE_SUB, 1, 0);
        gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);
        gBgMenuManager.updateGraphics(ENGINE_SUB);

        this->view.layoutApplied = true;
    }
}

void CSubMenuScreenWazaBinder::refreshDescText(void)
{
    if (this->textDirty || memcmp(&this->view, &this->shownView, sizeof(this->view)) != 0) {
        this->textDirty = true;
        MI_CpuCopy8(&this->view, &this->shownView, sizeof(this->view));
    }

    if (this->textDirty) {
        this->loadDescText();
        this->textDirty = false;
    }
}

#ifdef NONMATCHING
void CSubMenuScreenWazaBinder::drawDescText(void)
{
    BOOL show = TRUE;
    if (this->view.wazaId < 0) {
        show = FALSE;
    }
    if (!this->view.visible) {
        show = FALSE;
    }
    SCanvas *canvas = &this->textCanvas;
    if (!IsCanvasValid(canvas)) {
        show = FALSE;
    }

    memset(G2S_GetBG2ScrPtr(), 0, 0x800);
    if (!show) {
        return;
    }

    u16 *screen = static_cast<u16 *>(G2S_GetBG2ScrPtr()) + 18 * 32;
    for (int i = 1; i < 6 * 32 + 1; i++) {
        *screen++ = i;
    }

    MI_CpuFill8(canvas->tile, 0, canvas->width * canvas->height * 0x20);
    Graphics::DrawTextTileWithRuby(
        this->descText, canvas->tile, canvas->width * 8, canvas->height * 8, 3, 3, 1, 2, 10, 2,
        CFontManager::ALIGNEMENT_LEFT);
    DC_FlushRange(canvas->tile, canvas->width * canvas->height * 0x20);
    GXS_LoadBG2Char(canvas->tile, canvas->offset, canvas->width * canvas->height * 0x20);
}
#else
extern "C" void _ZN8Graphics20DrawTextTileWithRubyEPcPviiiiiiiiN12CFontManager9AlignmentE(void);

asm void CSubMenuScreenWazaBinder::drawDescText(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x1c
    mov r7, r0
    add r0, r7, #0x100
    ldrsh r0, [r0, #0x28]
    mov r4, #0
    mov r5, #1
    cmp r0, #0
    ldrb r0, [r7, #0x124]
    movlt r5, r4
    add r6, r7, #0x110
    cmp r0, #0
    ldr r0, [r7, #0x110]
    moveq r5, #0
    cmp r0, #0
    ldrne r0, [r6, #4]
    cmpne r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    moveq r5, #0
    bl G2S_GetBG2ScrPtr
    mov r1, #0
    mov r2, #0x800
    bl memset
    cmp r5, #0
    addeq sp, sp, #0x1c
    ldmeqfd sp!, {r4, r5, r6, r7, pc}
    bl G2S_GetBG2ScrPtr
    add r0, r0, #0x480
    mov r1, #1
_0212541C:
    strh r1, [r0], #2
    add r1, r1, #1
    cmp r1, #0xc1
    blt _0212541C
    ldrh r2, [r6, #0xc]
    ldrh r1, [r6, #0xe]
    ldr r0, [r6, #4]
    mul r3, r2, r1
    mov r1, r4
    mov r2, r3, lsl #5
    bl MI_CpuFill8
    mov r0, #3
    str r0, [sp]
    str r0, [sp, #4]
    mov r0, #1
    str r0, [sp, #8]
    mov r1, #2
    str r1, [sp, #0xc]
    mov r0, #0xa
    str r0, [sp, #0x10]
    str r1, [sp, #0x14]
    str r4, [sp, #0x18]
    ldrh r2, [r6, #0xc]
    ldrh r3, [r6, #0xe]
    ldr r1, [r6, #4]
    add r0, r7, #0xd
    mov r2, r2, lsl #3
    mov r3, r3, lsl #3
    bl _ZN8Graphics20DrawTextTileWithRubyEPcPviiiiiiiiN12CFontManager9AlignmentE
    ldrh r2, [r6, #0xc]
    ldrh r1, [r6, #0xe]
    ldr r0, [r6, #4]
    mul r1, r2, r1
    mov r1, r1, lsl #5
    bl DC_FlushRange
    ldrh r3, [r6, #0xc]
    ldrh r2, [r6, #0xe]
    ldmib r6, {r0, r1}
    mul r2, r3, r2
    mov r2, r2, lsl #5
    bl GXS_LoadBG2Char
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

void CSubMenuScreenWazaBinder::init(void)
{
    this->screenManager->endGraphics(1);
    SetupSubGraphicsMode(6);
    gBgMenuManager.init(ENGINE_SUB);
    ClearCanvases(&this->textCanvas, 1);
    CreateCanvas(&this->textCanvas, 32, 6);
    ClearCanvasTiles(&this->textCanvas);
    MI_CpuClearFast(this->files, sizeof(this->files));

    this->screenState = 0;
    this->textDirty = false;
    MI_CpuClearFast(this->descText, sizeof(this->descText));

    this->view.layout = 0;
    this->shownView.layout = 0;
    this->view.wazaId = -1;
    this->view.textOffset = -1;
    this->shownView.wazaId = -1;
    this->shownView.textOffset = -1;
    this->view.visible = false;
    this->view.layoutApplied = false;
    this->shownView.visible = false;
    this->shownView.layoutApplied = false;

    if (this->screenManager->getLoadedSceneSub() == SCENE_MENU_MINNA) {
        this->view.layout = 1;
    }

    this->loadFiles();
}

void CSubMenuScreenWazaBinder::update(int param)
{
    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 5)) {
            this->unpackFiles();
            this->setupScreens();
            this->screenState = 2;
        }
        break;

    case 5:
        this->refreshDescText();
        if (!this->view.layoutApplied) {
            switch (this->view.layout) {
            case 0:
                this->screenState = 3;
                break;
            case 1:
                this->screenState = 4;
                break;
            }
        }
        break;
    }
}

void CSubMenuScreenWazaBinder::updateLate(void)
{
    switch (this->screenState) {
    case 2:
    case 3:
    case 4:
        this->applyLayout();
        if (this->screenState == 2) {
            this->fadeIn();
        }
        this->screenState = 5;
        break;

    case 5:
        gBgMenuManager.draw(ENGINE_SUB);
        this->drawDescText();
        break;
    }
}

void CSubMenuScreenWazaBinder::close(void)
{
    SCanvas *canvas = &this->textCanvas;
    if (IsCanvasValid(canvas)) {
        MI_CpuFill8(canvas->tile, 0, canvas->width * canvas->height * 0x20);
        GXS_LoadBG1Char(canvas->tile, canvas->offset, canvas->width * canvas->height * 0x20);
    }

    Archive::Close(this->files, 5);
    this->freeFiles();
    this->screenManager->startGraphics(1);
    FreeCanvases(&this->textCanvas, 1);
}

int CSubMenuScreenWazaBinder::transfer(void *data)
{
    if (data == NULL) {
        return -1;
    }

    MI_CpuCopy8(data, &this->view, sizeof(this->view));
    return 1;
}
