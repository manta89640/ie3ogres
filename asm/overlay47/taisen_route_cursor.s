	.include "/macros/function.inc"
.public _ZN12C3DPlaneCtrl12setColorMaskEit
.public g3DPlaneCtrl

	.text
	arm_func_start TaisenRouteGetMenuGroup
TaisenRouteGetMenuGroup: ; 0x0211AEFC
	cmp r1, #4
	addls pc, pc, r1, lsl #2
	bx lr
_0211AF08: ; jump table
	b _0211AF1C ; case 0
	b _0211AF24 ; case 1
	b _0211AF24 ; case 2
	b _0211AF24 ; case 3
	b _0211AF24 ; case 4
_0211AF1C:
	mov r0, #0
	bx lr
_0211AF24:
	mov r0, #1
	bx lr
	arm_func_end TaisenRouteGetMenuGroup

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute16updateMenuColorsEv
_ZN31CMainAdventureScreenTaisenRoute16updateMenuColorsEv: ; 0x0211AF2C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	ldr r1, [r10, #0x64]
	bl TaisenRouteGetMenuGroup
	movs r4, r0
	ldmmifd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r1, r10, #0x1f8
	mov r0, #0xa8
	mla r9, r4, r0, r1
	mov r7, #0
	ldr r6, _0211B068 ; =0x00007FFF
	ldr r5, _0211B06C ; =g3DPlaneCtrl
	b _0211AF80
_0211AF60:
	add r0, r9, r7, lsl #2
	ldr r1, [r0, #0x20]
	cmp r1, #0
	ble _0211AF7C
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211AF7C:
	add r7, r7, #1
_0211AF80:
	cmp r7, #0x20
	blt _0211AF60
	ldr r5, _0211B070 ; =0x00004210
	ldr r1, [r10, #0x54]
	cmp r4, #0
	ldrle r5, _0211B068 ; =0x00007FFF
	cmp r1, #0
	beq _0211AFB0
	ldr r0, _0211B06C ; =g3DPlaneCtrl
	mov r2, r5
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211AFB0:
	ldr r1, [r10, #0x58]
	cmp r1, #0
	beq _0211AFCC
	ldr r0, _0211B06C ; =g3DPlaneCtrl
	mov r2, r5
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211AFCC:
	sub r8, r4, #1
	add r6, r10, #0x1f8
	ldr r5, _0211B070 ; =0x00004210
	mov r11, #0
	b _0211B05C
_0211AFE0:
	mov r0, #0xa8
	mla r9, r8, r0, r6
	mov r7, r11
	ldr r4, _0211B06C ; =g3DPlaneCtrl
	b _0211B050
_0211AFF4:
	add r0, r9, r7, lsl #2
	ldr r1, [r0, #0x20]
	cmp r1, #0
	ble _0211B04C
	ldr r0, [r10, #0x1e0]
	cmp r0, r1
	beq _0211B04C
	add r0, r10, r7, lsl #2
	ldr r1, [r10, #0x1c8]
	ldr r0, [r0, #0x218]
	cmp r1, r0
	bne _0211B038
	ldr r0, [r10, #0x64]
	cmp r0, #1
	cmpne r0, #2
	cmpne r0, #3
	bne _0211B04C
_0211B038:
	add r1, r9, r7, lsl #2
	ldr r0, [r4]
	ldr r1, [r1, #0x20]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211B04C:
	add r7, r7, #1
_0211B050:
	cmp r7, #0x20
	blt _0211AFF4
	sub r8, r8, #1
_0211B05C:
	cmp r8, #0
	bge _0211AFE0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211B068: .word 0x00007FFF
_0211B06C: .word g3DPlaneCtrl
_0211B070: .word 0x00004210
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute16updateMenuColorsEv
