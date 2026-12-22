.public ov16_02118A0C
.public ov16_02119CF8
.public ov16_02119D00
.public ov16_02119D08
.public ov16_02119D14
.public MI_CpuFill8
.public _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
.public sprintf
.public gRpgWorld
.public _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
.public gLogicThink
.public strcmp
.public gFileIO
.public gAudioPlayer
.public gCameraCtrl
.public _ZN11CCameraCtrl18getCurrentRotationEv
.public _Z14GetUserTeamIdxv
.public _ZN19CSceneScriptManager17requestUnloadSlotEi
.public _ZN19CSceneScriptManager11requestLoadEilli
.public _ZN15CSceneDirection15getChoiceCursorEv
.public FUN_02038d70
.public FUN_020460c0
.public _ZN11AudioPlayer10setBgmGainEt
.public _ZN7CConfig8getParamEPKc
.public gConfig
.public _Z18GetOpponentTeamIdxv
.public _Z7GetUniti
.public _ZN4Unit10getTeamIdxEv
.public _ZN4Unit9getUnitIdEv
.public _ZN4Unit12setCurrentTpEs
.public _ZN4Unit12getCurrentTpEv
.public _ZN11CLogicThink14getCommandInfoEi
.public FUN_0204b0c4
.public _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
.public _ZN7Archive14PackHeaderReadEPKcmPlPm
.public _ZN7CFileIO13getFileLengthEPKc
.public gRecordManager
.public FUN_02072338
.public gPracticeRecords
.public FUN_0204c560
.public _ZN11CLogicThink20countTeamRosterUnitsEi
.public FUN_0204c420
.public FUN_0204c3e0
.public _ZN11CLogicThink13getTeamRosterEi
.public _ZN8CUnitMan7hasUnitEti
.public _ZN11STeamRoster16findUnitPositionEi
.public gActiveUnitMan

	.include "/macros/function.inc"

	.text


	arm_func_start FUN_ov16_02108d04
