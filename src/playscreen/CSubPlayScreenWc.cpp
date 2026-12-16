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
    int index;
};

extern "C" const SWcPackEntry gWcPackEntries[];
extern "C" const SWcPackEntry gWcPackEntriesBase[];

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

#ifdef NONMATCHING
void CSubPlayScreenWc::unpackFiles(void)
{
    char *archiveData = static_cast<char *>(this->files[0].data);
    if (archiveData == NULL) {
        return;
    }

    const SWcPackEntry *entry = gWcPackEntries;
    while (entry->name != NULL) {
        Archive::ReadFromSFP(entry->name, &this->files[entry->index], archiveData);
        entry++;
    }
}
#else
extern "C" void _ZN7Archive11ReadFromSFPEPcP9SFileDataS0_(void);

asm void CSubPlayScreenWc::unpackFiles(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r6, [r0, #0x34]
    cmp r6, #0
    ldrne r1, =gWcPackEntries
    ldrne r7, =gWcPackEntriesBase
    ldrne r1, [r1]
    cmpne r1, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    add r5, r0, #0x34
    mov r4, #0xc
_loop:
    ldr r2, [r7, #4]
    mov r0, r1
    mla r1, r2, r4, r5
    mov r2, r6
    bl _ZN7Archive11ReadFromSFPEPcP9SFileDataS0_
    ldr r1, [r7, #8]!
    cmp r1, #0
    bne _loop
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CSubPlayScreenWc::freeFiles(void)
{
    for (int i = 0; i < 7; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#ifdef NONMATCHING
void CSubPlayScreenWc::setupScreens(void)
{
    SWcPacHeader *bgPac = static_cast<SWcPacHeader *>(this->files[1].data);
    if (bgPac != NULL) {
        Graphics::SetupScreen(reinterpret_cast<u8 *>(bgPac) + bgPac->screenOffset, bgPac->screenSize, 0, 1);
        Graphics::LoadTempPaletteFromPac(bgPac, ENGINE_SUB, 1);
    }

    int tileOffset = 0;
    SWcPacHeader *winPac = static_cast<SWcPacHeader *>(this->files[3].data);
    if (winPac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(winPac) + winPac->screenOffset, winPac->screenSize, 1, 3);
        Graphics::LoadTempPaletteFromPac(winPac, ENGINE_SUB, 3);
    }

    const SWcPacHeader *titlePac = static_cast<const SWcPacHeader *>(this->files[4].data);
    if (titlePac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(titlePac) + titlePac->screenOffset, titlePac->screenSize, tileOffset + 1, 4);
        Graphics::LoadTempPaletteFromPac(titlePac, ENGINE_SUB, 4);
    }

    SWcPacHeader *slot5Pac = static_cast<SWcPacHeader *>(this->files[5].data);
    if (slot5Pac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(slot5Pac) + slot5Pac->screenOffset, slot5Pac->screenSize, tileOffset + 1, 5);
        Graphics::LoadTempPaletteFromPac(slot5Pac, ENGINE_SUB, 5);
    }

    SWcPacHeader *win3Pac = static_cast<SWcPacHeader *>(this->files[6].data);
    if (win3Pac != NULL) {
        Graphics::SetupScreen(
            reinterpret_cast<u8 *>(win3Pac) + win3Pac->screenOffset, win3Pac->screenSize, tileOffset + 1, 6);
        Graphics::LoadTempPaletteFromPac(win3Pac, ENGINE_SUB, 6);
    }

    tileOffset = 0;
    const SWcPacHeader *wcPac = static_cast<const SWcPacHeader *>(this->files[2].data);
    if (wcPac != NULL) {
        tileOffset = Graphics::SetupScreen(
            reinterpret_cast<u8 *>(wcPac) + wcPac->screenOffset, wcPac->screenSize, 1, 2);
        Graphics::LoadTempPaletteFromPac(wcPac, ENGINE_SUB, 2);
    }

    if (isCanvasValid(&this->messageCanvas)) {
        Graphics::SetupScreen(
            this->messageCanvas.screen,
            static_cast<u32>(this->messageCanvas.width * this->messageCanvas.height) * 2, tileOffset + 1, 0);
    }
}
#else
extern "C" {
void _ZN8Graphics11SetupScreenEPvmii(void);
void _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti(void);
void _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv(void);
void _Z16ClearCanvasTilesP7SCanvas(void);
void _ZN12CFontManager10setSpacingEii(void);
void _ZN8Graphics20DrawTextTileWithRubyEPcPviiiiiiiiN12CFontManager9AlignmentE(void);
void _ZN12CFontManager12resetSpacingEv(void);
}

asm void CSubPlayScreenWc::setupScreens(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r6, r0
    ldr r5, [r6, #0x40]
    mov r4, #1
    cmp r5, #0
    beq _slot3
    ldr r0, [r5, #0xc]
    ldr r1, [r5, #0x10]
    mov r3, r4
    add r0, r5, r0
    mov r2, #0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r0, r5
    mov r1, r4
    mov r2, r4
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_slot3:
    ldr r8, [r6, #0x58]
    mov r5, #0
    cmp r8, #0
    beq _slot4
    ldr r0, [r8, #0xc]
    mov r7, #3
    ldr r1, [r8, #0x10]
    mov r2, r4
    mov r3, r7
    add r0, r8, r0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r5, r0
    mov r0, r8
    mov r1, r4
    mov r2, r7
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_slot4:
    ldr r8, [r6, #0x64]
    cmp r8, #0
    beq _slot5
    ldr r0, [r8, #0xc]
    mov r7, #4
    ldr r1, [r8, #0x10]
    mov r3, r7
    add r0, r8, r0
    add r2, r5, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r5, r0
    mov r0, r8
    mov r2, r7
    mov r1, #1
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_slot5:
    ldr r8, [r6, #0x70]
    cmp r8, #0
    beq _slot6
    ldr r0, [r8, #0xc]
    mov r7, #5
    ldr r1, [r8, #0x10]
    mov r3, r7
    add r0, r8, r0
    add r2, r5, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r5, r0
    mov r0, r8
    mov r2, r7
    mov r1, #1
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_slot6:
    ldr r8, [r6, #0x7c]
    cmp r8, #0
    beq _slot2
    ldr r0, [r8, #0xc]
    mov r7, #6
    ldr r1, [r8, #0x10]
    mov r3, r7
    add r0, r8, r0
    add r2, r5, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r0, r8
    mov r2, r7
    mov r1, #1
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_slot2:
    ldr r8, [r6, #0x4c]
    mov r5, #0
    cmp r8, #0
    beq _canvas
    ldr r0, [r8, #0xc]
    mov r7, #2
    ldr r1, [r8, #0x10]
    mov r2, r4
    mov r3, r7
    add r0, r8, r0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r5, r0
    mov r0, r8
    mov r1, r4
    mov r2, r7
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
_canvas:
    ldr r0, [r6, #0x20]
    mov r2, #0
    cmp r0, #0
    ldrne r1, [r6, #0x24]
    cmpne r1, #0
    movne r2, #1
    cmp r2, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldrh r4, [r6, #0x2c]
    ldrh r1, [r6, #0x2e]
    add r2, r5, #1
    mov r3, #0
    mul r1, r4, r1
    mov r1, r1, lsl #1
    bl _ZN8Graphics11SetupScreenEPvmii
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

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

#ifdef NONMATCHING
void CSubPlayScreenWc::drawMessage(int topY, int windowHeight)
{
    if (!isCanvasValid(&this->messageCanvas)) {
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
#else
asm void CSubPlayScreenWc::drawMessage(int topY, int windowHeight)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x20
    mov r7, r0
    ldr r12, [r7, #0x20]
    mov r3, #0
    cmp r12, #0
    ldrne r0, [r7, #0x24]
    cmpne r0, #0
    movne r3, #1
    cmp r3, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    sub r0, r2, #8
    add r0, r0, r0, lsr #31
    add r0, r1, r0, asr #1
    mov r6, #1
    mov r2, #5
    mov r0, r0, lsl #0x18
    stmia sp, {r2, r6}
    mov r4, #0
    mov r5, #4
    str r5, [sp, #8]
    mov r0, r0, asr #0x18
    str r0, [sp, #0xc]
    mov r0, #0x18
    str r0, [sp, #0x10]
    mov r0, #8
    str r0, [sp, #0x14]
    str r4, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r1, r6
    mov r2, r4
    mov r3, r4
    str r12, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    add r0, r7, #0x20
    bl _Z16ClearCanvasTilesP7SCanvas
    ldrb r0, [r7, #0x1c]
    cmp r0, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r8, =gFont12Manager
    strb r4, [r7, #0x1c]
    ldr r0, [r8]
    mov r1, r6
    mov r2, r5
    bl _ZN12CFontManager10setSpacingEii
    mov r0, #3
    str r0, [sp]
    stmib sp, {r0, r6}
    str r4, [sp, #0xc]
    str r4, [sp, #0x10]
    ldrb r1, [r7, #0x1d]
    mov r0, #0x14
    smulbb r0, r1, r0
    sub r0, r0, #6
    rsb r0, r0, #0x40
    add r0, r0, r0, lsr #31
    mov r0, r0, asr #1
    str r0, [sp, #0x14]
    str r6, [sp, #0x18]
    ldrh r2, [r7, #0x2c]
    ldrh r3, [r7, #0x2e]
    ldr r0, [r7, #0x18]
    ldr r1, [r7, #0x24]
    mov r2, r2, lsl #3
    mov r3, r3, lsl #3
    bl _ZN8Graphics20DrawTextTileWithRubyEPcPviiiiiiiiN12CFontManager9AlignmentE
    ldr r0, [r8]
    bl _ZN12CFontManager12resetSpacingEv
    ldrh r2, [r7, #0x2c]
    ldrh r1, [r7, #0x2e]
    ldr r0, [r7, #0x24]
    strb r6, [r7, #0x30]
    mul r1, r2, r1
    mov r1, r1, lsl #5
    bl DC_FlushRange
    add sp, sp, #0x20
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenWc::updateSignalIcon(void)
{
    gBgMenuManager.deleteID(ENGINE_SUB, 1, 0);

    SWcPacHeader *wcPac = static_cast<SWcPacHeader *>(this->files[2].data);
    if (wcPac == NULL) {
        return;
    }

    int level = gWirelessUtil.getSignalLevel();
    this->transferData.signalLevel = level;
    if (level < 0) {
        return;
    }

    gBgMenuManager.addStatic(
        ENGINE_SUB, 0, 0, 1, 2, 30, 0, 2, 2, 2,
        reinterpret_cast<u8 *>(wcPac) + wcPac->screenOffset + (level > 3 ? 3 : level) * 8);
}
#else
extern "C" {
void _ZN14CBgMenuManager8deleteIDE12EngineSelectit(void);
void _ZN13CWirelessUtil14getSignalLevelEv(void);
void _ZN14CBgMenuManager11deleteGroupE12EngineSelectit(void);
void _ZN14CBgMenuManager14updateGraphicsE12EngineSelect(void);
}

asm void CSubPlayScreenWc::updateSignalIcon(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    sub sp, sp, #0x20
    mov r5, r0
    mov r1, #1
    ldr r0, =gBgMenuManager
    mov r2, r1
    mov r3, #0
    bl _ZN14CBgMenuManager8deleteIDE12EngineSelectit
    ldr r4, [r5, #0x4c]
    cmp r4, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, pc}
    ldr r0, =gWirelessUtil
    bl _ZN13CWirelessUtil14getSignalLevelEv
    cmp r0, #0
    addlt sp, sp, #0x20
    str r0, [r5, #0x14]
    ldmltfd sp!, {r3, r4, r5, pc}
    ldr lr, [r4, #0xc]
    mov r1, #1
    str r1, [sp]
    mov r12, #2
    str r12, [sp, #4]
    mov r3, #0x1e
    str r3, [sp, #8]
    mov r2, #0
    str r2, [sp, #0xc]
    cmp r0, #3
    str r12, [sp, #0x10]
    str r12, [sp, #0x14]
    movgt r0, #3
    add r3, r4, lr
    add lr, r3, r0, lsl #3
    str r12, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r3, r2
    str lr, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenWc::updateMenu(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);

    if (this->transferData.messageText != NULL || this->transferData.textDirty) {
        SWcPacHeader *winPac = static_cast<SWcPacHeader *>(this->files[3].data);
        if (winPac != NULL) {
            gBgMenuManager.addStatic(
                ENGINE_SUB, 1, 0, 3, 1, 2, 10, 28, 9, 3, reinterpret_cast<u8 *>(winPac) + winPac->screenOffset);
        }
        this->drawMessage(10, 9);
    }

    SWcPacHeader *titlePac = static_cast<SWcPacHeader *>(this->files[4].data);
    if (titlePac != NULL) {
        gBgMenuManager.addStatic(
            ENGINE_SUB, 1, 0, 2, 1, 1, 5, 30, 3, 4,
            reinterpret_cast<u8 *>(titlePac) + titlePac->screenOffset + (this->transferData.bannerIdx - 1) * 0xB4);
    }

    this->updateSignalIcon();
    gBgMenuManager.updateGraphics(ENGINE_SUB);
}
#else
asm void CSubPlayScreenWc::updateMenu(void)
{
    stmfd sp!, {r4, lr}
    sub sp, sp, #0x20
    mov r4, r0
    mov r1, #1
    ldr r0, =gBgMenuManager
    mov r2, r1
    mov r3, #0
    bl _ZN14CBgMenuManager11deleteGroupE12EngineSelectit
    ldr r0, [r4, #0x18]
    cmp r0, #0
    bne _showMsg
    ldrb r0, [r4, #0x1c]
    cmp r0, #0
    beq _title
_showMsg:
    ldr r3, [r4, #0x58]
    cmp r3, #0
    beq _drawMsg
    mov r2, #3
    mov r1, #1
    str r2, [sp]
    str r1, [sp, #4]
    mov r0, #2
    str r0, [sp, #8]
    mov r0, #0xa
    str r0, [sp, #0xc]
    mov r0, #0x1c
    str r0, [sp, #0x10]
    mov r0, #9
    str r0, [sp, #0x14]
    str r2, [sp, #0x18]
    ldr r2, [r3, #0xc]
    ldr r0, =gBgMenuManager
    add r12, r3, r2
    mov r2, r1
    mov r3, #0
    str r12, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
_drawMsg:
    mov r0, r4
    mov r1, #0xa
    mov r2, #9
    bl drawMessage
_title:
    ldr r12, [r4, #0x64]
    cmp r12, #0
    beq _finish
    ldr r3, [r12, #0xc]
    ldr r2, [r4, #0x10]
    mov r0, #2
    mov r1, #1
    stmia sp, {r0, r1}
    add r3, r12, r3
    sub r2, r2, #1
    mov r0, #0xb4
    mla r12, r2, r0, r3
    str r1, [sp, #8]
    mov r0, #5
    str r0, [sp, #0xc]
    mov r0, #0x1e
    str r0, [sp, #0x10]
    mov r0, #3
    str r0, [sp, #0x14]
    mov r0, #4
    str r0, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r2, r1
    mov r3, #0
    str r12, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
_finish:
    mov r0, r4
    bl updateSignalIcon
    ldr r0, =gBgMenuManager
    mov r1, #1
    bl _ZN14CBgMenuManager14updateGraphicsE12EngineSelect
    add sp, sp, #0x20
    ldmfd sp!, {r4, pc}
}
#endif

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
