
	.include "/macros/function.inc"
	.include "/include/overlay91.inc"

.public VsComOpponentMenuMoveCursor
.public VsComOpponentMenuScrollGrid
.public VsComOpponentMenuReadButtonInput
.public gVsComOpponentMenuSpriteTable
.public gVsComOpponentMenuFolder
.public gVsComOpponentMenuTeamPathFormat
.public gVsComOpponentMenuPicturePathFormat
.public gVsComOpponentMenuParticleLayout
.public gVsComOpponentMenuTeamBadgeHeader
.public gVsComOpponentMenuTeamPortraitHeader
.public gVsComOpponentMenuMenuHeader
.public gVsComOpponentMenuParticleData
.public gVsComOpponentMenuMenuArchive
.public gVsComOpponentMenuTeamBadgeArchive
.public gVsComOpponentMenuTeamPortraitArchive
.public _ZN18CVsComOpponentMenu15getOpponentTeamEi
.public _ZN18CVsComOpponentMenu16getOpponentLevelEi

	.text
	arm_func_start VsComOpponentMenuSetPhase
VsComOpponentMenuSetPhase: ; 0x02119F00
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldr r0, [r4, #8]
	cmp r0, r1
	ldmeqfd sp!, {r4, pc}
	str r1, [r4, #8]
	cmp r1, #3
	beq _02119F34
	cmp r1, #6
	beq _02119F40
	cmp r1, #7
	beq _02119F80
	ldmfd sp!, {r4, pc}
_02119F34:
	mov r0, #1
	strb r0, [r4, #0x11]
	ldmfd sp!, {r4, pc}
_02119F40:
	ldrh r2, [r4, #0xc]
	ldr r1, [r4, #4]
	add r0, r4, #0x5600
	strh r2, [r1, #0x8e]
	ldrh r1, [r0, #0x36]
	ldrh r0, [r4, #0xc]
	cmp r1, r0
	ldrne r0, [r4, #4]
	movne r1, #1
	strneb r1, [r0, #0x8b]
	ldr r0, [r4, #4]
	bl _ZN14CScreenManager13fadeMainBlackEv
	ldr r0, [r4, #4]
	mov r1, #0
	bl _ZN14CScreenManager8popSceneE12EngineSelect
	ldmfd sp!, {r4, pc}
_02119F80:
	ldr r0, [r4, #4]
	mov r1, #1
	strb r1, [r0, #0x8c]
	ldr r0, [r4, #4]
	bl _ZN14CScreenManager13fadeMainBlackEv
	ldr r0, [r4, #4]
	mov r1, #0
	bl _ZN14CScreenManager8popSceneE12EngineSelect
	ldmfd sp!, {r4, pc}
	arm_func_end VsComOpponentMenuSetPhase

	arm_func_start _ZN18CVsComOpponentMenu19buildRouteOpponentsEv
_ZN18CVsComOpponentMenu19buildRouteOpponentsEv: ; 0x02119FA4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x4c
	sub sp, sp, #0x400
	mov r11, #0
	mov r10, r0
	mov r4, #0x200
	add r0, sp, #0x24c
	mov r1, r11
	mov r2, r4
	str r11, [r10, #0x74]
	mov r5, r11
	bl MI_CpuFill8
	add r0, sp, #0x4c
	mov r1, r11
	mov r2, r4
	bl MI_CpuFill8
	b _0211A118
_02119FE8:
	add r7, sp, #0
	mov r9, #1
	ldr r6, _0211A440 ; =0x020A12C0
	mov r4, #0x54
	ldr r1, _0211A444 ; =0x0211CA0C
	mov r0, r7
	mov r2, r11
	mov r3, r9
	mla r6, r11, r4, r6
	bl _Z17BuildPracticePathPcPKcii
	add r1, sp, #0x40
	mov r0, r7
	bl _ZN7Archive17ReadNewUncompressEPKcP9SFileData
	ldr r1, [sp, #0x40]
	add r0, r10, #0x5000
	add r7, r1, #0x4a
	ldr r8, [r0, #0x190]
	mov r4, r9
	b _0211A100
_0211A034:
	ldrsh r0, [r7, #0x3c]
	cmp r0, #0
	ble _0211A054
	ldrb r0, [r7, #0x46]
	cmp r0, #0
	ldrnesh r1, [r7, #0xa]
	cmpne r1, #0
	bgt _0211A05C
_0211A054:
	add r7, r7, #0x4a
	b _0211A0FC
_0211A05C:
	mov r0, r8
	mov r2, r5
	mov r3, r5
	bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
	cmp r0, #0
	addeq r7, r7, #0x4a
	addeq r9, r9, #1
	beq _0211A100
	ldrb r1, [r7, #0x46]
	ldrsh r0, [r7, #0x3c]
	mov r2, r4, lsl r9
	sub r1, r1, #1
	add r1, r10, r1, lsl #1
	add r1, r1, #0x200
	strh r0, [r1, #0x78]
	ldr r0, [r6, #0x44]
	ldr r1, [r6, #0x48]
	and r3, r0, r4, lsl r9
	and r0, r1, r2, asr #31
	cmp r0, #0
	ldrb r0, [r7, #0x46]
	cmpeq r3, #0
	subeq r0, r0, #1
	addeq r1, r10, r0, lsl #1
	ldreq r0, _0211A448 ; =0x0000FFFF
	streqh r0, [r1, #0x78]
	subne r0, r0, #1
	ldrnesh r1, [r7, #0xa]
	addne r0, r10, r0, lsl #1
	strneh r1, [r0, #0x78]
	ldrb r0, [r7, #0x46]
	cmp r0, #1
	ldreqsh r1, [r7, #0xa]
	subeq r0, r0, #1
	addeq r0, r10, r0, lsl #1
	streqh r1, [r0, #0x78]
	ldr r0, [r10, #0x74]
	add r7, r7, #0x4a
	add r0, r0, #1
	str r0, [r10, #0x74]
_0211A0FC:
	add r9, r9, #1
_0211A100:
	ldrsh r0, [r7, #0x3c]
	cmp r0, #0
	bge _0211A034
	add r0, sp, #0x40
	bl _ZN7Archive10DeallocateEP9SFileData
	add r11, r11, #1
_0211A118:
	cmp r11, #0xa
	blt _02119FE8
	mov r3, #0
	b _0211A184
_0211A128:
	add r0, r10, r3, lsl #1
	ldrh r0, [r0, #0x78]
	cmp r0, #0
	bne _0211A180
	add r0, r3, #1
	b _0211A178
_0211A140:
	add r2, r10, r0, lsl #1
	ldrh r1, [r2, #0x78]
	cmp r1, #0
	beq _0211A174
	add r0, r10, r3, lsl #1
	strh r1, [r0, #0x78]
	strh r5, [r2, #0x78]
	add r1, r2, #0x200
	ldrh r2, [r1, #0x78]
	add r0, r0, #0x200
	strh r2, [r0, #0x78]
	strh r5, [r1, #0x78]
	b _0211A180
_0211A174:
	add r0, r0, #1
_0211A178:
	cmp r0, #0x40
	blt _0211A140
_0211A180:
	add r3, r3, #1
_0211A184:
	cmp r3, #0x3f
	blt _0211A128
	mov r0, #0
	ldr r4, _0211A448 ; =0x0000FFFF
	b _0211A200
_0211A198:
	add r1, r10, r0, lsl #1
	ldrh r2, [r1, #0x78]
	ldr r1, _0211A448 ; =0x0000FFFF
	cmp r2, r1
	bne _0211A1FC
	add r6, r0, #1
	b _0211A1F0
_0211A1B4:
	add r3, r10, r6, lsl #1
	ldrh r2, [r3, #0x78]
	cmp r2, #0
	cmpne r2, r1
	beq _0211A1EC
	add r1, r10, r0, lsl #1
	strh r2, [r1, #0x78]
	strh r4, [r3, #0x78]
	add r2, r3, #0x200
	ldrh r3, [r2, #0x78]
	add r1, r1, #0x200
	strh r3, [r1, #0x78]
	strh r5, [r2, #0x78]
	b _0211A1FC
_0211A1EC:
	add r6, r6, #1
_0211A1F0:
	ldr r2, [r10, #0x74]
	cmp r6, r2
	blt _0211A1B4
_0211A1FC:
	add r0, r0, #1
_0211A200:
	ldr r1, [r10, #0x74]
	sub r1, r1, #1
	cmp r0, r1
	blt _0211A198
	ldr r0, _0211A44C ; =0x020A1640
	mov r7, #0
	ldrh r1, [r0, #0x10]
	cmp r1, #0
	beq _0211A30C
	mov r8, r7
	mov r9, r7
	add r11, r10, #0x5000
	mov r2, #1
	mov r1, #5
	add r4, sp, #0x24c
	add r3, sp, #0x4c
	b _0211A298
_0211A244:
	add r12, r10, r9, lsl #1
	ldrh r5, [r12, #0x78]
	mov r6, r9, lsl #1
	add r12, r12, #0x200
	strh r5, [r4, r6]
	ldrh r12, [r12, #0x78]
	strh r12, [r3, r6]
	ldrh r6, [r0, #0x10]
	cmp r6, r5
	bne _0211A28C
	mov r6, r7, lsr #0x1f
	rsb r5, r6, r7, lsl #31
	add r5, r6, r5, ror #31
	and r7, r5, #0xff
	cmp r7, #1
	mov r8, r9
	streqb r2, [r11, #0x634]
	streq r1, [r10, #0x14]
_0211A28C:
	add r5, r7, #1
	and r7, r5, #0xff
	add r9, r9, #1
_0211A298:
	ldr r5, [r10, #0x74]
	cmp r9, r5
	blt _0211A244
	mov r0, #0
	add r2, r10, #0x5000
	add r6, sp, #0x24c
	add r4, sp, #0x4c
	b _0211A300
_0211A2B8:
	ldr r1, [r10, #0x74]
	add r3, r8, r0
	cmp r3, r1
	subge r3, r3, r1
	ldrb r1, [r2, #0x634]
	cmp r1, #0
	beq _0211A2E0
	subs r3, r3, #1
	ldrmi r1, [r10, #0x74]
	submi r3, r1, #1
_0211A2E0:
	mov r7, r3, lsl #1
	ldrh r5, [r6, r7]
	add r3, r10, r0, lsl #1
	add r1, r3, #0x200
	strh r5, [r3, #0x78]
	ldrh r3, [r4, r7]
	add r0, r0, #1
	strh r3, [r1, #0x78]
_0211A300:
	ldr r1, [r10, #0x74]
	cmp r0, r1
	blt _0211A2B8
_0211A30C:
	mov r2, #0
	mov r4, r2
	ldr r0, _0211A448 ; =0x0000FFFF
	b _0211A330
_0211A31C:
	add r3, r10, r4, lsl #1
	ldrh r1, [r3, #0x78]
	add r4, r4, #1
	cmp r1, r0
	streqh r2, [r3, #0x78]
_0211A330:
	ldr r1, [r10, #0x74]
	cmp r4, r1
	blt _0211A31C
	mov r0, #0
	b _0211A3F8
_0211A344:
	ldr r5, [r10, #0x74]
	add r1, r0, #0xa
	cmp r1, r5
	bgt _0211A38C
	mov r6, #0
	add r1, r0, r0, lsr #31
	b _0211A380
_0211A360:
	add r4, r0, r6, lsl #1
	add r2, r6, r1, asr #1
	add r5, r4, #1
	add r3, r10, r2
	strb r5, [r3, #0x478]
	add r2, r4, #2
	strb r2, [r3, #0x4f8]
	add r6, r6, #1
_0211A380:
	cmp r6, #5
	blt _0211A360
	b _0211A3F4
_0211A38C:
	ldr r3, _0211A450 ; =0x66666667
	mov r1, r5, lsr #0x1f
	smull r2, r4, r3, r5
	add r4, r1, r4, asr #2
	mov r3, #0xa
	smull r1, r2, r3, r4
	subs r4, r5, r1
	beq _0211A3F4
	add r1, r4, r4, lsr #31
	and r2, r4, #1
	add r6, r2, r1, asr #1
	mov r7, #0
	add r1, r0, r0, lsr #31
	b _0211A3EC
_0211A3C4:
	add r4, r0, r7, lsl #1
	add r2, r7, r1, asr #1
	add r5, r4, #1
	add r3, r10, r2
	strb r5, [r3, #0x478]
	ldr r2, [r10, #0x74]
	add r7, r7, #1
	cmp r5, r2
	addlt r2, r4, #2
	strltb r2, [r3, #0x4f8]
_0211A3EC:
	cmp r7, r6
	blt _0211A3C4
_0211A3F4:
	add r0, r0, #0xa
_0211A3F8:
	ldr r1, [r10, #0x74]
	cmp r0, r1
	blt _0211A344
	add r0, r1, r1, lsr #31
	and r1, r1, #1
	add r2, r1, r0, asr #1
	ldr r1, [r10, #0x14]
	mov r0, r10
	str r2, [r10, #0x54]
	bl _ZN18CVsComOpponentMenu15getOpponentTeamEi
	strh r0, [r10, #0xc]
	ldr r1, [r10, #0x14]
	mov r0, r10
	bl _ZN18CVsComOpponentMenu16getOpponentLevelEi
	strh r0, [r10, #0xe]
	add sp, sp, #0x4c
	add sp, sp, #0x400
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A440: .word gTaisenRouteProgress
_0211A444: .word gVsComOpponentMenuFolder
_0211A448: .word 0x0000FFFF
_0211A44C: .word gRouteTeamState
_0211A450: .word 0x66666667
	arm_func_end _ZN18CVsComOpponentMenu19buildRouteOpponentsEv

	arm_func_start FUN_ov91_0211a454
FUN_ov91_0211a454: ; 0x0211A454
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	ldr r1, [r5, #0x14]
	bl _ZN18CVsComOpponentMenu15getOpponentTeamEi
	strh r0, [r5, #0xc]
	ldr r1, [r5, #0x14]
	mov r0, r5
	bl _ZN18CVsComOpponentMenu16getOpponentLevelEi
	ldrh r1, [r5, #0xc]
	strh r0, [r5, #0xe]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	mov r4, #6
	ldr r0, _0211A4A4 ; =gAudioPlayer
	mov r1, r4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r5
	mov r1, r4
	bl VsComOpponentMenuSetPhase
	ldmfd sp!, {r3, r4, r5, pc}
_0211A4A4: .word gAudioPlayer
	arm_func_end FUN_ov91_0211a454

	arm_func_start FUN_ov91_0211a4a8
FUN_ov91_0211a4a8: ; 0x0211A4A8
	stmfd sp!, {r4, lr}
	sub sp, sp, #0x50
	mov r12, r1
	mov r4, r2
	cmp r3, #0
	add r0, sp, #0
	beq _0211A4CC
	ldr r1, _0211A4EC ; =0x0211CA14
	b _0211A4D0
_0211A4CC:
	ldr r1, _0211A4F0 ; =0x0211CA2C
_0211A4D0:
	mov r2, r12
	bl sprintf
	add r0, sp, #0
	mov r1, r4
	bl _ZN7Archive14RequestNewReadEPKcP9SFileData
	add sp, sp, #0x50
	ldmfd sp!, {r4, pc}
_0211A4EC: .word gVsComOpponentMenuTeamPathFormat
_0211A4F0: .word gVsComOpponentMenuPicturePathFormat
	arm_func_end FUN_ov91_0211a4a8

	arm_func_start VsComOpponentMenuRequestAssets
VsComOpponentMenuRequestAssets: ; 0x0211A4F4
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, r0
	add r1, r4, #0x184
	ldr r0, _0211A57C ; =0x0211CA40
	add r1, r1, #0x5000
	bl _ZN7Archive14RequestNewReadEPKcP9SFileData
	add r2, r4, #0x190
	mov r5, #0
	ldr r1, _0211A580 ; =0x0211CA5C
	mov r0, r4
	mov r3, r5
	add r2, r2, #0x5000
	bl FUN_ov91_0211a4a8
	add r2, r4, #0x19c
	ldr r1, _0211A584 ; =0x0211CA6C
	mov r0, r4
	add r2, r2, #0x5000
	mov r3, r5
	bl FUN_ov91_0211a4a8
	mov r0, r4
	ldr r1, _0211A588 ; =0x0211CA7C
	add r2, r4, #0x1a8
	add r2, r2, #0x5000
	mov r5, #1
	mov r3, r5
	bl FUN_ov91_0211a4a8
	ldr r0, _0211A58C ; =gLogicThink
	add r1, r4, #0x1e4
	add r1, r1, #0x5000
	bl FUN_ov16_020eed18 ; may be ov17 ; ov16(Mica)
	mov r0, r4
	mov r1, r5
	bl VsComOpponentMenuSetPhase
	ldmfd sp!, {r3, r4, r5, pc}
_0211A57C: .word gVsComOpponentMenuParticleLayout
_0211A580: .word gVsComOpponentMenuTeamBadgeHeader
_0211A584: .word gVsComOpponentMenuTeamPortraitHeader
_0211A588: .word gVsComOpponentMenuMenuHeader
_0211A58C: .word gLogicThink
	arm_func_end VsComOpponentMenuRequestAssets

	arm_func_start VsComOpponentMenuUpdateIdle
VsComOpponentMenuUpdateIdle: ; 0x0211A590
	bx lr
	arm_func_end VsComOpponentMenuUpdateIdle

	arm_func_start VsComOpponentMenuReleaseAssets
VsComOpponentMenuReleaseAssets: ; 0x0211A594
	stmfd sp!, {r3, r4, lr}
	sub sp, sp, #4
	mov r4, r0
	mov r0, #0
	add r3, r4, #0x1f0
	str r0, [sp]
	add r0, r4, #0x5000
	ldr r1, [r0, #0x184]
	ldr r0, _0211A5DC ; =0x0211CA88
	ldr r2, _0211A5E0 ; =0x0211C88C
	add r3, r3, #0x5000
	bl FUN_ov16_020f5450
	add r0, r4, #0x178
	add r0, r0, #0x5000
	add r0, r0, #0xc
	bl _ZN7Archive10DeallocateEP9SFileData
	add sp, sp, #4
	ldmfd sp!, {r3, r4, pc}
_0211A5DC: .word gVsComOpponentMenuParticleData
_0211A5E0: .word gVsComOpponentMenuSpriteTable
	arm_func_end VsComOpponentMenuReleaseAssets

	arm_func_start VsComOpponentMenuLoadMenuSprites
VsComOpponentMenuLoadMenuSprites: ; 0x0211A5E4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x1c
	mov r10, r0
	add r0, r10, #0x1a8
	mov r9, #0
	add r8, r0, #0x5000
	mov r6, r9
	mov r5, #1
	add r7, sp, #0x18
	add r11, sp, #0x14
	ldr r4, _0211A69C ; =g3DPlaneCtrl
	b _0211A678
_0211A614:
	add r0, r10, r9, lsl #1
	ldrh r1, [r0, #0x78]
	cmp r1, #0
	beq _0211A674
	ldr r0, [r8]
	mov r2, r7
	mov r3, r11
	bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
	cmp r0, #0
	beq _0211A674
	ldr r3, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r0, [r4]
	mov r1, #5
	str r6, [sp]
	stmib sp, {r5, r6}
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
	ldr r2, _0211A6A0 ; =0x0211CAA4
	mov r3, r5
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	add r1, r10, r9, lsl #2
	add r1, r1, #0x5000
	str r0, [r1, #0x218]
_0211A674:
	add r9, r9, #1
_0211A678:
	ldr r0, [r10, #0x74]
	cmp r9, r0
	blt _0211A614
	add r0, r10, #0x178
	add r0, r0, #0x5000
	add r0, r0, #0x30
	bl _ZN7Archive10DeallocateEP9SFileData
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A69C: .word g3DPlaneCtrl
_0211A6A0: .word gVsComOpponentMenuMenuArchive
	arm_func_end VsComOpponentMenuLoadMenuSprites

	arm_func_start VsComOpponentMenuLoadTeamSprites
VsComOpponentMenuLoadTeamSprites: ; 0x0211A6A4
	stmfd sp!, {r3, r4, lr}
	sub sp, sp, #0x1c
	mov r4, r0
	ldrh r1, [r4, #0xc]
	cmp r1, #0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, pc}
	add r0, r4, #0x5000
	ldr r0, [r0, #0x190]
	add r2, sp, #0x18
	add r3, sp, #0x14
	bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
	cmp r0, #0
	beq _0211A768
	ldrb r0, [r4, #0x10]
	add r0, r0, #6
	add r0, r4, r0, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	cmp r1, #0
	beq _0211A71C
	ldr r0, _0211A820 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN10C3DSprFile7releaseEi
	ldrb r0, [r4, #0x10]
	mov r1, #0
	add r0, r0, #6
	add r0, r4, r0, lsl #2
	add r0, r0, #0x5000
	str r1, [r0, #0x1f0]
_0211A71C:
	ldr r0, _0211A820 ; =g3DPlaneCtrl
	ldr r12, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r0, [r0]
	mov r1, #0
	str r1, [sp]
	mov r3, #1
	str r3, [sp, #4]
	str r1, [sp, #8]
	str r2, [sp, #0xc]
	ldr r2, _0211A824 ; =0x0211CAC4
	str r12, [sp, #0x10]
	mov r1, #5
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	ldrb r1, [r4, #0x10]
	add r1, r1, #6
	add r1, r4, r1, lsl #2
	add r1, r1, #0x5000
	str r0, [r1, #0x1f0]
_0211A768:
	add r0, r4, #0x5000
	ldrh r1, [r4, #0xc]
	ldr r0, [r0, #0x19c]
	add r2, sp, #0x18
	add r3, sp, #0x14
	bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
	cmp r0, #0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, pc}
	ldrb r0, [r4, #0x10]
	add r0, r0, #8
	add r0, r4, r0, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	cmp r1, #0
	beq _0211A7CC
	ldr r0, _0211A820 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN10C3DSprFile7releaseEi
	ldrb r0, [r4, #0x10]
	mov r1, #0
	add r0, r0, #8
	add r0, r4, r0, lsl #2
	add r0, r0, #0x5000
	str r1, [r0, #0x1f0]
_0211A7CC:
	ldr r0, _0211A820 ; =g3DPlaneCtrl
	ldr r12, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r0, [r0]
	mov r1, #0
	str r1, [sp]
	mov r3, #1
	str r3, [sp, #4]
	str r1, [sp, #8]
	str r2, [sp, #0xc]
	ldr r2, _0211A828 ; =0x0211CAE4
	str r12, [sp, #0x10]
	mov r1, #5
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	ldrb r1, [r4, #0x10]
	add r1, r1, #8
	add r1, r4, r1, lsl #2
	add r1, r1, #0x5000
	str r0, [r1, #0x1f0]
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, pc}
_0211A820: .word g3DPlaneCtrl
_0211A824: .word gVsComOpponentMenuTeamBadgeArchive
_0211A828: .word gVsComOpponentMenuTeamPortraitArchive
	arm_func_end VsComOpponentMenuLoadTeamSprites

	arm_func_start VsComOpponentMenuPrepareTeam
VsComOpponentMenuPrepareTeam: ; 0x0211A82C
	stmfd sp!, {r4, r5, r6, lr}
	mov r4, r0
	bl _Z14GetUserTeamIdxv
	mov r6, #1
	cmp r0, #0
	movne r6, #0
	mov r0, r6
	bl _Z19IsTeamCpuControlledi
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldr r5, _0211A8A8 ; =gLogicThink
	ldrh r2, [r4, #0xc]
	ldrh r3, [r4, #0xe]
	mov r0, r5
	mov r1, r6
	bl _ZN11CLogicThink13loadTeamUnitsEiti
	mov r2, #1
	mov r0, r5
	mov r1, r6
	mov r3, r2
	bl _ZN11CLogicThink17initTeamFormationEiii
	mov r4, #4
	mov r0, r5
	mov r1, r6
	mov r2, r4
	bl _ZN11CLogicThink20setupMiniTeamMembersEii
	mov r0, r5
	mov r1, r6
	mov r2, r4
	bl _ZN11CLogicThink22setupMiniTeamPositionsEii
	ldmfd sp!, {r4, r5, r6, pc}
_0211A8A8: .word gLogicThink
	arm_func_end VsComOpponentMenuPrepareTeam

	arm_func_start VsComOpponentMenuCheckSpriteLoads
VsComOpponentMenuCheckSpriteLoads: ; 0x0211A8AC
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r0
	mov r4, #0
	ldr r6, _0211A940 ; =g3DPlaneCtrl
	b _0211A8EC
_0211A8C0:
	add r0, r5, r4, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	cmp r1, #0
	beq _0211A8E8
	ldr r0, [r6]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, pc}
_0211A8E8:
	add r4, r4, #1
_0211A8EC:
	cmp r4, #0xa
	blt _0211A8C0
	mov r4, #0
	ldr r6, _0211A940 ; =g3DPlaneCtrl
	b _0211A92C
_0211A900:
	add r0, r5, r4, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x218]
	cmp r1, #0
	beq _0211A928
	ldr r0, [r6]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	movne r0, #0
	ldmnefd sp!, {r4, r5, r6, pc}
_0211A928:
	add r4, r4, #1
_0211A92C:
	ldr r0, [r5, #0x74]
	cmp r4, r0
	blt _0211A900
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, pc}
_0211A940: .word g3DPlaneCtrl
	arm_func_end VsComOpponentMenuCheckSpriteLoads

	arm_func_start VsComOpponentMenuUploadSprites
VsComOpponentMenuUploadSprites: ; 0x0211A944
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	mov r8, #0
	mov r9, r0
	mov r5, r8
	ldr r4, _0211AA30 ; =g3DPlaneCtrl
	b _0211A9A0
_0211A95C:
	add r0, r9, r8, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	cmp r1, #0
	beq _0211A99C
	ldr r0, [r4]
	bl _ZN10C3DSprFile8isInVramEi
	cmp r0, #0
	bne _0211A99C
	add r0, r9, r8, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r5
	bl _ZN10C3DSprFile10loadToVramEihi
_0211A99C:
	add r8, r8, #1
_0211A9A0:
	cmp r8, #6
	blt _0211A95C
	mov r8, #0
	mov r7, #4
	mov r6, #3
	mov r5, r8
	ldr r4, _0211AA30 ; =g3DPlaneCtrl
	b _0211AA20
_0211A9C0:
	add r0, r9, r8, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x218]
	cmp r1, #0
	beq _0211AA1C
	ldr r0, [r4]
	bl _ZN10C3DSprFile8isInVramEi
	cmp r0, #0
	bne _0211AA1C
	add r0, r9, r8, lsl #2
	add r1, r0, #0x5000
	ldr r0, [r4]
	ldr r1, [r1, #0x218]
	mov r2, r7
	mov r3, r6
	bl _ZN12C3DPlaneCtrl17convertTilesToTexEii8GXTexFmt
	add r0, r9, r8, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x218]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r5
	bl _ZN10C3DSprFile10loadToVramEihi
_0211AA1C:
	add r8, r8, #1
_0211AA20:
	ldr r0, [r9, #0x74]
	cmp r8, r0
	blt _0211A9C0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0211AA30: .word g3DPlaneCtrl
	arm_func_end VsComOpponentMenuUploadSprites

	arm_func_start VsComOpponentMenuDestroyGraphics
VsComOpponentMenuDestroyGraphics: ; 0x0211AA34
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r4, r0
	add r0, r4, #0x178
	mov r7, #0
	add r6, r0, #0x5000
	mov r5, #0xc
	b _0211AA5C
_0211AA50:
	mla r0, r7, r5, r6
	bl _ZN7Archive10DeallocateEP9SFileData
	add r7, r7, #1
_0211AA5C:
	cmp r7, #0xa
	blt _0211AA50
	mov r6, #0
	ldr r5, _0211AB04 ; =g3DPlaneCtrl
	b _0211AA90
_0211AA70:
	add r0, r4, r6, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x618]
	cmp r1, #0
	beq _0211AA8C
	ldr r0, [r5]
	bl _ZN12C3DPlaneCtrl7destroyEi
_0211AA8C:
	add r6, r6, #1
_0211AA90:
	cmp r6, #7
	blt _0211AA70
	mov r6, #0
	ldr r5, _0211AB04 ; =g3DPlaneCtrl
	b _0211AAC4
_0211AAA4:
	add r0, r4, r6, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x218]
	cmp r1, #0
	beq _0211AAC0
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
_0211AAC0:
	add r6, r6, #1
_0211AAC4:
	cmp r6, #0x100
	blt _0211AAA4
	mov r6, #0
	ldr r5, _0211AB04 ; =g3DPlaneCtrl
	b _0211AAF8
_0211AAD8:
	add r0, r4, r6, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	cmp r1, #0
	beq _0211AAF4
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
_0211AAF4:
	add r6, r6, #1
_0211AAF8:
	cmp r6, #0xa
	blt _0211AAD8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AB04: .word g3DPlaneCtrl
	arm_func_end VsComOpponentMenuDestroyGraphics

	arm_func_start VsComOpponentMenuUpdateTouch
VsComOpponentMenuUpdateTouch: ; 0x0211AB08
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #8
	mov r6, r0
	ldr r0, [r6, #8]
	mov r5, r1
	cmp r0, #5
	addne sp, sp, #8
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0211AC40 ; =gSprAnimCtrl
	mov r4, #0
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #0
	ldreq r0, [r6, #0x18]
	cmpeq r0, #0
	ldreq r0, [r6, #0x40]
	cmpeq r0, #0
	addne sp, sp, #8
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r7, _0211AC44 ; =gSprButtonCtrl
	mov r1, r5
	ldr r0, [r7]
	mov r2, r4
	bl _ZN14CSprButtonCtrl11handleTouchEP6TPDatai
	cmp r0, #5
	addls pc, pc, r0, lsl #2
	b _0211AC38
_0211AB74: ; jump table
	b _0211AC38 ; case 0
	b _0211AB8C ; case 1
	b _0211ABA8 ; case 2
	b _0211ABE0 ; case 3
	b _0211AC08 ; case 4
	b _0211ABC4 ; case 5
_0211AB8C:
	ldr r0, [r7]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	bl FUN_ov91_0211ae08
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211ABA8:
	ldr r0, [r7]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	bl FUN_ov91_0211ae74
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211ABC4:
	ldr r0, [r7]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, r0
	mov r0, r6
	bl FUN_ov91_0211af10
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211ABE0:
	ldr r0, [r7]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	str r4, [sp]
	mov r1, r0
	ldrh r2, [r5]
	ldrh r3, [r5, #2]
	mov r0, r6
	bl FUN_ov91_0211af68
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AC08:
	ldr r0, [r7]
	add r1, sp, #4
	bl _ZN14CSprButtonCtrl16getTouchPositionEPs
	ldr r0, [r7]
	bl _ZN14CSprButtonCtrl12getFocusedIdEv
	mov r1, #1
	str r1, [sp]
	mov r1, r0
	ldrsh r2, [sp, #4]
	ldrsh r3, [sp, #6]
	mov r0, r6
	bl FUN_ov91_0211af68
_0211AC38:
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AC40: .word gSprAnimCtrl
_0211AC44: .word gSprButtonCtrl
	arm_func_end VsComOpponentMenuUpdateTouch

	arm_func_start VsComOpponentMenuUpdateKeys
VsComOpponentMenuUpdateKeys: ; 0x0211AC48
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r2, _0211ADF8 ; =gKeysRepeated
	mov r6, r0
	ldrh r0, [r2]
	mov r5, r1
	ldr r1, [r6, #8]
	orr r0, r0, r5
	mov r0, r0, lsl #0x10
	cmp r1, #5
	mov r4, r0, lsr #0x10
	ldreqb r0, [r6, #0x13]
	cmpeq r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _0211ADFC ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #0
	ldreq r0, [r6, #0x18]
	cmpeq r0, #0
	ldreq r0, [r6, #0x40]
	cmpeq r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r7, _0211AE00 ; =gSprButtonCtrl
	ldr r0, [r7]
	bl _ZN14CSprButtonCtrl6isBusyEv
	cmp r0, #0
	beq _0211ACD4
	ldr r0, [r7]
	add r0, r0, #0xf00
	ldrh r5, [r0, #0x38]
	cmp r5, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r1, #0
	mov r4, r5
	strh r1, [r0, #0x38]
_0211ACD4:
	mov r0, r6
	mov r1, r5
	bl VsComOpponentMenuReadButtonInput
	tst r5, #1
	beq _0211AD14
	mov r0, r6
	bl FUN_ov91_0211b220
	cmp r0, #0
	beq _0211AD04
	mov r0, r6
	bl FUN_ov91_0211a454
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AD04:
	ldr r0, _0211AE04 ; =gAudioPlayer
	mov r1, #9
	bl _ZN11AudioPlayer10playEffectEi
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AD14:
	tst r5, #2
	beq _0211AD38
	ldr r0, _0211AE04 ; =gAudioPlayer
	mov r1, #4
	bl _ZN11AudioPlayer10playEffectEi
	mov r0, r6
	mov r1, #7
	bl VsComOpponentMenuSetPhase
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AD38:
	tst r4, #0x40
	beq _0211AD60
	ldr r1, [r6, #0x14]
	cmp r1, #5
	ldmltfd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, r6
	sub r1, r1, #5
	mov r2, #5
	bl VsComOpponentMenuMoveCursor
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AD60:
	tst r4, #0x80
	beq _0211AD88
	ldr r1, [r6, #0x14]
	cmp r1, #5
	ldmgefd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, r6
	add r1, r1, #5
	mov r2, #5
	bl VsComOpponentMenuMoveCursor
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211AD88:
	tst r4, #0x20
	beq _0211ADC0
	ldr r1, [r6, #0x14]
	mov r0, r6
	cmp r1, #0
	cmpne r1, #5
	beq _0211ADB4
	sub r1, r1, #1
	mov r2, #5
	bl VsComOpponentMenuMoveCursor
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211ADB4:
	mvn r1, #0
	bl VsComOpponentMenuScrollGrid
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211ADC0:
	tst r4, #0x10
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r1, [r6, #0x14]
	mov r0, r6
	cmp r1, #4
	cmpne r1, #9
	beq _0211ADEC
	add r1, r1, #1
	mov r2, #5
	bl VsComOpponentMenuMoveCursor
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211ADEC:
	mov r1, #1
	bl VsComOpponentMenuScrollGrid
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211ADF8: .word gKeysRepeated
_0211ADFC: .word gSprAnimCtrl
_0211AE00: .word gSprButtonCtrl
_0211AE04: .word gAudioPlayer
	arm_func_end VsComOpponentMenuUpdateKeys

	arm_func_start FUN_ov91_0211ae08
FUN_ov91_0211ae08: ; 0x0211AE08
	stmfd sp!, {r4, lr}
	mov r4, r0
	cmp r1, #0
	ldmlefd sp!, {r4, pc}
	cmp r1, #5
	blt _0211AE48
	cmp r1, #0xf
	bgt _0211AE48
	ldr r2, [r4, #0x14]
	sub r1, r1, #5
	str r2, [r4, #0x38]
	cmp r1, r2
	ldmeqfd sp!, {r4, pc}
	mov r2, #5
	bl VsComOpponentMenuMoveCursor
	ldmfd sp!, {r4, pc}
_0211AE48:
	sub r0, r1, #3
	cmp r0, #1
	ldmhifd sp!, {r4, pc}
	cmp r1, #3
	mvneq r1, #0
	movne r1, #1
	mov r0, r4
	bl VsComOpponentMenuScrollGrid
	mov r0, #0xf
	str r0, [r4, #0x58]
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov91_0211ae08

	arm_func_start FUN_ov91_0211ae74
FUN_ov91_0211ae74: ; 0x0211AE74
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r1
	mov r6, r0
	cmp r5, #0
	ldmlefd sp!, {r4, r5, r6, pc}
	ldr r4, _0211AF0C ; =gSprButtonCtrl
	mov r1, r5, lsl #0x10
	ldr r0, [r4]
	mov r1, r1, lsr #0x10
	bl _ZN14CSprButtonCtrl10findButtonEt
	cmp r5, #1
	blt _0211AEC8
	cmp r5, #2
	bgt _0211AEC8
	cmp r0, #0
	ldrneh r1, [r0, #0xc]
	cmpne r1, #0
	ldrne r0, [r4]
	addne r0, r0, #0xf00
	strneh r1, [r0, #0x38]
	ldmfd sp!, {r4, r5, r6, pc}
_0211AEC8:
	cmp r5, #3
	cmpne r5, #4
	moveq r0, #0
	streq r0, [r6, #0x58]
	ldmeqfd sp!, {r4, r5, r6, pc}
	cmp r5, #5
	ldmltfd sp!, {r4, r5, r6, pc}
	cmp r5, #0xf
	ldrle r0, [r6, #0x38]
	suble r1, r5, #5
	cmple r0, r1
	ldreq r0, _0211AF0C ; =gSprButtonCtrl
	moveq r1, #1
	ldreq r0, [r0]
	addeq r0, r0, #0xf00
	streqh r1, [r0, #0x38]
	ldmfd sp!, {r4, r5, r6, pc}
_0211AF0C: .word gSprButtonCtrl
	arm_func_end FUN_ov91_0211ae74

	arm_func_start FUN_ov91_0211af10
FUN_ov91_0211af10: ; 0x0211AF10
	stmfd sp!, {r4, lr}
	mov r4, r0
	cmp r1, #0
	ldmlefd sp!, {r4, pc}
	sub r0, r1, #3
	cmp r0, #1
	ldmhifd sp!, {r4, pc}
	ldr r0, [r4, #0x58]
	cmp r0, #0
	ldmeqfd sp!, {r4, pc}
	sub r0, r0, #1
	str r0, [r4, #0x58]
	cmp r0, #0
	ldmgtfd sp!, {r4, pc}
	cmp r1, #3
	mvneq r1, #0
	movne r1, #1
	mov r0, r4
	bl VsComOpponentMenuScrollGrid
	mov r0, #4
	str r0, [r4, #0x58]
	ldmfd sp!, {r4, pc}
	arm_func_end FUN_ov91_0211af10

	arm_func_start FUN_ov91_0211af68
FUN_ov91_0211af68: ; 0x0211AF68
	cmp r1, #0
	bxle lr
	sub r1, r1, #3
	cmp r1, #1
	bxhi lr
	ldrb r1, [sp]
	cmp r1, #0
	movne r1, #0
	strne r1, [r0, #0x58]
	bx lr
	arm_func_end FUN_ov91_0211af68

	arm_func_start VsComOpponentMenuClearBackground
VsComOpponentMenuClearBackground: ; 0x0211AF90
	stmfd sp!, {r4, lr}
	bl G2_GetBG1CharPtr
	mov r4, #0x20
	mov r1, r0
	mov r2, r4
	mov r0, #0
	bl MIi_CpuClearFast
	bl G2_GetBG1CharPtr
	mov r1, r4
	bl DC_FlushRange
	bl _ZN8Graphics17LoadBGPaletteMainEv
	ldmfd sp!, {r4, pc}
	arm_func_end VsComOpponentMenuClearBackground

	arm_func_start FUN_ov91_0211afc0
FUN_ov91_0211afc0: ; 0x0211AFC0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #4
	movs r5, r1
	mov r7, r0
	mov r4, r2
	mov r6, r3
	addmi sp, sp, #4
	ldmmifd sp!, {r3, r4, r5, r6, r7, r8, pc}
	cmp r5, #7
	addge sp, sp, #4
	ldmgefd sp!, {r3, r4, r5, r6, r7, r8, pc}
	cmp r4, #0
	addlt sp, sp, #4
	ldmltfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	cmp r4, #0xa
	addge sp, sp, #4
	ldmgefd sp!, {r3, r4, r5, r6, r7, r8, pc}
	add r0, r7, r5, lsl #2
	add r0, r0, #0x5000
	ldr r0, [r0, #0x618]
	cmp r0, #0
	bne _0211B038
	ldr r0, _0211B180 ; =g3DPlaneCtrl
	mov r1, #1
	ldr r0, [r0]
	mov r2, r1
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r7, r5, lsl #2
	add r1, r1, #0x5000
	str r0, [r1, #0x618]
_0211B038:
	add r0, r7, r5, lsl #2
	add r1, r7, r4, lsl #2
	add r0, r0, #0x5000
	add r1, r1, #0x5000
	ldr r2, [r1, #0x1f0]
	ldr r4, [r0, #0x618]
	ldr r7, _0211B180 ; =g3DPlaneCtrl
	mov r1, r4
	ldr r0, [r7]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	mov r5, #0
	ldr r0, [r7]
	mov r1, r4
	mov r2, r6
	mov r3, r5
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	ldr r0, [r7]
	mov r1, r4
	mov r2, #0x118
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	ldr r2, [sp, #0x20]
	ldr r3, [sp, #0x24]
	mov r2, r2, lsl #0x10
	mov r3, r3, lsl #0x10
	ldr r0, [r7]
	mov r1, r4
	mov r2, r2, asr #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiss
	ldr r1, [sp, #0x2c]
	ldr r2, [sp, #0x28]
	mov r3, r4
	mov r2, r2, lsl #0x10
	ldr r0, _0211B184 ; =gSprButtonCtrl
	str r1, [sp]
	mov r4, #1
	ldr r0, [r0]
	mov r1, r4
	mov r2, r2, lsr #0x10
	bl _ZN14CSprButtonCtrl14addPlaneButtonEttii
	movs r8, r0
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldrb r0, [sp, #0x34]
	strb r4, [r8, #0x11]
	ldrh r7, [sp, #0x30]
	strb r0, [r8, #0x10]
	strb r5, [r8, #0xf]
	mov r1, r5
	mov r2, r4
	mov r3, r5
	add r0, r8, #0x3a
	strh r7, [r8, #0xc]
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	mov r1, r5
	mov r2, r6
	mov r3, r5
	add r0, r8, #0x3a
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r1, r5
	mov r2, r4
	add r0, r8, #0x3e
	mov r3, r5
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r8, #0x3e
	mov r1, r5
	add r2, r6, #1
	mov r3, r5
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	mov r2, r4
	add r0, r8, #0x42
	mov r1, r5
	mov r3, r5
	bl _ZN14CSprButtonCtrl15setGraphicValidEP19SButtonGraphicParamiii
	add r0, r8, #0x42
	add r2, r6, #2
	mov r1, r5
	mov r3, r5
	bl _ZN14CSprButtonCtrl10setGraphicEP19SButtonGraphicParamiii
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211B180: .word g3DPlaneCtrl
_0211B184: .word gSprButtonCtrl
	arm_func_end FUN_ov91_0211afc0

	arm_func_start VsComOpponentMenuCreateConfirmButton
VsComOpponentMenuCreateConfirmButton: ; 0x0211B188
	stmfd sp!, {r4, lr}
	sub sp, sp, #0x18
	mov r1, #0xa0
	str r1, [sp]
	mov r1, #0xa8
	str r1, [sp, #4]
	mov r1, #1
	str r1, [sp, #8]
	mov r2, #0x1e
	str r2, [sp, #0xc]
	mov r4, r0
	str r1, [sp, #0x10]
	mov r3, #0
	mov r2, #2
	str r3, [sp, #0x14]
	bl FUN_ov91_0211afc0
	mov r0, r4
	bl VsComOpponentMenuRefreshConfirmButton
	add sp, sp, #0x18
	ldmfd sp!, {r4, pc}
	arm_func_end VsComOpponentMenuCreateConfirmButton

	arm_func_start VsComOpponentMenuRefreshConfirmButton
VsComOpponentMenuRefreshConfirmButton: ; 0x0211B1D8
	stmfd sp!, {r4, r5, r6, lr}
	ldr r1, _0211B21C ; =gSprButtonCtrl
	mov r6, r0
	mov r5, #1
	ldr r0, [r1]
	mov r1, r5
	bl _ZN14CSprButtonCtrl10findButtonEt
	movs r4, r0
	ldmeqfd sp!, {r4, r5, r6, pc}
	mov r0, r6
	bl FUN_ov91_0211b220
	cmp r0, #0
	movne r5, #0
	mov r0, r4
	strb r5, [r4, #0x10]
	bl FUN_ov16_0210e69c
	ldmfd sp!, {r4, r5, r6, pc}
_0211B21C: .word gSprButtonCtrl
	arm_func_end VsComOpponentMenuRefreshConfirmButton

	arm_func_start FUN_ov91_0211b220
FUN_ov91_0211b220: ; 0x0211B220
	stmfd sp!, {r3, lr}
	ldr r1, [r0, #0x14]
	bl _ZN18CVsComOpponentMenu15getOpponentTeamEi
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_ov91_0211b220

	arm_func_start VsComOpponentMenuCreateBackButton
VsComOpponentMenuCreateBackButton: ; 0x0211B23C
	stmfd sp!, {r4, lr}
	sub sp, sp, #0x18
	mov r1, #0xd0
	str r1, [sp]
	mov r1, #0xa8
	str r1, [sp, #4]
	mov r1, #2
	str r1, [sp, #8]
	mov r2, #0x1e
	str r2, [sp, #0xc]
	mov r4, r0
	str r1, [sp, #0x10]
	mov r3, #0
	mov r2, #3
	str r3, [sp, #0x14]
	bl FUN_ov91_0211afc0
	mov r0, r4
	bl VsComOpponentMenuRefreshBackButton
	add sp, sp, #0x18
	ldmfd sp!, {r4, pc}
	arm_func_end VsComOpponentMenuCreateBackButton

	arm_func_start VsComOpponentMenuRefreshBackButton
VsComOpponentMenuRefreshBackButton: ; 0x0211B28C
	stmfd sp!, {r3, lr}
	ldr r0, _0211B2B8 ; =gSprButtonCtrl
	mov r1, #2
	ldr r0, [r0]
	bl _ZN14CSprButtonCtrl10findButtonEt
	cmp r0, #0
	ldmeqfd sp!, {r3, pc}
	mov r1, #0
	strb r1, [r0, #0x10]
	bl FUN_ov16_0210e69c
	ldmfd sp!, {r3, pc}
_0211B2B8: .word gSprButtonCtrl
	arm_func_end VsComOpponentMenuRefreshBackButton

	arm_func_start VsComOpponentMenuResetButtons
VsComOpponentMenuResetButtons: ; 0x0211B2BC
	stmfd sp!, {r3, r4, r5, lr}
	ldrb r1, [r0, #0x11]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _0211B2F8 ; =gBgMenuManager
	mov r5, #0
	strb r5, [r0, #0x11]
	mov r0, r4
	mov r1, r5
	mov r2, r5
	bl _ZN14CBgMenuManager9deleteAllE12EngineSelectt
	mov r0, r4
	mov r1, r5
	bl _ZN14CBgMenuManager14updateGraphicsE12EngineSelect
	ldmfd sp!, {r3, r4, r5, pc}
_0211B2F8: .word gBgMenuManager
	arm_func_end VsComOpponentMenuResetButtons

	arm_func_start VsComOpponentMenuCreateBackdrop
VsComOpponentMenuCreateBackdrop: ; 0x0211B2FC
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	add r0, r7, #0x5000
	ldr r0, [r0, #0x618]
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r4, _0211B380 ; =g3DPlaneCtrl
	mov r5, #1
	ldr r0, [r4]
	mov r1, r5
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6createEib
	mov r6, r0
	add r0, r7, #0x5000
	str r6, [r0, #0x618]
	ldr r3, [r0, #0x1f0]
	ldr r0, [r4]
	mov r1, r6
	mov r2, r5
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r5, #0
	ldr r0, [r4]
	mov r1, r6
	mov r2, r5
	mov r3, r5
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	ldr r0, [r4]
	mov r1, r6
	sub r3, r5, #1
	mov r2, #0x12c
	bl _ZN12C3DPlaneCtrl15setDepthStepAllEiii
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211B380: .word g3DPlaneCtrl
	arm_func_end VsComOpponentMenuCreateBackdrop

	arm_func_start VsComOpponentMenuCreateGrid
VsComOpponentMenuCreateGrid: ; 0x0211B384
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	add r0, r10, #0x5000
	ldr r0, [r0, #0x628]
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r5, _0211B4F0 ; =g3DPlaneCtrl
	ldr r1, [r10, #0x74]
	ldr r0, [r5]
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6createEib
	mov r7, r0
	add r0, r10, #0x5000
	ldr r2, [r0, #0x204]
	str r7, [r0, #0x628]
	ldr r0, [r5]
	mov r1, r7
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	mov r4, #0
	ldr r0, [r5]
	mov r1, r7
	mov r2, r4
	mov r3, r4
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	ldr r0, [r5]
	mov r1, r7
	mov r2, #0x104
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	ldr r0, [r5]
	mov r1, r7
	mov r2, #2
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	b _0211B440
_0211B40C:
	add r0, r10, r4, lsl #1
	ldrh r0, [r0, #0x78]
	cmp r0, #0
	beq _0211B43C
	add r0, r10, r4, lsl #2
	add r0, r0, #0x5000
	ldr r3, [r0, #0x218]
	ldr r0, [r5]
	mov r1, r7
	add r2, r4, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
_0211B43C:
	add r4, r4, #1
_0211B440:
	ldr r0, [r10, #0x74]
	cmp r4, r0
	blt _0211B40C
	mov r9, #0
	mov r6, #1
	ldr r4, _0211B4F4 ; =0x66666667
	ldr r5, _0211B4F0 ; =g3DPlaneCtrl
	mov r11, #0x28
	b _0211B4E4
_0211B464:
	smull r2, r1, r4, r9
	mov r0, r9, lsr #0x1f
	add r1, r0, r1, asr #1
	mov r2, #5
	smull r1, r3, r2, r1
	smull r3, r2, r4, r9
	add r2, r0, r2, asr #1
	sub r1, r9, r1
	add r0, r10, r2, lsl #7
	add r0, r0, r1
	ldrb r8, [r0, #0x478]
	mov r0, #0x28
	mul r0, r2, r0
	add r0, r0, #0x10
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	mul r0, r1, r11
	add r0, r0, #0x20
	mov r0, r0, lsl #0x10
	mov r3, r0, asr #0x10
	ldr r0, [r5]
	mov r1, r7
	mov r2, r8
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r6, [sp]
	ldr r0, [r5]
	mov r2, r8
	mov r1, r7
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r9, r9, #1
_0211B4E4:
	cmp r9, #0xa
	blt _0211B464
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211B4F0: .word g3DPlaneCtrl
_0211B4F4: .word 0x66666667
	arm_func_end VsComOpponentMenuCreateGrid

	arm_func_start VsComOpponentMenuCreateTeamPlanes
VsComOpponentMenuCreateTeamPlanes: ; 0x0211B4F8
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r0
	ldrh r0, [r6, #0xc]
	mov r5, #1
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrb r0, [r6, #0x10]
	ldr r4, _0211B704 ; =g3DPlaneCtrl
	add r0, r0, #6
	add r0, r6, r0, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8isInVramEi
	cmp r0, #0
	bne _0211B580
	ldrb r1, [r6, #0x10]
	ldr r0, [r4]
	mov r2, #0xe
	add r1, r1, #6
	add r1, r6, r1, lsl #2
	add r1, r1, #0x5000
	ldr r1, [r1, #0x1f0]
	mov r3, #3
	bl _ZN12C3DPlaneCtrl17convertTilesToTexEii8GXTexFmt
	ldrb r1, [r6, #0x10]
	mov r2, #0
	ldr r0, [r4]
	add r1, r1, #6
	add r1, r6, r1, lsl #2
	add r1, r1, #0x5000
	ldr r1, [r1, #0x1f0]
	mov r3, r2
	bl _ZN10C3DSprFile10loadToVramEihi
_0211B580:
	ldrb r0, [r6, #0x10]
	ldr r4, _0211B704 ; =g3DPlaneCtrl
	add r0, r0, #8
	add r0, r6, r0, lsl #2
	add r0, r0, #0x5000
	ldr r1, [r0, #0x1f0]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8isInVramEi
	cmp r0, #0
	bne _0211B5F0
	ldrb r1, [r6, #0x10]
	ldr r0, [r4]
	mov r2, #8
	add r1, r1, #8
	add r1, r6, r1, lsl #2
	add r1, r1, #0x5000
	ldr r1, [r1, #0x1f0]
	mov r3, #3
	bl _ZN12C3DPlaneCtrl17convertTilesToTexEii8GXTexFmt
	ldrb r1, [r6, #0x10]
	mov r2, #0
	ldr r0, [r4]
	add r1, r1, #8
	add r1, r6, r1, lsl #2
	add r1, r1, #0x5000
	ldr r1, [r1, #0x1f0]
	mov r3, r2
	bl _ZN10C3DSprFile10loadToVramEihi
_0211B5F0:
	add r0, r6, #0x5000
	ldr r0, [r0, #0x630]
	cmp r0, #0
	bne _0211B61C
	ldr r0, _0211B704 ; =g3DPlaneCtrl
	mov r1, #2
	ldr r0, [r0]
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r6, #0x5000
	str r0, [r1, #0x630]
_0211B61C:
	ldrb r1, [r6, #0x10]
	add r0, r6, #0x5000
	ldr r7, _0211B704 ; =g3DPlaneCtrl
	add r1, r1, #6
	add r1, r6, r1, lsl #2
	add r1, r1, #0x5000
	ldr r4, [r0, #0x630]
	ldr r3, [r1, #0x1f0]
	ldr r0, [r7]
	mov r1, r4
	mov r2, r5
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	ldr r0, [r7]
	mov r1, r4
	mov r2, r5
	mov r3, #0x118
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	mov r0, #0x78
	str r0, [sp]
	ldr r0, [r7]
	mov r1, r4
	mov r2, r5
	mov r3, #0x68
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r7]
	mov r1, r4
	add r2, r5, #1
	ldrb r3, [r6, #0x10]
	add r3, r3, #8
	add r3, r6, r3, lsl #2
	add r3, r3, #0x5000
	ldr r3, [r3, #0x1f0]
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	ldr r0, [r7]
	mov r1, r4
	add r2, r5, #1
	mov r3, #0x104
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r2, r5, #1
	mov r0, #0x60
	str r0, [sp]
	ldr r0, [r7]
	mov r1, r4
	mov r3, #0x20
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r7]
	mov r1, r4
	mov r2, #0
	mov r3, r2
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	ldr r0, [r7]
	mov r1, r4
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl10setFlagAllEitb
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211B704: .word g3DPlaneCtrl
	arm_func_end VsComOpponentMenuCreateTeamPlanes

	arm_func_start VsComOpponentMenuRefreshSelectedTeam
VsComOpponentMenuRefreshSelectedTeam: ; 0x0211B708
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldrh r1, [r4, #0xc]
	cmp r1, #0
	beq _0211B73C
	mov r1, #4
	bl VsComOpponentMenuSetPhase
	ldrb r1, [r4, #0x10]
	mov r0, r4
	eor r1, r1, #1
	strb r1, [r4, #0x10]
	bl VsComOpponentMenuLoadTeamSprites
	ldmfd sp!, {r4, pc}
_0211B73C:
	add r0, r4, #0x5000
	ldr r1, [r0, #0x630]
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	ldr r0, _0211B760 ; =g3DPlaneCtrl
	mov r2, #2
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	ldmfd sp!, {r4, pc}
_0211B760: .word g3DPlaneCtrl
	arm_func_end VsComOpponentMenuRefreshSelectedTeam
