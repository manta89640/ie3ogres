// clang-format off
#include "CTeamTacticsTable.hpp"
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern BOOL IsSameTeam(int a, int b);

class CDistanceMap
{
public:
    void refreshCache(void);
};

extern "C" {
void _Z10IsSameTeamii(void);
void _Z14GetPenaltyAreai(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z14GetUnitTeamIdxi(void);
void _Z14GetUserTeamIdxv(void);
void _Z15GetGoalAreaRecti(void);
void _Z16AreUnitsSameTeamP4UnitS0_(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z16IsUnitBallHolderP4Unit(void);
void _Z16UnitHasWaypointsPK4Unit(void);
void _Z17FieldRectContainsPK9FieldRectPK8FieldPos(void);
void _Z17GetTeamGoalBoundsi(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18InvalidateFieldPosPv(void);
void _Z18IsAngleWithinRangettt(void);
void _Z19CalcAngleBetweenPosPKvS0_(void);
void _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl(void);
void _Z19GetTeamByWirelessIdi(void);
void _Z19IsTeamCpuControlledi(void);
void _Z19IsWirelessMatchModev(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z20NotifyMatchBallEventi(void);
void _Z21ClampPosToFieldBoundsPlS_(void);
void _Z22GetMiniBattleMatchFlagv(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _Z23GetTeamCurrentGoalScorei(void);
void _Z24ResetPlayScreenBallPlanePv(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink12isMiniBattleEv(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN11CLogicThink17getTeamMatchStatsEi(void);
void _ZN11CLogicThink16getUnitMatchDataEP4Unit(void);
void _ZN11CLogicThink18getMatchRuleConfigEv(void);
void _ZN11CLogicThink18getShootCommandIdxEP4Unit(void);
void _ZN12CBallPhysics13getStepLengthEP9BallState(void);
void _ZN12CDistanceMap12refreshCacheEv(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib(void);
void _ZN4Unit10getElementEv(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit11getSaveDataEv(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit12isFieldFlag2Ev(void);
void _ZN4Unit12isFieldFlag8Ev(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN4Unit13setFieldStateEht(void);
void _ZN4Unit14getThinkActionEv(void);
void _ZN4Unit14isActionLockedEv(void);
void _ZN4Unit15incrementStat90Ev(void);
void _ZN4Unit15incrementStat94Ev(void);
void _ZN4Unit15incrementStat98Ev(void);
void _ZN4Unit15incrementStat9CEv(void);
void _ZN4Unit16setStatCounter20Ei(void);
void _ZN4Unit16setStatCounter24Ei(void);
void _ZN4Unit16setStatCounter28Ei(void);
void _ZN4Unit8getLevelEv(void);
void _ZN6Random5RandAEm(void);
void _ZN6Random5RandBEm(void);
void _ZN9BallState12setNoArcFlagEh(void);
void _ZN9BallState13setBallFlag80Ei(void);
void _ZN9BallState14setShootFlag08Ei(void);
void _ZN9BallState21isSameTeamAsLastOwnerEi(void);
void _ZN9CUtilGame10isSameUnitEP4UnitS1_(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame14isUnitDefenderEP4Unit(void);
void _ZN9CUtilGame15getPkGoalkeeperEi(void);
void _ZN9CUtilGame15isInPenaltyAreaEiPK8FieldPos(void);
void _ZN9CUtilGame15launchClearBallEv(void);
void _ZN9CUtilGame15launchShootBallElliiiii(void);
void _ZN9CUtilGame15resetShootMeterEv(void);
void _ZN9CUtilGame15stunUnitOnPitchEP4Unit(void);
void _ZN9CUtilGame15syncUnitPrevPosEP4Unit(void);
void _ZN9CUtilGame16assignBallToUnitEiiiii(void);
void _ZN9CUtilGame16getFieldAreaRectEi(void);
void _ZN9CUtilGame16getGoalNetDepthYEil(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16getUnitMoveSpeedEP4Unit(void);
void _ZN9CUtilGame16hasBallTargetPosEP9BallState(void);
void _ZN9CUtilGame16isAngleClockwiseEii(void);
void _ZN9CUtilGame22isPenaltyShootoutPhaseEv(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _ZN9CUtilGame16isShootMeterFullEv(void);
void _ZN9CUtilGame18isPastFarShootLineEil(void);
void _ZN9CUtilGame16setUnitTargetPosEP4Unitll(void);
void _ZN9CUtilGame16stopUnitMovementEP4Unit(void);
void _ZN9CUtilGame17advanceShootMeterEi(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17getMatchCalcParamEi(void);
void _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData(void);
void _ZN9CUtilGame17isBallZonePkShootEi(void);
void _ZN9CUtilGame17isKeeperAbleToActEP4Unit(void);
void _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_(void);
void _ZN9CUtilGame17launchThrowInBallEv(void);
void _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll(void);
void _ZN9CUtilGame17onFielderTrapBallEP4Unit(void);
void _ZN9CUtilGame17setMatchEventModeEi(void);
void _ZN9CUtilGame17setMatchPlayStateEi(void);
void _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos(void);
void _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl(void);
void _ZN9CUtilGame18faceUnitTowardBallEP4Unit(void);
void _ZN9CUtilGame20getCurrentReplayBallEi(void);
void _ZN9CUtilGame18getTeamOnPitchSideEi(void);
void _ZN9CUtilGame18getTeamTacticsModeEi(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame18isAwayClearAllowedEv(void);
void _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos(void);
void _ZN9CUtilGame18isSetPieceBallZoneEi(void);
void _ZN9CUtilGame18setTeamLastKickPosEP4Unitll(void);
void _ZN9CUtilGame18setTeamTacticsModeEii(void);
void _ZN9CUtilGame11setUnitStunEP4Unittibi(void);
void _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i(void);
void _ZN9CUtilGame19applyShootCurveSpinEP9BallStatel(void);
void _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim(void);
void _ZN9CUtilGame19getTeamOffsideLineYEilih(void);
void _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi(void);
void _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih(void);
void _ZN9CUtilGame19hasElementAdvantageEii(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i(void);
void _ZN9CUtilGame19notifyBallKickEventEi(void);
void _ZN9CUtilGame10recordGoalEi(void);
void _ZN9CUtilGame19releaseBallFromUnitEP4Uniti(void);
void _ZN9CUtilGame19setupShootRecordNowEP4UnitS1_P11ShootRecord(void);
void _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_(void);
void _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti(void);
void _ZN9CUtilGame20clearPassTargetStateEv(void);
void _ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1_(void);
void _ZN9CUtilGame20getTeamShootLineFarYEi(void);
void _ZN9CUtilGame20getUnitDefensePosPtrEi(void);
void _ZN9CUtilGame20getUnitFormationSlotEP4Unit(void);
void _ZN9CUtilGame20getUnitMoveTargetPosEP4UnitP8FieldPos(void);
void _ZN9CUtilGame20getUnitOffensePosPtrEi(void);
void _ZN9CUtilGame20isCommandEventActiveEv(void);
void _ZN9CUtilGame20isMatchEventFlagASetEv(void);
void _ZN9CUtilGame20resetPassTargetStateEv(void);
void _ZN9CUtilGame20resetUnitThinkActionEP4Uniti(void);
void _ZN9CUtilGame21doesBallPathCrossUnitEP4Unit(void);
void _ZN9CUtilGame22countTeamUnitsAheadOfYEiilmi(void);
void _ZN9CUtilGame21applyShootStunToUnitsEP4Uniti(void);
void _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos(void);
void _ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2_(void);
void _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit(void);
void _ZN9CUtilGame21getActiveEventSubTypeEv(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21getForwardPosFromBallEP4UnitlP8FieldPos(void);
void _ZN9CUtilGame21getTeamOffenseFormPosEiP14SFormationSlot(void);
void _ZN9CUtilGame21getTeamShootLineNearYEi(void);
void _ZN9CUtilGame21getUnitTeamBasePosPtrEP4Unit(void);
void _ZN9CUtilGame10hasTeamWonEii(void);
void _ZN9CUtilGame21isBallAboveHeadHeightEl(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame17getMatchPlayStateEv(void);
void _ZN9CUtilGame15resetFeverStateEi(void);
void _ZN9CUtilGame21updateUnitStaminaStepEP4Unit(void);
void _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i(void);
void _ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1_(void);
void _ZN9CUtilGame22clearAllUnitFieldFlagsEv(void);
void _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm(void);
void _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit(void);
void _ZN9CUtilGame22findNearestSupportUnitEP4Unit(void);
void _ZN9CUtilGame22getSignedForwardOffsetEil(void);
void _ZN9CUtilGame22getUnitThinkActionDataEP4Unit(void);
void _ZN9CUtilGame22invalidateOffsideLinesEv(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame18isPeriodTransitionEv(void);
void _ZN9CUtilGame22notifyTeamGoalConcededEP4Unit(void);
void _ZN9CUtilGame22setTeamShootChainStateEii(void);
void _ZN9CUtilGame22startShootCameraEffectEi(void);
void _ZN9CUtilGame22thinkActionIdleDribbleEP4Unit(void);
void _ZN9CUtilGame22triggerActionFlagUnitsEtmP4Unit(void);
void _ZN9CUtilGame22tryDribblePastDefenderEP4Unit(void);
void _ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos(void);
void _ZN9CUtilGame23advanceShootChainRecordEP11ShootRecordhh(void);
void _ZN9CUtilGame17rollCpuMoveChanceEP4Unit(void);
void _ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState(void);
void _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii(void);
void _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i(void);
void _ZN9CUtilGame23findNearestActiveKeeperEi(void);
void _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl(void);
void _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit(void);
void _ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei(void);
void _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit(void);
void _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit(void);
void _ZN9CUtilGame23updateCommandEventStateEP4Uniti(void);
void _ZN9CUtilGame18rollCpuShootChanceEP4Unit(void);
void _ZN9CUtilGame17rollCpuPassChanceEP4Unit(void);
void _ZN9CUtilGame18rollCpuSkillChanceEP4Unit(void);
void _ZN9CUtilGame23updateUnitFormationStepEP4Unit(void);
void _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState(void);
void _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit(void);
void _ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2_(void);
void _ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit(void);
void _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos(void);
void _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit(void);
void _ZN9CUtilGame24findThroughPassTargetPosEP4UnitP8FieldPosS3_Pi(void);
void _ZN9CUtilGame24getRelativeAngleToTargetEP4Unitll(void);
void _ZN9CUtilGame24getUnitDistanceRankToPosEP4Unitllm(void);
void _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll(void);
void _ZN9CUtilGame24rollUnitPassTargetChanceEP4Unit(void);
void _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti(void);
void _ZN9CUtilGame24triggerCpuAutoShootCheckEv(void);
void _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l(void);
void _ZN9CUtilGame24updateUnitSetPieceMotionEP4Unit(void);
void _ZN9CUtilGame25activateCommandEventTimerEiii(void);
void _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos(void);
void _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos(void);
void _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph(void);
void _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_(void);
void _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil(void);
void _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl(void);
void _ZN9CUtilGame25isBallGroundTypeCatchableEh(void);
void _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl(void);
void _ZN9CUtilGame25onSpecialCommandTriggeredEi(void);
void _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph(void);
void _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit(void);
void _ZN9CUtilGame26isUnitWithinBallHolderDistEP4Unitl(void);
void _ZN9CUtilGame26updateKickoffIdleUnitThinkEP4Unit(void);
void _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i(void);
void _ZN9CUtilGame27getRandomForwardPosFromBallEP4UnitlP8FieldPos(void);
void _ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit(void);
void _ZN9CUtilGame29updateUnitBallPossessionThinkEP4Unit(void);
void _fadd(void);
void _ffix(void);
void _fflt(void);
void _ffltu(void);
void _fsub(void);
void _s32_div_f(void);
extern u8 gGameData[];
extern u8 gMatchThinkZeroBuf[];
extern u8 gWirelessUtil[];
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii(void) {}
#else
extern "C" asm void _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0xc
    mov r6, r0
    mov r7, #1
    mov r5, r1
    mov r4, r2
    mov r8, r3
    strb r7, [r6, #0x344]
    bl _ZN9CUtilGame22isPenaltyShootoutPhaseEv
    cmp r0, #0
    addne sp, sp, #0xc
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, pc}
    cmp r5, #0
    addeq sp, sp, #0xc
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    ldr r0, =gBall
    ldrb r0, [r0, #0x5f]
    tst r0, #0x40
    moveq r7, #0
    cmp r7, #0
    bne L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150398
    ldr r0, =gBall
    ldrb r0, [r0, #0x58]
    cmp r0, #0x16
    bne L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021503F0
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150398:
    mov r0, r5
    bl _Z20GetOpponentPitchSideP4Unit
    mov r9, r0
    ldr r7, =gBall
    add r3, sp, #4
    str r3, [sp]
    mov r0, r6
    mov r1, r7
    mov r2, r9
    mov r3, #0x78
    bl _ZN9CUtilGame17launchThrowInBallEv
    cmp r0, #0
    beq L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021503F0
    mov r0, r6
    mov r1, r9
    mov r2, #0x4000
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    ldr r2, [sp, #8]
    ldr r1, [sp, #4]
    add r0, r2, r0
    str r1, [r7, #0x18]
    str r0, [r7, #0x1c]
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021503F0:
    ldr r2, [sp, #0x28]
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22notifyTeamGoalConcededEP4Unit
    mov r1, #2
    mov r0, r6
    mov r2, r1
    mov r3, r5
    bl _ZN9CUtilGame22triggerActionFlagUnitsEtmP4Unit
    mov r0, r6
    mov r1, r5
    mov r2, r8
    bl _ZN9CUtilGame21applyShootStunToUnitsEP4Uniti
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState
    mov r0, r6
    mov r9, #0
    mov r1, r9
    bl _ZN9CUtilGame23findNearestActiveKeeperEi
    mov r0, r6
    mov r7, #1
    mov r1, r7
    bl _ZN9CUtilGame23findNearestActiveKeeperEi
    str r8, [sp]
    mov r0, r6
    mov r1, r9
    mov r2, r5
    mov r3, r4
    bl _ZN9CUtilGame22findNearestSupportUnitEP4Unit
    str r8, [sp]
    mov r0, r6
    mov r1, r7
    mov r2, r5
    mov r3, r4
    bl _ZN9CUtilGame22findNearestSupportUnitEP4Unit
    sub r0, r7, #2
    strb r0, [r6, #0x1a7]
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    bne L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150514
    add r7, r6, #0xa4
    b L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021504F4
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021504A0:
    mov r0, r6
    mov r1, r9
    bl _ZN9CUtilGame20getUnitOffensePosPtrEi
    mov r8, r0
    bl _Z18InvalidateFieldPosPv
    add r0, r7, r9, lsl #3
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    beq L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021504F0
    ldrb r1, [r4, #0x58]
    mov r0, r6
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    addeq r1, r6, r9, lsl #3
    ldreq r0, [r1, #0xa4]
    streq r0, [r8]
    ldreq r0, [r1, #0xa8]
    streq r0, [r8, #4]
    add r0, r7, r9, lsl #3
    bl _Z18InvalidateFieldPosPv
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021504F0:
    add r9, r9, #1
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021504F4:
    cmp r9, #2
    blt L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021504A0
    b L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150584
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150500:
    mov r0, r6
    mov r1, r9
    bl _ZN9CUtilGame20getUnitDefensePosPtrEi
    bl _Z18InvalidateFieldPosPv
    add r9, r9, #1
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150514:
    cmp r9, #5
    blt L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150500
    mov r9, #0
    add r8, r6, #0xa4
    mov r7, #4
    b L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__0215057C
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__0215052C:
    add r0, r8, r9, lsl #3
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150578
    ldrb r1, [r4, #0x58]
    mov r0, r6
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    bne L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150570
    mov r0, r6
    mov r1, r7
    bl _ZN9CUtilGame20getUnitDefensePosPtrEi
    add r2, r6, r9, lsl #3
    ldr r1, [r2, #0xa4]
    str r1, [r0]
    ldr r1, [r2, #0xa8]
    str r1, [r0, #4]
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150570:
    add r0, r8, r9, lsl #3
    bl _Z18InvalidateFieldPosPv
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150578:
    add r9, r9, #1
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__0215057C:
    cmp r9, #2
    blt L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__0215052C
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__02150584:
    ldrb r1, [r4, #0x58]
    mov r0, r6
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    beq L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021505A4
    ldr r0, =g3DFieldSprite
    ldr r0, [r0]
    bl _Z24ResetPlayScreenBallPlanePv
L__ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii__021505A4:
    mov r2, #0
    mov r0, r6
    mov r1, r5
    strb r2, [r6, #0x367]
    bl _ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei(void) {}
#else
extern "C" asm void _ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x6c
    ldr r5, =gBall
    mov r4, r0
    mov r11, r1
    mov r10, #0
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, r10
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r5, #0x5f]
    tst r0, #2
    movne r0, #1
    moveq r0, r10
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r5, #0x5f]
    tst r0, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r11
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r4
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r1, [r5, #0x58]
    mov r0, r4
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r5, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r5, #0x5f]
    tst r0, #0x20
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r5, #0x5f]
    tst r0, #0x10
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r1, [r5, #0x58]
    mov r0, r4
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r4
    mov r1, r11
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__02150730
    mov r0, r4
    mov r1, r11
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #0
    addne sp, sp, #0x6c
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__02150730:
    ldrh r0, [r5, #0x52]
    ldr r1, =FX_SinCosTable_
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r2, r0, #1
    mov r2, r2, lsl #1
    mov r0, r0, lsl #1
    ldrsh r3, [r1, r2]
    ldrsh r0, [r1, r0]
    mov r2, #0x10000
    umull r1, r8, r3, r2
    mov r3, r3, asr #0x1f
    mla r8, r3, r2, r8
    umull r7, r6, r0, r2
    mov r3, r0, asr #0x1f
    mla r6, r3, r2, r6
    adds r1, r1, #0x800
    adc r0, r8, #0
    adds r7, r7, #0x800
    mov r8, r1, lsr #0xc
    orr r8, r8, r0, lsl #20
    ldr r3, [r5]
    adc r1, r6, #0
    add r3, r3, r8
    mov r2, r7, lsr #0xc
    orr r2, r2, r1, lsl #20
    ldr r0, [r5, #4]
    str r3, [sp, #0xc]
    add r0, r0, r2
    str r0, [sp, #0x10]
    ldr r1, =0x00210001
    add r0, sp, #0x14
    stmia sp, {r0, r1}
    add r1, sp, #0xc
    mov r0, r4
    add r3, sp, #0x40
    mov r2, #0xb
    str r11, [sp, #8]
    mov r8, #0
    bl _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
    mov r9, r0
    mov r0, r11
    bl _ZN4Unit8getLevelEv
    add r6, r0, #0xc
    add r7, r0, #8
    b L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__02150850
L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__021507E8:
    add r0, sp, #0x14
    ldr r0, [r0, r8, lsl #2]
    cmp r0, #0x1c000
    bgt L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__0215084C
    add r0, sp, #0x40
    ldr r0, [r0, r8, lsl #2]
    bl _Z7GetUniti
    movs r10, r0
    beq L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__0215084C
    bl _ZN4Unit8getLevelEv
    cmp r0, r7
    blt L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__0215084C
    mov r0, r10
    mov r5, #8
    bl _ZN4Unit8getLevelEv
    cmp r0, r6
    movge r5, #9
    mov r0, #0x64
    bl _ZN6Random5RandAEm
    mov r1, r5
    mov r5, r0
    mov r0, r4
    bl _ZN9CUtilGame17getMatchCalcParamEi
    cmp r5, r0
    blo L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__02150858
L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__0215084C:
    add r8, r8, #1
L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__02150850:
    cmp r8, r9
    blt L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__021507E8
L__ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei__02150858:
    cmp r8, r9
    mov r5, #0
    mov r6, #1
    addeq sp, sp, #0x6c
    moveq r0, r5
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r2, [r10, #0x84]
    ldr r1, [sp, #0x10]
    ldr r0, [sp, #0xc]
    mov r3, r6
    stmia r2, {r0, r1}
    str r6, [sp]
    str r5, [sp, #4]
    ldrsh r1, [r10, #0x94]
    mov r0, r4
    mov r2, r5
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    mov r0, r10
    bl _ZN4Unit10getTeamIdxEv
    mov r2, r0, lsl #1
    add r3, r4, #0x2e8
    ldrh r1, [r3, r2]
    mov r0, r4
    add r1, r1, #1
    strh r1, [r3, r2]
    bl _ZN9CUtilGame20resetPassTargetStateEv
    ldrsh r1, [r11, #0x94]
    mov r0, r4
    mov r2, #6
    bl _ZN9CUtilGame22startShootCameraEffectEi
    mov r0, r4
    mov r1, r11
    mov r2, #0x3c
    mov r3, r6
    stmia sp, {r5, r6}
    bl _ZN9CUtilGame11setUnitStunEP4Unittibi
    mov r0, r6
    add sp, sp, #0x6c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26resetAllUnitDefenseTargetsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame26resetAllUnitDefenseTargetsEv(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r4, #0
L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__0215090C:
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r1, r0
    beq L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__02150928
    mov r0, r6
    bl _ZN9CUtilGame26updateKickoffIdleUnitThinkEP4Unit
L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__02150928:
    add r4, r4, #1
    cmp r4, #0x16
    blt L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__0215090C
    mov r5, #0
    add r4, r6, #0xa4
L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__0215093C:
    add r0, r4, r5, lsl #3
    bl _Z18InvalidateFieldPosPv
    add r5, r5, #1
    cmp r5, #2
    blt L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__0215093C
    mov r4, #0
L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__02150954:
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame20getUnitDefensePosPtrEi
    bl _Z18InvalidateFieldPosPv
    add r4, r4, #1
    cmp r4, #5
    blt L__ZN9CUtilGame26resetAllUnitDefenseTargetsEv__02150954
    mov r0, r6
    bl _ZN9CUtilGame20clearPassTargetStateEv
    mov r0, r6
    mov r1, #1
    bl _ZN9CUtilGame15resetFeverStateEi
    mov r0, r6
    bl _ZN9CUtilGame22clearAllUnitFieldFlagsEv
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame16onBallOutOfBoundsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame16onBallOutOfBoundsEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x1c
    mov r8, r1
    mov r9, r0
    mov r0, r8
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame16onBallOutOfBoundsEv__021509D4
    mov r0, r9
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    bne L__ZN9CUtilGame16onBallOutOfBoundsEv__021509D4
    ldrsh r1, [r8, #0x94]
    mov r0, r9
    bl _ZN9CUtilGame17onFielderTrapBallEP4Unit
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame16onBallOutOfBoundsEv__021509D4:
    ldr r1, [r8, #0x84]
    mov r0, r8
    ldr r6, [r1, #4]
    ldr r7, [r1]
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z23GetOpponentTeamIdxByIdxi
    ldrsh r1, [r8, #0x94]
    mov r4, #1
    mov r5, #0
    str r1, [sp]
    str r0, [sp, #4]
    add r0, sp, #0x10
    str r5, [sp, #8]
    str r0, [sp, #0xc]
    mov r1, r7
    mov r2, r6
    mov r0, r9
    mov r3, r4
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    mov r6, r0
    mov r0, r8
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    cmpne r6, #0
    ldrne r0, [sp, #0x10]
    cmpne r0, #0x20000
    bge L__ZN9CUtilGame16onBallOutOfBoundsEv__02150AD0
    str r5, [sp]
    str r4, [sp, #4]
    ldrsh r1, [r8, #0x94]
    mov r0, r9
    mov r2, r5
    mov r3, r4
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    mov r5, #0x6e000
    add r2, sp, #0x14
    mov r0, r9
    mov r1, r8
    mov r3, r4
    str r5, [sp]
    bl _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil
    ldr r1, =gBall
    mov r0, r9
    ldr r1, [r1, #0x30]
    mov r4, #2
    bl _ZN9CUtilGame21isBallAboveHeadHeightEl
    cmp r0, #0
    mov r0, r9
    movne r4, #0xa
    bl _ZN9CUtilGame14getBallZoneIdxEv
    str r0, [sp]
    mov r0, #1
    str r0, [sp, #4]
    mov r0, #0
    str r0, [sp, #8]
    str r0, [sp, #0xc]
    ldr r1, [sp, #0x14]
    ldr r2, [sp, #0x18]
    mov r0, r9
    mov r3, r4
    bl _ZN9CUtilGame15launchShootBallElliiiii
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame16onBallOutOfBoundsEv__02150AD0:
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    ldrsh r1, [r8, #0x94]
    mov r0, r9
    mov r3, #1
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23isBallUncatchableInPlayEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame23isBallUncatchableInPlayEv(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, pc}
    ldr r0, =gBall
    ldrb r0, [r0, #0x5b]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, pc}
    ldr r1, =gBall
    mov r0, r4
    ldrb r1, [r1, #0x58]
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    movne r0, #0
    moveq r0, #1
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame15onBallTrapLooseEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame15onBallTrapLooseEP4Uniti(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x20
    mov r5, r1
    mov r6, r0
    mov r0, r5
    mov r4, r2
    bl _ZN4Unit14getThinkActionEv
    ldr r2, [r5, #0x84]
    mov r8, #0
    str r0, [sp, #0x10]
    mov r0, r6
    mov r1, r8
    ldrb r11, [r2, #0x1a]
    bl _ZN9CUtilGame20getCurrentReplayBallEi
    mov r7, r0
    mov r0, r6
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r9, r0
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21getUnitTeamBasePosPtrEP4Unit
    mov r10, r0
    ldrb r1, [r7, #0x25]
    mov r0, r6
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    mov r7, r0
    cmp r10, #0
    beq L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150BE8
    mov r0, r10
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150BE8
    cmp r4, #0xf
    cmpne r4, #9
    beq L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150BE8
    cmp r4, #0x14
    bne L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CBC
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150BE8:
    mov r10, #0
    cmp r4, #0xf
    moveq r10, #0x32
    beq L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C00
    cmp r4, #9
    moveq r10, #0x14
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C00:
    cmp r10, #0
    blt L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CA8
    cmp r9, #0
    beq L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C20
    ldrsh r1, [r9, #0xa]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r8, r0
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C20:
    cmp r8, #0
    beq L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C4C
    ldrb r0, [r8, #0x12]
    cmp r0, #2
    bne L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C4C
    add r3, sp, #0x14
    mov r0, r6
    mov r1, r5
    mov r2, #0x78000
    bl _ZN9CUtilGame21getForwardPosFromBallEP4UnitlP8FieldPos
    b L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CA0
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C4C:
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    cmp r0, r10
    bhs L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C80
    mov r8, #0xf
    add r2, sp, #0x14
    add r3, sp, #0x1c
    mov r0, r6
    mov r1, r5
    str r8, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    bne L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CA0
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150C80:
    mov r2, #0x3c000
    cmp r4, #0x14
    moveq r2, r2, asr #1
    add r3, sp, #0x14
    mov r0, r6
    mov r1, r5
    moveq r4, #9
    bl _ZN9CUtilGame27getRandomForwardPosFromBallEP4UnitlP8FieldPos
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CA0:
    add r10, sp, #0x14
    b L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CBC
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CA8:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame19setupShootRecordNowEP4UnitS1_P11ShootRecord
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150CBC:
    mov r8, #1
    str r8, [sp]
    str r8, [sp, #4]
    ldrsh r1, [r5, #0x94]
    mov r3, #0
    cmp r4, #9
    cmpne r4, #0xf
    movne r3, #1
    mov r0, r6
    mov r2, #0
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    cmp r4, #0xf
    bne L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150D7C
    mov r0, r6
    bl _ZN9CUtilGame14getBallZoneIdxEv
    str r0, [sp]
    mov r0, #0
    str r0, [sp, #4]
    str r0, [sp, #8]
    str r0, [sp, #0xc]
    mov r3, r4
    ldmia r10, {r1, r2}
    mov r0, r6
    bl _ZN9CUtilGame15launchShootBallElliiiii
    str r8, [sp]
    ldr r2, [sp, #0x10]
    mov r3, r11
    mov r0, r6
    mov r1, r5
    str r7, [sp, #4]
    bl _ZN9CUtilGame25onSpecialCommandTriggeredEi
    cmp r7, #0
    cmpne r9, #0
    beq L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150D58
    mov r0, r6
    mov r1, r9
    mov r2, r8
    mov r3, #2
    bl _ZN9CUtilGame23advanceShootChainRecordEP11ShootRecordhh
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150D58:
    ldrsh r2, [r5, #0x94]
    ldr r0, =gBall
    mov r1, #0x10
    str r2, [r0, #0x4c]
    ldrb r2, [r0, #0x58]
    add sp, sp, #0x20
    strb r2, [r0, #0x59]
    strb r1, [r0, #0x58]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150D7C:
    cmp r7, #0
    mov r7, #0
    cmpne r9, #0
    beq L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150E64
    cmp r4, #9
    bne L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150E64
    mov r0, r6
    bl _ZN9CUtilGame14getBallZoneIdxEv
    str r0, [sp]
    mov r0, r7
    str r0, [sp, #4]
    str r0, [sp, #8]
    str r0, [sp, #0xc]
    mov r0, r6
    mov r3, r4
    ldmia r10, {r1, r2}
    bl _ZN9CUtilGame15launchShootBallElliiiii
    ldrsb r0, [r9, #0xc]
    bl _Z14GetUnitTeamIdxi
    mov r4, r0
    mov r0, r5
    bl _Z14GetUnitTeamIdxP4Unit
    mov r7, r0
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame15stunUnitOnPitchEP4Unit
    mov r1, r9
    mov r0, r6
    mov r2, #0
    mov r3, #4
    bl _ZN9CUtilGame23advanceShootChainRecordEP11ShootRecordhh
    cmp r0, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r0, #0xf]
    tst r0, #0x10
    moveq r8, #0
    cmp r8, #0
    addne sp, sp, #0x20
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r4, r7
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r6
    mov r1, #0xd
    bl _ZN9CUtilGame17setMatchPlayStateEi
    mov r1, #2
    mov r0, #7
    add sp, sp, #0x20
    str r1, [r6, #0x1c0]
    str r0, [r6, #0x1bc]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame15onBallTrapLooseEP4Uniti__02150E64:
    mov r0, r5
    mov r1, #4
    mov r2, #0x1e
    bl _ZN4Unit13setFieldStateEht
    mov r0, r6
    bl _ZN9CUtilGame14getBallZoneIdxEv
    str r0, [sp]
    mov r0, #1
    str r0, [sp, #4]
    str r0, [sp, #8]
    str r7, [sp, #0xc]
    mov r0, r6
    mov r3, r4
    ldmia r10, {r1, r2}
    bl _ZN9CUtilGame15launchShootBallElliiiii
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame17onKeeperCatchBallEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame17onKeeperCatchBallEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x10
    mov r6, r0
    mov r5, r1
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r8, #0x1e
    mov r4, r0
    mov r0, r5
    mov r2, r8
    mov r1, #2
    bl _ZN4Unit13setFieldStateEht
    mov r7, #0
    mov r2, r8
    str r7, [sp]
    mov r0, #1
    str r0, [sp, #4]
    mov r0, r6
    mov r1, r5
    mov r3, r7
    bl _ZN9CUtilGame11setUnitStunEP4Unittibi
    mov r2, r7
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame19releaseBallFromUnitEP4Uniti
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    bne L__ZN9CUtilGame17onKeeperCatchBallEP4Unit__02150F34
    ldr r0, =gUtilGame
    ldrh r2, [r4, #0xa]
    ldr r0, [r0]
    mov r1, r5
    bl _ZN9CUtilGame23updateCommandEventStateEP4Uniti
L__ZN9CUtilGame17onKeeperCatchBallEP4Unit__02150F34:
    mov r0, r6
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEi
    mov r0, r6
    mov r1, #7
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r0, r6
    mov r1, r4
    mov r2, #0
    mov r3, #1
    bl _ZN9CUtilGame23advanceShootChainRecordEP11ShootRecordhh
    ldrsh r1, [r5, #0x94]
    ldr r5, =gBall
    mov r4, r0
    str r1, [r5, #0x4c]
    ldrb r1, [r5, #0x58]
    mov r0, #0x10
    strb r1, [r5, #0x59]
    strb r0, [r5, #0x58]
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r5
    mov r2, r0
    add r5, sp, #8
    mov r0, r6
    mov r3, #0x32
    str r5, [sp]
    bl _ZN9CUtilGame17launchThrowInBallEv
    cmp r0, #0
    addeq sp, sp, #0x10
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r0, [sp, #8]
    str r0, [r4]
    ldr r0, [sp, #0xc]
    str r0, [r4, #4]
    ldrb r0, [r4, #0x10]
    orr r0, r0, #0x10
    strb r0, [r4, #0x10]
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame17onFielderTrapBallEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame17onFielderTrapBallEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #8
    mov r4, r1
    mov r5, r0
    mov r0, r4
    bl _Z7GetUniti
    ldr r1, =gBall
    mov r6, r0
    ldr r1, [r1, #0x4c]
    cmp r1, #0
    blt L__ZN9CUtilGame17onFielderTrapBallEP4Unit__02151024
    mov r0, r4
    bl _Z10IsSameTeamii
    cmp r0, #0
    bne L__ZN9CUtilGame17onFielderTrapBallEP4Unit__02151024
    b L__ZN9CUtilGame17onFielderTrapBallEP4Unit__02151040
L__ZN9CUtilGame17onFielderTrapBallEP4Unit__02151024:
    ldr r0, =gBall
    ldrb r0, [r0, #0x5f]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame17onFielderTrapBallEP4Unit__0215105C
L__ZN9CUtilGame17onFielderTrapBallEP4Unit__02151040:
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    add r2, r5, #0x2e8
    mov r1, r0, lsl #1
    ldrh r0, [r2, r1]
    add r0, r0, #1
    strh r0, [r2, r1]
L__ZN9CUtilGame17onFielderTrapBallEP4Unit__0215105C:
    mov r6, #0
    ldr r0, =gBall
    mov r1, r6
    bl _ZN9BallState14setShootFlag08Ei
    mov r2, #1
    str r6, [sp]
    mov r0, r5
    mov r1, r4
    mov r3, r2
    str r6, [sp, #4]
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    add sp, sp, #8
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame17onBallTrapSuccessEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame17onBallTrapSuccessEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r4, =gBall
    mov r7, r0
    mov r6, r1
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r6, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r1, [r4, #0x4c]
    cmp r1, #0
    blt L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021510D4
    ldrsh r0, [r6, #0x94]
    bl _Z10IsSameTeamii
    cmp r0, #0
    beq L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021510EC
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021510D4:
    ldrb r0, [r4, #0x5f]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__02151108
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021510EC:
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    add r2, r7, #0x2e8
    mov r1, r0, lsl #1
    ldrh r0, [r2, r1]
    add r0, r0, #1
    strh r0, [r2, r1]
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__02151108:
    mov r0, r4
    mov r1, #0
    bl _ZN9BallState14setShootFlag08Ei
    ldrsh r5, [r6, #0x94]
    mov r0, r4
    mov r1, r5
    bl _ZN9BallState21isSameTeamAsLastOwnerEi
    cmp r0, #0
    beq L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__02151138
    mov r0, r4
    mov r1, #1
    bl _ZN9BallState13setBallFlag80Ei
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__02151138:
    mov r0, r5, lsl #0x18
    mov r0, r0, asr #0x18
    cmp r5, #0
    str r0, [r4, #0x48]
    mvnge r0, #0
    strge r0, [r4, #0x4c]
    mov r0, #0x80000000
    str r0, [r4, #0x18]
    str r0, [r4, #0x1c]
    ldrb r1, [r4, #0x58]
    mov r5, #0
    mov r0, r4
    strb r1, [r4, #0x59]
    mov r1, r5
    strb r5, [r4, #0x58]
    bl _ZN9BallState12setNoArcFlagEh
    strb r5, [r4, #0x5c]
    strb r5, [r4, #0x5e]
    strb r5, [r4, #0x5f]
    ldr r0, =gGameData
    strh r5, [r4, #0x54]
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    bne L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511F4
    mov r0, r6
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r7
    bl _ZN9CUtilGame20getUnitOffensePosPtrEi
    cmp r0, #0
    beq L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511FC
    bl _Z18InvalidateFieldPosPv
    b L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511FC
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511BC:
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    mov r4, r0
    mov r0, r5
    bl _Z19GetTeamByWirelessIdi
    cmp r4, r0
    beq L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511F0
    mov r0, r7
    mov r1, r5
    bl _ZN9CUtilGame20getUnitDefensePosPtrEi
    cmp r0, #0
    beq L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511F0
    bl _Z18InvalidateFieldPosPv
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511F0:
    add r5, r5, #1
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511F4:
    cmp r5, #5
    blt L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511BC
L__ZN9CUtilGame17onBallTrapSuccessEP4Unit__021511FC:
    mov r0, #2
    bl _Z20NotifyMatchBallEventi
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19onShootChainTriggerEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame19onShootChainTriggerEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #8
    mov r6, r1
    mov r5, #0x1e
    mov r7, r0
    mov r0, r6
    mov r2, r5
    mov r1, #2
    bl _ZN4Unit13setFieldStateEht
    mov r4, #0
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r4
    str r4, [sp]
    mov r12, #1
    str r12, [sp, #4]
    bl _ZN9CUtilGame11setUnitStunEP4Unittibi
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN9CUtilGame19releaseBallFromUnitEP4Uniti
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame18onPassInterceptedEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame18onPassInterceptedEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x10
    mov r5, r1
    mov r7, #0x1e
    mov r6, r0
    mov r0, r5
    mov r2, r7
    mov r4, #0
    mov r1, #2
    bl _ZN4Unit13setFieldStateEht
    mov r0, r6
    mov r1, r5
    mov r2, r7
    mov r3, r4
    str r4, [sp]
    mov r12, #1
    str r12, [sp, #4]
    bl _ZN9CUtilGame11setUnitStunEP4Unittibi
    ldr r1, =gBall
    mov r0, r6
    ldrb r1, [r1, #0x58]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__ZN9CUtilGame18onPassInterceptedEP4Unit__021512DC
    mov r0, r6
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r4, r0
L__ZN9CUtilGame18onPassInterceptedEP4Unit__021512DC:
    cmp r4, #0
    beq L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151328
    ldrsh r1, [r4, #8]
    ldr r0, =0x000001F6
    cmp r1, r0
    bne L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151328
    mov r0, r6
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEi
    mov r0, r6
    mov r1, #0xe
L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151308:
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r2, #0
    mov r0, r6
    mov r1, r4
    mov r3, r2
    bl _ZN9CUtilGame23advanceShootChainRecordEP11ShootRecordhh
    mov r4, r0
    b L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151368
L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151328:
    cmp r4, #0
    beq L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151358
    ldrb r0, [r4, #0xe]
    cmp r0, #2
    cmpne r0, #3
    bne L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151358
    mov r0, r6
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEi
    mov r0, r6
    mov r1, #9
    b L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151308
L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151358:
    mov r0, r6
    mov r1, r5
    mov r2, #0
    bl _ZN9CUtilGame19releaseBallFromUnitEP4Uniti
L__ZN9CUtilGame18onPassInterceptedEP4Unit__02151368:
    cmp r4, #0
    addeq sp, sp, #0x10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    bl _Z20GetOpponentPitchSideP4Unit
    add r5, sp, #8
    mov r2, r0
    ldr r1, =gBall
    mov r0, r6
    mov r3, #0x1e
    str r5, [sp]
    bl _ZN9CUtilGame17launchThrowInBallEv
    cmp r0, #0
    addeq sp, sp, #0x10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r0, [sp, #8]
    str r0, [r4]
    ldr r0, [sp, #0xc]
    str r0, [r4, #4]
    ldrb r0, [r4, #0x10]
    orr r0, r0, #0x10
    strb r0, [r4, #0x10]
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CUtilGame::resetAllLooseBallRunners(int flag)
{
    this->clearAllTargetPositions();
    this->assignTeamLooseBallRunners(0, flag);
    this->assignTeamLooseBallRunners(1, flag);
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26assignTeamLooseBallRunnersEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame26assignTeamLooseBallRunnersEii(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r9, r1
    mov r10, r0
    mov r11, #0
    mov r0, r9
    mov r4, r2
    mov r6, r11
    bl _Z19IsTeamCpuControlledi
    cmp r0, #0
    cmpne r9, r4
    beq L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151444
    add r0, r10, r9, lsl #2
    ldr r0, [r0, #0x28c]
    tst r0, #4
    movne r6, #1
L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151444:
    cmp r6, #0
    beq L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__021514A0
    mov r5, #0
    mov r7, r5
L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151454:
    mov r0, r10
    mov r1, r4
    mov r2, r7
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r1, r0
    beq L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__0215147C
    mov r0, r10
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    addne r5, r5, #1
L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__0215147C:
    add r7, r7, #1
    cmp r7, #0xb
    blt L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151454
    cmp r5, #0
    mov r11, #0
    ble L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__021514A0
    mov r0, r5
    bl _ZN6Random5RandAEm
    mov r11, r0
L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__021514A0:
    mov r7, #0
    mov r8, r7
L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__021514A8:
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r5, r0
    beq L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151534
    mov r0, r10
    mov r1, r5
    mov r2, #1
    bl _ZN9CUtilGame20resetUnitThinkActionEP4Uniti
    cmp r6, #0
    beq L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151534
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151534
    cmp r11, r7
    bne L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151530
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame20getUnitFormationSlotEP4Unit
    mov r4, r0
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r2, r4
    mov r0, r10
    bl _ZN9CUtilGame21getTeamOffenseFormPosEiP14SFormationSlot
    mov r3, r0
    mov r1, r5
    mov r0, r10
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame16setUnitTargetPosEP4Unitll
L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151530:
    add r7, r7, #1
L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__02151534:
    add r8, r8, #1
    cmp r8, #0xb
    blt L__ZN9CUtilGame26assignTeamLooseBallRunnersEii__021514A8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26updateUnitDistanceRankingsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame26updateUnitDistanceRankingsEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    ldr r1, =gLogicThink
    mov r5, #0
    ldr r6, [r1, #0x860]
    mov r7, r0
    mov r8, r5
L__ZN9CUtilGame26updateUnitDistanceRankingsEv__0215155C:
    mov r0, r7
    mov r1, r5
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r4, r0
    beq L__ZN9CUtilGame26updateUnitDistanceRankingsEv__021515C0
    mov r0, r7
    mov r1, r4
    bl _ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit
    mov r0, r7
    mov r1, r4
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    ldr r2, [r4, #0x88]
    ldrsh r1, [r2, #0x20]
    cmp r1, #0
    ldrgtsh r0, [r2, #0x20]
    subgt r0, r0, #1
    strgth r0, [r2, #0x20]
    bgt L__ZN9CUtilGame26updateUnitDistanceRankingsEv__021515C0
    ldrh r0, [r0, #0x10]
    tst r0, #8
    beq L__ZN9CUtilGame26updateUnitDistanceRankingsEv__021515C0
    mov r0, r7
    mov r1, r4
    mov r2, r8
    bl _ZN9CUtilGame20resetUnitThinkActionEP4Uniti
L__ZN9CUtilGame26updateUnitDistanceRankingsEv__021515C0:
    add r5, r5, #1
    cmp r5, #0x16
    blt L__ZN9CUtilGame26updateUnitDistanceRankingsEv__0215155C
    mov r0, r6
    bl _ZN12CDistanceMap12refreshCacheEv
    mov r0, r7
    bl _ZN9CUtilGame22invalidateOffsideLinesEv
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

void CUtilGame::updateOpenPlayUnitThink(void)
{
    if (this->getBallZoneIdx() != 0)
    {
        return;
    }
    for (int i = 0; i < 22; i++)
    {
        Unit *unit = this->getThinkUnitBySlot(i);
        if (unit != NULL)
        {
            this->updateUnitOpenPlayThink(unit);
        }
    }
    (*(CDistanceMap **)((u8 *)&gLogicThink + 0x860))->refreshCache();
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20updateMatchThinkTickEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame20updateMatchThinkTickEv(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    bl _ZN9CUtilGame17getMatchPlayStateEv
    cmp r0, #0
    ldmnefd sp!, {r4, pc}
    mov r0, r4
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    ldmnefd sp!, {r4, pc}
    ldr r0, =gBall
    ldr r0, [r0, #0x48]
    bl _Z7GetUniti
    cmp r0, #0
    ldmeqfd sp!, {r4, pc}
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    ldr r1, [r0]
    add r1, r1, #1
    str r1, [r0]
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25assignTeamDefenseMarkingsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame25assignTeamDefenseMarkingsEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xc
    mov r9, #0
    mov r10, r0
    mov r4, r9
    mov r11, #0xa
    mvn r5, #0
    mov r7, r9
    mov r6, #0x19
L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__021516BC:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r8, r0
    beq L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151764
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x12
    bne L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151764
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame21doesBallPathCrossUnitEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151764
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151714
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    b L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151764
L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151714:
    mov r0, r8
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151744
    str r7, [sp]
    str r7, [sp, #4]
    mov r0, r10
    mov r1, r8
    mov r2, r6
    mov r3, r5
    str r7, [sp, #8]
    b L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151760
L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151744:
    str r4, [sp]
    str r4, [sp, #4]
    mov r0, r10
    mov r1, r8
    mov r2, r11
    mov r3, r5
    str r4, [sp, #8]
L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151760:
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__02151764:
    add r9, r9, #1
    cmp r9, #0x16
    blt L__ZN9CUtilGame25assignTeamDefenseMarkingsEv__021516BC
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x10
    mov r7, r0
    mov r6, r1
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    ldr r8, =gBall
    mov r4, r0
    ldr r0, [r8, #0x48]
    bl _Z7GetUniti
    ldr r0, =gLogicThink
    mov r1, r6
    bl _ZN11CLogicThink16getUnitMatchDataEP4Unit
    ldr r1, [r6, #0x88]
    mov r5, #0
    str r5, [r1, #0x14]
    ldr r2, [r6, #0x84]
    add r1, r7, #0x300
    ldr r2, [r2]
    str r2, [r0]
    ldr r2, [r6, #0x84]
    ldr r2, [r2, #4]
    str r2, [r0, #4]
    ldrsb r1, [r1, #0x2c]
    ldrsh r0, [r6, #0x94]
    cmp r1, r0
    bne L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151854
    ldr r0, [r8, #0x48]
    cmp r1, r0
    bne L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__0215184C
    mov r0, r6
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__0215184C
    mov r0, r7
    bl _ZN9CUtilGame14getBallZoneIdxEv
    ldrb r1, [r7, #0x32e]
    cmp r1, #0
    ldrb r1, [r7, #0x32f]
    movne r5, #1
    cmp r1, #0
    movne r1, #1
    stmia sp, {r0, r5}
    moveq r1, #0
    str r1, [sp, #8]
    mov r0, #0
    str r0, [sp, #0xc]
    add r0, r7, #0x300
    ldrsb r3, [r0, #0x2d]
    ldr r1, [r7, #0x278]
    ldr r2, [r7, #0x27c]
    mov r0, r7
    bl _ZN9CUtilGame15launchShootBallElliiiii
    b L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151854
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__0215184C:
    mov r0, r7
    bl _ZN9CUtilGame20clearPassTargetStateEv
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151854:
    ldrh r0, [r4, #0x12]
    tst r0, #2
    bne L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151890
    mov r0, r7
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    beq L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151890
    mov r0, r7
    bl _ZN9CUtilGame18isPeriodTransitionEv
    cmp r0, #0
    bne L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151890
    ldrb r0, [r7, #0x328]
    cmp r0, #0
    addeq sp, sp, #0x10
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151890:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame21updateUnitStaminaStepEP4Unit
    mov r0, r6
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    addne sp, sp, #0x10
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r6
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0
    bne L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151908
    mov r0, r6
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    mov r0, r7
    mov r1, r6
    bne L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__021518E0
    bl _ZN9CUtilGame18faceUnitTowardBallEP4Unit
    b L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__021518E4
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__021518E0:
    bl _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__021518E4:
    ldr r0, [r6, #0x84]
    mov r4, #0
    ldrb r3, [r0, #0x1a]
    ldrb r2, [r0, #0x1d]
    ldr r0, =g3DFieldSprite
    mov r1, r6
    str r4, [sp]
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151908:
    mov r0, r6
    bl _ZN4Unit12isFieldFlag8Ev
    cmp r0, #0
    mov r0, r7
    mov r1, r6
    beq L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151928
    bl _ZN9CUtilGame24updateUnitSetPieceMotionEP4Unit
    b L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__0215192C
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__02151928:
    bl _ZN9CUtilGame29updateUnitBallPossessionThinkEP4Unit
L__ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit__0215192C:
    mov r0, r6
    bl _ZN4Unit12isFieldFlag2Ev
    cmp r0, #0
    ldrne r1, [r6, #0x88]
    movne r0, #1
    strneb r0, [r1, #0x2f]
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26updateUnitDefenseMarkThinkEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame26updateUnitDefenseMarkThinkEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #8
    mov r5, #0
    mov r4, r3
    mov r3, r5
    ldr r6, [sp, #0x2c]
    mov r9, r0
    mov r8, r1
    mov r7, r2
    bl _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
    cmp r0, #0
    addeq sp, sp, #8
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldrb r0, [sp, #0x28]
    cmp r4, r0
    mov r4, #1
    mov r0, r9
    blo L__ZN9CUtilGame26updateUnitDefenseMarkThinkEP4Unit__02151A18
    mov r1, r7
    mov r2, r8
    mov r3, r4
    bl _ZN9CUtilGame23updateUnitFormationStepEP4Unit
    mov r0, r8
    bl _ZN4Unit10getTeamIdxEv
    mov r8, r0
    mov r0, r7
    bl _ZN4Unit10getTeamIdxEv
    cmp r8, r0
    addeq sp, sp, #8
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r7
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    addne sp, sp, #8
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r6, #0
    addle sp, sp, #8
    ldmlefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r2, r6, lsl #0x10
    str r5, [sp]
    mov r0, r9
    mov r1, r7
    mov r3, r4
    mov r2, r2, lsr #0x10
    str r5, [sp, #4]
    bl _ZN9CUtilGame11setUnitStunEP4Unittibi
    add sp, sp, #8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame26updateUnitDefenseMarkThinkEP4Unit__02151A18:
    mov r1, r8
    mov r2, r7
    mov r3, r4
    bl _ZN9CUtilGame23updateUnitFormationStepEP4Unit
    mov r0, r8
    bl _ZN4Unit10getTeamIdxEv
    mov r10, r0
    mov r0, r7
    bl _ZN4Unit10getTeamIdxEv
    cmp r10, r0
    addeq sp, sp, #8
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    addne sp, sp, #8
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r6, #0
    addle sp, sp, #8
    ldmlefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r2, r6, lsl #0x10
    str r5, [sp]
    mov r0, r9
    mov r1, r8
    mov r3, r4
    mov r2, r2, lsr #0x10
    str r5, [sp, #4]
    bl _ZN9CUtilGame11setUnitStunEP4Unittibi
    add sp, sp, #8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #4
    mov r9, r1
    mov r10, r0
    mov r0, r9
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    addne sp, sp, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    mov r6, #0x15
    mov r4, #1
    add r5, sp, #0
L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151AC0:
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r7, r0
    beq L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151B58
    mov r0, r10
    mov r1, r9
    mov r2, r7
    mov r3, r5
    bl _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
    cmp r0, #0
    beq L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151B58
    mov r0, r9
    mov r1, r7
    bl _Z16AreUnitsSameTeamP4UnitS0_
    mov r8, r0
    mov r0, r9
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    cmpeq r8, #0
    bne L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151B24
    mov r0, r7
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151B58
L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151B24:
    mov r0, r10
    mov r1, r7
    mov r2, r9
    mov r3, r4
    bl _ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1_
    cmp r0, #0
    movne r2, r7
    movne r7, r9
    moveq r2, r9
    mov r0, r10
    mov r1, r7
    mov r3, r8
    bl _ZN9CUtilGame23updateUnitFormationStepEP4Unit
L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151B58:
    subs r6, r6, #1
    bpl L__ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit__02151AC0
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23updateUnitFormationStepEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame23updateUnitFormationStepEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    ldr r4, =gLogicThink
    mov r10, r0
    mov r8, r2
    mov r0, r4
    mov r9, r1
    mov r7, r3
    bl _ZN11CLogicThink16getUnitMatchDataEP4Unit
    mov r5, r0
    mov r0, r4
    mov r1, r8
    bl _ZN11CLogicThink16getUnitMatchDataEP4Unit
    ldmia r5, {r2, r4}
    ldmia r0, {r1, r3}
    sub r1, r2, r1
    mov r2, #0
    sub r0, r4, r3
    str r2, [sp]
    bl FX_Atan2Idx
    ldr r1, [r8, #0x84]
    mov r6, r0
    ldrh r1, [r1, #0x18]
    mov r0, r10
    mov r1, r1, asr #4
    mov r1, r1, lsl #1
    add r1, r1, #1
    mov r2, r1, lsl #1
    ldr r1, =FX_SinCosTable_
    ldrsh r4, [r1, r2]
    mov r1, r8
    bl _ZN9CUtilGame16getUnitMoveSpeedEP4Unit
    smull r2, r1, r0, r4
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r5, r2, lsr #0xc
    ldr r1, [r8, #0x84]
    orr r5, r5, r0, lsl #20
    ldrh r2, [r1, #0x18]
    mov r0, r10
    mov r1, r8
    mov r2, r2, asr #4
    mov r3, r2, lsl #2
    ldr r2, =FX_SinCosTable_
    ldrsh r4, [r2, r3]
    bl _ZN9CUtilGame16getUnitMoveSpeedEP4Unit
    smull r2, r1, r0, r4
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r4, r2, lsr #0xc
    ldr r1, [r9, #0x84]
    orr r4, r4, r0, lsl #20
    ldrh r2, [r1, #0x18]
    mov r0, r10
    mov r1, r9
    mov r2, r2, asr #4
    mov r2, r2, lsl #1
    add r2, r2, #1
    mov r3, r2, lsl #1
    ldr r2, =FX_SinCosTable_
    ldrsh r11, [r2, r3]
    bl _ZN9CUtilGame16getUnitMoveSpeedEP4Unit
    smull r2, r1, r0, r11
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    sub r5, r5, r1
    ldr r1, [r9, #0x84]
    mov r0, r10
    ldrh r2, [r1, #0x18]
    mov r1, r9
    mov r2, r2, asr #4
    mov r3, r2, lsl #2
    ldr r2, =FX_SinCosTable_
    ldrsh r11, [r2, r3]
    bl _ZN9CUtilGame16getUnitMoveSpeedEP4Unit
    smull r2, r1, r0, r11
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    sub r0, r4, r1
    cmp r5, #0
    cmpne r0, #0
    moveq r4, r6
    beq L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151CD0
    mov r1, r5
    bl FX_Atan2Idx
    mov r4, r0
L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151CD0:
    mov r0, r6
    mov r1, r4
    mov r2, #0x5000
    mov r5, #0x1000
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    moveq r5, #0x400
    cmp r7, #0
    moveq r5, #0x800
    mov r0, r10
    mov r1, r4
    mov r2, r6
    bl _ZN9CUtilGame16isAngleClockwiseEii
    cmp r0, #0
    addne r0, r6, r5
    subeq r0, r6, r5
    addeq r0, r0, #0x10000
    mov r0, r0, lsl #0x10
    add r11, sp, #0xc
    mov r5, r0, lsr #0x10
    mov r0, r10
    mov r1, r9
    mov r2, r11
    bl _ZN9CUtilGame20getUnitMoveTargetPosEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
    ldr r2, [r8, #0x84]
    mov r0, r10
    mov r1, r11
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r11, r0
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r2, r0
    mov r0, r10
    mov r1, r8
    add r3, sp, #4
    bl _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos
    cmp r0, #0
    bne L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151D7C
    add r0, sp, #4
    bl _Z18InvalidateFieldPosPv
L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151D7C:
    cmp r11, #0xd000
    bge L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
    cmp r7, #0
    mov r0, r9
    beq L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151E3C
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151DCC
    ldr r2, [r9, #0x88]
    mov r0, r9
    ldrb r1, [r2, #0x84]
    add r1, r1, #1
    strb r1, [r2, #0x84]
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
    b L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151DCC:
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame16getUnitMoveSpeedEP4Unit
    cmp r0, #0
    ble L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151DFC
    mov r0, r6
    mov r1, r4
    mov r2, #0x4000
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    moveq r5, r6
    beq L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151DFC:
    ldr r2, [r8, #0x84]
    ldr r1, [sp, #4]
    ldr r0, [r2]
    cmp r1, r0
    ldreq r1, [sp, #8]
    ldreq r0, [r2, #4]
    cmpeq r1, r0
    bne L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16getUnitMoveSpeedEP4Unit
    cmp r0, #0
    movgt r0, #1
    movgt r5, r6
    strgt r0, [sp]
    b L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151E3C:
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    ldrne r2, [r9, #0x88]
    ldrneb r1, [r2, #0x84]
    ldrneb r0, [r2, #0x85]
    addne r1, r1, #1
    cmpne r1, r0
    ldrltb r0, [r2, #0x84]
    addlt r0, r0, #1
    strltb r0, [r2, #0x84]
    blt L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame16getUnitMoveSpeedEP4Unit
    cmp r0, #0
    movle r5, r6
    ble L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0
    ldr r2, [r8, #0x84]
    ldr r1, [sp, #4]
    ldr r0, [r2]
    cmp r1, r0
    ldreq r1, [sp, #8]
    ldreq r0, [r2, #4]
    cmpeq r1, r0
    moveq r5, r6
L__ZN9CUtilGame23updateUnitFormationStepEP4Unit__02151EA0:
    mov r0, r5, lsl #0x10
    mov r0, r0, lsr #0x10
    mov r0, r0, asr #4
    mov r1, r0, lsl #1
    add r0, r1, #1
    ldr r3, =FX_SinCosTable_
    mov r0, r0, lsl #1
    ldrsh r4, [r3, r0]
    mov r2, #0xc800
    mov r1, r1, lsl #1
    umull r5, r0, r4, r2
    ldrsh r3, [r3, r1]
    mov r4, r4, asr #0x1f
    adds r7, r5, #0x800
    mla r0, r4, r2, r0
    umull r5, r4, r3, r2
    adc r6, r0, #0
    mov r3, r3, asr #0x1f
    mov r0, r7, lsr #0xc
    mla r4, r3, r2, r4
    adds r5, r5, #0x800
    ldr r1, [r8, #0x84]
    adc r2, r4, #0
    ldr r4, [r1]
    orr r0, r0, r6, lsl #20
    mov r3, r5, lsr #0xc
    ldr r1, [r9, #0x84]
    add r0, r4, r0
    str r0, [r1]
    ldr r0, [r8, #0x84]
    orr r3, r3, r2, lsl #20
    ldr r1, [r0, #4]
    ldr r0, [r9, #0x84]
    add r1, r1, r3
    str r1, [r0, #4]
    ldr r0, [sp]
    cmp r0, #0
    addeq sp, sp, #0x14
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame15syncUnitPrevPosEP4Unit
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::clearTeamStrategyFlag(int teamIdx, int slotIdx)
{
    this->teamStrategyFlags[teamIdx][slotIdx] = 0;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame27refreshTeamFormationMetricsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame27refreshTeamFormationMetricsEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r7, #0x14
    mov r4, r0
    mov r0, #0
    mov r8, r7
    str r0, [r4, #0x28c]
    str r0, [r4, #0x290]
    mov r5, #0x64
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    beq L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02151FAC
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1b]
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02151FAC:
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    beq L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02151FC8
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02151FC8:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1b]
    cmp r0, #0
    beq L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02151FF8
    mov r0, #0
    bl _Z19IsTeamCpuControlledi
    cmp r0, #0
    bne L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02151FF8
    mov r0, #1
    bl _Z19IsTeamCpuControlledi
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02151FF8:
    mov r0, r4
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #7
    addeq r7, r7, #0x14
    bl _Z14GetUserTeamIdxv
    movs r9, r0
    moveq r10, #1
    movne r10, #0
    mov r0, r10
    bl _Z19IsTeamCpuControlledi
    cmp r0, #0
    beq L__ZN9CUtilGame27refreshTeamFormationMetricsEv__021520A0
    mov r0, r10
    bl _Z23GetTeamCurrentGoalScorei
    mov r6, r0
    mov r0, r9
    bl _Z23GetTeamCurrentGoalScorei
    add r0, r0, #3
    cmp r6, r0
    blt L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152060
    mov r0, r4
    mov r1, r10
    mov r2, #2
    bl _ZN9CUtilGame18setTeamTacticsModeEii
    add r8, r8, #0x14
    b L__ZN9CUtilGame27refreshTeamFormationMetricsEv__021520A0
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152060:
    mov r0, r10
    bl _Z23GetTeamCurrentGoalScorei
    mov r6, r0
    mov r0, r9
    bl _Z23GetTeamCurrentGoalScorei
    add r1, r6, #2
    cmp r1, r0
    mov r0, r4
    mov r1, r10
    blt L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152098
    mov r2, #1
    bl _ZN9CUtilGame18setTeamTacticsModeEii
    add r7, r7, #0x14
    b L__ZN9CUtilGame27refreshTeamFormationMetricsEv__021520A0
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152098:
    mov r2, #0
    bl _ZN9CUtilGame18setTeamTacticsModeEii
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__021520A0:
    mov r6, #0
    add r4, r4, #0x28c
    b L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152148
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__021520AC:
    mov r0, r6
    bl _Z19IsTeamCpuControlledi
    cmp r0, #0
    beq L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152144
    mov r0, r5
    bl _ZN6Random5RandBEm
    cmp r0, r7
    ldrlo r0, [r4, r6, lsl #2]
    orrlo r0, r0, #1
    strlo r0, [r4, r6, lsl #2]
    mov r0, r5
    bl _ZN6Random5RandBEm
    cmp r0, #0x14
    ldrlo r0, [r4, r6, lsl #2]
    orrlo r0, r0, #2
    strlo r0, [r4, r6, lsl #2]
    mov r0, r5
    bl _ZN6Random5RandBEm
    cmp r0, r8
    ldrlo r0, [r4, r6, lsl #2]
    orrlo r0, r0, #4
    strlo r0, [r4, r6, lsl #2]
    mov r0, r5
    bl _ZN6Random5RandBEm
    cmp r0, #0xa
    ldrlo r0, [r4, r6, lsl #2]
    orrlo r0, r0, #8
    strlo r0, [r4, r6, lsl #2]
    mov r0, r5
    bl _ZN6Random5RandBEm
    cmp r0, #0x14
    bhs L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152144
    tst r0, #1
    ldr r0, [r4, r6, lsl #2]
    orrne r0, r0, #0x10
    strne r0, [r4, r6, lsl #2]
    orreq r0, r0, #0x20
    streq r0, [r4, r6, lsl #2]
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152144:
    add r6, r6, #1
L__ZN9CUtilGame27refreshTeamFormationMetricsEv__02152148:
    cmp r6, #2
    blt L__ZN9CUtilGame27refreshTeamFormationMetricsEv__021520AC
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20resetUnitThinkActionEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame20resetUnitThinkActionEP4Uniti(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0xc
    mov r7, r0
    mov r6, r1
    mov r5, r2
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    ldr r1, =gBall
    mov r4, r0
    ldr r0, [r1, #0x48]
    bl _Z7GetUniti
    cmp r5, #0
    beq L__ZN9CUtilGame20resetUnitThinkActionEP4Uniti__021521DC
    ldrh r0, [r4, #0x12]
    tst r0, #2
    bne L__ZN9CUtilGame20resetUnitThinkActionEP4Uniti__021521DC
    mov r0, r6
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame20resetUnitThinkActionEP4Uniti__021521DC
    mov r0, r6
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #2
    beq L__ZN9CUtilGame20resetUnitThinkActionEP4Uniti__021521DC
    mov r12, #0
    str r12, [sp]
    mov r2, #2
    str r12, [sp, #4]
    mov r0, r7
    mov r1, r6
    sub r3, r2, #3
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
L__ZN9CUtilGame20resetUnitThinkActionEP4Uniti__021521DC:
    cmp r6, #0
    addeq sp, sp, #0xc
    ldmeqfd sp!, {r4, r5, r6, r7, pc}
    ldr r1, [r6, #0x88]
    ldrb r0, [r1, #0x2f]
    cmp r0, #0
    moveq r0, #1
    streqb r0, [r1, #0x2f]
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll(void) {}
#else
extern "C" asm void _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r8, [sp, #0x28]
    ldmia r1, {r5, r6}
    mov r10, r0
    mov r9, r2
    mov r11, r3
    mov r7, #0
L__ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll__02152224:
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r4, r0
    beq L__ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll__02152290
    mov r0, r10
    mov r1, r4
    mov r2, r11
    mov r3, r9
    bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
    cmp r0, #0
    bne L__ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll__02152290
    ldr r2, [r4, #0x84]
    ldr r0, [r2]
    subs r1, r5, r0
    ldr r0, [r2, #4]
    rsbmi r1, r1, #0
    subs r2, r6, r0
    rsbmi r2, r2, #0
    cmp r1, r8
    cmple r2, r8
    bgt L__ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll__02152290
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r8, r0
    movgt r0, #1
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll__02152290:
    add r7, r7, #1
    cmp r7, #0x16
    blt L__ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll__02152224
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos(void) {}
#else
extern "C" asm void _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x18
    mov r4, r1
    mov r5, r0
    mov r0, r4
    mov r6, #0
    bl _Z16GetUnitPitchSideP4Unit
    ldr r1, =gBall
    mov r7, r0
    ldr r0, [r1, #0x48]
    bl _Z7GetUniti
    movs r8, r0
    addeq sp, sp, #0x18
    moveq r0, r6
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, r6
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    mov r1, r4
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    addeq sp, sp, #0x18
    moveq r0, r6
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    bl _ZN4Unit12getRawUnitIdEv
    mov r9, r0
    mov r0, r4
    bl _ZN4Unit12getRawUnitIdEv
    cmp r9, r0
    addeq sp, sp, #0x18
    moveq r0, r6
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r4
    bl _Z20GetOpponentPitchSideP4Unit
    mov r2, #0x5000
    mov r1, r0
    mov r0, r5
    rsb r2, r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    str r6, [sp]
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r6
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r10, r0
    ldr r1, [r4, #0x84]
    ldr r2, [r8, #0x84]
    mov r0, r5
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r9, r0
    cmp r9, #0x96000
    addgt sp, sp, #0x18
    movgt r0, r6
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r9, #0x30000
    addlt sp, sp, #0x18
    movlt r0, r6
    ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r5
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    addeq sp, sp, #0x18
    moveq r0, r6
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, #0x28000
    str r0, [sp]
    mov r10, #0x10000
    ldr r1, [r4, #0x84]
    mov r0, r5
    mov r2, r4
    mov r3, r10
    bl _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, r6
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    bne L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152424
    ldrsh r1, [r4, #0x94]
    mov r0, r5
    mov r2, #3
    bl _ZN9CUtilGame22startShootCameraEffectEi
    add sp, sp, #0x18
    mov r0, r6
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152424:
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r5
    bl _ZN9CUtilGame18getTeamTacticsModeEi
    cmp r0, #0
    beq L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__0215247C
    cmp r0, #1
    beq L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152454
    cmp r0, #2
    beq L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__0215246C
    b L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__0215247C
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152454:
    mov r0, r5
    mov r1, r7
    mov r2, r10
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152460:
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    mov r3, r0
    b L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152480
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__0215246C:
    mov r0, r5
    mov r1, r7
    sub r2, r10, #0x30000
    b L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152460
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__0215247C:
    mov r3, #0
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152480:
    ldr r1, [r8, #0x84]
    mov r0, r5
    ldr r2, [r1, #4]
    mov r1, r4
    add r2, r3, r2
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldrsh r1, [r4, #0x94]
    mov r0, r5
    mov r2, #3
    bl _ZN9CUtilGame22startShootCameraEffectEi
    mov r0, r5
    mov r1, #4
    bl _ZN9CUtilGame16getFieldAreaRectEi
    ldr r2, [r4, #0x84]
    mov r6, r0
    ldr r1, [r2]
    mov r0, r5
    str r1, [sp, #8]
    ldr r2, [r2, #4]
    mov r1, r4
    str r2, [sp, #0xc]
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__0215253C
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r7, [r1, #4]
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r9, asr #4
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    add r2, r7, r0
    add r1, sp, #8
    mov r0, r6
    str r2, [sp, #0xc]
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    ldreq r1, [r4, #0x84]
    ldreq r0, [r1]
    streq r0, [sp, #8]
    ldreq r0, [r1, #4]
    streq r0, [sp, #0xc]
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__0215253C:
    ldr r6, [sp, #8]
    add r10, sp, #0x10
    ldr r7, [sp, #0xc]
    mov r12, #0x10000
    add r3, sp, #8
    mov r0, r5
    mov r1, r4
    mov r2, r10
    str r12, [sp]
    mov r9, r9, asr #3
    str r9, [sp, #4]
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
    cmp r0, #0
    beq L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152590
    ldr r2, [r8, #0x84]
    mov r0, r5
    mov r1, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, #0x96000
    ldrlt r6, [sp, #0x10]
    ldrlt r7, [sp, #0x14]
L__ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos__02152590:
    mov r0, r5
    mov r1, r8
    mov r2, r4
    mov r3, r6
    str r6, [sp, #0x10]
    str r7, [sp, #0x14]
    str r7, [sp]
    bl _ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1_
    cmp r0, #0
    addeq sp, sp, #0x18
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldrsh r3, [r4, #0x94]
    add r2, sp, #0x10
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti
    mov r0, #1
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionIdleDribbleEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionIdleDribbleEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #0xc
    mov r5, r1
    mov r6, r0
    mov r0, r5
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    addeq sp, sp, #0xc
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r4, r0
    mov r0, r5
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__0215264C
    mov r12, #0
    str r12, [sp]
    mov r2, #0x19
    str r12, [sp, #4]
    mov r0, r6
    mov r1, r5
    sub r3, r2, #0x1a
    b L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__02152684
L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__0215264C:
    ldrsh r0, [r4]
    cmp r0, #0xa
    bne L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__02152668
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    b L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__0215268C
L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__02152668:
    mov r12, #0
    str r12, [sp]
    mov r2, #0xa
    str r12, [sp, #4]
    mov r0, r6
    mov r1, r5
    sub r3, r2, #0xb
L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__02152684:
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
L__ZN9CUtilGame22thinkActionIdleDribbleEP4Unit__0215268C:
    mov r0, #1
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii(void) {}
#else
extern "C" asm void _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    mov r8, r0
    mov r7, r1
    mov r6, r2
    str r3, [sp, #0xc]
    bl _ZN9CUtilGame22thinkActionIdleDribbleEP4Unit
    cmp r0, #0
    addne sp, sp, #0x24
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r8
    mov r1, r7
    mov r2, #0
    mov r9, #9
    bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
    mov r1, #0x1e
    mul r10, r0, r1
    str r0, [sp, #0x1c]
    mov r0, r7
    mov r4, #0xb
    bl _Z16GetUnitPitchSideP4Unit
    str r0, [sp, #0x10]
    bl _Z14GetPenaltyAreai
    mov r5, r0
    mov r0, r8
    mov r1, r7
    sub r11, r4, #0xc
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__0215271C
    cmp r10, #0x8000
    mov r9, #6
    movlt r10, #0x8000
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__0215271C:
    ldr r0, [sp, #0x10]
    ldr r3, [sp, #0x10]
    cmp r0, #0
    ldreq r2, [r5, #4]
    moveq r0, #0xc000
    streq r0, [sp, #0x14]
    ldrne r2, [r5, #0xc]
    movne r0, #0x4000
    strne r0, [sp, #0x14]
    ldr r0, =gBall
    ldr r1, [r0, #4]
    mov r0, r8
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    mov r5, #1
    moveq r5, #0
    cmp r9, #0
    mov r0, r9, lsl #0xc
    ble L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__0215277C
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152788
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__0215277C:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152788:
    bl _ffix
    str r0, [sp, #0x20]
    ldr r2, [r7, #0x84]
    mov r0, r8
    mov r1, r6
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r9, r0
    ldr r0, [r7, #0x84]
    mov r1, r6
    bl _Z19CalcAngleBetweenPosPKvS0_
    ldr r1, [sp, #0x20]
    str r0, [sp, #0x18]
    cmp r9, r1, asr #1
    bge L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152850
    cmp r5, #0
    beq L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__021527DC
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152850
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__021527DC:
    ldrb r0, [sp, #0x48]
    cmp r0, #0
    bne L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152850
    ldr r0, [r7, #0x84]
    mov r5, #0
    ldrb r0, [r0, #0x1d]
    mov r4, #0x2b
    cmp r0, #1
    bne L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152814
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152828
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152814:
    mov r0, r8
    mov r1, r7
    mov r2, #1
    mov r4, #0x2d
    bl _ZN9CUtilGame19releaseBallFromUnitEP4Uniti
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152828:
    str r5, [sp]
    str r5, [sp, #4]
    mov r0, r8
    mov r1, r7
    mov r2, r4
    sub r3, r5, #1
    str r5, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152850:
    cmp r9, r10
    bge L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152934
    ldr r0, [sp, #0x18]
    ldr r1, [sp, #0x14]
    mov r2, #0x2000
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    bne L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__0215289C
    ldr r2, [r7, #0x84]
    ldr r1, [sp, #0x10]
    mov r0, r8
    bl _ZN9CUtilGame15isInPenaltyAreaEiPK8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152908
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152908
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__0215289C:
    ldrb r0, [sp, #0x48]
    cmp r0, #0
    beq L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152900
    ldr r1, =gBall
    mov r0, r8
    mov r2, r6
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r5, r0
    ldr r0, [r8, #0x194]
    ldr r1, =gBall
    bl _ZN12CBallPhysics13getStepLengthEP9BallState
    smull r0, r2, r5, r0
    adds r3, r0, #0x800
    ldr r0, [sp, #0x1c]
    adc r2, r2, #0
    smull r1, r0, r9, r0
    adds r1, r1, #0x800
    mov r3, r3, lsr #0xc
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r3, r3, r2, lsl #20
    orr r1, r1, r0, lsl #20
    cmp r1, r3, lsl #1
    movgt r4, #0x2f
    b L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152934
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152900:
    mov r4, #9
    b L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152934
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152908:
    ldr r0, =gBall
    ldr r11, [r0, #0x48]
    mov r0, r11
    bl _Z7GetUniti
    mov r1, r0
    mov r0, r8
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152934
    cmn r11, #1
    movgt r4, #0x30
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152934:
    mov r0, r8
    mov r1, r7
    mov r5, #0
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152970
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152970
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    b L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152994
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152970:
    str r6, [sp]
    mov r2, r4
    ldr r4, [sp, #0xc]
    str r5, [sp, #4]
    mov r0, r8
    mov r1, r7
    mov r3, r11
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
L__ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii__02152994:
    ldrb r0, [sp, #0x48]
    cmp r0, #0
    addeq sp, sp, #0x24
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r7
    mov r1, #0x20
    bl _ZN4Unit13addFieldFlagsEt
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionAdvanceBallEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionAdvanceBallEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x18
    mov r4, r1
    mov r5, r0
    mov r0, r4
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152A30
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152A04
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152A04:
    mov r6, #0
    str r6, [sp]
    mov r2, #0x19
    str r6, [sp, #4]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x1a
    str r6, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152A30:
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152B00
    mov r0, r4
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152B00
    ldr r0, [r4, #0x88]
    ldrh r0, [r0, #0x2a]
    cmp r0, #0x5a
    bls L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152B00
    add r7, sp, #0x10
    add r6, sp, #0xc
    mov r8, #0xf
    mov r0, r5
    mov r1, r4
    mov r2, r7
    mov r3, r6
    str r8, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152AB4
    mov r0, #0
    stmia sp, {r0, r7}
    str r0, [sp, #8]
    ldr r3, [sp, #0xc]
    mov r0, r5
    mov r1, r4
    mov r2, #0x1a
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152AB4:
    add r12, r8, #0xa00
    mov r0, r5
    mov r1, r4
    mov r2, r7
    mov r3, r6
    str r12, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152B00
    mov r0, #0
    stmia sp, {r0, r7}
    str r0, [sp, #8]
    ldr r3, [sp, #0xc]
    mov r0, r5
    mov r1, r4
    mov r2, #0x1a
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152B00:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152B28
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame22thinkActionAdvanceBallEP4Unit__02152B28:
    mov r12, #0
    str r12, [sp]
    mov r2, #0x2e
    str r12, [sp, #4]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x2f
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24recordUnitMatchStatEventEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame24recordUnitMatchStatEventEP4Uniti(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r7, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink18getMatchRuleConfigEv
    mov r4, r0
    ldr r6, =gTeamTacticsTable
    bl _Z14GetUserTeamIdxv
    ldrh r1, [r4, #0x1e]
    mov r5, r0
    tst r1, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    ldrb r0, [r7, #0x366]
    cmp r0, #0
    mov r0, r6
    beq L__ZN9CUtilGame24recordUnitMatchStatEventEP4Uniti__02152B9C
    bl _ZN4Unit15incrementStat9CEv
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame24recordUnitMatchStatEventEP4Uniti__02152B9C:
    bl _ZN4Unit15incrementStat90Ev
    mov r4, #1
    mov r0, r7
    mov r1, r5
    mov r2, r4
    bl _ZN9CUtilGame10hasTeamWonEii
    cmp r0, #0
    beq L__ZN9CUtilGame24recordUnitMatchStatEventEP4Uniti__02152BC8
    mov r0, r6
    bl _ZN4Unit15incrementStat94Ev
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame24recordUnitMatchStatEventEP4Uniti__02152BC8:
    mov r0, r5
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r1, r0
    mov r0, r7
    mov r2, r4
    bl _ZN9CUtilGame10hasTeamWonEii
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r6
    bl _ZN4Unit15incrementStat98Ev
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26applyTeamMatchStatCountersEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame26applyTeamMatchStatCountersEP4Uniti(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r6, r0
    ldr r0, =gLogicThink
    mov r5, r1
    bl _ZN11CLogicThink18getMatchRuleConfigEv
    mov r4, r0
    bl _Z14GetUserTeamIdxv
    ldrh r1, [r4, #0x1e]
    mov r4, r0
    tst r1, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r1, [r5, #0x20]
    cmn r1, #0x80000001
    bhs L__ZN9CUtilGame26applyTeamMatchStatCountersEP4Uniti__02152C40
    mov r0, r5
    add r1, r1, #1
    bl _ZN4Unit16setStatCounter20Ei
L__ZN9CUtilGame26applyTeamMatchStatCountersEP4Uniti__02152C40:
    mov r7, #1
    mov r0, r6
    mov r1, r4
    mov r2, r7
    bl _ZN9CUtilGame10hasTeamWonEii
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r1, [r5, #0x24]
    rsb r0, r7, #0x3e8
    cmp r1, r0
    bhs L__ZN9CUtilGame26applyTeamMatchStatCountersEP4Uniti__02152C78
    mov r0, r5
    add r1, r1, #1
    bl _ZN4Unit16setStatCounter24Ei
L__ZN9CUtilGame26applyTeamMatchStatCountersEP4Uniti__02152C78:
    add r0, r6, r4, lsl #2
    ldr r0, [r0, #0x164]
    cmp r0, #0
    ldmlefd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r1, [r5, #0x28]
    cmn r1, #0x80000001
    ldmhsfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r5
    add r1, r1, #1
    bl _ZN4Unit16setStatCounter28Ei
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26rollCpuSpecialCommandCheckEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame26rollCpuSpecialCommandCheckEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x10
    mov r7, r1
    mov r4, r0
    mov r0, r7
    bl _ZN4Unit10getTeamIdxEv
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r6, r0
    add r0, r4, r6
    ldrb r0, [r0, #0x364]
    cmp r0, #3
    addlo sp, sp, #0x10
    ldmlofd sp!, {r3, r4, r5, r6, r7, pc}
    mov r5, #2
    mov r0, r5
    bl _ZN6Random5RandBEm
    cmp r0, #0
    movne r2, #5
    bne L__ZN9CUtilGame26rollCpuSpecialCommandCheckEP4Unit__02152D24
    ldr r2, [r7, #0x84]
    sub r0, r5, #3
    stmia sp, {r0, r6}
    mov r0, #0
    str r0, [sp, #8]
    str r0, [sp, #0xc]
    mov r0, r4
    mov r3, #1
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    mov r7, r0
    mov r2, #4
L__ZN9CUtilGame26rollCpuSpecialCommandCheckEP4Unit__02152D24:
    cmp r7, #0
    addeq sp, sp, #0x10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrsh r1, [r7, #0x94]
    mov r0, r4
    bl _ZN9CUtilGame22startShootCameraEffectEi
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24triggerCpuAutoShootCheckEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame24triggerCpuAutoShootCheckEv(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x14
    mov r4, r0
    ldrb r0, [r4, #0x331]
    add r1, r0, #1
    and r0, r1, #0xff
    cmp r0, #0x1e
    strb r1, [r4, #0x331]
    movhi r0, #0
    strhib r0, [r4, #0x331]
    ldrb r0, [r4, #0x331]
    cmp r0, #0
    addne sp, sp, #0x14
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, pc}
    ldr r0, =gBall
    ldr r0, [r0, #0x48]
    bl _Z7GetUniti
    movs r6, r0
    addeq sp, sp, #0x14
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    mov r5, #0
    mov r0, r4
    mov r1, r6
    mov r2, r5
    mov r3, r5
    bl _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x14
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    ldr r1, [r6, #0x84]
    mov r0, r6
    ldr r7, [r1, #4]
    ldr r8, [r1]
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r6, #0x94]
    add r12, sp, #0x10
    mov r1, r8
    str r2, [sp]
    stmib sp, {r0, r5}
    mov r0, r4
    mov r2, r7
    mov r3, #1
    str r12, [sp, #0xc]
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    cmp r0, #0
    addeq sp, sp, #0x14
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    ldrsh r1, [r0, #0x94]
    mov r0, r4
    mov r2, #2
    bl _ZN9CUtilGame22startShootCameraEffectEi
    add sp, sp, #0x14
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20updateMatchEventTickEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame20updateMatchEventTickEv(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r4, pc}
    mov r0, r4
    bl _ZN9CUtilGame21getActiveEventSubTypeEv
    cmp r0, #0
    bne L__ZN9CUtilGame20updateMatchEventTickEv__02152E4C
    mov r0, r4
    bl _ZN9CUtilGame24triggerCpuAutoShootCheckEv
    ldmfd sp!, {r4, pc}
L__ZN9CUtilGame20updateMatchEventTickEv__02152E4C:
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    beq L__ZN9CUtilGame20updateMatchEventTickEv__02152E68
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    ldmeqfd sp!, {r4, pc}
L__ZN9CUtilGame20updateMatchEventTickEv__02152E68:
    add r1, r4, #0x300
    ldrsh r0, [r1, #0x18]
    sub r0, r0, #1
    strh r0, [r1, #0x18]
    ldrsh r0, [r1, #0x18]
    cmp r0, #0
    ldmgtfd sp!, {r4, pc}
    mov r2, #0
    mov r0, r4
    strh r2, [r1, #0x18]
    bl _ZN9CUtilGame20resetPassTargetStateEv
    ldmfd sp!, {r4, pc}
}
#endif

BOOL CUtilGame::isCommandEventActive(void)
{
    return this->cmdEventActive != 0;
}

void CUtilGame::resetPassTargetState(void)
{
    this->cmdEventActive = 0;
    this->cmdEventTargetIdx = -1;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22startShootCameraEffectEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame22startShootCameraEffectEi(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r3, =gLogicThink
    mov r6, r0
    ldr r3, [r3, #0x828]
    mov r0, #4
    add r4, r3, r2, lsl #3
    mov r5, r1
    bl _ZN6Random5RandBEm
    ldrb r2, [r4, r0]
    mov r0, r6
    mov r1, r5
    mov r3, #0x5a
    bl _ZN9CUtilGame25activateCommandEventTimerEiii
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25activateCommandEventTimerEiii(void) {}
#else
extern "C" asm void _ZN9CUtilGame25activateCommandEventTimerEiii(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r6, r1
    movs r5, r2
    mov r4, r3
    cmnne r6, #1
    mov r7, r0
    cmpne r4, #0
    bne L__ZN9CUtilGame25activateCommandEventTimerEiii__02152F30
    mov r0, r7
    bl _ZN9CUtilGame20resetPassTargetStateEv
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame25activateCommandEventTimerEiii__02152F30:
    bl _ZN9CUtilGame20isCommandEventActiveEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    ldrb r0, [r7, #0x328]
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r6, #0x64
    movhs r0, #0
    ldmhsfd sp!, {r3, r4, r5, r6, r7, pc}
    cmp r5, #0x20
    movhs r0, #0
    ldmhsfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r0, =0x00007FFF
    cmp r4, #0
    movlt r4, #0
    cmp r4, r0
    movgt r4, r0
    add r0, r7, #0x300
    strh r4, [r0, #0x18]
    strb r5, [r7, #0x1a1]
    strb r6, [r7, #0x1a2]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

u8 CUtilGame::getActiveEventSubType(void)
{
    u8 *rec = this->getCurrentMatchStatePacket();
    if (rec != NULL)
    {
        return rec[5];
    }
    return 0;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25getCommandEventTableEntryEiPt(void) {}
#else
extern "C" asm void _ZN9CUtilGame25getCommandEventTableEntryEiPt(void)
{
    cmp r1, #0x20
    movhs r0, #0
    bxhs lr
    ldr r0, =gLogicThink
    cmp r2, #0
    ldr r0, [r0, #0x824]
    add r0, r0, r1, lsl #4
    ldrneh r1, [r0, #0xc]
    strneh r1, [r2]
    bx lr
}
#endif

s8 CUtilGame::getActiveEventUnitIdx(void)
{
    u8 *rec = this->getCurrentMatchStatePacket();
    if (rec == NULL || !this->isCommandEventActive())
    {
        return -1;
    }
    return (s8)rec[6];
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24rollUnitPassTargetChanceEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame24rollUnitPassTargetChanceEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r5, r1
    mov r0, #0x1e
    bl _ZN6Random5RandBEm
    mov r4, r0
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    add r0, r6, r0, lsl #2
    ldr r0, [r0, #0x28c]
    tst r0, #2
    ldr r0, [r5, #0x88]
    addne r4, r4, #0xf
    ldrsh r0, [r0, #0x24]
    cmp r4, r0
    movgt r0, #1
    movle r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1_(void) {}
#else
extern "C" asm void _ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1_(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r5, r1
    mov r6, r0
    mov r0, r5
    mov r7, r2
    mov r4, r3
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r5
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1___021530A0
    mov r0, r6
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    bne L__ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1___021530A8
L__ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1___021530A0:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1___021530A8:
    mov r0, r5
    mov r1, r7
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame24rollUnitPassTargetChanceEP4Unit
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r3, [r5, #0x84]
    ldr r0, [sp, #0x18]
    ldr r1, [r3, #4]
    subs r2, r0, r1
    ldr r0, [r3]
    rsbmi r2, r2, #0
    subs r1, r4, r0
    rsbmi r1, r1, #0
    mov r0, r6
    bl _ZN9CUtilGame14calcApproxDistEll
    ldr r1, =gMatchThinkZeroBuf
    ldr r1, [r1, #0x14]
    cmp r0, r1
    movgt r0, #0
    ldmgtfd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r3, [sp, #0x18]
    mov r0, r6
    mov r1, r5
    mov r2, r4
    bl _ZN9CUtilGame24getRelativeAngleToTargetEP4Unitll
    mov r5, #0
    mov r1, r0
    mov r0, r5
    mov r2, #0x6000
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    moveq r0, r5
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r4, r0
    mov r0, r6
    mov r1, #0x14
    bl _ZN9CUtilGame17getMatchCalcParamEi
    cmp r4, r0
    movls r5, #1
    mov r0, r5
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame18calcCpuCommandRateEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame18calcCpuCommandRateEP4Uniti(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r5, r1
    mov r6, r0
    mov r0, r5
    mov r4, r2
    bl _ZN4Unit8getLevelEv
    mov r0, r6
    mov r1, #0xa
    bl _ZN9CUtilGame17getMatchCalcParamEi
    mov r0, r5
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    cmp r4, #0
    movle r0, #0
    ldmlefd sp!, {r4, r5, r6, pc}
    ble L__ZN9CUtilGame18calcCpuCommandRateEP4Uniti__021531D4
    ldr r1, [r5, #0x88]
    ldr r0, =0x000001FF
    ldrh r1, [r1, #0x32]
    cmp r1, r0
    moveq r0, #0x64
    ldmeqfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame18calcCpuCommandRateEP4Uniti__021531D4:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame18rollCpuSkillChanceEP4Unit
    cmp r0, #0
    movne r0, #0x64
    moveq r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame18isMiniBattleActiveEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame18isMiniBattleActiveEv(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r4, =gLogicThink
    mov r6, r0
    mov r0, r4
    mov r5, r1
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame18isMiniBattleActiveEv__02153258
    mov r0, r4
    bl _Z22GetMiniBattleMatchFlagv
    sub r1, r0, #0x17
    cmp r1, #1
    movls r0, #1
    ldmlsfd sp!, {r4, r5, r6, pc}
    sub r0, r0, #0x15
    cmp r0, #1
    bhi L__ZN9CUtilGame18isMiniBattleActiveEv__02153258
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame18isMiniBattleActiveEv__02153258:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionPassOrShootEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionPassOrShootEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r2, =gBall
    mov r5, r0
    ldr r0, [r2, #0x48]
    mov r4, r1
    bl _Z7GetUniti
    mov r6, #0
    mov r7, r0
    mov r0, r5
    mov r1, r4
    mov r2, r6
    str r6, [sp, #0x20]
    strb r6, [sp, #0x14]
    str r6, [sp, #0x1c]
    str r6, [sp, #0x18]
    mov r3, r6
    str r6, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r8, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r9, r0
    mov r0, r4
    ldr r10, =0x0006000F
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021535C4
    mov r0, r4
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153584
    mov r0, r4
    bl _ZN4Unit11getSaveDataEv
    ldrb r9, [r0, #0x61]
    mov r11, #0x64
    mov r0, r11
    bl _ZN6Random5RandBEm
    add r9, r0, r9
    mov r0, r5
    mov r1, r4
    add r2, sp, #0x24
    mov r3, r6
    str r9, [sp]
    bl _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__0215334C
    mov r2, #0x1b
    str r6, [sp]
    add r0, sp, #0x24
    str r0, [sp, #4]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x1c
    str r6, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__0215334C:
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r6, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r6
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021533CC
    mov r6, #0x30000
    sub r11, r11, #0x65
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, r6
    str r11, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021533B4
    mov r0, r5
    mov r1, r4
    mov r2, r6
    bl _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021533CC
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021533B4:
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021533CC:
    mov r0, r5
    mov r6, #0
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153584
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153584
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    mov r2, #0x10000
    mov r1, r0
    str r2, [sp]
    mov r0, #0x50000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    str r6, [sp, #0xc]
    mov r2, #0xc0000
    str r2, [sp, #0x10]
    add r3, sp, #0x20
    mov r0, r5
    mov r2, r4
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153454
    ldr r2, [sp, #0x20]
    mov r0, r5
    mov r1, r7
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    b L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021534D4
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153454:
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r7, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r7
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021534D4
    sub r7, r6, #1
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    str r7, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021534D4
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r4, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r6}
    str r1, [sp, #0xc]
    ldr r2, [r4, #0x84]
    mov r0, r5
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021534D4:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0x50000
    bge L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153528
    cmp r0, #0x10000
    ble L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153528
    mov r0, r5
    mov r2, r8
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153528
    mov r2, #0x18000
    ldr r1, [sp, #0x20]
    mov r0, r5
    mov r3, r10
    rsb r2, r2, #0
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153528:
    mov r0, r5
    mov r1, r4
    mov r2, r9
    bl _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mvn r6, #0
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x20000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    cmpne r9, #0x5f
    ble L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153584
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame22tryDribblePastDefenderEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153584:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021535B0
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021535B0:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__021535C4:
    cmp r7, #0
    bne L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__0215362C
    ldr r2, =gBall
    mov r0, r5
    mov r1, r4
    mov r3, #0
    cmp r9, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    add r3, sp, #0x24
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153718
    mov r0, r5
    mov r1, r4
    add r2, sp, #0x24
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    b L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153718
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__0215362C:
    sub r8, r6, #1
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x28000
    str r8, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153678
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r8, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r8
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153684
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153678:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153684:
    add r8, sp, #0x14
    mov r0, r5
    mov r1, r4
    add r2, sp, #0x24
    mov r3, r8
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r8, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    add r3, sp, #0x24
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153718
    mov r0, r5
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153718
    mov r0, r5
    mov r1, r4
    mov r2, #0x38000
    mov r3, #2
    str r6, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153718
    mov r0, #0x32
    str r0, [sp]
    add r1, sp, #0x24
    ldr r3, [r7, #0x84]
    mov r0, r5
    mov r2, r1
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
L__ZN9CUtilGame22thinkActionPassOrShootEP4Unit__02153718:
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21thinkActionChaseLooseEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame21thinkActionChaseLooseEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r6, =gBall
    mov r5, r0
    ldr r0, [r6, #0x48]
    mov r4, r1
    add r10, sp, #0x24
    bl _Z7GetUniti
    mov r7, #0
    mov r8, r0
    mov r0, r5
    mov r1, r4
    str r7, [sp, #0x20]
    strb r7, [sp, #0x14]
    str r7, [sp, #0x1c]
    str r7, [sp, #0x18]
    mov r2, r7
    mov r3, r7
    str r7, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r9, r0
    mov r0, r4
    ldr r11, =0x0005000F
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153A30
    mov r0, r4
    mov r6, r10
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539F0
    mov r0, r4
    bl _ZN4Unit11getSaveDataEv
    ldrb r10, [r0, #0x61]
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    add r10, r0, r10
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    str r10, [sp]
    bl _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__0215381C
    mov r2, #0x1b
    str r7, [sp]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x1c
    stmib sp, {r6, r7}
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__0215381C:
    mov r0, r5
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539C0
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539C0
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    str r7, [sp]
    mov r0, #0x40000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    str r7, [sp, #0xc]
    mov r0, #0xc0000
    str r0, [sp, #0x10]
    mov r0, r5
    mov r2, r4
    add r3, sp, #0x20
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__0215389C
    ldr r2, [sp, #0x20]
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    b L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153920
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__0215389C:
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r6, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r6
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153920
    mov r0, #0x64
    sub r6, r0, #0x65
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x40000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153920
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r4, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r7}
    str r1, [sp, #0xc]
    ldr r2, [r4, #0x84]
    mov r0, r5
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153920:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0x40000
    bge L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153974
    cmp r0, #0x10000
    ble L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153974
    mov r0, r5
    mov r2, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153974
    mov r2, #0x12000
    ldr r1, [sp, #0x20]
    mov r0, r5
    mov r3, r11
    rsb r2, r2, #0
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153974:
    mov r0, r4
    bl _ZN4Unit8getLevelEv
    cmp r0, #0xf
    bge L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539C0
    mov r0, r5
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r10, #0x60
    ble L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539C0
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame22tryDribblePastDefenderEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539C0:
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    bl _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539F0
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__021539F0:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153A1C
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153A1C:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153A30:
    cmp r8, #0
    bne L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153A94
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r10
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153BE0
    mov r0, r5
    mov r1, r4
    mov r2, r10
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    b L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153BE0
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153A94:
    sub r6, r7, #1
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x18000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153AE0
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r6, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r6
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153AEC
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153AE0:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153AEC:
    add r6, sp, #0x14
    mov r0, r5
    mov r1, r4
    mov r2, r10
    mov r3, r6
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r6, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r10
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153BE0
    mov r7, #1
    mov r0, r5
    mov r1, r4
    mov r2, r10
    mov r3, r7
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153BE0
    mov r6, #0x40000
    mov r9, #0
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #2
    str r9, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153BE0
    mov r0, r4
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r9, [sp]
    mov r0, #0x80000000
    stmib sp, {r0, r6}
    ldr r6, =0x000C00D8
    str r7, [sp, #0xc]
    add r3, sp, #0x20
    mov r0, r5
    mov r2, r8
    str r6, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153BE0
    mov r0, #0x28
    str r0, [sp]
    ldr r0, [sp, #0x20]
    ldr r3, [r8, #0x84]
    ldr r2, [r0, #0x84]
    mov r0, r5
    mov r1, r10
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
L__ZN9CUtilGame21thinkActionChaseLooseEP4Unit__02153BE0:
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21thinkActionSupportRunEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame21thinkActionSupportRunEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r10, =gBall
    mov r8, r0
    ldr r0, [r10, #0x48]
    mov r7, r1
    add r9, sp, #0x24
    bl _Z7GetUniti
    mov r4, #0
    mov r5, r0
    mov r0, r8
    mov r1, r7
    str r4, [sp, #0x20]
    strb r4, [sp, #0x14]
    str r4, [sp, #0x1c]
    str r4, [sp, #0x18]
    mov r2, r4
    mov r3, r4
    str r4, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r6, r0
    mov r0, r7
    ldr r11, =0x0005000F
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153EA8
    mov r0, r7
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E68
    mov r0, r7
    bl _ZN4Unit11getSaveDataEv
    ldrb r10, [r0, #0x61]
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    add r0, r0, r10
    str r0, [sp]
    mov r0, r8
    mov r1, r7
    mov r2, r9
    mov r3, r4
    bl _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153CE4
    mov r2, #0x1b
    stmia sp, {r4, r9}
    mov r0, r8
    mov r1, r7
    sub r3, r2, #0x1c
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153CE4:
    mov r0, r8
    mov r1, r7
    mov r2, #0x20000
    bl _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
    cmp r0, #0
    mov r0, r8
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153D14
    mov r1, r7
    mov r2, r9
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153D14:
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E68
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E68
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    str r4, [sp]
    mov r0, #0x30000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    str r4, [sp, #0xc]
    mov r2, #0xc0000
    str r2, [sp, #0x10]
    add r3, sp, #0x20
    mov r0, r8
    mov r2, r7
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153D90
    ldr r2, [sp, #0x20]
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    b L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E14
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153D90:
    ldr r1, [r7, #0x84]
    mov r0, r7
    ldr r5, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r8
    mov r2, r5
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E14
    mov r0, #0x64
    sub r5, r0, #0x65
    add r3, sp, #0x18
    mov r0, r8
    mov r1, r7
    mov r2, #0x36000
    str r5, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E14
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r7, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r4}
    str r1, [sp, #0xc]
    ldr r2, [r7, #0x84]
    mov r0, r8
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E14:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0x30000
    bge L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E68
    cmp r0, #0x10000
    ble L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E68
    mov r0, r8
    mov r2, r6
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E68
    mov r2, #0x10000
    ldr r1, [sp, #0x20]
    mov r0, r8
    mov r3, r11
    rsb r2, r2, #0
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E68:
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E94
    add r2, sp, #0x24
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153E94:
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153EA8:
    cmp r5, #0
    bne L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153F00
    mov r0, r8
    mov r1, r7
    mov r2, r10
    mov r3, r4
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r7, #0x84]
    mov r0, r8
    mov r1, r7
    mov r3, r9
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153FE0
    mov r0, r8
    mov r1, r7
    b L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153FD4
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153F00:
    sub r4, r4, #1
    add r3, sp, #0x18
    mov r0, r8
    mov r1, r7
    mov r2, #0x20000
    str r4, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153F4C
    ldr r1, [r7, #0x84]
    mov r0, r7
    ldr r4, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r8
    mov r2, r4
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153F58
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153F4C:
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153F58:
    add r4, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r2, r9
    mov r3, r4
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r4, [sp]
    ldr r2, [r7, #0x84]
    mov r0, r8
    mov r1, r7
    mov r3, r9
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    mov r0, r8
    mov r1, r7
    beq L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153FD4
    bl _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit
    mov r2, #0x2f
    str r9, [sp]
    mov r4, #0
    str r4, [sp, #4]
    mov r0, r8
    mov r1, r7
    sub r3, r2, #0x30
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153FD4:
    mov r2, r9
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
L__ZN9CUtilGame21thinkActionSupportRunEP4Unit__02153FE0:
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21thinkActionMarkTargetEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame21thinkActionMarkTargetEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r10, =gBall
    mov r5, r0
    ldr r0, [r10, #0x48]
    mov r4, r1
    add r6, sp, #0x24
    bl _Z7GetUniti
    mov r7, #0
    mov r8, r0
    mov r0, r5
    mov r1, r4
    str r7, [sp, #0x20]
    strb r7, [sp, #0x14]
    str r7, [sp, #0x1c]
    str r7, [sp, #0x18]
    mov r2, r7
    mov r3, r7
    str r7, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r9, r0
    mov r0, r4
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154328
    mov r0, r4
    bl _ZN4Unit11getSaveDataEv
    ldrb r10, [r0, #0x61]
    mov r11, #0x64
    mov r0, r11
    bl _ZN6Random5RandBEm
    add r10, r0, r10
    mov r0, r4
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021542E8
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    str r10, [sp]
    bl _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021540E0
    mov r2, #0x1b
    str r7, [sp]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x1c
    stmib sp, {r6, r7}
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021540E0:
    sub r6, r11, #0x65
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    add r3, sp, #0x18
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215411C
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    bl _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154134
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215411C:
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154134:
    mov r0, r5
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021542E8
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021542E8
    mov r0, r4
    ldr r11, =0x00060002
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, #0x10000
    str r0, [sp]
    mov r0, #0x50000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    str r7, [sp, #0xc]
    mov r0, #0xc0000
    str r0, [sp, #0x10]
    mov r0, r5
    mov r2, r4
    add r3, sp, #0x20
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021541BC
    ldr r2, [sp, #0x20]
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    b L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154238
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021541BC:
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r8, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r2, r8
    mov r0, r5
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154238
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    add r3, sp, #0x18
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154238
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r4, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r7}
    str r1, [sp, #0xc]
    ldr r2, [r4, #0x84]
    mov r0, r5
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154238:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0x50000
    bge L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215428C
    cmp r0, #0x10000
    ble L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215428C
    mov r0, r5
    mov r2, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215428C
    mov r2, #0x3a000
    ldr r1, [sp, #0x20]
    mov r0, r5
    mov r3, r11
    rsb r2, r2, #0
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215428C:
    mov r0, r5
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mvn r6, #0
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x20000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    cmpne r10, #0x5f
    ble L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021542E8
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame22tryDribblePastDefenderEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021542E8:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154314
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154314:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154328:
    cmp r8, #0
    bne L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215438C
    mov r0, r5
    mov r1, r4
    mov r2, r10
    mov r3, r7
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r6
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154468
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    b L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154468
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__0215438C:
    sub r7, r7, #1
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x20000
    str r7, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021543D8
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r7, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r7
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021543E4
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021543D8:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__021543E4:
    add r7, sp, #0x14
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r7, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r6
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154468
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    mov r6, #0
    mov r0, r5
    mov r1, r4
    mov r2, #0x50000
    mov r3, #2
    str r6, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    ldrne r0, [r8, #0x84]
    ldrne r0, [r0, #4]
    strne r0, [sp, #0x28]
L__ZN9CUtilGame21thinkActionMarkTargetEP4Unit__02154468:
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionPressHolderEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionPressHolderEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r10, =gBall
    mov r5, r0
    ldr r0, [r10, #0x48]
    mov r4, r1
    add r6, sp, #0x24
    bl _Z7GetUniti
    mov r7, #0
    mov r8, r0
    mov r0, r5
    mov r1, r4
    str r7, [sp, #0x20]
    strb r7, [sp, #0x14]
    str r7, [sp, #0x1c]
    str r7, [sp, #0x18]
    mov r2, r7
    mov r3, r7
    str r7, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r9, r0
    mov r0, r4
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215479C
    mov r0, r4
    bl _ZN4Unit11getSaveDataEv
    ldrb r10, [r0, #0x61]
    mov r11, #0x64
    mov r0, r11
    bl _ZN6Random5RandBEm
    add r10, r0, r10
    mov r0, r4
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215475C
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    str r10, [sp]
    bl _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154568
    mov r2, #0x1b
    str r7, [sp]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x1c
    stmib sp, {r6, r7}
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154568:
    mov r0, r5
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215472C
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215472C
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    str r7, [sp]
    mov r0, #0x40000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    str r7, [sp, #0xc]
    mov r0, #0xc0000
    str r0, [sp, #0x10]
    mov r0, r5
    mov r2, r4
    add r3, sp, #0x20
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__021545E8
    ldr r2, [sp, #0x20]
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    b L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154668
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__021545E8:
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r6, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r6
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154668
    sub r6, r11, #0x65
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x40000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154668
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r4, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r7}
    str r1, [sp, #0xc]
    ldr r2, [r4, #0x84]
    mov r0, r5
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154668:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0x40000
    bge L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__021546BC
    cmp r0, #0x10000
    ble L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__021546BC
    mov r0, r5
    mov r2, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__021546BC
    mov r2, #0x18000
    ldr r1, [sp, #0x20]
    ldr r3, =0x0005000F
    mov r0, r5
    rsb r2, r2, #0
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__021546BC:
    mov r0, r4
    bl _ZN4Unit8getLevelEv
    cmp r0, #0xf
    bge L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215472C
    mov r0, r5
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mvn r6, #0
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x20000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215472C
    tst r10, #1
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215472C
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame22tryDribblePastDefenderEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215472C:
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    bl _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215475C
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215475C:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154788
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154788:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215479C:
    cmp r8, #0
    bne L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154800
    mov r0, r5
    mov r1, r4
    mov r2, r10
    mov r3, r7
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r6
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154904
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    b L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154904
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154800:
    sub r7, r7, #1
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    str r7, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215484C
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r7, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r7
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154858
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__0215484C:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154858:
    add r7, sp, #0x14
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r7, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r6
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154904
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154904
    mov r7, #0
    mov r0, r5
    mov r1, r4
    mov r2, #0x40000
    mov r3, #2
    str r7, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154904
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    mov r0, #0x23
    str r0, [sp]
    ldr r3, [r8, #0x84]
    mov r0, r5
    mov r1, r6
    mov r2, r6
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
L__ZN9CUtilGame22thinkActionPressHolderEP4Unit__02154904:
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21thinkActionCoverSpaceEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame21thinkActionCoverSpaceEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r10, =gBall
    mov r5, r0
    ldr r0, [r10, #0x48]
    mov r4, r1
    add r6, sp, #0x24
    bl _Z7GetUniti
    mov r7, #0
    mov r8, r0
    mov r0, r5
    mov r1, r4
    str r7, [sp, #0x20]
    strb r7, [sp, #0x14]
    str r7, [sp, #0x1c]
    str r7, [sp, #0x18]
    mov r2, r7
    mov r3, r7
    str r7, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r9, r0
    mov r0, r4
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154CB0
    mov r0, r4
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    mov r0, r4
    bl _ZN4Unit11getSaveDataEv
    ldrb r10, [r0, #0x61]
    mov r11, #0x64
    mov r0, r11
    bl _ZN6Random5RandBEm
    add r10, r0, r10
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    str r10, [sp]
    bl _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154A04
    mov r2, #0x1b
    str r7, [sp]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0x1c
    stmib sp, {r6, r7}
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154A04:
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    bl _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
    cmp r0, #0
    mov r0, r5
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154A34
    mov r1, r4
    mov r2, r6
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154A34:
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    mov r0, r4
    ldr r6, =0x0005000F
    bl _ZN4Unit10getTeamIdxEv
    ldr r2, [r8, #0x84]
    mov r1, r0
    ldr r2, [r2, #4]
    mov r0, r5
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    mov r0, r4
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154B8C
    bl _Z14GetUnitTeamIdxP4Unit
    mov r2, #0x20000
    mov r1, r0
    str r2, [sp]
    mov r0, #0x50000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    str r7, [sp, #0xc]
    mov r2, #0xc0000
    str r2, [sp, #0x10]
    add r3, sp, #0x20
    mov r0, r5
    mov r2, r4
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154ADC
    ldr r2, [sp, #0x20]
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    b L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154B34
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154ADC:
    sub r8, r11, #0x65
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x38000
    str r8, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154B34
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r4, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r7}
    str r1, [sp, #0xc]
    ldr r2, [r4, #0x84]
    mov r0, r5
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154B34:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0x50000
    bge L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    cmp r0, #0x20000
    ble L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    mov r0, r5
    mov r2, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    mov r2, #0xc000
    ldr r1, [sp, #0x20]
    mov r0, r5
    mov r3, r6
    rsb r2, r2, #0
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154B8C:
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    str r7, [sp]
    mov r0, #0x40000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    add r3, sp, #0x20
    mov r0, r5
    mov r2, r4
    str r7, [sp, #0xc]
    mov r9, #0xc0000
    str r9, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    ldr r2, [sp, #0x20]
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    mov r0, r5
    mov r1, r4
    mov r2, r7
    mov r3, r7
    str r7, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    ldr r1, [sp, #0x1c]
    mov r2, r0
    cmp r1, #0x40000
    bge L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C44
    cmp r1, #0x10000
    ble L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C44
    ldr r1, [sp, #0x20]
    mov r0, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C44
    ldr r1, [sp, #0x20]
    mov r0, r5
    mov r3, r6
    sub r2, r9, #0xc8000
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C44:
    mov r0, r4
    bl _ZN4Unit8getLevelEv
    cmp r0, #0xf
    bge L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70
    mov r0, r5
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C70:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C9C
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154C9C:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154CB0:
    cmp r8, #0
    bne L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154D14
    mov r0, r5
    mov r1, r4
    mov r2, r10
    mov r3, r7
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r6
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154DA8
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    b L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154DA8
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154D14:
    sub r7, r7, #1
    add r3, sp, #0x18
    mov r0, r5
    mov r1, r4
    mov r2, #0x30000
    str r7, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154D60
    ldr r1, [r4, #0x84]
    mov r0, r4
    ldr r7, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, r7
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154D6C
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154D60:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154D6C:
    add r7, sp, #0x14
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r7
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r7, [sp]
    ldr r2, [r4, #0x84]
    mov r0, r5
    mov r1, r4
    mov r3, r6
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
L__ZN9CUtilGame21thinkActionCoverSpaceEP4Unit__02154DA8:
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionHoldLinePosEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionHoldLinePosEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    ldr r8, =gBall
    mov r10, r0
    ldr r0, [r8, #0x48]
    mov r9, r1
    add r4, sp, #0x24
    bl _Z7GetUniti
    mov r5, #0
    mov r6, r0
    mov r0, r10
    mov r1, r9
    str r5, [sp, #0x20]
    strb r5, [sp, #0x14]
    str r5, [sp, #0x1c]
    str r5, [sp, #0x18]
    mov r2, r5
    mov r3, r5
    str r5, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
    mov r7, r0
    mov r0, r9
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155064
    mov r0, r9
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024
    mov r0, r9
    bl _ZN4Unit11getSaveDataEv
    ldrb r8, [r0, #0x61]
    mov r11, #0x64
    mov r0, r11
    bl _ZN6Random5RandBEm
    add r0, r0, r8
    str r0, [sp]
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r5
    bl _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154EA8
    mov r2, #0x1b
    str r5, [sp]
    mov r0, r10
    mov r1, r9
    sub r3, r2, #0x1c
    stmib sp, {r4, r5}
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154EA8:
    mov r8, #0x20000
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
    cmp r0, #0
    mov r0, r10
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154EDC
    mov r1, r9
    mov r2, r4
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154EDC:
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024
    mov r0, r9
    ldr r4, =0x0005000F
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    str r8, [sp]
    mov r0, #0x50000
    str r0, [sp, #4]
    mov r0, #0x18000
    str r0, [sp, #8]
    str r5, [sp, #0xc]
    mov r2, #0xc0000
    str r2, [sp, #0x10]
    add r3, sp, #0x20
    mov r0, r10
    mov r2, r9
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154F5C
    ldr r2, [sp, #0x20]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame20calcDistBetweenUnitsEP4UnitS1_
    str r0, [sp, #0x1c]
    b L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154FB4
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154F5C:
    sub r6, r11, #0x65
    add r3, sp, #0x18
    mov r0, r10
    mov r1, r9
    mov r2, #0x40000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154FB4
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r9, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r5}
    str r1, [sp, #0xc]
    ldr r2, [r9, #0x84]
    mov r0, r10
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02154FB4:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0x50000
    bge L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024
    cmp r0, #0x20000
    ble L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024
    mov r0, r10
    mov r2, r7
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024
    ldr r0, =gBall
    ldr r1, [sp, #0x20]
    ldr r2, [r0, #4]
    mov r0, r10
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024
    mov r2, #0x8000
    ldr r1, [sp, #0x20]
    mov r0, r10
    mov r3, r4
    rsb r2, r2, #0
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155024:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155050
    add r2, sp, #0x24
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155050:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155064:
    cmp r6, #0
    bne L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__021550BC
    mov r0, r10
    mov r1, r9
    mov r2, r8
    mov r3, r5
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r9, #0x84]
    mov r0, r10
    mov r1, r9
    mov r3, r4
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__0215519C
    mov r0, r10
    mov r1, r9
    b L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155190
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__021550BC:
    sub r5, r5, #1
    add r3, sp, #0x18
    mov r0, r10
    mov r1, r9
    mov r2, #0x30000
    str r5, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155108
    ldr r1, [r9, #0x84]
    mov r0, r9
    ldr r5, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    mov r2, r5
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155114
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155108:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155114:
    add r5, sp, #0x14
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r5
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    str r5, [sp]
    ldr r2, [r9, #0x84]
    mov r0, r10
    mov r1, r9
    mov r3, r4
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    mov r0, r10
    mov r1, r9
    beq L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155190
    bl _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit
    mov r2, #0x2f
    str r4, [sp]
    mov r4, #0
    str r4, [sp, #4]
    mov r0, r10
    mov r1, r9
    sub r3, r2, #0x30
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__02155190:
    mov r2, r4
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
L__ZN9CUtilGame22thinkActionHoldLinePosEP4Unit__0215519C:
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionWingSupportEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionWingSupportEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x30
    mov r9, r1
    mov r10, r0
    mov r8, #0
    mov r0, r9
    str r8, [sp, #0x18]
    bl _ZN4Unit10getTeamIdxEv
    ldr r1, =gBall
    mov r6, r0
    ldr r0, [r1, #0x48]
    bl _Z7GetUniti
    mov r4, r0
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    movs r5, r0
    mov r0, r9
    moveq r5, r9
    str r8, [sp, #0x1c]
    strb r8, [sp, #0x14]
    bl _Z16GetUnitPitchSideP4Unit
    mov r11, r0
    mov r0, r10
    mov r1, r9
    add r2, sp, #0x28
    add r3, sp, #0x14
    sub r7, r8, #1
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x30
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r9, #0x84]
    mov r0, r10
    mov r1, r9
    add r3, sp, #0x28
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r4, #0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155478
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155478
    cmp r6, #0
    cmpne r6, #1
    addeq r0, r10, r6, lsl #2
    ldreq r7, [r0, #0x5a8]
    ldr r1, [r4, #0x84]
    ldr r0, =gFieldEnvData
    ldr r1, [r1, #4]
    ldr r2, [r0, #0xd8]
    mov r0, r10
    mov r3, r11
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021552C4
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021553F8
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021552C4:
    ldr r1, [r9, #0x84]
    ldr r2, [r4, #0x84]
    mov r0, r10
    mov r6, #0
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldrsh r0, [r9, #0x94]
    cmp r7, r0
    bne L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__0215533C
    mov r0, #0x1e
    str r0, [sp]
    add r6, sp, #0x28
    ldr r2, [r5, #0x84]
    ldr r3, [r4, #0x84]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    mov r0, #0x20000
    str r0, [sp]
    ldr r0, =gUtilGame
    ldr r2, [r5, #0x84]
    ldr r0, [r0]
    add r1, sp, #0x20
    mov r3, r6
    bl _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l
    cmp r0, #0
    ldrne r1, [sp, #0x24]
    ldrne r0, [sp, #0x20]
    strne r1, [sp, #0x2c]
    strne r0, [sp, #0x28]
    b L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021553F8
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__0215533C:
    mov r0, r10
    mov r1, r9
    mov r2, r6
    bl _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__0215537C
    add r2, sp, #0x18
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x30
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, #1
    strb r0, [sp, #0x14]
    b L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021553F8
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__0215537C:
    mov r0, r9
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r6, [sp]
    mov r0, #0x60000
    str r0, [sp, #4]
    mov r0, #0x40000
    str r0, [sp, #8]
    mov r0, #1
    str r0, [sp, #0xc]
    ldr r5, =0x000C0018
    add r3, sp, #0x1c
    mov r0, r10
    mov r2, r9
    str r5, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    ldrne r0, [sp, #0x1c]
    ldrnesh r1, [r4, #0x94]
    ldrnesh r0, [r0, #0x94]
    cmpne r1, r0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021553F8
    mov r0, #0x3c
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    ldr r3, [r4, #0x84]
    ldr r2, [r0, #0x84]
    add r1, sp, #0x28
    mov r0, r10
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    strb r6, [sp, #0x14]
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021553F8:
    ldrb r0, [sp, #0x14]
    mov r5, #0
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4
    ldr r0, [sp, #0x18]
    cmp r0, #2
    blt L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155460
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155460
    str r5, [sp]
    str r5, [sp, #4]
    str r5, [sp, #8]
    ldrsh r3, [r4, #0x94]
    mov r0, r10
    mov r1, r9
    mov r2, #0xd
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155460:
    ldr r0, =gBall
    ldr r1, [r0, #4]
    ldr r0, [r0]
    str r1, [sp, #0x2c]
    str r0, [sp, #0x28]
    b L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155478:
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    ldrnesh r0, [r9, #0x94]
    cmpne r7, r0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021554B4
    ldr r2, =gBall
    mov r0, r10
    mov r1, r9
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021554B4:
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    ldr r4, =gBall
    mov r1, r0
    mov r0, r10
    mov r2, r4
    bl _ZN9CUtilGame15isInPenaltyAreaEiPK8FieldPos
    cmp r0, #0
    ldrne r1, [r4]
    ldrne r0, [r4, #4]
    strne r1, [sp, #0x28]
    strne r0, [sp, #0x2c]
    bne L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4
    ldr r0, =gFieldEnvData
    ldr r1, [r4, #4]
    ldr r2, [r0, #0xd8]
    mov r0, r10
    mov r3, r11
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4
    ldr r1, [r9, #0x84]
    mov r0, r10
    mov r2, r4
    mov r6, #0
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldrsh r0, [r9, #0x94]
    cmp r7, r0
    bne L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155584
    mov r0, #0x1e
    str r0, [sp]
    add r7, sp, #0x28
    ldr r2, [r5, #0x84]
    mov r0, r10
    mov r1, r7
    mov r3, r4
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    mov r0, #0x20000
    str r0, [sp]
    ldr r0, =gUtilGame
    ldr r2, [r5, #0x84]
    ldr r0, [r0]
    add r1, sp, #0x20
    mov r3, r7
    bl _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l
    cmp r0, #0
    ldrne r1, [sp, #0x24]
    ldrne r0, [sp, #0x20]
    strne r1, [sp, #0x2c]
    strne r0, [sp, #0x28]
    strb r6, [sp, #0x14]
    b L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__02155584:
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r6
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x30
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkActionWingSupportEP4Unit__021555A4:
    str r8, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x28
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionDropBackDefEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionDropBackDefEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x28
    mov r7, #0
    ldr r2, =gBall
    str r7, [sp, #0x18]
    mov r9, r0
    ldr r0, [r2, #0x48]
    mov r8, r1
    bl _Z7GetUniti
    add r5, sp, #0x20
    add r4, sp, #0x14
    mov r6, r0
    mov r0, r9
    mov r1, r8
    mov r2, r5
    mov r3, r4
    str r7, [sp, #0x1c]
    strb r7, [sp, #0x14]
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    bl _Z16GetUnitPitchSideP4Unit
    str r4, [sp]
    ldr r2, [r8, #0x84]
    mov r0, r9
    mov r1, r8
    mov r3, r5
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    strb r7, [sp, #0x14]
    cmp r6, #0
    beq L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155838
    mov r0, r9
    mov r1, r6
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155838
    ldr r1, [r8, #0x84]
    ldr r2, [r6, #0x84]
    mov r0, r9
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r0, r9
    mov r1, r8
    mov r2, r7
    bl _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021556BC
    add r2, sp, #0x18
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x28
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, #1
    b L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021557B4
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021556BC:
    mov r0, r8
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r7, [sp]
    mov r0, #0x50000
    str r0, [sp, #4]
    mov r0, #0x28000
    str r0, [sp, #8]
    mov r4, #1
    ldr r10, =0x000C0018
    str r4, [sp, #0xc]
    add r3, sp, #0x1c
    mov r0, r9
    mov r2, r8
    str r10, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155724
    ldr r0, [sp, #0x1c]
    ldr r1, [r0, #0x84]
    ldr r0, [r1]
    str r0, [sp, #0x20]
    ldr r0, [r1, #4]
    str r0, [sp, #0x24]
    strb r7, [sp, #0x14]
    b L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021557B8
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155724:
    mov r0, r8
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z23GetOpponentTeamIdxByIdxi
    sub r1, r4, #2
    str r1, [sp]
    stmib sp, {r0, r7}
    str r7, [sp, #0xc]
    ldr r2, [r8, #0x84]
    sub r3, r10, #8
    ldmia r2, {r1, r2}
    mov r0, r9
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x1c]
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021557B8
    ldr r1, [r0, #0x84]
    ldr r2, [r6, #0x84]
    mov r0, r9
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r10, r0
    mov r0, r9
    mov r1, r8
    mov r2, r5
    mov r3, r4
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    cmp r10, #0x14000
    bge L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021557B0
    mov r0, #0x1e
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    ldr r3, [r6, #0x84]
    ldr r2, [r0, #0x84]
    mov r0, r9
    mov r1, r5
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021557B0:
    mov r0, #0
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021557B4:
    strb r0, [sp, #0x14]
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__021557B8:
    ldrb r0, [sp, #0x14]
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155858
    mov r0, r9
    mov r1, r6
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155858
    ldr r0, [sp, #0x18]
    cmp r0, #2
    bne L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155820
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155820
    mov r0, #0
    str r0, [sp]
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldrsh r3, [r6, #0x94]
    mov r0, r9
    mov r1, r8
    mov r2, #0xd
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x28
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155820:
    ldr r0, =gBall
    ldr r1, [r0, #4]
    ldr r0, [r0]
    str r1, [sp, #0x24]
    str r0, [sp, #0x20]
    b L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155858
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155838:
    ldr r2, =gBall
    mov r0, r9
    mov r1, r8
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22thinkActionDropBackDefEP4Unit__02155858:
    str r7, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x20
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x28
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionKeeperGuardEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionKeeperGuardEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x28
    mov r6, #0
    ldr r2, =gBall
    str r6, [sp, #0x18]
    mov r8, r0
    ldr r0, [r2, #0x48]
    mov r7, r1
    bl _Z7GetUniti
    add r9, sp, #0x20
    add r4, sp, #0x14
    mov r5, r0
    mov r0, r8
    mov r1, r7
    mov r2, r9
    mov r3, r4
    str r6, [sp, #0x1c]
    strb r6, [sp, #0x14]
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    str r4, [sp]
    ldr r2, [r7, #0x84]
    mov r0, r8
    mov r1, r7
    mov r3, r9
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    strb r6, [sp, #0x14]
    cmp r5, #0
    beq L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A98
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A98
    ldr r1, =gFieldEnvData
    mov r0, r8
    ldr r2, [r1, #0xd8]
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155948
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155AB8
L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155948:
    mov r4, #0
    mov r0, r8
    mov r1, r7
    mov r2, r4
    bl _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__0215598C
    add r2, sp, #0x18
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x28
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, #1
    strb r0, [sp, #0x14]
    b L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A18
L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__0215598C:
    ldr r2, =gBall
    mov r0, r8
    mov r1, r7
    mov r3, r4
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r7
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r4, [sp]
    mov r0, #0x60000
    str r0, [sp, #4]
    mov r0, #0x30000
    str r0, [sp, #8]
    mov r0, #1
    str r0, [sp, #0xc]
    ldr r12, =0x000C0018
    add r3, sp, #0x1c
    mov r0, r8
    mov r2, r7
    str r12, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A18
    mov r0, #0x32
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    ldr r3, [r5, #0x84]
    ldr r2, [r0, #0x84]
    add r1, sp, #0x20
    mov r0, r8
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    strb r4, [sp, #0x14]
L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A18:
    ldrb r0, [sp, #0x14]
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155AB8
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155AB8
    ldr r0, [sp, #0x18]
    cmp r0, #2
    bne L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A80
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A80
    mov r0, #0
    str r0, [sp]
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldrsh r3, [r5, #0x94]
    mov r0, r8
    mov r1, r7
    mov r2, #0xd
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A80:
    ldr r0, =gBall
    ldr r1, [r0, #4]
    ldr r0, [r0]
    str r1, [sp, #0x24]
    str r0, [sp, #0x20]
    b L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155AB8
L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155A98:
    ldr r2, =gBall
    mov r0, r8
    mov r1, r7
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionKeeperGuardEP4Unit__02155AB8:
    str r6, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x20
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21thinkActionKeeperRushEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame21thinkActionKeeperRushEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x30
    mov r9, r1
    mov r10, r0
    mov r8, #0
    mov r0, r9
    str r8, [sp, #0x18]
    bl _ZN4Unit10getTeamIdxEv
    ldr r1, =gBall
    mov r6, r0
    ldr r0, [r1, #0x48]
    bl _Z7GetUniti
    mov r4, r0
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    movs r5, r0
    mov r0, r9
    moveq r5, r9
    str r8, [sp, #0x1c]
    strb r8, [sp, #0x14]
    bl _Z16GetUnitPitchSideP4Unit
    mov r11, r0
    mov r0, r10
    mov r1, r9
    add r2, sp, #0x28
    add r3, sp, #0x14
    sub r7, r8, #1
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x30
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r0, sp, #0x14
    str r0, [sp]
    ldr r2, [r9, #0x84]
    mov r0, r10
    mov r1, r9
    add r3, sp, #0x28
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r4, #0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D98
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D98
    cmp r6, #0
    cmpne r6, #1
    addeq r1, r10, r6, lsl #2
    ldreq r7, [r1, #0x5a8]
    mov r0, #0
    strb r0, [sp, #0x14]
    ldr r1, [r4, #0x84]
    ldr r0, =gFieldEnvData
    ldr r1, [r1, #4]
    ldr r2, [r0, #0xd8]
    mov r0, r10
    mov r3, r11
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155BF4
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155BF4:
    ldrsh r0, [r9, #0x94]
    add r11, sp, #0x28
    mov r6, #0
    cmp r7, r0
    bne L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155C5C
    mov r0, #0x1e
    str r0, [sp]
    ldr r2, [r5, #0x84]
    ldr r3, [r4, #0x84]
    mov r0, r10
    mov r1, r11
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    mov r0, #0x20000
    str r0, [sp]
    ldr r0, =gUtilGame
    ldr r2, [r5, #0x84]
    ldr r0, [r0]
    add r1, sp, #0x20
    mov r3, r11
    bl _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l
    cmp r0, #0
    ldrne r1, [sp, #0x24]
    ldrne r0, [sp, #0x20]
    strne r1, [sp, #0x2c]
    strne r0, [sp, #0x28]
    b L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D18
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155C5C:
    mov r0, r10
    mov r1, r9
    mov r2, r6
    bl _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155C9C
    add r2, sp, #0x18
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x30
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, #1
    strb r0, [sp, #0x14]
    b L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D18
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155C9C:
    mov r0, r9
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r6, [sp]
    mov r0, #0x60000
    str r0, [sp, #4]
    mov r0, #0x40000
    str r0, [sp, #8]
    mov r0, #1
    str r0, [sp, #0xc]
    ldr r5, =0x000C0018
    add r3, sp, #0x1c
    mov r0, r10
    mov r2, r9
    str r5, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    ldrne r0, [sp, #0x1c]
    ldrnesh r1, [r4, #0x94]
    ldrnesh r0, [r0, #0x94]
    cmpne r1, r0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D18
    mov r0, #0x3c
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    ldr r3, [r4, #0x84]
    ldr r2, [r0, #0x84]
    add r1, sp, #0x28
    mov r0, r10
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    strb r6, [sp, #0x14]
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D18:
    ldrb r0, [sp, #0x14]
    mov r5, #0
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
    ldr r0, [sp, #0x18]
    cmp r0, #2
    blt L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D80
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D80
    str r5, [sp]
    str r5, [sp, #4]
    str r5, [sp, #8]
    ldrsh r3, [r4, #0x94]
    mov r0, r10
    mov r1, r9
    mov r2, #0xd
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D80:
    ldr r0, =gBall
    ldr r1, [r0, #4]
    ldr r0, [r0]
    str r1, [sp, #0x2c]
    str r0, [sp, #0x28]
    b L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155D98:
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    ldrnesh r0, [r9, #0x94]
    cmpne r7, r0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155DD4
    ldr r2, =gBall
    mov r0, r10
    mov r1, r9
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155DD4:
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    ldr r4, =gBall
    mov r1, r0
    mov r0, r10
    mov r2, r4
    bl _ZN9CUtilGame15isInPenaltyAreaEiPK8FieldPos
    cmp r0, #0
    ldrne r1, [r4]
    ldrne r0, [r4, #4]
    strne r1, [sp, #0x28]
    strne r0, [sp, #0x2c]
    bne L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
    ldr r0, =gFieldEnvData
    ldr r1, [r4, #4]
    ldr r2, [r0, #0xd8]
    mov r0, r10
    mov r3, r11
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
    ldr r1, [r9, #0x84]
    mov r0, r10
    mov r2, r4
    mov r6, #0
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    ldrsh r0, [r9, #0x94]
    cmp r7, r0
    bne L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EA4
    mov r0, #0x1e
    str r0, [sp]
    add r7, sp, #0x28
    ldr r2, [r5, #0x84]
    mov r0, r10
    mov r1, r7
    mov r3, r4
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    mov r0, #0x20000
    str r0, [sp]
    ldr r0, =gUtilGame
    ldr r2, [r5, #0x84]
    ldr r0, [r0]
    add r1, sp, #0x20
    mov r3, r7
    bl _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l
    cmp r0, #0
    ldrne r1, [sp, #0x24]
    ldrne r0, [sp, #0x20]
    strne r1, [sp, #0x2c]
    strne r0, [sp, #0x28]
    strb r6, [sp, #0x14]
    b L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EA4:
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r6
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x30
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21thinkActionKeeperRushEP4Unit__02155EC4:
    str r8, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x28
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionKeeperCatchEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionKeeperCatchEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x2c
    mov r6, #0
    ldr r2, =gBall
    str r6, [sp, #0x18]
    mov r8, r0
    ldr r0, [r2, #0x48]
    mov r7, r1
    bl _Z7GetUniti
    mov r5, r0
    mov r0, r7
    str r6, [sp, #0x20]
    strb r6, [sp, #0x14]
    str r6, [sp, #0x1c]
    bl _Z16GetUnitPitchSideP4Unit
    add r9, sp, #0x24
    add r4, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r2, r9
    mov r3, r4
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, pc}
    str r4, [sp]
    ldr r2, [r7, #0x84]
    mov r0, r8
    mov r1, r7
    mov r3, r9
    mov r4, r6
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    strb r6, [sp, #0x14]
    cmp r5, #0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__0215617C
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__0215617C
    ldr r1, =gFieldEnvData
    mov r0, r8
    ldr r2, [r1, #0xd8]
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02155FC4
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156204
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02155FC4:
    mov r0, r8
    mov r1, r7
    mov r2, r4
    bl _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156004
    add r2, sp, #0x18
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x2c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
    mov r0, #1
    strb r0, [sp, #0x14]
    b L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156100
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156004:
    mov r0, r7
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r4, [sp]
    mov r0, #0x60000
    str r0, [sp, #4]
    mov r0, #0x30000
    str r0, [sp, #8]
    mov r0, #1
    str r0, [sp, #0xc]
    ldr r12, =0x000C0018
    add r3, sp, #0x20
    mov r0, r8
    mov r2, r7
    str r12, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156100
    ldr r0, [sp, #0x20]
    ldrsh r1, [r5, #0x94]
    ldrsh r0, [r0, #0x94]
    cmp r1, r0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156080
    mov r0, #0x46
    str r0, [sp]
    ldr r0, [sp, #0x20]
    ldr r3, [r5, #0x84]
    ldr r2, [r0, #0x84]
    add r1, sp, #0x24
    mov r0, r8
    b L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__021560FC
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156080:
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    ldrsh r2, [r5, #0x94]
    add r1, sp, #0x1c
    mov r3, #0x10
    str r2, [sp]
    stmib sp, {r0, r4}
    str r1, [sp, #0xc]
    ldr r2, [r5, #0x84]
    mov r0, r8
    ldmia r2, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    str r0, [sp, #0x20]
    cmp r0, #0
    ldreq r1, [r7, #0x84]
    ldreq r0, [r1]
    streq r0, [sp, #0x24]
    ldreq r0, [r1, #4]
    streq r0, [sp, #0x28]
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__021560E4
    ldr r1, [r0, #0x84]
    ldr r0, [r1]
    str r0, [sp, #0x24]
    ldr r0, [r1, #4]
    str r0, [sp, #0x28]
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__021560E4:
    mov r0, #0x46
    str r0, [sp]
    add r1, sp, #0x24
    ldr r3, [r5, #0x84]
    mov r0, r8
    mov r2, r1
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__021560FC:
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156100:
    ldrb r0, [sp, #0x14]
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156204
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156204
    ldr r0, [sp, #0x18]
    cmp r0, #2
    bne L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156164
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156164
    str r4, [sp]
    str r4, [sp, #4]
    str r4, [sp, #8]
    ldrsh r3, [r5, #0x94]
    mov r0, r8
    mov r1, r7
    mov r2, #0xd
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156164:
    ldr r0, =gBall
    ldr r1, [r0, #4]
    ldr r0, [r0]
    str r1, [sp, #0x28]
    str r0, [sp, #0x24]
    b L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156204
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__0215617C:
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__021561B0
    ldr r2, =gBall
    mov r0, r8
    mov r1, r7
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156204
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__021561B0:
    mov r0, r7
    bl _Z16GetUnitPitchSideP4Unit
    ldr r4, =gBall
    mov r1, r0
    mov r0, r8
    mov r2, r4
    bl _ZN9CUtilGame15isInPenaltyAreaEiPK8FieldPos
    cmp r0, #0
    ldrne r1, [r4]
    ldrne r0, [r4, #4]
    strne r1, [sp, #0x24]
    strne r0, [sp, #0x28]
    bne L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156204
    mov r0, r8
    mov r1, r7
    mov r2, r4
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x2c
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionKeeperCatchEP4Unit__02156204:
    str r6, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x24
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionSetPiecePosEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionSetPiecePosEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x28
    mov r6, #0
    ldr r2, =gBall
    str r6, [sp, #0x18]
    mov r8, r0
    ldr r0, [r2, #0x48]
    mov r7, r1
    bl _Z7GetUniti
    mov r5, r0
    mov r0, r7
    str r6, [sp, #0x1c]
    strb r6, [sp, #0x14]
    bl _Z16GetUnitPitchSideP4Unit
    add r9, sp, #0x20
    add r4, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r2, r9
    mov r3, r4
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    str r4, [sp]
    ldr r2, [r7, #0x84]
    mov r0, r8
    mov r1, r7
    mov r3, r9
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    strb r6, [sp, #0x14]
    cmp r5, #0
    beq L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156464
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156464
    ldr r1, =gFieldEnvData
    mov r0, r8
    ldr r2, [r1, #0xd8]
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021562F8
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156484
L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021562F8:
    mov r4, #0
    mov r0, r8
    mov r1, r7
    mov r2, r4
    bl _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__0215633C
    add r2, sp, #0x18
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x28
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, #1
    strb r0, [sp, #0x14]
    b L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021563E4
L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__0215633C:
    ldr r2, =gBall
    mov r0, r8
    mov r1, r7
    mov r3, r4
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r7
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r4, [sp]
    mov r0, #0x40000
    str r0, [sp, #4]
    mov r0, #0x30000
    str r0, [sp, #8]
    mov r9, #1
    ldr r2, =0x000C0018
    str r9, [sp, #0xc]
    str r2, [sp, #0x10]
    add r3, sp, #0x1c
    mov r0, r8
    mov r2, r7
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021563E0
    ldr r0, [sp, #0x1c]
    ldrsh r1, [r5, #0x94]
    ldrsh r0, [r0, #0x94]
    cmp r1, r0
    beq L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021563E4
    mov r0, #0x3c
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    ldr r3, [r5, #0x84]
    ldr r2, [r0, #0x84]
    add r1, sp, #0x20
    mov r0, r8
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    strb r4, [sp, #0x14]
    b L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021563E4
L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021563E0:
    strb r9, [sp, #0x14]
L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__021563E4:
    ldrb r0, [sp, #0x14]
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156484
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156484
    ldr r0, [sp, #0x18]
    cmp r0, #2
    bne L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__0215644C
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__0215644C
    mov r0, #0
    str r0, [sp]
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldrsh r3, [r5, #0x94]
    mov r0, r8
    mov r1, r7
    mov r2, #0xd
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__0215644C:
    ldr r0, =gBall
    ldr r1, [r0, #4]
    ldr r0, [r0]
    str r1, [sp, #0x24]
    str r0, [sp, #0x20]
    b L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156484
L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156464:
    ldr r2, =gBall
    mov r0, r8
    mov r1, r7
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionSetPiecePosEP4Unit__02156484:
    str r6, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x20
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkActionSetPieceRunEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkActionSetPieceRunEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x28
    mov r6, #0
    ldr r2, =gBall
    str r6, [sp, #0x18]
    mov r8, r0
    ldr r0, [r2, #0x48]
    mov r7, r1
    bl _Z7GetUniti
    mov r5, r0
    mov r0, r7
    str r6, [sp, #0x1c]
    strb r6, [sp, #0x14]
    bl _Z16GetUnitPitchSideP4Unit
    add r9, sp, #0x20
    add r4, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r2, r9
    mov r3, r4
    bl _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    str r4, [sp]
    ldr r2, [r7, #0x84]
    mov r3, r9
    mov r0, r8
    mov r1, r7
    mov r9, r6
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    strb r6, [sp, #0x14]
    cmp r5, #0
    beq L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156738
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156738
    ldr r1, =gFieldEnvData
    mov r0, r8
    ldr r2, [r1, #0xd8]
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__0215657C
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156758
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__0215657C:
    mov r4, #0
    mov r0, r8
    mov r1, r7
    mov r2, r4
    bl _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__021565BC
    add r2, sp, #0x18
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
    cmp r0, #0
    addeq sp, sp, #0x28
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r4, #1
    b L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__021566BC
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__021565BC:
    ldr r2, =gBall
    mov r0, r8
    mov r1, r7
    mov r3, r4
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r7
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r4, [sp]
    mov r0, #0x40000
    str r0, [sp, #4]
    mov r0, #0x34000
    str r0, [sp, #8]
    mov r0, #1
    str r0, [sp, #0xc]
    ldr r2, =0x000C0018
    add r3, sp, #0x1c
    str r2, [sp, #0x10]
    mov r0, r8
    mov r2, r7
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156648
    mov r0, #0x50
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    ldr r3, [r5, #0x84]
    ldr r2, [r0, #0x84]
    add r1, sp, #0x20
    mov r0, r8
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    b L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__021566BC
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156648:
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r0, r8
    bl _ZN9CUtilGame18getTeamOnPitchSideEi
    mov r1, r0
    mov r0, r8
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    str r0, [sp, #0x1c]
    cmp r0, #0
    ldreq r1, [r7, #0x84]
    ldreq r0, [r1]
    streq r0, [sp, #0x20]
    ldreq r0, [r1, #4]
    streq r0, [sp, #0x24]
    beq L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__0215669C
    ldr r1, [r0, #0x84]
    ldr r0, [r1]
    str r0, [sp, #0x20]
    ldr r0, [r1, #4]
    str r0, [sp, #0x24]
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__0215669C:
    mov r0, #0x32
    str r0, [sp]
    add r1, sp, #0x20
    ldr r3, [r5, #0x84]
    mov r0, r8
    mov r2, r1
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    mov r4, #0
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__021566BC:
    strb r4, [sp, #0x14]
    tst r4, #0xff
    beq L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156758
    mov r0, r8
    mov r1, r5
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156758
    ldr r0, [sp, #0x18]
    cmp r0, #2
    bne L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156720
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156720
    str r9, [sp]
    str r9, [sp, #4]
    str r9, [sp, #8]
    ldrsh r3, [r5, #0x94]
    mov r0, r8
    mov r1, r7
    mov r2, #0xd
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156720:
    ldr r0, =gBall
    ldr r1, [r0, #4]
    ldr r0, [r0]
    str r1, [sp, #0x24]
    str r0, [sp, #0x20]
    b L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156758
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156738:
    ldr r2, =gBall
    mov r0, r8
    mov r1, r7
    mov r3, #0
    bl _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x28
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22thinkActionSetPieceRunEP4Unit__02156758:
    str r6, [sp]
    ldrb r3, [sp, #0x14]
    add r2, sp, #0x20
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26isUnitWithinBallHolderDistEP4Unitl(void) {}
#else
extern "C" asm void _ZN9CUtilGame26isUnitWithinBallHolderDistEP4Unitl(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r3, =gBall
    mov r6, r0
    ldr r0, [r3, #0x48]
    mov r5, r1
    mov r4, r2
    bl _Z7GetUniti
    cmp r0, #0
    beq L__ZN9CUtilGame26isUnitWithinBallHolderDistEP4Unitl__021567D4
    cmp r4, #0x80000000
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r1, [r0, #0x84]
    ldr r2, [r5, #0x84]
    mov r0, r6
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, r4
    movlt r0, #1
    ldmltfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame26isUnitWithinBallHolderDistEP4Unitl__021567D4:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r5, r0
    ldrb r12, [r5, #0x39a]
    mov r4, r1
    mov r8, r2
    mov r7, r3
    cmp r12, #0
    bne L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__02156814
    bl _ZN9CUtilGame16isShootMeterFullEv
    cmp r0, #0
    beq L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__02156814
    mov r0, r5
    bl _ZN9CUtilGame15resetShootMeterEv
L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__02156814:
    ands r6, r7, #2
    bne L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__02156834
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r5
    mov r2, #0
    bl _ZN9CUtilGame22setTeamShootChainStateEii
L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__02156834:
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame18rollCpuShootChanceEP4Unit
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r5
    mov r1, r4
    mov r2, r7
    mov r3, r8
    bl _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__021568D0
    cmp r6, #0
    beq L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__021568B0
    ldrb r0, [r5, #0x39a]
    ldrb r1, [r5, #0x39a]
    mov r2, #1
    cmp r0, #0
    moveq r2, #0
    sub r1, r1, r2
    mov r0, r4
    strb r1, [r5, #0x39a]
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r5
    mov r2, #2
    bl _ZN9CUtilGame22setTeamShootChainStateEii
    mov r0, r5
    bl _ZN9CUtilGame15resetShootMeterEv
    b L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__021568C8
L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__021568B0:
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r5
    mov r2, #0
    bl _ZN9CUtilGame22setTeamShootChainStateEii
L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__021568C8:
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit__021568D0:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r2, =gBall
    mov r6, r0
    ldr r0, [r2, #0x48]
    mov r5, r1
    bl _Z7GetUniti
    cmp r5, r0
    bne L__ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit__02156974
    ldr r4, =gLogicThink
    mov r0, r4
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit__02156974
    mov r0, r6
    bl _ZN9CUtilGame20isMatchEventFlagASetEv
    cmp r0, #0
    ldrneb r0, [r6, #0x39a]
    cmpne r0, #0
    beq L__ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit__02156974
    mov r0, r4
    mov r1, r5
    bl _ZN11CLogicThink18getShootCommandIdxEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit__02156974
    ldr r1, [r5, #0x84]
    mov r0, r5
    ldr r4, [r1, #4]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r6
    mov r2, r4
    bl _ZN9CUtilGame18isPastFarShootLineEil
    cmp r0, #0
    beq L__ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit__02156974
    mov r0, r6
    bl _ZN9CUtilGame16isShootMeterFullEv
    cmp r0, #0
    ldrne r0, =0x00000A02
    ldmnefd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit__02156974:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23getCpuShootFlagsForUnitEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame23getCpuShootFlagsForUnitEP4Uniti(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r5, r1
    mov r6, r0
    mov r0, r5
    mov r4, r2
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame17isKeeperAbleToActEP4Unit
    cmp r0, #0
    moveq r0, #0x200
    ldmeqfd sp!, {r4, r5, r6, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    cmpne r4, #0x5f
    movgt r0, #0x200
    movle r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r5, r1
    mov r6, r0
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r4, r0
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame18getTeamTacticsModeEi
    cmp r0, #0
    beq L__ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit__02156A58
    cmp r0, #1
    beq L__ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit__02156A2C
    cmp r0, #2
    beq L__ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit__02156A40
    b L__ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit__02156A58
L__ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit__02156A2C:
    mov r0, r6
    mov r1, r4
    mov r2, #0x10000
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    ldmfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit__02156A40:
    mov r2, #0x20000
    mov r0, r6
    mov r1, r4
    rsb r2, r2, #0
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    ldmfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit__02156A58:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl(void) {}
#else
extern "C" asm void _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x10
    ldr r12, [r1, #0x84]
    mov r6, r0
    mov r0, r1
    mov r5, r2
    mov r4, r3
    ldr r7, [r12, #4]
    ldr r8, [r12]
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r1, r8
    mov r2, r7
    ldrsh lr, [sp, #0x28]
    mov r12, #0
    mov r3, #9
    str lr, [sp]
    str r0, [sp, #4]
    mov r0, r6
    str r12, [sp, #8]
    str r12, [sp, #0xc]
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    cmp r0, #0
    beq L__ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl__02156AE0
    cmp r4, #0
    beq L__ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl__02156AD4
    ldr r0, [r4]
    cmp r0, r5
    bge L__ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl__02156AE0
L__ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl__02156AD4:
    add sp, sp, #0x10
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl__02156AE0:
    mov r0, #0
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos(void) {}
#else
extern "C" asm void _ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    movs r5, r1
    mov r6, r0
    mov r4, r2
    beq L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B50
    tst r3, #0x800000
    bne L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B50
    ldr r0, [r4, #0x88]
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B28
    mov r0, #5
    bl _ZN6Random5RandBEm
    cmp r0, #0
    bne L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B34
L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B28:
    ldrsh r3, [r4, #0x94]
    ldr r2, [r4, #0x84]
    b L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B3C
L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B34:
    ldrsh r3, [r4, #0x94]
    ldr r2, [r4, #0x88]
L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B3C:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos__02156B50:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti(void)
{
    stmfd sp!, {r3, r4, lr}
    sub sp, sp, #0xc
    mov r12, #0
    str r12, [sp]
    str r2, [sp, #4]
    mov r2, #0x1a
    sub r3, r2, #0x1b
    mov r4, r0
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    mov r0, #5
    bl _ZN6Random5RandBEm
    mov r1, r0
    mov r0, r4
    add r1, r1, #2
    bl _ZN9CUtilGame17advanceShootMeterEi
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #0xc
    mov r6, r0
    mov r5, r1
    mov r3, #3
    mov r4, r2
    bl _ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2_
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit__02156BFC
    mov r2, #0x18
    str r4, [sp]
    mov r12, #0
    str r12, [sp, #4]
    mov r0, r6
    mov r1, r5
    sub r3, r2, #0x19
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, pc}
L__ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit__02156BFC:
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x14
    mov r7, #0
    mov r5, r1
    mov r6, r0
    str r7, [sp, #0x10]
    mov r0, r5
    mov r4, r2
    ldr r8, [r5, #0x84]
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z23GetOpponentTeamIdxByIdxi
    ldrsh r2, [r5, #0x94]
    add r1, sp, #0x10
    mov r3, #1
    str r2, [sp]
    stmib sp, {r0, r7}
    str r1, [sp, #0xc]
    mov r0, r6
    ldmia r8, {r1, r2}
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
    movs r7, r0
    ldrne r0, [sp, #0x10]
    cmpne r0, r4
    addge sp, sp, #0x14
    movge r0, #0
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, pc}
    mov r0, r5
    bl _ZN4Unit10getElementEv
    mov r4, r0
    mov r0, r7
    bl _ZN4Unit10getElementEv
    mov r2, r0
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame19hasElementAdvantageEii
    add sp, sp, #0x14
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    ldr r4, =gBall
    mov r8, r0
    ldr r0, [r4, #0x48]
    mov r7, r1
    mov r6, r2
    mov r5, r3
    bl _Z7GetUniti
    movs r4, r0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r2, [r4, #0x84]
    mov r0, r8
    mov r1, r4
    ldr r10, [r2, #4]
    bl _ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit
    mov r9, r0
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r2, r6
    mov r0, r8
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    add r1, r10, r9
    sub r2, r1, r0
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit__02156D3C
    mov r0, r8
    mov r1, r4
    mov r2, r7
    mov r3, r5
    bl _ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit__02156D3C:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl(void) {}
#else
extern "C" asm void _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl(void)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #4
    mov r6, r0
    mov r5, r1
    mov r4, r3
    bl _ZN9CUtilGame26isUnitWithinBallHolderDistEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl__02156DA8
    ldr r1, =0x00020011
    ldr r0, =gBall
    str r1, [sp]
    ldmia r0, {r2, r3}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame24getUnitDistanceRankToPosEP4Unitllm
    ldr r1, [sp, #0x18]
    cmp r1, #0
    strne r0, [r1]
    cmp r0, #0
    ble L__ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl__02156DA8
    cmp r0, r4
    addle sp, sp, #4
    movle r0, #1
    ldmlefd sp!, {r3, r4, r5, r6, pc}
L__ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl__02156DA8:
    mov r0, #0
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x18
    mov r5, r0
    mov r4, r1
    mov r8, r2
    mov r7, #0
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    addeq sp, sp, #0x18
    moveq r0, r7
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    sub r6, r7, #1
    add r3, sp, #0x14
    mov r0, r5
    mov r1, r4
    mov r2, #0x20000
    str r6, [sp]
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    mov r0, r4
    movne r7, #1
    bl _Z14GetUnitTeamIdxP4Unit
    add r0, r5, r0, lsl #2
    ldr r0, [r0, #0x28c]
    tst r0, #1
    cmpne r7, #0
    beq L__ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit__02156EA8
    tst r8, #1
    beq L__ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit__02156EA8
    add r6, sp, #0xc
    mov r7, #0
    add r3, sp, #4
    mov r0, r5
    mov r1, r4
    mov r2, r6
    str r7, [sp]
    bl _ZN9CUtilGame24findThroughPassTargetPosEP4UnitP8FieldPosS3_Pi
    cmp r0, #0
    beq L__ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit__02156EA8
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame17rollCpuPassChanceEP4Unit
    cmp r0, #0
    addeq sp, sp, #0x18
    moveq r0, r7
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame18setTeamLastKickPosEP4Unitll
    mov r0, r5
    mov r1, r4
    mov r2, r6
    sub r3, r7, #1
    bl _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit__02156EA8:
    mov r0, #0
    add sp, sp, #0x18
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22tryDribblePastDefenderEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22tryDribblePastDefenderEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #0xc
    mov r5, r1
    mov r6, r0
    mov r0, r5
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame22tryDribblePastDefenderEP4Unit__02156EEC
    mov r0, r6
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    addeq sp, sp, #0xc
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, pc}
L__ZN9CUtilGame22tryDribblePastDefenderEP4Unit__02156EEC:
    ldr r1, =gFieldEnvData
    mov r0, r6
    ldr r2, [r1, #0xd8]
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22tryDribblePastDefenderEP4Unit__02156F50
    add r4, sp, #4
    mov r12, #0x8c000
    ldr r3, =0x0010000F
    mov r0, r6
    mov r1, r5
    mov r2, r4
    str r12, [sp]
    bl _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil
    cmp r0, #0
    beq L__ZN9CUtilGame22tryDribblePastDefenderEP4Unit__02156F50
    mov r0, r6
    mov r1, r5
    mov r2, r4
    mvn r3, #0
    bl _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti
    add sp, sp, #0xc
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, pc}
L__ZN9CUtilGame22tryDribblePastDefenderEP4Unit__02156F50:
    mov r0, #0
    add sp, sp, #0xc
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

void CUtilGame::thinkActionTacticsMove(Unit *unit)
{
    BOOL sameTeam = FALSE;
    if (gBall.ownerUnitIdx >= 0 && IsSameTeam(gBall.ownerUnitIdx, *(s16 *)((u8 *)unit + 0x94)))
    {
        sameTeam = TRUE;
    }
    if (sameTeam)
    {
        this->thinkTacticsAttackMove(unit);
    }
    else
    {
        this->thinkTacticsDefenseMove(unit);
    }
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    mov r4, #0
    sub r2, r4, #1
    mov r9, r1
    mov r10, r0
    mov r0, r9
    str r2, [sp, #0x14]
    add r11, sp, #0xc
    bl _Z16GetUnitPitchSideP4Unit
    mov r7, r0
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    bl _Z14GetPenaltyAreai
    mov r5, r0
    cmp r7, #0
    ldreq r8, [r5, #4]
    mov r0, r9
    ldrne r8, [r5, #0xc]
    mov r6, #0
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__021571C0
    ldr r1, [r9, #0x84]
    mov r0, r10
    ldr r2, [r1, #4]
    mov r1, r7
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    mov r4, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit
    mov r0, r9
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    movne r6, #1
    bne L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__021570B4
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157074
    ldr r0, [r9, #0x88]
    ldrh r0, [r0, #0x2a]
    cmp r0, #0x5a
    movhi r6, #1
    b L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__021570B4
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157074:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__021570A0
    add r2, sp, #0xc
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__021570A0:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__021570B4:
    cmp r6, #0
    beq L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157180
    add r5, sp, #0x14
    ldr r6, =0x00140B0F
    mov r0, r10
    mov r1, r9
    mov r2, r11
    mov r3, r5
    str r6, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157104
    orr r0, r6, #0x200
    bic r6, r0, #0x40000
    mov r0, r10
    mov r1, r9
    mov r2, r11
    mov r3, r5
    str r6, [sp]
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157104:
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157134
    ldr r0, [sp, #0x14]
    bl _Z7GetUniti
    mov r1, r0
    mov r0, r10
    mov r3, r6
    add r2, r8, r4
    bl _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
    cmp r0, #0
    addne sp, sp, #0x18
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157134:
    mov r0, r9
    bl _ZN4Unit11getSaveDataEv
    ldrb r4, [r0, #0x61]
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r2, r0
    mov r0, r10
    mov r1, r9
    add r2, r2, r4
    bl _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit
    cmp r0, #0
    addne sp, sp, #0x18
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame22tryDribblePastDefenderEP4Unit
    cmp r0, #0
    addne sp, sp, #0x18
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157180:
    ldr r1, [r9, #0x84]
    mov r2, #0x2d
    ldr r0, [r1]
    mov r4, #0
    str r0, [sp, #0xc]
    ldr r1, [r1, #4]
    mov r0, r10
    str r1, [sp, #0x10]
    str r4, [sp]
    str r4, [sp, #4]
    mov r1, r9
    sub r3, r2, #0x2e
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__021571C0:
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame20getTeamShootLineFarYEi
    mov r2, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157208
    ldr r2, =gBall
    add r3, sp, #0xc
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_
    cmp r0, #0
    bne L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__0215721C
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__02157208:
    add r2, sp, #0xc
    mov r0, r10
    mov r1, r9
    mov r3, #1
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
L__ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit__0215721C:
    mov r0, r11
    mov r1, r5
    mov r2, #0x4000
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
    mov r5, #0
    mov r0, r10
    mov r1, r9
    mov r2, r11
    mov r3, r4
    str r5, [sp]
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x3c
    ldr r4, =gBall
    mov r2, #0x80000000
    movs r9, r1
    mov r10, r0
    str r2, [sp, #0x34]
    str r2, [sp, #0x38]
    cmpne r4, #0
    mov r7, #0
    addeq sp, sp, #0x3c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    mov r5, r0
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    mov r8, r0
    mov r0, r5
    mov r6, r7
    strb r7, [sp, #0x30]
    bl _Z14GetPenaltyAreai
    mov r11, r0
    mov r0, r5
    bl _Z15GetGoalAreaRecti
    mov r2, #0x4000
    str r0, [sp, #0x20]
    cmp r5, #1
    ldreq r0, [r11, #0xc]
    mov r1, r5
    streq r0, [sp, #0xc]
    ldrne r0, [r11, #4]
    rsb r2, r2, #0
    strne r0, [sp, #0xc]
    mov r0, r10
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    mov r2, #0x4000
    rsb r2, r2, #0
    str r0, [sp, #0x28]
    mov r0, r10
    mov r1, r5
    add r2, r2, #0x1000
    bl _ZN9CUtilGame16getGoalNetDepthYEil
    str r0, [sp, #0x1c]
    mov r1, r8
    mov r0, r10
    bl _ZN9CUtilGame20getTeamShootLineFarYEi
    str r0, [sp, #0x18]
    ldrb r1, [r4, #0x58]
    mov r0, r10
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    str r0, [sp, #0x14]
    mov r8, #1
    ldr r3, =gBall
    str r8, [sp]
    mov r0, r10
    mov r1, r9
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame24getUnitDistanceRankToPosEP4Unitllm
    cmp r0, #1
    ldr r1, [r9, #0x84]
    mov r0, r11
    movne r8, #0
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    str r0, [sp, #0x10]
    mvn r1, #0
    ldr r0, [r4, #0x48]
    str r1, [sp, #0x2c]
    cmp r0, r1
    ble L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021574CC
    bl _Z7GetUniti
    movs r6, r0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474
    ldr r0, [sp, #0x10]
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474
    ldr r0, [sp, #0x14]
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474
    ldr r2, [r6, #0x84]
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r5, r0
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    ldr r2, [sp, #0xc]
    ldr r1, [sp, #0x28]
    add r3, r2, r1
    mov r2, r0
    mov r0, #0x80000
    str r0, [sp]
    ldr r0, [sp, #0x2c]
    mov r1, r5
    str r0, [sp, #4]
    mov r0, r10
    bl _ZN9CUtilGame22countTeamUnitsAheadOfYEiilmi
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474
    mov r0, r9
    mov r4, #0
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x32
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157460
    str r4, [sp]
    str r4, [sp, #4]
    str r4, [sp, #8]
    ldrsh r3, [r6, #0x94]
    mov r0, r10
    mov r1, r9
    mov r2, #0x32
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    add sp, sp, #0x3c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157460:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x3c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157474:
    add r5, sp, #0x34
    add r6, sp, #0x30
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r5
    str r6, [sp]
    bl _ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2_
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021574B0
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r5
    bl _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021574B0:
    add r0, sp, #0x34
    mov r1, r11
    mov r2, #0x4000
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
    mov r6, #0
    mov r7, #1
    b L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021574CC:
    ldr r0, [r4, #0x4c]
    bl _Z7GetUniti
    ldr r1, [sp, #0x14]
    str r0, [sp, #0x24]
    cmp r1, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157560
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157560
    ldrsh r1, [r0, #8]
    ldr r0, =0x000001F6
    cmp r1, r0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157560
    mov r0, r10
    mov r1, r9
    mov r2, r4
    add r3, sp, #0x34
    bl _ZN9CUtilGame19applyShootCurveSpinEP9BallStatel
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157560
    add r0, sp, #0x34
    mov r1, r11
    mov r2, #0x4000
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
    mov r0, #0
    str r0, [sp]
    ldrb r3, [sp, #0x30]
    mov r0, r10
    mov r1, r9
    add r2, sp, #0x34
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame18faceUnitTowardBallEP4Unit
    add sp, sp, #0x3c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157560:
    ldr r0, [sp, #0x24]
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215762C
    mov r0, r11
    add r1, r4, #0x18
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215762C
    ldr r0, [sp, #0x20]
    add r1, r4, #0x18
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157608
    ldrb r0, [r4, #0x5f]
    tst r0, #0x40
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021575CC
    ldrb r0, [r4, #0x58]
    cmp r0, #0x16
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157608
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021575CC:
    ldr r1, [r4, #0x1c]
    ldr r2, [sp, #0x1c]
    mov r0, r10
    mov r3, r5
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215762C
    ldr r1, [r4, #0x1c]
    ldr r0, [r4, #0x18]
    mov r7, #1
    str r0, [sp, #0x34]
    str r1, [sp, #0x38]
    strb r7, [sp, #0x30]
    mov r6, #0x2f
    b L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215762C
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157608:
    cmp r8, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215762C
    ldr r1, [r4, #0x1c]
    ldr r0, [r4, #0x18]
    mov r7, #1
    str r0, [sp, #0x34]
    str r1, [sp, #0x38]
    strb r7, [sp, #0x30]
    mov r6, #0x10
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215762C:
    ldr r0, [sp, #0x10]
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021576B4
    cmp r8, #0
    add r6, sp, #0x34
    mov r0, #1
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157660
    ldmia r4, {r1, r2}
    str r1, [sp, #0x34]
    str r2, [sp, #0x38]
    strb r0, [sp, #0x30]
    mov r6, #0x10
    b L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021576A0
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157660:
    add r7, sp, #0x30
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r6
    str r7, [sp]
    bl _ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2_
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157698
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r6
    bl _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157698:
    mov r6, #0
    strb r6, [sp, #0x30]
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021576A0:
    add r0, sp, #0x34
    add r1, sp, #0x38
    mov r7, #1
    bl _Z21ClampPosToFieldBoundsPlS_
    b L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157710
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021576B4:
    ldr r1, [sp, #0x24]
    mov r0, r9
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157710
    ldr r2, [sp, #0x24]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157710
    mov r0, r11
    mov r1, r4
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    cmpne r8, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157710
    ldmia r4, {r0, r1}
    mov r7, #1
    str r0, [sp, #0x34]
    str r1, [sp, #0x38]
    strb r7, [sp, #0x30]
    mov r6, #0x10
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157710:
    cmp r7, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
    ldr r1, [r4, #4]
    ldr r2, [sp, #0x18]
    mov r0, r10
    mov r3, r5
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157744
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157744:
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215777C
    cmp r8, #0
    mov r2, #1
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215777C
    ldmia r4, {r0, r1}
    strb r2, [sp, #0x30]
    str r0, [sp, #0x34]
    str r1, [sp, #0x38]
    mov r6, #0
    b L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__0215777C:
    ldrb r0, [sp, #0x30]
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    beq L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
    ldr r0, [r10, #0x59c]
    cmp r0, r5
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
    add r0, r10, #0x5a0
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    movne r7, #0
    strneb r7, [sp, #0x30]
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC
    ldr r0, [r10, #0x5a0]
    mov r7, #1
    str r0, [sp, #0x34]
    ldr r0, [r10, #0x5a4]
    mov r6, #0x11
    str r0, [sp, #0x38]
    strb r7, [sp, #0x30]
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021577DC:
    cmp r7, #0
    add r5, sp, #0x34
    mov r7, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157808
    add r3, sp, #0x34
    mov r0, r10
    mov r1, r9
    mov r2, r4
    bl _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_
    strb r7, [sp, #0x30]
    mov r6, #0x2f
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157808:
    mov r0, r5
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157858
    ldr r1, [r9, #0x84]
    mov r0, r10
    mov r2, r5
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, #0xc000
    bgt L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157858
    ldr r1, [r9, #0x84]
    ldr r0, [sp, #0x34]
    ldr r2, [r1]
    sub r1, r0, #0x2000
    cmp r2, r1
    mov r6, #9
    blt L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157858
    add r0, r0, #0x2000
    cmp r2, r0
    strle r2, [sp, #0x34]
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__02157858:
    mov r0, r5
    mov r1, r11
    mov r2, #0x4000
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame18faceUnitTowardBallEP4Unit
    cmp r6, #0
    cmpne r6, #9
    bne L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021578A0
    str r7, [sp]
    ldrb r3, [sp, #0x30]
    add r2, sp, #0x34
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
    add sp, sp, #0x3c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit__021578A0:
    stmia sp, {r5, r7}
    mov r0, r10
    mov r1, r9
    mov r2, r6
    str r7, [sp, #8]
    sub r3, r7, #1
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
    ldrb r0, [sp, #0x30]
    cmp r0, #0
    addeq sp, sp, #0x3c
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    mov r1, #0x20
    bl _ZN4Unit13addFieldFlagsEt
    add sp, sp, #0x3c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::clampAndSetUnitMovePath(Unit *unit, FieldPos *pos, int arg3, int arg4)
{
    ClampPosToFieldBounds(&pos->x, &pos->z);
    this->setUnitDribblePath(unit, pos, arg4, arg3);
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_(void) {}
#else
extern "C" asm void _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r7, r0
    mov r0, r1
    mov r5, r2
    mov r6, r3
    bl _ZN4Unit10getTeamIdxEv
    mov r11, r0
    mov r0, r7
    mov r1, r11
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r9, r0
    mov r0, r7
    mov r1, r5
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    addne r5, r5, #0x18
    mov r0, r9
    ldmia r5, {r4, r5}
    bl _Z17GetTeamGoalBoundsi
    mov r2, #0x2000
    ldr r3, [r0]
    ldr r1, [r0, #8]
    mov r0, r7
    sub r10, r1, r3
    mov r1, r9
    rsb r2, r2, #0
    add r8, r3, r10, asr #1
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r1, r9
    mov r9, r0
    mov r0, r7
    mov r2, #0
    str r8, [r6]
    str r9, [r6, #4]
    bl _ZN9CUtilGame12getGoalLineYEil
    sub r0, r5, r0
    sub r1, r4, r8
    bl FX_Atan2Idx
    add r1, r10, r10, lsl #1
    mov r5, r0
    mov r0, r11
    mov r4, r1, asr #2
    bl _Z23GetOpponentTeamIdxByIdxi
    mov r10, r0
    mov r0, r7
    mov r1, r11
    bl _ZN9CUtilGame21getTeamShootLineNearYEi
    mov r1, #0
    sub r12, r1, #1
    mov r3, r0
    mov r0, r7
    mov r7, #0x80000
    mov r1, r11
    mov r2, r10
    stmia sp, {r7, r12}
    bl _ZN9CUtilGame22countTeamUnitsAheadOfYEiilmi
    cmp r0, #0
    addgt r0, r4, r4, lsl #2
    movgt r4, r0, asr #3
    mov r0, r5, asr #4
    mov r5, r0, lsl #1
    add r1, r5, #1
    ldr r0, =FX_SinCosTable_
    mov r1, r1, lsl #1
    ldrsh r0, [r0, r1]
    smull r1, r0, r4, r0
    adds r1, r1, #0x800
    adc r0, r0, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    cmp r4, #0x20000
    ldr r0, =gLogicThink
    movgt r4, #0x20000
    add r8, r8, r1
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    addne r0, r4, r4, lsl #1
    movne r4, r0, asr #2
    ldr r0, =FX_SinCosTable_
    mov r1, r5, lsl #1
    ldrsh r1, [r0, r1]
    str r8, [r6]
    mov r0, #1
    smull r2, r1, r4, r1
    adds r2, r2, #0x800
    adc r1, r1, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    add r1, r9, r2
    str r1, [r6, #4]
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24isSpecialShootAnimActiveEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame24isSpecialShootAnimActiveEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #8
    ldr r9, =gBall
    mov r7, r0
    ldr r0, [r9, #0x48]
    bl _Z7GetUniti
    mov r4, r0
    ldr r0, [r9, #0x4c]
    bl _Z7GetUniti
    mov r5, r0
    mov r0, r7
    bl _ZN9CUtilGame14getBallZoneIdxEv
    mov r1, r0
    mov r0, r7
    bl _ZN9CUtilGame17isBallZonePkShootEi
    cmp r0, #0
    bne L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C1C
    mov r8, #1
    mov r6, #0
    add r10, sp, #4
    mov r0, r7
    mov r1, r9
    mov r2, r8
    mov r3, r6
    str r10, [sp]
    bl _ZN9CUtilGame15launchClearBallEv
    cmp r0, #0
    movne r9, r8
    bne L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157B4C
    mov r0, r7
    mov r1, r9
    mov r2, r6
    mov r3, r6
    str r10, [sp]
    bl _ZN9CUtilGame15launchClearBallEv
    cmp r0, #0
    movne r9, r6
    movne r6, r8
    bne L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157B4C
    add sp, sp, #8
    mov r0, r6
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157B4C:
    ldrb r0, [sp, #4]
    cmp r0, #0
    bne L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C1C
    cmp r4, #0
    beq L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157B94
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    cmp r9, r0
    beq L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157B94
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame18getTeamOnPitchSideEi
    mov r3, r0
    mov r0, r7
    mov r1, r4
    mov r2, #0x11
    bl _ZN9CUtilGame19notifyBallKickEventEi
    b L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C10
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157B94:
    cmp r5, #0
    beq L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BC4
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    cmp r9, r0
    beq L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BC4
    mov r0, r5
    bl _Z14GetUnitTeamIdxP4Unit
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BB4:
    mov r1, r0
    mov r0, r7
    bl _ZN9CUtilGame10recordGoalEi
    b L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C10
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BC4:
    cmp r4, #0
    beq L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BDC
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    cmp r9, r0
    beq L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BF4
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BDC:
    cmp r5, #0
    beq L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C04
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    cmp r9, r0
    bne L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C04
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BF4:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame18getTeamOnPitchSideEi
    b L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157BB4
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C04:
    add sp, sp, #8
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C10:
    add sp, sp, #8
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame24isSpecialShootAnimActiveEv__02157C1C:
    mov r0, #0
    add sp, sp, #8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm(void) {}
#else
extern "C" asm void _ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    movs r9, r1
    str r2, [sp, #0xc]
    mov r10, r0
    mov r4, #0
    mov r5, r3
    addeq sp, sp, #0x2c
    moveq r0, r4
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    str r0, [sp, #0x1c]
    mov r0, #1
    str r0, [sp, #0x20]
    tst r5, #0x800000
    ldrne r8, [sp, #0x20]
    moveq r8, r4
    tst r5, #0x80
    moveq r0, #1
    streq r0, [sp, #0x10]
    movne r0, #0
    strne r0, [sp, #0x10]
    cmp r8, #0
    beq L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157CAC
    ldr r1, [sp, #0x1c]
    mov r0, r10
    sub r2, r4, #0xc000
    mov r3, #1
    str r4, [sp]
    bl _ZN9CUtilGame19getTeamOffsideLineYEilih
    str r0, [sp, #0x18]
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157CAC:
    mov r0, r10
    mov r1, #0xa
    bl _ZN9CUtilGame16getFieldAreaRectEi
    mov r4, #0x18
    mov r11, r0
    mov r0, r4
    bl _ZN6Random5RandBEm
    adds r0, r0, #0x18
    mov r0, r4
    beq L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157CF4
    bl _ZN6Random5RandBEm
    add r0, r0, #0x18
    mov r0, r0, lsl #0xc
    bl _ffltu
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157D0C
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157CF4:
    bl _ZN6Random5RandBEm
    add r0, r0, #0x18
    mov r0, r0, lsl #0xc
    bl _ffltu
    mov r1, #0x3f000000
    bl _fsub
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157D0C:
    bl _ffix
    mov r4, r0
    ldr r2, [r11, #8]
    ldr r0, [r11]
    mov r1, r4
    sub r0, r2, r0
    bl _s32_div_f
    mov r0, r0, lsl #0x18
    mov r0, r0, asr #0x18
    str r0, [sp, #0x28]
    ldr r6, [r11, #0xc]
    ldr r0, [r11, #4]
    mov r1, r4
    sub r0, r6, r0
    bl _s32_div_f
    mov r0, r0, lsl #0x18
    mov r0, r0, asr #0x18
    str r0, [sp, #0x14]
    ldr r0, [r9, #0x84]
    mov r1, r4
    ldr r0, [r0, #4]
    sub r0, r6, r0
    bl _s32_div_f
    mov r0, r0, lsl #0x18
    mov r3, r0, asr #0x18
    ands r2, r5, #0x80000
    movne r0, r3
    moveq r0, #0
    ldr r1, [sp, #0x1c]
    mov r0, r0, lsl #0x18
    mov r0, r0, asr #0x18
    cmp r1, #0
    bne L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157DA8
    cmp r2, #0
    ldreq r3, [sp, #0x14]
    mov r0, #0
    sub r1, r0, #1
    str r3, [sp, #0x14]
    str r1, [sp, #0x20]
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157DA8:
    tst r5, #0x20000
    ldrne r1, [sp, #0x20]
    rsbne r1, r1, #0
    movne r1, r1, lsl #0x18
    movne r1, r1, asr #0x18
    strne r1, [sp, #0x20]
    ldr r1, [sp, #0x20]
    add r0, r0, r1
    mov r1, r0, lsl #0x18
    ldr r0, [sp, #0x14]
    cmp r0, r1, asr #24
    mov r0, r1, asr #0x18
    str r0, [sp, #0x24]
    ble L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F58
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157DE0:
    ldr r0, [sp, #0x20]
    cmp r0, #0
    ldrgt r0, [sp, #0x24]
    ldrle r1, [sp, #0x14]
    ldrle r0, [sp, #0x24]
    suble r0, r1, r0
    mov r0, r0, lsl #0x18
    mov r1, r0, asr #0x18
    ldr r0, [sp, #0x10]
    cmp r0, #0
    ldr r0, [r11, #4]
    mla r6, r4, r1, r0
    beq L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157E64
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame18isSetPieceBallZoneEi
    cmp r0, #0
    bne L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157E64
    ldr r2, [sp, #0x18]
    ldr r3, [sp, #0x1c]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    bne L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157E64
    cmp r8, #0
    beq L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F38
    mov r0, #3
    bl _ZN6Random5RandBEm
    cmp r0, #0
    bne L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F38
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157E64:
    ldr r0, [sp, #0x28]
    mov r5, #0
    cmp r0, #0
    ble L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F38
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157E74:
    ldr r1, [r11]
    mov r0, r9
    mla r7, r4, r5, r1
    bl _Z18GetOpponentTeamIdxP4Unit
    str r0, [sp]
    mov r0, #0
    str r0, [sp, #4]
    ldr r0, =0x00080009
    mov r1, r7
    str r0, [sp, #8]
    mov r0, r10
    mov r2, r6
    mov r3, r4
    bl _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm
    cmp r0, #0
    bne L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F20
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    str r0, [sp]
    mov r0, #0
    str r0, [sp, #4]
    ldr r0, =0x00080009
    mov r1, r7
    str r0, [sp, #8]
    mov r0, r10
    mov r2, r6
    mov r3, r4
    bl _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm
    cmp r0, #0
    bne L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F04
    cmp r8, #0
    beq L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F20
    mov r0, #0x32
    bl _ZN6Random5RandBEm
    cmp r0, #0
    bne L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F20
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F04:
    ldr r0, [sp, #0xc]
    add sp, sp, #0x2c
    cmp r0, #0
    strne r7, [r0]
    strne r6, [r0, #4]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F20:
    add r0, r5, #1
    mov r1, r0, lsl #0x18
    ldr r0, [sp, #0x28]
    mov r5, r1, asr #0x18
    cmp r0, r1, asr #24
    bgt L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157E74
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F38:
    ldr r0, [sp, #0x24]
    add r0, r0, #1
    mov r1, r0, lsl #0x18
    ldr r0, [sp, #0x14]
    cmp r0, r1, asr #24
    mov r0, r1, asr #0x18
    str r0, [sp, #0x24]
    bgt L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157DE0
L__ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm__02157F58:
    mov r0, #0
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
