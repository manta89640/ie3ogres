#pragma once

// clang-format off
#include <nitro.h>

#include "C3DGameBase.hpp"
#include "CModel.hpp"
#include "CNsbResourceMan.hpp"
#include "filesystem.hpp"
// clang-format on

struct SMapAnimTrack {
    fx32 frame;
    fx32 frameCount;
};

struct SMapModelSlot {
    void init(CModel *model);
    void updateAnims(s32 delta);

    char name[0x20];
    u32 flags;
    u8 loadState;
    u8 padState[2];
    u8 useTransformMtx;
    u8 compactTexPending;
    u8 padCompact[3];
    MtxFx43 mtx;
    CModel *model;
    SNsbResource *motionPacRes;
    SMapAnimTrack anims[5];
};

class CMapCollision
{
public:
    CMapCollision();
    ~CMapCollision();

    void release(void);

    u32 mapId;
    void *bcdData;
    void *triTable;
    void *gridData;
};

void FieldPosToWorldPos(const VecFx32 *fieldPos, VecFx32 *outWorldPos, const fx32 *scaleX, const fx32 *scaleZ);
void DirToWorldRotation(int dir, VecFx32 *outRot);

class C3DGameMap : public C3DGameBase
{
public:
    C3DGameMap();

    virtual const char *getPkhPath(int type);
    virtual const char *getPkbPath(int type);
    virtual bool getFileKeys(const char *path, int *outIdx, s32 *outCode);
    virtual bool setupModels(void);
    virtual ~C3DGameMap();

    SMapModelSlot *getSlot(int slotId);
    BOOL setupSlot(SMapModelSlot *slot);
    int pollSlotLoad(SMapModelSlot *slot);
    BOOL releaseSlot(SMapModelSlot *slot);
    int allocSlot(SMapModelSlot **outSlot);
    bool init(int maxSlots);
    void finalize(void);
    void update(u32 delta);
    void render(void);
    BOOL openArchive(int arcIdx, BOOL defer);
    BOOL isArchiveLoading(int arcIdx);
    void closeArchive(int arcIdx);
    int loadModelFromDir(const char *mapName);
    int loadModel(const char *mapName, BOOL async);
    bool loadTextureFromDir(int slotId, int texIdx, const char *texName, bool async);
    bool loadTexture(int slotId, int texIdx, const char *texName, bool async, bool strategy);
    BOOL loadMotionFromDir(int slotId, char *motName, BOOL async);
    BOOL loadMotion(int slotId, const char *motName, BOOL async);
    BOOL activateSlot(int slotId);
    void unloadSlot(int slotId);
    void unloadAll(void);
    int pollLoad(int slotId);
    int pollLoadAll(void);
    void setSlotFlags(int slotId, u32 flags);
    void setFieldTransform(int slotId, const VecFx32 *fieldPos, int dir, int unusedSide, const fx32 *scaleX, const fx32 *scaleZ);
    void setTranslation(int slotId, fx32 x, fx32 y, fx32 z);
    void setRotation(int slotId, fx32 x, fx32 y, fx32 z);
    VecFx32 getTranslation(int slotId);
    VecFx32 getRotation(int slotId);
    void setAnimMode(u32 mode);
    int findNodeByName(const char *name);
    void setNodeVisible(int slotId, const char *nodeName, BOOL visible);

    CMapCollision *collision;
    SMapModelSlot *slots;
    u32 animMode;
    archandle_t arcKeys[6];
};

extern C3DGameMap *g3DGameMap;
