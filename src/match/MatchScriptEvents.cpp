// clang-format off
#include "CSceneScriptThread.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
// clang-format on

class CSceneDirection
{
public:
    void setMatchSceneFlag(BOOL enabled);
    void startMatchDialog(void);
    BOOL isMatchDialogDone(void);
    void closeMatchDialog(void);
};

BOOL CSceneScriptThread::scriptGetTacticsUserSide(SScriptEvent *event, s32 *result)
{
    int side = 1;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    STacticsState *state = gUtilGame->getActiveTacticsState();
    if (state != NULL && !IsUserTeam(state->getTeamIdx())) {
        side = 2;
    }
    if (result != NULL) {
        *result = side;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptIsDefenseTactics(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    STacticsCmdInfo *info = gLogicThink.getTacticsCmdInfo(argv[0].i);
    if (result != NULL) {
        int isDef;
        if (info != NULL) {
            isDef = (info->tacticsType == 2) ? 1 : 0;
        } else {
            isDef = 0;
        }
        *result = isDef;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptStartTacticsEvent(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    int teamIdx;
    if (argv[0].i == 1) {
        teamIdx = GetUserTeamIdx();
    } else {
        teamIdx = GetOpponentTeamIdx();
    }
    int tacticsId = argv[1].i;
    STacticsState *state = gUtilGame->allocTacticsState();
    state->teamIdx = (u8)teamIdx;
    state->tacticsId = (u8)tacticsId;
    int bit = 0;
    if (teamIdx == 0) {
        bit = 1;
    }
    state->stateFlags = (u8)(state->stateFlags | (1 << bit));
    state->activeFlag = 1;
    state->stateFlags |= 0x40;
    gUtilGame->setMatchEventMode(20);
    gUtilGame->setMatchPlayState(6);
    if (gLogicThink.getTacticsCmdInfo(tacticsId)->tacticsType == 1) {
        gUtilGame->setMatchActive(TRUE);
        gUtilGame->setMatchHudActive(2);
        gUtilGame->setTacticsUiHidden(TRUE);
        this->direction->setMatchSceneFlag(FALSE);
    }
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = event->complete;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptEndTacticsEvent(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    gUtilGame->setTacticsUiHidden(FALSE);
    gUtilGame->finishActiveTactics();
    this->direction->setMatchSceneFlag(FALSE);
    gUtilGame->setMatchEventMode(0);
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = event->complete;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptWaitMatchDialog(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArguments(event, argv);
    switch (event->state) {
    case 0:
        this->direction->startMatchDialog();
        event->state++;
        break;
    case 1:
        if (this->direction->isMatchDialogDone()) {
            this->direction->closeMatchDialog();
            s8 nextState = event->state + 1;
            event->complete = 1;
            event->state = nextState;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetEventCameraFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gUtilGame->setEventCameraFlag((argv[0].i != -1) ? 1 : 0);
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptIsEncountBothSpecial(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    EncountRecord *rec = gUtilGame->getCurrentEncountRecord();
    BOOL both = FALSE;
    if (rec->isAttackerSpecial() && rec->isDefenderSpecial()) {
        both = TRUE;
    }
    if (result != NULL) {
        *result = both;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetBallTeamShootFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    *result = gUtilGame->getShootTeamFlag(GetUnitTeamIdx(gBall.lastOwnerUnitIdx));
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetKeeperShootFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    int teamIdx = 0;
    s8 keeperIdx = gUtilGame->getCurrentShootRecord()->keeperIdx;
    if (keeperIdx >= 0) {
        teamIdx = GetUnitTeamIdx(keeperIdx);
    }
    *result = gUtilGame->getShootTeamFlag(teamIdx);
    return TRUE;
}

BOOL CSceneScriptThread::scriptIsPrevShootResult5(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    AntiShootRecord *rec;
    switch (gUtilGame->isEventPlaying()) {
    default:
        rec = gUtilGame->getAntiShootRecordBefore(1);
        break;
    case 0:
        rec = gUtilGame->getAntiShootRecordBefore(1);
        break;
    }
    u8 res = rec->resultType;
    if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0 && gUtilGame->isEventPlaying()) {
        res = (u8)gUtilGame->getShootResult();
    }
    BOOL isRes5 = (res == 5);
    if (result != NULL) {
        *result = isRes5;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetAntiShootOutcome(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    gUtilGame->isEventPlaying();
    AntiShootRecord *rec = gUtilGame->getCurrentAntiShootRecord();
    int outcome = 0;
    u8 res = rec->resultType;
    if (res == 0) {
        outcome = 0;
    } else if (res == 3) {
        outcome = 1;
    } else if (res == 4) {
        outcome = 2;
    }
    if (result != NULL) {
        *result = outcome;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetTeamTacticsState(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    int teamIdx;
    if (argv[0].i == 1) {
        teamIdx = GetUserTeamIdx();
    } else {
        teamIdx = GetOpponentTeamIdx();
    }
    if (argv[1].i < 0) {
        gUtilGame->clearTeamTactics(teamIdx, argv[2].i == 1);
    } else {
        gUtilGame->startTeamTactics(teamIdx, argv[1].i, argv[2].i == 1);
    }
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetDirectionFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    this->direction->setMatchSceneFlag(argv[0].i == 1);
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetEventUiFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gUtilGame->setEventReplayFlag(argv[0].i != 0);
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}
