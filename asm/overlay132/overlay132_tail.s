
	.include "/macros/function.inc"
	.include "/include/overlay132.inc"

.public gMatchPhysicsConsts
.public _ZN9CUtilGameD1Ev
.public _ZN9CUtilGameD0Ev
.public _ZN9CUtilGame21doesBallPathCrossUnitEP4Unit
.public _ZN9CUtilGame21assignPassInterceptorEii
.public _ZN9CUtilGame25clearFinalWaypointIndicesEv
.public _ZN9CUtilGame22invalidateOffsideLinesEv
.public _ZN9CUtilGame22clearAllUnitFieldFlagsEv
.public _ZN9CUtilGame18isShootActionStateEi
.public _ZN9CUtilGame20getUnitMoveTargetPosEP4UnitP8FieldPos
.public _ZN9CUtilGame27applyUnitStunAndReleaseBallEtti
.public _ZN9CUtilGame18setUnitFreezeTimerEP4Uniti
.public _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
.public _ZN9CUtilGame24assignBallInterceptThinkEP4UnitP9BallState
.public _ZN9CUtilGame22finishUnitActionMotionEP4Unit
.public _ZN9CUtilGame14getAngleToBallEll
.public _ZN9CUtilGame18faceUnitTowardBallEP4Unit
.public _ZN9CUtilGame26faceUnitTowardOpponentGoalEP4Unit
.public _ZN9CUtilGame24updateUnitMovementMotionEP4Unit
.public _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
.public _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
.public _ZN9CUtilGame22updateThrowInUnitThinkEP4Unit
.public _ZN9CUtilGame26updateKickoffIdleUnitThinkEP4Unit
.public _ZN9CUtilGame21applyShootStunToUnitsEP4Uniti
.public _ZN9CUtilGame22triggerActionFlagUnitsEtmP4Unit
.public _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
.public _ZN9CUtilGame18isSetPieceBallZoneEi
.public _ZN9CUtilGame19getTeamOffsideLineYEilih
.public _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlih
.public _ZN9CUtilGame16getGoalNetDepthYEil
.public _ZN9CUtilGame12getGoalLineYEil
.public _ZN9CUtilGame24getUnitDistanceRankToPosEP4Unitllm
.public _ZN9CUtilGame25comparePassCandidateScoreEiPKvS1_P8FieldPos
.public _ZN9CUtilGame21getForwardPosFromBallEP4UnitlP8FieldPos
.public _ZN9CUtilGame27getRandomForwardPosFromBallEP4UnitlP8FieldPos
.public _ZN9CUtilGame24findThroughPassTargetPosEP4UnitP8FieldPosS3_Pi
.public _ZN9CUtilGame19findFreeTeammatePosEP4UnitP8FieldPosPim
.public _ZN9CUtilGame25findBestClearDirectionPosEP4UnitP8FieldPosil
.public _ZN9CUtilGame19lerpFieldPosPercentEP8FieldPosS1_S1_i
.public _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
.public _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
.public _ZN9CUtilGame15isInPenaltyAreaEiPK8FieldPos
.public _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
.public _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
.public _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
.public _ZN9CUtilGame11setUnitStunEP4Unittibi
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
	.public _ZN9CUtilGame18doesSegmentHitUnitEPK12FieldSegmentP4Uniti
	.public _ZN9CUtilGame19applyShootCurveSpinEP9BallStatel
	.public _ZN9CUtilGame19notifyBallKickEventEi
	.public _ZN9CUtilGame10recordGoalEi
	.public _ZN9CUtilGame19onMatchClockStartedEv
	.public _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti
	.public _ZN9CUtilGame19resetAwayEventQueueEv
	.public _ZN9CUtilGame19resetHomeEventQueueEv
	.public _ZN9CUtilGame19resetMatchTimeScaleEv
	.public _ZN9CUtilGame19setMatchClockFrozenEh
	.public _ZN9CUtilGame20canUseCommandInMatchEi
	.public _ZN9CUtilGame20evalDefenseLineDepthEP4UnitP8FieldPos
	.public _ZN9CUtilGame20findAntiShootBlockerEP4Unit
	.public _ZN9CUtilGame20resetAllMatchTargetsEi
	.public _ZN9CUtilGame21configureCameraTargetEiill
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
	.public _ZN9CUtilGame23findNearestUnitMatchingEllmiiP4UnitPl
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
	.public _ZN9CUtilGame18doesSegmentHitRectEPK12FieldSegmentPK9FieldRect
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
	.public _ZN9CUtilGame20findOpenPassPositionEP4UnitP8FieldPosm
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
	.public _ZN18CSceneScriptThread23scriptCondBallZoneCheckEP12SScriptEventPl
	.public _ZN18CSceneScriptThread23scriptCondEncountResultEP12SScriptEventPl
	.public _Z23ScriptCondOppScoreCheckP18CSceneScriptThreadP12SScriptEvent
	.public _Z28ScriptSetTeamFeverPermissionP18CSceneScriptThreadP12SScriptEvent
	.public _Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread24scriptCondEncountCmdTypeEP12SScriptEventPl
	.public _ZN18CSceneScriptThread24scriptCondEncountCmdUsedEP12SScriptEventPl
	.public _Z24ScriptCondMatchHalfCheckP18CSceneScriptThreadP12SScriptEvent
	.public _Z24ScriptCondScoreDiffCheckP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread24scriptCondTacticsActiveAEP12SScriptEventPl
	.public _ZN18CSceneScriptThread24scriptCondTacticsActiveBEP12SScriptEventPl
	.public _Z24ScriptCondTeamFeverCheckP18CSceneScriptThreadP12SScriptEvent
	.public _Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread24scriptCondUserScoreCheckEP12SScriptEventPl
	.public _ZN18CSceneScriptThread25scriptCondEncountUnitSideEP12SScriptEventPl
	.public _Z25ScriptCondMatchTimerCheckP18CSceneScriptThreadP12SScriptEvent
	.public _Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread26scriptCondEncountTypeMatchEP12SScriptEventPl
	.public _Z26ScriptCondShootBattleStateP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread26scriptCondTeamControlCheckEP12SScriptEventPl
	.public _Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread26scriptCondUnitStaminaCheckEP12SScriptEventPl
	.public _ZN18CSceneScriptThread27scriptCondEncountWinnerSideEP12SScriptEventPl
	.public _ZN12CBallPhysics13getStepLengthEP9BallState
	.public _ZN12CBallPhysics17rewindFlightTimerEP9BallState
	.public _ZN12CBallPhysics18advanceFlightTimerEP9BallState
	.public _ZN12CBallPhysics20advanceBallRollAngleEP9BallState
	.public _ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState
	.public _ZN12CBallPhysics22setBallPositionAndPrevEP9BallStatelll
	.public _ZN12CBallPhysics22updateBallGroundBounceEP9BallState
	.public _ZN13STacticsState10getTeamIdxEv
	.public _ZN13STacticsState12setDurationAEi
	.public _ZN13STacticsState12setDurationBEi
	.public _ZN13STacticsState13isPhaseActiveEi
	.public _ZN21CMatchCollisionHelper12dtorCompleteEv
	.public _ZN21CMatchCollisionHelper12dtorDeletingEv
	.public _ZN21CMatchCollisionHelper16resetBounceFlagsEP9BallState
	.public _ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState
	.public _ZN21CMatchCollisionHelper18setCollisionParamsEmm
	.public _ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState
	.public _ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState
	.public _ZN21CMatchCollisionHelperC1Ev
	.public _ZN9CUtilGame15isTacticsActiveEv
	.public _ZN9CUtilGame16clearTeamTacticsEii
	.public _ZN9CUtilGame16startTeamTacticsEiii
	.public _ZN9CUtilGame17allocTacticsStateEv
	.public _ZN9CUtilGame18getTeamTacticsSlotEi
	.public _ZN9CUtilGame18setTeamTacticsSlotEia
	.public _ZN9CUtilGame19canTeamStartTacticsEii
	.public _ZN9CUtilGame19finishActiveTacticsEv
	.public _ZN13STacticsState18getActiveTacticsIdEv
	.public _ZN9CUtilGame19hasTeamTpForTacticsEii
	.public _ZN9CUtilGame19setBallTrailVisibleEi
	.public _ZN9CUtilGame20isTeamTacticsFlagSetEii
	.public _ZN9CUtilGame20selectCpuTeamTacticsEi
	.public _ZN9CUtilGame21getActiveTacticsStateEv
	.public _ZN9CUtilGame21getTeamTacticsContextEi
	.public _ZN9CUtilGame21rollTacticsTargetTeamEi
	.public _ZN9CUtilGame21tryActivateCpuTacticsEii
	.public _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
	.public _ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit
	.public _ZN9CUtilGame22isTacticsBlockedByZoneEv
	.public _ZN9CUtilGame22tickActiveTacticsStateEv
	.public _ZN9CUtilGame22tryActivateUserTacticsEii
	.public _ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState
	.public _ZN9CUtilGame23clearTeamTacticsCmdListEiii
	.public _ZN9CUtilGame23countTeamUnitsAvailableEi
	.public _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i
	.public _ZN9CUtilGame23findNearestActiveKeeperEi
	.public _ZN9CUtilGame23getActiveTacticsElapsedEv
	.public _ZN9CUtilGame23updateActiveTacticsStepEv
	.public _ZN9CUtilGame24clearAllUnitTacticsFlagsEv
	.public _ZN9CUtilGame24focusCameraOnTacticsTeamEi
	.public _ZN9CUtilGame24isUnitEligibleForTacticsEii
	.public _ZN9CUtilGame24selectDefaultTeamTacticsEi
	.public _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos
	.public _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos
	.public _ZN9CUtilGame25freezeTeamUnitsForTacticsEii
	.public _ZN9CUtilGame25rebuildTeamTacticsCmdListEi
	.public _ZN9CUtilGame25refreshTeamTacticsCmdListEi
	.public _ZN9CUtilGame26applyUnitTacticsStartFlagsEi
	.public _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i
	.public _ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi
	.public _ZN9CUtilGame27isTacticsCmdValidForContextEii
	.public _ZN18CSceneScriptThread19scriptCmdCameraPanAEP12SScriptEventPl
	.public _ZN18CSceneScriptThread19scriptCmdCameraPanBEP12SScriptEventPl
	.public _ZN18CSceneScriptThread19scriptCmdCameraPanCEP12SScriptEventPl
	.public _ZN18CSceneScriptThread19scriptCmdCameraPanDEP12SScriptEventPl
	.public _ZN18CSceneScriptThread19scriptCmdCameraPanEEP12SScriptEventPl
	.public _Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent
	.public _Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread20scriptCmdCameraResetEP12SScriptEventPl
	.public _ZN18CSceneScriptThread20scriptCmdCameraShakeEP12SScriptEventPl
	.public _ZN18CSceneScriptThread20scriptCmdCameraZoomAEP12SScriptEventPl
	.public _ZN18CSceneScriptThread20scriptCmdCameraZoomBEP12SScriptEventPl
	.public _Z20ScriptCmdSetUnitDirAP18CSceneScriptThreadP12SScriptEvent
	.public _Z20ScriptCmdSetUnitDirBP18CSceneScriptThreadP12SScriptEvent
	.public _Z20ScriptCmdSetUnitPosAP18CSceneScriptThreadP12SScriptEvent
	.public _Z20ScriptCmdSetUnitPosBP18CSceneScriptThreadP12SScriptEvent
	.public _Z21ScriptCondUnitOnPitchP18CSceneScriptThreadP12SScriptEvent
	.public _Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent
	.public _Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent
	.public _Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent
	.public _Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent
	.public _Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread22scriptCmdCameraTargetAEP12SScriptEventPl
	.public _Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread22scriptCmdCameraTargetCEP12SScriptEventPl
	.public _ZN18CSceneScriptThread22scriptCmdCameraTargetDEP12SScriptEventPl
	.public _Z22ScriptCmdSetUnitMotionP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread22scriptCondShootResultAEP12SScriptEventPl
	.public _ZN18CSceneScriptThread22scriptCondShootResultBEP12SScriptEventPl
	.public _Z23ScriptCmdCameraWaitDoneP18CSceneScriptThreadP12SScriptEvent
	.public _Z23ScriptCmdCheckUnitByArgP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread23scriptCmdGiveBallToUnitEP12SScriptEventPl
	.public _ZN18CSceneScriptThread23scriptCmdSetMatchSlowMoEP12SScriptEventPl
	.public _ZN18CSceneScriptThread23scriptCondMatchRuleFlagEP12SScriptEventPl
	.public _Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread24scriptCmdSetMatchFlag3B4EP12SScriptEventPl
	.public _ZN18CSceneScriptThread24scriptCmdSetMatchFlag3B6EP12SScriptEventPl
	.public _ZN18CSceneScriptThread24scriptCondMatchPlayStateEP12SScriptEventPl
	.public _ZN18CSceneScriptThread24scriptCondSetPieceStateAEP12SScriptEventPl
	.public _ZN18CSceneScriptThread24scriptCondSetPieceStateBEP12SScriptEventPl
	.public _ZN18CSceneScriptThread24scriptCondSetPieceStateCEP12SScriptEventPl
	.public _Z24ScriptCondTacticsCmdInfoP18CSceneScriptThreadP12SScriptEvent
	.public _Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent
	.public _Z25CheckUnitHasCommandOfTypeP4Uniti
	.public _Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent
	.public _Z25ScriptCmdSetCameraOffsetAP18CSceneScriptThreadP12SScriptEvent
	.public _Z25ScriptCmdSetCameraOffsetBP18CSceneScriptThreadP12SScriptEvent
	.public _Z25ScriptCmdSetUnitFacingDirP18CSceneScriptThreadP12SScriptEvent
	.public _Z25ScriptCmdSetUnitPitchSideP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread25scriptCondBallOwnerUnitNoEP12SScriptEventPl
	.public _Z25ScriptCondLastCommandInfoP18CSceneScriptThreadP12SScriptEvent
	.public _Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread26scriptCmdCheckEncountEventEP12SScriptEventPl
	.public _ZN18CSceneScriptThread26scriptCmdClearFieldEffectsEP12SScriptEventPl
	.public _Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent
	.public _Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent
	.public _Z26ScriptCmdSetUnitScriptFlagP18CSceneScriptThreadP12SScriptEvent
	.public _Z26ScriptCondEventPacketFlagAP18CSceneScriptThreadP12SScriptEvent
	.public _Z26ScriptCondEventPacketFlagBP18CSceneScriptThreadP12SScriptEvent
	.public _Z26ScriptCondEventPacketFlagCP18CSceneScriptThreadP12SScriptEvent
	.public _Z26ScriptCondEventPacketFlagDP18CSceneScriptThreadP12SScriptEvent
	.public _Z26ScriptCondEventPacketFlagEP18CSceneScriptThreadP12SScriptEvent
	.public _Z27ScriptCmdCheckTeamFormationP18CSceneScriptThreadP12SScriptEvent
	.public _Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread27scriptCmdSetFieldSpriteFlagEP12SScriptEventPl
	.public _ZN18CSceneScriptThread27scriptCmdSetTacticsUiHiddenEP12SScriptEventPl
	.public _Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent
	.public _Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent
	.public _Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent
	.public _Z27ScriptCmdTriggerDirectionFxP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread27scriptCondActiveTacticsTeamEP12SScriptEventPl
	.public _Z27ScriptCondEventPacketParamAP18CSceneScriptThreadP12SScriptEvent
	.public _Z27ScriptCondEventPacketParamBP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread27scriptCondShootRecordActiveEP12SScriptEventPl
	.public _ZN18CSceneScriptThread28scriptCmdCheckBallHolderTeamEP12SScriptEventPl
	.public _Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent
	.public _Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent
	.public _Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent
	.public _ZN18CSceneScriptThread29scriptCmdSetFieldDisplayFlagsEP12SScriptEventPl
	.public _Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent

	.text
