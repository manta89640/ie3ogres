// clang-format off
#include "CSceneScriptThread.hpp"
#include "CLogicThink.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptApplyMatchRecord(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    gLogicThink.applyGameRecord(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
