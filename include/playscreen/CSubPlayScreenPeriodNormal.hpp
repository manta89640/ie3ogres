#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

class CSubPlayScreenPeriodNormal : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenPeriodNormal() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);

    void loadFiles(int phase);
    void unpackFiles(void);
    void freeFiles(void);
    BOOL setupGraphics(void);
    void drawScoreNumber(int x, int y, int value);
    void drawPkScoreNumber(int x, int y, int value);

private:
    void *screenManager;
    int screenState;
    int loadPhase;
    void *wirelessIconScreen;
    SCanvas teamNameCanvas[2];
    SFileData files[13];
};
