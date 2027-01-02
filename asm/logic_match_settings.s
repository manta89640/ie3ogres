
	.include "/macros/function.inc"
	.include "/include/arm9_0206f0b8.inc"

	.public _ZN11CLogicThink9calcCRC32EPvi
	.text
	arm_func_start FUN_020739e4
FUN_020739e4: ; 0x020739E4
	add r0, r0, r1, lsl #1
	add r0, r0, #0x800
	strh r2, [r0, #0x78]
	bx lr
	arm_func_end FUN_020739e4

	arm_func_start FUN_020739f4
FUN_020739f4: ; 0x020739F4
	add r0, r0, r1, lsl #1
	add r0, r0, #0x800
	ldrh r0, [r0, #0x78]
	bx lr
	arm_func_end FUN_020739f4

	arm_func_start FUN_02073a04
FUN_02073a04: ; 0x02073A04
	add r0, r0, #0x800
	strh r1, [r0, #0x7c]
	bx lr
	arm_func_end FUN_02073a04

	arm_func_start FUN_02073a10
FUN_02073a10: ; 0x02073A10
	add r0, r0, #0x800
	ldrh r0, [r0, #0x7c]
	bx lr
	arm_func_end FUN_02073a10

	arm_func_start FUN_02073a1c
FUN_02073a1c: ; 0x02073A1C
	stmfd sp!, {r4, lr}
	movs r4, r1
	beq _02073A38
	mov r0, r4
	bl STD_GetStringLength
	cmp r0, #2
	bge _02073A40
_02073A38:
	mvn r0, #0
	ldmfd sp!, {r4, pc}
_02073A40:
	ldrb r1, [r4]
	ldrb r0, [r4, #1]
	add r0, r0, r1, lsl #8
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	mvneq r0, #0
	ldmeqfd sp!, {r4, pc}
	ldr r1, _02073CD0 ; =0x0000829F
	cmp r0, r1
	blo _02073A74
	add r1, r1, #0xa
	cmp r0, r1
	blo _02073A98
_02073A74:
	ldr r1, _02073CD4 ; =0x00008340
	cmp r0, r1
	blo _02073A8C
	add r1, r1, #0xa
	cmp r0, r1
	blo _02073A98
_02073A8C:
	ldr r2, _02073CD8 ; =0x00008394
	cmp r0, r2
	bne _02073AA0
_02073A98:
	mov r0, #0
	ldmfd sp!, {r4, pc}
_02073AA0:
	sub r1, r2, #0xeb
	cmp r0, r1
	blo _02073AB8
	sub r1, r2, #0xe1
	cmp r0, r1
	blo _02073AE8
_02073AB8:
	ldr r1, _02073CDC ; =0x0000834A
	cmp r0, r1
	blo _02073AD0
	add r1, r1, #0xa
	cmp r0, r1
	blo _02073AE8
_02073AD0:
	add r1, r0, #0x6b
	add r1, r1, #0x7c00
	mov r1, r1, lsl #0x10
	mov r1, r1, lsr #0x10
	cmp r1, #1
	bhi _02073AF0
_02073AE8:
	mov r0, #1
	ldmfd sp!, {r4, pc}
_02073AF0:
	ldr r1, _02073CE0 ; =0x000082B3
	cmp r0, r1
	blo _02073B08
	add r1, r1, #0xa
	cmp r0, r1
	blo _02073B20
_02073B08:
	ldr r1, _02073CE4 ; =0x00008354
	cmp r0, r1
	blo _02073B28
	add r1, r1, #0xa
	cmp r0, r1
	bhs _02073B28
_02073B20:
	mov r0, #2
	ldmfd sp!, {r4, pc}
_02073B28:
	ldr r1, _02073CE8 ; =0x000082BD
	cmp r0, r1
	blo _02073B40
	add r1, r1, #0xb
	cmp r0, r1
	blo _02073B58
_02073B40:
	ldr r1, _02073CEC ; =0x0000835E
	cmp r0, r1
	blo _02073B60
	add r1, r1, #0xb
	cmp r0, r1
	bhs _02073B60
_02073B58:
	mov r0, #3
	ldmfd sp!, {r4, pc}
_02073B60:
	ldr r1, _02073CF0 ; =0x000082C8
	cmp r0, r1
	blo _02073B78
	add r1, r1, #5
	cmp r0, r1
	blo _02073B90
_02073B78:
	ldr r1, _02073CF4 ; =0x00008369
	cmp r0, r1
	blo _02073B98
	add r1, r1, #5
	cmp r0, r1
	bhs _02073B98
_02073B90:
	mov r0, #4
	ldmfd sp!, {r4, pc}
_02073B98:
	ldr r1, _02073CF8 ; =0x000082CD
	cmp r0, r1
	blo _02073BB0
	add r1, r1, #0xf
	cmp r0, r1
	blo _02073BC8
_02073BB0:
	ldr r1, _02073CFC ; =0x0000836E
	cmp r0, r1
	blo _02073BD0
	add r1, r1, #0xf
	cmp r0, r1
	bhs _02073BD0
_02073BC8:
	mov r0, #5
	ldmfd sp!, {r4, pc}
_02073BD0:
	ldr r1, _02073D00 ; =0x000082DC
	cmp r0, r1
	blo _02073BE8
	add r1, r1, #5
	cmp r0, r1
	blo _02073C18
_02073BE8:
	ldr r1, _02073D04 ; =0x0000837D
	cmp r0, r1
	blo _02073C00
	add r1, r1, #2
	cmp r0, r1
	blo _02073C18
_02073C00:
	ldr r1, _02073D08 ; =0x00008380
	cmp r0, r1
	blo _02073C20
	add r1, r1, #3
	cmp r0, r1
	bhs _02073C20
_02073C18:
	mov r0, #6
	ldmfd sp!, {r4, pc}
_02073C20:
	ldr r1, _02073D0C ; =0x000082E1
	cmp r0, r1
	blo _02073C38
	add r1, r1, #6
	cmp r0, r1
	blo _02073C50
_02073C38:
	ldr r1, _02073D10 ; =0x00008383
	cmp r0, r1
	blo _02073C58
	add r1, r1, #6
	cmp r0, r1
	bhs _02073C58
_02073C50:
	mov r0, #7
	ldmfd sp!, {r4, pc}
_02073C58:
	ldr r1, _02073D14 ; =0x000082E7
	cmp r0, r1
	blo _02073C70
	add r1, r1, #5
	cmp r0, r1
	blo _02073C88
_02073C70:
	ldr r1, _02073D18 ; =0x00008389
	cmp r0, r1
	blo _02073C90
	add r1, r1, #5
	cmp r0, r1
	bhs _02073C90
_02073C88:
	mov r0, #8
	ldmfd sp!, {r4, pc}
_02073C90:
	ldr r1, _02073D1C ; =0x000082ED
	cmp r0, r1
	blo _02073CA8
	add r1, r1, #5
	cmp r0, r1
	blo _02073CC0
_02073CA8:
	ldr r1, _02073D20 ; =0x0000838E
	cmp r0, r1
	blo _02073CC8
	add r1, r1, #5
	cmp r0, r1
	bhi _02073CC8
_02073CC0:
	mov r0, #9
	ldmfd sp!, {r4, pc}
_02073CC8:
	mvn r0, #0
	ldmfd sp!, {r4, pc}
_02073CD0: .word 0x0000829F
_02073CD4: .word 0x00008340
_02073CD8: .word 0x00008394
_02073CDC: .word 0x0000834A
_02073CE0: .word 0x000082B3
_02073CE4: .word 0x00008354
_02073CE8: .word 0x000082BD
_02073CEC: .word 0x0000835E
_02073CF0: .word 0x000082C8
_02073CF4: .word 0x00008369
_02073CF8: .word 0x000082CD
_02073CFC: .word 0x0000836E
_02073D00: .word 0x000082DC
_02073D04: .word 0x0000837D
_02073D08: .word 0x00008380
_02073D0C: .word 0x000082E1
_02073D10: .word 0x00008383
_02073D14: .word 0x000082E7
_02073D18: .word 0x00008389
_02073D1C: .word 0x000082ED
_02073D20: .word 0x0000838E
	arm_func_end FUN_02073a1c

	arm_func_start _ZN15SUnitThinkState4initEi
_ZN15SUnitThinkState4initEi: ; 0x02073D24
	stmfd sp!, {r4, r5, r6, lr}
	mov r6, r0
	mov r4, #0
	mov r5, r1
	str r4, [r6, #0x10]
	strh r4, [r6, #0x1c]
	strh r4, [r6, #0x1e]
	strh r4, [r6, #0x20]
	strh r4, [r6, #0x22]
	strh r4, [r6, #0x24]
	strh r4, [r6, #0x26]
	strh r4, [r6, #0x28]
	strh r4, [r6, #0x2a]
	strb r4, [r6, #0x2c]
	strb r4, [r6, #0x2d]
	strb r4, [r6, #0x30]
	strh r4, [r6, #0x32]
	strb r4, [r6, #0x88]
	bl _Z18InvalidateFieldPosPv
	add r0, r6, #8
	bl _Z18InvalidateFieldPosPv
	sub r0, r4, #1
	strb r0, [r6, #0x2e]
	strb r5, [r6, #0x2f]
	strb r4, [r6, #0x8a]
	ldmfd sp!, {r4, r5, r6, pc}
	arm_func_end _ZN15SUnitThinkState4initEi

	arm_func_start _ZN14BattleRuleInfo17enableSpecialRuleEv
_ZN14BattleRuleInfo17enableSpecialRuleEv: ; 0x02073D8C
	ldrh r1, [r0, #6]
	orr r1, r1, #0x20
	strh r1, [r0, #6]
	bx lr
	arm_func_end _ZN14BattleRuleInfo17enableSpecialRuleEv

	arm_func_start _ZN14BattleRuleInfo13hasSecondHalfEv
_ZN14BattleRuleInfo13hasSecondHalfEv: ; 0x02073D9C
	ldrh r0, [r0, #6]
	tst r0, #2
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo13hasSecondHalfEv

	arm_func_start _ZN14BattleRuleInfo12hasExtraTimeEv
_ZN14BattleRuleInfo12hasExtraTimeEv: ; 0x02073DB0
	ldrh r0, [r0, #6]
	tst r0, #4
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo12hasExtraTimeEv

	arm_func_start _ZN14BattleRuleInfo22hasExtraTimeSecondHalfEv
_ZN14BattleRuleInfo22hasExtraTimeSecondHalfEv: ; 0x02073DC4
	ldrh r0, [r0, #6]
	tst r0, #8
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo22hasExtraTimeSecondHalfEv

	arm_func_start _ZN14BattleRuleInfo18hasPenaltyShootoutEv
_ZN14BattleRuleInfo18hasPenaltyShootoutEv: ; 0x02073DD8
	ldrh r0, [r0, #6]
	tst r0, #0x10
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo18hasPenaltyShootoutEv

	arm_func_start FUN_02073dec
FUN_02073dec: ; 0x02073DEC
	ldrh r0, [r0, #6]
	tst r0, #0x80
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end FUN_02073dec

	arm_func_start _ZN12SCommandInfo15isNotFlag100BitEv
_ZN12SCommandInfo15isNotFlag100BitEv: ; 0x02073E00
	ldrh r0, [r0, #6]
	tst r0, #0x100
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end _ZN12SCommandInfo15isNotFlag100BitEv

	arm_func_start _ZN14BattleRuleInfo20isTeamKeeperRequiredEi
_ZN14BattleRuleInfo20isTeamKeeperRequiredEi: ; 0x02073E14
	cmp r1, #0
	ldrh r0, [r0, #6]
	bne _02073E30
	tst r0, #0x400
	moveq r0, #1
	movne r0, #0
	bx lr
_02073E30:
	tst r0, #0x800
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo20isTeamKeeperRequiredEi

	arm_func_start _ZN12SCommandInfo15isNotFlag200BitEv
_ZN12SCommandInfo15isNotFlag200BitEv: ; 0x02073E40
	ldrh r0, [r0, #6]
	tst r0, #0x200
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end _ZN12SCommandInfo15isNotFlag200BitEv

	arm_func_start _ZN14BattleRuleInfo20isSpecialRuleEnabledEv
_ZN14BattleRuleInfo20isSpecialRuleEnabledEv: ; 0x02073E54
	ldrh r0, [r0, #6]
	tst r0, #0x20
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo20isSpecialRuleEnabledEv

	arm_func_start _ZN14BattleRuleInfo20isDefaultRuleEnabledEv
_ZN14BattleRuleInfo20isDefaultRuleEnabledEv: ; 0x02073E68
	ldrh r0, [r0, #6]
	tst r0, #0x2000
	moveq r0, #1
	movne r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo20isDefaultRuleEnabledEv

	arm_func_start _ZN14BattleRuleInfo12isMiniBattleEv
_ZN14BattleRuleInfo12isMiniBattleEv: ; 0x02073E7C
	ldrh r0, [r0, #6]
	tst r0, #0x4000
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN14BattleRuleInfo12isMiniBattleEv

	arm_func_start _Z17IsBattleRuleTimedPv
_Z17IsBattleRuleTimedPv: ; 0x02073E90
	ldrh r0, [r0, #6]
	tst r0, #0x1000
	movne r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _Z17IsBattleRuleTimedPv

	arm_func_start _ZN14BattleRuleInfo16getConditionTypeEi
_ZN14BattleRuleInfo16getConditionTypeEi: ; 0x02073EA4
	ldrb r0, [r0, r1, lsl #1]
	bx lr
	arm_func_end _ZN14BattleRuleInfo16getConditionTypeEi

	arm_func_start _ZN14BattleRuleInfo13getGoalTargetEi
_ZN14BattleRuleInfo13getGoalTargetEi: ; 0x02073EAC
	add r0, r0, r1, lsl #1
	ldrsb r0, [r0, #1]
	bx lr
	arm_func_end _ZN14BattleRuleInfo13getGoalTargetEi

	arm_func_start FUN_02073eb8
FUN_02073eb8: ; 0x02073EB8
	ldrh r1, [r0, #6]
	orr r1, r1, #0xc
	strh r1, [r0, #6]
	bx lr
	arm_func_end FUN_02073eb8

	arm_func_start FUN_02073ec8
FUN_02073ec8: ; 0x02073EC8
	ldrh r2, [r0, #6]
	ldr r1, _02073EDC ; =0x0000FFF3
	and r1, r2, r1
	strh r1, [r0, #6]
	bx lr
_02073EDC: .word 0x0000FFF3
	arm_func_end FUN_02073ec8

	arm_func_start FUN_02073ee0
FUN_02073ee0: ; 0x02073EE0
	ldrh r1, [r0, #6]
	orr r1, r1, #0x10
	strh r1, [r0, #6]
	bx lr
	arm_func_end FUN_02073ee0

	arm_func_start FUN_02073ef0
FUN_02073ef0: ; 0x02073EF0
	ldrh r2, [r0, #6]
	ldr r1, _02073F04 ; =0x0000FFEF
	and r1, r2, r1
	strh r1, [r0, #6]
	bx lr
_02073F04: .word 0x0000FFEF
	arm_func_end FUN_02073ef0

	arm_func_start _ZN11CLogicThink16isFormationReadyEv
_ZN11CLogicThink16isFormationReadyEv: ; 0x02073F08
	ldrb r0, [r0, #0x88c]
	bx lr
	arm_func_end _ZN11CLogicThink16isFormationReadyEv

	arm_func_start _ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData
_ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData: ; 0x02073F10
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x6c
	mov r0, r1
	mov r7, r2
	bl _Z7GetUniti
	movs r5, r0
	cmpne r7, #0
	addeq sp, sp, #0x6c
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	bl _ZN4Unit11getSaveDataEv
	mov r6, r0
	add r4, sp, #0
	mov r1, r6
	mov r0, r4
	bl _Z12UnitSaveCopyP12st_unit_savePKS_
	mov r0, r5
	str r4, [r5, #0x68]
	bl _ZN4Unit11getSaveDataEv
	ldrb r0, [r0, #0x5f]
	cmp r0, #0
	bne _02073FB4
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	mov r1, #1
	bl _Z19UnitSaveSetRateFlagP12st_unit_saveh
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrb r1, [r7, #0x3e]
	bl _Z23UnitSaveSetShootPercentP12st_unit_saveh
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrb r1, [r7, #0x40]
	bl _Z22UnitSaveSetPassPercentP12st_unit_saveh
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrb r1, [r7, #0x42]
	bl _Z23UnitSaveSetSkillPercentP12st_unit_saveh
	mov r0, r5
	bl _ZN4Unit11getSaveDataEv
	ldrb r1, [r7, #0x44]
	bl _Z22UnitSaveSetMovePercentP12st_unit_saveh
_02073FB4:
	mov r0, r5
	str r6, [r5, #0x68]
	bl _ZN4Unit11getSaveDataEv
	add r1, sp, #0
	bl _Z12UnitSaveCopyP12st_unit_savePKS_
	add sp, sp, #0x6c
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end _ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData

	arm_func_start FUN_02073fd0
FUN_02073fd0: ; 0x02073FD0
	stmfd sp!, {r4, lr}
	mov r4, r1
	mov r1, r2
	mov r2, r3
	bl _ZN11CLogicThink9calcCRC32EPvi
	ldr r1, _02074014 ; =0x020A17A8
	ldr r1, [r1, r4, lsl #2]
	cmp r0, r1
	ldmeqfd sp!, {r4, pc}
	ldr r0, _02074018 ; =0x020A1640
	mov r1, #1
	mov r1, r1, lsl r4
	ldrb r2, [r0, #0x179]
	and r1, r1, #0xff
	orr r1, r2, r1
	strb r1, [r0, #0x179]
	ldmfd sp!, {r4, pc}
_02074014: .word unk_020A17A8
_02074018: .word gRouteTeamState
	arm_func_end FUN_02073fd0

	arm_func_start FUN_0207401c
FUN_0207401c: ; 0x0207401C
	stmfd sp!, {r4, lr}
	mov r4, r1
	mov r1, r2
	mov r2, r3
	bl _ZN11CLogicThink9calcCRC32EPvi
	ldr r1, _0207403C ; =0x020A17A8
	str r0, [r1, r4, lsl #2]
	ldmfd sp!, {r4, pc}
_0207403C: .word unk_020A17A8
	arm_func_end FUN_0207401c

	arm_func_start _ZN11CLogicThink16finishSaveChecksEv
_ZN11CLogicThink16finishSaveChecksEv: ; 0x02074040
	bx lr
	arm_func_end _ZN11CLogicThink16finishSaveChecksEv

	arm_func_start FUN_02074044
FUN_02074044: ; 0x02074044
	ldr r0, _02074058 ; =0x020A1640
	ldrb r2, [r0, #0x179]
	orr r1, r2, r1
	strb r1, [r0, #0x179]
	bx lr
_02074058: .word gRouteTeamState
	arm_func_end FUN_02074044

	arm_func_start FUN_0207405c
FUN_0207405c: ; 0x0207405C
	ldr r0, _02074074 ; =0x020A1640
	ldrb r0, [r0, #0x179]
	tst r0, r1
	movne r0, #1
	moveq r0, #0
	bx lr
_02074074: .word gRouteTeamState
	arm_func_end FUN_0207405c

	arm_func_start _ZN11CLogicThink22setUnitSaveCrcDisabledEh
_ZN11CLogicThink22setUnitSaveCrcDisabledEh: ; 0x02074078
	ldr r0, _02074084 ; =0x020A1640
	strb r1, [r0, #0x178]
	bx lr
_02074084: .word gRouteTeamState
	arm_func_end _ZN11CLogicThink22setUnitSaveCrcDisabledEh

	arm_func_start _ZN11CLogicThink21isUnitSaveCrcDisabledEv
_ZN11CLogicThink21isUnitSaveCrcDisabledEv: ; 0x02074088
	ldr r0, _020740A0 ; =0x020A1640
	ldrb r0, [r0, #0x178]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	bx lr
_020740A0: .word gRouteTeamState
	arm_func_end _ZN11CLogicThink21isUnitSaveCrcDisabledEv

	arm_func_start _ZN11CLogicThink17updateUnitSaveCrcEP12st_unit_save
_ZN11CLogicThink17updateUnitSaveCrcEP12st_unit_save: ; 0x020740A4
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	ldr r6, _02074200 ; =0x0209A11C
	mov r5, r0
	ldr r0, [r6]
	mov r4, r1
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	bl _ZN8CUnitMan12getUnitCountEv
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r0, [r6]
	bl _ZN8CUnitMan7getCrcsEv
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	cmp r4, #0
	ldr r0, [r6]
	beq _0207413C
	mov r1, r4
	bl _ZN8CUnitMan13isManagedSaveEP12st_unit_save
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r0, [r6]
	bl _ZN8CUnitMan13getSavesStartEv
	sub r2, r4, r0
	ldr r1, _02074204 ; =0x2F684BDB
	mov r0, r5
	umull r1, r7, r2, r1
	sub r1, r2, r7
	add r7, r7, r1, lsr #1
	mov r1, r4
	mov r2, #0x6c
	mov r7, r7, lsr #6
	bl _ZN11CLogicThink9calcCRC32EPvi
	mov r2, r0
	ldr r0, [r6]
	mov r1, r7
	bl _ZN8CUnitMan6setCrcEim
	b _02074194
_0207413C:
	bl _ZN8CUnitMan13getSavesStartEv
	mov r8, r0
	ldr r0, [r6]
	mov r9, #0
	bl _ZN8CUnitMan12getUnitCountEv
	cmp r0, #0
	ble _02074194
	mov r7, #0x6c
	mov r4, r7
_02074160:
	mla r1, r9, r4, r8
	mov r0, r5
	mov r2, r7
	bl _ZN11CLogicThink9calcCRC32EPvi
	mov r2, r0
	ldr r0, [r6]
	mov r1, r9
	bl _ZN8CUnitMan6setCrcEim
	ldr r0, [r6]
	add r9, r9, #1
	bl _ZN8CUnitMan12getUnitCountEv
	cmp r9, r0
	blt _02074160
_02074194:
	ldr r4, _02074200 ; =0x0209A11C
	ldr r0, [r4]
	bl _ZN8CUnitMan12getUnitCountEv
	mov r8, r0, lsl #2
	ldr r0, [r4]
	bl _ZN8CUnitMan7getCrcsEv
	mov r7, r0
	ldr r0, [r4]
	bl _ZN8CUnitMan12getUnitCountEv
	add r1, r7, r0, lsl #2
	mov r6, #0x1a
	ldr r0, _02074208 ; =0x02091748
	mov r2, r6
	bl MI_CpuCopy8
	mov r0, r5
	mov r5, #0
	add r3, r8, #0x1a
	mov r1, r5
	mov r2, r7
	bl FUN_0207401c
	ldr r0, [r4]
	bl _ZN8CUnitMan12getUnitCountEv
	add r0, r7, r0, lsl #2
	mov r1, r5
	mov r2, r6
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02074200: .word gActiveUnitMan
_02074204: .word 0x2F684BDB
_02074208: .word unk_02091748
	arm_func_end _ZN11CLogicThink17updateUnitSaveCrcEP12st_unit_save

	arm_func_start _ZN11CLogicThink17verifyUnitSaveCrcEP12st_unit_save
_ZN11CLogicThink17verifyUnitSaveCrcEP12st_unit_save: ; 0x0207420C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	ldr r5, _02074394 ; =0x0209A11C
	mov r10, r0
	ldr r0, [r5]
	mov r6, r1
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	bl _ZN8CUnitMan12getUnitCountEv
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r5]
	bl _ZN8CUnitMan7getCrcsEv
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r6, #0
	ldr r0, [r5]
	beq _020742B8
	mov r1, r6
	bl _ZN8CUnitMan13isManagedSaveEP12st_unit_save
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldr r0, [r5]
	bl _ZN8CUnitMan13getSavesStartEv
	sub r2, r6, r0
	ldr r1, _02074398 ; =0x2F684BDB
	mov r0, r10
	umull r1, r4, r2, r1
	sub r1, r2, r4
	add r4, r4, r1, lsr #1
	mov r1, r6
	mov r2, #0x6c
	mov r4, r4, lsr #6
	bl _ZN11CLogicThink9calcCRC32EPvi
	mov r6, r0
	ldr r0, [r5]
	mov r1, r4
	bl _ZN8CUnitMan6getCrcEi
	cmp r6, r0
	beq _02074328
	mov r0, r10
	mov r1, #1
	bl FUN_02074044
	b _02074328
_020742B8:
	bl _ZN8CUnitMan13getSavesStartEv
	mov r8, r0
	ldr r0, [r5]
	mov r9, #0
	bl _ZN8CUnitMan12getUnitCountEv
	cmp r0, #0
	ble _02074328
	mov r7, #0x6c
	mov r11, #1
	mov r4, r7
_020742E0:
	mla r1, r9, r4, r8
	mov r0, r10
	mov r2, r7
	bl _ZN11CLogicThink9calcCRC32EPvi
	mov r6, r0
	ldr r0, [r5]
	mov r1, r9
	bl _ZN8CUnitMan6getCrcEi
	cmp r6, r0
	beq _02074314
	mov r0, r10
	mov r1, r11
	bl FUN_02074044
_02074314:
	ldr r0, [r5]
	add r9, r9, #1
	bl _ZN8CUnitMan12getUnitCountEv
	cmp r9, r0
	blt _020742E0
_02074328:
	ldr r4, _02074394 ; =0x0209A11C
	ldr r0, [r4]
	bl _ZN8CUnitMan12getUnitCountEv
	mov r5, r0, lsl #2
	ldr r0, [r4]
	bl _ZN8CUnitMan7getCrcsEv
	mov r7, r0
	ldr r0, [r4]
	bl _ZN8CUnitMan12getUnitCountEv
	add r1, r7, r0, lsl #2
	mov r6, #0x1a
	ldr r0, _0207439C ; =0x02091764
	mov r2, r6
	bl MI_CpuCopy8
	add r3, r5, #0x1a
	mov r5, #0
	mov r0, r10
	mov r1, r5
	mov r2, r7
	bl FUN_02073fd0
	ldr r0, [r4]
	bl _ZN8CUnitMan12getUnitCountEv
	add r0, r7, r0, lsl #2
	mov r1, r5
	mov r2, r6
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02074394: .word gActiveUnitMan
_02074398: .word 0x2F684BDB
_0207439C: .word unk_02091764
	arm_func_end _ZN11CLogicThink17verifyUnitSaveCrcEP12st_unit_save

	arm_func_start FUN_020743a0
FUN_020743a0: ; 0x020743A0
	stmfd sp!, {r3, lr}
	ldr r1, _020743C4 ; =0x020A0640
	add r2, sp, #0
	ldr r12, [r1, #0x4d4]
	mov r1, #1
	mov r3, #4
	str r12, [sp]
	bl FUN_0207401c
	ldmfd sp!, {r3, pc}
_020743C4: .word gGameData
	arm_func_end FUN_020743a0

	arm_func_start FUN_020743c8
FUN_020743c8: ; 0x020743C8
	stmfd sp!, {r3, lr}
	ldr r1, _020743EC ; =0x020A0640
	add r2, sp, #0
	ldr r12, [r1, #0x4d4]
	mov r1, #1
	mov r3, #4
	str r12, [sp]
	bl FUN_02073fd0
	ldmfd sp!, {r3, pc}
_020743EC: .word gGameData
	arm_func_end FUN_020743c8

	arm_func_start FUN_020743f0
FUN_020743f0: ; 0x020743F0
	stmfd sp!, {r3, lr}
	ldr r1, _02074414 ; =0x020A0640
	add r2, sp, #0
	ldr r12, [r1, #0x4d8]
	mov r1, #2
	mov r3, #4
	str r12, [sp]
	bl FUN_0207401c
	ldmfd sp!, {r3, pc}
_02074414: .word gGameData
	arm_func_end FUN_020743f0

	arm_func_start FUN_02074418
FUN_02074418: ; 0x02074418
	stmfd sp!, {r3, lr}
	ldr r1, _0207443C ; =0x020A0640
	add r2, sp, #0
	ldr r12, [r1, #0x4d8]
	mov r1, #2
	mov r3, #4
	str r12, [sp]
	bl FUN_02073fd0
	ldmfd sp!, {r3, pc}
_0207443C: .word gGameData
	arm_func_end FUN_02074418

	arm_func_start FUN_02074440
FUN_02074440: ; 0x02074440
	ldr r2, _02074454 ; =0x020A0700
	ldr r12, _02074458 ; =FUN_0207401c
	mov r1, #3
	mov r3, #0x400
	bx r12
_02074454: .word unk_020A0700
_02074458: .word FUN_0207401c
	arm_func_end FUN_02074440

	arm_func_start FUN_0207445c
FUN_0207445c: ; 0x0207445C
	ldr r2, _02074470 ; =0x020A0700
	ldr r12, _02074474 ; =FUN_02073fd0
	mov r1, #3
	mov r3, #0x400
	bx r12
_02074470: .word unk_020A0700
_02074474: .word FUN_02073fd0
	arm_func_end FUN_0207445c

	arm_func_start _ZN11CLogicThink22updateAllSaveChecksumsEv
_ZN11CLogicThink22updateAllSaveChecksumsEv: ; 0x02074478
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, #0
	mov r5, r0
	mov r1, r4
	bl _ZN11CLogicThink22setUnitSaveCrcDisabledEh
	mov r0, r5
	mov r1, r4
	bl _ZN11CLogicThink17updateUnitSaveCrcEP12st_unit_save
	mov r0, r5
	bl FUN_020743a0
	mov r0, r5
	bl FUN_020743f0
	mov r0, r5
	bl FUN_02074440
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN11CLogicThink22updateAllSaveChecksumsEv

	arm_func_start _ZN11CLogicThink22verifyAllSaveChecksumsEv
_ZN11CLogicThink22verifyAllSaveChecksumsEv: ; 0x020744B4
	stmfd sp!, {r3, r4, r5, lr}
	mov r4, #0
	mov r5, r0
	mov r1, r4
	bl _ZN11CLogicThink22setUnitSaveCrcDisabledEh
	mov r0, r5
	mov r1, r4
	bl _ZN11CLogicThink17verifyUnitSaveCrcEP12st_unit_save
	mov r0, r5
	bl FUN_020743c8
	mov r0, r5
	bl FUN_02074418
	mov r0, r5
	bl FUN_0207445c
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN11CLogicThink22verifyAllSaveChecksumsEv

	arm_func_start _ZN11CLogicThink19SetFriendshipPointsEP12st_save_useri ; https://decomp.me/scratch/ng4yN
_ZN11CLogicThink19SetFriendshipPointsEP12st_save_useri: ; 0x020744F0
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	ldr r0, _02074530 ; =gLogicThink
	mov r4, r1
	bl FUN_02074418
	cmp r4, #0
	movlt r4, #0
	blt _0207451C
	ldr r0, _02074534 ; =0x000F423F
	cmp r4, r0
	movgt r4, r0
_0207451C:
	ldr r0, _02074530 ; =gLogicThink
	str r4, [r5, #0x18]
	bl FUN_020743f0
	ldr r0, [r5, #0x18]
	ldmfd sp!, {r3, r4, r5, pc}
_02074530: .word gLogicThink
_02074534: .word 0x000F423F
	arm_func_end _ZN11CLogicThink19SetFriendshipPointsEP12st_save_useri

	arm_func_start _ZN11CLogicThink8SetMoneyEP12st_save_useri ; same as above but with st_save_user::money_
_ZN11CLogicThink8SetMoneyEP12st_save_useri: ; 0x02074538
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	ldr r0, _02074578 ; =gLogicThink
	mov r4, r1
	bl FUN_020743c8
	ldr r0, _0207457C ; =0x000F423F
	cmp r4, r0
	movgt r4, r0
	bgt _02074564
	cmp r4, #0
	movlt r4, #0
_02074564:
	ldr r0, _02074578 ; =gLogicThink
	str r4, [r5, #0x14]
	bl FUN_020743a0
	ldr r0, [r5, #0x14]
	ldmfd sp!, {r3, r4, r5, pc}
_02074578: .word gLogicThink
_0207457C: .word 0x000F423F
	arm_func_end _ZN11CLogicThink8SetMoneyEP12st_save_useri

	arm_func_start _ZN11CLogicThink14SetNextRuleIdxEP12st_save_userh ; nextRuleIdx
_ZN11CLogicThink14SetNextRuleIdxEP12st_save_userh: ; 0x02074580
	strb r1, [r0, #0x44]
	bx lr
	arm_func_end _ZN11CLogicThink14SetNextRuleIdxEP12st_save_userh

	arm_func_start _ZN11CLogicThink17SetNextEnemyLevelEP12st_save_userha
_ZN11CLogicThink17SetNextEnemyLevelEP12st_save_userha: ; 0x02074588
	strb r1, [r0, #0x45] ; nextEnemyLVType
	strb r2, [r0, #0x46] ; nextEnemyLV
	bx lr
	arm_func_end _ZN11CLogicThink17SetNextEnemyLevelEP12st_save_userha

	arm_func_start _ZN17CTeamTacticsTable17setBinderTeamOpenEii ; https://decomp.me/scratch/jvNFq
_ZN17CTeamTacticsTable17setBinderTeamOpenEii: ; 0x02074594
	stmfd sp!, {r3, lr}
	mov r3, #0
	mov lr, r3, lsl r1
	rsb r3, r1, #0x20
	mov r12, #1
	orr lr, lr, r12, lsr r3
	sub r3, r1, #0x20
	cmp r2, #0
	orr lr, lr, r12, lsl r3
	ldmeqfd sp!, {r3, pc}
	ldr r2, [r0, #0x34]
	ldr r3, [r0, #0x38]
	orr r2, r2, r12, lsl r1
	orr r3, r3, lr
	str r2, [r0, #0x34]
	str r3, [r0, #0x38]
	ldmfd sp!, {r3, pc}
	arm_func_end _ZN17CTeamTacticsTable17setBinderTeamOpenEii

	arm_func_start _ZN17CTeamTacticsTable19setBinderSchoolOpenEii ; binder_open_ScoolFlg
_ZN17CTeamTacticsTable19setBinderSchoolOpenEii: ; 0x020745D8
	stmfd sp!, {r3, lr}
	mov r3, #0
	mov lr, r3, lsl r1
	rsb r3, r1, #0x20
	mov r12, #1
	orr lr, lr, r12, lsr r3
	sub r3, r1, #0x20
	cmp r2, #0
	orr lr, lr, r12, lsl r3
	ldmeqfd sp!, {r3, pc}
	ldr r2, [r0, #0x3c]
	ldr r3, [r0, #0x40]
	orr r2, r2, r12, lsl r1
	orr r3, r3, lr
	str r2, [r0, #0x3c]
	str r3, [r0, #0x40]
	ldmfd sp!, {r3, pc}
	arm_func_end _ZN17CTeamTacticsTable19setBinderSchoolOpenEii

	arm_func_start _ZN11CLogicThink14SetFieldUsableEP12st_save_userii ; https://decomp.me/scratch/cRL8z
_ZN11CLogicThink14SetFieldUsableEP12st_save_userii: ; 0x0207461C
	cmp r1, #0
	bxlt lr
	cmp r1, #0x100
	bxhs lr
	cmp r2, #0
	and r12, r1, #7
	beq _02074658
	add r3, r0, #0x4c
	mov r0, #1
	mov r0, r0, lsl r12
	ldrb r2, [r3, r1, asr #3]
	and r0, r0, #0xff
	orr r0, r2, r0
	strb r0, [r3, r1, asr #3]
	bx lr
_02074658:
	mov r2, #1
	add r3, r0, #0x4c
	mov r0, r2, lsl r12
	eor r0, r0, #0xff
	ldrb r2, [r3, r1, asr #3]
	and r0, r0, #0xff
	and r0, r2, r0
	strb r0, [r3, r1, asr #3]
	bx lr
	arm_func_end _ZN11CLogicThink14SetFieldUsableEP12st_save_userii

	arm_func_start _ZN17CTeamTacticsTable16setFieldUsableWcEii ; usableFieldFlgWC_
_ZN17CTeamTacticsTable16setFieldUsableWcEii: ; 0x0207467C
	cmp r1, #0
	bxlt lr
	cmp r1, #0x100
	bxhs lr
	cmp r2, #0
	and r12, r1, #7
	beq _020746B8
	add r3, r0, #0x6c
	mov r0, #1
	mov r0, r0, lsl r12
	ldrb r2, [r3, r1, asr #3]
	and r0, r0, #0xff
	orr r0, r2, r0
	strb r0, [r3, r1, asr #3]
	bx lr
_020746B8:
	mov r2, #1
	add r3, r0, #0x6c
	mov r0, r2, lsl r12
	eor r0, r0, #0xff
	ldrb r2, [r3, r1, asr #3]
	and r0, r0, #0xff
	and r0, r2, r0
	strb r0, [r3, r1, asr #3]
	bx lr
	arm_func_end _ZN17CTeamTacticsTable16setFieldUsableWcEii

	arm_func_start _ZN4Unit15incrementStat90Ev ; miniGameTotal
_ZN4Unit15incrementStat90Ev: ; 0x020746DC
	ldr r2, [r0, #0x90]
	ldr r1, _020746F4 ; =0x0000270F
	cmp r2, r1
	addlt r1, r2, #1
	strlt r1, [r0, #0x90]
	bx lr
_020746F4: .word 0x0000270F
	arm_func_end _ZN4Unit15incrementStat90Ev

	arm_func_start _ZN4Unit15incrementStat94Ev ; miniGameWin
_ZN4Unit15incrementStat94Ev: ; 0x020746F8
	ldr r1, [r0, #0x94]
	cmn r1, #0x80000001
	addlt r1, r1, #1
	strlt r1, [r0, #0x94]
	bx lr
	arm_func_end _ZN4Unit15incrementStat94Ev

	arm_func_start _ZN4Unit15incrementStat98Ev ; miniGameLose
_ZN4Unit15incrementStat98Ev: ; 0x0207470C
	ldr r1, [r0, #0x98]
	cmn r1, #0x80000001
	addlt r1, r1, #1
	strlt r1, [r0, #0x98]
	bx lr
	arm_func_end _ZN4Unit15incrementStat98Ev

	arm_func_start _ZN4Unit15incrementStat9CEv ; miniGameRunAway
_ZN4Unit15incrementStat9CEv: ; 0x02074720
	ldr r1, [r0, #0x9c]
	cmn r1, #0x80000001
	addlt r1, r1, #1
	strlt r1, [r0, #0x9c]
	bx lr
	arm_func_end _ZN4Unit15incrementStat9CEv

	arm_func_start _ZN4Unit15incrementStatA0Ev ; niceIconCount
_ZN4Unit15incrementStatA0Ev: ; 0x02074734
	ldr r1, [r0, #0xa0]
	cmn r1, #0x80000001
	addlt r1, r1, #1
	strlt r1, [r0, #0xa0]
	bx lr
	arm_func_end _ZN4Unit15incrementStatA0Ev
