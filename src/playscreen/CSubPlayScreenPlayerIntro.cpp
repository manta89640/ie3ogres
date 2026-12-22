// clang-format off
#include "playscreen/CSubPlayScreenPlayerIntro.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "CAllocator.hpp"
#include "CBgMenuManager.hpp"
#include "CFontManager.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "Canvas.hpp"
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

struct SPIntroUnitEntry {
    u8 role;
    u8 x;
    u8 y;
    s8 dx;
    s8 dy;
    u8 duration;
    u8 sortOrder;
};

struct SPIntroData {
    u8 header[0x2A];
    SPIntroUnitEntry entries[6];
    u8 tail[0x0C];
};

static const SPlaySfpEntry sPlayerIntroPackEntries[] = {
    { "po_b00.pac", 1 },
    { "po_i00.pac", 3 },
    { "wc_level.pac", 2 },
    { NULL, 0 },
};

int CSubPlayScreenPlayerIntro::signal(int sig)
{
    switch (sig) {
    case 1:
        this->introMode = 1;
        this->screenState = 4;
        break;
    case 2:
        this->introMode = 2;
        this->screenState = 4;
        break;
    case 3:
        this->setupPlayerAnimations();
        this->animState = 4;
        this->animTimer = 0;
        break;
    case 5:
    case 6:
        this->screenState = 0;
        break;
    }

    return 0;
}

void CSubPlayScreenPlayerIntro::buildPlayerSlots(void)
{
    int sortOrder[6];

    MI_CpuFill8(this->slots, 0, sizeof(this->slots));

    SPIntroData *introData = static_cast<SPIntroData *>(this->files[23].data);
    if (introData == NULL) {
        return;
    }

    int teamIdx = this->introMode - 1;
    int count = 0;
    SPIntroUnitEntry *entry = introData->entries;
    for (int i = 0; i < 6; i++, entry++) {
        if (entry->role != 0) {
            Unit *unit = FindFieldUnitByRole(teamIdx, entry->role, 0);
            if (unit != NULL) {
                this->slots[count].unitNo = unit->getRawUnitId();
                this->slots[count].entryIdx = i;
                sortOrder[count] = entry->sortOrder;
                count++;
            }
        }
    }

    for (int i = 0; i < count - 1; i++) {
        for (int j = i + 1; j < count; j++) {
            if (sortOrder[i] > sortOrder[j]) {
                int tmpOrder = sortOrder[i];
                sortOrder[i] = sortOrder[j];
                sortOrder[j] = tmpOrder;

                u16 tmpUnit = this->slots[i].unitNo;
                u16 tmpIdx = this->slots[i].entryIdx;
                this->slots[i].unitNo = this->slots[j].unitNo;
                this->slots[i].entryIdx = this->slots[j].entryIdx;
                this->slots[j].unitNo = tmpUnit;
                this->slots[j].entryIdx = tmpIdx;
            }
        }
    }
}

void CSubPlayScreenPlayerIntro::applySkinPalettes(void)
{
    for (int i = 0; i < 6; i++) {
        if (this->slots[i].unitNo != 0) {
            Unit *unit = FindActiveUnitByNo(this->slots[i].unitNo, FALSE);
            if (unit != NULL && this->files[i + 17].data != NULL) {
                ApplyUnitFaceSkinPalette(unit, this->files[i + 17].data, gPalSkinFaceFile);
            }
        }
    }
}

