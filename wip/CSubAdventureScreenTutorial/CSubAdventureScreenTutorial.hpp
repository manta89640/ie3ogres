#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

struct STutorialSprite {
    u8 header[0xc];
    sfkey_t key;
    int state;
    u8 extra[0x18];
};

class CSubAdventureScreenTutorial : public CommonSubScreen
{
public:
    virtual ~CSubAdventureScreenTutorial() {}

    virtual void updateKeys(u16 pressed, u16 held) {}
    virtual void updateTP(TPData *tp) {}
    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *data);
    virtual int signal(int arg);

    void loadSprite(int idx, const char *name);
    void releaseSprite(int idx);
    void releaseAllSprites(void);
    void uploadSprite(int idx);
    BOOL isSpriteReady(int idx);
    void setupSpritePlane(int idx);
    void finish(void);
    void updateSprites(void);

private:
    CScreenManager *screenManager;
    STutorialSprite sprites[4];
    u16 *screenBuffer;
    u8 *tileBuffer;
    bool spriteShown;
    int fadeLevel;
    int screenState;
    pskey_t planeSet;
};
