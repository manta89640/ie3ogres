	.include "/macros/function.inc"
.public _ZN30CMainAdventureScreenTaisenRule15configureButtonEiittiiiiiiit
.public _ZN30CMainAdventureScreenTaisenRule11createPlaneEP21TaisenRoutePlaneGroupPiji
.public _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
.public _ZN12C3DPlaneCtrl6setPosEiiss
.public _ZN12C3DPlaneCtrl6setTexEiih
.public _ZN12C3DPlaneCtrl8setDepthEiij
.public _ZN14CSprButtonCtrl11removeGroupEt
.public _ZN30CMainAdventureScreenTaisenRule12destroyGroupEP21TaisenRoutePlaneGroup
.public g3DPlaneCtrl
.public gSprButtonCtrl

	.text
	arm_func_start _ZN30CMainAdventureScreenTaisenRule18buildSavedTeamMenuEP21TaisenRoutePlaneGroupississ
_ZN30CMainAdventureScreenTaisenRule18buildSavedTeamMenuEP21TaisenRoutePlaneGroupississ: ; 0x0211AA78
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x28
	mov r4, #0
	mov r10, r0
	str r4, [sp, #0x24]
	mov r9, r1
	mov r8, r2
	mov r11, r3
	bl _ZN30CMainAdventureScreenTaisenRule12destroyGroupEP21TaisenRoutePlaneGroup
	ldr r0, [r10, #0xc]
	mov r7, #1
	str r0, [r9, #0x1c]
	mov r0, #0x1e
	str r0, [r9, #0xa4]
	mov r0, r4
	str r0, [r9]
	ldr r4, _0211AD80 ; =gSprButtonCtrl
	str r0, [r10, #0x208]
	ldr r0, [r4]
	mov r1, r7
	bl _ZN14CSprButtonCtrl11removeGroupEt
	mov r6, #2
	ldr r0, [r4]
	mov r1, r6
	bl _ZN14CSprButtonCtrl11removeGroupEt
	mov r0, r10
	mov r1, r9
	mov r3, #0
	add r2, sp, #0x24
	str r7, [sp]
	bl _ZN30CMainAdventureScreenTaisenRule11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r5, r0
	ldr r4, _0211AD84 ; =g3DPlaneCtrl
	mov r1, r5
	ldr r0, [r4]
	mov r2, r7
	mov r3, #0x1e
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r0, r10, r8, lsl #2
	ldr r1, [r0, #0x28]
	ldr r0, [r4]
	and r3, r1, #0xff
	mov r1, r5
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, r7
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r0, [sp, #0x50]
	mov r1, r5
	mov r3, r11
	str r0, [sp]
	ldr r0, [r4]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r7, [sp]
	mov r0, r10
	mov r1, r9
	add r2, sp, #0x24
	mov r3, #0
	bl _ZN30CMainAdventureScreenTaisenRule11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r5, r0
	ldr r0, [r4]
	mov r3, #0x1e
	mov r1, r5
	mov r2, r7
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r1, [sp, #0x54]
	ldr r0, [r4]
	add r1, r10, r1, lsl #2
	ldr r3, [r1, #0x28]
	mov r1, r5
	mov r2, r7
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mov r0, #0
	str r0, [sp]
	ldr r0, [r4]
	mov r1, r5
	mov r2, r7
	mov r3, #0
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r0, [sp, #0x5c]
	ldrsh r3, [sp, #0x58]
	mov r1, r5
	str r0, [sp]
	ldr r0, [r4]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r7, [sp]
	mov r0, r10
	mov r1, r9
	add r2, sp, #0x24
	mov r3, #0
	bl _ZN30CMainAdventureScreenTaisenRule11createPlaneEP21TaisenRoutePlaneGroupPiji
	str r0, [r10, #0x74]
	mov r11, #0xb
	str r11, [sp]
	mov r8, #0x18
	str r8, [sp, #4]
	mov r0, #0x48
	str r0, [sp, #8]
	mov r5, #0xd0
	str r5, [sp, #0xc]
	str r8, [sp, #0x10]
	mov r0, #0
	str r0, [sp, #0x14]
	str r7, [sp, #0x18]
	str r6, [sp, #0x1c]
	mov r4, #0xf
	str r4, [sp, #0x20]
	ldr r1, [r10, #0x74]
	mov r0, r10
	mov r2, r7
	mov r3, #0xa
	bl _ZN30CMainAdventureScreenTaisenRule15configureButtonEiittiiiiiiit
	str r7, [sp]
	mov r0, r10
	mov r1, r9
	add r2, sp, #0x24
	mov r3, #0
	bl _ZN30CMainAdventureScreenTaisenRule11createPlaneEP21TaisenRoutePlaneGroupPiji
	str r0, [r10, #0x78]
	mov r0, #0xc
	stmia sp, {r0, r8}
	mov r0, #0x60
	str r0, [sp, #8]
	str r5, [sp, #0xc]
	str r8, [sp, #0x10]
	mov r3, r11
	str r6, [sp, #0x14]
	mov r11, #3
	str r11, [sp, #0x18]
	str r6, [sp, #0x1c]
	str r4, [sp, #0x20]
	ldr r1, [r10, #0x78]
	mov r0, r10
	mov r2, r7
	bl _ZN30CMainAdventureScreenTaisenRule15configureButtonEiittiiiiiiit
	mov r0, r10
	mov r1, r9
	add r2, sp, #0x24
	str r7, [sp]
	mov r3, #0
	bl _ZN30CMainAdventureScreenTaisenRule11createPlaneEP21TaisenRoutePlaneGroupPiji
	str r0, [r10, #0x7c]
	mov r0, #0xd
	stmia sp, {r0, r8}
	mov r0, #0x78
	str r0, [sp, #8]
	str r5, [sp, #0xc]
	str r8, [sp, #0x10]
	mov r0, #4
	str r0, [sp, #0x14]
	mov r5, #5
	str r5, [sp, #0x18]
	str r6, [sp, #0x1c]
	str r4, [sp, #0x20]
	ldr r1, [r10, #0x7c]
	mov r3, #0xc
	mov r0, r10
	mov r2, r7
	bl _ZN30CMainAdventureScreenTaisenRule15configureButtonEiittiiiiiiit
	mov r1, r9
	add r2, sp, #0x24
	mov r3, #0
	str r7, [sp]
	mov r0, r10
	bl _ZN30CMainAdventureScreenTaisenRule11createPlaneEP21TaisenRoutePlaneGroupPiji
	str r0, [r10, #0x80]
	mov r0, #0xe
	str r0, [sp]
	mov r0, #0x68
	str r0, [sp, #4]
	mov r0, #0x90
	str r0, [sp, #8]
	mov r0, #0x30
	str r0, [sp, #0xc]
	str r8, [sp, #0x10]
	str r6, [sp, #0x14]
	str r11, [sp, #0x18]
	str r5, [sp, #0x1c]
	str r4, [sp, #0x20]
	ldr r1, [r10, #0x80]
	mov r2, r7
	mov r3, #0xd
	mov r0, r10
	bl _ZN30CMainAdventureScreenTaisenRule15configureButtonEiittiiiiiiit
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0211AD80: .word gSprButtonCtrl
_0211AD84: .word g3DPlaneCtrl
	arm_func_end _ZN30CMainAdventureScreenTaisenRule18buildSavedTeamMenuEP21TaisenRoutePlaneGroupississ
