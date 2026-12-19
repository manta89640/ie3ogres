
	.include "/macros/function.inc"
	.include "/include/overlay132.inc"

.public gMatchPhysicsConsts
.public _ZN9CUtilGameD1Ev
.public _ZN9CUtilGameD0Ev
.public _ZN9CUtilGame20setupSetPieceBallPosEP4Uniti
.public _ZN9CUtilGame22assignPassInterceptorsEP4UnitP9BallState
.public _ZN9CUtilGame19clearAllUnitTargetsEv
.public _ZN9CUtilGame22invalidateOffsideLinesEv
.public _ZN9CUtilGame22clearAllUnitFieldFlagsEv
.public _ZN9CUtilGame18isShootActionStateEi
.public _ZN9CUtilGame20getUnitMoveTargetPosEP4UnitP8FieldPos
.public _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii
.public _ZN9CUtilGame18setUnitFreezeTimerEP4Uniti
.public _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
.public _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
.public _ZN9CUtilGame24updateUnitSetPieceMotionEP4Unit
.public _ZN9CUtilGame14getAngleToBallEll
.public _ZN9CUtilGame18faceUnitTowardBallEP4Unit
.public _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit
.public _ZN9CUtilGame29updateUnitBallPossessionThinkEP4Unit
.public _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
.public _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
.public _ZN9CUtilGame22updateThrowInUnitThinkEP4Unit
.public _ZN9CUtilGame26updateKickoffIdleUnitThinkEP4Unit
.public _ZN9CUtilGame21applyShootStunToUnitsEP4Uniti
.public _ZN9CUtilGame22triggerActionFlagUnitsEtmP4Unit
.public _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
.public _ZN9CUtilGame18isSetPieceBallZoneEi
.public _ZN9CUtilGame19getTeamOffsideLineYEilii
.public _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii
.public _ZN9CUtilGame16getGoalNetDepthYEil
.public _ZN9CUtilGame12getGoalLineYEil
.public _ZN9CUtilGame24getUnitDistanceRankToPosEP4Unitllm
.public _ZN9CUtilGame25comparePassCandidateScoreEiPKvS1_P8FieldPos
.public _ZN9CUtilGame21getForwardPosFromBallEP4UnitlP8FieldPos
.public _ZN9CUtilGame27getRandomForwardPosFromBallEP4UnitlP8FieldPos
.public _ZN9CUtilGame24findThroughPassTargetPosEP4UnitP8FieldPosmPi
.public _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
.public _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil
.public _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
.public _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
.public _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
.public _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
.public _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
.public _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
.public _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
.public _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
.public _ZN9CUtilGame20isUnitFacingNearBallEP4Unitt
.public _ZN9CUtilGame22turnAngleWithSpeedCostEiiPl
	.public _ZN9CUtilGame13onBallStoppedEv
	.public _ZN9CUtilGame14setFieldScrollEii
	.public _ZN9CUtilGame15getMatchEventIdEv
	.public _ZN9CUtilGame15setMatchEventIdEi
	.public _ZN9CUtilGame15stepSlowMoTimerEv
	.public _ZN9CUtilGame15stopAndFaceBallEP4Unit
	.public _ZN9CUtilGame15syncUnitPrevPosEP4Unit
	.public _ZN9CUtilGame16resetMatchEventsEv
	.public _ZN9CUtilGame17getAwayEventQueueEv
	.public _ZN9CUtilGame17getHomeEventQueueEv
	.public _ZN9CUtilGame17getMatchTimeScaleEv
	.public _ZN9CUtilGame17isCoordInGoalAreaElli
	.public _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
	.public _ZN9CUtilGame17onLooseBallCaughtEP4Unit
	.public _ZN9CUtilGame17setMatchTimeScaleEl
	.public _ZN9CUtilGame18getEventReplayFlagEv
	.public _ZN9CUtilGame18getMatchEventParamEv
	.public _ZN9CUtilGame18setEventReplayFlagEi
	.public _ZN9CUtilGame18setMatchEventParamEi
	.public _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
	.public _ZN9CUtilGame19applyShootCurveSpinEP9BallStatel
	.public _ZN9CUtilGame19notifyBallKickEventEi
	.public _ZN9CUtilGame19onFeverGaugeChangedEii
	.public _ZN9CUtilGame19onMatchClockStartedEv
	.public _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti
	.public _ZN9CUtilGame19resetAwayEventQueueEv
	.public _ZN9CUtilGame19resetHomeEventQueueEv
	.public _ZN9CUtilGame19resetMatchTimeScaleEv
	.public _ZN9CUtilGame19setMatchClockFrozenEh
	.public _ZN9CUtilGame20canUseCommandInMatchEi
	.public _ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos
	.public _ZN9CUtilGame20findAntiShootBlockerEP4Unit
	.public _ZN9CUtilGame20resetAllMatchTargetsEv
	.public _ZN9CUtilGame20setFieldScrollBoundsEiiii
	.public _ZN9CUtilGame20updateAwayEventQueueEv
	.public _ZN9CUtilGame20updateHomeEventQueueEv
	.public _ZN9CUtilGame20updateMatchFrameMainEv
	.public _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos
	.public _ZN9CUtilGame21calcKeeperBoxPositionEP4UnitP8FieldPosS2_
	.public _ZN9CUtilGame21calcSegmentPointCrossEPKlPK8FieldPos
	.public _ZN9CUtilGame21checkAntiShootBlockEP4UnitP9BallState
	.public _ZN9CUtilGame21clampBallBounceBoundsEP9BallState
	.public _ZN9CUtilGame21collectPassCandidatesEP4UnitPvi
	.public _ZN9CUtilGame21isPosNearOpponentGoalEP8FieldPosi
	.public _ZN9CUtilGame21resetMatchClockFrozenEv
	.public _ZN9CUtilGame21resolveAntiShootChainEP4UnitP9BallState
	.public _ZN9CUtilGame21setSlowMoTimerSecondsEi
	.public _ZN9CUtilGame22calcBallBounceVelocityEP9BallState
	.public _ZN9CUtilGame22canUnitJoinShootBattleEP4UnitS1_
	.public _ZN9CUtilGame22evaluateBallTrapResultEP4Uniti
	.public _ZN9CUtilGame22findNearestSupportUnitEP4Unit
	.public _ZN9CUtilGame22isMatchPlayStateLockedEv
	.public _ZN9CUtilGame22notifyTeamGoalConcededEP4Unit
	.public _ZN9CUtilGame22updateUnitActionMotionEP4Unit
	.public _ZN9CUtilGame23applyBallDeflectImpulseEP9BallStatel
	.public _ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0_
	.public _ZN9CUtilGame23calcUnitFormationAnchorEP4UnitP8FieldPosS2_Ph
	.public _ZN9CUtilGame23clampPosToGoalSightLineEP4UnitP8FieldPosS2_
	.public _ZN9CUtilGame23evalAttackSupportOffsetEP4UnitP8FieldPos
	.public _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
	.public _ZN9CUtilGame23getShootBlockActionTypeEP4UnitP11ShootRecord
	.public _ZN9CUtilGame23startShootCutsceneStateEv
	.public _ZN9CUtilGame23updateUserEncountStreakEi
	.public _ZN9CUtilGame24applyEncountSupportBuffsEP4UnitS1_Pv
	.public _ZN9CUtilGame24calcDefenderMarkPositionEP4UnitP8FieldPosS2_
	.public _ZN9CUtilGame24calcShootChainPowerBonusEP4UnitPK12SCommandInfoP11ShootRecord
	.public _ZN9CUtilGame24onSpecialCommandResolvedEiP4Unit
	.public _ZN9CUtilGame25calcAttackFormationTargetEP4UnitP8FieldPosS2_Ph
	.public _ZN9CUtilGame25calcKeeperFormationTargetEP4UnitP8FieldPosS2_Ph
	.public _ZN9CUtilGame25calcShootChainDelayFramesEP4Unit
	.public _ZN9CUtilGame25findNearestOpponentInConeEP4Unitlt
	.public _ZN9CUtilGame25insertSortedPassCandidateEPviPKv
	.public _ZN9CUtilGame25onSpecialCommandTriggeredEi
	.public _ZN9CUtilGame25triggerShootChainCutsceneEiiiii
	.public _ZN9CUtilGame25updateShootChainExecutionEv
	.public _ZN9CUtilGame26calcDefenseFormationTargetEP4UnitP8FieldPosS2_Ph
	.public _ZN9CUtilGame26findNearestChasingTeammateEP4Unit
	.public _ZN9CUtilGame27resetFieldAndDefenseTargetsEv
	.public _ZN9CUtilGame28isSegmentIntersectingGoalBoxElllli
	.public _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii
	.public _ZN9CUtilGame15onBallTrapLooseEP4Uniti
	.public _ZN9CUtilGame16onBallOutOfBoundsEv
	.public _ZN9CUtilGame17onBallTrapSuccessEP4Unit
	.public _ZN9CUtilGame17onFielderTrapBallEP4Unit
	.public _ZN9CUtilGame17onKeeperCatchBallEP4Unit
	.public _ZN9CUtilGame18calcCpuCommandRateEP4Uniti
	.public _ZN9CUtilGame18isMiniBattleActiveEv
	.public _ZN9CUtilGame18onPassInterceptedEP4Unit
	.public _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii
	.public _ZN9CUtilGame19onShootChainTriggerEP4Unit
	.public _ZN9CUtilGame20evalUnitPassLaneOpenEP4UnitS1_
	.public _ZN9CUtilGame20isCommandEventActiveEv
	.public _ZN9CUtilGame20resetPassTargetStateEv
	.public _ZN9CUtilGame20resetUnitThinkActionEP4Uniti
	.public _ZN9CUtilGame20updateMatchEventTickEv
	.public _ZN9CUtilGame20updateMatchThinkTickEv
	.public _ZN9CUtilGame21clearTeamStrategyFlagEii
	.public _ZN9CUtilGame21getActiveEventSubTypeEv
	.public _ZN9CUtilGame21getActiveEventUnitIdxEv
	.public _ZN9CUtilGame21thinkActionChaseLooseEP4Unit
	.public _ZN9CUtilGame21thinkActionCoverSpaceEP4Unit
	.public _ZN9CUtilGame21thinkActionKeeperRushEP4Unit
	.public _ZN9CUtilGame21thinkActionMarkTargetEP4Unit
	.public _ZN9CUtilGame21thinkActionSupportRunEP4Unit
	.public _ZN9CUtilGame22evalUnitPressOrDribbleEP4Unit
	.public _ZN9CUtilGame22startShootCameraEffectEi
	.public _ZN9CUtilGame22thinkActionAdvanceBallEP4Unit
	.public _ZN9CUtilGame22thinkActionDropBackDefEP4Unit
	.public _ZN9CUtilGame22thinkActionHoldLinePosEP4Unit
	.public _ZN9CUtilGame22thinkActionIdleDribbleEP4Unit
	.public _ZN9CUtilGame22thinkActionKeeperCatchEP4Unit
	.public _ZN9CUtilGame22thinkActionKeeperGuardEP4Unit
	.public _ZN9CUtilGame22thinkActionPassOrShootEP4Unit
	.public _ZN9CUtilGame22thinkActionPressHolderEP4Unit
	.public _ZN9CUtilGame22thinkActionSetPiecePosEP4Unit
	.public _ZN9CUtilGame22thinkActionSetPieceRunEP4Unit
	.public _ZN9CUtilGame22thinkActionTacticsMoveEP4Unit
	.public _ZN9CUtilGame22thinkActionWingSupportEP4Unit
	.public _ZN9CUtilGame22thinkTacticsAttackMoveEP4Unit
	.public _ZN9CUtilGame22tryDribblePastDefenderEP4Unit
	.public _ZN9CUtilGame22tryStartUnitDribbleRunEP4UnitP8FieldPos
	.public _ZN9CUtilGame23clampAndSetUnitMovePathEP4UnitP8FieldPosii
	.public _ZN9CUtilGame23getCpuShootFlagsForUnitEP4Uniti
	.public _ZN9CUtilGame23isBallUncatchableInPlayEv
	.public _ZN9CUtilGame23notifyBallLaunchToUnitsEP4UnitP9BallStatei
	.public _ZN9CUtilGame23thinkTacticsDefenseMoveEP4Unit
	.public _ZN9CUtilGame23tryAdvanceUnitInTacticsEP4Unit
	.public _ZN9CUtilGame23tryInterceptOrChaseBallEP4Unit
	.public _ZN9CUtilGame23updateOpenPlayUnitThinkEv
	.public _ZN9CUtilGame23updateUnitFormationStepEP4Unit
	.public _ZN9CUtilGame23updateUnitOpenPlayThinkEP4Unit
	.public _ZN9CUtilGame24calcUnitForwardRunOffsetEP4Unit
	.public _ZN9CUtilGame24evalUnitDribbleDirectionEP4UnitP8FieldPos
	.public _ZN9CUtilGame24evalUnitElementAdvantageEP4Unit
	.public _ZN9CUtilGame24isPosThreatenedByOppUnitEP8FieldPosP4Unitll
	.public _ZN9CUtilGame24isSpecialShootAnimActiveEv
	.public _ZN9CUtilGame24recordUnitMatchStatEventEP4Uniti
	.public _ZN9CUtilGame24resetAllLooseBallRunnersEi
	.public _ZN9CUtilGame24rollUnitPassTargetChanceEP4Unit
	.public _ZN9CUtilGame24setUnitDribbleHoldActionEP4Uniti
	.public _ZN9CUtilGame24thinkActionFormationMoveEP4Unit
	.public _ZN9CUtilGame24triggerCpuAutoShootCheckEv
	.public _ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit
	.public _ZN9CUtilGame25activateCommandEventTimerEiii
	.public _ZN9CUtilGame25assignTeamDefenseMarkingsEv
	.public _ZN9CUtilGame25calcKeeperInterceptTargetEP4UnitP8FieldPosS2_
	.public _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
	.public _ZN9CUtilGame25getCommandEventTableEntryEiPt
	.public _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	.public _ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit
	.public _ZN9CUtilGame26applyTeamMatchStatCountersEP4Uniti
	.public _ZN9CUtilGame26assignTeamLooseBallRunnersEii
	.public _ZN9CUtilGame26isUnitWithinBallHolderDistEP4Unitl
	.public _ZN9CUtilGame26resetAllUnitDefenseTargetsEv
	.public _ZN9CUtilGame26rollCpuSpecialCommandCheckEP4Unit
	.public _ZN9CUtilGame26updateUnitDefenseMarkThinkEP4Unit
	.public _ZN9CUtilGame26updateUnitDistanceRankingsEv
	.public _ZN9CUtilGame27refreshTeamFormationMetricsEv
	.public _ZN9CUtilGame27updateUnitDistanceRankEntryEP4Unit

	.text
.public _ZN9CUtilGame14isEventPlayingEv
.public _ZN9CUtilGame15stepEventReplayEv
.public _ZN9CUtilGame16calcUnitKickStatEP4Unit
.public _ZN9CUtilGame16updateFieldUnitsEii
.public _ZN9CUtilGame18getEventPacketDataEi
.public _ZN9CUtilGame19hasElementAdvantageEii
.public _ZN9CUtilGame19setCommandPauseFlagEii
.public _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
.public _ZN9CUtilGame20getUnitFieldPosByIdxEii
.public _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
.public _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm
.public _ZN9CUtilGame22getActiveRecordIndicesEv
.public _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti
.public _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
.public _ZN9CUtilGame24calcUnitSprintSpeedBonusEP4Unit
.public _ZN9CUtilGame26getTeamFormationPowerBonusEi
.public gExecReplayConfigKey
.public _ZN9CUtilGame10setPkPhaseEi
.public _ZN9CUtilGame14getBallZoneIdxEv
.public _ZN9CUtilGame15getPkGoalkeeperEi
.public _ZN9CUtilGame15setMatchFlag3B4Eh
.public _ZN9CUtilGame15setMatchFlag3B6Eh
.public _ZN9CUtilGame15setPkActiveTeamEi
.public _ZN9CUtilGame16getFieldAreaRectEi
.public _ZN9CUtilGame16getTeamPitchSideEi
.public _ZN9CUtilGame16isCutsceneActiveEv
.public _ZN9CUtilGame16stopUnitMovementEP4Unit
.public _ZN9CUtilGame17getMatchCalcParamEi
.public _ZN9CUtilGame17getSetPieceStateAEv
.public _ZN9CUtilGame17getSetPieceStateBEv
.public _ZN9CUtilGame17getSetPieceStateCEv
.public _ZN9CUtilGame17isBallZonePkShootEi
.public _ZN9CUtilGame17isMiniMatchActiveEv
.public _ZN9CUtilGame17isTeamFeverActiveEi
.public _ZN9CUtilGame17setMatchEventModeEi
.public _ZN9CUtilGame17setMatchPlayStateEh
.public _ZN9CUtilGame17setSetPieceStateAEi
.public _ZN9CUtilGame17setSetPieceStateBEi
.public _ZN9CUtilGame17updatePkTurnStateEv
.public _ZN9CUtilGame18getTeamOnPitchSideEi
.public _ZN9CUtilGame18isAwayClearAllowedEv
.public _ZN9CUtilGame20allocNextEventRecordEi
.public _ZN9CUtilGame20getActiveEventRecordEv
.public _ZN9CUtilGame20getUnitDefensePosPtrEi
.public _ZN9CUtilGame20getUnitOffensePosPtrEi
.public _ZN9CUtilGame21getUnitTeamBasePosPtrEP4Unit
.public _ZN9CUtilGame21isMatchStoppedOrEventEv
.public _ZN9CUtilGame21isUnitInOwnPenaltyBoxEP4Unit
.public _ZN9CUtilGame23resetSetPieceTimerStateEv
.public _ZN9CUtilGame24isTeamFeverTimerPositiveEi
.public _ZN9CUtilGame15resetShootMeterEv
.public _ZN9CUtilGame15setTeamGoalFlagEih
.public _ZN9CUtilGame16isShootMeterFullEv
.public _ZN9CUtilGame16onShootGoalEventEP4Unit
.public _ZN9CUtilGame16onShootMissEventEP4Unit
.public _ZN9CUtilGame17addTeamMatchFlagsEit
.public _ZN9CUtilGame17advanceShootMeterEi
.public _ZN9CUtilGame17isMatchHudVisibleEv
.public _ZN9CUtilGame17setMatchHudActiveEi
.public _ZN9CUtilGame18getShootChainBonusEv
.public _ZN9CUtilGame18getTeamTacticsModeEi
.public _ZN9CUtilGame18setMatchTimerParamEi
.public _ZN9CUtilGame18setTacticsUiHiddenEi
.public _ZN9CUtilGame18setTeamTacticsModeEii
.public _ZN9CUtilGame19isTeamKeeperEnabledEi
.public _ZN9CUtilGame20getTeamShootLineFarYEi
.public _ZN9CUtilGame20getUnitEffectiveStatEiP4Unit
.public _ZN9CUtilGame20isMatchEventFlagASetEv
.public _ZN9CUtilGame20removeTeamMatchFlagsEit
.public _ZN9CUtilGame20setUnitIdleMotionDirEii
.public _ZN9CUtilGame20updateMatchHudStateCEv
.public _ZN9CUtilGame21getTeamShootLineNearYEi
.public _ZN9CUtilGame21hasActiveShootOrEventEii
.public _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo
.public _ZN9CUtilGame22setTeamShootChainStateEii
.public _ZN9CUtilGame22updateMatchCameraFocusEv
.public _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
.public _ZN9CUtilGame23updateShootBattleStateAEv
.public _ZN9CUtilGame23updateShootBattleStateBEv
.public _ZN9CUtilGame23updateShootBattleStateCEv
.public _ZN9CUtilGame23updateShootBattleStateDEv
.public _ZN9CUtilGame23updateShootBattleStateEEv
.public _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
.public _ZN9CUtilGame24updateMatchCameraOffsetAEv
.public _ZN9CUtilGame24updateMatchCameraOffsetBEv
.public _ZN9CUtilGame24updateMatchCameraOffsetCEv
.public _ZN9CUtilGame24updateShootChainSequenceEv


	arm_func_start _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
_ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i: ; 0x02157F68
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x1c
	mov r8, r0
	mov r7, r1
	mov r6, r2
	mov r5, r3
	mov r9, #1
	mov r11, #0
	bl _ZN9CUtilGame18isMiniBattleActiveEv
	cmp r0, #0
	addeq sp, sp, #0x1c
	moveq r0, r11
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, _02158328 ; =gLogicThink
	bl _Z22GetMiniBattleMatchFlagv
	mov r4, r0
	cmp r4, #0x15
	bne _02157FD4
	mov r4, #0x17
	bl _Z20SetMatchCameraTargetii
	mov r10, r0
	mov r0, r7
	bl _Z14GetUnitTeamIdxP4Unit
	cmp r10, r0
	addeq sp, sp, #0x1c
	moveq r0, r11
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02157FD4:
	mov r0, r7
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	beq _02158018
	cmp r4, #0x16
	bne _0215800C
	bl _Z20SetMatchCameraTargetii
	mov r10, r0
	mov r0, r7
	bl _Z14GetUnitTeamIdxP4Unit
	cmp r10, r0
	addeq sp, sp, #0x1c
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215800C:
	cmp r4, #0x17
	moveq r4, #0x18
	movne r4, #0x17
