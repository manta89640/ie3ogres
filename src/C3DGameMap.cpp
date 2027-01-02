// clang-format off
#include "C3DGameMap.hpp"

#include <string.h>

#include "C3DDevice.hpp"
#include "CAllocator.hpp"
#include "CConfig.hpp"
#include "CUnitMan.hpp"
#include "GameData.hpp"
// clang-format on

#ifndef NONMATCHING
static const int kMapAnimResTypes[4] = { 7, 8, 9, 10 };

extern "C" {
void _ZN10C3DGameMap11releaseSlotEP13SMapModelSlot(void);
void _ZN6CModel11tryFinalizeEv(void);
void _ZN6CModel17releaseAllMotionsEv(void);
void _ZN6CModel12setMotionResEP12SNsbResourcei(void);
void _ZN15CNsbResourceMan11tryFinalizeEP12SNsbResource(void);
void _ZN15CNsbResourceMan15initPacResourceEP12SNsbResourceii(void);
void _ZN15CNsbResourceMan7releaseEP12SNsbResource(void);
}
#endif

void SMapModelSlot::init(CModel *model)
{
    MI_CpuClearFast(this, sizeof(SMapModelSlot));
    this->model = model;
    MTX_Identity43(&this->mtx);
}

void SMapModelSlot::updateAnims(s32 delta)
{
    for (int i = 0; i < 5; i++) {
        if (this->anims[i].frameCount != 0) {
            this->anims[i].frame += FX32_CONST(delta);
            if (this->anims[i].frame > this->anims[i].frameCount) {
                this->anims[i].frame = 0;
            }
            this->model->setMotionFrame(this->anims[i].frame, i);
        }
    }
}

const char *C3DGameMap::getPkhPath(int type)
{
    switch (type) {
    case 1:
        return "/data_iz/model/obj/mv_nsbmd.pkh";
    case 5:
        return "/data_iz/model/obj/mv_nsbtx.pkh";
    case 3:
        return "/data_iz/model/pac/mv_pac.pkh";
    case 0:
    case 2:
    case 4:
    default:
        return NULL;
    }
}

const char *C3DGameMap::getPkbPath(int type)
{
    switch (type) {
    case 1:
        return "/data_iz/model/obj/mv_nsbmd.pkb";
    case 5:
        return "/data_iz/model/obj/mv_nsbtx.pkb";
    case 3:
        return "/data_iz/model/pac/mv_pac.pkb";
    case 0:
    case 2:
    case 4:
    default:
        return NULL;
    }
}

bool C3DGameMap::getFileKeys(const char *path, int *outIdx, s32 *outCode)
{
    char keyName[16] = { 0 };

    if (path == NULL) {
        return false;
    }

    if (*outIdx != 7 && *outIdx != 8 && *outIdx != 9) {
        return false;
    }

    if (STD_CompareNString(path, "mv", 2) == 0) {
        switch (*outIdx) {
        case 7:
            *outIdx = 1;
            strncpy(keyName, path + 2, 5);
            break;
        case 9:
            *outIdx = 5;
            strncpy(keyName, path + 2, 5);
            break;
        case 8:
            *outIdx = 3;
            strncpy(keyName, path + 2, 5);
            break;
        default:
            return false;
        }
    } else {
        return false;
    }

    if (this->files[*outIdx].data == NULL || !this->files[*outIdx].available) {
        return false;
    }

    *outCode = Archive::GetMapNameHash(this->files[*outIdx].data, keyName);
    return true;
}

SMapModelSlot *C3DGameMap::getSlot(int slotId)
{
    int idx = slotId - 1;
    if (idx < 0 || idx >= this->modelCount || this->slots == NULL) {
        return NULL;
    }
    return &this->slots[idx];
}

