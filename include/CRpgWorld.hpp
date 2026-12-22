#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

class CRpgWorld
{
public:
    void setPendingJoinUnit(int unitNo, int level);
    void getPendingJoinUnit(int *unitNo, int *level);
    BOOL pollMapReady(BOOL keep);
    void notifyEventEnd(void);
    void getScriptResult(int *kind, int *value);
    void setScriptResult(int kind, int value);
    const char *getCurrentMapName(void);
    char *setCaptionText(const char *text);
};

extern CRpgWorld gRpgWorld;
