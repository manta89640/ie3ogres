	.include "/macros/function.inc"
.public MI_CpuCopy8
.public _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
.public _ZN17C2DAdventureLogic14getRouteCursorEv
.public _ZN31CMainAdventureScreenTaisenRoute11hasWonMatchEi
.public _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
.public _ZN31CMainAdventureScreenTaisenRoute11traceAccessEii
.public _ZN31CMainAdventureScreenTaisenRoute12releaseFilesEi
.public _ZN31CMainAdventureScreenTaisenRoute13hasMarkerLinkEi
.public _ZN31CMainAdventureScreenTaisenRoute15hasUnlockedLinkEi
.public _ZN31CMainAdventureScreenTaisenRoute17usesSecondRecruitEi
.public _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
.public g2DAdventureLogic
.public g3DPlaneCtrl
.public gRouteRulesActive
.public gTaisenRouteSpriteNameFormat
.public gTaisenRouteSpriteNames
.public gTaisenRouteSpritePath
.public sprintf

	.text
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
	bl _ZN31CMainAdventureScreenTaisenRoute20restoreNodeSelectionEj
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

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute20restoreNodeSelectionEj
_ZN31CMainAdventureScreenTaisenRoute20restoreNodeSelectionEj: ; 0x0211A3C8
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
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute20restoreNodeSelectionEj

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
