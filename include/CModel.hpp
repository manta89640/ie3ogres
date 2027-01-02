#pragma once

#include <nitro.h>
#include <nnsys.h>

#include "CMotion.hpp"
#include "CNsbPlttHook.hpp"
#include "CNsbResourceMan.hpp"
#include "CTexture.hpp"

typedef struct {

} CompositeModel;

class CModel
{
public:
    CModel();
    ~CModel();

    virtual bool copy(CModel *);

    void reset(void);
    void finalize(void);
    bool setModelRes(SNsbResource *res);
    bool loadFromPath(const char *path, BOOL async, s32 offset, size_t size, bool compressed);
    bool loadFromDir(archandle_t arcKey, const char *name, BOOL async);
    bool setupRenderObj(int mdlIdx, int shareTex);
    void reload(void);
    void applyTranslation(void);
    void applyRotation(void);
    void applyScale(void);
    BOOL draw(void);
    bool updateAnimations(void);
    void setMotionFrame(fx32 frame, u32 idx);
    void setTranslation(VecFx32 *trans);
    void setRotation(VecFx32 *rot);
    void setScale(VecFx32 *scale);
    void setTranslation(fx32 x, fx32 y, fx32 z);
    void setRotation(fx32 x, fx32 y, fx32 z);
    void setScale(fx32 x, fx32 y, fx32 z);
    VecFx32 getTranslation(void);
    VecFx32 getRotation(void);
    BOOL loadTextureFromDir(archandle_t arcKey, const char *name, int texIdx, bool async);
    BOOL loadTextureFromPath(const char *path, int texIdx, bool async, s32 offset, size_t size, bool compressed, u8 strategy);
    bool releaseTexture(int texIdx);
    bool setupTexture(int texIdx, BOOL forceReload);
    NNSG3dResMdl *getResMdl(void);
    void setFlags(u16 flags);
    NNSG3dResTex *getResTex(void);
    bool setMotionRes(SNsbResource *res, int idx);
    bool loadMotion(int idx, u32 anmIdx);
    bool releaseMotion(int idx);
    bool attachMotion(int idx);
    void releaseAllMotions(void);
    BOOL isRenderObjReady(void);
    int tryFinalize(void);
    CMotion *getMotion(u32 idx);
    CTexture *getTexture(u32 idx);
    bool close(void);
    void setNodeVisible(const char *nodeName, BOOL visible);
    bool setup(void);
    void setRenderLayer(u8 layer);
    void bindTextures(BOOL bind);
    void setManualTextureBind(BOOL enable);

    SNsbResource *modelRes;
    NNSG3dRenderObj *renderObj;
    u8 mdlIdx;
    s8 nodeDictIdx;
    GXRgb color;
    CModel *model;
    MtxFx43 *mtx;
    VecFx32 trans;
    VecFx32 rot;
    VecFx32 scale;
    u32 hiddenNodeMask;
    u16 flags;
    u8 state;
    u8 manualTextureBind;
    s32 renderParam;
    u8 polygonId;
    s8 waistDictIdx;
    u8 renderLayer;
    u8 alpha;
    CMotion motions[5];
    CTexture textures[5];
    CNsbPlttHook nsbPlttHook;
};
