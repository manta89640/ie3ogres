#pragma once

#include <nitro.h>

#include "CUnitMan.hpp"
#include "cnvdat.h"

typedef enum {
    UNIT_PARAM_ELEMENT = 15,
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
} SLogicThink_7EC;

struct BattleRuleInfo {
    u8 conditions[0x20];
    char description[0x40];

    BOOL isSpecialRuleEnabled(void);
    BOOL isDefaultRuleEnabled(void);
    u8 getConditionType(int idx);
};

struct STeamData {
    st_team_info info;
    u8 members[0x100];
    u8 extra[0x20];
};

struct STacticsCmdInfo {
    u8 data[0x0E];
    u16 descStrIdx;
    u8 tail[0x04];
};

struct SItemData {
    char name[0x22];
    u16 iconId;
    u8 tail[0x08];
};

struct SCommandInfo {
    u8 category;
    u8 tpCost;
    u8 body[0x11];
    u8 chainFlags;
    u8 growthType;
    u8 tail[0x0F];
};

struct SThinkActionData {
    u8 actionHeader[0x12];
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
};

struct SUnitLearnCmd {
    u16 cmdId;
    u8 flags;
    u8 level;
};

struct SUnitStatData {
    u8 rawStats[0x2C];
    SUnitLearnCmd learnCmd[4];
    u8 tail[0x0C];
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
    int getMatchType(void);
    u16 getMatchFieldId(void);
    SCommandInfo *getCommandInfo(int cmdId);
    STacticsCmdInfo *getTacticsCmdInfo(u16 tacticsId);
    SItemData *getItemData(u16 itemId);
    int selectKeeperBaseCmd(Unit *unit, int randBit, int reserved);
    int selectBestUnitCmd(Unit *unit, int category, int arg3, int maxRange, int arg5);
    s8 getCommandActionOffset(int cmdId);
    u8 getUnitFormationPosType(Unit *unit);
    u8 findUnusedUniformNo(int teamIdx, BOOL useCached);
    int sortUnitIdList(u16 *unitIds, int count, int sortMode, BOOL ascending);
    BOOL getUnitBase(u16 unitNo, st_unit_base *out);
    BOOL getUnitStatData(u16 unitNo, SUnitStatData *out);
    void setUnitLevel(Unit *unit, int level, BOOL showMessage);
    int getUnitParam(Unit *unit, int param, int reserved);
    BOOL recruitUnit(int teamIdx, u16 unitNo, int positionIdx, u8 joinFlags, int level, bool silent);
    void FUN_0204eba0(void);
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
    u32 getWirelessSeed(void);
    u16 getMatchSeed(void);
    BattleRuleInfo *getCurrentBattleInfo(void);
    SMatchRuleConfig *getMatchRuleConfig(void);
    BOOL FUN_020731a4(void);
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

    u8 headerData[0x7D0];
    SThinkActionData *actionTable;
    u8 tablePointers[0x18];
    SLogicThink_7EC *unk7EC;
    u8 thinkBuffer[0x59];
    u8 matchReadyFlag;
    u8 readyBuffer[0x1E];
    s16 unk868;
    u16 unk86A;
    u8 logicStateHead[0x15];
    u8 teamFreezeFlags;
    u8 logicStateMid[5];
    u8 shootChainCutsceneFlag;
    u8 logicStateTail[8];
    u8 cameraViewMode;
};

extern CLogicThink gLogicThink;
