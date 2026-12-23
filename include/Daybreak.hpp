#pragma once

#include <nnsys.h>

namespace Daybreak {
bool isOverhead(NNSG3dResMdl *model);
bool animate(NNSG3dResMdl *model, u32 frame);
void drawRain(u32 frame, int alpha, bool match);
}
