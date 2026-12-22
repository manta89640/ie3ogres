	.include "/macros/function.inc"
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
.public g3DPlaneCtrl

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute17positionNodeIconsEv
_ZN31CMainAdventureScreenTaisenRoute17positionNodeIconsEv: ; 0x0211BA8C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	ldr r1, [r0]
	mov r9, r0
	ldr r1, [r1, #0x6c]
	mov r10, #0
	blx r1
	mov r7, r0
	add r0, r9, #0x52
	mov r8, r10
	add r6, r0, #0x400
	mov r5, #0xc0
	mov r11, #0x100
	ldr r4, _0211BC84 ; =g3DPlaneCtrl
	b _0211BC78
_0211BAC4:
	mov r1, #0x4a
	mla r1, r8, r1, r6
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211BC74
	mov r0, #0x4a
	mla r0, r8, r0, r9
	ldrb r1, [r0, #0x453]
	ldr r2, [r9, #0x410]
	cmp r2, r1
	ldrne r0, [r9, #0x414]
	cmpne r0, r1
	beq _0211BB5C
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e8]
	add r2, r8, #1
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r5, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e8]
	add r2, r8, #1
	mov r3, r11
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1ec]
	add r2, r8, #1
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r5, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1ec]
	add r2, r8, #1
	mov r3, r11
	b _0211BC70
_0211BB5C:
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e8]
	add r2, r8, #1
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r0, #0x4a
	mla r0, r8, r0, r9
	add r1, r0, #0x400
	ldrsh r3, [r1, #0x58]
	ldr r0, [r9, #0x3f8]
	add r2, r8, #1
	sub r0, r3, r0
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsh r12, [r1, #0x56]
	ldr r3, [r9, #0x3f4]
	ldr r0, [r4]
	sub r3, r12, r3
	mov r3, r3, lsl #0x10
	ldr r1, [r9, #0x1e8]
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, r8, lsl #1
	ldrh r0, [r7, r0]
	and r0, r0, #0x1c
	mov r0, r0, lsl #0xe
	mov r0, r0, lsr #0x10
	cmp r0, #3
	addls pc, pc, r0, lsl #2
	b _0211BBF0
_0211BBE0: ; jump table
	b _0211BBF0 ; case 0
	b _0211BBF8 ; case 1
	b _0211BC00 ; case 2
	b _0211BC08 ; case 3
_0211BBF0:
	mov r3, #0
	b _0211BC0C
_0211BBF8:
	mov r3, #1
	b _0211BC0C
_0211BC00:
	mov r3, #2
	b _0211BC0C
_0211BC08:
	mov r3, #3
_0211BC0C:
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	cmp r8, #0
	ldr r1, [r9, #0x1ec]
	moveq r3, #0
	add r2, r8, #1
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r0, #0x4a
	mla r0, r8, r0, r9
	add r1, r0, #0x400
	ldrsh r3, [r1, #0x58]
	ldr r0, [r9, #0x3f8]
	add r2, r8, #1
	sub r0, r3, r0
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsh r12, [r1, #0x56]
	ldr r3, [r9, #0x3f4]
	ldr r0, [r4]
	sub r3, r12, r3
	mov r3, r3, lsl #0x10
	ldr r1, [r9, #0x1ec]
	mov r3, r3, asr #0x10
_0211BC70:
	bl _ZN12C3DPlaneCtrl6setPosEiiss
_0211BC74:
	add r8, r8, #1
_0211BC78:
	cmp r8, #0x21
	blt _0211BAC4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211BC84: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute17positionNodeIconsEv
