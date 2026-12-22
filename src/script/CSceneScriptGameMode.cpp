// clang-format off
#include "CSceneScriptThread.hpp"
#include "CPlayLoader.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptQueueGameMode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    gPlayLoader.setPendingMode((GameMode)argv[0].i);
    if (argv[1].i != 0) {
        this->manager->requestUnloadSlot(2);
        this->manager->requestLoad(2, 1, argv[1].i, 0);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
