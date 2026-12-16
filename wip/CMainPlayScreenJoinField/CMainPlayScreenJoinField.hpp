#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "CUnitMan.hpp"
// clang-format on

struct SUnitInfoPanelData {
    int mode;
    u16 unitNo;
    u8 displayParams[0xA];
    Unit *unit;
    u8 displayData[0x4C];
};

class CMainPlayScreenJoinField : public CommonMainScreen
{
public:
    enum {
        PHASE_LOADING = 0,
        PHASE_START = 1,
        PHASE_WALK_IN = 2,
        PHASE_EXIT = 3,
        PHASE_CLOSING = 4,
        PHASE_CLOSED = 5,
    };

    virtual ~CMainPlayScreenJoinField() {}

    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init(void);
    virtual void update(BOOL param);
    virtual void updateLate(void);
    virtual void close(void);

    void stepClosing(void);
    void stepClosed(void);
    void stepStart(void);
    void stepExit(void);
    void setupCamera(void);
    void setupUnits(void);
    void startExitLoad(void);
    void recruitJoinUnit(void);
    void stepWalkIn(void);
    void walkJoinUnit(void);
    void getPartyPosition(int slot, int *x, int *y);
    BOOL hasReachedTarget(int x, int y);

private:
    CScreenManager *screenManager;
    SUnitInfoPanelData panelData;
    int phase;
    int joinUnitSlot;
    int joinUnitX;
    int joinUnitY;
};
