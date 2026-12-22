// clang-format off
#include "CSceneScriptThread.hpp"
#include "CLogicThink.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptGetUnitNickname(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    if (!gLogicThink.getUnitBase(argv[0].i, &this->dialogueUnit)) {
        return FALSE;
    }
    u8 *name = this->dialogueUnit.nickname;
    if (result != NULL) {
        *result = (s32)name;
    }
    return TRUE;
}
