#pragma once

// clang-format off
#include <nitro.h>
#include "CScreenManager.hpp"
#include "CommonScreen.hpp"
#include "C3DPlaneCtrl.hpp"
#include "archive.hpp"
// clang-format on

class CMainMenuScreenTournament : public CommonMainScreen
{
public:
    enum {
        STATE_IDLE = 0,
        STATE_LOADING = 1,
        STATE_SETUP = 2,
        STATE_FADE_IN = 3,
        STATE_WAIT_INPUT = 4,
        STATE_FADE_OUT = 6,
    };

    enum {
        STEP_NONE = 0,
        STEP_SHOW = 1,
        STEP_EXIT = 2,
        STEP_COUNT = 3,
    };

    CMainMenuScreenTournament(CScreenManager *manager) : screenManager(manager) {}
    virtual ~CMainMenuScreenTournament() {}

    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init(void);
    virtual void update(BOOL param);
    virtual void updateLate(void);
    virtual void close(void);

    void requestGraphics(void);
    void releaseGraphics(void);
    BOOL uploadGraphics(int idx);
    void createPlane(int idx);
    void advanceStep(void);
    void applyStep(void);

private:
    SFileData archive;
    sfkey_t sprFiles[1];
    pskey_t planes[1];
    int tournamentNo;
    CScreenManager *screenManager;
    int state;
    int step;
    u8 touchReleased;
};
