	.include "/macros/function.inc"
.public FUN_ov16_020ee4b4
.public FUN_ov16_020f52f4
.public _ZN31CMainAdventureScreenTaisenRoute14countPageNodesEv
.public TaisenRouteCreatePageBuffer
.public _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
.public _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
.public TaisenRouteUpdatePageTextures
.public _ZN31CMainAdventureScreenTaisenRoute13hasMarkerLinkEi
.public _ZN31CMainAdventureScreenTaisenRoute11hasWonMatchEi
.public _ZN31CMainAdventureScreenTaisenRoute19hasMetOpenConditionEi
.public _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
.public FX_Atan2Idx
.public VEC_Mag
.public _ZN10C3DSprFile10loadToVramEihi
.public _ZN10C3DSprFile11createTex16Ehh
.public _ZN11AudioPlayer10playStreamEiPKc
.public _ZN11AudioPlayer12FUN_0202c4a0El
.public _ZN11CLogicThink7addItemEii
.public _ZN12C3DPlaneCtrl11setRotationEiit
.public _ZN12C3DPlaneCtrl11setTexScaleEiiss
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN12C3DPlaneCtrl6setPosEiss
.public _ZN12C3DPlaneCtrl6setTexEiih
.public _ZN12C3DPlaneCtrl7setFlagEiitb
.public _ZN12C3DPlaneCtrl8setDepthEiij
.public _ZN12C3DPlaneCtrl8setTexSTEiiss
.public _ZN12C3DPlaneCtrl8setTexWHEiiss
.public _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
.public _ZN14CSprButtonCtrl11removeGroupEt
.public _ZN14CSprButtonCtrl14addPlaneButtonEttii
.public _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
.public _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
.public _ZN31CMainAdventureScreenTaisenRoute11traceAccessEii
.public _ZN31CMainAdventureScreenTaisenRoute17usesSecondRecruitEi
.public _ZN31CMainAdventureScreenTaisenRoute20canClaimFirstRecruitEv
.public _ZN31CMainAdventureScreenTaisenRoute21canClaimSecondRecruitEv
.public _ZN7SButton9setBoundsEiiii
.public _ZN8CUnitMan7hasUnitEti
.public _ZN8Graphics19DrawTextTexWithRubyEPciiiiiiiN12CFontManager9AlignmentE
.public g3DPlaneCtrl
.public gAudioPlayer
.public gLogicThink
.public gSprButtonCtrl
.public gUnitMan
.public gTaisenRouteScrollArrowLayout
.public gTaisenRouteScrollButtonLayout
.public gTaisenRouteRecruitMessage
.public gTaisenRouteRecruitSound
.public sprintf
.public strcpy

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

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute17positionMapPlanesEv
_ZN31CMainAdventureScreenTaisenRoute17positionMapPlanesEv: ; 0x0211BC88
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldrb r0, [r4, #0x50]
	add r0, r4, r0, lsl #2
	ldr r1, [r0, #0x54]
	cmp r1, #0
	beq _0211BCE0
	ldr r2, [r4, #0x410]
	ldr r0, _0211BD38 ; =g3DPlaneCtrl
	add r2, r4, r2, lsl #3
	ldr lr, [r2, #4]
	ldr r12, [r4, #0x3f4]
	ldr r3, [r2, #8]
	ldr r2, [r4, #0x3f8]
	sub r12, lr, r12
	sub r3, r3, r2
	mov r2, r12, lsl #0x10
	mov r3, r3, lsl #0x10
	ldr r0, [r0]
	mov r2, r2, asr #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiss
_0211BCE0:
	ldrb r0, [r4, #0x50]
	eor r0, r0, #1
	add r0, r4, r0, lsl #2
	ldr r1, [r0, #0x54]
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	ldr r2, [r4, #0x414]
	ldr r0, _0211BD38 ; =g3DPlaneCtrl
	add r2, r4, r2, lsl #3
	ldr lr, [r2, #4]
	ldr r12, [r4, #0x3f4]
	ldr r3, [r2, #8]
	ldr r2, [r4, #0x3f8]
	sub r4, lr, r12
	sub r3, r3, r2
	mov r2, r4, lsl #0x10
	mov r3, r3, lsl #0x10
	ldr r0, [r0]
	mov r2, r2, asr #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiss
	ldmfd sp!, {r4, pc}
_0211BD38: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute17positionMapPlanesEv

	arm_func_start TaisenRoutePositionMarkers
TaisenRoutePositionMarkers: ; 0x0211BD3C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	add r6, r10, r2, lsl #2
	ldr r0, [r6, #0x54]
	mov r9, r1
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r0, r10, #0x52
	mov r7, #1
	mov r8, #0
	add r5, r0, #0x400
	mov r4, #0xc0
	ldr r11, _0211BDE8 ; =g3DPlaneCtrl
	b _0211BDDC
_0211BD74:
	mov r0, #0x4a
	mla r1, r8, r0, r5
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211BDD8
	mov r0, #0x4a
	mla r0, r8, r0, r10
	ldrb r0, [r0, #0x453]
	cmp r9, r0
	bne _0211BDD8
	cmp r8, #0
	beq _0211BDD4
	mov r0, r10
	mov r1, r8
	bl _ZN31CMainAdventureScreenTaisenRoute13hasMarkerLinkEi
	cmp r0, #0
	bne _0211BDD4
	str r4, [sp]
	ldr r0, [r11]
	ldr r1, [r6, #0x54]
	mov r2, r7
	mov r3, #0x100
	bl _ZN12C3DPlaneCtrl6setPosEiiss
_0211BDD4:
	add r7, r7, #1
_0211BDD8:
	add r8, r8, #1
_0211BDDC:
	cmp r8, #0x21
	blt _0211BD74
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211BDE8: .word g3DPlaneCtrl
	arm_func_end TaisenRoutePositionMarkers

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute13positionLinksEv
_ZN31CMainAdventureScreenTaisenRoute13positionLinksEv: ; 0x0211BDEC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x14
	mov r10, r0
	mov r11, #0x4a
	mov r4, #1
	b _0211C01C
_0211BE04:
	sub r5, r4, #1
	mov r0, #0xa
	mla r0, r5, r0, r10
	add r0, r0, #0xd00
	ldrsh r6, [r0, #0xdc]
	ldrsh r7, [r0, #0xde]
	cmp r6, r7
	beq _0211C018
	mov r0, #1
	str r0, [sp]
	ldr r0, _0211C02C ; =g3DPlaneCtrl
	ldr r1, [r10, #0x1e4]
	ldr r0, [r0]
	mov r2, r4
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	mov r0, #0xa
	mla r1, r5, r0, r10
	ldrb r0, [r1, #0xde4]
	mov r3, #1
	cmp r0, #0
	beq _0211BE68
	ldrb r0, [r1, #0xde5]
	cmp r0, #0
	movne r3, #2
_0211BE68:
	mov r0, #0
	str r0, [sp]
	ldr r0, _0211C02C ; =g3DPlaneCtrl
	ldr r1, [r10, #0x1e4]
	ldr r0, [r0]
	mov r2, r4
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r0, #0xa
	mla r0, r5, r0, r10
	add r0, r0, #0xd00
	ldrh r8, [r0, #0xe2]
	ldrsh r9, [r0, #0xe0]
	cmp r8, #0
	cmpeq r9, #0
	bne _0211BF44
	smlabb r0, r7, r11, r10
	add r0, r0, #0x400
	ldrsh r3, [r0, #0x56]
	ldrsh r1, [r0, #0x58]
	smlabb r0, r6, r11, r10
	add r0, r0, #0x400
	ldrsh r2, [r0, #0x56]
	ldrsh r0, [r0, #0x58]
	sub r9, r3, r2
	sub r0, r1, r0
	str r0, [sp, #4]
	ldr r1, [sp, #4]
	mov r0, r9
	bl FX_Atan2Idx
	mov r8, r0
	smlabb r0, r7, r11, r10
	ldrb r1, [r0, #0x453]
	smlabb r0, r6, r11, r10
	ldrb r0, [r0, #0x453]
	cmp r1, r0
	beq _0211BF10
	mov r1, r8, lsr #0x1f
	rsb r0, r1, r8, lsl #18
	adds r0, r1, r0, ror #18
	addeq r0, r8, #0xa
	moveq r0, r0, lsl #0x10
	moveq r8, r0, lsr #0x10
_0211BF10:
	ldr r0, [sp, #4]
	str r9, [sp, #8]
	str r0, [sp, #0xc]
	mov r0, #0
	str r0, [sp, #0x10]
	add r0, sp, #8
	bl VEC_Mag
	mov r9, r0
	mov r0, #0xa
	mla r0, r5, r0, r10
	add r0, r0, #0xd00
	strh r8, [r0, #0xe2]
	strh r9, [r0, #0xe0]
_0211BF44:
	mov r0, #0xd
	mul r0, r9, r0
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldr r0, _0211C02C ; =g3DPlaneCtrl
	ldr r1, [r10, #0x1e4]
	ldr r0, [r0]
	mov r2, r4
	mov r3, #0x5f
	bl _ZN12C3DPlaneCtrl11setTexScaleEiiss
	ldr r0, _0211C02C ; =g3DPlaneCtrl
	ldr r1, [r10, #0x1e4]
	ldr r0, [r0]
	mov r3, r8
	mov r2, r4
	bl _ZN12C3DPlaneCtrl11setRotationEiit
	smlabb r1, r7, r11, r10
	add r1, r1, #0x400
	smlabb r2, r6, r11, r10
	add r2, r2, #0x400
	ldrsh r7, [r1, #0x56]
	ldrsh r6, [r2, #0x56]
	ldrsh r3, [r1, #0x58]
	ldrsh r1, [r2, #0x58]
	add r6, r7, r6
	ldr r5, [r10, #0x3f4]
	add r2, r3, r1
	add r1, r6, #0x28
	add r1, r1, r1, lsr #31
	rsb r1, r5, r1, asr #1
	mov r1, r1, lsl #0x10
	mov r3, r1, asr #0x10
	add r1, r2, #0x28
	sub r2, r3, #7
	mov r2, r2, lsl #0x10
	mov r3, r2, asr #0x10
	ldr r5, [r10, #0x3f8]
	add r1, r1, r1, lsr #31
	rsb r1, r5, r1, asr #1
	mov r1, r1, lsl #0x10
	mov r1, r1, asr #0x10
	add r0, r9, r9, lsr #31
	sub r1, r1, #2
	sub r0, r1, r0, asr #1
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldr r0, _0211C02C ; =g3DPlaneCtrl
	ldr r1, [r10, #0x1e4]
	ldr r0, [r0]
	mov r2, r4
	bl _ZN12C3DPlaneCtrl6setPosEiiss
_0211C018:
	add r4, r4, #1
_0211C01C:
	cmp r4, #0x84
	ble _0211BE04
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211C02C: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute13positionLinksEv

	arm_func_start TaisenRouteBuildMap
TaisenRouteBuildMap: ; 0x0211C030
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x24
	mov r7, #0
	mov r8, r1
	str r7, [sp, #0x20]
	ldr r2, [r8]
	mov r9, r0
	str r2, [sp, #4]
	ldr r4, _0211CA28 ; =g3DPlaneCtrl
	mov r10, r7
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	ldr r1, [r9, #0x64]
	mov r0, #0x3e8
	str r1, [r8, #0x1c]
	str r0, [r8, #0xa4]
	mov r6, #1
	add r11, sp, #0x20
	b _0211C108
_0211C078:
	mov r0, r9
	mov r1, r8
	mov r2, r11
	mov r3, r10
	str r6, [sp]
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	add r1, r9, r7, lsl #2
	add r1, r1, #0x1000
	add r2, r9, r7
	str r0, [r1, #0x314]
	add r0, r2, #0x1000
	ldrb r0, [r0, #0x338]
	cmp r0, #0
	beq _0211C104
	ldr r0, [r4]
	ldr r1, [r1, #0x314]
	mov r2, r6
	mov r3, #0x3e8
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r2, r9, r7, lsl #2
	add r1, r2, #0x1000
	ldr r3, [r2, #0x98]
	ldr r0, [r4]
	ldr r1, [r1, #0x314]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	add r1, r9, r7, lsl #2
	str r10, [sp]
	add r1, r1, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x314]
	mov r2, r6
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
_0211C104:
	add r7, r7, #1
_0211C108:
	cmp r7, #9
	blo _0211C078
	mov r0, r9
	mov r11, #0
	mov r6, #1
	add r10, sp, #0x20
	ldr r4, _0211CA28 ; =g3DPlaneCtrl
	bl TaisenRouteUpdatePageTextures
	mov r7, r11
	b _0211C184
_0211C130:
	mov r0, r9
	mov r1, r8
	mov r2, r10
	mov r3, r11
	str r6, [sp]
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	add r0, r9, r7, lsl #2
	str r1, [r0, #0x1b8]
	ldr r0, [r4]
	mov r2, r6
	mov r3, #0x1f4
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r1, r9, r7, lsl #2
	ldr r3, [r9, #0xe8]
	ldr r0, [r4]
	ldr r1, [r1, #0x1b8]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	add r7, r7, #1
_0211C184:
	cmp r7, #4
	blt _0211C130
	mov r10, #0
	str r10, [sp]
	ldr r4, _0211CA28 ; =g3DPlaneCtrl
	mov r2, #1
	ldr r1, [r9, #0x1b8]
	ldr r0, [r4]
	mov r3, r2
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1bc]
	mov r2, #1
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1c0]
	mov r2, #1
	mov r3, #3
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r10, [sp]
	mov r6, #2
	ldr r0, [r4]
	ldr r1, [r9, #0x1c4]
	mov r2, #1
	mov r3, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r0, r9
	bl TaisenRouteCreateScrollButtons
	add r7, sp, #0x20
	mov r0, r9
	mov r1, r8
	mov r3, r10
	mov r2, r7
	str r6, [sp]
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	str r1, [r9, #0x1e0]
	mov r11, #0x64
	ldr r0, [r4]
	mov r2, #1
	mov r3, r11
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r9, #0xc4]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e0]
	mov r2, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e0]
	mov r2, #1
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e0]
	mov r2, #1
	mov r3, r10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r4]
	ldr r1, [r9, #0x1e0]
	mov r2, r6
	mov r3, r11
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r9, #0xc0]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e0]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e0]
	mov r2, r6
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r10, [sp]
	mov r2, r6
	sub r6, r11, #0x164
	ldr r0, [r4]
	ldr r1, [r9, #0x1e0]
	mov r3, r6
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	mov r0, r9
	mov r1, r8
	mov r2, r7
	mov r3, r10
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	str r1, [r9, #0x1f4]
	ldr r0, [r4]
	mov r2, #1
	mov r3, r11
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r9, #0xbc]
	ldr r0, [r4]
	ldr r1, [r9, #0x1f4]
	mov r2, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1f4]
	mov r2, #1
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1f4]
	mov r3, r6
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	mov r2, r7
	mov r0, r9
	mov r1, r8
	mov r3, r10
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	str r1, [r9, #0x1c8]
	ldr r0, [r4]
	mov r2, #1
	mov r3, #0x32
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r9, #0xd0]
	ldr r0, [r4]
	ldr r1, [r9, #0x1c8]
	mov r2, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r10, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1c8]
	mov r2, #1
	mov r3, r10
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldr r0, [r9, #0xcc]
	ldr r1, [r9, #0xd0]
	ldr r4, _0211CA2C ; =gSprButtonCtrl
	and r7, r0, #0xff
	and r6, r1, #0xff
	ldr r0, [r4]
	mov r1, #1
	bl _ZN14CSprButtonCtrl11removeGroupEt
	str r11, [sp]
	ldr r0, [r4]
	ldr r3, [r9, #0x1c8]
	mov r1, #1
	mov r2, #5
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r4, r0
	beq _0211C468
	mov r11, #0x18
	mov r1, #0xd0
	mov r2, #0xa8
	mov r3, #0x30
	str r11, [sp]
	bl _ZN7SButton9setBoundsEiiii
	mov r1, #1
	add r0, r4, #0x3a
	mov r2, r10
	mov r3, r10
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r6
	add r0, r4, #0x3a
	mov r2, r10
	mov r3, r10
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r1, #1
	add r0, r4, #0x3e
	mov r2, r10
	mov r3, r10
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r4, #0x3e
	mov r1, r7
	mov r2, r10
	mov r3, r10
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211C468:
	mov r10, #0xa8
	str r10, [sp]
	ldr r4, _0211CA28 ; =g3DPlaneCtrl
	ldr r1, [r9, #0x1c8]
	ldr r0, [r4]
	mov r2, #1
	mov r3, #0xd0
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r1, #1
	str r1, [sp]
	add r2, sp, #0x20
	mov r0, r9
	mov r1, r8
	mov r3, #0
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	str r1, [r9, #0x1cc]
	ldr r0, [r4]
	mov r2, #1
	mov r3, #0x14
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r9, #0xd4]
	ldr r0, [r4]
	ldr r1, [r9, #0x1cc]
	mov r2, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r9, #0x1cc]
	mov r2, #1
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldr r0, [r9, #0xd8]
	ldr r1, [r9, #0xd4]
	ldr r7, _0211CA2C ; =gSprButtonCtrl
	and r6, r0, #0xff
	mov r11, #7
	and r4, r1, #0xff
	ldr r0, [r7]
	mov r1, r11
	bl _ZN14CSprButtonCtrl11removeGroupEt
	mov r0, #0x64
	str r0, [sp]
	ldr r0, [r7]
	ldr r3, [r9, #0x1cc]
	mov r1, r11
	mov r2, #0xa
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r7, r0
	beq _0211C5A0
	mov r11, #0x18
	mov r2, r10
	mov r1, #0x98
	mov r3, #0x38
	str r11, [sp]
	bl _ZN7SButton9setBoundsEiiii
	mov r2, #0
	mov r1, #1
	add r0, r7, #0x3a
	mov r3, r2
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r2, #0
	mov r1, r4
	add r0, r7, #0x3a
	mov r3, r2
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r2, #0
	mov r1, #1
	add r0, r7, #0x3e
	mov r3, r2
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r2, #0
	add r0, r7, #0x3e
	mov r1, r6
	mov r3, r2
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211C5A0:
	mov r0, #0xa8
	str r0, [sp]
	ldr r0, _0211CA28 ; =g3DPlaneCtrl
	ldr r1, [r9, #0x1cc]
	ldr r0, [r0]
	mov r2, #1
	mov r3, #0x98
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute14countPageNodesEv
	ldr r1, [r9, #0x410]
	mov r0, r9
	bl TaisenRouteCreatePageBuffer
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute17positionMapPlanesEv
	mov r0, #0x21
	mov r4, #0
	str r0, [sp]
	mov r0, r9
	mov r1, r8
	add r2, sp, #0x20
	mov r3, r4
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	str r0, [r9, #0x1e8]
	add r0, r9, #0x52
	add r0, r0, #0x400
	mvn r11, #0
	str r0, [sp, #8]
	add r0, r11, #0x2000
	str r0, [sp, #0xc]
	add r0, r11, #0xf000
	str r0, [sp, #0x1c]
	add r0, r11, #0x2000
	str r0, [sp, #0x18]
	add r0, r11, #0xf800
	str r0, [sp, #0x14]
	add r0, r11, #0x2000
	str r0, [sp, #0x10]
	b _0211C90C
_0211C63C:
	ldr r1, [sp, #8]
	mov r2, #0x4a
	mla r1, r4, r2, r1
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211C908
	ldr r0, _0211CA28 ; =g3DPlaneCtrl
	ldr r1, [r9, #0x1e8]
	ldr r0, [r0]
	add r2, r4, #1
	mov r3, #0x2bc
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	mov r0, #0x4a
	mla r0, r4, r0, r9
	ldrb r0, [r0, #0x452]
	cmp r0, #3
	addls pc, pc, r0, lsl #2
	b _0211C8E8
_0211C688: ; jump table
	b _0211C698 ; case 0
	b _0211C8A0 ; case 1
	b _0211C6A0 ; case 2
	b _0211C8A0 ; case 3
_0211C698:
	mov r5, #0x1e
	b _0211C8E8
_0211C6A0:
	mov r0, r9
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	mov r6, r0
	mov r0, #0x4a
	mla r0, r4, r0, r9
	ldrb r2, [r0, #0x454]
	mov r0, r9
	mov r1, r4
	mov r2, r2, lsl #1
	ldrh r3, [r6, r2]
	mov r2, r11
	and r10, r3, #0xe000
	mov r7, r10, asr #0xd
	bl _ZN31CMainAdventureScreenTaisenRoute11traceAccessEii
	cmp r0, r10, asr #13
	ble _0211C724
	mov r7, r0
	mov r0, r0, lsl #0x10
	mov r0, r0, lsr #0x10
	mov r2, r0, lsl #0x1d
	mov r0, #0x4a
	mla r0, r4, r0, r9
	ldrb r0, [r0, #0x454]
	ldr r1, [sp, #0xc]
	mov r0, r0, lsl #1
	ldrh r3, [r6, r0]
	and r1, r3, r1
	strh r1, [r6, r0]
	ldrh r1, [r6, r0]
	orr r1, r1, r2, lsr #16
	strh r1, [r6, r0]
_0211C724:
	mov r0, r9
	mov r1, r4
	bl _ZN31CMainAdventureScreenTaisenRoute17usesSecondRecruitEi
	movs r10, r0
	mov r0, #0x4a
	mla r0, r4, r0, r9
	add r0, r0, #0x400
	ldrnesh r0, [r0, #0x74]
	ldreqsh r0, [r0, #0x5a]
	cmp r0, #1
	blt _0211C820
	mov r0, #0x4a
	mla r0, r4, r0, r9
	add r0, r0, #0x400
	cmp r10, #0
	ldrnesh r0, [r0, #0x76]
	ldreqsh r0, [r0, #0x5c]
	cmp r7, #3
	bne _0211C820
	mov r0, r0, lsl #0x10
	mov r1, r0, lsr #0x10
	ldr r0, _0211CA30 ; =gUnitMan
	mov r2, #0
	bl _ZN8CUnitMan7hasUnitEti
	cmp r0, #0
	bne _0211C820
	mov r0, #0x4a
	mla r2, r4, r0, r9
	ldrb r0, [r2, #0x454]
	cmp r10, #0
	mov r3, r0, lsl #1
	beq _0211C7E0
	ldrh r1, [r6, r3]
	ldr r0, [sp, #0x14]
	and r0, r1, r0
	strh r0, [r6, r3]
	ldrh r0, [r6, r3]
	strh r0, [r6, r3]
	ldrb r0, [r2, #0x454]
	mov r2, r0, lsl #1
	ldrh r1, [r6, r2]
	ldr r0, [sp, #0x10]
	and r0, r1, r0
	strh r0, [r6, r2]
	ldrh r0, [r6, r2]
	orr r0, r0, #0x4000
	b _0211C818
_0211C7E0:
	ldrh r1, [r6, r3]
	ldr r0, [sp, #0x1c]
	and r0, r1, r0
	strh r0, [r6, r3]
	ldrh r0, [r6, r3]
	strh r0, [r6, r3]
	ldrb r0, [r2, #0x454]
	mov r2, r0, lsl #1
	ldrh r1, [r6, r2]
	ldr r0, [sp, #0x18]
	and r0, r1, r0
	strh r0, [r6, r2]
	ldrh r0, [r6, r2]
	orr r0, r0, #0x2000
_0211C818:
	strh r0, [r6, r2]
	mov r7, #2
_0211C820:
	mov r0, r9
	mov r1, r4
	bl _ZN31CMainAdventureScreenTaisenRoute17usesSecondRecruitEi
	cmp r0, #0
	beq _0211C86C
	cmp r7, #3
	addls pc, pc, r7, lsl #2
	b _0211C8E8
_0211C840: ; jump table
	b _0211C850 ; case 0
	b _0211C860 ; case 1
	b _0211C858 ; case 2
	b _0211C864 ; case 3
_0211C850:
	mov r5, #0x18
	b _0211C8E8
_0211C858:
	mov r5, #0x19
	b _0211C8E8
_0211C860:
	b _0211C850
_0211C864:
	mov r5, #0x1a
	b _0211C8E8
_0211C86C:
	cmp r7, #3
	addls pc, pc, r7, lsl #2
	b _0211C8E8
_0211C878: ; jump table
	b _0211C888 ; case 0
	b _0211C890 ; case 1
	b _0211C890 ; case 2
	b _0211C898 ; case 3
_0211C888:
	mov r5, #0x15
	b _0211C8E8
_0211C890:
	mov r5, #0x16
	b _0211C8E8
_0211C898:
	mov r5, #0x17
	b _0211C8E8
_0211C8A0:
	mov r0, r9
	mov r1, r4
	bl _ZN31CMainAdventureScreenTaisenRoute11hasWonMatchEi
	cmp r0, #0
	movne r5, #0x1c
	bne _0211C8E8
	mov r0, r9
	mov r1, r4
	bl _ZN31CMainAdventureScreenTaisenRoute13hasMarkerLinkEi
	cmp r0, #0
	movne r5, #0x1d
	bne _0211C8E8
	mov r0, r9
	mov r1, r4
	bl _ZN31CMainAdventureScreenTaisenRoute19hasMetOpenConditionEi
	mov r5, #0x1f
	cmp r0, #0
	moveq r5, #0x1b
_0211C8E8:
	ldr r0, _0211CA28 ; =g3DPlaneCtrl
	add r3, r9, r5, lsl #2
	ldr r3, [r3, #0x98]
	ldr r0, [r0]
	ldr r1, [r9, #0x1e8]
	add r2, r4, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
_0211C908:
	add r4, r4, #1
_0211C90C:
	cmp r4, #0x21
	blt _0211C63C
	mov r3, #0x21
	str r3, [sp]
	add r2, sp, #0x20
	mov r0, r9
	mov r1, r8
	mov r3, #0
	ldr r4, _0211CA28 ; =g3DPlaneCtrl
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	str r0, [r9, #0x1ec]
	mov r6, #1
	mov r5, #0x244
	b _0211C974
_0211C944:
	ldr r0, [r4]
	ldr r1, [r9, #0x1ec]
	mov r2, r6
	mov r3, r5
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r9, #0x118]
	ldr r0, [r4]
	ldr r1, [r9, #0x1ec]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	add r6, r6, #1
_0211C974:
	cmp r6, #0x21
	blt _0211C944
	ldrb r1, [r9, #0x50]
	mov r0, r9
	eor r1, r1, #1
	strb r1, [r9, #0x50]
	bl _ZN31CMainAdventureScreenTaisenRoute17positionNodeIconsEv
	ldr r1, [r9, #0x410]
	mov r0, r9
	bl TaisenRouteCreateNodeButtons
	mov r0, #0x84
	str r0, [sp]
	add r2, sp, #0x20
	mov r0, r9
	mov r1, r8
	mov r3, #0
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	str r0, [r9, #0x1e4]
	mov r6, #1
	mov r5, #0x320
	b _0211C9F8
_0211C9C8:
	ldr r0, [r4]
	ldr r1, [r9, #0x1e4]
	mov r2, r6
	mov r3, r5
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r9, #0xc8]
	ldr r0, [r4]
	ldr r1, [r9, #0x1e4]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	add r6, r6, #1
_0211C9F8:
	cmp r6, #0x84
	ble _0211C9C8
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute13positionLinksEv
	mov r0, r9
	mov r1, #0
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldr r1, [sp, #4]
	mov r0, r8
	bl FUN_ov16_020f52f4
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211CA28: .word g3DPlaneCtrl
_0211CA2C: .word gSprButtonCtrl
_0211CA30: .word gUnitMan
	arm_func_end TaisenRouteBuildMap

	arm_func_start TaisenRouteCreateNodeButtons
TaisenRouteCreateNodeButtons: ; 0x0211CA34
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	ldr r4, _0211CB08 ; =gSprButtonCtrl
	mov r10, r0
	ldr r0, [r4]
	mov r9, r1
	mov r1, #5
	bl _ZN14CSprButtonCtrl11removeGroupEt
	add r0, r10, #0x52
	mov r8, #0
	add r5, r10, r9, lsl #3
	add r7, r0, #0x400
	mov r6, #0x20
	mov r11, #0x64
	b _0211CAFC
_0211CA6C:
	mov r0, #0x4a
	mla r1, r8, r0, r7
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211CAF8
	mov r0, #0x4a
	mla r0, r8, r0, r10
	ldrb r0, [r0, #0x453]
	cmp r9, r0
	bne _0211CAF8
	add r0, r8, #0xb
	mov r0, r0, lsl #0x10
	str r11, [sp]
	mov r2, r0, lsr #0x10
	ldr r0, [r4]
	mov r1, #5
	mov r3, #0
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	cmp r0, #0
	beq _0211CAF8
	mov r1, #0x4a
	mla r1, r8, r1, r10
	str r6, [sp]
	add r1, r1, #0x400
	ldrsh r2, [r1, #0x58]
	ldrsh r3, [r1, #0x56]
	ldr r1, [r5, #4]
	add r12, r2, #4
	ldr r2, [r5, #8]
	add r3, r3, #4
	sub r1, r3, r1
	mov r3, r6
	sub r2, r12, r2
	bl _ZN7SButton9setBoundsEiiii
_0211CAF8:
	add r8, r8, #1
_0211CAFC:
	cmp r8, #0x21
	blt _0211CA6C
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211CB08: .word gSprButtonCtrl
	arm_func_end TaisenRouteCreateNodeButtons

	arm_func_start TaisenRouteBuildConfirmation
TaisenRouteBuildConfirmation: ; 0x0211CB0C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	ldr r7, [sp, #0x34]
	ldr r6, [sp, #0x38]
	mov r4, #0
	mov r10, r0
	str r4, [sp, #4]
	mov r9, r1
	mov r8, r2
	mov r11, r3
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	ldr r0, [r10, #0x64]
	mov r4, #0x1e
	str r0, [r9, #0x1c]
	mov r0, #0
	str r0, [r9]
	ldr r0, _0211CED8 ; =gSprButtonCtrl
	str r4, [r9, #0xa4]
	ldr r0, [r0]
	mov r1, #1
	bl _ZN14CSprButtonCtrl11removeGroupEt
	mov r0, #1
	str r0, [sp]
	mov r0, r10
	mov r1, r9
	mov r3, #0
	add r2, sp, #4
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r3, r4
	mov r5, r0
	ldr r4, _0211CEDC ; =g3DPlaneCtrl
	mov r1, r5
	ldr r0, [r4]
	mov r2, #1
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r0, r10, r8, lsl #2
	ldr r1, [r0, #0x98]
	ldr r0, [r4]
	and r3, r1, #0xff
	mov r1, r5
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, #1
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r0, [sp, #0x30]
	mov r1, r5
	mov r3, r11
	str r0, [sp]
	ldr r0, [r4]
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r1, r10, #0x1300
	ldrsh r3, [sp, #0x3c]
	ldrsh r2, [sp, #0x40]
	strh r7, [r1, #0x48]
	strh r3, [r1, #0x4c]
	strh r2, [r1, #0x4e]
	strh r6, [r1, #0x4a]
	mov r1, #1
	str r1, [sp]
	mov r0, r10
	mov r1, r9
	add r2, sp, #4
	mov r3, #0
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r5, r0
	ldr r0, [r4]
	mov r1, r5
	mov r2, #1
	mov r3, #0xf
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r10, #0xe0]
	ldr r0, [r4]
	mov r1, r5
	mov r2, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, #1
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r6, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, #1
	mov r3, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r10, #0xe4]
	ldr r1, [r10, #0xdc]
	and r8, r0, #0xff
	mov r0, #1
	and r5, r1, #0xff
	str r0, [sp]
	add r2, sp, #4
	mov r0, r10
	mov r1, r9
	mov r3, #0
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	str r1, [r10, #0x1d8]
	ldr r0, [r4]
	mov r2, #1
	mov r3, #0xa
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r10, #0xdc]
	ldr r0, [r4]
	ldr r1, [r10, #0x1d8]
	mov r2, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r10, #0x1d8]
	mov r2, #1
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r6, [sp]
	ldr r0, [r4]
	ldr r1, [r10, #0x1d8]
	mov r2, #1
	mov r3, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #0x64
	str r0, [sp]
	ldr r0, _0211CED8 ; =gSprButtonCtrl
	ldr r3, [r10, #0x1d8]
	ldr r0, [r0]
	mov r1, #3
	mov r2, #6
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r4, r0
	beq _0211CDA8
	mov r11, #0x17
	mov r1, r7
	mov r2, r6
	mov r3, #0x30
	str r11, [sp]
	bl _ZN7SButton9setBoundsEiiii
	mov r1, #1
	mov r2, r1
	mov r3, #0
	add r0, r4, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r2, #0
	add r0, r4, #0x3a
	mov r1, r5
	mov r3, r2
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r1, #1
	add r0, r4, #0x3e
	mov r2, r1
	mov r3, #0
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r2, #0
	add r0, r4, #0x3e
	mov r1, r8
	mov r3, r2
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211CDA8:
	mov r4, #0
	mov r6, #1
	add r2, sp, #4
	mov r0, r10
	mov r1, r9
	mov r3, r4
	str r6, [sp]
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	ldr r7, _0211CEDC ; =g3DPlaneCtrl
	str r1, [r10, #0x1dc]
	ldr r0, [r7]
	mov r2, r6
	mov r3, #0xa
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r10, #0xdc]
	ldr r0, [r7]
	ldr r1, [r10, #0x1dc]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r4, [sp]
	ldr r0, [r7]
	ldr r1, [r10, #0x1dc]
	mov r2, r6
	mov r3, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r0, [sp, #0x40]
	ldrsh r3, [sp, #0x3c]
	mov r2, r6
	str r0, [sp]
	ldr r0, [r7]
	ldr r1, [r10, #0x1dc]
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #0x64
	str r0, [sp]
	ldr r0, _0211CED8 ; =gSprButtonCtrl
	ldr r3, [r10, #0x1dc]
	ldr r0, [r0]
	mov r1, #3
	mov r2, #7
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r9, r0
	beq _0211CEC0
	ldrsh r1, [sp, #0x3c]
	ldrsh r2, [sp, #0x40]
	mov r7, #0x17
	mov r3, #0x30
	str r7, [sp]
	bl _ZN7SButton9setBoundsEiiii
	mov r1, r6
	mov r2, r6
	mov r3, r4
	add r0, r9, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r5
	add r0, r9, #0x3a
	mov r2, r6
	mov r3, r4
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	add r0, r9, #0x3e
	mov r1, r6
	mov r2, r6
	mov r3, r4
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r9, #0x3e
	mov r1, r8
	mov r2, r6
	mov r3, r4
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211CEC0:
	mov r0, r10
	mov r1, #1
	mov r2, #0
	bl TaisenRoutePositionChoiceCursor
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211CED8: .word gSprButtonCtrl
_0211CEDC: .word g3DPlaneCtrl
	arm_func_end TaisenRouteBuildConfirmation

	arm_func_start TaisenRouteBuildRecruitDialog
TaisenRouteBuildRecruitDialog: ; 0x0211CEE0
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xac
	mov r4, #0
	mov r10, r0
	str r4, [sp, #0x14]
	mov r9, r1
	mov r8, r2
	mov r11, r3
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	ldr r0, [r10, #0x64]
	mov r4, #0x14
	str r0, [r9, #0x1c]
	mov r0, #0
	str r0, [r9]
	ldr r0, _0211D308 ; =gSprButtonCtrl
	str r4, [r9, #0xa4]
	ldr r0, [r0]
	mov r1, #1
	bl _ZN14CSprButtonCtrl11removeGroupEt
	mov r0, #1
	str r0, [sp]
	mov r0, r10
	mov r1, r9
	add r2, sp, #0x14
	mov r3, #0
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r3, r4
	mov r5, r0
	ldr r4, _0211D30C ; =g3DPlaneCtrl
	mov r1, r5
	ldr r0, [r4]
	mov r2, #1
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r0, r10, r8, lsl #2
	ldr r1, [r0, #0x98]
	ldr r0, [r4]
	and r3, r1, #0xff
	mov r1, r5
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	mov r3, r0
	ldr r0, [r4]
	mov r1, r5
	mov r2, #1
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r0, [sp, #0xd0]
	mov r1, r5
	mov r2, #1
	str r0, [sp]
	ldr r0, [r4]
	mov r3, r11
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute20canClaimFirstRecruitEv
	cmp r0, #0
	beq _0211CFF8
	ldrb r2, [r10, #0x40f]
	mov r0, #0x4a
	add r1, r10, #0x5e
	smulbb r3, r2, r0
	add r0, r10, r3
	add r2, r0, #0x400
	add r1, r1, #0x400
	add r0, sp, #0x18
	add r1, r1, r3
	ldrsh r6, [r2, #0x5a]
	ldrsh r7, [r2, #0x5c]
	b _0211D034
_0211CFF8:
	mov r0, r10
	bl _ZN31CMainAdventureScreenTaisenRoute21canClaimSecondRecruitEv
	cmp r0, #0
	beq _0211D038
	ldrb r2, [r10, #0x40f]
	mov r0, #0x4a
	add r1, r10, #0x78
	smulbb r3, r2, r0
	add r0, r10, r3
	add r2, r0, #0x400
	ldrsh r6, [r2, #0x74]
	add r1, r1, #0x400
	ldrsh r7, [r2, #0x76]
	add r0, sp, #0x18
	add r1, r1, r3
_0211D034:
	bl strcpy
_0211D038:
	ldr r0, [r10, #0x1d0]
	mov r11, #1
	cmp r0, #0
	bne _0211D078
	ldr r4, _0211D30C ; =g3DPlaneCtrl
	mov r1, #5
	ldr r0, [r4]
	mov r2, #3
	bl _ZN10C3DSprFile11createTex16Ehh
	mov r0, r0, lsl #0x10
	mov r1, r0, asr #0x10
	str r1, [r10, #0x1d0]
	ldr r0, [r4]
	mov r2, r11
	mov r3, #0
	bl _ZN10C3DSprFile10loadToVramEihi
_0211D078:
	mov r8, #0
	add r2, sp, #0x14
	mov r0, r10
	mov r1, r9
	mov r3, r8
	str r11, [sp]
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r5, r0
	ldr r4, _0211D30C ; =g3DPlaneCtrl
	mov r1, r5
	ldr r0, [r4]
	mov r2, r11
	mov r3, #0xf
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r10, #0x1d0]
	ldr r0, [r4]
	mov r1, r5
	mov r2, r11
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0x40
	str r0, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, r11
	mov r3, #0x100
	bl _ZN12C3DPlaneCtrl8setTexWHEiiss
	str r8, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, r11
	mov r3, r8
	bl _ZN12C3DPlaneCtrl8setTexSTEiiss
	ldrsh r0, [sp, #0xd0]
	mov r1, r5
	mov r2, r11
	add r0, r0, #3
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldr r0, [r4]
	mov r3, r8
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r11, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, r11
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	cmp r6, #0
	add r4, sp, #0x2c
	ldr r1, _0211D310 ; =0x0211F66C
	movne r8, r11
	add r2, sp, #0x18
	mov r0, r4
	add r1, r1, r8, lsl #7
	bl sprintf
	mov r8, #1
	str r8, [sp]
	mov r5, #0
	str r5, [sp, #4]
	str r5, [sp, #8]
	str r5, [sp, #0xc]
	str r8, [sp, #0x10]
	ldr r1, [r10, #0x1d0]
	mov r0, r4
	mov r2, r8
	mov r3, r8
	bl _ZN8Graphics19DrawTextTexWithRubyEPciiiiiiiN12CFontManager9AlignmentE
	cmp r6, #0
	bne _0211D1C0
	ldr r4, _0211D314 ; =gLogicThink
	mov r1, r7
	mov r0, r4
	mov r2, r8
	bl FUN_ov16_020ee4b4
	cmp r0, #0
	beq _0211D1C0
	mov r0, r4
	mov r1, r7
	mov r2, r8
	bl _ZN11CLogicThink7addItemEii ; may be ov17 ; ov16(Mica)
_0211D1C0:
	mov r4, #1
	add r2, sp, #0x14
	mov r0, r10
	mov r1, r9
	mov r3, r5
	str r4, [sp]
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	ldr r6, _0211D30C ; =g3DPlaneCtrl
	str r1, [r10, #0x1d4]
	ldr r0, [r6]
	mov r2, r4
	mov r3, #0xa
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r1, [r10, #0x124]
	ldr r0, [r6]
	and r3, r1, #0xff
	ldr r1, [r10, #0x1d4]
	mov r2, r4
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r5, [sp]
	ldr r0, [r6]
	ldr r1, [r10, #0x1d4]
	mov r2, r4
	mov r3, r5
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r0, [sp, #0xd8]
	ldrsh r3, [sp, #0xd4]
	mov r2, r4
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r10, #0x1d4]
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #0x64
	str r0, [sp]
	ldr r0, _0211D308 ; =gSprButtonCtrl
	ldr r3, [r10, #0x1d4]
	ldr r0, [r0]
	mov r1, #6
	mov r2, #8
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r7, r0
	beq _0211D2D4
	ldrsh r1, [sp, #0xd4]
	ldrsh r2, [sp, #0xd8]
	mov r6, #0x18
	mov r3, #0x30
	str r6, [sp]
	bl _ZN7SButton9setBoundsEiiii
	mov r1, r5
	mov r2, r4
	mov r3, r5
	add r0, r7, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r5
	mov r2, r5
	add r0, r7, #0x3a
	mov r3, r5
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	add r0, r7, #0x3e
	mov r1, r5
	mov r2, r4
	mov r3, r5
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r7, #0x3e
	mov r1, r5
	mov r2, r4
	mov r3, r5
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211D2D4:
	ldr r6, _0211D318 ; =gAudioPlayer
	mov r1, #0x1e
	mov r0, r6
	bl _ZN11AudioPlayer12FUN_0202c4a0El
	ldr r2, _0211D31C ; =0x0211FB9C
	mov r0, r6
	mov r1, r5
	bl _ZN11AudioPlayer10playStreamEiPKc
	add r0, r10, #0x1000
	strb r4, [r0, #0x378]
	strb r5, [r0, #0x379]
	add sp, sp, #0xac
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211D308: .word gSprButtonCtrl
_0211D30C: .word g3DPlaneCtrl
_0211D310: .word gTaisenRouteRecruitMessage
_0211D314: .word gLogicThink
_0211D318: .word gAudioPlayer
_0211D31C: .word gTaisenRouteRecruitSound
	arm_func_end TaisenRouteBuildRecruitDialog

	arm_func_start TaisenRouteBuildNotice
TaisenRouteBuildNotice: ; 0x0211D320
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #8
	mov r7, #0
	mov r4, r0
	str r7, [sp, #4]
	mov r6, r1
	mov r9, r2
	mov r8, r3
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	ldr r1, [r4, #0x64]
	mov r5, #0x14
	str r1, [r6, #0x1c]
	ldr r0, _0211D3F8 ; =gSprButtonCtrl
	str r5, [r6, #0xa4]
	str r7, [r6]
	ldr r0, [r0]
	mov r1, #7
	bl _ZN14CSprButtonCtrl11removeGroupEt
	mov r1, r6
	mov r6, #1
	mov r0, r4
	add r2, sp, #4
	mov r3, r7
	str r6, [sp]
	bl _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r3, r5
	mov r5, r0
	ldr r10, _0211D3FC ; =g3DPlaneCtrl
	mov r1, r5
	ldr r0, [r10]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r0, r4, r9, lsl #2
	ldr r1, [r0, #0x98]
	ldr r0, [r10]
	and r3, r1, #0xff
	mov r1, r5
	mov r2, r6
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r7, [sp]
	ldr r0, [r10]
	mov r3, r7
	mov r1, r5
	mov r2, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r0, [sp, #0x28]
	mov r1, r5
	mov r2, r6
	str r0, [sp]
	ldr r0, [r10]
	mov r3, r8
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add sp, sp, #8
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211D3F8: .word gSprButtonCtrl
_0211D3FC: .word g3DPlaneCtrl
	arm_func_end TaisenRouteBuildNotice

	arm_func_start TaisenRoutePositionChoiceCursor
TaisenRoutePositionChoiceCursor: ; 0x0211D400
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	cmp r1, #0
	addne r0, r5, #0x1300
	ldrnesh r1, [r0, #0x4a]
	ldrnesh r3, [r0, #0x48]
	ldr r0, _0211D470 ; =g3DPlaneCtrl
	moveq r1, #0xc0
	str r1, [sp]
	mov r4, r2
	ldr r0, [r0]
	ldr r1, [r5, #0x1d8]
	moveq r3, #0x100
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	cmp r4, #0
	addne r0, r5, #0x1300
	ldrnesh r1, [r0, #0x4e]
	ldrnesh r3, [r0, #0x4c]
	ldr r0, _0211D470 ; =g3DPlaneCtrl
	moveq r1, #0xc0
	str r1, [sp]
	ldr r0, [r0]
	ldr r1, [r5, #0x1dc]
	moveq r3, #0x100
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldmfd sp!, {r3, r4, r5, pc}
_0211D470: .word g3DPlaneCtrl
	arm_func_end TaisenRoutePositionChoiceCursor

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute20positionScrollArrowsEv
_ZN31CMainAdventureScreenTaisenRoute20positionScrollArrowsEv: ; 0x0211D474
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x24
	mov r6, r0
	ldrb r0, [r6, #0x418]
	cmp r0, #0
	addeq sp, sp, #0x24
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
	mov r9, #0
	mvn r8, #0xbf
	mov r7, #1
	mov r5, r9
	ldr r4, _0211D58C ; =g3DPlaneCtrl
	b _0211D4C8
_0211D4A8:
	str r8, [sp]
	add r1, r6, r9, lsl #2
	ldr r0, [r4]
	ldr r1, [r1, #0x1b8]
	mov r2, r7
	mov r3, r5
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r9, r9, #1
_0211D4C8:
	cmp r9, #4
	blt _0211D4A8
	ldr r7, _0211D590 ; =0x0211F624
	add r5, sp, #4
	ldmia r7!, {r0, r1, r2, r3}
	mov r4, r5
	stmia r5!, {r0, r1, r2, r3}
	ldmia r7, {r0, r1, r2, r3}
	stmia r5, {r0, r1, r2, r3}
	ldr r0, [r6, #0x410]
	mov r5, #0
	sub r1, r0, #1
	strb r1, [sp, #4]
	ldr r1, [r6, #0x1b8]
	add r0, r0, #1
	str r1, [sp, #8]
	strb r0, [sp, #0x14]
	ldr r0, [r6, #0x1bc]
	str r0, [sp, #0x18]
	b _0211D57C
_0211D518:
	ldrb r0, [r4, r5, lsl #4]
	ldr r1, [r6, #0x414]
	cmp r1, r0
	bne _0211D578
	add r1, r4, r5, lsl #4
	ldrsh r0, [r1, #0xa]
	mov r7, #1
	ldr r6, _0211D58C ; =g3DPlaneCtrl
	str r0, [sp]
	ldrsh r3, [r1, #8]
	ldr r0, [r6]
	ldr r1, [r1, #4]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #0
	str r0, [sp]
	add r2, r4, r5, lsl #4
	ldr r0, [r6]
	ldr r1, [r2, #4]
	ldr r3, [r2, #0xc]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0211D578:
	add r5, r5, #1
_0211D57C:
	cmp r5, #2
	blo _0211D518
	add sp, sp, #0x24
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0211D58C: .word g3DPlaneCtrl
_0211D590: .word gTaisenRouteScrollArrowLayout
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute20positionScrollArrowsEv

	arm_func_start TaisenRouteCreateScrollButtons
TaisenRouteCreateScrollButtons: ; 0x0211D594
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x2c
	mov r9, #0
	mov r4, r0
	mvn r8, #0xbf
	mov r7, #1
	mov r6, r9
	ldr r5, _0211D714 ; =g3DPlaneCtrl
	b _0211D5D8
_0211D5B8:
	str r8, [sp]
	add r1, r4, r9, lsl #2
	ldr r0, [r5]
	ldr r1, [r1, #0x1b8]
	mov r2, r7
	mov r3, r6
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r9, r9, #1
_0211D5D8:
	cmp r9, #4
	blt _0211D5B8
	ldr r0, _0211D718 ; =gSprButtonCtrl
	mov r1, #2
	ldr r0, [r0]
	bl _ZN14CSprButtonCtrl11removeGroupEt
	ldr r6, _0211D71C ; =0x0211F644
	add r5, sp, #4
	ldmia r6!, {r0, r1, r2, r3}
	stmia r5!, {r0, r1, r2, r3}
	ldmia r6!, {r0, r1, r2, r3}
	stmia r5!, {r0, r1, r2, r3}
	ldmia r6, {r0, r1}
	stmia r5, {r0, r1}
	ldr r0, [r4, #0x1b8]
	mov r7, #1
	str r0, [sp, #8]
	ldr r0, [r4, #0x1bc]
	mov r8, #0x14
	str r0, [sp, #0x1c]
	ldr r0, [r4, #0x410]
	add r6, sp, #4
	cmp r0, #0
	movne r7, #0
	mul r2, r7, r8
	mov r0, #0x64
	str r0, [sp]
	add r1, r6, r2
	ldr r0, _0211D718 ; =gSprButtonCtrl
	ldr r3, [r1, #4]
	ldrb r2, [r6, r2]
	ldr r0, [r0]
	mov r1, #2
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r5, r0
	beq _0211D6E0
	mla r2, r7, r8, r6
	mov r3, #0x10
	str r3, [sp]
	ldrsh r1, [r2, #8]
	ldrsh r2, [r2, #0xa]
	bl _ZN7SButton9setBoundsEiiii
	mov r4, #0
	mov r9, #1
	mov r1, r4
	mov r2, r9
	mov r3, r4
	add r0, r5, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r5, #0x3a
	mov r1, r4
	mla r2, r7, r8, r6
	ldr r2, [r2, #0xc]
	mov r3, r4
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r2, r9
	add r0, r5, #0x3e
	mov r1, r4
	mov r3, r4
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mla r1, r7, r8, r6
	add r0, r5, #0x3e
	ldr r2, [r1, #0x10]
	mov r1, r4
	mov r3, r4
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211D6E0:
	add r1, sp, #4
	mov r0, #0x14
	mla r4, r7, r0, r1
	ldrsh r1, [r4, #0xa]
	ldr r0, _0211D714 ; =g3DPlaneCtrl
	mov r2, #1
	str r1, [sp]
	ldrsh r3, [r4, #8]
	ldr r0, [r0]
	ldr r1, [r4, #4]
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add sp, sp, #0x2c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_0211D714: .word g3DPlaneCtrl
_0211D718: .word gSprButtonCtrl
_0211D71C: .word gTaisenRouteScrollButtonLayout
	arm_func_end TaisenRouteCreateScrollButtons
