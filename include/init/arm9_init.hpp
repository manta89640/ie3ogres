#pragma once

#include <nitro.h>

static inline fx32 RuntimeFx32(fx32 v) { return v; }

static const fx32 kSqrtTwo = FX_Sqrt(FX32_CONST(2.0));
static const fx32 kSqrtGravity = FX_Sqrt(FX32_CONST(9.8));
static const fx32 kHalf = RuntimeFx32(FX32_CONST(0.5));
static const fx32 kBallisticScale = RuntimeFx32(0xEA3C);
static const fx32 kHalfSpeedSquaredSlow = RuntimeFx32(FX32_CONST(1250.0));
static const fx32 kHalfSpeedSquaredFast = RuntimeFx32(FX32_CONST(2112.5));
