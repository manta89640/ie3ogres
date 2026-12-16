// clang-format off
#include "playscreen/CSubPlayScreenPeriodNormal.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "graphics.hpp"
#include "init/arm9_init.hpp"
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

static const SPlaySfpEntry sPeriodPackEntries[] = {
    { "mgu_s00.pac", 1 },
    { "rst_dn_s01.pac", 2 },
    { "rst_up_bg01.pac", 3 },
    { "rst_up_pk01.pac", 4 },
    { "rst_up_t01.pac", 5 },
    { "wc_level.pac", 6 },
    { NULL, 0 },
};

static inline BOOL isCanvasValid(const SCanvas *canvas)
{
    if (canvas->screen != NULL && canvas->tile != NULL) {
        return TRUE;
    }
    return FALSE;
}

void CSubPlayScreenPeriodNormal::loadFiles(int phase)
{
    this->loadPhase = phase;

    switch (phase) {
    case 1:
        LoadPlayPic2d("SPSPrd.SPF_", &this->files[0]);
        LoadPlayTeamPic2d("mgu_tu.pkh", &this->files[11]);
        LoadPlayTeamPic2d("mgu_td.pkh", &this->files[12]);

        if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
            if (IsPlayCustomTeam(0)) {
                RenderPlayCustomTeamName(&this->teamNameCanvas[0], 0);
            }
            if (IsPlayCustomTeam(1)) {
                RenderPlayCustomTeamName(&this->teamNameCanvas[1], 1);
            }
        }
        break;
    case 2: {
        s32 offset;
        size_t size;

        gLogicThink.getTeamInfo(0);
        int code = GetPlayTeamEmblemId(0);
        if (Archive::PackHeaderGetOffsetAndSize(this->files[11].data, code, &offset, &size)) {
            LoadPlayTeamPic2dEx("mgu_tu.pkb", &this->files[7], offset, size, true);
        }
        if (!IsPlayCustomTeam(0)) {
            if (Archive::PackHeaderGetOffsetAndSize(this->files[12].data, code, &offset, &size)) {
                LoadPlayTeamPic2dEx("mgu_td.pkb", &this->files[9], offset, size, true);
            }
        }

        gLogicThink.getTeamInfo(1);
        code = GetPlayTeamEmblemId(1);
        if (Archive::PackHeaderGetOffsetAndSize(this->files[11].data, code, &offset, &size)) {
            LoadPlayTeamPic2dEx("mgu_tu.pkb", &this->files[8], offset, size, true);
        }
        if (!IsPlayCustomTeam(1)) {
            if (Archive::PackHeaderGetOffsetAndSize(this->files[12].data, code, &offset, &size)) {
                LoadPlayTeamPic2dEx("mgu_td.pkb", &this->files[10], offset, size, true);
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

void CSubPlayScreenPeriodNormal::unpackFiles(void)
{
    UnpackPlaySfp(this->files[0].data, this->files, sPeriodPackEntries);
}

void CSubPlayScreenPeriodNormal::freeFiles(void)
{
    for (int i = 0; i < 13; i++) {
        Archive::Deallocate(&this->files[i]);
    }
    FreeCanvases(this->teamNameCanvas, 2);
}

#ifdef NONMATCHING
BOOL CSubPlayScreenPeriodNormal::setupGraphics(void)
{
    SetupPlaySubBg(this->files[3].data, -1, 1);

    int tileOffset = SetupPlaySubBg(this->files[5].data, 0, 2);
    tileOffset = SetupPlaySubBg(this->files[7].data, tileOffset, 3);
    tileOffset = SetupPlaySubBg(this->files[8].data, tileOffset, 4);
    if (!IsPlayCustomTeam(0)) {
        tileOffset = SetupPlaySubBg(this->files[9].data, tileOffset, 5);
    }
    if (!IsPlayCustomTeam(1)) {
        tileOffset = SetupPlaySubBg(this->files[10].data, tileOffset, 6);
    }
    tileOffset = SetupPlaySubBg(this->files[1].data, tileOffset, 7);
    tileOffset = SetupPlaySubBg(this->files[2].data, tileOffset, 8);
    SetupPlaySubBg(this->files[4].data, tileOffset, 9);

    SBgPacHeader *debugFont = static_cast<SBgPacHeader *>(gDebugFont.data);
    tileOffset = (debugFont->charSize >> 5) - 1;
    if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
        if (IsPlayCustomTeam(0) && isCanvasValid(&this->teamNameCanvas[0])) {
            FillCanvasScreen(this->teamNameCanvas[0].screen, 12, 2);
            tileOffset = Graphics::SetupScreen(this->teamNameCanvas[0].screen, 48, tileOffset + 1, 0);
        }
        if (IsPlayCustomTeam(1) && isCanvasValid(&this->teamNameCanvas[1])) {
            FillCanvasScreen(this->teamNameCanvas[1].screen, 12, 2);
            tileOffset = Graphics::SetupScreen(this->teamNameCanvas[1].screen, 48, tileOffset + 1, 0);
        }
    }
    if (gGameData.isWirelessMatch != 0) {
        SetupPlaySubBg(this->files[6].data, tileOffset, 10);
    }

    Graphics::LoadBGPaletteSub();

    Graphics::LoadBGXCharSub(0, this->files[3].data, 0);

    MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

    u32 charOffset = Graphics::LoadBGXCharSub(1, this->files[5].data, 0x20);
    charOffset = Graphics::LoadBGXCharSub(1, this->files[7].data, charOffset);
    charOffset = Graphics::LoadBGXCharSub(1, this->files[8].data, charOffset);
    if (!IsPlayCustomTeam(0)) {
        charOffset = Graphics::LoadBGXCharSub(1, this->files[9].data, charOffset);
    }
    if (!IsPlayCustomTeam(1)) {
        charOffset = Graphics::LoadBGXCharSub(1, this->files[10].data, charOffset);
    }
    charOffset = Graphics::LoadBGXCharSub(1, this->files[1].data, charOffset);
    charOffset = Graphics::LoadBGXCharSub(1, this->files[2].data, charOffset);
    Graphics::LoadBGXCharSub(1, this->files[4].data, charOffset);

    debugFont = static_cast<SBgPacHeader *>(gDebugFont.data);
    GXS_LoadBG2Char(reinterpret_cast<u8 *>(debugFont) + debugFont->charOffset, 0, debugFont->charSize);
    charOffset = debugFont->charSize;

    if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
        if (IsPlayCustomTeam(0) && isCanvasValid(&this->teamNameCanvas[0])) {
            GXS_LoadBG2Char(this->teamNameCanvas[0].tile, charOffset, 0x300);
            charOffset += 0x300;
        }
        if (IsPlayCustomTeam(1) && isCanvasValid(&this->teamNameCanvas[1])) {
            GXS_LoadBG2Char(this->teamNameCanvas[1].tile, charOffset, 0x300);
            charOffset += 0x300;
        }
    }

    if (gGameData.isWirelessMatch != 0) {
        charOffset = Graphics::LoadBGXCharSub(2, this->files[6].data, charOffset);
    }

    SBgPacHeader *wcPac = static_cast<SBgPacHeader *>(this->files[6].data);
    if (wcPac != NULL) {
        this->wirelessIconScreen = reinterpret_cast<u8 *>(G2S_GetBG2CharPtr()) + charOffset;
        GXS_LoadBG2Char(reinterpret_cast<u8 *>(wcPac) + wcPac->screenOffset, charOffset, wcPac->screenSize);
    }

    SBgPacHeader *bg0Pac = static_cast<SBgPacHeader *>(this->files[3].data);
    if (bg0Pac != NULL) {
        GXS_LoadBG0Scr(reinterpret_cast<u8 *>(bg0Pac) + bg0Pac->screenOffset, 0, bg0Pac->screenSize);
    }

    SBgPacHeader *titlePac = static_cast<SBgPacHeader *>(this->files[5].data);
    int bannerIdx = (gGameData.matchSubPhase != 0) ? 4 : (gGameData.getMatchPeriod() - 1);
    if (titlePac != NULL) {
        u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(titlePac) + titlePac->screenOffset);
        Graphics::ScreenCopy(7, 0, 18, 4, &scr[bannerIdx * 72], gSubScreen1);
    }

    SBgPacHeader *emblem0 = static_cast<SBgPacHeader *>(this->files[7].data);
    if (emblem0 != NULL) {
        u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(emblem0) + emblem0->screenOffset);
        Graphics::ScreenCopy(5, 4, 4, 4, scr, gSubScreen1);
    }

    SBgPacHeader *emblem1 = static_cast<SBgPacHeader *>(this->files[8].data);
    if (emblem1 != NULL) {
        u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(emblem1) + emblem1->screenOffset);
        Graphics::ScreenCopy(23, 4, 4, 4, scr, gSubScreen1);
    }

    if (!IsPlayCustomTeam(0)) {
        SBgPacHeader *name0 = static_cast<SBgPacHeader *>(this->files[9].data);
        if (name0 != NULL) {
            u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(name0) + name0->screenOffset);
            Graphics::ScreenCopy(0, 9, 15, 2, scr, gSubScreen1);
        }
    }

    if (!IsPlayCustomTeam(1)) {
        SBgPacHeader *name1 = static_cast<SBgPacHeader *>(this->files[10].data);
        if (name1 != NULL) {
            u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(name1) + name1->screenOffset);
            Graphics::ScreenCopy(17, 9, 15, 2, scr, gSubScreen1);
        }
    }

    this->drawScoreNumber(2, 12, gUtilGame->getTeamScore(0));
    this->drawScoreNumber(19, 12, gUtilGame->getTeamScore(1));

    if (IsPlayPeriodPk()) {
        SPkState pkState;
        gUtilGame->getPkState(&pkState);
        this->drawPkScoreNumber(5, 20, pkState.score[0]);
        this->drawPkScoreNumber(23, 20, pkState.score[1]);

        SBgPacHeader *pkLabel = static_cast<SBgPacHeader *>(this->files[4].data);
        if (pkLabel != NULL) {
            u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(pkLabel) + pkLabel->screenOffset);
            Graphics::ScreenCopy(13, 20, 6, 4, scr, gSubScreen1);
        }
    }

    DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
    GXS_LoadBG1Scr(gSubScreen1, 0, sizeof(gSubScreen1));

    if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
        if (IsPlayCustomTeam(0) && isCanvasValid(&this->teamNameCanvas[0])) {
            Graphics::ScreenCopy(1, 9, 12, 2, this->teamNameCanvas[0].screen, gSubScreen0);
        }
        if (IsPlayCustomTeam(1) && isCanvasValid(&this->teamNameCanvas[1])) {
            Graphics::ScreenCopy(19, 9, 12, 2, this->teamNameCanvas[1].screen, gSubScreen0);
        }
    }

    DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
    GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
    return TRUE;
}
#else
extern "C" void _Z16IsLocalLinkMatchv(void);
extern "C" void _Z16IsPlayCustomTeami(void);
extern "C" void _Z14SetupPlaySubBgPvii(void);
extern "C" void _Z16FillCanvasScreenPtii(void);
extern "C" void _ZN8Graphics11SetupScreenEPvmii(void);
extern "C" void _ZN8Graphics16LoadBGPaletteSubEv(void);
extern "C" void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
extern "C" void _ZN8Graphics10ScreenCopyEiiiiPtS0_(void);
extern "C" void _ZN9CUtilGame12getTeamScoreEi(void);
extern "C" void _Z14IsPlayPeriodPkv(void);
extern "C" void _ZN9CUtilGame10getPkStateEP8SPkState(void);
extern "C" void _ZN26CSubPlayScreenPeriodNormal15drawScoreNumberEiii(void);
extern "C" void _ZN26CSubPlayScreenPeriodNormal17drawPkScoreNumberEiii(void);

