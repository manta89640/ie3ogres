// clang-format off
#include "CSprDialog.hpp"

#include <nitro.h>
#include <string.h>

#include "C3DPlaneCtrl.hpp"
#include "CFontManager.hpp"
#include "CSprButtonCtrl.hpp"
#include "graphics.hpp"

#include "init/arm9_init.hpp"
// clang-format on
#pragma opt_rotateloops off

void CSprDialog::clear(void)
{
    MI_CpuFill8(this->buttonIds, 0, sizeof(this->buttonIds));
    this->buttonGroup = 0;
    this->depth = 0;
    this->frameGraphicIdx = 0;
    MI_CpuFill8(this->partTex, 0, sizeof(this->partTex) + sizeof(this->textTex));
    MI_CpuFill8(this->planes, 0, sizeof(this->planes));
    this->choice = DIALOG_CHOICE_NONE;
    this->style = DIALOG_STYLE_NONE;
    this->opened = FALSE;
    this->textTexDirty = FALSE;
    this->textTexHeightLog = 3;
    this->textY = -1;
    this->textX = -1;
    this->textTexWidthLog = 5;
    this->textHeight = 0x2C;
    this->setFramePos(0x10, 0x38);
    this->setFirstButtonPos(0x38, 0x68);
    this->setSecondButtonPos(0x98, 0x68);
    this->setSingleButtonPos(0x68, 0x68);
}

