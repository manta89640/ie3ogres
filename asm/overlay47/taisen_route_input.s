	.include "/macros/function.inc"
.public FUN_ov0_020cd104
.public FUN_ov0_020cd110
.public _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
.public _ZN31CMainAdventureScreenTaisenRoute15hasMarkedAccessEi
.public _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
.public _ZN31CMainAdventureScreenTaisenRoute9beginExitEv
.public _ZN31CMainAdventureScreenTaisenRoute12requestMatchEv
.public _ZN31CMainAdventureScreenTaisenRoute14confirmRecruitEv
.public TaisenRouteHandleButtonFocus
.public TaisenRouteHandleButtonPress
.public TaisenRouteHandleMapTouch
.public _ZN31CMainAdventureScreenTaisenRoute10changePageEii
.public _Z17BuildPracticePathPcPKcii
.public _ZN11AudioPlayer10playEffectEi
.public _ZN12CSprAnimCtrl6isBusyEv
.public _ZN14CSprButtonCtrl11handleTouchEP6TPDatai
.public _ZN14CSprButtonCtrl11pressButtonEt
.public _ZN14CSprButtonCtrl12getFocusedIdEv
.public _ZN14CSprButtonCtrl6isBusyEv
.public _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
.public _ZN31CMainAdventureScreenTaisenRoute16beginRecruitmentEv
.public _ZN31CMainAdventureScreenTaisenRoute16claimRecruitmentEv
.public _ZN9CRpgWorld15setScriptResultEii
.public g2DAdventureLogic
.public gAudioPlayer
.public gRpgWorld
.public gSprAnimCtrl
.public gSprButtonCtrl
.public gTaisenRouteIndex
.public _ZTV31CMainAdventureScreenTaisenRoute
.public gTaisenRouteGameFolder
.public gTaisenRouteBackgroundNameFormat

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRouteC1EP14CScreenManager
_ZN31CMainAdventureScreenTaisenRouteC1EP14CScreenManager: ; 0x0211E17C
	stmfd sp!, {r3, r4, r5, lr}
	ldr r3, _0211E298 ; =0x0211F9B0
	mov r4, r0
	str r3, [r4]
	ldr r2, _0211E29C ; =0x02099E8E
	mov r5, r1
	add r0, r4, #0x8f
	ldrb r2, [r2]
	ldr r1, _0211E2A0 ; =0x0211FBA4
	add r0, r0, #0x1300
	mov r3, #1
	bl _Z17BuildPracticePathPcPKcii
	mov r3, #0
	ldr r1, _0211E2A4 ; =0x0211FBAC
	add r0, r4, #0x1000
	str r1, [r0, #0x3d0]
	str r5, [r4, #0x4c]
	strb r3, [r4, #0x50]
	mov r12, r3
	mov r1, #1
_0211E1CC:
	add r2, r4, r3, lsl #2
	add r0, r4, r3
	str r12, [r2, #0x54]
	add r3, r3, #1
	strb r1, [r0, #0x5c]
	cmp r3, #2
	blt _0211E1CC
	add r0, r4, #0x1000
	add r1, r4, #0x1300
	add r2, r4, #0x400
	mov r3, #0x100
	strh r12, [r1, #0x54]
	strb r12, [r4, #0x40e]
	str r12, [r4, #0x410]
	str r12, [r4, #0x414]
	strb r12, [r0, #0x358]
	strb r12, [r0, #0x356]
	strb r12, [r0, #0x357]
	strb r12, [r0, #0x359]
	str r12, [r0, #0x350]
	strh r12, [r2, #0x1a]
	strb r12, [r4, #0x418]
	str r12, [r4, #0x3f4]
	str r12, [r4, #0x3f8]
	str r12, [r4, #4]
	str r12, [r4, #8]
	str r3, [r4, #0xc]
	str r12, [r4, #0x10]
	mov r1, #0
_0211E240:
	add r0, r4, r12, lsl #2
	add r12, r12, #1
	str r1, [r0, #0x98]
	cmp r12, #0x26
	blo _0211E240
	mov r3, #0
_0211E258:
	add r0, r4, r1
	add r0, r0, #0x1000
	add r1, r1, #1
	strb r3, [r0, #0x338]
	cmp r1, #9
	blo _0211E258
	add r1, r4, #0x1000
	mvn r2, #0
	mov r0, r4
	strb r3, [r1, #0x341]
	str r2, [r1, #0x344]
	str r2, [r1, #0x360]
	strb r3, [r1, #0x368]
	str r2, [r1, #0x36c]
	strb r3, [r4, #0x41c]
	ldmfd sp!, {r3, r4, r5, pc}
_0211E298: .word _ZTV31CMainAdventureScreenTaisenRoute+8
_0211E29C: .word gTaisenRouteIndex
_0211E2A0: .word gTaisenRouteGameFolder
_0211E2A4: .word gTaisenRouteBackgroundNameFormat
	arm_func_end _ZN31CMainAdventureScreenTaisenRouteC1EP14CScreenManager

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute10updateKeysEtt
_ZN31CMainAdventureScreenTaisenRoute10updateKeysEtt: ; 0x0211E2A8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mov r9, r0
	add r0, r9, #0x1000
	ldrb r3, [r0, #0x356]
	mov r8, r1
	mov r7, r2
	cmp r3, #1
	mov r10, #0x4a
	ldr r4, _0211EA48 ; =gSprButtonCtrl
	mov r5, #1
	mov r6, #0
	bne _0211E2F8
	ldr r1, [r0, #0x350]
	add r1, r1, #1
	str r1, [r0, #0x350]
	cmp r1, #2
	strgeb r6, [r0, #0x356]
	strge r6, [r0, #0x350]
	strgeb r5, [r0, #0x359]
	b _0211E308
_0211E2F8:
	ldrb r1, [r0, #0x359]
	cmp r1, #1
	moveq r8, r7
	streqb r6, [r0, #0x359]
_0211E308:
	ldr r0, _0211EA4C ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r0, [r4]
	bl _ZN14CSprButtonCtrl6isBusyEv
	cmp r0, #0
	beq _0211E344
	ldr r0, [r4]
	add r0, r0, #0xf00
	ldrh r8, [r0, #0x38]
	cmp r8, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	strh r6, [r0, #0x38]
_0211E344:
	ldr r0, [r9, #0x60]
	cmp r0, #5
	ldreqb r0, [r9, #0x418]
	cmpeq r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r9
	ldr r1, [r0]
	ldr r1, [r1, #0x58]
	blx r1
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	add r0, r9, #0x1000
	ldrb r1, [r0, #0x37a]
	cmp r1, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r1, [r9, #0x64]
	cmp r1, #4
	addls pc, pc, r1, lsl #2
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E390: ; jump table
	b _0211E3A4 ; case 0
	b _0211E784 ; case 1
	b _0211E8B8 ; case 2
	b _0211E9B8 ; case 3
	b _0211EA18 ; case 4
_0211E3A4:
	tst r7, #0x200
	mov r10, #0x4a
	bne _0211E3B8
	tst r7, #0x100
	beq _0211E3EC
_0211E3B8:
	tst r8, #0x10
	beq _0211E3D0
	ldr r1, [r9, #0x410]
	mov r0, r9
	add r1, r1, #1
	b _0211E3E4
_0211E3D0:
	tst r8, #0x20
	beq _0211E3EC
	ldr r1, [r9, #0x410]
	mov r0, r9
	sub r1, r1, #1
_0211E3E4:
	mov r2, #0
	bl _ZN31CMainAdventureScreenTaisenRoute10changePageEii
_0211E3EC:
	ldrb r0, [r9, #0x418]
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	tst r8, #1
	beq _0211E4CC
	ldrb r1, [r9, #0x40f]
	mla r0, r1, r10, r9
	ldrb r0, [r0, #0x452]
	cmp r0, #0
	moveq r0, #1
	movne r0, #0
	cmp r0, #0
	beq _0211E430
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E430:
	ldrb r1, [r9, #0x40f]
	mla r0, r1, r10, r9
	ldrb r0, [r0, #0x452]
	cmp r0, #2
	moveq r0, #1
	movne r0, #0
	cmp r0, #0
	beq _0211E45C
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute14confirmRecruitEv
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E45C:
	ldrb r1, [r9, #0x40f]
	mla r0, r1, r10, r9
	ldrb r0, [r0, #0x452]
	cmp r0, #3
	moveq r0, #1
	movne r0, #0
	cmp r0, #0
	beq _0211E48C
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E48C:
	ldrb r1, [r9, #0x40f]
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute15hasMarkedAccessEi
	cmp r0, #0
	beq _0211E4BC
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #6
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	mov r1, #2
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E4BC:
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E4CC:
	tst r8, #2
	beq _0211E4FC
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, [r4]
	mov r1, #5
	bl _ZN14CSprButtonCtrl11pressButtonEt
	mov r0, r9
	mov r1, #1
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E4FC:
	tst r8, #0x400
	beq _0211E52C
	ldr r0, [r4]
	mov r1, #0xa
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #6
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	mov r1, #4
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E52C:
	tst r8, #0x10
	beq _0211E62C
	ldrb r1, [r9, #0x40f]
	mla r0, r1, r10, r9
	ldrb r0, [r0, #0x452]
	cmp r0, #0
	moveq r0, #1
	movne r0, #0
	cmp r0, #1
	bne _0211E614
	add r0, r9, #0x1000
	ldrb r1, [r0, #0x358]
	cmp r1, #1
	bne _0211E5B0
	strb r6, [r0, #0x358]
	cmp r7, #0x50
	bne _0211E580
	mov r0, r9
	mov r1, #5
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E580:
	cmp r7, #0x40
	bne _0211E598
	mov r0, r9
	mov r1, #3
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E598:
	cmp r7, #0x10
	bne _0211E5B0
	mov r0, r9
	mov r1, #2
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E5B0:
	cmp r7, #0x50
	bne _0211E5D0
	mov r0, r9
	mov r1, #5
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	add r0, r9, #0x1000
	strb r6, [r0, #0x357]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E5D0:
	cmp r7, #0x10
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	add r1, r9, #0x1000
	ldrb r0, [r1, #0x357]
	cmp r0, #0
	addeq r0, r9, #0x1300
	streqb r5, [r1, #0x356]
	streqb r5, [r1, #0x357]
	streqh r8, [r0, #0x54]
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r9
	mov r1, #2
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	add r0, r9, #0x1000
	strb r6, [r0, #0x357]
	strb r6, [r0, #0x356]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E614:
	add r2, r9, #0x1000
	mov r0, r9
	mov r1, #2
	strb r5, [r2, #0x358]
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E62C:
	tst r8, #0x80
	beq _0211E644
	mov r0, r9
	mov r1, #4
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E644:
	tst r8, #0x20
	beq _0211E6C0
	ldrb r1, [r9, #0x40f]
	mla r0, r1, r10, r9
	ldrb r0, [r0, #0x452]
	cmp r0, #0
	moveq r0, #1
	movne r0, #0
	cmp r0, #1
	bne _0211E6B0
	cmp r7, #0x20
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	add r1, r9, #0x1000
	ldrb r0, [r1, #0x357]
	cmp r0, #0
	addeq r0, r9, #0x1300
	streqb r5, [r1, #0x356]
	streqb r5, [r1, #0x357]
	streqh r8, [r0, #0x54]
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r9
	mov r1, #1
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	add r0, r9, #0x1000
	strb r6, [r0, #0x357]
	strb r6, [r0, #0x356]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E6B0:
	mov r0, r9
	mov r1, #1
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E6C0:
	tst r8, #0x40
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	ldrb r1, [r9, #0x40f]
	mla r0, r1, r10, r9
	ldrb r0, [r0, #0x452]
	cmp r0, #0
	moveq r0, #1
	movne r0, #0
	cmp r0, #1
	bne _0211E774
	add r1, r9, #0x1000
	ldrb r0, [r1, #0x358]
	cmp r0, #1
	bne _0211E714
	mov r0, r9
	ldr r3, [r0]
	mov r2, r7
	ldr r3, [r3, #8]
	mov r1, #0x10
	blx r3
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E714:
	cmp r7, #0x50
	bne _0211E734
	mov r0, r9
	mov r1, #5
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	add r0, r9, #0x1000
	strb r6, [r0, #0x357]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E734:
	cmp r7, #0x40
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	ldrb r0, [r1, #0x357]
	cmp r0, #0
	addeq r0, r9, #0x1300
	streqb r5, [r1, #0x356]
	streqb r5, [r1, #0x357]
	streqh r8, [r0, #0x54]
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r9
	mov r1, #3
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	add r0, r9, #0x1000
	strb r6, [r0, #0x357]
	strb r6, [r0, #0x356]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E774:
	mov r0, r9
	mov r1, #3
	bl _ZN31CMainAdventureScreenTaisenRoute12updateCursorEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E784:
	tst r8, #1
	beq _0211E81C
	ldr r0, [r9, #0x2a0]
	cmp r0, #0
	bne _0211E7F4
	mov r5, #6
	ldr r0, [r4]
	mov r1, r5
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, r5
	bl _ZN11AudioPlayer10playEffectEi
	ldr r4, _0211EA54 ; =g2DAdventureLogic
	ldr r0, [r4]
	bl FUN_ov0_020cd110
	cmp r0, #0
	bne _0211E7DC
	ldr r0, _0211EA58 ; =0x020A9C40
	mov r1, #0xfc
	mov r2, #0
	bl _ZN9CRpgWorld15setScriptResultEii
	b _0211E7E8
_0211E7DC:
	ldr r0, [r4]
	mov r1, #0
	bl FUN_ov0_020cd104
_0211E7E8:
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute9beginExitEv
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E7F4:
	ldr r0, [r4]
	mov r1, #7
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	mov r1, #0
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E81C:
	tst r8, #2
	beq _0211E860
	mov r2, #1
	mov r0, r9
	mov r1, r6
	str r2, [r9, #0x2a0]
	bl _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
	ldr r0, [r4]
	mov r1, #7
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	mov r1, r6
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E860:
	tst r8, #0x40
	bne _0211E870
	tst r8, #0x80
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E870:
	ldr r1, [r9, #0x2a0]
	ldr r0, _0211EA50 ; =gAudioPlayer
	eor r1, r1, #1
	str r1, [r9, #0x2a0]
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, [r9, #0x2a0]
	cmp r0, #0
	mov r0, r9
	bne _0211E8A8
	mov r1, #1
	mov r2, #0
	bl _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E8A8:
	mov r1, #0
	mov r2, #1
	bl _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E8B8:
	tst r8, #1
	beq _0211E91C
	ldr r0, [r9, #0x2a0]
	cmp r0, #0
	bne _0211E8F4
	mov r5, #6
	ldr r0, [r4]
	mov r1, r5
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, r5
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	bl _ZN31CMainAdventureScreenTaisenRoute12requestMatchEv
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E8F4:
	ldr r0, [r4]
	mov r1, #7
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	mov r1, #0
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E91C:
	tst r8, #2
	beq _0211E960
	mov r2, #1
	mov r0, r9
	mov r1, r6
	str r2, [r9, #0x2a0]
	bl _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
	ldr r0, [r4]
	mov r1, #7
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	mov r1, r6
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E960:
	tst r8, #0x40
	bne _0211E970
	tst r8, #0x80
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E970:
	ldr r1, [r9, #0x2a0]
	ldr r0, _0211EA50 ; =gAudioPlayer
	eor r1, r1, #1
	str r1, [r9, #0x2a0]
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, [r9, #0x2a0]
	cmp r0, #0
	mov r0, r9
	bne _0211E9A8
	mov r1, #1
	mov r2, #0
	bl _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E9A8:
	mov r1, #0
	mov r2, #1
	bl _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211E9B8:
	ldrb r0, [r0, #0x378]
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	tst r8, #1
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #1
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, [r4]
	mov r1, #8
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldrb r1, [r9, #0x40f]
	mla r0, r1, r10, r9
	add r0, r0, #0x400
	ldrsh r1, [r0, #0x5a]
	cmp r1, #0
	ldreqsh r0, [r0, #0x74]
	cmpeq r0, #0
	mov r0, r9
	bne _0211EA10
	bl _ZN31CMainAdventureScreenTaisenRoute16claimRecruitmentEv
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211EA10:
	bl _ZN31CMainAdventureScreenTaisenRoute16beginRecruitmentEv
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211EA18:
	tst r8, #2
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r0, [r4]
	mov r1, #5
	bl _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, _0211EA50 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r9
	mov r1, #0
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211EA48: .word gSprButtonCtrl
_0211EA4C: .word gSprAnimCtrl
_0211EA50: .word gAudioPlayer
_0211EA54: .word g2DAdventureLogic
_0211EA58: .word gRpgWorld
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute10updateKeysEtt

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute8updateTPEP6TPData
_ZN31CMainAdventureScreenTaisenRoute8updateTPEP6TPData: ; 0x0211EA5C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r2, _0211EB4C ; =gSprAnimCtrl
	mov r4, r0
	ldr r0, [r2]
	mov r7, r1
	mov r6, #0
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #0
	ldreq r0, [r4, #0x60]
	cmpeq r0, #5
	ldreqb r0, [r4, #0x418]
	cmpeq r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r5, _0211EB50 ; =gSprButtonCtrl
	mov r1, r7
	ldr r0, [r5]
	mov r2, r6
	bl _ZN14CSprButtonCtrl11handleTouchEP6TPDatai
	cmp r0, #1
	beq _0211EAC0
	cmp r0, #2
	beq _0211EAF4
	cmp r0, #3
	beq _0211EB18
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211EAC0:
	add r0, r4, #0x1000
	ldr r0, [r0, #0x35c]
	cmp r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, [r5]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r4
	bl TaisenRouteHandleButtonFocus
	add r0, r4, #0x1000
	mov r1, #1
	str r1, [r0, #0x35c]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211EAF4:
	add r0, r4, #0x1000
	mov r1, #2
	str r1, [r0, #0x35c]
	ldr r0, [r5]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r4
	bl TaisenRouteHandleButtonPress
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211EB18:
	add r0, r4, #0x1000
	ldr r0, [r0, #0x35c]
	cmp r0, #3
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, [r5]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r4
	bl TaisenRouteHandleMapTouch
	add r0, r4, #0x1000
	mov r1, #3
	str r1, [r0, #0x35c]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211EB4C: .word gSprAnimCtrl
_0211EB50: .word gSprButtonCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute8updateTPEP6TPData
