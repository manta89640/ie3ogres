	.include "/macros/function.inc"
	.public FX_Sqrt

	.rodata
	.global gPremiumUnitBg0PacTable
gPremiumUnitBg0PacTable:
	.word 2, 1
	.word 3, 2
	.word 4, 2
	.word 5, 2
	.word 6, 3
	.word 7, 2
	.word 8, 2
	.word 9, 2
	.word 11, 4
	.word 12, 4
	.word 13, 5
	.word 14, 5
	.word 0, 0

	.global gPremiumUnitSfpInit
gPremiumUnitSfpInit:
	.word 0, 1
	.word 0, 2
	.word 0, 3
	.word sPsupF01, 4
	.word 0, 5
	.word sPsupF03, 6
	.word sPsupN00, 7
	.word sPsupN01, 8
	.word sPsupN02, 9
	.word 0, 10
	.word sPsupZ01, 11
	.word sPsupZ02, 12
	.word sPsupZ03, 13
	.word sPsupZ04, 14
	.word 0, 0

	.section .init, 4
	arm_func_start sinit_CSubPlayScreenPremiumUnit
sinit_CSubPlayScreenPremiumUnit:
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _fx_data
	str r0, [r4, #0xc]
	ldr r0, _fx_c1
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #4]
	ldr r0, _fx_c2
	str r1, [r4, #0x14]
	str r0, [r4, #8]
	add r0, r5, #0x4e0000
	str r0, [r4, #0x10]
	add r0, r1, #0x840000
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_fx_data: .word sPremiumUnitFxData
_fx_c1: .word 0x00009CCD
_fx_c2: .word 0x0000EA3C
	arm_func_end sinit_CSubPlayScreenPremiumUnit

	.section .sinit, 4
	.word sinit_CSubPlayScreenPremiumUnit

	.data
sPremiumUnitFxData:
	.space 24
sPsupZ01:
	.asciz "psup_z01.pac"
	.balign 4, 0
sPsupF01:
	.asciz "psup_f01.pac"
	.balign 4, 0
sPsupZ02:
	.asciz "psup_z02.pac"
	.balign 4, 0
sPsupF03:
	.asciz "psup_f03.pac"
	.balign 4, 0
sPsupN00:
	.asciz "psup_n00.pac"
	.balign 4, 0
sPsupZ03:
	.asciz "psup_z03.pac"
	.balign 4, 0
sPsupN01:
	.asciz "psup_n01.pac"
	.balign 4, 0
sPsupN02:
	.asciz "psup_n02.pac"
	.balign 4, 0
sPsupZ04:
	.asciz "psup_z04.pac"
	.balign 4, 0
