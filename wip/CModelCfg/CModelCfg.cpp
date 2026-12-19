// clang-format off
#include <nitro.h>
#include <string.h>

#include "init/arm9_init.hpp"
#include "CModelCfg.hpp"
// clang-format on

void SAnimState::reset(void)
{
    MI_CpuClearFast(this, sizeof(SAnimState));
    this->curAnim = -1;
    this->nextAnim = -1;
}

void CModelCfg::reset(void)
{
    this->res = NULL;
    this->scriptLoaded = FALSE;
    this->animState.reset();
    this->resetSoundGroups();
}

BOOL CModelCfg::init(SNsbResource *res)
{
    if (res->type != 2) {
        return FALSE;
    }
    this->destroy();
    this->res = gNsbResourceMan->aquire(res);
    return TRUE;
}

BOOL CModelCfg::initFromModelCfg(CModelCfg *other)
{
    return this->init(other->res);
}

#ifdef NONMATCHING
BOOL CModelCfg::loadFromPath(const char *path, BOOL async)
{
    this->destroy();
    this->res = gNsbResourceMan->getFromPathEx(path, 2, async, 0, 0, false, 1);
    return this->res != NULL;
}
#else
// clang-format off
extern "C" void _ZN15CNsbResourceMan13getFromPathExEPKchimmbh(void);

asm BOOL CModelCfg::loadFromPath(const char *path, BOOL async)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x10
    ldr r3, [r0]
    mov r8, r0
    ldr r3, [r3, #0x20]
    mov r7, r1
    mov r6, r2
    blx r3
    mov r5, #0
    str r5, [sp]
    str r5, [sp, #4]
    str r5, [sp, #8]
    mov r4, #1
    ldr r0, =gNsbResourceMan
    str r4, [sp, #0xc]
    ldr r0, [r0]
    mov r1, r7
    mov r3, r6
    mov r2, #2
    bl _ZN15CNsbResourceMan13getFromPathExEPKchimmbh
    str r0, [r8, #4]
    cmp r0, #0
    moveq r0, r5
    movne r0, r4
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
// clang-format on
#endif

#ifdef NONMATCHING
BOOL CModelCfg::loadFromMemory(void *data, size_t size)
{
    this->destroy();
    this->res = gNsbResourceMan->allocate(data, size, 2);
    return this->res != NULL;
}
#else
// clang-format off
extern "C" void _ZN15CNsbResourceMan8allocateEPvmh(void);

asm BOOL CModelCfg::loadFromMemory(void *data, size_t size)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r3, [r0]
    mov r6, r0
    ldr r3, [r3, #0x20]
    mov r5, r1
    mov r4, r2
    blx r3
    ldr r0, =gNsbResourceMan
    mov r1, r5
    ldr r0, [r0]
    mov r2, r4
    mov r3, #2
    bl _ZN15CNsbResourceMan8allocateEPvmh
    str r0, [r6, #4]
    cmp r0, #0
    moveq r0, #0
    movne r0, #1
    ldmfd sp!, {r4, r5, r6, pc}
}
// clang-format on
#endif

void CModelCfg::destroy(void)
{
    if (this->res != NULL) {
        gNsbResourceMan->release(this->res);
    }
    this->reset();
}

BOOL CModelCfg::setClipByIndex(int index)
{
    return this->applyClip(this->getClipEntry(index), index);
}

BOOL CModelCfg::setClipByName(const char *clipName)
{
    int index = this->findClipIndex(clipName);
    return this->applyClip(this->getClipEntry(index), index);
}

BOOL CModelCfg::applyClip(SClipEntry *clip, int index)
{
    if (clip == NULL) {
        this->resetSpeed();
        return FALSE;
    }
    this->animState.curAnim = index;
    fx32 start = clip->startFrame;
    this->animState.frame = start;
    this->animState.startFrame = start;
    this->animState.endFrame = clip->endFrame;
    this->animState.speed = clip->speed;
    this->animState.baseSpeed = clip->speed;
    this->animState.finished = 0;
    this->animState.endMode = 0;
    this->setFrame(start);
    this->resetSoundGroups();
    return TRUE;
}

void CModelCfg::resetSpeed(void)
{
    this->animState.speed = this->animState.baseSpeed;
}

void CModelCfg::setFrame(fx32 frame)
{
    this->animState.frame = frame;
}

BOOL CModelCfg::isFinished(void)
{
    return this->animState.finished != 0;
}

void CModelCfg::setEndMode(u8 endMode)
{
    this->animState.endMode = endMode;
}

u8 CModelCfg::getEndMode(void)
{
    return this->animState.endMode;
}

SClipEntry *CModelCfg::getClipEntry(int index)
{
    if (!this->ensureScriptLoaded()) {
        return NULL;
    }
    SScriptInstruction *list = this->script.getInstructionByID(0x3E8);
    if (list == NULL) {
        return NULL;
    }
    if (index < 0 || index >= *(s32 *)(list + 1)) {
        return NULL;
    }
    return (SClipEntry *)((u8 *)list + 0xC) + index;
}

// -O2 keeps the bottom-tested loop shape without rotating it
#pragma optimization_level 2
int CModelCfg::findClipIndex(const char *clipName)
{
    if (clipName == NULL) {
        return -1;
    }
    if (!this->ensureScriptLoaded()) {
        return -1;
    }
    SScriptInstruction *list = this->script.getInstructionByID(0x3E8);
    if (list == NULL) {
        return -1;
    }
    SClipEntry *entry = (SClipEntry *)((u8 *)list + 0xC);
    int i = 0;
    while (i < *(s32 *)(list + 1)) {
        if (strcmp(entry->name, clipName) == 0) {
            return i;
        }
        i++;
        entry++;
    }
    return -1;
}
#pragma optimization_level reset

fx32 CModelCfg::update(int vblanks)
{
    fx32 delta = vblanks * this->animState.speed;
    if (vblanks < 0) {
        this->animState.frame = this->animState.endFrame;
        return this->animState.endFrame;
    }
    this->animState.frame += delta;
    if (this->animState.frame >= this->animState.endFrame) {
        this->animState.finished = 1;
        switch (this->animState.endMode) {
        case 0:
            if (this->animState.nextAnim == -1) {
                this->animState.frame = this->animState.endFrame;
            } else if (this->animState.nextAnim == this->animState.curAnim) {
                this->animState.finished = 1;
                this->animState.endMode = 1;
                this->animState.frame = this->animState.endFrame;
            } else if (!this->setClipByIndex(this->animState.nextAnim)) {
                this->animState.nextAnim = -1;
                this->animState.endMode = 2;
                this->animState.frame = this->animState.endFrame;
            }
            break;
        case 1:
            this->animState.frame = this->animState.startFrame;
            break;
        default:
            this->animState.frame = this->animState.endFrame;
            break;
        }
    }
    return this->animState.frame;
}

int CModelCfg::isReady(void)
{
    return gNsbResourceMan->tryFinalize(this->res);
}

void CModelCfg::resetSoundGroups(void)
{
    this->soundGroups[0].active = 0;
    this->soundGroups[1].active = 0;
    this->soundGroups[2].active = 0;
    this->soundGroupCount = 0;
}
