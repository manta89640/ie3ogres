	.include "/macros/function.inc"
	.public _ZdlPv

	.text
	arm_func_start _ZN30CMainAdventureScreenTaisenRuleD1Ev
_ZN30CMainAdventureScreenTaisenRuleD1Ev: ; 0x0211C6D8
	bx lr
	arm_func_end _ZN30CMainAdventureScreenTaisenRuleD1Ev

	arm_func_start _ZN30CMainAdventureScreenTaisenRuleD0Ev
_ZN30CMainAdventureScreenTaisenRuleD0Ev: ; 0x0211C6DC
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl _ZdlPv
	mov r0, r4
	ldmfd sp!, {r4, pc}
	arm_func_end _ZN30CMainAdventureScreenTaisenRuleD0Ev
