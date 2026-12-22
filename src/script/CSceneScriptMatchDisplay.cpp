// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
#include "CUtilGame.hpp"
#include "CThinkManager.hpp"
#include "GameData.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern const char gGoalNodeName[];
extern const char gGoalModelVariant2[];
extern const char gGoalModelVariant3[];
extern const char gGoalModelVariant4[];
extern const char gGoalMotionVariant2[];
extern const char gGoalMotionVariant3[];
extern const char gGoalMotionVariant4[];

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptStageGoal(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    int keeperSlot = -1;
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        if (argv[1].i != 1) {
            this->direction->setStageNodeVisible(0, gGoalNodeName, FALSE);
            const char *model = NULL;
            const char *motion = NULL;
            switch (argv[1].i) {
            case 2: model = gGoalModelVariant2; motion = gGoalMotionVariant2; break;
            case 3: model = gGoalModelVariant3; motion = gGoalMotionVariant3; break;
            case 4: model = gGoalModelVariant4; motion = gGoalMotionVariant4; break;
            }
            if (model != NULL) {
                event->variable[1].i = 16;
                this->direction->loadMapObject(event->variable[1].i, model, -1, 0, 0, 1);
                this->direction->loadMapObjectMotion(event->variable[1].i, motion, -1, 0);
            }
        }
        argv[0].i = argv[0].i == 1 ? GetUserTeamIdx() : GetUserTeamIdx() ^ 1;
        int team = argv[0].i;
        Unit *keeper = gUtilGame->findTeamGoalkeeper(team);
        if (keeper) {
            keeperSlot = keeper->companionIdx;
        }
        VecFx32 pos = {gPkSpotPos[team].x, gPkSpotPos[team].z, 0};
        if (team == 0) {
            if (gGameData.isWirelessMatch && GetUserTeamIdx() != GetTeamByWirelessId(0)) {
                pos.y = gFieldEnvData.fieldBounds[1];
                this->direction->setStageMapAt(0, &pos, keeperSlot, FX32_ONE, FX32_ONE, 1);
            } else {
                pos.y = gFieldEnvData.fieldBounds[3];
                this->direction->setStageMapAt(0, &pos, keeperSlot, FX32_ONE, FX32_ONE, 5);
            }
        } else {
            if (gGameData.isWirelessMatch && GetUserTeamIdx() != GetTeamByWirelessId(0)) {
                pos.y = gFieldEnvData.fieldBounds[3];
                this->direction->setStageMapAt(0, &pos, keeperSlot, FX32_ONE, FX32_ONE, 5);
            } else {
                pos.y = gFieldEnvData.fieldBounds[1];
                this->direction->setStageMapAt(0, &pos, keeperSlot, FX32_ONE, FX32_ONE, 1);
            }
        }
        if (event->variable[1].i == 0) {
            event->state = 3;
        } else {
            event->state++;
        }
        break;
    }
    case 1:
        if (this->direction->getMapObjectFlags(event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->startMapObject(event->variable[1].i);
        event->state++;
    case 2:
        if (!(this->direction->getMapObjectFlags(event->variable[1].i) & 2)) {
            break;
        }
        this->direction->setMapObjectPos(event->variable[1].i, 0, 0, 0, 0);
        this->direction->finishMapObjectMotionLoad(event->variable[1].i, event->variable[2].i);
        event->state++;
    case 3:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}
#else
extern fx32 gPkSpotPosY;
extern "C" void _Z14GetUserTeamIdxv(void);
extern "C" void _Z19GetTeamByWirelessIdi(void);
extern "C" void _ZN15CSceneDirection13loadMapObjectEiPKciiii(void);
extern "C" void _ZN15CSceneDirection13setStageMapAtEiP7VecFx32illi(void);
extern "C" void _ZN15CSceneDirection14startMapObjectEi(void);
extern "C" void _ZN15CSceneDirection15setMapObjectPosEillli(void);
extern "C" void _ZN15CSceneDirection17getMapObjectFlagsEi(void);
extern "C" void _ZN15CSceneDirection19loadMapObjectMotionEiPKcii(void);
extern "C" void _ZN15CSceneDirection19setStageNodeVisibleEiPKci(void);
extern "C" void _ZN15CSceneDirection25finishMapObjectMotionLoadEii(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
extern "C" void _ZN9CUtilGame18findTeamGoalkeeperEi(void);
asm BOOL CSceneScriptThread::scriptStageGoal(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x94
    add r10, sp, #0x14
    mov r9, r0
    mov r7, r2
    mov r5, #0
    mov r8, r1
    mov r0, r10
    mov r1, r5
    mov r2, #0x80
    mvn r4, #0
    bl MI_CpuFill8
    ldrsb r0, [r8, #0xb]
    cmp r0, #3
    addls pc, pc, r0, lsl #2
    b returnStatus
stageGoalStates:
    b prepareGoal
    b waitForModel
    b waitForMotion
    b finishGoal
prepareGoal:
    mov r0, r9
    mov r1, r8
    mov r2, r10
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r8, #4]
    ldr r0, [sp, #0x18]
    cmp r0, #1
    beq resolveGoalTeam
    ldr r0, [r9]
    ldr r2, =gGoalNodeName
    mov r1, r5
    mov r3, r5
    bl _ZN15CSceneDirection19setStageNodeVisibleEiPKci
    ldr r0, [sp, #0x18]
    cmp r0, #2
    beq selectGoalVariant2
    cmp r0, #3
    beq selectGoalVariant3
    cmp r0, #4
    ldreq r5, =gGoalModelVariant4
    ldreq r6, =gGoalMotionVariant4
    b loadGoalModel
selectGoalVariant2:
    ldr r5, =gGoalModelVariant2
    ldr r6, =gGoalMotionVariant2
    b loadGoalModel
selectGoalVariant3:
    ldr r5, =gGoalModelVariant3
    ldr r6, =gGoalMotionVariant3
loadGoalModel:
    cmp r5, #0
    mov r0, #1
    mov r11, #0
    beq resolveGoalTeam
    mov r1, #0x10
    str r1, [r8, #0x10]
    str r11, [sp]
    str r11, [sp, #4]
    str r0, [sp, #8]
    sub r10, r0, #2
    ldr r0, [r9]
    ldr r1, [r8, #0x10]
    mov r2, r5
    mov r3, r10
    bl _ZN15CSceneDirection13loadMapObjectEiPKciiii
    str r11, [sp]
    ldr r0, [r9]
    ldr r1, [r8, #0x10]
    mov r2, r6
    mov r3, r10
    bl _ZN15CSceneDirection19loadMapObjectMotionEiPKcii
resolveGoalTeam:
    ldr r0, [sp, #0x14]
    mov r5, #1
    cmp r0, #1
    bne useOppositeTeam
    bl _Z14GetUserTeamIdxv
    b findKeeper
useOppositeTeam:
    bl _Z14GetUserTeamIdxv
    eor r0, r0, #1
findKeeper:
    str r0, [sp, #0x14]
    ldr r0, =gUtilGame
    ldr r6, [sp, #0x14]
    ldr r0, [r0]
    mov r1, r6
    bl _ZN9CUtilGame18findTeamGoalkeeperEi
    cmp r0, #0
    ldrnesh r4, [r0, #0x94]
    ldr r2, [sp, #0x14]
    ldr r1, =gPkSpotPos
    ldr r0, =gPkSpotPosY
    ldr r1, [r1, r2, lsl #3]
    ldr r0, [r0, r2, lsl #3]
    str r1, [sp, #0xc]
    str r0, [sp, #0x10]
    cmp r6, #0
    bne checkOtherTeam
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq positionHomeGoal
    bl _Z14GetUserTeamIdxv
    mov r6, r0
    mov r0, #0
    bl _Z19GetTeamByWirelessIdi
    cmp r6, r0
    beq positionHomeGoal
    ldr r0, =gFieldEnvData
    mov r1, #0x1000
    ldr r0, [r0, #0xe0]
    str r0, [sp, #0x10]
    str r1, [sp]
    stmib sp, {r1, r5}
positionAwayGoal:
    ldr r0, [r9]
    add r2, sp, #0xc
    mov r1, #0
    mov r3, r4
    b placeStage
positionHomeGoal:
    ldr r0, =gFieldEnvData
    mov r1, #0x1000
    ldr r2, [r0, #0xe8]
    mov r0, #5
    str r2, [sp, #0x10]
    str r1, [sp]
    str r1, [sp, #4]
    str r0, [sp, #8]
    b prepareStagePosition
checkOtherTeam:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq positionOtherAwayGoal
    bl _Z14GetUserTeamIdxv
    mov r6, r0
    mov r0, #0
    bl _Z19GetTeamByWirelessIdi
    cmp r6, r0
    beq positionOtherAwayGoal
    ldr r0, =gFieldEnvData
    mov r1, #0x1000
    ldr r2, [r0, #0xe8]
    mov r0, #5
    str r2, [sp, #0x10]
    str r1, [sp]
    str r1, [sp, #4]
    str r0, [sp, #8]
    b positionAwayGoal
positionOtherAwayGoal:
    ldr r0, =gFieldEnvData
    mov r1, #0x1000
    ldr r0, [r0, #0xe0]
    str r0, [sp, #0x10]
    str r1, [sp]
    stmib sp, {r1, r5}
prepareStagePosition:
    ldr r0, [r9]
    add r2, sp, #0xc
    mov r3, r4
    mov r1, #0
placeStage:
    bl _ZN15CSceneDirection13setStageMapAtEiP7VecFx32illi
    ldr r0, [r8, #0x10]
    cmp r0, #0
    moveq r0, #3
    streqb r0, [r8, #0xb]
    ldrnesb r0, [r8, #0xb]
    addne r0, r0, #1
    strneb r0, [r8, #0xb]
    b returnStatus
waitForModel:
    ldr r0, [r9]
    ldr r1, [r8, #0x10]
    bl _ZN15CSceneDirection17getMapObjectFlagsEi
    tst r0, #0x10
    bne returnStatus
    ldr r0, [r9]
    ldr r1, [r8, #0x10]
    bl _ZN15CSceneDirection14startMapObjectEi
    ldrsb r0, [r8, #0xb]
    add r0, r0, #1
    strb r0, [r8, #0xb]
waitForMotion:
    ldr r0, [r9]
    ldr r1, [r8, #0x10]
    bl _ZN15CSceneDirection17getMapObjectFlagsEi
    tst r0, #2
    beq returnStatus
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    ldr r0, [r9]
    ldr r1, [r8, #0x10]
    mov r3, r2
    bl _ZN15CSceneDirection15setMapObjectPosEillli
    ldr r0, [r9]
    ldr r1, [r8, #0x10]
    ldr r2, [r8, #0x14]
    bl _ZN15CSceneDirection25finishMapObjectMotionLoadEii
    ldrsb r0, [r8, #0xb]
    add r0, r0, #1
    strb r0, [r8, #0xb]
finishGoal:
    ldrsb r0, [r8, #0xb]
    mov r1, #1
    strb r1, [r8, #0xa]
    add r0, r0, #1
    strb r0, [r8, #0xb]
returnStatus:
    cmp r7, #0
    ldrnesb r0, [r8, #0xa]
    strne r0, [r7]
    ldrsb r0, [r8, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x94
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CSceneScriptThread::scriptSeparateEncounterUnits(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (gUtilGame == NULL || !gUtilGame->isEventPlaying()) {
            gUtilGame->separateEncounterUnits(argv[0].i, argv[1].i);
        }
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

BOOL CSceneScriptThread::scriptShowEncounterPower(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->state++;
    case 1:
        event->variable[0].i -= this->deltaTime;
        if (event->variable[0].i > 0) {
            break;
        }
        this->direction->showEncounterPower(event->variable[1].i);
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptResetEncounterPower(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        event->variable[0].i -= this->deltaTime;
        if (event->variable[0].i > 0) {
            break;
        }
        this->direction->resetEncounterPower();
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptAdvanceEncounterPower(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        event->variable[0].i -= this->deltaTime;
        if (event->variable[0].i > 0) {
            break;
        }
        this->direction->advanceEncounterPower();
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptLoadGoalScoreboard(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->loadGoalScoreboard();
        event->state++;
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

BOOL CSceneScriptThread::scriptShowGoalScoreboard(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        event->variable[0].i -= this->deltaTime;
        if (event->variable[0].i > 0) {
            break;
        }
        this->direction->showGoalScoreboard();
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptReleaseGoalScoreboard(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        event->variable[0].i -= this->deltaTime;
        if (event->variable[0].i > 0) {
            break;
        }
        this->direction->releaseGoalScoreboard();
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptUpdateGoalScoreboard(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        event->variable[0].i -= this->deltaTime;
        if (event->variable[0].i > 0) {
            break;
        }
        this->direction->updateGoalScoreboard();
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptLoadTpGauge(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->loadTpGauge(argv[0].i);
        event->state++;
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

BOOL CSceneScriptThread::scriptShowTpGauge(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        event->variable[0].i -= this->deltaTime;
        if (event->variable[0].i > 0) {
            break;
        }
        this->direction->showTpGauge();
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptAdvanceSetPieceKick(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        this->direction->advanceSetPieceKick(event->variable[0].i);
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}
