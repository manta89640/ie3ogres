#pragma once

// clang-format off
#include <nitro.h>

#include "CScreenManager.hpp"
#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

class CSubTitleScreenPasswordIssue : public CommonSubScreen
{
public:
    CSubTitleScreenPasswordIssue(CScreenManager *manager) : manager(manager) {}
    virtual ~CSubTitleScreenPasswordIssue() {}
    /* ov101 0x02124f24 */ virtual void init(void);
    /* ov101 0x02124f50 */ virtual void update(BOOL param1);
    /* ov101 0x02124f8c */ virtual void updateLate(void);
    /* ov101 0x02124ff8 */ virtual void close(void);

    /* ov101 0x02124d00 */ void requestPicture(void);
    /* ov101 0x02124d4c */ void freePicture(void);
    /* ov101 0x02124d5c */ void setupPicture(void);
    /* ov101 0x02124e10 */ void uploadPicture(void);

private:
    CScreenManager *manager;
    int state;
    u8 fromArchive;
    SFileData picture;
};
