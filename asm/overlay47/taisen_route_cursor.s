	.include "/macros/function.inc"

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute12getMenuGroupEi
_ZN31CMainAdventureScreenTaisenRoute12getMenuGroupEi: ; 0x0211AEFC
	cmp r1, #4
	addls pc, pc, r1, lsl #2
	bx lr
_0211AF08: ; jump table
	b _0211AF1C ; case 0
	b _0211AF24 ; case 1
	b _0211AF24 ; case 2
	b _0211AF24 ; case 3
	b _0211AF24 ; case 4
_0211AF1C:
	mov r0, #0
	bx lr
_0211AF24:
	mov r0, #1
	bx lr
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute12getMenuGroupEi
