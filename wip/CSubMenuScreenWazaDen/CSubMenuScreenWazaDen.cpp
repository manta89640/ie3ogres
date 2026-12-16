// clang-format off
#include "menuscreen/CSubMenuScreenWazaDen.hpp"
#include "init/arm9_init.hpp"
#include "CAllocator.hpp"
#include "CBgMenuManager.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "GraphicsMode.hpp"
#include "graphics.hpp"
#include "pac.hpp"
// clang-format on

struct SWazaDenPackEntry {
    char *name;
    int index;
};

CSubMenuScreenWazaDen::CSubMenuScreenWazaDen(CScreenManager *manager) : screenManager(manager), selection(0) {}

int CSubMenuScreenWazaDen::transfer(void *data)
{
    SWazaDenInfo *req = static_cast<SWazaDenInfo *>(data);
    if (req == NULL) {
        this->drawLayout();
        this->updateLayout();
        gBgMenuManager.draw(ENGINE_SUB);
        return 1;
    }

    int state = this->screenState;
    if (state == 0 || state == 1 || state == 3 || state == 4 || state == 5) {
        return 0;
    }

    this->info = *req;

    for (int i = 0; i < 2; i++) {
        if (this->canvases[i].screen != NULL) {
            gAllocator.deallocate(this->canvases[i].screen);
            this->canvases[i].screen = NULL;
        }
        if (this->canvases[i].tile != NULL) {
            gAllocator.deallocate(this->canvases[i].tile);
            this->canvases[i].tile = NULL;
        }
    }

    if (!this->info.keepLayout || this->info.forceRedraw) {
        this->drawLayout();
        this->updateLayout();
        gBgMenuManager.draw(ENGINE_SUB);
    }

    this->freeFiles();
    this->setLoadMode(1);
    Graphics::FadeInSub(4);
    return 1;
}

int CSubMenuScreenWazaDen::signal(int arg)
{
    if (arg >= 0) {
        this->selection = arg;
    }
    return this->selection;
}

void CSubMenuScreenWazaDen::loadFaceFiles(void)
{
    MI_CpuFill8(this->faceFiles, 0, sizeof(this->faceFiles));
    Archive::ReadNewUncompress("/data_iz/face2d/fac.pkh", &this->faceFiles[0]);
    Archive::ReadNewUncompress("/data_iz/face2d/fab.pkh", &this->faceFiles[1]);
    Archive::ReadNewUncompress("/data_iz/face2d/ppu.pkh", &this->faceFiles[2]);
    this->screenState = 1;
}

void CSubMenuScreenWazaDen::freeFaceFiles(void)
{
    Archive::Close(this->faceFiles, 3);
    for (int i = 0; i < 3; i++) {
        Archive::Deallocate(&this->faceFiles[i]);
    }
}

void CSubMenuScreenWazaDen::unpackFiles(void)
{
    const SWazaDenPackEntry entries[] = {
        { "wdup_w00.pac", 2 },
        { "wddn_n00.pac", 3 },
        { NULL, 0 },
    };

    char *archiveData = static_cast<char *>(this->files[1].data);
    const SWazaDenPackEntry *entry = entries;
    if (archiveData == NULL) {
        return;
    }

    while (entry->name != NULL) {
        Archive::ReadFromSFP(entry->name, &this->files[entry->index], archiveData);
        entry++;
    }
}

void CSubMenuScreenWazaDen::loadMenuPicture(const char *name, int fileIdx)
{
    char path[0x50];
    sprintf(path, "/data_iz/pic2d/menu/%s.pac_", name);
    Archive::ReadNewUncompress(path, &this->files[fileIdx]);
}

