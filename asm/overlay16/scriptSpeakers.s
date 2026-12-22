.public speakerFacePathFormat
.public speakerBodyPathFormat
.public speakerPalettePathFormat
.public emptySpeakerName
.public emptyFacePath
.public emptyPalettePath
.public natsumiPortraitKey
.public emptySpeakerAlias
.public zeusPortraitKey
.public emptySpeakerFallback
.public MI_CpuFill8
.public _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
.public sprintf
.public gRpgWorld
.public _ZN15CSceneDirection17openMessageWindowEPciiiiiiiii
.public _ZN15CSceneDirection10setSpeakerEiPKcS1_S1_iih
.public _ZN15CSceneDirection15getMessageFlagsEv
.public _ZN15CSceneDirection14setMessageOpenEi
.public _Z18FindActiveUnitByNoii
.public _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
.public _Z14GetCurrentModev
.public _ZN9CRpgWorld18getInteractionUnitEv
.public _ZN9CRpgWorld22getInteractionInstanceEv
.public _ZN17C2DAdventureLogic13findUnitActorEii
.public _ZN17C2DAdventureLogic12getActorByIdEi
.public _Z14GetUnitTeamIdxP4Unit
.public _ZN11CLogicThink11getTeamInfoEi
.public FUN_ov16_020f0ba4
.public FUN_0204c2ec
.public _ZN4Unit12isGoalkeeperEv
.public _Z13GetUnitWearNoP4Uniti
.public _ZN7Archive11GetFaceCodeEP4Unith
.public _ZN7Archive11GetBodyCodeEP4Unitii
.public _ZN7Archive15GetBodyPlttCodeEii
.public gLogicThink
.public g2DAdventureLogic
.public strcpy
.public strlen
.public strcmp
.public _Z25GetPitchConditionSpeedModi

	.include "/macros/function.inc"
	.text
	arm_func_start BuildSpeakerPortraitPaths
BuildSpeakerPortraitPaths: ; 0x02102478
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x98
	mov r8, r1
	mov r9, r0
	mov r0, r8
	mov r1, #0
	mov r7, r2
	mov r6, r3
	bl _Z18FindActiveUnitByNoii
	movs r4, r0
	bne _021024BC
	mov r1, r8, lsl #0x10
	ldr r0, _02102698 ; =gLogicThink
	add r2, sp, #0
	mov r1, r1, lsr #0x10
	bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
	b _0210254C
_021024BC:
	add r3, sp, #0
	mov r5, r4
	mov r2, #0x1a
