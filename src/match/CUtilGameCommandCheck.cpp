// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _ZN9CUtilGame17isTeamFeverActiveEi(void);
void _ZN11CLogicThink20selectDribbleBaseCmdEP4Unitii(void);
void _ZN11CLogicThink23selectDribbleSpecialCmdEP4Unitiii(void);
void _ZN11CLogicThink18selectBlockBaseCmdEP4Unitii(void);
void _ZN11CLogicThink21selectBlockSpecialCmdEP4Unitiii(void);
void _ZN11CLogicThink17selectBestUnitCmdEP4Unitiiii(void);
void _ZN11CLogicThink18selectShootBaseCmdEP4Unitii(void);
void _ZN11CLogicThink21selectShootSpecialCmdEP4Unitiii(void);
void _ZN11CLogicThink19selectKeeperBaseCmdEP4Unitii(void);
void _ZN11CLogicThink22selectKeeperSpecialCmdEP4Unitiii(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN4Unit8getSpCmdEi(void);
void _ZN11CLogicThink20canUnitAffordCommandEP4UnitiPi(void);
void _ZN4Unit19findSpCmdSlotUnusedEt(void);
void _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii(void);
void _ZN9CUtilGame17canUnitUseCommandEP4UnitS1_iiiiPii(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit(void);
void _ZN11CLogicThink22canUnitUseChainCommandEP4UnitP12SCommandInfoi(void);
void _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll(void);
}
#endif

#ifdef NONMATCHING
int CUtilGame::getBasicCommands(Unit *unit, int mode, BOOL isDefense, BOOL allowSpecial, int *outCmds)
{
    ShootRecord *shootRec = getCurrentShootRecord();
    BOOL isFever = isTeamFeverActive(GetUnitTeamIdx(unit));
    int tmpCmds[8];
    MI_CpuFill8(outCmds, 0, sizeof(tmpCmds));
    MI_CpuFill8(tmpCmds, 0, sizeof(tmpCmds));

    int flags = allowSpecial ? 2 : 1;
    if (mode == 0) {
        if (!isDefense) {
            tmpCmds[0] = gLogicThink.selectDribbleBaseCmd(unit, 0, flags);
            tmpCmds[1] = gLogicThink.selectDribbleBaseCmd(unit, 1, flags);
            for (int i = 0; i < 6; i++) {
                tmpCmds[i + 2] = gLogicThink.selectDribbleSpecialCmd(unit, i, flags, isFever);
            }
        } else {
            tmpCmds[0] = gLogicThink.selectBlockBaseCmd(unit, 0, flags);
            tmpCmds[1] = gLogicThink.selectBlockBaseCmd(unit, 1, flags);
            for (int i = 0; i < 6; i++) {
                tmpCmds[i + 2] = gLogicThink.selectBlockSpecialCmd(unit, i, flags, isFever);
            }
        }
    } else if (mode == 2) {
        flags |= 0x40;
        for (int i = 0; i < 6; i++) {
            tmpCmds[i] = gLogicThink.selectBestUnitCmd(unit, 6, i, flags, isFever);
        }
    } else {
        if (!isDefense) {
            if (shootRec->shootFlags & 0x20) {
                flags |= 0x20;
            }
            if (shootRec->shootFlags & 1) {
                flags |= 0x10;
            }
            tmpCmds[0] = gLogicThink.selectShootBaseCmd(unit, 0, flags);
            tmpCmds[1] = gLogicThink.selectShootBaseCmd(unit, 1, flags);
            for (int i = 0; i < 6; i++) {
                tmpCmds[i + 2] = gLogicThink.selectShootSpecialCmd(unit, i, flags, isFever);
            }
        } else {
            tmpCmds[0] = gLogicThink.selectKeeperBaseCmd(unit, 0, flags);
            tmpCmds[1] = gLogicThink.selectKeeperBaseCmd(unit, 1, flags);
            for (int i = 0; i < 6; i++) {
                tmpCmds[i + 2] = gLogicThink.selectKeeperSpecialCmd(unit, i, flags, isFever);
            }
        }
    }

    int count = 0;
    int idx = 0;
    if (mode == 2) {
        outCmds[0] = 0;
        outCmds[1] = 0;
    } else {
        for (idx = 0; idx < 2; idx++) {
            outCmds[idx] = tmpCmds[idx];
        }
        count = idx;
    }
    for (; idx < 8; idx++) {
        for (int j = 0; tmpCmds[idx] != 0 && j < count; j++) {
            if (tmpCmds[idx] == outCmds[j]) {
                tmpCmds[idx] = 0;
            }
        }
        if (tmpCmds[idx] != 0) {
            outCmds[count++] = tmpCmds[idx];
        }
    }
    return count;
}
#else
asm int CUtilGame::getBasicCommands(Unit *unit, int mode, BOOL isDefense, BOOL allowSpecial, int *outCmds)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    mov r10, r1
    mov r5, r0
    str r2, [sp, #8]
    mov r8, r3
    ldr r9, [sp, #0x54]
    mov r4, #0
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r11, r0
    mov r0, r10
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    bl _ZN9CUtilGame17isTeamFeverActiveEi
    mov r7, #0x20
    mov r5, r0
    add r6, sp, #0xc
    mov r0, r9
    mov r1, r4
    mov r2, r7
    bl MI_CpuFill8
    mov r2, r7
    mov r0, r6
    mov r1, r4
    bl MI_CpuFill8
    ldr r0, [sp, #0x50]
    orr r7, r4, #1
    cmp r0, #0
    orrne r7, r4, #2
    ldr r0, [sp, #8]
    ldr r4, =gLogicThink
    cmp r0, #0
    bne mode_not_0
    cmp r8, #0
    mov r8, #0
    mov r0, r4
    mov r1, r10
    mov r2, r8
    bne mode0_def
    mov r3, r7
    bl _ZN11CLogicThink20selectDribbleBaseCmdEP4Unitii
    str r0, [r6]
    mov r0, r4
    mov r1, r10
    mov r2, #1
    mov r3, r7
    bl _ZN11CLogicThink20selectDribbleBaseCmdEP4Unitii
    str r0, [r6, #4]
    add r6, r6, #8
mode0_atk_loop:
    mov r0, r4
    mov r1, r10
    mov r2, r8
    mov r3, r7
    str r5, [sp]
    bl _ZN11CLogicThink23selectDribbleSpecialCmdEP4Unitiii
    add r8, r8, #1
    cmp r8, #6
    str r0, [r6], #4
    blt mode0_atk_loop
    b dedup_cmds
mode0_def:
    mov r3, r7
    bl _ZN11CLogicThink18selectBlockBaseCmdEP4Unitii
    str r0, [r6]
    mov r0, r4
    mov r1, r10
    mov r2, #1
    mov r3, r7
    bl _ZN11CLogicThink18selectBlockBaseCmdEP4Unitii
    str r0, [r6, #4]
    add r6, r6, #8
mode0_def_loop:
    mov r0, r4
    mov r1, r10
    mov r2, r8
    mov r3, r7
    str r5, [sp]
    bl _ZN11CLogicThink21selectBlockSpecialCmdEP4Unitiii
    add r8, r8, #1
    cmp r8, #6
    str r0, [r6], #4
    blt mode0_def_loop
    b dedup_cmds
mode_not_0:
    cmp r0, #2
    bne mode_shoot
    orr r7, r7, #0x40
    mov r8, #0
    mov r11, #6
mode2_loop:
    str r7, [sp]
    mov r0, r4
    mov r1, r10
    mov r2, r11
    mov r3, r8
    str r5, [sp, #4]
    bl _ZN11CLogicThink17selectBestUnitCmdEP4Unitiiii
    add r8, r8, #1
    cmp r8, #6
    str r0, [r6], #4
    blt mode2_loop
    b dedup_cmds
mode_shoot:
    cmp r8, #0
    mov r8, #0
    bne mode_keeper
    ldrb r0, [r11, #0xf]
    mov r2, r8
    tst r0, #0x20
    movne r1, #1
    moveq r1, #0
    cmp r1, #0
    orrne r7, r7, #0x20
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    orrne r7, r7, #0x10
    mov r0, r4
    mov r1, r10
    mov r3, r7
    bl _ZN11CLogicThink18selectShootBaseCmdEP4Unitii
    str r0, [r6]
    mov r0, r4
    mov r1, r10
    mov r2, #1
    mov r3, r7
    bl _ZN11CLogicThink18selectShootBaseCmdEP4Unitii
    str r0, [r6, #4]
    add r6, r6, #8
mode_shoot_loop:
    mov r0, r4
    mov r1, r10
    mov r2, r8
    mov r3, r7
    str r5, [sp]
    bl _ZN11CLogicThink21selectShootSpecialCmdEP4Unitiii
    add r8, r8, #1
    cmp r8, #6
    str r0, [r6], #4
    blt mode_shoot_loop
    b dedup_cmds
mode_keeper:
    mov r0, r4
    mov r1, r10
    mov r2, r8
    mov r3, r7
    bl _ZN11CLogicThink19selectKeeperBaseCmdEP4Unitii
    str r0, [r6]
    mov r0, r4
    mov r1, r10
    mov r2, #1
    mov r3, r7
    bl _ZN11CLogicThink19selectKeeperBaseCmdEP4Unitii
    str r0, [r6, #4]
    add r6, r6, #8
mode_keeper_loop:
    mov r0, r4
    mov r1, r10
    mov r2, r8
    mov r3, r7
    str r5, [sp]
    bl _ZN11CLogicThink22selectKeeperSpecialCmdEP4Unitiii
    add r8, r8, #1
    cmp r8, #6
    str r0, [r6], #4
    blt mode_keeper_loop
dedup_cmds:
    ldr r0, [sp, #8]
    mov r2, #0
    mov r6, r2
    cmp r0, #2
    streq r6, [r9, #4]
    add r5, sp, #0xc
    streq r6, [r9]
    beq dedup_check_end
copy_base_loop:
    ldr r0, [r5], #4
    str r0, [r9, r6, lsl #2]
    add r6, r6, #1
    cmp r6, #2
    blt copy_base_loop
dedup_check_end:
    cmp r6, #8
    addge sp, sp, #0x2c
    mov r0, r6
    ldmgefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
dedup_outer:
    mov r3, r2
    b dedup_inner_cond
dedup_inner:
    ldr r1, [r9, r3, lsl #2]
    add r3, r3, #1
    cmp r4, r1
    streq r2, [r5]
dedup_inner_cond:
    ldr r4, [r5]
    cmp r4, #0
    beq dedup_store
    cmp r3, r0
    blt dedup_inner
dedup_store:
    add r6, r6, #1
    cmp r4, #0
    strne r4, [r9, r0, lsl #2]
    addne r0, r0, #1
    cmp r6, #8
    add r5, r5, #4
    blt dedup_outer
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::canUnitUseCommand(Unit *unit, Unit *opponent, int cmdId, int mode, BOOL isDefense, BOOL isFever, int *outFailReason, BOOL restrictLongShoot)
{
    SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(cmdId);
    u8 cat = cmdInfo->category;
    if (cat == 5 || cat == 6 || cat == 7 || cat == 8) {
        int slot;
        for (slot = 0; slot < 6; slot++) {
            if (cmdId == unit->getSpCmd(slot)) {
                break;
            }
        }
        if (slot == 6) {
            if (outFailReason != NULL) {
                *outFailReason = 2;
            }
            return FALSE;
        }
    }

    if (!gLogicThink.canUnitAffordCommand(unit, cmdId, outFailReason)) {
        return FALSE;
    }

    if (!(u8)isFever && unit->findSpCmdSlotUnused((u16)cmdId)) {
        if (outFailReason != NULL) {
            *outFailReason = 9;
        }
        return FALSE;
    }

    if (mode == 0) {
        if (!(cat == 1 || cat == 5 || cat == 2 || cat == 6)) {
            if (outFailReason != NULL) {
                *outFailReason = 10;
            }
            return FALSE;
        }
    } else if (mode == 2) {
        BOOL ok = (cat == 7 && (cmdInfo->chainFlags & 4)) ||
                  (cat == 6 && (cmdInfo->chainFlags & 2)) ||
                  (cat == 7 && (cmdInfo->chainFlags & 8));
        if (!ok) {
            if (outFailReason != NULL) {
                *outFailReason = 10;
            }
            return FALSE;
        }
    } else {
        if (cat == 1 || cat == 5 || cat == 2 || cat == 6) {
            if (outFailReason != NULL) {
                *outFailReason = 10;
            }
            return FALSE;
        }
    }

    if (mode != 2) {
        BOOL isAtkCat = (cat == 1 || cat == 5 || cat == 3 || cat == 7);
        if ((!isDefense && !isAtkCat) || (isDefense && isAtkCat)) {
            if (outFailReason != NULL) {
                *outFailReason = 11;
            }
            return FALSE;
        }
    }

    u16 forcedCmd = unit->thinkState->forcedCmdId;
    if (forcedCmd != 0) {
        if (forcedCmd == 0x1FF) {
            if (!(cat == 5 || cat == 6 || cat == 7 || cat == 8)) {
                if (collectAvailableCommands(unit, opponent, mode, isDefense, NULL, 0) != 0) {
                    if (outFailReason != NULL) {
                        *outFailReason = 12;
                    }
                    return FALSE;
                }
            }
        } else if (cmdId != forcedCmd) {
            if (canUnitUseCommand(unit, opponent, forcedCmd, mode, isDefense, (u8)isFever, NULL, (u8)restrictLongShoot)) {
                if (outFailReason != NULL) {
                    *outFailReason = 12;
                }
                return FALSE;
            }
        }
    }

    for (int slot = 0; slot < 6; slot++) {
        if (cmdId == unit->getSpCmd(slot)) {
            if ((unit->thinkState->lockedCmdBits & (1 << slot)) != 0) {
                return FALSE;
            }
        }
    }

    if (opponent != NULL && isEffectiveGoalkeeper(opponent) && isUnitInPenaltyArea(opponent) && mode != 2) {
        if (cat == 5 || cat == 6) {
            if (outFailReason != NULL) {
                *outFailReason = 5;
            }
            return FALSE;
        }
    }

    if (cmdInfo->useCondition != 0 && !gLogicThink.canUnitUseChainCommand(unit, cmdInfo, 0)) {
        return FALSE;
    }

    if (!isDefense && (u8)restrictLongShoot == 1) {
        BOOL isLongShoot = (cat == 7 && (cmdInfo->chainFlags & 1) != 0);
        if (!isLongShoot && cmdId != 0x14 && cmdId != 0x16) {
            return FALSE;
        }
    }

    if (cmdId == 0x15) {
        ShootRecord *shootRec = getCurrentShootRecord();
        if (shootRec == NULL) {
            return FALSE;
        }
        if (shootRec->shootFlags & 1) {
            if (outFailReason != NULL) {
                *outFailReason = 6;
            }
            return FALSE;
        }
        if (shootRec->shootFlags & 2) {
            if (outFailReason != NULL) {
                *outFailReason = 7;
            }
            return FALSE;
        }
    }

    if (gBall.lastOwnerUnitIdx != unit->companionIdx && (cmdInfo->chainFlags & 8) != 0) {
        if (!isUnitInLongShootRange(unit, unit->fieldPresence->pos.x, unit->fieldPresence->pos.y)) {
            if (!(cat == 7 && (cmdInfo->chainFlags & 1) != 0)) {
                return FALSE;
            }
        }
    }

    return TRUE;
}
#else
asm BOOL CUtilGame::canUnitUseCommand(Unit *unit, Unit *opponent, int cmdId, int mode, BOOL isDefense, BOOL isFever, int *outFailReason, BOOL restrictLongShoot)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    str r0, [sp, #0x14]
    mov r9, r3
    mov r10, r1
    ldr r0, =gLogicThink
    mov r1, r9
    str r2, [sp, #0x18]
    ldr r8, [sp, #0x40]
    ldr r11, [sp, #0x44]
    ldr r7, [sp, #0x4c]
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r1, #1
    mov r5, r0
    ldrb r0, [r5]
    mov r3, r1
    mov r2, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    cmp r3, #0
    bne check_sp_8
    ldrb r0, [r5]
    cmp r0, #7
    movne r2, #0
check_sp_8:
    cmp r2, #0
    bne check_sp_done
    ldrb r0, [r5]
    cmp r0, #8
    movne r1, #0
check_sp_done:
    cmp r1, #0
    beq check_afford
    mov r6, #0
    b sp_slot_cond
sp_slot_loop:
    mov r0, r10
    mov r1, r6
    bl _ZN4Unit8getSpCmdEi
    cmp r9, r0
    beq sp_slot_end
    add r6, r6, #1
sp_slot_cond:
    cmp r6, #6
    blt sp_slot_loop
sp_slot_end:
    cmp r6, #6
    bne check_afford
    cmp r7, #0
    movne r0, #2
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_afford:
    ldr r0, =gLogicThink
    mov r1, r10
    mov r2, r9
    mov r3, r7
    bl _ZN11CLogicThink20canUnitAffordCommandEP4UnitiPi
    cmp r0, #0
    addeq sp, sp, #0x1c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [sp, #0x48]
    cmp r0, #0
    bne check_mode
    mov r0, r10
    mov r1, r9
    bl _ZN4Unit19findSpCmdSlotUnusedEt
    cmp r0, #0
    beq check_mode
    cmp r7, #0
    movne r0, #9
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_mode:
    cmp r8, #0
    mov r1, #1
    bne check_mode2
    ldrb r0, [r5]
    mov r3, r1
    mov r2, r1
    cmp r0, #1
    cmpne r0, #5
    movne r3, #0
    cmp r3, #0
    bne mode0_chk6
    ldrb r0, [r5]
    cmp r0, #2
    movne r2, #0
mode0_chk6:
    cmp r2, #0
    bne mode0_chk_done
    ldrb r0, [r5]
    cmp r0, #6
    movne r1, #0
mode0_chk_done:
    cmp r1, #0
    bne check_side
    cmp r7, #0
    movne r0, #0xa
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_mode2:
    cmp r8, #2
    ldrb r0, [r5]
    mov r2, r1
    bne check_mode1
    cmp r0, #7
    mov r3, #0
    bne mode2_chk6
    ldrb r0, [r5, #0x13]
    tst r0, #4
    movne r0, r1
    moveq r0, r3
    cmp r0, #0
    movne r3, #1
mode2_chk6:
    cmp r3, #0
    bne mode2_chk7b
    ldrb r0, [r5]
    mov r3, #0
    cmp r0, #6
    bne mode2_chk6_end
    ldrb r0, [r5, #0x13]
    tst r0, #2
    movne r0, #1
    moveq r0, r3
    cmp r0, #0
    movne r3, #1
mode2_chk6_end:
    cmp r3, #0
    moveq r2, #0
mode2_chk7b:
    cmp r2, #0
    bne mode2_done
    ldrb r0, [r5]
    mov r2, #0
    cmp r0, #7
    bne mode2_chk7b_end
    ldrb r0, [r5, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, r2
    cmp r0, #0
    movne r2, #1
mode2_chk7b_end:
    cmp r2, #0
    moveq r1, #0
mode2_done:
    cmp r1, #0
    bne check_side
    cmp r7, #0
    movne r0, #0xa
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_mode1:
    mov r3, r1
    cmp r0, #1
    cmpne r0, #5
    movne r3, #0
    cmp r3, #0
    bne mode1_chk6
    ldrb r0, [r5]
    cmp r0, #2
    movne r2, #0
mode1_chk6:
    cmp r2, #0
    bne mode1_done
    ldrb r0, [r5]
    cmp r0, #6
    movne r1, #0
mode1_done:
    mov r0, #1
    cmp r1, #0
    movne r0, #0
    cmp r0, #0
    bne check_side
    cmp r7, #0
    movne r0, #0xa
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_side:
    cmp r8, #2
    beq check_forced
    mov r1, #1
    cmp r11, #0
    ldrb r0, [r5]
    mov r2, r1
    mov r3, r1
    bne side_def
    cmp r0, #1
    cmpne r0, #5
    movne r3, #0
    cmp r3, #0
    bne side_atk_7
    ldrb r0, [r5]
    cmp r0, #3
    movne r2, #0
side_atk_7:
    cmp r2, #0
    bne side_atk_done
    ldrb r0, [r5]
    cmp r0, #7
    movne r1, #0
side_atk_done:
    cmp r1, #0
    bne check_forced
    cmp r7, #0
    movne r0, #0xb
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
side_def:
    cmp r0, #1
    cmpne r0, #5
    movne r3, #0
    cmp r3, #0
    bne side_def_7
    ldrb r0, [r5]
    cmp r0, #3
    movne r2, #0
side_def_7:
    cmp r2, #0
    bne side_def_done
    ldrb r0, [r5]
    cmp r0, #7
    movne r1, #0
side_def_done:
    mov r0, #1
    cmp r1, #0
    movne r0, #0
    cmp r0, #0
    bne check_forced
    cmp r7, #0
    movne r0, #0xb
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_forced:
    ldr r0, [r10, #0x88]
    ldrh r3, [r0, #0x32]
    cmp r3, #0
    beq check_locked
    ldr r0, =0x000001FF
    cmp r3, r0
    bne check_forced_exact
    ldrb r0, [r5]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne forced_sp_8
    ldrb r0, [r5]
    cmp r0, #7
    movne r2, #0
forced_sp_8:
    cmp r2, #0
    bne forced_sp_done
    ldrb r0, [r5]
    cmp r0, #8
    movne r1, #0
forced_sp_done:
    cmp r1, #0
    mov r4, #0
    bne check_locked
    str r11, [sp]
    str r4, [sp, #4]
    ldr r0, [sp, #0x14]
    ldr r2, [sp, #0x18]
    mov r1, r10
    mov r3, r8
    str r4, [sp, #8]
    bl _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii
    cmp r0, #0
    beq check_locked
    cmp r7, #0
    movne r0, #0xc
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_forced_exact:
    cmp r9, r3
    mov r0, #0
    beq check_locked
    ldrb r1, [sp, #0x48]
    stmia sp, {r8, r11}
    str r1, [sp, #8]
    str r0, [sp, #0xc]
    ldrb r4, [sp, #0x50]
    ldr r0, [sp, #0x14]
    ldr r2, [sp, #0x18]
    mov r1, r10
    str r4, [sp, #0x10]
    bl _ZN9CUtilGame17canUnitUseCommandEP4UnitS1_iiiiPii
    cmp r0, #0
    beq check_locked
    cmp r7, #0
    movne r0, #0xc
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_locked:
    mov r6, #0
    mov r4, #1
    b locked_cond
locked_loop:
    mov r0, r10
    mov r1, r6
    bl _ZN4Unit8getSpCmdEi
    cmp r9, r0
    bne locked_next
    ldr r0, [r10, #0x88]
    ldrb r0, [r0, #0x88]
    tst r0, r4, lsl r6
    movne r0, r4
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x1c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
locked_next:
    add r6, r6, #1
locked_cond:
    cmp r6, #6
    blt locked_loop
    ldr r0, [sp, #0x18]
    mov r4, #0
    cmp r0, #0
    beq check_chain_cmd
    ldr r0, [sp, #0x14]
    ldr r1, [sp, #0x18]
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq check_chain_cmd
    ldr r0, [sp, #0x14]
    ldr r1, [sp, #0x18]
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #0
    cmpne r8, #2
    beq check_chain_cmd
    ldrb r0, [r5]
    cmp r0, #5
    beq fail_gk_pa
    cmp r0, #6
    bne check_chain_cmd
fail_gk_pa:
    cmp r7, #0
    movne r0, #5
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_chain_cmd:
    ldrb r0, [r5, #7]
    cmp r0, #0
    beq check_long_shoot
    ldr r0, =gLogicThink
    mov r1, r10
    mov r2, r5
    mov r3, r4
    bl _ZN11CLogicThink22canUnitUseChainCommandEP4UnitP12SCommandInfoi
    cmp r0, #0
    addeq sp, sp, #0x1c
    moveq r0, r4
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_long_shoot:
    cmp r11, #0
    ldreqb r0, [sp, #0x50]
    cmpeq r0, #1
    bne check_cmd_15
    ldrb r0, [r5]
    mov r1, #0
    cmp r0, #7
    bne chk_ls_14
    ldrb r0, [r5, #0x13]
    tst r0, #1
    movne r1, #1
chk_ls_14:
    cmp r1, #0
    bne check_cmd_15
    cmp r9, #0x14
    cmpne r9, #0x16
    addne sp, sp, #0x1c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_cmd_15:
    cmp r9, #0x15
    bne check_shoot_range
    ldr r0, [sp, #0x14]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    addeq sp, sp, #0x1c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r1, [r0, #0xf]
    tst r1, #1
    movne r1, #1
    moveq r1, #0
    cmp r1, #0
    beq chk_15_flag2
    cmp r7, #0
    movne r0, #6
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
chk_15_flag2:
    ldrb r0, [r0, #0xf]
    tst r0, #2
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq check_shoot_range
    cmp r7, #0
    movne r0, #7
    strne r0, [r7]
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_shoot_range:
    ldr r0, =gBall
    ldrsh r1, [r10, #0x94]
    ldr r0, [r0, #0x4c]
    cmp r0, r1
    beq ret_ok
    ldrb r0, [r5, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne ret_ok
    ldr r1, [r10, #0x84]
    ldr r0, [sp, #0x14]
    ldmia r1, {r2, r3}
    mov r1, r10
    bl _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne ret_ok
    ldrb r0, [r5]
    mov r1, #0
    cmp r0, #7
    bne chk_range_ls
    ldrb r0, [r5, #0x13]
    tst r0, #1
    movne r1, #1
chk_range_ls:
    mov r0, #1
    cmp r1, #0
    moveq r0, #0
    cmp r0, #0
    addeq sp, sp, #0x1c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
ret_ok:
    mov r0, #1
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
