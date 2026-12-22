
	.include "/macros/function.inc"
	.include "/include/overlay88.inc"

.public WirelessOpponentMenuBeginTransfer
.public WirelessOpponentMenuStartSync
.public WirelessOpponentMenuUpdateSync
.public WirelessOpponentMenuFinishSync
.public WirelessOpponentMenuIsReadyToSend
.public WirelessOpponentMenuIsReadyToReceive
.public WirelessOpponentMenuSetPhase
.public _ZN21CWirelessOpponentMenu19buildRouteOpponentsEv
.public WirelessOpponentMenuRequestAssets
.public WirelessOpponentMenuUnpackPlaySprites
.public WirelessOpponentMenuReleaseAssets
.public WirelessOpponentMenuLoadMenuSprites
.public WirelessOpponentMenuLoadTeamSprites
.public WirelessOpponentMenuPrepareTeam
.public WirelessOpponentMenuCheckSpriteLoads
.public WirelessOpponentMenuUploadSprites
.public WirelessOpponentMenuDestroyGraphics
.public WirelessOpponentMenuUpdateTouch
.public WirelessOpponentMenuUpdateKeys
.public WirelessOpponentMenuSetupBackground
.public WirelessOpponentMenuCreateConfirmButton
.public WirelessOpponentMenuRefreshConfirmButton
.public WirelessOpponentMenuCreateSyncButton
.public WirelessOpponentMenuLoadSyncPalette
.public WirelessOpponentMenuResetButtons
.public WirelessOpponentMenuCreateBackdrop
.public WirelessOpponentMenuCreateGrid
.public WirelessOpponentMenuCreateTeamPlanes
.public WirelessOpponentMenuRefreshSelectedTeam
.public _ZN21CWirelessOpponentMenu15getOpponentTeamEi
.public _ZN21CWirelessOpponentMenu16getOpponentLevelEi

	.text
	arm_func_start FUN_ov88_0211bed0
