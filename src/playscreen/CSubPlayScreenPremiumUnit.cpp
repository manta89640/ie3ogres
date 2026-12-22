// clang-format off
#include "playscreen/CSubPlayScreenPremiumUnit.hpp"
#include "CAllocator.hpp"
#include "CBgMenuManager.hpp"
#include "CFontManager.hpp"
#include "CLogicThink.hpp"
#include "GameData.hpp"
#include "GraphicsMode.hpp"
#include "graphics.hpp"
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

struct SSfpUnitEntry {
    char *name;
    int fileIdx;
};

struct SSfpUnitInit {
    SSfpUnitEntry entries[15];
};

struct SBg0PacEntry {
    int fileIdx;
    int palette;
};

extern "C" const SBg0PacEntry gPremiumUnitBg0PacTable[];
extern "C" const SSfpUnitInit gPremiumUnitSfpInit;

int CSubPlayScreenPremiumUnit::transfer(void *data)
{
    SPremiumUnitTransferData *req = (SPremiumUnitTransferData *)data;
    if (req == NULL) {
        return -1;
    }

    if (this->screenState == 0 || this->screenState == 1 ||
        (u32)(this->screenState - 3) <= 2) {
        return 0;
    }

    if (this->transferData.unitNo == req->unitNo && req->forceReload == 0) {
        return 0;
    }

    req->forceReload = 0;
    this->transferData = *req;
    this->freeFiles();
    this->loadFiles(1);
    return 1;
}

void CSubPlayScreenPremiumUnit::applySkinPalettes(void)
{
    Unit *unit = this->transferData.unit;
    if (unit == NULL) {
        if (this->transferData.unitNo == 0) {
            return;
        }
        unit = FindActiveUnitByNo(this->transferData.unitNo, FALSE);
    }
    if (unit == NULL) {
        return;
    }

    for (int i = 0; i < 2; i++) {
        void *pltt = this->files[i + 18].data;
        if (pltt == NULL) {
            return;
        }
        ApplyUnitFaceSkinPalette(unit, pltt, gPalSkinFaceFile);
    }
}

void CSubPlayScreenPremiumUnit::loadPackHeaders(void)
{
    MI_CpuFill8(this->headerFiles, 0, sizeof(this->headerFiles));
    Archive::RequestNewRead("/data_iz/face2d/fac.pkh", &this->headerFiles[0]);
    Archive::RequestNewRead("/data_iz/face2d/fab.pkh", &this->headerFiles[1]);
    Archive::RequestNewRead("/data_iz/face2d/ppu.pkh", &this->headerFiles[2]);
    this->screenState = 1;
}

void CSubPlayScreenPremiumUnit::freePackHeaders(void)
{
    Archive::Close(this->headerFiles, 3);
    for (int i = 0; i < 3; i++) {
        Archive::Deallocate(&this->headerFiles[i]);
    }
}

#pragma optimization_level 2
#pragma opt_common_subs off
void CSubPlayScreenPremiumUnit::unpackFiles(void)
{
    char bgName0[32];
    char bgName1[32];
    char winName[32];
    char fontName0[32];
    char fontName2[32];

    MI_CpuFill8(bgName0, 0, sizeof(bgName0));
    MI_CpuFill8(bgName1, 0, sizeof(bgName1));
    MI_CpuFill8(winName, 0, sizeof(winName));
    MI_CpuFill8(fontName0, 0, sizeof(fontName0));
    MI_CpuFill8(fontName2, 0, sizeof(fontName2));

    STD_TSPrintf(bgName0, "psup_bg%02d.pac", gGameData.superLinkNumber);
    STD_TSPrintf(bgName1, "psup_bg%02d.pac", gGameData.superLinkNumber + 3);
    STD_TSPrintf(winName, "psup_w%02d.pac", gGameData.superLinkNumber);
    STD_TSPrintf(fontName0, "psup_f%02d.pac", gGameData.superLinkNumber * 10);
    STD_TSPrintf(fontName2, "psup_f%02d.pac", gGameData.superLinkNumber * 10 + 2);

    SSfpUnitInit init = gPremiumUnitSfpInit;
    init.entries[0].name = bgName0;
    init.entries[1].name = bgName1;
    init.entries[2].name = fontName0;
    init.entries[4].name = fontName2;
    init.entries[9].name = winName;

    void *sfp = this->files[0].data;
    if (sfp == NULL) {
        return;
    }

    for (SSfpUnitEntry *e = init.entries; e->name != NULL; e++) {
        Archive::ReadFromSFP(e->name, &this->files[e->fileIdx], (char *)sfp);
    }
}
#pragma opt_common_subs reset
#pragma optimization_level reset

void CSubPlayScreenPremiumUnit::loadUnitGraphics(void)
{
    s32 offset;
    size_t size;
    st_team_info *teamInfo;
    int i;
    int unitWear;

    Unit *unit = this->transferData.unit;
    if (unit == NULL) {
        unit = FindActiveUnitByNo(this->transferData.unitNo, FALSE);
    }
    if (unit == NULL) {
        return;
    }

    teamInfo = gLogicThink.getTeamInfo(GetUnitTeamIdx(unit));

    if (this->headerFiles[0].data != NULL &&
        Archive::GetFaceOffsetAndSize(this->headerFiles[0].data, unit, 0, &offset, &size)) {
        Archive::RequestNewReadEx("/data_iz/face2d/fac.pkb", &this->files[15], offset, size, 1);
    }

    for (i = 0; i < 2; i++) {
        int wearNo = 1;
        if (i == 1) {
            wearNo = teamInfo->tir.wearNoNext_;
            if (wearNo == 0) {
                wearNo = teamInfo->tir.wearNo_;
            }
        }
        unitWear = GetUnitWearNo(unit, wearNo);

        if (this->headerFiles[1].data != NULL &&
            Archive::GetBodyOffsetAndSize(this->headerFiles[1].data, unit, unitWear, 0, &offset, &size)) {
            Archive::RequestNewReadEx("/data_iz/face2d/fab.pkb", &this->files[i + 16], offset, size, 1);
        }

        if (this->headerFiles[2].data != NULL &&
            Archive::GetBodyPlttOffsetAndSize(this->headerFiles[2].data, unitWear, 0, &offset, &size)) {
            Archive::RequestNewReadEx("/data_iz/face2d/ppu.pkb", &this->files[i + 18], offset, size, 0);
        }
    }
}

