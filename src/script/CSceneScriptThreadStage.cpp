// clang-format off
#include <cstdio>
#include "CSceneScriptThread.hpp"
#include "C3DGameMap.hpp"
#include "C3DGameMapObject.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CCameraCtrl.hpp"
#include "CAllocator.hpp"
#include "CConfig.hpp"
#include "CFileIO.hpp"
#include "CLogicThink.hpp"
#include "CModel.hpp"
#include "CSceneDirection.hpp"
#include "CUtilGame.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
#include "archive.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _Z10IsUserTeami(void);
void _Z16DirectionToAngleh(void);
void _ZN10C3DGameMap14findNodeByNameEPKc(void);
void _ZN10C3DSprFile11tryFinalizeEi(void);
void _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm(void);
void _ZN10C3DSprFile7releaseEi(void);
void _ZN10CAllocator10deallocateEPv(void);
void _ZN11CLogicThink11getItemDataEi(void);
void _ZN12C3DPlaneCtrl14getSheetHeaderEi(void);
void _ZN12C3DPlaneCtrl15getSheetTexDataEi(void);
void _ZN12C3DPlaneCtrl16getSheetPlttDataEi(void);
void _ZN13STacticsState10getTeamIdxEv(void);
void _ZN15CSceneDirection12getBallFlagsEi(void);
void _ZN15CSceneDirection13loadMapObjectEiPKciiii(void);
void _ZN15CSceneDirection13setEffectModeEiiiibb(void);
void _ZN15CSceneDirection14loadBallMotionEiii(void);
void _ZN15CSceneDirection14rotateStageMapEillli(void);
void _ZN15CSceneDirection14startMapObjectEi(void);
void _ZN15CSceneDirection15getMapObjectKeyEi(void);
void _ZN15CSceneDirection15loadMagicCameraEi(void);
void _ZN15CSceneDirection17getMapObjectFlagsEi(void);
void _ZN15CSceneDirection18loadMapObjectModelEiPKciiiii(void);
void _ZN15CSceneDirection19isMagicCameraLoadedEv(void);
void _ZN15CSceneDirection20finishBallMotionLoadEii(void);
void _ZN15CSceneDirection25finishMapObjectMotionLoadEii(void);
void _ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc(void);
void _ZN16C3DGameMapObject14getObjectModelEi(void);
void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
void _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable(void);
void _ZN6CModel9getResTexEv(void);
void _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm(void);
void _ZN7CFileIO11tryFinalizeEPv(void);
void _ZN7CFileIO12readDeferredEPKcPPvP10CAllocatorlmih(void);
void _ZN9CUtilGame17isMatchHudVisibleEv(void);
void _ZN9CUtilGame21getActiveTacticsStateEv(void);
}
extern char ScriptMapObjectModelPrefix[];
extern char ScriptItemIconPkhPath[];
extern char ScriptItemIconNameFormat[];
extern char ScriptItemIconPkbPath[];
extern char ScriptItemMapObjectPrefix[];
extern char ScriptItemMapObjectMotion[];
#endif

extern char gCutsceneMapNodeName[16];
extern const NNSG3dResName ItemIconPlttResName;
extern const NNSG3dResName ItemIconTexResName;

