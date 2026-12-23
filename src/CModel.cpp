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
