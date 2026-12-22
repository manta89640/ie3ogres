	.include "/macros/function.inc"
.public TaisenRouteLoadPageSprite
.public TaisenRouteReleasePageSprite
.public _ZN31CMainAdventureScreenTaisenRoute15hasMarkedAccessEi
.public _ZN31CMainAdventureScreenTaisenRoute19hasMetOpenConditionEi
.public TaisenRouteChangePage
.public MI_CpuCopy8
.public _ZN10C3DSprFile10loadToVramEihi
.public _ZN10C3DSprFile11tryFinalizeEi
.public _ZN10C3DSprFile8isInVramEi
.public _ZN11AudioPlayer10playEffectEi
.public _ZN12C3DPlaneCtrl12setColorMaskEit
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN12C3DPlaneCtrl6setTexEiih
.public _ZN12C3DPlaneCtrl8setDepthEiij
.public _ZN31CMainAdventureScreenTaisenRoute17usesSecondRecruitEi
.public abs
.public g3DPlaneCtrl
.public gAudioPlayer
.public gTaisenRouteHiddenTeamName
.public gTaisenRouteHiddenOpponentName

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

	arm_func_start TaisenRouteUpdateMenuColors
TaisenRouteUpdateMenuColors: ; 0x0211AF2C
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
	arm_func_end TaisenRouteUpdateMenuColors

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute6dimMapEv
_ZN31CMainAdventureScreenTaisenRoute6dimMapEv: ; 0x0211B074
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r5, r0
	mov r4, #0
	ldr r7, _0211B11C ; =0x00005AD6
	ldr r6, _0211B120 ; =g3DPlaneCtrl
	b _0211B0D8
