
	.include "/macros/function.inc"
	.include "/include/overlay132.inc"

	.text
	arm_func_start _ZN9CUtilGame20isUnitFacingNearBallEP4Unitt
_ZN9CUtilGame20isUnitFacingNearBallEP4Unitt: ; 0x021413B4
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r4, _02141438 ; =0x0209A2C0
	mov r6, r1
	mov r1, r4
	mov r7, r0
	mov r5, r2
	bl _ZN9CUtilGame16hasBallTargetPosEP9BallState
	ldr r1, [r6, #0x84]
	cmp r0, #0
	ldrne r4, _0214143C ; =0x0209A2D8
	ldr r2, [r1, #4]
	ldr r0, [r4, #4]
	ldr r3, [r1]
	ldr r1, [r4]
	sub r0, r0, r2
	sub r1, r1, r3
	bl FX_Atan2Idx
	ldr r2, [r6, #0x84]
	mov r1, r0
	ldrh r0, [r2, #0x18]
	mov r2, r5
	bl _Z18IsAngleWithinRangettt
	cmp r0, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r1, [r6, #0x84]
	mov r0, r7
	mov r2, r4
	bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
	cmp r0, #0x30000
	movlt r0, #1
	movge r0, #0
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02141438: .word gBall
_0214143C: .word gBallTargetPos
	arm_func_end _ZN9CUtilGame20isUnitFacingNearBallEP4Unitt

