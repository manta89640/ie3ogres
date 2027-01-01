#include "vram.hpp"

#include <nitro.h>

#include "CAllocator.hpp"
#include "RenderStats.hpp"
#include "C3DVramMan.hpp"
#include "C3DSpriteCtrl.hpp"
#include "gamemodes.hpp"

namespace Vram {

TexPool sTexPool ATTRIBUTE_ALIGN(4);

static const int MaxSpriteSlots = 64;
static const u32 SpriteBytes = 512;
static bool sDirtySlots[MaxSpriteSlots];
static bool sUploadAll;
static bool sFieldSprites;
static bool sPendingPixels[MaxSpriteSlots];
static bool sVisibleUploads;

static int fieldSlot(const SpriteComponent *part)
{
    if (!sFieldSprites || !part->textureBuffer) return -1;
    u32 offset = (u32)part->textureBuffer - (u32)sTexPool.buffer;
    if (offset >= sTexPool.size || offset % SpriteBytes) return -1;
    return offset / SpriteBytes;
}

void uploadVisibleSprites()
{
    if (sVisibleUploads) {
        UploadTexPool();
        sVisibleUploads = false;
    }
}

void InvalidateTexPool(void)
{
    sUploadAll = true;
}

void FlushSpriteTexture(void *data, u32 size)
{
    DC_FlushRange(data, size);
    u32 offset = (u32)data - (u32)sTexPool.buffer;
    if (!size || offset >= sTexPool.size) return;
    if (sFieldSprites) sPendingPixels[offset / SpriteBytes] = false;
    if (sUploadAll) return;
    if (sTexPool.elementSize != SpriteBytes || sTexPool.count > MaxSpriteSlots || size > sTexPool.size - offset) {
        InvalidateTexPool();
        return;
    }
    for (u32 slot = offset / SpriteBytes; slot <= (offset + size - 1) / SpriteBytes; ++slot) {
        sDirtySlots[slot] = true;
    }
}

void ClearTexPool(void)
{
    sFieldSprites = false;
    sVisibleUploads = false;
    MI_CpuClearFast(&sTexPool, sizeof(sTexPool));
}

BOOL InitTexPool(int n, u32 elementSize)
{
    FreeTexPool();

    BOOL ret = FALSE;
    size_t size = elementSize * n;
    void *buffer = gAllocator.allocate(size);
    if (!buffer) return ret;

    SVRAMResource tex;
    tex.size = 0;
    tex.key = 0;
    tex.type = VRAM_RES_TYPE_NONE;
    tex.evicted = false;
    if (!g3DVramMan->allocTex(&tex, size)) {
        gAllocator.deallocate(buffer);
        return ret;
    }

    MI_CpuClearFast(&sTexPool, sizeof(sTexPool));
    MI_CpuClearFast(buffer, size);

    sTexPool.res = tex;
    sTexPool.buffer = buffer;
    sTexPool.size = size;
    sTexPool.count = n;
    sTexPool.elementSize = elementSize;
    sFieldSprites = n == 48 && elementSize == SpriteBytes && GetCurrentMode() == GAME_MODE_ADVENTURE;
    MI_CpuClear8(sPendingPixels, sizeof(sPendingPixels));
    InvalidateTexPool();

    return TRUE;
}

void FreeTexPool(void)
{
    g3DVramMan->freeRes(&sTexPool.res);
    if (sTexPool.buffer) gAllocator.deallocate(sTexPool.buffer);
    ClearTexPool();
}

void UploadTexPool(void)
{
    if (!sTexPool.buffer || sTexPool.res.size <= 0) return;
    if (sTexPool.res.evicted) return;

    if (sUploadAll || sTexPool.elementSize != SpriteBytes || sTexPool.count > MaxSpriteSlots) {
        if (g3DVramMan->queueUpload(&sTexPool.res, 0, sTexPool.buffer, sTexPool.size, 0, NULL)) {
            gRenderStats.spriteBytes += sTexPool.size;
            MI_CpuClear8(sDirtySlots, sizeof(sDirtySlots));
            sUploadAll = false;
        }
        return;
    }

    int slot = 0;
    while (slot < sTexPool.count) {
        if (!sDirtySlots[slot]) {
            ++slot;
            continue;
        }
        int first = slot;
        while (slot < sTexPool.count && sDirtySlots[slot]) ++slot;
        u32 offset = first * SpriteBytes;
        void *src = static_cast<u8 *>(sTexPool.buffer) + offset;
        if (!g3DVramMan->queueUpload(&sTexPool.res, offset, src, (slot - first) * SpriteBytes, 0, NULL)) return;
        gRenderStats.spriteBytes += (slot - first) * SpriteBytes;
        for (int i = first; i < slot; ++i) sDirtySlots[i] = false;
    }
}

void *GetTexPoolElement(int idx)
{
    if (idx < 0 || idx >= sTexPool.count) return NULL;

    return (u8 *)sTexPool.buffer + (sTexPool.elementSize * idx);
}

u32 GetTexPoolElementVramAddr(int idx)
{
    if (idx < 0 || idx >= sTexPool.count) return -1;

    u32 addr;
    g3DVramMan->getResKeyAddr(&sTexPool.res, &addr);
    if (addr != -1) addr += (sTexPool.elementSize * idx);
    return addr;
}

BOOL EvictTexPool(void)
{
    return g3DVramMan->evictRes(&sTexPool.res);
}

void RestoreTexPool(void)
{
    g3DVramMan->restoreRes(&sTexPool.res);
    InvalidateTexPool();
}

} /* namespace Vram */

void C3DSpriteCtrl::advanceFramePixels(SpriteComponent *part, int oldAnimation, int oldFrame)
{
    int slot = Vram::fieldSlot(part);
    if (slot < 0) {
        copyFramePixels(part, oldAnimation, oldFrame);
    } else if (part->animation != oldAnimation || part->frame != oldFrame) {
        Vram::sPendingPixels[slot] = true;
    }
}

void C3DSpriteCtrl::prepareFramePixels(SpriteComponent *part)
{
    int slot = Vram::fieldSlot(part);
    if (slot < 0 || !Vram::sPendingPixels[slot]) return;

    copyFramePixels(part, -1, -1);
    Vram::sVisibleUploads = true;
}
