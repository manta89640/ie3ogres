// clang-format off
#include "CSubAdventureScreenConfig.hpp"
#include "init/arm9_init.hpp"
#include <stdio.h>
// clang-format on

extern "C" const char gConfigPicturePathFormat[];

SConfigPictureRequest gConfigPictureRequest;

int CSubAdventureScreenConfig::signal(int arg)
{
    return 1;
}

#pragma push
#pragma opt_propagation off
void CSubAdventureScreenConfig::loadSlot(int slot, const char *name)
{
    char path[0x100];

    MI_CpuFill8(path, 0, sizeof(path));
    sprintf(path, gConfigPicturePathFormat, name);
    this->slots[slot].key = g3DPlaneCtrl->getSpriteFile()->loadFromPath(5, path, TRUE, false, false, NULL, 0, 0);
    this->planeReady = FALSE;
}
#pragma pop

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

#pragma push
#pragma opt_propagation off
void CSubAdventureScreenConfig::showSlot(int slot)
{
    sfkey_t spriteKey = this->slots[slot].key;
    g3DPlaneCtrl->getSpriteFile()->loadToVram(spriteKey, 0, 0);
    this->setupPlane(slot);
}
#pragma pop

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

#pragma push
#pragma opt_propagation off
void CSubAdventureScreenConfig::setupPlane(int slot)
{
    sfkey_t spriteKey = this->slots[slot].key;
    g3DPlaneCtrl->setTex(this->planeSet, 1, spriteKey);
    g3DPlaneCtrl->setGraphicIdx(this->planeSet, 1, 0, false);
    g3DPlaneCtrl->setPos(this->planeSet, 1, 0, 0);
    g3DPlaneCtrl->setDepth(this->planeSet, 1, 0);
    g3DPlaneCtrl->setFlag(this->planeSet, 1, 2, true);
}
#pragma pop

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
