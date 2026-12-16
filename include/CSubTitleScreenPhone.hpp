#pragma once

// clang-format off
#include <nitro.h>

#include "CScreenManager.hpp"
#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

class CSubTitleScreenPhone : public CommonSubScreen
{
public:
    CSubTitleScreenPhone(CScreenManager *manager) : manager(manager) {}
    virtual ~CSubTitleScreenPhone() {}
    /* ov102 0x02124f28 */ virtual void init(void);
    /* ov102 0x02124f58 */ virtual void update(BOOL param1);
    /* ov102 0x02124f9c */ virtual void updateLate(void);
    /* ov102 0x02125008 */ virtual void close(void);

    /* ov102 0x02124d00 */ void requestPicture(void);
    /* ov102 0x02124d4c */ void extractPicture(void);
    /* ov102 0x02124d50 */ void freePicture(void);
    /* ov102 0x02124d60 */ void setupPicture(void);
    /* ov102 0x02124e14 */ void uploadPicture(void);

private:
    CScreenManager *manager;
    int state;
    u8 fromArchive;
    SFileData picture;
};
