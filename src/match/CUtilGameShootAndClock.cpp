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
extern u8 gTeamTacticsModeArray[];
extern u8 gFieldEnvGoalZ[];
extern u8 gFieldEnvShootLines[];
extern u8 gFieldEnvShootParamA[];
extern u8 gGoalAreaBounds[];
extern u8 gMatchHudFlagA[];
extern u8 gMatchHudFlagB[];
extern u8 gMatchHudFlagC[];
extern u8 gMatchHudFlagD[];
extern u8 gPlayScreenCtx[];
extern u8 gShootChainStrA[];
extern u8 gShootChainStrB[];
extern u8 gShootChainStrC[];
extern u8 gShootChainStrD[];
extern u8 gShootChainStrE[];
extern u8 gShootChainStrF[];
extern u8 gSpecialRuleCtxA[];
extern u8 gSpecialRuleCtxB[];
extern u8 gTeamTacticsTable[];

extern "C" {
void _ZN4Unit16addSpCmdUseCountEthPh(void);
void _ZN9CUtilGame17setBallBounceFlagEi(void);
void _ZN9CUtilGame19setCommandPauseFlagEii(void);
void _Z21SetTeamTacticsModeRawPvii(void);
void _Z10IsUserTeami(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z16AngleToDirectiont(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z16UnitHasWaypointsPK4Unit(void);
void _Z17IsBattleRuleTimedPv(void);
void _Z18CalcStepAngleDeltaP8FieldPosS0_t(void);
void _Z18ClampAngleDiffStepPttt(void);
void _Z18FindActiveUnitByNoti(void);
void _Z18GetBattleRuleFlagAPv(void);
void _Z18GetBattleRuleFlagBPv(void);
void _Z18GetBattleRuleFlagCPv(void);
void _Z18GetBattleRuleFlagDPv(void);
void _Z18IsAngleWithinRangettt(void);
void _Z18IsPointInFieldRectPK9FieldRectll(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z20SetMatchCameraTargetii(void);
void _Z20UpdateMatchCameraPanii(void);
void _Z21ClampAngleToHalfRanget(void);
void _Z21ClampPosToFieldBoundsPlS_(void);
void _Z21IsMatchCameraInvertedv(void);
void _Z21NotifyPlayScreenEventi(void);
void _Z22CheckMatchSpecialRuleAPv(void);
void _Z22CheckMatchSpecialRuleBPvi(void);
void _Z22NotifyPlayScreenShootAi(void);
void _Z22NotifyPlayScreenShootBi(void);
void _Z22StartShootSoundEffectAi(void);
void _Z22StartShootSoundEffectBi(void);
void _Z23GetBattleRuleGoalTargetPv(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _Z23GetTeamCurrentGoalScorei(void);
void _Z23GetUnitEquipmentStatModP4Uniti(void);
void _Z24UpdatePlayScreenHudTimeri(void);
void _Z26SetPlayScreenFieldOverlayAi(void);
void _Z26SetPlayScreenFieldOverlayBi(void);
void _Z26SetPlayScreenFieldOverlayCi(void);
void _Z27TriggerPlayScreenGoalBanneri(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink11getTeamInfoEi(void);
void _ZN11CLogicThink12isMiniBattleEv(void);
void _ZN11CLogicThink13getTeamRosterEi(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN11CLogicThink17getTacticsCmdInfoEm(void);
void _ZN11CLogicThink17getTeamMatchStatsEi(void);
void _ZN11CLogicThink17updateUnitStaminaEP4Unit(void);
void _ZN11CLogicThink18getMatchRuleConfigEv(void);
void _ZN11CLogicThink19swapTeamRosterSlotsEiii(void);
void _ZN11CLogicThink20getCurrentBattleInfoEv(void);
void _ZN11CLogicThink21getSpecialMatchRuleIdEv(void);
void _ZN11CLogicThink22getUnitStatBonusByRuleEP4Uniti(void);
void _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit(void);
void _ZN11STeamRoster9getUnitNoEi(void);
void _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit(void);
void _ZN13STacticsState10getTeamIdxEv(void);
void _ZN14BattleRuleInfo16getConditionTypeEi(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN4Unit10getDefenseEv(void);
void _ZN4Unit10getDribbleEv(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit11getSaveDataEv(void);
void _ZN4Unit12getCurrentStEv(void);
void _ZN4Unit12getCurrentTpEv(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit12isGoalkeeperEv(void);
void _ZN4Unit12setCurrentStEs(void);
void _ZN4Unit12setCurrentTpEs(void);
void _ZN4Unit12setDirectionEhi(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN4Unit14isActionLockedEv(void);
void _ZN4Unit15isFieldFlag4000Ev(void);
void _ZN4Unit6canActEv(void);
void _ZN4Unit7getGutsEv(void);
void _ZN4Unit7getLuckEv(void);
void _ZN4Unit7getPassEv(void);
void _ZN4Unit8getMaxStEv(void);
void _ZN4Unit8getMaxTpEv(void);
void _ZN4Unit8getShootEv(void);
void _ZN4Unit8getSpeedEv(void);
void _ZN6Random5RandBEm(void);
void _ZN7CConfig8getParamEPKc(void);
void _ZN9CUtilGame10setPkPhaseEi(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame14resetMatchSlotEv(void);
void _ZN9CUtilGame14setFieldScrollEii(void);
void _ZN9CUtilGame14setMatchActiveEi(void);
void _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence(void);
void _ZN9CUtilGame15setPkActiveTeamEi(void);
void _ZN9CUtilGame16calcUnitKickStatEP4Unit(void);
void _ZN9CUtilGame16getFieldAreaRectEi(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16getUnitPassRangeEP4Unit(void);
void _ZN9CUtilGame16isCutsceneActiveEv(void);
void _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl(void);
void _ZN9CUtilGame16stopUnitMovementEP4Unit(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17getCurrentPkStateEP8SPkState(void);
void _ZN9CUtilGame17isMatchHudVisibleEv(void);
void _ZN9CUtilGame17isMiniMatchActiveEv(void);
void _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame17updatePkTurnStateEv(void);
void _ZN9CUtilGame18calcExactCoordDistEllll(void);
void _ZN9CUtilGame18getEventPacketDataEi(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame19setMatchClockFrozenEh(void);
void _ZN9CUtilGame18setShootChainBonusEs(void);
void _ZN9CUtilGame19calcApproxCoordDistEllll(void);
void _ZN9CUtilGame19getMatchActionTimerEv(void);
void _ZN9CUtilGame19getTacticsStatBonusEP4Uniti(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame19onMatchClockStartedEv(void);
void _ZN9CUtilGame20allocNextEventRecordEi(void);
void _ZN9CUtilGame20resetPassTargetStateEv(void);
void _ZN9CUtilGame20updateMatchClockStepEv(void);
void _ZN9CUtilGame20updateMatchHudStateAEv(void);
void _ZN9CUtilGame20updateMatchHudStateBEv(void);
void _ZN9CUtilGame21getActiveTacticsStateEv(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21hasActiveShootOrEventEii(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame22isEncountCheckDisabledEv(void);
void _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN9CUtilGame23updateMatchHalfEndCheckEv(void);
void _ZN9CUtilGame24applyEncountCommandCostsEP13EncountRecord(void);
void _ZN9CUtilGame24checkMatchEventTriggersAEv(void);
void _ZN9CUtilGame24getAntiShootRecordBeforeEi(void);
void _ZN9CUtilGame24updateShootChainSequenceEv(void);
void _ZN9CUtilGame25getCurrentAntiShootRecordEv(void);
void _ZN9CUtilGame26selectCpuAntiShootDecisionEP4Unit(void);
void _fadd(void);
void _ffix(void);
void _ffixu(void);
void _fflt(void);
void _ffltu(void);
void _fgr(void);
void _fmul(void);
void _fsub(void);
void _s32_div_f(void);
}

#ifdef NONMATCHING
void CUtilGame::updateSetPieceAutoKickA(void)
{

}
#else
asm void CUtilGame::updateSetPieceAutoKickA(void)
{
    stmfd sp!, {r0, r1, r2, r3}
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r9, r0
    mov r0, r1
    ldr r6, [sp, #0x30]
    ldr r5, [sp, #0x34]
    bl _Z16GetUnitPitchSideP4Unit
    mov r8, r0
    mov r0, r9
    mov r1, #9
    mov r4, #0
    bl _ZN9CUtilGame16getFieldAreaRectEi
    movs r7, r0
    beq f0_L0
    ldr r1, [sp, #0x28]
    ldr r2, [sp, #0x2c]
    bl _Z18IsPointInFieldRectPK9FieldRectll
    cmp r0, #0
    bne f0_L0
    mov r4, #1
    add r0, sp, #0x28
    add r1, sp, #0x2c
    mov r2, r7
    mov r3, r4
    bl _Z21ClampAngleToHalfRanget
f0_L0:
    mov r0, r9
    mov r1, r8
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r7, r0
    ldr r1, [sp, #0x2c]
    mov r0, r9
    mov r2, r7
    mov r3, r8
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    bne f0_L1
    cmp r6, #0
    cmpne r5, #0
    ldrne r0, [sp, #0x28]
    strne r0, [r6]
    ldrne r0, [sp, #0x2c]
    strne r0, [r5]
    mov r0, #1
    cmp r4, #0
    movne r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    add sp, sp, #0x10
    bx lr
f0_L1:
    cmp r6, #0
    cmpne r5, #0
    ldrne r0, [sp, #0x28]
    strne r0, [r6]
    strne r7, [r5]
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    add sp, sp, #0x10
    bx lr
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateSetPieceAutoKickB(void)
{

}
#else
asm void CUtilGame::updateSetPieceAutoKickB(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #8
    mov r4, r0
    ldr r0, [r1, #0x48]
    mov r6, r2
    mov r7, r3
    bl _Z7GetUniti
    mov r5, r0
    mov r0, r4
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #8
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r5, #0
    addeq sp, sp, #8
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r6, #8
    addls pc, pc, r6, lsl #2
    b f1_L4
f1_L0:
    b f1_L4
    b f1_L4
    b f1_L4
    b f1_L4
    b f1_L3
    b f1_L4
    b f1_L1
    b f1_L4
    b f1_L3
f1_L1:
    mov r0, r5
    bl _Z14GetUnitTeamIdxP4Unit
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r6, r0
    mov r0, r4
    mov r1, r6
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x20]
    mov r5, r0
    str r1, [sp, #4]
    add r2, sp, #0
    mov r0, r4
    mov r1, r6
    str r7, [sp]
    bl _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
    cmp r0, #0
    bne f1_L2
    ldr r1, [sp, #0x20]
    mov r0, r4
    mov r2, r5
    mov r3, r6
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq f1_L4
f1_L2:
    add sp, sp, #8
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f1_L3:
    add sp, sp, #8
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f1_L4:
    mov r0, #1
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isSetPieceAutoKickReady(void)
{
    return FALSE;
}
#else
asm BOOL CUtilGame::isSetPieceAutoKickReady(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r4, pc}
    mov r0, r4
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    movs r1, r0
    ldmeqfd sp!, {r4, pc}
    mov r0, r4
    bl _ZN9CUtilGame24applyEncountCommandCostsEP13EncountRecord
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateSetPieceAutoKickC(void)
{

}
#else
asm void CUtilGame::updateSetPieceAutoKickC(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r5, r0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r5
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    movs r5, r0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsb r0, [r5, #0xc]
    bl _Z7GetUniti
    ldrsh r1, [r5, #8]
    ldr r5, =gLogicThink
    mov r7, r0
    mov r0, r5
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r6, r0
    cmp r7, #0
    beq f3_L0
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    mov r4, r0
f3_L0:
    cmp r7, #0
    cmpne r6, #0
    cmpne r4, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r7, #0
    cmpne r6, #0
    beq f3_L1
    mov r0, r7
    bl _ZN4Unit15isFieldFlag4000Ev
    cmp r0, #0
    bne f3_L1
    mov r0, r7
    bl _ZN4Unit12getCurrentTpEv
    mov r5, r0
    mov r0, r6
    mov r1, r7
    bl _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
    sub r0, r5, r0
    mov r1, r0, lsl #0x10
    mov r0, r7
    mov r1, r1, asr #0x10
    bl _ZN4Unit12setCurrentTpEs
f3_L1:
    cmp r6, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrb r0, [r6]
    cmp r0, #7
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r4, #0
    ldrneh r0, [r4, #4]
    addne r0, r0, #1
    strneh r0, [r4, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateSetPieceAutoKickD(void)
{

}
#else
asm void CUtilGame::updateSetPieceAutoKickD(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r5, r0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r5
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    movs r5, r0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsb r0, [r5, #0xd]
    bl _Z7GetUniti
    ldrsh r1, [r5, #0xa]
    ldr r5, =gLogicThink
    mov r7, r0
    mov r0, r5
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r6, r0
    cmp r7, #0
    beq f4_L0
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    mov r4, r0
f4_L0:
    cmp r7, #0
    cmpne r6, #0
    cmpne r4, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r7, #0
    cmpne r6, #0
    beq f4_L1
    mov r0, r7
    bl _ZN4Unit15isFieldFlag4000Ev
    cmp r0, #0
    bne f4_L1
    mov r0, r7
    bl _ZN4Unit12getCurrentTpEv
    mov r5, r0
    mov r0, r6
    mov r1, r7
    bl _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
    sub r0, r5, r0
    mov r1, r0, lsl #0x10
    mov r0, r7
    mov r1, r1, asr #0x10
    bl _ZN4Unit12setCurrentTpEs
f4_L1:
    cmp r6, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrb r0, [r6]
    cmp r0, #8
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r4, #0
    ldrneh r0, [r4, #6]
    addne r0, r0, #1
    strneh r0, [r4, #6]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::resetSetPieceAutoKick(void)
{

}
#else
asm void CUtilGame::resetSetPieceAutoKick(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    movs r5, r0
    ldmeqfd sp!, {r4, r5, r6, pc}
    bl _ZN13STacticsState10getTeamIdxEv
    ldr r6, =gLogicThink
    mov r1, r0
    mov r0, r6
    bl _ZN11CLogicThink11getTeamInfoEi
    mov r4, r0
    mov r0, r5
    bl _ZN9CUtilGame19getTacticsStatBonusEP4Uniti
    mov r5, r0
    mov r0, r6
    mov r1, r5
    bl _ZN11CLogicThink17getTacticsCmdInfoEm
    cmp r0, #0
    cmpne r5, #0
    ldrneb r1, [r4, #0x43]
    ldrneh r0, [r0, #4]
    subne r0, r1, r0
    strneb r0, [r4, #0x43]
    moveq r0, #0
    streqb r0, [r4, #0x43]
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::getMatchActionTimer(void)
{
    return 0;
}
#else
asm int CUtilGame::getMatchActionTimer(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r1, =gGameData
    mov r6, r0
    ldrb r5, [r1, #0x8f]
    mov r4, #0
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    mov r0, r6
    beq f6_L1
    mov r1, r4
    mov r5, #1
    bl _ZN9CUtilGame20updateMatchClockStepEv
    cmp r0, #0
    bne f6_L0
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame20updateMatchClockStepEv
    cmp r0, #0
    moveq r5, r4
f6_L0:
    mov r0, #1
    cmp r5, #0
    moveq r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
f6_L1:
    mov r1, r5
    bl _ZN9CUtilGame24checkMatchEventTriggersAEv
    cmp r5, #0xf
    mov r4, r0
    mov r5, #1
    beq f6_L3
    mov r0, r6
    mov r6, #0
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    beq f6_L2
    cmp r4, #0xf
    moveq r6, r5
f6_L2:
    cmp r6, #0
    moveq r5, #0
f6_L3:
    mov r0, #1
    cmp r5, #0
    moveq r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isPkFinished(void)
{
    return FALSE;
}
#else
asm BOOL CUtilGame::isPkFinished(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    bl _ZN9CUtilGame19getMatchActionTimerEv
    mov r4, r0
    mov r5, #0
    mov r0, r6
    mov r1, r5
    mov r2, r4
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r6
    mov r2, r4
    mov r1, #1
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    movne r0, #2
    ldmnefd sp!, {r4, r5, r6, pc}
    cmp r4, #0
    movne r5, #3
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchClockStep(void)
{

}
#else
asm void CUtilGame::updateMatchClockStep(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x18
    mov r5, r1
    mov r6, r0
    mov r0, r5
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r4, r0
    add r1, sp, #0
    mov r0, r6
    bl _ZN9CUtilGame17getCurrentPkStateEP8SPkState
    ldr r1, [sp, #8]
    cmp r1, #0
    addle sp, sp, #0x18
    movle r0, #0
    ldmlefd sp!, {r4, r5, r6, pc}
    sub r0, r1, #1
    rsb r2, r0, #5
    add r0, sp, #0xc
    ldr r0, [r0, r4, lsl #2]
    cmp r1, #6
    movge r2, #1
    cmp r0, #0
    add r0, sp, #0
    ldr r1, [r0, r4, lsl #2]
    subne r2, r2, #1
    ldr r0, [r0, r5, lsl #2]
    add r1, r2, r1
    cmp r1, r0
    movlt r0, #1
    movge r0, #0
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchHalfEndCheck(void)
{

}
#else
asm void CUtilGame::updateMatchHalfEndCheck(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r8, r0
    ldr r0, =gLogicThink
    mov r7, r1
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    mov r4, r0
    mov r0, r7
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r6, r0
    mov r0, r4
    mov r1, r7
    bl _Z23GetBattleRuleGoalTargetPv
    mov r5, r0
    mov r0, r4
    mov r1, r7
    bl _ZN14BattleRuleInfo16getConditionTypeEi
    cmp r0, #1
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r7
    bl _Z23GetTeamCurrentGoalScorei
    mov r4, r0
    mov r0, r6
    bl _Z23GetTeamCurrentGoalScorei
    add r0, r5, r0
    cmp r4, r0
    movge r0, #1
    ldmgefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame20updateMatchClockStepEv
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::hasActiveShootOrEvent(int arg1, int arg2)
{
    (void)arg1; (void)arg2;
    return FALSE;
}
#else
asm BOOL CUtilGame::hasActiveShootOrEvent(int arg1, int arg2)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r8, r1
    mov r9, r0
    mov r0, r8
    mov r7, r2
    mov r10, #1
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r4, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    mov r1, r8
    mov r5, r0
    bl _Z23GetBattleRuleGoalTargetPv
    ldr r1, =gGameData
    mov r6, r0
    ldrb r0, [r1, #0x9d]
    cmp r0, #0
    beq f10_L0
    cmp r8, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L0:
    mov r0, r9
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    beq f10_L1
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame20updateMatchClockStepEv
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L1:
    cmp r7, #0
    ldrneb r0, [r5, #0xf]
    cmpne r0, #0
    beq f10_L4
    cmp r0, #1
    beq f10_L2
    cmp r0, #2
    beq f10_L3
    b f10_L4
f10_L2:
    cmp r8, #0
    bne f10_L4
    mov r0, r9
    mov r1, r10
    mov r2, r7
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    bne f10_L4
    mov r0, r10
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L3:
    cmp r8, #1
    bne f10_L4
    mov r0, r9
    mov r2, r7
    mov r1, #0
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L4:
    mov r0, r5
    mov r1, r8
    bl _ZN14BattleRuleInfo16getConditionTypeEi
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b f10_L11
f10_L5:
    b f10_L6
    b f10_L8
    b f10_L11
    b f10_L11
    b f10_L11
    b f10_L11
    b f10_L9
    b f10_L7
    b f10_L10
f10_L6:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L7:
    cmp r7, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r5
    mov r1, r4
    bl _ZN14BattleRuleInfo16getConditionTypeEi
    cmp r0, #7
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r9
    mov r1, r4
    mov r2, r7
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    moveq r0, #1
    movne r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L8:
    cmp r7, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    beq f10_L11
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L9:
    mov r0, r8
    bl _Z23GetTeamCurrentGoalScorei
    mov r5, r0
    mov r0, r4
    bl _Z23GetTeamCurrentGoalScorei
    add r0, r6, r0
    cmp r5, r0
    movge r0, #1
    ldmgefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame20updateMatchClockStepEv
    cmp r0, #0
    beq f10_L11
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L10:
    add r0, r9, r8, lsl #1
    add r0, r0, #0x200
    ldrh r0, [r0, #0xe8]
    cmp r0, r6
    movge r0, #1
    ldmgefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
f10_L11:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::checkMatchEventTriggersA(void)
{

}
#else
asm void CUtilGame::checkMatchEventTriggersA(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r5, r1
    sub r2, r5, #2
    mov r6, r0
    cmp r2, #0xc
    mov r4, #0
    bhi f11_L0
    ldr r0, =0x00001249
    mov r1, #1
    tst r0, r1, lsl r2
    movne r4, r1
f11_L0:
    mov r7, #0
    mov r0, r6
    mov r1, r7
    mov r2, r7
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    bne f11_L1
    mov r0, r6
    mov r2, r7
    mov r1, #1
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r0, #0
    beq f11_L2
f11_L1:
    mov r0, #0xf
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f11_L2:
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    mov r7, r0
    cmp r5, #0xf
    addls pc, pc, r5, lsl #2
    b f11_L15
f11_L3:
    b f11_L4
    b f11_L5
    b f11_L5
    b f11_L4
    b f11_L6
    b f11_L6
    b f11_L4
    b f11_L9
    b f11_L9
    b f11_L4
    b f11_L10
    b f11_L10
    b f11_L4
    b f11_L13
    b f11_L13
    b f11_L14
f11_L4:
    mov r0, r5
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f11_L5:
    bl _Z18GetBattleRuleFlagAPv
    cmp r0, #0
    movne r0, #3
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
f11_L6:
    mov r0, r6
    mov r1, #0
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    bne f11_L7
    mov r0, r6
    mov r1, #1
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    beq f11_L8
f11_L7:
    cmp r4, #0
    movne r0, #0xf
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
f11_L8:
    mov r0, r7
    bl _Z18GetBattleRuleFlagBPv
    cmp r0, #0
    movne r0, #6
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
f11_L9:
    mov r0, r7
    bl _Z18GetBattleRuleFlagCPv
    cmp r0, #0
    movne r0, #9
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
f11_L10:
    mov r0, r6
    mov r1, #0
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    bne f11_L11
    mov r0, r6
    mov r1, #1
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    beq f11_L12
f11_L11:
    cmp r4, #0
    movne r0, #0xf
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
f11_L12:
    mov r0, r7
    bl _Z18GetBattleRuleFlagDPv
    cmp r0, #0
    movne r0, #0xc
    moveq r0, #0xf
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f11_L13:
    mov r0, #0xf
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f11_L14:
    mov r0, r5
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f11_L15:
    add r0, r5, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::checkMatchEventTriggersB(void)
{

}
#else
asm void CUtilGame::checkMatchEventTriggersB(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r5, =gLogicThink
    mov r4, r0
    mov r0, r5
    bl _Z23GetUnitEquipmentStatModP4Uniti
    mov r6, r0
    mov r0, r5
    bl _ZN11CLogicThink18getMatchRuleConfigEv
    ldrb r0, [r0, #0xe]
    cmp r0, #2
    bne f12_L0
    mov r0, r6
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r6, r0
f12_L0:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #0xa
    bgt f12_L13
    cmp r0, #0
    addge pc, pc, r0, lsl #2
    b f12_L13
f12_L1:
    b f12_L13
    b f12_L2
    b f12_L13
    b f12_L13
    b f12_L4
    b f12_L13
    b f12_L13
    b f12_L8
    b f12_L13
    b f12_L13
    b f12_L9
    b f12_L13
f12_L2:
    mov r0, r4
    mov r1, #8
f12_L3:
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r6
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r1, r0
    mov r0, r4
    b f12_L15
f12_L4:
    mov r0, r4
    mov r1, #0
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    bne f12_L5
    mov r0, r4
    mov r1, #1
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    beq f12_L6
f12_L5:
    mov r0, r4
    mov r1, #0xc
    b f12_L7
f12_L6:
    mov r0, r4
    mov r1, #9
f12_L7:
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r4
    mov r1, r6
    b f12_L15
f12_L8:
    mov r0, r4
    mov r1, #0xa
    b f12_L3
f12_L9:
    mov r0, r4
    mov r1, #0
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    bne f12_L10
    mov r0, r4
    mov r1, #1
    bl _ZN9CUtilGame23updateMatchHalfEndCheckEv
    cmp r0, #0
    beq f12_L11
f12_L10:
    mov r0, r4
    mov r1, #0xc
    b f12_L12
f12_L11:
    mov r0, r4
    mov r1, #0xb
f12_L12:
    bl _ZN9CUtilGame17setMatchPlayStateEh
    b f12_L14
f12_L13:
    mov r0, r4
    mov r1, #0xc
    bl _ZN9CUtilGame17setMatchPlayStateEh
f12_L14:
    mov r0, r4
    mov r1, #0
f12_L15:
    bl _ZN9CUtilGame15setPkActiveTeamEi
    ldr r1, =gGameData
    ldr r3, [r4, #0x1c4]
    ldr r2, [r1, #4]
    mov r0, r4
    add r2, r3, r2
    str r2, [r4, #0x1c4]
    ldrb r1, [r1, #0x8f]
    add r1, r1, #1
    bl _ZN9CUtilGame24checkMatchEventTriggersAEv
    mov r5, r0
    cmp r5, #0xc
    bne f12_L16
    mov r0, r4
    mov r1, #0
    bl _ZN9CUtilGame15setPkActiveTeamEi
f12_L16:
    cmp r5, #0xf
    bne f12_L17
    mov r0, r4
    mov r1, #0xc
    bl _ZN9CUtilGame17setMatchPlayStateEh
f12_L17:
    mov r0, #0x38
    bl _Z27TriggerPlayScreenGoalBanneri
    mov r0, r4
    bl _ZN9CUtilGame20resetPassTargetStateEv
    mov r0, r4
    mov r1, #1
    bl _ZN9CUtilGame10setPkPhaseEi
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::clearMatchEventFlagA(void)
{

}
#else
asm void CUtilGame::clearMatchEventFlagA(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink18getMatchRuleConfigEv
    mov r4, r0
    mov r0, r5
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, pc}
    ldrh r0, [r4, #0x10]
    tst r0, #0x100
    moveq r0, #1
    movne r0, #0
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isMatchEventFlagASet(void)
{
    return FALSE;
}
#else
asm BOOL CUtilGame::isMatchEventFlagASet(void)
{
    stmfd sp!, {r3, lr}
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink18getMatchRuleConfigEv
    ldrh r0, [r0, #0x1e]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateSpecialMatchConditionA(void)
{

}
#else
asm void CUtilGame::updateSpecialMatchConditionA(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r0, r1, lsl #1
    mov r5, r2
    bl _fflt
    mov r4, r0
    mov r0, #0x29
    bl _ZN6Random5RandBEm
    add r0, r0, #0x50
    bl _ffltu
    mov r1, r0
    ldr r0, =0x3C23D70A
    bl _fmul
    mov r1, r0
    mov r0, r4
    bl _fmul
    bl _ffixu
    mov r0, r0, lsl #0x10
    cmp r5, #0
    mov r5, r0, lsr #0x10
    movne r0, r5, lsl #0xf
    ldr r4, =gLogicThink
    movne r5, r0, lsr #0x10
    mov r0, r4
    bl _Z22StartShootSoundEffectAi
    cmp r5, r0
    bls f15_L0
    mov r0, r4
    bl _Z22StartShootSoundEffectAi
    mov r0, r0, lsl #0x10
    mov r5, r0, lsr #0x10
f15_L0:
    mov r0, r5
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateSpecialMatchConditionB(void)
{

}
#else
asm void CUtilGame::updateSpecialMatchConditionB(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r0, r1
    mov r6, r2
    bl _fflt
    mov r4, #0x3f000000
    mov r1, r0
    mov r0, r4
    bl _fmul
    add r1, r4, #0x2f00000
    mov r5, r0
    bl _fgr
    mov r0, #0x29
    addhi r5, r4, #0x2f00000
    bl _ZN6Random5RandBEm
    add r0, r0, #0x50
    bl _ffltu
    mov r1, r0
    ldr r0, =0x3C23D70A
    bl _fmul
    mov r1, r0
    mov r0, r5
    bl _fmul
    bl _ffixu
    mov r0, r0, lsl #0x10
    mov r5, r0, lsr #0x10
    cmp r6, #0
    movne r0, r5, lsl #0xf
    ldr r4, =gLogicThink
    movne r5, r0, lsr #0x10
    mov r0, r4
    bl _Z22StartShootSoundEffectBi
    cmp r5, r0
    bls f16_L0
    mov r0, r4
    bl _Z22StartShootSoundEffectBi
    mov r0, r0, lsl #0x10
    mov r5, r0, lsr #0x10
f16_L0:
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isSpecialRuleFlagA(void)
{
    return TRUE;
}
#else
asm BOOL CUtilGame::isSpecialRuleFlagA(void)
{
    stmfd sp!, {r3, lr}
    ldr r0, =gSpecialRuleCtxA
    bl _Z22CheckMatchSpecialRuleAPv
    mov r0, #1
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isSpecialRuleFlagB(void)
{
    return FALSE;
}
#else
asm BOOL CUtilGame::isSpecialRuleFlagB(void)
{
    stmfd sp!, {r3, lr}
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink21getSpecialMatchRuleIdEv
    movs r1, r0
    moveq r0, #0
    ldmeqfd sp!, {r3, pc}
    ldr r0, =gSpecialRuleCtxB
    bl _Z22CheckMatchSpecialRuleBPvi
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::addTeamMatchFlags(int teamIdx, u16 mask)
{
    this->teamMatchFlags[teamIdx] |= mask;
}
#else
asm void CUtilGame::addTeamMatchFlags(int teamIdx, u16 mask)
{
    add r12, r0, #0x2e4
    mov r3, r1, lsl #1
    ldrh r1, [r12, r3]
    mov r0, r2, lsl #0x10
    orr r0, r1, r0, lsr #16
    strh r0, [r12, r3]
    bx lr
}
#endif

#ifdef NONMATCHING
void CUtilGame::removeTeamMatchFlags(int teamIdx, u16 mask)
{
    this->teamMatchFlags[teamIdx] &= (u16)~mask;
}
#else
asm void CUtilGame::removeTeamMatchFlags(int teamIdx, u16 mask)
{
    stmfd sp!, {r3, lr}
    ldr r3, =0x0000FFFF
    add lr, r0, #0x2e4
    mov r12, r1, lsl #1
    eor r0, r2, r3
    ldrh r1, [lr, r12]
    mov r0, r0, lsl #0x10
    and r0, r1, r0, lsr #16
    strh r0, [lr, r12]
    ldmfd sp!, {r3, pc}
}
#endif

BOOL CUtilGame::hasTeamMatchFlags(int teamIdx, u16 mask)
{
    return (this->teamMatchFlags[teamIdx] & mask) != 0;
}

BOOL CUtilGame::isPkKeeperGuaranteedSave(int teamIdx)
{
    return hasTeamMatchFlags(teamIdx, 1);
}

BOOL CUtilGame::isTeamKeeperEnabled(int teamIdx)
{
    return gLogicThink.getCurrentBattleInfo()->isTeamKeeperRequired(teamIdx);
}

#ifdef NONMATCHING
int CUtilGame::getActiveGoalSideMode(void)
{
    return 1;
}
#else
asm int CUtilGame::getActiveGoalSideMode(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r1, #1
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    mov r4, r0
    mov r0, r6
    mov r1, #0
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    mov r5, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    cmp r4, #0
    cmpeq r5, #0
    bne f24_L0
    ldrb r1, [r0, #4]
    mov r0, r6
    bl _ZN9CUtilGame16getTeamPitchSideEi
    cmp r0, #1
    moveq r0, #0xa
    movne r0, #0xb
    ldmfd sp!, {r4, r5, r6, pc}
f24_L0:
    cmp r4, #0
    beq f24_L1
    cmp r5, #0
    moveq r0, #0xa
    ldmeqfd sp!, {r4, r5, r6, pc}
f24_L1:
    cmp r4, #0
    bne f24_L2
    cmp r5, #0
    movne r0, #0xb
    ldmnefd sp!, {r4, r5, r6, pc}
f24_L2:
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isMatchRuleTimeLimitEnabled(void)
{
    return FALSE;
}
#else
asm BOOL CUtilGame::isMatchRuleTimeLimitEnabled(void)
{
    stmfd sp!, {r3, lr}
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    bl _Z17IsBattleRuleTimedPv
    ldmfd sp!, {r3, pc}
}
#endif

void CUtilGame::setTeamGoalFlag(int teamIdx, u8 val)
{
    this->teamGoalFlags[teamIdx] = val;
}

#ifdef NONMATCHING
void CUtilGame::onGoalScoreUpdated(int teamIdx)
{
    (void)teamIdx;
}
#else
asm void CUtilGame::onGoalScoreUpdated(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    ldr r0, [r5, #0x198]
    mov r4, r1
    ldr r1, [r0]
    ldr r1, [r1, #0x14]
    blx r1
    cmp r0, #0
    addne r0, r5, r4
    ldrneb r0, [r0, #0x347]
    moveq r0, #0
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

void CUtilGame::setMatchTimerParam(int val)
{
    this->matchTimerParam = val;
}

#ifdef NONMATCHING
BOOL CUtilGame::copyTeamFormationOrder(int teamIdx, u8 *outBuf, int maxLen)
{
    (void)teamIdx; (void)outBuf; (void)maxLen;
    return FALSE;
}
#else
asm BOOL CUtilGame::copyTeamFormationOrder(int teamIdx, u8 *outBuf, int maxLen)
{
    stmfd sp!, {r4, lr}
    mov lr, #6
    cmp r3, #6
    mov r4, #1
    movlt lr, r3
    movlt r4, #0
    cmp lr, #0
    mov r12, #0
    ble f29_L1
    mov r3, #6
    mla r3, r1, r3, r0
f29_L0:
    add r0, r3, r12
    ldrb r0, [r0, #0x355]
    strb r0, [r2, r12]
    add r12, r12, #1
    cmp r12, lr
    blt f29_L0
f29_L1:
    mov r0, r4
    ldmfd sp!, {r4, pc}
}
#endif

u8 CUtilGame::getTeamTacticsMode(int teamIdx)
{
    return gTeamTacticsModeArray[(u8)teamIdx];
}

#ifdef NONMATCHING
void CUtilGame::setTeamTacticsMode(int teamIdx, int mode)
{
    (void)teamIdx; (void)mode;
}
#else
asm void CUtilGame::setTeamTacticsMode(int teamIdx, int mode)
{
    ldr r0, =gTeamTacticsTable
    ldr r12, =_Z21SetTeamTacticsModeRawPvii
    and r1, r1, #0xff
    and r2, r2, #0xff
    bx r12
}
#endif

int CUtilGame::getTeamEncountPower(int teamIdx)
{
    EncountRecord *rec = getCurrentEncountRecord();
    if (rec == NULL) {
        return 0;
    }
    Unit *atk = GetUnit(rec->attackerIds[0]);
    if (atk == NULL) {
        return 0;
    }
    if (teamIdx == atk->getTeamIdx()) {
        return rec->getAttackerPower();
    }
    return rec->getDefenderPower();
}

int CUtilGame::getTeamShootPower(int teamIdx)
{
    ShootRecord *rec = getCurrentShootRecord();
    if (rec == NULL) {
        return 0;
    }
    Unit *shooter = GetUnit(rec->shooterIdx);
    if (shooter == NULL) {
        return 0;
    }
    if (teamIdx == shooter->getTeamIdx()) {
        return rec->getShooterPower();
    }
    return rec->getKeeperPower();
}

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateA(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateA(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    ldr r1, =gLogicThink
    mov r5, #0
    ldr r7, [r1, #0x800]
    ldr r2, =0x000004EC
    mov r6, r0
    mov r0, r7
    mov r1, r5
    bl MI_CpuFill8
    ldr r0, [r6, #0x1c8]
    cmp r0, #0
    beq f34_L3
    mov r1, r7
    mov r2, #0x400
    bl MI_CpuCopy8
    mov r4, r7
    ldr r8, =0x00000FFF
    b f34_L2
f34_L0:
    ldr r0, [r4]
    cmp r0, #0
    beq f34_L1
    ldrsh r0, [r4, #4]
    bl _Z7GetUniti
    cmp r0, #0
    beq f34_L1
    bl _ZN4Unit12getRawUnitIdEv
    tst r0, #0x8000
    streqh r0, [r4, #4]
    andne r0, r0, r8
    orrne r0, r0, #0x4000
    strneh r0, [r4, #4]
f34_L1:
    add r5, r5, #1
    add r4, r4, #0x10
f34_L2:
    cmp r5, #0x40
    blt f34_L0
f34_L3:
    mov r8, #0
    ldr r0, =gLogicThink
    mov r1, r8
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    add r1, r7, #0x400
    mov r2, #0x20
    bl MI_CpuCopy8
    mov r4, #8
    mov r2, r4
    add r0, r6, #0x270
    add r1, r7, #0x420
    bl MI_CpuCopy8
    add r0, r7, #0x28
    add r1, r0, #0x400
    mov r2, r4
    add r0, r6, #0x1cc
    bl MI_CpuCopy8
    add r0, r6, #0x1d4
    add r1, r7, #0x430
    mov r2, r4
    bl MI_CpuCopy8
    add r1, r7, #0x38
    mov r2, r4
    add r0, r6, #0x1dc
    add r1, r1, #0x400
    bl MI_CpuCopy8
    add r0, r6, #0xda
    mov r4, #2
    add r0, r0, #0x200
    add r1, r7, #0x460
    mov r2, r4
    bl MI_CpuCopy8
    add r0, r6, #0x47
    add r1, r7, #0x62
    add r0, r0, #0x300
    add r1, r1, #0x400
    mov r2, r4
    bl MI_CpuCopy8
    add r0, r6, #0x49
    add r1, r7, #0x48
    mov r5, #0xc
    add r0, r0, #0x300
    add r1, r1, #0x400
    mov r2, r5
    bl MI_CpuCopy8
    add r0, r6, #0x55
    add r1, r7, #0x54
    mov r2, r5
    add r0, r0, #0x300
    add r1, r1, #0x400
    bl MI_CpuCopy8
    add r1, r7, #0x66
    mov r2, r4
    add r0, r6, #0x2d8
    add r1, r1, #0x400
    bl MI_CpuCopy8
    mov r10, #6
    ldr r1, [r6, #0x1c4]
    ldr r0, =gGameData
    str r1, [r7, #0x440]
    ldr r1, [r6, #0x370]
    mov r9, r8
    str r1, [r7, #0x444]
    ldrb r1, [r0, #0x98]
    mov r4, r10
    mov r5, r10
    strb r1, [r7, #0x464]
    ldrb r0, [r0, #0x99]
    strb r0, [r7, #0x465]
    b f34_L6
f34_L4:
    mov r0, r9
    bl _Z7GetUniti
    movs r6, r0
    beq f34_L5
    bl _ZN4Unit10getTeamIdxEv
    cmp r0, #1
    bne f34_L5
    mov r0, r6
    bl _ZN4Unit12getRawUnitIdEv
    mla r1, r8, r10, r7
    add r1, r1, #0x400
    strh r0, [r1, #0x68]
    mov r0, r6
    bl _ZN4Unit12getCurrentStEv
    mla r1, r8, r4, r7
    add r1, r1, #0x400
    strh r0, [r1, #0x6a]
    mov r0, r6
    bl _ZN4Unit12getCurrentTpEv
    mla r1, r8, r5, r7
    add r1, r1, #0x400
    add r8, r8, #1
    strh r0, [r1, #0x6c]
    cmp r8, #0x10
    beq f34_L7
f34_L5:
    add r9, r9, #1
f34_L6:
    cmp r9, #0x64
    blt f34_L4
f34_L7:
    ldr r5, =gLogicThink
    mov r4, #1
    ldrb r2, [r5, #0x849]
    mov r0, r5
    mov r1, r4
    strb r2, [r7, #0x4e8]
    bl _ZN11CLogicThink13getTeamRosterEi
    add r1, r7, #0xc8
    add r1, r1, #0x400
    mov r2, #0x20
    bl MI_CpuCopy8
    mov r0, r5
    mov r1, r4
    bl _ZN11CLogicThink11getTeamInfoEi
    ldrb r0, [r0, #0x43]
    strb r0, [r7, #0x4e9]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateB(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateB(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r8, r0
    ldr r1, [r8, #0x1c8]
    ldr r0, =gLogicThink
    cmp r1, #0
    ldr r7, [r0, #0x800]
    mov r6, #0
    beq f35_L3
    mov r0, r7
    mov r2, #0x400
    bl MI_CpuCopy8
    ldr r4, [r8, #0x1c8]
    mov r5, r6
    ldr r9, =0x00000FFF
    b f35_L2
f35_L0:
    ldr r0, [r4]
    cmp r0, #0
    beq f35_L1
    ldrsh r1, [r4, #4]
    and r0, r1, r9
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    tst r1, #0x4000
    orrne r0, r0, #0x8000
    mov r1, r6
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    ldrnesh r0, [r0, #0x94]
    strneh r0, [r4, #4]
f35_L1:
    add r5, r5, #1
    add r4, r4, #0x10
f35_L2:
    cmp r5, #0x40
    blt f35_L0
f35_L3:
    mov r9, #0
    ldr r0, =gLogicThink
    mov r1, r9
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    mov r1, r0
    add r0, r7, #0x400
    mov r2, #0x20
    bl MI_CpuCopy8
    mov r4, #8
    mov r2, r4
    add r0, r7, #0x420
    add r1, r8, #0x270
    bl MI_CpuCopy8
    add r0, r7, #0x28
    add r0, r0, #0x400
    add r1, r8, #0x1cc
    mov r2, r4
    bl MI_CpuCopy8
    add r0, r7, #0x430
    add r1, r8, #0x1d4
    mov r2, r4
    bl MI_CpuCopy8
    add r0, r7, #0x38
    mov r2, r4
    add r0, r0, #0x400
    add r1, r8, #0x1dc
    bl MI_CpuCopy8
    add r1, r8, #0xda
    mov r4, #2
    add r0, r7, #0x460
    add r1, r1, #0x200
    mov r2, r4
    bl MI_CpuCopy8
    add r0, r7, #0x62
    add r1, r8, #0x47
    add r0, r0, #0x400
    add r1, r1, #0x300
    mov r2, r4
    bl MI_CpuCopy8
    add r0, r7, #0x48
    add r1, r8, #0x49
    mov r5, #0xc
    add r0, r0, #0x400
    add r1, r1, #0x300
    mov r2, r5
    bl MI_CpuCopy8
    add r0, r7, #0x54
    add r1, r8, #0x55
    mov r2, r5
    add r0, r0, #0x400
    add r1, r1, #0x300
    bl MI_CpuCopy8
    add r0, r7, #0x66
    mov r2, r4
    add r0, r0, #0x400
    add r1, r8, #0x2d8
    bl MI_CpuCopy8
    ldr r0, [r7, #0x440]
    ldr r1, =gGameData
    str r0, [r8, #0x1c4]
    ldr r2, [r7, #0x444]
    mov r0, r8
    str r2, [r8, #0x370]
    ldrb r2, [r7, #0x464]
    strb r2, [r1, #0x98]
    ldrb r2, [r7, #0x465]
    strb r2, [r1, #0x99]
    bl _ZN9CUtilGame17updatePkTurnStateEv
    mov r10, #6
    mov r4, r10
    mov r5, r10
    b f35_L6
f35_L4:
    mla r0, r9, r5, r7
    add r0, r0, #0x400
    ldrh r0, [r0, #0x68]
    mov r1, r6
    bl _Z18FindActiveUnitByNoti
    movs r8, r0
    beq f35_L5
    mla r1, r9, r10, r7
    add r1, r1, #0x400
    ldrsh r1, [r1, #0x6a]
    bl _ZN4Unit12setCurrentStEs
    mla r0, r9, r4, r7
    add r0, r0, #0x400
    ldrsh r1, [r0, #0x6c]
    mov r0, r8
    bl _ZN4Unit12setCurrentTpEs
f35_L5:
    add r9, r9, #1
f35_L6:
    cmp r9, #0x10
    blt f35_L4
    ldr r0, =gLogicThink
    ldrb r3, [r7, #0x4e8]
    mov r2, r0
    mov r1, #1
    strb r3, [r2, #0x849]
    bl _ZN11CLogicThink13getTeamRosterEi
    mov r8, r0
    add r11, r7, #0xc8
    mov r9, #0
    mov r4, #1
    add r5, sp, #0
    b f35_L11
f35_L7:
    mov r0, r8
    mov r1, r9
    bl _ZN11STeamRoster9getUnitNoEi
    strh r0, [sp]
    mov r1, r9
    add r0, r11, #0x400
    bl _ZN11STeamRoster9getUnitNoEi
    strh r0, [sp, #2]
    ldrh r0, [sp]
    ldrh r1, [sp, #2]
    cmp r0, r1
    cmpne r0, #0
    cmpne r1, #0
    beq f35_L10
    mov r0, r8
    bl _ZN11CLogicThink22getUnitStatBonusByRuleEP4Uniti
    mov r3, r0
    cmp r3, #0xc
    blt f35_L10
    ldr r0, =gLogicThink
    mov r1, #1
    add r2, r9, #1
    bl _ZN11CLogicThink19swapTeamRosterSlotsEiii
    mov r10, r6
    b f35_L9
f35_L8:
    mov r0, r10, lsl #1
    ldrh r0, [r5, r0]
    mov r1, r6
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    strneb r4, [r0, #0x83]
    add r10, r10, #1
f35_L9:
    cmp r10, #2
    blt f35_L8
f35_L10:
    add r9, r9, #1
f35_L11:
    cmp r9, #0xb
    blt f35_L7
    ldr r0, =gLogicThink
    mov r1, #1
    bl _ZN11CLogicThink11getTeamInfoEi
    ldrb r1, [r7, #0x4e9]
    strb r1, [r0, #0x43]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateC(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateC(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    movs r7, r1
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r7
    bl _ZN4Unit11getSaveDataEv
    ldrb r4, [r0, #0x60]
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    ldr r6, =gLogicThink
    mov r1, r0
    mov r0, r6
    bl _ZN11CLogicThink11getTeamInfoEi
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsb r5, [r0, #0x36]
    mov r0, r6
    mov r1, r7
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    mov r6, r0
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, #0xb
    mul lr, r0, r1
    add r7, lr, #0xb
    cmp lr, r7
    mov r12, #0
    bge f36_L1
    ldr r2, =gFormationSlots
    mov r0, #0x88
f36_L0:
    mul r3, lr, r0
    ldrb r1, [r2, r3]
    cmp r6, r1
    ldreq r0, =gMatchHudFlagA
    ldreqsb r12, [r0, r3]
    beq f36_L1
    add lr, lr, #1
    cmp lr, r7
    blt f36_L0
f36_L1:
    add r0, r4, r5
    add r0, r12, r0
    mov r0, r0, lsl #0x10
    mov r4, r0, asr #0x10
    cmp r4, #0x64
    mov r0, #0x64
    movgt r4, #0x64
    bl _ZN6Random5RandBEm
    mov r0, r0, lsl #0x18
    mov r1, r0, asr #0x18
    mov r0, r4, lsl #0x18
    cmp r1, r0, asr #24
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateD(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateD(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    movs r7, r1
    mov r4, r0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq f37_L0
    mov r0, r4
    mov r1, r7
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
f37_L0:
    mov r0, r7
    bl _ZN4Unit11getSaveDataEv
    ldrb r4, [r0, #0x61]
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    ldr r6, =gLogicThink
    mov r1, r0
    mov r0, r6
    bl _ZN11CLogicThink11getTeamInfoEi
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsb r5, [r0, #0x37]
    mov r0, r6
    mov r1, r7
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    mov r6, r0
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, #0xb
    mul lr, r0, r1
    add r7, lr, #0xb
    cmp lr, r7
    mov r12, #0
    bge f37_L2
    ldr r2, =gFormationSlots
    mov r0, #0x88
f37_L1:
    mul r3, lr, r0
    ldrb r1, [r2, r3]
    cmp r6, r1
    ldreq r0, =gMatchHudFlagB
    ldreqsb r12, [r0, r3]
    beq f37_L2
    add lr, lr, #1
    cmp lr, r7
    blt f37_L1
f37_L2:
    add r0, r4, r5
    add r0, r12, r0
    mov r0, r0, lsl #0x10
    mov r4, r0, asr #0x10
    cmp r4, #0x64
    mov r0, #0x64
    movgt r4, #0x64
    bl _ZN6Random5RandBEm
    mov r0, r0, lsl #0x18
    mov r1, r0, asr #0x18
    mov r0, r4, lsl #0x18
    cmp r1, r0, asr #24
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateE(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateE(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    movs r7, r1
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r7
    bl _ZN4Unit11getSaveDataEv
    ldrb r4, [r0, #0x62]
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    ldr r6, =gLogicThink
    mov r1, r0
    mov r0, r6
    bl _ZN11CLogicThink11getTeamInfoEi
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsb r5, [r0, #0x38]
    mov r0, r6
    mov r1, r7
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    mov r6, r0
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, #0xb
    mul lr, r0, r1
    add r7, lr, #0xb
    cmp lr, r7
    mov r12, #0
    bge f38_L1
    ldr r2, =gFormationSlots
    mov r0, #0x88
f38_L0:
    mul r3, lr, r0
    ldrb r1, [r2, r3]
    cmp r6, r1
    ldreq r0, =gMatchHudFlagC
    ldreqsb r12, [r0, r3]
    beq f38_L1
    add lr, lr, #1
    cmp lr, r7
    blt f38_L0
f38_L1:
    add r0, r4, r5
    add r0, r12, r0
    mov r0, r0, lsl #0x10
    mov r4, r0, asr #0x10
    cmp r4, #0x64
    mov r0, #0x64
    movgt r4, #0x64
    bl _ZN6Random5RandBEm
    mov r0, r0, lsl #0x18
    mov r1, r0, asr #0x18
    mov r0, r4, lsl #0x18
    cmp r1, r0, asr #24
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::canUnitInterceptPassNow(Unit *unit)
{
    (void)unit;
    return FALSE;
}
#else
asm BOOL CUtilGame::canUnitInterceptPassNow(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    movs r7, r1
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r7
    bl _ZN4Unit11getSaveDataEv
    ldrb r4, [r0, #0x63]
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    ldr r6, =gLogicThink
    mov r1, r0
    mov r0, r6
    bl _ZN11CLogicThink11getTeamInfoEi
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsb r5, [r0, #0x39]
    mov r0, r6
    mov r1, r7
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    mov r6, r0
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, #0xb
    mul lr, r0, r1
    add r7, lr, #0xb
    cmp lr, r7
    mov r12, #0
    bge f39_L1
    ldr r2, =gFormationSlots
    mov r0, #0x88
f39_L0:
    mul r3, lr, r0
    ldrb r1, [r2, r3]
    cmp r6, r1
    ldreq r0, =gMatchHudFlagD
    ldreqsb r12, [r0, r3]
    beq f39_L1
    add lr, lr, #1
    cmp lr, r7
    blt f39_L0
f39_L1:
    add r0, r4, r5
    add r0, r12, r0
    mov r0, r0, lsl #0x10
    mov r4, r0, asr #0x10
    cmp r4, #0x64
    mov r0, #0x64
    movgt r4, #0x64
    bl _ZN6Random5RandBEm
    mov r0, r0, lsl #0x18
    mov r1, r0, asr #0x18
    mov r0, r4, lsl #0x18
    cmp r1, r0, asr #24
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateF(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateF(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r5, #0
    mov r8, r0
    mov r0, r1
    mov r1, r5
    mov r7, r2
    mov r6, r3
    bl _Z18FindActiveUnitByNoti
    movs r4, r0
    subeq r0, r5, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    bl _ZN4Unit12getCurrentTpEv
    mov r5, r0
    mov r0, r8
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    movne r0, r5
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    cmp r6, #0
    beq f40_L0
    cmp r6, #1
    beq f40_L1
f40_L0:
    mov r0, r5
    b f40_L2
f40_L1:
    mov r0, r4
    bl _ZN4Unit8getMaxTpEv
f40_L2:
    mul r1, r0, r7
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    mov r0, r3, lsl #0x10
    add r0, r5, r0, asr #16
    mov r1, r0, lsl #0x10
    mov r0, r4
    mov r5, r1, asr #0x10
    bl _ZN4Unit8getMaxTpEv
    cmp r5, #0
    movlt r5, #0
    cmp r5, r0
    movgt r5, r0
    mov r0, r4
    mov r1, r5
    bl _ZN4Unit12setCurrentTpEs
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateG(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateG(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r5, #0
    mov r8, r0
    mov r0, r1
    mov r1, r5
    mov r7, r2
    mov r6, r3
    bl _Z18FindActiveUnitByNoti
    movs r4, r0
    subeq r0, r5, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    bl _ZN4Unit12getCurrentStEv
    mov r5, r0
    mov r0, r8
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    movne r0, r5
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    cmp r6, #0
    beq f41_L0
    cmp r6, #1
    beq f41_L1
f41_L0:
    mov r0, r5
    b f41_L2
f41_L1:
    mov r0, r4
    bl _ZN4Unit8getMaxStEv
f41_L2:
    mul r1, r0, r7
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    mov r0, r3, lsl #0x10
    add r0, r5, r0, asr #16
    mov r1, r0, lsl #0x10
    mov r0, r4
    mov r5, r1, asr #0x10
    bl _ZN4Unit8getMaxStEv
    cmp r5, #0
    movlt r5, #0
    cmp r5, r0
    movgt r5, r0
    mov r0, r4
    mov r1, r5
    bl _ZN4Unit12setCurrentStEs
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateH(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateH(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r5, r1
    cmp r2, #0
    bne f42_L0
    mov r1, #6
    b f42_L1
f42_L0:
    mov r1, #1
f42_L1:
    bl _ZN9CUtilGame10setPkPhaseEi
    mov r0, r6
    mov r1, #0xf
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r4, #1
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame19setMatchClockFrozenEh
    cmp r5, #1
    mov r0, r6
    bne f42_L2
    mov r1, #0
    b f42_L3
f42_L2:
    mov r1, r4
f42_L3:
    bl _ZN9CUtilGame15setPkActiveTeamEi
    mov r0, #1
    strb r0, [r6, #0x32b]
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateShootBattleStateI(void)
{

}
#else
asm void CUtilGame::updateShootBattleStateI(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r7, r0
    mov r0, r1
    mov r1, #0
    mov r6, r2
    mov r5, r3
    bl _Z18FindActiveUnitByNoti
    movs r9, r0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    bl _ZN4Unit10getTeamIdxEv
    mov r8, r0
    mov r0, r7
    mov r1, r8
    bl _ZN9CUtilGame20allocNextEventRecordEi
    mov r4, r0
    ldrsh r2, [r9, #0x94]
    mov r0, r7
    mov r1, r8
    strh r2, [r4, #4]
    strb r8, [r4, #6]
    bl _ZN9CUtilGame16getTeamPitchSideEi
    strb r0, [r4, #7]
    cmp r6, #0
    bne f43_L0
    ldr r2, =gGameData
    ldr r1, =0x55555556
    ldrb r5, [r2, #0x8f]
    smull r0, r3, r1, r5
    strb r5, [r4, #8]
    add r3, r3, r5, lsr #31
    ldr r1, [r2]
    add r0, r3, r3, lsl #1
    str r1, [r4]
    add r0, r0, #1
    strb r0, [r4, #8]
    b f43_L8
f43_L0:
    cmp r6, #4
    addls pc, pc, r6, lsl #2
    b f43_L7
f43_L1:
    b f43_L7
    b f43_L2
    b f43_L3
    b f43_L4
    b f43_L5
f43_L2:
    mov r0, #1
    b f43_L6
f43_L3:
    mov r0, #4
    b f43_L6
f43_L4:
    mov r0, #7
    b f43_L6
f43_L5:
    mov r0, #0xa
f43_L6:
    strb r0, [r4, #8]
f43_L7:
    mov r0, #0x3c
    mul r1, r5, r0
    mov r0, #0x1e
    mul r0, r1, r0
    str r0, [r4]
f43_L8:
    mov r0, #0
    bl _Z23GetTeamCurrentGoalScorei
    strb r0, [r4, #9]
    mov r0, #1
    bl _Z23GetTeamCurrentGoalScorei
    strb r0, [r4, #0xa]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::clearShootBattleState(void)
{

}
#else
asm void CUtilGame::clearShootBattleState(void)
{
    stmfd sp!, {r3, lr}
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    cmp r0, #0
    ldrneb r1, [r0, #0xb]
    addne r1, r1, #1
    strneb r1, [r0, #0xb]
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::applyShootCommandBonus(Unit *unit, const SCommandInfo *cmdInfo)
{
    (void)unit; (void)cmdInfo;
}
#else
asm void CUtilGame::applyShootCommandBonus(Unit *unit, const SCommandInfo *cmdInfo)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    movs r8, r1
    mov r5, r0
    mov r4, r2
    ldr r6, =0x51EB851F
    bne f45_L0
    mov r1, #0
    bl _ZN9CUtilGame18setShootChainBonusEs
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
f45_L0:
    mov r0, r8
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    ldr r2, =gGoalAreaAway
    ldr r0, =gFieldEnvGoalZ
    ldr r3, [r2, r1, lsl #4]
    ldr r2, [r0, r1, lsl #4]
    mov r7, #0
    add r2, r3, r2
    add r3, r2, r2, lsr #31
    mov r0, r5
    mov r2, r7
    mov r9, r3, asr #1
    bl _ZN9CUtilGame12getGoalLineYEil
    str r0, [sp]
    ldr r2, =gBall
    mov r3, r9
    mov r0, r5
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame19calcApproxCoordDistEllll
    mov r2, r0, asr #0xb
    add r0, r0, r2, lsr #20
    mov r1, r8
    mov r8, r0, asr #0xc
    mov r0, r5
    bl _ZN9CUtilGame16getUnitPassRangeEP4Unit
    mov r1, r0, asr #0xb
    add r0, r0, r1, lsr #20
    mov r9, r0, asr #0xc
    mov r0, #0x64
    mul r0, r8, r0
    mov r1, r9
    bl _s32_div_f
    mov r1, r9
    mov r9, r0
    sub r0, r8, #1
    bl _s32_div_f
    cmp r0, #0
    movlt r0, r7
    cmp r4, #0
    mov r1, #0x14
    beq f45_L2
    ldrb r2, [r4]
    mov r3, #0
    cmp r2, #7
    bne f45_L1
    ldrb r2, [r4, #0x13]
    tst r2, #1
    movne r3, #1
f45_L1:
    cmp r3, #0
    bne f45_L9
f45_L2:
    cmp r0, #3
    addls pc, pc, r0, lsl #2
    b f45_L8
f45_L3:
    b f45_L4
    b f45_L5
    b f45_L6
    b f45_L7
f45_L4:
    rsb r0, r9, #0x4b
    mul r2, r0, r1
    smull r1, r0, r6, r2
    mov r1, r2, lsr #0x1f
    add r0, r1, r0, asr #3
    b f45_L17
f45_L5:
    b f45_L6
f45_L6:
    rsb r0, r9, #0
    mul r2, r0, r1
    smull r1, r0, r6, r2
    mov r1, r2, lsr #0x1f
    add r0, r1, r0, asr #5
    b f45_L17
f45_L7:
    sub r0, r9, #0x12c
    mul r2, r0, r1
    smull r0, r3, r6, r2
    mov r0, r2, lsr #0x1f
    add r3, r0, r3, asr #5
    sub r0, r1, #0x64
    b f45_L13
f45_L8:
    mov r0, #0
    b f45_L17
f45_L9:
    cmp r0, #3
    addls pc, pc, r0, lsl #2
    b f45_L16
f45_L10:
    b f45_L11
    b f45_L12
    b f45_L14
    b f45_L15
f45_L11:
    b f45_L4
f45_L12:
    mov r0, #0xa
    sub r1, r9, #0x64
    mul r2, r1, r0
    smull r1, r3, r6, r2
    mov r1, r2, lsr #0x1f
    add r3, r1, r3, asr #5
    sub r0, r0, #0x1e
f45_L13:
    sub r0, r0, r3
    b f45_L17
f45_L14:
    b f45_L12
f45_L15:
    b f45_L12
f45_L16:
    mvn r0, #0x31
f45_L17:
    mov r1, r0, lsl #0x10
    mov r0, r5
    mov r1, r1, asr #0x10
    bl _ZN9CUtilGame18setShootChainBonusEs
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

s16 CUtilGame::getShootChainBonus(void)
{
    return this->matchTimer398;
}

#ifdef NONMATCHING
void CUtilGame::onShootMissEvent(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::onShootMissEvent(Unit *unit)
{
    stmfd sp!, {r4, lr}
    mov r4, r2
    bl _ZN9CUtilGame16getTeamPitchSideEi
    cmp r0, #0
    bne f47_L0
    ldr r1, =gFieldEnvShootLines
    ldr r0, =gFieldEnvData
    ldrsh r1, [r1, #0x72]
    ldr r0, [r0, #0xd8]
    add r0, r0, r1, lsl #12
    cmp r0, r4
    movgt r0, #1
    movle r0, #0
    ldmfd sp!, {r4, pc}
f47_L0:
    ldr r1, =gFieldEnvShootLines
    ldr r0, =gFieldEnvData
    ldrsh r1, [r1, #0x72]
    ldr r0, [r0, #0xd8]
    mov r1, r1, lsl #0xc
    rsb r1, r1, #0
    add r0, r1, r0
    cmp r0, r4
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
fx32 CUtilGame::getTeamShootLineNearY(int teamIdx)
{
    (void)teamIdx;
    return 0;
}
#else
asm fx32 CUtilGame::getTeamShootLineNearY(int teamIdx)
{
    stmfd sp!, {r3, lr}
    bl _ZN9CUtilGame16getTeamPitchSideEi
    cmp r0, #0
    ldreq r0, =gFieldEnvShootLines
    ldreqsh r0, [r0, #0x70]
    moveq r1, r0, lsl #0xc
    ldrne r0, =gFieldEnvShootLines
    ldrnesh r0, [r0, #0x70]
    movne r0, r0, lsl #0xc
    rsbne r1, r0, #0
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd8]
    add r0, r1, r0
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
fx32 CUtilGame::getTeamShootLineFarY(int teamIdx)
{
    (void)teamIdx;
    return 0;
}
#else
asm fx32 CUtilGame::getTeamShootLineFarY(int teamIdx)
{
    stmfd sp!, {r3, lr}
    bl _ZN9CUtilGame16getTeamPitchSideEi
    cmp r0, #0
    ldreq r0, =gFieldEnvShootLines
    ldreqsh r0, [r0, #0x72]
    moveq r1, r0, lsl #0xc
    ldrne r0, =gFieldEnvShootLines
    ldrnesh r0, [r0, #0x72]
    movne r0, r0, lsl #0xc
    rsbne r1, r0, #0
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd8]
    add r0, r1, r0
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::addShootChainBonus(s16 delta)
{
    this->matchTimer398 += delta;
    if (this->matchTimer398 < -90) {
        this->matchTimer398 = -90;
    }
}
#else
asm void CUtilGame::addShootChainBonus(s16 delta)
{
    add r2, r0, #0x300
    ldrsh r3, [r2, #0x98]
    mov r0, r1, lsl #0x10
    mvn r1, #0x59
    add r0, r3, r0, asr #16
    strh r0, [r2, #0x98]
    ldrsh r0, [r2, #0x98]
    cmp r0, r1
    strlth r1, [r2, #0x98]
    bx lr
}
#endif

void CUtilGame::setShootChainBonus(s16 val)
{
    this->matchTimer398 = val;
}

#ifdef NONMATCHING
void CUtilGame::updateShootChainSequence(void)
{

}
#else
asm void CUtilGame::updateShootChainSequence(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x40
    mov r8, r2
    str r0, [sp, #0xc]
    mov r9, r1
    mov r7, r3
    cmp r8, #0x80000000
    ldr r6, [sp, #0x70]
    bne f52_L0
    cmp r7, #0x80000000
    addeq sp, sp, #0x40
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
f52_L0:
    ldr r0, [sp, #0x68]
    cmp r0, #0x80000000
    bne f52_L1
    ldr r0, [sp, #0x6c]
    cmp r0, #0x80000000
    addeq sp, sp, #0x40
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
f52_L1:
    cmp r6, #0
    beq f52_L2
    cmp r6, #1
    beq f52_L4
    b f52_L5
f52_L2:
    ldr r5, =gConfig
    ldr r1, =gShootChainStrA
    mov r0, r5
    bl _ZN7CConfig8getParamEPKc
    mov r11, r0
    ldr r1, =gShootChainStrB
    mov r0, r5
    bl _ZN7CConfig8getParamEPKc
    mov r4, r0
    ldr r1, =gShootChainStrC
f52_L3:
    mov r0, r5
    bl _ZN7CConfig8getParamEPKc
    mov r5, r0
    b f52_L6
f52_L4:
    ldr r5, =gConfig
    ldr r1, =gShootChainStrD
    mov r0, r5
    bl _ZN7CConfig8getParamEPKc
    mov r11, r0
    ldr r1, =gShootChainStrE
    mov r0, r5
    bl _ZN7CConfig8getParamEPKc
    mov r4, r0
    ldr r1, =gShootChainStrF
    b f52_L3
f52_L5:
    mov r11, #0x1e
    mov r4, #1
    mov r5, #0x32
f52_L6:
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    ldr r2, =gGoalAreaBounds
    ldr r1, =gBall
    add r2, r2, r0, lsl #4
    ldr r0, [r1, #4]
    add r10, sp, #0x30
    mov r12, r0, asr #0xc
    ldmia r2, {r0, r1, r2, r3}
    stmia r10, {r0, r1, r2, r3}
    ldr r0, [sp, #0x3c]
    rsbs r10, r12, r0, asr #12
    ldr r0, =gFieldEnvShootParamA
    add r12, sp, #0x20
    ldmia r0, {r0, r1, r2, r3}
    stmia r12, {r0, r1, r2, r3}
    ldr r0, =gGoalAreaBounds
    add r12, sp, #0x10
    ldmia r0, {r0, r1, r2, r3}
    stmia r12, {r0, r1, r2, r3}
    ldr r0, [sp, #0x1c]
    ldr lr, [sp, #0x2c]
    mov r0, r0, asr #0xc
    rsbmi r10, r10, #0
    rsbs r1, r0, lr, asr #12
    rsbmi r1, r1, #0
    sub r2, r11, r4
    sub r0, r1, r10
    mul r0, r2, r0
    bl _s32_div_f
    ldr r1, [r9, #0x84]
    add r4, r4, r0
    ldmia r1, {r2, r3}
    ldr r0, [sp, #0xc]
    mov r1, r9
    bl _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne f52_L7
    mul r1, r4, r5
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    add r4, r4, r3
f52_L7:
    cmp r4, #1
    movlt r4, #1
    blt f52_L8
    cmp r4, #0x5a
    movgt r4, #0x5a
f52_L8:
    ldr r5, =gPlayScreenCtx
    mov r1, #1
    ldr r0, [r5]
    bl _Z26SetPlayScreenFieldOverlayBi
    ldr r1, [sp, #0x68]
    ldr r0, [sp, #0x6c]
    str r1, [sp]
    stmib sp, {r0, r4}
    ldr r0, [r5]
    mov r1, r6
    mov r2, r8
    mov r3, r7
    bl _Z22NotifyPlayScreenShootBi
    ldr r5, =gLogicThink
    mov r4, #0
    mov r0, r5
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne f52_L11
    ldr r0, [sp, #0xc]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsh r1, [r0, #8]
    mov r0, r5
    bl _ZN11CLogicThink14getCommandInfoEi
    cmp r0, #0
    beq f52_L9
    ldrb r0, [r0]
    cmp r0, #7
    beq f52_L11
f52_L9:
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    bne f52_L10
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd8]
    cmp r7, r0
    movge r4, #1
    b f52_L11
f52_L10:
    ldr r0, =gFieldEnvData
    ldr r0, [r0, #0xd8]
    cmp r7, r0
    movle r4, #1
f52_L11:
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    bne f52_L12
    cmp r6, #0
    b f52_L13
f52_L12:
    cmp r0, #1
    cmpeq r6, #1
f52_L13:
    ldr r0, =gPlayScreenCtx
    moveq r4, #1
    ldr r0, [r0]
    mov r1, r6
    mov r2, r4
    bl _Z22NotifyPlayScreenShootAi
    add sp, sp, #0x40
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::onShootGoalEvent(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::onShootGoalEvent(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x60
    str r1, [sp, #0x14]
    ldr r1, [sp, #0x88]
    mov r10, r0
    str r1, [sp, #0x88]
    ldr r1, [sp, #0x8c]
    str r2, [sp, #0x18]
    str r3, [sp, #0x1c]
    str r1, [sp, #0x8c]
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #1
    addeq sp, sp, #0x60
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp, #0x14]
    cmp r0, #0
    addeq sp, sp, #0x60
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, #1
    str r0, [sp, #0x54]
    ldr r1, [sp, #0x54]
    mov r0, r10
    str r1, [sp, #0x50]
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    ldrb r2, [r0, #0x29]
    ldr r1, [sp, #0x54]
    mov r0, r10
    mov r2, r2, lsl #0x18
    mov r4, r2, lsr #0x1c
    bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
    ldrb r0, [r0, #0x29]
    cmp r4, #5
    ldr r1, [sp, #0x14]
    mov r0, r0, lsl #0x18
    mov r0, r0, lsr #0x1c
    cmpeq r0, #5
    moveq r0, #0
    streq r0, [sp, #0x54]
    ldr r0, [sp, #0x88]
    ldr r2, [sp, #0x18]
    str r0, [sp]
    mov r0, #0
    str r0, [sp, #0x44]
    ldr r0, [sp, #0x8c]
    ldr r3, [sp, #0x1c]
    str r0, [sp, #4]
    mvn r0, #0
    str r0, [sp, #0x4c]
    ldr r4, [sp, #0x44]
    mov r0, r10
    str r4, [sp, #8]
    ldr r4, [sp, #0x4c]
    str r4, [sp, #0x48]
    ldr r4, [sp, #0x44]
    str r4, [sp, #0x40]
    ldr r4, [sp, #0x44]
    sub r4, r4, #0x80000001
    str r4, [sp, #0x38]
    bl _ZN9CUtilGame24updateShootChainSequenceEv
    ldr r0, [sp, #0x88]
    ldr r1, [sp, #0x14]
    str r0, [sp]
    ldr r0, [sp, #0x8c]
    ldr r2, [sp, #0x18]
    str r0, [sp, #4]
    mov r0, #1
    str r0, [sp, #8]
    ldr r3, [sp, #0x1c]
    mov r0, r10
    bl _ZN9CUtilGame24updateShootChainSequenceEv
    ldr r0, [sp, #0x44]
    b f53_L21
f53_L0:
    mov r0, #0
    str r0, [sp, #0x3c]
    ldr r1, [sp, #0x34]
    mov r0, r10
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r6, r0
    beq f53_L20
    ldr r0, [sp, #0x14]
    bl _ZN4Unit10getTeamIdxEv
    mov r4, r0
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    mov r5, r0
    cmp r4, r5
    bne f53_L1
    ldr r0, [sp, #0x54]
    cmp r0, #0
    beq f53_L20
f53_L1:
    cmp r4, r5
    beq f53_L2
    ldr r0, [sp, #0x50]
    cmp r0, #0
    beq f53_L20
f53_L2:
    mov r0, r6
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #1
    bne f53_L3
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #1
    beq f53_L20
f53_L3:
    mov r0, r6
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #1
    beq f53_L20
    mov r0, r6
    bl _ZN4Unit6canActEv
    cmp r0, #0
    beq f53_L20
    mov r7, #0
    b f53_L18
f53_L4:
    mov r0, r6
    bl _ZN4Unit11getSaveDataEv
    add r0, r0, r7, lsl #1
    ldrh r9, [r0, #0x38]
    cmp r9, #0
    beq f53_L17
    ldr r0, =gLogicThink
    mov r1, r9
    bl _ZN11CLogicThink14getCommandInfoEi
    movs r8, r0
    beq f53_L17
    mov r0, r9, lsl #0x10
    mov r3, r0, asr #0x10
    ldr r2, [sp, #0x14]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame19onMatchClockStartedEv
    cmp r0, #0
    beq f53_L17
    ldrb r0, [r8, #0x13]
    tst r0, #6
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne f53_L5
    cmp r4, r5
    bne f53_L6
f53_L5:
    ldrb r0, [r8, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    cmpeq r4, r5
    bne f53_L17
f53_L6:
    mov r0, r6
    bl _ZN4Unit12getCurrentTpEv
    mov r9, r0
    mov r0, r8
    mov r1, r6
    bl _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
    cmp r9, r0
    blt f53_L17
    ldrb r0, [r8, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    cmpeq r4, r5
    bne f53_L8
    ldr r1, [r6, #0x84]
    mov r0, r10
    ldmia r1, {r2, r3}
    mov r1, r6
    bl _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne f53_L8
    ldrb r0, [r8]
    mov r1, #0
    cmp r0, #7
    bne f53_L7
    ldrb r0, [r8, #0x13]
    tst r0, #1
    movne r1, #1
f53_L7:
    mov r0, #1
    cmp r1, #0
    moveq r0, #0
    cmp r0, #0
    beq f53_L17
f53_L8:
    ldrb r0, [r8, #0x13]
    tst r0, #6
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne f53_L12
    cmp r4, r5
    beq f53_L12
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xd]
    bl _Z7GetUniti
    cmp r0, #0
    beq f53_L12
    ldr r2, [r0, #0x84]
    ldr r0, [sp, #0x14]
    ldr r9, [r2]
    ldr r1, [r0, #0x84]
    ldr r0, [r2, #4]
    ldr r2, [r6, #0x84]
    str r0, [sp, #0x30]
    ldr r0, [r1]
    ldr r1, [r2]
    str r0, [sp, #0x2c]
    mov r0, r6
    str r1, [sp, #0x28]
    ldr r11, [r2, #4]
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #1
    bne f53_L9
    ldr r0, [sp, #0x30]
    cmp r11, r0
    blt f53_L17
    b f53_L10
f53_L9:
    cmp r0, #0
    bne f53_L10
    ldr r0, [sp, #0x30]
    cmp r11, r0
    bgt f53_L17
f53_L10:
    ldr r0, [sp, #0x2c]
    cmp r0, r9
    bge f53_L11
    ldr r0, [sp, #0x28]
    add r1, r9, #0x32000
    cmp r1, r0
    blt f53_L17
f53_L11:
    ldr r0, [sp, #0x2c]
    cmp r0, r9
    ble f53_L12
    ldr r0, [sp, #0x28]
    sub r1, r9, #0x32000
    cmp r1, r0
    bgt f53_L17
f53_L12:
    ldrb r0, [r8, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    cmpeq r4, r5
    bne f53_L16
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xd]
    bl _Z7GetUniti
    cmp r0, #0
    beq f53_L16
    ldr r2, [r0, #0x84]
    ldr r0, [sp, #0x14]
    ldr r8, [r2]
    ldr r1, [r0, #0x84]
    ldr r0, [r2, #4]
    str r0, [sp, #0x24]
    ldr r0, [r1]
    ldr r1, [r6, #0x84]
    str r0, [sp, #0x20]
    mov r0, r6
    ldr r11, [r1]
    ldr r9, [r1, #4]
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #1
    bne f53_L13
    ldr r0, [sp, #0x24]
    cmp r9, r0
    bgt f53_L17
    b f53_L14
f53_L13:
    cmp r0, #0
    bne f53_L14
    ldr r0, [sp, #0x24]
    cmp r9, r0
    blt f53_L17
f53_L14:
    ldr r0, [sp, #0x20]
    cmp r0, r8
    bge f53_L15
    add r0, r8, #0x32000
    cmp r0, r11
    blt f53_L17
f53_L15:
    ldr r0, [sp, #0x20]
    cmp r0, r8
    subgt r0, r8, #0x32000
    cmpgt r0, r11
    bgt f53_L17
f53_L16:
    mov r0, #1
    str r0, [sp, #0x3c]
    b f53_L19
f53_L17:
    add r7, r7, #1
f53_L18:
    cmp r7, #6
    blt f53_L4
f53_L19:
    ldr r0, [sp, #0x3c]
    cmp r0, #0
    beq f53_L20
    ldr r0, [r6, #0x84]
    mov r8, #0
    ldmia r0, {r2, r3}
    ldr r7, =gPlayScreenCtx
    str r8, [sp]
    cmp r4, r5
    movne r1, r8
    ldr r0, [r7]
    moveq r1, #1
    bl _Z26SetPlayScreenFieldOverlayCi
    cmp r0, #0
    blt f53_L20
    ldr r1, [sp, #0x88]
    ldr r0, [sp, #0x18]
    add r9, sp, #0x5c
    sub r0, r1, r0
    add r2, r0, r0, lsr #31
    ldr r0, [sp, #0x18]
    sub r1, r0, r2, asr #1
    ldr r0, [sp, #0x88]
    add r3, r0, r2, asr #1
    ldr r2, [sp, #0x8c]
    ldr r0, [sp, #0x1c]
    sub r0, r2, r0
    add r8, r0, r0, lsr #31
    ldr r0, [sp, #0x1c]
    sub r2, r0, r8, asr #1
    ldr r0, [sp, #0x8c]
    add r0, r0, r8, asr #1
    ldr r8, [r6, #0x84]
    ldr r12, [r8]
    ldr r11, [r8, #4]
    add r8, sp, #0x58
    stmia sp, {r0, r12}
    str r11, [sp, #8]
    str r9, [sp, #0xc]
    str r8, [sp, #0x10]
    ldr r0, [r7]
    bl _Z21NotifyPlayScreenEventi
    ldr r1, [sp, #0x38]
    cmp r1, r0
    ble f53_L20
    ldr r1, [sp, #0x14]
    ldrsh r3, [r6, #0x94]
    ldrsh r2, [r1, #0x94]
    str r0, [sp, #0x38]
    mov r1, r3, lsl #0x18
    mov r0, r1, asr #0x18
    mov r2, r2, lsl #0x18
    str r0, [sp, #0x4c]
    mov r0, r2, asr #0x18
    cmp r4, r5
    str r0, [sp, #0x48]
    movne r0, #1
    strne r0, [sp, #0x44]
    movne r0, #0
    strne r0, [sp, #0x40]
    moveq r0, #0
    streq r0, [sp, #0x44]
    moveq r0, #1
    streq r0, [sp, #0x40]
f53_L20:
    ldr r0, [sp, #0x34]
    add r0, r0, #1
f53_L21:
    str r0, [sp, #0x34]
    ldr r0, [sp, #0x34]
    cmp r0, #0x16
    blt f53_L0
    ldr r0, [sp, #0x4c]
    mvn r4, #0
    cmp r0, r4
    beq f53_L22
    bl _Z7GetUniti
    movs r1, r0
    beq f53_L22
    ldr r5, =gUtilGame
    ldr r0, [r5]
    bl _ZN9CUtilGame26selectCpuAntiShootDecisionEP4Unit
    ldr r0, [r5]
    ldr r0, [r0, #0x3b0]
    cmp r0, #2
    bne f53_L22
    mov r0, #0
    str r0, [sp, #0x44]
    str r4, [sp, #0x4c]
    str r4, [sp, #0x48]
    ldr r0, [sp, #0x44]
    str r0, [sp, #0x40]
f53_L22:
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldr r1, [sp, #0x18]
    ldrsh r4, [r0, #8]
    mov r7, r1, asr #0xc
    ldr r1, [sp, #0x1c]
    ldrsb r5, [r0, #0xd]
    mov r0, r10
    mov r6, r1, asr #0xc
    bl _ZN9CUtilGame14resetMatchSlotEv
    ldr r1, [sp, #0x4c]
    strb r1, [r0, #0x20]
    ldr r1, [sp, #0x48]
    strb r1, [r0, #0x24]
    strb r5, [r0, #0x28]
    strh r4, [r0, #0x26]
    strh r7, [r0, #0x2a]
    strh r6, [r0, #0x2c]
    ldr r1, [sp, #0x44]
    strb r1, [r0, #0x2e]
    ldr r1, [sp, #0x40]
    strb r1, [r0, #0x2f]
    ldr r0, [sp, #0x4c]
    cmn r0, #1
    movne r0, #1
    moveq r0, #0
    add sp, sp, #0x60
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setBallBounceFlag(int flag)
{
    (void)flag;
}
#else
asm void CUtilGame::setBallBounceFlag(int flag)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r1
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    movs r4, r0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldrb r0, [r4, #0x29]
    mov r0, r0, lsl #0x1c
    mov r0, r0, lsr #0x1c
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne f54_L0
    cmp r6, #0
    beq f54_L1
f54_L0:
    ldr r5, =gPlayScreenCtx
    ldr r0, [r5]
    bl _Z26SetPlayScreenFieldOverlayAi
    ldr r0, [r5]
    mov r1, #0
    bl _Z26SetPlayScreenFieldOverlayBi
    cmp r6, #0
    beq f54_L1
    ldrb r1, [r4, #0x29]
    mov r0, r1, lsl #0x1c
    mov r0, r0, lsr #0x1c
    orr r0, r0, #4
    and r0, r0, #0xff
    bic r1, r1, #0xf
    and r0, r0, #0xf
    orr r0, r1, r0
    strb r0, [r4, #0x29]
f54_L1:
    ldr r0, =g3DFieldSprite
    ldr r0, [r0]
    bl _Z24UpdatePlayScreenHudTimeri
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::finalizeAntiShootRecord(int arg1)
{
    (void)arg1;
}
#else
asm void CUtilGame::finalizeAntiShootRecord(int arg1)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r4, r1
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    movs r5, r0
    ldmeqfd sp!, {r4, r5, r6, pc}
    cmp r4, #0
    mov r0, r6
    bne f55_L0
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r4, r0
    add r1, r5, #4
    mov r2, #0x18
    bl MI_CpuCopy8
    str r4, [r5, #0x1c]
    mov r0, #0
    strb r0, [r5]
    ldmfd sp!, {r4, r5, r6, pc}
f55_L0:
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    add r1, r5, #4
    mov r2, #0x18
    mov r4, r0
    bl MI_CpuCopy8
    str r4, [r5, #0x1c]
    mov r0, #1
    strb r0, [r5]
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::addAntiShootCmdUseCount(void)
{
    AntiShootRecord *rec = getCurrentAntiShootRecord();
    if (rec == NULL) {
        return;
    }
    Unit *u = GetUnit(rec->shooterIdx);
    if (u == NULL) {
        return;
    }
    u8 dummy;
    u->addSpCmdUseCount((u16)rec->shooterSkill, 1, &dummy);
    setBallBounceFlag(0);
}
#else
asm void CUtilGame::addAntiShootCmdUseCount(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    movs r4, r0
    ldmeqfd sp!, {r3, r4, r5, pc}
    ldrsb r0, [r4, #0x20]
    bl _Z7GetUniti
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, pc}
    ldrsh r1, [r4, #0x22]
    add r3, sp, #0
    mov r2, #1
    bl _ZN4Unit16addSpCmdUseCountEthPh
    mov r0, r5
    mov r1, #0
    bl _ZN9CUtilGame17setBallBounceFlagEi
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::advanceShootMeter(int delta)
{
    (void)delta;
}
#else
asm void CUtilGame::advanceShootMeter(int delta)
{
    ldrb r3, [r0, #0x39b]
    tst r3, #3
    andeq r2, r1, #1
    cmpeq r2, #1
    addeq r1, r1, r1
    add r1, r1, r3
    cmp r1, #0x78
    movgt r1, #0x64
    andle r1, r1, #0xff
    strb r1, [r0, #0x39b]
    bx lr
}
#endif

BOOL CUtilGame::isShootMeterFull(void)
{
    return this->shootMeterValue >= 100;
}

void CUtilGame::resetShootMeter(void)
{
    this->shootMeterValue = 0;
}

#ifdef NONMATCHING
void CUtilGame::setTacticsUiHidden(BOOL hidden)
{
    u8 val = hidden ? 1 : 0;
    this->tacticsUiHidden = val;
    if (val == 0) {
        setCommandPauseFlag(TRUE, TRUE);
    }
}
#else
asm void CUtilGame::setTacticsUiHidden(BOOL hidden)
{
    stmfd sp!, {r3, lr}
    cmp r1, #0
    movne r1, #1
    moveq r1, #0
    strb r1, [r0, #0x3b8]
    tst r1, #0xff
    ldmnefd sp!, {r3, pc}
    mov r1, #1
    mov r2, r1
    bl _ZN9CUtilGame19setCommandPauseFlagEii
    ldmfd sp!, {r3, pc}
}
#endif

BOOL CUtilGame::isTacticsUiHidden(void)
{
    return this->tacticsUiHidden;
}

#ifdef NONMATCHING
void CUtilGame::setUnitIdleMotionDir(int unitIdx, int dir)
{
    (void)unitIdx; (void)dir;
}
#else
asm void CUtilGame::setUnitIdleMotionDir(int unitIdx, int dir)
{
    stmfd sp!, {r3, r4, lr}
    sub sp, sp, #4
    mov r4, r2
    mov r0, r1
    bl _Z7GetUniti
    cmp r4, #8
    movge r2, r4, lsr #0x1f
    mov r1, r0
    rsbge r0, r2, r4, lsl #29
    addge r4, r2, r0, ror #29
    mov r2, #1
    str r2, [sp]
    ldr r0, =g3DFieldSprite
    cmp r4, #0
    movlt r4, #0
    ldr r0, [r0]
    mov r3, r4
    mov r2, #0
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #4
    ldmfd sp!, {r3, r4, pc}
}
#endif

void CUtilGame::setTeamShootChainState(int teamIdx, int state)
{
    this->teamShootChainState[teamIdx] = state;
}

int CUtilGame::getTeamShootChainState(int teamIdx)
{
    return this->teamShootChainState[teamIdx];
}

void CUtilGame::resetMatchRecords(void)
{
    setTeamShootChainState(0, 0);
    setTeamShootChainState(1, 0);
}

#ifdef NONMATCHING
void CUtilGame::updateMatchHudAndEffects(void)
{

}
#else
asm void CUtilGame::updateMatchHudAndEffects(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    str r0, [sp, #4]
    ldr r0, =gLogicThink
    mov r10, r1
    str r2, [sp, #8]
    mov r9, r3
    bl _ZN11CLogicThink17updateUnitStaminaEP4Unit
    ldr r1, [r10, #0x88]
    mov r4, #0
    str r4, [r1, #0x14]
    ldr r1, [r10, #0x84]
    ldr r1, [r1]
    str r1, [r0]
    ldr r1, [r10, #0x84]
    ldr r1, [r1, #4]
    str r1, [r0, #4]
    mov r0, r10
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    addne sp, sp, #0x24
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r10, #0x88]
    ldr r2, [r10, #0x84]
    ldr r1, [r0]
    ldr r5, [r2]
    ldr r3, [r2, #4]
    ldr r2, [r0, #4]
    str r1, [sp, #0x14]
    mov r0, r10
    mov r1, #4
    str r5, [sp, #0x1c]
    str r3, [sp, #0x20]
    str r2, [sp, #0x18]
    bl _ZN4Unit13addFieldFlagsEt
    ldr r0, [sp, #0x14]
    cmp r0, #0x80000000
    bne f66_L0
    ldr r0, [sp, #0x18]
    cmp r0, #0x80000000
    beq f66_L2
f66_L0:
    ldr r1, [sp, #0x14]
    ldr r0, [sp, #0x1c]
    cmp r1, r0
    bne f66_L1
    ldr r1, [sp, #0x18]
    ldr r0, [sp, #0x20]
    cmp r1, r0
    beq f66_L2
f66_L1:
    mov r2, #0x28000
    ldr r0, [sp, #0x14]
    ldr r1, [sp, #0x18]
    mov r3, r2
    bl _Z18ClampAngleDiffStepPttt
    cmp r0, #0
    bne f66_L4
    mov r0, r10
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne f66_L4
f66_L2:
    mov r0, r10
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq f66_L3
    ldr r0, [sp, #4]
    mov r1, r10
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
f66_L3:
    ldr r0, [r10, #0x88]
    mov r1, #0x80000000
    str r1, [r0]
    ldr r0, [r10, #0x88]
    add sp, sp, #0x24
    str r1, [r0, #4]
    ldr r0, [r10, #0x88]
    str r4, [r0, #0x10]
    ldr r0, [r10, #0x88]
    str r4, [r0, #0x18]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
f66_L4:
    ldr r3, [sp, #0x18]
    ldr r0, [sp, #0x20]
    ldr r5, [r10, #0x84]
    ldr r2, [sp, #0x14]
    ldr r1, [sp, #0x1c]
    sub r0, r3, r0
    sub r1, r2, r1
    ldrh r5, [r5, #0x18]
    bl FX_Atan2Idx
    ldr r1, =0x00001333
    ldr r12, =0x0000099A
    umull r3, r2, r9, r1
    umull r7, r11, r9, r12
    mov r6, r0
    adds r0, r3, #0x800
    mla r2, r9, r4, r2
    mov lr, r9, asr #0x1f
    mla r11, r9, r4, r11
    mla r2, lr, r1, r2
    mov r8, r0, lsr #0xc
    adc r0, r2, r4
    adds r7, r7, #0x800
    mla r11, lr, r12, r11
    rsb r3, r1, #0x2000
    orr r8, r8, r0, lsl #20
    mov r7, r7, lsr #0xc
    adc r11, r11, r4
    orr r7, r7, r11, lsl #20
    umull r11, r12, r9, r3
    mla r12, r9, r4, r12
    mla r12, lr, r3, r12
    adds r9, r11, #0x800
    adc r3, r12, r4
    mov r4, r9, lsr #0xc
    ldr r2, =0x0000038E
    mov r0, r5
    mov r1, r6
    orr r4, r4, r3, lsl #20
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    beq f66_L5
    add r7, r7, r4
    cmp r7, r8
    mov r5, r6
    movgt r7, r8
    b f66_L6
f66_L5:
    mov r1, r5, asr #4
    mov r3, r1, lsl #1
    add r5, r3, #1
    mov r1, r6, asr #4
    mov r1, r1, lsl #1
    add r2, r1, #1
    add r0, r7, r4
    cmp r0, r8
    subgt r7, r8, r4
    ldr r11, =FX_SinCosTable_
    mov r5, r5, lsl #1
    mov r3, r3, lsl #1
    ldrsh r9, [r11, r5]
    ldrsh r5, [r11, r3]
    mov r2, r2, lsl #1
    cmp r4, #0
    mov r1, r1, lsl #1
    ldrsh r3, [r11, r2]
    ldrsh r2, [r11, r1]
    smull r1, r11, r7, r9
    movle r4, #0
    adds r1, r1, #0x800
    mov r0, #0
    smull r5, r9, r7, r5
    adc r11, r11, r0
    adds r7, r5, #0x800
    mov r12, r1, lsr #0xc
    smull r5, r1, r4, r3
    smull r3, r2, r4, r2
    adc r9, r9, r0
    adds r5, r5, #0x800
    adc r1, r1, r0
    adds r3, r3, #0x800
    mov r4, r7, lsr #0xc
    mov r5, r5, lsr #0xc
    adc r0, r2, r0
    mov r2, r3, lsr #0xc
    orr r12, r12, r11, lsl #20
    orr r5, r5, r1, lsl #20
    add r1, r12, r5
    orr r4, r4, r9, lsl #20
    orr r2, r2, r0, lsl #20
    add r0, r4, r2
    str r1, [sp, #0xc]
    str r0, [sp, #0x10]
    bl FX_Atan2Idx
    ldr r2, [sp, #0xc]
    mov r5, r0
    cmp r2, #0
    rsblt r2, r2, #0
    ldr r1, [sp, #0x10]
    str r2, [sp, #0xc]
    cmp r1, #0
    rsblt r1, r1, #0
    smull r2, r7, r1, r1
    ldr r4, [sp, #0xc]
    adds r9, r2, #0x800
    smull r3, r2, r4, r4
    mov r0, #0
    adc r4, r7, r0
    adds r3, r3, #0x800
    mov r7, r9, lsr #0xc
    adc r0, r2, r0
    mov r2, r3, lsr #0xc
    orr r7, r7, r4, lsl #20
    orr r2, r2, r0, lsl #20
    mov r0, r7, asr #4
    add r0, r0, r2, asr #4
    str r1, [sp, #0x10]
    bl FX_Sqrt
    mov r7, r0, lsl #2
f66_L6:
    ldr r4, [sp, #0x18]
    ldr r1, [sp, #0x1c]
    cmp r7, r8
    ldr r2, [sp, #0x20]
    ldr r3, [sp, #0x14]
    ldr r0, [sp, #4]
    movgt r7, r8
    str r4, [sp]
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    mov r4, r0
    mov r0, r5
    mov r1, r6
    bl _Z18CalcStepAngleDeltaP8FieldPosS0_t
    cmp r4, r7, lsl #2
    bge f66_L7
    rsb r2, r0, #0
    cmp r0, #0
    ldr r1, =0x00000AAA
    movge r2, r0
    cmp r2, r1
    ble f66_L7
    cmp r0, #0
    ldrgt r0, =0x0000071C
    ldrle r0, =0x0000F8E4
    mov r0, r0, lsl #0x10
    add r0, r5, r0, lsr #16
    mov r0, r0, lsl #0x10
    mov r5, r0, lsr #0x10
f66_L7:
    mov r3, r5, lsl #0x10
    ldr r0, [sp, #4]
    mov r1, r10
    mov r2, r7
    mov r5, r3, lsr #0x10
    bl _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
    mov r0, r5, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    ldr r2, =FX_SinCosTable_
    mov r1, r1, lsl #1
    mov r0, r0, lsl #1
    ldrsh r1, [r2, r1]
    ldrsh r0, [r2, r0]
    smull r1, r2, r7, r1
    adds r3, r1, #0x800
    smull r1, r0, r7, r0
    adc r2, r2, #0
    adds r1, r1, #0x800
    mov r8, r3, lsr #0xc
    adc r0, r0, #0
    mov r3, r1, lsr #0xc
    orr r8, r8, r2, lsl #20
    orr r3, r3, r0, lsl #20
    str r8, [sp, #0xc]
    str r3, [sp, #0x10]
    cmp r7, r4
    blt f66_L8
    mov r0, r6
    b f66_L9
f66_L8:
    ldr r1, [sp, #0x1c]
    ldr r0, [sp, #0x20]
    add r2, r1, r8
    add r1, r0, r3
    mov r0, r5
    str r2, [sp, #0x14]
    str r1, [sp, #0x18]
f66_L9:
    bl _Z16AngleToDirectiont
    mov r4, r0
    ldrh r0, [sp, #0x48]
    mov r6, #0
    tst r0, #0x1800
    beq f66_L10
    ldr r0, [r10, #0x84]
    ldrh r5, [r0, #0x18]
    mov r0, r5
    bl _Z16AngleToDirectiont
    mov r4, r0
f66_L10:
    ldr r3, [r10, #0x84]
    mov r7, #0
    mov r0, r10
    mov r2, r7
    and r1, r4, #7
    strh r5, [r3, #0x18]
    bl _ZN4Unit12setDirectionEhi
    ldr r0, [sp, #8]
    cmp r0, #9
    bne f66_L11
    mov r0, r10
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    movne r7, #4
    mov r4, r7
f66_L11:
    ldr r2, [r10, #0x84]
    ldr r0, [sp, #0x14]
    ldr r1, [sp, #0x18]
    mov r3, r4
    stmia r2, {r0, r1}
    ldr r0, =g3DFieldSprite
    str r6, [sp]
    ldr r0, [r0]
    ldr r2, [sp, #8]
    mov r1, r10
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isMatchHudVisible(void)
{
    return FALSE;
}
#else
asm BOOL CUtilGame::isMatchHudVisible(void)
{
    stmfd sp!, {r3, lr}
    bl _ZN9CUtilGame17isMiniMatchActiveEv
    cmp r0, #0x14
    moveq r0, #1
    movne r0, #0
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchHudStateA(void)
{

}
#else
asm void CUtilGame::updateMatchHudStateA(void)
{
    stmfd sp!, {r3, lr}
    ldr r3, =gFieldBounds
    mov r0, #0
    cmp r3, #0
    ldmeqfd sp!, {r3, pc}
    cmp r2, #0
    ldrne r0, [r3, #8]
    ldrne r3, [r3]
    ldreq r0, [r3, #0xc]
    ldreq r3, [r3, #4]
    sub r2, r0, r3
    sub r1, r1, r3
    mov r0, #0x64
    mul r0, r1, r0
    mov r1, r2
    bl _s32_div_f
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchHudStateB(void)
{

}
#else
asm void CUtilGame::updateMatchHudStateB(void)
{
    cmp r1, #0
    ldr r3, =gFieldBounds
    mov r0, #0
    blt f69_L0
    cmp r1, #0x64
    ble f69_L1
f69_L0:
    mov r0, #0
    bx lr
f69_L1:
    cmp r3, #0
    bxeq lr
    cmp r2, #0
    ldrne r0, [r3, #8]
    ldrne r12, [r3]
    ldreq r0, [r3, #0xc]
    ldreq r12, [r3, #4]
    ldr r2, =0x51EB851F
    sub r0, r0, r12
    mul r1, r0, r1
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    add r0, r12, r3
    bx lr
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchHudStateC(void)
{

}
#else
asm void CUtilGame::updateMatchHudStateC(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r8, [sp, #0x28]
    ldr r7, [sp, #0x2c]
    movs r9, r3
    mov r10, r0
    mov r11, r2
    movmi r0, #0
    ldmmifd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r6, #0
    bl _ZN9CUtilGame16getTeamPitchSideEi
    str r0, [sp]
    mov r5, r6
f70_L0:
    mov r0, r10
    mov r1, r11
    mov r2, r5
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    ldrnesh r0, [r4, #0x94]
    cmpne r0, r7
    beq f70_L1
    ldr r1, [r4, #0x84]
    ldr r3, [sp]
    ldr r1, [r1, #4]
    mov r0, r10
    mov r2, r9
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq f70_L1
    mov r0, r10
    mov r1, r4
    mov r2, r8
    mov r3, #0
    bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
    cmp r0, #0
    addeq r6, r6, #1
f70_L1:
    add r5, r5, #1
    cmp r5, #0xb
    blt f70_L0
    mov r0, r6
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::getUnitEffectiveStat(int statType, Unit *unit)
{
    (void)statType; (void)unit;
    return 0;
}
#else
asm int CUtilGame::getUnitEffectiveStat(int statType, Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    movs r4, r2
    mov r6, r0
    mov r5, r1
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r0, =gLogicThink
    mov r1, r4
    bl _ZN11CLogicThink17updateUnitStaminaEP4Unit
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r5, #0
    ble f71_L0
    cmp r5, #9
    blt f71_L1
f71_L0:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f71_L1:
    ldrb r1, [r0, #0x1f]
    mov r2, #0
    cmp r5, r1
    movne r0, #0x64
    ldreqb r0, [r0, #0x20]
    cmp r5, #8
    and r7, r0, #0xff
    addls pc, pc, r5, lsl #2
    b f71_L12
f71_L2:
    b f71_L12
    b f71_L3
    b f71_L4
    b f71_L5
    b f71_L6
    b f71_L7
    b f71_L8
    b f71_L9
    b f71_L10
f71_L3:
    mov r0, r4
    bl _ZN4Unit8getShootEv
    b f71_L11
f71_L4:
    mov r0, r4
    bl _ZN4Unit10getDribbleEv
    b f71_L11
f71_L5:
    mov r0, r4
    bl _ZN4Unit10getDefenseEv
    b f71_L11
f71_L6:
    mov r0, r4
    bl _ZN4Unit7getPassEv
    b f71_L11
f71_L7:
    mov r0, r4
    bl _ZN4Unit8getSpeedEv
    b f71_L11
f71_L8:
    mov r0, r4
    bl _ZN4Unit7getGutsEv
    b f71_L11
f71_L9:
    mov r0, r4
    bl _ZN4Unit7getLuckEv
    b f71_L11
f71_L10:
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame16calcUnitKickStatEP4Unit
f71_L11:
    mov r2, r0
f71_L12:
    mul r0, r2, r7
    ldr r3, =0x51EB851F
    mov r1, r0, lsr #0x1f
    smull r2, r0, r3, r0
    add r0, r1, r0, asr #5
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchCameraFocus(void)
{

}
#else
asm void CUtilGame::updateMatchCameraFocus(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    movs r7, r1
    mov r8, r0
    mov r6, r2
    mov r5, r3
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r4, =gFieldBounds
    cmp r4, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r1, [sp, #0x18]
    cmp r1, #0
    beq f72_L5
    cmp r1, #1
    beq f72_L0
    cmp r1, #2
    bne f72_L5
    mov r1, r6
    mov r2, #1
    bl _ZN9CUtilGame20updateMatchHudStateBEv
    str r0, [r7]
    mov r0, r8
    mov r1, r5
    mov r2, #0
    bl _ZN9CUtilGame20updateMatchHudStateBEv
    b f72_L10
f72_L0:
    cmp r6, #0
    mov r0, r6, lsl #0xc
    ble f72_L1
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b f72_L2
f72_L1:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
f72_L2:
    bl _ffix
    ldr r1, [r4]
    cmp r5, #0
    add r0, r1, r0
    str r0, [r7]
    mov r0, r5, lsl #0xc
    ble f72_L3
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b f72_L4
f72_L3:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
f72_L4:
    bl _ffix
    ldr r1, [r4, #4]
    add r0, r1, r0
    b f72_L10
f72_L5:
    cmp r6, #0
    mov r0, r6, lsl #0xc
    ble f72_L6
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b f72_L7
f72_L6:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
f72_L7:
    bl _ffix
    ldr r1, [r4]
    cmp r5, #0
    add r6, r1, r0
    mov r0, r5, lsl #0xc
    ble f72_L8
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b f72_L9
f72_L8:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
f72_L9:
    bl _ffix
    ldmia r4, {r1, r3}
    ldr r2, [r4, #8]
    add r3, r3, r0
    sub r0, r2, r1
    add r0, r6, r0, asr #1
    str r0, [r7]
    ldr r1, [r4, #0xc]
    ldr r0, [r4, #4]
    sub r0, r1, r0
    add r0, r3, r0, asr #1
f72_L10:
    str r0, [r7, #4]
    ldr r1, [r7]
    ldr r0, [r4]
    cmp r1, r0
    strlt r0, [r7]
    blt f72_L11
    ldr r0, [r4, #8]
    cmp r1, r0
    strgt r0, [r7]
f72_L11:
    ldr r1, [r7, #4]
    ldr r0, [r4, #4]
    cmp r1, r0
    strlt r0, [r7, #4]
    blt f72_L12
    ldr r0, [r4, #0xc]
    cmp r1, r0
    strgt r0, [r7, #4]
f72_L12:
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchCameraOffsetA(void)
{

}
#else
asm void CUtilGame::updateMatchCameraOffsetA(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    movs r5, r1
    mov r6, r0
    mov r4, r3
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr lr, =gFieldBounds
    cmp lr, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r1, [sp, #0x10]
    cmp r1, #0
    beq f73_L1
    cmp r1, #1
    beq f73_L0
    cmp r1, #2
    bne f73_L1
    mov r1, r2
    mov r2, #1
    bl _ZN9CUtilGame20updateMatchHudStateAEv
    str r0, [r5]
    mov r0, r6
    mov r1, r4
    mov r2, #0
    bl _ZN9CUtilGame20updateMatchHudStateAEv
    b f73_L3
f73_L0:
    ldr r1, [lr]
    ldr r0, [lr, #4]
    sub r3, r2, r1
    sub r2, r4, r0
    b f73_L2
f73_L1:
    ldr r3, [lr]
    ldr r1, [lr, #0xc]
    ldmib lr, {r0, r12}
    sub r12, r12, r3
    sub r1, r1, r0
    sub r2, r2, r12, asr #1
    sub r1, r4, r1, asr #1
    sub r3, r2, r3
    sub r2, r1, r0
f73_L2:
    mov r0, r3, asr #0xb
    mov r1, r2, asr #0xb
    add r0, r3, r0, lsr #20
    add r1, r2, r1, lsr #20
    mov r2, r0, asr #0xc
    mov r0, r1, asr #0xc
    str r2, [r5]
f73_L3:
    str r0, [r5, #4]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchCameraOffsetB(void)
{

}
#else
asm void CUtilGame::updateMatchCameraOffsetB(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r4, r2
    mov r6, r3
    mov r5, r1
    mov r1, r4
    mov r2, r6
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldr r1, [sp, #0x10]
    cmp r0, r1
    ble f74_L0
    cmp r5, #0
    movne r0, #0x80000000
    strne r0, [r5]
    strne r0, [r5, #4]
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
f74_L0:
    ldr r0, [r4, #4]
    ldr r1, [r4]
    ldmia r6, {r2, r3}
    sub r0, r3, r0
    sub r1, r2, r1
    bl FX_Atan2Idx
    cmp r5, #0
    beq f74_L1
    mov r0, r0, asr #4
    mov r1, r0, lsl #1
    add r0, r1, #1
    ldr r2, =FX_SinCosTable_
    mov r1, r1, lsl #1
    mov r0, r0, lsl #1
    ldrsh r1, [r2, r1]
    ldr r12, [sp, #0x10]
    ldrsh r0, [r2, r0]
    smull r1, r2, r12, r1
    adds r3, r1, #0x800
    smull r1, r0, r12, r0
    adc r2, r2, #0
    adds r1, r1, #0x800
    mov r3, r3, lsr #0xc
    orr r3, r3, r2, lsl #20
    ldr r12, [r4, #4]
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    ldr r2, [r4]
    add r3, r12, r3
    add r2, r2, r1
    mov r0, r5
    add r1, r5, #4
    stmia r5, {r2, r3}
    bl _Z21ClampPosToFieldBoundsPlS_
f74_L1:
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchCameraOffsetC(void)
{

}
#else
asm void CUtilGame::updateMatchCameraOffsetC(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #8
    mov r4, r2
    movs r5, r1
    cmpne r4, #0
    mov r7, r0
    mov r6, r3
    addeq sp, sp, #8
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    addeq sp, sp, #8
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r7
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    addeq sp, sp, #8
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    bl _ZN13STacticsState10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    addne sp, sp, #8
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r6, #0
    beq f75_L5
    cmp r6, #1
    beq f75_L0
    cmp r6, #2
    bne f75_L5
    ldr r0, [r5]
    add sp, sp, #8
    rsb r0, r0, #0x64
    str r0, [r5]
    ldr r0, [r4]
    rsb r0, r0, #0x64
    str r0, [r4]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f75_L0:
    ldr r0, [r5]
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble f75_L1
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b f75_L2
f75_L1:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
f75_L2:
    bl _ffix
    str r0, [sp, #4]
    ldr r0, [r4]
    cmp r0, #0
    mov r0, r0, lsl #0xc
    ble f75_L3
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b f75_L4
f75_L3:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
f75_L4:
    bl _ffix
    str r0, [sp]
    add r0, sp, #4
    add r1, sp, #0
    bl _Z20UpdateMatchCameraPanii
    ldr r1, [sp, #4]
    mov r0, r1, asr #0xb
    add r0, r1, r0, lsr #20
    mov r0, r0, asr #0xc
    str r0, [r5]
    ldr r1, [sp]
    add sp, sp, #8
    mov r0, r1, asr #0xb
    add r0, r1, r0, lsr #20
    mov r0, r0, asr #0xc
    str r0, [r4]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
f75_L5:
    ldr r0, [r5]
    rsb r0, r0, #0
    str r0, [r5]
    ldr r0, [r4]
    rsb r0, r0, #0
    str r0, [r4]
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setMatchActive(int mode)
{
    (void)mode;
}
#else
asm void CUtilGame::setMatchActive(int mode)
{
    stmfd sp!, {r4, r5, r6, lr}
    movs r5, r1
    mov r6, r0
    mov r4, #0
    str r4, [r6, #0x37c]
    streq r4, [r6, #0x380]
    ldmeqfd sp!, {r4, r5, r6, pc}
    bl _Z21IsMatchCameraInvertedv
    cmp r0, #0
    subeq r0, r4, #0x20
    streq r0, [r6, #0x380]
    ldmeqfd sp!, {r4, r5, r6, pc}
    cmp r5, #1
    moveq r0, #0x20
    streq r0, [r6, #0x380]
    ldmeqfd sp!, {r4, r5, r6, pc}
    cmp r5, #2
    streq r4, [r6, #0x380]
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateBallCameraCenterOffset(void)
{

}
#else
asm void CUtilGame::updateBallCameraCenterOffset(void)
{
    stmfd sp!, {r4, lr}
    ldr r1, =gBall
    ldr r12, =gPlayFrameCount
    ldmia r1, {r4, lr}
    mov r1, r4, asr #0xb
    mov r2, lr, asr #0xb
    ldr r3, =gPlayEventCount
    add r1, r4, r1, lsr #20
    ldr r12, [r12]
    add r2, lr, r2, lsr #20
    cmp r12, r1, asr #12
    mov r4, r1, asr #0xc
    addle r1, r12, #0x100
    mov lr, r2, asr #0xc
    ldr r3, [r3]
    cmple r4, r1
    ldmgefd sp!, {r4, pc}
    cmp lr, r3
    ldmltfd sp!, {r4, pc}
    add r1, r3, #0xc0
    cmp lr, r1
    ldmgefd sp!, {r4, pc}
    sub r2, r4, r12
    sub r1, lr, r3
    rsb r2, r2, #0x80
    rsb r1, r1, #0x60
    str r2, [r0, #0x37c]
    str r1, [r0, #0x380]
    ldmfd sp!, {r4, pc}
}
#endif

void CUtilGame::setMatchHudActive(int active)
{
    this->matchHudActive = active;
}

#ifdef NONMATCHING
void CUtilGame::startMatchClock(void)
{

}
#else
asm void CUtilGame::startMatchClock(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    ldr r4, =gUtilGame
    mov r8, r0
    ldr r0, [r4]
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    beq f79_L0
    ldr r0, [r4]
    mov r1, #1
    bl _ZN9CUtilGame18getEventPacketDataEi
    cmp r0, #0
    beq f79_L0
    ldr r2, [r0, #4]
    ldr r3, [r0]
    mov r1, r2, asr #0xb
    mov r0, r3, asr #0xb
    add r0, r3, r0, lsr #20
    add r1, r2, r1, lsr #20
    mov r3, r0, asr #0xc
    mov r2, r1, asr #0xc
    mov r0, r8
    sub r1, r3, #0x80
    sub r2, r2, #0x60
    bl _ZN9CUtilGame14setFieldScrollEii
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
f79_L0:
    ldr r0, [r8, #0x378]
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r1, =gPlayFrameCount
    ldr r0, =gPlayEventCount
    ldr r4, [r1]
    ldr r5, [r0]
    bl _Z20SetMatchCameraTargetii
    ldr r1, [r8, #0x384]
    cmp r1, r0
    beq f79_L1
    str r0, [r8, #0x384]
    mov r0, r8
    mov r1, #1
    bl _ZN9CUtilGame14setMatchActiveEi
f79_L1:
    ldr r1, [r8, #0x388]
    ldr r0, [r8, #0x37c]
    cmp r1, #1
    ldreq r6, [r8, #0x38c]
    ldreq r7, [r8, #0x390]
    ldrne r2, =gBall
    ldr r1, [r8, #0x380]
    ldmneia r2, {r6, r7}
    mov r2, r6, asr #0xb
    add r2, r6, r2, lsr #20
    mov r3, r7, asr #0xb
    ldr r6, [r8, #0x378]
    add r3, r7, r3, lsr #20
    add r2, r0, r2, asr #12
    add r0, r1, r3, asr #12
    cmp r6, #2
    sub r6, r2, #0x80
    sub r7, r0, #0x60
    bne f79_L5
    ldr r1, [r8, #0x394]
    cmp r1, #0
    beq f79_L5
    cmp r6, r4
    bge f79_L2
    sub r2, r1, #1
    sub r0, r4, r6
    add r0, r2, r0
    bl _s32_div_f
    sub r4, r4, r0
f79_L2:
    cmp r6, r4
    ble f79_L3
    ldr r1, [r8, #0x394]
    sub r0, r6, r4
    sub r2, r1, #1
    add r0, r2, r0
    bl _s32_div_f
    add r4, r4, r0
f79_L3:
    cmp r7, r5
    bge f79_L4
    ldr r1, [r8, #0x394]
    sub r0, r5, r7
    sub r2, r1, #1
    add r0, r2, r0
    bl _s32_div_f
    sub r5, r5, r0
f79_L4:
    cmp r7, r5
    ble f79_L6
    ldr r1, [r8, #0x394]
    sub r0, r7, r5
    sub r2, r1, #1
    add r0, r2, r0
    bl _s32_div_f
    add r5, r5, r0
    b f79_L6
f79_L5:
    mov r0, #8
    mov r4, r6
    mov r5, r7
    str r0, [r8, #0x394]
f79_L6:
    mov r0, r8
    mov r1, r4
    mov r2, r5
    bl _ZN9CUtilGame14setFieldScrollEii
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif
