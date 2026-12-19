// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame21isMatchStoppedOrEventEv(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _Z21GetUnitPitchSideByIdxi(void);
void _Z7GetUniti(void);
void _ZN4Unit8isActiveEv(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN4Unit6canActEv(void);
void _ZN9CUtilGame18calcExactCoordDistEllll(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame18allocEncountRecordEv(void);
void _ZN9CUtilGame14resetMatchSlotEv(void);
void _ZN9CUtilGame23areUnitsFacingEachOtherEii(void);
void _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i(void);
void _Z23SetEncountAttackerPowerPvi(void);
void _Z23SetEncountDefenderPowerPvi(void);
void _ZN9CUtilGame20resetPassTargetStateEv(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
}
#endif

int CUtilGame::collectAvailableCommands(Unit *unit, Unit *opponent, int mode, BOOL isDefense, int *outCmds, int maxCount)
{
    int i;
    int count = 0;
    if (unit == NULL) {
        return 0;
    }
    BOOL isFever = isTeamFeverActive(GetUnitTeamIdx(unit));
    for (i = 0; i < 6; i++) {
        int cmdId = gLogicThink.getUnitCommandInMode(unit, mode, isDefense, i, isFever);
        if (cmdId != 0 && canUnitUseCommand(unit, opponent, cmdId, mode, isDefense, isFever, 0, 0)) {
            if (outCmds != NULL && count < maxCount) {
                outCmds[count] = cmdId;
            }
            if (outCmds == NULL || count < maxCount) {
                count++;
            }
        }
    }
    return count;
}

BOOL CUtilGame::hasAnyCommandInMode(Unit *unit, int mode, BOOL isDefense)
{
    int i;
    BOOL isFever = isTeamFeverActive(GetUnitTeamIdx(unit));
    for (i = 0; i < 6; i++) {
        if (gLogicThink.getUnitCommandInMode(unit, mode, isDefense, i, isFever) != 0) {
            return TRUE;
        }
    }
    return FALSE;
}

BOOL CUtilGame::hasAnyUsableCommand(Unit *unit, Unit *opponent, int mode, BOOL isDefense)
{
    int i;
    BOOL isFever = isTeamFeverActive(GetUnitTeamIdx(unit));
    for (i = 0; i < 6; i++) {
        int cmdId = gLogicThink.getUnitCommandInMode(unit, mode, isDefense, i, isFever);
        if (cmdId != 0 && canUnitUseCommand(unit, opponent, cmdId, mode, isDefense, isFever, 0, 0)) {
            return TRUE;
        }
    }
    return FALSE;
}

u8 *CUtilGame::allocCommandEventState(void)
{
    if (gGameData.isWirelessMatch && !gWirelessUtil.isHost) {
        cmdEventStateIdx = 0;
        return cmdEventStates;
    }
    cmdEventStateIdx++;
    if (cmdEventStateIdx >= 4) {
        cmdEventStateIdx = 0;
    }
    cmdEventStates[cmdEventStateIdx] = 0;
    return &cmdEventStates[cmdEventStateIdx];
}

u8 *CUtilGame::getCurrentCommandEventState(void)
{
    int idx = cmdEventStateIdx;
    if (gGameData.isWirelessMatch && !gWirelessUtil.isHost) {
        return cmdEventStates;
    }
    if (isEventPlaying()) {
        idx = getActiveRecordIndices()[8];
    }
    if (idx < 0) {
        return NULL;
    }
    return &cmdEventStates[idx];
}

void CUtilGame::updateCommandEventState(Unit *unit, int cmdId)
{
    if (isEventPlaying()) {
        return;
    }
    if (unit == NULL) {
        return;
    }
    s8 slot;
    for (slot = 0; slot < 6; slot++) {
        if (cmdId == unit->getSpCmd(slot)) {
            break;
        }
    }
    if (slot >= 6) {
        return;
    }
    u8 *state = allocCommandEventState();
    *state = unit->getSaveData()->spCmdCnt[slot];
    getActiveEventPacket(0)[8] = cmdEventStateIdx;
}

BOOL CUtilGame::isUnitInSkillZone(Unit *unit)
{
    if (unit == NULL) {
        return FALSE;
    }
    for (s16 slot = 0; slot < 6; slot++) {
        SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(unit->getSpCmd(slot));
        if (cmdInfo != NULL &&
            unit->getCurrentTp() >= cmdInfo->calcEffectiveTpCost(unit) &&
            (cmdInfo->chainFlags & 6) != 0 &&
            (unit->thinkState->lockedCmdBits & (1 << slot)) == 0 &&
            gLogicThink.canUnitUseChainCommand(unit, cmdInfo, 0)) {
            return TRUE;
        }
    }
    return FALSE;
}

#ifdef NONMATCHING
void CUtilGame::startEncountBattle(int attackerIdx, int defenderIdx)
{
    if (gGameData.isWirelessMatch && !gWirelessUtil.isHost) {
        return;
    }
    if (isMatchStoppedOrEvent()) {
        return;
    }
    if (getBallZoneIdx() != 0) {
        return;
    }

    int nearUnits[2][4];
    fx32 nearDists[2][4];
    for (int i = 0; i < 4; i++) {
        nearDists[0][i] = 0x7FFFFFFF;
        nearUnits[0][i] = -1;
        nearDists[1][i] = 0x7FFFFFFF;
        nearUnits[1][i] = -1;
    }

    int ownerSide = GetUnitPitchSideByIdx(gBall.ownerUnitIdx);
    nearDists[ownerSide][0] = (fx32)0x80000000;
    nearUnits[ownerSide][0] = gBall.ownerUnitIdx;

    for (int i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit == NULL || !unit->isActive() || !unit->isOnField() || i == gBall.ownerUnitIdx || !unit->canAct()) {
            continue;
        }
        fx32 dx = unit->fieldPresence->pos.x - gBall.pos.x;
        if (dx < 0) {
            dx = -dx;
        }
        fx32 dy = unit->fieldPresence->pos.y - gBall.pos.y;
        if (dy < 0) {
            dy = -dy;
        }
        if (dx > FX32_CONST(48.0) || dy > FX32_CONST(48.0)) {
            continue;
        }
        fx32 dist = calcExactCoordDist(gBall.pos.x, gBall.pos.y, unit->fieldPresence->pos.x, unit->fieldPresence->pos.y);
        if (dist > FX32_CONST(48.0)) {
            continue;
        }
        int side = GetUnitPitchSideByIdx(i);
        nearDists[side][3] = dist;
        nearUnits[side][3] = i;
        for (int j = 2; j >= 0; j--) {
            if (nearDists[side][j] <= dist) {
                break;
            }
            nearDists[side][j + 1] = nearDists[side][j];
            nearUnits[side][j + 1] = nearUnits[side][j];
            nearDists[side][j] = dist;
            nearUnits[side][j] = i;
        }
    }

    for (int i = 1; i < 3; i++) {
        Unit *u0 = GetUnit(nearUnits[0][i]);
        if (nearUnits[0][i - 1] == nearUnits[0][i] || (u0 != NULL && isEffectiveGoalkeeper(u0))) {
            nearUnits[0][i] = nearUnits[0][i + 1];
        }
        Unit *u1 = GetUnit(nearUnits[1][i]);
        if (nearUnits[1][i - 1] == nearUnits[1][i] || (u1 != NULL && isEffectiveGoalkeeper(u1))) {
            nearUnits[1][i] = nearUnits[1][i + 1];
        }
    }

    EncountRecord *rec = allocEncountRecord();
    resetMatchSlot()->blockerDuel = 0;
    if (areUnitsFacingEachOther(attackerIdx, defenderIdx)) {
        rec->encountFlags |= 8;
    } else {
        rec->encountFlags &= ~8;
    }

    int atkSide = GetUnitPitchSideByIdx(gBall.ownerUnitIdx);
    int defSide = (atkSide == 0) ? 1 : 0;

    for (int i = 0; i < 3; i++) {
        int aIdx = nearUnits[atkSide][i];
        if (aIdx >= 0) {
            if (attackerIdx == aIdx) {
                if (rec->attackerFlag != 0) {
                    rec->attackerIds[rec->attackerFlag] = rec->attackerIds[0];
                    rec->attackerAnimRoles[rec->attackerFlag] = 0;
                }
                rec->attackerIds[0] = (s8)attackerIdx;
                rec->attackerAnimRoles[0] = 1;
            } else {
                rec->attackerIds[rec->attackerFlag] = (s8)aIdx;
                rec->attackerAnimRoles[rec->attackerFlag] = 0;
            }
            rec->attackerFlag++;
        }
        int dIdx = nearUnits[defSide][i];
        if (dIdx >= 0) {
            if (defenderIdx == dIdx) {
                if (rec->defenderFlag != 0) {
                    rec->defenderIds[rec->defenderFlag] = rec->defenderIds[0];
                    rec->defenderAnimRoles[rec->defenderFlag] = 0;
                }
                rec->defenderIds[0] = (s8)defenderIdx;
                rec->defenderAnimRoles[0] = 2;
            } else {
                rec->defenderIds[rec->defenderFlag] = (s8)dIdx;
                rec->defenderAnimRoles[rec->defenderFlag] = 0;
            }
            rec->defenderFlag++;
        }
    }

    Unit *atkUnit = GetUnit(rec->attackerIds[0]);
    Unit *defUnit = GetUnit(rec->defenderIds[0]);
    SetEncountAttackerPower(rec, calcUnitCommandBasePower(atkUnit, NULL, 1, 0, 1, defUnit, 0));
    SetEncountDefenderPower(rec, calcUnitCommandBasePower(defUnit, NULL, 3, 0, 1, atkUnit, 0));
    rec->resultType = 0;
    resetPassTargetState();
    setMatchPlayState(1);
}
#else
asm void CUtilGame::startEncountBattle(int attackerIdx, int defenderIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x50
    ldr r3, =gGameData
    mov r5, r0
    ldrb r0, [r3, #0x1a]
    mov r4, r1
    mov r11, r2
    cmp r0, #0
    add r6, sp, #0x10
    beq check_stopped
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    addeq sp, sp, #0x50
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_stopped:
    mov r0, r5
    bl _ZN9CUtilGame21isMatchStoppedOrEventEv
    cmp r0, #0
    addne sp, sp, #0x50
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r5
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    addne sp, sp, #0x50
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mvn r7, #0x80000000
    mov r8, #0
    sub r1, r7, #0x80000000
    add r3, sp, #0x30
    add r2, sp, #0x40
    add r0, sp, #0x20
    b init_cond
init_body:
    str r7, [r3, r8, lsl #2]
    str r1, [r6, r8, lsl #2]
    str r7, [r2, r8, lsl #2]
    str r1, [r0, r8, lsl #2]
    add r8, r8, #1
init_cond:
    cmp r8, #4
    blt init_body
    ldr r6, =gBall
    mov r7, #0
    ldr r0, [r6, #0x48]
    bl _Z21GetUnitPitchSideByIdxi
    ldr r1, [r6, #0x48]
    add r8, sp, #0x10
    add r2, sp, #0x30
    mov r3, #0x80000000
    str r3, [r2, r0, lsl #4]
    str r1, [r8, r0, lsl #4]
    mov r9, r7
    b scan_cond
scan_body:
    mov r0, r9
    bl _Z7GetUniti
    movs r10, r0
    beq scan_next
    bl _ZN4Unit8isActiveEv
    cmp r0, #0
    beq scan_next
    mov r0, r10
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    ldrne r0, [r6, #0x48]
    cmpne r9, r0
    beq scan_next
    mov r0, r10
    bl _ZN4Unit6canActEv
    cmp r0, #0
    beq scan_next
    ldr r1, [r10, #0x84]
    ldr r0, [r6]
    ldr r1, [r1]
    subs r2, r1, r0
    ldr r0, [r10, #0x84]
    rsbmi r2, r2, #0
    ldr r1, [r0, #4]
    ldr r0, [r6, #4]
    subs r0, r1, r0
    rsbmi r0, r0, #0
    cmp r2, #0x30000
    cmple r0, #0x30000
    bgt scan_next
    ldr r0, [r10, #0x84]
    ldr r1, [r0, #4]
    ldr r3, [r0]
    mov r0, r5
    str r1, [sp]
    ldmia r6, {r1, r2}
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    mov r10, r0
    cmp r10, #0x30000
    bgt scan_next
    mov r0, r9
    bl _Z21GetUnitPitchSideByIdxi
    add r1, sp, #0x30
    add r12, r1, r0, lsl #4
    add r3, r8, r0, lsl #4
    str r10, [r12, #0xc]
    str r9, [r3, #0xc]
    mov lr, #2
    b sort_cond
sort_body:
    ldr r2, [r12, lr, lsl #2]
    cmp r2, r10
    ble scan_next
    ldr r0, [r3, lr, lsl #2]
    add r1, lr, #1
    str r2, [r12, r1, lsl #2]
    str r0, [r3, r1, lsl #2]
    str r10, [r12, lr, lsl #2]
    str r9, [r3, lr, lsl #2]
    sub lr, lr, #1
sort_cond:
    cmp lr, #0
    bge sort_body
scan_next:
    add r9, r9, #1
scan_cond:
    cmp r9, #0x20
    blt scan_body
    mov r9, #1
    add r10, sp, #0x20
    b filter_cond
filter_body:
    ldr r0, [r8, r9, lsl #2]
    bl _Z7GetUniti
    sub r1, r9, #1
    ldr r3, [r8, r1, lsl #2]
    ldr r2, [r8, r9, lsl #2]
    mov r1, r0
    cmp r3, r2
    beq shift_s0
    cmp r1, #0
    beq check_s1
    mov r0, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq check_s1
shift_s0:
    add r0, r9, #1
    ldr r0, [r8, r0, lsl #2]
    str r0, [r8, r9, lsl #2]
check_s1:
    ldr r0, [r10, r9, lsl #2]
    bl _Z7GetUniti
    sub r1, r9, #1
    ldr r3, [r10, r1, lsl #2]
    ldr r2, [r10, r9, lsl #2]
    mov r1, r0
    cmp r3, r2
    beq shift_s1
    cmp r1, #0
    beq filter_next
    mov r0, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq filter_next
shift_s1:
    add r0, r9, #1
    ldr r0, [r10, r0, lsl #2]
    str r0, [r10, r9, lsl #2]
filter_next:
    add r9, r9, #1
filter_cond:
    cmp r9, #3
    blt filter_body
    mov r0, r5
    bl _ZN9CUtilGame18allocEncountRecordEv
    mov r10, r0
    mov r0, r5
    bl _ZN9CUtilGame14resetMatchSlotEv
    strb r7, [r0, #0x2e]
    mov r0, r5
    mov r1, r4
    mov r2, r11
    bl _ZN9CUtilGame23areUnitsFacingEachOtherEii
    cmp r0, #0
    ldrb r0, [r10, #0x12]
    orrne r0, r0, #8
    andeq r0, r0, #0xf7
    strb r0, [r10, #0x12]
    ldr r0, [r6, #0x48]
    bl _Z21GetUnitPitchSideByIdxi
    cmp r0, #0
    mov r3, #1
    movne r3, #0
    mov r1, r4, lsl #0x18
    mov r2, r11, lsl #0x18
    mov r9, #0
    mov r1, r1, asr #0x18
    add r0, r8, r0, lsl #4
    add r6, r8, r3, lsl #4
    mov r2, r2, asr #0x18
    mov r8, #1
    mov lr, #2
    b fill_cond
fill_body:
    ldr r3, [r0, r9, lsl #2]
    cmp r3, #0
    blt fill_def
    cmp r4, r3
    bne fill_atk_sub
    ldrb r3, [r10, #0x10]
    cmp r3, #0
    beq fill_atk_main
    add r3, r10, r3
    ldrsb r12, [r10, #4]
    strb r12, [r3, #4]
    ldrb r3, [r10, #0x10]
    add r3, r10, r3
    strb r7, [r3, #0xa]
fill_atk_main:
    strb r1, [r10, #4]
    strb r8, [r10, #0xa]
    b fill_atk_inc
fill_atk_sub:
    ldrb r12, [r10, #0x10]
    add r12, r10, r12
    strb r3, [r12, #4]
    ldrb r3, [r10, #0x10]
    add r3, r10, r3
    strb r7, [r3, #0xa]
fill_atk_inc:
    ldrb r3, [r10, #0x10]
    add r3, r3, #1
    strb r3, [r10, #0x10]
fill_def:
    ldr r3, [r6, r9, lsl #2]
    cmp r3, #0
    blt fill_next
    cmp r11, r3
    bne fill_def_sub
    ldrb r3, [r10, #0x11]
    cmp r3, #0
    beq fill_def_main
    add r3, r10, r3
    ldrsb r12, [r10, #7]
    strb r12, [r3, #7]
    ldrb r3, [r10, #0x11]
    add r3, r10, r3
    strb r7, [r3, #0xd]
fill_def_main:
    strb r2, [r10, #7]
    strb lr, [r10, #0xd]
    b fill_def_inc
fill_def_sub:
    ldrb r12, [r10, #0x11]
    add r12, r10, r12
    strb r3, [r12, #7]
    ldrb r3, [r10, #0x11]
    add r3, r10, r3
    strb r7, [r3, #0xd]
fill_def_inc:
    ldrb r3, [r10, #0x11]
    add r3, r3, #1
    strb r3, [r10, #0x11]
fill_next:
    add r9, r9, #1
fill_cond:
    cmp r9, #3
    blt fill_body
    ldrsb r0, [r10, #4]
    bl _Z7GetUniti
    mov r8, r0
    ldrsb r0, [r10, #7]
    bl _Z7GetUniti
    mov r6, #0
    mov r4, #1
    mov r7, r0
    str r6, [sp]
    stmib sp, {r4, r7}
    mov r0, r5
    mov r1, r8
    mov r2, r6
    mov r3, r4
    str r6, [sp, #0xc]
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r1, r0
    mov r0, r10
    bl _Z23SetEncountAttackerPowerPvi
    str r6, [sp]
    stmib sp, {r4, r8}
    mov r1, r7
    mov r0, r5
    mov r2, r6
    mov r3, #3
    str r6, [sp, #0xc]
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r1, r0
    mov r0, r10
    bl _Z23SetEncountDefenderPowerPvi
    mov r0, r5
    strb r6, [r10, #0x15]
    bl _ZN9CUtilGame20resetPassTargetStateEv
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17setMatchPlayStateEh
    add sp, sp, #0x50
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
