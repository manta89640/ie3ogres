	.include "/macros/function.inc"
.public _ZN31CMainAdventureScreenTaisenRoute18neighborPagesReadyEi
.public TaisenRouteCreateNodeButtons
.public TaisenRouteCreatePageBuffer
.public TaisenRouteCreateScrollButtons
.public _ZN31CMainAdventureScreenTaisenRoute17destroyPageBufferEi
.public _ZN31CMainAdventureScreenTaisenRoute14positionCursorEv
.public _ZN31CMainAdventureScreenTaisenRoute16restoreMapColorsEv
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN31CMainAdventureScreenTaisenRoute11beginScrollEiit
.public _ZN31CMainAdventureScreenTaisenRoute15selectPageEntryEv
.public abs
.public g3DPlaneCtrl

	.text
	arm_func_start TaisenRouteChangePage
TaisenRouteChangePage: ; 0x0211DD98
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	ldr r4, [r7, #0x410]
	mov r6, r1
	mov r5, r2
	cmp r6, r4
	beq _0211DE04
	cmp r6, #0
	blt _0211DE04
	cmp r6, #9
	bge _0211DE04
	ldr r1, _0211DF1C ; =0x55555556
	mov r3, #3
	smull r0, r12, r1, r6
	smull r0, r2, r1, r4
	add r12, r12, r6, lsr #31
	smull r0, r1, r3, r12
	add r2, r2, r4, lsr #31
	smull r1, r2, r3, r2
	sub r12, r6, r0
	sub r2, r4, r1
	sub r0, r12, r2
	bl abs
	cmp r0, #1
	ldrleb r0, [r7, #0x418]
	cmple r0, #0
	beq _0211DE0C
_0211DE04:
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211DE0C:
	cmp r6, #0
	cmpne r6, #1
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r7, #0x1000
	ldr r0, [r0, #0x374]
	cmp r0, #5
	movlo r0, #0
	ldmlofd sp!, {r3, r4, r5, r6, r7, pc}
	cmp r5, #0
	beq _0211DEB0
	ldrb r1, [r7, #0x40f]
	mov r0, #0x4a
	mla r0, r1, r0, r7
	ldrb r0, [r0, #0x453]
	cmp r4, r0
	bne _0211DEB0
	mov r2, #0x4a
	mov r0, #0
	mov r3, r2
	mov r5, #0xa
_0211DE60:
	mla r12, r0, r5, r7
	add r12, r12, #0xd00
	ldrsh lr, [r12, #0xdc]
	ldrsh r12, [r12, #0xde]
	cmp r1, lr
	bne _0211DE8C
	smlabb r12, r12, r3, r7
	ldrb r12, [r12, #0x453]
	cmp r6, r12
	bne _0211DEA4
	b _0211DEB0
_0211DE8C:
	cmp r1, r12
	bne _0211DEA4
	smlabb r12, lr, r2, r7
	ldrb r12, [r12, #0x453]
	cmp r6, r12
	beq _0211DEB0
_0211DEA4:
	add r0, r0, #1
	cmp r0, #0x84
	blt _0211DE60
_0211DEB0:
	mov r0, r7
	mov r1, r4
	bl _ZN31CMainAdventureScreenTaisenRoute18neighborPagesReadyEi
	cmp r0, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, r7
	mov r1, r6
	bl TaisenRouteCreatePageBuffer
	ldr r0, [r7, #0x410]
	sub r0, r0, r6
	bl abs
	cmp r0, #1
	add r0, r7, r6, lsl #3
	ldmib r0, {r1, r2}
	mov r0, r7
	bne _0211DEFC
	mov r3, #0x12
	b _0211DF00
_0211DEFC:
	mov r3, #0x10
_0211DF00:
	bl _ZN31CMainAdventureScreenTaisenRoute11beginScrollEiit
	mov r0, r7
	mov r1, r6
	str r6, [r7, #0x414]
	bl TaisenRouteCreateNodeButtons
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211DF1C: .word 0x55555556
	arm_func_end TaisenRouteChangePage

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute12finishScrollEv
_ZN31CMainAdventureScreenTaisenRoute12finishScrollEv: ; 0x0211DF20
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r4, r0
	ldrb r1, [r4, #0x50]
	mov r7, #0
	add r2, r4, #0x1000
	strb r7, [r4, #0x418]
	str r7, [r2, #0x374]
	strb r7, [r4, #0x41c]
	bl _ZN31CMainAdventureScreenTaisenRoute17destroyPageBufferEi
	mov r6, #1
	ldr r0, [r4, #0x414]
	ldr r5, _0211E000 ; =g3DPlaneCtrl
	str r0, [r4, #0x410]
	str r7, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0x1b8]
	mov r2, r6
	mov r3, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r7, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0x1bc]
	mov r2, r6
	mov r3, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r7, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0x1c0]
	mov r2, r6
	mov r3, #3
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r7, [sp]
	ldr r0, [r5]
	mov r2, r6
	ldr r1, [r4, #0x1c4]
	mov r3, #2
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrb r1, [r4, #0x50]
	mov r0, r4
	eor r1, r1, #1
	strb r1, [r4, #0x50]
	bl _ZN31CMainAdventureScreenTaisenRoute16restoreMapColorsEv
	ldr r2, [r4, #0x410]
	ldrb r1, [r4, #0x40f]
	mov r0, #0x4a
	mla r0, r1, r0, r4
	ldrb r0, [r0, #0x453]
	cmp r2, r0
	beq _0211DFEC
	mov r0, r4
	bl _ZN31CMainAdventureScreenTaisenRoute15selectPageEntryEv
_0211DFEC:
	mov r0, r4
	bl TaisenRouteCreateScrollButtons
	mov r0, r4
	bl _ZN31CMainAdventureScreenTaisenRoute14positionCursorEv
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E000: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute12finishScrollEv
