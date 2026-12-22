	.include "/macros/function.inc"
	.public _ZN7Archive11TryFinalizeEP9SFileDatai
	.public MIi_CpuClearFast
	.public DC_FlushRange
	.public _ZN30CSubAdventureScreenTaisenRoute11releaseTextEv
	.public sprintf
	.public MI_CpuFill8
	.public _ZN30CSubAdventureScreenTaisenRoute8drawTextEiPciN12CFontManager9AlignmentEiiii
	.public _ZN30CSubAdventureScreenTaisenRoute12isMatchPanelEv
	.public _ZN30CSubAdventureScreenTaisenRoute13isLockedPanelEv
	.public _ZN30CSubAdventureScreenTaisenRoute11isTeamPanelEv
	.public strcpy
	.public OS_WaitVBlankIntr
	.public _ZN30CSubAdventureScreenTaisenRoute14uploadGraphicsEv
	.public _ZN30CSubAdventureScreenTaisenRoute13composeScreenEv
	.public _ZN8Graphics9FadeInSubEl
	.public _ZN14CBgMenuManager4drawE12EngineSelect
	.public _ZN30CSubAdventureScreenTaisenRoute15signalConditionEv
	.public _ZN30CSubAdventureScreenTaisenRoute12isRoutePanelEv
	.public gSubScreen0
	.public gSubScreen1
	.public gSubScreen2
	.public gDefaultRouteTitleFormat
	.public gHiddenRouteTitle
	.public gTaisenRouteIndex
	.public gRouteTextLayout
	.public gRouteTitleFormat
	.public gHiddenClearCondition
	.public gHiddenOpenCondition
	.public gBgMenuManager

	.text
	arm_func_start _ZN30CSubAdventureScreenTaisenRoute6updateEi
