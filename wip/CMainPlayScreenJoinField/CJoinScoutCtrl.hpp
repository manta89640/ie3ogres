#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

class CJoinScoutCtrl
{
public:
    void getPendingJoinUnit(u32 *outUnitNo, u32 *outLevel);
};

extern CJoinScoutCtrl gScoutJoinCtrl;
