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

struct FieldRect {
    fx32 minX;
    fx32 minZ;
    fx32 maxX;
    fx32 maxZ;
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
    u8 physicsStateTail[0x04];
    int ownerUnitIdx;
    int lastOwnerUnitIdx;
    u16 kickParam;
    u16 moveAngle;
    s16 spinTimer;
    u8 spinPad[2];
    u8 groundFlag;
    u8 bounceFlag;
    u8 noArcFlag;
    u8 stateFlags;
    u8 inFlight;
    u8 flightPad;
    u8 passFlag;
    u8 shootFlag;

    void setBallStopped(BOOL stopped);
    void setBallState(int state);
    void setBallLocked(BOOL locked);
    void resetMotion(void)
    {
        targetX = (fx32)0x80000000;
        targetZ = (fx32)0x80000000;
        prevPos.x = pos.x;
        prevPos.y = pos.y;
        prevPos.z = pos.z;
        setBallStopped(TRUE);
        setBallLocked(TRUE);
        vel.x = 0;
        vel.y = 0;
        vel.z = 0;
        flightHeight = 0;
        flightTimer = 0;
        inFlight = 0;
        spinTimer = 0;
    }
    BOOL isInSpecialState(void) const { return (stateFlags & 2) != 0; }
    BOOL isInFlight(void) const { return inFlight != 0; }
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

    virtual BOOL isThinkDisabled(int arg1, int arg2);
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
