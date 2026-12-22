.public FUN_ov131_0214aabc
.public FUN_ov131_0214bca4
.public FUN_ov131_0214c1a8
.public FUN_ov131_0214c49c
.public ov131_0214CA64
.public ov131_0214CA70
.public SetAdventureMenuSelection
.public GetUnitScoutEventFlag

	.include "/macros/function.inc"
	.include "/include/overlay131.inc"

	.text
	arm_func_start FUN_ov131_02145648
FUN_ov131_02145648: ; 0x02145648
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
	ldr r0, _021456B8 ; =gLogicThink
	bl FUN_0204ead8
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021456B8: .word gLogicThink
	arm_func_end FUN_ov131_02145648

	arm_func_start FUN_ov131_021456bc
FUN_ov131_021456bc: ; 0x021456BC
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
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	beq _02145728
	ldr r1, [sp, #4]
	ldr r0, _02145750 ; =0x020A0B00
	b _02145734
_02145728:
	ldr r1, [sp, #4]
	ldr r0, _02145750 ; =0x020A0B00
	mov r2, r4
_02145734:
	bl FUN_0207461c
	mov r0, #1
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02145750: .word gTeamTacticsTable
	arm_func_end FUN_ov131_021456bc

	arm_func_start FUN_ov131_02145754
FUN_ov131_02145754: ; 0x02145754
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
	ldr r0, _021457C8 ; =0x020A0B00
	and r1, r1, #0xff
	bl FUN_020747c0
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021457C8: .word gTeamTacticsTable
	arm_func_end FUN_ov131_02145754

	arm_func_start FUN_ov131_021457cc
FUN_ov131_021457cc: ; 0x021457CC
	stmfd sp!, {r3, r4, r5, lr}
	sub sp, sp, #0x80
	mov r4, r2
	add r2, sp, #0
	mov r5, r1
	bl _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp]
	cmn r0, #1
	beq _02145830
	ldr r3, [sp, #8]
	cmp r3, #0
	ldrne r0, _02145880 ; =0x00989680
	cmpne r3, r0
	blt _0214581C
	ldr r1, [sp, #4]
	ldr r0, _02145884 ; =0x020A9C40
	mov r2, r1
_02145814:
	bl FUN_020461cc
	b _02145858
_0214581C:
	mov r2, r3
	ldr r1, [sp, #4]
	ldr r3, [sp, #0xc]
	ldr r0, _02145884 ; =0x020A9C40
	b _02145814
_02145830:
	ldr r2, [sp, #8]
	cmp r2, #0
	bne _0214584C
	ldr r1, [sp, #4]
	ldr r0, _02145884 ; =0x020A9C40
	mov r2, r1
	b _02145854
_0214584C:
	ldr r1, [sp, #4]
	ldr r0, _02145884 ; =0x020A9C40
_02145854:
	bl FUN_0204625c
_02145858:
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
	add r1, r1, #1
	strb r1, [r5, #0xb]
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, pc}
_02145880: .word 0x00989680
_02145884: .word gRpgWorld
	arm_func_end FUN_ov131_021457cc

	arm_func_start FUN_ov131_02145888
FUN_ov131_02145888: ; 0x02145888
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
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
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r1, [sp]
	sub r0, r2, #2
	cmp r1, r0
	ldr r3, _02145990 ; =0x30C30C31
	beq _021458F4
	b _02145904
_021458F4:
	ldr lr, [sp, #8]
	cmp lr, #0
	beq _02145904
	b _02145908
_02145904:
	ldr lr, [sp, #4]
_02145908:
	smull r0, r1, r3, lr
	smull r2, r0, r3, lr
	mov r12, lr, lsr #0x1f
	add r1, r12, r1, asr #2
	mov r3, #0x15
	smull r1, r2, r3, r1
	add r0, r12, r0, asr #2
	sub r1, lr, r1
	cmp r0, #0
	ble _02145938
	cmp r1, #0x13
	moveq r4, #0x14
_02145938:
	cmp r1, #0x14
	moveq r4, #0x15
	cmp r4, #0
	beq _02145978
	cmp r4, #0
	mov r2, #0
	ble _02145978
_02145954:
	ldr r1, [sp, #4]
	ldr r0, [sp, #8]
	add r1, r1, #0x15
	add r0, r0, #0x15
	add r2, r2, #1
	str r1, [sp, #4]
	str r0, [sp, #8]
	cmp r2, r4
	blt _02145954
_02145978:
	cmp r5, #0
	movne r0, #1
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02145990: .word 0x30C30C31
	arm_func_end FUN_ov131_02145888

	arm_func_start FUN_ov131_02145994
FUN_ov131_02145994: ; 0x02145994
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
	ldr r0, _02145A08 ; =0x020A9C40
	bl FUN_020462e4
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02145A08: .word gRpgWorld
	arm_func_end FUN_ov131_02145994

	arm_func_start FUN_ov131_02145a0c
FUN_ov131_02145a0c: ; 0x02145A0C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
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
	str r0, [r7, #4]
	strb r1, [r7, #0xa]
	add r0, r2, #1
	strb r0, [r7, #0xb]
	ldr r3, [sp]
	ldr r2, _02145AE0 ; =0x30C30C31
	mov r0, r3, lsr #0x1f
	smull r1, r6, r2, r3
	add r6, r0, r6, asr #2
	mov r2, #0x15
	smull r0, r1, r2, r6
	sub r6, r3, r0
	cmp r6, #0x14
	moveq r4, r2
	cmp r4, #0
	beq _02145AC8
	cmp r4, #0
	mov r7, #0
	ble _02145AC8
	ldr r6, _02145AE4 ; =0x020A9C40
_02145AA0:
	ldr r1, [sp]
	ldr r2, [sp, #4]
	mov r0, r6
	bl FUN_020462e4
	ldr r0, [sp]
	add r7, r7, #1
	add r0, r0, #0x15
	str r0, [sp]
	cmp r7, r4
	blt _02145AA0
_02145AC8:
	cmp r5, #0
	movne r0, #1
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02145AE0: .word 0x30C30C31
_02145AE4: .word gRpgWorld
	arm_func_end FUN_ov131_02145a0c

	arm_func_start FUN_ov131_02145ae8
FUN_ov131_02145ae8: ; 0x02145AE8
	stmfd sp!, {r3, lr}
	bl OS_Terminate
	mov r0, #1
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov131_02145ae8

	arm_func_start FUN_ov131_02145af8
FUN_ov131_02145af8: ; 0x02145AF8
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
	ldr r0, _02145B64 ; =0x020A9C40
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	bl FUN_0204630c
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02145B64: .word gRpgWorld
	arm_func_end FUN_ov131_02145af8

	arm_func_start FUN_ov131_02145b68
FUN_ov131_02145b68: ; 0x02145B68
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0xc0
	add r6, sp, #0x40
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
	ldrsb r2, [r5, #0xb]
	mov r1, #1
	ldr r3, _02145C38 ; =0x0214CA64
	add r2, r2, #1
	strb r2, [r5, #0xb]
	add r12, sp, #0
	str r0, [r5, #4]
	strb r1, [r5, #0xa]
	mov r2, #5
_02145BC4:
	ldrb r0, [r3, #1]
	ldrb r1, [r3], #2
	subs r2, r2, #1
	strb r0, [r12, #1]
	strb r1, [r12], #2
	bne _02145BC4
	ldr r5, _02145C3C ; =0x020A9C40
	mov r0, r5
	bl _ZN9CRpgWorld17getCurrentMapNameEv
	add r1, sp, #0
	bl STD_CompareString
	cmp r0, #0
	bne _02145C10
	mov r0, r5
	bl FUN_0204630c
	mov r2, r0
	ldr r1, [sp, #0x40]
	mov r0, r5
	b _02145C1C
_02145C10:
	ldr r1, [sp, #0x40]
	mov r0, r5
	mvn r2, #0
_02145C1C:
	bl FUN_02045938
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0xc0
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02145C38: .word ov131_0214CA64
_02145C3C: .word gRpgWorld
	arm_func_end FUN_ov131_02145b68

	arm_func_start FUN_ov131_02145c40
FUN_ov131_02145c40: ; 0x02145C40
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
	ldr r0, _02145CB0 ; =gLogicThink
	bl FUN_020722f4
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02145CB0: .word gLogicThink
	arm_func_end FUN_ov131_02145c40

	arm_func_start FUN_ov131_02145cb4
FUN_ov131_02145cb4: ; 0x02145CB4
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
	arm_func_end FUN_ov131_02145cb4

	arm_func_start FUN_ov131_02145d18
FUN_ov131_02145d18: ; 0x02145D18
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r6, r0
	mov r7, r2
	mov r5, #0
	mov r8, r1
	mov r0, r4
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r6
	mov r1, r8
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r8, #0xb]
	mov r4, #1
	ldr r6, _02145E44 ; =0x020AA044
	add r1, r1, #1
	strb r1, [r8, #0xb]
	strb r4, [r8, #0xa]
	str r0, [r8, #4]
	ldrsb r0, [r6, #3]
	cmp r0, #0
	ldreqsb r0, [r6, #1]
	cmpeq r0, #0
	bne _02145DB0
	ldr r0, [sp]
	mov r0, r0, lsl #0x18
	movs r0, r0, asr #0x18
	beq _02145DB0
	bl _ZN8Graphics20IsMainBrightAdjustedEv
	cmp r0, #0
	ldrne r0, _02145E48 ; =0x020A0640
	strneb r4, [r6]
	strneb r5, [r6, #1]
	strne r4, [r0, #0xb0]
	bne _02145DC0
_02145DB0:
	ldr r0, [sp]
	mov r1, #1
	strb r1, [r6]
	strb r0, [r6, #1]
_02145DC0:
	ldr r0, [r8]
	ldrb r0, [r0, #6]
	cmp r0, #7
	blo _02145E2C
	mov r4, #0x20
	ldr r1, [sp, #4]
	mov r2, r4
	add r0, r6, #4
	bl STD_CopyLString
	ldr r1, [sp, #8]
	mov r2, r4
	add r0, r6, #0x44
	bl STD_CopyLString
	ldr r0, [sp, #0x20]
	ldr r5, [sp, #0xc]
	ldr r4, [sp, #0x10]
	ldr r3, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r1, [sp, #0x1c]
	cmp r0, #0
	moveq r0, #0
	str r5, [r6, #0x64]
	str r4, [r6, #0x68]
	str r3, [r6, #0x6c]
	str r2, [r6, #0x70]
	strb r1, [r6, #2]
	streqb r0, [r6, #0x24]
_02145E2C:
	mov r0, #1
	cmp r7, #0
	strne r0, [r7]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02145E44: .word unk_020AA044
_02145E48: .word gGameData
	arm_func_end FUN_ov131_02145d18

	arm_func_start FUN_ov131_02145e4c
FUN_ov131_02145e4c: ; 0x02145E4C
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
	ldrsb r1, [r6, #0xb]
	mov r3, #1
	ldr r7, _02145EFC ; =0x020AA044
	add r1, r1, #1
	str r0, [r6, #4]
	strb r1, [r6, #0xb]
	strb r3, [r6, #0xa]
	strb r3, [r7]
	ldr r0, [r6]
	ldrb r0, [r0, #6]
	cmp r0, #1
	strlob r4, [r7, #1]
	blo _02145EE4
	mov r4, #0x20
	ldr r1, [sp]
	mov r2, r4
	add r0, r7, #4
	strb r3, [r7, #1]
	bl STD_CopyLString
	ldr r1, _02145F00 ; =0x0214CA70
	mov r2, r4
	add r0, r7, #0x44
	bl STD_CopyLString
_02145EE4:
	cmp r5, #0
	movne r0, #1
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02145EFC: .word unk_020AA044
_02145F00: .word ov131_0214CA70
	arm_func_end FUN_ov131_02145e4c

	arm_func_start FUN_ov131_02145f04
FUN_ov131_02145f04: ; 0x02145F04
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
	mov r2, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r2, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, _02145F78 ; =0x020AA044
	ldr r0, [sp]
	strb r2, [r1, #0xc6]
	strb r0, [r1, #0xc7]
	cmp r5, #0
	strne r2, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02145F78: .word unk_020AA044
	arm_func_end FUN_ov131_02145f04

	arm_func_start FUN_ov131_02145f7c
FUN_ov131_02145f7c: ; 0x02145F7C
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
	mov r3, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r3, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp]
	ldr r2, _02146058 ; =0x020AA044
	mov r0, #0x14
	mla r0, r1, r0, r2
	ldr r1, [sp, #4]
	strb r3, [r0, #0xda]
	strb r1, [r0, #0xdb]
	strb r3, [r0, #0xdc]
	ldr r1, [r6]
	ldrb r1, [r1, #6]
	cmp r1, #5
	blo _02146040
	ldr r3, [sp, #0x10]
	ldr r1, _0214605C ; =0x0B60B60B
	mov r2, #0xb6
	umull r12, r6, r3, r1
	mla r6, r3, r2, r6
	mov r2, r3, asr #0x1f
	ldr r3, [sp, #8]
	mla r6, r2, r1, r6
	str r3, [r0, #0xcc]
	adds r1, r12, r4
	adc r1, r6, #0x800
	ldr r2, [sp, #0xc]
	str r4, [r0, #0xd0]
	str r2, [r0, #0xd4]
	mov r1, r1, asr #0xc
	strh r1, [r0, #0xd8]
_02146040:
	cmp r5, #0
	movne r0, #1
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02146058: .word unk_020AA044
_0214605C: .word 0x0B60B60B
	arm_func_end FUN_ov131_02145f7c

	arm_func_start FUN_ov131_02146060
FUN_ov131_02146060: ; 0x02146060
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
	mov r6, #1
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	strb r6, [r5, #0xa]
	add r0, r1, #1
	strb r0, [r5, #0xb]
	ldr r3, [sp]
	ldr r0, _02146158 ; =0x020AA044
	mov r1, #0x14
	mla r2, r3, r1, r0
	ldr r1, [sp, #4]
	strb r6, [r2, #0xda]
	strb r1, [r2, #0xdb]
	ldr r1, [r5]
	ldrb r1, [r1, #6]
	cmp r1, #2
	ldrhi r1, [sp, #8]
	strhib r1, [r2, #0xdc]
	ldr r1, [r5]
	ldrb r1, [r1, #6]
	cmp r1, #5
	bls _02146140
	ldr r3, [sp, #0x14]
	ldr r2, _0214615C ; =0x0B60B60B
	mov r1, #0xb6
	umull r12, r5, r3, r2
	mla r5, r3, r1, r5
	mov r3, r3, asr #0x1f
	ldr r6, [sp]
	mov r1, #0x14
	mla lr, r6, r1, r0
	ldr r1, [sp, #0xc]
	mla r5, r3, r2, r5
	adds r0, r12, #0
	adc r0, r5, #0x800
	str r1, [lr, #0xcc]
	mov r2, #0
	ldr r1, [sp, #0x10]
	str r2, [lr, #0xd0]
	str r1, [lr, #0xd4]
	mov r0, r0, asr #0xc
	strh r0, [lr, #0xd8]
_02146140:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146158: .word unk_020AA044
_0214615C: .word 0x0B60B60B
	arm_func_end FUN_ov131_02146060

	arm_func_start FUN_ov131_02146160
FUN_ov131_02146160: ; 0x02146160
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x284
	add r6, sp, #0x204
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
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r1, [sp, #0x208]
	ldr r7, _02146228 ; =0x020AA044
	ldr r0, [sp, #0x204]
	strb r2, [r7, #0x74]
	strb r0, [r7, #0x75]
	cmp r1, #0
	beq _021461D8
	add r0, r7, #0x76
	mov r2, #0x10
	bl STD_CopyLString
_021461D8:
	ldr r0, [sp, #0x20c]
	cmp r0, #0
	beq _02146210
	add r6, sp, #4
	mov r3, #0
	add r1, sp, #0x20c
	mov r0, r5
	mov r2, r6
	str r3, [sp]
	bl _ZN18CSceneScriptThread13formatMessageEP15UScriptVariablePcPhS3_
	mov r1, r6
	add r0, r7, #0x86
	mov r2, #0x40
	bl STD_CopyLString
_02146210:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x284
	ldmfd sp!, {r4, r5, r6, r7, pc}
_02146228: .word unk_020AA044
	arm_func_end FUN_ov131_02146160

	arm_func_start FUN_ov131_0214622c
FUN_ov131_0214622c: ; 0x0214622C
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
	ldr r0, _0214629C ; =0x020A9C40
	bl FUN_020455a0
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214629C: .word gRpgWorld
	arm_func_end FUN_ov131_0214622c

	arm_func_start FUN_ov131_021462a0
FUN_ov131_021462a0: ; 0x021462A0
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
	ldr r0, _02146310 ; =0x020A9C40
	bl FUN_0204595c
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146310: .word gRpgWorld
	arm_func_end FUN_ov131_021462a0

	arm_func_start FUN_ov131_02146314
FUN_ov131_02146314: ; 0x02146314
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x8c
	add r4, sp, #0xc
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
	str r0, [r7, #4]
	ldrsb r0, [r7, #0xb]
	mov r4, #1
	strb r4, [r7, #0xa]
	add r0, r0, #1
	strb r0, [r7, #0xb]
	ldr r1, [sp, #0x18]
	ldr r0, _021463D4 ; =0x020A9C40
	str r1, [sp]
	ldr r1, [sp, #0x1c]
	str r1, [sp, #4]
	ldr r1, [sp, #0x20]
	str r1, [sp, #8]
	ldr r1, [sp, #0xc]
	ldr r2, [sp, #0x10]
	ldr r3, [sp, #0x14]
	bl FUN_02045980
	ldr r0, [sp, #0x24]
	cmp r0, #0
	beq _021463AC
	ldr r0, _021463D8 ; =g2DAdventureLogic
	mov r1, r4
	b _021463B4
_021463AC:
	ldr r0, _021463D8 ; =g2DAdventureLogic
	mov r1, r5
_021463B4:
	ldr r0, [r0]
	bl FUN_ov0_020cd1a0 ; may be ov4 ; ov0(Mica)
	mov r0, #1
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x8c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_021463D4: .word gRpgWorld
_021463D8: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02146314

	arm_func_start FUN_ov131_021463dc
FUN_ov131_021463dc: ; 0x021463DC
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
	ldr r0, _0214644C ; =0x020A9C40
	bl FUN_02045a28
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214644C: .word gRpgWorld
	arm_func_end FUN_ov131_021463dc

	arm_func_start FUN_ov131_02146450
FUN_ov131_02146450: ; 0x02146450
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
	ldr r0, _021464C0 ; =0x020A9C40
	bl FUN_02045a68
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021464C0: .word gRpgWorld
	arm_func_end FUN_ov131_02146450

	arm_func_start FUN_ov131_021464c4
FUN_ov131_021464c4: ; 0x021464C4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r8, r0
	mov r5, r1
	mov r7, r2
	mov r0, r4
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r6, #1
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	strb r6, [r5, #0xa]
	add r0, r1, #1
	strb r0, [r5, #0xb]
	ldr r0, [r8]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	bl FUN_ov131_0214aabc
	mov r5, r0
	ldr r0, _02146568 ; =0x020A9C40
	ldr r1, [r5, #4]
	bl FUN_02045550
	ldr r4, _0214656C ; =g2DAdventureLogic
	ldr r1, [r5, #4]
	ldr r0, [r4]
	sub r2, r6, #2
	bl FUN_02055890
	ldr r0, [r4]
	ldr r1, [r5, #4]
	bl FUN_020559c0
	cmp r7, #0
	strne r6, [r7]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02146568: .word gRpgWorld
_0214656C: .word g2DAdventureLogic
	arm_func_end FUN_ov131_021464c4

	arm_func_start FUN_ov131_02146570
FUN_ov131_02146570: ; 0x02146570
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0xb8
	add r9, sp, #0x38
	mov r5, r0
	mov r4, r2
	mov r7, #0
	mov r8, r1
	mov r0, r9
	mov r1, r7
	mov r2, #0x80
	mov r6, #1
	bl MI_CpuFill8
	mov r0, r5
	mov r1, r8
	mov r2, r9
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r9, r6
	ldrsb r1, [r8, #0xb]
	str r0, [r8, #4]
	strb r9, [r8, #0xa]
	add r0, r1, #1
	strb r0, [r8, #0xb]
	ldr r0, [sp, #0x38]
	cmp r0, #0
	bne _021465E8
	add sp, sp, #0xb8
	cmp r4, #0
	strne r9, [r4]
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_021465E8:
	ldr r0, _021467B0 ; =gLogicThink
	mov r1, r7
	bl _ZN11CLogicThink21getWirelessTeamRosterEi
	ldr r1, [sp, #0x38]
	ldr r2, _021467B4 ; =0x0209A11C
	mov r8, r0
	mov r1, r1, lsl #0x10
	ldr r0, [r2]
	mov r2, r7
	mov r1, r1, lsr #0x10
	bl _ZN8CUnitMan7hasUnitEti
	cmp r0, #0
	ldr r0, [r5]
	ldr r1, [sp, #0x38]
	ldr r2, [sp, #0x3c]
	movne r9, r7
	bl FUN_ov131_0214aabc
	mov r7, r0
	cmp r9, #0
	bne _021466E4
	ldr r0, [sp, #0x44]
	cmp r0, #0
	bne _02146650
	mov r0, r8
	bl FUN_02050038
	str r0, [sp, #0x44]
_02146650:
	ldr r1, [sp, #0x44]
	mov r0, r8
	bl FUN_02050244
	movs r1, r0
	beq _02146688
	ldr r0, [r5]
	mov r2, #0
	bl FUN_ov131_0214aabc
	mov r7, r0
	ldr r0, _021467B8 ; =g2DAdventureLogic
	ldr r1, [r7, #4]
	ldr r0, [r0]
	mov r2, #1
	bl _ZN17C2DAdventureLogic11detachActorEii
_02146688:
	ldr r0, [sp, #0x38]
	mov r5, #0
	mov r2, r0, lsl #0x10
	ldr r1, [sp, #0x44]
	mov r0, r8
	mov r3, r5
	mov r2, r2, lsr #0x10
	bl FUN_020501bc
	cmp r7, #0
	bne _021466CC
	ldr r1, [sp, #0x38]
	ldr r0, _021467B0 ; =gLogicThink
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	sub r2, r5, #1
	bl FUN_0204d524
	b _021466F4
_021466CC:
	ldr r0, _021467B8 ; =g2DAdventureLogic
	ldr r1, [r7, #4]
	ldr r0, [r0]
	sub r2, r5, #1
	bl FUN_02055890
	b _021466F4
_021466E4:
	ldr r0, _021467B8 ; =g2DAdventureLogic
	ldr r1, [r7, #4]
	ldr r0, [r0]
	bl FUN_02055a68
_021466F4:
	cmp r7, #0
	beq _0214679C
	ldr r5, _021467B8 ; =g2DAdventureLogic
	ldr r1, [r7, #4]
	ldr r0, [r5]
	bl FUN_020552cc
	mov r8, r0
	bl FUN_020543f4
	cmp r0, #0
	bne _0214679C
	mov r0, r8
	mov r1, r6
	bl FUN_02054424
	ldr r0, [r5]
	bl FUN_02055c20
	ldr r1, [r7, #4]
	bl FUN_02054854
	mov r2, r0
	ldr r1, [r5]
	add r0, sp, #0x20
	bl FUN_02055c28
	ldr r3, [sp, #0x20]
	ldr r2, [sp, #0x24]
	ldr r1, [sp, #0x28]
	mov r0, #0
	stmia sp, {r0, r2}
	str r0, [sp, #8]
	str r6, [sp, #0xc]
	str r6, [sp, #0x10]
	str r2, [sp, #0x30]
	str r1, [sp, #0x34]
	ldr r1, [r5]
	ldr r2, [r7, #4]
	add r0, sp, #0x14
	str r3, [sp, #0x2c]
	bl FUN_020555e8
	ldr r2, [sp, #0x34]
	ldr r0, [r5]
	mov r2, r2, lsl #0x10
	ldr r1, [r7, #4]
	mov r2, r2, lsr #0x10
	bl FUN_02055558
_0214679C:
	cmp r4, #0
	strne r6, [r4]
	mov r0, #1
	add sp, sp, #0xb8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_021467B0: .word gLogicThink
_021467B4: .word gActiveUnitMan
_021467B8: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02146570

	arm_func_start FUN_ov131_021467bc
FUN_ov131_021467bc: ; 0x021467BC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r7, r0
	mov r6, r2
	mov r5, #0
	mov r4, r1
	mov r0, r8
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r4
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r4, #4]
	mov r0, #1
	ldrsb r1, [r4, #0xb]
	strb r0, [r4, #0xa]
	add r0, r1, #1
	strb r0, [r4, #0xb]
	ldr r0, [r7]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	bl FUN_ov131_0214aabc
	movs r4, r0
	beq _02146884
	ldr r0, [sp]
	ldr r7, _02146898 ; =gLogicThink
	mov r2, r0, lsl #0x10
	mov r0, r7
	mov r1, r5
	mov r2, r2, lsr #0x10
	bl _ZN11CLogicThink12hasCompanionEit
	cmp r0, #0
	beq _02146864
	ldr r1, [sp]
	mov r0, r7
	mov r2, r1, lsl #0x10
	mov r1, r5
	mov r2, r2, lsr #0x10
	bl _ZN11CLogicThink19removeUnitFromPartyEii
_02146864:
	cmp r4, #0
	beq _02146880
	ldr r0, _0214689C ; =g2DAdventureLogic
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, #1
	bl _ZN17C2DAdventureLogic11detachActorEii
_02146880:
	mov r5, #1
_02146884:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02146898: .word gLogicThink
_0214689C: .word g2DAdventureLogic
	arm_func_end FUN_ov131_021467bc

	arm_func_start FUN_ov131_021468a0
FUN_ov131_021468a0: ; 0x021468A0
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
	arm_func_end FUN_ov131_021468a0

	arm_func_start FUN_ov131_02146904
FUN_ov131_02146904: ; 0x02146904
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
	ldr r0, _02146970 ; =0x020A9C40
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	bl FUN_02045570
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146970: .word gRpgWorld
	arm_func_end FUN_ov131_02146904

	arm_func_start FUN_ov131_02146974
FUN_ov131_02146974: ; 0x02146974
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
	ldr r0, _021469E0 ; =0x020A9C40
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	bl FUN_0204557c
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021469E0: .word gRpgWorld
	arm_func_end FUN_ov131_02146974

	arm_func_start FUN_ov131_021469e4
FUN_ov131_021469e4: ; 0x021469E4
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
	ldr r0, _02146A50 ; =0x020A9C40
	strb r2, [r6, #0xb]
	strb r1, [r6, #0xa]
	bl FUN_02045594
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146A50: .word gRpgWorld
	arm_func_end FUN_ov131_021469e4

	arm_func_start FUN_ov131_02146a54
FUN_ov131_02146a54: ; 0x02146A54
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
	ldr r0, _02146AC4 ; =0x020A9C40
	bl FUN_02045a78
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146AC4: .word gRpgWorld
	arm_func_end FUN_ov131_02146a54

	arm_func_start FUN_ov131_02146ac8
FUN_ov131_02146ac8: ; 0x02146AC8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x84
	add r5, sp, #4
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
	mov r0, #1
	add r1, r1, #1
	strb r0, [r7, #0xa]
	strb r1, [r7, #0xb]
	str r4, [sp]
	sub r3, r0, #2
	ldr r1, [sp, #4]
	ldr r0, _02146B48 ; =0x020A9C40
	ldr r2, [sp, #8]
	bl FUN_02045a80
	cmp r6, #0
	strne r0, [r6]
	mov r0, #1
	add sp, sp, #0x84
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02146B48: .word gRpgWorld
	arm_func_end FUN_ov131_02146ac8

	arm_func_start FUN_ov131_02146b4c
FUN_ov131_02146b4c: ; 0x02146B4C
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
	ldr r0, _02146BC0 ; =0x020A9C40
	bl _ZN9CRpgWorld18setPendingJoinUnitEii
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146BC0: .word gRpgWorld
	arm_func_end FUN_ov131_02146b4c

	arm_func_start FUN_ov131_02146bc4
FUN_ov131_02146bc4: ; 0x02146BC4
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
	ldr r0, _02146C3C ; =0x020A9C40
	add r1, sp, #4
	add r2, sp, #0
	bl _ZN9CRpgWorld18getPendingJoinUnitEPiS0_
	ldr r0, [sp, #4]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x88
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146C3C: .word gRpgWorld
	arm_func_end FUN_ov131_02146bc4

	arm_func_start FUN_ov131_02146c40
FUN_ov131_02146c40: ; 0x02146C40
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
	ldr r0, _02146CB8 ; =0x020A9C40
	add r1, sp, #4
	add r2, sp, #0
	bl _ZN9CRpgWorld18getPendingJoinUnitEPiS0_
	ldr r0, [sp]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x88
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146CB8: .word gRpgWorld
	arm_func_end FUN_ov131_02146c40

	arm_func_start FUN_ov131_02146cbc
FUN_ov131_02146cbc: ; 0x02146CBC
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
	ldr r0, _02146D2C ; =0x020A9C40
	bl FUN_02045d58
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146D2C: .word gRpgWorld
	arm_func_end FUN_ov131_02146cbc

	arm_func_start FUN_ov131_02146d30
FUN_ov131_02146d30: ; 0x02146D30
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
	ldr r0, _02146DA4 ; =0x020A9C40
	and r1, r1, #0xff
	bl FUN_02045df8
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146DA4: .word gRpgWorld
	arm_func_end FUN_ov131_02146d30

	arm_func_start FUN_ov131_02146da8
FUN_ov131_02146da8: ; 0x02146DA8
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
	ldr r0, _02146E1C ; =0x020A9C40
	and r1, r1, #0xff
	bl FUN_02045e08
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146E1C: .word gRpgWorld
	arm_func_end FUN_ov131_02146da8

	arm_func_start FUN_ov131_02146e20
FUN_ov131_02146e20: ; 0x02146E20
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
	ldr r0, _02146E90 ; =0x020A9C40
	bl FUN_02045edc
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146E90: .word gRpgWorld
	arm_func_end FUN_ov131_02146e20

	arm_func_start FUN_ov131_02146e94
FUN_ov131_02146e94: ; 0x02146E94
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
	ldr r0, _02146F0C ; =gLogicThink
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	bl FUN_020737d8
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146F0C: .word gLogicThink
	arm_func_end FUN_ov131_02146e94

	arm_func_start FUN_ov131_02146f10
FUN_ov131_02146f10: ; 0x02146F10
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
	ldr r2, [sp, #4]
	cmp r0, #7
	subge r0, r0, #7
	addge r0, r0, #0xb
	strge r0, [sp]
	ldr r1, [sp]
	ldr r0, _02146F9C ; =0x020A9C40
	bl FUN_02045b74
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02146F9C: .word gRpgWorld
	arm_func_end FUN_ov131_02146f10

	arm_func_start FUN_ov131_02146fa0
FUN_ov131_02146fa0: ; 0x02146FA0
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
	cmp r0, #7
	subge r0, r0, #7
	addge r0, r0, #0xb
	strge r0, [sp]
	ldr r1, [sp]
	ldr r0, _02147028 ; =0x020A9C40
	bl FUN_02045c74
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147028: .word gRpgWorld
	arm_func_end FUN_ov131_02146fa0

	arm_func_start FUN_ov131_0214702c
FUN_ov131_0214702c: ; 0x0214702C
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
	ldr r0, [sp]
	ldr r2, [sp, #4]
	add r1, r0, #0xa
	ldr r0, _021470A8 ; =0x020A9C40
	str r1, [sp]
	bl FUN_02045b74
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021470A8: .word gRpgWorld
	arm_func_end FUN_ov131_0214702c

	arm_func_start FUN_ov131_021470ac
FUN_ov131_021470ac: ; 0x021470AC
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
	ldr r0, _02147124 ; =0x020A9C40
	add r1, r1, #0xa
	str r1, [sp]
	bl FUN_02045c74
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147124: .word gRpgWorld
	arm_func_end FUN_ov131_021470ac

	arm_func_start FUN_ov131_02147128
FUN_ov131_02147128: ; 0x02147128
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
	ldr r0, _0214719C ; =0x020A9C40
	bl FUN_02045b74
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214719C: .word gRpgWorld
	arm_func_end FUN_ov131_02147128

	arm_func_start FUN_ov131_021471a0
FUN_ov131_021471a0: ; 0x021471A0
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
	ldr r1, _02147218 ; =0x02099F44
	add r2, r2, #1
	strb r2, [r6, #0xb]
	str r0, [r6, #4]
	strb r4, [r6, #0xa]
	ldr r0, [r1]
	ldr r1, [sp]
	ldr r2, [sp, #4]
	bl SetAdventureMenuSelection
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147218: .word gUtilLogic
	arm_func_end FUN_ov131_021471a0

	arm_func_start FUN_ov131_0214721c
FUN_ov131_0214721c: ; 0x0214721C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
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
	mov r1, #1
	ldrsb r2, [r7, #0xb]
	str r0, [r7, #4]
	strb r1, [r7, #0xa]
	add r0, r2, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	ldr r0, [r5]
	beq _02147284
	bl FUN_ov131_0214c1a8
	b _02147288
_02147284:
	bl FUN_ov131_0214c49c
_02147288:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov131_0214721c

	arm_func_start FUN_ov131_021472a0
FUN_ov131_021472a0: ; 0x021472A0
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
	ldr r0, _02147314 ; =0x020A9C40
	bl FUN_02045cbc
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147314: .word gRpgWorld
	arm_func_end FUN_ov131_021472a0

	arm_func_start FUN_ov131_02147318
FUN_ov131_02147318: ; 0x02147318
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
	ldr r0, _02147388 ; =0x020A9C40
	bl FUN_02046314
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147388: .word gRpgWorld
	arm_func_end FUN_ov131_02147318

	arm_func_start FUN_ov131_0214738c
FUN_ov131_0214738c: ; 0x0214738C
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
	ldr r0, _021473FC ; =0x020A9C40
	bl FUN_02046350
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021473FC: .word gRpgWorld
	arm_func_end FUN_ov131_0214738c

	arm_func_start FUN_ov131_02147400
FUN_ov131_02147400: ; 0x02147400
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
	ldr r0, [sp, #4]
	cmp r0, #0
	beq _02147468
	ldr r0, _02147490 ; =g2DAdventureLogic
	b _02147470
_02147468:
	ldr r0, _02147490 ; =g2DAdventureLogic
	mov r1, r5
_02147470:
	ldr r0, [r0]
	bl FUN_ov0_020ccd74
	mov r0, #1
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02147490: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02147400

	arm_func_start FUN_ov131_02147494
FUN_ov131_02147494: ; 0x02147494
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
	ldr r4, _02147524 ; =g2DAdventureLogic
	str r0, [r6, #4]
	ldr r0, [r4]
	bl FUN_ov0_020cccfc
	cmp r0, #0
	beq _02147504
	ldrsb r1, [r6, #0xb]
	mov r0, #1
	strb r0, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r0, [r4]
	bl FUN_ov0_020ccd24
	b _0214750C
_02147504:
	ldr r0, [r4]
	bl FUN_ov0_020ccc70
_0214750C:
	mov r0, #1
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147524: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02147494

	arm_func_start FUN_ov131_02147528
FUN_ov131_02147528: ; 0x02147528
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
	ldr r1, _0214759C ; =g2DAdventureLogic
	add r2, r2, #1
	strb r4, [r6, #0xa]
	strb r2, [r6, #0xb]
	str r0, [r6, #4]
	ldr r0, [r1]
	mov r1, r4
	bl FUN_ov0_020ccd8c
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0214759C: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02147528

	arm_func_start FUN_ov131_021475a0
FUN_ov131_021475a0: ; 0x021475A0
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
	mov r3, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r3, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp, #8]
	ldr r1, [sp]
	cmp r0, #0
	ldr r0, _0214762C ; =g2DAdventureLogic
	ldr r2, [sp, #4]
	ldr r0, [r0]
	moveq r3, r5
	bl FUN_020551a0
	mov r0, #1
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0214762C: .word g2DAdventureLogic
	arm_func_end FUN_ov131_021475a0

	arm_func_start FUN_ov131_02147630
FUN_ov131_02147630: ; 0x02147630
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x1f4
	mov r8, #0
	mov r5, r1
	mov r4, r2
	add r7, sp, #0x174
	mov r9, r0
	mov r0, r7
	mov r1, r8
	mov r2, #0x80
	mov r6, r8
	bl MI_CpuFill8
	mov r0, r9
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r2, #1
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	strb r2, [r5, #0xa]
	add r0, r1, #1
	strb r0, [r5, #0xb]
	ldr r0, [sp, #0x174]
	ldr r1, [sp, #0x178]
	mov r0, r0, lsl #0x10
	cmp r1, #1
	movhi r8, r2
	ldr r5, _021478BC ; =gLogicThink
	mov r7, r0, lsr #0x10
	mov r1, r8
	mov r0, r5
	bl _ZN11CLogicThink11getTeamInfoEi
	movs r9, r0
	beq _021478A4
	add r2, sp, #8
	mov r0, r5
	mov r1, r7
	bl _ZN11CLogicThink12loadTeamDataEtP9STeamData
	cmp r0, #0
	beq _021478A4
	strh r7, [r9, #0x20]
	ldrh r0, [sp, #0x32]
	mov r7, #0
	strh r0, [r9, #0x2a]
	ldrh r0, [sp, #0x30]
	cmp r0, #0
	ldreqh r0, [sp, #0x2e]
	strh r0, [r9, #0x26]
_021476F0:
	mov r0, r7
	bl _Z7GetUniti
	movs r5, r0
	beq _02147764
	bl _ZN4Unit10getTeamIdxEv
	cmp r8, r0
	bne _02147764
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrh r1, [r9, #0x30]
	ldrh r0, [r0, #0x10]
	cmp r1, r0
	bne _02147738
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrh r2, [sp, #0x38]
	mov r1, r6
	bl _Z17UnitSaveSetItemIdP12st_unit_saveit
_02147738:
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrh r1, [r9, #0x32]
	ldrh r0, [r0, #0x10]
	cmp r1, r0
	bne _02147764
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrh r2, [sp, #0x3a]
	mov r1, r6
	bl _Z17UnitSaveSetItemIdP12st_unit_saveit
_02147764:
	add r0, r7, #1
	mov r0, r0, lsl #0x10
	mov r7, r0, asr #0x10
	cmp r7, #0x64
	blt _021476F0
	ldr r0, _021478C0 ; =0x0209A11C
	ldr r5, _021478C4 ; =gUnitMan
	ldr r0, [r0]
	cmp r5, r0
	beq _0214781C
	mov r7, #0
_02147790:
	mov r0, r5
	mov r1, r7
	bl _ZN8CUnitMan7getUnitEi
	movs r10, r0
	beq _02147808
	bl _ZN4Unit10getTeamIdxEv
	cmp r8, r0
	bne _02147808
	mov r0, r10
	bl _ZN4Unit11getSaveDataEv
	ldrh r1, [r9, #0x30]
	ldrh r0, [r0, #0x10]
	cmp r1, r0
	bne _021477DC
	mov r0, r10
	bl _ZN4Unit11getSaveDataEv
	ldrh r2, [sp, #0x38]
	mov r1, r6
	bl _Z17UnitSaveSetItemIdP12st_unit_saveit
_021477DC:
	mov r0, r10
	bl _ZN4Unit11getSaveDataEv
	ldrh r1, [r9, #0x32]
	ldrh r0, [r0, #0x10]
	cmp r1, r0
	bne _02147808
	mov r0, r10
	bl _ZN4Unit11getSaveDataEv
	ldrh r2, [sp, #0x3a]
	mov r1, r6
	bl _Z17UnitSaveSetItemIdP12st_unit_saveit
_02147808:
	add r0, r7, #1
	mov r0, r0, lsl #0x10
	mov r7, r0, asr #0x10
	cmp r7, #0x64
	blt _02147790
_0214781C:
	ldrh r0, [sp, #0x38]
	ldr r6, _021478BC ; =gLogicThink
	mov r7, #0
	strh r0, [r9, #0x30]
	ldrh r0, [sp, #0x3a]
	mov r10, #0
	mov r5, #1
	strh r0, [r9, #0x32]
	ldrh r1, [r9, #0x34]
	ldrh r0, [r9, #0x4a]
	cmp r1, r0
	ldreqh r0, [sp, #0x3c]
	streqh r0, [r9, #0x4a]
	ldrh r0, [sp, #0x3c]
	strh r0, [r9, #0x34]
_02147858:
	mov r0, r10
	bl _Z7GetUniti
	movs r9, r0
	beq _02147890
	bl _ZN4Unit10getTeamIdxEv
	cmp r8, r0
	bne _02147890
	str r7, [sp]
	mov r0, r6
	mov r1, r9
	mov r2, r5
	mov r3, r7
	str r7, [sp, #4]
	bl FUN_0204e79c
_02147890:
	add r0, r10, #1
	mov r0, r0, lsl #0x10
	mov r10, r0, asr #0x10
	cmp r10, #0x64
	blt _02147858
_021478A4:
	cmp r4, #0
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x1f4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_021478BC: .word gLogicThink
_021478C0: .word gActiveUnitMan
_021478C4: .word gUnitMan
	arm_func_end FUN_ov131_02147630

	arm_func_start FUN_ov131_021478c8
FUN_ov131_021478c8: ; 0x021478C8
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
	ldr r0, _02147940 ; =0x020A0B00
	mov r1, r1, lsl #0x18
	mov r1, r1, asr #0x18
	bl _ZN11CLogicThink14SetRpgTitleIdxEP12st_save_usera
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147940: .word gTeamTacticsTable
	arm_func_end FUN_ov131_021478c8

	arm_func_start FUN_ov131_02147944
FUN_ov131_02147944: ; 0x02147944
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02147988
	cmp r0, #0xa
	beq _021479F0
	b _02147A24
_02147988:
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, _02147A60 ; =gLogicThink
	mov r1, r6
	mov r2, #1
	bl FUN_0204de70
	str r0, [r5, #0xc]
	ldr r0, _02147A64 ; =0x020A9C40
	str r6, [r5, #0x10]
	bl FUN_02045900
	ldr r6, _02147A68 ; =g2DAdventureLogic
	mov r7, r0
	ldr r0, [r6]
	bl FUN_ov0_020ccda4
	add r1, r7, #0x364
	mov r3, r0
	add r2, r1, #0x4000
	ldr r0, [r6]
	mov r1, #0x38
	mla r1, r3, r1, r2
	bl FUN_ov0_020ccdbc
	ldr r0, [r6]
	b _02147A2C
_021479F0:
	ldr r0, _02147A68 ; =g2DAdventureLogic
	ldr r0, [r0]
	bl FUN_ov0_020cd11c
	ldr r0, [r8]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_ov131_0214bca4
	tst r0, #0x100
	bne _02147A3C
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	b _02147A34
_02147A24:
	ldr r0, _02147A68 ; =g2DAdventureLogic
	ldr r0, [r0]
_02147A2C:
	bl FUN_ov0_020cd11c
	ldrsb r0, [r5, #0xb]
_02147A34:
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02147A3C:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02147A60: .word gLogicThink
_02147A64: .word gRpgWorld
_02147A68: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02147944

	arm_func_start FUN_ov131_02147a6c
FUN_ov131_02147a6c: ; 0x02147A6C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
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
	mov r6, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r6, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	ldr r0, _02147AF0 ; =g2DAdventureLogic
	movne r4, r6
	ldr r0, [r0]
	mov r1, r4
	bl FUN_02055798
	cmp r5, #0
	strne r6, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02147AF0: .word g2DAdventureLogic
	arm_func_end FUN_ov131_02147a6c

	arm_func_start FUN_ov131_02147af4
FUN_ov131_02147af4: ; 0x02147AF4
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
	arm_func_end FUN_ov131_02147af4

	arm_func_start FUN_ov131_02147b58
FUN_ov131_02147b58: ; 0x02147B58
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
	ldr r1, [sp, #4]
	ldr r0, _02147BE8 ; =gLogicThink
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	bl _ZN11CLogicThink13setRouteMatchEt
	ldr r2, [sp, #4]
	ldr r1, _02147BEC ; =0x020A1740
	ldr r0, _02147BF0 ; =0x020A1640
	strh r2, [r1, #0x7e]
	ldr r1, [sp, #8]
	cmp r5, #0
	strb r1, [r0, #0x180]
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147BE8: .word gLogicThink
_02147BEC: .word gRouteMatchState
_02147BF0: .word gRouteTeamState
	arm_func_end FUN_ov131_02147b58

	arm_func_start FUN_ov131_02147bf4
FUN_ov131_02147bf4: ; 0x02147BF4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r8, r0
	mov r7, r2
	mov r6, #0
	mov r4, r1
	mov r0, r5
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r4
	mov r2, r5
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldr r1, _02147C74 ; =0x0209A454
	str r0, [r4, #4]
	ldr r0, [r1, #4]
	cmp r0, #4
	moveq r0, #1
	movne r0, r6
	tst r0, #0xff
	ldrne r6, _02147C78 ; =0x0209A460
	cmp r7, #0
	strne r6, [r7]
	ldrsb r1, [r4, #0xb]
	mov r0, #1
	strb r0, [r4, #0xa]
	add r1, r1, #1
	strb r1, [r4, #0xb]
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02147C74: .word gSceneParams
_02147C78: .word unk_0209A460
	arm_func_end FUN_ov131_02147bf4

	arm_func_start FUN_ov131_02147c7c
FUN_ov131_02147c7c: ; 0x02147C7C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	mov r5, r2
	add r2, sp, #0
	mov r6, r1
	mov r7, r0
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	mov r4, #1
	add r2, r1, #1
	add r0, r7, #0x294
	mov r1, #8
	strb r2, [r6, #0xb]
	strb r4, [r6, #0xa]
	bl _ZN8CUnitMan4initEt
	add r0, r7, #0x294
	bl FUN_ov16_020efa04
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov131_02147c7c

	arm_func_start FUN_ov131_02147cd8
FUN_ov131_02147cd8: ; 0x02147CD8
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	mov r5, r2
	add r2, sp, #0
	mov r6, r1
	mov r7, r0
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	mov r4, #1
	add r1, r1, #1
	add r0, r7, #0x294
	strb r1, [r6, #0xb]
	strb r4, [r6, #0xa]
	bl _ZN8CUnitMan8finalizeEv
	ldr r0, _02147D30 ; =gUnitMan
	bl FUN_ov16_020efa04
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147D30: .word gUnitMan
	arm_func_end FUN_ov131_02147cd8

	arm_func_start FUN_ov131_02147d34
FUN_ov131_02147d34: ; 0x02147D34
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
	ldr r0, _02147DB4 ; =0x020AEC40
	cmp r4, #0
	strb r2, [r0, #0xbd8]
	movne r0, #1
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02147DB4: .word unk_020AEC40
	arm_func_end FUN_ov131_02147d34

	arm_func_start FUN_ov131_02147db8
FUN_ov131_02147db8: ; 0x02147DB8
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
	cmp r1, #1
	blt _02147E24
	cmp r1, #3
	ldrle r0, _02147E3C ; =0x020A1640
	suble r1, r1, #1
	strleb r1, [r0, #0x22]
_02147E24:
	mov r0, #1
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147E3C: .word gRouteTeamState
	arm_func_end FUN_ov131_02147db8

	arm_func_start FUN_ov131_02147e40
FUN_ov131_02147e40: ; 0x02147E40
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
	mov r2, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	strb r2, [r6, #0xa]
	add r0, r1, #1
	strb r0, [r6, #0xb]
	ldr r1, [sp]
	ldr r0, _02147EB0 ; =0x020A1640
	cmp r5, #0
	strb r1, [r0, #0x23]
	strne r2, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02147EB0: .word gRouteTeamState
	arm_func_end FUN_ov131_02147e40

	arm_func_start FUN_ov131_02147eb4
FUN_ov131_02147eb4: ; 0x02147EB4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x80
	add r5, sp, #0
	mov r7, r0
	mov r8, r2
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
	ldrsb r1, [r6, #0xb]
	mov r7, #1
	strb r7, [r6, #0xa]
	add r1, r1, #1
	strb r1, [r6, #0xb]
	str r0, [r6, #4]
	ldr r0, [sp, #4]
	mov r1, r4
	ldr r5, [sp]
	bl _Z18FindActiveUnitByNoii
	movs r10, r0
	beq _02147F94
	ldr r0, _02147FAC ; =gLogicThink
	mov r1, r4
	bl _ZN11CLogicThink11getTeamInfoEi
	mov r9, #0x6c
	mul r4, r5, r9
	mov r6, r0
	ldr r5, _02147FB0 ; =0x020A1664
	mov r0, r10
	bl _ZN4Unit11getSaveDataEv
	mov r2, r9
	add r1, r5, r4
	bl MI_CpuCopy8
	mov r9, #0
	b _02147F6C
_02147F58:
	mov r1, r7
	mov r2, r9
	add r0, r5, r4
	bl _Z17UnitSaveSetItemIdP12st_unit_saveit
	add r7, r7, #1
_02147F6C:
	cmp r7, #4
	blt _02147F58
	ldrh r2, [r6, #0x30]
	mov r6, #0
	mov r1, r6
	add r0, r5, r4
	bl _Z17UnitSaveSetItemIdP12st_unit_saveit
	mov r1, r6
	add r0, r5, r4
	bl _Z20UnitSaveSetUniformNoP12st_unit_saveh
_02147F94:
	mov r0, #1
	cmp r8, #0
	strne r0, [r8]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02147FAC: .word gLogicThink
_02147FB0: .word unk_020A1664
	arm_func_end FUN_ov131_02147eb4

	arm_func_start FUN_ov131_02147fb4
FUN_ov131_02147fb4: ; 0x02147FB4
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
	cmp r1, #0
	blt _02148020
	cmp r1, #2
	ldrle r0, _02148044 ; =0x020A0640
	strleb r1, [r0, #0xac]
	ble _0214802C
_02148020:
	ldr r0, _02148044 ; =0x020A0640
	mvn r1, #0
	strb r1, [r0, #0xac]
_0214802C:
	mov r0, #1
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148044: .word gGameData
	arm_func_end FUN_ov131_02147fb4

	arm_func_start FUN_ov131_02148048
FUN_ov131_02148048: ; 0x02148048
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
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
	mov r12, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r12, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	ble _021480D4
	cmp r0, #0xc
	bge _021480D4
	ldr r1, _021480E8 ; =0x020A1540
	mov r0, r0, lsl #0x10
	mov r3, r0, lsr #0x10
	ldrh r2, [r1, #0xd0]
	mvn r0, r12, lsl r3
	and r0, r2, r0
	orr r0, r0, r12, lsl r3
	mov r4, r12
	strh r0, [r1, #0xd0]
_021480D4:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_021480E8: .word unk_020A1540
	arm_func_end FUN_ov131_02148048

	arm_func_start FUN_ov131_021480ec
FUN_ov131_021480ec: ; 0x021480EC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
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
	mov r2, #1
	ldrsb r1, [r7, #0xb]
	str r0, [r7, #4]
	strb r2, [r7, #0xa]
	add r0, r1, #1
	strb r0, [r7, #0xb]
	ldr r0, [sp]
	cmp r0, #0
	ble _02148174
	cmp r0, #0xc
	bge _02148174
	ldr r1, _02148188 ; =0x020A1540
	mov r0, r0, lsl #0x10
	ldrh r1, [r1, #0xd0]
	mov r0, r0, lsr #0x10
	mov r0, r1, asr r0
	tst r0, #1
	moveq r2, r4
	mov r4, r2
_02148174:
	cmp r5, #0
	strne r4, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02148188: .word unk_020A1540
	arm_func_end FUN_ov131_021480ec

	arm_func_start FUN_ov131_0214818c
FUN_ov131_0214818c: ; 0x0214818C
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
	ldr r1, _021481F8 ; =0x020A0640
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1, #0x554]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021481F8: .word gGameData
	arm_func_end FUN_ov131_0214818c

	arm_func_start FUN_ov131_021481fc
FUN_ov131_021481fc: ; 0x021481FC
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
	ldr r1, _02148268 ; =0x020A0640
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldr r0, [r1, #0x550]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148268: .word gGameData
	arm_func_end FUN_ov131_021481fc

	arm_func_start FUN_ov131_0214826c
FUN_ov131_0214826c: ; 0x0214826C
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
	ldr r1, _021482D8 ; =0x020AF740
	add r3, r3, #1
	strb r3, [r6, #0xb]
	strb r2, [r6, #0xa]
	str r0, [r6, #4]
	ldrh r0, [r1, #0xd6]
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_021482D8: .word unk_020AF740
	arm_func_end FUN_ov131_0214826c

	arm_func_start FUN_ov131_021482dc
FUN_ov131_021482dc: ; 0x021482DC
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
	ldr r0, _02148358 ; =0x02099F44
	mov r1, r1, lsl #0x10
	ldr r0, [r0]
	mov r1, r1, lsr #0x10
	bl GetUnitScoutEventFlag
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02148358: .word gUtilLogic
	arm_func_end FUN_ov131_021482dc
