#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "CBgAnimeManager.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

class CSubPlayScreenActionMini : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenActionMini() {}

    virtual void init(void);
    virtual void update(BOOL param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int signal(int arg);

    void loadFiles(void);
    void unpackFiles(void);
    void freeFiles(void);
    BOOL isScoreBattle(void);
    BOOL setupGraphics(void);
    void uploadCanvases(void);
    void drawTimer(int x, int y, BOOL useMenu);
    void drawScore(int teamIdx, BOOL useMenu);
    void updateHudSetup(void);
    void drawStaticHud(void);
    void updateHudAnim(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int setupStep;
    bakey_t topAnimKey;
    bakey_t bottomAnimKey;
    u8 scoreConditionMode;
    int hudState;
    SCanvas canvases[3];
    SFileData files[9];
};