void CSubPlayScreenPlayerIntro::loadFiles(int phase)
{
    s32 offset;
    size_t size;

    this->loadPhase = phase;

    switch (phase) {
    case 1:
        MI_CpuFill8(this->files, 0, sizeof(this->files));
        if (this->introMode != 0) {
            int teamIdx = (this->introMode == 1) ? 0 : 1;
            st_team_info *teamInfo = gLogicThink.getTeamInfo(teamIdx);
            offset = teamInfo->tir.fmtNormal * 0x60;
            Archive::RequestNewReadEx("/data_iz/logic/pintro.dat", &this->files[23], offset, 0x60, FALSE);
            LoadPlayPic2d("SPSPIn.SPF_", &this->files[0]);
            LoadPlayTeamPic2d("po_w.pkh", &this->files[27]);
            LoadPlayFace2d("fac.pkh", &this->files[24]);
            LoadPlayFace2d("fab.pkh", &this->files[25]);
            LoadPlayFace2d("ppu.pkh", &this->files[26]);
        }
        break;
    case 2:
        switch (this->introMode) {
        case 1:
        case 2: {
            int teamIdx = 0;
            if (this->introMode != 1) {
                teamIdx = 1;
            }
            gLogicThink.getTeamInfo(teamIdx);

            s32 packOffset;
            size_t packSize;
            u32 code = (this->introMode == 1) ? 1 : 2;
            if (Archive::PackHeaderGetOffsetAndSize(this->files[27].data, code, &packOffset, &packSize)) {
                LoadPlayTeamPic2dEx("po_w.pkb", &this->files[4], packOffset, packSize, true);
            }
            break;
        }
        }
        break;
    case 3:
    case 4:
        switch (this->introMode) {
        case 1:
        case 2: {
            int teamIdx = 0;
            if (this->introMode != 1) {
                teamIdx = 1;
            }
            int wearType;
            Unit *unit;
            int i;
            st_team_info *teamInfo = gLogicThink.getTeamInfo(teamIdx);

            for (i = 0; i < 6; i++) {
                if (this->slots[i].unitNo != 0) {
                    unit = FindActiveUnitByNo(this->slots[i].unitNo, FALSE);
                    if (unit != NULL) {
                        if (this->loadPhase == 3) {
                            if (this->files[24].data != NULL) {
                                size_t faceSize;
                                if (Archive::GetFaceOffsetAndSize(
                                        this->files[24].data, unit, 0, &offset, &faceSize)) {
                                    LoadPlayFace2dEx("fac.pkb", &this->files[i + 11], offset, faceSize, true);
                                }
                            }
                        } else {
                            wearType = GetTeamUnitWearType(teamInfo, unit);
                            int defaultWear =
                                (teamInfo->tir.wearNoNext_ != 0) ? teamInfo->tir.wearNoNext_ : teamInfo->tir.wearNo_;
                            int wearNo = GetUnitWearNo(unit, defaultWear);

                            size_t resSize;
                            if (this->files[25].data != NULL) {
                                if (Archive::GetBodyOffsetAndSize(
                                        this->files[25].data, unit, wearNo, wearType, &offset, &resSize)) {
                                    LoadPlayFace2dEx("fab.pkb", &this->files[i + 5], offset, resSize, true);
                                }
                            }

                            if (this->files[26].data != NULL) {
                                int plttWear = (teamInfo->tir.wearNoNext_ != 0) ? teamInfo->tir.wearNoNext_
                                                                                : teamInfo->tir.wearNo_;
                                if (Archive::GetBodyPlttOffsetAndSize(
                                        this->files[26].data, plttWear, wearType, &offset, &resSize)) {
                                    LoadPlayFace2dEx("ppu.pkb", &this->files[i + 17], offset, resSize, false);
                                }
                            }
                        }
                    }
                }
            }
            break;
        }
        }
        break;
    }

    this->screenState = 1;
}

void CSubPlayScreenPlayerIntro::unpackFiles(void)
{
    if (this->files[0].data != NULL) {
        UnpackPlaySfp(this->files[0].data, this->files, sPlayerIntroPackEntries);
    }
}

