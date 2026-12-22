// clang-format off
#include "playscreen/CSubPlayScreenActionMini.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CBgMenuManager.hpp"
#include "CFileIO.hpp"
#include "CFontManager.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "graphics.hpp"
#include "init/arm9_init.hpp"
#include <stdio.h>
// clang-format on

struct SBgPacHeader {
    u32 count;
    u32 plttOffs;
    u32 plttSize;
    u32 screenOffset;
    u32 screenSize;
    u32 charOffset;
    u32 charSize;
};

static const SPlaySfpEntry sActionMiniPackEntries[] = {
    { "mbup_bg00.pac", 1 },
    { "mbup_s04.pac", 5 },
    { "mbup_s05.pac", 6 },
    { "mbup_s06.pac", 7 },
    { "mbup_t00.pac", 2 },
    { "mbup_t01.pac", 3 },
    { "mbup_u00.pac", 4 },
    { NULL, 0 },
};

static inline BOOL IsCanvasValid(const SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

void CSubPlayScreenActionMini::loadFiles(void)
{
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    LoadPlayPic2d("SPSActM.SPF_", &this->files[0]);

    MIi_CpuClearFast(0, gSubScreen1, sizeof(gSubScreen1));
    DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
    MIi_CpuClearFast(0, gSubScreen0, sizeof(gSubScreen0));
    DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));

    this->screenState = 1;
}

void CSubPlayScreenActionMini::unpackFiles(void)
{
    UnpackPlaySfp(this->files[0].data, this->files, sActionMiniPackEntries);
}

