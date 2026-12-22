#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

class CLogicThink;
struct Unit;

struct FieldPos {
    fx32 x;
    fx32 z;
};

struct FieldSegment {
    FieldPos start;
    FieldPos end;

    void set(fx32 x1, fx32 z1, fx32 x2, fx32 z2)
    {
        start.x = x1;
        start.z = z1;
        end.x = x2;
        end.z = z2;
    }
};

BOOL IntersectFieldSegments(const FieldSegment *first, const FieldSegment *second, FieldPos *intersection);

u16 GetFieldSegmentAngle(const FieldSegment *segment);
BOOL IsAngleWithinSegmentSpan(fx32 x, fx32 z, u16 angle, const FieldSegment *segment);

struct FieldRect {
    fx32 minX;
    fx32 minZ;
    fx32 maxX;
    fx32 maxZ;
};

struct SBallSyncState {
    VecFx32 pos;
    fx32 targetX;
    fx32 targetZ;
    fx32 flightHeight;
    fx32 velY;
    s16 ownerUnitIdx;
    s16 lastOwnerUnitIdx;
    u16 moveAngle;
    u16 syncParam;
    u8 inFlight;
    u8 groundFlag;
    u8 bounceFlag;
    u8 flightPad;
    u8 noArcFlag;
    u8 stateFlags;
};

struct BallState {
    VecFx32 pos;
    VecFx32 prevPos;
    fx32 targetX;
    fx32 targetZ;
    FieldPos launchPos;
    FieldPos outOfBoundsPos;
    fx32 flightHeight;
    VecFx32 vel;
    fx32 flightTimer;
    int kickElapsedFrames;
    int ownerUnitIdx;
    int lastOwnerUnitIdx;
    u16 kickParam;
    u16 moveAngle;
    s16 spinAngleStep;
    u16 syncParam;
    u8 groundFlag;
    u8 bounceFlag;
    u8 noArcFlag;
    u8 stateFlags;
    u8 inFlight;
    u8 flightPad;
    u8 passFlag;
    u8 shootFlag;

    void setStateFlagBit(u8 mask, BOOL enable);
    void setShootFlagBit(u8 mask, BOOL enable);
    void setBallFlag10(BOOL enable);
    void setBallStopped(BOOL stopped);
    void setBallState(int state);
    void setBallArcHidden(BOOL enable);
    void setBallLocked(BOOL locked);
    void setBallFlag80(BOOL enable);
    void setShootFlag01(BOOL enable);
    void setShootFlag02(BOOL enable);
    void setShootFlag04(BOOL enable);
    void setShootFlag08(BOOL enable);
    void setShootFlag40(BOOL enable);
    BOOL isSameTeamAsLastOwner(int unitIdx);
    void setNoArcFlag(u8 flag);
    void loadSyncState(SBallSyncState *sync);
    int getCurrentOrLastOwnerIdx(void);
    void resetMotion(BOOL locked = TRUE)
    {
        targetX = (fx32)0x80000000;
        targetZ = (fx32)0x80000000;
        prevPos.x = pos.x;
        prevPos.y = pos.y;
        prevPos.z = pos.z;
        setBallStopped(TRUE);
        setBallLocked(locked);
        vel.x = 0;
        vel.y = 0;
        vel.z = 0;
        flightHeight = 0;
        flightTimer = 0;
        inFlight = 0;
        spinAngleStep = 0;
    }
    BOOL hasOwner(void) const { return ownerUnitIdx >= 0; }
    BOOL isStopped(void) const { return (stateFlags & 1) != 0; }
    BOOL isInSpecialState(void) const { return (stateFlags & 2) != 0; }
    BOOL isInFlight(void) const { return inFlight != 0; }
    BOOL hasCurveSpin(void) const { return (shootFlag & 0x40) != 0; }
};

extern BallState gBall;
extern FieldRect gGoalAreaAway;
extern FieldRect gGoalAreaHome;

const FieldRect *GetPenaltyArea(int teamIdx);
const FieldPos *GetGoalCenter(int teamIdx);
BOOL FieldRectContains(const FieldRect *rect, const FieldPos *pos);

class CThinkManager
{
public:
    CThinkManager();
    virtual ~CThinkManager();

    virtual BOOL shouldEndPeriod(int playState, int ballZone);
    virtual void clearUnits(void);
    virtual BOOL isSpecialRuleEnabled(void);
    virtual BOOL isDefaultRuleEnabled(void);
    virtual BOOL isSecondaryRuleEnabled(void);
    virtual BOOL isFullMatch(void);
    virtual BOOL isInPenaltyArea(int teamIdx, const FieldPos *pos);
    virtual BOOL isWithinGoalRange(int teamIdx, const FieldPos *pos, int percent);
    virtual BOOL clampOutsidePenaltyArea(int teamIdx, const FieldPos *pos, FieldPos *outPos);
    virtual BOOL isInGoalArea(int teamIdx, const FieldPos *pos);
    virtual BOOL isAttackingUnit(Unit *unit);
    virtual BOOL isAttackingTeam(int teamIdx);
    virtual void setLogicThink(CLogicThink *logicThink);

    void rebuildUnitTable(void);
    Unit *getUnitBySlot(int slot);
    Unit *getTeamUnit(int teamIdx, int memberIdx);

private:
    CLogicThink *logicThink;
    Unit *units[22];
};
