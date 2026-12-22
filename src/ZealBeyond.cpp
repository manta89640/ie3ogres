// clang-format off
#include "ZealBeyond.hpp"
#include "CAllocator.hpp"
#include "C3DGameChar.hpp"
#include "C3DVramMan.hpp"
#include <nnsys.h>
#include <string.h>
// clang-format on

namespace ZealBeyond
{

static GXRgb pearlShade(int u, int v, int width, int height)
{
    int x = (u * 32 / width) & 31;
    int y = v * 16 / height;
    int edge = x > 16 ? x - 16 : 16 - x;
    if (y > 13) return GX_RGB(31, 19, 22);
    if (edge > 13) return GX_RGB(31, 25, 27);
    if (y > 10) return GX_RGB(24, 23, 28);
    if (edge > 8) return GX_RGB(27, 28, 31);
    return GX_RGB(31, 31, 31);
}

static void shadeShape(NNSG3dResShpData *shape)
{
    u32 *words = static_cast<u32 *>(const_cast<void *>(NNS_G3dGetShpDLPtr(shape)));
    u32 *end = words + shape->sizeDL / sizeof(u32);
    int width = 16, height = 16;
    // TexCoord and Color are both single-word GX attributes. Keep the original skinned strips.
    for (int pass = 0; pass < 2; ++pass) {
        u32 *p = words;
        while (p < end) {
            u32 &commands = *p++;
            for (int shift = 0; shift < 32; shift += 8) {
                switch ((commands >> shift) & 255) {
                case G3OP_NOP:
                case G3OP_END:
                    break;
                case G3OP_TEXCOORD: {
                    int u = (s16)*p;
                    int v = (s16)(*p >> 16);
                    if (!pass) {
                        if (u > width) width = u;
                        if (v > height) height = v;
                    } else {
                        commands ^= (u32)(G3OP_TEXCOORD ^ G3OP_COLOR) << shift;
                        *p = pearlShade(u, v, width, height);
                    }
                    ++p;
                    break;
                }
                case G3OP_MTX_SCALE: p += 3; break;
                case G3OP_VTX_16: p += 2; break;
                case G3OP_MTX_RESTORE:
                case G3OP_BEGIN:
                case G3OP_NORMAL:
                case G3OP_VTX_10:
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
    }
    shape->flag = (shape->flag & ~NNS_G3D_SHPFLAG_USE_TEXCOORD) | NNS_G3D_SHPFLAG_USE_COLOR;
}

static void applyZealBody(NNSG3dResFileHeader *file)
{
    NNSG3dResMdl *model = NNS_G3dGetMdlByIdx(NNS_G3dGetMdlSet(file), 0);
    NNSG3dResMat *materials = NNS_G3dGetMat(model);
    NNSG3dResShp *shapes = NNS_G3dGetShp(model);
    for (int i = 0; i < shapes->dict.numEntry; ++i) shadeShape(NNS_G3dGetShpDataByIdx(shapes, i));
    // Keep the player's skinned geometry but skip the kit and number texture bindings.
    u8 *base = reinterpret_cast<u8 *>(materials);
    if (materials->ofsDictTexToMatList)
        reinterpret_cast<NNSG3dResDict *>(base + materials->ofsDictTexToMatList)->numEntry = 0;
    if (materials->ofsDictPlttToMatList)
        reinterpret_cast<NNSG3dResDict *>(base + materials->ofsDictPlttToMatList)->numEntry = 0;
    for (int i = 0; i < materials->dict.numEntry; ++i) {
        NNSG3dResMatData *mat = NNS_G3dGetMatDataByIdx(materials, i);
        mat->texImageParam = 0;
        mat->diffAmb = GX_RGB(31, 31, 31) | 0x8000;
    }
}

struct EyeWindow {
    u16 faceNo;
    u8 left, top, right, bottom;
};

// Thin eyes, heavy eyebrows and split UV islands need tighter bounds. Both forms use one caster.
static const EyeWindow *casterEyes;

void selectCasterFace(u16 faceNo)
{
    static const EyeWindow windows[] = {
        {28, 9, 23, 22, 34}, {28, 41, 23, 54, 34}, {69, 24, 18, 28, 23},
        {103, 7, 22, 11, 24}, {146, 8, 34, 13, 38}, {244, 12, 21, 24, 27}, {244, 40, 21, 52, 27},
        {272, 5, 22, 14, 27}, {362, 9, 24, 14, 30}, {402, 7, 24, 13, 30},
        {405, 11, 24, 21, 31}, {412, 7, 27, 15, 36}, {527, 15, 22, 20, 27}, {527, 43, 22, 48, 27},
        {632, 16, 23, 22, 29}, {632, 41, 23, 47, 29}, {667, 15, 22, 20, 27}, {667, 43, 22, 48, 27},
        {696, 9, 27, 15, 33}, {721, 10, 24, 15, 30}, {736, 5, 21, 16, 25},
        {824, 8, 24, 14, 31}, {867, 5, 30, 16, 36}, {900, 10, 26, 16, 32},
        {923, 7, 31, 18, 36}, {946, 7, 28, 14, 36}, {996, 6, 28, 13, 36},
        {1021, 6, 30, 14, 36}, {1058, 6, 26, 16, 35}, {1069, 5, 21, 15, 27},
        {1154, 6, 31, 14, 37}, {2183, 13, 5, 23, 15}, {2202, 6, 18, 15, 31},
        {2245, 8, 25, 16, 31}, {2369, 16, 22, 26, 26}, {2369, 37, 20, 46, 27},
        {2405, 15, 24, 24, 31}, {2413, 47, 34, 59, 41}, {2442, 4, 34, 20, 39},
        {2566, 11, 21, 22, 26}, {2566, 35, 21, 42, 26}, {2623, 7, 25, 21, 30},
        {2663, 4, 20, 12, 25}, {2683, 5, 20, 13, 27}, {2735, 15, 17, 23, 21}, {2735, 41, 17, 49, 21},
        {2750, 4, 13, 11, 19}, {2759, 10, 30, 24, 37}, {2764, 6, 32, 18, 40},
        {2815, 7, 18, 22, 30}, {2819, 4, 3, 20, 11}, {2820, 7, 20, 25, 32},
        {2871, 6, 13, 18, 21}, {2872, 6, 10, 17, 17}, {2874, 4, 13, 14, 21},
        {2876, 6, 13, 18, 21}, {2877, 6, 10, 17, 17}, {2903, 4, 13, 14, 21},
        {2905, 6, 13, 18, 21}, {2906, 6, 10, 17, 17}, {2911, 4, 20, 16, 25},
        {3154, 9, 16, 20, 24}, {3204, 3, 2, 14, 8}, {3285, 6, 22, 19, 31},
        {3340, 10, 15, 22, 27}, {3606, 37, 15, 49, 22}, {3622, 5, 15, 18, 21},
        {3641, 9, 39, 23, 51}, {3687, 6, 17, 19, 32}, {3761, 6, 21, 20, 31},
        {3769, 6, 8, 14, 19}, {3794, 18, 8, 25, 16}, {3830, 9, 4, 21, 13},
        {3834, 16, 17, 22, 26}, {3834, 38, 16, 47, 24}, {3852, 7, 15, 23, 24},
        {3852, 41, 15, 58, 24}, {3863, 10, 14, 21, 20}, {3882, 17, 22, 26, 28},
        {0, 0, 0, 0, 0}
    };
    static const u16 separateOrHiddenEyes[] = {
        4, 55, 121, 2191, 2288, 2316, 2325, 2402, 2424, 2481, 2582, 2656, 2791, 2792,
        2845, 2868, 2870, 2873, 2875, 2878, 2904, 2907, 2915, 3049, 3083, 3108, 3132, 3141,
        3152, 3161, 3212, 3268, 3290, 3292, 3424, 3430, 3615, 3640, 3708, 3736, 3809, 3820,
        3829, 3851, 3853, 3870, 3877, 3887, 3894, 3915
    };
    casterEyes = NULL;
    for (const EyeWindow *window = windows; window->faceNo; ++window) {
        if (window->faceNo == faceNo) {
            casterEyes = window;
            return;
        }
    }
    for (int i = 0; i < sizeof(separateOrHiddenEyes) / sizeof(u16); ++i) {
        if (separateOrHiddenEyes[i] == faceNo) {
            casterEyes = &windows[sizeof(windows) / sizeof(EyeWindow) - 1];
            return;
        }
    }
}

struct EyeBand {
    int row;
    int score;
};

static int eyeInk(const u8 *row, int step, int ink)
{
    int count = 0;
    int colors = 0;
    int bridge = 0;
    for (int x = 0; x < 5; ++x) {
        if ((row[x * step] & 8) == ink) ++bridge;
    }
    int tones = 2;
    for (int x = 7; x < 20; ++x) {
        int pixel = row[x * step];
        if ((pixel & 8) != ink) continue;
        ++count;
        int bit = 1 << (pixel & 7);
        if (!(colors & bit)) ++tones;
        colors |= bit;
    }
    return (bridge >= 3 ? count / 4 : count) * tones;
}

static EyeBand strongestBand(const int *rows)
{
    EyeBand best = {0, 0};
    for (int y = 8; y <= 39; ++y) {
        int sum = rows[y-2] + rows[y-1] + rows[y] + rows[y+1] + rows[y+2];
        int score = sum * (y > 31 ? 48-y : 17);
        if (score > best.score) {
            best.score = score;
            best.row = y;
        }
    }
    return best;
}

static int eyeRow(const u8 *pixels, int width, int ink, int &sides)
{
    int half[42], right[42], both[42];
    for (int y = 6; y < 42; ++y) {
        const u8 *row = pixels + y * width;
        half[y] = eyeInk(row, 1, ink);
        if (width == 64) {
            right[y] = eyeInk(row + 32, 1, ink);
            int left = eyeInk(row + 31, -1, ink);
            both[y] = left < right[y] ? left : right[y];
        }
    }
    sides = 1;
    EyeBand mirrored = strongestBand(half);
    if (width == 32) return mirrored.row;
    EyeBand pair = strongestBand(both);
    EyeBand single = strongestBand(right);
    if (20 * pair.score < 7 * mirrored.score && 20 * single.score < 11 * mirrored.score) return mirrored.row;
    sides = 2;
    return pair.row;
}

static GXRgb bleach(GXRgb color)
{
    int r = color & 31;
    int g = (color >> 5) & 31;
    int b = (color >> 10) & 31;
    int base = 20 + (r + g + b) / 22;
    return GX_RGB(base + r * (31 - base) / 31, base + g * (31 - base) / 31, base + b * (31 - base) / 31);
}

static void pearlFace(GXRgb *palette, int inkBase)
{
    static const GXRgb pearl[] = {
        GX_RGB(17, 13, 19), GX_RGB(22, 18, 23), GX_RGB(26, 21, 26), GX_RGB(30, 24, 26),
        GX_RGB(31, 27, 28), GX_RGB(30, 29, 31), GX_RGB(31, 30, 31), GX_RGB(31, 31, 31)
    };
    for (int i = 0; i < 8; ++i) {
        GXRgb ink = palette[inkBase + i];
        int value = (ink & 31) + ((ink >> 5) & 31) + ((ink >> 10) & 31);
        int shade = 6 + value / 3;
        palette[inkBase + i] = shade > 27 ? pearl[5] : GX_RGB(shade, shade - 2, shade + 3);
    }
    MI_CpuCopy8(pearl, palette + (8 - inkBase), sizeof(pearl));
}

static void applyHair(NNSG3dResTex *tex)
{
    if (!tex) return;
    GXRgb *palette = static_cast<GXRgb *>(const_cast<void *>(NNS_G3dGetPlttData(tex)));
    for (int i = 0; i < tex->plttInfo.sizePltt * 4; ++i) palette[i] = bleach(palette[i]);
}

static void tintEyes(u8 *pixels, int width, int ink, GXRgb *palette, bool transformed)
{
    static const GXRgb crimson[] = {
        GX_RGB(9, 0, 3), GX_RGB(17, 0, 4), GX_RGB(23, 0, 3), GX_RGB(30, 0, 3),
        GX_RGB(31, 4, 4), GX_RGB(31, 9, 7), GX_RGB(31, 17, 12), GX_RGB(31, 27, 24)
    };
    static const GXRgb obsidian[] = {
        GX_RGB(0, 0, 1), GX_RGB(1, 0, 2), GX_RGB(3, 2, 5), GX_RGB(5, 4, 8),
        GX_RGB(8, 7, 11), GX_RGB(12, 11, 15), GX_RGB(19, 18, 22), GX_RGB(30, 29, 31)
    };
    if (casterEyes && !casterEyes->faceNo) return;
    for (int i = 0; i < 8; ++i) {
        GXRgb color = palette[ink + i];
        int value = (color & 31) + ((color >> 5) & 31) + ((color >> 10) & 31);
        palette[64 + i] = transformed ? crimson[value / 12] : color;
        palette[80 + i] = bleach(color);
        palette[96 + i] = transformed ? crimson[value / 12] : color;
        palette[104 + i] = (transformed ? obsidian : crimson)[value / 12];
    }
    if (casterEyes) {
        for (const EyeWindow *w = casterEyes; w->faceNo == casterEyes->faceNo; ++w) {
            int top = transformed && w->top > 9 ? w->top - 9 : w->top;
            for (int y = top; y <= w->bottom; ++y) {
                for (int x = w->left; x <= w->right && x < width; ++x) {
                    u8 &pixel = pixels[y * width + x];
                    if ((pixel & 8) == ink) pixel += (y < w->top ? 80 : 64) - ink;
                }
            }
        }
        return;
    }
    int sides;
    int row = eyeRow(pixels, width, ink, sides);
    if (!row) return;
    // Follow the contiguous eye ink on each scanline, leaving separated eyebrows intact.
    for (int side = 0; side < sides; ++side) {
        for (int y = row > 10 ? row - 10 : 0; y <= row + 6; ++y) {
            int origin = y * width + (sides == 1 ? 0 : 32 - side);
            int step = side ? -1 : 1;
            int x = 5;
            while (x < 23) {
                if ((pixels[origin + step*x] & 8) != ink) {
                    ++x;
                    continue;
                }
                int first = x;
                while (x < 23 && (pixels[origin + step*x] & 8) == ink) ++x;
                int middle = (first + x) / 2;
                int minWidth = (y < row - 3 || y > row + 4) ? 7 : 4;
                if (y >= row - 1 && y <= row + 2) minWidth = 2;
                bool eye = middle >= 8 && middle <= 19 && y >= row - 5 && x - first >= minWidth;
                if (eye || (transformed && y < row - 2)) {
                    for (int i = first; i < x; ++i) pixels[origin + step*i] += (eye ? 64 : 80) - ink;
                }
            }
        }
    }
}

static void fadeEyes(SNsbResource *face, int step)
{
    NNSG3dResTex *tex = NNS_G3dGetTex(static_cast<NNSG3dResFileHeader *>(face->data));
    if (!tex || tex->plttInfo.sizePltt < 64 || !(tex->plttInfo.flag & NNS_G3D_RESPLTT_LOADED)) return;
    GXRgb *palette = static_cast<GXRgb *>(const_cast<void *>(NNS_G3dGetPlttData(tex)));
    GXRgb colors[8];
    bool changed = false;
    for (int i = 0; i < 8; ++i) {
        int color = 0;
        for (int shift = 0; shift <= 10; shift += 5) {
            int from = (palette[96 + i] >> shift) & 31;
            int to = (palette[104 + i] >> shift) & 31;
            color |= ((from * (32 - step) + to * step + 16) >> 5) << shift;
        }
        colors[i] = color;
        if (color != palette[64 + i]) changed = true;
    }
    if (!changed) return;
    u32 addr = NNS_GfdGetPlttKeyAddr(tex->plttInfo.vramKey) + 64 * sizeof(GXRgb);
    MI_CpuCopy8(colors, palette + 64, sizeof(colors));
    g3DVramMan->queuePlttUpload(addr, sizeof(colors), palette + 64, 0, NULL);
}

void updateAppearance()
{
    const int whiteFrame = 119;
    if (!g3DGameChar->chars) return;
    for (int i = 0; i < g3DGameChar->charCount; ++i) {
        const CharacterModel &actor = g3DGameChar->chars[i];
        if (actor.appearance != AWAKENING && actor.appearance != BEYOND) continue;
        if (!(actor.flags & 1) || actor.loadState != 3 || !actor.instance) continue;
        CompositeModel &model = *actor.instance;
        const CMotion &motion = model.body.motions[0];
        if (!motion.isAttached || !motion.anmObj) continue;
        int frame = motion.anmObj->frame >> FX32_SHIFT;
        if (actor.appearance == BEYOND) {
            int halfFrame = motion.anmObj->frame >> (FX32_SHIFT - 1);
            int alpha = halfFrame - 2 * (whiteFrame - 16);
            if (alpha < 1) alpha = 1;
            if (alpha > 31) alpha = 31;
            model.body.materialAlpha = model.shoes.materialAlpha = alpha;
            model.hair.materialAlpha = model.face.materialAlpha = alpha;
        }
        SNsbResource *face = model.face.modelRes;
        if (!face || !(face->flags & (RED_EYES | WHITE_FACE)) || !face->inUse) continue;
        int step = actor.appearance == AWAKENING ? frame - 24 : (frame - whiteFrame) * 2;
        if (step > 0) fadeEyes(face, step < 32 ? step : 32);
    }
}

static void applyFace(SNsbResource *res, NNSG3dResFileHeader *file)
{
    NNSG3dResTex *tex = NNS_G3dGetTex(file);
    if (!tex || !tex->dict.numEntry || tex->plttInfo.sizePltt < 4) return;
    u32 image = NNS_G3dGetTexDataByIdx(tex, 0)->texImageParam;
    int format = (image >> NNS_G3D_TEXIMAGE_PARAM_TEXFMT_SHIFT) & 7;
    if (format != GX_TEXFMT_PLTT16 && format != GX_TEXFMT_PLTT256) return;
    int width = 8 << ((image >> NNS_G3D_TEXIMAGE_PARAM_S_SIZE_SHIFT) & 7);
    int height = 8 << ((image >> NNS_G3D_TEXIMAGE_PARAM_T_SIZE_SHIFT) & 7);
    bool transformed = (res->flags & WHITE_FACE) != 0;
    if ((width != 32 && width != 64) || height != 64) {
        if (transformed) applyHair(tex);
        return;
    }

    // Expand only the private face texture to 8bpp. Eye pixels may share inks with brows and lips.
    size_t count = width * height;
    size_t extra = count + 512;
    void *data = gAllocator.allocate(res->size + extra, 1, 1);
    if (!data) return;
    MI_CpuCopy8(file, data, res->size);
    NNSG3dResFileHeader *copy = static_cast<NNSG3dResFileHeader *>(data);
    NNSG3dResTex *dest = NNS_G3dGetTex(copy);
    u32 offset = dest->texInfo.sizeTex;
    dest->texInfo.sizeTex += count / 8;
    dest->plttInfo.ofsPlttData += count;
    dest->plttInfo.sizePltt += 64;
    dest->header.size += extra;
    copy->fileSize += extra;
    const u8 *packed = static_cast<const u8 *>(NNS_G3dGetTexData(tex)) + (image & 65535) * 8;
    u8 *pixels = static_cast<u8 *>(const_cast<void *>(NNS_G3dGetTexData(dest))) + offset * 8;
    if (format == GX_TEXFMT_PLTT16) {
        for (size_t i = 0; i < count; ++i) pixels[i] = (packed[i / 2] >> (4 * (i % 2))) & 15;
    } else {
        MI_CpuCopy8(packed, pixels, count);
    }
    NNS_G3dGetTexDataByIdx(dest, 0)->texImageParam =
        (image & ~(NNS_G3D_TEXIMAGE_PARAM_TEXFMT_MASK | NNS_G3D_TEXIMAGE_PARAM_TEX_ADDR_MASK)) |
        (GX_TEXFMT_PLTT256 << NNS_G3D_TEXIMAGE_PARAM_TEXFMT_SHIFT) | offset;
    GXRgb *palette = static_cast<GXRgb *>(const_cast<void *>(NNS_G3dGetPlttData(dest)));
    MI_CpuClear8(palette, dest->plttInfo.sizePltt * 8);
    MI_CpuCopy8(NNS_G3dGetPlttData(tex), palette, tex->plttInfo.sizePltt * 8);
    // Later face atlases swap the two eight-colour ramps. Skin covers most of the UV map.
    size_t lower = 0;
    for (size_t i = 0; i < count; ++i) {
        if (pixels[i] < 8) ++lower;
    }
    int ink = lower > count / 2 ? 8 : 0;
    tintEyes(pixels, width, ink, palette, transformed);
    if (transformed) pearlFace(palette, ink);
    gAllocator.deallocate(res->data);
    res->data = data;
    res->size += extra;
}

void prepare(SNsbResource *res)
{
    NNSG3dResFileHeader *file = static_cast<NNSG3dResFileHeader *>(res->data);
    if (!file || file->sigVal != NNS_G3D_SIGNATURE_NSBMD) return;
    if (res->flags & WHITE_BODY) {
        applyZealBody(file);
    } else if (res->flags & WHITE_HAIR) {
        applyHair(NNS_G3dGetTex(file));
    } else {
        applyFace(res, file);
    }
}

}
