// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptCreatePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        if (!this->direction->createPlayerModel(unit, sub, argv[2].i)) {
            event->complete = TRUE;
        }
        event->state++;
        break;
    case 1:
        if (this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishPlayerModelLoad(event->variable[0].i, event->variable[1].i);
        event->state++;
        break;
    case 2:
        if (this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 2) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptFreePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->releasePlayerModel(unit, sub);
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

BOOL CSceneScriptThread::scriptSetPlayerShadow(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerShadow(unit, sub, argv[2].i);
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

BOOL CSceneScriptThread::scriptSetPlayerShadowOffset(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerShadowOffset(event->variable[0].i, event->variable[1].i, argv[2].i, argv[3].i);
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

BOOL CSceneScriptThread::scriptMovePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerPos(event->variable[0].i, event->variable[1].i, argv[6].i,
                                      argv[2].fx, argv[3].fx, argv[4].fx, argv[5].i, 0);
        event->state++;
    case 1:
        if (!(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x100)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptRotatePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerRotationY(event->variable[0].i, event->variable[1].i, argv[2].fx, argv[3].i);
        event->state++;
    case 1:
        if (!(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x200)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptLoadPlayerMotion(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        int model = argv[2].i;
        event->variable[2].i = model;
        this->direction->loadPlayerMotion(event->variable[0].i, event->variable[1].i,
                                          this->resolveActCode(argv[3].i), model);
        event->state++;
        break;
    case 1:
        if (this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishPlayerMotionLoad(event->variable[0].i, event->variable[1].i, event->variable[2].i);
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
extern "C" void _ZN15CSceneDirection14getPlayerFlagsEii(void);
extern "C" void _ZN15CSceneDirection16loadPlayerMotionEiiii(void);
extern "C" void _ZN15CSceneDirection22finishPlayerMotionLoadEiii(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
asm BOOL CSceneScriptThread::scriptLoadPlayerMotion(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x84
    add r7, sp, #4
    mov r6, r0
    mov r5, r1
    mov r4, r2
    mov r0, r7
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r0, [r5, #0xb]
    cmp r0, #0
    beq beginLoad
    cmp r0, #1
    beq pollMotion
    b returnStatus
beginLoad:
    mov r0, r6
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [r6, #0x150]
    cmp r0, #0
    beq selectMotion
    ldr r0, [r6, #0x15c]
    cmp r0, #0
    beq returnStatus
selectMotion:
    ldr r0, [sp, #4]
    str r0, [r5, #0xc]
    ldr r0, [sp, #8]
    str r0, [r5, #0x10]
    ldr r0, [sp, #0xc]
    str r0, [r5, #0x14]
    ldr r3, [sp, #0x10]
    str r0, [sp]
    cmp r3, #0
    ldr r0, [r6]
    ldr r1, [r5, #0xc]
    ldr r2, [r5, #0x10]
    beq defaultAct
    b requestMotion
defaultAct:
    ldr r3, [r6, #0x13c]
requestMotion:
    bl _ZN15CSceneDirection16loadPlayerMotionEiiii
    ldrsb r0, [r5, #0xb]
    b advanceState
pollMotion:
    ldr r0, [r6]
    ldr r1, [r5, #0xc]
    ldr r2, [r5, #0x10]
    bl _ZN15CSceneDirection14getPlayerFlagsEii
    tst r0, #0x10
    bne returnStatus
    ldr r0, [r6]
    ldr r1, [r5, #0xc]
    ldr r2, [r5, #0x10]
    ldr r3, [r5, #0x14]
    bl _ZN15CSceneDirection22finishPlayerMotionLoadEiii
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
advanceState:
    add r0, r0, #1
    strb r0, [r5, #0xb]
returnStatus:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    ldrsb r0, [r5, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

BOOL CSceneScriptThread::scriptPlayPlayerClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->playPlayerClip(event->variable[0].i, event->variable[1].i, argv[2].c, argv[3].i);
        event->state++;
    case 1:
        if ((this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 4) ||
            !(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 8)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptWaitPlayerClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        event->wait = TRUE;
        event->state++;
    case 1:
        if ((this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 4) ||
            !(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 8)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptLoadBall(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->loadBallModel(slot, argv[1].i);
        event->state++;
        break;
    case 1:
        if (this->direction->getBallFlags(event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishBallModelLoad(event->variable[1].i);
        event->state++;
        break;
    case 2:
        if (this->direction->getBallFlags(event->variable[1].i) & 2) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}
