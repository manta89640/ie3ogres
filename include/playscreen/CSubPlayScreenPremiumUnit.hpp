#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "CUnitMan.hpp"
#include "archive.hpp"
// clang-format on

struct SPremiumUnitTransferData {
    u16 unitNo;
    u8 extraFlag;
    u8 forceReload;
    Unit *unit;
};

struct SPremiumUnitTextBox {
    u16 *screen;
    u8 *tiles;
    u16 width;
    u16 height;
};

class CSubPlayScreenPremiumUnit : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenPremiumUnit() {}
    virtual void updateKeys(u16 pressed, u16 held)
    {
        (void)pressed;
        (void)held;
    }
    virtual void updateTP(TPData *tp)
    {
        (void)tp;
    }
    virtual void init(void);
    virtual void update(BOOL param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);
    virtual int state(void)
    {
        return this->screenState;
    }

    void applySkinPalettes(void);
    void loadPackHeaders(void);
    void freePackHeaders(void);
    void unpackFiles(void);
    void loadUnitGraphics(void);
    void loadFiles(int phase);
    void freeFiles(void);
    void allocTextBox(SPremiumUnitTextBox *box, int width, int height);
    void renderUnitName(int slot, Unit *unit);
    void renderPendingTexts(int phase);
    void addNumberToBg0(s16 x, int y, int digitW, int digitH, int value, int maxVal, int fileIdx, int palette);
    void addPortraitElements(int bodySlot, int x, int y);
    void addTileSliceToBg0(int fileIdx, int palette, int sliceIdx, int x, int y, int w, int h);
    void addNameElement(int slot);
    void addUnitStatElements(int side, Unit *unit);
    void buildUnitElements(void);
    void addBg2PacElement(int fileIdx, int palette, int byteOffset, int x, int y, int w, int h);
    void buildMenuElements(void);
    void updateMenuGraphics(void);
    int setupTextBoxScreen(int slot, int tileOffset);
    u32 loadTextBoxBg1Char(int slot, u32 charOffset);
    void setupBg0Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset);
    void setupBg2Pac(int fileIdx, int extPlttSlot, int *tileOffset, u32 *charOffset);
    void uploadGraphics(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int loadPhase;
    u8 reserved10;
    u8 textNeedsRender;
    SPremiumUnitTransferData transferData;
    void *tempUnitBuffer;
    SPremiumUnitTextBox textBoxes[2];
    SFileData files[20];
    SFileData headerFiles[3];
};
