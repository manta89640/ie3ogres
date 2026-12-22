	.include "/macros/function.inc"
.public _ZN31CMainAdventureScreenTaisenRoute12loadArchivesEv
.public _ZN31CMainAdventureScreenTaisenRoute15loadNodeEmblemsEv
.public _ZN31CMainAdventureScreenTaisenRoute15loadRouteLayoutEv
.public _ZN31CMainAdventureScreenTaisenRoute16releaseResourcesEv
.public _ZN31CMainAdventureScreenTaisenRoute11bindMapPageEii
.public _ZN31CMainAdventureScreenTaisenRoute12spritesReadyEv
.public _ZN31CMainAdventureScreenTaisenRoute13uploadSpritesEv
.public TaisenRouteRebuildMenu
.public TaisenRouteUpdateMenuColors
.public _ZN31CMainAdventureScreenTaisenRoute18updateDetailsPanelEv
.public TaisenRouteUpdatePageTextures
.public _ZN31CMainAdventureScreenTaisenRoute12updateScrollEv
.public _ZN31CMainAdventureScreenTaisenRoute11launchMatchEv
.public FX_Sqrt
.public MI_CpuFill8
.public _ZN11AudioPlayer12FUN_0202c530El
.public _ZN11AudioPlayer12FUN_0202d578Ei
.public _ZN11AudioPlayer12FUN_0202dbd0Ei
.public _ZN11AudioPlayer12unloadSeBankEi
.public _ZN11AudioPlayer15areSeBanksReadyEv
.public _ZN11AudioPlayer21isCurrentTrackPlayingEi
.public _ZN11CLogicThink13setRouteMatchEt
.public _ZN12C3DPlaneCtrl7acquireEv
.public _ZN12C3DPlaneCtrl7releaseEv
.public _ZN12CSprAnimCtrl5clearEv
.public _ZN12CSprAnimCtrl5resetEv
.public _ZN12CSprAnimCtrl6isBusyEv
.public _ZN12CSprAnimCtrl6updateEm
.public _ZN12CommonScreen15endWirelessSyncEv
.public _ZN12CommonScreen17startWirelessSyncEv
.public _ZN12CommonScreen17writeWirelessDataEv
.public _ZN12CommonScreen19canSendWirelessDataEv
.public _ZN12CommonScreen19receiveWirelessDataEv
.public _ZN12CommonScreen20isWirelessSyncActiveEv
.public _ZN12CommonScreen5stateEv
.public _ZN12CommonScreen6signalEi
.public _ZN12CommonScreen8isPausedEv
.public _ZN12CommonScreen8transferEPv
.public _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
.public _ZN14CScreenManager8popSceneE12EngineSelect
.public _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
.public _ZN14CSprButtonCtrl5clearEv
.public _ZN14CSprButtonCtrl5resetEv
.public _ZN16CommonMainScreen10fadeUpdateEv
.public _ZN16CommonMainScreen16isBrightAdjustedEv
.public _ZN16CommonMainScreen6fadeInEv
.public _ZN16CommonMainScreen8blackOutEv
.public _ZN16CommonMainScreen8isFadingEv
.public _ZN16CommonMainScreen8whiteOutEv
.public _ZN16CommonMainScreen9fadeBlackEv
.public _ZN16CommonMainScreen9fadeResetEv
.public _ZN16CommonMainScreen9fadeWhiteEv
.public _ZN31CMainAdventureScreenTaisenRoute10updateKeysEtt
.public _ZN31CMainAdventureScreenTaisenRoute12currentRouteEv
.public _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
.public _ZN31CMainAdventureScreenTaisenRoute8updateTPEP6TPData
.public _ZN31CMainAdventureScreenTaisenRouteD0Ev
.public _ZN31CMainAdventureScreenTaisenRouteD1Ev
.public _ZN7Archive11TryFinalizeEP9SFileDatai
.public g3DPlaneCtrl
.public gAudioPlayer
.public gDeltaTime
.public gLogicThink
.public gRouteMatchState
.public gRouteRulesActive
.public gSprAnimCtrl
.public gSprButtonCtrl

	.text
	arm_func_start _ZN31CMainAdventureScreenTaisenRoute4initEv
