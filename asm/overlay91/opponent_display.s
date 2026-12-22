
	.include "/macros/function.inc"
	.include "/include/overlay91.inc"

.public VsComOpponentMenuSetPhase
.public _ZN18CVsComOpponentMenu19buildRouteOpponentsEv
.public VsComOpponentMenuRequestAssets
.public VsComOpponentMenuUpdateIdle
.public VsComOpponentMenuReleaseAssets
.public VsComOpponentMenuLoadMenuSprites
.public VsComOpponentMenuLoadTeamSprites
.public VsComOpponentMenuPrepareTeam
.public VsComOpponentMenuCheckSpriteLoads
.public VsComOpponentMenuUploadSprites
.public VsComOpponentMenuDestroyGraphics
.public VsComOpponentMenuUpdateTouch
.public VsComOpponentMenuUpdateKeys
.public VsComOpponentMenuClearBackground
.public VsComOpponentMenuCreateConfirmButton
.public VsComOpponentMenuRefreshConfirmButton
.public VsComOpponentMenuCreateBackButton
.public VsComOpponentMenuRefreshBackButton
.public VsComOpponentMenuResetButtons
.public VsComOpponentMenuCreateBackdrop
.public VsComOpponentMenuCreateGrid
.public VsComOpponentMenuCreateTeamPlanes
.public VsComOpponentMenuRefreshSelectedTeam
.public _ZN18CVsComOpponentMenu15getOpponentTeamEi
.public _ZN18CVsComOpponentMenu16getOpponentLevelEi

	.text
	arm_func_start FUN_ov91_0211b8ac
FUN_ov91_0211b8ac: ; 0x0211B8AC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x10
	mov r8, r0
	mov r7, #0
	mov r6, #0x20
	mov r5, #0xa
	mov r4, #2
	ldr r9, _0211B928 ; =gSprButtonCtrl
	b _0211B918
