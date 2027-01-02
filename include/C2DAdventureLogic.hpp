#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

struct SLeaderTransition;

struct SPartyTrail {
    fx32 x, z;
    int angle;
};

struct SPartyActorList {
    int registerActor(int actorId);
};

class CActor2D
{
public:
    BOOL isVisible();
    void setVisible(BOOL enabled);
    u8 actorState[0x2d];
    u8 movementOwner;
    VecFx32 position;
    u8 animationState[0x30];
    VecFx32 movementOrigin;
    VecFx32 movementStep;
    VecFx32 destination;
    u8 actorTail[0x18];
    u16 wearNo;

    int getUnitNo();
};

class C2DAdventureLogic
{
public:
    /* 0x02054f28 */ C2DAdventureLogic();
    /* 0x02054f48 */ virtual ~C2DAdventureLogic();

    /* 0x02054f60 */ void reset(void);
    CActor2D *getActorById(int actorId);
    void setActorMode(int actorId, int mode);
    void setActorFlags(int actorId, int flags);
    void attachGuestActor(int actorId);
    SPartyActorList *getPartyActorList();
    SPartyTrail getPartyTrail(int index);
    VecFx32 placeActor(int actorId, fx32 x, fx32 y, fx32 z, int mode, BOOL immediate, BOOL update);
    void setActorAngle(int actorId, u16 angle);
    int getLeaderTransitionIndex();
    void startLeaderTransition(SLeaderTransition *transition);
    void updateLeaderTransition();
    CActor2D *getPartyActor(int slot);
    CActor2D *getExtraPartyActor();
    void setEventMovementLock(BOOL locked);
    void requestEventMovementReset(BOOL reset);
    void setWarpOption(BOOL enabled);
    void updateUnitActor(int unitNo, int instance, BOOL enabled);
    void setActorUpdateFlag(BOOL enabled);
    BOOL isEventMovementComplete();
    void finishEventMovement();
    void updateEventMovement();
    void setLeaderActor(int actor, int slot);
    void refreshLeaderActor(int actor);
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
