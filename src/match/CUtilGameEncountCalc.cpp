// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "Random.hpp"
// clang-format on

struct SPkDebugInput {
    u8 header[0x66];
    u16 heldKeys;
};

extern u8 gPkDebugEnable;
extern SPkDebugInput gPkDebugInput;
extern int gLastEncountResult;

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi(void);
void _ZN13EncountRecord21setRandomResultPowersEi(void);
void _ZN4Unit19getFieldActionParamEv(void);
void _ZN11CLogicThink22getCommandActionOffsetEi(void);
void _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i(void);
void _Z23SetEncountAttackerPowerPvi(void);
void _Z23SetEncountDefenderPowerPvi(void);
void _ZN6Random5RandAEm(void);
void _fflt(void);
void _ffltu(void);
void _fadd(void);
void _fmul(void);
void _fdiv(void);
void _ffix(void);
void _Z10IsUserTeami(void);
void _ZN13EncountRecord17matchesResultSideEi(void);
void _ZN9CUtilGame23updateUserEncountStreakEi(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame24calcEncountBattleOutcomeEP13EncountRecordP4UnitS3_P12SCommandInfoS5_(void);
void _ZN4Unit10isHomeSideEv(void);
void _ZN9CUtilGame16getBasicCommandsEP4UnitiiiPi(void);
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv(void);
void _ZN9CUtilGame21consumeCommandStaminaEP4Unitsz(void);
}
#endif

static inline BOOL IsBasicAttackCommand(u8 category)
{
    return category == 1 || category == 3 || category == 5 || category == 7;
}

static inline BOOL IsSpecialCommandCategory(u8 category)
{
    return category >= 5 && category <= 8;
}

void CUtilGame::selectCpuEncountCommand(int teamIdx, int *outCmdId)
{
    EncountRecord *rec = getCurrentEncountRecord();
    BOOL allowSpecial = rec->canUseSpecial() ? TRUE : FALSE;
    u32 roll = Random::RandB(100);
    Unit *unit;
    Unit *opponent;
    BOOL isDefense;
    if (teamIdx == GetUnitTeamIdx(getActiveEncountAttackerIdx())) {
        unit = GetUnit(getActiveEncountAttackerIdx());
        opponent = GetUnit(getActiveEncountDefenderIdx());
        isDefense = FALSE;
    } else {
        unit = GetUnit(getActiveEncountDefenderIdx());
        opponent = GetUnit(getActiveEncountAttackerIdx());
        isDefense = TRUE;
    }

    int cmds[8];
    int limit = isEliteOpponent(teamIdx) ? 6 : 4;
    int count = collectAvailableCommands(unit, opponent, 0, isDefense, cmds, limit);
    int cpuRate = calcCpuCommandRate(unit, count);
    if (unit->thinkState->forcedCmdId != 0) {
        for (int i = 0; i < count; i++) {
            int cmd = cmds[i];
            if (cmd == unit->thinkState->forcedCmdId) {
                *outCmdId = cmd;
                return;
            }
        }
    }
    int choice = chooseEliteCommand(unit, opponent, 0, isDefense, cmds, count);
    if (choice) {
        *outCmdId = choice;
        return;
    }
    if (count > 0 && roll < (u32)cpuRate) {
        *outCmdId = cmds[roll % (u32)count];
        return;
    }
    getBasicCommands(unit, 0, isDefense, allowSpecial, cmds);
    *outCmdId = cmds[Random::RandB(2)];
}

