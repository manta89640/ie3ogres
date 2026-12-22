// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneScriptManager.hpp"
#include "CSceneDirection.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptLoadSlot(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    int step = 1;
    switch (argv[0].i) {
    case 1:
        this->manager->requestUnloadSlot(1);
        this->manager->requestLoad(argv[0].i, 2, argv[1].i, 0);
        break;
    case 2:
    case 10:
        this->manager->requestUnloadSlot(argv[0].i);
        step = 0;
    case 3:
        this->manager->requestLoad(argv[0].i, 1, argv[1].i, step);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptReadChoice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    event->next = next;
    int choice = this->direction->getChoiceCursor();
    if (event->inst->id == 0x4020) {
        choice = choice == 0 ? TRUE : FALSE;
    }
    if (result != NULL) {
        *result = choice;
    }
    return TRUE;
}