_02158018:
	cmp r6, #0
	ldrne r0, _0215832C ; =0x0209A2C0
	ldrne r1, [r0]
	strne r1, [r6]
	ldrne r0, [r0, #4]
	strne r0, [r6, #4]
	cmp r4, #0x17
	beq _021580EC
	cmp r4, #0x18
	bne _0215831C
	mov r0, r7
	cmp r5, #0
	strneb r9, [r5]
	bl FUN_0204053c
	cmp r0, #0
	beq _02158098
	ldr r1, _02158330 ; =0x00040008
	cmp r5, #0
	strneb r11, [r5]
	str r1, [sp]
	mov r0, #0x50000
	str r0, [sp, #4]
	ldr r3, [r7, #0x84]
	mov r0, r8
	mov r1, r7
	mov r2, r6
	bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
	cmp r0, #0
	bne _021580C4
	add sp, sp, #0x1c
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02158098:
	add r4, sp, #0x14
	mov r0, r8
	mov r1, r7
	mov r2, #0x80000000
	mov r3, #2
	str r4, [sp]
	bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	cmp r0, #0
	addeq sp, sp, #0x1c
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_021580C4:
	ldrb r4, [r5]
	mov r0, r8
	mov r1, r7
	mov r2, r6
	mov r3, #0
	str r4, [sp]
	bl _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii
	add sp, sp, #0x1c
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_021580EC:
	ldr r0, _0215832C ; =0x0209A2C0
	ldr r0, [r0, #0x48]
	bl _Z7GetUniti
	movs r1, r0
	mov r4, #0
	beq _02158114
	mov r0, r8
	bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
	cmp r0, #0
	movne r4, #1
_02158114:
	cmp r4, #0
	movne r4, #1
	moveq r4, #0
	cmp r6, #0
	ldrne r0, _0215832C ; =0x0209A2C0
	ldrne r1, [r0]
	strne r1, [r6]
	ldrne r0, [r0, #4]
	strne r0, [r6, #4]
	cmp r4, #0
	bne _02158168
	add r10, sp, #0x14
	mov r0, r8
	mov r1, r7
	mov r2, #0x80000000
	mov r3, #2
	str r10, [sp]
	bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	cmp r0, #0
	beq _02158168
	b _021582EC
_02158168:
	mov r0, r8
	mov r1, r7
	bl _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
	cmp r0, #0
	beq _021581EC
	cmp r4, #0
	mov r10, #0x80000000
	bne _021581EC
	mov r0, r7
	bl _Z18GetOpponentTeamIdxP4Unit
	str r11, [sp]
	str r10, [sp, #4]
	mov r1, #0x30000
	str r1, [sp, #8]
	mov r1, r0
	str r9, [sp, #0xc]
	mov r0, #0xc0000
	str r0, [sp, #0x10]
	add r3, sp, #0x18
	mov r0, r8
	mov r2, r7
	bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
	cmp r0, #0
	beq _021581EC
	cmp r6, #0
	beq _021582F4
	ldr r0, [sp, #0x18]
	ldr r1, [r0, #0x84]
	ldr r0, [r1]
	str r0, [r6]
	ldr r0, [r1, #4]
	str r0, [r6, #4]
	b _021582F4
_021581EC:
	ldr r0, _0215832C ; =0x0209A2C0
	ldr r0, [r0, #0x48]
	cmn r0, #1
	ble _021582A8
	cmp r4, #0
	bne _0215822C
	add r4, sp, #0x14
	mov r0, r8
	mov r1, r7
	mov r3, r9
	mov r2, #0x80000000
	str r4, [sp]
	bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	cmp r0, #0
	beq _0215822C
	b _021582EC
_0215822C:
	cmp r5, #0
	strneb r11, [r5]
	mov r0, r7
	bl _Z18GetOpponentTeamIdxP4Unit
	mov r1, r0
	str r11, [sp]
	mov r0, #0x80000000
	str r0, [sp, #4]
	mov r0, #0x50000
	str r0, [sp, #8]
	add r3, sp, #0x18
	mov r0, r8
	mov r2, r7
	str r9, [sp, #0xc]
	mov r4, #0xc0000
	str r4, [sp, #0x10]
	bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
	cmp r0, #0
	beq _02158290
	ldr r0, [sp, #0x18]
	ldr r0, [r0, #0x84]
	ldr r1, [r0, #4]
	ldr r0, [r0]
	stmia r6, {r0, r1}
	b _021582F4
_02158290:
	mov r0, r8
	mov r1, r7
	mov r2, r6
	mov r3, r11
	bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
	b _021582F4
_021582A8:
	add r4, sp, #0x14
	mov r0, r8
	mov r1, r7
	mov r2, #0x80000000
	mov r3, #2
	str r4, [sp]
	bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	cmp r0, #0
	bne _021582EC
	mov r0, r8
	mov r1, r7
	mov r2, r6
	mov r3, r11
	bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
	cmp r5, #0
	strneb r11, [r5]
	b _021582F4
_021582EC:
	cmp r5, #0
	strneb r9, [r5]
_021582F4:
	ldrb r4, [r5]
	mov r0, r8
	mov r1, r7
	mov r2, r6
	mov r3, #0
	str r4, [sp]
	bl _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii
	add sp, sp, #0x1c
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215831C:
	mov r0, #0
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02158328: .word gLogicThink
_0215832C: .word gBall
_02158330: .word 0x00040008
	arm_func_end _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i

	arm_func_start _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
_ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i: ; 0x02158334
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r6, r2
	ldr r2, [sp, #0x18]
	mov r8, r0
	mov r7, r1
	mov r5, r3
	bl _ZN9CUtilGame23getCpuShootFlagsForUnitEP4Uniti
	mov r4, r0
	mov r0, r8
	mov r1, r7
	bl _ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit
	orr r0, r4, r0
	orr r5, r5, r0
	mov r0, r8
	mov r1, r7
	mov r2, r5
	mov r3, r6
	bl _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos
	cmp r0, #0
	beq _021583A4
	mov r0, r8
	mov r1, r7
	mov r2, r6
	mov r3, r5
	bl _ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit
	cmp r0, #0
	movne r0, #1
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
_021583A4:
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i

	arm_func_start _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
_ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i: ; 0x021583AC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x18
	mov r10, r0
	ldr r0, [sp, #0x48]
	movs r9, r2
	str r0, [sp, #0x48]
	ldr r0, [sp, #0x4c]
	str r1, [sp, #4]
	str r0, [sp, #0x4c]
	ldr r0, [sp, #0x50]
	str r3, [sp, #8]
	ldr r11, [sp, #0x40]
	ldr r8, [sp, #0x44]
	str r0, [sp, #0x50]
	beq _021583F8
	mov r0, r9
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	bne _02158404
_021583F8:
	add sp, sp, #0x18
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02158404:
	ldr r0, _021585C0 ; =gLogicThink
	bl _ZN11CLogicThink12isMiniBattleEv
	cmp r0, #0
	mov r1, #4
	ldr r0, [sp, #0x4c]
	moveq r1, #0xb
	cmp r0, #0
	mvn r7, #0x80000000
	mvn r0, #0
	moveq r7, #0
	cmp r8, #0x80000000
	str r0, [sp, #0x10]
	movne r0, #1
	strne r0, [sp, #0xc]
	moveq r0, #0
	streq r0, [sp, #0xc]
	subs r5, r1, #1
	bmi _02158588
_0215844C:
	ldr r1, [sp, #4]
	mov r0, r10
	mov r2, r5
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r4, r0
	beq _02158580
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	beq _02158580
	ldr r2, [sp, #0x50]
	mov r0, r10
	mov r1, r4
	mov r3, r9
	bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
	cmp r0, #0
	bne _02158580
	ldr r2, [r4, #0x84]
	ldr r3, [r9, #0x84]
	ldr r1, [r2]
	ldr r0, [r3]
	ldr r2, [r2, #4]
	subs r1, r0, r1
	ldr r0, [r3, #4]
	rsbmi r1, r1, #0
	subs r2, r0, r2
	ldr r0, [sp, #0xc]
	rsbmi r2, r2, #0
	cmp r0, #0
	beq _021584D8
	cmp r1, r8
	cmple r2, r8
	bgt _02158580
	cmp r1, r11
	cmpge r2, r11
	blt _02158580
_021584D8:
	mov r0, r10
	bl _ZN9CUtilGame14calcApproxDistEll
	mov r6, r0
	ldr r0, [sp, #0xc]
	cmp r0, #0
	beq _0215852C
	cmp r6, r11
	blt _02158580
	cmp r6, r8
	bgt _02158580
	ldr r0, [sp, #0x4c]
	cmp r0, #0
	mov r0, #1
	beq _0215851C
	cmp r7, r6
	movgt r0, #0
	b _02158524
_0215851C:
	cmp r7, r6
	movlt r0, #0
_02158524:
	cmp r0, #0
	bne _02158580
_0215852C:
	ldrsh r3, [r9, #0x94]
	ldr r2, [sp, #0x48]
	mov r1, r4
	str r3, [sp]
	mov r0, r10
	add r3, sp, #0x14
	bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
	cmp r0, #0
	bne _02158580
	ldr r0, [sp, #0x4c]
	cmp r0, #0
	mov r0, #1
	beq _0215856C
	cmp r7, r6
	movle r0, #0
	b _02158574
_0215856C:
	cmp r7, r6
	movge r0, #0
_02158574:
	cmp r0, #0
	movne r7, r6
	strne r5, [sp, #0x10]
_02158580:
	subs r5, r5, #1
	bpl _0215844C
_02158588:
	ldr r0, [sp, #0x10]
	cmn r0, #1
	addle sp, sp, #0x18
	movle r0, #0
	ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r1, [sp, #4]
	ldr r2, [sp, #0x10]
	mov r0, r10
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	ldr r1, [sp, #8]
	str r0, [r1]
	mov r0, #1
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_021585C0: .word gLogicThink
	arm_func_end _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i

	arm_func_start _ZN9CUtilGame23findNearestActiveKeeperEi
_ZN9CUtilGame23findNearestActiveKeeperEi: ; 0x021585C4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mvn r6, #0x80000000
	mov r10, r0
	mov r9, r1
	sub r8, r6, #0x80000000
	bl _ZN9CUtilGame15getPkGoalkeeperEi
	movs r7, r0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r11, _02158660 ; 0x02099EF0
	mov r5, #0
_021585EC:
	mov r0, r10
	mov r1, r9
	mov r2, r5
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r4, r0
	beq _02158648
	mov r0, r10
	mov r1, r4
	bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
	cmp r0, #0
	bne _02158648
	ldr r0, [r11]
	mov r1, r4
	bl _ZN9CUtilGame20getUnitPositionGroupEP4Unit
	cmp r0, #2
	bne _02158648
	ldr r1, [r4, #0x84]
	ldr r2, [r7, #0x84]
	mov r0, r10
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	cmp r0, r6
	ldrlesh r8, [r4, #0x94]
	movle r6, r0
_02158648:
	add r5, r5, #1
	cmp r5, #0xb
	blt _021585EC
	add r0, r10, r9, lsl #2
	str r8, [r0, #0x5a8]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02158660: .word gUtilGame
	arm_func_end _ZN9CUtilGame23findNearestActiveKeeperEi

	arm_func_start _ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState
_ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState: ; 0x02158664
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x28
	movs r4, r1
	mov r5, r0
	addeq sp, sp, #0x28
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrh r0, [r4, #0x52]
	mov r7, #1
	cmp r0, #0x8000
	movls r7, #0
	mov r0, r5
	mov r1, r7
	bl _ZN9CUtilGame19isTeamKeeperEnabledEi
	cmp r0, #0
	addeq sp, sp, #0x28
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrb r0, [r4, #0x58]
	cmp r0, #0x16
	addeq sp, sp, #0x28
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, r7
	bl _Z17GetTeamGoalBoundsi
	mov r2, #0x4000
	mov r6, r0
	mov r0, r5
	mov r1, r7
	rsb r2, r2, #0
	bl _ZN9CUtilGame16getGoalNetDepthYEil
	str r7, [r5, #0x59c]
	ldr r1, [r6, #8]
	ldr r3, [r6]
	add r1, r1, #0x4000
	sub r3, r3, #0x4000
	ldrh r2, [r4, #0x52]
	str r1, [sp, #0x20]
	str r3, [sp, #0x18]
	mov r1, r2, asr #4
	mov r3, r1, lsl #1
	add r1, r3, #1
	ldr r12, _021587A4 ; =FX_SinCosTable_
	mov lr, r1, lsl #1
	mov r3, r3, lsl #1
	ldrsh lr, [r12, lr]
	ldrsh r12, [r12, r3]
	str r0, [sp, #0x1c]
	str r0, [sp, #0x24]
	ldmia r4, {r0, r1}
	add r4, sp, #0x18
	add lr, r0, lr
	add r12, r1, r12
	mov r3, r4
	str r1, [sp, #0xc]
	str r0, [sp, #8]
	str lr, [sp, #0x10]
	str r12, [sp, #0x14]
	bl _Z18CalcAngleDiffShorttt
	cmp r0, #0
	beq _0215878C
	add r1, sp, #8
	add r2, sp, #0
	mov r0, r4
	bl _ZN9CUtilGame18updateBallSpinRateEv
	cmp r0, #0
	beq _0215878C
	ldr r2, [sp, #4]
	ldr r1, [sp]
	add sp, sp, #0x28
	mov r0, #1
	str r1, [r5, #0x5a0]
	str r2, [r5, #0x5a4]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215878C:
	mov r0, #0x80000000
	str r0, [r5, #0x5a0]
	str r0, [r5, #0x5a4]
	mov r0, #0
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021587A4: .word FX_SinCosTable_
	arm_func_end _ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState

	arm_func_start _ZN9CUtilGame19setBallTrailVisibleEi
_ZN9CUtilGame19setBallTrailVisibleEi: ; 0x021587A8
	cmp r1, #1
	moveq r1, #1
	movne r1, #0
	strb r1, [r0, #0x5b0]
	bx lr
	arm_func_end _ZN9CUtilGame19setBallTrailVisibleEi

	arm_func_start _ZN9CUtilGame15isTacticsActiveEv
_ZN9CUtilGame15isTacticsActiveEv: ; 0x021587BC
	ldrb r0, [r0, #0x5b0]
	cmp r0, #1
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end _ZN9CUtilGame15isTacticsActiveEv

	arm_func_start FUN_ov132_021587d0
FUN_ov132_021587d0: ; 0x021587D0
	stmfd sp!, {r3, r4, r5, lr}
	ldr r5, _02158860 ; =gLogicThink
	mov r0, r5
	bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
	mov r4, r0
	mov r0, r5
	bl _ZN11CLogicThink12isMiniBattleEv
	cmp r4, #8
	mov r1, #0
	addls pc, pc, r4, lsl #2
	b _02158858
_021587FC: ; jump table
	b _02158858 ; case 0
	b _02158820 ; case 1
	b _02158848 ; case 2
	b _0215882C ; case 3
	b _02158824 ; case 4
	b _0215884C ; case 5
	b _02158830 ; case 6
	b _02158840 ; case 7
	b _02158828 ; case 8
_02158820:
	b _02158858
_02158824:
	b _0215884C
_02158828:
	b _0215884C
_0215882C:
	b _02158830
_02158830:
	mov r1, #2
	cmp r0, #0
	moveq r1, #3
	b _02158858
_02158840:
	mov r1, #2
	b _02158858
_02158848:
	b _0215884C
_0215884C:
	mov r1, #1
	cmp r0, #0
	moveq r1, #2
_02158858:
	mov r0, r1
	ldmfd sp!, {r3, r4, r5, pc}
_02158860: .word gLogicThink
	arm_func_end FUN_ov132_021587d0

	arm_func_start _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
_ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos: ; 0x02158864
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #4
	movs r5, r1
	mov r6, r0
	mov r4, r2
	addeq sp, sp, #4
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldr r1, [r5, #0x84]
	ldr r2, _021588D4 ; =0x0209A2C0
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	cmp r4, #0
	strne r0, [r4]
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_021587d0
	mov r3, r0
	mov r4, #0
	mov r0, r6
	mov r1, r5
	mov r2, #0x80000000
	str r4, [sp]
	bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	cmp r0, #0
	moveq r0, r4
	movne r0, #1
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_021588D4: .word gBall
	arm_func_end _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos

	arm_func_start _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
_ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos: ; 0x021588D8
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0xc
	movs r6, r1
	mov r7, r0
	mov r5, r2
	addeq sp, sp, #0xc
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	bl FUN_ov132_021587d0
	mov r4, r0
	mov r0, r6
	bl _Z16GetUnitPitchSideP4Unit
	ldr r2, [r6, #0x84]
	ldr r1, _021589A0 ; =0x0209A2C0
	mov r3, r0
	ldr r2, [r2, #4]
	ldr r1, [r1, #4]
	mov r0, r7
	bl _ZN9CUtilGame19isYCoordAheadOnSideElli
	cmp r0, #0
	mov r0, r7
	mov r2, #0x80000000
	mov r1, r6
	mov r3, r4
	str r5, [sp]
	beq _02158958
	bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	cmp r0, #0
	beq _0215896C
	add sp, sp, #0xc
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, pc}
_02158958:
	bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
	cmp r0, #0
	addne sp, sp, #0xc
	movne r0, #1
	ldmnefd sp!, {r4, r5, r6, r7, pc}
_0215896C:
	mov r4, #0
	str r4, [sp]
	mov r2, #0x2b
	mov r0, r7
	mov r1, r6
	str r4, [sp, #4]
	mov r12, #5
	sub r3, r2, #0x2c
	str r12, [sp, #8]
	bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
	mov r0, r4
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_021589A0: .word gBall
	arm_func_end _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos

	arm_func_start _ZN21CMatchCollisionHelperC1Ev
_ZN21CMatchCollisionHelperC1Ev: ; 0x021589A4
	ldr r2, _021589B8 ; =0x02160448
	mov r1, #0
	str r2, [r0]
	str r1, [r0, #4]
	bx lr
_021589B8: .word ov132_02160448
	arm_func_end _ZN21CMatchCollisionHelperC1Ev

	arm_func_start FUN_ov132_021589bc
FUN_ov132_021589bc: ; 0x021589BC
	bx lr
	arm_func_end FUN_ov132_021589bc

	arm_func_start FUN_ov132_021589c0
FUN_ov132_021589c0: ; 0x021589C0
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl _ZdlPv
	mov r0, r4
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov132_021589c0

	arm_func_start FUN_ov132_021589d4
FUN_ov132_021589d4: ; 0x021589D4
	stmib r0, {r1, r2}
	bx lr
	arm_func_end FUN_ov132_021589d4

	arm_func_start FUN_ov132_021589dc
FUN_ov132_021589dc: ; 0x021589DC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	mov r4, r0
	ldr r0, _02158BA8 ; =0x0209A720
	mov r5, r1
	mov r10, r2
	mov r9, r3
	mov r11, #1
	bl _ZN13SFieldEnvData15hasAnyPitchWallEv
	cmp r0, #0
	addeq sp, sp, #8
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r4, [r4, #4]
	ldr r2, [r10]
	ldr r1, [r4, #0xe0]
	ldr r0, [r4, #0xe8]
	ldr r3, [r9]
	sub r0, r0, r1
	add r0, r1, r0, asr #1
	str r2, [sp]
	cmp r0, r3
	mov r7, #0x4000
	ldr r2, [r4, #0xdc]
	ldr r1, [r4, #0xe4]
	ldr r0, [sp]
	sub r1, r1, r2
	add r1, r2, r1, asr #1
	movlt r7, #0xc000
	cmp r1, r0
	mov r8, #0
	ldr r0, _02158BA8 ; =0x0209A720
	mov r1, #0
	str r3, [sp, #4]
	ldrh r5, [r5, #0x52]
	mov r6, #0
	movlt r8, #0x8000
	bl _ZN13SFieldEnvData12hasPitchWallEi
	cmp r0, #0
	beq _02158A9C
	ldr r0, [sp]
	ldr r1, [r4, #0xdc]
	cmp r0, r1
	bgt _02158A9C
	sub r0, r1, r0
	add r0, r1, r0
	add r2, r0, #0x800
	b _02158ACC
_02158A9C:
	ldr r0, _02158BA8 ; =0x0209A720
	mov r1, #2
	bl _ZN13SFieldEnvData12hasPitchWallEi
	cmp r0, #0
	beq _02158AE4
	ldr r0, [sp]
	ldr r1, [r4, #0xe4]
	cmp r0, r1
	blt _02158AE4
	sub r0, r0, r1
	add r0, r1, r0
	sub r2, r0, #0x800
_02158ACC:
	mov r0, r5
	mov r1, r7
	str r2, [sp]
	mov r6, #1
	bl _Z22ReflectAngleHorizontalti
	mov r5, r0
_02158AE4:
	ldr r0, _02158BA8 ; =0x0209A720
	mov r1, r11
	bl _ZN13SFieldEnvData12hasPitchWallEi
	cmp r0, #0
	beq _02158B28
	ldr r0, [sp, #4]
	ldr r1, [r4, #0xe0]
	cmp r0, r1
	bgt _02158B28
	sub r0, r1, r0
	add r0, r1, r0
	add r2, r0, #0x800
	mov r0, r5
	mov r1, r8
	mov r6, r11
	str r2, [sp, #4]
	b _02158B68
_02158B28:
	ldr r0, _02158BA8 ; =0x0209A720
	mov r1, #3
	bl _ZN13SFieldEnvData12hasPitchWallEi
	cmp r0, #0
	beq _02158B70
	ldr r0, [sp, #4]
	ldr r1, [r4, #0xe8]
	cmp r0, r1
	blt _02158B70
	sub r0, r0, r1
	add r0, r1, r0
	sub r2, r0, #0x800
	mov r0, r5
	mov r1, r8
	str r2, [sp, #4]
	mov r6, #1
_02158B68:
	bl _Z22ReflectAngleHorizontalti
	mov r5, r0
_02158B70:
	cmp r6, #1
	bne _02158B94
	ldr r0, [sp, #0x30]
	ldr r1, [sp]
	cmp r0, #0
	strneh r5, [r0]
	ldr r0, [sp, #4]
	str r1, [r10]
	str r0, [r9]
_02158B94:
	mov r0, #1
	cmp r6, #0
	moveq r0, #0
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02158BA8: .word gFieldEnvData
	arm_func_end FUN_ov132_021589dc

	arm_func_start FUN_ov132_02158bac
FUN_ov132_02158bac: ; 0x02158BAC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x2c
	mov r0, r2
	mov r9, r3
	ldr r5, [r0]
	ldr r0, [r9]
	ldr r8, [sp, #0x50]
	str r0, [sp, #0xc]
	mov r0, r1
	ldrh r0, [r0, #0x52]
	str r1, [sp, #0x10]
	ldr r1, [sp, #0x10]
	cmp r8, #0
	str r0, [sp, #8]
	ldrne r0, [sp, #8]
	ldr r7, [sp, #0x54]
	strneh r0, [r8]
	mov r0, r7
	ldr r11, [r1]
	str r2, [sp]
	mov r6, #0
	bl _Z17GetTeamGoalBoundsi
	movs r4, r0
	addeq sp, sp, #0x2c
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r1, #0
	add r0, sp, #0x14
	mov r2, #8
	bl MI_CpuFill8
	mov r1, r7, lsr #0x1f
	rsb r0, r1, r7, lsl #31
	add r1, r1, r0, ror #31
	add r2, r7, #1
	mov r3, #0x4800
	add r0, sp, #0x14
	str r3, [r0, r1, lsl #2]
	mov r1, r2, lsr #0x1f
	rsb r0, r1, r2, lsl #31
	add r1, r1, r0, ror #31
	mov r2, #0x800
	add r0, sp, #0x14
	str r2, [r0, r1, lsl #2]
	ldr r0, [r4, #8]
	ldr r1, [r4]
	add r12, r0, #0x800
	cmp r7, #0
	sub r3, r1, #0x800
	ldreq r0, [sp, #0x14]
	sub lr, r3, #0x4000
	rsbeq r1, r0, #0
	ldrne r1, [sp, #0x14]
	ldr r0, [r4, #4]
	cmp r7, #0
	add r0, r0, r1
	str r0, [sp, #0x14]
	ldreq r0, [sp, #0x18]
	ldr r1, [r4, #0xc]
	rsbeq r0, r0, #0
	streq r0, [sp, #4]
	ldrne r0, [sp, #0x18]
	add r10, r12, #0x4000
	strne r0, [sp, #4]
	ldr r0, [sp, #4]
	cmp r11, r3
	add r0, r1, r0
	mov r2, #0
	str r0, [sp, #0x18]
	blt _02158CEC
	cmp r5, r3
	bgt _02158CEC
	mov r1, r3, lsl #1
	ldr r2, [sp, #0x14]
	str r0, [sp, #0x28]
	add r0, r1, #0x800
	str r3, [sp, #0x1c]
	str r2, [sp, #0x20]
	str r3, [sp, #0x24]
_02158CE4:
	sub r5, r0, r5
	b _02158D94
_02158CEC:
	cmp r11, r10
	blt _02158D24
	cmp r5, r10
	bgt _02158D24
	mov r0, r10, lsl #1
	ldr r1, [sp, #0x14]
	ldr r2, [sp, #0x18]
	str r1, [sp, #0x20]
	add r1, r0, #0x800
	mov r0, #0
	str r2, [sp, #0x28]
	str r10, [sp, #0x1c]
	str r10, [sp, #0x24]
	b _02158D8C
_02158D24:
	cmp r11, r12
	bgt _02158D58
	cmp r5, r12
	blt _02158D58
	mov r0, r12, lsl #1
	ldr r2, [sp, #0x14]
	ldr r1, [sp, #0x18]
	str r2, [sp, #0x20]
	sub r0, r0, #0x800
	str r12, [sp, #0x1c]
	str r12, [sp, #0x24]
	str r1, [sp, #0x28]
	b _02158CE4
_02158D58:
	cmp r11, lr
	bgt _02158D98
	cmp r5, lr
	blt _02158D98
	mov r0, lr, lsl #1
	ldr r1, [sp, #0x14]
	ldr r2, [sp, #0x18]
	str r1, [sp, #0x20]
	sub r1, r0, #0x800
	mov r0, #0
	str r2, [sp, #0x28]
	str lr, [sp, #0x1c]
	str lr, [sp, #0x24]
_02158D8C:
	strb r0, [sp, #0x58]
	sub r5, r1, r5
_02158D94:
	mov r2, #1
_02158D98:
	cmp r2, #0
	beq _02158DEC
	ldr r0, [sp, #0x10]
	ldr r1, [sp, #0x10]
	ldrh r2, [r0, #0x52]
	ldr r0, [r0]
	ldr r1, [r1, #4]
	add r3, sp, #0x1c
	bl _Z18CalcAngleDiffShorttt
	cmp r0, #0
	beq _02158DEC
	ldr r0, [sp, #8]
	mov r1, #0x4000
	bl _Z22ReflectAngleHorizontalti
	cmp r8, #0
	strneh r0, [r8]
	ldr r0, [sp]
	orr r6, r6, #1
	str r5, [r0]
	ldr r0, [sp, #0xc]
	str r0, [r9]
_02158DEC:
	ldrb r0, [sp, #0x58]
	cmp r0, #0
	beq _02158E44
	cmp r7, #0
	beq _02158E28
	cmp r7, #1
	bne _02158E28
	ldr r1, [r4, #4]
	ldr r0, [r9]
	add r1, r1, #0x4000
	cmp r0, r1
	addlt r0, r1, #1
	strlt r0, [r9]
	orrlt r6, r6, #2
	b _02158E44
_02158E28:
	ldr r1, [r4, #0xc]
	ldr r0, [r9]
	sub r1, r1, #0x4000
	cmp r0, r1
	subgt r0, r1, #1
	strgt r0, [r9]
	orrgt r6, r6, #2
_02158E44:
	mov r0, r6
	add sp, sp, #0x2c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	arm_func_end FUN_ov132_02158bac

	arm_func_start FUN_ov132_02158e50
FUN_ov132_02158e50: ; 0x02158E50
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x18
	mov r8, r1
	ldrb r0, [r8, #0x5b]
	mov r7, r2
	mov r6, r3
	tst r0, #4
	movne r0, #1
	moveq r0, #0
	cmp r0, #0
	addne sp, sp, #0x18
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r9, [r8, #0x10]
	ldr lr, [r8, #0xc]
	ldmia r8, {r4, r12}
	ldr r3, [r8, #0x1c]
	ldr r2, [r8, #0x18]
	ldr r1, [r8, #0x48]
	mov r5, #0
	str r4, [sp, #8]
	mov r0, r5
	str lr, [sp, #0x10]
	str r9, [sp, #0x14]
	str r12, [sp, #0xc]
	str r2, [sp]
	str r3, [sp, #4]
	cmp r1, #0
	ldr r4, _021590C8 ; =0x0209A7FC
	bge _02158ED4
	ldrb r1, [r8, #0x5a]
	cmp r1, #0
	moveq r0, #1
_02158ED4:
	cmp r0, #0
	beq _02158EEC
	add r0, sp, #0
	bl _Z17IsFieldPosInvalidPKv
	cmp r0, #0
	moveq r5, #1
_02158EEC:
	ldr r0, [sp, #8]
	cmp r5, #0
	movne r5, #1
	ldr r1, [sp, #0xc]
	moveq r5, #0
	bl _Z18IsPosInFieldBoundsll
	cmp r0, #0
	bne _02159094
	ldrb r0, [r8, #0x5b]
	tst r0, #1
	movne r0, #1
	moveq r0, #0
	cmp r0, #0
	bne _02159058
	ldr r0, [sp, #0x10]
	ldr r1, [sp, #0x14]
	bl _Z18IsPosInFieldBoundsll
	cmp r0, #0
	addne sp, sp, #0x18
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	cmp r7, #0
	bne _02159058
	ldr r0, [sp, #0x10]
	ldr r1, [r4]
	cmp r0, r1
	ldrlt r0, [sp, #8]
	cmplt r0, r1
	bge _02158F8C
	cmp r5, #0
	beq _02158F80
	ldr r0, [sp]
	cmp r0, r1
	bge _02158FD0
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02158F80:
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02158F8C:
	ldr r0, [sp, #0x10]
	ldr r1, [r4, #8]
	cmp r0, r1
	ldrgt r0, [sp, #8]
	cmpgt r0, r1
	ble _02158FD0
	cmp r5, #0
	beq _02158FC4
	ldr r0, [sp]
	cmp r0, r1
	ble _02158FD0
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02158FC4:
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02158FD0:
	ldr r0, [sp, #0x14]
	ldr r1, [r4, #4]
	cmp r0, r1
	ldrlt r0, [sp, #0xc]
	cmplt r0, r1
	bge _02159014
	cmp r5, #0
	beq _02159008
	ldr r0, [sp, #4]
	cmp r0, r1
	bge _02159058
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02159008:
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02159014:
	ldr r0, [sp, #0x14]
	ldr r1, [r4, #0xc]
	cmp r0, r1
	ldrgt r0, [sp, #0xc]
	cmpgt r0, r1
	ble _02159058
	cmp r5, #0
	beq _0215904C
	ldr r0, [sp, #4]
	cmp r0, r1
	ble _02159058
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0215904C:
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02159058:
	ldrb r0, [r8, #0x5b]
	tst r0, #1
	movne r0, #1
	moveq r0, #0
	cmp r0, #0
	bne _02159088
	ldr r0, [r8, #0x48]
	cmp r0, #0
	movge r0, #1
	movlt r0, #0
	cmp r0, #0
	beq _021590BC
_02159088:
	add sp, sp, #0x18
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02159094:
	cmp r6, #0
	beq _021590BC
	ldr r0, [sp, #8]
	ldr r1, [sp, #0xc]
	ldr r2, [r8, #8]
	bl _Z14IsPosInGoalNetlll
	cmp r0, #0
	addne sp, sp, #0x18
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_021590BC:
	mov r0, #0
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_021590C8: .word gFieldBounds
	arm_func_end FUN_ov132_02158e50

	arm_func_start FUN_ov132_021590cc
FUN_ov132_021590cc: ; 0x021590CC
	ldr r3, [r0, #4]
	ldr r2, [r1]
	ldr r0, [r3, #0xdc]
	sub r0, r0, #0x20000
	cmp r2, r0
	strlt r0, [r1]
	blt _021590F8
	ldr r0, [r3, #0xe4]
	add r0, r0, #0x20000
	cmp r2, r0
	strgt r0, [r1]
_021590F8:
	ldr r0, [r3, #0xe0]
	ldr r2, [r1, #4]
	sub r0, r0, #0x3a000
	cmp r2, r0
	strlt r0, [r1, #4]
	bxlt lr
	ldr r0, [r3, #0xe8]
	add r0, r0, #0x3a000
	cmp r2, r0
	strgt r0, [r1, #4]
	bx lr
	arm_func_end FUN_ov132_021590cc

	arm_func_start _ZN12CBallPhysics13getStepLengthEv
_ZN12CBallPhysics13getStepLengthEv: ; 0x02159124
	ldr r2, [r0, #8]
	ldr r0, [r1, #0x38]
	smull r1, r0, r2, r0
	adds r2, r1, #0x800
	adc r1, r0, #0
	mov r0, r2, lsr #0xc
	orr r0, r0, r1, lsl #20
	bx lr
	arm_func_end _ZN12CBallPhysics13getStepLengthEv

	arm_func_start FUN_ov132_02159144
FUN_ov132_02159144: ; 0x02159144
	ldr r2, [r1, #0x44]
	ldr r0, [r0, #8]
	add r0, r2, r0
	str r0, [r1, #0x44]
	bx lr
	arm_func_end FUN_ov132_02159144

	arm_func_start FUN_ov132_02159158
FUN_ov132_02159158: ; 0x02159158
	ldr r2, [r1, #0x44]
	ldr r0, [r0, #8]
	sub r0, r2, r0
	str r0, [r1, #0x44]
	bx lr
	arm_func_end FUN_ov132_02159158

	arm_func_start FUN_ov132_0215916c
FUN_ov132_0215916c: ; 0x0215916C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r8, r1
	ldr r6, [r8, #0x44]
	ldr r4, [r8, #0x3c]
	smull r5, r1, r6, r6
	smull r7, r6, r4, r6
	adds r7, r7, #0x800
	adc r4, r6, #0
	adds r5, r5, #0x800
	ldr r6, _0215925C ; 0x02099EF0
	mov r9, r0
	mov lr, r7, lsr #0xc
	ldr r0, [r6]
	mov r7, r2
	ldr r2, [r9, #4]
	mov r6, r3
	adc r3, r1, #0
	mov r1, r5, lsr #0xc
	orr r1, r1, r3, lsl #20
	ldr r11, _02159260 ; =0x00004E66
	ldr r5, [r0, #0x288]
	orr lr, lr, r4, lsl #20
	add r2, r2, #0xec
	ldr r4, [r8, #0x30]
	ldr r10, [r8, #0x40]
	mov r0, r1, asr #0x1f
	umull r12, r3, r1, r11
	mla r3, r0, r11, r3
	adds r1, r12, #0x800
	adc r0, r3, #0
	mov r1, r1, lsr #0xc
	orr r1, r1, r0, lsl #20
	sub r0, lr, r1
	add r0, r10, r0
	str r0, [r8, #0x30]
	mov r0, r7
	mov r1, r6
	bl _Z18IsCoordInFieldRectllPK9FieldRect
	cmp r0, #0
	bne _02159228
	ldr r2, [r9, #4]
	mov r0, r7
	mov r1, r6
	add r2, r2, #0xfc
	bl _Z18IsCoordInFieldRectllPK9FieldRect
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02159228:
	cmp r4, r5
	bgt _02159240
	ldr r0, [r8, #0x30]
	cmp r0, r5
	subgt r0, r5, #1
	strgt r0, [r8, #0x30]
_02159240:
	cmp r4, r5
	ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r8, #0x30]
	cmp r0, r5
	addlt r0, r5, #1
	strlt r0, [r8, #0x30]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215925C: .word gUtilGame
_02159260: .word 0x00004E66
	arm_func_end FUN_ov132_0215916c

	arm_func_start FUN_ov132_02159264
FUN_ov132_02159264: ; 0x02159264
	ldrh r2, [r1, #0x56]
	ldr r0, [r1, #0x38]
	add r0, r2, r0, asr #5
	strh r0, [r1, #0x56]
	bx lr
	arm_func_end FUN_ov132_02159264

	arm_func_start FUN_ov132_02159278
FUN_ov132_02159278: ; 0x02159278
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r1
	ldr r0, [r7, #0x30]
	mov r6, r2
	mov r5, r3
	mov r4, #0
	cmp r0, #0
	ldmgtfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrb r0, [r7, #0x5a]
	cmp r0, #0
	beq _021592B0
	ldr r0, [r7, #0x3c]
	cmp r0, #0x5000
	blt _021592D4
_021592B0:
	ldrb r0, [sp, #0x1c]
	cmp r0, #0
	ldrneb r0, [r7, #0x5a]
	cmpne r0, #2
	ldrne r0, [sp, #0x18]
	cmpne r0, #5
	beq _021592D4
	mov r0, #1
	bl _Z20NotifyMatchBallEventi
_021592D4:
	ldrb r0, [sp, #0x1c]
	cmp r0, #0
	ldrneb r0, [r7, #0x5a]
	cmpne r0, #2
	beq _02159310
	ldr r0, _021594AC ; =g3DFieldSprite
	ldr r0, [r0]
	bl FUN_ov1_020e3cd0
	ldr r0, _021594B0 ; =0x020A0640
	ldrb r0, [r0, #0x1a]
	cmp r0, #0
	beq _02159310
	mov r0, r7
	mov r1, #1
	bl _ZN9BallState13setBallFlag10Ei
_02159310:
	ldrb r0, [r7, #0x5a]
	str r6, [r7, #0x20]
	str r5, [r7, #0x24]
	cmp r0, #2
	beq _021593CC
	ldr r1, [r7, #0x38]
	ldr r0, _021594B4 ; =0x00000CCD
	umull r3, r2, r1, r0
	mla r2, r1, r4, r2
	mov r1, r1, asr #0x1f
	mla r2, r1, r0, r2
	adds r3, r3, #0x800
	ldr r1, [r7, #0x40]
	adc r2, r2, r4
	mov r3, r3, lsr #0xc
	orr r3, r3, r2, lsl #20
	cmp r1, #0
	mov r1, #0x800
	str r3, [r7, #0x38]
	ldrle r1, [r7, #0x3c]
	ble _02159394
	ldr r2, [r7, #0x44]
	add r0, r0, #0x9000
	umull r5, r3, r2, r0
	mla r3, r2, r4, r3
	mov r2, r2, asr #0x1f
	mla r3, r2, r0, r3
	adds r5, r5, r1
	adc r1, r3, r4
	mov r2, r5, lsr #0xc
	ldr r0, [r7, #0x3c]
	orr r2, r2, r1, lsl #20
	sub r1, r2, r0
_02159394:
	ldr r0, _021594B8 ; =0x00000B33
	umull r3, r2, r1, r0
	mla r2, r1, r4, r2
	mov r1, r1, asr #0x1f
	mla r2, r1, r0, r2
	adds r3, r3, #0x800
	adc r1, r2, r4
	mov r0, r3, lsr #0xc
	orr r0, r0, r1, lsl #20
	ldr r1, [r7, #0x38]
	str r0, [r7, #0x3c]
	bl FX_Atan2Idx
	strh r0, [r7, #0x50]
	b _021593E4
_021593CC:
	ldr r0, [r7, #0x38]
	cmp r0, #0
	ble _021593E4
	subs r0, r0, #0x800
	str r0, [r7, #0x38]
	strmi r4, [r7, #0x38]
_021593E4:
	ldrb r0, [r7, #0x5a]
	cmp r0, #0
	ldrne r0, [r7, #0x3c]
	ldrne r5, _021594B4 ; =0x00000CCD
	cmpne r0, r5
	mov r0, r7
	bge _02159478
	mov r1, #2
	str r4, [r7, #0x3c]
	bl _ZN9BallState12setNoArcFlagEh
	ldr r0, [r7, #0x38]
	cmp r0, r5
	bge _02159480
	ldr r5, [r7]
	mov r6, #0x80000000
	ldr r3, [r7, #4]
	ldr r2, [r7, #8]
	mov r0, r7
	mov r1, #1
	str r6, [r7, #0x18]
	str r6, [r7, #0x1c]
	str r5, [r7, #0xc]
	str r3, [r7, #0x10]
	str r2, [r7, #0x14]
	bl _ZN9BallState14setBallStoppedEi
	mov r0, r7
	mov r1, r4
	bl _ZN9BallState13setBallLockedEi
	str r4, [r7, #0x34]
	str r4, [r7, #0x38]
	str r4, [r7, #0x3c]
	str r4, [r7, #0x30]
	str r4, [r7, #0x40]
	strb r4, [r7, #0x5c]
	strh r4, [r7, #0x54]
	strb r4, [r7, #0x58]
	b _02159480
_02159478:
	mov r1, #1
	bl _ZN9BallState12setNoArcFlagEh
_02159480:
	mov r0, r7
	mov r1, r4
	str r4, [r7, #0x44]
	str r4, [r7, #0x40]
	str r4, [r7, #0x30]
	strh r4, [r7, #0x54]
	bl _ZN9BallState14setShootFlag40Ei
	ldrb r0, [r7, #0x5c]
	cmp r0, #1
	strneb r4, [r7, #0x5c]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021594AC: .word g3DFieldSprite
_021594B0: .word gGameData
_021594B4: .word 0x00000CCD
_021594B8: .word 0x00000B33
	arm_func_end FUN_ov132_02159278

	arm_func_start FUN_ov132_021594bc
FUN_ov132_021594bc: ; 0x021594BC
	stmfd sp!, {r3, r4, r5, lr}
	ldrh r12, [r1, #0x52]
	ldmib r1, {r4, lr}
	ldr r5, [r1]
	mov r12, r12, asr #8
	str r5, [r1, #0xc]
	str r4, [r1, #0x10]
	str lr, [r1, #0x14]
	strb r12, [r1, #0x5d]
	ldr r0, [sp, #0x10]
	stmia r1, {r2, r3}
	str r0, [r1, #8]
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end FUN_ov132_021594bc

	arm_func_start FUN_ov132_021594f0
FUN_ov132_021594f0: ; 0x021594F0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x100
	mov r5, r0
	mov r8, r1
	mov r7, r2
	mov r9, #0
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	mov r4, r0
	mov r0, #0x64
	bl _ZN6Random5RandBEm
	mov r6, r0
	mov r0, r5
	bl FUN_ov132_02159afc
	cmp r0, #0
	beq _02159544
	ldrsb r0, [r4, #2]
	cmp r0, #0
	moveq r0, #1
	movne r0, r9
	cmp r8, r0
	moveq r6, #0x64
_02159544:
	ldrsb r0, [r4, #2]
	add r2, sp, #0x80
	mov r1, r8
	cmp r8, r0
	mov r0, r5
	mov r3, #1
	moveq r6, #0
	bl FUN_ov132_0215a168
	mov r5, r0
	cmp r5, #0
	ble _0215960C
	cmp r6, #0x32
	bhs _0215960C
	mov r0, #0
	mov r6, r0
	cmp r5, #0
	ble _021595B0
	add r2, sp, #0
_0215958C:
	sub r3, r5, r6
	mov r1, r6, lsl #1
	add r3, r3, r3, lsl #2
	strh r3, [r2, r1]
	ldrh r1, [r2, r1]
	add r6, r6, #1
	cmp r6, r5
	add r0, r0, r1
	blt _0215958C
_021595B0:
	bl _ZN6Random5RandBEm
	cmp r5, #0
	mov r6, #0
	ble _021595F0
	add r2, sp, #0
_021595C4:
	mov r3, r6, lsl #1
	ldrh r1, [r2, r3]
	sub r0, r0, r1
	cmp r0, #0
	addle r0, sp, #0x80
	ldrleh r0, [r0, r3]
	strle r0, [r7]
	ble _021595F0
	add r6, r6, #1
	cmp r6, r5
	blt _021595C4
_021595F0:
	mov r0, #1
	ldrb r1, [r4, #4]
	mvn r0, r0, lsl r8
	and r0, r1, r0
	add sp, sp, #0x100
	strb r0, [r4, #4]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0215960C:
	ldrb r1, [r4, #4]
	mov r0, #1
	orr r0, r1, r0, lsl r8
	strb r0, [r4, #4]
	str r9, [r7]
	add sp, sp, #0x100
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	arm_func_end FUN_ov132_021594f0

	arm_func_start FUN_ov132_02159628
FUN_ov132_02159628: ; 0x02159628
	ldrb r1, [r1]
	cmp r1, #4
	addls pc, pc, r1, lsl #2
	bx lr
_02159638: ; jump table
	bx lr ; case 0
	b _0215964C ; case 1
	b _02159654 ; case 2
	b _0215965C ; case 3
	b _02159664 ; case 4
_0215964C:
	mov r0, #0x19
	bx lr
_02159654:
	mov r0, #0x19
	bx lr
_0215965C:
	mov r0, #0x1b
	bx lr
_02159664:
	mov r0, #9
	bx lr
	arm_func_end FUN_ov132_02159628

	arm_func_start FUN_ov132_0215966c
FUN_ov132_0215966c: ; 0x0215966C
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x24
	str r1, [sp, #0x10]
	ldrsb r1, [r1]
	mov r6, #0
	add r2, sp, #0x1c
	ldr r5, _021597C8 ; =gLogicThink
	mov r10, r0
	mov r0, r5
	str r6, [r2]
	str r6, [r2, #4]
	mov r4, r6
	bl _ZN11CLogicThink17getTacticsCmdInfoEm
	str r0, [sp, #0x18]
	ldr r0, [sp, #0x10]
	ldrsb r1, [r0, #1]
	mov r0, r5
	bl _ZN11CLogicThink17getTacticsCmdInfoEm
	str r0, [sp, #0x14]
_021596B8:
	cmp r6, #0
	ldreq r0, [sp, #0x10]
	ldreqsb r8, [r0, #2]
	beq _021596DC
	ldr r0, [sp, #0x10]
	mov r8, #1
	ldrsb r0, [r0, #2]
	cmp r0, #0
	movne r8, #0
_021596DC:
	cmp r6, #0
	ldreq r9, [sp, #0x18]
	ldrne r9, [sp, #0x14]
	cmp r9, #0
	beq _02159774
	ldr r0, [sp, #0x10]
	mov r1, #1
	ldrb r0, [r0, #4]
	tst r0, r1, lsl r8
	moveq r1, #0
	cmp r1, #0
	bne _02159774
	mov r0, r10
	mov r1, r9
	bl FUN_ov132_02159628
	mov r5, r0
	mov r7, #0
	add r11, sp, #0x1c
_02159724:
	mov r0, r10
	mov r1, r8
	mov r2, r7
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r1, r0
	beq _02159768
	str r4, [sp]
	mov r0, #2
	stmib sp, {r0, r4}
	mov r0, r10
	mov r2, r4
	mov r3, r5
	str r9, [sp, #0xc]
	bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
	ldr r1, [r11, r6, lsl #2]
	add r0, r1, r0
	str r0, [r11, r6, lsl #2]
_02159768:
	add r7, r7, #1
	cmp r7, #0xb
	blt _02159724
_02159774:
	add r6, r6, #1
	cmp r6, #2
	blt _021596B8
	ldr r5, [sp, #0x1c]
	ldr r0, [sp, #0x10]
	ldr r4, [sp, #0x20]
	mov r1, r5
	bl FUN_ov132_0215a530
	ldr r0, [sp, #0x10]
	mov r1, r4
	bl FUN_ov132_0215a568
	cmp r5, r4
	ldrlt r0, [sp, #0x10]
	movlt r1, #2
	ldrge r0, [sp, #0x10]
	movge r1, #1
	strb r1, [r0, #3]
	ldr r0, [sp, #0x10]
	ldrb r0, [r0, #3]
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_021597C8: .word gLogicThink
	arm_func_end FUN_ov132_0215966c

	arm_func_start FUN_ov132_021597cc
FUN_ov132_021597cc: ; 0x021597CC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r8, r0
	mov r7, r1
	mov r6, r2
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	mov r4, r0
	mov r0, r8
	ldrsb r5, [r4, #2]
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	bne _0215980C
	cmp r5, #0
	streqb r7, [r4]
	streqb r6, [r4, #1]
	strneb r6, [r4]
	strneb r7, [r4, #1]
_0215980C:
	mov r0, r8
	bl _ZN9CUtilGame14isEventPlayingEv
	mov r0, r8
	mov r1, r4
	bl FUN_ov132_0215966c
	mov r4, r0
	sub r0, r4, #1
	cmp r0, #1
	bhi _02159838
	mov r0, r8
	bl FUN_ov132_021598d8
_02159838:
	mov r0, r4
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_021597cc

	arm_func_start _ZN9CUtilGame19finishActiveTacticsEv
_ZN9CUtilGame19finishActiveTacticsEv: ; 0x02159840
	stmfd sp!, {r4, r5, r6, lr}
	mov r6, #0
	mov r1, r6
	bl _ZN9CUtilGame17setMatchPlayStateEh
	ldr r4, _021598D0 ; =g3DFieldSprite
	ldr r0, [r4]
	bl FUN_ov1_020e39b8
	ldr r0, [r4]
	bl _Z24UpdatePlayScreenHudTimeri
	ldr r4, _021598D4 ; 0x02099EF0
	ldr r0, [r4]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	mov r1, #3
	mov r5, r0
	bl FUN_ov132_0215a494
	cmp r0, #0
	beq _02159898
	ldrsb r1, [r5, #2]
	ldr r0, [r4]
	mov r2, #0xf
	bl FUN_ov132_02159a5c
	ldmfd sp!, {r4, r5, r6, pc}
_02159898:
	mov r0, r5
	mov r1, #4
	bl FUN_ov132_0215a494
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldrsb r0, [r5, #2]
	mov r2, #0xf
	cmp r0, #0
	ldr r0, _021598D4 ; 0x02099EF0
	moveq r6, #1
	ldr r0, [r0]
	mov r1, r6
	bl FUN_ov132_02159a5c
	ldmfd sp!, {r4, r5, r6, pc}
_021598D0: .word g3DFieldSprite
_021598D4: .word gUtilGame
	arm_func_end _ZN9CUtilGame19finishActiveTacticsEv

	arm_func_start FUN_ov132_021598d8
FUN_ov132_021598d8: ; 0x021598D8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mov r9, r0
	add r8, r9, #0x214
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	mov r7, #0
	mov r5, r7
	mov r6, #1
	mov r4, r7
	mov r10, #0x100
_02159904:
	mov r0, r9
	mov r1, r7
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0215994C
	ldr r1, [r0, #0x88]
	ldrh r1, [r1, #0x1e]
	strh r1, [r8, #2]
	ldr r1, [r0, #0x84]
	ldrh r1, [r1, #0x16]
	tst r1, #0x100
	movne r1, r6
	moveq r1, r5
	strb r1, [r8]
	ldr r2, [r0, #0x88]
	mov r1, r10
	strh r4, [r2, #0x1e]
	bl _ZN4Unit16removeFieldFlagsEt
_0215994C:
	add r7, r7, #1
	cmp r7, #0x16
	add r8, r8, #4
	blt _02159904
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	arm_func_end FUN_ov132_021598d8

	arm_func_start FUN_ov132_02159960
FUN_ov132_02159960: ; 0x02159960
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r6, r0
	add r5, r6, #0x214
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
	mov r4, #0
	mov r8, #0x100
	ldr r7, _021599F4 ; =0x0209A2C0
	b _021599D8
_02159988:
	mov r0, r6
	mov r1, r4
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	ldrnesh r2, [r0, #0x94]
	ldrne r1, [r7, #0x48]
	cmpne r2, r1
	beq _021599D0
	ldr r3, [r0, #0x88]
	ldrh r1, [r5, #2]
	ldrh r2, [r3, #0x1e]
	add r1, r1, r2
	strh r1, [r3, #0x1e]
	ldrb r1, [r5]
	cmp r1, #0
	beq _021599D0
	mov r1, r8
	bl _ZN4Unit13addFieldFlagsEt
_021599D0:
	add r4, r4, #1
	add r5, r5, #4
_021599D8:
	cmp r4, #0x16
	blt _02159988
	add r0, r6, #0x214
	mov r1, #0
	mov r2, #0x58
	bl MI_CpuFill8
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_021599F4: .word gBall
	arm_func_end FUN_ov132_02159960

	arm_func_start FUN_ov132_021599f8
FUN_ov132_021599f8: ; 0x021599F8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r8, #0
	mov r5, r0
	mov r4, r1
	mov r6, r8
	mov r7, #1
_02159A10:
	mov r0, r5
	mov r1, r4
	mov r2, r8
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	cmp r0, #0
	beq _02159A48
	ldr r0, [r0, #0x84]
	ldrh r0, [r0, #0x16]
	tst r0, #0x100
	movne r0, r7
	moveq r0, r6
	cmp r0, #0
	movne r0, #1
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
_02159A48:
	add r8, r8, #1
	cmp r8, #0xb
	blt _02159A10
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_021599f8

	arm_func_start FUN_ov132_02159a5c
FUN_ov132_02159a5c: ; 0x02159A5C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r4, #0
_02159A70:
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r1, r0
	beq _02159A94
	mov r0, r7
	mov r2, r5
	bl _ZN9CUtilGame18setUnitFreezeTimerEP4Uniti
_02159A94:
	add r4, r4, #1
	cmp r4, #0xb
	blt _02159A70
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_02159a5c

	arm_func_start FUN_ov132_02159aa4
FUN_ov132_02159aa4: ; 0x02159AA4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	movs r6, r2
	mov r7, r1
	mov r4, #1
	beq _02159AF4
	mov r5, #0
	bl _Z20SetMatchCameraTargetii
	cmp r7, r0
	bne _02159AEC
	sub r0, r6, #2
	mov r1, r5
	cmp r0, #5
	bhi _02159AE4
	mov r0, r4, lsl r0
	tst r0, #0x23
	movne r1, r4
_02159AE4:
	cmp r1, #0
	movne r5, #1
_02159AEC:
	cmp r5, #0
	moveq r4, #0
_02159AF4:
	mov r0, r4
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_02159aa4

	arm_func_start FUN_ov132_02159afc
FUN_ov132_02159afc: ; 0x02159AFC
	stmfd sp!, {r3, lr}
	bl _ZN9CUtilGame14getBallZoneIdxEv
	sub r2, r0, #2
	cmp r2, #5
	mov r0, #0
	ldmhifd sp!, {r3, pc}
	mov r1, #1
	mov r2, r1, lsl r2
	tst r2, #0x23
	movne r0, r1
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov132_02159afc

	arm_func_start FUN_ov132_02159b28
FUN_ov132_02159b28: ; 0x02159B28
	stmfd sp!, {r4, r5, r6, lr}
	mov r4, r0
	mov r6, r1
	mov r5, #0
	bl _ZN9CUtilGame22isEncountCheckDisabledEv
	cmp r0, #0
	movne r0, r5
	ldmnefd sp!, {r4, r5, r6, pc}
	mov r0, r4
	bl _ZN9CUtilGame16isCutsceneActiveEv
	cmp r0, #0
	movne r0, r5
	ldmnefd sp!, {r4, r5, r6, pc}
	mov r0, r4
	mov r1, r6
	mov r2, #1
	bl FUN_ov132_02159fd8
	cmp r0, #0
	moveq r0, r5
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldr r0, _02159BFC ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame14getBallZoneIdxEv
	mov r2, r0
	mov r0, r4
	mov r1, r6
	bl FUN_ov132_02159aa4
	cmp r0, #0
	moveq r0, r5
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldr r0, _02159C00 ; =0x020A0640
	ldrb r2, [r0, #0x8f]
	ldr r1, [r0]
	cmp r2, #1
	bne _02159BC4
	ldr r0, _02159C04 ; =0x00002328
	cmp r1, r0
	movlo r0, r5
	ldmlofd sp!, {r4, r5, r6, pc}
_02159BC4:
	ldr r1, [r4, #0x4c0]
	ldr r0, _02159C08 ; =0x51EB851F
	add r3, r1, #1
	umull r0, r1, r3, r0
	mov r1, r1, lsr #5
	mov r2, #0x64
	umull r0, r1, r2, r1
	subs r1, r3, r0
	str r3, [r4, #0x4c0]
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, pc}
	mov r0, r4
	bl FUN_ov132_02159c0c
	ldmfd sp!, {r4, r5, r6, pc}
_02159BFC: .word gUtilGame
_02159C00: .word gGameData
_02159C04: .word 0x00002328
_02159C08: .word 0x51EB851F
	arm_func_end FUN_ov132_02159b28

	arm_func_start FUN_ov132_02159c0c
FUN_ov132_02159c0c: ; 0x02159C0C
	stmfd sp!, {r4, lr}
	bl _Z14GetUserTeamIdxv
	mov r4, r0
	bl _Z18GetOpponentTeamIdxv
	ldr r2, _02159C58 ; =0x020A06D8
	ldrb r1, [r2, r4]
	ldrb r0, [r2, r0]
	sub r0, r1, r0
	add r0, r0, r0, lsl #2
	adds r4, r0, #5
	movmi r4, #0
	cmp r4, #0x14
	mov r0, #0x64
	movgt r4, #0x14
	bl _ZN6Random5RandBEm
	cmp r0, r4
	movlt r0, #1
	movge r0, #0
	ldmfd sp!, {r4, pc}
_02159C58: .word gMatchBattleCtrl
	arm_func_end FUN_ov132_02159c0c

	arm_func_start FUN_ov132_02159c5c
FUN_ov132_02159c5c: ; 0x02159C5C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r5, r0
	mov r6, r1
	mov r4, r2
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	bne _02159CA0
	mov r0, r5
	bl FUN_ov132_02159afc
	cmp r0, #0
	beq _02159CA0
	mov r0, r5
	mov r1, r6
	mov r2, #1
	bl FUN_ov132_02159fd8
	cmp r0, #0
	bne _02159CA8
_02159CA0:
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02159CA8:
	mov r0, r5
	bl _ZN9CUtilGame14getBallZoneIdxEv
	cmp r0, #7
	bne _02159CD0
	ldr r0, _02159D68 ; =0x0209A2C0
	ldr r0, [r0, #0x48]
	cmp r0, #0
	movlt r0, #0
	ldmltfd sp!, {r4, r5, r6, r7, r8, pc}
	b _02159CD8
_02159CD0:
	add r0, r5, #0x300
	ldrsb r0, [r0, #0x34]
_02159CD8:
	bl _Z7GetUniti
	mov r7, r0
	cmp r7, #0
	beq _02159CF8
	mov r0, r7
	bl _ZN4Unit10getTeamIdxEv
	cmp r6, r0
	beq _02159D00
_02159CF8:
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02159D00:
	mov r0, r5
	bl FUN_ov132_02159c0c
	cmp r0, #0
	beq _02159D60
	ldr r6, _02159D6C ; =0x0209A720
	mov r0, r7
	ldr r2, [r6, #0xec]
	ldr r1, [r6, #0xf4]
	add r1, r2, r1
	mov r8, r1, asr #1
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	mov r0, r5
	mov r2, #0
	bl _ZN9CUtilGame12getGoalLineYEil
	str r0, [r4, #4]
	str r8, [r4]
	ldr r2, [r6, #0xd8]
	mov r0, r5
	mov r1, r7
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	moveq r0, #1
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
_02159D60:
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02159D68: .word gBall
_02159D6C: .word gFieldEnvData
	arm_func_end FUN_ov132_02159c5c

	arm_func_start _ZN9CUtilGame17allocTacticsStateEv
_ZN9CUtilGame17allocTacticsStateEv: ; 0x02159D70
	stmfd sp!, {r4, lr}
	ldr r1, _02159DE8 ; =0x020A0640
	ldrb r1, [r1, #0x1a]
	cmp r1, #0
	beq _02159DA0
	ldr r1, _02159DEC ; =0x0209AEC0
	ldrb r1, [r1, #0x64]
	cmp r1, #0
	moveq r1, #0
	streqb r1, [r0, #0x1a5]
	ldreq r0, [r0, #0x20c]
	ldmeqfd sp!, {r4, pc}
_02159DA0:
	add r1, r0, #0x100
	ldrsb r2, [r1, #0xa5]
	add r2, r2, #1
	strb r2, [r0, #0x1a5]
	ldrsb r1, [r1, #0xa5]
	cmp r1, #4
	movge r1, #0
	strgeb r1, [r0, #0x1a5]
	add r1, r0, #0x100
	ldrsb r2, [r1, #0xa5]
	ldr r0, [r0, #0x20c]
	mov r1, #0
	add r4, r0, r2, lsl #3
	mov r0, r4
	mov r2, #8
	bl MI_CpuFill8
	mov r0, r4
	ldmfd sp!, {r4, pc}
_02159DE8: .word gGameData
_02159DEC: .word gWirelessUtil
	arm_func_end _ZN9CUtilGame17allocTacticsStateEv

	arm_func_start _ZN9CUtilGame21getActiveTacticsStateEv
_ZN9CUtilGame21getActiveTacticsStateEv: ; 0x02159DF0
	stmfd sp!, {r3, r4, r5, lr}
	ldr r1, _02159E58 ; =0x020A0640
	mov r5, r0
	ldrb r1, [r1, #0x1a]
	add r0, r5, #0x100
	ldrsb r4, [r0, #0xa5]
	cmp r1, #0
	beq _02159E24
	ldr r0, _02159E5C ; =0x0209AEC0
	ldrb r0, [r0, #0x64]
	cmp r0, #0
	ldreq r0, [r5, #0x20c]
	ldmeqfd sp!, {r3, r4, r5, pc}
_02159E24:
	mov r0, r5
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	beq _02159E44
	mov r0, r5
	bl _ZN9CUtilGame22getActiveRecordIndicesEv
	cmp r0, #0
	ldrnesb r4, [r0, #9]
_02159E44:
	cmp r4, #0
	movlt r0, #0
	ldrge r0, [r5, #0x20c]
	addge r0, r0, r4, lsl #3
	ldmfd sp!, {r3, r4, r5, pc}
_02159E58: .word gGameData
_02159E5C: .word gWirelessUtil
	arm_func_end _ZN9CUtilGame21getActiveTacticsStateEv

	arm_func_start FUN_ov132_02159e60
FUN_ov132_02159e60: ; 0x02159E60
	stmfd sp!, {r4, lr}
	mov r4, r1
	bl FUN_ov132_02159afc
	cmp r0, #0
	movne r0, #4
	ldmnefd sp!, {r4, pc}
	ldr r0, _02159EA0 ; =0x0209A2C0
	ldr r0, [r0, #0x48]
	cmp r0, #0
	movlt r0, #0
	ldmltfd sp!, {r4, pc}
	bl _Z14GetUnitTeamIdxi
	cmp r4, r0
	moveq r0, #2
	movne r0, #3
	ldmfd sp!, {r4, pc}
_02159EA0: .word gBall
	arm_func_end FUN_ov132_02159e60

	arm_func_start FUN_ov132_02159ea4
FUN_ov132_02159ea4: ; 0x02159EA4
	stmfd sp!, {r4, lr}
	mov r0, r1
	bl _Z18IsTeamAttackingTopi
	ldr r1, _02159F2C ; =0x0209A2C0
	mov r4, r0
	ldr r0, [r1, #0x48]
	cmp r0, #0
	blt _02159EE0
	bl _Z7GetUniti
	cmp r0, #0
	beq _02159EE0
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	movne r0, #0xa
	ldmnefd sp!, {r4, pc}
_02159EE0:
	cmp r4, #0
	bne _02159F08
	ldr r1, _02159F2C ; =0x0209A2C0
	ldr r0, _02159F30 ; =0x0209A720
	ldr r1, [r1, #4]
	ldr r0, [r0, #0xd8]
	cmp r1, r0
	blt _02159F24
	mov r0, #2
	ldmfd sp!, {r4, pc}
_02159F08:
	ldr r1, _02159F2C ; =0x0209A2C0
	ldr r0, _02159F30 ; =0x0209A720
	ldr r1, [r1, #4]
	ldr r0, [r0, #0xd8]
	cmp r1, r0
	movlt r0, #2
	ldmltfd sp!, {r4, pc}
_02159F24:
	mov r0, #3
	ldmfd sp!, {r4, pc}
_02159F2C: .word gBall
_02159F30: .word gFieldEnvData
	arm_func_end FUN_ov132_02159ea4

	arm_func_start FUN_ov132_02159f34
FUN_ov132_02159f34: ; 0x02159F34
	stmfd sp!, {r3, r4, r5, lr}
	ldr r0, _02159F88 ; =gLogicThink
	mov r5, r2
	mov r4, r3
	bl _ZN11CLogicThink17getTacticsCmdInfoEm
	ldrb r1, [r0]
	cmp r1, #1
	bne _02159F60
	cmp r5, #4
	cmpne r5, #0
	bne _02159F68
_02159F60:
	cmp r1, r5
	bne _02159F80
_02159F68:
	ldrb r0, [r0, #1]
	cmp r0, #1
	cmpne r1, #4
	cmpne r0, r4
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
_02159F80:
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, pc}
_02159F88: .word gLogicThink
	arm_func_end FUN_ov132_02159f34

	arm_func_start FUN_ov132_02159f8c
FUN_ov132_02159f8c: ; 0x02159F8C
	stmfd sp!, {r4, r5, r6, lr}
	ldr r5, _02159FD4 ; =gLogicThink
	mov r6, r2
	mov r0, r5
	bl _ZN11CLogicThink11getTeamInfoEi
	mov r4, r0
	cmp r6, #0
	movle r0, #0
	ldmlefd sp!, {r4, r5, r6, pc}
	mov r0, r5
	mov r1, r6
	bl _ZN11CLogicThink17getTacticsCmdInfoEm
	ldrb r1, [r4, #0x43]
	ldrh r0, [r0, #4]
	cmp r1, r0
	movge r0, #1
	movlt r0, #0
	ldmfd sp!, {r4, r5, r6, pc}
_02159FD4: .word gLogicThink
	arm_func_end FUN_ov132_02159f8c

	arm_func_start FUN_ov132_02159fd8
FUN_ov132_02159fd8: ; 0x02159FD8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	mov r5, r0
	mov r4, r1
	cmp r2, #0
	beq _0215A030
	ldr r0, _0215A090 ; =0x0209A2C0
	ldrb r0, [r0, #0x5c]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	cmp r0, #0
	addne sp, sp, #0x80
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
	mov r0, r5
	mov r1, r4
	bl FUN_ov132_021599f8
	cmp r0, #0
	addne sp, sp, #0x80
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
_0215A030:
	add r6, sp, #0
	mov r8, #0
	mov r0, r5
	mov r1, r4
	mov r2, r6
	mov r3, r8
	bl FUN_ov132_0215a168
	mov r7, r0
	b _0215A07C
_0215A054:
	mov r0, r8, lsl #1
	ldrh r2, [r6, r0]
	mov r0, r5
	mov r1, r4
	bl FUN_ov132_02159f8c
	cmp r0, #0
	addne sp, sp, #0x80
	movne r0, #1
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
	add r8, r8, #1
_0215A07C:
	cmp r8, r7
	blt _0215A054
	mov r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215A090: .word gBall
	arm_func_end FUN_ov132_02159fd8

	arm_func_start FUN_ov132_0215a094
FUN_ov132_0215a094: ; 0x0215A094
	add r0, r0, #0xbe
	cmp r3, #0x40
	add r0, r0, #0x300
	add r0, r0, r1, lsl #7
	movgt r3, #0x40
	sub r1, r3, r2
	add r0, r0, r2, lsl #1
	mov r2, r1, lsl #1
	ldr r12, _0215A0C0 ; =MI_CpuFill8
	mov r1, #0
	bx r12
_0215A0C0: .word MI_CpuFill8
	arm_func_end FUN_ov132_0215a094

	arm_func_start FUN_ov132_0215a0c4
FUN_ov132_0215a0c4: ; 0x0215A0C4
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	add r0, r5, #0xbe
	mov r4, r1
	add r1, r0, #0x300
	ldr r0, _0215A0F4 ; =gLogicThink
	add r1, r1, r4, lsl #7
	mov r2, #1
	bl FUN_ov16_020ef430
	add r1, r5, r4
	strb r0, [r1, #0x3bb]
	ldmfd sp!, {r3, r4, r5, pc}
_0215A0F4: .word gLogicThink
	arm_func_end FUN_ov132_0215a0c4

	arm_func_start FUN_ov132_0215a0f8
FUN_ov132_0215a0f8: ; 0x0215A0F8
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	ldr r0, _0215A164 ; =gLogicThink
	mov r4, r1
	bl FUN_020724ac
	mov r2, #0
	mov lr, r2
	add r3, r5, r4, lsl #7
_0215A118:
	ldrsh r12, [r0]
	add lr, lr, #1
	add r0, r0, #4
	cmp r12, #0
	addgt r1, r3, r2, lsl #1
	addgt r1, r1, #0x300
	strgth r12, [r1, #0xbe]
	addgt r2, r2, #1
	cmp lr, #0x40
	blt _0215A118
	add r0, r5, r4
	strb r2, [r0, #0x3bb]
	cmp r2, #0x40
	ldmgefd sp!, {r3, r4, r5, pc}
	mov r0, r5
	mov r1, r4
	mov r3, #0x40
	bl FUN_ov132_0215a094
	ldmfd sp!, {r3, r4, r5, pc}
_0215A164: .word gLogicThink
	arm_func_end FUN_ov132_0215a0f8

	arm_func_start FUN_ov132_0215a168
FUN_ov132_0215a168: ; 0x0215A168
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x10
	mov r10, r0
	mov r9, r1
	mov r8, r2
	str r3, [sp]
	bl FUN_ov132_02159e60
	str r0, [sp, #0xc]
	mov r0, r10
	mov r1, r9
	bl FUN_ov132_02159ea4
	str r0, [sp, #8]
	ldr r0, [sp, #0xc]
	add r1, r10, #0xbe
	add r1, r1, #0x300
	add r2, r10, r9
	cmp r0, #4
	ldrb r0, [r2, #0x3bb]
	add r11, r1, r9, lsl #7
	mov r5, #0
	str r0, [sp, #4]
	bne _0215A1D4
	bl _Z20SetMatchCameraTargetii
	cmp r9, r0
	addne sp, sp, #0x10
	movne r0, r5
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215A1D4:
	ldr r0, [sp, #0xc]
	cmp r0, #4
	beq _0215A1F4
	ldr r0, [sp, #8]
	cmp r0, #0xa
	addeq sp, sp, #0x10
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215A1F4:
	ldr r0, [sp, #0xc]
	cmp r0, #0
	addeq sp, sp, #0x10
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp, #4]
	mov r7, #0
	cmp r0, #0
	cmpgt r0, #0
	ble _0215A2B4
	add r4, r10, r9, lsl #7
_0215A220:
	add r0, r4, r7, lsl #1
	add r0, r0, #0x300
	ldrh r6, [r0, #0xbe]
	ldr r2, [sp, #0xc]
	ldr r3, [sp, #8]
	mov r0, r10
	mov r1, r6
	bl FUN_ov132_02159f34
	cmp r0, #0
	beq _0215A2A0
	mov r0, r10
	mov r1, r9
	mov r2, r6
	bl FUN_ov132_0215a3bc
	cmp r0, #0
	bne _0215A2A0
	ldr r0, [sp]
	cmp r0, #0
	beq _0215A284
	mov r0, r10
	mov r1, r9
	mov r2, r6
	bl FUN_ov132_02159f8c
	cmp r0, #0
	beq _0215A2A0
_0215A284:
	cmp r8, #0
	addne r0, r4, r7, lsl #1
	addne r0, r0, #0x300
	ldrneh r1, [r0, #0xbe]
	movne r0, r5, lsl #1
	add r5, r5, #1
	strneh r1, [r8, r0]
_0215A2A0:
	ldr r0, [sp, #4]
	add r7, r7, #1
	cmp r7, r0
	add r11, r11, #2
	blt _0215A220
_0215A2B4:
	mov r0, r5
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	arm_func_end FUN_ov132_0215a168

	arm_func_start FUN_ov132_0215a2c0
FUN_ov132_0215a2c0: ; 0x0215A2C0
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	movs r5, r2
	mov r7, r0
	mov r6, r1
	bpl _0215A2EC
	bl FUN_ov132_0215a320
	movs r5, r0
	addmi sp, sp, #0x80
	movmi r0, #0
	ldmmifd sp!, {r3, r4, r5, r6, r7, pc}
_0215A2EC:
	add r4, sp, #0
	mov r0, r7
	mov r1, r6
	mov r2, r4
	mov r3, #0
	bl FUN_ov132_0215a168
	mov r0, r5, lsl #1
	ldrh r0, [r4, r0]
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215a2c0

	arm_func_start FUN_ov132_0215a314
FUN_ov132_0215a314: ; 0x0215A314
	add r0, r0, r1
	strb r2, [r0, #0x3b9]
	bx lr
	arm_func_end FUN_ov132_0215a314

	arm_func_start FUN_ov132_0215a320
FUN_ov132_0215a320: ; 0x0215A320
	add r0, r0, r1
	add r0, r0, #0x300
	ldrsb r0, [r0, #0xb9]
	bx lr
	arm_func_end FUN_ov132_0215a320

	arm_func_start _ZN9CUtilGame16startTeamTacticsEiii
_ZN9CUtilGame16startTeamTacticsEiii: ; 0x0215A330
	stmfd sp!, {r3, r4, r5, lr}
	cmp r3, #0
	add r0, r0, #0xc4
	beq _0215A36C
	add r4, r0, #0x400
	ldr lr, [r4, r1, lsl #3]
	mov r0, #1
	add r5, r4, r1, lsl #3
	mov r3, r0, lsl r2
	ldr r12, [r5, #4]
	orr r0, lr, r0, lsl r2
	str r0, [r4, r1, lsl #3]
	orr r0, r12, r3, asr #31
	str r0, [r5, #4]
	ldmfd sp!, {r3, r4, r5, pc}
_0215A36C:
	add r12, r0, #0x400
	mov r0, #1
	add lr, r12, r1, lsl #3
	mvn r0, r0, lsl r2
	ldmia lr, {r2, r3}
	and r2, r2, r0
	str r2, [r12, r1, lsl #3]
	and r0, r3, r0, asr #31
	str r0, [lr, #4]
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN9CUtilGame16startTeamTacticsEiii

	arm_func_start _ZN9CUtilGame16clearTeamTacticsEii
_ZN9CUtilGame16clearTeamTacticsEii: ; 0x0215A394
	cmp r2, #0
	add r0, r0, r1, lsl #3
	mvnne r2, #0
	strne r2, [r0, #0x4c4]
	movne r1, #0
	strne r1, [r0, #0x4c8]
	moveq r2, #0
	streq r2, [r0, #0x4c4]
	streq r2, [r0, #0x4c8]
	bx lr
	arm_func_end _ZN9CUtilGame16clearTeamTacticsEii

	arm_func_start FUN_ov132_0215a3bc
FUN_ov132_0215a3bc: ; 0x0215A3BC
	add r1, r0, r1, lsl #3
	mov r0, #1
	ldr r12, [r1, #0x4c4]
	mov r3, r0, lsl r2
	ldr r1, [r1, #0x4c8]
	and r2, r12, r0, lsl r2
	and r1, r1, r3, asr #31
	cmp r1, #0
	mov r1, #0
	cmpeq r2, #0
	moveq r0, r1
	bx lr
	arm_func_end FUN_ov132_0215a3bc

	arm_func_start _ZN13STacticsState10getTeamIdxEv
_ZN13STacticsState10getTeamIdxEv: ; 0x0215A3EC
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, #1
	mov r1, r5
	mov r6, r0
	bl FUN_ov132_0215a494
	cmp r0, #0
	ldrnesb r5, [r6, #2]
	bne _0215A438
	mov r4, #2
	mov r0, r6
	mov r1, r4
	bl FUN_ov132_0215a494
	cmp r0, #0
	beq _0215A434
	ldrsb r0, [r6, #2]
	cmp r0, #0
	movne r5, #0
	b _0215A438
_0215A434:
	sub r5, r4, #3
_0215A438:
	mov r0, r5
	ldmfd sp!, {r4, r5, r6, pc}
	arm_func_end _ZN13STacticsState10getTeamIdxEv

	arm_func_start _ZN9CUtilGame19getTacticsStatBonusEP4Uniti
_ZN9CUtilGame19getTacticsStatBonusEP4Uniti: ; 0x0215A440
	stmfd sp!, {r4, lr}
	mov r1, #1
	mov r4, r0
	bl FUN_ov132_0215a494
	cmp r0, #0
	ldrnesb r0, [r4]
	ldmnefd sp!, {r4, pc}
	mov r0, r4
	mov r1, #2
	bl FUN_ov132_0215a494
	cmp r0, #0
	ldrnesb r0, [r4, #1]
	moveq r0, #0
	ldmfd sp!, {r4, pc}
	arm_func_end _ZN9CUtilGame19getTacticsStatBonusEP4Uniti

	arm_func_start _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti
_ZN9CUtilGame23getTacticsPowerModifierEP4Uniti: ; 0x0215A478
	stmfd sp!, {r3, lr}
	bl _ZN9CUtilGame19getTacticsStatBonusEP4Uniti
	mov r1, r0
	ldr r0, _0215A490 ; =gLogicThink
	bl _ZN11CLogicThink17getTacticsCmdInfoEm
	ldmfd sp!, {r3, pc}
_0215A490: .word gLogicThink
	arm_func_end _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti

	arm_func_start FUN_ov132_0215a494
FUN_ov132_0215a494: ; 0x0215A494
	cmp r1, #4
	mov r2, #1
	addls pc, pc, r1, lsl #2
	b _0215A528
_0215A4A4: ; jump table
	b _0215A4E0 ; case 0
	b _0215A4B8 ; case 1
	b _0215A4CC ; case 2
	b _0215A500 ; case 3
	b _0215A514 ; case 4
_0215A4B8:
	ldrb r0, [r0, #3]
	cmp r0, #1
	moveq r0, r2
	movne r0, #0
	bx lr
_0215A4CC:
	ldrb r0, [r0, #3]
	cmp r0, #2
	moveq r0, r2
	movne r0, #0
	bx lr
_0215A4E0:
	ldrb r1, [r0, #3]
	mov r0, #0
	cmp r1, #4
	bxhi lr
	mov r1, r2, lsl r1
	tst r1, #0x19
	movne r0, r2
	bx lr
_0215A500:
	ldrb r0, [r0, #3]
	cmp r0, #3
	moveq r0, r2
	movne r0, #0
	bx lr
_0215A514:
	ldrb r0, [r0, #3]
	cmp r0, #4
	moveq r0, r2
	movne r0, #0
	bx lr
_0215A528:
	mov r0, #0
	bx lr
	arm_func_end FUN_ov132_0215a494

	arm_func_start FUN_ov132_0215a530
FUN_ov132_0215a530: ; 0x0215A530
	ldr r2, _0215A564 ; =0x000003E7
	cmp r1, #1
	movlt r1, #1
	cmp r1, r2
	movgt r1, r2
	ldrb r2, [r0, #7]
	and r3, r1, #0x300
	mov r3, r3, asr #8
	and r2, r2, #0x3f
	orr r2, r2, r3, lsl #6
	strb r2, [r0, #7]
	strb r1, [r0, #5]
	bx lr
_0215A564: .word 0x000003E7
	arm_func_end FUN_ov132_0215a530

	arm_func_start FUN_ov132_0215a568
FUN_ov132_0215a568: ; 0x0215A568
	ldr r2, _0215A59C ; =0x000003E7
	cmp r1, #1
	movlt r1, #1
	cmp r1, r2
	movgt r1, r2
	ldrb r2, [r0, #7]
	and r3, r1, #0x300
	mov r3, r3, asr #8
	and r2, r2, #0xcf
	orr r2, r2, r3, lsl #4
	strb r2, [r0, #7]
	strb r1, [r0, #6]
	bx lr
_0215A59C: .word 0x000003E7
	arm_func_end FUN_ov132_0215a568

	arm_func_start FUN_ov132_0215a5a0
FUN_ov132_0215a5a0: ; 0x0215A5A0
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215A6A4 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	ldr r5, [sp]
	cmp r5, #1
	ldreq r3, [sp, #4]
	addeq r1, r0, r3
	ldreqsb r2, [r1, #4]
	ldrne r3, [sp, #4]
	addne r1, r0, r3
	ldrnesb r2, [r1, #7]
	ldrb r1, [r0, #0x11]
	ldrb r0, [r0, #0x10]
	cmp r0, r1
	bne _0215A630
	b _0215A654
_0215A630:
	bls _0215A648
	cmp r5, #2
	bne _0215A640
	b _0215A654
_0215A640:
	sub r0, r0, r1
	b _0215A664
_0215A648:
	bhs _0215A66C
	cmp r5, #1
	bne _0215A660
_0215A654:
	cmp r3, #0
	mvnne r2, #0
	b _0215A66C
_0215A660:
	sub r0, r1, r0
_0215A664:
	cmp r3, r0
	mvngt r2, #0
_0215A66C:
	cmp r2, #0
	movlt r0, #0
	blt _0215A690
	mov r0, r2
	bl _Z7GetUniti
	cmp r0, #0
	moveq r0, #0
	beq _0215A690
	bl _ZN4Unit12getRawUnitIdEv
_0215A690:
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215A6A4: .word gUtilGame
	arm_func_end FUN_ov132_0215a5a0

	arm_func_start FUN_ov132_0215a6a8
FUN_ov132_0215a6a8: ; 0x0215A6A8
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215A72C ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	cmp r4, #0
	beq _0215A720
	ldr r1, [sp]
	cmp r1, #1
	ldreqsh r0, [r0]
	ldrnesh r0, [r0, #2]
	str r0, [r4]
_0215A720:
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215A72C: .word gUtilGame
	arm_func_end FUN_ov132_0215a6a8

	arm_func_start FUN_ov132_0215a730
FUN_ov132_0215a730: ; 0x0215A730
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r8, r0
	mov r6, r2
	mov r4, #0
	mov r7, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r7, #0xb]
	mov r5, #1
	ldr r1, _0215A7D0 ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r7, #0xb]
	strb r5, [r7, #0xa]
	str r0, [r7, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	mov r1, r5
	mov r7, r0
	bl _ZN13EncountRecord17matchesResultSideEi
	cmp r0, #0
	bne _0215A7BC
	mov r5, #2
	mov r0, r7
	mov r1, r5
	bl _ZN13EncountRecord17matchesResultSideEi
	cmp r0, #0
	moveq r5, r4
_0215A7BC:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215A7D0: .word gUtilGame
	arm_func_end FUN_ov132_0215a730

	arm_func_start FUN_ov132_0215a7d4
FUN_ov132_0215a7d4: ; 0x0215A7D4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r5, r0
	mov r7, r1
	mov r6, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r5
	mov r1, r7
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r7, #0xb]
	mov r5, #1
	ldr r1, _0215A880 ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r7, #0xb]
	strb r5, [r7, #0xa]
	str r0, [r7, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	mov r1, r5
	mov r4, r0
	bl _ZN13EncountRecord17matchesResultSideEi
	cmp r0, #0
	beq _0215A84C
	ldrsb r0, [r4, #4]
	b _0215A864
_0215A84C:
	mov r0, r4
	mov r1, #2
	bl _ZN13EncountRecord17matchesResultSideEi
	cmp r0, #0
	beq _0215A86C
	ldrsb r0, [r4, #7]
_0215A864:
	bl _Z21GetUnitPitchSideByIdxi
	add r5, r0, #1
_0215A86C:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215A880: .word gUtilGame
	arm_func_end FUN_ov132_0215a7d4

	arm_func_start FUN_ov132_0215a884
FUN_ov132_0215a884: ; 0x0215A884
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r6, #0xb]
	mov r4, #1
	ldr r1, _0215A944 ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r6, #0xb]
	strb r4, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	ldr r1, [sp]
	cmp r1, #1
	beq _0215A8F8
	cmp r1, #2
	beq _0215A904
	b _0215A91C
_0215A8F8:
	ldrb r1, [r0, #0x11]
	ldrb r0, [r0, #0x10]
	b _0215A90C
_0215A904:
	ldrb r1, [r0, #0x10]
	ldrb r0, [r0, #0x11]
_0215A90C:
	cmp r0, r1
	subhi r0, r0, r1
	addhi r4, r0, #1
	b _0215A930
_0215A91C:
	ldrb r1, [r0, #0x10]
	ldrb r0, [r0, #0x11]
	subs r0, r1, r0
	rsbmi r0, r0, #0
	add r4, r0, #2
_0215A930:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215A944: .word gUtilGame
	arm_func_end FUN_ov132_0215a884

	arm_func_start FUN_ov132_0215a948
FUN_ov132_0215a948: ; 0x0215A948
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r7, r0
	mov r8, r2
	mov r4, #0
	mov r5, r1
	mov r0, r6
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r5, #0xb]
	strb r1, [r5, #0xa]
	ldr r6, _0215AAE8 ; 0x02099EF0
	add r1, r2, #1
	strb r1, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r6]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	ldr r1, [sp]
	mov r5, r0
	cmp r1, #0
	bne _0215A9DC
	ldrsb r1, [r5, #4]
	ldr r0, [r6]
	mov r2, r4
	bl _ZN9CUtilGame20getUnitFieldPosByIdxEii
	mov r6, r0
	ldrsb r0, [r5, #4]
	mov r1, r4
	bl _Z18FindActiveUnitByNoti
	b _0215A9F0
_0215A9DC:
	mov r0, r7
	bl FUN_ov16_0210c7e0
	mov r6, r0
	ldr r0, [sp]
	bl _Z7GetUniti
_0215A9F0:
	ldr r1, [sp, #4]
	mov r4, r0
	cmp r1, #0
	beq _0215AA0C
	mov r0, r7
	bl FUN_ov16_0210c7e0
	b _0215AA20
_0215AA0C:
	ldr r0, _0215AAE8 ; 0x02099EF0
	ldrsb r1, [r5, #7]
	ldr r0, [r0]
	mov r2, #0
	bl _ZN9CUtilGame20getUnitFieldPosByIdxEii
_0215AA20:
	mov r7, r0
	cmp r4, #0
	ldrb r5, [r6, #0x1a]
	beq _0215AA74
	mov r0, r4
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	beq _0215AA74
	ldrb r0, [r6, #0x1d]
	cmp r0, #7
	bne _0215AA74
	ldrb r0, [r6, #0x1a]
	cmp r0, #1
	cmpne r0, #7
	moveq r0, #0
	streqb r0, [r6, #0x1a]
	ldrb r0, [r6, #0x1a]
	cmp r0, #3
	cmpne r0, #5
	moveq r0, #4
	streqb r0, [r6, #0x1a]
_0215AA74:
	ldr r4, _0215AAE8 ; 0x02099EF0
	ldmia r7, {r2, r3}
	ldr r0, [r4]
	mov r1, r6
	bl _ZN9CUtilGame25getRelativeDirectionToPosEP18SUnitFieldPresencell
	strb r5, [r6, #0x1a]
	add r5, r0, #1
	ldr r0, [r4]
	cmp r0, #0
	beq _0215AAD4
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	beq _0215AAD4
	ldr r0, [r4]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _0215AAD4
	bl _ZN13STacticsState10getTeamIdxEv
	bl _Z10IsUserTeami
	cmp r0, #0
	addeq r0, r5, #4
	moveq r1, r0, lsr #0x1f
	rsbeq r0, r1, r0, lsl #29
	addeq r5, r1, r0, ror #29
_0215AAD4:
	cmp r8, #0
	strne r5, [r8]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215AAE8: .word gUtilGame
	arm_func_end FUN_ov132_0215a948

	arm_func_start FUN_ov132_0215aaec
FUN_ov132_0215aaec: ; 0x0215AAEC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r8, r0
	mov r6, r2
	mov r4, #0
	mov r7, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r7, #0xb]
	mov r5, #1
	ldr r1, _0215AB6C ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r7, #0xb]
	strb r5, [r7, #0xa]
	str r0, [r7, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	ldrb r0, [r0, #0x12]
	tst r0, #8
	moveq r5, r4
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215AB6C: .word gUtilGame
	arm_func_end FUN_ov132_0215aaec

	arm_func_start FUN_ov132_0215ab70
FUN_ov132_0215ab70: ; 0x0215AB70
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215AC90 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	ldrb r3, [r0, #0x11]
	ldrb r2, [r0, #0x10]
	cmp r2, r3
	ldreq r1, [sp, #4]
	addeq r1, r1, #1
	streq r1, [sp, #4]
	beq _0215AC30
	bls _0215AC0C
	ldr r1, [sp]
	cmp r1, #2
	ldreq r1, [sp, #4]
	addeq r1, r1, #1
	streq r1, [sp, #4]
	ldrne r1, [sp, #4]
	addne r1, r1, r3
	b _0215AC2C
_0215AC0C:
	bhs _0215AC30
	ldr r1, [sp]
	cmp r1, #1
	ldreq r1, [sp, #4]
	addeq r1, r1, #1
	streq r1, [sp, #4]
	ldrne r1, [sp, #4]
	addne r1, r1, r2
_0215AC2C:
	strne r1, [sp, #4]
_0215AC30:
	ldr r2, [sp, #4]
	cmp r2, #3
	bge _0215AC54
	ldr r1, [sp]
	add r0, r0, r2
	cmp r1, #1
	ldreqsb r5, [r0, #4]
	ldrnesb r5, [r0, #7]
	b _0215AC58
_0215AC54:
	mvn r5, #0
_0215AC58:
	cmp r5, #0
	movlt r5, #0
	blt _0215AC7C
	mov r0, r5
	bl _Z7GetUniti
	cmp r0, #0
	beq _0215AC7C
	bl _ZN4Unit12getRawUnitIdEv
	mov r5, r0
_0215AC7C:
	cmp r4, #0
	strne r5, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215AC90: .word gUtilGame
	arm_func_end FUN_ov132_0215ab70

	arm_func_start FUN_ov132_0215ac94
FUN_ov132_0215ac94: ; 0x0215AC94
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215AD5C ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	ldr r1, [sp]
	cmp r1, #1
	beq _0215AD08
	cmp r1, #2
	beq _0215AD14
	b _0215AD2C
_0215AD08:
	ldrb r1, [r0, #0x11]
	ldrb r0, [r0, #0x10]
	b _0215AD1C
_0215AD14:
	ldrb r1, [r0, #0x10]
	ldrb r0, [r0, #0x11]
_0215AD1C:
	cmp r0, r1
	subls r0, r0, #1
	subhi r0, r1, #1
	b _0215AD48
_0215AD2C:
	ldrb r1, [r0, #0x10]
	ldrb r0, [r0, #0x11]
	smulbb r1, r1, r0
	mov r0, r1, asr #1
	add r0, r1, r0, lsr #30
	mov r0, r0, asr #2
	mov r0, r0, lsl #1
_0215AD48:
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215AD5C: .word gUtilGame
	arm_func_end FUN_ov132_0215ac94

	arm_func_start FUN_ov132_0215ad60
FUN_ov132_0215ad60: ; 0x0215AD60
	stmfd sp!, {r4, r5, r6, lr}
	sub sp, sp, #0x80
	mov r6, r2
	add r2, sp, #0
	mov r4, r1
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r4, #0xb]
	mov r5, #1
	ldr r1, _0215ADDC ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r4, #0xb]
	strb r5, [r4, #0xa]
	str r0, [r4, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	mov r1, r5
	mov r4, r0
	bl FUN_ov132_0215a494
	cmp r0, #0
	bne _0215ADC8
	mov r5, #2
	mov r0, r4
	mov r1, r5
	bl FUN_ov132_0215a494
	cmp r0, #0
	moveq r5, #0
_0215ADC8:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, pc}
_0215ADDC: .word gUtilGame
	arm_func_end FUN_ov132_0215ad60

	arm_func_start FUN_ov132_0215ade0
FUN_ov132_0215ade0: ; 0x0215ADE0
	stmfd sp!, {r4, r5, r6, lr}
	sub sp, sp, #0x80
	mov r6, r2
	add r2, sp, #0
	mov r4, r1
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r4, #0xb]
	mov r5, #1
	ldr r1, _0215AE5C ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r4, #0xb]
	strb r5, [r4, #0xa]
	str r0, [r4, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	mov r1, #3
	mov r4, r0
	bl FUN_ov132_0215a494
	cmp r0, #0
	bne _0215AE48
	mov r0, r4
	mov r1, #4
	bl FUN_ov132_0215a494
	mov r5, #2
	cmp r0, #0
	moveq r5, #0
_0215AE48:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, pc}
_0215AE5C: .word gUtilGame
	arm_func_end FUN_ov132_0215ade0

	arm_func_start FUN_ov132_0215ae60
FUN_ov132_0215ae60: ; 0x0215AE60
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	bne _0215AECC
	ldr r0, _0215AEF0 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame23updateShootBattleStateAEv
	b _0215AED8
_0215AECC:
	ldr r0, _0215AEF0 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame23updateShootBattleStateBEv
_0215AED8:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215AEF0: .word gUtilGame
	arm_func_end FUN_ov132_0215ae60

	arm_func_start FUN_ov132_0215aef4
FUN_ov132_0215aef4: ; 0x0215AEF4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r8, r0
	mov r6, r2
	mov r5, #0
	mov r7, r1
	mov r0, r4
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r4, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r4, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	bne _0215AF90
	ldr r0, _0215AFE4 ; 0x02099EF0
	mov r1, r5
	ldr r0, [r0]
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldr r1, _0215AFE8 ; =0x0209A720
	ldr r2, [r0, #4]
	ldr r0, [r1, #0xd8]
	cmp r2, r0
	strgt r5, [sp]
	ldr r0, _0215AFE4 ; 0x02099EF0
	strle r4, [sp]
	ldr r1, [sp]
	ldr r0, [r0]
	bl _ZN9CUtilGame18getTeamOnPitchSideEi
	b _0215AFA8
_0215AF90:
	cmp r0, #1
	bne _0215AFA0
	bl _Z14GetUserTeamIdxv
	b _0215AFA8
_0215AFA0:
	bl _Z14GetUserTeamIdxv
	eor r0, r0, #1
_0215AFA8:
	str r0, [sp]
	ldr r0, _0215AFE4 ; 0x02099EF0
	ldr r1, [sp]
	ldr r0, [r0]
	bl _ZN9CUtilGame18findTeamGoalkeeperEi
	cmp r0, #0
	mov r1, #0
	beq _0215AFD0
	bl _ZN4Unit12getRawUnitIdEv
	mov r1, r0
_0215AFD0:
	cmp r6, #0
	strne r1, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215AFE4: .word gUtilGame
_0215AFE8: .word gFieldEnvData
	arm_func_end FUN_ov132_0215aef4

	arm_func_start FUN_ov132_0215afec
FUN_ov132_0215afec: ; 0x0215AFEC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r4, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r4, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	bl _Z14GetUserTeamIdxv
	mov r1, r0
	ldr r0, _0215B068 ; 0x02099EF0
	mov r2, r4
	ldr r0, [r0]
	bl _ZN9CUtilGame21hasActiveShootOrEventEii
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215B068: .word gUtilGame
	arm_func_end FUN_ov132_0215afec

	arm_func_start FUN_ov132_0215b06c
FUN_ov132_0215b06c: ; 0x0215B06C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r0, [sp]
	cmp r0, #1
	bne _0215B0D4
	bl _Z14GetUserTeamIdxv
	ldr r1, _0215B0F8 ; =0x020A06D8
	b _0215B0E0
_0215B0D4:
	bl _Z14GetUserTeamIdxv
	ldr r1, _0215B0F8 ; =0x020A06D8
	eor r0, r0, #1
_0215B0E0:
	ldrb r0, [r1, r0]
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215B0F8: .word gMatchBattleCtrl
	arm_func_end FUN_ov132_0215b06c

	arm_func_start FUN_ov132_0215b0fc
FUN_ov132_0215b0fc: ; 0x0215B0FC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r0, [sp]
	cmp r0, #1
	bne _0215B168
	bl _Z14GetUserTeamIdxv
	ldr r2, [sp, #4]
	ldr r1, _0215B194 ; =0x020A06D8
	b _0215B178
_0215B168:
	bl _Z14GetUserTeamIdxv
	ldr r2, [sp, #4]
	ldr r1, _0215B194 ; =0x020A06D8
	eor r0, r0, #1
_0215B178:
	strb r2, [r1, r0]
	mov r0, #1
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215B194: .word gMatchBattleCtrl
	arm_func_end FUN_ov132_0215b0fc

	arm_func_start FUN_ov132_0215b198
FUN_ov132_0215b198: ; 0x0215B198
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	cmp r5, #0
	strne r1, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215b198

	arm_func_start FUN_ov132_0215b1fc
FUN_ov132_0215b1fc: ; 0x0215B1FC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r5, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r5, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, _0215B28C ; =0x0209C120
	ldr r2, [sp]
	ldr r0, _0215B290 ; =0x00000708
	ldrh r1, [r1, #0xc0]
	mul r0, r2, r0
	bl _s32_div_f
	mov r1, r0
	ldr r0, _0215B294 ; 0x02099EF0
	str r1, [sp]
	ldr r0, [r0]
	bl _ZN9CUtilGame18setMatchTimerParamEi
	cmp r4, #0
	strne r5, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215B28C: .word gMatchFrameTimer
_0215B290: .word 0x00000708
_0215B294: .word gUtilGame
	arm_func_end FUN_ov132_0215b1fc

	arm_func_start FUN_ov132_0215b298
FUN_ov132_0215b298: ; 0x0215B298
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r6, #0xb]
	mov r3, #1
	ldr r1, _0215B378 ; =0x020A0640
	add r2, r2, #1
	strb r2, [r6, #0xb]
	strb r3, [r6, #0xa]
	str r0, [r6, #4]
	ldrb r0, [r1, #0x8f]
	cmp r0, #2
	bls _0215B364
	cmp r0, #3
	blo _0215B30C
	cmp r0, #5
	movls r3, #2
	bls _0215B364
_0215B30C:
	ldr r0, _0215B378 ; =0x020A0640
	ldrb r0, [r0, #0x8f]
	cmp r0, #6
	blo _0215B328
	cmp r0, #8
	movls r3, #3
	bls _0215B364
_0215B328:
	ldr r0, _0215B378 ; =0x020A0640
	ldrb r0, [r0, #0x8f]
	cmp r0, #9
	blo _0215B344
	cmp r0, #0xb
	movls r3, #4
	bls _0215B364
_0215B344:
	ldr r0, _0215B378 ; =0x020A0640
	ldrb r0, [r0, #0x8f]
	cmp r0, #0xc
	blo _0215B360
	cmp r0, #0xe
	movls r3, #5
	bls _0215B364
_0215B360:
	mvn r3, #0
_0215B364:
	cmp r4, #0
	strne r3, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215B378: .word gGameData
	arm_func_end FUN_ov132_0215b298

	arm_func_start FUN_ov132_0215b37c
FUN_ov132_0215b37c: ; 0x0215B37C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r0, [sp]
	cmp r0, #1
	bne _0215B3E8
	bl _Z14GetUserTeamIdxv
	ldr r2, _0215B410 ; 0x02099EF0
	mov r1, r0
	b _0215B3F4
_0215B3E8:
	bl _Z14GetUserTeamIdxv
	ldr r2, _0215B410 ; 0x02099EF0
	eor r1, r0, #1
_0215B3F4:
	ldr r0, [r2]
	bl _ZN9CUtilGame24isTeamFeverTimerPositiveEi
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215B410: .word gUtilGame
	arm_func_end FUN_ov132_0215b37c

	arm_func_start FUN_ov132_0215b414
FUN_ov132_0215b414: ; 0x0215B414
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r8, r0
	mov r6, r2
	mov r4, #0
	mov r7, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r5, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r5, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp, #4]
	cmp r0, #1
	bne _0215B498
	bl _Z14GetUserTeamIdxv
	ldr r2, [sp]
	mov r1, r0
	ldr r0, _0215B4D8 ; 0x02099EF0
	cmp r2, #0
	moveq r5, r4
	mov r2, r5
	ldr r0, [r0]
	b _0215B4BC
_0215B498:
	bl _Z14GetUserTeamIdxv
	ldr r1, [sp]
	mov r3, r0
	cmp r1, #0
	ldr r0, _0215B4D8 ; 0x02099EF0
	moveq r5, r4
	ldr r0, [r0]
	mov r2, r5
	eor r1, r3, #1
_0215B4BC:
	bl _ZN9CUtilGame15setTeamGoalFlagEih
	cmp r6, #0
	movne r0, #1
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B4D8: .word gUtilGame
	arm_func_end FUN_ov132_0215b414

	arm_func_start FUN_ov132_0215b4dc
FUN_ov132_0215b4dc: ; 0x0215B4DC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215B570 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame20getActiveEventRecordEv
	cmp r0, #0
	beq _0215B55C
	ldrsh r0, [r0, #4]
	bl _Z7GetUniti
	cmp r0, #0
	beq _0215B55C
	bl _ZN4Unit12getRawUnitIdEv
	mov r4, r0
_0215B55C:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B570: .word gUtilGame
	arm_func_end FUN_ov132_0215b4dc

	arm_func_start FUN_ov132_0215b574
FUN_ov132_0215b574: ; 0x0215B574
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r6, #0xb]
	mov r7, #1
	ldr r1, _0215B604 ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r6, #0xb]
	strb r7, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame20getActiveEventRecordEv
	cmp r0, #0
	beq _0215B5F0
	ldrb r0, [r0, #6]
	bl _Z10IsUserTeami
	mov r4, r7
	cmp r0, #0
	moveq r4, #2
_0215B5F0:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B604: .word gUtilGame
	arm_func_end FUN_ov132_0215b574

	arm_func_start FUN_ov132_0215b608
FUN_ov132_0215b608: ; 0x0215B608
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	ldr r1, _0215B698 ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r6, #0xb]
	str r0, [r6, #4]
	ldr r0, [r1]
	mov r1, r4
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrsh r0, [r0, #0x1c]
	bl _Z7GetUniti
	cmp r0, #0
	beq _0215B684
	bl _ZN4Unit12getRawUnitIdEv
	mov r4, r0
_0215B684:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B698: .word gUtilGame
	arm_func_end FUN_ov132_0215b608

	arm_func_start FUN_ov132_0215b69c
FUN_ov132_0215b69c: ; 0x0215B69C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r8, r0
	mov r6, r2
	mov r4, #0
	mov r7, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r7, #0xb]
	mov r5, #1
	ldr r1, _0215B750 ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r7, #0xb]
	strb r5, [r7, #0xa]
	str r0, [r7, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	beq _0215B714
	ldrb r0, [r0, #0xf]
	tst r0, #0x20
	moveq r5, r4
	mov r4, r5
_0215B714:
	ldr r0, _0215B750 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame24getActiveAntiShootRecordEv
	ldrb r1, [r0, #0x2e]
	cmp r1, #0
	movne r4, #2
	bne _0215B73C
	ldrb r0, [r0, #0x2f]
	cmp r0, #0
	movne r4, #3
_0215B73C:
	cmp r6, #0
	strne r4, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B750: .word gUtilGame
	arm_func_end FUN_ov132_0215b69c

	arm_func_start FUN_ov132_0215b754
FUN_ov132_0215b754: ; 0x0215B754
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215B7E8 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	beq _0215B7D4
	ldrsb r0, [r0, #0xc]
	bl _Z7GetUniti
	cmp r0, #0
	beq _0215B7D4
	bl _ZN4Unit12getRawUnitIdEv
	mov r4, r0
_0215B7D4:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B7E8: .word gUtilGame
	arm_func_end FUN_ov132_0215b754

	arm_func_start FUN_ov132_0215b7ec
FUN_ov132_0215b7ec: ; 0x0215B7EC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215B8A0 ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrb r1, [r0, #0x25]
	ldr r5, _0215B8A0 ; 0x02099EF0
	mov r6, #0
	cmp r1, #0
	cmpne r1, #0xf
	ldreqb r1, [r0, #0x26]
	ldr r0, [r5]
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	beq _0215B88C
	ldr r0, [r5]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	ldrneb r0, [r0, #0xe]
	subne r6, r0, #1
_0215B88C:
	cmp r4, #0
	strne r6, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B8A0: .word gUtilGame
	arm_func_end FUN_ov132_0215b7ec

	arm_func_start FUN_ov132_0215b8a4
FUN_ov132_0215b8a4: ; 0x0215B8A4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215B95C ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrb r1, [r0, #0x25]
	ldr r5, _0215B95C ; 0x02099EF0
	mov r6, #0
	cmp r1, #0
	cmpne r1, #0xf
	ldreqb r1, [r0, #0x26]
	ldr r0, [r5]
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	beq _0215B944
	ldr r0, [r5]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	ldrnesh r6, [r0, #8]
	b _0215B948
_0215B944:
	ldr r6, _0215B960 ; =0x000001F1
_0215B948:
	cmp r4, #0
	strne r6, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215B95C: .word gUtilGame
_0215B960: .word 0x000001F1
	arm_func_end FUN_ov132_0215b8a4

	arm_func_start FUN_ov132_0215b964
FUN_ov132_0215b964: ; 0x0215B964
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215BA24 ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrb r1, [r0, #0x25]
	ldr r5, _0215BA24 ; 0x02099EF0
	mov r6, #0
	cmp r1, #0
	cmpne r1, #0xf
	ldreqb r1, [r0, #0x26]
	ldr r0, [r5]
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	beq _0215BA10
	ldr r0, [r5]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	beq _0215BA10
	ldrsh r1, [r0, #8]
	ldr r0, _0215BA28 ; =gLogicThink
	bl _ZN11CLogicThink14getCommandInfoEi
	ldrb r6, [r0, #8]
_0215BA10:
	cmp r4, #0
	strne r6, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215BA24: .word gUtilGame
_0215BA28: .word gLogicThink
	arm_func_end FUN_ov132_0215b964

	arm_func_start FUN_ov132_0215ba2c
FUN_ov132_0215ba2c: ; 0x0215BA2C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215BADC ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrb r1, [r0, #0x25]
	ldr r5, _0215BADC ; 0x02099EF0
	mov r6, #0
	cmp r1, #0
	cmpne r1, #0xf
	ldreqb r1, [r0, #0x26]
	ldr r0, [r5]
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	beq _0215BAC8
	ldr r0, [r5]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	ldrneb r6, [r0, #0x12]
_0215BAC8:
	cmp r4, #0
	strne r6, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215BADC: .word gUtilGame
	arm_func_end FUN_ov132_0215ba2c

	arm_func_start FUN_ov132_0215bae0
FUN_ov132_0215bae0: ; 0x0215BAE0
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215BB98 ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrb r1, [r0, #0x25]
	ldr r5, _0215BB98 ; 0x02099EF0
	mov r6, #0
	cmp r1, #0
	cmpne r1, #0xf
	ldreqb r1, [r0, #0x26]
	ldr r0, [r5]
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	beq _0215BB80
	ldr r0, [r5]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	ldrneb r6, [r0, #0x11]
	b _0215BB84
_0215BB80:
	mov r6, #2
_0215BB84:
	cmp r4, #0
	strne r6, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215BB98: .word gUtilGame
	arm_func_end FUN_ov132_0215bae0

	arm_func_start FUN_ov132_0215bb9c
FUN_ov132_0215bb9c: ; 0x0215BB9C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215BC18 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	ldrneb r4, [r0, #0x12]
	cmp r5, #0
	mov r0, #1
	strne r4, [r5]
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215BC18: .word gUtilGame
	arm_func_end FUN_ov132_0215bb9c

	arm_func_start FUN_ov132_0215bc1c
FUN_ov132_0215bc1c: ; 0x0215BC1C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215BC98 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	ldrneb r4, [r0, #0x13]
	cmp r5, #0
	mov r0, #1
	strne r4, [r5]
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215BC98: .word gUtilGame
	arm_func_end FUN_ov132_0215bc1c

	arm_func_start FUN_ov132_0215bc9c
FUN_ov132_0215bc9c: ; 0x0215BC9C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215BD54 ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrb r1, [r0, #0x25]
	ldr r5, _0215BD54 ; 0x02099EF0
	mov r6, #0
	cmp r1, #0
	cmpne r1, #0xf
	ldreqb r1, [r0, #0x26]
	ldr r0, [r5]
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	beq _0215BD3C
	ldr r0, [r5]
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	cmp r0, #0
	ldrnesh r6, [r0, #0xa]
	b _0215BD40
_0215BD3C:
	mov r6, #0x1e
_0215BD40:
	cmp r4, #0
	strne r6, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215BD54: .word gUtilGame
	arm_func_end FUN_ov132_0215bc9c

	arm_func_start FUN_ov132_0215bd58
FUN_ov132_0215bd58: ; 0x0215BD58
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r0, [sp, #4]
	cmp r0, #1
	bne _0215BDBC
	bl _Z14GetUserTeamIdxv
	b _0215BDC4
_0215BDBC:
	bl _Z14GetUserTeamIdxv
	eor r0, r0, #1
_0215BDC4:
	str r0, [sp, #4]
	ldr r0, [sp]
	cmp r0, #0
	beq _0215BDEC
	ldr r0, _0215BE18 ; 0x02099EF0
	ldr r1, [sp, #4]
	ldr r0, [r0]
	ldr r2, [sp, #8]
	bl _ZN9CUtilGame17addTeamMatchFlagsEit
	b _0215BE00
_0215BDEC:
	ldr r0, _0215BE18 ; 0x02099EF0
	ldr r1, [sp, #4]
	ldr r0, [r0]
	ldr r2, [sp, #8]
	bl _ZN9CUtilGame20removeTeamMatchFlagsEit
_0215BE00:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215BE18: .word gUtilGame
	arm_func_end FUN_ov132_0215bd58

	arm_func_start FUN_ov132_0215be1c
FUN_ov132_0215be1c: ; 0x0215BE1C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x13c
	add r4, sp, #0xbc
	mov r7, r0
	mov r9, r2
	mov r6, #0
	mov r5, r1
	mov r0, r4
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	mov r4, #1
	strb r4, [r5, #0xa]
	add r1, r1, #1
	strb r1, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [sp, #0xbc]
	mov r1, r6
	bl _Z18FindActiveUnitByNoti
	movs r5, r0
	beq _0215BF7C
	mov r7, r6
	bl _Z14GetUnitTeamIdxP4Unit
	mov r8, r0
	mov r0, r5
	bl _Z14GetUnitTeamIdxP4Unit
	bl _Z10IsUserTeami
	cmp r0, #0
	beq _0215BEC8
	ldr r0, [sp, #0xc4]
	cmp r0, #1
	moveq r7, #0x20000
	beq _0215BEF0
	cmp r0, #2
	bne _0215BEF0
	cmp r8, #0
	mov r7, #0x10000
	b _0215BEE8
_0215BEC8:
	ldr r0, [sp, #0xc4]
	cmp r0, #1
	moveq r7, #0x10000
	beq _0215BEF0
	cmp r0, #2
	bne _0215BEF0
	cmp r8, #0
	mov r7, #0x20000
_0215BEE8:
	movne r4, r6
	mov r8, r4
_0215BEF0:
	ldr r0, [sp, #0xc8]
	ldr r10, _0215BF90 ; 0x02099EF0
	cmp r0, #1
	mov r6, #0
	orr r7, r7, #0x40000
	ldrsh r1, [r5, #0x94]
	ldr r0, [r10]
	mov r2, r6
	orrne r7, r7, #0x10
	bl _ZN9CUtilGame20getUnitFieldPosByIdxEii
	add r1, sp, #0xc
	stmia sp, {r1, r7}
	str r5, [sp, #8]
	ldr r2, [sp, #0xc0]
	add r4, sp, #0x64
	mov r1, r0
	ldr r0, [r10]
	mov r3, r4
	add r2, r2, #2
	bl _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
	ldr r0, [sp, #0xc0]
	ldr r0, [r4, r0, lsl #2]
	bl _Z7GetUniti
	cmp r0, #0
	beq _0215BF58
	b _0215BF74
_0215BF58:
	tst r7, #0x10
	beq _0215BF7C
	ldr r0, [r10]
	mov r1, r8
	bl _ZN9CUtilGame15getPkGoalkeeperEi
	cmp r0, #0
	beq _0215BF7C
_0215BF74:
	bl _ZN4Unit12getRawUnitIdEv
	mov r6, r0
_0215BF7C:
	cmp r9, #0
	strne r6, [r9]
	mov r0, #1
	add sp, sp, #0x13c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_0215BF90: .word gUtilGame
	arm_func_end FUN_ov132_0215be1c

	arm_func_start FUN_ov132_0215bf94
FUN_ov132_0215bf94: ; 0x0215BF94
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x13c
	add r5, sp, #0xbc
	mov r8, r0
	mov r7, r2
	mov r4, #0
	mov r6, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r5, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r5, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	cmp r4, #0
	bne _0215C01C
	ldr r9, _0215C108 ; =gLogicThink
	mov r6, r4
_0215BFF8:
	mov r0, r9
	mov r1, r6
	mov r2, r5
	bl FUN_0204ded8
	mov r1, r6
	bl _Z18FindActiveUnitByNoti
	movs r4, r0
	add r5, r5, #1
	beq _0215BFF8
_0215C01C:
	mov r0, r8
	mov r1, r4
	mov r5, #0
	bl FUN_ov16_0210c748
	cmp r0, #0
	beq _0215C050
	ldr r0, [sp, #0xc0]
	cmp r0, #1
	moveq r5, #0x20000
	beq _0215C068
	cmp r0, #2
	moveq r5, #0x10000
	b _0215C068
_0215C050:
	ldr r0, [sp, #0xc0]
	cmp r0, #1
	moveq r5, #0x10000
	beq _0215C068
	cmp r0, #2
	moveq r5, #0x20000
_0215C068:
	ldr r0, [sp, #0xc4]
	ldr r8, _0215C10C ; 0x02099EF0
	cmp r0, #1
	mov r6, #0
	ldr r0, [r8]
	mov r1, r6
	orrne r5, r5, #0x10
	bl _ZN9CUtilGame18getEventPacketDataEi
	add r1, sp, #0xc
	stmia sp, {r1, r5}
	str r4, [sp, #8]
	ldr r2, [sp, #0xbc]
	add r9, sp, #0x64
	mov r1, r0
	ldr r0, [r8]
	mov r3, r9
	add r2, r2, #1
	bl _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
	ldr r0, [sp, #0xbc]
	ldr r0, [r9, r0, lsl #2]
	bl _Z7GetUniti
	cmp r0, #0
	beq _0215C0C8
	b _0215C0EC
_0215C0C8:
	tst r5, #0x10
	beq _0215C0F4
	mov r0, r4
	bl _ZN4Unit10getTeamIdxEv
	mov r1, r0
	ldr r0, [r8]
	bl _ZN9CUtilGame15getPkGoalkeeperEi
	cmp r0, #0
	beq _0215C0F4
_0215C0EC:
	bl _ZN4Unit12getRawUnitIdEv
	mov r6, r0
_0215C0F4:
	cmp r7, #0
	strne r6, [r7]
	mov r0, #1
	add sp, sp, #0x13c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0215C108: .word gLogicThink
_0215C10C: .word gUtilGame
	arm_func_end FUN_ov132_0215bf94

	arm_func_start FUN_ov132_0215c110
FUN_ov132_0215c110: ; 0x0215C110
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r9, r0
	mov r7, r2
	mov r4, #0
	mov r5, r1
	mov r0, r8
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r9
	mov r1, r5
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	mov r0, r9
	add r1, r1, #1
	strb r1, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	ldr r1, [sp]
	bl FUN_ov16_0210c7e0
	ldr r1, _0215C260 ; 0x02099EF0
	mov r5, r0
	ldr r0, [r1]
	mov r1, r4
	bl _ZN9CUtilGame18getEventPacketDataEi
	mov r1, r4
	mov r4, r0
	ldr r0, [sp]
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	ldrneb r6, [r5, #0x1a]
	cmp r0, #0
	beq _0215C1E4
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	beq _0215C1E4
	ldrb r0, [r5, #0x1d]
	cmp r0, #7
	bne _0215C1E4
	ldrb r0, [r5, #0x1a]
	cmp r0, #1
	cmpne r0, #7
	moveq r0, #0
	streqb r0, [r5, #0x1a]
	ldrb r0, [r5, #0x1a]
	cmp r0, #3
	cmpne r0, #5
	moveq r0, #4
	streqb r0, [r5, #0x1a]
_0215C1E4:
	ldr r0, _0215C260 ; 0x02099EF0
	mov r1, r5
	ldr r0, [r0]
	mov r2, r4
	bl _ZN9CUtilGame28getRelativeDirectionToActionEP18SUnitFieldPresencePKh
	cmp r5, #0
	ldr r4, _0215C260 ; 0x02099EF0
	strneb r6, [r5, #0x1a]
	add r8, r0, #1
	ldr r0, [r4]
	cmp r0, #0
	beq _0215C24C
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	beq _0215C24C
	ldr r0, [r4]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _0215C24C
	bl _ZN13STacticsState10getTeamIdxEv
	bl _Z10IsUserTeami
	cmp r0, #0
	addeq r0, r8, #4
	moveq r1, r0, lsr #0x1f
	rsbeq r0, r1, r0, lsl #29
	addeq r8, r1, r0, ror #29
_0215C24C:
	cmp r7, #0
	strne r8, [r7]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0215C260: .word gUtilGame
	arm_func_end FUN_ov132_0215c110

	arm_func_start FUN_ov132_0215c264
FUN_ov132_0215c264: ; 0x0215C264
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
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
	mov r1, #1
	str r0, [r6, #4]
	ldrsb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	mov r0, r7
	add r1, r2, #1
	strb r1, [r6, #0xb]
	ldr r1, [sp]
	bl FUN_ov16_0210c7e0
	cmp r0, #0
	ldrneb r0, [r0, #0x1a]
	ldr r6, _0215C32C ; 0x02099EF0
	addne r4, r0, #1
	ldr r0, [r6]
	cmp r0, #0
	beq _0215C318
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	beq _0215C318
	ldr r0, [r6]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _0215C318
	bl _ZN13STacticsState10getTeamIdxEv
	bl _Z10IsUserTeami
	cmp r0, #0
	addeq r0, r4, #4
	moveq r1, r0, lsr #0x1f
	rsbeq r0, r1, r0, lsl #29
	addeq r4, r1, r0, ror #29
_0215C318:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215C32C: .word gUtilGame
	arm_func_end FUN_ov132_0215c264

	arm_func_start FUN_ov132_0215c330
FUN_ov132_0215c330: ; 0x0215C330
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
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
	mov r1, #1
	str r0, [r6, #4]
	ldrsb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	mov r0, r7
	add r1, r2, #1
	strb r1, [r6, #0xb]
	ldr r1, [sp]
	bl FUN_ov16_0210c768
	mov r1, r4
	str r0, [sp]
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0215C3B0
	mov r1, r4
	bl _ZN4Unit14getPositionIdxEi
	mov r4, r0
_0215C3B0:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0215c330

	arm_func_start FUN_ov132_0215c3c4
FUN_ov132_0215c3c4: ; 0x0215C3C4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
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
	mov r1, #1
	str r0, [r6, #4]
	ldrsb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	mov r0, r7
	add r1, r2, #1
	strb r1, [r6, #0xb]
	ldr r1, [sp]
	bl FUN_ov16_0210c768
	mov r1, r4
	str r0, [sp]
	bl _Z18FindActiveUnitByNoti
	ldr r1, _0215C474 ; 0x02099EF0
	mov r6, r0
	ldr r0, [r1]
	cmp r0, #0
	beq _0215C460
	mov r1, r6
	bl _ZN9CUtilGame18isMiniBattleActiveEv
	cmp r0, #0
	bne _0215C460
	mov r0, r6
	bl _ZN4Unit12isGoalkeeperEv
	mov r4, r0
_0215C460:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215C474: .word gUtilGame
	arm_func_end FUN_ov132_0215c3c4

	arm_func_start FUN_ov132_0215c478
FUN_ov132_0215c478: ; 0x0215C478
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x88
	add r5, sp, #8
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp, #8]
	mov r0, r7
	bl FUN_ov16_0210c768
	mov r1, r0
	ldr r5, _0215C528 ; 0x02099EF0
	str r1, [sp, #8]
	ldr r0, [r5]
	bl _ZN9CUtilGame19getUnitFieldPosXPctEt
	str r0, [sp, #4]
	ldr r0, [r5]
	mov r1, #0x80000000
	str r1, [sp]
	cmp r0, #0
	beq _0215C510
	add r1, sp, #4
	add r2, sp, #0
	mov r3, #2
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215C510:
	cmp r4, #0
	ldrne r0, [sp, #4]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x88
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215C528: .word gUtilGame
	arm_func_end FUN_ov132_0215c478

	arm_func_start FUN_ov132_0215c52c
FUN_ov132_0215c52c: ; 0x0215C52C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x88
	add r5, sp, #8
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp, #8]
	mov r0, r7
	bl FUN_ov16_0210c768
	mov r1, r0
	ldr r5, _0215C5DC ; 0x02099EF0
	str r1, [sp, #8]
	ldr r0, [r5]
	bl _ZN9CUtilGame19getUnitFieldPosYPctEt
	str r0, [sp, #4]
	ldr r0, [r5]
	mov r1, #0x80000000
	str r1, [sp]
	cmp r0, #0
	beq _0215C5C4
	add r1, sp, #0
	add r2, sp, #4
	mov r3, #2
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215C5C4:
	cmp r4, #0
	ldrne r0, [sp, #4]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x88
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215C5DC: .word gUtilGame
	arm_func_end FUN_ov132_0215c52c

	arm_func_start FUN_ov132_0215c5e0
FUN_ov132_0215c5e0: ; 0x0215C5E0
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp]
	mov r0, r7
	bl FUN_ov16_0210c768
	ldr r1, _0215C6A8 ; 0x02099EF0
	str r0, [sp]
	ldr r0, [r1]
	cmp r0, #0
	beq _0215C660
	add r1, sp, #4
	add r2, sp, #8
	mov r3, #2
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215C660:
	ldr r0, _0215C6A8 ; 0x02099EF0
	ldr r1, [sp]
	ldr r0, [r0]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl _ZN9CUtilGame22setUnitFieldPosPercentEtii
	ldr r0, [sp]
	mov r1, #0
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0215C690
	bl _ZN4Unit14clearWaypointsEv
_0215C690:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215C6A8: .word gUtilGame
	arm_func_end FUN_ov132_0215c5e0

	arm_func_start FUN_ov132_0215c6ac
FUN_ov132_0215c6ac: ; 0x0215C6AC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r6, #0xb]
	mov r1, #1
	ldr r5, _0215C7C0 ; 0x02099EF0
	add r2, r2, #1
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r5]
	cmp r0, #0
	beq _0215C750
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	beq _0215C750
	ldr r0, [r5]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _0215C750
	bl _ZN13STacticsState10getTeamIdxEv
	bl _Z10IsUserTeami
	cmp r0, #0
	bne _0215C750
	ldr r0, [sp, #4]
	add r0, r0, #4
	mov r1, r0, lsr #0x1f
	rsb r0, r1, r0, lsl #29
	add r0, r1, r0, ror #29
	str r0, [sp, #4]
_0215C750:
	mvn r5, #0
	mov r6, #0
_0215C758:
	mov r0, r6
	bl _Z7GetUniti
	cmp r0, #0
	beq _0215C77C
	bl _ZN4Unit12getRawUnitIdEv
	ldr r1, [sp]
	cmp r1, r0
	moveq r5, r6
	beq _0215C788
_0215C77C:
	add r6, r6, #1
	cmp r6, #0x64
	blt _0215C758
_0215C788:
	cmp r5, #0
	blt _0215C7A8
	ldr r0, _0215C7C0 ; 0x02099EF0
	ldr r2, [sp, #4]
	ldr r0, [r0]
	mov r1, r5
	sub r2, r2, #1
	bl _ZN9CUtilGame20setUnitIdleMotionDirEii
_0215C7A8:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215C7C0: .word gUtilGame
	arm_func_end FUN_ov132_0215c6ac

	arm_func_start FUN_ov132_0215c7c4
FUN_ov132_0215c7c4: ; 0x0215C7C4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r6, #0xb]
	mov r4, #1
	ldr r1, _0215C838 ; 0x02099EF0
	add r2, r2, #1
	str r0, [r6, #4]
	strb r2, [r6, #0xb]
	strb r4, [r6, #0xa]
	ldr r0, [r1]
	ldr r1, [sp]
	bl _ZN9CUtilGame18setTacticsUiHiddenEi
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215C838: .word gUtilGame
	arm_func_end FUN_ov132_0215c7c4

	arm_func_start FUN_ov132_0215c83c
FUN_ov132_0215c83c: ; 0x0215C83C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r0, [sp]
	cmp r0, #1
	bne _0215C8A0
	bl _Z14GetUserTeamIdxv
	b _0215C8A8
_0215C8A0:
	bl _Z14GetUserTeamIdxv
	eor r0, r0, #1
_0215C8A8:
	str r0, [sp]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r0, _0215C8D0 ; =gLogicThink
	bl FUN_0204ded8
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215C8D0: .word gLogicThink
	arm_func_end FUN_ov132_0215c83c

	arm_func_start FUN_ov132_0215c8d4
FUN_ov132_0215c8d4: ; 0x0215C8D4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r6, r0
	mov r4, r2
	mov r7, #0
	mov r5, r1
	mov r0, r8
	mov r1, r7
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r5, #0xb]
	strb r1, [r5, #0xa]
	str r0, [r5, #4]
	add r1, r2, #1
	strb r1, [r5, #0xb]
	ldr r0, [sp]
	mov r1, r7
	bl _Z18FindActiveUnitByNoti
	mov r7, r0
	ldr r1, [sp]
	mov r0, r6
	bl FUN_ov16_0210c7e0
	ldr r1, [sp, #4]
	mov r5, r0
	cmp r1, #1
	ldrsh r0, [r7, #0x94]
	bhi _0215C970
	bl _Z21GetUnitPitchSideByIdxi
	ldr r2, _0215C9A0 ; 0x02099EF0
	mov r1, r0
	ldr r0, [r2]
	mov r2, r5
	b _0215C988
_0215C970:
	bl _Z21GetUnitPitchSideByIdxi
	mov r1, r0
	ldr r0, _0215C9A0 ; 0x02099EF0
	mov r2, r5
	ldr r0, [r0]
	eor r1, r1, #1
_0215C988:
	bl _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215C9A0: .word gUtilGame
	arm_func_end FUN_ov132_0215c8d4

	arm_func_start FUN_ov132_0215c9a4
FUN_ov132_0215c9a4: ; 0x0215C9A4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r4, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r4, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp]
	mov r0, r7
	bl FUN_ov16_0210c768
	str r0, [sp]
	mov r0, r0, lsl #0x10
	mov r1, r0, lsr #0x10
	ldr r0, _0215CA30 ; 0x02099EF0
	ldr r2, [sp, #4]
	ldr r0, [r0]
	bl _ZN9CUtilGame22setUnitActionParamByNoEti
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215CA30: .word gUtilGame
	arm_func_end FUN_ov132_0215c9a4

	arm_func_start FUN_ov132_0215ca34
FUN_ov132_0215ca34: ; 0x0215CA34
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0xa8
	mov r5, #0
	mov r8, r1
	add r10, sp, #0x28
	mov r7, r0
	mov r4, #0x80
	mov r6, r2
	mov r0, r10
	mov r1, r5
	mov r2, r4
	mov r9, r5
	bl MI_CpuFill8
	mov r0, r7
	mov r2, r10
	mov r1, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r8, #0xb]
	mov r2, #1
	str r0, [r8, #4]
	add r1, r1, #1
	strb r2, [r8, #0xa]
	strb r1, [r8, #0xb]
	ldr r1, [sp, #0x28]
	sub r0, r2, #3
	cmp r1, r0
	beq _0215CB50
	sub r0, r2, #2
	cmp r1, r0
	mov r8, r2
	bne _0215CBF4
	bl _Z14GetUserTeamIdxv
	str r5, [sp]
	add r10, sp, #8
	ldr r7, _0215CC74 ; 0x02099EF0
	str r4, [sp, #4]
	mov r1, r0
	ldr r0, [r7]
	mov r2, r10
	mov r3, #0x10
	bl _ZN9CUtilGame22collectTeamRosterUnitsEiPtiii
	mov r4, r0
	cmp r4, #0
	ble _0215CC5C
_0215CAE4:
	mov r0, r5, lsl #1
	ldrh r0, [r10, r0]
	mov r1, r9
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0215CB40
	ldr r1, [sp, #0x34]
	cmp r1, #1
	beq _0215CB14
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	bne _0215CB40
_0215CB14:
	ldr r0, [sp, #0x30]
	mov r1, r5, lsl #1
	cmp r0, #0
	ldr r0, [sp, #0x2c]
	mov r3, r8
	mov r2, r0, lsl #0xf
	ldrh r1, [r10, r1]
	ldr r0, [r7]
	moveq r3, r9
	mov r2, r2, lsr #0x10
	bl _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii
_0215CB40:
	add r5, r5, #1
	cmp r5, r4
	blt _0215CAE4
	b _0215CC5C
_0215CB50:
	mov r8, r2
	bl _Z18GetOpponentTeamIdxv
	str r5, [sp]
	add r10, sp, #8
	ldr r7, _0215CC74 ; 0x02099EF0
	str r4, [sp, #4]
	mov r1, r0
	ldr r0, [r7]
	mov r2, r10
	mov r3, #0x10
	bl _ZN9CUtilGame22collectTeamRosterUnitsEiPtiii
	mov r4, r0
	cmp r4, #0
	ble _0215CC5C
_0215CB88:
	mov r0, r5, lsl #1
	ldrh r0, [r10, r0]
	mov r1, r9
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0215CBE4
	ldr r1, [sp, #0x34]
	cmp r1, #1
	beq _0215CBB8
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	bne _0215CBE4
_0215CBB8:
	ldr r0, [sp, #0x30]
	mov r1, r5, lsl #1
	cmp r0, #0
	ldr r0, [sp, #0x2c]
	mov r3, r8
	mov r2, r0, lsl #0xf
	ldrh r1, [r10, r1]
	ldr r0, [r7]
	moveq r3, r9
	mov r2, r2, lsr #0x10
	bl _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii
_0215CBE4:
	add r5, r5, #1
	cmp r5, r4
	blt _0215CB88
	b _0215CC5C
_0215CBF4:
	mov r0, r7
	bl FUN_ov16_0210c768
	mov r1, r5
	str r0, [sp, #0x28]
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0215CC5C
	ldr r1, [sp, #0x34]
	cmp r1, #1
	beq _0215CC28
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	bne _0215CC5C
_0215CC28:
	ldr r0, [sp, #0x30]
	ldr r1, [sp, #0x28]
	cmp r0, #0
	ldr r2, [sp, #0x2c]
	ldr r0, _0215CC74 ; 0x02099EF0
	mov r3, #1
	mov r1, r1, lsl #0x10
	mov r2, r2, lsl #0xf
	ldr r0, [r0]
	moveq r3, #0
	mov r1, r1, lsr #0x10
	mov r2, r2, lsr #0x10
	bl _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii
_0215CC5C:
	mov r0, #1
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0xa8
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0215CC74: .word gUtilGame
	arm_func_end FUN_ov132_0215ca34

	arm_func_start FUN_ov132_0215cc78
FUN_ov132_0215cc78: ; 0x0215CC78
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r6, r0
	mov r5, r1
	mov r7, #0x80
	mov r4, r2
	mov r0, r8
	mov r2, r7
	mov r1, #0
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	cmp r1, #0
	beq _0215CCD0
	cmp r1, #1
	beq _0215CDC8
	b _0215CDEC
_0215CCD0:
	ldr r1, [sp, #4]
	cmp r1, #1
	subne r0, r7, #0x81
	cmpne r1, r0
	movne r0, #1
	strne r0, [sp, #4]
	ldr r0, [sp]
	mvn r1, #1
	cmp r0, r1
	beq _0215CD48
	add r1, r1, #1
	cmp r0, r1
	bne _0215CD8C
	ldr r7, _0215CE04 ; 0x02099EF0
	str r0, [r5, #0xc]
	mov r8, #0
_0215CD10:
	bl _Z14GetUserTeamIdxv
	mov r1, r0
	ldr r0, [r7]
	mov r2, r8
	bl _ZN9CUtilGame11getTeamUnitEii
	mov r1, r0
	ldr r0, [r6]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0203bbf0
	add r8, r8, #1
	cmp r8, #0xb
	blt _0215CD10
	b _0215CDB8
_0215CD48:
	ldr r7, _0215CE04 ; 0x02099EF0
	str r0, [r5, #0xc]
	mov r8, #0
_0215CD54:
	bl _Z18GetOpponentTeamIdxv
	mov r1, r0
	ldr r0, [r7]
	mov r2, r8
	bl _ZN9CUtilGame11getTeamUnitEii
	mov r1, r0
	ldr r0, [r6]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0203bbf0
	add r8, r8, #1
	cmp r8, #0xb
	blt _0215CD54
	b _0215CDB8
_0215CD8C:
	mov r1, #0
	bl _Z18FindActiveUnitByNoti
	mov r1, r0
	ldr r0, [r6]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0203bbf0
	str r0, [r5, #0xc]
	cmp r0, #0x16
	moveq r0, #1
	streqb r0, [r5, #0xa]
_0215CDB8:
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _0215CDEC
_0215CDC8:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	bl FUN_0203bd48
	cmp r0, #0
	moveq r0, #1
	ldreqsb r1, [r5, #0xb]
	streqb r0, [r5, #0xa]
	addeq r0, r1, #1
	streqb r0, [r5, #0xb]
_0215CDEC:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215CE04: .word gUtilGame
	arm_func_end FUN_ov132_0215cc78

	arm_func_start FUN_ov132_0215ce08
FUN_ov132_0215ce08: ; 0x0215CE08
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r6, sp, #4
	mov r7, r0
	mov r5, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	cmp r1, #0
	beq _0215CE5C
	cmp r1, #1
	beq _0215CEB4
	b _0215CEEC
_0215CE5C:
	ldr r0, _0215CF04 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _0215CE7C
	ldr r3, [sp, #0x10]
	add r1, sp, #8
	add r2, sp, #0xc
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215CE7C:
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r7]
	ldr r1, [sp, #4]
	ldr r2, [sp, #8]
	ldr r3, [sp, #0xc]
	bl FUN_0203bdcc
	str r0, [r5, #0xc]
	cmn r0, #1
	movle r0, #1
	strleb r0, [r5, #0xa]
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	b _0215CEE8
_0215CEB4:
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	bl FUN_0203bf34
	cmp r0, #0
	beq _0215CED8
	ldr r0, [r7]
	bl FUN_0203cb90
	cmp r0, #0
	beq _0215CEEC
_0215CED8:
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
	add r0, r1, #1
_0215CEE8:
	strb r0, [r5, #0xb]
_0215CEEC:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0215CF04: .word gUtilGame
	arm_func_end FUN_ov132_0215ce08

	arm_func_start FUN_ov132_0215cf08
FUN_ov132_0215cf08: ; 0x0215CF08
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x8c
	add r6, sp, #0xc
	mov r7, r0
	mov r5, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp, #0x18]
	str r0, [sp]
	ldr r0, [sp, #0x1c]
	str r0, [sp, #4]
	ldr r0, [sp, #0x20]
	str r0, [sp, #8]
	ldr r0, [r7]
	ldr r1, [sp, #0xc]
	ldr r2, [sp, #0x10]
	ldr r3, [sp, #0x14]
	bl FUN_0203bf6c
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	cmp r4, #0
	strb r0, [r5, #0xb]
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x8c
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215cf08

	arm_func_start FUN_ov132_0215cf9c
FUN_ov132_0215cf9c: ; 0x0215CF9C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x84
	add r5, sp, #4
	mov r6, r0
	mov r8, r2
	mov r4, #0
	mov r9, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r9
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldr r1, _0215D0DC ; 0x02099EF0
	str r0, [r9, #4]
	ldr r0, [r1]
	cmp r0, #0
	beq _0215CFFC
	add r1, sp, #8
	add r2, sp, #0xc
	mov r3, r4
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215CFFC:
	ldr r0, [sp, #8]
	ldr r6, [sp, #0xc]
	cmp r0, #0
	ldr r7, [sp, #0x10]
	mov r0, r0, lsl #0xc
	ble _0215D028
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0215D034
_0215D028:
	bl _fflt
	mov r1, #0x3f000000
	bl _fsub
_0215D034:
	bl _ffix
	ldr r1, _0215D0E0 ; =0x0209A720
	mov r5, r0
	cmp r6, #0
	ldr r4, [r1, #0xd4]
	mov r0, r6, lsl #0xc
	ble _0215D064
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0215D070
_0215D064:
	bl _fflt
	mov r1, #0x3f000000
	bl _fsub
_0215D070:
	bl _ffix
	ldr r1, _0215D0E0 ; =0x0209A720
	ldr r10, _0215D0DC ; 0x02099EF0
	ldr r1, [r1, #0xd8]
	cmp r7, #0
	add r6, r1, r0
	ldr r0, [r10]
	mov r1, #2
	moveq r7, #8
	bl _ZN9CUtilGame17setMatchHudActiveEi
	str r6, [sp]
	ldr r0, [r10]
	ldr r1, [sp, #4]
	mov r2, r7
	add r3, r4, r5
	bl _ZN9CUtilGame20setFieldScrollBoundsEiiii
	ldrsb r0, [r9, #0xb]
	mov r1, #1
	strb r1, [r9, #0xa]
	add r0, r0, #1
	strb r0, [r9, #0xb]
	cmp r8, #0
	ldrnesb r0, [r9, #0xa]
	strne r0, [r8]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_0215D0DC: .word gUtilGame
_0215D0E0: .word gFieldEnvData
	arm_func_end FUN_ov132_0215cf9c

	arm_func_start FUN_ov132_0215d0e4
FUN_ov132_0215d0e4: ; 0x0215D0E4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x108
	add r7, sp, #0x88
	movs r6, r2
	mov r9, r0
	mov r8, r1
	mov r5, #0
	mov r1, #0
	mov r0, r7
	mov r2, #0x80
	mov r4, #1
	strne r5, [r6]
	bl MI_CpuFill8
	mov r0, r9
	mov r1, r8
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	strb r4, [r8, #0xa]
	ldrsb r1, [r8, #0xb]
	str r0, [r8, #4]
	cmp r6, #0
	add r0, r1, #1
	strb r0, [r8, #0xb]
	ldrnesb r0, [r8, #0xa]
	ldr r4, _0215D498 ; 0x02099EF0
	strne r0, [r6]
	ldr r0, [r4]
	cmp r0, #0
	addeq sp, sp, #0x108
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	addne sp, sp, #0x108
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r4]
	ldr r4, _0215D49C ; =0x0209A2C0
	bl _ZN9CUtilGame16allocShootRecordEv
	movs r8, r0
	addeq sp, sp, #0x108
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r1, [sp, #0x88]
	ldr r0, _0215D4A0 ; =gLogicThink
	bl _ZN11CLogicThink14getCommandInfoEi
	cmp r0, #0
	beq _0215D1FC
	ldrb r1, [r0]
	mov r2, #1
	mov r7, r2
	cmp r1, #1
	cmpne r1, #5
	movne r7, #0
	mov r3, r2
	cmp r7, #0
	bne _0215D1D4
	ldrb r1, [r0]
	cmp r1, #2
	movne r3, #0
_0215D1D4:
	cmp r3, #0
	bne _0215D1E8
	ldrb r0, [r0]
	cmp r0, #6
	movne r2, #0
_0215D1E8:
	mov r0, #1
	cmp r2, #0
	movne r0, #0
	cmp r0, #0
	bne _0215D208
_0215D1FC:
	add sp, sp, #0x108
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215D208:
	ldr r0, [r4, #0x48]
	bl _Z7GetUniti
	movs r9, r0
	addeq sp, sp, #0x108
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	bl _ZN4Unit10getTeamIdxEv
	ldr r11, _0215D498 ; 0x02099EF0
	cmp r0, #0
	mov r10, #1
	movne r10, #0
	ldr r0, [r11]
	mov r1, r10
	bl _ZN9CUtilGame15getPkGoalkeeperEi
	movs r7, r0
	addeq sp, sp, #0x108
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp, #0x88]
	add r2, sp, #0x14
	strh r0, [r8, #8]
	ldrsh r0, [r9, #0x94]
	mov r1, r10
	strb r0, [r8, #0xc]
	mov r0, #0
	strb r0, [r8, #0xf]
	ldrsh r0, [r7, #0x94]
	strb r0, [r8, #0xd]
	ldr r0, [r11]
	bl _ZN9CUtilGame21selectCpuShootCommandEiPi
	ldr r0, [sp, #0x14]
	mov r10, #1
	strh r0, [r8, #0xa]
	mov r0, #0
	stmia sp, {r0, r10}
	str r7, [sp, #8]
	str r0, [sp, #0xc]
	ldr r0, [r11]
	mov r1, r9
	mov r2, #0
	mov r3, #9
	bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
	mov r1, r0
	mov r0, r8
	bl _ZN11ShootRecord15setShooterPowerEi
	mov r0, #0
	stmia sp, {r0, r10}
	str r9, [sp, #8]
	mov r1, r7
	str r0, [sp, #0xc]
	mov r7, #8
	ldr r0, [r11]
	mov r2, #0
	mov r3, r7
	bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
	mov r1, r0
	mov r0, r8
	bl _ZN11ShootRecord14setKeeperPowerEi
	mov r0, r9
	bl _ZN4Unit10getTeamIdxEv
	ldr r1, _0215D4A4 ; =0x020EAB04
	adds r8, r1, r0, lsl #3
	addeq sp, sp, #0x108
	moveq r0, r10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r8
	mov r2, r7
	add r1, r4, #0x18
	bl MI_CpuCopy8
	ldr r0, [sp, #0x8c]
	strb r10, [r4, #0x5c]
	cmp r0, #1
	movne r10, #0
	mov r1, #1
	cmp r10, #0
	moveq r1, #0
	mov r0, r4
	bl _ZN9BallState14setShootFlag40Ei
	ldrb r0, [r4, #0x5f]
	tst r0, #0x40
	movne r0, #1
	moveq r0, #0
	cmp r0, #0
	beq _0215D460
	add r10, sp, #0x28
	mov r0, r4
	mov r1, r10
	mov r2, #0x60
	bl MI_CpuCopy8
	ldr r7, _0215D498 ; 0x02099EF0
	ldr r0, [r7]
	bl _ZN9CUtilGame14getBallZoneIdxEv
	stmia sp, {r0, r10}
	str r9, [sp, #8]
	ldr r0, [r7]
	mov r3, #0x16
	ldmia r8, {r1, r2}
	bl _ZN9CUtilGame18launchGoalKickBallEv
	ldrh r3, [sp, #0x7a]
	ldr r0, [r7]
	ldr r1, [r9, #0x84]
	mov r3, r3, asr #4
	ldr lr, [r1, #4]
	ldr r1, [r1]
	ldr r7, _0215D4A8 ; =FX_SinCosTable_
	mov r3, r3, lsl #1
	mov r2, r8
	mov r8, r3, lsl #1
	add r3, r3, #1
	mov r3, r3, lsl #1
	ldrsh r12, [r7, r3]
	ldrsh r10, [r7, r8]
	mov r3, #0x64000
	mov r11, r12, asr #0x1f
	umull r9, r8, r10, r3
	mov r7, r10, asr #0x1f
	mov r3, #0x64000
	mla r8, r7, r3, r8
	adds r7, r9, #0x800
	adc r3, r8, #0
	mov r7, r7, lsr #0xc
	orr r7, r7, r3, lsl #20
	add r3, lr, r7
	str r3, [sp, #0x24]
	mov r3, #0x64000
	umull r8, r7, r12, r3
	mov r3, #0x64000
	mla r7, r11, r3, r7
	adds r8, r8, #0x800
	adc r3, r7, #0
	mov r7, r8, lsr #0xc
	str r1, [sp, #0x10]
	orr r7, r7, r3, lsl #20
	ldr r3, [sp, #0x10]
	str r1, [sp, #0x18]
	add r3, r3, r7
	add r1, sp, #0x18
	str lr, [sp, #0x1c]
	str r3, [sp, #0x20]
	bl _ZN9CUtilGame21calcSegmentPointCrossEPKlPK8FieldPos
	cmp r0, #0
	movlt r5, #1
	blt _0215D448
	movgt r5, #2
_0215D448:
	ldrh r1, [sp, #0x7a]
	ldrsh r0, [sp, #0x7c]
	cmp r6, #0
	strh r1, [r4, #0x52]
	strh r0, [r4, #0x54]
	strne r5, [r6]
_0215D460:
	ldr r0, _0215D4AC ; =0x020A0640
	ldrb r0, [r0, #0x1a]
	cmp r0, #0
	beq _0215D48C
	ldr r0, _0215D4B0 ; =0x0209AEC0
	ldrb r0, [r0, #0x64]
	cmp r0, #0
	bne _0215D48C
	mov r0, r4
	mov r1, #0
	bl _ZN9BallState14setShootFlag40Ei
_0215D48C:
	mov r0, #1
	add sp, sp, #0x108
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215D498: .word gUtilGame
_0215D49C: .word gBall
_0215D4A0: .word gLogicThink
_0215D4A4: .word gPlayGoalTimers
_0215D4A8: .word FX_SinCosTable_
_0215D4AC: .word gGameData
_0215D4B0: .word gWirelessUtil
	arm_func_end FUN_ov132_0215d0e4

	arm_func_start FUN_ov132_0215d4b4
FUN_ov132_0215d4b4: ; 0x0215D4B4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r1
	mov r6, #0x80
	mov r4, r2
	mov r0, r7
	mov r2, r6
	mov r1, #0
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	cmp r1, #0
	beq _0215D50C
	cmp r1, #1
	beq _0215D540
	b _0215D578
_0215D50C:
	ldr r0, [r8]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0203c3fc
	sub r1, r6, #0x81
	str r0, [r5, #0xc]
	cmp r0, r1
	movle r0, #1
	strleb r0, [r5, #0xa]
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	b _0215D574
_0215D540:
	ldr r0, [r8]
	ldr r1, [r5, #0xc]
	bl FUN_0203c6c4
	cmp r0, #0
	beq _0215D564
	ldr r0, [r8]
	bl FUN_0203cb90
	cmp r0, #0
	beq _0215D578
_0215D564:
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
	add r0, r1, #1
_0215D574:
	strb r0, [r5, #0xb]
_0215D578:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0215d4b4

	arm_func_start FUN_ov132_0215d590
FUN_ov132_0215d590: ; 0x0215D590
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x88
	add r7, sp, #8
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	cmp r1, #0
	beq _0215D5E4
	cmp r1, #1
	beq _0215D644
	b _0215D67C
_0215D5E4:
	ldr r0, _0215D694 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _0215D604
	ldr r3, [sp, #0x18]
	add r1, sp, #0xc
	add r2, sp, #0x10
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215D604:
	ldr r0, [sp, #0x14]
	str r0, [sp]
	ldr r0, [sp, #0x18]
	str r0, [sp, #4]
	ldr r0, [r6]
	ldr r1, [sp, #8]
	ldr r2, [sp, #0xc]
	ldr r3, [sp, #0x10]
	bl FUN_0203c4e4
	str r0, [r5, #0xc]
	cmn r0, #1
	movle r0, #1
	strleb r0, [r5, #0xa]
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	b _0215D678
_0215D644:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	bl FUN_0203c6c4
	cmp r0, #0
	beq _0215D668
	ldr r0, [r6]
	bl FUN_0203cb90
	cmp r0, #0
	beq _0215D67C
_0215D668:
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
	add r0, r1, #1
_0215D678:
	strb r0, [r5, #0xb]
_0215D67C:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x88
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215D694: .word gUtilGame
	arm_func_end FUN_ov132_0215d590

	arm_func_start FUN_ov132_0215d698
FUN_ov132_0215d698: ; 0x0215D698
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r7, r0
	mov r5, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp, #4]
	cmp r1, #0
	ble _0215D6EC
	ldr r0, _0215D730 ; =0x00002710
	cmp r1, r0
	ble _0215D6F4
_0215D6EC:
	mov r0, #0x64
	str r0, [sp, #4]
_0215D6F4:
	ldr r0, [r7]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	bl FUN_0203c988
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215D730: .word 0x00002710
	arm_func_end FUN_ov132_0215d698

	arm_func_start FUN_ov132_0215d734
FUN_ov132_0215d734: ; 0x0215D734
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r7, r0
	mov r5, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp, #4]
	ldr r1, [sp]
	cmp r0, #0
	rsblt r0, r0, #0
	strlt r0, [sp, #4]
	ldr r0, [r7]
	ldr r2, [sp, #4]
	and r1, r1, #0xff
	bl FUN_0203ca38
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215d734

	arm_func_start FUN_ov132_0215d7c0
FUN_ov132_0215d7c0: ; 0x0215D7C0
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r4, sp, #4
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r7]
	ldr r1, [sp, #4]
	ldr r2, [sp, #8]
	ldr r3, [sp, #0xc]
	bl FUN_0203d998
	ldrsb r0, [r6, #0xb]
	mov r1, #1
	strb r1, [r6, #0xa]
	add r0, r0, #1
	cmp r5, #0
	strb r0, [r6, #0xb]
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215d7c0

	arm_func_start FUN_ov132_0215d844
FUN_ov132_0215d844: ; 0x0215D844
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	ldr r0, [r7]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	bl FUN_0203db34
	ldrsb r0, [r6, #0xb]
	mov r1, #1
	strb r1, [r6, #0xa]
	add r0, r0, #1
	strb r0, [r6, #0xb]
	cmp r5, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215d844

	arm_func_start FUN_ov132_0215d8bc
FUN_ov132_0215d8bc: ; 0x0215D8BC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp]
	cmp r0, #0
	ldr r0, [sp, #4]
	strlt r6, [sp]
	cmp r0, #0
	movlt r0, #0
	strlt r0, [sp, #4]
	blt _0215D928
	cmp r0, #0x2000
	movgt r0, #0x2000
	strgt r0, [sp, #4]
_0215D928:
	ldr r6, _0215D970 ; 0x02099EF0
	ldr r1, [sp]
	ldr r0, [r6]
	bl _ZN9CUtilGame21setSlowMoTimerSecondsEi
	ldr r0, [r6]
	ldr r1, [sp, #4]
	bl _ZN9CUtilGame17setMatchTimeScaleEl
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215D970: .word gUtilGame
	arm_func_end FUN_ov132_0215d8bc

	arm_func_start FUN_ov132_0215d974
FUN_ov132_0215d974: ; 0x0215D974
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x94
	add r7, sp, #0x14
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldr r7, _0215DA44 ; 0x02099EF0
	str r0, [r6, #4]
	ldr r0, [r7]
	cmp r0, #0
	beq _0215DA1C
	mov r1, #1
	bl _ZN9CUtilGame18getEventPacketDataEi
	movs r3, r0
	beq _0215DA1C
	ldr r0, [sp, #0x14]
	add r1, sp, #0xc
	str r0, [sp]
	ldr r0, [r7]
	ldmia r3, {r2, r3}
	bl _ZN9CUtilGame24updateMatchCameraOffsetAEv
	cmp r0, #0
	beq _0215DA1C
	ldr r12, [sp, #0xc]
	ldr r4, [sp, #0x10]
	ldr r0, [r7]
	ldr r3, [sp, #0x14]
	add r1, sp, #8
	add r2, sp, #4
	str r12, [sp, #8]
	str r4, [sp, #4]
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
	ldr r4, [sp, #8]
_0215DA1C:
	ldrsb r0, [r6, #0xb]
	mov r1, #1
	strb r1, [r6, #0xa]
	add r0, r0, #1
	strb r0, [r6, #0xb]
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x94
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0215DA44: .word gUtilGame
	arm_func_end FUN_ov132_0215d974

	arm_func_start FUN_ov132_0215da48
FUN_ov132_0215da48: ; 0x0215DA48
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x94
	add r7, sp, #0x14
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldr r7, _0215DB18 ; 0x02099EF0
	str r0, [r6, #4]
	ldr r0, [r7]
	cmp r0, #0
	beq _0215DAF0
	mov r1, #1
	bl _ZN9CUtilGame18getEventPacketDataEi
	movs r3, r0
	beq _0215DAF0
	ldr r0, [sp, #0x14]
	add r1, sp, #0xc
	str r0, [sp]
	ldr r0, [r7]
	ldmia r3, {r2, r3}
	bl _ZN9CUtilGame24updateMatchCameraOffsetAEv
	cmp r0, #0
	beq _0215DAF0
	ldr r12, [sp, #0xc]
	ldr r4, [sp, #0x10]
	ldr r0, [r7]
	ldr r3, [sp, #0x14]
	add r1, sp, #8
	add r2, sp, #4
	str r12, [sp, #8]
	str r4, [sp, #4]
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
	ldr r4, [sp, #4]
_0215DAF0:
	ldrsb r0, [r6, #0xb]
	mov r1, #1
	strb r1, [r6, #0xa]
	add r0, r0, #1
	strb r0, [r6, #0xb]
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x94
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0215DB18: .word gUtilGame
	arm_func_end FUN_ov132_0215da48

	arm_func_start FUN_ov132_0215db1c
FUN_ov132_0215db1c: ; 0x0215DB1C
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x8c
	add r4, sp, #0xc
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r2, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	cmp r5, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	ldr r0, [sp, #0x14]
	cmp r0, #0
	addlt sp, sp, #0x8c
	movlt r0, #1
	ldmltfd sp!, {r4, r5, r6, r7, pc}
	ldr r0, _0215DD68 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	addeq sp, sp, #0x8c
	moveq r0, #1
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	cmp r0, #0
	ldr r4, _0215DD6C ; =0x0209A2C0
	beq _0215DBC0
	ldr r3, [sp, #0x18]
	add r1, sp, #0xc
	add r2, sp, #0x10
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215DBC0:
	cmp r4, #0
	ldrne r5, _0215DD68 ; 0x02099EF0
	ldrne r0, [r5]
	cmpne r0, #0
	beq _0215DD5C
	ldr r6, [r4]
	mov r12, #0x80000000
	ldr r3, [r4, #4]
	ldr r2, [r4, #8]
	mov r0, r4
	mov r1, #1
	str r12, [r4, #0x18]
	str r12, [r4, #0x1c]
	str r6, [r4, #0xc]
	str r3, [r4, #0x10]
	str r2, [r4, #0x14]
	bl _ZN9BallState14setBallStoppedEi
	mov r6, #0
	mov r0, r4
	mov r1, r6
	bl _ZN9BallState13setBallLockedEi
	ldr r0, [sp, #0x18]
	str r6, [r4, #0x34]
	str r6, [r4, #0x38]
	str r6, [r4, #0x3c]
	str r6, [r4, #0x30]
	str r6, [r4, #0x40]
	strb r6, [r4, #0x5c]
	strh r6, [r4, #0x54]
	str r0, [sp]
	ldr r0, [r5]
	ldr r2, [sp, #0xc]
	ldr r3, [sp, #0x10]
	add r1, sp, #4
	bl _ZN9CUtilGame22updateMatchCameraFocusEv
	cmp r0, #0
	beq _0215DC7C
	ldr r1, [sp, #4]
	ldr r0, [sp, #8]
	mov r3, r1
	mov r2, r0
	str r3, [r4]
	str r2, [r4, #4]
	str r1, [r4, #0x18]
	str r0, [r4, #0x1c]
	str r1, [r4, #0x20]
	str r0, [r4, #0x24]
_0215DC7C:
	mov r1, #0
	ldr r3, [sp, #0x14]
	ldr r2, [r4, #0x48]
	mov r5, r3, lsl #0xc
	sub r0, r1, #1
	str r0, [r4, #0x48]
	str r1, [r4, #0x44]
	strb r1, [r4, #0x58]
	cmp r3, #0
	moveq r1, #1
	mov r0, r4
	str r5, [r4, #8]
	str r5, [r4, #0x30]
	str r5, [r4, #0x40]
	str r2, [r4, #0x4c]
	bl _ZN9BallState14setBallStoppedEi
	ldr r0, _0215DD68 ; 0x02099EF0
	mov r1, #1
	ldr r0, [r0]
	bl _ZN9CUtilGame18getEventPacketDataEi
	cmp r0, #0
	beq _0215DD5C
	ldr r1, [r4]
	str r1, [r0]
	ldr r1, [r4, #4]
	str r1, [r0, #4]
	ldr r1, [r4, #8]
	str r1, [r0, #8]
	ldr r1, [r4, #0x18]
	str r1, [r0, #0xc]
	ldr r1, [r4, #0x1c]
	str r1, [r0, #0x10]
	ldr r1, [r4, #0x30]
	str r1, [r0, #0x14]
	ldr r1, [r4, #0x38]
	str r1, [r0, #0x18]
	ldr r1, [r4, #0x48]
	strh r1, [r0, #0x1c]
	ldr r1, [r4, #0x4c]
	strh r1, [r0, #0x1e]
	ldrh r1, [r4, #0x52]
	strh r1, [r0, #0x20]
	ldrh r1, [r4, #0x56]
	strh r1, [r0, #0x22]
	ldrb r1, [r4, #0x5c]
	strb r1, [r0, #0x24]
	ldrb r1, [r4, #0x58]
	strb r1, [r0, #0x25]
	ldrb r1, [r4, #0x59]
	strb r1, [r0, #0x26]
	ldrb r1, [r4, #0x5d]
	strb r1, [r0, #0x27]
	ldrb r1, [r4, #0x5a]
	strb r1, [r0, #0x28]
	ldrb r1, [r4, #0x5b]
	strb r1, [r0, #0x29]
_0215DD5C:
	mov r0, #1
	add sp, sp, #0x8c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0215DD68: .word gUtilGame
_0215DD6C: .word gBall
	arm_func_end FUN_ov132_0215db1c

	arm_func_start FUN_ov132_0215dd70
FUN_ov132_0215dd70: ; 0x0215DD70
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x84
	add r8, sp, #4
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r8
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r2, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	cmp r4, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r4]
	ldr r0, [sp, #0xc]
	cmp r0, #0
	ble _0215DDE0
	cmp r0, #0xc8
	ble _0215DDE8
_0215DDE0:
	mov r0, #0x64
	str r0, [sp, #0xc]
_0215DDE8:
	ldr r0, [sp, #0x10]
	cmp r0, #0
	addlt sp, sp, #0x84
	movlt r0, #1
	ldmltfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r0, _0215DF44 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	addeq sp, sp, #0x84
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r0, [sp, #8]
	cmp r0, #8
	addls pc, pc, r0, lsl #2
	b _0215DE88
_0215DE24: ; jump table
	b _0215DE88 ; case 0
	b _0215DE48 ; case 1
	b _0215DE50 ; case 2
	b _0215DE58 ; case 3
	b _0215DE60 ; case 4
	b _0215DE68 ; case 5
	b _0215DE70 ; case 6
	b _0215DE78 ; case 7
	b _0215DE80 ; case 8
_0215DE48:
	mov r4, #1
	b _0215DE94
_0215DE50:
	mov r4, #2
	b _0215DE94
_0215DE58:
	mov r4, #3
	b _0215DE94
_0215DE60:
	mov r4, #4
	b _0215DE94
_0215DE68:
	mov r4, #5
	b _0215DE94
_0215DE70:
	mov r4, #6
	b _0215DE94
_0215DE78:
	mov r4, #7
	b _0215DE94
_0215DE80:
	mov r4, #8
	b _0215DE94
_0215DE88:
	add sp, sp, #0x84
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0215DE94:
	ldr r0, [sp, #4]
	cmp r0, #0
	bge _0215DF10
	mvn r1, #0
	cmp r0, r1
	bne _0215DEB4
	bl _Z14GetUserTeamIdxv
	b _0215DEC4
_0215DEB4:
	sub r1, r1, #1
	cmp r0, r1
	bne _0215DEC8
	bl _Z18GetOpponentTeamIdxv
_0215DEC4:
	mov r5, r0
_0215DEC8:
	ldr r6, _0215DF44 ; 0x02099EF0
	mov r8, #0
_0215DED0:
	ldr r0, [r6]
	mov r1, r5
	mov r2, r8
	bl _ZN9CUtilGame11getTeamUnitEii
	movs r1, r0
	beq _0215DF00
	ldr r0, [sp, #0x10]
	mov r2, r4
	str r0, [sp]
	ldr r0, [r7]
	ldr r3, [sp, #0xc]
	bl FUN_0203ca84
_0215DF00:
	add r8, r8, #1
	cmp r8, #0xb
	blt _0215DED0
	b _0215DF38
_0215DF10:
	mov r1, #0
	bl _Z18FindActiveUnitByNoti
	movs r1, r0
	beq _0215DF38
	ldr r0, [sp, #0x10]
	mov r2, r4
	str r0, [sp]
	ldr r0, [r7]
	ldr r3, [sp, #0xc]
	bl FUN_0203ca84
_0215DF38:
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0215DF44: .word gUtilGame
	arm_func_end FUN_ov132_0215dd70

	arm_func_start FUN_ov132_0215df48
FUN_ov132_0215df48: ; 0x0215DF48
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	mov r1, #1
	ldr r2, [sp]
	sub r0, r1, #2
	cmp r2, r0
	ldr r0, [r8]
	moveq r1, r6
	bl FUN_0203cab4
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0215df48

	arm_func_start FUN_ov132_0215dfd0
FUN_ov132_0215dfd0: ; 0x0215DFD0
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r6, r0
	mov r5, r1
	mov r7, #0x80
	mov r4, r2
	mov r0, r8
	mov r2, r7
	mov r1, #0
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	cmp r1, #0
	beq _0215E028
	cmp r1, #1
	beq _0215E05C
	b _0215E07C
_0215E028:
	ldr r1, [sp]
	sub r0, r7, #0x81
	cmp r1, r0
	movne r0, #1
	strne r0, [sp]
	ldr r0, [r6]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	bl FUN_0203cad0
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _0215E07C
_0215E05C:
	ldr r0, [r6]
	bl FUN_0203cb5c
	cmp r0, #0
	moveq r0, #1
	ldreqsb r1, [r5, #0xb]
	streqb r0, [r5, #0xa]
	addeq r0, r1, #1
	streqb r0, [r5, #0xb]
_0215E07C:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0215dfd0

	arm_func_start FUN_ov132_0215e094
FUN_ov132_0215e094: ; 0x0215E094
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r4, r0
	mov r7, r1
	mov r6, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r4
	mov r1, r7
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	cmp r6, #0
	ldrnesb r0, [r7, #0xa]
	strne r0, [r6]
	ldr r0, [r4]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	bl FUN_0203cba8
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215e094

	arm_func_start FUN_ov132_0215e10c
FUN_ov132_0215e10c: ; 0x0215E10C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r4, r0
	mov r7, r1
	mov r6, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r4
	mov r1, r7
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	cmp r6, #0
	ldrnesb r0, [r7, #0xa]
	strne r0, [r6]
	ldr r0, [r4]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0203cc74
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215e10c

	arm_func_start FUN_ov132_0215e188
FUN_ov132_0215e188: ; 0x0215E188
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x90
	add r7, sp, #0x10
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldr r1, _0215E244 ; 0x02099EF0
	str r0, [r5, #4]
	ldr r0, [r1]
	cmp r0, #0
	beq _0215E1E4
	ldr r3, [sp, #0x1c]
	add r1, sp, #0x14
	add r2, sp, #0x18
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215E1E4:
	ldr r0, [sp, #0x1c]
	str r0, [sp]
	ldr r0, [sp, #0x20]
	str r0, [sp, #4]
	ldr r0, [sp, #0x24]
	str r0, [sp, #8]
	ldr r0, [sp, #0x28]
	str r0, [sp, #0xc]
	ldr r0, [r6]
	ldr r1, [sp, #0x10]
	ldr r2, [sp, #0x14]
	ldr r3, [sp, #0x18]
	bl FUN_0203c230
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x90
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215E244: .word gUtilGame
	arm_func_end FUN_ov132_0215e188

	arm_func_start FUN_ov132_0215e248
FUN_ov132_0215e248: ; 0x0215E248
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x90
	add r6, sp, #0x10
	mov r5, r0
	mov r7, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r5
	mov r1, r7
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r7, #4]
	ldrsb r0, [r7, #0xb]
	mov r1, #1
	strb r1, [r7, #0xa]
	add r0, r0, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp, #0x18]
	str r0, [sp]
	ldr r0, [sp, #0x1c]
	str r0, [sp, #4]
	ldr r0, [r5]
	ldr r2, [sp, #0x10]
	ldr r3, [sp, #0x14]
	bl FUN_0203cdc4
	mov r1, #0x80000000
	str r1, [sp, #8]
	ldr r1, _0215E2FC ; 0x02099EF0
	str r0, [sp, #0xc]
	ldr r0, [r1]
	cmp r0, #0
	beq _0215E2E4
	ldr r3, [sp, #0x14]
	add r1, sp, #0xc
	add r2, sp, #8
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215E2E4:
	cmp r4, #0
	ldrne r0, [sp, #0xc]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x90
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215E2FC: .word gUtilGame
	arm_func_end FUN_ov132_0215e248

	arm_func_start FUN_ov132_0215e300
FUN_ov132_0215e300: ; 0x0215E300
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x90
	add r8, sp, #0x10
	mov r6, r0
	mov r4, r2
	mov r7, #0
	mov r5, r1
	mov r0, r8
	mov r1, r7
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	mov r0, #1
	strb r0, [r5, #0xa]
	ldrsb r0, [r5, #0xb]
	mov r1, r7
	add r0, r0, #1
	strb r0, [r5, #0xb]
	ldr r0, [sp, #0x18]
	str r0, [sp]
	ldr r0, [sp, #0x1c]
	str r0, [sp, #4]
	ldr r0, [r6]
	ldr r2, [sp, #0x10]
	ldr r3, [sp, #0x14]
	bl FUN_0203cdc4
	mov r1, #0x80000000
	str r1, [sp, #8]
	ldr r1, _0215E3BC ; 0x02099EF0
	str r0, [sp, #0xc]
	ldr r0, [r1]
	cmp r0, #0
	beq _0215E3A4
	ldr r3, [sp, #0x14]
	add r1, sp, #8
	add r2, sp, #0xc
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215E3A4:
	cmp r4, #0
	ldrne r0, [sp, #0xc]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x90
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215E3BC: .word gUtilGame
	arm_func_end FUN_ov132_0215e300

	arm_func_start FUN_ov132_0215e3c0
FUN_ov132_0215e3c0: ; 0x0215E3C0
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r7, sp, #4
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r5, #0xb]
	mov r3, #1
	ldr r1, _0215E464 ; 0x02099EF0
	add r2, r2, #1
	strb r3, [r5, #0xa]
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	cmp r0, #0
	beq _0215E430
	ldr r3, [sp, #0x10]
	add r1, sp, #8
	add r2, sp, #0xc
	bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
_0215E430:
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [sp, #4]
	ldr r2, [sp, #8]
	ldr r3, [sp, #0xc]
	bl FUN_0203cf34
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0215E464: .word gUtilGame
	arm_func_end FUN_ov132_0215e3c0

	arm_func_start FUN_ov132_0215e468
FUN_ov132_0215e468: ; 0x0215E468
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	mov r0, #1
	strb r0, [r6, #0xa]
	ldrsb r0, [r6, #0xb]
	add r0, r0, #1
	strb r0, [r6, #0xb]
	ldr r0, [r7]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0203cfc4
	cmp r5, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215e468

	arm_func_start FUN_ov132_0215e4e4
FUN_ov132_0215e4e4: ; 0x0215E4E4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x84
	add r9, sp, #4
	mov r8, r0
	mov r5, #0
	mov r7, r1
	mov r4, #0x80
	mov r6, r2
	mov r0, r9
	mov r1, r5
	mov r2, r4
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r9
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	cmp r1, #0
	beq _0215E540
	cmp r1, #1
	beq _0215E5D0
	b _0215E608
_0215E540:
	ldr r9, _0215E620 ; 0x02099EF0
	ldr r0, [r9]
	cmp r0, #0
	beq _0215E59C
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	beq _0215E59C
	ldr r0, [r9]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _0215E59C
	bl _ZN13STacticsState10getTeamIdxEv
	bl _Z10IsUserTeami
	cmp r0, #0
	bne _0215E59C
	ldr r0, [sp, #8]
	cmp r0, #0
	sublt r5, r4, #0x134
	blt _0215E590
	movgt r5, #0xb4
_0215E590:
	ldr r0, [sp, #8]
	add r0, r0, r5
	str r0, [sp, #8]
_0215E59C:
	ldr r0, [sp, #0x10]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	str r0, [sp]
	ldr r0, [r8]
	ldr r1, [sp, #4]
	ldr r2, [sp, #8]
	ldr r3, [sp, #0xc]
	bl FUN_0203d100
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #0xc]
	b _0215E600
_0215E5D0:
	ldr r0, [r8]
	ldr r1, [r7, #0xc]
	bl FUN_0203d07c
	cmp r0, #0
	beq _0215E5F4
	ldr r0, [r8]
	bl FUN_0203cb90
	cmp r0, #0
	beq _0215E608
_0215E5F4:
	ldrsb r1, [r7, #0xb]
	mov r0, #1
	strb r0, [r7, #0xa]
_0215E600:
	add r0, r1, #1
	strb r0, [r7, #0xb]
_0215E608:
	cmp r6, #0
	ldrnesb r0, [r7, #0xa]
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0215E620: .word gUtilGame
	arm_func_end FUN_ov132_0215e4e4

	arm_func_start FUN_ov132_0215e624
FUN_ov132_0215e624: ; 0x0215E624
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r7, r0
	mov r5, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	cmp r1, #0
	beq _0215E678
	cmp r1, #1
	beq _0215E6AC
	b _0215E6E4
_0215E678:
	ldr r0, [r7]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0203d360
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	cmp r0, #0
	movlt r0, #1
	strltb r0, [r5, #0xa]
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	b _0215E6E0
_0215E6AC:
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	bl FUN_0203d2dc
	cmp r0, #0
	beq _0215E6D0
	ldr r0, [r7]
	bl FUN_0203cb90
	cmp r0, #0
	beq _0215E6E4
_0215E6D0:
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
	add r0, r1, #1
_0215E6E0:
	strb r0, [r5, #0xb]
_0215E6E4:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215e624

	arm_func_start FUN_ov132_0215e6fc
FUN_ov132_0215e6fc: ; 0x0215E6FC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xe4
	add r4, sp, #0x64
	mov r10, r0
	mov r5, r1
	str r2, [sp]
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r10
	mov r1, r5
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r5, #0xb]
	str r0, [r5, #4]
	strb r1, [r5, #0xa]
	add r0, r2, #1
	strb r0, [r5, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	subne r1, r1, #2
	strne r1, [r0]
	ldr r0, _0215E960 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	addeq sp, sp, #0xe4
	moveq r0, #1
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r4, #0
	mov r0, r4
	bl _Z10IsUserTeami
	cmp r0, #0
	moveq r4, #1
	ldr r0, [sp, #0x64]
	mov r1, #1
	cmp r4, #0
	movne r1, #0
	cmp r0, #1
	ldr r0, [sp, #0x68]
	mov r8, r4
	movne r8, r1
	str r0, [sp, #8]
	cmp r0, #0xb
	movhs r0, #0
	strhs r0, [sp, #8]
	ldr r0, [sp, #0x6c]
	cmp r0, #1
	beq _0215E7D0
	cmp r0, #2
	movne r1, r8
	mov r4, r1
_0215E7D0:
	ldr r0, _0215E960 ; 0x02099EF0
	ldr r2, [sp, #0x70]
	ldr r0, [r0]
	mov r1, r8
	str r2, [sp, #4]
	bl _ZN9CUtilGame16getTeamPitchSideEi
	cmp r0, #0
	ldr r0, _0215E960 ; 0x02099EF0
	mov r9, #1
	ldr r0, [r0]
	mov r1, r4
	movne r9, #0
	bl _ZN9CUtilGame16getTeamPitchSideEi
	mov r1, r0
	ldr r0, _0215E960 ; 0x02099EF0
	mov r7, #0
	ldr r0, [r0]
	mov r2, r7
	bl _ZN9CUtilGame16getGoalNetDepthYEil
	mvn r4, #0x80000000
	mov r11, r0
	sub r5, r4, #0x80000000
_0215E828:
	ldr r0, _0215E960 ; 0x02099EF0
	mov r1, r8
	ldr r0, [r0]
	mov r2, r7
	bl _ZN9CUtilGame11getTeamUnitEii
	movs r6, r0
	addeq r0, sp, #0x38
	streq r5, [r0, r7, lsl #2]
	beq _0215E894
	bl _ZN4Unit12getRawUnitIdEv
	add r1, sp, #0x38
	str r0, [r1, r7, lsl #2]
	ldr r0, [r10]
	ldr r2, [sp, #4]
	mov r1, r6
	mov r3, r9
	bl FUN_0203d4fc
	cmp r0, #0
	addne r0, sp, #0xc
	strne r4, [r0, r7, lsl #2]
	bne _0215E894
	ldr r0, [r6, #0x84]
	ldr r0, [r0, #4]
	subs r1, r0, r11
	rsbmi r1, r1, #0
	add r0, sp, #0xc
	str r1, [r0, r7, lsl #2]
_0215E894:
	add r7, r7, #1
	cmp r7, #0xb
	blt _0215E828
	mov r8, #0
	add r2, sp, #0x38
	add r5, sp, #0xc
_0215E8AC:
	add r7, r8, #1
	cmp r7, #0xb
	bge _0215E8EC
_0215E8B8:
	ldr r4, [r5, r7, lsl #2]
	ldr r3, [r5, r8, lsl #2]
	cmp r3, r4
	ble _0215E8E0
	ldr r1, [r2, r7, lsl #2]
	ldr r0, [r2, r8, lsl #2]
	str r3, [r5, r7, lsl #2]
	str r0, [r2, r7, lsl #2]
	str r4, [r5, r8, lsl #2]
	str r1, [r2, r8, lsl #2]
_0215E8E0:
	add r7, r7, #1
	cmp r7, #0xb
	blt _0215E8B8
_0215E8EC:
	add r8, r8, #1
	cmp r8, #0xa
	blt _0215E8AC
	ldr r0, [sp, #8]
	add r2, sp, #0x38
	ldr r0, [r2, r0, lsl #2]
	mvn r1, #0
	cmp r0, r1
	ldrne r0, [sp, #8]
	addne r2, sp, #0xc
	ldrne r0, [r2, r0, lsl #2]
	subne r1, r1, #0x80000000
	cmpne r0, r1
	moveq r0, #0
	streq r0, [sp, #8]
	cmp r6, #0
	addeq sp, sp, #0xe4
	moveq r0, #1
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp]
	cmp r0, #0
	ldrne r0, [sp, #8]
	addne r1, sp, #0x38
	ldrne r1, [r1, r0, lsl #2]
	ldrne r0, [sp]
	strne r1, [r0]
	mov r0, #1
	add sp, sp, #0xe4
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215E960: .word gUtilGame
	arm_func_end FUN_ov132_0215e6fc

	arm_func_start FUN_ov132_0215e964
FUN_ov132_0215e964: ; 0x0215E964
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r6, sp, #4
	mov r7, r0
	mov r5, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	cmp r1, #0
	beq _0215E9B8
	cmp r1, #1
	beq _0215E9E0
	b _0215EA18
_0215E9B8:
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r7]
	ldr r1, [sp, #4]
	ldr r2, [sp, #8]
	ldr r3, [sp, #0xc]
	bl FUN_0203d734
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #0xc]
	b _0215EA10
_0215E9E0:
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	bl FUN_0203d914
	cmp r0, #0
	beq _0215EA04
	ldr r0, [r7]
	bl FUN_0203cb90
	cmp r0, #0
	beq _0215EA18
_0215EA04:
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
_0215EA10:
	add r0, r1, #1
	strb r0, [r5, #0xb]
_0215EA18:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0215e964

	arm_func_start FUN_ov132_0215ea30
FUN_ov132_0215ea30: ; 0x0215EA30
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r7
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldr r1, _0215EAB4 ; 0x02099EF0
	str r0, [r6, #4]
	ldr r0, [r1]
	cmp r0, #0
	beq _0215EA8C
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	cmp r0, #0
	ldrneb r4, [r0, #0x15]
_0215EA8C:
	ldrsb r0, [r6, #0xb]
	mov r1, #1
	strb r1, [r6, #0xa]
	add r0, r0, #1
	strb r0, [r6, #0xb]
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215EAB4: .word gUtilGame
	arm_func_end FUN_ov132_0215ea30

	arm_func_start FUN_ov132_0215eab8
FUN_ov132_0215eab8: ; 0x0215EAB8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x84
	add r4, sp, #4
	mov r5, r0
	mov r9, r2
	mov r8, #0
	mov r10, r1
	mov r0, r4
	mov r1, r8
	mov r2, #0x80
	mov r7, #1
	bl MI_CpuFill8
	mov r0, r5
	mov r1, r10
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldr r4, _0215EBDC ; 0x02099EF0
	str r0, [r10, #4]
	ldr r0, [r4]
	cmp r0, #0
	beq _0215EB18
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	bne _0215EB40
_0215EB18:
	ldrsb r0, [r10, #0xb]
	strb r7, [r10, #0xa]
	cmp r9, #0
	add r0, r0, #1
	strb r0, [r10, #0xb]
	ldrnesb r0, [r10, #0xa]
	add sp, sp, #0x84
	strne r0, [r9]
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215EB40:
	ldr r11, _0215EBE0 ; =g3DFieldSprite
	b _0215EBAC
_0215EB48:
	ldr r0, [r4]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r6, r0
	beq _0215EBA8
	ldr r0, _0215EBE4 ; =gLogicThink
	mov r1, r6
	bl _ZN11CLogicThink17updateUnitStaminaEP4Unit
	movs r5, r0
	beq _0215EBA8
	mov r0, r6
	bl _ZN4Unit12getRawUnitIdEv
	mov r1, r0
	ldr r0, [r4]
	ldr r2, [r5, #0x28]
	ldr r3, [r5, #0x2c]
	bl _ZN9CUtilGame19setUnitFieldPosByNoEtll
	ldrb r3, [r5, #0x24]
	ldr r0, [r6, #0x84]
	mov r1, r6
	ldrb r2, [r0, #0x1d]
	str r7, [sp]
	ldr r0, [r11]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
_0215EBA8:
	add r8, r8, #1
_0215EBAC:
	cmp r8, #0x16
	blt _0215EB48
	ldrsb r0, [r10, #0xb]
	strb r7, [r10, #0xa]
	cmp r9, #0
	add r0, r0, #1
	strb r0, [r10, #0xb]
	ldrnesb r0, [r10, #0xa]
	strne r0, [r9]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0215EBDC: .word gUtilGame
_0215EBE0: .word g3DFieldSprite
_0215EBE4: .word gLogicThink
	arm_func_end FUN_ov132_0215eab8

	arm_func_start FUN_ov132_0215ebe8
FUN_ov132_0215ebe8: ; 0x0215EBE8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r8, r0
	mov r4, r2
	mov r7, #0
	mov r5, r1
	mov r0, r6
	mov r1, r7
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp]
	mov r2, #1
	cmp r0, #1
	moveq r7, #1
	ldr r0, [sp, #4]
	mov r1, r7
	cmp r0, #1
	ldr r0, [r8]
	movne r2, #0
	bl FUN_0203ba04
	mov r0, #1
	ldrsb r1, [r5, #0xb]
	strb r0, [r5, #0xa]
	cmp r4, #0
	add r0, r1, #1
	strb r0, [r5, #0xb]
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0215ebe8

	arm_func_start FUN_ov132_0215ec7c
FUN_ov132_0215ec7c: ; 0x0215EC7C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0xa8
	add r7, sp, #0x28
	mov r6, r0
	mov r8, #0
	mov r5, r1
	mov r4, #0x80
	mov r9, r2
	mov r0, r7
	mov r1, r8
	mov r2, r4
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	str r0, [r5, #4]
	ldrsb r2, [r5, #0xb]
	strb r1, [r5, #0xa]
	sub r0, r1, #3
	add r1, r2, #1
	strb r1, [r5, #0xb]
	ldr r1, [sp, #0x2c]
	cmp r1, r0
	bne _0215ED58
	bl _Z18GetOpponentTeamIdxv
	str r8, [sp]
	ldr r2, _0215EDA0 ; 0x02099EF0
	str r4, [sp, #4]
	mov r1, r0
	add r6, sp, #8
	ldr r0, [r2]
	mov r2, r6
	mov r3, #0x10
	bl _ZN9CUtilGame22collectTeamRosterUnitsEiPtiii
	mov r7, r0
	cmp r7, #0
	ble _0215ED88
	ldr r4, _0215EDA4 ; =gLogicThink
	mov r5, r8
_0215ED20:
	ldr r0, [sp, #0x28]
	cmp r0, #0
	mov r0, r8, lsl #1
	ldrne r2, [sp, #0x30]
	ldrh r1, [r6, r0]
	moveq r2, r5
	mov r0, r4
	bl FUN_0204af94
	add r0, r8, #1
	mov r0, r0, lsl #0x10
	cmp r7, r0, asr #16
	mov r8, r0, asr #0x10
	bgt _0215ED20
	b _0215ED88
_0215ED58:
	mov r0, r6
	bl FUN_ov16_0210c768
	ldr r1, [sp, #0x28]
	str r0, [sp, #0x2c]
	cmp r1, #0
	ldr r1, [sp, #0x2c]
	ldrne r8, [sp, #0x30]
	mov r1, r1, lsl #0x10
	ldr r0, _0215EDA4 ; =gLogicThink
	mov r2, r8
	mov r1, r1, lsr #0x10
	bl FUN_0204af94
_0215ED88:
	cmp r9, #0
	movne r0, #1
	strne r0, [r9]
	mov r0, #1
	add sp, sp, #0xa8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0215EDA0: .word gUtilGame
_0215EDA4: .word gLogicThink
	arm_func_end FUN_ov132_0215ec7c

	arm_func_start FUN_ov132_0215eda8
FUN_ov132_0215eda8: ; 0x0215EDA8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r6, r0
	mov r4, r2
	mov r7, #0
	mov r5, r1
	mov r0, r8
	mov r1, r7
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	str r0, [r5, #4]
	ldrsb r2, [r5, #0xb]
	strb r1, [r5, #0xa]
	mov r0, r6
	add r1, r2, #1
	strb r1, [r5, #0xb]
	ldr r1, [sp, #4]
	bl FUN_ov16_0210c768
	mov r1, r7
	str r0, [sp, #4]
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0215EE38
	ldr r1, [sp]
	cmp r1, #0
	mov r1, #0x4000
	beq _0215EE34
	bl _ZN4Unit13addFieldFlagsEt
	b _0215EE38
_0215EE34:
	bl _ZN4Unit16removeFieldFlagsEt
_0215EE38:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0215eda8

	arm_func_start FUN_ov132_0215ee50
FUN_ov132_0215ee50: ; 0x0215EE50
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r4, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r4, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r0, _0215EEC4 ; =gLogicThink
	bl FUN_0204af64
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215EEC4: .word gLogicThink
	arm_func_end FUN_ov132_0215ee50

	arm_func_start FUN_ov132_0215eec8
FUN_ov132_0215eec8: ; 0x0215EEC8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x84
	add r9, sp, #4
	mov r8, r0
	mov r7, r2
	mov r5, #0
	mov r4, r1
	mov r0, r9
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r4
	mov r2, r9
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r4, #4]
	mov r0, #1
	ldrsb r1, [r4, #0xb]
	strb r0, [r4, #0xa]
	add r0, r1, #1
	strb r0, [r4, #0xb]
	ldr r1, [sp, #4]
	ldr r0, _0215F018 ; =gLogicThink
	bl _ZN11CLogicThink14getCommandInfoEi
	movs r4, r0
	beq _0215F004
	ldrb r0, [r4, #0x13]
	tst r0, #6
	bne _0215EF44
	tst r0, #8
	beq _0215EFA8
_0215EF44:
	ldr r5, _0215F01C ; 0x02099EF0
	ldr r0, [r5]
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	beq _0215EF60
	ldr r0, [r5]
	b _0215EF80
_0215EF60:
	ldrb r0, [r4, #0x13]
	tst r0, #2
	movne r0, #1
	moveq r0, #0
	cmp r0, #1
	bne _0215EF88
	ldr r0, _0215F01C ; 0x02099EF0
	ldr r0, [r0]
_0215EF80:
	bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
	b _0215EF98
_0215EF88:
	ldr r0, _0215F01C ; 0x02099EF0
	mov r1, #1
	ldr r0, [r0]
	bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
_0215EF98:
	mov r6, r0
	ldrb r5, [r6, #0x2e]
	ldrb r0, [r6, #0x2f]
	b _0215EFAC
_0215EFA8:
	mov r0, r5
_0215EFAC:
	cmp r5, #1
	ldreq r5, [r4, #0x20]
	beq _0215F004
	cmp r0, #1
	ldrne r5, [r4, #0x1c]
	bne _0215F004
	ldrsb r0, [r6, #0x24]
	bl _Z7GetUniti
	bl _ZN4Unit9getUnitIdEv
	mov r4, r0
	ldrsb r0, [r6, #0x20]
	ldrsh r5, [r6, #0x26]
	bl _Z7GetUniti
	bl _ZN4Unit9getUnitIdEv
	ldrsh r3, [r6, #0x22]
	mov r1, r4
	mov r2, r5
	str r3, [sp]
	mov r3, r0
	mov r0, r8
	bl FUN_ov132_0215f020
	mov r5, r0
_0215F004:
	cmp r7, #0
	strne r5, [r7]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0215F018: .word gLogicThink
_0215F01C: .word gUtilGame
	arm_func_end FUN_ov132_0215eec8

	arm_func_start FUN_ov132_0215f020
FUN_ov132_0215f020: ; 0x0215F020
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	ldr r4, _0215F0A8 ; =gLogicThink
	mov r10, r1
	mov r0, r4
	mov r9, r2
	mov r8, r3
	ldr r7, [sp, #0x20]
	bl FUN_02071c18
	mov r6, r0
	cmp r6, #0
	mov r5, #0
	ble _0215F094
_0215F050:
	mov r0, r4
	and r1, r5, #0xff
	bl FUN_02071bd8
	ldrsh r1, [r0]
	ldrsh r3, [r0, #2]
	ldrsh r2, [r0, #4]
	cmp r10, r1
	ldrsh r1, [r0, #6]
	cmpeq r9, r3
	ldr r0, [r0, #8]
	cmpeq r8, r2
	bne _0215F088
	cmp r7, r1
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0215F088:
	add r5, r5, #1
	cmp r5, r6
	blt _0215F050
_0215F094:
	ldr r0, _0215F0A8 ; =gLogicThink
	mov r1, r7
	bl _ZN11CLogicThink14getCommandInfoEi
	ldr r0, [r0, #0x20]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0215F0A8: .word gLogicThink
	arm_func_end FUN_ov132_0215f020

	arm_func_start FUN_ov132_0215f0ac
FUN_ov132_0215f0ac: ; 0x0215F0AC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215F12C ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldr r0, [r0, #8]
	cmp r4, #0
	mov r0, r0, asr #0xc
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F12C: .word gUtilGame
	arm_func_end FUN_ov132_0215f0ac

	arm_func_start FUN_ov132_0215f130
FUN_ov132_0215f130: ; 0x0215F130
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215F1B0 ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldr r0, [r0, #0x18]
	cmp r4, #0
	mov r0, r0, asr #0xc
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F1B0: .word gUtilGame
	arm_func_end FUN_ov132_0215f130

	arm_func_start FUN_ov132_0215f1b4
FUN_ov132_0215f1b4: ; 0x0215F1B4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	ldr r1, _0215F248 ; 0x02099EF0
	add r2, r3, #1
	strb r2, [r5, #0xb]
	str r0, [r5, #4]
	ldr r0, [r1]
	mov r1, r6
	bl _ZN9CUtilGame18getEventPacketDataEi
	ldrb r0, [r0, #0x27]
	mov r0, r0, lsl #8
	orr r0, r0, #0x7f
	mov r0, r0, lsl #0x10
	mov r0, r0, lsr #0x10
	bl _Z16AngleToDirectiont
	add r0, r0, #1
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F248: .word gUtilGame
	arm_func_end FUN_ov132_0215f1b4

	arm_func_start FUN_ov132_0215f24c
FUN_ov132_0215f24c: ; 0x0215F24C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r5, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r5, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp]
	ldr r0, _0215F2C8 ; 0x02099EF0
	mov r1, r1, lsl #0x10
	ldr r0, [r0]
	mov r1, r1, lsr #0x10
	bl _ZN9CUtilGame18giveBallToUnitByNoEt
	cmp r4, #0
	strne r5, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215F2C8: .word gUtilGame
	arm_func_end FUN_ov132_0215f24c

	arm_func_start FUN_ov132_0215f2cc
FUN_ov132_0215f2cc: ; 0x0215F2CC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215F33C ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame17getSetPieceStateAEv
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215F33C: .word gUtilGame
	arm_func_end FUN_ov132_0215f2cc

	arm_func_start FUN_ov132_0215f340
FUN_ov132_0215f340: ; 0x0215F340
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215F3B0 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame17getSetPieceStateCEv
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215F3B0: .word gUtilGame
	arm_func_end FUN_ov132_0215f340

	arm_func_start FUN_ov132_0215f3b4
FUN_ov132_0215f3b4: ; 0x0215F3B4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215F424 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame17getSetPieceStateBEv
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215F424: .word gUtilGame
	arm_func_end FUN_ov132_0215f3b4

	arm_func_start FUN_ov132_0215f428
FUN_ov132_0215f428: ; 0x0215F428
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r6, r1
	mov r4, r2
	mov r0, r5
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215F498 ; =g3DFieldSprite
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	cmp r4, #0
	ldr r0, [r0, #0x20]
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215F498: .word g3DFieldSprite
	arm_func_end FUN_ov132_0215f428

	arm_func_start FUN_ov132_0215f49c
FUN_ov132_0215f49c: ; 0x0215F49C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r7, r0
	mov r4, r2
	mov r8, #0
	mov r5, r1
	mov r0, r6
	mov r1, r8
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	mov r7, #1
	ldr r6, _0215F530 ; =0x020A9C40
	add r1, r1, #1
	strb r1, [r5, #0xb]
	str r0, [r5, #4]
	mov r0, r6
	mov r1, r8
	strb r7, [r5, #0xa]
	bl FUN_020463c4
	ldr r0, _0215F534 ; =g3DFieldSprite
	ldr r1, [sp]
	ldr r0, [r0]
	bl _ZN14C3DFieldSprite15setDisplayFlagsEi
	mov r0, r6
	mov r1, r7
	bl FUN_020463c4
	cmp r4, #0
	strne r7, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F530: .word gRpgWorld
_0215F534: .word g3DFieldSprite
	arm_func_end FUN_ov132_0215f49c

	arm_func_start FUN_ov132_0215f538
FUN_ov132_0215f538: ; 0x0215F538
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r8, r0
	mov r6, r2
	mov r4, #0
	mov r7, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r7, #0xb]
	str r0, [r7, #4]
	strb r1, [r7, #0xa]
	add r0, r2, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	ldr r0, _0215F5B8 ; =0x020A9C40
	moveq r1, r4
	bl FUN_020463c4
	cmp r6, #0
	movne r0, #1
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F5B8: .word gRpgWorld
	arm_func_end FUN_ov132_0215f538

	arm_func_start FUN_ov132_0215f5bc
FUN_ov132_0215f5bc: ; 0x0215F5BC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r6, r1
	mov r5, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r4, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r4, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp]
	ldr r0, _0215F62C ; =gLogicThink
	bl FUN_020726c8
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0215F62C: .word gLogicThink
	arm_func_end FUN_ov132_0215f5bc

	arm_func_start FUN_ov132_0215f630
FUN_ov132_0215f630: ; 0x0215F630
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r8, r0
	mov r4, r2
	mov r5, #0
	mov r7, r1
	mov r0, r6
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r7, #0xb]
	str r0, [r7, #4]
	strb r1, [r7, #0xa]
	add r0, r2, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	ldr r0, _0215F6B4 ; 0x02099EF0
	moveq r1, r5
	ldr r0, [r0]
	bl _ZN9CUtilGame15setMatchFlag3B4Eh
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F6B4: .word gUtilGame
	arm_func_end FUN_ov132_0215f630

	arm_func_start FUN_ov132_0215f6b8
FUN_ov132_0215f6b8: ; 0x0215F6B8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r8, r0
	mov r4, r2
	mov r5, #0
	mov r7, r1
	mov r0, r6
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r7, #0xb]
	str r0, [r7, #4]
	strb r1, [r7, #0xa]
	add r0, r2, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	ldr r0, _0215F73C ; 0x02099EF0
	moveq r1, r5
	ldr r0, [r0]
	bl _ZN9CUtilGame15setMatchFlag3B6Eh
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F73C: .word gUtilGame
	arm_func_end FUN_ov132_0215f6b8

	arm_func_start FUN_ov132_0215f740
FUN_ov132_0215f740: ; 0x0215F740
	stmfd sp!, {r4, r5, r6, lr}
	sub sp, sp, #0x80
	mov r5, r2
	add r2, sp, #0
	mov r6, r1
	mov r4, #0
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r6, #0xb]
	mov r2, #1
	ldr r1, _0215F7B4 ; 0x02099EF0
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _0215F7A0
	ldr r1, [sp]
	cmp r1, #1
	ldreqsb r4, [r0]
	beq _0215F7A0
	cmp r1, #2
	ldreqsb r4, [r0, #1]
_0215F7A0:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, pc}
_0215F7B4: .word gUtilGame
	arm_func_end FUN_ov132_0215f740

	arm_func_start FUN_ov132_0215f7b8
FUN_ov132_0215f7b8: ; 0x0215F7B8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r8, r0
	mov r6, r2
	mov r5, #0
	mov r7, r1
	mov r0, r4
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r7, #0xb]
	str r0, [r7, #4]
	strb r1, [r7, #0xa]
	add r0, r2, #1
	strb r0, [r7, #0xb]
	ldr r1, [sp]
	ldr r0, _0215F838 ; =gLogicThink
	bl _ZN11CLogicThink17getTacticsCmdInfoEm
	cmp r6, #0
	beq _0215F82C
	cmp r0, #0
	ldrne r5, [r0, #0x10]
	str r5, [r6]
_0215F82C:
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0215F838: .word gLogicThink
	arm_func_end FUN_ov132_0215f7b8


	.section .init, 4
	arm_func_start FUN_ov132_021600e4
FUN_ov132_021600e4: ; 0x021600E4
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0216013C ; =0x021602C0
	str r0, [r4, #0x1c]
	ldr r0, _02160140 ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #0x18]
	ldr r0, _02160144 ; =0x0000EA3C
	str r1, [r4, #0x14]
	str r0, [r4, #0x10]
	add r0, r5, #0x4e0000
	str r0, [r4, #0xc]
	add r0, r1, #0x840000
	str r0, [r4, #8]
	mov r0, #0x1a
	str r0, [r4, #4]
	mov r0, #0x500
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_0216013C: .word gMatchPhysicsConsts
_02160140: .word 0x00009CCD
_02160144: .word 0x0000EA3C
	arm_func_end FUN_ov132_021600e4

	arm_func_start FUN_ov132_02160148
FUN_ov132_02160148: ; 0x02160148
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0216018C ; =0x021603D4
	str r0, [r4, #0x10]
	ldr r0, _02160190 ; =0x00009CCD
	bl FX_Sqrt
	str r0, [r4, #0xc]
	ldr r0, _02160194 ; =0x0000EA3C
	mov r1, #0x800
	stmib r4, {r0, r1}
	add r0, r5, #0x4e0000
	str r0, [r4, #0x14]
	add r0, r1, #0x840000
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_0216018C: .word gMatchThinkZeroBuf
_02160190: .word 0x00009CCD
_02160194: .word 0x0000EA3C
	arm_func_end FUN_ov132_02160148

	arm_func_start FUN_ov132_02160198
FUN_ov132_02160198: ; 0x02160198
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _021601E0 ; =0x02160428
	str r0, [r4, #0x14]
	ldr r0, _021601E4 ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #0x10]
	ldr r0, _021601E8 ; =0x0000EA3C
	str r1, [r4, #0xc]
	str r0, [r4, #8]
	add r0, r5, #0x4e0000
	str r0, [r4, #4]
	add r0, r1, #0x840000
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_021601E0: .word ov132_02160428
_021601E4: .word 0x00009CCD
_021601E8: .word 0x0000EA3C
	arm_func_end FUN_ov132_02160198

	arm_func_start FUN_ov132_021601ec
FUN_ov132_021601ec: ; 0x021601EC
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _02160230 ; =0x02160478
	str r0, [r4, #0x10]
	ldr r0, _02160234 ; =0x00009CCD
	bl FX_Sqrt
	str r0, [r4, #0xc]
	ldr r0, _02160238 ; =0x0000EA3C
	mov r1, #0x800
	stmib r4, {r0, r1}
	add r0, r5, #0x4e0000
	str r0, [r4]
	add r0, r1, #0x840000
	str r0, [r4, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_02160230: .word ov132_02160478
_02160234: .word 0x00009CCD
_02160238: .word 0x0000EA3C
	arm_func_end FUN_ov132_021601ec

	arm_func_start FUN_ov132_0216023c
FUN_ov132_0216023c: ; 0x0216023C
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _02160280 ; =0x02160490
	str r0, [r4, #0x10]
	ldr r0, _02160284 ; =0x00009CCD
	bl FX_Sqrt
	str r0, [r4, #0xc]
	ldr r0, _02160288 ; =0x0000EA3C
	mov r1, #0x800
	stmib r4, {r0, r1}
	add r0, r5, #0x4e0000
	str r0, [r4]
	add r0, r1, #0x840000
	str r0, [r4, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_02160280: .word ov132_02160490
_02160284: .word 0x00009CCD
_02160288: .word 0x0000EA3C
	arm_func_end FUN_ov132_0216023c

	.section .sinit, 4
ov132_0216028C:
	.word FUN_ov132_021600e4
	.word FUN_ov132_02160148
	.word FUN_ov132_02160198
	.word FUN_ov132_021601ec
	.word FUN_ov132_0216023c

	.data
	.global ov132_02160304
ov132_02160304:
	.byte 0x4C, 0x4F, 0x47, 0x49, 0x43, 0x5F, 0x4D, 0x4F, 0x56, 0x45, 0x5F, 0x53
	.byte 0x54, 0x45, 0x50, 0x00
	.global ov132_02160314
ov132_02160314:
	.byte 0x4C, 0x4F, 0x47, 0x49, 0x43, 0x5F, 0x42, 0x41, 0x4C, 0x4C, 0x5F, 0x53
	.byte 0x54, 0x45, 0x50, 0x00
	.global ov132_02160324
ov132_02160324:
	.byte 0x4C, 0x4F, 0x47, 0x49, 0x43, 0x5F, 0x4D, 0x4F, 0x56, 0x45, 0x5F, 0x41
	.byte 0x44, 0x44, 0x5F, 0x53, 0x54, 0x45, 0x50, 0x00
	.global gExecReplayConfigKey
gExecReplayConfigKey:
	.byte 0x45, 0x58, 0x45, 0x43, 0x5F, 0x52, 0x45, 0x50
	.byte 0x4C, 0x41, 0x59, 0x00
	.global gShootChainStrA
gShootChainStrA:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x42, 0x5F, 0x41, 0x52, 0x45
	.byte 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F, 0x4D, 0x41, 0x58, 0x00
	.global gShootChainStrB
gShootChainStrB:
	.byte 0x4D, 0x41, 0x54, 0x43
	.byte 0x48, 0x5F, 0x53, 0x42, 0x5F, 0x41, 0x52, 0x45, 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F
	.byte 0x4D, 0x49, 0x4E, 0x00
	.global gShootChainStrC
gShootChainStrC:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x42, 0x5F, 0x41, 0x52, 0x45
	.byte 0x41, 0x5F, 0x48, 0x4F, 0x53, 0x45, 0x49, 0x5F, 0x50, 0x45, 0x52, 0x00
	.global gShootChainStrD
gShootChainStrD:
	.byte 0x4D, 0x41, 0x54, 0x43
	.byte 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x41, 0x52, 0x45, 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F
	.byte 0x4D, 0x41, 0x58, 0x00
	.global gShootChainStrE
gShootChainStrE:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x41, 0x52, 0x45
	.byte 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F, 0x4D, 0x49, 0x4E, 0x00
	.global gShootChainStrF
gShootChainStrF:
	.byte 0x4D, 0x41, 0x54, 0x43
	.byte 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x41, 0x52, 0x45, 0x41, 0x5F, 0x48, 0x4F, 0x53, 0x45, 0x49, 0x5F
	.byte 0x50, 0x45, 0x52, 0x00
	.global gMatchThinkZeroBuf
gMatchThinkZeroBuf:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gMatchScHoseiPerStrA
gMatchScHoseiPerStrA:
	.byte 0x4D, 0x41, 0x54, 0x43
	.byte 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x48, 0x4F, 0x53, 0x45, 0x49, 0x5F, 0x50, 0x45, 0x52, 0x00, 0x00
	.global gMatchScHoseiPerStrB
gMatchScHoseiPerStrB:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x48, 0x4F, 0x53, 0x45, 0x49, 0x5F, 0x50
	.byte 0x45, 0x52, 0x00, 0x00
	.global gMatchScHoseiPerStrC
gMatchScHoseiPerStrC:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x48, 0x4F, 0x53
	.byte 0x45, 0x49, 0x5F, 0x50, 0x45, 0x52, 0x00, 0x00
	.global ov132_02160428
ov132_02160428:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov132_02160448
ov132_02160448:
	.word FUN_ov132_021589bc
	.word FUN_ov132_021589c0
	.word FUN_ov132_021589dc
	.word FUN_ov132_02158bac
	.word FUN_ov132_02158e50
	.word FUN_ov132_021590cc
	.word FUN_ov132_02159278
	.word FUN_ov132_0215916c
	.word FUN_ov132_02159264
	.word FUN_ov132_02159144
	.word FUN_ov132_02159158
	.word FUN_ov132_021594bc
	.global ov132_02160478
ov132_02160478:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov132_02160490
ov132_02160490:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
