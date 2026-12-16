#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

typedef enum {
    ELEMENT_NONE = 0,
    ELEMENT_WIND = 1,
    ELEMENT_WOOD = 2,
    ELEMENT_FIRE = 3,
    ELEMENT_EARTH = 4,
} UnitElement;

struct EncountRecord;

struct ShootRecord {
    u8 shotInfo[0xC];
    s8 shooterIdx;
    s8 keeperIdx;
};

struct AntiShootRecord {
    u8 eventInfo[0x20];
    s8 shooterIdx;
    s16 shooterSkill;
    s8 blockerIdx;
    s16 blockerSkill;
    s8 keeperIdx;
    u8 resultFlags;
    s16 fieldX;
    s16 fieldZ;
    u8 blockerDuel;
    u8 keeperDuel;
};

class CUtilGame
{
public:
    bool FUN_ov132_02148398(void);
    EncountRecord *getCurrentEncountRecord(void);
    ShootRecord *getCurrentShootRecord(void);
    AntiShootRecord *getCurrentAntiShootRecord(void);
    AntiShootRecord *getAntiShootRecordBefore(int count);
    BOOL hasElementAdvantage(int element, int opponentElement);
    BOOL isCutsceneActive(void);
    int getMatchActionTimer(void);
    BOOL hasActiveShootOrEvent(int teamIdx, int timer);
};

extern CUtilGame *gUtilGame;
int GetMiniBattleRule(void);
