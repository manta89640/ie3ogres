	.include "/macros/function.inc"
.public sprintf
.public _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
.public _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
.public _ZN30CMainAdventureScreenTaisenRule9copyRouteEv
.public _ZN30CMainAdventureScreenTaisenRule12releaseFilesEi
.public gRuleSpriteNames
.public gRuleArchiveData
.public gRuleSpriteFormat
.public g3DPlaneCtrl

	.text
	arm_func_start _ZN30CMainAdventureScreenTaisenRule11loadSpritesEv
_ZN30CMainAdventureScreenTaisenRule11loadSpritesEv: ; 0x02119F34
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xcc
	ldr r5, _0211A014 ; =0x0211C908
	add r4, sp, #0x9c
	mov r10, r0
	mov r8, r4
	ldmia r5!, {r0, r1, r2, r3}
	stmia r4!, {r0, r1, r2, r3}
	ldmia r5!, {r0, r1, r2, r3}
	stmia r4!, {r0, r1, r2, r3}
	ldmia r5, {r0, r1, r2, r3}
	stmia r4, {r0, r1, r2, r3}
	ldr r1, _0211A018 ; =0x0211C9D0
	add r0, sp, #0x1c
	bl sprintf
	mov r9, #0
	mov r6, r9
	mov r5, #1
	add r7, sp, #0x5c
	ldr r11, _0211A01C ; =0x0211C9F4
	ldr r4, _0211A020 ; =g3DPlaneCtrl
	b _02119FF0
_02119F8C:
	ldr r2, [r8, r9, lsl #2]
	mov r0, r7
	mov r1, r11
	bl sprintf
	ldr r1, [r10, #0x10]
	mov r0, r7
	add r2, sp, #0x18
	add r3, sp, #0x14
	bl _ZN7Archive19SFPGetOffsetAndSizeEPcS0_PlPm
	cmp r0, #0
	beq _02119FEC
	ldr r3, [sp, #0x14]
	ldr r2, [sp, #0x18]
	ldr r0, [r4]
	mov r1, #5
	str r6, [sp]
	stmib sp, {r5, r6}
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
	add r2, sp, #0x1c
	mov r3, r6
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	add r1, r10, r9, lsl #2
	str r0, [r1, #0x28]
_02119FEC:
	add r9, r9, #1
_02119FF0:
	cmp r9, #0xc
	blt _02119F8C
	mov r0, r10
	bl _ZN30CMainAdventureScreenTaisenRule9copyRouteEv
	mov r0, r10
	mov r1, #1
	bl _ZN30CMainAdventureScreenTaisenRule12releaseFilesEi
	add sp, sp, #0xcc
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211A014: .word gRuleSpriteNames
_0211A018: .word gRuleArchiveData
_0211A01C: .word gRuleSpriteFormat
_0211A020: .word g3DPlaneCtrl
	arm_func_end _ZN30CMainAdventureScreenTaisenRule11loadSpritesEv
