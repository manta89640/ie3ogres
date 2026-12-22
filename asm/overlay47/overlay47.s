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

	arm_func_start TaisenRouteReleasePageSprite
TaisenRouteReleasePageSprite: ; 0x0211A25C
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	mov r4, r1
	add r0, r5, r4, lsl #2
	ldr r1, [r0, #0x98]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _0211A2A0 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, r4
	add r1, r5, r4, lsl #2
	mov r2, #0
	str r2, [r1, #0x98]
	add r0, r0, #0x1000
	strb r2, [r0, #0x338]
	ldmfd sp!, {r3, r4, r5, pc}
_0211A2A0: .word g3DPlaneCtrl
	arm_func_end TaisenRouteReleasePageSprite

	arm_func_start TaisenRouteLoadRouteLayout
TaisenRouteLoadRouteLayout: ; 0x0211A2A4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x21c
	add r11, sp, #0x1c
	mov r10, r0
	ldr r1, _0211A3B0 ; =0x0211FB60
	mov r0, r11
	bl sprintf
	mov r9, #9
	mov r6, #0
	mov r5, #1
	add r8, sp, #0x11c
	ldr r7, _0211A3B4 ; =0x0211FA20
	ldr r4, _0211A3B8 ; =g3DPlaneCtrl
	b _0211A340
_0211A2DC:
	ldr r2, [r7, r9, lsl #2]
	ldr r1, _0211A3BC ; =0x0211FB7C
	mov r0, r8
	bl sprintf
	ldr r1, [r10, #0x68]
	mov r0, r8
	add r2, sp, #0x18
	add r3, sp, #0x14
	bl _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
	cmp r0, #0
	beq _0211A33C
	ldr r3, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r0, [r4]
	mov r1, #5
	str r6, [sp]
	stmib sp, {r5, r6}
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
	mov r2, r11
	mov r3, r6
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	add r1, r10, r9, lsl #2
	str r0, [r1, #0x98]
_0211A33C:
	add r9, r9, #1
_0211A340:
	cmp r9, #0x26
	blt _0211A2DC
	mov r0, r10
	bl TaisenRouteResolveNodeAccess
	ldr r0, _0211A3C0 ; =g2DAdventureLogic
	ldr r0, [r0]
	bl _ZN17C2DAdventureLogic14getRouteCursorEv ; may be ov15 ; ov0(Mica)
	ands r1, r0, #0xff
	beq _0211A36C
	mov r0, r10
	b _0211A378
_0211A36C:
	ldr r1, _0211A3C4 ; =0x02099E95
	mov r0, r10
	ldrb r1, [r1]
_0211A378:
	bl TaisenRouteRestoreNodeSelection
	mov r0, r10
	mov r1, #1
	bl _ZN31CMainAdventureScreenTaisenRoute12releaseFilesEi
	add r1, r10, #0x7b
	ldr r0, [r10, #0x8c]
	add r1, r1, #0x1300
	mov r2, #0x14
	bl MI_CpuCopy8
	mov r0, r10
	mov r1, #3
	bl _ZN31CMainAdventureScreenTaisenRoute12releaseFilesEi
	add sp, sp, #0x21c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A3B0: .word gTaisenRouteSpritePath
_0211A3B4: .word gTaisenRouteSpriteNames
_0211A3B8: .word g3DPlaneCtrl
_0211A3BC: .word gTaisenRouteSpriteNameFormat
_0211A3C0: .word g2DAdventureLogic
_0211A3C4: .word gRouteRulesActive
	arm_func_end TaisenRouteLoadRouteLayout

	arm_func_start TaisenRouteRestoreNodeSelection
TaisenRouteRestoreNodeSelection: ; 0x0211A3C8
	cmp r1, #0x21
	bxhs lr
	and r12, r1, #0xff
	mov r2, #0x4a
	mla r3, r12, r2, r0
	strb r1, [r0, #0x40e]
	strb r1, [r0, #0x40f]
	ldrb r2, [r3, #0x453]
	str r2, [r0, #0x410]
	ldrb r1, [r3, #0x453]
	add r2, r0, r2, lsl #3
	str r1, [r0, #0x414]
	ldr r1, [r2, #4]
	str r1, [r0, #0x3f4]
	ldr r1, [r2, #8]
	str r1, [r0, #0x3f8]
	bx lr
	arm_func_end TaisenRouteRestoreNodeSelection

	arm_func_start TaisenRouteResolveNodeAccess
TaisenRouteResolveNodeAccess: ; 0x0211A40C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	add r1, r10, #0x52
	ldr r0, [r10, #0x74]
	ldr r2, _0211A6D8 ; =0x0000098A
	add r1, r1, #0x400
	mov r9, #1
	bl MI_CpuCopy8
	add r0, r10, #0x52
	mov r7, #0
	add r6, r0, #0x400
	mvn r8, #0
	mov r11, #0x4a
_0211A440:
	mul r4, r7, r11
	mov r0, r10
	add r1, r6, r4
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211A54C
	add r5, r10, r4
	add r1, r5, #0x400
	ldrb r0, [r5, #0x453]
	ldrsh r2, [r1, #0x56]
	mov r0, r0, lsl #0x18
	add r0, r2, r0, asr #16
	strh r0, [r1, #0x56]
	ldrb r0, [r5, #0x452]
	cmp r0, #2
	bne _0211A500
	mov r0, r10
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	ldr r2, [r0, #0x44]
	mov r4, r9, lsl r7
	ldr r1, [r0, #0x48]
	orr r2, r2, r9, lsl r7
	str r2, [r0, #0x44]
	orr r1, r1, r4, asr #31
	str r1, [r0, #0x48]
	mov r0, r10
	mov r1, r7
	bl _ZN31CMainAdventureScreenTaisenRoute17usesSecondRecruitEi
	cmp r0, #0
	beq _0211A500
	mov r0, r10
	mov r1, r7
	mov r2, r8
	bl _ZN31CMainAdventureScreenTaisenRoute11traceAccessEii
	cmp r0, #2
	bne _0211A500
	mov r0, r10
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	ldr r2, [r0, #0x4c]
	ldr r3, [r0, #0x50]
	orr r2, r2, r4
	str r2, [r0, #0x4c]
	orr r1, r3, r4, asr #31
	str r1, [r0, #0x50]
_0211A500:
	ldrb r0, [r5, #0x452]
	cmp r0, #3
	bne _0211A54C
	mov r0, r10
	mov r1, r7
	bl _ZN31CMainAdventureScreenTaisenRoute11hasWonMatchEi
	cmp r0, #0
	beq _0211A54C
	mov r0, r10
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	ldr r4, [r0, #0x4c]
	mov r1, r9, lsl r7
	ldr r2, [r0, #0x50]
	orr r4, r4, r9, lsl r7
	str r4, [r0, #0x4c]
	orr r1, r2, r1, asr #31
	str r1, [r0, #0x50]
_0211A54C:
	add r7, r7, #1
	cmp r7, #0x21
	mov r4, #1
	mov r5, #0
	blo _0211A440
	mov r6, r5
	mov r7, r6
_0211A568:
	mov r0, #0x4a
	mul r8, r7, r0
	add r0, r10, #0x52
	add r1, r0, #0x400
	mov r0, r10
	add r1, r1, r8
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211A6C0
	mvn r0, #0
	add r11, r10, r8
	mov r8, #0
	str r0, [sp]
_0211A59C:
	add r0, r11, r8, lsl #1
	add r2, r0, #0x400
	ldrsh r1, [r2, #0x90]
	ldr r0, [sp]
	cmp r1, r0
	beq _0211A6B4
	mov r0, #0xa
	mla r9, r6, r0, r10
	add r1, r9, #0xd00
	strh r7, [r1, #0xdc]
	ldrsh r2, [r2, #0x90]
	mov r0, r10
	strh r2, [r1, #0xde]
	strh r5, [r1, #0xe2]
	strh r5, [r1, #0xe0]
	ldrsh r1, [r1, #0xdc]
	bl _ZN31CMainAdventureScreenTaisenRoute13hasMarkerLinkEi
	cmp r0, #0
	beq _0211A604
	add r1, r9, #0xd00
	ldrsh r1, [r1, #0xde]
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute13hasMarkerLinkEi
	cmp r0, #0
	movne r0, r4
	bne _0211A608
_0211A604:
	mov r0, r5
_0211A608:
	strb r0, [r9, #0xde4]
	mov r0, r10
	add r1, r9, #0xd00
	ldrsh r1, [r1, #0xdc]
	bl _ZN31CMainAdventureScreenTaisenRoute15hasUnlockedLinkEi
	cmp r0, #0
	beq _0211A640
	add r1, r9, #0xd00
	ldrsh r1, [r1, #0xde]
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute15hasUnlockedLinkEi
	cmp r0, #0
	movne r0, r4
	bne _0211A644
_0211A640:
	mov r0, r5
_0211A644:
	strb r0, [r9, #0xde5]
	add r0, r9, #0xd00
	ldrsh r1, [r0, #0xdc]
	cmp r1, #0
	ldrnesh r0, [r0, #0xde]
	cmpne r0, #0
	bne _0211A6B0
	strb r4, [r9, #0xde5]
	mov r0, r10
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	add r1, r9, #0xd00
	ldr r2, [r0, #0x4c]
	ldr r9, [r0, #0x50]
	ldrsh r3, [r1, #0xdc]
	orr r2, r2, r4, lsl r3
	mov r3, r4, lsl r3
	orr r3, r9, r3, asr #31
	str r2, [r0, #0x4c]
	str r3, [r0, #0x50]
	ldrsh r1, [r1, #0xde]
	orr r2, r2, r4, lsl r1
	str r2, [r0, #0x4c]
	mov r1, r4, lsl r1
	orr r1, r3, r1, asr #31
	str r1, [r0, #0x50]
_0211A6B0:
	add r6, r6, #1
_0211A6B4:
	add r8, r8, #1
	cmp r8, #4
	blo _0211A59C
_0211A6C0:
	add r0, r7, #1
	mov r0, r0, lsl #0x10
	mov r7, r0, asr #0x10
	cmp r7, #0x21
	blo _0211A568
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A6D8: .word 0x0000098A
	arm_func_end TaisenRouteResolveNodeAccess