BOOL C3DGameMap::setupSlot(SMapModelSlot *slot)
{
    if (slot == NULL) {
        return FALSE;
    }

    if (slot->loadState == 3) {
        return TRUE;
    }

    if (slot->loadState != 2) {
        return FALSE;
    }

    if (slot->model->tryFinalize() != 0) {
        return FALSE;
    }

    if (!slot->model->isRenderObjReady()) {
        if (!slot->model->setupRenderObj(0, 0)) {
            this->releaseSlot(slot);
            return FALSE;
        }
        slot->model->setRenderLayer(2);
        slot->model->setFlags(0x20);
    }

    for (int i = 0; i < 5; i++) {
        if (slot->model->getTexture(i)->isEmpty()) {
            continue;
        }
        if (slot->model->getTexture(i)->isAttached()) {
            continue;
        }
        if (!slot->model->setupTexture(i, FALSE)) {
            slot->model->releaseTexture(i);
            return FALSE;
        }
    }

    slot->model->bindTextures(TRUE);

    if (this->slots->compactTexPending) {
        CTexture *tex = slot->model->getTexture(0);
        if (tex != NULL) {
            tex->compactResource();
        }
        this->slots->compactTexPending = 0;
    }

    for (int i = 0; i < 5; i++) {
        if (slot->model->getMotion(i)->isEmpty()) {
            continue;
        }
        if (slot->model->getMotion(i)->isLoaded()) {
            continue;
        }
        if (!slot->model->loadMotion(i, 0)) {
            slot->model->releaseMotion(i);
            return FALSE;
        }
        slot->model->attachMotion(i);
        CMotion *motion = slot->model->getMotion(i);
        if (motion != NULL) {
            slot->anims[i].frame = 0;
            slot->anims[i].frameCount = motion->getFrameCount();
        }
    }

    return TRUE;
}

