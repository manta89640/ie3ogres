#pragma once

#include <nitro.h>

#include "cnvdat.h"
#include "CThinkManager.hpp"

#define UNIT_COMPANIONS_NUMBER 4
#define UNIT_PARTY_NUMBER 100

typedef enum {
    GENDER_NONE,
    GENDER_MALE,
    GENDER_FEMALE,
} UnitGender;

typedef enum {
    BODYTYPE_NORMAL,
    BODYTYPE_LARGE,
    BODYTYPE_SMALL,
} UnitBodyType;

typedef struct {
    u8 teamNo;
    u8 type;
    u16 palette;
    u8 unk4;
    u8 unk5;
    u16 unk6;
    u8 unk8;
    u8 unk9;
    u8 unkA;
    u8 unkB;
} st_wear_set;
/* 0x02099f34 */ extern st_wear_set *gWearSetFile;

typedef struct {
    u8 unk0;
    u8 unk1;
    u8 unk2[0x2]; // pad?
    u16 unk4[2];
} st_shoes_info;
/* 0x02099ef8 */ extern st_shoes_info *gShoesInfoFile;

typedef struct {
    u8 fullname[28];
    u8 nickname[16];
    u8 furiganaName[32];

    u8 levelCurve;
    u8 schoolNo;
    u16 unitNo;
    union {
        u16 modelInfo[2];
        struct {
            u16 faceNo;
            u8 bodyNo;
            u8 skinType;
        };
    };
    union {
        u16 face2DInfo[2];
        struct {
            u16 faceNo2D;
            u16 facePal2D;
        };
    };
    u16 defaultWearNo;

    u8 gender;
    u8 age;
    u8 bodyType;
    u8 playerType;
    u16 roleFlags;
    u16 clubFlags;
    u8 element;
    u8 positionFlags;
    union {
        u8 flagsPair[2];
        struct {
            u8 recruitFlags;
            u8 extraFlags;
        };
    };
    u16 descriptionIdx; // multiply this value by 32 to get the offset of the player in unitbase.STR
} st_unit_base;

typedef struct {
    u16 st_max;
    u16 tp_max;
    s16 st_max_base;
    s16 tp_max_base;
    u8 stats[7];
    u8 base_stats[7];
    u8 statFlagsA;
    u8 cpuSubRule;
} st_unit_stats;

struct SVec2Fx32 {
    fx32 x;
    fx32 y;
};

typedef struct SUnitFieldPresence {
    union {
        VecFx32 pos;
        SVec2Fx32 waypointPos;
        FieldPos fieldPos;
    };
    fx32 animFrame;
    u16 animNo;
    u16 stateTimer;
    u16 stateTime;
    u16 flags;
    u16 angle;
    u8 direction;
    u8 dispDirection;
    u8 state;
    u8 motionNo;
    s8 actionParam;
    u8 padding;
} SUnitFieldPresence;

typedef struct SUnitThinkState {
    SVec2Fx32 targetPos;
    FieldPos aim;
    fx32 moveSpeed;
    fx32 displaySpeed;
    fx32 accelSpeed;
    u16 thinkAction;
    u16 stateLock;
    u16 actionSubState;
    s16 stunTimer;
    u16 moveTimer;
    s16 freezeTimer;
    union {
        u16 actionParamA;
        u16 interceptFrames;
    };
    u16 actionParamB;
    u8 thinkSlot;
    u8 stridePhase;
    s8 targetSlot;
    u8 motionComplete;
    u8 motionFlags[2];
    u16 forcedCmdId;
    SVec2Fx32 waypoints[10];
    u8 waypointIdx;
    u8 waypointCount;
    s16 finalWaypointIdx;
    u8 lockedCmdBits;
    u8 actionRepeatCount;
    u8 actionFlags;
    u8 tail[5];

    void init(BOOL resetFlag);
} SUnitThinkState;

