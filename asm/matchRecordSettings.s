
	.include "/macros/function.inc"
	.include "/include/arm9_0206f0b8.inc"

	.public _ZN14BattleRuleInfo17enableSpecialRuleEv
	.public _ZN14BattleRuleInfo12isMiniBattleEv
	.public _ZN11CLogicThink16finishSaveChecksEv
	.public _ZN11CLogicThink22setUnitSaveCrcDisabledEh
	.public _ZN11CLogicThink22updateAllSaveChecksumsEv
	.public _ZN11CLogicThink22verifyAllSaveChecksumsEv
	.public _ZN11CLogicThink14SetNextRuleIdxEP12st_save_userh
	.public _ZN11CLogicThink17SetNextEnemyLevelEP12st_save_userha
	.public _ZN11CLogicThink12SetRightHandEP12st_save_userh
	.public _ZN11CLogicThink14SetRpgTitleIdxEP12st_save_usera
	.public _ZN11CLogicThink13SetUserIdWordEP12st_save_userim
	.public _ZN11CLogicThink18SetNextEnemyTeamNoEP12st_save_usert
	.public _ZN11CLogicThink14SetNextFieldNoEP12st_save_usert
	.public _ZN11CLogicThink12SetItemLevelEP12st_save_usert
	.public _ZN11CLogicThink23copyLogicRecordToBufferEPvm
	.public _ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData
	.public _ZN11CLogicThink17updateUnitSaveCrcEP12st_unit_save
	.public _ZN14BattleRuleInfo20isTeamKeeperRequiredEi
	.public ReadGameRuleRecord
	.public _ZN11CLogicThink12loadTeamDataEtP9STeamData
	.public AddMatchUnitFromSave
	.public _ZN11CLogicThink11getTeamInfoEi
	.public _ZN11CLogicThink19getTeamAverageLevelEi
	.text
	.public _ZN11CLogicThink14readGameRecordEiP11SGameRecord
	arm_func_start _ZN11CLogicThink18setNextEnemyTeamNoEi
_ZN11CLogicThink18setNextEnemyTeamNoEi: ; 0x0207287C
	mov r1, r1, lsl #0x10
	ldr r0, _02072890 ; =0x020A0B00
	ldr r12, _02072894 ; =_ZN11CLogicThink18SetNextEnemyTeamNoEP12st_save_usert
	mov r1, r1, lsr #0x10
	bx r12
_02072890: .word gTeamTacticsTable
_02072894: .word _ZN11CLogicThink18SetNextEnemyTeamNoEP12st_save_usert
	arm_func_end _ZN11CLogicThink18setNextEnemyTeamNoEi

	arm_func_start _ZN11CLogicThink12getMatchSeedEv
