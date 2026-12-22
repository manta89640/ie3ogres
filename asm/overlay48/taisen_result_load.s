	.include "/macros/function.inc"
	.public sprintf
	.public g3DPlaneCtrl
	.public gResultSpriteNames
	.public gResultSpriteFormat
	.public gResultArchiveData
	.public _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
	.public _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm

	.text
	arm_func_start _ZN32CMainAdventureScreenTaisenResult11loadSpritesEv
_ZN32CMainAdventureScreenTaisenResult11loadSpritesEv: ; 0x02119FB4
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x21c
	ldr r1, _0211A064 ; =0x0211B358
	mov r10, r0
	add r0, sp, #0x1c
	bl sprintf
	mov r9, #0
	add r4, r10, #0x5000
	mov r6, r9
	mov r5, #1
	add r8, sp, #0x11c
	ldr r7, _0211A068 ; =0x0211B218
	ldr r11, _0211A06C ; =g3DPlaneCtrl
	b _0211A054
_02119FEC:
	ldr r2, [r7, r9, lsl #2]
	ldr r1, _0211A070 ; =0x0211B37C
	mov r0, r8
	bl sprintf
	ldr r1, [r4, #0x5ec]
	mov r0, r8
	add r2, sp, #0x18
	add r3, sp, #0x14
	bl _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
	cmp r0, #0
	beq _0211A050
	ldr r3, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r0, [r11]
	mov r1, #5
	str r6, [sp]
	stmib sp, {r5, r6}
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
	add r2, sp, #0x1c
	mov r3, r6
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	add r1, r10, r9, lsl #2
	add r1, r1, #0x5000
	str r0, [r1, #0x5f8]
_0211A050:
	add r9, r9, #1
_0211A054:
	cmp r9, #0xa
	blt _02119FEC
	add sp, sp, #0x21c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A064: .word gResultArchiveData
_0211A068: .word gResultSpriteNames
_0211A06C: .word g3DPlaneCtrl
_0211A070: .word gResultSpriteFormat
	arm_func_end _ZN32CMainAdventureScreenTaisenResult11loadSpritesEv
