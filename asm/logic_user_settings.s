
	.include "/macros/function.inc"
	.include "/include/arm9_0206f0b8.inc"

	.public _ZN11CLogicThinkD1Ev
	.public _ZN11CLogicThinkD0Ev
	.text
	arm_func_start _ZN11CLogicThink13SetUserIdWordEP12st_save_userim ; userID
_ZN11CLogicThink13SetUserIdWordEP12st_save_userim: ; 0x02074794
	add r0, r0, r1, lsl #2
	str r2, [r0, #0xac]
	bx lr
	arm_func_end _ZN11CLogicThink13SetUserIdWordEP12st_save_userim

	arm_func_start _ZN11CLogicThink18SetNextEnemyTeamNoEP12st_save_usert ; nextEnemyTeamNo
_ZN11CLogicThink18SetNextEnemyTeamNoEP12st_save_usert: ; 0x020747A0
	strh r1, [r0, #0x30]
	bx lr
	arm_func_end _ZN11CLogicThink18SetNextEnemyTeamNoEP12st_save_usert

	arm_func_start _ZN11CLogicThink14SetNextFieldNoEP12st_save_usert ; nextFieldNo
_ZN11CLogicThink14SetNextFieldNoEP12st_save_usert: ; 0x020747A8
	strh r1, [r0, #0x2e]
	bx lr
	arm_func_end _ZN11CLogicThink14SetNextFieldNoEP12st_save_usert

	arm_func_start _ZN11CLogicThink12SetItemLevelEP12st_save_usert ; itemLevel
_ZN11CLogicThink12SetItemLevelEP12st_save_usert: ; 0x020747B0
	strh r1, [r0, #0x32]
	bx lr
	arm_func_end _ZN11CLogicThink12SetItemLevelEP12st_save_usert

	arm_func_start FUN_020747b8 ; searchLV
FUN_020747b8: ; 0x020747B8
	strb r1, [r0, #0x2d]
	bx lr
	arm_func_end FUN_020747b8

	arm_func_start _ZN11CLogicThink12SetChapterNoEP12st_save_userh ; chapterNo
_ZN11CLogicThink12SetChapterNoEP12st_save_userh: ; 0x020747C0
	strb r1, [r0, #0x4a]
	bx lr
	arm_func_end _ZN11CLogicThink12SetChapterNoEP12st_save_userh

	arm_func_start _ZN4Unit16setStatCounter20Ei ; wcPlayGames
_ZN4Unit16setStatCounter20Ei: ; 0x020747C8
	str r1, [r0, #0x20]
	bx lr
	arm_func_end _ZN4Unit16setStatCounter20Ei

	arm_func_start _ZN4Unit16setStatCounter24Ei ; wcWinGames
_ZN4Unit16setStatCounter24Ei: ; 0x020747D0
	str r1, [r0, #0x24]
	bx lr
	arm_func_end _ZN4Unit16setStatCounter24Ei

	arm_func_start _ZN4Unit16setStatCounter28Ei ; wcPkWinGames
_ZN4Unit16setStatCounter28Ei: ; 0x020747D8
	str r1, [r0, #0x28]
	bx lr
	arm_func_end _ZN4Unit16setStatCounter28Ei

	arm_func_start FUN_020747e0
FUN_020747e0: ; 0x020747E0
	ldr r12, _020747E8 ; =STD_CopyString
	bx r12
_020747E8: .word STD_CopyString
	arm_func_end FUN_020747e0

	arm_func_start _Z21SetTeamTacticsModeRawPvii ; aggressiveLevel
_Z21SetTeamTacticsModeRawPvii: ; 0x020747EC
	add r0, r0, r1
	strb r2, [r0, #0x8c]
	bx lr
	arm_func_end _Z21SetTeamTacticsModeRawPvii

	arm_func_start _ZN11CLogicThink9calcCRC32EPvi
_ZN11CLogicThink9calcCRC32EPvi: ; 0x020747F8
	stmfd sp!, {r4, lr}
	subs r12, r2, #1
	mvn r4, #0
	bmi _02074844
	cmp r12, #0
	blt _02074844
	ldr r0, _02074850 ; =0xEDB88320
	mov r2, #7
_02074818:
	ldrb r3, [r1]
	mov lr, r2
	eor r4, r4, r3
_02074824:
	tst r4, #1
	eorne r4, r0, r4, lsr #1
	moveq r4, r4, lsr #1
	subs lr, lr, #1
	bpl _02074824
	subs r12, r12, #1
	add r1, r1, #1
	bpl _02074818
_02074844:
	mvn r0, #0
	eor r0, r4, r0
	ldmfd sp!, {r4, pc}
_02074850: .word 0xEDB88320
	arm_func_end _ZN11CLogicThink9calcCRC32EPvi

	arm_func_start _ZN11CLogicThink9calcCRC16EPvm
_ZN11CLogicThink9calcCRC16EPvm: ; 0x02074854
	stmfd sp!, {r4, lr}
	subs lr, r2, #1
	ldr r12, _020748C0 ; =0x0000FFFF
	bmi _020748AC
	cmp lr, #0
	blt _020748AC
	ldr r2, _020748C4 ; =0x0000FDAA
	mov r3, #7
_02074874:
	ldrb r0, [r1]
	mov r4, r3
	mov r0, r0, lsl #0x10
	eor r12, r12, r0, lsr #16
_02074884:
	tst r12, #1
	eorne r0, r2, r12, asr #1
	moveq r0, r12, asr #1
	mov r0, r0, lsl #0x10
	mov r12, r0, lsr #0x10
	subs r4, r4, #1
	bpl _02074884
	subs lr, lr, #1
	add r1, r1, #1
	bpl _02074874
_020748AC:
	ldr r0, _020748C0 ; =0x0000FFFF
	eor r0, r12, r0
	mov r0, r0, lsl #0x10
	mov r0, r0, lsr #0x10
	ldmfd sp!, {r4, pc}
_020748C0: .word 0x0000FFFF
_020748C4: .word 0x0000FDAA
	arm_func_end _ZN11CLogicThink9calcCRC16EPvm

	arm_func_start _ZN11CLogicThink23copyLogicRecordToBufferEPvm
_ZN11CLogicThink23copyLogicRecordToBufferEPvm: ; 0x020748C8
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	ldr r0, _02074A24 ; =0x020B9DD4
	mov r6, #0
	ldr r3, _02074A28 ; =0x020B9DD8
	ldr r0, [r0]
	mov r5, r2
	add r4, r3, r0, lsl #7
	mov r0, r1
	mov r1, r4
	mov r7, r6
	bl MI_CpuCopy8
	cmp r5, #0
	mov r1, r6
	bls _02074918
_02074900:
	ldrb r0, [r4, r1]
	eor r0, r0, #0xad
	strb r0, [r4, r1]
	add r1, r1, #1
	cmp r1, r5
	blo _02074900
_02074918:
	cmp r5, #0
	mov r1, #0
	bls _02074954
_02074924:
	ldrb r2, [r4, r1]
	mov r3, r7
_0207492C:
	mov r0, r2, lsl #7
	orr r0, r0, r2, asr #1
	add r3, r3, #1
	cmp r3, #2
	and r2, r0, #0xff
	blt _0207492C
	strb r2, [r4, r1]
	add r1, r1, #1
	cmp r1, r5
	blo _02074924
_02074954:
	subs r3, r5, #2
	mov r7, #0
	beq _02074980
_02074960:
	add r2, r4, r7
	ldrb r1, [r4, r7]
	ldrb r0, [r2, #2]
	strb r0, [r4, r7]
	add r7, r7, #3
	strb r1, [r2, #2]
	cmp r7, r3
	blo _02074960
_02074980:
	subs r3, r5, #4
	mov r7, #0
	beq _020749AC
_0207498C:
	add r2, r4, r7
	ldrb r1, [r4, r7]
	ldrb r0, [r2, #4]
	strb r0, [r4, r7]
	add r7, r7, #5
	strb r1, [r2, #4]
	cmp r7, r3
	blo _0207498C
_020749AC:
	subs r3, r5, #6
	mov r7, #0
	beq _020749D8
_020749B8:
	add r2, r4, r7
	ldrb r1, [r4, r7]
	ldrb r0, [r2, #6]
	strb r0, [r4, r7]
	add r7, r7, #7
	strb r1, [r2, #6]
	cmp r7, r3
	blo _020749B8
_020749D8:
	subs r3, r5, #1
	mov r5, #0
	beq _02074A04
_020749E4:
	add r2, r4, r5
	ldrb r1, [r4, r5]
	ldrb r0, [r2, #1]
	strb r0, [r4, r5]
	add r5, r5, #2
	strb r1, [r2, #1]
	cmp r5, r3
	blo _020749E4
_02074A04:
	ldr r0, _02074A24 ; =0x020B9DD4
	ldr r1, [r0]
	add r1, r1, #1
	str r1, [r0]
	cmp r1, #4
	streq r6, [r0]
	mov r0, r4
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02074A24: .word unk_020B9DD4
_02074A28: .word unk_020B9DD8
	arm_func_end _ZN11CLogicThink23copyLogicRecordToBufferEPvm

	arm_func_start _ZN11CLogicThink15markCommandSeenEi
_ZN11CLogicThink15markCommandSeenEi: ; 0x02074A2C
	cmp r1, #0x1e0
	bxgt lr
	cmp r1, #0
	bxlt lr
	mov r2, r1, lsr #0x1f
	rsb r0, r2, r1, lsl #29
	ldr r3, _02074A68 ; =0x020A1612
	add r2, r2, r0, ror #29
	mov r0, #1
	mov r0, r0, lsl r2
	ldrb r2, [r3, r1, asr #3]
	and r0, r0, #0xff
	orr r0, r2, r0
	strb r0, [r3, r1, asr #3]
	bx lr
_02074A68: .word unk_020A1612
	arm_func_end _ZN11CLogicThink15markCommandSeenEi

	.rodata
	.global gShootChainPath
gShootChainPath:
	.asciz "/data_iz/logic/shootchain.dat"
	.balign 4, 0

	.data
	.global unk_020912D8
unk_020912D8:
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.global gLogicThinkVTable
gLogicThinkVTable:
	.word _ZN11CLogicThinkD1Ev
	.word _ZN11CLogicThinkD0Ev
	.global unk_02091300
unk_02091300:
	.asciz "GAME_TIME_STEPS"
	.balign 4, 0
	.global unk_02091310
unk_02091310:
	.asciz "CPU_USE_SPECIAL_PERCENT"
	.balign 4, 0
	.global unk_02091328
unk_02091328:
	.asciz "WAIT_NOTICE_FRAME"
	.balign 4, 0
	.global unk_0209133C
unk_0209133C:
	.asciz "OFFSIDE_EFFECTIVE"
	.balign 4, 0
	.global unk_02091350
unk_02091350:
	.asciz "/data_iz/logic/livetalk.dat"
	.balign 4, 0
	.global unk_0209136C
unk_0209136C:
	.asciz "/data_iz/logic/fieldinf.dat"
	.balign 4, 0
	.global unk_02091388
unk_02091388:
	.asciz "/data_iz/logic/fieldinf.dat"
	.balign 4, 0
	.global gGameRulesPath
gGameRulesPath:
	.asciz "/data_iz/logic/gamerule.dat"
	.balign 4, 0
	.global unk_020913C0
unk_020913C0:
	.asciz "/data_iz/logic/gamerule.dat"
	.balign 4, 0
	.global unk_020913DC
unk_020913DC:
	.asciz "/data_iz/logic/fmt.pkh"
	.balign 4, 0
	.global unk_020913F4
unk_020913F4:
	.asciz "/data_iz/logic/fmt.pkb"
	.balign 4, 0
	.global unk_0209140C
unk_0209140C:
	.asciz "/data_iz/logic/team.pkh"
	.balign 4, 0
	.global unk_02091424
unk_02091424:
	.asciz "/data_iz/logic/team.pkb"
	.balign 4, 0
	.global unk_0209143C
unk_0209143C:
	.asciz "/data_iz/logic/games.dat"
	.balign 4, 0
	.global unk_02091458
unk_02091458:
	.asciz "/data_iz/logic/team.pkh"
	.balign 4, 0
	.global unk_02091470
unk_02091470:
	.asciz "/data_iz/logic/team.pkb"
	.balign 4, 0
	.global unk_02091488
unk_02091488: ; shift-jis string
	.byte 0x82, 0xB7, 0x82, 0xAF, 0x82, 0xC1, 0x82, 0xC6, 0x00, 0x00, 0x00, 0x00
	.global unk_02091494
unk_02091494: ; shift-jis string
	.byte 0x81, 0x40, 0x00, 0x00
	.global unk_02091498
unk_02091498: ; shift-jis string
	.byte 0x81, 0x40, 0x82, 0xC6, 0x92, 0x87, 0x8A, 0xD4
	.byte 0x00, 0x00, 0x00, 0x00
	.global unk_020914A4
unk_020914A4: ; shift-jis string
	.byte 0x82, 0xE6, 0x82, 0xB9, 0x82, 0xA0, 0x82, 0xC2, 0x82, 0xDF, 0x00, 0x00
	.global unk_020914B0
unk_020914B0: ; shift-jis string
	.byte 0x83, 0x74, 0x83, 0x40, 0x83, 0x43, 0x83, 0x5E, 0x81, 0x5B, 0x00, 0x00
	.global unk_020914BC
unk_020914BC:
	.asciz "/data_iz/logic/action.dat"
	.balign 4, 0
	.global unk_020914D8
unk_020914D8:
	.asciz "logic/item.dat"
	.balign 4, 0
	.global unk_020914E8
unk_020914E8:
	.asciz "/data_iz/logic/unitno.dat"
	.balign 4, 0
	.global unk_02091504
unk_02091504:
	.asciz "/data_iz/logic/unitno_npc.dat"
	.balign 4, 0
	.global unk_02091524
unk_02091524:
	.asciz "/data_iz/logic/command.dat"
	.balign 4, 0
	.global unk_02091540
unk_02091540:
	.asciz "/data_iz/logic/lvup_command.dat"
	.balign 4, 0
	.global unk_02091560
unk_02091560:
	.asciz "/data_iz/logic/mapidx.dat"
	.balign 4, 0
	.global unk_0209157C
unk_0209157C:
	.asciz "/data_iz/logic/cmd_cond.dat"
	.balign 4, 0
	.global unk_02091598
unk_02091598:
	.asciz "/data_iz/logic/cmd_cond.dat"
	.balign 4, 0
	.global unk_020915B4
unk_020915B4:
	.asciz "/data_iz/logic/tacticscmd.dat"
	.balign 4, 0
	.global unk_020915D4
unk_020915D4:
	.asciz "/data_iz/logic/unitcalc.dat"
	.balign 4, 0
	.global unk_020915F0
unk_020915F0:
	.asciz "/data_iz/logic/calcbase.dat"
	.balign 4, 0
	.global unk_0209160C
unk_0209160C:
	.asciz "/data_iz/logic/status_up.dat"
	.balign 4, 0
	.global unk_0209162C
unk_0209162C:
	.asciz "/data_iz/logic/lvup_exp.dat"
	.balign 4, 0
	.global unk_02091648
unk_02091648:
	.asciz "/data_iz/logic/lvup_exp.dat"
	.balign 4, 0
	.global unk_02091664
unk_02091664:
	.asciz "/data_iz/logic/teamtpmax.dat"
	.balign 4, 0
	.global gMatchRecordsPath
gMatchRecordsPath:
	.asciz "/data_iz/logic/games.dat"
	.balign 4, 0
	.global unk_020916A0
unk_020916A0:
	.asciz "/data_iz/logic/unitbase.dat"
	.balign 4, 0
	.global unk_020916BC
unk_020916BC:
	.asciz "/data_iz/logic/unitstat.dat"
	.balign 4, 0
	.global unk_020916D8
unk_020916D8:
	.asciz "/data_iz/logic/rpgtitle.dat"
	.balign 4, 0
	.global unk_020916F4
unk_020916F4:
	.asciz "/data_iz/logic/rpgtitle.dat"
	.balign 4, 0
	.global unk_02091710
unk_02091710:
	.asciz "/data_iz/logic/rpgtitle.STR"
	.balign 4, 0
	.global unk_0209172C
unk_0209172C:
	.asciz "/data_iz/logic/uschool.dat"
	.balign 4, 0
	.global unk_02091748
unk_02091748:
	.asciz "ina3 hash key burial code!"
	.balign 4, 0
	.global unk_02091764
unk_02091764:
	.asciz "ina3 hash key burial code!"
	.balign 4, 0

	.bss
	.global unk_020B9DD4
unk_020B9DD4:
	.space 0x04
	.global unk_020B9DD8
unk_020B9DD8:
	.space 0x200
