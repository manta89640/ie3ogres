// clang-format off
#include "CUtilGame.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "audioplayer.hpp"
#include "random.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z14GetUnitTeamIdxi(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z17GetTeamGoalBoundsi(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z19IsWirelessMatchModev(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z21IsUnitOnHomeSideByIdxi(void);
void _Z23SetEncountAttackerPowerPvi(void);
void _Z23SetEncountDefenderPowerPvi(void);
void _Z7GetUniti(void);
void _ZN11AudioPlayer10playEffectEi(void);
void _ZN11CLogicThink14getCommandInfoEt(void);
void _ZN11CLogicThink17selectBestUnitCmdEP4Unitiiii(void);
void _ZN11CLogicThink19selectKeeperBaseCmdEP4Unitii(void);
void _ZN11CLogicThink22getCommandActionOffsetEi(void);
void _ZN11ShootRecord14setKeeperPowerEi(void);
void _ZN11ShootRecord15setShooterPowerEi(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit13setFieldStateEht(void);
void _ZN4Unit19getFieldActionParamEv(void);
void _ZN4Unit7getPassEv(void);
void _ZN4Unit8getLevelEv(void);
void _ZN6Random5RandAEm(void);
void _ZN6Random5RandBEm(void);
void _ZN7CConfig8getParamEPKc(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame15launchShootBallElliiiii(void);
void _ZN9CUtilGame15stopAndFaceBallEP4Unit(void);
void _ZN9CUtilGame16assignBallToUnitEiiiii(void);
void _ZN9CUtilGame16stopUnitMovementEP4Unit(void);
void _ZN9CUtilGame17getMatchCalcParamEi(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame18addShootChainBonusEs(void);
void _ZN9CUtilGame18calcCpuCommandRateEP4Uniti(void);
void _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos(void);
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPK15SCommandCostArg(void);
void _ZN9CUtilGame18findTeamGoalkeeperEi(void);
void _ZN9CUtilGame18getEventPacketDataEi(void);
void _ZN9CUtilGame18getShootChainBonusEv(void);
void _ZN9CUtilGame18setUnitActionStateEP4Unitiiii(void);
void _ZN9CUtilGame18setUnitAngleAndDirEP4Unitt(void);
void _ZN9CUtilGame19setCommandPauseFlagEii(void);
void _ZN9CUtilGame20launchDeflectedShootEP15AntiShootRecordP4UnitPK12SCommandInfoi(void);
void _ZN9CUtilGame21applyShootChainEffectEP4Unitiii(void);
void _ZN9CUtilGame21consumeCommandStaminaEP4Unit15SCommandCostArg(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo(void);
void _ZN9CUtilGame22getTeamShootChainStateEi(void);
void _ZN9CUtilGame22setTeamShootChainStateEii(void);
void _ZN9CUtilGame23finalizeAntiShootRecordEi(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN9CUtilGame23updateCommandEventStateEii(void);
void _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii(void);
void _ZN9CUtilGame25getCurrentAntiShootRecordEv(void);
void _ZN9CUtilGame25triggerShootChainCutsceneEP4UnitS1_iii(void);
void _u32_div_f(void);
}
#endif

extern const char sMatchSbsGosaAngleMax[];
extern const char sMatchSbsGosaAngleMin[];
extern const char sMatchScGosaAngleMax[];
extern const char sMatchScGosaAngleMin[];

u8 CUtilGame::getShootTeamFlag(int teamIdx)
{
    return shootTeamFlag[teamIdx];
}

void CUtilGame::setShootSelectedCmd(int teamIdx, int cmdId)
{
    shootSelectedCmd[teamIdx] = cmdId;
}

int CUtilGame::getShootSelectedCmd(int teamIdx)
{
    return shootSelectedCmd[teamIdx];
}

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
void CUtilGame::selectCpuShootCommand(int teamIdx, int *outCmd)
{
    int cmds[4];
    Unit *gk;
    Unit *ballUnit;
    int cmdCount;
    int i;
    int rate;
    u32 roll = Random::RandB(100);
    ballUnit = GetUnit(gBall.ownerUnitIdx);
    if (ballUnit == NULL) {
        ballUnit = GetUnit(gBall.lastOwnerUnitIdx);
    }

    if (GetUnitTeamIdx(ballUnit) == teamIdx) {
        Unit *oppGk = findTeamGoalkeeper(GetOpponentTeamIdx(ballUnit));
        cmdCount = collectAvailableCommands(ballUnit, oppGk, 1, FALSE, cmds, 4);
        rate = calcCpuCommandRate(ballUnit, cmdCount);
        if (ballUnit->thinkState->forcedCmdId != 0) {
            for (i = 0; i < cmdCount; i++) {
                int forced = ballUnit->thinkState->forcedCmdId;
                if (forced == cmds[i]) {
                    *outCmd = cmds[i];
                    return;
                }
            }
        }
        if (getTeamShootChainState(ballUnit->getTeamIdx()) != 0) {
            *outCmd = gLogicThink.selectBestUnitCmd(ballUnit, 7, 0, 0x20, 0);
            if (*outCmd == 0) {
                *outCmd = 0x14;
            }
            return;
        }
        if (cmdCount > 0 && roll < (u32)rate) {
            *outCmd = cmds[roll % (u32)cmdCount];
            return;
        }
        BOOL isSpecialBall = (gBall.stateFlags & 0x80) != 0;
        if (!isSpecialBall) {
            if (Random::RandB(100) < (u32)getMatchCalcParam(0x16)) {
                *outCmd = 0x15;
                return;
            }
            *outCmd = 0x14;
            return;
        }
        if (roll & 1) {
            *outCmd = 0x16;
            return;
        }
        *outCmd = 0x17;
        return;
    }

    gk = findTeamGoalkeeper(teamIdx);
    cmdCount = collectAvailableCommands(gk, ballUnit, 1, TRUE, cmds, 4);
    rate = calcCpuCommandRate(gk, cmdCount);
    if (gk->thinkState->forcedCmdId != 0) {
        for (i = 0; i < cmdCount; i++) {
            int forced = gk->thinkState->forcedCmdId;
            if (forced == cmds[i]) {
                *outCmd = cmds[i];
                return;
            }
        }
    }
    if (cmdCount > 0 && roll < (u32)rate) {
        *outCmd = cmds[roll % (u32)cmdCount];
        return;
    }
    if (gk == NULL) {
        *outCmd = 0x1E;
        return;
    }
    *outCmd = gLogicThink.selectKeeperBaseCmd(gk, Random::RandB(2), 0);
}
#pragma opt_common_subs reset
#pragma optimization_level reset
#else
asm void CUtilGame::selectCpuShootCommand(int teamIdx, int *outCmd)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x20
    mov r10, r0
    mov r0, #0x64
    mov r6, r1
    mov r9, r2
    bl _ZN6Random5RandBEm
    ldr r4, =gBall
    mov r8, r0
    ldr r0, [r4, #0x48]
    bl _Z7GetUniti
    movs r5, r0
    bne L_6F24
    ldr r0, [r4, #0x4c]
    bl _Z7GetUniti
    mov r5, r0
    L_6F24:
    mov r0, r5
    bl _Z14GetUnitTeamIdxP4Unit
    cmp r6, r0
    bne L_70BC
    mov r0, r5
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame18findTeamGoalkeeperEi
    mov r7, #0
    mov r2, r0
    str r7, [sp]
    add r4, sp, #0x10
    mov r0, #4
    str r4, [sp, #4]
    str r0, [sp, #8]
    mov r0, r10
    mov r1, r5
    mov r3, #1
    bl _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii
    mov r6, r0
    mov r0, r10
    mov r1, r5
    mov r2, r6
    bl _ZN9CUtilGame18calcCpuCommandRateEP4Uniti
    str r0, [sp, #0xc]
    ldr r0, [r5, #0x88]
    ldrh r0, [r0, #0x32]
    cmp r0, #0
    beq L_6FC8
    b L_6FC0
    L_6FA0:
    ldr r1, [r5, #0x88]
    ldr r0, [r4, r7, lsl #2]
    ldrh r1, [r1, #0x32]
    cmp r0, r1
    addeq sp, sp, #0x20
    streq r0, [r9]
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r7, r7, #1
    L_6FC0:
    cmp r7, r6
    blt L_6FA0
    L_6FC8:
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame22getTeamShootChainStateEi
    cmp r0, #0
    beq L_701C
    mov r0, #0x20
    str r0, [sp]
    mov r3, #0
    ldr r0, =gLogicThink
    mov r1, r5
    str r3, [sp, #4]
    mov r2, #7
    bl _ZN11CLogicThink17selectBestUnitCmdEP4Unitiiii
    str r0, [r9]
    cmp r0, #0
    moveq r0, #0x14
    add sp, sp, #0x20
    streq r0, [r9]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    L_701C:
    cmp r6, #0
    ble L_7050
    ldr r0, [sp, #0xc]
    cmp r8, r0
    bhs L_7050
    mov r0, r8
    mov r1, r6
    bl _u32_div_f
    add r0, sp, #0x10
    ldr r0, [r0, r1, lsl #2]
    add sp, sp, #0x20
    str r0, [r9]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    L_7050:
    ldr r0, =gBall
    ldrb r0, [r0, #0x5b]
    tst r0, #0x80
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L_70A0
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r4, r0
    mov r0, r10
    mov r1, #0x16
    bl _ZN9CUtilGame17getMatchCalcParamEi
    cmp r4, r0
    movlo r0, #0x15
    strlo r0, [r9]
    movhs r0, #0x14
    add sp, sp, #0x20
    strhs r0, [r9]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    L_70A0:
    tst r8, #1
    movne r0, #0x16
    strne r0, [r9]
    moveq r0, #0x17
    add sp, sp, #0x20
    streq r0, [r9]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    L_70BC:
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame18findTeamGoalkeeperEi
    mov r4, r0
    mov r2, r5
    mov r3, #1
    add r11, sp, #0x10
    stmia sp, {r3, r11}
    mov r5, #4
    mov r0, r10
    mov r1, r4
    str r5, [sp, #8]
    bl _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii
    mov r6, r0
    mov r0, r10
    mov r1, r4
    mov r2, r6
    bl _ZN9CUtilGame18calcCpuCommandRateEP4Uniti
    ldr r1, [r4, #0x88]
    str r0, [sp, #0xc]
    ldrh r0, [r1, #0x32]
    cmp r0, #0
    beq L_7148
    mov r7, #0
    b L_7140
    L_7120:
    ldr r1, [r4, #0x88]
    ldr r0, [r11, r7, lsl #2]
    ldrh r1, [r1, #0x32]
    cmp r0, r1
    addeq sp, sp, #0x20
    streq r0, [r9]
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r7, r7, #1
    L_7140:
    cmp r7, r6
    blt L_7120
    L_7148:
    cmp r6, #0
    ble L_717C
    ldr r0, [sp, #0xc]
    cmp r8, r0
    bhs L_717C
    mov r0, r8
    mov r1, r6
    bl _u32_div_f
    add r0, sp, #0x10
    ldr r0, [r0, r1, lsl #2]
    add sp, sp, #0x20
    str r0, [r9]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    L_717C:
    cmp r4, #0
    moveq r0, #0x1e
    addeq sp, sp, #0x20
    streq r0, [r9]
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, #2
    bl _ZN6Random5RandBEm
    mov r2, r0
    ldr r0, =gLogicThink
    mov r1, r4
    mov r3, #0
    bl _ZN11CLogicThink19selectKeeperBaseCmdEP4Unitii
    str r0, [r9]
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::applyShootCommands(u16 homeCmd, u16 awayCmd, u8 shootMode)
{
    ShootRecord *rec = getCurrentShootRecord();
    Unit *shooter = GetUnit(rec->shooterIdx);
    Unit *keeper = GetUnit(rec->keeperIdx);
    SCommandInfo *homeInfo = gLogicThink.getCommandInfo(homeCmd);
    SCommandInfo *awayInfo = gLogicThink.getCommandInfo(awayCmd);
    BOOL isBlockable = FALSE;
    if (isEventPlaying()) {
        return 0;
    }
    int ballTeam = GetUnitTeamIdx(gBall.lastOwnerUnitIdx);
    if (ballTeam == 0) {
        if (homeInfo != NULL && homeInfo->category == 7) {
            isBlockable = TRUE;
        }
        rec->keeperCmd = (s16)awayCmd;
        rec->shooterCmd = (s16)homeCmd;
    } else {
        if (awayInfo != NULL && awayInfo->category == 7) {
            isBlockable = TRUE;
        }
        rec->keeperCmd = (s16)homeCmd;
        rec->shooterCmd = (s16)awayCmd;
    }
    rec->shootMode = shootMode;

    if (!IsWirelessMatchMode() && shooter->isAwaySide() && rec->shooterCmd == 0x15) {
        int shooterScore = shooter->getFieldActionParam();
        shooterScore += gLogicThink.getCommandActionOffset(rec->shooterCmd);
        int keeperScore = keeper->getFieldActionParam();
        keeperScore += gLogicThink.getCommandActionOffset(rec->keeperCmd);
        if (shooterScore > keeperScore) {
            rec->shooterCmd = 0x14;
        }
    }

    if (shooter->isAwaySide()) {
        if (isBlockable || ((rec->shootFlags & 1) ? TRUE : FALSE)) {
            FieldPos targetPos;
            u32 flags = (rec->shootFlags & 0x20) ? 2 : 0;
            calcShootTargetPos(shooter, flags | 0xE00, &targetPos);
            if (!IsFieldPosInvalid(&targetPos)) {
                shootTargetPos[0] = targetPos.x;
                shootTargetPos[1] = targetPos.z;
            }
        }
    }

    applyShootCommandBonus(shooter, ballTeam == 0 ? homeInfo : awayInfo);

    if (rec->shooterCmd == 0x15 && keeper != NULL && keeper->isAwaySide() && !IsWirelessMatchMode() &&
        rec->keeperCmd == 0x1E) {
        if (Random::RandA(100) < (u32)getMatchCalcParam(0x15)) {
            rec->keeperCmd = 0x1F;
        }
    }

    if (rec->shooterCmd == 0x15) {
        rec->shootFlags |= 4;
    }
    if (rec->shooterCmd == 0x17) {
        rec->shootFlags |= 2;
    }
    ballControlFlag = 1;
    if (!isEventPlaying()) {
        setCommandPauseFlag(TRUE, TRUE);
    }

    consumeUnitStamina(0x1E, shooter, &rec->shooterCmd);
    consumeCommandStamina(shooter, rec->shooterCmd);
    if (keeper != NULL) {
        consumeCommandStamina(keeper, rec->keeperCmd);
        consumeUnitStamina(0x1E, keeper, &rec->keeperCmd);
    }
    return 0;
}
#else
asm int CUtilGame::applyShootCommands(u16 homeCmd, u16 awayCmd, u8 shootMode)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    mov r10, r0
    mov r9, r1
    mov r11, r2
    str r3, [sp]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r4, r0
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    mov r5, r0
    ldrsb r0, [r4, #0xd]
    bl _Z7GetUniti
    ldr r7, =gLogicThink
    mov r6, r0
    mov r0, r7
    mov r1, r9
    bl _ZN11CLogicThink14getCommandInfoEt
    mov r8, r0
    mov r0, r7
    mov r1, r11
    bl _ZN11CLogicThink14getCommandInfoEt
    str r0, [sp, #8]
    mov r0, r10
    mov r7, #0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0x14
    movne r0, r7
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gBall
    ldr r0, [r0, #0x4c]
    bl _Z14GetUnitTeamIdxi
    str r0, [sp, #4]
    cmp r0, #0
    bne L_7270
    cmp r8, #0
    beq L_7264
    ldrb r0, [r8]
    cmp r0, #7
    moveq r7, #1
    L_7264:
    strh r11, [r4, #0xa]
    strh r9, [r4, #8]
    b L_7290
    L_7270:
    ldr r0, [sp, #8]
    cmp r0, #0
    beq L_7288
    ldrb r0, [r0]
    cmp r0, #7
    moveq r7, #1
    L_7288:
    strh r9, [r4, #0xa]
    strh r11, [r4, #8]
    L_7290:
    ldr r0, [sp]
    strb r0, [r4, #0x12]
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    bne L_7304
    mov r0, r5
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L_7304
    ldrsh r0, [r4, #8]
    cmp r0, #0x15
    bne L_7304
    mov r0, r5
    bl _ZN4Unit19getFieldActionParamEv
    mov r9, r0
    ldrsh r1, [r4, #8]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    add r9, r9, r0
    mov r0, r6
    bl _ZN4Unit19getFieldActionParamEv
    mov r11, r0
    ldrsh r1, [r4, #0xa]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    add r0, r11, r0
    cmp r9, r0
    movgt r0, #0x14
    strgth r0, [r4, #8]
    L_7304:
    mov r0, r5
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L_7378
    cmp r7, #0
    bne L_7334
    ldrb r0, [r4, #0xf]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L_7378
    L_7334:
    ldrb r0, [r4, #0xf]
    add r7, sp, #0xc
    mov r1, r5
    tst r0, #0x20
    movne r2, #2
    moveq r2, #0
    mov r0, r10
    mov r3, r7
    orr r2, r2, #0xe00
    bl _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos
    mov r0, r7
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    ldreq r0, [sp, #0xc]
    streq r0, [r10, #0x6c]
    ldreq r0, [sp, #0x10]
    streq r0, [r10, #0x70]
    L_7378:
    ldr r0, [sp, #4]
    mov r1, r5
    cmp r0, #0
    ldrne r8, [sp, #8]
    mov r0, r10
    mov r2, r8
    bl _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo
    ldrsh r0, [r4, #8]
    cmp r0, #0x15
    bne L_73F0
    cmp r6, #0
    beq L_73F0
    mov r0, r6
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L_73F0
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    ldreqsh r0, [r4, #0xa]
    cmpeq r0, #0x1e
    bne L_73F0
    mov r0, #0x64
    bl _ZN6Random5RandAEm
    mov r7, r0
    mov r0, r10
    mov r1, #0x15
    bl _ZN9CUtilGame17getMatchCalcParamEi
    cmp r7, r0
    movlo r0, #0x1f
    strloh r0, [r4, #0xa]
    L_73F0:
    ldrsh r0, [r4, #8]
    mov r7, #1
    cmp r0, #0x15
    ldreqb r0, [r4, #0xf]
    orreq r0, r0, #4
    streqb r0, [r4, #0xf]
    ldrsh r0, [r4, #8]
    cmp r0, #0x17
    ldreqb r0, [r4, #0xf]
    orreq r0, r0, #2
    streqb r0, [r4, #0xf]
    mov r0, r10
    strb r7, [r10, #0x36d]
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne L_7440
    mov r0, r10
    mov r1, r7
    mov r2, r7
    bl _ZN9CUtilGame19setCommandPauseFlagEii
    L_7440:
    mov r7, #0x1e
    mov r0, r10
    mov r1, r7
    mov r2, r5
    add r3, r4, #8
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPK15SCommandCostArg
    ldrsh r2, [r4, #8]
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame21consumeCommandStaminaEP4Unit15SCommandCostArg
    cmp r6, #0
    beq L_7494
    ldrsh r2, [r4, #0xa]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame21consumeCommandStaminaEP4Unit15SCommandCostArg
    mov r0, r10
    mov r1, r7
    mov r2, r6
    add r3, r4, #0xa
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPK15SCommandCostArg
    L_7494:
    mov r0, #0
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

ShootRecord *CUtilGame::advanceShootChainRecord(ShootRecord *rec, u8 chainStep, u8 chainFlags)
{
    BOOL alreadyChained = (rec->chainFlags & 8) != 0;
    if (!alreadyChained) {
        rec->chainFlags |= (u8)(chainFlags | 8);
        rec->chainStep = chainStep;
        return rec;
    }
    ShootRecord copy;
    MI_CpuCopy8(rec, &copy, sizeof(ShootRecord));
    ShootRecord *next = allocShootRecord();
    MI_CpuCopy8(&copy, next, sizeof(ShootRecord));
    next->chainStep = chainStep;
    next->chainFlags = (u8)(chainFlags | 8);
    return next;
}

ShootRecord *CUtilGame::allocShootRecord(void)
{
    if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0) {
        shootRecordIdx = 0;
        return shootRecords;
    }
    shootRecordIdx++;
    if (shootRecordIdx >= 16) {
        shootRecordIdx = 0;
    }
    ShootRecord *rec = &shootRecords[shootRecordIdx];
    MI_CpuFill8(rec, 0, sizeof(ShootRecord));
    rec->keeperIdx = -1;
    rec->shooterIdx = -1;
    return rec;
}

ShootRecord *CUtilGame::getCurrentShootRecord(void)
{
    s8 idx = shootRecordIdx;
    if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0) {
        return shootRecords;
    }
    if (isEventPlaying()) {
        idx = (s8)getActiveRecordIndices()[3];
    }
    if (idx < 0) {
        return NULL;
    }
    return &shootRecords[idx];
}

AntiShootRecord *CUtilGame::resetMatchSlot(void)
{
    if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0 && isEventPlaying()) {
        antiShootRecordIdx = 0;
        AntiShootRecord *rec = antiShootRecords;
        MI_CpuFill8(rec, 0, sizeof(AntiShootRecord));
        rec->eventInfo[0] = 0xFF;
        rec->shooterIdx = -1;
        rec->shooterSkill = 0;
        rec->blockerIdx = -1;
        rec->blockerSkill = 0;
        rec->keeperIdx = -1;
        rec->resultFlagsLo = 0;
        rec->resultType = 0;
        rec->fieldX = 0;
        rec->fieldZ = 0;
        rec->blockerDuel = 0;
        rec->keeperDuel = 0;
        return antiShootRecords;
    }
    antiShootRecordIdx++;
    if (antiShootRecordIdx >= 16) {
        antiShootRecordIdx = 0;
    }
    AntiShootRecord *rec = &antiShootRecords[antiShootRecordIdx];
    MI_CpuFill8(rec, 0, sizeof(AntiShootRecord));
    rec->eventInfo[0] = 0xFF;
    rec->shooterIdx = -1;
    rec->shooterSkill = 0;
    rec->blockerIdx = -1;
    rec->blockerSkill = 0;
    rec->keeperIdx = -1;
    rec->resultFlagsLo = 0;
    rec->resultType = 0;
    rec->fieldX = 0;
    rec->fieldZ = 0;
    rec->blockerDuel = 0;
    rec->keeperDuel = 0;
    return rec;
}

AntiShootRecord *CUtilGame::getCurrentAntiShootRecord(void)
{
    s8 idx = antiShootRecordIdx;
    if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0 && isEventPlaying()) {
        return antiShootRecords;
    }
    if (isEventPlaying()) {
        idx = (s8)getActiveRecordIndices()[7];
    }
    if (idx < 0) {
        return NULL;
    }
    return &antiShootRecords[idx];
}

AntiShootRecord *CUtilGame::getAntiShootRecordBefore(int count)
{
    int idx = antiShootRecordIdx;
    if (gGameData.isWirelessMatch != 0 && gWirelessUtil.isHost == 0 && isEventPlaying()) {
        return antiShootRecords;
    }
    if (isEventPlaying()) {
        idx = (s8)getActiveRecordIndices()[7];
    }
    if (idx < 0) {
        return NULL;
    }
    idx -= count;
    if (idx < 0) {
        idx += 16;
    }
    return &antiShootRecords[idx];
}

AntiShootRecord *CUtilGame::getActiveAntiShootRecord(void)
{
    if (gUtilGame->isEventPlaying()) {
        return gUtilGame->getCurrentAntiShootRecord();
    }
    return gUtilGame->getAntiShootRecordBefore(1);
}

void CUtilGame::resetShootResult(void)
{
    shootResult = 1;
}

void CUtilGame::updateShootResult(const AntiShootRecord *rec)
{
    if (rec == NULL || rec->shooterIdx == -1) {
        return;
    }
    u8 res = rec->resultType;
    if (res == 1 || res == 2 || res == 5) {
        shootResult = res;
    }
}

int CUtilGame::getShootResult(void)
{
    return shootResult;
}

void CUtilGame::selectCpuAntiShootDecision(Unit *blocker)
{
    Unit *shooter = GetUnit(getCurrentShootRecord()->shooterIdx);
    if (IsTeamCpuControlled(blocker->getTeamIdx()) == 1) {
        int cmds[4];
        int cmdCount = collectAvailableCommands(blocker, shooter, 2, TRUE, cmds, 4);
        int rate = calcCpuCommandRate(blocker, cmdCount);
        u32 roll = Random::RandB(100);
        if (cmdCount > 0 && roll < (u32)rate) {
            cpuAntiShootDecision = 1;
            return;
        }
        cpuAntiShootDecision = 2;
        return;
    }
    cpuAntiShootDecision = 0;
}

#ifdef NONMATCHING
void CUtilGame::selectCpuAntiShootCommand(int teamIdx, int *outCmd)
{
    (void)teamIdx;
    AntiShootRecord *antiRec = getCurrentAntiShootRecord();
    Unit *blocker = GetUnit(antiRec->shooterIdx);
    Unit *shooter = GetUnit(getCurrentShootRecord()->shooterIdx);
    switch (cpuAntiShootDecision) {
    case 0:
        *outCmd = 0;
        break;
    case 1: {
        int cmds[4];
        int cmdCount = collectAvailableCommands(blocker, shooter, 2, TRUE, cmds, 4);
        *outCmd = cmds[Random::RandB(100) % (u32)cmdCount];
        gUtilGame->stopAndFaceBall(blocker);
        break;
    }
    case 2:
        *outCmd = 0;
        antiRec->resultFlagsLo = (u8)(antiRec->resultFlagsLo | 2);
        break;
    }
}
#else
asm void CUtilGame::selectCpuAntiShootCommand(int teamIdx, int *outCmd)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x1c
    mov r8, r0
    mov r6, r2
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    mov r5, r0
    ldrsb r0, [r5, #0x20]
    bl _Z7GetUniti
    mov r4, r0
    mov r0, r8
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xc]
    bl _Z7GetUniti
    ldr r1, [r8, #0x3b0]
    mov r2, r0
    cmp r1, #0
    beq L_7A10
    cmp r1, #1
    beq L_7A20
    cmp r1, #2
    beq L_7A7C
    add sp, sp, #0x1c
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    L_7A10:
    mov r0, #0
    add sp, sp, #0x1c
    str r0, [r6]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    L_7A20:
    mov r0, #1
    str r0, [sp]
    add r7, sp, #0xc
    mov r0, r8
    mov r1, r4
    str r7, [sp, #4]
    mov r5, #4
    mov r3, #2
    str r5, [sp, #8]
    bl _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii
    mov r5, r0
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r1, r5
    bl _u32_div_f
    ldr r1, [r7, r1, lsl #2]
    ldr r0, =gUtilGame
    str r1, [r6]
    ldr r0, [r0]
    mov r1, r4
    bl _ZN9CUtilGame15stopAndFaceBallEP4Unit
    add sp, sp, #0x1c
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    L_7A7C:
    mov r0, #0
    str r0, [r6]
    ldrb r1, [r5, #0x29]
    mov r0, r1, lsl #0x1c
    mov r0, r0, lsr #0x1c
    orr r0, r0, #2
    and r0, r0, #0xff
    bic r1, r1, #0xf
    and r0, r0, #0xf
    orr r0, r1, r0
    strb r0, [r5, #0x29]
    add sp, sp, #0x1c
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
static inline BOOL isCommandHissatsu(const SCommandInfo *info)
{
    BOOL a = (info->category == 5 || info->category == 6) ? TRUE : FALSE;
    BOOL b = (a || info->category == 7) ? TRUE : FALSE;
    return (b || info->category == 8) ? TRUE : FALSE;
}

int CUtilGame::resolveAntiShootCommands(u16 unitIdx, u16 cmdId)
{
    ShootRecord *shootRec = getCurrentShootRecord();
    AntiShootRecord *antiRec = getCurrentAntiShootRecord();
    antiRec->shooterSkill = cmdId;
    Unit *shooter = GetUnit(shootRec->shooterIdx);
    Unit *blocker = GetUnit(unitIdx);
    SCommandInfo *shootInfo = gLogicThink.getCommandInfo(shootRec->shooterCmd);
    SCommandInfo *antiInfo = gLogicThink.getCommandInfo(antiRec->shooterSkill);
    int result;

    if (isEventPlaying()) {
        result = antiRec->resultType;
    } else {
        if (antiRec->keeperDuel == 1 && ((antiInfo->chainFlags & 8) ? TRUE : FALSE) == TRUE) {
            if (gLogicThink.shootChainCutsceneFlag == 1 &&
                ((blocker->fieldPresence->flags & 0x1000) ? TRUE : FALSE) == TRUE) {
                result = 1;
                antiRec->resultType = 1;
                triggerShootChainCutscene(blocker->companionIdx, -1, 1, 1, 1);
                goto dispatch_result;
            } else {
                Unit *antiUnit = GetUnit(antiRec->shooterIdx);
                SCommandInfo *info = gLogicThink.getCommandInfo(antiRec->shooterSkill);
                if (isCommandHissatsu(info) && gGameData.isWirelessMatch == 0) {
                    gUtilGame->updateCommandEventState(antiUnit, (u16)antiRec->shooterSkill);
                }
                finalizeAntiShootRecord(0);
                result = 5;
                antiRec->resultType = (u8)result;
            }
        } else {
            int shootScore = shooter->getFieldActionParam() + gLogicThink.getCommandActionOffset(shootRec->shooterCmd);
            int blockScore = blocker->getFieldActionParam() + gLogicThink.getCommandActionOffset(antiRec->shooterSkill);
            int advantage;
            if (shootScore > blockScore) {
                advantage = -1;
            } else if (shootScore < blockScore) {
                advantage = 1;
            } else {
                int lvDiff = shooter->getLevel() - blocker->getLevel();
                int rate;
                if (lvDiff >= 20) {
                    rate = 90;
                } else if (lvDiff >= 18) {
                    rate = 50;
                } else if (lvDiff >= 16) {
                    rate = 40;
                } else if (lvDiff >= 14) {
                    rate = 30;
                } else if (lvDiff >= 12) {
                    rate = 20;
                } else if (lvDiff >= 10) {
                    rate = 10;
                } else if (lvDiff >= 8) {
                    rate = 8;
                } else if (lvDiff >= 6) {
                    rate = 5;
                } else {
                    rate = 0;
                }
                if (Random::RandA(100) < (u32)rate) {
                    advantage = -1;
                } else {
                    advantage = 0;
                }
            }

            if (advantage == -1) {
                result = 0;
            } else {
                int chainMode = (shootRec->shootMode != 0) ? (shootRec->shootMode - 1) : 0;
                int shootPower;
                if (isCommandHissatsu(shootInfo)) {
                    shootPower = applyShootChainEffect(shooter, shootInfo, 9, chainMode, 2, blocker, 0);
                } else if ((shootRec->shootFlags & 1) ? TRUE : FALSE) {
                    shootPower = applyShootChainEffect(shooter, shootInfo, 6, chainMode, 2, blocker, 0);
                } else if ((shootRec->shootFlags & 4) ? TRUE : FALSE) {
                    shootPower = applyShootChainEffect(shooter, shootInfo, 5, chainMode, 2, blocker, 0);
                } else {
                    shootPower = applyShootChainEffect(shooter, shootInfo, 4, chainMode, 2, blocker, 0);
                }
                shootPower += (shootPower * getShootChainBonus()) / 100;
                if (shootPower < 1) {
                    shootPower = 1;
                }

                int blockPower;
                int isShootBlock;
                if (((antiInfo->chainFlags & 4) ? TRUE : FALSE) != FALSE) {
                    blockPower = applyShootChainEffect(blocker, antiInfo, 0x20, 0, 2, shooter, 0);
                    isShootBlock = 1;
                }
                if (((antiInfo->chainFlags & 2) ? TRUE : FALSE) != FALSE) {
                    isShootBlock = 0;
                    blockPower = applyShootChainEffect(blocker, antiInfo, 0x1C, 0, 2, shooter, 0);
                }
                if (blockPower < 1) {
                    blockPower = 1;
                }
                if (advantage == 1) {
                    shootPower = 1;
                    if (blockPower < 3) {
                        blockPower = (int)Random::RandA(5) + 3;
                    }
                }
                if (isShootBlock == 1) {
                    if (shootPower >= blockPower) {
                        result = 0;
                    } else {
                        finalizeAntiShootRecord(0);
                        result = 2;
                    }
                } else {
                    if ((shootPower * 75) / 100 >= blockPower) {
                        result = 0;
                    } else if ((shootPower * 125) / 100 > blockPower) {
                        finalizeAntiShootRecord(1);
                        result = 3;
                    } else {
                        finalizeAntiShootRecord(1);
                        result = 4;
                    }
                }
            }
            antiRec->resultType = (u8)result;
        }
    }

dispatch_result:
    switch (result) {
    case 0:
        setUnitActionState(GetUnit(antiRec->shooterIdx), 0x1E, 1, 0, 1);
        blocker->setFieldState(3, 0x1E);
        if (IsUnitOnHomeSideByIdx(antiRec->shooterIdx)) {
            gAudioPlayer.playEffect(0x20);
        } else {
            gAudioPlayer.playEffect(0x1F);
        }
        break;
    case 2:
        setUnitActionState(GetUnit(shootRec->shooterIdx), 0x0F, 1, 0, 1);
        launchDeflectedShoot(antiRec, blocker, antiInfo, 2);
        break;
    case 3: {
        setUnitActionState(GetUnit(shootRec->shooterIdx), 0x1E, 1, 0, 1);
        setUnitActionState(GetUnit(antiRec->shooterIdx), 0x1E, 1, 0, 1);
        addShootChainBonus(-50);
        finalizeAntiShootRecord(1);
        EncountRecord *enc = getCurrentEncountRecord();
        enc->defenderIdx = antiRec->shooterIdx;
        enc->attackerIdx = shootRec->shooterIdx;
        enc->encountPhase = 4;
        enc->encountType = 3;
        enc->encountFlags |= 9;
        enc->attackerCmd = 1;
        enc->defenderCmd = cmdId;
        enc->attackerFlag = 1;
        enc->defenderFlag = 1;
        SetEncountAttackerPower(enc, 40);
        SetEncountDefenderPower(enc, 50);
        enc->resultType = 4;
        break;
    }
    case 4: {
        setUnitActionState(GetUnit(shootRec->shooterIdx), 0x1E, 1, 0, 1);
        assignBallToUnit(antiRec->shooterIdx, 0, 1, 0, 0);
        int side = GetUnitPitchSide(blocker);
        u16 angle;
        if (side == 1) {
            angle = 0x4000;
        } else if (side == 0) {
            angle = 0xC000;
        }
        setUnitAngleAndDir(blocker, angle);
        stopUnitMovement(blocker);
        finalizeAntiShootRecord(1);
        EncountRecord *enc = getCurrentEncountRecord();
        enc->defenderIdx = antiRec->shooterIdx;
        enc->attackerIdx = shootRec->shooterIdx;
        enc->encountPhase = 4;
        enc->encountType = 3;
        enc->encountFlags |= 9;
        enc->attackerCmd = 1;
        enc->defenderCmd = cmdId;
        enc->attackerFlag = 1;
        enc->defenderFlag = 1;
        SetEncountAttackerPower(enc, 40);
        SetEncountDefenderPower(enc, 50);
        enc->resultType = 2;
        break;
    }
    case 5:
        launchDeflectedShoot(antiRec, blocker, antiInfo, 3);
        break;
    }

    antiRec->resultFlagsLo = (u8)(antiRec->resultFlagsLo | 4);
    if (result == 2 || result == 5) {
        Unit *keeper = GetUnit(getCurrentShootRecord()->keeperIdx);
        if (keeper != NULL && keeper->isAwaySide() == TRUE) {
            int cmds[4];
            int cmdCount = collectAvailableCommands(keeper, blocker, 1, TRUE, cmds, 4);
            u32 roll = Random::RandA(100);
            int rate = calcCpuCommandRate(keeper, cmdCount);
            int chosenCmd;
            if (keeper->thinkState->forcedCmdId != 0) {
                for (int i = 0; i < cmdCount; i++) {
                    if (cmds[i] == keeper->thinkState->forcedCmdId) {
                        chosenCmd = cmds[i];
                    }
                }
            } else {
                if (cmdCount > 0 && roll < (u32)rate) {
                    chosenCmd = cmds[roll % (u32)cmdCount];
                } else {
                    chosenCmd = gLogicThink.selectKeeperBaseCmd(keeper, Random::RandA(2), 0);
                }
            }
            getCurrentShootRecord()->keeperCmd = (s16)chosenCmd;
        }
    }

    if (!isEventPlaying()) {
        setCommandPauseFlag(TRUE, TRUE);
        consumeUnitStamina(0x1E, blocker, &antiRec->shooterSkill);
        consumeCommandStamina(blocker, antiRec->blockerSkill);
    }
    return result;
}
#else
asm int CUtilGame::resolveAntiShootCommands(u16 homeCmd, u16 awayCmd)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x3c
    mov r5, r0
    mov r6, r1
    str r2, [sp, #0x10]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r7, r0
    mov r0, r5
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    mov r8, r0
    ldr r0, [sp, #0x10]
    strh r0, [r8, #0x22]
    ldrsb r0, [r7, #0xc]
    bl _Z7GetUniti
    str r0, [sp, #0x24]
    mov r0, r6
    bl _Z7GetUniti
    ldr r6, =gLogicThink
    mov r9, r0
    ldrsh r1, [r7, #8]
    mov r0, r6
    bl _ZN11CLogicThink14getCommandInfoEt
    mov r10, r0
    ldrsh r1, [r8, #0x22]
    mov r0, r6
    bl _ZN11CLogicThink14getCommandInfoEt
    mov r11, r0
    mov r0, r5
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldrneb r0, [r8, #0x29]
    movne r0, r0, lsl #0x18
    movne r4, r0, lsr #0x1c
    bne L_8034
    ldrb r0, [r8, #0x2f]
    cmp r0, #1
    bne L_7C74
    ldrb r0, [r11, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne L_7C74
    ldr r0, =gLogicThink
    ldrb r0, [r0, #0x887]
    cmp r0, #1
    bne L_7BC4
    ldr r0, [r9, #0x84]
    ldrh r0, [r0, #0x16]
    tst r0, #0x1000
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne L_7BC4
    ldrb r1, [r8, #0x29]
    mov r4, #1
    mov r0, r4, lsl #0x1c
    bic r1, r1, #0xf0
    orr r0, r1, r0, lsr #24
    strb r0, [r8, #0x29]
    str r4, [sp]
    str r4, [sp, #4]
    ldrsh r1, [r9, #0x94]
    mov r0, r5
    mov r3, r4
    sub r2, r4, #2
    bl _ZN9CUtilGame25triggerShootChainCutsceneEP4UnitS1_iii
    b L_8034
    L_7BC4:
    ldrsb r0, [r8, #0x20]
    bl _Z7GetUniti
    mov r4, r0
    ldrsh r1, [r8, #0x22]
    ldr r0, =gLogicThink
    mov r6, #0
    bl _ZN11CLogicThink14getCommandInfoEt
    mov r2, #1
    ldrb r1, [r0]
    mov r10, r2
    mov r3, r2
    cmp r1, #5
    cmpne r1, #6
    movne r10, r6
    cmp r10, #0
    bne L_7C10
    ldrb r1, [r0]
    cmp r1, #7
    movne r3, #0
    L_7C10:
    cmp r3, #0
    bne L_7C24
    ldrb r0, [r0]
    cmp r0, #8
    movne r2, #0
    L_7C24:
    mov r0, #1
    cmp r2, #0
    moveq r0, #0
    cmp r0, #0
    beq L_7C5C
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    bne L_7C5C
    ldr r0, =gUtilGame
    ldrh r2, [r8, #0x22]
    ldr r0, [r0]
    mov r1, r4
    bl _ZN9CUtilGame23updateCommandEventStateEii
    L_7C5C:
    mov r0, r5
    mov r1, #0
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    ldrb r1, [r8, #0x29]
    mov r4, #5
    b L_8024
    L_7C74:
    ldr r0, [sp, #0x24]
    bl _ZN4Unit19getFieldActionParamEv
    mov r6, r0
    ldrsh r1, [r7, #8]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    add r6, r6, r0
    mov r0, r9
    bl _ZN4Unit19getFieldActionParamEv
    str r0, [sp, #0x28]
    ldrsh r1, [r8, #0x22]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    ldr r1, [sp, #0x28]
    add r0, r1, r0
    cmp r6, r0
    mvngt r0, #0
    strgt r0, [sp, #0x14]
    bgt L_7D64
    movlt r0, #1
    strlt r0, [sp, #0x14]
    blt L_7D64
    ldr r0, [sp, #0x24]
    bl _ZN4Unit8getLevelEv
    mov r6, r0
    mov r0, r9
    bl _ZN4Unit8getLevelEv
    sub r0, r6, r0
    cmp r0, #0x14
    movge r6, #0x5a
    bge L_7D44
    cmp r0, #0x12
    movge r6, #0x32
    bge L_7D44
    cmp r0, #0x10
    movge r6, #0x28
    bge L_7D44
    cmp r0, #0xe
    movge r6, #0x1e
    bge L_7D44
    cmp r0, #0xc
    movge r6, #0x14
    bge L_7D44
    cmp r0, #0xa
    movge r6, #0xa
    bge L_7D44
    cmp r0, #8
    movge r6, #8
    bge L_7D44
    mov r6, #5
    cmp r0, #6
    movlt r6, #0
    L_7D44:
    mov r0, #0x64
    bl _ZN6Random5RandAEm
    cmp r6, r0
    movhi r0, #0x64
    subhi r0, r0, #0x65
    strhi r0, [sp, #0x14]
    movls r0, #0
    strls r0, [sp, #0x14]
    L_7D64:
    ldr r0, [sp, #0x14]
    cmn r0, #1
    moveq r4, #0
    beq L_8020
    ldrb r1, [r7, #0x12]
    mov r2, #1
    mov r0, #0
    cmp r1, #0
    subne r0, r1, #1
    ldrb r1, [r10]
    mov r6, r2
    mov r3, r2
    cmp r1, #5
    cmpne r1, #6
    movne r6, #0
    cmp r6, #0
    bne L_7DB4
    ldrb r1, [r10]
    cmp r1, #7
    movne r3, #0
    L_7DB4:
    cmp r3, #0
    bne L_7DC8
    ldrb r1, [r10]
    cmp r1, #8
    movne r2, #0
    L_7DC8:
    cmp r2, #0
    beq L_7DFC
    str r0, [sp]
    mov r0, #2
    str r0, [sp, #4]
    str r9, [sp, #8]
    mov r1, #0
    str r1, [sp, #0xc]
    mov r0, r5
    mov r2, r10
    ldr r1, [sp, #0x24]
    mov r3, #9
    b L_7E94
    L_7DFC:
    ldrb r1, [r7, #0xf]
    tst r1, #1
    movne r1, #1
    moveq r1, #0
    cmp r1, #0
    beq L_7E40
    str r0, [sp]
    mov r0, #2
    str r0, [sp, #4]
    str r9, [sp, #8]
    mov r1, #0
    str r1, [sp, #0xc]
    mov r0, r5
    mov r2, r10
    ldr r1, [sp, #0x24]
    mov r3, #6
    b L_7E94
    L_7E40:
    ldrb r1, [r7, #0xf]
    mov r2, r10
    tst r1, #4
    movne r1, #1
    moveq r1, #0
    str r0, [sp]
    mov r0, #2
    cmp r1, #0
    str r0, [sp, #4]
    mov r1, #0
    mov r0, r5
    beq L_7E84
    str r9, [sp, #8]
    str r1, [sp, #0xc]
    ldr r1, [sp, #0x24]
    mov r3, #5
    b L_7E94
    L_7E84:
    str r9, [sp, #8]
    str r1, [sp, #0xc]
    ldr r1, [sp, #0x24]
    mov r3, #4
    L_7E94:
    bl _ZN9CUtilGame21applyShootChainEffectEP4Unitiii
    mov r6, r0
    mov r0, r5
    bl _ZN9CUtilGame18getShootChainBonusEv
    mul r1, r6, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    add r6, r6, r3
    cmp r6, #1
    ldrb r0, [r11, #0x13]
    movlt r6, #1
    tst r0, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L_7F18
    mov r2, #0
    str r2, [sp]
    mov r0, #2
    str r0, [sp, #4]
    ldr r0, [sp, #0x24]
    mov r1, r9
    str r0, [sp, #8]
    str r2, [sp, #0xc]
    mov r0, r5
    mov r2, r11
    mov r3, #0x20
    bl _ZN9CUtilGame21applyShootChainEffectEP4Unitiii
    mov r4, r0
    mov r0, #1
    str r0, [sp, #0x20]
    L_7F18:
    ldrb r0, [r11, #0x13]
    tst r0, #2
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L_7F6C
    mov r0, #0
    str r0, [sp, #0x20]
    str r0, [sp]
    mov r0, #2
    str r0, [sp, #4]
    ldr r0, [sp, #0x24]
    mov r1, r9
    str r0, [sp, #8]
    ldr r3, [sp, #0x20]
    mov r0, r5
    str r3, [sp, #0xc]
    mov r2, r11
    mov r3, #0x1c
    bl _ZN9CUtilGame21applyShootChainEffectEP4Unitiii
    mov r4, r0
    L_7F6C:
    ldr r0, [sp, #0x14]
    cmp r4, #1
    movlt r4, #1
    cmp r0, #1
    bne L_7F98
    cmp r4, #3
    mov r6, #1
    bge L_7F98
    mov r0, #5
    bl _ZN6Random5RandAEm
    add r4, r0, #3
    L_7F98:
    ldr r0, [sp, #0x20]
    cmp r0, #1
    bne L_7FC4
    cmp r6, r4
    movge r4, #0
    bge L_8020
    mov r0, r5
    mov r1, #0
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    mov r4, #2
    b L_8020
    L_7FC4:
    mov r0, #0x4b
    mul r1, r6, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    cmp r3, r4
    movge r4, #0
    bge L_8020
    mov r0, #0x7d
    mul r1, r6, r0
    smull r0, r3, r2, r1
    mov r0, r1, lsr #0x1f
    add r3, r0, r3, asr #5
    cmp r3, r4
    mov r0, r5
    mov r1, #1
    ble L_8018
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    mov r4, #3
    b L_8020
    L_8018:
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    mov r4, #4
    L_8020:
    ldrb r1, [r8, #0x29]
    L_8024:
    mov r0, r4, lsl #0x1c
    bic r1, r1, #0xf0
    orr r0, r1, r0, lsr #24
    strb r0, [r8, #0x29]
    L_8034:
    cmp r4, #5
    addls pc, pc, r4, lsl #2
    b L_82F0
    L_8040:
    b L_8058
    b L_82F0
    b L_80C0
    b L_8104
    b L_81D0
    b L_82D4
    L_8058:
    ldrsb r0, [r8, #0x20]
    bl _Z7GetUniti
    mov r3, #0
    mov r6, #0x1e
    mov r1, r0
    mov r0, r5
    mov r2, r6
    str r3, [sp]
    mov r3, #1
    str r3, [sp, #4]
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
    mov r0, r9
    mov r2, r6
    mov r1, #3
    bl _ZN4Unit13setFieldStateEht
    ldrsb r0, [r8, #0x20]
    bl _Z21IsUnitOnHomeSideByIdxi
    cmp r0, #0
    beq L_80B4
    ldr r0, =gAudioPlayer
    mov r1, #0x20
    L_80AC:
    bl _ZN11AudioPlayer10playEffectEi
    b L_82F0
    L_80B4:
    ldr r0, =gAudioPlayer
    mov r1, #0x1f
    b L_80AC
    L_80C0:
    ldrsb r0, [r7, #0xc]
    bl _Z7GetUniti
    mov r2, #0
    mov r1, r0
    mov r0, r5
    str r2, [sp]
    mov r3, #1
    mov r2, #0xf
    str r3, [sp, #4]
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
    mov r3, r11
    mov r0, #2
    str r0, [sp]
    mov r0, r5
    mov r1, r8
    mov r2, r9
    b L_82EC
    L_8104:
    ldrsb r0, [r7, #0xc]
    bl _Z7GetUniti
    mov r10, #1
    mov r6, #0
    mov r11, #0x1e
    mov r1, r0
    stmia sp, {r6, r10}
    mov r0, r5
    mov r2, r11
    mov r3, r10
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
    ldrsb r0, [r8, #0x20]
    bl _Z7GetUniti
    mov r1, r0
    mov r0, r5
    mov r2, r11
    mov r3, r10
    stmia sp, {r6, r10}
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
    sub r1, r11, #0x50
    mov r0, r5
    bl _ZN9CUtilGame18addShootChainBonusEs
    mov r0, r5
    mov r1, r10
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    mov r0, r5
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldrsb r1, [r8, #0x20]
    mov r6, r0
    mov r11, #4
    strb r1, [r6, #7]
    ldrsb r3, [r7, #0xc]
    mov r2, #3
    mov r1, #0x28
    strb r3, [r6, #4]
    strb r11, [r6, #0xd]
    strb r2, [r6, #0xa]
    ldrb r2, [r6, #0x12]
    orr r2, r2, #9
    strb r2, [r6, #0x12]
    strh r10, [r6]
    ldr r2, [sp, #0x10]
    strh r2, [r6, #2]
    strb r10, [r6, #0x10]
    strb r10, [r6, #0x11]
    bl _Z23SetEncountAttackerPowerPvi
    mov r0, r6
    mov r1, #0x32
    bl _Z23SetEncountDefenderPowerPvi
    strb r11, [r6, #0x15]
    b L_82F0
    L_81D0:
    ldrsb r0, [r7, #0xc]
    bl _Z7GetUniti
    mov r10, #0
    mov r6, #1
    str r10, [sp]
    mov r1, r0
    str r6, [sp, #4]
    mov r0, r5
    mov r2, #0x1e
    mov r3, r6
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
    str r10, [sp]
    str r10, [sp, #4]
    ldrsb r1, [r8, #0x20]
    mov r3, r6
    mov r2, r10
    mov r0, r5
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #1
    moveq r0, #0x4000
    streq r0, [sp, #0x1c]
    beq L_823C
    cmp r0, #0
    moveq r0, #0xc000
    streq r0, [sp, #0x1c]
    L_823C:
    ldr r2, [sp, #0x1c]
    mov r0, r5
    mov r1, r9
    bl _ZN9CUtilGame18setUnitAngleAndDirEP4Unitt
    mov r0, r5
    mov r1, r9
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
    mov r10, #1
    mov r0, r5
    mov r1, r10
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    mov r0, r5
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldrsb r1, [r8, #0x20]
    mov r6, r0
    mov r3, #4
    strb r1, [r6, #7]
    ldrsb r7, [r7, #0xc]
    mov r2, #3
    mov r1, #0x28
    strb r7, [r6, #4]
    strb r3, [r6, #0xd]
    strb r2, [r6, #0xa]
    ldrb r2, [r6, #0x12]
    orr r2, r2, #9
    strb r2, [r6, #0x12]
    strh r10, [r6]
    ldr r2, [sp, #0x10]
    strh r2, [r6, #2]
    strb r10, [r6, #0x10]
    strb r10, [r6, #0x11]
    bl _Z23SetEncountAttackerPowerPvi
    mov r0, r6
    mov r1, #0x32
    bl _Z23SetEncountDefenderPowerPvi
    mov r0, #2
    strb r0, [r6, #0x15]
    b L_82F0
    L_82D4:
    mov r6, #3
    mov r0, r5
    mov r1, r8
    mov r2, r9
    mov r3, r11
    str r6, [sp]
    L_82EC:
    bl _ZN9CUtilGame20launchDeflectedShootEP15AntiShootRecordP4UnitPK12SCommandInfoi
    L_82F0:
    ldrb r1, [r8, #0x29]
    cmp r4, #2
    mov r10, #4
    mov r0, r1, lsl #0x1c
    mov r0, r0, lsr #0x1c
    orr r0, r0, #4
    and r0, r0, #0xff
    bic r1, r1, #0xf
    and r0, r0, #0xf
    orr r0, r1, r0
    strb r0, [r8, #0x29]
    beq L_8328
    cmp r4, #5
    bne L_8418
    L_8328:
    mov r0, r5
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xd]
    bl _Z7GetUniti
    movs r7, r0
    beq L_8418
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #1
    bne L_8418
    mov r3, #1
    add r6, sp, #0x2c
    mov r0, r5
    mov r1, r7
    mov r2, r9
    stmia sp, {r3, r6, r10}
    bl _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii
    mov r10, r0
    mov r0, #0x64
    bl _ZN6Random5RandAEm
    mov r11, r0
    mov r0, r5
    mov r1, r7
    mov r2, r10
    bl _ZN9CUtilGame18calcCpuCommandRateEP4Uniti
    ldr r1, [r7, #0x88]
    ldrh r1, [r1, #0x32]
    cmp r1, #0
    beq L_83C4
    mov r2, #0
    b L_83B8
    L_83A0:
    ldr r1, [r7, #0x88]
    ldr r0, [r6, r2, lsl #2]
    ldrh r1, [r1, #0x32]
    add r2, r2, #1
    cmp r0, r1
    streq r0, [sp, #0x18]
    L_83B8:
    cmp r2, r10
    blt L_83A0
    b L_8408
    L_83C4:
    cmp r10, #0
    ble L_83E8
    cmp r11, r0
    bhs L_83E8
    mov r0, r11
    mov r1, r10
    bl _u32_div_f
    ldr r0, [r6, r1, lsl #2]
    b L_8404
    L_83E8:
    mov r0, #2
    bl _ZN6Random5RandAEm
    mov r2, r0
    ldr r0, =gLogicThink
    mov r1, r7
    mov r3, #0
    bl _ZN11CLogicThink19selectKeeperBaseCmdEP4Unitii
    L_8404:
    str r0, [sp, #0x18]
    L_8408:
    mov r0, r5
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldr r1, [sp, #0x18]
    strh r1, [r0, #0xa]
    L_8418:
    mov r0, r5
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne L_845C
    mov r1, #1
    mov r0, r5
    mov r2, r1
    bl _ZN9CUtilGame19setCommandPauseFlagEii
    mov r0, r5
    mov r2, r9
    add r3, r8, #0x22
    mov r1, #0x1e
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPK15SCommandCostArg
    ldrsh r2, [r8, #0x26]
    mov r0, r5
    mov r1, r9
    bl _ZN9CUtilGame21consumeCommandStaminaEP4Unit15SCommandCostArg
    L_845C:
    mov r0, r4
    add sp, sp, #0x3c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
void CUtilGame::selectCpuKeeperCommand(int teamIdx, int *outCmd)
{
    int cmds[4];
    Unit *gk;
    Unit *ballUnit;
    int cmdCount;
    u32 roll = Random::RandB(100);
    ballUnit = GetUnit(gBall.ownerUnitIdx);
    if (ballUnit == NULL) {
        ballUnit = GetUnit(gBall.lastOwnerUnitIdx);
    }
    if (GetUnitTeamIdx(ballUnit) == teamIdx) {
        return;
    }
    gk = findTeamGoalkeeper(teamIdx);
    cmdCount = collectAvailableCommands(gk, ballUnit, 1, TRUE, cmds, 4);
    int rate = calcCpuCommandRate(gk, cmdCount);
    if (gk->thinkState->forcedCmdId != 0) {
        for (int i = 0; i < cmdCount; i++) {
            int forced = gk->thinkState->forcedCmdId;
            if (forced == cmds[i]) {
                *outCmd = cmds[i];
                return;
            }
        }
    }
    if (cmdCount > 0 && roll < (u32)rate) {
        *outCmd = cmds[roll % (u32)cmdCount];
        return;
    }
    if (gk == NULL) {
        *outCmd = 0x1E;
        return;
    }
    *outCmd = gLogicThink.selectKeeperBaseCmd(gk, Random::RandB(2), 0);
}
#pragma opt_common_subs reset
#pragma optimization_level reset
#else
asm void CUtilGame::selectCpuKeeperCommand(int teamIdx, int *outCmd)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x1c
    mov r9, r0
    mov r0, #0x64
    mov r5, r1
    mov r8, r2
    bl _ZN6Random5RandBEm
    ldr r4, =gBall
    mov r7, r0
    ldr r0, [r4, #0x48]
    bl _Z7GetUniti
    movs r6, r0
    bne L_84BC
    ldr r0, [r4, #0x4c]
    bl _Z7GetUniti
    mov r6, r0
    L_84BC:
    mov r0, r6
    bl _Z14GetUnitTeamIdxP4Unit
    cmp r5, r0
    addeq sp, sp, #0x1c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    mov r0, r9
    mov r1, r5
    bl _ZN9CUtilGame18findTeamGoalkeeperEi
    mov r5, r0
    mov r2, r6
    mov r3, #1
    add r4, sp, #0xc
    stmia sp, {r3, r4}
    mov r6, #4
    mov r0, r9
    mov r1, r5
    str r6, [sp, #8]
    bl _ZN9CUtilGame24collectAvailableCommandsEP4UnitS1_iiPii
    mov r6, r0
    mov r0, r9
    mov r1, r5
    mov r2, r6
    bl _ZN9CUtilGame18calcCpuCommandRateEP4Uniti
    ldr r1, [r5, #0x88]
    ldrh r1, [r1, #0x32]
    cmp r1, #0
    beq L_8558
    mov r3, #0
    b L_8550
    L_8530:
    ldr r2, [r5, #0x88]
    ldr r1, [r4, r3, lsl #2]
    ldrh r2, [r2, #0x32]
    cmp r1, r2
    addeq sp, sp, #0x1c
    streq r1, [r8]
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    add r3, r3, #1
    L_8550:
    cmp r3, r6
    blt L_8530
    L_8558:
    cmp r6, #0
    ble L_8588
    cmp r7, r0
    bhs L_8588
    mov r0, r7
    mov r1, r6
    bl _u32_div_f
    add r0, sp, #0xc
    ldr r0, [r0, r1, lsl #2]
    add sp, sp, #0x1c
    str r0, [r8]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    L_8588:
    cmp r5, #0
    moveq r0, #0x1e
    addeq sp, sp, #0x1c
    streq r0, [r8]
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    mov r0, #2
    bl _ZN6Random5RandBEm
    mov r2, r0
    ldr r0, =gLogicThink
    mov r1, r5
    mov r3, #0
    bl _ZN11CLogicThink19selectKeeperBaseCmdEP4Unitii
    str r0, [r8]
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

int CUtilGame::applyKeeperCommand(u16 keeperCmd)
{
    ShootRecord *rec = getCurrentShootRecord();
    Unit *keeper = GetUnit(rec->keeperIdx);
    if (isEventPlaying()) {
        return 0;
    }
    rec->keeperCmd = (s16)keeperCmd;
    setCommandPauseFlag(TRUE, TRUE);
    if (keeper != NULL) {
        consumeUnitStamina(0x1E, keeper, (const SCommandCostArg *)&rec->keeperCmd);
    }
    return 0;
}

BOOL ShootRecord::isSpecialShoot502(void)
{
    return shooterCmd == 0x1F6;
}

BOOL ShootRecord::isFirstShootStep(void)
{
    return chainStep == 0;
}

#ifdef NONMATCHING
int ShootRecord::getShooterPower(void)
{
    return (((powerHiBits & 0x0C) >> 2) << 8) | shooterPowerLo;
}
#else
asm int ShootRecord::getShooterPower(void)
{
    ldrb r1, [r0, #0x17]
    ldrb r0, [r0, #0x15]
    and r1, r1, #0xc
    mov r1, r1, asr #2
    orr r0, r0, r1, lsl #8
    bx lr
}
#endif

#ifdef NONMATCHING
int ShootRecord::getKeeperPower(void)
{
    return ((powerHiBits & 0x03) << 8) | keeperPowerLo;
}
#else
asm int ShootRecord::getKeeperPower(void)
{
    ldrb r1, [r0, #0x17]
    ldrb r0, [r0, #0x16]
    mov r1, r1, lsl #0x1e
    orr r0, r0, r1, lsr #22
    bx lr
}
#endif

#ifdef NONMATCHING
void ShootRecord::setShooterPower(int power)
{
    if (power < 1) {
        power = 1;
    }
    if (power > 999) {
        power = 999;
    }
    powerHiBits = (((power & 0x300) >> 8) << 2) | (powerHiBits & 0xF3);
    shooterPowerLo = (u8)power;
}
#else
asm void ShootRecord::setShooterPower(int power)
{
    ldr r2, =0x000003E7
    cmp r1, #1
    movlt r1, #1
    cmp r1, r2
    movgt r1, r2
    ldrb r2, [r0, #0x17]
    and r3, r1, #0x300
    mov r3, r3, asr #8
    and r2, r2, #0xf3
    orr r2, r2, r3, lsl #2
    strb r2, [r0, #0x17]
    strb r1, [r0, #0x15]
    bx lr
}
#endif

#ifdef NONMATCHING
void ShootRecord::setKeeperPower(int power)
{
    if (power < 1) {
        power = 1;
    }
    if (power > 999) {
        power = 999;
    }
    keeperPowerLo = (u8)power;
    powerHiBits = ((power & 0x300) >> 8) | (powerHiBits & 0xFC);
}
#else
asm void ShootRecord::setKeeperPower(int power)
{
    ldr r2, =0x000003E7
    cmp r1, #1
    movlt r1, #1
    cmp r1, r2
    movgt r1, r2
    ldrb r2, [r0, #0x17]
    and r3, r1, #0x300
    strb r1, [r0, #0x16]
    and r1, r2, #0xfc
    orr r1, r1, r3, asr #8
    strb r1, [r0, #0x17]
    bx lr
}
#endif

#ifdef NONMATCHING
#pragma opt_propagation off
void CUtilGame::launchDeflectedShoot(AntiShootRecord *rec, Unit *unit, const SCommandInfo *cmdInfo, int deflectType)
{
    if (rec == NULL || unit == NULL || cmdInfo == NULL) {
        return;
    }
    fx32 dx;
    fx32 dy;
    u16 minAngle;
    u16 maxAngle;
    if (deflectType == 2) {
        maxAngle = (u16)gConfig.getParam(sMatchSbsGosaAngleMax);
        minAngle = (u16)gConfig.getParam(sMatchSbsGosaAngleMin);
    } else if (deflectType == 3) {
        maxAngle = (u16)gConfig.getParam(sMatchScGosaAngleMax);
        minAngle = (u16)gConfig.getParam(sMatchScGosaAngleMin);
    } else {
        return;
    }

    assignBallToUnit(rec->shooterIdx, 0, 1, 0, 0);
    gBall.pos.x = unit->fieldPresence->pos.x;
    gBall.pos.y = unit->fieldPresence->pos.y;
    gBall.pos.z = 0;
    gBall.flightHeight = 0;
    setMatchPlayState(0);

    int oppSide = GetOpponentPitchSide(unit);
    const fx32 *goalBounds = GetTeamGoalBounds(oppSide);
    fx32 goalCenterX = (goalBounds[0] + goalBounds[2]) >> 1;
    fx32 goalY = (oppSide == 1) ? goalBounds[1] : goalBounds[3];
    dx = goalCenterX - gBall.pos.x;
    dy = goalY - gBall.pos.y;

    u16 passStat = (u16)(unit->getPass() & 0xFFFF);
    if (passStat > 100) {
        passStat = 100;
    }
    int spread = (u16)(maxAngle - (u16)((passStat * (maxAngle - minAngle)) / 100));
    int halfSpread = spread / 2;
    int sign = -1;
    u16 angleIdx = (u16)((u32)((halfSpread * sign + (int)Random::RandA((u32)(spread + 1))) * 0x10000) / 360);
    fx32 sinVal = FX_SinIdx(angleIdx);
    fx32 cosVal = FX_CosIdx(angleIdx);
    fx32 baseY;
    fx32 baseX;
    fx32 rotX = FX_Mul(dx, cosVal) - FX_Mul(dy, sinVal);
    fx32 rotY = FX_Mul(dx, sinVal) + FX_Mul(dy, cosVal);
    baseX = gBall.pos.x;
    baseY = gBall.pos.y;

    int shootType = 4;
    BOOL isLongShoot = FALSE;
    if (cmdInfo->category == 7) {
        isLongShoot = (cmdInfo->chainFlags & 1) ? TRUE : FALSE;
    }
    if (isLongShoot == TRUE) {
        setTeamShootChainState(unit->getTeamIdx(), 2);
        shootType = 5;
    }

    launchShootBall(baseX + rotX, baseY + rotY, shootType, getBallZoneIdx(), 0, 0, 0);

    s16 skillId = rec->shooterSkill;
    s8 shooterIdx = rec->shooterIdx;
    if (gGameData.isWirelessMatch == 1 && gWirelessUtil.isHost == 0) {
        gBall.groundFlag = getEventPacketData(0)[0x25];
        gBall.bounceFlag = getEventPacketData(0)[0x26];
    }
    finalizeAntiShootRecord(0);
    ShootRecord *shootRec = getCurrentShootRecord();
    shootRec->shooterIdx = shooterIdx;
    shootRec->shooterCmd = skillId;
    shootRec->setShooterPower(50);
    shootRec->setKeeperPower(40);
}
#pragma opt_propagation reset
#else
asm void CUtilGame::launchDeflectedShoot(AntiShootRecord *rec, Unit *unit, const SCommandInfo *cmdInfo, int deflectType)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    mov r8, r2
    movs r9, r1
    mov r7, r3
    cmpne r8, #0
    cmpne r7, #0
    mov r10, r0
    addeq sp, sp, #0x14
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp, #0x38]
    cmp r0, #2
    bne L_8750
    ldr r4, =gConfig
    ldr r1, =sMatchSbsGosaAngleMax
    mov r0, r4
    bl _ZN7CConfig8getParamEPKc
    mov r2, r0, lsl #0x10
    ldr r1, =sMatchSbsGosaAngleMin
    b L_8774
    L_8750:
    cmp r0, #3
    addne sp, sp, #0x14
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r4, =gConfig
    ldr r1, =sMatchScGosaAngleMax
    mov r0, r4
    bl _ZN7CConfig8getParamEPKc
    ldr r1, =sMatchScGosaAngleMin
    mov r2, r0, lsl #0x10
    L_8774:
    mov r0, r4
    mov r6, r2, lsr #0x10
    bl _ZN7CConfig8getParamEPKc
    mov r0, r0, lsl #0x10
    mov r11, r0, lsr #0x10
    mov r4, #0
    str r4, [sp]
    str r4, [sp, #4]
    ldrsb r1, [r9, #0x20]
    mov r0, r10
    mov r2, r4
    mov r3, #1
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    ldr r3, [r8, #0x84]
    ldr r2, =gBall
    ldr r1, [r3]
    mov r0, r10
    str r1, [r2]
    ldr r3, [r3, #4]
    mov r1, r4
    stmib r2, {r3, r4}
    str r4, [r2, #0x30]
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r8
    bl _Z20GetOpponentPitchSideP4Unit
    mov r4, r0
    bl _Z17GetTeamGoalBoundsi
    cmp r4, #1
    ldreq r5, [r0, #4]
    ldr r2, [r0]
    ldr r1, [r0, #8]
    ldrne r5, [r0, #0xc]
    add r3, r2, r1
    ldr r1, =gBall
    mov r0, r8
    ldr r2, [r1]
    ldr r1, [r1, #4]
    rsb r4, r2, r3, asr #1
    sub r5, r5, r1
    bl _ZN4Unit7getPassEv
    mov r0, r0, lsl #0x10
    mov r2, r0, lsr #0x10
    cmp r2, #0x64
    movhi r2, #0x64
    sub r0, r6, r11
    mul r1, r2, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    mov r0, r3, lsl #0x10
    sub r0, r6, r0, lsr #16
    mov r0, r0, lsl #0x10
    mov r1, r0, lsr #0x10
    add r0, r1, r1, lsr #31
    mov r11, r0, asr #1
    add r0, r1, #1
    mvn r6, #0
    bl _ZN6Random5RandAEm
    mla r1, r11, r6, r0
    ldr r0, =0x6C16C16D
    mov r2, r1, lsl #0x10
    umull r0, r3, r2, r0
    rsb r0, r3, r1, lsl #16
    add r3, r3, r0, lsr #1
    mov r0, r3, lsl #8
    mov r0, r0, lsr #0x10
    mov r0, r0, asr #4
    mov r2, r0, lsl #1
    add r0, r2, #1
    ldr r1, =FX_SinCosTable_
    mov r2, r2, lsl #1
    mov r0, r0, lsl #1
    ldrsh r12, [r1, r2]
    ldrsh r0, [r1, r0]
    ldr lr, =gBall
    smull r1, r6, r5, r12
    smull r3, r2, r4, r0
    adds r11, r1, #0x800
    smull r1, r0, r5, r0
    smull r12, r5, r4, r12
    adc r4, r6, #0
    adds r3, r3, #0x800
    mov r6, r11, lsr #0xc
    adc r2, r2, #0
    mov r3, r3, lsr #0xc
    orr r6, r6, r4, lsl #20
    orr r3, r3, r2, lsl #20
    sub r2, r3, r6
    adds r1, r1, #0x800
    str r2, [sp, #0x10]
    adc r0, r0, #0
    mov r2, r1, lsr #0xc
    adds r1, r12, #0x800
    orr r2, r2, r0, lsl #20
    adc r0, r5, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    ldrb r0, [r7]
    add r5, r1, r2
    mov r1, #0
    cmp r0, #7
    ldmia lr, {r4, r11}
    mov r6, #4
    bne L_8924
    ldrb r0, [r7, #0x13]
    tst r0, #1
    movne r1, #1
    L_8924:
    cmp r1, #1
    bne L_8948
    mov r0, r8
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    mov r2, #2
    bl _ZN9CUtilGame22setTeamShootChainStateEii
    mov r6, #5
    L_8948:
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    str r0, [sp]
    mov r7, #0
    ldr r1, [sp, #0x10]
    str r7, [sp, #4]
    str r7, [sp, #8]
    mov r0, r10
    mov r3, r6
    add r1, r4, r1
    add r2, r11, r5
    str r7, [sp, #0xc]
    bl _ZN9CUtilGame15launchShootBallElliiiii
    ldr r0, =gGameData
    ldrsh r4, [r9, #0x22]
    ldrb r0, [r0, #0x1a]
    ldrsb r5, [r9, #0x20]
    cmp r0, #1
    ldreq r0, =gWirelessUtil
    ldreqb r0, [r0, #0x64]
    cmpeq r0, #0
    bne L_89CC
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r2, [r0, #0x25]
    ldr r6, =gBall
    mov r0, r10
    mov r1, r7
    strb r2, [r6, #0x58]
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r0, [r0, #0x26]
    strb r0, [r6, #0x59]
    L_89CC:
    mov r0, r10
    mov r1, #0
    bl _ZN9CUtilGame23finalizeAntiShootRecordEi
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r6, r0
    strb r5, [r6, #0xc]
    mov r1, #0x32
    strh r4, [r6, #8]
    bl _ZN11ShootRecord15setShooterPowerEi
    mov r0, r6
    mov r1, #0x28
    bl _ZN11ShootRecord14setKeeperPowerEi
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
