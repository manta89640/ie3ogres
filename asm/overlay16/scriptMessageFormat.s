.public ov16_0211798C
.public messageIntegerFormat
.public MI_CpuFill8
.public sprintf
.public STD_GetStringLength
.public STD_CopyString
.public _ZN12CFontManager12getTextWidthEPc
.public STD_ConcatenateString
.public _ZN12CFontManager12getCharWidthEPc
.public gFont12Manager

	.include "/macros/function.inc"
	.text
	arm_func_start _ZN18CSceneScriptThread13formatMessageEP15UScriptVariablePcPhS3_
_ZN18CSceneScriptThread13formatMessageEP15UScriptVariablePcPhS3_: ; 0x02103044
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x44
	ldr r0, _021033D8 ; =0x0211798C
	mov r8, #0
	ldrb r5, [r0]
	ldrb r4, [r0, #1]
	ldrb r0, [r0, #2]
	mov r11, r1
	str r3, [sp, #4]
	strb r0, [sp, #0x12]
	movs r0, r3
	ldr r0, [sp, #0x68]
	str r2, [sp]
	mov r9, r8
	str r8, [sp, #8]
	str r8, [sp, #0xc]
	strb r5, [sp, #0x10]
	strb r4, [sp, #0x11]
	str r0, [sp, #0x68]
	ldr r6, [r11]
	mov r7, #1
	beq _021030B4
	mov r0, r3
	rsb r1, r7, #0x8000
	strh r8, [r0]
	strh r1, [r0, #2]
	add r0, r8, #1
	str r0, [sp, #0xc]
_021030B4:
	ldr r0, [sp, #0x68]
	cmp r0, #0
	beq _021030CC
	mov r1, #0xff
	mov r2, #0x2a0
	bl MI_CpuFill8
_021030CC:
	ldrsb r0, [r6]
	cmp r0, #0
	beq _02103380
	ldrsb r4, [sp, #0x11]
_021030DC:
	cmp r0, #0x25
	bne _021032FC
	add r6, r6, #1
	mov r0, #0
	b _021030FC
_021030F0:
	sub r1, r1, #0x30
	add r0, r0, r1
	add r6, r6, #1
_021030FC:
	ldrsb r1, [r6]
	cmp r1, #0x30
	blt _02103110
	cmp r1, #0x39
	ble _021030F0
_02103110:
	mov r10, #0
	cmp r1, #0x64
	mov r5, r10
	bgt _02103148
	cmp r1, #0x64
	bge _0210316C
	cmp r1, #0x46
	bgt _02103290
	cmp r1, #0x43
	blt _02103290
	beq _021031D8
	cmp r1, #0x46
	beq _02103248
	b _02103290
_02103148:
	cmp r1, #0x73
	bne _02103290
	ldr r0, [r11, r7, lsl #2]
	bl STD_GetStringLength
	mov r5, r0
	ldr r1, [r11, r7, lsl #2]
	add r0, sp, #0x23
	bl STD_CopyString
	b _0210328C
_0210316C:
	ldr r2, [r11, r7, lsl #2]
	ldr r1, _021033DC ; =0x02119C90
	add r0, sp, #0x13
	bl sprintf
	add r0, sp, #0x13
	bl STD_GetStringLength
	mov r5, r0
	cmp r5, #0
	add r7, r7, #1
	ble _021031C4
	ldrsb r0, [sp, #0x10]
	add r1, sp, #0x23
_0210319C:
	add r3, sp, #0x13
	ldrsb r3, [r3, r10]
	strb r0, [r1, r10, lsl #1]
	add r2, r1, r10, lsl #1
	add r3, r4, r3
	add r10, r10, #1
	sub r3, r3, #0x30
	cmp r10, r5
	strb r3, [r2, #1]
	blt _0210319C
_021031C4:
	add r0, sp, #0x23
	mov r1, #0
	strb r1, [r0, r10, lsl #1]
	mov r5, r5, lsl #1
	b _02103290
_021031D8:
	ldr r0, [sp, #0xc]
	cmp r0, #0x10
	bge _02103290
	ldr r0, [sp, #4]
	cmp r0, #0
	beq _02103244
	ldr r0, [sp, #0xc]
	mov r2, r0, lsl #2
	ldr r0, [sp, #4]
	strh r8, [r0, r2]
	ldr r10, [r11, r7, lsl #2]
	tst r10, #0xff000000
	ldreq r1, _021033E0 ; =0x00007FFF
	addeq r0, r0, r2
	beq _02103234
	mov r1, r10, lsr #0x10
	mov r3, r1, lsl #0x1b
	mov r1, r10, lsr #8
	add r0, r0, r2
	and r2, r10, #0x1f
	mov r1, r1, lsl #0x1b
	orr r1, r2, r1, lsr #22
	orr r1, r1, r3, lsr #17
_02103234:
	strh r1, [r0, #2]
	ldr r0, [sp, #0xc]
	add r0, r0, #1
	str r0, [sp, #0xc]
_02103244:
	b _0210328C
_02103248:
	ldr r1, [sp, #0x68]
	cmp r1, #0
	ldrne r1, [sp, #8]
	cmpne r1, #0x10
	bge _0210328C
	mov r2, #0x2a
	mul r2, r1, r2
	ldr r1, [sp, #0x68]
	strh r8, [r1, r2]
	add r2, r1, r2
	strb r0, [r2, #2]
	ldr r1, [r11, r7, lsl #2]
	add r0, r2, #0xa
	bl STD_CopyString
	ldr r0, [sp, #8]
	add r0, r0, #1
	str r0, [sp, #8]
_0210328C:
	add r7, r7, #1
_02103290:
	cmp r5, #0
	beq _02103374
	ldr r0, _021033E4 ; =gFont12Manager
	add r5, sp, #0x23
	ldr r0, [r0]
	mov r1, r5
	bl _ZN12CFontManager12getTextWidthEPc
	ldr r0, [sp]
	mov r10, #0
	mov r1, r5
	strb r10, [r0, r9]
	bl STD_ConcatenateString
	ldr r0, [sp]
	bl STD_GetStringLength
	mov r9, r0
	mov r0, r5
	bl STD_GetStringLength
	cmp r0, #0
	ble _02103374
_021032DC:
	ldrsb r1, [r5, r10]
	add r8, r8, #1
	tst r1, #0x80
	addne r10, r10, #1
	add r10, r10, #1
	cmp r10, r0
	blt _021032DC
	b _02103374
_021032FC:
	cmp r0, #0x5c
	bne _02103328
	ldrsb r0, [r6, #1]!
	cmp r0, #0x66
	beq _02103320
	cmp r0, #0x6e
	moveq r0, #0xa
	streqb r0, [r6]
	b _02103328
_02103320:
	mov r0, #0xc
	strb r0, [r6]
_02103328:
	ldrsb r0, [r6]
	cmp r0, #0xa
	cmpne r0, #0xc
	beq _0210334C
	ldr r0, _021033E4 ; =gFont12Manager
	mov r1, r6
	ldr r0, [r0]
	bl _ZN12CFontManager12getCharWidthEPc
	add r8, r8, #1
_0210334C:
	ldrsb r1, [r6]
	tst r1, #0x80
	ldrne r0, [sp]
	addne r6, r6, #1
	strneb r1, [r0, r9]
	ldrsb r1, [r6]
	ldr r0, [sp]
	addne r9, r9, #1
	strb r1, [r0, r9]
	add r9, r9, #1
_02103374:
	ldrsb r0, [r6, #1]!
	cmp r0, #0
	bne _021030DC
_02103380:
	ldr r0, [sp]
	mov r1, #0
	strb r1, [r0, r9]
	ldr r0, [sp, #0xc]
	cmp r0, #0x10
	addge sp, sp, #0x44
	ldmgefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp, #4]
	cmp r0, #0
	addeq sp, sp, #0x44
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp, #0xc]
	ldr r2, _021033E0 ; =0x00007FFF
	mov r1, r0, lsl #2
	ldr r0, [sp, #4]
	strh r8, [r0, r1]
	mov r1, r0
	ldr r0, [sp, #0xc]
	add r0, r1, r0, lsl #2
	strh r2, [r0, #2]
	add sp, sp, #0x44
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_021033D8: .word ov16_0211798C
_021033DC: .word messageIntegerFormat
_021033E0: .word 0x00007FFF
_021033E4: .word gFont12Manager
	arm_func_end _ZN18CSceneScriptThread13formatMessageEP15UScriptVariablePcPhS3_
