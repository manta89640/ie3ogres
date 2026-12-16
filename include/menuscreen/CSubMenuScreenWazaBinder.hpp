#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

struct SWazaBinderView {
    bool visible;
    bool layoutApplied;
    s16 layout;
    s16 wazaId;
    s16 textOffset;
};

class CSubMenuScreenWazaBinder : public CommonSubScreen
{
public:
    virtual ~CSubMenuScreenWazaBinder() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);

    void loadFiles(void);
    void unpackFiles(void);
    void loadDescText(void);
    void freeFiles(void);
    void setupScreens(void);
    void applyLayout(void);
    void refreshDescText(void);
    void drawDescText(void);

private:
    CScreenManager *screenManager;
    int screenState;
    bool textDirty;
    char descText[0x100];
    SCanvas textCanvas;
    SWazaBinderView view;
    SWazaBinderView shownView;
    SFileData files[6];
};