FUN_ov16_02108d04: ; 0x02108D04
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x84
	add r8, sp, #4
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
	ldrsb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r1, [r6, #0xa]
	add r0, r2, #1
	strb r0, [r6, #0xb]
	ldr r2, [sp, #4]
	cmp r2, #0xa
	addls pc, pc, r2, lsl #2
	b _02108DDC
_02108D68: ; jump table
	b _02108DDC ; case 0
	b _02108D94 ; case 1
	b _02108DB4 ; case 2
	b _02108DC4 ; case 3
	b _02108DDC ; case 4
	b _02108DDC ; case 5
	b _02108DDC ; case 6
	b _02108DDC ; case 7
	b _02108DDC ; case 8
	b _02108DDC ; case 9
	b _02108DB4 ; case 10
_02108D94:
	ldr r0, [r7, #4]
	bl _ZN19CSceneScriptManager17requestUnloadSlotEi
	str r4, [sp]
	ldr r0, [r7, #4]
	ldr r1, [sp, #4]
	ldr r3, [sp, #8]
	mov r2, #2
	b _02108DD8
_02108DB4:
	ldr r0, [r7, #4]
	mov r1, r2
	bl _ZN19CSceneScriptManager17requestUnloadSlotEi
	mov r1, r4
_02108DC4:
	str r1, [sp]
	ldr r0, [r7, #4]
	ldr r1, [sp, #4]
	ldr r3, [sp, #8]
	mov r2, #1
_02108DD8:
	bl _ZN19CSceneScriptManager11requestLoadEilli
_02108DDC:
	cmp r5, #0
	movne r0, #1
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov16_02108d04

	arm_func_start FUN_ov16_02108df4
FUN_ov16_02108df4: ; 0x02108DF4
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
	ldrsb r1, [r7, #0xb]
	mov r5, #1
	strb r5, [r7, #0xa]
	add r1, r1, #1
	strb r1, [r7, #0xb]
	str r0, [r7, #4]
	ldr r0, [r8]
	bl _ZN15CSceneDirection15getChoiceCursorEv
	ldr r2, [r7]
	ldr r1, _02108E84 ; =0x00004020
	ldrh r2, [r2, #4]
	cmp r2, r1
	bne _02108E70
	cmp r0, #0
	movne r5, r4
	mov r0, r5
_02108E70:
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02108E84: .word 0x00004020
	arm_func_end FUN_ov16_02108df4

	arm_func_start FUN_ov16_02108e88
FUN_ov16_02108e88: ; 0x02108E88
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
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	mov r2, r5
	add r0, r1, #1
	strb r0, [r7, #0xb]
	mov r0, #1
	strb r0, [r7, #0xa]
	ldr r1, [r7]
	ldr r0, [r4]
	ldrb r1, [r1, #6]
	bl FUN_02038d70
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02108e88

	arm_func_start FUN_ov16_02108f00
FUN_ov16_02108f00: ; 0x02108F00
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x8c
	add r6, sp, #0xc
	mov r7, r0
	mov r4, r2
	mov r3, #0
	mov r5, r1
	mov r0, r6
	mov r1, r3
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r5, #0xb]
	mov r2, #1
	ldr r1, _02108FAC ; =gCameraCtrl
	add r3, r3, #1
	strb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	str r0, [r5, #4]
	ldr r0, [r1]
	bl _ZN11CCameraCtrl18getCurrentRotationEv
	ldr r12, [r0]
	mov r1, #0x1680000
	umull r5, r3, r12, r1
	mov r2, r12, asr #0x1f
	mla r3, r2, r1, r3
	adds r1, r5, #0x80000
	ldr r5, [r0, #4]
	ldr r2, [r0, #8]
	adc r0, r3, #0
	mov r1, r1, lsr #0x14
	orr r1, r1, r0, lsl #12
	cmp r4, #0
	str r12, [sp]
	str r5, [sp, #4]
	str r2, [sp, #8]
	strne r1, [r4]
	mov r0, #1
	add sp, sp, #0x8c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_02108FAC: .word gCameraCtrl
	arm_func_end FUN_ov16_02108f00

	arm_func_start FUN_ov16_02108fb0
FUN_ov16_02108fb0: ; 0x02108FB0
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x8c
	add r6, sp, #0xc
	mov r7, r0
	mov r4, r2
	mov r3, #0
	mov r5, r1
	mov r0, r6
	mov r1, r3
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r3, [r5, #0xb]
	mov r2, #1
	ldr r1, _0210905C ; =gCameraCtrl
	add r3, r3, #1
	strb r3, [r5, #0xb]
	strb r2, [r5, #0xa]
	str r0, [r5, #4]
	ldr r0, [r1]
	bl _ZN11CCameraCtrl18getCurrentRotationEv
	ldr r12, [r0, #4]
	mov r1, #0x1680000
	umull r5, r3, r12, r1
	mov r2, r12, asr #0x1f
	mla r3, r2, r1, r3
	adds r1, r5, #0x80000
	ldr r5, [r0]
	ldr r2, [r0, #8]
	adc r0, r3, #0
	mov r1, r1, lsr #0x14
	orr r1, r1, r0, lsl #12
	cmp r4, #0
	str r12, [sp, #4]
	str r5, [sp]
	str r2, [sp, #8]
	strne r1, [r4]
	mov r0, #1
	add sp, sp, #0x8c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0210905C: .word gCameraCtrl
	arm_func_end FUN_ov16_02108fb0

	arm_func_start FUN_ov16_02109060
FUN_ov16_02109060: ; 0x02109060
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x88
	add r4, sp, #8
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
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	mov r2, #1
	add r1, r1, #1
	strb r1, [r6, #0xb]
	strb r2, [r6, #0xa]
	ldr r0, _021090D8 ; =0x020A9C40
	add r1, sp, #4
	add r2, sp, #0
	bl FUN_020460c0
	ldr r0, [sp, #4]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x88
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021090D8: .word gRpgWorld
	arm_func_end FUN_ov16_02109060

	arm_func_start FUN_ov16_021090dc
FUN_ov16_021090dc: ; 0x021090DC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x88
	add r4, sp, #8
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
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	mov r2, #1
	add r1, r1, #1
	strb r1, [r6, #0xb]
	strb r2, [r6, #0xa]
	ldr r0, _02109154 ; =0x020A9C40
	add r1, sp, #4
	add r2, sp, #0
	bl FUN_020460c0
	ldr r0, [sp]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x88
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02109154: .word gRpgWorld
	arm_func_end FUN_ov16_021090dc

	arm_func_start FUN_ov16_02109158
FUN_ov16_02109158: ; 0x02109158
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
	ldr r0, _021091D0 ; =gAudioPlayer
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	bl _ZN11AudioPlayer10setBgmGainEt
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021091D0: .word gAudioPlayer
	arm_func_end FUN_ov16_02109158

	arm_func_start FUN_ov16_021091d4
FUN_ov16_021091d4: ; 0x021091D4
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
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	mov r2, #1
	add r3, r1, #1
	ldr r0, _02109244 ; =gConfig
	ldr r1, _02109248 ; =0x02119CF8
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	bl _ZN7CConfig8getParamEPKc
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02109244: .word gConfig
_02109248: .word ov16_02119CF8
	arm_func_end FUN_ov16_021091d4

	arm_func_start FUN_ov16_0210924c
FUN_ov16_0210924c: ; 0x0210924C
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
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	moveq r2, r5
	ldr r0, _021092CC ; =gLogicThink
	cmp r4, #0
	strb r2, [r0, #0x885]
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_021092CC: .word gLogicThink
	arm_func_end FUN_ov16_0210924c

	arm_func_start FUN_ov16_021092d0
FUN_ov16_021092d0: ; 0x021092D0
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r7, r0
	mov r5, r1
	mov r6, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r3, #1
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	strb r3, [r5, #0xa]
	add r0, r1, #1
	strb r0, [r5, #0xb]
	ldr r0, [sp]
	ldr r1, [sp, #4]
	ldr r2, [sp, #8]
	mov r0, r0, lsl #0x10
	mov r1, r1, lsl #0x10
	cmp r2, #1
	mov r4, r0, lsr #0x10
	mov r5, r1, asr #0x10
	beq _02109350
	cmp r2, #2
	beq _02109360
	b _02109368
_02109350:
	bl _Z14GetUserTeamIdxv
_02109354:
	mov r0, r0, lsl #0x18
	mov r10, r0, asr #0x18
	b _0210936C
_02109360:
	bl _Z18GetOpponentTeamIdxv
	b _02109354
_02109368:
	sub r10, r3, #2
_0210936C:
	mov r9, #0
	mvn r7, #0
_02109374:
	mov r0, r9
	bl _Z7GetUniti
	movs r8, r0
	beq _021093B8
	bl _ZN4Unit10getTeamIdxEv
	cmp r10, r0
	beq _02109398
	cmp r10, r7
	bne _021093B8
_02109398:
	mov r0, r8
	bl _ZN4Unit9getUnitIdEv
	cmp r4, r0
	bne _021093B8
	mov r0, r8
	mov r1, r5
	bl _ZN4Unit12setCurrentTpEs
	b _021093C4
_021093B8:
	add r9, r9, #1
	cmp r9, #0x64
	blt _02109374
_021093C4:
	cmp r6, #0
	movne r0, #1
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	arm_func_end FUN_ov16_021092d0

	arm_func_start FUN_ov16_021093dc
FUN_ov16_021093dc: ; 0x021093DC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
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
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	ldr r1, [sp, #4]
	mov r0, r0, lsl #0x10
	cmp r1, #1
	mov r4, r0, lsr #0x10
	beq _02109454
	cmp r1, #2
	beq _02109464
	b _0210946C
_02109454:
	bl _Z14GetUserTeamIdxv
_02109458:
	mov r0, r0, lsl #0x18
	mov r10, r0, asr #0x18
	b _02109470
_02109464:
	bl _Z18GetOpponentTeamIdxv
	b _02109458
_0210946C:
	sub r10, r2, #2
_02109470:
	mov r9, #0
	mvn r7, #0
_02109478:
	mov r0, r9
	bl _Z7GetUniti
	movs r8, r0
	beq _021094BC
	bl _ZN4Unit10getTeamIdxEv
	cmp r10, r0
	beq _0210949C
	cmp r10, r7
	bne _021094BC
_0210949C:
	mov r0, r8
	bl _ZN4Unit9getUnitIdEv
	cmp r4, r0
	bne _021094BC
	mov r0, r8
	bl _ZN4Unit12getCurrentTpEv
	mov r5, r0
	b _021094C8
_021094BC:
	add r9, r9, #1
	cmp r9, #0x64
	blt _02109478
_021094C8:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	arm_func_end FUN_ov16_021093dc

	arm_func_start FUN_ov16_021094dc
FUN_ov16_021094dc: ; 0x021094DC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x84
	add r5, sp, #4
	mov r7, r0
	mov r11, r2
	mov r4, #0
	mov r6, r1
	mov r0, r5
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r10, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r10, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r0, [sp, #4]
	ldr r1, [sp, #8]
	ldr r2, [sp, #0xc]
	mov r0, r0, lsl #0x10
	cmp r2, #0
	mov r1, r1, lsl #0x10
	mov r6, r0, lsr #0x10
	mov r0, r1, lsr #0x10
	str r0, [sp]
	ldr r0, [sp, #0x10]
	moveq r10, r4
	mov r7, #0
	cmp r0, #1
	beq _02109574
	cmp r0, #2
	beq _02109584
	b _0210958C
_02109574:
	bl _Z14GetUserTeamIdxv
_02109578:
	mov r0, r0, lsl #0x18
	mov r9, r0, asr #0x18
	b _02109590
_02109584:
	bl _Z18GetOpponentTeamIdxv
	b _02109578
_0210958C:
	sub r9, r7, #1
_02109590:
	mov r8, #0
	mvn r4, #0
_02109598:
	mov r0, r8
	bl _Z7GetUniti
	movs r5, r0
	beq _0210960C
	bl _ZN4Unit10getTeamIdxEv
	cmp r9, r0
	beq _021095BC
	cmp r9, r4
	bne _0210960C
_021095BC:
	mov r0, r5
	bl _ZN4Unit9getUnitIdEv
	cmp r6, r0
	bne _0210960C
	ldr r0, _0210962C ; =gLogicThink
	ldr r1, [sp]
	bl _ZN11CLogicThink14getCommandInfoEi
	cmp r0, #0
	beq _02109618
	cmp r10, #0
	beq _02109600
	mov r1, #0
	mov r2, #0x64
	bl FUN_0204b0c4
_021095F4:
	mov r0, r0, lsl #0x10
	mov r7, r0, asr #0x10
	b _02109618
_02109600:
	mov r1, r5
	bl _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
	b _021095F4
_0210960C:
	add r8, r8, #1
	cmp r8, #0x64
	blt _02109598
_02109618:
	cmp r11, #0
	strne r7, [r11]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0210962C: .word gLogicThink
	arm_func_end FUN_ov16_021094dc

	arm_func_start FUN_ov16_02109630
FUN_ov16_02109630: ; 0x02109630
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xd0
	add r4, sp, #0x50
	mov r6, r0
	str r2, [sp, #4]
	mov r8, #0
	mov r5, r1
	mov r0, r4
	mov r1, r8
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r5
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r2, [r5, #0xb]
	mov r1, #1
	ldr r4, _02109744 ; =0x02119D08
	add r2, r2, #1
	ldr r7, _02109748 ; =0x02118A0C
	ldr r6, _0210974C ; =0x02119D00
	mov r9, r8
	str r0, [r5, #4]
	strb r2, [r5, #0xb]
	strb r1, [r5, #0xa]
	add r5, sp, #0x10
	add r11, sp, #0xc
_0210969C:
	add r0, r7, r9, lsl #3
	ldr r10, [r0, #4]
	mov r1, r6
	mov r0, r10
	bl strcmp
	cmp r0, #0
	beq _0210972C
	ldr r2, [r7, r9, lsl #3]
	mov r0, r5
	mov r3, r10
	mov r1, r4
	bl sprintf
	ldr r1, [sp, #0x50]
	mov r0, r5
	mov r2, r11
	add r3, sp, #8
	bl _ZN7Archive14PackHeaderReadEPKcmPlPm
	cmp r0, #0
	movne r8, #1
	bne _0210972C
	ldr r1, [sp, #0x50]
	add r0, r7, r9, lsl #3
	str r1, [sp]
	ldr r3, [r0, #4]
	ldr r2, [r7, r9, lsl #3]
	ldr r1, _02109750 ; =0x02119D14
	mov r0, r5
	bl sprintf
	ldr r0, _02109754 ; =gFileIO
	mov r1, r5
	bl _ZN7CFileIO13getFileLengthEPKc
	cmp r0, #0
	movne r8, #1
	bne _0210972C
	add r9, r9, #1
	b _0210969C
_0210972C:
	ldr r0, [sp, #4]
	cmp r0, #0
	strne r8, [r0]
	mov r0, #1
	add sp, sp, #0xd0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02109744: .word ov16_02119D08
_02109748: .word ov16_02118A0C
_0210974C: .word ov16_02119D00
_02109750: .word ov16_02119D14
_02109754: .word gFileIO
	arm_func_end FUN_ov16_02109630

	arm_func_start FUN_ov16_02109758
FUN_ov16_02109758: ; 0x02109758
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
	str r0, [r6, #4]
	ldr r1, [sp]
	ldr r2, _021097FC ; =gRecordManager
	and r1, r1, #0xff
	sub r3, r1, #1
	mov lr, r4, lsl r3
	mov r0, #1
	rsb r1, r3, #0x20
	ldr r12, [r2, #0x28]
	orr lr, lr, r0, lsr r1
	sub r1, r3, #0x20
	orr lr, lr, r0, lsl r1
	orr r4, r12, r0, lsl r3
	ldr r1, [r2, #0x2c]
	cmp r5, #0
	orr r12, r1, lr
	str r4, [r2, #0x28]
	str r12, [r2, #0x2c]
	ldrsb r1, [r6, #0xb]
	strb r0, [r6, #0xa]
	add r1, r1, #1
	strb r1, [r6, #0xb]
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_021097FC: .word gRecordManager
	arm_func_end FUN_ov16_02109758

	arm_func_start FUN_ov16_02109800
FUN_ov16_02109800: ; 0x02109800
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0xe8
	add r8, sp, #0x68
	mov r9, r0
	mov r4, #0
	mov r6, r1
	mov r7, #0x80
	mov r5, r2
	mov r0, r8
	mov r1, r4
	mov r2, r7
	bl MI_CpuFill8
	mov r0, r9
	mov r1, r6
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	ldr r1, [sp, #0x68]
	ldr r0, _021098B8 ; =gLogicThink
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	add r2, sp, #0
	bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
	cmp r0, #0
	bne _02109880
	cmp r5, #0
	subne r0, r7, #0x81
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0xe8
	strb r0, [r6, #0xa]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02109880:
	ldrb r0, [sp, #0x5a]
	cmp r0, #1
	beq _02109898
	cmp r0, #2
	moveq r4, #2
	b _0210989C
_02109898:
	mov r4, #1
_0210989C:
	mov r0, #1
	strb r0, [r6, #0xa]
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0xe8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_021098B8: .word gLogicThink
	arm_func_end FUN_ov16_02109800

	arm_func_start FUN_ov16_021098bc
FUN_ov16_021098bc: ; 0x021098BC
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
	ldr r1, [sp]
	ldr r0, _0210992C ; =gLogicThink
	bl FUN_02072338
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0210992C: .word gLogicThink
	arm_func_end FUN_ov16_021098bc

	arm_func_start FUN_ov16_02109930
FUN_ov16_02109930: ; 0x02109930
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r9, r0
	mov r6, r2
	mov r5, #0
	mov r7, r1
	mov r0, r8
	mov r1, r5
	mov r2, #0x80
	mov r4, #1
	bl MI_CpuFill8
	mov r0, r9
	mov r1, r7
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r7, #4]
	ldr r12, [sp]
	ldr r3, [sp, #4]
	mov r0, r4, lsl r12
	cmp r3, #0
	blt _021099F4
	cmp r3, #0x10
	bge _021099F4
	ldr r2, _02109A10 ; =0x020A12C0
	mov r1, #0x54
	mla r1, r3, r1, r2
	ldr r2, [sp, #0xc]
	cmp r2, #0
	bne _021099D4
	ldr r2, [sp, #8]
	add r1, r1, #0x44
	cmp r2, #0
	movne r5, r4
	add r12, r1, r5, lsl #3
	ldmia r12, {r2, r3}
	orr r2, r2, r0
	str r2, [r1, r5, lsl #3]
	orr r0, r3, r0, asr #31
	str r0, [r12, #4]
	b _021099F4
_021099D4:
	mov r3, r12, lsl #1
	ldrh r2, [r1, r3]
	ldr r0, _02109A14 ; =0x0000FFFD
	and r0, r2, r0
	strh r0, [r1, r3]
	ldrh r0, [r1, r3]
	orr r0, r0, #2
	strh r0, [r1, r3]
_021099F4:
	mov r0, #1
	strb r0, [r7, #0xa]
	cmp r6, #0
	strne r4, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02109A10: .word gPracticeRecords
_02109A14: .word 0x0000FFFD
	arm_func_end FUN_ov16_02109930

	arm_func_start FUN_ov16_02109a18
FUN_ov16_02109a18: ; 0x02109A18
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r9, r0
	mov r7, r2
	mov r6, #0
	mov r8, r1
	mov r0, r5
	mov r1, r6
	mov r2, #0x80
	ldr r4, _02109B48 ; =gLogicThink
	bl MI_CpuFill8
	mov r0, r9
	mov r1, r8
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r5, #1
	ldrsb r1, [r8, #0xb]
	str r0, [r8, #4]
	strb r5, [r8, #0xa]
	add r0, r1, #1
	strb r0, [r8, #0xb]
	ldr r0, [sp]
	cmp r0, #4
	bgt _02109A9C
	cmp r0, #0
	addge pc, pc, r0, lsl #2
	b _02109B28
_02109A88: ; jump table
	b _02109B28 ; case 0
	b _02109AA8 ; case 1
	b _02109ABC ; case 2
	b _02109AE4 ; case 3
	b _02109AF4 ; case 4
_02109A9C:
	cmp r0, #0x10
	beq _02109B18
	b _02109B28
_02109AA8:
	ldr r0, _02109B48 ; =gLogicThink
	mov r1, r6
	mov r2, r5
	bl FUN_0204c560
	b _02109B34
_02109ABC:
	mov r0, r4
	mov r1, r6
	bl _ZN11CLogicThink20countTeamRosterUnitsEi
	mov r8, r0
	mov r0, r4
	mov r1, r6
	mov r2, r5
	bl FUN_0204c560
	sub r0, r8, r0
	b _02109B34
_02109AE4:
	ldr r0, _02109B48 ; =gLogicThink
	mov r1, r6
	bl _ZN11CLogicThink20countTeamRosterUnitsEi
	b _02109B34
_02109AF4:
	mov r0, r4
	mov r1, r6
	bl FUN_0204c420
	mov r5, r0
	mov r0, r4
	mov r1, r6
	bl _ZN11CLogicThink20countTeamRosterUnitsEi
	sub r0, r5, r0
	b _02109B34
_02109B18:
	ldr r0, _02109B48 ; =gLogicThink
	mov r1, #0
	bl FUN_0204c3e0
	b _02109B34
_02109B28:
	ldr r0, _02109B48 ; =gLogicThink
	mov r1, #0
	bl FUN_0204c420
_02109B34:
	cmp r7, #0
	strne r0, [r7]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02109B48: .word gLogicThink
	arm_func_end FUN_ov16_02109a18

	arm_func_start FUN_ov16_02109b4c
FUN_ov16_02109b4c: ; 0x02109B4C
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
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	mov r2, #1
	add r1, r1, #1
	strb r1, [r7, #0xb]
	ldr r0, _02109BC0 ; =gLogicThink
	mov r1, r4
	strb r2, [r7, #0xa]
	bl _ZN11CLogicThink20countTeamRosterUnitsEi
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02109BC0: .word gLogicThink
	arm_func_end FUN_ov16_02109b4c

	arm_func_start FUN_ov16_02109bc4
FUN_ov16_02109bc4: ; 0x02109BC4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x80
	mov r9, r0
	ldr r0, _02109C90 ; =gLogicThink
	mov r5, #0
	mov r8, r1
	mov r1, r5
	mov r7, r2
	bl _ZN11CLogicThink13getTeamRosterEi
	add r6, sp, #0
	mov r4, r0
	mov r0, r6
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r9
	mov r2, r6
	mov r1, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r8, #4]
	ldrsb r0, [r8, #0xb]
	mov r6, #1
	strb r6, [r8, #0xa]
	add r0, r0, #1
	strb r0, [r8, #0xb]
	ldr r0, _02109C94 ; =0x0209A11C
	ldr r1, [sp]
	ldr r0, [r0]
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	mov r2, r5
	bl _ZN8CUnitMan7hasUnitEti
	cmp r0, #0
	beq _02109C78
	ldr r1, [sp]
	mov r0, r4
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	bl _ZN11STeamRoster16findUnitPositionEi
	cmp r0, #0
	moveq r6, #4
	beq _02109C7C
	cmp r0, #0xb
	movgt r6, #2
	b _02109C7C
_02109C78:
	mov r6, r5
_02109C7C:
	cmp r7, #0
	strne r6, [r7]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02109C90: .word gLogicThink
_02109C94: .word gActiveUnitMan
	arm_func_end FUN_ov16_02109bc4
