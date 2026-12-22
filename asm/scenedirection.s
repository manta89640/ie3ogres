
	.include "/macros/function.inc"
	.include "/include/scenedirection.inc"
.public _ZN15CSceneDirection14findPlayerSlotEii

    .text

	arm_func_start _ZN15CSceneDirection15releaseSprite3DEi
_ZN15CSceneDirection15releaseSprite3DEi: ; 0x02037514
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r5, r0
	add r0, r5, #0xf0
	mov r2, r1
	add r0, r0, #0x2000
	mov r7, #0x3c
	mla r4, r2, r7, r0
	ldrh r0, [r4, #0xe]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r6, _020375B8 ; =g3DSpriteCtrl
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x3ec]
	ldr r3, _020375BC ; =0x0000FFFE
	add r2, r2, #1
	bl FUN_ov16_021172cc
	ldr r0, [r6]
	ldr r1, [r4, #4]
	bl FUN_ov16_02116910
	ldr r0, [r6]
	ldr r1, [r4, #4]
	add r0, r0, #4
	bl _ZN10C3DSprFile7releaseEi
	ldr r0, [r6]
	ldr r1, [r4, #8]
	bl FUN_ov16_02116910
	ldr r0, [r6]
	ldr r1, [r4, #8]
	add r0, r0, #4
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x3ec]
	ldr r0, _020375C0 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7destroyEi
	mov r0, r4
	mov r2, r7
	mov r1, #0
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_020375B8: .word g3DSpriteCtrl
_020375BC: .word 0x0000FFFE
_020375C0: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection15releaseSprite3DEi

	arm_func_start FUN_020375c4
FUN_020375c4: ; 0x020375C4
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	mov r4, #0
_020375D0:
	mov r0, r5
	mov r1, r4
	bl _ZN15CSceneDirection15releaseSprite3DEi
	add r4, r4, #1
	cmp r4, #0x20
	blt _020375D0
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end FUN_020375c4

	arm_func_start _ZN15CSceneDirection13startSprite3DEi
_ZN15CSceneDirection13startSprite3DEi: ; 0x020375EC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	add r0, r7, #0xf0
	mov r6, r1
	add r1, r0, #0x2000
	mov r0, #0x3c
	mla r5, r6, r0, r1
	ldrh r0, [r5, #0xe]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r4, _02037720 ; =g3DSpriteCtrl
	ldr r1, [r5, #4]
	ldr r0, [r4]
	add r0, r0, #4
	bl _ZN10C3DSprFile8isInVramEi
	cmp r0, #0
	bne _02037648
	ldr r0, [r4]
	ldr r1, [r5, #4]
	mov r2, #1
	bl FUN_ov16_021168f8
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
_02037648:
	ldr r4, _02037720 ; =g3DSpriteCtrl
	ldr r1, [r5, #8]
	ldr r0, [r4]
	add r0, r0, #4
	bl _ZN10C3DSprFile8isInVramEi
	cmp r0, #0
	bne _0203767C
	ldr r0, [r4]
	ldr r1, [r5, #8]
	mov r2, #1
	bl FUN_ov16_021168f8
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
_0203767C:
	ldr r0, [r5, #8]
	ldr r4, _02037720 ; =g3DSpriteCtrl
	mov r0, r0, lsl #0x10
	mov r0, r0, lsr #0x10
	str r0, [sp]
	ldr r0, [r5, #4]
	add r1, r7, #0x1000
	mov r3, r0, lsl #0x10
	ldr r0, [r4]
	ldr r1, [r1, #0x3ec]
	add r2, r6, #1
	mov r3, r3, lsr #0x10
	bl FUN_ov16_02117180
	add r1, r7, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3ec]
	ldr r3, _02037724 ; =0x0000FFFE
	add r2, r6, #1
	bl FUN_ov16_021172cc
	mov r3, #0x32
	str r3, [sp]
	add r0, r7, #0x1000
	ldr r1, [r0, #0x3ec]
	ldr r0, [r4]
	add r2, r6, #1
	bl FUN_ov16_0211746c
	ldrh r0, [r5, #0xe]
	tst r0, #0x40
	beq _02037710
	mov r0, #1
	str r0, [sp]
	add r1, r7, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3ec]
	add r2, r6, #1
	mov r3, #0x3000
	bl FUN_ov16_02117284
_02037710:
	ldrh r0, [r5, #0xe]
	orr r0, r0, #2
	strh r0, [r5, #0xe]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02037720: .word g3DSpriteCtrl
_02037724: .word 0x0000FFFE
	arm_func_end _ZN15CSceneDirection13startSprite3DEi

	arm_func_start _ZN15CSceneDirection16getSprite3DFlagsEi
_ZN15CSceneDirection16getSprite3DFlagsEi: ; 0x02037728
	mov r2, #0x3c
	mla r0, r1, r2, r0
	add r0, r0, #0x2000
	ldrh r0, [r0, #0xfe]
	tst r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection16getSprite3DFlagsEi

	arm_func_start _ZN15CSceneDirection14setSprite3DPosEillli
_ZN15CSceneDirection14setSprite3DPosEillli: ; 0x02037744
	stmfd sp!, {r4, r5, lr}
	sub sp, sp, #0xc
	add lr, r0, #0xf0
	mov r12, r1
	add lr, lr, #0x2000
	mov r1, #0x3c
	mla r4, r12, r1, lr
	ldrh lr, [r4, #0xe]
	mov r5, #1
	tst lr, #1
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r4, r5, pc}
	cmp r2, #0
	beq _020377E0
	orr r1, lr, #8
	strh r1, [r4, #0xe]
	cmp r3, #1
	beq _02037798
	cmp r3, #2
	moveq r5, #4
	b _0203779C
_02037798:
	mov r5, #3
_0203779C:
	and r1, r5, #0xff
	str r1, [sp]
	ldr r2, [sp, #0x1c]
	ldr r1, [sp, #0x18]
	str r2, [sp, #4]
	mov r3, r1, lsl #0x10
	mov lr, #1
	ldr r2, _02037810 ; =g3DSpriteCtrl
	str lr, [sp, #8]
	add r1, r0, #0x1000
	ldr r0, [r2]
	ldr r1, [r1, #0x3ec]
	add r2, r12, #1
	mov r3, r3, asr #0x10
	bl FUN_ov16_02117414
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, pc}
_020377E0:
	ldr r1, _02037814 ; =0x0000FFF7
	ldr r2, _02037810 ; =g3DSpriteCtrl
	and r1, lr, r1
	strh r1, [r4, #0xe]
	add r1, r0, #0x1000
	ldr r0, [r2]
	ldr r1, [r1, #0x3ec]
	add r2, r12, #1
	mov r3, #2
	bl FUN_ov16_021172cc
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, pc}
_02037810: .word g3DSpriteCtrl
_02037814: .word 0x0000FFF7
	arm_func_end _ZN15CSceneDirection14setSprite3DPosEillli

	arm_func_start _ZN15CSceneDirection12moveSprite3DEillii
_ZN15CSceneDirection12moveSprite3DEillii: ; 0x02037818
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	add r0, r0, #0xf0
	add r4, r0, #0x2000
	mov r0, #0x3c
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xe]
	ldr r5, [sp, #0x18]
	mov r7, r2
	mov r6, r3
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	cmp r7, #0
	mov r0, r7, lsl #0xc
	ble _02037864
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _02037870
_02037864:
	bl _fflt
	mov r1, #0x3f000000
	bl _fsub
_02037870:
	bl _ffix
	mov r7, r0
	cmp r6, #0
	mov r0, r6, lsl #0xc
	ble _02037898
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _020378A4
_02037898:
	bl _fflt
	mov r1, #0x3f000000
	bl _fsub
_020378A4:
	bl _ffix
	ldrh r1, [r4, #0xe]
	mov r6, r0
	tst r1, #0x40
	ldrne r0, _02037938 ; =0x0209A720
	ldrne r1, [r0, #0xd4]
	ldrne r0, [r0, #0xd8]
	addne r7, r7, r1
	addne r6, r6, r0
	ldr r0, [sp, #0x1c]
	cmp r0, #0
	ldrne r1, [r4, #0x14]
	ldrne r0, [r4, #0x18]
	addne r7, r7, r1
	addne r6, r6, r0
	cmp r5, #0
	streq r7, [r4, #0x14]
	streq r6, [r4, #0x18]
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	strh r5, [r4, #0x10]
	ldr r0, [r4, #0x14]
	mov r1, r5
	sub r0, r7, r0
	str r0, [r4, #0x1c]
	ldr r2, [r4, #0x18]
	sub r2, r6, r2
	str r2, [r4, #0x20]
	bl _s32_div_f
	str r0, [r4, #0x1c]
	ldr r0, [r4, #0x20]
	mov r1, r5
	bl _s32_div_f
	str r0, [r4, #0x20]
	ldrh r0, [r4, #0xe]
	orr r0, r0, #0x10
	strh r0, [r4, #0xe]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02037938: .word gFieldEnvData
	arm_func_end _ZN15CSceneDirection12moveSprite3DEillii

	arm_func_start _ZN15CSceneDirection14rotateSprite3DEitii
_ZN15CSceneDirection14rotateSprite3DEitii: ; 0x0203793C
	stmfd sp!, {r3, r4, r5, lr}
	add r4, r0, #0xf0
	mov r12, r1
	add r4, r4, #0x2000
	mov r1, #0x3c
	mla r4, r12, r1, r4
	ldrh r1, [r4, #0xe]
	mov r5, r3
	tst r1, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r1, [sp, #0x10]
	ldr r3, [r4, #0x24]
	cmp r1, #0
	addne r2, r2, r3
	cmp r5, #0
	bne _020379A4
	ldr lr, _020379C8 ; =g3DSpriteCtrl
	str r2, [r4, #0x24]
	add r1, r0, #0x1000
	mov r3, r2, lsl #0x10
	ldr r0, [lr]
	ldr r1, [r1, #0x3ec]
	add r2, r12, #1
	mov r3, r3, lsr #0x10
	bl FUN_ov16_02117454
	ldmfd sp!, {r3, r4, r5, pc}
_020379A4:
	mov r1, r5
	sub r0, r2, r3
	bl _s32_div_f
	str r0, [r4, #0x28]
	strh r5, [r4, #0x12]
	ldrh r0, [r4, #0xe]
	orr r0, r0, #0x80
	strh r0, [r4, #0xe]
	ldmfd sp!, {r3, r4, r5, pc}
_020379C8: .word g3DSpriteCtrl
	arm_func_end _ZN15CSceneDirection14rotateSprite3DEitii

	arm_func_start FUN_020379cc
FUN_020379cc: ; 0x020379CC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	add r0, r7, #0xf0
	add r4, r0, #0x2000
	mov r5, #0
	b _02037C34
_020379E4:
	ldrh r0, [r4, #0xe]
	tst r0, #1
	beq _02037C2C
	tst r0, #4
	beq _02037A60
	ldr r6, _02037C40 ; =g3DSpriteCtrl
	ldr r1, [r4, #4]
	ldr r0, [r6]
	add r0, r0, #4
	bl _ZN10C3DSprFile11tryFinalizeEi
	ldr r2, [r6]
	mov r6, r0
	ldr r1, [r4, #8]
	add r0, r2, #4
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r6, #0
	cmpeq r0, #0
	ldreqh r2, [r4, #0xe]
	ldreq r1, _02037C44 ; =0x0000FFFB
	andeq r1, r2, r1
	streqh r1, [r4, #0xe]
	mvn r1, #0
	cmp r6, r1
	beq _02037A4C
	cmp r0, r1
	bne _02037C2C
_02037A4C:
	ldrh r1, [r4, #0xe]
	ldr r0, _02037C48 ; =0x0000FFFA
	and r0, r1, r0
	strh r0, [r4, #0xe]
	b _02037C2C
_02037A60:
	tst r0, #2
	beq _02037C2C
	tst r0, #0x20
	beq _02037AF4
	mov r0, #0
	add r1, r7, #0x1000
	b _02037AA0
_02037A7C:
	ldr r3, [r4, #0x30]
	ldr r2, [r4, #0x34]
	add r2, r3, r2
	str r2, [r4, #0x30]
	ldr r2, [r4, #0x2c]
	subs r2, r2, #1
	str r2, [r4, #0x2c]
	beq _02037AAC
	add r0, r0, #1
_02037AA0:
	ldr r2, [r1, #0x3e0]
	cmp r0, r2
	blo _02037A7C
_02037AAC:
	ldr r0, [r4, #0x2c]
	cmp r0, #0
	bne _02037AD0
	ldrh r1, [r4, #0xe]
	ldr r0, _02037C4C ; =0x0000FFDF
	and r0, r1, r0
	strh r0, [r4, #0xe]
	ldr r0, [r4, #0x38]
	str r0, [r4, #0x30]
_02037AD0:
	ldr r2, [r4, #0x30]
	ldr r0, _02037C40 ; =g3DSpriteCtrl
	add r1, r7, #0x1000
	mov r3, r2, asr #0xc
	ldr r0, [r0]
	ldr r1, [r1, #0x3ec]
	add r2, r5, #1
	and r3, r3, #0xff
	bl FUN_ov16_02117304
_02037AF4:
	ldrh r0, [r4, #0xe]
	tst r0, #0x10
	beq _02037B6C
	mov r0, #0
	add r1, r7, #0x1000
	b _02037B48
_02037B0C:
	ldr r3, [r4, #0x14]
	ldr r2, [r4, #0x1c]
	add r2, r3, r2
	str r2, [r4, #0x14]
	ldr r3, [r4, #0x18]
	ldr r2, [r4, #0x20]
	add r2, r3, r2
	str r2, [r4, #0x18]
	ldrh r2, [r4, #0x10]
	sub r2, r2, #1
	mov r2, r2, lsl #0x10
	movs r2, r2, lsr #0x10
	strh r2, [r4, #0x10]
	beq _02037B54
	add r0, r0, #1
_02037B48:
	ldr r2, [r1, #0x3e0]
	cmp r0, r2
	blo _02037B0C
_02037B54:
	ldrh r0, [r4, #0x10]
	cmp r0, #0
	ldreqh r1, [r4, #0xe]
	ldreq r0, _02037C50 ; =0x0000FFEF
	andeq r0, r1, r0
	streqh r0, [r4, #0xe]
_02037B6C:
	ldrh r0, [r4, #0xe]
	tst r0, #0x80
	beq _02037BF8
	mov r0, #0
	add r1, r7, #0x1000
	b _02037BB0
_02037B84:
	ldr r3, [r4, #0x24]
	ldr r2, [r4, #0x28]
	add r2, r3, r2
	str r2, [r4, #0x24]
	ldrh r2, [r4, #0x12]
	sub r2, r2, #1
	mov r2, r2, lsl #0x10
	movs r2, r2, lsr #0x10
	strh r2, [r4, #0x12]
	beq _02037BBC
	add r0, r0, #1
_02037BB0:
	ldr r2, [r1, #0x3e0]
	cmp r0, r2
	blo _02037B84
_02037BBC:
	ldrh r0, [r4, #0x12]
	cmp r0, #0
	ldreqh r1, [r4, #0xe]
	ldreq r0, _02037C54 ; =0x0000FF7F
	andeq r0, r1, r0
	streqh r0, [r4, #0xe]
	ldr r2, [r4, #0x24]
	ldr r0, _02037C40 ; =g3DSpriteCtrl
	mov r3, r2, lsl #0x10
	add r1, r7, #0x1000
	ldr r0, [r0]
	ldr r1, [r1, #0x3ec]
	add r2, r5, #1
	mov r3, r3, lsr #0x10
	bl FUN_ov16_02117454
_02037BF8:
	ldr r0, [r4, #0x18]
	ldr r2, [r4, #0x14]
	mov r0, r0, lsl #4
	mov r1, r0, asr #0x10
	ldr r0, _02037C40 ; =g3DSpriteCtrl
	str r1, [sp]
	add r1, r7, #0x1000
	mov r3, r2, lsl #4
	ldr r0, [r0]
	ldr r1, [r1, #0x3ec]
	add r2, r5, #1
	mov r3, r3, asr #0x10
	bl FUN_ov16_02117390
_02037C2C:
	add r5, r5, #1
	add r4, r4, #0x3c
_02037C34:
	cmp r5, #0x20
	blt _020379E4
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02037C40: .word g3DSpriteCtrl
_02037C44: .word 0x0000FFFB
_02037C48: .word 0x0000FFFA
_02037C4C: .word 0x0000FFDF
_02037C50: .word 0x0000FFEF
_02037C54: .word 0x0000FF7F
	arm_func_end FUN_020379cc

	arm_func_start FUN_02037c58
FUN_02037c58: ; 0x02037C58
	add r1, r0, #0x870
	add r2, r0, #0x170
	add r0, r1, #0x2000
	add r1, r2, #0x3000
	ldr r12, _02037C74 ; =MI_CpuCopy8
	mov r2, #0x900
	bx r12
_02037C74: .word MI_CpuCopy8
	arm_func_end FUN_02037c58

	arm_func_start FUN_02037c78
FUN_02037c78: ; 0x02037C78
	add r1, r0, #0x170
	add r2, r0, #0x870
	add r0, r1, #0x3000
	add r1, r2, #0x2000
	ldr r12, _02037C94 ; =MI_CpuCopy8
	mov r2, #0x900
	bx r12
_02037C94: .word MI_CpuCopy8
	arm_func_end FUN_02037c78

	arm_func_start _ZN15CSceneDirection18loadMapObjectModelEiPKciiiii
_ZN15CSceneDirection18loadMapObjectModelEiPKciiiii: ; 0x02037C98
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x10c
	add r0, r0, #0x870
	add r4, r0, #0x2000
	mov r0, #0x48
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	mov r7, r2
	mov r6, r3
	tst r0, #1
	ldr r5, [sp, #0x128]
	ldr r8, _02037DD4 ; =g3DGameMapObject
	beq _02037D0C
	mov r1, r7
	add r0, r4, #0x30
	bl STD_CompareString
	cmp r0, #0
	bne _02037CF0
	ldr r0, [r4]
	cmp r0, r5
	addeq sp, sp, #0x10c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02037CF0:
	ldr r0, [r8]
	ldr r1, [r4, #4]
	bl FUN_0205f5ec
	mov r0, r4
	mov r1, #0
	mov r2, #0x48
	bl MI_CpuFill8
_02037D0C:
	cmp r5, #0
	ldr r0, [r8]
	bge _02037D28
	add r2, sp, #0xc
	mov r1, r7
	bl FUN_0205e71c
	b _02037D38
_02037D28:
	add r3, sp, #0xc
	mov r1, r7
	mov r2, r5
	bl FUN_0205e674
_02037D38:
	ldr r1, [sp, #0x134]
	str r5, [r4]
	cmp r1, #0
	beq _02037D70
	ldr r0, [r8]
	mov r8, #0
	str r8, [sp]
	mov r1, #1
	str r1, [sp, #4]
	add r1, sp, #0xc
	mov r2, r6
	mov r3, r5
	str r8, [sp, #8]
	b _02037D90
_02037D70:
	mov r0, #0
	stmia sp, {r0, r1}
	mov r0, #1
	str r0, [sp, #8]
	ldr r0, [r8]
	add r1, sp, #0xc
	mov r2, r6
	mov r3, r5
_02037D90:
	bl FUN_0205f214
	str r0, [r4, #4]
	movs r0, r0
	addmi sp, sp, #0x10c
	ldmmifd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldrh r1, [r4, #0xa]
	ldr r0, [sp, #0x12c]
	ldr r2, [sp, #0x130]
	orr r1, r1, #0x11
	strh r1, [r4, #0xa]
	str r0, [r4, #0x28]
	mov r1, r7
	add r0, r4, #0x30
	str r2, [r4, #0x2c]
	bl STD_CopyString
	add sp, sp, #0x10c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02037DD4: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection18loadMapObjectModelEiPKciiiii

	arm_func_start _ZN15CSceneDirection13loadMapObjectEiPKciiii
_ZN15CSceneDirection13loadMapObjectEiPKciiii: ; 0x02037DD8
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x104
	add r0, r0, #0x870
	add r4, r0, #0x2000
	mov r0, #0x48
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	mov r5, r2
	mov r7, r3
	tst r0, #1
	ldr r6, _02037EEC ; =g3DGameMapObject
	beq _02037E48
	mov r1, r5
	add r0, r4, #0x30
	bl STD_CompareString
	cmp r0, #0
	bne _02037E2C
	ldr r0, [r4]
	cmp r0, r7
	addeq sp, sp, #0x104
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
_02037E2C:
	ldr r0, [r6]
	ldr r1, [r4, #4]
	bl FUN_0205f5ec
	mov r0, r4
	mov r1, #0
	mov r2, #0x48
	bl MI_CpuFill8
_02037E48:
	cmp r7, #0
	ldr r0, [r6]
	bge _02037E64
	add r2, sp, #4
	mov r1, r5
	bl FUN_0205e71c
	b _02037E74
_02037E64:
	add r3, sp, #4
	mov r1, r5
	mov r2, r7
	bl FUN_0205e674
_02037E74:
	ldr r0, [sp, #0x120]
	str r7, [r4]
	cmp r0, #0
	mov r2, #0
	ldr r0, [r6]
	add r1, sp, #4
	beq _02037E9C
	str r2, [sp]
	mov r3, #1
	b _02037EA8
_02037E9C:
	mov r6, #1
	mov r3, r2
	str r6, [sp]
_02037EA8:
	bl FUN_0205f26c
	str r0, [r4, #4]
	movs r0, r0
	addmi sp, sp, #0x104
	ldmmifd sp!, {r4, r5, r6, r7, pc}
	ldrh r1, [r4, #0xa]
	ldr r0, [sp, #0x118]
	ldr r2, [sp, #0x11c]
	orr r1, r1, #0x11
	strh r1, [r4, #0xa]
	str r0, [r4, #0x28]
	mov r1, r5
	add r0, r4, #0x30
	str r2, [r4, #0x2c]
	bl STD_CopyString
	add sp, sp, #0x104
	ldmfd sp!, {r4, r5, r6, r7, pc}
_02037EEC: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection13loadMapObjectEiPKciiii

	arm_func_start _ZN15CSceneDirection16releaseMapObjectEi
_ZN15CSceneDirection16releaseMapObjectEi: ; 0x02037EF0
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0x870
	add r0, r0, #0x2000
	mov r4, #0x48
	mla r5, r1, r4, r0
	ldrh r0, [r5, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _02037F34 ; =g3DGameMapObject
	ldr r1, [r5, #4]
	ldr r0, [r0]
	bl FUN_0205f5ec
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_02037F34: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection16releaseMapObjectEi

	arm_func_start FUN_02037f38
FUN_02037f38: ; 0x02037F38
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r9, #0
	add r0, r0, #0x870
	mov r10, r1
	add r7, r0, #0x2000
	mov r11, r9
	mvn r4, #0
	ldr r6, _02037FAC ; =g3DGameMapObject
	mov r5, #0x48
	b _02037FA0
_02037F60:
	mla r8, r9, r5, r7
	ldrh r0, [r8, #0xa]
	tst r0, #1
	beq _02037F9C
	ldr r0, [r8, #0x28]
	cmp r0, r4
	cmpne r0, r10
	bne _02037F9C
	ldr r0, [r6]
	ldr r1, [r8, #4]
	bl FUN_0205f5ec
	mov r0, r8
	mov r1, r11
	mov r2, #0x48
	bl MI_CpuFill8
_02037F9C:
	add r9, r9, #1
_02037FA0:
	cmp r9, #0x20
	blt _02037F60
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02037FAC: .word g3DGameMapObject
	arm_func_end FUN_02037f38

	arm_func_start _ZN15CSceneDirection14startMapObjectEi
_ZN15CSceneDirection14startMapObjectEi: ; 0x02037FB0
	stmfd sp!, {r3, lr}
	add r0, r0, #0x870
	add r2, r0, #0x2000
	mov r0, #0x48
	mla r2, r1, r0, r2
	ldrh r0, [r2, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _02037FE4 ; =g3DGameMapObject
	ldr r1, [r2, #4]
	ldr r0, [r0]
	bl FUN_0205f56c
	ldmfd sp!, {r3, pc}
_02037FE4: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection14startMapObjectEi

	arm_func_start _ZN15CSceneDirection18setMapObjectShadowEii
_ZN15CSceneDirection18setMapObjectShadowEii: ; 0x02037FE8
	stmfd sp!, {r3, lr}
	add r0, r0, #0x870
	add r3, r0, #0x2000
	mov r0, #0x48
	mla r3, r1, r0, r3
	ldrh r0, [r3, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _0203801C ; =g3DGameMapObject
	ldr r1, [r3, #4]
	ldr r0, [r0]
	bl FUN_0205fdf0
	ldmfd sp!, {r3, pc}
_0203801C: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection18setMapObjectShadowEii

	arm_func_start _ZN15CSceneDirection24setMapObjectShadowOffsetEiii
_ZN15CSceneDirection24setMapObjectShadowOffsetEiii: ; 0x02038020
	stmfd sp!, {r3, lr}
	add r0, r0, #0x870
	add r3, r0, #0x2000
	mov r0, #0x48
	mla r3, r1, r0, r3
	ldrh r0, [r3, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _02038054 ; =g3DGameMapObject
	ldr r1, [r3, #4]
	ldr r0, [r0]
	bl FUN_0205fdac
	ldmfd sp!, {r3, pc}
_02038054: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection24setMapObjectShadowOffsetEiii

	arm_func_start _ZN15CSceneDirection15setMapObjectPosEillli
_ZN15CSceneDirection15setMapObjectPosEillli: ; 0x02038058
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x1c
	add r0, r0, #0x870
	add r4, r0, #0x2000
	mov r0, #0x48
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	ldr r5, [sp, #0x34]
	mov r7, r2
	tst r0, #1
	mov r6, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r0, _02038198 ; =g3DGameMapObject
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, #1
	bl FUN_0205f9c0
	ldr r0, [sp, #0x30]
	str r7, [sp, #0x10]
	str r6, [sp, #0x14]
	str r0, [sp, #0x18]
	ldr r0, [r4, #0x28]
	cmp r0, #0
	bge _020380D0
	ldr r0, _0203819C ; =g3DGameMap
	add r1, sp, #0x10
	ldr r0, [r0]
	bl FUN_ov0_020cd234
	str r0, [r4, #0x28]
_020380D0:
	cmp r5, #0
	bne _02038100
	ldr r1, [sp, #0x30]
	ldr r0, _02038198 ; =g3DGameMapObject
	str r1, [sp]
	ldr r0, [r0]
	ldr r1, [r4, #4]
	mov r2, r7
	mov r3, r6
	bl FUN_0205fa48
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_02038100:
	ldr r0, _02038198 ; =g3DGameMapObject
	ldr r2, [r4, #4]
	ldr r1, [r0]
	add r0, sp, #4
	bl FUN_0205fb80
	ldr r1, [sp, #8]
	ldr r0, [sp, #4]
	sub r3, r6, r1
	sub r0, r7, r0
	ldr r2, [sp, #0xc]
	ldr r1, [sp, #0x30]
	str r0, [sp, #0x10]
	sub r2, r1, r2
	str r3, [sp, #0x14]
	mov r1, r5, lsl #0xc
	str r2, [sp, #0x18]
	bl FX_Div
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5, lsl #0xc
	bl FX_Div
	ldr r1, [sp, #0x10]
	str r0, [sp, #0x18]
	str r1, [r4, #0x10]
	ldr r0, [sp, #0x14]
	str r0, [r4, #0x14]
	ldr r0, [sp, #0x18]
	str r0, [r4, #0x18]
	strh r5, [r4, #0xc]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x100
	strh r0, [r4, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_02038198: .word g3DGameMapObject
_0203819C: .word g3DGameMap
	arm_func_end _ZN15CSceneDirection15setMapObjectPosEillli

	arm_func_start _ZN15CSceneDirection15setMapObjectRotEillli
_ZN15CSceneDirection15setMapObjectRotEillli: ; 0x020381A0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x1c
	add r0, r0, #0x870
	add r4, r0, #0x2000
	mov r0, #0x48
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	ldr r6, [sp, #0x40]
	ldr r5, [sp, #0x44]
	tst r0, #1
	mov r8, r2
	mov r7, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	cmp r5, #0
	bne _02038264
	ldr r0, _020383BC ; =0x0B60B60B
	mov r1, #0xb6
	umull r3, r10, r8, r0
	umull lr, r12, r7, r0
	umull r9, r5, r6, r0
	adds r3, r3, #0
	mla r10, r8, r1, r10
	mov r2, r8, asr #0x1f
	mla r10, r2, r0, r10
	adc r2, r10, #0x800
	mov r2, r2, lsl #4
	mla r12, r7, r1, r12
	mla r5, r6, r1, r5
	mov r3, r7, asr #0x1f
	mov r1, r6, asr #0x1f
	mla r12, r3, r0, r12
	adds r3, lr, #0
	adc r3, r12, #0x800
	mla r5, r1, r0, r5
	adds r0, r9, #0
	adc r0, r5, #0x800
	mov r0, r0, lsl #4
	mov r0, r0, lsr #0x10
	str r0, [sp]
	ldr r0, _020383C0 ; =g3DGameMapObject
	mov r3, r3, lsl #4
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, r2, lsr #0x10
	mov r3, r3, lsr #0x10
	bl FUN_0205fab4
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02038264:
	ldr r0, _020383C0 ; =g3DGameMapObject
	ldr r2, [r4, #4]
	ldr r1, [r0]
	add r0, sp, #4
	bl FUN_0205fbfc
	ldr r9, [sp, #4]
	mov r3, #0x1680000
	umull r0, lr, r9, r3
	mov r9, r9, asr #0x1f
	adds r0, r0, #0x80000
	mla lr, r9, r3, lr
	ldr r2, [sp, #8]
	adc lr, lr, #0
	umull r12, r9, r2, r3
	mov r2, r2, asr #0x1f
	mov r0, r0, lsr #0x14
	orr r0, r0, lr, lsl #12
	sub r0, r8, r0
	adds r8, r12, #0x80000
	mla r9, r2, r3, r9
	ldr r1, [sp, #0xc]
	adc r2, r9, #0
	mov r8, r8, lsr #0x14
	orr r8, r8, r2, lsl #12
	sub r2, r7, r8
	umull r8, r7, r1, r3
	mov r1, r1, asr #0x1f
	str r2, [sp, #0x14]
	adds r2, r8, #0x80000
	mla r7, r1, r3, r7
	adc r1, r7, #0
	mov r2, r2, lsr #0x14
	orr r2, r2, r1, lsl #12
	sub r2, r6, r2
	mov r1, r5
	str r0, [sp, #0x10]
	str r2, [sp, #0x18]
	bl _s32_div_f
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5
	bl _s32_div_f
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5
	bl _s32_div_f
	ldr r12, [sp, #0x10]
	ldr r2, _020383BC ; =0x0B60B60B
	ldr r8, [sp, #0x14]
	umull r9, lr, r12, r2
	mov r3, #0xb6
	mla lr, r12, r3, lr
	mov r1, r12, asr #0x1f
	mla lr, r1, r2, lr
	adds r9, r9, #0
	adc r1, lr, #0x800
	mov r1, r1, lsl #4
	mov r1, r1, lsr #0x10
	str r1, [sp, #0x10]
	str r1, [r4, #0x1c]
	umull r12, r1, r8, r2
	mla r1, r8, r3, r1
	mov r7, r8, asr #0x1f
	mla r1, r7, r2, r1
	adds r12, r12, #0
	adc r1, r1, #0x800
	mov r1, r1, lsl #4
	mov r1, r1, lsr #0x10
	str r1, [sp, #0x14]
	str r1, [r4, #0x20]
	umull r7, r1, r0, r2
	mla r1, r0, r3, r1
	mov r6, r0, asr #0x1f
	mla r1, r6, r2, r1
	adds r0, r7, #0
	adc r0, r1, #0x800
	mov r0, r0, lsl #4
	mov r0, r0, lsr #0x10
	str r0, [r4, #0x24]
	strh r5, [r4, #0xe]
	str r0, [sp, #0x18]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x200
	strh r0, [r4, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_020383BC: .word 0x0B60B60B
_020383C0: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection15setMapObjectRotEillli

	arm_func_start _ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc
_ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc: ; 0x020383C4
	stmfd sp!, {r3, r4, r5, lr}
	sub sp, sp, #0x100
	add r0, r0, #0x870
	add r3, r0, #0x2000
	mov r0, #0x48
	mla r5, r1, r0, r3
	ldrh r0, [r5, #0xa]
	tst r0, #1
	addeq sp, sp, #0x100
	ldmeqfd sp!, {r3, r4, r5, pc}
	add r4, sp, #0
	ldr r1, _02038428 ; =0x0208FE10
	mov r0, r4
	bl STD_TSPrintf
	ldr r0, _0203842C ; =g3DGameMapObject
	ldr r1, [r5, #4]
	ldr r0, [r0]
	mov r2, r4
	mov r3, #1
	bl FUN_0205f664
	ldrh r0, [r5, #0xa]
	orr r0, r0, #0x10
	strh r0, [r5, #0xa]
	add sp, sp, #0x100
	ldmfd sp!, {r3, r4, r5, pc}
_02038428: .word unk_0208FE10
_0203842C: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection26loadMapObjectDefaultMotionEiPKc

	arm_func_start _ZN15CSceneDirection19loadMapObjectMotionEiPKcii
_ZN15CSceneDirection19loadMapObjectMotionEiPKcii: ; 0x02038430
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #0x104
	add r0, r0, #0x870
	add r4, r0, #0x2000
	mov r0, #0x48
	mla r6, r1, r0, r4
	ldrh r0, [r6, #0xa]
	tst r0, #1
	addeq sp, sp, #0x104
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	add r5, sp, #4
	ldr r4, _020384A0 ; =g3DGameMapObject
	str r5, [sp]
	mov r1, r2
	mov r2, r3
	ldr r0, [r4]
	ldr r3, [r6]
	bl FUN_0205e6c0
	ldr r0, [r4]
	ldr r1, [r6, #4]
	mov r2, r5
	mov r3, #1
	bl FUN_0205f790
	ldrh r0, [r6, #0xa]
	orr r0, r0, #0x10
	strh r0, [r6, #0xa]
	add sp, sp, #0x104
	ldmfd sp!, {r3, r4, r5, r6, pc}
_020384A0: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection19loadMapObjectMotionEiPKcii

	arm_func_start FUN_020384a4
FUN_020384a4: ; 0x020384A4
	stmfd sp!, {r4, r5, r6, lr}
	sub sp, sp, #0x100
	add r0, r0, #0x870
	add r3, r0, #0x2000
	mov r0, #0x48
	mla r6, r1, r0, r3
	ldrh r0, [r6, #0xa]
	tst r0, #1
	addeq sp, sp, #0x100
	ldmeqfd sp!, {r4, r5, r6, pc}
	add r5, sp, #0
	ldr r1, _02038514 ; =0x0208FE18
	mov r0, r5
	bl STD_TSPrintf
	ldr r4, _02038518 ; =g3DGameMapObject
	ldr r1, [r6, #4]
	ldr r0, [r4]
	mov r2, r5
	mov r3, #0
	bl FUN_0205f664
	ldr r0, [r4]
	ldr r1, [r6, #4]
	bl FUN_0205f56c
	ldrh r0, [r6, #0xa]
	orr r0, r0, #0x10
	strh r0, [r6, #0xa]
	add sp, sp, #0x100
	ldmfd sp!, {r4, r5, r6, pc}
_02038514: .word unk_0208FE18
_02038518: .word g3DGameMapObject
	arm_func_end FUN_020384a4

	arm_func_start _ZN15CSceneDirection25finishMapObjectMotionLoadEii
_ZN15CSceneDirection25finishMapObjectMotionLoadEii: ; 0x0203851C
	stmfd sp!, {r3, lr}
	add r0, r0, #0x870
	add r2, r0, #0x2000
	mov r0, #0x48
	mla r2, r1, r0, r2
	ldrh r0, [r2, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _02038550 ; =g3DGameMapObject
	ldr r1, [r2, #4]
	ldr r0, [r0]
	bl FUN_0205f56c
	ldmfd sp!, {r3, pc}
_02038550: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection25finishMapObjectMotionLoadEii

	arm_func_start _ZN15CSceneDirection17playMapObjectClipEiPKci
_ZN15CSceneDirection17playMapObjectClipEiPKci: ; 0x02038554
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0x870
	add r12, r0, #0x2000
	mov r0, #0x48
	mla r4, r1, r0, r12
	ldrh r0, [r4, #0xa]
	mov r5, r3
	tst r0, #1
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _020385BC ; =g3DGameMapObject
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_0205fc78
	cmp r0, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	cmp r5, #1
	ldreqh r0, [r4, #0xa]
	orreq r0, r0, #4
	streqh r0, [r4, #0xa]
	ldrh r1, [r4, #0xa]
	mov r0, #1
	orr r1, r1, #8
	strh r1, [r4, #0xa]
	ldmfd sp!, {r3, r4, r5, pc}
_020385BC: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection17playMapObjectClipEiPKci

	arm_func_start _ZN15CSceneDirection17getMapObjectFlagsEi
_ZN15CSceneDirection17getMapObjectFlagsEi: ; 0x020385C0
	mov r2, #0x48
	mla r0, r1, r2, r0
	add r0, r0, #0x2800
	ldrh r0, [r0, #0x7a]
	tst r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection17getMapObjectFlagsEi

	arm_func_start _ZN15CSceneDirection15getMapObjectKeyEi
_ZN15CSceneDirection15getMapObjectKeyEi: ; 0x020385DC
	add r0, r0, #0x870
	add r2, r0, #0x2000
	mov r0, #0x48
	mla r2, r1, r0, r2
	ldrh r0, [r2, #0xa]
	tst r0, #1
	ldrne r0, [r2, #4]
	moveq r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection15getMapObjectKeyEi

	arm_func_start FUN_02038600
FUN_02038600: ; 0x02038600
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mov r6, #0
	add r0, r0, #0x870
	mov r9, #0x48
	add r4, r0, #0x2000
	mov r10, r6
	ldr r8, _0203866C ; =g3DGameMapObject
	mov r7, r9
	b _02038660
_02038624:
	mla r5, r6, r7, r4
	ldrh r0, [r5, #0xa]
	tst r0, #1
	beq _0203865C
	ldr r0, [r5, #0x28]
	cmp r0, #0
	bgt _0203865C
	ldr r0, [r8]
	ldr r1, [r5, #4]
	bl FUN_0205f5ec
	mov r0, r5
	mov r1, r10
	mov r2, r9
	bl MI_CpuFill8
_0203865C:
	add r6, r6, #1
_02038660:
	cmp r6, #0x20
	blt _02038624
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0203866C: .word g3DGameMapObject
	arm_func_end FUN_02038600

	arm_func_start FUN_02038670
FUN_02038670: ; 0x02038670
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x38
	mov r8, r0
	add r0, r8, #0x1000
	ldr r5, [r0, #0x3e0]
	ldr r9, _020388AC ; =g3DGameMapObject
	mov r6, #0
	b _0203889C
_02038690:
	add r0, r8, #0x870
	add r1, r0, #0x2000
	mov r0, #0x48
	mla r4, r6, r0, r1
	ldrh r0, [r4, #0xa]
	tst r0, #1
	beq _02038898
	tst r0, #0x10
	beq _020386D4
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_0205f990
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _020388B0 ; =0x0000FFEF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
_020386D4:
	ldr r1, [r4, #4]
	mov r7, #0
	ldr r0, [r9]
	add r2, sp, #4
	str r7, [sp, #4]
	bl FUN_0205e754
	ldr r0, [sp, #4]
	cmp r0, #0
	beq _02038704
	ldrb r0, [r0, #0xc]
	cmp r0, #3
	moveq r7, #1
_02038704:
	cmp r7, #0
	ldrneh r0, [r4, #0xa]
	orrne r0, r0, #2
	strneh r0, [r4, #0xa]
	ldrh r0, [r4, #0xa]
	tst r0, #8
	beq _02038748
	tst r0, #4
	bne _02038748
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_0205fd1c
	cmp r0, #0
	ldrneh r1, [r4, #0xa]
	ldrne r0, _020388B4 ; =0x0000FFF7
	andne r0, r1, r0
	strneh r0, [r4, #0xa]
_02038748:
	ldrh r0, [r4, #0xa]
	tst r0, #0x100
	beq _020387F0
	ldr r1, [r9]
	ldr r2, [r4, #4]
	add r0, sp, #0x14
	bl FUN_0205fb80
	ldr r2, [sp, #0x14]
	ldr r1, [sp, #0x18]
	ldr r0, [sp, #0x1c]
	str r2, [sp, #0x2c]
	str r1, [sp, #0x30]
	str r0, [sp, #0x34]
	mov r7, #0
	add r10, sp, #0x2c
	b _020387B4
_02038788:
	mov r0, r10
	mov r2, r10
	add r1, r4, #0x10
	bl VEC_Add
	ldrh r0, [r4, #0xc]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r4, #0xc]
	beq _020387BC
	add r7, r7, #1
_020387B4:
	cmp r7, r5
	blo _02038788
_020387BC:
	ldr r0, [sp, #0x34]
	str r0, [sp]
	ldr r0, [r9]
	ldr r1, [r4, #4]
	ldr r2, [sp, #0x2c]
	ldr r3, [sp, #0x30]
	bl FUN_0205fa48
	ldrh r0, [r4, #0xc]
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _020388B8 ; =0x0000FEFF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
_020387F0:
	ldrh r0, [r4, #0xa]
	tst r0, #0x200
	beq _02038898
	ldr r1, [r9]
	ldr r2, [r4, #4]
	add r0, sp, #8
	bl FUN_0205fbfc
	ldr r2, [sp, #8]
	ldr r1, [sp, #0xc]
	ldr r0, [sp, #0x10]
	str r2, [sp, #0x20]
	str r1, [sp, #0x24]
	str r0, [sp, #0x28]
	mov r7, #0
	add r10, sp, #0x20
	b _0203885C
_02038830:
	mov r0, r10
	mov r2, r10
	add r1, r4, #0x1c
	bl VEC_Add
	ldrh r0, [r4, #0xe]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r4, #0xe]
	beq _02038864
	add r7, r7, #1
_0203885C:
	cmp r7, r5
	blo _02038830
_02038864:
	ldr r0, [sp, #0x28]
	str r0, [sp]
	ldr r0, [r9]
	ldr r1, [r4, #4]
	ldr r2, [sp, #0x20]
	ldr r3, [sp, #0x24]
	bl FUN_0205fab4
	ldrh r0, [r4, #0xe]
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _020388BC ; =0x0000FDFF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
_02038898:
	add r6, r6, #1
_0203889C:
	cmp r6, #0x20
	blt _02038690
	add sp, sp, #0x38
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_020388AC: .word g3DGameMapObject
_020388B0: .word 0x0000FFEF
_020388B4: .word 0x0000FFF7
_020388B8: .word 0x0000FEFF
_020388BC: .word 0x0000FDFF
	arm_func_end FUN_02038670

	arm_func_start _ZN15CSceneDirection17setMapObjectLayerEii
_ZN15CSceneDirection17setMapObjectLayerEii: ; 0x020388C0
	stmfd sp!, {r3, lr}
	add r0, r0, #0x870
	add r3, r0, #0x2000
	mov r0, #0x48
	mla r3, r1, r0, r3
	ldrh r0, [r3, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _020388F4 ; =g3DGameMapObject
	ldr r1, [r3, #4]
	ldr r0, [r0]
	bl FUN_0205fe64
	ldmfd sp!, {r3, pc}
_020388F4: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection17setMapObjectLayerEii

	arm_func_start FUN_020388f8
FUN_020388f8: ; 0x020388F8
	add r0, r0, #0x870
	add r2, r0, #0x2000
	mov r0, #0x48
	mla r2, r1, r0, r2
	ldrh r1, [r2, #0xa]
	tst r1, #1
	ldrne r0, [r2, #0x2c]
	subeq r0, r0, #0x49
	bx lr
	arm_func_end FUN_020388f8

	arm_func_start _ZN15CSceneDirection14placeMapObjectEillli
_ZN15CSceneDirection14placeMapObjectEillli: ; 0x0203891C
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0x870
	add r3, r0, #0x2000
	mov r0, #0x48
	mla r5, r1, r0, r3
	ldrh r0, [r5, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	cmp r2, #4
	addls pc, pc, r2, lsl #2
	ldmfd sp!, {r3, r4, r5, pc}
_02038948: ; jump table
	ldmfd sp!, {r3, r4, r5, pc} ; case 0
	ldmfd sp!, {r3, r4, r5, pc} ; case 1
	ldmfd sp!, {r3, r4, r5, pc} ; case 2
	ldmfd sp!, {r3, r4, r5, pc} ; case 3
	b _0203895C ; case 4
_0203895C:
	ldr r4, _02038980 ; =g3DGameMapObject
	ldr r1, [r5, #4]
	ldr r0, [r4]
	bl FUN_0205f02c
	ldr r0, [r4]
	ldr r1, [r5, #4]
	mov r2, #1
	bl FUN_0205fe34
	ldmfd sp!, {r3, r4, r5, pc}
_02038980: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection14placeMapObjectEillli

	arm_func_start _ZN15CSceneDirection17setMapObjectScaleEillli
_ZN15CSceneDirection17setMapObjectScaleEillli: ; 0x02038984
	stmfd sp!, {r3, lr}
	add r0, r0, #0x870
	add r12, r0, #0x2000
	mov r0, #0x48
	mla r12, r1, r0, r12
	ldrh r0, [r12, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, [sp, #0xc]
	cmp r0, #0
	ldmnefd sp!, {r3, pc}
	ldr r1, [sp, #8]
	ldr r0, _020389CC ; =g3DGameMapObject
	str r1, [sp]
	ldr r0, [r0]
	ldr r1, [r12, #4]
	bl FUN_0205faf8
	ldmfd sp!, {r3, pc}
_020389CC: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection17setMapObjectScaleEillli

	arm_func_start _ZN15CSceneDirection13moveCameraPosE7VecFx32iii
_ZN15CSceneDirection13moveCameraPosE7VecFx32iii: ; 0x020389D0
	stmfd sp!, {r0, r1, r2, r3}
	stmdb sp!, {lr}
	sub sp, sp, #0xc
	ldr r0, [sp, #0x20]
	ldr r1, [sp, #0x24]
	orr r0, r0, #1
	mov r0, r0, lsl #0x10
	mov r2, r0, lsr #0x10
	mov r0, r1, lsl #0x10
	str r2, [sp]
	mov r0, r0, lsr #0x10
	str r0, [sp, #4]
	ldr r2, [sp, #0x28]
	ldr r0, _02038A2C ; =gCameraCtrl
	str r2, [sp, #8]
	add r1, sp, #0x14
	ldr r0, [r0]
	ldmia r1, {r1, r2, r3}
	bl FUN_ov16_020f794c
	add sp, sp, #0xc
	ldmia sp!, {lr}
	add sp, sp, #0x10
	bx lr
_02038A2C: .word gCameraCtrl
	arm_func_end _ZN15CSceneDirection13moveCameraPosE7VecFx32iii

	arm_func_start _ZN15CSceneDirection16moveCameraTargetE7VecFx32iii
_ZN15CSceneDirection16moveCameraTargetE7VecFx32iii: ; 0x02038A30
	stmfd sp!, {r0, r1, r2, r3}
	stmdb sp!, {lr}
	sub sp, sp, #0xc
	ldr r1, [sp, #0x20]
	ldr r2, [sp, #0x24]
	orr r1, r1, #2
	mov r1, r1, lsl #0x10
	add r0, r0, #0x4000
	mov r3, #0
	strb r3, [r0, #0x254]
	mov r0, r1, lsr #0x10
	mov r2, r2, lsl #0x10
	str r0, [sp]
	mov r0, r2, lsr #0x10
	str r0, [sp, #4]
	ldr r2, [sp, #0x28]
	ldr r0, _02038A98 ; =gCameraCtrl
	str r2, [sp, #8]
	add r1, sp, #0x14
	ldr r0, [r0]
	ldmia r1, {r1, r2, r3}
	bl _ZN11CCameraCtrl9setTargetE7VecFx32iil
	add sp, sp, #0xc
	ldmia sp!, {lr}
	add sp, sp, #0x10
	bx lr
_02038A98: .word gCameraCtrl
	arm_func_end _ZN15CSceneDirection16moveCameraTargetE7VecFx32iii

	arm_func_start _ZN15CSceneDirection12rotateCameraE7VecFx32iii
_ZN15CSceneDirection12rotateCameraE7VecFx32iii: ; 0x02038A9C
	stmfd sp!, {r0, r1, r2, r3}
	stmdb sp!, {lr}
	sub sp, sp, #0xc
	ldr r0, [sp, #0x20]
	ldr r1, [sp, #0x24]
	orr r0, r0, #4
	mov r0, r0, lsl #0x10
	mov r2, r0, lsr #0x10
	mov r0, r1, lsl #0x10
	str r2, [sp]
	mov r0, r0, lsr #0x10
	str r0, [sp, #4]
	ldr r2, [sp, #0x28]
	ldr r0, _02038AF8 ; =gCameraCtrl
	str r2, [sp, #8]
	add r1, sp, #0x14
	ldr r0, [r0]
	ldmia r1, {r1, r2, r3}
	bl _ZN11CCameraCtrl11setRotationE7VecFx32iil
	add sp, sp, #0xc
	ldmia sp!, {lr}
	add sp, sp, #0x10
	bx lr
_02038AF8: .word gCameraCtrl
	arm_func_end _ZN15CSceneDirection12rotateCameraE7VecFx32iii

	arm_func_start _ZN15CSceneDirection17setCameraDistanceEliii
_ZN15CSceneDirection17setCameraDistanceEliii: ; 0x02038AFC
	stmfd sp!, {r3, lr}
	ldr r12, [sp, #8]
	ldr r0, _02038B2C ; =gCameraCtrl
	str r12, [sp]
	orr r2, r2, #4
	mov r2, r2, lsl #0x10
	mov r3, r3, lsl #0x10
	ldr r0, [r0]
	mov r2, r2, lsr #0x10
	mov r3, r3, lsr #0x10
	bl _ZN11CCameraCtrl11setDistanceEliil
	ldmfd sp!, {r3, pc}
_02038B2C: .word gCameraCtrl
	arm_func_end _ZN15CSceneDirection17setCameraDistanceEliii

	arm_func_start _ZN15CSceneDirection18moveCameraTargetToEllliii
_ZN15CSceneDirection18moveCameraTargetToEllliii: ; 0x02038B30
	stmfd sp!, {r4, lr}
	cmp r1, #0
	mov r1, r2
	mov r4, r0
	mov r2, r3
	beq _02038B5C
	bl _ZN15CSceneDirection14findPlayerSlotEii
	add r1, r4, #0x4000
	str r0, [r1, #0x250]
	mov r12, #2
	b _02038B6C
_02038B5C:
	bl _ZN15CSceneDirection18findAdventureActorEii ; may be ov132 ; ov131(Mica)
	add r1, r4, #0x4000
	str r0, [r1, #0x250]
	mov r12, #1
_02038B6C:
	add r0, r4, #0x4000
	ldr r1, [r0, #0x250]
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	ldr r3, [sp, #0xc]
	ldr r2, [sp, #8]
	ldr r1, [sp, #0x10]
	strb r12, [r0, #0x254]
	strb r3, [r0, #0x256]
	strb r2, [r0, #0x255]
	str r1, [r0, #0x258]
	ldmfd sp!, {r4, pc}
	arm_func_end _ZN15CSceneDirection18moveCameraTargetToEllliii

	arm_func_start _ZN15CSceneDirection13restoreCameraEv
_ZN15CSceneDirection13restoreCameraEv: ; 0x02038B9C
	add r0, r0, #0x4000
	mov r1, #0
	strb r1, [r0, #0x254]
	bx lr
	arm_func_end _ZN15CSceneDirection13restoreCameraEv

	arm_func_start FUN_02038bac
FUN_02038bac: ; 0x02038BAC
	stmfd sp!, {r4, r5, lr}
	sub sp, sp, #0x24
	ldr r1, _02038CD0 ; =gCameraCtrl
	mov r5, r0
	ldr r0, [r1]
	bl FUN_ov16_020f7c24
	mov r4, r0
	add r0, r5, #0x4200
	ldrsb r0, [r0, #0x54]
	ldr r3, [r4]
	ldr r2, [r4, #4]
	ldr r1, [r4, #8]
	str r3, [sp, #0x18]
	str r2, [sp, #0x1c]
	str r1, [sp, #0x20]
	cmp r0, #0
	addeq sp, sp, #0x24
	ldmeqfd sp!, {r4, r5, pc}
	cmp r0, #1
	beq _02038C08
	cmp r0, #2
	beq _02038C38
	b _02038C6C
_02038C08:
	add r0, r5, #0x4000
	ldr r1, [r0, #0x250]
	ldr r0, _02038CD4 ; =g2DAdventureLogic
	ldr r1, [r1, #4]
	ldr r0, [r0]
	bl _ZN17C2DAdventureLogic12getActorByIdEi
	cmp r0, #0
	beq _02038C6C
	ldr r2, [r0, #0x84]
	ldr r1, [r0, #0x88]
	ldr r0, [r0, #0x8c]
	b _02038C60
_02038C38:
	add r0, r5, #0x4000
	ldr r1, [r0, #0x250]
	ldr r0, _02038CD8 ; =g3DGameChar
	ldr r2, [r1, #4]
	ldr r1, [r0]
	add r0, sp, #0xc
	bl FUN_0205afb4
	ldr r2, [sp, #0xc]
	ldr r1, [sp, #0x10]
	ldr r0, [sp, #0x14]
_02038C60:
	str r2, [sp, #0x18]
	str r1, [sp, #0x1c]
	str r0, [sp, #0x20]
_02038C6C:
	ldr r1, [r4]
	ldr r0, [sp, #0x18]
	cmp r1, r0
	ldreq r1, [r4, #4]
	ldreq r0, [sp, #0x1c]
	cmpeq r1, r0
	ldreq r1, [r4, #8]
	ldreq r0, [sp, #0x20]
	cmpeq r1, r0
	addeq sp, sp, #0x24
	ldmeqfd sp!, {r4, r5, pc}
	add r0, r5, #0x4200
	ldrsb r2, [r0, #0x55]
	add r4, r5, #0x4000
	add r1, sp, #0x18
	str r2, [sp]
	ldrsb r12, [r0, #0x56]
	mov r0, r5
	ldmia r1, {r1, r2, r3}
	str r12, [sp, #4]
	ldr r4, [r4, #0x258]
	str r4, [sp, #8]
	bl _ZN15CSceneDirection16moveCameraTargetE7VecFx32iii
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, pc}
_02038CD0: .word gCameraCtrl
_02038CD4: .word g2DAdventureLogic
_02038CD8: .word g3DGameChar
	arm_func_end FUN_02038bac

	arm_func_start _ZN15CSceneDirection15loadMagicCameraEi
_ZN15CSceneDirection15loadMagicCameraEi: ; 0x02038CDC
	ldr r0, _02038CF0 ; =g3DMagicCamera
	ldr r12, _02038CF4 ; =FUN_020529d8
	ldr r0, [r0]
	mov r2, #1
	bx r12
_02038CF0: .word g3DMagicCamera
_02038CF4: .word FUN_020529d8
	arm_func_end _ZN15CSceneDirection15loadMagicCameraEi

	arm_func_start _ZN15CSceneDirection19isMagicCameraLoadedEv
_ZN15CSceneDirection19isMagicCameraLoadedEv: ; 0x02038CF8
	stmfd sp!, {r4, lr}
	ldr r4, _02038D24 ; =g3DMagicCamera
	ldr r0, [r4]
	bl FUN_02052b20
	cmp r0, #0
	movne r0, #0
	ldmnefd sp!, {r4, pc}
	ldr r0, [r4]
	bl FUN_02052c70
	mov r0, #1
	ldmfd sp!, {r4, pc}
_02038D24: .word g3DMagicCamera
	arm_func_end _ZN15CSceneDirection19isMagicCameraLoadedEv

	arm_func_start _ZN15CSceneDirection19playMagicCameraClipEPKc
_ZN15CSceneDirection19playMagicCameraClipEPKc: ; 0x02038D28
	stmfd sp!, {r3, r4, r5, lr}
	ldr r4, _02038D54 ; =g3DMagicCamera
	mov r5, r1
	ldr r0, [r4]
	bl FUN_0205302c
	ldr r0, [r4]
	mov r1, r5
	bl FUN_02053080
	ldr r0, [r4]
	bl FUN_020530a0
	ldmfd sp!, {r3, r4, r5, pc}
_02038D54: .word g3DMagicCamera
	arm_func_end _ZN15CSceneDirection19playMagicCameraClipEPKc

	arm_func_start _ZN15CSceneDirection21isMagicCameraClipDoneEv
_ZN15CSceneDirection21isMagicCameraClipDoneEv: ; 0x02038D58
	ldr r0, _02038D68 ; =g3DMagicCamera
	ldr r12, _02038D6C ; =FUN_020530e0
	ldr r0, [r0]
	bx r12
_02038D68: .word g3DMagicCamera
_02038D6C: .word FUN_020530e0
	arm_func_end _ZN15CSceneDirection21isMagicCameraClipDoneEv

	arm_func_start _ZN15CSceneDirection24calcCameraSequenceFramesEiPPKc
_ZN15CSceneDirection24calcCameraSequenceFramesEiPPKc: ; 0x02038D70
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	ldr r0, _02038DE8 ; =g3DMagicCamera
	mov r5, r1
	ldr r0, [r0]
	mov r4, r2
	adds r6, r0, #0x22c
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	mov r7, #0
	mov r8, r7
	b _02038DD8
_02038D9C:
	ldr r1, [r4, r8, lsl #2]
	mov r0, r6
	bl FUN_ov16_020fb110
	mov r1, r0
	mov r0, r6
	bl FUN_ov16_020fb050
	cmp r0, #0
	beq _02038DD4
	ldr r3, [r0, #0x10]
	ldr r2, [r0, #0xc]
	ldr r1, [r0, #0x14]
	sub r0, r3, r2
	bl FX_Div
	add r7, r7, r0, asr #12
_02038DD4:
	add r8, r8, #1
_02038DD8:
	cmp r8, r5
	blt _02038D9C
	mov r0, r7
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02038DE8: .word g3DMagicCamera
	arm_func_end _ZN15CSceneDirection24calcCameraSequenceFramesEiPPKc

	arm_func_start _ZN15CSceneDirection18loadGoalScoreboardEv
_ZN15CSceneDirection18loadGoalScoreboardEv: ; 0x02038DEC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x18
	ldr r1, _02038F38 ; =0x0208FC20
	ldr r4, _02038F3C ; =g3DPlaneCtrl
	mov r6, r0
	mov r5, #0
	ldr r2, [r1]
	ldr r0, [r4]
	mov r8, #5
	str r5, [sp]
	str r5, [sp, #4]
	str r5, [sp, #8]
	str r5, [sp, #0xc]
	mov r1, r8
	mov r3, r5
	str r5, [sp, #0x10]
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	mov r1, r0
	add r0, r6, #0x1000
	str r1, [r0, #0x350]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r5
	bl _ZN10C3DSprFile10loadToVramEihi
	mov r7, #1
	ldr r0, [r4]
	mov r1, r8
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6createEib
	mov r1, r0
	add r0, r6, #0x1000
	ldr r2, [r0, #0x350]
	str r1, [r0, #0x35c]
	ldr r0, [r4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	add r1, r6, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, #0x64
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	add r1, r6, #0x1000
	mov r3, r7
	mov r7, #2
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	add r1, r6, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r6, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x35c]
	mov r2, #0x30
	mov r3, #0x60
	bl _ZN12C3DPlaneCtrl6setPosEiss
	add r7, r6, #0x1000
	mov r8, r5
	b _02038F04
_02038EE4:
	str r8, [sp]
	mov r3, r5, lsl #0x15
	ldr r0, [r4]
	ldr r1, [r7, #0x35c]
	add r2, r5, #1
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r5, r5, #1
_02038F04:
	cmp r5, #5
	blt _02038EE4
	mov r1, #0
	ldr r0, _02038F3C ; =g3DPlaneCtrl
	str r1, [sp]
	add r1, r6, #0x1000
	ldr r0, [r0]
	ldr r1, [r1, #0x35c]
	mov r2, #3
	mov r3, #0xb
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add sp, sp, #0x18
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02038F38: .word unk_0208FC20
_02038F3C: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection18loadGoalScoreboardEv

	arm_func_start FUN_02038f40
FUN_02038f40: ; 0x02038F40
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r7, r0
	ldr r5, _020390A0 ; =g3DPlaneCtrl
	add r1, r7, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x35c]
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	mov r10, #0
	add r4, r7, #0x1000
	mov r6, r10
	b _02038F94
_02038F74:
	str r6, [sp]
	mov r3, r10, lsl #0x15
	ldr r0, [r5]
	ldr r1, [r4, #0x35c]
	add r2, r10, #1
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r10, r10, #1
_02038F94:
	cmp r10, #5
	blt _02038F74
	mov r10, #0
	add r4, r7, #0x1000
	mov r8, r10
	ldr r7, _020390A4 ; 0x02099EF0
	ldr r6, _020390A0 ; =g3DPlaneCtrl
	ldr r5, _020390A8 ; =0x66666667
	mov r11, #0xa
	b _02039094
_02038FBC:
	ldr r0, [r7]
	bl _ZN9CUtilGame22isPenaltyShootoutPhaseEv
	cmp r0, #0
	ldr r0, [r7]
	mov r1, r10
	bne _02038FDC
	bl _ZN9CUtilGame12getTeamScoreEi
	b _02038FE0
_02038FDC:
	bl _ZN9CUtilGame14getTeamPkScoreEi
_02038FE0:
	mov r9, r0
	cmp r9, #0x63
	movgt r9, #0x63
	smull r1, r3, r5, r9
	str r8, [sp]
	mov r0, r9, lsr #0x1f
	add r3, r0, r3, asr #2
	add r2, r10, r10, lsl #1
	ldr r0, [r6]
	ldr r1, [r4, #0x35c]
	add r2, r2, #1
	add r3, r3, #1
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	smull r12, r3, r5, r9
	str r8, [sp]
	mov r12, r9, lsr #0x1f
	add r3, r12, r3, asr #2
	smull r3, r12, r11, r3
	add r2, r10, r10, lsl #1
	sub r3, r9, r3
	ldr r0, [r6]
	ldr r1, [r4, #0x35c]
	add r2, r2, #2
	add r3, r3, #1
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	cmp r9, #0xa
	bge _02039090
	add r2, r10, r10, lsl #1
	ldr r0, [r6]
	ldr r1, [r4, #0x35c]
	mov r3, #2
	add r2, r2, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	mov r3, #0x60
	str r8, [sp]
	mul r3, r10, r3
	add r3, r3, #0x10
	add r2, r10, r10, lsl #1
	mov r3, r3, lsl #0x10
	ldr r0, [r6]
	ldr r1, [r4, #0x35c]
	add r2, r2, #2
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
_02039090:
	add r10, r10, #1
_02039094:
	cmp r10, #2
	blt _02038FBC
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020390A0: .word g3DPlaneCtrl
_020390A4: .word gUtilGame
_020390A8: .word 0x66666667
	arm_func_end FUN_02038f40

	arm_func_start _ZN15CSceneDirection18showGoalScoreboardEv
_ZN15CSceneDirection18showGoalScoreboardEv: ; 0x020390AC
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r0, r4, #0x1000
	ldr r1, [r0, #0x35c]
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	ldr r0, _020390E4 ; =g3DPlaneCtrl
	mov r2, #2
	ldr r0, [r0]
	mov r3, #1
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	mov r0, r4
	bl FUN_02038f40
	ldmfd sp!, {r4, pc}
_020390E4: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection18showGoalScoreboardEv

	arm_func_start _ZN15CSceneDirection20updateGoalScoreboardEv
_ZN15CSceneDirection20updateGoalScoreboardEv: ; 0x020390E8
	stmfd sp!, {r4, lr}
	ldr r1, _02039120 ; 0x02099EF0
	mov r4, r0
	ldr r0, [r1]
	cmp r0, #0
	beq _02039104
	bl _ZN9CUtilGame17updatePkTurnStateEv
_02039104:
	add r0, r4, #0x1000
	ldr r0, [r0, #0x35c]
	cmp r0, #0
	ldmeqfd sp!, {r4, pc}
	mov r0, r4
	bl FUN_02038f40
	ldmfd sp!, {r4, pc}
_02039120: .word gUtilGame
	arm_func_end _ZN15CSceneDirection20updateGoalScoreboardEv

	arm_func_start _ZN15CSceneDirection21releaseGoalScoreboardEv
_ZN15CSceneDirection21releaseGoalScoreboardEv: ; 0x02039124
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	add r0, r5, #0x1000
	ldr r1, [r0, #0x35c]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _020391A4 ; =g3DPlaneCtrl
	mov r2, #2
	ldr r0, [r4]
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r0, r5, #0x1000
	ldr r1, [r0, #0x350]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x350]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x350]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	ldr r0, [r4]
	add r1, r5, #0x1000
	ldr r1, [r1, #0x35c]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r0, r5, #0x348
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x1c
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_020391A4: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection21releaseGoalScoreboardEv

	arm_func_start _ZN15CSceneDirection14loadEncountHudEv
_ZN15CSceneDirection14loadEncountHudEv: ; 0x020391A8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x90
	mov r10, r0
	ldr r0, _0203956C ; =gLogicThink
	mov r1, #0
	bl _ZN11CLogicThink11getTeamInfoEi
	ldr r1, _02039570 ; =0x020A0640
	mov r4, r0
	ldrb r0, [r1, #0x1a]
	cmp r0, #0
	bne _020391E0
	bl _Z16IsLocalLinkMatchv
	cmp r0, #0
	beq _02039200
_020391E0:
	bl _Z14GetUserTeamIdxv
	cmp r0, #0
	add r0, sp, #0x10
	bne _020391F8
	ldr r1, _02039574 ; =0x0208FE24
	b _02039214
_020391F8:
	ldr r1, _02039578 ; =0x0208FE38
	b _02039214
_02039200:
	ldrh r2, [r4, #0x2a]
	ldr r1, _0203957C ; =0x0208FE4C
	add r0, sp, #0x10
	cmp r2, #0
	ldreqh r2, [r4, #0x20]
_02039214:
	bl STD_TSPrintf
	ldr r0, _0203956C ; =gLogicThink
	mov r1, #1
	bl _ZN11CLogicThink11getTeamInfoEi
	ldr r1, _02039570 ; =0x020A0640
	mov r4, r0
	ldrb r0, [r1, #0x1a]
	cmp r0, #0
	bne _02039244
	bl _Z16IsLocalLinkMatchv
	cmp r0, #0
	beq _02039264
_02039244:
	bl _Z14GetUserTeamIdxv
	cmp r0, #0
	add r0, sp, #0x50
	bne _0203925C
	ldr r1, _02039580 ; =0x0208FE5C
	b _02039278
_0203925C:
	ldr r1, _02039584 ; =0x0208FE70
	b _02039278
_02039264:
	ldrh r2, [r4, #0x2a]
	ldr r1, _02039588 ; =0x0208FE84
	add r0, sp, #0x50
	cmp r2, #0
	ldreqh r2, [r4, #0x20]
_02039278:
	bl STD_TSPrintf
	ldr r4, _0203958C ; =0x0209A200
	ldr r5, _02039590 ; =g3DPlaneCtrl
	ldr r2, [r4, #0x18]
	ldr r0, [r5]
	mov r9, #0
	str r9, [sp]
	mov r6, #5
	str r9, [sp, #4]
	add r3, sp, #0x10
	mov r1, r6
	str r9, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	add r1, r10, #0x1000
	str r0, [r1, #0x334]
	ldr r2, [r4, #0x18]
	ldr r0, [r5]
	add r3, sp, #0x50
	str r9, [sp]
	str r9, [sp, #4]
	mov r1, r6
	str r9, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	add r1, r10, #0x1000
	str r0, [r1, #0x338]
	ldr r2, [r4]
	ldr r0, [r5]
	ldr r3, _02039594 ; =0x0208FE94
	str r9, [sp]
	str r9, [sp, #4]
	mov r1, r6
	str r9, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	add r1, r10, #0x1000
	str r0, [r1, #0x33c]
	ldr r1, [r1, #0x334]
	ldr r0, [r5]
	mov r2, r9
	mov r3, r9
	bl _ZN10C3DSprFile10loadToVramEihi
	add r0, r10, #0x1000
	ldr r1, [r0, #0x338]
	ldr r0, [r5]
	mov r2, r9
	mov r3, r9
	bl _ZN10C3DSprFile10loadToVramEihi
	add r0, r10, #0x1000
	ldr r1, [r0, #0x33c]
	ldr r0, [r5]
	mov r2, r9
	mov r3, r9
	bl _ZN10C3DSprFile10loadToVramEihi
	mvn r11, #7
	sub r0, r11, #0x10
	str r0, [sp, #0xc]
	add r4, r10, #0x1000
	mov r8, #1
	mov r7, r9
	mov r6, #0xe
	b _02039544
_02039368:
	ldr r0, [r5]
	mov r1, #4
	mov r2, r8
	bl _ZN12C3DPlaneCtrl6createEib
	mov r1, r0
	add r0, r10, r9, lsl #2
	add r0, r0, #0x1000
	str r1, [r0, #0x340]
	ldr r2, [r4, #0x33c]
	ldr r0, [r5]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, r7
	mov r3, r7
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, #0x63
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	add r1, r10, r9, lsl #2
	str r6, [sp]
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, #2
	mov r3, #9
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r1, r10, r9, lsl #2
	str r6, [sp]
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, #3
	mov r3, r11
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r1, r10, r9, lsl #2
	str r6, [sp]
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	ldr r3, [sp, #0xc]
	mov r2, #4
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r1, r10, r9, lsl #2
	add r2, r1, #0x1000
	ldr r3, [r2, #0x334]
	ldr r1, [r2, #0x340]
	ldr r0, [r5]
	mov r2, r8
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	add r1, r10, r9, lsl #2
	str r7, [sp]
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, r8
	mov r3, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add r1, r10, r9, lsl #2
	str r7, [sp]
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, r8
	mov r3, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, r8
	mov r3, #0x64
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	str r7, [sp]
	add r1, r10, r9, lsl #2
	tst r9, #1
	ldr r0, [r5]
	add r1, r1, #0x1000
	bne _020394D0
	ldr r1, [r1, #0x340]
	mov r2, r8
	mov r3, #0x28
	b _020394DC
_020394D0:
	ldr r1, [r1, #0x340]
	mov r2, r8
	mov r3, #0x3c
_020394DC:
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x340]
	mov r2, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	tst r9, #1
	ldr r0, [r5]
	mov r3, #0x80
	ldr r1, [r1, #0x340]
	bne _02039538
	mov r2, #0x20
	b _0203953C
_02039538:
	mov r2, #0xe0
_0203953C:
	bl _ZN12C3DPlaneCtrl6setPosEiss
	add r9, r9, #1
_02039544:
	cmp r9, #2
	blt _02039368
	add r0, r10, #0x1000
	ldr r1, [r0, #0x32c]
	mov r2, #0x14
	add r1, r1, #1
	str r2, [r0, #0x330]
	str r1, [r0, #0x32c]
	add sp, sp, #0x90
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203956C: .word gLogicThink
_02039570: .word gGameData
_02039574: .word unk_0208FE24
_02039578: .word unk_0208FE38
_0203957C: .word unk_0208FE4C
_02039580: .word unk_0208FE5C
_02039584: .word unk_0208FE70
_02039588: .word unk_0208FE84
_0203958C: .word gSceneArchives
_02039590: .word g3DPlaneCtrl
_02039594: .word unk_0208FE94
	arm_func_end _ZN15CSceneDirection14loadEncountHudEv

	arm_func_start _ZN15CSceneDirection18showEncounterPowerEi
_ZN15CSceneDirection18showEncounterPowerEi: ; 0x02039598
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x14
	ldr r2, _02039744 ; 0x02099EF0
	mov r3, #0
	str r0, [sp, #4]
	ldr r0, [r2]
	str r1, [sp, #8]
	str r3, [sp, #0x10]
	str r3, [sp, #0xc]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	movs r4, r0
	beq _02039604
	ldrsb r0, [r4, #4]
	bl _Z14GetUnitTeamIdxi
	cmp r0, #0
	mov r0, r4
	bne _020395F0
	bl _ZN13EncountRecord16getAttackerPowerEv
	str r0, [sp, #0xc]
	mov r0, r4
	bl _ZN13EncountRecord16getDefenderPowerEv
	b _02039600
_020395F0:
	bl _ZN13EncountRecord16getDefenderPowerEv
	str r0, [sp, #0xc]
	mov r0, r4
	bl _ZN13EncountRecord16getAttackerPowerEv
_02039600:
	str r0, [sp, #0x10]
_02039604:
	mov r7, #0
	b _020396F0
_0203960C:
	ldr r0, [sp, #4]
	ldr r10, _02039748 ; =g3DPlaneCtrl
	add r0, r0, r7, lsl #2
	add r1, r0, #0x1000
	ldr r0, [r10]
	ldr r1, [r1, #0x340]
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	ldr r0, [sp, #4]
	mov r6, #0
	add r0, r0, r7, lsl #2
	add r9, r0, #0x1000
	add r5, sp, #0xc
	mov r4, r6
	ldr r8, _0203974C ; =0x66666667
	mov r11, #0xa
	b _020396B8
_02039654:
	ldr r0, [r5, r7, lsl #2]
	cmp r0, #0
	bne _02039674
	ldr r0, [r10]
	ldr r1, [r9, #0x340]
	mov r3, #2
	add r2, r6, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_02039674:
	ldr r12, [r5, r7, lsl #2]
	str r4, [sp]
	mov r0, r12, lsr #0x1f
	smull r1, r3, r8, r12
	add r3, r0, r3, asr #2
	ldr r0, [r10]
	ldr r1, [r9, #0x340]
	add r2, r6, #2
	smull r3, lr, r11, r3
	sub r3, r12, r3
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldr r1, [r5, r7, lsl #2]
	add r6, r6, #1
	smull r0, r2, r8, r1
	mov r0, r1, lsr #0x1f
	add r2, r0, r2, asr #2
	str r2, [r5, r7, lsl #2]
_020396B8:
	cmp r6, #3
	blt _02039654
	ldr r0, [sp, #4]
	mov r3, #1
	add r1, r0, r7, lsl #2
	ldr r0, _02039748 ; =g3DPlaneCtrl
	str r3, [sp]
	add r1, r1, #0x1000
	mov r2, #2
	ldr r0, [r0]
	ldr r1, [r1, #0x340]
	mov r3, r2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r7, r7, #1
_020396F0:
	cmp r7, #2
	blt _0203960C
	ldr r0, [sp, #8]
	cmp r0, #0
	beq _02039728
	rsb r1, r0, #2
	ldr r0, [sp, #4]
	mov r2, #2
	add r1, r0, r1, lsl #2
	ldr r0, _02039748 ; =g3DPlaneCtrl
	add r1, r1, #0x1000
	ldr r0, [r0]
	ldr r1, [r1, #0x340]
	bl _ZN12C3DPlaneCtrl9clearFlagEit
_02039728:
	ldr r0, [sp, #4]
	add r0, r0, #0x1000
	ldr r1, [r0, #0x32c]
	add r1, r1, #1
	str r1, [r0, #0x32c]
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02039744: .word gUtilGame
_02039748: .word g3DPlaneCtrl
_0203974C: .word 0x66666667
	arm_func_end _ZN15CSceneDirection18showEncounterPowerEi

	arm_func_start _ZN15CSceneDirection21advanceEncounterPowerEv
_ZN15CSceneDirection21advanceEncounterPowerEv: ; 0x02039750
	add r0, r0, #0x1000
	ldr r1, [r0, #0x32c]
	add r1, r1, #1
	str r1, [r0, #0x32c]
	bx lr
	arm_func_end _ZN15CSceneDirection21advanceEncounterPowerEv

	arm_func_start _ZN15CSceneDirection19resetEncounterPowerEv
_ZN15CSceneDirection19resetEncounterPowerEv: ; 0x02039764
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	mov r6, #0
	mov r5, #2
	ldr r4, _020397B0 ; =g3DPlaneCtrl
	b _02039798
_0203977C:
	add r0, r7, r6, lsl #2
	add r1, r0, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x340]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r6, r6, #1
_02039798:
	cmp r6, #2
	blt _0203977C
	add r0, r7, #0x1000
	mov r1, #1
	str r1, [r0, #0x32c]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_020397B0: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection19resetEncounterPowerEv

	arm_func_start _ZN15CSceneDirection17releaseEncountHudEv
_ZN15CSceneDirection17releaseEncountHudEv: ; 0x020397B4
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r0
	add r0, r5, #0x1000
	ldr r0, [r0, #0x32c]
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	mov r4, #0
	ldr r6, _02039864 ; =g3DPlaneCtrl
	b _02039818
_020397D8:
	add r0, r5, r4, lsl #2
	add r0, r0, #0x1000
	ldr r1, [r0, #0x334]
	ldr r0, [r6]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r5, r4, lsl #2
	add r0, r0, #0x1000
	ldr r1, [r0, #0x334]
	ldr r0, [r6]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, r4, lsl #2
	add r0, r0, #0x1000
	ldr r1, [r0, #0x334]
	ldr r0, [r6]
	bl _ZN10C3DSprFile7releaseEi
	add r4, r4, #1
_02039818:
	cmp r4, #3
	blt _020397D8
	mov r4, #0
	ldr r6, _02039864 ; =g3DPlaneCtrl
	b _02039844
_0203982C:
	add r0, r5, r4, lsl #2
	add r1, r0, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x340]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r4, r4, #1
_02039844:
	cmp r4, #2
	blt _0203982C
	add r0, r5, #0x32c
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x1c
	bl MI_CpuFill8
	ldmfd sp!, {r4, r5, r6, pc}
_02039864: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection17releaseEncountHudEv

	arm_func_start FUN_02039868
FUN_02039868: ; 0x02039868
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x1c
	str r0, [sp, #4]
	add r0, r0, #0x1000
	ldr r3, [r0, #0x32c]
	mov r4, #1
	cmp r3, #4
	mov r11, #0
	addls pc, pc, r3, lsl #2
	b _02039B58
_02039890: ; jump table
	b _02039B58 ; case 0
	b _02039B58 ; case 1
	b _020398A4 ; case 2
	b _020398C8 ; case 3
	b _020399A4 ; case 4
_020398A4:
	ldr r2, [r0, #0x330]
	ldr r1, [r0, #0x3e0]
	add sp, sp, #0x1c
	sub r1, r2, r1
	str r1, [r0, #0x330]
	cmp r1, #0
	addle r1, r3, #1
	strle r1, [r0, #0x32c]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020398C8:
	mov r9, r11
	b _02039994
_020398D0:
	ldr r0, _02039B60 ; =0x000003E7
	bl _ZN6Random5RandBEm
	ldr r1, [sp, #4]
	ldr r6, _02039B64 ; =g3DPlaneCtrl
	add r1, r1, r9, lsl #2
	add r1, r1, #0x1000
	add r0, r0, #1
	add r7, sp, #0x14
	str r0, [r7, r9, lsl #2]
	ldr r1, [r1, #0x340]
	ldr r0, [r6]
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	ldr r0, [sp, #4]
	mov r8, #0
	add r0, r0, r9, lsl #2
	add r5, r0, #0x1000
	ldr r4, _02039B68 ; =0x66666667
	b _02039988
_02039920:
	ldr r0, [r7, r9, lsl #2]
	cmp r0, #0
	bne _02039940
	ldr r0, [r6]
	ldr r1, [r5, #0x340]
	add r2, r8, #2
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_02039940:
	ldr r12, [r7, r9, lsl #2]
	str r11, [sp]
	smull lr, r3, r4, r12
	mov r10, r12, lsr #0x1f
	add r3, r10, r3, asr #2
	mov r10, #0xa
	smull r3, lr, r10, r3
	ldr r0, [r6]
	ldr r1, [r5, #0x340]
	add r2, r8, #2
	sub r3, r12, r3
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldr r1, [r7, r9, lsl #2]
	add r8, r8, #1
	smull r0, r2, r4, r1
	mov r0, r1, lsr #0x1f
	add r2, r0, r2, asr #2
	str r2, [r7, r9, lsl #2]
_02039988:
	cmp r8, #3
	blt _02039920
	add r9, r9, #1
_02039994:
	cmp r9, #2
	blt _020398D0
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020399A4:
	ldr r0, _02039B6C ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame23getCurrentEncountRecordEv
	mov r5, r0
	mov r1, r11
	ldrsb r0, [r5, #4]
	str r1, [sp, #0x10]
	bl _Z14GetUnitTeamIdxi
	cmp r0, #0
	mov r0, r5
	mov r1, r4
	bne _020399F8
	bl _ZN13EncountRecord17matchesResultSideEi
	cmp r0, #0
	mov r0, r5
	streq r4, [sp, #0x10]
	bl _ZN13EncountRecord16getAttackerPowerEv
	str r0, [sp, #0x14]
	mov r0, r5
	bl _ZN13EncountRecord16getDefenderPowerEv
	b _02039A18
_020399F8:
	bl _ZN13EncountRecord17matchesResultSideEi
	cmp r0, #0
	mov r0, r5
	strne r4, [sp, #0x10]
	bl _ZN13EncountRecord16getDefenderPowerEv
	str r0, [sp, #0x14]
	mov r0, r5
	bl _ZN13EncountRecord16getAttackerPowerEv
_02039A18:
	str r0, [sp, #0x18]
	mov r9, #0
	b _02039B3C
_02039A24:
	ldr r0, [sp, #4]
	ldr r6, _02039B64 ; =g3DPlaneCtrl
	add r0, r0, r9, lsl #2
	add r1, r0, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x340]
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	ldr r0, [sp, #4]
	mov r8, #0
	add r0, r0, r9, lsl #2
	add r5, r0, #0x1000
	add r7, sp, #0x14
	ldr r4, _02039B68 ; =0x66666667
	b _02039B04
_02039A64:
	ldr r0, [r7, r9, lsl #2]
	cmp r0, #0
	bne _02039A84
	ldr r0, [r6]
	ldr r1, [r5, #0x340]
	add r2, r8, #2
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_02039A84:
	ldr r0, [sp, #0x10]
	str r11, [sp]
	cmp r9, r0
	ldr r0, [r6]
	ldr r1, [r5, #0x340]
	add r2, r8, #2
	bne _02039AC8
	ldr lr, [r7, r9, lsl #2]
	mov r12, #0xa
	smull r10, r3, r4, lr
	mov r10, lr, lsr #0x1f
	add r3, r10, r3, asr #2
	smull r10, r3, r12, r3
	str r3, [sp, #8]
	sub r3, lr, r10
	add r3, r3, #0xa
	b _02039AE8
_02039AC8:
	ldr r12, [r7, r9, lsl #2]
	mov lr, #0xa
	smull r10, r3, r4, r12
	mov r10, r12, lsr #0x1f
	add r3, r10, r3, asr #2
	smull r10, r3, lr, r3
	str r3, [sp, #0xc]
	sub r3, r12, r10
_02039AE8:
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldr r1, [r7, r9, lsl #2]
	add r8, r8, #1
	smull r0, r2, r4, r1
	mov r0, r1, lsr #0x1f
	add r2, r0, r2, asr #2
	str r2, [r7, r9, lsl #2]
_02039B04:
	cmp r8, #3
	blt _02039A64
	ldr r0, [sp, #4]
	mov r3, #1
	add r1, r0, r9, lsl #2
	ldr r0, _02039B64 ; =g3DPlaneCtrl
	str r3, [sp]
	add r1, r1, #0x1000
	mov r2, #2
	ldr r0, [r0]
	ldr r1, [r1, #0x340]
	mov r3, r2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r9, r9, #1
_02039B3C:
	cmp r9, #2
	blt _02039A24
	ldr r0, [sp, #4]
	add r0, r0, #0x1000
	ldr r1, [r0, #0x32c]
	add r1, r1, #1
	str r1, [r0, #0x32c]
_02039B58:
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02039B60: .word 0x000003E7
_02039B64: .word g3DPlaneCtrl
_02039B68: .word 0x66666667
_02039B6C: .word gUtilGame
	arm_func_end FUN_02039868

	arm_func_start _ZN15CSceneDirection11loadTpGaugeEi
_ZN15CSceneDirection11loadTpGaugeEi: ; 0x02039B70
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x94
	ldr r3, _02039EF0 ; =0x0208C374
	ldr r2, _02039EF4 ; 0x02099EF0
	ldrb r8, [r3]
	ldrb r7, [r3, #1]
	ldrb r6, [r3, #2]
	ldrb r5, [r3, #3]
	ldrb r4, [r3, #4]
	ldrb r3, [r3, #5]
	mov r10, r0
	ldr r0, [r2]
	mov r11, r1
	strb r8, [sp, #0xc]
	strb r7, [sp, #0xd]
	strb r6, [sp, #0xe]
	strb r5, [sp, #0xf]
	strb r4, [sp, #0x10]
	strb r3, [sp, #0x11]
	cmp r0, #0
	mov r6, #0
	beq _02039BD8
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	addne sp, sp, #0x94
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02039BD8:
	cmp r11, #0
	bge _02039BF8
	ldr r0, _02039EF4 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	addeq sp, sp, #0x94
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02039BF8:
	ldr r4, _02039EF4 ; 0x02099EF0
	ldr r0, [r4]
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	beq _02039C38
	ldr r0, [r4]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _02039C38
	ldrb r0, [r0, #4]
	tst r0, #0x40
	movne r0, #1
	moveq r0, #0
	cmp r0, #0
	addne sp, sp, #0x94
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02039C38:
	ldr r0, _02039EF8 ; =g3DPlaneCtrl
	mov r9, #3
	ldr r0, [r0]
	mov r1, r9
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r10, #0x1000
	ldr r2, _02039EF4 ; 0x02099EF0
	str r0, [r1, #0x374]
	ldr r0, [r2]
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	moveq r9, #0
	mov r8, #0
	add r4, r10, #0x1000
	add r7, sp, #0x12
	ldr r5, _02039EF8 ; =g3DPlaneCtrl
	b _02039D38
_02039C80:
	add r0, sp, #0xc
	ldrb r2, [r0, r9]
	ldr r1, _02039EFC ; =0x0208FEA4
	mov r0, r7
	bl STD_TSPrintf
	ldr r0, _02039F00 ; =0x0209A200
	mov r1, #5
	ldr r2, [r0]
	ldr r0, [r5]
	mov r3, r7
	str r6, [sp]
	str r6, [sp, #4]
	str r6, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	add r1, r10, r8, lsl #2
	add r1, r1, #0x1000
	str r0, [r1, #0x368]
	mov r1, r0
	ldr r0, [r5]
	mov r2, r6
	mov r3, r6
	bl _ZN10C3DSprFile10loadToVramEihi
	add r3, r10, r8, lsl #2
	add r3, r3, #0x1000
	ldr r3, [r3, #0x368]
	ldr r0, [r5]
	ldr r1, [r4, #0x374]
	add r2, r8, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r6, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0x374]
	add r2, r8, #1
	mov r3, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add r1, r10, r8, lsl #2
	str r6, [sp]
	add r1, r1, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x374]
	mov r2, r8
	mov r3, r6
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	add r8, r8, #1
	add r9, r9, #1
_02039D38:
	cmp r8, #3
	blt _02039C80
	ldr r4, _02039EF8 ; =g3DPlaneCtrl
	add r1, r10, #0x1000
	mov r6, #2
	ldr r0, [r4]
	ldr r1, [r1, #0x374]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	mov r5, #8
	str r5, [sp]
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x374]
	mov r3, r5
	mov r2, #3
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r5, [sp]
	add r0, r10, #0x1000
	ldr r1, [r0, #0x374]
	mov r2, r6
	ldr r0, [r4]
	mov r6, #0x28
	mov r3, r6
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r5, [sp]
	ldr r0, [r4]
	mov r3, r6
	add r1, r10, #0x1000
	ldr r1, [r1, #0x374]
	mov r4, #1
	mov r2, r4
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	sub r0, r4, #2
	cmp r11, r0
	bne _02039E18
	bl _Z14GetUserTeamIdxv
	ldr r5, _02039F04 ; =gLogicThink
	mov r1, r0
	mov r0, r5
	bl _ZN11CLogicThink11getTeamInfoEi
	mov r4, r0
	ldrb r6, [r4, #0x43]
	bl _Z14GetUserTeamIdxv
_02039DE8:
	mov r1, r0
	mov r0, r5
	bl _ZN11CLogicThink12getTeamMaxTpEi
	mov r2, #0x64
	mov r1, r0
	smulbb r0, r6, r2
	bl _s32_div_f
	ldrb r2, [r4, #0x43]
	add r1, r10, #0x1000
	mov r4, r0
	str r2, [r1, #0x37c]
	b _02039E8C
_02039E18:
	sub r0, r4, #3
	cmp r11, r0
	bne _02039E48
	bl _Z18GetOpponentTeamIdxv
	ldr r5, _02039F04 ; =gLogicThink
	mov r1, r0
	mov r0, r5
	bl _ZN11CLogicThink11getTeamInfoEi
	mov r4, r0
	ldrb r6, [r4, #0x43]
	bl _Z18GetOpponentTeamIdxv
	b _02039DE8
_02039E48:
	mov r0, r11
	mov r1, #0
	bl _Z18FindActiveUnitByNoii
	mov r5, r0
	bl _ZN4Unit12getCurrentTpEv
	mov r4, r0
	mov r0, r5
	bl _ZN4Unit8getMaxTpEv
	mov r2, #0x64
	mov r1, r0
	smulbb r0, r4, r2
	bl _s32_div_f
	mov r4, r0
	mov r0, r5
	bl _ZN4Unit12getCurrentTpEv
	add r1, r10, #0x1000
	str r0, [r1, #0x37c]
_02039E8C:
	add r1, r10, #0x1000
	str r11, [r1, #0x378]
	mov r6, #0x64
	str r6, [sp]
	ldr r5, _02039EF8 ; =g3DPlaneCtrl
	mov r2, r4, lsl #0x10
	ldr r0, [r5]
	ldr r1, [r1, #0x374]
	mov r3, r2, asr #0x10
	mov r2, #2
	bl _ZN12C3DPlaneCtrl11setTexScaleEiiss
	str r6, [sp]
	add r1, r10, #0x1000
	mov r2, r4, lsl #0x10
	ldr r0, [r5]
	ldr r1, [r1, #0x374]
	mov r3, r2, asr #0x10
	mov r2, #1
	bl _ZN12C3DPlaneCtrl11setTexScaleEiiss
	add r0, r10, #0x1000
	ldr r1, [r0, #0x364]
	add r1, r1, #1
	str r1, [r0, #0x364]
	add sp, sp, #0x94
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02039EF0: .word unk_0208C374
_02039EF4: .word gUtilGame
_02039EF8: .word g3DPlaneCtrl
_02039EFC: .word unk_0208FEA4
_02039F00: .word gSceneArchives
_02039F04: .word gLogicThink
	arm_func_end _ZN15CSceneDirection11loadTpGaugeEi

	arm_func_start _ZN15CSceneDirection14releaseTpGaugeEv
_ZN15CSceneDirection14releaseTpGaugeEv: ; 0x02039F08
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r0
	add r0, r5, #0x1000
	ldr r0, [r0, #0x364]
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	mov r4, #0
	ldr r6, _02039FA0 ; =g3DPlaneCtrl
	b _02039F6C
_02039F2C:
	add r0, r5, r4, lsl #2
	add r0, r0, #0x1000
	ldr r1, [r0, #0x368]
	ldr r0, [r6]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r5, r4, lsl #2
	add r0, r0, #0x1000
	ldr r1, [r0, #0x368]
	ldr r0, [r6]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, r4, lsl #2
	add r0, r0, #0x1000
	ldr r1, [r0, #0x368]
	ldr r0, [r6]
	bl _ZN10C3DSprFile7releaseEi
	add r4, r4, #1
_02039F6C:
	cmp r4, #3
	blt _02039F2C
	ldr r0, _02039FA0 ; =g3DPlaneCtrl
	add r1, r5, #0x1000
	ldr r0, [r0]
	ldr r1, [r1, #0x374]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r0, r5, #0x364
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x20
	bl MI_CpuFill8
	ldmfd sp!, {r4, r5, r6, pc}
_02039FA0: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection14releaseTpGaugeEv

	arm_func_start _ZN15CSceneDirection11showTpGaugeEv
_ZN15CSceneDirection11showTpGaugeEv: ; 0x02039FA4
	ldr r2, _02039FC4 ; =g3DPlaneCtrl
	add r1, r0, #0x1000
	ldr r0, [r2]
	ldr r1, [r1, #0x374]
	ldr r12, _02039FC8 ; =_ZN12C3DPlaneCtrl7setFlagEitb
	mov r2, #2
	mov r3, #1
	bx r12
_02039FC4: .word g3DPlaneCtrl
_02039FC8: .word _ZN12C3DPlaneCtrl7setFlagEitb
	arm_func_end _ZN15CSceneDirection11showTpGaugeEv

	arm_func_start _ZN15CSceneDirection17applyCommandCostsEi
_ZN15CSceneDirection17applyCommandCostsEi: ; 0x02039FCC
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r0, r4, #0x1000
	ldr r0, [r0, #0x364]
	cmp r0, #0
	ldmeqfd sp!, {r4, pc}
	cmp r1, #4
	addls pc, pc, r1, lsl #2
	b _0203A040
_02039FF0: ; jump table
	b _0203A040 ; case 0
	b _0203A004 ; case 1
	b _0203A014 ; case 2
	b _0203A024 ; case 3
	b _0203A034 ; case 4
_0203A004:
	ldr r0, _0203A054 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame26applyCurrentEncounterCostsEv
	b _0203A040
_0203A014:
	ldr r0, _0203A054 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame22applyKeeperCommandCostEv
	b _0203A040
_0203A024:
	ldr r0, _0203A054 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame23applyShooterCommandCostEv
	b _0203A040
_0203A034:
	ldr r0, _0203A054 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame22applyActiveTacticsCostEv
_0203A040:
	add r0, r4, #0x1000
	ldr r1, [r0, #0x364]
	add r1, r1, #1
	str r1, [r0, #0x364]
	ldmfd sp!, {r4, pc}
_0203A054: .word gUtilGame
	arm_func_end _ZN15CSceneDirection17applyCommandCostsEi

	arm_func_start FUN_0203a058
FUN_0203a058: ; 0x0203A058
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	mov r5, r0
	add r0, r5, #0x1000
	ldr r1, [r0, #0x364]
	mov r6, #0
	mov r7, r6
	cmp r1, #0
	mov r4, r6
	beq _0203A110
	ldr r0, [r0, #0x378]
	sub r1, r6, #1
	cmp r0, r1
	bne _0203A0C0
	bl _Z14GetUserTeamIdxv
	ldr r7, _0203A2F8 ; =gLogicThink
	mov r1, r0
	mov r0, r7
	bl _ZN11CLogicThink11getTeamInfoEi
	ldrb r6, [r0, #0x43]
	bl _Z14GetUserTeamIdxv
_0203A0A8:
	mov r1, r0
	mov r0, r7
	bl _ZN11CLogicThink12getTeamMaxTpEi
	mov r0, r0, lsl #0x10
	mov r7, r0, asr #0x10
	b _0203A110
_0203A0C0:
	sub r1, r6, #2
	cmp r0, r1
	bne _0203A0EC
	bl _Z18GetOpponentTeamIdxv
	ldr r7, _0203A2F8 ; =gLogicThink
	mov r1, r0
	mov r0, r7
	bl _ZN11CLogicThink11getTeamInfoEi
	ldrb r6, [r0, #0x43]
	bl _Z18GetOpponentTeamIdxv
	b _0203A0A8
_0203A0EC:
	mov r1, r6
	bl _Z18FindActiveUnitByNoii
	movs r8, r0
	beq _0203A110
	bl _ZN4Unit12getCurrentTpEv
	mov r6, r0
	mov r0, r8
	bl _ZN4Unit8getMaxTpEv
	mov r7, r0
_0203A110:
	add r0, r5, #0x1000
	ldr r1, [r0, #0x364]
	cmp r1, #5
	addls pc, pc, r1, lsl #2
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203A124: ; jump table
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc} ; case 0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc} ; case 1
	b _0203A13C ; case 2
	b _0203A158 ; case 3
	b _0203A20C ; case 4
	b _0203A248 ; case 5
_0203A13C:
	ldr r2, [r0, #0x37c]
	add r1, r1, #1
	sub r3, r2, r6
	mov r2, #8
	str r3, [r0, #0x37c]
	str r2, [r0, #0x380]
	str r1, [r0, #0x364]
_0203A158:
	add r0, r5, #0x1000
	ldr r2, [r0, #0x380]
	ldr r1, [r0, #0x3e0]
	mov r8, #0x64
	subs r1, r2, r1
	str r1, [r0, #0x380]
	strmi r4, [r0, #0x380]
	add r0, r5, #0x1000
	ldr r1, [r0, #0x37c]
	ldr r0, [r0, #0x380]
	smulbb r2, r6, r8
	mul r0, r1, r0
	mul r1, r0, r8
	mov r0, r1, asr #2
	add r0, r1, r0, lsr #29
	mov r1, r7
	add r0, r2, r0, asr #3
	bl _s32_div_f
	mov r9, r0
	mov r3, r9, lsl #0x10
	mov r7, #1
	ldr r6, _0203A2FC ; =g3DPlaneCtrl
	str r8, [sp]
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x374]
	mov r2, r7
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl11setTexScaleEiiss
	cmp r9, #0
	bne _0203A1EC
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x374]
	mov r2, r7
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_0203A1EC:
	add r0, r5, #0x1000
	ldr r1, [r0, #0x380]
	cmp r1, #0
	ldreq r1, [r0, #0x364]
	streq r4, [r0, #0x380]
	addeq r1, r1, #1
	streq r1, [r0, #0x364]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203A20C:
	ldr r2, [r0, #0x380]
	ldr r1, [r0, #0x3e0]
	subs r1, r2, r1
	str r1, [r0, #0x380]
	strmi r4, [r0, #0x380]
	add r0, r5, #0x1000
	ldr r1, [r0, #0x380]
	cmp r1, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r1, [r0, #0x364]
	mov r2, #0x20
	add r1, r1, #1
	str r2, [r0, #0x380]
	str r1, [r0, #0x364]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203A248:
	ldr r2, [r0, #0x380]
	ldr r1, [r0, #0x3e0]
	mov r8, #0x64
	subs r1, r2, r1
	str r1, [r0, #0x380]
	strmi r4, [r0, #0x380]
	add r0, r5, #0x1000
	ldr r1, [r0, #0x37c]
	ldr r0, [r0, #0x380]
	smulbb r2, r6, r8
	mul r0, r1, r0
	mul r1, r0, r8
	mov r0, r1, asr #4
	add r0, r1, r0, lsr #27
	mov r1, r7
	add r0, r2, r0, asr #5
	bl _s32_div_f
	mov r9, r0
	mov r3, r9, lsl #0x10
	mov r7, #2
	ldr r6, _0203A2FC ; =g3DPlaneCtrl
	str r8, [sp]
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x374]
	mov r2, r7
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl11setTexScaleEiiss
	cmp r9, #0
	bne _0203A2D8
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x374]
	mov r2, r7
	mov r3, r7
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_0203A2D8:
	add r0, r5, #0x1000
	ldr r1, [r0, #0x380]
	cmp r1, #0
	ldreq r1, [r0, #0x364]
	streq r4, [r0, #0x380]
	addeq r1, r1, #1
	streq r1, [r0, #0x364]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203A2F8: .word gLogicThink
_0203A2FC: .word g3DPlaneCtrl
	arm_func_end FUN_0203a058

	arm_func_start _ZN15CSceneDirection13loadReplayHudEv
_ZN15CSceneDirection13loadReplayHudEv: ; 0x0203A300
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0xc
	ldr r1, _0203A460 ; 0x02099EF0
	mov r7, r0
	ldr r0, [r1]
	cmp r0, #0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r4, _0203A464 ; =gConfig
	ldr r1, _0203A468 ; =0x0208FEB4
	mov r0, r4
	bl _ZN7CConfig8getParamEPKc
	mov r3, r0, lsl #1
	add r2, r7, #0x1000
	ldr r1, _0203A46C ; =0x0208FECC
	mov r0, r4
	str r3, [r2, #0x3b8]
	bl _ZN7CConfig8getParamEPKc
	mov r2, r0, lsl #1
	add r0, r7, #0x1000
	ldr r1, _0203A470 ; =0x0209A200
	str r2, [r0, #0x3bc]
	ldr r4, _0203A474 ; =g3DPlaneCtrl
	ldr r2, [r1]
	ldr r0, [r4]
	mov r6, #0
	str r6, [sp]
	str r6, [sp, #4]
	ldr r3, _0203A478 ; =0x0208FEE4
	str r6, [sp, #8]
	mov r1, #5
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	mov r1, r0
	add r0, r7, #0x1000
	str r1, [r0, #0x3ac]
	ldr r0, [r4]
	mov r5, #1
	mov r2, r5
	mov r3, r6
	bl _ZN10C3DSprFile10loadToVramEihi
	ldr r0, [r4]
	mov r1, r5
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6createEib
	mov r1, r0
	add r0, r7, #0x1000
	str r1, [r0, #0x3b0]
	ldr r2, [r0, #0x3ac]
	ldr r0, [r4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	str r6, [sp]
	ldr r0, [r4]
	add r1, r7, #0x1000
	ldr r1, [r1, #0x3b0]
	mov r2, r5
	mov r3, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r6, [sp]
	mov r3, r6
	ldr r0, [r4]
	add r1, r7, #0x1000
	ldr r1, [r1, #0x3b0]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r4]
	add r1, r7, #0x1000
	ldr r1, [r1, #0x3b0]
	mov r6, #2
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r7, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3b0]
	mov r2, r6
	mov r3, r5
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	add r1, r7, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3b0]
	mov r2, #0x32
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0203A460: .word gUtilGame
_0203A464: .word gConfig
_0203A468: .word unk_0208FEB4
_0203A46C: .word unk_0208FECC
_0203A470: .word gSceneArchives
_0203A474: .word g3DPlaneCtrl
_0203A478: .word unk_0208FEE4
	arm_func_end _ZN15CSceneDirection13loadReplayHudEv

	arm_func_start _ZN15CSceneDirection16releaseReplayHudEv
_ZN15CSceneDirection16releaseReplayHudEv: ; 0x0203A47C
	stmfd sp!, {r4, r5, r6, lr}
	ldr r1, _0203A514 ; 0x02099EF0
	mov r4, r0
	ldr r0, [r1]
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldr r5, _0203A518 ; =g3DPlaneCtrl
	add r0, r4, #0x1000
	ldr r1, [r0, #0x3ac]
	ldr r0, [r5]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r4, #0x1000
	ldr r1, [r0, #0x3ac]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r4, #0x1000
	ldr r1, [r0, #0x3ac]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	mov r6, #0
	b _0203A4F4
_0203A4DC:
	add r0, r4, r6, lsl #2
	add r1, r0, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x3b0]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r6, r6, #1
_0203A4F4:
	cmp r6, #1
	blt _0203A4DC
	add r0, r4, #0x3a8
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x18
	bl MI_CpuFill8
	ldmfd sp!, {r4, r5, r6, pc}
_0203A514: .word gUtilGame
_0203A518: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection16releaseReplayHudEv

	arm_func_start FUN_0203a51c
FUN_0203a51c: ; 0x0203A51C
	stmfd sp!, {r3, r4, r5, lr}
	ldr r1, _0203A5DC ; 0x02099EF0
	mov r5, r0
	ldr r0, [r1]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	add r1, r5, #0x1000
	ldr r3, [r1, #0x3b4]
	ldr r2, [r1, #0x3e0]
	ldr r0, [r1, #0x3a8]
	add r2, r3, r2
	str r2, [r1, #0x3b4]
	cmp r0, #0
	beq _0203A56C
	cmp r0, #1
	beq _0203A5A8
	ldmfd sp!, {r3, r4, r5, pc}
_0203A56C:
	ldr r0, _0203A5E0 ; =g3DPlaneCtrl
	mov r4, #1
	ldr r0, [r0]
	ldr r1, [r1, #0x3b0]
	mov r3, r4
	mov r2, #2
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	add r0, r5, #0x1000
	ldr r2, [r0, #0x3b4]
	ldr r1, [r0, #0x3b8]
	cmp r2, r1
	movgt r1, #0
	strgt r1, [r0, #0x3b4]
	strgt r4, [r0, #0x3a8]
	ldmfd sp!, {r3, r4, r5, pc}
_0203A5A8:
	ldr r0, _0203A5E0 ; =g3DPlaneCtrl
	ldr r1, [r1, #0x3b0]
	ldr r0, [r0]
	mov r2, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r0, r5, #0x1000
	ldr r2, [r0, #0x3b4]
	ldr r1, [r0, #0x3bc]
	cmp r2, r1
	movgt r1, #0
	strgt r1, [r0, #0x3b4]
	strgt r1, [r0, #0x3a8]
	ldmfd sp!, {r3, r4, r5, pc}
_0203A5DC: .word gUtilGame
_0203A5E0: .word g3DPlaneCtrl
	arm_func_end FUN_0203a51c

	arm_func_start _ZN15CSceneDirection15createNameplateEiii
_ZN15CSceneDirection15createNameplateEiii: ; 0x0203A5E4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x58
	mov r5, r0
	mov r8, #0
	add r0, r5, #0x1000
	sub r6, r8, #1
	ldr r4, _0203AA2C ; =0x0208C35C
	str r8, [r0, #0x398]
	str r6, [r0, #0x388]
	ldr r11, _0203AA30 ; =gLogicThink
	ldrb r6, [r4]
	ldrb r12, [r4, #1]
	ldrb r7, [r4, #2]
	strb r6, [sp, #0x14]
	mov r10, r3
	mov r4, r1
	mov r0, r11
	mov r1, r10
	mov r6, r2
	strb r12, [sp, #0x15]
	strb r7, [sp, #0x16]
	bl _ZN11CLogicThink14getCommandInfoEi
	movs r7, r0
	bne _0203A660
	add r0, r5, #0x1300
	ldrsb r1, [r0, #0x84]
	add r0, r5, #0x1000
	add sp, sp, #0x58
	add r1, r1, #1
	strb r1, [r0, #0x384]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203A660:
	mov r0, r6
	mov r1, r8
	bl _Z18FindActiveUnitByNoii
	movs r1, r0
	bne _0203A690
	add r0, r5, #0x1300
	ldrsb r1, [r0, #0x84]
	add r0, r5, #0x1000
	add sp, sp, #0x58
	add r1, r1, #1
	strb r1, [r0, #0x384]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203A690:
	ldr r6, _0203AA34 ; 0x02099EF0
	ldr r0, [r6]
	cmp r0, #0
	addeq sp, sp, #0x58
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrb r0, [r7, #0x14]
	add r3, r5, #0x1000
	ands r2, r0, #0xff
	addeq sp, sp, #0x58
	strb r0, [r3, #0x395]
	streqb r8, [r3, #0x394]
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r12, _0203AA38 ; =0x51EB851F
	mov r0, r2, lsr #0x1f
	smull r2, r8, r12, r2
	add r8, r0, r8, asr #5
	mov r0, r11
	mov r2, r10
	strb r8, [r3, #0x395]
	bl _ZN11CLogicThink17getUnitSpCmdGradeEP4Uniti
	add r1, r5, #0x1000
	strb r0, [r1, #0x394]
	ldr r0, [r6]
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	beq _0203A734
	ldr r0, _0203AA3C ; =0x020A0640
	ldrb r0, [r0, #0x1a]
	cmp r0, #0
	bne _0203A734
	ldr r0, [r6]
	bl _ZN9CUtilGame27getCurrentCommandEventStateEv
	cmp r0, #0
	addeq sp, sp, #0x58
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrb r2, [r0]
	mov r0, r11
	mov r1, r7
	bl _ZN11CLogicThink21getCommandGrowthGradeEP12SCommandInfoh
	add r1, r5, #0x1000
	strb r0, [r1, #0x394]
_0203A734:
	add r0, r5, #0x1000
	ldrb r1, [r0, #0x394]
	cmp r1, #1
	bhi _0203A768
	ldrb r0, [r0, #0x395]
	cmp r0, #0
	cmpne r0, #1
	cmpne r0, #2
	addeq r0, r5, #0x1000
	moveq r1, #0
	streqb r1, [r0, #0x394]
	addeq sp, sp, #0x58
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203A768:
	ldr r6, _0203AA40 ; =g3DPlaneCtrl
	mov r8, #1
	ldr r0, [r6]
	mov r1, r8
	mov r2, r8
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r5, #0x1000
	ldrb r7, [r1, #0x395]
	add r3, sp, #0x14
	ldrb r2, [r1, #0x394]
	ldrsb r3, [r3, r7]
	str r0, [r1, #0x390]
	add r7, sp, #0x17
	add r0, r3, r2
	sub r0, r0, #1
	and r2, r0, #0xff
	ldr r1, _0203AA44 ; =0x0208FEF4
	mov r0, r7
	add r2, r2, #0x32
	bl STD_TSPrintf
	ldr r1, _0203AA48 ; =0x0209A200
	mov r3, r7
	ldr r2, [r1, #0x1c]
	ldr r0, [r6]
	mov r7, #0
	str r8, [sp]
	str r7, [sp, #4]
	mov r1, #5
	str r7, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	add r1, r5, #0x1000
	str r0, [r1, #0x38c]
	ldr r1, [r1, #0x390]
	ldr r0, [r6]
	mov r2, r8
	mov r3, #0xa
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x390]
	mov r2, r8
	mov r3, #0xc8
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x390]
	mov r2, r8
	mov r3, #0x1f
	bl _ZN12C3DPlaneCtrl8setAlphaEiih
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x390]
	mov r2, r8
	rsb r3, r8, #0x8000
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	str r7, [sp]
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x390]
	mov r2, r8
	mov r3, r7
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	add r1, sp, #0xc
	add r0, r5, #0x1000
	str r1, [sp]
	ldr r1, [r0, #0x3e4]
	ldr r0, [r6]
	add r2, r4, #1
	add r3, sp, #0x10
	bl _ZN12C3DPlaneCtrl13getDimensionsEiiPiS0_
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	add r2, r4, #1
	bl _ZN12C3DPlaneCtrl13getAnchorPctXEii
	add r1, r5, #0x1000
	mov r7, r0
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	add r2, r4, #1
	bl _ZN12C3DPlaneCtrl13getAnchorPctYEii
	ldr r1, [sp, #0x10]
	mov r6, r0
	cmp r1, #0
	ble _0203A8DC
	mov r0, #0x960
	bl _s32_div_f
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	bl _ffixu
	and r9, r0, #0xff
_0203A8DC:
	add r0, r5, #0x1000
	ldrb r1, [r0, #0x395]
	ldr r2, _0203AA38 ; =0x51EB851F
	cmp r1, #1
	ldreqb r0, [r0, #0x394]
	cmpeq r0, #3
	bne _0203A92C
	subs r1, r7, r9
	movmi r1, #0
	ldr r0, [sp, #0x10]
	and r9, r1, #0xff
	mul r1, r0, r9
	mov r0, r1, lsr #0x1f
	smull r1, r3, r2, r1
	add r3, r0, r3, asr #5
	mvn r0, #0x2f
	sub r1, r0, r3
	add r0, r5, #0x1000
	str r1, [r0, #0x3a0]
	b _0203A95C
_0203A92C:
	add r0, r7, r9
	cmp r0, #0x64
	movgt r0, #0x64
	and r9, r0, #0xff
	ldr r1, [sp, #0x10]
	rsb r0, r9, #0x64
	mul r3, r1, r0
	mov r0, r3, lsr #0x1f
	smull r1, r3, r2, r3
	add r3, r0, r3, asr #5
	add r0, r5, #0x1000
	str r3, [r0, #0x3a0]
_0203A95C:
	ldr r8, [sp, #0xc]
	add r3, r5, #0x1000
	mul r1, r6, r8
	ldr r2, _0203AA38 ; =0x51EB851F
	mov r0, r1, lsr #0x1f
	smull r1, r7, r2, r1
	ldr r1, [r3, #0x3a0]
	sub r2, r8, #0x2c
	add r7, r0, r7, asr #5
	sub r0, r2, r7
	str r0, [r3, #0x3a4]
	strb r9, [r3, #0x39c]
	strb r6, [r3, #0x39d]
	cmp r1, #0
	mov r0, r1, lsl #0xc
	ble _0203A9B0
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0203A9BC
_0203A9B0:
	bl _fflt
	mov r1, #0x3f000000
	bl _fsub
_0203A9BC:
	bl _ffix
	add r1, r5, #0x1000
	ldr r2, [r1, #0x3a4]
	str r0, [r1, #0x3a0]
	cmp r2, #0
	mov r0, r2, lsl #0xc
	ble _0203A9EC
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0203A9F8
_0203A9EC:
	bl _fflt
	mov r1, #0x3f000000
	bl _fsub
_0203A9F8:
	bl _ffix
	add r2, r5, #0x1000
	add r1, r5, #0x1300
	ldrsb r3, [r1, #0x84]
	ldr r1, [r2, #0x398]
	str r0, [r2, #0x3a4]
	add r3, r3, #1
	orr r0, r1, #1
	strb r3, [r2, #0x384]
	str r0, [r2, #0x398]
	str r4, [r2, #0x388]
	add sp, sp, #0x58
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203AA2C: .word unk_0208C35C
_0203AA30: .word gLogicThink
_0203AA34: .word gUtilGame
_0203AA38: .word 0x51EB851F
_0203AA3C: .word gGameData
_0203AA40: .word g3DPlaneCtrl
_0203AA44: .word unk_0208FEF4
_0203AA48: .word gSceneArchives
	arm_func_end _ZN15CSceneDirection15createNameplateEiii

	arm_func_start _ZN15CSceneDirection13showNameplateEi
_ZN15CSceneDirection13showNameplateEi: ; 0x0203AA4C
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #4
	mov r5, r0
	cmp r1, #0
	add r1, r5, #0x1000
	ldr r0, [r1, #0x398]
	ldrneb r4, [r1, #0x39c]
	orrne r2, r0, #0x40
	ldrneb r0, [r1, #0x39d]
	strne r2, [r1, #0x398]
	bne _0203AAB4
	ldr r6, _0203AAF0 ; =g3DPlaneCtrl
	ldr r2, [r1, #0x388]
	bic r0, r0, #0x40
	str r0, [r1, #0x398]
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	add r2, r2, #1
	bl _ZN12C3DPlaneCtrl13getAnchorPctXEii
	add r1, r5, #0x1000
	ldr r2, [r1, #0x388]
	mov r4, r0
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	add r2, r2, #1
	bl _ZN12C3DPlaneCtrl13getAnchorPctYEii
_0203AAB4:
	add r1, r5, #0x1000
	ldr r2, [r1, #0x388]
	cmp r2, #0
	addlt sp, sp, #4
	ldmltfd sp!, {r3, r4, r5, r6, pc}
	str r0, [sp]
	ldr r0, _0203AAF0 ; =g3DPlaneCtrl
	ldr r2, [r1, #0x388]
	ldr r0, [r0]
	ldr r1, [r1, #0x3e4]
	mov r3, r4
	add r2, r2, #1
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0203AAF0: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection13showNameplateEi

	arm_func_start _ZN15CSceneDirection16destroyNameplateEv
_ZN15CSceneDirection16destroyNameplateEv: ; 0x0203AAF4
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, r0
	add r0, r4, #0x1000
	ldr r1, [r0, #0x38c]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r5, _0203AB7C ; =g3DPlaneCtrl
	ldr r1, [r0, #0x390]
	ldr r0, [r5]
	mov r2, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r0, r4, #0x1000
	ldr r1, [r0, #0x38c]
	ldr r0, [r5]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r4, #0x1000
	ldr r1, [r0, #0x38c]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r4, #0x1000
	ldr r1, [r0, #0x38c]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	ldr r0, [r5]
	add r1, r4, #0x1000
	ldr r1, [r1, #0x390]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r0, r4, #0x384
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x24
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_0203AB7C: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection16destroyNameplateEv

	arm_func_start FUN_0203ab80
FUN_0203ab80: ; 0x0203AB80
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r0
	add r1, r6, #0x1000
	ldrb r0, [r1, #0x394]
	cmp r0, #0
	ldrne r3, [r1, #0x38c]
	cmpne r3, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r6, #0x1300
	ldrsb r0, [r0, #0x84]
	cmp r0, #3
	addls pc, pc, r0, lsl #2
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0203ABB4: ; jump table
	ldmfd sp!, {r3, r4, r5, r6, r7, pc} ; case 0
	b _0203ABC4 ; case 1
	b _0203AC24 ; case 2
	b _0203ACB8 ; case 3
_0203ABC4:
	ldr r4, _0203AD5C ; =g3DPlaneCtrl
	mov r1, r3
	ldr r0, [r4]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r6, #0x1000
	mov r2, #0
	ldr r1, [r0, #0x38c]
	ldr r0, [r4]
	mov r3, r2
	bl _ZN10C3DSprFile10loadToVramEihi
	add r1, r6, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x390]
	mov r2, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r0, r6, #0x1300
	ldrsb r1, [r0, #0x84]
	add r0, r6, #0x1000
	add r1, r1, #1
	strb r1, [r0, #0x384]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0203AC24:
	ldr r4, _0203AD5C ; =g3DPlaneCtrl
	mov r7, #1
	ldr r0, [r4]
	ldr r1, [r1, #0x390]
	mov r2, r7
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r5, #0
	str r5, [sp]
	add r1, r6, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x390]
	mov r2, r7
	mov r3, r5
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r5, [sp]
	add r1, r6, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x390]
	mov r2, r7
	mov r3, r5
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	add r0, r6, #0x1000
	ldr r2, [r0, #0x398]
	ldr r1, [r0, #0x38c]
	orr r2, r2, #2
	str r2, [r0, #0x398]
	ldr r0, [r4]
	bl _ZN10C3DSprFile12isUploadDoneEi
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r6, #0x1300
	ldrsb r1, [r0, #0x84]
	add r0, r6, #0x1000
	add r1, r1, #1
	strb r1, [r0, #0x384]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0203ACB8:
	ldr r0, [r1, #0x398]
	mov r5, #1
	and r0, r0, #0x40
	cmp r0, #0
	movgt r0, #1
	movle r0, #0
	ldr r4, _0203AD5C ; =g3DPlaneCtrl
	str r0, [sp]
	add r1, r6, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x390]
	mov r2, r5
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r2, r6, #0x1000
	ldr r1, [r2, #0x388]
	cmp r1, #0
	ldmltfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, #0x30
	mla r0, r1, r0, r6
	add r0, r0, #0x1000
	ldr r3, [r2, #0x3a4]
	ldr r1, [r0, #0x404]
	ldr r12, [r2, #0x3a0]
	add r3, r3, r1
	mov r1, r3, asr #0xb
	ldr r6, [r0, #0x400]
	add r0, r3, r1, lsr #20
	add r1, r12, r6
	mov r0, r0, lsl #4
	mov r0, r0, asr #0x10
	str r0, [sp]
	mov r0, r1, asr #0xb
	add r0, r1, r0, lsr #20
	mov r3, r0, lsl #4
	ldr r0, [r4]
	ldr r1, [r2, #0x390]
	mov r2, r5
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0203AD5C: .word g3DPlaneCtrl
	arm_func_end FUN_0203ab80

	arm_func_start FUN_0203ad60
FUN_0203ad60: ; 0x0203AD60
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	add r0, r5, #0x1000
	ldr r1, [r0, #0x38c]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _0203ADD8 ; =g3DPlaneCtrl
	ldr r1, [r0, #0x390]
	ldr r0, [r4]
	mov r2, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r0, r5, #0x1000
	ldr r1, [r0, #0x38c]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x38c]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x38c]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x384
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x24
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_0203ADD8: .word g3DPlaneCtrl
	arm_func_end FUN_0203ad60

	arm_func_start FUN_0203addc
FUN_0203addc: ; 0x0203ADDC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x24
	ldr r4, _0203B850 ; =g3DFieldSprite
	mov r10, r0
	ldr r0, [r4]
	mov r1, #0xc
	bl FUN_ov1_020e500c
	str r0, [sp, #0x10]
	ldr r0, [r4]
	mov r1, #5
	bl FUN_ov1_020e500c
	ldr r0, _0203B854 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	bne _0203AE30
	ldr r0, _0203B854 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame17isTacticsUiHiddenEv
	cmp r0, #0
	beq _0203AE74
_0203AE30:
	ldr r0, _0203B858 ; =0x0209A2C0
	ldr r0, [r0, #0x48]
	cmn r0, #1
	bgt _0203AE74
	add r0, r10, #0x1000
	ldrb r0, [r0, #0x3c0]
	tst r0, #1
	beq _0203AE5C
	ldr r0, _0203B854 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame22updateSimpleBallFlightEv
_0203AE5C:
	mov r0, r10
	bl FUN_0203c5d4
	mov r1, r0
	ldr r0, _0203B854 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame17onUnitReceiveBallEP4Unit
_0203AE74:
	add r1, r10, #0x1000
	ldrb r0, [r1, #0x3c0]
	tst r0, #4
	beq _0203AF3C
	add r0, r10, #0x1300
	ldrh r2, [r0, #0xc2]
	ldr r0, [r1, #0x3e0]
	add r1, r10, #0x1000
	sub r6, r2, r0
	ldr r5, [r1, #0x3c4]
	ldr r3, [r1, #0x3c8]
	ldr r2, [r1, #0x3e0]
	cmp r6, #0
	mla r2, r3, r2, r5
	movle r6, #0
	add r0, r10, #0x1300
	strh r6, [r0, #0xc2]
	cmp r2, #0x1000
	ldrb r0, [r1, #0x3c0]
	str r2, [r1, #0x3c4]
	movlt r6, #0
	andlt r0, r0, #0xfd
	strlt r6, [r1, #0x3c4]
	orrge r0, r0, #2
	strb r0, [r1, #0x3c0]
	movge r6, #1
	mov r1, #1
	cmp r6, #0
	ldr r0, [r4]
	moveq r1, #0
	bl FUN_ov1_020e1a50
	add r0, r10, #0x1300
	ldrh r0, [r0, #0xc2]
	cmp r0, #0
	add r0, r10, #0x1000
	bne _0203AF28
	ldrb r2, [r0, #0x3c0]
	ldr r1, [r0, #0x3c8]
	and r2, r2, #0xfb
	cmp r1, #0
	movgt r1, #0x1f
	strb r2, [r0, #0x3c0]
	movle r1, #0
	ldr r0, [r4]
	b _0203AF34
_0203AF28:
	ldr r1, [r0, #0x3c4]
	ldr r0, [r4]
	mov r1, r1, asr #0xc
_0203AF34:
	and r1, r1, #0xff
	bl FUN_ov1_020e19c0
_0203AF3C:
	mov r11, #0
	b _0203B840
_0203AF44:
	mov r4, #0x58
	mla r0, r11, r4, r10
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #1
	beq _0203B83C
	ldr r0, _0203B854 ; 0x02099EF0
	mov r1, r11
	ldr r0, [r0]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	mov r5, r0
	ldr r0, _0203B854 ; 0x02099EF0
	mov r1, r11
	ldr r0, [r0]
	mov r2, #1
	bl _ZN9CUtilGame21getUnitFieldPosBySlotEii
	cmp r5, #0
	cmpne r0, #0
	beq _0203B83C
	mov r0, r5
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	beq _0203B83C
	mul r0, r11, r4
	add r1, r10, #0x3ac0
	adds r7, r1, r0
	beq _0203B83C
	ldrh r0, [r7, #0x16]
	tst r0, #1
	beq _0203B83C
	ldrh r1, [r7, #0x34]
	ldr r0, _0203B85C ; =g2DGChar
	ldr r2, _0203B860 ; =0x51EB851F
	mov r3, r1, lsl #0xc
	smull r1, r9, r2, r3
	mov r2, r3, lsr #0x1f
	add r9, r2, r9, asr #5
	ldr r0, [r0]
	mov r2, #0
	add r1, r11, #1
	str r2, [sp, #0xc]
	bl FUN_020571e0
	ldrh r1, [r7, #0x16]
	mov r4, r0
	tst r1, #4
	beq _0203B158
	add r0, r10, #0x1000
	ldrh r1, [r7, #0xa]
	ldr r0, [r0, #0x3e0]
	sub r0, r1, r0
	cmp r0, #0
	ldrle r0, [sp, #0xc]
	strh r0, [r7, #0xa]
	add r0, r10, #0x1000
	ldr r2, [r7, #0xc]
	ldr r1, [r7, #0x10]
	ldr r0, [r0, #0x3e0]
	mla r0, r1, r0, r2
	cmp r0, #0x1000
	str r0, [r7, #0xc]
	ldrgeh r0, [r7, #0x16]
	movge r6, #1
	orrge r0, r0, #2
	strgeh r0, [r7, #0x16]
	bge _0203B060
	mov r6, #0
	mov r0, r10
	mov r1, r11
	mov r2, #2
	str r6, [r7, #0xc]
	bl FUN_0203c86c
_0203B060:
	ldr r0, _0203B864 ; =g3DSpriteCtrl
	mov r8, #2
	ldr r0, [r0]
	mov r1, r4
	mov r2, r8
	mov r3, r6
	bl FUN_ov16_02116cb4
	str r6, [sp]
	ldr r6, _0203B868 ; =g3DPlaneCtrl
	ldr r1, [sp, #0x10]
	ldr r0, [r6]
	add r2, r11, #1
	mov r3, r8
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldrh r0, [r7, #0xa]
	cmp r0, #0
	bne _0203B100
	ldrh r1, [r7, #0x16]
	ldr r0, _0203B86C ; =0x0000FFFB
	mov r2, #0x1f
	and r0, r1, r0
	strh r0, [r7, #0x16]
	ldr r0, [r7, #0x10]
	mov r1, r4
	cmp r0, #0
	ldr r0, _0203B864 ; =g3DSpriteCtrl
	movle r2, #0
	ldr r0, [r0]
	and r2, r2, #0xff
	bl FUN_ov16_02116d94
	ldr r0, [r7, #0x10]
	mov r3, #0x10
	cmp r0, #0
	ldr r0, _0203B868 ; =g3DPlaneCtrl
	movle r3, #0
	ldr r1, [sp, #0x10]
	ldr r0, [r0]
	add r2, r11, #1
	and r3, r3, #0xff
	b _0203B154
_0203B100:
	ldr r0, _0203B864 ; =g3DSpriteCtrl
	ldr r2, [r7, #0xc]
	ldr r0, [r0]
	mov r2, r2, asr #0xc
	mov r1, r4
	and r2, r2, #0xff
	bl FUN_ov16_02116d94
	add r2, r8, #0x840
	ldr r8, [r7, #0xc]
	ldr r0, [r6]
	umull r6, r4, r8, r2
	mov r3, r8, asr #0x1f
	mla r4, r3, r2, r4
	adds r3, r6, #0x800
	adc r2, r4, #0
	mov r3, r3, lsr #0xc
	orr r3, r3, r2, lsl #20
	mov r2, r3, asr #0xc
	and r3, r2, #0xff
	ldr r1, [sp, #0x10]
	add r2, r11, #1
_0203B154:
	bl _ZN12C3DPlaneCtrl8setAlphaEiih
_0203B158:
	ldrh r0, [r7, #0x16]
	ldr r8, _0203B854 ; 0x02099EF0
	tst r0, #0x80
	beq _0203B204
	ldr r0, _0203B858 ; =0x0209A2C0
	ldrsh r1, [r5, #0x94]
	ldr r0, [r0, #0x48]
	cmp r1, r0
	bne _0203B204
	ldrsb r0, [r7, #0x4c]
	cmp r0, #0
	beq _0203B198
	cmp r0, #1
	beq _0203B1BC
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203B198:
	ldrsb r1, [r7, #0x50]
	ldr r0, [r8]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	addeq sp, sp, #0x24
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r0, #0x84]
	ldmia r0, {r4, r6}
	b _0203B1C4
_0203B1BC:
	ldr r4, [r7, #0x50]
	ldr r6, [r7, #0x54]
_0203B1C4:
	ldrsb r0, [r7, #0x4d]
	mov r1, r11, lsl #0x18
	mov r2, r4
	str r0, [sp]
	ldr r0, [r8]
	mov r1, r1, asr #0x18
	mov r3, r6
	bl _ZN9CUtilGame20launchCornerKickBallEv
	cmp r0, #0
	beq _0203B204
	mov r0, r10
	mov r1, r11
	mov r2, #0x80
	bl FUN_0203c86c
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203B204:
	ldrh r4, [r7, #0x16]
	tst r4, #8
	beq _0203B2AC
	ldr r1, [r5, #0x84]
	ldr r0, _0203B854 ; 0x02099EF0
	ldrb r2, [r1, #0x1d]
	mov r1, r5
	mov r3, r9
	str r4, [sp]
	ldr r0, [r0]
	bl _ZN9CUtilGame24updateMatchHudAndEffectsEv
	ldr r1, [r5, #0x88]
	ldr r0, [r1]
	cmp r0, #0x80000000
	ldreq r0, [r1, #4]
	cmpeq r0, #0x80000000
	beq _0203B26C
	ldr r3, [r5, #0x84]
	ldr r2, [r5, #0x88]
	ldr r1, [r3]
	ldr r0, [r2]
	cmp r0, r1
	ldreq r1, [r3, #4]
	ldreq r0, [r2, #4]
	cmpeq r0, r1
	bne _0203B288
_0203B26C:
	mov r0, r10
	mov r1, r11
	mov r2, #8
	bl FUN_0203c86c
	ldr r1, [r5, #0x84]
	mov r0, #0
	strb r0, [r1, #0x1d]
_0203B288:
	ldr r0, _0203B858 ; =0x0209A2C0
	ldrsh r2, [r5, #0x94]
	ldr r1, [r0, #0x48]
	ldr r0, _0203B854 ; 0x02099EF0
	cmp r2, r1
	bne _0203B2AC
	ldr r0, [r0]
	mov r1, r5
	bl _ZN9CUtilGame30updateDribblingBallPosIfMovingEP4Unit
_0203B2AC:
	ldrh r0, [r7, #0x16]
	tst r0, #0x30
	beq _0203B528
	tst r0, #0x10
	ldrh r8, [r7, #0x40]
	ldr r0, _0203B854 ; 0x02099EF0
	beq _0203B318
	ldrsb r1, [r7]
	ldr r0, [r0]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203B328
	ldr r2, [r0, #0x84]
	ldr r1, [r2]
	str r1, [sp, #0x14]
	ldr r1, [r2, #4]
	str r1, [sp, #0x18]
	ldrh r1, [r7, #0x16]
	tst r1, #0x40
	ldrne r0, [r0, #0x84]
	ldrneh r0, [r0, #0x18]
	addne r0, r8, r0
	movne r0, r0, lsl #0x10
	movne r8, r0, lsr #0x10
	mov r0, #1
	str r0, [sp, #0xc]
	b _0203B328
_0203B318:
	ldr r0, [r7]
	str r0, [sp, #0x14]
	ldr r0, [r7, #4]
	str r0, [sp, #0x18]
_0203B328:
	ldrh r0, [r7, #0x16]
	ldr r4, [sp, #0x14]
	ldr r6, [sp, #0x18]
	tst r0, #0x600
	beq _0203B3B4
	ldr lr, _0203B870 ; =0x00001333
	tst r0, #0x200
	umull r12, r8, r9, lr
	mov r2, r9, asr #0x1f
	ldr r1, [r7, #0x3c]
	movne r3, #1
	mla r8, r2, lr, r8
	moveq r3, #0
	adds r2, r12, #0x800
	add r0, sp, #0x1c
	str r1, [sp]
	stmib sp, {r0, r3}
	ldr r0, _0203B854 ; 0x02099EF0
	ldr r1, [r5, #0x84]
	ldr r0, [r0]
	adc r8, r8, #0
	mov r2, r2, lsr #0xc
	add r3, sp, #0x14
	orr r2, r2, r8, lsl #20
	bl _ZN9CUtilGame23calcBallSpinCurveParamsEllllPlS0_
	cmp r0, #0
	ldrne r4, [sp, #0x1c]
	ldr r1, [sp, #0x14]
	ldrne r6, [sp, #0x20]
	ldr r0, [sp, #0x18]
	sub r1, r1, r4
	sub r0, r0, r6
	bl FX_Atan2Idx
	strh r0, [r7, #0x40]
	b _0203B408
_0203B3B4:
	mov r0, r8, asr #4
	mov r0, r0, lsl #1
	add r1, r0, #1
	mov r2, r1, lsl #1
	mov r1, r0, lsl #1
	ldr r3, _0203B874 ; =FX_SinCosTable_
	ldr r0, [r7, #0x3c]
	ldrsh r2, [r3, r2]
	ldrsh r1, [r3, r1]
	smull r8, r3, r0, r2
	smull r2, r1, r0, r1
	adds r8, r8, #0x800
	adc r0, r3, #0
	mov r3, r8, lsr #0xc
	orr r3, r3, r0, lsl #20
	add r4, r4, r3
	adds r2, r2, #0x800
	adc r0, r1, #0
	mov r1, r2, lsr #0xc
	orr r1, r1, r0, lsl #20
	add r6, r6, r1
_0203B408:
	ldr r1, [r5, #0x84]
	ldr r0, [r1]
	cmp r4, r0
	bne _0203B424
	ldr r0, [r1, #4]
	cmp r6, r0
	beq _0203B490
_0203B424:
	ldr r1, [r5, #0x88]
	ldr r0, [r1]
	cmp r0, #0x80000000
	ldrne r0, [r1, #4]
	cmpne r0, #0x80000000
	beq _0203B490
	str r4, [r1]
	ldr r0, [r5, #0x88]
	ldr r4, _0203B854 ; 0x02099EF0
	str r6, [r0, #4]
	ldr r1, [r5, #0x84]
	ldrh r0, [r7, #0x16]
	ldrb r2, [r1, #0x1d]
	mov r1, r5
	mov r3, r9
	str r0, [sp]
	ldr r0, [r4]
	bl _ZN9CUtilGame24updateMatchHudAndEffectsEv
	ldr r0, _0203B858 ; =0x0209A2C0
	ldrsh r1, [r5, #0x94]
	ldr r0, [r0, #0x48]
	cmp r1, r0
	bne _0203B4DC
	ldr r0, [r4]
	mov r1, r5
	bl _ZN9CUtilGame30updateDribblingBallPosIfMovingEP4Unit
	b _0203B4DC
_0203B490:
	ldr r0, [sp, #0xc]
	ldr r4, _0203B850 ; =g3DFieldSprite
	cmp r0, #0
	mov r6, #0
	beq _0203B4DC
	ldrsb r1, [r7]
	mov r0, #0x58
	mla r0, r1, r0, r10
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #8
	bne _0203B4DC
	ldr r0, [r5, #0x84]
	mov r1, r5
	ldrb r3, [r0, #0x1a]
	ldrb r2, [r0, #0x1d]
	str r6, [sp]
	ldr r0, [r4]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
_0203B4DC:
	ldrsh r2, [r7, #0x48]
	mov r1, #0
	cmp r2, #0
	beq _0203B528
	ble _0203B510
	add r0, r10, #0x1000
	ldr r0, [r0, #0x3e0]
	mov r0, r0, lsl #0x10
	sub r0, r2, r0, asr #16
	strh r0, [r7, #0x48]
	ldrsh r0, [r7, #0x48]
	cmp r0, #0
	strleh r1, [r7, #0x48]
_0203B510:
	add r0, r10, #0x1000
	ldr r2, [r7, #0x3c]
	ldr r1, [r7, #0x44]
	ldr r0, [r0, #0x3e0]
	mla r0, r1, r0, r2
	str r0, [r7, #0x3c]
_0203B528:
	mov r0, r10
	mov r1, r5
	mov r2, r7
	bl FUN_0203c75c
	ldrsh r2, [r7, #0x38]
	cmp r2, #0
	beq _0203B5B0
	cmp r2, #0
	mov r1, #1
	ble _0203B574
	add r0, r10, #0x1000
	ldr r0, [r0, #0x3e0]
	mov r0, r0, lsl #0x10
	sub r0, r2, r0, asr #16
	strh r0, [r7, #0x38]
	ldrsh r0, [r7, #0x38]
	cmp r0, #0
	movle r0, #0
	strleh r0, [r7, #0x38]
_0203B574:
	add r0, r10, #0x1000
	ldrsh r2, [r7, #0x36]
	ldr r0, [r0, #0x3e0]
	ldrh r3, [r7, #0x34]
	mul r0, r2, r0
	mov r0, r0, lsl #0x10
	add r0, r3, r0, lsr #16
	strh r0, [r7, #0x34]
	ldrh r2, [r7, #0x34]
	cmp r2, #0
	streqh r1, [r7, #0x34]
	beq _0203B5B0
	ldr r0, _0203B878 ; =0x00002710
	cmp r2, r0
	strhih r0, [r7, #0x34]
_0203B5B0:
	ldrh r0, [r7, #0x16]
	tst r0, #0x4000
	beq _0203B68C
	mov r8, #0
	b _0203B684
_0203B5C4:
	ldr r0, _0203B854 ; 0x02099EF0
	mov r1, r8
	ldr r0, [r0]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r6, r0
	cmpne r6, r5
	beq _0203B680
	bl _ZN4Unit10getTeamIdxEv
	mov r4, r0
	mov r0, r5
	bl _ZN4Unit10getTeamIdxEv
	cmp r4, r0
	beq _0203B680
	ldr r0, [r6, #0x84]
	add r1, sp, #0x14
	ldr r2, [r0, #4]
	ldr r0, [r0]
	mov r3, r1
	str r2, [sp, #0x18]
	str r0, [sp, #0x14]
	ldr r0, [r7, #0x18]
	str r0, [sp]
	ldr r0, _0203B854 ; 0x02099EF0
	ldr r2, [r5, #0x84]
	ldr r0, [r0]
	bl _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l
	ldr r0, [sp, #0x14]
	cmp r0, #0x80000000
	ldreq r0, [sp, #0x18]
	cmpeq r0, #0x80000000
	beq _0203B680
	mov r0, #0x58
	mla r0, r8, r0, r10
	ldr r4, [sp, #0x18]
	ldr r3, [sp, #0x14]
	ldr r2, [r6, #0x88]
	add r0, r0, #0x3a00
	stmia r2, {r3, r4}
	ldr r2, [r6, #0x84]
	ldrh r0, [r0, #0xd6]
	ldrb r2, [r2, #0x1d]
	mov r1, r6
	mov r3, r9
	str r0, [sp]
	ldr r0, _0203B854 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame24updateMatchHudAndEffectsEv
_0203B680:
	add r8, r8, #1
_0203B684:
	cmp r8, #0x16
	blt _0203B5C4
_0203B68C:
	ldrh r0, [r7, #0x16]
	ldr r6, _0203B850 ; =g3DFieldSprite
	mov r4, #0
	tst r0, #0x1000
	beq _0203B71C
	mov r8, r4
	add r0, r10, #0x1000
	b _0203B6D8
_0203B6AC:
	ldr r2, [r7, #0x20]
	ldr r1, [r7, #0x1c]
	add r3, r2, r1
	str r3, [r7, #0x20]
	ldr r2, [r7, #0x1c]
	ldr r1, [r7, #0x24]
	cmp r3, #0
	sub r1, r2, r1
	str r1, [r7, #0x1c]
	ble _0203B6E4
	add r8, r8, #1
_0203B6D8:
	ldr r1, [r0, #0x3e0]
	cmp r8, r1
	blo _0203B6AC
_0203B6E4:
	ldr r1, [r7, #0x20]
	mov r0, #0
	cmp r1, #0
	bgt _0203B710
	str r0, [r7, #0x20]
	str r0, [r7, #0x1c]
	str r0, [r7, #0x24]
	ldrh r1, [r7, #0x16]
	ldr r0, _0203B87C ; =0x0000EFFF
	and r0, r1, r0
	strh r0, [r7, #0x16]
_0203B710:
	ldr r1, [r7, #0x20]
	ldr r0, [r5, #0x84]
	str r1, [r0, #8]
_0203B71C:
	ldrh r0, [r7, #0x16]
	tst r0, #0x800
	beq _0203B7C0
	ldrsh r1, [r7, #0x30]
	cmp r1, #0
	ble _0203B754
	add r0, r10, #0x1000
	ldr r0, [r0, #0x3e0]
	mov r0, r0, lsl #0x10
	sub r0, r1, r0, asr #16
	strh r0, [r7, #0x30]
	ldrsh r0, [r7, #0x30]
	cmp r0, #0
	strleh r4, [r7, #0x30]
_0203B754:
	ldr r1, [r5, #0x84]
	add r0, r10, #0x1000
	ldrh r8, [r1, #0x18]
	ldr r2, [r0, #0x3e0]
	ldr r3, [r7, #0x2c]
	add r0, r8, #0xff
	add r0, r0, #0xff00
	mla r0, r3, r2, r0
	mov r0, r0, lsl #0x10
	mov r0, r0, lsr #0x10
	strh r0, [r1, #0x18]
	bl _Z16AngleToDirectiont
	ldr r2, [r5, #0x84]
	mov r1, r5
	strb r0, [r2, #0x1a]
	ldr r0, [r5, #0x84]
	ldrb r3, [r0, #0x1a]
	ldrb r2, [r0, #0x1d]
	str r4, [sp]
	ldr r0, [r6]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
	ldrsh r0, [r7, #0x30]
	cmp r0, #0
	ldreqh r1, [r7, #0x16]
	ldreq r0, _0203B880 ; =0x0000F7FF
	andeq r0, r1, r0
	streqh r0, [r7, #0x16]
_0203B7C0:
	ldrh r0, [r7, #0x16]
	tst r0, #0x2000
	beq _0203B83C
	ldr r2, [r5, #0x84]
	ldrb r0, [r7, #0x28]
	ldrb r1, [r2, #0x1d]
	cmp r0, r1
	beq _0203B7F8
	ldrb r3, [r2, #0x1a]
	mov r1, r5
	str r4, [sp]
	ldrb r2, [r7, #0x28]
	ldr r0, [r6]
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
_0203B7F8:
	ldrsh r1, [r7, #0x2a]
	cmp r1, #0
	ble _0203B824
	add r0, r10, #0x1000
	ldr r0, [r0, #0x3e0]
	mov r0, r0, lsl #0x10
	sub r0, r1, r0, asr #16
	strh r0, [r7, #0x2a]
	ldrsh r0, [r7, #0x2a]
	cmp r0, #0
	strleh r4, [r7, #0x2a]
_0203B824:
	ldrsh r0, [r7, #0x2a]
	cmp r0, #0
	ldreqh r1, [r7, #0x16]
	ldreq r0, _0203B884 ; =0x0000DFFF
	andeq r0, r1, r0
	streqh r0, [r7, #0x16]
_0203B83C:
	add r11, r11, #1
_0203B840:
	cmp r11, #0x16
	blt _0203AF44
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203B850: .word g3DFieldSprite
_0203B854: .word gUtilGame
_0203B858: .word gBall
_0203B85C: .word g2DGChar
_0203B860: .word 0x51EB851F
_0203B864: .word g3DSpriteCtrl
_0203B868: .word g3DPlaneCtrl
_0203B86C: .word 0x0000FFFB
_0203B870: .word 0x00001333
_0203B874: .word FX_SinCosTable_
_0203B878: .word 0x00002710
_0203B87C: .word 0x0000EFFF
_0203B880: .word 0x0000F7FF
_0203B884: .word 0x0000DFFF
	arm_func_end FUN_0203addc

	arm_func_start FUN_0203b888
FUN_0203b888: ; 0x0203B888
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	ldr r4, _0203B9EC ; =g3DFieldSprite
	mov r10, r0
	ldr r0, [r4]
	mov r1, #0xc
	bl FUN_ov1_020e500c
	mov r7, r0
	ldr r0, [r4]
	mov r1, #5
	bl FUN_ov1_020e500c
	mov r6, #0
	mov r11, #1
	ldr r5, _0203B9F0 ; =g3DSpriteCtrl
	ldr r4, _0203B9F4 ; =g3DPlaneCtrl
	b _0203B9C0
_0203B8C4:
	mov r0, #0x58
	mla r0, r6, r0, r10
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #1
	beq _0203B9BC
	ldr r0, _0203B9F8 ; =g2DGChar
	add r1, r6, #1
	ldr r0, [r0]
	bl FUN_020571e0
	mov r8, r0
	ldr r0, [r5]
	mov r1, r8
	mov r2, #2
	mov r3, r11
	bl FUN_ov16_02116cb4
	str r11, [sp]
	ldr r0, [r4]
	mov r1, r7
	add r2, r6, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r5]
	mov r1, r8
	mov r2, #0x1f
	bl FUN_ov16_02116d94
	ldr r0, [r4]
	mov r1, r7
	add r2, r6, #1
	mov r3, #0x10
	bl _ZN12C3DPlaneCtrl8setAlphaEiih
	ldr r0, _0203B9FC ; 0x02099EF0
	mov r1, r6
	ldr r0, [r0]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r8, r0
	beq _0203B9BC
	ldr r1, [r8, #0x84]
	cmp r1, #0
	movne r0, #0
	strne r0, [r1, #8]
	ldr r0, _0203BA00 ; =gLogicThink
	mov r1, r8
	bl _ZN11CLogicThink16getUnitMatchDataEP4Unit
	movs r9, r0
	beq _0203B9BC
	ldr r2, [r8, #0x88]
	ldrh r0, [r9, #0x30]
	ldrh r1, [r2, #0x1e]
	add r0, r0, r1
	strh r0, [r2, #0x1e]
	ldrb r0, [r9, #0x32]
	cmp r0, #0
	beq _0203B9A8
	mov r0, r8
	mov r1, #0x100
	bl _ZN4Unit13addFieldFlagsEt
_0203B9A8:
	mov r0, #0x80000000
	str r0, [r9, #0x28]
	str r0, [r9, #0x2c]
	mov r0, #0
	strb r0, [r9, #0x24]
_0203B9BC:
	add r6, r6, #1
_0203B9C0:
	cmp r6, #0x16
	blt _0203B8C4
	ldr r0, _0203B9EC ; =g3DFieldSprite
	mov r1, #0x1f
	ldr r0, [r0]
	bl FUN_ov1_020e19c0
	add r0, r10, #0x3ac0
	mov r1, #0
	mov r2, #0x790
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203B9EC: .word g3DFieldSprite
_0203B9F0: .word g3DSpriteCtrl
_0203B9F4: .word g3DPlaneCtrl
_0203B9F8: .word g2DGChar
_0203B9FC: .word gUtilGame
_0203BA00: .word gLogicThink
	arm_func_end FUN_0203b888

	arm_func_start _Z21SceneDirTriggerEffectPvi
_Z21SceneDirTriggerEffectPvi: ; 0x0203BA04
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	mov r11, r2
	mov r8, #0
	mov r9, r1
	mov r1, r8
	add r0, r10, #0x3ac0
	mov r2, #0x790
	bl MI_CpuFill8
	ldr r0, _0203BBE4 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame21getActiveTacticsStateEv
	cmp r0, #0
	beq _0203BA44
	bl _ZN13STacticsState10getTeamIdxEv
	mov r8, r0
_0203BA44:
	add r0, r10, #0xd6
	mov r6, #0
	add r5, r0, #0x3a00
	mvn r4, #1
	b _0203BB94
_0203BA58:
	ldr r0, _0203BBE4 ; 0x02099EF0
	mov r1, r6
	ldr r0, [r0]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r7, r0
	beq _0203BB90
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	beq _0203BB90
	mov r0, #0x58
	mla r0, r6, r0, r10
	add r2, r0, #0x3a00
	add r1, r0, #0x3000
	mov r0, #3
	strh r0, [r2, #0xd6]
	mov r0, #0x1f000
	str r0, [r1, #0xacc]
	mov r0, #0x64
	strh r0, [r2, #0xf4]
	mov r0, r7
	bl _ZN4Unit10getTeamIdxEv
	cmp r8, r0
	bne _0203BAD8
	mov r0, #0x58
	mul r0, r6, r0
	add r1, r10, r0
	add r2, r1, #0x3000
	mov r1, #4
	strb r1, [r2, #0xac8]
	ldrh r1, [r5, r0]
	orr r1, r1, #0x100
	strh r1, [r5, r0]
_0203BAD8:
	mov r0, #0x58
	mla r0, r6, r0, r10
	add r1, r0, #0x3000
	mov r0, #0
	strb r0, [r1, #0xac9]
	mov r0, r7
	bl _ZN4Unit10getTeamIdxEv
	cmp r0, #0
	mov r0, #0x58
	mla r0, r6, r0, r10
	add r1, r4, #1
	movne r1, r4
	add r0, r0, #0x3000
	strb r1, [r0, #0xad4]
	ldr r0, _0203BBE8 ; =gLogicThink
	mov r1, r7
	bl _ZN11CLogicThink16getUnitMatchDataEP4Unit
	cmp r0, #0
	beq _0203BB90
	cmp r9, #0
	beq _0203BB4C
	ldr r1, [r7, #0x84]
	ldr r2, [r1, #4]
	ldr r1, [r1]
	str r1, [r0, #0x28]
	str r2, [r0, #0x2c]
	ldr r1, [r7, #0x84]
	ldrb r1, [r1, #0x1a]
	strb r1, [r0, #0x24]
_0203BB4C:
	cmp r11, #0
	beq _0203BB78
	ldr r1, [r7, #0x88]
	ldrh r1, [r1, #0x1e]
	strh r1, [r0, #0x30]
	ldr r1, [r7, #0x84]
	ldrh r1, [r1, #0x16]
	tst r1, #0x100
	movne r1, #1
	moveq r1, #0
	strb r1, [r0, #0x32]
_0203BB78:
	ldr r2, [r7, #0x88]
	mov r1, #0
	strh r1, [r2, #0x1e]
	mov r0, r7
	mov r1, #0x100
	bl _ZN4Unit16removeFieldFlagsEt
_0203BB90:
	add r6, r6, #1
_0203BB94:
	cmp r6, #0x16
	blt _0203BA58
	mov r3, #0
	add r1, r10, #0x1300
	add r0, r10, #0x1000
	mov r5, #2
	mov r4, #0x1f000
	ldr r2, _0203BBE4 ; 0x02099EF0
	strh r3, [r1, #0xcc]
	strb r5, [r0, #0x3c0]
	str r4, [r0, #0x3c4]
	strb r3, [r0, #0x3c1]
	ldr r0, [r2]
	bl _ZN9CUtilGame27resetFieldAndDefenseTargetsEv
	ldr r0, _0203BBEC ; =g3DFieldSprite
	ldr r0, [r0]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	bl _Z24ResetPlayScreenBallPlanePv ; may be ov15 ; ov1(Mica)
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203BBE4: .word gUtilGame
_0203BBE8: .word gLogicThink
_0203BBEC: .word g3DFieldSprite
	arm_func_end _Z21SceneDirTriggerEffectPvi

	arm_func_start _Z21SceneDirCameraPresetAPviii
_Z21SceneDirCameraPresetAPviii: ; 0x0203BBF0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	ldr r5, _0203BD44 ; 0x02099EF0
	str r0, [sp]
	ldr r0, [r5]
	mov r10, r1
	cmp r0, #0
	str r3, [sp, #4]
	mov r9, r2
	addeq sp, sp, #8
	moveq r0, #0x16
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r10, #0
	addeq sp, sp, #8
	moveq r0, #0x16
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp]
	mov r7, #0
	add r6, r0, #0x3ac0
	mov r11, #0x58
	mvn r4, #0
_0203BC44:
	ldr r0, [r5]
	mov r1, r7
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	ldrnesh r1, [r0, #0x94]
	cmpne r1, r4
	ble _0203BD2C
	ldrsh r0, [r10, #0x94]
	cmp r1, r0
	bne _0203BD2C
	mul r0, r7, r11
	adds r8, r6, r0
	beq _0203BD2C
	ldrh r0, [r8, #0x16]
	cmn r9, #1
	orr r0, r0, #4
	strh r0, [r8, #0x16]
	bne _0203BC98
	ldr r0, [r8, #0xc]
	cmp r0, #0
	ble _0203BCAC
_0203BC98:
	cmp r9, #1
	bne _0203BCB4
	ldr r0, [r8, #0xc]
	cmp r0, #0x1f000
	blt _0203BCB4
_0203BCAC:
	mov r0, #0
	str r0, [sp, #4]
_0203BCB4:
	ldr r0, [sp, #4]
	strh r0, [r8, #0xa]
	cmp r0, #0
	bgt _0203BD0C
	mov r4, #0
	strh r4, [r8, #0xa]
	sub r0, r4, #1
	str r9, [r8, #0x10]
	cmp r9, r0
	bne _0203BCF4
	ldr r0, [sp]
	mov r1, r7
	mov r2, #2
	bl FUN_0203c86c
	str r4, [r8, #0xc]
	b _0203BD20
_0203BCF4:
	ldrh r1, [r8, #0x16]
	mov r0, #0x1f000
	orr r1, r1, #2
	strh r1, [r8, #0x16]
	str r0, [r8, #0xc]
	b _0203BD20
_0203BD0C:
	mov r1, r0
	mov r0, #0x1f000
	bl _s32_div_f
	mul r1, r0, r9
	str r1, [r8, #0x10]
_0203BD20:
	add sp, sp, #8
	mov r0, r7
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203BD2C:
	add r7, r7, #1
	cmp r7, #0x16
	blt _0203BC44
	mov r0, #0x16
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203BD44: .word gUtilGame
	arm_func_end _Z21SceneDirCameraPresetAPviii

	arm_func_start _Z21SceneDirCameraPresetBPvi
_Z21SceneDirCameraPresetBPvi: ; 0x0203BD48
	stmfd sp!, {r4, lr}
	add r2, r1, #2
	cmp r2, #1
	mov r2, #0
	bhi _0203BDA0
	mov r1, r1, lsl #0x18
	mov lr, r1, asr #0x18
	mov r4, r2
	mov r1, #0x58
_0203BD6C:
	mla r3, r4, r1, r0
	add r3, r3, #0x3a00
	ldrsb r12, [r3, #0xd4]
	cmp lr, r12
	bne _0203BD90
	ldrh r3, [r3, #0xd6]
	tst r3, #4
	movne r2, #1
	bne _0203BDC4
_0203BD90:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203BD6C
	b _0203BDC4
_0203BDA0:
	cmp r1, #0x16
	moveq r0, r2
	ldmeqfd sp!, {r4, pc}
	mov r3, #0x58
	mla r0, r1, r3, r0
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #4
	movne r2, #1
_0203BDC4:
	mov r0, r2
	ldmfd sp!, {r4, pc}
	arm_func_end _Z21SceneDirCameraPresetBPvi

	arm_func_start _Z21SceneDirCameraPresetCPvii
_Z21SceneDirCameraPresetCPvii: ; 0x0203BDCC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x14
	ldr r6, _0203BF30 ; 0x02099EF0
	mov r11, r0
	ldr r0, [r6]
	str r2, [sp, #4]
	cmp r0, #0
	str r3, [sp, #8]
	addeq sp, sp, #0x14
	mvneq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r8, #0
	mov r0, r1
	mov r1, r8
	bl _Z18FindActiveUnitByNoii
	mov r9, r0
	add r7, r11, #0x3ac0
	mov r4, #0x58
	mvn r5, #0
_0203BE18:
	ldr r0, [r6]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	ldrnesh r1, [r0, #0x94]
	cmpne r1, r5
	ble _0203BF18
	ldrsh r0, [r9, #0x94]
	cmp r1, r0
	bne _0203BF18
	mul r0, r8, r4
	adds r10, r7, r0
	beq _0203BF18
	mov r0, r9
	bl _ZN4Unit14clearWaypointsEv
	ldrh r0, [r10, #0x16]
	ldr r4, [r9, #0x88]
	mov r1, r8
	tst r0, #8
	orreq r0, r0, #8
	streqh r0, [r10, #0x16]
	ldreqb r0, [r10, #8]
	mov r2, #0x10
	addeq r0, r0, #1
	streqb r0, [r10, #8]
	mov r0, r11
	bl FUN_0203c86c
	mov r0, r11
	mov r1, r8
	mov r2, #0x40
	bl FUN_0203c86c
	mov r5, #0
	mov r0, r10
	mov r1, r5
	mov r2, #8
	bl MI_CpuFill8
	mov r1, r5
	mov r5, #0xc
	add r0, r10, #0x3c
	mov r2, r5
	bl MI_CpuFill8
	ldr r1, [sp, #0x38]
	ldr r0, _0203BF30 ; 0x02099EF0
	str r1, [sp]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	ldr r0, [r0]
	add r1, sp, #0xc
	bl _ZN9CUtilGame16scriptToFieldPosEP8FieldPosiii
	cmp r0, #0
	addeq sp, sp, #0x14
	subeq r0, r5, #0xd
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r1, [sp, #0xc]
	mov r0, r8
	str r1, [r4]
	ldr r1, [sp, #0x10]
	str r1, [r4, #4]
	ldr r1, [sp, #0xc]
	str r1, [r10, #0x3c]
	ldr r1, [sp, #0x10]
	add sp, sp, #0x14
	str r1, [r10, #0x40]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203BF18:
	add r8, r8, #1
	cmp r8, #0x16
	blt _0203BE18
	mvn r0, #0
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203BF30: .word gUtilGame
	arm_func_end _Z21SceneDirCameraPresetCPvii

	arm_func_start _Z21SceneDirCameraPresetDPvi
_Z21SceneDirCameraPresetDPvi: ; 0x0203BF34
	cmn r1, #1
	ble _0203BF44
	cmp r1, #0x16
	blt _0203BF4C
_0203BF44:
	mov r0, #0
	bx lr
_0203BF4C:
	mov r2, #0x58
	mla r0, r1, r2, r0
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #8
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _Z21SceneDirCameraPresetDPvi

	arm_func_start _Z20SceneDirIsCameraBusyPv
_Z20SceneDirIsCameraBusyPv: ; 0x0203BF6C
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xc
	ldr r4, _0203C224 ; 0x02099EF0
	mov r10, r0
	ldr r0, [r4]
	ldr r11, [sp, #0x34]
	cmp r0, #0
	str r3, [sp, #4]
	mov r4, r2
	addeq sp, sp, #0xc
	mvneq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r1, r4
	addeq sp, sp, #0xc
	mvneq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r8, #0x16
	sub r0, r8, #0x17
	cmp r1, r0
	movle r6, r0
	mov r9, r8
	movle r8, r6
	ble _0203BFE8
	mov r0, r1
	mov r1, #0
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	addeq sp, sp, #0xc
	subeq r0, r8, #0x17
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrsh r6, [r0, #0x94]
_0203BFE8:
	mov r5, #0
	mov r0, r4
	mov r1, r5
	bl _Z18FindActiveUnitByNoii
	str r0, [sp, #8]
	cmp r0, #0
	addeq sp, sp, #0xc
	subeq r0, r5, #1
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrsh r7, [r0, #0x94]
	mvn r4, #0
	b _0203C050
_0203C018:
	ldr r0, _0203C224 ; 0x02099EF0
	mov r1, r5
	ldr r0, [r0]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	ldrnesh r1, [r0, #0x94]
	cmpne r1, r4
	ble _0203C04C
	ldrsh r0, [r0, #0x94]
	cmp r1, r6
	moveq r8, r5
	cmp r0, r7
	moveq r9, r5
_0203C04C:
	add r5, r5, #1
_0203C050:
	cmp r5, #0x16
	blt _0203C018
	cmp r8, #0x16
	cmpne r9, #0x16
	addeq sp, sp, #0xc
	mvneq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp, #8]
	bl _ZN4Unit14clearWaypointsEv
	mov r1, #0x58
	mul r0, r9, r1
	add r2, r10, #0x3ac0
	adds r4, r2, r0
	addeq sp, sp, #0xc
	sub r0, r1, #0x59
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r6, r0
	bne _0203C104
	mov r0, r10
	mov r1, r9
	mov r2, #0x10
	bl FUN_0203c86c
	mov r0, r10
	mov r1, r9
	mov r2, #0x20
	bl FUN_0203c86c
	mov r0, r10
	mov r1, r9
	mov r2, #0x40
	bl FUN_0203c86c
	mov r5, #0
	mov r6, #0xc
	add r0, r4, #0x3c
	mov r1, r5
	mov r2, r6
	bl MI_CpuFill8
	mov r0, r4
	mov r1, r5
	mov r2, #8
	bl MI_CpuFill8
	add r0, r4, #0x3c
	mov r2, r6
	mov r1, r5
	bl MI_CpuFill8
	b _0203C1F0
_0203C104:
	ldrh r0, [r4, #0x16]
	tst r0, #0x10
	bne _0203C128
	orr r0, r0, #0x10
	strh r0, [r4, #0x16]
	ldrb r0, [r4, #8]
	add r0, r0, #2
	strb r0, [r4, #8]
	b _0203C144
_0203C128:
	ldrsb r2, [r4]
	add r0, r10, #0x2c8
	add r3, r0, #0x3800
	mul r1, r2, r1
	ldrb r0, [r3, r1]
	sub r0, r0, #3
	strb r0, [r3, r1]
_0203C144:
	mov r0, r10
	mov r1, r9
	mov r2, #8
	bl FUN_0203c86c
	mov r0, r10
	mov r1, r9
	mov r2, #0x40
	bl FUN_0203c86c
	ldr r6, [sp, #0x30]
	ldr r0, [sp, #4]
	ldr r2, _0203C228 ; =0xB60B60B7
	mov r7, r6, lsl #0x10
	mov r5, r0, lsl #0xc
	smull r1, r0, r2, r7
	cmp r11, #1
	mov r3, #0x58
	add r0, r0, r6, lsl #16
	mov r1, r7, lsr #0x1f
	add r0, r1, r0, asr #8
	strb r8, [r4]
	strh r0, [r4, #0x40]
	add r0, r10, #0x2c8
	str r5, [r4, #0x3c]
	mul r1, r8, r3
	add r2, r0, #0x3800
	ldrb r0, [r2, r1]
	mov r5, #1
	moveq r11, #0x200
	add r0, r0, #3
	strb r0, [r2, r1]
	beq _0203C1CC
	cmp r11, #2
	moveq r11, #0x400
	movne r11, #0
_0203C1CC:
	mov r0, r10
	mov r1, r9
	mov r2, r11
	bl FUN_0203cd48
	ldr r0, [sp, #0x38]
	cmp r0, #0
	ldreqh r0, [r4, #0x16]
	orreq r0, r0, #0x40
	streqh r0, [r4, #0x16]
_0203C1F0:
	ldr r0, [sp, #8]
	mov r2, #1
	ldr r0, [r0, #0x84]
	ldr r1, [sp, #8]
	ldrb r3, [r0, #0x1a]
	ldr r0, _0203C22C ; =g3DFieldSprite
	str r2, [sp]
	ldr r0, [r0]
	mov r2, r5
	bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
	mov r0, r9
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203C224: .word gUtilGame
_0203C228: .word 0xB60B60B7
_0203C22C: .word g3DFieldSprite
	arm_func_end _Z20SceneDirIsCameraBusyPv

	arm_func_start _ZN15CSceneDirection10cameraPanAEiiiiiii
_ZN15CSceneDirection10cameraPanAEiiiiiii: ; 0x0203C230
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0xc
	mov r8, #0
	mov r4, r0
	mov r0, r1
	mov r1, r8
	mov r10, r2
	mov r7, r3
	ldr r9, [sp, #0x3c]
	bl _Z18FindActiveUnitByNoii
	movs r6, r0
	ldrne r0, _0203C3EC ; =0x0209A7FC
	cmpne r0, #0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r0, [sp, #0x30]
	ldr r5, _0203C3F0 ; 0x02099EF0
	str r0, [sp]
	ldr r0, [r5]
	add r1, sp, #4
	mov r2, r10
	mov r3, r7
	bl _ZN9CUtilGame16scriptToFieldPosEP8FieldPosiii
	cmp r0, #0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r6
	bl _ZN4Unit14clearWaypointsEv
	sub r7, r8, #1
	mvn r10, #0
	b _0203C2D8
_0203C2AC:
	ldr r0, [r5]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	ldrnesh r1, [r0, #0x94]
	cmpne r1, r10
	ble _0203C2D4
	ldrsh r0, [r6, #0x94]
	cmp r1, r0
	moveq r7, r8
_0203C2D4:
	add r8, r8, #1
_0203C2D8:
	cmp r8, #0x16
	blt _0203C2AC
	cmn r7, #1
	addle sp, sp, #0xc
	ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	mov r1, #0x58
	mul r0, r7, r1
	add r2, r4, #0x3ac0
	adds r5, r2, r0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	ldrh r0, [r5, #0x16]
	tst r0, #0x10
	bne _0203C328
	orr r0, r0, #0x20
	strh r0, [r5, #0x16]
	ldrb r0, [r5, #8]
	add r0, r0, #2
	strb r0, [r5, #8]
	b _0203C360
_0203C328:
	ldrsb r2, [r5]
	add r0, r4, #0x2c8
	add r6, r0, #0x3800
	mul r3, r2, r1
	ldrb r1, [r6, r3]
	ldr r0, _0203C3F4 ; =0x0000FFEF
	sub r1, r1, #3
	strb r1, [r6, r3]
	ldrh r1, [r5, #0x16]
	and r0, r1, r0
	strh r0, [r5, #0x16]
	ldrh r0, [r5, #0x16]
	orr r0, r0, #0x20
	strh r0, [r5, #0x16]
_0203C360:
	mov r0, r4
	mov r1, r7
	mov r2, #8
	bl FUN_0203c86c
	mov r0, r4
	mov r1, r7
	mov r2, #0x40
	bl FUN_0203c86c
	ldr r6, [sp, #0x38]
	cmp r9, #1
	mov r1, r6, lsl #0x10
	ldr r2, _0203C3F8 ; =0xB60B60B7
	mov r0, r1, lsr #0x1f
	smull r1, r8, r2, r1
	add r8, r8, r6, lsl #16
	add r8, r0, r8, asr #8
	ldr r3, [sp, #0x34]
	strh r8, [r5, #0x40]
	mov r0, r3, lsl #0xc
	str r0, [r5, #0x3c]
	ldr r0, [sp, #4]
	moveq r9, #0x200
	str r0, [r5]
	ldr r0, [sp, #8]
	str r0, [r5, #4]
	beq _0203C3D4
	cmp r9, #2
	moveq r9, #0x400
	movne r9, #0
_0203C3D4:
	mov r0, r4
	mov r1, r7
	mov r2, r9
	bl FUN_0203cd48
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_0203C3EC: .word gFieldBounds
_0203C3F0: .word gUtilGame
_0203C3F4: .word 0x0000FFEF
_0203C3F8: .word 0xB60B60B7
	arm_func_end _ZN15CSceneDirection10cameraPanAEiiiiiii

	arm_func_start _Z19SceneDirCameraMoveAPviii
_Z19SceneDirCameraMoveAPviii: ; 0x0203C3FC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	ldr r4, _0203C4E0 ; 0x02099EF0
	str r0, [sp]
	ldr r0, [r4]
	mov r10, r1
	cmp r0, #0
	mov r9, r2
	mov r11, r3
	mvneq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r10, r9
	mvneq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mvn r7, #0
	mov r8, r7
	mov r6, #0
_0203C43C:
	ldr r0, [r4]
	mov r1, r6
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r5, r0
	beq _0203C470
	bl _ZN4Unit12getRawUnitIdEv
	cmp r10, r0
	moveq r7, r6
	beq _0203C470
	mov r0, r5
	bl _ZN4Unit12getRawUnitIdEv
	cmp r9, r0
	moveq r8, r6
_0203C470:
	add r6, r6, #1
	cmp r6, #0x16
	blt _0203C43C
	mvn r0, #0
	cmp r7, r0
	cmpne r8, r0
	mvneq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r1, #0x58
	mul r2, r7, r1
	ldr r1, [sp]
	add r1, r1, #0x3ac0
	adds r2, r1, r2
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrh r0, [r2, #0x16]
	cmp r11, #0
	orr r0, r0, #0x80
	strh r0, [r2, #0x16]
	strb r8, [r2, #0x50]
	blt _0203C4C8
	cmp r11, #1
	ble _0203C4CC
_0203C4C8:
	mov r11, #0
_0203C4CC:
	strb r11, [r2, #0x4d]
	mov r1, #0
	mov r0, r7
	strb r1, [r2, #0x4c]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203C4E0: .word gUtilGame
	arm_func_end _Z19SceneDirCameraMoveAPviii

	arm_func_start _Z19SceneDirCameraMoveBPviii
_Z19SceneDirCameraMoveBPviii: ; 0x0203C4E4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x10
	ldr r5, _0203C5D0 ; 0x02099EF0
	mov r10, r1
	ldr r1, [r5]
	ldr r9, [sp, #0x38]
	cmp r1, #0
	str r3, [sp, #4]
	mov r11, r2
	addeq sp, sp, #0x10
	mvneq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r8, #0
	add r6, r0, #0x3ac0
	mov r4, #0x58
_0203C520:
	ldr r0, [r5]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203C5B8
	bl _ZN4Unit12getRawUnitIdEv
	cmp r10, r0
	bne _0203C5B8
	mul r0, r8, r4
	adds r7, r6, r0
	beq _0203C5B8
	ldr r1, [sp, #0x3c]
	ldr r0, _0203C5D0 ; 0x02099EF0
	str r1, [sp]
	ldr r0, [r0]
	ldr r3, [sp, #4]
	add r1, sp, #8
	mov r2, r11
	bl _ZN9CUtilGame16scriptToFieldPosEP8FieldPosiii
	cmp r0, #0
	ldrne r0, [sp, #8]
	strne r0, [r7, #0x50]
	ldrne r0, [sp, #0xc]
	strne r0, [r7, #0x54]
	ldrh r0, [r7, #0x16]
	cmp r9, #0
	orr r0, r0, #0x80
	strh r0, [r7, #0x16]
	blt _0203C59C
	cmp r9, #1
	ble _0203C5A0
_0203C59C:
	mov r9, #0
_0203C5A0:
	strb r9, [r7, #0x4d]
	mov r1, #1
	add sp, sp, #0x10
	mov r0, r8
	strb r1, [r7, #0x4c]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203C5B8:
	add r8, r8, #1
	cmp r8, #0x16
	blt _0203C520
	mvn r0, #0
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203C5D0: .word gUtilGame
	arm_func_end _Z19SceneDirCameraMoveBPviii

	arm_func_start FUN_0203c5d4
FUN_0203c5d4: ; 0x0203C5D4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r1, _0203C6B8 ; 0x02099EF0
	mov r7, r0
	ldr r0, [r1]
	cmp r0, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0203C6BC ; =0x0209A2C0
	mov r4, #1
	ldr r0, [r0, #0x4c]
	sub r5, r4, #2
	bl _Z7GetUniti
	movs r1, r0
	beq _0203C63C
	ldr r0, _0203C6C0 ; =g3DFieldSprite
	ldr r0, [r0]
	bl FUN_ov1_020e2830
	mov r1, r5
	cmp r0, r1
	ble _0203C63C
	mov r1, #0x58
	mla r1, r0, r1, r7
	add r0, r1, #0x3b00
	ldrsb r4, [r0, #0xc]
	cmp r4, #0
	ldreqsb r5, [r0, #0x10]
_0203C63C:
	ldr r0, _0203C6B8 ; 0x02099EF0
	ldr r0, [r0]
	bl _ZN9CUtilGame21findNearestUnitToBallEv
	bl _Z7GetUniti
	movs r6, r0
	beq _0203C6B0
	ldr r0, _0203C6C0 ; =g3DFieldSprite
	mov r1, r6
	ldr r0, [r0]
	bl FUN_ov1_020e2830
	cmn r0, #1
	movle r0, #0
	ldmlefd sp!, {r3, r4, r5, r6, r7, pc}
	mov r1, #0x58
	mla r1, r0, r1, r7
	add r1, r1, #0x3a00
	ldrh r1, [r1, #0xd6]
	tst r1, #2
	beq _0203C6B0
	cmp r4, #1
	beq _0203C69C
	cmp r4, #0
	cmpeq r5, r0
	bne _0203C6B0
_0203C69C:
	mov r0, r6
	bl _ZN4Unit14isActionLockedEv
	cmp r0, #0
	moveq r0, r6
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
_0203C6B0:
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0203C6B8: .word gUtilGame
_0203C6BC: .word gBall
_0203C6C0: .word g3DFieldSprite
	arm_func_end FUN_0203c5d4

	arm_func_start _Z23SceneDirCameraApplyMovePv
_Z23SceneDirCameraApplyMovePv: ; 0x0203C6C4
	cmn r1, #1
	ble _0203C6D4
	cmp r1, #0x16
	blt _0203C6DC
_0203C6D4:
	mov r0, #0
	bx lr
_0203C6DC:
	mov r2, #0x58
	mla r0, r1, r2, r0
	add r0, r0, #0x3a00
	ldrh r1, [r0, #0xd6]
	mov r0, #0
	mov r3, #1
	tst r1, #0x80
	bne _0203C730
	ldr r1, _0203C758 ; =0x0209A2C0
	mov r12, r0
	ldrb r2, [r1, #0x5a]
	cmp r2, #2
	beq _0203C728
	ldrb r1, [r1, #0x5b]
	tst r1, #1
	movne r1, r3
	moveq r1, r0
	cmp r1, #0
	moveq r12, #1
_0203C728:
	cmp r12, #0
	moveq r3, #0
_0203C730:
	cmp r3, #0
	bxeq lr
	ldr r1, _0203C758 ; =0x0209A2C0
	ldr r1, [r1, #0x48]
	cmp r1, #0
	movge r1, #1
	movlt r1, #0
	cmp r1, #0
	moveq r0, #1
	bx lr
_0203C758: .word gBall
	arm_func_end _Z23SceneDirCameraApplyMovePv

	arm_func_start FUN_0203c75c
FUN_0203c75c: ; 0x0203C75C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	ldr r11, _0203C868 ; 0x02099EF0
	mov r4, r0
	ldr r0, [r11]
	mov r10, r1
	mov r9, r2
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	addne sp, sp, #8
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r10, #0
	cmpne r9, #0
	addeq sp, sp, #8
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrh r0, [r9, #0x16]
	tst r0, #2
	addeq sp, sp, #8
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r5, r4, #0x3ac0
	mov r6, #0
	add r4, r4, #0x1300
_0203C7B4:
	mov r0, #0x58
	mul r0, r6, r0
	adds r7, r5, r0
	beq _0203C854
	ldrh r0, [r7, #0x16]
	tst r0, #1
	beq _0203C854
	tst r0, #2
	beq _0203C854
	ldr r0, [r11]
	mov r1, r6
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r8, r0
	beq _0203C854
	bl _ZN4Unit9isOnFieldEv
	cmp r0, #0
	beq _0203C854
	ldrb r1, [r7, #8]
	ldrsb r0, [r7, #9]
	adds r0, r1, r0
	movmi r0, #0
	bmi _0203C814
	cmp r0, #0xff
	movgt r0, #0xff
_0203C814:
	and r2, r0, #0xff
	ldrb r1, [r9, #8]
	ldrsb r0, [r9, #9]
	adds r1, r1, r0
	movmi r1, #0
	bmi _0203C834
	cmp r1, #0xff
	movgt r1, #0xff
_0203C834:
	str r2, [sp]
	ldrsh r0, [r4, #0xcc]
	mov r2, r8
	and r3, r1, #0xff
	str r0, [sp, #4]
	ldr r0, [r11]
	mov r1, r10
	bl _ZN9CUtilGame26updateUnitDefenseMarkThinkEP4Unit
_0203C854:
	add r6, r6, #1
	cmp r6, #0x16
	blt _0203C7B4
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203C868: .word gUtilGame
	arm_func_end FUN_0203c75c

	arm_func_start FUN_0203c86c
FUN_0203c86c: ; 0x0203C86C
	stmfd sp!, {r3, r4, r5, lr}
	cmp r1, #0
	ldmltfd sp!, {r3, r4, r5, pc}
	cmp r1, #0x16
	ldmgefd sp!, {r3, r4, r5, pc}
	mov lr, #0x58
	mul r3, r1, lr
	add r1, r0, #0xd6
	add r1, r1, #0x3a00
	ldrh r4, [r1, r3]
	and r4, r2, r4
	cmp r4, #0x20
	bgt _0203C8D4
	bge _0203C95C
	cmp r4, #8
	bgt _0203C8C8
	cmp r4, #2
	ldmltfd sp!, {r3, r4, r5, pc}
	cmpne r4, #4
	beq _0203C970
	cmp r4, #8
	beq _0203C8F0
	ldmfd sp!, {r3, r4, r5, pc}
_0203C8C8:
	cmp r4, #0x10
	beq _0203C908
	ldmfd sp!, {r3, r4, r5, pc}
_0203C8D4:
	cmp r4, #0x40
	bgt _0203C8E4
	beq _0203C970
	ldmfd sp!, {r3, r4, r5, pc}
_0203C8E4:
	cmp r4, #0x80
	beq _0203C970
	ldmfd sp!, {r3, r4, r5, pc}
_0203C8F0:
	add r0, r0, #0x2c8
	add r4, r0, #0x3800
	ldrb r0, [r4, r3]
	sub r0, r0, #1
	strb r0, [r4, r3]
	b _0203C970
_0203C908:
	add r12, r0, #0x2c8
	add r5, r12, #0x3800
	ldrb r4, [r5, r3]
	add r12, r0, r3
	add r12, r12, #0x3a00
	sub r4, r4, #2
	strb r4, [r5, r3]
	ldrsb r4, [r12, #0xc0]
	sub r12, lr, #0x59
	cmp r4, r12
	bgt _0203C93C
	cmp r4, #0x16
	bge _0203C970
_0203C93C:
	mov r12, #0x58
	mul r12, r4, r12
	add r0, r0, #0x2c8
	add lr, r0, #0x3800
	ldrb r0, [lr, r12]
	sub r0, r0, #3
	strb r0, [lr, r12]
	b _0203C970
_0203C95C:
	add r0, r0, #0x2c8
	add r12, r0, #0x3800
	ldrb r0, [r12, r3]
	sub r0, r0, #2
	strb r0, [r12, r3]
_0203C970:
	ldrh r12, [r1, r3]
	mvn r0, r2
	mov r0, r0, lsl #0x10
	and r0, r12, r0, lsr #16
	strh r0, [r1, r3]
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end FUN_0203c86c

	arm_func_start _ZN15CSceneDirection11cameraZoomAEii
_ZN15CSceneDirection11cameraZoomAEii: ; 0x0203C988
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	ldr r7, _0203CA34 ; 0x02099EF0
	mov r6, r0
	ldr r0, [r7]
	mov r5, r1
	mov r4, r2
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	add r0, r5, #2
	cmp r0, #1
	bhi _0203C9F0
	mov r0, r4, lsl #0x10
	mov r1, r5, lsl #0x18
	mov r2, r0, lsr #0x10
	mov r7, #0
	mov r4, r1, asr #0x18
	mov r0, #0x58
_0203C9CC:
	mla r1, r7, r0, r6
	add r1, r1, #0x3a00
	ldrsb r3, [r1, #0xd4]
	add r7, r7, #1
	cmp r4, r3
	streqh r2, [r1, #0xf4]
	cmp r7, #0x16
	blt _0203C9CC
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0203C9F0:
	mov r8, #0
_0203C9F4:
	ldr r0, [r7]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203CA24
	bl _ZN4Unit12getRawUnitIdEv
	cmp r5, r0
	moveq r0, #0x58
	mlaeq r0, r8, r0, r6
	addeq r0, r0, #0x3a00
	streqh r4, [r0, #0xf4]
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
_0203CA24:
	add r8, r8, #1
	cmp r8, #0x16
	blt _0203C9F4
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0203CA34: .word gUtilGame
	arm_func_end _ZN15CSceneDirection11cameraZoomAEii

	arm_func_start _ZN15CSceneDirection11cameraZoomBEhi
_ZN15CSceneDirection11cameraZoomBEhi: ; 0x0203CA38
	ldr r3, _0203CA80 ; 0x02099EF0
	ldr r3, [r3]
	cmp r3, #0
	bxeq lr
	cmp r1, #0
	beq _0203CA68
	cmp r1, #1
	addeq r3, r0, #0x1000
	addeq r0, r0, #0x1300
	streqb r1, [r3, #0x3c1]
	streqh r2, [r0, #0xcc]
	bx lr
_0203CA68:
	add r2, r0, #0x1000
	add r0, r0, #0x1300
	mov r3, #0
	strb r1, [r2, #0x3c1]
	strh r3, [r0, #0xcc]
	bx lr
_0203CA80: .word gUtilGame
	arm_func_end _ZN15CSceneDirection11cameraZoomBEhi

	arm_func_start _Z23SceneDirCameraFocusUnitPvi
_Z23SceneDirCameraFocusUnitPvi: ; 0x0203CA84
	stmfd sp!, {r3, r4, r5, lr}
	ldr r0, _0203CAB0 ; =gLogicThink
	mov r5, r2
	mov r4, r3
	bl _ZN11CLogicThink16getUnitMatchDataEP4Unit
	cmp r0, #0
	strneb r5, [r0, #0x1f]
	ldrne r1, [sp, #0x10]
	strneb r4, [r0, #0x20]
	strneh r1, [r0, #0x22]
	ldmfd sp!, {r3, r4, r5, pc}
_0203CAB0: .word gLogicThink
	arm_func_end _Z23SceneDirCameraFocusUnitPvi

	arm_func_start _ZN15CSceneDirection13cameraTargetAEi
_ZN15CSceneDirection13cameraTargetAEi: ; 0x0203CAB4
	add r0, r0, #0x1000
	cmp r1, #0
	ldrb r1, [r0, #0x3c0]
	andeq r1, r1, #0xfe
	orrne r1, r1, #1
	strb r1, [r0, #0x3c0]
	bx lr
	arm_func_end _ZN15CSceneDirection13cameraTargetAEi

	arm_func_start _Z21SceneDirCameraTargetBPvii
_Z21SceneDirCameraTargetBPvii: ; 0x0203CAD0
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	add r12, r5, #0x1000
	ldrb r0, [r12, #0x3c0]
	mov r4, r1
	tst r0, #4
	ldmnefd sp!, {r3, r4, r5, pc}
	orr lr, r0, #4
	add r3, r5, #0x1300
	strb lr, [r12, #0x3c0]
	strh r2, [r3, #0xc2]
	cmp r2, #0
	add r0, r5, #0x13c0
	bgt _0203CB40
	mov r2, #0
	sub r1, r2, #1
	cmp r4, r1
	and r1, lr, #0xff
	andeq r1, r1, #0xfd
	strh r2, [r3, #0xc2]
	streq r2, [r12, #0x3c4]
	streqb r1, [r0]
	orrne r2, r1, #2
	movne r1, #0x1f000
	strneb r2, [r0]
	strne r1, [r12, #0x3c4]
	str r4, [r12, #0x3c8]
	ldmfd sp!, {r3, r4, r5, pc}
_0203CB40:
	mov r1, r2
	mov r0, #0x1f000
	bl _s32_div_f
	mul r1, r0, r4
	add r0, r5, #0x1000
	str r1, [r0, #0x3c8]
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _Z21SceneDirCameraTargetBPvii

	arm_func_start _Z21SceneDirCameraTargetCPvi
_Z21SceneDirCameraTargetCPvi: ; 0x0203CB5C
	add r0, r0, #0x1000
	ldrb r0, [r0, #0x3c0]
	tst r0, #4
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _Z21SceneDirCameraTargetCPvi

	arm_func_start _ZN15CSceneDirection17setMatchSceneFlagEi
_ZN15CSceneDirection17setMatchSceneFlagEi: ; 0x0203CB74
	add r0, r0, #0x1000
	cmp r1, #0
	ldrb r1, [r0, #0x3c0]
	orrne r1, r1, #0x10
	andeq r1, r1, #0xef
	strb r1, [r0, #0x3c0]
	bx lr
	arm_func_end _ZN15CSceneDirection17setMatchSceneFlagEi

	arm_func_start _Z21SceneDirGetCameraCtrlv
_Z21SceneDirGetCameraCtrlv: ; 0x0203CB90
	add r0, r0, #0x1000
	ldrb r0, [r0, #0x3c0]
	tst r0, #0x10
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _Z21SceneDirGetCameraCtrlv

	arm_func_start _ZN15CSceneDirection13cameraTargetDEii
_ZN15CSceneDirection13cameraTargetDEii: ; 0x0203CBA8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r7, r0
	mov r6, r1
	cmp r2, #1
	beq _0203CBC8
	cmp r2, #2
	beq _0203CBD0
	b _0203CBD8
_0203CBC8:
	mov r5, #0x200
	b _0203CBDC
_0203CBD0:
	mov r5, #0x400
	b _0203CBDC
_0203CBD8:
	mov r5, #0
_0203CBDC:
	add r0, r6, #2
	cmp r0, #1
	bhi _0203CC24
	mov r4, #0
	mov r8, #0x58
_0203CBF0:
	mla r0, r4, r8, r7
	add r0, r0, #0x3a00
	ldrsb r0, [r0, #0xd4]
	cmp r6, r0
	bne _0203CC14
	mov r0, r7
	mov r1, r4
	mov r2, r5
	bl FUN_0203cd48
_0203CC14:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203CBF0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0203CC24:
	ldr r4, _0203CC70 ; 0x02099EF0
	mov r8, #0
_0203CC2C:
	ldr r0, [r4]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203CC60
	bl _ZN4Unit12getRawUnitIdEv
	cmp r6, r0
	bne _0203CC60
	mov r0, r7
	mov r1, r8
	mov r2, r5
	bl FUN_0203cd48
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0203CC60:
	add r8, r8, #1
	cmp r8, #0x16
	blt _0203CC2C
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0203CC70: .word gUtilGame
	arm_func_end _ZN15CSceneDirection13cameraTargetDEii

	arm_func_start _ZN15CSceneDirection13cameraTargetEEiii
_ZN15CSceneDirection13cameraTargetEEiii: ; 0x0203CC74
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	ldr r4, _0203CD3C ; =0xFFFFD8F0
	mov r6, r2
	mov r8, r0
	cmp r6, r4
	ldr r0, _0203CD40 ; =0x00002710
	movlt r6, r4
	cmp r6, r0
	mov r7, r1
	movgt r6, r0
	add r0, r7, #2
	mov r5, r3
	cmp r0, #1
	bhi _0203CCEC
	mov r0, r6, lsl #0x10
	mov r1, r5, lsl #0x10
	mov r3, r0, asr #0x10
	mov r9, #0
	mov r2, r1, asr #0x10
	mov r0, #0x58
_0203CCC4:
	mla r1, r9, r0, r8
	add r1, r1, #0x3a00
	ldrsb r4, [r1, #0xd4]
	add r9, r9, #1
	cmp r7, r4
	streqh r3, [r1, #0xf6]
	streqh r2, [r1, #0xf8]
	cmp r9, #0x16
	blt _0203CCC4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203CCEC:
	ldr r9, _0203CD44 ; 0x02099EF0
	mov r4, #0
_0203CCF4:
	ldr r0, [r9]
	mov r1, r4
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203CD2C
	bl _ZN4Unit12getRawUnitIdEv
	cmp r7, r0
	bne _0203CD2C
	mov r0, #0x58
	mla r0, r4, r0, r8
	add r0, r0, #0x3a00
	strh r6, [r0, #0xf6]
	strh r5, [r0, #0xf8]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203CD2C:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203CCF4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203CD3C: .word 0xFFFFD8F0
_0203CD40: .word 0x00002710
_0203CD44: .word gUtilGame
	arm_func_end _ZN15CSceneDirection13cameraTargetEEiii

	arm_func_start FUN_0203cd48
FUN_0203cd48: ; 0x0203CD48
	cmp r1, #0
	bxlt lr
	cmp r1, #0x16
	bxgt lr
	mov r3, #0x58
	mul r3, r1, r3
	add r0, r0, #0xd6
	add r1, r0, #0x3a00
	cmp r2, #0x200
	ldrh r12, [r1, r3]
	beq _0203CD80
	cmp r2, #0x400
	beq _0203CD94
	b _0203CDA8
_0203CD80:
	tst r12, #0x400
	ldrne r0, _0203CDB8 ; =0x0000FBFF
	andne r12, r12, r0
	orr r12, r12, #0x200
	b _0203CDB0
_0203CD94:
	tst r12, #0x200
	ldrne r0, _0203CDBC ; =0x0000FDFF
	andne r12, r12, r0
	orr r12, r12, #0x400
	b _0203CDB0
_0203CDA8:
	ldr r0, _0203CDC0 ; =0x0000F9FF
	and r12, r12, r0
_0203CDB0:
	strh r12, [r1, r3]
	bx lr
_0203CDB8: .word 0x0000FBFF
_0203CDBC: .word 0x0000FDFF
_0203CDC0: .word 0x0000F9FF
	arm_func_end FUN_0203cd48

	arm_func_start _ZN15CSceneDirection10cameraPanBEiiiii
_ZN15CSceneDirection10cameraPanBEiiiii: ; 0x0203CDC4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r7, #0
	mov r6, r1
	ldr r4, [sp, #0x18]
	ldr r8, [sp, #0x1c]
	mov r0, r2
	mov r1, r7
	mov r5, r3
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	moveq r0, r7
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	ldr r1, _0203CF24 ; =0x0209A7FC
	cmp r1, #0
	moveq r0, r7
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	ldr r2, _0203CF28 ; 0x02099EF0
	ldr r2, [r2]
	cmp r2, #0
	moveq r0, r7
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	ldr r3, _0203CF2C ; =0xB60B60B7
	mov r12, r8, lsl #0x10
	smull r2, lr, r3, r12
	add lr, lr, r8, lsl #16
	mov r2, r12, lsr #0x1f
	add lr, r2, lr, asr #8
	mov r2, lr, lsl #0x10
	cmp r6, #0
	mov r2, r2, lsr #0x10
	mov r4, r4, lsl #0xc
	beq _0203CE8C
	mov r2, r2, asr #4
	mov r2, r2, lsl #1
	add r3, r2, #1
	ldr r2, _0203CF30 ; =FX_SinCosTable_
	mov r3, r3, lsl #1
	ldrsh r2, [r2, r3]
	ldr r0, [r0, #0x84]
	ldr r8, [r1, #8]
	smull r3, r2, r4, r2
	adds r12, r3, #0x800
	ldr r3, [r1]
	adc r7, r2, r7
	mov r2, r12, lsr #0xc
	sub r1, r8, r3
	orr r2, r2, r7, lsl #20
	mov r7, r1, asr #1
	ldr r1, [r0]
	b _0203CEC8
_0203CE8C:
	mov r3, r2, asr #4
	ldr r2, _0203CF30 ; =FX_SinCosTable_
	mov r3, r3, lsl #2
	ldrsh r2, [r2, r3]
	ldr r0, [r0, #0x84]
	ldr r8, [r1, #0xc]
	smull r3, r2, r4, r2
	adds lr, r3, #0x800
	ldr r3, [r1, #4]
	adc r12, r2, r7
	mov r2, lr, lsr #0xc
	sub r7, r8, r3
	ldr r1, [r0, #4]
	orr r2, r2, r12, lsl #20
	mov r7, r7, asr #1
_0203CEC8:
	cmp r4, #0
	addgt r1, r1, r2
	cmp r5, #0
	beq _0203CF08
	cmp r5, #1
	beq _0203CF00
	cmp r5, #2
	bne _0203CF08
	ldr r0, _0203CF28 ; 0x02099EF0
	mov r2, r6
	ldr r0, [r0]
	bl _ZN9CUtilGame25getFieldCoordinatePercentEli
	mov r1, r0
	b _0203CF1C
_0203CF00:
	sub r1, r1, r3
	b _0203CF10
_0203CF08:
	sub r0, r1, r7
	sub r1, r0, r3
_0203CF10:
	mov r0, r1, asr #0xb
	add r0, r1, r0, lsr #20
	mov r1, r0, asr #0xc
_0203CF1C:
	mov r0, r1
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0203CF24: .word gFieldBounds
_0203CF28: .word gUtilGame
_0203CF2C: .word 0xB60B60B7
_0203CF30: .word FX_SinCosTable_
	arm_func_end _ZN15CSceneDirection10cameraPanBEiiiii

	arm_func_start _ZN15CSceneDirection10cameraPanCEiiii
_ZN15CSceneDirection10cameraPanCEiiii: ; 0x0203CF34
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0xc
	mov r7, r1
	mov r0, r7
	mov r1, #0
	mov r6, r2
	mov r5, r3
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	ldrne r1, _0203CFBC ; =0x0209A7FC
	cmpne r1, #0
	ldrne r4, _0203CFC0 ; 0x02099EF0
	ldrne r1, [r4]
	cmpne r1, #0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	bl _ZN4Unit14clearWaypointsEv
	ldr r0, [sp, #0x20]
	add r1, sp, #4
	str r0, [sp]
	ldr r0, [r4]
	mov r2, r6
	mov r3, r5
	bl _ZN9CUtilGame16scriptToFieldPosEP8FieldPosiii
	cmp r0, #0
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r0, [r4]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	mov r1, r7
	bl _ZN9CUtilGame19setUnitFieldPosByNoEtll
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0203CFBC: .word gFieldBounds
_0203CFC0: .word gUtilGame
	arm_func_end _ZN15CSceneDirection10cameraPanCEiiii

	arm_func_start _ZN15CSceneDirection10cameraPanDEiii
_ZN15CSceneDirection10cameraPanDEiii: ; 0x0203CFC4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	mov r7, r1
	mov r6, r2
	add r1, r7, #2
	mov r8, r0
	mov r5, r3
	cmp r1, #1
	mov r6, r6, lsl #0xc
	mov r4, #0
	bhi _0203D028
	mov r0, r5, lsl #0x10
	mov r2, r0, asr #0x10
	mov r1, #0x58
_0203CFF8:
	mla r3, r4, r1, r8
	add r0, r3, #0x3a00
	ldrsb r0, [r0, #0xd4]
	add r4, r4, #1
	cmp r7, r0
	addeq r0, r3, #0x3000
	streq r6, [r0, #0xb04]
	addeq r0, r3, #0x3b00
	streqh r2, [r0, #8]
	cmp r4, #0x16
	blt _0203CFF8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D028:
	ldr r9, _0203D078 ; 0x02099EF0
_0203D02C:
	ldr r0, [r9]
	mov r1, r4
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203D068
	bl _ZN4Unit12getRawUnitIdEv
	cmp r7, r0
	bne _0203D068
	mov r0, #0x58
	mla r1, r4, r0, r8
	add r0, r1, #0x3000
	str r6, [r0, #0xb04]
	add r0, r1, #0x3b00
	strh r5, [r0, #8]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D068:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203D02C
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D078: .word gUtilGame
	arm_func_end _ZN15CSceneDirection10cameraPanDEiii

	arm_func_start _Z21SceneDirCameraEffectAPvii
_Z21SceneDirCameraEffectAPvii: ; 0x0203D07C
	stmfd sp!, {r4, lr}
	add r2, r1, #2
	cmp r2, #1
	mov r2, #0
	bhi _0203D0D4
	mov r1, r1, lsl #0x18
	mov lr, r1, asr #0x18
	mov r4, r2
	mov r1, #0x58
_0203D0A0:
	mla r3, r4, r1, r0
	add r3, r3, #0x3a00
	ldrsb r12, [r3, #0xd4]
	cmp lr, r12
	bne _0203D0C4
	ldrh r3, [r3, #0xd6]
	tst r3, #0x800
	movne r2, #1
	bne _0203D0F8
_0203D0C4:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203D0A0
	b _0203D0F8
_0203D0D4:
	cmp r1, #0x16
	moveq r0, r2
	ldmeqfd sp!, {r4, pc}
	mov r3, #0x58
	mla r0, r1, r3, r0
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #0x800
	movne r2, #1
_0203D0F8:
	mov r0, r2
	ldmfd sp!, {r4, pc}
	arm_func_end _Z21SceneDirCameraEffectAPvii

	arm_func_start _Z21SceneDirCameraEffectBPvii
_Z21SceneDirCameraEffectBPvii: ; 0x0203D100
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r8, r2
	mov r4, r8, lsl #0x10
	ldr r2, _0203D2D0 ; =0xB60B60B7
	mov r9, r1
	smull r1, r8, r2, r4
	add r2, r9, #2
	add r8, r8, r4
	mov r1, r4, lsr #0x1f
	mov r10, r0
	mov r7, r3
	cmp r2, #1
	add r8, r1, r8, asr #8
	ldr r6, [sp, #0x28]
	bhi _0203D1F0
	mov r0, r7, lsl #0x10
	mov r4, #0
	mov r11, r0, asr #0x10
_0203D148:
	mov r0, #0x58
	mla r5, r4, r0, r10
	add r0, r5, #0x3a00
	ldrsb r0, [r0, #0xd4]
	cmp r9, r0
	bne _0203D1E0
	ldr r0, _0203D2D4 ; 0x02099EF0
	mov r1, r4
	ldr r0, [r0]
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203D1E0
	cmp r7, #0
	add r1, r5, #0x3a00
	bgt _0203D1A8
	ldrh r3, [r1, #0xd6]
	ldr r0, _0203D2D8 ; =0x0000F7FF
	add r2, r5, #0x3000
	and r0, r3, r0
	strh r0, [r1, #0xd6]
	mov r0, #0
	strh r0, [r1, #0xf0]
	str r0, [r2, #0xaec]
	b _0203D1E0
_0203D1A8:
	ldrh r2, [r1, #0xd6]
	cmp r6, #0
	mov r3, r8
	orr r2, r2, #0x800
	strh r2, [r1, #0xd6]
	strh r11, [r1, #0xf0]
	ldreq r0, [r0, #0x84]
	mov r1, r7
	ldreqh r0, [r0, #0x18]
	subeq r3, r8, r0
	mov r0, r3
	bl _s32_div_f
	add r1, r5, #0x3000
	str r0, [r1, #0xaec]
_0203D1E0:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203D148
	b _0203D2C8
_0203D1F0:
	ldr r11, _0203D2D4 ; 0x02099EF0
	mov r5, #0
_0203D1F8:
	ldr r0, [r11]
	mov r1, r5
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r4, r0
	beq _0203D2B4
	bl _ZN4Unit12getRawUnitIdEv
	cmp r9, r0
	bne _0203D2B4
	cmp r7, #0
	mov r0, #0x58
	bgt _0203D260
	mul r6, r5, r0
	add r0, r10, #0xd6
	add r4, r0, #0x3a00
	ldrh r3, [r4, r6]
	ldr r0, _0203D2D8 ; =0x0000F7FF
	add r2, r10, r6
	and r0, r3, r0
	strh r0, [r4, r6]
	add r1, r2, #0x3a00
	mov r3, #0
	strh r3, [r1, #0xf0]
	add r1, r2, #0x3000
	mov r0, r5
	str r3, [r1, #0xaec]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D260:
	mul r9, r5, r0
	add r0, r10, #0xd6
	add r2, r0, #0x3a00
	ldrh r1, [r2, r9]
	add r0, r10, r9
	add r0, r0, #0x3a00
	orr r1, r1, #0x800
	strh r1, [r2, r9]
	strh r7, [r0, #0xf0]
	cmp r6, #0
	ldreq r0, [r4, #0x84]
	mov r1, r7
	ldreqh r0, [r0, #0x18]
	subeq r8, r8, r0
	mov r0, r8
	bl _s32_div_f
	add r1, r10, r9
	add r1, r1, #0x3000
	str r0, [r1, #0xaec]
	mov r0, r5
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D2B4:
	add r5, r5, #1
	cmp r5, #0x16
	blt _0203D1F8
	mov r0, #0x16
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D2C8:
	mov r0, r9
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D2D0: .word 0xB60B60B7
_0203D2D4: .word gUtilGame
_0203D2D8: .word 0x0000F7FF
	arm_func_end _Z21SceneDirCameraEffectBPvii

	arm_func_start _Z21SceneDirCameraEffectCPvii
_Z21SceneDirCameraEffectCPvii: ; 0x0203D2DC
	stmfd sp!, {r4, lr}
	add r2, r1, #2
	cmp r2, #1
	mov r2, #0
	bhi _0203D334
	mov r1, r1, lsl #0x18
	mov lr, r1, asr #0x18
	mov r4, r2
	mov r1, #0x58
_0203D300:
	mla r3, r4, r1, r0
	add r3, r3, #0x3a00
	ldrsb r12, [r3, #0xd4]
	cmp lr, r12
	bne _0203D324
	ldrh r3, [r3, #0xd6]
	tst r3, #0x2000
	movne r2, #1
	bne _0203D358
_0203D324:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203D300
	b _0203D358
_0203D334:
	cmp r1, #0x16
	moveq r0, r2
	ldmeqfd sp!, {r4, pc}
	mov r3, #0x58
	mla r0, r1, r3, r0
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #0x2000
	movne r2, #1
_0203D358:
	mov r0, r2
	ldmfd sp!, {r4, pc}
	arm_func_end _Z21SceneDirCameraEffectCPvii

	arm_func_start _Z21SceneDirCameraEffectDPvii
_Z21SceneDirCameraEffectDPvii: ; 0x0203D360
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r4, r2
	mov r9, r1
	mov r1, r4
	mov r10, r0
	mov r8, r3
	bl FUN_0203d4b8
	cmp r0, #0
	moveq r0, #0x16
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r0, r9, #2
	cmp r8, #0
	mvnlt r8, #0
	cmp r0, #1
	bhi _0203D41C
	mov r0, r8, lsl #0x10
	ldr r11, _0203D4B0 ; 0x02099EF0
	mov r6, #0
	mov r5, r0, asr #0x10
	and r4, r4, #0xff
_0203D3B0:
	mov r0, #0x58
	mla r7, r6, r0, r10
	add r0, r7, #0x3a00
	ldrsb r0, [r0, #0xd4]
	cmp r9, r0
	bne _0203D40C
	ldr r0, [r11]
	mov r1, r6
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203D40C
	add r1, r7, #0x3a00
	strh r5, [r1, #0xea]
	add r0, r7, #0x3000
	strb r4, [r0, #0xae8]
	cmp r8, #0
	ldrneh r0, [r1, #0xd6]
	orrne r0, r0, #0x2000
	strneh r0, [r1, #0xd6]
	ldreqh r2, [r1, #0xd6]
	ldreq r0, _0203D4B4 ; =0x0000DFFF
	andeq r0, r2, r0
	streqh r0, [r1, #0xd6]
_0203D40C:
	add r6, r6, #1
	cmp r6, #0x16
	blt _0203D3B0
	b _0203D4A8
_0203D41C:
	ldr r6, _0203D4B0 ; 0x02099EF0
	mov r5, #0
_0203D424:
	ldr r0, [r6]
	mov r1, r5
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203D494
	bl _ZN4Unit12getRawUnitIdEv
	cmp r9, r0
	bne _0203D494
	mov r0, #0x58
	mul r0, r5, r0
	add r2, r10, r0
	add r1, r2, #0x3a00
	strh r8, [r1, #0xea]
	add r1, r2, #0x3000
	strb r4, [r1, #0xae8]
	add r1, r10, #0xd6
	cmp r8, #0
	addne r2, r1, #0x3a00
	ldrneh r1, [r2, r0]
	orrne r1, r1, #0x2000
	addeq r3, r1, #0x3a00
	strneh r1, [r2, r0]
	ldreqh r2, [r3, r0]
	ldreq r1, _0203D4B4 ; =0x0000DFFF
	andeq r1, r2, r1
	streqh r1, [r3, r0]
	mov r0, r5
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D494:
	add r5, r5, #1
	cmp r5, #0x16
	blt _0203D424
	mov r0, #0x16
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D4A8:
	mov r0, r9
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D4B0: .word gUtilGame
_0203D4B4: .word 0x0000DFFF
	arm_func_end _Z21SceneDirCameraEffectDPvii

	arm_func_start FUN_0203d4b8
FUN_0203d4b8: ; 0x0203D4B8
	cmp r1, #9
	addls pc, pc, r1, lsl #2
	b _0203D4F4
_0203D4C4: ; jump table
	b _0203D4EC ; case 0
	b _0203D4EC ; case 1
	b _0203D4EC ; case 2
	b _0203D4EC ; case 3
	b _0203D4EC ; case 4
	b _0203D4EC ; case 5
	b _0203D4EC ; case 6
	b _0203D4EC ; case 7
	b _0203D4EC ; case 8
	b _0203D4EC ; case 9
_0203D4EC:
	mov r0, #1
	bx lr
_0203D4F4:
	mov r0, #0
	bx lr
	arm_func_end FUN_0203d4b8

	arm_func_start _Z20SceneDirPlayCutscenePvii
_Z20SceneDirPlayCutscenePvii: ; 0x0203D4FC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #8
	movs r4, r2
	mov r5, r1
	mov r7, r3
	mov r6, #1
	addeq sp, sp, #8
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	cmp r5, #0
	addeq sp, sp, #8
	moveq r0, r6
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r8, _0203D728 ; =0x0209A7FC
	cmp r8, #0
	addeq sp, sp, #8
	moveq r0, r6
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r0, r5
	bl _Z16GetUnitPitchSideP4Unit
	cmp r0, #0
	ldr r0, _0203D72C ; 0x02099EF0
	ldr r2, [r8]
	ldr r1, [r8, #8]
	mov r9, r6
	sub r1, r1, r2
	add r12, r2, r1, asr #1
	ldr r2, [r8, #4]
	ldr r1, [r8, #0xc]
	ldr r0, [r0]
	sub r1, r1, r2
	add lr, r2, r1, asr #1
	mov r1, r7
	mov r3, r6
	mov r2, #0
	movne r9, #0
	str r12, [sp]
	str lr, [sp, #4]
	bl _ZN9CUtilGame25getTeamOffsideLineYCachedEili
	mov r7, r0
	tst r4, #1
	beq _0203D5C0
	ldr r0, _0203D730 ; =0x0209A2C0
	ldrsh r1, [r5, #0x94]
	ldr r0, [r0, #0x48]
	cmp r0, r1
	addeq sp, sp, #8
	moveq r0, r6
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D5C0:
	tst r4, #2
	beq _0203D5E0
	mov r0, r5
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	addne sp, sp, #8
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D5E0:
	tst r4, #4
	beq _0203D60C
	ldr r0, [r5, #0x84]
	ldr r0, [r0, #4]
	cmp r0, r7
	movlt r0, #1
	movge r0, #0
	teq r9, r0
	addeq sp, sp, #8
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D60C:
	tst r4, #8
	beq _0203D65C
	ldr r2, [r5, #0x84]
	ldr r0, [r8]
	ldr r1, [r2]
	cmp r1, r0
	blt _0203D650
	ldr r0, [r8, #8]
	cmp r1, r0
	bgt _0203D650
	ldr r1, [r2, #4]
	ldr r0, [r8, #4]
	cmp r1, r0
	blt _0203D650
	ldr r0, [r8, #0xc]
	cmp r1, r0
	ble _0203D65C
_0203D650:
	add sp, sp, #8
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D65C:
	tst r4, #0x10
	beq _0203D68C
	ldr r1, [r5, #0x84]
	ldr r0, [sp, #4]
	ldr r1, [r1, #4]
	cmp r1, r0
	movlt r0, #1
	movge r0, #0
	teq r9, r0
	addeq sp, sp, #8
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D68C:
	tst r4, #0x20
	beq _0203D6BC
	ldr r1, [r5, #0x84]
	ldr r0, [sp, #4]
	ldr r1, [r1, #4]
	cmp r1, r0
	movlt r0, #1
	movge r0, #0
	teq r9, r0
	addne sp, sp, #8
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D6BC:
	tst r4, #0x40
	beq _0203D6EC
	ldr r1, [r5, #0x84]
	ldr r0, [sp]
	ldr r1, [r1]
	cmp r1, r0
	movlt r0, #1
	movge r0, #0
	teq r9, r0
	addeq sp, sp, #8
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D6EC:
	tst r4, #0x80
	beq _0203D71C
	ldr r1, [r5, #0x84]
	ldr r0, [sp]
	ldr r1, [r1]
	cmp r1, r0
	movlt r0, #1
	movge r0, #0
	teq r9, r0
	addne sp, sp, #8
	movne r0, #1
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D71C:
	mov r0, #0
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0203D728: .word gFieldBounds
_0203D72C: .word gUtilGame
_0203D730: .word gBall
	arm_func_end _Z20SceneDirPlayCutscenePvii

	arm_func_start _Z21SceneDirCameraEffectEPvii
_Z21SceneDirCameraEffectEPvii: ; 0x0203D734
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r5, r2
	mov r10, r0
	mov r9, r1
	mov r6, r3
	cmp r5, #0
	ldr r4, [sp, #0x28]
	bgt _0203D764
	cmp r5, #0
	movne r0, #0x16
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r5, #0x1e
_0203D764:
	cmp r6, #0
	bgt _0203D778
	movne r0, #0x16
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r6, #8
_0203D778:
	cmp r6, #0
	mov r0, r6, lsl #0xc
	ble _0203D798
	bl _fflt
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0203D7A4
_0203D798:
	bl _fflt
	mov r1, #0x3f000000
	bl _fsub
_0203D7A4:
	bl _ffix
	cmp r4, #0
	ldrle r4, _0203D908 ; =0x00000FAE
	mov r6, r0, asr #1
	mov r0, #0x6000
	umull r3, r2, r4, r0
	mov r1, r4, asr #0x1f
	mla r2, r1, r0, r2
	adds r3, r3, #0x800
	adc r0, r2, #0
	mov r3, r3, lsr #0xc
	orr r3, r3, r0, lsl #20
	ldr r1, _0203D90C ; =0x88888889
	mov r2, r3, lsr #0x1f
	smull r0, r4, r1, r3
	add r4, r3, r4
	mov r0, r5
	mov r1, r6
	add r4, r2, r4, asr #5
	mov r8, #0
	bl FX_Div
	smull r2, r1, r4, r6
	adds r2, r2, #0x800
	adc r1, r1, #0
	mov r2, r2, lsr #0xc
	orr r2, r2, r1, lsl #20
	add r5, r0, r2
	mov r0, r5
	mov r1, r6
	bl FX_Div
	add r1, r9, #2
	cmp r1, #1
	mov r7, r0
	bhi _0203D894
	ldr r11, _0203D910 ; 0x02099EF0
	mov r4, r8
_0203D834:
	mov r0, #0x58
	mla r6, r8, r0, r10
	add r0, r6, #0x3a00
	ldrsb r0, [r0, #0xd4]
	cmp r9, r0
	bne _0203D880
	ldr r0, [r11]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203D880
	add r0, r6, #0x3000
	str r5, [r0, #0xadc]
	str r4, [r0, #0xae0]
	str r7, [r0, #0xae4]
	add r0, r6, #0x3a00
	ldrh r1, [r0, #0xd6]
	orr r1, r1, #0x1000
	strh r1, [r0, #0xd6]
_0203D880:
	add r8, r8, #1
	cmp r8, #0x16
	blt _0203D834
	mov r0, r9
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D894:
	ldr r4, _0203D910 ; 0x02099EF0
_0203D898:
	ldr r0, [r4]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203D8F4
	bl _ZN4Unit12getRawUnitIdEv
	cmp r9, r0
	bne _0203D8F4
	mov r0, #0x58
	mul r3, r8, r0
	add r0, r10, r3
	add r0, r0, #0x3000
	str r5, [r0, #0xadc]
	mov r1, #0
	str r1, [r0, #0xae0]
	add r1, r10, #0xd6
	str r7, [r0, #0xae4]
	add r2, r1, #0x3a00
	ldrh r1, [r2, r3]
	mov r0, r8
	orr r1, r1, #0x1000
	strh r1, [r2, r3]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D8F4:
	add r8, r8, #1
	cmp r8, #0x16
	blt _0203D898
	mov r0, #0x16
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203D908: .word 0x00000FAE
_0203D90C: .word 0x88888889
_0203D910: .word gUtilGame
	arm_func_end _Z21SceneDirCameraEffectEPvii

	arm_func_start _Z21SceneDirCameraEffectFPvii
_Z21SceneDirCameraEffectFPvii: ; 0x0203D914
	stmfd sp!, {r4, lr}
	add r2, r1, #2
	cmp r2, #1
	mov r2, #0
	bhi _0203D96C
	mov r1, r1, lsl #0x18
	mov lr, r1, asr #0x18
	mov r4, r2
	mov r1, #0x58
_0203D938:
	mla r3, r4, r1, r0
	add r3, r3, #0x3a00
	ldrsb r12, [r3, #0xd4]
	cmp lr, r12
	bne _0203D95C
	ldrh r3, [r3, #0xd6]
	tst r3, #0x1000
	movne r2, #1
	bne _0203D990
_0203D95C:
	add r4, r4, #1
	cmp r4, #0x16
	blt _0203D938
	b _0203D990
_0203D96C:
	cmp r1, #0x16
	moveq r0, r2
	ldmeqfd sp!, {r4, pc}
	mov r3, #0x58
	mla r0, r1, r3, r0
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0xd6]
	tst r0, #0x1000
	movne r2, #1
_0203D990:
	mov r0, r2
	ldmfd sp!, {r4, pc}
	arm_func_end _Z21SceneDirCameraEffectFPvii

	arm_func_start _ZN15CSceneDirection11cameraShakeEiiii
_ZN15CSceneDirection11cameraShakeEiiii: ; 0x0203D998
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xc
	mov r11, #0
	ldr r5, _0203DB2C ; 0x02099EF0
	mov r4, r0
	mov r9, r1
	mov r10, r2
	mov r8, r3
	mov r7, r11
_0203D9BC:
	ldr r0, [r5]
	mov r1, r7
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r6, r0
	beq _0203D9DC
	bl _ZN4Unit12getRawUnitIdEv
	cmp r9, r0
	beq _0203D9E8
_0203D9DC:
	add r7, r7, #1
	cmp r7, #0x16
	blt _0203D9BC
_0203D9E8:
	cmp r7, #0x16
	addeq sp, sp, #0xc
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp, #0x30]
	mov r9, #1
	cmp r0, #1
	moveq r0, #1
	movne r0, #0
	cmp r0, #0
	moveq r9, #0
	cmn r8, #1
	beq _0203DAF8
	cmp r8, #0
	beq _0203DA2C
	cmp r8, #1
	beq _0203DAC8
	b _0203DAF8
_0203DA2C:
	ldr r4, _0203DB2C ; 0x02099EF0
	mov r8, #0
	add r11, sp, #4
_0203DA38:
	ldr r0, [r4]
	mov r1, r8
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	movs r7, r0
	ldrnesh r2, [r7, #0x94]
	ldrnesh r1, [r6, #0x94]
	cmpne r2, r1
	beq _0203DAB4
	bl _Z14GetUnitTeamIdxP4Unit
	mov r5, r0
	mov r0, r6
	bl _Z14GetUnitTeamIdxP4Unit
	cmp r5, r0
	beq _0203DAB4
	cmp r9, #0
	bne _0203DA88
	mov r0, r7
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	bne _0203DAB4
_0203DA88:
	str r10, [sp]
	ldr r0, [r4]
	ldr r2, [r6, #0x84]
	ldr r3, [r7, #0x84]
	mov r1, r11
	bl _ZN9CUtilGame18projectWithinRangeEP8FieldPosS1_S1_l
	cmp r0, #0
	ldrne r2, [sp, #8]
	ldrne r1, [r7, #0x84]
	ldrne r0, [sp, #4]
	stmneia r1, {r0, r2}
_0203DAB4:
	add r8, r8, #1
	cmp r8, #0x16
	blt _0203DA38
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203DAC8:
	mov r0, #0x58
	mul r3, r7, r0
	add r0, r4, #0xd6
	add r2, r0, #0x3a00
	ldrh r1, [r2, r3]
	add r0, r4, r3
	add r0, r0, #0x3000
	orr r1, r1, #0x4000
	strh r1, [r2, r3]
	add sp, sp, #0xc
	str r10, [r0, #0xad8]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203DAF8:
	mov r0, #0x58
	mul r5, r7, r0
	add r0, r4, #0xd6
	add r3, r0, #0x3a00
	ldrh r2, [r3, r5]
	ldr r0, _0203DB30 ; =0x0000BFFF
	add r1, r4, r5
	and r0, r2, r0
	strh r0, [r3, r5]
	add r0, r1, #0x3000
	str r11, [r0, #0xad8]
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203DB2C: .word gUtilGame
_0203DB30: .word 0x0000BFFF
	arm_func_end _ZN15CSceneDirection11cameraShakeEiiii

	arm_func_start _ZN15CSceneDirection11cameraResetEii
_ZN15CSceneDirection11cameraResetEii: ; 0x0203DB34
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mvn r3, #0x63
	cmp r2, r3
	mov r10, r0
	mov r9, r1
	movlt r2, r3
	blt _0203DB58
	cmp r2, #0x64
	movgt r2, #0x64
_0203DB58:
	mov r0, r2, lsl #0x18
	add r1, r9, #2
	cmp r1, #1
	mov r7, r0, asr #0x18
	bhi _0203DBB4
	ldr r5, _0203DBFC ; 0x02099EF0
	mov r6, #0
	mov r4, #0x58
_0203DB78:
	mla r8, r6, r4, r10
	add r0, r8, #0x3a00
	ldrsb r0, [r0, #0xd4]
	cmp r9, r0
	bne _0203DBA4
	ldr r0, [r5]
	mov r1, r6
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	addne r0, r8, #0x3000
	strneb r7, [r0, #0xac9]
_0203DBA4:
	add r6, r6, #1
	cmp r6, #0x16
	blt _0203DB78
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0203DBB4:
	ldr r4, _0203DBFC ; 0x02099EF0
	mov r5, #0
_0203DBBC:
	ldr r0, [r4]
	mov r1, r5
	bl _ZN9CUtilGame18getThinkUnitBySlotEi
	cmp r0, #0
	beq _0203DBEC
	bl _ZN4Unit12getRawUnitIdEv
	cmp r9, r0
	moveq r0, #0x58
	mlaeq r0, r5, r0, r10
	addeq r0, r0, #0x3000
	streqb r7, [r0, #0xac9]
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0203DBEC:
	add r5, r5, #1
	cmp r5, #0x16
	blt _0203DBBC
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0203DBFC: .word gUtilGame
	arm_func_end _ZN15CSceneDirection11cameraResetEii

	arm_func_start _ZN15CSceneDirection16startMatchDialogEv
_ZN15CSceneDirection16startMatchDialogEv: ; 0x0203DC00
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xc
	ldr r1, _0203DDC0 ; =0x020A0640
	ldr r2, _0203DDC4 ; 0x02099EF0
	ldrb r1, [r1, #0x8f]
	mov r8, r0
	ldr r0, [r2]
	bl _ZN9CUtilGame17getNextMatchPhaseEj ; may be ov131 ; ov132(Mica)
	cmp r0, #0xc
	bgt _0203DC68
	cmp r0, #0
	addge pc, pc, r0, lsl #2
	b _0203DC98
_0203DC34: ; jump table
	b _0203DC98 ; case 0
	b _0203DC98 ; case 1
	b _0203DC98 ; case 2
	b _0203DC74 ; case 3
	b _0203DC98 ; case 4
	b _0203DC98 ; case 5
	b _0203DC78 ; case 6
	b _0203DC98 ; case 7
	b _0203DC98 ; case 8
	b _0203DC80 ; case 9
	b _0203DC98 ; case 10
	b _0203DC98 ; case 11
	b _0203DC90 ; case 12
_0203DC68:
	cmp r0, #0xf
	beq _0203DC88
	b _0203DC98
_0203DC74:
	b _0203DC98
_0203DC78:
	mov r7, #1
	b _0203DC9C
_0203DC80:
	mov r7, #2
	b _0203DC9C
_0203DC88:
	mov r7, #4
	b _0203DC9C
_0203DC90:
	mov r7, #5
	b _0203DC9C
_0203DC98:
	mov r7, #0
_0203DC9C:
	cmp r0, #0xf
	ldreq r0, _0203DDC0 ; =0x020A0640
	moveq r1, #1
	streqb r1, [r0, #0x8c]
	ldr r0, _0203DDC8 ; =0x0209A200
	ldr r4, _0203DDCC ; =g3DPlaneCtrl
	ldr r2, [r0]
	ldr r0, [r4]
	mov r6, #0
	str r6, [sp]
	str r6, [sp, #4]
	ldr r3, _0203DDD0 ; =0x0208FF04
	mov r1, #5
	str r6, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	mov r1, r0
	add r0, r8, #0x1000
	str r1, [r0, #0x3d8]
	ldr r0, [r4]
	mov r2, r6
	mov r3, r6
	bl _ZN10C3DSprFile10loadToVramEihi
	mov r5, #1
	ldr r0, [r4]
	mov r1, r5
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6createEib
	mov r1, r0
	add r0, r8, #0x1000
	ldr r2, [r0, #0x3d8]
	str r1, [r0, #0x3dc]
	ldr r0, [r4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	add r1, r8, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3dc]
	mov r2, r7
	mov r3, r6
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	add r1, r8, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3dc]
	mov r2, #0xc8
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	mov r0, #0x50
	str r0, [sp]
	add r1, r8, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3dc]
	mov r3, r6
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r1, r8, #0x1000
	mov r3, r5
	mov r5, #2
	ldr r0, [r4]
	ldr r1, [r1, #0x3dc]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	add r1, r8, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3dc]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r0, r8, #0x1000
	mov r1, #0x5a
	str r1, [r0, #0x3d4]
	ldr r1, [r0, #0x3d0]
	add r1, r1, #1
	str r1, [r0, #0x3d0]
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0203DDC0: .word gGameData
_0203DDC4: .word gUtilGame
_0203DDC8: .word gSceneArchives
_0203DDCC: .word g3DPlaneCtrl
_0203DDD0: .word unk_0208FF04
	arm_func_end _ZN15CSceneDirection16startMatchDialogEv

	arm_func_start _ZN15CSceneDirection16closeMatchDialogEv
_ZN15CSceneDirection16closeMatchDialogEv: ; 0x0203DDD4
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	add r0, r5, #0x1000
	ldr r1, [r0, #0x3d0]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _0203DE44 ; =g3DPlaneCtrl
	ldr r1, [r0, #0x3d8]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x3d8]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x3d8]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r1, r5, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3dc]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r0, r5, #0x3d0
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x10
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_0203DE44: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection16closeMatchDialogEv

	arm_func_start _ZN15CSceneDirection17isMatchDialogDoneEv
_ZN15CSceneDirection17isMatchDialogDoneEv: ; 0x0203DE48
	add r0, r0, #0x1000
	ldr r0, [r0, #0x3d0]
	cmp r0, #0xa
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection17isMatchDialogDoneEv

	arm_func_start FUN_0203de60
FUN_0203de60: ; 0x0203DE60
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r0, r4, #0x1000
	ldr r1, [r0, #0x3d0]
	cmp r1, #0xa
	addls pc, pc, r1, lsl #2
	ldmfd sp!, {r4, pc}
_0203DE7C: ; jump table
	ldmfd sp!, {r4, pc} ; case 0
	b _0203DEA8 ; case 1
	b _0203DED0 ; case 2
	b _0203DF2C ; case 3
	ldmfd sp!, {r4, pc} ; case 4
	ldmfd sp!, {r4, pc} ; case 5
	ldmfd sp!, {r4, pc} ; case 6
	ldmfd sp!, {r4, pc} ; case 7
	ldmfd sp!, {r4, pc} ; case 8
	ldmfd sp!, {r4, pc} ; case 9
	ldmfd sp!, {r4, pc} ; case 10
_0203DEA8:
	ldr r2, _0203DF68 ; =g3DPlaneCtrl
	ldr r1, [r0, #0x3d8]
	ldr r0, [r2]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	addeq r0, r4, #0x1000
	ldreq r1, [r0, #0x3d0]
	addeq r1, r1, #1
	streq r1, [r0, #0x3d0]
	ldmfd sp!, {r4, pc}
_0203DED0:
	ldr r2, _0203DF68 ; =g3DPlaneCtrl
	ldr r1, [r0, #0x3dc]
	ldr r0, [r2]
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	ldr r0, _0203DF6C ; =0x020A0640
	ldr r2, _0203DF70 ; 0x02099EF0
	ldrb r1, [r0, #0x8f]
	ldr r0, [r2]
	bl _ZN9CUtilGame17getNextMatchPhaseEj ; may be ov131 ; ov132(Mica)
	cmp r0, #0xf
	beq _0203DF10
	ldr r0, _0203DF74 ; =gAudioPlayer
	ldr r1, _0203DF78 ; =0x0000407D
	b _0203DF18
_0203DF10:
	ldr r0, _0203DF74 ; =gAudioPlayer
	ldr r1, _0203DF7C ; =0x0000407C
_0203DF18:
	bl _ZN11AudioPlayer10playEffectEi
	add r0, r4, #0x1000
	ldr r1, [r0, #0x3d0]
	add r1, r1, #1
	str r1, [r0, #0x3d0]
_0203DF2C:
	add r0, r4, #0x1000
	ldr r1, [r0, #0x3d4]
	sub r1, r1, #1
	str r1, [r0, #0x3d4]
	cmp r1, #0
	ldmgtfd sp!, {r4, pc}
	ldr r2, _0203DF68 ; =g3DPlaneCtrl
	ldr r1, [r0, #0x3dc]
	ldr r0, [r2]
	mov r2, #2
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	add r0, r4, #0x1000
	mov r1, #0xa
	str r1, [r0, #0x3d0]
	ldmfd sp!, {r4, pc}
_0203DF68: .word g3DPlaneCtrl
_0203DF6C: .word gGameData
_0203DF70: .word gUtilGame
_0203DF74: .word gAudioPlayer
_0203DF78: .word 0x0000407D
_0203DF7C: .word 0x0000407C
	arm_func_end FUN_0203de60

	.rodata
	.global unk_0208C35C
unk_0208C35C:
	.byte 0x04, 0xFF, 0x01, 0x00
	.byte 0x00, 0x00, 0x00, 0x00
	.global unk_0208C364
unk_0208C364:
	.byte 0x48, 0x00, 0xF9, 0xFF, 0x78, 0x00, 0xF9, 0xFF
	.global unk_0208C36C
unk_0208C36C:
	.byte 0xE8, 0x00, 0xA8, 0x00
	.byte 0xD0, 0x00, 0xA8, 0x00
	.global unk_0208C374
unk_0208C374:
	.byte 0x01, 0x02, 0x00, 0x04, 0x02, 0x03, 0x00, 0x00
	.global unk_0208C37C
unk_0208C37C:
	.byte 0x00, 0x00, 0x77, 0x00
	.byte 0x1A, 0x00, 0x37, 0x00

	.data
	.global unk_0208FC08
unk_0208FC08:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global unk_0208FC20
unk_0208FC20:
	.word unk_0208FCD4
	.global unk_0208FC24
unk_0208FC24:
	.asciz "ppu.pkb"
	.balign 4, 0
	.global unk_0208FC2C
unk_0208FC2C:
	.asciz "fac.pkb"
	.balign 4, 0
	.global unk_0208FC34
unk_0208FC34:
	.asciz "fab.pkb"
	.balign 4, 0
	.global unk_0208FC3C
unk_0208FC3C:
	.word unk_0208FC2C
	.word unk_0208FC34
	.word unk_0208FC24
	.global unk_0208FC48
unk_0208FC48:
	.asciz "mln_w02.pac_"
	.balign 4, 0
	.global unk_0208FC58
unk_0208FC58:
	.asciz "mln_w00.pac_"
	.balign 4, 0
	.global unk_0208FC68
unk_0208FC68:
	.asciz "mln_p02.pac_"
	.balign 4, 0
	.global unk_0208FC78
unk_0208FC78:
	.asciz "mln_w01.pac_"
	.balign 4, 0
	.global unk_0208FC88
unk_0208FC88:
	.asciz "mln_p00.pac_"
	.balign 4, 0
	.global unk_0208FC98
unk_0208FC98:
	.asciz "mln_p01.pac_"
	.balign 4, 0
	.global unk_0208FCA8
unk_0208FCA8:
	.asciz "mln_w03.pac_"
	.balign 4, 0
	.global unk_0208FCB8
unk_0208FCB8:
	.word unk_0208FC88
	.word unk_0208FC98
	.word unk_0208FCA8
	.word unk_0208FC48
	.word unk_0208FC58
	.word unk_0208FC68
	.word unk_0208FC78
	.global unk_0208FCD4
unk_0208FCD4:
	.asciz "/data_iz/pic3d/script/goalImg.pac_"
	.balign 4, 0
	.global unk_0208FCF8
unk_0208FCF8:
	.asciz "globalmap"
	.balign 4, 0
	.global unk_0208FD04
unk_0208FD04:
	.asciz "%s.pac_"
	.balign 4, 0
	.global unk_0208FD0C
unk_0208FD0C:
	.asciz "%s.pac_"
	.balign 4, 0
	.global unk_0208FD14
unk_0208FD14:
	.asciz "/data_iz/pic3d/script/%s.pac_"
	.balign 4, 0
	.global unk_0208FD34
unk_0208FD34:
	.asciz "/data_iz/face2d/fac.pkh"
	.balign 4, 0
	.global unk_0208FD4C
unk_0208FD4C:
	.asciz "/data_iz/face2d/fab.pkh"
	.balign 4, 0
	.global unk_0208FD64
unk_0208FD64:
	.asciz "/data_iz/face2d/ppu.pkh"
	.balign 4, 0
	.global unk_0208FD7C
unk_0208FD7C:
	.asciz "/data_iz/face2d/"
	.balign 4, 0
	.global unk_0208FD90
unk_0208FD90:
	.asciz ".pac_"
	.balign 4, 0
	.global unk_0208FD98
unk_0208FD98:
	.asciz ".nbfp"
	.balign 4, 0
	.global unk_0208FDA0
unk_0208FDA0:
	.asciz "fac%08d"
	.balign 4, 0
	.global unk_0208FDA8
unk_0208FDA8:
	.asciz "fab%08d"
	.balign 4, 0
	.global unk_0208FDB0
unk_0208FDB0:
	.asciz "ppu%04d"
	.balign 4, 0
	.global unk_0208FDB8
unk_0208FDB8:
	.asciz "/data_iz/face2d/"
	.balign 4, 0
	.global unk_0208FDCC
unk_0208FDCC:
	.asciz ".pac_"
	.balign 4, 0
	.global unk_0208FDD4
unk_0208FDD4:
	.asciz ".nbfp"
	.balign 4, 0
	.global unk_0208FDDC
unk_0208FDDC:
	.asciz "fac%08d"
	.balign 4, 0
	.global unk_0208FDE4
unk_0208FDE4:
	.asciz "fab%08d"
	.balign 4, 0
	.global unk_0208FDEC
unk_0208FDEC:
	.asciz "ppu%04d"
	.balign 4, 0
	.global unk_0208FDF4
unk_0208FDF4:
	.asciz "ball"
	.balign 4, 0
	.global unk_0208FDFC
unk_0208FDFC:
	.asciz "bal"
	.balign 4, 0
	.global unk_0208FE00
unk_0208FE00:
	.asciz "%s.pac"
	.balign 4, 0
	.global unk_0208FE08
unk_0208FE08:
	.asciz "%s.PLT"
	.balign 4, 0
	.global unk_0208FE10
unk_0208FE10:
	.asciz "%s.pac_"
	.balign 4, 0
	.global unk_0208FE18
unk_0208FE18:
	.asciz "mo%04d.pac_"
	.balign 4, 0
	.global unk_0208FE24
unk_0208FE24:
	.asciz "mbd_s001lp1.pac_"
	.balign 4, 0
	.global unk_0208FE38
unk_0208FE38:
	.asciz "mbd_s001lp2.pac_"
	.balign 4, 0
	.global unk_0208FE4C
unk_0208FE4C:
	.asciz "mbd_s%03dl.pac_"
	.balign 4, 0
	.global unk_0208FE5C
unk_0208FE5C:
	.asciz "mbd_s001rp2.pac_"
	.balign 4, 0
	.global unk_0208FE70
unk_0208FE70:
	.asciz "mbd_s001rp1.pac_"
	.balign 4, 0
	.global unk_0208FE84
unk_0208FE84:
	.asciz "mbd_s%03dr.pac_"
	.balign 4, 0
	.global unk_0208FE94
unk_0208FE94:
	.asciz "mbd_p01.pac_"
	.balign 4, 0
	.global unk_0208FEA4
unk_0208FEA4:
	.asciz "mbd_g0%d.pac_"
	.balign 4, 0
	.global unk_0208FEB4
unk_0208FEB4:
	.asciz "REPLAY_FLICKER_TIME_ON"
	.balign 4, 0
	.global unk_0208FECC
unk_0208FECC:
	.asciz "REPLAY_FLICKER_TIME_OFF"
	.balign 4, 0
	.global unk_0208FEE4
unk_0208FEE4:
	.asciz "gmdn_r00.pac_"
	.balign 4, 0
	.global unk_0208FEF4
unk_0208FEF4:
	.asciz "mbv_c0%d.pac_"
	.balign 4, 0
	.global unk_0208FF04
unk_0208FF04:
	.asciz "gmdn_u00.pac_"
	.balign 4, 0
