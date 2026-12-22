// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptSetSetupActive(SScriptEvent *event, s32 *result, BOOL active)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    *result = TRUE;
    this->setupActive = active;
    return TRUE;
}

BOOL CSceneScriptThread::scriptCreateNameplate(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        this->direction->createNameplate(argv[0].i, argv[1].i, argv[2].i);
        event->state = 1;
        break;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptShowNameplate(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            argv[3].i = 0;
        }
        this->direction->showNameplate(argv[0].i);
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptDestroyNameplate(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    this->direction->destroyNameplate();
    event->complete = TRUE;
    event->state++;
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}
