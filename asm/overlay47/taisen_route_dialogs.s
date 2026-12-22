	.include "/macros/function.inc"
.public FUN_ov16_020ee4b4
.public _ZN10C3DSprFile10loadToVramEihi
.public _ZN10C3DSprFile11createTex16Ehh
.public _ZN11AudioPlayer10playStreamEiPKc
.public _ZN11AudioPlayer12FUN_0202c4a0El
.public _ZN11CLogicThink7addItemEii
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN12C3DPlaneCtrl6setTexEiih
.public _ZN12C3DPlaneCtrl7setFlagEiitb
.public _ZN12C3DPlaneCtrl8setDepthEiij
.public _ZN12C3DPlaneCtrl8setTexSTEiiss
.public _ZN12C3DPlaneCtrl8setTexWHEiiss
.public _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
.public _ZN14CSprButtonCtrl11removeGroupEt
.public _ZN14CSprButtonCtrl14addPlaneButtonEttii
.public _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
.public _ZN31CMainAdventureScreenTaisenRoute11createPlaneEP21TaisenRoutePlaneGroupPiji
.public _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
.public _ZN31CMainAdventureScreenTaisenRoute20canClaimFirstRecruitEv
.public _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
.public _ZN31CMainAdventureScreenTaisenRoute21canClaimSecondRecruitEv
.public _ZN7SButton9setBoundsEiiii
.public _ZN8Graphics19DrawTextTexWithRubyEPciiiiiiiN12CFontManager9AlignmentE
.public g3DPlaneCtrl
.public gAudioPlayer
.public gLogicThink
.public gSprButtonCtrl
.public gTaisenRouteRecruitMessage
.public gTaisenRouteRecruitSound
.public sprintf
.public strcpy

	.text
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
	bl _ZN31CMainAdventureScreenTaisenRoute20positionChoiceCursorEii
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
