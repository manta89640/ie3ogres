	.include "/macros/function.inc"
.public _ZN31CMainAdventureScreenTaisenRoute10changePageEii
.public _ZN31CMainAdventureScreenTaisenRoute14positionCursorEv
.public _ZN11AudioPlayer10playEffectEi
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public abs
.public g3DPlaneCtrl
.public gAudioPlayer

	.text
	arm_func_start TaisenRouteFindDirectionalNeighbor
TaisenRouteFindDirectionalNeighbor: ; 0x0211B1A8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x1c
	str r0, [sp]
	movs r0, r1
	str r1, [sp, #4]
	addeq sp, sp, #0x1c
	mvneq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [sp]
	mov r2, #0x4a
	ldrb r0, [r0, #0x40f]
	ldr r5, _0211B370 ; =0xFFFE7960
	mov r10, #0
	str r0, [sp, #8]
	mvn r0, #0
	str r0, [sp, #0xc]
	ldr r1, [sp, #8]
	ldr r0, [sp]
	mla r2, r1, r2, r0
	ldr r0, [sp, #0xc]
	str r0, [sp, #0x10]
	str r0, [sp, #0x14]
	add r0, r2, #0x400
	str r0, [sp, #0x18]
_0211B208:
	ldr r0, [sp]
	mov r1, #0xa
	mla r0, r10, r1, r0
	add r0, r0, #0xd00
	ldrsh r1, [r0, #0xdc]
	ldrsh r2, [r0, #0xde]
	ldr r0, [sp, #8]
	ldr r6, [sp, #0x10]
	cmp r1, r0
	moveq r6, r2
	beq _0211B23C
	cmp r2, r0
	moveq r6, r1
_0211B23C:
	ldr r0, [sp, #0x14]
	cmp r6, r0
	beq _0211B358
	ldr r0, [sp]
	mov r1, #0x4a
	mla r4, r6, r1, r0
	add r0, r4, #0x400
	ldrsh r8, [r0, #0x56]
	ldr r0, [sp, #0x18]
	ldrsh r9, [r0, #0x56]
	sub r0, r9, r8
	bl abs
	add r1, r4, #0x400
	mov r4, r0
	ldr r0, [sp, #0x18]
	ldrsh r7, [r1, #0x58]
	ldrsh r11, [r0, #0x58]
	sub r0, r11, r7
	bl abs
	ldr r1, [sp, #4]
	cmp r1, #5
	addls pc, pc, r1, lsl #2
	b _0211B358
_0211B298: ; jump table
	b _0211B358 ; case 0
	b _0211B2F8 ; case 1
	b _0211B314 ; case 2
	b _0211B2B0 ; case 3
	b _0211B2CC ; case 4
	b _0211B334 ; case 5
_0211B2B0:
	cmp r11, r7
	ble _0211B358
	cmp r4, #0
	addeq sp, sp, #0x1c
	moveq r0, r6
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	b _0211B2E4
_0211B2CC:
	cmp r11, r7
	bge _0211B358
	cmp r4, #0
	addeq sp, sp, #0x1c
	moveq r0, r6
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211B2E4:
	sub r0, r0, r4
_0211B2E8:
	cmp r5, r0
	strlt r6, [sp, #0xc]
	movlt r5, r0
	b _0211B358
_0211B2F8:
	cmp r9, r8
	ble _0211B358
	cmp r0, #0
	addeq sp, sp, #0x1c
	moveq r0, r6
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	b _0211B32C
_0211B314:
	cmp r9, r8
	bge _0211B358
	cmp r0, #0
	addeq sp, sp, #0x1c
	moveq r0, r6
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211B32C:
	sub r0, r4, r0
	b _0211B2E8
_0211B334:
	cmp r9, r8
	bge _0211B358
	cmp r4, #0
	cmpeq r0, #0
	addeq sp, sp, #0x1c
	moveq r0, r6
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, #3
	str r0, [sp, #0xc]
_0211B358:
	add r10, r10, #1
	cmp r10, #0x84
	blt _0211B208
	ldr r0, [sp, #0xc]
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211B370: .word 0xFFFE7960
	arm_func_end TaisenRouteFindDirectionalNeighbor

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
_ZN31CMainAdventureScreenTaisenRoute12updateCursorEi: ; 0x0211B374
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #4
	mov r5, r0
	ldrb r2, [r5, #0x418]
	cmp r2, #1
	bne _0211B3B4
	mov r2, #0
	str r2, [sp]
	ldr r0, _0211B450 ; =g3DPlaneCtrl
	sub r3, r2, #0x100
	ldr r1, [r5, #0x1f4]
	ldr r0, [r0]
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211B3B4:
	ldrb r3, [r5, #0x40f]
	mov r6, #0x4a
	ldr r4, [r5, #0x410]
	mla r2, r3, r6, r5
	ldrb r2, [r2, #0x453]
	cmp r4, r2
	addne sp, sp, #4
	ldmnefd sp!, {r3, r4, r5, r6, pc}
	bl TaisenRouteFindDirectionalNeighbor
	mov r4, r0
	sub r0, r6, #0x4b
	cmp r4, r0
	bne _0211B3F8
	mov r0, r5
	bl _ZN31CMainAdventureScreenTaisenRoute14positionCursorEv
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211B3F8:
	ldrb r2, [r5, #0x40f]
	mla r0, r4, r6, r5
	mla r1, r2, r6, r5
	ldrb r2, [r1, #0x453]
	ldrb r1, [r0, #0x453]
	cmp r2, r1
	beq _0211B430
	mov r0, r5
	mov r2, #0
	bl _ZN31CMainAdventureScreenTaisenRoute10changePageEii
	cmp r0, #0
	bne _0211B43C
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211B430:
	ldr r0, _0211B454 ; =gAudioPlayer
	ldr r1, _0211B458 ; =0x000040D3
	bl _ZN11AudioPlayer10playEffectEi
_0211B43C:
	mov r0, r5
	strb r4, [r5, #0x40f]
	bl _ZN31CMainAdventureScreenTaisenRoute14positionCursorEv
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211B450: .word g3DPlaneCtrl
_0211B454: .word gAudioPlayer
_0211B458: .word 0x000040D3
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
