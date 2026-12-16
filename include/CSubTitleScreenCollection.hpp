#pragma once

// clang-format off
#include <nitro.h>

#include "CScreenManager.hpp"
#include "CommonScreen.hpp"
#include "Canvas.hpp"
#include "archive.hpp"
// clang-format on

struct SCollectionEntryInfo {
    u8 visible;
    u8 locked;
    int number;
    const char *name;
};

class CSubTitleScreenCollection : public CommonSubScreen
{
public:
    CSubTitleScreenCollection(CScreenManager *manager) : manager(manager) {}
    virtual ~CSubTitleScreenCollection() {}
    virtual void init(void);
    virtual void update(BOOL param1);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *arg);

    void requestFiles(void);
    void unpackFiles(void);
    void freeFiles(void);
    void setupScreens(void);
    void uploadGraphics(void);
    void updateEntryInfo(void);
    void refreshMenu(void);
    void drawEntryInfo(void);

private:
    CScreenManager *manager;
    int state;
    u8 dirty;
    SCanvas canvases[1];
    SCollectionEntryInfo entry;
    SCollectionEntryInfo shownEntry;
    SFileData files[3];
};
