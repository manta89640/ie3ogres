#pragma once

// clang-format off
#include <nitro.h>

#include "CScreenManager.hpp"
#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

struct EncountParticipant {
    s16 unitIdx;
    u8 display[0x18];
    u8 sameElementCount;
    u8 hasElementAdvantage;
};

class CSubPlayScreenEncount : public CommonSubScreen
{
public:
    CSubPlayScreenEncount(CScreenManager *manager) : manager(manager) {}
    virtual ~CSubPlayScreenEncount() {}
    /* ov1 0x020db194 */ virtual void init(void);
    /* ov1 0x020daf84 */ virtual void update(BOOL param1);
    /* ov1 0x020db05c */ virtual void updateLate(void);
    /* ov1 0x020db1e8 */ virtual void close(void);
    /* ov1 0x020d9e10 */ virtual void setupParticipants(void);

protected:
    CScreenManager *manager;
    int state;
    int loadPhase;
    int stateFrames;
    int shownClockSeconds;
    u8 showsRemainingTime;
    u8 participantCount[2];
    EncountParticipant participants[2][3];
    SFileData files[53];
    void *clockTileData;
    void *workBuffer;
    void *nameCharCursor;
};
