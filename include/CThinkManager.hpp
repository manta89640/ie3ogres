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
    u8 stateData[0x48];
    int ownerUnitIdx;
    int lastOwnerUnitIdx;
    u8 moveData[0x0B];
    u8 stateFlags;
    u8 inFlight;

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
