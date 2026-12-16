#pragma once

// clang-format off
#include "archive.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
// clang-format on

class CMainPlayScreenBeginGame : public CMainPlayScreenBase
{
public:
    virtual ~CMainPlayScreenBeginGame() {}
    virtual void updateKeys(u16 pressed, u16 held) {}
    virtual void updateTP(TPData *tp) {}
    virtual void init(void);
    virtual void update(BOOL param1);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int state(void) { return this->screenState; }

    void setupTeamControl(void);
    void startPlayerIntro(void);
    void setState(int newState);
    void loadResources(void);
    void initOpponentTeam(void);
    void releaseResources(void);

private:
    int screenState;
    SFileData files[3];
};
