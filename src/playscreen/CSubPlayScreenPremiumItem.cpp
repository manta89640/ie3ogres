// clang-format off
#include "playscreen/CSubPlayScreenPremiumItem.hpp"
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

struct SSfpFileEntry {
    char *name;
    int fileIdx;
};

struct SBg0PacEntry {
    int fileIdx;
    int palette;
};

struct SSfpFileInit {
    SSfpFileEntry entries[6];
};

extern "C" const SBg0PacEntry gPremiumItemBg0PacTable[];
extern "C" const SSfpFileInit gPremiumItemSfpInit;

int CSubPlayScreenPremiumItem::transfer(void *data)
{
    SPremiumItemTransferData *req = (SPremiumItemTransferData *)data;
    if (req == NULL) {
        return -1;
    }

    if (this->screenState == 0 || this->screenState == 1 ||
        (u32)(this->screenState - 3) <= 2) {
        return 0;
    }

    if (this->transferData.itemId == req->itemId && req->forceReload == 0) {
        return 0;
    }

    req->forceReload = 0;
    this->transferData = *req;
    this->freeFiles();
    this->loadFiles(1);
    return 1;
}

void CSubPlayScreenPremiumItem::loadIconHeader(void)
{
    MI_CpuFill8(&this->iconHeaderFile, 0, sizeof(this->iconHeaderFile));
    Archive::RequestNewRead("/data_iz/pic3d/ih.pkh", &this->iconHeaderFile);
    this->screenState = 1;
}

void CSubPlayScreenPremiumItem::freeIconHeader(void)
{
    Archive::Close(&this->iconHeaderFile, 1);
    Archive::Deallocate(&this->iconHeaderFile);
}

#pragma optimization_level 2
#pragma opt_common_subs off
void CSubPlayScreenPremiumItem::unpackFiles(void)
{
    char bgName0[32];
    char bgName1[32];
    char bgName3[32];

    MI_CpuFill8(bgName0, 0, sizeof(bgName0));
    MI_CpuFill8(bgName1, 0, sizeof(bgName1));
    MI_CpuFill8(bgName3, 0, sizeof(bgName3));

    STD_TSPrintf(bgName0, "piup_bg%02d.pac", gGameData.superLinkNumber * 10);
    STD_TSPrintf(bgName1, "piup_bg%02d.pac", gGameData.superLinkNumber * 10 + 1);
    STD_TSPrintf(bgName3, "piup_bg%02d.pac", gGameData.superLinkNumber * 10 + 3);

    SSfpFileInit init = gPremiumItemSfpInit;
    init.entries[0].name = bgName0;
    init.entries[1].name = bgName1;
    init.entries[2].name = bgName3;

    void *sfp = this->files[0].data;
    if (sfp == NULL) {
        return;
    }

    for (SSfpFileEntry *e = init.entries; e->name != NULL; e++) {
        Archive::ReadFromSFP(e->name, &this->files[e->fileIdx], (char *)sfp);
    }

    this->loadObjFromPac(4, 4, 0x800);
}
#pragma opt_common_subs reset
#pragma optimization_level reset

