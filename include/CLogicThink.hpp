#pragma once

#include <nitro.h>

#include "CUnitMan.hpp"
#include "cnvdat.h"

class CDistanceMap;
struct SMatchSnapshot;

typedef enum {
    UNIT_PARAM_ELEMENT = 15,
    UNIT_PARAM_LEVEL = 37,
} UnitParam;

typedef struct {
    char unk0[16];
    u8 pad10[0x14];
    u16 unitNo;
    u8 unk26;
    u8 unk27;
    u8 unk28;
    u8 unk29;
    u8 scoutType;
    u8 unk2b;
} SScoutSearchEntry;

struct BattleRuleInfo {
    u8 ruleHeader[5];
    u8 targetPosRule;
    u16 ruleFlags;
    u8 ruleBody[4];
    u8 maxTeamPlayers[2];
    u8 matchKind;
    u8 tiebreakWinner;
    u8 ruleTail[0x10];
    char description[0x40];

    BOOL isSpecialRuleEnabled(void);
    BOOL isDefaultRuleEnabled(void);
    BOOL isTeamKeeperRequired(int sideIdx);
    BOOL hasSecondHalf(void);
    BOOL hasExtraTime(void);
    BOOL hasExtraTimeSecondHalf(void);
    BOOL hasPenaltyShootout(void);
    int getGoalTarget(int teamIndex);
    u8 getConditionType(int idx);
};

struct STeamMemberEntry {
    u16 unitNoBits;
    u8 data[6];
};

struct STeamData {
    st_team_info info;
    union {
        u8 members[0x100];
        STeamMemberEntry memberEntries[32];
    };
    u8 extra[0x20];
};

struct STacticsCmdInfo {
    u8 contextType;
    u8 zoneType;
    u8 tacticsType;
    u8 tacticsPad;
    u16 tpCost;
    u8 body[0x08];
    u16 descStrIdx;
    u32 tacticsFlags;
};

struct SItemData {
    char name[0x22];
    u16 iconId;
    u8 tail[0x08];
};

struct STeamMatchStats {
    u8 statsHead[4];
    u16 attackCommandCount;
    u16 defenseCommandCount;
    u8 teamCounters[2];
    u8 goalsScored;
    u8 shootBattleCount;
    u8 statsTail[4];
};

struct SCommandInfo {
    u8 category;
    u8 stCost;
    u8 reserved[2];
    s16 tpCost;
    u8 skillBonus;
    u8 bodyB[0x02];
    u8 deflectRate;
    u8 bodyC[0x09];
    u8 chainFlags;
    u8 growthType;
    u8 tail[0x0F];

    int calcScaledTpCost(BOOL fever, int percent);
    int calcEffectiveTpCost(Unit *unit);
};

struct SThinkActionData {
    s16 actionId;
    u8 actionHeader[6];
    u8 actionDuration;
    u8 motionParam;
    u8 idleMotion;
    u8 moveMotion;
    u8 motionMode;
    u8 motionType;
    u8 walkSpeedScale;
    u8 sprintSpeedScale;
    u8 actionMid[0x02];
    u16 flags;
    u8 actionTail[0x04];
};

struct SMatchRuleConfig {
    u8 ruleData[0x0E];
    u8 matchKind;
    u16 matchFlags;

    enum { DisableEventReplay = 1 << 8 };
};

struct SCommandGrowthTable {
    u8 getInitialCount(u8 level);
};

struct STeamRoster {
    u16 unitIds[16];

    u16 getUnitNo(int slot);
    void swapSlots(int posA, int posB);
    int findPositionByUnitId(int unitNo);
    int findUnitPosition(int unitNo);
    int findEmptyPosition(void);
};

struct SCompanionRoster {
    u16 unitIds[4];
    u16 reserved;
    u8 positions[4];
    u8 reservedTail[2];

    int findFreeSlot();
    u16 getSlotUnit(int slot);
    void assignCompanion(int slot, u16 unitNo, BOOL update);
    BOOL isPositionFree(int position);
    int findCompanionSlot(u16 unitNo);
    void setCompanionPosition(int slot, int position, BOOL unused);
    void swapSlots(int posA, int posB);
};

struct SUnitLearnCmd {
    u16 cmdId;
    u8 flags;
    u8 level;
};

struct SUnitMatchData {
    u8 matchState[8];
    FieldPos pendingDestination;
    FieldPos pendingAim;
    u8 pendingActionData[4];
    u16 pendingAction;
    s8 pendingTargetSlot;
    u8 modifiedStat;
    u8 statPercent;
    u8 matchStateTail[0x23];
};

