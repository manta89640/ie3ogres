// clang-format off
#include "CSceneScriptThread.hpp"
#include "cnvdat.h"
// clang-format on

extern u8 gTaisenRouteIndex;
extern st_save_match_result gTaisenRouteProgress[];

BOOL CSceneScriptThread::scriptSelectTaisenRoute(SScriptEvent *event, s32 *result)
{
    UScriptVariable args[32];
    MI_CpuFill8(args, 0, sizeof(args));
    event->next = evaluateArguments(event, args);
    int route = args[0].i;
    if (route >= 0 && route < 16)
        gTaisenRouteIndex = route;
    s8 nextState = event->state + 1;
    event->complete = TRUE;
    event->state = nextState;
    if (result)
        *result = TRUE;
    return TRUE;
}

BOOL CSceneScriptThread::scriptOpenTaisenRoute(SScriptEvent *event, s32 *result)
{
    UScriptVariable args[32];
    MI_CpuFill8(args, 0, sizeof(args));
    event->next = evaluateArguments(event, args);
    int route = args[0].i;
    if (route >= 0 && route < 16)
        gTaisenRouteProgress[route].opened = TRUE;
    s8 nextState = event->state + 1;
    event->complete = TRUE;
    event->state = nextState;
    if (result)
        *result = TRUE;
    return TRUE;
}

#pragma opt_rotateloops off
BOOL CSceneScriptThread::scriptCountTaisenRouteSRanks(SScriptEvent *event, s32 *result)
{
    int count = 0;
    UScriptVariable args[32];
    MI_CpuFill8(args, 0, sizeof(args));
    event->next = evaluateArguments(event, args);
    int route = args[0].i;
    if (route >= 0 && route < 16) {
        st_save_match_result progress = gTaisenRouteProgress[route];
        for (int i = 0; i < 33; ++i) {
            if ((u16)((progress.result_ary[i].battleData & 0x1c) >> 2) == 3)
                ++count;
        }
    }
    s8 nextState = event->state + 1;
    event->complete = TRUE;
    event->state = nextState;
    if (result)
        *result = count;
    return TRUE;
}
#pragma opt_rotateloops reset
