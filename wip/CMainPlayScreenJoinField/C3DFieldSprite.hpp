#pragma once

// clang-format off
#include <nitro.h>
#include "CUnitMan.hpp"
// clang-format on

struct SFieldBounds {
    fx32 minX;
    fx32 minY;
    fx32 maxX;
    fx32 maxY;
};

class C3DFieldSprite
{
public:
    void finalize(int mode);
    void initField(int flags, int mode);
    void update(int arg1, int arg2);
    void setUnitAnim(Unit *unit, int anim, u8 dir, int arg4);
    BOOL isReady(void);
    void setFieldMode(int mode);
    void setFieldParam(int param);
};

extern C3DFieldSprite *g3DFieldSprite;
extern SFieldBounds gFieldBounds;

void ScreenToFieldPos(int screenX, int screenY, fx32 *outX, fx32 *outY);
