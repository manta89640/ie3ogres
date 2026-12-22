
	.include "/macros/function.inc"
	.include "/include/overlay48.inc"

	.text
	arm_func_start _ZN32CMainAdventureScreenTaisenResult12buildResultsEP21TaisenRoutePlaneGroup
_ZN32CMainAdventureScreenTaisenResult12buildResultsEP21TaisenRoutePlaneGroup: ; 0x0211A3C4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x5c
	mov r4, #0
	mov r6, r0
	mov r5, r1
	str r4, [sp, #4]
	bl _ZN32CMainAdventureScreenTaisenResult12destroyGroupEP21TaisenRoutePlaneGroup
	add r0, r6, #0x5000
	ldr r8, [r0, #0x5e8]
	add r9, sp, #4
	mov r7, #0x3e8
	str r8, [r5, #0x1c]
	mov r0, r6
	mov r1, r5
	mov r2, r9
	mov r3, r4
	str r7, [r5, #0xa4]
	mov r8, #1
	str r8, [sp]
	bl _ZN32CMainAdventureScreenTaisenResult11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r3, r7
	mov r1, r0
	add r0, r6, #0x5000
	ldr r7, _0211A628 ; =g3DPlaneCtrl
	str r1, [r0, #0x624]
	ldr r0, [r7]
	mov r2, r8
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r2, r6, #0x5000
	ldr r3, [r2, #0x5f8]
	ldr r1, [r2, #0x624]
	ldr r0, [r7]
	mov r2, r8
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r4, [sp]
	add r1, r6, #0x5000
	ldr r0, [r7]
	ldr r1, [r1, #0x624]
	mov r2, r8
	mov r3, r4
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r8, #9
	mov r0, r6
	mov r1, r5
	mov r2, r9
	mov r3, r4
	str r8, [sp]
	bl _ZN32CMainAdventureScreenTaisenResult11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	add r0, r6, #0x5000
	str r1, [r0, #0x628]
	ldr r0, [r7]
	mov r2, #0xa
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	mov r0, #0x24
	str r0, [sp]
	mov r0, r6
	mov r1, r5
	mov r2, r9
	mov r3, r4
	bl _ZN32CMainAdventureScreenTaisenResult11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	add r0, r6, #0x5000
	str r1, [r0, #0x62c]
	mov r10, #0x32
	ldr r0, [r7]
	mov r2, r10
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	mov r2, r9
	mov r0, r6
	mov r1, r5
	mov r3, r4
	str r8, [sp]
	bl _ZN32CMainAdventureScreenTaisenResult11createPlaneEP21TaisenRoutePlaneGroupPiji
	mov r1, r0
	add r0, r6, #0x5000
	str r1, [r0, #0x630]
	ldr r0, [r7]
	mov r2, r10
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	b _0211A608
_0211A50C:
	ldr r1, _0211A62C ; =0x020A12C0
	mov r0, #0x54
	mla r9, r4, r0, r1
	add r8, sp, #8
	mov r7, #5
_0211A520:
	ldmia r9!, {r0, r1, r2, r3}
	stmia r8!, {r0, r1, r2, r3}
	subs r7, r7, #1
	bne _0211A520
	ldr r0, [r9]
	mov r7, #0
	str r0, [r8]
	ldr r0, _0211A630 ; =0x0000098A
	mov r1, r7
	mla r0, r4, r0, r6
	add r9, sp, #8
	mov r8, #0x4a
	ldr r2, _0211A634 ; =0x0000FFE0
	b _0211A590
_0211A558:
	mla r3, r1, r8, r0
	ldrb r3, [r3, #8]
	cmp r3, #1
	beq _0211A570
	cmp r3, #3
	bne _0211A58C
_0211A570:
	mov r3, r1, lsl #1
	ldrh r3, [r9, r3]
	and r3, r3, r2
	mov r3, r3, asr #5
	mov r3, r3, lsl #0x10
	movs r3, r3, lsr #0x10
	addne r7, r7, #1
_0211A58C:
	add r1, r1, #1
_0211A590:
	cmp r1, #0x21
	blt _0211A558
	ldrb r0, [sp, #0x4a]
	mov r3, r4
	cmp r0, #0
	add r0, r6, #0x5000
	ldr r1, [r0, #0x628]
	mov r0, r6
	beq _0211A5FC
	add r2, r4, #1
	bl _ZN32CMainAdventureScreenTaisenResult14drawRouteLabelEiii
	mov r2, r4, lsl #2
	str r7, [sp]
	add r0, r6, #0x5000
	ldr r1, [r0, #0x62c]
	mov r0, r6
	mov r3, r4
	add r2, r2, #1
	bl _ZN32CMainAdventureScreenTaisenResult15drawRouteTotalsEiiii
	str r7, [sp]
	add r0, r6, #0x5000
	ldr r1, [r0, #0x630]
	mov r0, r6
	mov r3, r4
	add r2, r4, #1
	bl _ZN32CMainAdventureScreenTaisenResult19drawCompletionBadgeEiiii
	b _0211A604
_0211A5FC:
	add r2, r4, #1
	bl _ZN32CMainAdventureScreenTaisenResult15drawLockedRouteEiii
_0211A604:
	add r4, r4, #1
_0211A608:
	cmp r4, #0x10
	blt _0211A50C
	add r2, sp, #4
	mov r0, r6
	mov r1, r5
	bl _ZN32CMainAdventureScreenTaisenResult16createBackButtonEP21TaisenRoutePlaneGroupPi
	add sp, sp, #0x5c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_0211A628: .word g3DPlaneCtrl
_0211A62C: .word gTaisenRouteProgress
_0211A630: .word 0x0000098A
_0211A634: .word 0x0000FFE0
	arm_func_end _ZN32CMainAdventureScreenTaisenResult12buildResultsEP21TaisenRoutePlaneGroup

	.rodata
	.global gResultMatchTotals
gResultMatchTotals:
	.byte 0x0E, 0x00, 0x00, 0x00, 0x0D, 0x00, 0x00, 0x00, 0x0A, 0x00, 0x00, 0x00, 0x0F, 0x00, 0x00, 0x00
	.byte 0x13, 0x00, 0x00, 0x00, 0x14, 0x00, 0x00, 0x00, 0x0C, 0x00, 0x00, 0x00, 0x11, 0x00, 0x00, 0x00
	.byte 0x12, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00

	.section .init, 4
	arm_func_start InitTaisenResultConstants
InitTaisenResultConstants:
	stmdb sp!,{r3,r4,r5,lr}
	mov r5,#0x2000
	mov r0,r5
	bl FX_Sqrt
	ldr r4,_0211B1DC
	str r0,[r4,#4 ]
	ldr r0,_0211B1E0 ; =0x00009CCD
	bl FX_Sqrt
	mov r1,#0x800
	str r0,[r4,#0x0 ]
	ldr r0,_0211B1E4 ; =0x0000EA3C
	str r1,[r4,#0x10 ]
	str r0,[r4,#0x14 ]
	add r0,r5,#0x4e0000
	str r0,[r4,#0xc ]
	add r0,r1,#0x840000
	str r0,[r4,#0x8 ]
	ldmia sp!,{r3,r4,r5,pc}
_0211B1DC: .word gResultFxConstants
_0211B1E0: .word 0x00009CCD
_0211B1E4: .word 0x0000EA3C
	arm_func_end InitTaisenResultConstants

	.section .sinit, 4
gTaisenResultInitializer:
	.word InitTaisenResultConstants

	.data
	.global gResultFxConstants
gResultFxConstants:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gResultSpriteNames
gResultSpriteNames:
	.word gResultBackgroundSheetName
	.word gResultBackButtonSheetName
	.word gResultCompletionBadgeSheetName
	.word gResultRouteOneSheetName
	.word gResultRouteTwoSheetName
	.word gResultRouteThreeSheetName
	.word gResultRouteFourSheetName
	.word gResultRouteFiveSheetName
	.word gResultDigitsSheetName
	.word gResultLockedRouteSheetName
	.global gResultRouteFiveSheetName
gResultRouteFiveSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x34, 0x00, 0x00, 0x00, 0x00
	.global gResultCompletionBadgeSheetName
gResultCompletionBadgeSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E
	.byte 0x5F, 0x62, 0x30, 0x31, 0x00, 0x00, 0x00, 0x00
	.global gResultDigitsSheetName
gResultDigitsSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E, 0x5F, 0x6E, 0x30, 0x30
	.byte 0x00, 0x00, 0x00, 0x00
	.global gResultRouteOneSheetName
gResultRouteOneSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x30, 0x00, 0x00, 0x00, 0x00
	.global gResultRouteTwoSheetName
gResultRouteTwoSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x31, 0x00, 0x00, 0x00, 0x00
	.global gResultBackButtonSheetName
gResultBackButtonSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E
	.byte 0x5F, 0x62, 0x30, 0x30, 0x00, 0x00, 0x00, 0x00
	.global gResultLockedRouteSheetName
gResultLockedRouteSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E, 0x5F, 0x77, 0x30, 0x30
	.byte 0x00, 0x00, 0x00, 0x00
	.global gResultRouteThreeSheetName
gResultRouteThreeSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x32, 0x00, 0x00, 0x00, 0x00
	.global gResultRouteFourSheetName
gResultRouteFourSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E, 0x5F, 0x69, 0x30, 0x33, 0x00, 0x00, 0x00, 0x00
	.global gResultBackgroundSheetName
gResultBackgroundSheetName:
	.byte 0x6A, 0x6B, 0x64, 0x6E
	.byte 0x5F, 0x62, 0x67, 0x30, 0x30, 0x00, 0x00, 0x00
