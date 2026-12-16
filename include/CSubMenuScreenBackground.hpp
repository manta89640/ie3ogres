#pragma once

// clang-format off
#include <nitro.h>

#include "CScreenManager.hpp"
#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

class CSubMenuScreenBackground : public CommonSubScreen
{
public:
    CSubMenuScreenBackground(CScreenManager *manager) : manager(manager) {}
    virtual ~CSubMenuScreenBackground() {}
    /* ov107 0x02124fbc */ virtual void init(void);
    /* ov107 0x02124fd0 */ virtual void update(BOOL param1);
    /* ov107 0x02125014 */ virtual void updateLate(void);
    /* ov107 0x02125080 */ virtual void close(void);

    /* ov107 0x02124d00 */ void requestPicture(void);
    /* ov107 0x02124d9c */ void extractPicture(void);
    /* ov107 0x02124dcc */ void freePicture(void);
    /* ov107 0x02124df4 */ void setupPicture(void);
    /* ov107 0x02124ea8 */ void uploadPicture(void);

private:
    enum {
        FILE_ARCHIVE = 0,
        FILE_PICTURE = 1,
    };

    CScreenManager *manager;
    int state;
    u8 fromArchive;
    SFileData files[2];
};