.public _ZN9CUtilGame14isEventPlayingEv
.public _ZN9CUtilGame15stepEventReplayEv
.public _ZN9CUtilGame16calcUnitMoveStepEP4Unit
.public _ZN9CUtilGame16updateFieldUnitsEii
.public _ZN9CUtilGame20getCurrentReplayBallEi
.public _ZN9CUtilGame19hasElementAdvantageEii
.public _ZN9CUtilGame19setCommandPauseFlagEii
.public _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
.public _ZN9CUtilGame20getUnitFieldPosByIdxEii
.public _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
.public _ZN9CUtilGame22countTeamUnitsInRadiusEllliP4Unitm
.public _ZN9CUtilGame26getCurrentMatchStatePacketEv
.public _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti
.public _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitiiihS1_i
.public _ZN9CUtilGame24shouldClearUnderPressureEP4Unit
.public _ZN9CUtilGame23isNearAttackingGoalLineElli
.public gExecReplayConfigKey
.public _ZN9CUtilGame14setBallZoneIdxEi
.public _ZN9CUtilGame14getBallZoneIdxEv
.public _ZN9CUtilGame15getPkGoalkeeperEi
.public _ZN9CUtilGame15setMatchFlag3B4Eh
.public _ZN9CUtilGame15setMatchFlag3B6Eh
.public _ZN9CUtilGame20setPossessionTeamIdxEi
.public _ZN9CUtilGame16getFieldAreaRectEi
.public _ZN9CUtilGame16getTeamPitchSideEi
.public _ZN9CUtilGame22isPenaltyShootoutPhaseEv
.public _ZN9CUtilGame16stopUnitMovementEP4Unit
.public _ZN9CUtilGame17getMatchCalcParamEi
.public _ZN9CUtilGame17getSetPieceStateAEv
.public _ZN9CUtilGame17getSetPieceStateBEv
.public _ZN9CUtilGame17getSetPieceStateCEv
.public _ZN9CUtilGame17isBallZonePkShootEi
.public _ZN9CUtilGame17isMiniMatchActiveEv
.public _ZN9CUtilGame17isTeamFeverActiveEi
.public _ZN9CUtilGame17setMatchEventModeEi
.public _ZN9CUtilGame17setMatchPlayStateEi
.public _ZN9CUtilGame17setSetPieceStateAEi
.public _ZN9CUtilGame17setSetPieceStateBEi
.public _ZN9CUtilGame17updatePkTurnStateEv
.public _ZN9CUtilGame18getTeamOnPitchSideEi
.public _ZN9CUtilGame18isAwayClearAllowedEv
.public _ZN9CUtilGame19allocNextGoalRecordEi
.public _ZN9CUtilGame17getMostRecentGoalEv
.public _ZN9CUtilGame20getUnitDefensePosPtrEi
.public _ZN9CUtilGame20getUnitOffensePosPtrEi
.public _ZN9CUtilGame21getUnitTeamBasePosPtrEP4Unit
.public _ZN9CUtilGame17getMatchPlayStateEv
.public _ZN9CUtilGame15resetFeverStateEi
.public _ZN9CUtilGame23resetSetPieceTimerStateEv
.public _ZN9CUtilGame24isTeamFeverTimerPositiveEi
.public _ZN9CUtilGame15resetShootMeterEv
.public _ZN9CUtilGame22setTeamFeverPermissionEih
.public _ZN9CUtilGame16isShootMeterFullEv
.public _ZN9CUtilGame16onShootGoalEventEP4Unit
.public _ZN9CUtilGame18isPastFarShootLineEil
.public _ZN9CUtilGame17addTeamMatchFlagsEit
.public _ZN9CUtilGame17advanceShootMeterEi
.public _ZN9CUtilGame17isMatchHudVisibleEv
.public _ZN9CUtilGame19setCameraFollowModeEi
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
.public _ZN9CUtilGame22countTeamUnitsAheadOfYEiilmi
.public _ZN9CUtilGame21getTeamShootLineNearYEi
.public _ZN9CUtilGame10hasTeamWonEii
.public _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo
.public _ZN9CUtilGame22setTeamShootChainStateEii
.public _ZN9CUtilGame16scriptToFieldPosEP8FieldPosiii
.public _ZN9CUtilGame17rollCpuMoveChanceEP4Unit
.public _ZN9CUtilGame17saveMatchSnapshotEv
.public _ZN9CUtilGame20restoreMatchSnapshotEv
.public _ZN9CUtilGame18rollCpuShootChanceEP4Unit
.public _ZN9CUtilGame17rollCpuPassChanceEP4Unit
.public _ZN9CUtilGame18rollCpuSkillChanceEP4Unit
.public _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
.public _ZN9CUtilGame16fieldToScriptPosEP14ScriptFieldPoslli
.public _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l
.public _ZN9CUtilGame24orientTacticsCoordinatesEPlS0_i
.public _ZN9CUtilGame17configureShotZoneEP4Unitlllli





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
_021601E0: .word gScriptEventZeroBufA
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
_02160230: .word gScriptEventZeroBufB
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
_02160280: .word gScriptEventZeroBufC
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
	.global gMoveStepConfigKey
