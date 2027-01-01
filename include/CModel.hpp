#pragma once

#include <nitro.h>
#include <nnsys.h>

#include "CMotion.hpp"
#include "CModelCfg.hpp"
#include "CNsbPlttHook.hpp"
#include "CNsbResourceMan.hpp"
#include "CTexture.hpp"

class CModel
{
public:
    /* ov16 0x020fa3dc */ virtual bool copy(CModel *); // operator= would be much interesting

    /* ov16 0x020f9cdc */ void reset(void);
    void FUN_ov16_020f9d80(void);
    bool FUN_ov16_020f9ddc(SNsbResource *param1);
    bool FUN_ov16_020f9f7c(int param1, int param2);
    /* ov16 0x020fa154 */ void reload(void);
    bool drawObject();
    bool drawMapObject();
    void FUN_ov16_020fa340(fx32 frame, int idx);
    /* ov16 0x020fa448 */ void setTranslation(VecFx32 *trans);
    /* ov16 0x020fa464 */ void setRotation(VecFx32 *rot);
    /* ov16 0x020fa4a0 */ void setScale(VecFx32 *scale);
    /* ov16 0x020fa538 */ VecFx32 getTranslation(void);
    /* ov16 0x020fa54c */ VecFx32 getRotation(void);
    /* ov16 0x020fa638 */ NNSG3dResMdl *getResMdl(void);
    /* ov16 0x020fa71c */ NNSG3dResTex *getResTex(void);
    /* ov16 0x020fa7f0 */ bool setMotionRes(SNsbResource *res, int idx);
    bool FUN_ov16_020fa838(int param1, int param2);
    bool FUN_ov16_020fa8a0(int param1);
    bool FUN_ov16_020fa8b8(int param1);
    bool FUN_ov16_020fa930(void);
    /* ov16 0x020faa1c */ CMotion *getMotion(u32 idx);
    /* ov16 0x020faac4 */ bool close(void);
    /* ov16 0x020fab94 */ bool setup(void);

    bool drawMap(int slot, fx32 mapScale, bool hasLocalMatrix);
    int testVisibility();
    bool drawPart(bool pushMatrix);
    void bindTextures(bool useOverrides);
    void drawGeometry();
    void drawShadow();

    SNsbResource *modelRes;
    NNSG3dRenderObj *renderObj;
    u8 unkC;
    s8 parentNode;
    GXRgb color;
    CModel *model;
    MtxFx43 *mtx;
    VecFx32 trans;
    VecFx32 rot;
    VecFx32 scale;
    u32 unk3C;
    u16 flags;
    u8 state;
    u8 keepTextureBinding;
    s32 unk44;
    u8 alpha;
    s8 waistDictIdx;
    u8 unk4A;
    u8 materialAlpha;
    CMotion motions[5];
    CTexture textures[5];
    CNsbPlttHook nsbPlttHook;
};

struct CompositeModel {
    CModel body;
    CModel shoes;
    CModel hair;
    CModel face;
    CTexture uniform;
    CMotion motions[2];
    CModelCfg bodyAnimation;
    SNsbResource *bodyResource;
    CModelCfg faceAnimation;
    SNsbResource *faceResource;
    VecFx32 rotation;
    VecFx32 scale;
    VecFx32 translation;
    u32 drawFlags;
    int uniformIndex;

    bool draw();
    void setVisible(bool visible);
};