typedef struct Unit {
    st_unit_base base;
    st_unit_save *save;
    union {
        st_unit_stats stats;
        struct {
            u8 statsPad[22];
            u8 statFlagsA;
            u8 cpuSubRule;
        };
    };
    SUnitFieldPresence *fieldPresence;
    SUnitThinkState *thinkState;
    u8 fieldRole;
    u16 statusFlags;
    u32 skillsFlags;
    s16 companionIdx;
    u8 uniformNo;

    fx32 getFieldX(void) const { return fieldPresence->pos.x; }
    fx32 getFieldZ(void) const { return fieldPresence->pos.y; }
    u16 getRawUnitId(void);
    u16 getUnitId(void);
    void setEnemyFlag(BOOL isEnemy);
    u8 getLevel(void);
    void setCurrentTp(s16 tp);
    s16 getCurrentTp(void);
    s16 getMaxTp(void);
    void setCurrentSt(s16 st);
    s16 getCurrentSt(void);
    s16 getMaxSt(void);
    u8 getStat(int statIdx);
    u8 getDefense(void);
    u8 getDribble(void);
    u8 getGuts(void);
    u8 getLuck(void);
    u8 getPass(void);
    u8 getShoot(void);
    u8 getSpeed(void);
    int getPositionType(void);
    int getRoleType(void);
    u8 getElement(void);
    u16 getItemId(int slot);
    int getExtraCmdCount(void);
    u16 getSpCmd(int slot);
    u16 getPartnerNo(int cmdSlot, int partnerSlot);
    BOOL setExtraSpCmd(int slot, u16 cmdId, BOOL allowOverwrite);
    BOOL learnSpCmd(u16 cmdId);
    BOOL removeExtraSpCmd(int slot);
    void setSpCmdPartners(int cmdSlot, u16 partner0, u16 partner1);
    int getSpCmdSlotUnused(int slot);
    int findSpCmdSlotUnused(u16 cmdId);
    BOOL addSpCmdUseCount(s16 cmdId, u8 delta, u8 *outSlot);
    BOOL willSpCmdEvolve(s16 cmdId, u8 slot, u8 delta);
    u8 findSpCmdSlot(s16 cmdId);
    void addLockFlags(u16 flags);
    void removeLockFlags(u16 flags);
    BOOL hasLockFlags(u16 flags);
    BOOL isLockFlag20(void);
    BOOL isLockFlag40(void);
    BOOL isLockFlag80(void);
    BOOL isLockFlag100(void);
    BOOL isLockFlag200(void);
    BOOL isLockFlag400(void);
    BOOL isLockFlag800(void);
    BOOL isLockFlag1000(void);
    void setWirelessAid(int aid);
    u16 getWirelessAid(void);
    int getActiveWirelessAid(void);
    u16 getTeamMatchId(void);
    int getTeamIdx(void);
    void setTeamIdx(int teamIdx);
    void setStatusFlags(u16 flags);
    void addStatusFlags(u16 flags);
    void removeStatusFlags(u16 flags);
    BOOL isActive(void);
    BOOL isStatusFlag2(void);
    BOOL isStatusFlag4(void);
    BOOL isOnField(void);
    BOOL isStatusFlag10(void);
    BOOL isHomeSide(void);
    BOOL isAwaySide(void);
    BOOL isGoalkeeper(void);
    BOOL isStatusFlag100(void);
    BOOL isStatusFlag200(void);
    BOOL isStatusFlag400(void);
    BOOL isStunned(void);
    BOOL isExemptFromTpCost(void);
    BOOL isFieldFlag20(void);
    void setGamesPlayed(int games);
    void incrementGamesPlayed(void);
    void setGoalsScored(int goals);
    void incrementGoalsScored(void);
    u8 getPositionIdx(int mode);
    u8 getHostPositionIdx(void);
    u8 getNormalPositionIdx(void);
    u8 getClientPositionIdx(void);
    void setPositionIdx(int posIdx, int mode);
    void setHostPositionIdx(int posIdx);
    void setNormalPositionIdx(int posIdx);
    void setClientPositionIdx(int posIdx);
    u8 getUniformNo(BOOL useCached);
    void setUniformNo(u8 uniformNo, BOOL cacheOnly);
    BOOL isActionLocked(void);
    BOOL canAct(void);
    void setThinkAction(int action);
    u16 getThinkAction(void);
    void setStunTimer(s16 timer);
    void clearWaypoints(void);
    void addFieldFlags(u16 flags);
    void removeFieldFlags(u16 flags);
    void setDirection(u8 dir, BOOL updateAngle);
    BOOL isFieldFlag4(void);
    BOOL isFieldFlag8(void);
    BOOL isFieldFlag1(void);
    BOOL isFieldFlag2(void);
    BOOL isFieldFlag10(void);
    BOOL isFieldFlag400(void);
    void setFieldState(u8 state, u16 duration);
    void flipFieldSide(void);
    s8 getFieldActionParam(void);
    void fullHeal(void);
    st_unit_save *getSaveData(void);
    BOOL hasNoSaveData(void);
} Unit;

