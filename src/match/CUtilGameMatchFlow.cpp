// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern FieldRect gGoalAreaHome;
extern FieldRect gGoalAreaAway;

extern "C" {
extern u8 gBallTargetPos[];
void _ZN11ShootRecord16isFirstShootStepEv(void);
void _ZN9CUtilGame19resetHomeEventQueueEv(void);
void _ZN9CUtilGame17getHomeEventQueueEv(void);
void _ZN9CUtilGame19resetAwayEventQueueEv(void);
void _ZN9CUtilGame17getAwayEventQueueEv(void);
void _ZN9CUtilGame23getShootBlockActionTypeEP4UnitP11ShootRecord(void);
void _ZN9CUtilGame20canUseCommandInMatchEi(void);
void _ZN9CUtilGame14setFieldScrollEii(void);
void _ZN9CUtilGame15stopAndFaceBallEP4Unit(void);
void _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll(void);
void _ZN9CUtilGame17onLooseBallCaughtEP4Unit(void);
void _ZN9CUtilGame18triggerShootBattleEP4UnitS1_(void);
void _ZN9CUtilGame19applyShootCurveSpinEP9BallStatel(void);
void _ZN9CUtilGame19notifyBallKickEventEi(void);
void _ZN9CUtilGame19onFeverGaugeChangedEii(void);
void _ZN9CUtilGame19onMatchClockStartedEv(void);
void _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti(void);
void _ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos(void);
void _ZN9CUtilGame20findAntiShootBlockerEP4Unit(void);
void _ZN9CUtilGame20resetAllMatchTargetsEv(void);
void _ZN9CUtilGame20updateAwayEventQueueEv(void);
void _ZN9CUtilGame20updateHomeEventQueueEv(void);
void _ZN9CUtilGame20updateMatchFrameMainEv(void);
void _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos(void);
void _ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2_(void);
void _ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState(void);
void _ZN9CUtilGame21clampBallBounceBoundsEP9BallState(void);
void _ZN9CUtilGame21collectPassCandidatesEP4UnitPvi(void);
void _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi(void);
void _ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState(void);
void _ZN9CUtilGame22calcBallBounceVelocityEP9BallState(void);
void _ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1_(void);
void _ZN9CUtilGame22evaluateBallTrapResultEP4Uniti(void);
void _ZN9CUtilGame22findNearestSupportUnitEP4Unit(void);
void _ZN9CUtilGame22notifyTeamGoalConcededEP4Unit(void);
void _ZN9CUtilGame22updateUnitActionMotionEP4Unit(void);
void _ZN9CUtilGame23applyBallDeflectImpulseEP9BallStatel(void);
void _ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0_(void);
void _ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph(void);
void _ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2_(void);
void _ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos(void);
void _ZN9CUtilGame23findNearestUnitMatchingEllmiiii(void);
void _ZN9CUtilGame23updateUserEncountStreakEi(void);
void _ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv(void);
void _ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2_(void);
void _ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord(void);
void _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit(void);
void _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph(void);
void _ZN9CUtilGame25calcKeeperFormationTargetEP4UnitP8FieldPosS2_Ph(void);
void _ZN9CUtilGame25calcShootChainDelayFramesEP4Unit(void);
void _ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt(void);
void _ZN9CUtilGame25insertSortedPassCandidateEPviPKv(void);
void _ZN9CUtilGame25onSpecialCommandTriggeredEi(void);
void _ZN9CUtilGame25triggerShootChainCutsceneEiiiii(void);
void _ZN9CUtilGame25updateShootChainExecutionEv(void);
void _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph(void);
void _ZN9CUtilGame26findNearestChasingTeammateEP4Unit(void);
void _ZN9CUtilGame26getTeamFormationPowerBonusEi(void);
void _ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli(void);
extern u8 gMatchFrameTimer[];
void _Z10IsSameTeamii(void);
void _Z14GetPenaltyAreai(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z14GetUserTeamIdxv(void);
void _Z15GetGoalAreaRecti(void);
void _Z16AreUnitsSameTeamP4UnitS0_(void);
void _Z16CalcMidpointFx32ll(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z16IsUnitBallHolderP4Unit(void);
void _Z16UnitHasWaypointsPK4Unit(void);
void _Z17CalcMidpointAnglett(void);
void _Z17FieldRectContainsPK9FieldRectPK8FieldPos(void);
void _Z17GetTeamGoalBoundsi(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18CalcAngleDiffShorttt(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18InvalidateFieldPosPv(void);
void _Z18IsAngleWithinRangettt(void);
void _Z18IsCoordInFieldRectllPK9FieldRect(void);
void _Z18IsPointInFieldRectPK9FieldRectll(void);
void _Z18IsPosInFieldBoundsll(void);
void _Z19CalcAngleBetweenPosPKvS0_(void);
void _Z19CalcSignedAngleDifftti(void);
void _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl(void);
void _Z19IsWirelessMatchModev(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z20IsAngleInSectorRangetttii(void);
void _Z20IsPointInsideGoalBoxll(void);
void _Z20NotifyMatchBallEventi(void);
void _Z21ClampAngleToHalfRanget(void);
void _Z21ClampPosToFieldRectExP8FieldPosPK9FieldRecti(void);
void _Z21NotifyPlayScreenEventi(void);
void _Z21ReflectAngleInBounds2ti(void);
void _Z23CalcRayRectIntersectionPK8FieldPosS1_PK9FieldRectPS_(void);
void _Z23CalcSegmentCircleHitPosPK8FieldPosS1_S1_lPS_(void);
void _Z23GetOpponentTeamIdxByIdxi(void);
void _Z23GetTeamCurrentGoalScorei(void);
void _Z23SetEncountAttackerPowerPvi(void);
void _Z23SetEncountDefenderPowerPvi(void);
void _Z26SetPlayScreenFieldOverlayBi(void);
void _Z26SetPlayScreenFieldOverlayCi(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink11getTeamInfoEi(void);
void _ZN11CLogicThink12isMiniBattleEv(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN11CLogicThink17getTeamMatchStatsEi(void);
void _ZN11CLogicThink20getCurrentBattleInfoEv(void);
void _ZN11CLogicThink22getCommandActionOffsetEi(void);
void _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit(void);
void _ZN11ShootRecord17isSpecialShoot502Ev(void);
void _ZN12CBallPhysics13getStepLengthEv(void);
void _ZN12SCommandInfo15isNotFlag100BitEv(void);
void _ZN12SCommandInfo15isNotFlag200BitEv(void);
void _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit(void);
void _ZN13EncountRecord16getAttackerPowerEv(void);
void _ZN13EncountRecord16getDefenderPowerEv(void);
void _ZN13EncountRecord17matchesResultSideEi(void);
void _ZN13SFieldEnvData15hasAnyPitchWallEv(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN14C3DFieldSprite15playShootEffectEP4Uniti(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit11getSaveDataEv(void);
void _ZN4Unit12getCurrentStEv(void);
void _ZN4Unit12getCurrentTpEv(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit12isGoalkeeperEv(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN4Unit13setFieldStateEht(void);
void _ZN4Unit14clearWaypointsEv(void);
void _ZN4Unit14getThinkActionEv(void);
void _ZN4Unit14isActionLockedEv(void);
void _ZN4Unit15incrementStatA0Ev(void);
void _ZN4Unit16addSpCmdUseCountEthPh(void);
void _ZN4Unit16removeFieldFlagsEt(void);
void _ZN4Unit19getFieldActionParamEv(void);
void _ZN4Unit20incrementGoalsScoredEv(void);
void _ZN4Unit6canActEv(void);
void _ZN4Unit8getLevelEv(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN6Random5RandAEm(void);
void _ZN6Random5RandBEm(void);
void _ZN7CConfig8getParamEPKc(void);
void _ZN9BallState12setNoArcFlagEh(void);
void _ZN9CUtilGame10setPkPhaseEi(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame14isUnitDefenderEP4Unit(void);
void _ZN9CUtilGame14updateBallMainEv(void);
void _ZN9CUtilGame15getPkGoalkeeperEi(void);
void _ZN9CUtilGame15isAttackingUnitEP4Unit(void);
void _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence(void);
void _ZN9CUtilGame15isTacticsActiveEv(void);
void _ZN9CUtilGame15launchShootBallElliiiii(void);
void _ZN9CUtilGame15setPkActiveTeamEi(void);
void _ZN9CUtilGame15stepEventReplayEv(void);
void _ZN9CUtilGame16allocShootRecordEv(void);
void _ZN9CUtilGame16assignBallToUnitEiiiii(void);
void _ZN9CUtilGame16getFieldAreaRectEi(void);
void _ZN9CUtilGame16getHomePassRangeEv(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16getUnitPassRangeEP4Unit(void);
void _ZN9CUtilGame16hasBallTargetPosEP9BallState(void);
void _ZN9CUtilGame16isCutsceneActiveEv(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _ZN9CUtilGame16isUnitMidfielderEP4Unit(void);
void _ZN9CUtilGame16onShootGoalEventEP4Unit(void);
void _ZN9CUtilGame16stopUnitMovementEP4Unit(void);
void _ZN9CUtilGame16updateFieldUnitsEii(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17canUnitUseCommandEP4UnitS1_iiiiPii(void);
void _ZN9CUtilGame17isMatchHudVisibleEv(void);
void _ZN9CUtilGame17isTeamFeverActiveEi(void);
void _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_(void);
void _ZN9CUtilGame17setMatchEventModeEi(void);
void _ZN9CUtilGame17setMatchHudActiveEi(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame17setSetPieceStateAEi(void);
void _ZN9CUtilGame17setSetPieceStateBEi(void);
void _ZN9CUtilGame18allocEncountRecordEv(void);
void _ZN9CUtilGame18calcExactCoordDistEllll(void);
void _ZN9CUtilGame18canUnitControlBallEP4Unit(void);
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv(void);
void _ZN9CUtilGame18getEventPacketDataEi(void);
void _ZN9CUtilGame18getShootChainBonusEv(void);
void _ZN9CUtilGame18getTeamOnPitchSideEi(void);
void _ZN9CUtilGame18getTeamTacticsModeEi(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame18isAwayClearAllowedEv(void);
void _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos(void);
void _ZN9CUtilGame18isSetPieceBallZoneEi(void);
void _ZN9CUtilGame18isShootActionStateEi(void);
void _ZN9CUtilGame18launchGoalKickBallEv(void);
void _ZN9CUtilGame18recordPkKickResultEi(void);
void _ZN9CUtilGame18setUnitActionStateEP4Unitiiii(void);
void _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii(void);
void _ZN9CUtilGame18updateBallSpinRateEv(void);
void _ZN9CUtilGame19calcApproxCoordDistEllll(void);
void _ZN9CUtilGame19clearAllUnitTargetsEv(void);
void _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim(void);
void _ZN9CUtilGame19getTeamOffsideLineYEilii(void);
void _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi(void);
void _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i(void);
void _ZN9CUtilGame19releaseBallFromUnitEP4Uniti(void);
void _ZN9CUtilGame20allocNextEventRecordEi(void);
void _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti(void);
void _ZN9CUtilGame20countActiveTeamUnitsEi(void);
void _ZN9CUtilGame20getTeamShootLineFarYEi(void);
void _ZN9CUtilGame20getUnitDefensePosPtrEi(void);
void _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit(void);
void _ZN9CUtilGame20getUnitOffensePosPtrEi(void);
void _ZN9CUtilGame20resetPassTargetStateEv(void);
void _ZN9CUtilGame20resetUnitThinkActionEP4Uniti(void);
void _ZN9CUtilGame20updateBallHolderStepEv(void);
void _ZN9CUtilGame20updateMatchEventTickEv(void);
void _ZN9CUtilGame20updateMatchHudStateCEv(void);
void _ZN9CUtilGame20updateMatchStateStepEv(void);
void _ZN9CUtilGame20updateMatchThinkTickEv(void);
void _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21getUnitTeamBasePosPtrEP4Unit(void);
void _ZN9CUtilGame21isBallAboveHeadHeightEl(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame21isMatchStoppedOrEventEv(void);
void _ZN9CUtilGame21markOpponentBallTouchEP4UnitS1_P9BallState(void);
void _ZN9CUtilGame21rebuildThinkUnitTableEv(void);
void _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo(void);
void _ZN9CUtilGame22assignPassInterceptorsEP4UnitP9BallState(void);
void _ZN9CUtilGame22clearAllUnitFieldFlagsEv(void);
void _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm(void);
void _ZN9CUtilGame22getSignedForwardOffsetEil(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame22isBallCornerKickGroundEi(void);
void _ZN9CUtilGame22isEncountCheckDisabledEv(void);
void _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll(void);
void _ZN9CUtilGame22thinkActionTacticsMoveEP4Unit(void);
void _ZN9CUtilGame22triggerActionFlagUnitsEtmP4Unit(void);
void _ZN9CUtilGame22updateBattleTransitionEv(void);
void _ZN9CUtilGame22updateThrowInUnitThinkEP4Unit(void);
void _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit(void);
void _ZN9CUtilGame23checkShootGoalCollisionEP9BallStatei(void);
void _ZN9CUtilGame23findNearestActiveKeeperEi(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit(void);
void _ZN9CUtilGame23refreshMatchDistanceMapEv(void);
void _ZN9CUtilGame23resetSetPieceTimerStateEv(void);
void _ZN9CUtilGame23updateOpenPlayUnitThinkEv(void);
void _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit(void);
void _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame24calcUnitSprintSpeedBonusEP4Unit(void);
void _ZN9CUtilGame24getAntiShootRecordBeforeEi(void);
void _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi(void);
void _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll(void);
void _ZN9CUtilGame24updateShootChainSequenceEv(void);
void _ZN9CUtilGame25assignTeamDefenseMarkingsEv(void);
void _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_(void);
void _ZN9CUtilGame25comparePassCandidateScoreEiPKvS1_P8FieldPos(void);
void _ZN9CUtilGame25createForcedEncountResultEaah(void);
void _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil(void);
void _ZN9CUtilGame25isBallGroundTypeCatchableEh(void);
void _ZN9CUtilGame26updateUnitDistanceRankingsEv(void);
void _ZN9CUtilGame29checkBallOrEncountInteractionEv(void);
void _s32_div_f(void);
extern u8 gGameData[];
extern u8 gMatchBattleCtrl[];
extern u8 gMatchScHoseiPerStrA[];
extern u8 gMatchScHoseiPerStrB[];
extern u8 gMatchScHoseiPerStrC[];
extern u8 gPlayScreenCtx[];
extern u8 gTeamTacticsTable[];
extern u8 gWirelessUtil[];
}

void CUtilGame::setFieldScrollBounds(int minX, int maxX, int minY, int maxY)
{
    this->fieldScrollMinX = minX;
    this->fieldScrollMaxX = maxX;
    this->fieldScrollMinY = minY;
    this->fieldScrollMaxY = maxY;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame14setFieldScrollEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame14setFieldScrollEii(void)
{
    ldr r0, =gPlayFrameCount
    ldr r3, =gFieldEnvData
    ldr r0, [r0]
    cmp r1, r0
    beq L__ZN9CUtilGame14setFieldScrollEii__02148DC8
    ldrsh r12, [r3, #0xbc]
    ldrsh r0, [r3, #0xac]
    add r0, r12, r0
    sub r0, r0, #0xf0
    cmp r1, r0
    movgt r1, r0
    ldrsh r0, [r3, #0xa8]
    sub r0, r0, #0x100
    cmp r1, r0
    movgt r1, r0
    ldrsh r0, [r3, #0xbc]
    sub r0, r0, #0x10
    cmp r1, r0
    movlt r1, r0
    cmp r1, #0
    movlt r1, #0
L__ZN9CUtilGame14setFieldScrollEii__02148DC8:
    ldr r0, =gPlayEventCount
    ldr r0, [r0]
    cmp r2, r0
    beq L__ZN9CUtilGame14setFieldScrollEii__02148E18
    ldrsh r0, [r3, #0xbe]
    ldrsh r12, [r3, #0xbe]
    sub r0, r0, #0x1a
    cmp r2, r0
    movlt r2, r0
    ldrsh r0, [r3, #0xae]
    cmp r2, #0
    movlt r2, #0
    add r0, r12, r0
    sub r0, r0, #0xa6
    cmp r2, r0
    movgt r2, r0
    ldrsh r0, [r3, #0xaa]
    sub r0, r0, #0xc0
    cmp r2, r0
    movgt r2, r0
L__ZN9CUtilGame14setFieldScrollEii__02148E18:
    ldr r0, =gPlayFrameCount
    ldr r0, [r0]
    cmp r0, r1
    ldreq r0, =gPlayEventCount
    ldreq r0, [r0]
    cmpeq r0, r2
    moveq r0, #0
    bxeq lr
    ldr r3, =gPlayFrameCount
    ldr r0, =gPlayEventCount
    str r1, [r3]
    str r2, [r0]
    mov r0, #1
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0_(void) {}
#else
extern "C" asm void _ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0_(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r8, [sp, #0x28]
    ldr r7, [sp, #0x2c]
    movs r10, r1
    mov r5, r3
    cmpne r5, #0
    mov r9, r2
    mov r11, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [r10]
    ldr r0, [r10, #4]
    ldmia r5, {r2, r3}
    sub r2, r2, r1
    sub r0, r3, r0
    smull r1, r3, r2, r2
    adds r4, r1, #0x800
    smull r2, r1, r0, r0
    adc r3, r3, r11
    adds r2, r2, #0x800
    adc r0, r1, r11
    mov r1, r2, lsr #0xc
    mov r4, r4, lsr #0xc
    orr r1, r1, r0, lsl #20
    orr r4, r4, r3, lsl #20
    mov r0, r1, asr #4
    add r0, r0, r4, asr #4
    bl FX_Sqrt
    mov r4, r0, lsl #2
    ldmia r5, {r2, r6}
    ldmia r10, {r1, r3}
    sub r0, r6, r3
    sub r1, r2, r1
    bl FX_Atan2Idx
    smull r2, r1, r4, r4
    adds r2, r2, #0x800
    mov r6, r0
    adc r1, r1, r11
    mov r3, r2, lsr #0xc
    mov r0, r4, lsl #1
    orr r3, r3, r1, lsl #20
    smull r2, r1, r0, r9
    smull r0, r12, r9, r9
    adds r0, r0, #0x800
    adc r12, r12, r11
    mov r0, r0, lsr #0xc
    orr r0, r0, r12, lsl #20
    add r3, r3, r0
    smull r0, r12, r8, r8
    adds r0, r0, #0x800
    adc r12, r12, r11
    mov r0, r0, lsr #0xc
    orr r0, r0, r12, lsl #20
    sub r0, r3, r0
    adds r3, r2, #0x800
    adc r2, r1, r11
    mov r1, r3, lsr #0xc
    orr r1, r1, r2, lsl #20
    mov r5, r9, asr #0x1f
    bl FX_Div
    bl FX_AsinIdx
    add r1, r9, r8
    cmp r4, r1
    beq L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02149040
    cmp r4, r1
    mov r1, r11
    bge L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02148F9C
    subs r2, r9, r8
    rsbmi r2, r2, #0
    cmp r4, r2
    ble L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02148F9C
    ldrb r1, [sp, #0x30]
    cmp r1, #0
    addeq r1, r6, #0xff
    addne r0, r6, r0
    addeq r1, r1, #0xff00
    subeq r0, r1, r0
    mov r0, r0, lsl #0x10
    mov r6, r0, lsr #0x10
    b L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02149040
L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02148F9C:
    cmp r4, r8
    bge L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02149038
    cmp r7, #0
    beq L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02149030
    add r0, r6, #0x8000
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    mov r0, r0, asr #4
    mov r3, r0, lsl #1
    add r0, r3, #1
    ldr r2, =FX_SinCosTable_
    mov r0, r0, lsl #1
    ldrsh r6, [r2, r0]
    mov r0, r3, lsl #1
    ldrsh r2, [r2, r0]
    umull r3, r8, r9, r6
    mov r0, r6, asr #0x1f
    mla r8, r9, r0, r8
    adds r11, r3, #0x800
    mla r8, r5, r6, r8
    mov r0, r2, asr #0x1f
    umull r4, r3, r9, r2
    mla r3, r9, r0, r3
    mla r3, r5, r2, r3
    adc r0, r8, r1
    mov r6, r11, lsr #0xc
    ldr r2, [r10]
    orr r6, r6, r0, lsl #20
    add r5, r2, r6
    adds r4, r4, #0x800
    adc r0, r3, r1
    mov r1, r4, lsr #0xc
    ldr r2, [r10, #4]
    orr r1, r1, r0, lsl #20
    str r5, [r7]
    add r0, r2, r1
    str r0, [r7, #4]
L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02149030:
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02149038:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___02149040:
    cmp r7, #0
    mov r0, #0
    beq L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___021490C4
    mov r1, r6, asr #4
    mov r3, r1, lsl #1
    add r1, r3, #1
    ldr r2, =FX_SinCosTable_
    mov r1, r1, lsl #1
    ldrsh r6, [r2, r1]
    mov r1, r3, lsl #1
    ldrsh r2, [r2, r1]
    umull r3, r8, r9, r6
    mov r1, r6, asr #0x1f
    mla r8, r9, r1, r8
    adds r11, r3, #0x800
    mla r8, r5, r6, r8
    adc r6, r8, r0
    mov r8, r11, lsr #0xc
    mov r1, r2, asr #0x1f
    umull r4, r3, r9, r2
    mla r3, r9, r1, r3
    mla r3, r5, r2, r3
    adds r1, r4, #0x800
    ldr r2, [r10]
    orr r8, r8, r6, lsl #20
    add r4, r2, r8
    adc r0, r3, r0
    mov r1, r1, lsr #0xc
    ldr r2, [r10, #4]
    orr r1, r1, r0, lsl #20
    str r4, [r7]
    add r0, r2, r1
    str r0, [r7, #4]
L__ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0___021490C4:
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

fx32 CUtilGame::calcSegmentPointCross(const fx32 *seg, const FieldPos *pt)
{
    fx32 x1 = seg[0];
    fx32 y1 = seg[1];
    fx32 x2 = seg[2];
    fx32 px = pt->x;
    fx32 py = pt->z;
    fx32 y2 = seg[3];
    return FX_Mul(x1 - x2, py - y1) + FX_Mul(y1 - y2, x1 - px);
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23updateUserEncountStreakEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame23updateUserEncountStreakEi(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r1
    bl _Z14GetUserTeamIdxv
    mov r1, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink11getTeamInfoEi
    cmp r0, #0
    ldmeqfd sp!, {r4, pc}
    cmp r4, #0
    ldrneh r2, [r0, #0x44]
    ldr r1, =0x0000FFFF
    ldreqh r2, [r0, #0x46]
    cmp r2, r1
    blo L__ZN9CUtilGame23updateUserEncountStreakEi__02149194
    mov r1, #1
    cmp r4, #0
    movne r1, #0
    cmp r1, #0
    ldrneh r2, [r0, #0x44]
    ldreqh r2, [r0, #0x46]
    cmp r2, #1
    ldmlsfd sp!, {r4, pc}
    cmp r1, #0
    sub r1, r2, #1
    strneh r1, [r0, #0x44]
    streqh r1, [r0, #0x46]
    ldmfd sp!, {r4, pc}
L__ZN9CUtilGame23updateUserEncountStreakEi__02149194:
    add r1, r2, #1
    cmp r4, #0
    strneh r1, [r0, #0x44]
    streqh r1, [r0, #0x46]
    ldmfd sp!, {r4, pc}
}
#endif

void CUtilGame::resetMatchClockFrozen(void)
{
    this->matchClockFrozen = 0;
}

void CUtilGame::setMatchClockFrozen(u8 flag)
{
    this->matchClockFrozen = flag;
}

BOOL CUtilGame::isMatchPlayStateLocked(void)
{
    return this->matchClockFrozen;
}

void CUtilGame::setMatchTimeScale(fx32 scale)
{
    this->matchTimeScale = scale;
}

fx32 CUtilGame::getMatchTimeScale(void)
{
    return this->matchTimeScale;
}

void CUtilGame::setSlowMoTimerSeconds(int seconds)
{
    int frames = seconds * 30;
    this->slowMoTimer = frames * (*(u16 *)((u8 *)&gMatchFrameTimer + 0xC0));
}

void CUtilGame::resetMatchTimeScale(void)
{
    this->slowMoTimer = -1;
    this->matchTimeScale = FX32_ONE;
}

BOOL CUtilGame::stepSlowMoTimer(void)
{
    u16 step = *(u16 *)((u8 *)&gMatchFrameTimer + 0xC0);
    if (this->slowMoTimer >= 0)
    {
        this->slowMoTimer -= step;
        return FALSE;
    }
    return TRUE;
}

void CUtilGame::resetMatchEvents(void)
{
    this->setMatchEventId(-1);
    this->setMatchEventParam(0);
}

void CUtilGame::setMatchEventId(int id)
{
    this->matchEventId = id;
}

int CUtilGame::getMatchEventId(void)
{
    return this->matchEventId;
}

void CUtilGame::setMatchEventParam(int param)
{
    this->matchEventParam = param;
}

int CUtilGame::getMatchEventParam(void)
{
    return this->matchEventParam;
}

void CUtilGame::resetHomeEventQueue(void)
{
    for (int i = 0; i < 10; i++)
    {
        this->homeEventQueue[i] = -1;
    }
    this->homeEventQueueHead = 0;
    this->homeEventQueueTail = 0;
}

int *CUtilGame::getHomeEventQueue(void)
{
    return this->homeEventQueue;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20updateHomeEventQueueEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame20updateHomeEventQueueEv(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x88
    mov r1, #0
    mov r10, r0
    str r1, [sp, #0x28]
    bl _ZN9CUtilGame19resetHomeEventQueueEv
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xc]
    str r0, [sp, #0x24]
    bl _Z7GetUniti
    ldr r1, [r0, #0x84]
    str r0, [sp, #0x20]
    ldr r0, =gBall
    ldmia r1, {r2, r3}
    ldr r1, [r0, #0x18]
    ldr r0, [r0, #0x1c]
    mov r4, #1
    str r1, [sp]
    stmib sp, {r0, r4}
    ldr r1, [sp, #0x20]
    mov r0, r10
    bl _ZN9CUtilGame24updateShootChainSequenceEv
    mov r0, #8
    mov r0, r0, lsl #5
    orr r0, r0, #0x1f
    mov r2, #6
    orr r0, r0, r2, lsl #10
    mov r0, r0, lsl #0x10
    mov r2, r0, lsr #0x10
    ldr r0, =gPlayScreenCtx
    str r4, [sp]
    ldr r0, [r0]
    mov r1, r4
    mov r3, #0x14
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame17getHomeEventQueueEv
    str r0, [sp, #0x1c]
    ldr r0, [sp, #0x28]
    b L__ZN9CUtilGame20updateHomeEventQueueEv__02149684
L__ZN9CUtilGame20updateHomeEventQueueEv__02149358:
    ldr r1, [sp, #0x18]
    mov r2, #0
    mov r0, r10
    str r2, [sp, #0x14]
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r4, r0
    ldrnesh r0, [r4, #0x94]
    ldrne r1, [sp, #0x24]
    strne r0, [sp, #0x2c]
    cmpne r1, r0
    beq L__ZN9CUtilGame20updateHomeEventQueueEv__0214967C
    ldr r0, [sp, #0x20]
    bl _ZN4Unit10getTeamIdxEv
    mov r5, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    cmp r5, r0
    bne L__ZN9CUtilGame20updateHomeEventQueueEv__0214967C
    mov r0, r4
    bl _ZN4Unit6canActEv
    cmp r0, #0
    beq L__ZN9CUtilGame20updateHomeEventQueueEv__0214967C
    ldr r5, [sp, #0x14]
    b L__ZN9CUtilGame20updateHomeEventQueueEv__02149544
L__ZN9CUtilGame20updateHomeEventQueueEv__021493B8:
    mov r0, r4
    bl _ZN4Unit11getSaveDataEv
    add r0, r0, r5, lsl #1
    ldrh r6, [r0, #0x38]
    ldr r2, [sp, #0x20]
    mov r0, r10
    mov r3, r6, lsl #0x10
    mov r1, r4
    mov r3, r3, asr #0x10
    bl _ZN9CUtilGame19onMatchClockStartedEv
    cmp r0, #0
    beq L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
    ldr r0, =gLogicThink
    mov r1, r6
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r6, r0
    ldrb r0, [r6, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
    mov r0, r4
    bl _ZN4Unit12getCurrentTpEv
    mov r7, r0
    mov r0, r6
    mov r1, r4
    bl _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
    cmp r7, r0
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
    ldrb r0, [r6, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne L__ZN9CUtilGame20updateHomeEventQueueEv__021494A0
    ldr r1, [r4, #0x84]
    mov r0, r10
    ldmia r1, {r2, r3}
    mov r1, r4
    bl _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L__ZN9CUtilGame20updateHomeEventQueueEv__021494A0
    ldrb r0, [r6]
    mov r1, #0
    cmp r0, #7
    bne L__ZN9CUtilGame20updateHomeEventQueueEv__0214948C
    ldrb r0, [r6, #0x13]
    tst r0, #1
    movne r1, #1
L__ZN9CUtilGame20updateHomeEventQueueEv__0214948C:
    mov r0, #1
    cmp r1, #0
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
L__ZN9CUtilGame20updateHomeEventQueueEv__021494A0:
    ldrb r0, [r6, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne L__ZN9CUtilGame20updateHomeEventQueueEv__02149534
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xd]
    bl _Z7GetUniti
    ldr r1, [r0, #0x84]
    ldr r0, [sp, #0x20]
    ldmia r1, {r6, r11}
    ldr r0, [r0, #0x84]
    ldr r1, [r4, #0x84]
    ldr r7, [r0]
    mov r0, r4
    ldmia r1, {r8, r9}
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #1
    bne L__ZN9CUtilGame20updateHomeEventQueueEv__02149500
    cmp r9, r11
    bgt L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
    b L__ZN9CUtilGame20updateHomeEventQueueEv__02149510
L__ZN9CUtilGame20updateHomeEventQueueEv__02149500:
    cmp r0, #0
    bne L__ZN9CUtilGame20updateHomeEventQueueEv__02149510
    cmp r9, r11
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
L__ZN9CUtilGame20updateHomeEventQueueEv__02149510:
    cmp r7, r6
    bge L__ZN9CUtilGame20updateHomeEventQueueEv__02149524
    add r0, r6, #0x32000
    cmp r0, r8
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
L__ZN9CUtilGame20updateHomeEventQueueEv__02149524:
    cmp r7, r6
    subgt r0, r6, #0x32000
    cmpgt r0, r8
    bgt L__ZN9CUtilGame20updateHomeEventQueueEv__02149540
L__ZN9CUtilGame20updateHomeEventQueueEv__02149534:
    mov r0, #1
    str r0, [sp, #0x14]
    b L__ZN9CUtilGame20updateHomeEventQueueEv__0214954C
L__ZN9CUtilGame20updateHomeEventQueueEv__02149540:
    add r5, r5, #1
L__ZN9CUtilGame20updateHomeEventQueueEv__02149544:
    cmp r5, #6
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__021493B8
L__ZN9CUtilGame20updateHomeEventQueueEv__0214954C:
    ldr r0, [sp, #0x14]
    cmp r0, #0
    beq L__ZN9CUtilGame20updateHomeEventQueueEv__0214967C
    ldr r0, [r4, #0x84]
    mov r1, #0xa
    ldmia r0, {r2, r3}
    str r1, [sp]
    ldr r5, =gPlayScreenCtx
    mov r1, #1
    ldr r0, [r5]
    bl _Z26SetPlayScreenFieldOverlayCi
    cmp r0, #0
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__0214967C
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xc]
    bl _Z7GetUniti
    ldr r2, [r0, #0x84]
    ldr r0, =gBall
    ldmia r2, {r1, r7}
    ldr r2, [r0, #0x18]
    ldr r6, [r0, #0x1c]
    sub r0, r2, r1
    add r0, r0, r0, lsr #31
    ldr r4, [r4, #0x84]
    sub r1, r1, r0, asr #1
    add r3, r2, r0, asr #1
    sub r0, r6, r7
    add r0, r0, r0, lsr #31
    sub r2, r7, r0, asr #1
    add r7, r6, r0, asr #1
    ldr r6, [r4]
    ldr r4, [r4, #4]
    add r0, sp, #0x34
    str r7, [sp]
    str r6, [sp, #4]
    str r4, [sp, #8]
    str r0, [sp, #0xc]
    add r0, sp, #0x30
    str r0, [sp, #0x10]
    ldr r0, [r5]
    bl _Z21NotifyPlayScreenEventi
    mov r1, #0
    mov r4, r1
    add r3, sp, #0x38
    b L__ZN9CUtilGame20updateHomeEventQueueEv__0214961C
L__ZN9CUtilGame20updateHomeEventQueueEv__02149604:
    add r2, r3, r4, lsl #3
    ldr r2, [r2, #4]
    cmp r2, r0
    bgt L__ZN9CUtilGame20updateHomeEventQueueEv__02149628
    add r1, r1, #1
    add r4, r4, #1
L__ZN9CUtilGame20updateHomeEventQueueEv__0214961C:
    ldr r2, [sp, #0x28]
    cmp r4, r2
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__02149604
L__ZN9CUtilGame20updateHomeEventQueueEv__02149628:
    mov r5, #9
    add r4, sp, #0x38
    b L__ZN9CUtilGame20updateHomeEventQueueEv__02149654
L__ZN9CUtilGame20updateHomeEventQueueEv__02149634:
    sub r2, r5, #1
    ldr r3, [r4, r2, lsl #3]
    add r2, r4, r2, lsl #3
    str r3, [r4, r5, lsl #3]
    ldr r3, [r2, #4]
    add r2, r4, r5, lsl #3
    str r3, [r2, #4]
    sub r5, r5, #1
L__ZN9CUtilGame20updateHomeEventQueueEv__02149654:
    cmp r5, r1
    bgt L__ZN9CUtilGame20updateHomeEventQueueEv__02149634
    ldr r2, [sp, #0x28]
    add r3, sp, #0x38
    add r2, r2, #1
    str r2, [sp, #0x28]
    ldr r2, [sp, #0x2c]
    str r2, [r3, r1, lsl #3]
    add r1, r3, r1, lsl #3
    str r0, [r1, #4]
L__ZN9CUtilGame20updateHomeEventQueueEv__0214967C:
    ldr r0, [sp, #0x18]
    add r0, r0, #1
L__ZN9CUtilGame20updateHomeEventQueueEv__02149684:
    str r0, [sp, #0x18]
    ldr r0, [sp, #0x18]
    cmp r0, #0x16
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__02149358
    mov r3, #0
    add r2, sp, #0x38
    b L__ZN9CUtilGame20updateHomeEventQueueEv__021496B0
L__ZN9CUtilGame20updateHomeEventQueueEv__021496A0:
    ldr r1, [r2, r3, lsl #3]
    ldr r0, [sp, #0x1c]
    str r1, [r0, r3, lsl #2]
    add r3, r3, #1
L__ZN9CUtilGame20updateHomeEventQueueEv__021496B0:
    ldr r0, [sp, #0x28]
    cmp r3, r0
    blt L__ZN9CUtilGame20updateHomeEventQueueEv__021496A0
    mov r1, r0
    ldr r0, [sp, #0x1c]
    str r1, [r0, #0x28]
    mov r1, #0
    str r1, [r0, #0x2c]
    add sp, sp, #0x88
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::resetAwayEventQueue(void)
{
    for (int i = 0; i < 10; i++)
    {
        this->awayEventQueue[i] = -1;
    }
    this->awayEventQueueHead = 0;
    this->awayEventQueueTail = 0;
}

int *CUtilGame::getAwayEventQueue(void)
{
    return this->awayEventQueue;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20updateAwayEventQueueEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame20updateAwayEventQueueEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x84
    mov r1, #0
    mov r11, r0
    str r1, [sp, #0x24]
    bl _ZN9CUtilGame19resetAwayEventQueueEv
    mov r0, r11
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xc]
    bl _Z7GetUniti
    ldr r1, [r0, #0x84]
    str r0, [sp, #0x20]
    ldr r0, =gBall
    ldmia r1, {r2, r3}
    ldr r4, [r0, #0x18]
    ldr r1, [r0, #0x1c]
    mov r0, r11
    str r4, [sp]
    str r1, [sp, #4]
    ldr r1, [sp, #0x24]
    str r1, [sp, #8]
    ldr r1, [sp, #0x20]
    bl _ZN9CUtilGame24updateShootChainSequenceEv
    mov r0, #8
    mov r0, r0, lsl #5
    orr r0, r0, #0x1f
    mov r1, #6
    orr r0, r0, r1, lsl #10
    mov r0, r0, lsl #0x10
    mov r2, r0, lsr #0x10
    mov r0, #1
    str r0, [sp]
    ldr r0, =gPlayScreenCtx
    ldr r1, [sp, #0x24]
    ldr r0, [r0]
    mov r3, #0x14
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame17getAwayEventQueueEv
    str r0, [sp, #0x1c]
    ldr r0, [sp, #0x24]
    b L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA8
L__ZN9CUtilGame20updateAwayEventQueueEv__021497CC:
    ldr r1, [sp, #0x18]
    mov r2, #0
    mov r0, r11
    str r2, [sp, #0x14]
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r4, r0
    beq L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA0
    ldrsh r1, [r4, #0x94]
    ldr r0, [sp, #0x20]
    str r1, [sp, #0x28]
    bl _ZN4Unit10getTeamIdxEv
    mov r5, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    cmp r5, r0
    beq L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA0
    mov r0, r4
    bl _ZN4Unit6canActEv
    cmp r0, #0
    beq L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA0
    mov r0, r4
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #1
    bne L__ZN9CUtilGame20updateAwayEventQueueEv__02149840
    mov r0, r11
    mov r1, r4
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #1
    beq L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA0
L__ZN9CUtilGame20updateAwayEventQueueEv__02149840:
    mov r5, #0
    b L__ZN9CUtilGame20updateAwayEventQueueEv__02149964
L__ZN9CUtilGame20updateAwayEventQueueEv__02149848:
    mov r0, r4
    bl _ZN4Unit11getSaveDataEv
    add r0, r0, r5, lsl #1
    ldrh r6, [r0, #0x38]
    ldr r2, [sp, #0x20]
    mov r0, r11
    mov r3, r6, lsl #0x10
    mov r1, r4
    mov r3, r3, asr #0x10
    bl _ZN9CUtilGame19onMatchClockStartedEv
    cmp r0, #0
    beq L__ZN9CUtilGame20updateAwayEventQueueEv__02149960
    ldr r0, =gLogicThink
    mov r1, r6
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r7, r0
    ldrb r0, [r7, #0x13]
    tst r0, #6
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame20updateAwayEventQueueEv__02149960
    mov r0, r4
    bl _ZN4Unit12getCurrentTpEv
    mov r6, r0
    mov r0, r7
    mov r1, r4
    bl _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
    cmp r6, r0
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__02149960
    ldrb r0, [r7, #0x13]
    tst r0, #6
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne L__ZN9CUtilGame20updateAwayEventQueueEv__02149954
    mov r0, r11
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xd]
    bl _Z7GetUniti
    ldr r1, [r0, #0x84]
    ldr r0, [sp, #0x20]
    ldmia r1, {r6, r7}
    ldr r0, [r0, #0x84]
    ldr r1, [r4, #0x84]
    ldr r8, [r0]
    mov r0, r4
    ldmia r1, {r9, r10}
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #1
    bne L__ZN9CUtilGame20updateAwayEventQueueEv__02149920
    cmp r10, r7
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__02149960
    b L__ZN9CUtilGame20updateAwayEventQueueEv__02149930
L__ZN9CUtilGame20updateAwayEventQueueEv__02149920:
    cmp r0, #0
    bne L__ZN9CUtilGame20updateAwayEventQueueEv__02149930
    cmp r10, r7
    bgt L__ZN9CUtilGame20updateAwayEventQueueEv__02149960
L__ZN9CUtilGame20updateAwayEventQueueEv__02149930:
    cmp r8, r6
    bge L__ZN9CUtilGame20updateAwayEventQueueEv__02149944
    add r0, r6, #0x32000
    cmp r0, r9
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__02149960
L__ZN9CUtilGame20updateAwayEventQueueEv__02149944:
    cmp r8, r6
    subgt r0, r6, #0x32000
    cmpgt r0, r9
    bgt L__ZN9CUtilGame20updateAwayEventQueueEv__02149960
L__ZN9CUtilGame20updateAwayEventQueueEv__02149954:
    mov r0, #1
    str r0, [sp, #0x14]
    b L__ZN9CUtilGame20updateAwayEventQueueEv__0214996C
L__ZN9CUtilGame20updateAwayEventQueueEv__02149960:
    add r5, r5, #1
L__ZN9CUtilGame20updateAwayEventQueueEv__02149964:
    cmp r5, #6
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__02149848
L__ZN9CUtilGame20updateAwayEventQueueEv__0214996C:
    ldr r0, [sp, #0x14]
    cmp r0, #0
    beq L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA0
    ldr r0, [r4, #0x84]
    mov r6, #0
    ldmia r0, {r2, r3}
    mov r0, #0xa
    ldr r5, =gPlayScreenCtx
    str r0, [sp]
    ldr r0, [r5]
    mov r1, r6
    bl _Z26SetPlayScreenFieldOverlayCi
    cmp r0, #0
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA0
    mov r0, r11
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrsb r0, [r0, #0xc]
    bl _Z7GetUniti
    ldr r1, =gBall
    ldr r0, [r0, #0x84]
    ldr r8, [r4, #0x84]
    ldr r4, [r0]
    ldr r3, [r1, #0x18]
    ldr r7, [r1, #0x1c]
    sub r1, r3, r4
    add r2, r1, r1, lsr #31
    ldr r0, [r0, #4]
    sub r1, r4, r2, asr #1
    add r3, r3, r2, asr #1
    sub r2, r7, r0
    add r4, r2, r2, lsr #31
    sub r2, r0, r4, asr #1
    add r9, r7, r4, asr #1
    ldr r7, [r8]
    ldr r4, [r8, #4]
    add r0, sp, #0x30
    str r9, [sp]
    str r7, [sp, #4]
    str r4, [sp, #8]
    str r0, [sp, #0xc]
    add r0, sp, #0x2c
    str r0, [sp, #0x10]
    ldr r0, [r5]
    bl _Z21NotifyPlayScreenEventi
    mov r3, r6
    add r2, sp, #0x34
    b L__ZN9CUtilGame20updateAwayEventQueueEv__02149A40
L__ZN9CUtilGame20updateAwayEventQueueEv__02149A28:
    add r1, r2, r3, lsl #3
    ldr r1, [r1, #4]
    cmp r1, r0
    bgt L__ZN9CUtilGame20updateAwayEventQueueEv__02149A4C
    add r6, r6, #1
    add r3, r3, #1
L__ZN9CUtilGame20updateAwayEventQueueEv__02149A40:
    ldr r1, [sp, #0x24]
    cmp r3, r1
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__02149A28
L__ZN9CUtilGame20updateAwayEventQueueEv__02149A4C:
    mov r4, #9
    add r3, sp, #0x34
    b L__ZN9CUtilGame20updateAwayEventQueueEv__02149A78
L__ZN9CUtilGame20updateAwayEventQueueEv__02149A58:
    sub r1, r4, #1
    ldr r2, [r3, r1, lsl #3]
    add r1, r3, r1, lsl #3
    str r2, [r3, r4, lsl #3]
    ldr r2, [r1, #4]
    add r1, r3, r4, lsl #3
    str r2, [r1, #4]
    sub r4, r4, #1
L__ZN9CUtilGame20updateAwayEventQueueEv__02149A78:
    cmp r4, r6
    bgt L__ZN9CUtilGame20updateAwayEventQueueEv__02149A58
    ldr r1, [sp, #0x24]
    add r2, sp, #0x34
    add r1, r1, #1
    str r1, [sp, #0x24]
    ldr r1, [sp, #0x28]
    str r1, [r2, r6, lsl #3]
    add r1, r2, r6, lsl #3
    str r0, [r1, #4]
L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA0:
    ldr r0, [sp, #0x18]
    add r0, r0, #1
L__ZN9CUtilGame20updateAwayEventQueueEv__02149AA8:
    str r0, [sp, #0x18]
    ldr r0, [sp, #0x18]
    cmp r0, #0x16
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__021497CC
    mov r3, #0
    add r2, sp, #0x34
    b L__ZN9CUtilGame20updateAwayEventQueueEv__02149AD4
L__ZN9CUtilGame20updateAwayEventQueueEv__02149AC4:
    ldr r1, [r2, r3, lsl #3]
    ldr r0, [sp, #0x1c]
    str r1, [r0, r3, lsl #2]
    add r3, r3, #1
L__ZN9CUtilGame20updateAwayEventQueueEv__02149AD4:
    ldr r0, [sp, #0x24]
    cmp r3, r0
    blt L__ZN9CUtilGame20updateAwayEventQueueEv__02149AC4
    mov r1, r0
    ldr r0, [sp, #0x1c]
    str r1, [r0, #0x28]
    mov r1, #0
    str r1, [r0, #0x2c]
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::resetFieldAndDefenseTargets(void)
{
    for (int i = 0; i < 2; i++)
    {
        InvalidateFieldPos(&this->teamLastKickPos[i]);
    }
    for (int i = 0; i < 5; i++)
    {
        fx32 *pos = this->getUnitDefensePosPtr(i);
        if (pos != NULL)
        {
            InvalidateFieldPos(pos);
        }
    }
    this->clearPassTargetState();
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame15stopAndFaceBallEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame15stopAndFaceBallEP4Unit(void)
{
    stmfd sp!, {r4, r5, lr}
    sub sp, sp, #0x14
    mov r4, r1
    mov r5, r0
    mov r0, r4
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #1
    bne L__ZN9CUtilGame15stopAndFaceBallEP4Unit__02149B90
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame16stopUnitMovementEP4Unit
L__ZN9CUtilGame15stopAndFaceBallEP4Unit__02149B90:
    ldr r0, =gBall
    mov r2, #0xb
    ldmia r0, {r1, r3}
    str r1, [sp, #0xc]
    str r3, [sp, #0x10]
    add r0, sp, #0xc
    str r0, [sp]
    mov r12, #0
    str r12, [sp, #4]
    mov r0, r5
    mov r1, r4
    sub r3, r2, #0xc
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19onMatchClockStartedEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame19onMatchClockStartedEv(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x14
    ldr r0, =gUtilGame
    mov r4, r1
    ldr r0, [r0]
    mov r8, r2
    mov r7, r3
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r6, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r5, r0
    mov r0, r8
    bl _ZN4Unit10getTeamIdxEv
    cmp r5, r0
    ldreqsb r0, [r6, #0xd]
    ldrnesb r0, [r6, #0xc]
    bl _Z7GetUniti
    mov r6, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    ldr r5, =gUtilGame
    mov r1, r0
    ldr r0, [r5]
    bl _ZN9CUtilGame17isTeamFeverActiveEi
    mov r1, r4
    mov r4, #2
    str r4, [sp]
    mov r4, #0
    str r4, [sp, #4]
    str r0, [sp, #8]
    str r4, [sp, #0xc]
    str r4, [sp, #0x10]
    ldr r0, [r5]
    mov r2, r6
    mov r3, r7
    bl _ZN9CUtilGame17canUnitUseCommandEP4UnitS1_iiiiPii
    cmp r0, #1
    moveq r4, #1
    mov r0, r4
    add sp, sp, #0x14
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

void CUtilGame::setEventReplayFlag(BOOL enabled)
{
    this->eventReplayFlag = (u8)enabled;
}

u8 CUtilGame::getEventReplayFlag(void)
{
    return this->eventReplayFlag;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv(void) {}
#else
extern "C" asm void _ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    mov r10, r0
    ldr r0, [sp, #0x3c]
    mov r4, r3
    mov r9, r1
    mov r8, r2
    ldr r7, [sp, #0x38]
    bl _Z7GetUniti
    mov r6, r0
    cmp r4, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149CD0
    mov r0, r4
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149CF4
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149CD0:
    cmp r7, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149CE8
    mov r0, r7
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149CF4
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149CE8:
    add sp, sp, #0x10
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149CF4:
    cmp r4, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D0C
    mov r0, r4
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D18
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D0C:
    str r7, [r9]
    str r4, [r8]
    b L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149EAC
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D18:
    cmp r7, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D30
    mov r0, r7
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D3C
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D30:
    str r4, [r9]
    str r7, [r8]
    b L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149EAC
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D3C:
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D74
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    strne r4, [r9]
    strne r7, [r8]
    bne L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149EAC
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149D74:
    mov r0, r7
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149DAC
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    strne r7, [r9]
    strne r4, [r8]
    bne L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149EAC
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149DAC:
    mov r0, r4
    bl _ZN4Unit19getFieldActionParamEv
    mov r5, r0
    mov r0, r7
    bl _ZN4Unit19getFieldActionParamEv
    cmp r5, r0
    strgt r4, [r9]
    strgt r7, [r8]
    bgt L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149EAC
    mov r0, r7
    bl _ZN4Unit19getFieldActionParamEv
    mov r5, r0
    mov r0, r4
    bl _ZN4Unit19getFieldActionParamEv
    cmp r5, r0
    strgt r7, [r9]
    strgt r4, [r8]
    bgt L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149EAC
    mov r0, r10
    bl _ZN9CUtilGame18allocEncountRecordEv
    mov r5, r0
    mov r0, r4
    mov r1, r6
    bl _Z16AreUnitsSameTeamP4UnitS0_
    mov r11, #0
    cmp r0, #0
    str r11, [sp]
    movne r6, r4
    moveq r6, r7
    str r11, [sp, #4]
    str r11, [sp, #8]
    mov r0, r10
    mov r1, r6
    mov r2, r11
    str r11, [sp, #0xc]
    mov r3, #0xb
    moveq r7, r4
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    str r11, [sp]
    str r11, [sp, #4]
    mov r4, r0
    str r6, [sp, #8]
    mov r0, r10
    mov r1, r7
    mov r2, r11
    mov r3, #0xc
    str r11, [sp, #0xc]
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r10, r0
    mov r0, r5
    mov r1, r4
    bl _Z23SetEncountAttackerPowerPvi
    mov r0, r5
    mov r1, r10
    bl _Z23SetEncountDefenderPowerPvi
    cmp r4, r10
    strgt r6, [r9]
    strgt r7, [r8]
    movgt r0, #1
    strgtb r0, [r5, #0x15]
    strle r7, [r9]
    strle r6, [r8]
    movle r0, #2
    strleb r0, [r5, #0x15]
L__ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv__02149EAC:
    mov r0, #1
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame17onLooseBallCaughtEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame17onLooseBallCaughtEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x84
    ldr r4, =gBall
    movs r6, r3
    ldr r9, [r4, #0x4c]
    mov r5, #0
    mov r7, r0
    subne r0, r5, #1
    strne r0, [r6]
    str r2, [sp]
    mov r3, r1
    add r1, sp, #0x20
    add r2, sp, #0x1c
    mov r0, r7
    mov r11, #1
    str r9, [sp, #4]
    bl _ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv
    cmp r0, #0
    addeq sp, sp, #0x84
    moveq r0, #9
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #0
    ldrne r0, [sp, #0x20]
    ldr r1, =gBall
    ldrnesh r0, [r0, #0x94]
    strne r0, [r6]
    ldr r1, [r1, #0x30]
    mov r0, r7
    bl _ZN9CUtilGame21isBallAboveHeadHeightEl
    mov r2, #0
    str r2, [sp]
    str r2, [sp, #4]
    ldr r1, [sp, #0x1c]
    cmp r0, #0
    str r1, [sp, #8]
    str r2, [sp, #0xc]
    mov r4, #0xa
    ldr r1, [sp, #0x20]
    mov r0, r7
    mov r3, #0xd
    moveq r4, #2
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r10, r0
    mov r0, r7
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    mov r1, #1
    mov r8, r0
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    mov r0, r8
    beq L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__02149F8C
    bl _ZN13EncountRecord16getAttackerPowerEv
    b L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__02149F90
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__02149F8C:
    bl _ZN13EncountRecord16getDefenderPowerEv
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__02149F90:
    ldr r1, [sp, #0x20]
    mov r8, r0
    mov r0, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__02149FF4
    cmp r10, r8
    ble L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__02149FF4
    mov r5, #1
    str r5, [sp]
    mov r2, #0
    str r2, [sp, #4]
    ldr r1, [sp, #0x20]
    mov r0, r7
    ldrsh r1, [r1, #0x94]
    mov r3, r5
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    ldr r0, [sp, #0x20]
    bl _ZN4Unit10getTeamIdxEv
    add r2, r7, #0x2e8
    mov r1, r0, lsl #1
    ldrh r0, [r2, r1]
    add r0, r0, #1
    strh r0, [r2, r1]
    b L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A1A4
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__02149FF4:
    ldr r0, [sp, #0x20]
    mov r8, #0
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A030
    mov r0, r7
    bl _ZN9CUtilGame18isAwayClearAllowedEv
    cmp r0, #0
    bne L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A030
    cmp r6, #0
    mvnne r0, #0
    strne r0, [r6]
    add sp, sp, #0x84
    mov r0, #9
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A030:
    str r11, [sp]
    str r11, [sp, #4]
    ldr r0, [sp, #0x20]
    mov r2, r8
    ldrsh r1, [r0, #0x94]
    mov r0, r7
    mov r3, r11
    bl _ZN9CUtilGame16assignBallToUnitEiiiii
    ldr r1, [sp, #0x20]
    mov r0, r7
    bl _ZN9CUtilGame21getUnitTeamBasePosPtrEP4Unit
    ldr r1, [sp, #0x20]
    mov r6, r0
    ldrsh r0, [r1, #0x94]
    mov r1, r9
    bl _Z10IsSameTeamii
    cmp r0, #0
    beq L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A128
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    cmp r0, #0x32
    bhs L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A128
    mov r0, r6
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A128
    add r10, sp, #0x24
    ldr r0, =gBall
    mov r1, r10
    mov r2, #0x60
    bl MI_CpuCopy8
    mov r0, r7
    bl _ZN9CUtilGame14getBallZoneIdxEv
    stmia sp, {r0, r10}
    ldr r1, [sp, #0x20]
    mov r0, r7
    str r1, [sp, #8]
    mov r3, r8
    ldmia r6, {r1, r2}
    bl _ZN9CUtilGame18launchGoalKickBallEv
    ldrb r1, [sp, #0x7c]
    mov r0, r7
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A114
    ldr r0, [sp, #0x1c]
    cmp r0, #0
    beq L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A108
    stmia sp, {r8, r11}
    ldr r1, [sp, #0x1c]
    mov r0, r7
    mov r3, r11
    mov r2, #0x5a
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A108:
    add sp, sp, #0x84
    mov r0, #5
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A114:
    add r1, sp, #0x14
    mov r0, r6
    mov r2, #8
    bl MIi_CpuCopy32
    b L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A16C
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A128:
    ldr r0, =0x00000404
    add r6, sp, #0x14
    str r0, [sp]
    ldr r1, [sp, #0x20]
    add r3, sp, #0x10
    mov r0, r7
    mov r2, r6
    bl _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
    cmp r0, #0
    bne L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A16C
    mov r0, #0x6e000
    str r0, [sp]
    ldr r1, [sp, #0x20]
    mov r0, r7
    mov r2, r6
    mov r3, #1
    bl _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A16C:
    mov r0, r7
    bl _ZN9CUtilGame14getBallZoneIdxEv
    str r0, [sp]
    mov r0, #1
    str r0, [sp, #4]
    mov r0, #0
    str r0, [sp, #8]
    mov r0, #0x10
    str r0, [sp, #0xc]
    ldr r1, [sp, #0x14]
    ldr r2, [sp, #0x18]
    mov r0, r7
    mov r3, r4
    bl _ZN9CUtilGame15launchShootBallElliiiii
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A1A4:
    ldr r1, [sp, #0x1c]
    mov r0, #0
    cmp r1, #0
    beq L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A1D0
    str r0, [sp]
    mov r3, #1
    str r3, [sp, #4]
    ldr r1, [sp, #0x1c]
    mov r0, r7
    mov r2, #0x5a
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A1D0:
    ldr r1, [sp, #0x20]
    cmp r1, #0
    ldrne r0, [sp, #0x1c]
    cmpne r0, #0
    beq L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A238
    ldrsh r2, [r0, #0x94]
    ldrsh r1, [r1, #0x94]
    mov r0, r7
    mov r3, #1
    bl _ZN9CUtilGame25createForcedEncountResultEaah
    mov r0, r7
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldrb r1, [r0, #0x12]
    cmp r5, #0
    mov r4, #6
    orr r1, r1, #1
    strb r1, [r0, #0x12]
    ldrneb r1, [r0, #0x12]
    orrne r1, r1, #2
    strneb r1, [r0, #0x12]
    mov r0, r7
    mov r1, r4
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r7
    mov r1, r4
    bl _ZN9CUtilGame17setMatchEventModeEi
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A238:
    cmp r5, #0
    bne L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A25C
    mov r0, r9
    bl _Z7GetUniti
    mov r1, r0
    ldr r2, [sp, #0x20]
    ldr r3, =gBall
    mov r0, r7
    bl _ZN9CUtilGame21markOpponentBallTouchEP4UnitS1_P9BallState
L__ZN9CUtilGame17onLooseBallCaughtEP4Unit__0214A25C:
    mov r0, #0xa
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25onSpecialCommandTriggeredEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame25onSpecialCommandTriggeredEi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r6, #0
    mov r11, r1
    mov r1, r6
    mov r10, r0
    mov r9, r2
    mov r8, r3
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r0, [sp, #0x2c]
    cmp r0, #0
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A2E4
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    movs r4, r0
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A2EC
    ldrsh r1, [r4, #8]
    ldr r0, =0x000001F6
    cmp r1, r0
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A2EC
    mov r0, r10
    mov r6, #6
    mov r7, #0xe
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A2EC
    mov r0, r10
    mov r1, #2
    bl _ZN9CUtilGame18recordPkKickResultEi
    b L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A2EC
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A2E4:
    mov r6, #6
    mov r7, #0xc
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A2EC:
    cmp r6, #0
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410
    ldrsh r1, [r4, #0xa]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    movs r5, r0
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A350
    ldrb r0, [r5]
    cmp r0, #4
    cmpne r0, #8
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A328
    mov r0, r10
    mov r2, r11
    mov r1, #5
    bl _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A328:
    ldrb r0, [r5]
    add r0, r0, #0xfb
    and r0, r0, #0xff
    cmp r0, #3
    movls r0, #1
    movhi r0, #0
    cmp r0, #0
    cmpne r4, #0
    movne r6, #6
    movne r7, #2
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A350:
    cmp r6, #0
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410
    ldr r1, [r11, #0x84]
    ldrb r0, [r1, #0x1d]
    cmp r0, #7
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A39C
    ldrb r0, [r1, #0x1a]
    cmp r0, #7
    cmpne r0, #3
    moveq r6, #6
    moveq r7, #3
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410
    cmp r0, #1
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A390
    cmp r0, #5
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A390:
    mov r6, #6
    mov r7, #4
    b L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A39C:
    ldrb r0, [sp, #0x28]
    cmp r0, #0
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A3E0
    cmp r9, #0x1d
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A3B8
    cmp r9, #0x20
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A3E0
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A3B8:
    cmp r8, #7
    cmpne r8, #3
    moveq r6, #6
    moveq r7, #3
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410
    cmp r8, #1
    beq L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A3DC
    cmp r8, #5
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A3DC:
    b L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A390
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A3E0:
    ldrb r0, [sp, #0x28]
    cmp r0, #0
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A408
    mov r0, r10
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A408
    cmp r4, #0
    movne r0, #0x1e
    strneh r0, [r4, #0xa]
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A408:
    mov r6, #6
    mov r7, #2
L__ZN9CUtilGame25onSpecialCommandTriggeredEi__0214A410:
    cmp r6, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19notifyBallKickEventEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame19notifyBallKickEventEi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r10, r0
    mov r9, r1
    mov r8, r2
    mov r11, r3
    mov r4, #0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #8
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    ldr r6, =gBall
    mov r7, r0
    mov r0, r10
    strb r8, [r6, #0x58]
    bl _ZN9CUtilGame16allocShootRecordEv
    mov r5, r0
    ldrsh r1, [r9, #0x94]
    strb r4, [r5, #0xf]
    mov r0, r10
    strb r1, [r5, #0xc]
    mov r1, r7
    bl _ZN9CUtilGame17isTeamFeverActiveEi
    cmp r0, #0
    ldrneb r0, [r5, #0xf]
    orrne r0, r0, #8
    strneb r0, [r5, #0xf]
    mov r0, r9
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    cmp r0, #0
    ldrnesh r0, [r0, #0x94]
    strneb r0, [r5, #0xd]
    cmp r11, r7
    strh r4, [r5, #0xa]
    mov r11, #1
    bne L__ZN9CUtilGame19notifyBallKickEventEi__0214A504
    ldr r0, =gLogicThink
    mov r1, r7
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    ldrb r1, [r0, #0xb]
    add r1, r1, #1
    strb r1, [r0, #0xb]
L__ZN9CUtilGame19notifyBallKickEventEi__0214A504:
    cmp r8, #0x11
    bne L__ZN9CUtilGame19notifyBallKickEventEi__0214A580
    ldr r0, =gFieldEnvData
    ldr r1, [r6, #4]
    ldr r0, [r0, #0xd8]
    cmp r1, r0
    mov r0, r10
    ble L__ZN9CUtilGame19notifyBallKickEventEi__0214A52C
    mov r1, #1
    b L__ZN9CUtilGame19notifyBallKickEventEi__0214A530
L__ZN9CUtilGame19notifyBallKickEventEi__0214A52C:
    mov r1, #0
L__ZN9CUtilGame19notifyBallKickEventEi__0214A530:
    bl _ZN9CUtilGame18getTeamOnPitchSideEi
    mov r2, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23checkShootGoalCollisionEP9BallStatei
    mov r0, r10
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r10
    mov r1, #0xa
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r0, r6
    mov r1, #2
    bl _ZN9BallState12setNoArcFlagEh
    ldr r0, =0x000001F5
    str r4, [r6, #8]
    str r4, [r6, #0x30]
    str r4, [r6, #0x3c]
    strh r0, [r5, #8]
    b L__ZN9CUtilGame19notifyBallKickEventEi__0214A610
L__ZN9CUtilGame19notifyBallKickEventEi__0214A580:
    cmp r8, #0x12
    bne L__ZN9CUtilGame19notifyBallKickEventEi__0214A610
    mov r0, r10
    mov r1, #6
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r0, r10
    mov r1, #0xb
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r0, #2
    strb r0, [r6, #0x5c]
    mov r0, #0x14
    strh r0, [r5, #8]
    ldrb r0, [r6, #0x5b]
    tst r0, #0x80
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    ldrneb r1, [r5, #0xf]
    movne r0, #0x16
    orrne r1, r1, #1
    strneb r1, [r5, #0xf]
    strneh r0, [r5, #8]
    ldrb r0, [r5, #0xf]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame19notifyBallKickEventEi__0214A610
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    cmp r0, #0x32
    ldrlob r1, [r5, #0xf]
    movlo r0, #0x17
    orrlo r1, r1, #2
    strlob r1, [r5, #0xf]
    strloh r0, [r5, #8]
L__ZN9CUtilGame19notifyBallKickEventEi__0214A610:
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    bl _ZN11ShootRecord17isSpecialShoot502Ev
    cmp r0, #0
    bne L__ZN9CUtilGame19notifyBallKickEventEi__0214A6E0
    ldr r5, =gPlayScreenCtx
    mov r1, r11
    ldr r0, [r5]
    bl _Z26SetPlayScreenFieldOverlayBi
    ldr r0, [r6, #0x18]
    ldr r1, [r9, #0x84]
    str r0, [sp]
    ldr r2, [r6, #0x1c]
    mov r0, r10
    str r2, [sp, #4]
    ldmia r1, {r2, r3}
    mov r1, r9
    bl _ZN9CUtilGame16onShootGoalEventEP4Unit
    cmp r0, #0
    str r11, [sp]
    beq L__ZN9CUtilGame19notifyBallKickEventEi__0214A6A4
    ldr r6, =0x0000191F
    mov r4, #0x14
    ldr r0, [r5]
    mov r2, r6
    mov r3, r4
    mov r1, #0
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    str r11, [sp]
    ldr r0, [r5]
    mov r1, r11
    mov r2, r6
    mov r3, r4
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, [r5]
    strb r11, [r0, #0x3a5]
    b L__ZN9CUtilGame19notifyBallKickEventEi__0214A6E0
L__ZN9CUtilGame19notifyBallKickEventEi__0214A6A4:
    ldr r7, =0x00005044
    mov r6, #0x14
    ldr r0, [r5]
    mov r1, r4
    mov r2, r7
    mov r3, r6
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    str r11, [sp]
    ldr r0, [r5]
    mov r1, r11
    mov r2, r7
    mov r3, r6
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, [r5]
    strb r4, [r0, #0x3a5]
L__ZN9CUtilGame19notifyBallKickEventEi__0214A6E0:
    mov r0, #1
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

BOOL CUtilGame::startShootCutsceneState(void)
{
    this->setMatchPlayState(6);
    this->setMatchEventMode(8);
    return TRUE;
}

BOOL CUtilGame::syncUnitPrevPos(Unit *unit)
{
    if (unit == NULL)
    {
        return FALSE;
    }
    fx32 *pos = *(fx32 **)((u8 *)unit + 0x84);
    fx32 *prevPos = *(fx32 **)((u8 *)unit + 0x88);
    prevPos[0] = pos[0];
    prevPos[1] = pos[1];
    return TRUE;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20updateMatchFrameMainEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame20updateMatchFrameMainEv(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r6, r0
    mov r5, r1
    mov r4, #0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    beq L__ZN9CUtilGame20updateMatchFrameMainEv__0214A780
    mov r0, r6
    bl _ZN9CUtilGame15stepEventReplayEv
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A780:
    ldrb r0, [r6, #0x328]
    cmp r0, #0
    bne L__ZN9CUtilGame20updateMatchFrameMainEv__0214A808
    mov r0, r6
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    ldreq r0, [r6, #0x1e4]
    cmpeq r0, #0
    bne L__ZN9CUtilGame20updateMatchFrameMainEv__0214A808
    ldr r0, =gBall
    ldrb r0, [r0, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, r4
    cmp r0, #0
    bne L__ZN9CUtilGame20updateMatchFrameMainEv__0214A808
    cmp r5, #0
    beq L__ZN9CUtilGame20updateMatchFrameMainEv__0214A808
    mov r0, r6
    mov r1, #0xd
    bl _ZN9CUtilGame17setMatchPlayStateEh
    mov r2, #0xa
    sub r1, r2, #0xb
    mov r3, #5
    mov r0, r6
    str r3, [r6, #0x1c0]
    str r2, [r6, #0x1bc]
    str r1, [r6, #0x1e4]
    bl _ZN9CUtilGame23resetSetPieceTimerStateEv
    ldr r0, =gUtilGame
    mov r1, #2
    ldr r0, [r0]
    bl _ZN9CUtilGame17setMatchHudActiveEi
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A808:
    ldrb r0, [r6, #0x330]
    strb r4, [r6, #0x1a0]
    cmp r0, #0
    beq L__ZN9CUtilGame20updateMatchFrameMainEv__0214A854
    ldr r0, =gGameData
    strb r4, [r6, #0x330]
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq L__ZN9CUtilGame20updateMatchFrameMainEv__0214A83C
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq L__ZN9CUtilGame20updateMatchFrameMainEv__0214A844
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A83C:
    mov r0, #1
    str r0, [r6, #0x1e8]
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A844:
    mov r0, r6
    mov r1, #1
    mov r2, #0
    bl _ZN9CUtilGame16updateFieldUnitsEii
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A854:
    mov r0, r6
    bl _ZN9CUtilGame20updateMatchEventTickEv
    mov r0, r6
    bl _ZN9CUtilGame21rebuildThinkUnitTableEv
    mov r0, r6
    bl _ZN9CUtilGame20updateMatchStateStepEv
    mov r0, r6
    bl _ZN9CUtilGame23refreshMatchDistanceMapEv
    mov r0, r6
    bl _ZN9CUtilGame22updateBattleTransitionEv
    mov r0, r6
    bl _ZN9CUtilGame26updateUnitDistanceRankingsEv
    mov r0, r6
    bl _ZN9CUtilGame23updateOpenPlayUnitThinkEv
    mov r0, r6
    bl _ZN9CUtilGame14updateBallMainEv
    mov r0, r6
    bl _ZN9CUtilGame29checkBallOrEncountInteractionEv
    mov r0, r6
    bl _ZN9CUtilGame25assignTeamDefenseMarkingsEv
    mov r0, r6
    bl _ZN9CUtilGame20updateMatchThinkTickEv
    mov r0, r6
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    bne L__ZN9CUtilGame20updateMatchFrameMainEv__0214A8CC
    mov r0, r6
    bl _ZN9CUtilGame21isMatchStoppedOrEventEv
    cmp r0, #0
    bne L__ZN9CUtilGame20updateMatchFrameMainEv__0214A970
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A8CC:
    add r5, r6, #0x100
    ldrsb r0, [r5, #0xa7]
    mvn r7, #0
    cmp r0, r7
    beq L__ZN9CUtilGame20updateMatchFrameMainEv__0214A8FC
    bl _Z7GetUniti
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame18canUnitControlBallEP4Unit
    strb r7, [r6, #0x1a7]
    str r4, [r6, #0x1ac]
    b L__ZN9CUtilGame20updateMatchFrameMainEv__0214A970
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A8FC:
    mov r7, #0
    b L__ZN9CUtilGame20updateMatchFrameMainEv__0214A934
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A904:
    ldrsb r0, [r5, #0xa6]
    bl _Z7GetUniti
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame18canUnitControlBallEP4Unit
    mov r4, r0
    mov r0, r6
    bl _ZN9CUtilGame20updateBallHolderStepEv
    strb r0, [r6, #0x1a6]
    cmp r4, #0
    bne L__ZN9CUtilGame20updateMatchFrameMainEv__0214A93C
    add r7, r7, #1
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A934:
    cmp r7, #0x16
    blt L__ZN9CUtilGame20updateMatchFrameMainEv__0214A904
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A93C:
    ldr r0, [r6, #0x1ac]
    add r0, r0, #1
    cmp r0, #0xa
    str r0, [r6, #0x1ac]
    ldrgt r0, =gBall
    mvngt r1, #0
    ldrgt r2, [r0, #0x48]
    cmpgt r2, r1
    ble L__ZN9CUtilGame20updateMatchFrameMainEv__0214A970
    add r0, r6, #0x100
    ldrsb r0, [r0, #0xa7]
    cmp r0, r1
    streqb r2, [r6, #0x1a7]
L__ZN9CUtilGame20updateMatchFrameMainEv__0214A970:
    mov r0, #1
    strb r0, [r6, #0x329]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt(void) {}
#else
extern "C" asm void _ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xc
    str r0, [sp, #4]
    mov r0, #0
    str r0, [sp, #8]
L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214A9A0:
    ldr r0, [sp, #8]
    bl _Z7GetUniti
    movs r4, r0
    beq L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA9C
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    ldrne r5, [r4, #0x84]
    cmpne r5, #0
    ldrne r0, [r4, #0x88]
    cmpne r0, #0
    beq L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA9C
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA9C
    ldr r0, [r4, #0x88]
    ldmia r5, {r6, r7}
    ldr r10, [r0, #0x14]
    ldmia r0, {r8, r9}
    cmp r10, #0
    beq L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA9C
    cmp r6, r8
    bne L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA00
    cmp r7, r9
    beq L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA9C
L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA00:
    sub r0, r9, r7
    sub r1, r8, r6
    bl FX_Atan2Idx
    mov r0, r0, asr #4
    mov r11, r0, lsl #1
    ldr r0, [sp, #4]
    mov r1, r6
    mov r2, r7
    mov r3, r8
    str r9, [sp]
    bl _ZN9CUtilGame18calcExactCoordDistEllll
    ldr r2, =FX_SinCosTable_
    mov r1, r11, lsl #1
    add r2, r2, r11, lsl #1
    ldrsh r3, [r2, #2]
    ldr r2, =FX_SinCosTable_
    ldrsh r1, [r2, r1]
    smull r3, r2, r10, r3
    adds r3, r3, #0x800
    adc r2, r2, #0
    mov r3, r3, lsr #0xc
    orr r3, r3, r2, lsl #20
    add r2, r6, r3
    str r2, [r5]
    smull r2, r1, r10, r1
    adds r2, r2, #0x800
    adc r1, r1, #0
    cmp r10, r0
    mov r0, r2, lsr #0xc
    orr r0, r0, r1, lsl #20
    add r0, r7, r0
    str r0, [r5, #4]
    stmgeia r5, {r8, r9}
    bge L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA9C
    ldr r1, [r4, #0x88]
    ldr r0, [r1, #0x18]
    add r0, r10, r0
    cmp r0, #0
    strgt r0, [r1, #0x14]
L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214AA9C:
    ldr r0, [sp, #8]
    add r0, r0, #1
    str r0, [sp, #8]
    cmp r0, #0x20
    blt L__ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt__0214A9A0
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph(void) {}
#else
extern "C" asm void _ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r4, r3
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph__0214AAFC
    ldr r12, [sp, #0x18]
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r4
    str r12, [sp]
    bl _ZN9CUtilGame25calcKeeperFormationTargetEP4UnitP8FieldPosS2_Ph
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph__0214AAFC:
    mov r0, r7
    mov r1, r6
    bl _ZN9CUtilGame15isAttackingUnitEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph__0214AB30
    ldr r12, [sp, #0x18]
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r4
    str r12, [sp]
    bl _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph__0214AB30:
    ldr r12, [sp, #0x18]
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r4
    str r12, [sp]
    bl _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2_(void) {}
#else
extern "C" asm void _ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2_(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x14
    mov r9, r1
    mov r10, r0
    mov r8, r2
    mov r0, r9
    mov r7, r3
    ldr r6, [sp, #0x38]
    bl _Z16GetUnitPitchSideP4Unit
    mov r5, r0
    ldr r0, [r8, #0x48]
    cmp r0, #0
    blt L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AB94
    ldrsh r1, [r9, #0x94]
    bl _Z10IsSameTeamii
    cmp r0, #0
    beq L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214ABA0
L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AB94:
    add sp, sp, #0x14
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214ABA0:
    ldr r0, [r8, #0x48]
    bl _Z7GetUniti
    movs r4, r0
    addeq sp, sp, #0x14
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r11, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    str r0, [sp, #8]
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame20getTeamShootLineFarYEi
    mov r1, r11
    mov r11, #0
    str r11, [sp]
    ldrsh r12, [r4, #0x94]
    mov r3, r0
    ldr r2, [sp, #8]
    mov r0, r10
    str r12, [sp, #4]
    bl _ZN9CUtilGame20updateMatchHudStateCEv
    cmp r0, #0
    ble L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AC24
    add sp, sp, #0x14
    cmp r6, #0
    strneb r11, [r6]
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AC24:
    mov r0, r10
    mov r1, r5
    mov r2, r8
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AC64
    ldr r1, [r8]
    ldr r0, [r8, #4]
    str r1, [r7]
    str r0, [r7, #4]
    cmp r6, #0
    movne r0, #1
    strneb r0, [r6]
    add sp, sp, #0x14
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AC64:
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame20getTeamShootLineFarYEi
    mov r2, r0
    mov r0, r10
    ldr r1, [r4, #0x84]
    mov r3, r5
    ldr r1, [r1, #4]
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AD24
    mov r0, r5
    bl _Z17GetTeamGoalBoundsi
    mov r8, r0
    mov r0, r5
    bl _Z15GetGoalAreaRecti
    mov r0, r5
    bl _Z14GetPenaltyAreai
    mov r1, r5
    mov r5, r0
    ldr r3, [r8]
    ldr r2, [r8, #8]
    mov r0, r10
    sub r2, r2, r3
    add r2, r3, r2, asr #1
    str r2, [sp, #0xc]
    mov r2, #0x8000
    bl _ZN9CUtilGame12getGoalLineYEil
    str r0, [sp, #0x10]
    mov r1, #0x19
    str r1, [sp]
    ldr r3, [r4, #0x84]
    mov r0, r10
    mov r1, r7
    add r2, sp, #0xc
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    mov r2, r5
    mov r0, r7
    add r1, r7, #4
    mov r3, #0x4000
    bl _Z21ClampAngleToHalfRanget
    cmp r6, #0
    add sp, sp, #0x14
    strneb r11, [r6]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2___0214AD24:
    mov r0, r11
    add sp, sp, #0x14
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25calcKeeperFormationTargetEP4UnitP8FieldPosS2_Ph(void) {}
#else
extern "C" asm void _ZN9CUtilGame25calcKeeperFormationTargetEP4UnitP8FieldPosS2_Ph(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    ldr r8, [sp, #0x18]
    mov r7, r0
    cmp r8, #0
    movne r0, #0
    strneb r0, [r8]
    mov r6, r1
    mov r5, r2
    mov r0, r6
    mov r4, r3
    ldr r8, =gBall
    bl _Z16GetUnitPitchSideP4Unit
    ldr r1, [r5]
    ldr r0, [r5, #4]
    str r1, [r4]
    str r0, [r4, #4]
    ldmia r8, {r0, r1}
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r7
    mov r1, r6
    mov r2, r8
    mov r3, r4
    bl _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos(void) {}
#else
extern "C" asm void _ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r4, =gBall
    mov r9, r0
    ldr r0, [r4, #0x48]
    mov r10, r2
    mov r11, r3
    mov r8, r1
    bl _Z7GetUniti
    mov r4, r0
    subs r5, r10, r11
    mov r0, r8
    rsbmi r5, r5, #0
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame18getTeamTacticsModeEi
    mov r6, #1
    cmp r0, #2
    movne r6, #0
    cmp r0, #1
    mov r7, #1
    mov r0, r8
    movne r7, #0
    bl _Z16GetUnitPitchSideP4Unit
    mov r3, r0
    mov r0, r9
    mov r1, r10
    mov r2, r11
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    mov r0, r8
    beq L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEDC
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    beq L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFF4
    ldr r0, =gLogicThink
    mov r1, r8
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEAC
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE5C:
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEAC
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEAC
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE90
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE88
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE80
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE98
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE9C
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEA4
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEA8
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE80:
    mov r5, r5, asr #1
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEB0
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE88:
    mov r5, r5, asr #2
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEB0
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE90:
    mov r5, r5, asr #4
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEB0
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE98:
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE90
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE9C:
    mov r5, r5, asr #3
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEB0
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEA4:
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE88
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEA8:
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AE80
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEAC:
    mov r5, #0
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEB0:
    cmp r6, #0
    movne r0, r5, asr #2
    addne r5, r0, r0, lsl #1
    mov r0, r8
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r0, r9
    mov r2, r5
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    mov r5, r0
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFF4
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AEDC:
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    beq L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFF4
    cmp r4, #0
    beq L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF24
    mov r0, r9
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF24
    mov r0, r8
    mov r1, r4
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    movne r6, #1
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF24:
    ldr r0, =gLogicThink
    mov r1, r8
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD4
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF3C:
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD4
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD4
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF84
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF70
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF60
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF88
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF9C
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFAC
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFB4
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF60:
    cmp r7, #0
    movne r5, #0
    moveq r5, r5, asr #3
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD8
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF70:
    cmp r6, #0
    movne r0, r5, asr #3
    addne r5, r0, r0, lsl #1
    moveq r5, r5, asr #2
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD8
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF84:
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF88
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF88:
    mov r0, r5, asr #3
    cmp r6, #0
    addne r5, r0, r0, lsl #2
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF94:
    addeq r5, r0, r0, lsl #1
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD8
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF9C:
    mov r0, r5, asr #3
    cmp r6, #0
    movne r5, r0, lsl #2
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AF94
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFAC:
    mov r5, r5, asr #3
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD8
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFB4:
    cmp r7, #0
    movne r5, r5, asr #3
    bne L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD8
    mov r0, r5, asr #3
    cmp r6, #0
    addne r5, r0, r0, lsl #1
    moveq r5, r0, lsl #1
    b L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD8
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD4:
    mov r5, #0
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFD8:
    mov r0, r8
    bl _Z16GetUnitPitchSideP4Unit
    mov r1, r0
    mov r0, r9
    mov r2, r5
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    rsb r5, r0, #0
L__ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos__0214AFF4:
    mov r0, r5
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph(void) {}
#else
extern "C" asm void _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    ldr r5, [sp, #0x40]
    mov r10, r0
    mov r9, r1
    mov r7, r3
    mov r0, #0
    cmp r5, #0
    strneb r0, [r5]
    cmp r9, #0
    cmpne r7, #0
    ldr r4, =gBall
    mov r8, r2
    addeq sp, sp, #0x18
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r8, #0
    ldreq r8, [r9, #0x84]
    cmp r8, #0
    beq L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B064
    mov r0, r8
    mov r1, r7
    mov r2, #8
    bl MI_CpuCopy8
L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B064:
    mov r0, r9
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    mov r6, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B17C
    ldr r1, [r4, #0x48]
    cmn r1, #1
    ble L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B17C
    ldrsh r0, [r9, #0x94]
    cmp r1, r0
    beq L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B17C
    mov r0, r10
    mov r1, r4
    mov r2, r8
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r5, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B0D8
    cmp r6, #0
    bne L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B17C
L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B0D8:
    cmp r5, #0x96000
    ble L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B17C
    mov r0, r10
    mov r1, r4
    mov r2, r9
    mov r3, #0xe0000
    str r5, [sp]
    bl _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll
    cmp r0, #0
    bne L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B17C
    mov r1, r4
    mov r0, r8
    mov r4, #0x20000
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    ldr r2, =FX_SinCosTable_
    mov r1, r1, lsl #1
    mov r0, r0, lsl #1
    ldrsh r1, [r2, r1]
    ldrsh r0, [r2, r0]
    add sp, sp, #0x18
    smull r1, r2, r4, r1
    adds r5, r1, #0x800
    smull r1, r0, r4, r0
    adc r3, r2, #0
    adds r2, r1, #0x800
    mov r4, r5, lsr #0xc
    ldr r1, [r8]
    orr r4, r4, r3, lsl #20
    add r1, r1, r4
    str r1, [r7]
    adc r1, r0, #0
    mov r2, r2, lsr #0xc
    ldr r0, [r8, #4]
    orr r2, r2, r1, lsl #20
    add r0, r0, r2
    str r0, [r7, #4]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B17C:
    mov r11, #0
    mov r0, r10
    mov r1, r9
    mov r3, r11
    sub r2, r11, #0x20000
    str r11, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii
    mov r5, r0
    mov r0, r10
    bl _ZN9CUtilGame15isTacticsActiveEv
    cmp r0, #0
    moveq r11, #1
    add r2, sp, #0x10
    mov r0, r10
    mov r1, r9
    mov r3, r11
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    ldr r3, [sp, #0x10]
    ldr r2, [sp, #0x14]
    mov r0, r10
    mov r1, r4
    str r3, [sp, #8]
    str r2, [sp, #0xc]
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    ldrne r3, [r4, #0x1c]
    ldr r2, [sp, #0x14]
    ldreq r3, [r4, #4]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos
    ldr r2, [sp, #0x14]
    mov r1, r9
    add r2, r2, r0
    mov r0, r10
    str r2, [sp, #0x14]
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B2B4
    cmp r6, #0
    mov r1, #0
    beq L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B2B4
    ldr r0, =gFieldEnvData
    ldr r2, [r4]
    ldr r0, [r0, #0xd4]
    sub r2, r2, r0
    mov r0, #0x800
    umull r4, r3, r2, r0
    mla r3, r2, r1, r3
    mov r2, r2, asr #0x1f
    mla r3, r2, r0, r3
    adds r4, r4, #0x800
    adc r1, r3, r1
    mov r2, r4, lsr #0xc
    orr r2, r2, r1, lsl #20
    ldr r0, [sp, #0x10]
    ldr r1, =gFieldBounds
    add r3, r0, r2
    add r0, sp, #0x10
    mov r2, #0x8000
    str r3, [sp, #0x10]
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    mov r3, r0
    ldr r1, [sp, #0x14]
    mov r0, r10
    mov r2, r5
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    ldr r1, [sp, #0x10]
    streq r5, [sp, #0x14]
    str r1, [r7]
    ldr r1, [sp, #0x14]
    add sp, sp, #0x18
    mov r0, #1
    str r1, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B2B4:
    add r5, sp, #0x10
    mov r0, r10
    mov r1, r5
    mov r2, r8
    mov r4, #0
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, #0x40000
    ble L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B348
    mov r0, r8
    mov r1, r5
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    ldr r2, =FX_SinCosTable_
    mov r1, r1, lsl #1
    mov r0, r0, lsl #1
    ldrsh r1, [r2, r1]
    mov r3, #0x20000
    ldrsh r0, [r2, r0]
    smull r1, r2, r3, r1
    adds r5, r1, #0x800
    smull r1, r0, r3, r0
    adc r3, r2, r4
    adds r2, r1, #0x800
    mov r5, r5, lsr #0xc
    ldr r1, [sp, #0x10]
    orr r5, r5, r3, lsl #20
    add r1, r1, r5
    str r1, [r7]
    adc r1, r0, r4
    mov r2, r2, lsr #0xc
    ldr r0, [sp, #0x14]
    orr r2, r2, r1, lsl #20
    add r0, r0, r2
    str r0, [r7, #4]
    b L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B380
L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B348:
    ldr r4, =0x000C0008
    mov r0, r10
    str r4, [sp]
    mov r4, #0x38000
    mov r1, r9
    mov r2, r7
    mov r3, r8
    str r4, [sp, #4]
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
    cmp r0, #0
    ldreq r0, [sp, #0x10]
    streq r0, [r7]
    ldreq r0, [sp, #0x14]
    streq r0, [r7, #4]
L__ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph__0214B380:
    mov r0, r7
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    moveq r0, #1
    movne r0, #0
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos(void) {}
#else
extern "C" asm void _ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r4, r1
    mov r9, r0
    mov r0, r4
    mov r8, r2
    mov r10, r3
    bl _Z16GetUnitPitchSideP4Unit
    mov r11, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame18getTeamTacticsModeEi
    mov r5, #1
    cmp r0, #1
    movne r5, #0
    cmp r0, #2
    mov r6, #1
    ldr r0, =gLogicThink
    mov r1, r4
    movne r6, #0
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    mov r4, r0
    subs r7, r10, r8
    mov r0, r9
    mov r1, r10
    mov r2, r8
    mov r3, r11
    rsbmi r7, r7, #0
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    beq L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4E8
    cmp r4, #8
    addls pc, pc, r4, lsl #2
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4C8
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B43C:
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4C8
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4C8
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B460
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B468
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B478
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B480
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B490
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4A0
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4B4
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B460:
    mov r2, r7, asr #1
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4CC
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B468:
    cmp r6, #0
    movne r2, r7, asr #3
    moveq r2, r7, asr #4
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4CC
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B478:
    mov r2, r7, asr #5
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4CC
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B480:
    mov r1, r7, asr #3
    mov r0, #6
    mul r2, r1, r0
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4CC
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B490:
    cmp r6, #0
    movne r2, r7, asr #2
    moveq r0, r7, asr #3
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4C0
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4A0:
    cmp r5, #0
    movne r2, r7, asr #3
    moveq r0, r7, asr #3
    moveq r2, r0, lsl #1
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4CC
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4B4:
    mov r0, r7, asr #3
    cmp r5, #0
    movne r2, r0, lsl #1
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4C0:
    addeq r2, r0, r0, lsl #1
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4CC
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4C8:
    mov r2, #0
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4CC:
    cmp r5, #0
    movne r2, r2, asr #1
    mov r0, r9
    mov r1, r11
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    rsb r0, r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4E8:
    cmp r4, #8
    addls pc, pc, r4, lsl #2
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B554
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B4F4:
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B554
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B554
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B518
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B520
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B524
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B52C
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B530
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B534
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B544
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B518:
    mov r2, r7, asr #5
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B558
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B520:
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B534
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B524:
    mov r2, r7, asr #2
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B558
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B52C:
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B534
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B530:
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B534
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B534:
    cmp r5, #0
    movne r2, r7, asr #3
    moveq r2, r7, asr #4
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B558
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B544:
    cmp r5, #0
    movne r2, r7, asr #1
    moveq r2, r7, asr #2
    b L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B558
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B554:
    mov r2, #0
L__ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos__0214B558:
    cmp r6, #0
    movne r2, r2, asr #1
    mov r0, r9
    mov r1, r11
    bl _ZN9CUtilGame22getSignedForwardOffsetEil
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph(void) {}
#else
extern "C" asm void _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x30
    mov r6, r3
    movs r8, r1
    ldr r5, [sp, #0x58]
    cmpne r6, #0
    mov r9, r0
    mov r7, r2
    addeq sp, sp, #0x30
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r1, #0x23000
    mov r0, r8
    str r1, [sp, #0x14]
    mov r4, #0
    bl _ZN4Unit11getSaveDataEv
    ldrb r3, [r0, #0x63]
    mov r0, #0xf000
    ldr r1, =0x51EB851F
    mul r2, r3, r0
    smull r0, r3, r1, r2
    mov r0, r2, lsr #0x1f
    add r3, r0, r3, asr #5
    ldr r1, [sp, #0x14]
    mov r0, r9
    add r2, r1, r3
    mov r1, r8
    str r2, [sp, #0x14]
    bl _ZN9CUtilGame16isUnitMidfielderEP4Unit
    cmp r0, #0
    ldrne r0, [sp, #0x14]
    ldr r10, =gBall
    movne r0, r0, lsl #1
    strne r0, [sp, #0x14]
    mov r0, r9
    mov r1, r10
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    ldrne r11, [r10, #0x1c]
    mov r0, r9
    ldreq r11, [r10, #4]
    bl _ZN9CUtilGame15isTacticsActiveEv
    add r10, sp, #0x28
    cmp r0, #0
    mov r3, #1
    movne r3, #0
    mov r0, r9
    mov r1, r8
    mov r2, r10
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    mov r0, r9
    mov r1, r7
    mov r2, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    str r0, [sp, #0x10]
    ldr r0, =gBall
    mvn r10, #0
    ldr r0, [r0, #0x48]
    cmp r0, r10
    bgt L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B6E8
    mov r0, r8
    bl _Z14GetUnitTeamIdxP4Unit
    str r10, [sp]
    str r0, [sp, #4]
    mov r1, #0
    add r0, sp, #0x14
    str r1, [sp, #8]
    str r0, [sp, #0xc]
    ldr r0, =gBall
    mov r3, #0x10
    ldmia r0, {r1, r2}
    mov r0, r9
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
    add r2, sp, #0x10
    mov r10, r0
    str r2, [sp]
    mov r0, #1
    str r0, [sp, #4]
    ldr r1, =gBall
    mov r0, r9
    mov r2, r8
    add r3, sp, #0x20
    bl _ZN9CUtilGame22updateUnitActionMotionEP4Unit
    ldr r0, [sp, #0x10]
    cmp r0, #0x28000
    blt L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B6E4
    cmp r10, #0
    beq L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B6E8
    ldrsh r1, [r10, #0x94]
    ldrsh r0, [r8, #0x94]
    cmp r1, r0
    bne L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B6E8
L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B6E4:
    mov r4, #1
L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B6E8:
    cmp r4, #0
    mov r4, #1
    beq L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B728
    ldr r10, =gBall
    mov r0, r9
    mov r1, r10
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    ldrne r10, =gBallTargetPos
    cmp r5, #0
    ldr r1, [r10]
    ldr r0, [r10, #4]
    str r1, [sp, #0x18]
    str r0, [sp, #0x1c]
    strneb r4, [r5]
    b L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B7AC
L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B728:
    ldr r2, [sp, #0x2c]
    ldr r4, [sp, #0x28]
    mov r0, r9
    mov r1, r8
    mov r3, r11
    str r2, [sp, #0x1c]
    str r4, [sp, #0x18]
    bl _ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos
    ldr r1, [sp, #0x1c]
    mov r4, #0x40000
    add r2, r1, r0
    add r10, sp, #0x18
    str r2, [sp, #0x1c]
    mov r2, #0xd000
    str r2, [sp]
    mov r0, r9
    mov r1, r10
    mov r2, r8
    mov r3, r4
    bl _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll
    cmp r0, #0
    beq L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B7A0
    mov r0, r9
    mov r1, r8
    mov r2, r10
    mov r3, r10
    str r4, [sp]
    mov r4, #0x10000
    str r4, [sp, #4]
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B7A0:
    mov r0, #0
    cmp r5, #0
    strneb r0, [r5]
L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B7AC:
    mov r0, r9
    mov r1, #5
    mov r4, #0
    bl _ZN9CUtilGame16getFieldAreaRectEi
    add r5, sp, #0x18
    mov r2, r0
    mov r0, r5
    mov r1, r7
    bl _Z21ClampPosToFieldRectExP8FieldPosPK9FieldRecti
    cmp r0, #0
    beq L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B7F8
    mov r0, r8
    bl _Z16GetUnitPitchSideP4Unit
    mov r3, r0
    mov r0, r9
    mov r1, r5
    mov r2, r7
    str r4, [sp]
    bl _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi
L__ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph__0214B7F8:
    ldr r1, [sp, #0x18]
    mov r0, #1
    str r1, [r6]
    ldr r1, [sp, #0x1c]
    str r1, [r6, #4]
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2_(void) {}
#else
extern "C" asm void _ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2_(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r9, r1
    ldr r1, [r9, #0x84]
    mov r10, r0
    mov r0, r9
    mov r8, r2
    ldmia r1, {r4, r5}
    bl _Z20GetOpponentPitchSideP4Unit
    mov r6, r0
    mov r2, #0x5000
    mov r0, r10
    mov r1, r6
    rsb r2, r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    str r0, [sp, #8]
    mov r0, r6
    bl _Z17GetTeamGoalBoundsi
    mov r7, r0
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    bne L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214B8AC
    mov r4, #0x10000
    str r4, [sp]
    mov r4, #0x1e000
    ldr r3, [r9, #0x84]
    mov r0, r10
    mov r1, r9
    mov r2, r8
    str r4, [sp, #4]
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214B8AC:
    ldr r0, [r7]
    add r0, r0, #0x2000
    cmp r4, r0
    blt L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214B920
    ldr r0, [r7, #8]
    sub r0, r0, #0x2000
    cmp r4, r0
    bgt L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214B920
    mov r0, r10
    mov r1, r6
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r2, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214B920
    mov r0, r10
    mov r1, r6
    mov r2, #0x5000
    str r4, [r8]
    bl _ZN9CUtilGame12getGoalLineYEil
    cmp r5, r0
    subgt r0, r5, #0xa000
    addle r0, r5, #0xa000
    add sp, sp, #0x1c
    str r0, [r8, #4]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214B920:
    ldr r3, [r7]
    ldr r2, [r7, #8]
    mov r0, r10
    add r11, r3, r2
    mov r1, r6
    mov r2, #0x5000
    bl _ZN9CUtilGame12getGoalLineYEil
    sub r0, r0, r5
    rsb r1, r4, r11, asr #1
    bl FX_Atan2Idx
    mov r11, r0
    ldr r0, [r7]
    ldr r1, [r7, #8]
    add r0, r0, #0x2000
    str r0, [sp, #0xc]
    ldr r0, [sp, #8]
    sub r1, r1, #0x2000
    str r1, [sp, #0x14]
    str r0, [sp, #0x10]
    str r0, [sp, #0x18]
    mov r0, r4
    mov r1, r5
    mov r2, r11
    add r3, sp, #0xc
    bl _Z18CalcAngleDiffShorttt
    cmp r0, #0
    beq L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214BA34
    mov r0, r10
    mov r1, r6
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r2, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214BA34
    mov r0, r11, asr #4
    mov r0, r0, lsl #1
    add r2, r0, #1
    ldr r1, =FX_SinCosTable_
    mov r2, r2, lsl #1
    ldrsh r12, [r1, r2]
    mov r0, r0, lsl #1
    ldrsh r2, [r1, r0]
    mov r0, #0xf000
    umull r3, r7, r12, r0
    umull lr, r1, r2, r0
    adds r0, r3, #0x800
    mov r11, r0, lsr #0xc
    mov r3, r12, asr #0x1f
    mov r0, #0xf000
    mla r7, r3, r0, r7
    mov r0, #0
    adc r0, r7, r0
    mov r7, r2, asr #0x1f
    mov r2, #0xf000
    orr r11, r11, r0, lsl #20
    add r0, r4, r11
    str r0, [r8]
    adds r0, lr, #0x800
    mla r1, r7, r2, r1
    mov r3, #0
    mov r2, r3
    mov r0, r0, lsr #0xc
    adc r1, r1, r2
    orr r0, r0, r1, lsl #20
    add r0, r5, r0
    str r0, [r8, #4]
L__ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2___0214BA34:
    ldr r0, =gFieldEnvData
    mov r2, #0xf000
    ldr r7, [r0, #0xd4]
    mov r0, r10
    mov r1, r6
    rsb r2, r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    sub r0, r0, r5
    sub r1, r7, r4
    bl FX_Atan2Idx
    mov r0, r0, asr #4
    mov r0, r0, lsl #1
    add r1, r0, #1
    mov r3, r1, lsl #1
    mov r0, r0, lsl #1
    ldr r2, =FX_SinCosTable_
    mov r1, #0xf000
    ldrsh r11, [r2, r3]
    ldrsh r6, [r2, r0]
    mov r0, r9
    mov r2, r11, asr #0x1f
    umull r7, r3, r11, r1
    mla r3, r2, r1, r3
    adds r7, r7, #0x800
    adc r2, r3, #0
    mov r3, r7, lsr #0xc
    orr r3, r3, r2, lsl #20
    add r2, r4, r3
    str r2, [r8]
    mov r2, r6, asr #0x1f
    umull r4, r3, r6, r1
    mla r3, r2, r1, r3
    adds r2, r4, #0x800
    adc r1, r3, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    add r1, r5, r2
    str r1, [r8, #4]
    bl _Z16GetUnitPitchSideP4Unit
    mov r4, r0
    mov r0, r9
    bl _Z16IsUnitBallHolderP4Unit
    mov r1, r8
    ldr r2, [r9, #0x84]
    mov r3, r4
    str r0, [sp]
    mov r0, r10
    bl _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2_(void) {}
#else
extern "C" asm void _ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2_(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x74
    mov r9, r1
    mov r10, r0
    mov r0, r9
    str r2, [sp, #0x10]
    mov r4, r3
    mvn r11, #0
    bl _Z20GetOpponentPitchSideP4Unit
    ldr r2, [r9, #0x84]
    str r0, [sp, #0x28]
    ldr r1, [r2]
    mov r0, r9
    str r1, [sp, #0x24]
    ldr r1, [r2, #4]
    str r1, [sp, #0x20]
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    bne L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BB8C
    mov r5, #0x10000
    str r5, [sp]
    mov r5, #0x1e000
    ldr r3, [r9, #0x84]
    ldr r2, [sp, #0x10]
    mov r0, r10
    mov r1, r9
    str r5, [sp, #4]
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
    cmp r0, #0
    addne sp, sp, #0x74
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BB8C:
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    beq L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BBBC
    ldr r2, [r9, #0x84]
    ldr r0, [sp, #0x10]
    ldr r1, [r2]
    add sp, sp, #0x74
    str r1, [r0]
    ldr r1, [r2, #4]
    str r1, [r0, #4]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BBBC:
    mov r0, r10
    mov r1, #4
    bl _ZN9CUtilGame16getFieldAreaRectEi
    str r0, [sp, #0x2c]
    ldr r0, [sp, #0x28]
    bl _Z17GetTeamGoalBoundsi
    add r1, sp, #0x34
    mov r2, #0x10
    bl MI_CpuCopy8
    ldr r1, [sp, #0x34]
    ldr r0, [sp, #0x3c]
    add r1, r1, #0xc000
    sub r0, r0, #0xc000
    str r1, [sp, #0x34]
    str r0, [sp, #0x3c]
    ldr r0, [sp, #0x2c]
    ldr r1, [sp, #0x24]
    ldr r2, [sp, #0x20]
    bl _Z18IsPointInFieldRectPK9FieldRectll
    cmp r0, #0
    bne L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BCD0
    ldr r0, [sp, #0x2c]
    ldr r1, [sp, #0x2c]
    ldr r0, [r0]
    ldr r1, [r1, #8]
    bl _Z16CalcMidpointFx32ll
    mov r4, r0
    ldr r0, [sp, #0x2c]
    ldr r1, [sp, #0x2c]
    ldr r0, [r0, #4]
    ldr r1, [r1, #0xc]
    bl _Z16CalcMidpointFx32ll
    ldr r1, [sp, #0x20]
    sub r0, r0, r1
    ldr r1, [sp, #0x24]
    sub r1, r4, r1
    bl FX_Atan2Idx
    mov r0, r0, asr #4
    mov r3, r0, lsl #1
    add r0, r3, #1
    mov r2, r0, lsl #1
    ldr r1, =FX_SinCosTable_
    mov r0, r3, lsl #1
    ldrsh r3, [r1, r2]
    ldrsh r2, [r1, r0]
    mov r0, #0x800
    mov r1, r3, asr #0x1f
    mov r4, r1, lsl #0x11
    mov r1, r2, asr #0x1f
    mov r1, r1, lsl #0x11
    adds r5, r0, r3, lsl #17
    orr r4, r4, r3, lsr #15
    adc r4, r4, #0
    adds r3, r0, r2, lsl #17
    orr r1, r1, r2, lsr #15
    mov r2, r5, lsr #0xc
    ldr r0, [sp, #0x24]
    orr r2, r2, r4, lsl #20
    add r2, r0, r2
    adc r0, r1, #0
    mov r1, r3, lsr #0xc
    orr r1, r1, r0, lsl #20
    ldr r0, [sp, #0x20]
    add r1, r0, r1
    ldr r0, [sp, #0x10]
    add sp, sp, #0x74
    str r2, [r0]
    str r1, [r0, #4]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BCD0:
    mov r0, r9
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r10
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    ldr r1, [sp, #0x20]
    subs r0, r0, r1
    rsbmi r0, r0, #0
    cmp r0, #0x3c000
    bge L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BD14
    ldr r2, [sp, #0x10]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2_
    add sp, sp, #0x74
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BD14:
    and r0, r4, #1
    str r0, [sp, #0x1c]
    and r0, r4, #2
    str r0, [sp, #0x18]
    and r0, r4, #4
    str r0, [sp, #0x14]
    mov r5, #0
    add r4, sp, #0x5c
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BD34:
    sub r0, r5, #1
    mov r0, r0, lsl #0x1c
    mov r0, r0, lsr #0x10
    mov r0, r0, asr #4
    mov r2, r0, lsl #1
    ldr r0, =FX_SinCosTable_
    mov r1, r2, lsl #1
    add r0, r0, r2, lsl #1
    ldrsh r3, [r0, #2]
    ldr r0, =FX_SinCosTable_
    ldrsh r2, [r0, r1]
    mov r1, r3, asr #0x1f
    mov r1, r1, lsl #0x11
    orr r1, r1, r3, lsr #15
    mov r3, r3, lsl #0x11
    adds r3, r3, #0x800
    adc r1, r1, #0
    mov r8, r3, lsr #0xc
    orr r8, r8, r1, lsl #20
    mov r1, r2, asr #0x1f
    mov r1, r1, lsl #0x11
    orr r1, r1, r2, lsr #15
    mov r2, r2, lsl #0x11
    adds r2, r2, #0x800
    adc r1, r1, #0
    mov r7, r2, lsr #0xc
    orr r7, r7, r1, lsl #20
    ldr r1, [sp, #0x24]
    ldr r0, [sp, #0x2c]
    add r1, r1, r8
    str r1, [sp, #0x5c]
    ldr r1, [sp, #0x20]
    add r1, r1, r7
    str r1, [sp, #0x60]
    mov r1, r4
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    bne L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BDF8
    ldr r1, [sp, #0x28]
    mov r0, r10
    mov r2, r4
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    bne L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BDF8
    add r0, sp, #0x34
    mov r1, r4
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BFBC
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BDF8:
    ldr r0, [sp, #0x1c]
    mov r6, #0
    cmp r0, #0
    beq L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BE24
    ldr r2, [sp, #0x60]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    movne r6, #1
    bne L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BE5C
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BE24:
    ldr r0, [sp, #0x18]
    cmp r0, #0
    cmpne r7, #0x5000
    movlt r6, #1
    blt L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BE5C
    ldr r0, [sp, #0x14]
    cmp r0, #0
    beq L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BE5C
    ldr r2, [sp, #0x60]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    moveq r6, #1
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BE5C:
    cmp r6, #0
    beq L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BFBC
    cmp r7, #0
    rsblt r7, r7, #0
    cmp r8, #0
    rsblt r8, r8, #0
    mov r1, r8
    mov r2, r7
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    str r0, [sp, #0x64]
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z23GetOpponentTeamIdxByIdxi
    ldrsh r1, [r9, #0x94]
    mov r3, #1
    str r1, [sp]
    str r0, [sp, #4]
    mov r0, #0
    str r0, [sp, #8]
    add r0, sp, #0x30
    str r0, [sp, #0xc]
    ldr r1, [sp, #0x5c]
    ldr r2, [sp, #0x60]
    mov r0, r10
    bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
    ldr r2, [sp, #0x30]
    ldr r1, [sp, #0x64]
    mov r0, r9
    sub r1, r2, r1
    str r1, [sp, #0x68]
    bl _Z18GetOpponentTeamIdxP4Unit
    str r0, [sp]
    mov r0, #0
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldr r1, [sp, #0x5c]
    ldr r2, [sp, #0x60]
    mov r0, r10
    mov r3, #0x20000
    bl _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm
    strh r0, [sp, #0x6c]
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    str r0, [sp]
    mov r0, #0
    str r0, [sp, #4]
    str r0, [sp, #8]
    ldr r1, [sp, #0x5c]
    ldr r2, [sp, #0x60]
    mov r0, r10
    mov r3, #0x20000
    bl _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm
    strh r0, [sp, #0x6e]
    cmp r11, #0
    blt L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BF68
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    ldr r2, [r9, #0x84]
    mov r1, r0
    str r2, [sp]
    mov r0, r10
    mov r2, r4
    add r3, sp, #0x44
    bl _ZN9CUtilGame25comparePassCandidateScoreEiPKvS1_P8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BFBC
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BF68:
    mov r11, r5
    ldr r1, [sp, #0x5c]
    ldr r0, [sp, #0x60]
    str r1, [sp, #0x44]
    str r0, [sp, #0x48]
    ldr r1, [sp, #0x64]
    ldr r0, [sp, #0x68]
    str r1, [sp, #0x4c]
    str r0, [sp, #0x50]
    ldrsh r2, [sp, #0x6c]
    ldrsh r1, [sp, #0x6e]
    ldrsb r0, [sp, #0x70]
    strh r2, [sp, #0x54]
    strh r1, [sp, #0x56]
    strb r0, [sp, #0x58]
    ldrb r2, [sp, #0x71]
    ldrb r1, [sp, #0x72]
    ldrb r0, [sp, #0x73]
    strb r2, [sp, #0x59]
    strb r1, [sp, #0x5a]
    strb r0, [sp, #0x5b]
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BFBC:
    add r5, r5, #1
    cmp r5, #0x10
    blt L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214BD34
    cmp r11, #0
    blt L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214C018
    ldr r2, [sp, #0x44]
    ldr r1, [sp, #0x10]
    mov r0, r9
    str r2, [r1]
    ldr r2, [sp, #0x48]
    str r2, [r1, #4]
    bl _Z16GetUnitPitchSideP4Unit
    mov r4, r0
    mov r0, r9
    bl _Z16IsUnitBallHolderP4Unit
    str r0, [sp]
    ldr r2, [r9, #0x84]
    ldr r1, [sp, #0x10]
    mov r0, r10
    mov r3, r4
    bl _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi
    add sp, sp, #0x74
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2___0214C018:
    ldr r2, [sp, #0x10]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2_
    add sp, sp, #0x74
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22calcBallBounceVelocityEP9BallState(void) {}
#else
extern "C" asm void _ZN9CUtilGame22calcBallBounceVelocityEP9BallState(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x20
    mov r8, r1
    mov r7, r2
    mov r9, r0
    ldr r4, =gFieldBounds
    mov r0, r8
    mov r11, r3
    ldmia r7, {r5, r6}
    bl _Z18InvalidateFieldPosPv
    ldr r12, [r7, #0x10]
    ldr r10, [r7, #0xc]
    mov r3, r6
    mov r2, r5
    ldr r1, [r4]
    ldr r0, [r4, #8]
    str r2, [sp, #0x10]
    subs r0, r1, r0
    rsbmi r0, r0, #0
    mov r1, r0, asr #1
    add r0, sp, #0x10
    str r3, [sp, #0x14]
    str r10, [sp, #0x18]
    str r12, [sp, #0x1c]
    bl _Z21ReflectAngleInBounds2ti
    mov r0, #1
    bl _Z17GetTeamGoalBoundsi
    mov r10, r0
    ldr r0, [r10, #0xc]
    cmp r6, r0
    bgt L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C144
    mov r0, r9
    mov r1, #1
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    beq L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C144
    ldr r12, [r10, #0xc]
    ldr r3, [r10, #8]
    ldr r1, [r10]
    add r0, sp, #0
    str r1, [sp]
    add r1, sp, #0x10
    mov r2, r8
    str r3, [sp, #8]
    str r12, [sp, #4]
    str r12, [sp, #0xc]
    bl _ZN9CUtilGame18updateBallSpinRateEv
    cmp r0, #0
    ldrne r1, [r10, #0xc]
    addne sp, sp, #0x20
    subne r1, r1, #1
    movne r0, #1
    strne r1, [r8, #4]
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r11, #0
    beq L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C144
    ldr r1, [r10]
    ldr r0, [r10, #8]
    add sp, sp, #0x20
    add r2, r1, r0
    cmp r5, r2, asr #1
    strlt r1, [r8]
    strge r0, [r8]
    ldr r0, [r10, #0xc]
    sub r0, r0, #1
    str r0, [r8, #4]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C144:
    mov r0, #0
    bl _Z17GetTeamGoalBoundsi
    mov r10, r0
    ldr r0, [r10, #4]
    cmp r6, r0
    ble L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C1E8
    mov r0, r9
    mov r1, #0
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    beq L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C1E8
    ldmia r10, {r3, r12, lr}
    add r0, sp, #0
    add r1, sp, #0x10
    mov r2, r8
    str r3, [sp]
    str r12, [sp, #4]
    str lr, [sp, #8]
    str r12, [sp, #0xc]
    bl _ZN9CUtilGame18updateBallSpinRateEv
    cmp r0, #0
    ldrne r1, [r10, #4]
    addne sp, sp, #0x20
    addne r1, r1, #1
    movne r0, #1
    strne r1, [r8, #4]
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r11, #0
    beq L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C1E8
    ldr r1, [r10]
    ldr r0, [r10, #8]
    add sp, sp, #0x20
    add r2, r1, r0
    cmp r5, r2, asr #1
    strlt r1, [r8]
    strge r0, [r8]
    ldr r0, [r10, #4]
    add r0, r0, #1
    str r0, [r8, #4]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C1E8:
    ldr r0, =gFieldEnvData
    bl _ZN13SFieldEnvData15hasAnyPitchWallEv
    cmp r0, #0
    addne sp, sp, #0x20
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r7, #0x5b]
    tst r0, #2
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C228
    ldr r0, =gBall
    ldr r0, [r0, #0x48]
    cmp r0, #0
    bge L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C23C
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C228:
    ldr r0, [r7, #0xc]
    cmp r5, r0
    ldreq r0, [r7, #0x10]
    cmpeq r6, r0
    bne L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C250
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C23C:
    mov r0, r9
    mov r1, r8
    bl _ZN9CUtilGame21clampBallBounceBoundsEP9BallState
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C250:
    ldrb r1, [r7, #0x58]
    mov r0, r9
    bl _ZN9CUtilGame22isBallCornerKickGroundEi
    cmp r0, #0
    beq L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C2B4
    ldr r1, [r4]
    cmp r5, r1
    ldrle r0, [r7, #0x18]
    cmple r0, r1
    ldrle r0, [r7, #0x10]
    addle sp, sp, #0x20
    strle r0, [r8, #4]
    strle r1, [r8]
    movle r0, #1
    ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [r4, #8]
    cmp r5, r1
    ldrge r0, [r7, #0x18]
    cmpge r0, r1
    ldrge r0, [r7, #0x10]
    addge sp, sp, #0x20
    strge r0, [r8, #4]
    strge r1, [r8]
    movge r0, #1
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C2B4:
    ldr r7, [r4]
    cmp r5, r7
    bge L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C30C
    ldr r5, [r4, #0xc]
    ldr r3, [r4, #4]
    add r0, sp, #0
    add r1, sp, #0x10
    mov r2, r8
    str r7, [sp]
    str r3, [sp, #4]
    str r7, [sp, #8]
    str r5, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    ldrne r1, [r4]
    addne sp, sp, #0x20
    subne r1, r1, #1
    movne r0, #1
    strne r1, [r8]
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r4]
    sub r5, r0, #1
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C30C:
    ldr r7, [r4, #8]
    cmp r5, r7
    ble L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C358
    ldr r5, [r4, #0xc]
    ldr r3, [r4, #4]
    add r0, sp, #0
    add r1, sp, #0x10
    mov r2, r8
    str r7, [sp]
    str r3, [sp, #4]
    str r7, [sp, #8]
    str r5, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    addne sp, sp, #0x20
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r4, #8]
    add r5, r0, #1
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C358:
    ldr r7, [r4, #4]
    cmp r6, r7
    bge L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C3B0
    ldr r6, [r4, #8]
    ldr r3, [r4]
    add r0, sp, #0
    add r1, sp, #0x10
    mov r2, r8
    str r3, [sp]
    str r7, [sp, #4]
    str r6, [sp, #8]
    str r7, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    ldrne r1, [r4, #4]
    addne sp, sp, #0x20
    subne r1, r1, #1
    movne r0, #1
    strne r1, [r8, #4]
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r4, #4]
    sub r6, r0, #1
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C3B0:
    ldr r7, [r4, #0xc]
    cmp r6, r7
    ble L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C408
    ldr r6, [r4, #8]
    ldr r3, [r4]
    add r0, sp, #0
    add r1, sp, #0x10
    mov r2, r8
    str r3, [sp]
    str r7, [sp, #4]
    str r6, [sp, #8]
    str r7, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    ldrne r1, [r4, #0xc]
    addne sp, sp, #0x20
    addne r1, r1, #1
    movne r0, #1
    strne r1, [r8, #4]
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r4, #0xc]
    add r6, r0, #1
L__ZN9CUtilGame22calcBallBounceVelocityEP9BallState__0214C408:
    stmia r8, {r5, r6}
    mov r0, #1
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21clampBallBounceBoundsEP9BallState(void) {}
#else
extern "C" asm void _ZN9CUtilGame21clampBallBounceBoundsEP9BallState(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r0, =gFieldBounds
    ldr r3, =gBall
    ldr r4, [r0]
    ldmia r3, {r2, r3}
    mov r12, r2
    cmp r2, r4
    sublt r12, r4, #1
    ldr r4, [r0, #8]
    mov lr, r3
    cmp r12, r4
    addgt r12, r4, #1
    ldr r4, [r0, #4]
    ldr r6, [r0]
    cmp lr, r4
    sublt lr, r4, #1
    ldr r4, [r0, #0xc]
    ldr r5, [r0, #8]
    cmp lr, r4
    addgt lr, r4, #1
    ldr r4, [r0]
    sub r6, r6, #1
    subs r4, r2, r4
    rsbmi r4, r4, #0
    subs r5, r2, r5
    rsbmi r5, r5, #0
    cmp r4, r5
    ble L__ZN9CUtilGame21clampBallBounceBoundsEP9BallState__0214C4A8
    ldr r4, [r0, #8]
    subs r4, r2, r4
    ldr r2, [r0, #8]
    rsbmi r4, r4, #0
    add r6, r2, #1
L__ZN9CUtilGame21clampBallBounceBoundsEP9BallState__0214C4A8:
    ldr r2, [r0, #4]
    subs r2, r3, r2
    rsbmi r2, r2, #0
    cmp r4, r2
    ble L__ZN9CUtilGame21clampBallBounceBoundsEP9BallState__0214C4D4
    ldr r2, [r0, #4]
    mov r6, r12
    subs r4, r3, r2
    ldr r2, [r0, #4]
    rsbmi r4, r4, #0
    sub lr, r2, #1
L__ZN9CUtilGame21clampBallBounceBoundsEP9BallState__0214C4D4:
    ldr r2, [r0, #0xc]
    subs r2, r3, r2
    rsbmi r2, r2, #0
    cmp r4, r2
    ldrgt r0, [r0, #0xc]
    movgt r6, r12
    addgt lr, r0, #1
    stmia r1, {r6, lr}
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23applyBallDeflectImpulseEP9BallStatel(void) {}
#else
extern "C" asm void _ZN9CUtilGame23applyBallDeflectImpulseEP9BallStatel(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x10
    ldr r0, [sp, #0x20]
    mov r6, r1
    mov r5, r2
    mov r4, r3
    bl _Z18InvalidateFieldPosPv
    ldr r12, [r6, #8]
    ldr r3, [r6]
    cmp r3, r12
    ldreq r1, [r6, #4]
    ldreq r0, [r6, #0xc]
    cmpeq r1, r0
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r2, [r6, #0xc]
    ldr r0, [r6, #4]
    sub r1, r12, r3
    sub r0, r2, r0
    bl FX_Atan2Idx
    add r0, r0, #0x4000
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    mov r0, r0, asr #4
    mov r3, r0, lsl #1
    add r0, r3, #1
    mov r2, r0, lsl #1
    ldr r1, =FX_SinCosTable_
    mov r0, r3, lsl #1
    ldrsh r3, [r1, r2]
    ldrsh r2, [r1, r0]
    mov r0, #0x800
    mov r1, r3, asr #0x1f
    mov r12, r1, lsl #0x11
    mov r1, r2, asr #0x1f
    mov r1, r1, lsl #0x11
    adds lr, r0, r3, lsl #17
    orr r12, r12, r3, lsr #15
    adc r12, r12, #0
    adds r3, r0, r2, lsl #17
    orr r1, r1, r2, lsr #15
    mov r2, lr, lsr #0xc
    orr r2, r2, r12, lsl #20
    sub r0, r5, r2
    add r5, r5, r2
    str r0, [sp]
    adc r1, r1, #0
    mov r2, r3, lsr #0xc
    orr r2, r2, r1, lsl #20
    sub r12, r4, r2
    add r3, r4, r2
    ldr r2, [sp, #0x20]
    add r1, sp, #0
    mov r0, r6
    str r12, [sp, #4]
    str r5, [sp, #8]
    str r3, [sp, #0xc]
    mov r4, #0
    bl _ZN9CUtilGame18updateBallSpinRateEv
    cmp r0, #0
    moveq r0, r4
    movne r0, #1
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23findNearestUnitMatchingEllmiiii(void) {}
#else
extern "C" asm void _ZN9CUtilGame23findNearestUnitMatchingEllmiiii(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xc
    mov r6, #0
    mov r10, r0
    ldr r0, [sp, #0x38]
    ldr r5, [sp, #0x34]
    sub r4, r6, #1
    cmp r5, r4
    str r1, [sp]
    str r2, [sp, #4]
    str r3, [sp, #8]
    ldr r9, [sp, #0x30]
    str r0, [sp, #0x38]
    mvn r4, #0x80000000
    beq L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C674
    cmp r5, #0
    beq L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C65C
    cmp r5, #1
    beq L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C668
    b L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C67C
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C65C:
    mov r8, r6
    mov r7, #0xb
    b L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C688
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C668:
    mov r8, #0xb
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C66C:
    mov r7, #0x16
    b L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C688
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C674:
    mov r8, r6
    b L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C66C
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C67C:
    add sp, sp, #0xc
    mov r0, r6
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C688:
    cmp r8, r7
    bge L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C734
    mvn r11, #0
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C694:
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r5, r0
    beq L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C728
    cmp r9, r11
    beq L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C6BC
    ldrsh r0, [r5, #0x94]
    cmp r9, r0
    beq L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C728
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C6BC:
    ldr r2, [sp, #8]
    ldr r3, [sp, #0x38]
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
    cmp r0, #0
    bne L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C728
    ldr r2, [r5, #0x84]
    ldr r0, [sp]
    ldr r1, [r2]
    ldr r2, [r2, #4]
    subs r1, r0, r1
    ldr r0, [sp, #4]
    rsbmi r1, r1, #0
    subs r2, r0, r2
    rsbmi r2, r2, #0
    cmp r1, r4
    cmple r2, r4
    bgt L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C728
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r6, #0
    beq L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C720
    cmp r4, r0
    ble L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C728
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C720:
    mov r4, r0
    mov r6, r5
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C728:
    add r8, r8, #1
    cmp r8, r7
    blt L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C694
L__ZN9CUtilGame23findNearestUnitMatchingEllmiiii__0214C734:
    ldr r0, [sp, #0x3c]
    cmp r0, #0
    strne r4, [r0]
    mov r0, r6
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22updateUnitActionMotionEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22updateUnitActionMotionEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    movs r8, r2
    mov r10, r0
    ldrne r0, [r8, #0x84]
    ldr r6, [sp, #0x38]
    cmpne r0, #0
    mov r9, r1
    mov r7, r3
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #0
    mvnne r0, #0x80000000
    strne r0, [r6]
    ldr r1, [r8, #0x84]
    mov r0, r10
    mov r2, r9
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r4, r0
    ldr r1, [r8, #0x84]
    mov r0, r9
    bl _Z19CalcAngleBetweenPosPKvS0_
    ldrb r1, [r9, #0x5b]
    str r0, [sp]
    tst r1, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    ldrne r1, [r9]
    ldrne r0, [r9, #4]
    strne r1, [r7]
    strne r0, [r7, #4]
    bne L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAC8
    ldr r0, [r9, #0x48]
    cmp r0, #0
    blt L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214C880
    bl _Z7GetUniti
    mov r5, r0
    ldr r0, [r5, #0x84]
    ldr r2, =0x00002AAA
    ldrh r0, [r0, #0x18]
    ldr r1, [sp]
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    movne r0, r4, asr #3
    addne r3, r0, r0, lsl #1
    ldr r0, [r5, #0x84]
    moveq r3, r4, asr #2
    ldrh r4, [r0, #0x18]
    ldr r1, =FX_SinCosTable_
    ldr r2, [r9]
    mov r4, r4, asr #4
    mov r4, r4, lsl #1
    add r4, r4, #1
    mov r4, r4, lsl #1
    ldrsh r4, [r1, r4]
    ldr r0, [r9, #4]
    smull r11, r4, r3, r4
    adds r11, r11, #0x800
    adc r4, r4, #0
    mov r11, r11, lsr #0xc
    orr r11, r11, r4, lsl #20
    add r2, r2, r11
    str r2, [r7]
    ldr r2, [r5, #0x84]
    ldrh r2, [r2, #0x18]
    mov r2, r2, asr #4
    mov r2, r2, lsl #2
    ldrsh r1, [r1, r2]
    smull r2, r1, r3, r1
    adds r2, r2, #0x800
    adc r1, r1, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    add r0, r0, r2
    b L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAC4
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214C880:
    ldr r0, [r10, #0x194]
    mov r1, r9
    bl _ZN12CBallPhysics13getStepLengthEv
    str r0, [sp, #4]
    ldrh r11, [r9, #0x52]
    mov r0, r10
    mov r1, r8
    mov r2, #0
    bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
    mov r5, r0
    ldr r1, [sp]
    ldr r2, =0x00002AAA
    mov r0, r11
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    mov r0, r11
    mov r2, #1
    beq L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214C970
    ldr r1, [sp]
    bl _Z19CalcSignedAngleDifftti
    ldr r0, [sp, #4]
    mov r1, r0
    add r1, r1, r5
    bl FX_Div
    smull r0, r1, r4, r0
    adds r2, r0, #0x800
    mov r0, #0
    adc r0, r1, r0
    mov r5, r2, lsr #0xc
    orr r5, r5, r0, lsl #20
    ldr r1, [sp, #4]
    mov r0, r4
    bl FX_Div
    cmp r0, #0x800
    ldrlt r0, [sp, #4]
    ldr r1, =FX_SinCosTable_
    addlt r5, r5, r0, asr #1
    mov r0, r11, asr #4
    mov r3, r0, lsl #1
    add r0, r3, #1
    mov r2, r0, lsl #1
    mov r0, r3, lsl #1
    ldrsh r3, [r1, r2]
    ldrsh r2, [r1, r0]
    ldr r1, [r9]
    smull r0, r4, r5, r3
    adds r0, r0, #0x800
    smull r3, r2, r5, r2
    adc r4, r4, #0
    mov r0, r0, lsr #0xc
    orr r0, r0, r4, lsl #20
    add r4, r1, r0
    adds r3, r3, #0x800
    adc r0, r2, #0
    mov r1, r3, lsr #0xc
    ldr r2, [r9, #4]
    orr r1, r1, r0, lsl #20
    add r0, r2, r1
    str r4, [r7]
    b L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAC4
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214C970:
    ldr r1, [sp]
    bl _Z19CalcSignedAngleDifftti
    ldr r1, [sp, #4]
    mov r0, r4
    bl FX_Div
    cmp r0, #0x800
    bge L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214C9A8
    ldr r1, [sp]
    mov r0, r11
    mov r2, #0x4000
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    ldrne r0, [sp, #4]
    addne r4, r4, r0, asr #1
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214C9A8:
    mov r0, r11, asr #4
    mov r3, r0, lsl #1
    add r0, r3, #1
    mov r2, r0, lsl #1
    ldr r1, =FX_SinCosTable_
    mov r0, r3, lsl #1
    ldrsh r3, [r1, r2]
    ldrsh r2, [r1, r0]
    ldr r1, [r9]
    smull r0, r11, r4, r3
    adds r0, r0, #0x800
    smull r3, r2, r4, r2
    adc r11, r11, #0
    mov r0, r0, lsr #0xc
    orr r0, r0, r11, lsl #20
    adds r4, r3, #0x800
    add r3, r1, r0
    adc r0, r2, #0
    mov r1, r4, lsr #0xc
    orr r1, r1, r0, lsl #20
    ldr r2, [r9, #4]
    mov r0, r10
    add r4, r2, r1
    ldr r2, [r8, #0x84]
    add r1, sp, #8
    str r3, [sp, #8]
    str r4, [sp, #0xc]
    mov r11, #0
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r5, #0
    ble L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAB8
    mov r1, r5
    mov r4, r11
    bl _s32_div_f
    movs r5, r0
    ldrb r0, [r9, #0x5a]
    movmi r5, r11
    mov r1, r9
    cmp r0, #2
    ldr r0, [r10, #0x194]
    moveq r5, r5, asr #1
    bl _ZN12CBallPhysics13getStepLengthEv
    ldrh r2, [r9, #0x52]
    mul r1, r5, r0
    mov r0, r2, asr #4
    mov r0, r0, lsl #1
    add r3, r0, #1
    ldr r2, =FX_SinCosTable_
    mov r3, r3, lsl #1
    mov r0, r0, lsl #1
    ldrsh r3, [r2, r3]
    ldrsh r2, [r2, r0]
    smull r0, r5, r1, r3
    adds r0, r0, #0x800
    smull r3, r2, r1, r2
    adc r5, r5, r4
    adds r1, r3, #0x800
    mov r3, r0, lsr #0xc
    adc r0, r2, r4
    mov r1, r1, lsr #0xc
    ldr r2, [r9]
    orr r3, r3, r5, lsl #20
    add r3, r2, r3
    ldr r2, [r9, #4]
    orr r1, r1, r0, lsl #20
    add r0, r2, r1
    str r3, [r7]
    b L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAC4
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAB8:
    ldr r0, [sp, #8]
    str r0, [r7]
    ldr r0, [sp, #0xc]
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAC4:
    str r0, [r7, #4]
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CAC8:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    beq L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CB40
    mov r0, r10
    mov r1, r9
    mov r2, r7
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r4, r0
    mov r0, r10
    mov r1, r9
    add r2, r9, #0x18
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r4, r0
    ldrlt r1, [r9, #0x1c]
    ldrlt r0, [r9, #0x18]
    stmltia r7, {r0, r1}
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CB40
    mov r0, r8
    bl _Z16GetUnitPitchSideP4Unit
    bl _Z14GetPenaltyAreai
    mov r1, r0
    mov r0, r7
    mov r2, #0x8000
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CB40:
    ldr r2, [r8, #0x84]
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r5, r0
    mov r0, r10
    mov r1, #5
    bl _ZN9CUtilGame16getFieldAreaRectEi
    mov r1, r7
    mov r4, r0
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    bne L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CB90
    ldrb r0, [sp, #0x3c]
    cmp r0, #0
    beq L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CB90
    mov r0, r7
    mov r1, r4
    mov r2, #0
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
L__ZN9CUtilGame22updateUnitActionMotionEP4Unit__0214CB90:
    cmp r6, #0
    strne r5, [r6]
    mov r0, #1
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos(void) {}
#else
extern "C" asm void _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x10
    mov r10, #0
    mov r6, r3
    mov r9, r0
    mov r7, r2
    mov r0, r6
    mov r4, r10
    mov r8, r1
    mov r5, #1
    bl _Z18InvalidateFieldPosPv
    cmp r7, #0
    ldrnesh r4, [r7]
    mov r0, r8
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    cmpne r4, #0xa
    movne r4, #0xa
    cmp r4, #0x10
    addls pc, pc, r4, lsl #2
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D044
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC00:
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC44
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC64
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC7C
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE54
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC9C
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCF4
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD24
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD78
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE54
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDAC
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDB8
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE54
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE0C
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE78
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CEA4
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CEBC
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CEF0
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC44:
    ldr r2, [r8, #0x84]
    add sp, sp, #0x10
    ldr r1, [r2]
    mov r0, #0
    str r1, [r6]
    ldr r1, [r2, #4]
    str r1, [r6, #4]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC64:
    ldr r1, [r8, #0x88]
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC68:
    ldr r0, [r1]
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC6C:
    str r0, [r6]
    ldr r0, [r1, #4]
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC74:
    str r0, [r6, #4]
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D050
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC7C:
    ldr r0, [r8, #0x88]
    ldrsb r0, [r0, #0x2e]
    bl _Z7GetUniti
    cmp r0, #0
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD54
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC9C:
    ldr r0, [r8, #0x88]
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCC4
    ldr r1, [r8, #0x84]
    ldr r2, [r8, #0x88]
    mov r0, r9
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, #0x4000
    bge L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCF0
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCC4:
    mov r4, #0x10000
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCC8:
    ldr r3, [r8, #0x84]
    str r4, [sp]
    mov r4, #0x1e000
    mov r0, r9
    mov r1, r8
    mov r2, r6
    str r4, [sp, #4]
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCE8:
    mov r5, r0
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D050
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCF0:
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC64
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCF4:
    ldr r3, [r8, #0x84]
    mov r2, #0
    ldr r1, [r3]
    mov r0, r9
    str r1, [r6]
    ldr r3, [r3, #4]
    mov r1, r8
    str r3, [r6, #4]
    mov r3, r2
    str r2, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D050
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD24:
    ldr r0, [r8, #0x88]
    ldrsb r0, [r0, #0x2e]
    bl _Z7GetUniti
    cmp r0, #0
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r3, =gBall
    ldrsh r2, [r0, #0x94]
    ldr r1, [r3, #0x48]
    cmp r2, r1
    bne L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD5C
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD54:
    ldr r1, [r0, #0x84]
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC68
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD5C:
    mov r1, #0xa000
    str r1, [sp]
    ldr r2, [r0, #0x84]
    mov r0, r9
    mov r1, r6
    bl _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D050
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CD78:
    ldr r0, [r8, #0x88]
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDA0
    ldr r1, [r8, #0x84]
    ldr r2, [r8, #0x88]
    mov r0, r9
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, #0x1000
    bge L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDA8
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDA0:
    mov r4, #0x40000
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCC8
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDA8:
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC64
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDAC:
    add sp, sp, #0x10
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDB8:
    mov r0, r8
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r0, [r8, #0x88]
    ldrsh r1, [r0, #0x86]
    cmp r1, #0
    blt L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDF0
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDF0
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC64
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CDF0:
    ldr r1, [r8, #0x88]
    ldrb r0, [r1, #0x85]
    add r2, r1, #0x34
    sub r1, r0, #1
    ldr r0, [r2, r1, lsl #3]
    add r1, r2, r1, lsl #3
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC6C
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE0C:
    ldr r0, [r8, #0x88]
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE34
    ldr r1, [r8, #0x84]
    ldr r2, [r8, #0x88]
    mov r0, r9
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, #0x1000
    bge L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE50
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE34:
    ldr r2, [r8, #0x84]
    mov r0, r9
    mov r1, r8
    mov r3, r6
    str r10, [sp]
    bl _ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCE8
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE50:
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC64
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE54:
    ldr r1, =gBall
    mov r0, r9
    mov r2, r8
    mov r3, r6
    str r10, [sp]
    mov r4, #1
    str r4, [sp, #4]
    bl _ZN9CUtilGame22updateUnitActionMotionEP4Unit
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCE8
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CE78:
    ldr r2, [r8, #0x84]
    mov r0, r9
    mov r1, r8
    mov r3, r6
    str r10, [sp]
    bl _ZN9CUtilGame25calcKeeperFormationTargetEP4UnitP8FieldPosS2_Ph
    cmp r0, #0
    bne L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D050
    add sp, sp, #0x10
    mov r0, r10
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CEA4:
    ldr r2, =gBall
    mov r0, r9
    mov r1, r8
    mov r3, r6
    bl _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CCE8
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CEBC:
    ldr r4, =gFieldEnvData
    mov r0, r8
    ldr r1, [r4, #0xdc]
    sub r1, r1, #0x1e000
    str r1, [r6]
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    ldr r0, [r4, #0xd8]
    addeq r0, r0, #0x1e000
    streq r0, [r6, #4]
    subne r0, r0, #0x1e000
    strne r0, [r6, #4]
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D050
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CEF0:
    ldr r0, [r8, #0x88]
    ldrsb r0, [r0, #0x2e]
    bl _Z7GetUniti
    movs r4, r0
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r1, [r4, #0x88]
    ldr r0, [r4, #0x84]
    ldr r3, [r1]
    ldr r2, [r0]
    ldr r1, [r1, #4]
    ldr r0, [r0, #4]
    subs r2, r3, r2
    sub r0, r1, r0
    str r2, [sp, #8]
    rsbmi r2, r2, #0
    str r0, [sp, #0xc]
    cmp r2, #0x10
    mov r10, #0
    bgt L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CF58
    ldr r0, [sp, #0xc]
    cmp r0, #0
    rsblt r0, r0, #0
    cmp r0, #0x10
    ble L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CFBC
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CF58:
    ldr r1, [sp, #0xc]
    ldr r3, [sp, #8]
    smull r0, r12, r1, r1
    smull r2, r1, r3, r3
    adds r0, r0, #0x800
    adc r3, r12, r10
    mov r12, r0, lsr #0xc
    adds r2, r2, #0x800
    adc r0, r1, r10
    mov r1, r2, lsr #0xc
    orr r12, r12, r3, lsl #20
    orr r1, r1, r0, lsl #20
    mov r0, r12, asr #4
    add r0, r0, r1, asr #4
    bl FX_Sqrt
    mov r10, r0, lsl #2
    ldr r0, [sp, #8]
    mov r1, r10
    bl FX_Div
    str r0, [sp, #8]
    ldr r0, [sp, #0xc]
    mov r1, r10
    bl FX_Div
    str r0, [sp, #0xc]
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CFDC
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CFBC:
    mov r0, r4
    str r10, [sp, #8]
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    moveq r0, #0x1000
    streq r0, [sp, #0xc]
    subne r0, r10, #0x1000
    strne r0, [sp, #0xc]
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CFDC:
    ldr r10, [sp, #8]
    ldr lr, [sp, #0xc]
    mov r3, #0x10
    umull r2, r1, r10, r3
    ldr r0, [r4, #0x84]
    mov r4, r10, asr #0x1f
    adds r2, r2, #0x800
    mla r1, r4, r3, r1
    umull r12, r10, lr, r3
    mov r4, lr, asr #0x1f
    adc r1, r1, #0
    adds r12, r12, #0x800
    mla r10, r4, r3, r10
    mov lr, r2, lsr #0xc
    adc r2, r10, #0
    mov r3, r12, lsr #0xc
    ldr r4, [r0]
    orr lr, lr, r1, lsl #20
    add r1, r4, lr
    ldr r0, [r0, #4]
    orr r3, r3, r2, lsl #20
    add r0, r0, r3
    str r1, [sp, #8]
    str r0, [sp, #0xc]
    str r1, [r6]
    b L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214CC74
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D044:
    add sp, sp, #0x10
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D050:
    ldrh r0, [r7, #0x12]
    tst r0, #0x800
    beq L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D0A4
    mov r0, r8
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r3, #0
    mov r0, r9
    mov r2, #0xc000
    str r3, [sp]
    bl _ZN9CUtilGame19getTeamOffsideLineYEilii
    mov r4, r0
    mov r0, r8
    bl _Z16GetUnitPitchSideP4Unit
    mov r3, r0
    ldr r2, [r6, #4]
    mov r0, r9
    mov r1, r4
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    strne r4, [r6, #4]
L__ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos__0214D0A4:
    mov r0, r5
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x24
    mov r8, r2
    mov r10, r0
    mov r9, r1
    mov r7, r3
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrb r1, [r8, #0x58]
    mov r0, r10
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    mov r0, r9
    bl _Z16GetUnitPitchSideP4Unit
    ldr r1, =gBall
    mov r6, r0
    ldrb r0, [r1, #0x5c]
    ldmia r8, {r4, r5}
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D138
    ldrb r0, [r8, #0x5b]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D138
    mov r0, r4
    mov r1, r5
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    bne L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D158
L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D138:
    ldr r2, [r9, #0x84]
    add sp, sp, #0x24
    ldr r1, [r2]
    mov r0, #0
    str r1, [r7]
    ldr r1, [r2, #4]
    str r1, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D158:
    ldrh r1, [r8, #0x52]
    ldr r2, =FX_SinCosTable_
    mov r0, r10
    mov r1, r1, asr #4
    mov r3, r1, lsl #1
    add r1, r3, #1
    mov r3, r3, lsl #1
    mov r1, r1, lsl #1
    ldrsh r3, [r2, r3]
    ldrsh r2, [r2, r1]
    mov r1, r9
    add r3, r5, r3, lsl #6
    add r2, r4, r2, lsl #6
    str r4, [sp, #0x14]
    str r5, [sp, #0x18]
    str r2, [sp, #0x1c]
    str r3, [sp, #0x20]
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D20C
    ldr r1, [r9, #0x84]
    mov r0, r8
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r1, r0
    ldrh r0, [r8, #0x52]
    ldr r2, =0x00000AAA
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    addeq sp, sp, #0x24
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r0, [r9, #0x84]
    add r1, sp, #0x14
    ldmia r0, {r2, r3}
    mov r0, r10
    str r7, [sp]
    bl _ZN9CUtilGame23applyBallDeflectImpulseEP9BallStatel
    cmp r0, #0
    addeq sp, sp, #0x24
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    ldmia r7, {r0, r1}
    bl _Z18IsPosInFieldBoundsll
    add sp, sp, #0x24
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D20C:
    ldr r0, [r9, #0x84]
    add r1, sp, #0x14
    ldmia r0, {r2, r3}
    mov r0, r10
    str r7, [sp]
    bl _ZN9CUtilGame23applyBallDeflectImpulseEP9BallStatel
    cmp r0, #0
    bne L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D24C
    ldr r2, [r9, #0x84]
    add sp, sp, #0x24
    ldr r1, [r2]
    mov r0, #0
    str r1, [r7]
    ldr r1, [r2, #4]
    str r1, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D24C:
    mov r0, r10
    mov r1, #7
    bl _ZN9CUtilGame16getFieldAreaRectEi
    mov r1, r7
    mov r4, r0
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    bne L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D27C
    mov r0, r7
    mov r1, r4
    mov r2, #0x4000
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D27C:
    mov r0, r10
    mov r1, r6
    mov r2, r7
    bl _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
    cmp r0, #0
    bne L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D308
    mov r0, r10
    mov r1, r6
    mov r2, #0x2000
    bl _ZN9CUtilGame12getGoalLineYEil
    mov r4, r0
    mov r0, r6
    bl _Z14GetPenaltyAreai
    ldr r1, [r0, #8]
    ldr r0, [r0]
    sub r5, r1, #0x1000
    add r3, r0, #0x1000
    add r0, sp, #0x14
    add r1, sp, #4
    mov r2, r7
    str r3, [sp, #4]
    str r4, [sp, #8]
    str r5, [sp, #0xc]
    str r4, [sp, #0x10]
    bl _ZN9CUtilGame18updateBallSpinRateEv
    cmp r0, #0
    bne L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D308
    ldr r2, [r9, #0x84]
    add sp, sp, #0x24
    ldr r1, [r2]
    mov r0, #0
    str r1, [r7]
    ldr r1, [r2, #4]
    str r1, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti__0214D308:
    mov r0, #1
    add sp, sp, #0x24
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19applyShootCurveSpinEP9BallStatel(void) {}
#else
extern "C" asm void _ZN9CUtilGame19applyShootCurveSpinEP9BallStatel(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x20
    mov r5, r2
    mov r6, r1
    mov r4, r3
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldrh r1, [r5, #0x52]
    ldr r3, [r6, #0x84]
    ldr r2, =FX_SinCosTable_
    ldmia r3, {r0, lr}
    mov r1, r1, asr #4
    mov r3, r1, lsl #1
    add r1, r3, #1
    mov r6, r1, lsl #1
    mov r1, r3, lsl #1
    ldmia r5, {r3, r12}
    ldrsh r1, [r2, r1]
    ldrsh r2, [r2, r6]
    sub r8, r0, #0x20000
    add r7, r0, #0x20000
    add r6, r3, r2, lsl #6
    add r5, r12, r1, lsl #6
    add r0, sp, #0x10
    add r1, sp, #0
    mov r2, r4
    str r8, [sp]
    str r7, [sp, #8]
    str lr, [sp, #4]
    str lr, [sp, #0xc]
    str r3, [sp, #0x10]
    str r12, [sp, #0x14]
    str r6, [sp, #0x18]
    str r5, [sp, #0x1c]
    bl _ZN9CUtilGame18updateBallSpinRateEv
    add sp, sp, #0x20
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25insertSortedPassCandidateEPviPKv(void) {}
#else
extern "C" asm void _ZN9CUtilGame25insertSortedPassCandidateEPviPKv(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r6, r1
    mov r7, r0
    mov r5, r2
    subs r4, r6, #1
    bmi L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D408
    mov r9, r4
    mov r8, #0x10
L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D3D4:
    add r0, r7, r4, lsl #4
    ldr r2, [r0, #8]
    ldr r1, [r5, #8]
    cmp r2, r1
    blt L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D408
    cmp r4, r9
    bge L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D400
    add r1, r4, #1
    mov r2, r8
    add r1, r7, r1, lsl #4
    bl MI_CpuCopy8
L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D400:
    subs r4, r4, #1
    bpl L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D3D4
L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D408:
    add r4, r4, #1
    cmp r4, r6
    bge L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D424
    mov r0, r5
    add r1, r7, r4, lsl #4
    mov r2, #0x10
    bl MI_CpuCopy8
L__ZN9CUtilGame25insertSortedPassCandidateEPviPKv__0214D424:
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21collectPassCandidatesEP4UnitPvi(void) {}
#else
extern "C" asm void _ZN9CUtilGame21collectPassCandidatesEP4UnitPvi(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x34
    ldr r9, [sp, #0x60]
    ldr r10, [sp, #0x5c]
    mov r11, r3
    cmp r9, #3
    mov r3, #0
    addlt sp, sp, #0x34
    movlt r0, r3
    ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r9, #0
    mov r7, r3
    ble L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D488
    mov r6, #0x80000000
    mvn r4, #0x80000000
L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D468:
    str r6, [r10, r7, lsl #4]
    add r5, r10, r7, lsl #4
    str r6, [r5, #4]
    str r4, [r5, #8]
    add r7, r7, #1
    str r3, [r5, #0xc]
    cmp r7, r9
    blt L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D468
L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D488:
    ldr r4, [sp, #0x58]
    add r3, sp, #0xc
    stmia sp, {r3, r4}
    str r1, [sp, #8]
    mov r1, r2
    ldmia r2, {r4, r5}
    add r3, sp, #0x18
    mov r2, #3
    bl _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
    mov r6, r0
    mov r7, #0
    mov r8, r7
    cmp r6, #0
    ble L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D50C
L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D4C0:
    add r0, sp, #0x18
    ldr r0, [r0, r8, lsl #2]
    bl _Z7GetUniti
    cmp r0, #0
    beq L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D500
    ldr r2, [r0, #0x84]
    add r1, r10, r7, lsl #4
    ldr r2, [r2]
    str r2, [r10, r7, lsl #4]
    ldr r0, [r0, #0x84]
    add r7, r7, #1
    ldr r0, [r0, #4]
    str r0, [r1, #4]
    add r0, sp, #0xc
    ldr r0, [r0, r8, lsl #2]
    str r0, [r1, #8]
L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D500:
    add r8, r8, #1
    cmp r8, r6
    blt L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D4C0
L__ZN9CUtilGame21collectPassCandidatesEP4UnitPvi__0214D50C:
    ldr r3, [r11, #4]
    mov r2, #0x80000000
    cmp r5, r3
    sub r1, r2, #1
    mov r0, #0
    str r2, [sp, #0x24]
    str r2, [sp, #0x28]
    suble r3, r5, #1
    str r3, [sp, #0x28]
    subs r3, r5, r3
    str r1, [sp, #0x2c]
    str r0, [sp, #0x30]
    rsbmi r3, r3, #0
    add r2, sp, #0x24
    mov r0, r10
    mov r1, r9
    str r4, [sp, #0x24]
    str r3, [sp, #0x2c]
    bl _ZN9CUtilGame25insertSortedPassCandidateEPviPKv
    ldr r0, [r11]
    add r2, sp, #0x24
    cmp r4, r0
    suble r0, r4, #1
    subs r3, r4, r0
    str r0, [sp, #0x24]
    rsbmi r3, r3, #0
    mov r0, r10
    mov r1, r9
    str r5, [sp, #0x28]
    str r3, [sp, #0x2c]
    bl _ZN9CUtilGame25insertSortedPassCandidateEPviPKv
    ldr r0, [r11, #0xc]
    add r2, sp, #0x24
    cmp r5, r0
    addge r0, r5, #1
    subs r3, r0, r5
    str r0, [sp, #0x28]
    rsbmi r3, r3, #0
    mov r0, r10
    mov r1, r9
    str r4, [sp, #0x24]
    str r3, [sp, #0x2c]
    bl _ZN9CUtilGame25insertSortedPassCandidateEPviPKv
    ldr r0, [r11, #8]
    add r2, sp, #0x24
    cmp r4, r0
    addge r0, r4, #1
    subs r3, r0, r4
    str r0, [sp, #0x24]
    rsbmi r3, r3, #0
    mov r0, r10
    mov r1, r9
    str r5, [sp, #0x28]
    str r3, [sp, #0x2c]
    bl _ZN9CUtilGame25insertSortedPassCandidateEPviPKv
    mov r0, #1
    add sp, sp, #0x34
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll(void) {}
#else
extern "C" asm void _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x68
    str r0, [sp, #0xc]
    ldr r0, [sp, #0x94]
    movs r10, r3
    str r0, [sp, #0x94]
    mvn r0, #0x80000000
    str r1, [sp, #0x10]
    str r2, [sp, #0x14]
    str r0, [sp, #0x24]
    beq L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D630
    mov r0, r10
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    beq L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D638
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D630:
    ldr r0, [sp, #0x10]
    ldr r10, [r0, #0x84]
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D638:
    ldr r0, [sp, #0x10]
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D654
    ldr r0, [sp, #0xc]
    mov r1, #4
    b L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D65C
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D654:
    ldr r0, [sp, #0xc]
    mov r1, #3
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D65C:
    bl _ZN9CUtilGame16getFieldAreaRectEi
    str r0, [sp, #0x18]
    ldr r0, [sp, #0x10]
    ldr r1, [r0, #0x84]
    ldr r0, [sp, #0x18]
    bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
    cmp r0, #0
    bne L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D6BC
    ldr r0, [sp, #0x10]
    mov r4, #1
    ldr r3, [r0, #0x84]
    ldr r0, [sp, #0x14]
    ldr r2, [r3]
    mov r1, r0
    str r2, [r1]
    ldr r5, [r3, #4]
    mov r3, r0
    ldr r1, [sp, #0x18]
    mov r2, r4
    str r5, [r3, #4]
    bl _Z19ClampPosToInsetRectP8FieldPosPK9FieldRectl
    add sp, sp, #0x68
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D6BC:
    ldr r0, [sp, #0x90]
    add r5, sp, #0x38
    str r0, [sp]
    ldr r0, [sp, #0xc]
    ldr r1, [sp, #0x10]
    ldr r3, [sp, #0x18]
    mov r2, r10
    str r5, [sp, #4]
    mov r4, #3
    str r4, [sp, #8]
    bl _ZN9CUtilGame21collectPassCandidatesEP4UnitPvi
    cmp r0, #0
    bne L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D718
    ldr r0, [sp, #0x10]
    ldr r1, [sp, #0x14]
    ldr r3, [r0, #0x84]
    add sp, sp, #0x68
    ldr r2, [r3]
    mov r0, #0
    str r2, [r1]
    ldr r2, [r3, #4]
    str r2, [r1, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D718:
    add r4, sp, #0x30
    add r2, sp, #0x48
    add r3, sp, #0x58
    mov r0, r4
    mov r1, r5
    bl _Z23CalcSegmentCircleHitPosPK8FieldPosS1_S1_lPS_
    cmp r0, #0
    bne L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D748
    mov r0, r5
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D73C:
    mov r1, r10
    bl _Z19CalcAngleBetweenPosPKvS0_
    b L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D9D4
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D748:
    ldr r0, [sp, #0xc]
    mov r1, r4
    mov r2, r5
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r6, r0
    ldr r0, [sp, #0xc]
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r6, r0
    bge L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D77C
    mov r0, r4
    b L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D73C
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D77C:
    mov r8, #0
    add r7, sp, #0x28
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D784:
    mov r0, r4
    add r1, r5, r8, lsl #4
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r1, r8, lsl #1
    strh r0, [r7, r1]
    add r8, r8, #1
    cmp r8, #3
    blt L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D784
    mov r0, r4
    mov r1, r10
    bl _Z19CalcAngleBetweenPosPKvS0_
    add r8, sp, #0x48
    add r7, sp, #0x58
    mov r0, r10
    mov r1, r5
    mov r2, r8
    mov r3, r7
    bl _Z23CalcRayRectIntersectionPK8FieldPosS1_PK9FieldRectPS_
    cmp r0, #0
    bne L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D8B8
    mov r9, #1
    mov r8, #0
    add r5, sp, #0x38
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D7E0:
    add r4, r8, #1
    add r7, r5, r8, lsl #4
    cmp r4, #3
    add r6, r8, #2
    subge r4, r4, #3
    cmp r6, #3
    mov r0, r7
    mov r1, r10
    subge r6, r6, #3
    bl _Z19CalcAngleBetweenPosPKvS0_
    add r1, r5, r4, lsl #4
    mov r4, r0
    mov r0, r7
    bl _Z19CalcAngleBetweenPosPKvS0_
    add r1, r5, r6, lsl #4
    mov r6, r0
    mov r0, r7
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r2, r0
    mov r1, r6
    mov r0, r4
    mov r3, r9
    str r9, [sp]
    bl _Z20IsAngleInSectorRangetttii
    cmp r0, #0
    bne L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D854
    add r8, r8, #1
    cmp r8, #2
    blt L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D7E0
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D854:
    add r0, r8, #1
    cmp r0, #3
    add r1, r8, #2
    subge r0, r0, #3
    cmp r1, #3
    subge r1, r1, #3
    mov r3, r1, lsl #1
    add r2, sp, #0x28
    mov r1, r0, lsl #1
    mov r0, r8, lsl #1
    ldrh r6, [r2, r1]
    mov r4, #1
    ldrh r5, [r2, r3]
    ldrh r0, [r2, r0]
    mov r1, r6
    mov r2, r5
    mov r3, r4
    str r4, [sp]
    bl _Z20IsAngleInSectorRangetttii
    cmp r0, #0
    movne r4, #0
    mov r0, r6
    mov r1, r5
    mov r2, r4
    b L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D9D0
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D8B8:
    mov r0, r4
    mov r1, r5
    mov r2, r8
    mov r3, r7
    bl _Z23CalcRayRectIntersectionPK8FieldPosS1_PK9FieldRectPS_
    cmp r0, #0
    bne L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D8FC
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D8D4:
    mov r0, r10
    mov r1, r4
    bl _Z19CalcAngleBetweenPosPKvS0_
    mov r5, r0
    ldr r0, [sp, #0xc]
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    str r0, [sp, #0x24]
    b L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D9D8
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D8FC:
    ldr r0, [sp, #0x40]
    sub r1, r6, r0
    ldr r0, [sp, #0x94]
    cmp r1, r0
    ble L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D914
    b L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D8D4
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D914:
    mov r5, #0
    str r5, [sp, #0x20]
    mov r8, r5
    add r4, sp, #0x28
    mov r11, #1
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D928:
    add r0, r8, #1
    cmp r0, #3
    subge r0, r0, #3
    add r1, r8, #2
    cmp r1, #3
    mov r0, r0, lsl #1
    subge r1, r1, #3
    ldrh r6, [r4, r0]
    mov r0, r1, lsl #1
    mov r1, r8, lsl #1
    ldrh r7, [r4, r1]
    ldrh r0, [r4, r0]
    mov r1, r6
    mov r3, r11
    mov r2, r7
    str r11, [sp]
    bl _Z20IsAngleInSectorRangetttii
    cmp r0, #0
    mov r9, r11
    movne r9, #0
    mov r0, r7
    mov r1, r6
    mov r2, r9
    bl _Z19CalcSignedAngleDifftti
    cmp r0, r5
    strhi r8, [sp, #0x20]
    add r8, r8, #1
    movhi r5, r0
    strhi r9, [sp, #0x1c]
    cmp r8, #3
    blt L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D928
    ldr r0, [sp, #0x20]
    add r2, sp, #0x28
    add r1, r0, #1
    ldr r0, [sp, #0x20]
    cmp r1, #3
    subge r1, r1, #3
    mov r0, r0, lsl #1
    mov r1, r1, lsl #1
    ldrh r0, [r2, r0]
    ldrh r1, [r2, r1]
    ldr r2, [sp, #0x1c]
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D9D0:
    bl _Z17CalcMidpointAnglett
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D9D4:
    mov r5, r0
L__ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll__0214D9D8:
    ldr r1, [sp, #0x24]
    ldr r0, [sp, #0x94]
    ldr r2, =FX_SinCosTable_
    cmp r1, r0
    ldrlt r0, [sp, #0x24]
    mov r1, #0
    strlt r0, [sp, #0x94]
    mov r0, r5, asr #4
    mov r4, r0, lsl #1
    add r0, r4, #1
    mov r0, r0, lsl #1
    ldrsh r3, [r2, r0]
    mov r0, r4, lsl #1
    ldrsh r2, [r2, r0]
    ldr r0, [sp, #0x94]
    smull r0, r4, r3, r0
    adds r5, r0, #0x800
    ldr r0, [sp, #0x94]
    adc r4, r4, r1
    smull r0, r3, r2, r0
    adds r2, r0, #0x800
    mov r0, r5, lsr #0xc
    ldr r5, [r10]
    orr r0, r0, r4, lsl #20
    add r4, r5, r0
    ldr r0, [sp, #0x14]
    str r4, [r0]
    adc r0, r3, r1
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    ldr r2, [r10, #4]
    ldr r0, [sp, #0x14]
    add r4, r2, r1
    mov r3, r0
    ldr r2, [sp, #0x18]
    mov r1, r10
    str r4, [r3, #4]
    bl _Z21ClampPosToFieldRectExP8FieldPosPK9FieldRecti
    ldr r0, [sp, #0x10]
    bl _Z16GetUnitPitchSideP4Unit
    mov r4, r0
    ldr r0, [sp, #0x10]
    bl _Z16IsUnitBallHolderP4Unit
    str r0, [sp]
    ldr r1, [sp, #0x14]
    ldr r0, [sp, #0xc]
    mov r2, r10
    mov r3, r4
    bl _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi
    mov r0, #1
    add sp, sp, #0x68
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState(void) {}
#else
extern "C" asm void _ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    mov r10, r0
    mov r9, r1
    mov r5, r2
    ldr r4, =gBall
    bl _ZN9CUtilGame21isMatchStoppedOrEventEv
    cmp r0, #0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB00
    cmp r9, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB00
    ldrsh r0, [r9, #0x94]
    ldr r1, [r4, #0x4c]
    cmp r1, r0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB0C
    ldrb r0, [r4, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB0C
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB00:
    add sp, sp, #0x18
    mov r0, #9
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB0C:
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB34
    ldr r0, [r4, #0x48]
    add sp, sp, #0x18
    cmp r0, #0
    movge r0, #9
    movlt r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DB34:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDC4
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDC4
    mov r0, r10
    mov r1, r9
    mov r2, r5
    bl _ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState
    mov r5, r0
    mov r6, #0
    mov r0, r10
    str r6, [sp, #4]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r7, r0
    mov r0, r9
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC2C
    ldrb r0, [r4, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, r6
    cmp r0, #0
    cmpne r7, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC2C
    ldrb r0, [r7, #0xf]
    tst r0, #0x40
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC2C
    ldrb r0, [r7, #0xf]
    tst r0, #0x10
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DBF8
    ldrb r0, [r4, #0x5f]
    tst r0, #0x40
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC2C
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DBF8:
    ldr r0, [r9, #0x84]
    ldr r1, [r0, #4]
    mov r0, r10
    str r1, [sp]
    ldr r3, [r9, #0x84]
    ldmia r4, {r1, r2}
    ldr r3, [r3]
    bl _ZN9CUtilGame19calcApproxCoordDistEllll
    mov r6, r0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16getUnitPassRangeEP4Unit
    str r0, [sp, #4]
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC2C:
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r8, r0
    ldrsh r1, [r8, #8]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r1, [r4, #0x58]
    cmp r1, #4
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC58
    cmp r1, #5
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DCF4
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC58:
    ldrb r1, [r0, #0x13]
    tst r1, #6
    movne r1, #1
    moveq r1, #0
    cmp r1, #1
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC88
    ldrb r0, [r0, #0x13]
    tst r0, #8
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DCF4
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DC88:
    ldr r0, =gUtilGame
    mov r1, #1
    ldr r0, [r0]
    bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
    ldrb r0, [r0, #0x29]
    mov r0, r0, lsl #0x18
    mov r0, r0, lsr #0x1c
    cmp r0, #2
    cmpne r0, #5
    moveq r11, #1
    movne r11, #0
    mov r0, r9
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    cmpeq r11, #1
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DCF4
    ldrb r0, [r8, #0xf]
    tst r0, #0x40
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    ldreqb r1, [r8, #0xf]
    addeq sp, sp, #0x18
    moveq r0, #0xb
    orreq r1, r1, #0x40
    streqb r1, [r8, #0xf]
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DCF4:
    cmp r6, #0
    ldrne r0, [sp, #4]
    cmpne r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DD20
    cmp r6, r0
    ldrleb r1, [r7, #0xf]
    addle sp, sp, #0x18
    movle r0, #0xb
    orrle r1, r1, #0x40
    strleb r1, [r7, #0xf]
    ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DD20:
    mov r0, r10
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDA4
    ldr r2, [r4, #4]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDA4
    cmp r5, #0
    cmpne r5, #6
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDA4
    ldr r0, [r9, #0x84]
    ldr r2, [r4, #0x10]
    ldr r0, [r0, #4]
    ldr r1, [r4, #4]
    sub r0, r0, r2
    sub r1, r1, r2
    bl FX_Div
    ldr r1, [r9, #0x84]
    ldr r1, [r1, #4]
    str r1, [r4, #4]
    ldr r1, [r4]
    ldr r3, [r4, #0xc]
    sub r1, r1, r3
    smull r2, r1, r0, r1
    adds r2, r2, #0x800
    adc r0, r1, #0
    mov r1, r2, lsr #0xc
    orr r1, r1, r0, lsl #20
    add r0, r3, r1
    str r0, [r4]
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDA4:
    cmp r5, #0
    cmpne r5, #6
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDB8
    mov r0, r9
    bl _ZN4Unit14clearWaypointsEv
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDB8:
    add sp, sp, #0x18
    mov r0, r5
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DDC4:
    ldr r7, [r4, #0x10]
    ldr r6, [r4, #0xc]
    ldmia r4, {r8, r11}
    mov r5, #0
    add r1, sp, #8
    mov r0, r10
    mov r2, r9
    mov r3, r5
    str r6, [sp, #8]
    str r7, [sp, #0xc]
    str r8, [sp, #0x10]
    str r11, [sp, #0x14]
    bl _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
    cmp r0, #0
    addeq sp, sp, #0x18
    moveq r0, #9
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r4, #0x30]
    cmp r0, #0x10000
    addgt sp, sp, #0x18
    movgt r0, #9
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r4, #0x5c]
    cmp r0, #0
    movne r5, #1
    cmp r5, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DE44
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame20findAntiShootBlockerEP4Unit
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DE44:
    ldrsh r1, [r9, #0x94]
    ldr r0, [r4, #0x4c]
    bl _Z10IsSameTeamii
    cmp r0, #0
    ldreqb r0, [r4, #0x5a]
    cmpeq r0, #0
    bne L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DEA0
    ldr r0, [r4, #0x3c]
    cmp r0, #0x800
    ble L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DEA0
    ldr r0, [r10, #0x5b8]
    ldr r1, [r4, #0x44]
    rsb r0, r0, r0, lsl #4
    cmp r1, r0
    bge L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DEA0
    ldrb r0, [r4, #0x5f]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, #9
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DEA0:
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    ldrb r1, [r4, #0x5b]
    mov r5, r0
    mov r6, #0x28
    tst r1, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    ldrb r0, [r4, #0x58]
    movne r6, #0
    cmp r0, #9
    ldrb r0, [r4, #0x5a]
    subeq r6, r6, #0x32
    cmp r0, #0
    ldr r0, [r4, #0x4c]
    subne r6, r6, #0xa
    cmp r0, #0
    bge L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF04
    mov r0, r10
    mov r2, r9
    mov r1, #2
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    add r0, r0, #0x1e
    b L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF48
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF04:
    ldrsh r1, [r9, #0x94]
    bl _Z10IsSameTeamii
    cmp r0, #0
    mov r0, r10
    mov r1, #2
    mov r2, r9
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF2C
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    add r0, r0, #0x19
    b L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF48
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF2C:
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    mov r4, r0
    mov r0, r10
    mov r2, r9
    mov r1, #3
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    add r0, r4, r0
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF48:
    add r5, r5, r0
    cmp r5, r6
    ble L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DFC4
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame21getUnitTeamBasePosPtrEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF7C
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    addeq sp, sp, #0x18
    moveq r0, #5
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DF7C:
    mov r0, r9
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DFB8
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    cmp r0, #0x28
    bhs L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DFB8
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24calcUnitSprintSpeedBonusEP4Unit
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DFB8:
    add sp, sp, #0x18
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState__0214DFC4:
    mov r0, #2
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22evaluateBallTrapResultEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame22evaluateBallTrapResultEP4Uniti(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x10
    mov r6, r0
    ldr r3, [r6, #0x5b8]
    movs r5, r1
    mov r4, #9
    addeq sp, sp, #0x10
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r1, =gBall
    ldrsh r0, [r5, #0x94]
    ldr r2, [r1, #0x4c]
    cmp r2, r0
    bne L__ZN9CUtilGame22evaluateBallTrapResultEP4Uniti__0214E030
    mov r0, #0xa
    mul r0, r3, r0
    ldr r1, [r1, #0x44]
    cmp r1, r0
    addlt sp, sp, #0x10
    movlt r0, r4
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame22evaluateBallTrapResultEP4Uniti__0214E030:
    ldr r7, =gBall
    add r1, sp, #0
    ldr lr, [r7, #0x10]
    ldr r12, [r7, #0xc]
    ldmia r7, {r8, r9}
    mov r0, r6
    mov r2, r5
    mov r3, #0
    str r12, [sp]
    str lr, [sp, #4]
    str r8, [sp, #8]
    str r9, [sp, #0xc]
    bl _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
    cmp r0, #0
    addeq sp, sp, #0x10
    moveq r0, r4
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r0, [r7, #0x30]
    cmp r0, #0x10000
    addgt sp, sp, #0x10
    movgt r0, r4
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r5
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame20getUnitOffensePosPtrEi
    cmp r0, #0
    bne L__ZN9CUtilGame22evaluateBallTrapResultEP4Uniti__0214E0B4
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    moveq r4, #5
    beq L__ZN9CUtilGame22evaluateBallTrapResultEP4Uniti__0214E0B8
L__ZN9CUtilGame22evaluateBallTrapResultEP4Uniti__0214E0B4:
    mov r4, #0
L__ZN9CUtilGame22evaluateBallTrapResultEP4Uniti__0214E0B8:
    mov r0, r4
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState(void) {}
#else
extern "C" asm void _ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r9, r1
    mov r4, #0
    mov r10, r0
    mov r0, r9
    mov r11, r2
    str r4, [sp, #8]
    mov r5, r4
    mov r6, r4
    str r4, [sp, #4]
    mov r7, r4
    mov r8, r4
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x1d
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E118
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x20
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E120
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E118:
    mov r0, #1
    str r0, [sp, #4]
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E120:
    ldr r0, =gBall
    ldrb r0, [r0, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E230
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r4, r0
    ldrsh r1, [r4, #8]
    ldr r0, =0x000001F6
    cmp r1, r0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E174
    mov r0, r10
    mov r1, r9
    mov r2, r4
    mov r3, r11
    bl _ZN9CUtilGame23getShootBlockActionTypeEP4UnitP11ShootRecord
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E174:
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    str r0, [sp, #8]
    ldrsh r1, [r4, #8]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r5, r0
    ldrsh r1, [r4, #0xa]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r6, r0
    ldr r0, [sp, #8]
    bl _ZN4Unit19getFieldActionParamEv
    mov r7, r0
    ldrsh r1, [r4, #8]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    add r7, r7, r0
    mov r0, r9
    bl _ZN4Unit19getFieldActionParamEv
    mov r8, r0
    ldrsh r1, [r4, #0xa]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink22getCommandActionOffsetEi
    add r8, r8, r0
    cmp r6, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E230
    ldrb r0, [r6]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E210
    ldrb r0, [r6]
    cmp r0, #7
    movne r2, #0
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E210:
    cmp r2, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E224
    ldrb r0, [r6]
    cmp r0, #8
    movne r1, #0
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E224:
    cmp r1, #0
    movne r0, #2
    strne r0, [sp, #4]
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E230:
    ldr r0, =gBall
    add r1, sp, #0xc
    ldmia r0, {r2, r3}
    str r3, [sp, #0x18]
    ldr r3, [r0, #0x10]
    str r2, [sp, #0x14]
    ldr r2, [r0, #0xc]
    str r3, [sp, #0x10]
    str r2, [sp, #0xc]
    ldr r3, [sp, #4]
    mov r0, r10
    mov r2, r9
    bl _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
    cmp r0, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E37C
    ldr r0, =gBall
    ldrb r0, [r0, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E370
    add r1, sp, #0xc
    mov r0, r10
    mov r2, r9
    mov r3, #3
    bl _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
    cmp r0, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E370
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E370
    cmp r5, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E334
    ldrb r0, [r5]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E2F8
    ldrb r0, [r5]
    cmp r0, #7
    movne r2, #0
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E2F8:
    cmp r2, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E30C
    ldrb r0, [r5]
    cmp r0, #8
    movne r1, #0
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E30C:
    cmp r1, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E334
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x1e
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E37C
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x31
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E37C
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E334:
    cmp r7, r8
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E37C
    cmp r5, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E364
    ldrb r0, [r5]
    cmp r0, #7
    moveq r0, #1
    movne r0, #0
    cmp r0, #0
    addne sp, sp, #0x1c
    movne r0, #7
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E364:
    add sp, sp, #0x1c
    mov r0, #8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E370:
    add sp, sp, #0x1c
    mov r0, #9
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E37C:
    cmp r6, #0
    ldr r0, =gBall
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E3D0
    ldrsh r0, [r4, #0xa]
    cmp r0, #0x1e
    ldreqsh r0, [r4, #8]
    cmpeq r0, #0x15
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E3B4
    ldr r0, =gBall
    ldr r0, [r0, #0x30]
    cmp r0, #0x10000
    addgt sp, sp, #0x1c
    movgt r0, #9
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E3B4:
    ldr r0, =gBall
    ldr r0, [r0, #0x30]
    cmp r0, #0x1e000
    ble L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E3FC
    add sp, sp, #0x1c
    mov r0, #9
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E3D0:
    ldrb r0, [r0, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    ldrne r0, =gBall
    ldrne r0, [r0, #0x30]
    cmpne r0, #0x10000
    addgt sp, sp, #0x1c
    movgt r0, #9
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E3FC:
    ldr r0, =gBall
    ldrb r0, [r0, #0x58]
    cmp r0, #9
    addeq sp, sp, #0x1c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E438
    cmp r8, r7
    ble L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E470
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E438:
    cmp r6, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E464
    ldrb r0, [r6, #0x12]
    mov r1, #1
    cmp r0, #1
    cmpne r0, #2
    movne r1, #0
    cmp r1, #0
    addne sp, sp, #0x1c
    movne r0, #6
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E464:
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E470:
    cmp r7, r8
    ble L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E4C0
    cmp r5, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E498
    ldrb r0, [r5]
    cmp r0, #7
    moveq r0, #1
    movne r0, #0
    cmp r0, #0
    bne L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E4A8
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E498:
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x1d
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E4B4
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E4A8:
    add sp, sp, #0x1c
    mov r0, #7
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E4B4:
    add sp, sp, #0x1c
    mov r0, #8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E4C0:
    ldr r0, =gBall
    ldrb r0, [r0, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E528
    ldr r2, [sp, #8]
    mov r0, r10
    mov r1, r9
    mov r3, r4
    str r11, [sp]
    bl _ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord
    mov r5, r0
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    ldrsb r0, [r4, #0xd]
    bl _Z7GetUniti
    cmp r5, #7
    cmpne r5, #8
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E51C
    cmp r5, #6
    cmpne r5, #0
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E51C:
    add sp, sp, #0x1c
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E528:
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r4, r0
    mov r0, r10
    mov r2, r9
    mov r1, #3
    bl _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
    add r0, r4, r0
    cmp r0, #0x19
    addgt sp, sp, #0x1c
    movgt r0, #0
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r0, #0xf
    addgt sp, sp, #0x1c
    movgt r0, #2
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r5, #0
    beq L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E590
    ldrb r0, [r5]
    cmp r0, #7
    moveq r0, #1
    movne r0, #0
    cmp r0, #0
    addne sp, sp, #0x1c
    movne r0, #7
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState__0214E590:
    mov r0, #8
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord(void) {}
#else
extern "C" asm void _ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    mov r6, r3
    mov r8, r1
    ldrsh r1, [r6, #8]
    ldr r10, =gLogicThink
    mov r9, r0
    mov r0, r10
    mov r11, #0
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r4, r0
    mov r0, r9
    mov r1, #1
    bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
    mov r5, r0
    ldrb r2, [r5, #0x29]
    mov r0, r9
    mov r1, #2
    mov r2, r2, lsl #0x18
    mov r7, r2, lsr #0x1c
    bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
    ldrb r1, [r0, #0x29]
    cmp r7, #5
    mov r1, r1, lsl #0x18
    mov r1, r1, lsr #0x1c
    cmpeq r1, #5
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E674
    ldrsh r7, [r0, #0x22]
    ldrsh r1, [r0, #0x26]
    ldrsh r5, [r5, #0x22]
    mov r0, r10
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r4, r0
    mov r0, r10
    mov r1, r7
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r7, r0
    mov r0, r10
    mov r1, r5
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrsb r1, [r4, #6]
    ldrsb r2, [r7, #6]
    ldrsb r3, [r0, #6]
    cmp r1, r2
    ble L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E664
    cmp r1, r3
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E6B0
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E664:
    cmp r2, r1
    cmpgt r2, r3
    movgt r4, r7
    b L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E6AC
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E674:
    cmp r7, #5
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E6B0
    ldr r10, =gLogicThink
    ldrsh r7, [r5, #0x22]
    ldrsh r1, [r5, #0x26]
    mov r0, r10
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r4, r0
    mov r0, r10
    mov r1, r7
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrsb r2, [r4, #6]
    ldrsb r1, [r0, #6]
    cmp r2, r1
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E6AC:
    movle r4, r0
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E6B0:
    ldrsh r1, [r6, #0xa]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r5, r0
    ldrsb r0, [r6, #0xc]
    bl _Z7GetUniti
    mov r7, r0
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E7AC
    mov r0, r8
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E7AC
    mov r0, r8
    bl _ZN4Unit8getLevelEv
    mov r10, r0
    mov r0, r7
    bl _ZN4Unit8getLevelEv
    sub r0, r10, r0
    mvn r10, #0
    cmp r0, #0x14
    movgt r10, #0x5a
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760
    cmp r0, #0x12
    movgt r10, #0x32
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760
    cmp r0, #0x10
    movgt r10, #0x28
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760
    cmp r0, #0xe
    movgt r10, #0x1e
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760
    cmp r0, #0xc
    movgt r10, #0x14
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760
    cmp r0, #0xa
    movgt r10, #0xa
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760
    cmp r0, #8
    movgt r10, #8
    bgt L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760
    cmp r0, #6
    movgt r10, #5
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E760:
    cmn r10, #1
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E77C
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r11, #1
    cmp r0, r10
    movhs r11, #0
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E77C:
    cmp r11, #0
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E7AC
    ldrb r0, [r5, #0x12]
    mov r1, #1
    add sp, sp, #0x10
    cmp r0, #1
    cmpne r0, #2
    movne r1, #0
    mov r0, #6
    cmp r1, #0
    moveq r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E7AC:
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E87C
    mov r0, r7
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E87C
    mov r0, r7
    bl _ZN4Unit8getLevelEv
    mov r10, r0
    mov r0, r8
    bl _ZN4Unit8getLevelEv
    sub r0, r10, r0
    mvn r10, #0
    cmp r0, #0x14
    movge r10, #0x5a
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840
    cmp r0, #0x12
    movge r10, #0x32
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840
    cmp r0, #0x10
    movge r10, #0x28
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840
    cmp r0, #0xe
    movge r10, #0x1e
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840
    cmp r0, #0xc
    movge r10, #0x14
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840
    cmp r0, #0xa
    movge r10, #0xa
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840
    cmp r0, #8
    movge r10, #8
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840
    cmp r0, #6
    movge r10, #5
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E840:
    cmn r10, #1
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E85C
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r11, #1
    cmp r0, r10
    movhs r11, #0
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E85C:
    cmp r11, #0
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E87C
    ldrb r0, [r4]
    add sp, sp, #0x10
    cmp r0, #7
    moveq r0, #7
    movne r0, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E87C:
    ldrb r0, [r6, #0x12]
    mov r1, #0
    mov r3, #4
    cmp r0, #0
    subne r1, r0, #1
    ldrb r0, [r4]
    add r0, r0, #0xfb
    and r0, r0, #0xff
    cmp r0, #3
    movls r0, #1
    movhi r0, #0
    cmp r0, #0
    movne r3, #9
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E8E4
    ldrb r0, [r6, #0xf]
    tst r0, #1
    movne r2, #1
    moveq r2, #0
    cmp r2, #0
    movne r3, #6
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E8E4
    tst r0, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    movne r3, #5
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E8E4:
    str r1, [sp]
    mov r0, #0
    stmib sp, {r0, r8}
    mov r6, #0
    mov r0, r9
    mov r1, r7
    mov r2, r4
    str r6, [sp, #0xc]
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    mov r6, r0
    mov r0, r9
    bl _ZN9CUtilGame18getShootChainBonusEv
    mul r1, r6, r0
    ldr r11, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r10, r11, r1
    mov r1, #0
    add r10, r0, r10, asr #5
    mov r0, r9
    mov r2, r1
    bl _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo
    mov r0, r9
    mov r1, #1
    add r6, r6, r10
    bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
    ldrb r2, [r0, #0x29]
    mov r0, r9
    mov r1, #2
    mov r2, r2, lsl #0x18
    mov r10, r2, lsr #0x1c
    bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
    ldrb r0, [r0, #0x29]
    cmp r10, #5
    mov r0, r0, lsl #0x18
    mov r0, r0, lsr #0x1c
    cmpeq r0, #5
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E9C0
    ldr r10, =gConfig
    ldr r1, =gMatchScHoseiPerStrA
    mov r0, r10
    bl _ZN7CConfig8getParamEPKc
    mul r1, r6, r0
    mov r0, r1, lsr #0x1f
    smull r1, r2, r11, r1
    add r2, r0, r2, asr #5
    ldr r1, =gMatchScHoseiPerStrB
    mov r0, r10
    add r6, r6, r2
    bl _ZN7CConfig8getParamEPKc
    mul r1, r6, r0
    smull r0, r2, r11, r1
    mov r0, r1, lsr #0x1f
    add r2, r0, r2, asr #5
    add r6, r6, r2
    b L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E9EC
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E9C0:
    cmp r10, #5
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E9EC
    ldr r0, =gConfig
    ldr r1, =gMatchScHoseiPerStrC
    bl _ZN7CConfig8getParamEPKc
    mul r1, r6, r0
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    add r3, r0, r3, asr #5
    add r6, r6, r3
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214E9EC:
    ldrb r0, [r5]
    mov r10, #0
    add r0, r0, #0xfb
    and r0, r0, #0xff
    cmp r0, #3
    movls r0, #1
    movhi r0, r10
    cmp r0, #0
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA30
    str r10, [sp]
    str r10, [sp, #4]
    str r7, [sp, #8]
    mov r0, r9
    mov r1, r8
    mov r2, r5
    mov r3, #0xa
    b L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA9C
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA30:
    mov r0, r8
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x1e
    beq L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA50
    mov r0, r8
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x31
    bne L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA64
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA50:
    str r10, [sp]
    str r10, [sp, #4]
    str r7, [sp, #8]
    mov r0, r9
    b L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA80
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA64:
    ldr r0, [sp, #0x38]
    str r10, [sp]
    str r10, [sp, #4]
    cmp r0, #0x6000
    str r7, [sp, #8]
    mov r0, r9
    bge L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA90
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA80:
    mov r1, r8
    mov r2, r5
    mov r3, #7
    b L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA9C
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA90:
    mov r1, r8
    mov r2, r5
    mov r3, #8
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EA9C:
    str r10, [sp, #0xc]
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    cmp r6, r0
    ble L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EAC4
    ldrb r0, [r4]
    add sp, sp, #0x10
    cmp r0, #7
    moveq r0, #7
    movne r0, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord__0214EAC4:
    ldrb r0, [r5, #0x12]
    mov r1, #1
    cmp r0, #1
    cmpne r0, #2
    movne r1, #0
    mov r0, #6
    cmp r1, #0
    moveq r0, #0
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
int CUtilGame::getShootBlockActionType(Unit *unit, ShootRecord *rec)
{
    fx32 *pos = *(fx32 **)((u8 *)unit + 0x84);
    fx32 ballDist = MATH_ABS(gBall.pos.y - gBall.prevPos.y);
    fx32 unitDist = MATH_ABS(pos[1] - gBall.pos.y);
    if (ballDist < unitDist)
    {
        return 9;
    }
    return rec->isFirstShootStep() == 1 ? 8 : 0;
}
#else
asm int CUtilGame::getShootBlockActionType(Unit *unit, ShootRecord *rec)
{
    stmfd sp!, {r3, lr}
    ldr r12, =gBall
    ldr r1, [r1, #0x84]
    ldr r3, [r12, #4]
    ldr r0, [r12, #0x10]
    ldr r1, [r1, #4]
    subs r3, r3, r0
    ldr r0, [r12, #4]
    rsbmi r3, r3, #0
    subs r0, r1, r0
    rsbmi r0, r0, #0
    cmp r3, r0
    movlt r0, #9
    ldmltfd sp!, {r3, pc}
    mov r0, r2
    bl _ZN11ShootRecord16isFirstShootStepEv
    cmp r0, #1
    moveq r0, #8
    movne r0, #0
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20findAntiShootBlockerEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame20findAntiShootBlockerEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r1
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    movs r4, r0
    moveq r0, #9
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldrsh r1, [r4, #8]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r5, r0
    ldrsb r0, [r4, #0xc]
    bl _Z7GetUniti
    ldr r1, =gBall
    ldrb r1, [r1, #0x5b]
    tst r1, #1
    movne r1, #1
    moveq r1, #0
    cmp r1, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    cmp r0, #0
    beq L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EBD8
    mov r1, r6
    bl _Z16AreUnitsSameTeamP4UnitS0_
    cmp r0, #0
    beq L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EBD8
    ldr r0, =gBall
    ldrb r0, [r0, #0x5a]
    cmp r0, #0
    bne L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EC28
    mov r0, #9
    ldmfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EBD8:
    ldrb r0, [r5]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EC08
    ldrb r0, [r5]
    cmp r0, #7
    movne r2, #0
L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EC08:
    cmp r2, #0
    bne L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EC1C
    ldrb r0, [r5]
    cmp r0, #8
    movne r1, #0
L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EC1C:
    cmp r1, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame20findAntiShootBlockerEP4Unit__0214EC28:
    ldr r0, =gBall
    ldrb r0, [r0, #0x5a]
    cmp r0, #0
    movne r0, #0
    moveq r0, #3
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

BOOL CUtilGame::canUseCommandInMatch(int cmdType)
{
    if (cmdType == 4 && this->isCutsceneActive())
    {
        return FALSE;
    }
    u8 *cfg = (u8 *)gLogicThink.getMatchRuleConfig();
    return cfg[0x1C] != 0;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26getTeamFormationPowerBonusEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame26getTeamFormationPowerBonusEi(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldr r1, =gGameData
    mov r5, r0
    ldrb r0, [r1, #0x9a]
    mov r4, r2
    mov r1, #1
    cmp r3, r0
    movne r1, #0
    mov r0, r5
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    subs r4, r0, r4
    mov r0, r5
    rsbmi r4, r4, #0
    bl _ZN9CUtilGame16getHomePassRangeEv
    cmp r4, r0
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

BOOL CUtilGame::isCoordInGoalArea(fx32 x, fx32 y, int sideIdx)
{
    const FieldRect *area;
    if (sideIdx == 0)
    {
        area = &gGoalAreaHome;
        if (y < area->minZ)
        {
            return FALSE;
        }
    }
    else
    {
        area = &gGoalAreaAway;
        if (y > area->maxZ)
        {
            return FALSE;
        }
    }
    if (x < area->minX || x > area->maxX)
    {
        return FALSE;
    }
    return TRUE;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli(void) {}
#else
extern "C" asm void _ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x10
    mov r7, r1
    mov r6, r2
    ldr r2, [r6]
    ldr r0, [r7]
    cmp r0, r2
    bge L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214ED64
    ldr r1, [r7, #8]
    cmp r1, r2
    blt L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDA8
L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214ED64:
    ldr r2, [r6, #8]
    cmp r0, r2
    ble L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214ED7C
    ldr r1, [r7, #8]
    cmp r1, r2
    bgt L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDA8
L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214ED7C:
    ldr r3, [r6, #4]
    ldr r1, [r7, #4]
    cmp r1, r3
    ldrlt r2, [r7, #0xc]
    cmplt r2, r3
    blt L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDA8
    ldr r3, [r6, #0xc]
    cmp r1, r3
    ldrgt r2, [r7, #0xc]
    cmpgt r2, r3
    ble L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDB4
L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDA8:
    add sp, sp, #0x10
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDB4:
    mov r2, r6
    bl _Z18IsCoordInFieldRectllPK9FieldRect
    cmp r0, #0
    bne L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDDC
    ldr r0, [r7, #8]
    ldr r1, [r7, #0xc]
    mov r2, r6
    bl _Z18IsCoordInFieldRectllPK9FieldRect
    cmp r0, #0
    beq L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDE8
L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDDC:
    add sp, sp, #0x10
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli__0214EDE8:
    add r5, sp, #0
    ldr r12, [r6, #8]
    ldmia r6, {r3, lr}
    mov r4, #0
    mov r0, r7
    mov r1, r5
    mov r2, r4
    str r3, [sp]
    str lr, [sp, #4]
    str r12, [sp, #8]
    str lr, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    addne sp, sp, #0x10
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    ldr lr, [r6, #0xc]
    ldr r12, [r6, #8]
    ldr r3, [r6]
    mov r0, r7
    mov r1, r5
    mov r2, r4
    str r3, [sp]
    str lr, [sp, #4]
    str r12, [sp, #8]
    str lr, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    addne sp, sp, #0x10
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r12, [r6]
    ldr lr, [r6, #0xc]
    ldr r3, [r6, #4]
    mov r0, r7
    mov r1, r5
    mov r2, r4
    str r12, [sp]
    str r3, [sp, #4]
    str r12, [sp, #8]
    str lr, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    addne sp, sp, #0x10
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r7
    ldmib r6, {r3, r12, lr}
    mov r1, r5
    mov r2, r4
    str r12, [sp]
    str r3, [sp, #4]
    str r12, [sp, #8]
    str lr, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame18triggerShootBattleEP4UnitS1_(void) {}
#else
extern "C" asm void _ZN9CUtilGame18triggerShootBattleEP4UnitS1_(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x10
    mov r6, r2
    mov r7, r1
    mov r4, #0x8000
    mov r1, r6
    mov r8, r0
    mov r9, r3
    mov r5, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    addne r4, r4, #0x4000
    movne r5, r4
    cmp r9, #2
    moveq r4, #0x40000
    beq L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
    cmp r9, #1
    moveq r4, #0x10000
    beq L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
    cmp r9, #3
    moveq r4, #0x20000
    moveq r5, #0x1000
    beq L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    bne L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
    mov r0, r8
    mov r1, r6
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
    ldr r9, =gBall
    ldr r0, [r9, #0x48]
    cmn r0, #1
    bgt L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
    ldrb r1, [r9, #0x58]
    mov r0, r8
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EF9C
    ldrb r1, [r9, #0x58]
    mov r0, r8
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
    mov r0, r8
    mov r1, r9
    bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
    cmp r0, #0
    bne L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0
L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EF9C:
    mov r4, #0x18000
L__ZN9CUtilGame18triggerShootBattleEP4UnitS1___0214EFA0:
    ldr r3, [r6, #0x84]
    add r2, sp, #0
    ldr r1, [r3]
    mov r0, r8
    sub r1, r1, r4
    str r1, [sp]
    ldr r6, [r3, #4]
    mov r1, r7
    sub r6, r6, r5
    str r6, [sp, #4]
    ldr r6, [r3]
    add r4, r4, r6
    str r4, [sp, #8]
    ldr r3, [r3, #4]
    add r3, r5, r3
    str r3, [sp, #0xc]
    bl _ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1_(void) {}
#else
extern "C" asm void _ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1_(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r7, r1
    mov r6, r2
    mov r8, r0
    ldrsh r0, [r7, #0x94]
    ldrsh r1, [r6, #0x94]
    mov r5, r3
    bl _Z10IsSameTeamii
    ldr r2, [r7, #0x84]
    ldr r1, [r6, #0x84]
    cmp r0, #0
    mov r4, #1
    ldrb r9, [r2, #0x1d]
    ldrb r10, [r1, #0x1d]
    moveq r4, #0
    mov r0, r7
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r9, #7
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r10, #7
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r8
    mov r1, r9
    bl _ZN9CUtilGame18isShootActionStateEi
    cmp r0, #0
    beq L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F088
    mov r0, r8
    mov r1, r10
    bl _ZN9CUtilGame18isShootActionStateEi
    cmp r0, #0
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F088:
    mov r0, r8
    mov r1, r10
    bl _ZN9CUtilGame18isShootActionStateEi
    cmp r0, #0
    beq L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F0B4
    mov r0, r8
    mov r1, r9
    bl _ZN9CUtilGame18isShootActionStateEi
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F0B4:
    mov r0, r7
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r8
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F0E8
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F0E8:
    mov r0, r6
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r8
    bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
    cmp r0, #0
    beq L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F11C
    mov r0, r8
    mov r1, r6
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F11C:
    mov r0, r7
    bl _ZN4Unit19getFieldActionParamEv
    mov r9, r0
    mov r0, r6
    bl _ZN4Unit19getFieldActionParamEv
    cmp r9, r0
    movgt r0, #1
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r6
    bl _ZN4Unit19getFieldActionParamEv
    mov r9, r0
    mov r0, r7
    bl _ZN4Unit19getFieldActionParamEv
    cmp r9, r0
    movgt r0, #0
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    cmp r4, #0
    beq L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F17C
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F17C:
    cmp r4, #0
    beq L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F19C
    mov r0, r8
    mov r1, r6
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F19C:
    mov r0, r7
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r6
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r6
    bl _ZN4Unit12getCurrentStEv
    mov r4, r0
    mov r0, r7
    bl _ZN4Unit12getCurrentStEv
    cmp r4, r0
    movgt r0, #0
    ldmgtfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, r6
    bl _ZN4Unit12getCurrentStEv
    mov r4, r0
    mov r0, r7
    bl _ZN4Unit12getCurrentStEv
    cmp r4, r0
    movlt r0, #1
    ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    cmp r0, #0x32
    movlo r4, #0
    movhs r7, r6
    movhs r4, #1
    cmp r5, #0
    beq L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F238
    mov r0, r8
    mov r2, r7
    mov r1, #0x1d
    mov r3, #0
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv
L__ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1___0214F238:
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi(void) {}
#else
extern "C" asm void _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r5, r3
    mov r9, r0
    mov r0, r5
    mov r7, r1
    mov r6, r2
    bl _Z17GetTeamGoalBoundsi
    cmp r7, #0
    mov r8, r0
    cmpne r6, #0
    mov r4, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r9
    mov r1, r5
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldrb r0, [sp, #0x20]
    ldr r1, [r8, #8]
    ldr r3, [r8, #0xc]
    cmp r0, #0
    movne r4, #0x6000
    ldmia r8, {r0, r2}
    ldr r8, [r7]
    sub r0, r0, r4
    cmp r8, r0
    add r1, r1, r4
    sub r2, r2, r4
    add r3, r3, r4
    blt L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F2DC
    cmp r8, r1
    bgt L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F2DC
    ldr r4, [r7, #4]
    cmp r4, r2
    blt L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F2DC
    cmp r4, r3
    ble L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F2E4
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F2DC:
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F2E4:
    cmp r5, #0
    ldr r4, [r6, #4]
    bne L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F350
    cmp r4, r3
    ble L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F318
    sub r4, r3, #1
    add r2, r0, r1
    str r4, [r7, #4]
    ldr r3, [r6]
    add r2, r2, r2, lsr #31
    mov r4, #1
    cmp r3, r2, asr #1
    b L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F374
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F318:
    cmp r4, r2
    ble L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F340
    add r3, r0, r1
    ldr r4, [r6]
    add r3, r3, r3, lsr #31
    cmp r4, r3, asr #1
    movlt r4, #1
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F334:
    movge r4, #0
    sub r2, r2, #1
    b L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F3B0
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F340:
    ldr r3, [r6]
    mov r4, #1
    cmp r8, r3
    b L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F334
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F350:
    cmp r4, r2
    bge L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F37C
    add r3, r0, r1
    add r5, r2, #1
    ldr r4, [r6]
    add r2, r3, r3, lsr #31
    cmp r4, r2, asr #1
    str r5, [r7, #4]
    movlt r4, #1
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F374:
    movge r4, #0
    b L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F3B4
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F37C:
    cmp r4, r3
    bge L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F39C
    add r2, r0, r1
    ldr r4, [r6]
    add r2, r2, r2, lsr #31
    cmp r4, r2, asr #1
    movlt r4, #1
    b L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F3A8
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F39C:
    ldr r2, [r6]
    mov r4, #1
    cmp r8, r2
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F3A8:
    movge r4, #0
    add r2, r3, #1
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F3B0:
    str r2, [r7, #4]
L__ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi__0214F3B4:
    sub r0, r0, #1
    cmp r4, #0
    addeq r0, r1, #1
    str r0, [r7]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r4, r2
    mov r6, r0
    mov r7, #0
    mov r0, r4
    mov r5, r1
    mov r8, r7
    bl _ZN4Unit10getTeamIdxEv
    mov r9, r0
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    movne r0, r8
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame20canUseCommandInMatchEi
    cmp r0, #0
    moveq r0, r8
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    cmp r4, #0
    beq L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F430
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    cmp r0, #0
    beq L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F438
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F430:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F438:
    mov r0, #6
    mla r1, r9, r0, r6
    mov r2, r8
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F458
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F448:
    add r0, r1, r2
    ldrb r0, [r0, #0x355]
    add r2, r2, #1
    add r8, r8, r0
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F458:
    cmp r2, #6
    blt L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F448
    cmp r8, #0x63
    movge r0, #0
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    mov r0, #6
    mul r1, r9, r0
    add r0, r6, #0x49
    add r0, r0, #0x300
    add r2, r0, r1
    ldrb r0, [r2, r5]
    cmp r5, #5
    add r0, r0, #1
    strb r0, [r2, r5]
    addls pc, pc, r5, lsl #2
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F528
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F498:
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F4C8
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F50C
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F4B0
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F528
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F4B0
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F4B0
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F4B0:
    add r0, r6, r1
    add r0, r0, r5
    ldrb r0, [r0, #0x349]
    mov r8, #1
    cmp r0, #3
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F520
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F4C8:
    add r0, r6, r1
    add r1, r0, r5
    ldr r0, [r6, #0x370]
    ldrb r1, [r1, #0x349]
    add r0, r0, #3
    mov r8, #1
    cmp r1, r0
    movlt r8, #0
    cmp r8, #0
    beq L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F52C
    ldr r0, [r6, #0x370]
    add r0, r0, #1
    str r0, [r6, #0x370]
    cmp r0, #0x3e8
    movge r0, #0x3e8
    strge r0, [r6, #0x370]
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F52C
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F50C:
    add r0, r6, r1
    add r0, r0, r5
    ldrb r0, [r0, #0x349]
    mov r8, #1
    cmp r0, #1
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F520:
    movlo r8, #0
    b L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F52C
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F528:
    mov r8, #0
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F52C:
    cmp r8, #0
    beq L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F5A0
    mov r0, #6
    mul r2, r9, r0
    add r1, r6, r2
    add r0, r6, #0x55
    add r1, r1, r5
    add r0, r0, #0x300
    strb r7, [r1, #0x349]
    add r7, r0, r2
    ldrb r2, [r7, r5]
    mov r6, #7
    mov r0, r4
    add r3, r2, #1
    mov r1, r6
    mov r2, #0x1e
    strb r3, [r7, r5]
    bl _ZN4Unit13setFieldStateEht
    mov r0, r6
    bl _Z20NotifyMatchBallEventi
    bl _Z14GetUserTeamIdxv
    cmp r9, r0
    bne L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F5A0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    beq L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F5A0
    ldr r0, =gTeamTacticsTable
    bl _ZN4Unit15incrementStatA0Ev
L__ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit__0214F5A0:
    mov r0, r8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25triggerShootChainCutsceneEiiiii(void) {}
#else
extern "C" asm void _ZN9CUtilGame25triggerShootChainCutsceneEiiiii(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r10, r0
    ldr r0, =gLogicThink
    ldr r7, [sp, #0x2c]
    mov r9, r1
    mov r8, r2
    mov r11, r3
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    mov r4, r0
    mov r0, r10
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r4
    bl _ZN12SCommandInfo15isNotFlag200BitEv
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F620
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F620:
    add r0, r10, #0x300
    ldrsb r0, [r0, #0x32]
    cmp r0, #0
    movge r0, #0
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _Z7GetUniti
    mov r4, r0
    mov r0, r8
    bl _Z7GetUniti
    mov r5, r0
    ldr r0, [r10, #0x198]
    ldr r1, [r0]
    ldr r1, [r1, #0x1c]
    blx r1
    cmp r0, #0
    beq L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F6A8
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F6A8
    mov r0, r4
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame20countActiveTeamUnitsEi
    cmp r0, #7
    bgt L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F6B0
L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F6A8:
    mov r0, #1
    str r0, [sp, #0x28]
L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F6B0:
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    mov r6, r0
    cmp r5, #0
    ldrne r0, [r5, #0x84]
    mov r1, r6
    ldrne r0, [r0]
    add r2, r10, #0x74
    strne r0, [r10, #0x74]
    ldrne r0, [r5, #0x84]
    ldreq r0, [r4, #0x84]
    ldreq r0, [r0]
    streq r0, [r10, #0x74]
    ldreq r0, [r4, #0x84]
    ldr r0, [r0, #4]
    str r0, [r10, #0x78]
    mov r0, r10
    bl _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
    cmp r0, #0
    beq L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F708
    cmp r7, #2
    moveq r7, #3
L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F708:
    mov r0, r10
    mov r1, r6
    add r2, r10, #0x74
    bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F744
    mov r0, r6
    bl _Z15GetGoalAreaRecti
    cmp r7, #1
    bne L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F744
    cmp r6, #0
    ldreq r0, [r0, #4]
    streq r0, [r10, #0x78]
    ldrne r0, [r0, #0xc]
    strne r0, [r10, #0x78]
L__ZN9CUtilGame25triggerShootChainCutsceneEiiiii__0214F744:
    mov r0, r10
    mov r1, r11
    strb r9, [r10, #0x332]
    strb r8, [r10, #0x333]
    bl _ZN9CUtilGame17setSetPieceStateAEi
    ldr r1, [sp, #0x28]
    mov r0, r10
    bl _ZN9CUtilGame17setSetPieceStateBEi
    str r7, [r10, #0x340]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25calcShootChainDelayFramesEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame25calcShootChainDelayFramesEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    sub sp, sp, #0x10
    mov r4, #0
    str r4, [sp]
    str r4, [sp, #4]
    str r4, [sp, #8]
    mov r2, r4
    mov r3, #0x1f
    str r4, [sp, #0xc]
    mov r5, #0x1e
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    rsb r0, r0, #0x64
    muls r1, r5, r0
    addmi sp, sp, #0x10
    movmi r0, r4
    ldmmifd sp!, {r3, r4, r5, pc}
    ldr r2, =0x51EB851F
    mov r0, r1, lsr #0x1f
    smull r1, r3, r2, r1
    ldr r1, =0x00007FFF
    add r3, r0, r3, asr #5
    cmp r3, r1
    movgt r3, r1
    mov r0, r3, lsl #0x10
    mov r0, r0, asr #0x10
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25updateShootChainExecutionEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame25updateShootChainExecutionEv(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    mov r10, r0
    mov r9, r1
    mov r7, r2
    str r3, [sp, #0xc]
    mov r4, #0
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    addne sp, sp, #0x18
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r5, #1
    mov r0, r10
    mov r1, r9
    mov r3, r5
    strb r4, [r10, #0x345]
    strb r4, [r10, #0x346]
    sub r2, r4, #0x5000
    str r4, [sp]
    bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii
    mov r6, r0
    mov r0, r10
    bl _ZN9CUtilGame19clearAllUnitTargetsEv
    ldr r0, =gLogicThink
    ldrb r0, [r0, #0x887]
    cmp r0, #0
    ldrne r0, [r9, #0x84]
    cmpne r0, #0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214F8B0
    ldrh r0, [r0, #0x16]
    tst r0, #0x1000
    moveq r5, r4
    cmp r5, #0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214F8B0
    ldr r0, [r9, #0x84]
    ldr r1, [r0, #4]
    ldr r0, [r0]
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214F8B0
    mov r3, #1
    str r3, [sp]
    str r3, [sp, #4]
    ldrsh r1, [r9, #0x94]
    mov r0, r10
    sub r2, r3, #2
    bl _ZN9CUtilGame25triggerShootChainCutsceneEiiiii
    b L__ZN9CUtilGame25updateShootChainExecutionEv__0214F8C0
L__ZN9CUtilGame25updateShootChainExecutionEv__0214F8B0:
    cmp r7, #0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214F8C0
    mov r0, r10
    bl _ZN9CUtilGame22clearAllUnitFieldFlagsEv
L__ZN9CUtilGame25updateShootChainExecutionEv__0214F8C0:
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame25calcShootChainDelayFramesEP4Unit
    ldr r1, [r9, #0x88]
    mov r2, #0
    strh r0, [r1, #0x24]
    ldr r3, [r9, #0x88]
    mov r0, r9
    mov r1, #0x10
    strh r2, [r3, #0x2a]
    bl _ZN4Unit16removeFieldFlagsEt
    mov r0, r10
    mov r1, #0
    bl _ZN9CUtilGame23findNearestActiveKeeperEi
    mov r0, r10
    mov r1, #1
    bl _ZN9CUtilGame23findNearestActiveKeeperEi
    mov r0, r10
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    bne L__ZN9CUtilGame25updateShootChainExecutionEv__0214F954
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25updateShootChainExecutionEv__0214F954
    ldr r0, [r9, #0x84]
    cmp r0, #0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214F954
    ldrb r3, [r0, #0x1a]
    ldr r2, =g3DFieldSprite
    mov r0, #0
    str r0, [sp]
    ldr r0, [r2]
    mov r1, r9
    mov r2, #8
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
L__ZN9CUtilGame25updateShootChainExecutionEv__0214F954:
    mov r0, r10
    mov r3, r9
    mov r1, #4
    mov r2, #2
    bl _ZN9CUtilGame22triggerActionFlagUnitsEtmP4Unit
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r8, r0
    mov r7, #0
    add r11, sp, #0x10
    mvn r4, #0
    b L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA7C
L__ZN9CUtilGame25updateShootChainExecutionEv__0214F984:
    mov r0, r10
    mov r1, r8
    mov r2, r7
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r5, r0
    ldrnesh r1, [r5, #0x94]
    ldrnesh r0, [r9, #0x94]
    cmpne r1, r0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA78
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame14isUnitDefenderEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA78
    mov r0, r5
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA78
    mov r0, r10
    bl _ZN9CUtilGame15isTacticsActiveEv
    cmp r0, #0
    mov r3, #1
    movne r3, #0
    mov r0, r10
    mov r1, r5
    mov r2, r11
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    mov r0, r5
    bl _Z16GetUnitPitchSideP4Unit
    mov r3, r0
    ldr r2, [sp, #0x14]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    strne r6, [sp, #0x14]
    ldr r2, [sp, #0x14]
    mov r0, r10
    mov r1, r5
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA78
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA50
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    b L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA78
L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA50:
    str r11, [sp]
    mov r0, #0
    str r0, [sp, #4]
    mov r0, #0x32
    str r0, [sp, #8]
    mov r1, r5
    mov r0, r10
    mov r2, #0xe
    mov r3, r4
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA78:
    add r7, r7, #1
L__ZN9CUtilGame25updateShootChainExecutionEv__0214FA7C:
    cmp r7, #0xb
    blt L__ZN9CUtilGame25updateShootChainExecutionEv__0214F984
    ldrsh r1, [r9, #0x94]
    mov r0, r9
    mov r4, #0
    strb r1, [r10, #0x1a7]
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    mov r0, r10
    mov r1, r9
    bne L__ZN9CUtilGame25updateShootChainExecutionEv__0214FAB4
    mov r2, #1
    bl _ZN9CUtilGame20resetUnitThinkActionEP4Uniti
    b L__ZN9CUtilGame25updateShootChainExecutionEv__0214FB10
L__ZN9CUtilGame25updateShootChainExecutionEv__0214FAB4:
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    mov r0, r10
    mov r1, r9
    beq L__ZN9CUtilGame25updateShootChainExecutionEv__0214FAD4
    mov r2, #1
    bl _ZN9CUtilGame19releaseBallFromUnitEP4Uniti
    b L__ZN9CUtilGame25updateShootChainExecutionEv__0214FB10
L__ZN9CUtilGame25updateShootChainExecutionEv__0214FAD4:
    bl _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame25updateShootChainExecutionEv__0214FAF0
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    b L__ZN9CUtilGame25updateShootChainExecutionEv__0214FB10
L__ZN9CUtilGame25updateShootChainExecutionEv__0214FAF0:
    str r4, [sp]
    mov r2, #0x19
    str r4, [sp, #4]
    mov r0, r10
    mov r1, r9
    sub r3, r2, #0x1a
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
L__ZN9CUtilGame25updateShootChainExecutionEv__0214FB10:
    ldr r0, [sp, #0xc]
    cmp r0, #0
    addne sp, sp, #0x18
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    ldr r3, =gBall
    mov r0, r10
    mov r2, r9
    bl _ZN9CUtilGame26findNearestChasingTeammateEP4Unit
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19onFeverGaugeChangedEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame19onFeverGaugeChangedEii(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #4
    mov r9, r0
    mov r8, r1
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    ldr r1, =gBall
    mov r6, r0
    ldr r4, [r1, #0x48]
    mov r0, r9
    cmp r4, #0
    ldrlt r4, [r1, #0x4c]
    ldr r1, =gBall
    ldrb r1, [r1, #0x58]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    cmpne r6, #0
    mov r0, r9
    ldrnesb r4, [r6, #0xc]
    bl _ZN9CUtilGame16isCutsceneActiveEv
    mov r10, #5
    mov r7, r0
    mov r0, r9
    mov r1, r10
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r0, r9
    mov r1, r10
    bl _ZN9CUtilGame17setMatchPlayStateEh
    cmp r7, #0
    bne L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FBD0
    mov r0, r9
    mov r1, #1
    bl _ZN9CUtilGame10setPkPhaseEi
L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FBD0:
    cmp r8, #0
    mov r0, r9
    bne L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FBE4
    mov r1, #1
    b L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FBE8
L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FBE4:
    mov r1, #0
L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FBE8:
    bl _ZN9CUtilGame15setPkActiveTeamEi
    mov r0, r8
    bl _Z23GetTeamCurrentGoalScorei
    cmp r0, #0xfa
    bge L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FC20
    cmp r7, #0
    ldreq r1, =gMatchBattleCtrl
    ldreqb r0, [r1, r8]
    addeq r0, r0, #1
    streqb r0, [r1, r8]
    beq L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FC20
    mov r0, r9
    mov r1, #1
    bl _ZN9CUtilGame18recordPkKickResultEi
L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FC20:
    cmp r6, #0
    ldrne r0, =gBall
    ldrne r1, [r0]
    strne r1, [r6]
    ldrne r0, [r0, #4]
    mov r1, r8
    strne r0, [r6, #4]
    mov r0, r9
    bl _ZN9CUtilGame20allocNextEventRecordEi
    ldr r10, =gGameData
    mov r1, r8
    str r0, [r10, #0xbc]
    strh r4, [r0, #4]
    ldr r2, [r10, #0xbc]
    mov r0, r9
    strb r8, [r2, #6]
    bl _ZN9CUtilGame16getTeamPitchSideEi
    ldr r1, [r10, #0xbc]
    strb r0, [r1, #7]
    ldrb r2, [r10, #0x8f]
    ldr r1, [r10, #0xbc]
    mov r0, #0
    strb r2, [r1, #8]
    bl _Z23GetTeamCurrentGoalScorei
    ldr r1, [r10, #0xbc]
    strb r0, [r1, #9]
    mov r0, #1
    bl _Z23GetTeamCurrentGoalScorei
    ldr r1, [r10, #0xbc]
    cmp r7, #0
    strb r0, [r1, #0xa]
    ldr r1, [r10]
    ldr r0, [r10, #0xbc]
    str r1, [r0]
    bne L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FD0C
    mov r0, r4
    bl _Z7GetUniti
    mov r5, r0
    ldr r0, =gLogicThink
    mov r1, r8
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    mov r4, r0
    ldrb r1, [r4, #0xa]
    mov r0, r5
    add r1, r1, #1
    strb r1, [r4, #0xa]
    bl _Z14GetUnitTeamIdxP4Unit
    cmp r8, r0
    bne L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FD0C
    mov r0, r5
    bl _ZN4Unit20incrementGoalsScoredEv
    ldr r1, =gBall
    mov r0, r9
    ldrb r1, [r1, #0x58]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    ldreqb r0, [r4, #0xb]
    addeq r0, r0, #1
    streqb r0, [r4, #0xb]
L__ZN9CUtilGame19onFeverGaugeChangedEii__0214FD0C:
    mov r0, r9
    mov r1, #2
    bl _ZN9CUtilGame20resetAllMatchTargetsEv
    mov r0, r9
    bl _ZN9CUtilGame20resetPassTargetStateEv
    cmp r7, #0
    addne sp, sp, #4
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
    ldrsh r1, [r6, #8]
    add r3, sp, #0
    mov r0, r5
    mov r2, #1
    bl _ZN4Unit16addSpCmdUseCountEthPh
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

void CUtilGame::onBallStopped(void)
{
    for (int i = 0; i < 2; i++)
    {
        InvalidateFieldPos(&this->teamLastKickPos[i]);
    }
    for (int i = 0; i < 5; i++)
    {
        InvalidateFieldPos(this->getUnitDefensePosPtr(i));
    }
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20resetAllMatchTargetsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame20resetAllMatchTargetsEv(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r4, r0
    ldrb r2, [r4, #0x328]
    and r0, r1, #0xff
    mov r5, #0
    orr r0, r2, r0
    strb r0, [r4, #0x328]
L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FDBC:
    mov r0, r4
    mov r1, r5
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r1, r0
    beq L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FDD8
    mov r0, r4
    bl _ZN9CUtilGame22updateThrowInUnitThinkEP4Unit
L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FDD8:
    add r5, r5, #1
    cmp r5, #0x16
    blt L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FDBC
    mov r6, #0
    add r5, r4, #0xa4
L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FDEC:
    add r0, r5, r6, lsl #3
    bl _Z18InvalidateFieldPosPv
    add r6, r6, #1
    cmp r6, #2
    blt L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FDEC
    mov r5, #0
L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FE04:
    mov r0, r4
    mov r1, r5
    bl _ZN9CUtilGame20getUnitDefensePosPtrEi
    bl _Z18InvalidateFieldPosPv
    add r5, r5, #1
    cmp r5, #5
    blt L__ZN9CUtilGame20resetAllMatchTargetsEv__0214FE04
    mov r0, r4
    bl _ZN9CUtilGame19clearAllUnitTargetsEv
    mov r0, r4
    bl _ZN9CUtilGame22clearAllUnitFieldFlagsEv
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22notifyTeamGoalConcededEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22notifyTeamGoalConcededEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r10, r0
    ldr r0, =gLogicThink
    mov r9, r1
    mov r4, r2
    bl _ZN11CLogicThink20getCurrentBattleInfoEv
    bl _ZN12SCommandInfo15isNotFlag100BitEv
    cmp r0, #0
    beq L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF54
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame18isSetPieceBallZoneEi
    cmp r0, #0
    bne L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF54
    mov r0, r9
    bl _Z20GetOpponentPitchSideP4Unit
    mov r7, #0
    mov r1, r0
    mov r0, r10
    sub r2, r7, #0xc000
    mov r3, #1
    str r7, [sp]
    bl _ZN9CUtilGame19getTeamOffsideLineYEilii
    mov r6, r0
    cmp r9, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    mov r8, r0
    mov r11, #0x1000
    mov r4, #0x3000
L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FEB0:
    mov r0, r10
    mov r1, r8
    mov r2, r7
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r5, r0
    beq L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF44
    ldrsh r2, [r9, #0x94]
    ldrsh r1, [r5, #0x94]
    cmp r2, r1
    bne L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FEE0
    mov r1, r4
    b L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF40
L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FEE0:
    mov r0, r10
    mov r1, r5
    mov r2, r6
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    mov r0, r5
    bne L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF3C
    mov r1, r11
    bl _ZN4Unit13addFieldFlagsEt
    mov r0, #0x64
    bl _ZN6Random5RandAEm
    cmp r0, #0x32
    blo L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF2C
    ldr r0, [r5, #0x84]
    ldr r0, [r0, #4]
    subs r0, r0, r6
    rsbmi r0, r0, #0
    cmp r0, #0x20000
    ble L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF44
L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF2C:
    mov r0, r5
    mov r1, #0x2000
    bl _ZN4Unit13addFieldFlagsEt
    b L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF44
L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF3C:
    mov r1, #0x3000
L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF40:
    bl _ZN4Unit16removeFieldFlagsEt
L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF44:
    add r7, r7, #1
    cmp r7, #0xb
    blt L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FEB0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22notifyTeamGoalConcededEP4Unit__0214FF54:
    mov r0, r10
    bl _ZN9CUtilGame22clearAllUnitFieldFlagsEv
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26findNearestChasingTeammateEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame26findNearestChasingTeammateEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    mov r4, r2
    mov r10, r0
    mvn r5, #0x80000000
    mov r9, r1
    mov r0, r4
    mov r8, r3
    sub r6, r5, #0x80000000
    bl _ZN4Unit10getTeamIdxEv
    cmp r9, r0
    addeq sp, sp, #0x18
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    addne sp, sp, #0x18
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r7, #0
    add r11, sp, #0xc
L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__0214FFB8:
    mov r0, r10
    mov r1, r9
    mov r2, r7
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150038
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150038
    str r11, [sp]
    mov r12, #1
    mov r0, r10
    mov r1, r8
    mov r2, r4
    add r3, sp, #0x10
    str r12, [sp, #4]
    bl _ZN9CUtilGame22updateUnitActionMotionEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150038
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150028
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame22thinkActionTacticsMoveEP4Unit
    b L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150038
L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150028:
    ldr r0, [sp, #0xc]
    cmp r0, r5
    ldrltsh r6, [r4, #0x94]
    movlt r5, r0
L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150038:
    add r7, r7, #1
    cmp r7, #0xb
    blt L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__0214FFB8
    mov r0, r6
    bl _Z7GetUniti
    movs r4, r0
    addeq sp, sp, #0x18
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150080
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__02150080:
    ldr r0, [r4, #0x88]
    ldrb r0, [r0, #0x89]
    cmp r0, #8
    bge L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__021500A0
    mov r0, r4
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x33
    bne L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__021500D0
L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__021500A0:
    add r0, sp, #0x10
    mov r2, #0x33
    str r0, [sp]
    mov r5, #0
    str r5, [sp, #4]
    mov r0, r10
    mov r1, r4
    sub r3, r2, #0x34
    str r5, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame26findNearestChasingTeammateEP4Unit__021500D0:
    add r0, sp, #0x10
    mov r2, #0x11
    str r0, [sp]
    mov r5, #0
    str r5, [sp, #4]
    mov r0, r10
    mov r1, r4
    sub r3, r2, #0x12
    str r5, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22findNearestSupportUnitEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22findNearestSupportUnitEP4Unit(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    mov r4, r2
    mov r2, #0
    mov r9, r1
    mov r1, r2
    mov r10, r0
    sub r5, r1, #0x80000001
    sub r1, r1, #1
    mov r0, r4
    str r2, [sp, #0x14]
    mov r11, r3
    str r1, [sp, #0x10]
    ldr r8, [sp, #0x48]
    bl _ZN4Unit12getRawUnitIdEv
    mov r7, r0
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    cmp r9, r0
    moveq r0, #1
    streq r0, [sp, #0xc]
    ldrne r0, [sp, #0x14]
    mov r1, r8
    strne r0, [sp, #0xc]
    mov r0, r10
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    addne sp, sp, #0x24
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp, #0xc]
    cmp r0, #0
    beq L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215019C
    ldrsh r2, [r4, #0x94]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame22assignPassInterceptorsEP4UnitP9BallState
    cmp r0, #0
    addne sp, sp, #0x24
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215019C:
    mov r6, #0
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__021501A0:
    mov r0, r10
    mov r1, r9
    mov r2, r6
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215024C
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215024C
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    strne r4, [sp, #0x14]
    bne L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215024C
    mov r0, r4
    bl _ZN4Unit12getRawUnitIdEv
    cmp r7, r0
    bne L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__02150200
    mov r0, r10
    mov r1, r8
    bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
    cmp r0, #0
    beq L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215024C
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__02150200:
    mov r0, r4
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215024C
    add r0, sp, #0x18
    str r0, [sp]
    mov r0, #1
    str r0, [sp, #4]
    mov r0, r10
    mov r1, r11
    mov r2, r4
    add r3, sp, #0x1c
    bl _ZN9CUtilGame22updateUnitActionMotionEP4Unit
    cmp r0, #0
    ldrne r1, [sp, #0x18]
    cmpne r1, r5
    ldrltsh r0, [r4, #0x94]
    movlt r5, r1
    strlt r0, [sp, #0x10]
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215024C:
    add r6, r6, #1
    cmp r6, #0xb
    blt L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__021501A0
    ldr r0, [sp, #0x14]
    mov r4, #0
    cmp r0, #0
    beq L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__02150280
    bl _ZN4Unit14isActionLockedEv
    cmp r0, #0
    bne L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__02150280
    ldr r1, [sp, #0x14]
    mov r0, r10
    bl _ZN9CUtilGame22thinkActionTacticsMoveEP4Unit
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__02150280:
    ldr r0, [sp, #0x10]
    bl _Z7GetUniti
    movs r5, r0
    addeq sp, sp, #0x24
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0xc]
    cmp r1, #0
    beq L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__021502C8
    add r0, sp, #0x1c
    stmia sp, {r0, r4}
    mov r2, #0x10
    mov r0, r10
    mov r1, r5
    sub r3, r2, #0x11
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__021502C8:
    ldr r1, [r5, #0x88]
    ldrb r1, [r1, #0x89]
    cmp r1, #8
    bge L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__021502E4
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #0x33
    bne L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215030C
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__021502E4:
    add r0, sp, #0x1c
    stmia sp, {r0, r4}
    mov r2, #0x33
    mov r0, r10
    mov r1, r5
    sub r3, r2, #0x34
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22findNearestSupportUnitEP4Unit__0215030C:
    add r0, sp, #0x1c
    stmia sp, {r0, r4}
    mov r2, #0x11
    mov r0, r10
    mov r1, r5
    sub r3, r2, #0x12
    str r4, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
