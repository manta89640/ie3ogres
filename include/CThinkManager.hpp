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
