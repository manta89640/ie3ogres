// clang-format off
#include "adventurescreen/CSubAdventureScreenTutorial.hpp"
#include "init/arm9_init.hpp"
#include "graphics.hpp"
// clang-format on

struct STutorialSpriteRequest {
    const char *name;
    BOOL closeRequested;
    BOOL finished;
};

static STutorialSpriteRequest sSpriteRequest;

int CSubAdventureScreenTutorial::signal(int arg)
{
    return 1;
}

void CSubAdventureScreenTutorial::loadSprite(int idx, const char *name)
{
    char path[0x100];
    MI_CpuFill8(path, 0, sizeof(path));
    sprintf(path, "/data_iz/pic3d/script/%s.pac_", name);
    this->sprites[idx].key = g3DPlaneCtrl->file.loadFromPath(5, path, 1, 0, 0, 0, 0, 0);
    this->spriteShown = false;
}

void CSubAdventureScreenTutorial::releaseSprite(int idx)
{
    g3DPlaneCtrl->file.release(this->sprites[idx].key);
}

#pragma optimization_level 2
void CSubAdventureScreenTutorial::releaseAllSprites(void)
{
    g3DPlaneCtrl->destroy(this->planeSet);
    for (int i = 0; i < 4; i++) {
        this->releaseSprite(i);
    }
}
#pragma optimization_level reset

#ifdef NONMATCHING
void CSubAdventureScreenTutorial::uploadSprite(int idx)
{
    g3DPlaneCtrl->file.loadToVram(this->sprites[idx].key, 0, 0);
    this->setupSpritePlane(idx);
}
#else
extern "C" void _ZN10C3DSprFile10loadToVramEihi(void);

