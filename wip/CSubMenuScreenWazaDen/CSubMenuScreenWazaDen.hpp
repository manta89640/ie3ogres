#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "archive.hpp"
#include "CUnitMan.hpp"
// clang-format on

struct SWazaDenInfo {
    u16 wazaId;
    u8 category;
    u8 keepLayout;
    u8 forceRedraw;
    char comment[0x100];
    int money;
    int commandId;
    u8 hideCounter[2];
    int counterSide;
};

struct SWazaDenCanvas {
    u16 *screen;
    u8 *tile;
    u16 width;
    u16 height;
};

class CSubMenuScreenWazaDen : public CommonSubScreen
{
public:
    CSubMenuScreenWazaDen(CScreenManager *manager);
    virtual ~CSubMenuScreenWazaDen() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);
    virtual int signal(int arg);

    void loadFaceFiles(void);
    void freeFaceFiles(void);
    void unpackFiles(void);
    void loadMenuPicture(const char *name, int fileIdx);
    void setLoadMode(int mode);
    void freeFiles(void);
    void allocCanvas(SWazaDenCanvas *canvas, int width, int height);
    void renderDescText(int canvasIdx);
    void updateDescText(int mode);
    void drawNumber(int x, int y, int value, int maxValue, int bg, int fileIdx, int palette);
    void drawMoney(Unit *owner);
    void drawDescCanvas(void);
    void drawMoneyIfUnlocked(void);
    void drawLayout(void);
    void updateLayout(void);
    int setupCanvasScreen(int canvasIdx, int tileOffset);
    u32 uploadCanvasTilesBg1(int canvasIdx, u32 charOffset);
    void setupPacBg1(int fileIdx, int palette, int *tileOffset, u32 *charOffset);
    u32 uploadCanvasTilesBg2(int canvasIdx, u32 charOffset);
    void setupPacBg2(int fileIdx, int palette, int *tileOffset, u32 *charOffset);
    void requestCommandDesc(int commandId);
    void setupNameWindow(int *tileOffset, u32 *charOffset);
    void setupGraphics(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int loadMode;
    bool descDirty;
    int selection;
    SWazaDenInfo info;
    SWazaDenCanvas canvases[2];
    SFileData files[5];
    SFileData faceFiles[3];
};
