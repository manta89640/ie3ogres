	.include "/macros/function.inc"
.public FUN_ov0_020cd104
.public FUN_ov0_020cd110
.public FUN_ov16_0210f48c
.public TaisenRouteCheckNeighborPages
.public TaisenRouteCreatePageBuffer
.public TaisenRouteDestroyPageBuffer
.public TaisenRouteRestoreMapColors
.public TaisenRoutePositionCursor
.public _ZN31CMainAdventureScreenTaisenRoute15hasMarkedAccessEi
.public _ZN31CMainAdventureScreenTaisenRoute13positionLinksEv
.public TaisenRouteCreateNodeButtons
.public TaisenRoutePositionChoiceCursor
.public TaisenRouteCreateScrollButtons
.public _ZN31CMainAdventureScreenTaisenRoute9beginExitEv
.public _ZN31CMainAdventureScreenTaisenRoute14confirmRecruitEv
.public _ZN31CMainAdventureScreenTaisenRoute11beginScrollEiit
.public _ZN31CMainAdventureScreenTaisenRoute11launchMatchEv
.public _ZN11AudioPlayer10playEffectEi
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN14CSprButtonCtrl10findButtonEt
.public _ZN14CSprButtonCtrl11pressButtonEt
.public _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
.public _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
.public _ZN31CMainAdventureScreenTaisenRoute15selectPageEntryEv
.public _ZN9CRpgWorld15setScriptResultEii
.public abs
.public g2DAdventureLogic
.public g3DPlaneCtrl
.public gAudioPlayer
.public gRpgWorld
.public gSprButtonCtrl

	.text
	arm_func_start TaisenRouteHandleButtonFocus
TaisenRouteHandleButtonFocus: ; 0x0211D87C
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, r1
	mov r5, r0
	cmp r4, #0
	ldmlefd sp!, {r3, r4, r5, pc}
	ldr r0, _0211D93C ; =gSprButtonCtrl
	mov r1, r4, lsl #0x10
	ldr r0, [r0]
	mov r1, r1, lsr #0x10
	bl _ZN14CSprButtonCtrl10findButtonEt
	cmp r4, #6
	beq _0211D8B8
	cmp r4, #7
	beq _0211D8D4
	b _0211D8F0
_0211D8B8:
	ldr r0, _0211D940 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r5
	mov r1, #1
	mov r2, #0
	b _0211D8EC
_0211D8D4:
	ldr r0, _0211D940 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r5
	mov r1, #0
	mov r2, #1
_0211D8EC:
	bl TaisenRoutePositionChoiceCursor
