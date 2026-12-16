#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

void WorldToMatchCamera(s32 worldX, s32 worldY, s32 *matchX, s32 *matchY);
s32 DepthFromScreenY(s32 y);
