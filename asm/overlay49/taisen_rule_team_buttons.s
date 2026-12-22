	.include "/macros/function.inc"
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public g3DPlaneCtrl

	.text
	arm_func_start _ZN30CMainAdventureScreenTaisenRule18refreshTeamButtonsEv
_ZN30CMainAdventureScreenTaisenRule18refreshTeamButtonsEv: ; 0x0211BDF8
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #4
	mov r5, r0
	ldr r1, [r5, #0x204]
	ldr r0, [r5, #0x200]
	cmp r1, r0
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	mov r4, #0
	mov r8, r4
	mov r7, #1
	ldr r6, _0211BE8C ; =g3DPlaneCtrl
	b _0211BE74
_0211BE2C:
	cmp r4, #2
	bgt _0211BE40
	ldr r0, [r5, #0x200]
	add r1, r4, r4, lsl #1
	b _0211BE4C
_0211BE40:
	sub r1, r4, #3
	ldr r0, [r5, #0x200]
	add r1, r1, r1, lsl #1
_0211BE4C:
	add r3, r1, #2
	cmp r4, r0
	addeq r3, r1, #1
	str r8, [sp]
	add r1, r5, r4, lsl #2
	ldr r0, [r6]
	ldr r1, [r1, #0x60]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add r4, r4, #1
_0211BE74:
	cmp r4, #5
	blt _0211BE2C
	ldr r0, [r5, #0x200]
	str r0, [r5, #0x204]
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0211BE8C: .word g3DPlaneCtrl
	arm_func_end _ZN30CMainAdventureScreenTaisenRule18refreshTeamButtonsEv
