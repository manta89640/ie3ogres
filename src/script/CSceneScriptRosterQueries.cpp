// clang-format off
#include "CSceneScriptThread.hpp"
#include "CLogicThink.hpp"
#include "C2DAdventureLogic.hpp"
#include "GameData.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptGetSessionScriptValue(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int value = gGameData.sessionScriptValue;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptReturnZero(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    if (result != NULL) {
        *result = 0;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitSchool(SScriptEvent *event, s32 *result)
{
    st_unit_base base;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    if (!gLogicThink.getUnitBase(argv[0].i, &base)) {
        return FALSE;
    }
    int school = unit ? unit->getSaveData()->schoolNo : base.schoolNo;
    if (result != NULL) {
        *result = school;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCountCompanions(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int count = gLogicThink.countCompanions(0);
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptHasCompanion(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    BOOL present = gLogicThink.hasCompanion(0, argv[0].i);
    if (result != NULL) {
        *result = present;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetPartyActorUnitNo(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int slot = argv[0].i;
    CActor2D *actor = slot != 4 ? g2DAdventureLogic->getPartyActor(slot) : g2DAdventureLogic->getExtraPartyActor();
    int unitNo = 0;
    if (actor != NULL) {
        unitNo = actor->getUnitNo();
    }
    if (result != NULL) {
        *result = unitNo;
    }
    return TRUE;
}
