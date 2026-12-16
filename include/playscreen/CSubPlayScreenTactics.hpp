#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

struct STacticsCanvas {
    u16 *screen;
    u8 *tile;
    u16 width;
    u16 height;
};

struct STacticsTransferData {
    u16 tacticsId;
    u8 forceReload;
};

class CSubPlayScreenTactics : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenTactics() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);

    void requestTacticsDesc(void);
    void loadFiles(int mode);
    void allocCanvas(STacticsCanvas *canvas, int width, int height);
    void renderTacticsDesc(int canvasIdx);
    void addDescMenuElement(void);
    void freeFiles(void);
    int setupCanvasScreen(int canvasIdx, int tileOffset);
    u32 uploadCanvasTiles(int canvasIdx, u32 charOffset);
    BOOL stepSetupGraphics(void);

private:
    void *screenManager;
    u32 screenState;
    int loadMode;
    int setupStep;
    SFileData files[3];
    STacticsCanvas canvases[1];
    void *wirelessIconScreen;
    u16 tacticsId;
    u8 forceReload;
};
