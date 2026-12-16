#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

struct SProfileEditTransferData {
    BOOL closeRequested;
    int editMode;
    const char *name;
};

class CSubTitleScreenProfileEdit : public CommonSubScreen
{
public:
    virtual ~CSubTitleScreenProfileEdit() {}

    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);

    void loadFiles(void);
    void unpackFiles(void);
    void freeFiles(void);
    void setupScreens(void);
    void applyLayout(void);
    void drawName(void);
    void uploadGraphics(void);
    void uploadNameCanvas(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int editMode;
    SCanvas nameCanvas;
    SFileData files[5];
    char name[0x80];
    bool layoutApplied;
    int blinkTimer;
    int nameLength;
};
