// clang-format off
#include <nitro.h>
#include "Daybreak.hpp"
#include <string.h>
// clang-format on

namespace Daybreak {

enum Layer { Rain, Reflections, VerticalSign, HorizontalSign };

static u32 texCoord(int s, int t)
{
    return (u16)s | ((u32)t << 16);
}

// The stadium builder emits quads in bottom-left, bottom-right, top-right, top-left order.
static u32 rainCoord(u32 frame, unsigned corner)
{
    int drift = (frame * 3) & (128 * 16 - 1);
    int fall = (frame * 23) & (32 * 16 - 1);
    int s = (corner == 1 || corner == 2) ? 2 * 128 * 16 : 0;
    int t = corner < 2 ? 5 * 32 * 16 : 0;
    return texCoord(s - drift, t - fall);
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
                if (layer == Rain) *p = rainCoord(frame, vertex & 3);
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

void animate(NNSG3dResMdl *model, u32 frame)
{
    if (!model) return;
    const NNSG3dResName *root = NNS_G3dGetNodeNameByIdx(&model->nodeInfo, 0);
    if (!root || memcmp(root->name, "mv99g14", sizeof("mv99g14")) != 0) return;

    static const NNSG3dResName names[] = {{"rain"}, {"reflection"}, {"birth"}, {"dawn"}};
    NNSG3dResShp *shapes = NNS_G3dGetShp(model);
    for (int i = Rain; i <= HorizontalSign; ++i) {
        int index = NNS_G3dGetShpIdxByName(shapes, &names[i]);
        if (index >= 0) animateShape(NNS_G3dGetShpDataByIdx(shapes, index), (Layer)i, frame);
    }
}

}