void CSubPlayScreenPlayerIntro::freeFiles(void)
{
    for (int i = 0; i < 28; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

u32 CSubPlayScreenPlayerIntro::renderPlayerNames(u32 charOffset)
{
    int i;
    SBgPacHeader *windowPac = static_cast<SBgPacHeader *>(this->files[4].data);
    if (windowPac == NULL) {
        return charOffset;
    }

    for (i = 0; i < 6; i++) {
        if (this->slots[i].unitNo != 0) {
            GXS_LoadBG2Char(
                reinterpret_cast<u8 *>(windowPac) + windowPac->charOffset, charOffset, windowPac->charSize);
            Unit *unit = FindActiveUnitByNo(this->slots[i].unitNo, FALSE);
            if (unit != NULL) {
                gFont8->drawTextTile4bpp(
                    0, 4, reinterpret_cast<char *>(unit->base.nickname), 15, CFontManager::ALIGNEMENT_CENTER,
                    reinterpret_cast<void *>(charOffset + reinterpret_cast<u32>(G2S_GetBG2CharPtr())), 48, 16, NULL,
                    0);
            }
        }
        charOffset += windowPac->charSize;
    }

    return charOffset;
}

#ifdef NONMATCHING
#pragma optimization_level 2
BOOL CSubPlayScreenPlayerIntro::stepSetupGraphics(void)
{
    if (this->introMode == 0) {
        MIi_CpuClearFast(0, gSubScreen2, sizeof(gSubScreen2));
        DC_FlushRange(gSubScreen2, sizeof(gSubScreen2));

        MIi_CpuClearFast(0, G2S_GetBG0CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG0CharPtr(), 0x20);
        GXS_LoadBG0Scr(gSubScreen2, 0, sizeof(gSubScreen2));

        MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
        GXS_LoadBG1Scr(gSubScreen2, 0, sizeof(gSubScreen2));

        MIi_CpuClearFast(0, G2S_GetBG2CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);
        GXS_LoadBG2Scr(gSubScreen2, 0, sizeof(gSubScreen2));
        return TRUE;
    }

    BOOL done = FALSE;
    switch (this->setupStep) {
    case 0: {
        gBgMenuManager.finalize(ENGINE_SUB);
        gBgMenuManager.init(ENGINE_SUB);

        SetupPlaySubBg(this->files[1].data, -1, 2);

        int tileOffset = 0;
        for (int i = 0; i < 6; i++) {
            if (this->slots[i].unitNo != 0) {
                SBgPacHeader *bodyPac = static_cast<SBgPacHeader *>(this->files[i + 5].data);
                if (bodyPac != NULL) {
                    if (FindActiveUnitByNo(this->slots[i].unitNo, FALSE) != NULL) {
                        Graphics::LoadTempPalette(
                            static_cast<GXBGPltt16 *>(this->files[i + 17].data), ENGINE_SUB, i + 4);
                        tileOffset = Graphics::SetupScreen(
                            reinterpret_cast<u8 *>(bodyPac) + bodyPac->screenOffset, bodyPac->screenSize,
                            tileOffset + 1, i + 4);
                    }
                }
            }
        }

        tileOffset = 0;
        for (int i = 0; i < 6; i++) {
            SBgPacHeader *facePac = static_cast<SBgPacHeader *>(this->files[i + 11].data);
            if (facePac != NULL) {
                tileOffset = Graphics::SetupScreen(
                    reinterpret_cast<u8 *>(facePac) + facePac->screenOffset, facePac->screenSize,
                    tileOffset + 1, i + 10);
                Graphics::LoadTempPaletteFromPac(facePac, ENGINE_SUB, i + 10);
            }
        }

        tileOffset = SetupPlaySubBg(this->files[2].data, tileOffset, 1);
        tileOffset = SetupPlaySubBg(this->files[3].data, tileOffset, 2);

        if (this->nameScreen != NULL) {
            Graphics::LoadTempPaletteFromPac(this->files[4].data, ENGINE_SUB, 3);
            FillCanvasScreen(this->nameScreen, 6, 12);
            Graphics::SetupScreen(this->nameScreen, 0x90, tileOffset + 1, 3);
        }

        Graphics::LoadBGPaletteSub();
        break;
    }
    case 1: {
        Graphics::LoadBGXCharSub(0, this->files[1].data, 0);

        MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

        u32 charOffset = 0x20;
        for (int i = 0; i < 6; i++) {
            charOffset = Graphics::LoadBGXCharSub(1, this->files[i + 5].data, charOffset);
        }

        MIi_CpuClearFast(0, G2S_GetBG2CharPtr(), 0x20);
        DC_FlushRange(G2S_GetBG2CharPtr(), 0x20);

        charOffset = 0x20;
        for (int i = 11; i <= 16; i++) {
            charOffset = Graphics::LoadBGXCharSub(2, this->files[i].data, charOffset);
        }

        charOffset = Graphics::LoadBGXCharSub(2, this->files[2].data, charOffset);
        charOffset = Graphics::LoadBGXCharSub(2, this->files[3].data, charOffset);
        this->renderPlayerNames(charOffset);
        break;
    }
    case 2: {
        SBgPacHeader *bg0Pac = static_cast<SBgPacHeader *>(this->files[1].data);
        if (bg0Pac != NULL) {
            GXS_LoadBG0Scr(reinterpret_cast<u8 *>(bg0Pac) + bg0Pac->screenOffset, 0, bg0Pac->screenSize);
        }
        done = TRUE;
        break;
    }
    }

    this->setupStep++;
    return done;
}
#pragma optimization_level reset

void CSubPlayScreenPlayerIntro::addPlayerElements(int x, int y, int slotIdx, int duration, int dx, int dy)
{
    SBgPacHeader *bodyPac = static_cast<SBgPacHeader *>(this->files[slotIdx + 5].data);
    if (bodyPac == NULL) {
        return;
    }

    Unit *unit = FindActiveUnitByNo(this->slots[slotIdx].unitNo, FALSE);
    if (unit == NULL) {
        return;
    }

    SBgMenuElementInit elem;
    elem.palette = static_cast<u16>(slotIdx + 4);
    elem.w = 8;
    elem.h = 8;
    elem.screen = reinterpret_cast<u8 *>(bodyPac) + bodyPac->screenOffset;
    elem.x = x;
    elem.y = y;
    elem.boundX = 0;
    elem.boundY = 0;
    elem.boundW = 0;
    elem.boundH = 0;
    if (this->restoredFromMenu != 0) {
        duration = 0;
        dx = 0;
        dy = 0;
    }
    gBgMenuManager.addDynamic(ENGINE_SUB, 1, 1, 0, &elem, duration, dx, dy);

    SBgPacHeader *facePac = static_cast<SBgPacHeader *>(this->files[slotIdx + 11].data);
    if (facePac == NULL) {
        return;
    }

    elem.palette = slotIdx + 10;
    elem.screen = reinterpret_cast<u8 *>(facePac) + facePac->screenOffset;
    elem.w = 8;
    elem.h = 8;
    elem.x = x;
    elem.y = y;
    elem.boundX = 0;
    elem.boundY = 0;
    elem.boundW = 0;
    elem.boundH = 0;
    gBgMenuManager.addDynamic(ENGINE_SUB, 0, 1, 0, &elem, duration, dx, dy);

    if (this->nameScreen != NULL) {
        elem.x = x + 2;
        elem.w = 6;
        elem.palette = 3;
        elem.y = y + 7;
        elem.screen = &this->nameScreen[slotIdx * 12];
        elem.h = 2;
        elem.boundX = 0;
        elem.boundY = 0;
        elem.boundW = 0;
        elem.boundH = 0;
        gBgMenuManager.addDynamic(ENGINE_SUB, 0, 2, 0, &elem, duration, dx, dy);
    }

    SBgPacHeader *iconPac = static_cast<SBgPacHeader *>(this->files[3].data);
    if (iconPac == NULL) {
        return;
    }

    int iconIdx = 0;
    switch (gLogicThink.getUnitParam(unit, UNIT_PARAM_ELEMENT, 0)) {
    case 1:
        iconIdx = 0;
        break;
    case 2:
        iconIdx = 1;
        break;
    case 3:
        iconIdx = 2;
        break;
    case 4:
        iconIdx = 3;
        break;
    }

    u16 *iconScr = reinterpret_cast<u16 *>(reinterpret_cast<u8 *>(iconPac) + iconPac->screenOffset);
    elem.y = y + 7;
    elem.screen = &iconScr[iconIdx * 4];
    elem.x = x;
    elem.w = 2;
    elem.h = 2;
    elem.boundX = 0;
    elem.boundY = 0;
    elem.boundW = 0;
    elem.boundH = 0;
    elem.palette = 2;
    gBgMenuManager.addDynamic(ENGINE_SUB, 0, 2, 0, &elem, 0, 0, 0);
}
#else
extern "C" void _ZN14CBgMenuManager8finalizeE12EngineSelect(void);
extern "C" void _ZN14CBgMenuManager4initE12EngineSelect(void);
extern "C" void _Z14SetupPlaySubBgPvii(void);
extern "C" void _Z18FindActiveUnitByNoii(void);
extern "C" void _ZN8Graphics15LoadTempPaletteEP10GXBGPltt1612EngineSelecti(void);
extern "C" void _ZN8Graphics11SetupScreenEPvmii(void);
extern "C" void _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti(void);
extern "C" void _Z16FillCanvasScreenPtii(void);
extern "C" void _ZN8Graphics16LoadBGPaletteSubEv(void);
extern "C" void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
extern "C" void _ZN25CSubPlayScreenPlayerIntro17renderPlayerNamesEm(void);
extern "C" void _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii(void);
extern "C" void _ZN11CLogicThink12getUnitParamEP4Unitii(void);

asm BOOL CSubPlayScreenPlayerIntro::stepSetupGraphics(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r4, r0
    ldr r0, [r4, #0xc]
    mov r5, #0xc
    cmp r0, #0
    mov r6, #1
    mov r11, #0
    bne check_step
    ldr r6, =gSubScreen2
    mov r5, #0x800
    mov r0, r11
    mov r1, r6
    mov r2, r5
    bl MIi_CpuClearFast
    mov r0, r6
    mov r1, r5
    bl DC_FlushRange
    bl G2S_GetBG0CharPtr
    mov r4, #0x20
    mov r1, r0
    mov r0, r11
    mov r2, r4
    bl MIi_CpuClearFast
    bl G2S_GetBG0CharPtr
    mov r1, r4
    bl DC_FlushRange
    mov r0, r6
    mov r1, r11
    mov r2, r5
    bl GXS_LoadBG0Scr
    bl G2S_GetBG1CharPtr
    mov r1, r0
    mov r0, r11
    mov r2, r4
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r4
    bl DC_FlushRange
    mov r0, r6
    mov r1, r11
    mov r2, r5
    bl GXS_LoadBG1Scr
    bl G2S_GetBG2CharPtr
    mov r1, r0
    mov r0, r11
    mov r2, r4
    bl MIi_CpuClearFast
    bl G2S_GetBG2CharPtr
    mov r1, r4
    bl DC_FlushRange
    mov r0, r6
    mov r1, r11
    mov r2, r5
    bl GXS_LoadBG2Scr
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_step:
    ldr r0, [r4, #0x20]
    cmp r0, #0
    beq step_zero
    cmp r0, #1
    beq step_one
    cmp r0, #2
    beq step_two
    b step_done
step_zero:
    ldr r7, =gBgMenuManager
    mov r1, r6
    mov r0, r7
    bl _ZN14CBgMenuManager8finalizeE12EngineSelect
    mov r0, r7
    mov r1, r6
    bl _ZN14CBgMenuManager4initE12EngineSelect
    ldr r0, [r4, #0x4c]
    sub r1, r6, #2
    mov r2, #2
    bl _Z14SetupPlaySubBgPvii
    mov r7, r11
    mov r10, r11
    mov r8, #5
    b body_loop_cond
body_loop:
    add r0, r4, r10, lsl #2
    ldrh r0, [r0, #0x28]
    cmp r0, #0
    mlane r1, r8, r5, r4
    ldrne r9, [r1, #0x40]
    cmpne r9, #0
    beq body_next
    mov r1, #0
    bl _Z18FindActiveUnitByNoii
    cmp r0, #0
    beq body_next
    add r1, r10, #0x11
    mla r0, r1, r5, r4
    ldr r0, [r0, #0x40]
    mov r1, r6
    add r2, r10, #4
    bl _ZN8Graphics15LoadTempPaletteEP10GXBGPltt1612EngineSelecti
    ldr r0, [r9, #0xc]
    ldr r1, [r9, #0x10]
    add r0, r9, r0
    add r2, r7, #1
    add r3, r10, #4
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r7, r0
body_next:
    add r10, r10, #1
    add r8, r8, #1
body_loop_cond:
    cmp r10, #6
    blt body_loop
    mov r7, #0
    mov r10, r7
    mov r8, #0xb
    mov r5, #0xa
    b face_loop_cond
face_loop:
    mov r0, #0xc
    mla r0, r8, r0, r4
    ldr r9, [r0, #0x40]
    cmp r9, #0
    beq face_next
    ldr r0, [r9, #0xc]
    ldr r1, [r9, #0x10]
    mov r3, r5
    add r0, r9, r0
    add r2, r7, #1
    bl _ZN8Graphics11SetupScreenEPvmii
    mov r7, r0
    mov r0, r9
    mov r1, r6
    mov r2, r5
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
face_next:
    add r10, r10, #1
    add r5, r5, #1
    add r8, r8, #1
face_loop_cond:
    cmp r10, #6
    blt face_loop
    ldr r0, [r4, #0x58]
    mov r1, r7
    mov r2, r6
    bl _Z14SetupPlaySubBgPvii
    mov r1, r0
    ldr r0, [r4, #0x64]
    mov r2, #2
    bl _Z14SetupPlaySubBgPvii
    ldr r1, [r4, #0x24]
    mov r7, r0
    cmp r1, #0
    beq load_pal
    mov r5, #3
    ldr r0, [r4, #0x70]
    mov r1, r6
    mov r2, r5
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
    ldr r0, [r4, #0x24]
    mov r1, #6
    mov r2, #0xc
    bl _Z16FillCanvasScreenPtii
    ldr r0, [r4, #0x24]
    mov r3, r5
    add r2, r7, #1
    mov r1, #0x90
    bl _ZN8Graphics11SetupScreenEPvmii
load_pal:
    bl _ZN8Graphics16LoadBGPaletteSubEv
    b step_done
step_one:
    ldr r1, [r4, #0x4c]
    mov r0, r11
    mov r2, r11
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    bl G2S_GetBG1CharPtr
    mov r7, #0x20
    mov r1, r0
    mov r0, r11
    mov r2, r7
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r7
    bl DC_FlushRange
    mov r8, r11
    b bg1_chr_cond
bg1_chr_loop:
    add r1, r8, #5
    mla r0, r1, r5, r4
    ldr r1, [r0, #0x40]
    mov r0, r6
    mov r2, r7
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r7, r0
    add r8, r8, #1
bg1_chr_cond:
    cmp r8, #6
    blt bg1_chr_loop
    bl G2S_GetBG2CharPtr
    mov r7, #0x20
    mov r1, r0
    mov r2, r7
    mov r0, #0
    bl MIi_CpuClearFast
    bl G2S_GetBG2CharPtr
    mov r1, r7
    bl DC_FlushRange
    mov r8, #0xb
    mov r6, #2
    b bg2_chr_cond
bg2_chr_loop:
    mla r0, r8, r5, r4
    ldr r1, [r0, #0x40]
    mov r0, r6
    mov r2, r7
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r7, r0
    add r8, r8, #1
bg2_chr_cond:
    cmp r8, #0x10
    ble bg2_chr_loop
    mov r5, #2
    ldr r1, [r4, #0x58]
    mov r0, r5
    mov r2, r7
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r2, r0
    ldr r1, [r4, #0x64]
    mov r0, r5
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r1, r0
    mov r0, r4
    bl _ZN25CSubPlayScreenPlayerIntro17renderPlayerNamesEm
    b step_done
step_two:
    ldr r3, [r4, #0x4c]
    cmp r3, #0
    beq step_two_end
    ldr r0, [r3, #0xc]
    ldr r2, [r3, #0x10]
    mov r1, r11
    add r0, r3, r0
    bl GXS_LoadBG0Scr
step_two_end:
    mov r11, #1
step_done:
    ldr r1, [r4, #0x20]
    mov r0, r11
    add r1, r1, #1
    str r1, [r4, #0x20]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}

asm void CSubPlayScreenPlayerIntro::addPlayerElements(int x, int y, int slotIdx, int duration, int dx, int dy)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x30
    mov r6, r3
    mov r9, r0
    add r3, r6, #5
    mov r0, #0xc
    mla r0, r3, r0, r9
    ldr r11, [r0, #0x40]
    ldr r5, [sp, #0x58]
    ldr r4, [sp, #0x5c]
    ldr r10, [sp, #0x60]
    cmp r11, #0
    mov r8, r1
    mov r7, r2
    addeq sp, sp, #0x30
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, r9, r6, lsl #2
    ldrh r0, [r0, #0x28]
    mov r1, #0
    bl _Z18FindActiveUnitByNoii
    str r0, [sp, #0x14]
    cmp r0, #0
    addeq sp, sp, #0x30
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r1, [r9, #0x10]
    add r0, r6, #4
    mov r0, r0, lsl #0x10
    cmp r1, #0
    mov r1, r0, lsr #0x10
    ldr r0, [r11, #0xc]
    movne r5, #0
    add r0, r11, r0
    strb r1, [sp, #0x28]
    mov r1, #8
    strh r1, [sp, #0x1c]
    strh r1, [sp, #0x1e]
    mov r1, #0
    str r0, [sp, #0x2c]
    strh r8, [sp, #0x18]
    strh r7, [sp, #0x1a]
    strh r1, [sp, #0x20]
    strh r1, [sp, #0x22]
    strh r1, [sp, #0x24]
    strh r1, [sp, #0x26]
    mov r0, r1
    mov r1, #1
    add r11, sp, #0x18
    stmia sp, {r0, r11}
    movne r4, r5
    str r5, [sp, #8]
    ldr r0, =gBgMenuManager
    movne r10, r5
    str r4, [sp, #0xc]
    mov r2, r1
    mov r3, r1
    str r10, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
    add r1, r6, #0xb
    mov r0, #0xc
    mla r0, r1, r0, r9
    ldr r2, [r0, #0x40]
    cmp r2, #0
    addeq sp, sp, #0x30
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [r2, #0xc]
    add r0, r6, #0xa
    strb r0, [sp, #0x28]
    mov r0, #8
    add r1, r2, r1
    str r1, [sp, #0x2c]
    strh r0, [sp, #0x1c]
    strh r0, [sp, #0x1e]
    mov r0, #0
    mov r1, #1
    strh r8, [sp, #0x18]
    strh r7, [sp, #0x1a]
    strh r0, [sp, #0x20]
    strh r0, [sp, #0x22]
    strh r0, [sp, #0x24]
    strh r0, [sp, #0x26]
    stmia sp, {r0, r11}
    str r5, [sp, #8]
    str r4, [sp, #0xc]
    ldr r0, =gBgMenuManager
    str r10, [sp, #0x10]
    mov r2, #0
    mov r3, r1
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
    ldr r2, [r9, #0x24]
    cmp r2, #0
    beq add_icon
    mov r0, #0xc
    mul r0, r6, r0
    add r0, r2, r0, lsl #1
    add r1, r8, #2
    strh r1, [sp, #0x18]
    mov r1, #6
    strh r1, [sp, #0x1c]
    mov r1, #3
    add r2, r7, #7
    mov r3, #2
    strb r1, [sp, #0x28]
    mov r1, #0
    strh r2, [sp, #0x1a]
    str r0, [sp, #0x2c]
    strh r3, [sp, #0x1e]
    strh r1, [sp, #0x20]
    strh r1, [sp, #0x22]
    strh r1, [sp, #0x24]
    strh r1, [sp, #0x26]
    mov r0, r1
    stmia sp, {r0, r11}
    str r5, [sp, #8]
    str r4, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r1, #1
    mov r2, #0
    str r10, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
add_icon:
    ldr r5, [r9, #0x64]
    cmp r5, #0
    addeq sp, sp, #0x30
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r4, #0
    ldr r0, =gLogicThink
    ldr r1, [sp, #0x14]
    mov r3, r4
    mov r2, #0xf
    bl _ZN11CLogicThink12getUnitParamEP4Unitii
    cmp r0, #4
    addls pc, pc, r0, lsl #2
    b elem_ready
    b elem_ready
    b elem_1
    b elem_2
    b elem_3
    b elem_4
elem_1:
    b elem_ready
elem_2:
    mov r4, #1
    b elem_ready
elem_3:
    mov r4, #2
    b elem_ready
elem_4:
    mov r4, #3
elem_ready:
    ldr r0, [r5, #0xc]
    mov r2, #0
    add r0, r5, r0
    mov r3, #2
    add r1, r0, r4, lsl #3
    add r0, r7, #7
    strh r0, [sp, #0x1a]
    str r1, [sp, #0x2c]
    strh r8, [sp, #0x18]
    strh r3, [sp, #0x1c]
    strh r3, [sp, #0x1e]
    strh r2, [sp, #0x20]
    strh r2, [sp, #0x22]
    strh r2, [sp, #0x24]
    strh r2, [sp, #0x26]
    strb r3, [sp, #0x28]
    add r0, sp, #0x18
    str r2, [sp]
    stmib sp, {r0, r2}
    str r2, [sp, #0xc]
    ldr r0, =gBgMenuManager
    mov r1, #1
    str r2, [sp, #0x10]
    bl _ZN14CBgMenuManager10addDynamicE12EngineSelecthhhP18SBgMenuElementInitiii
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenPlayerIntro::setupPlayerAnimations(void)
{
    SPIntroData *introData = static_cast<SPIntroData *>(this->files[23].data);
    if (introData == NULL) {
        return;
    }

    for (int i = 0; i < 6; i++) {
        if (this->slots[i].unitNo != 0) {
            SPIntroUnitEntry *entry = &introData->entries[this->slots[i].entryIdx];
            this->addPlayerElements(entry->x, entry->y, i, entry->duration, entry->dx, entry->dy);
        }
    }

    if (!this->restoredFromMenu) {
        gBgMenuManager.hideID(ENGINE_SUB, 2);
    }
}

void CSubPlayScreenPlayerIntro::updateRunning(void)
{
    if (this->introMode != 1 && this->introMode != 2) {
        return;
    }

    switch (this->animState) {
    case 4:
        if (!gBgMenuManager.isAnimating(ENGINE_SUB)) {
            this->screenManager->signalMain(4);
            gBgMenuManager.showID(ENGINE_SUB, 2);
            this->animState = 5;
            this->animTimer = 0;
        }
        break;
    case 5:
        this->animState = 0;
        this->animTimer = 0;
        break;
    case 0:
        if (this->restoredFromMenu != 0) {
            this->setupPlayerAnimations();
            this->restoredFromMenu = 0;
        }
        break;
    }

    DrawPlayWirelessSignal(30, 0, ENGINE_SUB, 0, this->files[2].data, 3, 1);
    gBgMenuManager.updateGraphics(ENGINE_SUB);
}

void CSubPlayScreenPlayerIntro::init(void)
{
    this->screenState = 0;
    this->introMode = 0;
    this->animState = 0;
    this->animTimer = 0;
    this->restoredFromMenu = false;
    this->nameScreen = NULL;

    gBgMenuManager.init(ENGINE_SUB);
    MI_CpuFill8(this->files, 0, sizeof(this->files));

    if (!IsPlayMatchActive()) {
        return;
    }

    this->restoredFromMenu = this->screenManager->isPlayPauseMenuScene(this->screenManager->getLoadedSceneSub());
    if (this->restoredFromMenu) {
        this->introMode = gPlayActiveCutinId;
    }

    this->nameScreen = AllocCanvasScreen(6, 12);
    this->loadFiles(1);
}

void CSubPlayScreenPlayerIntro::update(int param)
{
    switch (this->screenState) {
    case 1:
        if (Archive::TryFinalize(this->files, 28)) {
            switch (this->loadPhase) {
            case 1:
                this->buildPlayerSlots();
                this->unpackFiles();
                this->loadFiles(2);
                break;
            case 2:
                this->loadFiles(3);
                break;
            case 3:
                this->loadFiles(4);
                break;
            case 4:
                this->applySkinPalettes();
                Archive::Deallocate(&this->files[24]);
                Archive::Deallocate(&this->files[25]);
                Archive::Deallocate(&this->files[26]);
                this->screenState = 2;
                this->setupStep = 0;
                break;
            }
        }
        break;
    case 3:
        this->updateRunning();
        break;
    case 4:
        if (!this->isFading()) {
            this->freeFiles();
            this->loadFiles(1);
        }
        break;
    }
}

void CSubPlayScreenPlayerIntro::updateLate(void)
{
    switch (this->screenState) {
    case 2:
        if (this->stepSetupGraphics()) {
            this->fadeIn();
            this->screenState = 3;
        }
        break;
    case 3:
        gBgMenuManager.draw(ENGINE_SUB);
        break;
    }
}

void CSubPlayScreenPlayerIntro::close(void)
{
    Archive::Close(this->files, 28);
    this->freeFiles();
    gBgMenuManager.finalize(ENGINE_SUB);
    if (this->nameScreen != NULL) {
        gAllocator.deallocate(this->nameScreen);
        this->nameScreen = NULL;
    }
}
