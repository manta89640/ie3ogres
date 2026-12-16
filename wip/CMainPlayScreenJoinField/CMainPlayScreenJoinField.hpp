#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "CUnitMan.hpp"
// clang-format on

struct SJoinTransferData {
    int state;
    u16 unitNo;
    u16 pad6;
    u32 reserved8;
    u32 reservedC;
    Unit *unit;
    u8 tail[0x4C];
};

class CMainPlayScreenJoinField : public CommonMainScreen
{
public:
    virtual ~CMainPlayScreenJoinField() {}

    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);

    void updatePhase4(void);
    void updatePhase5(void);
    void updatePhase1(void);
    void updatePhase3(void);
    void setupCamera(void);
    void setupUnits(void);
    void startExitLoad(void);
    void sendJoinUnitInfo(void);
    void updatePhase2(void);
    void stepJoinUnitWalk(void);
    BOOL isAtTargetPos(int x, int y);

private:
    CScreenManager *screenManager;
    SJoinTransferData transferData;
    int phase;
    int joinUnitSlot;
    int joinUnitX;
    int joinUnitY;
};
