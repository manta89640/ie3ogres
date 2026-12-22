	.include "/macros/function.inc"
.public _ZN11CLogicThink14removeTeamUnitEit
.public _ZN11CLogicThink20loadFieldEnvironmentEt
.public _ZN11CLogicThink13addRosterUnitEtsiih
.public _ZN10CUtilLogic19listScoutCandidatesEPt
.public _ZN10CUtilLogic22listHeadhuntCandidatesEPt
.public _ZN10CUtilLogic18getUnitSearchCountEv
.public MI_CpuFill8
.public STD_CopyString
.public _Z17UnitSaveSetWearNoP12st_unit_savet
.public _Z18FindActiveUnitByNoti
.public _Z7GetUniti
.public _ZN11CLogicThink18loadUnitSearchDataEv
.public _ZN11CLogicThink21releaseUnitSearchDataEv
.public _ZN11CLogicThink15getWirelessSeedEv
.public _ZN11CLogicThink17equipUnitItemByNoEttii
.public _ZN11CLogicThink19getTeamRosterUnitNoEii
.public _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
.public _ZN4Unit11getSaveDataEv
.public _ZN4Unit12setUniformNoEhi
.public _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
.public _ZN8CUnitMan15removeCompanionEs
.public _ZN8CUnitMan7hasUnitEti
.public gActiveUnitMan
.public gAllocator
.public gGameData
.public gLogicThink
.public gUtilLogic
.public gScriptScoutDataPath
.public gScriptHeadhuntDataPath
.public gScriptConnectionLevelPath
.public gScriptRestPointPath

	.text
	arm_func_start _ZN18CSceneScriptThread26scriptLoadFieldEnvironmentEP12SScriptEventPl
