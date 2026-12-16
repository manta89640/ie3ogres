#pragma once

// clang-format off
#include <nitro.h>
#include "playscreen/CMainPlayScreenBase.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

class CMainPlayScreenWcErr : public CMainPlayScreenBase
{
public:
    virtual ~CMainPlayScreenWcErr() {}

    virtual void updateKeys(u16 pressed, u16 held);
    virtual void updateTP(TPData *tp);
    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int state(void)
    {
        return this->screenState;
    }

    void setState(int nextState);
    void loadFiles(void);
    void unpackFiles(void);
    void setupGraphics(void);
    void freeFiles(void);
    void setupMenu(void);
    void drawMessageText(int x, int y, const char *text, SCanvas *canvas);
    int hitTest(int x, int y);
    void onTouchPress(void);
    void onTouchMove(void);
    void onTouchRelease(void);

private:
    int screenState;
    int closeTimer;
    bool confirmed;
    bool inputBlocked;
    bool touching;
    int touchX;
    int touchY;
    int pressHitId;
    int currentHitId;
    int touchReserved;
    bool needsRedraw;
    u8 okButtonKey;
    SCanvas messageCanvas;
    SFileData files[4];
};
