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

struct MatchEventSyncRecord {
    u32 eventFlags;
    s16 eventParam;
    u8 eventType;
};

struct SPkState {
    int score[2];
    int round;
    int kickResult[2];
    int reserved;
};

class CUtilGame
{
public:
    CUtilGame();
    virtual ~CUtilGame();

    bool FUN_ov132_02148398(void);
    EncountRecord *getCurrentEncountRecord(void);
    ShootRecord *getCurrentShootRecord(void);
    AntiShootRecord *getCurrentAntiShootRecord(void);
    AntiShootRecord *getAntiShootRecordBefore(int count);
    BOOL hasElementAdvantage(int element, int opponentElement);
    BOOL isCutsceneActive(void);
    int getMatchActionTimer(void);
    BOOL hasActiveShootOrEvent(int teamIdx, int timer);
    void setEventCameraMode(BOOL enabled);
    void setEventUiMode(BOOL enabled);
    BOOL isEventPlaying(void);
    int getEventRecordCount(u8 eventType);
    MatchEventSyncRecord *getActiveEventRecord(void);
    void markEventSynced(BOOL synced);
    void initMatchState(void);
    void initFieldEntities(void);
    void initUnitModels(void);
    void setTeamUserControl(int teamIdx, BOOL isUser);
    void setTeamCpuControl(int teamIdx, BOOL isCpu);
    void initMultiPlayerTeams(void);
    void resetMatchSlot(void);
    void resetMatchRecords(void);
    void setMatchActive(BOOL active);
    void setMatchHudActive(BOOL active);
    void startMatchClock(void);
    void resetMatchEvents(void);
    void recordUserAppearances(void);
    void updateFieldUnits(BOOL force, BOOL paused);
    void cleanupMatch(void);
    void setFieldScroll(int x, int y);
    struct Unit *getTeamUnit(int teamIdx, int memberIdx);
    BOOL getPkState(SPkState *out);
    u8 getTeamScore(int teamIdx);
    int getGoalHistoryHead(int teamIdx);
    int getGoalHistoryCount(int teamIdx);
    BOOL isGoalHistoryDirty(void);
    int getFeverGaugeLevel(int teamIdx);

private:
    u8 gameData[0x5C4];
};

class CUtilLogic
{
public:
    CUtilLogic();
    ~CUtilLogic() {}

private:
    u8 logicData[0x38];
};

extern CUtilGame *gUtilGame;
extern CUtilLogic *gUtilLogic;
int GetMiniBattleRule(void);
