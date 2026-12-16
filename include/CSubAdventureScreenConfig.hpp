#pragma once

// clang-format off
#include <nitro.h>
#include "CScreenManager.hpp"
#include "CommonScreen.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

struct SConfigPictureRequest {
    const char *pictureName;
    BOOL exitRequested;
    BOOL exited;
};

extern SConfigPictureRequest gConfigPictureRequest;

class CSubAdventureScreenConfig : public CommonSubScreen
{
public:
    enum {
        STATE_WAIT_SCENE = 0,
        STATE_SETUP = 1,
        STATE_RUN = 2,
        STATE_EXIT = 3,
        STATE_DONE = 4,
    };

    enum {
        SLOT_EMPTY = 0,
        SLOT_LOADING = 1,
        SLOT_LOADED = 2,
        SLOT_READY = 3,
        SLOT_SHOWN = 4,
        SLOT_RELEASED = 5,
    };

    enum {
        SLOT_COUNT = 4,
        FADE_FRAMES = 8,
    };

    struct SPictureSlot {
        u8 header[0xC];
        sfkey_t key;
        int state;
        u8 trailer[0x18];
    };

    CSubAdventureScreenConfig(CScreenManager *manager) : screenManager(manager) {}
    virtual ~CSubAdventureScreenConfig() {}

    virtual void updateKeys(u16 pressed, u16 held) {}
    virtual void updateTP(TPData *tp) {}
    virtual void init(void);
    virtual void update(BOOL param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int transfer(void *arg);
    virtual int signal(int arg);

    void loadSlot(int slot, const char *name);
    void releaseSlot(int slot);
    void releaseSlots(void);
    void showSlot(int slot);
    BOOL isSlotReady(int slot);
    void setupPlane(int slot);
    void releaseResources(void);
    void updatePictures(void);

private:
    CScreenManager *screenManager;
    SPictureSlot slots[SLOT_COUNT];
    u16 *tileIndices;
    u8 *screenBuffer;
    u8 planeReady;
    int fadeTimer;
    int state;
    pskey_t planeSet;
};