_0211B08C:
	add r0, r5, r4, lsl #2
	ldr r1, [r0, #0x218]
	cmp r1, #0
	ble _0211B0D4
	ldr r0, [r5, #0x1e0]
	cmp r0, r1
	ldrne r0, [r5, #0x1b8]
	cmpne r0, r1
	ldrne r0, [r5, #0x1bc]
	cmpne r0, r1
	ldrne r0, [r5, #0x1c0]
	cmpne r0, r1
	ldrne r0, [r5, #0x1c4]
	cmpne r0, r1
	beq _0211B0D4
	ldr r0, [r6]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211B0D4:
	add r4, r4, #1
_0211B0D8:
	cmp r4, #0x20
	blt _0211B08C
	ldr r1, [r5, #0x54]
	cmp r1, #0
	beq _0211B0FC
	ldr r0, _0211B120 ; =g3DPlaneCtrl
	ldr r2, _0211B11C ; =0x00005AD6
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211B0FC:
	ldr r1, [r5, #0x58]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0211B120 ; =g3DPlaneCtrl
	ldr r2, _0211B11C ; =0x00005AD6
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211B11C: .word 0x00005AD6
_0211B120: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute6dimMapEv

	arm_func_start TaisenRouteRestoreMapColors
TaisenRouteRestoreMapColors: ; 0x0211B124
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	mov r6, #0
	ldr r5, _0211B1A0 ; =0x00007FFF
	ldr r4, _0211B1A4 ; =g3DPlaneCtrl
	b _0211B15C
_0211B13C:
	add r0, r7, r6, lsl #2
	ldr r1, [r0, #0x218]
	cmp r1, #0
	ble _0211B158
	ldr r0, [r4]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211B158:
	add r6, r6, #1
_0211B15C:
	cmp r6, #0x20
	blt _0211B13C
	ldr r1, [r7, #0x54]
	cmp r1, #0
	beq _0211B180
	ldr r0, _0211B1A4 ; =g3DPlaneCtrl
	ldr r2, _0211B1A0 ; =0x00007FFF
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
_0211B180:
	ldr r1, [r7, #0x58]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0211B1A4 ; =g3DPlaneCtrl
	ldr r2, _0211B1A0 ; =0x00007FFF
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12setColorMaskEit
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211B1A0: .word 0x00007FFF
_0211B1A4: .word g3DPlaneCtrl
	arm_func_end TaisenRouteRestoreMapColors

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
	bl TaisenRoutePositionCursor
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
	bl TaisenRouteChangePage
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
	bl TaisenRoutePositionCursor
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211B450: .word g3DPlaneCtrl
_0211B454: .word gAudioPlayer
_0211B458: .word 0x000040D3
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi

	arm_func_start TaisenRoutePositionCursor
TaisenRoutePositionCursor: ; 0x0211B45C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r4, #0
	ldr r6, _0211B50C ; =g3DPlaneCtrl
	sub r7, r4, #0x100
	mov r5, r0
	str r4, [sp]
	ldr r0, [r6]
	ldr r1, [r5, #0x1e0]
	mov r3, r7
	mov r2, #2
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r4, [sp]
	mov r4, #1
	ldr r0, [r6]
	ldr r1, [r5, #0x1f4]
	mov r2, r4
	mov r3, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldrb r0, [r5, #0x418]
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldrb r2, [r5, #0x40f]
	mov r1, #0x4a
	ldr r3, [r5, #0x3f8]
	mla r0, r2, r1, r5
	add r0, r0, #0x400
	ldrsh r0, [r0, #0x58]
	mov r2, r4
	sub r0, r0, r3
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrb r4, [r5, #0x40f]
	ldr r3, [r5, #0x3f4]
	ldr r0, [r6]
	mla r1, r4, r1, r5
	add r1, r1, #0x400
	ldrsh r4, [r1, #0x56]
	ldr r1, [r5, #0x1f4]
	sub r3, r4, r3
	mov r3, r3, lsl #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211B50C: .word g3DPlaneCtrl
	arm_func_end TaisenRoutePositionCursor

	arm_func_start TaisenRouteUpdateDetailsPanel
TaisenRouteUpdateDetailsPanel: ; 0x0211B510
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r0
	ldrb r1, [r6, #0x40f]
	bl _ZN31CMainAdventureScreenTaisenRoute15hasMarkedAccessEi
	ldrb r1, [r6, #0x40f]
	mov r4, #0x4a
	mov r7, r0
	mla r5, r1, r4, r6
	ldrb r3, [r5, #0x452]
	mov r0, r6
	add r2, r6, #0x400
	strb r3, [r6, #0x41f]
	ldrb r3, [r5, #0x454]
	strh r3, [r2, #0x20]
	bl _ZN31CMainAdventureScreenTaisenRoute17usesSecondRecruitEi
	strb r0, [r6, #0x450]
	cmp r7, #0
	beq _0211B5B4
	ldrb r1, [r6, #0x40f]
	add r0, r6, #0x5e
	add r0, r0, #0x400
	mla r0, r1, r4, r0
	add r1, r6, #0x22
	mov r5, #0x16
	mov r2, r5
	add r1, r1, #0x400
	bl MI_CpuCopy8
	add r0, r6, #0x78
	add r1, r6, #0x38
	ldrb r3, [r6, #0x40f]
	add r0, r0, #0x400
	mov r2, r5
	mla r0, r3, r4, r0
	add r1, r1, #0x400
	bl MI_CpuCopy8
	ldrb r1, [r6, #0x40f]
	mov r0, #0
	strb r0, [r6, #0x451]
	mla r0, r1, r4, r6
	ldrb r1, [r0, #0x499]
	b _0211B61C
_0211B5B4:
	add r1, r6, #0x22
	mov r5, #0xb
	ldr r0, _0211B648 ; =0x0211FB84
	mov r2, r5
	add r1, r1, #0x400
	bl MI_CpuCopy8
	add r1, r6, #0x38
	ldr r0, _0211B64C ; =0x0211FB90
	mov r2, r5
	add r1, r1, #0x400
	bl MI_CpuCopy8
	ldrb r1, [r6, #0x40f]
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute19hasMetOpenConditionEi
	cmp r0, #0
	moveq r2, #0
	subeq r1, r2, #1
	addeq r0, r6, #0x400
	streqb r2, [r6, #0x451]
	streqh r1, [r0, #0x4e]
	beq _0211B624
	ldrb r1, [r6, #0x40f]
	mov r0, #1
	strb r0, [r6, #0x451]
	mla r0, r1, r4, r6
	ldrb r1, [r0, #0x49a]
_0211B61C:
	add r0, r6, #0x400
	strh r1, [r0, #0x4e]
_0211B624:
	ldr r0, [r6, #0x4c]
	add r1, r6, #0x1e
	ldr r2, [r0]
	add r1, r1, #0x400
	ldr r2, [r2, #0x3c]
	blx r2
	mov r0, #0
	strb r0, [r6, #0x41e]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211B648: .word gTaisenRouteHiddenTeamName
_0211B64C: .word gTaisenRouteHiddenOpponentName
	arm_func_end TaisenRouteUpdateDetailsPanel

	arm_func_start TaisenRouteUpdatePageTextures
TaisenRouteUpdatePageTextures: ; 0x0211B650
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
	bl TaisenRouteReleasePageSprite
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
	bl TaisenRouteLoadPageSprite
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
	arm_func_end TaisenRouteUpdatePageTextures
