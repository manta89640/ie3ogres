	.include "/macros/function.inc"
	.include "/include/overlay47.inc"

	.text
	arm_func_start TaisenRouteLoadArchives
TaisenRouteLoadArchives: ; 0x02119F00
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, r0
	ldr r0, _02119F64 ; =0x0211FAB8
	add r1, r4, #0x68
	bl _ZN7Archive17ReadNewUncompressEPKcP9SFileData
	add r0, r4, #0x8f
	add r0, r0, #0x1300
	add r1, r4, #0x74
	bl _ZN7Archive17ReadNewUncompressEPKcP9SFileData
	ldr r0, _02119F68 ; =0x0211FAD4
	add r1, r4, #0x80
	bl _ZN7Archive17ReadNewUncompressEPKcP9SFileData
	ldr r0, _02119F6C ; =0x0211FAF4
	add r1, r4, #0x8c
	bl _ZN7Archive17ReadNewUncompressEPKcP9SFileData
	ldr r5, _02119F70 ; =gAudioPlayer
	mov r4, #1
	mov r0, r5
	mov r1, r4
	bl _ZN11AudioPlayer12unloadSeBankEi
	mov r0, r5
	mov r1, r4
	ldr r2, _02119F74 ; =0x0211FB1C
	bl _ZN11AudioPlayer12FUN_0202cdd4EiPKc
	ldmfd sp!, {r3, r4, r5, pc}
_02119F64: .word gTaisenRouteSpriteArchive
_02119F68: .word gTaisenRouteTeamEmblemHeader
_02119F6C: .word gTaisenRouteCursorPath
_02119F70: .word gAudioPlayer
_02119F74: .word gTaisenRouteSoundBank
	arm_func_end TaisenRouteLoadArchives

	arm_func_start TaisenRouteLoadNodeEmblems
TaisenRouteLoadNodeEmblems: ; 0x02119F78
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x1c
	ldr r7, _0211A0B4 ; =0x020A6C40
	mov r6, #0x800
	mov r9, #0
	mov r10, r0
	mov r0, r9
	mov r1, r7
	mov r2, r6
	bl MIi_CpuClearFast
	ldr r5, _0211A0B8 ; =0x020A7440
	mov r0, r9
	mov r1, r5
	mov r2, r6
	bl MIi_CpuClearFast
	ldr r4, _0211A0BC ; =0x020A7C40
	mov r0, r9
	mov r1, r4
	mov r2, r6
	bl MIi_CpuClearFast
	mov r0, r7
	mov r1, r6
	bl DC_FlushRange
	mov r0, r5
	mov r1, r6
	bl DC_FlushRange
	mov r0, r4
	mov r1, r6
	bl DC_FlushRange
	add r0, r10, #0x52
	mov r11, #0x4a
	add r8, r0, #0x400
	mov r7, r9
	mov r6, #1
	ldr r5, _0211A0C0 ; =g3DPlaneCtrl
	mov r4, r11
	b _0211A098
