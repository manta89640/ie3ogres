#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

void WorldToMatchCamera(s32 worldX, s32 worldY, s32 *matchX, s32 *matchY);
s32 DepthFromScreenY(s32 y);
void ScreenToFieldPos(int screenX, int screenY, fx32 *fieldX, fx32 *fieldY);
void FieldToScreenPos(fx32 fieldX, fx32 fieldY, int *screenX, int *screenY);
