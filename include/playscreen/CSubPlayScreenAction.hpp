#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

class CSubPlayScreenAction : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenAction() {}

    virtual void init(void);
    virtual void update(BOOL param);
    virtual void updateLate(void);
    virtual void close(void);

    void updateGoalHistoryCanvas(SCanvas *canvas, int teamIdx);
    void loadFiles(int phase);
    void unpackFiles(void);
    void freeFiles(void);
    BOOL setupGraphics(void);
    void uploadGoalCanvases(void);
    void drawTimer(int x, int y, const char *str);
    void drawScore(int x, int y, int score);
    void drawFeverGauge(int x, int y, int level, int teamIdx);
    void updateTeamFooter(int gaugeX, int historyX, int teamIdx);
    void updateHud(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int loadPhase;
    int setupStep;
    u16 *periodScreen;
    u16 *timerScreen;
    u16 *scoreScreen;
    u16 *gaugeBgScreen;
    u16 *gaugeBarScreen;
    u16 *signalScreen;
    SCanvas canvases[4];
    int cachedValues[6];
    SFileData files[15];
};
