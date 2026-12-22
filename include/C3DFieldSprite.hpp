#pragma once

// clang-format off
#include <nitro.h>
#include "CUnitMan.hpp"
#include "cnvdat.h"
// clang-format on

class C3DFieldSprite
{
public:
    u8 headerData[0x20];
    int displayFlags;

    void initField(int displayFlags, BOOL loadCharacters);
    void finalize(BOOL releaseCharacters);
    void update(BOOL animate, int mode);
    int getUnitMotionFrameCount(Unit *unit);
    void setUnitMotion(Unit *unit, int motionNo, int direction, bool syncAngle);
    void setUnitVisibility(int idx, BOOL visible);
    void hideEncountPower(void);
    BOOL isLoaded(void);
    void setDisplayFlags(int flags);
    void addDisplayFlags(int flags);
};

extern C3DFieldSprite *g3DFieldSprite;
extern stRectFx32 gFieldBounds;