#ifdef NONMATCHING
#pragma opt_rotateloops off
int C3DGameMap::pollSlotLoad(SMapModelSlot *slot)
{
    if (slot == NULL) {
        return -1;
    }

    const int animTypes[4] = { 7, 8, 9, 10 };

    if (!(slot->flags & 1)) {
        return -1;
    }

    if (slot->loadState == 3) {
        return 0;
    }

    int res = slot->model->tryFinalize();
    if (res != 0) {
        if (res == 1) {
            slot->loadState = 1;
            return res;
        }
        this->releaseSlot(slot);
        return res;
    }

    if (slot->motionPacRes != NULL) {
        res = gNsbResourceMan->tryFinalize(slot->motionPacRes);
        if (res != 0) {
            if (res == 1) {
                slot->loadState = 1;
                return res;
            }
            this->releaseSlot(slot);
            return res;
        }

        slot->model->releaseAllMotions();
        for (int i = 0; i < 5; i++) {
            SNsbResource *part = gNsbResourceMan->initPacResource(slot->motionPacRes, i, animTypes[i]);
            if (part != NULL) {
                slot->model->setMotionRes(part, i);
                gNsbResourceMan->release(part);
            }
        }
        gNsbResourceMan->release(slot->motionPacRes);
        slot->motionPacRes = NULL;
    }

    slot->loadState = 2;
    return 0;
}
#pragma opt_rotateloops reset
#else
asm int C3DGameMap::pollSlotLoad(SMapModelSlot *slot)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x10
    movs r5, r1
    mov r6, r0
    addeq sp, sp, #0x10
    mvneq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, =kMapAnimResTypes
    add r4, sp, #0
    ldmia r0, {r0, r1, r2, r3}
    stmia r4, {r0, r1, r2, r3}
    ldr r0, [r5, #0x20]
    tst r0, #1
    addeq sp, sp, #0x10
    mvneq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldrb r0, [r5, #0x24]
    cmp r0, #3
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, [r5, #0x5c]
    bl _ZN6CModel11tryFinalizeEv
    movs r7, r0
    beq checkMotionPac
    cmp r7, #1
    moveq r1, #1
    addeq sp, sp, #0x10
    streqb r1, [r5, #0x24]
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN10C3DGameMap11releaseSlotEP13SMapModelSlot
    add sp, sp, #0x10
    mov r0, r7
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
checkMotionPac:
    ldr r1, [r5, #0x60]
    cmp r1, #0
    beq markReady
    ldr r7, =gNsbResourceMan
    ldr r0, [r7]
    bl _ZN15CNsbResourceMan11tryFinalizeEP12SNsbResource
    movs r8, r0
    beq unpackMotions
    cmp r8, #1
    moveq r1, #1
    addeq sp, sp, #0x10
    streqb r1, [r5, #0x24]
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN10C3DGameMap11releaseSlotEP13SMapModelSlot
    add sp, sp, #0x10
    mov r0, r8
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
unpackMotions:
    ldr r0, [r5, #0x5c]
    bl _ZN6CModel17releaseAllMotionsEv
    mov r8, #0
    b motionLoopCond
motionLoopBody:
    ldr r0, [r7]
    ldr r1, [r5, #0x60]
    ldr r3, [r4, r8, lsl #2]
    mov r2, r8
    bl _ZN15CNsbResourceMan15initPacResourceEP12SNsbResourceii
    movs r6, r0
    beq motionLoopNext
    ldr r0, [r5, #0x5c]
    mov r1, r6
    mov r2, r8
    bl _ZN6CModel12setMotionResEP12SNsbResourcei
    cmp r0, #0
    ldr r0, [r7]
    mov r1, r6
    bne releasePart
    b releasePart
releasePart:
    bl _ZN15CNsbResourceMan7releaseEP12SNsbResource
motionLoopNext:
    add r8, r8, #1
motionLoopCond:
    cmp r8, #5
    blt motionLoopBody
    ldr r0, =gNsbResourceMan
    ldr r1, [r5, #0x60]
    ldr r0, [r0]
    bl _ZN15CNsbResourceMan7releaseEP12SNsbResource
    mov r0, #0
    str r0, [r5, #0x60]
markReady:
    mov r0, #2
    strb r0, [r5, #0x24]
    mov r0, #0
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

BOOL C3DGameMap::releaseSlot(SMapModelSlot *slot)
{
    if (slot == NULL) {
        return FALSE;
    }

    CModel *model = slot->model;
    if (model != NULL) {
        model->reload();
    }

    if (slot->motionPacRes != NULL) {
        gNsbResourceMan->release(slot->motionPacRes);
    }

    slot->init(model);
    return FALSE;
}

int C3DGameMap::allocSlot(SMapModelSlot **outSlot)
{
    SMapModelSlot *slot = this->getSlot(1);
    if (slot == NULL) {
        return 0;
    }

    for (int i = 0; i < this->modelCount; i++) {
        if (!(slot->flags & 1)) {
            if (outSlot != NULL) {
                *outSlot = slot;
            }
            return i + 1;
        }
        slot++;
    }

    return -1;
}

C3DGameMap::C3DGameMap()
{
    this->modelCount = 0;
    this->models = NULL;
    this->slots = NULL;
    this->collision = NULL;
}

C3DGameMap::~C3DGameMap()
{
    this->finalize();
}

bool C3DGameMap::init(int maxSlots)
{
    this->modelCount = maxSlots;
    this->initFiles(6);
    this->models = new CModel[maxSlots];
    this->collision = new CMapCollision();
    this->slots = static_cast<SMapModelSlot *>(gAllocator.allocate(sizeof(SMapModelSlot) * maxSlots));

    if (this->models == NULL || this->collision == NULL || this->slots == NULL) {
        this->finalize();
        return false;
    }

    this->collision->release();

    for (int i = 0; i < maxSlots; i++) {
        this->slots[i].init(&this->models[i]);
        this->models[i].reset();
    }

    this->animMode = 0;
    for (int i = 0; i < 6; i++) {
        this->arcKeys[i] = -1;
    }

    return true;
}

void C3DGameMap::finalize(void)
{
    this->closeFile(-1);
    this->closeFiles();
    this->unloadAll();

    if (this->slots != NULL) {
        gAllocator.deallocate(this->slots);
    }

    if (this->models != NULL) {
        for (int i = 0; i < this->modelCount; i++) {
            this->models[i].finalize();
        }
        delete[] this->models;
    }

    if (this->collision != NULL) {
        this->collision->release();
        delete this->collision;
    }
}

#pragma optimization_level 2
void C3DGameMap::update(u32 delta)
{
    SMapModelSlot *slot = this->getSlot(1);
    if (slot == NULL) {
        return;
    }

    if (g3DDevice->unk4 != 0) {
        delta = 0;
    }

    for (int i = 0; i < this->modelCount; i++, slot++) {
        if (slot->flags & 1) {
            switch (slot->loadState) {
            case 1:
                this->pollSlotLoad(slot);
                break;
            case 2:
                if (!(slot->flags & 2)) {
                    if (this->setupSlot(slot)) {
                        slot->loadState = 3;
                    } else {
                        this->releaseSlot(slot);
                    }
                }
                break;
            case 3:
                if (slot->flags & 0x100) {
                    slot->updateAnims(delta);
                }
                break;
            }
        }
    }
}
#pragma optimization_level reset

void C3DGameMap::render(void)
{
    NNS_G3dGePushMtx();

    int i;
    int drawnCount = 0;
    for (i = 1; i <= this->modelCount; i++) {
        SMapModelSlot *slot = this->getSlot(i);
        if (slot != NULL && slot->model != NULL && (slot->flags & 0x100)) {
            NNS_G3dGeIdentity();
            NNS_G3dGlbFlushVP();
            slot->model->applyTranslation();
            slot->model->applyRotation();
            slot->model->applyScale();
            NNS_G3dGeScale(gWorldScale.scaleMap, gWorldScale.scaleMap, gWorldScale.scaleMap);
            if (slot->useTransformMtx) {
                NNS_G3dGeMultMtx43(&slot->mtx);
            }
            if (slot->model->draw()) {
                drawnCount++;
            }
        }
    }

    NNS_G3dGePopMtx(1);
    if (drawnCount > 0) {
        NNS_G3dGeMtxMode(GX_MTXMODE_TEXTURE);
        NNS_G3dGeIdentity();
        NNS_G3dGlbFlushP();
    }
}

BOOL C3DGameMap::openArchive(int arcIdx, BOOL defer)
{
    const char *dirs[6] = {
        "obj/mr_nsbmd",
        "_obj/mv_nsbmd",
        "pac/mr_pac",
        "_pac/mv_pac",
        "obj/mr_nsbtx",
        NULL
    };
    char path[0x80];
    STD_TSPrintf(path, "model/%s", dirs[arcIdx]);
    if (defer) {
        this->arcKeys[arcIdx] = FileSystem::OpenArchiveDeferred(NULL, path);
    } else {
        this->arcKeys[arcIdx] = FileSystem::OpenArchiveDirect(NULL, path);
    }
    return TRUE;
}

BOOL C3DGameMap::isArchiveLoading(int arcIdx)
{
    return !FileSystem::IsArchiveReady(this->arcKeys[arcIdx]);
}

void C3DGameMap::closeArchive(int arcIdx)
{
    FileSystem::CloseArchive(this->arcKeys[arcIdx]);
    this->arcKeys[arcIdx] = -1;
}

int C3DGameMap::loadModelFromDir(const char *mapName)
{
    SMapModelSlot *slot = NULL;
    int slotId = this->allocSlot(&slot);
    if (slotId < 0) {
        return -1;
    }
    if (slot->model == NULL) {
        return -1;
    }

    char filename[0x80];
    STD_TSPrintf(filename, "%s.nsbmd_", mapName);

    if (mapName[1] != 'r') {
        OS_Terminate();
    }

    if (!slot->model->loadFromDir(this->arcKeys[0], filename, TRUE)) {
        this->releaseSlot(slot);
        return -1;
    }

    slot->model->setScale(gWorldScale.scaleMap, gWorldScale.scaleMap, gWorldScale.scaleMap);
    slot->model->setManualTextureBind(TRUE);
    strcpy(slot->name, mapName);
    slot->flags = 3;
    slot->loadState = 1;
    return slotId;
}

int C3DGameMap::loadModel(const char *mapName, BOOL async)
{
    SMapModelSlot *slot = NULL;
    int slotId = this->allocSlot(&slot);
    if (slotId < 0) {
        return -1;
    }
    if (slot->model == NULL) {
        return -1;
    }

    char path[0x80];
    Archive::GetMapModelPath(mapName, path);

    bool loaded = false;
    int fileIdx = 7;
    s32 code;
    if (this->getFileKeys(mapName, &fileIdx, &code)) {
        s32 offset;
        size_t size;
        if (Archive::PackHeaderGetOffsetAndSize(this->files[fileIdx].data, code, &offset, &size)) {
            loaded = slot->model->loadFromPath(this->getPkbPath(fileIdx), async, offset, size, true);
        }
    } else {
        loaded = slot->model->loadFromPath(path, async, 0, 0, false);
    }

    if (!loaded) {
        this->releaseSlot(slot);
        return -1;
    }

    slot->model->setScale(gWorldScale.scaleMap, gWorldScale.scaleMap, gWorldScale.scaleMap);
    slot->model->setManualTextureBind(TRUE);
    strcpy(slot->name, mapName);
    slot->flags = 3;
    if (async) {
        slot->loadState = 1;
    } else if (slot->loadState != 1) {
        slot->loadState = 2;
    }
    return slotId;
}

bool C3DGameMap::loadTextureFromDir(int slotId, int texIdx, const char *texName, bool async)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot == NULL || slot->model == NULL) {
        return false;
    }

    char filename[0x80];
    STD_TSPrintf(filename, "%s.nsbtx_", texName);

    int arcIdx = (texName[1] == 'r') ? 4 : -1;
    if (arcIdx < 0) {
        OS_Terminate();
    }

    BOOL loaded = slot->model->loadTextureFromDir(this->arcKeys[arcIdx], filename, texIdx, async);
    if (loaded) {
        if (async) {
            slot->loadState = 1;
        } else if (slot->loadState != 1) {
            slot->loadState = 2;
        }
    }
    return loaded;
}

bool C3DGameMap::loadTexture(int slotId, int texIdx, const char *texName, bool async, bool strategy)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot == NULL || slot->model == NULL) {
        return false;
    }

    char path[0x80];
    Archive::GetMapTexturePath(texName, path);

    BOOL loaded = FALSE;
    int fileIdx = 9;
    s32 code;
    if (this->getFileKeys(texName, &fileIdx, &code)) {
        s32 offset;
        size_t size;
        if (Archive::PackHeaderGetOffsetAndSize(this->files[fileIdx].data, code, &offset, &size)) {
            loaded = slot->model->loadTextureFromPath(this->getPkbPath(fileIdx), texIdx, async, offset, size, true, strategy);
        }
    } else {
        loaded = slot->model->loadTextureFromPath(path, texIdx, async, 0, 0, false, 1);
    }

    if (loaded) {
        if (async) {
            slot->loadState = 1;
        } else if (slot->loadState != 1) {
            slot->loadState = 2;
        }
    }
    return loaded;
}

BOOL C3DGameMap::loadMotionFromDir(int slotId, char *motName, BOOL async)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot == NULL || slot->model == NULL) {
        return FALSE;
    }

    char filename[0x80];
    Archive::GetMapMotionPath(motName, filename);
    STD_TSPrintf(filename, "%s.pac_", motName);

    gNsbResourceMan->release(slot->motionPacRes);
    slot->motionPacRes = NULL;

    int arcIdx = (motName[1] == 'r') ? 2 : -1;
    if (arcIdx < 0) {
        OS_Terminate();
    }

    slot->motionPacRes = gNsbResourceMan->getFromDir(this->arcKeys[arcIdx], filename, 15, async);
    if (slot->motionPacRes == NULL) {
        return FALSE;
    }

    if (async) {
        slot->loadState = 1;
    } else if (slot->loadState != 1) {
        slot->loadState = 2;
    }
    return TRUE;
}

BOOL C3DGameMap::loadMotion(int slotId, const char *motName, BOOL async)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot == NULL || slot->model == NULL) {
        return FALSE;
    }

    char path[0x80];
    Archive::GetMapMotionPath(motName, path);

    gNsbResourceMan->release(slot->motionPacRes);
    slot->motionPacRes = NULL;

    int fileIdx = 8;
    s32 code;
    if (this->getFileKeys(motName, &fileIdx, &code)) {
        s32 offset;
        size_t size;
        if (Archive::PackHeaderGetOffsetAndSize(this->files[fileIdx].data, code, &offset, &size)) {
            slot->motionPacRes = gNsbResourceMan->getFromPathEx(this->getPkbPath(fileIdx), 15, async, offset, size, true, 1);
        }
    } else {
        slot->motionPacRes = gNsbResourceMan->getFromPathEx(path, 15, async, 0, 0, false, 1);
    }

    if (slot->motionPacRes == NULL) {
        return FALSE;
    }

    if (async) {
        slot->loadState = 1;
    } else if (slot->loadState != 1) {
        slot->loadState = 2;
    }
    return TRUE;
}

BOOL C3DGameMap::activateSlot(int slotId)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot == NULL) {
        return FALSE;
    }

    slot->flags &= ~2;
    if (slot->loadState == 3) {
        return TRUE;
    }

    if (this->pollSlotLoad(slot) != 0) {
        return FALSE;
    }

    return slot->loadState == 2;
}

void C3DGameMap::unloadSlot(int slotId)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot != NULL) {
        this->releaseSlot(slot);
    }
}

void C3DGameMap::unloadAll(void)
{
    SMapModelSlot *slot = this->getSlot(1);
    if (slot == NULL) {
        return;
    }

    for (int i = 0; i < this->modelCount; i++) {
        if (slot->flags & 1) {
            this->releaseSlot(slot);
        }
        slot++;
    }

    this->collision->release();
}

int C3DGameMap::pollLoad(int slotId)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    return this->pollSlotLoad(slot);
}

