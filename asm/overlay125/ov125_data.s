	.include "/macros/function.inc"
	.public FX_Sqrt

	.rodata
	.global gPremiumItemBg0PacTable
gPremiumItemBg0PacTable:
	.word 3, 1
	.word 0, 0

	.global gPremiumItemSfpInit
gPremiumItemSfpInit:
	.word 0, 1
	.word 0, 2
	.word 0, 3
	.word sPremiumItemNumPac, 4
	.word sPremiumItemWinPac, 5
	.word 0, 0

	.section .init, 4
	arm_func_start sinit_CSubPlayScreenPremiumItem
sinit_CSubPlayScreenPremiumItem:
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _fx_data
	str r0, [r4, #4]
	ldr r0, _fx_c1
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #8]
	ldr r0, _fx_c2
	str r1, [r4, #0xc]
	str r0, [r4]
	add r0, r5, #0x4e0000
	str r0, [r4, #0x14]
	add r0, r1, #0x840000
	str r0, [r4, #0x10]
	ldmfd sp!, {r3, r4, r5, pc}
_fx_data: .word sPremiumItemFxData
_fx_c1: .word 0x00009CCD
_fx_c2: .word 0x0000EA3C
	arm_func_end sinit_CSubPlayScreenPremiumItem

	.section .sinit, 4
	.word sinit_CSubPlayScreenPremiumItem

	.data
sPremiumItemFxData:
	.space 24
sPremiumItemNumPac:
	.asciz "piup_n00.pac"
	.balign 4, 0
sPremiumItemWinPac:
	.asciz "piup_w00.pac"
	.balign 4, 0