gMoveStepConfigKey:
	.byte 0x4C, 0x4F, 0x47, 0x49, 0x43, 0x5F, 0x4D, 0x4F, 0x56, 0x45, 0x5F, 0x53
	.byte 0x54, 0x45, 0x50, 0x00
	.global gBallStepConfigKey
gBallStepConfigKey:
	.byte 0x4C, 0x4F, 0x47, 0x49, 0x43, 0x5F, 0x42, 0x41, 0x4C, 0x4C, 0x5F, 0x53
	.byte 0x54, 0x45, 0x50, 0x00
	.global gMoveStepBonusConfigKey
gMoveStepBonusConfigKey:
	.byte 0x4C, 0x4F, 0x47, 0x49, 0x43, 0x5F, 0x4D, 0x4F, 0x56, 0x45, 0x5F, 0x41
	.byte 0x44, 0x44, 0x5F, 0x53, 0x54, 0x45, 0x50, 0x00
	.global gExecReplayConfigKey
gExecReplayConfigKey:
	.byte 0x45, 0x58, 0x45, 0x43, 0x5F, 0x52, 0x45, 0x50
	.byte 0x4C, 0x41, 0x59, 0x00
	.global gShotBlockZoneMaxAngleKey
gShotBlockZoneMaxAngleKey:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x42, 0x5F, 0x41, 0x52, 0x45
	.byte 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F, 0x4D, 0x41, 0x58, 0x00
	.global gShotBlockZoneMinAngleKey