BOOL CSceneScriptThread::scriptReleaseBall(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->releaseBall(slot);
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

BOOL CSceneScriptThread::scriptSetBallShadow(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->setBallShadow(slot, argv[1].i);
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

BOOL CSceneScriptThread::scriptSetBallShadowOffset(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->setBallShadowOffset(slot, argv[1].i, argv[2].i);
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

BOOL CSceneScriptThread::scriptSetBallPos(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[1].i = argv[0].i;
        this->direction->setBallPos(event->variable[1].i, argv[1].fx, argv[2].fx, argv[3].fx, argv[4].i);
        event->state++;
        break;
    case 1:
        if (!(this->direction->getBallFlags(event->variable[1].i) & 0x100)) {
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
BOOL CSceneScriptThread::scriptLoadBallMotion(SScriptEvent *event, s32 *result)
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
        int model = argv[1].i;
        event->variable[2].i = model;
        this->direction->loadBallMotion(slot, this->resolveActCode(argv[2].i), model);
        event->state++;
        break;
    case 1:
        if (this->direction->getBallFlags(event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishBallMotionLoad(event->variable[1].i, event->variable[2].i);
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
asm BOOL CSceneScriptThread::scriptLoadBallMotion(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r6, sp, #0
    mov r7, r0
    mov r5, r1
    mov r4, r2
    mov r0, r6
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r0, [r5, #0xb]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105170
    cmp r0, #1
    beq L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_021051D0
    b L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105208
L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105170:
    mov r0, r7
    mov r1, r5
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [r7, #0x150]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_0210519C
    ldr r0, [r7, #0x15c]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105208
L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_0210519C:
    ldr r1, [sp]
    str r1, [r5, #0x10]
    ldr r3, [sp, #4]
    str r3, [r5, #0x14]
    ldr r2, [sp, #8]
    ldr r0, [r7]
    cmp r2, #0
    beq L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_021051C0
    b L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_021051C4
L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_021051C0:
    ldr r2, [r7, #0x13c]
L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_021051C4:
    bl _ZN15CSceneDirection14loadBallMotionEiii
    ldrsb r0, [r5, #0xb]
    b L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105200
L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_021051D0:
    ldr r0, [r7]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection12getBallFlagsEi
    tst r0, #0x10
    bne L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105208
    ldr r0, [r7]
    ldr r1, [r5, #0x10]
    ldr r2, [r5, #0x14]
    bl _ZN15CSceneDirection20finishBallMotionLoadEii
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105200:
    add r0, r0, #1
    strb r0, [r5, #0xb]
L__ZN18CSceneScriptThread20scriptLoadBallMotionEP12SScriptEventPl_02105208:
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

BOOL CSceneScriptThread::scriptPlayBallClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->playBallClip(slot, argv[1].c, argv[2].i);
        event->state++;
    case 1:
        if ((this->direction->getBallFlags(event->variable[1].i) & 4) ||
            !(this->direction->getBallFlags(event->variable[1].i) & 8)) {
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

BOOL CSceneScriptThread::scriptWaitBallClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        event->variable[1].i = argv[0].i;
        event->wait = TRUE;
        event->state++;
    case 1:
        if ((this->direction->getBallFlags(event->variable[1].i) & 4) ||
            !(this->direction->getBallFlags(event->variable[1].i) & 8)) {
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

BOOL CSceneScriptThread::scriptLoadEffect(SScriptEvent *event, s32 *result)
{
    u32 flags = this->direction->getEffectFlags(event->variable[1].i);
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        event->variable[1].i = argv[0].i;
        int code;
        if (argv[2].i != 0) {
            code = argv[1].i + argv[2].i * 100;
        } else {
            code = argv[1].i + this->actCode * 100;
        }
        this->direction->loadEffect(event->variable[1].i, code);
        event->state++;
        break;
    case 1:
        if (flags & 0x10) {
            break;
        }
        if (flags & 1) {
            this->direction->startEffect(event->variable[1].i);
        }
        event->state++;
        break;
    case 2:
        if (!(flags & 1) || (flags & 2)) {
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

BOOL CSceneScriptThread::scriptReleaseEffect(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->releaseEffect(slot);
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

BOOL CSceneScriptThread::scriptSetEffectPos(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        event->variable[1].i = argv[0].i;
        if (gUtilGame != NULL && gUtilGame->isMatchHudVisible()) {
            STacticsState *tactics = gUtilGame->getActiveTacticsState();
            if (tactics != NULL && !IsUserTeam(tactics->getTeamIdx())) {
                STacticsCmdInfo *info = gLogicThink.getTacticsCmdInfo(tactics->getActiveTacticsId());
                if (info != NULL && info->tacticsType != 2) {
                    argv[1].fx = FX32_CONST(256) - argv[1].fx;
                    argv[2].fx = FX32_CONST(192) - argv[2].fx;
                }
            }
        }
        this->direction->setEffectPos(event->variable[1].i, argv[1].fx, argv[2].fx, argv[3].fx, argv[4].i);
        event->state++;
    }
    case 1:
        if (!(this->direction->getEffectFlags(event->variable[1].i) & 0x100)) {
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

BOOL CSceneScriptThread::scriptSetEffectRot(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[1].i = argv[0].i;
        this->direction->setEffectRot(event->variable[1].i, argv[1].fx, argv[2].fx, argv[3].fx, argv[4].i);
        event->state++;
    case 1:
        if (!(this->direction->getEffectFlags(event->variable[1].i) & 0x200)) {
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

BOOL CSceneScriptThread::scriptSetEffectScale(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[1].i = argv[0].i;
        if (event->inst->argc >= 4) {
            this->direction->setEffectScale(event->variable[1].i, argv[1].fx, argv[2].fx, argv[3].fx, 0);
        } else {
            this->direction->setEffectScale(event->variable[1].i, argv[1].fx, argv[1].fx, argv[1].fx, 0);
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

BOOL CSceneScriptThread::scriptPlayEffectClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->playEffectClip(slot, argv[1].c, argv[2].i);
        event->state++;
    case 1:
        if ((this->direction->getEffectFlags(event->variable[1].i) & 4) ||
            !(this->direction->getEffectFlags(event->variable[1].i) & 8)) {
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

BOOL CSceneScriptThread::scriptWaitEffectClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        event->variable[1].i = argv[0].i;
        event->wait = TRUE;
        event->state++;
    case 1:
        if ((this->direction->getEffectFlags(event->variable[1].i) & 4) ||
            !(this->direction->getEffectFlags(event->variable[1].i) & 8)) {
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
BOOL CSceneScriptThread::scriptSetEffectMode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        BOOL ownRotation = FALSE;
        if (argv[4].i == 1) {
            ownRotation = TRUE;
        }
        BOOL flip = FALSE;
        if (gUtilGame != NULL && gUtilGame->isMatchHudVisible()) {
            STacticsState *tactics = gUtilGame->getActiveTacticsState();
            if (tactics != NULL && !IsUserTeam(tactics->getTeamIdx()) && argv[5].i == 1) {
                flip = TRUE;
            }
        }
        this->direction->setEffectMode(argv[0].i, argv[1].i, argv[2].i, argv[3].i, ownRotation, flip);
        event->state++;
    }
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
#else
asm BOOL CSceneScriptThread::scriptSetEffectMode(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x8c
    add r6, sp, #0xc
    mov r9, r0
    mov r7, r2
    mov r5, #0
    mov r8, r1
    mov r0, r6
    mov r1, r5
    mov r2, #0x80
    mov r4, #1
    bl MI_CpuFill8
    ldrsb r0, [r8, #0xb]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105AD4
    cmp r0, #1
    beq L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B80
    b L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B90
L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105AD4:
    mov r0, r9
    mov r1, r8
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r8, #4]
    ldr r0, [sp, #0x1c]
    ldr r10, =gUtilGame
    cmp r0, #1
    moveq r5, r4
    cmp r5, #0
    movne r5, #1
    ldr r0, [r10]
    moveq r5, #0
    mov r6, #0
    cmp r0, #0
    beq L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B58
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    beq L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B58
    ldr r0, [r10]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    beq L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B58
    bl _ZN13STacticsState10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    bne L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B58
    ldr r0, [sp, #0x20]
    cmp r0, #1
    moveq r6, #1
    cmp r6, #0
    movne r6, #1
    moveq r6, #0
L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B58:
    ldr r0, [sp, #0x18]
    stmia sp, {r0, r5, r6}
    ldr r0, [r9]
    ldr r1, [sp, #0xc]
    ldr r2, [sp, #0x10]
    ldr r3, [sp, #0x14]
    bl _ZN15CSceneDirection13setEffectModeEiiiibb
    ldrsb r0, [r8, #0xb]
    add r0, r0, #1
    strb r0, [r8, #0xb]
L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B80:
    ldrsb r0, [r8, #0xb]
    strb r4, [r8, #0xa]
    add r0, r0, #1
    strb r0, [r8, #0xb]
L__ZN18CSceneScriptThread19scriptSetEffectModeEP12SScriptEventPl_02105B90:
    cmp r7, #0
    ldrnesb r0, [r8, #0xa]
    strne r0, [r7]
    ldrsb r0, [r8, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x8c
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

BOOL CSceneScriptThread::scriptLoadSprite3D(SScriptEvent *event, s32 *result)
{
    u32 flags = this->direction->getSprite3DFlags(event->variable[1].i);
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
        this->direction->loadSprite3D(slot, argv[1].c, argv[2].i);
        event->state++;
        break;
    case 1:
        if (!(flags & 4)) {
            if (flags & 1) {
                this->direction->startSprite3D(event->variable[1].i);
            }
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

BOOL CSceneScriptThread::scriptReleaseSprite3D(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->releaseSprite3D(slot);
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

BOOL CSceneScriptThread::scriptSetSprite3DPos(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->setSprite3DPos(argv[0].i, argv[1].fx, argv[2].fx, argv[3].fx, argv[4].i);
        event->variable[0].i = argv[0].i;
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

BOOL CSceneScriptThread::scriptMoveSprite3D(SScriptEvent *event, s32 *result)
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
        this->direction->moveSprite3D(argv[0].i, argv[1].fx, argv[2].fx, argv[3].i, argv[4].i);
        event->variable[0].i = argv[0].i;
        event->state++;
    case 1:
        if (!(this->direction->getSprite3DFlags(event->variable[0].i) & 0x10)) {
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

BOOL CSceneScriptThread::scriptRotateSprite3D(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            argv[2].i = 0;
        }
        this->direction->rotateSprite3D(argv[0].i, FX_DEG_TO_IDX(FX32_CONST(argv[1].i)), argv[2].i, argv[3].i);
        event->variable[0].i = argv[0].i;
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

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptLoadMapObject(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArgumentsClear(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        event->variable[1].i = argv[0].i;
        int node = 0;
        switch (argv[3].i) {
        case 0:
            break;
        case 1:
            node = -1;
            break;
        default:
            node = g3DGameMap->findNodeByName(argv[3].c);
            break;
        }
        if (STD_CompareString(argv[1].c, "mo") == 0) {
            this->direction->loadMapObjectModel(event->variable[1].i, argv[1].c, 4, argv[2].i, node, 0, 1);
        } else {
            this->direction->loadMapObject(event->variable[1].i, argv[1].c, argv[2].i, node, 0, 1);
        }
        event->state++;
        break;
    }
    case 1:
        if (this->direction->getMapObjectFlags(event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->startMapObject(event->variable[1].i);
        event->state++;
        break;
    case 2:
        if (this->direction->getMapObjectFlags(event->variable[1].i) & 2) {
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
asm BOOL CSceneScriptThread::scriptLoadMapObject(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x90
    mov r5, r1
    ldrsb r3, [r5, #0xb]
    mov r6, r0
    mov r4, r2
    cmp r3, #0
    beq L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106080
    cmp r3, #1
    beq L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106150
    cmp r3, #2
    beq L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106174
    b L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106198
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106080:
    add r2, sp, #0x10
    bl _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [r6, #0x150]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_021060A4
    ldr r0, [r6, #0x15c]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106198
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_021060A4:
    ldr r0, [sp, #0x10]
    mov r7, #0
    str r0, [r5, #0x10]
    ldr r1, [sp, #0x1c]
    cmp r1, #0
    beq L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_021060D8
    cmp r1, #1
    subeq r7, r7, #1
    beq L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_021060D8
    ldr r0, =g3DGameMap
    ldr r0, [r0]
    bl _ZN10C3DGameMap14findNodeByNameEPKc
    mov r7, r0
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_021060D8:
    ldr r0, [sp, #0x14]
    ldr r1, =ScriptMapObjectModelPrefix
    bl STD_CompareString
    cmp r0, #0
    mov r0, #0
    bne L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_0210611C
    ldr r1, [sp, #0x18]
    mov r3, #4
    stmia sp, {r1, r7}
    str r0, [sp, #8]
    mov r0, #1
    str r0, [sp, #0xc]
    ldr r0, [r6]
    ldr r1, [r5, #0x10]
    ldr r2, [sp, #0x14]
    bl _ZN15CSceneDirection18loadMapObjectModelEiPKciiiii
    b L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106140
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_0210611C:
    str r7, [sp]
    str r0, [sp, #4]
    mov r0, #1
    str r0, [sp, #8]
    ldr r0, [r6]
    ldr r1, [r5, #0x10]
    ldr r2, [sp, #0x14]
    ldr r3, [sp, #0x18]
    bl _ZN15CSceneDirection13loadMapObjectEiPKciiii
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106140:
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    b L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106198
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106150:
    ldr r0, [r6]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection17getMapObjectFlagsEi
    tst r0, #0x10
    bne L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106198
    ldr r0, [r6]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection14startMapObjectEi
    b L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106140
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106174:
    ldr r0, [r6]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection17getMapObjectFlagsEi
    tst r0, #2
    ldrnesb r0, [r5, #0xb]
    movne r1, #1
    strneb r1, [r5, #0xa]
    addne r0, r0, #1
    strneb r0, [r5, #0xb]
L__ZN18CSceneScriptThread19scriptLoadMapObjectEP12SScriptEventPl_02106198:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    ldrsb r0, [r5, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x90
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

BOOL CSceneScriptThread::scriptReleaseMapObject(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->releaseMapObject(slot);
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

BOOL CSceneScriptThread::scriptSetMapObjectLayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->setMapObjectLayer(slot, argv[1].i);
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

BOOL CSceneScriptThread::scriptSetMapObjectShadow(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->setMapObjectShadow(slot, argv[1].i);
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

BOOL CSceneScriptThread::scriptSetMapObjectShadowOffset(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->setMapObjectShadowOffset(slot, argv[1].i, argv[2].i);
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

BOOL CSceneScriptThread::scriptSetMapObjectPos(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[1].i = argv[0].i;
        this->direction->setMapObjectPos(event->variable[1].i, argv[1].fx, argv[2].fx, argv[3].fx, argv[4].i);
        event->state++;
    case 1:
        if (!(this->direction->getMapObjectFlags(event->variable[1].i) & 0x100)) {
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

BOOL CSceneScriptThread::scriptSetMapObjectRot(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[1].i = argv[0].i;
        this->direction->setMapObjectRot(event->variable[1].i, argv[1].fx, argv[2].fx, argv[3].fx, argv[4].i);
        event->state++;
    case 1:
        if (!(this->direction->getMapObjectFlags(event->variable[1].i) & 0x200)) {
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

BOOL CSceneScriptThread::scriptLoadMapObjectMotion(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArgumentsClear(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        event->variable[1].i = argv[0].i;
        event->variable[2].i = argv[2].i;
        const char *name = argv[1].c;
        int code = argv[3].i != 0 ? argv[3].i : this->actCode;
        if (name[0] == 'm' && name[1] == 'o' && code < 0) {
            this->direction->loadMapObjectDefaultMotion(event->variable[1].i, name);
        } else {
            this->direction->loadMapObjectMotion(event->variable[1].i, name, code, event->variable[2].i);
        }
        event->state++;
        break;
    }
    case 1:
        if (this->direction->getMapObjectFlags(event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishMapObjectMotionLoad(event->variable[1].i, event->variable[2].i);
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptPlayMapObjectClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->playMapObjectClip(slot, argv[1].c, argv[2].i);
        event->state++;
    case 1:
        if ((this->direction->getMapObjectFlags(event->variable[1].i) & 4) ||
            !(this->direction->getMapObjectFlags(event->variable[1].i) & 8)) {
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

BOOL CSceneScriptThread::scriptWaitMapObjectClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        event->variable[1].i = argv[0].i;
        event->wait = TRUE;
        event->state++;
        break;
    case 1:
        if ((this->direction->getMapObjectFlags(event->variable[1].i) & 4) ||
            !(this->direction->getMapObjectFlags(event->variable[1].i) & 8)) {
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
BOOL CSceneScriptThread::scriptLoadItemMapObject(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        event->variable[2].i = 0;
        event->variable[1].i = argv[0].i;
        event->variable[4].p = NULL;
        event->variable[3].i = argv[1].i;
        if (gAllocator.fileIO != NULL) {
            gAllocator.fileIO->readDeferred("/data_iz/pic3d/io.pkh", (void **)&event->variable[4].p, &gAllocator, 0, 0, FALSE, 1);
        }
        event->state++;
    case 1: {
        int pending = gAllocator.fileIO != NULL ? gAllocator.fileIO->tryFinalize(event->variable[4].p) : -1;
        if (pending != 0) {
            break;
        }
        u16 iconId = 1;
        if (event->variable[3].i < 0x400) {
            SItemData *item = gLogicThink.getItemData(event->variable[3].i);
            if (item != NULL) {
                iconId = item->iconId;
            }
        }
        char name[64];
        sprintf(name, "io%04d.pac_", iconId);
        s32 offset;
        size_t size;
        Archive::PackHeaderGetOffsetAndSize(event->variable[4].p, iconId, &offset, &size);
        event->variable[3].i = g3DPlaneCtrl->file.loadFromPath(5, "/data_iz/pic3d/io.pkb", TRUE, false, true, NULL, offset, size);
        gAllocator.deallocate(event->variable[4].p);
        this->direction->loadMapObjectModel(event->variable[1].i, "mo", 4, 99, 0, 0, 1);
        event->state++;
        break;
    }
    case 2:
        if (this->direction->getMapObjectFlags(event->variable[1].i) & 0x10) {
            break;
        }
        event->state++;
    case 3: {
        sfkey_t sheet = event->variable[3].i;
        if (sheet == 0) {
            this->direction->startMapObject(event->variable[1].i);
            event->state++;
            break;
        }
        if (g3DPlaneCtrl->file.tryFinalize(sheet) > 0) {
            break;
        }
        CModel *model = g3DGameMapObject->getObjectModel(this->direction->getMapObjectKey(event->variable[1].i));
        NNSG3dResTex *tex = model->getResTex();
        const NNSG3dResDictTexData *texData = tex != NULL ? (const NNSG3dResDictTexData *)NNS_G3dGetResDataByName(&tex->dict, &ItemIconTexResName) : NULL;
        const NNSG3dResDictPlttData *plttData = (tex != NULL && tex->plttInfo.ofsDict != 0)
            ? (const NNSG3dResDictPlttData *)NNS_G3dGetResDataByName((NNSG3dResDict *)((u8 *)tex + tex->plttInfo.ofsDict), &ItemIconPlttResName)
            : NULL;
        u8 *texDest = (u8 *)tex + tex->texInfo.ofsTex + ((texData->texImageParam & 0xFFFF) << 3);
        u8 *plttDest = (u8 *)tex + tex->plttInfo.ofsPlttData + (plttData->offset << 3);
        SSprSheetHeader *header = (SSprSheetHeader *)g3DPlaneCtrl->getSheetHeader(sheet);
        void *texSrc = g3DPlaneCtrl->getSheetTexData(sheet);
        void *plttSrc = g3DPlaneCtrl->getSheetPlttData(sheet);
        u32 plttSize = (u8 *)header - (u8 *)plttSrc;
        u32 texSize = (8 << header->s) * (8 << header->t);
        if (header->format == GX_TEXFMT_PLTT16) {
            texSize >>= 1;
        }
        MI_CpuCopy8(texSrc, texDest, texSize);
        MI_CpuCopy8(plttSrc, plttDest, plttSize);
        DC_FlushRange(texDest, texSize);
        DC_FlushRange(plttDest, plttSize);
        this->direction->startMapObject(event->variable[1].i);
        g3DPlaneCtrl->file.release(sheet);
        event->state++;
        break;
    }
    case 4:
        if (!(this->direction->getMapObjectFlags(event->variable[1].i) & 2)) {
            break;
        }
        this->direction->loadMapObjectDefaultMotion(event->variable[1].i, "mo0099");
        event->state++;
        break;
    case 5:
        if (this->direction->getMapObjectFlags(event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishMapObjectMotionLoad(event->variable[1].i, 0);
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
asm BOOL CSceneScriptThread::scriptLoadItemMapObject(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xe8
    add r9, sp, #0x68
    mov r6, r0
    mov r4, r2
    mov r8, #0
    mov r5, r1
    mov r0, r9
    mov r1, r8
    mov r2, #0x80
    bl MI_CpuFill8
    ldrsb r0, [r5, #0xb]
    cmp r0, #5
    bhi L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80
    mov r7, #1
    add pc, pc, r0, lsl #2
    mov r0, r0
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106944
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106930:
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_021069C4
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106A94
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106AB4
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C20
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C4C
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106944:
    mov r0, r6
    mov r1, r5
    mov r2, r9
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [r6, #0x150]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106970
    ldr r0, [r6, #0x15c]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106970:
    ldr r0, [sp, #0x68]
    ldr r3, =gAllocator
    str r8, [r5, #0x14]
    str r0, [r5, #0x10]
    ldr r0, [sp, #0x6c]
    ldr r1, =ScriptItemIconPkhPath
    str r8, [r5, #0x1c]
    str r0, [r5, #0x18]
    ldr r0, [r3]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_021069B8
    str r8, [sp]
    str r8, [sp, #4]
    str r8, [sp, #8]
    str r7, [sp, #0xc]
    ldr r0, [r3]
    add r2, r5, #0x1c
    bl _ZN7CFileIO12readDeferredEPKcPPvP10CAllocatorlmih
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_021069B8:
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    strb r0, [r5, #0xb]
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_021069C4:
    ldr r0, =gAllocator
    ldr r1, [r5, #0x1c]
    ldr r0, [r0]
    cmp r0, #0
    mvneq r0, #0
    beq L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_021069E0
    bl _ZN7CFileIO11tryFinalizeEPv
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_021069E0:
    cmp r0, #0
    bne L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80
    ldr r1, [r5, #0x18]
    mov r9, #1
    cmp r1, #0x400
    bge L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106A08
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink11getItemDataEi
    cmp r0, #0
    ldrneh r9, [r0, #0x22]
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106A08:
    ldr r1, =ScriptItemIconNameFormat
    add r0, sp, #0x28
    mov r2, r9
    bl sprintf
    ldr r0, [r5, #0x1c]
    add r2, sp, #0x24
    add r3, sp, #0x20
    mov r1, r9
    bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
    ldr r0, =g3DPlaneCtrl
    ldr r3, [sp, #0x20]
    ldr r0, [r0]
    ldr r1, [sp, #0x24]
    ldr r2, =ScriptItemIconPkbPath
    str r8, [sp]
    stmib sp, {r7, r8}
    str r1, [sp, #0xc]
    str r3, [sp, #0x10]
    mov r1, #5
    mov r3, r7
    bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
    str r0, [r5, #0x18]
    ldr r0, =gAllocator
    ldr r1, [r5, #0x1c]
    bl _ZN10CAllocator10deallocateEPv
    mov r0, #0x63
    stmia sp, {r0, r8}
    str r8, [sp, #8]
    str r7, [sp, #0xc]
    ldr r0, [r6]
    ldr r1, [r5, #0x10]
    ldr r2, =ScriptItemMapObjectPrefix
    mov r3, #4
    bl _ZN15CSceneDirection18loadMapObjectModelEiPKciiiii
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C44
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106A94:
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection17getMapObjectFlagsEi
    tst r0, #0x10
    bne L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80
    ldrsb r0, [r5, #0xb]
    add r0, r0, #0x1
    strb r0, [r5, #0xb]
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106AB4:
    ldr r8, [r5, #0x18]
    cmp r8, #0x0
    bne L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106AD0
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection14startMapObjectEi
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C44
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106AD0:
    ldr r0, =g3DPlaneCtrl
    mov r1, r8
    ldr r0, [r0, #0x0]
    bl _ZN10C3DSprFile11tryFinalizeEi
    cmp r0, #0x0
    bgt L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection15getMapObjectKeyEi
    ldr r2, =g3DGameMapObject
    mov r1, r0
    ldr r0, [r2, #0x0]
    bl _ZN16C3DGameMapObject14getObjectModelEi
    bl _ZN6CModel9getResTexEv
    movs r7, r0
    moveq r10, #0x0
    beq L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106B24
    ldr r1, =ItemIconTexResName
    add r0, r7, #0x3c
    bl NNS_G3dGetResDataByName
    mov r10, r0
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106B24:
    cmp r7, #0x0
    ldrneh r0, [r7, #0x34]
    cmpne r0, #0x0
    moveq r0, #0x0
    beq L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106B44
    ldr r1, =ItemIconPlttResName
    add r0, r7, r0
    bl NNS_G3dGetResDataByName
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106B44:
    ldr r11, [r10, #0x0]
    ldr r2, [r7, #0x14]
    ldr r1, [r7, #0x38]
    ldr r9, =g3DPlaneCtrl
    ldrh r10, [r0, #0x0]
    add r3, r7, r1
    ldr r0, [r9, #0x0]
    mov r11, r11, lsl #0x10
    add r2, r7, r2
    add r2, r2, r11, lsr #0xd
    mov r1, r8
    str r2, [sp, #0x1c]
    add r11, r3, r10, lsl #0x3
    bl _ZN12C3DPlaneCtrl14getSheetHeaderEi
    mov r7, r0
    ldr r0, [r9, #0x0]
    mov r1, r8
    bl _ZN12C3DPlaneCtrl15getSheetTexDataEi
    str r0, [sp, #0x18]
    ldr r0, [r9, #0x0]
    mov r1, r8
    bl _ZN12C3DPlaneCtrl16getSheetPlttDataEi
    ldrb r2, [r7, #0x2]
    mov r3, #0x8
    ldrb r1, [r7, #0x3]
    str r0, [sp, #0x14]
    sub r10, r7, r0
    mov r0, r3, lsl r1
    mov r2, r3, lsl r2
    mul r9, r2, r0
    ldrb r0, [r7, #0x4]
    ldr r1, [sp, #0x1c]
    cmp r0, #0x3
    moveq r9, r9, lsr #0x1
    ldr r0, [sp, #0x18]
    mov r2, r9
    bl MI_CpuCopy8
    ldr r0, [sp, #0x14]
    mov r1, r11
    mov r2, r10
    bl MI_CpuCopy8
    ldr r0, [sp, #0x1c]
    mov r1, r9
    bl DC_FlushRange
    mov r0, r11
    mov r1, r10
    bl DC_FlushRange
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection14startMapObjectEi
    ldr r0, =g3DPlaneCtrl
    mov r1, r8
    ldr r0, [r0, #0x0]
    bl _ZN10C3DSprFile7releaseEi
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C44
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C20:
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection17getMapObjectFlagsEi
    tst r0, #0x2
    beq L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    ldr r2, =ScriptItemMapObjectMotion
    bl _ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C44:
    ldrsb r0, [r5, #0xb]
    b L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C78
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C4C:
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    bl _ZN15CSceneDirection17getMapObjectFlagsEi
    tst r0, #0x10
    bne L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80
    ldr r0, [r6, #0x0]
    ldr r1, [r5, #0x10]
    mov r2, r8
    bl _ZN15CSceneDirection25finishMapObjectMotionLoadEii
    ldrsb r0, [r5, #0xb]
    strb r7, [r5, #0xa]
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C78:
    add r0, r0, #1
    strb r0, [r5, #0xb]
L__ZN18CSceneScriptThread23scriptLoadItemMapObjectEP12SScriptEventPl_02106C80:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    ldrsb r0, [r5, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0xe8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CSceneScriptThread::scriptPlaceMapObject(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->placeMapObject(argv[0].i, argv[1].fx, argv[2].fx, argv[3].fx, argv[4].i);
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

BOOL CSceneScriptThread::scriptSetMapObjectScale(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[1].i = argv[0].i;
        if (event->inst->argc >= 4) {
            this->direction->setMapObjectScale(event->variable[1].i, argv[1].fx, argv[2].fx, argv[3].fx, 0);
        } else {
            this->direction->setMapObjectScale(event->variable[1].i, argv[1].fx, argv[1].fx, argv[1].fx, 0);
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

BOOL CSceneScriptThread::scriptMoveCameraPos(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        int axes;
        switch (argv[0].i) {
        case 1:
            axes = 1;
            break;
        case 2:
            axes = 2;
            break;
        case 3:
            axes = 4;
            break;
        }
        VecFx32 vec;
        vec.x = argv[1].fx;
        vec.y = argv[2].fx;
        vec.z = argv[3].fx;
        this->direction->moveCameraPos(vec, axes, argv[4].i, argv[5].i);
        event->state++;
    }
    case 1:
        if ((u16)(gCameraCtrl->getCurrentCamera()->blendFlags & 1) == 0) {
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

BOOL CSceneScriptThread::scriptMoveCameraTarget(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        int axes;
        switch (argv[0].i) {
        case 1:
            axes = 1;
            break;
        case 2:
            axes = 2;
            break;
        case 3:
            axes = 4;
            break;
        }
        VecFx32 vec;
        vec.x = argv[1].fx;
        vec.y = argv[2].fx;
        vec.z = argv[3].fx;
        this->direction->moveCameraTarget(vec, axes, argv[4].i, argv[5].i);
        event->state++;
    }
    case 1:
        if ((u16)(gCameraCtrl->getCurrentCamera()->blendFlags & 2) == 0) {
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

BOOL CSceneScriptThread::scriptRotateCamera(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        int axes;
        switch (argv[0].i) {
        case 1:
            axes = 1;
            break;
        case 2:
            axes = 2;
            break;
        case 3:
            axes = 4;
            break;
        }
        VecFx32 rot;
        rot.x = FX_DEG_TO_IDX(argv[1].fx);
        rot.y = FX_DEG_TO_IDX(argv[2].fx);
        rot.z = FX_DEG_TO_IDX(argv[3].fx);
        this->direction->rotateCamera(rot, axes, argv[4].i, argv[5].i);
        event->state++;
    }
    case 1:
        if ((u16)(gCameraCtrl->getCurrentCamera()->blendFlags & 4) == 0) {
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

BOOL CSceneScriptThread::scriptRotateCameraYaw(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        int axes;
        switch (argv[0].i) {
        case 1:
            axes = 1;
            break;
        case 2:
            axes = 2;
            break;
        case 3:
            axes = 4;
            break;
        }
        VecFx32 *current = gCameraCtrl->getCurrentRotation();
        VecFx32 rot;
        rot.x = current->x;
        rot.z = current->z;
        rot.y = FX_DEG_TO_IDX(argv[1].fx);
        this->direction->rotateCamera(rot, axes, argv[2].i, argv[3].i);
        event->state++;
    }
    case 1:
        if ((u16)(gCameraCtrl->getCurrentCamera()->blendFlags & 4) == 0) {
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

BOOL CSceneScriptThread::scriptSetCameraDistance(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        int axes;
        switch (argv[0].i) {
        case 1:
            axes = 1;
            break;
        case 2:
            axes = 2;
            break;
        case 3:
            axes = 4;
            break;
        }
        this->direction->setCameraDistance(argv[1].fx, axes, argv[2].i, argv[3].i);
        event->state++;
    }
    case 1:
        if ((u16)(gCameraCtrl->getCurrentCamera()->blendFlags & 8) == 0) {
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

BOOL CSceneScriptThread::scriptMoveCameraTargetTo(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        int axes;
        switch (argv[0].i) {
        case 1:
            axes = 1;
            break;
        case 2:
            axes = 2;
            break;
        case 3:
            axes = 4;
            break;
        }
        this->direction->moveCameraTargetTo(argv[1].fx, argv[2].fx, argv[3].fx, axes, argv[4].i, argv[5].i);
        event->state++;
        break;
    }
    case 1:
        if ((u16)(gCameraCtrl->getCurrentCamera()->blendFlags & 2) == 0) {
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

BOOL CSceneScriptThread::scriptRestoreCamera(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->restoreCamera();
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

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptLoadMagicCamera(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        this->direction->loadMagicCamera(this->resolveActCode(argv[0].i) * 100);
        event->state++;
        break;
    case 1:
        if (this->direction->isMagicCameraLoaded()) {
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
asm BOOL CSceneScriptThread::scriptLoadMagicCamera(SScriptEvent *event, s32 *result)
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
    ldrsb r0, [r5, #0xb]
    cmp r0, #0
    beq L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_0210769C
    cmp r0, #1
    beq L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_021076F0
    b L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_02107710
L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_0210769C:
    mov r0, r6
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [r6, #0x150]
    cmp r0, #0
    bne L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_02107710
    ldr r2, [sp]
    mov r0, #0x64
    cmp r2, #0
    beq L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_021076D0
    b L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_021076D4
L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_021076D0:
    ldr r2, [r6, #0x13c]
L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_021076D4:
    mul r1, r2, r0
    ldr r0, [r6]
    bl _ZN15CSceneDirection15loadMagicCameraEi
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    b L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_02107710
L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_021076F0:
    ldr r0, [r6]
    bl _ZN15CSceneDirection19isMagicCameraLoadedEv
    cmp r0, #0
    ldrnesb r0, [r5, #0xb]
    movne r1, #1
    strneb r1, [r5, #0xa]
    addne r0, r0, #1
    strneb r0, [r5, #0xb]
L__ZN18CSceneScriptThread21scriptLoadMagicCameraEP12SScriptEventPl_02107710:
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

BOOL CSceneScriptThread::scriptPlayMagicCameraClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        this->direction->playMagicCameraClip(argv[0].c);
        event->state++;
    case 1:
        if (this->direction->isMagicCameraClipDone()) {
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

BOOL CSceneScriptThread::scriptWaitMagicCameraClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        event->wait = TRUE;
        event->state++;
    case 1:
        if (this->direction->isMagicCameraClipDone()) {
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

BOOL CSceneScriptThread::scriptResetFieldUnitsToIdle(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    gUtilGame->resetAllFieldUnitsToIdle();
    event->state++;
    event->complete = TRUE;
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptBeginCutscene(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->actCode = argv[0].i;
        if (this->skip) {
            break;
        }
        gWorldScale.scaleChar = gWorldScale.defaultScaleChar;
        gWorldScale.scaleEffect = gWorldScale.defaultScaleEffect;
        gWorldScale.scaleMap = gWorldScale.defaultScaleMap;
        gWorldScale.scaleMapObject = gWorldScale.defaultScaleMapObject;
        gWorldScale.scaleCamera = gWorldScale.defaultScaleCamera;
        this->direction->loadStageMap(0, gCutsceneMapNodeName, 1);
        this->direction->loadEncountHud();
        this->direction->loadReplayHud();
        event->state++;
        break;
    case 1:
        if (this->direction->isStageMapLoaded(0)) {
            event->state++;
        }
        break;
    case 2:
        if (this->direction->getStageMapFlags(0) & 2) {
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

BOOL CSceneScriptThread::scriptEndCutscene(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->releaseStageMap(0);
        this->direction->releaseMapObject(16);
        gWorldScale.scaleChar = FX32_ONE;
        gWorldScale.scaleEffect = FX32_ONE;
        gWorldScale.scaleMap = FX32_ONE;
        gWorldScale.scaleMapObject = FX32_ONE;
        gWorldScale.scaleCamera = FX32_ONE;
        this->direction->releaseEncountHud();
        this->direction->releaseTpGauge();
        this->direction->releaseReplayHud();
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

BOOL CSceneScriptThread::scriptSetStageAtBall(SScriptEvent *event, s32 *result)
{
    VecFx32 pos;
    pos.x = gBall.pos.x;
    pos.y = gBall.pos.y;
    pos.z = gBall.pos.z;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        if (pos.x < gFieldEnvData.fieldBounds[0] + FX32_CONST(8)) {
            pos.x = gFieldEnvData.fieldBounds[0] + FX32_CONST(8);
        }
        if (pos.x > gFieldEnvData.fieldBounds[2] - FX32_CONST(8)) {
            pos.x = gFieldEnvData.fieldBounds[2] - FX32_CONST(8);
        }
        if (pos.y < gFieldEnvData.fieldBounds[1] + FX32_CONST(8)) {
            pos.y = gFieldEnvData.fieldBounds[1] + FX32_CONST(8);
        }
        if (pos.y > gFieldEnvData.fieldBounds[3] - FX32_CONST(8)) {
            pos.y = gFieldEnvData.fieldBounds[3] - FX32_CONST(8);
        }
        if (this->skip) {
            break;
        }
        const SBallSyncState *packet = gUtilGame->getCurrentReplayBall(FALSE);
        int unit = packet->ownerUnitIdx;
        if (unit < 0) {
            unit = packet->lastOwnerUnitIdx;
        }
        this->direction->setStageMapAt(0, &pos, unit, argv[0].fx, argv[1].fx, argv[2].i);
        event->state++;
    }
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

BOOL CSceneScriptThread::scriptMoveStage(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->moveStageMap(0, argv[4].i, -argv[0].fx, argv[1].fx, -argv[2].fx, 0, argv[3].fx);
        event->state++;
    case 1:
        if (!event->wait || !(this->direction->getStageMapFlags(0) & 0x100)) {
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
BOOL CSceneScriptThread::scriptSetStageDir(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->rotateStageMap(0, 0, FX_IDX_TO_DEG(DirectionToAngle((argv[0].i + 1) & 7)), 0, 0);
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
#else
asm BOOL CSceneScriptThread::scriptSetStageDir(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x88
    add r8, sp, #8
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
    beq L__ZN18CSceneScriptThread17scriptSetStageDirEP12SScriptEventPl_02107DF8
    cmp r0, #1
    beq L__ZN18CSceneScriptThread17scriptSetStageDirEP12SScriptEventPl_02107E60
    b L__ZN18CSceneScriptThread17scriptSetStageDirEP12SScriptEventPl_02107E74
L__ZN18CSceneScriptThread17scriptSetStageDirEP12SScriptEventPl_02107DF8:
    mov r0, r7
    mov r1, r6
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    ldr r0, [sp, #8]
    add r0, r0, #1
    and r0, r0, #7
    bl _Z16DirectionToAngleh
    str r4, [sp]
    mov r3, r0
    mov r1, #0x1680000
    str r4, [sp, #4]
    ldr r0, [r7]
    umull r2, r1, r3, r1
    mla r1, r3, r4, r1
    adds r2, r2, #0x80000
    adc r1, r1, r4
    mov r3, r2, lsr #0x14
    orr r3, r3, r1, lsl #12
    mov r1, r4
    mov r2, r4
    bl _ZN15CSceneDirection14rotateStageMapEillli
    ldrsb r0, [r6, #0xb]
    add r0, r0, #1
    strb r0, [r6, #0xb]
L__ZN18CSceneScriptThread17scriptSetStageDirEP12SScriptEventPl_02107E60:
    ldrsb r0, [r6, #0xb]
    mov r1, #1
    strb r1, [r6, #0xa]
    add r0, r0, #1
    strb r0, [r6, #0xb]
L__ZN18CSceneScriptThread17scriptSetStageDirEP12SScriptEventPl_02107E74:
    cmp r5, #0
    ldrnesb r0, [r6, #0xa]
    strne r0, [r5]
    ldrsb r0, [r6, #0xa]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x88
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif
