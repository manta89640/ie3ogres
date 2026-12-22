
	.include "/macros/function.inc"
	.include "/include/overlay119.inc"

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
