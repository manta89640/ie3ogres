.public FUN_ov131_02141b34
.public FUN_ov131_02142a60
.public FUN_ov131_02142f1c
.public FUN_ov131_02142f58
.public FUN_ov131_02142fe8
.public FUN_ov131_021433d0
.public FUN_ov131_0214340c
.public FUN_ov131_02143594
.public FUN_ov131_021435d0
.public __DSProt_compatibilityWrapper

	.include "/macros/function.inc"
	.include "/include/overlay131.inc"

	.text

	arm_func_start FUN_ov131_0214879c
FUN_ov131_0214879c: ; 0x0214879C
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
	ldr r0, [r7, #4]
	ldr r2, [sp]
	mov r1, r4
	bl _ZN19CSceneScriptManager13requestUnloadEll
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov131_0214879c

	arm_func_start FUN_ov131_02148810
FUN_ov131_02148810: ; 0x02148810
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
	strb r1, [r7, #0xa]
	str r0, [r7, #4]
	add r1, r2, #1
	strb r1, [r7, #0xb]
	ldr r0, [sp]
	mov r1, r5
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	beq _02148880
	bl _ZN4Unit11getSaveDataEv
	ldrb r5, [r0, #0x4a]
_02148880:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov131_02148810

	arm_func_start FUN_ov131_02148894
FUN_ov131_02148894: ; 0x02148894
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
	ldr r0, _02148918 ; 0x02099EF0
	ldr r2, [sp, #4]
	mov r1, r1, lsl #0x10
	ldr r0, [r0]
	mov r1, r1, lsr #0x10
	and r2, r2, #0xff
	bl _ZN9CUtilGame19assignUnitUniformNoEth
	cmp r4, #0
	strne r5, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148918: .word gUtilGame
	arm_func_end FUN_ov131_02148894

	arm_func_start FUN_ov131_0214891c
FUN_ov131_0214891c: ; 0x0214891C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r7, r0
	mov r5, r2
	mov r4, #0
	mov r8, r1
	mov r0, r6
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r8
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r8, #0xb]
	str r0, [r8, #4]
	mov r7, #1
	add r1, r1, #1
	strb r1, [r8, #0xb]
	ldr r0, _021489C8 ; =gLogicThink
	mov r1, r4
	strb r7, [r8, #0xa]
	bl _ZN11CLogicThink21getWirelessTeamRosterEi
	ldr r1, [sp]
	mov r6, r0
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	bl FUN_0204fff8
	mov r1, r0
	sub r0, r7, #2
	cmp r1, r0
	beq _021489B4
	ldr r2, [sp, #4]
	mov r0, r6
	mov r3, r7
	bl FUN_02050144
	mov r4, r7
_021489B4:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_021489C8: .word gLogicThink
	arm_func_end FUN_ov131_0214891c

	arm_func_start FUN_ov131_021489cc
FUN_ov131_021489cc: ; 0x021489CC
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
	str r0, [r6, #4]
	mov r1, #1
	add r2, r2, #1
	ldr r0, _02148A38 ; =gLogicThink
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	bl _ZN11CLogicThink8getMoneyEv
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148A38: .word gLogicThink
	arm_func_end FUN_ov131_021489cc

	arm_func_start FUN_ov131_02148a3c
FUN_ov131_02148a3c: ; 0x02148A3C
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
	ldrsb r1, [r6, #0xb]
	mov r5, #1
	str r0, [r6, #4]
	add r1, r1, #1
	ldr r0, _02148AB8 ; =0x020A0640
	strb r1, [r6, #0xb]
	strb r5, [r6, #0xa]
	ldr r1, [r0, #0x4d4]
	ldr r2, [sp]
	ldr r0, _02148ABC ; =0x020A0B00
	add r1, r1, r2
	bl FUN_02074538
	cmp r4, #0
	strne r5, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148AB8: .word gGameData
_02148ABC: .word gTeamTacticsTable
	arm_func_end FUN_ov131_02148a3c

	arm_func_start FUN_ov131_02148ac0
FUN_ov131_02148ac0: ; 0x02148AC0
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
	ldrsb r1, [r6, #0xb]
	mov r5, #1
	str r0, [r6, #4]
	add r1, r1, #1
	ldr r0, _02148B3C ; =0x020A0640
	strb r1, [r6, #0xb]
	strb r5, [r6, #0xa]
	ldr r1, [r0, #0x4d8]
	ldr r2, [sp]
	ldr r0, _02148B40 ; =0x020A0B00
	add r1, r1, r2
	bl FUN_020744f0
	cmp r4, #0
	strne r5, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148B3C: .word gGameData
_02148B40: .word gTeamTacticsTable
	arm_func_end FUN_ov131_02148ac0

	arm_func_start FUN_ov131_02148b44
FUN_ov131_02148b44: ; 0x02148B44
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
	ldr r0, _02148BB8 ; =gLogicThink
	mov r1, r4
	strb r2, [r7, #0xa]
	bl _ZN11CLogicThink19getTeamAverageLevelEi
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02148BB8: .word gLogicThink
	arm_func_end FUN_ov131_02148b44

	arm_func_start FUN_ov131_02148bbc
FUN_ov131_02148bbc: ; 0x02148BBC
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
	ldr r0, _02148C2C ; =gLogicThink
	bl FUN_ov16_020edeb4
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148C2C: .word gLogicThink
	arm_func_end FUN_ov131_02148bbc

	arm_func_start FUN_ov131_02148c30
FUN_ov131_02148c30: ; 0x02148C30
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
	ldr r0, [sp, #4]
	mov r3, #1
	cmp r0, #0
	streq r1, [sp, #4]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r0, _02148CB4 ; =gLogicThink
	bl FUN_ov16_020ee16c
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148CB4: .word gLogicThink
	arm_func_end FUN_ov131_02148c30

	arm_func_start FUN_ov131_02148cb8
FUN_ov131_02148cb8: ; 0x02148CB8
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
	ldr r0, _02148D2C ; =0x020A9C40
	and r1, r1, #0xff
	bl FUN_02046368
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148D2C: .word gRpgWorld
	arm_func_end FUN_ov131_02148cb8

	arm_func_start FUN_ov131_02148d30
FUN_ov131_02148d30: ; 0x02148D30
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
	ldr r0, [r7, #4]
	ldr r1, [sp]
	bl _ZN19CSceneScriptManager11getFileCodeEi
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov131_02148d30

	arm_func_start FUN_ov131_02148da0
FUN_ov131_02148da0: ; 0x02148DA0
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
	ldr r0, _02148E14 ; =0x020A9C40
	and r1, r1, #0xff
	bl FUN_02046370
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148E14: .word gRpgWorld
	arm_func_end FUN_ov131_02148da0

	arm_func_start FUN_ov131_02148e18
FUN_ov131_02148e18: ; 0x02148E18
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
	str r0, [r6, #4]
	mov r1, #1
	add r2, r2, #1
	ldr r0, _02148E84 ; =0x020A9C40
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	bl FUN_02046378
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148E84: .word gRpgWorld
	arm_func_end FUN_ov131_02148e18

	arm_func_start FUN_ov131_02148e88
FUN_ov131_02148e88: ; 0x02148E88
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
	ldr r0, _02148F00 ; =0x02099F44
	ldr r1, [sp]
	ldr r0, [r0]
	and r1, r1, #0xff
	bl FUN_ov131_02141b34
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148F00: .word gUtilLogic
	arm_func_end FUN_ov131_02148e88

	arm_func_start FUN_ov131_02148f04
FUN_ov131_02148f04: ; 0x02148F04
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
	str r0, [r6, #4]
	mov r1, #1
	add r2, r2, #1
	ldr r0, _02148F70 ; =gLogicThink
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	bl FUN_ov16_020edfb0
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148F70: .word gLogicThink
	arm_func_end FUN_ov131_02148f04

	arm_func_start FUN_ov131_02148f74
FUN_ov131_02148f74: ; 0x02148F74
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
	ldr r0, _02148FF4 ; =gLogicThink
	cmp r4, #0
	strb r2, [r0, #0x886]
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02148FF4: .word gLogicThink
	arm_func_end FUN_ov131_02148f74

	arm_func_start FUN_ov131_02148ff8
FUN_ov131_02148ff8: ; 0x02148FF8
	stmfd sp!, {r4, lr}
	ldr r4, _02149030 ; =0x0214CDB0
	ldr r0, [r4]
	cmp r0, #0
	bne _0214901C
	ldr r0, _02149034 ; =gAllocator
	mov r1, #4
	bl _ZN10CAllocator8allocateEm
	str r0, [r4]
_0214901C:
	ldr r0, _02149030 ; =0x0214CDB0
	mov r1, #5
	ldr r0, [r0]
	str r1, [r0]
	ldmfd sp!, {r4, pc}
_02149030: .word ov131_0214CDB0
_02149034: .word gAllocator
	arm_func_end FUN_ov131_02148ff8

	arm_func_start FUN_ov131_02149038
FUN_ov131_02149038: ; 0x02149038
	stmfd sp!, {r4, lr}
	ldr r4, _02149070 ; =0x0214CDB0
	ldr r0, [r4, #4]
	cmp r0, #0
	bne _0214905C
	ldr r0, _02149074 ; =gAllocator
	mov r1, #4
	bl _ZN10CAllocator8allocateEm
	str r0, [r4, #4]
_0214905C:
	ldr r0, _02149070 ; =0x0214CDB0
	mov r1, #0xd
	ldr r0, [r0, #4]
	str r1, [r0]
	ldmfd sp!, {r4, pc}
_02149070: .word ov131_0214CDB0
_02149074: .word gAllocator
	arm_func_end FUN_ov131_02149038

	arm_func_start FUN_ov131_02149078
FUN_ov131_02149078: ; 0x02149078
	stmfd sp!, {r4, lr}
	ldr r4, _021490B0 ; =0x0214CDB0
	ldr r0, [r4, #8]
	cmp r0, #0
	bne _0214909C
	ldr r0, _021490B4 ; =gAllocator
	mov r1, #4
	bl _ZN10CAllocator8allocateEm
	str r0, [r4, #8]
_0214909C:
	ldr r0, _021490B0 ; =0x0214CDB0
	mov r1, #0x29
	ldr r0, [r0, #8]
	str r1, [r0]
	ldmfd sp!, {r4, pc}
_021490B0: .word ov131_0214CDB0
_021490B4: .word gAllocator
	arm_func_end FUN_ov131_02149078

	arm_func_start FUN_ov131_021490b8
FUN_ov131_021490b8: ; 0x021490B8
	stmfd sp!, {r4, lr}
	ldr r4, _021490F0 ; =0x0214CDB0
	ldr r0, [r4, #0xc]
	cmp r0, #0
	bne _021490DC
	ldr r0, _021490F4 ; =gAllocator
	mov r1, #4
	bl _ZN10CAllocator8allocateEm
	str r0, [r4, #0xc]
_021490DC:
	ldr r0, _021490F0 ; =0x0214CDB0
	mov r1, #0
	ldr r0, [r0, #0xc]
	str r1, [r0]
	ldmfd sp!, {r4, pc}
_021490F0: .word ov131_0214CDB0
_021490F4: .word gAllocator
	arm_func_end FUN_ov131_021490b8

	arm_func_start AntiPiracyCheck
AntiPiracyCheck: ; 0x021490F8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x80
	mov r6, #0
	mov r5, r1
	mov r10, r2
	add r7, sp, #0
	mov r8, r0
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	mov r4, r6
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r9, #1
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	ldr r8, _021492E0 ; =0x0000007E
	add r0, r1, #1
	strb r0, [r5, #0xb]
	mov r0, r6
	mov r1, r8
	strb r9, [r5, #0xa]
	bl FS_UnloadOverlay
	ldr r7, _021492E4 ; =0x00000081
	mov r0, r6
	mov r1, r7
	bl FS_LoadOverlay
	ldr r0, _021492E8 ; =0x0214CDB0
	ldr r5, _021492EC ; =__DSProt_compatibilityWrapper
	str r6, [r0, #0xc]
	str r6, [r0, #8]
	str r6, [r0, #4]
	str r6, [r0]
	ldr r1, _021492F0 ; =FUN_ov131_02148ff8
	mov r0, r5
	mov r2, r6
	bl __DSProt_DetectFlashcart
	ldr r1, _021492F4 ; =FUN_ov131_02149038
	mov r0, r5
	mov r2, r6
	bl __DSProt_DetectEmulator
	ldr r1, _021492F8 ; =FUN_ov131_02149078
	mov r0, r5
	mov r2, r6
	bl __DSProt_DetectDummy
	ldr r1, _021492FC ; =FUN_ov131_021490b8
	mov r0, r5
	mov r2, r6
	mvn r5, r1
	bl __DSProt_DetectNotFlashcart
	cmp r5, r0
	movne r9, r6
	cmp r9, #0
	bne _021491E0
	bl FUN_ov131_02148ff8
_021491E0:
	mov r9, #0
	ldr r0, _021492EC ; =__DSProt_compatibilityWrapper
	ldr r1, _021492FC ; =FUN_ov131_021490b8
	mov r2, r9
	bl __DSProt_DetectNotEmulator
	cmp r5, r0
	moveq r9, #1
	cmp r9, #0
	bne _02149208
	bl FUN_ov131_02149038
_02149208:
	mov r9, #0
	ldr r0, _021492EC ; =__DSProt_compatibilityWrapper
	ldr r1, _021492FC ; =FUN_ov131_021490b8
	mov r2, r9
	bl __DSProt_DetectNotDummy
	cmp r5, r0
	moveq r9, #1
	cmp r9, #0
	bne _02149230
	bl FUN_ov131_02149078
_02149230:
	mov r0, r4
	mov r1, r7
	bl FS_UnloadOverlay
	mov r0, r4
	mov r1, r8
	bl FS_LoadOverlay
	ldr r0, _021492E8 ; =0x0214CDB0
	ldr r0, [r0]
	cmp r0, #0
	beq _02149264
	ldr r0, [r0]
	cmp r0, #5
	beq _0214929C
_02149264:
	ldr r0, _021492E8 ; =0x0214CDB0
	ldr r0, [r0, #4]
	cmp r0, #0
	beq _02149280
	ldr r0, [r0]
	cmp r0, #0xd
	beq _0214929C
_02149280:
	ldr r0, _021492E8 ; =0x0214CDB0
	ldr r0, [r0, #8]
	cmp r0, #0
	beq _021492A0
	ldr r0, [r0]
	cmp r0, #0x29
	bne _021492A0
_0214929C:
	mov r6, #1
_021492A0:
	ldr r4, _02149300 ; =gAllocator
	ldr r5, _02149304 ; =0x0214CDB0
	mov r7, #0
_021492AC:
	ldr r1, [r5, r7, lsl #2]
	cmp r1, #0
	beq _021492C0
	mov r0, r4
	bl _ZN10CAllocator10deallocateEPv
_021492C0:
	add r7, r7, #1
	cmp r7, #4
	blt _021492AC
	cmp r10, #0
	strne r6, [r10]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_021492E0: .word 0x0000007E
_021492E4: .word 0x00000081
_021492E8: .word ov131_0214CDB0
_021492EC: .word __DSProt_compatibilityWrapper
_021492F0: .word FUN_ov131_02148ff8
_021492F4: .word FUN_ov131_02149038
_021492F8: .word FUN_ov131_02149078
_021492FC: .word FUN_ov131_021490b8
_02149300: .word gAllocator
_02149304: .word ov131_0214CDB0
	arm_func_end AntiPiracyCheck

	arm_func_start FUN_ov131_02149308
FUN_ov131_02149308: ; 0x02149308
	stmfd sp!, {r4, r5, lr}
	sub sp, sp, #0x14
	mov r5, r0
	add r0, r5, #0x234
	mov r4, #0
	add r3, r5, #0x6000
	mov r1, r4
	add r0, r0, #0x6000
	mov r2, #0x80
	str r4, [r3, #0x22c]
	bl MI_CpuFill8
	ldr r3, _02149380 ; =gAllocator
	add r1, r5, #0x22c
	ldr r0, [r3]
	add r1, r1, #0x6000
	str r1, [sp, #0x10]
	cmp r0, #0
	addeq sp, sp, #0x14
	ldr r1, _02149384 ; =0x0214CA90
	ldmeqfd sp!, {r4, r5, pc}
	str r4, [sp]
	mov r2, #4
	str r2, [sp, #4]
	add r2, sp, #0x10
	str r4, [sp, #8]
	mov r12, #1
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, pc}
_02149380: .word gAllocator
_02149384: .word ov131_0214CA90
	arm_func_end FUN_ov131_02149308

	arm_func_start FUN_ov131_02149388
FUN_ov131_02149388: ; 0x02149388
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x74
	mov r5, r1
	str r2, [sp, #0x10]
	mov r2, r5
	add r4, sp, #0x34
	mov r6, r0
	ldr r1, _02149AA0 ; =0x0214CAB0
	mov r0, r4
	mov r5, r3
	bl STD_TSPrintf
	add r0, r6, #0x6000
	mov r10, #0
	ldr r1, _02149AA4 ; =0x0209A200
	str r10, [r0, #0x228]
	add r3, r6, #0x228
	ldr r1, [r1, #8]
	mov r2, r4
	add r0, r3, #0x6000
	bl _ZN10FileSystem14ReadFileByNameEPPviPKc
	add r0, r6, #0x6000
	ldr r0, [r0, #0x228]
	cmp r0, #0
	addeq sp, sp, #0x74
	moveq r0, r10
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r4, r0, #0x10
	ldr r11, [r0]
	b _02149A8C
_021493FC:
	ldrsb r0, [r4, #1]
	cmp r0, #3
	bne _021494B0
	ldr r1, [r4, #0x28]
	mov r0, r6
	bl FUN_ov131_02149d38
	cmp r0, #0
	bne _02149A84
	add r0, r5, #0x364
	add r8, r0, #0x4000
	mov r7, #0
	b _02149458
_0214942C:
	ldrb r0, [r8, #0x20]
	cmp r0, #3
	cmpne r0, #0xe
	cmpne r0, #4
	bne _02149450
	ldrsh r1, [r8, #0x22]
	ldrsb r0, [r4]
	cmp r1, r0
	beq _02149464
_02149450:
	add r7, r7, #1
	add r8, r8, #0x38
_02149458:
	ldr r0, [r5, #0xc]
	cmp r7, r0
	blt _0214942C
_02149464:
	ldr r0, [r8, #0x1c]
	tst r0, #1
	bne _02149A84
	ldr r1, [r4, #0x28]
	mov r0, r6
	bl FUN_ov131_02149d38
	cmp r0, #0
	ldrne r0, [r8, #0x1c]
	orrne r0, r0, #1
	strne r0, [r8, #0x1c]
	bne _02149A84
	ldr r0, _02149AA8 ; =0x020A0640
	ldr r1, [r8, #0x28]
	ldrb r0, [r0, #0x50a]
	cmp r1, r0
	ldrgt r0, [r8, #0x1c]
	orrgt r0, r0, #1
	strgt r0, [r8, #0x1c]
	bgt _02149A84
_021494B0:
	ldrh r0, [r4, #2]
	mov r1, #1
	add r3, r6, #0x324
	str r0, [sp]
	ldr r0, [sp, #0x10]
	ldr r2, _02149AAC ; =0x0214CABC
	str r0, [sp, #4]
	ldr r0, [r4, #0x28]
	str r0, [sp, #8]
	str r1, [sp, #0xc]
	add r0, r3, #0x1c00
	ldrsb r1, [r4]
	mov r3, #4
	bl _ZN15CSceneDirection18loadMapObjectModelEiPKciiiii
	add r0, r6, #0x324
	ldrsb r1, [r4]
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection14startMapObjectEi
	ldrsb r0, [r4, #1]
	cmp r0, #4
	addls pc, pc, r0, lsl #2
	b _02149A84
_02149508: ; jump table
	b _02149A84 ; case 0
	b _02149544 ; case 1
	b _0214951C ; case 2
	b _021496E8 ; case 3
	b _02149828 ; case 4
_0214951C:
	ldrh r2, [r4, #2]
	add r7, sp, #0x14
	ldr r1, _02149AB0 ; =0x0214CAC0
	mov r0, r7
	bl sprintf
	add r0, r6, #0x324
	ldrsb r1, [r4]
	mov r2, r7
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc
_02149544:
	ldr r0, [r4, #0x18]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x18]
	ldr r0, _02149AB4 ; =0x45800000
	bls _02149570
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0214957C
_02149570:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_0214957C:
	mov r9, r0
	ldr r0, [r4, #0x14]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x14]
	ldr r0, _02149AB4 ; =0x45800000
	bls _021495AC
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021495B8
_021495AC:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021495B8:
	mov r7, r0
	ldr r0, [r4, #0x10]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x10]
	ldr r0, _02149AB4 ; =0x45800000
	bls _021495E8
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021495F4
_021495E8:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021495F4:
	bl _ffix
	mov r8, r0
	mov r0, r7
	bl _ffix
	mov r7, r0
	mov r0, r9
	bl _ffix
	mov r3, r7
	str r0, [sp]
	mov r7, #0
	str r7, [sp, #4]
	add r0, r6, #0x324
	ldrsb r1, [r4]
	mov r2, r8
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection15setMapObjectPosEillli
	ldr r0, [r4, #0x24]
	mov r1, r7
	bl _fgr
	ldr r1, [r4, #0x24]
	ldr r0, _02149AB4 ; =0x45800000
	bls _02149660
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0214966C
_02149660:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_0214966C:
	mov r9, r0
	ldr r0, [r4, #0x20]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x20]
	ldr r0, _02149AB4 ; =0x45800000
	bls _0214969C
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021496A8
_0214969C:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021496A8:
	mov r7, r0
	ldr r0, [r4, #0x1c]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x1c]
	ldr r0, _02149AB4 ; =0x45800000
	bls _021496D8
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021496E4
_021496D8:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021496E4:
	b _02149A44
_021496E8:
	ldrh r2, [r4, #2]
	add r7, sp, #0x14
	ldr r1, _02149AB8 ; =0x0214CAC8
	mov r0, r7
	bl sprintf
	add r0, r6, #0x324
	ldrsb r1, [r4]
	mov r2, r7
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc
	add r0, r5, #0x364
	add r8, r0, #0x4000
	mov r7, #0
	b _02149818
_02149720:
	ldrb r0, [r8, #0x20]
	cmp r0, #3
	beq _02149734
	cmp r0, #4
	bne _02149810
_02149734:
	ldrsh r1, [r8, #0x22]
	ldrsb r0, [r4]
	cmp r1, r0
	bne _02149810
	ldr r1, [r8, #8]
	add r0, r6, #0x324
	str r1, [sp]
	mov r7, #0
	str r7, [sp, #4]
	ldrsb r1, [r4]
	add r0, r0, #0x1c00
	ldmia r8, {r2, r3}
	bl _ZN15CSceneDirection15setMapObjectPosEillli
	ldr r0, [r4, #0x24]
	mov r1, r7
	bl _fgr
	ldr r1, [r4, #0x24]
	ldr r0, _02149AB4 ; =0x45800000
	bls _02149794
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021497A0
_02149794:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021497A0:
	mov r9, r0
	ldr r0, [r4, #0x1c]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x1c]
	ldr r0, _02149AB4 ; =0x45800000
	bls _021497D0
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021497DC
_021497D0:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021497DC:
	bl _ffix
	mov r7, r0
	mov r0, r9
	bl _ffix
	mov r2, r7
	str r0, [sp]
	mov r0, #0
	str r0, [sp, #4]
	ldr r1, [r8, #0x24]
	add r0, r6, #0x324
	add r0, r0, #0x1c00
	rsb r3, r1, #0x168000
	b _02149A7C
_02149810:
	add r7, r7, #1
	add r8, r8, #0x38
_02149818:
	ldr r0, [r5, #0xc]
	cmp r7, r0
	blt _02149720
	b _02149A84
_02149828:
	add r0, r5, #0x364
	add r8, r0, #0x4000
	mov r7, #0
	b _02149878
_02149838:
	ldrb r0, [r8, #0x20]
	cmp r0, #5
	beq _0214984C
	cmp r0, #6
	bne _02149870
_0214984C:
	ldrsh r1, [r8, #0x22]
	ldrsb r0, [r4]
	cmp r1, r0
	bne _02149870
	ldr r2, [r8, #0x28]
	ldr r1, _02149ABC ; =0x0214CAD0
	add r0, sp, #0x14
	bl sprintf
	b _02149884
_02149870:
	add r7, r7, #1
	add r8, r8, #0x38
_02149878:
	ldr r0, [r5, #0xc]
	cmp r7, r0
	blt _02149838
_02149884:
	ldr r0, [r5, #0xc]
	cmp r7, r0
	bge _021498A4
	ldrsb r1, [r4]
	add r0, r6, #0x324
	add r2, sp, #0x14
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc
_021498A4:
	ldr r0, [r4, #0x18]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x18]
	ldr r0, _02149AB4 ; =0x45800000
	bls _021498D0
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021498DC
_021498D0:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021498DC:
	mov r9, r0
	ldr r0, [r4, #0x14]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x14]
	ldr r0, _02149AB4 ; =0x45800000
	bls _0214990C
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _02149918
_0214990C:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_02149918:
	mov r7, r0
	ldr r0, [r4, #0x10]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x10]
	ldr r0, _02149AB4 ; =0x45800000
	bls _02149948
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _02149954
_02149948:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_02149954:
	bl _ffix
	mov r8, r0
	mov r0, r7
	bl _ffix
	mov r7, r0
	mov r0, r9
	bl _ffix
	mov r3, r7
	str r0, [sp]
	mov r7, #0
	str r7, [sp, #4]
	add r0, r6, #0x324
	ldrsb r1, [r4]
	mov r2, r8
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection15setMapObjectPosEillli
	ldr r0, [r4, #0x24]
	mov r1, r7
	bl _fgr
	ldr r1, [r4, #0x24]
	ldr r0, _02149AB4 ; =0x45800000
	bls _021499C0
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _021499CC
_021499C0:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_021499CC:
	mov r9, r0
	ldr r0, [r4, #0x20]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x20]
	ldr r0, _02149AB4 ; =0x45800000
	bls _021499FC
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _02149A08
_021499FC:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_02149A08:
	mov r7, r0
	ldr r0, [r4, #0x1c]
	mov r1, #0
	bl _fgr
	ldr r1, [r4, #0x1c]
	ldr r0, _02149AB4 ; =0x45800000
	bls _02149A38
	bl _fmul
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _02149A44
_02149A38:
	bl _fmul
	mov r1, #0x3f000000
	bl _fsub
_02149A44:
	bl _ffix
	mov r8, r0
	mov r0, r7
	bl _ffix
	mov r7, r0
	mov r0, r9
	bl _ffix
	str r0, [sp]
	mov r0, #0
	str r0, [sp, #4]
	add r0, r6, #0x324
	mov r2, r8
	mov r3, r7
	add r0, r0, #0x1c00
_02149A7C:
	ldrsb r1, [r4]
	bl _ZN15CSceneDirection15setMapObjectRotEillli
_02149A84:
	add r10, r10, #1
	add r4, r4, #0x38
_02149A8C:
	cmp r10, r11
	blt _021493FC
	mov r0, r11
	add sp, sp, #0x74
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02149AA0: .word ov131_0214CAB0
_02149AA4: .word gSceneArchives
_02149AA8: .word gGameData
_02149AAC: .word ov131_0214CABC
_02149AB0: .word ov131_0214CAC0
_02149AB4: .word 0x45800000
_02149AB8: .word ov131_0214CAC8
_02149ABC: .word ov131_0214CAD0
	arm_func_end FUN_ov131_02149388

	arm_func_start FUN_ov131_02149ac0
FUN_ov131_02149ac0: ; 0x02149AC0
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r0, r4, #0x6000
	ldr r0, [r0, #0x228]
	cmp r0, #0
	moveq r0, #1
	ldmeqfd sp!, {r4, pc}
	add r0, r4, #0x324
	add r0, r0, #0x1c00
	bl FUN_02038670
	add r0, r4, #0x6000
	ldr r1, [r0, #0x228]
	ldr r0, _02149B0C ; =gAllocator
	bl _ZN10CAllocator10deallocateEPv
	add r0, r4, #0x6000
	mov r1, #0
	str r1, [r0, #0x228]
	mov r0, #1
	ldmfd sp!, {r4, pc}
_02149B0C: .word gAllocator
	arm_func_end FUN_ov131_02149ac0

	arm_func_start FUN_ov131_02149b10
FUN_ov131_02149b10: ; 0x02149B10
	add r0, r0, #0x324
	ldr r12, _02149B20 ; =FUN_02037f38
	add r0, r0, #0x1c00
	bx r12
_02149B20: .word FUN_02037f38
	arm_func_end FUN_ov131_02149b10

	arm_func_start FUN_ov131_02149b24
FUN_ov131_02149b24: ; 0x02149B24
	add r0, r0, #0x324
	ldr r12, _02149B34 ; =FUN_02037c58
	add r0, r0, #0x1c00
	bx r12
_02149B34: .word FUN_02037c58
	arm_func_end FUN_ov131_02149b24

	arm_func_start FUN_ov131_02149b38
FUN_ov131_02149b38: ; 0x02149B38
	add r0, r0, #0x324
	ldr r12, _02149B48 ; =FUN_02037c78
	add r0, r0, #0x1c00
	bx r12
_02149B48: .word FUN_02037c78
	arm_func_end FUN_ov131_02149b38

	arm_func_start FUN_ov131_02149b4c
FUN_ov131_02149b4c: ; 0x02149B4C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x10
	mov r4, r1
	add r3, sp, #0xc
	mov r1, #6
	mov r2, #0x40
	mov r5, r0
	bl _ZN11CPlayLoader14beginRawScriptEimPPv
	ldr r1, [r4, #0x34]
	mov r7, r0
	cmp r1, #0
	beq _02149C18
	ldr r0, _02149D1C ; =gLogicThink
	bl FUN_ov16_020edec4
	cmp r0, #0
	bne _02149C18
	ldr r0, [sp, #0xc]
	ldr r1, _02149D20 ; =0x0214CAD8
	bl STD_CopyString
	mov r8, #1
	ldr r4, _02149D24 ; =0x0000306B
	mov r0, r5
	mov r1, r7
	mov r2, r4
	mov r3, r8
	str r8, [sp]
	mov r6, #4
	str r6, [sp, #4]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r2, #2
	stmia sp, {r2, r6}
	mov r1, r0
	str r2, [sp, #8]
	mov r0, r5
	mov r3, r8
	sub r2, r4, #0x4f
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	str r8, [sp]
	ldr r3, [sp, #0xc]
	mov r1, r0
	str r3, [sp, #4]
	sub r2, r4, #0x4e
	mov r0, r5
	mov r3, r8
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, r5
	bl _ZN11CPlayLoader15finishRawScriptEP18SScriptInstruction
	add sp, sp, #0x10
	mov r0, r8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02149C18:
	ldrsh r9, [r4, #0x22]
	add r0, r5, #0x324
	mov r11, #0
	mov r1, r9
	mov r2, r11
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection17setMapObjectLayerEii
	ldr r6, [sp, #0xc]
	ldr r1, _02149D28 ; =0x0214CB00
	mov r0, r6
	add r10, r6, #8
	bl STD_CopyString
	ldr r1, _02149D2C ; =0x0214CB08
	mov r0, r10
	bl STD_CopyString
	mov r8, #2
	mov r1, r7
	mov r7, #1
	str r8, [sp]
	str r7, [sp, #4]
	str r6, [sp, #8]
	ldr r6, _02149D30 ; =0x00003014
	mov r0, r5
	mov r3, r7
	mov r2, r6
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	str r8, [sp]
	str r7, [sp, #4]
	ldr r2, [r4, #0x2c]
	mov r1, r0
	str r2, [sp, #8]
	mov r0, r5
	add r2, r6, #1
	mov r3, r11
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	stmia sp, {r8, r9, r10}
	mov r0, r5
	add r2, r6, #0x2f
	mov r3, r7
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	ldr r0, [r4, #0x30]
	cmp r0, #0
	beq _02149D08
	mov r0, r5
	mov r3, r7
	str r11, [sp]
	sub r2, r6, #0xf
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	str r7, [sp]
	ldr r2, [r4, #0x30]
	mov r1, r0
	sub r4, r2, #1
	ldr r2, _02149D34 ; =0x00004026
	mov r0, r5
	mov r3, r7
	str r4, [sp, #4]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
_02149D08:
	mov r0, r5
	bl _ZN11CPlayLoader15finishRawScriptEP18SScriptInstruction
	mov r0, #1
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02149D1C: .word gLogicThink
_02149D20: .word ov131_0214CAD8
_02149D24: .word 0x0000306B
_02149D28: .word ov131_0214CB00
_02149D2C: .word ov131_0214CB08
_02149D30: .word 0x00003014
_02149D34: .word 0x00004026
	arm_func_end FUN_ov131_02149b4c

	arm_func_start FUN_ov131_02149d38
FUN_ov131_02149d38: ; 0x02149D38
	add r2, r0, #0x6000
	ldr r2, [r2, #0x22c]
	cmp r1, r2
	movge r0, #1
	bxge lr
	mov r2, r1, asr #2
	add r2, r1, r2, lsr #29
	add r0, r0, r2, asr #3
	add r3, r0, #0x6000
	mov r2, r1, lsr #0x1f
	rsb r0, r2, r1, lsl #29
	ldrb r1, [r3, #0x234]
	add r0, r2, r0, ror #29
	mov r2, #1
	and r0, r1, r2, lsl r0
	bx lr
	arm_func_end FUN_ov131_02149d38

	arm_func_start FUN_ov131_02149d78
FUN_ov131_02149d78: ; 0x02149D78
	stmfd sp!, {r0, r1, r2, r3}
	stmfd sp!, {r4, lr}
	sub sp, sp, #0x10
	mov r4, r1
	bl FUN_ov131_02149d38
	cmp r0, #0
	addne sp, sp, #0x10
	movne r0, #0
	ldmnefd sp!, {r4, lr}
	addne sp, sp, #0x10
	bxne lr
	cmp r4, #0
	beq _02149DF4
	ldr r3, _02149E44 ; =gAllocator
	ldr r1, _02149E48 ; =0x0214CB10
	ldr r0, [r3]
	cmp r0, #0
	beq _02149E30
	sub r2, r4, #1
	mov r2, r2, lsl #4
	add r2, r2, #0x10
	str r2, [sp]
	mov r2, #0x10
	str r2, [sp, #4]
	mov r12, #0
	str r12, [sp, #8]
	mov r12, #1
	add r2, sp, #0x20
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
	b _02149E30
_02149DF4:
	ldr r0, _02149E4C ; =gDungeonManager
	ldr r0, [r0]
	bl FUN_ov16_020f8860
	ldr lr, [sp, #0x20]
	add r12, r0, #0x14
	mov r3, #4
_02149E0C:
	ldrh r2, [r12]
	ldrh r1, [r12, #2]
	add r12, r12, #4
	subs r3, r3, #1
	strh r1, [lr, #2]
	strh r2, [lr], #4
	bne _02149E0C
	mov r1, #0
	strh r1, [r0, #0x14]
_02149E30:
	mov r0, #1
	add sp, sp, #0x10
	ldmfd sp!, {r4, lr}
	add sp, sp, #0x10
	bx lr
_02149E44: .word gAllocator
_02149E48: .word ov131_0214CB10
_02149E4C: .word gDungeonManager
	arm_func_end FUN_ov131_02149d78

	arm_func_start FUN_ov131_02149e50
FUN_ov131_02149e50: ; 0x02149E50
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x9c
	mov r7, #0
	str r7, [sp, #0x20]
	ldrsh r11, [r1, #0x22]
	mov r10, r0
	add r0, r10, #0x324
	mov r1, r11
	add r0, r0, #0x1c00
	add r4, sp, #0x30
	bl FUN_020388f8
	movs r6, r0
	addmi sp, sp, #0x9c
	movmi r0, r7
	ldmmifd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r0, r10, #0x324
	mov r1, r11
	add r0, r0, #0x1c00
	bl _ZN15CSceneDirection15getMapObjectKeyEi
	ldr r1, _0214A518 ; =g3DGameMapObject
	mov r2, r0
	ldr r1, [r1]
	add r0, sp, #0x24
	bl FUN_0205fb80
	ldr r1, [sp, #0x24]
	ldr r0, [sp, #0x28]
	str r1, [sp, #0x80]
	ldr r1, [sp, #0x2c]
	str r0, [sp, #0x84]
	str r1, [sp, #0x88]
	mov r0, r10
	mov r1, #0x12
	mov r2, #0xc8
	add r3, sp, #0x20
	bl _ZN11CPlayLoader14beginRawScriptEimPPv
	mov r5, r0
	ldr r0, [sp, #0x20]
	ldr r1, _0214A51C ; =0x0214CB30
	bl STD_CopyString
	ldr r0, [sp, #0x20]
	add r8, r0, #8
	strb r7, [r0, #8]
	add r0, r8, #0x40
	b _02149F0C
_02149F00:
	add r1, r0, r7, lsl #4
	str r1, [r4, r7, lsl #2]
	add r7, r7, #1
_02149F0C:
	cmp r7, #4
	blt _02149F00
	mov r9, #0
	add r2, sp, #0x8c
	mov r0, r10
	mov r1, r6
	mov r7, r9
	bl FUN_ov131_02149d78
	cmp r0, #0
	beq _0214A180
	cmp r6, #0
	beq _02149F70
	mov r3, r6, lsr #0x1f
	rsb r0, r3, r6, lsl #29
	add r1, r10, #0x234
	add r3, r3, r0, ror #29
	mov r0, #1
	mov r2, r6, asr #2
	mov r3, r0, lsl r3
	add r4, r1, #0x6000
	add r0, r6, r2, lsr #29
	ldrb r2, [r4, r0, asr #3]
	and r1, r3, #0xff
	orr r1, r2, r1
	strb r1, [r4, r0, asr #3]
_02149F70:
	ldr r0, _0214A520 ; =gConfig
	ldr r1, _0214A524 ; =0x0214CB38
	bl _ZN7CConfig8getParamEPKc
	cmp r0, #0
	beq _02149F8C
	cmp r0, #1
	beq _02149F94
_02149F8C:
	mov r2, #0
	b _02149F98
_02149F94:
	mov r2, #1
_02149F98:
	add r0, sp, #0x8c
	mov r1, r2, lsl #2
	ldrh r7, [r0, r1]
	add r0, r0, r2, lsl #2
	ldrh r0, [r0, #2]
	strh r7, [sp, #0x1c]
	cmp r7, #0
	strh r0, [sp, #0x1e]
	ldreqh r7, [sp, #0x8c]
	ldreqh r0, [sp, #0x8e]
	streqh r7, [sp, #0x1c]
	streqh r0, [sp, #0x1e]
	cmp r7, #0
	beq _0214A180
	cmp r7, #0x200
	beq _0214A11C
	ldr r0, _0214A528 ; =0x00000201
	cmp r7, r0
	beq _0214A0B4
	ldr r0, _0214A52C ; =gLogicThink
	mov r1, r7
	bl _ZN11CLogicThink11getItemDataEi
	movs r4, r0
	moveq r7, #0
	beq _0214A180
	ldrh r0, [sp, #0x1e]
	mov r1, r7
	cmp r0, #0
	moveq r0, #1
	streqh r0, [sp, #0x1e]
	ldrh r2, [sp, #0x1e]
	ldr r0, _0214A52C ; =gLogicThink
	bl _ZN11CLogicThink7addItemEii ; may be ov17 ; ov16(Mica)
	cmp r0, #0
	bne _0214A0A8
	mov r0, r8
	mov r1, r4
	bl STD_ConcatenateString
	ldrb r0, [r4, #0x1d]
	cmp r0, #0xe
	beq _0214A074
	cmp r0, #0xf
	beq _0214A050
	cmp r0, #0x11
	beq _0214A07C
	b _0214A088
_0214A050:
	ldr r1, _0214A530 ; =0x0214CB40
	mov r0, r8
	bl STD_ConcatenateString
	add r0, sp, #0x30
	ldr r0, [r0, r9, lsl #2]
	ldr r1, _0214A534 ; =0x0214CB4C
	add r9, r9, #1
	bl STD_CopyString
	b _0214A088
_0214A074:
	ldr r1, _0214A538 ; =0x0214CB58
	b _0214A080
_0214A07C:
	ldr r1, _0214A53C ; =0x0214CB74
_0214A080:
	mov r0, r8
	bl STD_ConcatenateString
_0214A088:
	ldrb r0, [r4, #0x1d]
	cmp r0, #0xe
	cmpne r0, #0x11
	beq _0214A180
	ldr r1, _0214A540 ; =0x0214CB84
	mov r0, r8
	bl STD_ConcatenateString
	b _0214A180
_0214A0A8:
	ldrh r0, [r4, #0x20]
	ldr r7, _0214A528 ; =0x00000201
	strh r0, [sp, #0x1e]
_0214A0B4:
	ldrh r2, [sp, #0x1e]
	ldr r1, _0214A544 ; =0x0214CB88
	add r0, sp, #0x60
	bl sprintf
	add r4, sp, #0x40
	add r0, sp, #0x60
	mov r1, r4
	bl _ZN8Graphics18ConvertToFullWidthEPcS0_
	ldr r1, _0214A548 ; =0x0214CB8C
	mov r0, r8
	bl STD_ConcatenateString
	mov r1, r4
	mov r0, r8
	bl STD_ConcatenateString
	ldr r1, _0214A54C ; =0x0214CB9C
	mov r0, r8
	bl STD_ConcatenateString
	add r0, sp, #0x30
	ldr r0, [r0, r9, lsl #2]
	ldr r1, _0214A550 ; =0x0214CBA0
	add r9, r9, #1
	bl STD_CopyString
	ldrh r1, [sp, #0x1e]
	ldr r0, _0214A52C ; =gLogicThink
	bl FUN_ov16_020edf8c
	b _0214A180
_0214A11C:
	ldrh r2, [sp, #0x1e]
	ldr r1, _0214A554 ; =0x0214CBAC
	add r0, sp, #0x60
	bl sprintf
	add r4, sp, #0x40
	add r0, sp, #0x60
	mov r1, r4
	bl _ZN8Graphics18ConvertToFullWidthEPcS0_
	ldr r1, _0214A558 ; =0x0214CBB0
	mov r0, r8
	bl STD_ConcatenateString
	mov r1, r4
	mov r0, r8
	bl STD_ConcatenateString
	ldr r1, _0214A55C ; =0x0214CBC0
	mov r0, r8
	bl STD_ConcatenateString
	add r0, sp, #0x30
	ldr r0, [r0, r9, lsl #2]
	ldr r1, _0214A560 ; =0x0214CBC4
	add r9, r9, #1
	bl STD_CopyString
	ldrh r1, [sp, #0x1e]
	ldr r0, _0214A52C ; =gLogicThink
	bl FUN_ov16_020edfe4
_0214A180:
	cmp r7, #0
	add r4, sp, #0x30
	beq _0214A1B8
	ldr r1, _0214A564 ; =0x0214CBD0
	mov r0, r8
	bl STD_ConcatenateString
	ldr r0, [r4, r9, lsl #2]
	ldr r1, _0214A568 ; =0x0214CBE8
	add r9, r9, #1
	bl STD_CopyString
	ldr r0, [r4, r9, lsl #2]
	ldr r1, _0214A56C ; =0x0214CBEC
	bl STD_CopyString
	b _0214A1D0
_0214A1B8:
	ldr r1, _0214A570 ; =0x0214CBF0
	mov r0, r8
	bl STD_CopyString
	ldr r0, [r4, r9, lsl #2]
	ldr r1, _0214A574 ; =0x0214CC04
	bl STD_CopyString
_0214A1D0:
	cmp r7, #0
	mov r4, #2
	cmpne r7, #0x400
	bge _0214A23C
	str r4, [sp]
	mov r9, #0x1f
	str r9, [sp, #4]
	ldr r2, _0214A578 ; =0x00003FFF
	mov r0, r10
	mov r1, r5
	mov r3, #1
	str r7, [sp, #8]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, #4
	stmia sp, {r0, r9}
	ldr r5, [sp, #0x80]
	ldr r0, [sp, #0x84]
	str r5, [sp, #8]
	str r0, [sp, #0xc]
	ldr r5, [sp, #0x88]
	rsb r2, r4, #0x3040
	mov r3, #1
	mov r0, r10
	str r5, [sp, #0x10]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r5, r0
_0214A23C:
	cmp r7, #0
	beq _0214A2B8
	beq _0214A270
	str r4, [sp]
	mov r3, #0
	mov r1, r5
	ldr r2, _0214A57C ; =0x00003015
	mov r0, r10
	str r3, [sp, #4]
	mov r5, #0xf
	str r5, [sp, #8]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r5, r0
_0214A270:
	ldr r9, _0214A580 ; =0x00003043
	stmia sp, {r4, r11}
	ldr r11, [sp, #0x20]
	mov r0, r10
	mov r1, r5
	mov r2, r9
	mov r3, #0
	str r11, [sp, #8]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r3, #1
	mov r1, r0
	str r3, [sp]
	mov r0, #0x1e
	str r0, [sp, #4]
	sub r2, r9, #0x41
	mov r0, r10
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r5, r0
_0214A2B8:
	cmp r7, #0
	beq _0214A364
	cmp r7, #0x400
	bge _0214A318
	str r4, [sp]
	mov r0, #0x1f
	str r0, [sp, #4]
	ldr r9, _0214A580 ; =0x00003043
	ldr r11, [sp, #0x20]
	mov r0, r10
	mov r1, r5
	mov r2, r9
	mov r3, #0
	str r11, [sp, #8]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r3, #1
	mov r1, r0
	str r3, [sp]
	mov r0, #0x14
	str r0, [sp, #4]
	sub r2, r9, #0x41
	mov r0, r10
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r5, r0
_0214A318:
	ldr r9, _0214A57C ; =0x00003015
	str r4, [sp]
	mov r3, #0
	mov r1, r5
	mov r0, r10
	mov r2, r9
	str r3, [sp, #4]
	mov r5, #0x10
	str r5, [sp, #8]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r3, #1
	mov r1, r0
	str r3, [sp]
	mov r0, #0xa
	str r0, [sp, #4]
	sub r2, r9, #0x13
	mov r0, r10
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r5, r0
_0214A364:
	mov r3, #1
	ldr r9, _0214A584 ; =0x0000306B
	mov r1, r5
	mov r5, r3
	str r5, [sp]
	mov r5, #4
	mov r0, r10
	mov r2, r9
	str r5, [sp, #4]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	sub r11, r9, #0x4f
	stmia sp, {r4, r5}
	mov r1, r0
	mov r0, r10
	mov r2, r11
	mov r3, #1
	str r4, [sp, #8]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, #5
	stmia sp, {r0, r8}
	ldr r2, [sp, #0x30]
	ldr r0, [sp, #0x34]
	str r2, [sp, #8]
	str r0, [sp, #0xc]
	ldr r2, [sp, #0x38]
	ldr r0, [sp, #0x3c]
	str r2, [sp, #0x10]
	str r0, [sp, #0x14]
	sub r2, r9, #0x4e
	mov r0, r10
	mov r3, #1
	str r2, [sp, #0x18]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, #1
	str r1, [sp]
	mov r1, r0
	mov r0, #0x1f
	str r0, [sp, #4]
	mov r0, r10
	sub r2, r9, #0x2e
	mov r3, #1
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	cmp r6, #0
	mov r5, r0
	bne _0214A500
	cmp r7, #0
	beq _0214A500
	add r8, r8, #0x80
	ldr r1, _0214A588 ; =0x0214CC0C
	mov r0, r8
	bl STD_CopyString
	ldr r1, _0214A58C ; =0x0214CC30
	add r0, r8, #0x22
	bl STD_CopyString
	ldr r1, _0214A590 ; =0x0214CC38
	add r0, r8, #0x2a
	bl STD_CopyString
	mov r6, #0
	str r6, [sp]
	mov r1, r5
	sub r5, r9, #0x4d
	str r6, [sp, #4]
	mov r0, r10
	mov r2, r5
	mov r3, #1
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	str r6, [sp]
	mov r1, r0
	add r2, r9, #0x22
	str r6, [sp, #4]
	mov r0, r10
	mov r3, #1
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	str r4, [sp]
	mov r1, #5
	str r1, [sp, #4]
	mov r1, #1
	str r1, [sp, #8]
	mov r1, r0
	mov r2, r11
	mov r0, r10
	mov r3, #1
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, #3
	stmia sp, {r0, r8}
	add r0, r8, #0x22
	str r0, [sp, #8]
	add r0, r8, #0x2a
	str r0, [sp, #0xc]
	ldr r2, [sp, #0x18]
	mov r0, r10
	mov r3, #1
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	str r6, [sp]
	mov r1, r0
	mov r2, r5
	mov r3, #1
	mov r0, r10
	str r6, [sp, #4]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r5, r0
_0214A500:
	mov r0, r10
	mov r1, r5
	bl _ZN11CPlayLoader15finishRawScriptEP18SScriptInstruction
	mov r0, #1
	add sp, sp, #0x9c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0214A518: .word g3DGameMapObject
_0214A51C: .word ov131_0214CB30
_0214A520: .word gConfig
_0214A524: .word ov131_0214CB38
_0214A528: .word 0x00000201
_0214A52C: .word gLogicThink
_0214A530: .word ov131_0214CB40
_0214A534: .word ov131_0214CB4C
_0214A538: .word ov131_0214CB58
_0214A53C: .word ov131_0214CB74
_0214A540: .word ov131_0214CB84
_0214A544: .word ov131_0214CB88
_0214A548: .word ov131_0214CB8C
_0214A54C: .word ov131_0214CB9C
_0214A550: .word ov131_0214CBA0
_0214A554: .word ov131_0214CBAC
_0214A558: .word ov131_0214CBB0
_0214A55C: .word ov131_0214CBC0
_0214A560: .word ov131_0214CBC4
_0214A564: .word ov131_0214CBD0
_0214A568: .word ov131_0214CBE8
_0214A56C: .word ov131_0214CBEC
_0214A570: .word ov131_0214CBF0
_0214A574: .word ov131_0214CC04
_0214A578: .word 0x00003FFF
_0214A57C: .word 0x00003015
_0214A580: .word 0x00003043
_0214A584: .word 0x0000306B
_0214A588: .word ov131_0214CC0C
_0214A58C: .word ov131_0214CC30
_0214A590: .word ov131_0214CC38
	arm_func_end FUN_ov131_02149e50

	arm_func_start FUN_ov131_0214a594
FUN_ov131_0214a594: ; 0x0214A594
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x50
	add r3, sp, #0xc
	mov r1, #5
	mov r2, #0x80
	mov r9, r0
	bl _ZN11CPlayLoader14beginRawScriptEimPPv
	ldr r1, [sp, #0xc]
	mov r7, #0
	strb r7, [r1]
	ldr r10, _0214A740 ; =0x020A0640
	add r6, sp, #0x30
	mov r8, r0
	ldrh r2, [r10, #0xa0]
	ldr r1, _0214A744 ; =0x0214CC40
	mov r0, r6
	bl sprintf
	add r5, sp, #0x10
	mov r0, r6
	mov r1, r5
	bl _ZN8Graphics18ConvertToFullWidthEPcS0_
	ldr r0, [sp, #0xc]
	ldr r1, _0214A748 ; =0x0214CC44
	bl STD_ConcatenateString
	ldr r0, [sp, #0xc]
	mov r1, r5
	bl STD_ConcatenateString
	ldr r0, [sp, #0xc]
	ldr r1, _0214A74C ; =0x0214CC54
	bl STD_ConcatenateString
	ldr r0, [sp, #0xc]
	ldr r1, _0214A750 ; =0x0214CC60
	bl STD_ConcatenateString
	ldrh r1, [r10, #0xa0]
	ldr r4, _0214A754 ; =gLogicThink
	mov r0, r4
	rsb r1, r1, #0
	bl FUN_ov16_020edf8c
	ldrh r2, [r10, #0x9e]
	ldr r1, _0214A758 ; =0x0214CC64
	mov r0, r6
	bl sprintf
	mov r0, r6
	mov r1, r5
	bl _ZN8Graphics18ConvertToFullWidthEPcS0_
	ldr r0, [sp, #0xc]
	ldr r1, _0214A75C ; =0x0214CC68
	bl STD_ConcatenateString
	ldr r0, [sp, #0xc]
	mov r1, r5
	bl STD_ConcatenateString
	ldr r0, [sp, #0xc]
	ldr r1, _0214A760 ; =0x0214CC78
	bl STD_ConcatenateString
	ldr r0, [sp, #0xc]
	ldr r1, _0214A764 ; =0x0214CC84
	bl STD_ConcatenateString
	ldrh r1, [r10, #0x9e]
	mov r0, r4
	rsb r1, r1, #0
	bl FUN_ov16_020edfe4
	ldr r0, [sp, #0xc]
	ldr r1, _0214A768 ; =0x0214CC88
	bl STD_ConcatenateString
	strb r7, [r10, #0x9d]
	strh r7, [r10, #0xa0]
	mov r5, #1
	strh r7, [r10, #0x9e]
	ldr r4, _0214A76C ; =0x00003002
	str r5, [sp]
	mov r0, #0xf
	str r0, [sp, #4]
	mov r1, r8
	mov r0, r9
	mov r3, r5
	mov r2, r4
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	str r5, [sp]
	mov r0, #4
	str r0, [sp, #4]
	mov r0, r9
	add r2, r4, #0x69
	mov r3, r5
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, #2
	str r0, [sp]
	str r0, [sp, #4]
	str r0, [sp, #8]
	mov r0, r9
	add r2, r4, #0x1a
	mov r3, r5
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	str r5, [sp]
	add r2, r4, #0x1b
	ldr r4, [sp, #0xc]
	mov r3, r5
	mov r0, r9
	str r4, [sp, #4]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, r9
	bl _ZN11CPlayLoader15finishRawScriptEP18SScriptInstruction
	add sp, sp, #0x50
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0214A740: .word gGameData
_0214A744: .word ov131_0214CC40
_0214A748: .word ov131_0214CC44
_0214A74C: .word ov131_0214CC54
_0214A750: .word ov131_0214CC60
_0214A754: .word gLogicThink
_0214A758: .word ov131_0214CC64
_0214A75C: .word ov131_0214CC68
_0214A760: .word ov131_0214CC78
_0214A764: .word ov131_0214CC84
_0214A768: .word ov131_0214CC88
_0214A76C: .word 0x00003002
	arm_func_end FUN_ov131_0214a594

	arm_func_start FUN_ov131_0214a770
FUN_ov131_0214a770: ; 0x0214A770
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x78
	ldr r9, _0214A884 ; =0x020A0640
	mov r8, r0
	ldrh r1, [r9, #0xa4]
	cmp r1, #0
	addeq sp, sp, #0x78
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r0, _0214A888 ; =gLogicThink
	add r2, sp, #0x10
	bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
	cmp r0, #0
	addeq sp, sp, #0x78
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r7, #4
	add r3, sp, #0xc
	mov r0, r8
	mov r1, r7
	mov r2, #0x80
	bl _ZN11CPlayLoader14beginRawScriptEimPPv
	ldr r1, [sp, #0xc]
	mov r6, #0
	strb r6, [r1]
	mov r4, r0
	ldr r0, [sp, #0xc]
	add r1, sp, #0x2c
	bl STD_ConcatenateString
	ldr r0, [sp, #0xc]
	ldr r1, _0214A88C ; =0x0214CC98
	bl STD_ConcatenateString
	mov r5, #1
	mov r1, r4
	ldr r4, _0214A890 ; =0x00003002
	str r5, [sp]
	mov r0, #0xf
	str r0, [sp, #4]
	mov r0, r8
	mov r3, r5
	mov r2, r4
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	stmia sp, {r5, r7}
	mov r0, r8
	add r2, r4, #0x69
	mov r3, r5
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r2, #2
	mov r1, r0
	str r2, [sp]
	mov r0, #3
	stmib sp, {r0, r2}
	mov r0, r8
	add r2, r4, #0x1a
	mov r3, r5
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	str r5, [sp]
	add r2, r4, #0x1b
	ldr r4, [sp, #0xc]
	mov r3, r5
	mov r0, r8
	str r4, [sp, #4]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, r8
	bl _ZN11CPlayLoader15finishRawScriptEP18SScriptInstruction
	strh r6, [r9, #0xa4]
	add sp, sp, #0x78
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0214A884: .word gGameData
_0214A888: .word gLogicThink
_0214A88C: .word ov131_0214CC98
_0214A890: .word 0x00003002
	arm_func_end FUN_ov131_0214a770

	arm_func_start FUN_ov131_0214a894
FUN_ov131_0214a894: ; 0x0214A894
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x18
	mov r4, r0
	mov r8, #0x89
	ldr r0, _0214AA90 ; =gLogicThink
	mov r1, r8
	mov r9, #0
	bl _ZN11CLogicThink11getItemDataEi
	mov r6, r0
	add r3, sp, #0x14
	mov r0, r4
	mov r1, #5
	mov r2, #0x80
	bl _ZN11CPlayLoader14beginRawScriptEimPPv
	ldr r1, [sp, #0x14]
	mov r5, r0
	strb r9, [r1]
	ldr r0, [sp, #0x14]
	ldr r1, _0214AA94 ; =0x0214CCB8
	bl STD_ConcatenateString
	ldr r0, [sp, #0x14]
	mov r1, r6
	bl STD_ConcatenateString
	ldr r0, [sp, #0x14]
	ldr r1, _0214AA98 ; =0x0214CCDC
	bl STD_ConcatenateString
	ldr r0, [sp, #0x14]
	ldr r1, _0214AA9C ; =0x0214CCE0
	bl STD_ConcatenateString
	ldr r0, [sp, #0x14]
	bl strlen
	mov r7, r0
	ldr r0, [sp, #0x14]
	ldr r1, _0214AAA0 ; =0x0214CCF8
	add r0, r0, r7
	add r0, r0, #2
	bl STD_ConcatenateString
	ldr r0, [sp, #0x14]
	ldr r1, _0214AAA4 ; =0x0214CD04
	add r0, r0, r7
	add r0, r0, #0xc
	bl STD_ConcatenateString
	ldr r0, [sp, #0x14]
	ldr r1, _0214AAA8 ; =0x0214CD08
	add r0, r0, r7
	add r0, r0, #0x10
	bl STD_ConcatenateString
	mov r6, #1
	mov r1, r5
	ldr r5, _0214AAAC ; =0x00003002
	str r6, [sp]
	mov r0, #0xf
	str r0, [sp, #4]
	mov r0, r4
	mov r3, r6
	mov r2, r5
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, #3
	stmia sp, {r0, r9}
	ldr r2, _0214AAB0 ; =0x0214CD0C
	mov r0, r4
	str r2, [sp, #8]
	str r9, [sp, #0xc]
	mov r3, r9
	add r2, r5, #0x15
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	str r6, [sp]
	mov r9, #4
	mov r0, r4
	add r2, r5, #0x69
	mov r3, r6
	str r9, [sp, #4]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	mov r0, #2
	stmia sp, {r0, r9}
	str r0, [sp, #8]
	mov r0, r4
	add r2, r5, #0x1a
	mov r3, r6
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	mov r1, r0
	str r9, [sp]
	add r2, r5, #0x1b
	ldr r5, [sp, #0x14]
	mov r3, r6
	str r5, [sp, #4]
	ldr r5, [sp, #0x14]
	mov r0, r4
	add r5, r5, r7
	add r5, r5, #2
	str r5, [sp, #8]
	ldr r5, [sp, #0x14]
	add r5, r5, r7
	add r5, r5, #0xc
	str r5, [sp, #0xc]
	ldr r5, [sp, #0x14]
	add r5, r5, r7
	add r5, r5, #0x10
	str r5, [sp, #0x10]
	bl _ZN11CPlayLoader17appendInstructionEP18SScriptInstructionthiz
	ldr r6, _0214AAB4 ; =0x020A0640
	ldr r7, _0214AAB8 ; =0x020A0700
	ldrb r2, [r6, #0x149]
	mov r5, r0
	mov r0, r7
	add r2, r2, #1
	mov r1, r8
	and r2, r2, #0xff
	bl FUN_ov16_020eef64
	ldrb r0, [r6, #0x149]
	cmp r0, #0x63
	bls _0214AA70
	mov r0, r7
	mov r1, r8
	mov r2, #0x63
	bl FUN_ov16_020eef64
_0214AA70:
	mov r0, r4
	mov r1, r5
	bl _ZN11CPlayLoader15finishRawScriptEP18SScriptInstruction
	ldr r0, _0214AAB4 ; =0x020A0640
	mov r1, #0
	strh r1, [r0, #0xa4]
	add sp, sp, #0x18
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0214AA90: .word gLogicThink
_0214AA94: .word ov131_0214CCB8
_0214AA98: .word ov131_0214CCDC
_0214AA9C: .word ov131_0214CCE0
_0214AAA0: .word ov131_0214CCF8
_0214AAA4: .word ov131_0214CD04
_0214AAA8: .word ov131_0214CD08
_0214AAAC: .word 0x00003002
_0214AAB0: .word ov131_0214CD0C
_0214AAB4: .word gGameData
_0214AAB8: .word unk_020A0700
	arm_func_end FUN_ov131_0214a894

	arm_func_start FUN_ov131_0214aabc
FUN_ov131_0214aabc: ; 0x0214AABC
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r1
	mov r4, r2
	mov r6, r0
	mov r1, #0
	mov r2, #0x48
	b _0214AB0C
_0214AAD8:
	mul r12, r1, r2
	add r3, r6, r12
	add r0, r3, #0x1000
	ldr r0, [r0, #0x660]
	cmp r5, r0
	addeq r0, r3, #0x1600
	ldreqsh r0, [r0, #0x68]
	cmpeq r4, r0
	addeq r0, r6, #0x660
	addeq r0, r0, #0x1000
	addeq r0, r0, r12
	ldmeqfd sp!, {r4, r5, r6, pc}
	add r1, r1, #1
_0214AB0C:
	cmp r1, #0x20
	blt _0214AAD8
	cmp r5, #0
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldr r0, _0214ABB0 ; =g2DAdventureLogic
	mov r1, r5
	ldr r0, [r0]
	mov r2, r4
	bl _ZN17C2DAdventureLogic13findUnitActorEii
	cmp r0, #0
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	mov r1, #0
	mov r2, #0x48
	b _0214AB64
_0214AB4C:
	mla r3, r1, r2, r6
	add r3, r3, #0x1000
	ldr r3, [r3, #0x660]
	cmp r3, #0
	beq _0214AB6C
	add r1, r1, #1
_0214AB64:
	cmp r1, #0x20
	blt _0214AB4C
_0214AB6C:
	cmp r1, #0x20
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	mov r2, #0x48
	mul r12, r1, r2
	add r2, r6, r12
	add r1, r2, #0x1000
	str r5, [r1, #0x660]
	add r2, r2, #0x1600
	strh r4, [r2, #0x68]
	add r3, r6, #0x660
	str r0, [r1, #0x664]
	add r0, r3, #0x1000
	mov r1, #1
	strh r1, [r2, #0x6a]
	add r0, r0, r12
	ldmfd sp!, {r4, r5, r6, pc}
_0214ABB0: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214aabc

	arm_func_start FUN_ov131_0214abb4
FUN_ov131_0214abb4: ; 0x0214ABB4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x6c
	ldr r5, [sp, #0x88]
	movs r8, r1
	mov r9, r0
	mov r4, #0
	mov r7, r2
	mov r6, r3
	addeq sp, sp, #0x6c
	moveq r0, r4
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
	mov r0, r8
	mov r1, r4
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	beq _0214ABFC
	bl _ZN4Unit11getSaveDataEv
	b _0214AC20
_0214ABFC:
	mov r1, r8, lsl #0x10
	ldr r0, _0214ACF4 ; =gLogicThink
	add r2, sp, #4
	mov r1, r1, lsr #0x10
	bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
	cmp r0, #0
	addeq sp, sp, #0x6c
	moveq r0, r4
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0214AC20:
	cmp r6, #0
	bne _0214AC50
	mov r1, r8, lsl #0x10
	ldr r0, _0214ACF4 ; =gLogicThink
	add r2, sp, #4
	mov r1, r1, lsr #0x10
	bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
	cmp r0, #0
	addeq sp, sp, #0x6c
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
	ldrh r6, [sp, #0x5c]
_0214AC50:
	mov r0, r9
	cmp r5, #0
	mov r1, r8
	mov r2, r7
	moveq r5, #0x32
	bl FUN_ov131_0214aabc
	movs r4, r0
	bne _0214AC84
	mov r1, #0
	mov r0, r9
	mov r2, r1
	bl FUN_ov131_0214aabc
	mov r4, r0
_0214AC84:
	str r8, [r4]
	strh r7, [r4, #8]
	ldr r9, _0214ACF8 ; =g2DAdventureLogic
	str r5, [sp]
	ldr r0, [r9]
	mov r1, r8
	mov r2, r7
	mov r3, r6
	bl FUN_02055004
	mov r1, r0
	str r1, [r4, #4]
	ldr r0, [r9]
	ldr r2, _0214ACFC ; =0x0000C350
	mov r3, #3
	bl FUN_02055528
	ldr r0, _0214AD00 ; =g2DGChar
	str r5, [sp]
	ldr r0, [r0]
	mov r1, r8
	mov r2, r6
	mov r3, #0
	bl FUN_02056ed4
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x11
	strh r0, [r4, #0xa]
	ldr r0, [r4, #4]
	add sp, sp, #0x6c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0214ACF4: .word gLogicThink
_0214ACF8: .word g2DAdventureLogic
_0214ACFC: .word 0x0000C350
_0214AD00: .word g2DGChar
	arm_func_end FUN_ov131_0214abb4

	arm_func_start FUN_ov131_0214ad04
FUN_ov131_0214ad04: ; 0x0214AD04
	stmfd sp!, {r3, r4, r5, lr}
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	bl FUN_ov131_0214aabc
	movs r5, r0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldrh r0, [r5, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _0214AD80 ; =g2DAdventureLogic
	ldr r1, [r5, #4]
	ldr r0, [r4]
	bl FUN_020559a0
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, pc}
	ldr r0, [r4]
	ldr r1, [r5, #4]
	bl FUN_02055324
	ldr r2, _0214AD84 ; =g2DGChar
	mov r1, r0
	ldr r0, [r2]
	mov r2, #1
	bl _ZN8C2DGChar10removeCharEii
	ldr r0, [r4]
	ldr r1, [r5, #4]
	bl _ZN17C2DAdventureLogic11removeActorEi
	mov r0, r5
	mov r1, #0
	mov r2, #0x48
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_0214AD80: .word g2DAdventureLogic
_0214AD84: .word g2DGChar
	arm_func_end FUN_ov131_0214ad04

	arm_func_start FUN_ov131_0214ad88
FUN_ov131_0214ad88: ; 0x0214AD88
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r7, #0
	movs r5, r1
	mov r4, r0
	mov r6, #1
	mov r8, r7
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	sub r0, r8, #1
	cmp r5, r0
	beq _0214AE9C
	mov r1, r5, lsl #0x10
	ldr r0, _0214AFCC ; =gLogicThink
	mov r1, r1, lsr #0x10
	bl FUN_0204bcd8
	sub r1, r8, #1
	cmp r0, r1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r0, r4, #0x660
	add r4, r0, #0x1000
	mov r9, #0x48
	b _0214AE0C
_0214ADDC:
	ldr r0, [r4]
	cmp r0, r5
	bne _0214AE04
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r4
	mov r1, r7
	mov r2, r9
	bl MI_CpuFill8
_0214AE04:
	add r4, r4, #0x48
	add r8, r8, #1
_0214AE0C:
	cmp r8, #0x20
	blt _0214ADDC
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r10, _0214AFD0 ; =g2DAdventureLogic
	mov r1, #1
	ldr r0, [r10]
	bl FUN_02055388
	movs r4, r0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r8, #0
	ldr r7, _0214AFD4 ; =g2DGChar
	b _0214AE90
_0214AE3C:
	ldrh r0, [r4, #0x20]
	cmp r0, r5
	bne _0214AE88
	ldr r9, [r4, #0x5c]
	ldr r0, [r10]
	mov r1, r9
	bl FUN_020559a0
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r10]
	mov r1, r9
	bl FUN_02055324
	mov r1, r0
	ldr r0, [r7]
	mov r2, r6
	bl _ZN8C2DGChar10removeCharEii
	ldr r0, [r10]
	mov r1, r9
	bl _ZN17C2DAdventureLogic11removeActorEi
_0214AE88:
	add r4, r4, #0xd4
	add r8, r8, #1
_0214AE90:
	cmp r8, #0x18
	blt _0214AE3C
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0214AE9C:
	add r0, r4, #0x660
	add r10, r0, #0x1000
	ldr r5, _0214AFD0 ; =g2DAdventureLogic
	ldr r11, _0214AFD4 ; =g2DGChar
	mvn r4, #0
	b _0214AF34
_0214AEB4:
	ldr r1, [r10]
	ldr r0, _0214AFCC ; =gLogicThink
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	bl FUN_0204bcd8
	cmp r0, r4
	beq _0214AF2C
	ldrh r0, [r10, #0xa]
	tst r0, #1
	beq _0214AF30
	mov r0, r10
	mov r1, r7
	mov r2, #0x48
	ldr r9, [r10, #4]
	bl MI_CpuFill8
	ldr r0, [r5]
	mov r1, r9
	bl FUN_020559a0
	cmp r0, #0
	bne _0214AF30
	ldr r0, [r5]
	mov r1, r9
	bl FUN_02055324
	mov r1, r0
	ldr r0, [r11]
	mov r2, r6
	bl _ZN8C2DGChar10removeCharEii
	mov r1, r9
	ldr r0, [r5]
	bl _ZN17C2DAdventureLogic11removeActorEi
_0214AF2C:
	add r10, r10, #0x48
_0214AF30:
	add r8, r8, #1
_0214AF34:
	cmp r8, #0x20
	blt _0214AEB4
	ldr r7, _0214AFD0 ; =g2DAdventureLogic
	mov r1, #1
	ldr r0, [r7]
	bl FUN_02055388
	mov r10, r0
	mov r8, #0
	ldr r11, _0214AFCC ; =gLogicThink
	ldr r5, _0214AFD4 ; =g2DGChar
	mvn r4, #0
	b _0214AFC0
_0214AF64:
	ldrh r1, [r10, #0x20]
	mov r0, r11
	bl FUN_0204bcd8
	cmp r0, r4
	beq _0214AFB8
	ldr r9, [r10, #0x5c]
	ldr r0, [r7]
	mov r1, r9
	bl FUN_020559a0
	cmp r0, #0
	bne _0214AFBC
	ldr r0, [r7]
	mov r1, r9
	bl FUN_02055324
	mov r1, r0
	ldr r0, [r5]
	mov r2, r6
	bl _ZN8C2DGChar10removeCharEii
	ldr r0, [r7]
	mov r1, r9
	bl _ZN17C2DAdventureLogic11removeActorEi
_0214AFB8:
	add r10, r10, #0xd4
_0214AFBC:
	add r8, r8, #1
_0214AFC0:
	cmp r8, #0x18
	blt _0214AF64
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0214AFCC: .word gLogicThink
_0214AFD0: .word g2DAdventureLogic
_0214AFD4: .word g2DGChar
	arm_func_end FUN_ov131_0214ad88

	arm_func_start FUN_ov131_0214afd8
FUN_ov131_0214afd8: ; 0x0214AFD8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xc
	movs r6, r1
	mov r5, r2
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r7, _0214B080 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r7]
	bl FUN_020552cc
	mov r8, r0
	ldr r0, [r7]
	ldr r1, [r4, #4]
	bl FUN_02055324
	ldrh r3, [r8, #0xa8]
	mov r1, #0
	mov r2, r6
	str r3, [sp]
	str r1, [sp, #4]
	ldrb r3, [r8, #0x67]
	ldr r6, _0214B084 ; =g2DGChar
	mov r1, r0
	str r3, [sp, #8]
	ldr r0, [r6]
	mov r3, r5
	bl FUN_02056b24
	ldr r0, [r6]
	mov r1, #1
	bl FUN_02057020
	ldrh r0, [r4, #0xa]
	orr r0, r0, #2
	strh r0, [r4, #0xa]
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0214B080: .word g2DAdventureLogic
_0214B084: .word g2DGChar
	arm_func_end FUN_ov131_0214afd8

	arm_func_start FUN_ov131_0214b088
FUN_ov131_0214b088: ; 0x0214B088
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r5, [sp, #0x18]
	mov r7, r3
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0214B158 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_020552cc
	mov r6, r0
	cmp r5, #0
	bne _0214B0E4
	cmp r6, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	and r1, r7, #0xff
	bl FUN_02054424
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B0E4:
	cmp r7, #0
	beq _0214B104
	mov r0, #0
	str r0, [r4, #0x38]
	mov r1, r5, lsl #0xc
	mov r0, #0x20000
	bl FX_Div
	b _0214B11C
_0214B104:
	mov r2, #0x1f000
	mov r1, r5, lsl #0xc
	mov r0, #0x20000
	str r2, [r4, #0x38]
	bl FX_Div
	rsb r0, r0, #0
_0214B11C:
	str r0, [r4, #0x3c]
	strh r5, [r4, #0x40]
	cmp r6, #0
	beq _0214B148
	mov r0, r6
	mov r1, #1
	bl FUN_02054424
	ldr r1, [r4, #0x38]
	mov r0, r6
	mov r1, r1, asr #0xc
	bl FUN_02054350
_0214B148:
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x800
	strh r0, [r4, #0xa]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B158: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214b088

	arm_func_start FUN_ov131_0214b15c
FUN_ov131_0214b15c: ; 0x0214B15C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x38
	ldr r6, [sp, #0x5c]
	cmp r1, #0
	mov r7, r3
	addeq sp, sp, #0x38
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	addeq sp, sp, #0x38
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0x38
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0214B310 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_020552cc
	movs r5, r0
	beq _0214B1B8
	mov r1, #1
	bl FUN_02054424
_0214B1B8:
	ldr r0, [r5, #0x84]
	ldr r2, [sp, #0x50]
	str r0, [sp, #0x2c]
	ldr r0, [r5, #0x88]
	ldr r1, [sp, #0x54]
	str r0, [sp, #0x30]
	ldr r3, [r5, #0x8c]
	ldr r0, [sp, #0x58]
	str r3, [sp, #0x34]
	str r2, [sp, #0x20]
	str r1, [sp, #0x24]
	str r0, [sp, #0x28]
	cmp r7, #0
	beq _0214B200
	add r1, sp, #0x20
	add r0, sp, #0x2c
	mov r2, r1
	bl VEC_Add
_0214B200:
	cmp r6, #0
	bne _0214B28C
	ldr r1, [sp, #0x60]
	cmp r1, #0
	bne _0214B258
	ldr r1, [sp, #0x24]
	ldrb r0, [sp, #0x64]
	str r1, [sp]
	ldr r2, [sp, #0x28]
	mov r1, #1
	str r2, [sp, #4]
	str r1, [sp, #8]
	str r1, [sp, #0xc]
	str r0, [sp, #0x10]
	ldr r0, _0214B310 ; =g2DAdventureLogic
	ldr r2, [r4, #4]
	ldr r1, [r0]
	ldr r3, [sp, #0x20]
	add r0, sp, #0x14
	bl FUN_020555e8
	add sp, sp, #0x38
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B258:
	ldr r3, _0214B310 ; =g2DAdventureLogic
	add r0, sp, #0x20
	str r1, [sp, #4]
	sub r5, sp, #8
	ldmia r0, {r0, r1, r2}
	stmia r5, {r0, r1, r2}
	ldr r0, [r3]
	ldr r1, [r4, #4]
	ldmia r5, {r2, r3}
	bl FUN_02055cb0
	mov r0, #0
	strh r0, [r4, #0xc]
	b _0214B2E8
_0214B28C:
	add r0, sp, #0x20
	add r1, sp, #0x2c
	mov r2, r0
	bl VEC_Subtract
	ldr r0, [sp, #0x20]
	mov r1, r6, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x20]
	ldr r0, [sp, #0x24]
	mov r1, r6, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x24]
	ldr r0, [sp, #0x28]
	mov r1, r6, lsl #0xc
	bl FX_Div
	ldr r1, [sp, #0x20]
	str r0, [sp, #0x28]
	str r1, [r4, #0x10]
	ldr r0, [sp, #0x24]
	str r0, [r4, #0x14]
	ldr r0, [sp, #0x28]
	str r0, [r4, #0x18]
	strh r6, [r4, #0xc]
_0214B2E8:
	ldrh r1, [r4, #0xa]
	ldr r0, _0214B310 ; =g2DAdventureLogic
	mov r2, #0x18
	orr r1, r1, #0x100
	strh r1, [r4, #0xa]
	ldr r0, [r0]
	ldr r1, [r4, #4]
	bl FUN_02055bb0
	add sp, sp, #0x38
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B310: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214b15c

	arm_func_start FUN_ov131_0214b314
FUN_ov131_0214b314: ; 0x0214B314
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x38
	ldr r6, [sp, #0x5c]
	cmp r1, #0
	mov r7, r3
	addeq sp, sp, #0x38
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	bl FUN_ov131_0214aabc
	movs r5, r0
	addeq sp, sp, #0x38
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrh r0, [r5, #0xa]
	tst r0, #1
	addeq sp, sp, #0x38
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0214B4B4 ; =g2DAdventureLogic
	ldr r1, [r5, #4]
	ldr r0, [r0]
	bl FUN_020552cc
	movs r4, r0
	addeq sp, sp, #0x38
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r1, #1
	bl FUN_02054424
	ldr r0, [r4, #0x84]
	ldr r2, [sp, #0x50]
	str r0, [sp, #0x2c]
	ldr r0, [r4, #0x88]
	ldr r1, [sp, #0x54]
	str r0, [sp, #0x30]
	ldr r3, [r4, #0x8c]
	ldr r0, [sp, #0x58]
	str r3, [sp, #0x34]
	str r2, [sp, #0x20]
	str r1, [sp, #0x24]
	str r0, [sp, #0x28]
	cmp r7, #0
	beq _0214B3BC
	add r1, sp, #0x20
	add r0, sp, #0x2c
	mov r2, r1
	bl VEC_Add
_0214B3BC:
	cmp r6, #0
	bne _0214B444
	ldr r1, [sp, #0x60]
	cmp r1, #0
	bne _0214B410
	ldr r0, [sp, #0x24]
	mov r1, #1
	str r0, [sp]
	ldr r2, [sp, #0x28]
	ldr r0, _0214B4B4 ; =g2DAdventureLogic
	str r2, [sp, #4]
	str r1, [sp, #8]
	str r1, [sp, #0xc]
	str r1, [sp, #0x10]
	ldr r1, [r0]
	ldr r2, [r5, #4]
	ldr r3, [sp, #0x20]
	add r0, sp, #0x14
	bl FUN_020555e8
	add sp, sp, #0x38
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B410:
	ldr r3, _0214B4B4 ; =g2DAdventureLogic
	add r0, sp, #0x20
	str r1, [sp, #4]
	sub r4, sp, #8
	ldmia r0, {r0, r1, r2}
	stmia r4, {r0, r1, r2}
	ldr r0, [r3]
	ldr r1, [r5, #4]
	ldmia r4, {r2, r3}
	bl FUN_02055cb0
	mov r0, #0
	strh r0, [r5, #0xc]
	b _0214B4A0
_0214B444:
	add r0, sp, #0x20
	add r1, sp, #0x2c
	mov r2, r0
	bl VEC_Subtract
	ldr r0, [sp, #0x20]
	mov r1, r6, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x20]
	ldr r0, [sp, #0x24]
	mov r1, r6, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x24]
	ldr r0, [sp, #0x28]
	mov r1, r6, lsl #0xc
	bl FX_Div
	ldr r1, [sp, #0x20]
	str r0, [sp, #0x28]
	str r1, [r5, #0x10]
	ldr r0, [sp, #0x24]
	str r0, [r5, #0x14]
	ldr r0, [sp, #0x28]
	str r0, [r5, #0x18]
	strh r6, [r5, #0xc]
_0214B4A0:
	ldrh r0, [r5, #0xa]
	orr r0, r0, #0x100
	strh r0, [r5, #0xa]
	add sp, sp, #0x38
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B4B4: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214b314

	arm_func_start FUN_ov131_0214b4b8
FUN_ov131_0214b4b8: ; 0x0214B4B8
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #0x14
	cmp r1, #0
	mov r5, r3
	addeq sp, sp, #0x14
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	addeq sp, sp, #0x14
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0x14
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	cmp r5, #0
	beq _0214B550
	ldr r0, _0214B590 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_020552cc
	ldr r6, [r0, #0x84]
	ldr r12, [r0, #0x8c]
	ldr r5, [sp, #0x28]
	ldr r3, [sp, #0x2c]
	ldr r2, [sp, #0x30]
	ldr r1, [sp, #0x34]
	ldr lr, [r0, #0x88]
	add r5, r5, r6
	add r3, r3, r12
	add r2, r2, r6
	add r0, r1, r12
	str r6, [sp, #8]
	str lr, [sp, #0xc]
	str r12, [sp, #0x10]
	str r5, [sp, #0x28]
	str r3, [sp, #0x2c]
	str r2, [sp, #0x30]
	str r0, [sp, #0x34]
_0214B550:
	ldr r5, _0214B590 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r5]
	mov r2, #1
	bl FUN_020557d8
	ldr r1, [sp, #0x30]
	ldr r0, [sp, #0x34]
	str r1, [sp]
	str r0, [sp, #4]
	ldr r0, [r5]
	ldr r1, [r4, #4]
	ldr r2, [sp, #0x28]
	ldr r3, [sp, #0x2c]
	bl FUN_0205581c
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0214B590: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214b4b8

	arm_func_start FUN_ov131_0214b594
FUN_ov131_0214b594: ; 0x0214B594
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #0x2c
	cmp r1, #0
	addeq sp, sp, #0x2c
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	addeq sp, sp, #0x2c
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0x2c
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldr r5, _0214B658 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r5]
	bl FUN_020552cc
	mov r6, r0
	ldr r0, [r5]
	ldr r1, [r4, #4]
	mov r2, #0x10
	bl FUN_02055bb0
	cmp r6, #0
	beq _0214B63C
	add r0, r6, #0x6c
	add r3, sp, #0x20
	ldmia r0, {r0, r1, r2}
	stmia r3, {r0, r1, r2}
	ldr r0, [sp, #0x24]
	mov r1, #0
	str r0, [sp]
	ldr r2, [sp, #0x28]
	mov r0, #1
	str r2, [sp, #4]
	str r1, [sp, #8]
	str r0, [sp, #0xc]
	str r0, [sp, #0x10]
	ldr r1, [r5]
	ldr r2, [r4, #4]
	ldr r3, [sp, #0x20]
	add r0, sp, #0x14
	bl FUN_020555e8
_0214B63C:
	mov r0, #0
	strh r0, [r4, #0xc]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x100
	strh r0, [r4, #0xa]
	add sp, sp, #0x2c
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0214B658: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214b594

	arm_func_start FUN_ov131_0214b65c
FUN_ov131_0214b65c: ; 0x0214B65C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r6, [sp, #0x18]
	ldr r5, [sp, #0x1c]
	mov r7, r3
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0214B750 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_020552cc
	cmp r6, #0
	bne _0214B6C4
	str r7, [r4, #0x30]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r1, #0
	ldr r2, [r4, #0x30]
	mov r3, r1
	bl FUN_02054340
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B6C4:
	cmp r5, #0
	ldreq r3, _0214B754 ; =0x00005E14
	beq _0214B6F0
	mov r0, #0x6000
	umull r3, r2, r5, r0
	mov r1, r5, asr #0x1f
	adds r3, r3, #0x800
	mla r2, r1, r0, r2
	adc r0, r2, #0
	mov r3, r3, lsr #0xc
	orr r3, r3, r0, lsl #20
_0214B6F0:
	ldr r2, _0214B758 ; =0x88888889
	mov r0, r3, lsr #0x1f
	smull r1, r5, r2, r3
	add r5, r3, r5
	add r1, r6, r6, lsr #31
	add r5, r0, r5, asr #5
	mov r0, r7
	mov r1, r1, asr #1
	bl _s32_div_f
	add r1, r6, r6, lsr #31
	mov r1, r1, asr #1
	sub r1, r1, #1
	mul r1, r5, r1
	add r1, r1, r1, lsr #31
	add r0, r0, r1, asr #1
	str r0, [r4, #0x2c]
	mov r0, #0
	str r0, [r4, #0x30]
	str r5, [r4, #0x28]
	strh r6, [r4, #0x34]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x400
	strh r0, [r4, #0xa]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214B750: .word g2DAdventureLogic
_0214B754: .word 0x00005E14
_0214B758: .word 0x88888889
	arm_func_end FUN_ov131_0214b65c

	arm_func_start FUN_ov131_0214b75c
FUN_ov131_0214b75c: ; 0x0214B75C
	stmfd sp!, {r4, r5, r6, lr}
	ldr r5, [sp, #0x10]
	mov r6, r3
	cmp r1, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldr r0, _0214B858 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_020552cc
	ldrh r1, [r0, #0x6a]
	mov r0, #0x1680000
	umull r3, r2, r1, r0
	mov r1, r1, asr #0x1f
	mla r2, r1, r0, r2
	adds r3, r3, #0x80000
	adc r0, r2, #0
	mov r2, r3, lsr #0x14
	ldr r1, [sp, #0x14]
	orr r2, r2, r0, lsl #12
	cmp r6, #0
	addne r5, r5, r2
	cmp r1, #0
	bne _0214B80C
	ldr r0, _0214B85C ; =0x0B60B60B
	mov r1, #0xb6
	umull r6, r3, r5, r0
	mla r3, r5, r1, r3
	mov r2, r5, asr #0x1f
	mla r3, r2, r0, r3
	adds r0, r6, #0
	adc r0, r3, #0x800
	mov r2, r0, lsl #4
	ldr r1, _0214B858 ; =g2DAdventureLogic
	mov r2, r2, lsr #0x10
	ldr r0, [r1]
	ldr r1, [r4, #4]
	bl FUN_02055558
	ldmfd sp!, {r4, r5, r6, pc}
_0214B80C:
	sub r0, r5, r2
	bl _s32_div_f
	ldr r1, _0214B85C ; =0x0B60B60B
	mov r2, #0xb6
	umull r5, r3, r0, r1
	mla r3, r0, r2, r3
	mov r0, r0, asr #0x1f
	mla r3, r0, r1, r3
	adds r0, r5, #0
	adc r0, r3, #0x800
	mov r0, r0, lsl #4
	mov r1, r0, lsr #0x10
	ldr r0, [sp, #0x14]
	str r1, [r4, #0x20]
	strh r0, [r4, #0xe]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x200
	strh r0, [r4, #0xa]
	ldmfd sp!, {r4, r5, r6, pc}
_0214B858: .word g2DAdventureLogic
_0214B85C: .word 0x0B60B60B
	arm_func_end FUN_ov131_0214b75c

	arm_func_start FUN_ov131_0214b860
FUN_ov131_0214b860: ; 0x0214B860
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x1c
	cmp r1, #0
	mov r4, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	bl FUN_ov131_0214aabc
	movs r5, r0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldrh r0, [r5, #0xa]
	tst r0, #1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r7, _0214B9C8 ; =g2DAdventureLogic
	ldr r1, [r5, #4]
	ldr r0, [r7]
	bl FUN_020552cc
	ldr r1, [r0, #0x84]
	ldr r3, [sp, #0x30]
	str r1, [sp, #0x10]
	ldr r12, [r0, #0x88]
	add r1, sp, #4
	str r12, [sp, #0x14]
	ldr r6, [r0, #0x8c]
	add r0, sp, #0x10
	add r2, sp, #0
	str r6, [sp, #0x18]
	str r4, [sp, #4]
	str r12, [sp, #8]
	str r3, [sp, #0xc]
	bl FUN_02053554
	ldr r0, [sp, #0x34]
	cmp r0, #0
	bne _0214B904
	ldrh r2, [sp]
	ldr r0, [r7]
	ldr r1, [r5, #4]
	bl FUN_02055558
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0214B904:
	ldrh r1, [sp]
	mov r6, #0x1680000
	ldr r0, [r7]
	umull r3, r2, r1, r6
	mov r1, r1, asr #0x1f
	mla r2, r1, r6, r2
	adds r3, r3, #0x80000
	ldr r1, [r5, #4]
	adc r2, r2, #0
	mov r4, r3, lsr #0x14
	orr r4, r4, r2, lsl #12
	bl FUN_020552cc
	ldrh r3, [r0, #0x6a]
	umull r2, r1, r3, r6
	mov r0, r3, asr #0x1f
	mla r1, r0, r6, r1
	adds r2, r2, #0x80000
	adc r0, r1, #0
	mov r1, r2, lsr #0x14
	orr r1, r1, r0, lsl #12
	sub r0, r4, r1
	mov r1, #0xb4000
	cmp r0, #0xb4000
	rsbgt r0, r0, #0x168
	rsb r1, r1, #0
	cmp r0, r1
	ldr r1, [sp, #0x34]
	addlt r0, r0, #0x168
	strh r3, [sp]
	bl _s32_div_f
	ldr r1, _0214B9CC ; =0x0B60B60B
	mov r2, #0xb6
	umull r4, r3, r0, r1
	mla r3, r0, r2, r3
	mov r0, r0, asr #0x1f
	mla r3, r0, r1, r3
	adds r0, r4, #0
	adc r0, r3, #0x800
	mov r0, r0, asr #0xc
	strh r0, [sp]
	ldrh r1, [sp]
	ldr r0, [sp, #0x34]
	str r1, [r5, #0x20]
	strh r0, [r5, #0xe]
	ldrh r0, [r5, #0xa]
	orr r0, r0, #0x200
	strh r0, [r5, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0214B9C8: .word g2DAdventureLogic
_0214B9CC: .word 0x0B60B60B
	arm_func_end FUN_ov131_0214b860

	arm_func_start FUN_ov131_0214b9d0
FUN_ov131_0214b9d0: ; 0x0214B9D0
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x1c
	cmp r3, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r2, [sp, #0x30]
	mov r1, r3
	bl FUN_ov131_0214aabc
	cmp r0, #0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldrh r1, [r0, #0xa]
	tst r1, #1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r7, _0214BB94 ; =g2DAdventureLogic
	ldr r1, [r0, #4]
	ldr r0, [r7]
	bl FUN_020552cc
	ldr r1, [r0, #0x84]
	cmp r5, #0
	str r1, [sp, #4]
	ldr r1, [r0, #0x88]
	str r1, [sp, #8]
	ldr r0, [r0, #0x8c]
	str r0, [sp, #0xc]
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	mov r0, r6
	mov r1, r5
	mov r2, r4
	bl FUN_ov131_0214aabc
	movs r5, r0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldrh r0, [r5, #0xa]
	tst r0, #1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r0, [r7]
	ldr r1, [r5, #4]
	bl FUN_020552cc
	ldr r2, [r0, #0x84]
	add r1, sp, #4
	str r2, [sp, #0x10]
	ldr r3, [r0, #0x88]
	add r2, sp, #0
	str r3, [sp, #0x14]
	ldr r3, [r0, #0x8c]
	add r0, sp, #0x10
	str r3, [sp, #0x18]
	bl FUN_02053554
	ldr r0, [sp, #0x34]
	cmp r0, #0
	bne _0214BAD0
	ldrh r2, [sp]
	ldr r0, [r7]
	ldr r1, [r5, #4]
	bl FUN_02055558
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0214BAD0:
	ldrh r1, [sp]
	mov r6, #0x1680000
	ldr r0, [r7]
	umull r3, r2, r1, r6
	mov r1, r1, asr #0x1f
	mla r2, r1, r6, r2
	adds r3, r3, #0x80000
	ldr r1, [r5, #4]
	adc r2, r2, #0
	mov r4, r3, lsr #0x14
	orr r4, r4, r2, lsl #12
	bl FUN_020552cc
	ldrh r3, [r0, #0x6a]
	umull r2, r1, r3, r6
	mov r0, r3, asr #0x1f
	mla r1, r0, r6, r1
	adds r2, r2, #0x80000
	adc r0, r1, #0
	mov r1, r2, lsr #0x14
	orr r1, r1, r0, lsl #12
	sub r0, r4, r1
	mov r1, #0xb4000
	cmp r0, #0xb4000
	rsbgt r0, r0, #0x168
	rsb r1, r1, #0
	cmp r0, r1
	ldr r1, [sp, #0x34]
	addlt r0, r0, #0x168
	strh r3, [sp]
	bl _s32_div_f
	ldr r1, _0214BB98 ; =0x0B60B60B
	mov r2, #0xb6
	umull r4, r3, r0, r1
	mla r3, r0, r2, r3
	mov r0, r0, asr #0x1f
	mla r3, r0, r1, r3
	adds r0, r4, #0
	adc r0, r3, #0x800
	mov r0, r0, asr #0xc
	strh r0, [sp]
	ldrh r1, [sp]
	ldr r0, [sp, #0x34]
	str r1, [r5, #0x20]
	strh r0, [r5, #0xe]
	ldrh r0, [r5, #0xa]
	orr r0, r0, #0x200
	strh r0, [r5, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0214BB94: .word g2DAdventureLogic
_0214BB98: .word 0x0B60B60B
	arm_func_end FUN_ov131_0214b9d0

	arm_func_start FUN_ov131_0214bb9c
FUN_ov131_0214bb9c: ; 0x0214BB9C
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #4
	movs r6, r1
	mov r5, r3
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldr r0, _0214BC14 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_020552cc
	str r5, [sp]
	ldr r1, _0214BC18 ; =g2DGChar
	ldrh r2, [r0, #0xa8]
	ldr r0, [r1]
	mov r1, r6
	mov r3, #0
	bl FUN_02056ed4
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x10
	strh r0, [r4, #0xa]
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0214BC14: .word g2DAdventureLogic
_0214BC18: .word g2DGChar
	arm_func_end FUN_ov131_0214bb9c

	arm_func_start FUN_ov131_0214bc1c
FUN_ov131_0214bc1c: ; 0x0214BC1C
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r3
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	bl FUN_ov131_0214aabc
	movs r4, r0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, [sp, #0x10]
	cmp r0, #0
	beq _0214BC78
	ldr r0, _0214BCA0 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, r5
	mov r3, #3
	bl FUN_02055528
	ldrh r0, [r4, #0xa]
	orr r0, r0, #4
	strh r0, [r4, #0xa]
	b _0214BC90
_0214BC78:
	ldr r0, _0214BCA0 ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, r5
	mov r3, #4
	bl FUN_02055528
_0214BC90:
	ldrh r0, [r4, #0xa]
	orr r0, r0, #8
	strh r0, [r4, #0xa]
	ldmfd sp!, {r3, r4, r5, pc}
_0214BCA0: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214bc1c

	arm_func_start FUN_ov131_0214bca4
FUN_ov131_0214bca4: ; 0x0214BCA4
	stmfd sp!, {r3, lr}
	cmp r1, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, pc}
	bl FUN_ov131_0214aabc
	cmp r0, #0
	beq _0214BCCC
	ldrh r0, [r0, #0xa]
	tst r0, #1
	ldmnefd sp!, {r3, pc}
_0214BCCC:
	mov r0, #0
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov131_0214bca4

	arm_func_start FUN_ov131_0214bcd4
FUN_ov131_0214bcd4: ; 0x0214BCD4
	stmfd sp!, {r3, r4, r5, lr}
	mov r2, #0
	movs r5, r1
	mov r4, r2
	moveq r0, r2
	ldmeqfd sp!, {r3, r4, r5, pc}
	add r0, r0, #0x660
	add r1, r0, #0x1000
	b _0214BD24
_0214BCF8:
	ldr r0, [r1]
	cmp r0, r5
	bne _0214BD1C
	ldrh r0, [r1, #0xa]
	tst r0, #1
	moveq r0, r4
	ldmeqfd sp!, {r3, r4, r5, pc}
	mov r4, r0
	b _0214BD2C
_0214BD1C:
	add r1, r1, #0x48
	add r2, r2, #1
_0214BD24:
	cmp r2, #0x20
	blt _0214BCF8
_0214BD2C:
	cmp r2, #0x20
	bne _0214BD78
	ldr r0, _0214BD80 ; =g2DAdventureLogic
	mov r1, #1
	ldr r0, [r0]
	bl FUN_02055388
	mov r2, #0
	b _0214BD64
_0214BD4C:
	ldrh r1, [r0, #0x20]
	cmp r1, r5
	ldreqh r4, [r0, #0xa4]
	beq _0214BD6C
	add r0, r0, #0xd4
	add r2, r2, #1
_0214BD64:
	cmp r2, #0x18
	blt _0214BD4C
_0214BD6C:
	cmp r2, #0x18
	moveq r0, r4
	ldmeqfd sp!, {r3, r4, r5, pc}
_0214BD78:
	mov r0, r4
	ldmfd sp!, {r3, r4, r5, pc}
_0214BD80: .word g2DAdventureLogic
	arm_func_end FUN_ov131_0214bcd4

	arm_func_start FUN_ov131_0214bd84
FUN_ov131_0214bd84: ; 0x0214BD84
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r4, #0
	add r0, r0, #0x660
	mov r6, #0x48
	add r8, r0, #0x1000
	mov r7, r4
	mov r5, r6
_0214BDA0:
	mul r3, r4, r5
	ldr r0, [r8, r3]
	cmp r0, #0
	beq _0214BDC0
	mov r1, r7
	mov r2, r6
	add r0, r8, r3
	bl MI_CpuFill8
_0214BDC0:
	add r4, r4, #1
	cmp r4, #0x20
	blt _0214BDA0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov131_0214bd84

	arm_func_start FUN_ov131_0214bdd0
FUN_ov131_0214bdd0: ; 0x0214BDD0
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x44
	mov r11, r0
	add r0, r11, #0x1000
	ldr r6, [r0, #0x3e0]
	ldr r9, _0214C188 ; =g2DAdventureLogic
	mov r7, #0
	b _0214C178
_0214BDF0:
	mov r0, #0x48
	mul r1, r7, r0
	add r0, r11, #0x660
	add r2, r0, #0x1000
	ldr r0, [r2, r1]
	add r4, r2, r1
	cmp r0, #0
	beq _0214C174
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_020552cc
	ldrh r1, [r4, #0xa]
	mov r5, r0
	tst r1, #0x10
	beq _0214BE4C
	ldr r0, _0214C18C ; =g2DGChar
	ldr r0, [r0]
	bl FUN_020571ac
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _0214C190 ; =0x0000FFEF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
_0214BE4C:
	ldrh r0, [r4, #0xa]
	tst r0, #8
	beq _0214BE90
	tst r0, #4
	bne _0214BE90
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_02055324
	ldr r2, _0214C18C ; =g2DGChar
	mov r1, r0
	ldr r0, [r2]
	bl FUN_020577a4
	cmp r0, #0
	ldrneh r1, [r4, #0xa]
	ldrne r0, _0214C194 ; =0x0000FFF7
	andne r0, r1, r0
	strneh r0, [r4, #0xa]
_0214BE90:
	ldrh r0, [r4, #0xa]
	tst r0, #0x100
	beq _0214BFC8
	ldrh r0, [r4, #0xc]
	cmp r0, #0
	bne _0214BEE0
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_02055b6c
	cmp r0, #0
	bne _0214BFC8
	ldrh r1, [r4, #0xa]
	ldr r0, _0214C198 ; =0x0000FEFF
	mov r2, #0x18
	and r0, r1, r0
	strh r0, [r4, #0xa]
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_02055b8c
	b _0214BFC8
_0214BEE0:
	ldr r0, [r5, #0x84]
	mov r10, #0
	str r0, [sp, #0x38]
	ldr r0, [r5, #0x88]
	add r8, sp, #0x38
	str r0, [sp, #0x3c]
	ldr r0, [r5, #0x8c]
	str r0, [sp, #0x40]
	b _0214BF30
_0214BF04:
	mov r0, r8
	mov r2, r8
	add r1, r4, #0x10
	bl VEC_Add
	ldrh r0, [r4, #0xc]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r4, #0xc]
	beq _0214BF38
	add r10, r10, #1
_0214BF30:
	cmp r10, r6
	blo _0214BF04
_0214BF38:
	ldrh r0, [r4, #0xc]
	ldr r8, _0214C188 ; =g2DAdventureLogic
	mov r10, #0
	cmp r0, #0
	bne _0214BF9C
	ldrh r1, [r4, #0xa]
	ldr r0, _0214C198 ; =0x0000FEFF
	mov r2, #0x18
	and r0, r1, r0
	strh r0, [r4, #0xa]
	ldr r0, [r8]
	ldr r1, [r4, #4]
	bl FUN_02055b8c
	ldr r0, [sp, #0x3c]
	mov r1, #1
	str r0, [sp]
	ldr r2, [sp, #0x40]
	add r0, sp, #0x20
	stmib sp, {r2, r10}
	str r1, [sp, #0xc]
	str r10, [sp, #0x10]
	ldr r1, [r8]
	ldr r2, [r4, #4]
	ldr r3, [sp, #0x38]
	b _0214BFC4
_0214BF9C:
	ldr r0, [sp, #0x3c]
	str r0, [sp]
	ldr r0, [sp, #0x40]
	stmib sp, {r0, r10}
	str r10, [sp, #0xc]
	str r10, [sp, #0x10]
	ldr r1, [r8]
	ldr r2, [r4, #4]
	ldr r3, [sp, #0x38]
	add r0, sp, #0x14
_0214BFC4:
	bl FUN_020555e8
_0214BFC8:
	ldrh r0, [r4, #0xa]
	tst r0, #0x200
	beq _0214C048
	ldrh r0, [r5, #0x6a]
	mov r10, #0
	str r0, [sp, #0x30]
	b _0214C010
_0214BFE4:
	ldrh r0, [r4, #0xe]
	ldr r2, [sp, #0x30]
	ldr r1, [r4, #0x20]
	sub r0, r0, #1
	add r1, r2, r1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	str r1, [sp, #0x30]
	strh r0, [r4, #0xe]
	beq _0214C018
	add r10, r10, #1
_0214C010:
	cmp r10, r6
	blo _0214BFE4
_0214C018:
	ldr r0, [sp, #0x30]
	ldr r1, [r4, #4]
	mov r2, r0, lsl #0x10
	ldr r0, [r9]
	mov r2, r2, lsr #0x10
	bl FUN_02055558
	ldrh r0, [r4, #0xe]
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _0214C19C ; =0x0000FDFF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
_0214C048:
	ldrh r0, [r4, #0xa]
	tst r0, #0x400
	beq _0214C0D0
	mov r10, #0
	b _0214C088
_0214C05C:
	ldr r1, [r4, #0x30]
	ldr r0, [r4, #0x2c]
	add r2, r1, r0
	str r2, [r4, #0x30]
	ldr r1, [r4, #0x2c]
	ldr r0, [r4, #0x28]
	cmp r2, #0
	sub r0, r1, r0
	str r0, [r4, #0x2c]
	ble _0214C090
	add r10, r10, #1
_0214C088:
	cmp r10, r6
	blo _0214C05C
_0214C090:
	ldr r0, [r4, #0x30]
	cmp r0, #0
	bgt _0214C0B4
	ldrh r1, [r4, #0xa]
	ldr r0, _0214C1A0 ; =0x0000FBFF
	and r0, r1, r0
	strh r0, [r4, #0xa]
	mov r0, #0
	str r0, [r4, #0x30]
_0214C0B4:
	cmp r5, #0
	beq _0214C0D0
	mov r1, #0
	ldr r2, [r4, #0x30]
	mov r0, r5
	mov r3, r1
	bl FUN_02054340
_0214C0D0:
	ldrh r0, [r4, #0xa]
	tst r0, #0x800
	beq _0214C174
	mov r10, #0
	b _0214C110
_0214C0E4:
	ldr r1, [r4, #0x38]
	ldr r0, [r4, #0x3c]
	add r0, r1, r0
	str r0, [r4, #0x38]
	ldrh r0, [r4, #0x40]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r4, #0x40]
	beq _0214C118
	add r10, r10, #1
_0214C110:
	cmp r10, r6
	blo _0214C0E4
_0214C118:
	ldrh r0, [r4, #0x40]
	cmp r0, #0
	bne _0214C15C
	ldrh r2, [r4, #0xa]
	ldr r0, _0214C1A4 ; =0x0000F7FF
	mov r1, #0x1f000
	and r0, r2, r0
	strh r0, [r4, #0xa]
	str r1, [r4, #0x38]
	ldr r0, [r4, #0x3c]
	cmp r0, #0
	bge _0214C15C
	cmp r5, #0
	beq _0214C15C
	mov r0, r5
	mov r1, #0
	bl FUN_02054424
_0214C15C:
	cmp r5, #0
	beq _0214C174
	ldr r1, [r4, #0x38]
	mov r0, r5
	mov r1, r1, asr #0xc
	bl FUN_02054350
_0214C174:
	add r7, r7, #1
_0214C178:
	cmp r7, #0x20
	blt _0214BDF0
	add sp, sp, #0x44
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0214C188: .word g2DAdventureLogic
_0214C18C: .word g2DGChar
_0214C190: .word 0x0000FFEF
_0214C194: .word 0x0000FFF7
_0214C198: .word 0x0000FEFF
_0214C19C: .word 0x0000FDFF
_0214C1A0: .word 0x0000FBFF
_0214C1A4: .word 0x0000F7FF
	arm_func_end FUN_ov131_0214bdd0

	arm_func_start FUN_ov131_0214c1a8
FUN_ov131_0214c1a8: ; 0x0214C1A8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x20
	mov r10, r0
	add r0, r10, #0x1000
	ldr r0, [r0, #0x348]
	cmp r0, #0
	bne _0214C3C4
	ldr r0, _0214C478 ; =0x0209A200
	ldr r4, _0214C47C ; =g3DPlaneCtrl
	ldr r2, [r0]
	ldr r0, [r4]
	mov r5, #0
	str r5, [sp]
	str r5, [sp, #4]
	ldr r3, _0214C480 ; =0x0214CD2C
	mov r1, #5
	str r5, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	mov r1, r0
	add r0, r10, #0x1000
	str r1, [r0, #0x350]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r5
	bl _ZN10C3DSprFile10loadToVramEihi
	ldr r3, _0214C484 ; =gAllocator
	str r5, [sp, #0x1c]
	ldr r0, [r3]
	ldr r1, _0214C488 ; =0x0214CD3C
	cmp r0, #0
	beq _0214C244
	str r5, [sp]
	str r5, [sp, #4]
	str r5, [sp, #8]
	mov r0, #1
	str r0, [sp, #0xc]
	ldr r0, [r3]
	add r2, sp, #0x1c
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_0214C244:
	ldr r1, [sp, #0x1c]
	ldr r0, _0214C48C ; =0x0214CD58
	add r2, sp, #0x18
	add r3, sp, #0x14
	bl _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
	ldr r4, _0214C47C ; =g3DPlaneCtrl
	mov r9, #0
	ldr r6, [sp, #0x14]
	ldr r1, [sp, #0x18]
	ldr r0, [r4]
	mov r5, #1
	str r9, [sp]
	stmib sp, {r5, r9}
	str r1, [sp, #0xc]
	ldr r2, _0214C490 ; =0x0214CD68
	mov r3, r9
	mov r1, #5
	str r6, [sp, #0x10]
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	mov r1, r0
	add r0, r10, #0x1000
	str r1, [r0, #0x354]
	ldr r0, [r4]
	mov r2, r9
	mov r3, r9
	bl _ZN10C3DSprFile10loadToVramEihi
	ldr r0, _0214C484 ; =gAllocator
	ldr r1, [sp, #0x1c]
	bl _ZN10CAllocator10deallocateEPv
	ldr r0, [r4]
	mov r1, #7
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6createEib
	mov r1, r0
	add r0, r10, #0x1000
	ldr r2, [r0, #0x354]
	str r1, [r0, #0x35c]
	ldr r0, [r4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	add r2, r10, #0x1000
	ldr r3, [r2, #0x350]
	ldr r1, [r2, #0x35c]
	ldr r0, [r4]
	mov r2, r5
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, r9
	mov r3, r9
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, #0x32
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	add r1, r10, #0x1000
	mov r6, #2
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, r6
	mov r3, r5
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, r6
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, #8
	mov r3, #0x50
	bl _ZN12C3DPlaneCtrl6setPosEiss
	add r6, r10, #0x1000
	mov r5, #0x16
	b _0214C3AC
_0214C384:
	mov r0, r9, lsl #3
	str r5, [sp]
	rsb r0, r0, #0x30
	mov r3, r0, lsl #0x10
	ldr r0, [r4]
	ldr r1, [r6, #0x35c]
	add r2, r9, #2
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r9, r9, #1
_0214C3AC:
	cmp r9, #6
	blt _0214C384
	add r0, r10, #0x1000
	ldr r1, [r0, #0x348]
	add r1, r1, #1
	str r1, [r0, #0x348]
_0214C3C4:
	ldr r0, _0214C494 ; =gLogicThink
	bl _ZN11CLogicThink8getMoneyEv
	mov r9, #0
	mov r8, r0
	add r4, r10, #0x1000
	mov r7, r9
	ldr r6, _0214C47C ; =g3DPlaneCtrl
	ldr r5, _0214C498 ; =0x66666667
	mov r11, #0xa
	b _0214C444
_0214C3EC:
	mov r0, r8, lsr #0x1f
	smull r1, r3, r5, r8
	str r7, [sp]
	add r3, r0, r3, asr #2
	smull r2, r0, r11, r3
	ldr r0, [r6]
	ldr r1, [r4, #0x35c]
	sub r3, r8, r2
	add r2, r9, #2
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	cmp r8, #0
	bne _0214C430
	ldr r0, [r6]
	ldr r1, [r4, #0x35c]
	mov r3, #2
	add r2, r9, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_0214C430:
	mov r1, r8
	smull r0, r8, r5, r1
	mov r0, r1, lsr #0x1f
	add r8, r0, r8, asr #2
	add r9, r9, #1
_0214C444:
	cmp r9, #6
	blt _0214C3EC
	mov r1, #1
	ldr r0, _0214C47C ; =g3DPlaneCtrl
	str r1, [sp]
	add r1, r10, #0x1000
	mov r2, #2
	ldr r0, [r0]
	ldr r1, [r1, #0x35c]
	mov r3, r2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add sp, sp, #0x20
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0214C478: .word gSceneArchives
_0214C47C: .word g3DPlaneCtrl
_0214C480: .word ov131_0214CD2C
_0214C484: .word gAllocator
_0214C488: .word ov131_0214CD3C
_0214C48C: .word ov131_0214CD58
_0214C490: .word ov131_0214CD68
_0214C494: .word gLogicThink
_0214C498: .word 0x66666667
	arm_func_end FUN_ov131_0214c1a8

	arm_func_start FUN_ov131_0214c49c
FUN_ov131_0214c49c: ; 0x0214C49C
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	add r0, r5, #0x1000
	ldr r1, [r0, #0x348]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _0214C510 ; =g3DPlaneCtrl
	ldr r1, [r0, #0x35c]
	ldr r0, [r4]
	mov r2, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r5, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x350]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x354]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x348
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x1c
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_0214C510: .word g3DPlaneCtrl
	arm_func_end FUN_ov131_0214c49c

	.rodata
	.global ov131_0214C514
ov131_0214C514:
	.byte 0x01, 0x01, 0x0A, 0x02, 0x0B, 0x14, 0x03, 0x15, 0x1E, 0x04, 0x1F, 0x28
	.byte 0x05, 0x29, 0x32, 0x06, 0x33, 0x3C, 0x07, 0x3D, 0x46, 0x08, 0x47, 0x50, 0x09, 0x51, 0x5A, 0x0A
	.byte 0x5B, 0x64, 0x65, 0x01, 0x0A, 0x66, 0x0B, 0x14, 0x67, 0x15, 0x1E, 0x68, 0x1F, 0x28, 0x69, 0x29
	.byte 0x32, 0x6A, 0x33, 0x3C, 0x6B, 0x3D, 0x46, 0x6C, 0x47, 0x50, 0x6D, 0x51, 0x5A, 0x6E, 0x5B, 0x64

	.section .init, 4
	arm_func_start FUN_ov131_0214c550
FUN_ov131_0214c550: ; 0x0214C550
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C594 ; =0x0214C820
	str r0, [r4, #0x10]
	ldr r0, _0214C598 ; =0x00009CCD
	bl FX_Sqrt
	str r0, [r4, #0xc]
	ldr r0, _0214C59C ; =0x0000EA3C
	mov r1, #0x800
	stmib r4, {r0, r1}
	add r0, r5, #0x4e0000
	str r0, [r4]
	add r0, r1, #0x840000
	str r0, [r4, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C594: .word ov131_0214C820
_0214C598: .word 0x00009CCD
_0214C59C: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c550

	arm_func_start FUN_ov131_0214c5a0
FUN_ov131_0214c5a0: ; 0x0214C5A0
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C5E8 ; =0x0214C84C
	str r0, [r4, #0x14]
	ldr r0, _0214C5EC ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #0x10]
	ldr r0, _0214C5F0 ; =0x0000EA3C
	str r1, [r4, #0xc]
	str r0, [r4, #8]
	add r0, r5, #0x4e0000
	str r0, [r4, #4]
	add r0, r1, #0x840000
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C5E8: .word ov131_0214C84C
_0214C5EC: .word 0x00009CCD
_0214C5F0: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c5a0

	arm_func_start FUN_ov131_0214c5f4
FUN_ov131_0214c5f4: ; 0x0214C5F4
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C63C ; =0x0214C87C
	str r0, [r4]
	ldr r0, _0214C640 ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #0x14]
	ldr r0, _0214C644 ; =0x0000EA3C
	str r1, [r4, #0x10]
	str r0, [r4, #0xc]
	add r0, r5, #0x4e0000
	str r0, [r4, #8]
	add r0, r1, #0x840000
	str r0, [r4, #4]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C63C: .word ov131_0214C87C
_0214C640: .word 0x00009CCD
_0214C644: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c5f4

	arm_func_start FUN_ov131_0214c648
FUN_ov131_0214c648: ; 0x0214C648
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C68C ; =0x0214C954
	str r0, [r4, #0x10]
	ldr r0, _0214C690 ; =0x00009CCD
	bl FX_Sqrt
	str r0, [r4, #0xc]
	ldr r0, _0214C694 ; =0x0000EA3C
	mov r1, #0x800
	stmib r4, {r0, r1}
	add r0, r5, #0x4e0000
	str r0, [r4]
	add r0, r1, #0x840000
	str r0, [r4, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C68C: .word ov131_0214C954
_0214C690: .word 0x00009CCD
_0214C694: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c648

	arm_func_start FUN_ov131_0214c698
FUN_ov131_0214c698: ; 0x0214C698
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C6E0 ; =0x0214C96C
	str r0, [r4, #0x14]
	ldr r0, _0214C6E4 ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #0x10]
	ldr r0, _0214C6E8 ; =0x0000EA3C
	str r1, [r4, #0xc]
	str r0, [r4, #8]
	add r0, r5, #0x4e0000
	str r0, [r4, #4]
	add r0, r1, #0x840000
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C6E0: .word ov131_0214C96C
_0214C6E4: .word 0x00009CCD
_0214C6E8: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c698

	arm_func_start FUN_ov131_0214c6ec
FUN_ov131_0214c6ec: ; 0x0214C6EC
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C734 ; =0x0214CA24
	str r0, [r4, #0x14]
	ldr r0, _0214C738 ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #0x10]
	ldr r0, _0214C73C ; =0x0000EA3C
	str r1, [r4, #0xc]
	str r0, [r4, #8]
	add r0, r5, #0x4e0000
	str r0, [r4, #4]
	add r0, r1, #0x840000
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C734: .word ov131_0214CA24
_0214C738: .word 0x00009CCD
_0214C73C: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c6ec

	arm_func_start FUN_ov131_0214c740
FUN_ov131_0214c740: ; 0x0214C740
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C784 ; =0x0214CA78
	str r0, [r4, #0x10]
	ldr r0, _0214C788 ; =0x00009CCD
	bl FX_Sqrt
	str r0, [r4, #0xc]
	ldr r0, _0214C78C ; =0x0000EA3C
	mov r1, #0x800
	stmib r4, {r0, r1}
	add r0, r5, #0x4e0000
	str r0, [r4]
	add r0, r1, #0x840000
	str r0, [r4, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C784: .word ov131_0214CA78
_0214C788: .word 0x00009CCD
_0214C78C: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c740

	arm_func_start FUN_ov131_0214c790
FUN_ov131_0214c790: ; 0x0214C790
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0214C7D4 ; =0x0214CD14
	str r0, [r4, #0x10]
	ldr r0, _0214C7D8 ; =0x00009CCD
	bl FX_Sqrt
	str r0, [r4, #0xc]
	ldr r0, _0214C7DC ; =0x0000EA3C
	mov r1, #0x800
	stmib r4, {r0, r1}
	add r0, r5, #0x4e0000
	str r0, [r4]
	add r0, r1, #0x840000
	str r0, [r4, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_0214C7D4: .word ov131_0214CD14
_0214C7D8: .word 0x00009CCD
_0214C7DC: .word 0x0000EA3C
	arm_func_end FUN_ov131_0214c790

	.section .sinit, 4
ov131_0214C7E0:
	.word FUN_ov131_0214c550
	.word FUN_ov131_0214c5a0
	.word FUN_ov131_0214c5f4
	.word FUN_ov131_0214c648
	.word FUN_ov131_0214c698
	.word FUN_ov131_0214c6ec
	.word FUN_ov131_0214c740
	.word FUN_ov131_0214c790

	.data
	.global ov131_0214C820
ov131_0214C820:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C838
ov131_0214C838:
	.byte 0x49, 0x54, 0x45, 0x4D, 0x5F, 0x53, 0x45, 0x4C
	.byte 0x4C, 0x5F, 0x50, 0x45, 0x52, 0x43, 0x45, 0x4E, 0x54, 0x00, 0x00, 0x00
	.global ov131_0214C84C
ov131_0214C84C:
	.byte 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C864
ov131_0214C864:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x6C, 0x6F, 0x67
	.byte 0x69, 0x63, 0x2F, 0x73, 0x68, 0x6F, 0x70, 0x2E, 0x64, 0x61, 0x74, 0x00
	.global ov131_0214C87C
ov131_0214C87C:
	.byte 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C894
ov131_0214C894:
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C898
ov131_0214C898:
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C89C
ov131_0214C89C:
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C8A0
ov131_0214C8A0:
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C8A4
ov131_0214C8A4:
	.byte 0x4D, 0x65, 0x6D, 0x6F, 0x72, 0x79, 0x20, 0x61, 0x6C, 0x6C, 0x6F, 0x63
	.byte 0x61, 0x74, 0x69, 0x6F, 0x6E, 0x20, 0x66, 0x61, 0x69, 0x6C, 0x75, 0x72, 0x65, 0x00, 0x00, 0x00
	.global ov131_0214C8C0
ov131_0214C8C0:
	.byte 0x4D, 0x65, 0x6D, 0x6F, 0x72, 0x79, 0x20, 0x61, 0x6C, 0x6C, 0x6F, 0x63, 0x61, 0x74, 0x69, 0x6F
	.byte 0x6E, 0x20, 0x66, 0x61, 0x69, 0x6C, 0x75, 0x72, 0x65, 0x00, 0x00, 0x00
	.global ov131_0214C8DC
ov131_0214C8DC:
	.byte 0x83, 0x67, 0x83, 0x93
	.byte 0x83, 0x52, 0x83, 0x63, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C8E8
ov131_0214C8E8:
	.byte 0x83, 0x47, 0x83, 0x89, 0x81, 0x5B, 0x00, 0x00
	.global ov131_0214C8F0
ov131_0214C8F0:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x6C, 0x6F, 0x67, 0x69, 0x63, 0x2F, 0x53
	.byte 0x63, 0x6F, 0x75, 0x74, 0x53, 0x70, 0x43, 0x6F, 0x64, 0x65, 0x2E, 0x64, 0x61, 0x74, 0x00, 0x00
	.global ov131_0214C910
ov131_0214C910:
	.byte 0x64, 0x65, 0x71, 0x75, 0x65, 0x3A, 0x3A, 0x20, 0x6C, 0x65, 0x6E, 0x67, 0x74, 0x68, 0x20, 0x65
	.byte 0x72, 0x72, 0x6F, 0x72, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C928
ov131_0214C928:
	.byte 0x63, 0x64, 0x65, 0x71, 0x75, 0x65, 0x20, 0x6C
	.byte 0x65, 0x6E, 0x67, 0x74, 0x68, 0x20, 0x65, 0x72, 0x72, 0x6F, 0x72, 0x00
	.global ov131_0214C93C
ov131_0214C93C:
	.byte 0x64, 0x65, 0x71, 0x75
	.byte 0x65, 0x3A, 0x3A, 0x20, 0x6C, 0x65, 0x6E, 0x67, 0x74, 0x68, 0x20, 0x65, 0x72, 0x72, 0x6F, 0x72
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C954
ov131_0214C954:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C96C
ov131_0214C96C:
	.byte 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C984
ov131_0214C984:
	.word FUN_ov131_02142a60
	.byte 0x00, 0x00, 0x00, 0x00
	.word FUN_ov131_02142f1c
	.byte 0x00, 0x00, 0x00, 0x00
	.word FUN_ov131_02142f58
	.byte 0x00, 0x00, 0x00, 0x00
	.word FUN_ov131_02142fe8
	.byte 0x00, 0x00, 0x00, 0x00
	.word FUN_ov131_021433d0
	.byte 0x00, 0x00, 0x00, 0x00
	.word FUN_ov131_0214340c
	.byte 0x00, 0x00, 0x00, 0x00
	.word FUN_ov131_02143594
	.byte 0x00, 0x00, 0x00, 0x00
	.word FUN_ov131_021435d0
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214C9CC
ov131_0214C9CC:
	.byte 0x82, 0xB7, 0x82, 0xEA
	.byte 0x82, 0xBF, 0x82, 0xAA, 0x82, 0xA2, 0x00, 0x00
	.global ov131_0214C9D8
ov131_0214C9D8:
	.byte 0x83, 0x60, 0x81, 0x5B, 0x83, 0x80, 0x83, 0x5F
	.byte 0x83, 0x45, 0x83, 0x93, 0x83, 0x8D, 0x81, 0x5B, 0x83, 0x68, 0x00, 0x00
	.global ov131_0214C9EC
ov131_0214C9EC:
	.byte 0x83, 0x60, 0x81, 0x5B
	.byte 0x83, 0x80, 0x83, 0x5F, 0x83, 0x45, 0x83, 0x93, 0x83, 0x8D, 0x81, 0x5B, 0x83, 0x68, 0x00, 0x00
	.global ov131_0214CA00
ov131_0214CA00:
	.byte 0x82, 0xB7, 0x82, 0xEA, 0x82, 0xBF, 0x82, 0xAA, 0x82, 0xA2, 0x00, 0x00
	.global ov131_0214CA0C
ov131_0214CA0C:
	.byte 0x82, 0xB7, 0x82, 0xEA
	.byte 0x82, 0xBF, 0x82, 0xAA, 0x82, 0xA2, 0x00, 0x00
	.global ov131_0214CA18
ov131_0214CA18:
	.byte 0x82, 0xB7, 0x82, 0xEA, 0x82, 0xBF, 0x82, 0xAA
	.byte 0x82, 0xA2, 0x00, 0x00
	.global ov131_0214CA24
ov131_0214CA24:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CA3C
ov131_0214CA3C:
	.byte 0x32, 0x44, 0x5F, 0x30
	.byte 0x30, 0x32, 0x00, 0x00
	.global ov131_0214CA44
ov131_0214CA44:
	.byte 0x6F, 0x70, 0x65, 0x6E, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CA4C
ov131_0214CA4C:
	.byte 0x6F, 0x70, 0x65, 0x6E
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CA54
ov131_0214CA54:
	.byte 0x6F, 0x70, 0x65, 0x6E, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CA5C
ov131_0214CA5C:
	.byte 0x6F, 0x70, 0x65, 0x6E
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CA64
ov131_0214CA64:
	.byte 0x67, 0x6C, 0x6F, 0x62, 0x61, 0x6C, 0x6D, 0x61, 0x70, 0x00, 0x00, 0x00
	.global ov131_0214CA70
ov131_0214CA70:
	.byte 0x82, 0xCD, 0x82, 0xA2, 0x82, 0xB5, 0x00, 0x00
	.global ov131_0214CA78
ov131_0214CA78:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CA90
ov131_0214CA90:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x73, 0x63, 0x72, 0x69, 0x70, 0x74, 0x2F
	.byte 0x74, 0x72, 0x65, 0x61, 0x73, 0x75, 0x72, 0x65, 0x62, 0x6F, 0x78, 0x2E, 0x64, 0x61, 0x74, 0x00
	.global ov131_0214CAB0
ov131_0214CAB0:
	.byte 0x25, 0x73, 0x6F, 0x62, 0x6A, 0x2E, 0x64, 0x61, 0x74, 0x00, 0x00, 0x00
	.global ov131_0214CABC
ov131_0214CABC:
	.byte 0x6D, 0x6F, 0x00, 0x00
	.global ov131_0214CAC0
ov131_0214CAC0:
	.byte 0x6D, 0x6F, 0x25, 0x30, 0x34, 0x64, 0x00, 0x00
	.global ov131_0214CAC8
ov131_0214CAC8:
	.byte 0x6D, 0x6F, 0x25, 0x30, 0x34, 0x64, 0x00, 0x00
	.global ov131_0214CAD0
ov131_0214CAD0:
	.byte 0x6D, 0x6F, 0x25, 0x30, 0x34, 0x64, 0x00, 0x00
	.global ov131_0214CAD8
ov131_0214CAD8:
	.byte 0x82, 0xB1, 0x82, 0xCC, 0x83, 0x67, 0x83, 0x72
	.byte 0x83, 0x89, 0x82, 0xCC, 0x83, 0x4A, 0x83, 0x4D, 0x82, 0xF0, 0x82, 0xE0, 0x82, 0xC1, 0x82, 0xC4
	.byte 0x82, 0xC8, 0x82, 0xA2, 0x82, 0xE6, 0x82, 0xA4, 0x82, 0xBE, 0x81, 0x42, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CB00
ov131_0214CB00:
	.byte 0x32, 0x44, 0x5F, 0x30, 0x30, 0x32, 0x00, 0x00
	.global ov131_0214CB08
ov131_0214CB08:
	.byte 0x6F, 0x70, 0x65, 0x6E, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CB10
ov131_0214CB10:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x73, 0x63, 0x72, 0x69, 0x70, 0x74, 0x2F
	.byte 0x74, 0x72, 0x65, 0x61, 0x73, 0x75, 0x72, 0x65, 0x62, 0x6F, 0x78, 0x2E, 0x64, 0x61, 0x74, 0x00
	.global ov131_0214CB30
ov131_0214CB30:
	.byte 0x6F, 0x70, 0x65, 0x6E, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CB38
ov131_0214CB38:
	.byte 0x49, 0x5A, 0x5F, 0x54, 0x59, 0x50, 0x45, 0x00
	.global ov131_0214CB40
ov131_0214CB40:
	.byte 0x82, 0xCC, 0x25, 0x33, 0x46, 0x94, 0xE9, 0x93, 0x60, 0x8F, 0x91, 0x00
	.global ov131_0214CB4C
ov131_0214CB4C:
	.byte 0x82, 0xD0, 0x82, 0xC5
	.byte 0x82, 0xF1, 0x82, 0xB5, 0x82, 0xE5, 0x00, 0x00
	.global ov131_0214CB58
ov131_0214CB58:
	.byte 0x0A, 0x82, 0xCC, 0x83, 0x74, 0x83, 0x48, 0x81
	.byte 0x5B, 0x83, 0x81, 0x81, 0x5B, 0x83, 0x56, 0x83, 0x87, 0x83, 0x93, 0x83, 0x4A, 0x81, 0x5B, 0x83
	.byte 0x68, 0x00, 0x00, 0x00
	.global ov131_0214CB74
ov131_0214CB74:
	.byte 0x0A, 0x82, 0xCC, 0x83, 0x6F, 0x83, 0x67, 0x83, 0x8B, 0x83, 0x4A, 0x81
	.byte 0x5B, 0x83, 0x68, 0x00
	.global ov131_0214CB84
ov131_0214CB84:
	.byte 0x0A, 0x00, 0x00, 0x00
	.global ov131_0214CB88
ov131_0214CB88:
	.byte 0x25, 0x64, 0x00, 0x00
	.global ov131_0214CB8C
ov131_0214CB8C:
	.byte 0x25, 0x32, 0x46, 0x94
	.byte 0x4D, 0x8C, 0x8C, 0x83, 0x7C, 0x83, 0x43, 0x83, 0x93, 0x83, 0x67, 0x00
	.global ov131_0214CB9C
ov131_0214CB9C:
	.byte 0x0A, 0x00, 0x00, 0x00
	.global ov131_0214CBA0
ov131_0214CBA0:
	.byte 0x82, 0xCB, 0x82, 0xC1, 0x82, 0xAF, 0x82, 0xC2, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CBAC
ov131_0214CBAC:
	.byte 0x25, 0x64, 0x00, 0x00
	.global ov131_0214CBB0
ov131_0214CBB0:
	.byte 0x25, 0x32, 0x46, 0x97, 0x46, 0x8F, 0xEE, 0x83, 0x7C, 0x83, 0x43, 0x83, 0x93, 0x83, 0x67, 0x00
	.global ov131_0214CBC0
ov131_0214CBC0:
	.byte 0x0A, 0x00, 0x00, 0x00
	.global ov131_0214CBC4
ov131_0214CBC4:
	.byte 0x82, 0xE4, 0x82, 0xA4, 0x82, 0xB6, 0x82, 0xE5, 0x82, 0xA4, 0x00, 0x00
	.global ov131_0214CBD0
ov131_0214CBD0:
	.byte 0x82, 0xF0, 0x25, 0x31, 0x46, 0x8E, 0xE8, 0x82, 0xC9, 0x25, 0x31, 0x46, 0x93, 0xFC, 0x82, 0xEA
	.byte 0x82, 0xBD, 0x81, 0x49, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CBE8
ov131_0214CBE8:
	.byte 0x82, 0xC4, 0x00, 0x00
	.global ov131_0214CBEC
ov131_0214CBEC:
	.byte 0x82, 0xA2, 0x00, 0x00
	.global ov131_0214CBF0
ov131_0214CBF0:
	.byte 0x25, 0x31, 0x46, 0x8B, 0xF3, 0x82, 0xC1, 0x82, 0xDB, 0x82, 0xBE, 0x82, 0xC1, 0x82, 0xBD, 0x81
	.byte 0x42, 0x00, 0x00, 0x00
	.global ov131_0214CC04
ov131_0214CC04:
	.byte 0x82, 0xA9, 0x82, 0xE7, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CC0C
ov131_0214CC0C:
	.byte 0x82, 0xC7, 0x82, 0xB1
	.byte 0x82, 0xA9, 0x82, 0xC5, 0x25, 0x31, 0x46, 0x94, 0xE0, 0x82, 0xAA, 0x25, 0x31, 0x46, 0x8A, 0x4A
	.byte 0x82, 0xA2, 0x82, 0xBD, 0x82, 0xE6, 0x82, 0xA4, 0x82, 0xBE, 0x81, 0x42, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CC30
ov131_0214CC30:
	.byte 0x82, 0xC6, 0x82, 0xD1, 0x82, 0xE7, 0x00, 0x00
	.global ov131_0214CC38
ov131_0214CC38:
	.byte 0x82, 0xD0, 0x82, 0xE7, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CC40
ov131_0214CC40:
	.byte 0x25, 0x64, 0x00, 0x00
	.global ov131_0214CC44
ov131_0214CC44:
	.byte 0x82, 0xCB, 0x82, 0xC1, 0x82, 0xAF, 0x82, 0xC2, 0x82, 0x6F, 0x81, 0x40
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CC54
ov131_0214CC54:
	.byte 0x83, 0x7C, 0x83, 0x43, 0x83, 0x93, 0x83, 0x67, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CC60
ov131_0214CC60:
	.byte 0x0A, 0x00, 0x00, 0x00
	.global ov131_0214CC64
ov131_0214CC64:
	.byte 0x25, 0x64, 0x00, 0x00
	.global ov131_0214CC68
ov131_0214CC68:
	.byte 0x82, 0xE4, 0x82, 0xA4, 0x82, 0xB6, 0x82, 0xE5
	.byte 0x82, 0xA4, 0x82, 0x6F, 0x81, 0x40, 0x00, 0x00
	.global ov131_0214CC78
ov131_0214CC78:
	.byte 0x83, 0x7C, 0x83, 0x43, 0x83, 0x93, 0x83, 0x67
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CC84
ov131_0214CC84:
	.byte 0x0A, 0x00, 0x00, 0x00
	.global ov131_0214CC88
ov131_0214CC88:
	.byte 0x82, 0xF0, 0x82, 0xA4, 0x82, 0xB5, 0x82, 0xC8
	.byte 0x82, 0xC1, 0x82, 0xBD, 0x81, 0x49, 0x00, 0x00
	.global ov131_0214CC98
ov131_0214CC98:
	.byte 0x81, 0x40, 0x82, 0xAA, 0x83, 0x60, 0x81, 0x5B
	.byte 0x83, 0x80, 0x82, 0xF0, 0x82, 0xB3, 0x82, 0xE9, 0x82, 0xB1, 0x82, 0xC6, 0x82, 0xC9, 0x82, 0xC8
	.byte 0x82, 0xC1, 0x82, 0xBD, 0x81, 0x42, 0x0A, 0x00
	.global ov131_0214CCB8
ov131_0214CCB8:
	.byte 0x25, 0x32, 0x46, 0x91, 0x49, 0x8E, 0xE8, 0x83
	.byte 0x6F, 0x83, 0x43, 0x83, 0x93, 0x83, 0x5F, 0x81, 0x5B, 0x83, 0x52, 0x83, 0x93, 0x83, 0x76, 0x83
	.byte 0x8A, 0x81, 0x5B, 0x83, 0x67, 0x81, 0x49, 0x0A, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CCDC
ov131_0214CCDC:
	.byte 0x0A, 0x00, 0x00, 0x00
	.global ov131_0214CCE0
ov131_0214CCE0:
	.byte 0x82, 0xF0, 0x25, 0x31, 0x46, 0x8E, 0xE8, 0x82, 0xC9, 0x25, 0x31, 0x46, 0x93, 0xFC, 0x82, 0xEA
	.byte 0x82, 0xBD, 0x81, 0x49, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CCF8
ov131_0214CCF8:
	.byte 0x82, 0xB9, 0x82, 0xF1, 0x82, 0xB5, 0x82, 0xE3
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CD04
ov131_0214CD04:
	.byte 0x82, 0xC4, 0x00, 0x00
	.global ov131_0214CD08
ov131_0214CD08:
	.byte 0x82, 0xA2, 0x00, 0x00
	.global ov131_0214CD0C
ov131_0214CD0C:
	.byte 0x4A, 0x31, 0x32, 0x2E
	.byte 0x53, 0x41, 0x44, 0x00
	.global ov131_0214CD14
ov131_0214CD14:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CD2C
ov131_0214CD2C:
	.byte 0x79, 0x64, 0x64, 0x6E
	.byte 0x5F, 0x77, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov131_0214CD3C
ov131_0214CD3C:
	.byte 0x2F, 0x64, 0x61, 0x74
	.byte 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x73, 0x63, 0x6F, 0x75, 0x74
	.byte 0x2E, 0x53, 0x50, 0x4C, 0x00, 0x00, 0x00, 0x00
	.global ov131_0214CD58
ov131_0214CD58:
	.byte 0x73, 0x63, 0x64, 0x6E, 0x5F, 0x6E, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov131_0214CD68
ov131_0214CD68:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A
	.byte 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x73, 0x63, 0x6F, 0x75, 0x74, 0x2E, 0x53, 0x50, 0x44
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00

	.bss
	.global ov131_0214CDA0
ov131_0214CDA0:
	.space 0x04
	.global ov131_0214CDA4
ov131_0214CDA4:
	.space 0x04
	.global ov131_0214CDA8
ov131_0214CDA8:
	.space 0x04
	.global ov131_0214CDAC
ov131_0214CDAC:
	.space 0x04
	.global ov131_0214CDB0
ov131_0214CDB0:
	.space 0x10
