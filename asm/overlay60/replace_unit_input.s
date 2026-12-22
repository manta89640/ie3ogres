
	.include "/macros/function.inc"
	.include "/include/overlay60.inc"

.public _ZN26CMainMenuScreenReplaceUnit4initEv
.public _ZN26CMainMenuScreenReplaceUnit5closeEv
.public _ZN26CMainMenuScreenReplaceUnit6updateEi
.public _ZN26CMainMenuScreenReplaceUnit10updateLateEv
.public _ZN26CMainMenuScreenReplaceUnit9beginExitEii
.public _ZN26CMainMenuScreenReplaceUnit9setPromptEi
.public ReplaceUnitRefreshRosterCursor
.public ReplaceUnitMoveCursor
.public _ZN26CMainMenuScreenReplaceUnit12selectedUnitEv
.public _ZN26CMainMenuScreenReplaceUnit14selectedStatusEv

	.text
	arm_func_start FUN_ov60_0211e668
FUN_ov60_0211e668: ; 0x0211E668
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r2, _0211E7D8 ; =gSprAnimCtrl
	mov r6, r0
	ldr r0, [r2]
	mov r5, r1
	mov r4, #0
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, [r6, #0xc]
	cmp r0, #6
	addeq r0, r6, #0x3000
	ldreq r1, [r0, #0x368]
	cmpeq r1, #0
	ldreq r1, [r0, #0x1ac]
	cmpeq r1, #0
	ldreq r0, [r0, #0x3b8]
	cmpeq r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	mov r1, #0x24
	b _0211E6E4
_0211E6BC:
	mla r0, r4, r1, r6
	add r0, r0, #0x3000
	ldr r0, [r0, #0x2a4]
	cmp r0, #0
	addeq r0, r6, r4, lsl #3
	addeq r0, r0, #0x3000
	ldreq r0, [r0, #0x33c]
	cmpeq r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	add r4, r4, #1
_0211E6E4:
	cmp r4, #5
	blt _0211E6BC
	ldr r0, _0211E7DC ; =gKeysRepeated
	ldr r4, _0211E7E0 ; =gSprButtonCtrl
	ldrh r1, [r0]
	ldr r0, [r4]
	orr r1, r1, r5
	mov r1, r1, lsl #0x10
	mov r7, r1, lsr #0x10
	bl _ZN14CSprButtonCtrl6isBusyEv
	cmp r0, #1
	bne _0211E734
	ldr r0, [r4]
	add r0, r0, #0xf00
	ldrh r5, [r0, #0x38]
	cmp r5, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r1, #0
	mov r7, r5
	strh r1, [r0, #0x38]
_0211E734:
	tst r5, #1
	beq _0211E748
	mov r0, r6
	bl FUN_ov60_0211e7e4
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E748:
	tst r5, #2
	beq _0211E75C
	mov r0, r6
	bl FUN_ov60_0211e9f0
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E75C:
	tst r5, #0x400
	beq _0211E770
	mov r0, r6
	bl FUN_ov60_0211ec1c
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E770:
	tst r5, #0x200
	beq _0211E784
	mov r0, r6
	bl FUN_ov60_0211ec90
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E784:
	tst r5, #0x100
	beq _0211E798
	mov r0, r6
	bl FUN_ov60_0211ecf4
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E798:
	tst r5, #0x20
	beq _0211E7AC
	mov r0, r6
	bl FUN_ov60_0211ed58
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E7AC:
	tst r5, #0x10
	beq _0211E7C0
	mov r0, r6
	bl FUN_ov60_0211efb8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E7C0:
	tst r7, #0xc0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, r6
	mov r1, r7
	bl FUN_ov60_0211f214
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211E7D8: .word gSprAnimCtrl
_0211E7DC: .word gKeysRepeated
_0211E7E0: .word gSprButtonCtrl
	arm_func_end FUN_ov60_0211e668

	arm_func_start FUN_ov60_0211e7e4
FUN_ov60_0211e7e4: ; 0x0211E7E4
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, r0
	ldr r1, [r4, #0x10]
	mov r5, #1
	cmp r1, #5
	addls pc, pc, r1, lsl #2
	ldmfd sp!, {r3, r4, r5, pc}
_0211E800: ; jump table
	b _0211E818 ; case 0
	b _0211E8CC ; case 1
	b _0211E900 ; case 2
	b _0211E934 ; case 3
	b _0211E968 ; case 4
	b _0211E99C ; case 5
_0211E818:
	add r1, r4, #0x3000
	ldr r1, [r1, #0x364]
	cmp r1, #0
	bne _0211E8BC
	bl _ZN26CMainMenuScreenReplaceUnit14selectedStatusEv
	ldr r1, _0211E9E4 ; =0x000014A0
	tst r0, r1
	beq _0211E848
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E848:
	add r2, r4, #0x3000
	ldr r0, [r2, #0x19c]
	cmp r0, #0
	beq _0211E878
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, r5
	str r5, [r2, #0x33c]
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r4
	mov r1, r5
	bl FUN_ov60_0211f4e0
	ldmfd sp!, {r3, r4, r5, pc}
_0211E878:
	mov r0, r4
	bl _ZN26CMainMenuScreenReplaceUnit12selectedUnitEv
	cmp r0, #0
	beq _0211E8AC
	ldr r0, _0211E9E8 ; =gAudioPlayer
	add r2, r4, #0x3000
	mov r1, r5
	str r5, [r2, #0x33c]
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r4
	mov r1, r5
	bl FUN_ov60_0211f4e0
	ldmfd sp!, {r3, r4, r5, pc}
_0211E8AC:
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E8BC:
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E8CC:
	add r0, r4, #0x3000
	ldr r2, [r0, #0x2ac]
	mov r1, r5
	str r1, [r0, #0x344]
	cmp r2, #0
	bne _0211E8F4
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E8F4:
	ldr r0, _0211E9E8 ; =gAudioPlayer
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E900:
	add r0, r4, #0x3000
	ldr r2, [r0, #0x2d0]
	mov r1, r5
	str r1, [r0, #0x34c]
	cmp r2, #0
	bne _0211E928
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E928:
	ldr r0, _0211E9E8 ; =gAudioPlayer
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E934:
	add r0, r4, #0x3000
	ldr r2, [r0, #0x2f4]
	mov r1, r5
	str r1, [r0, #0x354]
	cmp r2, #0
	bne _0211E95C
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E95C:
	ldr r0, _0211E9E8 ; =gAudioPlayer
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E968:
	add r0, r4, #0x3000
	ldr r2, [r0, #0x318]
	mov r1, r5
	str r1, [r0, #0x35c]
	cmp r2, #0
	bne _0211E990
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E990:
	ldr r0, _0211E9E8 ; =gAudioPlayer
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E99C:
	mov r1, #0xb
	bl FUN_ov60_0211f4e0
	ldr r0, _0211E9E8 ; =gAudioPlayer
	mov r1, r5
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, _0211E9EC ; =0x020A0640
	ldrb r0, [r0, #0x87]
	cmp r0, #0
	bne _0211E9D0
	mov r0, r4
	mov r1, #0
	bl _ZN26CMainMenuScreenReplaceUnit9setPromptEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211E9D0:
	mov r1, #0x4d
	mov r0, r4
	mov r2, r1
	bl _ZN26CMainMenuScreenReplaceUnit9beginExitEii
	ldmfd sp!, {r3, r4, r5, pc}
_0211E9E4: .word 0x000014A0
_0211E9E8: .word gAudioPlayer
_0211E9EC: .word gGameData
	arm_func_end FUN_ov60_0211e7e4

	arm_func_start FUN_ov60_0211e9f0
FUN_ov60_0211e9f0: ; 0x0211E9F0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	mov r7, r0
	add r2, r7, #0x3000
	ldrb r1, [r2, #0x14c]
	mov r4, #4
	mov r5, #2
	cmp r1, #0
	mov r1, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r3, [r7, #0x10]
	cmp r3, #4
	addls pc, pc, r3, lsl #2
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EA24: ; jump table
	b _0211EA38 ; case 0
	b _0211EA80 ; case 1
	b _0211EAE4 ; case 2
	b _0211EB48 ; case 3
	b _0211EBAC ; case 4
_0211EA38:
	mov r1, r5
	bl FUN_ov60_0211f4e0
	ldr r0, _0211EC10 ; =gAudioPlayer
	mov r1, r4
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, _0211EC14 ; =0x020A0640
	ldrb r0, [r0, #0x87]
	cmp r0, #0
	bne _0211EA6C
	mov r0, r7
	mov r1, r5
	bl _ZN26CMainMenuScreenReplaceUnit9setPromptEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EA6C:
	mov r1, #0x4d
	mov r0, r7
	mov r2, r1
	bl _ZN26CMainMenuScreenReplaceUnit9beginExitEii
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EA80:
	mov r3, #0x98
	mov r0, #0x68
	str r3, [r2, #0x2b8]
	ldr r6, [r2, #0x268]
	str r1, [r2, #0x2ac]
	str r0, [r2, #0x2bc]
	mov r9, #1
	ldr r8, _0211EC18 ; =g3DPlaneCtrl
	str r9, [sp]
	ldr r0, [r8]
	mov r1, r6
	mov r2, r4
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r6
	mov r3, r5
	sub r2, r4, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r2, r7, #0x3000
	ldr r0, _0211EC10 ; =gAudioPlayer
	mov r1, r4
	str r9, [r2, #0x344]
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EAE4:
	mov r3, #0x98
	mov r0, #0x68
	str r3, [r2, #0x2dc]
	ldr r6, [r2, #0x26c]
	str r1, [r2, #0x2d0]
	str r0, [r2, #0x2e0]
	mov r9, #1
	ldr r8, _0211EC18 ; =g3DPlaneCtrl
	str r9, [sp]
	ldr r0, [r8]
	mov r1, r6
	mov r2, r4
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r6
	mov r3, r5
	sub r2, r4, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r2, r7, #0x3000
	ldr r0, _0211EC10 ; =gAudioPlayer
	mov r1, r4
	str r9, [r2, #0x34c]
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EB48:
	mov r3, #0x98
	mov r0, #0x68
	str r3, [r2, #0x300]
	ldr r6, [r2, #0x270]
	str r1, [r2, #0x2f4]
	str r0, [r2, #0x304]
	mov r9, #1
	ldr r8, _0211EC18 ; =g3DPlaneCtrl
	str r9, [sp]
	ldr r0, [r8]
	mov r1, r6
	mov r2, r4
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r6
	mov r3, r5
	sub r2, r4, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r2, r7, #0x3000
	ldr r0, _0211EC10 ; =gAudioPlayer
	mov r1, r4
	str r9, [r2, #0x354]
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EBAC:
	mov r3, #0x98
	mov r0, #0x68
	str r3, [r2, #0x324]
	ldr r6, [r2, #0x274]
	str r1, [r2, #0x318]
	str r0, [r2, #0x328]
	mov r9, #1
	ldr r8, _0211EC18 ; =g3DPlaneCtrl
	str r9, [sp]
	ldr r0, [r8]
	mov r1, r6
	mov r2, r4
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r6
	mov r3, r5
	sub r2, r4, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r2, r7, #0x3000
	ldr r0, _0211EC10 ; =gAudioPlayer
	mov r1, r4
	str r9, [r2, #0x35c]
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EC10: .word gAudioPlayer
_0211EC14: .word gGameData
_0211EC18: .word g3DPlaneCtrl
	arm_func_end FUN_ov60_0211e9f0

	arm_func_start FUN_ov60_0211ec1c
FUN_ov60_0211ec1c: ; 0x0211EC1C
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r1, r4, #0x3000
	ldr r2, [r1, #0x1ac]
	cmp r2, #0
	ldmnefd sp!, {r4, pc}
	ldr r1, [r1, #0x3b8]
	cmp r1, #0
	ldmgtfd sp!, {r4, pc}
	bl _ZN26CMainMenuScreenReplaceUnit12selectedUnitEv
	cmp r0, #0
	bne _0211EC5C
	ldr r0, _0211EC8C ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r4, pc}
_0211EC5C:
	ldr r0, [r4, #0x10]
	cmp r0, #0
	ldmnefd sp!, {r4, pc}
	ldr r0, _0211EC8C ; =gAudioPlayer
	add r2, r4, #0x3000
	mov r1, #1
	str r1, [r2, #0x1ac]
	bl _ZN11AudioPlayer10playEffectEi
	add r0, r4, #0x3000
	mov r1, #0x19
	str r1, [r0, #0x3b8]
	ldmfd sp!, {r4, pc}
_0211EC8C: .word gAudioPlayer
	arm_func_end FUN_ov60_0211ec1c

	arm_func_start FUN_ov60_0211ec90
FUN_ov60_0211ec90: ; 0x0211EC90
	stmfd sp!, {r3, r4, r5, lr}
	ldr r1, [r0, #0x10]
	cmp r1, #0
	ldmnefd sp!, {r3, r4, r5, pc}
	add r12, r0, #0x3000
	ldr r1, [r12, #0x1b4]
	mov r4, #1
	add lr, r1, #0xc
	ldr r3, _0211ECEC ; =0x4EC4EC4F
	mov r1, lr, lsr #0x1f
	smull r2, r5, r3, lr
	add r5, r1, r5, asr #2
	mov r3, #0xd
	smull r1, r2, r3, r5
	sub r5, lr, r1
	mov r1, #3
	str r5, [r12, #0x1b4]
	str r4, [r12, #0x368]
	bl FUN_ov60_0211f4e0
	ldr r0, _0211ECF0 ; =gAudioPlayer
	mov r1, r4
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211ECEC: .word 0x4EC4EC4F
_0211ECF0: .word gAudioPlayer
	arm_func_end FUN_ov60_0211ec90

	arm_func_start FUN_ov60_0211ecf4
FUN_ov60_0211ecf4: ; 0x0211ECF4
	stmfd sp!, {r3, r4, r5, lr}
	ldr r1, [r0, #0x10]
	cmp r1, #0
	ldmnefd sp!, {r3, r4, r5, pc}
	add r12, r0, #0x3000
	ldr r1, [r12, #0x1b4]
	mov r4, #1
	add lr, r1, #1
	ldr r3, _0211ED50 ; =0x4EC4EC4F
	mov r1, lr, lsr #0x1f
	smull r2, r5, r3, lr
	add r5, r1, r5, asr #2
	mov r3, #0xd
	smull r1, r2, r3, r5
	sub r5, lr, r1
	mov r1, #4
	str r5, [r12, #0x1b4]
	str r4, [r12, #0x368]
	bl FUN_ov60_0211f4e0
	ldr r0, _0211ED54 ; =gAudioPlayer
	mov r1, r4
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, pc}
_0211ED50: .word 0x4EC4EC4F
_0211ED54: .word gAudioPlayer
	arm_func_end FUN_ov60_0211ecf4

	arm_func_start FUN_ov60_0211ed58
FUN_ov60_0211ed58: ; 0x0211ED58
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #4
	mov r6, r0
	ldr r0, [r6, #0x10]
	ldr r7, _0211EFAC ; =g3DPlaneCtrl
	mov r5, #2
	cmp r0, #4
	mov r4, #1
	addls pc, pc, r0, lsl #2
	b _0211EFA4
_0211ED80: ; jump table
	b _0211ED94 ; case 0
	b _0211EE2C ; case 1
	b _0211EE8C ; case 2
	b _0211EEEC ; case 3
	b _0211EF4C ; case 4
_0211ED94:
	add r0, r6, #0x3000
	ldr r1, [r0, #0x364]
	cmp r1, #1
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r1, [r0, #0x248]
	ldr r0, [r7]
	mov r3, r5
	mov r2, #6
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r0, r6, #0x3000
	ldr r1, [r0, #0x264]
	str r4, [r0, #0x364]
	str r4, [sp]
	ldr r0, [r7]
	mov r2, r4
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	mov r0, r6
	mov r1, r4
	mov r2, r5
	mov r3, r5
	str r4, [sp]
	bl FUN_ov60_0211f4f8
	ldr r0, _0211EFB0 ; =0x020A0640
	ldrb r0, [r0, #0x87]
	cmp r0, #0
	beq _0211EE0C
	mov r0, r6
	bl ReplaceUnitRefreshRosterCursor
_0211EE0C:
	ldr r0, _0211EFB4 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	add r0, r6, #0x3000
	mov r1, #0xa
	str r1, [r0, #0x3b8]
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211EE2C:
	add r0, r6, #0x3000
	mov r2, #0x38
	mov r1, #0x68
	ldr r6, [r0, #0x268]
	str r1, [r0, #0x2bc]
	str r4, [r0, #0x2ac]
	str r2, [r0, #0x2b8]
	str r4, [sp]
	mov r8, #3
	ldr r0, [r7]
	mov r1, r6
	mov r2, r8
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r7]
	mov r1, r6
	mov r3, r5
	add r2, r8, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211EFB4 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211EE8C:
	add r0, r6, #0x3000
	mov r2, #0x38
	mov r1, #0x68
	ldr r6, [r0, #0x26c]
	str r1, [r0, #0x2e0]
	str r4, [r0, #0x2d0]
	str r2, [r0, #0x2dc]
	str r4, [sp]
	mov r8, #3
	ldr r0, [r7]
	mov r1, r6
	mov r2, r8
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r7]
	mov r1, r6
	mov r3, r5
	add r2, r8, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211EFB4 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211EEEC:
	add r0, r6, #0x3000
	mov r2, #0x38
	mov r1, #0x68
	ldr r6, [r0, #0x270]
	str r1, [r0, #0x304]
	str r4, [r0, #0x2f4]
	str r2, [r0, #0x300]
	str r4, [sp]
	mov r8, #3
	ldr r0, [r7]
	mov r1, r6
	mov r2, r8
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r7]
	mov r1, r6
	mov r3, r5
	add r2, r8, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211EFB4 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211EF4C:
	add r0, r6, #0x3000
	mov r2, #0x38
	mov r1, #0x68
	ldr r6, [r0, #0x274]
	str r1, [r0, #0x328]
	str r4, [r0, #0x318]
	str r2, [r0, #0x324]
	str r4, [sp]
	mov r8, #3
	ldr r0, [r7]
	mov r1, r6
	mov r2, r8
	mov r3, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r7]
	mov r1, r6
	mov r3, r5
	add r2, r8, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211EFB4 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
_0211EFA4:
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211EFAC: .word g3DPlaneCtrl
_0211EFB0: .word gGameData
_0211EFB4: .word gAudioPlayer
	arm_func_end FUN_ov60_0211ed58

	arm_func_start FUN_ov60_0211efb8
FUN_ov60_0211efb8: ; 0x0211EFB8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	mov r7, r0
	ldr r0, [r7, #0x10]
	ldr r8, _0211F204 ; =g3DPlaneCtrl
	mov r4, #2
	cmp r0, #4
	mov r5, #1
	mov r6, #0
	addls pc, pc, r0, lsl #2
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211EFE0: ; jump table
	b _0211EFF4 ; case 0
	b _0211F094 ; case 1
	b _0211F0F0 ; case 2
	b _0211F14C ; case 3
	b _0211F1A8 ; case 4
_0211EFF4:
	add r0, r7, #0x3000
	ldr r1, [r0, #0x364]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r1, [r0, #0x264]
	ldr r0, [r8]
	mov r2, r5
	mov r3, r4
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r0, r7, #0x3000
	ldr r1, [r0, #0x248]
	str r6, [r0, #0x364]
	str r5, [sp]
	ldr r0, [r8]
	mov r3, r4
	mov r2, #6
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	mov r0, r7
	mov r1, r5
	mov r2, r6
	mov r3, r5
	str r5, [sp]
	bl FUN_ov60_0211f4f8
	mov r0, r7
	bl ReplaceUnitRefreshChoiceButtons
	ldr r0, _0211F208 ; =0x020A0640
	ldrb r0, [r0, #0x87]
	cmp r0, #0
	beq _0211F070
	mov r0, r7
	bl ReplaceUnitRefreshRosterCursor
_0211F070:
	ldr r0, _0211F20C ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, _0211F210 ; =gUnitMan
	bl _Z20SetActiveUnitManagerP8CUnitMan
	add r0, r7, #0x3000
	mov r1, #0xa
	str r1, [r0, #0x3b8]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211F094:
	add r0, r7, #0x3000
	mov r2, #0x98
	mov r1, #0x68
	ldr r7, [r0, #0x268]
	str r1, [r0, #0x2bc]
	str r6, [r0, #0x2ac]
	str r2, [r0, #0x2b8]
	str r5, [sp]
	mov r9, #4
	ldr r0, [r8]
	mov r1, r7
	mov r2, r9
	mov r3, r4
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r7
	mov r3, r4
	sub r2, r9, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211F20C ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211F0F0:
	add r0, r7, #0x3000
	mov r2, #0x98
	mov r1, #0x68
	ldr r7, [r0, #0x26c]
	str r1, [r0, #0x2e0]
	str r6, [r0, #0x2d0]
	str r2, [r0, #0x2dc]
	str r5, [sp]
	mov r9, #4
	ldr r0, [r8]
	mov r1, r7
	mov r2, r9
	mov r3, r4
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r7
	mov r3, r4
	sub r2, r9, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211F20C ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211F14C:
	add r0, r7, #0x3000
	mov r2, #0x98
	mov r1, #0x68
	ldr r7, [r0, #0x270]
	str r1, [r0, #0x304]
	str r6, [r0, #0x2f4]
	str r2, [r0, #0x300]
	str r5, [sp]
	mov r9, #4
	ldr r0, [r8]
	mov r1, r7
	mov r2, r9
	mov r3, r4
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r7
	mov r3, r4
	sub r2, r9, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211F20C ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211F1A8:
	add r0, r7, #0x3000
	mov r2, #0x98
	mov r1, #0x68
	ldr r7, [r0, #0x274]
	str r1, [r0, #0x328]
	str r6, [r0, #0x318]
	str r2, [r0, #0x324]
	str r5, [sp]
	mov r9, #4
	ldr r0, [r8]
	mov r1, r7
	mov r2, r9
	mov r3, r4
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r8]
	mov r1, r7
	mov r3, r4
	sub r2, r9, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _0211F20C ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211F204: .word g3DPlaneCtrl
_0211F208: .word gGameData
_0211F20C: .word gAudioPlayer
_0211F210: .word gUnitMan
	arm_func_end FUN_ov60_0211efb8

	arm_func_start FUN_ov60_0211f214
FUN_ov60_0211f214: ; 0x0211F214
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xc
	mov r6, r0
	ldr r5, [r6, #0x10]
	cmp r5, #0
	addeq r0, r6, #0x3000
	ldreq r0, [r0, #0x364]
	cmpeq r0, #0
	addne sp, sp, #0xc
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, pc}
	mvn r4, #0
	tst r1, #0x40
	movne r4, #0
	bne _0211F254
	tst r1, #0x80
	movne r4, #1
_0211F254:
	cmp r4, #0
	addlt sp, sp, #0xc
	ldmltfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	mov r0, #0x24
	mla r1, r5, r0, r6
	ldr r0, _0211F300 ; =0x0211F8D0
	add r2, sp, #4
	ldr r12, [r0]
	ldr r3, [r0, #4]
	add r0, r1, #0x3000
	ldr r1, _0211F304 ; =0x0211F8C4
	str r12, [sp, #4]
	str r3, [sp, #8]
	add r2, r2, r5, lsl #3
	ldr r7, [r0, #0x288]
	ldr r0, [r2, r4, lsl #2]
	ldr r1, [r1]
	add r0, r7, r0
	bl _s32_div_f
	mov r8, r1
	cmp r5, #0
	bne _0211F2D8
	cmp r4, #0
	cmpeq r7, #0
	bne _0211F2C4
	mov r0, r6
	bl FUN_ov60_0211ec90
	b _0211F2D8
_0211F2C4:
	cmp r4, #1
	cmpeq r7, #7
	bne _0211F2D8
	mov r0, r6
	bl FUN_ov60_0211ecf4
_0211F2D8:
	mov r0, r6
	mov r1, r5
	mov r2, r8
	mov r3, #1
	bl ReplaceUnitMoveCursor
	add r0, r6, #0x3000
	mov r1, #0xa
	str r1, [r0, #0x3b8]
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211F300: .word ov60_0211F8D0
_0211F304: .word ov60_0211F8C4
	arm_func_end FUN_ov60_0211f214

	arm_func_start ReplaceUnitCreateChoicePlanes
ReplaceUnitCreateChoicePlanes: ; 0x0211F308
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	ldr r4, _0211F4D4 ; =g3DPlaneCtrl
	mov r10, r0
	ldr r0, [r4]
	mov r9, r1
	mov r11, #1
	mov r8, r2
	mov r1, #2
	mov r2, r11
	mov r7, r3
	mov r5, #0
	mov r6, #0x64
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r10, r9, lsl #2
	add r2, r10, r8, lsl #2
	add r1, r1, #0x3000
	str r0, [r1, #0x248]
	add r1, r2, #0x3000
	ldr r1, [r1, #0x1dc]
	mov r8, r0
	and r3, r1, #0xff
	ldr r0, [r4]
	mov r1, r8
	mov r2, r11
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r5, [sp]
	ldr r0, [r4]
	mov r1, r8
	mov r2, r11
	mov r3, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldr r0, [sp, #0x34]
	ldr r3, [sp, #0x30]
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	mov r3, r3, lsl #0x10
	ldr r0, [r4]
	mov r1, r8
	mov r2, r11
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r3, [sp, #0x3c]
	ldr r0, [r4]
	mov r3, r3, lsl #0x10
	mov r1, r8
	mov r2, r11
	mov r3, r3, lsr #0x10
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	str r11, [sp]
	ldr r0, [r4]
	mov r3, #2
	mov r2, r11
	mov r1, r8
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [sp, #0x38]
	ldr r1, [sp, #0x38]
	cmp r0, #6
	cmpne r0, #7
	cmpne r0, #0xb
	mov r2, r1, lsl #0x10
	mov r4, #1
	ldreq r6, _0211F4D8 ; =0x00000262
	ldr r0, _0211F4DC ; =gSprButtonCtrl
	stmia sp, {r4, r6}
	ldr r0, [r0]
	mov r1, r4
	mov r3, r8
	mov r2, r2, lsr #0x10
	bl FUN_ov16_0210fc74
	movs r6, r0
	addeq sp, sp, #8
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r5, #0
	strb r5, [r6, #0x10]
	ldrb r0, [sp, #0x40]
	strb r5, [r6, #0xf]
	strh r5, [r6, #0xc]
	strb r5, [r6, #0x11]
	cmp r0, #1
	bne _0211F4A0
	mov r1, r5
	mov r2, r4
	mov r3, r5
	add r0, r6, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r5
	mov r2, r7
	mov r3, r5
	add r0, r6, #0x3a
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r1, r5
	mov r2, r4
	mov r3, r5
	add r0, r6, #0x3e
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r2, r7, #1
	add r0, r6, #0x3e
	mov r1, r5
	mov r3, r5
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
_0211F4A0:
	ldr r0, [sp, #0x38]
	cmp r0, #9
	addne sp, sp, #8
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r4, #0x10
	mov r0, r6
	mov r1, #0xa0
	mov r2, #0
	mov r3, #0x60
	str r4, [sp]
	bl _ZN7SButton9setBoundsEiiii
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211F4D4: .word g3DPlaneCtrl
_0211F4D8: .word 0x00000262
_0211F4DC: .word gSprButtonCtrl
	arm_func_end ReplaceUnitCreateChoicePlanes

	arm_func_start FUN_ov60_0211f4e0
FUN_ov60_0211f4e0: ; 0x0211F4E0
	ldr r0, _0211F4F0 ; =gSprButtonCtrl
	ldr r12, _0211F4F4 ; = _ZN14CSprButtonCtrl11pressButtonEt
	ldr r0, [r0]
	bx r12
_0211F4F0: .word gSprButtonCtrl
_0211F4F4: .word _ZN14CSprButtonCtrl11pressButtonEt
	arm_func_end FUN_ov60_0211f4e0

	arm_func_start FUN_ov60_0211f4f8
FUN_ov60_0211f4f8: ; 0x0211F4F8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	ldr r4, [sp, #0x20]
	ldr r5, _0211F5AC ; =gSprButtonCtrl
	mov r9, r0
	ldr r0, [r5]
	mov r4, r4, lsl #0x10
	mov r8, r1
	mov r1, r4, lsr #0x10
	mov r7, r2
	mov r6, r3
	mov r5, #0
	bl _ZN14CSprButtonCtrl10findButtonEt
	movs r4, r0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	add r1, r9, r8, lsl #2
	ldr r0, _0211F5B0 ; =g3DPlaneCtrl
	str r5, [sp]
	add r1, r1, #0x3000
	mov r8, #1
	ldr r0, [r0]
	ldr r1, [r1, #0x248]
	mov r2, r8
	mov r3, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r1, r5
	mov r2, r8
	mov r3, r5
	add r0, r4, #0x3a
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r5
	mov r2, r7
	add r0, r4, #0x3a
	mov r3, r5
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r2, r8
	add r0, r4, #0x3e
	mov r1, r5
	mov r3, r5
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r4, #0x3e
	mov r2, r6
	mov r1, r5
	mov r3, r5
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211F5AC: .word gSprButtonCtrl
_0211F5B0: .word g3DPlaneCtrl
	arm_func_end FUN_ov60_0211f4f8

	arm_func_start ReplaceUnitRefreshChoiceButtons
ReplaceUnitRefreshChoiceButtons: ; 0x0211F5B4
	stmfd sp!, {r3, lr}
	add r1, r0, #0x3000
	ldr r2, [r1, #0x140]
	ldr r3, [r1, #0x288]
	ldr r1, [r1, #0x1b4]
	cmp r2, #0x64
	add r1, r3, r1, lsl #3
	ldmltfd sp!, {r3, pc}
	cmp r1, #0x64
	mov r1, #1
	blt _0211F5F4
	mov r2, #2
	mov r3, r2
	str r1, [sp]
	bl FUN_ov60_0211f4f8
	ldmfd sp!, {r3, pc}
_0211F5F4:
	mov r3, r1
	mov r2, #0
	str r1, [sp]
	bl FUN_ov60_0211f4f8
	ldmfd sp!, {r3, pc}
	arm_func_end ReplaceUnitRefreshChoiceButtons

	arm_func_start FUN_ov60_0211f608
FUN_ov60_0211f608: ; 0x0211F608
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r2, _0211F748 ; =gSprAnimCtrl
	mov r6, r0
	ldr r0, [r2]
	mov r5, r1
	mov r4, #0
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, [r6, #0xc]
	cmp r0, #6
	addeq r0, r6, #0x3000
	ldreq r1, [r0, #0x368]
	cmpeq r1, #0
	ldreq r1, [r0, #0x1ac]
	cmpeq r1, #0
	ldreq r0, [r0, #0x3b8]
	cmpeq r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	mov r1, #0x24
	b _0211F684
_0211F65C:
	mla r0, r4, r1, r6
	add r0, r0, #0x3000
	ldr r0, [r0, #0x2a4]
	cmp r0, #0
	addeq r0, r6, r4, lsl #3
	addeq r0, r0, #0x3000
	ldreq r0, [r0, #0x33c]
	cmpeq r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	add r4, r4, #1
_0211F684:
	cmp r4, #5
	blt _0211F65C
	ldr r4, _0211F74C ; =gSprButtonCtrl
	mov r7, #1
	ldr r0, [r4]
	mov r1, r5
	mov r2, r7
	bl _ZN14CSprButtonCtrl11handleTouchEP6TPDatai
	cmp r0, #5
	addls pc, pc, r0, lsl #2
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F6B0: ; jump table
	ldmfd sp!, {r3, r4, r5, r6, r7, pc} ; case 0
	b _0211F6C8 ; case 1
	b _0211F6F8 ; case 2
	b _0211F710 ; case 3
	b _0211F72C ; case 4
	b _0211F6E0 ; case 5
_0211F6C8:
	ldr r0, [r4]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	bl FUN_ov60_0211f750
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F6E0:
	ldr r0, [r4]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	bl FUN_ov60_0211f810
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F6F8:
	ldr r0, [r4]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	bl FUN_ov60_0211f814
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F710:
	ldr r0, [r4]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	mov r2, #0
	bl FUN_ov60_0211f87c
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F72C:
	ldr r0, [r4]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	mov r2, r7
	bl FUN_ov60_0211f87c
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F748: .word gSprAnimCtrl
_0211F74C: .word gSprButtonCtrl
	arm_func_end FUN_ov60_0211f608

	arm_func_start FUN_ov60_0211f750
FUN_ov60_0211f750: ; 0x0211F750
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	mov r6, r1
	add r1, r7, #0x3000
	cmp r6, #5
	str r6, [r1, #0x3b4]
	sub r4, r6, #0xc
	ldr r5, [r1, #0x288]
	cmpne r6, #6
	beq _0211F784
	cmp r6, #7
	beq _0211F790
	b _0211F794
_0211F784:
	mov r0, r7
	bl FUN_ov60_0211ed58
	b _0211F794
_0211F790:
	bl FUN_ov60_0211efb8
_0211F794:
	cmp r6, #0xc
	ldmltfd sp!, {r3, r4, r5, r6, r7, pc}
	cmp r6, #0x13
	ldmgtfd sp!, {r3, r4, r5, r6, r7, pc}
	add r0, r7, #0x3000
	ldr r0, [r0, #0x364]
	cmp r0, #0
	bne _0211F7DC
	cmp r5, r4
	mov r0, r7
	bne _0211F7C8
	bl FUN_ov60_0211e7e4
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F7C8:
	mov r2, r4
	mov r1, #0
	mov r3, #1
	bl ReplaceUnitMoveCursor
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F7DC:
	mov r0, r7
	bl FUN_ov60_0211efb8
	mov r0, r7
	mov r2, r4
	mov r1, #0
	mov r3, #1
	bl ReplaceUnitMoveCursor
	add r0, r7, #0x3000
	ldr r2, [r0, #0x294]
	ldr r1, [r0, #0x298]
	str r2, [r0, #0x28c]
	str r1, [r0, #0x290]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov60_0211f750

	arm_func_start FUN_ov60_0211f810
FUN_ov60_0211f810: ; 0x0211F810
	bx lr
	arm_func_end FUN_ov60_0211f810

	arm_func_start FUN_ov60_0211f814
FUN_ov60_0211f814: ; 0x0211F814
	stmfd sp!, {r3, lr}
	cmp r1, #0xb
	addls pc, pc, r1, lsl #2
	ldmfd sp!, {r3, pc}
_0211F824: ; jump table
	ldmfd sp!, {r3, pc} ; case 0
	b _0211F854 ; case 1
	b _0211F85C ; case 2
	b _0211F86C ; case 3
	b _0211F874 ; case 4
	ldmfd sp!, {r3, pc} ; case 5
	b _0211F854 ; case 6
	b _0211F854 ; case 7
	ldmfd sp!, {r3, pc} ; case 8
	b _0211F864 ; case 9
	b _0211F864 ; case 10
	b _0211F854 ; case 11
_0211F854:
	bl FUN_ov60_0211e7e4
	ldmfd sp!, {r3, pc}
_0211F85C:
	bl FUN_ov60_0211e9f0
	ldmfd sp!, {r3, pc}
_0211F864:
	bl FUN_ov60_0211ec1c
	ldmfd sp!, {r3, pc}
_0211F86C:
	bl FUN_ov60_0211ec90
	ldmfd sp!, {r3, pc}
_0211F874:
	bl FUN_ov60_0211ecf4
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov60_0211f814

	arm_func_start FUN_ov60_0211f87c
FUN_ov60_0211f87c: ; 0x0211F87C
	bx lr
	arm_func_end FUN_ov60_0211f87c

	arm_func_start FUN_ov60_0211f880
FUN_ov60_0211f880: ; 0x0211F880
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r0, r4, #0x33c0
	bl _ZN8CUnitManD1Ev
	mov r0, r4
	bl _ZdlPv
	mov r0, r4
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov60_0211f880

	arm_func_start FUN_ov60_0211f8a0
FUN_ov60_0211f8a0: ; 0x0211F8A0
	stmfd sp!, {r4, lr}
	mov r4, r0
	add r0, r4, #0x33c0
	bl _ZN8CUnitManD1Ev
	mov r0, r4
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov60_0211f8a0

	.rodata
	.global gReplaceUnitCursorStartX
gReplaceUnitCursorStartX:
	.byte 0x80, 0x00, 0x00, 0x00
	.global gReplaceUnitCursorEndX
gReplaceUnitCursorEndX:
	.byte 0x80, 0x00, 0x00, 0x00
	.global gReplaceUnitCursorMoveFrames
gReplaceUnitCursorMoveFrames:
	.byte 0x06, 0x00, 0x00, 0x00
	.global ov60_0211F8C4
ov60_0211F8C4:
	.byte 0x08, 0x00, 0x00, 0x00
	.global gReplaceUnitCursorGraphicIndices
gReplaceUnitCursorGraphicIndices:
	.byte 0x02, 0x00, 0x00, 0x00, 0x09, 0x00, 0x00, 0x00
	.global ov60_0211F8D0
ov60_0211F8D0:
	.byte 0x07, 0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00
	.global gReplaceUnitChoiceGraphics
gReplaceUnitChoiceGraphics:
	.byte 0x02, 0x00, 0x00, 0x00, 0x03, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00
	.global gReplaceUnitChoiceParts
gReplaceUnitChoiceParts:
	.byte 0x07, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gReplaceUnitAddMemberMessage
gReplaceUnitAddMemberMessage:
	.byte 0x82, 0xA0, 0x82, 0xBD
	.byte 0x82, 0xE7, 0x82, 0xB5, 0x82, 0xA2, 0x82, 0xC8, 0x82, 0xA9, 0x82, 0xDC, 0x82, 0xF0, 0x0A, 0x83
	.byte 0x81, 0x83, 0x93, 0x83, 0x6F, 0x81, 0x5B, 0x82, 0xC9, 0x82, 0xC2, 0x82, 0xA2, 0x82, 0xA9, 0x82
	.byte 0xB5, 0x82, 0xC4, 0x82, 0xAD, 0x82, 0xBE, 0x82, 0xB3, 0x82, 0xA2, 0x81, 0x42, 0x00, 0x00, 0x00
	.global gReplaceUnitRosterSprites
gReplaceUnitRosterSprites:
	.word ov60_0211FD98
	.byte 0x00, 0x00, 0x00, 0x00
	.word ov60_0211FE28
	.byte 0x01, 0x00, 0x00, 0x00
	.word ov60_0211FE68
	.byte 0x02, 0x00, 0x00, 0x00
	.word ov60_0211FEB8
	.byte 0x03, 0x00, 0x00, 0x00
	.word ov60_0211FF08
	.byte 0x04, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x05, 0x00, 0x00, 0x00
	.word ov60_0211FF28
	.byte 0x06, 0x00, 0x00, 0x00
	.word ov60_0211FF68
	.byte 0x07, 0x00, 0x00, 0x00
	.word ov60_02120038
	.byte 0x08, 0x00, 0x00, 0x00
	.word ov60_0211FD18
	.byte 0x09, 0x00, 0x00, 0x00
	.word ov60_0211FC38
	.byte 0x0A, 0x00, 0x00, 0x00
	.word ov60_0211FCF8
	.byte 0x0B, 0x00, 0x00, 0x00
	.word ov60_0211FC58
	.byte 0x0C, 0x00, 0x00, 0x00
	.word ov60_0211FCD8
	.byte 0x0D, 0x00, 0x00, 0x00
	.word ov60_0211FC68
	.byte 0x0E, 0x00, 0x00, 0x00
	.word ov60_0211FCB8
	.byte 0x0F, 0x00, 0x00, 0x00
	.word ov60_0211FC88
	.byte 0x10, 0x00, 0x00, 0x00
	.word ov60_0211FD28
	.byte 0x11, 0x00, 0x00, 0x00
	.word ov60_0211FD48
	.byte 0x12, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x13, 0x00, 0x00, 0x00
	.word ov60_0211FD58
	.byte 0x14, 0x00, 0x00, 0x00
	.word ov60_0211FD78
	.byte 0x15, 0x00, 0x00, 0x00
	.word ov60_0211FE38
	.byte 0x16, 0x00, 0x00, 0x00
	.word ov60_0211FEE8
	.byte 0x17, 0x00, 0x00, 0x00
	.word ov60_0211FF38
	.byte 0x18, 0x00, 0x00, 0x00
	.word ov60_021200A8
	.byte 0x19, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gReplaceUnitConfirmSprites
gReplaceUnitConfirmSprites:
	.word ov60_0211FD88
	.byte 0x00, 0x00, 0x00, 0x00
	.word ov60_021200B8
	.byte 0x01, 0x00, 0x00, 0x00
	.word ov60_0211FC98
	.byte 0x02, 0x00, 0x00, 0x00
	.word ov60_021200D8
	.byte 0x03, 0x00, 0x00, 0x00
	.word ov60_021200C8
	.byte 0x04, 0x00, 0x00, 0x00
	.word ov60_021200F8
	.byte 0x05, 0x00, 0x00, 0x00
	.word ov60_0211FD38
	.byte 0x06, 0x00, 0x00, 0x00
	.word ov60_02120098
	.byte 0x07, 0x00, 0x00, 0x00
	.word ov60_02120088
	.byte 0x08, 0x00, 0x00, 0x00
	.word ov60_02120078
	.byte 0x09, 0x00, 0x00, 0x00
	.word ov60_02120068
	.byte 0x0A, 0x00, 0x00, 0x00
	.word ov60_02120058
	.byte 0x0B, 0x00, 0x00, 0x00
	.word ov60_02120048
	.byte 0x0C, 0x00, 0x00, 0x00
	.word ov60_0211FDA8
	.byte 0x0D, 0x00, 0x00, 0x00
	.word ov60_0211FD68
	.byte 0x0E, 0x00, 0x00, 0x00
	.word ov60_02120018
	.byte 0x0F, 0x00, 0x00, 0x00
	.word ov60_02120008
	.byte 0x10, 0x00, 0x00, 0x00
	.word ov60_0211FFF8
	.byte 0x11, 0x00, 0x00, 0x00
	.word ov60_0211FFE8
	.byte 0x12, 0x00, 0x00, 0x00
	.word ov60_0211FFD8
	.byte 0x13, 0x00, 0x00, 0x00
	.word ov60_0211FFC8
	.byte 0x14, 0x00, 0x00, 0x00
	.word ov60_0211FFB8
	.byte 0x15, 0x00, 0x00, 0x00
	.word ov60_0211FEA8
	.byte 0x16, 0x00, 0x00, 0x00
	.word ov60_0211FF98
	.byte 0x17, 0x00, 0x00, 0x00
	.word ov60_0211FF88
	.byte 0x18, 0x00, 0x00, 0x00
	.word ov60_0211FF78
	.byte 0x19, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gReplaceUnitAlternateConfirmSprites
gReplaceUnitAlternateConfirmSprites:
	.word ov60_0211FF48
	.byte 0x00, 0x00, 0x00, 0x00
	.word ov60_0211FF58
	.byte 0x01, 0x00, 0x00, 0x00
	.word ov60_0211FFA8
	.byte 0x02, 0x00, 0x00, 0x00
	.word ov60_02120028
	.byte 0x03, 0x00, 0x00, 0x00
	.word ov60_0211FF18
	.byte 0x04, 0x00, 0x00, 0x00
	.word ov60_021200E8
	.byte 0x05, 0x00, 0x00, 0x00
	.word ov60_0211FEF8
	.byte 0x06, 0x00, 0x00, 0x00
	.word ov60_0211FD08
	.byte 0x07, 0x00, 0x00, 0x00
	.word ov60_0211FED8
	.byte 0x08, 0x00, 0x00, 0x00
	.word ov60_0211FEC8
	.byte 0x09, 0x00, 0x00, 0x00
	.word ov60_0211FCE8
	.byte 0x0A, 0x00, 0x00, 0x00
	.word ov60_0211FC48
	.byte 0x0B, 0x00, 0x00, 0x00
	.word ov60_0211FE98
	.byte 0x0C, 0x00, 0x00, 0x00
	.word ov60_0211FE88
	.byte 0x0D, 0x00, 0x00, 0x00
	.word ov60_0211FE78
	.byte 0x0E, 0x00, 0x00, 0x00
	.word ov60_0211FCC8
	.byte 0x0F, 0x00, 0x00, 0x00
	.word ov60_0211FE58
	.byte 0x10, 0x00, 0x00, 0x00
	.word ov60_0211FE48
	.byte 0x11, 0x00, 0x00, 0x00
	.word ov60_0211FCA8
	.byte 0x12, 0x00, 0x00, 0x00
	.word ov60_0211FC78
	.byte 0x13, 0x00, 0x00, 0x00
	.word ov60_0211FE18
	.byte 0x14, 0x00, 0x00, 0x00
	.word ov60_0211FE08
	.byte 0x15, 0x00, 0x00, 0x00
	.word ov60_0211FDF8
	.byte 0x16, 0x00, 0x00, 0x00
	.word ov60_0211FDE8
	.byte 0x17, 0x00, 0x00, 0x00
	.word ov60_0211FDD8
	.byte 0x18, 0x00, 0x00, 0x00
	.word ov60_0211FDC8
	.byte 0x19, 0x00, 0x00, 0x00
	.word ov60_0211FDB8
	.byte 0x1A, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00

	.section .init, 4
	arm_func_start FUN_ov60_0211fbc0
FUN_ov60_0211fbc0: ; 0x0211FBC0
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _0211FC08 ; =0x0211FC20
	str r0, [r4]
	ldr r0, _0211FC0C ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #8]
	ldr r0, _0211FC10 ; =0x0000EA3C
	str r1, [r4, #0x10]
	str r0, [r4, #0x14]
	add r0, r5, #0x4e0000
	str r0, [r4, #4]
	add r0, r1, #0x840000
	str r0, [r4, #0xc]
	ldmfd sp!, {r3, r4, r5, pc}
_0211FC08: .word ov60_0211FC20
_0211FC0C: .word 0x00009CCD
_0211FC10: .word 0x0000EA3C
	arm_func_end FUN_ov60_0211fbc0

	.section .sinit, 4
ov60_0211FC14:
	.word FUN_ov60_0211fbc0

	.data
	.global ov60_0211FC20
ov60_0211FC20:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov60_0211FC38
ov60_0211FC38:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FC48
ov60_0211FC48:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FC58
ov60_0211FC58:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FC68
ov60_0211FC68:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FC78
ov60_0211FC78:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x74, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FC88
ov60_0211FC88:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FC98
ov60_0211FC98:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FCA8
ov60_0211FCA8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FCB8
ov60_0211FCB8:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FCC8
ov60_0211FCC8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FCD8
ov60_0211FCD8:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FCE8
ov60_0211FCE8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FCF8
ov60_0211FCF8:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD08
ov60_0211FD08:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x63, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD18
ov60_0211FD18:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD28
ov60_0211FD28:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD38
ov60_0211FD38:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x63, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD48
ov60_0211FD48:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD58
ov60_0211FD58:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x77, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD68
ov60_0211FD68:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD78
ov60_0211FD78:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD88
ov60_0211FD88:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FD98
ov60_0211FD98:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FDA8
ov60_0211FDA8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FDB8
ov60_0211FDB8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x32, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FDC8
ov60_0211FDC8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x32, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FDD8
ov60_0211FDD8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FDE8
ov60_0211FDE8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FDF8
ov60_0211FDF8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE08
ov60_0211FE08:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE18
ov60_0211FE18:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE28
ov60_0211FE28:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE38
ov60_0211FE38:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE48
ov60_0211FE48:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE58
ov60_0211FE58:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE68
ov60_0211FE68:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE78
ov60_0211FE78:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE88
ov60_0211FE88:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FE98
ov60_0211FE98:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FEA8
ov60_0211FEA8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FEB8
ov60_0211FEB8:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FEC8
ov60_0211FEC8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FED8
ov60_0211FED8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FEE8
ov60_0211FEE8:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FEF8
ov60_0211FEF8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x63, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF08
ov60_0211FF08:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x34
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF18
ov60_0211FF18:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x34
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF28
ov60_0211FF28:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x63, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF38
ov60_0211FF38:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF48
ov60_0211FF48:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF58
ov60_0211FF58:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF68
ov60_0211FF68:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x63, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF78
ov60_0211FF78:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x32, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF88
ov60_0211FF88:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FF98
ov60_0211FF98:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FFA8
ov60_0211FFA8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FFB8
ov60_0211FFB8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FFC8
ov60_0211FFC8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x77, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FFD8
ov60_0211FFD8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x74, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FFE8
ov60_0211FFE8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_0211FFF8
ov60_0211FFF8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120008
ov60_02120008:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120018
ov60_02120018:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120028
ov60_02120028:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120038
ov60_02120038:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120048
ov60_02120048:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120058
ov60_02120058:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120068
ov60_02120068:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x32
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120078
ov60_02120078:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120088
ov60_02120088:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x66, 0x30, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_02120098
ov60_02120098:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x63, 0x31, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_021200A8
ov60_021200A8:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x77, 0x32, 0x30
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_021200B8
ov60_021200B8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x31
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_021200C8
ov60_021200C8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x34
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_021200D8
ov60_021200D8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x30, 0x33
	.byte 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00
	.global ov60_021200E8
ov60_021200E8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x67, 0x30
	.byte 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00
	.global ov60_021200F8
ov60_021200F8:
	.byte 0x63, 0x63, 0x64, 0x6E, 0x5F, 0x62, 0x67, 0x30
	.byte 0x30, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global ov60_02120110
ov60_02120110:
	.word FUN_ov60_0211f8a0
	.word FUN_ov60_0211f880
	.word FUN_ov60_0211e668
	.word FUN_ov60_0211f608
	.word _ZN26CMainMenuScreenReplaceUnit4initEv
	.word _ZN12CommonScreen8isPausedEv
	.word _ZN26CMainMenuScreenReplaceUnit6updateEi
	.word _ZN26CMainMenuScreenReplaceUnit10updateLateEv
	.word _ZN26CMainMenuScreenReplaceUnit5closeEv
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
	.global gReplaceUnitIconHeaderPath
gReplaceUnitIconHeaderPath:
	.byte 0x2F, 0x64, 0x61, 0x74
	.byte 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x69, 0x68, 0x2E, 0x70, 0x6B
	.byte 0x68, 0x00, 0x00, 0x00
	.global gReplaceUnitResourceFolder
gReplaceUnitResourceFolder:
	.byte 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x72, 0x65, 0x70, 0x6C, 0x61, 0x63
	.byte 0x65, 0x75, 0x6E, 0x69, 0x74, 0x00, 0x00, 0x00
	.global gReplaceUnitParticleLayoutPath
gReplaceUnitParticleLayoutPath:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A
	.byte 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x70, 0x73, 0x5F, 0x72, 0x65, 0x70, 0x6C, 0x61, 0x63
	.byte 0x65, 0x5F, 0x75, 0x6E, 0x69, 0x74, 0x2E, 0x53, 0x50, 0x4C, 0x00, 0x00
	.global gReplaceUnitIconArchivePath
gReplaceUnitIconArchivePath:
	.byte 0x2F, 0x64, 0x61, 0x74
	.byte 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x69, 0x68, 0x2E, 0x70, 0x6B
	.byte 0x62, 0x00, 0x00, 0x00
	.global gReplaceUnitBackgroundFormat
gReplaceUnitBackgroundFormat:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x62, 0x67, 0x25, 0x30, 0x32, 0x64, 0x2E
	.byte 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00
	.global gReplaceUnitTextFormat
gReplaceUnitTextFormat:
	.byte 0x70, 0x73, 0x64, 0x6E, 0x5F, 0x74, 0x25, 0x30
	.byte 0x32, 0x64, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00
	.global gReplaceUnitParticleDataPath
gReplaceUnitParticleDataPath:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A
	.byte 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x70, 0x73, 0x5F, 0x72, 0x65, 0x70, 0x6C, 0x61, 0x63
	.byte 0x65, 0x5F, 0x75, 0x6E, 0x69, 0x74, 0x2E, 0x53, 0x50, 0x44, 0x00, 0x00
	.global gReplaceUnitLoadedIconArchivePath
gReplaceUnitLoadedIconArchivePath:
	.byte 0x2F, 0x64, 0x61, 0x74
	.byte 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x69, 0x68, 0x2E, 0x70, 0x6B
	.byte 0x62, 0x00, 0x00, 0x00
	.global gReplaceUnitReleasePrompt
gReplaceUnitReleasePrompt:
	.byte 0x25, 0x73, 0x82, 0xC6, 0x82, 0xCD, 0x82, 0xED, 0x82, 0xA9, 0x82, 0xEA
	.byte 0x82, 0xC4, 0x82, 0xB5, 0x82, 0xDC, 0x82, 0xA2, 0x82, 0xDC, 0x82, 0xB7, 0x82, 0xAA, 0x0A, 0x82
	.byte 0xE6, 0x82, 0xEB, 0x82, 0xB5, 0x82, 0xA2, 0x82, 0xC5, 0x82, 0xB7, 0x82, 0xA9, 0x81, 0x48, 0x00
	.global gReplaceUnitCancelPrompt
gReplaceUnitCancelPrompt:
	.byte 0x25, 0x73, 0x82, 0xF0, 0x82, 0xC8, 0x82, 0xA9, 0x82, 0xDC, 0x82, 0xC9, 0x82, 0xB7, 0x82, 0xE9
	.byte 0x82, 0xCC, 0x82, 0xF0, 0x0A, 0x82, 0xA0, 0x82, 0xAB, 0x82, 0xE7, 0x82, 0xDF, 0x82, 0xDC, 0x82
	.byte 0xB7, 0x82, 0xA9, 0x81, 0x48, 0x00, 0x00, 0x00
	.global gReplaceUnitSavePrompt
gReplaceUnitSavePrompt:
	.byte 0x83, 0x5A, 0x81, 0x5B, 0x83, 0x75, 0x82, 0xB5
	.byte 0x82, 0xC4, 0x5B, 0x8F, 0x49, 0x97, 0xB9, 0x2F, 0x82, 0xB5, 0x82, 0xE3, 0x82, 0xA4, 0x82, 0xE8
	.byte 0x82, 0xE5, 0x82, 0xA4, 0x5D, 0x82, 0xB5, 0x82, 0xDC, 0x82, 0xB7, 0x81, 0x42, 0x0A, 0x82, 0xE6
	.byte 0x82, 0xEB, 0x82, 0xB5, 0x82, 0xA2, 0x82, 0xC5, 0x82, 0xB7, 0x82, 0xA9, 0x81, 0x48, 0x00, 0x00
	.global gReplaceUnitCancelMessage
gReplaceUnitCancelMessage:
	.byte 0x82, 0xC8, 0x82, 0xA9, 0x82, 0xDC, 0x82, 0xC9, 0x82, 0xB7, 0x82, 0xE9, 0x82, 0xCC, 0x82, 0xF0
	.byte 0x81, 0x40, 0x82, 0xE2, 0x82, 0xDF, 0x82, 0xDC, 0x82, 0xB7, 0x82, 0xA9, 0x81, 0x48, 0x00, 0x00
	.global gReplaceUnitJoinedMessage
gReplaceUnitJoinedMessage:
	.byte 0x25, 0x73, 0x81, 0x40, 0x82, 0xAA, 0x0A, 0x82, 0xC8, 0x82, 0xA9, 0x82, 0xDC, 0x82, 0xC9, 0x82
	.byte 0xC8, 0x82, 0xC1, 0x82, 0xBD, 0x81, 0x49, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