struct SUnitStatData {
    u8 rawStats[0x2C];
    SUnitLearnCmd learnCmd[4];
    u8 tail[0x0C];
};

struct SGameRecord {
    u16 teamId;
    u8 enemyLevelType;
    s8 enemyLevel;
    u16 fieldId;
    u16 kitOverrides[2];
    u8 ruleId;
    u8 reserved;
    u16 itemLevel;
    u8 params[6];
    u32 scriptCode;
    u16 extraParams[11];
    u16 matchId;
};

struct SMatchTeamSetup {
    u16 kitId;
    u8 teamData[0x4A];
};

class CLogicThink
{
public:
    BOOL freeScoutSearchData(void);
    void resetWirelessMatchState(int mode);
    void initTeamFormation(int teamIdx, int arg2, int arg3);
    void initAwayTeamUnits(void);
    void setupMiniTeamMembers(int teamIdx, int count);
    void setupMiniTeamPositions(int teamIdx, int count);
    void loadFieldResource(u16 fieldId, void *fileData);
    void loadTeamUnits(int teamIdx, u16 matchSeed, int matchType);
    void loadFieldTexture(void *fileData);
    void initMatchResources(void);
    void releaseMatchResources(void);
    int getMatchType(void);
    u16 getMatchFieldId(void);
    SCommandInfo *getCommandInfo(int cmdId);
    STacticsCmdInfo *getTacticsCmdInfo(u32 tacticsId);
    void setMatchRuleFlag(int val);
    void clearFieldEffectList(int arg1, int arg2);
    int buildTeamTacticsList(void *outBuf, int flag);
    s32 *getTeamTacticsBuffer(int teamIdx);
    SItemData *getItemData(int itemId);
    int selectKeeperBaseCmd(Unit *unit, int randBit, int reserved);
    int selectBestUnitCmd(Unit *unit, int category, int arg3, int maxRange, int arg5);
    s8 getCommandActionOffset(int cmdId);
    u8 getUnitFormationPosType(Unit *unit);
    u8 findUnusedUniformNo(int teamIdx, BOOL useCached);
    int sortUnitIdList(u16 *unitIds, int count, int sortMode, BOOL ascending);
    BOOL getUnitBase(u16 unitNo, st_unit_base *out);
    SUnitMatchData *getUnitMatchData(Unit *unit);
    BOOL getUnitStatData(u16 unitNo, SUnitStatData *out);
    void setUnitLevel(Unit *unit, int level, BOOL showMessage);
    int getUnitParam(Unit *unit, int param, int reserved);
    BOOL recruitUnit(int teamIdx, u16 unitNo, int positionIdx, u8 joinFlags, int level, bool silent);
    void markCommandSeen(int cmdId);
    BOOL removeUnitFromParty(int teamIdx, int unitNo);
    BOOL removeUnitFromTeamList(int teamIdx, int unitNo);
    BOOL removeUnitFromTeam(int teamIdx, int unitNo);
    void compactTeamRoster(int teamIdx);
    void rebuildPartyUnits(void);
    BOOL canAddItem(int itemId, int count);
    int addItem(int itemId, int count);
    int collectActiveTeamUnitNos(int teamIdx, u16 *out, int maxCount, int arg);
    int getUnitRosterPosition(u16 unitNo);
    void setUnitRosterPosition(int teamIdx, int unitNo, int posIdx, BOOL arg);
    void getUnitSpCmdLevels(Unit *unit, int cmdId, u16 *out);
    BOOL canUseComboCommand(Unit *unit, int cmdId, Unit *partnerA, Unit *partnerB);
    BOOL learnSpCmdByNo(u16 unitNo, int cmdId, int slot);
    int getUnitSpCmdGrade(Unit *unit, int cmdId);
    void setNextFieldNo(int fieldNo);
    void setNextEnemyTeamNo(int teamNo);
    void setNextRuleIdx(int ruleIdx);
    BOOL isLossRetryEnabled(void);
    void updateTeamMaxTp(int teamIdx);
    int getTeamMaxTp(int teamIdx);
    BOOL loadFieldInfo(u16 fieldId);
    Unit *spawnUnit(u16 unitNo, int slotIdx, int teamIdx, int level, u8 joinFlag);
    void setUnitSpCmdActiveByNo(int unitNo, int cmdId, BOOL active);
    void setTeamCaptainByNo(int teamIdx, u16 unitNo);
    void setEnemyLevel(int type, int level);
    int setNextItemLevel(int level);
    BOOL readGameRecord(int gameIdx, SGameRecord *out);
    BOOL applyGameRecord(int gameIdx);
    BOOL hasRecruitableGameUnit(int gameId);
    void addUnitLockFlag1ByNo(u16 unitNo);
    void removeUnitLockFlag1ByNo(u16 unitNo);
    void addUnitLockFlag20ByNo(u16 unitNo);
    void removeUnitLockFlag20ByNo(u16 unitNo);
    void addUnitLockFlag40AndRemoveFromTeam(u16 unitNo);
    void removeUnitLockFlag40ByNo(u16 unitNo);
    void addUnitLockFlag80ByNo(u16 unitNo);
    void removeUnitLockFlag80ByNo(u16 unitNo);
    void addUnitLockFlag100ByNo(u16 unitNo);
    void removeUnitLockFlag100ByNo(u16 unitNo);
    void addUnitLockFlag200ByNo(u16 unitNo);
    void removeUnitLockFlag200ByNo(u16 unitNo);
    void addUnitLockFlag400ByNo(u16 unitNo);
    void removeUnitLockFlag400ByNo(u16 unitNo);
    void addUnitLockFlag800ByNo(u16 unitNo);
    void removeUnitLockFlag800ByNo(u16 unitNo);
    void addUnitLockFlag1000ByNo(u16 unitNo);
    void removeUnitLockFlag1000ByNo(u16 unitNo);
    BOOL loadScoutSearchData(void);
    void FUN_0206f1e0(void);
    void FUN_0206f244(void);
    /* 0x0206f77c */ void initLiveTalk(void);
    BOOL loadTeamData(u16 teamNo, STeamData *outData);
    /* 0x020715b4 */ void readUnitNo(void);
    SCommandGrowthTable *getCommandGrowthTable(u8 growthType);
    u8 getCommandGrowthGrade(SCommandInfo *cmdInfo, u8 useCount);
    STeamRoster *getTeamRoster(int teamIdx);
    /* 0x0207249c */ st_team_info *getTeamInfo(int teamIdx);
    /* 0x020724b8 */ void updateKeys(u16 pressed, u16 held);
    int getItemCount(int itemId);
    int removeItem(int itemId, int count, BOOL force);
    int getPartyMemberLimit();
    void setSearchLevel(int level);
    static void SetFieldUsable(st_save_user *user, int field, BOOL usable);
    static void SetChapterNo(st_save_user *user, u8 chapter);
    int getMapNumber(const char *map);
    void setScoutBattleUnit(u16 unitNo);
    void addCompanionUnit(u16 unitNo, int slot);
    void refreshUnitStats(Unit *unit, BOOL update, int mode, int flags, int limit);
    int getPartyUnitNo(int team, int position);
    u32 getMoney(void);
    u32 getFriendshipPoints(void);
    int getTeamAverageLevel(int teamIdx);
    int getTeamAverageParam(int teamIdx, int param, int mode);
    u16 getMatchSeed(void);
    int benchUnit(Unit *unit, int posIdx);
    int benchUnitByNo(u16 unitNo, u8 posIdx);
    BOOL deployUnitToField(Unit *unit, int posIdx, fx32 x, fx32 y);
    BOOL deployUnitToFieldByNo(u16 unitNo, u8 posIdx, fx32 x, fx32 y);
    BOOL assignUnitPosition(Unit *unit, int posIdx, fx32 x, fx32 y);
    BOOL swapTeamRosterSlots(int teamIdx, int posA, int posB);
    void refreshAllGoalkeeperFlags(void);
    BOOL isTeamKeeperRequired(int sideIdx);
    void setTeamFormationId(int teamIdx, u16 formationId, BOOL isMini, bool isWc, bool applyNow);
    u16 getTeamFormationId(int teamIdx, BOOL isMini, BOOL isWc);
    fx32 getFieldCenterX(void);
    fx32 getFieldCenterY(void);

