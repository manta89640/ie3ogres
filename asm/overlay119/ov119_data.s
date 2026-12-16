
	.include "/macros/function.inc"
	.include "/include/overlay119.inc"

	.rodata
	.global gWcPackEntries
	.global gWcPackEntriesBase
gWcPackEntries:
gWcPackEntriesBase:
	.word sWcBg00Pac
	.word 1
	.word sWcLevelPac
	.word 2
	.word sWcWin00Pac
	.word 3
	.word sWcTitle00Pac
	.word 4
	.word sWcWin03Pac
	.word 6
	.word 0
	.word 0

	.section .init, 4
	arm_func_start __sinit_CSubPlayScreenWc_cpp
__sinit_CSubPlayScreenWc_cpp:
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, _WcFxConstantsAddr
	str r0, [r4, #0x14]
	ldr r0, _SqrtGravityArg
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #4]
	ldr r0, _BallisticScale
	str r1, [r4, #8]
	str r0, [r4, #0xc]
	add r0, r5, #0x4e0000
	str r0, [r4, #0x10]
	add r0, r1, #0x840000
	str r0, [r4]
	ldmfd sp!, {r3, r4, r5, pc}
_WcFxConstantsAddr: .word WcFxConstants
_SqrtGravityArg: .word 0x00009CCD
_BallisticScale: .word 0x0000EA3C
	arm_func_end __sinit_CSubPlayScreenWc_cpp

	.section .sinit, 4
	.word __sinit_CSubPlayScreenWc_cpp

	.data
WcFxConstants:
	.space 0x18
sWcWin00Pac:
	.asciz "wmu_w00.pac"
	.balign 4
sWcTitle00Pac:
	.asciz "wmu_t00.pac"
	.balign 4
sWcLevelPac:
	.asciz "wc_level.pac"
	.balign 4
sWcWin03Pac:
	.asciz "wmup_w03.pac"
	.balign 4
sWcBg00Pac:
	.asciz "wmup_bg00.pac"
	.balign 4
