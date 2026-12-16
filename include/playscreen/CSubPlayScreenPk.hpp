#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

class CSubPlayScreenPk : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenPk() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);

    void unpackFiles(void);
    void loadFiles(int phase);
    void onLoadComplete(void);
    void freeFiles(void);
    void uploadGraphics(void);
    void setupStaticElements(void);
    void drawScoreNumber(int x, int y, int value);
    void drawRoundNumber(int x, int y, int value);
    void drawKickResults(void);
    void updateScoreboard(void);
    void updatePkState(void);

private:
    void *screenManager;
    int screenState;
    int loadPhase;
    int teamScore[2];
    int displayRound;
    u8 kickHistory[2][5];
    SFileData files[16];
};
