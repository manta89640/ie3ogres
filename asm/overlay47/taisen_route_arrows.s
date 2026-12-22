	.include "/macros/function.inc"
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
.public _ZN14CSprButtonCtrl11removeGroupEt
.public _ZN14CSprButtonCtrl14addPlaneButtonEttii
.public _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
.public _ZN7SButton9setBoundsEiiii
.public g3DPlaneCtrl
.public gSprButtonCtrl
.public gTaisenRouteScrollArrowLayout
.public gTaisenRouteScrollButtonLayout

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute20positionScrollArrowsEv
_ZN31CMainAdventureScreenTaisenRoute20positionScrollArrowsEv: ; 0x0211D474
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x24
	mov r6, r0
	ldrb r0, [r6, #0x418]
	cmp r0, #0
	addeq sp, sp, #0x24
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
	mov r9, #0
	mvn r8, #0xbf
	mov r7, #1
	mov r5, r9
	ldr r4, _0211D58C ; =g3DPlaneCtrl
	b _0211D4C8
_0211D4A8:
	str r8, [sp]
	add r1, r6, r9, lsl #2
	ldr r0, [r4]
	ldr r1, [r1, #0x1b8]
	mov r2, r7
	mov r3, r5
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r9, r9, #1
_0211D4C8:
	cmp r9, #4
	blt _0211D4A8
	ldr r7, _0211D590 ; =0x0211F624
	add r5, sp, #4
	ldmia r7!, {r0, r1, r2, r3}
	mov r4, r5
	stmia r5!, {r0, r1, r2, r3}
	ldmia r7, {r0, r1, r2, r3}
	stmia r5, {r0, r1, r2, r3}
	ldr r0, [r6, #0x410]
	mov r5, #0
	sub r1, r0, #1
	strb r1, [sp, #4]
	ldr r1, [r6, #0x1b8]
	add r0, r0, #1
	str r1, [sp, #8]
	strb r0, [sp, #0x14]
	ldr r0, [r6, #0x1bc]
	str r0, [sp, #0x18]
	b _0211D57C
_0211D518:
	ldrb r0, [r4, r5, lsl #4]
	ldr r1, [r6, #0x414]
	cmp r1, r0
	bne _0211D578
	add r1, r4, r5, lsl #4
	ldrsh r0, [r1, #0xa]
	mov r7, #1
	ldr r6, _0211D58C ; =g3DPlaneCtrl
	str r0, [sp]
	ldrsh r3, [r1, #8]
	ldr r0, [r6]
	ldr r1, [r1, #4]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #0
	str r0, [sp]
	add r2, r4, r5, lsl #4
	ldr r0, [r6]
	ldr r1, [r2, #4]
	ldr r3, [r2, #0xc]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0211D578:
	add r5, r5, #1
_0211D57C:
	cmp r5, #2
	blo _0211D518
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0211D58C: .word g3DPlaneCtrl
_0211D590: .word gTaisenRouteScrollArrowLayout
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute20positionScrollArrowsEv

	arm_func_start TaisenRouteCreateScrollButtons
TaisenRouteCreateScrollButtons: ; 0x0211D594
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x2c
	mov r9, #0
	mov r4, r0
	mvn r8, #0xbf
	mov r7, #1
	mov r6, r9
	ldr r5, _0211D714 ; =g3DPlaneCtrl
	b _0211D5D8
_0211D5B8:
	str r8, [sp]
	add r1, r4, r9, lsl #2
	ldr r0, [r5]
	ldr r1, [r1, #0x1b8]
	mov r2, r7
	mov r3, r6
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r9, r9, #1
_0211D5D8:
	cmp r9, #4
	blt _0211D5B8
	ldr r0, _0211D718 ; =gSprButtonCtrl
	mov r1, #2
	ldr r0, [r0]
	bl _ZN14CSprButtonCtrl11removeGroupEt
	ldr r6, _0211D71C ; =0x0211F644
	add r5, sp, #4
	ldmia r6!, {r0, r1, r2, r3}
	stmia r5!, {r0, r1, r2, r3}
	ldmia r6!, {r0, r1, r2, r3}
	stmia r5!, {r0, r1, r2, r3}
	ldmia r6, {r0, r1}
	stmia r5, {r0, r1}
	ldr r0, [r4, #0x1b8]
	mov r7, #1
	str r0, [sp, #8]
	ldr r0, [r4, #0x1bc]
	mov r8, #0x14
	str r0, [sp, #0x1c]
	ldr r0, [r4, #0x410]
	add r6, sp, #4
	cmp r0, #0
	movne r7, #0
	mul r2, r7, r8
	mov r0, #0x64
	str r0, [sp]
	add r1, r6, r2
	ldr r0, _0211D718 ; =gSprButtonCtrl
	ldr r3, [r1, #4]
	ldrb r2, [r6, r2]
	ldr r0, [r0]
	mov r1, #2
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r5, r0
	beq _0211D6E0
	mla r2, r7, r8, r6
	mov r3, #0x10
	str r3, [sp]
	ldrsh r1, [r2, #8]
	ldrsh r2, [r2, #0xa]
	bl _ZN7SButton9setBoundsEiiii
	mov r4, #0
	mov r9, #1
	mov r1, r4
	mov r2, r9
	mov r3, r4
	add r0, r5, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r5, #0x3a
	mov r1, r4
	mla r2, r7, r8, r6
	ldr r2, [r2, #0xc]
	mov r3, r4
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r2, r9
	add r0, r5, #0x3e
	mov r1, r4
	mov r3, r4
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mla r1, r7, r8, r6
	add r0, r5, #0x3e
	ldr r2, [r1, #0x10]
	mov r1, r4
	mov r3, r4
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211D6E0:
	add r1, sp, #4
	mov r0, #0x14
	mla r4, r7, r0, r1
	ldrsh r1, [r4, #0xa]
	ldr r0, _0211D714 ; =g3DPlaneCtrl
	mov r2, #1
	str r1, [sp]
	ldrsh r3, [r4, #8]
	ldr r0, [r0]
	ldr r1, [r4, #4]
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add sp, sp, #0x2c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0211D714: .word g3DPlaneCtrl
_0211D718: .word gSprButtonCtrl
_0211D71C: .word gTaisenRouteScrollButtonLayout
	arm_func_end TaisenRouteCreateScrollButtons