int C3DGameMap::pollLoadAll(void)
{
    SMapModelSlot *slot = this->getSlot(1);
    int res = 0;
    if (slot == NULL) {
        return -1;
    }

    for (int i = 0; i < this->modelCount; i++) {
        if (slot->flags & 1) {
            if (slot == NULL) {
                return -1;
            }
            res = this->pollSlotLoad(slot);
            if (res != 0) {
                return res;
            }
        }
        slot++;
    }

    return res;
}

void C3DGameMap::setSlotFlags(int slotId, u32 flags)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot != NULL) {
        slot->flags |= flags;
    }
}

#pragma opt_propagation off
void C3DGameMap::setFieldTransform(int slotId, const VecFx32 *fieldPos, int dir, int unusedSide, const fx32 *scaleX, const fx32 *scaleZ)
{
    VecFx32 worldPos = { 0, 0, 0 };
    VecFx32 rot = { 0, 0, 0 };

    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot == NULL || fieldPos == NULL) {
        return;
    }

    FieldPosToWorldPos(fieldPos, &worldPos, scaleX, scaleZ);
    DirToWorldRotation(dir, &rot);

    MTX_Identity43(&slot->mtx);
    slot->useTransformMtx = 1;

    MtxFx43 tmp;
    if (gGameData.isWirelessMatch && GetUserTeamIdx() != GetTeamByWirelessId(0)) {
        MTX_RotY43(&tmp, FX_SinIdx(0x8000), FX_CosIdx(0x8000));
        MTX_Concat43(&slot->mtx, &tmp, &slot->mtx);
    }

    MTX_Identity43(&tmp);
    tmp._30 = worldPos.x;
    tmp._31 = worldPos.y;
    tmp._32 = worldPos.z;
    MTX_Concat43(&slot->mtx, &tmp, &slot->mtx);

    MTX_RotY43(&tmp, FX_SinIdx((u16)rot.y), FX_CosIdx((u16)rot.y));
    MTX_Concat43(&slot->mtx, &tmp, &slot->mtx);
}
#pragma opt_propagation reset

