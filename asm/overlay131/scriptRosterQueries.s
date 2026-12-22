
	.include "/macros/function.inc"
	.include "/include/overlay131.inc"

	.text
	arm_func_start FUN_ov131_021483f4
FUN_ov131_021483f4: ; 0x021483F4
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
	ldr r1, _02148460 ; =0x020A0640
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldrb r0, [r1, #0x18]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148460: .word gGameData
	arm_func_end FUN_ov131_021483f4

	arm_func_start FUN_ov131_02148464
FUN_ov131_02148464: ; 0x02148464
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
	cmp r6, #0
	strne r4, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov131_02148464

	arm_func_start FUN_ov131_021484cc
FUN_ov131_021484cc: ; 0x021484CC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xe8
	add r6, sp, #0
	mov r8, r0
	mov r5, r2
	mov r4, #0
	mov r7, r1
	mov r0, r6
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r7, #0xb]
	strb r1, [r7, #0xa]
	str r0, [r7, #4]
	add r1, r2, #1
	strb r1, [r7, #0xb]
	ldr r0, [sp]
	mov r1, r4
	bl _Z18FindActiveUnitByNoii
	ldr r1, [sp]
	mov r6, r0
	mov r1, r1, lsl #0x10
	ldr r0, _02148584 ; =gLogicThink
	add r2, sp, #0x80
	mov r1, r1, lsr #0x10
	bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
	cmp r0, #0
	addeq sp, sp, #0xe8
	moveq r0, r4
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	cmp r6, #0
	ldreqb r0, [sp, #0xcd]
	beq _02148570
	mov r0, r6
	bl _ZN4Unit11getSaveDataEv
	ldrb r0, [r0, #0x4b]
_02148570:
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0xe8
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02148584: .word gLogicThink
	arm_func_end FUN_ov131_021484cc

	arm_func_start FUN_ov131_02148588
FUN_ov131_02148588: ; 0x02148588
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
	ldr r0, _021485FC ; =gLogicThink
	mov r1, r4
	strb r2, [r7, #0xa]
	bl _ZN11CLogicThink15countCompanionsEi
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_021485FC: .word gLogicThink
	arm_func_end FUN_ov131_02148588

	arm_func_start FUN_ov131_02148600
FUN_ov131_02148600: ; 0x02148600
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
	str r0, [r7, #4]
	ldrsb r2, [r7, #0xb]
	strb r1, [r7, #0xa]
	ldr r0, _02148680 ; =gLogicThink
	add r1, r2, #1
	strb r1, [r7, #0xb]
	ldr r1, [sp]
	mov r2, r1, lsl #0x10
	mov r1, r5
	mov r2, r2, lsr #0x10
	bl FUN_0204c760
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02148680: .word gLogicThink
	arm_func_end FUN_ov131_02148600

	arm_func_start FUN_ov131_02148684
FUN_ov131_02148684: ; 0x02148684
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
	cmp r1, #4
	beq _021486F0
	ldr r0, _02148724 ; =g2DAdventureLogic
	ldr r0, [r0]
	bl FUN_020552dc
	b _021486FC
_021486F0:
	ldr r0, _02148724 ; =g2DAdventureLogic
	ldr r0, [r0]
	bl FUN_02055310
_021486FC:
	cmp r0, #0
	mov r1, #0
	beq _02148710
	bl FUN_020542b0
	mov r1, r0
_02148710:
	cmp r4, #0
	strne r1, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148724: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02148684