_0211A00C:
	mla r1, r9, r4, r8
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211A094
	mla r0, r9, r11, r10
	ldrb r0, [r0, #0x452]
	cmp r0, #1
	beq _0211A038
	cmp r0, #3
	bne _0211A094
_0211A038:
	mov r0, #0x4a
	mla r0, r9, r0, r10
	add r0, r0, #0x400
	ldrsh r1, [r0, #0x5c]
	ldr r0, [r10, #0x80]
	add r2, sp, #0x18
	add r3, sp, #0x14
	bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
	cmp r0, #0
	beq _0211A094
	ldr r3, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r0, [r5]
	mov r1, #5
	str r7, [sp]
	stmib sp, {r6, r7}
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
	ldr r2, _0211A0C4 ; =0x0211FB24
	mov r3, r7
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	add r1, r10, r9, lsl #2
	str r0, [r1, #0x134]
_0211A094:
	add r9, r9, #1
_0211A098:
	cmp r9, #0x21
	blt _0211A00C
	mov r0, r10
	mov r1, #2
	bl _ZN31CMainAdventureScreenTaisenRoute12releaseFilesEi
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A0B4: .word gMainScreen0
_0211A0B8: .word gMainScreen1
_0211A0BC: .word gMainScreen2
_0211A0C0: .word g3DPlaneCtrl
_0211A0C4: .word gTaisenRouteTeamEmblemArchive
	arm_func_end TaisenRouteLoadNodeEmblems

	arm_func_start TaisenRouteCheckNeighborPages
TaisenRouteCheckNeighborPages: ; 0x0211A0C8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r11, r0
	mov r10, r1
	ldr r0, _0211A18C ; =0x55555556
	mov r2, #3
	smull r1, r6, r0, r10
	add r6, r6, r10, lsr #31
	smull r0, r1, r2, r6
	mov r9, #0
	sub r6, r10, r0
	sub r5, r10, #1
	add r7, r10, #1
	sub r8, r10, #3
	add r4, r10, #3
	b _0211A17C
_0211A104:
	cmp r9, r10
	cmpne r9, r8
	beq _0211A14C
	ldr r0, _0211A18C ; =0x55555556
	smull r1, r2, r0, r9
	add r2, r2, r9, lsr #31
	mov r0, #3
	smull r1, r2, r0, r2
	subs r2, r9, r1
	beq _0211A134
	cmp r9, r7
	beq _0211A14C
_0211A134:
	cmp r6, #0
	beq _0211A144
	cmp r9, r5
	beq _0211A14C
_0211A144:
	cmp r9, r4
	bne _0211A178
_0211A14C:
	add r0, r11, r9, lsl #2
	ldr r1, [r0, #0x98]
	cmp r1, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, _0211A190 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A178:
	add r9, r9, #1
_0211A17C:
	cmp r9, #8
	ble _0211A104
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A18C: .word 0x55555556
_0211A190: .word g3DPlaneCtrl
	arm_func_end TaisenRouteCheckNeighborPages

	arm_func_start TaisenRouteLoadPageSprite
TaisenRouteLoadPageSprite: ; 0x0211A194
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x21c
	mov r6, r0
	mov r5, r1
	add r0, r6, r5, lsl #2
	ldr r0, [r0, #0x98]
	cmp r0, #0
	addne sp, sp, #0x21c
	ldmnefd sp!, {r4, r5, r6, r7, pc}
	add r7, sp, #0x1c
	ldr r1, _0211A250 ; =0x0211FB44
	mov r0, r7
	bl sprintf
	ldr r2, _0211A254 ; =0x0211F81C
	add r0, r6, #0x1000
	add r4, sp, #0x11c
	ldr r1, [r0, #0x3d0]
	ldr r2, [r2, r5, lsl #2]
	mov r0, r4
	bl sprintf
	ldr r1, [r6, #0x68]
	add r2, sp, #0x18
	mov r0, r4
	add r3, sp, #0x14
	bl _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
	add r0, r6, #0x1000
	ldrb r3, [r0, #0x37a]
	ldr r0, _0211A258 ; =g3DPlaneCtrl
	ldr lr, [sp, #0x14]
	ldr r12, [sp, #0x18]
	ldr r0, [r0]
	mov r4, #0
	mov r1, #1
	str r4, [sp]
	stmib sp, {r1, r4}
	str r12, [sp, #0xc]
	mov r2, r7
	mov r1, #5
	str lr, [sp, #0x10]
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	add r1, r6, r5, lsl #2
	str r0, [r1, #0x98]
	add r0, r6, r5
	add r0, r0, #0x1000
	strb r4, [r0, #0x338]
	add sp, sp, #0x21c
	ldmfd sp!, {r4, r5, r6, r7, pc}
_0211A250: .word gTaisenRoutePageSpritePath
_0211A254: .word gTaisenRoutePageBackgroundVariants
_0211A258: .word g3DPlaneCtrl
	arm_func_end TaisenRouteLoadPageSprite
