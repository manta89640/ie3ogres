// clang-format off
#include <nitro.h>
#include "Daybreak.hpp"
#include <string.h>
// clang-format on

namespace Daybreak {

enum Layer { Reflections, VerticalSign, HorizontalSign };

static u32 texCoord(int s, int t)
{
    return (u16)s | ((u32)t << 16);
}

struct RainBand {
    int count;
    int speed;
    int length;
    int opacity;
    int width;
};

static void drawBand(const RainBand &band, unsigned depth, u32 frame, int alpha)
{
    int opacity = (band.opacity * alpha + 15) / 31;
    if (!opacity) return;
    NNS_G3dGePolygonAttr(GX_LIGHTMASK_NONE, GX_POLYGONMODE_MODULATE, GX_CULL_NONE,
                         56 + depth, opacity, GX_POLYGON_ATTR_MISC_NONE);
    NNS_G3dGeBegin(GX_BEGIN_TRIANGLES);
    for (int i = 0; i < band.count; ++i) {
        // Each drop gets a new entry point after it clears the bottom edge.
        u32 seed = (i + depth * 71 + 1) * 2654435769u;
        u32 travel = frame * (band.speed + (seed >> 30)) + (seed >> 8);
        int y = (int)(travel & 255) - 24;
        if (y < 0 || y > 215) continue;
        u32 pass = (travel >> 8) * 1664525u + seed;
        pass ^= pass >> 16;
        pass *= 2246822519u;
        int slope = 5 + ((pass >> 8) & 3);
        int x = (int)((pass >> 16) * 368 >> 16) - 104 + ((y * slope) >> 4);
        if (x < 0 || x > 268) continue;
        int length = band.length + ((pass >> 12) & 3);
        int headX = (x - 128) * 32;
        int headY = (96 - y) * 128 / 3;
        int tailX = headX - length * slope * 2;
        int tailY = headY + length * 128 / 3;
        NNS_G3dGeColor(GX_RGB(12, 11, 19));
        NNS_G3dGeVtx(tailX, tailY, -FX16_ONE / 2);
        NNS_G3dGeColor(GX_RGB(25, 26, 31));
        NNS_G3dGeVtxXY(headX - band.width, headY);
        NNS_G3dGeVtxXY(headX + band.width, headY);
    }
    NNS_G3dGeEnd();
}

void drawRain(u32 frame, int alpha, bool match)
{
    static const RainBand cutscene[] = {
        {64, 9, 5, 7, 18},
        {50, 14, 9, 10, 21},
        {28, 20, 14, 13, 24}
    };
    static const RainBand overhead[] = {
        {44, 7, 3, 7, 18},
        {34, 11, 5, 9, 20},
        {18, 15, 8, 11, 22}
    };
    const RainBand *bands = match ? overhead : cutscene;
    NNS_G3dGeMtxMode(GX_MTXMODE_PROJECTION);
    NNS_G3dGePushMtx();
    NNS_G3dGeIdentity();
    NNS_G3dGeMtxMode(GX_MTXMODE_POSITION_VECTOR);
    NNS_G3dGePushMtx();
    NNS_G3dGeIdentity();
    NNS_G3dGeTexImageParam(GX_TEXFMT_NONE, GX_TEXGEN_NONE, GX_TEXSIZE_S8, GX_TEXSIZE_T8,
                           GX_TEXREPEAT_NONE, GX_TEXFLIP_NONE, GX_TEXPLTTCOLOR0_USE, 0);
    for (unsigned i = 0; i < 3; ++i) drawBand(bands[i], i, frame, alpha);
    NNS_G3dGePopMtx(1);
    NNS_G3dGeMtxMode(GX_MTXMODE_PROJECTION);
    NNS_G3dGePopMtx(1);
    NNS_G3dGeMtxMode(GX_MTXMODE_POSITION_VECTOR);
}

static u32 rippleCoord(u32 frame, unsigned quad, unsigned corner)
{
    u16 phase = frame * 1536 + quad * 23713;
    u16 swell = frame * 704 + quad * 9059;
    int s = (corner == 1 || corner == 2) ? 32 * 16 : 0;
    if (corner < 2) {
        s += FX_SinIdx(phase) >> 7;
        return texCoord(s, 31 * 16 + (FX_CosIdx(swell) >> 9));
    }
    s += FX_SinIdx(swell) >> 8;
    return texCoord(s, 12 + (FX_CosIdx(phase) >> 9));
}

static int signBrightness(Layer layer, u32 frame)
{
    unsigned phase = layer == VerticalSign ? frame % 173 : (frame + 61) % 211;
    if (phase < 2) return 26;
    if (phase == 5) return 28;
    if (phase == 97) return 29;
    return 31;
}

static void animateShape(NNSG3dResShpData *shape, Layer layer, u32 frame)
{
    u32 *words = static_cast<u32 *>(const_cast<void *>(NNS_G3dGetShpDLPtr(shape)));
    u32 *end = words + shape->sizeDL / sizeof(u32);
    unsigned vertex = 0;
    int brightness = signBrightness(layer, frame);
    u32 *p = words;
    while (p < end) {
        u32 commands = *p++;
        for (int shift = 0; shift < 32; shift += 8) {
            switch ((commands >> shift) & 255) {
            case G3OP_NOP:
            case G3OP_END:
                break;
            case G3OP_COLOR:
                if (layer == VerticalSign || layer == HorizontalSign) {
                    int value = brightness;
                    if (layer == HorizontalSign && (vertex & 3) == 0) value -= 5;
                    *p = GX_RGB(value, value, value);
                }
                ++p;
                break;
            case G3OP_TEXCOORD:
                if (layer == Reflections) *p = rippleCoord(frame, vertex / 4, vertex & 3);
                ++vertex;
                ++p;
                break;
            case G3OP_VTX_16:
                p += 2;
                break;
            case G3OP_BEGIN:
            case G3OP_VTX_XY:
            case G3OP_VTX_XZ:
            case G3OP_VTX_YZ:
                ++p;
                break;
            default:
                return;
            }
        }
    }
    DC_FlushRange(words, shape->sizeDL);
}

bool isOverhead(NNSG3dResMdl *model)
{
    if (!model) return false;
    const NNSG3dResName *root = NNS_G3dGetNodeNameByIdx(&model->nodeInfo, 0);
    return root && memcmp(root->name, "mf99g14", sizeof("mf99g14")) == 0;
}

bool animate(NNSG3dResMdl *model, u32 frame)
{
    if (!model) return false;
    const NNSG3dResName *root = NNS_G3dGetNodeNameByIdx(&model->nodeInfo, 0);
    if (!root || memcmp(root->name, "mv99g14", sizeof("mv99g14")) != 0) return false;

    static const NNSG3dResName names[] = {{"reflection"}, {"birth"}, {"dawn"}};
    NNSG3dResShp *shapes = NNS_G3dGetShp(model);
    for (int i = Reflections; i <= HorizontalSign; ++i) {
        int index = NNS_G3dGetShpIdxByName(shapes, &names[i]);
        if (index >= 0) animateShape(NNS_G3dGetShpDataByIdx(shapes, index), (Layer)i, frame);
    }
    return true;
}

}
