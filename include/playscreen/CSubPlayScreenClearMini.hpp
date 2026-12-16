#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

struct SClearMiniTransferData {
    int sceneId;
    u8 header[8];
    int bonusCount;
    int baseScore;
    int multiplier;
    int bonusScore;
    int totalScore;
    int expGained;
    int prestigeGained;
    u8 reserved[0x18];
    u16 dropItemCount;
    u16 dropItemIds[3];
};

class CSubPlayScreenClearMini : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenClearMini() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);

    void unpackFiles(void);
    void loadFiles(int phase);
    void onLoadComplete(void);
    void freeFiles(void);
    void setState(int nextState);
    BOOL prepareScreens(void);
    BOOL uploadGraphics(void);
    void drawNumber(int x, int y, int value, int maxVal, int fileIdx);
    void drawDropItems(void);
    void drawResults(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int loadPhase;
    u8 isBonusMode;
    u8 blinkVisible;
    s16 blinkTimer;
    SCanvas itemIconCanvas;
    SCanvas itemNameCanvas;
    SClearMiniTransferData *transferData;
    SFileData files[17];
};
