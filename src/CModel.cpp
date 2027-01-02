// clang-format off
#include "CModel.hpp"
#include "Daybreak.hpp"

#include <string.h>

#include "RenderStats.hpp"
// clang-format on

struct MapBounds {
    MtxFx43 camera;
    MtxFx44 projection;
    VecFx32 translation;
    VecFx32 rotation;
    VecFx32 scale;
    fx32 mapScale;
    NNSG3dResMdlInfo info;
};

struct MapVisibility {
    MapBounds bounds;
    bool valid;
    bool visible;
};

static MapVisibility sMapVisibility[8];

bool CModel::drawMapObject()
{
    if (!drawObject()) return false;
    if (Daybreak::isOverhead(renderObj->resMdl)) Daybreak::drawRain(gRenderStats.frames, materialAlpha, true);
    return true;
}

bool CModel::drawMap(int slot, fx32 mapScale, bool hasLocalMatrix)
{
    if (!renderObj) return false;
    bool visible;
    if (!hasLocalMatrix && (flags & 0x60) == 0x20 && slot >= 1 && slot <= 8) {
        NNSG3dResMdl *resource = getResMdl();
        if (!resource) return false;
        MapVisibility &cache = sMapVisibility[slot - 1];
        MapBounds bounds = {
            *NNS_G3dGlbGetCameraMtx(), *NNS_G3dGlbGetProjectionMtx(),
            trans, rot, scale, mapScale, resource->info
        };
        if (cache.valid && memcmp(&bounds, &cache.bounds, sizeof(bounds)) == 0) {
            ++gRenderStats.mapCacheHits;
            visible = cache.visible;
        } else {
            int result = testVisibility();
            visible = result != 0;
            cache.valid = result >= 0;
            cache.bounds = bounds;
            cache.visible = visible;
            ++gRenderStats.mapTests;
        }
    } else {
        visible = testVisibility() != 0;
    }
    if (!visible) return false;
    bool daybreak = Daybreak::animate(renderObj->resMdl, gRenderStats.frames);
    drawGeometry();
    drawShadow();
    if (daybreak) Daybreak::drawRain(gRenderStats.frames, materialAlpha, false);
    return true;
}

extern "C" void buildRotationMatrixXYZ(MtxFx43 *matrix, fx32 x, fx32 y, fx32 z);
extern "C" void setupModelCallbacks(NNSG3dRS *state);
extern "C" void drawWithinGeometryBudget(NNSG3dRenderObj *object);

typedef char CompositeLayoutCheck[sizeof(CompositeModel) == 0x9a4 ? 1 : -1];

struct JointSelection {
    CModel *part;
    u32 nodes;

    void include(int node)
    {
        if (node >= 0 && node < 32) nodes |= 1u << node;
    }
};

static JointSelection sPlayerJoints;

bool CompositeModel::draw()
{
    if (!(drawFlags & 0x100)) return false;

    MtxFx43 root;
    buildRotationMatrixXYZ(&root, rotation.x, rotation.y, rotation.z);
    CModel *parts[] = { &body, &shoes, &hair, &face };
    bool drawn = false;
    JointSelection previous = sPlayerJoints;
    NNS_G3dGePushMtx();
    for (int i = 0; i < 4; ++i) {
        CModel *part = parts[i];
        if (!part->renderObj) continue;
        sPlayerJoints.part = part;
        sPlayerJoints.nodes = 0;
        if (part->flags & 2) {
            sPlayerJoints.include(part->waistDictIdx);
            for (int j = 0; j < 4; ++j) {
                if (parts[j]->model == part) sPlayerJoints.include(parts[j]->parentNode);
            }
        }
        CModel *parent = part->model;
        if (!parent || !(parent->flags & 2) || !parent->mtx) {
            NNS_G3dGeIdentity();
            NNS_G3dGlbFlushVP();
            NNS_G3dGeTranslateVec(&translation);
            NNS_G3dGeMultMtx43(&root);
            NNS_G3dGeScaleVec(&scale);
        }
        if (part->drawPart(true)) drawn = true;
    }
    NNS_G3dGePopMtx(1);
    sPlayerJoints = previous;
    return drawn;
}

extern "C" void captureModelJoint(NNSG3dRS *state)
{
    NNSG3dRenderObj *object = NNS_G3dRSGetRenderObj(state);
    if (!object) return;
    CModel *part = static_cast<CModel *>(object->ptrUser);
    if (!part || !(part->flags & 6)) {
        NNS_G3dRSResetCallBack(state, NNS_G3D_SBC_NODEDESC);
        return;
    }
    int node = NNS_G3dRSGetCurrentNodeDescID(state);
    if (node < 0) return;
    if (part->flags & 2) {
        if (part == sPlayerJoints.part && node < 32 && !(sPlayerJoints.nodes & (1u << node))) return;
        NNS_G3dGetCurrentMtx(&part->mtx[node], NULL);
    } else if (node == part->waistDictIdx) {
        NNS_G3dGetCurrentMtx(part->mtx, NULL);
    }
}

void CModel::drawGeometry()
{
    NNSG3dResMdl *resource = getResMdl();
    NNSG3dResMat *materials = NNS_G3dGetMat(resource);
    for (int i = 0; i < resource->info.numMat; ++i) {
        NNSG3dResMatData *material = NNS_G3dGetMatDataByIdx(materials, i);
        material->diffAmb = (material->diffAmb & ~0x7fffU) | color;
        material->polyAttr = (material->polyAttr & ~0x1f0000U) | (materialAlpha << 16);
    }
    if (!keepTextureBinding) bindTextures(true);
    NNS_G3dRenderObjSetInitFunc(renderObj, setupModelCallbacks);
    drawWithinGeometryBudget(renderObj);
    NNS_G3dRenderObjResetCallBack(renderObj);
}
