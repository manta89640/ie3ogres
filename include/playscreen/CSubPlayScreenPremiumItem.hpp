#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "archive.hpp"
// clang-format on

struct SPremiumItemTransferData {
    u16 itemId;
    u16 unitNos[4];
    u8 unitCounts[4];
    u8 extraFlag;
    u8 forceReload;
};

struct SPremiumTextBox {
    u16 *screen;
    u8 *tiles;
    u16 width;
    u16 height;
};

class CSubPlayScreenPremiumItem : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenPremiumItem() {}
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

    void loadIconHeader(void);
    void freeIconHeader(void);
    void unpackFiles(void);
    void loadUnitFaces(void);
    void decodeUnitFaces(void);
    void loadObjFromPac(int fileIdx, int paletteSlot, u32 tileOffset);
    void updateOam(void);
    void loadFiles(int phase);
    void freeFiles(void);
    void allocTextBox(SPremiumTextBox *box, int width, int height);
    void renderUnitName(int slot, u16 unitNo);
    void renderItemName(int slot, u16 itemId);
    void renderPendingTexts(int phase);
    void addTileSliceToBg0(int fileIdx, int palette, int sliceIdx, int x, int y, int w, int h);
    void addUnitNameElement(int slot, u16 unitNo, u8 count, int x, int y);
    void buildItemElements(void);
    void addPacElement(int fileIdx, int palette, int bg, int byteOffset, int x, int y, int w, int h);
    void buildMenuElements(void);
    void updateMenuGraphics(void);
    int setupTextBoxScreen(int slot, int tileOffset);
    u32 loadTextBoxBg0Char(int slot, u32 charOffset);
    u32 loadTextBoxBg1Char(int slot, u32 charOffset);
    void setupBg0Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset);
    void setupBg1Pac(int fileIdx, int palette, int *tileOffset, u32 *charOffset);
    void setupBg2Pac(int fileIdx, int extPlttSlot, int *tileOffset, u32 *charOffset);
    void uploadGraphics(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int loadPhase;
    u8 reserved10;
    u8 textNeedsRender;
    u8 *objTiles;
    u16 *objPalette;
    GXOamAttr oamAttrs[12];
    u8 objNeedsUpload;
    SPremiumItemTransferData transferData;
    u8 reserved8E[6];
    SPremiumTextBox textBoxes[5];
    SFileData files[10];
    SFileData iconHeaderFile;
};