asm BOOL CSubPlayScreenPeriodNormal::setupGraphics(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x20
    mov r4, r0
    ldr r0, [r4, #0x60]
    mov r2, #1
    mvn r1, #0
    ldr r7, =gSubScreen1
    ldr r5, =gGameData
    mov r8, r2
    bl _Z14SetupPlaySubBgPvii
    mov r11, #0
    ldr r0, [r4, #0x78]
    mov r1, r11
    mov r2, #2
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0x90]
    mov r2, #3
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0x9c]
    mov r2, #4
    bl _Z14SetupPlaySubBgPvii
    mov r6, r0
    mov r0, r11
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne skip_name0_bg
    ldr r0, [r4, #0xa8]
    mov r1, r6
    mov r2, #5
    bl _Z14SetupPlaySubBgPvii
    mov r6, r0
skip_name0_bg:
    mov r0, #1
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne skip_name1_bg
    ldr r0, [r4, #0xb4]
    mov r1, r6
    mov r2, #6
    bl _Z14SetupPlaySubBgPvii
    mov r6, r0
skip_name1_bg:
    ldr r0, [r4, #0x48]
    mov r1, r6
    mov r2, #7
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0x54]
    mov r2, #8
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0x6c]
    mov r2, #9
    bl _Z14SetupPlaySubBgPvii
    ldr r0, =gDebugFont
    ldr r1, [r0]
    ldrb r0, [r5, #0x1a]
    ldr r1, [r1, #0x18]
    cmp r0, #0
    mov r0, r1, lsr #5
    sub r6, r0, #1
    bne setup_custom_scr
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq skip_custom_scr
setup_custom_scr:
    mov r9, #0
    mov r0, r9
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    beq custom_scr_t1
    ldr r0, [r4, #0x14]
    cmp r0, #0
    ldrne r0, [r4, #0x18]
    cmpne r0, #0
    movne r9, #1
    cmp r9, #0
    beq custom_scr_t1
    ldr r0, [r4, #0x14]
    mov r1, #0xc
    mov r2, #2
    bl _Z16FillCanvasScreenPtii
    ldr r0, [r4, #0x14]
    add r2, r6, #1
    mov r1, #0x30
    mov r3, #0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r6, r0
custom_scr_t1:
    mov r0, r8
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    beq skip_custom_scr
    ldr r0, [r4, #0x28]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x2c]
    cmpne r0, #0
    movne r1, r8
    cmp r1, #0
    beq skip_custom_scr
    ldr r0, [r4, #0x28]
    mov r1, #0xc
    mov r2, #2
    bl _Z16FillCanvasScreenPtii
    ldr r0, [r4, #0x28]
    add r2, r6, #1
    mov r1, #0x30
    mov r3, #0
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r6, r0
skip_custom_scr:
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    beq load_palettes
    ldr r0, [r4, #0x84]
    mov r1, r6
    mov r2, #0xa
    bl _Z14SetupPlaySubBgPvii
load_palettes:
    bl _ZN8Graphics16LoadBGPaletteSubEv
    ldr r1, [r4, #0x60]
    mov r0, r11
    mov r2, r11
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    bl G2S_GetBG1CharPtr
    mov r6, #0x20
    mov r1, r0
    mov r0, r11
    mov r2, r6
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r6
    bl DC_FlushRange
    ldr r1, [r4, #0x78]
    mov r2, r6
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0x90]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0x9c]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r9, r0
    mov r0, r11
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne skip_name0_chr
    ldr r1, [r4, #0xa8]
    mov r0, r8
    mov r2, r9
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r9, r0
skip_name0_chr:
    mov r0, r8
    mov r6, #0xc
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne skip_name1_chr
    ldr r1, [r4, #0xb4]
    mov r0, r8
    mov r2, r9
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r9, r0
skip_name1_chr:
    ldr r1, [r4, #0x48]
    mov r0, r8
    mov r2, r9
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0x54]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0x6c]
    mov r0, r8
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    ldr r0, =gDebugFont
    mov r1, #0
    ldr r10, [r0]
    ldr r0, [r10, #0x14]
    ldr r2, [r10, #0x18]
    add r0, r10, r0
    bl GXS_LoadBG2Char
    ldrb r0, [r5, #0x1a]
    ldr r9, [r10, #0x18]
    cmp r0, #0
    bne setup_custom_chr
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq skip_custom_chr
setup_custom_chr:
    mov r10, #0
    mov r0, r10
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    beq custom_chr_t1
    ldr r0, [r4, #0x14]
    cmp r0, #0
    ldrne r0, [r4, #0x18]
    cmpne r0, #0
    movne r10, #1
    cmp r10, #0
    beq custom_chr_t1
    ldr r0, [r4, #0x18]
    mov r1, r9
    mov r2, #0x300
    bl GXS_LoadBG2Char
    add r9, r9, #0x300
custom_chr_t1:
    mov r0, r8
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    beq skip_custom_chr
    ldr r0, [r4, #0x28]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x2c]
    cmpne r0, #0
    movne r1, r8
    cmp r1, #0
    beq skip_custom_chr
    ldr r0, [r4, #0x2c]
    mov r1, r9
    mov r2, #0x300
    bl GXS_LoadBG2Char
    add r9, r9, #0x300
skip_custom_chr:
    ldrb r0, [r5, #0x1a]
    cmp r0, #0
    beq check_wc_scr
    ldr r1, [r4, #0x84]
    mov r2, r9
    mov r0, #2
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r9, r0
check_wc_scr:
    ldr r10, [r4, #0x84]
    cmp r10, #0
    beq check_bg0_scr
    bl G2S_GetBG2CharPtr
    add r0, r9, r0
    str r0, [r4, #0x10]
    ldr r0, [r10, #0xc]
    ldr r2, [r10, #0x10]
    mov r1, r9
    add r0, r10, r0
    bl GXS_LoadBG2Char
check_bg0_scr:
    ldr r1, [r4, #0x60]
    cmp r1, #0
    beq check_banner
    ldr r0, [r1, #0xc]
    ldr r2, [r1, #0x10]
    add r0, r1, r0
    mov r1, #0
    bl GXS_LoadBG0Scr
check_banner:
    ldrb r0, [r5, #0x8c]
    ldr r10, [r4, #0x78]
    cmp r0, #0
    movne r1, #4
    bne copy_banner
    ldrb r0, [r5, #0x8f]
    cmp r0, #2
    movls r0, #1
    bls banner_idx_ready
    cmp r0, #3
    blo check_p3
    cmp r0, #5
    movls r0, #2
    bls banner_idx_ready
check_p3:
    ldrb r0, [r5, #0x8f]
    cmp r0, #6
    blo check_p4
    cmp r0, #8
    movls r0, #3
    bls banner_idx_ready
check_p4:
    ldrb r0, [r5, #0x8f]
    cmp r0, #9
    blo check_p5
    cmp r0, #0xb
    movls r0, #4
    bls banner_idx_ready
check_p5:
    ldrb r0, [r5, #0x8f]
    cmp r0, #0xc
    blo banner_invalid
    cmp r0, #0xe
    movls r0, #5
    bls banner_idx_ready
banner_invalid:
    mvn r0, #0
banner_idx_ready:
    sub r1, r0, #1
copy_banner:
    cmp r10, #0
    beq copy_emblem0
    mov r2, #0x12
    mul r0, r1, r2
    ldr r1, [r10, #0xc]
    mov r3, #4
    add r1, r10, r1
    add r0, r1, r0, lsl #3
    str r0, [sp]
    mov r0, #7
    mov r1, #0
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_emblem0:
    ldr r2, [r4, #0x90]
    cmp r2, #0
    beq copy_emblem1
    ldr r0, [r2, #0xc]
    mov r1, #4
    add r0, r2, r0
    str r0, [sp]
    mov r2, r1
    mov r3, r1
    mov r0, #5
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_emblem1:
    ldr r2, [r4, #0x9c]
    cmp r2, #0
    beq copy_name0
    ldr r0, [r2, #0xc]
    mov r1, #4
    add r0, r2, r0
    str r0, [sp]
    mov r2, r1
    mov r3, r1
    mov r0, #0x17
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_name0:
    mov r0, r11
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne copy_name1
    ldr r1, [r4, #0xa8]
    cmp r1, #0
    beq copy_name1
    ldr r0, [r1, #0xc]
    mov r2, #0xf
    add r0, r1, r0
    str r0, [sp]
    mov r0, r11
    mov r1, #9
    mov r3, #2
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_name1:
    mov r0, #1
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    bne draw_scores
    ldr r1, [r4, #0xb4]
    cmp r1, #0
    beq draw_scores
    ldr r0, [r1, #0xc]
    mov r2, #0xf
    add r0, r1, r0
    str r0, [sp]
    mov r0, #0x11
    mov r1, #9
    mov r3, #2
    str r7, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
draw_scores:
    ldr r9, =gUtilGame
    mov r1, #0
    ldr r0, [r9]
    bl _ZN9CUtilGame12getTeamScoreEi
    mov r3, r0
    mov r0, r4
    mov r2, r6
    mov r1, #2
    bl _ZN26CSubPlayScreenPeriodNormal15drawScoreNumberEiii
    ldr r0, [r9]
    mov r1, #1
    bl _ZN9CUtilGame12getTeamScoreEi
    mov r3, r0
    mov r2, r6
    mov r0, r4
    mov r1, #0x13
    bl _ZN26CSubPlayScreenPeriodNormal15drawScoreNumberEiii
    bl _Z14IsPlayPeriodPkv
    cmp r0, #0
    beq flush_bg1
    ldr r0, [r9]
    add r1, sp, #8
    ldr r9, =gSubScreen1
    bl _ZN9CUtilGame10getPkStateEP8SPkState
    mov r6, #0x14
    ldr r3, [sp, #8]
    mov r0, r4
    mov r2, r6
    mov r1, #5
    bl _ZN26CSubPlayScreenPeriodNormal17drawPkScoreNumberEiii
    ldr r3, [sp, #0xc]
    mov r0, r4
    mov r1, #0x17
    mov r2, r6
    bl _ZN26CSubPlayScreenPeriodNormal17drawPkScoreNumberEiii
    ldr r1, [r4, #0x6c]
    cmp r1, #0
    beq flush_bg1
    ldr r0, [r1, #0xc]
    mov r2, #6
    add r0, r1, r0
    str r0, [sp]
    mov r1, r6
    mov r0, #0xd
    mov r3, #4
    str r9, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
flush_bg1:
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
    bne copy_custom_names
    bl _Z16IsLocalLinkMatchv
    cmp r0, #0
    beq flush_bg2
copy_custom_names:
    mov r5, #0
    mov r0, r5
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    beq copy_custom_t1
    ldr r0, [r4, #0x14]
    cmp r0, #0
    ldrne r0, [r4, #0x18]
    cmpne r0, #0
    movne r5, #1
    cmp r5, #0
    beq copy_custom_t1
    ldr r0, [r4, #0x14]
    ldr r5, =gSubScreen0
    str r0, [sp]
    mov r0, #1
    mov r1, #9
    mov r2, #0xc
    mov r3, #2
    str r5, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
copy_custom_t1:
    mov r0, r8
    bl _Z16IsPlayCustomTeami
    cmp r0, #0
    beq flush_bg2
    ldr r0, [r4, #0x28]
    mov r1, #0
    cmp r0, #0
    ldrne r0, [r4, #0x2c]
    cmpne r0, #0
    movne r1, r8
    cmp r1, #0
    beq flush_bg2
    ldr r0, [r4, #0x28]
    ldr r4, =gSubScreen0
    str r0, [sp]
    mov r0, #0x13
    mov r1, #9
    mov r2, #0xc
    mov r3, #2
    str r4, [sp, #4]
    bl _ZN8Graphics10ScreenCopyEiiiiPtS0_
flush_bg2:
    ldr r5, =gSubScreen0
    mov r4, #0x800
    mov r0, r5
    mov r1, r4
    bl DC_FlushRange
    mov r0, r5
    mov r2, r4
    mov r1, #0
    bl GXS_LoadBG2Scr
    mov r0, #1
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#pragma optimization_level 2
void CSubPlayScreenPeriodNormal::drawScoreNumber(int x, int y, int value)
{
    SBgPacHeader *pac = static_cast<SBgPacHeader *>(this->files[1].data);
    u16 *screen = gSubScreen1;
    if (pac == NULL) {
        return;
    }

    u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    u16 *dst = screen + y * 32 + x;
    int rows = 6;
    while (rows > 0) {
        MIi_CpuClear16(0, dst, 22);
        rows--;
        dst += 32;
    }

    if (value > 99) {
        value = 99;
    }

    x += 6;
    if (value < 10) {
        x -= 3;
    }

    do {
        Graphics::ScreenCopy(x, y, 5, 6, &scr[(value % 10) * 30], screen);
        value /= 10;
        x -= 6;
    } while (value > 0);
}

void CSubPlayScreenPeriodNormal::drawPkScoreNumber(int x, int y, int value)
{
    SBgPacHeader *pac = static_cast<SBgPacHeader *>(this->files[2].data);
    u16 *screen = gSubScreen1;
    if (pac == NULL) {
        return;
    }

    u16 *scr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(pac) + pac->screenOffset);
    u16 *dst = screen + y * 32 + x;
    int rows = 3;
    while (rows > 0) {
        MIi_CpuClear16(0, dst, 8);
        rows--;
        dst += 32;
    }

    if (value > 99) {
        value = 99;
    }

    x += 2;
    if (value < 10) {
        x -= 1;
    }

    do {
        Graphics::ScreenCopy(x, y, 2, 3, &scr[(value % 10) * 6], screen);
        value /= 10;
        x -= 2;
    } while (value > 0);
}
#pragma optimization_level reset

void CSubPlayScreenPeriodNormal::update(int param)
{
    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 13)) {
            switch (this->loadPhase) {
            case 1:
                this->loadFiles(2);
                break;
            case 2:
                Archive::Deallocate(&this->files[11]);
                Archive::Deallocate(&this->files[12]);
                this->unpackFiles();
                this->screenState = 2;
                break;
            }
        }
        break;
    case 3:
        DrawWirelessSignalIcon(30, 0, this->wirelessIconScreen, gSubScreen0);
        break;
    }
}

void CSubPlayScreenPeriodNormal::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        if (this->setupGraphics()) {
            this->fadeIn();
            this->freeFiles();
            this->screenState = 3;
        }
        break;
    case 3:
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        GXS_LoadBG2Scr(gSubScreen0, 0, sizeof(gSubScreen0));
        break;
    }
}

void CSubPlayScreenPeriodNormal::init(void)
{
    this->screenState = 0;
    this->wirelessIconScreen = NULL;
    MI_CpuFill8(this->files, 0, sizeof(this->files));
    ClearCanvases(this->teamNameCanvas, 2);

    if (!IsPlayPeriodValid()) {
        return;
    }

    if (gGameData.isWirelessMatch != 0 || IsLocalLinkMatch()) {
        if (IsPlayCustomTeam(0)) {
            CreateCanvas(&this->teamNameCanvas[0], 12, 2);
        }
        if (IsPlayCustomTeam(1)) {
            CreateCanvas(&this->teamNameCanvas[1], 12, 2);
        }
    }

    this->loadFiles(1);
}

void CSubPlayScreenPeriodNormal::close(void)
{
    Archive::Close(this->files, 13);
    this->freeFiles();
}