_0211B8D0:
	mov r0, r8
	mov r1, r7
	bl FUN_ov91_0211bb20
	mov r10, r0
	mov r0, r8
	mov r1, r7
	bl FUN_ov91_0211bb50
	stmia sp, {r0, r6}
	str r6, [sp, #8]
	str r5, [sp, #0xc]
	add r2, r7, #5
	mov r2, r2, lsl #0x10
	ldr r0, [r9]
	mov r3, r10
	mov r1, r4
	mov r2, r2, lsr #0x10
	bl _ZN14CSprButtonCtrl13addRectButtonEttiisst
	add r7, r7, #1
_0211B918:
	cmp r7, #0xa
	blt _0211B8D0
	add sp, sp, #0x10
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211B928: .word gSprButtonCtrl
	arm_func_end FUN_ov91_0211b8ac

	arm_func_start FUN_ov91_0211b92c
FUN_ov91_0211b92c: ; 0x0211B92C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #8
	mov r4, r0
	add r0, r4, #0x5000
	ldr r0, [r0, #0x624]
	mov r6, #1
	cmp r0, #0
	bne _0211B968
	ldr r0, _0211BB18 ; =g3DPlaneCtrl
	mov r2, r6
	ldr r0, [r0]
	mov r1, #2
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r4, #0x5000
	str r0, [r1, #0x624]
_0211B968:
	add r0, r4, #0x5000
	ldr r5, [r0, #0x624]
	ldr r2, [r0, #0x1f4]
	ldr r7, _0211BB18 ; =g3DPlaneCtrl
	mov r1, r5
	ldr r0, [r7]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	ldr r0, [r7]
	mov r1, r5
	mov r2, #0xc8
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	mov r4, #0
	str r4, [sp]
	ldr r0, [r7]
	mov r1, r5
	mov r2, r6
	mov r3, r4
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r8, #0x18
	str r8, [sp]
	ldr r0, [r7]
	mov r1, r5
	mov r2, r6
	mov r3, r4
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r4, [sp]
	ldr r0, [r7]
	mov r1, r5
	add r2, r6, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r8, [sp]
	ldr r0, [r7]
	add r2, r6, #1
	mov r1, r5
	mov r3, #0xf0
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r7, #1
	mov r1, #3
	str r7, [sp]
	mov r0, #0xa
	str r0, [sp, #4]
	ldr r0, _0211BB1C ; =gSprButtonCtrl
	mov r2, r1
	ldr r0, [r0]
	mov r3, r5
	bl FUN_ov16_0210fc74
	movs r6, r0
	beq _0211BA80
	mov r1, r4
	mov r2, r7
	mov r3, r4
	add r0, r6, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r4
	mov r2, r4
	mov r3, r4
	add r0, r6, #0x3a
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r1, r4
	mov r2, r7
	add r0, r6, #0x3e
	mov r3, r4
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r6, #0x3e
	mov r2, r7
	mov r1, r4
	mov r3, r4
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211BA80:
	mov r4, #2
	str r4, [sp]
	mov r1, #0xa
	ldr r0, _0211BB1C ; =gSprButtonCtrl
	str r1, [sp, #4]
	mov r8, #3
	ldr r0, [r0]
	mov r1, r8
	mov r3, r5
	mov r2, #4
	bl FUN_ov16_0210fc74
	movs r7, r0
	addeq sp, sp, #8
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	mov r6, #0
	mov r5, #1
	mov r1, r6
	mov r2, r5
	mov r3, r6
	add r0, r7, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r6
	mov r2, r4
	mov r3, r6
	add r0, r7, #0x3a
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r1, r6
	mov r2, r5
	mov r3, r6
	add r0, r7, #0x3e
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r7, #0x3e
	mov r2, r8
	mov r1, r6
	mov r3, r6
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	add sp, sp, #8
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0211BB18: .word g3DPlaneCtrl
_0211BB1C: .word gSprButtonCtrl
	arm_func_end FUN_ov91_0211b92c

	arm_func_start FUN_ov91_0211bb20
FUN_ov91_0211bb20: ; 0x0211BB20
	ldr r3, _0211BB4C ; =0x66666667
	mov r0, r1, lsr #0x1f
	smull r2, r12, r3, r1
	add r12, r0, r12, asr #1
	mov r3, #5
	smull r0, r2, r3, r12
	sub r12, r1, r0
	mov r0, #0x28
	mul r0, r12, r0
	add r0, r0, #0x20
	bx lr
_0211BB4C: .word 0x66666667
	arm_func_end FUN_ov91_0211bb20

	arm_func_start FUN_ov91_0211bb50
FUN_ov91_0211bb50: ; 0x0211BB50
	ldr r2, _0211BB70 ; =0x66666667
	mov r0, r1, lsr #0x1f
	smull r1, r3, r2, r1
	add r3, r0, r3, asr #1
	mov r0, #0x28
	mul r0, r3, r0
	add r0, r0, #0x10
	bx lr
_0211BB70: .word 0x66666667
	arm_func_end FUN_ov91_0211bb50

	arm_func_start FUN_ov91_0211bb74
FUN_ov91_0211bb74: ; 0x0211BB74
	mov r1, #0
	str r1, [r0, #0x14]
	str r1, [r0, #0x18]
	str r1, [r0, #0x1c]
	str r1, [r0, #0x20]
	str r1, [r0, #0x24]
	str r1, [r0, #0x28]
	str r1, [r0, #0x30]
	str r1, [r0, #0x34]
	str r1, [r0, #0x2c]
	str r1, [r0, #0x38]
	bx lr
	arm_func_end FUN_ov91_0211bb74

	arm_func_start FUN_ov91_0211bba4
FUN_ov91_0211bba4: ; 0x0211BBA4
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r4, r0
	add r0, r4, #0x5000
	ldr r0, [r0, #0x62c]
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
	ldr r5, _0211BC5C ; =g3DPlaneCtrl
	mov r8, #1
	ldr r0, [r5]
	mov r1, r8
	mov r2, r8
	bl _ZN12C3DPlaneCtrl6createEib
	mov r7, r0
	add r0, r4, #0x5000
	ldr r2, [r0, #0x200]
	str r7, [r0, #0x62c]
	ldr r0, [r5]
	mov r1, r7
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	mov r6, #0
	ldr r0, [r5]
	mov r1, r7
	mov r2, r6
	mov r3, r6
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	ldr r0, [r5]
	mov r1, r7
	mov r2, #0xfa
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	ldr r0, [r5]
	mov r1, r7
	mov r3, r8
	mov r2, #2
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	add r0, r4, #0x5000
	ldrb r0, [r0, #0x634]
	cmp r0, #0
	mov r0, r4
	beq _0211BC50
	mov r1, #5
	bl FUN_ov91_0211bc60
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0211BC50:
	mov r1, r6
	bl FUN_ov91_0211bc60
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0211BC5C: .word g3DPlaneCtrl
	arm_func_end FUN_ov91_0211bba4

	arm_func_start FUN_ov91_0211bc60
FUN_ov91_0211bc60: ; 0x0211BC60
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	mov r6, r1
	add r2, r7, #0x5000
	str r6, [r7, #0x14]
	ldr r5, [r2, #0x62c]
	mov r4, #1
	bl FUN_ov91_0211bb20
	str r0, [r7, #0x1c]
	mov r0, r7
	mov r1, r6
	bl FUN_ov91_0211bb50
	mov r1, r0, lsl #0x10
	str r0, [r7, #0x20]
	mov r0, r1, asr #0x10
	str r0, [sp]
	ldr r1, [r7, #0x1c]
	ldr r0, _0211BCC4 ; =g3DPlaneCtrl
	mov r3, r1, lsl #0x10
	ldr r0, [r0]
	mov r1, r5
	mov r2, r4
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211BCC4: .word g3DPlaneCtrl
	arm_func_end FUN_ov91_0211bc60

	arm_func_start VsComOpponentMenuMoveCursor
VsComOpponentMenuMoveCursor: ; 0x0211BCC8
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r0
	ldr r7, [r6, #0x14]
	mov r5, r1
	mov r12, #1
	mov r3, #0
	mov r1, r7
	mov r4, r2
	str r12, [r6, #0x18]
	str r3, [r6, #0x2c]
	bl FUN_ov91_0211bb20
	str r0, [r6, #0x1c]
	mov r0, r6
	mov r1, r7
	bl FUN_ov91_0211bb50
	str r0, [r6, #0x20]
	mov r0, r6
	mov r1, r5
	bl FUN_ov91_0211bb20
	str r0, [r6, #0x24]
	mov r0, r6
	mov r1, r5
	bl FUN_ov91_0211bb50
	ldr r2, [r6, #0x24]
	ldr r1, [r6, #0x1c]
	str r0, [r6, #0x28]
	sub r0, r2, r1
	mov r1, r4
	bl _s32_div_f
	str r0, [r6, #0x30]
	ldr r2, [r6, #0x28]
	ldr r0, [r6, #0x20]
	mov r1, r4
	sub r0, r2, r0
	bl _s32_div_f
	str r0, [r6, #0x34]
	ldr r2, [r6, #0x24]
	ldr r0, [r6, #0x1c]
	cmp r0, r2
	ble _0211BD7C
	mov r1, r4
	sub r0, r0, r2
	bl _s32_div_f
	rsb r0, r0, #0
	str r0, [r6, #0x30]
_0211BD7C:
	ldr r2, [r6, #0x28]
	ldr r0, [r6, #0x20]
	cmp r0, r2
	ble _0211BDA0
	mov r1, r4
	sub r0, r0, r2
	bl _s32_div_f
	rsb r0, r0, #0
	str r0, [r6, #0x34]
_0211BDA0:
	ldr r0, _0211BDEC ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r6
	mov r1, r5
	str r5, [r6, #0x14]
	bl _ZN18CVsComOpponentMenu15getOpponentTeamEi
	strh r0, [r6, #0xc]
	ldr r1, [r6, #0x14]
	mov r0, r6
	bl _ZN18CVsComOpponentMenu16getOpponentLevelEi
	strh r0, [r6, #0xe]
	mov r0, r6
	bl VsComOpponentMenuRefreshSelectedTeam
	mov r0, r6
	bl VsComOpponentMenuRefreshConfirmButton
	mov r0, r6
	bl VsComOpponentMenuRefreshBackButton
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211BDEC: .word gAudioPlayer
	arm_func_end VsComOpponentMenuMoveCursor

	arm_func_start FUN_ov91_0211bdf0
FUN_ov91_0211bdf0: ; 0x0211BDF0
	stmfd sp!, {r3, r4, lr}
	sub sp, sp, #4
	ldr r1, [r0, #0x2c]
	ldr lr, [r0, #0x30]
	add r2, r1, #1
	ldr r3, [r0, #0x1c]
	ldr r12, [r0, #0x20]
	ldr r4, [r0, #0x34]
	add r1, r0, #0x5000
	mla r3, lr, r2, r3
	cmp lr, #0
	mla r12, r4, r2, r12
	str r2, [r0, #0x2c]
	ldr r1, [r1, #0x62c]
	mov r2, #1
	ldr lr, [r0, #0x24]
	bge _0211BE40
	cmp r3, lr
	movlt r3, lr
	b _0211BE48
_0211BE40:
	cmp r3, lr
	movgt r3, lr
_0211BE48:
	cmp r4, #0
	ldr lr, [r0, #0x28]
	bge _0211BE60
	cmp r12, lr
	movlt r12, lr
	b _0211BE68
_0211BE60:
	cmp r12, lr
	movgt r12, lr
_0211BE68:
	ldr lr, [r0, #0x24]
	cmp r3, lr
	ldreq lr, [r0, #0x28]
	mov r3, r3, lsl #0x10
	cmpeq r12, lr
	moveq lr, #0
	streq lr, [r0, #0x18]
	streq lr, [r0, #0x2c]
	mov r0, r12, lsl #0x10
	mov r12, r0, asr #0x10
	ldr r0, _0211BEAC ; =g3DPlaneCtrl
	str r12, [sp]
	ldr r0, [r0]
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add sp, sp, #4
	ldmfd sp!, {r3, r4, pc}
_0211BEAC: .word g3DPlaneCtrl
	arm_func_end FUN_ov91_0211bdf0

	arm_func_start FUN_ov91_0211beb0
FUN_ov91_0211beb0: ; 0x0211BEB0
	mov r1, #0
	str r1, [r0, #0x3c]
	str r1, [r0, #0x40]
	str r1, [r0, #0x50]
	str r1, [r0, #0x48]
	str r1, [r0, #0x4c]
	str r1, [r0, #0x44]
	str r1, [r0, #0x58]
	bx lr
	arm_func_end FUN_ov91_0211beb0

	arm_func_start FUN_ov91_0211bed4
FUN_ov91_0211bed4: ; 0x0211BED4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r8, r0
	add r0, r8, #0x5000
	ldr r4, [r0, #0x628]
	ldr r6, [r8, #0x3c]
	cmp r4, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r9, _0211C018 ; =g3DPlaneCtrl
	mov r7, #0
	ldr r0, [r9]
	mov r1, r4
	mov r2, r7
	mov r3, r7
	bl _ZN12C3DPlaneCtrl6setPosEiss
	ldr r0, [r9]
	mov r1, r4
	mov r2, #2
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	mov r11, #1
	b _0211C00C
_0211BF24:
	add r0, r8, r6
	ldrb r5, [r0, #0x478]
	cmp r5, #0
	beq _0211BF8C
	mov r0, r8
	mov r1, r7
	bl FUN_ov91_0211bb20
	mov r10, r0
	mov r0, r8
	mov r1, r7
	bl FUN_ov91_0211bb50
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r1, r10, lsl #0x10
	str r0, [sp]
	mov r3, r1, asr #0x10
	ldr r0, [r9]
	mov r1, r4
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r11, [sp]
	ldr r0, [r9]
	mov r2, r5
	mov r1, r4
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
_0211BF8C:
	add r0, r8, r6
	ldrb r5, [r0, #0x4f8]
	cmp r5, #0
	beq _0211BFF8
	mov r0, r8
	add r1, r7, #5
	bl FUN_ov91_0211bb20
	mov r10, r0
	mov r0, r8
	add r1, r7, #5
	bl FUN_ov91_0211bb50
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r1, r10, lsl #0x10
	str r0, [sp]
	mov r3, r1, asr #0x10
	ldr r0, [r9]
	mov r1, r4
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	ldr r0, [r9]
	mov r2, r5
	mov r1, r4
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
_0211BFF8:
	ldr r0, [r8, #0x54]
	add r6, r6, #1
	cmp r6, r0
	movge r6, #0
	add r7, r7, #1
_0211C00C:
	cmp r7, #5
	blt _0211BF24
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211C018: .word g3DPlaneCtrl
	arm_func_end FUN_ov91_0211bed4

	arm_func_start VsComOpponentMenuScrollGrid
VsComOpponentMenuScrollGrid: ; 0x0211C01C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	add r0, r10, #0x5000
	ldr r5, [r0, #0x628]
	ldr r2, [r10, #0x3c]
	mov r9, r1
	add r4, r2, r9
	cmp r5, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r10, #0x54]
	cmp r4, #0
	sublt r4, r0, #1
	blt _0211C058
	cmp r4, r0
	movge r4, #0
_0211C058:
	mov r6, #0
	mov r0, #1
	str r0, [r10, #0x40]
	str r6, [r10, #0x44]
	cmp r9, #0
	bge _0211C100
	mov r0, r10
	mov r1, r6
	bl FUN_ov91_0211bb20
	sub r7, r0, #0x28
	mov r0, r10
	mov r1, r6
	bl FUN_ov91_0211bb50
	add r1, r10, r4
	ldrb r6, [r1, #0x478]
	cmp r6, #0
	beq _0211C0E0
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r3, r7, lsl #0x10
	ldr r8, _0211C25C ; =g3DPlaneCtrl
	str r0, [sp]
	ldr r0, [r8]
	mov r1, r5
	mov r2, r6
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	ldr r0, [r8]
	mov r1, r5
	mov r2, r6
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
_0211C0E0:
	mov r0, r10
	mov r1, #5
	bl FUN_ov91_0211bb50
	add r1, r10, r4
	ldrb r6, [r1, #0x4f8]
	cmp r6, #0
	beq _0211C1E4
	b _0211C1A0
_0211C100:
	ldr r1, [r10, #0x54]
	add r0, r2, #5
	bl _s32_div_f
	mov r6, #4
	mov r8, r1
	mov r0, r10
	mov r1, r6
	bl FUN_ov91_0211bb20
	add r7, r0, #0x28
	mov r0, r10
	mov r1, r6
	bl FUN_ov91_0211bb50
	add r1, r10, r8
	ldrb r6, [r1, #0x478]
	cmp r6, #0
	beq _0211C184
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r3, r7, lsl #0x10
	ldr r11, _0211C25C ; =g3DPlaneCtrl
	str r0, [sp]
	ldr r0, [r11]
	mov r1, r5
	mov r2, r6
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	ldr r0, [r11]
	mov r1, r5
	mov r2, r6
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
_0211C184:
	mov r0, r10
	mov r1, #5
	bl FUN_ov91_0211bb50
	add r1, r10, r8
	ldrb r6, [r1, #0x4f8]
	cmp r6, #0
	beq _0211C1E4
_0211C1A0:
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r3, r7, lsl #0x10
	ldr r8, _0211C25C ; =g3DPlaneCtrl
	str r0, [sp]
	ldr r0, [r8]
	mov r1, r5
	mov r2, r6
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	ldr r0, [r8]
	mov r1, r5
	mov r2, r6
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
_0211C1E4:
	rsb r1, r9, #0
	mov r0, #0x28
	mul r5, r1, r0
	ldr r2, _0211C260 ; =0x66666667
	mov r3, #0
	mov r0, r5, lsr #0x1f
	smull r1, r6, r2, r5
	add r6, r0, r6, asr #1
	ldr r0, _0211C264 ; =gAudioPlayer
	mov r1, #8
	str r6, [r10, #0x50]
	str r3, [r10, #0x48]
	str r5, [r10, #0x4c]
	bl _ZN11AudioPlayer10playEffectEi
	ldr r1, [r10, #0x14]
	mov r0, r10
	str r4, [r10, #0x3c]
	bl _ZN18CVsComOpponentMenu15getOpponentTeamEi
	strh r0, [r10, #0xc]
	ldr r1, [r10, #0x14]
	mov r0, r10
	bl _ZN18CVsComOpponentMenu16getOpponentLevelEi
	strh r0, [r10, #0xe]
	mov r0, r10
	bl VsComOpponentMenuRefreshSelectedTeam
	mov r0, r10
	bl VsComOpponentMenuRefreshConfirmButton
	mov r0, r10
	bl VsComOpponentMenuRefreshBackButton
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211C25C: .word g3DPlaneCtrl
_0211C260: .word 0x66666667
_0211C264: .word gAudioPlayer
	arm_func_end VsComOpponentMenuScrollGrid

	arm_func_start FUN_ov91_0211c268
FUN_ov91_0211c268: ; 0x0211C268
	stmfd sp!, {r3, lr}
	ldr r1, [r0, #0x44]
	ldr r3, [r0, #0x50]
	add r2, r1, #1
	ldr r12, [r0, #0x48]
	add r1, r0, #0x5000
	mla r12, r3, r2, r12
	str r2, [r0, #0x44]
	cmp r3, #0
	ldr r1, [r1, #0x628]
	ldr r2, [r0, #0x4c]
	bge _0211C2A4
	cmp r12, r2
	movlt r12, r2
	b _0211C2AC
_0211C2A4:
	cmp r12, r2
	movgt r12, r2
_0211C2AC:
	ldr r2, [r0, #0x4c]
	cmp r12, r2
	bne _0211C2CC
	mov r1, #0
	str r1, [r0, #0x40]
	str r1, [r0, #0x44]
	bl FUN_ov91_0211bed4
	ldmfd sp!, {r3, pc}
_0211C2CC:
	ldr r0, _0211C2E8 ; =g3DPlaneCtrl
	mov r2, r12, lsl #0x10
	ldr r0, [r0]
	mov r2, r2, asr #0x10
	mov r3, #0
	bl _ZN12C3DPlaneCtrl6setPosEiss
	ldmfd sp!, {r3, pc}
_0211C2E8: .word g3DPlaneCtrl
	arm_func_end FUN_ov91_0211c268

	arm_func_start FUN_ov91_0211c2ec
FUN_ov91_0211c2ec: ; 0x0211C2EC
	ldr r0, _0211C2FC ; =gBgMenuManager
	ldr r12, _0211C300 ; = _ZN14CBgMenuManager14updateGraphicsE12EngineSelect
	mov r1, #0
	bx r12
_0211C2FC: .word gBgMenuManager
_0211C300: .word _ZN14CBgMenuManager14updateGraphicsE12EngineSelect
	arm_func_end FUN_ov91_0211c2ec

	arm_func_start VsComOpponentMenuReadButtonInput
VsComOpponentMenuReadButtonInput: ; 0x0211C304
	stmfd sp!, {r3, r4, lr}
	sub sp, sp, #4
	ldrh r0, [r0, #0x70]
	ldr r4, _0211C34C ; =gSprButtonCtrl
	add r2, sp, #0
	and r0, r1, r0
	mov r1, r0, lsl #0x10
	ldr r0, [r4]
	mov r1, r1, lsr #0x10
	bl FUN_ov16_0210ec34
	cmp r0, #0
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, pc}
	ldr r0, [r4]
	ldr r1, [sp]
	bl FUN_ov16_0210ef88
	add sp, sp, #4
	ldmfd sp!, {r3, r4, pc}
_0211C34C: .word gSprButtonCtrl
	arm_func_end VsComOpponentMenuReadButtonInput

	arm_func_start FUN_ov91_0211c350
FUN_ov91_0211c350: ; 0x0211C350
	stmfd sp!, {r4, r5, r6, lr}
	bl G2_GetBG1CharPtr
	mov r4, #0x20
	mov r6, #0
	mov r1, r0
	mov r0, r6
	mov r2, r4
	bl MIi_CpuClearFast
	bl G2_GetBG2CharPtr
	mov r1, r0
	mov r0, r6
	mov r2, r4
	bl MIi_CpuClearFast
	bl G2_GetBG3CharPtr
	mov r1, r0
	mov r0, r6
	mov r2, r4
	bl MIi_CpuClearFast
	bl G2_GetBG1CharPtr
	mov r1, r4
	bl DC_FlushRange
	bl G2_GetBG2CharPtr
	mov r1, r4
	bl DC_FlushRange
	bl G2_GetBG3CharPtr
	mov r1, r4
	bl DC_FlushRange
	mov r0, r6
	ldr r5, _0211C414 ; =0x020A6C40
	mov r4, #0x800
	mov r1, r5
	mov r2, r4
	bl MIi_CpuClearFast
	mov r0, r5
	mov r1, r4
	bl DC_FlushRange
	mov r0, r5
	mov r1, r6
	mov r2, r4
	bl GX_LoadBG1Scr
	mov r0, r5
	mov r1, r6
	mov r2, r4
	bl GX_LoadBG2Scr
	mov r0, r5
	mov r1, r6
	mov r2, r4
	bl GX_LoadBG3Scr
	ldmfd sp!, {r4, r5, r6, pc}
_0211C414: .word gMainScreen0
	arm_func_end FUN_ov91_0211c350

	arm_func_start FUN_ov91_0211c418
FUN_ov91_0211c418: ; 0x0211C418
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r0
	mov r4, #0
	mov r1, #3
	str r4, [r5, #8]
	strb r4, [r5, #0x13]
	strb r4, [r5, #0x12]
	strb r4, [r5, #0x11]
	str r4, [r5, #0x74]
	strb r4, [r5, #0x10]
	strh r1, [r5, #0x70]
	bl FUN_ov91_0211bb74
	mov r0, r5
	bl FUN_ov91_0211beb0
	add r0, r5, #0x178
	mov r1, r4
	add r0, r0, #0x5000
	mov r2, #0x78
	bl MI_CpuFill8
	mov r6, #0x200
	mov r1, r4
	mov r2, r6
	add r0, r5, #0x78
	bl MI_CpuFill8
	mov r2, r6
	add r0, r5, #0x278
	mov r1, r4
	bl MI_CpuFill8
	add r0, r5, #0x1f0
	add r0, r0, #0x5000
	mov r1, r4
	mov r2, #0x28
	bl MI_CpuFill8
	add r0, r5, #0x218
	add r0, r0, #0x5400
	mov r1, r4
	mov r2, #0x1c
	bl MI_CpuFill8
	add r0, r5, #0x218
	add r0, r0, #0x5000
	mov r1, r4
	mov r2, #0x400
	bl MI_CpuFill8
	add r0, r5, #0x78
	add r0, r0, #0x400
	mov r1, r4
	mov r2, #0x100
	bl MI_CpuFill8
	ldr r0, _0211C56C ; =gSprButtonCtrl
	ldr r0, [r0]
	bl _ZN14CSprButtonCtrl5resetEv
	ldr r0, _0211C570 ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl5resetEv
	ldr r0, _0211C574 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7acquireEv
	str r4, [r5, #0x5c]
	str r4, [r5, #0x68]
	strb r4, [r5, #0x6c]
	strb r4, [r5, #0x6d]
	mov r0, #1
	str r0, [r5, #0x60]
	sub r0, r0, #2
	str r0, [r5, #0x64]
	ldr r0, _0211C578 ; =gLogicThink
	bl _ZN11CLogicThink15getMatchFieldIdEv
	strh r0, [r5, #0xc]
	ldr r0, _0211C57C ; =gBgMenuManager
	mov r1, r4
	bl _ZN14CBgMenuManager4initE12EngineSelect
	ldr r0, _0211C580 ; =0x020A1640
	strh r4, [r5, #0xc]
	ldrh r0, [r0, #0x10]
	mov r2, #0
	cmp r0, #0
	strneh r0, [r5, #0xc]
	ldrneh r1, [r5, #0xc]
	addne r0, r5, #0x5600
	strneh r1, [r0, #0x36]
	add r1, r5, #0x5000
	mov r0, r5
	strb r2, [r1, #0x634]
	bl VsComOpponentMenuRequestAssets
	ldmfd sp!, {r4, r5, r6, pc}
_0211C56C: .word gSprButtonCtrl
_0211C570: .word gSprAnimCtrl
_0211C574: .word g3DPlaneCtrl
_0211C578: .word gLogicThink
_0211C57C: .word gBgMenuManager
_0211C580: .word gRouteTeamState
	arm_func_end FUN_ov91_0211c418

	arm_func_start FUN_ov91_0211c584
FUN_ov91_0211c584: ; 0x0211C584
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, r0
	ldr r1, [r4, #8]
	cmp r1, #7
	addls pc, pc, r1, lsl #2
	b _0211C6A0
_0211C59C: ; jump table
	b _0211C6A0 ; case 0
	b _0211C5BC ; case 1
	b _0211C6A0 ; case 2
	b _0211C608 ; case 3
	b _0211C684 ; case 4
	b _0211C6A0 ; case 5
	b _0211C69C ; case 6
	b _0211C69C ; case 7
_0211C5BC:
	add r0, r4, #0x178
	add r0, r0, #0x5000
	mov r1, #0xa
	bl _ZN7Archive11TryFinalizeEP9SFileDatai
	cmp r0, #0
	beq _0211C6A0
	mov r0, r4
	bl VsComOpponentMenuUpdateIdle
	mov r0, r4
	bl VsComOpponentMenuReleaseAssets
	mov r0, r4
	bl _ZN18CVsComOpponentMenu19buildRouteOpponentsEv
	mov r0, r4
	bl VsComOpponentMenuLoadMenuSprites
	mov r0, r4
	bl VsComOpponentMenuLoadTeamSprites
	mov r0, r4
	mov r1, #2
	b _0211C67C
_0211C608:
	bl VsComOpponentMenuCheckSpriteLoads
	cmp r0, #0
	beq _0211C6A0
	mov r0, r4
	bl VsComOpponentMenuUploadSprites
	mov r0, r4
	bl FUN_ov91_0211b8ac
	mov r0, r4
	bl FUN_ov91_0211b92c
	mov r0, r4
	bl VsComOpponentMenuCreateBackdrop
	mov r0, r4
	bl VsComOpponentMenuCreateConfirmButton
	mov r0, r4
	bl VsComOpponentMenuCreateBackButton
	mov r0, r4
	bl VsComOpponentMenuResetButtons
	mov r0, r4
	bl VsComOpponentMenuCreateGrid
	mov r0, r4
	bl FUN_ov91_0211bba4
	mov r0, r4
	bl VsComOpponentMenuCreateTeamPlanes
	mov r0, r4
	ldr r1, [r0]
	ldr r1, [r1, #0x4c]
	blx r1
_0211C674:
	mov r0, r4
	mov r1, #5
_0211C67C:
	bl VsComOpponentMenuSetPhase
	b _0211C6A0
_0211C684:
	bl VsComOpponentMenuCheckSpriteLoads
	cmp r0, #0
	beq _0211C6A0
	mov r0, r4
	bl VsComOpponentMenuCreateTeamPlanes
	b _0211C674
_0211C69C:
	bl FUN_ov91_0211c2ec
_0211C6A0:
	ldr r0, _0211C724 ; =gSprAnimCtrl
	ldr r5, _0211C728 ; =gDeltaTime
	ldr r0, [r0]
	ldr r1, [r5]
	bl _ZN12CSprAnimCtrl6updateEm
	ldr r0, [r5]
	cmp r0, #0
	mov r0, r0, lsl #0xc
	beq _0211C6D8
	bl _ffltu
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0211C6E4
_0211C6D8:
	bl _ffltu
	mov r1, #0x3f000000
	bl _fsub
_0211C6E4:
	bl _ffix
	ldr r2, _0211C72C ; =g3DSpriteCtrl
	mov r1, r0
	ldr r0, [r2]
	bl FUN_ov16_02116654
	ldr r0, [r4, #0x18]
	cmp r0, #0
	beq _0211C70C
	mov r0, r4
	bl FUN_ov91_0211bdf0
_0211C70C:
	ldr r0, [r4, #0x40]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	mov r0, r4
	bl FUN_ov91_0211c268
	ldmfd sp!, {r3, r4, r5, pc}
_0211C724: .word gSprAnimCtrl
_0211C728: .word gDeltaTime
_0211C72C: .word g3DSpriteCtrl
	arm_func_end FUN_ov91_0211c584

	arm_func_start FUN_ov91_0211c730
FUN_ov91_0211c730: ; 0x0211C730
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldr r1, [r4, #8]
	cmp r1, #2
	beq _0211C750
	cmp r1, #5
	beq _0211C768
	ldmfd sp!, {r4, pc}
_0211C750:
	bl VsComOpponentMenuClearBackground
	bl _ZN8Graphics17LoadBGPaletteMainEv
	mov r0, r4
	mov r1, #3
	bl VsComOpponentMenuSetPhase
	ldmfd sp!, {r4, pc}
_0211C768:
	bl _ZN8Graphics17LoadBGPaletteMainEv
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov91_0211c730

	arm_func_start FUN_ov91_0211c770
FUN_ov91_0211c770: ; 0x0211C770
	stmfd sp!, {r4, r5, r6, lr}
	ldr r1, _0211C85C ; =gSprButtonCtrl
	mov r4, r0
	ldr r0, [r1]
	bl _ZN14CSprButtonCtrl5clearEv ; may be ov17 ; ov16(Mica)
	ldr r0, _0211C860 ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl5clearEv
	mov r0, r4
	bl VsComOpponentMenuPrepareTeam
	ldr r5, _0211C864 ; =gLogicThink
	mov r1, #0
	mov r0, r5
	bl _ZN11CLogicThink11getTeamInfoEi
	mov r6, r0
	mov r0, r5
	mov r1, #1
	bl _ZN11CLogicThink11getTeamInfoEi
	ldrh r2, [r6, #0x40]
	ldr r1, _0211C868 ; =0x0209A454
	strh r2, [r6, #0x28]
	cmp r2, #0
	ldreqh r2, [r6, #0x26]
	strh r2, [r1, #0x3c]
	ldrh r3, [r0, #0x40]
	ldr r1, _0211C868 ; =0x0209A454
	mov r2, #1
	strh r3, [r0, #0x28]
	cmp r3, #0
	ldreqh r3, [r0, #0x26]
	strh r3, [r1, #0x3e]
	strb r2, [r6, #0x2c]
	strb r2, [r0, #0x2c]
	ldrh r1, [r6, #0x28]
	ldrh r2, [r0, #0x28]
	cmp r1, #0
	ldreqh r1, [r6, #0x26]
	cmp r2, #0
	ldreqh r2, [r0, #0x26]
	cmp r1, r2
	moveq r1, #0
	streqb r1, [r0, #0x2c]
	add r0, r4, #0x178
	add r0, r0, #0x5000
	mov r1, #0xa
	bl _ZN7Archive5CloseEP9SFileDatai
	mov r0, r4
	bl VsComOpponentMenuDestroyGraphics
	ldr r0, _0211C864 ; =gLogicThink
	bl _ZN11CLogicThink21releaseMatchResourcesEv
	ldr r0, _0211C86C ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7releaseEv
	ldr r0, _0211C870 ; =gBgMenuManager
	mov r1, #0
	bl _ZN14CBgMenuManager8finalizeE12EngineSelect
	mov r0, r4
	bl FUN_ov91_0211c350
	ldmfd sp!, {r4, r5, r6, pc}
_0211C85C: .word gSprButtonCtrl
_0211C860: .word gSprAnimCtrl
_0211C864: .word gLogicThink
_0211C868: .word gSceneParams
_0211C86C: .word g3DPlaneCtrl
_0211C870: .word gBgMenuManager
	arm_func_end FUN_ov91_0211c770

	arm_func_start FUN_ov91_0211c874
FUN_ov91_0211c874: ; 0x0211C874
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl _ZdlPv
	mov r0, r4
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov91_0211c874

	arm_func_start FUN_ov91_0211c888
FUN_ov91_0211c888: ; 0x0211C888
	bx lr
	arm_func_end FUN_ov91_0211c888

	.rodata
	.global gVsComOpponentMenuSpriteTable
gVsComOpponentMenuSpriteTable:
	.word ov91_0211C988
	.byte 0x00, 0x00, 0x00, 0x00
	.word ov91_0211C938
	.byte 0x01, 0x00, 0x00, 0x00
	.word ov91_0211C948
	.byte 0x02, 0x00, 0x00, 0x00
	.word ov91_0211C968
	.byte 0x03, 0x00, 0x00, 0x00
	.word ov91_0211C978
	.byte 0x04, 0x00, 0x00, 0x00
	.word ov91_0211C958
	.byte 0x05, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00

	.section .init, 4
	arm_func_start FUN_ov91_0211c8c4
FUN_ov91_0211c8c4: ; 0x0211C8C4
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0211C90C ; =0x0211C920
	str r0, [r4, #4]
	ldr r0, _0211C910 ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #8]
	ldr r0, _0211C914 ; =0x0000EA3C
	str r1, [r4, #0xc]
	str r0, [r4]
	add r0, r5, #0x4e0000
	str r0, [r4, #0x10]
	add r0, r1, #0x840000
	str r0, [r4, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_0211C90C: .word ov91_0211C920
_0211C910: .word 0x00009CCD
_0211C914: .word 0x0000EA3C
	arm_func_end FUN_ov91_0211c8c4

	.section .sinit, 4
ov91_0211C918:
	.word FUN_ov91_0211c8c4

	.data
	.global ov91_0211C920
ov91_0211C920:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov91_0211C938
ov91_0211C938:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x30, 0x30, 0x2E
	.byte 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov91_0211C948
ov91_0211C948:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x30, 0x33, 0x2E
	.byte 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov91_0211C958
ov91_0211C958:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x65, 0x30, 0x30, 0x2E
	.byte 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov91_0211C968
ov91_0211C968:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x30, 0x34, 0x2E
	.byte 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov91_0211C978
ov91_0211C978:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x63, 0x30, 0x30, 0x2E
	.byte 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov91_0211C988
ov91_0211C988:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov91_0211C9A0
ov91_0211C9A0:
	.word FUN_ov91_0211c888
	.word FUN_ov91_0211c874
	.word VsComOpponentMenuUpdateKeys
	.word VsComOpponentMenuUpdateTouch
	.word FUN_ov91_0211c418
	.word _ZN12CommonScreen8isPausedEv
	.word FUN_ov91_0211c584
	.word FUN_ov91_0211c730
	.word FUN_ov91_0211c770
	.word _ZN12CommonScreen17startWirelessSyncEv
	.word _ZN12CommonScreen15endWirelessSyncEv
	.word _ZN12CommonScreen20isWirelessSyncActiveEv
	.word _ZN12CommonScreen19receiveWirelessDataEv
	.word _ZN12CommonScreen19canSendWirelessDataEv
	.word _ZN12CommonScreen17writeWirelessDataEv
	.word _ZN16CommonMainScreen9fadeResetEv
	.word _ZN16CommonMainScreen10fadeUpdateEv
	.word _ZN16CommonMainScreen8blackOutEv
	.word _ZN16CommonMainScreen8whiteOutEv
	.word _ZN16CommonMainScreen6fadeInEv
	.word _ZN16CommonMainScreen9fadeBlackEv
	.word _ZN16CommonMainScreen9fadeWhiteEv
	.word _ZN16CommonMainScreen8isFadingEv
	.word _ZN16CommonMainScreen16isBrightAdjustedEv
	.word _ZN12CommonScreen8transferEPv
	.word _ZN12CommonScreen6signalEi
	.word _ZN12CommonScreen5stateEv
	.global gVsComOpponentMenuFolder
gVsComOpponentMenuFolder:
	.byte 0x47, 0x61, 0x6D, 0x65
	.byte 0x00, 0x00, 0x00, 0x00
	.global gVsComOpponentMenuTeamPathFormat
gVsComOpponentMenuTeamPathFormat:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x25, 0x73, 0x00, 0x00
	.global gVsComOpponentMenuPicturePathFormat
gVsComOpponentMenuPicturePathFormat:
	.byte 0x2F, 0x64, 0x61, 0x74
	.byte 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x32, 0x64, 0x2F, 0x25, 0x73, 0x00, 0x00, 0x00
	.global gVsComOpponentMenuParticleLayout
gVsComOpponentMenuParticleLayout:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x56
	.byte 0x73, 0x43, 0x6F, 0x6D, 0x2E, 0x53, 0x50, 0x4C, 0x00, 0x00, 0x00, 0x00
	.global gVsComOpponentMenuTeamBadgeHeader
gVsComOpponentMenuTeamBadgeHeader:
	.byte 0x74, 0x65, 0x61, 0x6D
	.byte 0x2F, 0x67, 0x6D, 0x64, 0x6E, 0x5F, 0x73, 0x2E, 0x70, 0x6B, 0x68, 0x00
	.global gVsComOpponentMenuTeamPortraitHeader
gVsComOpponentMenuTeamPortraitHeader:
	.byte 0x74, 0x65, 0x61, 0x6D
	.byte 0x2F, 0x70, 0x6F, 0x5F, 0x65, 0x2E, 0x70, 0x6B, 0x68, 0x00, 0x00, 0x00
	.global gVsComOpponentMenuMenuHeader
gVsComOpponentMenuMenuHeader:
	.byte 0x6D, 0x67, 0x75, 0x5F
	.byte 0x74, 0x75, 0x2E, 0x70, 0x6B, 0x68, 0x00, 0x00
	.global gVsComOpponentMenuParticleData
gVsComOpponentMenuParticleData:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A
	.byte 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x56, 0x73, 0x43, 0x6F, 0x6D, 0x2E, 0x53, 0x50, 0x44
	.byte 0x00, 0x00, 0x00, 0x00
	.global gVsComOpponentMenuMenuArchive
gVsComOpponentMenuMenuArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x6D, 0x67, 0x75, 0x5F, 0x74, 0x75, 0x2E, 0x70
	.byte 0x6B, 0x62, 0x00, 0x00
	.global gVsComOpponentMenuTeamBadgeArchive
gVsComOpponentMenuTeamBadgeArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x67, 0x6D, 0x64, 0x6E, 0x5F, 0x73, 0x2E, 0x70
	.byte 0x6B, 0x62, 0x00, 0x00
	.global gVsComOpponentMenuTeamPortraitArchive
gVsComOpponentMenuTeamPortraitArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x70, 0x6F, 0x5F, 0x65, 0x2E, 0x70, 0x6B, 0x62
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