void C3DGameMap::setTranslation(int slotId, fx32 x, fx32 y, fx32 z)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot != NULL && slot->model != NULL) {
        slot->model->setTranslation(x, y, z);
    }
}

void C3DGameMap::setRotation(int slotId, fx32 x, fx32 y, fx32 z)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot != NULL && slot->model != NULL) {
        slot->model->setRotation(x, y, z);
    }
}

VecFx32 C3DGameMap::getTranslation(int slotId)
{
    VecFx32 ret = { 0, 0, 0 };
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot != NULL && slot->model != NULL) {
        ret = slot->model->getTranslation();
    }
    return ret;
}

VecFx32 C3DGameMap::getRotation(int slotId)
{
    VecFx32 ret = { 0, 0, 0 };
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot != NULL && slot->model != NULL) {
        ret = slot->model->getRotation();
    }
    return ret;
}

void C3DGameMap::setAnimMode(u32 mode)
{
    switch (mode) {
    case 0:
    case 1:
        break;
    case 2:
        if (this->animMode == 0) {
            for (int i = 1; i <= this->modelCount; i++) {
                SMapModelSlot *slot = this->getSlot(i);
                if (slot != NULL) {
                    for (int j = 0; j < 5; j++) {
                        slot->anims[j].frame = 0;
                    }
                }
            }
        }
        break;
    default:
        return;
    }

    this->animMode = mode;
}

int C3DGameMap::findNodeByName(const char *name)
{
    SMapModelSlot *slot = this->getSlot(1);
    if (slot == NULL) {
        return 0;
    }

    for (int i = 0; i < this->modelCount; i++) {
        if (slot->flags & 1) {
            if (strstr(name, slot->name) != NULL) {
                return i + 1;
            }
        }
        slot++;
    }

    return -1;
}

void C3DGameMap::setNodeVisible(int slotId, const char *nodeName, BOOL visible)
{
    SMapModelSlot *slot = this->getSlot(slotId);
    if (slot != NULL) {
        slot->model->setNodeVisible(nodeName, visible);
    }
}

bool C3DGameMap::setupModels(void)
{
    if (!C3DGameBase::setupModels()) {
        return false;
    }

    for (int i = 0; i < this->modelCount; i++) {
        this->models[i].bindTextures(TRUE);
    }

    return true;
}