void CSubPlayScreenActionMini::freeFiles(void)
{
    for (int i = 0; i < 9; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

int CSubPlayScreenActionMini::signal(int arg)
{
    if (this->screenManager->getCurSceneMain() == SCENE_PLAY_FORMATION && arg == 1 && this->hudState == 3) {
        this->hudState = 4;
        return 1;
    }
    return 0;
}

BOOL CSubPlayScreenActionMini::isScoreBattle(void)
{
    if (this->scoreConditionMode == 0) {
        BattleRuleInfo *info = gLogicThink.getCurrentBattleInfo();
        if (info != NULL) {
            int cond0 = info->getConditionType(0);
            int cond1 = info->getConditionType(1);
            if (cond0 == 1 || cond0 == 6 || cond1 == 1 || cond1 == 6) {
                this->scoreConditionMode = 1;
            } else {
                this->scoreConditionMode = 2;
            }
        }
    }
    return this->scoreConditionMode == 1;
}

#ifdef NONMATCHING
BOOL CSubPlayScreenActionMini::setupGraphics(void)
{
    BOOL done = FALSE;

    switch (this->setupStep) {
    case 0: {
        SetupPlaySubBg(this->files[1].data, -1, 1);

        int tile = SetupPlaySubBg(this->files[2].data, 0, 2);
        tile = SetupPlaySubBg(this->files[4].data, tile, 3);
        tile = SetupPlaySubBg(this->files[5].data, tile, 2);
        tile = SetupPlaySubBg(this->files[7].data, tile, 2);

        SBgPacHeader *debugFont = (SBgPacHeader *)gDebugFont.data;
        tile = SetupPlaySubBg(this->files[3].data, (debugFont->charSize >> 5) - 1, 2);
        tile = SetupPlaySubBg(this->files[6].data, tile, 2);

        for (int i = 0; i < 3; i++) {
            if (IsCanvasValid(&this->canvases[i])) {
                tile = Graphics::SetupScreen(this->canvases[i].screen,
                    this->canvases[i].width * this->canvases[i].height * 2, tile + 1, 0);
            }
        }
        Graphics::LoadBGPaletteSub();
        break;
    }
    case 1: {
        Graphics::LoadBGXCharSub(0, this->files[1].data, 0);

        MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

        u32 offset = Graphics::LoadBGXCharSub(1, this->files[2].data, 0x20);
        offset = Graphics::LoadBGXCharSub(1, this->files[4].data, offset);
        offset = Graphics::LoadBGXCharSub(1, this->files[5].data, offset);
        offset = Graphics::LoadBGXCharSub(1, this->files[7].data, offset);

        SBgPacHeader *debugFont = (SBgPacHeader *)gDebugFont.data;
        GXS_LoadBG2Char((u8 *)debugFont + debugFont->charOffset, 0, debugFont->charSize);
        offset = Graphics::LoadBGXCharSub(2, this->files[3].data, debugFont->charSize);
        offset = Graphics::LoadBGXCharSub(2, this->files[6].data, offset);

        for (int i = 0; i < 3; i++) {
            if (IsCanvasValid(&this->canvases[i])) {
                this->canvases[i].offset = offset;
                offset += this->canvases[i].width * this->canvases[i].height * 0x20;
            }
        }
        break;
    }
    case 2: {
        SBgPacHeader *bg = (SBgPacHeader *)this->files[1].data;
        if (bg != NULL) {
            GXS_LoadBG0Scr((u8 *)bg + bg->screenOffset, 0, bg->screenSize);
        }

        gBgMenuManager.finalize(ENGINE_SUB);
        gBgMenuManager.init(ENGINE_SUB);

        SBgMenuElementInit elem;
        SBgPacHeader *banner = (SBgPacHeader *)this->files[4].data;
        if (banner != NULL) {
            elem.x = 32;
            elem.y = 24;
            elem.w = 32;
            elem.h = 11;
            elem.boundX = 0;
            elem.boundY = 0;
            elem.boundW = 0;
            elem.boundH = 0;
            elem.palette = 3;
            elem.screen = (u8 *)banner + banner->screenOffset;
            gBgMenuManager.addDynamic(ENGINE_SUB, 1, 1, 0, &elem, 0, 0, 0);
        }

        if (IsCanvasValid(&this->canvases[0])) {
            elem.x = 32;
            elem.y = 24;
            elem.w = this->canvases[0].width;
            elem.h = this->canvases[0].height;
            elem.boundX = 0;
            elem.boundY = 0;
            elem.boundW = 0;
            elem.boundH = 0;
            elem.palette = 0;
            elem.screen = this->canvases[0].screen;
            gBgMenuManager.addDynamic(ENGINE_SUB, 0, 2, 0, &elem, 0, 0, 0);
        }

        SBgPacHeader *plate = (SBgPacHeader *)this->files[7].data;
        if (plate != NULL) {
            u16 *scr = (u16 *)((u8 *)plate + plate->screenOffset);
            elem.x = 32;
            elem.y = 24;
            elem.w = 15;
            elem.h = 3;
            elem.boundX = 0;
            elem.boundY = 0;
            elem.boundW = 0;
            elem.boundH = 0;
            elem.palette = 2;
            elem.screen = scr;
            gBgMenuManager.addDynamic(ENGINE_SUB, 1, 15, 0, &elem, 0, 0, 0);

            elem.x = 32;
            elem.y = 24;
            elem.w = 15;
            elem.h = 3;
            elem.boundX = 0;
            elem.boundY = 0;
            elem.boundW = 0;
            elem.boundH = 0;
            elem.palette = 2;
            elem.screen = scr + 45;
            gBgMenuManager.addDynamic(ENGINE_SUB, 1, 16, 0, &elem, 0, 0, 0);
        }

        for (int i = 0; i < 2; i++) {
            SCanvas *canvas = &this->canvases[i + 1];
            if (IsCanvasValid(canvas)) {
                elem.x = 32;
                elem.y = 24;
                elem.w = canvas->width;
                elem.h = canvas->height;
                elem.boundX = 0;
                elem.boundY = 0;
                elem.boundW = 0;
                elem.boundH = 0;
                elem.palette = 0;
                elem.screen = canvas->screen;
                gBgMenuManager.addDynamic(ENGINE_SUB, 0, i + 17, 0, &elem, 0, 0, 0);
            }
        }

        SBgPacHeader *timerBg = (SBgPacHeader *)this->files[2].data;
        if (timerBg != NULL) {
            elem.x = 32;
            elem.y = 24;
            elem.w = 14;
            elem.h = 8;
            elem.boundX = 0;
            elem.boundY = 0;
            elem.boundW = 0;
            elem.boundH = 0;
            elem.palette = 2;
            elem.screen = (u8 *)timerBg + timerBg->screenOffset;
            gBgMenuManager.addDynamic(ENGINE_SUB, 1, 3, 0, &elem, 0, 0, 0);
        }

        this->drawTimer(32, 24, TRUE);

        if (this->isScoreBattle()) {
            SBgPacHeader *scoreBg = (SBgPacHeader *)this->files[5].data;
            if (scoreBg != NULL) {
                u16 *scr = (u16 *)((u8 *)scoreBg + scoreBg->screenOffset);
                elem.x = 32;
                elem.y = 24;
                elem.w = 8;
                elem.h = 6;
                elem.boundX = 0;
                elem.boundY = 0;
                elem.boundW = 0;
                elem.boundH = 0;
                elem.palette = 2;
                elem.screen = scr;
                gBgMenuManager.addDynamic(ENGINE_SUB, 1, 9, 0, &elem, 0, 0, 0);

                elem.x = 32;
                elem.y = 24;
                elem.w = 8;
                elem.h = 6;
                elem.boundX = 0;
                elem.boundY = 0;
                elem.boundW = 0;
                elem.boundH = 0;
                elem.palette = 2;
                elem.screen = scr + 48;
                gBgMenuManager.addDynamic(ENGINE_SUB, 1, 10, 0, &elem, 0, 0, 0);
            }
            this->drawScore(0, TRUE);
            this->drawScore(1, TRUE);
        }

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
void _ZN8Graphics11SetupScreenEPvmii(void);
void _ZN8Graphics16LoadBGPaletteSubEv(void);
void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
void _ZN14CBgMenuManager8finalizeE12EngineSelect(void);
void _ZN14CBgMenuManager4initE12EngineSelect(void);
void _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii(void);
void _ZN24CSubPlayScreenActionMini9drawTimerEiii(void);
void _ZN24CSubPlayScreenActionMini13isScoreBattleEv(void);
void _ZN24CSubPlayScreenActionMini9drawScoreEii(void);
}
asm BOOL CSubPlayScreenActionMini::setupGraphics(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    mov r10, r0
    ldr r0, [r10, #0xc]
    mov r6, #0
    mov r11, #2
    cmp r0, #0
    mov r5, #0x18
    mov r7, #0x20
    mov r8, #1
    mov r4, r6
    mov r9, r6
    beq _02124EC0
    cmp r0, #1
    beq _02124FA0
    cmp r0, #2
    beq _02125098
    b _021254A0
_02124EC0:
    ldr r0, [r10, #0x60]
    sub r1, r9, #1
    mov r2, r8
    bl _Z14SetupPlaySubBgPvii
    ldr r0, [r10, #0x6c]
    mov r1, r9
    mov r2, r11
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r10, #0x84]
    mov r2, #3
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r10, #0x90]
    mov r2, r11
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r10, #0xa8]
    mov r2, r11
    bl _Z14SetupPlaySubBgPvii
    ldr r1, =gDebugFont
    ldr r0, [r10, #0x78]
    ldr r1, [r1]
    mov r2, r11
    ldr r1, [r1, #0x18]
    mov r1, r1, lsr #5
    sub r1, r1, #1
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r10, #0x9c]
    mov r2, r11
    bl _Z14SetupPlaySubBgPvii
    mov r11, r0
    add r5, r10, #0x18
_02124F48:
    ldr r0, [r5]
    mov r2, r4
    cmp r0, #0
    ldrne r1, [r5, #4]
    cmpne r1, #0
    movne r2, r8
    cmp r2, #0
    beq _02124F88
    ldrh r7, [r5, #0xc]
    ldrh r1, [r5, #0xe]
    mov r3, r4
    add r2, r11, #1
    mul r1, r7, r1
    mov r1, r1, lsl #1
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r11, r0
_02124F88:
    add r6, r6, #1
    cmp r6, #3
    add r5, r5, #0x14
    blt _02124F48
    bl _ZN8Graphics16LoadBGPaletteSubEv
    b _021254A0
_02124FA0:
    ldr r1, [r10, #0x60]
    mov r0, r9
    mov r2, r9
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    bl G2S_GetBG1CharPtr
    mov r1, r0
    mov r0, r9
    mov r2, r7
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r7
    bl DC_FlushRange
    ldr r1, [r10, #0x6c]
    mov r2, r7
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r10, #0x84]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r10, #0x90]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r10, #0xa8]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r0, =gDebugFont
    mov r1, r9
    ldr r4, [r0]
    ldr r0, [r4, #0x14]
    ldr r2, [r4, #0x18]
    add r0, r4, r0
    bl GXS_LoadBG2Char
    ldr r2, [r4, #0x18]
    ldr r1, [r10, #0x78]
    mov r0, r11
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r10, #0x9c]
    mov r0, r11
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    add r3, r10, #0x18
    mov r4, r9
_02125054:
    ldr r1, [r3]
    add r4, r4, #1
    cmp r1, #0
    ldrne r1, [r3, #4]
    cmpne r1, #0
    movne r1, r8
    moveq r1, r6
    cmp r1, #0
    strne r0, [r3, #8]
    ldrneh r2, [r3, #0xc]
    ldrneh r1, [r3, #0xe]
    add r3, r3, #0x14
    mulne r1, r2, r1
    addne r0, r0, r1, lsl #5
    cmp r4, #3
    blt _02125054
    b _021254A0
_02125098:
    ldr r3, [r10, #0x60]
    cmp r3, #0
    beq _021250B8
    ldr r0, [r3, #0xc]
    ldr r2, [r3, #0x10]
    mov r1, r9
    add r0, r3, r0
    bl GXS_LoadBG0Scr
_021250B8:
    ldr r0, =gBgMenuManager
    mov r1, r8
    bl _ZN14CBgMenuManager8finalizeE12EngineSelect
    ldr r0, =gBgMenuManager
    mov r1, r8
    bl _ZN14CBgMenuManager4initE12EngineSelect
    ldr r1, [r10, #0x84]
    cmp r1, #0
    beq _02125140
    ldr r0, [r1, #0xc]
    mov r2, #0x18
    add r3, r1, r0
    mov r1, #0xb
    mov r0, #3
    strh r2, [sp, #0x16]
    strh r1, [sp, #0x1a]
    strb r0, [sp, #0x24]
    str r3, [sp, #0x28]
    strh r7, [sp, #0x14]
    strh r7, [sp, #0x18]
    strh r6, [sp, #0x1c]
    strh r6, [sp, #0x1e]
    strh r6, [sp, #0x20]
    strh r6, [sp, #0x22]
    add r0, sp, #0x14
    str r6, [sp]
    stmib sp, {r0, r6}
    str r6, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r1, r8
    mov r2, r8
    mov r3, r8
    str r6, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
_02125140:
    ldr r3, [r10, #0x18]
    mov r1, #0
    cmp r3, #0
    ldrne r0, [r10, #0x1c]
    add r11, sp, #0x14
    cmpne r0, #0
    movne r1, #1
    mov r9, #2
    cmp r1, #0
    beq _021251C0
    ldrh r1, [r10, #0x26]
    ldrh r0, [r10, #0x24]
    mov r2, #0
    strh r0, [sp, #0x18]
    strh r1, [sp, #0x1a]
    str r3, [sp, #0x28]
    strh r7, [sp, #0x14]
    strh r5, [sp, #0x16]
    strh r2, [sp, #0x1c]
    strh r2, [sp, #0x1e]
    strh r2, [sp, #0x20]
    strh r2, [sp, #0x22]
    strb r2, [sp, #0x24]
    add r0, sp, #0x14
    str r2, [sp]
    stmib sp, {r0, r2}
    str r2, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r1, #1
    mov r3, #2
    str r2, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
_021251C0:
    ldr r1, [r10, #0xa8]
    cmp r1, #0
    beq _02125280
    ldr r0, [r1, #0xc]
    mov r2, r8
    add r4, r1, r0
    mov r0, #0xf
    strh r0, [sp, #0x18]
    mov r0, #3
    strh r0, [sp, #0x1a]
    strh r7, [sp, #0x14]
    strh r5, [sp, #0x16]
    strh r6, [sp, #0x1c]
    strh r6, [sp, #0x1e]
    strh r6, [sp, #0x20]
    strh r6, [sp, #0x22]
    strb r9, [sp, #0x24]
    str r4, [sp, #0x28]
    stmia sp, {r6, r11}
    str r6, [sp, #8]
    str r6, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r1, r8
    mov r3, #0xf
    str r6, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
    mov r0, #0xf
    strh r0, [sp, #0x18]
    mov r0, #3
    strh r0, [sp, #0x1a]
    add r0, r4, #0x5a
    str r0, [sp, #0x28]
    strh r7, [sp, #0x14]
    strh r5, [sp, #0x16]
    strb r9, [sp, #0x24]
    strh r6, [sp, #0x1c]
    strh r6, [sp, #0x1e]
    strh r6, [sp, #0x20]
    strh r6, [sp, #0x22]
    stmia sp, {r6, r11}
    str r6, [sp, #8]
    str r6, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r1, r8
    mov r2, r8
    mov r3, #0x10
    str r6, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
_02125280:
    mov r9, #0
    add r4, r10, #0x18
_02125288:
    add r1, r9, #1
    mov r0, #0x14
    mul r0, r1, r0
    ldr r2, [r4, r0]
    add r3, r4, r0
    cmp r2, #0
    ldrne r0, [r3, #4]
    mov r1, r6
    cmpne r0, #0
    movne r1, r8
    cmp r1, #0
    beq _0212530C
    ldrh r12, [r3, #0xe]
    ldrh r3, [r3, #0xc]
    ldr r0, =gBgMenuManager
    mov r1, r8
    strh r3, [sp, #0x18]
    str r2, [sp, #0x28]
    strh r12, [sp, #0x1a]
    strh r7, [sp, #0x14]
    strh r5, [sp, #0x16]
    strh r6, [sp, #0x1c]
    strh r6, [sp, #0x1e]
    strh r6, [sp, #0x20]
    strh r6, [sp, #0x22]
    strb r6, [sp, #0x24]
    stmia sp, {r6, r11}
    str r6, [sp, #8]
    str r6, [sp, #0xc]
    mov r2, r6
    add r3, r9, #0x11
    str r6, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
_0212530C:
    add r9, r9, #1
    cmp r9, #2
    blt _02125288
    ldr r3, [r10, #0x6c]
    add r0, sp, #0x14
    cmp r3, #0
    mov r2, #2
    mov r7, #0x18
    mov r8, #0x20
    mov r6, #0
    beq _02125394
    ldr r1, [r3, #0xc]
    mov r4, #0xe
    add r5, r3, r1
    mov r3, #8
    strh r3, [sp, #0x1a]
    strh r8, [sp, #0x14]
    strh r7, [sp, #0x16]
    strh r4, [sp, #0x18]
    strh r6, [sp, #0x1c]
    strh r6, [sp, #0x1e]
    strh r6, [sp, #0x20]
    strh r6, [sp, #0x22]
    strb r2, [sp, #0x24]
    str r5, [sp, #0x28]
    str r6, [sp]
    stmib sp, {r0, r6}
    mov r1, #1
    str r6, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r2, r1
    mov r3, #3
    str r6, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
_02125394:
    mov r0, r10
    mov r1, r8
    mov r2, r7
    mov r3, #1
    bl _ZN24CSubPlayScreenActionMini9drawTimerEiii
    mov r0, r10
    bl _ZN24CSubPlayScreenActionMini13isScoreBattleEv
    cmp r0, #0
    beq _0212549C
    ldr r1, [r10, #0x90]
    add r4, sp, #0x14
    cmp r1, #0
    mov r5, #2
    beq _0212547C
    ldr r0, [r1, #0xc]
    mov r11, #8
    add r9, r1, r0
    mov r0, #6
    strh r0, [sp, #0x1a]
    strh r8, [sp, #0x14]
    mov r1, #1
    strh r7, [sp, #0x16]
    strh r11, [sp, #0x18]
    strh r6, [sp, #0x1c]
    strh r6, [sp, #0x1e]
    strh r6, [sp, #0x20]
    strh r6, [sp, #0x22]
    strb r5, [sp, #0x24]
    str r9, [sp, #0x28]
    str r6, [sp]
    stmib sp, {r4, r6}
    str r6, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r2, r1
    mov r3, #9
    str r6, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
    add r1, r9, #0x60
    mov r0, #6
    strh r0, [sp, #0x1a]
    str r1, [sp, #0x28]
    mov r1, #1
    strh r8, [sp, #0x14]
    strh r7, [sp, #0x16]
    strh r11, [sp, #0x18]
    strh r6, [sp, #0x1c]
    strh r6, [sp, #0x1e]
    strh r6, [sp, #0x20]
    strh r6, [sp, #0x22]
    strb r5, [sp, #0x24]
    str r6, [sp]
    stmib sp, {r4, r6}
    str r6, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r2, r1
    mov r3, #0xa
    str r6, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
_0212547C:
    mov r0, r10
    mov r2, #1
    mov r1, #0
    bl _ZN24CSubPlayScreenActionMini9drawScoreEii
    mov r1, #1
    mov r0, r10
    mov r2, r1
    bl _ZN24CSubPlayScreenActionMini9drawScoreEii
_0212549C:
    mov r9, #1
_021254A0:
    ldr r1, [r10, #0xc]
    mov r0, r9
    add r1, r1, #1
    str r1, [r10, #0xc]
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenActionMini::uploadCanvases(void)
{
    SCanvas *canvas = this->canvases;
    for (int i = 0; i < 3; i++, canvas++) {
        if (IsCanvasValid(canvas)) {
            canvas->dirty = false;
            GXS_LoadBG2Char(canvas->tile, canvas->offset, canvas->width * canvas->height * 0x20);
        }
    }
}

#ifdef NONMATCHING
void CSubPlayScreenActionMini::drawTimer(int x, int y, BOOL useMenu)
{
    SBgPacHeader *pac = (SBgPacHeader *)this->files[3].data;
    if (pac == NULL) {
        return;
    }

    u16 *scr = (u16 *)((u8 *)pac + pac->screenOffset);
    int remaining = (int)(gGameData.halfTimeLimits[0] - gGameData.matchFlags);
    if (remaining < 0) {
        remaining = 0;
    }

    int sec = remaining / 30;
    if (sec > 5999) {
        sec = 5999;
    }

    char buf[8];
    sprintf(buf, "%02d:%02d", sec / 60, sec % 60);

    int idx = 0;
    char *p = buf;
    while (*p != '\0') {
        u16 *glyph;
        if (*p >= '0' && *p <= '9') {
            glyph = scr + (*p - '0') * 8;
        } else if (*p == ':') {
            glyph = scr + 80;
        } else {
            glyph = scr;
        }

        if (useMenu) {
            SBgMenuElementInit elem;
            elem.x = x;
            elem.y = y;
            elem.w = 2;
            elem.h = 4;
            elem.boundX = 0;
            elem.boundY = 0;
            elem.boundW = 0;
            elem.boundH = 0;
            elem.palette = 2;
            elem.screen = glyph;
            gBgMenuManager.addDynamic(ENGINE_SUB, 0, idx + 4, 0, &elem, 0, 0, 0);
        } else {
            Graphics::ScreenCopy(x, y, 2, 4, glyph, gSubScreen0);
            x += 2;
        }

        idx++;
        p++;
    }
}
#else
extern "C" {
void _ZN8Graphics10ScreenCopyEiiiiPtS0_(void);
}
extern char sTimerFmt[];
asm void CSubPlayScreenActionMini::drawTimer(int x, int y, BOOL useMenu)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x34
    ldr r4, [r0, #0x78]
    mov r10, r1
    cmp r4, #0
    mov r9, r2
    mov r8, r3
    addeq sp, sp, #0x34
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gGameData
    ldr r2, [r4, #0xc]
    ldr r1, [r0, #8]
    ldr r0, [r0]
    add r5, r4, r2
    subs r0, r1, r0
    movmi r0, #0
    ldr r2, =0x88888889
    mov r3, r0
    smull r1, r0, r2, r3
    add r0, r3, r0
    mov r1, r3, lsr #0x1f
    ldr r2, =0x0000176F
    add r0, r1, r0, asr #4
    cmp r0, r2
    ldr r4, =0x88888889
    movgt r0, r2
    smull r1, r3, r4, r0
    smull r1, r2, r4, r0
    mov r4, r0, lsr #0x1f
    add r3, r0, r3
    add r2, r0, r2
    add r3, r4, r3, asr #5
    mov r7, #0x3c
    smull r3, r1, r7, r3
    add r6, sp, #0x14
    sub r3, r0, r3
    ldr r1, =sTimerFmt
    mov r0, r6
    add r2, r4, r2, asr #5
    bl sprintf
    mov r0, r9, lsl #0x10
    mov r7, #0
    mov r4, r0, asr #0x10
    mov r11, #2
    b _021256A0
_021255DC:
    ldrsb r0, [r6]
    cmp r0, #0x30
    blt _021255F8
    cmp r0, #0x39
    suble r0, r0, #0x30
    addle r0, r5, r0, lsl #4
    ble _02125608
_021255F8:
    ldrsb r0, [r6]
    cmp r0, #0x3a
    addeq r0, r5, #0xa0
    movne r0, r5
_02125608:
    cmp r8, #0
    beq _02125674
    str r0, [sp, #0x30]
    mov r0, #4
    strh r0, [sp, #0x22]
    mov r0, #0
    strh r10, [sp, #0x1c]
    strh r4, [sp, #0x1e]
    strh r11, [sp, #0x20]
    strh r0, [sp, #0x24]
    strh r0, [sp, #0x26]
    strh r0, [sp, #0x28]
    strh r0, [sp, #0x2a]
    strb r11, [sp, #0x2c]
    str r0, [sp]
    add r0, sp, #0x1c
    str r0, [sp, #4]
    mov r0, #0
    str r0, [sp, #8]
    str r0, [sp, #0xc]
    str r0, [sp, #0x10]
    ldr r0, =gBgMenuManager
    mov r1, #1
    mov r2, #0
    add r3, r7, #4
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
    b _02125698
_02125674:
    str r0, [sp]
    ldr r0, =gSubScreen0
    mov r1, r9
    str r0, [sp, #4]
    mov r0, r10
    mov r2, #2
    mov r3, #4
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
    add r10, r10, #2
_02125698:
    add r7, r7, #1
    add r6, r6, #1
_021256A0:
    ldrsb r0, [r6]
    cmp r0, #0
    bne _021255DC
    add sp, sp, #0x34
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenActionMini::drawScore(int teamIdx, BOOL useMenu)
{
    if (!this->isScoreBattle()) {
        return;
    }

    SBgPacHeader *pac = (SBgPacHeader *)this->files[6].data;
    if (pac == NULL) {
        return;
    }

    u16 *scr = (u16 *)((u8 *)pac + pac->screenOffset);
    int score = gUtilGame->getTeamScore(teamIdx);
    if (score > 99) {
        score = 99;
    }

    int x = (teamIdx == 0) ? 5 : 27;
    int menuId = (teamIdx == 0) ? 11 : 13;

    do {
        int digit = score % 10;
        u16 *glyph = scr + digit * 12;

        if (useMenu) {
            SBgMenuElementInit elem;
            elem.x = 32;
            elem.y = 24;
            elem.w = 3;
            elem.h = 4;
            elem.boundX = 0;
            elem.boundY = 0;
            elem.boundW = 0;
            elem.boundH = 0;
            elem.palette = 2;
            elem.screen = glyph;
            gBgMenuManager.addDynamic(ENGINE_SUB, 0, menuId, 0, &elem, 0, 0, 0);
            menuId++;
        } else {
            Graphics::ScreenCopy(x, 17, 3, 4, glyph, gSubScreen0);
            x -= 3;
        }

        score /= 10;
    } while (score > 0);
}
#else
extern "C" {
void _ZN9CUtilGame12getTeamScoreEi(void);
}
asm void CSubPlayScreenActionMini::drawScore(int teamIdx, BOOL useMenu)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    mov r5, r0
    mov r4, r1
    mov r10, r2
    bl _ZN24CSubPlayScreenActionMini13isScoreBattleEv
    cmp r0, #0
    ldrne r3, [r5, #0x9c]
    cmpne r3, #0
    addeq sp, sp, #0x2c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gUtilGame
    ldr r2, [r3, #0xc]
    ldr r0, [r0]
    mov r1, r4
    add r9, r3, r2
    bl _ZN9CUtilGame12getTeamScoreEi
    mov r8, r0
    cmp r8, #0x63
    movgt r8, #0x63
    mov r7, #5
    cmp r4, #0
    movne r7, #0x1b
    cmp r4, #0
    mov r6, #0xb
    ldr r4, =0x66666667
    movne r6, #0xd
    mov r5, #0x20
    mov r11, #0x18
_02125740:
    smull r0, r1, r4, r8
    mov r0, r8, lsr #0x1f
    add r1, r0, r1, asr #2
    mov r0, #0xa
    smull r1, r2, r0, r1
    sub r1, r8, r1
    mov r0, #0xc
    mul r0, r1, r0
    cmp r10, #0
    add r0, r9, r0, lsl #1
    beq _021257E0
    str r0, [sp, #0x28]
    mov r0, #3
    strh r0, [sp, #0x18]
    mov r0, #4
    strh r0, [sp, #0x1a]
    mov r0, #0
    strh r0, [sp, #0x1c]
    strh r0, [sp, #0x1e]
    strh r0, [sp, #0x20]
    strh r0, [sp, #0x22]
    mov r0, #2
    strb r0, [sp, #0x24]
    strh r5, [sp, #0x14]
    strh r11, [sp, #0x16]
    mov r0, #0
    str r0, [sp]
    add r0, sp, #0x14
    str r0, [sp, #4]
    mov r0, #0
    str r0, [sp, #8]
    str r0, [sp, #0xc]
    str r0, [sp, #0x10]
    ldr r0, =gBgMenuManager
    mov r1, #1
    mov r2, #0
    mov r3, r6
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
    add r6, r6, #1
    b _02125804
_021257E0:
    str r0, [sp]
    ldr r0, =gSubScreen0
    mov r1, #0x11
    str r0, [sp, #4]
    mov r0, r7
    mov r2, #3
    mov r3, #4
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
    sub r7, r7, #3
_02125804:
    mov r1, r8
    smull r0, r8, r4, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #2
    cmp r8, #0
    bgt _02125740
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenActionMini::updateHudSetup(void)
{
    switch (this->hudState) {
    case 0: {
        if (IsCanvasValid(&this->canvases[0])) {
            BattleRuleInfo *info = gLogicThink.getCurrentBattleInfo();
            ClearCanvasTiles(&this->canvases[0]);
            Graphics::DrawTextTileWithRuby(info->description, this->canvases[0].tile,
                this->canvases[0].width * 8, this->canvases[0].height * 8,
                3, 3, 1, 1, 0, 0, CFontManager::ALIGNEMENT_LEFT);
        }

        for (int i = 0; i < 2; i++) {
            SCanvas *canvas = &this->canvases[i + 1];
            if (IsCanvasValid(canvas)) {
                ClearCanvasTiles(canvas);
                st_team_info *teamInfo = gLogicThink.getTeamInfo(i);
                if (teamInfo != NULL) {
                    STeamData teamData;
                    st_team_info *info2 = gLogicThink.getTeamInfo(i);
                    if (info2 != NULL && gLogicThink.loadTeamData(info2->tir.teamNo, &teamData)) {
                        if (i == GetUserTeamIdx()) {
                            gFont12Manager->drawTextTile4bpp(4, 6, teamData.info.tir.nameWC, 3,
                                CFontManager::ALIGNEMENT_LEFT, canvas->tile,
                                canvas->width * 8, canvas->height * 8, NULL, 0);
                        } else {
                            gFont12Manager->drawTextTile4bpp(4, 6, teamInfo->tir.nameWC, 3,
                                CFontManager::ALIGNEMENT_LEFT, canvas->tile,
                                canvas->width * 8, canvas->height * 8, NULL, 0);
                        }
                    }
                }
                DC_FlushRange(canvas->tile, canvas->width * canvas->height * 0x20);
            }
        }

        this->hudState = 1;
        break;
    }
    case 2: {
        bakey_t topKey = this->topAnimKey;
        int frames = 0;
        for (s16 y = -12; y <= 2; y += 2) {
            gBgAnimeManager.addFrame(topKey, 0, y, 1);
            frames++;
        }
        gBgAnimeManager.addFrame(topKey, 0, 1, 1);

        bakey_t botKey = this->bottomAnimKey;
        gBgAnimeManager.addFrame(botKey, 0, 25, (u8)(frames + 1));
        for (s16 y = 25; y >= 11; y -= 2) {
            gBgAnimeManager.addFrame(botKey, 0, y, 1);
        }
        gBgAnimeManager.addFrame(botKey, 0, 12, 1);

        this->hudState = 3;
        if (gPlayMiniHudInitialized) {
            this->hudState = 5;
        }
        break;
    }
    }
}

#ifdef NONMATCHING
void CSubPlayScreenActionMini::drawStaticHud(void)
{
    SBgPacHeader *banner = (SBgPacHeader *)this->files[4].data;
    if (banner != NULL) {
        Graphics::ScreenCopy(0, 1, 32, 11, (u16 *)((u8 *)banner + banner->screenOffset), gSubScreen1);
    }

    if (IsCanvasValid(&this->canvases[0])) {
        Graphics::ScreenCopy(1, 4, this->canvases[0].width, this->canvases[0].height,
            this->canvases[0].screen, gSubScreen0);
    }

    SBgPacHeader *plate = (SBgPacHeader *)this->files[7].data;
    if (plate != NULL) {
        u16 *scr = (u16 *)((u8 *)plate + plate->screenOffset);
        Graphics::ScreenCopy(0, 12, 15, 3, scr, gSubScreen1);
        Graphics::ScreenCopy(17, 12, 15, 3, scr + 45, gSubScreen1);
    }

    if (IsCanvasValid(&this->canvases[1])) {
        Graphics::ScreenCopy(0, 12, this->canvases[1].width, this->canvases[1].height,
            this->canvases[1].screen, gSubScreen0);
    }

    if (IsCanvasValid(&this->canvases[2])) {
        Graphics::ScreenCopy(18, 12, this->canvases[2].width, this->canvases[2].height,
            this->canvases[2].screen, gSubScreen0);
    }

    SBgPacHeader *timerBg = (SBgPacHeader *)this->files[2].data;
    if (timerBg != NULL) {
        Graphics::ScreenCopy(9, 15, 14, 8, (u16 *)((u8 *)timerBg + timerBg->screenOffset), gSubScreen1);
    }

    this->drawTimer(11, 18, FALSE);

    if (this->isScoreBattle()) {
        SBgPacHeader *scoreBg = (SBgPacHeader *)this->files[5].data;
        if (scoreBg != NULL) {
            u16 *scr = (u16 *)((u8 *)scoreBg + scoreBg->screenOffset);
            Graphics::ScreenCopy(1, 16, 8, 6, scr, gSubScreen1);
            Graphics::ScreenCopy(23, 16, 8, 6, (u16 *)((u8 *)scr + 0x60), gSubScreen1);
        }
        this->drawScore(0, FALSE);
        this->drawScore(1, FALSE);
    }

    DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
    GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));
    gPlayMiniHudInitialized = 1;
}
#else
asm void CSubPlayScreenActionMini::drawStaticHud(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r10, r0
    ldr r1, [r10, #0x84]
    ldr r8, =gSubScreen1
    cmp r1, #0
    mov r4, #1
    mov r11, #0
    beq _02125B48
    ldr r0, [r1, #0xc]
    mov r2, #0x20
    add r0, r1, r0
    str r0, [sp]
    mov r0, r11
    mov r1, r4
    mov r3, #0xb
    str r8, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125B48:
    ldr r0, [r10, #0x18]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x1c]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02125B8C
    ldr r1, [r10, #0x18]
    ldr r0, =gSubScreen0
    str r1, [sp]
    str r0, [sp, #4]
    ldrh r2, [r10, #0x24]
    ldrh r3, [r10, #0x26]
    mov r0, #1
    mov r1, #4
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125B8C:
    ldr r1, [r10, #0xa8]
    cmp r1, #0
    beq _02125BE8
    ldr r0, [r1, #0xc]
    mov r6, #0xf
    add r9, r1, r0
    mov r7, #0xc
    mov r5, #3
    str r9, [sp]
    mov r1, r7
    mov r2, r6
    mov r3, r5
    mov r0, #0
    str r8, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
    add r0, r9, #0x5a
    str r0, [sp]
    mov r1, r7
    mov r2, r6
    mov r3, r5
    mov r0, #0x11
    str r8, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125BE8:
    ldr r0, [r10, #0x2c]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x30]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02125C2C
    ldr r1, [r10, #0x2c]
    ldr r0, =gSubScreen0
    str r1, [sp]
    str r0, [sp, #4]
    ldrh r2, [r10, #0x38]
    ldrh r3, [r10, #0x3a]
    mov r0, #0
    mov r1, #0xc
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125C2C:
    ldr r0, [r10, #0x40]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r10, #0x44]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02125C70
    ldr r1, [r10, #0x40]
    ldr r0, =gSubScreen0
    str r1, [sp]
    str r0, [sp, #4]
    ldrh r2, [r10, #0x4c]
    ldrh r3, [r10, #0x4e]
    mov r0, #0x12
    mov r1, #0xc
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125C70:
    ldr r1, [r10, #0x6c]
    cmp r1, #0
    beq _02125CA0
    ldr r0, [r1, #0xc]
    mov r2, #0xe
    add r0, r1, r0
    str r0, [sp]
    mov r0, #9
    mov r1, #0xf
    mov r3, #8
    str r8, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125CA0:
    mov r0, r10
    mov r1, #0xb
    mov r2, #0x12
    mov r3, #0
    bl _ZN24CSubPlayScreenActionMini9drawTimerEiii
    mov r0, r10
    bl _ZN24CSubPlayScreenActionMini13isScoreBattleEv
    cmp r0, #0
    beq _02125D40
    ldr r1, [r10, #0x90]
    cmp r1, #0
    beq _02125D20
    ldr r0, [r1, #0xc]
    mov r5, #8
    add r9, r1, r0
    mov r6, #0x10
    mov r7, #6
    str r9, [sp]
    mov r1, r6
    mov r2, r5
    mov r3, r7
    mov r0, #1
    str r8, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
    add r0, r9, #0x60
    str r0, [sp]
    mov r1, r6
    mov r2, r5
    mov r3, r7
    mov r0, #0x17
    str r8, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125D20:
    mov r0, r10
    mov r1, r11
    mov r2, r11
    bl _ZN24CSubPlayScreenActionMini9drawScoreEii
    mov r0, r10
    mov r2, r11
    mov r1, #1
    bl _ZN24CSubPlayScreenActionMini9drawScoreEii
_02125D40:
    mov r5, #0x800
    mov r0, r8
    mov r1, r5
    bl DC_FlushRange
    mov r0, r8
    mov r2, r5
    mov r1, #0
    bl GXS_LoadBG1Scr
    ldr r0, =gPlayMiniHudInitialized
    strb r4, [r0]
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenActionMini::updateHudAnim(void)
{
    switch (this->hudState) {
    case 4: {
        BOOL finished = TRUE;

        SCoord *topCoord = gBgAnimeManager.update(this->topAnimKey);
        if (topCoord != NULL) {
            gBgMenuManager.setPos(ENGINE_SUB, 1, topCoord->x, topCoord->y);
            gBgMenuManager.setPos(ENGINE_SUB, 2, topCoord->x + 1, topCoord->y + 3);
            finished = FALSE;
        }

        SCoord *botCoord = gBgAnimeManager.update(this->bottomAnimKey);
        if (botCoord != NULL) {
            int baseX = botCoord->x;
            int baseY = botCoord->y;
            gBgMenuManager.setPos(ENGINE_SUB, 15, baseX, baseY);
            s16 relX = baseX;
            gBgMenuManager.setPos(ENGINE_SUB, 16, (s16)(relX + 17), baseY);

            s16 relY = baseY - 12;
            gBgMenuManager.setPos(ENGINE_SUB, 17, (s16)(relX + 0), (s16)(relY + 12));
            gBgMenuManager.setPos(ENGINE_SUB, 18, (s16)(relX + 18), (s16)(relY + 12));
            gBgMenuManager.setPos(ENGINE_SUB, 3, (s16)(relX + 9), (s16)(relY + 15));

            for (int id = 4; id <= 8; id++) {
                gBgMenuManager.setPos(ENGINE_SUB, id, (s16)(relX + 11) + (id - 4) * 2, (s16)(relY + 18));
            }

            if (this->isScoreBattle()) {
                int scoreY = relY + 16;
                gBgMenuManager.setPos(ENGINE_SUB, 9, (s16)(relX + 1), (s16)scoreY);
                for (int i = 0; i < 2; i++) {
                    gBgMenuManager.setPos(ENGINE_SUB, i + 11, (s16)(relX + 2) + (1 - i) * 3, (s16)(relY + 17));
                }

                gBgMenuManager.setPos(ENGINE_SUB, 10, (s16)(relX + 23), (s16)scoreY);
                for (int i = 0; i < 2; i++) {
                    gBgMenuManager.setPos(ENGINE_SUB, i + 13, (s16)(relX + 24) + (1 - i) * 3, (s16)(relY + 17));
                }
            }

            finished = FALSE;
        }

        if (!finished) {
            break;
        }

        this->hudState = 5;
        this->screenManager->signalMain(2);
    }
    case 5: {
        gBgMenuManager.init(ENGINE_SUB);
        this->drawStaticHud();
        this->hudState = 6;
        this->screenState = 4;
        break;
    }
    case 6: {
        this->drawTimer(11, 18, FALSE);
        this->drawScore(0, FALSE);
        this->drawScore(1, FALSE);
        break;
    }
    }
}
#else
extern "C" {
void _ZN15CBgAnimeManager6updateEh(void);
void _ZN14CBgMenuManager6setPosE12EngineSelectiii(void);
void _ZN24CSubPlayScreenActionMini13drawStaticHudEv(void);
}
asm void CSubPlayScreenActionMini::updateHudAnim(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r10, r0
    ldr r1, [r10, #0x14]
    mov r6, #0
    cmp r1, #4
    ldr r5, =gBgMenuManager
    mov r4, #1
    beq _02125DB8
    cmp r1, #5
    beq _0212605C
    cmp r1, #6
    beq _02126088
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02125DB8:
    ldrb r1, [r10, #0x10]
    ldr r0, =gBgAnimeManager
    mov r7, r4
    bl _ZN15CBgAnimeManager6updateEh
    movs r6, r0
    beq _02125E14
    ldrsh r1, [r6, #2]
    mov r0, r5
    mov r2, r7
    str r1, [sp]
    ldrsh r3, [r6]
    mov r1, r7
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    ldrsh r2, [r6, #2]
    mov r0, r5
    mov r1, r7
    add r2, r2, #3
    str r2, [sp]
    ldrsh r3, [r6]
    mov r2, #2
    add r3, r3, #1
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    mov r7, #0
_02125E14:
    ldrb r1, [r10, #0x11]
    ldr r0, =gBgAnimeManager
    bl _ZN15CBgAnimeManager6updateEh
    cmp r0, #0
    beq _02126034
    ldrsh r7, [r0]
    ldrsh r6, [r0, #2]
    mov r0, r5
    mov r1, r4
    mov r3, r7
    mov r2, #0xf
    str r6, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    mov r0, r7, lsl #0x10
    mov r8, r0, asr #0x10
    add r0, r8, #0x11
    mov r2, r0, lsl #0x10
    mov r3, r2, asr #0x10
    mov r0, r5
    mov r1, r4
    mov r2, #0x10
    str r6, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    sub r0, r6, #0xc
    mov r0, r0, lsl #0x10
    mov r9, r0, asr #0x10
    mov r0, r8, lsl #0x10
    mov r3, r0, asr #0x10
    add r0, r9, #0xc
    mov r0, r0, lsl #0x10
    mov r6, r0, asr #0x10
    mov r0, r5
    mov r1, r4
    mov r2, #0x11
    str r6, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r0, r8, #0x12
    mov r0, r0, lsl #0x10
    mov r3, r0, asr #0x10
    mov r0, r5
    mov r1, r4
    mov r2, #0x12
    str r6, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r0, r8, #9
    mov r0, r0, lsl #0x10
    mov r3, r0, asr #0x10
    add r0, r9, #0xf
    mov r0, r0, lsl #0x10
    mov r0, r0, asr #0x10
    str r0, [sp]
    mov r1, r4
    mov r0, r5
    mov r2, #3
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r0, r9, #0x12
    mov r0, r0, lsl #0x10
    mov r7, r0, asr #0x10
    add r0, r8, #0xb
    mov r6, #4
    mov r4, r0, lsl #0x10
    mov r11, #1
_02125F0C:
    sub r0, r6, #4
    mov r3, r0, lsl #1
    mov r0, r5
    mov r1, r11
    mov r2, r6
    add r3, r3, r4, asr #16
    str r7, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r6, r6, #1
    cmp r6, #8
    ble _02125F0C
    mov r0, r10
    ldr r6, =gBgMenuManager
    mov r4, #1
    bl _ZN24CSubPlayScreenActionMini13isScoreBattleEv
    cmp r0, #0
    beq _02126030
    add r1, r8, #1
    mov r2, r1, lsl #0x10
    add r0, r9, #0x10
    str r0, [sp, #4]
    mov r0, r0, lsl #0x10
    mov r7, r0, asr #0x10
    mov r3, r2, asr #0x10
    mov r0, r5
    mov r1, r11
    mov r2, #9
    str r7, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r0, r9, #0x11
    mov r0, r0, lsl #0x10
    add r1, r8, #2
    mov r5, r0, asr #0x10
    mov r9, r1, lsl #0x10
    mov r7, #0
_02125F98:
    rsb r0, r7, #1
    add r3, r0, r0, lsl #1
    mov r0, r6
    mov r1, r4
    add r2, r7, #0xb
    add r3, r3, r9, asr #16
    str r5, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r7, r7, #1
    cmp r7, #2
    blt _02125F98
    add r0, r8, #0x17
    mov r2, r0, lsl #0x10
    ldr r0, [sp, #4]
    mov r1, r4
    mov r0, r0, lsl #0x10
    mov r7, r0, asr #0x10
    mov r0, r6
    mov r3, r2, asr #0x10
    mov r2, #0xa
    str r7, [sp]
    ldr r6, =gBgMenuManager
    mov r4, #1
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r0, r8, #0x18
    mov r8, r0, lsl #0x10
    mov r7, #0
_02126004:
    rsb r0, r7, #1
    add r3, r0, r0, lsl #1
    mov r0, r6
    mov r1, r4
    add r2, r7, #0xd
    add r3, r3, r8, asr #16
    str r5, [sp]
    bl _ZN14CBgMenuManager6setPosE12EngineSelectiii
    add r7, r7, #1
    cmp r7, #2
    blt _02126004
_02126030:
    mov r7, #0
_02126034:
    cmp r7, #0
    addeq sp, sp, #8
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r1, #5
    ldr r0, [r10, #4]
    str r1, [r10, #0x14]
    ldr r2, [r0]
    mov r1, #2
    ldr r2, [r2, #0x40]
    blx r2
_0212605C:
    ldr r0, =gBgMenuManager
    mov r1, #1
    bl _ZN14CBgMenuManager4initE12EngineSelect
    mov r0, r10
    bl _ZN24CSubPlayScreenActionMini13drawStaticHudEv
    mov r1, #6
    mov r0, #4
    add sp, sp, #8
    str r1, [r10, #0x14]
    str r0, [r10, #8]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02126088:
    mov r3, r6
    mov r1, #0xb
    mov r2, #0x12
    bl _ZN24CSubPlayScreenActionMini9drawTimerEiii
    mov r0, r10
    mov r1, r6
    mov r2, r6
    bl _ZN24CSubPlayScreenActionMini9drawScoreEii
    mov r0, r10
    mov r2, r6
    mov r1, r4
    bl _ZN24CSubPlayScreenActionMini9drawScoreEii
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenActionMini::init(void)
{
    gBgMenuManager.init(ENGINE_SUB);
    this->screenState = 0;
    this->hudState = 0;
    this->scoreConditionMode = 0;

    this->topAnimKey = gBgAnimeManager.create();
    this->bottomAnimKey = gBgAnimeManager.create();

    MI_CpuFill8(this->canvases, 0, sizeof(this->canvases));
    CreateCanvas(&this->canvases[0], 30, 8);
    CreateCanvas(&this->canvases[1], 14, 3);
    CreateCanvas(&this->canvases[2], 14, 3);

    this->loadFiles();
}

void CSubPlayScreenActionMini::update(BOOL param)
{
    (void)param;
    if (this->screenState >= 3 && this->screenManager->getCurSceneMain() == SCENE_PLAY_FORMATION) {
        gFileIO.prepareMatchGraphics();
    }

    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 9)) {
            this->unpackFiles();
            this->screenState = 2;
            this->setupStep = 0;
        }
        break;
    case 3:
        this->updateHudSetup();
        this->updateHudAnim();
        gBgMenuManager.updateGraphics(ENGINE_SUB);
        break;
    case 4:
        this->updateHudAnim();
        break;
    }
}

void CSubPlayScreenActionMini::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        if (this->setupGraphics()) {
            this->fadeIn();
            this->screenState = 3;
        }
        break;
    case 3:
        if (this->hudState == 1) {
            this->uploadCanvases();
            this->hudState = 2;
        }
        gBgMenuManager.draw(ENGINE_SUB);
        break;
    case 4:
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
        break;
    }
}

void CSubPlayScreenActionMini::close(void)
{
    Archive::Close(this->files, 9);
    this->freeFiles();
    FreeCanvases(this->canvases, 3);
    gBgMenuManager.finalize(ENGINE_SUB);
}