void CSubPlayScreenPremiumItem::loadUnitFaces(void)
{
    for (int i = 0; i < 4; i++) {
        u16 unitNo = this->transferData.unitNos[i];
        if (unitNo == 0) {
            continue;
        }
        st_unit_base unitBase;
        if (!gLogicThink.getUnitBase(unitNo, &unitBase)) {
            continue;
        }
        s32 offset;
        size_t size;
        if (Archive::PackHeaderGetOffsetAndSize(this->iconHeaderFile.data, unitBase.unitNo, &offset, &size)) {
            Archive::RequestNewReadEx("/data_iz/pic3d/ih.pkb", &this->files[i + 6], offset, size, 1);
        }
    }
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumItem::decodeUnitFaces(void)
{
    for (int i = 0; i < 4; i++) {
        u16 unitNo = this->transferData.unitNos[i];
        if (unitNo == 0) {
            continue;
        }
        st_unit_base unitBase;
        if (!gLogicThink.getUnitBase(unitNo, &unitBase)) {
            continue;
        }
        u8 *faceData = (u8 *)this->files[i + 6].data;
        if (faceData == NULL) {
            continue;
        }

        u32 *src = (u32 *)(faceData + 0x20);
        u32 *dst = (u32 *)(this->objTiles + (i << 9));
        for (int ty = 0; ty < 4; ty++) {
            for (int tx = 0; tx < 4; tx++) {
                for (int row = 0; row < 8; row++) {
                    *dst++ = src[row * 4];
                }
                src++;
            }
            src += 28;
        }

        u32 *palSrc = (u32 *)(faceData + 0x220);
        u32 *palDst = (u32 *)((u8 *)this->objPalette + (i << 5));
        for (int p = 0; p < 8; p++) {
            *palDst++ = *palSrc++;
        }
    }
    this->objNeedsUpload = 1;
}
#else
extern "C" {
void _ZN11CLogicThink11getUnitBaseEtP12st_unit_base(void);
}
asm void CSubPlayScreenPremiumItem::decodeUnitFaces(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x68
    mov r4, #0
    mov r6, r0
    mov r5, r4
_02125014:
    add r0, r6, r5, lsl #1
    ldrh r1, [r0, #0x80]
    cmp r1, #0
    beq _021250BC
    ldr r0, =gLogicThink
    add r2, sp, #0
    bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
    cmp r0, #0
    movne r0, #0xc
    mlane r0, r5, r0, r6
    ldrne r2, [r0, #0x118]
    cmpne r2, #0
    beq _021250BC
    ldr r0, [r6, #0x14]
    add r1, r2, #0x20
    add r7, r0, r5, lsl #9
    mov r3, #0
_02125058:
    mov r12, r4
_0212505C:
    mov lr, r4
_02125060:
    mov r0, lr, lsl #2
    ldr r0, [r1, r0, lsl #2]
    add lr, lr, #1
    cmp lr, #8
    str r0, [r7], #4
    blt _02125060
    add r12, r12, #1
    cmp r12, #4
    add r1, r1, #4
    blt _0212505C
    add r3, r3, #1
    cmp r3, #4
    add r1, r1, #0x70
    blt _02125058
    ldr r0, [r6, #0x18]
    add r2, r2, #0x220
    add r3, r0, r5, lsl #5
    mov r1, #0
_021250A8:
    ldr r0, [r2], #4
    add r1, r1, #1
    cmp r1, #8
    str r0, [r3], #4
    blt _021250A8
_021250BC:
    add r5, r5, #1
    cmp r5, #4
    blt _02125014
    mov r0, #1
    strb r0, [r6, #0x7c]
    add sp, sp, #0x68
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenPremiumItem::loadObjFromPac(int fileIdx, int paletteSlot, u32 tileOffset)
{
    SBgPacHeader *pac = (SBgPacHeader *)this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    u16 *scr = (u16 *)((u8 *)pac + pac->screenOffset);
    u8 *dst = this->objTiles + tileOffset;
    for (u32 i = 0; i < (pac->screenSize >> 1); i++) {
        u32 tile = *scr++ & 0x1FF;
        MIi_CpuCopy32((u8 *)pac + pac->charOffset + (tile << 5), dst, 0x20);
        dst += 0x20;
    }

    u32 *palSrc = (u32 *)((u8 *)pac + pac->plttOffs);
    u32 *palDst = (u32 *)((u8 *)this->objPalette + (paletteSlot << 5));
    for (int i = 0; i < 8; i++) {
        *palDst++ = *palSrc++;
    }
}
#else
asm void CSubPlayScreenPremiumItem::loadObjFromPac(int fileIdx, int paletteSlot, u32 tileOffset)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r10, r0
    mov r0, #0xc
    mla r0, r1, r0, r10
    ldr r8, [r0, #0xd0]
    mov r9, r2
    cmp r8, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r2, [r10, #0x14]
    ldr r1, [r8, #0xc]
    ldr r0, [r8, #0x10]
    add r5, r2, r3
    add r6, r8, r1
    movs r0, r0, lsr #1
    mov r7, #0
    beq _02125154
    mov r4, #0x20
_02125120:
    ldrh r0, [r6], #2
    ldr r2, [r8, #0x14]
    mov r1, r5
    add r3, r8, r2
    mov r0, r0, lsl #0x17
    mov r2, r4
    add r0, r3, r0, lsr #18
    bl MIi_CpuCopy32
    ldr r0, [r8, #0x10]
    add r7, r7, #1
    cmp r7, r0, lsr #1
    add r5, r5, #0x20
    blo _02125120
_02125154:
    ldr r1, [r8, #4]
    ldr r0, [r10, #0x18]
    add r2, r8, r1
    add r3, r0, r9, lsl #5
    mov r1, #0
_02125168:
    ldr r0, [r2], #4
    add r1, r1, #1
    cmp r1, #8
    str r0, [r3], #4
    blt _02125168
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
void CSubPlayScreenPremiumItem::updateOam(void)
{
    GXOamAttr *oam = &this->oamAttrs[0];
    for (int i = 0; i < 4; i++, oam++) {
        if (this->transferData.unitNos[i] == 0) {
            MI_CpuFill8(oam, 0xC0, sizeof(GXOamAttr));
        } else {
            int y = (i >> 1) * 40 + 102;
            int x = (i & 1) * 56 + 4;
            oam->attr01 = (y & 0xFF) | 0x80000000 | (x << 16);
            oam->attr2 = (u16)((i << 4) | 0x400 | ((i + 1) << 12));
        }
    }

    GXOamAttr *digitOam = &this->oamAttrs[4];
    for (int i = 0; i < 4; i++, digitOam += 2) {
        if (this->transferData.unitNos[i] == 0) {
            MI_CpuFill8(digitOam, 0xC0, sizeof(GXOamAttr) * 2);
        } else {
            int count = this->transferData.unitCounts[i];
            int y = (i >> 1) * 40 + 112;
            int x = (i & 1) * 56 + 54;
            u32 attr0 = (y & 0xFF) | 0x8000;
            digitOam[0].attr01 = attr0 | (x << 16);
            digitOam[0].attr2 = (u16)(((count % 10) * 2 + 0x40) | 0x5400);

            if (this->transferData.unitCounts[i] < 10) {
                MI_CpuFill8(&digitOam[1], 0xC0, sizeof(GXOamAttr));
            } else {
                int tensX = (x - 8) & 0x1FF;
                digitOam[1].attr01 = attr0 | (tensX << 16);
                digitOam[1].attr2 = (u16)(((this->transferData.unitCounts[i] / 10) * 2 + 0x40) | 0x5400);
            }
        }
    }
}
#else
asm void CSubPlayScreenPremiumItem::updateOam(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r6, r0
    add r7, r6, #0x1c
    mov r8, #0
    mov r5, #0xc0
    mov r4, #8
    mov r9, #0x38
    mov r10, #0x28
_021251A0:
    add r0, r6, r8, lsl #1
    ldrh r0, [r0, #0x80]
    cmp r0, #0
    bne _021251C4
    mov r0, r7
    mov r1, r5
    mov r2, r4
    bl MI_CpuFill8
    b _02125200
_021251C4:
    mov r0, r8, asr #1
    mul r1, r0, r10
    and r0, r8, #1
    mul r2, r0, r9
    add r0, r1, #0x66
    and r1, r0, #0xff
    mov r0, r8, lsl #4
    add r2, r2, #4
    orr r1, r1, #0x80000000
    orr r2, r1, r2, lsl #16
    add r1, r8, #1
    orr r0, r0, #0x400
    str r2, [r7]
    orr r0, r0, r1, lsl #12
    strh r0, [r7, #4]
_02125200:
    add r8, r8, #1
    cmp r8, #4
    add r7, r7, #8
    blt _021251A0
    ldr r9, =0x66666667
    add r5, r6, #0x3c
    mov r4, #0
    mov r11, #0xc0
    mov r7, #0x38
    mov r8, #0xa
    mov r10, #0x28
_0212522C:
    add r0, r6, r4, lsl #1
    ldrh r0, [r0, #0x80]
    cmp r0, #0
    bne _02125250
    mov r0, r5
    mov r1, r11
    mov r2, #0x10
_02125248:
    bl MI_CpuFill8
    b _021252EC
_02125250:
    add r3, r6, r4
    ldrb r1, [r3, #0x88]
    mov r0, r4, asr #1
    mul r2, r0, r10
    add r0, r2, #0x70
    and r0, r0, #0xff
    orr r0, r0, #0x8000
    and r2, r4, #1
    mul r12, r2, r7
    add r12, r12, #0x36
    smull lr, r2, r9, r1
    mov lr, r1, lsr #0x1f
    add r2, lr, r2, asr #2
    smull r2, lr, r8, r2
    sub r2, r1, r2
    mov r1, r2, lsl #1
    add r1, r1, #0x40
    orr r1, r1, #0x5400
    orr r2, r0, r12, lsl #16
    str r2, [r5]
    strh r1, [r5, #4]
    ldrb r1, [r3, #0x88]
    cmp r1, #0xa
    bhs _021252C0
    mov r1, #0xc0
    mov r2, #8
    add r0, r5, #8
    b _02125248
_021252C0:
    sub r2, r12, #8
    mov r2, r2, lsl #0x17
    orr r3, r0, r2, lsr #7
    smull r0, r2, r9, r1
    str r3, [r5, #8]
    mov r0, r1, lsr #0x1f
    add r2, r0, r2, asr #2
    mov r0, r2, lsl #1
    add r0, r0, #0x40
    orr r0, r0, #0x5400
    strh r0, [r5, #0xc]
_021252EC:
    add r4, r4, #1
    cmp r4, #4
    add r5, r5, #0x10
    blt _0212522C
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CSubPlayScreenPremiumItem::loadFiles(int phase)
{
    this->loadPhase = phase;

    switch (phase) {
    case 1:
        MI_CpuFill8(this->files, 0, sizeof(this->files));
        MIi_CpuClearFast(0, gSubScreen1, sizeof(gSubScreen1));
        DC_FlushRange(gSubScreen1, sizeof(gSubScreen1));
        MIi_CpuClearFast(0, gSubScreen0, sizeof(gSubScreen0));
        DC_FlushRange(gSubScreen0, sizeof(gSubScreen0));
        Archive::RequestNewRead("/data_iz/pic2d/SPSPi.SPF_", &this->files[0]);
        this->textNeedsRender = 1;
        break;
    case 2:
        this->loadUnitFaces();
        this->textNeedsRender = 1;
        break;
    }

    this->screenState = 3;
}

void CSubPlayScreenPremiumItem::freeFiles(void)
{
    Archive::Close(this->files, 10);
    for (int i = 0; i < 10; i++) {
        Archive::Deallocate(&this->files[i]);
    }
}

void CSubPlayScreenPremiumItem::allocTextBox(SPremiumTextBox *box, int width, int height)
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

void CSubPlayScreenPremiumItem::renderUnitName(int slot, u16 unitNo)
{
    st_unit_base unitBase;
    if (!gLogicThink.getUnitBase(unitNo, &unitBase)) {
        return;
    }

    SPremiumTextBox *box = &this->textBoxes[slot];
    this->allocTextBox(box, 7, 2);
    if (box->tiles == NULL) {
        return;
    }

    gFont8->drawTextTile4bpp(5, 3, (char *)unitBase.nickname, 3, CFontManager::ALIGNEMENT_LEFT,
        box->tiles, box->width * 8, box->height * 8, NULL, 0);
    DC_FlushRange(box->tiles, box->width * box->height * 0x20);
}

void CSubPlayScreenPremiumItem::renderItemName(int slot, u16 itemId)
{
    SItemData *item = gLogicThink.getItemData(itemId);
    if (item == NULL) {
        return;
    }

    SPremiumTextBox *box = &this->textBoxes[slot];
    this->allocTextBox(box, 16, 4);
    if (box->tiles == NULL) {
        return;
    }

    int width = gFont12Manager->getTextWidth(item->name);
    gFont12Manager->drawTextTile4bpp((128 - width) / 2, 2, item->name, 3, CFontManager::ALIGNEMENT_LEFT,
        box->tiles, box->width * 8, box->height * 8, NULL, 0);
    DC_FlushRange(box->tiles, box->width * box->height * 0x20);
}

void CSubPlayScreenPremiumItem::renderPendingTexts(int phase)
{
    if (!this->textNeedsRender) {
        return;
    }
    this->textNeedsRender = 0;

    if (phase != 1) {
        return;
    }

    if (this->transferData.itemId != 0) {
        this->renderItemName(4, this->transferData.itemId);
    }

    for (int i = 0; i < 4; i++) {
        if (this->transferData.unitNos[i] != 0) {
            this->renderUnitName(i, this->transferData.unitNos[i]);
        }
    }
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumItem::addTileSliceToBg0(int fileIdx, int palette, int sliceIdx, int x, int y, int w, int h)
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
asm void CSubPlayScreenPremiumItem::addTileSliceToBg0(int fileIdx, int palette, int sliceIdx, int x, int y, int w, int h)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x20
    ldr lr, [sp, #0x38]
    mov r4, #0xc
    mul r5, r3, lr
    mla r3, r1, r4, r0
    ldr r0, [sp, #0x3c]
    ldr r12, [r3, #0xd0]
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

void CSubPlayScreenPremiumItem::addUnitNameElement(int slot, u16 unitNo, u8 count, int x, int y)
{
    (void)count;
    st_unit_base unitBase;
    if (!gLogicThink.getUnitBase(unitNo, &unitBase)) {
        return;
    }

    SPremiumTextBox *box = &this->textBoxes[slot];
    if (box->screen == NULL) {
        return;
    }

    gBgMenuManager.addStatic(ENGINE_SUB, 1, 0, 1, 1, (s8)x, (s8)(y + 3), (u8)box->width, (u8)box->height, 0, box->screen);
}

void CSubPlayScreenPremiumItem::buildItemElements(void)
{
    if (this->transferData.itemId == 0) {
        return;
    }
    if (gLogicThink.getItemData(this->transferData.itemId) == NULL) {
        return;
    }

    this->addPacElement(2, 2, 1, 0, 16, 12, 16, 12);

    if (this->textBoxes[4].screen != NULL) {
        gBgMenuManager.addStatic(ENGINE_SUB, 0, 0, 1, 1, 16, 17,
            (u8)this->textBoxes[4].width, (u8)this->textBoxes[4].height, 0, this->textBoxes[4].screen);
    }

    for (int i = 0; i < 4; i++) {
        if (this->transferData.unitNos[i] == 0) {
            continue;
        }
        int tileY = ((i >> 1) * 40 + 104) / 8;
        int tileX = ((i & 1) * 56 + 8) / 8;
        this->addPacElement(5, 1, 2, 0, tileX, tileY, 7, 5);
        this->addUnitNameElement(i, this->transferData.unitNos[i], this->transferData.unitCounts[i], tileX, tileY);
    }
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumItem::addPacElement(int fileIdx, int palette, int bg, int byteOffset, int x, int y, int w, int h)
{
    SBgPacHeader *pac = (SBgPacHeader *)this->files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    u8 *scr = (u8 *)pac + pac->screenOffset;
    gBgMenuManager.addStatic(ENGINE_SUB, bg, 0, 1, 1, (s8)x, (s8)y, (u8)w, (u8)h, (u8)palette, scr + byteOffset);
}
#else
asm void CSubPlayScreenPremiumItem::addPacElement(int fileIdx, int palette, int bg, int byteOffset, int x, int y, int w, int h)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x20
    mov r4, #0xc
    mla r0, r1, r4, r0
    ldr r12, [r0, #0xd0]
    cmp r12, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r0, [r12, #0xc]
    ldr r5, [sp, #0x3c]
    ldr r4, [sp, #0x40]
    mov r1, #1
    str r1, [sp]
    mov lr, r5, lsl #0x18
    mov r4, r4, lsl #0x18
    ldr r7, [sp, #0x44]
    ldr r6, [sp, #0x48]
    and r5, r2, #0xff
    mov r2, r3
    str r1, [sp, #4]
    mov r3, lr, asr #0x18
    str r3, [sp, #8]
    mov r3, r4, asr #0x18
    str r3, [sp, #0xc]
    and r3, r7, #0xff
    str r3, [sp, #0x10]
    and r3, r6, #0xff
    str r3, [sp, #0x14]
    ldr r4, [sp, #0x38]
    add r3, r12, r0
    ldr r0, =gBgMenuManager
    str r5, [sp, #0x18]
    add r4, r4, r3
    mov r3, #0
    str r4, [sp, #0x1c]
    bl _ZN14CBgMenuManager9addStaticE12EngineSelectiiiiaahhhPv
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CSubPlayScreenPremiumItem::buildMenuElements(void)
{
    gBgMenuManager.deleteGroup(ENGINE_SUB, 1, 0);
    this->addPacElement(1, 0, 2, 0, 0, 0, 32, 24);
    this->addTileSliceToBg0(3, 1, 0, 13, 7, 6, 6);
    this->buildItemElements();
}

void CSubPlayScreenPremiumItem::updateMenuGraphics(void)
{
    gBgMenuManager.updateGraphics(ENGINE_SUB);
}

int CSubPlayScreenPremiumItem::setupTextBoxScreen(int slot, int tileOffset)
{
    SPremiumTextBox *box = &this->textBoxes[slot];
    if (box->screen != NULL) {
        tileOffset = Graphics::SetupScreen(box->screen, box->width * box->height * 2, tileOffset + 1, 0);
    }
    return tileOffset;
}

u32 CSubPlayScreenPremiumItem::loadTextBoxBg0Char(int slot, u32 charOffset)
{
    SPremiumTextBox *box = &this->textBoxes[slot];
    if (box->tiles != NULL) {
        GXS_LoadBG0Char(box->tiles, charOffset, box->width * box->height * 0x20);
        charOffset += box->width * box->height * 0x20;
    }
    return charOffset;
}

u32 CSubPlayScreenPremiumItem::loadTextBoxBg1Char(int slot, u32 charOffset)
{
    SPremiumTextBox *box = &this->textBoxes[slot];
    if (box->tiles != NULL) {
        GXS_LoadBG1Char(box->tiles, charOffset, box->width * box->height * 0x20);
        charOffset += box->width * box->height * 0x20;
    }
    return charOffset;
}

#ifdef NONMATCHING
void CSubPlayScreenPremiumItem::setupBg0Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    SFileData *files = this->files;
    void *pac = files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    *tileOffset = Graphics::SetupScreen(pac, *tileOffset + 1, palette);
    *charOffset = Graphics::LoadBGXCharSub(0, files[fileIdx].data, *charOffset);
    Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, palette);
}
#else
extern "C" {
void _ZN8Graphics11SetupScreenEPvii(void);
void _ZN8Graphics14LoadBGXCharSubEiPvm(void);
void _ZN8Graphics22LoadTempPaletteFromPacEPv12EngineSelecti(void);
}
asm void CSubPlayScreenPremiumItem::setupBg0Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r12, #0xc
    mul r5, r1, r12
    add r4, r0, #0xd0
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
void CSubPlayScreenPremiumItem::setupBg1Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    SFileData *files = this->files;
    void *pac = files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    *tileOffset = Graphics::SetupScreen(pac, *tileOffset + 1, palette);
    *charOffset = Graphics::LoadBGXCharSub(1, files[fileIdx].data, *charOffset);
    Graphics::LoadTempPaletteFromPac(pac, ENGINE_SUB, palette);
}
#else
asm void CSubPlayScreenPremiumItem::setupBg1Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r4, #0xc
    mul r7, r1, r4
    add r6, r0, #0xd0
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

#ifdef NONMATCHING
void CSubPlayScreenPremiumItem::setupBg2Pac(int fileIdx, int extPlttSlot, int *tileOffset, u32 *charOffset)
{
    SFileData *files = this->files;
    SBgPacHeader *pac = (SBgPacHeader *)files[fileIdx].data;
    if (pac == NULL) {
        return;
    }

    *tileOffset = Graphics::SetupScreen(pac, *tileOffset + 1, extPlttSlot);
    *charOffset = Graphics::LoadBGXCharSub(2, files[fileIdx].data, *charOffset);

    GXS_BeginLoadBGExtPltt();
    GXS_LoadBGExtPltt((u8 *)pac + pac->plttOffs, 0x4000 + (extPlttSlot << 9), pac->plttSize);
    GXS_EndLoadBGExtPltt();
}
#else
asm void CSubPlayScreenPremiumItem::setupBg2Pac(int fileIdx, int extPlttSlot, int *tileOffset, u32 *charOffset)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r4, #0xc
    mul r6, r1, r4
    add r5, r0, #0xd0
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
void CSubPlayScreenPremiumItem::uploadGraphics(void)
{
    int bg0Tile;
    int bg1Tile;
    int bg2Tile;
    u32 bg0Char;
    u32 bg1Char;
    u32 bg2Char;

    bg2Tile = 0;
    bg2Char = 0x40;
    this->setupBg2Pac(1, 0, &bg2Tile, &bg2Char);
    this->setupBg2Pac(5, 1, &bg2Tile, &bg2Char);

    MIi_CpuClearFast(0, G2S_GetBG1CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG1CharPtr(), 0x20);
    bg1Tile = 0;
    bg1Char = 0x20;

    MIi_CpuClearFast(0, G2S_GetBG0CharPtr(), 0x20);
    DC_FlushRange(G2S_GetBG0CharPtr(), 0x20);
    bg0Char = 0x20;
    bg0Tile = 0;

    this->setupBg1Pac(2, 2, &bg1Tile, &bg1Char);

    for (int i = 0; i < 4; i++) {
        bg1Tile = this->setupTextBoxScreen(i, bg1Tile);
        bg1Char = this->loadTextBoxBg1Char(i, bg1Char);
    }

    const SBg0PacEntry *entry = gPremiumItemBg0PacTable;
    do {
        this->setupBg0Pac(entry->fileIdx, entry->palette, &bg0Tile, &bg0Char);
        entry++;
    } while (entry->fileIdx != 0);

    bg0Tile = this->setupTextBoxScreen(4, bg0Tile);
    bg0Char = this->loadTextBoxBg0Char(4, bg0Char);

    Graphics::LoadBGPaletteSub();

    if (this->objNeedsUpload) {
        GXS_LoadOBJ(this->objTiles, 0, 0xA80);
        GXS_LoadOBJPltt(this->objPalette, 0x20, 0xC0);
        this->objNeedsUpload = 0;
    }
}
#else
extern "C" {
void _ZN25CSubPlayScreenPremiumItem11setupBg2PacEiiPiPm(void);
void _ZN25CSubPlayScreenPremiumItem11setupBg1PacEiiPiPm(void);
void _ZN25CSubPlayScreenPremiumItem18setupTextBoxScreenEii(void);
void _ZN25CSubPlayScreenPremiumItem18loadTextBoxBg1CharEim(void);
void _ZN25CSubPlayScreenPremiumItem11setupBg0PacEiiPiPm(void);
void _ZN25CSubPlayScreenPremiumItem18loadTextBoxBg0CharEim(void);
void _ZN8Graphics16LoadBGPaletteSubEv(void);
}
asm void CSubPlayScreenPremiumItem::uploadGraphics(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x1c
    mov r4, #0
    add r6, sp, #0x10
    mov r12, #0x40
    mov r7, #1
    add r8, sp, #4
    mov r5, r0
    mov r1, r7
    mov r2, r4
    mov r3, r6
    str r4, [sp, #0x10]
    str r12, [sp, #4]
    str r8, [sp]
    bl _ZN25CSubPlayScreenPremiumItem11setupBg2PacEiiPiPm
    mov r0, r5
    mov r2, r7
    mov r3, r6
    mov r1, #5
    str r8, [sp]
    bl _ZN25CSubPlayScreenPremiumItem11setupBg2PacEiiPiPm
    bl G2S_GetBG1CharPtr
    mov r6, #0x20
    mov r1, r0
    mov r0, r4
    mov r2, r6
    bl MIi_CpuClearFast
    bl G2S_GetBG1CharPtr
    mov r1, r6
    bl DC_FlushRange
    str r4, [sp, #0x14]
    str r6, [sp, #8]
    bl G2S_GetBG0CharPtr
    mov r1, r0
    mov r0, r4
    mov r2, r6
    bl MIi_CpuClearFast
    bl G2S_GetBG0CharPtr
    mov r1, r6
    bl DC_FlushRange
    str r6, [sp, #0xc]
    str r4, [sp, #0x18]
    add r1, sp, #8
    str r1, [sp]
    mov r1, #2
    mov r0, r5
    mov r2, r1
    add r3, sp, #0x14
    bl _ZN25CSubPlayScreenPremiumItem11setupBg1PacEiiPiPm
_02125DC8:
    ldr r2, [sp, #0x14]
    mov r0, r5
    mov r1, r4
    bl _ZN25CSubPlayScreenPremiumItem18setupTextBoxScreenEii
    str r0, [sp, #0x14]
    ldr r2, [sp, #8]
    mov r0, r5
    mov r1, r4
    bl _ZN25CSubPlayScreenPremiumItem18loadTextBoxBg1CharEim
    add r4, r4, #1
    str r0, [sp, #8]
    cmp r4, #4
    blt _02125DC8
    ldr r7, =gPremiumItemBg0PacTable
    add r6, sp, #0xc
    add r4, sp, #0x18
_02125E08:
    str r6, [sp]
    mov r0, r5
    mov r3, r4
    ldmia r7, {r1, r2}
    bl _ZN25CSubPlayScreenPremiumItem11setupBg0PacEiiPiPm
    ldr r0, [r7, #8]!
    cmp r0, #0
    bne _02125E08
    mov r4, #4
    ldr r2, [sp, #0x18]
    mov r0, r5
    mov r1, r4
    bl _ZN25CSubPlayScreenPremiumItem18setupTextBoxScreenEii
    str r0, [sp, #0x18]
    ldr r2, [sp, #0xc]
    mov r0, r5
    mov r1, r4
    bl _ZN25CSubPlayScreenPremiumItem18loadTextBoxBg0CharEim
    str r0, [sp, #0xc]
    bl _ZN8Graphics16LoadBGPaletteSubEv
    ldrb r0, [r5, #0x7c]
    cmp r0, #0
    addeq sp, sp, #0x1c
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    mov r4, #0
    ldr r0, [r5, #0x14]
    mov r1, r4
    mov r2, #0xa80
    bl GXS_LoadOBJ
    ldr r0, [r5, #0x18]
    mov r1, #0x20
    mov r2, #0xc0
    bl GXS_LoadOBJPltt
    strb r4, [r5, #0x7c]
    add sp, sp, #0x1c
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

void CSubPlayScreenPremiumItem::init(void)
{
    ResetSubGraphicsMode();
    SetupSubGraphicsMode(12);

    G2S_SetBG0Priority(0);
    G2S_SetBG1Priority(1);
    G2S_SetBG2Priority(2);
    G2S_SetBG3Priority(3);

    MI_CpuFill8(this->textBoxes, 0, sizeof(this->textBoxes));
    MI_CpuFill8(this->files, 0, sizeof(this->files));

    this->objTiles = (u8 *)gAllocator.allocate(0xA80);
    MIi_CpuClearFast(0, this->objTiles, 0xA80);

    this->objPalette = (u16 *)gAllocator.allocate(0xC0);
    MI_CpuFill8(this->oamAttrs, 0xC0, sizeof(this->oamAttrs));

    this->textNeedsRender = 0;
    this->transferData.itemId = 0;
    this->objNeedsUpload = 1;
    for (int i = 0; i < 4; i++) {
        this->transferData.unitNos[i] = 0;
        this->transferData.unitCounts[i] = 0;
    }
    this->transferData.extraFlag = 0;
    this->transferData.forceReload = 0;

    this->loadIconHeader();

    gBgMenuManager.init(ENGINE_SUB);
    gBgMenuManager.setScreens(ENGINE_SUB, G2S_GetBG0ScrPtr(), G2S_GetBG1ScrPtr(), G2S_GetBG2ScrPtr());
}

void CSubPlayScreenPremiumItem::update(BOOL param)
{
    (void)param;

    switch (this->screenState) {
    case 0:
    case 2:
    case 5:
        break;
    case 1:
        if (Archive::TryFinalize(&this->iconHeaderFile, 1)) {
            this->screenState = 2;
        }
        break;
    case 3:
        this->renderPendingTexts(this->loadPhase);
        if (Archive::TryFinalize(this->files, 10)) {
            switch (this->loadPhase) {
            case 1:
                this->loadFiles(2);
                break;
            case 2:
                this->decodeUnitFaces();
                this->unpackFiles();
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
        this->updateOam();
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

void CSubPlayScreenPremiumItem::updateLate(void)
{
    switch (this->screenState) {
    case 5:
        this->uploadGraphics();
        this->screenState = 4;
        break;
    case 6:
        GXS_LoadOAM(this->oamAttrs, 0, sizeof(this->oamAttrs));
        gBgMenuManager.draw(ENGINE_SUB);
        break;
    }
}

void CSubPlayScreenPremiumItem::close(void)
{
    MI_CpuFill8(this->oamAttrs, 0xC0, sizeof(this->oamAttrs));
    GXS_LoadOAM(this->oamAttrs, 0, sizeof(this->oamAttrs));

    if (this->objPalette != NULL) {
        gAllocator.deallocate(this->objPalette);
        this->objPalette = NULL;
    }
    if (this->objTiles != NULL) {
        gAllocator.deallocate(this->objTiles);
        this->objTiles = NULL;
    }

    this->freeFiles();
    this->freeIconHeader();

    for (int i = 0; i < 5; i++) {
        if (this->textBoxes[i].screen != NULL) {
            gAllocator.deallocate(this->textBoxes[i].screen);
            this->textBoxes[i].screen = NULL;
        }
        if (this->textBoxes[i].tiles != NULL) {
            gAllocator.deallocate(this->textBoxes[i].tiles);
            this->textBoxes[i].tiles = NULL;
        }
    }

    gBgMenuManager.finalize(ENGINE_SUB);
    ResetSubGraphicsMode();
    this->screenManager->startGraphics(1);
}
