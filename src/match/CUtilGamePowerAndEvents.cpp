// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern u8 gGameData[];
extern u8 gWirelessUtil[];
extern fx32 gMatchPhysicsConsts[];
extern u8 gExecReplayConfigKey[];

extern "C" {
void _ZN9CUtilGame17setMatchEventModeEi(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame21isReplayEventPlayableEi(void);
void _ZN9CUtilGame22findNextReplayFrameIdxEii(void);
void _ZN9CUtilGame22getActiveRecordIndicesEv(void);
void _ZN9CUtilGame24getReplayPacketPlayStateEPKh(void);
void _Z10IsSameTeamii(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z16AreUnitsSameTeamP4UnitS0_(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z18FindActiveUnitByNoti(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18IsAngleWithinRangettt(void);
void _Z19GetUnitPositionTypeP4Unit(void);
void _Z19IsWirelessMatchModev(void);
void _Z20GetWeatherPowerBonusii(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _Z25GetPitchConditionSpeedModi(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink11getTeamInfoEi(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN11CLogicThink19getTeamRosterUnitNoEii(void);
void _ZN11CLogicThink20isWirelessBattleHostEv(void);
void _ZN11CLogicThink22isWirelessBattleClientEv(void);
void _ZN4Unit10getElementEv(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit11getSaveDataEv(void);
void _ZN4Unit12getCurrentStEv(void);
void _ZN4Unit12getCurrentTpEv(void);
void _ZN4Unit12setCurrentTpEs(void);
void _ZN4Unit13isFieldFlag10Ev(void);
void _ZN4Unit13isFieldFlag20Ev(void);
void _ZN4Unit8getLevelEv(void);
void _ZN4Unit8getMaxStEv(void);
void _ZN4Unit8getMaxTpEv(void);
void _ZN4Unit8getSpCmdEi(void);
void _ZN6Random5RandAEm(void);
void _ZN6Random5RandBEm(void);
void _ZN7CConfig8getParamEPKc(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame14getAngleToBallEll(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16isUnitStaminaLowEP4Unit(void);
void _ZN9CUtilGame16resetShootResultEv(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17getMatchCalcParamEi(void);
void _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData(void);
void _ZN9CUtilGame17isTeamFeverActiveEi(void);
void _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_(void);
void _ZN9CUtilGame18calcUnitTotalPowerEP4Unitii(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame18isAwayClearAllowedEv(void);
void _ZN9CUtilGame19getReplayBallPacketEii(void);
void _ZN9CUtilGame19getReplayUnitPacketEiii(void);
void _ZN9CUtilGame19hasElementAdvantageEii(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit(void);
void _ZN9CUtilGame19snapshotEventPacketEPhh(void);
void _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti(void);
void _ZN9CUtilGame20getActiveEventPacketEi(void);
void _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit(void);
void _ZN9CUtilGame20isUnitFacingNearBallEP4Unitt(void);
void _ZN9CUtilGame21calcCommandPowerFinalEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame21isMatchStoppedOrEventEv(void);
void _ZN9CUtilGame21isReplayPacketSkippedEPKh(void);
void _ZN9CUtilGame21isUnitStaminaCriticalEP4Unit(void);
void _ZN9CUtilGame22getUnitThinkActionDataEP4Unit(void);
void _ZN9CUtilGame23calcElementMatchupBonusEP4UnitS1_i(void);
void _ZN9CUtilGame23calcEncountSupportBonusEP4Uniti(void);
void _ZN9CUtilGame23findNearestUnitMatchingEllmiiii(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti(void);
void _ZN9CUtilGame23getUnitEffectiveElementEP4Unit(void);
void _ZN9CUtilGame24calcUnitBasePowerForTypeEP4Uniti(void);
void _ZN9CUtilGame24copyUnitPresenceToReplayEPvP4Unit(void);
void _ZN9CUtilGame26getTeamFormationPowerBonusEi(void);
void _s32_div_f(void);
void memcpy(void);
}

BOOL CUtilGame::hasElementAdvantage(int atkElem, int defElem)
{
    switch (atkElem) {
    case ELEMENT_WIND:
        return defElem == ELEMENT_EARTH;
    case ELEMENT_WOOD:
        return defElem == ELEMENT_WIND;
    case ELEMENT_FIRE:
        return defElem == ELEMENT_WOOD;
    case ELEMENT_EARTH:
        return defElem == ELEMENT_FIRE;
    default:
        return FALSE;
    }
}

#ifdef NONMATCHING
int CUtilGame::calcEncountSupportBonus(Unit *unit, int statType)
{
    (void)unit; (void)statType;
    return 0;
}
#else
asm int CUtilGame::calcEncountSupportBonus(Unit *unit, int statType)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r10, r0
    mov r9, r1
    str r2, [sp]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    mov r7, #0
    movs r4, r0
    mov r8, r7
    addeq sp, sp, #8
    moveq r0, r7
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23getUnitEffectiveElementEP4Unit
    ldrsb r2, [r4, #4]
    ldrsh r1, [r9, #0x94]
    str r0, [sp, #4]
    cmp r2, r1
    ldreqb r0, [r4, #0x10]
    addeq r11, r4, #4
    addne r11, r4, #7
    ldrneb r0, [r4, #0x11]
    cmp r11, #0
    addeq sp, sp, #8
    sub r6, r0, #1
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #0
    ble cesb_L3
cesb_L0:
    ldrsb r0, [r11, r6]
    bl _Z7GetUniti
    movs r5, r0
    bne cesb_L1
    mov r0, r9
    mov r1, r5
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    bne cesb_L2
cesb_L1:
    ldr r2, [sp]
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame24calcUnitBasePowerForTypeEP4Uniti
    mov r4, r0
    mov r0, r10
    mov r1, #1
    bl _ZN9CUtilGame17getMatchCalcParamEi
    mul r2, r4, r0
    ldr r0, =0x51EB851F
    smull r1, r3, r0, r2
    mov r0, r2, lsr #0x1f
    add r3, r0, r3, asr #5
    ldr r0, [r5, #0x90]
    add r8, r8, r3
    tst r0, #0x8000
    bne cesb_L2
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame23getUnitEffectiveElementEP4Unit
    ldr r1, [sp, #4]
    cmp r1, r0
    addeq r7, r7, #1
cesb_L2:
    sub r6, r6, #1
    cmp r6, #0
    bgt cesb_L0
cesb_L3:
    cmp r7, #1
    beq cesb_L4
    cmp r7, #2
    beq cesb_L5
    b cesb_L7
cesb_L4:
    mov r0, r10
    mov r1, #2
    b cesb_L6
cesb_L5:
    mov r0, r10
    mov r1, #3
cesb_L6:
    bl _ZN9CUtilGame17getMatchCalcParamEi
    mul r1, r8, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    add r8, r8, r3
cesb_L7:
    mov r0, #0xa
    mul r3, r8, r0
    ldr r2, =0x51EB851F
    mov r0, r10
    smull r1, r4, r2, r3
    mov r2, r3, lsr #0x1f
    mov r1, r9
    add r4, r2, r4, asr #5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq cesb_L8
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #0
    beq cesb_L8
    mov r0, r10
    mov r1, #0xe
    bl _ZN9CUtilGame17getMatchCalcParamEi
    add r4, r4, r0
cesb_L8:
    mov r0, r4
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::calcUnitCommandBasePower(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags)
{
    const SCommandInfo *info = gLogicThink.getCommandInfo((int)cmdInfo);
    return applyShootChainEffect(unit, info, powerType, mode, (u8)context, opponent, flags);
}
#else
asm int CUtilGame::calcUnitCommandBasePower(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x10
    mov r6, r0
    mov r5, r1
    ldr r0, =gLogicThink
    mov r1, r2
    mov r4, r3
    bl _ZN11CLogicThink14getCommandInfoEi
    ldr r3, [sp, #0x20]
    mov r2, r0
    ldrb r1, [sp, #0x24]
    str r3, [sp]
    ldr r0, [sp, #0x28]
    str r1, [sp, #4]
    ldr r12, [sp, #0x2c]
    str r0, [sp, #8]
    mov r0, r6
    mov r1, r5
    mov r3, r4
    str r12, [sp, #0xc]
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::applyShootChainEffect(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags)
{
    (void)unit; (void)cmdInfo; (void)powerType; (void)mode; (void)context; (void)opponent; (void)flags;
    return 0;
}
#else
asm int CUtilGame::applyShootChainEffect(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x38
    mov r10, r0
    ldr r0, [sp, #0x6c]
    movs r9, r1
    str r0, [sp, #0x6c]
    str r3, [sp, #0xc]
    mov r8, r2
    addeq sp, sp, #0x38
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, =gLogicThink
    add r0, sp, #0x18
    ldr r3, [r1, #0x7e0]
    ldr r1, [sp, #0xc]
    mov r2, #0x20
    add r7, r3, r1, lsl #5
    mov r1, r7
    bl memcpy
    mov r1, #0
    ldr r0, =gLogicThink
    str r1, [sp, #0x10]
    bl _ZN11CLogicThink20isWirelessBattleHostEv
    mov r5, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink22isWirelessBattleClientEv
    mov r6, r0
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r11, r0
    mov r4, #1
asce_L0:
    ldr r0, =gLogicThink
    mov r1, r11
    mov r2, r4
    bl _ZN11CLogicThink19getTeamRosterUnitNoEii
    mov r1, #0
    bl _Z18FindActiveUnitByNoti
    str r0, [sp, #0x14]
    cmp r0, #0
    beq asce_L13
    bl _ZN4Unit11getSaveDataEv
    ldrh r0, [r0, #0x5a]
    cmp r5, #0
    beq asce_L1
    tst r0, #0x4000
    bne asce_L3
asce_L1:
    cmp r5, #0
    cmpeq r6, #0
    bne asce_L2
    tst r0, #0x2000
    bne asce_L3
asce_L2:
    cmp r6, #0
    beq asce_L13
    tst r0, #0x8000
    beq asce_L13
asce_L3:
    ldr r0, [sp, #0x14]
    bl _Z19GetUnitPositionTypeP4Unit
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b asce_L14
asce_L4:
    b asce_L14
    b asce_L5
    b asce_L7
    b asce_L9
    b asce_L11
    b asce_L7
    b asce_L9
    b asce_L9
    b asce_L11
asce_L5:
    mov r4, #2
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    cmp r0, #0x78
    movgt r3, #0xd
    bgt asce_L6
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldr r2, =0x66666667
    mov r1, r0, lsr #0x1f
    smull r0, r3, r2, r0
    add r3, r1, r3, asr #2
asce_L6:
    ldrsh r1, [sp, #0x22]
    mov r0, r3, lsl #0x10
    add r0, r1, r0, asr #16
    strh r0, [sp, #0x22]
    b asce_L14
asce_L7:
    mov r4, #3
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    cmp r0, #0x78
    movgt r3, #0xd
    bgt asce_L8
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldr r2, =0x66666667
    mov r1, r0, lsr #0x1f
    smull r0, r3, r2, r0
    add r3, r1, r3, asr #2
asce_L8:
    ldrsh r1, [sp, #0x26]
    mov r0, r3, lsl #0x10
    add r0, r1, r0, asr #16
    strh r0, [sp, #0x26]
    b asce_L14
asce_L9:
    mov r4, #4
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    cmp r0, #0x78
    movgt r3, #0xd
    bgt asce_L10
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldr r2, =0x66666667
    mov r1, r0, lsr #0x1f
    smull r0, r3, r2, r0
    add r3, r1, r3, asr #2
asce_L10:
    ldrsh r1, [sp, #0x2a]
    mov r0, r3, lsl #0x10
    add r0, r1, r0, asr #16
    strh r0, [sp, #0x2a]
    b asce_L14
asce_L11:
    mov r4, #1
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    cmp r0, #0x78
    movgt r3, #0xd
    bgt asce_L12
    mov r0, r10
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldr r2, =0x66666667
    mov r1, r0, lsr #0x1f
    smull r0, r3, r2, r0
    add r3, r1, r3, asr #2
asce_L12:
    ldrsh r1, [sp, #0x24]
    mov r0, r3, lsl #0x10
    add r0, r1, r0, asr #16
    strh r0, [sp, #0x24]
    b asce_L14
asce_L13:
    add r4, r4, #1
    cmp r4, #0xb
    ble asce_L0
asce_L14:
    cmp r8, #0
    beq asce_L18
    ldrb r0, [r8]
    add r0, r0, #0xfb
    and r0, r0, #0xff
    cmp r0, #3
    movls r0, #1
    movhi r0, #0
    cmp r0, #0
    ldrnesb r5, [r8, #6]
    cmpne r5, #0
    ldrnesh r0, [r7, #0xa]
    cmpne r0, #0
    beq asce_L18
    ldr r6, =gLogicThink
    mov r4, #0
asce_L15:
    mov r0, r9
    mov r1, r4
    bl _ZN4Unit8getSpCmdEi
    mov r1, r0
    mov r0, r6
    bl _ZN11CLogicThink14getCommandInfoEi
    cmp r8, r0
    bne asce_L16
    mov r0, r9
    bl _ZN4Unit11getSaveDataEv
    add r1, r0, r4
    ldrb r2, [r1, #0x44]
    mov r0, r6
    mov r1, r8
    bl _Z20GetWeatherPowerBonusii
    add r5, r5, r0
    b asce_L17
asce_L16:
    add r4, r4, #1
    cmp r4, #6
    blt asce_L15
asce_L17:
    ldrsh r1, [sp, #0x22]
    ldr r0, [sp, #0x10]
    mla r0, r5, r1, r0
    str r0, [sp, #0x10]
asce_L18:
    ldrsh r0, [r7, #0xa]
    cmp r0, #0
    ldrne r0, [sp, #0x6c]
    cmpne r0, #0
    ldrnesb r2, [r0, #3]
    cmpne r2, #0
    ldrnesh r1, [sp, #0x22]
    ldrne r0, [sp, #0x10]
    mlane r0, r2, r1, r0
    strne r0, [sp, #0x10]
    add r2, sp, #0x18
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24calcUnitBasePowerForTypeEP4Uniti
    ldr r1, [sp, #0x10]
    add r1, r1, r0
    mov r0, #0x29
    mul r2, r1, r0
    mov r0, r2, asr #0xb
    add r0, r2, r0, lsr #20
    ldrsh r1, [r7, #2]
    mov r2, r0, asr #0xc
    add r0, r1, #0x64
    mul r3, r2, r0
    ldr r1, =0x51EB851F
    ldrh r0, [r7, #4]
    smull r2, r4, r1, r3
    mov r1, r3, lsr #0x1f
    cmp r0, #0
    add r4, r1, r4, asr #5
    beq asce_L23
    ldrb r1, [sp, #0x64]
    cmp r1, #0
    beq asce_L19
    cmp r1, #1
    beq asce_L20
    cmp r1, #2
    beq asce_L21
    b asce_L23
asce_L19:
    bl _ZN6Random5RandBEm
    b asce_L22
asce_L20:
    mov r0, r0, asr #1
    b asce_L22
asce_L21:
    bl _ZN6Random5RandAEm
asce_L22:
    mul r1, r4, r0
    ldr r0, =0x51EB851F
    umull r0, r2, r1, r0
    add r4, r4, r2, lsr #5
asce_L23:
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame17isTeamFeverActiveEi
    cmp r0, #0
    ldrneh r0, [r7, #6]
    ldrne r1, =0x51EB851F
    cmpne r0, #0
    mulne r2, r4, r0
    smullne r0, r3, r1, r2
    movne r0, r2, lsr #0x1f
    addne r3, r0, r3, asr #5
    ldrsh r1, [r7, #8]
    addne r4, r4, r3
    cmp r1, #0
    ldrne r0, [sp, #0x60]
    cmpne r0, #0
    beq asce_L24
    mul r0, r1, r0
    mul r1, r4, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    add r4, r4, r3
asce_L24:
    ldrh r0, [r7, #0x1a]
    mov r5, r4
    tst r0, #1
    beq asce_L25
    add r2, sp, #0x18
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23calcEncountSupportBonusEP4Uniti
    mul r1, r4, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    add r4, r4, r3
asce_L25:
    ldr r2, [sp, #0x68]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame18calcUnitTotalPowerEP4Unitii
    mul r1, r4, r0
    ldr r6, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r2, r6, r1
    add r2, r0, r2, asr #5
    cmp r8, #0
    ldrneb r0, [r8, #8]
    add r4, r4, r2
    cmpne r0, #0
    beq asce_L26
    mov r0, r9
    bl _ZN4Unit10getElementEv
    ldrb r1, [r8, #8]
    cmp r1, r0
    bne asce_L26
    mov r0, r10
    mov r1, #6
    bl _ZN9CUtilGame17getMatchCalcParamEi
    mul r1, r4, r0
    smull r0, r2, r6, r1
    mov r0, r1, lsr #0x1f
    add r2, r0, r2, asr #5
    add r4, r4, r2
asce_L26:
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    beq asce_L27
    ldrh r0, [r7, #0x1a]
    tst r0, #4
    beq asce_L27
    ldr r0, =gLogicThink
    mov r1, r11
    bl _ZN11CLogicThink11getTeamInfoEi
    cmp r0, #0
    beq asce_L27
    ldrb r0, [r0, #0x42]
    ldr r1, =0x51EB851F
    cmp r0, #2
    addeq r2, r5, r5, lsl #2
    smulleq r0, r3, r1, r2
    moveq r0, r2, lsr #0x1f
    addeq r3, r0, r3, asr #5
    addeq r4, r4, r3
asce_L27:
    ldr r0, [sp, #0x6c]
    ldr r5, =0x51EB851F
    cmp r0, #0
    bne asce_L28
    ldrb r1, [sp, #0x64]
    ldr r2, [sp, #0x68]
    mov r0, #0x64
    str r1, [sp]
    str r0, [sp, #4]
    ldr r3, [sp, #0xc]
    mov r0, r10
    mov r1, r9
    str r8, [sp, #8]
    bl _ZN9CUtilGame21calcCommandPowerFinalEP4UnitPK12SCommandInfoiiiS1_i
    mul r1, r4, r0
    smull r0, r4, r5, r1
    mov r0, r1, lsr #0x1f
    add r4, r0, r4, asr #5
asce_L28:
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame17isTeamFeverActiveEi
    cmp r0, #0
    bne asce_L29
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isUnitStaminaLowEP4Unit
    cmp r0, #0
    movne r0, #0x5a
    mulne r1, r4, r0
    smullne r0, r4, r5, r1
    movne r0, r1, lsr #0x1f
    addne r4, r0, r4, asr #5
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame21isUnitStaminaCriticalEP4Unit
    cmp r0, #0
    movne r0, #0x5a
    mulne r1, r4, r0
    smullne r0, r4, r5, r1
    movne r0, r1, lsr #0x1f
    addne r4, r0, r4, asr #5
asce_L29:
    ldrsh r0, [r7]
    cmp r0, #0
    cmpgt r4, r0
    bgt asce_L30
    cmp r0, #0
    cmplt r4, r0
    bge asce_L31
asce_L30:
    mov r4, r0
asce_L31:
    mov r0, r4
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::calcUnitBasePowerForType(Unit *unit, int powerType)
{
    (void)unit; (void)powerType;
    return 0;
}
#else
asm int CUtilGame::calcUnitBasePowerForType(Unit *unit, int powerType)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r5, r2
    ldrsh r2, [r5, #0xc]
    mov r7, r0
    mov r6, r1
    cmp r2, #0
    mov r4, #0
    beq cubp_L0
    mov r2, r6
    mov r1, #1
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldrsh r1, [r5, #0xc]
    mla r4, r1, r0, r4
cubp_L0:
    ldrsh r0, [r5, #0xe]
    cmp r0, #0
    beq cubp_L1
    mov r0, r7
    mov r2, r6
    mov r1, #2
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldrsh r1, [r5, #0xe]
    mla r4, r1, r0, r4
cubp_L1:
    ldrsh r0, [r5, #0x10]
    cmp r0, #0
    beq cubp_L2
    mov r0, r7
    mov r2, r6
    mov r1, #3
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldrsh r1, [r5, #0x10]
    mla r4, r1, r0, r4
cubp_L2:
    ldrsh r0, [r5, #0x12]
    cmp r0, #0
    beq cubp_L3
    mov r0, r7
    mov r2, r6
    mov r1, #4
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldrsh r1, [r5, #0x12]
    mla r4, r1, r0, r4
cubp_L3:
    ldrsh r0, [r5, #0x14]
    cmp r0, #0
    beq cubp_L4
    mov r0, r7
    mov r2, r6
    mov r1, #5
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldrsh r1, [r5, #0x14]
    mla r4, r1, r0, r4
cubp_L4:
    ldrsh r0, [r5, #0x16]
    cmp r0, #0
    beq cubp_L5
    mov r0, r7
    mov r2, r6
    mov r1, #6
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldrsh r1, [r5, #0x16]
    mla r4, r1, r0, r4
cubp_L5:
    ldrsh r0, [r5, #0x18]
    cmp r0, #0
    beq cubp_L6
    mov r0, r7
    mov r2, r6
    mov r1, #7
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    ldrsh r1, [r5, #0x18]
    mla r4, r1, r0, r4
cubp_L6:
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::calcUnitTotalPower(Unit *unit, int powerType, int arg3)
{
    (void)unit; (void)powerType; (void)arg3;
    return 0;
}
#else
asm int CUtilGame::calcUnitTotalPower(Unit *unit, int powerType, int arg3)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x10
    cmp r1, #0
    cmpne r2, #0
    mov r5, r0
    mov r4, #0
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    str r1, [sp, #8]
    mov r3, r4
    str r2, [sp, #0xc]
    add r1, sp, #8
cutp_L0:
    ldr r0, [r1, r3, lsl #2]
    ldr r0, [r0, #0x90]
    tst r0, #0x8000
    addne sp, sp, #0x10
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    add r3, r3, #1
    cmp r3, #2
    blt cutp_L0
    mov r8, #0
    add r7, sp, #8
    add r6, sp, #0
cutp_L1:
    ldr r1, [r7, r8, lsl #2]
    mov r0, r5
    bl _ZN9CUtilGame23getUnitEffectiveElementEP4Unit
    str r0, [r6, r8, lsl #2]
    add r8, r8, #1
    cmp r8, #2
    blt cutp_L1
    ldr r6, [sp, #4]
    ldr r1, [sp]
    mov r0, r5
    mov r2, r6
    bl _ZN9CUtilGame19hasElementAdvantageEii
    cmp r0, #0
    beq cutp_L2
    mov r0, r5
    mov r1, #5
    bl _ZN9CUtilGame17getMatchCalcParamEi
    ldr r1, [sp, #8]
    mov r4, r0
    ldr r0, [r1, #0x90]
    tst r0, #0x800
    beq cutp_L3
    ldr r0, =gLogicThink
    mov r1, #0x3e
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r4, [r0, #6]
    b cutp_L3
cutp_L2:
    ldr r1, [sp]
    mov r0, r5
    mov r2, r6
    bl _ZN9CUtilGame19hasElementAdvantageEii
    cmp r0, #0
    beq cutp_L3
    mov r0, r5
    mov r1, #5
    bl _ZN9CUtilGame17getMatchCalcParamEi
    rsb r4, r0, #0
cutp_L3:
    mov r0, r4
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::getUnitEffectiveElement(Unit *unit)
{
    (void)unit;
    return 0;
}
#else
asm int CUtilGame::getUnitEffectiveElement(Unit *unit)
{
    stmfd sp!, {r3, lr}
    cmp r1, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, pc}
    ldr r0, [r1, #0x90]
    tst r0, #0x8000000
    movne r0, #1
    ldmnefd sp!, {r3, pc}
    tst r0, #0x10000000
    movne r0, #2
    ldmnefd sp!, {r3, pc}
    tst r0, #0x20000000
    movne r0, #3
    ldmnefd sp!, {r3, pc}
    tst r0, #0x40000000
    movne r0, #4
    ldmnefd sp!, {r3, pc}
    mov r0, r1
    bl _ZN4Unit10getElementEv
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::calcElementMatchupBonus(Unit *unit, Unit *opponent, int powerType)
{
    (void)unit; (void)opponent; (void)powerType;
    return 0;
}
#else
asm int CUtilGame::calcElementMatchupBonus(Unit *unit, Unit *opponent, int powerType)
{
    stmfd sp!, {r4, r5, r6, lr}
    movs r4, r1
    beq cemb_L0
    ldr r0, [r4, #0x90]
    tst r0, #0x2000000
    bne cemb_L1
cemb_L0:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
cemb_L1:
    mov r5, #0
cemb_L2:
    mov r0, r4
    mov r1, r5
    bl _ZN4Unit8getSpCmdEi
    cmp r0, #0
    ble cemb_L3
    cmp r0, #0x4c
    beq cemb_L4
cemb_L3:
    add r5, r5, #1
    cmp r5, #6
    blt cemb_L2
cemb_L4:
    cmp r5, #6
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r0, [r4, #0x88]
    ldrb r0, [r0, #0x8a]
    tst r0, #1
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r4
    bl _ZN4Unit8getMaxTpEv
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    mov r0, r4
    bl _ZN4Unit12getCurrentTpEv
    mov r6, r0
    mov r0, r4
    bl _ZN4Unit8getMaxTpEv
    mov r5, #0x64
    mov r1, r0
    smulbb r0, r6, r5
    bl _s32_div_f
    cmp r0, #0x14
    movge r0, #0
    ldmgefd sp!, {r4, r5, r6, pc}
    mov r0, r5
    bl _ZN6Random5RandBEm
    mov r5, r0
    mov r0, r4
    bl _ZN4Unit8getLevelEv
    add r0, r0, #1
    add r0, r0, r0, lsr #31
    cmp r5, r0, asr #1
    movlo r0, #1
    movhs r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::calcCommandPowerFinal(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags)
{
    (void)unit; (void)cmdInfo; (void)powerType; (void)mode; (void)context; (void)opponent; (void)flags;
    return 0;
}
#else
asm int CUtilGame::calcCommandPowerFinal(Unit *unit, const SCommandInfo *cmdInfo, int powerType, int mode, int context, Unit *opponent, int flags)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xc
    str r0, [sp]
    ldr r9, [sp, #0x30]
    ldr r8, [sp, #0x34]
    ldr r7, [sp, #0x38]
    movs r10, r1
    ldr r0, =gLogicThink
    mov r5, r2
    mov r4, r3
    addeq sp, sp, #0xc
    moveq r0, r8
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r8, #0
    addeq sp, sp, #0xc
    moveq r0, r8
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [r0, #0x7e0]
    mov r0, r10
    add r1, r1, r4, lsl #5
    str r1, [sp, #8]
    bl _ZN4Unit10getTeamIdxEv
    cmp r0, #0
    ldreq r1, =gGameData
    ldreqb r0, [r1, #0x98]
    streq r0, [sp, #4]
    ldreqb r11, [r1, #0x99]
    ldrne r1, =gGameData
    ldrneb r0, [r1, #0x99]
    strne r0, [sp, #4]
    ldrneb r11, [r1, #0x98]
    cmp r5, #0
    beq ccpf_L1
    ldr r0, [r5, #0x90]
    tst r0, #0x80
    beq ccpf_L0
    ldrb r0, [r10, #0x5a]
    cmp r0, #1
    bne ccpf_L0
    ldr r0, =gLogicThink
    mov r1, #0x3a
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    ldr r1, =0x51EB851F
    mul r2, r8, r0
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L0:
    ldr r0, [r5, #0x90]
    tst r0, #0x100
    beq ccpf_L1
    ldrb r0, [r10, #0x5a]
    cmp r0, #2
    bne ccpf_L1
    ldr r0, =gLogicThink
    mov r1, #0x3b
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    ldr r1, =0x51EB851F
    mul r2, r8, r0
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L1:
    ldr r0, [r10, #0x90]
    tst r0, #1
    beq ccpf_L2
    cmp r4, #7
    cmpne r4, #8
    ldr r5, =0x51EB851F
    cmpne r4, #0xa
    bne ccpf_L2
    ldr r0, =gLogicThink
    mov r1, #0x33
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r5, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L2:
    ldr r0, [r10, #0x90]
    tst r0, #4
    beq ccpf_L3
    cmp r4, #9
    ldr r5, =0x51EB851F
    bne ccpf_L3
    ldr r0, =gLogicThink
    mov r1, #0x35
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r5, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L3:
    ldr r0, [r10, #0x90]
    tst r0, #8
    beq ccpf_L4
    cmp r4, #3
    cmpne r4, #0xc
    ldr r5, =0x51EB851F
    cmpne r4, #0x1b
    bne ccpf_L4
    ldr r0, =gLogicThink
    mov r1, #0x36
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r5, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L4:
    ldr r0, [r10, #0x90]
    tst r0, #0x10
    beq ccpf_L5
    cmp r4, #1
    cmpne r4, #2
    cmpne r4, #0xb
    cmpne r4, #0x19
    ldr r5, =0x51EB851F
    cmpne r4, #0x1a
    bne ccpf_L5
    ldr r0, =gLogicThink
    mov r1, #0x37
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r5, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L5:
    ldr r0, [r10, #0x90]
    tst r0, #0x400
    beq ccpf_L6
    ldr r0, =gLogicThink
    mov r1, #0x3d
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    ldr r1, =0x51EB851F
    mul r2, r8, r0
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L6:
    cmp r9, #1
    beq ccpf_L18
    ldr r0, [r10, #0x90]
    tst r0, #0x4000
    beq ccpf_L9
    cmp r9, #0
    mov r0, #0x64
    bne ccpf_L7
    bl _ZN6Random5RandBEm
    b ccpf_L8
ccpf_L7:
    bl _ZN6Random5RandAEm
ccpf_L8:
    cmp r0, #0xa
    bge ccpf_L9
    ldr r0, =gLogicThink
    mov r1, #0x41
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    ldr r1, =0x51EB851F
    mul r2, r8, r0
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L9:
    ldr r0, [r10, #0x90]
    tst r0, #0x10000
    beq ccpf_L12
    ldr r0, =gLogicThink
    mov r1, #0x43
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    subs r0, r0, #0x64
    rsbmi r0, r0, #0
    cmp r9, #0
    bne ccpf_L10
    bl _ZN6Random5RandBEm
    b ccpf_L11
ccpf_L10:
    bl _ZN6Random5RandAEm
ccpf_L11:
    add r0, r0, #0x64
    mul r1, r8, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r8, r2, r1
    add r8, r0, r8, asr #5
ccpf_L12:
    ldr r0, [r10, #0x90]
    tst r0, #0x20000
    beq ccpf_L18
    cmp r9, #0
    mov r0, #0x64
    bne ccpf_L13
    bl _ZN6Random5RandBEm
    b ccpf_L14
ccpf_L13:
    bl _ZN6Random5RandAEm
ccpf_L14:
    cmp r0, #0xa
    bge ccpf_L15
    ldr r0, =gLogicThink
    mov r1, #0x41
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    ldr r1, =0x51EB851F
    mul r2, r8, r0
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
    b ccpf_L18
ccpf_L15:
    ldr r0, =gLogicThink
    mov r1, #0x44
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    subs r0, r0, #0x64
    rsbmi r0, r0, #0
    cmp r9, #0
    bne ccpf_L16
    bl _ZN6Random5RandBEm
    b ccpf_L17
ccpf_L16:
    bl _ZN6Random5RandAEm
ccpf_L17:
    rsb r0, r0, #0x64
    mul r1, r8, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r8, r2, r1
    add r8, r0, r8, asr #5
    cmp r8, #1
    movlt r8, #1
ccpf_L18:
    ldr r0, [r10, #0x90]
    tst r0, #0x80000
    beq ccpf_L19
    cmp r4, #9
    ldr r5, =0x51EB851F
    bne ccpf_L19
    ldr r0, =gLogicThink
    mov r1, #0x46
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r5, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L19:
    ldr r0, [r10, #0x90]
    tst r0, #0x100000
    beq ccpf_L20
    cmp r4, #3
    cmpne r4, #0xc
    ldr r5, =0x51EB851F
    cmpne r4, #0x1b
    bne ccpf_L20
    ldr r0, =gLogicThink
    mov r1, #0x47
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r5, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L20:
    ldr r0, [r10, #0x90]
    tst r0, #0x200000
    beq ccpf_L21
    cmp r4, #1
    cmpne r4, #2
    cmpne r4, #0xb
    cmpne r4, #0x19
    ldr r5, =0x51EB851F
    cmpne r4, #0x1a
    bne ccpf_L21
    ldr r0, =gLogicThink
    mov r1, #0x48
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r5, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L21:
    ldr r0, [r10, #0x90]
    ldr r4, =0x51EB851F
    tst r0, #0x400000
    beq ccpf_L22
    ldr r0, [sp, #4]
    cmp r0, r11
    bhs ccpf_L22
    ldr r0, =gLogicThink
    mov r1, #0x49
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r4, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L22:
    ldr r0, [r10, #0x90]
    tst r0, #0x800000
    beq ccpf_L28
    ldr r0, =gLogicThink
    mov r1, #0x4a
    bl _ZN11CLogicThink14getCommandInfoEi
    ldr r1, [sp, #4]
    mov r4, r0
    sub r5, r1, r11
    cmp r5, #0
    ble ccpf_L25
    mov r6, #0
    ldr r1, =0x51EB851F
    b ccpf_L24
ccpf_L23:
    ldrb r2, [r4, #6]
    add r0, r6, #1
    mov r0, r0, lsl #0x10
    mul r2, r8, r2
    mov r6, r0, asr #0x10
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L24:
    cmp r6, r5
    blt ccpf_L23
    b ccpf_L28
ccpf_L25:
    bge ccpf_L28
    rsb r5, r5, #0
    mov r6, #0
    b ccpf_L27
ccpf_L26:
    mov r0, #0x64
    mul r0, r8, r0
    ldrb r1, [r4, #6]
    bl _s32_div_f
    add r1, r6, #1
    mov r8, r0
    mov r0, r1, lsl #0x10
    mov r6, r0, asr #0x10
ccpf_L27:
    cmp r6, r5
    blt ccpf_L26
ccpf_L28:
    ldr r0, [r10, #0x90]
    tst r0, #0x1000000
    beq ccpf_L34
    ldr r0, =gLogicThink
    mov r1, #0x4b
    bl _ZN11CLogicThink14getCommandInfoEi
    ldr r1, [sp, #4]
    mov r4, r0
    sub r5, r1, r11
    cmp r5, #0
    ble ccpf_L31
    ldr r1, =0x51EB851F
    mov r6, #0
    b ccpf_L30
ccpf_L29:
    ldrb r3, [r4, #6]
    add r0, r6, #1
    mov r2, r0, lsl #0x10
    mul r3, r8, r3
    smull r0, r8, r1, r3
    mov r0, r3, lsr #0x1f
    add r8, r0, r8, asr #5
    mov r6, r2, asr #0x10
ccpf_L30:
    cmp r6, r5
    blt ccpf_L29
    b ccpf_L34
ccpf_L31:
    cmp r5, #0
    mov r11, #0x64
    bge ccpf_L34
    rsb r5, r5, #0
    mov r6, #0
    b ccpf_L33
ccpf_L32:
    mul r0, r8, r11
    ldrb r1, [r4, #6]
    bl _s32_div_f
    add r1, r6, #1
    mov r1, r1, lsl #0x10
    mov r8, r0
    mov r6, r1, asr #0x10
ccpf_L33:
    cmp r6, r5
    blt ccpf_L32
ccpf_L34:
    cmp r9, #1
    ldr r4, =0x51EB851F
    bne ccpf_L35
    ldr r0, [sp]
    mov r1, r10
    bl _ZN9CUtilGame23calcElementMatchupBonusEP4UnitS1_i
    cmp r0, #0
    beq ccpf_L35
    mov r0, r10
    bl _ZN4Unit8getMaxTpEv
    mov r1, r0
    mov r0, r10
    bl _ZN4Unit12setCurrentTpEs
    ldr r1, [r10, #0x88]
    ldrb r0, [r1, #0x8a]
    and r0, r0, #0xfe
    and r0, r0, #0xff
    orr r0, r0, #1
    strb r0, [r1, #0x8a]
ccpf_L35:
    ldr r0, [sp, #8]
    ldrsh r0, [r0, #0xa]
    cmp r0, #0
    cmpne r7, #0
    ldrnesb r0, [r7, #6]
    cmpne r0, #0
    beq ccpf_L38
    ldrb r0, [r7]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne ccpf_L36
    ldrb r0, [r7]
    cmp r0, #7
    movne r2, #0
ccpf_L36:
    cmp r2, #0
    bne ccpf_L37
    ldrb r0, [r7]
    cmp r0, #8
    movne r1, #0
ccpf_L37:
    cmp r1, #0
    beq ccpf_L38
    ldr r0, [r10, #0x90]
    tst r0, #0x4000000
    beq ccpf_L38
    mov r0, r10
    bl _ZN4Unit12getCurrentStEv
    mov r5, r0
    ldr r0, [sp]
    mov r1, #0x18
    bl _ZN9CUtilGame17getMatchCalcParamEi
    cmp r5, r0
    blt ccpf_L38
    ldr r0, =gLogicThink
    mov r1, #0x4d
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    mul r1, r8, r0
    smull r0, r8, r4, r1
    mov r0, r1, lsr #0x1f
    add r8, r0, r8, asr #5
ccpf_L38:
    mov r0, r8
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::calcUnitKickStat(Unit *unit)
{
    (void)unit;
    return 0;
}
#else
asm int CUtilGame::calcUnitKickStat(Unit *unit)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    movs r2, r1
    moveq r0, #0
    ldmeqfd sp!, {r4, pc}
    mov r1, #5
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    cmp r0, #0
    movlt r0, #0
    cmp r0, #0xff
    movgt r0, #0xff
    ldr r2, =0x80808081
    mov r3, r0, lsl #0xe
    smull r1, r12, r2, r3
    add r12, r12, r0, lsl #14
    mov r0, r3, lsr #0x1f
    add r12, r0, r12, asr #7
    mov r1, r12, asr #4
    ldr r0, =FX_SinCosTable_
    mov r1, r1, lsl #2
    ldrh r0, [r0, r1]
    ldr r1, [r4, #0x5bc]
    ldr r3, [r4, #0x5b4]
    smull r2, r0, r1, r0
    adds r1, r2, #0x800
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r0, r3, r1
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
fx32 CUtilGame::calcUnitMaxMoveSpeed(Unit *unit, BOOL forceSprint)
{
    (void)unit; (void)forceSprint;
    return 0;
}
#else
asm fx32 CUtilGame::calcUnitMaxMoveSpeed(Unit *unit, BOOL forceSprint)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r4, r1
    mov r6, r2
    mov r5, r0
    mov r2, r4
    mov r1, #8
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    mov r8, r0
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    ldr r1, [r4, #0x90]
    mov r10, r0
    tst r1, #2
    beq cumm_L0
    ldr r0, =gLogicThink
    mov r1, #0x34
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    ldr r1, =0x51EB851F
    mul r2, r8, r0
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
cumm_L0:
    ldr r0, [r4, #0x90]
    tst r0, #0x40000
    beq cumm_L1
    ldr r0, =gLogicThink
    mov r1, #0x45
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r0, [r0, #6]
    ldr r1, =0x51EB851F
    mul r2, r8, r0
    smull r0, r8, r1, r2
    mov r0, r2, lsr #0x1f
    add r8, r0, r8, asr #5
cumm_L1:
    mov r9, r8
    cmp r6, #0
    bne cumm_L2
    mov r0, r4
    bl _ZN4Unit13isFieldFlag10Ev
    cmp r0, #0
    beq cumm_L3
cumm_L2:
    ldrb r1, [r10, #0xf]
    ldr r0, =0x0000019A
    mul r1, r9, r1
    umull r3, r2, r1, r0
    mov r1, r1, asr #0x1f
    mla r2, r1, r0, r2
    adds r3, r3, #0x800
    adc r1, r2, #0
    mov r0, r3, lsr #0xc
    orr r0, r0, r1, lsl #20
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
cumm_L3:
    ldrb r2, [r10, #0xe]
    ldr r1, =0x0000019A
    mov r0, r5
    mul r2, r8, r2
    umull r6, r3, r2, r1
    mov r2, r2, asr #0x1f
    adds r6, r6, #0x800
    mla r3, r2, r1, r3
    mov r1, r4
    adc r2, r3, #0
    mov r9, r6, lsr #0xc
    orr r9, r9, r2, lsl #20
    mov r7, #0
    mov r6, #0x800
    bl _ZN9CUtilGame21isUnitStaminaCriticalEP4Unit
    cmp r0, #0
    beq cumm_L4
    umull r2, r1, r9, r6
    mla r1, r9, r7, r1
    mov r0, r9, asr #0x1f
    mla r1, r0, r6, r1
    adds r2, r2, r6
    adc r1, r1, r7
    mov r0, r2, lsr #0xc
    orr r0, r0, r1, lsl #20
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
cumm_L4:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame16isUnitStaminaLowEP4Unit
    cmp r0, #0
    beq cumm_L5
    ldr r0, =0x00000B33
    mov r1, r9, asr #0x1f
    umull r3, r2, r9, r0
    mla r2, r9, r7, r2
    mla r2, r1, r0, r2
    adds r3, r3, r6
    adc r1, r2, r7
    mov r0, r3, lsr #0xc
    orr r0, r0, r1, lsl #20
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
cumm_L5:
    mov r0, r5
    mov r1, r10
    bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
    cmp r0, #0
    bne cumm_L6
    mov r0, r4
    bl _ZN4Unit13isFieldFlag20Ev
    cmp r0, #0
    beq cumm_L7
cumm_L6:
    mov r6, #0x4000
    mov r0, r5
    mov r1, r4
    mov r2, r6
    bl _ZN9CUtilGame20isUnitFacingNearBallEP4Unitt
    cmp r0, #0
    beq cumm_L7
    ldr r7, =gBall
    ldr r0, [r7, #0x4c]
    cmp r0, #0
    blt cumm_L7
    ldrsh r1, [r4, #0x94]
    cmp r0, r1
    beq cumm_L7
    bl _Z10IsSameTeamii
    cmp r0, #0
    ldrne r0, [r7, #0x48]
    cmpne r0, #0
    bge cumm_L7
    ldr r1, [r4, #0x84]
    mov r0, r5
    ldr r2, [r1, #4]
    ldr r1, [r1]
    bl _ZN9CUtilGame14getAngleToBallEll
    ldr r2, [r4, #0x84]
    mov r1, r0
    ldrh r0, [r2, #0x18]
    mov r2, r6
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    beq cumm_L7
    mov r0, #0x2000
    umull r3, r2, r8, r0
    mov r1, r8, asr #0x1f
    adds r3, r3, #0x800
    mla r2, r1, r0, r2
    adc r0, r2, #0
    mov r9, r3, lsr #0xc
    orr r9, r9, r0, lsl #20
cumm_L7:
    mov r0, r4
    bl _ZN4Unit12getCurrentStEv
    mov r5, r0
    mov r0, r4
    bl _ZN4Unit8getMaxStEv
    mov r1, #0x64
    mov r2, #0x28
    smulbb r1, r5, r1
    smulbb r0, r0, r2
    cmp r1, r0
    bge cumm_L8
    ldr r0, =0x00000CCD
    mov r1, r9, asr #0x1f
    umull r3, r2, r9, r0
    adds r3, r3, #0x800
    mla r2, r1, r0, r2
    adc r0, r2, #0
    mov r9, r3, lsr #0xc
    orr r9, r9, r0, lsl #20
cumm_L8:
    mov r0, r9
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::calcUnitSprintSpeedBonus(Unit *unit)
{
    (void)unit;
    return 0;
}
#else
asm int CUtilGame::calcUnitSprintSpeedBonus(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x14
    mov r6, r1
    mov r7, r0
    mov r0, r6
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq cuss_L0
    mov r0, r7
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    addeq sp, sp, #0x14
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
cuss_L0:
    mov r0, r6
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r0, r7
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    addeq sp, sp, #0x14
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    ldr r1, [r6, #0x84]
    mov r0, r6
    ldr r4, [r1, #4]
    ldr r5, [r1]
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r3, r0
    mov r0, r7
    mov r1, r5
    mov r2, r4
    bl _ZN9CUtilGame26getTeamFormationPowerBonusEi
    cmp r0, #0
    addeq sp, sp, #0x14
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    ldr r1, [r6, #0x84]
    mov r0, r6
    ldr r4, [r1, #4]
    ldr r5, [r1]
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z23GetOpponentTeamIdxByIdxi
    ldrsh r1, [r6, #0x94]
    mov r6, #1
    mov r8, #0
    str r1, [sp]
    stmib sp, {r0, r8}
    add r12, sp, #0x10
    mov r0, r7
    mov r1, r5
    mov r2, r4
    mov r3, r6
    str r12, [sp, #0xc]
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
    ldr r0, [sp, #0x10]
    cmp r0, #0x20000
    movge r6, r8
    mov r0, r6
    add sp, sp, #0x14
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
u16 CUtilGame::calcUnitTurnStepAngle(Unit *unit, u16 targetAngle)
{
    (void)unit; (void)targetAngle;
    return 0;
}
#else
asm u16 CUtilGame::calcUnitTurnStepAngle(Unit *unit, u16 targetAngle)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    ldr r3, =gBall
    mov r5, r0
    ldrb r0, [r3, #0x5b]
    mov r4, r1
    mov r8, r2
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r6, =gBall
    mov r0, r5
    mov r1, r6
    mov r2, r8
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldr r1, [r6, #0x38]
    cmp r0, #0
    cmpgt r1, #0
    movle r0, #0
    ldmlefd sp!, {r4, r5, r6, r7, r8, pc}
    bl _s32_div_f
    sub r7, r0, #1
    cmp r7, #0
    movle r0, #0
    ldmlefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r5
    mov r1, r6
    mov r2, r8
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r8, #0
    mov r6, r0
    mov r0, r5
    mov r1, r4
    mov r2, r8
    bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
    cmp r0, #0
    movle r0, r8
    ldmlefd sp!, {r4, r5, r6, r7, r8, pc}
    mul r1, r0, r7
    cmp r1, r6
    movgt r8, #1
    mov r0, r8
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

BOOL CUtilGame::isUnitDribbleBoostActive(Unit *unit)
{
    if (isMatchStoppedOrEvent()) {
        return FALSE;
    }
    if (unit->getThinkAction() != 0x12) {
        return FALSE;
    }
    return unit->isFieldFlag10();
}

#ifdef NONMATCHING
int CUtilGame::countTeamUnitsInRadius(fx32 x, fx32 y, fx32 radius, int teamIdx, Unit *refUnit, u32 filterFlags)
{
    (void)x; (void)y; (void)radius; (void)teamIdx; (void)refUnit; (void)filterFlags;
    return 0;
}
#else
asm int CUtilGame::countTeamUnitsInRadius(fx32 x, fx32 y, fx32 radius, int teamIdx, Unit *refUnit, u32 filterFlags)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r4, [sp, #0x2c]
    mov r6, #0
    str r4, [sp, #0x2c]
    ldr r4, [sp, #0x30]
    ldr r11, [sp, #0x28]
    str r4, [sp, #0x30]
    mov r10, r0
    mov r9, r1
    mov r8, r2
    mov r7, r3
    mov r5, r6
ctur_L0:
    mov r0, r10
    mov r1, r11
    mov r2, r5
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq ctur_L1
    ldr r2, [sp, #0x30]
    ldr r3, [sp, #0x2c]
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
    cmp r0, #0
    bne ctur_L1
    ldr r1, [r4, #0x84]
    ldr r0, [r1, #4]
    subs r2, r0, r8
    rsbmi r2, r2, #0
    cmp r2, r7
    bgt ctur_L1
    ldr r0, [r1]
    subs r1, r0, r9
    rsbmi r1, r1, #0
    cmp r1, r7
    bgt ctur_L1
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r0, r7
    addle r6, r6, #1
ctur_L1:
    add r5, r5, #1
    cmp r5, #0xb
    blt ctur_L0
    mov r0, r6
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::shouldPlayTrapMotion(int groundType)
{
    (void)groundType;
    return TRUE;
}
#else
asm BOOL CUtilGame::shouldPlayTrapMotion(int groundType)
{
    sub r2, r1, #1
    cmp r2, #8
    mov r0, #1
    bxhi lr
    add r1, r0, #0x1c0
    tst r1, r0, lsl r2
    movne r0, #0
    bx lr
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::shouldUnitChaseBall(int action)
{
    (void)action;
    return FALSE;
}
#else
asm BOOL CUtilGame::shouldUnitChaseBall(int action)
{
    sub r3, r1, #0x1d
    cmp r3, #0x14
    mov r0, #0
    bxhi lr
    ldr r1, =0x0010000F
    mov r2, #1
    tst r1, r2, lsl r3
    movne r0, r2
    bx lr
}
#endif

u8 *CUtilGame::getActiveEventPacket(int frameOffset)
{
    if (frameOffset >= this->replayFrameCount) {
        return NULL;
    }
    int idx = this->replayWriteIdx - frameOffset;
    if (idx < 0) {
        idx += 90;
    }
    return (u8 *)this->recordBuf1F4 + idx * 10;
}

BOOL CUtilGame::isReplayEventPlayable(int eventMode)
{
    return eventMode != 0x14;
}

#ifdef NONMATCHING
BOOL CUtilGame::isReplayPacketSkipped(const u8 *packet)
{
    if (gGameData[0x1A] != 0 && gWirelessUtil[0x64] == 0) {
        return FALSE;
    }
    u8 state = isEventPlaying() ? getReplayPacketPlayState(packet) : packet[0];
    if ((packet[4] & 3) != 0) {
        return TRUE;
    }
    return state == 6 && isReplayEventPlayable(packet[1]);
}
#else
asm BOOL CUtilGame::isReplayPacketSkipped(const u8 *packet)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r2, =gGameData
    mov r5, r0
    ldrb r0, [r2, #0x1a]
    mov r4, r1
    cmp r0, #0
    beq irps2_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
irps2_L0:
    mov r0, r5
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldreqb r0, [r4]
    beq irps2_L1
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24getReplayPacketPlayStateEPKh
irps2_L1:
    ldrb r1, [r4, #4]
    mov r6, #1
    tst r1, #3
    bne irps2_L3
    cmp r0, #6
    mov r7, #0
    bne irps2_L2
    ldrb r1, [r4, #1]
    mov r0, r5
    bl _ZN9CUtilGame21isReplayEventPlayableEi
    cmp r0, #0
    movne r7, r6
irps2_L2:
    cmp r7, #0
    moveq r6, #0
irps2_L3:
    mov r0, r6
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::findNextReplayFrameIdx(int startOffset, BOOL skipEvents)
{
    if (gGameData[0x1A] != 0 && gWirelessUtil[0x64] == 0) {
        return skipEvents ? 1 : 0;
    }
    if (!skipEvents) {
        return startOffset;
    }
    u8 *pkt = getActiveEventPacket(startOffset);
    if (pkt == NULL) {
        return startOffset;
    }
    while (isReplayPacketSkipped(pkt)) {
        startOffset++;
        if (startOffset >= 90) {
            return startOffset - 1;
        }
        pkt = getActiveEventPacket(startOffset);
        if (pkt == NULL) {
            return startOffset - 1;
        }
    }
    return startOffset;
}
#else
asm int CUtilGame::findNextReplayFrameIdx(int startOffset, BOOL skipEvents)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldr r3, =gGameData
    mov r5, r0
    ldrb r0, [r3, #0x1a]
    mov r4, r1
    cmp r0, #0
    beq fnrf_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    bne fnrf_L0
    cmp r2, #0
    moveq r0, #0
    movne r0, #1
    ldmfd sp!, {r3, r4, r5, pc}
fnrf_L0:
    cmp r2, #0
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, pc}
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame20getActiveEventPacketEi
    movs r1, r0
    bne fnrf_L2
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, pc}
fnrf_L1:
    add r1, r4, #1
    cmp r1, #0x5a
    movge r0, r4
    ldmgefd sp!, {r3, r4, r5, pc}
    mov r0, r5
    mov r4, r1
    bl _ZN9CUtilGame20getActiveEventPacketEi
    movs r1, r0
    subeq r0, r4, #1
    ldmeqfd sp!, {r3, r4, r5, pc}
fnrf_L2:
    mov r0, r5
    bl _ZN9CUtilGame21isReplayPacketSkippedEPKh
    cmp r0, #0
    bne fnrf_L1
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

u8 *CUtilGame::getReplayBallPacket(int frameOffset, BOOL skipEvents)
{
    if (frameOffset >= this->replayFrameCount) {
        return NULL;
    }
    if (skipEvents) {
        frameOffset = findNextReplayFrameIdx(frameOffset, skipEvents);
    }
    int idx = this->replayWriteIdx - frameOffset;
    if (idx < 0) {
        idx += 90;
    }
    return (u8 *)this->recordBuf1F8 + idx * 0x2C;
}

#ifdef NONMATCHING
u8 *CUtilGame::getReplayUnitPacket(int slotIdx, int frameOffset, BOOL skipEvents)
{
    if (frameOffset >= this->replayFrameCount) {
        return NULL;
    }
    if ((u32)slotIdx >= 22) {
        return NULL;
    }
    if (skipEvents) {
        frameOffset = findNextReplayFrameIdx(frameOffset, skipEvents);
    }
    int idx = this->replayWriteIdx - frameOffset;
    if (idx < 0) {
        idx += 90;
    }
    return (u8 *)this->recordBuf1FC + ((idx * 22 + slotIdx) << 5);
}
#else
asm u8 *CUtilGame::getReplayUnitPacket(int slotIdx, int frameOffset, BOOL skipEvents)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    ldr r12, [r5, #0x1e8]
    mov r4, r1
    cmp r2, r12
    movge r0, #0
    ldmgefd sp!, {r3, r4, r5, pc}
    cmp r4, #0x16
    movhs r0, #0
    ldmhsfd sp!, {r3, r4, r5, pc}
    cmp r3, #0
    beq grup_L0
    mov r1, r2
    mov r2, r3
    bl _ZN9CUtilGame22findNextReplayFrameIdxEii
    mov r2, r0
grup_L0:
    ldr r0, [r5, #0x1ec]
    subs r2, r0, r2
    addmi r2, r2, #0x5a
    mov r0, #0x16
    mla r1, r2, r0, r4
    ldr r0, [r5, #0x1fc]
    add r0, r0, r1, lsl #5
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

int CUtilGame::getEffectiveReplayOffset(void)
{
    if (gGameData[0x1A] != 0 && gWirelessUtil[0x64] == 0) {
        return 0;
    }
    return (this->replayReadOffset < 0) ? 0 : this->replayReadOffset;
}

u8 *CUtilGame::getActiveRecordIndices(void)
{
    if (!isEventPlaying()) {
        return &this->matchPlayState;
    }
    return getActiveEventPacket(getEffectiveReplayOffset());
}

u8 *CUtilGame::getUnitFieldPosBySlot(int slotIdx, BOOL skipEvents)
{
    return getReplayUnitPacket(slotIdx, getEffectiveReplayOffset(), skipEvents);
}

u8 *CUtilGame::getUnitFieldPosByIdx(int unitIdx, BOOL skipEvents)
{
    int slot;
    for (slot = 0; slot < 22; slot++) {
        Unit *u = getThinkUnitBySlot(slot);
        if (u != NULL && u->companionIdx == unitIdx) {
            break;
        }
    }
    if (slot == 22) {
        return NULL;
    }
    return getUnitFieldPosBySlot(slot, skipEvents);
}

u8 *CUtilGame::getEventPacketData(int skipEvents)
{
    return getReplayBallPacket(getEffectiveReplayOffset(), skipEvents);
}

void CUtilGame::abortEventReplay(void)
{
    this->replayAbortFlag = 1;
    stepEventReplay();
}

#ifdef NONMATCHING
void CUtilGame::startEventReplay(int frameCount, int savedState)
{
    (void)frameCount; (void)savedState;
}
#else
asm void CUtilGame::startEventReplay(int frameCount, int savedState)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    mov r10, r0
    mov r0, #0
    str r0, [sp, #0x14]
    mov r5, r2
    ldr r2, [sp, #0x14]
    mov r6, r1
    str r2, [sp, #0x10]
    ldr r2, [sp, #0x14]
    ldr r0, =gConfig
    str r2, [sp, #0xc]
    ldr r2, [sp, #0x14]
    ldr r1, =gExecReplayConfigKey
    str r2, [sp, #8]
    ldr r2, [sp, #0x14]
    mov r4, r3
    str r2, [sp, #4]
    bl _ZN7CConfig8getParamEPKc
    cmp r0, #0
    addeq sp, sp, #0x18
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0x18
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r5, [r10, #0x1f0]
    mov r0, #1
    cmp r4, #0
    strneb r0, [r10, #0x329]
    mov r2, #0
    ldr r1, [r10, #0x1f0]
    ldr r0, [r10, #0x1e8]
    str r6, [r10, #0x1b8]
    cmp r1, r0
    subge r0, r0, #1
    strge r0, [r10, #0x1f0]
    ldr r0, =gGameData
    strb r2, [r10, #0x32a]
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq serp_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    bne serp_L0
    mov r0, r10
    bl _ZN9CUtilGame16resetShootResultEv
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
serp_L0:
    mov r4, #0
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame20getActiveEventPacketEi
    sub r1, r4, #1
    str r1, [sp]
    ldrsb r11, [r0, #2]
    ldrsb r6, [r0, #3]
    ldrsb r7, [r0, #7]
    ldrsb r9, [r0, #9]
    ldrb r8, [r0, #8]
    mov r5, #1
    b serp_L15
serp_L1:
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame20getActiveEventPacketEi
    mov r4, r0
    ldr r0, [sp, #0x14]
    cmp r0, #0
    ldrsb r0, [r4, #2]
    beq serp_L3
    cmp r0, r11
    bne serp_L4
serp_L2:
    sub r0, r5, #1
    str r0, [r10, #0x1f0]
    b serp_L16
serp_L3:
    cmp r0, r11
    movne r0, #1
    strne r0, [sp, #0x14]
serp_L4:
    ldr r0, [sp, #0x10]
    cmp r0, #0
    ldrsb r0, [r4, #3]
    beq serp_L5
    cmp r0, r6
    bne serp_L6
    b serp_L2
serp_L5:
    cmp r0, r6
    movne r0, #1
    strne r0, [sp, #0x10]
serp_L6:
    ldr r0, [sp, #0xc]
    cmp r0, #0
    ldrsb r0, [r4, #7]
    beq serp_L7
    cmp r0, r7
    bne serp_L8
    b serp_L2
serp_L7:
    cmp r0, r7
    movne r0, #1
    strne r0, [sp, #0xc]
serp_L8:
    ldr r0, [sp, #4]
    cmp r0, #0
    ldrsb r0, [r4, #9]
    beq serp_L9
    cmp r0, r9
    bne serp_L10
    b serp_L2
serp_L9:
    cmp r0, r9
    movne r0, #1
    strne r0, [sp, #4]
serp_L10:
    ldrb r0, [r4, #1]
    cmp r0, #0x14
    bne serp_L12
    ldrsb r1, [r4, #9]
    ldr r0, [sp]
    cmp r0, r1
    beq serp_L12
    cmp r1, #0
    blt serp_L12
    cmp r1, #4
    bge serp_L12
    ldr r0, [r10, #0x20c]
    add r0, r0, r1, lsl #3
    bl _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti
    cmp r0, #0
    beq serp_L11
    sub r0, r5, #1
    str r0, [r10, #0x1f0]
    cmp r0, #1
    mov r0, #1
    strlt r0, [r10, #0x1f0]
    b serp_L16
serp_L11:
    ldrsb r0, [r4, #9]
    str r0, [sp]
serp_L12:
    ldr r0, [sp, #8]
    cmp r0, #0
    ldrb r0, [r4, #8]
    beq serp_L13
    cmp r0, r8
    bne serp_L14
    b serp_L2
serp_L13:
    cmp r0, r8
    movne r0, #1
    strne r0, [sp, #8]
serp_L14:
    add r5, r5, #1
serp_L15:
    ldr r0, [r10, #0x1f0]
    cmp r5, r0
    blt serp_L1
serp_L16:
    ldr r1, [r10, #0x1f0]
    mov r0, r10
    sub r1, r1, #1
    str r1, [r10, #0x1f0]
    bl _ZN9CUtilGame20getActiveEventPacketEi
    movs r1, r0
    beq serp_L17
    mov r0, r10
    bl _ZN9CUtilGame21isReplayPacketSkippedEPKh
    cmp r0, #0
    bne serp_L16
serp_L17:
    ldr r0, [r10, #0x1f0]
    cmp r0, #0
    movlt r0, #0
    strlt r0, [r10, #0x1f0]
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

u8 CUtilGame::getReplayPacketPlayState(const u8 *packet)
{
    if (packet == NULL) {
        return 0;
    }
    BOOL isSpecial = (packet[0] == 6 && packet[1] == 6);
    if (isReplayPlayStateValid(packet[0]) && !isSpecial) {
        return packet[0];
    }
    return 0;
}

#ifdef NONMATCHING
void CUtilGame::stepEventReplay(void)
{
    if (this->replayAbortFlag != 0) {
        this->replayReadOffset = -1;
    } else {
        if (this->replayReadOffset < 0) {
            return;
        }
        if (gGameData[0x1A] == 0 || gWirelessUtil[0x64] != 0) {
            this->replayReadOffset--;
        }
    }
    if (this->replayReadOffset >= 0) {
        u8 *pkt = getActiveRecordIndices();
        setMatchPlayState(getReplayPacketPlayState(pkt));
        setMatchEventMode(pkt[1]);
    } else {
        setMatchPlayState((u8)this->savedPlayState);
        setMatchEventMode(0);
        this->savedPlayState = 0;
    }
}
#else
asm void CUtilGame::stepEventReplay(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r4, r0
    ldrb r0, [r4, #0x32a]
    cmp r0, #0
    mvnne r0, #0
    strne r0, [r4, #0x1f0]
    bne stepr_L1
    ldr r0, [r4, #0x1f0]
    cmp r0, #0
    ldmltfd sp!, {r3, r4, r5, pc}
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq stepr_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq stepr_L1
stepr_L0:
    ldr r0, [r4, #0x1f0]
    sub r0, r0, #1
    str r0, [r4, #0x1f0]
stepr_L1:
    ldr r0, [r4, #0x1f0]
    cmp r0, #0
    blt stepr_L2
    mov r0, r4
    bl _ZN9CUtilGame22getActiveRecordIndicesEv
    mov r5, r0
    mov r0, r4
    mov r1, r5
    bl _ZN9CUtilGame24getReplayPacketPlayStateEPKh
    mov r1, r0
    mov r0, r4
    bl _ZN9CUtilGame17setMatchPlayStateEh
    ldrb r1, [r5, #1]
    mov r0, r4
    bl _ZN9CUtilGame17setMatchEventModeEi
    ldmfd sp!, {r3, r4, r5, pc}
stepr_L2:
    ldr r1, [r4, #0x1b8]
    mov r0, r4
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r5, #0
    mov r0, r4
    mov r1, r5
    bl _ZN9CUtilGame17setMatchEventModeEi
    str r5, [r4, #0x1b8]
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

BOOL CUtilGame::isEventPlaying(void)
{
    return this->replayReadOffset >= 0;
}

#ifdef NONMATCHING
BOOL CUtilGame::isReplayPlayStateValid(int playState)
{
    return playState == 0 || playState == 5 || playState == 6;
}
#else
asm BOOL CUtilGame::isReplayPlayStateValid(int playState)
{
    cmp r1, #6
    mov r0, #0
    bxhi lr
    mov r2, #1
    mov r1, r2, lsl r1
    tst r1, #0x61
    movne r0, r2
    bx lr
}
#endif

void CUtilGame::resetMatchActionTimer(void)
{
    this->replayWriteIdx = 0;
    if (gGameData[0x1A] != 0 && gWirelessUtil[0x64] == 0) {
        this->replayFrameCount = 2;
    } else {
        this->replayFrameCount = 0;
    }
    this->encountResolvedFlag = 1;
    this->encountRecordIdx = 0;
    this->shootRecordIdx = 0;
    this->activeTacticsIdx = 0;
    this->cmdEventStateIdx = 0;
    this->midDataB2[0] = 0;
    this->replayReadOffset = -1;
}

void CUtilGame::setCommandPauseFlag(BOOL paused, BOOL setFlag)
{
    this->encountResolvedFlag = (u8)paused;
    if (paused && setFlag) {
        this->midDataB2[0] |= 2;
    } else {
        this->midDataB2[0] &= ~2;
    }
}

#ifdef NONMATCHING
void CUtilGame::updateFieldUnits(int arg1, int arg2)
{
    (void)arg1; (void)arg2;
}
#else
asm void CUtilGame::updateFieldUnits(int arg1, int arg2)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    ldr r3, =gGameData
    mov r6, r0
    ldrb r0, [r3, #0x1a]
    mov r4, #0
    mov r5, r4
    cmp r0, #0
    beq ufu_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    moveq r5, #1
ufu_L0:
    cmp r1, #0
    bne ufu_L1
    ldrb r0, [r6, #0x329]
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
ufu_L1:
    ldrb r0, [r6, #0x1a0]
    cmp r2, #0
    strb r4, [r6, #0x329]
    orrne r0, r0, #1
    andeq r0, r0, #0xfe
    strb r0, [r6, #0x1a0]
    ldr r0, =gLogicThink
    bl _Z25GetPitchConditionSpeedModi
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    cmp r5, #0
    bne ufu_L2
    ldr r0, [r6, #0x1e8]
    add r0, r0, #1
    str r0, [r6, #0x1e8]
    cmp r0, #0x5a
    movge r0, #0x5a
    strge r0, [r6, #0x1e8]
    ldr r0, [r6, #0x1ec]
    add r0, r0, #1
    str r0, [r6, #0x1ec]
    cmp r0, #0x5a
    strge r4, [r6, #0x1ec]
ufu_L2:
    mov r0, r6
    mov r1, r4
    mov r2, r4
    bl _ZN9CUtilGame19getReplayBallPacketEii
    ldr r7, =gBall
    cmp r5, #0
    ldr r1, [r7]
    str r1, [r0]
    ldr r1, [r7, #4]
    str r1, [r0, #4]
    ldr r1, [r7, #8]
    str r1, [r0, #8]
    ldr r1, [r7, #0x18]
    str r1, [r0, #0xc]
    ldr r1, [r7, #0x1c]
    str r1, [r0, #0x10]
    ldr r1, [r7, #0x30]
    str r1, [r0, #0x14]
    ldr r1, [r7, #0x38]
    str r1, [r0, #0x18]
    ldr r1, [r7, #0x48]
    strh r1, [r0, #0x1c]
    ldr r1, [r7, #0x4c]
    strh r1, [r0, #0x1e]
    ldrh r1, [r7, #0x52]
    strh r1, [r0, #0x20]
    ldrh r1, [r7, #0x56]
    strh r1, [r0, #0x22]
    ldrb r1, [r7, #0x5c]
    strb r1, [r0, #0x24]
    ldrb r1, [r7, #0x58]
    strb r1, [r0, #0x25]
    ldrb r1, [r7, #0x59]
    strb r1, [r0, #0x26]
    ldrb r1, [r7, #0x5d]
    strb r1, [r0, #0x27]
    ldrb r1, [r7, #0x5a]
    strb r1, [r0, #0x28]
    ldrb r1, [r7, #0x5b]
    strb r1, [r0, #0x29]
    beq ufu_L3
    mov r0, r6
    mov r2, r4
    mov r1, #1
    bl _ZN9CUtilGame19getReplayBallPacketEii
    ldr r1, [r7]
    str r1, [r0]
    ldr r1, [r7, #4]
    str r1, [r0, #4]
    ldr r1, [r7, #8]
    str r1, [r0, #8]
    ldr r1, [r7, #0x18]
    str r1, [r0, #0xc]
    ldr r1, [r7, #0x1c]
    str r1, [r0, #0x10]
    ldr r1, [r7, #0x30]
    str r1, [r0, #0x14]
    ldr r1, [r7, #0x38]
    str r1, [r0, #0x18]
    ldr r1, [r7, #0x48]
    strh r1, [r0, #0x1c]
    ldr r1, [r7, #0x4c]
    strh r1, [r0, #0x1e]
    ldrh r1, [r7, #0x52]
    strh r1, [r0, #0x20]
    ldrh r1, [r7, #0x56]
    strh r1, [r0, #0x22]
    ldrb r1, [r7, #0x5c]
    strb r1, [r0, #0x24]
    ldrb r1, [r7, #0x58]
    strb r1, [r0, #0x25]
    ldrb r1, [r7, #0x59]
    strb r1, [r0, #0x26]
    ldrb r1, [r7, #0x5d]
    strb r1, [r0, #0x27]
    ldrb r1, [r7, #0x5a]
    strb r1, [r0, #0x28]
    ldrb r1, [r7, #0x5b]
    strb r1, [r0, #0x29]
ufu_L3:
    mov r9, #0
    mov r7, #1
    b ufu_L6
ufu_L4:
    mov r0, r6
    mov r1, r9
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    mov r8, r0
    mov r0, r6
    mov r1, r9
    mov r2, r4
    mov r3, r4
    bl _ZN9CUtilGame19getReplayUnitPacketEiii
    mov r1, r0
    mov r0, r6
    mov r2, r8
    bl _ZN9CUtilGame24copyUnitPresenceToReplayEPvP4Unit
    cmp r5, #0
    beq ufu_L5
    mov r0, r6
    mov r1, r9
    mov r2, r7
    mov r3, r4
    bl _ZN9CUtilGame19getReplayUnitPacketEiii
    mov r1, r0
    mov r0, r6
    mov r2, r8
    bl _ZN9CUtilGame24copyUnitPresenceToReplayEPvP4Unit
ufu_L5:
    add r9, r9, #1
ufu_L6:
    cmp r9, #0x16
    blt ufu_L4
    mov r0, r6
    bl _ZN9CUtilGame21isMatchStoppedOrEventEv
    mov r5, r0
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame20getActiveEventPacketEi
    mov r1, r0
    mov r0, r6
    mov r2, r5
    bl _ZN9CUtilGame19snapshotEventPacketEPhh
    strb r4, [r6, #0x1a0]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

void CUtilGame::copyUnitPresenceToReplay(void *dst, Unit *unit)
{
    if (dst == NULL || unit == NULL || unit->fieldPresence == NULL) {
        return;
    }
    updateUnitLowStaminaFlag(unit);
    MIi_CpuCopy32(unit->fieldPresence, dst, 0x20);
}

#ifdef NONMATCHING
void CUtilGame::recordReplayFrame(int playState, BOOL forceRecord)
{
    (void)playState; (void)forceRecord;
}
#else
asm void CUtilGame::recordReplayFrame(int playState, BOOL forceRecord)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r1, =gGameData
    mov r5, r0
    ldrb r0, [r1, #0x1a]
    mov r7, #0
    cmp r0, #0
    beq rrf_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    moveq r7, #1
rrf_L0:
    mov r4, #0
    mov r0, r5
    mov r1, r4
    mov r2, r4
    bl _ZN9CUtilGame19getReplayBallPacketEii
    ldr r6, =gBall
    cmp r7, #0
    ldr r1, [r6]
    str r1, [r0]
    ldr r1, [r6, #4]
    str r1, [r0, #4]
    ldr r1, [r6, #8]
    str r1, [r0, #8]
    ldr r1, [r6, #0x18]
    str r1, [r0, #0xc]
    ldr r1, [r6, #0x1c]
    str r1, [r0, #0x10]
    ldr r1, [r6, #0x30]
    str r1, [r0, #0x14]
    ldr r1, [r6, #0x38]
    str r1, [r0, #0x18]
    ldr r1, [r6, #0x48]
    strh r1, [r0, #0x1c]
    ldr r1, [r6, #0x4c]
    strh r1, [r0, #0x1e]
    ldrh r1, [r6, #0x52]
    strh r1, [r0, #0x20]
    ldrh r1, [r6, #0x56]
    strh r1, [r0, #0x22]
    ldrb r1, [r6, #0x5c]
    strb r1, [r0, #0x24]
    ldrb r1, [r6, #0x58]
    strb r1, [r0, #0x25]
    ldrb r1, [r6, #0x59]
    strb r1, [r0, #0x26]
    ldrb r1, [r6, #0x5d]
    strb r1, [r0, #0x27]
    ldrb r1, [r6, #0x5a]
    strb r1, [r0, #0x28]
    ldrb r1, [r6, #0x5b]
    strb r1, [r0, #0x29]
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r5
    mov r2, r4
    mov r1, #1
    bl _ZN9CUtilGame19getReplayBallPacketEii
    ldr r1, [r6]
    str r1, [r0]
    ldr r1, [r6, #4]
    str r1, [r0, #4]
    ldr r1, [r6, #8]
    str r1, [r0, #8]
    ldr r1, [r6, #0x18]
    str r1, [r0, #0xc]
    ldr r1, [r6, #0x1c]
    str r1, [r0, #0x10]
    ldr r1, [r6, #0x30]
    str r1, [r0, #0x14]
    ldr r1, [r6, #0x38]
    str r1, [r0, #0x18]
    ldr r1, [r6, #0x48]
    strh r1, [r0, #0x1c]
    ldr r1, [r6, #0x4c]
    strh r1, [r0, #0x1e]
    ldrh r1, [r6, #0x52]
    strh r1, [r0, #0x20]
    ldrh r1, [r6, #0x56]
    strh r1, [r0, #0x22]
    ldrb r1, [r6, #0x5c]
    strb r1, [r0, #0x24]
    ldrb r1, [r6, #0x58]
    strb r1, [r0, #0x25]
    ldrb r1, [r6, #0x59]
    strb r1, [r0, #0x26]
    ldrb r1, [r6, #0x5d]
    strb r1, [r0, #0x27]
    ldrb r1, [r6, #0x5a]
    strb r1, [r0, #0x28]
    ldrb r1, [r6, #0x5b]
    strb r1, [r0, #0x29]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CUtilGame::snapshotEventPacket(u8 *dst, u8 playState)
{
    MI_CpuCopy8(&this->matchPlayState, dst, 10);
    dst[0] = playState;
}
