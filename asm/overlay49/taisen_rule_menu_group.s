	.include "/macros/function.inc"

	.text
	arm_func_start _ZN30CMainAdventureScreenTaisenRule12getMenuGroupEi
_ZN30CMainAdventureScreenTaisenRule12getMenuGroupEi: ; 0x0211A464
	cmp r1, #4
	addls pc, pc, r1, lsl #2
	bx lr
_0211A470: ; jump table
	b _0211A484 ; case 0
	b _0211A48C ; case 1
	b _0211A48C ; case 2
	b _0211A48C ; case 3
	b _0211A48C ; case 4
_0211A484:
	mov r0, #0
	bx lr
_0211A48C:
	mov r0, #1
	bx lr
	arm_func_end _ZN30CMainAdventureScreenTaisenRule12getMenuGroupEi
