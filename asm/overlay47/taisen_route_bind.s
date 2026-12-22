	.include "/macros/function.inc"
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setTexEiih
.public _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
.public g3DPlaneCtrl

	.text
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
