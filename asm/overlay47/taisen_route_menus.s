	.include "/macros/function.inc"
.public _ZN31CMainAdventureScreenTaisenRoute20releaseNoticeTextureEv
.public _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
.public TaisenRouteBuildMap
.public TaisenRouteBuildConfirmation
.public TaisenRouteBuildRecruitDialog
.public TaisenRouteBuildNotice
.public _ZN14CSprButtonCtrl11removeGroupEt
.public gSprButtonCtrl

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute11rebuildMenuEi
_ZN31CMainAdventureScreenTaisenRoute11rebuildMenuEi: ; 0x0211ACF8
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #0x14
	ldr r5, _0211AEA8 ; =gSprButtonCtrl
	mov r4, r0
	ldr r0, [r5]
	mov r6, r1
	mov r1, #2
	bl _ZN14CSprButtonCtrl11removeGroupEt
	ldr r0, [r5]
	mov r1, #3
	bl _ZN14CSprButtonCtrl11removeGroupEt
	ldr r0, [r5]
	mov r1, #4
	bl _ZN14CSprButtonCtrl11removeGroupEt
	ldr r0, [r5]
	mov r1, #5
	bl _ZN14CSprButtonCtrl11removeGroupEt
	ldr r0, [r5]
	mov r1, #6
	bl _ZN14CSprButtonCtrl11removeGroupEt
	ldr r0, [r5]
	mov r1, #7
	bl _ZN14CSprButtonCtrl11removeGroupEt
	mov r0, r4
	bl _ZN31CMainAdventureScreenTaisenRoute20releaseNoticeTextureEv
	cmp r6, #4
	addls pc, pc, r6, lsl #2
	b _0211AEA0
_0211AD68: ; jump table
	b _0211AD7C ; case 0
	b _0211ADA8 ; case 1
	b _0211ADF0 ; case 2
	b _0211AE38 ; case 3
	b _0211AE78 ; case 4
_0211AD7C:
	mov r0, r4
	add r1, r4, #0x2a0
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	mov r0, r4
	add r1, r4, #0x348
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	mov r0, r4
	add r1, r4, #0x1f8
	bl TaisenRouteBuildMap
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211ADA8:
	mov r0, r4
	add r1, r4, #0x348
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	mov r0, #0x48
	str r0, [sp]
	mov r1, #0xb0
	str r1, [sp, #4]
	str r0, [sp, #8]
	str r1, [sp, #0xc]
	mov r5, #0x60
	mov r0, r4
	add r1, r4, #0x2a0
	mov r2, #0x22
	mov r3, #0x30
	str r5, [sp, #0x10]
	bl TaisenRouteBuildConfirmation
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211ADF0:
	mov r0, r4
	add r1, r4, #0x348
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	mov r0, #0x48
	str r0, [sp]
	mov r1, #0xb0
	str r1, [sp, #4]
	str r0, [sp, #8]
	str r1, [sp, #0xc]
	mov r5, #0x60
	mov r0, r4
	add r1, r4, #0x2a0
	mov r2, #0x21
	mov r3, #0x18
	str r5, [sp, #0x10]
	bl TaisenRouteBuildConfirmation
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211AE38:
	mov r0, r4
	add r1, r4, #0x348
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	mov r0, #0x38
	str r0, [sp]
	mov r1, #0x68
	str r1, [sp, #4]
	mov r5, #0x67
	mov r0, r4
	add r1, r4, #0x2a0
	mov r2, #0x24
	mov r3, #0x10
	str r5, [sp, #8]
	bl TaisenRouteBuildRecruitDialog
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211AE78:
	mov r0, r4
	add r1, r4, #0x348
	bl _ZN31CMainAdventureScreenTaisenRoute12destroyGroupEP21TaisenRoutePlaneGroup
	mov r5, #0x30
	mov r0, r4
	add r1, r4, #0x2a0
	mov r2, #0x25
	mov r3, #0x10
	str r5, [sp]
	bl TaisenRouteBuildNotice
_0211AEA0:
	add sp, sp, #0x14
	ldmfd sp!, {r3, r4, r5, r6, pc}
_0211AEA8: .word gSprButtonCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute11rebuildMenuEi
