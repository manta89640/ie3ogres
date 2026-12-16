#pragma once

// clang-format off
#include "playscreen/CMainPlayScreenBase.hpp"
// clang-format on

class CMainPlayScreenInit : public CMainPlayScreenBase
{
public:
    virtual ~CMainPlayScreenInit() {}
    virtual void updateKeys(u16 pressed, u16 held) {}
    virtual void updateTP(TPData *tp) {}
    virtual void init(void);
    virtual void update(BOOL param1);
    virtual void updateLate(void) {}
    virtual void close(void) {}

    void initMatchTeams(void);
};