void CSubMenuScreenWazaDen::setLoadMode(int mode)
{
    this->loadMode = mode;
    switch (mode) {
    case 1:
        MI_CpuFill8(this->files, 0, sizeof(this->files));
        MI_CpuClearFast(gSubScreen1, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        MI_CpuClearFast(gSubScreen0, sizeof(gSubScreen0));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        this->loadMenuPicture("wdup_bg00", 0);
        this->requestCommandDesc(this->info.commandId);
        Archive::ReadNewUncompress("/data_iz/pic2d/menu/SMWd.SPF_", &this->files[1]);
        this->descDirty = true;
        break;
    case 2:
        this->descDirty = true;
        break;
    }
    this->screenState = 3;
}

void CSubMenuScreenWazaDen::freeFiles(void)
{
    Archive::Close(this->files, 5);
    for (int i = 0; i < 5; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CSubMenuScreenWazaDen::allocCanvas(SWazaDenCanvas *canvas, int width, int height)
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

void CSubMenuScreenWazaDen::renderDescText(int canvasIdx)
{
    SWazaDenCanvas *canvas = &this->canvases[canvasIdx];
    this->allocCanvas(canvas, 32, 7);
    if (canvas->tile == NULL) {
        return;
    }

    Graphics::DrawTextTileWithRuby(
        static_cast<char *>(this->files[4].data), canvas->tile, canvas->width * 8, canvas->height * 8, 3, 3, 1, 1, 12,
        10, CFontManager::ALIGNEMENT_LEFT);
}

void CSubMenuScreenWazaDen::updateDescText(int mode)
{
    this->descDirty = false;
    if (mode == 2) {
        this->renderDescText(1);
    }
}

#ifdef NONMATCHING
void CSubMenuScreenWazaDen::drawNumber(int x, int y, int value, int maxValue, int bg, int fileIdx, int palette)
{
    if (this->info.hideCounter[this->info.counterSide]) {
        return;
    }

    void *pac = this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    u16 *digits = static_cast<u16 *>(PAC_PSC_GetScreenPtr(pac));
    if (value > maxValue) {
        value = maxValue;
    }

    gBgMenuManager.addStatic(ENGINE_SUB, bg, 0, 1, 1, x, y, 1, 2, palette, digits + 20);
    s16 digitX = x - 1;
    do {
        gBgMenuManager.addStatic(ENGINE_SUB, bg, 0, 1, 1, digitX, y, 1, 2, palette, digits + (value % 10) * 2);
        value /= 10;
        digitX--;
    } while (value > 0);
}
#else
extern "C" void _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv(void);

asm void CSubMenuScreenWazaDen::drawNumber(int x, int y, int value, int maxValue, int bg, int fileIdx, int palette)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x20
    ldr r4, [r0, #0x12c]
    mov r10, r1
    add r1, r0, r4
    ldrb r1, [r1, #0x128]
    ldr r8, [sp, #0x4c]
    ldr r4, [sp, #0x54]
    cmp r1, #0
    mov r5, r2
    mov r9, r3
    addne sp, sp, #0x20
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r2, [sp, #0x50]
    mov r1, #0xc
    mla r0, r2, r1, r0
    ldr r2, [r0, #0x148]
    cmp r2, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [r2, #0xc]
    ldr r0, [sp, #0x48]
    add r7, r2, r1
    mov r1, #1
    cmp r9, r0
    movgt r9, r0
    str r1, [sp]
    mov r0, r10, lsl #0x18
    mov r2, r5, lsl #0x18
    str r1, [sp, #4]
    mov r0, r0, asr #0x18
    str r0, [sp, #8]
    mov r0, r2, asr #0x18
    str r0, [sp, #0xc]
    str r1, [sp, #0x10]
    mov r0, #2
    str r0, [sp, #0x14]
    and r3, r4, #0xff
    str r3, [sp, #0x18]
    add r6, r7, #0x28
    ldr r0, [pc, #0xb4]
    mov r2, r8
    mov r3, #0
    str r6, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    sub r0, r10, #1
    mov r0, r0, lsl #0x10
    mov r10, r0, asr #0x10
    mov r0, r5, lsl #0x18
    ldr r11, [pc, #0x94]
    mov r5, r0, asr #0x18
    and r4, r4, #0xff
    mov r6, #1
_02125314:
    smull r1, r2, r11, r9
    mov r0, r9, lsr #0x1f
    add r2, r0, r2, asr #2
    mov r0, #0xa
    smull r1, r2, r0, r2
    sub r2, r9, r1
    add r0, r7, r2, lsl #2
    mov r2, r9
    smull r1, r9, r11, r2
    mov r1, r2, lsr #0x1f
    str r6, [sp]
    add r9, r1, r9, asr #2
    mov r1, r10, lsl #0x18
    str r6, [sp, #4]
    mov r1, r1, asr #0x18
    str r1, [sp, #8]
    str r5, [sp, #0xc]
    str r6, [sp, #0x10]
    mov r1, #2
    str r1, [sp, #0x14]
    str r4, [sp, #0x18]
    str r0, [sp, #0x1c]
    ldr r0, [pc, #0x28]
    mov r1, r6
    mov r2, r8
    mov r3, #0
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    sub r0, r10, #1
    mov r0, r0, lsl #0x10
    cmp r9, #0
    mov r10, r0, asr #0x10
    bgt _02125314
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    dcd gBgMenuManager
    dcd 0x66666667

}
#endif

void CSubMenuScreenWazaDen::drawMoney(Unit *owner)
{
    SWazaDenCanvas *canvas = &this->canvases[0];
    if (canvas->screen != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 3, 1, 8, 7, canvas->width, canvas->height, 0, canvas->screen);
    }
    this->drawNumber(19, 10, this->info.money, 9999999, 0, 3, 3);
}

void CSubMenuScreenWazaDen::drawDescCanvas(void)
{
    SWazaDenCanvas *canvas = &this->canvases[1];
    if (canvas->screen == NULL) {
        return;
    }
    gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 4, 1, 0, 17, canvas->width, canvas->height, 0, canvas->screen);
}

void CSubMenuScreenWazaDen::drawMoneyIfUnlocked(void)
{
    Unit *owner = GetActiveUnitById(1, 0);
    if (owner == NULL) {
        return;
    }
    this->drawMoney(owner);
}

void CSubMenuScreenWazaDen::drawLayout(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);
    gBgMenuManager.deleteID(ENGINE_SUB, 2, 0);
    gBgMenuManager.deleteID(ENGINE_SUB, 3, 0);
    gBgMenuManager.deleteID(ENGINE_SUB, 4, 0);

    void *windowPac = this->files[2].data;
    if (windowPac != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, 7, 6, 18, 8, 2, PAC_PSC_GetScreenPtr(windowPac));
    }

    this->drawMoneyIfUnlocked();
    this->drawDescCanvas();
}

void CSubMenuScreenWazaDen::updateLayout(void)
{
    gBgMenuManager.updateGraphics(ENGINE_SUB);
}

int CSubMenuScreenWazaDen::setupCanvasScreen(int canvasIdx, int tileOffset)
{
    SWazaDenCanvas *canvas = &this->canvases[canvasIdx];
    if (canvas->screen != NULL) {
        tileOffset = Graphics::SetupScreen(
            canvas->screen, static_cast<u32>(canvas->width * canvas->height) * 2, tileOffset + 1, 0);
    }
    return tileOffset;
}

u32 CSubMenuScreenWazaDen::uploadCanvasTilesBg1(int canvasIdx, u32 charOffset)
{
    SWazaDenCanvas *canvas = &this->canvases[canvasIdx];
    if (canvas->tile != NULL) {
        GXS_LoadBG1Char(canvas->tile, charOffset, static_cast<u32>(canvas->width * canvas->height) * 0x20);
        charOffset += static_cast<u32>(canvas->width * canvas->height) * 0x20;
    }
    return charOffset;
}

#ifdef NONMATCHING
void CSubMenuScreenWazaDen::setupPacBg1(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    void *pac = this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    *tileOffset = Graphics::SetupScreen(pac, *tileOffset + 1, palette);
    *charOffset = Graphics::LoadBGXCharSub(1, this->files[fileIdx].data, *charOffset);
    Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, palette);
}
#else
extern "C" {
void _ZN8Graphics11SetupScreenEPvii(void);
void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
void _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti(void);
}

asm void CSubMenuScreenWazaDen::setupPacBg1(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r4, #0xc
    mul r7, r1, r4
    add r6, r0, #0x148
    ldr r8, [r6, r7]
    ldr r9, [sp, #0x20]
    mov r4, r2
    mov r5, r3
    cmp r8, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r1, [r5]
    mov r0, r8
    add r1, r1, #1
    bl _ZN8Graphics11SetupScreenEPvii
    str r0, [r5]
    mov r5, #1
    ldr r1, [r6, r7]
    ldr r2, [r9]
    mov r0, r5
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    str r0, [r9]
    mov r0, r8
    mov r1, r5
    mov r2, r4
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}

}
#endif

u32 CSubMenuScreenWazaDen::uploadCanvasTilesBg2(int canvasIdx, u32 charOffset)
{
    SWazaDenCanvas *canvas = &this->canvases[canvasIdx];
    if (canvas->tile != NULL) {
        GXS_LoadBG2Char(canvas->tile, charOffset, static_cast<u32>(canvas->width * canvas->height) * 0x20);
        charOffset += static_cast<u32>(canvas->width * canvas->height) * 0x20;
    }
    return charOffset;
}

#ifdef NONMATCHING
void CSubMenuScreenWazaDen::setupPacBg2(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    void *pac = this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    *tileOffset = Graphics::SetupScreen(pac, *tileOffset + 1, palette);
    *charOffset = Graphics::LoadBGXCharSub(2, this->files[fileIdx].data, *charOffset);
    Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, palette);
}
#else
asm void CSubMenuScreenWazaDen::setupPacBg2(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r12, #0xc
    mul r5, r1, r12
    add r4, r0, #0x148
    ldr r6, [r4, r5]
    ldr r7, [sp, #0x20]
    mov r9, r2
    mov r8, r3
    cmp r6, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r1, [r8]
    mov r0, r6
    add r1, r1, #1
    bl _ZN8Graphics11SetupScreenEPvii
    str r0, [r8]
    ldr r1, [r4, r5]
    ldr r2, [r7]
    mov r0, #2
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    str r0, [r7]
    mov r0, r6
    mov r2, r9
    mov r1, #1
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}

}
#endif

void CSubMenuScreenWazaDen::requestCommandDesc(int commandId)
{
    if (commandId == 0) {
        return;
    }

    SCommandInfo *command = gLogicThink.getCommandInfo(commandId);
    if (command == NULL) {
        return;
    }

    Archive::RequestNewReadEx("/data_iz/logic/command.STR", &this->files[4], command->descStrIdx * 0x20, 0x80, 0);
}

void CSubMenuScreenWazaDen::setupNameWindow(int *tileOffset, u32 *charOffset)
{
    this->setupPacBg2(3, 3, tileOffset, charOffset);
}

void CSubMenuScreenWazaDen::setupGraphics(void)
{
    void *bgPac = this->files[0].data;
    if (bgPac != NULL) {
        Graphics::SetupScreen(PAC_PSC_GetScreenPtr(bgPac), PAC_PSC_GetScreenSize(bgPac), 0, 1);
        Graphics::LoadTempPaletteFromPac(bgPac, ENGINE_SUB, 1);
        GXS_LoadBG0Char(PAC_PSC_GetCharacterPtr(bgPac), 0, PAC_PSC_GetCharacterSize(bgPac));
        GXS_LoadBG0Scr(PAC_PSC_GetScreenPtr(bgPac), 0, PAC_PSC_GetScreenSize(bgPac));
    }

    MI_CpuClearFast(G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
    int tileOffsetBg1 = 0;
    int tileOffsetBg2;
    u32 charOffsetBg1 = 0x20;
    u32 charOffsetBg2;

    MI_CpuClearFast(G2S_GetBG2CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);
    charOffsetBg2 = 0x20;
    tileOffsetBg2 = 0;

    tileOffsetBg1 = this->setupCanvasScreen(0, tileOffsetBg1);
    charOffsetBg1 = this->uploadCanvasTilesBg1(0, charOffsetBg1);
    this->setupPacBg1(2, 2, &tileOffsetBg1, &charOffsetBg1);
    tileOffsetBg2 = this->setupCanvasScreen(1, tileOffsetBg2);
    charOffsetBg2 = this->uploadCanvasTilesBg2(1, charOffsetBg2);
    this->setupNameWindow(&tileOffsetBg2, &charOffsetBg2);
    Graphics::LoadBGPaletteSub();
}

#ifdef NONMATCHING
void CSubMenuScreenWazaDen::init(void)
{
    this->screenManager->endGraphics(1);
    SetupSubGraphicsMode(6);
    MI_CpuFill8(this->canvases, 0, sizeof(this->canvases));
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    this->descDirty = false;
    this->info.wazaId = 0;
    this->info.category = 0;
    this->info.keepLayout = 0;
    this->info.forceRedraw = 0;
    this->info.comment[0] = '\0';
    this->info.money = 0;
    this->info.commandId = 0;
    this->info.hideCounter[1] = 0;
    this->info.counterSide = 0;
    this->info.hideCounter[0] = 0;
    this->loadFaceFiles();
    gBgMenuManager.init(ENGINE_SUB);
}
#else
extern "C" {
void _Z20SetupSubGraphicsModei(void);
void _ZN14CBgMenuManager4initE12EngineSelect(void);
}

asm void CSubMenuScreenWazaDen::init(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    ldr r0, [r6, #4]
    mov r5, #1
    ldr r2, [r0]
    mov r1, r5
    ldr r2, [r2, #0x28]
    blx r2
    mov r0, #6
    bl _Z20SetupSubGraphicsModei
    mov r4, #0
    mov r1, r4
    add r0, r6, #0x130
    mov r2, #0x18
    bl MI_CpuFill8
    add r0, r6, #0x148
    mov r1, r4
    mov r2, #0x3c
    bl MI_CpuFill8
    mov r0, r6
    strb r4, [r6, #0x10]
    strh r4, [r6, #0x18]
    strb r4, [r6, #0x1a]
    strb r4, [r6, #0x1b]
    strb r4, [r6, #0x1c]
    strb r4, [r6, #0x1d]
    str r4, [r6, #0x120]
    str r4, [r6, #0x124]
    strb r4, [r6, #0x129]
    str r4, [r6, #0x12c]
    strb r4, [r6, #0x128]
    bl loadFaceFiles
    ldr r0, [pc, #0x8]
    mov r1, r5
    bl _ZN14CBgMenuManager4initE12EngineSelect
    ldmfd sp!, {r4, r5, r6, pc}
    dcd gBgMenuManager

}
#endif

void CSubMenuScreenWazaDen::update(int param)
{
    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->faceFiles, 3)) {
            this->setLoadMode(1);
        }
        break;

    case 3:
        this->updateDescText(this->loadMode);
        if (Archive::TryFinalize(this->files, 5)) {
            switch (this->loadMode) {
            case 1:
                this->setLoadMode(2);
                break;
            case 2:
                this->unpackFiles();
                this->screenState = 5;
                break;
            }
        }
        break;

    case 4:
        this->drawLayout();
        this->screenState = 6;
        this->screenManager->signalMain(1);
        // fallthrough
    case 6:
        this->updateLayout();
        break;

    case 7:
        if (!this->isFading()) {
            this->freeFiles();
            this->setLoadMode(1);
        }
        break;

    case 8:
        this->freeFiles();
        this->setLoadMode(1);
        break;
    }
}

void CSubMenuScreenWazaDen::updateLate(void)
{
    switch (this->screenState) {
    case 5:
        this->setupGraphics();
        this->screenState = 4;
        break;

    case 6:
        gBgMenuManager.draw(ENGINE_SUB);
        break;
    }
}

void CSubMenuScreenWazaDen::close(void)
{
    this->freeFiles();
    this->freeFaceFiles();

    for (int i = 0; i < 2; i++) {
        if (this->canvases[i].screen != NULL) {
            gAllocator.deallocate(this->canvases[i].screen);
            this->canvases[i].screen = NULL;
        }
        if (this->canvases[i].tile != NULL) {
            gAllocator.deallocate(this->canvases[i].tile);
            this->canvases[i].tile = NULL;
        }
    }

    gBgMenuManager.finalize(ENGINE_SUB);
    ResetSubGraphicsMode();
    this->screenManager->startGraphics(1);
}