_ZN18CSceneScriptThread26scriptLoadFieldEnvironmentEP12SScriptEventPl: ; 0x0210CF74
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r6, sp, #0
	mov r7, r0
	mov r5, r1
	mov r4, r2
	mov r0, r6
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	ldr r0, _0210CFF4 ; =0x020A0640
	and r1, r1, #0xff
	strh r1, [r0, #0xa2]
	ldrh r1, [r0, #0xa2]
	ldr r0, _0210CFF8 ; =gLogicThink
	bl _ZN11CLogicThink20loadFieldEnvironmentEt
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
	add r1, r1, #1
	strb r1, [r5, #0xb]
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_0210CFF4: .word gGameData
_0210CFF8: .word gLogicThink
	arm_func_end _ZN18CSceneScriptThread26scriptLoadFieldEnvironmentEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread21scriptAddEquippedUnitEP12SScriptEventPl
_ZN18CSceneScriptThread21scriptAddEquippedUnitEP12SScriptEventPl: ; 0x0210CFFC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x98
	add r7, sp, #0x18
	mov r8, r0
	mov r5, #0
	mov r10, r1
	mov r4, #0x80
	mov r9, r2
	mov r0, r7
	mov r1, r5
	mov r2, r4
	mov r6, #1
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r10
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r10, #4]
	ldr r0, [sp, #0x18]
	ldr r2, [sp, #0x20]
	orr r0, r0, #0x8000
	mov r0, r0, lsl #0x10
	ldr r1, [sp, #0x24]
	mov r0, r0, lsr #0x10
	str r0, [sp, #0x14]
	mov r0, r2, lsl #0x10
	mov r0, r0, lsr #0x10
	str r0, [sp, #0xc]
	mov r0, r1, lsl #0x10
	mov r0, r0, lsr #0x10
	str r0, [sp, #8]
	ldr r0, [sp, #0x1c]
	sub r11, r4, #0x81
	str r0, [sp, #0x10]
_0210D084:
	mov r0, r5
	bl _Z7GetUniti
	cmp r0, #0
	moveq r11, r5
	beq _0210D0A4
	add r5, r5, #1
	cmp r5, #8
	blt _0210D084
_0210D0A4:
	ldr r7, _0210D1A0 ; =gLogicThink
	ldr r4, _0210D1A4 ; =0x0209A11C
	mov r8, #1
	mov r5, #0
_0210D0B4:
	mov r0, r7
	mov r1, r6
	mov r2, r8
	bl _ZN11CLogicThink19getTeamRosterUnitNoEii
	movs r1, r0
	beq _0210D0EC
	ldr r0, [r4]
	mov r2, r5
	bl _ZN8CUnitMan7hasUnitEti
	cmp r0, #0
	beq _0210D0EC
	add r8, r8, #1
	cmp r8, #0x10
	ble _0210D0B4
_0210D0EC:
	mvn r0, #0
	cmp r11, r0
	mov r4, #1
	beq _0210D17C
	cmp r8, #0x10
	mov r5, r4
	bgt _0210D17C
	add r1, r0, #0x1000
	ldr r0, [sp, #0x14]
	mov r6, #0x32
	and r0, r0, r1
	mov r1, r0, lsl #0x10
	str r6, [sp]
	mov r6, #0
	ldr r0, _0210D1A0 ; =gLogicThink
	mov r2, r11
	mov r3, r5
	mov r1, r1, lsr #0x10
	str r6, [sp, #4]
	bl _ZN11CLogicThink13addRosterUnitEtsiih
	movs r6, r0
	beq _0210D164
	bl _ZN4Unit11getSaveDataEv
	ldr r1, [sp, #0xc]
	bl _Z17UnitSaveSetWearNoP12st_unit_savet
	ldr r1, [sp, #0x10]
	mov r0, r6
	mov r2, r5
	and r1, r1, #0xff
	bl _ZN4Unit12setUniformNoEhi
_0210D164:
	ldr r0, _0210D1A0 ; =gLogicThink
	ldr r1, [sp, #0x14]
	ldr r2, [sp, #8]
	mov r3, #0
	str r3, [sp]
	bl _ZN11CLogicThink17equipUnitItemByNoEttii
_0210D17C:
	ldrsb r0, [r10, #0xb]
	strb r4, [r10, #0xa]
	cmp r9, #0
	add r0, r0, #1
	strb r0, [r10, #0xb]
	strne r4, [r9]
	mov r0, #1
	add sp, sp, #0x98
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0210D1A0: .word gLogicThink
_0210D1A4: .word gActiveUnitMan
	arm_func_end _ZN18CSceneScriptThread21scriptAddEquippedUnitEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread21scriptRemoveCompanionEP12SScriptEventPl
_ZN18CSceneScriptThread21scriptRemoveCompanionEP12SScriptEventPl: ; 0x0210D1A8
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r8, r0
	mov r4, r2
	mov r6, #0
	mov r5, r1
	mov r0, r7
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	ldr r0, _0210D254 ; =gLogicThink
	orr r1, r1, #0x8000
	mov r1, r1, lsl #0x10
	mov r7, r1, lsr #0x10
	mov r1, #1
	mov r2, r7
	bl _ZN11CLogicThink14removeTeamUnitEit
	mov r0, r7
	mov r1, r6
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0210D22C
	ldr r2, _0210D258 ; =0x0209A11C
	ldrsh r1, [r0, #0x94]
	ldr r0, [r2]
	bl _ZN8CUnitMan15removeCompanionEs
_0210D22C:
	ldrsb r1, [r5, #0xb]
	mov r0, #1
	strb r0, [r5, #0xa]
	add r1, r1, #1
	strb r1, [r5, #0xb]
	cmp r4, #0
	strne r0, [r4]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0210D254: .word gLogicThink
_0210D258: .word gActiveUnitMan
	arm_func_end _ZN18CSceneScriptThread21scriptRemoveCompanionEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread22scriptGetTrainingCountEP12SScriptEventPl
_ZN18CSceneScriptThread22scriptGetTrainingCountEP12SScriptEventPl: ; 0x0210D25C
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r4, sp, #0
	mov r8, r0
	mov r6, r2
	mov r5, #0
	mov r7, r1
	mov r0, r4
	mov r1, r5
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r8
	mov r1, r7
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r1, #1
	ldrsb r2, [r7, #0xb]
	strb r1, [r7, #0xa]
	str r0, [r7, #4]
	add r1, r2, #1
	strb r1, [r7, #0xb]
	ldr r0, [sp]
	mov r1, r5
	bl _Z18FindActiveUnitByNoti
	cmp r0, #0
	beq _0210D2CC
	bl _ZN4Unit11getSaveDataEv
	ldrb r5, [r0, #0x5d]
_0210D2CC:
	cmp r6, #0
	strne r5, [r6]
	mov r0, #1
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end _ZN18CSceneScriptThread22scriptGetTrainingCountEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread18scriptGetScoutCostEP12SScriptEventPl
_ZN18CSceneScriptThread18scriptGetScoutCostEP12SScriptEventPl: ; 0x0210D2E0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x100
	mov r5, #0
	mov r6, r1
	mov r8, r2
	add r7, sp, #0x80
	mov r9, r0
	mov r0, r7
	mov r1, r5
	mov r2, #0x80
	mov r4, r5
	bl MI_CpuFill8
	mov r0, r9
	mov r1, r6
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	mov r9, #1
	ldrsb r1, [r6, #0xb]
	str r0, [r6, #4]
	ldr r7, _0210D498 ; =gLogicThink
	add r0, r1, #1
	strb r0, [r6, #0xb]
	strb r9, [r6, #0xa]
	ldr r6, [r7, #0x7ec]
	cmp r6, #0
	bne _0210D358
	mov r0, r7
	bl _ZN11CLogicThink18loadUnitSearchDataEv
	ldr r6, [r7, #0x7ec]
	mov r5, r9
_0210D358:
	ldr r0, _0210D49C ; =0x02099F44
	ldr r0, [r0]
	bl _ZN10CUtilLogic18getUnitSearchCountEv
	cmp r0, #0
	mov r2, #0
	ble _0210D390
	ldr r3, [sp, #0x80]
_0210D374:
	ldrh r1, [r6, #0x24]
	cmp r1, r3
	beq _0210D390
	add r2, r2, #1
	cmp r2, r0
	add r6, r6, #0x2c
	blt _0210D374
_0210D390:
	ldrb r6, [r6, #0x2a]
	add r1, sp, #0x58
	cmp r6, #1
	bne _0210D3B0
	ldr r0, _0210D49C ; =0x02099F44
	ldr r0, [r0]
	bl _ZN10CUtilLogic19listScoutCandidatesEPt
	b _0210D3BC
_0210D3B0:
	ldr r0, _0210D49C ; =0x02099F44
	ldr r0, [r0]
	bl _ZN10CUtilLogic22listHeadhuntCandidatesEPt
_0210D3BC:
	mov r7, r0
	cmp r5, #0
	beq _0210D3D0
	ldr r0, _0210D498 ; =gLogicThink
	bl _ZN11CLogicThink21releaseUnitSearchDataEv
_0210D3D0:
	cmp r7, #0
	mvn r5, #0
	mov r3, #0
	ble _0210D40C
	ldr r9, [sp, #0x80]
	add r1, sp, #0x58
_0210D3E8:
	mov r2, r3, lsl #3
	ldrh r0, [r1, r2]
	cmp r9, r0
	addeq r0, sp, #0x5c
	ldreqb r5, [r0, r2]
	beq _0210D40C
	add r3, r3, #1
	cmp r3, r7
	blt _0210D3E8
_0210D40C:
	cmn r5, #1
	addeq sp, sp, #0x100
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	cmp r6, #1
	add r0, sp, #0x18
	bne _0210D430
	ldr r1, _0210D4A0 ; =0x02119D54
	b _0210D434
_0210D430:
	ldr r1, _0210D4A4 ; =0x02119D74
_0210D434:
	bl STD_CopyString
	ldr r3, _0210D4A8 ; =gAllocator
	add r1, sp, #0x14
	ldr r0, [r3]
	str r1, [sp, #0x10]
	cmp r0, #0
	beq _0210D480
	sub r1, r5, #1
	mov r1, r1, lsl #2
	add r1, r1, #2
	str r1, [sp]
	mov r1, #4
	str r1, [sp, #4]
	str r4, [sp, #8]
	mov r4, #1
	add r1, sp, #0x18
	add r2, sp, #0x10
	str r4, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_0210D480:
	ldrb r0, [sp, #0x14]
	cmp r8, #0
	strne r0, [r8]
	mov r0, #1
	add sp, sp, #0x100
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_0210D498: .word gLogicThink
_0210D49C: .word gUtilLogic
_0210D4A0: .word gScriptScoutDataPath
_0210D4A4: .word gScriptHeadhuntDataPath
_0210D4A8: .word gAllocator
	arm_func_end _ZN18CSceneScriptThread18scriptGetScoutCostEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread24scriptGetConnectionLevelEP12SScriptEventPl
_ZN18CSceneScriptThread24scriptGetConnectionLevelEP12SScriptEventPl: ; 0x0210D4AC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x94
	sub sp, sp, #0x400
	add r9, sp, #0x400
	add r9, r9, #0x14
	mov r5, r0
	mov r4, r2
	mov r6, #0
	mov r7, r1
	mov r0, r9
	mov r1, r6
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r5
	mov r2, r9
	mov r1, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r7, #4]
	ldrsb r0, [r7, #0xb]
	mov r9, #1
	ldr r3, _0210D5AC ; =gAllocator
	add r0, r0, #1
	strb r0, [r7, #0xb]
	strb r9, [r7, #0xa]
	add r0, sp, #0x14
	str r0, [sp, #0x10]
	ldr r0, [r3]
	ldr r1, _0210D5B0 ; =0x02119D94
	cmp r0, #0
	beq _0210D53C
	str r6, [sp]
	str r6, [sp, #4]
	str r6, [sp, #8]
	add r2, sp, #0x10
	str r9, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_0210D53C:
	add r7, sp, #0x10
	mov r0, r5
	mov r1, r7
	bl _ZN18CSceneScriptThread17readTableHalfwordEPPt
	mov r10, r0
	cmp r10, #0
	mov r9, #0
	ble _0210D594
_0210D55C:
	mov r0, r5
	mov r1, r7
	bl _ZN18CSceneScriptThread17readTableHalfwordEPPt
	mov r6, r0
	mov r0, r5
	mov r1, r7
	bl _ZN18CSceneScriptThread17readTableHalfwordEPPt
	ldr r1, [sp, #0x414]
	cmp r6, r1
	moveq r8, r0
	beq _0210D594
	add r9, r9, #1
	cmp r9, r10
	blt _0210D55C
_0210D594:
	cmp r4, #0
	strne r8, [r4]
	mov r0, #1
	add sp, sp, #0x94
	add sp, sp, #0x400
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_0210D5AC: .word gAllocator
_0210D5B0: .word gScriptConnectionLevelPath
	arm_func_end _ZN18CSceneScriptThread24scriptGetConnectionLevelEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread18scriptGetRestPointEP12SScriptEventPl
_ZN18CSceneScriptThread18scriptGetRestPointEP12SScriptEventPl: ; 0x0210D5B4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x94
	sub sp, sp, #0x400
	add r8, sp, #0x400
	add r8, r8, #0x14
	mov r7, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r8
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	mov r0, r7
	mov r1, r6
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	ldrsb r0, [r6, #0xb]
	mov r12, #1
	ldr r3, _0210D6C0 ; =gAllocator
	add r0, r0, #1
	strb r0, [r6, #0xb]
	strb r12, [r6, #0xa]
	add r0, sp, #0x14
	str r0, [sp, #0x10]
	ldr r0, [r3]
	ldr r1, _0210D6C4 ; =0x02119DB4
	cmp r0, #0
	beq _0210D644
	str r4, [sp]
	str r4, [sp, #4]
	str r4, [sp, #8]
	add r2, sp, #0x10
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_0210D644:
	add r6, sp, #0x10
	mov r0, r7
	mov r1, r6
	bl _ZN18CSceneScriptThread17readTableHalfwordEPPt
	mov r10, r0
	mov r9, #0
	ldr r0, _0210D6C8 ; =gLogicThink
	mov r1, r9
	bl _ZN11CLogicThink15getWirelessSeedEv
	mov r8, r0
	cmp r10, #0
	mov r0, #0x32
	ble _0210D6A8
_0210D678:
	mov r0, r7
	mov r1, r6
	bl _ZN18CSceneScriptThread17readTableHalfwordEPPt
	mov r4, r0
	mov r0, r7
	mov r1, r6
	bl _ZN18CSceneScriptThread17readTableHalfwordEPPt
	cmp r8, r4
	beq _0210D6A8
	add r9, r9, #1
	cmp r9, r10
	blt _0210D678
_0210D6A8:
	cmp r5, #0
	strne r0, [r5]
	mov r0, #1
	add sp, sp, #0x94
	add sp, sp, #0x400
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_0210D6C0: .word gAllocator
_0210D6C4: .word gScriptRestPointPath
_0210D6C8: .word gLogicThink
	arm_func_end _ZN18CSceneScriptThread18scriptGetRestPointEP12SScriptEventPl

	arm_func_start _ZN18CSceneScriptThread17readTableHalfwordEPPt
_ZN18CSceneScriptThread17readTableHalfwordEPPt: ; 0x0210D6CC
	ldr r2, [r1]
	ldrh r0, [r2], #2
	str r2, [r1]
	bx lr
	arm_func_end _ZN18CSceneScriptThread17readTableHalfwordEPPt
