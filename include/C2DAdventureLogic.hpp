#pragma once

// clang-format off
#include <nitro.h>
#include "cnvdat.h"
// clang-format on

struct FieldActor;

class C2DAdventureLogic
{
public:
    /* 0x02054f28 */ C2DAdventureLogic();
    /* 0x02054f48 */ virtual ~C2DAdventureLogic();

    /* 0x02054f60 */ void reset(void);

    int makeActorKey(int unit, int variant);
    FieldActor *findActor(int key, int *slot);
    FieldActor *findSpriteActor(int unit, int variant);
    BOOL restoreField(stRPGSaveData *field);
    BOOL restoreStoryParty(stRPGSaveData *field);

    u8 fieldState[0x191c];
};

extern C2DAdventureLogic *g2DAdventureLogic;