#ifdef NONMATCHING
void CSprDialog::applyButtonGraphic(SButtonGraphicParam *graphic, SButton *button, int slot)
{
    SButtonGraphicParam *param = &button->graphicParams[slot];
    CSprButtonCtrl::setGraphicValid(param, graphic->validFlags & 1, graphic->validFlags & 2, graphic->validFlags & 4);
    CSprButtonCtrl::setGraphic(param, graphic->texIdx, graphic->graphicIdx, graphic->paletteIdx);
}
#else
// clang-format off
extern "C" void _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii(void);
extern "C" void _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii(void);
asm void CSprDialog::applyButtonGraphic(SButtonGraphicParam *graphic, SButton *button, int slot)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r1
    ldrb r12, [r5, #3]
    add r0, r2, #0x3a
    add r4, r0, r3, lsl #2
    and r1, r12, #1
    and r2, r12, #2
    and r3, r12, #4
    mov r0, r4
    bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
    ldrb r1, [r5]
    ldrb r2, [r5, #1]
    ldrb r3, [r5, #2]
    mov r0, r4
    bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
    ldmfd sp!, {r3, r4, r5, pc}
}
// clang-format on
#endif

int CSprDialog::getTexSize(int sizeLog)
{
    return 8 << sizeLog;
}

void CSprDialog::removeButtons(void)
{
    for (int i = 0; i < 2; i++) {
        if (this->buttonIds[i] != 0) {
            gSprButtonCtrl->removeButton(this->buttonIds[i]);
        }
    }
}

#ifdef NONMATCHING
BOOL CSprDialog::renderText(char *text, BOOL alignCenter, BOOL useRuby)
{
    CFontManager::Alignment align = (CFontManager::Alignment)1;
    if (!alignCenter) {
        align = (CFontManager::Alignment)0;
    }
    if (this->textTex == 0 || this->textTexDirty) {
        if (this->textTex != 0) {
            g3DPlaneCtrl->file.release(this->textTex);
            this->textTex = 0;
        }
        this->textTex = g3DPlaneCtrl->file.createTex16(this->textTexWidthLog, this->textTexHeightLog);
        g3DPlaneCtrl->file.loadToVram(this->textTex, 1, 0);
        this->textTexDirty = FALSE;
    }
    if (this->textTex == 0) {
        return FALSE;
    }
    if (text) {
        if (useRuby) {
            Graphics::DrawTextTexWithRuby(text, this->textTex, 1, 1, 1, 1, 0, 0, align);
        } else {
            size_t size;
            void *buffer = NULL;
            g3DPlaneCtrl->file.allocTexBuffer(this->textTex, &buffer, &size);
            if (buffer) {
                gFont12Manager->setSpacing(1, 1);
                int width = this->getTexSize(this->textTexWidthLog);
                int height = this->getTexSize(this->textTexHeightLog);
                gFont12Manager->drawTextTex4bpp(text, buffer, width, height, 0, 0, 1, NULL, 0, 1, align);
                DC_FlushRange(buffer, size);
                gFont12Manager->resetSpacing();
                g3DPlaneCtrl->file.uploadTex(this->textTex, buffer, size, 0, 0, 0);
            }
        }
        return TRUE;
    }
    return FALSE;
}
#else
// clang-format off
extern "C" void _ZN10C3DSprFile10loadToVramEihi(void);
extern "C" void _ZN10C3DSprFile11createTex16Ehh(void);
extern "C" void _ZN10C3DSprFile14allocTexBufferEiPPvPm(void);
extern "C" void _ZN10C3DSprFile7releaseEi(void);
extern "C" void _ZN10C3DSprFile9uploadTexEiPvmhii(void);
extern "C" void _ZN10CSprDialog10getTexSizeEi(void);
extern "C" void _ZN12CFontManager10setSpacingEii(void);
extern "C" void _ZN12CFontManager12resetSpacingEv(void);
extern "C" void _ZN12CFontManager15drawTextTex4bppEPcPviiiiiPNS_11GlyphBoundsEiiNS_9AlignmentE(void);
extern "C" void _ZN8Graphics19DrawTextTexWithRubyEPciiiiiiiN12CFontManager9AlignmentE(void);
asm BOOL CSprDialog::renderText(char *text, BOOL alignCenter, BOOL useRuby)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x28
    mov r10, r0
    ldr r0, [r10, #0x1c]
    mov r8, #1
    mov r6, #0
    cmp r2, #0
    moveq r8, r6
    mov r9, r1
    mov r4, r3
    cmp r0, #0
    beq _0210FEC8
    ldrb r0, [r10, #0x30]
    cmp r0, #0
    beq _0210FF14
_0210FEC8:
    ldr r1, [r10, #0x1c]
    cmp r1, #0
    beq _0210FEE4
    ldr r0, =g3DPlaneCtrl
    ldr r0, [r0]
    bl _ZN10C3DSprFile7releaseEi
    str r6, [r10, #0x1c]
_0210FEE4:
    ldr r5, =g3DPlaneCtrl
    ldrb r2, [r10, #0x32]
    ldrb r1, [r10, #0x31]
    ldr r0, [r5]
    bl _ZN10C3DSprFile11createTex16Ehh
    mov r1, r0
    str r1, [r10, #0x1c]
    ldr r0, [r5]
    mov r3, r6
    mov r2, #1
    bl _ZN10C3DSprFile10loadToVramEihi
    strb r6, [r10, #0x30]
_0210FF14:
    ldr r1, [r10, #0x1c]
    cmp r1, #0
    addeq sp, sp, #0x28
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r9, #0
    beq _02110028
    cmp r4, #0
    beq _0210FF60
    mov r2, #1
    str r2, [sp]
    stmib sp, {r2, r6}
    str r6, [sp, #0xc]
    str r8, [sp, #0x10]
    ldr r1, [r10, #0x1c]
    mov r0, r9
    mov r3, r2
    bl _ZN8Graphics19DrawTextTexWithRubyEPciiiiiiiN12CFontManager9AlignmentE
    b _0211001C
_0210FF60:
    ldr r11, =g3DPlaneCtrl
    add r2, sp, #0x20
    ldr r0, [r11]
    add r3, sp, #0x24
    str r6, [sp, #0x20]
    bl _ZN10C3DSprFile14allocTexBufferEiPPvPm
    ldr r7, [sp, #0x20]
    cmp r7, #0
    beq _0211001C
    ldr r4, =gFont12Manager
    mov r1, #1
    ldr r0, [r4]
    mov r2, r1
    bl _ZN12CFontManager10setSpacingEii
    ldrb r1, [r10, #0x31]
    mov r0, r10
    bl _ZN10CSprDialog10getTexSizeEi
    mov r5, r0
    ldrb r1, [r10, #0x32]
    mov r0, r10
    bl _ZN10CSprDialog10getTexSizeEi
    stmia sp, {r0, r6}
    str r6, [sp, #8]
    mov r0, #1
    str r0, [sp, #0xc]
    str r6, [sp, #0x10]
    str r6, [sp, #0x14]
    str r0, [sp, #0x18]
    str r8, [sp, #0x1c]
    ldr r0, [r4]
    mov r1, r9
    mov r3, r5
    mov r2, r7
    bl _ZN12CFontManager15drawTextTex4bppEPcPviiiiiPNS_11GlyphBoundsEiiNS_9AlignmentE
    ldr r1, [sp, #0x24]
    mov r0, r7
    bl DC_FlushRange
    ldr r0, [r4]
    bl _ZN12CFontManager12resetSpacingEv
    ldr r1, [r10, #0x1c]
    ldr r0, [r11]
    ldr r3, [sp, #0x24]
    mov r2, r7
    str r6, [sp]
    str r6, [sp, #4]
    str r6, [sp, #8]
    bl _ZN10C3DSprFile9uploadTexEiPvmhii
_0211001C:
    add sp, sp, #0x28
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02110028:
    mov r0, #0
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
// clang-format on
#endif

#ifdef NONMATCHING
void CSprDialog::layout(char *text, BOOL alignCenter, BOOL useRuby)
{
    if (!this->planes[0]) {
        this->planes[0] = g3DPlaneCtrl->create(3, true);
    }
    pskey_t frame = this->planes[0];
    g3DPlaneCtrl->setDepthStepAll(frame, this->depth, -1);
    g3DPlaneCtrl->setPos(frame, this->framePos[0], this->framePos[1]);
    BOOL showIcon = FALSE;
    if (this->partTex[2] > 0 && this->hasIcon()) {
        showIcon = TRUE;
    }
    BOOL textReady = this->renderText(text, alignCenter, useRuby);
    BOOL twoButtons = this->hasTwoButtons();
    int frameTex;
    if (this->style == DIALOG_STYLE_NOTICE || this->style == DIALOG_STYLE_CONFIRM) {
        frameTex = 0;
    } else if (this->style == DIALOG_STYLE_ICON_NOTICE || this->style == DIALOG_STYLE_ICON_CONFIRM) {
        frameTex = 1;
    }
    g3DPlaneCtrl->setTex(frame, 1, this->partTex[frameTex]);
    g3DPlaneCtrl->setGraphicIdx(frame, 1, this->frameGraphicIdx, false);
    g3DPlaneCtrl->setFlag(frame, 1, 2, true);
    g3DPlaneCtrl->setFlag(frame, 3, 2, showIcon);
    if (showIcon) {
        g3DPlaneCtrl->setTex(frame, 3, this->partTex[2]);
        g3DPlaneCtrl->setGraphicIdx(frame, 3, 0, false);
        g3DPlaneCtrl->setPos(frame, 3, 0x10, 0x10);
    }
    g3DPlaneCtrl->setFlag(frame, 2, 2, textReady);
    if (textReady) {
        int lines = 0;
        while (text) {
            text = strchr(text, '\n');
            if (text) {
                text++;
            }
            lines++;
        }
        int y = this->textY;
        int lineHeight = useRuby ? 0x15 : 0xC;
        if (y == -1) {
            y = (this->textHeight - lineHeight * lines) / 2 + 2;
        }
        int x = this->textX;
        if (x == -1) {
            x = 10;
        }
        int part = 2;
        if (alignCenter) {
            x = ((0x100 - this->getTexSize(this->textTexWidthLog)) >> 1) - this->framePos[0];
            if (showIcon) {
                x += 0x10;
            }
        } else if (showIcon) {
            x += 0x20;
        }
        g3DPlaneCtrl->setPos(frame, part, x, y);
        g3DPlaneCtrl->setTex(frame, part, this->textTex);
        g3DPlaneCtrl->setTexST(frame, part, 0, 0);
        g3DPlaneCtrl->setTexWH(frame, part, this->getTexSize(this->textTexWidthLog), this->getTexSize(this->textTexHeightLog));
    }

    if (!this->planes[1]) {
        this->planes[1] = g3DPlaneCtrl->create(1, true);
        g3DPlaneCtrl->setDepthAll(this->planes[1], (u16)(this->depth - 1));
    }
    pskey_t first = this->planes[1];
    g3DPlaneCtrl->setFlagAll(first, 2, true);
    SButtonGraphicParam *graphic;
    if (twoButtons) {
        g3DPlaneCtrl->setPosAll(first, this->firstButtonPos[0], this->firstButtonPos[1]);
        graphic = this->buttonGraphics[DIALOG_BUTTON_FIRST];
    } else {
        g3DPlaneCtrl->setPosAll(first, this->singleButtonPos[0], this->singleButtonPos[1]);
        graphic = this->buttonGraphics[DIALOG_BUTTON_SINGLE];
    }
    g3DPlaneCtrl->setTexAll(first, graphic->texIdx);
    g3DPlaneCtrl->setGraphicIdxAll(first, graphic->graphicIdx, false);
    SButton *button = gSprButtonCtrl->addPlaneButton(this->buttonGroup, this->buttonIds[0], first, this->buttonPriority);
    if (button) {
        this->applyButtonGraphic(graphic, button, 0);
        graphic = twoButtons ? &this->buttonGraphics[DIALOG_BUTTON_FIRST][2] : &this->buttonGraphics[DIALOG_BUTTON_SINGLE][2];
        this->applyButtonGraphic(graphic, button, 1);
    }

    if (!this->planes[2]) {
        this->planes[2] = g3DPlaneCtrl->create(1, true);
        g3DPlaneCtrl->setDepthAll(this->planes[2], (u16)(this->depth - 1));
    }
    pskey_t second = this->planes[2];
    g3DPlaneCtrl->setFlagAll(second, 2, twoButtons);
    if (!twoButtons) {
        return;
    }
    g3DPlaneCtrl->setPosAll(second, this->secondButtonPos[0], this->secondButtonPos[1]);
    g3DPlaneCtrl->setTexAll(second, this->buttonGraphics[DIALOG_BUTTON_SECOND][0].texIdx);
    g3DPlaneCtrl->setGraphicIdxAll(second, this->buttonGraphics[DIALOG_BUTTON_SECOND][0].graphicIdx, false);
    button = gSprButtonCtrl->addPlaneButton(this->buttonGroup, this->buttonIds[1], second, this->buttonPriority);
    if (!button) {
        return;
    }
    this->applyButtonGraphic(&this->buttonGraphics[DIALOG_BUTTON_SECOND][0], button, 0);
    this->applyButtonGraphic(&this->buttonGraphics[DIALOG_BUTTON_SECOND][2], button, 1);
}
#else
// clang-format off
extern "C" void _ZN10CSprDialog10renderTextEPcii(void);
extern "C" void _ZN10CSprDialog18applyButtonGraphicEP19SButtonGraphicParamP7SButtoni(void);
extern "C" void _ZN12C3DPlaneCtrl10setFlagAllEitb(void);
extern "C" void _ZN12C3DPlaneCtrl11setDepthAllEij(void);
extern "C" void _ZN12C3DPlaneCtrl13setGraphicIdxEiiib(void);
extern "C" void _ZN12C3DPlaneCtrl15setDepthStepAllEiii(void);
extern "C" void _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb(void);
extern "C" void _ZN12C3DPlaneCtrl6createEib(void);
extern "C" void _ZN12C3DPlaneCtrl6setPosEiiss(void);
extern "C" void _ZN12C3DPlaneCtrl6setPosEiss(void);
extern "C" void _ZN12C3DPlaneCtrl6setTexEiih(void);
extern "C" void _ZN12C3DPlaneCtrl7setFlagEiitb(void);
extern "C" void _ZN12C3DPlaneCtrl8setTexSTEiiss(void);
extern "C" void _ZN12C3DPlaneCtrl8setTexWHEiiss(void);
extern "C" void _ZN12C3DPlaneCtrl9setPosAllEiss(void);
extern "C" void _ZN12C3DPlaneCtrl9setTexAllEih(void);
extern "C" void _ZN14CSprButtonCtrl14addPlaneButtonEttii(void);
asm void CSprDialog::layout(char *text, BOOL alignCenter, BOOL useRuby)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xc
    mov r10, r0
    ldr r0, [r10, #0x20]
    mov r9, r1
    str r2, [sp, #4]
    str r3, [sp, #8]
    cmp r0, #0
    ldr r6, =g3DPlaneCtrl
    bne _02110078
    ldr r0, [r6]
    mov r1, #3
    mov r2, #1
    bl _ZN12C3DPlaneCtrl6createEib
    str r0, [r10, #0x20]
_02110078:
    ldr r5, [r10, #0x20]
    ldrh r2, [r10, #0xc]
    ldr r0, [r6]
    mov r1, r5
    mvn r3, #0
    bl _ZN12C3DPlaneCtrl15setDepthStepAllEiii
    ldrsh r2, [r10, #0x40]
    ldrsh r3, [r10, #0x42]
    ldr r0, [r6]
    mov r1, r5
    bl _ZN12C3DPlaneCtrl6setPosEiss
    ldr r0, [r10, #0x18]
    mov r7, #0
    cmp r0, #0
    ble _021100D0
    ldrb r0, [r10, #0x2e]
    mov r1, #1
    cmp r0, #3
    cmpne r0, #4
    movne r1, r7
    cmp r1, #0
    movne r7, #1
_021100D0:
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    mov r0, r10
    mov r1, r9
    bl _ZN10CSprDialog10renderTextEPcii
    ldrb r1, [r10, #0x2e]
    mov r6, r0
    ldrb r0, [r10, #0x2e]
    cmp r1, #2
    mov r8, #1
    cmpne r1, #4
    movne r8, #0
    cmp r0, #1
    cmpne r0, #2
    moveq r4, #0
    beq _0211011C
    cmp r0, #3
    cmpne r0, #4
    moveq r4, #1
_0211011C:
    add r0, r10, r4, lsl #2
    ldr r3, [r0, #0x10]
    ldr r4, =g3DPlaneCtrl
    mov r1, r5
    ldr r0, [r4]
    mov r2, #1
    and r3, r3, #0xff
    bl _ZN12C3DPlaneCtrl6setTexEiih
    mov r11, #0
    str r11, [sp]
    ldrb r3, [r10, #0x2c]
    ldr r0, [r4]
    mov r1, r5
    mov r2, #1
    bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
    mov r0, #1
    str r0, [sp]
    mov r2, r0
    ldr r0, [r4]
    mov r1, r5
    mov r3, #2
    bl _ZN12C3DPlaneCtrl7setFlagEiitb
    str r7, [sp]
    ldr r0, [r4]
    mov r3, #2
    mov r1, r5
    mov r2, #3
    bl _ZN12C3DPlaneCtrl7setFlagEiitb
    cmp r7, #0
    beq _021101DC
    ldr r2, [r10, #0x18]
    ldr r0, [r4]
    and r3, r2, #0xff
    mov r1, r5
    mov r2, #3
    bl _ZN12C3DPlaneCtrl6setTexEiih
    str r11, [sp]
    ldr r0, [r4]
    mov r3, r11
    mov r1, r5
    mov r2, #3
    bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
    mov r3, #0x10
    str r3, [sp]
    ldr r0, [r4]
    mov r2, #3
    mov r1, r5
    bl _ZN12C3DPlaneCtrl6setPosEiiss
_021101DC:
    ldr r0, =g3DPlaneCtrl
    str r6, [sp]
    mov r2, #2
    ldr r0, [r0]
    mov r1, r5
    mov r3, r2
    bl _ZN12C3DPlaneCtrl7setFlagEiitb
    cmp r6, #0
    beq _02110340
    ldr r11, =g3DPlaneCtrl
    mov r6, #0
    mov r4, #0xa
    b _02110228
_02110210:
    mov r0, r9
    mov r1, r4
    bl strchr
    movs r9, r0
    addne r9, r9, #1
    add r6, r6, #1
_02110228:
    cmp r9, #0
    bne _02110210
    ldr r0, [sp, #8]
    ldr r4, [r10, #0x3c]
    mov r1, #0x15
    cmp r0, #0
    moveq r1, #0xc
    cmn r4, #1
    bne _02110264
    mul r0, r1, r6
    ldr r1, [r10, #0x34]
    sub r0, r1, r0
    add r0, r0, r0, lsr #31
    mov r0, r0, asr #1
    add r4, r0, #2
_02110264:
    ldr r1, [r10, #0x38]
    ldr r0, [sp, #4]
    cmn r1, #1
    moveq r1, #0xa
    mov r6, #2
    cmp r0, #0
    beq _021102A4
    ldrb r1, [r10, #0x31]
    mov r0, r10
    bl _ZN10CSprDialog10getTexSizeEi
    ldrsh r1, [r10, #0x40]
    rsb r0, r0, #0x100
    cmp r7, #0
    rsb r1, r1, r0, asr #1
    addne r1, r1, #0x10
    b _021102AC
_021102A4:
    cmp r7, #0
    addne r1, r1, #0x20
_021102AC:
    mov r0, r4, lsl #0x10
    mov r0, r0, asr #0x10
    mov r3, r1, lsl #0x10
    str r0, [sp]
    ldr r0, [r11]
    mov r1, r5
    mov r2, r6
    mov r3, r3, asr #0x10
    bl _ZN12C3DPlaneCtrl6setPosEiiss
    ldr r3, [r10, #0x1c]
    ldr r0, [r11]
    mov r1, r5
    mov r2, r6
    and r3, r3, #0xff
    bl _ZN12C3DPlaneCtrl6setTexEiih
    mov r3, #0
    str r3, [sp]
    ldr r0, [r11]
    mov r1, r5
    mov r2, r6
    bl _ZN12C3DPlaneCtrl8setTexSTEiiss
    ldrb r1, [r10, #0x31]
    mov r0, r10
    bl _ZN10CSprDialog10getTexSizeEi
    mov r4, r0
    ldrb r1, [r10, #0x32]
    mov r0, r10
    bl _ZN10CSprDialog10getTexSizeEi
    mov r0, r0, lsl #0x10
    mov r0, r0, asr #0x10
    mov r3, r4, lsl #0x10
    str r0, [sp]
    ldr r0, [r11]
    mov r1, r5
    mov r2, r6
    mov r3, r3, asr #0x10
    bl _ZN12C3DPlaneCtrl8setTexWHEiiss
_02110340:
    ldr r0, [r10, #0x24]
    mov r6, #0
    cmp r0, #0
    ldr r4, =g3DPlaneCtrl
    bne _02110384
    mov r1, #1
    ldr r0, [r4]
    mov r2, r1
    bl _ZN12C3DPlaneCtrl6createEib
    mov r1, r0
    ldrh r2, [r10, #0xc]
    str r1, [r10, #0x24]
    sub r0, r2, #1
    mov r2, r0, lsl #0x10
    ldr r0, [r4]
    mov r2, r2, lsr #0x10
    bl _ZN12C3DPlaneCtrl11setDepthAllEij
_02110384:
    ldr r5, [r10, #0x24]
    ldr r0, [r4]
    mov r1, r5
    mov r2, #2
    mov r3, #1
    bl _ZN12C3DPlaneCtrl10setFlagAllEitb
    cmp r8, #0
    beq _021103C0
    ldrsh r2, [r10, #0x44]
    ldrsh r3, [r10, #0x46]
    ldr r0, [r4]
    mov r1, r5
    bl _ZN12C3DPlaneCtrl9setPosAllEiss
    add r7, r10, #0x5c
    b _021103D8
_021103C0:
    ldrsh r2, [r10, #0x4c]
    ldrsh r3, [r10, #0x4e]
    ldr r0, [r4]
    mov r1, r5
    bl _ZN12C3DPlaneCtrl9setPosAllEiss
    add r7, r10, #0x50
_021103D8:
    ldrb r2, [r7]
    ldr r0, [r4]
    mov r1, r5
    bl _ZN12C3DPlaneCtrl9setTexAllEih
    ldrb r2, [r7, #1]
    ldr r0, [r4]
    mov r1, r5
    mov r3, r6
    bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
    ldrh r1, [r10, #0xa]
    ldr r0, =gSprButtonCtrl
    mov r3, r5
    str r1, [sp]
    ldrh r1, [r10, #8]
    ldrh r2, [r10, #4]
    ldr r0, [r0]
    bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
    movs r5, r0
    beq _02110458
    mov r0, r10
    mov r1, r7
    mov r2, r5
    mov r3, r6
    bl _ZN10CSprDialog18applyButtonGraphicEP19SButtonGraphicParamP7SButtoni
    add r7, r10, #0x64
    cmp r8, #0
    addeq r7, r10, #0x58
    mov r0, r10
    mov r1, r7
    mov r2, r5
    mov r3, #1
    bl _ZN10CSprDialog18applyButtonGraphicEP19SButtonGraphicParamP7SButtoni
_02110458:
    ldr r0, [r10, #0x28]
    mov r6, #0
    cmp r0, #0
    bne _02110498
    mov r1, #1
    ldr r0, [r4]
    mov r2, r1
    bl _ZN12C3DPlaneCtrl6createEib
    mov r1, r0
    ldrh r2, [r10, #0xc]
    str r1, [r10, #0x28]
    sub r0, r2, #1
    mov r2, r0, lsl #0x10
    ldr r0, [r4]
    mov r2, r2, lsr #0x10
    bl _ZN12C3DPlaneCtrl11setDepthAllEij
_02110498:
    ldr r5, [r10, #0x28]
    ldr r0, [r4]
    mov r1, r5
    mov r3, r8
    mov r2, #2
    bl _ZN12C3DPlaneCtrl10setFlagAllEitb
    cmp r8, #0
    addeq sp, sp, #0xc
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrsh r2, [r10, #0x48]
    ldrsh r3, [r10, #0x4a]
    ldr r0, [r4]
    mov r1, r5
    bl _ZN12C3DPlaneCtrl9setPosAllEiss
    ldrb r2, [r10, #0x68]
    ldr r0, [r4]
    mov r1, r5
    bl _ZN12C3DPlaneCtrl9setTexAllEih
    ldrb r2, [r10, #0x69]
    ldr r0, [r4]
    mov r1, r5
    mov r3, r6
    bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
    ldrh r1, [r10, #0xa]
    ldr r0, =gSprButtonCtrl
    mov r3, r5
    str r1, [sp]
    ldrh r1, [r10, #8]
    ldrh r2, [r10, #6]
    ldr r0, [r0]
    bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
    movs r4, r0
    addeq sp, sp, #0xc
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r2, r4
    mov r3, r6
    add r1, r10, #0x68
    bl _ZN10CSprDialog18applyButtonGraphicEP19SButtonGraphicParamP7SButtoni
    mov r0, r10
    mov r2, r4
    add r1, r10, #0x70
    mov r3, #1
    bl _ZN10CSprDialog18applyButtonGraphicEP19SButtonGraphicParamP7SButtoni
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
// clang-format on
#endif

CSprDialog::CSprDialog()
{
    this->clear();
}

CSprDialog::~CSprDialog()
{
    this->release();
}

void CSprDialog::release(void)
{
    this->removeButtons();
    for (int i = 0; i < 3; i++) {
        if (this->planes[i]) {
            g3DPlaneCtrl->destroy(this->planes[i]);
        }
    }
    if (this->textTex) {
        g3DPlaneCtrl->file.release(this->textTex);
    }
    this->clear();
}

void CSprDialog::setPartGraphic(int part, int value)
{
    if (part < 0) {
        return;
    }
    if (part == DIALOG_PART_TEXT) {
        return;
    }
    if (part < DIALOG_PART_TEXT + 1) {
        this->partTex[part] = value;
        return;
    }
    if (part == DIALOG_PART_BUTTON_NORMAL) {
        this->setButtonGraphic(DIALOG_BUTTON_SINGLE, 0, value, 2, -1);
        this->setButtonGraphic(DIALOG_BUTTON_FIRST, 0, value, 0, -1);
        this->setButtonGraphic(DIALOG_BUTTON_SECOND, 0, value, 1, -1);
    } else if (part == DIALOG_PART_BUTTON_SELECTED) {
        this->setButtonGraphic(DIALOG_BUTTON_SINGLE, 1, value, 2, -1);
        this->setButtonGraphic(DIALOG_BUTTON_FIRST, 1, value, 0, -1);
        this->setButtonGraphic(DIALOG_BUTTON_SECOND, 1, value, 1, -1);
    } else if (part == DIALOG_PART_BUTTON_PRESSED) {
        this->setButtonGraphic(DIALOG_BUTTON_SINGLE, 2, value, 2, -1);
        this->setButtonGraphic(DIALOG_BUTTON_FIRST, 2, value, 0, -1);
        this->setButtonGraphic(DIALOG_BUTTON_SECOND, 2, value, 1, -1);
    }
}

void CSprDialog::setButtonGraphic(int button, int state, int tex, int graphicIdx, int paletteIdx)
{
    if (button < 0 || button >= 3 || state < 0 || state >= 3) {
        return;
    }
    SButtonGraphicParam *graphic = &this->buttonGraphics[button][state];
    MI_CpuFill8(graphic, 0, sizeof(SButtonGraphicParam));
    if (tex >= 0) {
        graphic->validFlags |= 1;
        graphic->texIdx = tex;
    }
    if (graphicIdx >= 0) {
        graphic->validFlags |= 2;
        graphic->graphicIdx = graphicIdx;
    }
    if (paletteIdx >= 0) {
        graphic->validFlags |= 4;
        graphic->paletteIdx = paletteIdx;
    }
}

BOOL CSprDialog::setButtons(u16 group, u16 firstId, u16 secondId)
{
    this->removeButtons();
    this->buttonGroup = group;
    this->buttonIds[0] = firstId;
    this->buttonIds[1] = secondId;
    return TRUE;
}

void CSprDialog::setButtonPriority(u16 priority)
{
    this->buttonPriority = priority;
}

void CSprDialog::setDepth(u16 depth)
{
    this->depth = depth;
    for (int i = 0; i < 3; i++) {
        if (this->planes[i]) {
            g3DPlaneCtrl->setDepthStepAll(this->planes[i], this->depth, -1);
        }
    }
}

void CSprDialog::setFramePos(s16 x, s16 y)
{
    this->framePos[0] = x;
    this->framePos[1] = y;
}

void CSprDialog::setFirstButtonPos(s16 x, s16 y)
{
    this->firstButtonPos[0] = x;
    this->firstButtonPos[1] = y;
}

void CSprDialog::setSecondButtonPos(s16 x, s16 y)
{
    this->secondButtonPos[0] = x;
    this->secondButtonPos[1] = y;
}

void CSprDialog::setSingleButtonPos(s16 x, s16 y)
{
    this->singleButtonPos[0] = x;
    this->singleButtonPos[1] = y;
}

void CSprDialog::setTextPos(int x, int y)
{
    this->textX = x;
    this->textY = y;
}

void CSprDialog::setTextTexSize(int widthLog, int heightLog)
{
    this->textTexDirty = this->textTexWidthLog != widthLog || this->textTexHeightLog != heightLog;
    this->textTexWidthLog = widthLog;
    this->textTexHeightLog = heightLog;
    this->textHeight = this->getTexSize(this->textTexHeightLog);
}

void CSprDialog::setTextHeight(int height)
{
    this->textHeight = height;
}

BOOL CSprDialog::open(int style, char *text, BOOL alignCenter, u8 useRuby)
{
    if (style <= DIALOG_STYLE_NONE || style >= DIALOG_STYLE_COUNT) {
        return FALSE;
    }
    if (this->buttonIds[0] == 0 || this->buttonIds[1] == 0) {
        return FALSE;
    }
    this->style = style;
    this->removeButtons();
    this->layout(text, alignCenter, useRuby);
    this->opened = TRUE;
    return TRUE;
}

void CSprDialog::close(void)
{
    for (int i = 0; i < 3; i++) {
        g3DPlaneCtrl->clearFlagAll(this->planes[i], 2);
    }
    gSprButtonCtrl->removeGroup(this->buttonGroup);
    this->opened = FALSE;
}

u8 CSprDialog::isOpen(void)
{
    return this->opened;
}

BOOL CSprDialog::updateChoice(BOOL first, BOOL second)
{
    BOOL twoButtons = this->hasTwoButtons();
    u8 prevChoice = this->choice;
    if (first && second) {
        second = FALSE;
    }
    if (twoButtons) {
        SButtonGraphicParam *graphic = first ? &this->buttonGraphics[DIALOG_BUTTON_FIRST][1] : &this->buttonGraphics[DIALOG_BUTTON_FIRST][0];
        SButton *button = gSprButtonCtrl->findButton(this->buttonIds[0]);
        if (button) {
            this->applyButtonGraphic(graphic, button, 0);
            gSprButtonCtrl->refreshButton(button);
        }
        graphic = second ? &this->buttonGraphics[DIALOG_BUTTON_SECOND][1] : &this->buttonGraphics[DIALOG_BUTTON_SECOND][0];
        button = gSprButtonCtrl->findButton(this->buttonIds[1]);
        if (button) {
            this->applyButtonGraphic(graphic, button, 0);
            gSprButtonCtrl->refreshButton(button);
        }
        if (first) {
            this->choice = DIALOG_CHOICE_FIRST;
        } else if (second) {
            this->choice = DIALOG_CHOICE_SECOND;
        } else {
            this->choice = DIALOG_CHOICE_NONE;
        }
    }
    return this->choice != prevChoice;
}

u8 CSprDialog::getChoice(void)
{
    return this->choice;
}

void CSprDialog::confirmChoice(void)
{
    BOOL twoButtons = this->hasTwoButtons();
    switch (this->getChoice()) {
        case DIALOG_CHOICE_NONE:
            if (twoButtons) {
                return;
            }
        case DIALOG_CHOICE_FIRST:
            gSprButtonCtrl->pressButton(this->buttonIds[0]);
            return;
        case DIALOG_CHOICE_SECOND:
            gSprButtonCtrl->pressButton(this->buttonIds[1]);
            return;
    }
}
