	.include "/macros/function.inc"
.public _ZN31CMainAdventureScreenTaisenRoute14loadPageSpriteEi
.public _ZN31CMainAdventureScreenTaisenRoute17releasePageSpriteEi
.public _ZN10C3DSprFile10loadToVramEihi
.public _ZN10C3DSprFile11tryFinalizeEi
.public _ZN10C3DSprFile8isInVramEi
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN12C3DPlaneCtrl6setTexEiih
.public _ZN12C3DPlaneCtrl8setDepthEiij
.public g3DPlaneCtrl

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute18updatePageTexturesEv
_ZN31CMainAdventureScreenTaisenRoute18updatePageTexturesEv: ; 0x0211B650
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x10
	mov lr, #0
	mov r1, #3
	mov r10, r0
	mov r5, #1
	mov r6, lr
	add r3, sp, #4
	ldr r2, _0211B8F0 ; =0x55555556
	mov r0, r1
	b _0211B730
_0211B67C:
	ldr r11, [r10, #0x410]
	mov r9, r5
	cmp r6, r11
	subne r11, r11, #3
	cmpne r6, r11
	movne r9, lr
	mov r7, r5
	mov r8, r5
	mov r4, r5
	cmp r9, #0
	bne _0211B6D8
	smull r11, r12, r2, r6
	add r12, r12, r6, lsr #31
	smull r11, r12, r1, r12
	mov r9, #0
	subs r12, r6, r11
	beq _0211B6D0
	ldr r11, [r10, #0x410]
	add r11, r11, #1
	cmp r6, r11
	moveq r9, r5
_0211B6D0:
	cmp r9, #0
	moveq r4, #0
_0211B6D8:
	cmp r4, #0
	bne _0211B710
	ldr r4, [r10, #0x410]
	mov r9, #0
	smull r11, r12, r2, r4
	add r12, r12, r4, lsr #31
	smull r11, r12, r0, r12
	subs r12, r4, r11
	beq _0211B708
	sub r4, r4, #1
	cmp r6, r4
	moveq r9, r5
_0211B708:
	cmp r9, #0
	moveq r8, #0
_0211B710:
	cmp r8, #0
	bne _0211B728
	ldr r4, [r10, #0x410]
	add r4, r4, #3
	cmp r6, r4
	movne r7, #0
_0211B728:
	strb r7, [r3, r6]
	add r6, r6, #1
_0211B730:
	cmp r6, #9
	blo _0211B67C
	mov r7, #0
	mov r6, #1
	mov r5, r7
	add r4, sp, #4
	b _0211B768
_0211B74C:
	ldrb r0, [r4, r5]
	cmp r0, #0
	bne _0211B764
	mov r0, r10
	mov r1, r5
	bl _ZN31CMainAdventureScreenTaisenRoute17releasePageSpriteEi
_0211B764:
	add r5, r5, #1
_0211B768:
	cmp r5, #9
	blo _0211B74C
	mov r9, #0
	mov r11, #0x3e8
	add r8, sp, #4
	mvn r5, #0xff
	ldr r4, _0211B8F4 ; =g3DPlaneCtrl
	b _0211B8DC
_0211B788:
	ldrb r0, [r8, r9]
	cmp r0, #0
	beq _0211B7A0
	mov r0, r10
	mov r1, r9
	bl _ZN31CMainAdventureScreenTaisenRoute14loadPageSpriteEi
_0211B7A0:
	add r0, r10, r9, lsl #2
	ldr r1, [r0, #0x98]
	cmp r1, #0
	beq _0211B8BC
	ldr r0, [r4]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	addne sp, sp, #0x10
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r0, r10, r9
	add r0, r0, #0x1000
	ldrb r0, [r0, #0x338]
	cmp r0, #0
	bne _0211B874
	add r0, r10, r9, lsl #2
	ldr r1, [r0, #0x98]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8isInVramEi
	cmp r0, #0
	bne _0211B8D8
	add r0, r10, r9, lsl #2
	ldr r1, [r0, #0x98]
	ldr r0, [r4]
	mov r2, r7
	mov r3, r7
	bl _ZN10C3DSprFile10loadToVramEihi
	add r0, r10, r9
	add r0, r0, #0x1000
	strb r6, [r0, #0x338]
	ldr r0, [r4]
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	ldr r1, [r1, #0x314]
	mov r2, r6
	mov r3, r11
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r0, [r4]
	add r2, r10, r9, lsl #2
	add r1, r2, #0x1000
	ldr r1, [r1, #0x314]
	ldr r3, [r2, #0x98]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r7, [sp]
	ldr r0, [r4]
	add r1, r10, r9, lsl #2
	add r1, r1, #0x1000
	ldr r1, [r1, #0x314]
	mov r2, r6
	mov r3, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
_0211B874:
	add r0, r10, r9, lsl #3
	ldr r2, [r0, #8]
	ldr r1, [r10, #0x3f8]
	add r3, r10, r9, lsl #2
	sub r1, r2, r1
	mov r1, r1, lsl #0x10
	mov r1, r1, asr #0x10
	str r1, [sp]
	ldr r2, [r0, #4]
	ldr r0, [r10, #0x3f4]
	add r1, r3, #0x1000
	sub r0, r2, r0
	mov r2, r0, lsl #0x10
	ldr r0, [r4]
	ldr r1, [r1, #0x314]
	mov r3, r2, asr #0x10
	mov r2, r6
	b _0211B8D4
_0211B8BC:
	str r7, [sp]
	add r1, r0, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x314]
	mov r2, r6
	mov r3, r5
_0211B8D4:
	bl _ZN12C3DPlaneCtrl6setPosEiiss
_0211B8D8:
	add r9, r9, #1
_0211B8DC:
	cmp r9, #9
	blo _0211B788
	mov r0, #1
	add sp, sp, #0x10
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211B8F0: .word 0x55555556
_0211B8F4: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute18updatePageTexturesEv