_0211D8F0:
	cmp r4, #0xb
	ldmltfd sp!, {r3, r4, r5, pc}
	cmp r4, #0x2c
	ldmgtfd sp!, {r3, r4, r5, pc}
	ldrb r0, [r5, #0x40f]
	sub r1, r4, #0xb
	add r2, r5, #0x1000
	cmp r1, r0
	mvneq r0, #0
	str r1, [r2, #0x360]
	streq r0, [r2, #0x364]
	ldmeqfd sp!, {r3, r4, r5, pc}
	mvn r4, #0
	mov r0, r5
	str r4, [r2, #0x364]
	bl TaisenRouteSelectNode
	add r0, r5, #0x1000
	str r4, [r0, #0x360]
	ldmfd sp!, {r3, r4, r5, pc}
_0211D93C: .word gSprButtonCtrl
_0211D940: .word gAudioPlayer
	arm_func_end TaisenRouteHandleButtonFocus

	arm_func_start TaisenRouteHandleButtonPress
TaisenRouteHandleButtonPress: ; 0x0211D944
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r5, r1
	mov r6, r0
	mov r4, #1
	cmp r5, #0
	ldmlefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r7, _0211DC18 ; =gSprButtonCtrl
	mov r1, r5, lsl #0x10
	ldr r0, [r7]
	mov r1, r1, lsr #0x10
	bl _ZN14CSprButtonCtrl10findButtonEt
	cmp r5, #0xa
	addls pc, pc, r5, lsl #2
	b _0211DB0C
_0211D97C: ; jump table
	b _0211DB0C ; case 0
	b _0211D9A8 ; case 1
	b _0211D9CC ; case 2
	b _0211DB0C ; case 3
	b _0211DB0C ; case 4
	b _0211D9EC ; case 5
	b _0211DA44 ; case 6
	b _0211DAC0 ; case 7
	b _0211DAEC ; case 8
	b _0211DB0C ; case 9
	b _0211DAFC ; case 10
_0211D9A8:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, r4
	bl _ZN11AudioPlayer10playEffectEi
	ldr r1, [r6, #0x410]
	mov r0, r6
	mov r2, r4
	sub r1, r1, #1
_0211D9C4:
	bl TaisenRouteChangePage
	b _0211DB0C
_0211D9CC:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, r4
	bl _ZN11AudioPlayer10playEffectEi
	ldr r1, [r6, #0x410]
	mov r0, r6
	mov r2, r4
	add r1, r1, #1
	b _0211D9C4
_0211D9EC:
	ldr r0, [r6, #0x64]
	cmp r0, #4
	addls pc, pc, r0, lsl #2
	b _0211DB0C
_0211D9FC: ; jump table
	b _0211DA10 ; case 0
	b _0211DA38 ; case 1
	b _0211DA38 ; case 2
	b _0211DB0C ; case 3
	b _0211DA38 ; case 4
_0211DA10:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, [r7]
	mov r1, #5
	bl _ZN14CSprButtonCtrl11pressButtonEt
	mov r0, r6
	mov r1, r4
_0211DA30:
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	b _0211DB0C
_0211DA38:
	ldr r0, [r7]
	mov r1, #2
	b _0211DB04
_0211DA44:
	ldr r0, [r6, #0x64]
	cmp r0, #1
	beq _0211DA5C
	cmp r0, #2
	beq _0211DAA8
	b _0211DB0C
_0211DA5C:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, #6
	bl _ZN11AudioPlayer10playEffectEi
	ldr r4, _0211DC20 ; =g2DAdventureLogic
	ldr r0, [r4]
	bl FUN_ov0_020cd110
	cmp r0, #0
	bne _0211DA90
	ldr r0, _0211DC24 ; =0x020A9C40
	mov r1, #0xfc
	mov r2, #0
	bl _ZN9CRpgWorld15setScriptResultEii
	b _0211DA9C
_0211DA90:
	ldr r0, [r4]
	mov r1, #0
	bl FUN_ov0_020cd104
_0211DA9C:
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute9beginExitEv
	b _0211DB0C
_0211DAA8:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, #6
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute11launchMatchEv
	b _0211DB0C
_0211DAC0:
	ldr r0, [r6, #0x64]
	cmp r0, #1
	beq _0211DAD4
	cmp r0, #2
	bne _0211DB0C
_0211DAD4:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r6
	mov r1, #0
	b _0211DA30
_0211DAEC:
	ldr r0, [r7]
	add r0, r0, #0xf00
	strh r4, [r0, #0x38]
	b _0211DB0C
_0211DAFC:
	ldr r0, [r7]
	mov r1, #0x400
_0211DB04:
	add r0, r0, #0xf00
	strh r1, [r0, #0x38]
_0211DB0C:
	cmp r5, #0xb
	ldmltfd sp!, {r3, r4, r5, r6, r7, pc}
	cmp r5, #0x2c
	ldmgtfd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r6, #0x1000
	ldr r2, [r0, #0x360]
	mvn r1, #0
	cmp r2, r1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, [r0, #0x364]
	cmp r0, r1
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldrb r1, [r6, #0x40f]
	mov r0, #0x4a
	mla r0, r1, r0, r6
	ldrb r0, [r0, #0x452]
	cmp r0, #0
	moveq r0, #1
	movne r0, #0
	cmp r0, #0
	beq _0211DB70
_0211DB60:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	b _0211DC08
_0211DB70:
	ldrb r1, [r6, #0x40f]
	mov r0, #0x4a
	mla r0, r1, r0, r6
	ldrb r0, [r0, #0x452]
	cmp r0, #2
	moveq r0, #1
	movne r0, #0
	cmp r0, #0
	beq _0211DBA0
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute14confirmRecruitEv
	b _0211DC08
_0211DBA0:
	ldrb r1, [r6, #0x40f]
	mov r0, #0x4a
	mla r0, r1, r0, r6
	ldrb r0, [r0, #0x452]
	cmp r0, #3
	moveq r0, #1
	movne r0, #0
	cmp r0, #0
	beq _0211DBC8
	b _0211DB60
_0211DBC8:
	ldrb r1, [r6, #0x40f]
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute15hasMarkedAccessEi
	cmp r0, #0
	beq _0211DBF8
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, #6
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r6
	mov r1, #2
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	b _0211DC08
_0211DBF8:
	ldr r0, _0211DC1C ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211DC08:
	add r0, r6, #0x1000
	mvn r1, #0
	str r1, [r0, #0x360]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211DC18: .word gSprButtonCtrl
_0211DC1C: .word gAudioPlayer
_0211DC20: .word g2DAdventureLogic
_0211DC24: .word gRpgWorld
	arm_func_end TaisenRouteHandleButtonPress

	arm_func_start TaisenRouteHandleMapTouch
TaisenRouteHandleMapTouch: ; 0x0211DC28
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	ldr r2, _0211DD48 ; =gSprButtonCtrl
	mov r7, r0
	ldr r0, [r2]
	mov r4, r1
	add r1, sp, #0
	bl FUN_ov16_0210f48c
	cmp r4, #6
	beq _0211DC60
	cmp r4, #7
	moveq r0, #1
	streq r0, [r7, #0x1f8]
	streq r0, [r7, #0x2a0]
	b _0211DC6C
_0211DC60:
	mov r0, #0
	str r0, [r7, #0x1f8]
	str r0, [r7, #0x2a0]
_0211DC6C:
	add r0, r7, #0x1000
	ldr r0, [r0, #0x360]
	mvn r5, #0
	cmp r0, r5
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	add r0, r7, #0x52
	mov r8, #0x4a
	mov r6, #0
	add r4, r0, #0x400
	mov r9, r8
	b _0211DD28
_0211DC98:
	mla r1, r6, r9, r4
	mov r0, r7
	bl _ZN31CMainAdventureScreenTaisenRoute11isNodeValidEPK15TaisenRouteNode
	cmp r0, #0
	beq _0211DD24
	mla r1, r6, r8, r7
	ldrb r0, [r1, #0x453]
	ldr r2, [r7, #0x410]
	cmp r2, r0
	bne _0211DD24
	add r0, r1, #0x400
	ldrsh r1, [r0, #0x56]
	add r12, r7, r2, lsl #3
	ldr r3, [r12, #4]
	add lr, r1, #4
	ldrsh r2, [sp]
	sub lr, lr, r3
	cmp lr, r2
	bgt _0211DD24
	add r1, r1, #0x16
	sub r1, r1, r3
	cmp r1, r2
	blt _0211DD24
	ldrsh r0, [r0, #0x58]
	ldr r2, [r12, #8]
	ldrsh r1, [sp, #2]
	add r3, r0, #4
	sub r3, r3, r2
	cmp r3, r1
	bgt _0211DD24
	add r0, r0, #0x16
	sub r0, r0, r2
	cmp r0, r1
	movge r5, r6
	bge _0211DD30
_0211DD24:
	add r6, r6, #1
_0211DD28:
	cmp r6, #0x21
	blt _0211DC98
_0211DD30:
	cmn r5, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	mov r0, r7
	mov r1, r5
	bl TaisenRouteSelectNode
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211DD48: .word gSprButtonCtrl
	arm_func_end TaisenRouteHandleMapTouch

	arm_func_start TaisenRouteSelectNode
TaisenRouteSelectNode: ; 0x0211DD4C
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r2, r4, #0x1000
	ldr r3, [r2, #0x364]
	cmp r3, r1
	ldmeqfd sp!, {r4, pc}
	mov r3, #0
	strb r3, [r2, #0x368]
	str r1, [r2, #0x364]
	strb r1, [r4, #0x40f]
	bl _ZN31CMainAdventureScreenTaisenRoute13positionLinksEv
	mov r0, r4
	bl TaisenRoutePositionCursor
	ldr r0, _0211DD90 ; =gAudioPlayer
	ldr r1, _0211DD94 ; =0x000040D3
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r4, pc}
_0211DD90: .word gAudioPlayer
_0211DD94: .word 0x000040D3
	arm_func_end TaisenRouteSelectNode

	arm_func_start TaisenRouteChangePage
TaisenRouteChangePage: ; 0x0211DD98
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	ldr r4, [r7, #0x410]
	mov r6, r1
	mov r5, r2
	cmp r6, r4
	beq _0211DE04
	cmp r6, #0
	blt _0211DE04
	cmp r6, #9
	bge _0211DE04
	ldr r1, _0211DF1C ; =0x55555556
	mov r3, #3
	smull r0, r12, r1, r6
	smull r0, r2, r1, r4
	add r12, r12, r6, lsr #31
	smull r0, r1, r3, r12
	add r2, r2, r4, lsr #31
	smull r1, r2, r3, r2
	sub r12, r6, r0
	sub r2, r4, r1
	sub r0, r12, r2
	bl abs
	cmp r0, #1
	ldrleb r0, [r7, #0x418]
	cmple r0, #0
	beq _0211DE0C
_0211DE04:
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211DE0C:
	cmp r6, #0
	cmpne r6, #1
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r7, #0x1000
	ldr r0, [r0, #0x374]
	cmp r0, #5
	movlo r0, #0
	ldmlofd sp!, {r3, r4, r5, r6, r7, pc}
	cmp r5, #0
	beq _0211DEB0
	ldrb r1, [r7, #0x40f]
	mov r0, #0x4a
	mla r0, r1, r0, r7
	ldrb r0, [r0, #0x453]
	cmp r4, r0
	bne _0211DEB0
	mov r2, #0x4a
	mov r0, #0
	mov r3, r2
	mov r5, #0xa
_0211DE60:
	mla r12, r0, r5, r7
	add r12, r12, #0xd00
	ldrsh lr, [r12, #0xdc]
	ldrsh r12, [r12, #0xde]
	cmp r1, lr
	bne _0211DE8C
	smlabb r12, r12, r3, r7
	ldrb r12, [r12, #0x453]
	cmp r6, r12
	bne _0211DEA4
	b _0211DEB0
_0211DE8C:
	cmp r1, r12
	bne _0211DEA4
	smlabb r12, lr, r2, r7
	ldrb r12, [r12, #0x453]
	cmp r6, r12
	beq _0211DEB0
_0211DEA4:
	add r0, r0, #1
	cmp r0, #0x84
	blt _0211DE60
_0211DEB0:
	mov r0, r7
	mov r1, r4
	bl TaisenRouteCheckNeighborPages
	cmp r0, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, r7
	mov r1, r6
	bl TaisenRouteCreatePageBuffer
	ldr r0, [r7, #0x410]
	sub r0, r0, r6
	bl abs
	cmp r0, #1
	add r0, r7, r6, lsl #3
	ldmib r0, {r1, r2}
	mov r0, r7
	bne _0211DEFC
	mov r3, #0x12
	b _0211DF00
_0211DEFC:
	mov r3, #0x10
_0211DF00:
	bl _ZN31CMainAdventureScreenTaisenRoute11beginScrollEiit
	mov r0, r7
	mov r1, r6
	str r6, [r7, #0x414]
	bl TaisenRouteCreateNodeButtons
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211DF1C: .word 0x55555556
	arm_func_end TaisenRouteChangePage

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute12finishScrollEv
_ZN31CMainAdventureScreenTaisenRoute12finishScrollEv: ; 0x0211DF20
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r4, r0
	ldrb r1, [r4, #0x50]
	mov r7, #0
	add r2, r4, #0x1000
	strb r7, [r4, #0x418]
	str r7, [r2, #0x374]
	strb r7, [r4, #0x41c]
	bl TaisenRouteDestroyPageBuffer
	mov r6, #1
	ldr r0, [r4, #0x414]
	ldr r5, _0211E000 ; =g3DPlaneCtrl
	str r0, [r4, #0x410]
	str r7, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0x1b8]
	mov r2, r6
	mov r3, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r7, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0x1bc]
	mov r2, r6
	mov r3, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r7, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0x1c0]
	mov r2, r6
	mov r3, #3
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r7, [sp]
	ldr r0, [r5]
	mov r2, r6
	ldr r1, [r4, #0x1c4]
	mov r3, #2
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrb r1, [r4, #0x50]
	mov r0, r4
	eor r1, r1, #1
	strb r1, [r4, #0x50]
	bl TaisenRouteRestoreMapColors
	ldr r2, [r4, #0x410]
	ldrb r1, [r4, #0x40f]
	mov r0, #0x4a
	mla r0, r1, r0, r4
	ldrb r0, [r0, #0x453]
	cmp r2, r0
	beq _0211DFEC
	mov r0, r4
	bl _ZN31CMainAdventureScreenTaisenRoute15selectPageEntryEv
_0211DFEC:
	mov r0, r4
	bl TaisenRouteCreateScrollButtons
	mov r0, r4
	bl TaisenRoutePositionCursor
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E000: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute12finishScrollEv
