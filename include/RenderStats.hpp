#pragma once

#include <nitro.h>

struct RenderStats {
    u32 frames;
    u32 lineUnderflows;
    u32 listOverflows;
    u32 stackOverflows;
    u32 mapCacheHits;
    u32 mapTests;
    u32 spriteBytes;
    u32 deferredChunks;
};

extern RenderStats gRenderStats;