#ifdef NONMATCHING
int CUtilGame::calcEncountBattleOutcome(EncountRecord *rec, Unit *attacker, Unit *defender, SCommandInfo *atkCmd, SCommandInfo *defCmd)
{
    if (isEffectiveGoalkeeper(defender) && isPkKeeperGuaranteedSave(defender->getTeamIdx())) {
        rec->setRandomResultPowers(2);
        return 2;
    }
    if (isEffectiveGoalkeeper(attacker) && isPkKeeperGuaranteedSave(attacker->getTeamIdx())) {
        rec->setRandomResultPowers(1);
        return 1;
    }

    SCommandInfo *effAtkCmd;
    SCommandInfo *effDefCmd;
    if (IsBasicAttackCommand(atkCmd->category)) {
        effAtkCmd = atkCmd;
        effDefCmd = defCmd;
    } else {
        effAtkCmd = defCmd;
        effDefCmd = atkCmd;
    }

    int atkPriority = attacker->getFieldActionParam() + gLogicThink.getCommandActionOffset(rec->attackerCmd);
    int defPriority = defender->getFieldActionParam() + gLogicThink.getCommandActionOffset(rec->defenderCmd);
    if (atkPriority > defPriority) {
        rec->setRandomResultPowers(1);
        return 1;
    }
    if (atkPriority < defPriority) {
        rec->setRandomResultPowers(2);
        return 2;
    }

    int atkPowerType = IsSpecialCommandCategory(effAtkCmd->category) ? 0x19 : 1;
    int atkPower = applyShootChainEffect(attacker, effAtkCmd, atkPowerType, 0, 2, defender, 0);
    int defPowerType = IsSpecialCommandCategory(effDefCmd->category) ? 0x1B : 3;
    int defPower = applyShootChainEffect(defender, effDefCmd, defPowerType, 0, 2, attacker, 0);

    if (atkPower < 1) {
        atkPower = 1;
    } else if (atkPower > 1200) {
        atkPower = 1200;
    }
    if (defPower < 1) {
        defPower = 1;
    } else if (defPower > 1200) {
        atkPower = 1200;
    }

    SetEncountAttackerPower(rec, atkPower);
    SetEncountDefenderPower(rec, defPower);

    u32 atkCube = 1;
    u32 defCube = 1;
    for (int i = 0; i < 3; i++) {
        atkCube *= (u32)atkPower;
        defCube *= (u32)defPower;
    }

    int avgPower = (atkPower + defPower) >> 1;
    BOOL isUpset = FALSE;
    int *winnerPower = NULL;
    int *loserPower = NULL;

    if (atkCube < defCube) {
        u32 roll = Random::RandA(atkCube + defCube);
        if (roll < atkCube) {
            rec->resultType = 3;
            isUpset = TRUE;
            winnerPower = &atkPower;
            loserPower = &defPower;
        } else {
            rec->resultType = 2;
        }
    } else {
        u32 roll = Random::RandA(atkCube + defCube);
        if (roll < defCube) {
            rec->resultType = 4;
            isUpset = TRUE;
            winnerPower = &defPower;
            loserPower = &atkPower;
        } else {
            rec->resultType = 1;
        }
    }

    if (isUpset && loserPower != NULL && winnerPower != NULL) {
        u32 pct = Random::RandA(21);
        *loserPower = (int)((avgPower * (60.0f + (float)pct)) / 100.0f);
        *winnerPower = *loserPower + (int)Random::RandA(4) + 2;
        if (*winnerPower <= *loserPower) {
            *winnerPower = *loserPower + 2;
        }
        SetEncountAttackerPower(rec, atkPower);
        SetEncountDefenderPower(rec, defPower);
    }

    int userSide = IsUserTeam(attacker->getTeamIdx()) ? 1 : 2;
    updateUserEncountStreak(rec->matchesResultSide(userSide));
    return rec->resultType;
}
#else
asm int CUtilGame::calcEncountBattleOutcome(EncountRecord *rec, Unit *attacker, Unit *defender, SCommandInfo *atkCmd, SCommandInfo *defCmd)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r6, r3
    mov r9, r1
    mov r1, r6
    mov r10, r0
    mov r8, r2
    ldr r5, [sp, #0x40]
    mov r7, #2
    mov r4, #1
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq check_atk_gk
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq check_atk_gk
    mov r0, r9
    mov r1, r7
    bl _ZN13EncountRecord21setRandomResultPowersEi
    add sp, sp, #0x1c
    mov r0, r7
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_atk_gk:
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq check_cmd_cat
    mov r0, r8
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq check_cmd_cat
    mov r0, r9
    mov r1, r4
    bl _ZN13EncountRecord21setRandomResultPowersEi
    add sp, sp, #0x1c
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_cmd_cat:
    ldrb r0, [r5]
    mov r1, #0
    add r0, r0, #0xff
    and r0, r0, #0xff
    cmp r0, #6
    bhi got_cat
    mov r0, r4, lsl r0
    tst r0, #0x55
    movne r1, r4
got_cat:
    cmp r1, #0
    movne r4, r5
    mov r0, r8
    ldrne r5, [sp, #0x44]
    ldreq r4, [sp, #0x44]
    bl _ZN4Unit19getFieldActionParamEv
    ldrsh r1, [r9]
    ldr r11, =gLogicThink
    mov r7, r0
    mov r0, r11
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    add r1, r7, r0
    mov r0, r6
    str r1, [sp, #0x18]
    bl _ZN4Unit19getFieldActionParamEv
    mov r7, r0
    ldrsh r1, [r9, #2]
    mov r0, r11
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    add r1, r7, r0
    ldr r0, [sp, #0x18]
    str r1, [sp, #0x14]
    cmp r0, r1
    ble check_def_prio
    mov r4, #1
    mov r0, r9
    mov r1, r4
    bl _ZN13EncountRecord21setRandomResultPowersEi
    add sp, sp, #0x1c
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_def_prio:
    cmp r0, r1
    mov r0, #2
    mov r7, #1
    bge calc_powers
    mov r4, r0
    mov r0, r9
    mov r1, r4
    bl _ZN13EncountRecord21setRandomResultPowersEi
    add sp, sp, #0x1c
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
calc_powers:
    ldrb r1, [r4]
    mov r11, #0
    add r1, r1, #0xfb
    and r1, r1, #0xff
    cmp r1, #3
    movls r1, r7
    movhi r1, r11
    cmp r1, #0
    beq atk_normal
    mov r11, #0
    str r11, [sp]
    stmib sp, {r0, r6}
    mov r0, r10
    mov r1, r8
    mov r2, r4
    mov r3, #0x19
    b call_atk_pow
atk_normal:
    str r11, [sp]
    stmib sp, {r0, r6}
    mov r0, r10
    mov r1, r8
    mov r2, r4
    mov r3, #1
call_atk_pow:
    str r11, [sp, #0xc]
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    str r0, [sp, #0x18]
    ldrb r0, [r5]
    mov r4, #0
    add r0, r0, #0xfb
    and r0, r0, #0xff
    cmp r0, #3
    movls r1, #1
    movhi r1, r4
    cmp r1, #0
    mov r0, #2
    str r4, [sp]
    stmib sp, {r0, r8}
    mov r0, r10
    mov r1, r6
    beq def_normal
    mov r2, r5
    mov r3, #0x1b
    b call_def_pow
def_normal:
    mov r2, r5
    mov r3, #3
call_def_pow:
    str r4, [sp, #0xc]
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    ldr r1, [sp, #0x18]
    str r0, [sp, #0x14]
    cmp r1, #1
    strlt r7, [sp, #0x18]
    blt clamp_def
    cmp r1, #0x4b0
    movgt r1, #0x4b0
    strgt r1, [sp, #0x18]
clamp_def:
    cmp r0, #1
    movlt r0, #1
    strlt r0, [sp, #0x14]
    blt set_pows
    cmp r0, #0x4b0
    movgt r0, #0x4b0
    strgt r0, [sp, #0x18]
set_pows:
    ldr r1, [sp, #0x18]
    mov r0, r9
    bl _Z23SetEncountAttackerPowerPvi
    ldr r1, [sp, #0x14]
    mov r0, r9
    bl _Z23SetEncountDefenderPowerPvi
    mov r4, #1
    ldr r3, [sp, #0x18]
    ldr r6, [sp, #0x14]
    mov r5, r4
    mov r2, #2
cube_loop:
    mul r0, r4, r3
    mul r1, r5, r6
    mov r4, r0
    mov r5, r1
    subs r2, r2, #1
    bpl cube_loop
    add r2, r3, r6
    mov r11, #0
    cmp r0, r1
    add r0, r0, r1
    mov r1, r2, asr #1
    mov r6, r11
    mov r7, r11
    str r1, [sp, #0x10]
    bhs atk_ge_def
    mov r5, #2
    bl _ZN6Random5RandAEm
    cmp r4, r0
    strlsb r5, [r9, #0x15]
    bls check_upset
    mov r0, #3
    strb r0, [r9, #0x15]
    mov r11, #1
    add r6, sp, #0x18
    add r7, sp, #0x14
    b check_upset
atk_ge_def:
    mov r4, #1
    bl _ZN6Random5RandAEm
    cmp r5, r0
    strlsb r4, [r9, #0x15]
    bls check_upset
    mov r0, #4
    strb r0, [r9, #0x15]
    mov r11, r4
    add r6, sp, #0x14
    add r7, sp, #0x18
check_upset:
    cmp r11, #0
    cmpne r7, #0
    cmpne r6, #0
    beq update_streak
    mov r0, #0x15
    bl _ZN6Random5RandAEm
    mov r5, r0
    ldr r0, [sp, #0x10]
    bl _fflt
    mov r4, r0
    mov r0, r5
    bl _ffltu
    mov r1, r0
    ldr r0, =0x42700000
    bl _fadd
    mov r1, r0
    mov r0, r4
    bl _fmul
    ldr r1, =0x42c80000
    bl _fdiv
    bl _ffix
    str r0, [r7]
    mov r0, #4
    bl _ZN6Random5RandAEm
    ldr r1, [r7]
    add r0, r1, r0
    add r1, r0, #2
    str r1, [r6]
    ldr r0, [r7]
    cmp r1, r0
    addle r0, r0, #2
    strle r0, [r6]
    ldr r1, [sp, #0x18]
    mov r0, r9
    bl _Z23SetEncountAttackerPowerPvi
    ldr r1, [sp, #0x14]
    mov r0, r9
    bl _Z23SetEncountDefenderPowerPvi
update_streak:
    mov r0, r8
    bl _ZN4Unit10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    mov r0, r9
    beq side_2
    mov r1, #1
    b call_match
side_2:
    mov r1, #2
call_match:
    bl _ZN13EncountRecord17matchesResultSideEi
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame23updateUserEncountStreakEi
    ldrb r0, [r9, #0x15]
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::executeEncountBattle(int homeCmdId, int unused, int awayCmdId)
{
    (void)unused;
    EncountRecord *rec = getCurrentEncountRecord();
    Unit *attacker = GetUnit(rec->attackerIds[0]);
    Unit *defender = GetUnit(rec->defenderIds[0]);
    SCommandInfo *homeCmd = gLogicThink.getCommandInfo(homeCmdId);
    SCommandInfo *awayCmd = gLogicThink.getCommandInfo(awayCmdId);

    if (GetUnitTeamIdx(attacker) == 0) {
        rec->attackerCmd = (s16)homeCmdId;
        rec->defenderCmd = (s16)awayCmdId;
    } else {
        rec->attackerCmd = (s16)awayCmdId;
        rec->defenderCmd = (s16)homeCmdId;
    }

    int atkFree = 0;
    int defFree = 0;
    for (int i = 0; i < 3; i++) {
        if (i < rec->attackerFlag && rec->attackerAnimRoles[i] == 0) {
            atkFree++;
        }
        if (i < rec->defenderFlag && rec->defenderAnimRoles[i] == 0) {
            defFree++;
        }
    }

    if (atkFree > 1 && defFree > 1) {
        for (int i = 0; i < 3; i++) {
            if (i < rec->attackerFlag && rec->attackerAnimRoles[i] == 0) {
                rec->attackerAnimRoles[i] = 3;
            }
            if (i < rec->defenderFlag && rec->defenderAnimRoles[i] == 0) {
                rec->defenderAnimRoles[i] = 4;
            }
        }
    } else if (atkFree > 0 && defFree > 0) {
        u32 r = Random::RandA(2);
        if (atkFree == 1 || r == 0) {
            rec->attackerAnimRoles[1] = 3;
        } else {
            rec->attackerAnimRoles[2] = 3;
        }
        if (defFree == 1 || r == 0) {
            rec->defenderAnimRoles[1] = 4;
        } else {
            rec->defenderAnimRoles[2] = 4;
        }
    }

    for (int i = 0; i < 3; i++) {
        if (i < rec->attackerFlag && rec->attackerAnimRoles[i] == 0) {
            rec->attackerAnimRoles[i] = 5;
        }
        if (i < rec->defenderFlag && rec->defenderAnimRoles[i] == 0) {
            rec->defenderAnimRoles[i] = 6;
        }
    }

    if (!isEventPlaying() && (!gGameData.isWirelessMatch || gWirelessUtil.isHost)) {
        encountResolvedFlag = 1;
    }

    BOOL allowSpecial = (rec->encountFlags & 8) == 0;
    gLastEncountResult = calcEncountBattleOutcome(rec, attacker, defender, homeCmd, awayCmd);

    if (gPkDebugEnable != 0 && (!gGameData.isWirelessMatch || gWirelessUtil.isHost)) {
        if (!(homeCmd->category == 5 || homeCmd->category == 6 || homeCmd->category == 7 || homeCmd->category == 8) &&
            !(awayCmd->category == 5 || awayCmd->category == 6 || awayCmd->category == 7 || awayCmd->category == 8) &&
            (gPkDebugInput.heldKeys & 0x200) != 0) {
            int cmds[2];
            if (attacker->isHomeSide()) {
                getBasicCommands(attacker, 0, FALSE, allowSpecial, cmds);
            } else {
                getBasicCommands(defender, 0, TRUE, allowSpecial, cmds);
            }
            if (cmds[0] == homeCmdId || cmds[0] == awayCmdId) {
                rec->encountFlags |= 0x20;
                gLastEncountResult = 2;
            } else if (cmds[1] == homeCmdId || cmds[1] == awayCmdId) {
                rec->encountFlags |= 0x40;
                gLastEncountResult = 2;
            }
            rec->setRandomResultPowers(gLastEncountResult);
        }
    }

    consumeUnitStamina(0x1E, attacker, &rec->attackerCmd);
    consumeUnitStamina(0x1E, defender, &rec->defenderCmd);
    consumeCommandStamina(attacker, rec->attackerCmd);
    consumeCommandStamina(defender, rec->defenderCmd);
    return gLastEncountResult;
}
#else
asm int CUtilGame::executeEncountBattle(int homeCmdId, int unused, int awayCmdId)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x34
    mov r10, r0
    mov r9, r1
    mov r8, r3
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    mov r4, r0
    ldrsb r0, [r4, #4]
    bl _Z7GetUniti
    mov r11, r0
    ldrsb r0, [r4, #7]
    bl _Z7GetUniti
    ldr r6, =gLogicThink
    str r0, [sp, #8]
    mov r0, r6
    mov r1, r9
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r5, r0
    mov r0, r6
    mov r1, r8
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r6, r0
    mov r0, r11
    bl _Z14GetUnitTeamIdxP4Unit
    cmp r0, #0
    mov r0, #0
    streqh r9, [r4]
    streqh r8, [r4, #2]
    strneh r8, [r4]
    strneh r9, [r4, #2]
    str r0, [sp, #0xc]
    str r0, [sp, #0x10]
    b count_cond
count_body:
    ldrb r1, [r4, #0x10]
    cmp r0, r1
    bge count_def
    add r1, r4, r0
    ldrb r1, [r1, #0xa]
    cmp r1, #0
    ldreq r1, [sp, #0xc]
    addeq r1, r1, #1
    streq r1, [sp, #0xc]
count_def:
    ldrb r1, [r4, #0x11]
    cmp r0, r1
    bge count_next
    add r1, r4, r0
    ldrb r1, [r1, #0xd]
    cmp r1, #0
    ldreq r1, [sp, #0x10]
    addeq r1, r1, #1
    streq r1, [sp, #0x10]
count_next:
    add r0, r0, #1
count_cond:
    cmp r0, #3
    blt count_body
    ldr r0, [sp, #0xc]
    cmp r0, #1
    ldrgt r0, [sp, #0x10]
    cmpgt r0, #1
    ble check_single_pair
    mov r0, #0
    mov r7, #3
    mov r1, #4
    b assign_both_cond
assign_both_body:
    ldrb r2, [r4, #0x10]
    cmp r0, r2
    bge assign_both_def
    add r3, r4, r0
    ldrb r2, [r3, #0xa]
    cmp r2, #0
    streqb r7, [r3, #0xa]
assign_both_def:
    ldrb r2, [r4, #0x11]
    cmp r0, r2
    bge assign_both_next
    add r3, r4, r0
    ldrb r2, [r3, #0xd]
    cmp r2, #0
    streqb r1, [r3, #0xd]
assign_both_next:
    add r0, r0, #1
assign_both_cond:
    cmp r0, #3
    blt assign_both_body
    b fill_remaining_init
check_single_pair:
    ldr r0, [sp, #0xc]
    cmp r0, #0
    ldrgt r0, [sp, #0x10]
    cmpgt r0, #0
    ble fill_remaining_init
    mov r0, #2
    bl _ZN6Random5RandAEm
    ldr r1, [sp, #0xc]
    cmp r1, #1
    cmpne r0, #0
    moveq r1, #3
    streqb r1, [r4, #0xb]
    movne r1, #3
    strneb r1, [r4, #0xc]
    ldr r1, [sp, #0x10]
    cmp r1, #1
    cmpne r0, #0
    moveq r0, #4
    streqb r0, [r4, #0xe]
    movne r0, #4
    strneb r0, [r4, #0xf]
fill_remaining_init:
    mov r0, #0
    mov r7, #5
    mov r1, #6
    b fill_rem_cond
fill_rem_body:
    ldrb r2, [r4, #0x10]
    cmp r0, r2
    bge fill_rem_def
    add r3, r4, r0
    ldrb r2, [r3, #0xa]
    cmp r2, #0
    streqb r7, [r3, #0xa]
fill_rem_def:
    ldrb r2, [r4, #0x11]
    cmp r0, r2
    bge fill_rem_next
    add r3, r4, r0
    ldrb r2, [r3, #0xd]
    cmp r2, #0
    streqb r1, [r3, #0xd]
fill_rem_next:
    add r0, r0, #1
fill_rem_cond:
    cmp r0, #3
    blt fill_rem_body
    mov r0, r10
    mov r7, #1
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne run_outcome
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq set_resolved_flag
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq run_outcome
set_resolved_flag:
    strb r7, [r10, #0x329]
run_outcome:
    ldrb r0, [r4, #0x12]
    ldr r3, [sp, #8]
    mov r7, #0
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    mov r0, r10
    mov r1, r4
    mov r2, r11
    moveq r7, #1
    stmia sp, {r5, r6}
    bl _ZN9CUtilGame24calcEncountBattleOutcomeEP13EncountRecordP4UnitS3_P12SCommandInfoS5_
    ldr r1, =gLastEncountResult
    ldr r2, =gPkDebugEnable
    str r0, [r1]
    ldrb r0, [r2]
    cmp r0, #0
    beq consume_all
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq check_home_sp
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq consume_all
check_home_sp:
    ldrb r0, [r5]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne check_home_8
    ldrb r0, [r5]
    cmp r0, #7
    movne r2, #0
check_home_8:
    cmp r2, #0
    bne check_home_done
    ldrb r0, [r5]
    cmp r0, #8
    movne r1, #0
check_home_done:
    cmp r1, #0
    bne consume_all
    ldrb r0, [r6]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne check_away_8
    ldrb r0, [r6]
    cmp r0, #7
    movne r2, #0
check_away_8:
    cmp r2, #0
    bne check_away_done
    ldrb r0, [r6]
    cmp r0, #8
    movne r1, #0
check_away_done:
    cmp r1, #0
    bne consume_all
    ldr r0, =gPkDebugInput
    ldrh r0, [r0, #0x66]
    tst r0, #0x200
    beq consume_all
    mov r0, r11
    bl _ZN4Unit10isHomeSideEv
    cmp r0, #0
    add r5, sp, #0x14
    mov r2, #0
    str r7, [sp]
    mov r0, r10
    beq debug_away
    mov r1, r11
    mov r3, r2
    b call_basic
debug_away:
    ldr r1, [sp, #8]
    mov r3, #1
call_basic:
    str r5, [sp, #4]
    bl _ZN9CUtilGame16getBasicCommandsEP4UnitiiiPi
    ldr r1, [sp, #0x14]
    ldr r0, =gLastEncountResult
    cmp r1, r9
    cmpne r1, r8
    bne check_cmd1
    ldrb r2, [r4, #0x12]
    mov r1, #2
    orr r2, r2, #0x20
    strb r2, [r4, #0x12]
    str r1, [r0]
    b apply_debug_pow
check_cmd1:
    ldr r1, [sp, #0x18]
    cmp r1, r9
    cmpne r1, r8
    ldreqb r2, [r4, #0x12]
    moveq r1, #2
    orreq r2, r2, #0x40
    streqb r2, [r4, #0x12]
    streq r1, [r0]
apply_debug_pow:
    ldr r1, [r0]
    mov r0, r4
    bl _ZN13EncountRecord21setRandomResultPowersEi
consume_all:
    mov r5, #0x1e
    mov r0, r10
    mov r1, r5
    mov r2, r11
    mov r3, r4
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv
    ldr r2, [sp, #8]
    mov r0, r10
    mov r1, r5
    add r3, r4, #2
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv
    ldrsh r2, [r4]
    mov r0, r10
    mov r1, r11
    bl _ZN9CUtilGame21consumeCommandStaminaEP4Unitsz
    ldrsh r2, [r4, #2]
    ldr r1, [sp, #8]
    mov r0, r10
    bl _ZN9CUtilGame21consumeCommandStaminaEP4Unitsz
    ldr r0, =gLastEncountResult
    ldr r0, [r0]
    add sp, sp, #0x34
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
