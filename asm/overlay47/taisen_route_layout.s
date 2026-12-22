	.include "/macros/function.inc"

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute20restoreNodeSelectionEj
_ZN31CMainAdventureScreenTaisenRoute20restoreNodeSelectionEj: ; 0x0211A3C8
	cmp r1, #0x21
	bxhs lr
	and r12, r1, #0xff
	mov r2, #0x4a
	mla r3, r12, r2, r0
	strb r1, [r0, #0x40e]
	strb r1, [r0, #0x40f]
	ldrb r2, [r3, #0x453]
	str r2, [r0, #0x410]
	ldrb r1, [r3, #0x453]
	add r2, r0, r2, lsl #3
	str r1, [r0, #0x414]
	ldr r1, [r2, #4]
	str r1, [r0, #0x3f4]
	ldr r1, [r2, #8]
	str r1, [r0, #0x3f8]
	bx lr
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute20restoreNodeSelectionEj