    void setUnitGoalkeeperFlag(Unit *unit);
    void clearUnitGoalkeeperFlag(Unit *unit);
    void rebuildRosterCache(void);
    BOOL isGoalkeeperPosition(int teamIdx, int posIdx, int mode);
    SCompanionRoster *getCompanionRoster(int teamIdx);
    void syncTeamRosterPositions(int teamIdx);
    void applyFormationData(u16 formationId, int sideIdx, bool *outChanged);

    STeamMatchStats *getTeamMatchStats(int teamIdx);
    int getUnitCommandInMode(Unit *unit, int mode, BOOL isDefense, int slotIdx, BOOL isFever);
    BOOL canUnitUseChainCommand(Unit *unit, SCommandInfo *cmdInfo, int arg3);
    BOOL canUnitAffordCommand(Unit *unit, int cmdId, int *outFailReason);
    int selectDribbleBaseCmd(Unit *unit, int slotIdx, int flags);
    int selectBlockBaseCmd(Unit *unit, int slotIdx, int flags);
    int selectShootBaseCmd(Unit *unit, int slotIdx, int flags);
    int selectDribbleSpecialCmd(Unit *unit, int slotIdx, int flags, BOOL isFever);
    int selectBlockSpecialCmd(Unit *unit, int slotIdx, int flags, BOOL isFever);
    int selectShootSpecialCmd(Unit *unit, int slotIdx, int flags, BOOL isFever);
    int selectKeeperSpecialCmd(Unit *unit, int slotIdx, int flags, BOOL isFever);
    BattleRuleInfo *getCurrentBattleInfo(void);
    int getFirstKickoffTeam(void);
    SMatchRuleConfig *getMatchRuleConfig(void);
    int getSpecialMatchRuleId(void);
    BOOL isMiniBattle(void);
    int getMapFieldId(const char *mapName);
    int countStartingUnits(int teamIdx, int positionMode);
    int countActiveTeamUnits(int teamIdx);
    BOOL hasCompanion(int teamIdx, u16 unitNo);
    int countCompanions(int teamIdx);
    int countTeamRosterUnits(int teamIdx);
    int countActiveStarters(int teamIdx);
    BOOL meetsRouteCondition(u8 condition, Unit **members, int count);
    void setRouteMatch(u16 matchNo);
    u16 getRouteMatch();
    int countInjuredTeamUnits(int teamIdx);
    u16 getTeamRosterUnitNo(int teamIdx, int posIdx);
    BOOL isWirelessBattleHost(void);
    BOOL isWirelessBattleClient(void);
    BOOL isUnitTeamHomeWear(Unit *unit);
    u8 isFormationReady(void);
    void applyUnitStatData(u16 unitIdx, SUnitStatData *statData);
    BOOL isUnitSaveCrcDisabled(void);
    void updateUnitSaveCrc(st_unit_save *save);
    void verifyUnitSaveCrc(st_unit_save *save);
    void equipUnitItemByNo(u16 unitNo, u16 itemId, int slot, BOOL flag);
    /* 0x02074854 */ u16 calcCRC16(void *data, u32 size);

