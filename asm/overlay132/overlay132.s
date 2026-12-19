
	.include "/macros/function.inc"
	.include "/include/overlay132.inc"

.public _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
.public FUN_ov132_02142c0c
.public FUN_ov132_02142dd0
.public FUN_ov132_02143088
.public _ZN9CUtilGame21resetMatchActionTimerEv
.public _ZN9CUtilGame18getTeamOnPitchSideEi
.public FUN_ov132_021440ac
.public FUN_ov132_021441d4
.public _ZN9CUtilGame20getPossessionTeamIdxEv
.public _ZN9CUtilGame20getUnitDefensePosPtrEi
.public FUN_ov132_021448c8
.public _ZN9CUtilGame19getActiveUnitRadiusEP4Unit
.public _ZN9CUtilGame16getFieldAreaRectEi
.public _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
.public _ZN9CUtilGame23resetSetPieceTimerStateEv
.public _ZN9CUtilGame19isTeamKeeperEnabledEi
.public FUN_ov132_02146c30
.public FUN_ov132_02147208
.public FUN_ov132_021475e8
.public _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
.public FUN_ov132_0214c74c
.public FUN_ov132_0214cbac
.public FUN_ov132_0214d0b8
.public FUN_ov132_0214d5f4
.public FUN_ov132_0214ecd4
.public _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
.public _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii
.public FUN_ov132_0215215c
.public FUN_ov132_02152208
.public FUN_ov132_021525e4
.public FUN_ov132_021529bc
.public FUN_ov132_02153264
.public FUN_ov132_02153744
.public FUN_ov132_02153c10
.public FUN_ov132_0215400c
.public FUN_ov132_02154494
.public FUN_ov132_02154930
.public FUN_ov132_02154dd4
.public FUN_ov132_021551c8
.public FUN_ov132_021555d8
.public FUN_ov132_02155884
.public FUN_ov132_02155ae8
.public FUN_ov132_02155ef8
.public FUN_ov132_02156234
.public FUN_ov132_021564b4
.public FUN_ov132_02156f64
.public FUN_ov132_02157c2c
.public FUN_ov132_021589a4
.public _ZN9CUtilGame10setPkPhaseEi
.public _ZN9CUtilGame14getBallZoneIdxEv
.public _ZN9CUtilGame14isEventPlayingEv
.public _ZN9CUtilGame15getPkGoalkeeperEi
.public _ZN9CUtilGame16getTeamPitchSideEi
.public _ZN9CUtilGame16isCutsceneActiveEv
.public _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
.public _ZN9CUtilGame16stopUnitMovementEP4Unit
.public _ZN9CUtilGame16updateFieldUnitsEii
.public _ZN9CUtilGame17applyUnitTurnCostEP4Unitil
.public _ZN9CUtilGame17calcUnitAccelStepEl
.public _ZN9CUtilGame17isTeamFeverActiveEi
.public _ZN9CUtilGame17resetMatchRecordsEv
.public _ZN9CUtilGame17setMatchEventModeEi
.public _ZN9CUtilGame17setMatchPlayStateEh
.public _ZN9CUtilGame18getEventPacketDataEi
.public _ZN9CUtilGame18getTeamTacticsModeEi
.public _ZN9CUtilGame19setCommandPauseFlagEii
.public _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
.public _ZN9CUtilGame21updateUnitStrideSpeedEP4Unit
.public _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo
.public _ZN9CUtilGame22getTeamShootChainStateEi
.public _ZN9CUtilGame24calcAcceleratedUnitSpeedEP4Unit
.public _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
.public gMatchPhysicsConsts
.public ov132_021602E8
.public ov132_021602F0
	.text
	arm_func_start _ZN9CUtilGameC1Ev