class CUnitMan
{
public:
    CUnitMan();
    virtual ~CUnitMan();

    BOOL init(u16 count);
    void finalize(void);
    u16 getUnitCount(void);
    Unit *addUnit(s16 slotIdx, int teamIdx, u16 unitNo, int level);
    Unit *copyUnit(s16 slotIdx, Unit *srcUnit);
    void removeCompanion(int companionIdx);
    void clearAllUnits(void);
    void swapUnits(s16 slotA, s16 slotB);
    void moveUnit(s16 srcSlot, s16 dstSlot);
    Unit *getUnit(int slotIdx);
    Unit *findUnitByNo(u16 unitNo);
    s16 findEmptySlot(void);
    BOOL hasUnit(u16 unitNo, int teamIdx);
    st_unit_save *getSavesStart(void);
    BOOL isManagedSave(st_unit_save *save);
    void setCrc(int idx, u32 crc);
    u32 getCrc(int idx);
    u32 *getCrcs(void);
    void attachThinkStates(SUnitThinkState *states);
    void detachThinkStates(void);
    void attachFieldPresences(SUnitFieldPresence *presences);
    void detachFieldPresences(void);
    u16 getManagerFlags(void);
    void removeManagerFlags(u16 flags);
    void addManagerFlags(u16 flags);
    Unit *allocUnitSlot(void);
    void assignSaveSlot(Unit *unit);
    void releaseSaveSlot(Unit *unit);
    void assignThinkState(Unit *unit);
    void releaseThinkState(Unit *unit);
    void assignFieldPresence(Unit *unit);
    void releaseFieldPresence(Unit *unit);

private:
    Unit *units;
    Unit **companions;
    st_unit_save *savesStart;
    st_unit_save *savesEnd;
    u32 *crcs;
    u16 unitCount;
    u8 countPadding[2];
    SUnitFieldPresence *fieldPresence;
    SUnitThinkState *thinkStates;
    u16 managerFlags;
    u8 flagsPadding[2];
};