_ZN31CMainAdventureScreenTaisenRoute4initEv: ; 0x0211EBD8
	stmfd sp!, {r4, r5, r6, lr}
	mov r1, #0x4000000
	ldr r1, [r1]
	mov r5, r0
	and r0, r1, #0x1f00
	mov r1, r0, lsr #8
	ldr r0, _0211ED40 ; =gSprButtonCtrl
	str r1, [r5, #0x3f0]
	ldr r0, [r0]
	bl _ZN14CSprButtonCtrl5resetEv
	ldr r0, _0211ED44 ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl5resetEv
	mov r0, r5
	ldr r1, [r0]
	ldr r1, [r1, #0x44]
	blx r1
	mov r4, #0
	add r0, r5, #0x1000
	strb r4, [r0, #0x37a]
	strb r4, [r0, #0x378]
	strb r4, [r0, #0x379]
	mov r1, r4
	add r0, r5, #0x68
	mov r2, #0x30
	str r4, [r5, #0x60]
	str r4, [r5, #0x1d0]
	bl MI_CpuFill8
	add r0, r5, #0x98
	mov r1, r4
	mov r2, #0x98
	bl MI_CpuFill8
	mov r6, #0x1f8
	add r0, r5, #0x1f8
	mov r1, r4
	mov r2, r6
	bl MI_CpuFill8
	add r0, r5, #0x134
	mov r1, r4
	mov r2, #0x84
	bl MI_CpuFill8
	add r0, r5, #0x1dc
	add r2, r6, #0x330
	add r0, r0, #0xc00
	mov r1, r4
	bl MI_CpuFill8
	add r0, r5, #0x7b
	add r0, r0, #0x1300
	mov r1, r4
	mov r2, #0x14
	bl MI_CpuFill8
	add r0, r5, #0x1000
	str r4, [r0, #0x374]
	ldr r0, _0211ED48 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7acquireEv
	mov r0, r5
	ldr r1, [r0]
	ldr r1, [r1, #0x6c]
	blx r1
	ldr r2, [r0, #0x44]
	add r3, r5, #0x1000
	ldr r5, [r0, #0x48]
	orr r2, r2, #1
	str r2, [r0, #0x44]
	orr r1, r5, #0
	str r1, [r0, #0x48]
	ldr r2, [r0, #0x4c]
	ldr r5, [r0, #0x50]
	orr r2, r2, #1
	str r2, [r0, #0x4c]
	orr r1, r5, #0
	str r1, [r0, #0x50]
	ldrh r1, [r0]
	ldr r2, _0211ED4C ; =0x0000FFE3
	ldr r5, _0211ED50 ; =0x020A1740
	and r1, r1, #0x1f
	strh r1, [r0]
	ldrh r12, [r0]
	mov r1, r4
	and r2, r12, r2
	strh r2, [r0]
	ldrh r2, [r0]
	strh r2, [r0]
	str r4, [r3, #0x370]
	strh r4, [r5, #0x7c]
	ldr r0, _0211ED54 ; =gLogicThink
	strh r4, [r5, #0x7e]
	bl _ZN11CLogicThink13setRouteMatchEt
	ldmfd sp!, {r4, r5, r6, pc}
_0211ED40: .word gSprButtonCtrl
_0211ED44: .word gSprAnimCtrl
_0211ED48: .word g3DPlaneCtrl
_0211ED4C: .word 0x0000FFE3
_0211ED50: .word gRouteMatchState
_0211ED54: .word gLogicThink
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute4initEv

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute6updateEi
_ZN31CMainAdventureScreenTaisenRoute6updateEi: ; 0x0211ED58
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r6, r0
	ldr r1, [r6, #0x60]
	mov r5, #1
	cmp r1, #8
	mov r4, #0
	addls pc, pc, r1, lsl #2
	b _0211F03C
_0211ED78: ; jump table
	b _0211ED9C ; case 0
	b _0211EDBC ; case 1
	b _0211EDF8 ; case 2
	b _0211EE18 ; case 3
	b _0211EE28 ; case 4
	b _0211EE68 ; case 5
	b _0211EF4C ; case 6
	b _0211EF90 ; case 7
	b _0211EF3C ; case 8
_0211ED9C:
	add r0, r6, #0x68
	mov r1, #4
	bl _ZN7Archive11TryFinalizeEP9SFileDatai
	cmp r0, #0
	beq _0211F03C
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute12loadArchivesEv
	str r5, [r6, #0x60]
_0211EDBC:
	add r0, r6, #0x68
	mov r1, #4
	bl _ZN7Archive11TryFinalizeEP9SFileDatai
	cmp r0, #0
	beq _0211F03C
	ldr r0, _0211F070 ; =gAudioPlayer
	bl _ZN11AudioPlayer15areSeBanksReadyEv
	cmp r0, #0
	beq _0211F03C
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute15loadRouteLayoutEv
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute15loadNodeEmblemsEv
	mov r0, #2
	str r0, [r6, #0x60]
_0211EDF8:
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute12spritesReadyEv
	cmp r0, #0
	beq _0211F03C
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute13uploadSpritesEv
	mov r0, #3
	str r0, [r6, #0x60]
_0211EE18:
	mov r0, r6
	mov r1, #0
	bl _ZN31CMainAdventureScreenTaisenRoute13setCursorModeEi
	b _0211F03C
_0211EE28:
	ldr r0, _0211F074 ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #0
	bne _0211F03C
	ldr r1, [r6, #0x64]
	mov r0, r6
	bl TaisenRouteRebuildMenu
	mov r0, r6
	bl TaisenRouteUpdateMenuColors
	mov r0, r6
	ldr r1, [r0]
	ldr r1, [r1, #0x4c]
	blx r1
	mov r0, #5
	str r0, [r6, #0x60]
_0211EE68:
	ldrb r2, [r6, #0x50]
	ldr r1, [r6, #0x410]
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute11bindMapPageEii
	ldrb r0, [r6, #0x418]
	cmp r0, #0
	beq _0211EE8C
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute12updateScrollEv
_0211EE8C:
	ldr r0, [r6, #0x64]
	cmp r0, #0
	bne _0211EEBC
	mov r0, r6
	bl TaisenRouteUpdatePageTextures
	cmp r0, #0
	beq _0211F03C
	add r0, r6, #0x1000
	ldrb r1, [r0, #0x37a]
	cmp r1, #0
	streqb r5, [r0, #0x37a]
	b _0211F03C
_0211EEBC:
	cmp r0, #3
	bne _0211F03C
	add r0, r6, #0x1000
	ldrb r1, [r0, #0x379]
	cmp r1, #0
	beq _0211EEF0
	ldr r0, _0211F070 ; =gAudioPlayer
	mov r1, #0x1f4
	bl _ZN11AudioPlayer12FUN_0202c530El
	add r0, r6, #0x1000
	strb r4, [r0, #0x379]
	strb r4, [r0, #0x378]
	b _0211F03C
_0211EEF0:
	ldrb r0, [r0, #0x378]
	cmp r0, #0
	beq _0211F03C
	ldr r7, _0211F070 ; =gAudioPlayer
	mov r1, r4
	mov r0, r7
	bl _ZN11AudioPlayer12FUN_0202dbd0Ei
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
	mov r0, r7
	mov r1, r4
	bl _ZN11AudioPlayer12FUN_0202d578Ei
	mov r0, r7
	mov r1, r4
	bl _ZN11AudioPlayer21isCurrentTrackPlayingEi
	cmp r0, #0
	addeq r0, r6, #0x1000
	streqb r5, [r0, #0x379]
	b _0211F03C
_0211EF3C:
	bl _ZN31CMainAdventureScreenTaisenRoute11launchMatchEv
	mov r0, #6
	str r0, [r6, #0x60]
	b _0211F03C
_0211EF4C:
	ldr r0, _0211F074 ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl6isBusyEv
	cmp r0, #0
	bne _0211F03C
	mov r0, r6
	ldr r1, [r0]
	ldr r1, [r1, #0x58]
	blx r1
	cmp r0, #0
	beq _0211F03C
	mov r0, r6
	ldr r1, [r0]
	ldr r1, [r1, #0x50]
	blx r1
	mov r0, #7
	str r0, [r6, #0x60]
_0211EF90:
	mov r0, r6
	ldr r1, [r0]
	ldr r1, [r1, #0x58]
	blx r1
	cmp r0, #0
	bne _0211F03C
	add r0, r6, #0x1000
	ldr r0, [r0, #0x370]
	cmp r0, #1
	beq _0211EFCC
	cmp r0, #2
	beq _0211EFF4
	cmp r0, #3
	beq _0211F014
	b _0211F03C
_0211EFCC:
	ldr r5, [r6, #0x4c]
	mov r1, r4
	mov r0, r5
	bl _ZN14CScreenManager8popSceneE12EngineSelect
	mov r0, r5
	mov r1, #1
	bl _ZN14CScreenManager8popSceneE12EngineSelect
	ldr r0, _0211F078 ; =0x02099E95
	strb r4, [r0]
	b _0211F03C
_0211EFF4:
	ldr r0, [r6, #0x4c]
	mov r1, #0
	mov r2, #0x8e
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	ldrb r1, [r6, #0x40f]
	ldr r0, _0211F078 ; =0x02099E95
	strb r1, [r0]
	b _0211F03C
_0211F014:
	ldr r5, [r6, #0x4c]
	mov r4, #0x61
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, #1
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
_0211F03C:
	mov r0, r6
	bl _ZN31CMainAdventureScreenTaisenRoute18updateDetailsPanelEv
	add r0, r6, #0x1000
	ldr r2, [r0, #0x374]
	ldr r1, _0211F07C ; =gDeltaTime
	add r2, r2, #1
	str r2, [r0, #0x374]
	ldr r0, _0211F074 ; =gSprAnimCtrl
	ldr r1, [r1]
	ldr r0, [r0]
	mov r1, r1, lsl #1
	bl _ZN12CSprAnimCtrl6updateEm
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0211F070: .word gAudioPlayer
_0211F074: .word gSprAnimCtrl
_0211F078: .word gRouteRulesActive
_0211F07C: .word gDeltaTime
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute6updateEi

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute10updateLateEv
_ZN31CMainAdventureScreenTaisenRoute10updateLateEv: ; 0x0211F080
	bx lr
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute10updateLateEv

	arm_func_start _ZN31CMainAdventureScreenTaisenRoute5closeEv
_ZN31CMainAdventureScreenTaisenRoute5closeEv: ; 0x0211F084
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldr r2, _0211F0EC ; =0x02099E95
	mov r3, #0
	ldr r0, _0211F0F0 ; =gAudioPlayer
	mov r1, #1
	strb r3, [r2]
	bl _ZN11AudioPlayer12unloadSeBankEi
	mov r1, #0x4000000
	ldr r0, [r1]
	ldr r2, [r4, #0x3f0]
	bic r0, r0, #0x1f00
	orr r2, r0, r2, lsl #8
	ldr r0, _0211F0F4 ; =gSprButtonCtrl
	str r2, [r1]
	ldr r0, [r0]
	bl _ZN14CSprButtonCtrl5clearEv ; may be ov17 ; ov16(Mica)
	ldr r0, _0211F0F8 ; =gSprAnimCtrl
	ldr r0, [r0]
	bl _ZN12CSprAnimCtrl5clearEv
	mov r0, r4
	bl _ZN31CMainAdventureScreenTaisenRoute16releaseResourcesEv
	ldr r0, _0211F0FC ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl7releaseEv
	ldmfd sp!, {r4, pc}
_0211F0EC: .word gRouteRulesActive
_0211F0F0: .word gAudioPlayer
_0211F0F4: .word gSprButtonCtrl
_0211F0F8: .word gSprAnimCtrl
_0211F0FC: .word g3DPlaneCtrl
	arm_func_end _ZN31CMainAdventureScreenTaisenRoute5closeEv

	.rodata
	.global gTaisenRouteScrollArrowLayout
gTaisenRouteScrollArrowLayout:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x58, 0x00
	.byte 0x03, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xF0, 0x00, 0x58, 0x00
	.byte 0x02, 0x00, 0x00, 0x00
	.global gTaisenRouteScrollButtonLayout
gTaisenRouteScrollButtonLayout:
	.byte 0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x58, 0x00
	.byte 0x01, 0x00, 0x00, 0x00, 0x03, 0x00, 0x00, 0x00, 0x02, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0xF0, 0x00, 0x58, 0x00, 0x00, 0x00, 0x00, 0x00, 0x02, 0x00, 0x00, 0x00
	.global gTaisenRouteRecruitMessage
gTaisenRouteRecruitMessage:
	.byte 0x25, 0x73, 0x0A, 0x82
	.byte 0xF0, 0x5B, 0x8E, 0xE8, 0x2F, 0x82, 0xC4, 0x5D, 0x82, 0xC9, 0x5B, 0x93, 0xFC, 0x2F, 0x82, 0xA2
	.byte 0x5D, 0x82, 0xEA, 0x82, 0xBD, 0x81, 0x49, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x25, 0x73, 0x0A, 0x82
	.byte 0xAA, 0x5B, 0x92, 0x87, 0x8A, 0xD4, 0x2F, 0x82, 0xC8, 0x82, 0xA9, 0x82, 0xDC, 0x5D, 0x82, 0xC9
	.byte 0x82, 0xC8, 0x82, 0xE9, 0x82, 0xBC, 0x81, 0x49, 0x81, 0x49, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00

	.section .init, 4
	arm_func_start InitTaisenRouteConstants
InitTaisenRouteConstants:
	stmdb sp!,{r3,r4,r5,lr}
	mov r5,#0x2000
	mov r0,r5
	bl FX_Sqrt
	ldr r4,_0211F7B4
	str r0,[r4,#0x14 ]
	ldr r0,_0211F7B8 ; =0x00009CCD
	bl FX_Sqrt
	mov r1,#0x800
	str r0,[r4,#0x0 ]
	ldr r0,_0211F7BC ; =0x0000EA3C
	str r1,[r4,#0xc ]
	str r0,[r4,#0x4 ]
	add r0,r5,#0x4e0000
	str r0,[r4,#0x10 ]
	add r0,r1,#0x840000
	str r0,[r4,#0x8 ]
	ldmia sp!,{r3,r4,r5,pc}
_0211F7B4: .word gTaisenRouteFxConstants
_0211F7B8: .word 0x00009CCD
_0211F7BC: .word 0x0000EA3C
	arm_func_end InitTaisenRouteConstants

	.section .sinit, 4
gTaisenRouteInitializer:
	.word InitTaisenRouteConstants

	.data
	.global gRoutePage9Variant
gRoutePage9Variant:
	.byte 0x30, 0x30, 0x00, 0x00
	.global gRoutePage3Variant
gRoutePage3Variant:
	.byte 0x30, 0x30, 0x00, 0x00
	.global gRoutePage8Variant
gRoutePage8Variant:
	.byte 0x30, 0x31, 0x00, 0x00
	.global gRoutePage5Variant
gRoutePage5Variant:
	.byte 0x30, 0x30, 0x00, 0x00
	.global gRoutePage1Variant
gRoutePage1Variant:
	.byte 0x30, 0x30, 0x00, 0x00
	.global gRoutePage7Variant
gRoutePage7Variant:
	.byte 0x30, 0x30, 0x00, 0x00
	.global gRoutePage4Variant
gRoutePage4Variant:
	.byte 0x30, 0x31, 0x00, 0x00
	.global gRoutePage2Variant
gRoutePage2Variant:
	.byte 0x30, 0x31, 0x00, 0x00
	.global gRoutePage6Variant
gRoutePage6Variant:
	.byte 0x30, 0x31, 0x00, 0x00
	.global gTaisenRouteFxConstants
gTaisenRouteFxConstants:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gTaisenRoutePageBackgroundVariants
gTaisenRoutePageBackgroundVariants:
	.word gRoutePage1Variant
	.word gRoutePage2Variant
	.word gRoutePage3Variant
	.word gRoutePage4Variant
	.word gRoutePage5Variant
	.word gRoutePage6Variant
	.word gRoutePage7Variant
	.word gRoutePage8Variant
	.word gRoutePage9Variant
	.global gRouteSpriteName_jsd_b07
gRouteSpriteName_jsd_b07:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x37, 0x00
	.global gRouteSpriteName_jsd_b08
gRouteSpriteName_jsd_b08:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x38, 0x00
	.global gRouteSpriteName_jsd_b10
gRouteSpriteName_jsd_b10:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x30, 0x00
	.global gRouteSpriteName_jsd_b21
gRouteSpriteName_jsd_b21:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x32, 0x31, 0x00
	.global gRouteSpriteName_jsd_b13
gRouteSpriteName_jsd_b13:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x33, 0x00
	.global gRouteSpriteName_jsd_b14
gRouteSpriteName_jsd_b14:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x34, 0x00
	.global gRouteSpriteName_jsd_b30
gRouteSpriteName_jsd_b30:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x33, 0x30, 0x00
	.global gRouteSpriteName_jsd_b33
gRouteSpriteName_jsd_b33:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x33, 0x33, 0x00
	.global gRouteSpriteName_jsd_b16
gRouteSpriteName_jsd_b16:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x36, 0x00
	.global gRouteSpriteName_jsd_b12
gRouteSpriteName_jsd_b12:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x32, 0x00
	.global gRouteSpriteName_jsd_b11
gRouteSpriteName_jsd_b11:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x31, 0x00
	.global gRouteSpriteName_jsd_b15
gRouteSpriteName_jsd_b15:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x35, 0x00
	.global gRouteSpriteName_jsd_b34
gRouteSpriteName_jsd_b34:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x33, 0x34, 0x00
	.global gRouteSpriteName_jsd_b18
gRouteSpriteName_jsd_b18:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x38, 0x00
	.global gRouteSpriteName_jsd_b05
gRouteSpriteName_jsd_b05:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x35, 0x00
	.global gRouteSpriteName_jsd_b17
gRouteSpriteName_jsd_b17:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x37, 0x00
	.global gRouteSpriteName_jsd_b19
gRouteSpriteName_jsd_b19:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x31, 0x39, 0x00
	.global gRouteSpriteName_jsd_w00
gRouteSpriteName_jsd_w00:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x77, 0x30, 0x30, 0x00
	.global gRouteSpriteName_jsd_b00
gRouteSpriteName_jsd_b00:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x30, 0x00
	.global gRouteSpriteName_jsd_b01
gRouteSpriteName_jsd_b01:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x31, 0x00
	.global gRouteSpriteName_jsd_b02
gRouteSpriteName_jsd_b02:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x32, 0x00
	.global gRouteSpriteName_jsd_b03
gRouteSpriteName_jsd_b03:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x33, 0x00
	.global gRouteSpriteName_jsd_b04
gRouteSpriteName_jsd_b04:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x30, 0x34, 0x00
	.global gRouteSpriteName_jsd_w03
gRouteSpriteName_jsd_w03:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x77, 0x30, 0x33, 0x00
	.global gRoutePage1BackgroundName
gRoutePage1BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x30, 0x00, 0x00, 0x00, 0x00
	.global gRoutePage2BackgroundName
gRoutePage2BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F
	.byte 0x62, 0x67, 0x30, 0x31, 0x00, 0x00, 0x00, 0x00
	.global gRoutePage3BackgroundName
gRoutePage3BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x30
	.byte 0x00, 0x00, 0x00, 0x00
	.global gRoutePage4BackgroundName
gRoutePage4BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x31, 0x00, 0x00, 0x00, 0x00
	.global gRoutePage5BackgroundName
gRoutePage5BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x30, 0x00, 0x00, 0x00, 0x00
	.global gRoutePage6BackgroundName
gRoutePage6BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F
	.byte 0x62, 0x67, 0x30, 0x31, 0x00, 0x00, 0x00, 0x00
	.global gRoutePage7BackgroundName
gRoutePage7BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x30
	.byte 0x00, 0x00, 0x00, 0x00
	.global gRoutePage8BackgroundName
gRoutePage8BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x31, 0x00, 0x00, 0x00, 0x00
	.global gRoutePage9BackgroundName
gRoutePage9BackgroundName:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x67, 0x30, 0x30, 0x00, 0x00, 0x00, 0x00
	.global gRouteSpriteName_jsd_b20_4
gRouteSpriteName_jsd_b20_4:
	.byte 0x6A, 0x73, 0x64, 0x5F
	.byte 0x62, 0x32, 0x30, 0x5F, 0x34, 0x00, 0x00, 0x00
	.global gRouteSpriteName_jsd_b20_5
gRouteSpriteName_jsd_b20_5:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x32, 0x30, 0x5F
	.byte 0x35, 0x00, 0x00, 0x00
	.global gRouteSpriteName_jsd_b20_1
gRouteSpriteName_jsd_b20_1:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x32, 0x30, 0x5F, 0x31, 0x00, 0x00, 0x00
	.global gRouteSpriteName_jsd_b20_2
gRouteSpriteName_jsd_b20_2:
	.byte 0x6A, 0x73, 0x64, 0x5F, 0x62, 0x32, 0x30, 0x5F, 0x32, 0x00, 0x00, 0x00
	.global gRouteSpriteName_jsd_b20_3
gRouteSpriteName_jsd_b20_3:
	.byte 0x6A, 0x73, 0x64, 0x5F
	.byte 0x62, 0x32, 0x30, 0x5F, 0x33, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gTaisenRouteMainVTable
gTaisenRouteMainVTable:
	.word _ZN31CMainAdventureScreenTaisenRouteD1Ev
	.word _ZN31CMainAdventureScreenTaisenRouteD0Ev
	.word _ZN31CMainAdventureScreenTaisenRoute10updateKeysEtt
	.word _ZN31CMainAdventureScreenTaisenRoute8updateTPEP6TPData
	.word _ZN31CMainAdventureScreenTaisenRoute4initEv
	.word _ZN12CommonScreen8isPausedEv
	.word _ZN31CMainAdventureScreenTaisenRoute6updateEi
	.word _ZN31CMainAdventureScreenTaisenRoute10updateLateEv
	.word _ZN31CMainAdventureScreenTaisenRoute5closeEv
	.word _ZN12CommonScreen17startWirelessSyncEv
	.word _ZN12CommonScreen15endWirelessSyncEv
	.word _ZN12CommonScreen20isWirelessSyncActiveEv
	.word _ZN12CommonScreen19receiveWirelessDataEv
	.word _ZN12CommonScreen19canSendWirelessDataEv
	.word _ZN12CommonScreen17writeWirelessDataEv
	.word _ZN16CommonMainScreen9fadeResetEv
	.word _ZN16CommonMainScreen10fadeUpdateEv
	.word _ZN16CommonMainScreen8blackOutEv
	.word _ZN16CommonMainScreen8whiteOutEv
	.word _ZN16CommonMainScreen6fadeInEv
	.word _ZN16CommonMainScreen9fadeBlackEv
	.word _ZN16CommonMainScreen9fadeWhiteEv
	.word _ZN16CommonMainScreen8isFadingEv
	.word _ZN16CommonMainScreen16isBrightAdjustedEv
	.word _ZN12CommonScreen8transferEPv
	.word _ZN12CommonScreen6signalEi
	.word _ZN12CommonScreen5stateEv
	.word _ZN31CMainAdventureScreenTaisenRoute12currentRouteEv
	.global gTaisenRouteSpriteNames
gTaisenRouteSpriteNames:
	.word gRoutePage1BackgroundName
	.word gRoutePage2BackgroundName
	.word gRoutePage3BackgroundName
	.word gRoutePage4BackgroundName
	.word gRoutePage5BackgroundName
	.word gRoutePage6BackgroundName
	.word gRoutePage7BackgroundName
	.word gRoutePage8BackgroundName
	.word gRoutePage9BackgroundName
	.word gRouteSpriteName_jsd_b00
	.word gRouteSpriteName_jsd_b01
	.word gRouteSpriteName_jsd_b02
	.word gRouteSpriteName_jsd_b03
	.word gRouteSpriteName_jsd_b04
	.word gRouteSpriteName_jsd_b05
	.word gRouteSpriteName_jsd_b07
	.word gRouteSpriteName_jsd_b08
	.word gRouteSpriteName_jsd_b10
	.word gRouteSpriteName_jsd_b11
	.word gRouteSpriteName_jsd_b12
	.word gRouteSpriteName_jsd_b13
	.word gRouteSpriteName_jsd_b14
	.word gRouteSpriteName_jsd_b15
	.word gRouteSpriteName_jsd_b16
	.word gRouteSpriteName_jsd_b17
	.word gRouteSpriteName_jsd_b18
	.word gRouteSpriteName_jsd_b19
	.word gRouteSpriteName_jsd_b20_1
	.word gRouteSpriteName_jsd_b20_2
	.word gRouteSpriteName_jsd_b20_3
	.word gRouteSpriteName_jsd_b20_4
	.word gRouteSpriteName_jsd_b20_5
	.word gRouteSpriteName_jsd_b21
	.word gRouteSpriteName_jsd_b30
	.word gRouteSpriteName_jsd_b33
	.word gRouteSpriteName_jsd_b34
	.word gRouteSpriteName_jsd_w00
	.word gRouteSpriteName_jsd_w03
	.global gTaisenRouteSpriteArchive
gTaisenRouteSpriteArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A
	.byte 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x70, 0x72, 0x61, 0x63, 0x74, 0x69, 0x63, 0x65, 0x2E
	.byte 0x53, 0x50, 0x4C, 0x00
	.global gTaisenRouteTeamEmblemHeader
gTaisenRouteTeamEmblemHeader:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x6D, 0x67, 0x75, 0x5F, 0x74, 0x75, 0x2E, 0x70
	.byte 0x6B, 0x68, 0x00, 0x00
	.global gTaisenRouteCursorPath
gTaisenRouteCursorPath:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x6C, 0x6F, 0x67
	.byte 0x69, 0x63, 0x2F, 0x50, 0x72, 0x61, 0x63, 0x74, 0x69, 0x63, 0x65, 0x47, 0x61, 0x6D, 0x65, 0x43
	.byte 0x75, 0x72, 0x73, 0x6F, 0x72, 0x2E, 0x64, 0x61, 0x74, 0x00, 0x00, 0x00
	.global gTaisenRouteSoundBank
gTaisenRouteSoundBank:
	.byte 0x32, 0x44, 0x5F, 0x30
	.byte 0x31, 0x33, 0x00, 0x00
	.global gTaisenRouteTeamEmblemArchive
gTaisenRouteTeamEmblemArchive:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x32, 0x64, 0x2F, 0x74, 0x65, 0x61, 0x6D, 0x2F, 0x6D, 0x67, 0x75, 0x5F, 0x74, 0x75, 0x2E, 0x70
	.byte 0x6B, 0x62, 0x00, 0x00
	.global gTaisenRoutePageSpritePath
gTaisenRoutePageSpritePath:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63
	.byte 0x33, 0x64, 0x2F, 0x70, 0x72, 0x61, 0x63, 0x74, 0x69, 0x63, 0x65, 0x2E, 0x53, 0x50, 0x44, 0x00
	.global gTaisenRouteSpritePath
gTaisenRouteSpritePath:
	.byte 0x2F, 0x64, 0x61, 0x74, 0x61, 0x5F, 0x69, 0x7A, 0x2F, 0x70, 0x69, 0x63, 0x33, 0x64, 0x2F, 0x70
	.byte 0x72, 0x61, 0x63, 0x74, 0x69, 0x63, 0x65, 0x2E, 0x53, 0x50, 0x44, 0x00
	.global gTaisenRouteSpriteNameFormat
gTaisenRouteSpriteNameFormat:
	.byte 0x25, 0x73, 0x2E, 0x70
	.byte 0x61, 0x63, 0x5F, 0x00
	.global gTaisenRouteHiddenTeamName
gTaisenRouteHiddenTeamName:
	.byte 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x00, 0x00
	.global gTaisenRouteHiddenOpponentName
gTaisenRouteHiddenOpponentName:
	.byte 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x00, 0x00
	.global gTaisenRouteRecruitSound
gTaisenRouteRecruitSound:
	.byte 0x4A, 0x31, 0x30, 0x2E
	.byte 0x53, 0x41, 0x44, 0x00
	.global gTaisenRouteGameFolder
gTaisenRouteGameFolder:
	.byte 0x47, 0x61, 0x6D, 0x65, 0x00, 0x00, 0x00, 0x00
	.global gTaisenRouteBackgroundNameFormat
gTaisenRouteBackgroundNameFormat:
	.byte 0x6A, 0x73, 0x64, 0x5F
	.byte 0x62, 0x67, 0x25, 0x73, 0x2E, 0x70, 0x61, 0x63, 0x5F, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