_ZN9CUtilGameC1Ev: ; 0x0213ACC0
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r0
	ldr r2, _0213ADE8 ; =0x021602E8
	ldr r0, _0213ADEC ; =gConfig
	ldr r1, _0213ADF0 ; =0x021602F0
	str r2, [r5]
	bl _ZN7CConfig8getParamEPKc
	mov r1, #0x1e
	mov r3, #0
	mul r12, r0, r1
	ldr r1, _0213ADF4 ; =0x92492493
	ldr r4, _0213ADF8 ; =gAllocator
	smull r0, r6, r1, r12
	add r2, r5, #0x300
	add r6, r12, r6
	mov r0, r12, lsr #0x1f
	add r6, r0, r6, asr #2
	mov r0, r4
	str r3, [r5, #0x1c8]
	mov r1, #0x400
	str r12, [r5, #4]
	str r6, [r5, #8]
	str r3, [r5, #0x194]
	str r3, [r5, #0x198]
	strb r3, [r5, #0x374]
	strb r3, [r5, #0x375]
	strh r3, [r2, #0x98]
	bl _ZN10CAllocator8allocateEm
	str r0, [r5, #0x1c8]
	mov r0, r4
	mov r1, #0x384
	bl _ZN10CAllocator8allocateEm
	ldr r6, _0213ADFC ; =0x00000F78
	str r0, [r5, #0x1f4]
	mov r0, r4
	mov r1, r6
	bl _ZN10CAllocator8allocateEm
	mov r1, r6, lsl #4
	str r0, [r5, #0x1f8]
	mov r0, r4
	bl _ZN10CAllocator8allocateEm
	str r0, [r5, #0x1fc]
	mov r0, r4
	mov r6, #0x180
	mov r1, r6
	bl _ZN10CAllocator8allocateEm
	mov r1, r6
	str r0, [r5, #0x200]
	mov r0, r4
	bl _ZN10CAllocator8allocateEm
	str r0, [r5, #0x204]
	mov r0, r4
	mov r1, #0x300
	bl _ZN10CAllocator8allocateEm
	str r0, [r5, #0x208]
	mov r0, r4
	mov r1, #4
	bl _ZN10CAllocator8allocateEm
	str r0, [r5, #0x210]
	mov r0, r4
	mov r1, #0x20
	bl _ZN10CAllocator8allocateEm
	str r0, [r5, #0x20c]
	mov r0, r5
	bl _ZN9CUtilGame21resetMatchActionTimerEv
	mov r0, #0xc
	bl _Znwm
	cmp r0, #0
	beq _0213ADD8
	bl FUN_ov132_021589a4
_0213ADD8:
	ldr r1, _0213AE00 ; =0x0209A13C
	str r0, [r1]
	mov r0, r5
	ldmfd sp!, {r4, r5, r6, pc}
_0213ADE8: .word ov132_021602E8
_0213ADEC: .word gConfig
_0213ADF0: .word ov132_021602F0
_0213ADF4: .word 0x92492493
_0213ADF8: .word gAllocator
_0213ADFC: .word 0x00000F78
_0213AE00: .word unk_0209A13C
	arm_func_end _ZN9CUtilGameC1Ev

	arm_func_start FUN_ov132_0213ae04
FUN_ov132_0213ae04: ; 0x0213AE04
	stmfd sp!, {r4, lr}
	ldr r1, _0213AE20 ; =0x021602E8
	mov r4, r0
	str r1, [r4]
	bl FUN_ov132_0213ae4c
	mov r0, r4
	ldmfd sp!, {r4, pc}
_0213AE20: .word ov132_021602E8
	arm_func_end FUN_ov132_0213ae04

	arm_func_start FUN_ov132_0213ae24
FUN_ov132_0213ae24: ; 0x0213AE24
	stmfd sp!, {r4, lr}
	ldr r1, _0213AE48 ; =0x021602E8
	mov r4, r0
	str r1, [r4]
	bl FUN_ov132_0213ae4c
	mov r0, r4
	bl _ZdlPv
	mov r0, r4
	ldmfd sp!, {r4, pc}
_0213AE48: .word ov132_021602E8
	arm_func_end FUN_ov132_0213ae24

	arm_func_start FUN_ov132_0213ae4c
FUN_ov132_0213ae4c: ; 0x0213AE4C
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	ldr r4, _0213AEF4 ; =gAllocator
	ldr r1, [r5, #0x1c8]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x1f4]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x1f8]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x1fc]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x200]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x204]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x208]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x210]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r1, [r5, #0x20c]
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
	ldr r0, _0213AEF8 ; =0x0209A13C
	ldr r0, [r0]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	beq _0213AEE4
	ldr r1, [r0]
	ldr r1, [r1, #4]
	blx r1
_0213AEE4:
	ldr r0, _0213AEF8 ; =0x0209A13C
	mov r1, #0
	str r1, [r0]
	ldmfd sp!, {r3, r4, r5, pc}
_0213AEF4: .word gAllocator
_0213AEF8: .word unk_0209A13C
	arm_func_end FUN_ov132_0213ae4c

	arm_func_start FUN_ov132_0213aefc
FUN_ov132_0213aefc: ; 0x0213AEFC
	ldr r0, [r0, #0x198]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end FUN_ov132_0213aefc

	arm_func_start _ZN9CUtilGame18getUnitKickAccuracyEP4Unit
_ZN9CUtilGame18getUnitKickAccuracyEP4Unit: ; 0x0213AF10
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x20
	mov r10, r0
	mov r9, r1
	mov r8, r2
	mov r11, r3
	mov r4, #2
	mov r6, #1
	mov r7, #0
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #1
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrb r0, [r8, #0x5c]
	cmp r0, #0
	beq _0213AF64
	cmp r0, #1
	beq _0213B248
	cmp r0, #2
	beq _0213B344
	b _0213B350
_0213AF64:
	mov r0, r10
	mov r1, r6
	mov r2, r7
	bl _ZN9CUtilGame16updateFieldUnitsEii
	mov r0, r10
	bl _ZN9CUtilGame16allocShootRecordEv
	mov r5, r0
	mov r0, r9
	strb r7, [r5, #0xe]
	bl _Z18GetOpponentTeamIdxP4Unit
	mov r1, r0
	mov r0, r10
	bl _ZN9CUtilGame15getPkGoalkeeperEi
	ldrsh r2, [r9, #0x94]
	mov r4, r0
	mov r0, r10
	strb r2, [r5, #0xc]
	str r7, [sp]
	str r6, [sp, #4]
	str r4, [sp, #8]
	mov r1, r9
	mov r2, r7
	mov r3, #4
	str r7, [sp, #0xc]
	bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
	mov r1, r0
	mov r0, r5
	bl _ZN11ShootRecord15setShooterPowerEi
	cmp r4, #0
	beq _0213B018
	ldrsh r2, [r4, #0x94]
	mov r0, r10
	mov r1, r4
	strb r2, [r5, #0xd]
	str r7, [sp]
	stmib sp, {r6, r9}
	mov r2, r7
	mov r3, #8
	str r7, [sp, #0xc]
	bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
	mov r1, r0
	mov r0, r5
	bl _ZN11ShootRecord14setKeeperPowerEi
	mov r0, #0x1e
	strh r0, [r5, #0xa]
_0213B018:
	mov r0, r9
	mov r4, #1
	mov r6, #0
	bl _Z14GetUnitTeamIdxP4Unit
	mov r1, r0
	mov r0, r10
	bl _ZN9CUtilGame17isTeamFeverActiveEi
	cmp r0, #0
	ldrneb r0, [r5, #0xf]
	mov r1, r9
	mov r2, #0
	orrne r0, r0, #8
	strneb r0, [r5, #0xf]
	mov r0, r10
	bl _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo
	mov r0, r9
	bl _ZN4Unit10getTeamIdxEv
	mov r1, r0
	mov r0, r10
	bl _ZN9CUtilGame22getTeamShootChainStateEi
	cmp r0, #1
	ldreqb r0, [r5, #0xf]
	orreq r0, r0, #0x10
	streqb r0, [r5, #0xf]
	beq _0213B0A0
	mov r0, r9
	bl _ZN4Unit10getTeamIdxEv
	mov r1, r0
	mov r0, r10
	bl _ZN9CUtilGame22getTeamShootChainStateEi
	cmp r0, #2
	ldreqb r0, [r5, #0xf]
	orreq r0, r0, #0x20
	streqb r0, [r5, #0xf]
_0213B0A0:
	cmp r11, #0
	mov r7, #2
	beq _0213B144
	mov r4, #1
	strb r4, [r8, #0x5c]
	mov r0, r5
	strb r6, [r10, #0x36d]
	bl _Z18InvalidateFieldPosPv
	ldrb r0, [r8, #0x5b]
	mov r1, #6
	tst r0, #0x80
	moveq r4, r6
	cmp r4, #0
	ldrneb r0, [r5, #0xf]
	orrne r0, r0, #1
	strneb r0, [r5, #0xf]
	ldrb r2, [r5, #0xf]
	mov r0, r10
	orr r2, r2, #0x40
	strb r2, [r5, #0xf]
	bl _ZN9CUtilGame17setMatchPlayStateEh
	ldrb r1, [r8, #0x5e]
	mov r0, r10
	bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
	cmp r0, #0
	mov r0, r10
	bne _0213B114
	mov r1, #1
	b _0213B118
_0213B114:
	mov r1, #0xd
_0213B118:
	bl _ZN9CUtilGame17setMatchEventModeEi
	mov r1, #1
	mov r0, r10
	mov r2, r1
	bl _ZN9CUtilGame19setCommandPauseFlagEii
	mov r0, r10
	bl _ZN9CUtilGame14resetMatchSlotEv
	mov r0, r10
	bl _ZN9CUtilGame14resetMatchSlotEv
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213B144:
	mov r0, r10
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	mov r5, r0
	mov r0, r10
	bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
	ldrb r1, [r0, #0x29]
	mov r1, r1, lsl #0x18
	mov r1, r1, lsr #0x1c
	cmp r1, #2
	cmpne r1, #5
	ldreqsh r0, [r0, #0x22]
	streqh r0, [r5, #8]
	mov r0, r5
	bl _ZN11ShootRecord17isSpecialShoot502Ev
	cmp r0, #0
	bne _0213B238
	ldr r1, [r8, #0x18]
	mov r0, r10
	str r1, [sp]
	ldr r2, [r8, #0x1c]
	mov r1, r9
	str r2, [sp, #4]
	ldr r3, [r9, #0x84]
	ldmia r3, {r2, r3}
	bl FUN_ov132_021475e8
	cmp r0, #1
	bne _0213B1F8
	ldr r5, _0213B880 ; =0x0209A114
	ldr r6, _0213B884 ; =0x0000191F
	str r4, [sp]
	mov r11, #0x14
	ldr r0, [r5]
	mov r2, r6
	mov r3, r11
	mov r1, #0
	bl FUN_ov1_020de1ac
	str r4, [sp]
	ldr r0, [r5]
	mov r1, r4
	mov r2, r6
	mov r3, r11
	bl FUN_ov1_020de1ac
	ldr r0, [r5]
	strb r4, [r0, #0x3a5]
	b _0213B238
_0213B1F8:
	ldr r5, _0213B880 ; =0x0209A114
	ldr r11, _0213B888 ; =0x00005044
	str r4, [sp]
	ldr r0, [r5]
	mov r1, r6
	mov r2, r11
	mov r3, #0x14
	bl FUN_ov1_020de1ac
	str r4, [sp]
	ldr r0, [r5]
	mov r1, r4
	mov r2, r11
	mov r3, #0x14
	bl FUN_ov1_020de1ac
	ldr r0, [r5]
	strb r6, [r0, #0x3a5]
_0213B238:
	mov r0, r10
	bl _ZN9CUtilGame17resetMatchRecordsEv
	strb r7, [r8, #0x5c]
	b _0213B350
_0213B248:
	mov r0, r10
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	mov r5, r0
	mov r0, r10
	bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
	ldrb r1, [r0, #0x29]
	mov r1, r1, lsl #0x18
	mov r1, r1, lsr #0x1c
	cmp r1, #2
	cmpne r1, #5
	ldreqsh r0, [r0, #0x22]
	streqh r0, [r5, #8]
	mov r0, r5
	bl _ZN11ShootRecord17isSpecialShoot502Ev
	cmp r0, #0
	bne _0213B33C
	ldr r1, [r8, #0x18]
	mov r0, r10
	str r1, [sp]
	ldr r2, [r8, #0x1c]
	mov r1, r9
	str r2, [sp, #4]
	ldr r3, [r9, #0x84]
	ldmia r3, {r2, r3}
	bl FUN_ov132_021475e8
	cmp r0, #1
	bne _0213B2FC
	ldr r5, _0213B880 ; =0x0209A114
	ldr r7, _0213B884 ; =0x0000191F
	str r6, [sp]
	mov r11, #0x14
	ldr r0, [r5]
	mov r2, r7
	mov r3, r11
	mov r1, #0
	bl FUN_ov1_020de1ac
	str r6, [sp]
	ldr r0, [r5]
	mov r1, r6
	mov r2, r7
	mov r3, r11
	bl FUN_ov1_020de1ac
	ldr r0, [r5]
	strb r6, [r0, #0x3a5]
	b _0213B33C
_0213B2FC:
	ldr r5, _0213B880 ; =0x0209A114
	ldr r11, _0213B888 ; =0x00005044
	str r6, [sp]
	ldr r0, [r5]
	mov r1, r7
	mov r2, r11
	mov r3, #0x14
	bl FUN_ov1_020de1ac
	str r6, [sp]
	ldr r0, [r5]
	mov r1, r6
	mov r2, r11
	mov r3, #0x14
	bl FUN_ov1_020de1ac
	ldr r0, [r5]
	strb r7, [r0, #0x3a5]
_0213B33C:
	strb r4, [r8, #0x5c]
	b _0213B350
_0213B344:
	add sp, sp, #0x20
	strb r7, [r8, #0x5c]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213B350:
	mov r0, r10
	mov r7, #1
	mov r6, #0
	bl _ZN9CUtilGame21getCurrentShootRecordEv
	mov r5, r0
	ldrsb r0, [r5, #0xd]
	bl _Z7GetUniti
	movs r4, r0
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrsb r0, [r5, #0xc]
	bl _Z7GetUniti
	str r0, [sp, #0x14]
	ldrb r1, [r8, #0x5e]
	mov r0, r10
	bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
	cmp r0, #0
	beq _0213B49C
	mov r0, r5
	bl _ZN11ShootRecord16isFirstShootStepEv
	cmp r0, #0
	ldrneb r6, [r5, #0x13]
	ldrsb r0, [r5, #0xd]
	ldreqb r6, [r5, #0x12]
	bl _Z21GetUnitPitchSideByIdxi
	add r7, sp, #0x18
	mov r3, r0
	mov r0, r10
	mov r1, r4
	mov r2, r7
	str r6, [sp]
	bl _ZN9CUtilGame15calcPkTargetPosEP4UnitP8FieldPosii
	cmp r6, #2
	bne _0213B414
	mov r3, #0
	str r3, [sp]
	mov r2, #0x1e
	mov r0, r10
	mov r1, r4
	str r3, [sp, #4]
	mov r4, #0xa
	sub r3, r2, #0x1f
	str r4, [sp, #8]
_0213B40C:
	bl FUN_ov132_0213dfd4
	b _0213B748
_0213B414:
	mov r2, #0x20
	str r7, [sp]
	mov r7, #0
	str r7, [sp, #4]
	mov r0, r10
	mov r1, r4
	sub r3, r2, #0x21
	str r7, [sp, #8]
	bl FUN_ov132_0213dfd4
	mov r0, r4
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	bne _0213B474
	mov r1, #1
	cmp r6, #3
	mov r0, #3
	ldreq r1, [r4, #0x84]
	moveq r0, #7
	mov r2, #2
	streqb r0, [r1, #0x1a]
	streqb r2, [r5, #0xe]
	ldrne r2, [r4, #0x84]
	strneb r1, [r2, #0x1a]
	b _0213B494
_0213B474:
	mov r0, #2
	cmp r6, #1
	ldr r1, [r4, #0x84]
	moveq r0, #5
	mov r2, #3
	streqb r0, [r1, #0x1a]
	streqb r2, [r5, #0xe]
	strneb r2, [r1, #0x1a]
_0213B494:
	strneb r0, [r5, #0xe]
	b _0213B724
_0213B49C:
	ldrb r1, [r8, #0x58]
	mov r0, r10
	bl _ZN9CUtilGame24isBallClearOrThrowGroundEi
	cmp r0, #0
	beq _0213B4D4
	strb r7, [r5, #0xe]
	str r6, [sp]
	mov r2, #0x1f
	str r6, [sp, #4]
	mov r0, r10
	mov r1, r4
	sub r3, r2, #0x20
	str r6, [sp, #8]
	b _0213B40C
_0213B4D4:
	mov r0, r4
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	bne _0213B748
	ldr r2, _0213B88C ; =0x0209A2C0
	add r3, sp, #0x18
	mov r0, r10
	mov r1, r4
	bl FUN_ov132_0214d0b8
	cmp r0, #0
	beq _0213B748
	ldr r1, [r4, #0x84]
	ldr r0, [sp, #0x18]
	ldr r1, [r1]
	subs r11, r1, r0
	ldr r1, [r4, #0x84]
	ldr r0, [sp, #0x1c]
	ldr r1, [r1, #4]
	rsbmi r11, r11, #0
	subs r7, r1, r0
	ldrsh r1, [r5, #0xa]
	ldr r0, _0213B890 ; =gLogicThink
	rsbmi r7, r7, #0
	bl _ZN11CLogicThink14getCommandInfoEi
	ldrb r1, [r5, #0xf]
	mov r6, r0
	tst r1, #0x30
	beq _0213B5C4
	ldr r0, [sp, #0x14]
	ldr r1, [r0, #0x84]
	ldr r1, [r1, #4]
	str r1, [sp, #0x10]
	bl _Z14GetUnitTeamIdxP4Unit
	mov r1, r0
	ldr r2, [sp, #0x10]
	mov r0, r10
	bl FUN_ov132_02147208
	cmp r0, #0
	bne _0213B5C4
	mov r6, #0
	str r6, [sp]
	mov r2, #0x31
	str r6, [sp, #4]
	mov r0, r10
	mov r1, r4
	sub r3, r2, #0x32
	str r6, [sp, #8]
	bl FUN_ov132_0213dfd4
	mov r0, r4
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	mov r0, r4
	bne _0213B5B4
	mov r1, r6
	mov r2, r6
	b _0213B5BC
_0213B5B4:
	mov r2, r6
	mov r1, #4
_0213B5BC:
	bl _ZN4Unit12setDirectionEhi
	b _0213B71C
_0213B5C4:
	cmp r6, #0
	beq _0213B618
	ldrb r0, [r6]
	mov r1, #1
	mov r3, r1
	cmp r0, #5
	cmpne r0, #6
	movne r3, #0
	mov r2, r1
	cmp r3, #0
	bne _0213B5FC
	ldrb r0, [r6]
	cmp r0, #7
	movne r2, #0
_0213B5FC:
	cmp r2, #0
	bne _0213B610
	ldrb r0, [r6]
	cmp r0, #8
	movne r1, #0
_0213B610:
	cmp r1, #0
	bne _0213B6CC
_0213B618:
	ldr r1, [r4, #0x84]
	add r2, sp, #0x18
	mov r0, r10
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	cmp r0, #0x10000
	ble _0213B6CC
	cmp r11, r7, lsl #1
	mov r6, #1
	mov r7, #0
	ble _0213B6CC
	str r7, [sp]
	mov r2, #0x1d
	str r7, [sp, #4]
	mov r0, r10
	mov r1, r4
	sub r3, r2, #0x1e
	str r7, [sp, #8]
	bl FUN_ov132_0213dfd4
	mov r0, r4
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	bne _0213B69C
	ldr r2, [r4, #0x84]
	ldr r0, [sp, #0x18]
	ldr r1, [r2]
	cmp r1, r0
	mov r0, #3
	movgt r0, #7
	strgtb r0, [r2, #0x1a]
	movgt r0, #2
	strgtb r0, [r5, #0xe]
	strleb r6, [r2, #0x1a]
	b _0213B6C4
_0213B69C:
	ldr r3, [r4, #0x84]
	ldr r1, [sp, #0x18]
	ldr r2, [r3]
	mov r0, #2
	cmp r2, r1
	movgt r0, #5
	mov r1, #3
	strgtb r0, [r3, #0x1a]
	strgtb r1, [r5, #0xe]
	strleb r1, [r3, #0x1a]
_0213B6C4:
	strleb r0, [r5, #0xe]
	b _0213B724
_0213B6CC:
	mov r6, #0
	str r6, [sp]
	mov r2, #0x1e
	str r6, [sp, #4]
	mov r0, r10
	mov r1, r4
	sub r3, r2, #0x1f
	str r6, [sp, #8]
	bl FUN_ov132_0213dfd4
	mov r0, r4
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	mov r0, r4
	bne _0213B710
	mov r1, r6
	mov r2, r6
	b _0213B718
_0213B710:
	mov r2, r6
	mov r1, #4
_0213B718:
	bl _ZN4Unit12setDirectionEhi
_0213B71C:
	mov r0, #1
	strb r0, [r5, #0xe]
_0213B724:
	ldr r0, [r4, #0x84]
	mov r6, #0
	ldrb r3, [r0, #0x1a]
	ldrb r2, [r0, #0x1d]
	ldr r0, _0213B894 ; =g3DFieldSprite
	mov r1, r4
	str r6, [sp]
	ldr r0, [r0]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
_0213B748:
	mov r0, r9
	bl _ZN4Unit10getTeamIdxEv
	cmp r0, #0
	mov r1, #1
	movne r1, #0
	mov r0, r10
	bl _ZN9CUtilGame16getTeamPitchSideEi
	mov r4, r0
	mov r0, r9
	bl _Z14GetUnitTeamIdxP4Unit
	mov r1, r0
	ldr r0, _0213B890 ; =gLogicThink
	bl _ZN11CLogicThink17getTeamMatchStatsEi
	ldr r1, _0213B898 ; =0x020A0640
	mov r6, r0
	ldrb r0, [r1, #0x8f]
	cmp r0, #2
	movls r0, #1
	bls _0213B800
	cmp r0, #3
	blo _0213B7A8
	cmp r0, #5
	movls r0, #2
	bls _0213B800
_0213B7A8:
	ldr r0, _0213B898 ; =0x020A0640
	ldrb r0, [r0, #0x8f]
	cmp r0, #6
	blo _0213B7C4
	cmp r0, #8
	movls r0, #3
	bls _0213B800
_0213B7C4:
	ldr r0, _0213B898 ; =0x020A0640
	ldrb r0, [r0, #0x8f]
	cmp r0, #9
	blo _0213B7E0
	cmp r0, #0xb
	movls r0, #4
	bls _0213B800
_0213B7E0:
	ldr r0, _0213B898 ; =0x020A0640
	ldrb r0, [r0, #0x8f]
	cmp r0, #0xc
	blo _0213B7FC
	cmp r0, #0xe
	movls r0, #5
	bls _0213B800
_0213B7FC:
	mvn r0, #0
_0213B800:
	cmp r0, #5
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrb r0, [r5, #0xf]
	tst r0, #0x10
	beq _0213B86C
	mov r5, #0xc8
	mov r0, r10
	mov r1, r4
	mov r3, r5
	add r2, r8, #0x18
	bl _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei
	cmp r0, #0
	bne _0213B858
	mov r0, r10
	mov r1, r4
	mov r3, r5
	add r2, r8, #0x20
	bl _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei
	cmp r0, #0
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213B858:
	ldrb r0, [r6, #0xb]
	add sp, sp, #0x20
	add r0, r0, #1
	strb r0, [r6, #0xb]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213B86C:
	ldrb r0, [r6, #0xb]
	add r0, r0, #1
	strb r0, [r6, #0xb]
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213B880: .word gPlayScreenCtx
_0213B884: .word 0x0000191F
_0213B888: .word 0x00005044
_0213B88C: .word gBall
_0213B890: .word gLogicThink
_0213B894: .word g3DFieldSprite
_0213B898: .word gGameData
	arm_func_end _ZN9CUtilGame18getUnitKickAccuracyEP4Unit

	arm_func_start FUN_ov132_0213b89c
FUN_ov132_0213b89c: ; 0x0213B89C
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x10
	mov r8, r2
	ldr r2, [r8, #0x88]
	mov r9, r1
	ldrb r5, [r2, #0x84]
	ldrb r0, [r2, #0x85]
	add r1, r2, #0x34
	mov r7, r3
	cmp r5, r0
	add r6, r1, r5, lsl #3
	ldr r1, [r8, #0x84]
	bge _0213B934
	add r4, sp, #0
_0213B8D4:
	ldmia r1, {r3, r12}
	ldr r10, [r6, #4]
	ldr lr, [r6]
	mov r0, r9
	mov r1, r4
	mov r2, r7
	str r3, [sp]
	str r12, [sp, #4]
	str lr, [sp, #8]
	str r10, [sp, #0xc]
	bl _Z20IsPointInsideGoalBoxll
	cmp r0, #0
	ldrne r1, [sp, #0x30]
	addne sp, sp, #0x10
	movne r0, #1
	strne r5, [r1]
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r0, [r8, #0x88]
	mov r1, r6
	ldrb r0, [r0, #0x85]
	add r5, r5, #1
	add r6, r6, #8
	cmp r5, r0
	blt _0213B8D4
_0213B934:
	mov r0, #0
	add sp, sp, #0x10
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	arm_func_end FUN_ov132_0213b89c

	arm_func_start FUN_ov132_0213b940
FUN_ov132_0213b940: ; 0x0213B940
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	ldrh r0, [sp, #0x20]
	ldr r5, _0213B9E4 ; =FX_SinCosTable_
	ldr r4, [sp, #0x28]
	mov r0, r0, asr #4
	mov r6, r0, lsl #1
	add r0, r6, #1
	mov r6, r6, lsl #1
	mov r0, r0, lsl #1
	ldrsh r8, [r5, r6]
	ldrsh lr, [r5, r0]
	ldr r12, [sp, #0x24]
	smull r6, r5, r4, r8
	smull r0, r7, r12, lr
	adds r9, r0, #0x800
	smull r0, r8, r12, r8
	adc r7, r7, #0
	adds r0, r0, #0x800
	mov r9, r9, lsr #0xc
	orr r9, r9, r7, lsl #20
	add r12, r2, r9
	smull r7, lr, r4, lr
	adc r9, r8, #0
	adds r8, r7, #0x800
	adc r7, lr, #0
	adds r4, r6, #0x800
	mov r6, r0, lsr #0xc
	mov r0, r8, lsr #0xc
	orr r6, r6, r9, lsl #20
	orr r0, r0, r7, lsl #20
	add r7, r3, r6
	add r6, r2, r0
	adc r0, r5, #0
	mov r2, r4, lsr #0xc
	orr r2, r2, r0, lsl #20
	add r0, r3, r2
	str r12, [r1]
	str r7, [r1, #4]
	str r6, [r1, #8]
	str r0, [r1, #0xc]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213B9E4: .word FX_SinCosTable_
	arm_func_end FUN_ov132_0213b940

	arm_func_start FUN_ov132_0213b9e8
FUN_ov132_0213b9e8: ; 0x0213B9E8
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x20
	ldr r2, _0213BAB4 ; =0x0209A2C0
	mov r6, r0
	ldrb r0, [r2, #0x5b]
	mov r4, #0
	mov r5, r1
	tst r0, #1
	movne r0, #1
	moveq r0, r4
	cmp r0, #0
	addne sp, sp, #0x20
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0213BAB4 ; =0x0209A2C0
	ldr r0, [r0, #0x48]
	cmp r0, #0
	movge r0, #1
	movlt r0, #0
	cmp r0, #0
	addne sp, sp, #0x20
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0213BAB4 ; =0x0209A2C0
	mov r1, #0x400000
	ldrh r2, [r0, #0x52]
	add r7, sp, #0x10
	stmia sp, {r2, r4}
	str r1, [sp, #8]
	ldmia r0, {r2, r3}
	mov r0, r6
	mov r1, r7
	bl FUN_ov132_0213b940
	mov r0, r6
	mov r1, r7
	mov r2, r5
	mov r3, r4
	bl _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
	cmp r0, #0
	addne sp, sp, #0x20
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	add r12, sp, #0xc
	mov r0, r6
	mov r1, r7
	mov r2, r5
	mov r3, r4
	str r12, [sp]
	bl FUN_ov132_0213b89c
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213BAB4: .word gBall
	arm_func_end FUN_ov132_0213b9e8

	arm_func_start FUN_ov132_0213bab8
FUN_ov132_0213bab8: ; 0x0213BAB8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x44
	ldr r4, _0213BD6C ; =0x0209A2C0
	mvn r3, #0
	str r3, [sp, #0x14]
	ldrb r3, [r4, #0x5b]
	mov r9, r0
	ldr r0, [sp, #0x14]
	tst r3, #1
	sub r7, r0, #0x80000000
	movne r0, #1
	moveq r0, #0
	cmp r0, #0
	str r1, [sp, #0xc]
	mov r8, r2
	addne sp, sp, #0x44
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, _0213BD70 ; =0x0209A2D8
	bl _Z17IsFieldPosInvalidPKv
	cmp r0, #0
	addne sp, sp, #0x44
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r4, sp, #0x24
	ldr r1, _0213BD6C ; =0x0209A2C0
	mov r0, r9
	mov r2, r4
	bl FUN_ov132_02140ec0
	ldr r1, _0213BD74 ; =0x0209A2E0
	mov r2, r4
	mov r0, r9
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	mov r11, r0
	ldr r0, _0213BD6C ; =0x0209A2C0
	mov r6, #0
	ldrh r1, [r0, #0x52]
	mov r0, #0x400000
	ldr r3, _0213BD6C ; =0x0209A2C0
	stmia sp, {r1, r6}
	str r0, [sp, #8]
	ldr r1, _0213BD6C ; =0x0209A2C0
	ldr r3, [r3, #4]
	ldr r2, [r1]
	mov r0, r9
	add r1, sp, #0x34
	bl FUN_ov132_0213b940
	add r4, sp, #0x1c
	b _0213BCA8
_0213BB7C:
	ldr r1, [sp, #0xc]
	mov r0, r9
	mov r2, r6
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r5, r0
	ldrnesh r1, [r5, #0x94]
	cmpne r8, r1
	beq _0213BCA4
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	beq _0213BCA4
	mov r0, r9
	mov r1, r5
	bl _ZN9CUtilGame16isUnitStaminaLowEP4Unit
	cmp r0, #0
	bne _0213BCA4
	add r0, sp, #0x18
	str r0, [sp]
	mov r0, r9
	add r1, sp, #0x34
	mov r2, r5
	mov r3, r4
	bl FUN_ov132_0213b89c
	cmp r0, #0
	beq _0213BCA4
	ldr r1, _0213BD74 ; =0x0209A2E0
	mov r0, r9
	mov r2, r4
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	cmp r0, r11
	blt _0213BCA4
	ldr r1, _0213BD6C ; =0x0209A2C0
	ldr r1, [r1, #0x38]
	bl FX_Div
	ldr r1, _0213BD6C ; =0x0209A2C0
	smull r12, r10, r0, r0
	ldr r3, [r1, #0x3c]
	smull r2, r1, r3, r0
	adds r3, r12, #0x800
	adc r0, r10, #0
	mov r10, r3, lsr #0xc
	orr r10, r10, r0, lsl #20
	ldr r0, _0213BD78 ; =0x00009CCD
	mov r3, r10, asr #0x1f
	umull lr, r12, r10, r0
	ldr r0, _0213BD78 ; =0x00009CCD
	mla r12, r3, r0, r12
	adds r3, lr, #0x800
	adc r0, r12, #0
	adds r2, r2, #0x800
	mov r3, r3, lsr #0xc
	orr r3, r3, r0, lsl #20
	adc r1, r1, #0
	mov r2, r2, lsr #0xc
	add r0, r3, r3, lsr #31
	orr r2, r2, r1, lsl #20
	sub r0, r2, r0, asr #1
	cmp r0, #0x10000
	bgt _0213BCA4
	ldr r1, _0213BD70 ; =0x0209A2D8
	mov r0, r9
	mov r2, r4
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	cmp r0, r7
	bge _0213BCA4
	ldrsh r1, [r5, #0x94]
	mov r7, r0
	ldr r0, [sp, #0x20]
	str r1, [sp, #0x14]
	ldr r1, [sp, #0x1c]
	str r0, [sp, #0x30]
	ldr r0, [sp, #0x18]
	str r1, [sp, #0x2c]
	str r0, [sp, #0x10]
_0213BCA4:
	add r6, r6, #1
_0213BCA8:
	cmp r6, #0xb
	blt _0213BB7C
	ldr r0, [sp, #0x14]
	mov r5, #0
	cmp r0, #0
	addlt sp, sp, #0x44
	movlt r0, r5
	ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	bl _Z7GetUniti
	movs r4, r0
	beq _0213BD60
	mov r0, r9
	mov r1, r4
	bl FUN_ov132_02146c30
	cmp r0, #0
	bne _0213BD00
	mov r0, r9
	mov r1, r4
	bl FUN_ov132_0213df14
	add sp, sp, #0x44
	mov r0, r5
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213BD00:
	add r0, sp, #0x2c
	stmia sp, {r0, r5}
	mov r2, #0x12
	mov r0, r9
	mov r1, r4
	str r5, [sp, #8]
	sub r3, r2, #0x13
	bl FUN_ov132_0213dfd4
	ldr r1, [r4, #0x88]
	ldr r0, [sp, #0x10]
	ldr r5, _0213BD6C ; =0x0209A2C0
	strh r0, [r1, #0x86]
	ldr r1, [sp, #0x30]
	mov r0, r9
	str r1, [sp]
	ldr r3, [sp, #0x2c]
	ldmia r5, {r1, r2}
	bl _ZN9CUtilGame19calcApproxCoordDistEllll
	mov r2, r0
	mov r0, r9
	mov r1, r5
	bl FUN_ov132_021441d4
	ldr r1, [r4, #0x88]
	strh r0, [r1, #0x28]
_0213BD60:
	mov r0, #1
	add sp, sp, #0x44
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213BD6C: .word gBall
_0213BD70: .word unk_0209A2D8
_0213BD74: .word unk_0209A2E0
_0213BD78: .word 0x00009CCD
	arm_func_end FUN_ov132_0213bab8

	arm_func_start FUN_ov132_0213bd7c
FUN_ov132_0213bd7c: ; 0x0213BD7C
	stmfd sp!, {r4, r5, lr}
	sub sp, sp, #0xc
	mov r4, r1
	mov r5, r0
	mov r0, r4
	bl FUN_02040aa8
	mov r12, #0
	cmp r0, #0
	str r12, [sp]
	beq _0213BDBC
	mov r2, #0x19
	str r12, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x1a
	b _0213BDD0
_0213BDBC:
	mov r2, #0xa
	str r12, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0xb
_0213BDD0:
	str r12, [sp, #8]
	bl FUN_ov132_0213dfd4
	ldr r0, [r4, #0x88]
	mvn r1, #0
	strh r1, [r0, #0x86]
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, pc}
	arm_func_end FUN_ov132_0213bd7c

	arm_func_start _ZN9CUtilGame17isGoalKeeperReadyEP4Unit
_ZN9CUtilGame17isGoalKeeperReadyEP4Unit: ; 0x0213BDEC
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0
	mvn r4, #0
_0213BDF8:
	mov r0, r5
	bl _Z7GetUniti
	cmp r0, #0
	ldrne r0, [r0, #0x88]
	add r5, r5, #1
	strneh r4, [r0, #0x86]
	cmp r5, #0x20
	blt _0213BDF8
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN9CUtilGame17isGoalKeeperReadyEP4Unit

	arm_func_start _ZN9CUtilGame22invalidateOffsideLinesEv
_ZN9CUtilGame22invalidateOffsideLinesEv: ; 0x0213BE1C
	mov r3, #0
	mov r2, #0x80000000
_0213BE24:
	add r1, r0, r3, lsl #2
	add r3, r3, #1
	str r2, [r1, #0x280]
	cmp r3, #2
	blt _0213BE24
	bx lr
	arm_func_end _ZN9CUtilGame22invalidateOffsideLinesEv

	arm_func_start FUN_ov132_0213be3c
FUN_ov132_0213be3c: ; 0x0213BE3C
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0
	mov r4, #0x3000
_0213BE48:
	mov r0, r5
	bl _Z7GetUniti
	cmp r0, #0
	beq _0213BE60
	mov r1, r4
	bl _ZN4Unit16removeFieldFlagsEt
_0213BE60:
	add r5, r5, #1
	cmp r5, #0x20
	blt _0213BE48
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end FUN_ov132_0213be3c

	arm_func_start FUN_ov132_0213be70
FUN_ov132_0213be70: ; 0x0213BE70
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xc
	mov r10, r0
	bl _ZN9CUtilGame16isCutsceneActiveEv
	cmp r0, #0
	bne _0213BF28
	mov r8, #0
	mov r6, r8
	mov r5, #2
	mvn r4, #0
	mov r11, #1
	mov r7, #0x10
	b _0213BF20
_0213BEA4:
	mov r0, r8
	bl _Z7GetUniti
	movs r9, r0
	beq _0213BF1C
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	beq _0213BF1C
	mov r0, r9
	mov r1, r7
	bl _ZN4Unit14addStatusFlagsEt
	mov r0, r9
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	bne _0213BF1C
	mov r0, r9
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #2
	beq _0213BF0C
	str r6, [sp]
	str r6, [sp, #4]
	mov r0, r10
	mov r1, r9
	mov r2, r5
	mov r3, r4
	str r6, [sp, #8]
	bl FUN_ov132_0213dfd4
_0213BF0C:
	mov r0, r10
	mov r1, r9
	mov r2, r11
	bl FUN_ov132_0215215c
_0213BF1C:
	add r8, r8, #1
_0213BF20:
	cmp r8, #0x20
	blt _0213BEA4
_0213BF28:
	ldr r4, _0213BFF8 ; =0x0209A2C0
	ldr r0, [r4, #0x4c]
	bl _Z7GetUniti
	movs r5, r0
	beq _0213BF68
	mov r0, r4
	bl _Z17IsFieldPosInvalidPKv
	cmp r0, #0
	bne _0213BF68
	ldrb r2, [r4, #0x5e]
	mov r0, r10
	mov r1, r5
	str r2, [sp]
	ldrb r3, [r4, #0x58]
	mov r2, r4
	bl _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii
_0213BF68:
	mov r5, #0
	add r4, r10, #0xa4
	b _0213BF80
_0213BF74:
	add r0, r4, r5, lsl #3
	bl _Z18InvalidateFieldPosPv
	add r5, r5, #1
_0213BF80:
	cmp r5, #2
	blt _0213BF74
	mov r4, #0
	b _0213BFA4
_0213BF90:
	mov r0, r10
	mov r1, r4
	bl _ZN9CUtilGame20getUnitDefensePosPtrEi
	bl _Z18InvalidateFieldPosPv
	add r4, r4, #1
_0213BFA4:
	cmp r4, #5
	blt _0213BF90
	ldr r1, _0213BFF8 ; =0x0209A2C0
	mov r0, r10
	ldrb r1, [r1, #0x5e]
	bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
	cmp r0, #0
	bne _0213BFE8
	bl _Z19IsWirelessMatchModev
	cmp r0, #0
	beq _0213BFE0
	ldr r0, _0213BFFC ; =0x0209AEC0
	ldrb r0, [r0, #0x64]
	cmp r0, #0
	beq _0213BFE8
_0213BFE0:
	mov r0, #1
	str r0, [r10, #0x1e8]
_0213BFE8:
	mov r0, r10
	bl _ZN9CUtilGame23resetSetPieceTimerStateEv
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213BFF8: .word gBall
_0213BFFC: .word gWirelessUtil
	arm_func_end FUN_ov132_0213be70

	arm_func_start _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
_ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl: ; 0x0213C000
	stmfd sp!, {r4, lr}
	ldrsh lr, [r1, #0x94]
	ldrsh r12, [r2, #0x94]
	mov r4, r3
	cmp lr, r12
	moveq r0, #0
	ldmeqfd sp!, {r4, pc}
	ldr r3, [r2, #0x84]
	ldr r12, [r1, #0x84]
	ldr r2, [r3]
	ldr r1, [r12]
	ldr r3, [r3, #4]
	subs r1, r1, r2
	ldr r2, [r12, #4]
	rsbmi r1, r1, #0
	subs r2, r2, r3
	rsbmi r2, r2, #0
	cmp r1, #0xc000
	cmple r2, #0xc000
	movgt r0, #0
	ldmgtfd sp!, {r4, pc}
	bl _ZN9CUtilGame14calcApproxDistEll
	cmp r0, #0xc000
	movge r0, #0
	ldmgefd sp!, {r4, pc}
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	ldmfd sp!, {r4, pc}
	arm_func_end _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl

	arm_func_start FUN_ov132_0213c074
FUN_ov132_0213c074: ; 0x0213C074
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	movs r6, r1
	mov r7, r0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r5, #0
	mov r4, r5
_0213C090:
	mov r0, r7
	mov r1, r5
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r2, r0
	beq _0213C0C0
	mov r0, r7
	mov r1, r6
	mov r3, r4
	bl _ZN9CUtilGame18checkUnitCollisionEP4UnitS1_Pl
	cmp r0, #0
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
_0213C0C0:
	add r5, r5, #1
	cmp r5, #0x16
	blt _0213C090
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0213c074

	arm_func_start _ZN9CUtilGame13isUnitNearPosEill
_ZN9CUtilGame13isUnitNearPosEill: ; 0x0213C0D4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r8, r0
	mov r7, r1
	mov r6, r2
	mov r5, r3
	mov r4, #0
_0213C0EC:
	mov r0, r8
	mov r1, r4
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	ldrnesh r1, [r0, #0x94]
	cmpne r1, r7
	beq _0213C144
	ldr r2, [r0, #0x84]
	ldr r0, [r2]
	subs r1, r0, r6
	ldr r0, [r2, #4]
	rsbmi r1, r1, #0
	subs r2, r0, r5
	rsbmi r2, r2, #0
	cmp r1, #0xc000
	cmple r2, #0xc000
	bgt _0213C144
	mov r0, r8
	bl _ZN9CUtilGame14calcApproxDistEll
	cmp r0, #0xc000
	movlt r0, #1
	ldmltfd sp!, {r4, r5, r6, r7, r8, pc}
_0213C144:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0213C0EC
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end _ZN9CUtilGame13isUnitNearPosEill

	arm_func_start FUN_ov132_0213c158
FUN_ov132_0213c158: ; 0x0213C158
	sub r2, r1, #4
	cmp r2, #4
	mov r0, #0
	bxhi lr
	mov r1, #1
	mov r2, r1, lsl r2
	tst r2, #0x13
	movne r0, r1
	bx lr
	arm_func_end FUN_ov132_0213c158

	arm_func_start FUN_ov132_0213c17c
FUN_ov132_0213c17c: ; 0x0213C17C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, #0
	mov r6, r7
	mov r5, r7
	ldr r4, _0213C1C8 ; =g3DFieldSprite
	b _0213C1BC
_0213C194:
	mov r0, r6
	bl _Z7GetUniti
	cmp r0, #0
	beq _0213C1B8
	ldr r0, [r4]
	mov r1, r7
	mov r2, r5
	bl FUN_ov1_020e3b54
	add r7, r7, #1
_0213C1B8:
	add r6, r6, #1
_0213C1BC:
	cmp r6, #0x16
	blt _0213C194
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213C1C8: .word g3DFieldSprite
	arm_func_end FUN_ov132_0213c17c

	arm_func_start FUN_ov132_0213c1cc
FUN_ov132_0213c1cc: ; 0x0213C1CC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r1
	mov r7, r0
	mov r4, r2
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	mov r5, r0
	mov r0, r6
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	beq _0213C21C
	ldr r1, [r6, #0x88]
	mov r0, #1
	ldrb r2, [r1, #0x84]
	add r3, r1, #0x34
	ldr r1, [r3, r2, lsl #3]
	add r2, r3, r2, lsl #3
	str r1, [r4]
	ldr r1, [r2, #4]
	str r1, [r4, #4]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213C21C:
	mov r0, r7
	mov r1, r6
	mov r2, r5
	mov r3, r4
	bl FUN_ov132_0214cbac
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov132_0213c1cc

	arm_func_start FUN_ov132_0213c234
FUN_ov132_0213c234: ; 0x0213C234
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #8
	mov r5, #0
	mov r8, r0
	mov r0, r1
	mov r1, r5
	mov r7, r2
	mov r6, r3
	bl _Z18FindActiveUnitByNoti
	movs r4, r0
	addeq sp, sp, #8
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	mov r12, #1
	str r12, [sp]
	mov r0, r8
	mov r1, r4
	mov r2, r7
	mov r3, r6
	str r12, [sp, #4]
	bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
	mov r0, r8
	mov r1, r4
	mov r2, r5
	bl _ZN9CUtilGame19releaseBallFromUnitEP4Uniti
	add sp, sp, #8
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0213c234

	arm_func_start _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
_ZN9CUtilGame18setUnitActionStateEP4Unitiiii: ; 0x0213C29C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	movs r6, r1
	mov r5, r2
	mov r4, r3
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	cmp r5, #0
	beq _0213C3C0
	ldr r0, [sp, #0x1c]
	cmp r0, #0
	beq _0213C2F8
	ldr r0, [r6, #0x90]
	tst r0, #0x20
	beq _0213C2F8
	ldr r0, _0213C3F0 ; =gLogicThink
	mov r1, #0x38
	bl _ZN11CLogicThink14getCommandInfoEi
	mov r1, r0
	mov r0, #0x64
	mul r0, r5, r0
	ldrb r1, [r1, #6]
	bl _s32_div_f
	mov r0, r0, lsl #0x10
	mov r5, r0, lsr #0x10
_0213C2F8:
	ldrb r0, [sp, #0x18]
	cmp r0, #0
	beq _0213C384
	mov r0, r6
	bl FUN_02040aa8
	cmp r0, #0
	beq _0213C384
	ldr r8, _0213C3F4 ; =0x0209A2C0
	mvn r0, #0
	str r0, [r8, #0x48]
	ldrsh r2, [r6, #0x94]
	mov r1, #0x80000000
	mov r0, r8
	str r2, [r8, #0x4c]
	str r1, [r8, #0x18]
	str r1, [r8, #0x1c]
	ldr r2, [r8]
	mov r1, #1
	str r2, [r8, #0xc]
	ldr r2, [r8, #4]
	str r2, [r8, #0x10]
	ldr r2, [r8, #8]
	str r2, [r8, #0x14]
	bl _ZN9BallState14setBallStoppedEi
	mov r7, #0
	mov r0, r8
	mov r1, r7
	bl _ZN9BallState13setBallLockedEi
	str r7, [r8, #0x34]
	str r7, [r8, #0x38]
	str r7, [r8, #0x3c]
	str r7, [r8, #0x30]
	str r7, [r8, #0x40]
	strb r7, [r8, #0x5c]
	strh r7, [r8, #0x54]
_0213C384:
	ldr r1, [r6, #0x88]
	ldrh r0, [r1, #0x1e]
	cmp r5, r0
	strhih r5, [r1, #0x1e]
	ldr r1, [r6, #0x88]
	ldrsh r0, [r1, #0x26]
	cmp r5, r0
	strgth r5, [r1, #0x26]
	cmp r4, #0
	mov r0, r6
	mov r1, #0x100
	beq _0213C3BC
	bl _ZN4Unit13addFieldFlagsEt
	b _0213C3E0
_0213C3BC:
	b _0213C3DC
_0213C3C0:
	ldr r0, [r6, #0x88]
	mov r3, #0
	strh r3, [r0, #0x1e]
	ldr r2, [r6, #0x88]
	mov r0, r6
	mov r1, #0x100
	strh r3, [r2, #0x26]
_0213C3DC:
	bl _ZN4Unit16removeFieldFlagsEt
_0213C3E0:
	ldr r1, [r6, #0x88]
	mov r0, #0
	str r0, [r1, #0x14]
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0213C3F0: .word gLogicThink
_0213C3F4: .word gBall
	arm_func_end _ZN9CUtilGame18setUnitActionStateEP4Unitiiii

	arm_func_start FUN_ov132_0213c3f8
FUN_ov132_0213c3f8: ; 0x0213C3F8
	stmfd sp!, {r3, lr}
	cmp r1, #0
	ldmeqfd sp!, {r3, pc}
	cmp r2, #0
	beq _0213C42C
	ldr r3, [r1, #0x88]
	ldrsh r0, [r3, #0x26]
	cmp r2, r0
	mov r0, r1
	strgth r2, [r3, #0x26]
	mov r1, #0x100
	bl _ZN4Unit13addFieldFlagsEt
	ldmfd sp!, {r3, pc}
_0213C42C:
	ldr r2, [r1, #0x88]
	mov r0, r1
	mov r3, #0
	mov r1, #0x100
	strh r3, [r2, #0x26]
	bl _ZN4Unit16removeFieldFlagsEt
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov132_0213c3f8

	arm_func_start _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
_ZN9CUtilGame23isUnitExemptFromEncountEP4Unit: ; 0x0213C448
	stmfd sp!, {r3, r4, r5, lr}
	movs r4, r1
	mov r5, r0
	beq _0213C478
	bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
	cmp r0, #0
	beq _0213C478
	mov r0, r5
	mov r1, r4
	bl _ZN9CUtilGame19isUnitInPenaltyAreaEP4Unit
	cmp r0, #0
	bne _0213C480
_0213C478:
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, pc}
_0213C480:
	ldrb r0, [r5, #0x367]
	cmp r0, #0
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, pc}
	mov r0, r4
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	moveq r0, #1
	movne r0, #0
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit

	arm_func_start FUN_ov132_0213c4a8
FUN_ov132_0213c4a8: ; 0x0213C4A8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x14
	ldr r7, [sp, #0x38]
	movs r9, r1
	mov r10, r0
	mov r11, #0
	mov r8, r2
	mov r6, r3
	addeq sp, sp, #0x14
	moveq r0, r11
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r8, #0x48]
	bl _Z7GetUniti
	mov r4, r0
	mov r0, r10
	mov r1, r9
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	mov r2, #1
	mov r0, r10
	mov r1, r8
	str r2, [sp, #0xc]
	bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
	mov r5, r0
	ldrb r1, [r8, #0x58]
	mov r0, r10
	str r11, [sp, #0x10]
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	cmpne r5, #0
	addne sp, sp, #0x14
	movne r0, r11
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrb r0, [r10, #0x328]
	cmp r0, #0
	bne _0213C544
	mov r0, r10
	bl _ZN9CUtilGame22isEncountCheckDisabledEv
	cmp r0, #0
	beq _0213C550
_0213C544:
	add sp, sp, #0x14
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213C550:
	ldrsh r0, [r9, #0x94]
	ldr r1, [r8, #0x4c]
	cmp r1, r0
	bne _0213C594
	ldrb r0, [r8, #0x5e]
	cmp r0, #1
	beq _0213C588
	ldrb r1, [r8, #0x58]
	mov r0, r10
	bl _ZN9CUtilGame25isBallGroundTypeCatchableEh
	cmp r0, #0
	bne _0213C594
	cmp r5, #0
	beq _0213C594
_0213C588:
	add sp, sp, #0x14
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213C594:
	mov r0, r9
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	addne sp, sp, #0x14
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r4, #0
	beq _0213C5EC
	mov r0, r4
	mov r1, r9
	bl _Z16AreUnitsSameTeamP4UnitS0_
	cmp r0, #0
	addne sp, sp, #0x14
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r10
	mov r1, r4
	bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
	cmp r0, #0
	addne sp, sp, #0x14
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213C5EC:
	mov r0, r10
	mov r1, r9
	bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
	cmp r0, #0
	addne sp, sp, #0x14
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r11, sp, #0x10
	mov r3, r6
	mov r0, r10
	mov r1, r8
	mov r2, r9
	str r11, [sp]
	mov r6, #1
	str r6, [sp, #4]
	bl FUN_ov132_0214c74c
	cmp r0, #0
	addeq sp, sp, #0x14
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r4, #0
	ldrne r0, [sp, #0x10]
	cmpne r0, #0x28000
	addlt sp, sp, #0x14
	movlt r0, r6
	ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r9
	bl _ZN4Unit10getTeamIdxEv
	str r0, [sp, #8]
	mov r6, #0
	mvn r11, #0x80000000
_0213C668:
	ldr r1, [sp, #8]
	mov r0, r10
	mov r2, r6
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r4, r0
	beq _0213C754
	mov r0, r10
	mov r1, r9
	mov r2, r4
	bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
	cmp r0, #0
	bne _0213C754
	mov r0, r4
	bl _ZN4Unit14isActionLockedEv
	cmp r0, #0
	bne _0213C754
	mov r0, r10
	mov r1, r4
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	mov r1, r0
	mov r0, r10
	bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
	cmp r0, #0
	beq _0213C754
	mov r0, r10
	mov r1, r4
	bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
	cmp r0, #0
	beq _0213C6FC
	cmp r5, #0
	ldr r1, [r4, #0x84]
	mov r0, r10
	beq _0213C6F4
	add r2, r8, #0x18
	b _0213C71C
_0213C6F4:
	mov r2, r8
	b _0213C71C
_0213C6FC:
	ldr r0, [r4, #0x88]
	bl _Z17IsFieldPosInvalidPKv
	cmp r0, #0
	movne r0, r11
	bne _0213C720
	ldr r1, [r4, #0x84]
	ldr r2, [r4, #0x88]
	mov r0, r10
_0213C71C:
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
_0213C720:
	ldr r1, [sp, #0x10]
	cmp r0, r1
	movlt r0, #0
	strlt r0, [sp, #0xc]
	blt _0213C754
	cmp r0, #0x28000
	ble _0213C754
	cmp r7, #0
	beq _0213C754
	mov r0, r10
	mov r1, r4
	mov r2, #1
	bl FUN_ov132_0215215c
_0213C754:
	add r6, r6, #1
	cmp r6, #0xb
	blt _0213C668
	ldr r0, [sp, #0xc]
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	arm_func_end FUN_ov132_0213c4a8

	arm_func_start FUN_ov132_0213c76c
FUN_ov132_0213c76c: ; 0x0213C76C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x14
	mov r4, #1
	add r3, sp, #0xc
	mov r7, r0
	mov r6, r1
	mov r8, r2
	str r4, [sp]
	bl FUN_ov132_0213c4a8
	movs r4, r0
	mov r0, r7
	mov r1, r6
	beq _0213C830
	bl FUN_ov132_02146c30
	cmp r0, #0
	beq _0213C820
	mov r5, #0x11
	ldr r0, [r8, #0x4c]
	sub r1, r5, #0x12
	cmp r0, r1
	ble _0213C7D4
	ldrsh r1, [r6, #0x94]
	bl _Z10IsSameTeamii
	cmp r0, #0
	movne r5, #0x10
	bne _0213C7F8
_0213C7D4:
	ldr r0, [r6, #0x88]
	ldrb r0, [r0, #0x89]
	cmp r0, #8
	bge _0213C7F4
	mov r0, r6
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #0x33
	bne _0213C7F8
_0213C7F4:
	mov r5, #0x33
_0213C7F8:
	mov r12, #0
	add r0, sp, #0xc
	stmia sp, {r0, r12}
	mov r0, r7
	mov r1, r6
	mov r2, r5
	sub r3, r12, #1
	str r12, [sp, #8]
	bl FUN_ov132_0213dfd4
	b _0213C838
_0213C820:
	mov r0, r7
	mov r1, r6
	bl FUN_ov132_0213df14
	b _0213C838
_0213C830:
	mov r2, #0
	bl FUN_ov132_0215215c
_0213C838:
	mov r0, r4
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov132_0213c76c

	arm_func_start FUN_ov132_0213c844
FUN_ov132_0213c844: ; 0x0213C844
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x10
	mov r8, r1
	mov r9, r0
	mov r0, r8
	bl _ZN4Unit12isFieldFlag8Ev
	cmp r0, #0
	addeq sp, sp, #0x10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r0, r9
	mov r1, r8
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	mov r5, r0
	ldr r0, _0213CA54 ; =gLogicThink
	mov r1, r8
	ldr r6, [r8, #0x88]
	bl FUN_0204fb20
	mov r4, #1
	mov r0, r8
	mov r1, r4
	mov r7, #0
	bl _ZN4Unit13addFieldFlagsEt
	mov r0, r8
	bl _ZN4Unit12isFieldFlag2Ev
	cmp r0, #0
	beq _0213C910
	mov r0, r8
	bl _ZN4Unit14isActionLockedEv
	cmp r0, #0
	addne sp, sp, #0x10
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r0, r8
	bl FUN_02040aa8
	cmp r0, #0
	mov r0, r9
	mov r1, r8
	bne _0213C8E0
	bl _ZN9CUtilGame18faceUnitTowardBallEP4Unit
	b _0213C8E4
_0213C8E0:
	bl FUN_ov132_0213cad8
_0213C8E4:
	ldr r0, [r8, #0x84]
	mov r4, #0
	ldrb r3, [r0, #0x1a]
	ldrb r2, [r0, #0x1d]
	ldr r0, _0213CA58 ; =g3DFieldSprite
	mov r1, r8
	str r4, [sp]
	ldr r0, [r0]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213C910:
	ldrh r0, [r5, #0x12]
	tst r0, #8
	bne _0213C958
	ldr r1, [r8, #0x88]
	mov r0, r8
	strb r4, [r1, #0x2f]
	mov r1, #2
	bl _ZN4Unit13addFieldFlagsEt
	ldr r1, [r8, #0x84]
	ldr r0, _0213CA58 ; =g3DFieldSprite
	ldrb r3, [r1, #0x1a]
	ldrb r2, [r1, #0x1d]
	mov r1, r8
	str r7, [sp]
	ldr r0, [r0]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213C958:
	ldrb r0, [r5, #0xd]
	cmp r0, #4
	beq _0213C970
	cmp r0, #5
	addne sp, sp, #0x10
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213C970:
	mov r0, r8
	bl FUN_02040aa8
	cmp r0, #0
	ldrne r0, [r6, #8]
	cmpne r0, #0x80000000
	ldrne r0, [r6, #0xc]
	cmpne r0, #0x80000000
	beq _0213CA18
	ldrh r0, [r5, #0x12]
	tst r0, #2
	beq _0213C9AC
	mov r0, r9
	bl _ZN9CUtilGame14getBallZoneIdxEv
	cmp r0, #0
	movne r7, #0x20
_0213C9AC:
	mov r0, r9
	bl _ZN9CUtilGame14getBallZoneIdxEv
	str r0, [sp]
	mov r0, #1
	str r0, [sp, #4]
	str r0, [sp, #8]
	str r7, [sp, #0xc]
	mov r4, #0
	ldr r1, [r6, #8]
	ldr r2, [r6, #0xc]
	mov r0, r9
	mov r3, r4
	bl _ZN9CUtilGame15launchShootBallElliiiii
	add r0, r6, #8
	bl _Z18InvalidateFieldPosPv
	ldrh r0, [r5, #0x12]
	tst r0, #2
	beq _0213CA18
	mov r0, r9
	bl _ZN9CUtilGame14getBallZoneIdxEv
	cmp r0, #0
	beq _0213CA18
	mov r0, r9
	mov r1, r4
	bl _ZN9CUtilGame10setPkPhaseEi
	mov r0, r9
	bl FUN_ov132_0213be70
_0213CA18:
	mov r0, r8
	bl _ZN4Unit12isFieldFlag1Ev
	cmp r0, #0
	addeq sp, sp, #0x10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r0, [r8, #0x84]
	ldrb r0, [r0, #0x1d]
	cmp r0, #0
	addne sp, sp, #0x10
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r0, r8
	mov r1, #2
	bl _ZN4Unit13addFieldFlagsEt
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213CA54: .word gLogicThink
_0213CA58: .word g3DFieldSprite
	arm_func_end FUN_ov132_0213c844

	arm_func_start FUN_ov132_0213ca5c
FUN_ov132_0213ca5c: ; 0x0213CA5C
	stmfd sp!, {r3, lr}
	ldr r0, _0213CA78 ; =0x0209A2C0
	ldmia r0, {r3, r12}
	sub r0, r12, r2
	sub r1, r3, r1
	bl FX_Atan2Idx
	ldmfd sp!, {r3, pc}
_0213CA78: .word gBall
	arm_func_end FUN_ov132_0213ca5c

	arm_func_start FUN_ov132_0213ca7c
FUN_ov132_0213ca7c: ; 0x0213CA7C
	stmfd sp!, {r3, lr}
	bl FUN_ov132_0213ca5c
	bl _Z16AngleToDirectiont
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov132_0213ca7c

	arm_func_start _ZN9CUtilGame18faceUnitTowardBallEP4Unit
_ZN9CUtilGame18faceUnitTowardBallEP4Unit: ; 0x0213CA8C
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r1
	ldr r2, [r5, #0x84]
	mov r6, r0
	ldmia r2, {r1, r2}
	bl FUN_ov132_0213ca5c
	mov r4, r0
	mov r0, r6
	mov r1, r5
	bl _ZN9CUtilGame19isUnitActionSpecialEP4Unit
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, pc}
	ldr r1, [r5, #0x84]
	mov r0, r4
	strh r4, [r1, #0x18]
	bl _Z16AngleToDirectiont
	ldr r1, [r5, #0x84]
	strb r0, [r1, #0x1a]
	ldmfd sp!, {r4, r5, r6, pc}
	arm_func_end _ZN9CUtilGame18faceUnitTowardBallEP4Unit

	arm_func_start FUN_ov132_0213cad8
FUN_ov132_0213cad8: ; 0x0213CAD8
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r1
	ldr r1, [r5, #0x84]
	mov r6, r0
	mov r0, r5
	ldr r4, [r1]
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	mov r0, r6
	mov r2, #0
	bl _ZN9CUtilGame17getGoalNetDepthYEil
	ldr r1, [r5, #0x84]
	ldr r2, [r1, #4]
	ldr r1, [r1]
	sub r0, r0, r2
	sub r1, r4, r1
	bl FX_Atan2Idx
	ldr r1, [r5, #0x84]
	strh r0, [r1, #0x18]
	bl _Z16AngleToDirectiont
	ldr r1, [r5, #0x84]
	strb r0, [r1, #0x1a]
	ldmfd sp!, {r4, r5, r6, pc}
	arm_func_end FUN_ov132_0213cad8

	arm_func_start FUN_ov132_0213cb34
FUN_ov132_0213cb34: ; 0x0213CB34
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	ldr r7, [sp, #0x40]
	ldr r6, [sp, #0x38]
	mov r11, r0
	ldr r5, [sp, #0x3c]
	ldr r4, [sp, #0x34]
	mov r10, r1
	sub r0, r7, r6
	sub r1, r5, r4
	mov r9, r2
	mov r8, r3
	bl FX_Atan2Idx
	str r0, [sp, #4]
	mov r0, r11
	mov r1, r10
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	cmp r9, #0
	ldrne r1, [r10, #0x84]
	mov r4, r0
	ldrne r0, [r1]
	strne r0, [r9]
	ldrne r0, [r1, #4]
	mov r1, r10
	strne r0, [r9, #4]
	mov r0, r11
	bl _ZN9CUtilGame21updateUnitStrideSpeedEP4Unit
	ldr r1, [sp, #4]
	ldr r3, _0213CCC0 ; =FX_SinCosTable_
	mov r1, r1, asr #4
	mov r5, r1, lsl #1
	add r1, r5, #1
	mov r2, r1, lsl #1
	mov r1, r5, lsl #1
	mov r5, r0
	ldrsh r2, [r3, r2]
	ldrsh r0, [r3, r1]
	smull r1, r2, r5, r2
	adds r3, r1, #0x800
	smull r1, r0, r5, r0
	adc r2, r2, #0
	adds r1, r1, #0x800
	mov r6, r3, lsr #0xc
	adc r0, r0, #0
	mov r7, r1, lsr #0xc
	cmp r8, #0
	orr r6, r6, r2, lsl #20
	orr r7, r7, r0, lsl #20
	beq _0213CC10
	ldrh r0, [r4, #0x12]
	tst r0, #0x80
	bne _0213CC10
	ldr r0, [sp, #4]
	bl _Z16AngleToDirectiont
	str r0, [r8]
_0213CC10:
	ldr r12, [sp, #0x40]
	ldr r1, [sp, #0x34]
	ldr r2, [sp, #0x38]
	ldr r3, [sp, #0x3c]
	mov r0, r11
	str r12, [sp]
	bl _ZN9CUtilGame18calcExactCoordDistEllll
	cmp r5, r0
	blt _0213CC9C
	ldr r1, [sp, #0x3c]
	ldr r0, [sp, #0x40]
	str r1, [r9]
	str r0, [r9, #4]
	cmp r8, #0
	beq _0213CC84
	ldrh r0, [r4, #0x12]
	tst r0, #0x80
	bne _0213CC84
	mov r0, r10
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	ldr r1, [r10, #0x84]
	bne _0213CC74
	mov r0, #0xc000
	b _0213CC78
_0213CC74:
	mov r0, #0x4000
_0213CC78:
	strh r0, [r1, #0x18]
	bl _Z16AngleToDirectiont
	str r0, [r8]
_0213CC84:
	ldrh r0, [r4, #0x12]
	add sp, sp, #8
	tst r0, #0x10
	moveq r0, #1
	movne r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213CC9C:
	ldr r1, [sp, #0x34]
	ldr r0, [sp, #0x38]
	add r1, r1, r6
	add r0, r0, r7
	str r1, [r9]
	str r0, [r9, #4]
	mov r0, #0
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213CCC0: .word FX_SinCosTable_
	arm_func_end FUN_ov132_0213cb34

	arm_func_start _ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_
_ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_: ; 0x0213CCC4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x2c
	mov r10, r1
	ldr r4, [r10, #0x84]
	str r2, [sp, #8]
	ldr r2, [sp, #0x50]
	str r0, [sp, #4]
	str r3, [sp, #0xc]
	str r2, [sp, #0x50]
	ldmia r4, {r6, r7}
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	ldr r1, [r10, #0x88]
	str r0, [sp, #0x20]
	ldr r0, [sp, #0x50]
	ldrb r9, [r1, #0x84]
	cmp r0, #0
	strne r9, [r0]
	ldr r0, [sp, #8]
	cmp r0, #0
	ldrne r2, [r10, #0x84]
	ldrne r1, [r2]
	strne r1, [r0]
	ldrne r1, [r2, #4]
	strne r1, [r0, #4]
	ldr r0, [r10, #0x88]
	ldr r0, [r0, #0x10]
	str r0, [sp, #0x1c]
	cmp r0, #0
	movlt r0, #0
	strlt r0, [sp, #0x1c]
	mov r0, #0
	ldr r8, [sp, #0x1c]
	str r0, [sp, #0x14]
_0213CD48:
	ldr r1, [r10, #0x88]
	ldrsh r0, [r1, #0x86]
	cmp r9, r0
	addne r0, r1, r9, lsl #3
	ldmeqia r1, {r4, r5}
	ldrne r4, [r0, #0x34]
	ldrne r5, [r0, #0x38]
	cmp r4, r6
	cmpeq r5, r7
	ldreq r0, [r10, #0x84]
	ldreqh r0, [r0, #0x18]
	streq r0, [sp, #0x18]
	beq _0213CD8C
	sub r0, r5, r7
	sub r1, r4, r6
	bl FX_Atan2Idx
	str r0, [sp, #0x18]
_0213CD8C:
	ldr r0, [sp, #4]
	str r5, [sp]
	mov r1, r6
	mov r2, r7
	mov r3, r4
	bl _ZN9CUtilGame18calcExactCoordDistEllll
	mov r11, r0
	ldr r0, [sp, #4]
	ldr r2, [sp, #0x18]
	mov r1, r10
	mov r3, r8
	bl _ZN9CUtilGame17applyUnitTurnCostEP4Unitil
	cmp r0, #0
	ble _0213CDE8
	ldr r1, [sp, #0x20]
	sub r8, r8, r0
	ldrh r1, [r1, #0x12]
	tst r1, #0x200
	ldreq r1, [sp, #0x1c]
	subeq r0, r1, r0
	streq r0, [sp, #0x1c]
	moveq r0, #1
	streq r0, [sp, #0x14]
_0213CDE8:
	cmp r11, r8
	bgt _0213CE78
	ldr r1, [r10, #0x88]
	ldrsh r0, [r1, #0x86]
	cmp r9, r0
	bne _0213CE54
	ldr r0, [sp, #8]
	stmia r0, {r4, r5}
	ldr r0, [sp, #0x50]
	cmp r0, #0
	strne r9, [r0]
	ldr r0, [sp, #0xc]
	cmp r0, #0
	beq _0213CE40
	ldr r0, [sp, #0x20]
	ldrh r0, [r0, #0x12]
	tst r0, #0x80
	bne _0213CE40
	ldr r0, [sp, #0x18]
	bl _Z16AngleToDirectiont
	ldr r1, [sp, #0xc]
	str r0, [r1]
_0213CE40:
	ldr r1, [r10, #0x88]
	mov r0, #0
	str r0, [r1, #0x14]
	add sp, sp, #0x2c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213CE54:
	cmp r8, r11
	ble _0213CE78
	ldrb r0, [r1, #0x85]
	add r9, r9, #1
	cmp r9, r0
	sublt r8, r8, r11
	movlt r6, r4
	movlt r7, r5
	blt _0213CD48
_0213CE78:
	ldr r0, [sp, #0x14]
	cmp r0, #0
	bne _0213CE94
	ldr r0, [sp, #4]
	mov r1, r10
	bl _ZN9CUtilGame24calcAcceleratedUnitSpeedEP4Unit
	str r0, [sp, #0x1c]
_0213CE94:
	ldr r0, [sp, #4]
	ldr r2, [sp, #0x1c]
	mov r1, r10
	bl _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
	ldr r0, [sp, #0x50]
	ldr r2, _0213D0EC ; =FX_SinCosTable_
	cmp r0, #0
	strne r9, [r0]
	ldr r0, [sp, #0x18]
	mov r0, r0, asr #4
	mov r0, r0, lsl #1
	add r1, r0, #1
	mov r3, r1, lsl #1
	mov r1, r0, lsl #1
	ldrsh r3, [r2, r3]
	ldrsh r2, [r2, r1]
	ldr r1, [sp, #0x1c]
	ldr r0, [sp, #0x20]
	smull r11, r3, r1, r3
	mov r12, r1
	smull r2, r1, r12, r2
	adds r12, r11, #0x800
	adc r11, r3, #0
	mov r3, r12, lsr #0xc
	adds r2, r2, #0x800
	orr r3, r3, r11, lsl #20
	ldrh r0, [r0, #0x12]
	adc r1, r1, #0
	mov r11, r2, lsr #0xc
	str r3, [sp, #0x10]
	tst r0, #0x80
	orr r11, r11, r1, lsl #20
	bne _0213CF50
	ldr r0, [sp, #0xc]
	ldr r1, [r10, #0x84]
	cmp r0, #0
	ldr r0, [sp, #0x18]
	strh r0, [r1, #0x18]
	beq _0213CF50
	ldr r0, [sp, #0x20]
	ldrh r0, [r0, #0x12]
	tst r0, #0x80
	bne _0213CF50
	ldr r0, [sp, #0x18]
	bl _Z16AngleToDirectiont
	ldr r1, [sp, #0xc]
	str r0, [r1]
_0213CF50:
	mov r0, r10
	bl _Z18GetOpponentTeamIdxP4Unit
	mov r1, r0
	ldr r0, [sp, #4]
	bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
	cmp r0, #0
	beq _0213D068
	ldr r0, [sp, #0x10]
	add r1, r7, r11
	add r0, r6, r0
	str r0, [sp, #0x24]
	mov r0, r10
	str r1, [sp, #0x28]
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	ldr r0, [sp, #4]
	add r2, sp, #0x24
	bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
	cmp r0, #0
	beq _0213D068
	mov r0, r10
	bl _Z20GetOpponentPitchSideP4Unit
	ldr r6, _0213D0F0 ; =0x0209A83C
	cmp r0, #0
	ldrne r6, _0213D0F4 ; =0x0209A82C
	ldr r5, [sp, #0x24]
	ldr r4, [r6]
	ldmib r6, {r1, r3}
	ldr r2, [sp, #0x28]
	ldr r0, [r6, #0xc]
	sub r7, r5, r4
	sub r3, r3, r5
	sub r1, r2, r1
	cmp r7, r3
	sub r0, r0, r2
	cmplt r7, r1
	cmplt r7, r0
	bge _0213CFFC
	sub r1, r4, #1
_0213CFEC:
	ldr r0, [sp, #8]
	str r1, [r0]
	ldr r1, [sp, #0x28]
	b _0213D058
_0213CFFC:
	cmp r3, r7
	cmplt r3, r1
	cmplt r3, r0
	bge _0213D018
	ldr r0, [r6, #8]
	add r1, r0, #1
	b _0213CFEC
_0213D018:
	cmp r1, r7
	cmplt r1, r3
	cmplt r1, r0
	bge _0213D040
	ldr r1, [sp, #0x24]
	ldr r0, [sp, #8]
	str r1, [r0]
	ldr r0, [r6, #4]
	sub r1, r0, #1
	b _0213D054
_0213D040:
	ldr r1, [sp, #0x24]
	ldr r0, [sp, #8]
	str r1, [r0]
	ldr r0, [r6, #0xc]
	add r1, r0, #1
_0213D054:
	ldr r0, [sp, #8]
_0213D058:
	str r1, [r0, #4]
	add sp, sp, #0x2c
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D068:
	ldr r0, [sp, #4]
	mov r1, r6
	mov r2, r7
	mov r3, r4
	str r5, [sp]
	bl _ZN9CUtilGame18calcExactCoordDistEllll
	cmp r8, r0
	blt _0213D0C8
	ldr r0, [sp, #8]
	mov r1, #0
	stmia r0, {r4, r5}
	ldr r0, [r10, #0x88]
	ldrb r0, [r0, #0x85]
	cmp r9, r0
	blt _0213D0B4
	ldr r0, [sp, #0x20]
	ldrh r0, [r0, #0x12]
	tst r0, #0x10
	moveq r1, #1
_0213D0B4:
	mov r0, #1
	cmp r1, #0
	add sp, sp, #0x2c
	moveq r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D0C8:
	ldr r0, [sp, #0x10]
	add r1, r7, r11
	add r2, r6, r0
	ldr r0, [sp, #8]
	str r2, [r0]
	str r1, [r0, #4]
	mov r0, #0
	add sp, sp, #0x2c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D0EC: .word FX_SinCosTable_
_0213D0F0: .word gGoalAreaHome
_0213D0F4: .word gGoalAreaAway
	arm_func_end _ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_

	arm_func_start FUN_ov132_0213d0f8
FUN_ov132_0213d0f8: ; 0x0213D0F8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	mov r7, #0
	mov r5, r2
	mov r2, r7
	mov r8, r0
	mov r6, r1
	mov r4, r3
	bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
	mov r11, r0
	mov r0, #0x7b
	umull r3, r2, r11, r0
	mov r1, r11, asr #0x1f
	mla r2, r1, r0, r2
	adds r3, r3, #0x800
	adc r1, r2, #0
	mov r9, r3, lsr #0xc
	orr r9, r9, r1, lsl #20
	mov r0, r8
	mov r1, r6
	mov r10, #0x800
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	str r0, [sp, #4]
	ldr r2, [r6, #0x84]
	mov r0, r8
	ldr r1, [r6, #0x88]
	ldrh r8, [r2, #0x18]
	ldr r2, [r1, #0x10]
	mov r1, r6
	sub r2, r2, r9
	bl _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
	ldr r2, [r6, #0x88]
	ldr r0, [r2, #0x10]
	cmp r0, #0
	bgt _0213D1C0
	str r7, [r2, #0x10]
	ldr r0, [r6, #0x88]
	ldr r1, [sp, #0x30]
	str r7, [r0, #0x18]
	ldr r3, [r6, #0x84]
	add sp, sp, #8
	ldr r2, [r3]
	mov r0, #1
	str r2, [r5]
	ldr r2, [r3, #4]
	str r2, [r5, #4]
	ldr r2, [r6, #0x88]
	ldrb r2, [r2, #0x85]
	str r2, [r1]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D1C0:
	mov r0, r8, asr #4
	mov r1, r0, lsl #1
	rsb r0, r9, #0
	str r0, [r2, #0x18]
	add r2, r1, #1
	ldr r0, [r6, #0x88]
	ldr r3, _0213D2B8 ; =FX_SinCosTable_
	mov r2, r2, lsl #1
	mov r1, r1, lsl #1
	ldrsh r2, [r3, r2]
	ldr r9, [r0, #0x10]
	ldrsh r0, [r3, r1]
	smull r1, r12, r9, r2
	adds r1, r1, r10
	smull r3, r2, r9, r0
	adc r0, r12, r7
	adds r3, r3, r10
	mov r10, r1, lsr #0xc
	adc r1, r2, r7
	mov r7, r3, lsr #0xc
	cmp r4, #0
	orr r10, r10, r0, lsl #20
	orr r7, r7, r1, lsl #20
	beq _0213D23C
	ldr r0, [sp, #4]
	ldrh r0, [r0, #0x12]
	tst r0, #0x80
	bne _0213D23C
	mov r0, r8
	bl _Z16AngleToDirectiont
	str r0, [r4]
_0213D23C:
	ldr r1, [r6, #0x84]
	mov r0, r6
	ldr r2, [r1]
	mov r1, #4
	add r2, r10, r2
	str r2, [r5]
	ldr r2, [r6, #0x84]
	ldr r2, [r2, #4]
	add r2, r7, r2
	str r2, [r5, #4]
	bl _ZN4Unit13addFieldFlagsEt
	ldr r0, _0213D2BC ; =0x000004CD
	mov r1, r11, asr #0x1f
	umull r3, r2, r11, r0
	adds r3, r3, #0x800
	mla r2, r1, r0, r2
	adc r0, r2, #0
	mov r1, r3, lsr #0xc
	orr r1, r1, r0, lsl #20
	cmp r9, r1
	mov r2, #0
	bge _0213D2AC
	ldr r0, _0213D2C0 ; =g3DFieldSprite
	str r2, [sp]
	ldr r0, [r0]
	ldr r3, [r4]
	mov r1, r6
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
_0213D2AC:
	mov r0, #0
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D2B8: .word FX_SinCosTable_
_0213D2BC: .word 0x000004CD
_0213D2C0: .word g3DFieldSprite
	arm_func_end FUN_ov132_0213d0f8

	arm_func_start FUN_ov132_0213d2c4
FUN_ov132_0213d2c4: ; 0x0213D2C4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x44
	mov r9, r1
	ldr r5, [r9, #0x88]
	mov r4, #0
	str r4, [r5, #0x18]
	str r3, [sp, #0x14]
	mov r10, r0
	mov r8, r2
	ldr r7, [sp, #0x68]
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	str r0, [sp, #0x38]
	ldr r0, [sp, #0x14]
	ldr r1, [r9, #0x84]
	cmp r0, #0
	ldr r0, [r1]
	str r0, [sp, #0x34]
	ldr r0, [r1, #4]
	ldrneb r1, [r1, #0x1a]
	str r0, [sp, #0x30]
	ldrne r0, [sp, #0x14]
	strne r1, [r0]
	ldr r0, [r9, #0x88]
	cmp r7, #0
	ldrb r0, [r0, #0x84]
	strne r0, [r7]
	cmp r8, #0
	ldrne r1, [r9, #0x84]
	str r0, [sp, #0x28]
	ldrne r0, [r1]
	strne r0, [r8]
	ldrne r0, [r1, #4]
	strne r0, [r8, #4]
	ldr r0, [r9, #0x84]
	ldrb r0, [r0, #0x1d]
	cmp r0, #8
	addeq sp, sp, #0x44
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r9
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #0x2d
	addeq sp, sp, #0x44
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r9
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #0x2b
	mov r0, r9
	bne _0213D3B4
	mov r1, #0x10
	bl _ZN4Unit16removeFieldFlagsEt
	ldr r3, [sp, #0x14]
	mov r0, r10
	mov r1, r9
	mov r2, r8
	str r7, [sp]
	bl FUN_ov132_0213d0f8
	add sp, sp, #0x44
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D3B4:
	bl _ZN4Unit9isStunnedEv
	cmp r0, #0
	beq _0213D434
	ldr r1, [sp, #0x38]
	mov r0, r10
	bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
	cmp r0, #0
	bne _0213D3E4
	mov r0, r9
	bl _ZN4Unit13isFieldFlag20Ev
	cmp r0, #0
	beq _0213D434
_0213D3E4:
	mov r0, r9
	bl _ZN4Unit14getThinkActionEv
	mov r1, r0
	mov r0, r10
	bl FUN_ov132_02142dd0
	cmp r0, #0
	bne _0213D434
	mov r0, r9
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	bne _0213D434
	ldr r3, [sp, #0x14]
	mov r0, r10
	mov r1, r9
	mov r2, r8
	str r7, [sp]
	bl FUN_ov132_0213d0f8
	add sp, sp, #0x44
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D434:
	ldr r0, [sp, #0x38]
	ldrh r0, [r0, #0x12]
	tst r0, #1
	beq _0213D490
	mov r0, r9
	bl _ZN4Unit12isFieldFlag4Ev
	cmp r0, #0
	beq _0213D490
	ldr r1, [r9, #0x84]
	ldrb r0, [r1, #0x1d]
	cmp r0, #0
	bne _0213D490
	ldr r0, [r1]
	cmp r7, #0
	str r0, [r8]
	ldr r0, [r1, #4]
	add sp, sp, #0x44
	str r0, [r8, #4]
	ldrne r0, [r9, #0x88]
	ldrneb r0, [r0, #0x84]
	strne r0, [r7]
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D490:
	ldr r0, [sp, #0x38]
	ldrh r0, [r0, #0x12]
	tst r0, #4
	beq _0213D4E4
	ldr r2, [sp, #0x38]
	mov r0, r10
	mov r1, r9
	mov r3, r8
	bl FUN_ov132_0214cbac
	cmp r0, #0
	ldrne r1, [r9, #0x88]
	ldrne r0, [r8]
	strne r0, [r1]
	ldrne r0, [r8, #4]
	strne r0, [r1, #4]
	bne _0213D4D8
	mov r0, r8
	bl _Z18InvalidateFieldPosPv
_0213D4D8:
	ldr r11, [r8]
	ldr r4, [r8, #4]
	b _0213D528
_0213D4E4:
	mov r0, r9
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	beq _0213D51C
	ldr r2, [sp, #0x38]
	mov r0, r10
	mov r1, r9
	mov r3, r8
	bl FUN_ov132_0214cbac
	cmp r0, #0
	bne _0213D518
	mov r0, r8
	bl _Z18InvalidateFieldPosPv
_0213D518:
	b _0213D4D8
_0213D51C:
	ldr r0, [r9, #0x88]
	ldr r11, [r0]
	ldr r4, [r0, #4]
_0213D528:
	ldr r0, [sp, #0x38]
	ldrh r0, [r0, #0x12]
	tst r0, #0x100
	beq _0213D5A4
	mov r0, r9
	bl _ZN4Unit12isFieldFlag4Ev
	cmp r0, #0
	bne _0213D5A4
	mov r0, r10
	mov r1, r9
	mov r2, r8
	bl FUN_ov132_02142c0c
	cmp r0, #0
	beq _0213D5A4
	ldr r1, [r9, #0x84]
	mov r0, r10
	ldr r2, [r1, #4]
	ldr r1, [r1]
	bl FUN_ov132_0213ca7c
	mov r4, #0
	mov r3, r0
	ldr r0, [sp, #0x38]
	str r4, [sp]
	ldr r1, _0213DCE8 ; =g3DFieldSprite
	ldrb r2, [r0, #0xa]
	ldr r0, [r1]
	mov r1, r9
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x44
	mov r0, r4
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D5A4:
	mov r0, r9
	mov r1, #4
	bl _ZN4Unit13addFieldFlagsEt
	cmp r11, #0x80000000
	beq _0213D5C0
	cmp r4, #0x80000000
	bne _0213D618
_0213D5C0:
	ldr r2, [r9, #0x84]
	mov r0, r9
	ldr r1, [r2]
	mov r4, #0
	str r1, [r8]
	ldr r1, [r2, #4]
	str r1, [r8, #4]
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	beq _0213D5F4
	mov r0, r10
	mov r1, r9
	bl _ZN9CUtilGame16stopUnitMovementEP4Unit
_0213D5F4:
	cmp r7, #0
	ldrne r0, [r9, #0x88]
	add sp, sp, #0x44
	ldrneb r0, [r0, #0x84]
	strne r0, [r7]
	ldr r0, [r9, #0x88]
	str r4, [r0, #0x10]
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D618:
	mov r2, #0x28000
	mov r0, r11
	mov r1, r4
	mov r3, r2
	bl FUN_020407d0
	cmp r0, #0
	bne _0213D680
	mov r0, r9
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	bne _0213D680
	ldr r2, [r9, #0x84]
	cmp r7, #0
	ldr r1, [r2]
	mov r0, #0
	str r1, [r8]
	ldr r1, [r2, #4]
	add sp, sp, #0x44
	str r1, [r8, #4]
	ldrne r1, [r9, #0x88]
	ldrneb r1, [r1, #0x84]
	strne r1, [r7]
	ldr r1, [r9, #0x88]
	str r0, [r1, #0x10]
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D680:
	ldr r0, [sp, #0x38]
	ldrh r0, [r0, #0x12]
	tst r0, #0x20
	beq _0213D730
	mov r0, r10
	mov r1, r9
	bl _ZN9CUtilGame16isUnitStaminaLowEP4Unit
	cmp r0, #0
	bne _0213D730
	ldr r0, [r9, #0x88]
	ldrsh r0, [r0, #0x28]
	cmp r0, #0
	ble _0213D730
	ldr r0, [sp, #0x34]
	cmp r11, r0
	bne _0213D6CC
	ldr r0, [sp, #0x30]
	cmp r4, r0
	beq _0213D730
_0213D6CC:
	mov r0, r9
	bl _ZN4Unit13isFieldFlag10Ev
	cmp r0, #0
	bne _0213D730
	mov r0, r10
	mov r1, r9
	mov r2, #1
	bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
	mov r6, r0
	ldr r2, [r9, #0x88]
	mov r0, r10
	ldrsh r5, [r2, #0x28]
	mov r1, r9
	bl FUN_ov132_021440ac
	mul r1, r6, r5
	cmp r1, r0
	blt _0213D71C
	mov r0, r9
	mov r1, #0x10
	bl _ZN4Unit13addFieldFlagsEt
_0213D71C:
	ldr r1, [r9, #0x88]
	ldrsh r0, [r1, #0x28]
	sub r0, r0, #1
	strh r0, [r1, #0x28]
	b _0213D76C
_0213D730:
	mov r0, r9
	bl _ZN4Unit13isFieldFlag10Ev
	cmp r0, #0
	beq _0213D76C
	ldr r0, [sp, #0x34]
	cmp r11, r0
	ldreq r0, [sp, #0x30]
	cmpeq r4, r0
	bne _0213D76C
	mov r0, r9
	mov r1, #0x10
	bl _ZN4Unit16removeFieldFlagsEt
	ldr r1, [r9, #0x88]
	mov r0, #0
	str r0, [r1, #0x10]
_0213D76C:
	mov r0, r9
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	beq _0213D79C
	ldr r3, [sp, #0x14]
	mov r0, r10
	mov r1, r9
	mov r2, r8
	str r7, [sp]
	bl _ZN9CUtilGame17stepUnitAlongPathEP4UnitP8FieldPosPiS4_
	add sp, sp, #0x44
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D79C:
	ldr r0, [sp, #0x30]
	cmp r4, r0
	ldreq r0, [sp, #0x34]
	cmpeq r11, r0
	ldreq r1, [r9, #0x88]
	moveq r0, #0
	streq r0, [r1, #0x10]
	addeq sp, sp, #0x44
	moveq r0, #1
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r2, [r9, #0x84]
	ldrb r0, [r2, #0x1d]
	cmp r0, #9
	bne _0213D80C
	ldr r0, [sp, #0x34]
	str r7, [sp]
	str r0, [sp, #4]
	ldr r0, [sp, #0x30]
	ldr r3, [sp, #0x14]
	str r0, [sp, #8]
	str r11, [sp, #0xc]
	mov r0, r10
	mov r1, r9
	mov r2, r8
	str r4, [sp, #0x10]
	bl FUN_ov132_0213cb34
	add sp, sp, #0x44
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213D80C:
	ldrh r2, [r2, #0x18]
	ldr r0, [sp, #0x30]
	ldr r1, [sp, #0x34]
	sub r0, r4, r0
	sub r1, r11, r1
	str r2, [sp, #0x20]
	mov r5, #0
	bl FX_Atan2Idx
	str r0, [sp, #0x1c]
	mov r2, r5
	mov r0, r10
	mov r1, r9
	bl _ZN9CUtilGame20calcUnitMaxMoveSpeedEP4Uniti
	ldr r1, [r9, #0x88]
	str r0, [sp, #0x18]
	ldr r5, [r1, #0x10]
	mov r0, r10
	mov r1, r9
	bl _ZN9CUtilGame24calcAcceleratedUnitSpeedEP4Unit
	sub r6, r0, r5
	ldr r1, [sp, #0x18]
	mov r0, r10
	bl _ZN9CUtilGame17calcUnitAccelStepEl
	cmp r6, r0
	bge _0213D880
	ldr r1, [sp, #0x18]
	mov r0, r10
	bl _ZN9CUtilGame17calcUnitAccelStepEl
	mov r6, r0
_0213D880:
	ldr r0, [sp, #0x18]
	ldr r1, [sp, #0x1c]
	cmp r6, r0
	movgt r6, r0
	ldr r0, [sp, #0x20]
	ldr r2, _0213DCEC ; =0x0000038E
	bl _Z18IsAngleWithinRangettt
	cmp r0, #0
	bne _0213D8B4
	ldr r0, [r9, #0x84]
	ldrb r0, [r0, #0x1d]
	cmp r0, #7
	bne _0213D8D8
_0213D8B4:
	ldr r0, [sp, #0x1c]
	str r0, [sp, #0x24]
	ldr r0, [r9, #0x88]
	ldr r0, [r0, #0x10]
	add r5, r6, r0
	ldr r0, [sp, #0x18]
	cmp r5, r0
	movgt r5, r0
	b _0213D9F8
_0213D8D8:
	ldr r0, [r9, #0x88]
	ldr r12, _0213DCF0 ; =FX_SinCosTable_
	ldr r5, [r0, #0x10]
	ldr r0, [sp, #0x18]
	add r1, r5, r6
	cmp r1, r0
	subgt r5, r0, r6
	ldr r0, [sp, #0x20]
	cmp r5, #0
	mov r0, r0, asr #4
	mov r0, r0, lsl #1
	add r1, r0, #1
	mov r2, r1, lsl #1
	mov r1, r0, lsl #1
	movle r5, r6, asr #4
	ldrsh r2, [r12, r2]
	ldrsh r1, [r12, r1]
	suble r6, r6, r6, asr #4
	smull r3, r2, r5, r2
	ldr r0, [sp, #0x1c]
	cmp r6, #0
	movle r6, #0
	adds r3, r3, #0x800
	mov r0, r0, asr #4
	smull r1, lr, r5, r1
	adc r2, r2, #0
	mov r3, r3, lsr #0xc
	adds r1, r1, #0x800
	orr r3, r3, r2, lsl #20
	mov r0, r0, lsl #1
	adc r2, lr, #0
	mov r1, r1, lsr #0xc
	orr r1, r1, r2, lsl #20
	add r2, r0, #1
	mov r2, r2, lsl #1
	mov r0, r0, lsl #1
	ldrsh r2, [r12, r2]
	ldrsh r0, [r12, r0]
	smull r12, r5, r6, r2
	smull r2, r0, r6, r0
	adds r6, r12, #0x800
	adc r5, r5, #0
	adds r2, r2, #0x800
	mov r6, r6, lsr #0xc
	orr r6, r6, r5, lsl #20
	adc r0, r0, #0
	mov r2, r2, lsr #0xc
	orr r2, r2, r0, lsl #20
	add r5, r3, r6
	add r6, r1, r2
	mov r0, r6
	mov r1, r5
	bl FX_Atan2Idx
	cmp r5, #0
	rsblt r5, r5, #0
	cmp r6, #0
	rsblt r6, r6, #0
	smull r3, r2, r6, r6
	adds r3, r3, #0x800
	str r0, [sp, #0x24]
	smull r1, r0, r5, r5
	adc r2, r2, #0
	adds r1, r1, #0x800
	mov r3, r3, lsr #0xc
	orr r3, r3, r2, lsl #20
	adc r0, r0, #0
	mov r1, r1, lsr #0xc
	orr r1, r1, r0, lsl #20
	mov r0, r3, asr #4
	add r0, r0, r1, asr #4
	bl FX_Sqrt
	mov r5, r0, lsl #2
_0213D9F8:
	ldr r0, [sp, #0x18]
	ldr r1, [sp, #0x34]
	cmp r5, r0
	movgt r5, r0
	ldr r2, [sp, #0x30]
	str r4, [sp]
	mov r0, r10
	mov r3, r11
	bl _ZN9CUtilGame18calcExactCoordDistEllll
	str r0, [sp, #0x2c]
	ldr r0, [sp, #0x24]
	ldr r1, [sp, #0x1c]
	bl FUN_020403d4
	ldr r1, [r9, #0x84]
	ldrb r1, [r1, #0x1d]
	cmp r1, #7
	ldrne r1, [sp, #0x2c]
	cmpne r1, r5, lsl #2
	bge _0213DA94
	rsb r2, r0, #0
	cmp r0, #0
	ldr r1, _0213DCF4 ; =0x00000AAA
	movge r2, r0
	cmp r2, r1
	ble _0213DA94
	cmp r0, #0
	mov r0, r5, asr #2
	add r5, r0, r0, lsl #1
	ble _0213DA7C
	ldr r0, [sp, #0x24]
	add r0, r0, #0x31c
	add r0, r0, #0x400
	b _0213DA88
_0213DA7C:
	ldr r0, [sp, #0x24]
	add r0, r0, #0xe4
	add r0, r0, #0xf800
_0213DA88:
	mov r0, r0, lsl #0x10
	mov r0, r0, lsr #0x10
	str r0, [sp, #0x24]
_0213DA94:
	mov r0, r10
	mov r1, r9
	mov r2, r5
	bl _ZN9CUtilGame16setUnitMoveSpeedEP4Unitl
	ldr r1, [r9, #0x84]
	ldr r0, [sp, #0x24]
	cmp r7, #0
	strh r0, [r1, #0x18]
	ldrne r0, [sp, #0x28]
	ldr r3, _0213DCF0 ; =FX_SinCosTable_
	strne r0, [r7]
	ldr r0, [sp, #0x24]
	mov r0, r0, asr #4
	mov r0, r0, lsl #1
	add r1, r0, #1
	mov r2, r1, lsl #1
	mov r1, r0, lsl #1
	ldrsh r2, [r3, r2]
	ldrsh r1, [r3, r1]
	mov r0, r9
	smull r3, r2, r5, r2
	adds r3, r3, #0x800
	adc r2, r2, #0
	mov r7, r3, lsr #0xc
	orr r7, r7, r2, lsl #20
	smull r2, r1, r5, r1
	adds r2, r2, #0x800
	adc r1, r1, #0
	mov r6, r2, lsr #0xc
	orr r6, r6, r1, lsl #20
	bl _Z18GetOpponentTeamIdxP4Unit
	mov r1, r0
	mov r0, r10
	bl _ZN9CUtilGame24isPkKeeperGuaranteedSaveEi
	cmp r0, #0
	beq _0213DC1C
	ldr r0, [sp, #0x34]
	add r0, r0, r7
	str r0, [sp, #0x3c]
	ldr r0, [sp, #0x30]
	add r0, r0, r6
	str r0, [sp, #0x40]
	mov r0, r9
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	mov r0, r10
	add r2, sp, #0x3c
	bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
	cmp r0, #0
	beq _0213DC1C
	mov r0, r9
	bl _Z20GetOpponentPitchSideP4Unit
	ldr r6, _0213DCF8 ; =0x0209A83C
	cmp r0, #0
	ldrne r6, _0213DCFC ; =0x0209A82C
	ldr r5, [sp, #0x3c]
	ldr r4, [r6]
	ldmib r6, {r1, r3}
	ldr r2, [sp, #0x40]
	ldr r0, [r6, #0xc]
	sub r7, r5, r4
	sub r3, r3, r5
	sub r1, r2, r1
	cmp r7, r3
	sub r0, r0, r2
	cmplt r7, r1
	cmplt r7, r0
	sublt r0, r4, #1
	strlt r0, [r8]
	ldrlt r0, [sp, #0x40]
	strlt r0, [r8, #4]
	blt _0213DC10
	cmp r3, r7
	cmplt r3, r1
	cmplt r3, r0
	bge _0213DBD8
	ldr r0, [r6, #8]
	add r0, r0, #1
	str r0, [r8]
	ldr r0, [sp, #0x40]
	b _0213DC0C
_0213DBD8:
	cmp r1, r7
	cmplt r1, r3
	cmplt r1, r0
	ldrge r0, [sp, #0x3c]
	strge r0, [r8]
	ldrge r0, [r6, #0xc]
	addge r0, r0, #1
	strge r0, [r8, #4]
	bge _0213DC10
	ldr r0, [sp, #0x3c]
	str r0, [r8]
	ldr r0, [r6, #4]
	sub r0, r0, #1
_0213DC0C:
	str r0, [r8, #4]
_0213DC10:
	add sp, sp, #0x44
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213DC1C:
	ldr r0, [sp, #0x2c]
	cmp r5, r0
	blt _0213DC98
	ldr r0, [sp, #0x14]
	str r11, [r8]
	str r4, [r8, #4]
	cmp r0, #0
	beq _0213DC5C
	ldr r0, [sp, #0x38]
	ldrh r0, [r0, #0x12]
	tst r0, #0x80
	bne _0213DC5C
	ldr r0, [sp, #0x1c]
	bl _Z16AngleToDirectiont
	ldr r1, [sp, #0x14]
	str r0, [r1]
_0213DC5C:
	ldr r0, [r9, #0x88]
	mov r2, #0
	ldrb r1, [r0, #0x85]
	ldr r0, [sp, #0x28]
	cmp r0, r1
	blt _0213DC84
	ldr r0, [sp, #0x38]
	ldrh r0, [r0, #0x12]
	tst r0, #0x10
	moveq r2, #1
_0213DC84:
	mov r0, #1
	cmp r2, #0
	add sp, sp, #0x44
	moveq r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213DC98:
	ldr r0, [sp, #0x14]
	cmp r0, #0
	beq _0213DCC4
	ldr r0, [sp, #0x38]
	ldrh r0, [r0, #0x12]
	tst r0, #0x80
	bne _0213DCC4
	ldr r0, [sp, #0x24]
	bl _Z16AngleToDirectiont
	ldr r1, [sp, #0x14]
	str r0, [r1]
_0213DCC4:
	ldr r0, [sp, #0x34]
	add r1, r0, r7
	ldr r0, [sp, #0x30]
	str r1, [r8]
	add r0, r0, r6
	str r0, [r8, #4]
	mov r0, #0
	add sp, sp, #0x44
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213DCE8: .word g3DFieldSprite
_0213DCEC: .word 0x0000038E
_0213DCF0: .word FX_SinCosTable_
_0213DCF4: .word 0x00000AAA
_0213DCF8: .word gGoalAreaHome
_0213DCFC: .word gGoalAreaAway
	arm_func_end FUN_ov132_0213d2c4

	arm_func_start FUN_ov132_0213dd00
FUN_ov132_0213dd00: ; 0x0213DD00
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x14
	mov r7, r1
	mov r8, r0
	mov r0, r7
	ldr r9, _0213DF10 ; =g3DFieldSprite
	mov r4, #0
	bl _ZN4Unit12isFieldFlag8Ev
	cmp r0, #0
	addne sp, sp, #0x14
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, pc}
	add r6, sp, #0xc
	mov r0, r6
	bl _Z18InvalidateFieldPosPv
	mov r0, r8
	mov r1, r7
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	mov r5, r0
	mov r0, r8
	mov r1, r5
	bl _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
	add r1, sp, #4
	str r1, [sp]
	mov r2, r6
	mov r0, r8
	mov r1, r7
	add r3, sp, #8
	bl FUN_ov132_0213d2c4
	cmp r0, #0
	mov r6, #1
	ldr r2, [r7, #0x84]
	ldr r1, [sp, #0x10]
	ldr r0, [sp, #0xc]
	moveq r6, r4
	stmia r2, {r0, r1}
	ldrh r0, [r5, #0x12]
	tst r0, #0x80
	ldrne r0, [r7, #0x84]
	ldrneb r0, [r0, #0x1a]
	strne r0, [sp, #8]
	bne _0213DDB8
	ldr r1, [sp, #8]
	mov r0, r7
	and r1, r1, #7
	mov r2, #0
	bl _ZN4Unit12setDirectionEhi
_0213DDB8:
	ldr r1, [sp, #4]
	ldr r0, [r7, #0x88]
	cmp r6, #0
	strb r1, [r0, #0x84]
	beq _0213DDEC
	mov r0, r7
	mov r1, #8
	bl _ZN4Unit13addFieldFlagsEt
	ldrsh r0, [r5]
	cmp r0, #0xa
	bne _0213DDEC
	mov r0, r7
	bl _ZN4Unit14clearWaypointsEv
_0213DDEC:
	cmp r6, #0
	beq _0213DE3C
	ldrh r0, [r5, #0x12]
	tst r0, #0x10
	bne _0213DE3C
	tst r0, #8
	beq _0213DE1C
	mov r0, r8
	mov r1, r7
	bl FUN_ov132_0213c844
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0213DE1C:
	str r4, [sp]
	ldrb r2, [r5, #0xa]
	ldr r0, [r9]
	ldr r3, [sp, #8]
	mov r1, r7
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0213DE3C:
	ldr r0, [r7, #0x84]
	ldrb r0, [r0, #0x1d]
	cmp r0, #2
	cmpne r0, #3
	cmpne r0, #8
	bne _0213DE78
	ldr r0, [r7, #0x84]
	mov r1, r7
	ldrb r2, [r0, #0x1d]
	str r4, [sp]
	ldr r0, [r9]
	ldr r3, [sp, #8]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0213DE78:
	mov r0, r7
	bl _ZN4Unit12isFieldFlag4Ev
	cmp r0, #0
	bne _0213DEA8
	str r4, [sp]
	ldrb r2, [r5, #0xa]
	ldr r0, [r9]
	ldr r3, [sp, #8]
	mov r1, r7
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0213DEA8:
	ldrb r0, [r5, #0xb]
	cmp r0, #9
	bne _0213DECC
	mov r0, r7
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	streq r4, [sp, #8]
	movne r0, #4
	strne r0, [sp, #8]
_0213DECC:
	cmp r6, #0
	str r4, [sp]
	bne _0213DEF4
	ldrb r2, [r5, #0xb]
	ldr r0, [r9]
	ldr r3, [sp, #8]
	mov r1, r7
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0213DEF4:
	ldrb r2, [r5, #0xa]
	ldr r0, [r9]
	ldr r3, [sp, #8]
	mov r1, r7
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0213DF10: .word g3DFieldSprite
	arm_func_end FUN_ov132_0213dd00

	arm_func_start FUN_ov132_0213df14
FUN_ov132_0213df14: ; 0x0213DF14
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #0xc
	mov r5, r1
	mov r6, r0
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	mov r4, r0
	mov r0, r5
	bl _ZN4Unit13isFieldFlag20Ev
	mov r0, r5
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	ldreqsh r0, [r4]
	cmpeq r0, #0xa
	bne _0213DF78
	mov r12, #0
	str r12, [sp]
	mov r2, #2
	str r12, [sp, #4]
	mov r0, r6
	mov r1, r5
	sub r3, r2, #3
	str r12, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0213DF78:
	mov r0, r5
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	ldrnesh r0, [r4]
	cmpne r0, #0xa
	beq _0213DFA4
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_021525e4
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0213DFA4:
	ldrb r1, [r4, #8]
	ldr r0, [r5, #0x88]
	mov r2, #1
	strh r1, [r0, #0x20]
	ldr r1, [r5, #0x88]
	ldrb r0, [r1, #0x89]
	cmp r0, #0x32
	movhs r2, #0
	add r0, r0, r2
	strb r0, [r1, #0x89]
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, pc}
	arm_func_end FUN_ov132_0213df14

	arm_func_start FUN_ov132_0213dfd4
FUN_ov132_0213dfd4: ; 0x0213DFD4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x4c
	ldr r5, _0213E2B0 ; =gLogicThink
	str r0, [sp, #0xc]
	mov r10, r1
	mov r0, r5
	mov r9, r2
	str r3, [sp, #0x10]
	ldr r8, [sp, #0x70]
	ldr r7, [sp, #0x74]
	bl FUN_0204fb20
	ldr r3, [r10, #0x84]
	str r0, [sp, #0x40]
	ldrh r1, [r3, #0x16]
	ldr r2, [r5, #0x7d0]
	mov r0, #0x18
	mla r5, r9, r0, r2
	and r0, r1, #0xff00
	mov r2, r0, lsl #0x10
	ldrh r1, [r3, #0x18]
	ldr r4, [r10, #0x88]
	mov r0, r10
	str r1, [sp, #0x30]
	mov r1, r2, lsr #0x10
	str r1, [sp, #0x3c]
	ldr r1, [r4, #0x10]
	str r1, [sp, #0x38]
	ldrh r1, [r4, #0x1e]
	str r1, [sp, #0x34]
	ldrsh r1, [r4, #0x24]
	str r1, [sp, #0x2c]
	ldrsh r1, [r4, #0x22]
	str r1, [sp, #0x28]
	ldrh r1, [r4, #0x2a]
	str r1, [sp, #0x24]
	ldrsh r1, [r4, #0x26]
	str r1, [sp, #0x20]
	ldrb r1, [r4, #0x2d]
	str r1, [sp, #0x1c]
	ldrh r1, [r4, #0x32]
	str r1, [sp, #0x18]
	ldrb r1, [r4, #0x88]
	str r1, [sp, #0x14]
	bl _ZN4Unit14getThinkActionEv
	mov r6, #1
	cmp r9, r0
	moveq r6, #0
	cmp r6, #0
	ldrb r11, [r4, #0x8a]
	ldrne r0, [r10, #0x88]
	movne r1, #0
	strneb r1, [r0, #0x89]
	bne _0213E0C4
	ldr r1, [r10, #0x88]
	mov r2, #1
	ldrb r0, [r1, #0x89]
	cmp r0, #0x32
	movhs r2, #0
	add r0, r0, r2
	strb r0, [r1, #0x89]
_0213E0C4:
	mov r0, r10
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	cmpne r9, #0
	ldrnesh r0, [r5]
	cmpne r0, #0xa
	beq _0213E0FC
	ldrh r0, [r5, #0x12]
	tst r0, #0x400
	addeq sp, sp, #0x4c
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r10
	bl _ZN4Unit14clearWaypointsEv
	b _0213E140
_0213E0FC:
	mov r0, r10
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	ldreqsh r0, [r5]
	cmpeq r0, #0xa
	bne _0213E140
	mov r4, #0
	str r4, [sp]
	mov r2, #2
	str r4, [sp, #4]
	ldr r0, [sp, #0xc]
	mov r1, r10
	sub r3, r2, #3
	str r4, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x4c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213E140:
	add r0, sp, #0x44
	bl _Z18InvalidateFieldPosPv
	cmp r8, #0
	ldrne r0, [r8]
	strne r0, [sp, #0x44]
	ldrne r0, [r8, #4]
	strne r0, [sp, #0x48]
	bne _0213E184
	cmp r6, #0
	beq _0213E170
	mov r0, r4
	bl _Z18InvalidateFieldPosPv
_0213E170:
	ldr r0, [sp, #0xc]
	mov r1, r10
	mov r2, r5
	add r3, sp, #0x44
	bl FUN_ov132_0214cbac
_0213E184:
	mov r8, #0
	ldr r0, [r10, #0x88]
	mov r1, r8
	bl _ZN15SUnitThinkState4initEi
	mov r1, r9
	mov r0, r10
	bl _ZN4Unit14setThinkActionEi
	ldr r0, [sp, #0x40]
	strh r8, [r0, #0x1c]
	ldrb r2, [r5, #8]
	ldr r1, [r10, #0x88]
	mvn r0, r11
	strh r2, [r1, #0x20]
	and r1, r0, #0xff
	ldr r3, [r10, #0x88]
	ldr r2, [sp, #0x2c]
	ldr r0, [sp, #0x78]
	strh r2, [r3, #0x24]
	ldr r2, [sp, #0x28]
	ldr r3, [r10, #0x88]
	cmp r0, r2
	ldr r2, [sp, #0x34]
	strh r2, [r3, #0x1e]
	ldr r3, [r10, #0x84]
	ldr r2, [sp, #0x30]
	strh r2, [r3, #0x18]
	ldr r3, [r10, #0x88]
	ldr r2, [sp, #0x20]
	strh r2, [r3, #0x26]
	ldr r3, [r10, #0x88]
	ldr r2, [sp, #0x24]
	strh r2, [r3, #0x2a]
	ldr r3, [r10, #0x88]
	ldr r2, [sp, #0x38]
	str r2, [r3, #0x10]
	ldr r3, [r10, #0x88]
	ldr r2, [sp, #0x18]
	strh r2, [r3, #0x32]
	ldr r3, [r10, #0x88]
	ldr r2, [sp, #0x14]
	strb r2, [r3, #0x88]
	ldrb r2, [r4, #0x8a]
	and r1, r2, r1
	orr r1, r1, r11
	strb r1, [r4, #0x8a]
	ldr r2, [r10, #0x84]
	ldr r1, [sp, #0x3c]
	strh r1, [r2, #0x16]
	ldrle r0, [sp, #0x28]
	cmp r6, #0
	strh r0, [r4, #0x22]
	ldreq r0, [sp, #0x1c]
	streqb r0, [r4, #0x2d]
	ldr r0, [sp, #0x44]
	cmp r7, #0
	str r0, [r4]
	ldr r0, [sp, #0x48]
	str r0, [r4, #4]
	ldrne r0, [r7]
	strne r0, [r4, #8]
	ldrne r0, [r7, #4]
	strne r0, [r4, #0xc]
	bne _0213E288
	add r0, r4, #8
	bl _Z18InvalidateFieldPosPv
_0213E288:
	ldr r0, [sp, #0x10]
	mvn r1, #0
	strb r0, [r4, #0x2e]
	ldr r0, [sp, #0x40]
	cmp r6, #0
	strb r1, [r0, #0x1e]
	ldrne r0, [r10, #0x88]
	strneh r1, [r0, #0x86]
	add sp, sp, #0x4c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213E2B0: .word gLogicThink
	arm_func_end FUN_ov132_0213dfd4

	arm_func_start FUN_ov132_0213e2b4
FUN_ov132_0213e2b4: ; 0x0213E2B4
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0xc
	mov r6, r0
	mov r5, r1
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	mov r7, r0
	ldr r0, _0213E5DC ; =gLogicThink
	mov r1, r5
	bl FUN_0204fb20
	mov r4, r0
	mov r0, r5
	bl _ZN4Unit14getThinkActionEv
	mov r0, r5
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	bne _0213E344
	ldrh r0, [r4, #0x1c]
	cmp r0, #0
	beq _0213E344
	mov r0, r6
	bl _ZN9CUtilGame14getBallZoneIdxEv
	cmp r0, #0
	bne _0213E344
	add r0, r4, #8
	str r0, [sp]
	add r0, r4, #0x10
	str r0, [sp, #4]
	mov r0, #0
	str r0, [sp, #8]
	ldrh r2, [r4, #0x1c]
	ldrsb r3, [r4, #0x1e]
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_0213dfd4
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E344:
	ldrb r0, [r6, #0x328]
	cmp r0, #0
	beq _0213E35C
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_0213e704
_0213E35C:
	mov r0, r6
	bl _ZN9CUtilGame22isEncountCheckDisabledEv
	cmp r0, #0
	mov r0, r6
	beq _0213E380
	mov r1, r5
	bl FUN_ov132_0213e710
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E380:
	bl _ZN9CUtilGame14getBallZoneIdxEv
	cmp r0, #0
	mov r0, r6
	beq _0213E3A0
	mov r1, r5
	bl FUN_ov132_0213ec18
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E3A0:
	bl _ZN9CUtilGame16isCutsceneActiveEv
	cmp r0, #0
	beq _0213E3C0
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_0213e5e0
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E3C0:
	mov r0, r5
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	beq _0213E3F4
	ldrsh r0, [r7]
	cmp r0, #0xa
	addne sp, sp, #0xc
	ldmnefd sp!, {r4, r5, r6, r7, pc}
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_0213df14
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E3F4:
	mov r0, r6
	mov r1, r5
	bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
	cmp r0, #0
	mov r0, r6
	mov r1, r5
	beq _0213E41C
	bl FUN_ov132_02156f64
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E41C:
	bl _ZN9CUtilGame15isAttackingUnitEP4Unit
	cmp r0, #0
	beq _0213E4F0
	ldr r0, _0213E5DC ; =gLogicThink
	mov r1, r5
	bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
	cmp r0, #8
	addls pc, pc, r0, lsl #2
	b _0213E4E8
_0213E440: ; jump table
	b _0213E4E8 ; case 0
	b _0213E48C ; case 1
	b _0213E464 ; case 2
	b _0213E478 ; case 3
	b _0213E48C ; case 4
	b _0213E4A0 ; case 5
	b _0213E4B4 ; case 6
	b _0213E4C8 ; case 7
	b _0213E4DC ; case 8
_0213E464:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02153264
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E478:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02153744
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E48C:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02153c10
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E4A0:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_0215400c
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E4B4:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02154494
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E4C8:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02154930
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E4DC:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02154dd4
_0213E4E8:
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E4F0:
	mov r0, r5
	bl FUN_02040aa8
	cmp r0, #0
	beq _0213E514
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_021529bc
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E514:
	ldr r0, _0213E5DC ; =gLogicThink
	mov r1, r5
	bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
	cmp r0, #8
	addls pc, pc, r0, lsl #2
	b _0213E5D4
_0213E52C: ; jump table
	b _0213E5D4 ; case 0
	b _0213E578 ; case 1
	b _0213E550 ; case 2
	b _0213E564 ; case 3
	b _0213E578 ; case 4
	b _0213E58C ; case 5
	b _0213E5A0 ; case 6
	b _0213E5B4 ; case 7
	b _0213E5C8 ; case 8
_0213E550:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_021551c8
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E564:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_021555d8
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E578:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02155884
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E58C:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02155ae8
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E5A0:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02155ef8
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E5B4:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_02156234
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E5C8:
	mov r0, r6
	mov r1, r5
	bl FUN_ov132_021564b4
_0213E5D4:
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E5DC: .word gLogicThink
	arm_func_end FUN_ov132_0213e2b4

	arm_func_start FUN_ov132_0213e5e0
FUN_ov132_0213e5e0: ; 0x0213E5E0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xc
	ldr r6, _0213E700 ; =0x0209A2C0
	mov r5, r0
	ldr r0, [r6, #0x48]
	mov r4, r1
	bl _Z7GetUniti
	movs r7, r0
	bne _0213E610
	ldr r0, [r6, #0x4c]
	bl _Z7GetUniti
	mov r7, r0
_0213E610:
	cmp r7, #0
	beq _0213E634
	mov r0, r7
	bl _ZN4Unit10getTeamIdxEv
	bl _Z23GetOpponentTeamIdxByIdxi
	mov r1, r0
	mov r0, r5
	bl _ZN9CUtilGame15getPkGoalkeeperEi
	mov r8, r0
_0213E634:
	cmp r7, #0
	beq _0213E684
	mov r0, r7
	bl _ZN4Unit12getRawUnitIdEv
	mov r6, r0
	mov r0, r4
	bl _ZN4Unit12getRawUnitIdEv
	cmp r6, r0
	bne _0213E684
	mov r6, #0
	str r6, [sp]
	mov r2, #0x2d
	str r6, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x2e
	str r6, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0213E684:
	cmp r8, #0
	beq _0213E6D4
	mov r0, r8
	bl _ZN4Unit12getRawUnitIdEv
	mov r6, r0
	mov r0, r4
	bl _ZN4Unit12getRawUnitIdEv
	cmp r6, r0
	bne _0213E6D4
	mov r6, #0
	str r6, [sp]
	mov r2, #0x2d
	str r6, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x2e
	str r6, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0213E6D4:
	mov r6, #0
	str r6, [sp]
	mov r2, #0x2d
	str r6, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x2e
	str r6, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0213E700: .word gBall
	arm_func_end FUN_ov132_0213e5e0

	arm_func_start FUN_ov132_0213e704
FUN_ov132_0213e704: ; 0x0213E704
	ldr r12, _0213E70C ; =FUN_ov132_0213e710
	bx r12
_0213E70C: .word FUN_ov132_0213e710
	arm_func_end FUN_ov132_0213e704

	arm_func_start FUN_ov132_0213e710
FUN_ov132_0213e710: ; 0x0213E710
	stmfd sp!, {r4, r5, lr}
	sub sp, sp, #0xc
	mov r4, r1
	mov r5, r0
	mov r0, r4
	bl _Z16UnitHasWaypointsPK4Unit
	cmp r0, #0
	beq _0213E73C
	mov r0, r5
	mov r1, r4
	bl _ZN9CUtilGame16stopUnitMovementEP4Unit
_0213E73C:
	ldr r0, [r4, #0x84]
	mov r12, #0
	ldrb r0, [r0, #0x1d]
	cmp r0, #1
	str r12, [sp]
	bne _0213E778
	mov r2, #0x2b
	str r12, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x2c
	str r12, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, pc}
_0213E778:
	mov r2, #0x2d
	str r12, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x2e
	str r12, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, pc}
	arm_func_end FUN_ov132_0213e710

	arm_func_start FUN_ov132_0213e79c
FUN_ov132_0213e79c: ; 0x0213E79C
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x14
	ldr r7, _0213E900 ; =0x0209A2C0
	mov r6, r0
	ldr r0, [r7, #0x48]
	mov r5, r1
	cmp r0, #0
	blt _0213E89C
	add r0, r6, #0x300
	ldrsb r0, [r0, #0x34]
	bl _Z7GetUniti
	movs r4, r0
	bne _0213E7F4
	mov r0, r6
	bl _ZN9CUtilGame20getPossessionTeamIdxEv
	mov r1, r0
	mov r0, r6
	ldmia r7, {r2, r3}
	bl _ZN9CUtilGame25findNearestTeamOutfielderEill
	mov r4, r0
	ldrsh r0, [r4, #0x94]
	strb r0, [r6, #0x334]
_0213E7F4:
	add r0, r6, #0x300
	ldrsh r1, [r5, #0x94]
	ldrsb r0, [r0, #0x34]
	cmp r1, r0
	bne _0213E870
	mov r0, r4
	bl _Z18GetOpponentTeamIdxP4Unit
	mov r1, r0
	mov r0, r6
	bl _ZN9CUtilGame16getTeamPitchSideEi
	ldr r1, _0213E904 ; =0x0209A87C
	ldr r1, [r1, r0, lsl #3]
	mov r0, r4
	str r1, [sp, #0xc]
	bl _Z20GetOpponentPitchSideP4Unit
	mov r4, #0
	mov r1, r0
	mov r0, r6
	mov r2, r4
	bl _ZN9CUtilGame12getGoalLineYEil
	str r0, [sp, #0x10]
	str r4, [sp]
	add r3, sp, #0xc
	mov r2, #0x24
	stmib sp, {r3, r4}
	mov r1, r5
	mov r0, r6
	sub r3, r2, #0x25
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E870:
	mov r4, #0
	str r4, [sp]
	mov r2, #0x2d
	str r4, [sp, #4]
	mov r0, r6
	mov r1, r5
	sub r3, r2, #0x2e
	str r4, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E89C:
	ldr r0, [r7, #0x4c]
	cmp r0, #0
	addge sp, sp, #0x14
	ldmgefd sp!, {r4, r5, r6, r7, pc}
	mov r7, #0
	mov r5, r7
	mvn r4, #0
	b _0213E8F0
_0213E8BC:
	mov r0, r6
	mov r1, r7
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r1, r0
	beq _0213E8EC
	str r5, [sp]
	str r5, [sp, #4]
	mov r0, r6
	mov r2, r5
	mov r3, r4
	str r5, [sp, #8]
	bl FUN_ov132_0213dfd4
_0213E8EC:
	add r7, r7, #1
_0213E8F0:
	cmp r7, #0x16
	blt _0213E8BC
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0213E900: .word gBall
_0213E904: .word gPkSpotPos
	arm_func_end FUN_ov132_0213e79c

	arm_func_start FUN_ov132_0213e908
FUN_ov132_0213e908: ; 0x0213E908
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x18
	mov r5, r0
	add r0, r5, #0x300
	ldrsb r0, [r0, #0x34]
	mov r4, r1
	bl _Z7GetUniti
	cmp r0, #0
	bne _0213E950
	mov r0, r5
	bl _ZN9CUtilGame20getPossessionTeamIdxEv
	ldr r3, _0213EABC ; =0x0209A2C0
	mov r1, r0
	mov r0, r5
	ldmia r3, {r2, r3}
	bl _ZN9CUtilGame25findNearestTeamOutfielderEill
	ldrsh r0, [r0, #0x94]
	strb r0, [r5, #0x334]
_0213E950:
	mov r0, r4
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	addeq sp, sp, #0x18
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r5, #0x300
	ldrsh r1, [r4, #0x94]
	ldrsb r0, [r0, #0x34]
	cmp r1, r0
	bne _0213EA94
	add r6, sp, #0x10
	mov r7, #0
	mov r0, r5
	mov r1, r4
	mov r2, r7
	mov r3, r6
	bl _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos
	cmp r0, #0
	beq _0213E9C0
	mov r2, #0x23
	str r7, [sp]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x24
	stmib sp, {r6, r7}
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213E9C0:
	ldr r12, _0213EAC0 ; =0x0027148F
	add r3, sp, #0xc
	mov r0, r5
	mov r1, r4
	mov r2, r6
	str r12, [sp]
	bl FUN_ov132_0214044c
	cmp r0, #0
	beq _0213EA08
	str r7, [sp]
	stmib sp, {r6, r7}
	ldr r3, [sp, #0xc]
	mov r0, r5
	mov r1, r4
	mov r2, #0x22
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213EA08:
	mov r0, r5
	mov r1, r4
	mov r2, r6
	mov r3, #0x820000
	bl FUN_ov132_02157c2c
	cmp r0, #0
	beq _0213EA48
	mov r2, #0x22
	str r7, [sp]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #0x23
	stmib sp, {r6, r7}
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213EA48:
	mov r12, #0x8c000
	mov r0, r5
	mov r1, r4
	mov r2, r6
	mov r3, #0xf
	str r12, [sp]
	bl FUN_ov132_0214067c
	cmp r0, #0
	addeq sp, sp, #0x18
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	str r7, [sp]
	stmib sp, {r6, r7}
	ldr r3, [sp, #0xc]
	mov r0, r5
	mov r1, r4
	mov r2, #0x22
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213EA94:
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	mov r0, r5
	mov r1, r4
	sub r3, r2, #1
	str r2, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213EABC: .word gBall
_0213EAC0: .word 0x0027148F
	arm_func_end FUN_ov132_0213e908

	arm_func_start FUN_ov132_0213eac4
FUN_ov132_0213eac4: ; 0x0213EAC4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x18
	mov r5, r1
	mov r6, r0
	mvn r7, #0
	mov r0, r5
	str r7, [sp, #0xc]
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	beq _0213EBE4
	mov r0, r5
	bl FUN_02040aa8
	cmp r0, #0
	beq _0213EBE4
	mov r0, r5
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #0x27
	addeq sp, sp, #0x18
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	add r4, sp, #0x10
	ldr r12, _0213EC0C ; =0x0004041F
	add r3, sp, #0xc
	mov r0, r6
	mov r1, r5
	mov r2, r4
	str r12, [sp]
	bl FUN_ov132_0214044c
	cmp r0, #0
	bne _0213EB90
	ldr r3, _0213EC10 ; =0x00820080
	mov r0, r6
	mov r1, r5
	mov r2, r4
	str r7, [sp, #0xc]
	bl FUN_ov132_02157c2c
	cmp r0, #0
	bne _0213EB90
	ldr r1, _0213EC14 ; =0x0209A720
	mov r3, #0x78000
	ldr r2, [r1, #0xd4]
	mov r0, r6
	str r2, [sp, #0x10]
	ldr r12, [r1, #0xd8]
	str r12, [sp, #0x14]
	ldr r1, [r5, #0x84]
	ldr r2, [r1, #4]
	ldr r1, [r1]
	str r12, [sp]
	stmib sp, {r3, r4}
	ldr r3, [sp, #0x10]
	bl _ZN9CUtilGame20clampTargetToPitchXYEP8FieldPos
_0213EB90:
	mov r0, r6
	mov r1, #4
	bl _ZN9CUtilGame16getFieldAreaRectEi
	movs r1, r0
	beq _0213EBB0
	add r0, sp, #0x10
	mov r2, #0
	bl FUN_02040c34
_0213EBB0:
	mov r1, #0
	str r1, [sp]
	add r0, sp, #0x10
	str r0, [sp, #4]
	mov r0, #0x8000
	str r0, [sp, #8]
	ldr r3, [sp, #0xc]
	mov r0, r6
	mov r1, r5
	mov r2, #0x27
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213EBE4:
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	mov r0, r6
	mov r1, r5
	sub r3, r2, #1
	str r2, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213EC0C: .word 0x0004041F
_0213EC10: .word 0x00820080
_0213EC14: .word gFieldEnvData
	arm_func_end FUN_ov132_0213eac4

	arm_func_start FUN_ov132_0213ec18
FUN_ov132_0213ec18: ; 0x0213EC18
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x20
	mov r7, r0
	mov r6, r1
	add r5, sp, #0x18
	mov r4, #0
	bl _ZN9CUtilGame14getBallZoneIdxEv
	cmp r0, #8
	addls pc, pc, r0, lsl #2
	b _0213EF80
_0213EC40: ; jump table
	b _0213EF80 ; case 0
	b _0213EC64 ; case 1
	b _0213ED20 ; case 2
	b _0213ED20 ; case 3
	b _0213ED34 ; case 4
	b _0213ED48 ; case 5
	b _0213ED5C ; case 6
	b _0213EE50 ; case 7
	b _0213ED34 ; case 8
_0213EC64:
	mov r0, r6
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	beq _0213ECF8
	mov r0, r6
	bl FUN_02040aa8
	cmp r0, #0
	beq _0213ECF8
	mov r0, r6
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #0x25
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	add r9, sp, #0x14
	mov r0, r7
	mov r1, r6
	mov r2, r5
	mov r3, r9
	bl FUN_ov132_021404c4
	cmp r0, #0
	bne _0213ECD4
	ldr r8, _0213EF88 ; =0x00010B0F
	mov r0, r7
	mov r1, r6
	mov r2, r5
	mov r3, r9
	str r8, [sp]
	bl FUN_ov132_0214044c
_0213ECD4:
	stmia sp, {r4, r5}
	str r4, [sp, #8]
	ldr r3, [sp, #0x14]
	mov r0, r7
	mov r1, r6
	mov r2, #0x25
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213ECF8:
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	mov r0, r7
	mov r1, r6
	sub r3, r2, #1
	str r2, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213ED20:
	mov r0, r7
	mov r1, r6
	bl FUN_ov132_0213e908
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213ED34:
	mov r0, r7
	mov r1, r6
	bl FUN_ov132_0213e79c
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213ED48:
	mov r0, r7
	mov r1, r6
	bl FUN_ov132_0213eac4
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213ED5C:
	mov r0, r6
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	beq _0213EE28
	mov r0, r6
	bl FUN_02040aa8
	cmp r0, #0
	beq _0213EE28
	mov r0, r6
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #0x21
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	add r9, sp, #0x14
	ldr r8, _0213EF8C ; =0x0004080F
	mov r0, r7
	mov r1, r6
	mov r2, r5
	mov r3, r9
	str r8, [sp]
	bl FUN_ov132_0214044c
	cmp r0, #0
	bne _0213EE00
	add r8, r8, #0x300
	mov r0, r7
	mov r1, r6
	mov r2, r5
	mov r3, r9
	str r8, [sp]
	bl FUN_ov132_0214044c
	cmp r0, #0
	bne _0213EE00
	mvn r3, #0
	mov r0, r7
	mov r1, r6
	mov r2, r5
	str r3, [sp, #0x14]
	mov r5, #0x8c000
	mov r3, #0xf
	str r5, [sp]
	bl FUN_ov132_0214067c
_0213EE00:
	add r0, sp, #0x18
	str r4, [sp]
	stmib sp, {r0, r4}
	ldr r3, [sp, #0x14]
	mov r0, r7
	mov r1, r6
	mov r2, #0x21
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213EE28:
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	mov r0, r7
	mov r1, r6
	sub r3, r2, #1
	str r2, [sp, #8]
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213EE50:
	mov r0, r6
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	beq _0213EF60
	mov r0, r6
	bl FUN_02040aa8
	cmp r0, #0
	beq _0213EF60
	mov r0, r6
	bl _ZN4Unit14getThinkActionEv
	cmp r0, #0x26
	addeq sp, sp, #0x20
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r0, r6
	bl _Z14GetUnitTeamIdxP4Unit
	add r0, r7, r0, lsl #2
	ldr r0, [r0, #0x28c]
	tst r0, #1
	beq _0213EEF4
	add r8, sp, #0x14
	add r3, sp, #0xc
	mov r0, r7
	mov r1, r6
	mov r2, r5
	str r8, [sp]
	bl FUN_ov132_0213fb08
	cmp r0, #0
	beq _0213EEF4
	ldr r2, [sp, #0xc]
	ldr r3, [sp, #0x10]
	mov r0, r7
	mov r1, r6
	bl _ZN9CUtilGame18setTeamLastKickPosEP4Unitll
	stmia sp, {r4, r5}
	str r4, [sp, #8]
	ldr r3, [sp, #0x14]
	mov r0, r7
	mov r1, r6
	mov r2, #0x26
	bl FUN_ov132_0213dfd4
	b _0213EF38
_0213EEF4:
	add r8, sp, #0x14
	ldr r9, _0213EF90 ; =0x0024000F
	mov r0, r7
	mov r1, r6
	mov r2, r5
	mov r3, r8
	str r9, [sp]
	bl FUN_ov132_0214044c
	cmp r0, #0
	bne _0213EF38
	add r12, r9, #0xb00
	mov r0, r7
	mov r1, r6
	mov r2, r5
	mov r3, r8
	str r12, [sp]
	bl FUN_ov132_0214044c
_0213EF38:
	add r0, sp, #0x18
	str r4, [sp]
	stmib sp, {r0, r4}
	ldr r3, [sp, #0x14]
	mov r0, r7
	mov r1, r6
	mov r2, #0x26
	bl FUN_ov132_0213dfd4
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213EF60:
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	mov r0, r7
	mov r1, r6
	sub r3, r2, #1
	str r2, [sp, #8]
	bl FUN_ov132_0213dfd4
_0213EF80:
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0213EF88: .word 0x00010B0F
_0213EF8C: .word 0x0004080F
_0213EF90: .word 0x0024000F
	arm_func_end FUN_ov132_0213ec18

	arm_func_start _ZN9CUtilGame19resetAllUnitTargetsEv
_ZN9CUtilGame19resetAllUnitTargetsEv: ; 0x0213EF94
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xc
	mov r7, #0
	mov r8, r0
	mov r5, r7
	mvn r4, #0
_0213EFAC:
	mov r0, r7
	bl _Z7GetUniti
	movs r6, r0
	beq _0213EFE8
	bl _ZN4Unit8isActiveEv
	cmp r0, #0
	beq _0213EFE8
	str r5, [sp]
	str r5, [sp, #4]
	mov r0, r8
	mov r1, r6
	mov r2, r5
	mov r3, r4
	str r5, [sp, #8]
	bl FUN_ov132_0213dfd4
_0213EFE8:
	add r7, r7, #1
	cmp r7, #0x20
	blt _0213EFAC
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	arm_func_end _ZN9CUtilGame19resetAllUnitTargetsEv

	arm_func_start FUN_ov132_0213effc
FUN_ov132_0213effc: ; 0x0213EFFC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	ldr r11, _0213F134 ; =0x0209A2C0
	movs r9, r1
	mov r10, r0
	mov r8, r2
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r9
	bl _Z20GetOpponentPitchSideP4Unit
	mov r4, r0
	bl _Z17GetTeamGoalBoundsi
	mov r5, r0
	ldr r0, [r5]
	ldr r1, [r5, #8]
	cmp r4, #1
	sub r0, r0, #0x2000
	add r4, r1, #0x2000
	bne _0213F05C
	ldr r3, [r5, #0xc]
	ldmia r11, {r1, r2}
	sub r1, r0, r1
	sub r0, r3, r2
	bl FX_Atan2Idx
	ldr r3, [r5, #0xc]
	b _0213F074
_0213F05C:
	ldr r3, [r5, #4]
	ldmia r11, {r1, r2}
	sub r1, r0, r1
	sub r0, r3, r2
	bl FX_Atan2Idx
	ldr r3, [r5, #4]
_0213F074:
	ldmia r11, {r1, r2}
	mov r6, r0
	sub r0, r3, r2
	sub r1, r4, r1
	bl FX_Atan2Idx
	mov r7, r0
	mov r4, #0
	b _0213F128
_0213F094:
	mov r0, r10
	mov r1, r4
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r5, r0
	beq _0213F124
	mov r1, r9
	bl _Z16AreUnitsSameTeamP4UnitS0_
	cmp r0, #0
	beq _0213F0BC
	b _0213F108
_0213F0BC:
	mov r0, r10
	mov r1, r5
	bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
	cmp r0, #0
	beq _0213F114
	mov r0, r10
	mov r1, r8
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	cmp r0, #0
	bne _0213F108
	mov r0, #1
	str r0, [sp]
	ldrh r0, [r11, #0x52]
	mov r1, r6
	mov r2, r7
	mov r3, #1
	bl FUN_020408d8
	cmp r0, #0
	beq _0213F114
_0213F108:
	mov r0, r5
	mov r1, #0
	b _0213F120
_0213F114:
	ldr r0, _0213F138 ; =0x0209C220
	ldrsh r1, [r0, #0x68]
	mov r0, r5
_0213F120:
	bl _ZN4Unit12setStunTimerEs
_0213F124:
	add r4, r4, #1
_0213F128:
	cmp r4, #0x16
	blt _0213F094
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213F134: .word gBall
_0213F138: .word gPkDebugInput
	arm_func_end FUN_ov132_0213effc

	arm_func_start FUN_ov132_0213f13c
FUN_ov132_0213f13c: ; 0x0213F13C
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mov r9, r0
	mov r8, r1
	mov r7, r2
	mov r6, r3
	mov r5, #0
	mov r10, #1
_0213F158:
	mov r0, r9
	mov r1, r5
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r4, r0
	beq _0213F1C0
	mov r1, r6
	bl _Z16AreUnitsSameTeamP4UnitS0_
	cmp r0, #0
	beq _0213F1C0
	mov r0, r9
	mov r1, r4
	mov r2, r7
	mov r3, r6
	bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
	cmp r0, #0
	bne _0213F1C0
	mov r0, r9
	mov r1, r4
	bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
	ldrh r0, [r0, #0x10]
	tst r0, r8
	beq _0213F1C0
	mov r0, r9
	mov r1, r4
	mov r2, r10
	bl FUN_ov132_0215215c
_0213F1C0:
	add r5, r5, #1
	cmp r5, #0x16
	blt _0213F158
	mov r0, #0
	str r0, [r9, #0x1b0]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	arm_func_end FUN_ov132_0213f13c

	arm_func_start _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
_ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit: ; 0x0213F1D8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x14
	mov r8, r0
	ldr r0, [sp, #0x3c]
	mov r7, r2
	str r0, [sp, #0x3c]
	mov r0, #0
	str r1, [sp, #4]
	mov r6, r3
	cmp r7, #0
	ldr r5, [sp, #0x38]
	str r0, [sp, #8]
	ble _0213F218
	cmp r6, #0
	cmpne r5, #0
	bne _0213F224
_0213F218:
	add sp, sp, #0x14
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213F224:
	mov r2, r0
	cmp r7, #0
	ble _0213F24C
	mvn r1, #0
	sub r0, r1, #0x80000000
_0213F238:
	str r1, [r6, r2, lsl #2]
	str r0, [r5, r2, lsl #2]
	add r2, r2, #1
	cmp r2, r7
	blt _0213F238
_0213F24C:
	mov r4, #0
	ldr r2, [sp, #0x40]
	mov r0, r8
	mov r1, r4
	str r2, [sp, #0xc]
	bl _ZN9CUtilGame18getEventPacketDataEi
	str r0, [sp, #0x10]
_0213F268:
	mov r0, r8
	mov r1, r4
	mov r2, #0
	bl FUN_ov132_02143088
	mov r11, r0
	mov r0, r8
	mov r1, r4
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	mov r10, r0
	cmp r11, #0
	cmpne r10, #0
	ldrnesh r0, [r10, #0x94]
	mvnne r9, #0
	cmpne r0, r9
	beq _0213F330
	ldr r0, [sp, #0x10]
	ldr r2, [sp, #0x3c]
	str r0, [sp]
	ldr r3, [sp, #0xc]
	mov r0, r8
	mov r1, r10
	bl _ZN9CUtilGame22isEventUnitFilteredOutEP4UnitmS1_PK10SBallEvent
	cmp r0, #0
	bne _0213F330
	ldr r2, [sp, #4]
	mov r1, r11
	mov r0, r8
	ldrsh r10, [r10, #0x94]
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	cmp r7, #0
	mov r11, #0
	ble _0213F324
	sub r1, r9, #0x80000000
_0213F2EC:
	cmp r10, r9
	ble _0213F324
	cmp r0, r1
	beq _0213F324
	ldr r3, [r5, r11, lsl #2]
	cmp r3, r0
	ldrgt r2, [r6, r11, lsl #2]
	strgt r10, [r6, r11, lsl #2]
	strgt r0, [r5, r11, lsl #2]
	add r11, r11, #1
	movgt r10, r2
	movgt r0, r3
	cmp r11, r7
	blt _0213F2EC
_0213F324:
	ldr r0, [sp, #8]
	add r0, r0, #1
	str r0, [sp, #8]
_0213F330:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0213F268
	ldr r0, [sp, #8]
	cmp r0, r7
	strgt r7, [sp, #8]
	ldr r0, [sp, #8]
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	arm_func_end _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit

	arm_func_start FUN_ov132_0213f354
FUN_ov132_0213f354: ; 0x0213F354
	sub r0, r1, #5
	cmp r0, #2
	movls r0, #1
	movhi r0, #0
	bx lr
	arm_func_end FUN_ov132_0213f354

	arm_func_start FUN_ov132_0213f368
FUN_ov132_0213f368: ; 0x0213F368
	stmfd sp!, {r3, lr}
	mov r12, #0
	str r12, [sp]
	bl _ZN9CUtilGame19getTeamOffsideLineYEilii
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov132_0213f368

	arm_func_start _ZN9CUtilGame19getTeamOffsideLineYEilii
_ZN9CUtilGame19getTeamOffsideLineYEilii: ; 0x0213F37C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r4, r3
	mov r10, r0
	mov r9, r1
	mov r11, r2
	bl _ZN9CUtilGame18getTeamOnPitchSideEi
	mov r8, r0
	cmp r4, #0
	bne _0213F3D0
	add r0, r10, r9, lsl #2
	ldr r0, [r0, #0x280]
	cmp r0, #0x80000000
	beq _0213F3D0
	mov r0, r10
	mov r1, r9
	mov r2, r11
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	add r1, r10, r9, lsl #2
	ldr r1, [r1, #0x280]
	add r0, r1, r0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213F3D0:
	ldrb r0, [sp, #0x28]
	cmp r0, #0
	bne _0213F430
	mov r0, r10
	bl _ZN9CUtilGame14getBallZoneIdxEv
	mov r1, r0
	mov r0, r10
	bl FUN_ov132_0213f354
	cmp r0, #0
	beq _0213F430
	mov r0, r10
	mov r1, r9
	mov r2, #0
	bl _ZN9CUtilGame17getGoalNetDepthYEil
	add r1, r10, r9, lsl #2
	str r0, [r1, #0x280]
	mov r0, r10
	mov r1, r9
	mov r2, r11
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	add r1, r10, r9, lsl #2
	ldr r1, [r1, #0x280]
	add r0, r1, r0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213F430:
	ldr r0, _0213F554 ; =0x0209A720
	cmp r9, #0
	ldr r5, [r0, #0xd8]
	bne _0213F454
	ldr r0, _0213F558 ; =0x0209A2C0
	ldr r0, [r0, #4]
	cmp r0, r5
	movgt r5, r0
	b _0213F464
_0213F454:
	ldr r0, _0213F558 ; =0x0209A2C0
	ldr r0, [r0, #4]
	cmp r0, r5
	movlt r5, r0
_0213F464:
	mov r6, #0x80000000
	mov r7, r6
	mov r4, #0
	b _0213F508
_0213F474:
	mov r0, r10
	mov r1, r8
	mov r2, r4
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	cmp r0, #0
	ldrne r1, [r0, #0x84]
	cmpne r1, #0
	beq _0213F504
	cmp r9, #0
	bne _0213F4D4
	cmp r6, #0x80000000
	beq _0213F4B0
	ldr r1, [r1, #4]
	cmp r1, r6
	ble _0213F4C0
_0213F4B0:
	ldr r0, [r0, #0x84]
	mov r7, r6
	ldr r6, [r0, #4]
	b _0213F504
_0213F4C0:
	cmp r7, #0x80000000
	beq _0213F4D0
	cmp r1, r7
	ble _0213F504
_0213F4D0:
	b _0213F4FC
_0213F4D4:
	cmp r6, #0x80000000
	beq _0213F4E8
	ldr r1, [r1, #4]
	cmp r1, r6
	bge _0213F4EC
_0213F4E8:
	b _0213F4B0
_0213F4EC:
	cmp r7, #0x80000000
	beq _0213F4FC
	cmp r1, r7
	bge _0213F504
_0213F4FC:
	ldr r0, [r0, #0x84]
	ldr r7, [r0, #4]
_0213F504:
	add r4, r4, #1
_0213F508:
	cmp r4, #0xb
	blt _0213F474
	cmp r9, #0
	bne _0213F524
	cmp r7, r5
	movgt r5, r7
	b _0213F52C
_0213F524:
	cmp r7, r5
	movlt r5, r7
_0213F52C:
	add r3, r10, r9, lsl #2
	mov r0, r10
	mov r1, r9
	mov r2, r11
	str r5, [r3, #0x280]
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	add r1, r10, r9, lsl #2
	ldr r1, [r1, #0x280]
	add r0, r1, r0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213F554: .word gFieldEnvData
_0213F558: .word gBall
	arm_func_end _ZN9CUtilGame19getTeamOffsideLineYEilii

	arm_func_start _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii
_ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii: ; 0x0213F55C
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #4
	mov r6, r0
	mov r0, r1
	mov r5, r2
	mov r4, r3
	bl _Z20GetOpponentPitchSideP4Unit
	ldrb r12, [sp, #0x18]
	mov r1, r0
	mov r0, r6
	mov r3, r4
	rsb r2, r5, #0
	str r12, [sp]
	bl _ZN9CUtilGame19getTeamOffsideLineYEilii
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
	arm_func_end _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii

	arm_func_start _ZN9CUtilGame17getGoalNetDepthYEil
_ZN9CUtilGame17getGoalNetDepthYEil: ; 0x0213F59C
	stmfd sp!, {r3, lr}
	cmp r1, #0
	bne _0213F5BC
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	ldr r1, _0213F5D0 ; =0x0209A720
	ldr r1, [r1, #0xe8]
	sub r0, r1, r0
	ldmfd sp!, {r3, pc}
_0213F5BC:
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	ldr r1, _0213F5D0 ; =0x0209A720
	ldr r1, [r1, #0xe0]
	sub r0, r1, r0
	ldmfd sp!, {r3, pc}
_0213F5D0: .word gFieldEnvData
	arm_func_end _ZN9CUtilGame17getGoalNetDepthYEil

	arm_func_start _ZN9CUtilGame12getGoalLineYEil
_ZN9CUtilGame12getGoalLineYEil: ; 0x0213F5D4
	stmfd sp!, {r4, r5, r6, lr}
	mov r6, r0
	mov r5, r1
	mov r4, r2
	bl _ZN9CUtilGame19isTeamKeeperEnabledEi
	cmp r0, #0
	bne _0213F604
	mov r0, r6
	mov r1, r5
	mov r2, r4
	bl _ZN9CUtilGame17getGoalNetDepthYEil
	ldmfd sp!, {r4, r5, r6, pc}
_0213F604:
	cmp r5, #0
	mov r0, r6
	mov r1, r5
	mov r2, r4
	bne _0213F62C
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	ldr r1, _0213F640 ; =0x0209A720
	ldr r1, [r1, #0x100]
	sub r0, r1, r0
	ldmfd sp!, {r4, r5, r6, pc}
_0213F62C:
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	ldr r1, _0213F640 ; =0x0209A720
	ldr r1, [r1, #0xf8]
	sub r0, r1, r0
	ldmfd sp!, {r4, r5, r6, pc}
_0213F640: .word gFieldEnvData
	arm_func_end _ZN9CUtilGame12getGoalLineYEil

	arm_func_start _ZN9CUtilGame22clampPosInsetFromFieldEP8FieldPosl
_ZN9CUtilGame22clampPosInsetFromFieldEP8FieldPosl: ; 0x0213F644
	mov r0, r1
	ldr r1, _0213F654 ; =0x0209A7FC
	ldr r12, _0213F658 ; =FUN_02040c34
	bx r12
_0213F654: .word gFieldBounds
_0213F658: .word FUN_02040c34
	arm_func_end _ZN9CUtilGame22clampPosInsetFromFieldEP8FieldPosl

	arm_func_start _ZN9CUtilGame20clampTargetToPitchXYEP8FieldPos
_ZN9CUtilGame20clampTargetToPitchXYEP8FieldPos: ; 0x0213F65C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	ldr r4, [sp, #0x28]
	mov r9, r2
	mov r10, r1
	mov r8, r3
	sub r5, r8, r10
	sub r4, r4, r9
	str r0, [sp]
	mov r0, r4
	mov r1, r5
	ldr r7, [sp, #0x2c]
	ldr r6, [sp, #0x30]
	bl FX_Atan2Idx
	cmp r4, #0
	rsblt r4, r4, #0
	cmp r5, #0
	rsblt r5, r5, #0
	cmp r5, r7
	mov r11, r0
	cmplt r4, r7
	bge _0213F6D8
	ldr r0, [sp]
	mov r1, r5
	mov r2, r4
	bl _ZN9CUtilGame14calcApproxDistEll
	cmp r0, r7
	ldrlt r0, [sp, #0x28]
	strlt r8, [r6]
	strlt r0, [r6, #4]
	movlt r0, #0
	ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213F6D8:
	mov r0, r11, asr #4
	mov r3, r0, lsl #1
	add r0, r3, #1
	ldr r1, _0213F738 ; =FX_SinCosTable_
	mov r2, r0, lsl #1
	mov r0, r3, lsl #1
	ldrsh r2, [r1, r2]
	ldrsh r1, [r1, r0]
	mov r0, #1
	smull r2, r3, r7, r2
	adds r4, r2, #0x800
	smull r2, r1, r7, r1
	adc r3, r3, #0
	adds r2, r2, #0x800
	mov r4, r4, lsr #0xc
	orr r4, r4, r3, lsl #20
	add r3, r10, r4
	adc r1, r1, #0
	mov r2, r2, lsr #0xc
	orr r2, r2, r1, lsl #20
	str r3, [r6]
	add r1, r9, r2
	str r1, [r6, #4]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213F738: .word FX_SinCosTable_
	arm_func_end _ZN9CUtilGame20clampTargetToPitchXYEP8FieldPos

	arm_func_start FUN_ov132_0213f73c
FUN_ov132_0213f73c: ; 0x0213F73C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r9, r1
	ldr r4, [r9, #0x84]
	mov r10, r0
	ldr r0, [sp, #0x28]
	ldr r1, [r4]
	mov r8, r2
	str r0, [sp, #0x28]
	subs r1, r1, r8
	ldr r0, [r4, #4]
	mov r11, r3
	rsbmi r1, r1, #0
	subs r2, r0, r11
	rsbmi r2, r2, #0
	mov r0, r10
	mov r7, #0
	bl _ZN9CUtilGame14calcApproxDistEll
	mov r6, r0
	mov r5, #0x1f
_0213F788:
	mov r0, r5
	bl _Z7GetUniti
	movs r4, r0
	beq _0213F804
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	ldrnesh r1, [r9, #0x94]
	ldrnesh r0, [r4, #0x94]
	cmpne r1, r0
	beq _0213F804
	ldr r2, [sp, #0x28]
	mov r0, r10
	mov r1, r4
	mov r3, r9
	bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
	cmp r0, #0
	bne _0213F804
	ldr r2, [r4, #0x84]
	ldr r0, [r2]
	subs r1, r0, r8
	ldr r0, [r2, #4]
	rsbmi r1, r1, #0
	subs r2, r0, r11
	rsbmi r2, r2, #0
	cmp r1, r6
	cmple r2, r6
	bgt _0213F804
	mov r0, r10
	bl _ZN9CUtilGame14calcApproxDistEll
	cmp r0, r6
	addlt r7, r7, #1
_0213F804:
	subs r5, r5, #1
	bpl _0213F788
	add r0, r7, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	arm_func_end FUN_ov132_0213f73c

	arm_func_start FUN_ov132_0213f814
FUN_ov132_0213f814: ; 0x0213F814
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	ldr r4, _0213FA00 ; =0x000186A0
	mov r8, r1
	mov r9, r0
	ldr r10, [sp, #0x20]
	mov r0, r8
	mov r7, r2
	mov r6, r3
	mov r5, r4
	bl _Z20GetOppositePitchSidei
	mov r1, r0
	mov r0, r9
	mov r2, r10
	bl _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
	cmp r0, #0
	beq _0213F894
	ldr r1, [r7, #4]
	ldr r2, [r10, #4]
	mov r0, r9
	mov r3, r8
	bl _ZN9CUtilGame19isYCoordAheadOnSideElli
	cmp r0, #0
	subne r4, r4, #0x710
	ldr r1, [r6, #4]
	ldr r2, [r10, #4]
	mov r0, r9
	mov r3, r8
	subne r4, r4, #0x2000
	bl _ZN9CUtilGame19isYCoordAheadOnSideElli
	cmp r0, #0
	subne r5, r5, #0x710
	subne r5, r5, #0x2000
_0213F894:
	ldrsh r2, [r7, #0x10]
	ldrsh r1, [r6, #0x10]
	mov r0, #0xa
	smulbb r3, r2, r0
	smulbb r2, r1, r0
	ldr r12, [r7, #0xc]
	ldr r10, [r6, #0xc]
	ldr r0, _0213FA04 ; =0x0209A720
	mov lr, r12, asr #0xb
	sub r5, r5, r2
	sub r3, r4, r3
	ldrsh r4, [r6, #0x12]
	mov r1, r10, asr #0xb
	add r12, r12, lr, lsr #20
	add lr, r10, r1, lsr #20
	ldrsh r1, [r7, #0x12]
	ldr r2, [r7]
	ldr r0, [r0, #0xd4]
	sub r1, r3, r1, lsl #1
	subs r2, r2, r0
	rsbmi r2, r2, #0
	mov r0, r2, asr #0xb
	add r0, r2, r0, lsr #20
	mov r10, r12, asr #0xc
	sub r5, r5, r4, lsl #1
	add r4, r1, r10, lsl #2
	mov r3, lr, asr #0xc
	add r5, r5, r3, lsl #2
	mov r3, r0, asr #0xc
	ldr r1, _0213FA04 ; =0x0209A720
	ldr r2, [r6]
	ldr r0, [r1, #0xd4]
	mov r10, #0
	subs r1, r2, r0
	rsbmi r1, r1, #0
	mov r0, r1, asr #0xb
	add r0, r1, r0, lsr #20
	sub r4, r4, r3, lsl #1
	mov r3, r0, asr #0xc
	mov r0, r9
	mov r1, r8
	mov r2, r10
	sub r5, r5, r3, lsl #1
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [r7, #4]
	mov r2, r10
	subs r0, r1, r0
	mov r0, r9
	mov r1, r8
	bpl _0213F970
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [r7, #4]
	sub r0, r1, r0
	rsb r1, r0, #0
	b _0213F97C
_0213F970:
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [r7, #4]
	sub r1, r1, r0
_0213F97C:
	mov r0, r1, asr #0xb
	add r0, r1, r0, lsr #20
	mov r7, #0
	mov r10, r0, asr #0xc
	mov r3, #0xa
	mov r0, r9
	mov r1, r8
	mov r2, r7
	mla r4, r10, r3, r4
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [r6, #4]
	mov r2, r7
	subs r0, r1, r0
	mov r0, r9
	mov r1, r8
	bpl _0213F9D0
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [r6, #4]
	sub r0, r1, r0
	rsb r1, r0, #0
	b _0213F9DC
_0213F9D0:
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [r6, #4]
	sub r1, r1, r0
_0213F9DC:
	mov r0, r1, asr #0xb
	add r0, r1, r0, lsr #20
	mov r1, r0, asr #0xc
	mov r0, #0xa
	mla r0, r1, r0, r5
	cmp r4, r0
	movgt r0, #1
	movle r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0213FA00: .word 0x000186A0
_0213FA04: .word gFieldEnvData
	arm_func_end FUN_ov132_0213f814

	arm_func_start FUN_ov132_0213fa08
FUN_ov132_0213fa08: ; 0x0213FA08
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	movs r4, r3
	mov r7, r0
	mov r6, r1
	mov r5, r2
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r1, _0213FA78 ; =0x0209A2C0
	ldr r0, _0213FA7C ; =gLogicThink
	ldr r2, [r1]
	str r2, [r4]
	ldr r1, [r1, #4]
	str r1, [r4, #4]
	bl _ZN11CLogicThink12isMiniBattleEv
	cmp r0, #0
	cmpne r5, #0x30000
	mov r0, r6
	movgt r5, #0x30000
	bl _ZN4Unit10getTeamIdxEv
	mov r1, r0
	mov r0, r7
	bl _ZN9CUtilGame16getTeamPitchSideEi
	cmp r0, #1
	ldr r0, [r4, #4]
	addeq r0, r0, r5
	streq r0, [r4, #4]
	subne r0, r0, r5
	strne r0, [r4, #4]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0213FA78: .word gBall
_0213FA7C: .word gLogicThink
	arm_func_end FUN_ov132_0213fa08

	arm_func_start FUN_ov132_0213fa80
FUN_ov132_0213fa80: ; 0x0213FA80
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #4
	mov r6, r0
	mov r0, r1
	mov r5, r2
	mov r4, r3
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	moveq r7, #0xa000
	moveq r8, #0xc000
	movne r7, #0x2000
	mov r0, #0x4000
	movne r8, #0x4000
	bl _ZN6Random5RandBEm
	add r0, r7, r0
	mov r0, r0, lsl #0x10
	mov r7, r0, lsr #0x10
	mov r0, r7
	mov r1, r8
	mov r2, #0x2000
	bl _Z18IsAngleWithinRangettt
	cmp r0, #0
	addeq r0, r7, #0x8000
	moveq r0, r0, lsl #0x10
	moveq r7, r0, lsr #0x10
	ldr r1, _0213FB04 ; =0x0209A2C0
	mov r0, r6
	mov r2, r7
	mov r3, r5
	str r4, [sp]
	bl FUN_ov132_02140834
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0213FB04: .word gBall
	arm_func_end FUN_ov132_0213fa80

	arm_func_start FUN_ov132_0213fb08
FUN_ov132_0213fb08: ; 0x0213FB08
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x38
	mov r4, #0
	ldr r5, [sp, #0x60]
	str r2, [sp, #0x10]
	str r3, [sp, #0x14]
	mov r6, r1
	mov r2, r4
	mov r3, r4
	mov r7, r0
	str r4, [sp]
	str r5, [sp, #0x60]
	bl _ZN9CUtilGame19getUnitOffsideLineYEP4Unitlii
	ldr r2, [r6, #0x84]
	str r0, [sp, #0x24]
	ldr r1, [r2]
	ldr r0, [sp, #0x10]
	str r1, [sp, #0x20]
	ldr r1, [r2, #4]
	str r1, [sp, #0x1c]
	bl _Z18InvalidateFieldPosPv
	movs r0, r5
	subne r1, r4, #1
	strne r1, [r0]
	ldr r1, _0213FEE4 ; =0x0209A720
	mov r0, r7
	ldr r2, [r1, #0xd8]
	mov r1, r6
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	addne sp, sp, #0x38
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r6
	bl _Z14GetUnitTeamIdxP4Unit
	str r0, [sp, #0x18]
	mov r4, #0
	b _0213FDB8
_0213FBA0:
	ldr r1, [sp, #0x18]
	mov r0, r7
	mov r2, r4
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r5, r0
	beq _0213FDB4
	bl _ZN4Unit14isActionLockedEv
	cmp r0, #0
	bne _0213FDB4
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
	cmp r0, #0
	bne _0213FDB4
	ldr r2, _0213FEE4 ; =0x0209A720
	mov r0, r7
	ldr r2, [r2, #0xd8]
	mov r1, r5
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	bne _0213FDB4
	mov r0, r7
	mov r1, r5
	bl _ZN9CUtilGame14isUnitDefenderEP4Unit
	cmp r0, #0
	bne _0213FC34
	mov r0, #0
	str r0, [sp]
	str r0, [sp, #4]
	mov r0, r7
	mov r1, r5
	mov r2, #0
	mov r3, #1
	bl _ZN9CUtilGame19hasAnyUsableCommandEP4UnitS1_ii
	cmp r0, #0
	beq _0213FDB4
_0213FC34:
	ldr r2, [sp, #0x24]
	mov r0, r7
	mov r1, r5
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	beq _0213FDB4
	ldr r1, [r5, #0x84]
	mov r0, r7
	ldrh r2, [r1, #0x18]
	ldr r12, [r1]
	ldr r1, [r1, #4]
	str r1, [sp, #0x28]
	mov r1, r2, asr #4
	mov r2, r1, lsl #1
	add r1, r2, #1
	mov r3, r1, lsl #1
	ldr r1, _0213FEE8 ; =FX_SinCosTable_
	mov r2, r2, lsl #1
	ldrsh r10, [r1, r3]
	ldrsh r3, [r1, r2]
	mov r2, #0x18000
	umull r9, r8, r10, r2
	mov lr, r10, asr #0x1f
	mov r2, #0x18000
	mla r8, lr, r2, r8
	adds r9, r9, #0x800
	adc r2, r8, #0
	mov r8, r9, lsr #0xc
	orr r8, r8, r2, lsl #20
	mov r2, #0x18000
	umull r10, r9, r3, r2
	mov r11, r3, asr #0x1f
	mov r2, #0x18000
	adds r3, r10, #0x800
	mla r9, r11, r2, r9
	adc r2, r9, #0
	mov r3, r3, lsr #0xc
	orr r3, r3, r2, lsl #20
	ldr r2, [sp, #0x28]
	mov r1, r5
	add r9, r2, r3
	mov r2, r9
	add r8, r12, r8
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	beq _0213FDB4
	mov r0, r8
	mov r1, r9
	bl _Z18IsPosInFieldBoundsll
	cmp r0, #0
	beq _0213FDB4
	ldr r0, [r6, #0x84]
	ldr r0, [r0, #4]
	subs r2, r9, r0
	ldr r0, [r6, #0x84]
	rsbmi r2, r2, #0
	ldr r0, [r0]
	subs r1, r8, r0
	rsbmi r1, r1, #0
	mov r0, r7
	bl _ZN9CUtilGame14calcApproxDistEll
	cmp r0, #0x20000
	blt _0213FDB4
	cmp r0, #0x78000
	bgt _0213FDB4
	str r8, [sp, #0x30]
	str r9, [sp, #0x34]
	mov r0, #0x20000
	str r0, [sp]
	mov r0, r7
	add r1, sp, #0x30
	mov r2, r6
	mov r3, #0x10000
	bl FUN_ov132_02152208
	cmp r0, #0
	bne _0213FDB4
	mov r0, #0xc00
	str r0, [sp]
	ldr r0, [sp, #0x14]
	mov r1, r5
	str r0, [sp, #4]
	mov r0, r7
	mov r2, r8
	mov r3, r9
	bl FUN_01ffb56c
	cmp r0, #0
	beq _0213FDB4
	ldr r0, [sp, #0x10]
	stmia r0, {r8, r9}
	ldr r0, [sp, #0x60]
	add sp, sp, #0x38
	cmp r0, #0
	ldrnesh r1, [r5, #0x94]
	strne r1, [r0]
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213FDB4:
	add r4, r4, #1
_0213FDB8:
	cmp r4, #0xb
	blt _0213FBA0
	mov r0, r6
	mov r11, #0
	bl _Z18GetOpponentTeamIdxP4Unit
	str r0, [sp, #0x18]
	mov r4, r11
	b _0213FED0
_0213FDD8:
	ldr r1, [sp, #0x18]
	mov r0, r7
	mov r2, r4
	bl _ZN9CUtilGame16getThinkTeamUnitEii
	movs r5, r0
	beq _0213FECC
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl FUN_01ffba68
	mov r10, r0
	cmp r10, #0x20000
	bgt _0213FECC
	ldr r0, [r5, #0x84]
	ldr r2, [r0]
	ldr r1, [r0, #4]
	ldr r0, [sp, #0x20]
	sub r0, r2, r0
	add r8, r2, r0
	ldr r0, [sp, #0x1c]
	sub r0, r1, r0
	add r9, r1, r0
	mov r0, r8
	mov r1, r9
	bl _Z18IsPosInFieldBoundsll
	cmp r0, #0
	beq _0213FECC
	mov r0, r6
	bl _Z14GetUnitTeamIdxP4Unit
	ldrsh r3, [r6, #0x94]
	mov r1, r8
	mov r2, r9
	str r3, [sp]
	stmib sp, {r0, r11}
	add r0, sp, #0x2c
	str r0, [sp, #0xc]
	mov r0, r7
	mov r3, #3
	bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
	mov r5, r0
	bl _ZN4Unit14isActionLockedEv
	cmp r0, #0
	bne _0213FECC
	ldr r0, [sp, #0x2c]
	cmp r0, r10
	bgt _0213FECC
	mov r0, #0xc00
	str r0, [sp]
	ldr r0, [sp, #0x14]
	mov r1, r5
	str r0, [sp, #4]
	mov r0, r7
	mov r2, r8
	mov r3, r9
	bl FUN_01ffb56c
	cmp r0, #0
	ldrne r0, [sp, #0x10]
	addne sp, sp, #0x38
	stmneia r0, {r8, r9}
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213FECC:
	add r4, r4, #1
_0213FED0:
	cmp r4, #0xb
	blt _0213FDD8
	mov r0, #0
	add sp, sp, #0x38
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0213FEE4: .word gFieldEnvData
_0213FEE8: .word FX_SinCosTable_
	arm_func_end FUN_ov132_0213fb08

	arm_func_start FUN_ov132_0213feec
FUN_ov132_0213feec: ; 0x0213FEEC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x14
	mov r6, r2
	mov r5, r3
	mov r7, r0
	mov r11, r1
	tst r6, #0x200000
	ldr r4, [sp, #0x38]
	ldr r9, [r5, #0x84]
	mvn r8, #0
	mov r10, #0
	beq _0213FF2C
	mov r1, r5
	bl _ZN9CUtilGame14isUnitDefenderEP4Unit
	cmp r0, #0
	addne r10, r10, #1
_0213FF2C:
	mov r0, r5
	bl _ZN4Unit10getTeamIdxEv
	bl _Z23GetOpponentTeamIdxByIdxi
	str r8, [sp]
	str r0, [sp, #4]
	mov r3, #0
	str r3, [sp, #8]
	add r1, sp, #0x10
	str r1, [sp, #0xc]
	mov r0, r7
	ldmia r9, {r1, r2}
	bl _ZN9CUtilGame23findNearestUnitMatchingEllmiiii
	ldr r0, [sp, #0x10]
	cmp r0, #0x28000
	ble _0213FF7C
	add r10, r10, #1
	cmp r0, #0x50000
	addgt r10, r10, #1
	tst r6, #0x40000
	addne r10, r10, #1
_0213FF7C:
	mov r0, r11
	bl _ZN4Unit10getTeamIdxEv
	mov r8, r0
	ldr r2, [r9, #4]
	mov r0, r7
	mov r1, r11
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	mov r0, #0x200
	str r0, [sp]
	mov r0, #0
	str r0, [sp, #4]
	mov r0, r7
	mov r1, r5
	addeq r10, r10, #1
	ldmia r9, {r2, r3}
	bl FUN_01ffb56c
	cmp r0, #0
	mov r0, r11
	addne r10, r10, #1
	bl _Z20GetOpponentPitchSideP4Unit
	bl _Z14GetPenaltyAreai
	add r1, r7, r8, lsl #2
	ldr r1, [r1, #0x28c]
	tst r1, #0x10
	beq _0214001C
	ldr r1, [r0, #8]
	ldr r0, [r0]
	ldr r2, [r9]
	add r0, r0, r1
	cmp r2, r0, asr #1
	ble _02140008
	add r10, r10, #1
	cmp r2, r1
	addgt r10, r10, #1
_02140008:
	ldr r0, [r4]
	cmp r2, r0
	movgt r0, #1
	mvnle r0, #0
	b _02140058
_0214001C:
	tst r1, #0x20
	beq _0214005C
	ldr r1, [r0]
	ldr r0, [r0, #8]
	ldr r2, [r9]
	add r0, r1, r0
	cmp r2, r0, asr #1
	bge _02140048
	add r10, r10, #1
	cmp r2, r1
	addlt r10, r10, #1
_02140048:
	ldr r0, [r4]
	cmp r2, r0
	movlt r0, #1
	mvnge r0, #0
_02140058:
	add r10, r10, r0
_0214005C:
	tst r6, #0x10000
	beq _0214007C
	ldr r1, [sp, #0x3c]
	ldr r0, [sp, #0x40]
	cmp r1, r0
	movlt r0, #1
	mvnge r0, #0
	add r10, r10, r0
_0214007C:
	tst r6, #0x20000
	beq _0214009C
	ldr r1, [sp, #0x3c]
	ldr r0, [sp, #0x40]
	cmp r1, r0
	movgt r0, #1
	mvnle r0, #0
	add r10, r10, r0
_0214009C:
	mov r0, r7
	mov r1, r8
	bl _ZN9CUtilGame18getTeamTacticsModeEi
	cmp r0, #0
	beq _021400D4
	cmp r0, #1
	beq _021400C4
	cmp r0, #2
	beq _021400CC
	b _021400D4
_021400C4:
	mov r8, #2
	b _021400D8
_021400CC:
	mov r8, #0
	b _021400D8
_021400D4:
	mov r8, #1
_021400D8:
	tst r6, #0x80000
	beq _02140108
	mov r0, r5
	bl _Z16GetUnitPitchSideP4Unit
	mov r3, r0
	ldr r1, [r4, #4]
	ldr r2, [r9, #4]
	mov r0, r7
	bl _ZN9CUtilGame19isYCoordAheadOnSideElli
	cmp r0, #0
	addeq r10, r10, r8
	subne r10, r10, r8
_02140108:
	mov r0, #3
	bl _ZN6Random5RandBEm
	add r0, r10, r0
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	arm_func_end FUN_ov132_0213feec

	arm_func_start FUN_ov132_0214011c
FUN_ov132_0214011c: ; 0x0214011C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x40
	mov r9, r1
	mov r10, r0
	mov r0, r9
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
	ldr r8, [sp, #0x70]
	mvn r6, #0
	bl _Z14GetUnitTeamIdxP4Unit
	mov r0, r9
	bl _Z16GetUnitPitchSideP4Unit
	ldr r1, _0214043C ; =0x0209A720
	str r0, [sp, #0x18]
	ldr r2, [r1, #0xd4]
	mov r0, #0
	str r2, [sp, #0x38]
	ldr r1, [r1, #0xd8]
	str r0, [sp, #0x14]
	str r1, [sp, #0x3c]
	ldr r1, [sp, #0x14]
	mov r0, r9
	sub r11, r1, #0x80000001
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	beq _0214019C
	mov r0, r10
	bl _ZN9CUtilGame19getActiveUnitRadiusEP4Unit
	cmp r0, #0
	ldreq r0, [sp, #0x14]
	addeq sp, sp, #0x40
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0214019C:
	and r0, r8, #0x10000
	str r0, [sp, #0x20]
	and r0, r8, #0x800000
	str r0, [sp, #0x24]
	ldr r0, [sp, #0x68]
	mov r5, #0
	str r0, [sp, #0x1c]
	ldr r0, [sp, #0x6c]
	str r0, [sp, #0x28]
	b _021402E4
_021401C4:
	ldr r0, [sp, #0x1c]
	mov r1, r5, lsl #1
	ldrh r0, [r0, r1]
	mov r1, #0
	bl _Z18FindActiveUnitByNoti
	movs r4, r0
	beq _021402E0
	bl _ZN4Unit14isActionLockedEv
	cmp r0, #0
	bne _021402E0
	mov r0, r10
	mov r1, r4
	mov r2, r9
	bl _ZN9CUtilGame10isSameUnitEP4UnitS1_
	cmp r0, #0
	bne _021402E0
	ldr r3, [r4, #0x84]
	ldr r1, _02140440 ; =0x0209A2C0
	ldr r2, [r3]
	mov r0, r10
	str r2, [sp, #0x30]
	ldr r3, [r3, #4]
	add r2, sp, #0x30
	str r3, [sp, #0x34]
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	mov r7, r0
	ldr r0, [sp, #0x20]
	cmp r0, #0
	bne _02140240
	cmp r7, #0x20000
	blt _021402E0
_02140240:
	ldr r0, [sp, #0x30]
	ldr r1, [sp, #0x34]
	bl _Z18IsPosInFieldBoundsll
	cmp r0, #0
	beq _021402E0
	str r8, [sp]
	add r0, sp, #0x2c
	str r0, [sp, #4]
	mov r0, r10
	mov r1, r9
	mov r2, r4
	add r3, sp, #0x30
	bl FUN_01ffb43c
	cmp r0, #0
	beq _021402E0
	ldr r0, [sp, #0x24]
	cmp r0, #0
	beq _02140294
	mov r0, #0x64
	bl _ZN6Random5RandBEm
	b _021402B0
_02140294:
	add r0, sp, #0x38
	stmia sp, {r0, r7, r11}
	mov r0, r10
	mov r1, r9
	mov r2, r8
	mov r3, r4
	bl FUN_ov132_0213feec
_021402B0:
	cmp r6, #0
	blt _021402C4
	ldr r1, [sp, #0x14]
	cmp r0, r1
	ble _021402E0
_021402C4:
	ldrsh r6, [r4, #0x94]
	str r0, [sp, #0x14]
	ldr r1, [sp, #0x30]
	ldr r0, [sp, #0x34]
	mov r11, r7
	str r1, [sp, #0x38]
	str r0, [sp, #0x3c]
_021402E0:
	add r5, r5, #1
_021402E4:
	ldr r0, [sp, #0x28]
	cmp r5, r0
	blt _021401C4
	mvn r1, #0
	cmp r6, r1
	mov r4, #0
	bgt _02140324
	ldr r0, [sp, #0x10]
	str r1, [r0]
	ldr r0, [sp, #0xc]
	mov r1, #0x80000000
	str r1, [r0]
	str r1, [r0, #4]
	add sp, sp, #0x40
	mov r0, r4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02140324:
	mov r0, r6
	bl _Z7GetUniti
	ldr r3, _02140444 ; =0x00000266
	mov r1, r0
	umull r2, r5, r11, r3
	adds r0, r2, #0x800
	mov r2, r0, lsr #0xc
	mla r5, r11, r4, r5
	mov r0, r11, asr #0x1f
	mla r5, r0, r3, r5
	adc r0, r5, r4
	orr r2, r2, r0, lsl #20
	tst r8, #0x4000
	mov r3, #0x800
	beq _0214037C
	mov r0, #0x10000
	stmia sp, {r0, r2}
	add r2, sp, #0x38
	mov r0, r10
	mov r3, r2
	bl FUN_ov132_0214d5f4
	b _02140414
_0214037C:
	tst r8, #0x2000
	beq _021403F4
	ldr r1, [r9, #0x84]
	ldr r0, _02140448 ; =FX_SinCosTable_
	ldrh r8, [r1, #0x18]
	ldr r7, [sp, #0x38]
	ldr r5, [sp, #0x3c]
	mov r8, r8, asr #4
	mov r8, r8, lsl #1
	add r8, r8, #1
	mov r8, r8, lsl #1
	ldrsh r8, [r0, r8]
	smull r9, r8, r2, r8
	adds r9, r9, r3
	adc r8, r8, r4
	mov r9, r9, lsr #0xc
	orr r9, r9, r8, lsl #20
	add r7, r7, r9
	str r7, [sp, #0x38]
	ldrh r1, [r1, #0x18]
	mov r1, r1, asr #4
	mov r1, r1, lsl #2
	ldrsh r0, [r0, r1]
	smull r1, r0, r2, r0
	adds r1, r1, r3
	adc r0, r0, r4
	mov r1, r1, lsr #0xc
	orr r1, r1, r0, lsl #20
	add r0, r5, r1
	b _02140410
_021403F4:
	tst r8, #0x1000
	beq _02140414
	ldr r1, [sp, #0x18]
	mov r0, r10
	bl _ZN9CUtilGame22getSignedForwardOffsetEil
	ldr r1, [sp, #0x3c]
	add r0, r1, r0
_02140410:
	str r0, [sp, #0x3c]
_02140414:
	ldr r0, [sp, #0x10]
	ldr r1, [sp, #0xc]
	str r6, [r0]
	ldr r2, [sp, #0x38]
	mov r0, #1
	str r2, [r1]
	ldr r2, [sp, #0x3c]
	str r2, [r1, #4]
	add sp, sp, #0x40
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0214043C: .word gFieldEnvData
_02140440: .word gBall
_02140444: .word 0x00000266
_02140448: .word FX_SinCosTable_
	arm_func_end FUN_ov132_0214011c

	arm_func_start FUN_ov132_0214044c
FUN_ov132_0214044c: ; 0x0214044C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x24
	mov r7, r1
	mov r8, r0
	mov r0, r7
	mov r6, r2
	mov r5, r3
	bl _Z14GetUnitTeamIdxP4Unit
	ldr r0, _021404C0 ; =0x00060001
	add r4, sp, #0xc
	str r0, [sp]
	mov r0, #0
	str r0, [sp, #4]
	mov r0, r8
	mov r1, r7
	mov r2, r4
	mov r3, #0xb
	bl _ZN9CUtilGame23collectActiveMatchUnitsEP4UnitPtimi
	str r4, [sp]
	str r0, [sp, #4]
	ldr r12, [sp, #0x40]
	mov r1, r7
	mov r2, r6
	mov r3, r5
	mov r0, r8
	str r12, [sp, #8]
	bl FUN_ov132_0214011c
	add sp, sp, #0x24
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_021404C0: .word 0x00060001
	arm_func_end FUN_ov132_0214044c

	arm_func_start FUN_ov132_021404c4
FUN_ov132_021404c4: ; 0x021404C4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x24
	mov r8, r1
	mov r9, r0
	mov r0, r8
	mov r7, r2
	mov r6, r3
	bl _Z14GetUnitTeamIdxP4Unit
	ldr r0, _0214058C ; =0x00060010
	add r4, sp, #0xc
	str r0, [sp]
	mov r10, #0
	mov r0, r9
	mov r1, r8
	mov r2, r4
	mov r3, #0xb
	str r10, [sp, #4]
	bl _ZN9CUtilGame23collectActiveMatchUnitsEP4UnitPtimi
	movs r5, r0
	addeq sp, sp, #0x24
	moveq r0, r10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r10, _02140590 ; =gLogicThink
	mov r12, #1
	mov r0, r10
	mov r1, r4
	mov r2, r5
	mov r3, #0xa1
	str r12, [sp]
	bl _ZN11CLogicThink14sortUnitIdListEPtiii
	mov r0, r10
	bl _ZN11CLogicThink12isMiniBattleEv
	cmp r0, #0
	bne _02140558
	cmp r5, #3
	movgt r5, #3
	b _02140560
_02140558:
	cmp r5, #2
	movgt r5, #2
_02140560:
	add r0, sp, #0xc
	stmia sp, {r0, r5}
	ldr r4, _02140594 ; =0x0081080F
	mov r0, r9
	mov r1, r8
	mov r2, r7
	mov r3, r6
	str r4, [sp, #8]
	bl FUN_ov132_0214011c
	add sp, sp, #0x24
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_0214058C: .word 0x00060010
_02140590: .word gLogicThink
_02140594: .word 0x0081080F
	arm_func_end FUN_ov132_021404c4

	arm_func_start FUN_ov132_02140598
FUN_ov132_02140598: ; 0x02140598
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x14
	ldr r7, _02140670 ; =0x0209A2C0
	add r4, sp, #0xc
	mov r5, r1
	str r4, [sp]
	mov r1, r7
	mov r3, #0x32000
	mov r6, r0
	mov r8, r2
	ldr r4, _02140674 ; =0x000186A0
	bl FUN_ov132_02140d20
	add r12, sp, #4
	mov r0, r6
	mov r1, r7
	mov r2, r8
	mov r3, #0x96000
	str r12, [sp]
	bl FUN_ov132_02140d20
	ldr r1, _02140678 ; =0x00010011
	mov r0, r6
	str r1, [sp]
	ldr r2, [sp, #0xc]
	ldr r3, [sp, #0x10]
	mov r1, r5
	bl _ZN9CUtilGame19calcShootCurveAngleEv
	cmp r0, #0
	ldr r2, [sp, #8]
	mov r0, r6
	mov r1, r5
	movne r4, #1
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	ldr r1, [r5, #0x84]
	beq _0214063C
	ldr r0, [sp, #8]
	ldr r1, [r1, #4]
	subs r0, r1, r0
	rsbmi r0, r0, #0
	add r4, r4, r0, asr #12
	b _02140650
_0214063C:
	ldr r0, [sp, #8]
	ldr r1, [r1, #4]
	subs r0, r1, r0
	rsbmi r0, r0, #0
	sub r4, r4, r0, asr #12
_02140650:
	ldr r0, [sp, #4]
	ldr r1, [sp, #8]
	bl _Z18IsPosInFieldBoundsll
	cmp r0, #0
	addeq r4, r4, #0xa
	mov r0, r4
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02140670: .word gBall
_02140674: .word 0x000186A0
_02140678: .word 0x00010011
	arm_func_end FUN_ov132_02140598

	arm_func_start FUN_ov132_0214067c
FUN_ov132_0214067c: ; 0x0214067C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x10
	mov r9, r1
	mov r10, r0
	mov r0, r9
	str r2, [sp, #4]
	bl _ZN4Unit10isAwaySideEv
	cmp r0, #0
	beq _021406CC
	mov r0, r10
	bl _ZN9CUtilGame19getActiveUnitRadiusEP4Unit
	cmp r0, #0
	bne _021406CC
	ldr r0, [sp, #4]
	cmp r0, #0
	beq _021406C0
	bl _Z18InvalidateFieldPosPv
_021406C0:
	add sp, sp, #0x10
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_021406CC:
	ldr r0, [sp, #0x38]
	cmp r0, #0
	movle r0, #0x8c000
	strle r0, [sp, #0x38]
	mov r0, r9
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	mov r8, #0x4000
	mov r0, r9
	movne r8, #0xc000
	bl _Z16GetUnitPitchSideP4Unit
	mov r7, #0
	mov r11, #0xc000
	cmp r0, #0
	movne r11, #0x4000
	mov r5, r7
	b _02140750
_02140710:
	mov r0, r5, lsl #0x1c
	mov r6, r0, lsr #0x10
	mov r0, r10
	mov r1, r9
	mov r2, r6
	bl FUN_ov132_02140598
	mov r4, r0
	ldr r2, _02140794 ; =0x00002AAA
	mov r0, r6
	mov r1, r8
	bl _Z18IsAngleWithinRangettt
	cmp r0, #0
	cmpne r4, r7
	movgt r11, r6
	movgt r7, r4
	add r5, r5, #1
_02140750:
	cmp r5, #0x10
	blt _02140710
	add r4, sp, #8
	ldr r3, [sp, #0x38]
	ldr r1, _02140798 ; =0x0209A2C0
	mov r0, r10
	mov r2, r11
	str r4, [sp]
	bl FUN_ov132_02140d20
	ldr r2, [sp, #8]
	ldr r1, [sp, #4]
	mov r0, #1
	str r2, [r1]
	ldr r2, [sp, #0xc]
	str r2, [r1, #4]
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02140794: .word 0x00002AAA
_02140798: .word gBall
	arm_func_end FUN_ov132_0214067c

	arm_func_start _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData
_ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData: ; 0x0214079C
	ldrh r0, [r1]
	mov r3, #0
	add r0, r0, #0xfd
	add r0, r0, #0xff00
	mov r0, r0, lsl #0x10
	mov r2, r0, lsr #0x10
	cmp r2, #0xb
	bhi _021407CC
	mov r1, #1
	add r0, r1, #0x920
	tst r0, r1, lsl r2
	movne r3, r1
_021407CC:
	mov r0, #1
	cmp r3, #0
	moveq r0, #0
	bx lr
	arm_func_end _ZN9CUtilGame17isBallChaseActionEPK16SThinkActionData

	arm_func_start FUN_ov132_021407dc
FUN_ov132_021407dc: ; 0x021407DC
	stmfd sp!, {r3, r4, r5, lr}
	ldr r12, [r3]
	ldr r5, [sp, #0x10]
	ldmia r2, {r0, r4}
	ldr r2, [r3, #4]
	sub r3, r12, r0
	mul r3, r5, r3
	sub r2, r2, r4
	mul lr, r5, r2
	ldr r12, _02140830 ; =0x51EB851F
	mov r2, r3, lsr #0x1f
	smull r3, r5, r12, r3
	add r5, r2, r5, asr #5
	add r3, r0, r5
	smull r0, r2, r12, lr
	mov r0, lr, lsr #0x1f
	add r2, r0, r2, asr #5
	add r0, r4, r2
	str r3, [r1]
	str r0, [r1, #4]
	ldmfd sp!, {r3, r4, r5, pc}
_02140830: .word 0x51EB851F
	arm_func_end FUN_ov132_021407dc

	arm_func_start FUN_ov132_02140834
FUN_ov132_02140834: ; 0x02140834
	stmfd sp!, {r4, lr}
	mov r0, r2, asr #4
	mov r4, r0, lsl #1
	add r0, r4, #1
	ldr r2, _021408A0 ; =FX_SinCosTable_
	mov r12, r0, lsl #1
	mov r0, r4, lsl #1
	ldrsh r12, [r2, r12]
	ldrsh r2, [r2, r0]
	ldr r0, [r1]
	smull r12, lr, r3, r12
	adds r4, r12, #0x800
	smull r12, r2, r3, r2
	adc lr, lr, #0
	adds r3, r12, #0x800
	mov r4, r4, lsr #0xc
	orr r4, r4, lr, lsl #20
	adc r2, r2, #0
	mov r3, r3, lsr #0xc
	ldr r12, [sp, #8]
	add r4, r0, r4
	ldr r0, [r1, #4]
	orr r3, r3, r2, lsl #20
	str r4, [r12]
	add r0, r0, r3
	str r0, [r12, #4]
	ldmfd sp!, {r4, pc}
_021408A0: .word FX_SinCosTable_
	arm_func_end FUN_ov132_02140834

	arm_func_start _ZN9CUtilGame19calcPassTargetErrorEP4Unit
_ZN9CUtilGame19calcPassTargetErrorEP4Unit: ; 0x021408A4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x28
	mov r7, r1
	mov r8, r0
	mov r0, r7
	mov r6, r2
	mov r5, r3
	mov r4, #0
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	mov r0, r8
	bl _ZN9CUtilGame19isTeamKeeperEnabledEi
	cmp r0, #0
	addeq sp, sp, #0x28
	moveq r0, r4
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r0, [r7, #0x84]
	ldrh r0, [r0, #0x16]
	tst r0, #0x1000
	movne r0, #1
	moveq r0, r4
	cmp r0, #0
	addne sp, sp, #0x28
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r0, r7
	bl _Z16GetUnitPitchSideP4Unit
	mov r3, r0
	ldr r1, [sp, #0x4c]
	mov r0, r8
	mov r2, r5
	bl _ZN9CUtilGame19isYCoordAheadOnSideElli
	cmp r0, #0
	addne sp, sp, #0x28
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r0, [sp, #0x50]
	cmp r0, #0
	addne sp, sp, #0x28
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r1, _02140A40 ; =0x0209A720
	mov r0, r7
	ldr r2, [r1, #0xec]
	sub r2, r2, #0x4000
	str r2, [sp, #0x18]
	ldr r1, [r1, #0xf4]
	add r1, r1, #0x4000
	str r1, [sp, #0x20]
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	mov r0, r8
	mov r2, r4
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [sp, #0x48]
	str r0, [sp, #0x1c]
	str r1, [sp, #0x10]
	ldr r1, [sp, #0x4c]
	str r0, [sp, #0x24]
	str r1, [sp, #0x14]
	mov r0, r8
	mov r1, r7
	str r6, [sp, #8]
	str r5, [sp, #0xc]
	bl _ZN9CUtilGame16getUnitPassRangeEP4Unit
	add r9, sp, #8
	mov r1, r0, lsl #1
	mov r0, r9
	bl _Z18ClampCoordToBoundsll
	mov r0, r7
	bl _Z20GetOpponentPitchSideP4Unit
	mov r3, r0
	ldr r1, [sp, #0x48]
	ldr r2, [sp, #0x4c]
	mov r0, r8
	bl FUN_ov132_0214ecd4
	cmp r0, #0
	addeq sp, sp, #0x28
	moveq r0, r4
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	add r1, sp, #0x18
	add r2, sp, #0
	mov r0, r9
	bl _Z20IsPointInsideGoalBoxll
	cmp r0, #0
	addeq sp, sp, #0x28
	moveq r0, r4
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r0, [sp, #0x50]
	cmp r0, #0
	bne _02140A34
	mov r0, r8
	mov r1, r7
	mov r2, r6
	mov r3, r5
	bl _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
	cmp r0, #0
	addeq sp, sp, #0x28
	moveq r0, r4
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02140A34:
	mov r0, #1
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02140A40: .word gFieldEnvData
	arm_func_end _ZN9CUtilGame19calcPassTargetErrorEP4Unit

	arm_func_start _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll
_ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll: ; 0x02140A44
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x14
	ldr r8, _02140B04 ; =0x0209A720
	mov r6, r1
	ldr r4, [r8, #0xec]
	ldr r1, [r8, #0xf4]
	mov r7, r0
	sub r12, r4, #0x4000
	add r1, r1, #0x4000
	mov r0, r6
	mov r5, r2
	mov r4, r3
	str r12, [sp, #4]
	str r1, [sp, #0xc]
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	mov r0, r7
	mov r2, #0
	bl _ZN9CUtilGame12getGoalLineYEil
	ldr r1, [r8, #0xec]
	str r0, [sp, #8]
	str r0, [sp, #0x10]
	cmp r5, r1
	bge _02140AC4
	str r0, [sp]
	ldr r3, [r8, #0xec]
_02140AAC:
	mov r0, r7
	mov r1, r5
	mov r2, r4
	bl _ZN9CUtilGame19calcApproxCoordDistEllll
	mov r4, r0
	b _02140AE4
_02140AC4:
	ldr r1, [r8, #0xf4]
	cmp r5, r1
	ble _02140ADC
	str r0, [sp]
	ldr r3, [r8, #0xf4]
	b _02140AAC
_02140ADC:
	subs r4, r0, r4
	rsbmi r4, r4, #0
_02140AE4:
	mov r0, r7
	mov r1, r6
	bl _ZN9CUtilGame16getUnitPassRangeEP4Unit
	cmp r4, r0
	movgt r0, #0
	movle r0, #1
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02140B04: .word gFieldEnvData
	arm_func_end _ZN9CUtilGame22isUnitInLongShootRangeEP4Unitll

	arm_func_start _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
_ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence: ; 0x02140B08
	stmfd sp!, {r3, lr}
	ldr r0, [r0, #0x198]
	ldr r3, [r0]
	ldr r3, [r3, #0x20]
	blx r3
	ldmfd sp!, {r3, pc}
	arm_func_end _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence

	arm_func_start _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei
_ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei: ; 0x02140B20
	stmfd sp!, {r3, lr}
	ldr r0, [r0, #0x198]
	ldr r12, [r0]
	ldr r12, [r12, #0x24]
	blx r12
	ldmfd sp!, {r3, pc}
	arm_func_end _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei

	arm_func_start _ZN9CUtilGame26clampPosOutsidePenaltyAreaEiP18SUnitFieldPresenceP8FieldPos
_ZN9CUtilGame26clampPosOutsidePenaltyAreaEiP18SUnitFieldPresenceP8FieldPos: ; 0x02140B38
	stmfd sp!, {r3, lr}
	ldr r0, [r0, #0x198]
	ldr r12, [r0]
	ldr r12, [r12, #0x28]
	blx r12
	ldmfd sp!, {r3, pc}
	arm_func_end _ZN9CUtilGame26clampPosOutsidePenaltyAreaEiP18SUnitFieldPresenceP8FieldPos

	arm_func_start _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos
_ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos: ; 0x02140B50
	stmfd sp!, {r3, lr}
	ldr r0, [r0, #0x198]
	ldr r3, [r0]
	ldr r3, [r3, #0x2c]
	blx r3
	ldmfd sp!, {r3, pc}
	arm_func_end _ZN9CUtilGame18isPosInPenaltyAreaEiP8FieldPos

	arm_func_start _ZN9CUtilGame20calcPassFlightFramesEll
_ZN9CUtilGame20calcPassFlightFramesEll: ; 0x02140B68
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x84
	movs r8, r1
	mov r9, r0
	mov r10, #0
	mov r7, r2
	mov r6, r3
	addeq sp, sp, #0x84
	moveq r0, r10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r5, [r8, #0x84]
	cmp r5, #0
	addeq sp, sp, #0x84
	moveq r0, r10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r8
	bl _Z20GetOpponentPitchSideP4Unit
	mov r1, r0
	mov r0, r9
	bl _ZN9CUtilGame19isTeamKeeperEnabledEi
	cmp r0, #0
	addeq sp, sp, #0x84
	moveq r0, r10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r0, [r9, #0x198]
	ldr r1, [r0]
	ldr r1, [r1, #0x18]
	blx r1
	cmp r0, #0
	addeq sp, sp, #0x84
	moveq r0, r10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r8
	bl _Z18GetOpponentTeamIdxP4Unit
	mov r1, r0
	mov r0, r9
	bl FUN_ov132_021448c8
	cmp r0, #0
	beq _02140C24
	ldr r2, [r0, #4]
	mov r0, r9
	mov r1, r8
	bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
	cmp r0, #0
	addne sp, sp, #0x84
	movne r0, r10
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02140C24:
	add r4, sp, #0x24
	ldr r0, _02140D18 ; =0x0209A2C0
	mov r1, r4
	mov r2, #0x60
	bl MI_CpuCopy8
	mov r0, r9
	bl _ZN9CUtilGame14getBallZoneIdxEv
	stmia sp, {r0, r4, r10}
	mov r1, r7
	mov r2, r6
	mov r0, r9
	mov r3, #0x11
	bl _ZN9CUtilGame18launchGoalKickBallEv
	cmp r0, #0
	addeq sp, sp, #0x84
	moveq r0, r10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r8
	bl _Z20GetOpponentPitchSideP4Unit
	add r6, sp, #0xc
	mov r2, r0
	mov r0, r9
	mov r1, r4
	mov r3, #0x1e
	str r6, [sp]
	bl _ZN9CUtilGame17launchThrowInBallEv
	mov r0, r8
	bl _Z20GetOpponentPitchSideP4Unit
	cmp r0, #0
	bne _02140CD0
	ldr r0, _02140D1C ; =0x0209A720
	ldr r1, [r0, #0x13c]
	str r1, [sp, #0x14]
	ldr r1, [r0, #0x140]
	str r1, [sp, #0x18]
	ldr r1, [r0, #0x144]
	str r1, [sp, #0x1c]
	ldr r1, [r0, #0x148]
	str r1, [sp, #0x20]
	ldr r1, [r0, #0xfc]
	str r1, [sp, #0x14]
	ldr r0, [r0, #0x104]
	b _02140D00
_02140CD0:
	ldr r0, _02140D1C ; =0x0209A720
	ldr r1, [r0, #0x12c]
	str r1, [sp, #0x14]
	ldr r1, [r0, #0x130]
	str r1, [sp, #0x18]
	ldr r1, [r0, #0x134]
	str r1, [sp, #0x1c]
	ldr r1, [r0, #0x138]
	str r1, [sp, #0x20]
	ldr r1, [r0, #0xec]
	str r1, [sp, #0x14]
	ldr r0, [r0, #0xf4]
_02140D00:
	str r0, [sp, #0x1c]
	add r0, sp, #0x14
	mov r1, r5
	bl _Z17FieldRectContainsPK9FieldRectPK8FieldPos
	add sp, sp, #0x84
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02140D18: .word gBall
_02140D1C: .word gFieldEnvData
	arm_func_end _ZN9CUtilGame20calcPassFlightFramesEll

	arm_func_start FUN_ov132_02140d20
FUN_ov132_02140d20: ; 0x02140D20
	stmfd sp!, {r4, lr}
	mov r0, r2, asr #4
	mov r4, r0, lsl #1
	add r0, r4, #1
	ldr r2, _02140D94 ; =FX_SinCosTable_
	mov r12, r0, lsl #1
	mov r0, r4, lsl #1
	ldrsh r12, [r2, r12]
	ldrsh r2, [r2, r0]
	ldr r0, [r1]
	smull r12, lr, r3, r12
	adds r4, r12, #0x800
	smull r12, r2, r3, r2
	adc lr, lr, #0
	adds r3, r12, #0x800
	mov r4, r4, lsr #0xc
	orr r4, r4, lr, lsl #20
	adc r2, r2, #0
	mov r3, r3, lsr #0xc
	ldr r12, [sp, #8]
	sub r4, r0, r4
	ldr r0, [r1, #4]
	orr r3, r3, r2, lsl #20
	str r4, [r12]
	sub r1, r0, r3
	str r1, [r12, #4]
	ldr r0, [r12]
	bl _Z18IsPosInFieldBoundsll
	ldmfd sp!, {r4, pc}
_02140D94: .word FX_SinCosTable_
	arm_func_end FUN_ov132_02140d20

	arm_func_start _ZN9CUtilGame19calcBallLaunchSpeedElltliii
_ZN9CUtilGame19calcBallLaunchSpeedElltliii: ; 0x02140D98
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	movs r7, r2
	mov r8, r0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	cmp r7, #0
	blt _02140DBC
	cmp r3, #0x4000
	blo _02140DC4
_02140DBC:
	mov r0, #0x80000000
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02140DC4:
	ldrb r0, [sp, #0x28]
	ldr r5, [sp, #0x20]
	ldr r2, [sp, #0x24]
	cmp r0, #0
	sub r4, r5, r2
	beq _02140DE8
	cmp r5, r2
	movge r0, #0x80000000
	ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02140DE8:
	mov r0, r3, asr #4
	mov r3, r0, lsl #1
	ldr r2, _02140EB8 ; =FX_SinCosTable_
	mov r0, r3, lsl #1
	ldrsh r6, [r2, r0]
	cmp r6, #0
	addne r0, r3, #1
	movne r0, r0, lsl #1
	ldrnesh r5, [r2, r0]
	cmpne r5, #0
	moveq r0, #0x80000000
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r9, [sp, #0x2c]
	cmp r9, #0
	bne _02140E34
	mov r0, r8
	mov r2, #2
	bl _ZN9CUtilGame16calcMaxBallSpeedEP4Uniti
	mov r9, r0
_02140E34:
	mov r0, r8
	mov r1, r9
	bl FUN_ov132_0214105c
	cmp r7, r0
	movgt r0, r9
	ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	smull r0, r2, r6, r7
	adds r3, r0, #0x800
	smull r1, r0, r4, r5
	adc r2, r2, #0
	adds r1, r1, #0x800
	mov r3, r3, lsr #0xc
	adc r0, r0, #0
	mov r1, r1, lsr #0xc
	orr r3, r3, r2, lsl #20
	orr r1, r1, r0, lsl #20
	add r2, r1, r3, lsl #1
	smull r1, r0, r2, r5
	adds r2, r1, #0x800
	adc r1, r0, #0
	mov r0, r2, lsr #0xc
	orr r0, r0, r1, lsl #20
	bl FX_Sqrt
	ldr r2, _02140EBC ; =0x021602C0
	mov r1, r0
	ldr r0, [r2, #0x18]
	smull r3, r2, r0, r7
	adds r0, r3, #0x800
	adc r2, r2, #0
	mov r0, r0, lsr #0xc
	orr r0, r0, r2, lsl #20
	bl FX_Div
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02140EB8: .word FX_SinCosTable_
_02140EBC: .word gMatchPhysicsConsts
	arm_func_end _ZN9CUtilGame19calcBallLaunchSpeedElltliii

	arm_func_start FUN_ov132_02140ec0
FUN_ov132_02140ec0: ; 0x02140EC0
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r5, r1
	mov r6, r0
	ldr r0, [r5, #0x3c]
	ldr r1, _02140F14 ; =0x00009CCD
	mov r7, r2
	bl FX_Div
	mov r4, r0
	ldr r0, [r5, #0x38]
	ldrh r2, [r5, #0x52]
	smull r3, r1, r0, r4
	str r7, [sp]
	adds r0, r3, #0x800
	adc r12, r1, #0
	mov r3, r0, lsr #0xc
	mov r0, r6
	add r1, r5, #0x20
	orr r3, r3, r12, lsl #20
	bl FUN_ov132_02140834
	mov r0, r4
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02140F14: .word 0x00009CCD
	arm_func_end FUN_ov132_02140ec0

	arm_func_start _ZN9CUtilGame21calcShootLaunchParamsEll
_ZN9CUtilGame21calcShootLaunchParamsEll: ; 0x02140F18
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	smull r4, r0, r1, r1
	mov r2, r2, asr #4
	mov r6, r2, lsl #1
	adds r4, r4, #0x800
	add r5, r6, #1
	adc r0, r0, #0
	mov r2, r4, lsr #0xc
	mov r4, r5, lsl #1
	ldr r7, _02141054 ; =FX_SinCosTable_
	mov r6, r6, lsl #1
	ldrsh r6, [r7, r6]
	mov r5, #0
	cmp r1, #0
	orr r2, r2, r0, lsl #20
	ldrsh r12, [r7, r4]
	mov lr, #0x800
	moveq r0, r5
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	smull r1, r0, r6, r12
	adds r1, r1, lr
	adc r0, r0, r5
	mov r1, r1, lsr #0xc
	orr r1, r1, r0, lsl #20
	smull r1, r0, r2, r1
	adds r1, r1, lr
	adc r0, r0, r5
	mov r1, r1, lsr #0xc
	orr r1, r1, r0, lsl #20
	mov r4, r1, lsl #1
	cmp r3, #0
	mov r1, r2, asr #0x1f
	mov r0, r12, asr #0x1f
	rsb r4, r4, #0
	beq _02140FF8
	mov r6, r3, asr #0x1f
	umull r8, r7, r2, r3
	mla r7, r2, r6, r7
	umull r6, r2, r12, r12
	mla r2, r12, r0, r2
	adds r8, r8, lr
	mla r7, r1, r3, r7
	adc r3, r7, r5
	adds r1, r6, lr
	mla r2, r0, r12, r2
	mov r6, r8, lsr #0xc
	adc r0, r2, r5
	mov r1, r1, lsr #0xc
	orr r6, r6, r3, lsl #20
	orr r1, r1, r0, lsl #20
	smull r1, r0, r6, r1
	adds r1, r1, lr
	adc r0, r0, r5
	mov r1, r1, lsr #0xc
	orr r1, r1, r0, lsl #20
	rsb r5, r1, #0
_02140FF8:
	ldr r6, _02141058 ; =0x00009CCD
	mov r1, r4
	mov r0, r6
	mov r2, r5
	mov r3, #1
	bl FUN_020401b8
	mov r7, r0
	mov r0, r6
	mov r1, r4
	mov r2, r5
	mov r3, #0
	bl FUN_020401b8
	ldrb r1, [sp, #0x18]
	cmp r1, #0
	beq _02141044
	cmp r7, r0
	movle r7, r0
	mov r0, r7
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02141044:
	cmp r7, r0
	movge r7, r0
	mov r0, r7
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02141054: .word FX_SinCosTable_
_02141058: .word 0x00009CCD
	arm_func_end _ZN9CUtilGame21calcShootLaunchParamsEll

	arm_func_start FUN_ov132_0214105c
FUN_ov132_0214105c: ; 0x0214105C
	ldr r0, _021410A8 ; =0x021602C0
	ldr r2, _021410AC ; =0x5397829D
	ldr r0, [r0, #0x14]
	mov r3, #0xa
	smull r12, r0, r1, r0
	adds r12, r12, #0x800
	adc r0, r0, #0
	mov r12, r12, lsr #0xc
	orr r12, r12, r0, lsl #20
	smull r12, r0, r1, r12
	adds r1, r12, #0x800
	adc r0, r0, #0
	mov r1, r1, lsr #0xc
	orr r1, r1, r0, lsl #20
	mov r0, r1, lsr #0x1f
	smull r1, r12, r2, r1
	add r12, r0, r12, asr #4
	mul r0, r12, r3
	bx lr
_021410A8: .word gMatchPhysicsConsts
_021410AC: .word 0x5397829D
	arm_func_end FUN_ov132_0214105c

	arm_func_start _ZN9CUtilGame20calcThrowInArcParamsEll
_ZN9CUtilGame20calcThrowInArcParamsEll: ; 0x021410B0
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x10
	movs r5, r2
	mov r7, r0
	mov r6, r1
	mov r4, r3
	addmi sp, sp, #0x10
	movmi r0, #0
	ldmmifd sp!, {r4, r5, r6, r7, r8, pc}
	ldr r2, _02141170 ; =0x66666667
	mov r3, r5, asr #0xc
	smull r1, r0, r2, r3
	mov r1, r3, lsr #0x1f
	adds r0, r1, r0, asr #2
	addeq sp, sp, #0x10
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	bl _ZN6Random5RandBEm
	ldr r2, [r6, #0x88]
	mov r1, r4
	ldrsh r2, [r2, #0x24]
	add r4, r0, r2, asr #1
	mov r0, r7
	bl _ZN9CUtilGame22isBallBounceableGroundEi
	mov r8, #0
	str r8, [sp]
	str r8, [sp, #4]
	cmp r0, #0
	mov r3, #0xe
	str r8, [sp, #8]
	moveq r3, #0xf
	mov r0, r7
	mov r1, r6
	mov r2, r8
	str r8, [sp, #0xc]
	bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
	cmp r0, #0
	movge r1, #0x52
	mulge r1, r0, r1
	movge r8, r1, asr #0xc
	subs r4, r4, r8
	movmi r4, #0
	mov r1, r4, lsl #0xc
	mov r0, r5, asr #1
	cmp r1, r5, asr #1
	movle r0, r1
	add sp, sp, #0x10
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02141170: .word 0x66666667
	arm_func_end _ZN9CUtilGame20calcThrowInArcParamsEll

