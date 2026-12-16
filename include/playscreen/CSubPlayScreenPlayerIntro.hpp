#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "archive.hpp"
// clang-format on

struct SPlayerIntroSlot {
    u16 unitNo;
    u16 entryIdx;
};

class CSubPlayScreenPlayerIntro : public CommonSubScreen
{
public:
    virtual ~CSubPlayScreenPlayerIntro() {}

    virtual void init(void);
    virtual void update(int param);
    virtual void updateLate(void);
    virtual void close(void);
    virtual int signal(int sig);

    void buildPlayerSlots(void);
    void applySkinPalettes(void);
    void loadFiles(int phase);
    void unpackFiles(void);
    void freeFiles(void);
    u32 renderPlayerNames(u32 charOffset);
    BOOL stepSetupGraphics(void);
    void addPlayerElements(int x, int y, int slotIdx, int duration, int dx, int dy);
    void setupPlayerAnimations(void);
    void updateRunning(void);

private:
    CScreenManager *screenManager;
    int screenState;
    int introMode;
    u8 restoredFromMenu;
    int loadPhase;
    int animState;
    int animTimer;
    int setupStep;
    u16 *nameScreen;
    SPlayerIntroSlot slots[6];
    SFileData files[28];
};