asm void CSubAdventureScreenTutorial::uploadSprite(int idx)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    mov r4, r1
    mov r0, #0x2c
    mla r1, r4, r0, r5
    ldr r0, [pc, #0x20]
    mov r2, #0
    ldr r1, [r1, #0x14]
    ldr r0, [r0]
    mov r3, r2
    bl _ZN10C3DSprFile10loadToVramEihi
    mov r0, r5
    mov r1, r4
    bl setupSpritePlane
    ldmfd sp!, {r3, r4, r5, pc}
    dcd g3DPlaneCtrl

}
#endif

BOOL CSubAdventureScreenTutorial::isSpriteReady(int idx)
{
    sfkey_t key = this->sprites[idx].key;
    if (key == 0) {
        return FALSE;
    }
    if (g3DPlaneCtrl->file.tryFinalize(key)) {
        return FALSE;
    }
    g3DPlaneCtrl->file.isInVram(key);
    return TRUE;
}

#ifdef NONMATCHING
void CSubAdventureScreenTutorial::setupSpritePlane(int idx)
{
    g3DPlaneCtrl->setTex(this->planeSet, 1, this->sprites[idx].key);
    g3DPlaneCtrl->setGraphicIdx(this->planeSet, 1, 0, false);
    g3DPlaneCtrl->setPos(this->planeSet, 1, 0, 0);
    g3DPlaneCtrl->setDepth(this->planeSet, 1, 0);
    g3DPlaneCtrl->setFlag(this->planeSet, 1, 2, true);
}
#else
extern "C" {
void _ZN12C3DPlaneCtrl13setGraphicIdxEiihb(void);
void _ZN12C3DPlaneCtrl6setPosEiiss(void);
void _ZN12C3DPlaneCtrl6setTexEiih(void);
void _ZN12C3DPlaneCtrl7setFlagEiitb(void);
void _ZN12C3DPlaneCtrl8setDepthEiij(void);
}

asm void CSubAdventureScreenTutorial::setupSpritePlane(int idx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r7, r0
    mov r0, #0x2c
    mla r0, r1, r0, r7
    ldr r4, [pc, #0x7c]
    ldr r3, [r0, #0x14]
    mov r6, #1
    ldr r0, [r4]
    ldr r1, [r7, #0xcc]
    mov r2, r6
    and r3, r3, #0xff
    bl _ZN12C3DPlaneCtrl6setTexEiih
    mov r5, #0
    str r5, [sp]
    ldr r0, [r4]
    ldr r1, [r7, #0xcc]
    mov r2, r6
    mov r3, r5
    bl _ZN12C3DPlaneCtrl13setGraphicIdxEiihb
    str r5, [sp]
    ldr r0, [r4]
    ldr r1, [r7, #0xcc]
    mov r2, r6
    mov r3, r5
    bl _ZN12C3DPlaneCtrl6setPosEiiss
    mov r3, r5
    ldr r0, [r4]
    ldr r1, [r7, #0xcc]
    mov r2, r6
    bl _ZN12C3DPlaneCtrl8setDepthEiij
    str r6, [sp]
    ldr r0, [r4]
    ldr r1, [r7, #0xcc]
    mov r2, r6
    mov r3, #2
    bl _ZN12C3DPlaneCtrl7setFlagEiitb
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
    dcd g3DPlaneCtrl

}
#endif

void CSubAdventureScreenTutorial::init(void)
{
    MI_CpuFill8(this->sprites, 0, sizeof(this->sprites));
    this->fadeLevel = 0;
    this->screenState = 0;
    sSpriteRequest.name = NULL;
    sSpriteRequest.closeRequested = FALSE;
    sSpriteRequest.finished = FALSE;

    this->tileBuffer = new u8[0xc000];
    this->screenBuffer = new u16[0x300];
    for (int i = 0; i < 0x300; i++) {
        this->screenBuffer[i] = i;
    }
}

int CSubAdventureScreenTutorial::transfer(void *data)
{
    return 1;
}

void CSubAdventureScreenTutorial::update(int param)
{
    switch (this->screenState) {
    case 0:
        if (this->screenManager->getCurSceneSub() == SCENE_ADVENTURE_TUTORIAL
            && this->screenManager->getCurSceneMain() == SCENE_ADVENTURE_TUTORIAL) {
            this->screenState = 1;
        }
        break;

    case 1:
        if (this->screenManager->getCurSceneSub() == SCENE_ADVENTURE_TUTORIAL
            && this->screenManager->getCurSceneMain() == SCENE_ADVENTURE_TUTORIAL) {
            g3DPlaneCtrl->acquire();
            this->planeSet = g3DPlaneCtrl->create(1, true);
            this->screenState = 2;
        }
        break;

    case 2:
        this->updateSprites();
        Graphics::SetScreenBrightness(1, this->fadeLevel * 16 / 8 - 16);
        if (sSpriteRequest.closeRequested) {
            this->screenState = 3;
        }
        break;

    case 3:
        if (--this->fadeLevel <= 0) {
            this->fadeLevel = 0;
            this->finish();
            this->screenState = 4;
        }
        Graphics::SetScreenBrightness(1, this->fadeLevel * 16 / 8 - 16);
        break;

    case 4:
        sSpriteRequest.finished = TRUE;
        break;
    }
}

void CSubAdventureScreenTutorial::updateLate(void) {}

void CSubAdventureScreenTutorial::finish(void)
{
    this->releaseAllSprites();
    g3DPlaneCtrl->release();
    delete[] this->tileBuffer;
    this->tileBuffer = NULL;
    delete[] this->screenBuffer;
    this->screenBuffer = NULL;
}

void CSubAdventureScreenTutorial::close(void) {}

#ifdef NONMATCHING
void CSubAdventureScreenTutorial::updateSprites(void)
{
    for (int i = 0; i < 4; i++) {
        if (this->sprites[i].state == 5) {
            this->sprites[i].state = 0;
        }
    }

    if (sSpriteRequest.name != NULL) {
        for (int i = 0; i < 4; i++) {
            int state = this->sprites[i].state;
            if (state == 0 && sSpriteRequest.name != NULL) {
                this->loadSprite(i, sSpriteRequest.name);
                this->sprites[i].state = 1;
                sSpriteRequest.name = NULL;
            } else if (state >= 1 && state <= 3) {
                this->releaseSprite(i);
                this->sprites[i].state = 5;
            }
        }
    }

    int loadingIdx = -1;
    int readyIdx = -1;
    int shownIdx = -1;
    for (int i = 0; i < 4; i++) {
        switch (this->sprites[i].state) {
        case 1:
            loadingIdx = i;
            if (!this->isSpriteReady(i)) {
                break;
            }
            this->sprites[i].state = 2;
            // fallthrough
        case 2:
            loadingIdx = i;
            this->sprites[i].state = 3;
            break;
        case 3:
            readyIdx = i;
            break;
        case 4:
            shownIdx = i;
            break;
        }
    }

    if (shownIdx >= 0) {
        if (loadingIdx >= 0 || readyIdx >= 0) {
            if (--this->fadeLevel <= 0) {
                this->fadeLevel = 0;
                this->sprites[shownIdx].state = 5;
                this->releaseSprite(shownIdx);
            }
        } else if (++this->fadeLevel >= 8) {
            this->fadeLevel = 8;
        }
    }

    if (this->fadeLevel > 0) {
        return;
    }
    if (readyIdx < 0) {
        return;
    }

    this->uploadSprite(readyIdx);
    this->sprites[readyIdx].state = 4;
}
#else
asm void CSubAdventureScreenTutorial::updateSprites(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r6, #0
    mov r9, r0
    mov r4, #0x2c
    mov r2, r6
_02125124:
    mla r1, r2, r4, r9
    ldr r0, [r1, #0x18]
    add r2, r2, #1
    cmp r0, #5
    streq r6, [r1, #0x18]
    cmp r2, #4
    blt _02125124
    ldr r5, [pc, #0x190]
    ldr r0, [r5]
    cmp r0, #0
    beq _021251B8
    mov r8, #0
    mov r11, #5
    mov r10, #1
_0212515C:
    mla r7, r8, r4, r9
    ldr r0, [r7, #0x18]
    cmp r0, #0
    bne _02125190
    ldr r2, [r5]
    cmp r2, #0
    beq _02125190
    mov r0, r9
    mov r1, r8
    bl loadSprite
    str r10, [r7, #0x18]
    str r6, [r5]
    b _021251AC
_02125190:
    sub r0, r0, #1
    cmp r0, #2
    bhi _021251AC
    mov r0, r9
    mov r1, r8
    bl releaseSprite
    str r11, [r7, #0x18]
_021251AC:
    add r8, r8, #1
    cmp r8, #4
    blt _0212515C
_021251B8:
    mvn r4, #0
    mov r5, r4
    mov r6, r4
    mov r8, #0
    mov r10, #2
    mov r11, #3
_021251D0:
    mov r0, #0x2c
    mla r7, r8, r0, r9
    ldr r0, [r7, #0x18]
    cmp r0, #4
    addls pc, pc, r0, lsl #2
    b _02125230
_021251E8:
    b _02125230
    b _021251FC
    b _02125218
    b _02125224
    b _0212522C
_021251FC:
    mov r0, r9
    mov r1, r8
    mov r4, r8
    bl isSpriteReady
    cmp r0, #0
    beq _02125230
    str r10, [r7, #0x18]
_02125218:
    mov r4, r8
    str r11, [r7, #0x18]
    b _02125230
_02125224:
    mov r5, r8
    b _02125230
_0212522C:
    mov r6, r8
_02125230:
    add r8, r8, #1
    cmp r8, #4
    mov r3, #0
    blt _021251D0
    cmp r6, #0
    mov r7, #0x2c
    blt _021252A8
    cmp r4, #0
    bge _0212525C
    cmp r5, #0
    blt _02125290
_0212525C:
    ldr r0, [r9, #0xc4]
    sub r0, r0, #1
    str r0, [r9, #0xc4]
    cmp r0, #0
    bgt _021252A8
    mla r2, r6, r7, r9
    str r3, [r9, #0xc4]
    mov r3, #5
    mov r0, r9
    mov r1, r6
    str r3, [r2, #0x18]
    bl releaseSprite
    b _021252A8
_02125290:
    ldr r0, [r9, #0xc4]
    add r0, r0, #1
    str r0, [r9, #0xc4]
    cmp r0, #8
    movge r0, #8
    strge r0, [r9, #0xc4]
_021252A8:
    ldr r0, [r9, #0xc4]
    cmp r0, #0
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r5, #0
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    mov r1, r5
    bl uploadSprite
    mla r0, r5, r7, r9
    mov r1, #4
    str r1, [r0, #0x18]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    dcd sSpriteRequest

}
#endif
