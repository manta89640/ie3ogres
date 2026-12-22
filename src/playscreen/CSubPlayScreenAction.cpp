// clang-format off
#include "playscreen/CSubPlayScreenAction.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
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

static const SPlaySfpEntry sActionPackEntries[] = {
    { "mcu_t00.pac", 1 },
    { "mcu_t01.pac", 2 },
    { "mgu_s00.pac", 3 },
    { "mgu_b01.pac", 4 },
    { "mgu_b02.pac", 7 },
    { "mgu_g00.pac", 5 },
    { "mgu_g01.pac", 6 },
    { "wc_level.pac", 8 },
    { NULL, 0 },
};

static inline BOOL IsCanvasValid(const SCanvas *canvas)
{
    return canvas->screen != NULL && canvas->tile != NULL;
}

void CSubPlayScreenAction::updateGoalHistoryCanvas(SCanvas *canvas, int teamIdx)
{
    int head = gUtilGame->getGoalHistoryHead(teamIdx);
    int count = gUtilGame->getGoalHistoryCount(teamIdx);

    int indices[4];
    for (int i = 0; i < 4; i++) {
        indices[i] = -1;
    }

    for (int i = 0; i < 4 && i < count; i++) {
        for (int j = 3; j > 0; j--) {
            indices[j] = indices[j - 1];
        }
        indices[0] = (head + 32 - i) % 32;
    }

    RenderPlayGoalHistory(canvas, teamIdx, indices, 4);
}

