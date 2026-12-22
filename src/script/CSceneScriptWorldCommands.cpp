// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
#include "CCameraCtrl.hpp"
#include "CRpgWorld.hpp"
#include "CLogicThink.hpp"
#include "CConfig.hpp"
#include "audioplayer.hpp"
#include "CRecordManager.hpp"
#include "CFileIO.hpp"
#include "archive.hpp"
#include <stdio.h>
#include <string.h>
// clang-format on

struct SEventScriptLocation {
    const char *directory;
    const char *prefix;
};

extern const SEventScriptLocation gEventScriptLocations[];
extern const char gEventScriptEndMarker[];
extern const char gEventIndexPathFormat[];
extern const char gLooseEventPathFormat[];
extern st_save_match_result gTaisenRouteProgress[];

extern const char gIzTypeKey[];

#ifndef NONMATCHING
extern "C" void _ZN11CCameraCtrl18getCurrentRotationEv(void);
extern "C" void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
extern "C" void _ZN7Archive14PackHeaderReadEPKcmPlPm(void);
extern "C" void _ZN7CFileIO13getFileLengthEPKc(void);
#endif

BOOL CSceneScriptThread::scriptGetCameraSequenceFrames(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int frames = this->direction->calcCameraSequenceFrames(event->inst->argc, (const char **)argv);
    if (result != NULL) {
        *result = frames;
    }
    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptGetCameraRotationX(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    event->next = next;
    const VecFx32 *angles = gCameraCtrl->getCurrentRotation();
    VecFx32 rotation;
    VEC_Set(&rotation, angles->x, angles->y, angles->z);
    fx32 degrees = FX_IDX_TO_DEG(rotation.x);
    if (result != NULL) {
        *result = degrees;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptGetCameraRotationX(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x8c
    add r6, sp, #0xc
    mov r7, r0
    mov r4, r2
    mov r3, #0
    mov r5, r1
    mov r0, r6
    mov r1, r3
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r5
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r5, #0xb]
    mov r2, #1
    ldr r1, =gCameraCtrl
    add r3, r3, #1
    strb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    str r0, [r5, #4]
    ldr r0, [r1]
    bl _ZN11CCameraCtrl18getCurrentRotationEv
    ldr r12, [r0]
    mov r1, #0x1680000
    umull r5, r3, r12, r1
    mov r2, r12, asr #0x1f
    mla r3, r2, r1, r3
    adds r1, r5, #0x80000
    ldr r5, [r0, #4]
    ldr r2, [r0, #8]
    adc r0, r3, #0
    mov r1, r1, lsr #0x14
    orr r1, r1, r0, lsl #12
    cmp r4, #0
    str r12, [sp]
    str r5, [sp, #4]
    str r2, [sp, #8]
    strne r1, [r4]
    mov r0, #1
    add sp, sp, #0x8c
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptGetCameraRotationY(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    event->next = next;
    const VecFx32 *angles = gCameraCtrl->getCurrentRotation();
    VecFx32 rotation;
    VEC_Set(&rotation, angles->x, angles->y, angles->z);
    fx32 degrees = FX_IDX_TO_DEG(rotation.y);
    if (result != NULL) {
        *result = degrees;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptGetCameraRotationY(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x8c
    add r6, sp, #0xc
    mov r7, r0
    mov r4, r2
    mov r3, #0
    mov r5, r1
    mov r0, r6
    mov r1, r3
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r5
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r5, #0xb]
    mov r2, #1
    ldr r1, =gCameraCtrl
    add r3, r3, #1
    strb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    str r0, [r5, #4]
    ldr r0, [r1]
    bl _ZN11CCameraCtrl18getCurrentRotationEv
    ldr r12, [r0, #4]
    mov r1, #0x1680000
    umull r5, r3, r12, r1
    mov r2, r12, asr #0x1f
    mla r3, r2, r1, r3
    adds r1, r5, #0x80000
    ldr r5, [r0]
    ldr r2, [r0, #8]
    adc r0, r3, #0
    mov r1, r1, lsr #0x14
    orr r1, r1, r0, lsl #12
    cmp r4, #0
    str r12, [sp, #4]
    str r5, [sp]
    str r2, [sp, #8]
    strne r1, [r4]
    mov r0, #1
    add sp, sp, #0x8c
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

BOOL CSceneScriptThread::scriptGetWorldResultKind(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int kind, value;
    gRpgWorld.getScriptResult(&kind, &value);
    int selected = kind;
    if (result != NULL) {
        *result = selected;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetWorldResultValue(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int kind, value;
    gRpgWorld.getScriptResult(&kind, &value);
    int selected = value;
    if (result != NULL) {
        *result = selected;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetBgmGain(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gAudioPlayer.setBgmGain(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetIzType(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int type = gConfig.getParam(gIzTypeKey);
    if (result != NULL) {
        *result = type;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetIgnoreMinPlayers(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gLogicThink.ignoreMinPlayersFlag = argv[0].i != 0;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitTp(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    u16 unitNo = argv[0].i;
    s16 tp = argv[1].i;
    Unit *unit;
    s8 team;
    switch (argv[2].i) {
    case 1: team = GetUserTeamIdx(); break;
    case 2: team = GetOpponentTeamIdx(); break;
    default: team = -1; break;
    }
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        unit = GetUnit(i);
        if (unit && (unit->getTeamIdx() == team || team == -1) && unit->getUnitId() == unitNo) {
            unit->setCurrentTp(tp);
            break;
        }
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitTp(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    u16 unitNo = argv[0].i;
    int tp = 0;
    Unit *unit;
    s8 team;
    switch (argv[1].i) {
    case 1: team = GetUserTeamIdx(); break;
    case 2: team = GetOpponentTeamIdx(); break;
    default: team = -1; break;
    }
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        unit = GetUnit(i);
        if (unit && (unit->getTeamIdx() == team || team == -1) && unit->getUnitId() == unitNo) {
            tp = unit->getCurrentTp();
            break;
        }
    }
    if (result != NULL) {
        *result = tp;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetCommandTpCost(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    Unit *unit;
    u16 unitNo = argv[0].i;
    u16 command = argv[1].i;
    BOOL baseCost = argv[2].i != 0;
    int cost = 0;
    s8 team;
    switch (argv[3].i) {
    case 1: team = GetUserTeamIdx(); break;
    case 2: team = GetOpponentTeamIdx(); break;
    default: team = -1; break;
    }
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        unit = GetUnit(i);
        if (unit && (unit->getTeamIdx() == team || team == -1) && unit->getUnitId() == unitNo) {
            SCommandInfo *info = gLogicThink.getCommandInfo(command);
            if (info) {
                if (baseCost) {
                    cost = (s16)info->calcScaledTpCost(FALSE, 100);
                } else {
                    cost = (s16)info->calcEffectiveTpCost(unit);
                }
            }
            break;
        }
    }
    if (result != NULL) {
        *result = cost;
    }
    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptEventExists(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    BOOL exists = FALSE;
    char path[64];
    s32 offset;
    size_t size;
    for (int i = 0; ; i++) {
        const SEventScriptLocation &location = gEventScriptLocations[i];
        if (strcmp(location.prefix, gEventScriptEndMarker) == 0) {
            break;
        }
        sprintf(path, gEventIndexPathFormat, location.directory, location.prefix);
        if (Archive::PackHeaderRead(path, argv[0].i, &offset, &size)) {
            exists = TRUE;
            break;
        }
        sprintf(path, gLooseEventPathFormat, location.directory, location.prefix, argv[0].i);
        if (gFileIO.getFileLength(path)) {
            exists = TRUE;
            break;
        }
    }
    if (result != NULL) {
        *result = exists;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptEventExists(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xd0
    add r4, sp, #0x50
    mov r6, r0
    str r2, [sp, #4]
    mov r8, #0
    mov r5, r1
    mov r0, r4
    mov r1, r8
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r5, #0xb]
    mov r1, #1
    ldr r4, =gEventIndexPathFormat
    add r2, r2, #1
    ldr r7, =gEventScriptLocations
    ldr r6, =gEventScriptEndMarker
    mov r9, r8
    str r0, [r5, #4]
    strb r2, [r5, #0xb]
    strb r1, [r5, #0xa]
    add r5, sp, #0x10
    add r11, sp, #0xc
checkLocation:
    add r0, r7, r9, lsl #3
    ldr r10, [r0, #4]
    mov r1, r6
    mov r0, r10
    bl strcmp
    cmp r0, #0
    beq returnExists
    ldr r2, [r7, r9, lsl #3]
    mov r0, r5
    mov r3, r10
    mov r1, r4
    bl sprintf
    ldr r1, [sp, #0x50]
    mov r0, r5
    mov r2, r11
    add r3, sp, #8
    bl _ZN7Archive14PackHeaderReadEPKcmPlPm
    cmp r0, #0
    movne r8, #1
    bne returnExists
    ldr r1, [sp, #0x50]
    add r0, r7, r9, lsl #3
    str r1, [sp]
    ldr r3, [r0, #4]
    ldr r2, [r7, r9, lsl #3]
    ldr r1, =gLooseEventPathFormat
    mov r0, r5
    bl sprintf
    ldr r0, =gFileIO
    mov r1, r5
    bl _ZN7CFileIO13getFileLengthEPKc
    cmp r0, #0
    movne r8, #1
    bne returnExists
    add r9, r9, #1
    b checkLocation
returnExists:
    ldr r0, [sp, #4]
    cmp r0, #0
    strne r8, [r0]
    mov r0, #1
    add sp, sp, #0xd0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptUnlockMovie(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    gRecordManager.unlockMovie(argv[0].i);
    event->complete = TRUE;
    event->state++;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptUnlockMovie(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    ldr r1, [sp]
    ldr r2, =gRecordManager
    and r1, r1, #0xff
    sub r3, r1, #1
    mov lr, r4, lsl r3
    mov r0, #1
    rsb r1, r3, #0x20
    ldr r12, [r2, #0x28]
    orr lr, lr, r0, lsr r1
    sub r1, r3, #0x20
    orr lr, lr, r0, lsl r1
    orr r4, r12, r0, lsl r3
    ldr r1, [r2, #0x2c]
    cmp r5, #0
    orr r12, r1, lr
    str r4, [r2, #0x28]
    str r12, [r2, #0x2c]
    ldrsb r1, [r6, #0xb]
    strb r0, [r6, #0xa]
    add r1, r1, #1
    strb r1, [r6, #0xb]
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

BOOL CSceneScriptThread::scriptGetUnitGender(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    st_unit_base base;
    int gender = GENDER_NONE;
    if (!gLogicThink.getUnitBase(argv[0].i, &base)) {
        if (result != NULL) {
            *result = -1;
        }
        event->complete = TRUE;
        return TRUE;
    }
    switch (base.gender) {
    case GENDER_MALE: gender = GENDER_MALE; break;
    case GENDER_FEMALE: gender = GENDER_FEMALE; break;
    }
    event->complete = TRUE;
    if (result != NULL) {
        *result = gender;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMapFieldId(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int field = gLogicThink.getMapFieldId(argv[0].c);
    if (result != NULL) {
        *result = field;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptUnlockTaisenMatch(SScriptEvent *event, s32 *result)
{
    BOOL success = TRUE;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    int match = argv[0].i;
    int route = argv[1].i;
    int bit = 1 << match;
    if (route >= 0 && route < 16) {
        st_save_match_result &progress = gTaisenRouteProgress[route];
        if (!argv[3].i) {
            progress.gameOK[argv[2].i != 0] |= bit;
        } else {
            progress.result_ary[match].battleData &= ~2;
            progress.result_ary[match].battleData |= 2;
        }
    }
    event->complete = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptCountPartyMembers(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    int count;
    switch (argv[0].i) {
    case 1: count = gLogicThink.countStartingUnits(0, 1); break;
    case 2: count = gLogicThink.countTeamRosterUnits(0) - gLogicThink.countStartingUnits(0, 1); break;
    case 3: count = gLogicThink.countTeamRosterUnits(0); break;
    case 4: count = gLogicThink.countActiveTeamUnits(0) - gLogicThink.countTeamRosterUnits(0); break;
    case 16: count = gLogicThink.countCompanions(0); break;
    default: count = gLogicThink.countActiveTeamUnits(0); break;
    }
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCountRosterUnits(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int count = gLogicThink.countTeamRosterUnits(0);
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetPartyStatus(SScriptEvent *event, s32 *result)
{
    STeamRoster *roster = gLogicThink.getTeamRoster(0);
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int status = 1;
    if (gActiveUnitMan->hasUnit(argv[0].i, FALSE)) {
        int position = roster->findUnitPosition((u16)argv[0].i);
        if (position == 0) {
            status = 4;
        } else if (position > 11) {
            status = 2;
        }
    } else {
        status = 0;
    }
    if (result != NULL) {
        *result = status;
    }
    return TRUE;
}
