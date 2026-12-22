	.include "/macros/function.inc"
.public _Z17BuildPracticePathPcPKcii
.public _ZTV31CMainAdventureScreenTaisenRoute
.public gTaisenRouteBackgroundNameFormat
.public gTaisenRouteGameFolder
.public gTaisenRouteIndex

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRouteC1EP14CScreenManager
_ZN31CMainAdventureScreenTaisenRouteC1EP14CScreenManager: ; 0x0211E17C
	stmfd sp!, {r3, r4, r5, lr}
	ldr r3, _0211E298 ; =0x0211F9B0
	mov r4, r0
	str r3, [r4]
	ldr r2, _0211E29C ; =0x02099E8E
	mov r5, r1
	add r0, r4, #0x8f
	ldrb r2, [r2]
	ldr r1, _0211E2A0 ; =0x0211FBA4
	add r0, r0, #0x1300
	mov r3, #1
	bl _Z17BuildPracticePathPcPKcii
	mov r3, #0
	ldr r1, _0211E2A4 ; =0x0211FBAC
	add r0, r4, #0x1000
	str r1, [r0, #0x3d0]
	str r5, [r4, #0x4c]
	strb r3, [r4, #0x50]
	mov r12, r3
	mov r1, #1
_0211E1CC:
	add r2, r4, r3, lsl #2
	add r0, r4, r3
	str r12, [r2, #0x54]
	add r3, r3, #1
	strb r1, [r0, #0x5c]
	cmp r3, #2
	blt _0211E1CC
	add r0, r4, #0x1000
	add r1, r4, #0x1300
	add r2, r4, #0x400
	mov r3, #0x100
	strh r12, [r1, #0x54]
	strb r12, [r4, #0x40e]
	str r12, [r4, #0x410]
	str r12, [r4, #0x414]
	strb r12, [r0, #0x358]
	strb r12, [r0, #0x356]
	strb r12, [r0, #0x357]
	strb r12, [r0, #0x359]
	str r12, [r0, #0x350]
	strh r12, [r2, #0x1a]
	strb r12, [r4, #0x418]
	str r12, [r4, #0x3f4]
	str r12, [r4, #0x3f8]
	str r12, [r4, #4]
	str r12, [r4, #8]
	str r3, [r4, #0xc]
	str r12, [r4, #0x10]
	mov r1, #0
_0211E240:
	add r0, r4, r12, lsl #2
	add r12, r12, #1
	str r1, [r0, #0x98]
	cmp r12, #0x26
	blo _0211E240
	mov r3, #0
_0211E258:
	add r0, r4, r1
	add r0, r0, #0x1000
	add r1, r1, #1
	strb r3, [r0, #0x338]
	cmp r1, #9
	blo _0211E258
	add r1, r4, #0x1000
	mvn r2, #0
	mov r0, r4
	strb r3, [r1, #0x341]
	str r2, [r1, #0x344]
	str r2, [r1, #0x360]
	strb r3, [r1, #0x368]
	str r2, [r1, #0x36c]
	strb r3, [r4, #0x41c]
	ldmfd sp!, {r3, r4, r5, pc}
_0211E298: .word _ZTV31CMainAdventureScreenTaisenRoute+8
_0211E29C: .word gTaisenRouteIndex
_0211E2A0: .word gTaisenRouteGameFolder
_0211E2A4: .word gTaisenRouteBackgroundNameFormat
	arm_func_end _ZN31CMainAdventureScreenTaisenRouteC1EP14CScreenManager
