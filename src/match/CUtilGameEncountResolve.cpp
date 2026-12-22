// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "Random.hpp"
#include "audioplayer.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN13EncountRecord17matchesResultSideEi(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame25triggerShootChainCutsceneEiiiii(void);
void _ZN6Random5RandBEm(void);
void _ZN9CUtilGame21rollDummyEncountCheckEP12SCommandInfo(void);
void _Z10IsSameTeamii(void);
void _Z21IsUnitOnHomeSideByIdxi(void);
void _ZN11AudioPlayer10playEffectEi(void);
void _ZN4Unit13setFieldStateEht(void);
void _ZN9CUtilGame18setUnitActionStateEP4Unitiiii(void);
void _ZN9CUtilGame19releaseBallFromUnitEP4Uniti(void);
void _ZN4Unit14clearWaypointsEv(void);
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv(void);
void _ZN9CUtilGame21isTargetToRightOfUnitEP4Unitll(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN6Random5RandAEm(void);
void _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit(void);
void _ZN9CUtilGame16assignBallToUnitEiiiii(void);
void _ZN9CUtilGame31launchLooseBallOnEncountDeflectEP4UnitP13EncountRecord(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit(void);
void _ZN4Unit16addSpCmdUseCountEthPh(void);
}
#endif

void CUtilGame::applyEncountCommandCosts(EncountRecord *rec)
{
    Unit *attacker;
    Unit *defender;
    SCommandInfo *atkCmd;
    SCommandInfo *defCmd;
    STeamMatchStats *atkStats = NULL;
    STeamMatchStats *defStats = NULL;
    if (isEventPlaying()) {
        return;
    }
    attacker = GetUnit(rec->attackerIds[0]);
    defender = GetUnit(rec->defenderIds[0]);
    atkCmd = gLogicThink.getCommandInfo(rec->attackerCmd);
    defCmd = gLogicThink.getCommandInfo(rec->defenderCmd);
    if (attacker != NULL) {
        atkStats = gLogicThink.getTeamMatchStats(GetUnitTeamIdx(attacker));
    }
    if (defender != NULL) {
        defStats = gLogicThink.getTeamMatchStats(GetUnitTeamIdx(defender));
    }
    if (rec->matchesResultSide(1)) {
        if (attacker != NULL && !attacker->isExemptFromTpCost() && gLogicThink.consumeTpFlag != 0) {
            int tp = attacker->getCurrentTp();
            int cost = (atkCmd->calcEffectiveTpCost(attacker) * 100) / 100;
            attacker->setCurrentTp((s16)(tp - cost));
        }
        if (atkCmd != NULL && atkCmd->category == 5 && atkStats != NULL) {
            atkStats->attackCommandCount++;
        }
    } else if (rec->matchesResultSide(2)) {
        if (defender != NULL && !defender->isExemptFromTpCost() && gLogicThink.consumeTpFlag != 0) {
            int tp = defender->getCurrentTp();
            int cost = (defCmd->calcEffectiveTpCost(defender) * 100) / 100;
            defender->setCurrentTp((s16)(tp - cost));
        }
        if (defCmd != NULL && defCmd->category == 6 && defStats != NULL) {
            defStats->defenseCommandCount++;
        }
    }
}

#ifdef NONMATCHING
void CUtilGame::resolveEncountBattle(BOOL isSpecialCutscene)
{
    EncountRecord *rec = getCurrentEncountRecord();
    BOOL foulTriggered = FALSE;
    BOOL isLooseBall = foulTriggered;
    int atkIdx = rec->attackerIds[0];
    int defIdx = rec->defenderIds[0];
    int loserIdx;
    Unit *winnerUnit;
    Unit *loserUnit;
    SCommandInfo *winCmdInfo;
    int winCmdId;

    if (rec->matchesResultSide(1)) {
        loserIdx = defIdx;
        winnerUnit = GetUnit(atkIdx);
        loserUnit = GetUnit(defIdx);
        winCmdInfo = gLogicThink.getCommandInfo(rec->attackerCmd);
        winCmdId = rec->attackerCmd;
    } else if (rec->matchesResultSide(2)) {
        loserIdx = atkIdx;
        winnerUnit = GetUnit(defIdx);
        loserUnit = GetUnit(atkIdx);
        winCmdInfo = gLogicThink.getCommandInfo(rec->defenderCmd);
        winCmdId = rec->defenderCmd;
    } else {
        rec->encountFlags |= 0x80;
        setMatchPlayState(0);
        if (!isEventPlaying()) {
            encountResolvedFlag = 1;
        }
        return;
    }

    if (!gGameData.isWirelessMatch || gWirelessUtil.isHost) {
        int foulType = 0;
        if (rec->encountFlags & 0x40) {
            foulType = 3;
        } else if (rec->encountFlags & 0x20) {
            foulType = 2;
        }
        if (foulType != 0) {
            foulTriggered = triggerShootChainCutscene(defIdx, atkIdx, 2, 1, foulType);
        }
    }

    if (!gGameData.isWirelessMatch || (gWirelessUtil.isHost && winCmdInfo->stCost != 0)) {
        u8 roll = (u8)Random::RandB(100);
        u8 foulRate = winCmdInfo->stCost;
        if (loserUnit->skillsFlags & 0x40) {
            SCommandInfo *skillInfo = gLogicThink.getCommandInfo(0x39);
            foulRate = (u8)(winCmdInfo->stCost + skillInfo->skillBonus);
        }
        if (foulRate > roll) {
            BOOL check = rollDummyEncountCheck(winCmdInfo);
            foulTriggered = triggerShootChainCutscene(winnerUnit->companionIdx, loserUnit->companionIdx, 2, check, 2);
        }
    }

    for (int i = 0; i < 6; i++) {
        int unitIdx;
        if (i < 3) {
            if (i >= rec->attackerFlag) {
                continue;
            }
            unitIdx = rec->attackerIds[i];
        } else {
            int subIdx = i - 3;
            if (subIdx >= rec->defenderFlag) {
                continue;
            }
            unitIdx = rec->defenderIds[subIdx];
        }
        Unit *unit = GetUnit(unitIdx);
        if (IsSameTeam(loserIdx, unitIdx)) {
            if (unitIdx == defIdx && !isSpecialCutscene) {
                if (IsUnitOnHomeSideByIdx(defIdx)) {
                    gAudioPlayer.playEffect(0x20);
                } else {
                    gAudioPlayer.playEffect(0x1F);
                }
                unit->setFieldState(3, 60);
            } else {
                unit->setFieldState(0, 0);
            }
            setUnitActionState(unit, 90, 1, 0, 1);
            releaseBallFromUnit(unit, 0);
            unit->clearWaypoints();
            u16 pushAngle = FX_Atan2Idx(
                unit->fieldPresence->pos.y - winnerUnit->fieldPresence->pos.y,
                unit->fieldPresence->pos.x - winnerUnit->fieldPresence->pos.x);
            unit->fieldPresence->pos.x += FX_Mul(FX_CosIdx(pushAngle), FX32_CONST(10.0));
            unit->fieldPresence->pos.y += FX_Mul(FX_SinIdx(pushAngle), FX32_CONST(10.0));
        } else {
            unit->setFieldState(0, 0);
            setUnitActionState(unit, 0, 0, 0, 1);
        }
        consumeUnitStamina(0x1C, unit, NULL);
    }

    if (isTargetToRightOfUnit(winnerUnit, loserUnit->fieldPresence->pos.x, loserUnit->fieldPresence->pos.y)) {
        g3DFieldSprite->setUnitMotion(winnerUnit, 2, winnerUnit->fieldPresence->direction, false);
    } else {
        g3DFieldSprite->setUnitMotion(winnerUnit, 3, winnerUnit->fieldPresence->direction, false);
    }

    if (winnerUnit != NULL && !foulTriggered) {
        if (Random::RandA(100) < winCmdInfo->deflectRate) {
            if (!isUnitInPenaltyArea(winnerUnit)) {
                isLooseBall = TRUE;
            }
        }
    }

    if (rec->matchesResultSide(2)) {
        assignBallToUnit(defIdx, 1, 1, 0, isLooseBall);
    }

    if (isLooseBall) {
        launchLooseBallOnEncountDeflect(winnerUnit, rec);
    }

    if (winnerUnit != NULL && !foulTriggered) {
        teamEncountWins[winnerUnit->getTeamIdx()]++;
    }

    if (isSpecialCutscene && !foulTriggered) {
        onSpecialCommandResolved(2, winnerUnit);
    }

    if (!foulTriggered) {
        u8 evolvedSlot;
        winnerUnit->addSpCmdUseCount((u16)winCmdId, 1, &evolvedSlot);
    }

    rec->encountFlags |= 0x80;
    setMatchPlayState(0);
    if (!isEventPlaying()) {
        encountResolvedFlag = 1;
    }
}
#else
asm void CUtilGame::resolveEncountBattle(BOOL isSpecialCutscene)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    mov r8, r0
    str r1, [sp, #8]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    mov r1, #0
    str r1, [sp, #0x14]
    ldr r2, [sp, #0x14]
    mov r4, #1
    mov r5, r0
    str r2, [sp, #0x10]
    mov r1, r4
    ldrsb r7, [r5, #4]
    ldrsb r6, [r5, #7]
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    beq check_side2
    mov r0, r7
    str r6, [sp, #0x20]
    bl _Z7GetUniti
    mov r11, r0
    mov r0, r6
    bl _Z7GetUniti
    str r0, [sp, #0x1c]
    ldrsh r1, [r5]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    str r0, [sp, #0x18]
    ldrsh r0, [r5]
store_cmd:
    str r0, [sp, #0xc]
    b check_foul_flags
check_side2:
    mov r0, r5
    mov r1, #2
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    beq finish_draw
    mov r0, r6
    str r7, [sp, #0x20]
    bl _Z7GetUniti
    mov r11, r0
    mov r0, r7
    bl _Z7GetUniti
    str r0, [sp, #0x1c]
    ldrsh r1, [r5, #2]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    str r0, [sp, #0x18]
    ldrsh r0, [r5, #2]
    b store_cmd
finish_draw:
    ldrb r2, [r5, #0x12]
    ldr r1, [sp, #0x14]
    mov r0, r8
    orr r2, r2, #0x80
    strb r2, [r5, #0x12]
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r8
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    add sp, sp, #0x2c
    streqb r4, [r8, #0x329]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
check_foul_flags:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq check_flags_body
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq check_foul_roll
check_flags_body:
    ldrb r0, [r5, #0x12]
    mov r2, #0
    tst r0, #0x40
    movne r2, #3
    bne do_foul_flag
    tst r0, #0x20
    movne r2, #2
do_foul_flag:
    cmp r2, #0
    beq check_foul_roll
    mov r0, #1
    str r0, [sp]
    str r2, [sp, #4]
    mov r0, r8
    mov r1, r6
    mov r2, r7
    mov r3, #2
    bl _ZN9CUtilGame25triggerShootChainCutsceneEiiiii
    str r0, [sp, #0x14]
check_foul_roll:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq do_foul_roll
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    ldrne r0, [sp, #0x18]
    ldrneb r0, [r0, #1]
    cmpne r0, #0
    beq unit_loop_init
do_foul_roll:
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    ldr r1, [sp, #0x1c]
    and r4, r0, #0xff
    ldr r1, [r1, #0x90]
    ldr r0, [sp, #0x18]
    tst r1, #0x40
    ldrb r0, [r0, #1]
    beq cmp_foul_roll
    ldr r0, =gLogicThink
    mov r1, #0x39
    bl _ZN11CLogicThink14getCommandInfoEi
    ldr r1, [sp, #0x18]
    ldrb r0, [r0, #6]
    ldrb r1, [r1, #1]
    add r0, r1, r0
    and r0, r0, #0xff
cmp_foul_roll:
    cmp r0, r4
    bls unit_loop_init
    ldr r1, [sp, #0x18]
    mov r0, r8
    bl _ZN9CUtilGame21rollDummyEncountCheckEP12SCommandInfo
    str r0, [sp]
    mov r3, #2
    str r3, [sp, #4]
    ldr r2, [sp, #0x1c]
    ldrsh r1, [r11, #0x94]
    ldrsh r2, [r2, #0x94]
    mov r0, r8
    bl _ZN9CUtilGame25triggerShootChainCutsceneEiiiii
    str r0, [sp, #0x14]
unit_loop_init:
    mov r7, #0
    b unit_loop_cond
unit_loop_body:
    cmp r7, #3
    bge load_def_id
    ldrb r0, [r5, #0x10]
    cmp r7, r0
    bge unit_loop_next
    add r0, r5, r7
    ldrsb r9, [r0, #4]
    b got_unit_id
load_def_id:
    sub r1, r7, #3
    ldrb r0, [r5, #0x11]
    cmp r1, r0
    bge unit_loop_next
    add r0, r5, r1
    ldrsb r9, [r0, #7]
got_unit_id:
    mov r0, r9
    bl _Z7GetUniti
    mov r4, r0
    ldr r0, [sp, #0x20]
    mov r1, r9
    bl _Z10IsSameTeamii
    cmp r0, #0
    beq winner_team_unit
    cmp r9, r6
    ldreq r0, [sp, #8]
    cmpeq r0, #0
    bne loser_no_sfx
    mov r0, r6
    bl _Z21IsUnitOnHomeSideByIdxi
    cmp r0, #0
    beq away_sfx
    ldr r0, =gAudioPlayer
    mov r1, #0x20
    b play_sfx
away_sfx:
    ldr r0, =gAudioPlayer
    mov r1, #0x1f
play_sfx:
    bl _ZN11AudioPlayer10playEffectEi
    mov r0, r4
    mov r1, #3
    mov r2, #0x3c
    b set_loser_state
loser_no_sfx:
    mov r1, #0
    mov r0, r4
    mov r2, r1
set_loser_state:
    bl _ZN4Unit13setFieldStateEht
    mov r0, #0
    str r0, [sp]
    mov r0, #1
    str r0, [sp, #4]
    mov r0, r8
    mov r1, r4
    mov r2, #0x5a
    mov r3, #1
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
    mov r0, r8
    mov r1, r4
    mov r2, #0
    bl _ZN9CUtilGame19releaseBallFromUnitEP4Uniti
    mov r0, r4
    bl _ZN4Unit14clearWaypointsEv
    ldr r1, [r11, #0x84]
    ldr r0, [r4, #0x84]
    ldr r3, [r1]
    ldr r2, [r1, #4]
    ldr r1, [r0]
    ldr r0, [r0, #4]
    sub r1, r1, r3
    sub r0, r0, r2
    bl FX_Atan2Idx
    mov r0, r0, asr #4
    mov r1, r0, lsl #1
    add r0, r1, #1
    mov r2, r0, lsl #1
    ldr r0, =FX_SinCosTable_
    mov r1, r1, lsl #1
    ldrsh r10, [r0, r2]
    ldrsh r1, [r0, r1]
    ldr r3, [r4, #0x84]
    mov r12, r10, asr #0x1f
    mov r0, r1, asr #0x1f
    str r0, [sp, #0x24]
    mov r0, #0xa000
    umull r9, lr, r10, r0
    mov r0, #0xa000
    adds r9, r9, #0x800
    mla lr, r12, r0, lr
    ldr r2, [r3]
    adc r0, lr, #0
    mov r9, r9, lsr #0xc
    orr r9, r9, r0, lsl #20
    add r0, r2, r9
    str r0, [r3]
    mov r2, #0xa000
    umull r9, r3, r1, r2
    ldr r1, [sp, #0x24]
    mov r2, #0xa000
    mla r3, r1, r2, r3
    adds r2, r9, #0x800
    ldr r0, [r4, #0x84]
    adc r1, r3, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    ldr r1, [r0, #4]
    add r1, r1, r2
    str r1, [r0, #4]
    b consume_stamina
winner_team_unit:
    mov r1, #0
    mov r0, r4
    mov r2, r1
    bl _ZN4Unit13setFieldStateEht
    mov r0, #0
    str r0, [sp]
    mov r0, #1
    mov r2, #0
    str r0, [sp, #4]
    mov r0, r8
    mov r1, r4
    mov r3, r2
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
consume_stamina:
    mov r2, r4
    mov r0, r8
    mov r1, #0x1c
    mov r3, #0
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv
unit_loop_next:
    add r7, r7, #1
unit_loop_cond:
    cmp r7, #6
    blt unit_loop_body
    ldr r0, [sp, #0x1c]
    ldr r1, [r0, #0x84]
    mov r0, r8
    ldmia r1, {r2, r3}
    mov r1, r11
    bl _ZN9CUtilGame21isTargetToRightOfUnitEP4Unitll
    cmp r0, #0
    ldr r0, [r11, #0x84]
    mov r2, #0
    ldrb r3, [r0, #0x1a]
    beq motion_left
    ldr r0, =g3DFieldSprite
    str r2, [sp]
    mov r1, r11
    ldr r0, [r0]
    mov r2, #2
    b call_motion
motion_left:
    ldr r0, =g3DFieldSprite
    str r2, [sp]
    ldr r0, [r0]
    mov r1, r11
    mov r2, #3
call_motion:
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    cmp r11, #0
    beq check_assign_ball
    ldr r0, [sp, #0x14]
    cmp r0, #0
    bne check_assign_ball
    mov r0, #0x64
    bl _ZN6Random5RandAEm
    ldr r1, [sp, #0x18]
    ldrb r1, [r1, #9]
    cmp r0, r1
    bhs check_assign_ball
    mov r0, r8
    mov r1, r11
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #0
    moveq r0, #1
    streq r0, [sp, #0x10]
check_assign_ball:
    mov r0, r5
    mov r1, #2
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    beq check_loose_ball
    mov r0, #0
    str r0, [sp]
    mov r2, #1
    ldr r4, [sp, #0x10]
    mov r0, r8
    mov r1, r6
    mov r3, r2
    str r4, [sp, #4]
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
check_loose_ball:
    ldr r0, [sp, #0x10]
    mov r4, #1
    cmp r0, #0
    beq check_win_count
    mov r0, r8
    mov r1, r11
    mov r2, r5
    bl _ZN9CUtilGame31launchLooseBallOnEncountDeflectEP4UnitP13EncountRecord
check_win_count:
    cmp r11, #0
    beq check_special_cb
    ldr r0, [sp, #0x14]
    cmp r0, #0
    bne check_special_cb
    mov r0, r11
    bl _ZN4Unit10getTeamIdxEv
    add r2, r8, #0x2e8
    mov r1, r0, lsl #1
    ldrh r0, [r2, r1]
    add r0, r0, #1
    strh r0, [r2, r1]
check_special_cb:
    ldr r0, [sp, #8]
    cmp r0, #0
    beq check_sp_use
    ldr r0, [sp, #0x14]
    cmp r0, #0
    bne check_sp_use
    mov r0, r8
    mov r2, r11
    mov r1, #2
    bl _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit
check_sp_use:
    ldr r0, [sp, #0x14]
    cmp r0, #0
    bne finish_resolve
    ldr r0, [sp, #0xc]
    add r3, sp, #0x28
    mov r1, r0, lsl #0x10
    mov r0, r11
    mov r1, r1, asr #0x10
    mov r2, #1
    bl _ZN4Unit16addSpCmdUseCountEthPh
finish_resolve:
    ldrb r2, [r5, #0x12]
    mov r0, r8
    mov r1, #0
    orr r2, r2, #0x80
    strb r2, [r5, #0x12]
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r8
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    streqb r4, [r8, #0x329]
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::launchLooseBallOnEncountDeflect(Unit *unit, EncountRecord *rec)
{
    getCurrentShootRecord();
    fx32 speed = FX32_CONST(Random::RandA(5) + 25);
    u16 baseAngle = unit->fieldPresence->angle;
    u16 angle = (u16)(baseAngle + 0x10000 + (Random::RandA(0x6000) - 0x3000));
    u16 elevAngle = (u16)(((Random::RandA(5) + 10) * 0x10000) / 360);
    if (speed > calcMaxBallSpeed(unit, 9)) {
        speed = calcMaxBallSpeed(unit, 9);
    }
    NotifyMatchBallEvent(6);
    launchBall(&gBall, unit, speed, angle, elevAngle, 9, 0, 0, 0);
    rec->encountFlags |= 4;
    onBallLaunched(unit, &gBall, 9, getBallZoneIdx());
}
