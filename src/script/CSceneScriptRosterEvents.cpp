// clang-format off
#include "CSceneScriptThread.hpp"
#include "C2DAdventureLogic.hpp"
#include "C2DGChar.hpp"
#include "C3DFieldSprite.hpp"
#include "C3DGameChar.hpp"
#include "CAllocator.hpp"
#include "CDungeonManager.hpp"
#include "CFileIO.hpp"
#include "CLogicThink.hpp"
#include "CRpgWorld.hpp"
#include "CSceneDirection.hpp"
#include "CSceneScriptData.hpp"
#include "CTeamTacticsTable.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "audioplayer.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "random.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN11CLogicThink19getTeamAverageLevelEi(void);
void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
void _ZN18CSceneScriptThread7readU16EPPt(void);
void _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih(void);
}
#endif

extern const char sScoutDataPath[];
extern const char sHeadhuntDataPath[];
extern const char sJinmyakuLevelPath[];
extern const char sRestPointPath[];

BOOL CSceneScriptThread::scriptSetMatchField(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    gGameData.fieldId = (u8)argv[0].i;
    gLogicThink.loadFieldInfo(gGameData.fieldId);
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAddGuestUnit(SScriptEvent *event, s32 *result)
{
    int slot = 0;
    int teamIdx = 1;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    u16 unitNo;
    s32 uniformNo;
    u16 wearNo;
    u16 itemId;
    unitNo = argv[0].i | 0x8000;
    wearNo = argv[2].i;
    itemId = argv[3].i;
    uniformNo = argv[1].i;
    int freeSlot = -1;
    for (; slot < 8; slot++) {
        if (GetUnit(slot) == NULL) {
            freeSlot = slot;
            break;
        }
    }
    int pos;
    for (pos = 1; pos <= 16; pos++) {
        u16 memberNo = gLogicThink.getTeamRosterUnitNo(teamIdx, pos);
        if (memberNo == 0 || !gActiveUnitMan->hasUnit(memberNo, 0)) {
            break;
        }
    }
    if (freeSlot != -1 && pos <= 16) {
        Unit *unit = gLogicThink.spawnUnit(unitNo & 0xFFF, freeSlot, 1, 50, 0);
        if (unit != NULL) {
            UnitSaveSetWearNo(unit->getSaveData(), wearNo);
            unit->setUniformNo((u8)uniformNo, TRUE);
        }
        gLogicThink.equipUnitItemByNo(unitNo, itemId, 0, FALSE);
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRemoveGuestUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    u16 unitNo = argv[0].i | 0x8000;
    gLogicThink.removeUnitFromTeamList(1, unitNo);
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit != NULL) {
        gActiveUnitMan->removeCompanion(unit->companionIdx);
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitTrainingCount(SScriptEvent *event, s32 *result)
{
    int count = 0;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    if (unit != NULL) {
        count = unit->getSaveData()->training_count;
    }
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetScoutDataValue(SScriptEvent *event, s32 *result)
{
    BOOL loaded = FALSE;
    SScoutCandidate candidates[5];
    char path[0x40];
    UScriptVariable argv[32];
    u8 data[4];
    void *dest;
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    SScoutSearchEntry *entry = gLogicThink.scoutSearchData;
    if (entry == NULL) {
        gLogicThink.loadScoutSearchData();
        entry = gLogicThink.scoutSearchData;
        loaded = TRUE;
    }
    int entryCount = gUtilLogic->getScoutSearchCount();
    for (int i = 0; i < entryCount; i++) {
        if (entry->unitNo == argv[0].i) {
            break;
        }
        entry++;
    }
    u8 scoutType = entry->scoutType;
    int candidateCount;
    if (scoutType == 1) {
        candidateCount = gUtilLogic->getScoutCandidates(candidates);
    } else {
        candidateCount = gUtilLogic->getHeadhuntCandidates(candidates);
    }
    if (loaded) {
        gLogicThink.freeScoutSearchData();
    }
    int dataIdx = -1;
    for (int i = 0; i < candidateCount; i++) {
        if (argv[0].i == candidates[i].unitNo) {
            dataIdx = candidates[i].dataIdx;
            break;
        }
    }
    if (dataIdx == -1) {
        return FALSE;
    }
    if (scoutType == 1) {
        STD_CopyString(path, sScoutDataPath);
    } else {
        STD_CopyString(path, sHeadhuntDataPath);
    }
    dest = data;
    if (gAllocator.fileIO) {
        gAllocator.fileIO->readDirect(path, &dest, &gAllocator, (dataIdx - 1) * 4 + 2, 4, FALSE, 1);
    }
    int value = data[0];
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptGetJinmyakuLevel(SScriptEvent *event, s32 *result)
{
    int level;
    UScriptVariable argv[32];
    u8 buf[0x400];
    u16 *cursor;
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    cursor = (u16 *)buf;
    if (gAllocator.fileIO) {
        gAllocator.fileIO->readDirect(sJinmyakuLevelPath, (void **)&cursor, &gAllocator, 0, 0, FALSE, 1);
    }
    int count = this->readU16(&cursor);
    for (int i = 0; i < count; i++) {
        int key = this->readU16(&cursor);
        int value = this->readU16(&cursor);
        if (key == argv[0].i) {
            level = value;
            break;
        }
    }
    if (result != NULL) {
        *result = level;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptGetJinmyakuLevel(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x94
    sub sp, sp, #0x400
    add r9, sp, #0x400
    add r9, r9, #0x14
    mov r5, r0
    mov r4, r2
    mov r6, #0
    mov r7, r1
    mov r0, r9
    mov r1, r6
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r5
    mov r2, r9
    mov r1, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r7, #4]
    ldrsb r0, [r7, #0xb]
    mov r9, #1
    ldr r3, =gAllocator
    add r0, r0, #1
    strb r0, [r7, #0xb]
    strb r9, [r7, #0xa]
    add r0, sp, #0x14
    str r0, [sp, #0x10]
    ldr r0, [r3]
    ldr r1, =sJinmyakuLevelPath
    cmp r0, #0
    beq L_scriptGetJinmyakuLevel_0210D53C
    str r6, [sp]
    str r6, [sp, #4]
    str r6, [sp, #8]
    add r2, sp, #0x10
    str r9, [sp, #0xc]
    bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
L_scriptGetJinmyakuLevel_0210D53C:
    add r7, sp, #0x10
    mov r0, r5
    mov r1, r7
    bl _ZN18CSceneScriptThread7readU16EPPt
    mov r10, r0
    cmp r10, #0
    mov r9, #0
    ble L_scriptGetJinmyakuLevel_0210D594
L_scriptGetJinmyakuLevel_0210D55C:
    mov r0, r5
    mov r1, r7
    bl _ZN18CSceneScriptThread7readU16EPPt
    mov r6, r0
    mov r0, r5
    mov r1, r7
    bl _ZN18CSceneScriptThread7readU16EPPt
    ldr r1, [sp, #0x414]
    cmp r6, r1
    moveq r8, r0
    beq L_scriptGetJinmyakuLevel_0210D594
    add r9, r9, #1
    cmp r9, r10
    blt L_scriptGetJinmyakuLevel_0210D55C
L_scriptGetJinmyakuLevel_0210D594:
    cmp r4, #0
    strne r8, [r4]
    mov r0, #1
    add sp, sp, #0x94
    add sp, sp, #0x400
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptGetRestPointValue(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    u8 buf[0x400];
    u16 *cursor;
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    cursor = (u16 *)buf;
    if (gAllocator.fileIO) {
        gAllocator.fileIO->readDirect(sRestPointPath, (void **)&cursor, &gAllocator, 0, 0, FALSE, 1);
    }
    int count = this->readU16(&cursor);
    int teamLevel = gLogicThink.getTeamAverageLevel(0);
    int value = 50;
    for (int i = 0; i < count; i++) {
        u16 key = this->readU16(&cursor);
        value = this->readU16(&cursor);
        if (teamLevel == key) {
            break;
        }
    }
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptGetRestPointValue(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x94
    sub sp, sp, #0x400
    add r8, sp, #0x400
    add r8, r8, #0x14
    mov r7, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r8
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    ldrsb r0, [r6, #0xb]
    mov r12, #1
    ldr r3, =gAllocator
    add r0, r0, #1
    strb r0, [r6, #0xb]
    strb r12, [r6, #0xa]
    add r0, sp, #0x14
    str r0, [sp, #0x10]
    ldr r0, [r3]
    ldr r1, =sRestPointPath
    cmp r0, #0
    beq L_scriptGetRestPointValue_0210D644
    str r4, [sp]
    str r4, [sp, #4]
    str r4, [sp, #8]
    add r2, sp, #0x10
    str r12, [sp, #0xc]
    bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
L_scriptGetRestPointValue_0210D644:
    add r6, sp, #0x10
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread7readU16EPPt
    mov r10, r0
    mov r9, #0
    ldr r0, =gLogicThink
    mov r1, r9
    bl _ZN11CLogicThink19getTeamAverageLevelEi
    mov r8, r0
    cmp r10, #0
    mov r0, #0x32
    ble L_scriptGetRestPointValue_0210D6A8
L_scriptGetRestPointValue_0210D678:
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread7readU16EPPt
    mov r4, r0
    mov r0, r7
    mov r1, r6
    bl _ZN18CSceneScriptThread7readU16EPPt
    cmp r8, r4
    beq L_scriptGetRestPointValue_0210D6A8
    add r9, r9, #1
    cmp r9, r10
    blt L_scriptGetRestPointValue_0210D678
L_scriptGetRestPointValue_0210D6A8:
    cmp r5, #0
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x94
    add sp, sp, #0x400
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

u16 CSceneScriptThread::readU16(u16 **cursor)
{
    u16 *p = *cursor;
    u16 value = *p++;
    *cursor = p;
    return value;
}
