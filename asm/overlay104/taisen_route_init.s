	.include "/macros/function.inc"
	.public FX_Sqrt

	.section .init, 4
	arm_func_start initTaisenRouteConstants
initTaisenRouteConstants: ; 0x0212610C
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0x2000
	mov r0, r5
	bl FX_Sqrt
	ldr r4, routeConstantsPtr ; =0x02126180
	str r0, [r4, #0x14]
	ldr r0, routeGravity ; =0x00009CCD
	bl FX_Sqrt
	mov r1, #0x800
	str r0, [r4, #8]
	ldr r0, routeBallisticScale ; =0x0000EA3C
	str r1, [r4, #0x10]
	str r0, [r4]
	add r0, r5, #0x4e0000
	str r0, [r4, #4]
	add r0, r1, #0x840000
	str r0, [r4, #0xc]
	ldmfd sp!, {r3, r4, r5, pc}
routeConstantsPtr: .word gTaisenRouteConstants
routeGravity: .word 0x00009CCD
routeBallisticScale: .word 0x0000EA3C
	arm_func_end initTaisenRouteConstants

	.section .sinit, 4
sTaisenRouteInitializer:
	.word initTaisenRouteConstants

	.data
	.global gTaisenRouteConstants
gTaisenRouteConstants:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
