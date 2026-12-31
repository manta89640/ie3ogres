#pragma once

// clang-format off
#include <nitro.h>
#include "cnvdat.h"
// clang-format on

class C2DAdventureLogic
{
public:
    /* 0x02054f28 */ C2DAdventureLogic();
    /* 0x02054f48 */ virtual ~C2DAdventureLogic();

    /* 0x02054f60 */ void reset(void);

    BOOL restoreField(stRPGSaveData *field);
    BOOL restoreStoryParty(stRPGSaveData *field);

    u8 fieldState[0x191c];
};

extern C2DAdventureLogic *g2DAdventureLogic;
