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

struct FieldPos;
struct SUnitFieldPresence;
struct Unit;
class CThinkManager;
struct SThinkActionData;

struct SFormationSlot {
    u8 slotHeader[0x18];
    fx32 offensePos[2];
    fx32 defensePos[2];
    u8 slotMid[0x30];
    fx32 offensePosAlt1[2];
    fx32 defensePosAlt1[2];
    fx32 offensePosAlt2[2];
    fx32 defensePosAlt2[2];
};

struct SBallEvent {
    u8 eventHeader[0x1C];
    s16 holderUnitIdx;
};

struct SCommandCostArg {
    s16 cmdId;
    s16 paramA;
    s16 paramB;
    s8 staminaModifier;
    u8 reserved;
};

struct EncountRecord {
    int getAttackerIdx(void);
    int getDefenderIdx(void);
};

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

    void clearAllTargetPositions(void);
    void clearTeamTargetPositions(int teamIdx);
    BOOL setUnitTargetPos(Unit *unit, fx32 x, fx32 y);
    fx32 *getTeamOffenseFormPos(int teamIdx, SFormationSlot *slot);
    fx32 *getTeamDefenseFormPos(int teamIdx, SFormationSlot *slot);
    BOOL getUnitHomePosition(Unit *unit, FieldPos *outPos, BOOL ignoreOverride);
    SThinkActionData *getUnitThinkActionData(Unit *unit);
    int collectActiveMatchUnits(Unit *refUnit, u16 *outUnitIds, int maxCount, u32 filterFlags, BOOL stripFlags);
    int collectTeamRosterUnits(int teamIdx, u16 *outUnitIds, int maxCount, BOOL stripFlags, int sortMode);
    BOOL isEffectiveGoalkeeper(Unit *unit);
    BOOL isUnitInPenaltyArea(Unit *unit);
    BOOL isUnitMovingToTarget(Unit *unit);
    u8 getRelativeDirectionToPos(SUnitFieldPresence *fp, fx32 x, fx32 y);
    u16 getRelativeAngleFromDir(SUnitFieldPresence *fp, u16 angle);
    u16 getRelativeAngleToPos(SUnitFieldPresence *fp, fx32 x, fx32 y);
    u8 getRelativeDirectionToAction(SUnitFieldPresence *fp, const u8 *actionInfo);
    u16 getRelativeAngleToTarget(Unit *unit, fx32 x, fx32 y);
    BOOL isAngleClockwise(int baseAngle, int targetAngle);
    BOOL isTargetToRightOfUnit(Unit *unit, fx32 x, fx32 y);
    void rebuildThinkUnitTable(void);
    Unit *getThinkUnitBySlot(int slot);
    int countTeamFieldUnits(int teamIdx);
    int findThinkUnitSlot(Unit *unit);
    void sortUnitsByBallDistance(u8 *outSlots);
    Unit *getThinkTeamUnit(int teamIdx, int memberIdx);
    BOOL isUnitFilteredOut(Unit *unit, u32 filterFlags, Unit *refUnit);
    BOOL isEventUnitFilteredOut(Unit *unit, u32 filterFlags, Unit *refUnit, const SBallEvent *ballEvent);
    Unit *findTeamGoalkeeper(int teamIdx);
    void updateUnitLowStaminaFlag(Unit *unit);
    BOOL isUnitStaminaLow(Unit *unit);
    BOOL isUnitStaminaCritical(Unit *unit);
    fx32 getUnitMoveSpeed(Unit *unit);
    BOOL isUnitActionSpecial(Unit *unit);
    void stunUnitOnPitch(Unit *unit);
    BOOL isSameUnit(Unit *a, Unit *b);
    int countActiveTeamUnits(int teamIdx);
    void addUnitSkillFlags(Unit *unit, u32 flags);
    void addUnitsSkillFlags(Unit **units, int count, u32 flags);
    void clearUnitSkillFlags(Unit *unit);
    BOOL giveBallToUnitByNo(u16 unitNo);
    void setUnitFieldPos(Unit *unit, fx32 x, fx32 y);
    void setUnitFieldPosByNo(u16 unitNo, fx32 x, fx32 y);
    void setUnitFieldPosPercent(u16 unitNo, int xPct, int yPct);
    int getUnitFieldPosXPct(u16 unitNo);
    int getUnitFieldPosYPct(u16 unitNo);
    void separateEncounterUnits(u16 unitNoA, u16 unitNoB);
    BOOL setUnitActionParamByNo(u16 unitNo, int param);
    void assignUnitUniformNo(u16 unitNo, u8 uniformNo);
    BOOL isUnitDefender(Unit *unit);
    BOOL isUnitForward(Unit *unit);
    BOOL isUnitMidfielder(Unit *unit);
    int getUnitPositionGroup(Unit *unit);
    void consumeUnitStamina(int costType, Unit *unit, const SCommandCostArg *arg);
    void consumeCommandStamina(Unit *unit, SCommandCostArg arg);

    void assignBallToUnit(int unitIdx, int arg2, int arg3, int arg4, int arg5);
    void releaseBallFromUnit(Unit *unit, BOOL flag);
    BOOL isPosAheadOfUnit(Unit *unit, fx32 y);
    BOOL isAttackingUnit(Unit *unit);
    fx32 calcFieldDistance(void *posA, void *posB);
    BOOL isUnitInSkillZone(Unit *unit);
    BOOL calcFormationZonePos(int zoneIdx, int sideIdx, SFormationSlot *slot, int teamIdx, BOOL isGk, FieldPos *outPos);
    int getUnitFormationSlotIdx(Unit *unit);
    SFormationSlot *getUnitFormationSlot(Unit *unit);
    BOOL checkUnitCollision(Unit *a, Unit *b, fx32 *outDist);
    void setUnitActionState(Unit *unit, int duration, int arg3, int arg4, int arg5);
    void stepUnitAlongPath(Unit *unit, FieldPos *outPos, int *outDir, int *outWaypointIdx);
    BOOL isInPenaltyArea(int sideIdx, SUnitFieldPresence *fp);
    void swapUnitPositions(SUnitFieldPresence *a, SUnitFieldPresence *b);
    BOOL stopUnitMovement(Unit *unit);
    s8 getBallZoneIdx(void);
    s16 getMatchCalcParam(int idx);
    BOOL isTeamFeverActive(int teamIdx);
    u8 getTeamTacticsMode(int teamIdx);
    int getUnitEffectiveStat(int statType, Unit *unit);
    BOOL isMiniBattleActive(void);

private:
    u8 headerData[0xB0];
    fx32 unitTargetPos[22][2];
    u8 midDataA[0x34];
    CThinkManager *thinkManager;
    u8 midDataB[0x1CA];
    u8 matchRecordsDisabled;
    u8 midDataC[0x06];
    u8 ballControlFlag;
    u8 tailData[0x25A];
};

void InvalidateFieldPos(void *pos);
BOOL IsFieldPosInvalid(const void *pos);
BOOL UnitHasWaypoints(const Unit *unit);
u8 AngleToDirection(u16 angle);
int GetUnitPitchSideByIdx(int unitIdx);
int GetUnitPitchSide(Unit *unit);
BOOL IsUnitUserControlled(Unit *unit);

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
