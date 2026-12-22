	.include "/macros/function.inc"
	.public _ZdlPv

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRouteD1Ev
_ZN31CMainAdventureScreenTaisenRouteD1Ev: ; 0x0211F60C
	bx lr
	arm_func_end _ZN31CMainAdventureScreenTaisenRouteD1Ev

	arm_func_start _ZN31CMainAdventureScreenTaisenRouteD0Ev
_ZN31CMainAdventureScreenTaisenRouteD0Ev: ; 0x0211F610
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl _ZdlPv
	mov r0, r4
	ldmfd sp!, {r4, pc}
	arm_func_end _ZN31CMainAdventureScreenTaisenRouteD0Ev