void CSubPlayScreenPremiumUnit::loadFiles(int phase)
{
    this->loadPhase = phase;

    switch (phase) {
    case 1:
        MI_CpuFill8(this->files, 0, sizeof(this->files));
        MIi_CpuClearFast(0, gSubScreen1, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        MIi_CpuClearFast(0, gSubScreen0, sizeof(gSubScreen0));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        Archive::RequestNewRead("/data_iz/pic2d/SPSPu.SPF_", &this->files[0]);
        this->textNeedsRender = 1;
        break;
    case 2:
        this->loadUnitGraphics();
        this->textNeedsRender = 1;
        break;
    }

    this->screenState = 3;
}

void CSubPlayScreenPremiumUnit::freeFiles(void)
{
    Archive::Close(this->files, 20);
    for (int i = 0; i < 20; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CSubPlayScreenPremiumUnit::allocTextBox(SPremiumUnitTextBox *box, int width, int height)
{
    int tileCount = width * height;
    box->width = width;
    box->height = height;

    if (box->screen == NULL) {
        box->screen = (u16 *)gAllocator.allocate(tileCount * 2);
    }
    if (box->tiles == NULL) {
        box->tiles = (u8 *)gAllocator.allocate(tileCount * 0x20);
    }
    if (box->screen == NULL || box->tiles == NULL) {
        return;
    }

    u16 *scr = box->screen;
    for (u16 i = 0; i < tileCount; i++) {
        *scr++ = i;
    }

    MI_CpuFill8(box->tiles, 0, tileCount * 0x20);
    DC_FlushRange(box->tiles, tileCount * 0x20);
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::renderUnitName(int slot, Unit *unit)
{
    if (unit == NULL) {
        return;
    }

    SPremiumUnitTextBox *box = &this->textBoxes[slot];
    int charLen = STD_GetStringLength((char *)unit->base.fullname) / 2;
    BOOL isLong = charLen >= 8;
    int x = isLong ? 3 : 0;

    this->allocTextBox(box, 128 / 8, 40 / 8);
    if (box->tiles == NULL) {
        return;
    }

    if (gGameData.superLinkNumber == 0) {
        if (!isLong) {
            x = (96 - gFont8->getTextWidth((char *)unit->base.furiganaName)) / 2;
        }
        char furigana[32];
        CFontManager::getNameFurigana(furigana, (char *)unit->base.furiganaName, (char *)unit->base.fullname);
        gFont8->drawTextTile4bpp(x, 0, furigana, 3, CFontManager::ALIGNEMENT_LEFT,
            box->tiles, box->width * 8, box->height * 8, NULL, 0);

        if (!isLong) {
            x = (96 - gFont12Manager->getTextWidth((char *)unit->base.fullname)) / 2;
        }
        gFont12Manager->drawTextTile4bpp(x, 12, (char *)unit->base.fullname, 3, CFontManager::ALIGNEMENT_LEFT,
            box->tiles, box->width * 8, box->height * 8, NULL, 0);
    } else {
        char furigana[32];
        CFontManager::getNameFurigana(furigana, (char *)unit->base.furiganaName, (char *)unit->base.fullname);
        gFont8->drawTextTile4bpp(0, 2, furigana, 3, CFontManager::ALIGNEMENT_CENTER,
            box->tiles, box->width * 8, box->height * 8, NULL, 0);
        gFont12Manager->drawTextTile4bpp(0, 12, (char *)unit->base.fullname, 3, CFontManager::ALIGNEMENT_CENTER,
            box->tiles, box->width * 8, box->height * 8, NULL, 0);
    }

    DC_FlushRange(box->tiles, box->width * box->height * 0x20);
}
#else
extern "C" {
void _ZN25CSubPlayScreenPremiumUnit12allocTextBoxEP19SPremiumUnitTextBoxii(void);
void _ZN12CFontManager12getTextWidthEPc(void);
void _ZN12CFontManager15getNameFuriganaEPcS0_S0_(void);
}
asm void CSubPlayScreenPremiumUnit::renderUnitName(int slot, Unit *unit)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x5c
    movs r4, r2
    mov r5, r0
    mov r8, #0
    addeq sp, sp, #0x5c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    add r3, r5, #0x20
    mov r2, #0xc
    mla r9, r1, r2, r3
    mov r0, r4
    bl STD_GetStringLength
    add r0, r0, r0, lsr #31
    mov r0, r0, asr #1
    mov r3, #0x28
    mov r1, r3, asr #2
    add r3, r3, r1, lsr #29
    mov r2, #0x80
    cmp r0, #8
    mov r0, r2, asr #2
    add r2, r2, r0, lsr #29
    mov r7, #1
    movlt r7, r8
    mov r6, #3
    cmp r7, #0
    mov r0, r5
    mov r1, r9
    mov r2, r2, asr #3
    mov r3, r3, asr #3
    moveq r6, #0
    bl _ZN25CSubPlayScreenPremiumUnit12allocTextBoxEP19SPremiumUnitTextBoxii
    ldr r0, [r9, #4]
    cmp r0, #0
    addeq sp, sp, #0x5c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    ldr r0, =gGameData
    ldrb r0, [r0, #0x89]
    cmp r0, #0
    bne _021254A8
    cmp r7, #0
    bne _021253F8
    ldr r0, =gFont8
    add r1, r4, #0x2c
    ldr r0, [r0]
    bl _ZN12CFontManager12getTextWidthEPc
    rsb r0, r0, #0x60
    add r0, r0, r0, lsr #31
    mov r6, r0, asr #1
_021253F8:
    add r5, sp, #0x3c
    mov r2, r4
    mov r0, r5
    add r1, r4, #0x2c
    bl _ZN12CFontManager15getNameFuriganaEPcS0_S0_
    mov r0, #3
    str r0, [sp]
    mov r2, #0
    str r2, [sp, #4]
    ldr r1, [r9, #4]
    mov r3, r5
    str r1, [sp, #8]
    ldrh r12, [r9, #8]
    ldr r0, =gFont8
    mov r1, r6
    mov r5, r12, lsl #3
    str r5, [sp, #0xc]
    ldrh r5, [r9, #0xa]
    mov r5, r5, lsl #3
    str r5, [sp, #0x10]
    str r2, [sp, #0x14]
    str r2, [sp, #0x18]
    ldr r0, [r0]
    ldr r5, [r0]
    ldr r5, [r5, #8]
    blx r5
    cmp r7, #0
    bne _02125484
    ldr r0, =gFont12Manager
    mov r1, r4
    ldr r0, [r0]
    bl _ZN12CFontManager12getTextWidthEPc
    rsb r0, r0, #0x60
    add r0, r0, r0, lsr #31
    mov r6, r0, asr #1
_02125484:
    mov r0, #3
    stmia sp, {r0, r8}
    ldr r1, [r9, #4]
    ldr r0, =gFont12Manager
    str r1, [sp, #8]
    ldrh r2, [r9, #8]
    mov r1, r6
    mov r3, r4
    b _02125534
_021254A8:
    add r7, sp, #0x1c
    mov r2, r4
    mov r0, r7
    add r1, r4, #0x2c
    bl _ZN12CFontManager15getNameFuriganaEPcS0_S0_
    mov r6, #3
    str r6, [sp]
    mov r5, #1
    str r5, [sp, #4]
    ldr r0, [r9, #4]
    mov r3, r7
    str r0, [sp, #8]
    ldrh r2, [r9, #8]
    ldr r0, =gFont8
    mov r1, r8
    mov r2, r2, lsl #3
    str r2, [sp, #0xc]
    ldrh r12, [r9, #0xa]
    mov r2, #2
    mov r7, r12, lsl #3
    str r7, [sp, #0x10]
    str r8, [sp, #0x14]
    str r8, [sp, #0x18]
    ldr r0, [r0]
    ldr r7, [r0]
    ldr r7, [r7, #8]
    blx r7
    str r6, [sp]
    str r5, [sp, #4]
    ldr r1, [r9, #4]
    ldr r0, =gFont12Manager
    str r1, [sp, #8]
    ldrh r2, [r9, #8]
    mov r3, r4
    mov r1, r8
_02125534:
    mov r2, r2, lsl #3
    str r2, [sp, #0xc]
    ldrh r4, [r9, #0xa]
    mov r2, #0xc
    mov r4, r4, lsl #3
    str r4, [sp, #0x10]
    str r8, [sp, #0x14]
    str r8, [sp, #0x18]
    ldr r0, [r0]
    ldr r4, [r0]
    ldr r4, [r4, #8]
    blx r4
    ldrh r2, [r9, #8]
    ldrh r1, [r9, #0xa]
    ldr r0, [r9, #4]
    mul r1, r2, r1
    mov r1, r1, lsl #5
    bl DC_FlushRange
    add sp, sp, #0x5c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::renderPendingTexts(int phase)
{
    Unit *unit = NULL;
    if (!this->textNeedsRender) {
        return;
    }
    this->textNeedsRender = 0;

    if (this->transferData.unit != NULL || this->transferData.unitNo != 0) {
        unit = (this->transferData.unit != NULL) ? this->transferData.unit : FindActiveUnitByNo(this->transferData.unitNo, FALSE);
    }

    if (phase == 1) {
        this->renderUnitName(0, unit);
        this->renderUnitName(1, unit);
    }
}
#else
extern "C" {
void _Z18FindActiveUnitByNoii(void);
void _ZN25CSubPlayScreenPremiumUnit14renderUnitNameEiP4Unit(void);
}
asm void CSubPlayScreenPremiumUnit::renderPendingTexts(int phase)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    ldrb r0, [r6, #0x11]
    mov r5, r1
    mov r4, #0
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r0, [r6, #0x18]
    strb r4, [r6, #0x11]
    cmp r0, #0
    bne _021255D4
    ldrh r0, [r6, #0x14]
    cmp r0, #0
    beq _021255D8
    mov r1, r4
    bl _Z18FindActiveUnitByNoii
    b _021255D4
_021255D4:
    mov r4, r0
_021255D8:
    cmp r5, #1
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r6
    mov r2, r4
    mov r1, #0
    bl _ZN25CSubPlayScreenPremiumUnit14renderUnitNameEiP4Unit
    mov r0, r6
    mov r2, r4
    mov r1, #1
    bl _ZN25CSubPlayScreenPremiumUnit14renderUnitNameEiP4Unit
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

void CSubPlayScreenPremiumUnit::addNumberToBg0(s16 x, int y, int digitW, int digitH, int value, int maxVal, int fileIdx, int palette)
{
    SBgPacHeader *pac = (SBgPacHeader *)this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    if (value > maxVal) {
        value = maxVal;
    }
    u16 *scr = (u16 *)((u8 *)pac + pac->screenOffset);
    if (value <= -1) {
        return;
    }
    do {
        int digit = value % 10;
        value /= 10;
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, (s8)x, (s8)y, (u8)digitW, (u8)digitH, (u8)palette,
            scr + digit * digitW * digitH);
        x--;
    } while (value > 0);
}

void CSubPlayScreenPremiumUnit::addPortraitElements(int bodySlot, int x, int y)
{
    SBgPacHeader *body = (SBgPacHeader *)this->files[bodySlot + 16].data;
    if (body != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, (s8)x, (s8)y, 8, 8, (u8)(bodySlot + 7),
            (u8 *)body + body->screenOffset);
    }

    SBgPacHeader *face = (SBgPacHeader *)this->files[15].data;
    if (face != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, (s8)x, (s8)y, 8, 8, 6,
            (u8 *)face + face->screenOffset);
    }
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::addTileSliceToBg0(int fileIdx, int palette, int sliceIdx, int x, int y, int w, int h)
{
    int sliceSize = sliceIdx * w * h;
    SBgPacHeader *pac = (SBgPacHeader *)this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    u16 *scr = (u16 *)((u8 *)pac + pac->screenOffset);
    gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, (s8)x, (s8)y, (u8)w, (u8)h, (u8)palette, scr + sliceSize);
}
#else
extern "C" {
void _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv(void);
}
asm void CSubPlayScreenPremiumUnit::addTileSliceToBg0(int fileIdx, int palette, int sliceIdx, int x, int y, int w, int h)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x20
    ldr lr, [sp, #0x38]
    mov r4, #0xc
    mul r5, r3, lr
    mla r3, r1, r4, r0
    ldr r0, [sp, #0x3c]
    ldr r12, [r3, #0x38]
    mul r4, r0, r5
    cmp r12, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r6, [r12, #0xc]
    ldr r3, [sp, #0x30]
    ldr r5, [sp, #0x34]
    mov r1, #1
    str r1, [sp]
    mov r3, r3, lsl #0x18
    mov r5, r5, lsl #0x18
    add r12, r12, r6
    and r6, r2, #0xff
    mov r2, #0
    str r1, [sp, #4]
    mov r3, r3, asr #0x18
    str r3, [sp, #8]
    mov r3, r5, asr #0x18
    str r3, [sp, #0xc]
    and r3, lr, #0xff
    str r3, [sp, #0x10]
    and r0, r0, #0xff
    str r0, [sp, #0x14]
    ldr r0, =gBgMenuManager
    mov r3, r2
    str r6, [sp, #0x18]
    add r4, r12, r4, lsl #1
    str r4, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    add sp, sp, #0x20
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::addNameElement(int slot)
{
    if (gGameData.superLinkNumber == 0) {
        SPremiumUnitTextBox *box = &this->textBoxes[slot];
        if (box->screen == NULL) {
            return;
        }
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, (s8)((slot * 128 + 8) / 8), 12,
            (u8)box->width, (u8)box->height, 0, box->screen);
    } else {
        if (this->textBoxes[0].screen == NULL) {
            return;
        }
        gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, 8, 12,
            (u8)this->textBoxes[0].width, (u8)this->textBoxes[0].height, 0, this->textBoxes[0].screen);
    }
}
#else
asm void CSubPlayScreenPremiumUnit::addNameElement(int slot)
{
    stmfd sp!, {r4, lr}
    sub sp, sp, #0x20
    ldr r2, =gGameData
    ldrb r2, [r2, #0x89]
    cmp r2, #0
    bne _02125948
    mov r3, #0xc
    mul r2, r1, r3
    add r0, r0, #0x20
    ldr r12, [r0, r2]
    add r2, r0, r2
    cmp r12, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r4, pc}
    mov r0, r1, lsl #7
    add r1, r0, #8
    mov r0, r1, asr #2
    add r0, r1, r0, lsr #29
    mov r0, r0, lsl #0x15
    ldrh r4, [r2, #0xa]
    ldrh lr, [r2, #8]
    mov r2, #1
    mov r0, r0, asr #0x18
    str r2, [sp]
    str r2, [sp, #4]
    str r0, [sp, #8]
    str r3, [sp, #0xc]
    and r0, lr, #0xff
    str r0, [sp, #0x10]
    and r0, r4, #0xff
    str r0, [sp, #0x14]
    mov r3, #0
    str r3, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r1, r2
    str r12, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    add sp, sp, #0x20
    ldmfd sp!, {r4, pc}
_02125948:
    ldr r12, [r0, #0x20]
    cmp r12, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r4, pc}
    ldrh r3, [r0, #0x2a]
    ldrh r2, [r0, #0x28]
    mov r1, #1
    mov r0, #8
    str r1, [sp]
    str r1, [sp, #4]
    str r0, [sp, #8]
    mov r0, #0xc
    str r0, [sp, #0xc]
    and r0, r2, #0xff
    str r0, [sp, #0x10]
    and r0, r3, #0xff
    str r0, [sp, #0x14]
    mov r3, #0
    str r3, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r2, r1
    str r12, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    add sp, sp, #0x20
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::addUnitStatElements(int side, Unit *unit)
{
    u8 lv = unit->getSaveData()->lv;
    int pos = GetUnitPositionType(unit);
    u8 gender = unit->base.gender;
    int element = gLogicThink.getUnitParam(unit, UNIT_PARAM_ELEMENT, 0);
    s16 maxSt = unit->getMaxSt();
    s16 maxTp = unit->getMaxTp();

    int posSlice = 0;
    switch (pos) {
    case 1:
        posSlice = 1;
        break;
    case 2:
        posSlice = 2;
        break;
    case 3:
        posSlice = 3;
        break;
    }

    int elemFile = 0;
    int elemPal;
    switch (element) {
    case 1:
        elemFile = 11;
        elemPal = 4;
        break;
    case 2:
        elemFile = 12;
        elemPal = 4;
        break;
    case 3:
        elemFile = 13;
        elemPal = 5;
        break;
    case 4:
        elemFile = 14;
        elemPal = 5;
        break;
    }

    if (gGameData.superLinkNumber == 0) {
        this->addTileSliceToBg0(3, 2, 0, (side * 128 + 72) / 8, 15, 2, 2);
        this->addNumberToBg0((s16)((side * 128 + 96) / 8), 15, 1, 2, lv, 99, 4, 2);
        if (posSlice >= 0) {
            this->addTileSliceToBg0(5, 2, posSlice, (side * 128 + 72) / 8, 17, 4, 2);
        }
        if (elemFile >= 0) {
            this->addTileSliceToBg0(elemFile, elemPal, 0, (side * 128 + 72) / 8, 19, 3, 2);
        }
        this->addTileSliceToBg0(6, 3, (gender == 1) ? 0 : 1, (side * 128 + 104) / 8, 17, 2, 2);
        this->addTileSliceToBg0(7, 2, 0, (side * 128 + 72) / 8, 21, 2, 1);
        this->addTileSliceToBg0(7, 2, 1, (side * 128 + 72) / 8, 22, 2, 1);
        this->addNumberToBg0((s16)((side * 128 + 104) / 8), 21, 1, 1, maxSt, 999, 8, 2);
        this->addNumberToBg0((s16)((side * 128 + 104) / 8), 22, 1, 1, maxTp, 999, 9, 2);
    } else {
        this->addTileSliceToBg0(3, 2, 0, 18, 15, 2, 2);
        this->addNumberToBg0(21, 15, 1, 2, lv, 99, 4, 2);
        if (posSlice >= 0) {
            this->addTileSliceToBg0(5, 2, posSlice, 18, 17, 4, 2);
        }
        if (elemFile >= 0) {
            this->addTileSliceToBg0(elemFile, elemPal, 0, 18, 19, 3, 2);
        }
        this->addTileSliceToBg0(6, 3, (gender == 1) ? 0 : 1, 22, 17, 2, 2);
        this->addTileSliceToBg0(7, 2, 0, 18, 21, 2, 1);
        this->addTileSliceToBg0(7, 2, 1, 18, 22, 2, 1);
        this->addNumberToBg0(22, 21, 1, 1, maxSt, 999, 8, 2);
        this->addNumberToBg0(22, 22, 1, 1, maxTp, 999, 9, 2);
    }
}
#else
extern "C" {
void _ZN4Unit11getSaveDataEv(void);
void _Z19GetUnitPositionTypeP4Unit(void);
void _ZN11CLogicThink12getUnitParamEP4Unitii(void);
void _ZN4Unit8getMaxStEv(void);
void _ZN4Unit8getMaxTpEv(void);
void _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii(void);
void _ZN25CSubPlayScreenPremiumUnit14addNumberToBg0Esiiiiiii(void);
}
asm void CSubPlayScreenPremiumUnit::addUnitStatElements(int side, Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x20
    mov r7, r2
    mov r5, r0
    mov r0, r7
    mov r4, r1
    bl _ZN4Unit11getSaveDataEv
    ldrb r10, [r0, #0x4a]
    mov r0, r7
    bl _Z19GetUnitPositionTypeP4Unit
    str r0, [sp, #0x1c]
    mov r9, #0
    ldr r0, =gLogicThink
    mov r1, r7
    mov r2, #0xf
    mov r3, r9
    ldrb r6, [r7, #0x5a]
    bl _ZN11CLogicThink12getUnitParamEP4Unitii
    str r0, [sp, #0x18]
    mov r0, r7
    bl _ZN4Unit8getMaxStEv
    str r0, [sp, #0x14]
    mov r0, r7
    bl _ZN4Unit8getMaxTpEv
    mov r11, r0
    ldr r0, [sp, #0x1c]
    cmp r0, #4
    addls pc, pc, r0, lsl #2
    b _02125A50
_02125A28:
    b _02125A50
    b _02125A3C
    b _02125A44
    b _02125A4C
    b _02125A50
_02125A3C:
    mov r9, #1
    b _02125A50
_02125A44:
    mov r9, #2
    b _02125A50
_02125A4C:
    mov r9, #3
_02125A50:
    ldr r0, [sp, #0x18]
    mov r7, #0
    cmp r0, #4
    addls pc, pc, r0, lsl #2
    b _02125A9C
_02125A64:
    b _02125A9C
    b _02125A78
    b _02125A84
    b _02125A8C
    b _02125A94
_02125A78:
    mov r7, #0xb
_02125A7C:
    mov r8, #4
    b _02125A9C
_02125A84:
    mov r7, #0xc
    b _02125A7C
_02125A8C:
    mov r7, #0xd
    b _02125A98
_02125A94:
    mov r7, #0xe
_02125A98:
    mov r8, #5
_02125A9C:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x89]
    cmp r0, #0
    bne _02125D04
    mov r0, r4, lsl #7
    add r1, r0, #0x48
    mov r0, r1, asr #2
    add r0, r1, r0, lsr #29
    mov r0, r0, asr #3
    str r0, [sp]
    mov r0, #0xf
    str r0, [sp, #4]
    mov r0, #2
    mov r2, #2
    str r0, [sp, #8]
    mov r3, r2
    str r3, [sp, #0xc]
    mov r0, r5
    mov r1, #3
    mov r3, #0
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    mov r0, #2
    stmia sp, {r0, r10}
    mov r1, r4, lsl #7
    add r3, r1, #0x60
    mov r0, #0x63
    mov r1, r3, asr #2
    add r1, r3, r1, lsr #29
    str r0, [sp, #8]
    mov r10, #4
    mov r1, r1, lsl #0xd
    str r10, [sp, #0xc]
    mov r0, #2
    str r0, [sp, #0x10]
    mov r2, #0xf
    mov r0, r5
    mov r1, r1, asr #0x10
    mov r3, #1
    bl _ZN25CSubPlayScreenPremiumUnit14addNumberToBg0Esiiiiiii
    cmp r9, #0
    blt _02125B7C
    mov r0, r4, lsl #7
    add r1, r0, #0x48
    mov r0, r1, asr #2
    add r0, r1, r0, lsr #29
    mov r0, r0, asr #3
    str r0, [sp]
    mov r0, #0x11
    stmib sp, {r0, r10}
    mov r2, #2
    mov r3, r9
    mov r9, r2
    mov r0, r5
    mov r1, #5
    str r9, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
_02125B7C:
    cmp r7, #0
    mov r1, #3
    mov r10, #1
    mov r9, #2
    blt _02125BC8
    mov r0, r4, lsl #7
    add r2, r0, #0x48
    mov r0, r2, asr #2
    add r0, r2, r0, lsr #29
    mov r0, r0, asr #3
    str r0, [sp]
    mov r0, #0x13
    stmib sp, {r0, r1}
    mov r0, r5
    mov r1, r7
    mov r2, r8
    mov r3, #0
    str r9, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
_02125BC8:
    mov r0, r4, lsl #7
    add r1, r0, #0x68
    mov r0, r1, asr #2
    add r0, r1, r0, lsr #29
    mov r0, r0, asr #3
    str r0, [sp]
    mov r0, #0x11
    stmib sp, {r0, r9}
    mov r3, #1
    cmp r6, #1
    moveq r3, #0
    mov r0, r5
    mov r1, #6
    mov r2, #3
    str r9, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    mov r0, r4, lsl #7
    add r1, r0, #0x48
    mov r0, r1, asr #2
    add r0, r1, r0, lsr #29
    mov r0, r0, asr #3
    str r0, [sp]
    mov r6, #0x15
    mov r7, #7
    stmib sp, {r6, r9}
    mov r0, r5
    mov r1, r7
    mov r2, r9
    mov r3, #0
    str r10, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    mov r0, r4, lsl #7
    add r1, r0, #0x48
    mov r0, r1, asr #2
    add r0, r1, r0, lsr #29
    mov r0, r0, asr #3
    str r0, [sp]
    mov r8, #0x16
    stmib sp, {r8, r9}
    mov r0, r5
    mov r1, r7
    mov r2, r9
    mov r3, r10
    str r10, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    mov r1, r4, lsl #7
    add r3, r1, #0x68
    mov r1, r3, asr #2
    add r1, r3, r1, lsr #29
    mov r1, r1, lsl #0xd
    ldr r0, [sp, #0x14]
    add r7, r7, #0x3e0
    str r10, [sp]
    stmib sp, {r0, r7}
    mov r0, #8
    str r0, [sp, #0xc]
    mov r2, r6
    str r9, [sp, #0x10]
    mov r0, r5
    mov r1, r1, asr #0x10
    mov r3, r10
    bl _ZN25CSubPlayScreenPremiumUnit14addNumberToBg0Esiiiiiii
    stmia sp, {r10, r11}
    mov r1, r4, lsl #7
    add r4, r1, #0x68
    str r7, [sp, #8]
    mov r1, #9
    str r1, [sp, #0xc]
    mov r1, r4, asr #2
    add r1, r4, r1, lsr #29
    mov r1, r1, lsl #0xd
    mov r0, r5
    mov r2, r8
    mov r3, r10
    mov r1, r1, asr #0x10
    str r9, [sp, #0x10]
    bl _ZN25CSubPlayScreenPremiumUnit14addNumberToBg0Esiiiiiii
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02125D04:
    mov r0, #0x12
    str r0, [sp]
    mov r4, #2
    mov r0, #0xf
    stmib sp, {r0, r4}
    mov r0, r5
    mov r2, r4
    str r4, [sp, #0xc]
    mov r1, #3
    mov r3, #0
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    stmia sp, {r4, r10}
    mov r0, #0x63
    str r0, [sp, #8]
    mov r10, #4
    str r10, [sp, #0xc]
    mov r2, #0xf
    mov r0, r5
    mov r1, #0x15
    mov r3, #1
    str r4, [sp, #0x10]
    bl _ZN25CSubPlayScreenPremiumUnit14addNumberToBg0Esiiiiiii
    cmp r9, #0
    blt _02125D8C
    mov r0, #0x12
    str r0, [sp]
    mov r0, #0x11
    stmib sp, {r0, r10}
    mov r0, r5
    mov r2, r4
    mov r3, r9
    mov r1, #5
    str r4, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
_02125D8C:
    cmp r7, #0
    mov r0, #3
    mov r9, #1
    mov r4, #2
    blt _02125DCC
    mov r1, #0x12
    str r1, [sp]
    mov r1, #0x13
    str r1, [sp, #4]
    str r0, [sp, #8]
    mov r0, r5
    mov r1, r7
    mov r2, r8
    mov r3, #0
    str r4, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
_02125DCC:
    mov r8, #0x16
    str r8, [sp]
    mov r0, #0x11
    stmib sp, {r0, r4}
    mov r3, #1
    cmp r6, #1
    moveq r3, #0
    mov r0, r5
    mov r1, #6
    mov r2, #3
    str r4, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    mov r7, #0x12
    mov r10, #7
    str r7, [sp]
    mov r6, #0x15
    str r6, [sp, #4]
    str r4, [sp, #8]
    mov r0, r5
    str r9, [sp, #0xc]
    mov r1, r10
    mov r2, r4
    mov r3, #0
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    stmia sp, {r7, r8}
    str r4, [sp, #8]
    mov r0, r5
    mov r1, r10
    mov r2, r4
    mov r3, r9
    str r9, [sp, #0xc]
    bl _ZN25CSubPlayScreenPremiumUnit17addTileSliceToBg0Eiiiiiii
    ldr r0, [sp, #0x14]
    add r7, r10, #0x3e0
    str r9, [sp]
    stmib sp, {r0, r7}
    mov r0, #8
    str r0, [sp, #0xc]
    mov r2, r6
    str r4, [sp, #0x10]
    mov r0, r5
    mov r1, r8
    mov r3, r9
    bl _ZN25CSubPlayScreenPremiumUnit14addNumberToBg0Esiiiiiii
    stmia sp, {r9, r11}
    str r7, [sp, #8]
    mov r1, #9
    str r1, [sp, #0xc]
    mov r0, r5
    mov r3, r9
    mov r1, r8
    mov r2, r8
    str r4, [sp, #0x10]
    bl _ZN25CSubPlayScreenPremiumUnit14addNumberToBg0Esiiiiiii
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenPremiumUnit::buildUnitElements(void)
{
    Unit *unit = this->transferData.unit;
    if (unit == NULL) {
        if (this->transferData.unitNo == 0) {
            return;
        }
        unit = FindActiveUnitByNo(this->transferData.unitNo, FALSE);
    }
    if (unit == NULL) {
        return;
    }

    if (gGameData.superLinkNumber == 0) {
        this->addPortraitElements(0, 3, 15);
        this->addPortraitElements(1, 17, 15);
        this->addNameElement(0);
        this->addNameElement(1);
        this->addUnitStatElements(1, unit);
        this->addBg2PacElement(10, 1, 0, 3, 15, 8, 8);
        this->addBg2PacElement(10, 1, 0x80, 17, 15, 8, 8);
    } else {
        this->addPortraitElements(1, 7, 15);
        this->addNameElement(1);
        this->addUnitStatElements(1, unit);
        this->addBg2PacElement(10, 1, 0, 7, 15, 8, 8);
    }
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::addBg2PacElement(int fileIdx, int palette, int byteOffset, int x, int y, int w, int h)
{
    SBgPacHeader *pac = (SBgPacHeader *)this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    u8 *scr = (u8 *)pac + pac->screenOffset;
    gBgMenuManager.addStatic(ENGINE_SUB, 2, 0, 1, 1, (s8)x, (s8)y, (u8)w, (u8)h, (u8)palette, scr + byteOffset);
}
#else
asm void CSubPlayScreenPremiumUnit::addBg2PacElement(int fileIdx, int palette, int byteOffset, int x, int y, int w, int h)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x20
    mov r12, #0xc
    mla r0, r1, r12, r0
    ldr r6, [r0, #0x38]
    cmp r6, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r12, [r6, #0xc]
    ldr r0, [sp, #0x30]
    ldr r4, [sp, #0x34]
    mov r1, #1
    str r1, [sp]
    mov r0, r0, lsl #0x18
    mov lr, r4, lsl #0x18
    ldr r5, [sp, #0x38]
    ldr r4, [sp, #0x3c]
    add r12, r6, r12
    and r2, r2, #0xff
    add r12, r3, r12
    str r1, [sp, #4]
    mov r0, r0, asr #0x18
    str r0, [sp, #8]
    mov r0, lr, asr #0x18
    str r0, [sp, #0xc]
    and r0, r5, #0xff
    str r0, [sp, #0x10]
    and r0, r4, #0xff
    str r0, [sp, #0x14]
    str r2, [sp, #0x18]
    ldr r0, =gBgMenuManager
    mov r2, #2
    mov r3, #0
    str r12, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    add sp, sp, #0x20
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

void CSubPlayScreenPremiumUnit::buildMenuElements(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);
    this->addBg2PacElement(1, 0, 0, 0, 0, 32, 24);
    this->addTileSliceToBg0(2, 1, 0, 13, 7, 6, 6);
    this->buildUnitElements();
}

void CSubPlayScreenPremiumUnit::updateMenuGraphics(void)
{
    gBgMenuManager.updateGraphics(ENGINE_SUB);
}

int CSubPlayScreenPremiumUnit::setupTextBoxScreen(int slot, int tileOffset)
{
    SPremiumUnitTextBox *box = &this->textBoxes[slot];
    if (box->screen != NULL) {
        tileOffset = Graphics::SetupScreen(box->screen, box->width * box->height * 2, tileOffset + 1, 0);
    }
    return tileOffset;
}

u32 CSubPlayScreenPremiumUnit::loadTextBoxBg1Char(int slot, u32 charOffset)
{
    SPremiumUnitTextBox *box = &this->textBoxes[slot];
    if (box->tiles != NULL) {
        GXS_LoadBG1Char(box->tiles, charOffset, box->width * box->height * 0x20);
        charOffset += box->width * box->height * 0x20;
    }
    return charOffset;
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::setupBg0Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    void *pac = this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    *tileOffset = Graphics::SetupScreen(pac, *tileOffset + 1, palette);
    *charOffset = Graphics::LoadBGXCharSub(0, this->files[fileIdx].data, *charOffset);
    Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, palette);
}
#else
extern "C" {
void _ZN8Graphics11SetupScreenEPvii(void);
void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
void _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti(void);
}
asm void CSubPlayScreenPremiumUnit::setupBg0Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r12, #0xc
    mul r5, r1, r12
    add r4, r0, #0x38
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
    mov r0, #0
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    str r0, [r7]
    mov r0, r6
    mov r2, r9
    mov r1, #1
    bl _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::setupBg2Pac(int fileIdx, int extPlttSlot, int *tileOffset, u32 *charOffset)
{
    SBgPacHeader *pac = (SBgPacHeader *)this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    *tileOffset = Graphics::SetupScreen(pac, *tileOffset + 1, extPlttSlot);
    *charOffset = Graphics::LoadBGXCharSub(2, this->files[fileIdx].data, *charOffset);

    GXS_BeginLoadBGExtPltt();
    GXS_LoadBGExtPltt((u8 *)pac + pac->plttOffs, 0x4000 + (extPlttSlot << 9), pac->plttSize);
    GXS_EndLoadBGExtPltt();
}
#else
asm void CSubPlayScreenPremiumUnit::setupBg2Pac(int fileIdx, int extPlttSlot, int *tileOffset, u32 *charOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r4, #0xc
    mul r6, r1, r4
    add r5, r0, #0x38
    ldr r7, [r5, r6]
    ldr r8, [sp, #0x20]
    mov r4, r2
    mov r9, r3
    cmp r7, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r1, [r9]
    mov r0, r7
    add r1, r1, #1
    bl _ZN8Graphics11SetupScreenEPvii
    str r0, [r9]
    ldr r1, [r5, r6]
    ldr r2, [r8]
    mov r0, #2
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    str r0, [r8]
    bl GXS_BeginLoadBGExtPltt
    mov r1, r4, lsl #9
    ldmib r7, {r0, r2}
    add r0, r7, r0
    add r1, r1, #0x4000
    bl GXS_LoadBGExtPltt
    bl GXS_EndLoadBGExtPltt
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenPremiumUnit::uploadGraphics(void)
{
    int bg0Tile;
    int bg2Tile;
    u32 bg0Char;
    u32 bg2Char;

    bg2Tile = 0;
    bg2Char = 0x40;
    this->setupBg2Pac(1, 0, &bg2Tile, &bg2Char);
    this->setupBg2Pac(10, 1, &bg2Tile, &bg2Char);

    MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);

    MIi_CpuClearFast(0, G2S_GetBG0CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG0CharPtr(), 0x20);

    bg0Tile = 0;
    bg0Char = 0x20;

    int bg1Tile = this->setupTextBoxScreen(0, 0);
    u32 bg1Char = this->loadTextBoxBg1Char(0, 0x20);
    bg1Tile = this->setupTextBoxScreen(1, bg1Tile);
    bg1Char = this->loadTextBoxBg1Char(1, bg1Char);

    for (int i = 0; i < 2; i++) {
        if (this->files[i + 16].data != NULL) {
            bg1Tile = Graphics::SetupScreen(this->files[i + 16].data, bg1Tile + 1, i + 7);
            bg1Char = Graphics::LoadBGXCharSub(1, this->files[i + 16].data, bg1Char);
        }
        if (this->files[i + 18].data != NULL) {
            Graphics::LoadTempPalette((GXBGPltt16 *)this->files[i + 18].data, ENGINE_SUB, i + 7);
        }
    }

    const SBg0PacEntry *entry = gPremiumUnitBg0PacTable;
    do {
        this->setupBg0Pac(entry->fileIdx, entry->palette, &bg0Tile, &bg0Char);
        entry++;
    } while (entry->fileIdx != 0);

    this->setupBg0Pac(15, 6, &bg0Tile, &bg0Char);
    Graphics::LoadBGPaletteSub();
}
#else
extern "C" {
void _ZN25CSubPlayScreenPremiumUnit11setupBg2PacEiiPiPm(void);
void _ZN25CSubPlayScreenPremiumUnit18setupTextBoxScreenEii(void);
void _ZN25CSubPlayScreenPremiumUnit18loadTextBoxBg1CharEim(void);
void _ZN8Graphics15LoadTempPaletteEP10GXBGPltt1612EngineSelecti(void);
void _ZN25CSubPlayScreenPremiumUnit11setupBg0PacEiiPiPm(void);
void _ZN8Graphics16LoadBGPaletteSubEv(void);
}
asm void CSubPlayScreenPremiumUnit::uploadGraphics(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    mov r6, #0
    add r4, sp, #0xc
    mov r8, #0x40
    mov r5, #1
    add r7, sp, #4
    mov r10, r0
    mov r1, r5
    mov r2, r6
    mov r3, r4
    str r6, [sp, #0xc]
    str r8, [sp, #4]
    str r7, [sp]
    bl _ZN25CSubPlayScreenPremiumUnit11setupBg2PacEiiPiPm
    mov r0, r10
    mov r2, r5
    mov r3, r4
    mov r1, #0xa
    str r7, [sp]
    bl _ZN25CSubPlayScreenPremiumUnit11setupBg2PacEiiPiPm
    bl G2S_GetBG1CharPtr
    mov r4, #0x20
    mov r1, r0
    mov r0, r6
    mov r2, r4
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r4
    bl DC_FlushRange
    bl G2S_GetBG0CharPtr
    mov r1, r0
    mov r0, r6
    mov r2, r4
    bl MIi_CpuClearFast
    bl G2S_GetBG0CharPtr
    mov r1, r4
    bl DC_FlushRange
    mov r0, r10
    mov r1, r6
    mov r2, r6
    str r6, [sp, #0x10]
    str r4, [sp, #8]
    bl _ZN25CSubPlayScreenPremiumUnit18setupTextBoxScreenEii
    mov r2, r4
    mov r4, r0
    mov r0, r10
    mov r1, r6
    bl _ZN25CSubPlayScreenPremiumUnit18loadTextBoxBg1CharEim
    mov r2, r4
    mov r4, r0
    mov r0, r10
    mov r1, r5
    bl _ZN25CSubPlayScreenPremiumUnit18setupTextBoxScreenEii
    mov r8, r0
    mov r1, r5
    mov r2, r4
    mov r0, r10
    bl _ZN25CSubPlayScreenPremiumUnit18loadTextBoxBg1CharEim
    mov r9, r0
    mov r11, r5
    mov r4, #0xc
_021263D0:
    mla r7, r6, r4, r10
    ldr r0, [r7, #0xf8]
    cmp r0, #0
    beq _02126404
    add r1, r8, #1
    add r2, r6, #7
    bl _ZN8Graphics11SetupScreenEPvii
    mov r8, r0
    ldr r1, [r7, #0xf8]
    mov r0, r5
    mov r2, r9
    bl _ZN8Graphics14LoadBGXCharSubEiPvm
    mov r9, r0
_02126404:
    ldr r0, [r7, #0x110]
    cmp r0, #0
    beq _0212641C
    mov r1, r11
    add r2, r6, #7
    bl _ZN8Graphics15LoadTempPaletteEP10GXBGPltt1612EngineSelecti
_0212641C:
    add r6, r6, #1
    cmp r6, #2
    blt _021263D0
    ldr r6, =gPremiumUnitBg0PacTable
    add r5, sp, #8
    add r4, sp, #0x10
_02126434:
    mov r0, r10
    mov r3, r4
    ldmia r6, {r1, r2}
    str r5, [sp]
    bl _ZN25CSubPlayScreenPremiumUnit11setupBg0PacEiiPiPm
    ldr r0, [r6, #8]!
    cmp r0, #0
    bne _02126434
    mov r0, r10
    mov r3, r4
    mov r1, #0xf
    mov r2, #6
    str r5, [sp]
    bl _ZN25CSubPlayScreenPremiumUnit11setupBg0PacEiiPiPm
    bl _ZN8Graphics16LoadBGPaletteSubEv
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenPremiumUnit::init(void)
{
    ResetSubGraphicsMode();
    SetupSubGraphicsMode(12);

    G2S_SetBG0Priority(0);
    G2S_SetBG1Priority(1);
    G2S_SetBG2Priority(2);
    G2S_SetBG3Priority(3);

    MI_CpuFill8(this->textBoxes, 0, sizeof(this->textBoxes));
    MI_CpuFill8(this->files, 0, sizeof(this->files));

    this->tempUnitBuffer = gAllocator.allocate(0x98);
    this->textNeedsRender = 0;
    this->transferData.unitNo = 0;
    this->transferData.extraFlag = 0;
    this->transferData.forceReload = 0;
    this->transferData.unit = NULL;

    this->loadPackHeaders();

    gBgMenuManager.init(ENGINE_SUB);
    gBgMenuManager.setScreens(ENGINE_SUB, G2S_GetBG0ScrPtr(), G2S_GetBG1ScrPtr(), G2S_GetBG2ScrPtr());
}

void CSubPlayScreenPremiumUnit::update(BOOL param)
{
    (void)param;

    switch (this->screenState) {
    case 0:
    case 2:
    case 5:
        break;
    case 1:
        if (Archive::TryFinalize(this->headerFiles, 3)) {
            this->screenState = 2;
        }
        break;
    case 3:
        this->renderPendingTexts(this->loadPhase);
        if (Archive::TryFinalize(this->files, 20)) {
            switch (this->loadPhase) {
            case 1:
                this->loadFiles(2);
                break;
            case 2:
                this->unpackFiles();
                this->applySkinPalettes();
                this->screenState = 5;
                break;
            }
        }
        break;
    case 4:
        this->buildMenuElements();
        Graphics::FadeInSub(3);
        this->screenState = 6;
    case 6:
        this->updateMenuGraphics();
        break;
    case 7:
        if (!this->isFading()) {
            this->freeFiles();
            this->loadFiles(1);
        }
        break;
    case 8:
        this->freeFiles();
        this->loadFiles(1);
        break;
    }
}

void CSubPlayScreenPremiumUnit::updateLate(void)
{
    switch (this->screenState) {
    case 5:
        this->uploadGraphics();
        this->screenState = 4;
        break;
    case 6:
        gBgMenuManager.draw(ENGINE_SUB);
        break;
    }
}

void CSubPlayScreenPremiumUnit::close(void)
{
    this->freeFiles();
    this->freePackHeaders();

    for (int i = 0; i < 2; i++) {
        if (this->textBoxes[i].screen != NULL) {
            gAllocator.deallocate(this->textBoxes[i].screen);
            this->textBoxes[i].screen = NULL;
        }
        if (this->textBoxes[i].tiles != NULL) {
            gAllocator.deallocate(this->textBoxes[i].tiles);
            this->textBoxes[i].tiles = NULL;
        }
    }

    if (this->tempUnitBuffer != NULL) {
        gAllocator.deallocate(this->tempUnitBuffer);
        this->tempUnitBuffer = NULL;
    }

    gBgMenuManager.finalize(ENGINE_SUB);
    ResetSubGraphicsMode();
    this->screenManager->startGraphics(1);
}
