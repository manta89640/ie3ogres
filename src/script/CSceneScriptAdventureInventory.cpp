// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneScriptManager.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "CRpgWorld.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptGetItemCount(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int count = gLogicThink.getItemCount(argv[0].i);
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRemoveItem(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    if (!argv[1].i) {
        argv[1].i = 1;
    }
    int status = gLogicThink.removeItem(argv[0].i, argv[1].i, TRUE);
    if (result != NULL) {
        *result = status;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapCameraMode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapCameraMode(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetScriptFileCode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    s32 code = this->manager->getFileCode(argv[0].i);
    if (result != NULL) {
        *result = code;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapCameraOption(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapCameraOption(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMapCameraOption(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int option = gRpgWorld.getMapCameraOption();
    if (result != NULL) {
        *result = option;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetPartyMemberLimit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gUtilLogic->setPartyMemberLimit(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetPartyMemberLimit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int limit = gLogicThink.getPartyMemberLimit();
    if (result != NULL) {
        *result = limit;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptUseCompanionLineup(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gLogicThink.useCompanionLineup = argv[0].i != 0;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