FUN_ov88_0211bed0: ; 0x0211BED0
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x10
	mov r8, r0
	ldrb r0, [r8, #0x17]
	cmp r0, #0
	addeq sp, sp, #0x10
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	mov r7, #0
	mov r6, #0x20
	mov r5, #0xa
	mov r4, #2
	ldr r9, _0211BF5C ; =gSprButtonCtrl
	b _0211BF4C
_0211BF04:
	mov r0, r8
	mov r1, r7
	bl FUN_ov88_0211c168
	mov r10, r0
	mov r0, r8
	mov r1, r7
	bl FUN_ov88_0211c198
	stmia sp, {r0, r6}
	str r6, [sp, #8]
	str r5, [sp, #0xc]
	add r2, r7, #4
	mov r2, r2, lsl #0x10
	ldr r0, [r9]
	mov r3, r10
	mov r1, r4
	mov r2, r2, lsr #0x10
	bl _ZN14CSprButtonCtrl13addRectButtonEttiisst
	add r7, r7, #1
_0211BF4C:
	cmp r7, #0xa
	blt _0211BF04
	add sp, sp, #0x10
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0211BF5C: .word gSprButtonCtrl
	arm_func_end FUN_ov88_0211bed0

	arm_func_start FUN_ov88_0211bf60
FUN_ov88_0211bf60: ; 0x0211BF60
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #8
	mov r4, r0
	ldrb r0, [r4, #0x17]
	mov r6, #1
	cmp r0, #0
	addeq sp, sp, #8
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	add r0, r4, #0x5000
	ldr r0, [r0, #0x62c]
	cmp r0, #0
	bne _0211BFAC
	ldr r0, _0211C160 ; =g3DPlaneCtrl
	mov r2, r6
	ldr r0, [r0]
	mov r1, #2
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r4, #0x5000
	str r0, [r1, #0x62c]
_0211BFAC:
	add r0, r4, #0x5000
	ldr r5, [r0, #0x62c]
	ldr r2, [r0, #0x204]
	ldr r7, _0211C160 ; =g3DPlaneCtrl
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
	mov r9, #0x18
	str r9, [sp]
	ldr r0, [r7]
	mov r1, r5
	mov r2, r6
	mov r3, r4
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r4, [sp]
	mov r8, #2
	ldr r0, [r7]
	mov r1, r5
	add r2, r6, #1
	mov r3, r8
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r9, [sp]
	ldr r0, [r7]
	add r2, r6, #1
	mov r1, r5
	mov r3, #0xf0
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r7, #1
	str r7, [sp]
	mov r0, #0xa
	str r0, [sp, #4]
	ldr r0, _0211C164 ; =gSprButtonCtrl
	mov r2, r8
	ldr r0, [r0]
	mov r1, #3
	mov r3, r5
	bl FUN_ov16_0210fc74
	movs r6, r0
	beq _0211C0C8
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
_0211C0C8:
	mov r4, #2
	str r4, [sp]
	mov r1, #0xa
	mov r8, #3
	str r1, [sp, #4]
	ldr r0, _0211C164 ; =gSprButtonCtrl
	mov r1, r8
	ldr r0, [r0]
	mov r2, r8
	mov r3, r5
	bl FUN_ov16_0210fc74
	movs r7, r0
	addeq sp, sp, #8
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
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
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211C160: .word g3DPlaneCtrl
_0211C164: .word gSprButtonCtrl
	arm_func_end FUN_ov88_0211bf60

	arm_func_start FUN_ov88_0211c168
FUN_ov88_0211c168: ; 0x0211C168
	ldr r3, _0211C194 ; =0x66666667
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
_0211C194: .word 0x66666667
	arm_func_end FUN_ov88_0211c168

	arm_func_start FUN_ov88_0211c198
FUN_ov88_0211c198: ; 0x0211C198
	ldr r2, _0211C1B8 ; =0x66666667
	mov r0, r1, lsr #0x1f
	smull r1, r3, r2, r1
	add r3, r0, r3, asr #1
	mov r0, #0x28
	mul r0, r3, r0
	add r0, r0, #0x10
	bx lr
_0211C1B8: .word 0x66666667
	arm_func_end FUN_ov88_0211c198

	arm_func_start FUN_ov88_0211c1bc
FUN_ov88_0211c1bc: ; 0x0211C1BC
	mov r1, #0
	str r1, [r0, #0x1c]
	str r1, [r0, #0x20]
	str r1, [r0, #0x24]
	str r1, [r0, #0x28]
	str r1, [r0, #0x2c]
	str r1, [r0, #0x30]
	str r1, [r0, #0x38]
	str r1, [r0, #0x3c]
	str r1, [r0, #0x34]
	str r1, [r0, #0x40]
	bx lr
	arm_func_end FUN_ov88_0211c1bc

	arm_func_start FUN_ov88_0211c1ec
FUN_ov88_0211c1ec: ; 0x0211C1EC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r4, r0
	ldrb r0, [r4, #0x17]
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	add r0, r4, #0x5000
	ldr r0, [r0, #0x634]
	cmp r0, #0
	ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
	ldr r5, _0211C2B0 ; =g3DPlaneCtrl
	mov r8, #1
	ldr r0, [r5]
	mov r1, r8
	mov r2, r8
	bl _ZN12C3DPlaneCtrl6createEib
	mov r7, r0
	add r0, r4, #0x5000
	ldr r2, [r0, #0x20c]
	str r7, [r0, #0x634]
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
	ldrb r0, [r0, #0x63c]
	cmp r0, #0
	mov r0, r4
	beq _0211C2A4
	mov r1, #5
	bl FUN_ov88_0211c2b4
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0211C2A4:
	mov r1, r6
	bl FUN_ov88_0211c2b4
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0211C2B0: .word g3DPlaneCtrl
	arm_func_end FUN_ov88_0211c1ec

	arm_func_start FUN_ov88_0211c2b4
FUN_ov88_0211c2b4: ; 0x0211C2B4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	mov r6, r1
	add r2, r7, #0x5000
	str r6, [r7, #0x1c]
	ldr r5, [r2, #0x634]
	mov r4, #1
	bl FUN_ov88_0211c168
	str r0, [r7, #0x24]
	mov r0, r7
	mov r1, r6
	bl FUN_ov88_0211c198
	mov r1, r0, lsl #0x10
	str r0, [r7, #0x28]
	mov r0, r1, asr #0x10
	str r0, [sp]
	ldr r1, [r7, #0x24]
	ldr r0, _0211C318 ; =g3DPlaneCtrl
	mov r3, r1, lsl #0x10
	ldr r0, [r0]
	mov r1, r5
	mov r2, r4
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211C318: .word g3DPlaneCtrl
	arm_func_end FUN_ov88_0211c2b4

	arm_func_start WirelessOpponentMenuMoveCursor
WirelessOpponentMenuMoveCursor: ; 0x0211C31C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r0
	ldr r7, [r6, #0x1c]
	mov r5, r1
	mov r12, #1
	mov r3, #0
	mov r1, r7
	mov r4, r2
	str r12, [r6, #0x20]
	str r3, [r6, #0x34]
	bl FUN_ov88_0211c168
	str r0, [r6, #0x24]
	mov r0, r6
	mov r1, r7
	bl FUN_ov88_0211c198
	str r0, [r6, #0x28]
	mov r0, r6
	mov r1, r5
	bl FUN_ov88_0211c168
	str r0, [r6, #0x2c]
	mov r0, r6
	mov r1, r5
	bl FUN_ov88_0211c198
	ldr r2, [r6, #0x2c]
	ldr r1, [r6, #0x24]
	str r0, [r6, #0x30]
	sub r0, r2, r1
	mov r1, r4
	bl _s32_div_f
	str r0, [r6, #0x38]
	ldr r2, [r6, #0x30]
	ldr r0, [r6, #0x28]
	mov r1, r4
	sub r0, r2, r0
	bl _s32_div_f
	str r0, [r6, #0x3c]
	ldr r2, [r6, #0x2c]
	ldr r0, [r6, #0x24]
	cmp r0, r2
	ble _0211C3D0
	mov r1, r4
	sub r0, r0, r2
	bl _s32_div_f
	rsb r0, r0, #0
	str r0, [r6, #0x38]
_0211C3D0:
	ldr r2, [r6, #0x30]
	ldr r0, [r6, #0x28]
	cmp r0, r2
	ble _0211C3F4
	mov r1, r4
	sub r0, r0, r2
	bl _s32_div_f
	rsb r0, r0, #0
	str r0, [r6, #0x3c]
_0211C3F4:
	ldr r0, _0211C438 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r6
	mov r1, r5
	str r5, [r6, #0x1c]
	bl _ZN21CWirelessOpponentMenu15getOpponentTeamEi
	strh r0, [r6, #0x12]
	ldr r1, [r6, #0x1c]
	mov r0, r6
	bl _ZN21CWirelessOpponentMenu16getOpponentLevelEi
	strh r0, [r6, #0x14]
	mov r0, r6
	bl WirelessOpponentMenuRefreshSelectedTeam
	mov r0, r6
	bl WirelessOpponentMenuRefreshConfirmButton
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211C438: .word gAudioPlayer
	arm_func_end WirelessOpponentMenuMoveCursor

	arm_func_start FUN_ov88_0211c43c
FUN_ov88_0211c43c: ; 0x0211C43C
	stmfd sp!, {r3, r4, lr}
	sub sp, sp, #4
	ldr r1, [r0, #0x34]
	ldr lr, [r0, #0x38]
	add r2, r1, #1
	ldr r3, [r0, #0x24]
	ldr r12, [r0, #0x28]
	ldr r4, [r0, #0x3c]
	add r1, r0, #0x5000
	mla r3, lr, r2, r3
	cmp lr, #0
	mla r12, r4, r2, r12
	str r2, [r0, #0x34]
	ldr r1, [r1, #0x634]
	mov r2, #1
	ldr lr, [r0, #0x2c]
	bge _0211C48C
	cmp r3, lr
	movlt r3, lr
	b _0211C494
_0211C48C:
	cmp r3, lr
	movgt r3, lr
_0211C494:
	cmp r4, #0
	ldr lr, [r0, #0x30]
	bge _0211C4AC
	cmp r12, lr
	movlt r12, lr
	b _0211C4B4
_0211C4AC:
	cmp r12, lr
	movgt r12, lr
_0211C4B4:
	ldr lr, [r0, #0x2c]
	cmp r3, lr
	ldreq lr, [r0, #0x30]
	mov r3, r3, lsl #0x10
	cmpeq r12, lr
	moveq lr, #0
	streq lr, [r0, #0x20]
	streq lr, [r0, #0x34]
	mov r0, r12, lsl #0x10
	mov r12, r0, asr #0x10
	ldr r0, _0211C4F8 ; =g3DPlaneCtrl
	str r12, [sp]
	ldr r0, [r0]
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add sp, sp, #4
	ldmfd sp!, {r3, r4, pc}
_0211C4F8: .word g3DPlaneCtrl
	arm_func_end FUN_ov88_0211c43c

	arm_func_start FUN_ov88_0211c4fc
FUN_ov88_0211c4fc: ; 0x0211C4FC
	mov r1, #0
	str r1, [r0, #0x44]
	str r1, [r0, #0x48]
	str r1, [r0, #0x58]
	str r1, [r0, #0x50]
	str r1, [r0, #0x54]
	str r1, [r0, #0x4c]
	str r1, [r0, #0x60]
	bx lr
	arm_func_end FUN_ov88_0211c4fc

	arm_func_start FUN_ov88_0211c520
FUN_ov88_0211c520: ; 0x0211C520
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r8, r0
	add r0, r8, #0x5000
	ldr r4, [r0, #0x630]
	ldr r6, [r8, #0x44]
	cmp r4, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r9, _0211C664 ; =g3DPlaneCtrl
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
	b _0211C658
_0211C570:
	add r0, r8, r6
	ldrb r5, [r0, #0x480]
	cmp r5, #0
	beq _0211C5D8
	mov r0, r8
	mov r1, r7
	bl FUN_ov88_0211c168
	mov r10, r0
	mov r0, r8
	mov r1, r7
	bl FUN_ov88_0211c198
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
_0211C5D8:
	add r0, r8, r6
	ldrb r5, [r0, #0x500]
	cmp r5, #0
	beq _0211C644
	mov r0, r8
	add r1, r7, #5
	bl FUN_ov88_0211c168
	mov r10, r0
	mov r0, r8
	add r1, r7, #5
	bl FUN_ov88_0211c198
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
_0211C644:
	ldr r0, [r8, #0x5c]
	add r6, r6, #1
	cmp r6, r0
	movge r6, #0
	add r7, r7, #1
_0211C658:
	cmp r7, #5
	blt _0211C570
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211C664: .word g3DPlaneCtrl
	arm_func_end FUN_ov88_0211c520

	arm_func_start WirelessOpponentMenuScrollGrid
WirelessOpponentMenuScrollGrid: ; 0x0211C668
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	add r0, r10, #0x5000
	ldr r5, [r0, #0x630]
	ldr r2, [r10, #0x44]
	mov r9, r1
	add r4, r2, r9
	cmp r5, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r10, #0x5c]
	cmp r4, #0
	sublt r4, r0, #1
	blt _0211C6A4
	cmp r4, r0
	movge r4, #0
_0211C6A4:
	mov r6, #0
	mov r0, #1
	str r0, [r10, #0x48]
	str r6, [r10, #0x4c]
	cmp r9, #0
	bge _0211C74C
	mov r0, r10
	mov r1, r6
	bl FUN_ov88_0211c168
	sub r7, r0, #0x28
	mov r0, r10
	mov r1, r6
	bl FUN_ov88_0211c198
	add r1, r10, r4
	ldrb r6, [r1, #0x480]
	cmp r6, #0
	beq _0211C72C
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r3, r7, lsl #0x10
	ldr r8, _0211C8A0 ; =g3DPlaneCtrl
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
_0211C72C:
	mov r0, r10
	mov r1, #5
	bl FUN_ov88_0211c198
	add r1, r10, r4
	ldrb r6, [r1, #0x500]
	cmp r6, #0
	beq _0211C830
	b _0211C7EC
_0211C74C:
	ldr r1, [r10, #0x5c]
	add r0, r2, #5
	bl _s32_div_f
	mov r6, #4
	mov r8, r1
	mov r0, r10
	mov r1, r6
	bl FUN_ov88_0211c168
	add r7, r0, #0x28
	mov r0, r10
	mov r1, r6
	bl FUN_ov88_0211c198
	add r1, r10, r8
	ldrb r6, [r1, #0x480]
	cmp r6, #0
	beq _0211C7D0
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r3, r7, lsl #0x10
	ldr r11, _0211C8A0 ; =g3DPlaneCtrl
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
_0211C7D0:
	mov r0, r10
	mov r1, #5
	bl FUN_ov88_0211c198
	add r1, r10, r8
	ldrb r6, [r1, #0x500]
	cmp r6, #0
	beq _0211C830
_0211C7EC:
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	mov r3, r7, lsl #0x10
	ldr r8, _0211C8A0 ; =g3DPlaneCtrl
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
_0211C830:
	rsb r1, r9, #0
	mov r0, #0x28
	mul r5, r1, r0
	ldr r2, _0211C8A4 ; =0x66666667
	mov r3, #0
	mov r0, r5, lsr #0x1f
	smull r1, r6, r2, r5
	add r6, r0, r6, asr #1
	ldr r0, _0211C8A8 ; =gAudioPlayer
	mov r1, #8
	str r6, [r10, #0x58]
	str r3, [r10, #0x50]
	str r5, [r10, #0x54]
	bl _ZN11AudioPlayer10playEffectEi
	ldr r1, [r10, #0x1c]
	mov r0, r10
	str r4, [r10, #0x44]
	bl _ZN21CWirelessOpponentMenu15getOpponentTeamEi
	strh r0, [r10, #0x12]
	ldr r1, [r10, #0x1c]
	mov r0, r10
	bl _ZN21CWirelessOpponentMenu16getOpponentLevelEi
	strh r0, [r10, #0x14]
	mov r0, r10
	bl WirelessOpponentMenuRefreshSelectedTeam
	mov r0, r10
	bl WirelessOpponentMenuRefreshConfirmButton
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211C8A0: .word g3DPlaneCtrl
_0211C8A4: .word 0x66666667
_0211C8A8: .word gAudioPlayer
	arm_func_end WirelessOpponentMenuScrollGrid

	arm_func_start FUN_ov88_0211c8ac
FUN_ov88_0211c8ac: ; 0x0211C8AC
	stmfd sp!, {r3, lr}
	ldr r1, [r0, #0x4c]
	ldr r3, [r0, #0x58]
	add r2, r1, #1
	ldr r12, [r0, #0x50]
	add r1, r0, #0x5000
	mla r12, r3, r2, r12
	str r2, [r0, #0x4c]
	cmp r3, #0
	ldr r1, [r1, #0x630]
	ldr r2, [r0, #0x54]
	bge _0211C8E8
	cmp r12, r2
	movlt r12, r2
	b _0211C8F0
_0211C8E8:
	cmp r12, r2
	movgt r12, r2
_0211C8F0:
	ldr r2, [r0, #0x54]
	cmp r12, r2
	bne _0211C910
	mov r1, #0
	str r1, [r0, #0x48]
	str r1, [r0, #0x4c]
	bl FUN_ov88_0211c520
	ldmfd sp!, {r3, pc}
_0211C910:
	ldr r0, _0211C92C ; =g3DPlaneCtrl
	mov r2, r12, lsl #0x10
	ldr r0, [r0]
	mov r2, r2, asr #0x10
	mov r3, #0
	bl _ZN12C3DPlaneCtrl6setPosEiss
	ldmfd sp!, {r3, pc}
_0211C92C: .word g3DPlaneCtrl
	arm_func_end FUN_ov88_0211c8ac

	arm_func_start FUN_ov88_0211c930
FUN_ov88_0211c930: ; 0x0211C930
	stmfd sp!, {r3, lr}
	ldrb r1, [r0, #0x17]
	cmp r1, #0
	beq _0211C950
	ldr r1, [r0, #8]
	sub r1, r1, #6
	cmp r1, #1
	bhi _0211C954
_0211C950:
	bl WirelessOpponentMenuCreateSyncButton
_0211C954:
	ldr r0, _0211C964 ; =gBgMenuManager
	mov r1, #0
	bl _ZN14CBgMenuManager14updateGraphicsE12EngineSelect
	ldmfd sp!, {r3, pc}
_0211C964: .word gBgMenuManager
	arm_func_end FUN_ov88_0211c930

	arm_func_start WirelessOpponentMenuReadButtonInput
WirelessOpponentMenuReadButtonInput: ; 0x0211C968
	stmfd sp!, {r3, r4, lr}
	sub sp, sp, #4
	ldrh r0, [r0, #0x78]
	ldr r4, _0211C9B0 ; =gSprButtonCtrl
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
_0211C9B0: .word gSprButtonCtrl
	arm_func_end WirelessOpponentMenuReadButtonInput

	arm_func_start FUN_ov88_0211c9b4
FUN_ov88_0211c9b4: ; 0x0211C9B4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r0
	mov r5, #0
	mov r4, #1
	str r5, [r6, #8]
	strb r5, [r6, #0x1a]
	strb r5, [r6, #0x17]
	strb r5, [r6, #0x19]
	strb r5, [r6, #0x18]
	str r5, [r6, #0x7c]
	strb r5, [r6, #0x16]
	strh r4, [r6, #0x78]
	str r5, [r6, #0xc]
	strb r5, [r6, #0x10]
	strh r4, [r6, #0x14]
	bl FUN_ov88_0211c1bc
	mov r0, r6
	bl FUN_ov88_0211c4fc
	add r0, r6, #0x194
	mov r1, r5
	add r0, r0, #0x5000
	mov r2, #0x6c
	bl MI_CpuFill8
	mov r7, #0x200
	mov r1, r5
	add r0, r6, #0x80
	mov r2, r7
	bl MI_CpuFill8
	mov r2, r7
	add r0, r6, #0x280
	mov r1, r5
	bl MI_CpuFill8
	add r0, r6, #0x1180
	add r0, r0, #0x4000
	mov r1, r5
	mov r2, #0x14
	bl MI_CpuFill8
	add r0, r6, #0x5200
	mov r1, r5
	mov r2, #0x24
	bl MI_CpuFill8
	add r0, r6, #0x224
	add r0, r0, #0x5400
	mov r1, r5
	mov r2, #0x18
	bl MI_CpuFill8
	add r0, r6, #0x224
	add r0, r0, #0x5000
	mov r1, r5
	mov r2, #0x400
	bl MI_CpuFill8
	mov r7, #0x100
	add r0, r6, #0x480
	mov r1, r5
	mov r2, r7
	bl MI_CpuFill8
	ldr r0, _0211CB7C ; =gSprButtonCtrl
	ldr r0, [r0]
	bl _ZN14CSprButtonCtrl5resetEv
	ldr r0, _0211CB80 ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl5resetEv
	ldr r0, _0211CB84 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7acquireEv
	rsb r0, r7, #0xff
	str r0, [r6, #0x6c]
	ldr r0, _0211CB88 ; =0x020A0640
	str r4, [r6, #0x68]
	str r5, [r6, #0x64]
	str r5, [r6, #0x70]
	strb r5, [r6, #0x74]
	strb r5, [r6, #0x75]
	ldrb r0, [r0, #0x1a]
	cmp r0, #0
	ldrne r0, _0211CB8C ; =0x0209AEC0
	ldrneb r0, [r0, #0x64]
	strneb r0, [r6, #0x17]
	ldr r0, _0211CB90 ; =gLogicThink
	bl _ZN11CLogicThink15getMatchFieldIdEv
	strh r0, [r6, #0x12]
	ldr r0, _0211CB94 ; =gBgMenuManager
	mov r1, #0
	bl _ZN14CBgMenuManager4initE12EngineSelect
	ldr r0, _0211CB88 ; =0x020A0640
	ldrb r0, [r0, #0x1a]
	cmp r0, #0
	beq _0211CB6C
	add r0, r6, #0x1180
	add r0, r0, #0x4000
	mov r1, #0x1c
	mov r2, #6
	bl _Z12CreateCanvasP7SCanvasii
	mov r0, r6
	bl WirelessOpponentMenuRequestAssets
	ldr r0, _0211CB98 ; =0x020A1640
	ldr r1, _0211CB9C ; =0x0211D334
	ldrh r0, [r0, #0x10]
	add r2, r6, #0x5000
	mov r3, #0
	cmp r0, #0
	strneh r0, [r6, #0x12]
	ldrb r0, [r6, #0x17]
	strb r3, [r2, #0x63c]
	cmp r0, #0
	moveq r0, #0
	streqh r0, [r6, #0x12]
	mov r0, r6
	bl WirelessOpponentMenuBeginTransfer
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211CB6C:
	mov r0, r6
	mov r1, #8
	bl WirelessOpponentMenuSetPhase
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211CB7C: .word gSprButtonCtrl
_0211CB80: .word gSprAnimCtrl
_0211CB84: .word g3DPlaneCtrl
_0211CB88: .word gGameData
_0211CB8C: .word gWirelessUtil
_0211CB90: .word gLogicThink
_0211CB94: .word gBgMenuManager
_0211CB98: .word gRouteTeamState
_0211CB9C: .word ov88_0211D334
	arm_func_end FUN_ov88_0211c9b4

	arm_func_start FUN_ov88_0211cba0
FUN_ov88_0211cba0: ; 0x0211CBA0
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, r0
	ldr r0, [r4, #8]
	cmp r0, #5
	cmpne r0, #6
	beq _0211CBC0
	cmp r0, #7
	bne _0211CBFC
_0211CBC0:
	ldr r0, _0211CDD0 ; =0x020A0640
	ldrb r0, [r0, #0x1b]
	cmp r0, #0
	beq _0211CBFC
	ldr r5, _0211CDD4 ; =0x0209AEC0
	mov r0, r5
	bl FUN_020467c0
	cmp r0, #0
	ldrneb r0, [r5, #0x64]
	cmpne r0, #0
	beq _0211CBFC
	mov r0, r5
	bl FUN_020467ac
	mov r0, r5
	bl FUN_02046e28
_0211CBFC:
	ldr r0, [r4, #8]
	cmp r0, #8
	addls pc, pc, r0, lsl #2
	b _0211CD34
_0211CC0C: ; jump table
	b _0211CD34 ; case 0
	b _0211CC30 ; case 1
	b _0211CD34 ; case 2
	b _0211CC7C ; case 3
	b _0211CCF4 ; case 4
	b _0211CD18 ; case 5
	b _0211CD10 ; case 6
	b _0211CD10 ; case 7
	b _0211CD2C ; case 8
_0211CC30:
	add r0, r4, #0x194
	add r0, r0, #0x5000
	mov r1, #9
	bl _ZN7Archive11TryFinalizeEP9SFileDatai
	cmp r0, #0
	beq _0211CD34
	mov r0, r4
	bl WirelessOpponentMenuUnpackPlaySprites
	mov r0, r4
	bl WirelessOpponentMenuReleaseAssets
	mov r0, r4
	bl _ZN21CWirelessOpponentMenu19buildRouteOpponentsEv
	mov r0, r4
	bl WirelessOpponentMenuLoadMenuSprites
	mov r0, r4
	bl WirelessOpponentMenuLoadTeamSprites
	mov r0, r4
	mov r1, #2
	b _0211CCEC
_0211CC7C:
	mov r0, r4
	bl WirelessOpponentMenuCheckSpriteLoads
	cmp r0, #0
	beq _0211CD34
	mov r0, r4
	bl WirelessOpponentMenuUploadSprites
	mov r0, r4
	bl FUN_ov88_0211bed0
	mov r0, r4
	bl FUN_ov88_0211bf60
	mov r0, r4
	bl WirelessOpponentMenuCreateBackdrop
	mov r0, r4
	bl WirelessOpponentMenuCreateConfirmButton
	mov r0, r4
	bl WirelessOpponentMenuResetButtons
	mov r0, r4
	bl WirelessOpponentMenuCreateGrid
	mov r0, r4
	bl FUN_ov88_0211c1ec
	mov r0, r4
	bl WirelessOpponentMenuCreateTeamPlanes
	mov r0, r4
	ldr r1, [r0]
	ldr r1, [r1, #0x4c]
	blx r1
_0211CCE4:
	mov r0, r4
	mov r1, #5
_0211CCEC:
	bl WirelessOpponentMenuSetPhase
	b _0211CD34
_0211CCF4:
	mov r0, r4
	bl WirelessOpponentMenuCheckSpriteLoads
	cmp r0, #0
	beq _0211CD34
	mov r0, r4
	bl WirelessOpponentMenuCreateTeamPlanes
	b _0211CCE4
_0211CD10:
	mov r0, r4
	bl WirelessOpponentMenuResetButtons
_0211CD18:
	ldr r0, [r4, #4]
	add r1, r4, #0x64
	ldr r2, [r0]
	ldr r2, [r2, #0x3c]
	blx r2
_0211CD2C:
	mov r0, r4
	bl FUN_ov88_0211c930
_0211CD34:
	ldr r0, _0211CDD8 ; =gSprAnimCtrl
	ldr r5, _0211CDDC ; =gDeltaTime
	ldr r0, [r0]
	ldr r1, [r5]
	bl _ZN12CSprAnimCtrl6updateEm
	ldr r0, [r5]
	cmp r0, #0
	mov r0, r0, lsl #0xc
	beq _0211CD6C
	bl _ffltu
	mov r1, r0
	mov r0, #0x3f000000
	bl _fadd
	b _0211CD78
_0211CD6C:
	bl _ffltu
	mov r1, #0x3f000000
	bl _fsub
_0211CD78:
	bl _ffix
	ldr r2, _0211CDE0 ; =g3DSpriteCtrl
	mov r1, r0
	ldr r0, [r2]
	bl FUN_ov16_02116654
	ldr r0, [r4, #0x20]
	cmp r0, #0
	beq _0211CDA0
	mov r0, r4
	bl FUN_ov88_0211c43c
_0211CDA0:
	ldr r0, [r4, #0x48]
	cmp r0, #0
	beq _0211CDB4
	mov r0, r4
	bl FUN_ov88_0211c8ac
_0211CDB4:
	ldr r0, [r4, #0xc]
	add r0, r0, #1
	mov r1, r0, lsr #0x1f
	rsb r0, r1, r0, lsl #27
	add r0, r1, r0, ror #27
	str r0, [r4, #0xc]
	ldmfd sp!, {r3, r4, r5, pc}
_0211CDD0: .word gGameData
_0211CDD4: .word gWirelessUtil
_0211CDD8: .word gSprAnimCtrl
_0211CDDC: .word gDeltaTime
_0211CDE0: .word g3DSpriteCtrl
	arm_func_end FUN_ov88_0211cba0

	arm_func_start FUN_ov88_0211cde4
FUN_ov88_0211cde4: ; 0x0211CDE4
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldr r1, [r4, #8]
	cmp r1, #7
	addls pc, pc, r1, lsl #2
	ldmfd sp!, {r4, pc}
_0211CDFC: ; jump table
	ldmfd sp!, {r4, pc} ; case 0
	ldmfd sp!, {r4, pc} ; case 1
	b _0211CE1C ; case 2
	ldmfd sp!, {r4, pc} ; case 3
	ldmfd sp!, {r4, pc} ; case 4
	b _0211CE34 ; case 5
	b _0211CE38 ; case 6
	b _0211CE38 ; case 7
_0211CE1C:
	bl WirelessOpponentMenuSetupBackground
	bl _ZN8Graphics17LoadBGPaletteMainEv
	mov r0, r4
	mov r1, #3
	bl WirelessOpponentMenuSetPhase
	ldmfd sp!, {r4, pc}
_0211CE34:
	bl _ZN8Graphics17LoadBGPaletteMainEv
_0211CE38:
	ldr r0, _0211CE50 ; =gBgMenuManager
	mov r1, #0
	bl _ZN14CBgMenuManager4drawE12EngineSelect
	mov r0, r4
	bl WirelessOpponentMenuLoadSyncPalette
	ldmfd sp!, {r4, pc}
_0211CE50: .word gBgMenuManager
	arm_func_end FUN_ov88_0211cde4

	arm_func_start FUN_ov88_0211ce54
FUN_ov88_0211ce54: ; 0x0211CE54
	stmfd sp!, {r4, r5, r6, lr}
	ldr r1, _0211CF58 ; =gSprButtonCtrl
	mov r4, r0
	ldr r0, [r1]
	bl _ZN14CSprButtonCtrl5clearEv ; may be ov17 ; ov16(Mica)
	ldr r0, _0211CF5C ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl5clearEv
	mov r0, r4
	bl WirelessOpponentMenuPrepareTeam
	ldr r5, _0211CF60 ; =gLogicThink
	mov r1, #0
	mov r0, r5
	bl _ZN11CLogicThink11getTeamInfoEi
	mov r6, r0
	mov r0, r5
	mov r1, #1
	bl _ZN11CLogicThink11getTeamInfoEi
	ldrh r2, [r6, #0x40]
	ldr r1, _0211CF64 ; =0x0209A454
	strh r2, [r6, #0x28]
	cmp r2, #0
	ldreqh r2, [r6, #0x26]
	strh r2, [r1, #0x3c]
	ldrh r3, [r0, #0x40]
	ldr r1, _0211CF64 ; =0x0209A454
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
	add r0, r4, #0x194
	add r0, r0, #0x5000
	mov r1, #9
	bl _ZN7Archive5CloseEP9SFileDatai
	mov r0, r4
	bl WirelessOpponentMenuDestroyGraphics
	ldr r0, _0211CF60 ; =gLogicThink
	bl _ZN11CLogicThink21releaseMatchResourcesEv
	ldr r0, _0211CF68 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7releaseEv
	add r0, r4, #0x1180
	add r0, r0, #0x4000
	mov r1, #1
	bl _Z12FreeCanvasesP7SCanvasi
	ldr r0, _0211CF6C ; =gBgMenuManager
	mov r1, #0
	bl _ZN14CBgMenuManager8finalizeE12EngineSelect
	mov r0, r4
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	ldmfd sp!, {r4, r5, r6, pc}
_0211CF58: .word gSprButtonCtrl
_0211CF5C: .word gSprAnimCtrl
_0211CF60: .word gLogicThink
_0211CF64: .word gSceneParams
_0211CF68: .word g3DPlaneCtrl
_0211CF6C: .word gBgMenuManager
	arm_func_end FUN_ov88_0211ce54

	arm_func_start FUN_ov88_0211cf70
FUN_ov88_0211cf70: ; 0x0211CF70
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl _ZdlPv
	mov r0, r4
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov88_0211cf70

	arm_func_start FUN_ov88_0211cf84
FUN_ov88_0211cf84: ; 0x0211CF84
	bx lr
	arm_func_end FUN_ov88_0211cf84

	.rodata
	.global gWirelessOpponentMenuPlaySpriteTable
gWirelessOpponentMenuPlaySpriteTable:
	.word ov88_0211D098
	.byte 0x02, 0x00, 0x00, 0x00
	.word ov88_0211D0A4
	.byte 0x03, 0x00, 0x00, 0x00
	.word ov88_0211D100
	.byte 0x04, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuFirstSpriteTable
gWirelessOpponentMenuFirstSpriteTable:
	.word ov88_0211D150
	.byte 0x00, 0x00, 0x00, 0x00
	.word ov88_0211D0D0
	.byte 0x01, 0x00, 0x00, 0x00
	.word ov88_0211D0E0
	.byte 0x02, 0x00, 0x00, 0x00
	.word ov88_0211D0F0
	.byte 0x03, 0x00, 0x00, 0x00
	.word ov88_0211D120
	.byte 0x04, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuSecondSpriteTable
gWirelessOpponentMenuSecondSpriteTable:
	.word ov88_0211D140
	.byte 0x00, 0x00, 0x00, 0x00
	.word ov88_0211D0C0
	.byte 0x01, 0x00, 0x00, 0x00
	.word ov88_0211D110
	.byte 0x02, 0x00, 0x00, 0x00
	.word ov88_0211D130
	.byte 0x03, 0x00, 0x00, 0x00
	.word ov88_0211D0B0
	.byte 0x04, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00

	.section .init, 4
	arm_func_start FUN_ov88_0211d008
FUN_ov88_0211d008: ; 0x0211D008
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0211D050 ; =0x0211D080
	str r0, [r4, #0x14]
	ldr r0, _0211D054 ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #8]
	ldr r0, _0211D058 ; =0x0000EA3C
	str r1, [r4, #0x10]
	str r0, [r4, #0xc]
	add r0, r5, #0x4e0000
	str r0, [r4]
	add r0, r1, #0x840000
	str r0, [r4, #4]
	ldmfd sp!, {r3, r4, r5, pc}
_0211D050: .word ov88_0211D080
_0211D054: .word 0x00009CCD
_0211D058: .word 0x0000EA3C
	arm_func_end FUN_ov88_0211d008

	.section .sinit, 4
ov88_0211D05C:
	.word FUN_ov88_0211d008

	.data
	.global ov88_0211D080
ov88_0211D080:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D098
ov88_0211D098:
	.byte 0x77, 0x74, 0x64, 0x5F, 0x77, 0x30, 0x34, 0x2E
	.byte 0x70, 0x61, 0x63, 0x00
	.global ov88_0211D0A4
ov88_0211D0A4:
	.byte 0x77, 0x74, 0x64, 0x5F, 0x67, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x00
	.global ov88_0211D0B0
ov88_0211D0B0:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x65, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D0C0
ov88_0211D0C0:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D0D0
ov88_0211D0D0:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D0E0
ov88_0211D0E0:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x30, 0x31, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D0F0
ov88_0211D0F0:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x63, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D100
ov88_0211D100:
	.byte 0x77, 0x74, 0x64, 0x5F, 0x67, 0x30, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D110
ov88_0211D110:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x30, 0x31, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D120
ov88_0211D120:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x65, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D130
ov88_0211D130:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x63, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D140
ov88_0211D140:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x31, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov88_0211D150
ov88_0211D150:
	.byte 0x77, 0x67, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D168
ov88_0211D168:
	.word FUN_ov88_0211cf84
	.word FUN_ov88_0211cf70
	.word WirelessOpponentMenuUpdateKeys
	.word WirelessOpponentMenuUpdateTouch
	.word FUN_ov88_0211c9b4
	.word _ZN12CommonScreen8isPausedEv
	.word FUN_ov88_0211cba0
	.word FUN_ov88_0211cde4
	.word FUN_ov88_0211ce54
	.word WirelessOpponentMenuStartSync
	.word _ZN12CommonScreen15endWirelessSyncEv
	.word WirelessOpponentMenuIsReadyToReceive
	.word WirelessOpponentMenuUpdateSync
	.word WirelessOpponentMenuIsReadyToSend
	.word WirelessOpponentMenuFinishSync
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
	.word _ZN19CMainPlayScreenBase15clearPlayBgVramEv
	.word _ZN19CMainPlayScreenBase18updatePlayHudCycleEv
	.word _ZN19CMainPlayScreenBase11setPlayBgIdEh
	.word _ZN19CMainPlayScreenBase13setPlayModeIdEh
	.global gWirelessOpponentMenuFolder
gWirelessOpponentMenuFolder:
	.byte 0x47, 0x61, 0x6D, 0x65, 0x00, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuParticleLayout
gWirelessOpponentMenuParticleLayout:
	.byte 0x2F, 0x64, 0x61, 0x74
	.byte 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x66, 0x69, 0x65, 0x6C, 0x64
	.byte 0x2E, 0x53, 0x50, 0x4C, 0x00, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuTeamBadgeHeader
gWirelessOpponentMenuTeamBadgeHeader:
	.byte 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x67, 0x6D, 0x64
	.byte 0x6E, 0x5F, 0x73, 0x2E, 0x70, 0x6B, 0x68, 0x00
	.global gWirelessOpponentMenuTeamPortraitHeader
gWirelessOpponentMenuTeamPortraitHeader:
	.byte 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x70, 0x6F, 0x5F
	.byte 0x65, 0x2E, 0x70, 0x6B, 0x68, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuMenuHeader
gWirelessOpponentMenuMenuHeader:
	.byte 0x6D, 0x67, 0x75, 0x5F, 0x74, 0x75, 0x2E, 0x70
	.byte 0x6B, 0x68, 0x00, 0x00
	.global gWirelessOpponentMenuPlaySpritePath
gWirelessOpponentMenuPlaySpritePath:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x4D, 0x4D, 0x53, 0x57, 0x69, 0x63, 0x2E, 0x53, 0x50, 0x46, 0x5F, 0x00, 0x00
	.global gWirelessOpponentMenuSelectionPrompt
gWirelessOpponentMenuSelectionPrompt:
	.byte 0x5B, 0x91, 0xCE, 0x90, 0xED, 0x2F, 0x82, 0xBD, 0x82, 0xA2, 0x82, 0xB9, 0x82, 0xF1, 0x5D, 0x82
	.byte 0xB7, 0x82, 0xE9, 0x83, 0x60, 0x81, 0x5B, 0x83, 0x80, 0x82, 0xF0, 0x82, 0xA6, 0x82, 0xE7, 0x82
	.byte 0xF1, 0x82, 0xC5, 0x82, 0xA2, 0x82, 0xDC, 0x82, 0xB7, 0x81, 0x42, 0x0A, 0x82, 0xB5, 0x82, 0xCE
	.byte 0x82, 0xE7, 0x82, 0xAD, 0x82, 0xA8, 0x82, 0xDC, 0x82, 0xBF, 0x82, 0xAD, 0x82, 0xBE, 0x82, 0xB3
	.byte 0x82, 0xA2, 0x81, 0x45, 0x81, 0x45, 0x81, 0x45, 0x00, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuParticleData
gWirelessOpponentMenuParticleData:
	.byte 0x2F, 0x64, 0x61, 0x74
	.byte 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x66, 0x69, 0x65, 0x6C, 0x64
	.byte 0x2E, 0x53, 0x50, 0x44, 0x00, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuAlternateParticleData
gWirelessOpponentMenuAlternateParticleData:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A
	.byte 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x66, 0x69, 0x65, 0x6C, 0x64, 0x2E, 0x53, 0x50, 0x44
	.byte 0x00, 0x00, 0x00, 0x00
	.global gWirelessOpponentMenuMenuArchive
gWirelessOpponentMenuMenuArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x6D, 0x67, 0x75, 0x5F, 0x74, 0x75, 0x2E, 0x70
	.byte 0x6B, 0x62, 0x00, 0x00
	.global gWirelessOpponentMenuTeamBadgeArchive
gWirelessOpponentMenuTeamBadgeArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x67, 0x6D, 0x64, 0x6E, 0x5F, 0x73, 0x2E, 0x70
	.byte 0x6B, 0x62, 0x00, 0x00
	.global gWirelessOpponentMenuTeamPortraitArchive
gWirelessOpponentMenuTeamPortraitArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x70, 0x6F, 0x5F, 0x65, 0x2E, 0x70, 0x6B, 0x62
	.byte 0x00, 0x00, 0x00, 0x00
	.global ov88_0211D334
ov88_0211D334:
	.byte 0x82, 0xBD, 0x82, 0xA2, 0x82, 0xB9, 0x82, 0xF1, 0x82, 0xB7, 0x82, 0xE9
	.byte 0x83, 0x60, 0x81, 0x5B, 0x83, 0x80, 0x82, 0xF0, 0x0A, 0x82, 0xA6, 0x82, 0xE7, 0x82, 0xF1, 0x82
	.byte 0xC5, 0x82, 0xAD, 0x82, 0xBE, 0x82, 0xB3, 0x82, 0xA2, 0x81, 0x42, 0x00, 0x00, 0x00, 0x00, 0x00