void UnitSaveSetExp(st_unit_save *save, u32 exp);
void UnitSaveSetUnitNo(st_unit_save *save, u16 unitNo);
void UnitSaveSetGoal(st_unit_save *save, u16 goal);
void UnitSaveSetGame(st_unit_save *save, u16 game);
void UnitSaveSetWearNo(st_unit_save *save, u16 wearNo);
void UnitSaveSetItemId(st_unit_save *save, int slot, u16 itemId);
void UnitSaveSetStMaxAdjust(st_unit_save *save, s16 adjust);
void UnitSaveSetTpMaxAdjust(st_unit_save *save, s16 adjust);
void UnitSaveSetPartnerNo(st_unit_save *save, int cmdSlot, int partnerSlot, u16 partnerNo);
void UnitSaveSetStCurrent(st_unit_save *save, s16 st);
void UnitSaveSetTpCurrent(st_unit_save *save, s16 tp);
void UnitSaveAddLockFlags(st_unit_save *save, u16 flags);
void UnitSaveRemoveLockFlags(st_unit_save *save, u16 flags);
void UnitSaveSetPartnersWirelessAid(st_unit_save *save, int aid);
void UnitSaveSetSpCmd(st_unit_save *save, int slot, u16 cmdId);
void UnitSaveSetSpCmdCnt(st_unit_save *save, int slot, u8 cnt);
void UnitSaveSetLv(st_unit_save *save, u8 lv);
void UnitSaveSetSchoolNo(st_unit_save *save, u8 schoolNo);
void UnitSaveSetShootAdjust(st_unit_save *save, s8 adjust);
void UnitSaveSetDribbleAdjust(st_unit_save *save, s8 adjust);
void UnitSaveSetDefenseAdjust(st_unit_save *save, s8 adjust);
void UnitSaveSetPassAdjust(st_unit_save *save, s8 adjust);
void UnitSaveSetSpeedAdjust(st_unit_save *save, s8 adjust);
void UnitSaveSetGutsAdjust(st_unit_save *save, s8 adjust);
void UnitSaveSetLuckAdjust(st_unit_save *save, s8 adjust);
void UnitSaveSetTeamIdx(st_unit_save *save, int teamIdx);
void UnitSaveSetPositionIdx(st_unit_save *save, int posIdx);
void UnitSaveSetUniformNo(st_unit_save *save, u8 uniformNo);
void UnitSaveSetLockFlg(st_unit_save *save, u16 lockFlg);
void UnitSaveSetHostPositionIdx(st_unit_save *save, int posIdx);
void UnitSaveSetTrainingCount(st_unit_save *save, u8 count);
void UnitSaveSetClientPositionIdx(st_unit_save *save, int posIdx);
void UnitSaveSetRateFlag(st_unit_save *save, u8 rateFlag);
void UnitSaveSetShootPercent(st_unit_save *save, u8 pct);
void UnitSaveSetPassPercent(st_unit_save *save, u8 pct);
void UnitSaveSetSkillPercent(st_unit_save *save, u8 pct);
void UnitSaveSetMovePercent(st_unit_save *save, u8 pct);
void UnitSaveClear(st_unit_save *save);
void UnitSaveCopy(st_unit_save *dst, const st_unit_save *src);

int GetUnitRoleType(Unit *unit);
u16 DirectionToAngle(u8 dir);
void FlipFieldPosition(void *pos);

Unit *GetUnit(int unitIdx);
int GetUnitTeamIdx(int unitIdx);
int GetUnitTeamIdx(Unit *unit);
int GetUserTeamIdx(void);
int GetOpponentTeamIdx(void);
int GetTeamByWirelessId(int aid);
int GetTeamPlayerCount(int teamIdx);
struct SUniformInfo {
    u8 header[0x0A];
    u8 kind;
};

BOOL IsLocalLinkMatch(void);
BOOL IsWirelessBattle(void);
extern CUnitMan *gActiveUnitMan;
extern CUnitMan gUnitMan;
extern void *gPalSkinFaceFile;
SUniformInfo *GetUniformInfo(u16 wearNo);
BOOL IsUserTeam(int teamIdx);
BOOL IsSameTeam(int unitIdxA, int unitIdxB);
BOOL IsFemaleVariantWear(int wearNo);
Unit *FindActiveUnitByNo(int unitNo, BOOL unused);
Unit *FindFieldUnitByRole(int teamIdx, int role, int arg2);
int GetUnitWearNo(Unit *unit, int defaultWearNo);
BOOL HasUniformColorVariants(int wearNo);
int GetTeamUnitWearType(st_team_info *teamInfo, Unit *unit);
int GetUnitPositionType(Unit *unit);
void ApplyUnitFaceSkinPalette(Unit *unit, void *plttData, void *palSkinFace);