#ifdef NONMATCHING
void CSubPlayScreenAction::loadFiles(int phase)
{
    this->loadPhase = phase;

    switch (phase) {
    case 1:
        MI_CpuFill8(this->files, 0, sizeof(this->files));
        LoadPlayPic2d("SPSAct.SPF_", &this->files[0]);
        LoadPlayTeamPic2d("mgu_tu.pkh", &this->files[13]);
        LoadPlayTeamPic2d("mgu_td.pkh", &this->files[14]);

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                RenderPlayCustomTeamName(&this->canvases[2], 0);
            }
            if (IsCanvasValid(&this->canvases[3])) {
                RenderPlayCustomTeamName(&this->canvases[3], 1);
            }
        }

        this->updateGoalHistoryCanvas(&this->canvases[0], 0);
        this->updateGoalHistoryCanvas(&this->canvases[1], 1);
        gUtilGame->markEventSynced(FALSE);
        break;
    case 2: {
        s32 offset;
        size_t size;

        gLogicThink.getTeamInfo(0);
        int emblem0 = GetPlayTeamEmblemId(0);
        if (Archive::PackHeaderGetOffsetAndSize(this->files[13].data, emblem0, &offset, &size)) {
            LoadPlayTeamPic2dEx("mgu_tu.pkb", &this->files[9], offset, size, true);
        }
        if (!IsPlayCustomTeam(0)) {
            if (Archive::PackHeaderGetOffsetAndSize(this->files[14].data, emblem0, &offset, &size)) {
                LoadPlayTeamPic2dEx("mgu_td.pkb", &this->files[11], offset, size, true);
            }
        }

        gLogicThink.getTeamInfo(1);
        int emblem1 = GetPlayTeamEmblemId(1);
        if (Archive::PackHeaderGetOffsetAndSize(this->files[13].data, emblem1, &offset, &size)) {
            LoadPlayTeamPic2dEx("mgu_tu.pkb", &this->files[10], offset, size, true);
        }
        if (!IsPlayCustomTeam(1)) {
            if (Archive::PackHeaderGetOffsetAndSize(this->files[14].data, emblem1, &offset, &size)) {
                LoadPlayTeamPic2dEx("mgu_td.pkb", &this->files[12], offset, size, true);
            }
        }

        MIi_CpuClearFast(0, gSubScreen1, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        MIi_CpuClearFast(0, gSubScreen0, sizeof(gSubScreen0));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        break;
    }
    }

    this->screenState = 1;
}
#else
extern "C" {
void _Z13LoadPlayPic2dPKcP9SFileData(void);
void _Z17LoadPlayTeamPic2dPKcP9SFileData(void);
void _Z16IsLocalLinkMatchv(void);
void _Z24RenderPlayCustomTeamNameP7SCanvasi(void);
void _ZN20CSubPlayScreenAction23updateGoalHistoryCanvasEP7SCanvasi(void);
void _ZN9CUtilGame15markEventSyncedEi(void);
void _ZN11CLogicThink11getTeamInfoEi(void);
void _Z19GetPlayTeamEmblemIdi(void);
void _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm(void);
void _Z19LoadPlayTeamPic2dExPKcP9SFileDatalmb(void);
void _Z16IsPlayCustomTeami(void);
extern char sActSfpName[];
extern char sEmblemPkhName[];
extern char sTeamNamePkhName[];
extern char sHomeEmblemPkbName[];
extern char sHomeTeamNamePkbName[];
extern char sAwayEmblemPkbName[];
extern char sAwayTeamNamePkbName[];
}
asm void CSubPlayScreenAction::loadFiles(int phase)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0xc
    mov r6, r0
    str r1, [r6, #0xc]
    cmp r1, #1
    mov r5, #0
    mov r4, #1
    beq _02124DF0
    cmp r1, #2
    beq _02124ECC
    b _02125030
_02124DF0:
    add r0, r6, #0x94
    mov r1, r5
    mov r2, #0xb4
    bl MI_CpuFill8
    ldr r0, =sActSfpName
    add r1, r6, #0x94
    bl _Z13LoadPlayPic2dPKcP9SFileData
    ldr r0, =sEmblemPkhName
    add r1, r6, #0x130
    bl _Z17LoadPlayTeamPic2dPKcP9SFileData
    ldr r0, =sTeamNamePkhName
    add r1, r6, #0x13c
    bl _Z17LoadPlayTeamPic2dPKcP9SFileData
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    bne _02124E40
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq _02124E98
_02124E40:
    ldr r0, [r6, #0x54]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r6, #0x58]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02124E6C
    add r0, r6, #0x54
    mov r1, #0
    bl _Z24RenderPlayCustomTeamNameP7SCanvasi
_02124E6C:
    ldr r0, [r6, #0x68]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r6, #0x6c]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02124E98
    add r0, r6, #0x68
    mov r1, #1
    bl _Z24RenderPlayCustomTeamNameP7SCanvasi
_02124E98:
    mov r0, r6
    mov r2, r5
    add r1, r6, #0x2c
    bl _ZN20CSubPlayScreenAction23updateGoalHistoryCanvasEP7SCanvasi
    mov r0, r6
    add r1, r6, #0x40
    mov r2, #1
    bl _ZN20CSubPlayScreenAction23updateGoalHistoryCanvasEP7SCanvasi
    ldr r0, =gUtilGame
    mov r1, r5
    ldr r0, [r0]
    bl _ZN9CUtilGame15markEventSyncedEi
    b _02125030
_02124ECC:
    ldr r0, =gLogicThink
    mov r1, r5
    bl _ZN11CLogicThink11getTeamInfoEi
    mov r0, r5
    bl _Z19GetPlayTeamEmblemIdi
    mov r7, r0
    ldr r0, [r6, #0x130]
    mov r1, r7
    add r2, sp, #8
    add r3, sp, #4
    bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
    cmp r0, #0
    beq _02124F18
    str r4, [sp]
    ldr r2, [sp, #8]
    ldr r3, [sp, #4]
    ldr r0, =sHomeEmblemPkbName
    add r1, r6, #0x100
    bl _Z19LoadPlayTeamPic2dExPKcP9SFileDatalmb
_02124F18:
    mov r0, #0
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _02124F5C
    ldr r0, [r6, #0x13c]
    add r2, sp, #8
    add r3, sp, #4
    mov r1, r7
    bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
    cmp r0, #0
    beq _02124F5C
    str r4, [sp]
    ldr r2, [sp, #8]
    ldr r3, [sp, #4]
    ldr r0, =sHomeTeamNamePkbName
    add r1, r6, #0x118
    bl _Z19LoadPlayTeamPic2dExPKcP9SFileDatalmb
_02124F5C:
    ldr r0, =gLogicThink
    mov r1, r4
    bl _ZN11CLogicThink11getTeamInfoEi
    mov r0, r4
    bl _Z19GetPlayTeamEmblemIdi
    mov r7, r0
    ldr r0, [r6, #0x130]
    mov r1, r7
    add r2, sp, #8
    add r3, sp, #4
    bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
    cmp r0, #0
    beq _02124FA8
    str r4, [sp]
    ldr r2, [sp, #8]
    ldr r3, [sp, #4]
    ldr r0, =sAwayEmblemPkbName
    add r1, r6, #0x10c
    bl _Z19LoadPlayTeamPic2dExPKcP9SFileDatalmb
_02124FA8:
    mov r0, r4
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _02124FEC
    ldr r0, [r6, #0x13c]
    add r2, sp, #8
    add r3, sp, #4
    mov r1, r7
    bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
    cmp r0, #0
    beq _02124FEC
    str r4, [sp]
    ldr r2, [sp, #8]
    ldr r3, [sp, #4]
    ldr r0, =sAwayTeamNamePkbName
    add r1, r6, #0x124
    bl _Z19LoadPlayTeamPic2dExPKcP9SFileDatalmb
_02124FEC:
    ldr r7, =gSubScreen1
    mov r8, #0x800
    mov r0, r5
    mov r1, r7
    mov r2, r8
    bl MIi_CpuClearFast
    mov r0, r7
    mov r1, r8
    bl DC_FlushRange
    ldr r7, =gSubScreen0
    mov r0, r5
    mov r1, r7
    mov r2, r8
    bl MIi_CpuClearFast
    mov r0, r7
    mov r1, r8
    bl DC_FlushRange
_02125030:
    str r4, [r6, #8]
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

void CSubPlayScreenAction::unpackFiles(void)
{
    UnpackPlaySfp(this->files[0].data, this->files, sActionPackEntries);
}

void CSubPlayScreenAction::freeFiles(void)
{
    for (int i = 0; i < 15; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

#ifdef NONMATCHING
BOOL CSubPlayScreenAction::setupGraphics(void)
{
    BOOL done = FALSE;

    switch (this->setupStep) {
    case 0: {
        SetupPlaySubBg(this->files[4].data, -1, 2);

        int tile = SetupPlaySubBg(this->files[9].data, 0, 3);
        tile = SetupPlaySubBg(this->files[10].data, tile, 4);
        if (!IsPlayCustomTeam(0)) {
            tile = SetupPlaySubBg(this->files[11].data, tile, 5);
        }
        if (!IsPlayCustomTeam(1)) {
            SetupPlaySubBg(this->files[12].data, tile, 6);
        }

        SBgPacHeader *debugFont = (SBgPacHeader *)gDebugFont.data;
        tile = (debugFont->charSize >> 5) - 1;

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                FillCanvasScreen(this->canvases[2].screen, 15, 2);
                tile = Graphics::SetupScreen(this->canvases[2].screen, 0x3C, tile + 1, 0);
            }
            if (IsCanvasValid(&this->canvases[3])) {
                FillCanvasScreen(this->canvases[3].screen, 15, 2);
                tile = Graphics::SetupScreen(this->canvases[3].screen, 0x3C, tile + 1, 0);
            }
        }

        if (gGameData.isWirelessMatch != 0 && this->files[8].data != NULL) {
            tile = Graphics::SetupScreen(this->files[8].data, tile + 1, 1);
        }

        tile = SetupPlaySubBg(this->files[1].data, tile, 1);
        tile = SetupPlaySubBg(this->files[2].data, tile, 1);
        tile = SetupPlaySubBg(this->files[3].data, tile, 1);
        tile = SetupPlaySubBg(this->files[5].data, tile, 7);
        tile = SetupPlaySubBg(this->files[6].data, tile, 7);
        tile = SetupPlaySubBg(this->files[7].data, tile, 8);

        if (IsCanvasValid(&this->canvases[0])) {
            tile = Graphics::SetupScreen(this->canvases[0].screen, 0x58, tile + 1, 0);
        }
        if (IsCanvasValid(&this->canvases[1])) {
            Graphics::SetupScreen(this->canvases[1].screen, 0x58, tile + 1, 0);
        }

        Graphics::LoadBGPaletteSub();
        break;
    }
    case 1: {
        Graphics::LoadBGXCharSub(0, this->files[4].data, 0);

        MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

        u32 offset = Graphics::LoadBGXCharSub(1, this->files[9].data, 0x20);
        offset = Graphics::LoadBGXCharSub(1, this->files[10].data, offset);
        if (!IsPlayCustomTeam(0)) {
            offset = Graphics::LoadBGXCharSub(1, this->files[11].data, offset);
        }
        if (!IsPlayCustomTeam(1)) {
            Graphics::LoadBGXCharSub(1, this->files[12].data, offset);
        }

        SBgPacHeader *debugFont = (SBgPacHeader *)gDebugFont.data;
        GXS_LoadBG2Char((u8 *)debugFont + debugFont->charOffset, 0, debugFont->charSize);
        offset = debugFont->charSize;

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                GXS_LoadBG2Char(this->canvases[2].tile, offset, 0x3C0);
                offset += 0x3C0;
            }
            if (IsCanvasValid(&this->canvases[3])) {
                GXS_LoadBG2Char(this->canvases[3].tile, offset, 0x3C0);
                offset += 0x3C0;
            }
        }

        if (gGameData.isWirelessMatch != 0) {
            offset = Graphics::LoadBGXCharSub(2, this->files[8].data, offset);
        }

        offset = Graphics::LoadBGXCharSub(2, this->files[1].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[2].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[3].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[5].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[6].data, offset);
        offset = Graphics::LoadBGXCharSub(2, this->files[7].data, offset);

        if (IsCanvasValid(&this->canvases[0])) {
            this->canvases[0].offset = offset;
            offset += 0x580;
        }
        if (IsCanvasValid(&this->canvases[1])) {
            this->canvases[1].offset = offset;
            offset += 0x580;
        }

        SBgPacHeader *pac = (SBgPacHeader *)this->files[1].data;
        if (pac != NULL) {
            this->periodScreen = (u16 *)((u8 *)G2S_GetBG2CharPtr() + offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[2].data;
        if (pac != NULL) {
            this->timerScreen = (u16 *)((u8 *)G2S_GetBG2CharPtr() + offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[3].data;
        if (pac != NULL) {
            this->scoreScreen = (u16 *)((u8 *)G2S_GetBG2CharPtr() + offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[5].data;
        if (pac != NULL) {
            this->gaugeBgScreen = (u16 *)((u8 *)G2S_GetBG2CharPtr() + offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        pac = (SBgPacHeader *)this->files[6].data;
        if (pac != NULL) {
            this->gaugeBarScreen = (u16 *)((u8 *)G2S_GetBG2CharPtr() + offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
            offset += pac->screenSize;
        }
        if (gGameData.isWirelessMatch != 0 && this->files[8].data != NULL) {
            pac = (SBgPacHeader *)this->files[8].data;
            this->signalScreen = (u16 *)((u8 *)G2S_GetBG2CharPtr() + offset);
            GXS_LoadBG2Char((u8 *)pac + pac->screenOffset, offset, pac->screenSize);
        }
        break;
    }
    case 2: {
        SBgPacHeader *bg = (SBgPacHeader *)this->files[4].data;
        if (bg != NULL) {
            GXS_LoadBG0Scr((u8 *)bg + bg->screenOffset, 0, bg->screenSize);
        }

        SBgPacHeader *emb0 = (SBgPacHeader *)this->files[9].data;
        if (emb0 != NULL) {
            Graphics::ScreenCopy(5, 4, 4, 4, (u16 *)((u8 *)emb0 + emb0->screenOffset), gSubScreen1);
        }
        SBgPacHeader *emb1 = (SBgPacHeader *)this->files[10].data;
        if (emb1 != NULL) {
            Graphics::ScreenCopy(23, 4, 4, 4, (u16 *)((u8 *)emb1 + emb1->screenOffset), gSubScreen1);
        }

        if (!IsPlayCustomTeam(0)) {
            SBgPacHeader *name0 = (SBgPacHeader *)this->files[11].data;
            if (name0 != NULL) {
                Graphics::ScreenCopy(0, 9, 15, 2, (u16 *)((u8 *)name0 + name0->screenOffset), gSubScreen1);
            }
        }
        if (!IsPlayCustomTeam(1)) {
            SBgPacHeader *name1 = (SBgPacHeader *)this->files[12].data;
            if (name1 != NULL) {
                Graphics::ScreenCopy(17, 9, 15, 2, (u16 *)((u8 *)name1 + name1->screenOffset), gSubScreen1);
            }
        }

        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsCanvasValid(&this->canvases[2])) {
                Graphics::ScreenCopy(0, 9, 15, 2, this->canvases[2].screen, gSubScreen0);
            }
            if (IsCanvasValid(&this->canvases[3])) {
                Graphics::ScreenCopy(17, 9, 15, 2, this->canvases[3].screen, gSubScreen0);
            }
            SBgPacHeader *youMark = (SBgPacHeader *)this->files[7].data;
            if (youMark != NULL) {
                int x = (GetUserTeamIdx() == 0) ? 2 : 24;
                Graphics::ScreenCopy(x, 1, 6, 2, (u16 *)((u8 *)youMark + youMark->screenOffset), gSubScreen0);
            }
        }

        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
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
void _Z16FillCanvasScreenPtii(void);
void _ZN8Graphics11SetupScreenEPvmii(void);
void _ZN8Graphics11SetupScreenEPvii(void);
void _ZN8Graphics16LoadBGPaletteSubEv(void);
void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
void _ZN8Graphics10ScreenCopyEiiiiPtS0_(void);
void _Z14GetUserTeamIdxv(void);
}
asm BOOL CSubPlayScreenAction::setupGraphics(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #8
    mov r4, r0
    ldr r0, [r4, #0x10]
    mov r6, #0
    ldr r7, =gSubScreen1
    cmp r0, #0
    ldr r5, =gGameData
    mov r8, #2
    mov r9, #1
    mov r10, r6
    beq _021250F8
    cmp r0, #1
    beq _0212532C
    cmp r0, #2
    beq _02125670
    b _02125898
_021250F8:
    ldr r0, [r4, #0xc4]
    sub r1, r10, #1
    mov r2, r8
    bl _Z14SetupPlaySubBgPvii
    ldr r0, [r4, #0x100]
    mov r1, r10
    mov r2, #3
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0x10c]
    mov r2, #4
    bl _Z14SetupPlaySubBgPvii
    mov r6, r0
    mov r0, r10
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _02125150
    ldr r0, [r4, #0x118]
    mov r1, r6
    mov r2, #5
    bl _Z14SetupPlaySubBgPvii
    mov r6, r0
_02125150:
    mov r0, #1
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _02125170
    ldr r0, [r4, #0x124]
    mov r1, r6
    mov r2, #6
    bl _Z14SetupPlaySubBgPvii
_02125170:
    ldr r0, =gDebugFont
    ldr r1, [r0]
    ldrb r0, [r5, #0x1a]
    ldr r1, [r1, #0x18]
    mov r1, r1, lsr #5
    cmp r0, #0
    sub r6, r1, #1
    bne _0212519C
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq _0212522C
_0212519C:
    ldr r0, [r4, #0x54]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x58]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _021251E4
    ldr r0, [r4, #0x54]
    mov r1, #0xf
    mov r2, #2
    bl _Z16FillCanvasScreenPtii
    ldr r0, [r4, #0x54]
    add r2, r6, #1
    mov r1, #0x3c
    mov r3, #0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r6, r0
_021251E4:
    ldr r0, [r4, #0x68]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x6c]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _0212522C
    ldr r0, [r4, #0x68]
    mov r1, #0xf
    mov r2, #2
    bl _Z16FillCanvasScreenPtii
    ldr r0, [r4, #0x68]
    add r2, r6, #1
    mov r1, #0x3c
    mov r3, #0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r6, r0
_0212522C:
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    ldrne r0, [r4, #0xf4]
    cmpne r0, #0
    beq _02125250
    add r1, r6, #1
    mov r2, #1
    bl _ZN8Graphics11SetupScreenEPvii
    mov r6, r0
_02125250:
    ldr r0, [r4, #0xa0]
    mov r1, r6
    mov r2, r9
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0xac]
    mov r2, r9
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0xb8]
    mov r2, r9
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    mov r5, #7
    ldr r0, [r4, #0xd0]
    mov r2, r5
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0xdc]
    mov r2, r5
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0xe8]
    mov r2, #8
    bl _Z14SetupPlaySubBgPvii
    mov r6, r0
    ldr r0, [r4, #0x2c]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x30]
    cmpne r0, #0
    movne r1, r9
    cmp r1, #0
    beq _021252F0
    ldr r0, [r4, #0x2c]
    add r2, r6, #1
    mov r1, #0x58
    mov r3, #0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r6, r0
_021252F0:
    ldr r0, [r4, #0x40]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x44]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02125324
    ldr r0, [r4, #0x40]
    add r2, r6, #1
    mov r1, #0x58
    mov r3, #0
    bl _ZN8Graphics11SetupScreenEPvmii
_02125324:
    bl _ZN8Graphics16LoadBGPaletteSubEv
    b _02125898
_0212532C:
    ldr r1, [r4, #0xc4]
    mov r0, r10
    mov r2, r10
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    bl G2S_GetBG1CharPtr
    mov r6, #0x20
    mov r1, r0
    mov r0, r10
    mov r2, r6
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r6
    bl DC_FlushRange
    ldr r1, [r4, #0x100]
    mov r2, r6
    mov r0, r9
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0x10c]
    mov r0, r9
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r6, r0
    mov r0, r10
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _021253A8
    ldr r1, [r4, #0x118]
    mov r0, r9
    mov r2, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r6, r0
_021253A8:
    mov r0, r9
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _021253C8
    ldr r1, [r4, #0x124]
    mov r0, r9
    mov r2, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
_021253C8:
    ldr r0, =gDebugFont
    mov r1, #0
    ldr r7, [r0]
    ldr r0, [r7, #0x14]
    ldr r2, [r7, #0x18]
    add r0, r7, r0
    bl GXS_LoadBG2Char
    ldrb r0, [r5, #0x1a]
    ldr r6, [r7, #0x18]
    cmp r0, #0
    bne _02125400
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq _02125468
_02125400:
    ldr r0, [r4, #0x54]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x58]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02125434
    ldr r0, [r4, #0x58]
    mov r1, r6
    mov r2, #0x3c0
    bl GXS_LoadBG2Char
    add r6, r6, #0x3c0
_02125434:
    ldr r0, [r4, #0x68]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x6c]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02125468
    ldr r0, [r4, #0x6c]
    mov r1, r6
    mov r2, #0x3c0
    bl GXS_LoadBG2Char
    add r6, r6, #0x3c0
_02125468:
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    beq _02125488
    ldr r1, [r4, #0xf4]
    mov r2, r6
    mov r0, #2
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r6, r0
_02125488:
    ldr r1, [r4, #0xa0]
    mov r0, r8
    mov r2, r6
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0xac]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0xb8]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0xd0]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0xdc]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0xe8]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r6, r0
    ldr r0, [r4, #0x2c]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x30]
    ldr r7, [r4, #0xa0]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    strne r6, [r4, #0x34]
    ldr r0, [r4, #0x40]
    addne r6, r6, #0x580
    cmp r0, #0
    ldrne r0, [r4, #0x44]
    mov r1, #0
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    strne r6, [r4, #0x48]
    addne r6, r6, #0x580
    cmp r7, #0
    beq _02125568
    bl G2S_GetBG2CharPtr
    add r0, r6, r0
    str r0, [r4, #0x14]
    ldr r0, [r7, #0xc]
    ldr r2, [r7, #0x10]
    mov r1, r6
    add r0, r7, r0
    bl GXS_LoadBG2Char
    ldr r0, [r7, #0x10]
    add r6, r6, r0
_02125568:
    ldr r7, [r4, #0xac]
    cmp r7, #0
    beq _0212559C
    bl G2S_GetBG2CharPtr
    add r0, r6, r0
    str r0, [r4, #0x18]
    ldr r0, [r7, #0xc]
    ldr r2, [r7, #0x10]
    mov r1, r6
    add r0, r7, r0
    bl GXS_LoadBG2Char
    ldr r0, [r7, #0x10]
    add r6, r6, r0
_0212559C:
    ldr r7, [r4, #0xb8]
    cmp r7, #0
    beq _021255D0
    bl G2S_GetBG2CharPtr
    add r0, r6, r0
    str r0, [r4, #0x1c]
    ldr r0, [r7, #0xc]
    ldr r2, [r7, #0x10]
    mov r1, r6
    add r0, r7, r0
    bl GXS_LoadBG2Char
    ldr r0, [r7, #0x10]
    add r6, r6, r0
_021255D0:
    ldr r7, [r4, #0xd0]
    cmp r7, #0
    beq _02125604
    bl G2S_GetBG2CharPtr
    add r0, r6, r0
    str r0, [r4, #0x20]
    ldr r0, [r7, #0xc]
    ldr r2, [r7, #0x10]
    mov r1, r6
    add r0, r7, r0
    bl GXS_LoadBG2Char
    ldr r0, [r7, #0x10]
    add r6, r6, r0
_02125604:
    ldr r7, [r4, #0xdc]
    cmp r7, #0
    beq _02125638
    bl G2S_GetBG2CharPtr
    add r0, r6, r0
    str r0, [r4, #0x24]
    ldr r0, [r7, #0xc]
    ldr r2, [r7, #0x10]
    mov r1, r6
    add r0, r7, r0
    bl GXS_LoadBG2Char
    ldr r0, [r7, #0x10]
    add r6, r6, r0
_02125638:
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    ldrne r7, [r4, #0xf4]
    cmpne r7, #0
    beq _02125898
    bl G2S_GetBG2CharPtr
    add r0, r6, r0
    str r0, [r4, #0x28]
    ldr r0, [r7, #0xc]
    ldr r2, [r7, #0x10]
    mov r1, r6
    add r0, r7, r0
    bl GXS_LoadBG2Char
    b _02125898
_02125670:
    ldr r3, [r4, #0xc4]
    cmp r3, #0
    beq _02125690
    ldr r0, [r3, #0xc]
    ldr r2, [r3, #0x10]
    mov r1, r10
    add r0, r3, r0
    bl GXS_LoadBG0Scr
_02125690:
    ldr r2, [r4, #0x100]
    cmp r2, #0
    beq _021256C0
    ldr r0, [r2, #0xc]
    mov r1, #4
    add r0, r2, r0
    str r0, [sp]
    mov r2, r1
    mov r3, r1
    mov r0, #5
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_021256C0:
    ldr r2, [r4, #0x10c]
    cmp r2, #0
    beq _021256F0
    ldr r0, [r2, #0xc]
    mov r1, #4
    add r0, r2, r0
    str r0, [sp]
    mov r2, r1
    mov r3, r1
    mov r0, #0x17
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_021256F0:
    mov r0, r6
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _02125730
    ldr r1, [r4, #0x118]
    cmp r1, #0
    beq _02125730
    ldr r0, [r1, #0xc]
    mov r2, #0xf
    add r0, r1, r0
    str r0, [sp]
    mov r0, r6
    mov r1, #9
    mov r3, #2
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125730:
    mov r0, #1
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne _02125770
    ldr r1, [r4, #0x124]
    cmp r1, #0
    beq _02125770
    ldr r0, [r1, #0xc]
    mov r2, #0xf
    add r0, r1, r0
    str r0, [sp]
    mov r0, #0x11
    mov r1, #9
    mov r3, #2
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125770:
    mov r6, #0x800
    mov r0, r7
    mov r1, r6
    bl DC_FlushRange
    mov r0, r7
    mov r2, r6
    mov r1, #0
    bl GXS_LoadBG1Scr
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    bne _021257A8
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq _02125870
_021257A8:
    ldr r0, [r4, #0x54]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x58]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _021257EC
    ldr r0, [r4, #0x54]
    ldr r5, =gSubScreen0
    str r0, [sp]
    mov r0, #0
    mov r1, #9
    mov r2, #0xf
    mov r3, #2
    str r5, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_021257EC:
    ldr r0, [r4, #0x68]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x6c]
    cmpne r0, #0
    movne r1, #1
    cmp r1, #0
    beq _02125830
    ldr r0, [r4, #0x68]
    ldr r5, =gSubScreen0
    str r0, [sp]
    mov r0, #0x11
    mov r1, #9
    mov r2, #0xf
    mov r3, #2
    str r5, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125830:
    ldr r7, [r4, #0xe8]
    cmp r7, #0
    beq _02125870
    bl _Z14GetUserTeamIdxv
    ldr r1, [r7, #0xc]
    cmp r0, #0
    moveq r0, #2
    add r1, r7, r1
    str r1, [sp]
    ldr r5, =gSubScreen0
    movne r0, #0x18
    mov r1, #1
    mov r2, #6
    mov r3, #2
    str r5, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125870:
    ldr r6, =gSubScreen0
    mov r5, #0x800
    mov r0, r6
    mov r1, r5
    bl DC_FlushRange
    mov r0, r6
    mov r2, r5
    mov r1, #0
    bl GXS_LoadBG2Scr
    mov r10, #1
_02125898:
    ldr r1, [r4, #0x10]
    mov r0, r10
    add r1, r1, #1
    str r1, [r4, #0x10]
    add sp, sp, #8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

void CSubPlayScreenAction::uploadGoalCanvases(void)
{
    if (IsCanvasValid(&this->canvases[0]) && this->canvases[0].dirty) {
        this->canvases[0].dirty = false;
        GXS_LoadBG2Char(this->canvases[0].tile, this->canvases[0].offset, 0x580);
    }
    if (IsCanvasValid(&this->canvases[1]) && this->canvases[1].dirty) {
        this->canvases[1].dirty = false;
        GXS_LoadBG2Char(this->canvases[1].tile, this->canvases[1].offset, 0x580);
    }
}

#pragma optimization_level 2
#pragma opt_common_subs off
void CSubPlayScreenAction::drawTimer(int x, int y, const char *str)
{
    if (this->timerScreen == NULL) {
        return;
    }

    while (*str != '\0') {
        u16 *glyph;
        if (*str >= '0' && *str <= '9') {
            glyph = this->timerScreen + (*str - '0') * 4;
        } else if (*str == ':') {
            glyph = this->timerScreen + 40;
        } else {
            glyph = this->timerScreen;
        }
        Graphics::ScreenCopy(x, y, 2, 2, glyph, gSubScreen0);
        str++;
        x += 2;
    }
}
#pragma opt_common_subs reset

void CSubPlayScreenAction::drawScore(int x, int y, int score)
{
    u16 *subScr = gSubScreen0;
    if (this->scoreScreen == NULL) {
        return;
    }

    u16 *dst = (subScr + y * 32) + x;
    int rows = 6;
    while (rows > 0) {
        MIi_CpuClear16(0, dst, 22);
        rows--;
        dst += 32;
    }

    if (score > 99) {
        score = 99;
    }

    x += 6;
    if (score < 10) {
        x -= 3;
    }

    do {
        int digit = score % 10;
        Graphics::ScreenCopy(x, y, 5, 6, this->scoreScreen + digit * 30, subScr);
        score /= 10;
        x -= 6;
    } while (score > 0);
}
#pragma optimization_level reset

void CSubPlayScreenAction::drawFeverGauge(int x, int y, int level, int teamIdx)
{
    if (this->gaugeBgScreen != NULL) {
        Graphics::ScreenCopy(x, y, 15, 2, this->gaugeBgScreen + ((teamIdx * 15) << 1), gSubScreen0);
    }

    if (level >= 7) {
        return;
    }

    int barIdx;
    if (teamIdx == 0) {
        barIdx = 6 - level;
        x += 7;
    } else {
        barIdx = 13 - level;
    }
    Graphics::ScreenCopy(x, y, 8, 1, this->gaugeBarScreen + barIdx * 8, gSubScreen0);
}

#pragma opt_common_subs off
void CSubPlayScreenAction::updateTeamFooter(int gaugeX, int historyX, int teamIdx)
{
    int feverLevel;
    SCanvas *canvas = &this->canvases[teamIdx];
    feverLevel = gUtilGame->getFeverGaugeLevel(teamIdx);
    if (feverLevel == 0 && gPlayFeverActive[teamIdx] == 0) {
        Graphics::ScreenFill(gaugeX, 19, 15, 2, 0, gSubScreen0);
        int head = gUtilGame->getGoalHistoryHead(teamIdx);
        if (head != this->cachedValues[teamIdx + 4] || gUtilGame->isGoalHistoryDirty()) {
            this->cachedValues[teamIdx + 4] = head;
            this->updateGoalHistoryCanvas(canvas, teamIdx);
            gUtilGame->markEventSynced(FALSE);
        }
        Graphics::ScreenCopy(historyX, 19, canvas->width, canvas->height, canvas->screen, gSubScreen0);
    } else {
        Graphics::ScreenFill(historyX, 19, canvas->width, canvas->height, 0, gSubScreen0);
        this->drawFeverGauge(gaugeX, 19, feverLevel, teamIdx);
    }
}
#pragma opt_common_subs reset

#ifdef NONMATCHING
#pragma opt_common_subs off
void CSubPlayScreenAction::updateHud(void)
{
    int sec = gGameData.matchClockFrames / 30;
    if (this->cachedValues[0] != sec) {
        this->cachedValues[0] = sec;
        if (sec > 5999) {
            sec = 5999;
        }
        char buf[80];
        sprintf(buf, "%02d:%02d", sec / 60, sec % 60);
        this->drawTimer(11, 2, buf);
    }

    int period = gGameData.getMatchPeriod() - 1;
    if (this->cachedValues[1] != period) {
        this->cachedValues[1] = period;
        if (this->periodScreen != NULL) {
            Graphics::ScreenCopy(13, 0, 6, 2, this->periodScreen + period * 12, gSubScreen0);
        }
    }

    int score0 = gUtilGame->getTeamScore(0);
    if (this->cachedValues[2] != score0) {
        this->cachedValues[2] = score0;
        this->drawScore(2, 12, score0);
    }

    int score1 = gUtilGame->getTeamScore(1);
    if (this->cachedValues[3] != score1) {
        this->cachedValues[3] = score1;
        this->drawScore(19, 12, score1);
    }

    this->updateTeamFooter(0, 2, 0);
    this->updateTeamFooter(17, 19, 1);

    DrawWirelessSignalIcon(30, 0, this->signalScreen, gSubScreen0);
}
#pragma opt_common_subs reset
#else
extern "C" {
void _ZN20CSubPlayScreenAction9drawTimerEiiPKc(void);
void _ZN9CUtilGame12getTeamScoreEi(void);
void _ZN20CSubPlayScreenAction9drawScoreEiii(void);
void _ZN20CSubPlayScreenAction16updateTeamFooterEiii(void);
void _Z22DrawWirelessSignalIconiiPvPt(void);
extern char sActionTimerFmt[];
}
asm void CSubPlayScreenAction::updateHud(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x58
    ldr r4, =gGameData
    mov r6, r0
    ldr r2, [r4]
    ldr r0, =0x88888889
    ldr r1, [r6, #0x7c]
    umull r0, r12, r2, r0
    mov r12, r12, lsr #4
    cmp r1, r12
    beq _02125D50
    ldr r0, =0x0000176F
    ldr r1, =0x88888889
    str r12, [r6, #0x7c]
    cmp r12, r0
    movgt r12, r0
    smull r0, r3, r1, r12
    smull r0, r2, r1, r12
    mov lr, r12, lsr #0x1f
    add r3, r12, r3
    add r3, lr, r3, asr #5
    mov r1, #0x3c
    smull r3, r0, r1, r3
    add r5, sp, #8
    add r2, r12, r2
    ldr r1, =sActionTimerFmt
    mov r0, r5
    add r2, lr, r2, asr #5
    sub r3, r12, r3
    bl sprintf
    mov r0, r6
    mov r3, r5
    mov r1, #0xb
    mov r2, #2
    bl _ZN20CSubPlayScreenAction9drawTimerEiiPKc
_02125D50:
    ldrb r0, [r4, #0x8f]
    cmp r0, #2
    movls r1, #1
    bls _02125DC0
    cmp r0, #3
    blo _02125D74
    cmp r0, #5
    movls r1, #2
    bls _02125DC0
_02125D74:
    ldrb r0, [r4, #0x8f]
    cmp r0, #6
    blo _02125D8C
    cmp r0, #8
    movls r1, #3
    bls _02125DC0
_02125D8C:
    ldrb r0, [r4, #0x8f]
    cmp r0, #9
    blo _02125DA4
    cmp r0, #0xb
    movls r1, #4
    bls _02125DC0
_02125DA4:
    ldrb r0, [r4, #0x8f]
    cmp r0, #0xc
    blo _02125DBC
    cmp r0, #0xe
    movls r1, #5
    bls _02125DC0
_02125DBC:
    mvn r1, #0
_02125DC0:
    ldr r0, [r6, #0x80]
    sub r3, r1, #1
    cmp r0, r3
    ldrne r1, [r6, #0x14]
    strne r3, [r6, #0x80]
    cmpne r1, #0
    beq _02125E04
    mov r2, #6
    mul r0, r3, r2
    add r0, r1, r0, lsl #2
    ldr r4, =gSubScreen0
    str r0, [sp]
    mov r0, #0xd
    mov r1, #0
    mov r3, #2
    str r4, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
_02125E04:
    ldr r0, =gUtilGame
    mov r1, #0
    ldr r0, [r0]
    bl _ZN9CUtilGame12getTeamScoreEi
    ldr r1, [r6, #0x84]
    mov r3, r0
    cmp r1, r3
    beq _02125E38
    mov r0, r6
    mov r1, #2
    mov r2, #0xc
    str r3, [r6, #0x84]
    bl _ZN20CSubPlayScreenAction9drawScoreEiii
_02125E38:
    ldr r0, =gUtilGame
    mov r1, #1
    ldr r0, [r0]
    bl _ZN9CUtilGame12getTeamScoreEi
    ldr r1, [r6, #0x88]
    mov r3, r0
    cmp r1, r3
    beq _02125E6C
    mov r0, r6
    mov r1, #0x13
    mov r2, #0xc
    str r3, [r6, #0x88]
    bl _ZN20CSubPlayScreenAction9drawScoreEiii
_02125E6C:
    mov r4, #0
    mov r0, r6
    mov r1, r4
    mov r3, r4
    mov r2, #2
    bl _ZN20CSubPlayScreenAction16updateTeamFooterEiii
    mov r0, r6
    mov r1, #0x11
    mov r2, #0x13
    mov r3, #1
    bl _ZN20CSubPlayScreenAction16updateTeamFooterEiii
    ldr r2, [r6, #0x28]
    ldr r3, =gSubScreen0
    mov r1, r4
    mov r0, #0x1e
    bl _Z22DrawWirelessSignalIconiiPvPt
    add sp, sp, #0x58
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#pragma optimization_level 2
void CSubPlayScreenAction::init(void)
{
    this->screenState = 0;
    for (int i = 0; i < 6; i++) {
        this->cachedValues[i] = -1;
    }

    this->periodScreen = NULL;
    this->timerScreen = NULL;
    this->scoreScreen = NULL;
    this->gaugeBgScreen = NULL;
    this->gaugeBarScreen = NULL;
    this->signalScreen = NULL;

    ClearCanvases(this->canvases, 4);

    if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
        if (IsPlayCustomTeam(0)) {
            CreateCanvas(&this->canvases[2], 15, 2);
        }
        if (IsPlayCustomTeam(1)) {
            CreateCanvas(&this->canvases[3], 15, 2);
        }
    }

    CreateCanvas(&this->canvases[0], 11, 4);
    CreateCanvas(&this->canvases[1], 11, 4);

    this->loadFiles(1);
}
#pragma optimization_level reset

void CSubPlayScreenAction::update(BOOL param)
{
    (void)param;

    if (this->screenManager->getCurSceneMain() == SCENE_PLAY_END_GAME) {
        return;
    }

    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 15)) {
            switch (this->loadPhase) {
            case 1:
                this->loadFiles(2);
                break;
            case 2:
                this->unpackFiles();
                this->screenState = 2;
                this->setupStep = 0;
                break;
            }
        }
        break;
    case 3:
        this->updateHud();
        break;
    }
}

void CSubPlayScreenAction::updateLate(void)
{
    if (this->screenManager->getCurSceneMain() == SCENE_PLAY_END_GAME) {
        return;
    }

    switch (this->screenState) {
    case 2:
        if (this->setupGraphics()) {
            this->freeFiles();
            if (gGameData.isWirelessMatch != 0) {
                G2S_SetWnd0Position(240, 0, 255, 15);
                GXS_SetVisibleWnd(GX_WNDMASK_W0);
                G2S_SetWnd0InsidePlane(GX_WND_PLANEMASK_BG0 | GX_WND_PLANEMASK_BG1 | GX_WND_PLANEMASK_BG2 | GX_WND_PLANEMASK_BG3, FALSE);
                G2S_SetWndOutsidePlane(GX_WND_PLANEMASK_BG0 | GX_WND_PLANEMASK_BG1 | GX_WND_PLANEMASK_BG2 | GX_WND_PLANEMASK_BG3, TRUE);
            }
            this->fadeIn();
            this->screenState = 3;
        }
        break;
    case 3:
        this->uploadGoalCanvases();
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
        break;
    }
}

void CSubPlayScreenAction::close(void)
{
    if (gGameData.isWirelessMatch != 0) {
        GXS_SetVisibleWnd(GX_WNDMASK_NONE);
    }

    Archive::Close(this->files, 15);
    this->freeFiles();
    FreeCanvases(this->canvases, 4);
}
