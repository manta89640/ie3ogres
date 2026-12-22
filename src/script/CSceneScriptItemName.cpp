// clang-format off
#include "CSceneScriptThread.hpp"
#include "CLogicThink.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptRefreshParty(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    gLogicThink.rebuildPartyUnits();
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetItemName(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    SItemData *item = gLogicThink.getItemData(argv[0].i);
    char *name = item ? item->name : NULL;
    if (result != NULL) {
        *result = (s32)name;
    }
    return TRUE;
}
