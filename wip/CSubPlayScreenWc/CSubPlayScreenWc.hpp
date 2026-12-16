#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

struct SWcTransferData {
    int sceneId;
    u32 bannerIdx;
    int signalLevel;
    char *messageText;
    bool textDirty;
    u8 lineCount;
};

class CSubPlayScreenWc : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenWc() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);

    void loadFiles(void);
    void unpackFiles(void);
    void freeFiles(void);
    void setupScreens(void);
    void uploadGraphics(void);
    void uploadCanvasTiles(void);
    void drawMessage(int topY, int windowHeight);
    void updateSignalIcon(void);
    void updateMenu(void);

private:
    void *screenManager;
    int screenState;
    SWcTransferData transferData;
    SCanvas messageCanvas;
    SFileData files[7];
};
