	.include "/macros/function.inc"
.public TaisenRoutePositionMarkers
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6createEib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN12C3DPlaneCtrl6setTexEiih
.public _ZN12C3DPlaneCtrl7destroyEi
.public _ZN12C3DPlaneCtrl8setDepthEiij
.public _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
.public g3DPlaneCtrl

	.text
	arm_func_start TaisenRouteCreatePageBuffer
TaisenRouteCreatePageBuffer: ; 0x0211A938
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	mov r10, r0
	ldrb r2, [r10, #0x50]
	mov r9, r1
	eor r1, r2, #1
	str r1, [sp, #4]
	bl TaisenRouteDestroyPageBuffer
	add r0, r10, r9
	add r0, r0, #0x1000
	ldrb r1, [r0, #0x308]
	ldr r11, _0211AA64 ; =g3DPlaneCtrl
	mov r7, #1
	ldr r0, [r11]
	mov r2, r7
	add r1, r1, #1
	bl _ZN12C3DPlaneCtrl6createEib
	ldr r1, [sp, #4]
	mov r8, #0
	add r6, r10, r1, lsl #2
	str r0, [r6, #0x54]
	add r0, r10, #0x52
	add r4, r10, r9, lsl #3
	add r5, r0, #0x400
	b _0211AA34
_0211A99C:
	mov r0, #0x4a
	mla r1, r8, r0, r5
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211AA30
	mov r0, #0x4a
	mla r0, r8, r0, r10
	ldrb r0, [r0, #0x453]
	cmp r9, r0
	bne _0211AA30
	ldr r0, [r11]
	ldr r1, [r6, #0x54]
	mov r2, r7
	mov r3, #0x258
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	mov r0, #0x4a
	mla r0, r8, r0, r10
	add r0, r0, #0x400
	ldrsh r3, [r0, #0x56]
	ldrsh r1, [r0, #0x58]
	ldr r2, [r4, #4]
	ldr r0, [r4, #8]
	sub r2, r3, r2
	sub r1, r1, r0
	add r0, r2, #4
	mov r0, r0, lsl #0x10
	mov r3, r0, asr #0x10
	add r0, r1, #4
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldr r0, [r11]
	ldr r1, [r6, #0x54]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r7, r7, #1
_0211AA30:
	add r8, r8, #1
_0211AA34:
	cmp r8, #0x21
	blt _0211A99C
	ldr r2, [sp, #4]
	mov r0, r10
	mov r1, r9
	bl TaisenRoutePositionMarkers
	ldr r0, [sp, #4]
	mov r1, #0
	add r0, r10, r0
	strb r1, [r0, #0x5c]
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211AA64: .word g3DPlaneCtrl
	arm_func_end TaisenRouteCreatePageBuffer

	arm_func_start TaisenRouteDestroyPageBuffer
TaisenRouteDestroyPageBuffer: ; 0x0211AA68
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	mov r4, r1
	add r0, r5, r4, lsl #2
	ldr r1, [r0, #0x54]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _0211AAA0 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r0, r5, r4, lsl #2
	mov r1, #0
	str r1, [r0, #0x54]
	ldmfd sp!, {r3, r4, r5, pc}
_0211AAA0: .word g3DPlaneCtrl
	arm_func_end TaisenRouteDestroyPageBuffer

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute11bindMapPageEii
_ZN31CMainAdventureScreenTaisenRoute11bindMapPageEii: ; 0x0211AAA4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	mov r10, r0
	add r0, r10, r2
	ldrb r0, [r0, #0x5c]
	str r2, [sp, #4]
	mov r9, r1
	cmp r0, #0
	addne sp, sp, #8
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r1, r10, #0x52
	mov r0, r2
	mov r7, #1
	mov r8, #0
	add r5, r10, r0, lsl #2
	add r6, r1, #0x400
	ldr r4, _0211AB78 ; =g3DPlaneCtrl
	mov r11, #0x4a
	b _0211AB58
_0211AAF0:
	mla r1, r8, r11, r6
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211AB54
	mov r0, #0x4a
	mla r0, r8, r0, r10
	ldrb r0, [r0, #0x453]
	cmp r9, r0
	bne _0211AB54
	add r0, r10, r8, lsl #2
	ldr r2, [r0, #0x134]
	ldr r0, [r4]
	and r3, r2, #0xff
	ldr r1, [r5, #0x54]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r5, #0x54]
	mov r2, r7
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add r7, r7, #1
_0211AB54:
	add r8, r8, #1
_0211AB58:
	cmp r8, #0x21
	blo _0211AAF0
	ldr r0, [sp, #4]
	mov r1, #1
	add r0, r10, r0
	strb r1, [r0, #0x5c]
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211AB78: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute11bindMapPageEii
