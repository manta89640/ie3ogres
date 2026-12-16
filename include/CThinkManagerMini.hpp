#pragma once

// clang-format off
#include "CThinkManager.hpp"
// clang-format on

class CThinkManagerMini : public CThinkManager
{
public:
    CThinkManagerMini();
    virtual ~CThinkManagerMini();

    virtual void clearUnits(void);
    virtual BOOL isFullMatch(void);
    virtual BOOL isAttackingUnit(Unit *unit);
    virtual BOOL isAttackingTeam(int teamIdx);
};
