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
void _Z14GetUnitTeamIdxi(void);
void _Z18FindActiveUnitByNoii(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink13benchUnitByNoEth(void);
void _ZN11CLogicThink13getTeamRosterEi(void);
void _ZN11CLogicThink15getWirelessSeedEv(void);
void _ZN11CLogicThink21deployUnitToFieldByNoEthll(void);
void _ZN11CLogicThink21setUnitRosterPositionEiiii(void);
void _ZN11STeamRoster16findUnitPositionEi(void);
void _ZN11STeamRoster17findEmptyPositionEv(void);
void _ZN11STeamRoster9getUnitNoEi(void);
void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
void _ZN18CSceneScriptThread27evaluateExpressionArgumentsEP12SScriptEventP15UScriptVariable(void);
void _ZN18CSceneScriptThread7readU16EPPt(void);
void _ZN4Unit12isGoalkeeperEv(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih(void);
void _ZN9CUtilGame16updateFieldUnitsEii(void);
void _ZN9CUtilGame18getEventPacketDataEi(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
}
#endif

extern const char sCaptionFormat[];
extern const char sMatchWinJingle[];
extern const char sMatchLossRetryJingle[];
extern const char sMatchLossJingle[];
extern const char sScoutDataPath[];
extern const char sHeadhuntDataPath[];
extern const char sJinmyakuLevelPath[];
extern const char sRestPointPath[];

BOOL CSceneScriptThread::scriptRecruitUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gLogicThink.recruitUnit(0, argv[0].i, argv[2].i, argv[3].i, argv[1].i, argv[4].i != 0);
    if (argv[5].i == 0) {
        Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
        if (unit != NULL) {
            for (int i = 0; i < 6; i++) {
                gLogicThink.markCommandSeen(unit->getSpCmd(i));
            }
        }
    }
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

#pragma optimization_level 2
#pragma opt_propagation off
BOOL CSceneScriptThread::scriptDismissUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    u16 unitNo = argv[0].i;
    int teamIdx = 1;
    if (argv[1].i == 2) {
        unitNo |= 0x8000;
    } else {
        teamIdx = 0;
    }
    if (teamIdx == 0) {
        if (argv[2].i == 0) {
            Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
            if (unit != NULL) {
                for (int i = 0; i < 6; i++) {
                    gLogicThink.markCommandSeen(unit->getSpCmd(i));
                }
            }
        }
        int actorId = g2DAdventureLogic->findUnitActor(unitNo, 0);
        g2DAdventureLogic->detachActor(actorId, TRUE);
        g2DAdventureLogic->removeActor(actorId);
        g2DGChar->removeChar(g2DGChar->findUnitChar(unitNo, 0), TRUE);
    }
    gLogicThink.removeUnitFromParty(teamIdx, unitNo);
    gLogicThink.removeUnitFromTeamList(teamIdx, unitNo);
    gLogicThink.removeUnitFromTeam(teamIdx, unitNo);
    gLogicThink.compactTeamRoster(teamIdx);
    if (teamIdx == 0 && &gUnitMan == gActiveUnitMan) {
        gLogicThink.compactTeamRoster(2);
        gLogicThink.rebuildPartyUnits();
    }
    BOOL done = TRUE;
    if (result != NULL) {
        *result = done;
    }
    return TRUE;
}
#pragma opt_propagation reset
#pragma optimization_level reset

BOOL CSceneScriptThread::scriptResetWirelessMatch(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    gLogicThink.resetWirelessMatchState(0);
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAddItem(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    if (argv[1].i == 0) {
        argv[1].i = 1;
    }
    int count = gLogicThink.addItem(argv[0].i, argv[1].i);
    if (gUtilGame != NULL) {
        SItemData *item = gLogicThink.getItemData(argv[0].i);
        if (item != NULL && item->tail[0x1d - 0x24] == 0x12) {
            gUtilGame->refreshTeamTacticsCmdList(GetUserTeamIdx());
        }
    }
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetFieldUsableWc(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (argv[0].i != 0) {
        gTeamTacticsTable.setFieldUsableWc(argv[1].i, TRUE);
    } else {
        gTeamTacticsTable.setFieldUsableWc(argv[1].i, FALSE);
    }
    BOOL done = TRUE;
    if (result != NULL) {
        *result = done;
    }
    return TRUE;
}
#pragma opt_propagation reset

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetBinderTeamOpen(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (argv[0].i != 0) {
        gTeamTacticsTable.setBinderTeamOpen(argv[1].i, TRUE);
    } else {
        gTeamTacticsTable.setBinderTeamOpen(argv[1].i, FALSE);
    }
    BOOL done = TRUE;
    if (result != NULL) {
        *result = done;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptGetUnitTeamSide(SScriptEvent *event, s32 *result)
{
    int side = 0;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    if (unit != NULL) {
        BOOL isUser = IsUserTeam(unit->getTeamIdx());
        side = 1;
        if (!isUser) {
            side = 2;
        }
    }
    if (result != NULL) {
        *result = side;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetTeamUnitNo(SScriptEvent *event, s32 *result)
{
    int unitNo = 0;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    if (argv[0].i <= 16) {
        unitNo = gLogicThink.getTeamRosterUnitNo(0, argv[0].i);
    } else {
        u16 unitNos[16];
        u16 *list = unitNos;
        int count = gLogicThink.collectActiveTeamUnitNos(0, list, 16, 0);
        if (argv[0].i < count + 17) {
            unitNo = list[(u32)(argv[0].i - 17)];
        }
    }
    if (result != NULL) {
        *result = unitNo;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitRosterPosition(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    argv[0].i = GetScriptUnitRefB(this, argv[0].i);
    int pos = gLogicThink.getUnitRosterPosition(argv[0].i);
    if (result != NULL) {
        *result = pos;
    }
    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptSetUnitRosterPosition(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    int teamIdx = 1;
    if (argv[2].i != 2) {
        teamIdx = 0;
    }
    STeamRoster *roster = gLogicThink.getTeamRoster(teamIdx);
    u16 unitNo = argv[0].i;
    if (teamIdx == 1) {
        unitNo |= 0x8000;
    }
    int newPos = argv[1].i;
    int oldPos = roster->findUnitPosition(unitNo);
    if (oldPos == 0) {
        oldPos = roster->findEmptyPosition();
    }
    u16 otherNo = roster->getUnitNo(newPos - 1);
    gLogicThink.setUnitRosterPosition(teamIdx, unitNo, newPos, TRUE);
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    Unit *other = FindActiveUnitByNo(otherNo, FALSE);
    fx32 unitX = FX32_MIN;
    fx32 unitY = FX32_MIN;
    fx32 otherX = FX32_MIN;
    fx32 otherY = FX32_MIN;
    if (unit != NULL && unit->isOnField() && unit->fieldPresence != NULL) {
        unitX = unit->fieldPresence->pos.x;
        unitY = unit->fieldPresence->pos.y;
    }
    if (other != NULL && other->isOnField() && other->fieldPresence != NULL) {
        otherX = other->fieldPresence->pos.x;
        otherY = other->fieldPresence->pos.y;
    }
    if (unit != NULL && unit->thinkState != NULL) {
        if (newPos >= 1 && newPos <= 11) {
            gLogicThink.deployUnitToFieldByNo(unitNo, newPos, otherX, otherY);
        } else {
            gLogicThink.benchUnitByNo(unitNo, newPos);
        }
    }
    if (other != NULL && other->thinkState != NULL) {
        if (oldPos >= 1 && oldPos <= 11) {
            gLogicThink.deployUnitToFieldByNo(otherNo, oldPos, unitX, unitY);
        } else {
            gLogicThink.benchUnitByNo(otherNo, oldPos);
        }
    }
    if (gUtilGame != NULL) {
        gUtilGame->updateFieldUnits(TRUE, FALSE);
    }
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptSetUnitRosterPosition(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x90
    add r6, sp, #0x10
    mov r8, r0
    mov r10, r2
    mov r4, #0
    mov r5, r1
    mov r0, r6
    mov r1, r4
    mov r2, #0x80
    mov r7, #1
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r5
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r6, r7
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    strb r6, [r5, #0xa]
    add r0, r1, #1
    strb r0, [r5, #0xb]
    ldr r0, [sp, #0x18]
    cmp r0, #2
    movne r6, r4
    ldr r0, =gLogicThink
    mov r1, r6
    bl _ZN11CLogicThink13getTeamRosterEi
    ldr r1, [sp, #0x10]
    mov r8, r0
    mov r0, r1, lsl #0x10
    mov r9, r0, lsr #0x10
    cmp r6, #1
    orreq r9, r9, #0x8000
    mov r0, r8
    mov r1, r9
    ldr r4, [sp, #0x14]
    bl _ZN11STeamRoster16findUnitPositionEi
    movs r5, r0
    bne L_scriptSetUnitRosterPosition_0210A450
    mov r0, r8
    bl _ZN11STeamRoster17findEmptyPositionEv
    mov r5, r0
L_scriptSetUnitRosterPosition_0210A450:
    mov r0, r8
    sub r1, r4, #1
    bl _ZN11STeamRoster9getUnitNoEi
    mov r11, r0
    ldr r0, =gLogicThink
    mov r1, r6
    mov r2, r9
    mov r3, r4
    str r7, [sp]
    bl _ZN11CLogicThink21setUnitRosterPositionEiiii
    mov r6, #0
    mov r0, r9
    mov r1, r6
    bl _Z18FindActiveUnitByNoii
    mov r1, r6
    mov r6, r0
    mov r0, r11
    bl _Z18FindActiveUnitByNoii
    mov r7, r0
    mov r0, #0x80000000
    cmp r6, #0
    str r0, [sp, #0xc]
    str r0, [sp, #8]
    str r0, [sp, #4]
    mov r8, r0
    beq L_scriptSetUnitRosterPosition_0210A4DC
    mov r0, r6
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    ldrne r1, [r6, #0x84]
    cmpne r1, #0
    ldrne r0, [r1]
    strne r0, [sp, #0xc]
    ldrne r0, [r1, #4]
    strne r0, [sp, #8]
L_scriptSetUnitRosterPosition_0210A4DC:
    cmp r7, #0
    beq L_scriptSetUnitRosterPosition_0210A504
    mov r0, r7
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    ldrne r1, [r7, #0x84]
    cmpne r1, #0
    ldrne r0, [r1]
    ldrne r8, [r1, #4]
    strne r0, [sp, #4]
L_scriptSetUnitRosterPosition_0210A504:
    cmp r6, #0
    ldrne r0, [r6, #0x88]
    cmpne r0, #0
    beq L_scriptSetUnitRosterPosition_0210A550
    cmp r4, #1
    blt L_scriptSetUnitRosterPosition_0210A540
    cmp r4, #0xb
    bgt L_scriptSetUnitRosterPosition_0210A540
    ldr r0, =gLogicThink
    ldr r3, [sp, #4]
    mov r1, r9
    mov r2, r4
    str r8, [sp]
    bl _ZN11CLogicThink21deployUnitToFieldByNoEthll
    b L_scriptSetUnitRosterPosition_0210A550
L_scriptSetUnitRosterPosition_0210A540:
    ldr r0, =gLogicThink
    mov r1, r9
    mov r2, r4
    bl _ZN11CLogicThink13benchUnitByNoEth
L_scriptSetUnitRosterPosition_0210A550:
    cmp r7, #0
    ldrne r0, [r7, #0x88]
    mov r6, #1
    cmpne r0, #0
    beq L_scriptSetUnitRosterPosition_0210A5A4
    cmp r5, #1
    blt L_scriptSetUnitRosterPosition_0210A594
    cmp r5, #0xb
    bgt L_scriptSetUnitRosterPosition_0210A594
    ldr r4, [sp, #8]
    ldr r0, =gLogicThink
    ldr r3, [sp, #0xc]
    mov r1, r11
    mov r2, r5
    str r4, [sp]
    bl _ZN11CLogicThink21deployUnitToFieldByNoEthll
    b L_scriptSetUnitRosterPosition_0210A5A4
L_scriptSetUnitRosterPosition_0210A594:
    ldr r0, =gLogicThink
    mov r1, r11
    mov r2, r5
    bl _ZN11CLogicThink13benchUnitByNoEth
L_scriptSetUnitRosterPosition_0210A5A4:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    cmp r0, #0
    beq L_scriptSetUnitRosterPosition_0210A5C0
    mov r1, #1
    mov r2, #0
    bl _ZN9CUtilGame16updateFieldUnitsEii
L_scriptSetUnitRosterPosition_0210A5C0:
    cmp r10, #0
    strne r6, [r10]
    mov r0, #1
    add sp, sp, #0x90
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CSceneScriptThread::scriptGetUnitSpCmdLevel(SScriptEvent *event, s32 *result)
{
    u16 levels[2];
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    if (unit != NULL) {
        gLogicThink.getUnitSpCmdLevels(unit, argv[1].i, levels);
    }
    if (argv[2].i < 1) {
        argv[2].i = 0;
    }
    int level = levels[argv[2].i];
    if (result != NULL) {
        *result = level;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCheckComboCommand(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    Unit *partnerA = FindActiveUnitByNo(argv[2].i, FALSE);
    Unit *partnerB = FindActiveUnitByNo(argv[3].i, FALSE);
    if (unit != NULL) {
        gLogicThink.canUseComboCommand(unit, argv[1].i, partnerA, partnerB);
    }
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptLearnSpCmd(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    int learned = 1;
    if (FindActiveUnitByNo(argv[0].i, FALSE) != NULL) {
        gLogicThink.learnSpCmdByNo(argv[0].i, argv[1].i, argv[2].i);
        if (argv[3].i == 0) {
            gLogicThink.markCommandSeen(argv[1].i);
        }
    } else {
        learned = 0;
    }
    if (result != NULL) {
        *result = learned;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitCommand(SScriptEvent *event, s32 *result)
{
    int cmdId;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    switch (argv[1].i) {
    case 1:
        cmdId = gLogicThink.getUnitCommandInMode(unit, 0, FALSE, argv[2].i, argv[3].i != 0);
        break;
    case 2:
        cmdId = gLogicThink.getUnitCommandInMode(unit, 0, TRUE, argv[2].i, argv[3].i != 0);
        break;
    case 3:
        cmdId = gLogicThink.getUnitCommandInMode(unit, 1, FALSE, argv[2].i, argv[3].i != 0);
        break;
    case 4:
        cmdId = gLogicThink.getUnitCommandInMode(unit, 1, TRUE, argv[2].i, argv[3].i != 0);
        break;
    }
    if (result != NULL) {
        *result = cmdId;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitSpCmdGrade(SScriptEvent *event, s32 *result)
{
    int grade = 0;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    if (unit != NULL) {
        grade = gLogicThink.getUnitSpCmdGrade(unit, argv[1].i);
    }
    if (result != NULL) {
        *result = grade;
    }
    return TRUE;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptGetEventUnitTeamNo(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 unitNo = argv[0].i;
    u8 *packet = gUtilGame->getEventPacketData(0);
    Unit *unit = GetUnit(*(s16 *)(packet + 0x1c));
    int ground = packet[0x25];
    int unitIdx;
    if (gUtilGame->isBallBounceableGround(ground) || ((ground == 0 || ground == 15) && unit != NULL && unit->isGoalkeeper() && gUtilGame->isBallBounceableGround(packet[0x26]))) {
        unitIdx = gUtilGame->getCurrentShootRecord()->shooterIdx;
    } else {
        unitIdx = gUtilGame->getCurrentEncountRecord()->attackerIds[0];
    }
    int teamIdx = GetUnitTeamIdx(unitIdx);
    if (argv[1].i == 1) {
        if (teamIdx != 0) {
            argv[0].i |= 0x8000;
        }
    } else if (teamIdx == 0) {
        argv[0].i |= 0x8000;
    }
    if (result != NULL) {
        *result = unitNo;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptGetEventUnitTeamNo(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x80
    add r6, sp, #0
    mov r8, r0
    mov r5, r2
    mov r7, #0
    mov r4, r1
    mov r0, r6
    mov r1, r7
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r4
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r4, #0xb]
    strb r1, [r4, #0xa]
    ldr r6, =gUtilGame
    add r1, r2, #1
    strb r1, [r4, #0xb]
    str r0, [r4, #4]
    ldr r0, [r6]
    mov r1, r7
    ldr r4, [sp]
    bl _ZN9CUtilGame18getEventPacketDataEi
    mov r7, r0
    ldrsh r0, [r7, #0x1c]
    bl _Z7GetUniti
    ldrb r9, [r7, #0x25]
    mov r8, r0
    ldr r0, [r6]
    mov r1, r9
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L_scriptGetEventUnitTeamNo_0210AA58
    b L_scriptGetEventUnitTeamNo_0210AA98
L_scriptGetEventUnitTeamNo_0210AA58:
    cmp r9, #0
    beq L_scriptGetEventUnitTeamNo_0210AA68
    cmp r9, #0xf
    bne L_scriptGetEventUnitTeamNo_0210AAA8
L_scriptGetEventUnitTeamNo_0210AA68:
    cmp r8, #0
    beq L_scriptGetEventUnitTeamNo_0210AAA8
    mov r0, r8
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    beq L_scriptGetEventUnitTeamNo_0210AAA8
    ldr r6, =gUtilGame
    ldrb r1, [r7, #0x26]
    ldr r0, [r6]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L_scriptGetEventUnitTeamNo_0210AAA8
L_scriptGetEventUnitTeamNo_0210AA98:
    ldr r0, [r6]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xc]
    b L_scriptGetEventUnitTeamNo_0210AAB8
L_scriptGetEventUnitTeamNo_0210AAA8:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldrsb r0, [r0, #4]
L_scriptGetEventUnitTeamNo_0210AAB8:
    bl _Z14GetUnitTeamIdxi
    ldr r1, [sp, #4]
    cmp r1, #1
    bne L_scriptGetEventUnitTeamNo_0210AADC
    cmp r0, #0
    ldrne r0, [sp]
    orrne r0, r0, #0x8000
    strne r0, [sp]
    b L_scriptGetEventUnitTeamNo_0210AAEC
L_scriptGetEventUnitTeamNo_0210AADC:
    cmp r0, #0
    ldreq r0, [sp]
    orreq r0, r0, #0x8000
    streq r0, [sp]
L_scriptGetEventUnitTeamNo_0210AAEC:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

BOOL CSceneScriptThread::scriptGetTeamUnitNoBySide(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    if (argv[1].i == 1) {
        if (!IsUserTeam(0)) {
            argv[0].i |= 0x8000;
        }
    } else if (IsUserTeam(0)) {
        argv[0].i |= 0x8000;
    }
    s32 unitNo = argv[0].i;
    if (result != NULL) {
        *result = unitNo;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMotionSequenceFrames(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    int frames = this->direction->calcMotionSequenceFrames(argv[0].i, argv[1].i, event->inst->argc - 2, &argv[2].i);
    if (result != NULL) {
        *result = frames;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptOverrideMatchSettings(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    if (argv[0].i != 0) {
        gLogicThink.setNextFieldNo(argv[0].i);
    }
    if (argv[1].i != 0) {
        gLogicThink.setNextEnemyTeamNo(argv[1].i);
    }
    if (argv[2].i != 0) {
        gLogicThink.setNextRuleIdx(argv[2].i);
    }
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetTeamMatchId(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    if (argv[0].i == 1) {
        argv[0].i = GetUserTeamIdx();
    } else {
        argv[0].i = GetUserTeamIdx() ^ 1;
    }
    int matchId = gGameData.teamMatchIds[argv[0].u];
    if (result != NULL) {
        *result = matchId;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetWorldProgress(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    void *progress = gRpgWorld.getProgressData();
    if (result != NULL) {
        *result = (s32)progress;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetCaptionText(SScriptEvent *event, s32 *result)
{
    char caption[20];
    char formatted[20];
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    sprintf(formatted, argv[0].c, argv[1].i, argv[2].i, argv[3].i, argv[4].i, argv[5].i, argv[6].i, argv[7].i, argv[8].i,
            argv[9].i, argv[10].i, argv[11].i, argv[12].i, argv[13].i, argv[14].i, argv[15].i);
    sprintf(caption, sCaptionFormat, formatted);
    char *text = gRpgWorld.setCaptionText(caption);
    if (result != NULL) {
        *result = (s32)text;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMatchEndRule(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    int flag = gGameData.matchEndRule;
    if (result != NULL) {
        *result = flag;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCountTeamFieldUnits(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    int teamIdx;
    if (argv[0].i == 1) {
        teamIdx = GetUserTeamIdx();
    } else {
        teamIdx = GetUserTeamIdx() ^ 1;
    }
    int count = gUtilGame->countTeamFieldUnits(teamIdx);
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAdjustStaminaPercent(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gUtilGame->adjustUnitStaminaPercent(argv[0].i, argv[1].i, argv[2].i);
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAdjustTpPercent(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gUtilGame->adjustUnitTpPercent(argv[0].i, argv[1].i, argv[2].i);
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetSpCmdActive(SScriptEvent *event, s32 *result)
{
    u16 unitNos[16];
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    switch (argv[0].i) {
    case -1: {
        int count = gUtilGame->collectTeamRosterUnits(GetUserTeamIdx(), unitNos, 16, FALSE, 0x80);
        for (s16 i = 0; i < count; i++) {
            gLogicThink.setUnitSpCmdActiveByNo(unitNos[i], argv[1].i, argv[2].i);
        }
        break;
    }
    case -2: {
        int count = gUtilGame->collectTeamRosterUnits(GetOpponentTeamIdx(), unitNos, 16, FALSE, 0x80);
        for (s16 i = 0; i < count; i++) {
            gLogicThink.setUnitSpCmdActiveByNo(unitNos[i], argv[1].i, argv[2].i);
        }
        break;
    }
    default:
        gLogicThink.setUnitSpCmdActiveByNo(argv[0].i, argv[1].i, argv[2].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptStartShootBattlePk(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gUtilGame->startScriptedPk(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetBinderSchoolOpen(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (argv[0].i != 0) {
        gTeamTacticsTable.setBinderSchoolOpen(argv[1].i, TRUE);
    } else {
        gTeamTacticsTable.setBinderSchoolOpen(argv[1].i, FALSE);
    }
    BOOL done = TRUE;
    if (result != NULL) {
        *result = done;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptApplyDungeonGame(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    gLogicThink.applyGameRecord(gDungeonManager->getCurrentGameId());
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptStartShootBattleEvent(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gUtilGame->startScriptedShootBattle(argv[0].i, argv[1].i, argv[2].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCountShootBattleResult(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    if (argv[0].i == 1) {
        argv[0].i = GetUserTeamIdx();
    } else {
        argv[0].i = GetUserTeamIdx() ^ 1;
    }
    gUtilGame->clearShootBattleState(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag2(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo((u16)argv[0].i, FALSE);
    if (unit != NULL) {
        switch (argv[1].i) {
        case 0:
            unit->removeLockFlags(2);
            break;
        case 1:
            unit->addLockFlags(2);
            break;
        }
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag40(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag40ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag40AndRemoveFromTeam(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag80(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag80ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag80ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag100(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag100ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag100ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag200(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag200ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag200ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag1(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag1ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag1ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag400(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag400ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag400ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag800(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag800ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag800ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag1000(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag1000ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag1000ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetUnitLockFlag20(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    switch (argv[1].i) {
    case 0:
        gLogicThink.removeUnitLockFlag20ByNo(argv[0].i);
        break;
    case 1:
        gLogicThink.addUnitLockFlag20ByNo(argv[0].i);
        break;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRefreshFieldUnits(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    this->evaluateArgumentsClear(event, argv);
    event->state++;
    event->complete = 1;
    if (gUtilGame != NULL) {
        gLogicThink.syncTeamRosterPositions(0);
        gLogicThink.syncTeamRosterPositions(1);
        gUtilGame->rebuildThinkUnitTable();
        if (argv[0].i == 0) {
            g3DFieldSprite->finalize(TRUE);
            g3DFieldSprite->initField(0x7E7F, TRUE);
        }
    }
    *result = TRUE;
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetTeamCaptain(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo((u16)argv[0].i, FALSE);
    if (unit != NULL) {
        gLogicThink.getTeamInfo(unit->getTeamIdx())->tir.unitno_captain = argv[0].i;
        gLogicThink.setTeamCaptainByNo(unit->getTeamIdx(), argv[0].i);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::evaluateExpressionArguments(SScriptEvent *event, UScriptVariable *argv)
{
    SScriptInstruction *inst = event->inst;
    BOOL done = TRUE;
    int typeWords = CSceneScriptData::getArgTypeWords(inst);
    s32 value;
    for (int i = 0; i < inst->argc; i++) {
        if (CSceneScriptData::getArgType(inst, i) == SCRIPT_ARGTYPE_EXPR) {
            event = this->findEventByNum(event, CSceneScriptData::getArg(inst, typeWords, i));
            if (!event->complete) {
                this->executeEvent(event, &value);
                if (event->complete) {
                    argv[i].i = value;
                } else {
                    done = FALSE;
                }
            }
            if (event->next != NULL) {
                event = event->next;
            } else {
                event = event + 1;
            }
        }
    }
    return done;
}

#ifdef NONMATCHING
BOOL CSceneScriptThread::scriptAssignVariable(SScriptEvent *event, s32 *result)
{
    s32 value = 0;
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, event->variable);
        event->wait = 1;
        event->state++;
    case 1:
        if (this->evaluateExpressionArguments(event, event->variable)) {
            s32 *dst = event->variable[0].p;
            event->complete = 1;
            value = event->variable[1].i;
            *dst = value;
        }
        break;
    }
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}
#else
asm BOOL CSceneScriptThread::scriptAssignVariable(SScriptEvent *event, s32 *result)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r6, r1
    ldrsb r3, [r6, #0xb]
    mov r7, r0
    mov r5, r2
    cmp r3, #0
    mov r4, #0
    beq L_scriptAssignVariable_0210BE74
    cmp r3, #1
    beq L_scriptAssignVariable_0210BE94
    b L_scriptAssignVariable_0210BEBC
L_scriptAssignVariable_0210BE74:
    add r2, r6, #0xc
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r6, #0xb]
    mov r2, #1
    str r0, [r6, #4]
    add r0, r1, #1
    strb r2, [r6, #9]
    strb r0, [r6, #0xb]
L_scriptAssignVariable_0210BE94:
    mov r0, r7
    mov r1, r6
    add r2, r6, #0xc
    bl _ZN18CSceneScriptThread27evaluateExpressionArgumentsEP12SScriptEventP15UScriptVariable
    cmp r0, #0
    movne r1, #1
    ldrne r0, [r6, #0xc]
    ldrne r4, [r6, #0x10]
    strneb r1, [r6, #0xa]
    strne r4, [r0]
L_scriptAssignVariable_0210BEBC:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

BOOL CSceneScriptThread::scriptCompareEqual(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = (argv[0].i == argv[1].i) ? 1 : 0;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCompareNotEqual(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = (argv[0].i != argv[1].i) ? 1 : 0;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCompareLess(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = (argv[0].i < argv[1].i) ? 1 : 0;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCompareLessEqual(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = (argv[0].i <= argv[1].i) ? 1 : 0;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCompareGreater(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = (argv[0].i > argv[1].i) ? 1 : 0;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptCompareGreaterEqual(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    if (result != NULL) {
        *result = (argv[0].i >= argv[1].i) ? 1 : 0;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAdd(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = argv[0].i + argv[1].i;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSubtract(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = argv[0].i - argv[1].i;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptMultiply(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = argv[0].i * argv[1].i;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptDivide(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = argv[0].i / argv[1].i;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptModulo(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = argv[0].i % argv[1].i;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptBitAnd(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    s32 value = argv[0].i;
    for (int i = 1; i < event->inst->argc; i++) {
        value &= argv[i].i;
    }
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptBitOr(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = 0;
    for (int i = 0; i < event->inst->argc; i++) {
        value |= argv[i].i;
    }
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptLogicalNot(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    BOOL value = TRUE;
    if (argv[0].i != 0) {
        value = FALSE;
    }
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRandomRange(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = Random::RandA(argv[1].i - argv[0].i + 1);
    value += argv[0].i;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptStringEqual(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    BOOL value = (STD_CompareString(argv[1].c, argv[0].c) == 0) ? 1 : 0;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptIntToFx32(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = argv[0].i << FX32_SHIFT;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptFx32ToInt(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    s32 value = argv[0].fx >> FX32_SHIFT;
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

int GetScriptUnitRefA(void *thread, int unit)
{
    if (unit == 0) {
        return 0;
    }
    return IsUserTeam(GetUnitTeamIdx((Unit *)unit));
}

int GetScriptUnitRefB(void *thread, int unitNo)
{
    if (gGameData.isWirelessMatch || (gUtilGame != NULL && gUtilGame->isMatchHudVisible())) {
        return unitNo;
    }
    if (!(unitNo & 0x8000) && gActiveUnitMan->hasUnit(unitNo, 1)) {
        unitNo |= 0x8000;
    }
    return unitNo;
}

u8 *FindActiveUnitByScriptArg(void *thread, int unitNo)
{
    u8 *pos = NULL;
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit != NULL) {
        pos = gUtilGame->getUnitFieldPosByIdx(unit->companionIdx, FALSE);
    }
    return pos;
}

BOOL CSceneScriptThread::event_3xxx_extra(SScriptEvent *event, s32 *result)
{
    s32 ret;
    BOOL ok;
    switch (event->inst->id) {
        case 0x308F:
            ok = this->scriptActivateUtilLogic(event, &ret);
            break;
        case 0x3090:
            ok = this->scriptUnloadScriptSlot10(event, &ret);
            break;
        case 0x3091:
            ok = this->scriptUnloadScriptSlot9(event, &ret);
            break;
        case 0x30F2:
            ok = this->scriptPlayMatchResultJingle(event, &ret);
            break;
        case 0x30F3:
            ok = this->scriptWaitCharModelsReady(event, &ret);
            break;
        case 0x30F4:
            ok = this->scriptIsUserTeamFullyRecovered(event, &ret);
            break;
        case 0x30F5:
            ok = this->scriptSetCurrentPractice(event, &ret);
            break;
        case 0x30F6:
            ok = this->scriptUnlockPracticeRecord(event, &ret);
            break;
        case 0x30F7:
            ok = this->scriptCountPracticeRecordCleared(event, &ret);
            break;
        case 0x30F8:
            ok = this->scriptSetMatchField(event, &ret);
            break;
        case 0x30F9:
            ok = this->scriptAddGuestUnit(event, &ret);
            break;
        case 0x30FA:
            ok = this->scriptRemoveGuestUnit(event, &ret);
            break;
        default:
            ok = this->event_default(event, &ret);
            break;
    }
    if (result != NULL) {
        *result = ret;
    }
    return ok;
}

BOOL CSceneScriptThread::event_4xxx_extra(SScriptEvent *event, s32 *result)
{
    s32 ret;
    BOOL ok;
    switch (event->inst->id) {
        case 0x40A9:
            ok = this->scriptGetUnitTrainingCount(event, &ret);
            break;
        case 0x40AA:
            ok = this->scriptGetScoutDataValue(event, &ret);
            break;
        case 0x40AB:
            ok = this->scriptGetJinmyakuLevel(event, &ret);
            break;
        case 0x40B0:
            ok = this->scriptGetRestPointValue(event, &ret);
            break;
        default:
            ok = this->event_default(event, &ret);
            break;
    }
    if (result != NULL) {
        *result = ret;
    }
    return ok;
}

BOOL CSceneScriptThread::scriptActivateUtilLogic(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    gUtilLogic->setLogicActive(TRUE);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptUnloadScriptSlot10(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    gPlayLoader.unloadScriptSlot(10, TRUE);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptUnloadScriptSlot9(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    gPlayLoader.unloadScriptSlot(9, TRUE);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptPlayMatchResultJingle(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    MatchEventSyncRecord *rec = gUtilGame->getActiveEventRecord();
    if (rec != NULL) {
        if (rec->eventType == GetUserTeamIdx()) {
            gAudioPlayer.openStream(0, sMatchWinJingle, 0);
        } else if (gLogicThink.isLossRetryEnabled()) {
            gAudioPlayer.openStream(0, sMatchLossRetryJingle, 0);
        } else {
            gAudioPlayer.openStream(0, sMatchLossJingle, 0);
        }
        gAudioPlayer.playStream(0, NULL);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptWaitCharModelsReady(SScriptEvent *event, s32 *result)
{
    if (g3DGameChar->areModelsReady()) {
        event->state++;
        event->complete = 1;
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptIsUserTeamFullyRecovered(SScriptEvent *event, s32 *result)
{
    BOOL recovered = TRUE;
    for (int i = 0; i < 16; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isActive() == TRUE) {
            s16 tp = unit->getCurrentTp();
            s16 maxTp = unit->getMaxTp();
            s16 st = unit->getCurrentSt();
            s16 maxSt = unit->getMaxSt();
            if (maxTp > tp || maxSt > st) {
                recovered = FALSE;
            }
        }
    }
    st_team_info *info = gLogicThink.getTeamInfo(0);
    gLogicThink.updateTeamMaxTp(0);
    u8 teamTp = info->tp_current_;
    if (teamTp < gLogicThink.getTeamMaxTp(0)) {
        recovered = FALSE;
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = recovered;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetCurrentPractice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    if (argv[0].i >= 0 && argv[0].i < 16) {
        gCurrentPracticeIdx = argv[0].i;
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptUnlockPracticeRecord(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    if (argv[0].i >= 0 && argv[0].i < 16) {
        gPracticeRecords[argv[0].i].unlocked = TRUE;
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma optimization_level 2
BOOL CSceneScriptThread::scriptCountPracticeRecordCleared(SScriptEvent *event, s32 *result)
{
    int count = 0;
    int i;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    if (argv[0].i >= 0 && argv[0].i < 16) {
        SPracticeRecord record = gPracticeRecords[argv[0].i];
        for (i = 0; i < 33; i++) {
            if ((u16)((record.cells[i] & 0x1C) >> 2) == 3) {
                count++;
            }
        }
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}
#pragma optimization_level reset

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
    u32 seed = gLogicThink.getWirelessSeed();
    int value = 50;
    for (int i = 0; i < count; i++) {
        u16 key = this->readU16(&cursor);
        value = this->readU16(&cursor);
        if (seed == key) {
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
    bl _ZN11CLogicThink15getWirelessSeedEv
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