gShotBlockZoneMinAngleKey:
	.byte 0x4D, 0x41, 0x54, 0x43
	.byte 0x48, 0x5F, 0x53, 0x42, 0x5F, 0x41, 0x52, 0x45, 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F
	.byte 0x4D, 0x49, 0x4E, 0x00
	.global gShotBlockZoneBonusPercentKey
gShotBlockZoneBonusPercentKey:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x42, 0x5F, 0x41, 0x52, 0x45
	.byte 0x41, 0x5F, 0x48, 0x4F, 0x53, 0x45, 0x49, 0x5F, 0x50, 0x45, 0x52, 0x00
	.global gShotChainZoneMaxAngleKey
gShotChainZoneMaxAngleKey:
	.byte 0x4D, 0x41, 0x54, 0x43
	.byte 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x41, 0x52, 0x45, 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F
	.byte 0x4D, 0x41, 0x58, 0x00
	.global gShotChainZoneMinAngleKey
gShotChainZoneMinAngleKey:
	.byte 0x4D, 0x41, 0x54, 0x43, 0x48, 0x5F, 0x53, 0x43, 0x5F, 0x41, 0x52, 0x45
	.byte 0x41, 0x5F, 0x41, 0x4E, 0x47, 0x4C, 0x45, 0x5F, 0x4D, 0x49, 0x4E, 0x00
	.global gShotChainZoneBonusPercentKey
gShotChainZoneBonusPercentKey:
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
	.global gScriptEventZeroBufA
gScriptEventZeroBufA:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gMatchCollisionHelperVtbl
gMatchCollisionHelperVtbl:
	.word _ZN21CMatchCollisionHelper12dtorCompleteEv
	.word _ZN21CMatchCollisionHelper12dtorDeletingEv
	.word _ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState
	.word _ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState
	.word _ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState
	.word _ZN21CMatchCollisionHelper16resetBounceFlagsEP9BallState
	.word _ZN12CBallPhysics22updateBallGroundBounceEP9BallState
	.word _ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState
	.word _ZN12CBallPhysics20advanceBallRollAngleEP9BallState
	.word _ZN12CBallPhysics18advanceFlightTimerEP9BallState
	.word _ZN12CBallPhysics17rewindFlightTimerEP9BallState
	.word _ZN12CBallPhysics22setBallPositionAndPrevEP9BallStatelll
	.global gScriptEventZeroBufB
gScriptEventZeroBufB:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gScriptEventZeroBufC
gScriptEventZeroBufC:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
