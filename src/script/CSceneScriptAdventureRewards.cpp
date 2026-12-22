// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneScriptManager.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "CTeamTacticsTable.hpp"
#include "GameData.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptUnloadEvent(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    this->manager->requestUnload(1, argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitLevel(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    int level = 0;
    if (unit != NULL) {
        level = unit->getSaveData()->lv;
    }
    if (result != NULL) {
        *result = level;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAssignUniformNumber(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    gUtilGame->assignUnitUniformNo(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetCompanionPosition(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    SCompanionRoster *roster = gLogicThink.getCompanionRoster(0);
    int slot = roster->findCompanionSlot(argv[0].i);
    BOOL found = FALSE;
    if (slot != -1) {
        roster->setCompanionPosition(slot, argv[1].i, TRUE);
        found = TRUE;
    }
    if (result != NULL) {
        *result = found;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMoney(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int money = gLogicThink.getMoney();
    if (result != NULL) {
        *result = money;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptAddMoney(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    s32 delta = argv[0].i;
    s32 balance = gGameData.saveGameData.userData.money_;
    CLogicThink::SetMoney(&gTeamTacticsTable, balance + delta);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}


BOOL CSceneScriptThread::scriptAddFriendshipPoints(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    s32 delta = argv[0].i;
    s32 balance = gGameData.saveGameData.userData.friendlyPoint_;
    CLogicThink::SetFriendshipPoints(&gTeamTacticsTable, balance + delta);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptGetTeamAverageLevel(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int level = gLogicThink.getTeamAverageLevel(0);
    if (result != NULL) {
        *result = level;
    }
    return TRUE;
}
