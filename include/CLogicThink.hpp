#pragma once

#include <nitro.h>

#include "CUnitMan.hpp"
#include "cnvdat.h"

class CDistanceMap;

typedef enum {
    UNIT_PARAM_ELEMENT = 15,
    UNIT_PARAM_GP = 20,
    UNIT_PARAM_TP = 22,
    UNIT_PARAM_KICK = 30,
    UNIT_PARAM_BODY,
    UNIT_PARAM_GUARD,
    UNIT_PARAM_CONTROL,
    UNIT_PARAM_SPEED,
    UNIT_PARAM_GUTS,
    UNIT_PARAM_STAMINA,
} UnitParam;

struct ScoutSearchEntry {
    char nickname[16];
    char reading[18];
    u8 nameFlags;
    u8 category;
    u16 unitNo;
    u8 searchTier;
    u8 position;
    u8 area;
    u8 element;
    u8 scoutType;
    u8 flags;
};

struct BattleRuleInfo {
    u8 ruleHeader[5];
    u8 targetPosRule;
    u16 ruleFlags;
    u8 ruleBody[4];
    u8 maxTeamPlayers[2];
    u8 ruleTail[0x12];
    char description[0x40];

    BOOL isSpecialRuleEnabled(void);
    BOOL isDefaultRuleEnabled(void);
    BOOL isTeamKeeperRequired(int sideIdx);
    u8 getConditionType(int idx);
};

struct STeamData {
    st_team_info info;
    u8 members[0x100];
    u8 extra[0x20];
};

struct STacticsCmdInfo {
    u8 contextType;
    u8 zoneType;
    u8 tacticsType;
    s8 power;
    u16 tpCost;
    u8 body[0x08];
    u16 descStrIdx;
    u32 tacticsFlags;
};

struct SItemData {
    enum { Kit = 21 };
    char name[29];
    u8 category;
    u16 commandId;
    u16 price;
    u16 iconId;
    u8 tail[0x08];
};

struct STeamMatchStats {
    u8 statsHead[4];
    u16 dribbleWins;
    u16 blockWins;
    u8 statsTail[8];
};

struct SCommandInfo {
    u8 category;
    u8 tpCost;
    u8 reservedCostBytes[2];
    s16 baseTpCost;
    u8 skillBonus;
    u8 useCondition;
    u8 element;
    u8 deflectRate;
    u8 partnerCount;
    u8 partnerConditions[7];
    u8 catchType;
    u8 chainFlags;
    u8 growthType;
    u8 tail[0x0F];

    int calcEffectiveTpCost(Unit *unit);
};

struct SUnitActionPlan {
    u8 movement[0x1C];
    u16 queuedAction;
};

struct SThinkActionData {
    u16 actionId;
    u8 actionHeader[0x0C];
    u8 walkSpeedScale;
    u8 sprintSpeedScale;
    u8 actionMid[0x02];
    u16 flags;
    u8 actionTail[0x04];
};

struct SMatchRuleConfig {
    u8 ruleData[0x0E];
    u8 matchKind;
};

struct SCommandGrowthTable {
    u8 getInitialCount(u8 level);
};

struct STeamRoster {
    u16 unitIds[16];

    u16 getUnitNo(int slot);
    void swapSlots(int posA, int posB);
};

struct SWirelessTeamRoster {
    u8 data[0x20];

    void swapSlots(int posA, int posB);
};

struct SUnitLearnCmd {
    u16 cmdId;
    u8 level;
    u8 grade;
};

struct SEnergyGrowth {
    u16 level1;
    u16 level99;
    u8 curve;
    u8 reserved[3];
};

struct SStatGrowth {
    u8 level1;
    u8 level99;
    u8 curve;
    u8 reserved;
};

struct SUnitStatData {
    SEnergyGrowth gp;
    SEnergyGrowth tp;
    SStatGrowth stats[7];
    SUnitLearnCmd learnCmd[4];
    u16 statTotalCap;
    u8 aiRates[8];
    u8 limitBreakBit;
    u8 reserved;
};