_ZN30CSubAdventureScreenTaisenRoute6updateEi:
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x4c
	mov r4, r0
	ldr r0, [r4, #8]
	mov r6, #0
	cmp r0, #1
	beq refreshDisplay
	cmp r0, #2
	beq drawScreen
	cmp r0, #3
	beq notifyMain
	b setPlanes
refreshDisplay:
	add r0, r4, #0x7c
	mov r1, #6
	bl _ZN7Archive11TryFinalizeEP9SFileDatai
	cmp r0, #0
	beq setPlanes
	ldr r10, subScreenMap0
	mov r9, r6
	mov r8, #0x800
	mov r0, r9
	mov r1, r10
	mov r2, r8
	bl MIi_CpuClearFast
	ldr r7, subScreenMap1
	mov r0, r9
	mov r1, r7
	mov r2, r8
	bl MIi_CpuClearFast
	ldr r5, subScreenMap2
	mov r0, r9
	mov r1, r5
	mov r2, r8
	bl MIi_CpuClearFast
	mov r0, r10
	mov r1, r8
	bl DC_FlushRange
	mov r0, r7
	mov r1, r8
	bl DC_FlushRange
	mov r0, r5
	mov r1, r8
	bl DC_FlushRange
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute11releaseTextEv
	ldr r1, defaultTitleFormat
	ldr r2, hiddenTitle
	add r0, sp, #0x2a
	bl sprintf
	ldr r0, routeIndex
	ldr r5, textLayout
	ldrb r2, [r0]
	mov r7, #1
	b checkRouteTitle
compareRouteTitle:
	ldr r1, [r4, #0xd4]
	add r0, r9, r9, lsl #5
	ldrb r0, [r1, r0]
	cmp r2, r0
	bne nextRouteTitle
	add r8, sp, #0x2a
	mov r1, #0
	mov r0, r8
	mov r2, #0x20
	bl MI_CpuFill8
	ldr r1, [r4, #0xd4]
	add r0, r9, r9, lsl #5
	add r2, r1, r0
	ldr r1, titleFormat
	mov r0, r8
	add r2, r2, #1
	bl sprintf
	b drawRouteTitle
nextRouteTitle:
	add r9, r9, #1
checkRouteTitle:
	ldr r1, [r4, #0xd4]
	add r0, r9, r9, lsl #5
	ldrb r0, [r1, r0]
	cmp r0, #0xff
	bne compareRouteTitle
drawRouteTitle:
	str r7, [sp]
	ldrsh r0, [r5, #0xa]
	mov r1, #0
	add r2, sp, #0x2a
	str r0, [sp, #4]
	ldrsh r3, [r5, #0xc]
	mov r0, r4
	mov r8, #5
	str r3, [sp, #8]
	str r1, [sp, #0xc]
	mov r3, #4
	str r8, [sp, #0x10]
	bl _ZN30CSubAdventureScreenTaisenRoute8drawTextEiPciN12CFontManager9AlignmentEiiii
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute12isMatchPanelEv
	cmp r0, #0
	bne drawMatchPanel
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute13isLockedPanelEv
	cmp r0, #0
	beq checkTeamPanel
drawMatchPanel:
	str r7, [sp]
	ldrsh r0, [r5, #2]
	mov r7, #0
	mov r2, #4
	str r0, [sp, #4]
	ldrsh r3, [r5, #4]
	mov r0, r4
	mov r1, r7
	str r3, [sp, #8]
	str r7, [sp, #0xc]
	str r2, [sp, #0x10]
	mov r3, r7
	add r2, r4, #0x10
	bl _ZN30CSubAdventureScreenTaisenRoute8drawTextEiPciN12CFontManager9AlignmentEiiii
	ldrb r0, [r4, #0x3f]
	mov r3, #0x51
	cmp r0, #0
	mov r0, r7
	bne findOpenCondition
	ldr r9, hiddenClearCondition
	mvn r2, #0
	mov r1, r3
	b checkClearCondition
compareClearCondition:
	mul r8, r0, r3
	ldr r12, [r4, #0xcc]
	ldrsh lr, [r4, #0x3c]
	ldrb r5, [r12, r8]
	cmp lr, r5
	addeq r5, r12, r8
	addeq r7, r5, #1
	beq nextClearCondition
	cmp lr, r2
	moveq r7, r9
nextClearCondition:
	add r0, r0, #1
checkClearCondition:
	mul r5, r0, r1
	ldr r8, [r4, #0xcc]
	ldrb r5, [r8, r5]
	cmp r5, #0xff
	beq finishClearCondition
	cmp r7, #0
	beq compareClearCondition
finishClearCondition:
	b drawCondition
findOpenCondition:
	ldr r9, hiddenOpenCondition
	mvn r2, #0
	mov r1, r3
	b checkOpenCondition
compareOpenCondition:
	mul r8, r0, r3
	ldr r12, [r4, #0xd0]
	ldrsh lr, [r4, #0x3c]
	ldrb r5, [r12, r8]
	cmp lr, r5
	addeq r5, r12, r8
	addeq r7, r5, #1
	beq nextOpenCondition
	cmp lr, r2
	moveq r7, r9
nextOpenCondition:
	add r0, r0, #1
checkOpenCondition:
	mul r5, r0, r1
	ldr r8, [r4, #0xd0]
	ldrb r5, [r8, r5]
	cmp r5, #0xff
	beq drawCondition
	cmp r7, #0
	beq compareOpenCondition
drawCondition:
	ldr r2, textLayout
	str r6, [sp]
	ldrsh r3, [r2, #6]
	mov r1, #1
	mov r0, r4
	str r3, [sp, #4]
	ldrsh r5, [r2, #8]
	mov r2, r7
	mov r3, r1
	str r5, [sp, #8]
	str r6, [sp, #0xc]
	str r6, [sp, #0x10]
	b renderTeamName
checkTeamPanel:
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute11isTeamPanelEv
	cmp r0, #0
	beq finishText
	mov r0, r4
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	add r6, sp, #0x14
	mov r8, r0
	ldr r1, concealedTeamName
	mov r0, r6
	bl strcpy
	ldrsh r0, [r4, #0xe]
	mov r0, r0, lsl #1
	ldrh r0, [r8, r0]
	and r0, r0, #0x1000
	mov r0, r0, asr #0xc
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	beq drawFirstTeam
	mov r0, r6
	add r1, r4, #0x10
	bl strcpy
drawFirstTeam:
	str r7, [sp]
	ldrsh r0, [r5, #0x12]
	add r6, sp, #0x14
	mov r1, #0
	str r0, [sp, #4]
	ldrsh r3, [r5, #0x14]
	mov r0, r4
	mov r2, r6
	str r3, [sp, #8]
	str r1, [sp, #0xc]
	mov r3, #2
	str r3, [sp, #0x10]
	bl _ZN30CSubAdventureScreenTaisenRoute8drawTextEiPciN12CFontManager9AlignmentEiiii
	ldr r1, concealedTeamName
	mov r0, r6
	bl strcpy
	ldrsh r0, [r4, #0xe]
	mov r0, r0, lsl #1
	ldrh r0, [r8, r0]
	and r0, r0, #0x800
	mov r0, r0, asr #0xb
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	beq drawSecondTeam
	mov r0, r6
	add r1, r4, #0x26
	bl strcpy
drawSecondTeam:
	str r7, [sp]
	ldrsh r0, [r5, #0xe]
	mov r1, #0
	add r2, sp, #0x14
	str r0, [sp, #4]
	ldrsh r3, [r5, #0x10]
	mov r5, #2
	mov r0, r4
	str r3, [sp, #8]
	str r1, [sp, #0xc]
	mov r3, #3
	str r5, [sp, #0x10]
renderTeamName:
	bl _ZN30CSubAdventureScreenTaisenRoute8drawTextEiPciN12CFontManager9AlignmentEiiii
finishText:
	mov r0, #2
	str r0, [r4, #8]
drawScreen:
	bl OS_WaitVBlankIntr
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute14uploadGraphicsEv
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute13composeScreenEv
	mov r0, #6
	bl _ZN8Graphics9FadeInSubEl
	mov r2, #3
	ldr r0, backgroundManager
	mov r1, #1
	str r2, [r4, #8]
	bl _ZN14CBgMenuManager4drawE12EngineSelect
notifyMain:
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute15signalConditionEv
setPlanes:
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute12isRoutePanelEv
	cmp r0, #0
	beq setTeamPlanes
	ldr r1, subDisplayControl
	add sp, sp, #0x4c
	ldr r0, [r1]
	bic r0, r0, #0x1f00
	orr r0, r0, #0x500
	str r0, [r1]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
setTeamPlanes:
	mov r0, r4
	bl _ZN30CSubAdventureScreenTaisenRoute11isTeamPanelEv
	ldr r1, subDisplayControl
	cmp r0, #0
	ldrne r0, [r1]
	bicne r0, r0, #0x1f00
	orrne r0, r0, #0x500
	strne r0, [r1]
	ldreq r0, [r1]
	biceq r0, r0, #0x1f00
	orreq r0, r0, #0x700
	streq r0, [r1]
	add sp, sp, #0x4c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
subScreenMap0: .word gSubScreen0
subScreenMap1: .word gSubScreen1
subScreenMap2: .word gSubScreen2
defaultTitleFormat: .word gDefaultRouteTitleFormat
hiddenTitle: .word gHiddenRouteTitle
routeIndex: .word gTaisenRouteIndex
textLayout: .word gRouteTextLayout
titleFormat: .word gRouteTitleFormat
hiddenClearCondition: .word gHiddenClearCondition
hiddenOpenCondition: .word gHiddenOpenCondition
concealedTeamName: .word gRouteTextLayout+22
backgroundManager: .word gBgMenuManager
subDisplayControl: .word 0x04001000
	arm_func_end _ZN30CSubAdventureScreenTaisenRoute6updateEi
