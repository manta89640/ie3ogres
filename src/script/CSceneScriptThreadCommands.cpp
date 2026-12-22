// clang-format off
#include "CSceneScriptThread.hpp"

#include <nitro.h>

#include "C3DFieldSprite.hpp"
#include "CRpgWorld.hpp"
#include "CSceneDirection.hpp"
#include "CSceneScriptData.hpp"
#include "CSceneScriptManager.hpp"
#include "CUtilGame.hpp"
#include "SceneParams.hpp"
#include "graphics.hpp"
#include "movieplayer.hpp"
// clang-format on

BOOL CSceneScriptThread::event_default(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;

    if (result) {
        *result = TRUE;
    }

    return TRUE;
}

BOOL CSceneScriptThread::requireUtilGame(SScriptEvent *event)
{
    if (gUtilGame != NULL) {
        return TRUE;
    }
    event->state++;
    event->complete = TRUE;
    return FALSE;
}

BOOL CSceneScriptThread::requireUtilLogic(SScriptEvent *event)
{
    if (gUtilLogic != NULL) {
        return TRUE;
    }
    event->state++;
    event->complete = TRUE;
    return FALSE;
}

BOOL CSceneScriptThread::event_1xxx_2xxx(SScriptEvent *event, s32 *result)
{
    s32 ret;
    UScriptVariable argv[32];

    switch (event->state) {
    case 0: {
        this->evaluateArgumentsClear(event, argv);
        SScriptInstruction *function = this->manager->findFunction(NULL, this->fileIdx, event->inst->id, &argv[0].i);
        if (function == NULL) {
            event->complete = TRUE;
            break;
        }
        event->call.thread = this->manager->getThread(-1, this->fileIdx);
        event->call.start = function;
        event->state++;
    }
    case 1:
        event->call.thread->start(this->direction, event->call.start, &argv[0].i);
        event->state++;
    case 2:
        if (this->skip) {
            event->call.thread->requestSkip();
        }
        if (event->call.thread->update()) {
            break;
        }
        event->state++;
    case 3:
        ret = event->call.thread->stop();
        event->call.thread->detach();
        event->state++;
        event->complete = TRUE;
        break;
    }

    if (result) {
        *result = ret;
    }

    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptCallExternal(SScriptEvent *event, s32 *result)
{
    s32 ret;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        int fileIdx = this->manager->loadScript(11, argv[0].i, argv[1].i, 1);
        if (fileIdx < 0) {
            event->complete = TRUE;
            break;
        }
        event->call.fileIdx = fileIdx;
        event->call.functionNo = argv[2].i;
        event->call.start = NULL;
        event->state++;
    }
    case 1: {
        if (!this->manager->isScriptReady(event->call.fileIdx)) {
            break;
        }
        this->evaluateArguments(event, argv);
        SScriptInstruction *function = this->manager->findFunction(event->call.start, event->call.fileIdx, argv[2].i, &argv[3].i);
        if (function == NULL) {
            this->manager->unloadScript(event->call.fileIdx);
            event->complete = TRUE;
            break;
        }
        event->call.thread = this->manager->getThread(-1, event->call.fileIdx);
        event->call.start = function;
        event->state++;
    }
    case 2:
        event->call.thread->start(this->direction, event->call.start, &argv[3].i);
        event->state++;
    case 3:
        if (this->skip) {
            event->call.thread->requestSkip();
        }
        if (!event->call.thread->update()) {
            event->state++;
        }
        break;
    case 4:
        ret = event->call.thread->stop();
        event->call.thread->detach();
        this->manager->unloadScript(event->call.fileIdx);
        event->state++;
        event->complete = TRUE;
        break;
    }

    if (result) {
        *result = ret;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread11requestSkipEv(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
extern "C" void _ZN18CSceneScriptThread4stopEv(void);
extern "C" void _ZN18CSceneScriptThread5startEP15CSceneDirectionP18SScriptInstructionPl(void);
extern "C" void _ZN18CSceneScriptThread6detachEv(void);
extern "C" void _ZN18CSceneScriptThread6updateEv(void);
extern "C" void _ZN19CSceneScriptManager10loadScriptEilli(void);
extern "C" void _ZN19CSceneScriptManager12findFunctionEP18SScriptInstructioniiPl(void);
extern "C" void _ZN19CSceneScriptManager12unloadScriptEi(void);
extern "C" void _ZN19CSceneScriptManager13isScriptReadyEi(void);
extern "C" void _ZN19CSceneScriptManager9getThreadEii(void);

asm BOOL CSceneScriptThread::scriptCallExternal(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x84
    add r5, sp, #4
    mov r9, r0
    mov r7, r2
    mov r4, #0
    mov r8, r1
    mov r0, r5
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r0, [r8, #0xb]
    cmp r0, #4
    addls pc, pc, r0, lsl #2
    b _020FFD80
_020FFC10:
    b _020FFC24
    b _020FFC7C
    b _020FFCFC
    b _020FFD1C
    b _020FFD4C
_020FFC24:
    mov r0, r9
    mov r1, r8
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r8, #4]
    mov r5, #1
    str r5, [sp]
    ldr r0, [r9, #4]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    mov r1, #0xb
    bl _ZN19CSceneScriptManager10loadScriptEilli
    cmp r0, #0
    strltb r5, [r8, #0xa]
    blt _020FFD80
    ldrsb r1, [r8, #0xb]
    str r0, [r8, #0x18]
    ldr r2, [sp, #0xc]
    add r0, r1, #1
    str r2, [r8, #0x1c]
    str r4, [r8, #0xc]
    strb r0, [r8, #0xb]
_020FFC7C:
    ldr r0, [r9, #4]
    ldr r1, [r8, #0x18]
    bl _ZN19CSceneScriptManager13isScriptReadyEi
    cmp r0, #0
    beq _020FFD80
    add r2, sp, #4
    mov r0, r9
    mov r1, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r1, [r8, #0xc]
    add r0, sp, #0x10
    str r0, [sp]
    ldr r0, [r9, #4]
    ldr r2, [r8, #0x18]
    ldr r3, [sp, #0xc]
    bl _ZN19CSceneScriptManager12findFunctionEP18SScriptInstructioniiPl
    movs r4, r0
    ldr r0, [r9, #4]
    bne _020FFCDC
    ldr r1, [r8, #0x18]
    bl _ZN19CSceneScriptManager12unloadScriptEi
    mov r0, #1
    strb r0, [r8, #0xa]
    b _020FFD80
_020FFCDC:
    ldr r2, [r8, #0x18]
    mvn r1, #0
    bl _ZN19CSceneScriptManager9getThreadEii
    ldrsb r1, [r8, #0xb]
    str r0, [r8, #0x10]
    str r4, [r8, #0xc]
    add r0, r1, #1
    strb r0, [r8, #0xb]
_020FFCFC:
    ldr r0, [r8, #0x10]
    ldr r1, [r9]
    ldr r2, [r8, #0xc]
    add r3, sp, #0x10
    bl _ZN18CSceneScriptThread5startEP15CSceneDirectionP18SScriptInstructionPl
    ldrsb r0, [r8, #0xb]
    add r0, r0, #1
    strb r0, [r8, #0xb]
_020FFD1C:
    ldr r0, [r9, #0x150]
    cmp r0, #0
    beq _020FFD30
    ldr r0, [r8, #0x10]
    bl _ZN18CSceneScriptThread11requestSkipEv
_020FFD30:
    ldr r0, [r8, #0x10]
    bl _ZN18CSceneScriptThread6updateEv
    cmp r0, #0
    ldreqsb r0, [r8, #0xb]
    addeq r0, r0, #1
    streqb r0, [r8, #0xb]
    b _020FFD80
_020FFD4C:
    ldr r0, [r8, #0x10]
    bl _ZN18CSceneScriptThread4stopEv
    mov r6, r0
    ldr r0, [r8, #0x10]
    bl _ZN18CSceneScriptThread6detachEv
    ldr r0, [r9, #4]
    ldr r1, [r8, #0x18]
    bl _ZN19CSceneScriptManager12unloadScriptEi
    ldrsb r1, [r8, #0xb]
    mov r0, #1
    strb r0, [r8, #0xa]
    add r0, r1, #1
    strb r0, [r8, #0xb]
_020FFD80:
    cmp r7, #0
    strne r6, [r7]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

BOOL CSceneScriptThread::scriptStartFunctionSlot(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    int slot = argv[0].i - 13;

    switch (event->state) {
    case 0: {
        SScriptEvent *slotEvent = this->manager->setFunctionSlot(slot, event, argv[2].i);
        if (slotEvent == NULL) {
            event->state++;
            event->complete = TRUE;
        } else {
            slotEvent->call.fileIdx = this->manager->loadScript(argv[0].i, 1, argv[1].i, 1);
            if (slotEvent->call.fileIdx < 0) {
                event->state++;
                event->complete = TRUE;
            } else {
                slotEvent->call.functionNo = 0x2000;
                slotEvent->call.start = NULL;
            }
        }
        event->state++;
        break;
    }
    case 1: {
        s32 count = 0;
        SScriptEvent *slotEvent = this->manager->getFunctionSlot(slot, &count);
        if (slotEvent == NULL) {
            event->state++;
            event->complete = TRUE;
            break;
        }
        if (!this->manager->isScriptReady(slotEvent->call.fileIdx)) {
            break;
        }
        s32 args = 0;
        slotEvent->call.start = this->manager->findFunction(slotEvent->call.start, slotEvent->call.fileIdx, slotEvent->call.functionNo, &args);
        if (slotEvent->call.start == NULL) {
            this->manager->unloadScript(slotEvent->call.fileIdx);
        } else {
            slotEvent->call.thread = this->manager->getThread(-1, slotEvent->call.fileIdx);
            slotEvent->call.thread->start(this->direction, slotEvent->call.start, &args);
        }
        event->state++;
        event->complete = TRUE;
        break;
    }
    }

    if (result) {
        *result = 0;
    }

    return TRUE;
}

BOOL CSceneScriptThread::scriptNoOperation(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;

    if (result) {
        *result = TRUE;
    }

    return TRUE;
}

BOOL CSceneScriptThread::scriptBlockBegin(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;

    SScriptEvent *end = this->findEventByNum(event, argv[1].i);
    event->variable[3].event = end;
    end->variable[1] = event->variable[1];
    event->variable[0].i = argv[0].i;
    event->next = event + 1;

    if (result) {
        *result = argv[0].i;
    }

    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptBlockEnd(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;

    event->variable[2].event = this->findEventReverseByNum(event, argv[1].i);
    SScriptEvent *owner = event->variable[1].event;
    event->variable[0].i = argv[0].i;
    if (owner == NULL) {
        event->next = event + 1;
    } else if ((owner->inst->id == 0x6009 || owner->inst->id == 0x600A) && owner->variable[3].i != 0) {
        owner->state = 1;
        SScriptEvent *cur;
        for (cur = owner; cur != event; cur++) {
            if (cur->complete) {
                cur->state = 0;
            }
            cur->complete = FALSE;
        }
        cur->state = 0;
        cur->complete = FALSE;
        event->next = event->variable[1].event;
    } else {
        event->next = event + 1;
    }

    this->labelCount = event->variable[0].i;
    MI_CpuFill8(&this->labels[event->variable[0].i + 1], 0, (8 - (event->variable[0].i + 1)) * sizeof(this->labels[0]));

    if (result) {
        *result = argv[0].i;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
extern "C" void _ZN18CSceneScriptThread21findEventReverseByNumEP12SScriptEventl(void);

asm BOOL CSceneScriptThread::scriptBlockEnd(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r8, r0
    mov r7, r1
    mov r6, r2
    mov r1, #0
    mov r0, r5
    mov r2, #0x80
    mov r4, r1
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r7
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r0, [r7, #0xb]
    mov r5, #1
    strb r5, [r7, #0xa]
    add r0, r0, #1
    strb r0, [r7, #0xb]
    ldr r2, [sp, #4]
    mov r0, r8
    mov r1, r7
    bl _ZN18CSceneScriptThread21findEventReverseByNumEP12SScriptEventl
    str r0, [r7, #0x14]
    ldr r0, [r7, #0x10]
    ldr r1, [sp]
    cmp r0, #0
    addeq r0, r7, #0x2c
    str r1, [r7, #0xc]
    streq r0, [r7, #4]
    beq _02100108
    ldr r1, [r0]
    ldrh r1, [r1, #4]
    add r1, r1, #0xf7
    add r1, r1, #0x9f00
    mov r1, r1, lsl #0x10
    mov r1, r1, lsr #0x10
    cmp r1, #1
    bhi _02100100
    ldr r1, [r0, #0x18]
    cmp r1, #0
    beq _02100100
    strb r5, [r0, #0xb]
    cmp r0, r7
    beq _021000F0
_021000D4:
    ldrsb r1, [r0, #0xa]
    cmp r1, #0
    strneb r4, [r0, #0xb]
    strb r4, [r0, #0xa]
    add r0, r0, #0x2c
    cmp r0, r7
    bne _021000D4
_021000F0:
    strb r4, [r0, #0xb]
    strb r4, [r0, #0xa]
    ldr r0, [r7, #0x10]
    b _02100104
_02100100:
    add r0, r7, #0x2c
_02100104:
    str r0, [r7, #4]
_02100108:
    ldr r3, [r7, #0xc]
    add r0, r8, #0x114
    add r2, r3, #1
    rsb r1, r2, #8
    add r0, r0, r2, lsl #2
    mov r2, r1, lsl #2
    mov r1, #0
    str r3, [r8, #0x17c]
    bl MI_CpuFill8
    cmp r6, #0
    ldrne r0, [sp]
    strne r0, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptGuard(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);

    int i;
    for (i = 0; i < event->inst->argc; i++) {
        if (argv[i].i == 0) {
            break;
        }
    }
    *result = i == event->inst->argc;

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptGuard(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r8, r0
    mov r4, r2
    mov r6, #0
    mov r7, r1
    mov r0, r5
    mov r1, r6
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r7
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r1, [r7]
    str r0, [r7, #4]
    ldrb r1, [r1, #6]
    cmp r1, #0
    ble _021001AC
_02100194:
    ldr r0, [r5, r6, lsl #2]
    cmp r0, #0
    beq _021001AC
    add r6, r6, #1
    cmp r6, r1
    blt _02100194
_021001AC:
    mov r0, #1
    cmp r6, r1
    movne r0, #0
    str r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

BOOL CSceneScriptThread::scriptIf(SScriptEvent *event, s32 *result)
{
    s32 value;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;

    SScriptEvent *begin = this->evaluateArguments(event, argv);
    begin->variable[1].event = event;
    this->executeEvent(begin, &value);

    SScriptEvent *cur = begin->next;
    event->variable[0].event = begin;
    event->variable[1].event = begin->variable[3].event;
    event->variable[3].i = argv[0].i;
    if (argv[0].i == 0) {
        for (; cur < begin->variable[3].event; cur++) {
            cur->complete = TRUE;
        }
        this->executeEvent(cur, &value);
        cur = cur->next;
    }
    event->next = cur;
    this->registerLabel(event);

    if (result) {
        *result = argv[0].i;
    }

    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptElse(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;

    SScriptEvent *next = this->evaluateArguments(event, argv);
    s32 skipped = FALSE;
    SScriptEvent *ifEvent = event[-1].variable[1].event;
    if ((ifEvent->complete && ifEvent->variable[3].i != 0) || (ifEvent->complete && ifEvent->state == 0)) {
        SScriptEvent *owner = next;
        if (next->inst->id != 0x6008) {
            owner = event;
        }
        while (next->inst->id != 0x6001) {
            next->complete = TRUE;
            next++;
        }
        next->variable[1].event = owner;
        this->executeEvent(next, &skipped);

        SScriptEvent *cur;
        for (cur = next->next; cur < next->variable[3].event; cur++) {
            cur->complete = TRUE;
        }
        this->executeEvent(cur, &skipped);
        next = cur->next;
        skipped = TRUE;
    } else if (next->inst->id == 0x6001) {
        next->variable[1].event = event;
    }
    event->next = next;

    if (result) {
        *result = skipped;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptElse(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x84
    add r9, sp, #4
    mov r6, r0
    mov r4, r2
    mov r8, #0
    mov r5, r1
    mov r0, r9
    mov r1, r8
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r1, [r5, #0xb]
    mov r7, #1
    mov r0, r6
    add r1, r1, #1
    strb r1, [r5, #0xb]
    mov r1, r5
    mov r2, r9
    strb r7, [r5, #0xa]
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r8, [sp]
    ldr r1, [r5, #-0x1c]
    mov r9, r0
    ldrsb r2, [r1, #0xa]
    cmp r2, #0
    beq _02100324
    ldr r0, [r1, #0x18]
    cmp r0, #0
    bne _02100338
_02100324:
    cmp r2, #0
    beq _021003C4
    ldrsb r0, [r1, #0xb]
    cmp r0, #0
    bne _021003C4
_02100338:
    ldr r1, [r9]
    ldr r0, =0x00006008
    ldrh r1, [r1, #4]
    mov r3, r9
    cmp r1, r0
    ldr r0, =0x00006001
    movne r3, r5
    cmp r1, r0
    beq _02100370
_0210035C:
    strb r7, [r9, #0xa]
    ldr r1, [r9, #0x2c]!
    ldrh r1, [r1, #4]
    cmp r1, r0
    bne _0210035C
_02100370:
    add r2, sp, #0
    mov r0, r6
    mov r1, r9
    str r3, [r9, #0x10]
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r8, [r9, #4]
    ldr r0, [r9, #0x18]
    cmp r8, r0
    bhs _021003A8
_02100394:
    strb r7, [r8, #0xa]
    ldr r0, [r9, #0x18]
    add r8, r8, #0x2c
    cmp r8, r0
    blo _02100394
_021003A8:
    add r2, sp, #0
    mov r0, r6
    mov r1, r8
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r9, [r8, #4]
    str r7, [sp]
    b _021003D8
_021003C4:
    ldr r1, [r9]
    ldr r0, =0x00006001
    ldrh r1, [r1, #4]
    cmp r1, r0
    streq r5, [r9, #0x10]
_021003D8:
    str r9, [r5, #4]
    cmp r4, #0
    ldrne r0, [sp]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptWhile(SScriptEvent *event, s32 *result)
{
    s32 value;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->wait = FALSE;
        event->state++;
    case 1: {
        SScriptEvent *begin = this->evaluateArguments(event, argv);
        begin->variable[1].event = event;
        event->variable[3].i = argv[0].i;
        this->executeEvent(begin, &value);

        SScriptEvent *cur = begin->next;
        event->variable[0].event = begin;
        event->variable[1].event = begin->variable[3].event;
        if (event->variable[3].i == 0) {
            for (; cur < begin->variable[3].event; cur++) {
                cur->complete = TRUE;
            }
            this->executeEvent(cur, &value);
            event->complete = TRUE;
        } else {
            event->next = cur;
        }
        event->state++;
        break;
    }
    }

    if (!event->complete) {
        this->registerLabel(event);
    }

    if (result) {
        *result = event->variable[3].i;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl(void);
extern "C" void _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptWhile(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x84
    mov r4, #0
    mov r7, r0
    mov r5, r2
    mov r6, r1
    add r0, sp, #4
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r0, [r6, #0xb]
    cmp r0, #0
    beq _0210043C
    cmp r0, #1
    beq _02100448
    b _021004E4
_0210043C:
    add r0, r0, #1
    strb r4, [r6, #9]
    strb r0, [r6, #0xb]
_02100448:
    add r2, sp, #4
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r4, r0
    str r6, [r4, #0x10]
    ldr r3, [sp, #4]
    add r2, sp, #0
    mov r0, r7
    mov r1, r4
    str r3, [r6, #0x18]
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r1, [r4, #4]
    ldr r0, [r6, #0x18]
    str r4, [r6, #0xc]
    ldr r2, [r4, #0x18]
    cmp r0, #0
    str r2, [r6, #0x10]
    bne _021004D4
    ldr r0, [r4, #0x18]
    cmp r1, r0
    bhs _021004B8
    mov r2, #1
_021004A4:
    strb r2, [r1, #0xa]
    ldr r0, [r4, #0x18]
    add r1, r1, #0x2c
    cmp r1, r0
    blo _021004A4
_021004B8:
    add r2, sp, #0
    mov r0, r7
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    mov r1, #1
    ldrsb r0, [r6, #0xb]
    strb r1, [r6, #0xa]
    b _021004DC
_021004D4:
    ldrsb r0, [r6, #0xb]
    str r1, [r6, #4]
_021004DC:
    add r0, r0, #1
    strb r0, [r6, #0xb]
_021004E4:
    ldrsb r0, [r6, #0xa]
    cmp r0, #0
    bne _021004FC
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent
_021004FC:
    cmp r5, #0
    ldrne r0, [r6, #0x18]
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptFor(SScriptEvent *event, s32 *result)
{
    s32 value;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0: {
        SScriptEvent *next = this->evaluateArguments(event, argv);
        event->variable[2].event = next;
        next->variable[1].event = event;
        *argv[0].p = argv[1].i - argv[3].i;
        event->wait = FALSE;
        event->state++;
    }
    case 1: {
        SScriptEvent *begin = this->evaluateArguments(event, argv);
        s32 *counter = argv[0].p;
        event->variable[3].i = TRUE;
        *counter += argv[3].i;
        if (argv[3].i >= 0) {
            if (*counter > argv[2].i) {
                event->variable[3].i = FALSE;
            }
        } else {
            if (*counter < argv[2].i) {
                event->variable[3].i = FALSE;
            }
        }
        this->executeEvent(begin, &value);

        SScriptEvent *cur = begin->next;
        event->variable[0].event = begin;
        event->variable[1].event = begin->variable[3].event;
        if (event->variable[3].i == 0) {
            for (; cur < begin->variable[3].event; cur++) {
                cur->complete = TRUE;
            }
            this->executeEvent(cur, &value);
            event->complete = TRUE;
        } else {
            event->next = cur;
        }
        event->state++;
        break;
    }
    }

    if (!event->complete) {
        this->registerLabel(event);
    }

    if (result) {
        *result = event->variable[3].i;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl(void);
extern "C" void _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptFor(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x84
    add r8, sp, #4
    mov r7, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r8
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r0, [r6, #0xb]
    cmp r0, #0
    beq _02100558
    cmp r0, #1
    beq _02100594
    b _02100674
_02100558:
    mov r0, r7
    mov r1, r6
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #0x14]
    str r6, [r0, #0x10]
    ldr r2, [sp, #8]
    ldr r1, [sp, #0x10]
    ldr r0, [sp, #4]
    sub r1, r2, r1
    str r1, [r0]
    ldrsb r0, [r6, #0xb]
    strb r4, [r6, #9]
    add r0, r0, #1
    strb r0, [r6, #0xb]
_02100594:
    add r2, sp, #4
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r3, [sp, #4]
    mov r1, #1
    str r1, [r6, #0x18]
    ldr r2, [r3]
    ldr r1, [sp, #0x10]
    mov r4, r0
    add r0, r2, r1
    str r0, [r3]
    ldr r0, [sp, #0x10]
    ldr r1, [r3]
    cmp r0, #0
    blt _021005E8
    ldr r0, [sp, #0xc]
    cmp r1, r0
    movgt r0, #0
    strgt r0, [r6, #0x18]
    b _021005F8
_021005E8:
    ldr r0, [sp, #0xc]
    cmp r1, r0
    movlt r0, #0
    strlt r0, [r6, #0x18]
_021005F8:
    add r2, sp, #0
    mov r0, r7
    mov r1, r4
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r1, [r4, #4]
    ldr r0, [r6, #0x18]
    str r4, [r6, #0xc]
    ldr r2, [r4, #0x18]
    cmp r0, #0
    str r2, [r6, #0x10]
    bne _02100664
    ldr r0, [r4, #0x18]
    cmp r1, r0
    bhs _02100648
    mov r2, #1
_02100634:
    strb r2, [r1, #0xa]
    ldr r0, [r4, #0x18]
    add r1, r1, #0x2c
    cmp r1, r0
    blo _02100634
_02100648:
    add r2, sp, #0
    mov r0, r7
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    mov r1, #1
    ldrsb r0, [r6, #0xb]
    strb r1, [r6, #0xa]
    b _0210066C
_02100664:
    ldrsb r0, [r6, #0xb]
    str r1, [r6, #4]
_0210066C:
    add r0, r0, #1
    strb r0, [r6, #0xb]
_02100674:
    ldrsb r0, [r6, #0xa]
    cmp r0, #0
    bne _0210068C
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent
_0210068C:
    cmp r5, #0
    ldrne r0, [r6, #0x18]
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptSwitch(SScriptEvent *event, s32 *result)
{
    s32 value;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;

    SScriptEvent *begin = this->evaluateArguments(event, argv);
    begin->variable[1].event = event;
    this->executeEvent(begin, &value);

    SScriptEvent *cur = begin->next;
    event->variable[0].event = begin;
    event->variable[1].event = begin->variable[3].event;
    this->registerLabel(event);
    event->variable[3].i = argv[0].i;
    value = 0;

    SScriptEvent *defaultCase = NULL;
    for (; cur < event->variable[1].event; cur++) {
        if (cur->inst->id == 0x600D && this->executeEvent(cur, &value) && value) {
            break;
        }
        if (cur->inst->id == 0x6011 && this->executeEvent(cur, &value) && value) {
            defaultCase = cur;
        }
    }
    if (cur >= event->variable[1].event) {
        cur = defaultCase;
    }

    SScriptEvent *next;
    if (cur != NULL) {
        for (next = event->variable[0].event; next < cur; next++) {
            next->complete = TRUE;
        }
    } else {
        SScriptEvent *skip;
        for (skip = event->variable[0].event; skip < event->variable[1].event; skip++) {
            skip->complete = TRUE;
        }
        this->executeEvent(skip, &value);
        next = skip->next;
    }
    event->next = next;

    if (result) {
        *result = value;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl(void);
extern "C" void _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptSwitch(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x84
    add r4, sp, #4
    mov r10, r0
    mov r11, r2
    mov r7, #0
    mov r9, r1
    mov r0, r4
    mov r1, r7
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r2, [r9, #0xb]
    mov r1, #1
    strb r1, [r9, #0xa]
    add r2, r2, #1
    strb r2, [r9, #0xb]
    mov r0, r10
    mov r1, r9
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r4, r0
    add r6, sp, #0
    str r9, [r4, #0x10]
    mov r0, r10
    mov r1, r4
    mov r2, r6
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r8, [r4, #4]
    mov r0, r10
    str r4, [r9, #0xc]
    ldr r2, [r4, #0x18]
    mov r1, r9
    str r2, [r9, #0x10]
    bl _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent
    ldr r0, [sp, #4]
    str r0, [r9, #0x18]
    str r7, [sp]
    ldr r0, [r9, #0x10]
    cmp r8, r0
    bhs _021007C0
    ldr r4, =0x00006011
    sub r5, r4, #4
_0210074C:
    ldr r0, [r8]
    ldrh r0, [r0, #4]
    cmp r0, r5
    bne _02100780
    mov r0, r10
    mov r1, r8
    mov r2, r6
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    cmp r0, #0
    beq _02100780
    ldr r0, [sp]
    cmp r0, #0
    bne _021007C0
_02100780:
    ldr r0, [r8]
    ldrh r0, [r0, #4]
    cmp r0, r4
    bne _021007B0
    mov r0, r10
    mov r1, r8
    mov r2, r6
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    cmp r0, #0
    ldrne r0, [sp]
    cmpne r0, #0
    movne r7, r8
_021007B0:
    ldr r0, [r9, #0x10]
    add r8, r8, #0x2c
    cmp r8, r0
    blo _0210074C
_021007C0:
    ldr r0, [r9, #0x10]
    cmp r8, r0
    movhs r8, r7
    cmp r8, #0
    beq _021007F8
    ldr r1, [r9, #0xc]
    cmp r1, r8
    bhs _02100830
    mov r0, #1
_021007E4:
    strb r0, [r1, #0xa]
    add r1, r1, #0x2c
    cmp r1, r8
    blo _021007E4
    b _02100830
_021007F8:
    ldr r4, [r9, #0xc]
    cmp r4, r0
    bhs _0210081C
    mov r1, #1
_02100808:
    strb r1, [r4, #0xa]
    ldr r0, [r9, #0x10]
    add r4, r4, #0x2c
    cmp r4, r0
    blo _02100808
_0210081C:
    add r2, sp, #0
    mov r0, r10
    mov r1, r4
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r1, [r4, #4]
_02100830:
    str r1, [r9, #4]
    cmp r11, #0
    ldrne r0, [sp]
    strne r0, [r11]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptBreak(SScriptEvent *event, s32 *result)
{
    s32 value;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;
    event->next = this->evaluateArguments(event, argv);

    if (argv[0].i != 0) {
        s32 depth;
        do {
            depth = --argv[0].i;
            SScriptEvent *label = this->labels[depth];
            if (label == NULL) {
                event->complete = TRUE;
                break;
            }
            u16 id = label->inst->id;
            if (id == 0x6009 || id == 0x600A || id == 0x600B || id == 0x6013 || id == 0x6014) {
                label->complete = TRUE;
                if (label->inst->id == 0x6009 || label->inst->id == 0x600A) {
                    label->variable[3].i = FALSE;
                }
                label->next = label->variable[1].event + 1;
                SScriptEvent *cur;
                for (cur = label; cur != label->variable[1].event; cur++) {
                    cur->complete = TRUE;
                }
                this->executeEvent(cur, &value);
                event->next = cur->next;
                break;
            }
        } while (depth != 0);
    }

    if (result) {
        *result = argv[0].i;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptBreak(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x84
    add r4, sp, #4
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r1, [r6, #0xb]
    mov r3, #1
    mov r0, r7
    add r2, r1, #1
    strb r2, [r6, #0xb]
    mov r1, r6
    mov r2, r4
    strb r3, [r6, #0xa]
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    ldr r0, [sp, #4]
    cmp r0, #0
    beq _02100988
    ldr r12, =0x00006009
    add r4, r12, #1
    add r3, r12, #2
    add r2, r12, #0xa
    add r0, r12, #0xb
_021008C0:
    ldr r1, [sp, #4]
    sub r8, r1, #1
    str r8, [sp, #4]
    add r1, r7, r8, lsl #2
    ldr r1, [r1, #0x114]
    cmp r1, #0
    moveq r0, #1
    streqb r0, [r6, #0xa]
    beq _02100988
    ldr lr, [r1]
    ldrh lr, [lr, #4]
    cmp lr, r12
    cmpne lr, r4
    cmpne lr, r3
    cmpne lr, r2
    beq _02100908
    cmp lr, r0
    bne _02100980
_02100908:
    mov r0, #1
    strb r0, [r1, #0xa]
    ldr r2, [r1]
    mov r4, r1
    ldrh r2, [r2, #4]
    add r2, r2, #0xf7
    add r2, r2, #0x9f00
    mov r2, r2, lsl #0x10
    mov r2, r2, lsr #0x10
    cmp r2, #1
    movls r2, #0
    strls r2, [r1, #0x18]
    ldr r2, [r1, #0x10]
    add r2, r2, #0x2c
    str r2, [r1, #4]
    ldr r2, [r1, #0x10]
    cmp r1, r2
    beq _02100964
_02100950:
    strb r0, [r4, #0xa]
    ldr r2, [r1, #0x10]
    add r4, r4, #0x2c
    cmp r4, r2
    bne _02100950
_02100964:
    add r2, sp, #0
    mov r0, r7
    mov r1, r4
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r0, [r4, #4]
    str r0, [r6, #4]
    b _02100988
_02100980:
    cmp r8, #0
    bne _021008C0
_02100988:
    cmp r5, #0
    ldrne r0, [sp, #4]
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptContinue(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;
    event->next = this->evaluateArguments(event, argv);

    if (argv[0].i != 0) {
        s32 depth;
        do {
            depth = --argv[0].i;
            SScriptEvent *label = this->labels[depth];
            u16 id = label->inst->id;
            if (id == 0x6009 || id == 0x600A) {
                label->state = 1;
                for (SScriptEvent *cur = label; cur != event; cur++) {
                    if (cur->complete) {
                        cur->state = 0;
                    }
                    cur->complete = FALSE;
                }
                event->state = 0;
                event->complete = FALSE;
                event->next = label;
                break;
            }
        } while (depth != 0);
    }

    if (result) {
        *result = argv[0].i;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptContinue(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r6, r0
    mov r5, r1
    mov r4, r2
    mov r0, r7
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r1, [r5, #0xb]
    mov r3, #1
    mov r0, r6
    add r2, r1, #1
    strb r2, [r5, #0xb]
    mov r1, r5
    mov r2, r7
    strb r3, [r5, #0xa]
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [sp]
    cmp r0, #0
    beq _02100A88
    ldr r0, =0x0000600A
    sub r1, r0, #1
_02100A08:
    ldr r2, [sp]
    sub r3, r2, #1
    str r3, [sp]
    add r2, r6, r3, lsl #2
    ldr r7, [r2, #0x114]
    ldr r2, [r7]
    ldrh r2, [r2, #4]
    cmp r2, r1
    beq _02100A34
    cmp r2, r0
    bne _02100A80
_02100A34:
    mov r0, #1
    mov r3, r7
    strb r0, [r7, #0xb]
    cmp r7, r5
    beq _02100A6C
    mov r1, #0
    mov r0, r1
_02100A50:
    ldrsb r2, [r7, #0xa]
    cmp r2, #0
    strneb r1, [r7, #0xb]
    strb r0, [r7, #0xa]
    add r7, r7, #0x2c
    cmp r7, r5
    bne _02100A50
_02100A6C:
    mov r0, #0
    strb r0, [r5, #0xb]
    strb r0, [r5, #0xa]
    str r3, [r5, #4]
    b _02100A88
_02100A80:
    cmp r3, #0
    bne _02100A08
_02100A88:
    cmp r4, #0
    ldrne r0, [sp]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptCase(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;
    event->next = this->evaluateArguments(event, argv);

    SScriptEvent *switchEvent = this->labels[argv[0].i - 1];
    if (switchEvent == NULL) {
        if (result) {
            *result = 0;
        }
        return FALSE;
    }
    if (switchEvent->inst->id != 0x600B) {
        if (result) {
            *result = 0;
        }
        return FALSE;
    }
    if (this->labelCount != argv[0].i) {
        if (result) {
            *result = 0;
        }
        return TRUE;
    }

    int i;
    for (i = 1; i < event->inst->argc; i++) {
        if (switchEvent->variable[3].i == argv[i].i) {
            break;
        }
    }

    if (result) {
        *result = i < event->inst->argc;
    }

    return TRUE;
}
#else
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptCase(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r9, r0
    mov r7, r2
    mov r4, #0
    mov r8, r1
    mov r0, r5
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r1, [r8, #0xb]
    mov r6, #1
    mov r0, r9
    add r1, r1, #1
    strb r1, [r8, #0xb]
    mov r1, r8
    mov r2, r5
    strb r6, [r8, #0xa]
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r8, #4]
    ldr r3, [sp]
    sub r0, r3, #1
    add r0, r9, r0, lsl #2
    ldr r2, [r0, #0x114]
    cmp r2, #0
    bne _02100B24
    add sp, sp, #0x80
    cmp r7, #0
    strne r4, [r7]
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02100B24:
    ldr r1, [r2]
    ldr r0, =0x0000600B
    ldrh r1, [r1, #4]
    cmp r1, r0
    beq _02100B4C
    add sp, sp, #0x80
    cmp r7, #0
    strne r4, [r7]
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02100B4C:
    ldr r0, [r9, #0x17c]
    cmp r0, r3
    beq _02100B6C
    add sp, sp, #0x80
    cmp r7, #0
    strne r4, [r7]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02100B6C:
    ldr r0, [r8]
    ldrb r3, [r0, #6]
    cmp r3, #1
    ble _02100B98
    ldr r1, [r2, #0x18]
_02100B80:
    ldr r0, [r5, r6, lsl #2]
    cmp r1, r0
    beq _02100B98
    add r6, r6, #1
    cmp r6, r3
    blt _02100B80
_02100B98:
    cmp r7, #0
    beq _02100BB0
    mov r0, #1
    cmp r6, r3
    movge r0, #0
    str r0, [r7]
_02100BB0:
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

BOOL CSceneScriptThread::scriptDefault(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;
    event->next = this->evaluateArguments(event, argv);

    if (result) {
        *result = this->labelCount == argv[0].i;
    }

    return TRUE;
}

BOOL CSceneScriptThread::scriptReturn(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->state++;
    event->complete = TRUE;
    event->next = this->evaluateArguments(event, argv);

    this->returnValue = argv[0].i;
    SScriptEvent *cur = this->events;
    for (int i = 0; i < this->eventCount; i++) {
        if (cur->state == 0) {
            cur->complete = TRUE;
        }
        cur++;
    }

    s32 value = argv[0].i;
    if (result) {
        *result = value;
    }

    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptTimeline(SScriptEvent *event, s32 *result)
{
    s32 value;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0: {
        event->wait = TRUE;
        event->variable[0].event = this->evaluateArguments(event, argv);
        event->variable[4].i = argv[0].i;
        event->variable[0].event->variable[1].event = event;
        this->executeEvent(event->variable[0].event, &value);
        SScriptEvent *begin = event->variable[0].event;
        event->variable[2].event = begin->next;
        event->variable[1].event = begin->variable[3].event;
        event->next = begin->variable[3].event + 1;
        event->state++;
    }
    case 1:
        if (!(this->fastForward && this->skip) && this->timelineClocks[0] < event->variable[4].i) {
            break;
        }
        this->timelineDepth++;
        this->timelineClocks[this->timelineDepth] = 0;
        event->state++;
    case 2:
        this->registerLabel(event);
        this->timelineClocks[this->timelineDepth] += this->deltaTime;
        event->variable[2].event = this->executeEvents(event->variable[2].event, event->variable[1].event);
        this->labelCount = event->variable[0].event->variable[0].i;
        if (event->variable[2].event < event->variable[1].event) {
            break;
        }
        event->state++;
    case 3:
        this->executeEvent(event->variable[1].event, &value);
        this->timelineDepth--;
        event->state++;
        event->complete = TRUE;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}
#else
extern "C" void _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl(void);
extern "C" void _ZN18CSceneScriptThread13executeEventsEP12SScriptEventS1_(void);
extern "C" void _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptTimeline(SScriptEvent *event, s32 *result)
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
    cmp r0, #3
    addls pc, pc, r0, lsl #2
    b _02100E64
_02100D1C:
    b _02100D2C
    b _02100D8C
    b _02100DD4
    b _02100E34
_02100D2C:
    mov r3, #1
    mov r0, r6
    mov r1, r5
    mov r2, r7
    strb r3, [r5, #9]
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #0xc]
    ldr r1, [sp, #4]
    add r2, sp, #0
    str r1, [r5, #0x1c]
    str r5, [r0, #0x10]
    ldr r1, [r5, #0xc]
    mov r0, r6
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r2, [r5, #0xc]
    ldrsb r0, [r5, #0xb]
    ldr r1, [r2, #4]
    str r1, [r5, #0x14]
    ldr r2, [r2, #0x18]
    add r0, r0, #1
    add r1, r2, #0x2c
    str r2, [r5, #0x10]
    str r1, [r5, #4]
    strb r0, [r5, #0xb]
_02100D8C:
    ldr r0, [r6, #0x14c]
    cmp r0, #0
    ldrne r0, [r6, #0x150]
    cmpne r0, #0
    bne _02100DB0
    ldr r1, [r6, #0x168]
    ldr r0, [r5, #0x1c]
    cmp r1, r0
    blt _02100E64
_02100DB0:
    ldr r0, [r6, #0x180]
    mov r1, #0
    add r0, r0, #1
    str r0, [r6, #0x180]
    add r0, r6, r0, lsl #2
    str r1, [r0, #0x168]
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    strb r0, [r5, #0xb]
_02100DD4:
    mov r0, r6
    mov r1, r5
    bl _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent
    ldr r3, [r6, #0x180]
    add r12, r6, #0x168
    ldr r2, [r12, r3, lsl #2]
    ldr r1, [r6, #0x178]
    mov r0, r6
    add r1, r2, r1
    str r1, [r12, r3, lsl #2]
    ldr r1, [r5, #0x14]
    ldr r2, [r5, #0x10]
    bl _ZN18CSceneScriptThread13executeEventsEP12SScriptEventS1_
    ldr r1, [r5, #0xc]
    str r0, [r5, #0x14]
    ldr r0, [r1, #0xc]
    str r0, [r6, #0x17c]
    ldr r1, [r5, #0x14]
    ldr r0, [r5, #0x10]
    cmp r1, r0
    blo _02100E64
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    strb r0, [r5, #0xb]
_02100E34:
    ldr r1, [r5, #0x10]
    add r2, sp, #0
    mov r0, r6
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r0, [r6, #0x180]
    mov r1, #1
    sub r0, r0, #1
    str r0, [r6, #0x180]
    ldrsb r0, [r5, #0xb]
    strb r1, [r5, #0xa]
    add r0, r0, #1
    strb r0, [r5, #0xb]
_02100E64:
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

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptAtFrame(SScriptEvent *event, s32 *result)
{
    s32 value;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0: {
        event->wait = FALSE;
        this->atFrameCount++;
        event->variable[0].event = this->evaluateArguments(event, argv);
        event->variable[4].i = argv[0].i;
        event->variable[5].i = this->atFrameCount;
        event->variable[0].event->variable[1].event = event;
        this->executeEvent(event->variable[0].event, &value);
        SScriptEvent *begin = event->variable[0].event;
        event->variable[2].event = begin->next;
        event->variable[1].event = begin->variable[3].event;
        event->next = begin->variable[3].event + 1;
        event->state++;
    }
    case 1:
        if (!(this->fastForward && this->skip) && this->timelineClocks[this->timelineDepth] < event->variable[4].i) {
            break;
        }
        event->state++;
    case 2: {
        this->registerLabel(event);
        s32 prevId = this->activeAtFrameId;
        this->activeAtFrameId = event->variable[5].i;
        event->variable[2].event = this->executeEvents(event->variable[2].event, event->variable[1].event);
        this->activeAtFrameId = prevId;
        this->labelCount = event->variable[0].event->variable[0].i;
        if (event->variable[2].event < event->variable[1].event) {
            break;
        }
        event->state++;
    }
    case 3:
        this->executeEvent(event->variable[1].event, &value);
        event->complete = TRUE;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}
#else
extern "C" void _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl(void);
extern "C" void _ZN18CSceneScriptThread13executeEventsEP12SScriptEventS1_(void);
extern "C" void _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);

asm BOOL CSceneScriptThread::scriptAtFrame(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x84
    add r4, sp, #4
    mov r7, r0
    mov r5, r2
    mov r8, #0
    mov r6, r1
    mov r0, r4
    mov r1, r8
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r0, [r6, #0xb]
    cmp r0, #3
    addls pc, pc, r0, lsl #2
    b _02100FEC
_02100EC4:
    b _02100ED4
    b _02100F44
    b _02100F7C
    b _02100FD4
_02100ED4:
    strb r8, [r6, #9]
    ldr r1, [r7, #0x188]
    mov r0, r7
    add r3, r1, #1
    mov r1, r6
    mov r2, r4
    str r3, [r7, #0x188]
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #0xc]
    ldr r1, [sp, #4]
    add r2, sp, #0
    str r1, [r6, #0x1c]
    ldr r1, [r7, #0x188]
    str r1, [r6, #0x20]
    str r6, [r0, #0x10]
    ldr r1, [r6, #0xc]
    mov r0, r7
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    ldr r2, [r6, #0xc]
    ldrsb r0, [r6, #0xb]
    ldr r1, [r2, #4]
    str r1, [r6, #0x14]
    ldr r2, [r2, #0x18]
    add r0, r0, #1
    add r1, r2, #0x2c
    str r2, [r6, #0x10]
    str r1, [r6, #4]
    strb r0, [r6, #0xb]
_02100F44:
    ldr r0, [r7, #0x14c]
    cmp r0, #0
    ldrne r0, [r7, #0x150]
    cmpne r0, #0
    bne _02100F70
    ldr r1, [r7, #0x180]
    ldr r0, [r6, #0x1c]
    add r1, r7, r1, lsl #2
    ldr r1, [r1, #0x168]
    cmp r1, r0
    blt _02100FEC
_02100F70:
    ldrsb r0, [r6, #0xb]
    add r0, r0, #1
    strb r0, [r6, #0xb]
_02100F7C:
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread13registerLabelEP12SScriptEvent
    ldr r4, [r7, #0x184]
    ldr r1, [r6, #0x20]
    mov r0, r7
    str r1, [r7, #0x184]
    ldr r1, [r6, #0x14]
    ldr r2, [r6, #0x10]
    bl _ZN18CSceneScriptThread13executeEventsEP12SScriptEventS1_
    str r0, [r6, #0x14]
    str r4, [r7, #0x184]
    ldr r0, [r6, #0xc]
    ldr r0, [r0, #0xc]
    str r0, [r7, #0x17c]
    ldr r1, [r6, #0x14]
    ldr r0, [r6, #0x10]
    cmp r1, r0
    blo _02100FEC
    ldrsb r0, [r6, #0xb]
    add r0, r0, #1
    strb r0, [r6, #0xb]
_02100FD4:
    ldr r1, [r6, #0x10]
    add r2, sp, #0
    mov r0, r7
    bl _ZN18CSceneScriptThread12executeEventEP12SScriptEventPl
    mov r0, #1
    strb r0, [r6, #0xa]
_02100FEC:
    cmp r5, #0
    ldrnesb r0, [r6, #0xa]
    strne r0, [r5]
    ldrsb r0, [r6, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x84
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

BOOL CSceneScriptThread::scriptNative(SScriptEvent *event, s32 *result)
{
    if (event->state == 0) {
        MI_CpuFill8(event->variable, 0, sizeof(event->variable));
        event->next = this->evaluateArguments(event, event->variable);
        event->state++;
    }

    event->variable[0].native(event);

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptWait(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        if (argv[0].i < 0 && argv[1].i == 0) {
            argv[1].i = 0x2F0F;
        }
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->wait = TRUE;
        event->state++;
    case 1:
        if (event->variable[1].i != 0 && (this->direction->heldKeys & event->variable[1].i)) {
            event->variable[0].i = 0;
        }
        if (event->variable[0].i >= 0) {
            event->variable[0].i -= this->deltaTime;
            if (event->variable[0].i <= 0) {
                event->complete = TRUE;
                event->state++;
            }
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptDebugPrint(SScriptEvent *event, s32 *result)
{
    char message[256];
    char line[256];
    UScriptVariable argv[32];

    switch (event->state) {
    case 0:
        event->next = this->evaluateArgumentsClear(event, argv);
        sprintf(message, argv[0].c, argv[1].i, argv[2].i, argv[3].i, argv[4].i, argv[5].i, argv[6].i, argv[7].i, argv[8].i,
                argv[9].i, argv[10].i, argv[11].i, argv[12].i, argv[13].i, argv[14].i, argv[15].i);
        sprintf(line, "SCRIPT PRINT[ %s ]\n", message);
        event->wait = TRUE;
        event->state++;
    case 1:
        event->state++;
        event->complete = TRUE;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}
#else
extern "C" void _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable(void);
extern char gScriptPrintFormat[];

asm BOOL CSceneScriptThread::scriptDebugPrint(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #0x2b4
    mov r5, r1
    ldrsb r3, [r5, #0xb]
    mov r4, r2
    cmp r3, #0
    beq _021011CC
    cmp r3, #1
    beq _0210127C
    b _02101290
_021011CC:
    add r2, sp, #0x234
    bl _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [sp, #0x240]
    add r6, sp, #0x34
    str r0, [sp]
    ldr r1, [sp, #0x244]
    mov r0, r6
    str r1, [sp, #4]
    ldr r1, [sp, #0x248]
    str r1, [sp, #8]
    ldr r1, [sp, #0x24c]
    str r1, [sp, #0xc]
    ldr r1, [sp, #0x250]
    str r1, [sp, #0x10]
    ldr r1, [sp, #0x254]
    str r1, [sp, #0x14]
    ldr r1, [sp, #0x258]
    str r1, [sp, #0x18]
    ldr r1, [sp, #0x25c]
    str r1, [sp, #0x1c]
    ldr r1, [sp, #0x260]
    str r1, [sp, #0x20]
    ldr r1, [sp, #0x264]
    str r1, [sp, #0x24]
    ldr r1, [sp, #0x268]
    str r1, [sp, #0x28]
    ldr r1, [sp, #0x26c]
    str r1, [sp, #0x2c]
    ldr r1, [sp, #0x270]
    str r1, [sp, #0x30]
    ldr r1, [sp, #0x234]
    ldr r2, [sp, #0x238]
    ldr r3, [sp, #0x23c]
    bl sprintf
    ldr r1, =gScriptPrintFormat
    add r0, sp, #0x134
    mov r2, r6
    bl sprintf
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #9]
    add r0, r0, #1
    strb r0, [r5, #0xb]
_0210127C:
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    add r0, r0, #1
    strb r0, [r5, #0xb]
_02101290:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    ldrsb r0, [r5, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x2b4
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

BOOL CSceneScriptThread::scriptFadeIn(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        argv[1].i = 0;
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        if (argv[1].i == 0) {
            argv[1].i = 8;
        }
        this->direction->fadeIn(argv[0].i, argv[1].i);
        event->state++;
    case 1:
        if (!this->direction->isFading()) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptFadeOut(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        argv[1].i = 0;
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        if (argv[1].i == 0) {
            argv[1].i = 8;
        }
        this->direction->fadeOut(argv[0].i, argv[1].i);
        event->state++;
    case 1:
        if (!this->direction->isFading()) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (event->complete) {
        return TRUE;
    }

    if (result) {
        *result = event->complete;
    }

    return FALSE;
}

BOOL CSceneScriptThread::scriptWaitBrightness(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);

    s32 brightness;
    // the original clears 8 bytes here, which also zeroes argv[0]
    MI_CpuFill8(&brightness, 0, sizeof(UScriptVariable) * 2);

    BOOL done = TRUE;
    switch (argv[0].i) {
    case 0:
        if (Graphics::IsAnyScreenBrightAdjusted()) {
            done = FALSE;
        }
        break;
    case 1:
        if (Graphics::IsMainBrightAdjusted()) {
            done = FALSE;
        }
        break;
    case 2:
        if (Graphics::IsSubBrightAdjusted()) {
            done = FALSE;
        }
        break;
    }
    if (done) {
        event->complete = TRUE;
    }

    if (result) {
        *result = TRUE;
    }

    return TRUE;
}

BOOL CSceneScriptThread::scriptRequestScreen(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->requestScreen(argv[0].i, argv[1].i);
        gSceneParams.scriptScreenActive = TRUE;
        event->state++;
        break;
    case 1:
        if (this->direction->isScreenRequestDone()) {
            gSceneParams.scriptScreenActive = FALSE;
            event->state++;
            event->complete = TRUE;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptWaitScreenRequest(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->wait = TRUE;
        event->state++;
        break;
    case 1:
        if (this->direction->isScreenRequestDone()) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptWaitMapTransition(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->wait = TRUE;
        event->state++;
        break;
    case 1:
        if (gRpgWorld.pollMapReady(FALSE)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptReturnToPlayScene(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->requestPlayScene();
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSwitchSceneBlack(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        Graphics::FadeMainBlack(6);
        this->direction->switchScene(argv[0].i);
        event->state++;
        break;
    case 1:
        if (this->direction->isSceneSwitchDone()) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptInitFieldSprites(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        g3DFieldSprite->finalize(TRUE);
        g3DFieldSprite->initField(0x40, TRUE);
        event->state++;
    case 1:
        if (g3DFieldSprite->isLoaded()) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptFinalizeFieldSprites(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        g3DFieldSprite->finalize(TRUE);
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptPlayMovie(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].c = argv[0].c;
        event->variable[1].i = argv[1].i;
        this->direction->switchScene(2);
        event->wait = TRUE;
        event->state++;
        break;
    case 1:
        if (event->variable[1].i == 0 && !this->direction->isSceneSwitchDone()) {
            break;
        }
        Movie::Start(&this->movieInfo, event->variable[0].c);
        event->state++;
        break;
    case 2:
        if (Movie::GetStatus() != MOVIE_STATUS_NONE) {
            break;
        }
        Movie::FreeStack(&this->movieInfo);
        if (event->variable[1].i == 0) {
            this->direction->switchScene(0);
        }
        event->variable[0].i = 3;
        event->state++;
        break;
    case 3:
        if (--event->variable[0].i == 0) {
            event->state++;
            event->complete = TRUE;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}
#else
extern "C" void _ZN15CSceneDirection11switchSceneEi(void);
extern "C" void _ZN15CSceneDirection17isSceneSwitchDoneEv(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
extern "C" void _ZN5Movie5StartEP10SMovieInfoPKc(void);
extern "C" void _ZN5Movie9FreeStackEP10SMovieInfo(void);
extern "C" void _ZN5Movie9GetStatusEv(void);

asm BOOL CSceneScriptThread::scriptPlayMovie(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    mov r5, r1
    ldrsb r1, [r5, #0xb]
    mov r6, r0
    mov r4, r2
    cmp r1, #3
    addls pc, pc, r1, lsl #2
    b _02101B4C
_02101A58:
    b _02101A68
    b _02101AC4
    b _02101AF4
    b _02101B30
_02101A68:
    add r7, sp, #0
    mov r1, #0
    mov r0, r7
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [sp]
    mov r1, #2
    str r0, [r5, #0xc]
    ldr r0, [sp, #4]
    str r0, [r5, #0x10]
    ldr r0, [r6]
    bl _ZN15CSceneDirection11switchSceneEi
    mov r1, #1
    ldrsb r0, [r5, #0xb]
    strb r1, [r5, #9]
_02101AB8:
    add r0, r0, #1
    strb r0, [r5, #0xb]
    b _02101B4C
_02101AC4:
    ldr r0, [r5, #0x10]
    cmp r0, #0
    bne _02101AE0
    ldr r0, [r6]
    bl _ZN15CSceneDirection17isSceneSwitchDoneEv
    cmp r0, #0
    beq _02101B4C
_02101AE0:
    ldr r1, [r5, #0xc]
    add r0, r6, #0x25c
    bl _ZN5Movie5StartEP10SMovieInfoPKc
    ldrsb r0, [r5, #0xb]
    b _02101AB8
_02101AF4:
    bl _ZN5Movie9GetStatusEv
    cmp r0, #0
    bne _02101B4C
    add r0, r6, #0x25c
    bl _ZN5Movie9FreeStackEP10SMovieInfo
    ldr r0, [r5, #0x10]
    cmp r0, #0
    bne _02101B20
    ldr r0, [r6]
    mov r1, #0
    bl _ZN15CSceneDirection11switchSceneEi
_02101B20:
    ldrsb r0, [r5, #0xb]
    mov r1, #3
    str r1, [r5, #0xc]
    b _02101AB8
_02101B30:
    ldr r0, [r5, #0xc]
    subs r0, r0, #1
    str r0, [r5, #0xc]
    addeq r0, r1, #1
    moveq r1, #1
    streqb r1, [r5, #0xa]
    streqb r0, [r5, #0xb]
_02101B4C:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    ldrsb r0, [r5, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

BOOL CSceneScriptThread::scriptLoadSprite(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];

    switch (event->state) {
    case 0:
        event->next = this->evaluateArgumentsClear(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        this->direction->loadSprite(argv[0].i, argv[1].c, argv[2].i, argv[3].i);
        event->variable[0].i = argv[0].i;
        event->state++;
        break;
    case 1: {
        u32 flags = this->direction->getSpriteFlags(event->variable[0].i);
        if (!(flags & 1) || (flags & 2)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptFreeSprite(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    this->direction->freeSprite(argv[0].i);
    event->complete = TRUE;
    event->state++;

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptMoveSprite(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            argv[3].i = 0;
        }
        this->direction->moveSprite(argv[0].i, argv[1].i, argv[2].i, argv[3].i, argv[4].i);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        if (!(this->direction->getSpriteFlags(event->variable[0].i) & 0x10)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetSpriteAnchor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->setSpriteAnchor(argv[0].i, argv[1].i, argv[2].i);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptMoveSpriteToUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            argv[6].i = 0;
        }
        this->direction->moveSpriteToUnit(argv[0].i, argv[1].i, argv[2].i, argv[3].i, argv[4].i, argv[5].i, argv[6].i);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        if (!(this->direction->getSpriteFlags(event->variable[0].i) & 0x10)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetSpriteScale(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    this->direction->setSpriteScale(argv[0].i, argv[1].i, argv[2].i);
    event->complete = TRUE;
    event->state++;

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptFadeSpriteAlpha(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            argv[1].fx = argv[2].fx;
            argv[3].i = 0;
        }
        this->direction->fadeSpriteAlpha(argv[0].i, argv[1].fx, argv[2].fx, argv[3].i);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        if (!(this->direction->getSpriteFlags(event->variable[0].i) & 0x40)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetSpriteDepth(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    event->next = this->evaluateArguments(event, argv);
    this->direction->setSpriteDepth(argv[0].i, argv[1].i);
    event->complete = TRUE;
    event->state++;

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptShowSprite(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->showSprite(argv[0].i, argv[1].i);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        if (this->direction->getSpriteFlags(event->variable[0].i) & 2) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSpriteFullscreen(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        if (this->direction->getSpriteFlags(event->variable[0].i) & 2) {
            this->direction->setSpriteFullscreen(event->variable[0].i);
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}
