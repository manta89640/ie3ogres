#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

class CActor2D
{
public:
    int getUnitNo();
};

class C2DAdventureLogic
{
public:
    /* 0x02054f28 */ C2DAdventureLogic();
    /* 0x02054f48 */ virtual ~C2DAdventureLogic();

    /* 0x02054f60 */ void reset(void);
    CActor2D *getPartyActor(int slot);
    CActor2D *getExtraPartyActor();
    int findUnitActor(int unitNo, int arg);
    BOOL detachActor(int actorId, BOOL checkLeader);
    BOOL removeActor(int actorId);

    void setRouteCursor(int node);
    int getRouteCursor();
    BOOL skipRouteExitResult();
    void setSkipRouteExitResult(BOOL skip);

    u8 adventureState[0x1914];
    int routeCursor;
    u8 resumeState[4];
};

extern C2DAdventureLogic *g2DAdventureLogic;
