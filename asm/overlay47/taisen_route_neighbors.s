	.include "/macros/function.inc"
.public abs

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute23findDirectionalNeighborEi
_ZN31CMainAdventureScreenTaisenRoute23findDirectionalNeighborEi: ; 0x0211B1A8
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
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute23findDirectionalNeighborEi
