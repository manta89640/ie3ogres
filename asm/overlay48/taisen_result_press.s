	.include "/macros/function.inc"
	.public gSprButtonCtrl
	.public _ZN14CSprButtonCtrl10findButtonEt

	.text
	arm_func_start _ZN32CMainAdventureScreenTaisenResult11pressButtonEi
_ZN32CMainAdventureScreenTaisenResult11pressButtonEi: ; 0x0211AC78
	stmfd sp!, {r4, lr}
	mov r4, r1
	cmp r4, #0
	ldmlefd sp!, {r4, pc}
	ldr r0, _0211ACA0 ; =gSprButtonCtrl
	mov r1, r4, lsl #0x10
	ldr r0, [r0]
	mov r1, r1, lsr #0x10
	bl _ZN14CSprButtonCtrl10findButtonEt
	ldmfd sp!, {r4, pc}
_0211ACA0: .word gSprButtonCtrl
	arm_func_end _ZN32CMainAdventureScreenTaisenResult11pressButtonEi