    static void SetMinnaSortType(st_save_user *user, u8 sortType);
    static void SetPartyMemberMax(st_save_user *user, u8 maximum);
    static void SetRouteBattleCount(st_save_user *user, u16 count);
    static void SetMoney(st_save_user *user, int money);
    static void SetFriendshipPoints(st_save_user *user, int points);
    static void SetPlayTime(st_save_user *user, u32 frames);
    static void SetSaveSlotIdx(st_save_user *user, u8 slot);
    static void SetRightHand(st_save_user *saveUser, u8 rightHand);
    static void SetRpgTitleIdx(st_save_user *saveUser, s8 idx);

    u8 matchHeader[0x4C];
    SMatchTeamSetup matchTeams[2];
    u8 matchSettings[0x1D8];
    SGameRecord currentGame;
    BattleRuleInfo battleRuleInfo;
    u8 headerDataB[0x478];
    u16 routeMatchNo;
    u8 routeMatchSettings[10];
    SThinkActionData *actionTable;
    u8 tablePointers[0x18];
    SScoutSearchEntry *scoutSearchData;
    u8 scoutPadding[0x10];
    SMatchSnapshot *matchSnapshot;
    u8 matchBuffer[0x45];
    u8 matchReadyFlag;
    u8 readyBufferA[0x16];
    CDistanceMap *distanceMap;
    u8 readyBufferB[0x04];
    s16 unk868;
    u16 unk86A;
    u8 logicStateHead[0x13];
    u8 pkResetPendingFlag;
    u8 logicStateHeadPad;
    u8 teamFreezeFlags;
    u8 clearRestrictionFlags;
    u8 suppressTrapResultFlag;
    u8 consumeTpFlag;
    u8 ignoreMinPlayersFlag;
    u8 useCompanionLineup;
    u8 shootChainCutsceneFlag;
    u8 logicStateTailA[4];
    u8 formationReadyFlag;
    u8 logicStateTailB[3];
    u8 cameraViewMode;
};

extern CLogicThink gLogicThink;
