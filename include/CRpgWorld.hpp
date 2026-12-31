#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

class CRpgWorld
{
public:
    void setPendingJoinUnit(int unitNo, int level);
    void getPendingJoinUnit(int *unitNo, int *level);
    int getScriptArgument(void);
    void setScriptResult(int kind, int value);
};

extern CRpgWorld gRpgWorld;