_ZN11CLogicThink12getMatchSeedEv: ; 0x02072898
	ldr r0, _020728A4 ; =0x020A0A40
	ldrh r0, [r0, #0xf0]
	bx lr
_020728A4: .word unk_020A0A40
	arm_func_end _ZN11CLogicThink12getMatchSeedEv

	arm_func_start _ZN11CLogicThink14setNextFieldNoEi
_ZN11CLogicThink14setNextFieldNoEi: ; 0x020728A8
	mov r1, r1, lsl #0x10
	ldr r0, _020728BC ; =0x020A0B00
	ldr r12, _020728C0 ; =_ZN11CLogicThink14SetNextFieldNoEP12st_save_usert
	mov r1, r1, lsr #0x10
	bx r12
_020728BC: .word gTeamTacticsTable
_020728C0: .word _ZN11CLogicThink14SetNextFieldNoEP12st_save_usert
	arm_func_end _ZN11CLogicThink14setNextFieldNoEi

	arm_func_start _ZN11CLogicThink15getMatchFieldIdEv
_ZN11CLogicThink15getMatchFieldIdEv: ; 0x020728C4
	ldr r0, _020728D0 ; =0x020A0A40
	ldrh r0, [r0, #0xee]
	bx lr
_020728D0: .word unk_020A0A40
	arm_func_end _ZN11CLogicThink15getMatchFieldIdEv

	arm_func_start _ZN11CLogicThink14setNextRuleIdxEi
_ZN11CLogicThink14setNextRuleIdxEi: ; 0x020728D4
	ldr r0, _020728E0 ; =0x020A0B00
	ldr r12, _020728E4 ; =_ZN11CLogicThink14SetNextRuleIdxEP12st_save_userh
	bx r12
_020728E0: .word gTeamTacticsTable
_020728E4: .word _ZN11CLogicThink14SetNextRuleIdxEP12st_save_userh
	arm_func_end _ZN11CLogicThink14setNextRuleIdxEi

	arm_func_start _Z22GetMiniBattleMatchFlagv
_Z22GetMiniBattleMatchFlagv: ; 0x020728E8
	ldr r0, _020728F4 ; =0x020A0640
	ldrb r0, [r0, #0x504]
	bx lr
_020728F4: .word gGameData
	arm_func_end _Z22GetMiniBattleMatchFlagv

	arm_func_start FUN_020728f8
FUN_020728f8: ; 0x020728F8
	ldrb r0, [r0, #0x2fc]
	bx lr
	arm_func_end FUN_020728f8

	arm_func_start _ZN11CLogicThink19getFirstKickoffTeamEv
_ZN11CLogicThink19getFirstKickoffTeamEv: ; 0x02072900
	ldrb r0, [r0, #0x2f0]
	and r0, r0, #1
	bx lr
	arm_func_end _ZN11CLogicThink19getFirstKickoffTeamEv

	arm_func_start _ZN11CLogicThink22hasRecruitableGameUnitEi
_ZN11CLogicThink22hasRecruitableGameUnitEi: ; 0x0207290C
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x2bc
	add r2, sp, #0
	mov r5, r0
	mov r9, #0
	bl _ZN11CLogicThink14readGameRecordEiP11SGameRecord
	cmp r0, #0
	addeq sp, sp, #0x2bc
	moveq r0, r9
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
	ldrb r1, [sp, #0xa]
	add r2, sp, #0x19c
	mov r0, r5
	bl ReadGameRuleRecord
	cmp r0, #0
	addeq sp, sp, #0x2bc
	moveq r0, r9
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
	ldrh r1, [sp]
	add r4, sp, #0x30
	mov r0, r5
	mov r2, r4
	bl _ZN11CLogicThink12loadTeamDataEtP9STeamData
	cmp r0, #0
	addeq sp, sp, #0x2bc
	moveq r0, r9
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, pc}
	mov r6, r9
	ldr r8, _020729D4 ; =0x0209A11C
	ldr r7, _020729D8 ; =0x00000FFF
	mov r5, r6
_02072988:
	add r0, r4, r5, lsl #3
	ldrh r0, [r0, #0x4c]
	and r0, r0, r7
	mov r0, r0, lsl #0x10
	movs r1, r0, lsr #0x10
	beq _020729B4
	ldr r0, [r8]
	mov r2, r9
	bl _ZN8CUnitMan7hasUnitEti
	cmp r0, #0
	addeq r6, r6, #1
_020729B4:
	add r5, r5, #1
	cmp r5, #0x20
	blt _02072988
	mov r0, #1
	cmp r6, #0
	moveq r0, #0
	add sp, sp, #0x2bc
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_020729D4: .word gActiveUnitMan
_020729D8: .word 0x00000FFF
	arm_func_end _ZN11CLogicThink22hasRecruitableGameUnitEi

	arm_func_start _ZN11CLogicThink16setNextItemLevelEi
_ZN11CLogicThink16setNextItemLevelEi: ; 0x020729DC
	stmfd sp!, {r3, lr}
	mov r1, r1, lsl #0x10
	ldr r0, _020729F8 ; =0x020A0B00
	mov r1, r1, lsr #0x10
	bl _ZN11CLogicThink12SetItemLevelEP12st_save_usert
	mov r0, #0
	ldmfd sp!, {r3, pc}
_020729F8: .word gTeamTacticsTable
	arm_func_end _ZN11CLogicThink16setNextItemLevelEi

	arm_func_start FUN_020729fc
FUN_020729fc: ; 0x020729FC
	ldr r0, _02072A08 ; =0x020A0A40
	ldrh r0, [r0, #0xf2]
	bx lr
_02072A08: .word unk_020A0A40
	arm_func_end FUN_020729fc

	arm_func_start FUN_02072a0c
FUN_02072a0c: ; 0x02072A0C
	add r0, r0, #0x200
	ldrh r0, [r0, #0xcc]
	tst r0, #1
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end FUN_02072a0c

	arm_func_start FUN_02072a24
FUN_02072a24: ; 0x02072A24
	add r0, r0, #0x200
	ldrh r0, [r0, #0xcc]
	cmp r1, #0xe
	addls pc, pc, r1, lsl #2
	b _02072ABC
_02072A38: ; jump table
	b _02072A74 ; case 0
	b _02072A74 ; case 1
	b _02072A74 ; case 2
	b _02072A84 ; case 3
	b _02072A84 ; case 4
	b _02072A84 ; case 5
	b _02072A94 ; case 6
	b _02072A94 ; case 7
	b _02072A94 ; case 8
	b _02072AA4 ; case 9
	b _02072AA4 ; case 10
	b _02072AA4 ; case 11
	b _02072AB4 ; case 12
	b _02072AB4 ; case 13
	b _02072AB4 ; case 14
_02072A74:
	tst r0, #2
	moveq r0, #1
	movne r0, #0
	bx lr
_02072A84:
	tst r0, #4
	moveq r0, #1
	movne r0, #0
	bx lr
_02072A94:
	tst r0, #8
	moveq r0, #1
	movne r0, #0
	bx lr
_02072AA4:
	tst r0, #0x10
	moveq r0, #1
	movne r0, #0
	bx lr
_02072AB4:
	mov r0, #0
	bx lr
_02072ABC:
	mov r0, #1
	bx lr
	arm_func_end FUN_02072a24

	arm_func_start FUN_02072ac4
FUN_02072ac4: ; 0x02072AC4
	add r0, r0, #0x200
	ldrh r0, [r0, #0xcc]
	tst r0, #0x20
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end FUN_02072ac4

	arm_func_start FUN_02072adc
FUN_02072adc: ; 0x02072ADC
	add r0, r0, #0x200
	ldrh r0, [r0, #0xcc]
	tst r0, #0x40
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end FUN_02072adc

	arm_func_start FUN_02072af4
FUN_02072af4: ; 0x02072AF4
	add r0, r0, #0x200
	ldrh r0, [r0, #0xcc]
	tst r0, #0x80
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end FUN_02072af4

	arm_func_start FUN_02072b0c
FUN_02072b0c: ; 0x02072B0C
	add r0, r0, #0x200
	ldrh r0, [r0, #0xda]
	tst r0, #1
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end FUN_02072b0c

	arm_func_start UsesRandomMatchWeights
UsesRandomMatchWeights: ; 0x02072B24
	add r0, r0, #0x200
	ldrh r0, [r0, #0xda]
	tst r0, #2
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end UsesRandomMatchWeights

	arm_func_start _ZN11CLogicThink18isLossRetryEnabledEv
_ZN11CLogicThink18isLossRetryEnabledEv: ; 0x02072B3C
	add r0, r0, #0x200
	ldrh r0, [r0, #0xda]
	tst r0, #0x10
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN11CLogicThink18isLossRetryEnabledEv

	arm_func_start FUN_02072b54
FUN_02072b54: ; 0x02072B54
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	movs r9, r1
	mov r10, r0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r1, r9, #0x2ec
	add r0, r10, #0x24
	add r1, r1, #0x3800
	mov r2, #0x4c
	bl MI_CpuCopy8
	add r0, r10, #0xc
	add r1, r9, #0x338
	mov r5, #0x20
	mov r2, r5
	add r0, r0, #0x400
	add r1, r1, #0x3800
	bl MI_CpuCopy8
	add r0, r10, #0x4c
	add r1, r9, #0x358
	mov r2, r5
	add r0, r0, #0x400
	add r1, r1, #0x3800
	bl MI_CpuCopy8
	add r0, r10, #0xcc
	add r1, r9, #0x378
	mov r4, #0x10
	add r0, r0, #0x400
	add r1, r1, #0x3800
	mov r2, r4
	bl MI_CpuCopy8
	add r0, r10, #0x6c
	add r1, r9, #0x388
	add r0, r0, #0x400
	add r1, r1, #0x3800
	mov r2, r5
	bl MI_CpuCopy8
	add r0, r10, #0x8c
	add r1, r9, #0x3a8
	add r0, r0, #0x400
	add r1, r1, #0x3800
	mov r2, r5
	bl MI_CpuCopy8
	add r0, r10, #0xac
	add r1, r9, #0x3c8
	mov r2, r5
	add r0, r0, #0x400
	add r1, r1, #0x3800
	bl MI_CpuCopy8
	add r0, r9, #0xbc
	mov r8, #0
	rsb r2, r4, #0x2a40
	add r0, r0, #0x1000
	mov r1, r8
	bl MI_CpuFill8
	ldr r1, _02072D1C ; =0x0209A11C
	ldr r0, _02072D20 ; =gUnitMan
	ldr r11, [r1]
	bl _Z20SetActiveUnitManagerP8CUnitMan
	mov r0, r10
	bl _ZN11CLogicThink22verifyAllSaveChecksumsEv
	add r0, r9, #0xbc
	mov r7, r8
	add r5, r0, #0x1000
	mov r4, #0x6c
	b _02072CC4
_02072C58:
	mov r0, r7
	bl _Z7GetUniti
	movs r6, r0
	beq _02072CC0
	bl _ZN4Unit10getTeamIdxEv
	cmp r0, #0
	bne _02072CC0
	mov r0, r6
	bl _ZN4Unit11getSaveDataEv
	ldrh r0, [r0, #4]
	cmp r0, #0
	beq _02072CC0
	mov r0, r6
	bl _ZN4Unit11getSaveDataEv
	ldrh r0, [r0, #4]
	cmp r0, #0x8000
	beq _02072CC0
	cmp r8, #0x64
	movge r0, #0
	ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r6
	bl _ZN4Unit11getSaveDataEv
	mov r1, r0
	mla r0, r8, r4, r5
	bl _Z12UnitSaveCopyP12st_unit_savePKS_
	add r8, r8, #1
_02072CC0:
	add r7, r7, #1
_02072CC4:
	cmp r7, #0x64
	blt _02072C58
	add r0, r9, #0xa8
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x14
	bl MI_CpuFill8
	add r0, r9, #0xa8
	ldr r1, _02072D24 ; =0x020A1640
	add r2, r0, #0x1000
	ldrb r3, [r1, #0x179]
	ldrb r1, [r2, #0x11]
	mov r0, r10
	orr r1, r1, r3
	strb r1, [r2, #0x11]
	bl _ZN11CLogicThink22updateAllSaveChecksumsEv
	mov r0, r11
	bl _Z20SetActiveUnitManagerP8CUnitMan
	mov r0, r10
	bl _ZN11CLogicThink16finishSaveChecksEv
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02072D1C: .word gActiveUnitMan
_02072D20: .word gUnitMan
_02072D24: .word gRouteTeamState
	arm_func_end FUN_02072b54

	arm_func_start FUN_02072d28
FUN_02072d28: ; 0x02072D28
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	movs r4, r1
	mov r5, r0
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	add r1, r4, #0x394
	add r0, r5, #0x24
	add r1, r1, #0x400
	mov r2, #0x4c
	bl MI_CpuCopy8
	add r0, r5, #0x4c
	add r0, r0, #0x400
	add r1, r4, #0x7e0
	mov r2, #0x20
	bl MI_CpuCopy8
	mov r9, #0
	mov r8, r9
	add r6, r4, #0xd4
	mov r7, r9
	mov r5, #0x6c
_02072D78:
	mov r1, r8
	add r0, r4, #0x7e0
	bl _ZN11STeamRoster9getUnitNoEi
	mov r1, r7
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	beq _02072DB8
	mla r10, r9, r5, r6
	bl _ZN4Unit11getSaveDataEv
	mov r1, r0
	mov r0, r10
	bl _Z12UnitSaveCopyP12st_unit_savePKS_
	ldrb r1, [r10, #0x57]
	mov r0, r10
	add r9, r9, #1
	bl _Z22UnitSaveSetPositionIdxP12st_unit_savei
_02072DB8:
	add r8, r8, #1
	cmp r8, #0x10
	blt _02072D78
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
	arm_func_end FUN_02072d28

	arm_func_start FUN_02072dcc
FUN_02072dcc: ; 0x02072DCC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x94
	movs r9, r1
	mov r10, r0
	addeq sp, sp, #0x94
	mov r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, _02073168 ; =0x0209A11C
	ldr r0, [r0]
	bl _ZN8CUnitMan13clearAllUnitsEv
	add r0, r9, #0x2ec
	add r0, r0, #0x3800
	add r1, r10, #0x24
	mov r2, #0x4c
	bl MI_CpuCopy8
	ldrh r0, [r10, #0x6c]
	add r1, r10, #0xc
	mov r4, #0x20
	cmp r0, #0
	ldreqh r0, [r10, #0x46]
	mov r2, r4
	add r1, r1, #0x400
	streqh r0, [r10, #0x6c]
	add r0, r9, #0x338
	add r0, r0, #0x3800
	bl MI_CpuCopy8
	add r0, r9, #0x358
	add r1, r10, #0x4c
	mov r2, r4
	add r0, r0, #0x3800
	add r1, r1, #0x400
	bl MI_CpuCopy8
	add r0, r9, #0x378
	add r1, r10, #0xcc
	add r0, r0, #0x3800
	add r1, r1, #0x400
	mov r2, #0x10
	bl MI_CpuCopy8
	add r0, r9, #0x388
	add r1, r10, #0x6c
	add r0, r0, #0x3800
	add r1, r1, #0x400
	mov r2, r4
	bl MI_CpuCopy8
	add r0, r9, #0x3a8
	add r1, r10, #0x8c
	add r0, r0, #0x3800
	add r1, r1, #0x400
	mov r2, r4
	bl MI_CpuCopy8
	add r0, r9, #0x3c8
	add r1, r10, #0xac
	add r0, r0, #0x3800
	add r1, r1, #0x400
	mov r2, r4
	bl MI_CpuCopy8
	mov r6, #0
	mov r0, r10
	mov r1, r6
	bl _ZN11CLogicThink17updateUnitSaveCrcEP12st_unit_save
	add r8, sp, #0x4c
	mov r0, r8
	mov r7, r6
	bl FS_InitFile
	ldr r1, _0207316C ; =0x020916A0
	mov r0, r8
	bl FS_OpenFile
	cmp r0, #0
	beq _02072F64
	ldr r0, _02073170 ; =gAllocator
	add r1, r4, #0x2880
	bl _ZN10CAllocator8allocateEm
	movs r7, r0
	beq _02072F50
	mov r11, #0x68
	mov r4, #0x6c
	mvn r5, #0
	b _02072F48
_02072F04:
	mla r0, r6, r4, r9
	add r0, r0, #0x1000
	ldrh r1, [r0, #0xc0]
	mov r0, r10
	bl _ZN11CLogicThink21getSpecialMatchRuleIdEv
	cmp r0, r5
	beq _02072F44
	mov r1, #0x68 ; =sizeof(Unitbase_FileEntry)
	mul r1, r0, r1
	mov r0, r8
	mov r2, #0
	bl FS_SeekFile
	mla r1, r6, r11, r7
	mov r0, r8
	mov r2, #0x68 ; =sizeof(Unitbase_FileEntry)
	bl FS_ReadFile
_02072F44:
	add r6, r6, #1
_02072F48:
	cmp r6, #0x64
	blt _02072F04
_02072F50:
	add r4, sp, #0x4c
_02072F54:
	mov r0, r4
	bl FS_CloseFile
	cmp r0, #0
	beq _02072F54
_02072F64:
	mov r6, #0
	add r0, sp, #0x4c
	mov r8, r6
	mov r4, #0x48
	bl FS_InitFile
	ldr r1, _02073174 ; =0x020916BC
	add r0, sp, #0x4c
	bl FS_OpenFile
	cmp r0, #0
	beq _0207303C
	ldr r0, _02073170 ; =gAllocator
	ldr r1, _02073178 ; =0x00001C20
	bl _ZN10CAllocator8allocateEm
	movs r8, r0
	beq _02073028
	mvn r11, #0
	b _02073020
_02072FA8:
	mov r0, #0x6c
	mla r0, r6, r0, r9
	add r0, r0, #0x1000
	ldrh r1, [r0, #0xc0]
	mov r0, r10
	bl _ZN11CLogicThink21getSpecialMatchRuleIdEv
	mov r5, r0
	cmp r5, r11
	beq _0207301C
	mul r1, r5, r4
	add r0, sp, #0x4c
	mov r2, #0
	bl FS_SeekFile
	add r0, sp, #0x4c
	add r1, sp, #4
	mov r2, r4
	bl FS_ReadFile
	ldr r0, _0207317C ; =gLogicThink
	add r1, sp, #4
	mov r2, r4
	bl _ZN11CLogicThink23copyLogicRecordToBufferEPvm
	mla r1, r6, r4, r8
	mov r2, r4
	bl MI_CpuCopy8
	mov r0, r5, lsl #0x10
	mov r1, r0, lsr #0x10
	mla r2, r6, r4, r8
	ldr r0, _0207317C ; =gLogicThink
	bl _ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData
_0207301C:
	add r6, r6, #1
_02073020:
	cmp r6, #0x64
	blt _02072FA8
_02073028:
	add r4, sp, #0x4c
_0207302C:
	mov r0, r4
	bl FS_CloseFile
	cmp r0, #0
	beq _0207302C
_0207303C:
	ldr r0, _0207317C ; =gLogicThink
	mov r4, #0
	bl _ZN11CLogicThink18initMatchResourcesEv
	add r0, r9, #0xbc
	mov r6, r4
	add r5, r0, #0x1000
	mov r11, #0x68
	b _02073084
_0207305C:
	mov r0, #0x48
	mla r2, r6, r0, r8
	mov r0, #0x6c
	mla r1, r6, r0, r5
	str r2, [sp]
	mla r3, r6, r11, r7
	mov r0, r10
	mov r2, r6
	bl AddMatchUnitFromSave
	add r6, r6, #1
_02073084:
	cmp r6, #0x64
	blt _0207305C
	ldr r0, _0207317C ; =gLogicThink
	bl _ZN11CLogicThink21releaseMatchResourcesEv
	cmp r8, #0
	beq _020730A8
	ldr r0, _02073170 ; =gAllocator
	mov r1, r8
	bl _ZN10CAllocator10deallocateEPv
_020730A8:
	cmp r7, #0
	beq _020730BC
	ldr r0, _02073170 ; =gAllocator
	mov r1, r7
	bl _ZN10CAllocator10deallocateEPv
_020730BC:
	ldr r1, _02073180 ; =0x020A1640
	add r0, r9, #0x1000
	ldrb r3, [r0, #0xb9]
	ldrb r2, [r1, #0x179]
	mov r0, r10
	orr r2, r2, r3
	strb r2, [r1, #0x179]
	bl _ZN11CLogicThink22updateAllSaveChecksumsEv
	mov r0, r10
	bl _ZN11CLogicThink16finishSaveChecksEv
	mov r6, #0
	mov r0, r10
	mov r1, r6
	bl _ZN11CLogicThink22setUnitSaveCrcDisabledEh
	b _02073124
_020730F8:
	mov r0, r6
	bl _Z7GetUniti
	movs r5, r0
	beq _02073120
	mov r1, r4
	bl _ZN4Unit12getUniformNoEi
	mov r1, r0
	mov r0, r5
	mov r2, r4
	bl _ZN4Unit12setUniformNoEhi
_02073120:
	add r6, r6, #1
_02073124:
	cmp r6, #0x64
	blt _020730F8
	mov r0, r10
	mov r1, r4
	bl _ZN11CLogicThink11getTeamInfoEi
	ldrh r2, [r0, #0x2e]
	mov r0, r10
	mov r1, r4
	bl _ZN11CLogicThink18setTeamCaptainByNoEit
	mov r0, r10
	bl _ZN11CLogicThink17rebuildPartyUnitsEv
	mov r0, r10
	mov r1, r4
	bl _ZN11CLogicThink17compactTeamRosterEi
	mov r0, #1
	add sp, sp, #0x94
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02073168: .word gActiveUnitMan
_0207316C: .word unk_020916A0
_02073170: .word gAllocator
_02073174: .word unk_020916BC
_02073178: .word 0x00001C20
_0207317C: .word gLogicThink
_02073180: .word gRouteTeamState
	arm_func_end FUN_02072dcc

	arm_func_start _ZN11CLogicThink18getMatchRuleConfigEv
_ZN11CLogicThink18getMatchRuleConfigEv: ; 0x02073184
	add r0, r0, #0x2bc
	bx lr
	arm_func_end _ZN11CLogicThink18getMatchRuleConfigEv

	arm_func_start _ZN11CLogicThink20getCurrentBattleInfoEv
_ZN11CLogicThink20getCurrentBattleInfoEv: ; 0x0207318C
	add r0, r0, #0x2ec
	bx lr
	arm_func_end _ZN11CLogicThink20getCurrentBattleInfoEv

	arm_func_start CheckTeamKeeperRule
CheckTeamKeeperRule: ; 0x02073194
	ldr r12, _020731A0 ; =_ZN14BattleRuleInfo20isTeamKeeperRequiredEi
	add r0, r0, #0x2ec
	bx r12
_020731A0: .word _ZN14BattleRuleInfo20isTeamKeeperRequiredEi
	arm_func_end CheckTeamKeeperRule

	arm_func_start _ZN11CLogicThink12isMiniBattleEv
_ZN11CLogicThink12isMiniBattleEv: ; 0x020731A4
	ldr r12, _020731B0 ; =_ZN14BattleRuleInfo12isMiniBattleEv
	add r0, r0, #0x2ec
	bx r12
_020731B0: .word _ZN14BattleRuleInfo12isMiniBattleEv
	arm_func_end _ZN11CLogicThink12isMiniBattleEv

	arm_func_start _ZN11CLogicThink20isWirelessBattleHostEv
_ZN11CLogicThink20isWirelessBattleHostEv: ; 0x020731B4
	ldr r0, _020731CC ; =0x0209A454
	ldrb r0, [r0, #0x30]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	bx lr
_020731CC: .word gSceneParams
	arm_func_end _ZN11CLogicThink20isWirelessBattleHostEv

	arm_func_start _ZN11CLogicThink22isWirelessBattleClientEv
_ZN11CLogicThink22isWirelessBattleClientEv: ; 0x020731D0
	ldr r0, _020731E8 ; =0x0209A454
	ldrb r0, [r0, #0x31]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	bx lr
_020731E8: .word gSceneParams
	arm_func_end _ZN11CLogicThink22isWirelessBattleClientEv

	arm_func_start FUN_020731ec
FUN_020731ec: ; 0x020731EC
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r7, r2
	mov r8, r1
	cmp r7, #2
	mov r6, #0xb
	beq _02073218
	cmp r7, #0
	bne _0207321C
	bl _ZN11CLogicThink20isWirelessBattleHostEv
	cmp r0, #0
	beq _0207321C
_02073218:
	mov r6, #4
_0207321C:
	cmp r6, #1
	mov r5, #1
	blt _02073258
	mov r4, r5
_0207322C:
	mov r0, r8
	mov r1, r5
	mov r2, r4
	mov r3, r7
	bl FUN_ov16_020efb6c
	cmp r0, #0
	moveq r0, r5
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	add r5, r5, #1
	cmp r5, r6
	ble _0207322C
_02073258:
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_020731ec

	arm_func_start FUN_02073260
FUN_02073260: ; 0x02073260
	stmfd sp!, {r3, lr}
	sub lr, r2, #1
	mov r12, #0xb
	mla r12, r1, r12, lr
	cmp r3, #0
	beq _0207329C
	cmp r2, #0xc
	blt _0207329C
	cmp r2, #0x10
	bgt _0207329C
	bl _ZN11CLogicThink12isMiniBattleEv
	cmp r0, #0
	moveq r0, #1
	movne r0, #0
	ldmfd sp!, {r3, pc}
_0207329C:
	cmp r2, #0
	cmpne r2, #0xc
	movge r0, #0
	ldmgefd sp!, {r3, pc}
	cmp r12, #0x16
	movhs r0, #0
	ldmhsfd sp!, {r3, pc}
	add r0, r0, r12
	ldrb r0, [r0, #0x84a]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	ldmfd sp!, {r3, pc}
	arm_func_end FUN_02073260

	arm_func_start FUN_020732d0
FUN_020732d0: ; 0x020732D0
	strb r1, [r0, #0x88a]
	bx lr
	arm_func_end FUN_020732d0

	arm_func_start FUN_020732d8
FUN_020732d8: ; 0x020732D8
	ldrb r0, [r0, #0x88a]
	bx lr
	arm_func_end FUN_020732d8

	arm_func_start FUN_020732e0
FUN_020732e0: ; 0x020732E0
	stmfd sp!, {r3, lr}
	sub sp, sp, #0x10
	mov r2, r0
	ldr r0, [r2, #0x82c]
	cmp r0, #0
	addne sp, sp, #0x10
	movne r0, #1
	ldmnefd sp!, {r3, pc}
	ldr r3, _02073350 ; =gAllocator
	ldr r1, _02073354 ; =0x020916D8
	ldr r0, [r3]
	cmp r0, #0
	moveq r0, #0
	beq _0207333C
	mov r12, #0
	str r12, [sp]
	str r12, [sp, #4]
	add r2, r2, #0x2c
	str r12, [sp, #8]
	mov r12, #1
	add r2, r2, #0x800
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_0207333C:
	cmp r0, #0x600
	movne r0, #0
	moveq r0, #1
	add sp, sp, #0x10
	ldmfd sp!, {r3, pc}
_02073350: .word gAllocator
_02073354: .word unk_020916D8
	arm_func_end FUN_020732e0

	arm_func_start FUN_02073358
FUN_02073358: ; 0x02073358
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldr r1, [r4, #0x82c]
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	ldr r0, _02073380 ; =gAllocator
	bl _ZN10CAllocator10deallocateEPv
	mov r0, #0
	str r0, [r4, #0x82c]
	ldmfd sp!, {r4, pc}
_02073380: .word gAllocator
	arm_func_end FUN_02073358

	arm_func_start FUN_02073384
FUN_02073384: ; 0x02073384
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	ldr r2, [r10, #0x82c]
	mov r1, #0
	str r1, [sp]
	cmp r2, #0
	bne _020733B4
	bl FUN_020732e0
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, #1
	str r0, [sp]
_020733B4:
	bl _Z14GetUserTeamIdxv
	mov r1, r0
	mov r0, r10
	bl _ZN11CLogicThink19getTeamAverageLevelEi
	mov r6, r0
	cmp r6, #0x63
	movgt r6, #0x63
	mov r9, #0
_020733D4:
	ldr r0, [r10, #0x82c]
	add r5, r0, r9, lsl #5
	b _020733F8
_020733E0:
	ldrb r0, [r5]
	cmp r6, r0
	movge r7, r0
	bge _02073400
	add r9, r9, #1
	add r5, r5, #0x20
_020733F8:
	cmp r9, #0x30
	blt _020733E0
_02073400:
	mov r4, r9
	b _0207341C
_02073408:
	ldrb r0, [r5]
	cmp r7, r0
	bne _02073424
	add r4, r4, #1
	add r5, r5, #0x20
_0207341C:
	cmp r4, #0x30
	blt _02073408
_02073424:
	ldr r0, [r10, #0x82c]
	mov r8, #0
	add r5, r0, r9, lsl #5
	sub r11, r8, #1
	b _02073474
_02073438:
	ldrb r1, [r5, #1]
	cmp r1, #0
	moveq r11, r9
	beq _0207347C
	mov r0, r10
	mov r2, #0
	bl FUN_0204f888
	cmp r8, r0
	bgt _0207346C
	ldr r1, [r5, #4]
	cmp r0, r1
	movge r8, r0
	movge r11, r9
_0207346C:
	add r9, r9, #1
	add r5, r5, #0x20
_02073474:
	cmp r9, r4
	blt _02073438
_0207347C:
	mvn r1, #0
	cmp r11, r1
	moveq r9, r4
	beq _020733D4
	cmp r11, #0x30
	bge _020734A4
	mov r1, r11, lsl #0x18
	ldr r0, _020734C4 ; =0x020A0B00
	mov r1, r1, asr #0x18
	b _020734A8
_020734A4:
	ldr r0, _020734C4 ; =0x020A0B00
_020734A8:
	bl _ZN11CLogicThink14SetRpgTitleIdxEP12st_save_usera
	ldr r0, [sp]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, r10
	bl FUN_02073358
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020734C4: .word gTeamTacticsTable
	arm_func_end FUN_02073384

	arm_func_start FUN_020734c8
FUN_020734c8: ; 0x020734C8
	stmfd sp!, {r0, r1, r2, r3}
	stmfd sp!, {r3, lr}
	sub sp, sp, #0x10
	ldr r2, [sp, #0x20]
	mov r12, #0
	cmp r2, #0
	addeq sp, sp, #0x10
	moveq r0, r12
	ldmeqfd sp!, {r3, lr}
	addeq sp, sp, #0x10
	bxeq lr
	cmp r1, #0x30
	addhs sp, sp, #0x10
	movhs r0, #0
	ldmhsfd sp!, {r3, lr}
	addhs sp, sp, #0x10
	bxhs lr
	ldr r0, [r0, #0x82c]
	cmp r0, #0
	beq _0207353C
	add r0, r0, r1, lsl #5
	mov r1, r2
	mov r2, #0x20
	bl MI_CpuCopy8
	add sp, sp, #0x10
	mov r0, #1
	ldmfd sp!, {r3, lr}
	add sp, sp, #0x10
	bx lr
_0207353C:
	ldr r3, _02073598 ; =gAllocator
	ldr lr, _0207359C ; =0x020916F4
	ldr r0, [r3]
	cmp r0, #0
	moveq r0, r12
	beq _0207357C
	mov r1, r1, lsl #5
	str r1, [sp]
	mov r1, #0x20
	str r1, [sp, #4]
	str r12, [sp, #8]
	mov r12, #1
	add r2, sp, #0x20
	mov r1, lr
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_0207357C:
	cmp r0, #0
	moveq r0, #0
	movne r0, #1
	add sp, sp, #0x10
	ldmfd sp!, {r3, lr}
	add sp, sp, #0x10
	bx lr
_02073598: .word gAllocator
_0207359C: .word unk_020916F4
	arm_func_end FUN_020734c8

	arm_func_start FUN_020735a0
FUN_020735a0: ; 0x020735A0
	stmfd sp!, {r0, r1, r2, r3}
	stmfd sp!, {r3, r4, r5, lr}
	sub sp, sp, #0x30
	ldr r2, [sp, #0x48]
	mov r5, r3
	cmp r2, #0
	beq _020735C4
	cmp r5, #0x13
	bge _020735D8
_020735C4:
	add sp, sp, #0x30
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, lr}
	add sp, sp, #0x10
	bx lr
_020735D8:
	cmp r1, #0x30
	mov r4, #0
	addhs sp, sp, #0x30
	strb r4, [r2]
	movhs r0, #0
	ldmhsfd sp!, {r3, r4, r5, lr}
	addhs sp, sp, #0x10
	bxhs lr
	add r2, sp, #0x10
	bl FUN_020734c8
	cmp r0, #0
	addeq sp, sp, #0x30
	moveq r0, r4
	ldmeqfd sp!, {r3, r4, r5, lr}
	addeq sp, sp, #0x10
	bxeq lr
	ldr r3, _0207366C ; =gAllocator
	ldrh r2, [sp, #0x2e]
	ldr r0, [r3]
	ldr r1, _02073670 ; =0x02091710
	cmp r0, #0
	mov r2, r2, lsl #5
	beq _02073650
	stmia sp, {r2, r5}
	add r2, sp, #0x48
	str r4, [sp, #8]
	mov r12, #1
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
	mov r4, r0
_02073650:
	mov r0, #0
	cmp r4, #0
	movne r0, #1
	add sp, sp, #0x30
	ldmfd sp!, {r3, r4, r5, lr}
	add sp, sp, #0x10
	bx lr
_0207366C: .word gAllocator
_02073670: .word unk_02091710
	arm_func_end FUN_020735a0

	arm_func_start FUN_02073674
FUN_02073674: ; 0x02073674
	stmfd sp!, {r3, lr}
	sub sp, sp, #0x10
	mov lr, r0
	ldr r0, [lr, #0x830]
	cmp r0, #0
	addne sp, sp, #0x10
	movne r0, #1
	ldmnefd sp!, {r3, pc}
	ldr r3, _020736E0 ; =gAllocator
	ldr r1, _020736E4 ; =0x0209172C
	ldr r0, [r3]
	cmp r0, #0
	moveq r0, #0
	beq _020736CC
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	str r2, [sp, #8]
	mov r12, #1
	add r2, lr, #0x830
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_020736CC:
	cmp r0, #0
	moveq r0, #0
	movne r0, #1
	add sp, sp, #0x10
	ldmfd sp!, {r3, pc}
_020736E0: .word gAllocator
_020736E4: .word unk_0209172C
	arm_func_end FUN_02073674

	arm_func_start FUN_020736e8
FUN_020736e8: ; 0x020736E8
	stmfd sp!, {r4, lr}
	mov r4, r0
	ldr r1, [r4, #0x830]
	cmp r1, #0
	moveq r0, #1
	ldmeqfd sp!, {r4, pc}
	ldr r0, _02073718 ; =gAllocator
	bl _ZN10CAllocator10deallocateEPv
	mov r0, #0
	str r0, [r4, #0x830]
	mov r0, #1
	ldmfd sp!, {r4, pc}
_02073718: .word gAllocator
	arm_func_end FUN_020736e8

	arm_func_start FUN_0207371c
FUN_0207371c: ; 0x0207371C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	ldr r2, [r10, #0x7ec]
	mov r7, #0
	mov r9, r1
	mov r11, r7
	cmp r2, #0
	ldr r5, _020737D4 ; =0x020A0DB0
	bne _02073754
	bl _ZN11CLogicThink19loadScoutSearchDataEv
	cmp r0, #0
	moveq r0, r7
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r11, #1
_02073754:
	ldr r6, [r10, #0x7ec]
	mov r8, #0
	add r4, r10, #0x800
	b _020737B0
_02073764:
	cmp r9, #0
	bne _0207377C
	ldrb r0, [r6, #0x2a]
	cmp r0, #1
	bne _020737A8
	b _02073794
_0207377C:
	cmp r9, #1
	bne _02073794
	ldrb r0, [r6, #0x2a]
	cmp r0, #0
	cmpne r0, #1
	beq _020737A8
_02073794:
	mov r0, r5
	mov r1, r8
	bl _Z22CheckMatchSpecialRuleBPvi
	cmp r0, #0
	addne r7, r7, #1
_020737A8:
	add r8, r8, #1
	add r6, r6, #0x2c
_020737B0:
	ldrh r0, [r4, #0x6a]
	cmp r8, r0
	blt _02073764
	cmp r11, #0
	beq _020737CC
	mov r0, r10
	bl _ZN11CLogicThink19freeScoutSearchDataEv
_020737CC:
	mov r0, r7
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020737D4: .word gSpecialRuleCtxB
	arm_func_end FUN_0207371c

	arm_func_start _ZN11CLogicThink18setScoutBattleUnitEt
_ZN11CLogicThink18setScoutBattleUnitEt: ; 0x020737D8
	ldr r2, _020737EC ; =0x00000FFF
	add r0, r0, #0x800
	and r1, r1, r2
	strh r1, [r0, #0x76]
	bx lr
_020737EC: .word 0x00000FFF
	arm_func_end _ZN11CLogicThink18setScoutBattleUnitEt
