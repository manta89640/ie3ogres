.public MI_CpuFill8
.public _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
.public FUN_02035c98
.public FUN_020362b0
.public FUN_02035db0
.public FUN_02035d64
.public FUN_02035dec
.public FUN_02035e30
.public FUN_02035e74
.public FUN_02035fe4
.public FUN_020361b8
.public FUN_0203620c
.public FUN_02036248
.public FUN_02036590
.public _ZN15CSceneDirection12getBallFlagsEi
.public FUN_0203664c

	.include "/macros/function.inc"
	.text
	arm_func_start FUN_ov16_02104548
FUN_ov16_02104548: ; 0x02104548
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104590
	cmp r0, #1
	beq _021045DC
	cmp r0, #2
	beq _02104608
	b _02104630
_02104590:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	str r2, [r5, #0x10]
	ldr r0, [r7]
	ldr r3, [sp, #8]
	bl FUN_02035c98
	cmp r0, #0
	moveq r0, #1
	streqb r0, [r5, #0xa]
_021045CC:
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _02104630
_021045DC:
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #0x10
	bne _02104630
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_02035db0
	b _021045CC
_02104608:
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #2
	ldrnesb r0, [r5, #0xb]
	movne r1, #1
	strneb r1, [r5, #0xa]
	addne r0, r0, #1
	strneb r0, [r5, #0xb]
_02104630:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104548

	arm_func_start FUN_ov16_02104654
FUN_ov16_02104654: ; 0x02104654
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104694
	cmp r0, #1
	beq _021046CC
	b _021046E0
_02104694:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	str r2, [r5, #0x10]
	ldr r0, [r7]
	bl FUN_02035d64
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_021046CC:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_021046E0:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104654

	arm_func_start FUN_ov16_02104704
FUN_ov16_02104704: ; 0x02104704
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104744
	cmp r0, #1
	beq _02104780
	b _02104794
_02104744:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	str r2, [r5, #0x10]
	ldr r0, [r7]
	ldr r3, [sp, #8]
	bl FUN_02035dec
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104780:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104794:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104704

	arm_func_start FUN_ov16_021047b8
FUN_ov16_021047b8: ; 0x021047B8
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021047F8
	cmp r0, #1
	beq _02104844
	b _02104858
_021047F8:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [sp, #0xc]
	bl FUN_02035e30
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104844:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104858:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_021047b8

	arm_func_start FUN_ov16_0210487c
FUN_ov16_0210487c: ; 0x0210487C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x94
	add r8, sp, #0x14
	mov r7, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r8
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r6, #0xb]
	cmp r0, #0
	beq _021048C0
	cmp r0, #1
	beq _02104928
	b _02104950
_021048C0:
	mov r0, r7
	mov r1, r6
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	ldr r0, [sp, #0x14]
	str r0, [r6, #0xc]
	ldr r0, [sp, #0x18]
	str r0, [r6, #0x10]
	ldr r0, [sp, #0x1c]
	str r0, [sp]
	ldr r0, [sp, #0x20]
	str r0, [sp, #4]
	ldr r0, [sp, #0x24]
	str r0, [sp, #8]
	ldr r0, [sp, #0x28]
	str r0, [sp, #0xc]
	str r4, [sp, #0x10]
	ldr r0, [r7]
	ldr r1, [r6, #0xc]
	ldr r2, [r6, #0x10]
	ldr r3, [sp, #0x2c]
	bl FUN_02035e74
	ldrsb r0, [r6, #0xb]
	add r0, r0, #1
	strb r0, [r6, #0xb]
_02104928:
	ldr r0, [r7]
	ldr r1, [r6, #0xc]
	ldr r2, [r6, #0x10]
	bl FUN_020362b0
	tst r0, #0x100
	ldreqsb r0, [r6, #0xb]
	moveq r1, #1
	streqb r1, [r6, #0xa]
	addeq r0, r0, #1
	streqb r0, [r6, #0xb]
_02104950:
	cmp r5, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	ldrsb r0, [r6, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x94
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov16_0210487c

	arm_func_start FUN_ov16_02104974
FUN_ov16_02104974: ; 0x02104974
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021049B4
	cmp r0, #1
	beq _02104A00
	b _02104A28
_021049B4:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [sp, #0xc]
	bl FUN_02035fe4
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104A00:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #0x200
	ldreqsb r0, [r5, #0xb]
	moveq r1, #1
	streqb r1, [r5, #0xa]
	addeq r0, r0, #1
	streqb r0, [r5, #0xb]
_02104A28:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104974

	arm_func_start FUN_ov16_02104a4c
FUN_ov16_02104a4c: ; 0x02104A4C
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104A8C
	cmp r0, #1
	beq _02104B00
	b _02104B40
_02104A8C:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	beq _02104AB8
	ldr r0, [r6, #0x15c]
	cmp r0, #0
	beq _02104B40
_02104AB8:
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0xc]
	str r0, [r5, #0x14]
	ldr r3, [sp, #0x10]
	str r0, [sp]
	cmp r3, #0
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	beq _02104AF0
	b _02104AF4
_02104AF0:
	ldr r3, [r6, #0x13c]
_02104AF4:
	bl FUN_020361b8
	ldrsb r0, [r5, #0xb]
	b _02104B38
_02104B00:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #0x10
	bne _02104B40
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [r5, #0x14]
	bl FUN_0203620c
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
_02104B38:
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104B40:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104a4c

	arm_func_start FUN_ov16_02104b64
FUN_ov16_02104b64: ; 0x02104B64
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104BA4
	cmp r0, #1
	beq _02104BFC
	b _02104C40
_02104BA4:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	bne _02104C40
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [sp, #0xc]
	bl FUN_02036248
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104BFC:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #4
	bne _02104C2C
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #8
	bne _02104C40
_02104C2C:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104C40:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104b64

	arm_func_start FUN_ov16_02104c64
FUN_ov16_02104c64: ; 0x02104C64
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104CA4
	cmp r0, #1
	beq _02104CE8
	b _02104D2C
_02104CA4:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	bne _02104D2C
	ldr r1, [sp]
	ldrsb r0, [r5, #0xb]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	add r0, r0, #1
	mov r1, #1
	str r2, [r5, #0x10]
	strb r1, [r5, #9]
	strb r0, [r5, #0xb]
_02104CE8:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #4
	bne _02104D18
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #8
	bne _02104D2C
_02104D18:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104D2C:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104c64

	arm_func_start FUN_ov16_02104d50
FUN_ov16_02104d50: ; 0x02104D50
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104D98
	cmp r0, #1
	beq _02104DE8
	cmp r0, #2
	beq _02104E0C
	b _02104E30
_02104D98:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r7, #0x150]
	cmp r0, #0
	beq _02104DC4
	ldr r0, [r7, #0x15c]
	cmp r0, #0
	beq _02104E30
_02104DC4:
	ldr r1, [sp]
	str r1, [r5, #0x10]
	ldr r0, [r7]
	ldr r2, [sp, #4]
	bl FUN_02036590
_02104DD8:
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _02104E30
_02104DE8:
	ldr r0, [r7]
	ldr r1, [r5, #0x10]
	bl _ZN15CSceneDirection12getBallFlagsEi
	tst r0, #0x10
	bne _02104E30
	ldr r0, [r7]
	ldr r1, [r5, #0x10]
	bl FUN_0203664c
	b _02104DD8
_02104E0C:
	ldr r0, [r7]
	ldr r1, [r5, #0x10]
	bl _ZN15CSceneDirection12getBallFlagsEi
	tst r0, #2
	ldrnesb r0, [r5, #0xb]
	movne r1, #1
	strneb r1, [r5, #0xa]
	addne r0, r0, #1
	strneb r0, [r5, #0xb]
_02104E30:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104d50