class CLogicThink
{
public:
    BOOL FUN_0204ec3c(void);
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
    int getOpponentLevel(void);
    u16 getMatchFieldId(void);
    SCommandInfo *getCommandInfo(int cmdId);
    void markCommandSeen(int cmdId);
    int getSlotPartnerCount(Unit *unit, int slot);
    BOOL resolveCommandPartners(Unit *unit, int cmdId, u16 partners[2]);
    BOOL resolveSlotPartners(Unit *unit, int slot, u16 partners[2], BOOL onField);
    BOOL resolveStandardPartners(Unit *unit, int slot, u16 partners[2], BOOL onField);
    int checkCommandPartner(Unit *user, int command, Unit *candidate, BOOL onField, int role);
    int checkStandardPartner(Unit *user, int command, Unit *candidate, BOOL onField, int role);
    STacticsCmdInfo *getTacticsCmdInfo(u32 tacticsId);
    void setMatchRuleFlag(int val);
    void clearFieldEffectList(int arg1, int arg2);
    int buildTeamTacticsList(void *outBuf, int flag);
    s32 *getTeamTacticsBuffer(int teamIdx);
    SItemData *getItemData(u16 itemId);
    BOOL canReceiveMatchDrop(u16 itemId, int quantity);
    int selectKeeperBaseCmd(Unit *unit, int randBit, int reserved);
    int selectBestUnitCmd(Unit *unit, int category, int index, int flags, int isFever);
    s8 getCommandActionOffset(int cmdId);
    SUnitActionPlan *updateUnitStamina(Unit *unit);
    u8 getUnitFormationPosType(Unit *unit);
    u8 findUnusedUniformNo(int teamIdx, BOOL useCached);
    int sortUnitIdList(u16 *unitIds, int count, int sortMode, BOOL ascending);
    BOOL getUnitBase(u16 unitNo, st_unit_base *out);
    BOOL getUnitStatData(u16 unitNo, SUnitStatData *out);
    u8 statAtLevel(const SStatGrowth *growth, int level);
    u16 energyAtLevel(const SEnergyGrowth *growth, int level);
    void calculateBaseStats(Unit *unit, const SUnitStatData *data);
    void acceptTransferredTraining(Unit *unit);
    BOOL refreshUnitStats(Unit *unit, BOOL includeTeamGear, int *learned, int flags, SUnitStatData *data);
    void setUnitLevel(Unit *unit, int level, BOOL showMessage);
    int getUnitParam(Unit *unit, int param, int reserved);
    BOOL recruitUnit(int teamIdx, u16 unitNo, int positionIdx, u8 joinFlags, int level, bool silent);
    BOOL restoreSavedUnit(const st_unit_save *save, int slot, st_unit_base *base, SUnitStatData *stats);
    BOOL restoreStoryUnit(const st_unit_save *save, int slot, st_unit_base *base, SUnitStatData *stats);
    BOOL loadScoutIndex(void);
    void FUN_0206f1e0(void);
    void FUN_0206f244(void);
    /* 0x0206f77c */ void initLiveTalk(void);
    BOOL loadTeamData(u16 teamNo, STeamData *outData);
    /* 0x020715b4 */ void readUnitNo(void);
    SCommandGrowthTable *getCommandGrowthTable(u8 growthType);
    int getCommandGrowthBonus(const SCommandInfo *move, u8 useCount);
    u8 getCommandGrowthGrade(SCommandInfo *cmdInfo, u8 useCount);
    STeamRoster *getTeamRoster(int teamIdx);
    /* 0x0207249c */ st_team_info *getTeamInfo(int teamIdx);
    /* 0x020724b8 */ void updateKeys(u16 pressed, u16 held);
    u32 getWirelessSeed(void);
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
    SWirelessTeamRoster *getWirelessTeamRoster(int teamIdx);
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
    SMatchRuleConfig *getMatchRuleConfig(void);
    int getSpecialMatchRuleId(void);
    BOOL isMiniBattle(void);
    int countTeamRosterUnits(int teamIdx);
    int countInjuredTeamUnits(int teamIdx);
    u16 getTeamRosterUnitNo(int teamIdx, int posIdx);
    BOOL isWirelessBattleHost(void);
    BOOL isWirelessBattleClient(void);
    void applyUnitStatData(u16 unitIdx, SUnitStatData *statData);
    BOOL isUnitSaveCrcDisabled(void);
    void updateUnitSaveCrc(st_unit_save *save);
    void verifyUnitSaveCrc(st_unit_save *save);
    void equipUnitItemByNo(u16 unitNo, u16 itemId, int slot, BOOL flag);
    /* 0x02074854 */ u16 calcCRC16(void *data, u32 size);

    /* 0x02074784 */ static void SetRightHand(st_save_user *saveUser, u8 rightHand);
    /* 0x0207478c */ static void SetRpgTitleIdx(st_save_user *saveUser, s8 idx);

    u8 headerDataA[0x2EC];
    BattleRuleInfo battleRuleInfo;
    u8 headerDataB[0x484];
    SThinkActionData *actionTable;
    u8 tablePointers[0x0C];
    const s16 (*powerWeights)[16];
    u8 growthTables[8];
    ScoutSearchEntry *scoutIndex;
    u8 thinkBuffer[0x59];
    u8 matchReadyFlag;
    u8 readyBufferA[0x16];
    CDistanceMap *distanceMap;
    u8 readyBufferB[0x04];
    s16 unk868;
    u16 scoutCount;
    u8 logicStateHead[0x13];
    u8 pkResetPendingFlag;
    u8 logicStateHeadPad;
    u8 teamFreezeFlags;
    u8 logicStateMidA[2];
    u8 consumeTpFlag;
    u8 ignoreMinPlayersFlag;
    u8 logicStateMidB;
    u8 shootChainCutsceneFlag;
    u8 logicStateTailA[4];
    u8 formationReadyFlag;
    u8 logicStateTailB[3];
    u8 cameraViewMode;
};

extern CLogicThink gLogicThink;
