// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
#include "CSceneScriptFileContext.hpp"
#include "CFileIO.hpp"
// clang-format on

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptShowMessage(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    char text[512];
    u8 controls[0x2a0];
    char bank[1024];
    u8 ruby[64];
    void *buffer = bank;
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArgumentsClear(event, argv);
        const char *source = argv[0].c;
        SScriptInstruction *inst = event->inst;
        if (*source++ == '@') {
            int offset = 0;
            for (;;) {
                int digit = *source++;
                if (digit < '0' || digit > '9') {
                    break;
                }
                offset = offset * 10 + (digit - '0');
            }
            int size = 0;
            for (;;) {
                int digit = *source++;
                if (digit < '0' || digit > '9') {
                    break;
                }
                size = size * 10 + (digit - '0');
            }
            gFileIO.readRaw(&this->fileContext->textFileID, &buffer, NULL, this->fileContext->textOffset + offset, size, FALSE);
            int cursor = 0;
            for (int i = 0; i < inst->argc; i++) {
                if (CSceneScriptData::getArgType(inst, i) == SCRIPT_ARGTYPE_STRING) {
                    SScriptString *entry = (SScriptString *)(bank + cursor);
                    argv[i].c = entry->string;
                    cursor += entry->size;
                }
            }
        }
        this->formatMessage(argv, text, ruby, controls);
        this->direction->setMessageText(text, ruby, controls);
        event->state++;
    }
    case 1:
        if (!(this->direction->getMessageFlags() & 2)) {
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
#else
extern "C" void _ZN15CSceneDirection14setMessageTextEPKcPKvS3_(void);
extern "C" void _ZN15CSceneDirection15getMessageFlagsEv(void);
extern "C" void _ZN18CSceneScriptThread13formatMessageEP15UScriptVariablePcPhS3_(void);
extern "C" void _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable(void);
extern "C" void _ZN7CFileIO7readRawEP8FSFileIDPPvP10CAllocatorlmi(void);
asm BOOL CSceneScriptThread::scriptShowMessage(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x970
    add r3, sp, #0x50
    mov r6, r1
    str r3, [sp, #0xc]
    ldrsb r3, [r6, #0xb]
    mov r7, r0
    mov r5, r2
    cmp r3, #0
    beq readMessage
    cmp r3, #1
    beq displayMessage
    b waitForText
readMessage:
    add r2, sp, #0x8f0
    bl _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    ldr r0, [sp, #0x8f0]
    ldr r8, [r6]
    ldrsb r1, [r0], #1
    cmp r1, #0x40
    bne nextArgument
    mov r1, #0
    mov r2, #0xa
readOffsetDigit:
    ldrsb r3, [r0], #1
    cmp r3, #0x30
    blt beginSize
    cmp r3, #0x39
    suble r3, r3, #0x30
    mlale r1, r2, r1, r3
    ble readOffsetDigit
beginSize:
    mov r2, #0
    mov r3, #0xa
readSizeDigit:
    ldrsb r4, [r0], #1
    cmp r4, #0x30
    blt readBank
    cmp r4, #0x39
    suble r4, r4, #0x30
    mlale r2, r3, r2, r4
    ble readSizeDigit
readBank:
    ldr r9, [r7, #8]
    mov r4, #0
    ldr r3, [r9, #0x174]
    ldr r0, =gFileIO
    add r1, r3, r1
    stmia sp, {r1, r2}
    add r2, sp, #0xc
    mov r3, r4
    str r4, [sp, #8]
    add r1, r9, #0x16c
    bl _ZN7CFileIO7readRawEP8FSFileIDPPvP10CAllocatorlmi
    ldrb r1, [r8, #6]
    mov r0, r4
    cmp r1, #0
    ble nextArgument
    add r9, sp, #0x50
    add r2, sp, #0x8f0
bindString:
    mov r1, r0, asr #2
    add r1, r0, r1, lsr #29
    mov r1, r1, asr #3
    add r3, r8, r1, lsl #2
    mov r1, r0, lsl #0x1d
    ldr r3, [r3, #8]
    mov r1, r1, lsr #0x1b
    mov r1, r3, asr r1
    and r1, r1, #0xf
    cmp r1, #3
    addeq r3, r9, r4
    ldreqb r1, [r3, #3]
    addeq r3, r3, #4
    streq r3, [r2, r0, lsl #2]
    addeq r4, r4, r1
    ldrb r1, [r8, #6]
    add r0, r0, #1
    cmp r0, r1
    blt bindString
nextArgument:
    add r9, sp, #0x450
    add r8, sp, #0x6f0
    add r4, sp, #0x10
    add r1, sp, #0x8f0
    mov r0, r7
    mov r2, r8
    mov r3, r4
    str r9, [sp]
    bl _ZN18CSceneScriptThread13formatMessageEP15UScriptVariablePcPhS3_
    ldr r0, [r7]
    mov r1, r8
    mov r2, r4
    mov r3, r9
    bl _ZN15CSceneDirection14setMessageTextEPKcPKvS3_
    ldrsb r0, [r6, #0xb]
    add r0, r0, #1
    strb r0, [r6, #0xb]
displayMessage:
    ldr r0, [r7]
    bl _ZN15CSceneDirection15getMessageFlagsEv
    tst r0, #2
    ldreqsb r0, [r6, #0xb]
    moveq r1, #1
    streqb r1, [r6, #0xa]
    addeq r0, r0, #1
    streqb r0, [r6, #0xb]
waitForText:
    cmp r5, #0
    ldrnesb r0, [r6, #0xa]
    strne r0, [r5]
    ldrsb r0, [r6, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x970
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

BOOL CSceneScriptThread::scriptSetTextSpeed(SScriptEvent *event, s32 *result)
{
    int frames;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        switch (argv[0].i) {
        case -1: frames = -1; break;
        case 0: frames = 10; break;
        case 1: frames = 12; break;
        case 2: frames = 11; break;
        case 3: frames = 13; break;
        case 4: frames = 10; break;
        }
        this->direction->setTextWait(frames);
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

BOOL CSceneScriptThread::scriptShowYesNoChoice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->showYesNoChoice();
        event->state++;
        break;
    case 1:
        if (!(this->direction->getMessageFlags() & 0x100)) {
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

BOOL CSceneScriptThread::scriptShowPictureChoice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->showPictureChoice(argv[0].i, argv[1].i);
        event->state++;
        break;
    case 1:
        if (!(this->direction->getMessageFlags() & 0x100)) {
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

BOOL CSceneScriptThread::scriptHoldMessage(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->holdMessage();
        event->state++;
        break;
    case 1:
        if (!(this->direction->getMessageFlags() & 0x200)) {
            event->state++;
            event->complete = TRUE;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}