_021024C8:
	ldrh r1, [r5]
	ldrh r0, [r5, #2]
	add r5, r5, #4
	subs r2, r2, #1
	strh r0, [r3, #2]
	strh r1, [r3], #4
	bne _021024C8
	ldr r0, [r4, #0x68]
	add r3, sp, #0x6c
	str r0, [sp, #0x68]
	add r5, r4, #0x6c
	mov r2, #6
_021024F8:
	ldrh r1, [r5]
	ldrh r0, [r5, #2]
	add r5, r5, #4
	subs r2, r2, #1
	strh r0, [r3, #2]
	strh r1, [r3], #4
	bne _021024F8
	ldr r0, [r4, #0x84]
	str r0, [sp, #0x84]
	ldr r0, [r4, #0x88]
	str r0, [sp, #0x88]
	ldrb r0, [r4, #0x8c]
	strb r0, [sp, #0x8c]
	ldrh r0, [r4, #0x8e]
	strh r0, [sp, #0x8e]
	ldr r0, [r4, #0x90]
	str r0, [sp, #0x90]
	ldrsh r0, [r4, #0x94]
	strh r0, [sp, #0x94]
	ldrb r0, [r4, #0x96]
	strb r0, [sp, #0x96]
_0210254C:
	cmp r6, #0
	mov r5, #0
	bne _0210261C
	bl _Z14GetCurrentModev
	cmp r0, #3
	bne _021025B4
	ldr r6, _0210269C ; =0x020A9C40
	mov r0, r6
	bl _ZN9CRpgWorld18getInteractionUnitEv
	mov r4, r0
	mov r0, r6
	bl _ZN9CRpgWorld22getInteractionInstanceEv
	cmp r4, r8
	mov r2, r0
	ldr r4, _021026A0 ; =g2DAdventureLogic
	movne r2, r5
	ldr r0, [r4]
	mov r1, r8
	bl _ZN17C2DAdventureLogic13findUnitActorEii
	movs r1, r0
	ldreqh r6, [sp, #0x58]
	beq _0210261C
	ldr r0, [r4]
	bl _ZN17C2DAdventureLogic12getActorByIdEi
	ldrh r6, [r0, #0xa8]
	b _0210261C
_021025B4:
	cmp r4, #0
	beq _02102618
	mov r0, r4
	bl _Z14GetUnitTeamIdxP4Unit
	mov r1, r0
	ldr r0, _02102698 ; =gLogicThink
	bl _ZN11CLogicThink11getTeamInfoEi
	ldrh r6, [r0, #0x28]
	cmp r6, #0
	ldreqh r6, [r0, #0x26]
	mov r0, r6
	bl FUN_ov16_020f0ba4
	cmp r0, #0
	beq _0210261C
	ldr r0, _02102698 ; =gLogicThink
	mov r1, r4
	bl FUN_0204c2ec
	cmp r0, #0
	mov r5, #0
	moveq r5, #2
	mov r0, r4
	bl _ZN4Unit12isGoalkeeperEv
	cmp r0, #0
	addne r5, r5, #1
	b _0210261C
_02102618:
	ldrh r6, [sp, #0x58]
_0210261C:
	add r4, sp, #0
	mov r1, r6
	mov r0, r4
	bl _Z13GetUnitWearNoP4Uniti
	mov r6, r0
	mov r0, r4
	and r1, r7, #0xff
	bl _ZN7Archive11GetFaceCodeEP4Unith
	movs r2, r0
	mvneq r0, #0
	streq r0, [r9, #0xc0]
	ldr r1, _021026A4 ; =0x02119C40
	mov r0, r9
	bl sprintf
	add r0, sp, #0
	mov r1, r6
	mov r2, r5
	bl _ZN7Archive11GetBodyCodeEP4Unitii
	mov r2, r0
	ldr r1, _021026A8 ; =0x02119C4C
	add r0, r9, #0x40
	bl sprintf
	mov r0, r6
	mov r1, r5
	bl _ZN7Archive15GetBodyPlttCodeEii
	mov r2, r0
	ldr r1, _021026AC ; =0x02119C58
	add r0, r9, #0x80
	bl sprintf
	add sp, sp, #0x98
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02102698: .word gLogicThink
_0210269C: .word gRpgWorld
_021026A0: .word g2DAdventureLogic
_021026A4: .word speakerFacePathFormat
_021026A8: .word speakerBodyPathFormat
_021026AC: .word speakerPalettePathFormat
	arm_func_end BuildSpeakerPortraitPaths

	arm_func_start _ZN18CSceneScriptThread21scriptOpenUnitMessageEP12SScriptEventPl
_ZN18CSceneScriptThread21scriptOpenUnitMessageEP12SScriptEventPl: ; 0x021026B0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x218
	add r9, sp, #0x68
	mov r6, r0
	mov r4, r2
	mov r8, #0
	mov r5, r1
	mov r0, r9
	mov r1, r8
	mov r2, #0x80
	mov r7, #1
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021026F8
	cmp r0, #1
	beq _02102AD0
	b _02102B0C
_021026F8:
	mov r0, r6
	mov r1, r5
	mov r2, r9
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp, #0x6c]
	mov r1, r8
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	beq _02102838
	add r7, sp, #0xe8
	mov r8, r0
	mov r3, #0xe
_0210272C:
	ldrb r2, [r8]
	ldrb r1, [r8, #1]
	add r8, r8, #2
	subs r3, r3, #1
	strb r1, [r7, #1]
	strb r2, [r7], #2
	bne _0210272C
	add r7, sp, #0x104
	add r8, r0, #0x1c
	mov r3, #8
_02102754:
	ldrb r2, [r8]
	ldrb r1, [r8, #1]
	add r8, r8, #2
	subs r3, r3, #1
	strb r1, [r7, #1]
	strb r2, [r7], #2
	bne _02102754
	add r7, sp, #0x114
	add r8, r0, #0x2c
	mov r3, #0x10
_0210277C:
	ldrb r2, [r8]
	ldrb r1, [r8, #1]
	add r8, r8, #2
	subs r3, r3, #1
	strb r1, [r7, #1]
	strb r2, [r7], #2
	bne _0210277C
	ldrb r1, [r0, #0x4c]
	strb r1, [sp, #0x134]
	ldrb r1, [r0, #0x4d]
	strb r1, [sp, #0x135]
	ldrh r2, [r0, #0x4e]
	add r1, sp, #0x11c
	strh r2, [r1, #0x1a]
	ldrh r3, [r0, #0x50]
	ldrh r2, [r0, #0x52]
	strh r3, [r1, #0x1c]
	strh r2, [r1, #0x1e]
	ldrh r3, [r0, #0x54]
	ldrh r2, [r0, #0x56]
	strh r3, [r1, #0x20]
	strh r2, [r1, #0x22]
	ldrh r2, [r0, #0x58]
	strh r2, [r1, #0x24]
	ldrb r2, [r0, #0x5a]
	strb r2, [sp, #0x142]
	ldrb r2, [r0, #0x5b]
	strb r2, [sp, #0x143]
	ldrb r2, [r0, #0x5c]
	strb r2, [sp, #0x144]
	ldrb r2, [r0, #0x5d]
	strb r2, [sp, #0x145]
	ldrh r2, [r0, #0x5e]
	strh r2, [r1, #0x2a]
	ldrh r2, [r0, #0x60]
	strh r2, [r1, #0x2c]
	ldrb r2, [r0, #0x62]
	strb r2, [sp, #0x14a]
	ldrb r2, [r0, #0x63]
	strb r2, [sp, #0x14b]
	ldrb r3, [r0, #0x64]
	ldrb r2, [r0, #0x65]
	strb r3, [sp, #0x14c]
	strb r2, [sp, #0x14d]
	ldrh r0, [r0, #0x66]
	strh r0, [r1, #0x32]
	b _0210285C
_02102838:
	ldr r1, [sp, #0x6c]
	ldr r0, _02102B30 ; =gLogicThink
	mov r1, r1, lsl #0x10
	add r2, sp, #0xe8
	mov r1, r1, lsr #0x10
	bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
	cmp r0, #0
	streqb r7, [r5, #0xa]
	beq _02102B0C
_0210285C:
	mov r8, #0
	add r0, sp, #0x40
	mov r1, r8
	mov r2, #0x28
	mov r7, #1
	bl MI_CpuFill8
	add r0, sp, #0x150
	mov r1, r8
	mov r2, #0xc8
	bl MI_CpuFill8
	add r8, sp, #0x1f
	add r1, sp, #0x104
	mov r0, r8
	str r1, [sp, #0x40]
	bl strcpy
	mov r0, r8
	bl strlen
	cmp r0, #0
	beq _02102948
	cmp r0, #1
	bne _021028CC
	ldrsb r0, [sp, #0x1f]
	subs r0, r0, #0x30
	bmi _02102948
	cmp r0, #9
	ldrle r0, _02102B34 ; =0x02119C64
	strle r0, [sp, #0x40]
	b _02102948
_021028CC:
	sub r1, r0, #2
	add r0, sp, #0x1c
	add r1, r8, r1
	bl strcpy
	ldrb r0, [sp, #0x1c]
	cmp r0, #0x82
	bne _02102900
	ldrsb r0, [sp, #0x1d]
	subs r0, r0, #0x4f
	bmi _02102918
	cmp r0, #9
	ldrle r0, _02102B38 ; =0x02119C68
	b _02102914
_02102900:
	ldrsb r0, [sp, #0x1d]
	subs r0, r0, #0x30
	bmi _02102918
	cmp r0, #9
	ldrle r0, _02102B3C ; =0x02119C6C
_02102914:
	strle r0, [sp, #0x40]
_02102918:
	ldr r1, _02102B40 ; =0x02119C70
	add r0, sp, #0x1f
	bl strcmp
	cmp r0, #0
	ldreq r0, _02102B44 ; =0x02119C7C
	ldr r1, _02102B48 ; =0x02119C80
	streq r0, [sp, #0x40]
	add r0, sp, #0x1f
	bl strcmp
	cmp r0, #0
	ldreq r0, _02102B4C ; =0x02119C8C
	streq r0, [sp, #0x40]
_02102948:
	ldr r0, _02102B30 ; =gLogicThink
	bl _Z25GetPitchConditionSpeedModi
	cmp r0, #0
	beq _02102970
	ldr r0, [sp, #0x68]
	cmp r0, #1
	streq r7, [sp, #0x44]
	movne r0, #2
	strne r0, [sp, #0x44]
	b _02102974
_02102970:
	str r7, [sp, #0x44]
_02102974:
	ldr r0, [sp, #0x7c]
	ldr r3, [sp, #0x68]
	add r0, r0, #1
	mov r2, #0xf0
	mov r1, #3
	str r3, [sp, #0x48]
	str r3, [sp, #0x58]
	str r2, [sp, #0x5c]
	str r1, [sp, #0x60]
	cmp r0, #5
	addls pc, pc, r0, lsl #2
	b _021029FC
_021029A4: ; jump table
	b _021029BC ; case 0
	b _021029C4 ; case 1
	b _021029E0 ; case 2
	b _021029E4 ; case 3
	b _021029EC ; case 4
	b _021029F4 ; case 5
_021029BC:
	sub r0, r1, #4
	b _021029F8
_021029C4:
	ldrb r0, [sp, #0x142]
	cmp r0, #2
	movne r0, #0xc
	strne r0, [sp, #0x64]
	moveq r0, #0xb
	streq r0, [sp, #0x64]
	b _021029FC
_021029E0:
	b _021029E4
_021029E4:
	mov r0, #0xc
	b _021029F8
_021029EC:
	mov r0, #0xd
	b _021029F8
_021029F4:
	mov r0, #0xa
_021029F8:
	str r0, [sp, #0x64]
_021029FC:
	ldr r8, [sp, #0x74]
	ldr r1, [sp, #0x6c]
	ldr r2, [sp, #0x70]
	ldr r3, [sp, #0x78]
	add r0, sp, #0x150
	str r7, [sp, #0x210]
	str r8, [sp, #0x214]
	bl BuildSpeakerPortraitPaths
	ldr r0, [sp, #0x80]
	cmp r0, #0
	bne _02102A44
	ldr r0, [sp, #0x210]
	str r7, [sp, #0x50]
	cmp r0, #1
	streq r7, [sp, #0x4c]
	movne r0, #5
	strne r0, [sp, #0x4c]
	str r7, [sp, #0x54]
_02102A44:
	ldr r0, [sp, #0x4c]
	str r0, [sp]
	ldr r0, [sp, #0x50]
	str r0, [sp, #4]
	ldr r0, [sp, #0x54]
	str r0, [sp, #8]
	ldr r0, [sp, #0x58]
	str r0, [sp, #0xc]
	ldr r0, [sp, #0x5c]
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x60]
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x64]
	str r0, [sp, #0x18]
	ldr r0, [r6]
	ldr r1, [sp, #0x40]
	ldr r2, [sp, #0x44]
	ldr r3, [sp, #0x48]
	bl _ZN15CSceneDirection17openMessageWindowEPciiiiiiiii
	add r0, sp, #0x1d0
	str r0, [sp]
	ldr r0, [sp, #0x210]
	add r2, sp, #0x150
	str r0, [sp, #4]
	ldr r0, [sp, #0x214]
	add r3, sp, #0x190
	str r0, [sp, #8]
	ldrb r0, [sp, #0x13b]
	str r0, [sp, #0xc]
	ldr r0, [r6]
	ldr r1, [sp, #0x48]
	bl _ZN15CSceneDirection10setSpeakerEiPKcS1_S1_iih
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02102AD0:
	ldr r0, [r6]
	mov r7, #1
	bl _ZN15CSceneDirection15getMessageFlagsEv
	tst r0, #0x50
	bne _02102B0C
	ldrsb r0, [r5, #9]
	cmp r0, #0
	beq _02102AFC
	ldr r0, [r6]
	mov r1, r7
	bl _ZN15CSceneDirection14setMessageOpenEi
_02102AFC:
	ldrsb r0, [r5, #0xb]
	strb r7, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02102B0C:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x218
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02102B30: .word gLogicThink
_02102B34: .word emptySpeakerName
_02102B38: .word emptyFacePath
_02102B3C: .word emptyPalettePath
_02102B40: .word natsumiPortraitKey
_02102B44: .word emptySpeakerAlias
_02102B48: .word zeusPortraitKey
_02102B4C: .word emptySpeakerFallback
	arm_func_end _ZN18CSceneScriptThread21scriptOpenUnitMessageEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread25scriptOpenPortraitMessageEP12SScriptEventPl
_ZN18CSceneScriptThread25scriptOpenPortraitMessageEP12SScriptEventPl: ; 0x02102B50
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x18c
	add r4, sp, #0x44
	mov r8, r0
	mov r6, r2
	mov r5, #0
	mov r7, r1
	mov r0, r4
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r7, #0xb]
	cmp r0, #0
	beq _02102B94
	cmp r0, #1
	beq _02102CA8
	b _02102CE4
_02102B94:
	mov r0, r8
	mov r1, r7
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r7, #4]
	add r0, sp, #0x1c
	mov r1, r5
	mov r2, #0x28
	bl MI_CpuFill8
	add r4, sp, #0xc4
	mov r1, r5
	mov r0, r4
	mov r2, #0xc8
	bl MI_CpuFill8
	ldr r0, [sp, #0x28]
	str r0, [sp]
	ldr r0, [sp, #0x2c]
	str r0, [sp, #4]
	ldr r0, [sp, #0x30]
	str r0, [sp, #8]
	ldr r0, [sp, #0x34]
	str r0, [sp, #0xc]
	ldr r0, [sp, #0x38]
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x3c]
	str r0, [sp, #0x14]
	str r5, [sp, #0x18]
	ldr r0, [r8]
	ldr r1, [sp, #0x1c]
	ldr r2, [sp, #0x20]
	ldr r3, [sp, #0x24]
	bl _ZN15CSceneDirection17openMessageWindowEPciiiiiiiii
	ldr r1, [sp, #0x48]
	cmp r1, #0
	ble _02102C60
	ldr lr, [sp, #0x50]
	ldr r12, [sp, #0x54]
	ldr r2, [sp, #0x4c]
	ldr r3, [sp, #0x58]
	mov r0, r4
	str lr, [sp, #0x184]
	str r12, [sp, #0x188]
	bl BuildSpeakerPortraitPaths
	add r0, sp, #0x144
	str r0, [sp]
	ldr r0, [sp, #0x184]
	add r3, sp, #0x104
	str r0, [sp, #4]
	mov r2, r4
	ldr r0, [sp, #0x188]
	b _02102C88
_02102C60:
	ldr r1, [sp, #0x50]
	ldr r0, [sp, #0x54]
	str r1, [sp, #0x184]
	str r0, [sp, #0x188]
	str r5, [sp]
	ldr r0, [sp, #0x184]
	mov r2, r5
	str r0, [sp, #4]
	ldr r0, [sp, #0x188]
	mov r3, r5
_02102C88:
	str r0, [sp, #8]
	str r5, [sp, #0xc]
	ldr r0, [r8]
	ldr r1, [sp, #0x44]
	bl _ZN15CSceneDirection10setSpeakerEiPKcS1_S1_iih
	ldrsb r0, [r7, #0xb]
	add r0, r0, #1
	strb r0, [r7, #0xb]
_02102CA8:
	ldr r0, [r8]
	bl _ZN15CSceneDirection15getMessageFlagsEv
	tst r0, #0x10
	bne _02102CE4
	ldrsb r0, [r7, #9]
	cmp r0, #0
	beq _02102CD0
	ldr r0, [r8]
	mov r1, #1
	bl _ZN15CSceneDirection14setMessageOpenEi
_02102CD0:
	ldrsb r0, [r7, #0xb]
	mov r1, #1
	strb r1, [r7, #0xa]
	add r0, r0, #1
	strb r0, [r7, #0xb]
_02102CE4:
	cmp r6, #0
	ldrnesb r0, [r7, #0xa]
	strne r0, [r6]
	ldrsb r0, [r7, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x18c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	arm_func_end _ZN18CSceneScriptThread25scriptOpenPortraitMessageEP12SScriptEventPl
