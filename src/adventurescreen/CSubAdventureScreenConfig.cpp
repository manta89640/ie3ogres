// clang-format off
#include "CSubAdventureScreenConfig.hpp"
#include "init/arm9_init.hpp"
#include <stdio.h>
// clang-format on

SConfigPictureRequest gConfigPictureRequest;

int CSubAdventureScreenConfig::signal(int arg)
{
    return 1;
}

#ifdef NONMATCHING
void CSubAdventureScreenConfig::loadSlot(int slot, const char *name)
{
    char path[0x100];

    MI_CpuFill8(path, 0, sizeof(path));
    sprintf(path, "/data_iz/pic3d/script/%s.pac_", name);
    this->slots[slot].key = g3DPlaneCtrl->file.loadFromPath(5, path, TRUE, false, false, NULL, 0, 0);
    this->planeReady = FALSE;
}
#else // NONMATCHING
// clang-format off
extern "C" const char gConfigPicturePathFormat[];
extern "C" void _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm(void);

asm void CSubAdventureScreenConfig::loadSlot(int slot, const char *name)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x114
    add r7, sp, #0x14
    mov r5, r0
    mov r8, r2
    mov r6, #0
    mov r4, r1
    mov r0, r7
    mov r1, r6
    mov r2, #0x100
    bl MI_CpuFill8
    ldr r1, =gConfigPicturePathFormat
    mov r0, r7
    mov r2, r8
    bl sprintf
    ldr r0, =g3DPlaneCtrl
    mov r2, r7
    ldr r0, [r0]
    mov r1, #5
    str r6, [sp]
    str r6, [sp, #4]
    str r6, [sp, #8]
    str r6, [sp, #0xc]
    mov r3, #1
    str r6, [sp, #0x10]
    bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
    mov r1, #0x2c
    mla r1, r4, r1, r5
    str r0, [r1, #0x14]
    strb r6, [r5, #0xc0]
    add sp, sp, #0x114
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
// clang-format on
#endif // NONMATCHING

void CSubAdventureScreenConfig::releaseSlot(int slot)
{
    g3DPlaneCtrl->file.release(this->slots[slot].key);
}

#pragma optimization_level 2
void CSubAdventureScreenConfig::releaseSlots(void)
{
    g3DPlaneCtrl->destroy(this->planeSet);
    for (int i = 0; i < SLOT_COUNT; i++) {
        this->releaseSlot(i);
    }
}
#pragma optimization_level reset

#ifdef NONMATCHING
void CSubAdventureScreenConfig::showSlot(int slot)
{
    g3DPlaneCtrl->file.loadToVram(this->slots[slot].key, 0, 0);
    this->setupPlane(slot);
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN10C3DSprFile10loadToVramEihi(void);
extern "C" void _ZN25CSubAdventureScreenConfig10setupPlaneEi(void);

asm void CSubAdventureScreenConfig::showSlot(int slot)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    mov r4, r1
    mov r0, #0x2c
    mla r1, r4, r0, r5
    ldr r0, =g3DPlaneCtrl
    mov r2, #0
    ldr r1, [r1, #0x14]
    ldr r0, [r0]
    mov r3, r2
    bl _ZN10C3DSprFile10loadToVramEihi
    mov r0, r5
    mov r1, r4
    bl _ZN25CSubAdventureScreenConfig10setupPlaneEi
    ldmfd sp!, {r3, r4, r5, pc}
}
// clang-format on
#endif // NONMATCHING

BOOL CSubAdventureScreenConfig::isSlotReady(int slot)
{
    sfkey_t key = this->slots[slot].key;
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
void CSubAdventureScreenConfig::setupPlane(int slot)
{
    g3DPlaneCtrl->setTex(this->planeSet, 1, this->slots[slot].key);
    g3DPlaneCtrl->setGraphicIdx(this->planeSet, 1, 0, false);
    g3DPlaneCtrl->setPos(this->planeSet, 1, 0, 0);
    g3DPlaneCtrl->setDepth(this->planeSet, 1, 0);
    g3DPlaneCtrl->setFlag(this->planeSet, 1, 2, true);
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN12C3DPlaneCtrl6setTexEiih(void);
extern "C" void _ZN12C3DPlaneCtrl13setGraphicIdxEiiib(void);
extern "C" void _ZN12C3DPlaneCtrl6setPosEiiss(void);
extern "C" void _ZN12C3DPlaneCtrl8setDepthEiij(void);
extern "C" void _ZN12C3DPlaneCtrl7setFlagEiitb(void);

asm void CSubAdventureScreenConfig::setupPlane(int slot)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r7, r0
    mov r0, #0x2c
    mla r0, r1, r0, r7
    ldr r4, =g3DPlaneCtrl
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
    bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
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
}
// clang-format on
#endif // NONMATCHING

void CSubAdventureScreenConfig::init(void)
{
    MI_CpuFill8(this->slots, 0, sizeof(this->slots));
    this->fadeTimer = 0;
    this->state = STATE_WAIT_SCENE;
    gConfigPictureRequest.pictureName = NULL;
    gConfigPictureRequest.exitRequested = FALSE;
    gConfigPictureRequest.exited = FALSE;

    this->screenBuffer = new u8[0xC000];
    this->tileIndices = new u16[0x300];
    for (int i = 0; i < 0x300; i++) {
        this->tileIndices[i] = i;
    }
}

int CSubAdventureScreenConfig::transfer(void *arg)
{
    return 1;
}

void CSubAdventureScreenConfig::update(BOOL param)
{
    switch (this->state) {
    case STATE_WAIT_SCENE:
        if (this->screenManager->getCurSceneSub() != SCENE_ADVENTURE_CONFIG) {
            return;
        }
        if (this->screenManager->getCurSceneMain() == SCENE_ADVENTURE_CONFIG) {
            this->state = STATE_SETUP;
        }
        break;
    case STATE_SETUP:
        if (this->screenManager->getCurSceneSub() != SCENE_ADVENTURE_CONFIG) {
            return;
        }
        if (this->screenManager->getCurSceneMain() != SCENE_ADVENTURE_CONFIG) {
            return;
        }
        g3DPlaneCtrl->acquire();
        this->planeSet = g3DPlaneCtrl->create(1, true);
        this->state = STATE_RUN;
        break;
    case STATE_RUN:
        this->updatePictures();
        if (gConfigPictureRequest.exitRequested) {
            this->state = STATE_EXIT;
        }
        break;
    case STATE_EXIT:
        if (--this->fadeTimer > 0) {
            return;
        }
        this->fadeTimer = 0;
        this->releaseResources();
        this->state = STATE_DONE;
        break;
    case STATE_DONE:
        gConfigPictureRequest.exited = TRUE;
        break;
    }
}

void CSubAdventureScreenConfig::updateLate(void) {}

void CSubAdventureScreenConfig::releaseResources(void)
{
    this->releaseSlots();
    g3DPlaneCtrl->release();
    delete[] this->screenBuffer;
    this->screenBuffer = NULL;
    delete[] this->tileIndices;
    this->tileIndices = NULL;
}

void CSubAdventureScreenConfig::close(void) {}

void CSubAdventureScreenConfig::updatePictures(void)
{
    int i;

    for (i = 0; i < SLOT_COUNT; i++) {
        if (this->slots[i].state == SLOT_RELEASED) {
            this->slots[i].state = SLOT_EMPTY;
        }
    }

    if (gConfigPictureRequest.pictureName != NULL) {
        for (i = 0; i < SLOT_COUNT; i++) {
            if (this->slots[i].state == SLOT_EMPTY && gConfigPictureRequest.pictureName != NULL) {
                this->loadSlot(i, gConfigPictureRequest.pictureName);
                this->slots[i].state = SLOT_LOADING;
                gConfigPictureRequest.pictureName = NULL;
            } else if ((u32)(this->slots[i].state - SLOT_LOADING) <= SLOT_READY - SLOT_LOADING) {
                this->releaseSlot(i);
                this->slots[i].state = SLOT_RELEASED;
            }
        }
    }

    int loading = -1;
    int ready = -1;
    int shown = -1;
    for (i = 0; i < SLOT_COUNT; i++) {
        switch (this->slots[i].state) {
        case SLOT_LOADING:
            loading = i;
            if (!this->isSlotReady(i)) {
                break;
            }
            this->slots[i].state = SLOT_LOADED;
        case SLOT_LOADED:
            loading = i;
            this->slots[i].state = SLOT_READY;
            break;
        case SLOT_READY:
            ready = i;
            break;
        case SLOT_SHOWN:
            shown = i;
            break;
        }
    }

    if (shown >= 0) {
        if (loading >= 0 || ready >= 0) {
            if (--this->fadeTimer <= 0) {
                this->fadeTimer = 0;
                this->slots[shown].state = SLOT_RELEASED;
                this->releaseSlot(shown);
            }
        } else if (++this->fadeTimer >= FADE_FRAMES) {
            this->fadeTimer = FADE_FRAMES;
        }
    }

    if (this->fadeTimer > 0) {
        return;
    }
    if (ready < 0) {
        return;
    }

    this->showSlot(ready);
    this->slots[ready].state = SLOT_SHOWN;
}
